# FREEZE — Check B: 3I/ATLAS and 1I/ʻOumuamua non-gravitational accelerations

Written 2026-12-12, before any astrometry was downloaded or fitted by this lane.

What had been seen before this file: published orbit solutions and non-gravitational parameters
(JPL SBDB #55 and #54, the MPC orbit, Spada, Królikowska & Dones 2026; Micheli et al. 2018 for 1I; JPL for
2I/Borisov), published gas production rates and the HST nucleus size, and Loeb and co-authors' claims as
summarised in `PRIOR_ART.md`. No observation file had been fetched. No orbit had been fitted.

## Question

1. Do public MPC astrometry require non-gravitational (NG) acceleration for 3I/ATLAS and for 1I/ʻOumuamua,
   when fitted with our own code?
2. Is the size and timing of 3I's NG acceleration consistent with the rocket effect of its measured outgassing?
3. What do the numbers say about specific "artificial object" claims (Loeb and co-authors)?

## 1. Data

- Astrometry: MPC `get-obs` API (ADES), fetched once. File SHA-256 and fetch time go in `data_raw_SHA256SUMS`.
  Data cutoff for 3I: everything the MPC returns at fetch time (latest observation date recorded).
- Objects:
  - Test: 3I/ATLAS (C/2025 N1), full arc.
  - Test and control for the "artificial" question: 1I/ʻOumuamua (A/2017 U1), full arc.
  - Positive controls (ordinary outgassing, published NG solutions): 2I/Borisov (C/2019 Q4) full arc;
    C/2023 A3 (Tsuchinshan–ATLAS) full arc.
  - Negative controls (inactive, NG not expected over one apparition): 2024 YR4 (full arc);
    (99942) Apophis restricted to 2020-06-01 to 2021-06-01 TDB.
- Observation treatment (grss 4.6.0 pure-Python helpers, i.e. JPL practice; nothing of the grss propagator):
  - Ground-based optical (CCD/CMOS) only. Exclude space-based and roving observers, photographic plates,
    radar, occultations and observations MPC marks as deleted.
  - Star-catalogue debiasing: Eggl et al. 2020 low-resolution tables (`debias_2018`).
  - Weights: Vereš et al. 2017 scheme as implemented in grss (`apply_weighting_scheme`).
  - Same-night deweighting: grss `deweight_obs`, 5 effective observations per station per night.
  - Outlier rejection: Carpino et al. 2003. Reject an observation when its (RA, Dec) residual chi-square > 8,
    re-admit when < 7. Iterate to a stable set. Report the number rejected per model.

## 2. Dynamics and fit (our own code, `src/orbitfit.py`)

- Propagator: ASSIST 1.2.3 + REBOUND 4.6.0 with JPL DE440 and the 16 sb441-n16 asteroid perturbers,
  GR as in ASSIST.
- Observables: astrometric RA and Dec. Light-time iterated to 1e-3 s. Observer position = Earth (DE440)
  plus the topocentric site vector from MPC parallax constants, rotated with astropy's ITRS→GCRS.
  No stellar aberration correction (MPC positions are astrometric).
- Estimator: weighted least squares, Levenberg–Marquardt, with numerical partials (central differences).
  Covariance from the normal matrix, scaled by the reduced chi-square when that exceeds 1.
