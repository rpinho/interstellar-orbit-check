# Independent referee report, round 2

## Executive assessment

**All four round-1 release blockers are resolved. The method gate still fails.** I recommend acceptance as a replication and sensitivity study. My independent fixed-mask fits recover the large improvement over gravity alone for 3I and 1I and reproduce the positive control 2I. For 3I, counting coordinate flags gives a pass and counting distinct intervals gives a failure. Weighting changes A1 by about 29%, and the split arcs give opposite signs for A2. For 1I the formal detection depends on adding HST after the ground-only test.

The water grid shows weak compatibility in magnitude. Timing, direction and observed total mass loss remain untested. Independent simulations support the reported distance probabilities within sampling uncertainty. The published longitude calculation asks a different question. Neither analysis establishes odds of technology or life.

The main remaining corrections concern mislabeled bin dates, unconverged sensitivity masks, the distinction between a frozen objective and a substitute water model, and a few numerical and attribution details. None changes the main conclusions.

## Scope and round-1 disposition

I read the documents, launcher, history, referee exchange and eight source files, parsed all 19 result JSONs and verified all 14 SHA-256 entries from data_raw. I used the supplied Python environment and ephemerides. Audit programs are in `_referee_audit/`. The host denied the priority adjustment on `nice -n 15` invocations. I limited numerical threads and used small batches. I did not refresh the raw observations or run the full launcher over the submitted outputs. The local refits share grss preprocessing, ASSIST and the authors' retained indices. They test estimation conditional on selection. They do not independently establish the clipping history.

| R1 issue | Round-2 finding |
|---|---|
| FATAL 1, provenance and bins | Resolved in both public documents and the amendment note. Every fit now records both decisions and the failed gate. The history supports only the narrower chronology below. |
| FATAL 2, sensitivity and F | Resolved. Both omitted ADES rows are present and numerically supported. The claims about formal accuracy and Apophis have been corrected. Fit files label p-values nominal. |
| FATAL 3, physics | Resolved. The revised report discloses the missing timing test, radius discrepancy, water-only extrapolation and secondhand claim. The new momentum, CO and energy results check out in rocket.json and summary.json. One protocol label still needs correction. |
| FATAL 4, encounters | Resolved. Section 5.6 distinguishes events, reports intervals and withdraws the causal inference. The new summary fields agree with the counts. |
| NON-FATAL 5 and 6 | Substantial progress. The checksum step works, the referee link exists, the masks and scaled errors are available and the major transcription issues are fixed. Remaining qualifications follow. |

## (a) Registration and decision rule

The answer to “before any astrometry?” is **no** on this record. PRIOR_ART §1.3 describes receipt of 8,515 OBS80 lines including dates and monthly counts. Report the return explicitly even if only counts were used. Commit bf6a130 at 19:59:28 EST precedes the earliest logged XML completions at 00:59:58 UTC the next day by 30 s. The fetcher timestamps completed writes. Request starts, absence of earlier fits and exact visibility of data cannot be authenticated from a text log. The README and REPORT now convey the essential distinction.

Commit 117a2b9 at 20:03:08 precedes the primary results commit at 20:10:47. The reason for A1 is sound. The 30 HST points extend 1I from November 23 to January 2. The disclosed ground-only run has 192 eligible, 188 retained, M0 own/common χ² 164.623/186.998, M1 122.312 and M2 119.898. The change is explicitly post-outcome for 1I. The claim that no other fit preceded it remains self-reported.

The quarter-count rule is a fair exploratory operational definition. It allows one of two flags to remain and ignores whether the flagged epochs changed. Neither that threshold nor the coordinate convention, minimum three measurements, first-retained origin or scatter floor was fully specified. With a literal zero-remaining rule 3I and 2I both fail. With the implemented threshold 3I gives 45 → 8 against 11 or 28 → 8 against 7. Both are now prominent. The phrase “neither is chosen after the fact” in the amendment should say that both are displayed without choosing a winner. The distinct-interval analysis was added after the outcomes.

## (b) Independent orbit determination

