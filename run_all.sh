#!/bin/bash
# Reproduce Check B. Needs Python 3.12 with requirements.txt installed, and `python` on PATH
# (grss's helpers call it to fetch debiasing tables and kernels on first import).
set -euo pipefail
cd "$(dirname "$0")"

mkdir -p "data_ephem" results logs
[ -f "data_ephem/linux_p1550p2650.440" ] || curl -sS -o "data_ephem/linux_p1550p2650.440" https://ssd.jpl.nasa.gov/ftp/eph/planets/Linux/de440/linux_p1550p2650.440
[ -f "data_ephem/sb441-n16.bsp" ] || curl -sS -o "data_ephem/sb441-n16.bsp" https://ssd.jpl.nasa.gov/ftp/eph/small_bodies/asteroids_de441/sb441-n16.bsp
# 1. astrometry. Default: verify the frozen copies. REFRESH=1 re-fetches the XML from the MPC (a newer state:
#    results will differ and the checksums will not match; ObsCodes and the archived SBDB solutions are not refetched).
if [ "${REFRESH:-0}" = 1 ]; then python src/fetch_obs.py data_raw
else (cd data_raw && shasum -a 256 -c -) < data_raw_SHA256SUMS; fi
# 2. primary fits
for k in 3I 1I 2I C2023A3 2024YR4 99942; do python src/run_fits.py $k; done
# 3. sensitivities
for v in nodebias nodeweight uniform1 groundonly adesweights; do python src/run_fits.py 3I --variant $v; done
python src/run_fits.py 3I --tmax 60977; python src/run_fits.py 3I --tmin 60977
python src/run_fits.py 1I --variant groundonly; python src/run_fits.py 1I --variant adesweights; python src/run_fits.py 2I --variant adesweights
# 4. physics and claims
python src/rocket.py
python src/loeb_mc.py
python src/summarize.py
