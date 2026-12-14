# 3I/ATLAS and ʻOumuamua: does the non-gravitational push look like outgassing or technology? A pre-registered orbit check

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25140777.svg)](https://doi.org/10.5281/zenodo.25140777)

## Correction (v1.1, 14 December 2026)

A prior-art re-review found that this release did not credit earlier work for one of its numbers, and that its
`PRIOR_ART.md` had two citation errors:
- **Ecliptic alignment.** Doubling Loeb's 0.2% by counting either sense of the orbit (about 0.4% at 5°, 0.35% at
  3I's 4.76°) is not our finding. Adam Hibberd, first author of the 0.2% paper (arXiv:2507.12213), had already
  written that the figure should be multiplied by 2 ("3I/ATLAS in Plane Language", i4is, 26 November 2025,
  https://i4is.org/3i-atlas-in-plane-language/). Earlier, S. Novella remarked that Loeb's figure includes the
  retrograde direction and gave a different, band-based 2.7% (NeuroLogica, 22 July 2025). What is new
  here is only the 0.39% version with modelled stellar motions, and the conditional planet-approach Monte Carlo.
- **Nickel without iron.** `PRIOR_ART.md` credited Manfroid et al. 2021 (Nature 593, 372) with Ni I without Fe I in
  Solar System comets. That paper found Fe I and Ni I together. Nickel without detected iron was the interstellar
  comet 2I/Borisov, in Guzik & Drahus 2021 (Nature 593, 375).
- **"Levine & Jackson 2021"** does not exist. The intended paper is Levine & Laughlin 2021 (ApJ 912, 3,
  arXiv:2103.05449), a study of whether solid-hydrogen bodies can form in molecular cloud cores.

No fit, number or verdict changed. This version: 10.5281/zenodo.25210748 (v1.1.0); v1.0.0 was 10.5281/zenodo.25140778. The DOI badge now points to
the all-versions DOI (10.5281/zenodo.25140777).

The question: from public MPC astrometry, fitted with our own code, do the interstellar objects 3I/ATLAS and
1I/ʻOumuamua need a non-gravitational (NG) force? Is 3I's push the size that its measured outgassing would give?
And what do the numbers say about the claims that 3I may be an artificial object?

We fitted six objects with the same pipeline: 3I and 1I, two comets with known outgassing (2I/Borisov and
C/2023 A3 Tsuchinshan–ATLAS) as positive controls, and two inactive asteroids (2024 YR4, and Apophis over one year)
as negative controls. Decision rules were committed before the astrometry for the fits was downloaded
(`FREEZE.md`). They were not blind to the data: the prior-art step had already looked up 3I's record counts and the
published orbits, and one amendment came after a test fit of 1I (`REPORT.md`, top).

## What we found

**Method gate: not validated.** Three controls passed. The bright comet C/2023 A3 failed our frozen detection rule:
NG is overwhelmingly needed, but no model in our set removes its biased residuals (`REPORT.md` §3).

- **3I/ATLAS: strong evidence for NG acceleration.** Gravity alone leaves 1.29″ residuals; with NG terms, 0.77″
  (8,195 observations). Whether our frozen rule calls it "detected" depends on how biased 10-day bins are counted
  (45 → 8 passes, 28 → 8 fails); the rule didn't say, so we report both.
  A1 = 4.37, A3 = −0.68 (× 10⁻⁸ au/d²), within 30% of JPL and Spada et al. 2026. Formal errors are ±0.06 and ±0.01,
  but A1 moves between 3.1 and 4.4 with the weighting choice. A2 changes sign between the pre- and post-perihelion
  arcs, so we don't quote it as a measurement.
- **The size fits outgassing.** At perihelion the push is 6.0 × 10⁻⁷ m/s², inside the range the measured water production
  predicts (4 × 10⁻⁹ to 3 × 10⁻⁶ m/s²). That range is wide, so this is a weak test of size only, not of timing or
  direction. 2I/Borisov, an ordinary interstellar comet, has a comparable A1.
- **ʻOumuamua needs NG acceleration too, with the HST positions**: A1 = 2.15 ± 0.14 × 10⁻⁷ au/d², 12% below Micheli
  et al. 2018. Ground-based data alone don't pass the rule, and adding HST was a change made after a test fit.
- **The "artificial object" claims, with numbers:**
  - "No outgassing" and "too large": contradicted by JWST/SOHO gas rates and the HST nucleus radius (1.3 km).
  - "Mass loss ≥13%": we couldn't read the original, so we can't test it properly. A few percent of the nucleus
    mass is enough to give the measured push (2% at central values).
  - "Ecliptic alignment, p ≈ 0.2%": reproduced for the retrograde sense only. Counting either sense, it is 0.35%,
    about 1 in 290, as Hibberd had already said (Nov 2025); 0.39% with modelled stellar
    motions.
  - "Venus, Mars and Jupiter approaches, p ≈ 0.005%": that number multiplies longitude tolerances; we tested
    closest-approach distances instead, a different statistic. Given an orbit that close to the ecliptic, all three
    approaches happen in 0.055% of our trials (0.034–0.083%), 7–15 times likelier per planet than for a random orbit.

Did we find something new about these objects? No. JPL, the MPC and published papers had fitted 3I's NG terms and
tied them to outgassing before us. What we add is an independent fit with controls run through the same pipeline,
and a claim-by-claim check with numbers.

## What this is and isn't

- **It is not peer-reviewed.** An AI referee checked it in a clean room (reports in `referee/`). No human expert has.
- **It says nothing for or against life elsewhere.** It tests whether these two objects need anything beyond
  known physics to explain their motion. For 3I, ordinary outgassing gives a push of the right size. For ʻOumuamua
  the cause stays open: the numbers exclude the steady CO₂ and CO outgassing models we tested, and the sail numbers
  are only what a sail would need.
- Our pipeline failed one positive control, a bright comet observed for years, and the F-test p-values are nominal,
  not calibrated. Both are in `REPORT.md` §3 and §6.
- Prior work is in `PRIOR_ART.md`.

## Reproduce

`run_all.sh` (Python 3.12, `requirements.txt`). Inputs are in `data_raw/`, their SHA-256 sums in `data_raw_SHA256SUMS`.

## Credits

Astrometry: IAU Minor Planet Center. Orbits and ephemerides: JPL Solar System Dynamics (SBDB, Horizons, DE440).
Integrator: ASSIST and REBOUND (Holman et al. 2023; Rein et al.). Observation treatment: grss (R. Makadia), used as a
library. AI agents (Claude) did the analysis; I directed it.

Ricardo Pinho (ORCID 0009-0006-2744-2599). Code, text and results: CC-BY-4.0 (see `LICENSE`). MPC and JPL data keep their own terms.
