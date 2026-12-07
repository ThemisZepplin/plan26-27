"""Regional True-State / Climatology Constraint (TSC/CC) rollout for GraphCast.

Implements the regional constraint methodology of Nie et al. (2026, GRL,
https://doi.org/10.1029/2026GL123505; reference repo: CW3E/AI-experiments)
without patching installed `graphcast` site-packages.

At each 6-hourly autoregressive step, predicted fields inside a user-specified
domain `[lon_w, lon_e, lat_s, lat_n]` (plus a linear transition buffer of
`buffer` grid points) are relaxed toward reference fields (`constraints`, either
ERA5 reanalysis for TSC or time-evolving climatology for CC):

    X_new = w * X_ref + (1 - w) * X_pred

where `w` ramps linearly from 0 at the outer edge of the buffer zone to
`relaxation` (default 1.0) inside the core domain.
"""

from __future__ import annotations

from typing import Iterator, Optional, Sequence
import jax
import numpy as np
import xarray as xr
from graphcast import rollout as gc_rollout


def build_spatial_weight_mask(
    lat: xr.DataArray,
    lon: xr.DataArray,
    domain: Sequence[float],
    buffer: int = 10,
    relaxation: float = 1.0,
) -> xr.DataArray:
  """Constructs a 2D (lat, lon) linear-ramp weight mask in [0, relaxation].

  Args:
    lat: 1D latitude coordinate (ascending or descending, degrees).
    lon: 1D longitude coordinate in [0, 360) degrees.
    domain: Core constrained box `[lon_w, lon_e, lat_s, lat_n]` in degrees
      (0-360 for longitude, -90..90 for latitude; assumes `lon_w < lon_e`).
    buffer: Buffer zone width in grid points (same convention as Nie et al.
      2026, where weights ramp linearly from 0 to 1 across `buffer` grid steps).
    relaxation: Maximum relaxation weight in [0, 1] inside the core box.

  Returns:
    2D `xr.DataArray` with dims `("lat", "lon")` and float32 weights.
  """
  if not (0.0 <= relaxation <= 1.0):
    raise ValueError(f"relaxation must be in [0, 1], got {relaxation}")
  if buffer < 0:
    raise ValueError(f"buffer must be >= 0, got {buffer}")

  lon_w, lon_e, lat_s, lat_n = [float(x) for x in domain]
  lat_vals = np.asarray(lat.values, dtype=np.float64)
  lon_vals = np.asarray(lon.values, dtype=np.float64)
  dlat = float(np.abs(np.median(np.diff(lat_vals))))
  dlon = float(np.abs(np.median(np.diff(lon_vals))))

  # Signed distance (in grid cells) outside the core box; 0 inside core.
  lat_dist = np.maximum(0.0, np.maximum(lat_s - lat_vals, lat_vals - lat_n)) / dlat
  lon_dist = np.maximum(0.0, np.maximum(lon_w - lon_vals, lon_vals - lon_e)) / dlon

  # Chebyshev (L-infinity) distance reproduces the rectangular concentric
  # buffer rings of Nie et al. (2026) `set_constraint_weights`.
  dist_grid = np.maximum(lat_dist[:, None], lon_dist[None, :])

  if buffer == 0:
    weights = np.where(dist_grid <= 1e-6, 1.0, 0.0)
  else:
    weights = np.clip(1.0 - dist_grid / float(buffer), 0.0, 1.0)

  weights = (weights * relaxation).astype(np.float32)
  return xr.DataArray(
      weights,
      dims=("lat", "lon"),
      coords={"lat": lat, "lon": lon},
      name="constraint_weight",
  )


def _get_next_inputs(
    prev_inputs: xr.Dataset,
    next_frame: xr.Dataset,
) -> xr.Dataset:
  """Advances the 2-step GraphCast input window by appending `next_frame`."""
  non_pred_or_forced = list(set(prev_inputs.keys()) - set(next_frame.keys()))
  if non_pred_or_forced and "time" in prev_inputs[non_pred_or_forced].dims:
    raise ValueError(
        "Found an input with a time index that is not predicted or forced."
    )
  next_inputs_keys = list(set(next_frame.keys()).intersection(set(prev_inputs.keys())))
  next_inputs = next_frame[next_inputs_keys]
  num_inputs = prev_inputs["time"].size
  return (
      xr.concat(
          [prev_inputs, next_inputs],
          dim="time",
          data_vars="different",
          compat="equals",
      )
      .tail(time=num_inputs)
  )


