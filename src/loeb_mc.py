"""FREEZE L5 and L6: ecliptic-alignment and planet-approach probabilities for 3I/ATLAS.

L5: P(orbit within delta of the ecliptic plane, either sense) under (a) isotropic incoming directions and
    (b) a kinematic population (thin-disk velocity ellipsoid + solar motion, flux-weighted by v_inf).
    For a given incoming direction the orbital plane contains it; the impact-parameter azimuth is uniform.
L6: P(min distance to Venus, Mars and Jupiter all <= observed) for Sun-only hyperbolas with 3I's v_inf and q,
    random orientation from (a)/(b), perihelion time uniform within +-1 yr of the actual one.
"""
import sys, os, json
import numpy as np
import astropy.units as u
from astropy.coordinates import SkyCoord, Galactic, GeocentricTrueEcliptic, BarycentricMeanEcliptic
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import orbitfit as of

rng = np.random.default_rng(20261212)
GM = 2.9591220828559115e-4  # au^3/d^2 (Sun)
KMS = 86400 / of.AU_KM      # km/s -> au/d

# 3I elements (JPL SBDB #55, heliocentric ecliptic J2000); used only for shape/timing of the MC hyperbolas
sb = json.load(open(f"{of.ROOT}/data_raw/sbdb/3I.json"))["orbit"]["elements"]
el = {e["name"]: float(e["value"]) for e in sb if e.get("value") is not None}
E3, Q3, I3 = el["e"], el["q"], el["i"]
TP = el["tp"]
DELTA = min(I3, 180 - I3)                 # degrees from the ecliptic plane
VINF = np.sqrt(GM * (E3 - 1) / Q3) / KMS  # km/s


def ecl_unit_from_gal_uvw(U, V, W):
    """Galactic Cartesian velocity -> unit vectors in J2000 mean ecliptic."""
    c = SkyCoord(u=U, v=V, w=W, unit="km/s", frame=Galactic, representation_type="cartesian")
    e = c.transform_to(BarycentricMeanEcliptic())
    x = e.cartesian.xyz.value
    return (x / np.linalg.norm(x, axis=0)).T


def sample_incoming(n, mode):
    """Unit vectors u of the incoming velocity (direction of motion), ecliptic frame."""
    if mode == "isotropic":
        z = rng.uniform(-1, 1, n); ph = rng.uniform(0, 2 * np.pi, n)
        return np.vstack([np.sqrt(1 - z * z) * np.cos(ph), np.sqrt(1 - z * z) * np.sin(ph), z]).T, None
    # kinematic: stars' velocities relative to LSR from a thin-disk ellipsoid; ISO velocity relative to the Sun
    m = 4 * n
    U = rng.normal(0, 35, m); V = rng.normal(0, 25, m); W = rng.normal(0, 18, m)
    sun = np.array([11.1, 12.24, 7.25])
    rel = np.vstack([U - sun[0], V - sun[1], W - sun[2]]).T
    speed = np.linalg.norm(rel, axis=1)
    # flux weighting ~ v_inf, times gravitational focusing for q < q0: (1 + 2GM/(q0 v^2)), q0 = 5 au
    focus = 1 + 2 * GM / (5.0 * (speed * KMS) ** 2)
    w = speed * focus; w /= w.sum()
    pick = rng.choice(m, n, p=w)
    rel = rel[pick]
    uvec = ecl_unit_from_gal_uvw(rel[:, 0], rel[:, 1], rel[:, 2])
    return uvec, speed[pick]


def plane_normals(uvec):
    """Random impact-parameter azimuth -> orbit normal h = b x u (unit)."""
    a = np.where(np.abs(uvec[:, 2:3]) < 0.9, np.array([[0, 0, 1.0]]), np.array([[1.0, 0, 0]]))
    e1 = np.cross(uvec, a); e1 /= np.linalg.norm(e1, axis=1, keepdims=True)
    e2 = np.cross(uvec, e1)
    ph = rng.uniform(0, 2 * np.pi, len(uvec))[:, None]
    b = np.cos(ph) * e1 + np.sin(ph) * e2
    h = np.cross(b, uvec)
    return h / np.linalg.norm(h, axis=1, keepdims=True)


def inclination(h):
    return np.degrees(np.arccos(np.clip(h[:, 2], -1, 1)))


def L5(n=2_000_000):
    out = {"delta_deg_observed": DELTA, "i_deg_observed": I3}
    for mode in ("isotropic", "kinematic"):
        uvec, _ = sample_incoming(n, mode)
        i = inclination(plane_normals(uvec))
        near = (i <= DELTA) | (i >= 180 - DELTA)
        retro = i >= 180 - DELTA
        out[mode] = {"P_within_delta_either_sense": float(near.mean()), "P_retrograde_within_delta": float(retro.mean()),
                     "n": n}
    out["isotropic_analytic_either_sense"] = float(1 - np.cos(np.radians(DELTA)))
    return out


def hyperbola_positions(P, Qv, tp, times):
    """Heliocentric positions (au) on a Sun-only hyperbola with 3I's e and q; P,Q perifocal unit vectors."""
    a = Q3 / (E3 - 1)
    n = np.sqrt(GM / a ** 3)
    M = n * (times[None, :] - tp[:, None])
    H = np.arcsinh(M / E3)
    for _ in range(30):
        f = E3 * np.sinh(H) - H - M
        H -= f / (E3 * np.cosh(H) - 1)
    x = a * (E3 - np.cosh(H)); y = a * np.sqrt(E3 ** 2 - 1) * np.sinh(H)
    return x[..., None] * P[:, None, :] + y[..., None] * Qv[:, None, :]


