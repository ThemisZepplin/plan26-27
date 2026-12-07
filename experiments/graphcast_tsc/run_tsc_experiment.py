"""Run GraphCast-small Free vs. Regional TSC/CC experiment and evaluate gain.

Example (using the bundled 4-step official 1.0 deg ERA5 sample dataset):
    /home/antigravity/venvs/graphcast/bin/python \
        experiments/graphcast_tsc/run_tsc_experiment.py \
        --dataset experiments/graphcast_tsc/assets/dataset/source-era5_date-2022-01-01_res-1.0_levels-13_steps-04.nc \
        --steps 4 \
        --constraint-domain 60 105 30 55 \
        --target-domain 110 122 34 44 \
        --buffer 5 \
        --output-dir experiments/graphcast_tsc/outputs/smoke_test
"""

from __future__ import annotations

import argparse
import dataclasses
import functools
from pathlib import Path
import time

from graphcast import autoregressive
from graphcast import casting
from graphcast import checkpoint
from graphcast import data_utils
from graphcast import graphcast
from graphcast import normalization
import haiku as hk
import jax
import numpy as np
import xarray as xr

from constrained_rollout import chunked_constrained_prediction


DEFAULT_PARAMS = (
    "experiments/graphcast_tsc/assets/params/"
    "GraphCast_small - ERA5 1979-2015 - resolution 1.0 - pressure levels 13 "
    "- mesh 2to5 - precipitation input and output.npz"
)
DEFAULT_STATS_DIR = "experiments/graphcast_tsc/assets/stats"


def build_forward_jitted(
    model_config: graphcast.ModelConfig,
    task_config: graphcast.TaskConfig,
    params: dict,
    stats_dir: Path,
):
  """Constructs and JIT-compiles the normalized autoregressive GraphCast model."""
  diffs_stddev = xr.load_dataset(stats_dir / "diffs_stddev_by_level.nc").compute()
  mean_by_level = xr.load_dataset(stats_dir / "mean_by_level.nc").compute()
  stddev_by_level = xr.load_dataset(stats_dir / "stddev_by_level.nc").compute()

  def construct_wrapped_graphcast(mc, tc):
    predictor = graphcast.GraphCast(mc, tc)
    predictor = casting.Bfloat16Cast(predictor)
    predictor = normalization.InputsAndResiduals(
        predictor,
        diffs_stddev_by_level=diffs_stddev,
        mean_by_level=mean_by_level,
        stddev_by_level=stddev_by_level,
    )
    predictor = autoregressive.Predictor(predictor, gradient_checkpointing=True)
    return predictor

  @hk.transform_with_state
  def run_forward(mc, tc, inputs, targets_template, forcings):
    predictor = construct_wrapped_graphcast(mc, tc)
    return predictor(inputs, targets_template=targets_template, forcings=forcings)

  def with_configs(fn):
    return functools.partial(fn, mc=model_config, tc=task_config)

  def with_params(fn):
    return functools.partial(fn, params=params, state={})

  def drop_state(fn):
    return lambda **kw: fn(**kw)[0]

  return drop_state(with_params(jax.jit(with_configs(run_forward.apply))))


def area_weighted_rmse(
    pred: xr.DataArray,
    truth: xr.DataArray,
    domain: list[float],
) -> np.ndarray:
  """Computes latitude-cosine-weighted RMSE over `[lon_w, lon_e, lat_s, lat_n]`."""
  lon_w, lon_e, lat_s, lat_n = domain
  lat_slice = (
      slice(lat_s, lat_n) if pred.lat.values[0] < pred.lat.values[-1]
      else slice(lat_n, lat_s)
  )
  diff = (
      pred.sel(lon=slice(lon_w, lon_e), lat=lat_slice)
      - truth.sel(lon=slice(lon_w, lon_e), lat=lat_slice)
  )
  weights = np.cos(np.deg2rad(diff.lat))
  mse = (diff ** 2).weighted(weights).mean(dim=("lat", "lon"))
  return np.sqrt(mse).squeeze().values


def parse_args() -> argparse.Namespace:
  parser = argparse.ArgumentParser(
      description="Run GraphCast-small Free vs. Regional TSC/CC rollout."
  )
  parser.add_argument("--dataset", required=True, help="ERA5 GraphCast-format NetCDF file.")
  parser.add_argument("--params", default=DEFAULT_PARAMS, help="Path to GraphCast_small .npz checkpoint.")
  parser.add_argument("--stats-dir", default=DEFAULT_STATS_DIR, help="Directory with normalization stats .nc files.")
  parser.add_argument("--steps", type=int, default=4, help="Number of 6-hour forecast steps to run.")
  parser.add_argument(
      "--constraint-domain",
      nargs=4,
      type=float,
      default=[60.0, 105.0, 30.0, 55.0],
      metavar=("LON_W", "LON_E", "LAT_S", "LAT_N"),
      help="Core upstream constrained box (default: Silk Road / Eurasia [60, 105, 30, 55]).",
  )
  parser.add_argument(
      "--target-domain",
      nargs=4,
      type=float,
      default=[110.0, 122.0, 34.0, 44.0],
      metavar=("LON_W", "LON_E", "LAT_S", "LAT_N"),
      help="Downstream target evaluation box (default: North China [110, 122, 34, 44]).",
  )
  parser.add_argument("--buffer", type=int, default=10, help="Buffer width in grid points (default: 10).")
  parser.add_argument("--relaxation", type=float, default=1.0, help="Relaxation strength in [0, 1].")
  parser.add_argument(
      "--clim-dataset",
      default=None,
      help="Optional climatology NetCDF aligned with dataset to run CC instead of TSC.",
  )
  parser.add_argument("--output-dir", default="experiments/graphcast_tsc/outputs/run", help="Output directory.")
  return parser.parse_args()


