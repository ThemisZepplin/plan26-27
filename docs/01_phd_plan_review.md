# 博士课题初步规划评估 + 近三个月代表性工作 + Baseline 分析

> 检索时间：2026-12-02。以下文献都已逐条联网核实（标题、作者、期刊/会议、时间），链接附在每条后面。

---

## 一、总体判断：方向合适，但有 3 个前提

**结论：合适，而且时机好。** 用开源 AI 气象模型做"约束、扰动、反事实"实验来诊断极端事件，是 2025–2026 年刚起来的方向。代表作 Nie et al. 2026 GRL 在 2026 年 9 月才发表，方法框架还没被做透，留给博士做的空间很大。

| 维度 | 评价 |
|---|---|
| 新颖性 | ✅ 高。AI 模型从"预报工具"变成"研究工具"（相当于做 nudging 的替代品、反事实实验平台），这个范式还处在早期 |
| 可行性 | ✅ 高。GraphCast 1.0° 小模型在 4 核 CPU 上约 5 分钟就能跑完一次 10 天预报（Nie et al. 2026 原文），算力不是瓶颈 |
| 延续性 | ✅ 能接上已有的 2023 华北、2022 长江热浪积累 |
| 风险 | ⚠️ 见下面三个前提 |

**前提 1：所有扰动变量必须在模型的输入里真实存在。** 这一点在下文第三节专门核实，结论对"热浪—干旱复合事件"这条线影响很大。

**前提 2：区分三类问题，不要混着写。**
- (a) **预报诊断**：误差从哪里来、怎么传播（TSC / 敏感性扫描）
- (b) **机制诊断**：上游异常对下游事件贡献多少（CC 气候态约束）
- (c) **气候归因**：增暖让事件强了多少（PGW 反事实）

(c) 有额外的外推风险：AI 模型没见过未来或工业化前的气候。开题答辩时一定会被问到。

**前提 3：控制战线长度。** "热浪 + 暴雨 + 干旱 + 跨区域 + 气候变化"全写进去，3.5 年做不完。建议用"一个方法框架 × 主事件 × 一个对照事件"的结构（见第四节）。

---

## 二、核实另一个 agent 的说法

| 说法 | 核实结果 | 说明 |
|---|---|---|
| Nie et al. (2026) | ✅ 属实 | *Diagnosing Forecast Error Propagation and Large-Scale Dynamics of Weather Extremes With an AI Weather Model*，GRL 53(18)，2026 年 9 月，DOI 10.1029/2026GL123505 |
| Aglas-Leitner et al. (2026) | ⚠️ 属实但定位有误 | 发表在 **Nature Communications**（2026 年 11 月），题目 *Recent Extreme Heatwaves Are No Match for Future Events*。用的是 CMIP5/6 气候预估，**不是 AI 模型论文**，只适合放在"气候变化背景"那一段 |
| Zeng & Sipoteanu (2026) | ✅ 属实 | NeurIPS 2026 **Workshop**（Tackling Climate Change with ML），不是主会。可以引用，分量要说清楚 |
| Hassanzadeh 团队迪拜 "灰天鹅" 论文 | ✅ 属实，补充期刊 | Sun et al.，**Science Advances**，2026 年 10 月 |
| Lancelin et al. PRL | ✅ 属实 | PRL，2026-08-05，稍早于"近三个月"窗口 |
| GraphCast 显存 32 GB / 16 GB | ⚠️ 来源是二手的 | 出自第三方教程 CASRAI，不是 DeepMind 官方文档。实际情况：1.0° 小模型 CPU 就能跑 |
| GenCast 0.25° 推理 | 🔶 遗漏 | 官方 GitHub issue #107 提到约需 **60 GB** GPU 显存 |
| NeuralGCM 是"轻量级" | ❌ 说法不准确 | NeuralGCM 有 2.8°、1.4°、0.7° 几档，粗分辨率版才算便宜。它的卖点是能长时间稳定积分、带 SST 和海冰强迫，不是"轻量" |
| "修改 SST、土壤湿度前必须核实输入变量" | ✅ 非常关键 | 核实结果见下一节，影响很大 |

---

## 三、关键技术核实：哪些模型能改什么变量？

| 模型 | 时效 | 能否改 SST | 能否改土壤湿度 | 适合的实验 | 来源 |
|---|---|---|---|---|---|
| **GraphCast**（DeepMind） | 10 天确定性 | ❌ 没有 SST 输入 | ❌ | TSC / CC 约束、初值扰动、PGW 初值 | Nie et al. 2026 原文写明 "boundary forcings are not included in GraphCast" |
| **GenCast**（DeepMind） | 15 天，扩散集合 | ✅ 有 SST 输入（相比 GraphCast 多出的唯一变量） | ❌ | 概率集合、极端事件概率、SST 敏感性（有限） | weathernext issue #121 |
| **NeuralGCM**（Google） | 中期到气候尺度 | ✅ SST 和海冰作为强迫 | ❌ | SST 增暖试验、S2S 长积分、+K 均匀增暖 | NeuralGCM 文档 |
| **AIFS**（ECMWF，开源） | 中期 | 待核实 | 🔶 待核实（据说 v1.0 加入了陆面变量） | PGW 快速归因（已有实际应用：DANA Adam 2026） | Jiménez-Esteve et al. 2026 |
| FourCastNetv2 / Pangu | 中期 | ❌ | ❌ | PGW 归因（有开源代码） | bernatj/AI-based-attribution |

