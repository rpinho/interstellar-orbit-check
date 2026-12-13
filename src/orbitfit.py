"""Orbit determination with ASSIST (DE440 + 16 asteroids) and Marsden non-gravitational terms.

Our own estimator: weighted least squares (Levenberg-Marquardt) on astrometric RA*cos(Dec), Dec residuals,
numerical central-difference partials, Carpino et al. (2003) outlier rejection (chi2 > 8 reject, < 7 re-admit).
Observation treatment (debiasing, weights, same-night deweighting) comes from grss's pure-Python helpers.
"""
import os, json, warnings
import numpy as np
import pandas as pd
import rebound, assist
from astropy.time import Time
from astropy.coordinates import EarthLocation
import astropy.units as u

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))   # repository root (src/, data_raw/, results/, data_ephem/)
LANE = ROOT  # kept for older call sites
EPH_PL = os.path.join(ROOT, "data_ephem", "linux_p1550p2650.440")
EPH_AST = os.path.join(ROOT, "data_ephem", "sb441-n16.bsp")
C_AU_D = 173.1446326846693       # speed of light, au/day
AU_KM = 149597870.7
R_EARTH_KM = 6378.137
JD_REF = 2451545.0

GR_MODELS = {
    # name: (alpha, nk, nm, nn, r0)   g(r) = alpha (r/r0)^-nm (1 + (r/r0)^nn)^-nk
    "r2": (1.0, 0.0, 2.0, 1.0, 1.0),
    "water": (0.1112620426, 4.6142, 2.15, 5.093, 2.808),
}
MODELS = {
    "M0": {"ng": [], "g": "r2"},
    "M1": {"ng": ["A1"], "g": "r2"},
    "M2": {"ng": ["A1", "A2", "A3"], "g": "r2"},
    "M3": {"ng": ["A1", "A2", "A3"], "g": "water"},
}

_EPHEM = None
def ephem():
    global _EPHEM
    if _EPHEM is None:
        _EPHEM = assist.Ephem(EPH_PL, EPH_AST)
        _EPHEM.jd_ref = JD_REF
    return _EPHEM


# ---------------------------------------------------------------- observations
def mpc_obscodes():
    """Parallax constants (lon deg, rho cos phi, rho sin phi) from the MPC list grss refreshes on import.
    A frozen copy is kept in data_raw/ObsCodes.json for reproducibility."""
    cache = os.path.join(ROOT, "data_raw", "ObsCodes.json")
    if not os.path.exists(cache):
        import grss_obs  # noqa: F401
        import grss
        src = os.path.join(os.path.dirname(grss.__file__), "fit", "codes.json")
        json.dump(json.load(open(src)), open(cache, "w"))
    d = json.load(open(cache))
    return {k: tuple(v) for k, v in d.items() if isinstance(v, list) and len(v) == 3 and (v[1] != 0 or v[2] != 0)}


def load_obs(xml_path, body_id, t_min_tdb=None, t_max_tdb=None, debias=True, deweight=True, uniform_sigma=None,
             ground_only=False):
    import grss_obs  # noqa: F401  (stubs the broken C++ extension)
    from grss_obs import fit_optical as fo
    df = fo.get_optical_obs(body_id, optical_obs_file=xml_path, t_min_tdb=t_min_tdb, t_max_tdb=t_max_tdb,
                            debias_lowres=True if debias else None, deweight=deweight, verbose=False)
    n0 = len(df)
    codes = mpc_obscodes()
    sysv = df["sys"].astype(str)
    space = ~sysv.isin(["None", "nan", "<NA>", "NaN", ""])
    ctr = pd.to_numeric(df["ctr"], errors="coerce")
    space_ok = space & sysv.isin(["ICRF_KM", "ICRF_AU"]) & ctr.isin([0, 10, 399, 499])
    if ground_only:
        space_ok &= False
    keep = df["mode"].isin(["CCD", "CMO"]) & (~space | space_ok)
    keep &= df["stn"].isin(list(codes)) | space_ok
    keep &= ~df["stn"].isin(["247", "270", "500"])  # roving, geocentric
    df = df[keep].copy().reset_index(drop=True)
    if uniform_sigma is not None:
        df["sigRA"] = uniform_sigma; df["sigDec"] = uniform_sigma; df["sigCorr"] = 0.0
    if not debias:
        df["biasRA"] = 0.0; df["biasDec"] = 0.0
    df["biasRA"] = df["biasRA"].fillna(0.0); df["biasDec"] = df["biasDec"].fillna(0.0)
    df["sigCorr"] = pd.to_numeric(df["sigCorr"], errors="coerce").fillna(0.0)
    df.attrs["n_after_grss"] = n0
    df.attrs["n_used_input"] = len(df)
    df.attrs["n_space"] = int(space_ok[keep].sum())
    return df


