# Do 3I/ATLAS and 1I/ʻOumuamua need non-gravitational forces, and does that point to outgassing or to technology?

An independent, pre-registered orbit check from public MPC astrometry. Lane `bio_iso_checks_1213`, Check B.
Written 2026-12-12, revised after blind referee round 1 (`referee/`). v1.1 (2026-12-14): prior-art credit in §5.5,
see the correction note in `README.md`.

Protocol: `FREEZE.md` (git `bf6a130`, 19:59:28 EST), committed 30 s before the first logged astrometry download
(`data_raw/fetch_log.json`, 00:59:58 UTC on 2026-12-13). It was not written blind to the data. The prior-art step
before it (`PRIOR_ART.md`, written by a research agent of this lane) had queried the MPC for 3I records and noted
their count, dates and monthly distribution, and had read the published JPL and literature solutions. No orbit of
any object had been fitted before the freeze. One amendment, `FREEZE_AMENDMENTS.md` A1 (git `117a2b9`), was made
after a test fit of 1I and is therefore post-outcome for 1I (§4.2).

## 1. Results first

Every result carries the failed method gate. "NG" means non-gravitational acceleration. All F-test p-values are
nominal: they assume the stated absolute error model and ignore the selection steps, and were not calibrated.

| Question | Answer |
|---|---|
| Method gate (4 control objects) | **FAIL: method not validated.** Three controls pass. The positive control C/2023 A3 (Tsuchinshan–ATLAS) fails the detection rule (§3.2). |
| Does 3I/ATLAS need NG acceleration? | **Strong evidence for it; the frozen detection call depends on how biased bins are counted.** Gravity-only leaves 1.29″ RMS and adding A1–A3 gives 0.77″ (Δχ² = 11,550 for 3 parameters, 8,195 observations). The rule's second half (biased 10-day bins, §2) passes counting RA and Dec bins separately (45 → 8, limit 11) but fails counting distinct 10-day intervals (28 → 8, limit 7). The FREEZE does not say which. |
| 3I's NG acceleration, M2 (g = r⁻²) | A1 = 4.37, A2 = 3.14, A3 = −0.68 (× 10⁻⁸ au/d²), formal errors 0.06, 0.11, 0.01. **Formal errors understate the spread across reasonable analyses:** A1 ranges 3.1–4.4 across the weighting sensitivities (§4.3). The sign and rough size of A1 and A3 are robust; A2 is not a measurement. |
| Is its size consistent with the rocket effect of its measured outgassing? | **Consistent in a weak envelope test.** 5.95 × 10⁻⁷ m/s² at perihelion; the frozen outgassing grid spans 4.2 × 10⁻⁹ to 2.9 × 10⁻⁶ m/s², and the fit is 4.4 × its central value. The grid is wide (× 700). This test checks size only, not direction or timing (§5.3). |
| Does 1I/ʻOumuamua need NG acceleration? | **Yes with the HST positions** (amendment A1): Δχ² = 254 for M1, RMS 1.19″ → 0.55″, A1 = 2.15 ± 0.14 × 10⁻⁷ au/d² (radial, r⁻²); passes under both bin conventions (3 → 0). **Ground-only data do not pass the rule** (0 biased bins either way), so this detection depends on the post-outcome amendment. |
| "Artificial object" claims for 3I | Checked one by one in §5. The "no outgassing" and "too large" claims are contradicted by measurements. The NG acceleration is within the range outgassing gives. For the "≥ 13% mass loss" claim we could not read the original, and our water scenario does not measure total mass loss (§5.4). The ecliptic-alignment probability is reproduced. The planet-approach claim uses a different statistic from ours (§5.6). None of this tests technology. |

What this adds to published work (`PRIOR_ART.md`): JPL, the MPC, Spada et al. (2026) and Królikowska, Spada & Dones
(2026) have fitted 3I's NG terms, and Hui, Jewitt et al. (2026) and Forbes & Butler (2025) tied their size to
outgassing. We add an independent fit with our own code, controls run through the same pipeline, sensitivity runs,
and a numerical check of each specific "artificial" claim. **We found nothing new about the objects themselves.**

