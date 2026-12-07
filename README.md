# plan26-27 — 博士课题规划、文献综述与 AI 诊断实验仓库

围绕**“东亚极端热浪的次季节集合可预报性来源、增益上限与物理机制：基于业务 S2S 模式与 AI 气象模型的诊断研究”**整理的开题文档、文献综述、精读模板与 GraphCast-small 区域约束实验代码。

## 目录结构

```text
plan26-27/
├── docs/
│   ├── 01_phd_plan_review.md            # 课题初步可行性评估、模型变量核实与近期代表性工作
│   ├── 02_review_ai_weather_extremes.md # AI 气象模型与极端天气专题综述（47 篇参考文献）
│   ├── 03_phd_proposal_roadmap.md       # 3.5 年技术路线、实验矩阵与创新点精简草案
│   └── 04_opening_proposal_draft.md     # 博士学位论文开题报告完整初稿（含 44 篇核心参考文献）
├── notes/
│   └── reading_note_template.md         # 3 周文献精读计划与单篇一页笔记模板
└── experiments/
    └── graphcast_tsc/                   # GraphCast-small (1.0°) 推理与 Nie et al. (2026) TSC/CC 复现代码
        ├── README.md                    # 环境配置与运行指南
        ├── setup_env.sh                 # 虚拟环境与 graphcast@v0.2 安装脚本
        ├── download_assets.sh           # 模型权重与示例数据下载脚本（下载到 .gitignore 忽略目录）
        ├── constrained_rollout.py       # TSC / CC 带缓冲带区域约束核心模块
        └── run_tsc_experiment.py        # 自由预报 vs. 约束预报运行与条件增益评估 CLI
```

## 当前进展

- [x] 完成研究方向评估、模型输入变量核查与近三年专题文献综述
- [x] 形成 3.5 年开题技术路线与正式开题报告初稿
- [x] 搭建 GraphCast-small (1.0°, 13 层) 推理与区域约束（TSC/CC）代码框架
- [ ] 与导师确认 4 项开题关键口径（时间尺度表述、实验室 GPU 显存、WP3 拓展方向、物理一致性检验方式）
- [ ] 准备 2023 年 6 月华北热浪 ERA5 输入，运行 10–15 天自由预报与上游约束试验
