# Response to referee round 1 (verdict REVISE)

FATAL items:
1. Pre-registration and bin convention. REPORT top and README now say the protocol came before the logged analysis
   downloads, not before any data: the prior-art step had queried MPC record counts and dates for 3I. A1 is marked
   post-outcome for 1I (FREEZE_AMENDMENTS note). Both bin conventions are reported for every fit
   (`binned_rule_unique_intervals`, `NG_DETECTED_unique_intervals`); under distinct intervals 3I is 28 -> 8 and fails.
   The failed gate is unchanged and appears in every fit JSON (`method_gate`).
2. Weight sensitivity and F-test. The 3I ADES-weight row (A1 3.12 ± 0.08) and 2I ADES row are in §4.3; A1 is described
   as varying 3.1-4.4 across weighting. The "anti-conservative F-test" statement is withdrawn (§3.2); all p-values are
   labelled nominal, in REPORT and in the JSONs (`p_values_nominal`).
3. Physics. §5.4 separates the frozen water scenario from total mass loss and from the secondhand 13% claim, and adds
   the momentum integral (Δv 4.2 m/s, 2.0% at 210 m/s). §5.3 states the implied radius 0.8 km is below the adopted
   interval and that timing and direction are not tested. §5.7 adds the corrected CO limit (Seligman et al. 2021):
   CO needs 22 x the limit; and the water energy budget.
4. Planet approaches. §5.6 says our statistic is distances, theirs longitudes; "mostly a consequence" is removed; exact
   95% intervals and the intersection vs. marginal distinction are given (`loeb_intervals` in summary.json).

NON-FATAL items:
5. run_all.sh checksum step fixed ((cd data_raw && shasum -a 256 -c -)), REFRESH=1 separates re-fetching. Fit JSONs
   now save rejected indices, bin tables, convergence flags, and scaled errors; rejection refits on the final mask
   when the last round changed it (primary results unchanged; ADES variants moved < 0.12 sigma).
6. Dates, counts, HST weights, rounding (3.40), MJD 60977 definition, 1-in-290 vs 1-in-260, 1I M3 row and JPL
   comparison, Królikowska et al. citation, README referee link: corrected.
Not done: the referee's suggestions to calibrate p-values by simulation and to integrate the measured Q(t) time series;
listed as limitations.
