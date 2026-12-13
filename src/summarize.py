"""Build results/summary.json and print the report tables from results/fit_*.json, sbdb/*.json, rocket.json, loeb_mc.json."""
import json, glob, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import orbitfit as of

R = f"{of.ROOT}/results"
SB = f"{of.ROOT}/data_raw/sbdb"
SBMAP = {"3I": "3I", "1I": "1I", "2I": "2I", "C2023A3": "C2023A3", "2024YR4": "2024YR4", "99942": "99942"}
SPADA_3I = {"A1": (4.94e-8, 0.07e-8), "A2": (1.80e-8, 0.09e-8), "A3": (-0.76e-8, 0.01e-8)}
MICHELI_1I_A1 = (4.92e-6 / (of.AU_KM * 1e3) * 86400 ** 2, 0.16e-6 / (of.AU_KM * 1e3) * 86400 ** 2)


def jpl(key):
    d = json.load(open(f"{SB}/{SBMAP[key]}.json"))["orbit"]
    mp = {x["name"]: (float(x["value"]), float(x["sigma"]) if x.get("sigma") else None) for x in d.get("model_pars", [])}
    return d["orbit_id"], mp


def agree(ours, s_ours, ref, s_ref):
    comb = np.hypot(s_ours, s_ref or 0.0)
    return bool(abs(ours - ref) <= 3 * comb or abs(ours - ref) <= 0.3 * abs(ref)), float((ours - ref) / comb) if comb else None


