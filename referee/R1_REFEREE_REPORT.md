# Independent referee report on Check B

## Executive assessment

**Major revision. The method gate failed.** Independent differential corrections recover the large improvement over gravity alone for 3I and 1I, and reproduce both a positive and a negative control. The orbital signal is credible. The quoted errors describe a particular fit and substantially understate the spread across plausible analyses. The control failure is reported honestly.

Two findings change the status of the headline result. The freeze predates the logged XML downloads, but the prior-art document describes an earlier retrieval of 3I astrometry. The numerical detection rule also depends on counting coordinates separately. Counting distinct ten-day intervals gives 28 → 8 for 3I, which fails the authors’ cutoff of seven. A sensitivity run left out of the table lowers A1 by 29%.

The rocket calculation passes a broad plausibility test. It neither tests timing nor establishes total mass loss. The geometry of the simulations holds up, but the planet calculation tests a different event from the cited paper. The 1I CO conclusion overlooks a relevant Spitzer constraint. The reproduction script stops at the checksum step. These issues are repairable without discarding the fits. No inference about life or artificial origin follows.

## Scope and audit record

I read the supplied documents, history, launcher and all eight source files, parsed all 19 result JSON files, and checked all 14 manifest entries successfully with the working directory set to data_raw. I left the package unchanged apart from this report and work in `_referee_audit/`. The main audit programs are `refit.py`, `diag.py`, `check.py`, `physics.py`, `l5.py`, `mc.py` and `more.py`. All substantive Python runs used the supplied environment and were invoked with `nice -n 15`. The host denied the priority change. Runs used small batches and single-thread settings. Numerical libraries issued some floating-point warnings during matrix products. The reported solutions are finite and checked against separately computed residuals and geometry.

### (a) Chronology and freedom in the decision rule

The supplied log puts bf6a130 at 19:59:28 EST on December 12, or 00:59:28 UTC on December 13. The earliest XML completions in fetch_log.json are 00:59:58 UTC, 30 seconds later. The fetcher stamps completed writes, not request starts. Amendment 117a2b9 at 20:03:08 precedes the primary-results commit at 20:10:47. This is a text history without verifiable trees or independent timestamps.

**“Before any astrometry was downloaded” is unsupported and apparently contradicted.** The freeze commit also lists prior art. PRIOR_ART introduction and §1.3 describe a live MPC OBS80 return of 8,515 records, with dates and monthly counts. FREEZE itself acknowledges prior access to those notes and published solutions. A separate preparer could explain the lane-specific statement. Document who saw what and when. There is no evidence here of a prior 3I fit by the fitting lane. Call this a protocol recorded before the logged analysis downloads, with prior data reconnaissance.

A1 is a reasonable, consequential post-outcome amendment. The 30 HST positions extend 1I from November 23 to January 2. The disclosed 192 inputs, four rejections, M1 and M2 numbers check out. The quoted M0 χ² 164.6 matches M0_own, whereas common-mask M0 gives 187.0. Identify the masks. The claim of only one prior fit is self-reported. Ground-only 1I fails the compound rule despite a strong radial improvement. Retain both results and explicitly mark the amended result. Ground-only comparisons for the other affected controls would also clarify the amendment.

“Removes” is disclosed accurately as a count reduction to at most max(1, floor(N₀/4)). It is a defensible exploratory criterion, with no unique claim to being frozen. It permits one of two flags to survive, ignores which flags survive, and would fail 3I and 2I if interpreted as zero remaining. The code also chooses a first-retained-time origin, ≥3 points, inverse-variance means, the larger of formal and empirical standard errors, and counts RA and Dec separately. Recomputing unique flagged time intervals on the reproduced masks gives 3I 28 → 8, 2I 17 → 3, 1I 3 → 0. Only the first switches under the same quarter rule. Label the published 45 → 8 as coordinate counts. The robust conclusion is a large reduction in structure.

### (b) Independent orbit check