def main() -> None:
  args = parse_args()
  out_dir = Path(args.output_dir)
  out_dir.mkdir(parents=True, exist_ok=True)

  print(f"JAX devices: {jax.devices()}")
  print(f"Loading checkpoint: {args.params}")
  with open(args.params, "rb") as f:
    ckpt = checkpoint.load(f, graphcast.CheckPoint)
  model_config = ckpt.model_config
  task_config = ckpt.task_config

  run_forward_jitted = build_forward_jitted(
      model_config=model_config,
      task_config=task_config,
      params=ckpt.params,
      stats_dir=Path(args.stats_dir),
  )

  print(f"Loading dataset: {args.dataset}")
  batch = xr.load_dataset(args.dataset, decode_timedelta=True).compute()
  max_steps = batch.sizes["time"] - 2
  eval_steps = min(args.steps, max_steps)
  if eval_steps < 1:
    raise ValueError(f"Dataset time size ({batch.sizes['time']}) must be >= 3.")

  eval_inputs, eval_targets, eval_forcings = data_utils.extract_inputs_targets_forcings(
      batch,
      target_lead_times=slice("6h", f"{eval_steps * 6}h"),
      **dataclasses.asdict(task_config),
  )

  if args.clim_dataset is not None:
    mode = "cc"
    clim_batch = xr.load_dataset(args.clim_dataset, decode_timedelta=True).compute()
    _, constraint_ref, _ = data_utils.extract_inputs_targets_forcings(
        clim_batch,
        target_lead_times=slice("6h", f"{eval_steps * 6}h"),
        **dataclasses.asdict(task_config),
    )
  else:
    mode = "tsc"
    constraint_ref = eval_targets

  print(f"\n--- Running FREE forecast ({eval_steps} steps = {eval_steps * 6} h) ---")
  t0 = time.perf_counter()
  pred_free = chunked_constrained_prediction(
      predictor_fn=run_forward_jitted,
      rng=jax.random.PRNGKey(0),
      inputs=eval_inputs,
      targets_template=eval_targets * np.nan,
      forcings=eval_forcings,
      constraints=None,
      verbose=True,
  )
  t_free = time.perf_counter() - t0
  print(f"FREE rollout finished in {t_free:.1f} s (includes JIT compilation).")

  print(
      f"\n--- Running {mode.upper()} constrained forecast "
      f"(domain={args.constraint_domain}, buffer={args.buffer}, relax={args.relaxation}) ---"
  )
  t1 = time.perf_counter()
  pred_const = chunked_constrained_prediction(
      predictor_fn=run_forward_jitted,
      rng=jax.random.PRNGKey(0),
      inputs=eval_inputs,
      targets_template=eval_targets * np.nan,
      forcings=eval_forcings,
      constraints=constraint_ref,
      constraint_domain=args.constraint_domain,
      buffer=args.buffer,
      relaxation=args.relaxation,
      verbose=True,
  )
  t_const = time.perf_counter() - t1
  print(f"{mode.upper()} rollout finished in {t_const:.1f} s.")

  pred_free.to_netcdf(out_dir / "predictions_free.nc")
  pred_const.attrs["constraint_mode"] = mode
  pred_const.attrs["constraint_domain"] = args.constraint_domain
  pred_const.attrs["buffer"] = args.buffer
  pred_const.attrs["relaxation"] = args.relaxation
  pred_const.to_netcdf(out_dir / f"predictions_{mode}.nc")

  # Evaluate target-domain RMSE and conditional predictability gain.
  print(f"\n=== Target-Domain Evaluation ({args.target_domain}) ===")
  eval_vars = [
      ("2m_temperature", None, "T2m (K)"),
      ("temperature", 850, "T850 (K)"),
      ("geopotential", 500, "Z500 (m^2/s^2)"),
  ]
  for var, level, label in eval_vars:
    p_free = pred_free[var].sel(level=level) if level is not None else pred_free[var]
    p_con = pred_const[var].sel(level=level) if level is not None else pred_const[var]
    truth = eval_targets[var].sel(level=level) if level is not None else eval_targets[var]
    rmse_free = np.atleast_1d(area_weighted_rmse(p_free, truth, args.target_domain))
    rmse_con = np.atleast_1d(area_weighted_rmse(p_con, truth, args.target_domain))
    rel_gain = (rmse_free - rmse_con) / np.maximum(rmse_free, 1e-8) * 100.0
    print(f"\n[{label}]")
    for i in range(eval_steps):
      print(
          f"  +{(i + 1) * 6:3d}h | Free RMSE: {rmse_free[i]:8.3f} | "
          f"{mode.upper()} RMSE: {rmse_con[i]:8.3f} | Gain: {rel_gain[i]:+6.2f}%"
      )


if __name__ == "__main__":
  main()