def observer_bary(df):
    """Barycentric ICRF position (au) of each observer at the observation time (TDB).
    Ground stations: Earth (DE440) + site vector (MPC parallax constants, astropy ITRS->GCRS).
    Space-based (A1): ADES position relative to its centre body (0 SSB, 10 Sun, 399 Earth, 499 Mars)."""
    codes = mpc_obscodes()
    eph = ephem()
    tt = df["obsTimeMJDTDB"].values + 2400000.5 - JD_REF
    out = np.zeros((len(df), 3))
    sysv = df["sys"].astype(str).values if "sys" in df else np.array(["None"] * len(df))
    space = np.isin(sysv, ["ICRF_KM", "ICRF_AU"])
    g = ~space
    if g.any():
        st = df["stn"].values[g]
        lon = np.radians([codes[s][0] for s in st])
        rc = np.array([codes[s][1] for s in st]); rs = np.array([codes[s][2] for s in st])
        x = R_EARTH_KM * rc * np.cos(lon); y = R_EARTH_KM * rc * np.sin(lon); z = R_EARTH_KM * rs
        t = Time(df["obsTimeMJD"].values[g], format="mjd", scale="utc")
        loc = EarthLocation.from_geocentric(x * u.km, y * u.km, z * u.km)
        gpos, _ = loc.get_gcrs_posvel(t)
        topo = np.vstack([gpos.x.to(u.km).value, gpos.y.to(u.km).value, gpos.z.to(u.km).value]).T / AU_KM
        earth = np.array([[getattr(eph.get_particle("earth", ti), c) for c in "xyz"] for ti in tt[g]])
        out[g] = earth + topo
    if space.any():
        names = {399: "earth", 499: "mars", 10: "sun"}
        idx = np.where(space)[0]
        for i in idx:
            pos = np.array([float(df["pos1"].values[i]), float(df["pos2"].values[i]), float(df["pos3"].values[i])])
            if sysv[i] == "ICRF_KM":
                pos = pos / AU_KM
            c = int(float(df["ctr"].values[i]))
            base = np.zeros(3) if c == 0 else np.array([getattr(eph.get_particle(names[c], tt[i]), k) for k in "xyz"])
            out[i] = base + pos
    return out


# ---------------------------------------------------------------- dynamics
def _propagate(state, ng, gmodel, epoch_t, times):
    """Return barycentric positions and velocities at `times` (ASSIST time units), from state at epoch_t."""
    times = np.asarray(times)
    out_r = np.empty((len(times), 3)); out_v = np.empty((len(times), 3))
    order = np.argsort(times)
    fwd = order[times[order] >= epoch_t]
    bwd = order[times[order] < epoch_t][::-1]
    for idx, sign in ((fwd, 1), (bwd, -1)):
        if len(idx) == 0:
            continue
        sim = rebound.Simulation()
        sim.t = epoch_t
        sim.add(x=state[0], y=state[1], z=state[2], vx=state[3], vy=state[4], vz=state[5])
        sim.dt = sign * 1.0
        sim.ri_ias15.adaptive_mode = 2
        ex = assist.Extras(sim, ephem())
        a, nk, nm, nn, r0 = GR_MODELS[gmodel]
        ex.alpha, ex.nk, ex.nm, ex.nn, ex.r0 = a, nk, nm, nn, r0
        ex.particle_params = np.array([ng[0], ng[1], ng[2]], dtype=float)
        for i in idx:
            ex.integrate_or_interpolate(times[i])
            p = sim.particles[0]
            out_r[i] = (p.x, p.y, p.z); out_v[i] = (p.vx, p.vy, p.vz)
        ex.detach(sim) if hasattr(ex, "detach") else None
    return out_r, out_v