def chunked_constrained_prediction_generator(
    predictor_fn: gc_rollout.PredictorFn,
    rng: jax.Array,
    inputs: xr.Dataset,
    targets_template: xr.Dataset,
    forcings: xr.Dataset,
    constraints: Optional[xr.Dataset] = None,
    constraint_domain: Optional[Sequence[float]] = None,
    buffer: int = 10,
    relaxation: float = 1.0,
    num_steps_for_constraints: Optional[int] = None,
    verbose: bool = False,
) -> Iterator[xr.Dataset]:
  """Runs 1-step-per-chunk GraphCast rollout with optional TSC/CC constraints.

  Args:
    predictor_fn: JIT-compiled GraphCast forward function.
    rng: JAX PRNG key.
    inputs: Initial 2-timestep GraphCast input dataset.
    targets_template: Target template dataset (defining lead times & vars).
    forcings: Known future forcings dataset (e.g., TOA solar radiation).
    constraints: Optional full-grid reference dataset aligned with
      `targets_template` along `time` (ERA5 truth for TSC, climatology for CC).
    constraint_domain: `[lon_w, lon_e, lat_s, lat_n]` core constrained box.
    buffer: Linear buffer zone width in grid points.
    relaxation: Maximum relaxation weight inside core domain (default 1.0).
    num_steps_for_constraints: Number of initial steps to constrain (default:
      all steps).
    verbose: Whether to print step progress.

  Yields:
    Single-step prediction `xr.Dataset` for each lead step.
  """
  num_steps = targets_template.sizes["time"]
  if num_steps_for_constraints is None:
    num_steps_for_constraints = num_steps

  weight_mask = None
  if constraints is not None:
    if constraint_domain is None:
      raise ValueError("constraint_domain must be set when constraints is provided.")
    weight_mask = build_spatial_weight_mask(
        lat=targets_template["lat"],
        lon=targets_template["lon"],
        domain=constraint_domain,
        buffer=buffer,
        relaxation=relaxation,
    )

  current_inputs = inputs
  targets_chunk_time = targets_template.coords["time"].isel(time=slice(0, 1))
  output_datetime = targets_template.coords.get("datetime", None)

  for step_idx in range(num_steps):
    if verbose:
      print(f"[GraphCast rollout] Step {step_idx + 1}/{num_steps}", flush=True)

    step_slice = slice(step_idx, step_idx + 1)
    current_targets_template = targets_template.isel(time=step_slice)
    actual_target_time = current_targets_template.coords["time"]
    current_targets_template = current_targets_template.assign_coords(
        time=targets_chunk_time
    ).compute()

    current_forcings = forcings.isel(time=step_slice).assign_coords(
        time=targets_chunk_time
    ).compute()

    rng, step_rng = jax.random.split(rng)
    predictions = predictor_fn(
        rng=step_rng,
        inputs=current_inputs,
        targets_template=current_targets_template,
        forcings=current_forcings,
    )

    # Apply TSC / CC regional blending before feeding back into autoregressive loop.
    if (
        constraints is not None
        and weight_mask is not None
        and step_idx < num_steps_for_constraints
    ):
      w = weight_mask
      inv_w = 1.0 - w
      blended_vars = {}
      for varname in predictions.data_vars:
        pred_da = predictions[varname]
        if varname in constraints.data_vars:
          ref_da = (
              constraints[varname]
              .isel(time=step_slice)
              .assign_coords(time=pred_da.coords["time"])
              .transpose(*pred_da.dims)
          )
          blended = (ref_da * w + pred_da * inv_w).astype(pred_da.dtype)
          blended = blended.transpose(*pred_da.dims)
          blended_vars[varname] = blended
        else:
          blended_vars[varname] = pred_da
      predictions = xr.Dataset(blended_vars, coords=predictions.coords)

    next_frame = xr.merge([predictions, current_forcings])
    next_inputs = _get_next_inputs(current_inputs, next_frame)
    next_inputs = next_inputs.assign_coords(time=current_inputs.coords["time"])
    current_inputs = next_inputs

    predictions = predictions.assign_coords(time=actual_target_time)
    if output_datetime is not None:
      predictions.coords["datetime"] = output_datetime.isel(time=step_slice)
    yield predictions


def chunked_constrained_prediction(
    predictor_fn: gc_rollout.PredictorFn,
    rng: jax.Array,
    inputs: xr.Dataset,
    targets_template: xr.Dataset,
    forcings: xr.Dataset,
    constraints: Optional[xr.Dataset] = None,
    constraint_domain: Optional[Sequence[float]] = None,
    buffer: int = 10,
    relaxation: float = 1.0,
    num_steps_for_constraints: Optional[int] = None,
    verbose: bool = False,
) -> xr.Dataset:
  """Concatenates all rollout steps into a single forecast `xr.Dataset`."""
  chunks = list(
      chunked_constrained_prediction_generator(
          predictor_fn=predictor_fn,
          rng=rng,
          inputs=inputs,
          targets_template=targets_template,
          forcings=forcings,
          constraints=constraints,
          constraint_domain=constraint_domain,
          buffer=buffer,
          relaxation=relaxation,
          num_steps_for_constraints=num_steps_for_constraints,
          verbose=verbose,
      )
  )
  return xr.concat(chunks, dim="time")