- NG force: Marsden et al. 1973, A1 (radial), A2 (transverse), A3 (normal), times g(r).
- Model set (the same for every object):
  - M0: gravity only (6 parameters).
  - M1: A1 only, g = (1 au / r)^2.
  - M2: A1, A2, A3, g = (1 au / r)^2 (JPL's choice for 3I).
  - M3: A1, A2, A3, Marsden water-ice g(r) (r0 = 2.808 au, m = 2.15, n = 5.093, k = 4.6142).
  - Not fitted: JPL's time delay DT. Stated as a limitation.

## 3. Decision rules (frozen)

- NG DETECTED for an object if M2 beats M0 by an F-test with p < 1e-4 (3 added parameters; chi-squares on the
  same post-rejection observation set, taken from M2's rejection pass), AND M0 leaves a systematic residual
  signature: 10-day bins of mean residual with |mean| > 3 standard errors in at least 2 bins, which M2 removes.
- Preferred NG model: the lowest BIC among M1–M3. Report all four.
- Comparison with published solutions: our M2 A1, A2, A3 against JPL (live solution on fetch day) and Spada
  et al. 2026 (3I). "Agrees" if the difference is within 3 combined sigma, or within 30% of the published value.

### Method gate (controls)
- Positive controls (2I, C/2023 A3): NG DETECTED, and our A1 agrees with JPL's published A1 by the rule above.
- Negative controls (2024 YR4, Apophis window): NG NOT DETECTED, and |A1| < 3 sigma.
- If any control fails, every result is reported with the label "method not validated".

### Rocket-effect consistency for 3I (inputs frozen here, taken from the literature before any fit)
- Predicted NG acceleration near perihelion: a = f · Q · m · v / M, evaluated on a grid.
  - Q (molecules/s near 1.36–1.4 au): H2O from 4e28 to 3.2e29 (Tan et al. vs Combi et al.).
    Mean molecular mass 18 u (water).
  - v (outflow speed): 0.5 to 1.0 km/s.
  - f (net fraction of momentum along the acceleration): 0.1 to 0.5.
  - M: sphere of R = 1.3 ± 0.2 km (HST, Hui, Jewitt et al. 2026), bulk density 0.3 to 1.0 g/cm³.
- "CONSISTENT" if our fitted |A| at perihelion lies inside the [min, max] range of the predicted grid.
  Also report the grid point nearest the central values (Q = 1e29, v = 0.7, f = 0.3, ρ = 0.5, R = 1.3).
- Implied mass loss: integrate the literature Q(t) over the observed activity, compare with M. Report as a
  fraction, set against the claimed "at least 13%" (Loeb, secondhand via Wright; flagged as secondhand).

### 1I/ʻOumuamua
- Report our A1 (M1 and M2) against Micheli et al. 2018 and JPL.
- Report what each explanation needs at 1 au: (a) radiation pressure: area-to-mass ratio and the areal density
  for a sail (absorbing and perfectly reflecting); (b) outgassing: Q of H2O, CO, CO2, N2, H2 needed for
  f = 0.5 and v = thermal at 1 au, for effective radius 40–110 m and density 0.5–2 g/cm³; set against the
  Spitzer upper limits (CO2 < 9e22 /s) and the water energy budget. No verdict on the cause: the table is
  the result.

### "Artificial object" claims for 3I, each tested with numbers
- L1 "No outgassing / not a comet": against measured production rates (literature).
- L2 "Too large to be an asteroid/comet": against the HST nucleus radius.
- L3 "NG acceleration implies propulsion": our fitted |A| against the rocket-effect grid, and against 2I/Borisov
  and ordinary comets (A1 from our control fits and JPL).
- L4 "Mass loss ≥ 13%": our implied mass-loss fraction.
- L5 "Ecliptic alignment p ≈ 0.2%": Monte Carlo of incoming directions under (a) isotropy (both senses of
  orbital motion counted, since retrograde-within-5° is what was observed); (b) a kinematic population:
  interstellar velocities drawn from a thin-disk velocity ellipsoid (σ_U, σ_V, σ_W = 35, 25, 18 km/s,
  vertex deviation 0) plus solar motion (11.1, 12.24, 7.25 km/s), weighted by v_inf (flux) and
  gravitationally focused. Report P(|inclination to the ecliptic| ≤ observed). Also report a look-elsewhere
  count: the number of distinct anomalies in the claim list.
- L6 "Venus, Mars and Jupiter approaches p ≈ 0.005%": Monte Carlo of hyperbolic Sun-only trajectories with 3I's
  v_inf and q, random orientation drawn from (a) and (b) above and a perihelion time uniform within ±1 yr of
  the actual one, planets on DE440. Report P(min distance ≤ observed for all three), unconditioned, and
  conditioned on the inclination being as close to the ecliptic as observed.

## 4. Outputs
- `results/*.json` for every fit (parameters, covariance, chi-square, n_obs used/rejected, residual stats).
- `REPORT.md` with the frozen verdicts first, then sensitivities.
- Sensitivities (not decision rules): without debiasing; without same-night deweighting; pre-perihelion-only and
  post-perihelion-only arcs for 3I; 1" uniform weights.

Any change to this file after the first fit goes in `FREEZE_AMENDMENTS.md`, labelled pre- or post-outcome,
with its git time.