def predict(params, model, epoch_t, t_obs, obs_pos):
    """Astrometric RA, Dec (radians) with light-time iteration (two passes + linear correction)."""
    state = params[:6]
    ng = np.zeros(3)
    for k, name in enumerate(MODELS[model]["ng"]):
        ng[["A1", "A2", "A3"].index(name)] = params[6 + k]
    g = MODELS[model]["g"]
    r, v = _propagate(state, ng, g, epoch_t, t_obs)
    tau0 = np.linalg.norm(r - obs_pos, axis=1) / C_AU_D
    r, v = _propagate(state, ng, g, epoch_t, t_obs - tau0)
    tau1 = np.linalg.norm(r - obs_pos, axis=1) / C_AU_D
    r = r + v * (tau0 - tau1)[:, None]
    rho = r - obs_pos
    ra = np.arctan2(rho[:, 1], rho[:, 0]) % (2 * np.pi)
    dec = np.arcsin(rho[:, 2] / np.linalg.norm(rho, axis=1))
    return ra, dec


def residuals_arcsec(params, model, epoch_t, d):
    ra, dec = predict(params, model, epoch_t, d["t"], d["obs_pos"])
    dra = (d["ra"] - ra + np.pi) % (2 * np.pi) - np.pi
    res_ra = dra * np.cos(d["dec"]) * 206264.80624709636 - d["bias_ra"]
    res_dec = (d["dec"] - dec) * 206264.80624709636 - d["bias_dec"]
    return res_ra, res_dec


def whiten(res_ra, res_dec, d):
    """Whitened residual vector using each observation's 2x2 covariance."""
    s1, s2, rho = d["sig_ra"], d["sig_dec"], d["sig_corr"]
    w1 = res_ra / s1
    w2 = (res_dec / s2 - rho * w1) / np.sqrt(1 - rho ** 2)
    return w1, w2


# ---------------------------------------------------------------- fitting
def build_data(df):
    return {
        "t": df["obsTimeMJDTDB"].values + 2400000.5 - JD_REF,
        "ra": np.radians(df["ra"].values), "dec": np.radians(df["dec"].values),
        "bias_ra": df["biasRA"].values, "bias_dec": df["biasDec"].values,
        "sig_ra": df["sigRA"].values.astype(float), "sig_dec": df["sigDec"].values.astype(float),
        "sig_corr": np.clip(df["sigCorr"].values.astype(float), -0.99, 0.99),
        "obs_pos": observer_bary(df),
    }


def _sub(d, mask):
    return {k: (v[mask] if isinstance(v, np.ndarray) and len(v) == len(mask) else v) for k, v in d.items()}


STEP = np.array([1e-8] * 3 + [1e-10] * 3 + [1e-11] * 3)