## 2. Data and method (as frozen, with the amendment)

- Astrometry: MPC `get-obs` API, fetched 2026-12-12 EST (2026-12-13 UTC; `data_raw/fetch_log.json`, SHA-256 in
  `data_raw_SHA256SUMS`). 3I: 8,454 records after the grss reader, 8,401 eligible, 8,195 retained after outlier
  rejection. Input arc 2025-05-08 to 2026-05-15 (MJD 60803.5–61175.3); retained arc 2025-05-15 to 2026-05-15.
- Observation treatment: the grss 4.6.0 Python helpers (JPL practice): Eggl et al. (2020) catalogue debiasing,
  Vereš et al. (2017) weights, √(N/5) deweighting of consecutive same-station runs within 8 h. Ground-based CCD/CMOS,
  plus (amendment A1) space-based positions whose ADES record gives the observer location (3I: 33 of 50 eligible
  survive). Carpino et al. (2003) outlier rejection (reject χ² > 8, readmit < 7).
- Dynamics: our own code on ASSIST 1.2.3 + REBOUND 4.6.0 (DE440 + 16 asteroid perturbers), two light-time passes plus
  a velocity correction. Prediction checked against JPL Horizons for 2024 YR4 from station 703 at 7 epochs over
  ±20 days: maximum difference 0.00007″ (`src/validate_horizons.py`).
- Estimator: weighted least squares (Levenberg–Marquardt) with central-difference partials. The frozen protocol
  promised covariance inflation when χ²/dof > 1; the code reports unscaled errors and, since round 1, both
  (`sigma_scaled` in `results/fit_*.json`). No primary NG model has χ²/dof > 1, so no quoted NG error changes.
- Models: M0 gravity only; M1 A1 with g = r⁻²; M2 A1–A3 with g = r⁻²; M3 A1–A3 with the Marsden water-ice g(r).
  M2 is fitted with outlier rejection and defines the common mask; M0, M1 and M3 are refitted on it, and each of
  those three also has an own-mask fit (`*_own`) in the JSON.
- Detection rule (frozen): an F-test of M2 over M0 with p < 10⁻⁴, AND gravity-only leaving at least 2 biased
  10-day bins (|weighted mean residual| > 3 standard errors, the larger of formal and scatter-based) that M2
  "removes". The FREEZE did not define "removes" or say whether RA and Dec bins count separately. The code uses
  "M2's count ≤ max(1, M0's count // 4)" and counts RA and Dec separately (`binned_rule`). Since round 1 the results
  also give the count of distinct flagged 10-day intervals (`binned_rule_unique_intervals`), a convention added after
the outcome at the referee's suggestion. Some own-mask fits stop at the 8-round rejection cap (`rejection_converged`
false); they are refitted on their final mask. This is a defensible
  exploratory criterion, not a uniquely right one.

## 3. Controls (method gate)

### 3.1 Results