`solve.py` reads the XML through grss, constructs ITRS sites and transforms them to GCRS, adds DE440 centres at reception, and propagates with its own two-direction ASSIST loop. I initialized from the stored six-state M2 orbit with zero extra acceleration, iterated emission times, held them fixed within each numerical Jacobian and updated them between SVD differential corrections. No submitted optimizer or prediction routine was used. These are local solutions. Units for the last column are 10⁻⁸ au d⁻².

| Object | Retained | My M0 → M2 χ² | My two-coordinate RMS in arcsec | My M2 A1, A2, A3 |
|---|---:|---:|---:|---|
| 3I | 8195 | 15747.714 → 4197.946 | 1.29394 → 0.76999 | 4.37402, 3.14404, −0.68432 |
| 2I | 3165 | 4151.945 → 3572.974 | 1.21472 → 1.13442 | 4.42579, 2.67007, 0.24702 |
| 1I | 218 | 379.281 → 123.941 | 1.19107 → 0.55272 | 9.327, −10.706, −8.595 |

All components agree within 0.06 quoted σ. My 3I errors are 0.06369, 0.11113 and 0.01387. My 1I M1 is (2.15386 ± 0.13509) × 10⁻⁷ au d⁻². The small difference in 1I M2 χ² reflects room for further optimization in a strongly correlated fit.

- The submitted light-time velocity correction has the right sign. There is no explicit 1 ms stopping test. My higher-precision rerun of validate_horizons.py for station 703 gives a maximum absolute component of 0.00007157″ over seven YR4 dates within ±20 days. This tests short-term gravity-only predictions.
- East longitude and MPC parallax factors multiply 6378.137 km. Space offsets in km are divided by 149597870.7, AU offsets are unchanged. For 3I I get 46 km and four AU positions, 33 retained. The supplied 3I sample exercises Earth-centred offsets. The other centre branches are plausible by inspection.
- Wrapped observed minus calculated RA times cos(observed Dec), followed by subtraction of the RA bias in arcseconds, and the analogous Dec subtraction are correct. The triangular whitening matches the stated covariance. RMS measures total angular separation. It should not be compared directly to SBDB normalized RMS.
- One au d⁻² is 20.04001 m s⁻². The inverse square and water laws give 1 and 1.00000000235 at 1 au. There is no fitted delay. The reported scaled errors implement the requested floor at unit reduced χ². The stored covariance matrix remains unscaled.

## (c) Controls and inference

2I passes with 19 → 3 coordinate flags and 17 → 3 intervals. A1 differs by −0.955 combined σ from 2I #54, which includes a −65.13 d delay. C/2023 A3 fails both ways on 9,124 retained measurements over 4.19 years. Δχ² is 22607.64 and RMS falls from 1.994″ to 0.986″. M2 leaves 59 coordinate flags and 47 intervals. M3 leaves 47 coordinate flags. M3 A1 differs from #113 by 8.12% or 4.88 combined σ. It satisfies only the percentage clause. Matching M3 to the water solution is reasonable although the freeze refers to M2 comparisons. M2 also passes the percentage clause. There is no change to the failed gate. The revised text correctly declines to infer that a single failure proves excessive strictness. Photocentre shifts, activity changes, error correlations and dynamics remain confounded.

YR4 and the Apophis year are reasonable checks for large spurious signals. Their A1 scores are −0.039 and −0.886 σ. Apophis #220 has long-arc A2 of −2.90 × 10⁻¹⁴ au d⁻², far below this window's 3.02 × 10⁻¹¹ uncertainty. Neither asteroid calibrates comet biases or a 10⁻⁴ tail. Apophis Δχ² 3.3625 and reduced χ² 0.134 give nominal F p = 1.518 × 10⁻⁵ versus the known-scale χ²₃ tail 0.339. Its one flag persists. A common scale cancels from F. The revised explanation is right, though the boilerplate “assume the stated absolute error model” should specify relative weights and a common unknown scale for F. Selection on M2 and tracklet correlations still preclude calibrated significance.

## (d) Literature and sensitivity

