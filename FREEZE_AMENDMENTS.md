# FREEZE amendments — Check B

## A1 (2026-12-12 ~20:02 local, committed 117a2b9; after a single test fit of 1I only; no other object fitted)
Change: include space-based optical observations whose ADES record gives the observer position
(`sys` = ICRF_KM or ICRF_AU, centre Earth, Mars, Sun or barycentre), with that position used as the observer.
Ground-only becomes a sensitivity run.

Why: FREEZE §1 excluded all space-based observers. That throws away the 30 HST positions of 1I, which carry its
late arc (to January 2018) and much of Micheli et al.'s detection; JPL and the MPC fit them. "Normal first"
says use them.

What had been seen when this was decided (disclosed): a ground-only test fit of 1I (192 observations, 4 rejected):
M0 chi2 164.6; M1 chi2 122.3, A1 = 1.86e-7 ± 0.23e-7 au/d²; M2 chi2 119.9 with A1–A3 all within 1.5 sigma of 0.
No other object had been fitted, and no 3I or control outcome had been seen.
The prediction code was also validated against JPL Horizons astrometric RA/Dec for 2024 YR4 from station 703
over ±20 days from the state epoch: differences < 0.001″ (src/validate_horizons.py).

## Note added after referee round 1 (post-outcome; changes no rule)
- A1 was decided after the ground-only 1I test fit above, so it is a post-outcome amendment for 1I. The 1I
  detection with HST depends on it; the ground-only 1I result (not detected) is reported beside it.
- The 164.6 above is M0's own-mask chi2; on M2's mask M0 has chi2 187.0.
- The FREEZE did not say whether biased bins count RA and Dec separately. The code counts them separately; the
  results now also report distinct 10-day intervals. For 3I the two conventions give different calls (45 -> 8 passes,
  28 -> 8 fails). Both are reported; neither is chosen after the fact.
- The FREEZE says it was committed "before any data". Before it, the prior-art step had queried the MPC for 3I
  record counts and dates (PRIOR_ART.md); no orbit had been fitted.
