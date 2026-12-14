# PRIOR_ART: Non-gravitational acceleration of 3I/ATLAS and 1I/ʻOumuamua, outgassing budgets, and "artificial object" claims

Compiled 2026-12-12; corrected 2026-12-14 for v1.1 (Hibberd/Novella credit, Manfroid vs Guzik & Drahus, Levine & Laughlin; marked "v1.1" where changed). Primary data pulled live from the JPL SBDB/Horizons APIs and the MPC orbit/obs APIs on 2026-12-12; literature read via arXiv abstract/HTML pages and PDFs. Items I could not confirm from a primary source are marked **UNVERIFIED**. Secondhand items (numbers seen only in a third party's summary) are marked **SECONDHAND**.

Unit conversions used throughout: 1 au d^-2 = 20.040 m s^-2; solar gravity at 1 au = 5.930e-3 m s^-2.

---

## 1. 3I/ATLAS (C/2025 N1) orbit

### 1.1 JPL SBDB, current solution (queried 2026-12-12)
Query: `https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=3I&full-prec=true&phys-par=true`
(Note: the parameter `nv-fit=1` from the brief is **not** a valid SBDB parameter; the API returns HTTP 400 "one or more query parameter was not recognized".)

| Field | Value |
|---|---|
| Solution | **JPL #55**, producer D. Farnocchia, soln date 2026-10-21 09:51:09 |
| Comment | "Temporary solution to support JWST Program 13145" |
| Epoch | JD 2461340.5 TDB (2026-Oct-27.0) |
| e | 6.123467394525528 ± 4.3958e-5 |
| q | 1.351998619400212 ± 4.0631e-6 au |
| i | 175.2403121571192 ± 7.68e-5 deg |
| Ω / ω | 323.02518 ± 0.00052 / 128.79694 ± 0.00053 deg |
| a | −0.26388352 au |
| Tp | JD 2460977.941795881 ± 0.000184 TDB = **2025-10-29.4418 TDB** |
| Data arc listed | 2025-10-03 to 2026-10-16 (378 d), **n_obs_used = 117**, RMS 0.416 (normalized) |
| Ephemerides | DE441 + SB441-N16 |
| M1, K1 | 11.8, 7.5 (autocmod 3.0g, 106 obs) |

Non-gravitational model (JPL #55):

| Param | Value (au d^-2) | 1σ | m s^-2 at 1 au |
|---|---|---|---|
| A1 | +4.618075728659534e-8 | 4.838e-9 | 9.25e-7 |
| A2 | −9.559184898971008e-9 | 2.012e-9 | −1.92e-7 |
| A3 | −8.294590264785863e-9 | 1.651e-9 | −1.66e-7 |
| DT | +28.47 d | 9.195 d | (peak of g(r) delayed 28.5 d after perihelion) |
| |A| | 4.79e-8 | | 9.60e-7 (= 1.6e-4 of solar gravity) |

g(r) model: JPL "non-standard" model with ALN = 1, R0 = 1 au, NM = 2, NK = 0, NN = 0, i.e. **g(r) = (1 au / r)^2** evaluated at the time-shifted position r(t − DT) (Yeomans & Chodas 1989 delay). AMRAT = 0.

**Caution (important for a re-fit):** #55 lists only 117 observations starting 2025-10-03, although MPC holds 8,515 observations back to 2025-05-08 (Section 1.3). The comment says "temporary solution", so this looks like a special-purpose fit (possibly a selected/reweighted subset). Its A2 sign (−) also differs from earlier JPL solutions (+). Do not treat #55 as the reference full-arc solution without checking. I could not find the reason for the subset; **UNVERIFIED**.

Earlier JPL solutions (secondary reports):
- JPL as of 2025-12-01: A1 = 7.2 (±2.1) × 10^-8 au d^-2, g = r^-2, "CO2 sublimation" label (quoted in Loeb, arXiv submit/7075403, Dec 2025).
- JPL solution used by Hui et al. (arXiv 2601.21569): A1 = (+4.5 ± 0.1)e-8, A2 = (+1.7 ± 0.1)e-8, A3 = (−6.0 ± 0.2)e-9 au d^-2, r^-2; each ≳10σ.
- JPL **#54** (quoted in Spada, Królikowska & Dones, arXiv 2603.00782): g = (1 au/r)^2 with delay; A1 = 5.320 ± 0.122, A2 = 1.148 ± 0.214, A3 = −0.6854 ± 0.0178 (×10^-8 au d^-2), ΔT = 9.479 ± 1.426 d, 782 obs, |A| = 5.55 ± 0.087e-8.
- Horizons: Rec #90004938; `COMMAND='3I'` works (`DES=C/2025 N1;` failed with 400 when URL-encoded the way I tried).

### 1.2 MPC orbit (queried 2026-12-12 via `https://data.minorplanetcenter.net/api/get-orb`, desig "C/2025 N1")
- Fit 2026-11-24 16:37 with OrbFit 1.0, DE431, force model "AST17"; 8 parameters (6 state + A1, A2; A3 and DT not fit); non-grav model flag `"yc": true` (Yeomans–Chodas-type; g(r) form not stated in the JSON).
- Epoch MJD 61200.0 TT (2026-06-09).
- q = 1.35202855 ± 3.4e-6 au, e = 6.12440 ± 2.5e-5, i = 175.23909 deg, Ω = 323.0190, ω = 128.7927, Tp = MJD 60977.46015 (2025-10-29.46).
- **A1 = 3.2576e-8 ± 1.54e-9, A2 = 2.2281e-8 ± 1.36e-9 au d^-2** (|A| = 3.95e-8 au d^-2 = 7.9e-7 m s^-2).
- nobs_optical 8314, selected 8201, arc 365 d (2025–2026), normalized RMS 0.534, quality "good".

### 1.3 MPC astrometry available
`https://data.minorplanetcenter.net/api/get-obs` with `{"desigs":["C/2025 N1"],"output_format":["OBS80"]}` returned **8,515** 80-column records on 2026-12-12: first 2025-05-08.518 (precovery), last 2026-05-15. By month: 2025-05: 18, 06: 31, 07: 2634, 08: 1052, 09: 524, 10: 26 (solar conjunction), 11: 804, 12: 1538; 2026-01: 1128, 02: 522, 03: 160, 04: 14, 05: 3. Includes spacecraft astrometry (e.g. Mars-orbiter/TGO, Psyche, Lucy, HST, per Spada et al. Tier 1 list).

### 1.4 Published non-grav estimates
| Source | Arc / data | Model | A1, A2, A3 (au d^-2) | Notes |
|---|---|---|---|---|
| Chandler et al. 2025 (Rubin), arXiv 2507.13409 | pre-perihelion | — | no significant NGA from pre-perihelion data alone (as summarized in search; **UNVERIFIED** wording) | |
| Cloete, Loeb & Vereš 2025, arXiv 2509.21408 | MPC 2025-05-15 to 09-23 | gravity-only residuals | **upper limit ~3e-10** | → claimed M > 3.3e16 g, D > 5 km. Disputed (see §3.3). |
| Eubanks et al. (cited by Wright and by Forbes & Butler) | to ~Oct 2025 | | A1 = (8.25 ± 1.97)e-7 (Wright's quote, **SECONDHAND**) | Later Eubanks solution with time lag used by Forbes & Butler. |
| Ahuja, Ganesh et al. 2026, RNAAS 10, 19 (arXiv 2601.17083) | | JPL CO2 r^-2 vs Find_Orb H2O sym/asym | values in full text, not extracted | perijove 0.358 au |
| **Spada, Królikowska & Dones 2026, A&A (aa59645-26), arXiv 2603.00782** | 8339 obs 2025-05-08 → 2026-04-14; fit 7950, validation 389 | gr0, ng1 (sym r^-2), ng2 (delay), ng3 (asym) | see table below | Eggl+2020 debias, Carpino+2003 rejection, tiered weights |
| Hui, Jewitt et al. 2026, ApJL, arXiv 2601.21569 | JPL | r^-2 | 4.5e-8, 1.7e-8, −6.0e-9 | used to derive R_n |
| Forbes & Butler 2025, arXiv 2512.18341 | Eubanks lag solution | | (not extracted) | D = 820–1050 m for ζ=0.5, ρ=0.5 |
| Thoss, Loeb & Burkert 2026, arXiv 2603.15735 | own fit | prefers a_ng ∝ r^-2 | (not extracted) | R = 0.42 km if CO2-driven |
| Neukart 2025, arXiv 2511.07450 | (uses Marsden params) | thermophysical | — | CO-driven outgassing can supply accel for R = 0.5–3 km; CO2 "dynamically ineffective" (single author, physics.gen-ph) |

Spada et al. Table 3 (units 1e-8 au d^-2):

| Model | Arc | N obs | A1 | A2 | A3 | |A| | ΔT (d) | RMS″ |
|---|---|---|---|---|---|---|---|---|
| gr0 gravity-only | full | 7669 | — | — | — | — | — | 0.850 |
| ng1 sym r^-2 | full | 7790 | 4.941 ± 0.073 | 1.801 ± 0.089 | −0.762 ± 0.010 | 5.314 ± 0.075 | — | 0.769 |
| ng1-pre | 05-08 → 10-29 | 4236 | 9.305 ± 1.186 | 2.826 ± 2.395 | −3.099 ± 0.315 | 10.206 ± 1.272 | — | 0.771 |
| ng1-post | 10-29 → 2026-02-19 | 3569 | 8.753 ± 1.018 | −5.297 ± 5.030 | −1.571 ± 0.245 | 10.352 ± 2.715 | — | 0.766 |
| ng2 delayed | full | 7794 | 5.381 ± 0.085 | 1.149 ± 0.139 | −0.760 ± 0.010 | 5.554 ± 0.087 | 7.49 ± 0.92 | 0.771 |
| ng3 asym, m=2 | full | | 5.27 ± 0.07 | 1.18 ± 0.14 | −0.75 ± 0.01 | 5.45 ± 0.08 | (m_pre 2.25, m_post 1.75) | 0.770 |

(ng3 for m = 1.0 … 3.0 gives |A| = 3.40 … 8.53e-8: the amplitude is degenerate with the assumed radial exponent.) Key conclusions: NGA clearly required; pre- and post-perihelion-only arcs give **mutually incompatible** NGA parameters; systematic (astrometric bias, model) errors exceed formal errors; full-arc result agrees with JPL.

### 1.5 Pre- vs post-perihelion detection (perihelion 2025-10-29.44 TDB, q ≈ 1.352–1.357 au)
- Pre-perihelion ground arcs through Sep 2025: no significant NGA (Rubin team; Cloete et al. UL 3e-10 au d^-2). Wright notes that orbit fits absorb part of any perturbation, so a residual-based "upper limit" is not a bound on A1 (realistic sensitivity ~1e-7–1e-6 au d^-2 on that arc per Eubanks, **SECONDHAND**).
- NGA appeared in JPL fits once post-perihelion data (Nov 2025 on) were added; JPL reported it publicly around 2025-11/12.
- Spada et al. fit a pre-perihelion-only arc (to 10-29, which includes late-Sept/Oct spacecraft astrometry) and do get a non-zero A1 = 9.3 ± 1.2e-8 but with larger magnitude than the full-arc value, so the pre-only detection depends on the Oct data and model.

---

## 2. 3I/ATLAS activity and physical properties

### 2.1 Gas production rates
| Date (2025) | r_H (au) | Instrument / paper | Species: Q (s^-1) |
|---|---|---|---|
| Jul 31–Aug 1 | ~3.5 | Swift/UVOT, Xing et al. arXiv 2508.04675 | H2O (0.74 ± 0.50)e27 (marginal) |
| Aug 6 | 3.32 (in) | JWST/NIRSpec, Cordiner et al. ApJL, arXiv 2508.18209 | CO2 9.50e26 ± 0.05e26 (1.25″ aperture), **terminal/whole-coma 1.70e27 ± 0.01e27**; CO 1.70e26 (ap.) / 3.7e26 ± 0.2e26 (terminal); H2O 1.07e26 (ap.) / 2.23e26 ± 0.08e26 (terminal); OCS 8.9e23 / 1.7e24 (tentative). CO2/H2O = 7.6 ± 0.3. Active areas CO2 3.1 km², H2O 2.2 km², CO 0.2 km² |
| Aug 1–15 | ~3.2–3.4 | SPHEREx, Lisse et al. arXiv 2512.07318 | H2O 3.2e26 (±20%), 12CO2 1.6e27 (±10%), 13CO2 1.3e25, CO 1.0e26 (±25%); nucleus R < ~2.5 km |
| Aug 18–20 | 2.90 | Swift/UVOT, Xing et al. | H2O (1.36 ± 0.35)e27 ≈ 40 kg/s; active area ≥ 7.8 km² (>8% of surface); icy-grain extended source |
| Aug 21 | 2.85 | VLT X-shooter, Rahatgaonkar et al. ApJL 995 L34 (arXiv 2508.18382) | Ni log Q = 23.30 ± 0.07 atoms/s (published; arXiv v1 had 22.67 ± 0.07), Q(Ni) ∝ r^-7.7±1.0; CN log Q = 24.81 ± 0.01, ∝ r^-6.7±0.2; Fe I not detected at that time |
| Aug–Oct | 3.14 → 1.85 | VLT UVES, Hutsemékers et al. arXiv 2509.26053 | Fe I detected below 2.64 au; Ni/Fe ratio went from "extreme" to normal (Solar-System-comet-like) approaching the Sun; total NiI+FeI ≥10× typical comets |
| pre-peri | 2.27, 1.96 | radio OH (paper not identified; seen in search) | OH (1.32 ± 0.47)e28, (1.89 ± 0.37)e28 (**UNVERIFIED**) |
| Nov 6 | 1.40 (out) | SOHO/SWAN, Combi et al. arXiv 2512.22354 | **H2O 3.17e29** (Nov 8: 2.31e29); decline to 1–2e28 by ~Dec 9 |
| Nov (same data) | | SOHO/SWAN reanalysis, Tan, Yan & Li, ApJL, arXiv 2601.15443 | peak H2O ≈ 4e28 (factor ~8 lower than Combi); Q ∝ r^-5.9±0.8 inbound, r^-3.3±0.3 outbound |
| ~Nov 29 | 1.76 (out) | TRAPPIST, ATel #17515 | OH (1.67 ± 0.27)e28; high dust/gas; Afρ 4× pre-perihelion at same r. ATel #17538: rates dropped >50% in 10 d; log C2/CN = +0.06 (typical) |
| Dec 7 | | (source in search; **UNVERIFIED**) | OH (6.93 ± 1.13)e27 → H2O 8.4e27 |
| Dec 15–16 / 27 | 2.20 / 2.54 | JWST/MIRI, Belyakov et al. arXiv 2601.22034 | H2O 3.78e27 → 1.05e27 (as cited by a later paper); strongly enhanced CO2:H2O; extended icy-grain H2O source |

Compilation: Frincke & Seligman 2026 (MNRAS, arXiv 2606.01377) provide a machine-readable table (GitHub) of all reported volatile/refractory rates and integrate them: gas loss removed 1.71–5.24 m of radius, ~1e10 kg, **0.40–1.25% of the initial mass**; with dust/gas 1–4, erosion >10 m. Lower limits.

Dust: Jewitt et al. 2025 HST pre-perihelion dust 12–120 kg/s (as cited in Cordiner et al.; **SECONDHAND**). Post-perihelion high dust-to-gas (TRAPPIST).

### 2.2 Nucleus size and mass
- Jewitt et al. 2025 ApJL 990 L2 (arXiv 2508.02934), HST 2025-07-21: r_n ≤ 2.8 km (p = 0.04), cross-section < 2.4e7 m². NASA release: D between 0.32 and 5.6 km.
- **Hui, Jewitt, Mutchler, Agarwal & Kim 2026 ApJL (arXiv 2601.21569)**, HST Dec 2025–Jan 2026: p_V·C_n = 0.22 ± 0.07 km², H_n,V = 17.1 ± 0.4, **R_n = 1.3 ± 0.2 km** (p_V = 0.04); axis ratio ≥ 2:1.
  - Their rocket-effect check: Q_H2O = 3.2e29 at 1.401 au, v = 0.7 km/s, κ = 0.5, ρ = 0.5 g cm^-3 → R_n = 1.5 ± 0.1 km (≤1.9 km for κ=1): "excellent agreement" with photometry. Caveat: if icy grains supply the water, these are upper limits.
- Forbes & Butler 2025: D = 820–1050 m (ζ = 0.5, ρ = 0.5; scales as (ζ/ρ)^(1/3)).
- Thoss, Loeb & Burkert 2026 (submitted A&A): CO2-driven → R = 0.42 km, M = 1.6e11 kg; water-driven → R = 0.74–1.15 km, M = 8.5–32e11 kg.
- Cloete, Loeb & Vereš 2025: M > 3.3e16 g, D > 5 km (superseded by detected NGA; Wright: arithmetic gives ~1e17 g, and correcting for fit absorption gives an *upper* limit ~1.5e16 g, **SECONDHAND**).
- Earlier NG-based: 0.26–0.53 km (Eubanks et al.; Forbes & Butler early), >2.5 km (Cloete et al.) per Hui et al.

### 2.3 Rocket-effect sanity numbers (my arithmetic, for the planned check)
a = f · Ṁ · v / M, with Ṁ = Q · μ · m_u.
- M(R = 1.3 km, ρ = 500 kg m^-3) = 4.6e12 kg.
- Near perihelion: Q_H2O = 3.2e29 s^-1 → Ṁ = 9.6e3 kg/s; v = 0.7 km/s, f = 0.5 → a = 7.3e-7 m s^-2. JPL #55 |A|·(1/1.40)^2 = 4.9e-7 m s^-2. **Agreement within a factor 1.5.** Using Tan et al.'s 4e28 instead gives 9e-8 m s^-2 (factor ~5 low; would need smaller/less dense nucleus, R ≈ 0.75 km).
- Pre-perihelion, 3.32 au: CO2 1.7e27 s^-1 → 124 kg/s; v ≈ 0.4 km/s, f = 0.5 → a ≈ 5e-9 m s^-2, versus r^-2 extrapolation of the post-perihelion fit 8.7e-8 m s^-2. Activity at 3.3 au is ~15× too weak to follow the r^-2 law fitted after perihelion. Consistent with (i) non-detection pre-perihelion, (ii) Spada et al.'s pre/post incompatibility, (iii) a steeper/delayed g(r) (H2O-dominated, peaking after perihelion: JPL DT = +28 d; SWAN outbound slope r^-3.3).
- Fraction of mass: Frincke & Seligman 0.4–1.25% from gas. Loeb's "≥13% mass loss" (see §3) is ~10× larger than the integrated observed production.

---

## 3. "Artificial object" claims (Loeb and co-authors) and rebuttals

### 3.1 Hibberd, Crowl & Loeb, arXiv 2507.12213 (v1 2025-07-16, v2 07-21, v3 2025-10-15), "Is the Interstellar Object 3I/ATLAS Alien Technology?"; journal ref given as Int. J. Aerodynamic Control & Avionic Mechanics 1(1), 2025
Read from v3 PDF. Table 1, "considerations which support the hypothesis":
1. Orbit nearly in ecliptic, retrograde, i = 175.11°: **p ~ 0.2%** (computed as π(5°/57°)²/(4π) = 2e-3, i.e. solid-angle cap for a 5° tilt).
2. "Too large to be an asteroid": p ≲ 1e-6 × 1I (size estimate ~10–20 km from no-coma assumption; refuted by HST R ≤ 2.8 km, now 1.3 km).
3. "No evidence of cometary outgassing" (refuted by JWST/SPHEREx/Swift, Aug 2025).
4. Close approaches: Venus ~0.65 au (p 5.53%), Mars ~0.19 au (3.97%), Jupiter ~0.36 au (2.20%); combined **p ~ 0.005%** (stated as an upper bound).
5. Perihelion on far side of Sun from Earth: p ~ 7%.
6. Perihelion is optimal for a "reverse Solar Oberth" manoeuvre.
7. Radiant made it hard to detect earlier.
8–9. Low ΔV to intercept Jupiter / Mars (< 5 km/s for Venus/Mars before given dates).
- Hypothetical: a Jupiter rendezvous would need **A ~ 5.85e-5 au d^-2 at 1 au (1.17 mm s^-2)**, λ ≳ 0.20, sail areal density < 7.8 g m^-2; a 10 km radius 1-µm iron sail would be ~4.8e6 kg. Abstract version: "~5.9e-5 au d^-2 ... would indicate an intent to intercept Jupiter."
- **Measured |A| ≈ 4–5.5e-8 au d^-2 is ~1,200× smaller than the 5.85e-5 they said would indicate a Jupiter intercept.** It is also mostly radial with r^-2 / delayed form, like ordinary comets.
- The paper itself states: "By far the most likely outcome will be that 3I/ATLAS is a completely natural interstellar object, probably a comet."
- Also cites 1I A1 = (4.92 ± 0.16)e-6 m s^-2 (Micheli).

### 3.2 Loeb's later claims (Medium blog avi-loeb.medium.com, returns HTTP 403 to fetch; content via his arXiv drafts and secondary sources)
- Ecliptic alignment 4.89° → probability 0.002 (Medium "Why is the orbital plane of 3I/ATLAS inclined by 5 degrees...", **SECONDHAND** via search snippet). Hibberd's own note ("3I/ATLAS in Plane Language", i4is, 2025-11-26, https://i4is.org/3i-atlas-in-plane-language/) derives the 0.2% as (1 − cos 5°)/2 (the same cap as the formula in §3.1 item 1, to rounding) and says it should be multiplied by 2 for the south polar axis, i.e. either sense; it also describes a band-counting alternative that gives a much higher probability, and calls it flawed (arrival latitude is not orbital inclination). S. Novella (NeuroLogica, 2025-07-22, https://theness.com/neurologicablog/avi-loeb-and-the-alien-technology-hypothesis/) noted that Loeb's figure includes the retrograde direction and gave 2.7% from a band count. (v1.1: read first-hand 2026-12-14; earlier versions marked this SECONDHAND and the release did not credit it.)
- Anomaly list ("The 15 Anomalies of 3I/ATLAS"; "Anomalies of 3I/ATLAS, Organized by Likelihood", 2025-11-23). Wright's 2025-11-09 rebuttal quotes Loeb's likelihoods (**SECONDHAND**): ecliptic within 5°: 0.2%; nucleus mass (from no NGA): <0.1%; arrival time "fine-tuned": 0.005%; Ni/CN ratios: <1%; negative polarization: <1%; alignment with Wow! signal within 9°: 0.6%; **non-grav acceleration requiring at least 13% mass loss**; Loeb scale rank 4, and Loeb's ≥20%–40% chance of artificial origin.
- Ni without Fe ("only known in industrial Ni alloys via carbonyl"): addressed by Fe I detection below 2.64 au and ratio normalizing (Hutsemékers et al. 2509.26053); Ni carbonyl sublimation / low-activation dust release (Rahatgaonkar et al.; arXiv 2605.07652); Fe I and Ni I together, with Ni/Fe above solar, were found in Solar System comets (Manfroid et al. 2021, Nature 593, 372); Ni I without detected Fe I was seen in the interstellar comet 2I/Borisov (Guzik & Drahus 2021, Nature 593, 375). (v1.1: earlier versions credited Manfroid et al. with Ni without Fe.)
- Anti-tail and jets wobble: wobble period 7.74 ± 0.35 h Jul–Aug 2025 (Serra-Ricart et al., per Loeb post; **SECONDHAND**). Keto & Loeb 2025 MNRAS (staf2054): anti-tail from sublimating icy grains (natural model co-authored by Loeb). Wright: sunward anti-tails explained by Sekanina 1974 and seen in C/2014 UN271.
- Loeb, "Is the anti-tail of 3I/ATLAS composed of macroscopic non-volatile objects?" (draft 2025-12-12, arXiv submit/7075403; lweb.cfa.harvard.edu/~loeb/Tail_arXiv.pdf): uses JPL A1 = 7.2(±2.1)e-8 au d^-2 = **Δ = 2.4e-4 of solar gravity**; swarm displaced by Δ·r ≈ 6.5e4 km (0.8′) at r = 2.7e8 km on 2025-12-01.
- "The non-gravitational acceleration of 3I/ATLAS is not directed away from the Sun" (Medium; content not retrievable, 403). Point concerns A2/A3 ≠ 0. Ordinary comets routinely have non-zero A2, A3 (§5).
- Thoss, Loeb & Burkert 2603.15735: treats NGA as natural outgassing and derives R, M (above), so Loeb's own group now models it as a comet rocket effect.

### 3.3 Rebuttals
- J. Wright (Penn State, AstroWright blog, sites.psu.edu/astrowright): "3I/ATLAS's Anti-Tail Isn't Unique" (2025-09-29); "No, Loeb Has Not Shown the Size of 3I/ATLAS to be around 5 km" (2025-10-24); "Loeb's 3I/ATLAS 'Anomalies' Explained" (2025-11-09); "3I/ATLAS is Still Intact and Still a Comet" (2025-11-14); "Loeb's Behavior is Reckless" (2025-12-07). Quantitative points: orbit fit absorbs perturbations (factor ~6), so the residual cannot bound A1; Loeb's paper's own accel reproduces as 7e-8 cm s^-2 not 2e-7; 13% mass loss is normal for comets; radiation pressure on dust ~1000× solar-wind ram pressure.
- NASA (T. Statler): "It looks like a comet. It does comet things." (press).
- Peer-reviewed natural-comet results that answer specific claims: JWST/SPHEREx/Swift outgassing (claim 3); HST size (claim 2); Hui et al. 2026 (R ≈ 1–1.5 km) and Forbes & Butler 2025 (diameter 820–1050 m) show NGA consistent with observed outgassing; Spada et al. 2026 show the A2/A3 values are model/data-selection sensitive; Frincke & Seligman 2026 integrated mass loss ≈ 0.4–1.25%.
- No peer-reviewed paper found that specifically re-derives the 0.2% ecliptic or 0.005% planetary-approach probabilities. (v1.1: two non-peer-reviewed posts do discuss the 0.2%: Hibberd's i4is note re-derives it and says to double it, and Novella disputes it; see §3.2.) Points to make: (a) a posteriori selection of "interesting" coincidences; (b) discovery bias: ATLAS/ground surveys find objects near the ecliptic/opposition more readily; (c) at 3 objects, i = 123°, 44°, 175° gives no meaningful distribution test; (d) a near-ecliptic retrograde orbit automatically passes near the orbits of several planets, so the 0.005% is not independent of the 0.2%. **These are my arguments, not from a found source.**

---

## 4. 1I/ʻOumuamua

### 4.1 JPL SBDB (queried 2026-12-12)
Solution **JPL #16**, "Sol. 7c, Micheli et al. 2018", producer D. Farnocchia, soln 2018-06-26; epoch JD 2458080.5; arc 2017-10-14 → 2018-01-02 (80 d), 207 obs, RMS 0.436; DE431/SB431-N16.
e = 1.201133796 ± 2.1e-5; q = 0.255911581 ± 6.7e-6 au; i = 122.7417°; Tp = JD 2458006.00732 (2017-09-09.507).
- A1 = 2.790193e-7 ± 3.574e-8 au d^-2; A2 = 1.441264e-8 ± 2.445e-8; A3 = 1.573923e-8 ± 2.249e-8.
- g(r): CO-like Marsden form, ALN = 0.0408373, R0 = 5 au, NM = 2, NN = 3, NK = 2.6 (g(1 au) = 1.000). So A1·g(1) = 5.59e-6 m s^-2 (9.4e-4 of solar gravity). A2, A3 consistent with zero.

### 4.2 Micheli et al. 2018, Nature 559, 223 (doi 10.1038/s41586-018-0254-4)
- Pure radial A1 r^-2: **A1 = (4.92 ± 0.16) × 10^-6 m s^-2 at 1 au, formal 30σ**. (Accepted-manuscript versions quote 5.01 ± 0.16e-6, per search; **published value 4.92**.)
- χ² (6 params gravity-only) = 1031 (χν² 2.53); radial r^-k, k = 0,1,2,3: χ² = 99, 80, 81, 98. **r^-1 and r^-2 equally good**; constant and r^-3 disfavored. RTN adds little; A2, A3 < 1σ. gCO 7a/7c: χ² 84/79; gH2O 7b/7d/7e: 111/89/86.
- Robustness: post-Oct-25 only 17σ; HST+one ground set ≥11σ; ground-only 7.1σ; 1″ floor 7.0σ.
- Accel at 1.4 au on Oct 25: 2.7e-6 m s^-2. Required gas Q = 0.7–140 kg/s (best 10 kg/s) with ζv = 150–450 m/s. Thermal model: Q_H2O = 4.9e25 s^-1 (1.5 kg/s) + Q_CO = 4.5e25 s^-1 (2.1 kg/s) within factor 2–3; needs CN depletion >15× vs water; predicts 0.4 kg/s dust (undetected unless grains ≳100 µm–mm).
- Radiation pressure: AMR 0.5–1 m² kg^-1 → bulk density 0.1–1 kg m^-3, or a shell of normal material a few mm thick; judged implausible.

### 4.3 Hypotheses
- **Bialy & Loeb 2018, ApJL 868, L1 (arXiv 1810.11490)**: radiation-pressure light sail, m/A ≈ 0.1 g cm^-2, thickness 0.3–0.9 mm.
- **Trilling et al. 2018, AJ 156, 261 (arXiv 1811.08072)**: Spitzer 2017-11-21/22 non-detection; 3σ Q(CO2) < 9e22 molecules s^-1, Q(CO) < 9e21 s^-1 (CO value later called a scaling error; corrected implied CO limit ~9e23 s^-1, and a factor ~116 issue noted in arXiv 2107.06834; **check the erratum**). Dust limits.
- **Sekanina 2019, arXiv 1905.00935** "Outgassing as trigger of 1I's NGA: could this hypothesis work at all?": water production limited to ~4e23 molecules s^-1 (small active area); momentum conservation requires bulk density < 0.001 g cm^-3 → proposes a very porous dust aggregate/debris (see also Sekanina 2019 arXiv 1901.08704, debris of a disintegrated comet; **arXiv ID not re-verified**). Energy budget: H2O (51 kJ mol^-1) cannot be the accelerant given 1I's insolation.
- **Seligman & Laughlin 2020, ApJL 896, L8 (arXiv 2005.12932)**: H2 ice; water sublimation energetically inconsistent; surface-wide H2 jet scaling with flux; formation in GMC cores (n ~ 1e5, T ~ 3 K), age ~100 Myr. Critiques: Hoang & Loeb 2020 (H2 ice destroyed in transit, ApJL 899, L23, **not re-read**); Levine & Laughlin 2021, ApJ 912, 3, arXiv:2103.05449, a formation study of solid-hydrogen bodies in starless cores that finds them possible only in narrow conditions (about 2.8 K and strong shielding), by a group that includes an author of the H2 proposal (v1.1: earlier versions cited a non-existent "Levine & Jackson 2021").
- **Jackson & Desch 2021, JGR Planets (arXiv 2103.08788) + Desch & Jackson 2021**: N2 ice fragment of an exo-Pluto; 45 × 44 × 7.5 m at 1.42 au, albedo 0.64; ejected 0.4–0.5 Gyr ago.
- **Bergner & Seligman 2023, Nature 615, 610 (arXiv 2303.13698)**: radiolytic H2 entrapped in H2O ice, released on annealing; matters-arising critique by Ligterink (Nature, Nov 2023) on H2 yield.
- Seligman/Laughlin energy-budget statement: only H2, Ne, N2, Ar (and CO marginally) allowable accelerants for an oblate spheroid (from secondary citation; **SECONDHAND**).
- Spada 2023, arXiv 2304.06964: reanalysis, preference for radially directed NGA.
- Katz 2019 (arXiv 1904.02218) argued against NGA; Rafikov 2018 on spin-up torques.

---

## 5. Controls: 2I/Borisov and Solar System comets

### 5.1 2I/Borisov, JPL SBDB #54 (2024-06-24, Farnocchia)
Arc 2019-02-24 → 2020-09-30 (584 d), 964 obs, RMS 0.400; q = 2.006521 au, e = 3.356476, Tp = JD 2458826.0528 (2019-12-08).
A1 = 4.8596e-8 ± 4.05e-9, A2 = 1.8799e-8 ± 6.0e-9, A3 = 2.8355e-9 ± 7.2e-10 au d^-2, DT = −65.1 ± 11.0 d, g = (1 au/r)^2 (ALN = 1, R0 = 1, NM = 2). |A1| = 9.7e-7 m s^-2 at 1 au, about the same as 3I.
- Hui et al. 2020, AJ (arXiv 2003.14064): NGA detected, g ∝ r^-(1±1); R_n ≲ 0.4 km (ρ = 0.5).
- Jewitt et al. 2020 HST: r_n ≤ 0.5 km; NG-based r_n > 0.2 km (ρ = 500).
- 2I water ~ 1e27 s^-1 near perihelion (Xing et al. 2020, **not re-read here; UNVERIFIED**).

### 5.2 JPL SBDB A1/A2/A3 for Solar System comets (queried 2026-12-12; au d^-2; JPL default water g(r) unless noted)
| Comet | Sol. | q (au) | A1 | A2 | A3 | DT (d) | Notes |
|---|---|---|---|---|---|---|---|
| 103P/Hartley 2 | K233/5 | 1.06 | 1.385e-9 | 1.464e-10 | 1.812e-10 | 12.2 | SPHEREx says 3I resembles 103P; D 1.6 km |
| 46P/Wirtanen | K243/4 | 1.06 | 4.097e-9 | −1.247e-9 | 6.906e-10 | −14.1 | |
| 67P/C-G | K284/1 | 1.24 | 1.043e-9 | −6.73e-11 | 2.96e-10 | 45.7 | Rosetta mass 1.0e13 kg; Q_H2O peak ~1e28 |
| 2P/Encke | K273/37 | 0.339 | 8.16e-11 | 3.30e-12 | — | — | |
| 1P/Halley | 75 | 0.575 | 4.887e-10 | 1.555e-10 | — | S0 = 578 | |
| C/2023 A3 (T-ATLAS) | 113 | 0.391 | 1.419e-8 | 1.348e-9 | — | — | |
| C/2021 A1 (Leonard) | 32 | 0.615 | 5.812e-8 | −2.033e-8 | 1.102e-8 | — | disintegrated; |A| comparable to 3I |
| C/2022 E3 (ZTF) | 82 | 1.11 | — | −5.87e-10 | −1.688e-9 | — | |
| C/2020 F3, C/1995 O1, C/2014 UN271, 12P | | | (gravity-only) | | | | |

So 3I's |A| ≈ 4–5e-8 au d^-2 is ~10–50× larger than km-size Jupiter-family comets with Q ~ 1e28, consistent with a small (~1 km) nucleus with Q ~ 1e29 (A ∝ Q/M), and similar to the disintegrating LPC Leonard and to 2I. Micheli et al. Extended Data Fig. 1 shows 1I's A1 also falls within the Solar-System-comet range.

### 5.3 A1–water-production–mass relations
- Marsden, Sekanina & Yeomans 1973, AJ 78, 211: the A1, A2, A3 g(r) formalism (g = α (r/r0)^-m [1 + (r/r0)^n]^-k; water: r0 = 2.808 au, m = 2.15, n = 5.093, k = 4.6142, α = 0.1113).
- Yeomans & Chodas 1989, AJ 98, 1083: asymmetric/delayed (DT) model (**not re-read**).
- Rickman 1986/1989 (mass from ΔP vs gas production; **not re-read**).
- Sosa & Fernández 2009, MNRAS 393, 192 (arXiv 0811.0745): M = Q·m·⟨u⟩ / J, J = √(A1² + A2²)·g(r), with Q from the visual light curve.
- Sosa & Fernández 2011, MNRAS 416, 767, "Masses of long-period comets derived from non-gravitational effects – analysis of the computed results and the consistency and reliability of the non-gravitational parameters": LPCs are "hyperactive" (Q above free-sublimation models); D correlates linearly with H. (Volume/page **UNVERIFIED**.)
- Jewitt-style rocket relation used by Hui et al. 2020, 2026: R_n = [3 κ v Q μ m_u / (4π ρ a)]^(1/3).

---

## 6. Python tools

| Tool | Install | MPC data | Non-grav | Debias/weights | Ref |
|---|---|---|---|---|---|
| **grss** (Gauss-Radau Small-body Simulator; Makadia, Chesley, Eggl, Farnocchia) | `pip install grss` (v4.6.0 on PyPI 2026-12; Python ≥3.10). If wheel fails: `pip install grss --no-binary grss`. **Not pip-installable on Intel Macs** (build from source). First import downloads SPICE kernels and debias tables. | `grss.fit.fit_optical.get_optical_obs(body_id, ...)` → `get_mpc_raw_data()` calls `https://data.minorplanetcenter.net/api/get-obs` (ADES); also Gaia FPR obs (`add_gaia_obs`), JPL radar. `fit_utils.get_sbdb_info()` pulls SBDB solution incl. NG params, mapping A1→a1, A2→a2, A3→a3, DT→dt, ALN→alpha, NK→k, NM→m, NN→n, R0→r0_au | Full Marsden/JPL model incl. DT | `apply_debiasing_scheme` (Eggl et al. 2020, low/high-res), `apply_weighting_scheme` (Vereš et al. 2017 `obswgt_veres2017.inp`), `deweight_obs` (per-night), `eliminate_obs` | Makadia et al. 2025, PSJ 6, 85; JOSS |
| **ASSIST + REBOUND** | `pip install rebound assist` (assist 1.2.3, rebound 5.2.4). Needs JPL DE440/441 planetary file and `sb441-n16.bsp`. | none built in; feed it state vectors (e.g. MPC orbit → ASSIST tutorial at docs.minorplanetcenter.net) | Marsden 1973 position/velocity-dependent NG forces; first-order variational equations for fitting | none; write your own least squares | Holman et al. 2023, PSJ 4, 69 (doi 10.3847/PSJ/acc9a9); IAS15 |
| **Find_Orb** (Bill Gray, projectpluto.com) | C/C++ source (GitHub Bill-Gray/find_orb); not a PyPI package as far as I found (**UNVERIFIED**); command-line `fo` can be scripted from Python | reads MPC 80-col/ADES files; can fetch from MPC | A1/A2/A3 with several g(r) incl. r^-2, water, CO-like; DT | built-in debiasing and weighting options | used by Ahuja et al. for 3I |
| OrbFit (MPC's fitter) | Fortran, not pip | — | A1, A2 (yc model used for 3I) | | MPC orbit above |
| astroquery | `pip install astroquery` | `astroquery.mpc.MPC.get_observations('3I')`, JPL Horizons/SBDB modules | — | — | |

Debias and weight references:
- Eggl, Farnocchia, Chamberlin & Chesley 2020, Icarus 339, 113596, "Star catalog position and proper motion corrections in asteroid astrometry II: the Gaia era".
- Vereš, Farnocchia, Chesley & Chamberlin 2017, Icarus 296, 139, "Statistical analysis of astrometric errors for the most productive asteroid surveys".
- Carpino, Milani & Chesley 2003, Icarus 166, 248 (outlier rejection).

Raw data URLs for the check:
- SBDB: `https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=3I&full-prec=true&phys-par=true` (also `sstr=1I`, `sstr=2I`)
- Horizons: `https://ssd.jpl.nasa.gov/api/horizons.api?format=text&COMMAND='3I'&OBJ_DATA=YES&MAKE_EPHEM=NO`
- MPC orbit: `GET https://data.minorplanetcenter.net/api/get-orb` JSON body `{"desig":"C/2025 N1"}`
- MPC obs: `GET https://data.minorplanetcenter.net/api/get-obs` JSON body `{"desigs":["C/2025 N1"],"output_format":["OBS80"]}` (or `"ADES_DF"`, `"XML"`)

---

## 7. Notes for the planned fit
1. Expect gravity-only to fail on the full 3I arc (Spada: RMS 0.850″ vs 0.769″) and to fit acceptably on the pre-Sep-2025 arc.
2. The A2/A3 values are model-dependent (A2 sign flips between JPL #54/Hui (+) and #55 (−); Spada's post-only A2 = −5.3 ± 5.0). Report A1 and |A| as the robust quantities and A2/A3 with model scatter.
3. Use a delayed or asymmetric g(r): JPL DT = +9.5 d (#54) to +28.5 d (#55); Spada ng2 7.5 d. Water production peaked/remained high after perihelion (SWAN), and the CO2→H2O transition with distance means a single r^-2 law cannot cover 4.4 → 1.36 → 3 au.
4. For the rocket check use Q_H2O near 1.4 au (3.2e29 Combi vs 4e28 Tan: an 8× discrepancy that dominates the error), v = 0.5–0.8 km/s, f = 0.3–1, ρ = 0.3–1 g cm^-3, R = 1.3 ± 0.2 km (HST). Result: observed accel is consistent with outgassing within factor ~1.5 for Combi rates; no residual acceleration needs a non-natural explanation.
5. For 1I the issue is the reverse: an NGA of 5e-6 m s^-2 with no detected gas (CO2 < 9e22 s^-1) → needs H2/N2/CO or a fluffy/porous body or radiation pressure with AMR 0.5–1 m² kg^-1.

---

## References
- JPL SBDB API docs: https://ssd-api.jpl.nasa.gov/doc/sbdb.html
- MPC Explorer API: https://data.minorplanetcenter.net/api/ (get-orb, get-obs)
- Spada, Królikowska & Dones 2026, A&A, "Systematic and statistical uncertainties in the nongravitational acceleration of 3I/ATLAS", arXiv:2603.00782; https://www.aanda.org/articles/aa/full_html/2026/10/aa59645-26/aa59645-26.html
- Hui, Jewitt, Mutchler, Agarwal & Kim 2026, ApJL, arXiv:2601.21569
- Jewitt, Hui, Mutchler, Kim & Agarwal 2025, ApJL 990, L2, arXiv:2508.02934
- Cordiner et al. 2025, ApJL, arXiv:2508.18209
- Lisse et al. 2025/26 (SPHEREx), arXiv:2512.07318
- Xing, Oset, Noonan & Bodewits 2025 (Swift), arXiv:2508.04675
- Combi et al. 2025 (SOHO/SWAN), arXiv:2512.22354
- Tan, Yan & Li 2026, ApJL, arXiv:2601.15443
- Belyakov et al. 2026 (JWST/MIRI), arXiv:2601.22034
- Rahatgaonkar et al. 2025, ApJL 995, L34, arXiv:2508.18382
- Hutsemékers et al. 2025, arXiv:2509.26053; follow-up Ni/Fe arXiv:2605.07652
- TRAPPIST ATel #17515, #17538: https://www.astronomerstelegram.org/?read=17515 , ?read=17538
- Frincke & Seligman 2026, MNRAS, arXiv:2606.01377
- Forbes & Butler 2025, arXiv:2512.18341
- Thoss, Loeb & Burkert 2026, arXiv:2603.15735
- Cloete, Loeb & Vereš 2025, arXiv:2509.21408
- Ahuja, Ganesh et al. 2026, RNAAS 10, 19, arXiv:2601.17083
- Neukart 2025, arXiv:2511.07450
- Chandler et al. 2025 (Rubin), arXiv:2507.13409
- Hibberd, Crowl & Loeb 2025, arXiv:2507.12213 (v3)
- Hibberd 2025, "3I/ATLAS in Plane Language", i4is, 2025-11-26, https://i4is.org/3i-atlas-in-plane-language/
- Novella 2025, "Avi Loeb and the Alien Technology Hypothesis", NeuroLogica, 2025-07-22, https://theness.com/neurologicablog/avi-loeb-and-the-alien-technology-hypothesis/
- Manfroid, Hutsemékers & Jehin 2021, Nature 593, 372, doi:10.1038/s41586-021-03435-0
- Guzik & Drahus 2021, Nature 593, 375, doi:10.1038/s41586-021-03485-4
- Levine & Laughlin 2021, ApJ 912, 3, arXiv:2103.05449
- Loeb 2025, "Is the anti-tail of 3I/ATLAS composed of macroscopic non-volatile objects?", https://lweb.cfa.harvard.edu/~loeb/Tail_arXiv.pdf
- Keto & Loeb 2025, MNRAS, doi:10.1093/mnras/staf2054
- Loeb Medium posts (fetch blocked, 403): https://avi-loeb.medium.com/the-non-gravitational-acceleration-of-3i-atlas-is-not-directed-away-from-the-sun-f478b82f7175 ; https://avi-loeb.medium.com/the-15-anomalies-of-3i-atlas-should-we-pay-attention-to-them-if-they-were-not-forecasted-77375f9974d5 ; https://avi-loeb.medium.com/why-is-the-orbital-plane-of-3i-atlas-inclined-by-5-degrees-relative-to-the-ecliptic-plane-3b07e5222bff
- Wright, AstroWright blog: https://sites.psu.edu/astrowright/
- Micheli et al. 2018, Nature 559, 223, doi:10.1038/s41586-018-0254-4 (ESO copy: https://messenger.eso.org/public/archives/releases/sciencepapers/eso1820/eso1820a.pdf)
- Bialy & Loeb 2018, ApJL 868, L1, arXiv:1810.11490
- Trilling et al. 2018, AJ 156, 261, arXiv:1811.08072
- Sekanina 2019, arXiv:1905.00935
- Seligman & Laughlin 2020, ApJL 896, L8, arXiv:2005.12932
- Jackson & Desch 2021, JGR Planets, arXiv:2103.08788
- Bergner & Seligman 2023, Nature 615, 610, arXiv:2303.13698
- Spada 2023, arXiv:2304.06964
- Katz 2019, arXiv:1904.02218
- Hui et al. 2020, AJ (2I), arXiv:2003.14064; Jewitt et al. 2020 (2I HST), arXiv:1912.05422
- Marsden, Sekanina & Yeomans 1973, AJ 78, 211
- Sosa & Fernández 2009, MNRAS 393, 192, arXiv:0811.0745; Sosa & Fernández 2011, MNRAS 416, 767
- Makadia et al. 2025, PSJ 6, 85 (GRSS); https://github.com/rahil-makadia/grss ; https://pypi.org/project/grss/
- Holman et al. 2023, PSJ 4, 69 (ASSIST), arXiv:2303.16246; https://github.com/matthewholman/assist
- Eggl et al. 2020, Icarus 339, 113596; Vereš et al. 2017, Icarus 296, 139; Carpino et al. 2003, Icarus 166, 248

## Added after referee round 1
- Królikowska, Spada & Dones 2026 (arXiv 2610.38485, accepted A&A): NG motion of 3I far from the Sun (beyond 3.49 au
  inbound, 2.67 au outbound); the acceleration is detected robustly but the data cannot tell activity laws apart.
- Forbes & Butler 2025 (arXiv 2512.18341): the mass loss needed for the NG acceleration matches estimates for a
  nucleus about 1 km across.
- Seligman et al. 2021 (arXiv 2107.06834, §IV.1): corrected Spitzer limit for 1I, Q(CO) ~ 9e23 /s, replacing the
  9e21 /s of Trilling et al. 2018 (a factor ~116 error).
- Hibberd, Crowl & Loeb 2025 (arXiv 2507.12213, Table 2): the 0.005% planet figure multiplies longitude tolerances;
  it is not a distance statistic.
- Note on §2.3 above: the "~15x too weak" comparison is a scenario calculation, not an observed acceleration ratio.