I checked the archived SBDB solutions and [Spada et al., Table 3 and JPL comparison](https://arxiv.org/pdf/2603.00782). In the same units as (b), the three reference triples are

| Reference | A1, A2, A3 | Approximate combined σ differences, ours minus reference |
|---|---|---|
| 3I #55 | 4.618, −0.956, −0.829 | −0.50, +17.84, +0.88 |
| 3I #54 via Spada | 5.320, 1.148, −0.6854 | −6.87, +8.28, +0.05 |
| Spada ng1 | 4.941, 1.801, −0.762 | −5.85, +9.43, +4.54 |

A1 and A3 pass the stated disjunction in all three comparisons. A2 fails all three. The summary uses rounded Spada inputs, changing scores slightly. Shared data and dissimilar models limit the meaning of these scores. The temporary JWST #55 uses 117 observations over 378 days, October 3, 2025 to October 16, 2026, and DT = 28.465 d. “Short-arc” is misleading since it spans more days than this MPC sample. It is sparse and differently timed. 3I #54 has DT = 9.479 d.

The split at MJD 60977.0 precedes perihelion by 0.442 d but falls in the observation gap from October 8 to October 29 at 12:11 TDB. A2 changes from +17.101 ± 4.174 to −4.000 ± 1.047, a 4.90 σ split. Withholding a physical A2 is prudent. Spada found incompatible solutions overall. Their own A2 split, +2.826 ± 2.395 versus −5.297 ± 5.030, is only about 1.46 σ. Avoid implying replication of a significant A2 reversal specifically.

My `variant.py` fixed-mask ADES estimates are (3.1313, 3.6582, −0.70755) for 3I and (4.4578, 2.4366, 0.20886) for 2I, within 0.09 σ of the revised values. I count 5,467 and 970 weight replacements. The archived masks reject 1,404 and 810 respectively. Both M2 rejection flags are false for convergence. Replacing errors after deweighting also changes the effective nightly weights. The 3I ADES A1 fails the percentage test against #55 and Spada, though it narrowly clears the separate 3σ clause against #55. The full-arc A3 range is stable at −0.71 to −0.67. The pre/post estimates are less stable.

[Micheli et al.](https://www.eso.org/public/archives/releases/sciencepapers/eso1820/eso1820a.pdf#page=4) give 4.92 ± 0.16 × 10⁻⁶ m s⁻², or 2.4551 ± 0.0798 × 10⁻⁷ au d⁻². M1 is 12.27% low, 1.92 combined σ. Against #16 (CO-like law), M1 and M2 A1 differ by 1.67 and 1.37 σ. M2 against Micheli is about 1.16 σ. My 30 HST points have 20 weights expressed as 1.414″ errors and ten as 1.000″, M1 RMS 0.1815″. Reassigning 0.02″ gives 2.44874 × 10⁻⁷ and 0.01955″ RMS, confirming the sensitivity. There are zero 1I ADES replacements.

## (e) Recoil and mass loss

[Combi et al.](https://arxiv.org/pdf/2512.22354) and [Tan et al.](https://arxiv.org/pdf/2601.15443) support the high and low water rates, 3.17 × 10²⁹ and about 4 × 10²⁸ s⁻¹, from overlapping SWAN data. [Hui et al.](https://arxiv.org/pdf/2601.21569) support a radius of 1.3 ± 0.2 km at albedo 0.04 and motivate the 700 m/s, 500 kg/m³ and efficiency 0.5 scenario. The wider ranges are plausible assumptions. Their endpoints, particularly efficiency 0.1, lack specific sourcing. PRIOR_ART §7 recommends different speed and efficiency ranges. The central values are scenario choices.

The norm 5.42997 × 10⁻⁸ au d⁻² gives 5.95310 × 10⁻⁷ m s⁻² at q, or 1.835 × 10⁻⁴ of solar gravity. Evaluating fQmv/M at the extremes and centre gives 4.229 × 10⁻⁹, 2.859 × 10⁻⁶ and 1.364 × 10⁻⁷ m s⁻². The ratio to the centre is 4.364. Even the most favorable low-Q case reaches only 3.57 × 10⁻⁷. Inversion gives 1.054 × 10¹² kg and 796 m, below the radius interval. The revised “weak” characterization is justified. Distributed coma production and inclusion of the unstable A2 in the norm matter. No directional or timing test follows.

I integrated analytically using p = q(1+e), h = √(GM p), ν = acos[(p/3−1)/e], and ∫dt/r² = 2ν/h inside 3 au. With the 1.4 au normalization this yields 9.114 × 10⁹ to 7.291 × 10¹⁰ kg, 0.0645–4.359% overall and 0.198–1.584% centrally. The freeze promised integration of literature Q(t) over observed activity. The symmetric law and 3 au cutoff are a substitute despite the “Water scenario (frozen)” label. The text clearly discloses what was actually done, making this a correctable labeling issue.

Integrating acceleration magnitude gives a scalar expenditure of 4.23203 m/s. The reported 0.846%, 2.015% and 8.464% use the small-loss approximation Δv/u. Exact initial-mass fractions 1−exp(−Δv/u) are 0.843%, 1.995% and 8.116% for u = 500, 210 and 50 m/s. Central water production at the central mass alone gives about 0.50%, so the 2% is a requirement under assumed efficiency, not that water prediction. [Frincke & Seligman](https://arxiv.org/abs/2606.01377) give 0.40–1.25% from gas plus additional dust erosion. The revised treatment appropriately leaves the secondhand 13% lower bound unresolved.

## (f) Orientations and encounters

With unit inbound velocity u and perpendicular impact direction b, h = b × u contains no component along u. For w = h × u, C = 1/e and S = √(1−C²), the code gives P = Cu−Sw and Q = Su+Cw. Thus P × Q = h and CP+SQ = u at the inbound limit. Hyperbolic Kepler signs check out. Sun subtraction followed by a negative 23.43927944° rotation about x converts DE440 equatorial positions to ecliptic coordinates as required.

Uniform poles give 1−cos(4.75968784°) = 0.344851% for both caps and 0.172426% retrograde. The simulations give 0.34505% and 0.1733%. The simple disk model subtracts the Sun's velocity with the correct sign and weights flux by v[1+2GM/(5 au v²)]. In `kin.py` I integrated over impact azimuth at fixed incoming ecliptic latitude using four million independent Gaussian velocities. I get 0.38383% either sense against 0.385%. This supports the rounded 12% increase. The dispersions and 5 au cutoff are assumptions. The fixed-speed encounter simulation borrows the directional marginal, as the revision acknowledges. Survey selection and post-selection of anomalies remain unmodeled.

`mc.py` draws node, argument of perihelion and cos i directly, uses both caps for conditioning, and restricts the daily search to radial windows wide enough to include every possible hit. My minima are 0.645841, 0.188471 and 0.358481 au. SciPy issued matrix-product floating-point warnings in the rotations. The resulting minima are finite and reproduce all three archived thresholds.

| Independent isotropic sample | Venus | Mars | Jupiter | Triple |
|---|---:|---:|---:|---:|
| 200,000 unrestricted | 1.0065% | 1.953% | 0.2535% | 0 |
| 200,000 aligned | 7.4195% | 17.4915% | 3.542% | 75 (0.0375%) |

I confirm the one-sided 95% upper bound 1.498 × 10⁻⁵ for zero of 200,000. The authors' conditioned 22/40,032 and 26/40,270 give exact binomial intervals 0.03444–0.08319% and 0.04218–0.09459%. My estimate and R1's 223/600,000 lie toward the low end of the isotropic interval. I checked the kinematic counts arithmetically without independently rerunning kinematic encounters. The quoted 7–15 factors apply to individual planets. Joint probabilities 1.896 and 2.486 × 10⁻⁶ include alignment. Neither estimates the marginal triple rate. The upper limit code in summarize.py presupposes zero hits and should handle future nonzero results.

[Hibberd, Crowl & Loeb, Table 2](https://arxiv.org/pdf/2507.12213#page=3) multiply phase tolerances to obtain 0.00483%. The revision now draws the necessary distinction from the distance event. The cap agreement is approximate because the original used roughly 5°. Neither statistic supplies a calibrated test of origin.

## (g) 1I physical requirements

The M1 acceleration is 4.3164 × 10⁻⁶ m s⁻². Face-on ac/S gives 0.95079 m²/kg for absorption and 0.47539 for reflection. The columns 0.10518 and 0.21035 g/cm² agree in scale with [Bialy & Loeb](https://arxiv.org/abs/1810.11490). No sail variant is actually excluded by this arithmetic.

I verified all 20 rows using Q = Ma/[f√(8mkT/π)] at 200 K and division by 3.24 for 1.8 au. The 1 au ranges in molecules per second are 7.98 × 10²⁵–6.64 × 10²⁷ for water, 6.40 × 10²⁵–5.32 × 10²⁷ for CO and N₂, 5.11 × 10²⁵–4.25 × 10²⁷ for CO₂ and 2.39 × 10²⁶–1.99 × 10²⁸ for H₂. Minimum CO₂ and CO rates at 1.8 au are 1.576 and 1.975 × 10²⁵, giving 175.07 and 21.95 times the [Trilling CO₂ limit](https://arxiv.org/pdf/1811.08072#page=8) and [Seligman corrected CO limit](https://arxiv.org/pdf/2107.06834#page=9). The revised exclusions are sound for steady single-species emission within this grid. Sublimation using 51 kJ/mol consumes 0.9881, 3.9523, 2.7172 and 10.8689 times incident solar power, consistent with the report. The common thermal prescription and spherical geometry limit extrapolation.

## (h) Prior art

The modest novelty claim is fair. Spada already treats force-law and arc uncertainty. [Królikowska, Spada & Dones](https://arxiv.org/abs/2610.38485) find evidence at large distance with weak discrimination among laws. [Forbes & Butler](https://arxiv.org/abs/2512.18341) infer **diameters** of 820–1050 m for their reference assumptions. PRIOR_ART §3.3 incorrectly groups them with Hui under a radius of 1–1.5 km. The appended note correctly says about 1 km across. [Cordiner et al.](https://arxiv.org/pdf/2508.18209#page=5) support the quoted JWST terminal rates. The six-object replication and conditional trials are useful synthesis. I found no basis for claiming priority or a new object-level discovery.

The early speculative paper discussed then-available evidence and a particular hypothetical interception. Describe the gas and size results as subsequent evidence against those premises. Avoid attributing a claim that any acceleration implies propulsion. The README and §5.7 claim exclusions of versions of “each explanation” for 1I. The sail calculation only supplies requirements. The explicit disclaimers about life and technology are otherwise appropriate.

## (i) Numerical reconciliation

I compared README and REPORT against the fits, summary, physics, Monte Carlo, raw archives and the external or rerun checks above. `check.py` reads all 16 fits and 112 model records, including own-mask branches. It checks rejection counts, common indices, covariance diagonals, scaled errors, χ²/dof, BIC, individual flags, both bin counts, both detection decisions and F tails. The four common model summaries and embedded physics and simulation objects match. The 3I counts 8454 → 8401 → 8195 and dates May 8, 2025 to May 15, 2026, with retained start May 15, 2025, check out. M0 own-mask 8050 and χ² 6342.12 are correct. The 1I M1 and M2 improvements are respectively 254.375 and 255.337. M3 gives 120.761, 0.54815″ and BIC 175.460. The restored ADES entries, uniform A2 3.40480, four of six full-arc decision changes, control table, 1-in-290 versus 1-in-260 and rounded physics and encounter tables check out. R1's earlier ADES values are historical. I cannot authenticate all changes relative to an absent first-round JSON tree.

Remaining discrepancies and qualifications are as follows.

- **All fit JSONs, bin dates.** `run_fits.py` passes days since JD 2451545.0 to binned_signature and writes the edges as `t0_mjd_tdb`. For example the first 3I M2 edge reads 9265.921975 instead of MJD 60810.421975. Add 51544.5 at serialization and correct existing bins. The interval counts and fitted values are unaffected.
- **REPORT §2.** The common-mask fits are M0, M1 and M3. M2 defines that mask and has no separate M2_own entry. The statement about M1–M3 each being refitted and having a separate own fit is inaccurate.
- **REPORT §4.2.** 1I M2 A1 is 0.99610 ± 1.25513 in 10⁻⁷ units. The central value correctly rounds to 1.00. The 0.18″ HST RMS is appropriate at the stated precision. No discrepancy here. My initial audit-only M1 wrapper supplied a short force array, causing an unstable duplicate run. I corrected it to three entries and reran both M1 cases (`solve1.py`, `variant1.py`, log `one`). Both reproduce the numbers in (d). The submitted code already supplied three entries.
- **REPORT §§4.1 and 5.4.** The 378-day span contradicts the implication of a shorter time baseline. The 8.5% endpoint is approximate as quantified in (e). The 3 au model was never frozen. The README's “same A1” for 2I means comparable values, 4.430 versus 4.374. Its “1.3 km” should explicitly say radius.
- **README and REPORT §5.7.** A sail exclusion is unsupported. In §5.1 the rates are whole-coma equivalents. The 175 and 22 ratios use unrounded minima, explaining small differences if one divides printed values. The validation maximum is independently verified but absent from results. I found no further substantive numerical mismatches.

## (j) Release and reproducibility

I found no apparent credentials, private contact details or machine-specific absolute paths in the release text, sources, results and raw-data scan. The author name, ORCID and public observer and solution metadata are identifying information. This package is attributed and would need redaction for double-blind distribution. Exclude the audit directory, environment, caches and logs from release.

The license separates original CC BY 4.0 material from MPC and JPL data and third-party software. The grss package identifies GPLv3 and is imported as an installed library. I found no copied grss implementation in src. Retain the original observer credits, [MPC guidance](https://docs.minorplanetcenter.net/mpc-ops-docs/faqs/) and [JPL provenance](https://ssd-api.jpl.nasa.gov/doc/sbdb.html). This is a packaging assessment, not a legal clearance. This audit copy contains both kernels. Exclude them from any distribution described as download-only or amend the inventory.

The launcher now checks paths correctly. REFRESH=1 intentionally overwrites XML and fetch metadata while leaving the manifest, codes and SBDB snapshots unchanged. Run refresh in a separate copy. Horizons starting states, Earth orientation, kernel and debias-table versions and grss import-time network behavior remain reproducibility risks. I used local debias tables with the grss initialization network probe disabled for the controlled refits. The archived fit warning is hard-coded, while the summary gate is computed. Standalone physics and MC files lack the explicit gate warning. Their summary and the public documents make the failure clear.

## Required fixes

**FATAL — None remaining.** Acceptance covers the qualified replication. The pipeline has not passed its own validation gate.

1. **NON-FATAL — Correct machine-readable metadata.** Fix the 51544.5-day bin offset in code and archived files. Distinguish fixed masks from converged clipping, correct the §2 model list and propagate the computed gate and nominal-p warning to standalone and summary products as applicable.
2. **NON-FATAL — Report selection limitations.** Mark both ADES M2 rows as reaching the eight-round cap. Thirteen model records have false convergence flags including eleven own-mask cases. Show the effect of further iterations or document cycling. Retain the current final-mask refit. Describe the F scale correctly.
3. **NON-FATAL — Clarify protocol and comparisons.** Name the earlier OBS80 return, date the interval convention as post-outcome, replace “short-arc” for #55, separate Spada's overall incompatibility from its weak A2 contrast, and identify the water integral as an unfrozen replacement. Record the omitted Q(t) and timing tests in the amendment ledger. Label the small-loss approximation or give exact fractions.
4. **NON-FATAL — Tighten physical attribution.** Source or label the scenario endpoints, correct the Forbes diameter/radius conflict, specify the HST radius and albedo, and restrict 1I exclusions to models actually tested. Keep historical claims conditional on their original evidence.
5. **NON-FATAL — Finish reproducibility documentation.** Archive starting states, precise validation results and dependency hashes. Check downloads for failures, handle nonzero future triple counts, document a clean replay and align the release inventory with the license.

VERDICT: ACCEPT
