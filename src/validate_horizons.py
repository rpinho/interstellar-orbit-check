"""Validate predict(): JPL Horizons astrometric RA/Dec for station 703 vs ours, same state, gravity-only, near epoch."""
import sys, numpy as np, pandas as pd
sys.path.insert(0, ".")
import orbitfit as of
from astroquery.jplhorizons import Horizons
from astropy.time import Time
obj = sys.argv[1] if len(sys.argv) > 1 else "2024 YR4"
epoch_jd = float(sys.argv[2]) if len(sys.argv) > 2 else 2460700.5
h = Horizons(id=obj, location="@0", epochs=[epoch_jd], id_type="smallbody").vectors(refplane="earth")
p0 = np.array([h["x"][0], h["y"][0], h["z"][0], h["vx"][0], h["vy"][0], h["vz"][0]])
jds = epoch_jd + np.array([-20, -5, -1, 0.3, 2, 7, 20])
eph = Horizons(id=obj, location="703", epochs=list(jds), id_type="smallbody").ephemerides(extra_precision=True)
utc = Time(jds, format="jd", scale="utc")
df = pd.DataFrame({"stn": ["703"] * len(jds), "obsTimeMJD": utc.mjd, "obsTimeMJDTDB": utc.tdb.mjd})
obs_pos = of.observer_bary(df)
ra, dec = of.predict(p0, "M0", epoch_jd - of.JD_REF, df["obsTimeMJDTDB"].values + 2400000.5 - of.JD_REF, obs_pos)
dra = ((np.radians(eph["RA"]) - ra + np.pi) % (2*np.pi) - np.pi) * np.cos(dec) * 206265
ddec = (np.radians(eph["DEC"]) - dec) * 206265
for j, a, b in zip(jds - epoch_jd, dra, ddec): print(f"dt {j:+6.1f} d  dRA* {a:+.3f}\"  dDec {b:+.3f}\"")