def main():
    out = {"fits": {}, "gate": {}}
    for f in sorted(glob.glob(f"{R}/fit_*.json")):
        r = json.load(open(f)); tag = os.path.basename(f)[4:-5]
        row = {"NG_DETECTED": r["NG_DETECTED"], "F_p": r["ftest_M0_vs_M2"]["p"], "dchi2": r["ftest_M0_vs_M2"]["dchi2"],
               "bins_M0_M2": [r["binned_rule"]["M0_bins"], r["binned_rule"]["M2_bins"]], "pref": r["preferred_NG_model"],
               "bins_unique_intervals_M0_M2": [r["binned_rule_unique_intervals"]["M0_bins"], r["binned_rule_unique_intervals"]["M2_bins"]],
               "NG_DETECTED_unique_intervals": r["NG_DETECTED_unique_intervals"],
               "n_used": r["models"]["M2"]["n_used"], "n_rej": r["models"]["M2"]["n_rejected"], "arc": r["arc_mjd_tdb"]}
        for m in ("M0", "M1", "M2", "M3"):
            mm = r["models"][m]
            row[m] = {"chi2": mm["chi2"], "rms": mm["rms_arcsec"], "bic": mm["bic"], "ng": mm["params"][6:], "sig": mm["sigma"][6:],
                      "sig_scaled": mm["sigma_scaled"][6:], "chi2_red": mm["chi2_red"]}
        out["fits"][tag] = row
    # gate
    g = {}
    for key in ("2I", "C2023A3"):
        r = out["fits"][key]; oid, mp = jpl(key)
        model = "M2" if mp.get("ALN", (1.0,))[0] == 1.0 and mp.get("NM", (2.0,))[0] == 2.0 and "NK" in mp else "M3"
        a1, s1 = r[model]["ng"][0], r[model]["sig"][0]
        ok, z = agree(a1, s1, mp["A1"][0], mp["A1"][1])
        g[key] = {"role": "positive", "detected": r["NG_DETECTED"], "jpl_solution": oid, "compare_model": model,
                  "A1_ours": a1, "A1_ours_sig": s1, "A1_jpl": mp["A1"][0], "A1_jpl_sig": mp["A1"][1], "A1_agrees": ok, "z": z,
                  "PASS": bool(r["NG_DETECTED"] and ok)}
    for key in ("2024YR4", "99942"):
        r = out["fits"][key]
        a1, s1 = r["M2"]["ng"][0], r["M2"]["sig"][0]
        g[key] = {"role": "negative", "detected": r["NG_DETECTED"], "F_p": r["F_p"], "A1_over_sigma": a1 / s1,
                  "PASS": bool((not r["NG_DETECTED"]) and abs(a1 / s1) < 3)}
    g["METHOD_VALIDATED"] = all(v["PASS"] for v in g.values() if isinstance(v, dict))
    out["gate"] = g
    # comparisons for 3I and 1I
    oid, mp = jpl("3I"); r = out["fits"]["3I"]["M2"]
    out["compare_3I"] = {"jpl_solution": oid, "jpl": {k: mp[k] for k in ("A1", "A2", "A3", "DT") if k in mp},
                         "spada2026": SPADA_3I,
                         "ours_M2": dict(zip(("A1", "A2", "A3"), zip(r["ng"], r["sig"])))}
    for k in ("A1", "A2", "A3"):
        i = ("A1", "A2", "A3").index(k)
        out["compare_3I"][f"{k}_vs_jpl"] = agree(r["ng"][i], r["sig"][i], *mp[k])
        out["compare_3I"][f"{k}_vs_spada"] = agree(r["ng"][i], r["sig"][i], *SPADA_3I[k])
    r1 = out["fits"]["1I"]["M1"]; oid1, mp1 = jpl("1I")
    out["compare_1I"] = {"ours_M1_A1": [r1["ng"][0], r1["sig"][0]], "micheli2018_r2_A1_au_d2": MICHELI_1I_A1,
                         "vs_micheli": agree(r1["ng"][0], r1["sig"][0], *MICHELI_1I_A1),
                         "jpl_solution": oid1, "jpl_A1_CO_like_g": mp1["A1"],
                         "ours_M2_A1": [out["fits"]["1I"]["M2"]["ng"][0], out["fits"]["1I"]["M2"]["sig"][0]],
                         "M1_vs_jpl": agree(r1["ng"][0], r1["sig"][0], *mp1["A1"]),
                         "M2_vs_jpl": agree(out["fits"]["1I"]["M2"]["ng"][0], out["fits"]["1I"]["M2"]["sig"][0], *mp1["A1"])}
    for extra in ("rocket", "loeb_mc"):
        p = f"{R}/{extra}.json"
        if os.path.exists(p):
            out[extra] = json.load(open(p))
    if "loeb_mc" in out:   # exact (Clopper-Pearson) 95% intervals; added after referee R1
        from scipy.stats import beta
        def cp(k, n):
            return [float(beta.ppf(0.025, k, n - k + 1)) if k > 0 else 0.0, float(beta.ppf(0.975, k + 1, n - k))]
        L6 = out["loeb_mc"]["L6"]; iv = {}
        for pop in ("isotropic", "kinematic"):
            c = L6[pop]["conditioned_near_ecliptic"]
            iv[pop] = {"unconditioned_all_three_95": [0.0, float(1 - 0.05 ** (1 / L6[pop]["n"]))],
                       "conditioned_all_three_95": cp(c["hits"], c["n"]),
                       "joint_aligned_and_all_three": out["loeb_mc"]["L5"][pop]["P_within_delta_either_sense"] * c["P_all_three"]}
        iv["note"] = ("distance thresholds (closest approach <= observed, Sun-only hyperbolas, daily sampling over +-3 yr); "
                      "not the longitude-tolerance event of Hibberd, Crowl & Loeb 2025. joint = P(aligned) x P(triple | aligned), "
                      "the intersection, not P(triple)")
        out["loeb_intervals"] = iv
    json.dump(out, open(f"{R}/summary.json", "w"), indent=1, default=float)
    for tag, row in out["fits"].items():
        print(f"{tag:22s} det={row['NG_DETECTED']!s:5s} p={row['F_p']:.1e} dchi2={row['dchi2']:9.1f} bins={row['bins_M0_M2']} "
              f"pref={row['pref']} n={row['n_used']} rej={row['n_rej']} M2 A=" +
              " ".join(f"{a:.3e}±{s:.1e}" for a, s in zip(row['M2']['ng'], row['M2']['sig'])))
    print(json.dumps(out["gate"], indent=1, default=float))
    print(json.dumps({k: out[k] for k in ("compare_3I", "compare_1I")}, indent=1, default=float))


if __name__ == "__main__":
    main()
