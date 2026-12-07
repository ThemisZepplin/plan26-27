# GraphCast-small (1.0°) 区域约束实验（复现 Nie et al. 2026）

本目录提供不改动已安装包源码的 **GraphCast-small (1.0°, 13 层)** 推理与区域约束（TSC / CC）实现，参考 Nie et al. (2026, *GRL*, `10.1029/2026GL123505`) 与官方仓库 [`CW3E/AI-experiments`](https://github.com/CW3E/AI-experiments)。

## 文件说明

- `setup_env.sh`：创建虚拟环境并安装 `jax`、`dm-haiku` 与 **`google-deepmind/graphcast@v0.2`**（注意：`main` 分支已更名为 `weathernext`，复现 GraphCast 需固定 `v0.2` 标签）。
- `download_assets.sh`：从 Google Cloud 公共存储桶 `dm_graphcast` 下载 `GraphCast_small` 权重（~137 MB）、归一化统计文件与 1.0° 13 层官方示例数据（~125 MB）。
- `constrained_rollout.py`：实现带平滑过渡缓冲带（buffer zone）的真值约束（TSC）与气候态约束（CC）自回归积分，核心公式：
  $$X_{\text{new}} = w \cdot X_{\text{ref}} + (1 - w) \cdot X_{\text{pred}}$$
- `run_tsc_experiment.py`：命令行运行自由预报（Free）与区域约束预报（TSC/CC），并自动输出目标区域 $T_{2\text{m}}$、$T_{850}$、$Z_{500}$ 的面积加权 RMSE 与条件可预报性增益（%）。

## 快速开始

```bash
# 1. 安装环境（无 GPU 时用 cpu，有 CUDA 12 GPU 时改为 cuda12）
bash experiments/graphcast_tsc/setup_env.sh "$HOME/venvs/graphcast" cpu

# 2. 下载权重、统计量与官方 4 步示例数据（默认保存在 .gitignore 忽略的 assets/ 下）
bash experiments/graphcast_tsc/download_assets.sh

# 3. 端到端烟雾测试（运行自由预报 + 欧亚上游约束，评估华北目标区）
"$HOME/venvs/graphcast/bin/python" experiments/graphcast_tsc/run_tsc_experiment.py \
  --dataset experiments/graphcast_tsc/assets/dataset/source-era5_date-2022-01-01_res-1.0_levels-13_steps-04.nc \
  --steps 2 \
  --constraint-domain 60 105 30 55 \
  --target-domain 110 122 34 44 \
  --buffer 5 \
  --output-dir experiments/graphcast_tsc/outputs/smoke_test
```

## 接入 2023 年华北热浪 ERA5 数据

1. 参考 [`CW3E/AI-experiments/data_preparation`](https://github.com/CW3E/AI-experiments/tree/main/data_preparation) 的 `graphcast_small_down.py` 与 `era5_to_input.py`，通过 ECMWF CDS API 下载 2023 年 6 月 1.0°、6 小时、13 气压层（50–1000 hPa）ERA5 变量并转换为 GraphCast 输入格式：
   - 地面变量：`u10, v10, t2m, msl, tp`（6 小时累积降水）、`tisr`（大气顶入射太阳辐射）
   - 静态变量：`lsm, z`（地表位势）
   - 高空 13 层变量：`z, t, u, v, w, q`
2. 气候态约束（CC）需额外准备 1979–2023 同期 6 小时气候态 NetCDF 文件，通过 `--clim-dataset` 参数传入。
3. 典型东亚上游候选约束区参考（`[lon_w, lon_e, lat_s, lat_n]`）：
   - 丝绸之路中纬度上游区：`60 105 30 55`
   - 西太副高关键区：`115 155 15 35`
   - 青藏高原热力强迫区：`75 105 25 40`
   - 华北目标评估区：`110 122 34 44`
