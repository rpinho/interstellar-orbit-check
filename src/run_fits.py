"""Run the frozen model set M0-M3 on one object; write results/<key>[_<variant>].json."""
import sys, os, json, time, argparse
import numpy as np
from scipy import stats
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import orbitfit as of
from astroquery.jplhorizons import Horizons

OBJ = {
    "3I": dict(desig="3I", hz="C/2025 N1", epoch=2460980.5),
    "1I": dict(desig="1I", hz="A/2017 U1", epoch=2458050.5),
    "2I": dict(desig="2I", hz="C/2019 Q4", epoch=2458825.5),
    "C2023A3": dict(desig="C/2023 A3", hz="C/2023 A3", epoch=2460580.5),
    "2024YR4": dict(desig="2024 YR4", hz="2024 YR4", epoch=2460700.5),
    "99942": dict(desig="99942", hz="99942", epoch=2459215.5, tmin=59001.0, tmax=59366.0),
}

def horizons_state(name, jd):
    h = Horizons(id=name, location="@0", epochs=[jd], id_type="smallbody").vectors(refplane="earth")
    return np.array([h[c][0] for c in ("x", "y", "z", "vx", "vy", "vz")])

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("key"); ap.add_argument("--variant", default="primary")
    ap.add_argument("--tmin", type=float); ap.add_argument("--tmax", type=float)
    a = ap.parse_args()
    o = OBJ[a.key]
    kw = dict(debias=True, deweight=True, uniform_sigma=None, ground_only=False)
    if a.variant == "nodebias": kw["debias"] = False
    if a.variant == "nodeweight": kw["deweight"] = False
    if a.variant == "uniform1": kw["uniform_sigma"] = 1.0
    if a.variant == "groundonly": kw["ground_only"] = True
    ades = a.variant == "adesweights"
    tmin = a.tmin if a.tmin is not None else o.get("tmin"); tmax = a.tmax if a.tmax is not None else o.get("tmax")
    df = of.load_obs(f"{of.ROOT}/data_raw/{a.key}.xml", o["desig"], t_min_tdb=tmin, t_max_tdb=tmax, **kw)
    if ades:  # post-hoc sensitivity: ADES-reported rmsRA/rmsDec where present (floor 0.01"), else the frozen weights
        import pandas as pd
        rr = pd.to_numeric(df["rmsRA"], errors="coerce"); rd = pd.to_numeric(df["rmsDec"], errors="coerce")
        has = rr.notna() & rd.notna()
        df.loc[has, "sigRA"] = rr[has].clip(lower=0.01); df.loc[has, "sigDec"] = rd[has].clip(lower=0.01)
        df.attrs["n_ades_weights"] = int(has.sum())
    d = of.build_data(df)
    epoch_jd = o["epoch"]
    if tmin is not None and tmax is not None and not (tmin + 2400000.5 <= epoch_jd <= tmax + 2400000.5):
        epoch_jd = np.floor(0.5 * (tmin + tmax)) + 2400000.5
    et = epoch_jd - of.JD_REF
    p0 = horizons_state(o["hz"], epoch_jd)
    out = {"object": a.key, "variant": a.variant, "epoch_jd_tdb": epoch_jd, "n_input": len(df), "attrs": df.attrs,
           "arc_mjd_tdb": [float(df.obsTimeMJDTDB.min()), float(df.obsTimeMJDTDB.max())], "models": {}}
    t0 = time.time()
    # M2 first, with rejection; its observation set is the common set for the F-test
    seed = {"M0": [], "M1": [0.0], "M2": [0.0, 0.0, 0.0], "M3": [0.0, 0.0, 0.0]}
    r2 = of.fit_with_rejection(np.concatenate([p0, seed["M2"]]), "M2", et, d)
    common = r2["use"]
    res = {"M2": r2}
    for m in ("M0", "M1", "M3"):
        start = np.concatenate([r2["params"][:6], seed[m]])
        res[m] = of.fit_with_rejection(start, m, et, d, fixed_mask=common)
        res[m + "_own"] = of.fit_with_rejection(start, m, et, d)
    N = 2 * int(common.sum())
    for m, r in res.items():
        k = len(r["params"]); chi2 = r["chi2"]
        nb, rows = of.binned_signature(d["t"], r["res_ra"], r["res_dec"], d["sig_ra"], d["sig_dec"], r["use"])
        sd = np.sqrt(np.diag(r["cov"]))
        nu = len({row[1] for row in rows if row[5]})   # distinct flagged 10-day intervals (RA or Dec)
        rms = float(np.sqrt(np.mean(r["res_ra"][r["use"]] ** 2 + r["res_dec"][r["use"]] ** 2)))
        out["models"][m] = {"params": r["params"].tolist(), "sigma": sd.tolist(), "chi2": chi2, "k": k,
                            "n_used": r["n_used"], "n_rejected": r["n_rejected"], "rms_arcsec": rms,
                            "bic": chi2 + k * np.log(2 * r["n_used"]), "n_bins_3sigma": nb,
                            "chi2_red": chi2 / (2 * r["n_used"] - k), "cov": r["cov"].tolist(),
                            "n_bins_3sigma_unique_intervals": nu,
                            "sigma_scaled": (sd * np.sqrt(max(1.0, chi2 / (2 * r["n_used"] - k)))).tolist(),
                            "rejection_converged": r["rejection_converged"],
                            "rejected_index": np.where(~r["use"])[0].tolist(),
                            "bins": [{"comp": row[0], "t0_mjd_tdb": row[1] + 51544.5, "mean_arcsec": row[2], "se_arcsec": row[3],
                                      "n": row[4], "flag": row[5]} for row in rows]}
    c0, c2 = out["models"]["M0"]["chi2"], out["models"]["M2"]["chi2"]
    F = ((c0 - c2) / 3) / (c2 / (N - 9))
    p = float(stats.f.sf(F, 3, N - 9))
    nb0, nb2 = out["models"]["M0"]["n_bins_3sigma"], out["models"]["M2"]["n_bins_3sigma"]
    sig_rule = (nb0 >= 2) and (nb2 <= max(1, nb0 // 4))
    out["ftest_M0_vs_M2"] = {"F": F, "p": p, "dof": [3, N - 9], "dchi2": c0 - c2}
    out["binned_rule"] = {"M0_bins": nb0, "M2_bins": nb2, "pass": bool(sig_rule),
                          "interpretation": "M2 'removes' the signature if its 3-sigma bin count <= max(1, M0 count // 4)"}
    u0, u2 = out["models"]["M0"]["n_bins_3sigma_unique_intervals"], out["models"]["M2"]["n_bins_3sigma_unique_intervals"]
    sig_rule_u = (u0 >= 2) and (u2 <= max(1, u0 // 4))
    out["binned_rule_unique_intervals"] = {"M0_bins": u0, "M2_bins": u2, "pass": bool(sig_rule_u),
                                           "interpretation": "same rule, counting distinct flagged 10-day intervals (referee R1 convention; not frozen)"}
    out["NG_DETECTED"] = bool(p < 1e-4 and sig_rule)
    out["NG_DETECTED_unique_intervals"] = bool(p < 1e-4 and sig_rule_u)
    out["p_values_nominal"] = "F-test p assumes the stated absolute error model and ignores selection; not calibrated"
    out["method_gate"] = "FAIL (see summary.json); all results carry this label"
    ng_models = ["M1", "M2", "M3"]
    out["preferred_NG_model"] = min(ng_models, key=lambda m: out["models"][m]["bic"])
    out["runtime_s"] = time.time() - t0
    os.makedirs(f"{of.ROOT}/results", exist_ok=True)
    tag = a.key if a.variant == "primary" else f"{a.key}_{a.variant}"
    if a.tmin or a.tmax: tag += f"_t{int(a.tmin or 0)}-{int(a.tmax or 0)}"
    json.dump(out, open(f"{of.ROOT}/results/fit_{tag}.json", "w"), indent=1, default=float)
    print(tag, "N", out["n_input"], "F p", f"{p:.2e}", "dchi2", round(c0 - c2, 1), "bins", nb0, nb2, "DETECTED", out["NG_DETECTED"],
          "pref", out["preferred_NG_model"])
    for m in ("M0", "M1", "M2", "M3"):
        mm = out["models"][m]
        print(f"  {m} chi2 {mm['chi2']:.1f} red {mm['chi2_red']:.2f} rms {mm['rms_arcsec']:.3f} rej {mm['n_rejected']} ng",
              np.array(mm["params"][6:]), "+-", np.array(mm["sigma"][6:]))

if __name__ == "__main__":
    main()