I reused the bundle's observation loader and grss weights, ASSIST/REBOUND and the supplied ephemerides. I used the stored M0 state as a local starting point with zero NG, not an independent initial orbit. My own code built observers with ERFA c2t06a, UTC/UT1/TT and polar motion, propagated in both directions, solved retarded time iteratively, and used forward differences, SVD least squares and independent 8/7 clipping until stable. Differential corrections hold emission times fixed within a Jacobian and update them between steps. I then refitted M0 on my M2 mask. This tests local estimation and predictions independently of the authors’ optimizer, with shared dynamics and preprocessing.

| Object | Retained | χ² M0 → M2 | Two-coordinate RMS in arcsec | My M2 (A1, A2, A3) in 10⁻⁸ au d⁻² |
|---|---:|---:|---:|---|
| 3I | 8195 | 15747.714 → 4197.946 | 1.29394 → 0.76999 | 4.37402, 3.14404, −0.68432 |
| 2I | 3165 | 4151.945 → 3572.974 | 1.21472 → 1.13442 | 4.42580, 2.67008, 0.24703 |
| 2024 YR4 | 512 | 99.2445 → 99.1694 | 0.28195 → 0.28220 | −0.01139, −0.00118, −0.00076 |
| 1I | 218 | 379.281 → 123.941 | 1.19109 → 0.55272 | 9.317, −10.714, −8.602 |

All component differences are below 0.1 quoted σ, below 0.003σ for 3I. My 3I formal errors are 0.06369, 0.11112 and 0.01387 in table units. My 1I M1 gives (2.15382 ± 0.13507) × 10⁻⁷ au d⁻². Re-evaluating the submitted states on my masks recovers the stored primary χ² values. The small optimizer differences are immaterial.

- Ground vectors use east longitude and MPC parallax constants in equatorial Earth radii. Observer positions agree within a metre for 3I. Space offsets are added at reception, converted from km only when required. For 3I all 61 centers are 399, with 11 WGS84 entries excluded along with 42 VID rows. Of 50 eligible spacecraft positions, 33 survive, including all four AU entries. All 15 C57 positions are rejected. I did not independently exercise non-Earth centers.
- The authors’ second light-time pass plus velocity correction has the right sign and is adequate here. It has no explicit 1 ms convergence test. Wrapped observed minus computed RA times cos(observed Dec), then subtracting the RA bias in arcseconds, and Dec minus its bias are correct. The whitening is valid for the supplied two-coordinate covariance. Primary correlations in my fits were zero. RMS is the unweighted root mean squared angular separation, not per-coordinate or JPL normalized RMS.
- The radial, transverse and normal coefficients have units au d⁻². One unit is 20.0400 m s⁻². The inverse-square law gives unity at 1 au and the water constants give 1.0000000024. No delayed force was fitted.
- grss 4.6 deweights **consecutive** same-station runs within eight hours of the run start. Interleaved station records can escape the advertised nightly cap. This follows the named helper but does not guarantee five effective points per station-night. The wrapper does not explicitly reject selAst=d. I found no such flags in the six primary processed sets.
- FREEZE promises covariance inflation above unit reduced χ². The code always returns the unscaled inverse normal matrix. This affects e.g. C/2023 A3 M0 (1.624) and 3I ADES M0 (3.065), though not primary M2 errors. If the eighth rejection round changes the mask, fit_with_rejection can return parameters from the previous mask. Save masks, convergence flags, rejected IDs and bin rows, and refit on the final set. I found no such discrepancy in the four independently reproduced primary M2 fits.

### (c) Controls and significance

The three passes and one failure are correct under the implemented convention. 2I passes with 19 → 3 and A1 within 0.96 combined σ of 2I JPL #54, which has DT = −65.13 d. C/2023 A3 gives Δχ² 22607.64, RMS 1.994 → 0.986 and 115 → 59 flags, well above 28 allowed. M3 still leaves 47. M3 A1 differs from #113 by 8.12% or 4.88 combined σ. Comparing the standard water model to #113 is reasonable, though the gate's model selection was underspecified. M2 would also pass the 30% clause. The control still fails. Photocentre shifts, seasonal activity, observational correlations and an inadequate law are plausible. One failed comet cannot establish that the rule itself is too strict.