def lm_fit(p0, model, epoch_t, d, max_iter=30, tol=1e-4):
    p = np.array(p0, float)
    npar = len(p)
    lam = 1e-3
    def chi_vec(pp):
        ra, de = residuals_arcsec(pp, model, epoch_t, d)
        w1, w2 = whiten(ra, de, d)
        return np.concatenate([w1, w2])
    r = chi_vec(p); chi2 = r @ r
    for it in range(max_iter):
        J = np.empty((len(r), npar))
        for k in range(npar):
            h = STEP[k] * max(1.0, abs(p[k]) / 1e-2 if k < 6 else 1.0)
            pp = p.copy(); pp[k] += h; rp = chi_vec(pp)
            pm = p.copy(); pm[k] -= h; rm = chi_vec(pm)
            J[:, k] = -(rp - rm) / (2 * h)
        A = J.T @ J; b = J.T @ r
        improved = False
        for _ in range(10):
            dp = np.linalg.solve(A + lam * np.diag(np.diag(A)), b)
            pn = p + dp; rn = chi_vec(pn); chin = rn @ rn
            if chin < chi2:
                lam = max(lam / 10, 1e-9); improved = True; break
            lam *= 10
        if not improved:
            break
        rel = (chi2 - chin) / chi2
        p, r, chi2 = pn, rn, chin
        if rel < tol:
            break
    J = np.empty((len(r), npar))
    for k in range(npar):
        h = STEP[k] * max(1.0, abs(p[k]) / 1e-2 if k < 6 else 1.0)
        pp = p.copy(); pp[k] += h; pm = p.copy(); pm[k] -= h
        J[:, k] = -(chi_vec(pp) - chi_vec(pm)) / (2 * h)
    cov = np.linalg.inv(J.T @ J)
    return p, chi2, cov


def fit_with_rejection(p0, model, epoch_t, d_all, max_rounds=8, fixed_mask=None):
    """Carpino et al. 2003: reject chi2_i > 8, re-admit < 7, iterate. fixed_mask freezes the observation set."""
    n = len(d_all["t"])
    use = np.ones(n, bool) if fixed_mask is None else fixed_mask.copy()
    p = np.array(p0, float)
    converged = fixed_mask is not None
    for rnd in range(max_rounds if fixed_mask is None else 1):
        p, chi2, cov = lm_fit(p, model, epoch_t, _sub(d_all, use))
        if fixed_mask is not None:
            break
        ra, de = residuals_arcsec(p, model, epoch_t, d_all)
        w1, w2 = whiten(ra, de, d_all)
        ci = w1 ** 2 + w2 ** 2
        new = use.copy()
        new[use & (ci > 8)] = False
        new[~use & (ci < 7)] = True
        if np.array_equal(new, use):
            converged = True
            break
        use = new
    if not converged:   # mask changed in the last round: refit on the final mask so params match it
        p, chi2, cov = lm_fit(p, model, epoch_t, _sub(d_all, use))
    ra, de = residuals_arcsec(p, model, epoch_t, d_all)
    return {"params": p, "chi2": float(chi2), "cov": cov, "use": use, "res_ra": ra, "res_dec": de,
            "n_used": int(use.sum()), "n_rejected": int((~use).sum()), "rejection_converged": bool(converged)}


def binned_signature(t, res_ra, res_dec, sig_ra, sig_dec, use, width=10.0):
    """10-day bins: count bins whose weighted mean residual (RA or Dec) exceeds 3 standard errors."""
    t = t[use]; out = 0; rows = []
    for comp, res, sig in (("ra", res_ra[use], sig_ra[use]), ("dec", res_dec[use], sig_dec[use])):
        edges = np.arange(t.min(), t.max() + width, width)
        idx = np.digitize(t, edges)
        for b in np.unique(idx):
            m = idx == b
            if m.sum() < 3:
                continue
            w = 1 / sig[m] ** 2
            mu = np.sum(w * res[m]) / np.sum(w); se = 1 / np.sqrt(np.sum(w))
            # empirical floor: scatter-based standard error
            se = max(se, np.std(res[m], ddof=1) / np.sqrt(m.sum()))
            flag = bool(abs(mu) > 3 * se)
            out += flag
            rows.append((comp, float(edges[b - 1]) if b - 1 < len(edges) else float("nan"), float(mu), float(se), int(m.sum()), flag))
    return out, rows