| Object | Role | F-test p (nominal) | Biased bins M0 → M2: RA+Dec / distinct intervals | NG DETECTED (both conventions) | Our A1 (×10⁻⁸ au/d²) | JPL A1 | Gate |
|---|---|---|---|---|---|---|---|
| 2I/Borisov | positive | 2e-205 | 19 → 3 / 17 → 3 | yes / yes | 4.43 ± 0.20 (M2) | 4.86 ± 0.41 (#54) | PASS |
| C/2023 A3 | positive | ~0 | 115 → 59 / 74 → 47 | **no / no** | 1.53 ± 0.02 (M3) | 1.42 ± 0.02 (#113) | **FAIL** |
| 2024 YR4 | negative | 0.87 | 0 → 0 / 0 → 0 | no / no | −0.004 ± 0.095 (M2) | none | PASS |
| (99942) Apophis, 2020-06 to 2021-06 | negative | 1.5e-5 | 1 → 1 / 1 → 1 | no / no | −0.004 ± 0.004 (M2) | ~0 | PASS |

The gate is the same under either bin convention.

### 3.2 What failed and what the controls do not show

C/2023 A3 is a bright comet with 9,124 observations over four years. NG is overwhelmingly required: Δχ² = 22,608,
and RMS falls from 1.99″ to 0.99″. But no model in our set removes its biased bins: M2 leaves 59 and M3, the
water-ice model, 47. Our M3 A1 agrees with JPL's only by the 30% clause (8% apart, 4.9 combined σ). The rule
therefore calls the control "not detected", and the gate fails. Photocentre offsets, seasonal changes in activity,
correlated observations and an inadequate force law are all plausible causes. One failed comet does not show that
the rule itself is too strict. Taken at face value, our pipeline has not been shown to reproduce a JPL-quality fit
of a bright, long-arc comet.

The negative controls check that the pipeline does not invent large accelerations on short arcs (YR4 14 months,
Apophis one year). They are approximate short-arc nulls. They do not reproduce comet residual structure and do not
calibrate a 10⁻⁴ false-alarm rate. Apophis's F-test alone gives nominal p = 1.5 × 10⁻⁵ from Δχ² = 3.4 at
χ²/dof = 0.13; the binned half of the rule kept it a non-detection. (Our first draft said small χ²/dof makes the
F-test anti-conservative. That was wrong: a common error scale cancels in the F statistic. The F-test and a χ²₃ test
with absolute errors, p = 0.34 here, answer different questions, and neither accounts for selection by M2's
residuals or correlated tracklets.)

## 4. 3I/ATLAS and 1I/ʻOumuamua in detail

### 4.1 3I/ATLAS

| Model | χ² | RMS (″) | BIC | A1, A2, A3 (×10⁻⁸ au/d²) |
|---|---|---|---|---|
| M0 | 15,748 | 1.294 | 15,806 | — |
| M1 | 7,492 | 0.919 | 7,560 | 4.92 ± 0.05 |
| M2 | 4,198 | 0.770 | **4,285** | 4.37 ± 0.06, 3.14 ± 0.11, −0.68 ± 0.01 |
| M3 | 4,272 | 0.775 | 4,359 | 6.70 ± 0.08, 2.99 ± 0.11, −1.05 ± 0.02 |

The M0 χ² is on M2's retained set. Clipped on its own, M0 keeps 8,050 observations with χ² 6,342, so the mask choice
matters for the size of Δχ²; the common-mask comparison is the frozen one. BIC assumes the stated error model.

Comparison with published fits (rule: within 3 combined σ or 30%). Shared observations make the σ scores descriptive.

| | A1 | A2 | A3 |
|---|---|---|---|
| Ours (M2) | 4.37 ± 0.06 | 3.14 ± 0.11 | −0.68 ± 0.01 |
| JPL #55 (r⁻², delay DT = 28.5 d, 117 obs over 378 days, 2025-10-03 to 2026-10-16) | 4.62 ± 0.48, agrees | −0.96 ± 0.20, **disagrees** | −0.83 ± 0.17, agrees |
| Spada et al. 2026, Table 3 (full arc) | 4.94 ± 0.07, agrees (by 30%) | 1.80 ± 0.09, **disagrees** | −0.76 ± 0.01, agrees (by 30%) |

JPL #55 is a different estimand: a temporary solution with a time delay, on a different observation set that
extends beyond our MPC arc. The
agreement is at the 30% level, not at the formal precision. A2 is not robust: fitted to the pre-perihelion arc
alone A2 = +17 ± 4, to the post-perihelion arc alone −4.0 ± 1.0 (×10⁻⁸), 4.9 formal σ apart. This is the arc
incompatibility Spada et al. reported. A constant-A model with g = r⁻² does not describe both halves; JPL's time
delay DT (which we do not fit) is one way to absorb it. **Our A2 should not be quoted as a measurement.**

Size: |A| = 5.43 × 10⁻⁸ au/d² at 1 au, i.e. 5.95 × 10⁻⁷ m/s² at perihelion (q = 1.352 au), or 1.8 × 10⁻⁴ of the
Sun's gravity there. 2I/Borisov, an ordinary-looking interstellar comet, gives 4.4–4.9 × 10⁻⁸ au/d² for A1 in our
fit and JPL's: the same size.

### 4.2 1I/ʻOumuamua

| Model | χ² | RMS (″) | BIC | NG (×10⁻⁷ au/d²) |
|---|---|---|---|---|
| M0 | 379.3 | 1.191 | 415.7 | — |
| M1 | 124.9 | 0.553 | **167.4** | A1 = 2.15 ± 0.14 |
| M2 | 123.9 | 0.553 | 178.6 | A1 = 1.00 ± 1.26; A2, A3 also within 1σ of 0 |
| M3 | 120.8 | 0.548 | 175.5 | each within 3σ of 0 |

The frozen F-test uses M2 (Δχ² = 255.3); the preferred model by BIC is M1 (Δχ² = 254.4). The large individual M2
errors come from correlated parameters and do not cancel the joint signal.

Comparisons: Micheli et al. (2018), radial r⁻²: A1 = 4.92 ± 0.16 × 10⁻⁶ m/s² = 2.46 ± 0.08 × 10⁻⁷ au/d². Our M1 is
12% lower (1.9 combined σ). JPL #16 (CO-like g(r), three components): A1 = 2.79 ± 0.36; our M1 differs by 1.7 and
our M2 by 1.4 combined σ.

The HST positions are weighted 1.414″ (20 positions) and 1.000″ (10) by the frozen scheme, while their residuals at
our M1 are 0.18″ RMS. The referee's fixed-mask test at 0.02″ moved A1 toward Micheli's value (2.45 × 10⁻⁷). Better
HST weights would pull harder; we have not established the right weight. The MPC records for 1I carry no ADES
uncertainties, so the "ADES weights" run is identical to the primary.

Amendment A1 (adding space-based positions) was made after a ground-only 1I test fit (disclosed in
`FREEZE_AMENDMENTS.md`). The ground-only common-mask M0 χ² is 187.0 (the 164.6 disclosed there is M0's own-mask
value). Ground-only 1I does not pass the rule; with HST it does. Both results stand.

### 4.3 Sensitivity runs (3I unless noted; not decision rules)

| Variant | Biased bins M0 → M2: RA+Dec / intervals | NG DETECTED (RA+Dec / intervals) | A1 (×10⁻⁸) | A2 (×10⁻⁸) | A3 (×10⁻⁸) |
|---|---|---|---|---|---|
| Primary | 45 → 8 / 28 → 8 | yes / no | 4.37 ± 0.06 | 3.14 ± 0.11 | −0.68 ± 0.01 |
| No debiasing | 45 → 7 / 28 → 7 | yes / yes | 4.38 ± 0.06 | 3.15 ± 0.11 | −0.69 ± 0.01 |
| No same-night deweighting | 45 → 9 / 28 → 8 | yes / no | 4.04 ± 0.10 | 3.54 ± 0.12 | −0.68 ± 0.01 |
| Uniform 1″ weights | 44 → 9 / 28 → 9 | yes / no | 4.28 ± 0.07 | 3.40 ± 0.12 | −0.67 ± 0.02 |
| Ground-only | 44 → 4 / 27 → 4 | yes / yes | 3.51 ± 0.23 | 3.60 ± 0.18 | −0.70 ± 0.02 |
| ADES uncertainties as weights (post hoc; 1,404 rejected, 5,467 weights replaced; outlier rejection hit the 8-round cap, then refitted on the final mask) | 47 → 10 / 26 → 10 | yes / no | 3.12 ± 0.08 | 3.66 ± 0.06 | −0.71 ± 0.01 |
| Pre-perihelion data only (all obs. before MJD 60977.0 TDB; last obs. 2025-10-08) | 4 → 3 / 4 → 3 | no / no (p = 4e-18) | 6 ± 2 | 17 ± 4 | −0.4 ± 0.5 |
| Post-perihelion data only (first obs. 2025-10-29) | 8 → 0 / 7 → 0 | yes / yes | 4.66 ± 0.38 | −4.0 ± 1.0 | −1.38 ± 0.16 |
| 1I ground-only (M1 A1) | 0 → 0 / 0 → 0 | no / no (p = 4e-35) | 18.6 ± 2.3 | | |
| 2I, ADES weights | 25 → 2 / 20 → 2 | yes / yes | 4.46 ± 0.16 | 2.44 ± 0.34 | 0.21 ± 0.09 |

A1 spans 3.1–4.4 × 10⁻⁸ across reasonable weighting choices, many times its formal error. The ADES-weight run is a
stress test with a very different selection, not a preferred estimate; it fails the 30% comparison with JPL #55 and
Spada for A1. A3 is stable at −0.67 to −0.71. Under the interval-count convention the detection call flips in four
of the six full-arc 3I variants, while the large residual improvement is present in all of them.

The pre-perihelion non-detection is consistent with published fits in which 3I's NG acceleration was weak early on,
but it does not date the onset of activity. (Our first draft gave a "~15 × too weak" figure here; that was a
scenario in `PRIOR_ART.md` §2.3, not an observed ratio, and is withdrawn.)

## 5. The "artificial object" claims, with numbers

### 5.1 L1 "No outgassing, so not a comet" (Hibberd, Crowl & Loeb 2025)
Contradicted by measurement. JWST (2025-08-06, 3.32 au): CO₂ 1.7 × 10²⁷, CO 3.7 × 10²⁶, H₂O 2.2 × 10²⁶ molecules/s
(Cordiner et al. 2025). Near perihelion, SOHO/SWAN gives H₂O 4 × 10²⁸ (Tan et al. 2026) to 3.2 × 10²⁹ /s (Combi et
al. 2025), two analyses of the same data. Sources in `PRIOR_ART.md`.

### 5.2 L2 "Too large to be an asteroid or comet"
Contradicted. The HST nucleus radius is 1.3 ± 0.2 km for an assumed geometric albedo of 0.04 (Hui, Jewitt et al. 2026), well
inside the comet range.

### 5.3 L3 "The NG acceleration implies propulsion"
Our fit is 5.95 × 10⁻⁷ m/s² at perihelion. The rocket effect of the measured gas, with the frozen ranges (Q 4 × 10²⁸
to 3.2 × 10²⁹ /s, outflow speed 0.5–1 km/s, asymmetry 0.1–0.5, radius 1.1–1.5 km, density 0.3–1 g/cm³), predicts
4.2 × 10⁻⁹ to 2.9 × 10⁻⁶ m/s². The fit is inside, at 4.4 × the central value (Q = 10²⁹ /s, v = 0.7 km/s,
f = 0.3, ρ = 0.5 g/cm³, R = 1.3 km). Turned around, the central inputs imply a nucleus mass of 1.1 × 10¹² kg,
R ≈ 0.8 km at 0.5 g/cm³: **below the adopted 1.1–1.5 km interval**. Q, v and f all have wide ranges, so this is a
scale check.

What the test does not do: it checks only the size of the acceleration. It does not test its direction or its time
profile against the measured Q(t). The water production can also come partly from icy grains in the coma, which
give no recoil to the nucleus. "Consistent" here means the acceleration is not too large or too small for
outgassing; it is a weak test, but one the acceleration could have failed. 2I/Borisov, a comet, has a comparable A1
(4.43 vs 4.37 × 10⁻⁸ au/d²).

### 5.4 L4 "Mass loss of at least 13%" (Loeb, quoted secondhand via J. Wright; we could not read the original)
We can't test this claim properly, because we don't know its assumptions. Two numbers, answering different
questions:
- **Water scenario (frozen test, unfrozen method):** the FREEZE said to integrate the literature Q(t); we used a
  simpler substitute, integrating Q(r) = Q₀ (r/1.4 au)⁻² over the passage inside 3 au gives 9 × 10⁹ to
  7 × 10¹⁰ kg of water: 0.06% to 4.4% of the nucleus mass across the frozen ranges (0.2% to 1.6% at the central size
  and density). This is a symmetric extrapolation of near-perihelion water rates, not an integral of measured Q(t),
  and it leaves out dust, other gases and activity beyond 3 au. It is not a measurement of total mass loss.
- **Momentum (not frozen, added in round 1):** integrating our fitted |A| r⁻² over the same passage gives
  Δv = 4.2 m/s. With a constant effective exhaust speed f·v, the rocket equation needs a mass fraction Δv/(f·v):
  2.0% at the central 210 m/s, 0.8% to 8.5% across 500 to 50 m/s (small-loss approximation; the exact rocket
  equation gives 8.1% at the low end).

For comparison, Frincke & Seligman (2026) estimate 0.40–1.25% from gas, with more from dust erosion. Neither of our
numbers refutes a lower bound whose momentum assumptions we cannot see. We say only that a few percent of the nucleus
mass is enough to produce the measured acceleration with ordinary outgassing.

### 5.5 L5 "Ecliptic alignment, p ≈ 0.2%"
3I's orbit is 4.76° from the ecliptic plane (retrograde, i = 175.24°, JPL #55). Monte Carlo, 2 million incoming
directions each (`results/loeb_mc.json`):

| Population | P(within 4.76°, retrograde only) | P(within 4.76°, either sense) |
|---|---|---|
| Isotropic | 0.17% | 0.35% (analytic 1 − cos 4.76° = 0.345%), about 1 in 290 |
| Modelled thin-disk kinematic population (flux-weighted, focused within 5 au) | 0.19% | 0.39%, about 1 in 260 |

Loeb's 0.2% is the retrograde-only isotropic number, and we reproduce it. Counting both senses gives 0.35%. That
doubling is not new: Adam Hibberd, first author of the 0.2% paper, wrote that it should be multiplied by 2 (i4is,
26 November 2025); S. Novella had remarked in July 2025 that Loeb's figure includes the retrograde direction, and gave a different,
band-based 2.7% (correction
v1.1; earlier versions presented the doubling without credit). The
modelled stellar velocity distribution raises it by about 12%. This is a feature picked after the orbit was known,
one of at least eight in the claim list summarised in `PRIOR_ART.md` (alignment, planet approaches, size,
outgassing, NG acceleration, Ni without Fe, anti-tail, colour). Listing them does not make a trials correction, and
survey detection biases are not modelled.

### 5.6 L6 "Close approaches to Venus, Mars and Jupiter, p ≈ 0.005%"
**Different statistic.** Hibberd, Crowl & Loeb (2025, Table 2) multiply three longitude (phase) tolerances
(5.53%, 3.97%, 2.20%) to get 0.0048%. We test a different event: closest-approach distances. We do not reproduce or
correct their number; ours is an alternative statistic.

Our set-up: Sun-only hyperbolas with 3I's v∞ = 58.0 km/s and q = 1.352 au, perihelion time uniform within ±1 yr,
planets on DE440, distances sampled daily over ±3 yr. This fixes the speed and perihelion distance and samples only
the direction, a hybrid model rather than the full conditional velocity population. Observed minimum distances in
the same model and cadence: Venus 0.646 au, Mars 0.188 au, Jupiter 0.358 au.

| Population | P(all three ≤ observed), any orientation | P(all three, given an orbit within 4.76° of the ecliptic), exact 95% interval |
|---|---|---|
| Isotropic | 0 of 200,000 (< 1.5 × 10⁻⁵, 95%) | 22 of 40,032 = 0.055% (0.034–0.083%) |
| Kinematic | 0 of 200,000 (< 1.5 × 10⁻⁵, 95%) | 26 of 40,270 = 0.065% (0.042–0.095%) |

The referee's independent run gave 223 of 600,000 = 0.037% (isotropic, conditioned), within our interval.
Single approaches become 7–15 × likelier once the orbit lies near the ecliptic (isotropic: Venus 1.0% → 7.4%,
Mars 2.0% → 17.7%, Jupiter 0.24% → 3.6%). The product P(aligned) × P(triple, given aligned) ≈ 0.35% × 0.055% ≈
2 × 10⁻⁶ is the probability of the intersection, "aligned and all three approaches", not of the approaches alone.
Our zero unconditioned hits cannot say what fraction of triples are aligned. Even aligned triples are rare. A number
like this, for features, planets and thresholds chosen after the fact, does not test a hypothesis by itself, and
"artificial" does not predict these distances. Neither calculation is a probability of technology.

### 5.7 1I/ʻOumuamua: what each explanation needs (no verdict, by design)
At 1 au our A1 is 4.3 × 10⁻⁶ m/s².
- Light sail: area-to-mass 0.95 m²/kg (fully absorbing) or 0.48 m²/kg (perfect mirror), i.e. 0.11 or 0.21 g/cm²,
  the same as Bialy & Loeb (2018). This says nothing about manufacture.
- Outgassing, f = 0.5, thermal outflow at 200 K, effective radius 40–110 m, density 0.5–2 g/cm³. At 1 au: H₂O
  8 × 10²⁵ to 7 × 10²⁷ /s; CO and N₂ 6 × 10²⁵ to 5 × 10²⁷; CO₂ 5 × 10²⁵ to 4 × 10²⁷; H₂ 2 × 10²⁶ to 2 × 10²⁸.
  - At 1.8 au (r⁻² scaling), CO₂ needs ≥ 1.6 × 10²⁵ /s, 175 times the Spitzer 3σ limit of 9 × 10²² /s (Trilling
    et al. 2018), and CO needs ≥ 2.0 × 10²⁵ /s, 22 times the corrected Spitzer limit of about 9 × 10²³ /s
    (Seligman et al. 2021). Steady single-species CO₂ or CO outgassing at these sizes conflicts with Spitzer. A short
    observing window cannot exclude intermittent production or a different mass and geometry.
  - Water energy budget (51 kJ/mol): sublimation alone would use 1.0, 4.0, 2.7 and 10.9 times the sunlight
    intercepted by the four model spheres. Even the best case leaves almost nothing, a strong constraint on these
    spheres, as published (Sekanina 2019).
  - H₂ and N₂ are not tested by these limits.
- Cause: open. These numbers exclude only the steady single-species CO₂ and CO models tested here and strain the
  water models; the sail numbers are requirements, not a test.

## 6. Limitations
- The method gate failed (§3.2). Our pipeline has not been shown to match JPL on a bright, long-arc comet.
- The frozen detection rule's bin count was underspecified; the 3I detection call depends on the convention (§1, §4.3).
- Formal errors understate the analysis spread: A1 varies by ~30% across weighting schemes. A2 depends on arc. JPL's
  time-delay DT is not fitted.
- F-test p-values are nominal (not calibrated by simulating the selection pipeline or resampling station-nights).
- HST is under-weighted for 1I. The 1I detection depends on a post-outcome amendment.
- grss deweights consecutive same-station runs; interleaved records can escape the nightly cap.
- Comet photocentre offsets are not modelled. The rocket test is a wide size envelope only; timing and direction
  are not tested. The water scenario is not a total mass-loss measurement.
- The Monte Carlo fixes v∞ and q, ignores survey detection biases, and tests distances, not the published longitude event.
- AI agents did the work under Ricardo Pinho's direction. A blind AI referee reviewed it. No human expert has.

## 7. Reproduce
`run_all.sh`: verifies the frozen inputs, then fits all six objects, the sensitivities, the rocket test, the Monte
Carlo and the summary. `REFRESH=1 run_all.sh` re-fetches the MPC astrometry instead (a newer state: results and
checksums will differ; the observatory codes and archived JPL solutions are not re-fetched). Python 3.12;
`requirements.txt`. The JPL DE440 and sb441-n16 ephemerides are downloaded by `run_all.sh`. grss downloads its
debiasing tables on first import. Fit JSONs include the rejected-observation indices, bin tables and convergence flags.