YR4 and the Apophis window are useful checks for spurious large accelerations, with M2 A1 at −0.039 and −0.886σ. Neither reproduces comet morphology or calibrates a 10⁻⁴ false-alarm rate. Apophis #220 has a real long-arc A2 of −2.90 × 10⁻¹⁴ au d⁻², negligible relative to this window's 3.02 × 10⁻¹¹ uncertainty. YR4 spans 14 months. Describe both as approximate short-arc nulls.

Apophis has Δχ² 3.3625, reduced χ² 0.13415, F ≈ 8.36 and nominal p = 1.52 × 10⁻⁵. The arithmetic is right. **Small reduced χ² alone does not make F anti-conservative.** A common error-scale factor cancels exactly in the linear Gaussian F statistic. With known absolute variances, the alternative χ²₃ tail is 0.339. These answer different questions. Selection by M2 residuals, correlated tracklets, unequal weight errors and model inadequacy invalidate simple calibration. The asymmetric mask matters substantially for 3I, where independently clipped M0 has χ² 6342 on 8050 points versus 15748 on 8195. Keep the common-mask comparison but call p nominal. For calibrated claims simulate the complete selection pipeline or resample station-night blocks under the null. BIC likewise assumes the stated absolute error model.

### (d) Literature comparisons and robustness

In units of 10⁻⁸ au d⁻², the following comparisons use the stated disjunction of three quadrature errors or 30% of the reference. Shared observations mean the quadrature scores are descriptive, without the interpretation of independent Gaussian discrepancies.

| 3I reference | A1, A2, A3 | Approximate signed differences in combined σ, ours minus reference | Passes |
|---|---|---|---|
| Archived SBDB #55 | 4.618, −0.956, −0.829 | −0.50, +17.84, +0.88 | A1, A3 |
| #54 as reported by Spada | 5.320, 1.148, −0.6854 | −6.87, +8.28, +0.05 | A1 by percentage, A3 |
| Spada ng1, unrounded | 4.941, 1.801, −0.762 | −5.85, +9.43, +4.54 | A1 and A3 by percentage only |