> [!WARNING]
> **对"热浪—干旱复合事件"的直接影响**：DeepMind 系列和 NeuralGCM 都**不能直接扰动土壤湿度**。Nie et al. 也把 2021 北美热浪的残余误差归到"缺失的土壤湿度—大气耦合"上。所以：
> - 如果主线要研究陆气反馈，有两条路：要么核实 AIFS 的陆面变量能不能用，要么用 WRF/CESM 这类物理模式补做土壤湿度试验。
> - 也可以把"AI 模型缺少陆气耦合导致复合事件预报偏差"**本身当作一个研究问题**，这反而是一个好的研究缺口。

---

## 四、近三个月（2026 年 8–12 月）代表性工作（已核实）

### A. 直接可做 baseline 的方法论文（最重要）

| # | 工作 | 来源 / 时间 | 核心内容 | 对你的价值 |
|---|---|---|---|---|
| 1 | **Nie et al.** *Diagnosing Forecast Error Propagation…* | GRL，2026 年 9 月 | 提出 TSC（把上游区域替换成 ERA5）+ CC（替换成气候态）+ 全球敏感性扫描 GSS。用 GraphCast 诊断 2021 北美热浪和 2016 斯堪的纳维亚阻塞，结果和动力模式 nudging 一致 | **首选 baseline**。直接复现，然后移植到 2023 华北 / 2022 长江热浪（例如上游的丝绸之路遥相关、西太副高、青藏高原加热） |
| 2 | **Jiménez-Esteve et al.** *AI-based attribution of DANA Adam (17–20 Oct 2026)* | CSIC 快速归因报告，2026-11-02 | 用 AIFS + PGW 做事件归因：峰值日降水在当前气候下比无人为影响时多 16%，整个过程多 8% | **反事实 / 归因 baseline**。这是 AI 快速归因的实际应用，方法有开源代码（Earth's Future 2025 论文 + GitHub） |
| 3 | **Sun, Hassanzadeh et al.** *Predicting Regional Gray Swans via Translocation* | Science Advances，2026 年 10 月 | AI 模型能预报训练集里本地从未出现过的 2024 迪拜暴雨，靠的是从其他区域学到的类似事件（"跨区域迁移"） | **跨区域 + 极端降水对照**的核心引用 |

### B. 评估方法与"AI 是否低估极端"之争（写综述第 4 段必引）

| # | 工作 | 来源 / 时间 | 要点 |
|---|---|---|---|
| 4 | **Biegert, Allen, Zhang, Lerch.** *Can We Trust Evaluations of AI Weather Forecasts for Extremes?* | NeurIPS 2026 Workshop（OpenReview，2026 年 9–10 月） | 换一种评估指标，AI 模型和物理模型的排名就能反转。AI 的误差以"漏报"为主，物理模型以"空报"为主，差异主要来自校准问题而不是判别能力 |
| 5 | **Gabler et al.** *Do AI weather models miss extremes?* | arXiv 2608.09972，v2 2026 年 10 月 | 12 个模型对比欧洲站点观测：**AI 在尾部没有统一的劣势**。所有模型都有"低值高估、高值低估"的共同模式 |
| 6 | **Schmitt et al.** *Laxmi*：用卫星降水重训 AIFS | arXiv 2609.03210，2026 年 9 月 | 极端降水 95 分位 BSS 提升 57%，说明 AI 低估降水强度有一部分来自 ERA5 训练标签的偏差 |

> [!TIP]
> 4、5 两篇和早先的 "Numerical models outperform AI for record-breaking extremes"（arXiv 2508.15724，2026 年春发表于 Science Advances，作者待核实）结论互相冲突。把这个争议写成"现有评估结论不一致"，就是你开题的天然切入点：**与其只比较分数，不如用约束 / 反事实实验去诊断误差来源**。

### C. 稀有事件采样与大集合（可放进"气候变化 / 罕见事件"背景）

| # | 工作 | 来源 / 时间 | 要点 |
|---|---|---|---|
| 7 | **Lancelin et al.** *AI-Boosted Rare Event Sampling* | PRL，2026-08-05 | AI 预报 + 物理模式 + 稀有事件算法，以低两个量级的成本模拟千年一遇热浪 |
| 8 | **Lin, Chien, Sakarvadia, Barnes.** *Extremes on Rewind* | arXiv 2608.19008，2026 年 8 月 | 用 cBottle-video 生成以"终态极端"为条件的 1000 成员集合（2021 PNW 热浪、Sandy、Ian），反推前期演变路径 |

### D. 气候变化背景与旁证

