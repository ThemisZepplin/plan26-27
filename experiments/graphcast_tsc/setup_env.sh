#!/usr/bin/env bash
set -euo pipefail

# Reproducible setup for GraphCast-small (1.0 deg, 13 levels) on CPU or GPU.
# Usage:
#   bash experiments/graphcast_tsc/setup_env.sh [VENV_DIR] [cpu|cuda12]

VENV_DIR="${1:-$HOME/venvs/graphcast}"
BACKEND="${2:-cpu}"

python3 -m venv "${VENV_DIR}"
"${VENV_DIR}/bin/pip" install --upgrade pip

if [[ "${BACKEND}" == "cuda12" ]]; then
  "${VENV_DIR}/bin/pip" install "jax[cuda12]"
else
  "${VENV_DIR}/bin/pip" install "jax[cpu]"
fi

"${VENV_DIR}/bin/pip" install \
  dm-haiku dm-tree chex jraph trimesh scipy pandas numpy \
  "xarray<2026.3" netCDF4 h5netcdf dask rtree typing_extensions

# Important: Google DeepMind renamed main branch to weathernext in v0.3+.
# Pin tag v0.2 to keep the original `graphcast` module used by Nie et al. (2026).
"${VENV_DIR}/bin/pip" install --no-deps \
  "git+https://github.com/google-deepmind/graphcast.git@v0.2"

"${VENV_DIR}/bin/python" -c "import jax, graphcast; print('OK:', jax.__version__, jax.devices())"
