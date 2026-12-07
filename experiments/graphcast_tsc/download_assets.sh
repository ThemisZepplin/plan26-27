#!/usr/bin/env bash
set -euo pipefail

# Download GraphCast-small (1.0 deg, 13 levels) weights, normalization stats,
# and an official 4-step ERA5 sample file for smoke testing.
ROOT_DIR="$(cd "$(dirname "$0")" && pwd)"
ASSETS="${ROOT_DIR}/assets"

mkdir -p "${ASSETS}/params" "${ASSETS}/stats" "${ASSETS}/dataset"

echo "Downloading GraphCast_small checkpoint (~137 MB)..."
curl -fL "https://storage.googleapis.com/dm_graphcast/params/GraphCast_small%20-%20ERA5%201979-2015%20-%20resolution%201.0%20-%20pressure%20levels%2013%20-%20mesh%202to5%20-%20precipitation%20input%20and%20output.npz" \
  -o "${ASSETS}/params/GraphCast_small - ERA5 1979-2015 - resolution 1.0 - pressure levels 13 - mesh 2to5 - precipitation input and output.npz"

echo "Downloading normalization statistics..."
for f in diffs_stddev_by_level.nc mean_by_level.nc stddev_by_level.nc; do
  curl -fL "https://storage.googleapis.com/dm_graphcast/stats/${f}" -o "${ASSETS}/stats/${f}"
done

echo "Downloading official 1.0 deg 13-level 4-step ERA5 sample (~125 MB)..."
curl -fL "https://storage.googleapis.com/dm_graphcast/dataset/source-era5_date-2022-01-01_res-1.0_levels-13_steps-04.nc" \
  -o "${ASSETS}/dataset/source-era5_date-2022-01-01_res-1.0_levels-13_steps-04.nc"

echo "Done. Assets stored under ${ASSETS}"