def perifocal(uvec, h):
    th = np.arccos(-1 / E3); c, s = np.cos(th), np.sin(th)
    w = np.cross(h, uvec)
    P = -c * uvec - s * w
    Qv = -c * w + s * uvec
    return P, Qv


def planet_tracks(times):
    eph = of.ephem()
    names = ["venus", "mars", "jupiter"]
    sun = np.array([[getattr(eph.get_particle("sun", t), k) for k in "xyz"] for t in times])
    tr = {}
    for nm in names:
        xyz = np.array([[getattr(eph.get_particle(nm, t), k) for k in "xyz"] for t in times])
        tr[nm] = xyz - sun
    return tr


def eq_to_ecl(v):
    eps = np.radians(23.43927944)
    R = np.array([[1, 0, 0], [0, np.cos(eps), np.sin(eps)], [0, -np.sin(eps), np.cos(eps)]])
    return v @ R.T


def L6(n=200_000, chunk=5000):
    tp_rel = TP - of.JD_REF
    times = np.arange(tp_rel - 3 * 365.25, tp_rel + 3 * 365.25, 1.0)
    tr = {k: eq_to_ecl(v) for k, v in planet_tracks(times).items()}
    # observed (same Sun-only model, actual orientation)
    om, w_, inc = np.radians([el["om"], el["w"], el["i"]])
    def rot(om, w_, inc):
        Pv = np.array([np.cos(om) * np.cos(w_) - np.sin(om) * np.sin(w_) * np.cos(inc),
                       np.sin(om) * np.cos(w_) + np.cos(om) * np.sin(w_) * np.cos(inc), np.sin(w_) * np.sin(inc)])
        Qv = np.array([-np.cos(om) * np.sin(w_) - np.sin(om) * np.cos(w_) * np.cos(inc),
                       -np.sin(om) * np.sin(w_) + np.cos(om) * np.cos(w_) * np.cos(inc), np.cos(w_) * np.sin(inc)])
        return Pv, Qv
    Pv, Qv = rot(om, w_, inc)
    pos = hyperbola_positions(Pv[None], Qv[None], np.array([tp_rel]), times)[0]
    obs = {k: float(np.min(np.linalg.norm(pos - v, axis=1))) for k, v in tr.items()}
    out = {"observed_min_dist_au_sun_only": obs, "v_inf_kms": VINF, "q_au": Q3, "e": E3}
    for mode in ("isotropic", "kinematic"):
        hits_all = 0; hits_cond = 0; n_cond = 0; per = {k: 0 for k in tr}
        for s in range(0, n, chunk):
            m = min(chunk, n - s)
            uvec, _ = sample_incoming(m, mode)
            h = plane_normals(uvec)
            P, Qq = perifocal(uvec, h)
            tp = tp_rel + rng.uniform(-365.25, 365.25, m)
            p = hyperbola_positions(P, Qq, tp, times)
            ok = np.ones(m, bool)
            for k, v in tr.items():
                dmin = np.min(np.linalg.norm(p - v[None], axis=2), axis=1)
                hit = dmin <= obs[k]; per[k] += int(hit.sum()); ok &= hit
            i = inclination(h); near = (i <= DELTA) | (i >= 180 - DELTA)
            hits_all += int(ok.sum()); hits_cond += int((ok & near).sum()); n_cond += int(near.sum())
        # conditioned run: rejection-sample near-ecliptic orientations first (cheap), then trajectories
        need = 40_000; got = 0; c_hits = 0; c_per = {k: 0 for k in tr}
        while got < need:
            uvec, _ = sample_incoming(200_000, mode)
            h = plane_normals(uvec)
            i = inclination(h); near = (i <= DELTA) | (i >= 180 - DELTA)
            uvec, h = uvec[near], h[near]
            for s in range(0, len(h), chunk):
                uu, hh = uvec[s:s + chunk], h[s:s + chunk]
                P, Qq = perifocal(uu, hh)
                tp = tp_rel + rng.uniform(-365.25, 365.25, len(hh))
                p = hyperbola_positions(P, Qq, tp, times)
                ok = np.ones(len(hh), bool)
                for k, v in tr.items():
                    hit = np.min(np.linalg.norm(p - v[None], axis=2), axis=1) <= obs[k]
                    c_per[k] += int(hit.sum()); ok &= hit
                c_hits += int(ok.sum()); got += len(hh)
        out[mode] = {"n": n, "P_all_three": hits_all / n, "P_each": {k: v / n for k, v in per.items()},
                     "hits_all_three": hits_all,
                     "conditioned_near_ecliptic": {"n": got, "P_all_three": c_hits / got, "hits": c_hits,
                                                   "P_each": {k: v / got for k, v in c_per.items()}}}
    return out


if __name__ == "__main__":
    res = {"L5": L5(), "L6": L6()}
    os.makedirs(f"{of.ROOT}/results", exist_ok=True)
    json.dump(res, open(f"{of.ROOT}/results/loeb_mc.json", "w"), indent=1)
    print(json.dumps(res, indent=1))