The classification is correct. summarize.py uses rounded [Spada et al., Table 3](https://arxiv.org/html/2603.00782v2), hence −5.98, +9.40 and +4.43. [Their discussion of #54](https://arxiv.org/pdf/2603.00782) gives a 9.479 d delay. The archived #55 is a temporary JWST solution with 117 observations from October 3, 2025 to October 16, 2026 and DT = 28.47 d. It extends beyond the bundle's MPC arc. These are different estimands. Avoid implying agreement at the stated precision.

The split M2 A2 estimates +17.10 ± 4.17 and −4.00 ± 1.05 differ by about 4.9 formal σ. Withholding a physical A2 is sound. Spada finds incompatible arcs too, though its split A2 alone is less decisive. The post-only A3 of −1.380 ± 0.158 is also substantially different. Full-arc A1 falls from 4.374 to 3.513 ground-only and 3.119 ± 0.081 with ADES weights. The last run rejects 1404 rather than 206, with 5467 weights replaced after deweighting. It is a stress test with different selection, not a preferred estimate. It fails the 30% comparison to #55 and Spada for A1. Report it. The sign and rough scale are more credible than the formal accuracy. The non-detection under the compound pre-arc rule does not date the onset of activity or prove a particular CO₂ shortfall.

For 1I, [Micheli et al., p. 4](https://www.eso.org/public/archives/releases/sciencepapers/eso1820/eso1820a.pdf#page=4) give 4.92 ± 0.16 × 10⁻⁶ m s⁻², or 2.4551 ± 0.0798 × 10⁻⁷ au d⁻². M1 is 12.27% lower, 1.92 combined σ. The promised comparison should also show M2 A1 = 0.996 ± 1.255 in the latter units and JPL #16 A1 = 2.790 ± 0.357 with a CO-like law and three free components. M1 differs from #16 by 1.67 combined σ, M2 by 1.38. Large individual M2 errors do not negate a joint signal.

### (e) Rocket effect and mass loss

The range brackets conflicting SWAN analyses, [Tan et al.](https://arxiv.org/pdf/2601.15443) at about 4 × 10²⁸ and [Combi et al.](https://arxiv.org/pdf/2512.22354) at 3.17 × 10²⁹ molecules s⁻¹. These are correlated estimates at nearby epochs. [Hui et al.](https://arxiv.org/pdf/2601.21569) support 1.3 ± 0.2 km **assuming albedo 0.04** and motivate 0.7 km s⁻¹, efficiency 0.5 and density 500 kg m⁻³. The wider endpoints are plausible scenario choices. Specific sources for all extrema, especially efficiency 0.1, are missing. PRIOR_ART §7 even proposes different speed and efficiency intervals. Extended grain sources can produce water without corresponding nucleus recoil.

I get |A| = 5.42997 × 10⁻⁸ au d⁻², acceleration at q = 5.9531 × 10⁻⁷ m s⁻² and ratio to solar gravity 1.835 × 10⁻⁴. My 243-point grid gives 4.229 × 10⁻⁹ to 2.859 × 10⁻⁶, central 1.364 × 10⁻⁷, factor 4.36. Only 27 grid points exceed the fit. These counts have no probability interpretation. Even the most favorable low-Q corner gives 3.57 × 10⁻⁷. The central inverse mass 1.054 × 10¹² kg gives radius 0.796 km, **outside** the adopted 1.1–1.5 km interval, though below the older 2.8 km ceiling. “Consistent” is fair only as a weak envelope test. Removing the disputed A2 in a component calculation gives 4.85 × 10⁻⁷, still inside. A scalar match constrains neither direction nor the time profile.

For the imposed water law, let p = q(1+e), h = √(GM p), ν₃ = acos[(p/3−1)/e]. Conservation of angular momentum gives an equivalent duration 2(1.4)²ν₃/h = 88.226 days. I obtain 9.114 × 10⁹ to 7.291 × 10¹⁰ kg, 0.0645–4.359% overall and 0.198–1.584% centrally. Arithmetic and the factor of roughly 3–200 check out. The symmetric inverse-square extrapolation cut at 3 au is an unfrozen substitute for integrating measured Q(t). It excludes dust, other gas and more distant activity. It also varies mass independently of whether a grid point explains the force. Integrating the fitted acceleration magnitude over the same interval gives 4.23 m s⁻¹, requiring about 2% loss for constant effective exhaust speed 210 m s⁻¹ in the small-loss approximation. This is a different question from extrapolating observed water.

[Frincke & Seligman](https://arxiv.org/pdf/2606.01377) estimate 0.40–1.25% for gas with additional erosion from dust. Overlap is reasonable. The [Wright discussion](https://sites.psu.edu/astrowright/) is correctly identified as secondhand in §5.4. The README and executive claims lose that distinction. A modeled water fraction cannot refute a lower bound on total loss under unspecified momentum assumptions. Either integrate the literature time series and specify comparable components and epochs, or mark this frozen test and the timing question incomplete.

### (f) Geometry, population and planet encounters

The construction is sound. For unit incident velocity u and uniform perpendicular impact direction b, h = b × u has h·u = 0. With w = h × u, C = 1/e and S = √(1−C²), the code gives P = Cu−Sw and Q = Su+Cw. Then P × Q = h and the limiting inbound velocity direction CP+SQ = u. The hyperbolic Kepler equation and positions have the correct signs. DE440 positions are Sun-subtracted and rotated by minus the obliquity about x. The small choice of J2000 obliquity convention is negligible here.

Isotropic poles give two caps of combined probability 1−cos(4.75968784°) = 0.344851%, half that for retrograde. The actual L5 rerun exactly reproduced both populations. Independently integrating over impact azimuth for eight million Gaussian velocities gave 0.3842% either sense for the kinematic model. The signs of solar subtraction and Galactic rotation check out. The speed times focusing factor is appropriate for flux within 5 au. That cutoff is discretionary. L6 discards sampled speeds and imposes 57.98 km s⁻¹ and q = 1.352 au. This is a hybrid directional prior, not the conditional velocity population at those values. State the distinction, survey omissions and absence of a defined family of trials. Eight examples of post-selection are not a trials correction.

I independently sampled uniform node, argument of perihelion and cos i, directly restricting poles to the two caps for the conditional experiment. The same daily cadence gives Venus, Mars and Jupiter minima 0.645841, 0.188471, 0.358481 au. Continuous local minimization gives 0.645231, 0.187091, 0.358407 au. State the cadence. For 200,000 unrestricted trials I get 0.964%, 1.968%, 0.2585% individually and zero triples. The exact one-sided 95% upper bound for zero is 1.498 × 10⁻⁵ as a fraction. Across two independent conditional runs I get 223/600,000 = 0.0372%, with individual rates 7.43%, 17.61%, 3.51%. The submitted 22/40,032 = 0.0550% has a wide exact 95% interval 0.0344–0.0832%. The kinematic 26/40,270 = 0.0646% gives 0.0422–0.0946%. The numbers are compatible. I did not rerun kinematic L6.

The product of alignment and conditional triple probability correctly estimates their **intersection**, about 1.90 × 10⁻⁶ in the submitted isotropic run, 1.28 × 10⁻⁶ in mine. It does not estimate all triples. Conditional enhancement is clear, yet even aligned triples are rare. Zero unrestricted hits cannot say what fraction of triples are aligned. Replace “mostly a consequence” with the measured conditional increase.

Crucially, [Hibberd, Crowl & Loeb, Table 2](https://arxiv.org/pdf/2507.12213#page=3) multiply longitude tolerances 5.53%, 3.97% and 2.20% to get 0.00483%. The bundle tests three **distance** thresholds under a different ensemble. This is useful as an alternative statistic. It cannot be advertised as reproducing or directly correcting their phase calculation. A direct check would retain their longitude event and model the common timing and dependencies. Neither calculation is a probability of technology.

### (g) 1I requirements

At 4.3164 × 10⁻⁶ m s⁻² the face-on area per mass ac/S is 0.9508 m² kg⁻¹ for absorption and half that for ideal reflection. Corresponding mass columns are 0.1052 and 0.2104 g cm⁻², consistent in scale with [Bialy & Loeb](https://arxiv.org/abs/1810.11490). This says nothing about manufacture.

I verified all 20 table rows using Q = Ma/[f√(8mkT/π)] and the stated scaling to 1.8 au. At 1 au the ranges in molecules s⁻¹ are H₂O 7.98 × 10²⁵–6.64 × 10²⁷, CO and N₂ 6.40 × 10²⁵–5.32 × 10²⁷, CO₂ 5.11 × 10²⁵–4.25 × 10²⁷, H₂ 2.39 × 10²⁶–1.99 × 10²⁸. The common 200 K speed prescription is illustrative.

The minimum CO₂ requirement at 1.8 au is 1.576 × 10²⁵, 175 times the [Trilling et al.](https://doi.org/10.3847/1538-3881/aae88f) 3σ limit. The same test for CO gives ≥1.975 × 10²⁵, about **22 times** the corrected ∼9 × 10²³ constraint in [Seligman et al. §4.1](https://arxiv.org/pdf/2107.06834#page=9). Both steady single-species models conflict with Spitzer within this grid. A short observing window cannot exclude intermittent production or a different mass and geometry. H₂ and N₂ are not tested by those limits.

The promised water energy calculation is missing. Using the bundle's 51 kJ mol⁻¹, sublimation alone consumes 0.988, 3.95, 2.72 and 10.87 times the incident πR²S power for the four rows in order. Even the best case leaves almost nothing for reflection or thermal emission. This is a strong constraint on these spheres, not a general explanation of 1I.

### (h) Prior art and scope of contribution

The modest object-level novelty statement is appropriate. The orbit and arc problem is already treated by Spada et al. and the more recent [Królikowska, Spada & Dones study](https://arxiv.org/abs/2610.38485), which should be added. The momentum argument precedes this package in Hui et al. and [Forbes & Butler](https://arxiv.org/abs/2512.18341). The 1I acceleration, sail and gas constraints have the antecedents cited above. [Cordiner et al.](https://arxiv.org/abs/2508.18209) establish gas emission. The HST radius undermines a large inactive-body premise under reasonable albedo assumptions. The early speculative paper discussed then-available evidence and a hypothetical maneuver. Do not recast it as predicting persistent absence of gas or asserting that any NG requires propulsion.

I found no clear prior exact match for the six-object workflow plus these conditional encounter simulations in the literature searched. This is a contribution in replication and synthesis. Avoid a priority claim, particularly for the cap calculation and the general selection argument. A journal methods contribution would be stronger with calibrated controls, residual plots and public masks.

### (i) Numerical reconciliation

I checked the fit tables, controls, split arcs, decisions, summary comparisons and physics and simulation outputs. `check.py` reads every fit including own-mask branches, checks covariance diagonals, BIC and F arithmetic, compares common-model fields to summary.json, and verifies both embedded physics and MC objects. The main χ², RMS, BIC, NG estimates, decisions and probabilities agree to presentation precision except as detailed below. Dates, physical constants, source claims and validation figures absent from results require separate evidence.

| Location | Finding or correction |
|---|---|
| README opening and REPORT introduction | Both overstate pre-download status as discussed in (a). The XML fetch date is correct in EST. The UTC log date is December 13. |
| REPORT §2 | 8454 is the raw count, 8401 eligible and 8195 retained. Input MJD 60803.51846–61175.27517 is **2025-05-08 to 2026-05-15**. Retained dates are **2025-05-15 to 2026-05-15**. Neither ends May 21. The OBS80 count in prior art includes a different record format. Its 61 extra lines are consistent with 61 position continuations. |
| REPORT §2 prediction | No stored validation JSON. I reran the supplied station 703 test with extra printed precision. Maximum component discrepancy was 0.0000716″ over seven dates, consistent with <0.001″. This validates a short gravity-only prediction for YR4. |
| REPORT §§1, 3, 4 and README | Bin numbers match coordinate counts only. 1I 1.191 → 0.553 compares M0 with either M1 or M2 after rounding, while Δχ² 255.34 is M2. The M1 difference is 254.38. Distinguish the test from the preferred parameter. |
| REPORT §4.2 | HST assigned 1.414″ for 20 and 1.000″ for 10, not 1.4″ for all. At submitted M1 the 30 HST RMS components are 0.146″ and 0.108″, total 0.181″. M2 gives 0.217″ and 0.062″. In my fixed-mask sensitivity using the submitted fitter (`hst.py`), assigning 0.02″ gives 0.0196″ total and M1 A1 = 2.449 × 10⁻⁷. This supports the direction of the weighting argument without establishing the correct weight. Zero ADES replacements is correct. |
| REPORT §4.3 | MJD 60977 is October 29 at 00:00 TDB, about 0.442 d before perihelion. The pre file actually ends October 8 and post starts October 29 at 12:11 TDB. The split separates the available points. Uniform A2 3.40480 rounds to **3.40**, not 3.41. Ground-only 1I A1 18.5502 rounds to 18.6 as shown. Include the omitted 3I ADES row (3.119, 3.670, −0.708) and 2I ADES check. |
| REPORT §§4.3, 5.1–5.4 and README | The ∼15-fold statement is a scenario in PRIOR_ART §2.3, not an observed acceleration ratio. Its rounded 8.7 × 10⁻⁸ divided by 5 × 10⁻⁹ is ∼17. JWST terminal rates and SWAN endpoints are supported externally. The stated 0.8 km is outside the adopted radius interval. Water fractions round correctly, including README's 4% upper end. |
| REPORT §§5.5–5.6 and README | 1 in 260 applies to 0.385% kinematic, versus 1 in 290 isotropic. Analytic 0.344851% rounds to 0.345% and empirical 0.34505% to 0.35%. The relative increase is 11.6%. “Real stellar motions” should say modeled velocities. 0.06% is a rough summary of two noisy estimates. |
| REPORT §5.7 and §6 | “180 times” is reasonable rounding of 175.1. Correct the CO interpretation. The primary M2 reduced χ² range is 0.0977–0.5653, so 0.1–0.5 for most is fair. The inference about F is not. |
| README reproduction and credits | The manifest sits at root, the cited referee/ directory is absent, and the supplied checkout includes ephemerides despite the license's distribution statement. |

No other material numerical discrepancies surfaced in README or REPORT. The report omits the 1I M3 row (χ² 120.76, RMS 0.548″, BIC 175.46), explicit 1I JPL comparison and quantitative water budget. The JSON supplies all four models. The failed gate is prominent in prose but absent as a per-result warning in fit and physics files. Link them to the gate in machine-readable form.

### (j) Release hygiene and reproducibility

No apparent credentials, private contact details or machine-specific absolute paths surfaced in the submitted sources, documents, results or raw-data scan. There is intentional personal attribution including a name and ORCID, plus public solution metadata. This is not anonymous. Remove identifying material for double-blind distribution. Exclude the entire local audit environment, logs and caches from a release. The README referee link should point to the actual report.

The launcher fails before the first fit because the manifest names are relative to data_raw. I reproduced all 14 failures at root and all 14 successes with the correct base. One portable correction from the root is

```sh
(cd data_raw && shasum -a 256 -c -) < data_raw_SHA256SUMS
```

Keep frozen verification separate from refreshing. fetch_obs.py only retrieves XML and its log. It cannot reconstruct ObsCodes or archived SBDB solutions, and a new timestamp alone changes the log hash. Archive Horizons starting states, validation outputs, kernel and debias-table hashes, and Earth orientation data for offline replay. grss can refresh data at import. Use download failure checking and validate a clean end-to-end run after fixing the launcher. I did not overwrite results by running the full launcher.

The license separates original CC BY material from third-party inputs. MPC, JPL, grss, ASSIST and REBOUND are credited. Retain observer references and link the [MPC data guidance](https://docs.minorplanetcenter.net/mpc-ops-docs/faqs/) and [JPL service documentation](https://ssd-api.jpl.nasa.gov/doc/sbdb.html). The installed grss metadata identifies GPLv3 and the submitted wrapper imports its Python helpers. I found no copied grss implementation in src. Describe exactly what ships and review applicable obligations for any combined distribution. Exclude the two local kernels if claiming download-only distribution. This is a provenance check, not legal clearance.

The README is appropriately cautious about life in general. Narrow its final physical verdict to evidence for additional acceleration and plausible cometary recoil for 3I. Leave 1I's cause open. The results supply neither odds of technology nor a test of life elsewhere.

## Required fixes

FATAL denotes a release-blocking misrepresentation in this version. The underlying orbit results remain usable.

1. **FATAL** — Correct the pre-registration claim, distinguish prior OBS80 access from analysis downloads, identify A1 as post-1I outcome and show both bin conventions with their different 3I decisions. Preserve the failed gate.
2. **FATAL** — Report the omitted weight sensitivity, qualify A1 and A3 accuracy and withdraw the categorical F-test diagnosis. Treat p-values as nominal unless calibrated.
3. **FATAL** — Separate the water scenario from observed total mass loss and the secondhand 13% claim. Correct the radius comparison, identify the missing timing test and address the corrected CO limit before drawing physical conclusions.
4. **FATAL** — Distinguish longitude and distance statistics. Remove the unsupported claim that alignment mostly accounts for the triples. Report sampling intervals and distinguish joint from marginal probabilities.
5. **NON-FATAL** — Fix the checksum command and refresh workflow, verify clean reproduction, archive dependencies and masks, and make convergence and covariance scaling conform to the protocol.
6. **NON-FATAL** — Correct the dates, HST statistics, rounding and documentation items in (i), complete the missing comparisons and energy budget, update citations and align release contents, credits and links with (j).

VERDICT: REVISE