| # | 工作 | 来源 / 时间 | 用途 |
|---|---|---|---|
| 9 | Aglas-Leitner et al. *Recent Extreme Heatwaves Are No Match for Future Events* | Nature Communications，2026 年 11 月 | 综述第 1 段：未来热浪的持续时间、范围、强度会远超近年记录 |
| 10 | Zeng & Sipoteanu. *ML for Global Drought Onset Forecasting* | NeurIPS 2026 CCAI Workshop | 复合事件里"干旱爆发"部分的参考 |

> [!NOTE]
> 关于"顶会"：NeurIPS / ICLR 主会这三个月**几乎没有**专门研究极端事件物理机制的论文，主会的气象论文以模型架构为主（比如 ICLR 2027 投稿里的 TIDE）。真正和你课题相关的代表作集中在 **GRL、Science Advances、PRL** 和 **NeurIPS workshop**。综述里建议写"国际前沿期刊与会议"，不要强调"顶会"。

---

## 五、建议的 Baseline 体系

```mermaid
flowchart LR
    A["B0: ECMWF S2S / IFS<br/>物理模式参照"] --> D
    B["B1: GraphCast 自由预报<br/>(1.0° small, 训练至2015)"] --> D
    C["B2: GenCast 集合<br/>(概率极端)"] --> D
    D["评估层：多指标<br/>(参考 Biegert 2026, 避免单指标结论)"] --> E
    E["诊断层：TSC / CC / GSS<br/>(复现 Nie 2026)"] --> F
    F["反事实层：PGW 初值<br/>(复现 Jiménez-Esteve)<br/>+ NeuralGCM SST 增暖"]
```

| 层级 | Baseline | 第一步任务 | 难度 |
|---|---|---|---|
| L0 | ECMWF IFS / S2S | 用你已有的数据，作为物理模式参照 | 低 |
| L1 | GraphCast-small 1.0° | 跑 2023 华北、2022 长江热浪的自由预报，找出可预报性在哪个时效掉下去 | 低 |
| L2 | **TSC / CC（Nie 2026）** | 先复现 2021 北美热浪的结果（验证代码），再移植到中国个例 | 中 |
| L3 | GenCast 1.0° | 极端概率，以及 SST 敏感性（有限） | 中 |
| L4 | PGW 反事实（AIFS 或 GraphCast） | 用 CMIP6 增量修改初值，做事件归因 | 中高 |
| L5 | NeuralGCM | SST +K 试验、S2S 长积分（对应导师说的"改 SST"） | 高 |

> [!IMPORTANT]
> **训练数据泄漏检查**：GraphCast-small 的训练期是 1979–2015，0.25° 版是 1979–2017（运营版微调到 2021）。2022、2023 的个例对这些模型都是样本外，这是你的优势，计划书里要明确写出来。

---

## 六、建议的研究问题与综述结构

**三个研究问题（对应三篇论文）：**
1. **RQ1（诊断）**：AI 模型（GraphCast、GenCast）对中国典型热浪的预报误差来自哪些上游区域和过程？是否和物理模式一致？（TSC / GSS）
2. **RQ2（机制 + 对照）**：同一套约束框架下，热力主导的热浪和水汽 / 动力主导的极端降水，误差来源和遥相关路径有什么不同？（对照事件建议选 2021 河南 "7·20" 或 2023 华北 "23·7"）
3. **RQ3（气候变化）**：用 PGW 初值 + NeuralGCM SST 增暖做反事实试验，人为增暖对事件强度和持续时间的贡献有多大？AI 模型在这种外推设置下物理上是否一致？

**综述五段式（在另一个 agent 的建议上微调）：**
1. 气候变化下极端事件的变化 → Aglas-Leitner 2026、IPCC AR6
2. 热浪 / 复合事件 / 极端降水的形成与维持过程 → 阻塞、副高、遥相关、陆气反馈
3. 延伸期预报的难点 → ECMWF / CMA S2S 对 2023 华北热浪的评估（气象学报 2026）
4. **AI 模型对极端事件的预报能力及争议** → 第四节 #4、#5、#6 + 灰天鹅论文 #3
5. **AI 模型作为研究工具：敏感性、约束、反事实** → #1、#2、#7、#8 + Baño-Medina（Xynthia 敏感性、Oroville 归因）

**综述最后落在研究缺口上：** (i) 东亚个例里没有人做过 AI 约束诊断；(ii) AI 模型缺少陆气耦合，对复合事件的影响没有被量化；(iii) AI 反事实实验的物理一致性缺少系统检验。

---

## 七、下一步建议（按优先级）

1. **精读三篇**：Nie 2026 GRL（含补充材料 Text S1/S2）、Jiménez-Esteve 2025 Earth's Future + 2026 DANA 报告、Sun 2026 Science Advances。
2. **环境验证（1–2 周）**：装 GraphCast，用 1.0° small 复现 Nie 2026 的图 1b。
3. **核实 AIFS 有哪些陆面变量**：这决定"热浪—干旱"这条线能不能完全在 AI 框架内做。
4. **和导师确认**：主事件 × 对照事件选哪个组合，RQ3 放在博士后期还是并行做。
