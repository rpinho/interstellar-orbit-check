"""FREEZE rocket-effect consistency (3I), mass-loss fraction, and the 1I requirements table.

All physical inputs are the ranges frozen in FREEZE.md before any fit.
"""
import sys, os, json, itertools
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import orbitfit as of

AUD2_MS2 = of.AU_KM * 1e3 / 86400.0 ** 2   # au/d^2 -> m/s^2
AMU = 1.66053906660e-27
KB = 1.380649e-23


def ng_total(fit, model="M2"):
    m = fit["models"][model]
    A = np.array(m["params"][6:9]); C = np.array(m["cov"])[6:9, 6:9]
    a = np.linalg.norm(A)
    J = A / a
    return a, float(np.sqrt(J @ C @ J)), A.tolist()


def rocket_3I(fit):
    sb = json.load(open(f"{of.ROOT}/data_raw/sbdb/3I.json"))["orbit"]["elements"]
    q = float([e["value"] for e in sb if e["name"] == "q"][0])
    a1au, sa, A = ng_total(fit)
    a_q = a1au / q ** 2 * AUD2_MS2; s_q = sa / q ** 2 * AUD2_MS2
    grid = []
    for Q, v, f, R, rho in itertools.product([4e28, 1e29, 3.2e29], [500, 700, 1000], [0.1, 0.3, 0.5],
                                             [1.1e3, 1.3e3, 1.5e3], [300, 500, 1000]):
        M = 4 / 3 * np.pi * R ** 3 * rho
        grid.append(f * Q * 18 * AMU * v / M)
    grid = np.array(grid)
    Mc = 4 / 3 * np.pi * 1.3e3 ** 3 * 500
    central = 0.3 * 1e29 * 18 * AMU * 700 / Mc
    # implied nucleus mass from the fit (Sosa & Fernandez style) for the central Q, v, f
    M_impl = 0.3 * 1e29 * 18 * AMU * 700 / a_q
    R_impl = (3 * M_impl / (4 * np.pi * 500)) ** (1 / 3)
    # mass-loss fraction (order of magnitude): Q(r) = Q0 (r/1.4)^-2 for r <= 3 au over the passage
    sim_r = []
    e = float([x["value"] for x in sb if x["name"] == "e"][0])
    GM = 2.9591220828559115e-4; aa = q / (e - 1); n = np.sqrt(GM / aa ** 3)
    t = np.linspace(-400, 400, 80001)  # days from perihelion
    H = np.arcsinh(n * t / e)
    for _ in range(40):
        H -= (e * np.sinh(H) - H - n * t) / (e * np.cosh(H) - 1)
    r = aa * (e * np.cosh(H) - 1)
    act = r <= 3.0
    frac = {}
    for Q0 in (4e28, 1e29, 3.2e29):
        Qt = np.where(act, Q0 * (r / 1.4) ** -2, 0.0)
        mloss = np.trapezoid(Qt, t * 86400) * 18 * AMU
        frac[f"Q0={Q0:.1e}"] = {"mass_lost_kg": float(mloss),
                               "fraction_of_M_rho500_R1.3km": float(mloss / Mc),
                               "fraction_range_rho300-1000_R1.1-1.5km": [
                                   float(mloss / (4 / 3 * np.pi * 1.5e3 ** 3 * 1000)),
                                   float(mloss / (4 / 3 * np.pi * 1.1e3 ** 3 * 300))]}
    # Not frozen (added after referee R1): total velocity change from the fitted |A| r^-2 law inside 3 au, and the
    # mass fraction it needs for a constant effective exhaust speed v_eff = f * v (small-loss rocket equation).
    dv = float(np.trapezoid(np.where(act, a1au * AUD2_MS2 / r ** 2, 0.0), t * 86400))
    veff = {"min_f0.1_v500": 50.0, "central_f0.3_v700": 210.0, "max_f0.5_v1000": 500.0}
    dv_frac = {k: dv / v for k, v in veff.items()}
    return {"q_au": q, "A_M2_au_d2": A,
            "delta_v_fit_inside_3au_ms": dv, "mass_fraction_needed_for_delta_v": dv_frac,
            "implied_radius_inside_adopted_1.1-1.5km": bool(1.1e3 <= R_impl <= 1.5e3), "A_total_1au_au_d2": a1au, "A_total_1au_sigma": sa,
            "a_perihelion_ms2": a_q, "a_perihelion_sigma_ms2": s_q,
            "a_perihelion_over_solar_gravity": a_q / (2.959122e-4 * AUD2_MS2 / q ** 2),
            "rocket_grid_ms2": {"min": float(grid.min()), "max": float(grid.max()), "median": float(np.median(grid)),
                                "central": central, "n": len(grid)},
            "CONSISTENT": bool(grid.min() <= a_q <= grid.max()),
            "fit_over_central": a_q / central,
            "implied_mass_kg_central": M_impl, "implied_radius_m_rho500": R_impl,
            "mass_loss": frac}


def table_1I(fit):
    a1au, sa, A = ng_total(fit, "M1")
    a1 = a1au * AUD2_MS2  # at 1 au
    S = 1361.0; c = 2.99792458e8
    sail = {"area_to_mass_m2_per_kg_absorbing": a1 * c / S, "areal_density_g_cm2_absorbing": S / (a1 * c) * 0.1,
            "area_to_mass_m2_per_kg_reflecting": a1 * c / (2 * S), "areal_density_g_cm2_reflecting": 2 * S / (a1 * c) * 0.1}
    rows = []
    for sp, mu in (("H2O", 18), ("CO", 28), ("CO2", 44), ("N2", 28), ("H2", 2)):
        v = np.sqrt(8 * KB * 200 / (np.pi * mu * AMU))
        for R in (40, 110):
            for rho in (500, 2000):
                M = 4 / 3 * np.pi * R ** 3 * rho
                Q1 = a1 * M / (0.5 * mu * AMU * v)
                row = {"species": sp, "R_m": R, "rho_kg_m3": rho, "v_ms": v, "Q_needed_1au": Q1,
                       "Q_needed_1.8au_r^-2": Q1 / 1.8 ** 2}
                if sp == "H2O":   # sublimation power / intercepted sunlight at 1 au (51 kJ/mol); added after referee R1
                    row["sublimation_power_over_absorbed_sunlight"] = Q1 / 6.02214076e23 * 51e3 / (np.pi * R ** 2 * S)
                rows.append(row)
    return {"A1_M1_au_d2": a1au, "A1_sigma": sa, "a_1au_ms2": a1, "sail": sail, "outgassing": rows,
            "spitzer_CO2_limit_1.8au": 9e22,
            "spitzer_CO_limit_corrected": 9e23,   # Seligman et al. 2021 (arXiv:2107.06834) correction of Trilling et al. 2018
            "min_needed_over_limit_1.8au": {
                "CO2": min(r["Q_needed_1.8au_r^-2"] for r in rows if r["species"] == "CO2") / 9e22,
                "CO": min(r["Q_needed_1.8au_r^-2"] for r in rows if r["species"] == "CO") / 9e23}}


if __name__ == "__main__":
    f3 = json.load(open(f"{of.ROOT}/results/fit_3I.json"))
    f1 = json.load(open(f"{of.ROOT}/results/fit_1I.json"))
    res = {"rocket_3I": rocket_3I(f3), "oumuamua": table_1I(f1)}
    json.dump(res, open(f"{of.ROOT}/results/rocket.json", "w"), indent=1)
    print(json.dumps(res, indent=1)[:4000])
