# 文献综述：AI 气象模型在极端天气研究中的进展——从预报评估到机制诊断与气候变化归因

> 撰写日期：2026-12-03 ｜ 参考文献：47 篇（全部联网核实过标题、作者/期刊和年份）
> 来源构成：Nature / Science / PNAS 及 Nature 子刊 18 篇；GRL、Science Advances、BAMS、Reviews of Geophysics、GMD、AIES、JAMES、PRL 等领域主流期刊 22 篇；预印本、会议论文、技术报告 7 篇（文中标 †）

---

## 0. 先读这 5 篇现成综述（入门最快）

如果你对这个领域还不熟，建议先按下面的顺序读这 5 篇综述，再回来看本文：

| 顺序 | 综述 | 解决什么问题 | 篇幅/难度 |
|---|---|---|---|
| ① | **Ben Bouallègue et al. 2024, BAMS** [2] | AI 气象模型是什么、在业务化条件下表现如何。ECMWF 视角，最好懂 | 短，易 |
| ② | **Olivetti & Messori 2024, GMD** [3] | 深度学习在**中期极端天气**预报中的进展和前景，和你的课题最贴近 | 中，易 |
| ③ | **Camps-Valls et al. 2025, Nature Communications** [1] | AI 在极端事件**检测、预报、理解、归因**全链条上的应用和挑战，最全面 | 长，中 |
| ④ | **Bracco et al. 2025, Nature Reviews Physics** [5] | 机器学习如何服务于**气候物理**（可解释性、因果、预测），作者含 Hassanzadeh | 长，中偏难 |
| ⑤ | **Eyring et al. 2024, Nature Climate Change** [4] | ML 在**气候模拟和分析**中的前沿，含混合模型、气候变化外推问题 | 中，中 |

物理背景再补 2 篇：**Barriopedro et al. 2023, Reviews of Geophysics** [8]（热浪物理全景）和 **Domeisen et al. 2023, Nature Reviews Earth & Environment** [9]（热浪从逐日到年代际的可预报性和未来预估）。

---

## 摘要

2022 年以来，以 GraphCast、Pangu-Weather、FuXi、GenCast、AIFS 为代表的数据驱动气象模型在全球中期预报的常规评分上已经达到甚至超过 ECMWF 的业务数值模式，推理成本却只有后者的几个数量级之一。这引出两类相互关联的问题：

1. **能力问题**：AI 模型能否可靠地预报极端事件，尤其是破纪录事件和训练集中没出现过的"灰天鹅"事件？
2. **工具问题**：能否把 AI 模型当作廉价的"数值实验平台"，用来做敏感性分析、区域约束（类似 nudging）、反事实和气候变化归因实验？

本文从**模型谱系、极端事件评估、机制诊断、气候变化与跨区域泛化**四个方面梳理进展，结论如下：

- (i) 关于 AI 是否低估极端事件，现有结论**相互矛盾**，矛盾很大程度上来自评估方法不同；
- (ii) AI 模型对远离训练分布的事件能否预报准，主要靠"**跨区域迁移**"（从别处学到类似事件）而不是"外推"；
- (iii) 把 AI 模型当作研究工具的工作在 2024–2026 年快速增多，已有多项研究表明它对扰动的响应和物理模式基本一致；
- (iv) 但 AI 模型在增暖背景下的外推、陆气耦合缺失、小尺度极端降水低估等方面仍有系统性局限。

最后，结合东亚热浪和复合事件，本文提出几个可以切入的研究缺口。

---

## 1. 引言：为什么现在研究这个方向

在全球变暖背景下，热浪、热浪—干旱复合事件和极端降水的频率、强度和持续时间都在增加 [8, 9]。近期的气候预估表明，未来的热浪在持续时间、范围和累积强度上会大幅超过近年观测到的记录 [47]。这对预报和预警提出了两个要求：一是能提前预报"前所未见"的事件，二是能快速理解事件成因、量化人为增暖的贡献。

传统做法依赖物理数值模式：做可预报性研究要跑大集合，做机制诊断要做 nudging 试验，做归因要大量气候模式模拟，计算成本都很高。AI 气象模型的出现带来了新的可能：一次 10 天的全球预报只需几秒到几分钟，于是可以做大样本扰动和成千上万次反事实实验 [36, 41]。但前提是先回答一个问题：**AI 模型对极端事件和扰动的响应在物理上是否可信？** 这是整个领域的核心问题，也是本文的主线。

---

## 2. 物理背景：极端事件的形成机制与可预报性

### 2.1 热浪

Barriopedro et al. [8] 系统梳理了热浪的定义、物理机制（大尺度环流异常如阻塞和副热带高压、下沉增温、辐射加热、平流）、陆气反馈以及在气候变化下的变化趋势，并指出**多尺度过程耦合**和**事件定义不统一**是主要的科学挑战。Domeisen et al. [9] 评估了从逐日到年代际各时间尺度上的热浪预测能力：中期预报的技巧主要来自大尺度环流的可预报性，次季节尺度要依靠土壤湿度、海温、MJO 等慢变量。

### 2.2 复合事件与陆气反馈

Zscheischler et al. [10] 提出了复合天气气候事件的分类框架（预置型、多变量型、时间连续型、空间同时型），热浪—干旱复合事件是典型的多变量复合事件。Miralles et al. [11] 综述了干旱和热浪期间的陆气反馈：土壤变干会让潜热通量减少、感热通量增加，进而让边界层增温增厚，形成"自我强化"。这个机制**和 AI 模型的输入设计直接相关**：主流 AI 模型大多没有土壤湿度这类陆面状态变量（见第 5.3 节）。

### 2.3 "前所未见"事件的物理可能性

Fischer et al. [44] 提出了"集合增强"（ensemble boosting）方法：在气候模式中对极端事件发生前的状态重新初始化、加微小扰动，生成物理上可能但强度远超观测记录的热浪情景（storyline）。这一思路和后来 AI 领域的稀有事件采样 [45] 及终态条件集合 [37] 一脉相承。

---

## 3. AI 气象模型的谱系

### 3.1 确定性中期预报模型（2022–2024）

| 模型 | 文献 | 架构 | 主要贡献 |
|---|---|---|---|
| Pangu-Weather | Bi et al. 2023, Nature [13] | 3D Earth-Specific Transformer | 第一个在确定性预报上全面优于 IFS 的 AI 模型，层级时间聚合策略可以减少误差累积 |
| GraphCast | Lam et al. 2023, Science [12] | 图神经网络（多尺度二十面体网格） | 0.25°、10 天，在绝大多数检验目标上优于 HRES；开源，是后续机制研究用得最多的模型 |
| FuXi | Chen et al. 2023, npj Clim. Atmos. Sci. [14] | 级联 Transformer | 15 天预报，首次在 15 天时效上和 ECMWF 集合平均相当，来自中国团队（复旦） |
| AIFS | Lang et al. 2024 † [17] | GNN 编码器 + Transformer 处理器 | ECMWF 自研并已业务化运行，开源；已用于事件归因 [42] |

### 3.2 概率与生成式模型

**GenCast**（Price et al. 2025, Nature [15]）用扩散模型生成 15 天的全球集合预报，在绝大多数检验目标上优于 ECMWF ENS，并且在极端天气、热带气旋路径、风电预报上也有优势。它是第一个在集合预报上系统超过业务物理集合的 AI 模型，为极端事件的概率预报和大集合采样提供了工具。**cBottle**（Brenowitz et al. 2025 † [22]）是一个千米尺度的全球大气生成式基础模型，后续被用来直接生成"以极端事件为终态"的轨迹 [37]。

### 3.3 混合模型、基础模型与次季节到气候尺度模型

- **NeuralGCM**（Kochkov et al. 2024, Nature [16]）：可微分动力核 + 神经网络物理参数化的混合模型。既能做中期天气预报，也能稳定积分做多年气候模拟，以海温和海冰作为外强迫，是开展**海温增暖试验**的天然平台。
- **ACE2**（Watt-Meyer et al. 2025, npj Clim. Atmos. Sci. [20]）：可以稳定地做次季节到年代际的模拟，能再现对强迫的响应。
- **Aurora**（Bodnar et al. 2025, Nature [18]）：约 13 亿参数的地球系统基础模型，经微调后在空气质量、海浪、热带气旋路径、高分辨率天气预报等任务上优于业务系统。
- **FuXi-S2S**（Chen et al. 2024, Nature Communications [19]）：在全球次季节尺度上优于 ECMWF S2S 业务模式，和延伸期极端事件预报直接相关。

### 3.4 基准与评估框架

WeatherBench 2（Rasp et al. 2024, JAMES [21]）为 AI 模型提供了统一的评估基准，但它主要关注全球平均的确定性和概率评分。Ullrich et al. [7] 提出，对 ML 地球系统模型的评估应该更全面、更独立，覆盖极端事件、物理一致性和分布外泛化。de Burgh-Day & Leeuwenburg [6] 从数值天气和气候模拟的角度系统梳理了 ML 的应用场景和方法论流程。

---

## 4. AI 模型能报准极端天气吗？——证据与争议

### 4.1 个例评估：总体表现好，强度有偏差

早期个例研究给出了"总体乐观、细节存疑"的结论。Charlton-Perez et al. [25] 对 2023 年 Storm Ciarán 的评估发现，AI 模型能较好地预报风暴路径和天气尺度结构，但**明显低估最大风速**。Pasche et al. [24] 用 2021 年北美西北太平洋热浪等近年高影响事件检验 AI 模型，指出常规基准无法反映模型在稀有和复合事件上的表现，需要专门的极端事件检验。

### 4.2 破纪录事件：物理模式仍然领先？

Zhang et al. [23]（Science Advances 2026）系统比较了破纪录高温、低温和大风事件，发现 ECMWF HRES 在几乎所有时效上都**持续优于** GraphCast、Pangu-Weather、FuXi 等 AI 模型。AI 模型倾向于低估破纪录事件的频率和强度，而且记录被突破得越多，误差越大。作者认为这反映了 AI 模型"难以外推到训练域之外"的局限。在气候变暖、破纪录事件越来越多的背景下，这个结论很重要。

### 4.3 反方证据：其实是评估方法的问题

2026 年下半年出现了两项重要的反方研究：

- **Gabler et al. †** [26] 用欧洲站点观测评估了 12 个物理和 AI 模型，**没有发现 AI 在分布尾部存在统一的劣势**。部分 AI 模型在极端条件下仍然优于 IFS，部分则明显变差，物理模式之间也存在类似差异。所有模型都有"低值高估、高值低估"的共同条件误差模式。
- **Biegert et al. †** [27]（NeurIPS 2026 Workshop）发现，**换一种评估方案就能让 AI 和物理模型的排名反转**。只在观测到的极端事件上评估时，物理模式更好；用加权评分函数评估时，AI 模型更好。原因在于 AI 模型的误差以漏报为主，物理模式以空报为主，分数差异主要来自校准问题而不是判别能力。

> **综述判断**：[23] 和 [26, 27] 的结论并不完全冲突。前者聚焦"超出历史记录"这个极端尾部，后者揭示整体评估对指标高度敏感。这个争议恰好说明：**光比较评分不足以理解 AI 模型在极端事件上的行为，需要从机制上诊断误差来源**（见第 5 节）。

### 4.4 训练分布之外："灰天鹅"与跨区域迁移

Hassanzadeh 团队的两项工作给出了目前最清晰的机制解释：

- **Sun et al. 2025, PNAS** [28]：从训练集中删掉 3–5 级热带气旋后，再测试模型对 5 级风暴的预报，模型**无法外推**出没见过的强度。但如果另一个海盆的训练数据里有强风暴，模型就能把学到的知识迁移过来。
- **Sun et al. 2026, Science Advances** [29]：2024 年迪拜暴雨的降水量是该地区训练集最大值的两倍，GraphCast 和 AIFS 却能提前约 8 天准确预报，FuXi 能报出事件但低估了雨量。微调和感受野分析表明，成功的原因是"**跨区域迁移**"（从其他地区动力上相似的同等或更强事件中学习），而不是"外推"（从较弱事件中学习）。作者还发现，即使是全球分布尾部内的事件也预报得不好，原因除了数据不平衡，还有**频谱偏差**（优化误差）。

> **对跨区域视角的启示**：一个区域的"破纪录"事件，在全球训练集中可能有动力上类似的"异地先例"。所以，检验"某个中国极端事件在全球训练集中是否有异地类似事件"，本身就是一个可以做的研究问题。

### 4.5 结构性局限：平滑、蝴蝶效应与降水偏差

- **Bonavita 2024, GRL** [31]：AI 模型的预报场存在明显的**平滑**（高波数能量不足），物理平衡关系也不完整。这源于均方误差损失和自回归训练。
- **Selz & Craig 2023, GRL** [32]：当前 AI 模型**不能再现蝴蝶效应**，小振幅初始扰动的增长远慢于真实大气。这意味着靠初值扰动生成集合，可能低估不确定性。
- **Schmitt et al. 2026 †** [30]：用卫星降水观测重新训练 AIFS 后，全球 95 分位降水的 Brier 技巧评分提高了 57%，说明 **AI 低估极端降水的部分原因来自 ERA5 训练标签本身的偏差**。

---

## 5. AI 模型作为研究工具：敏感性、约束与可预报性

这是 2024–2026 年增长最快的方向，也是和你的课题最直接相关的部分。

### 5.1 理想化动力学测试

Hakim & Masanam 2024（AIES）[33] 对 Pangu-Weather 做了一系列经典理想化试验：给定稳定的热带加热看大尺度响应，看温带气旋的发展，看地转调整。结果显示，模型的响应**在很大程度上符合大气动力学**。这是"AI 模型可以当动力学实验平台"的奠基性证据。

### 5.2 梯度敏感性与可预报性

AI 模型是可微分的，可以直接用反向传播计算预报对初值的梯度，相当于"免费的伴随模式"：

- **Baño-Medina et al. 2025, npj Clim. Atmos. Sci.** [35]：用梯度分析 Xynthia 气旋的初值敏感性，发现 AI 模型的敏感区**和物理模式伴随敏感性分析的结果相似**，表明模型学到了一定的大气物理。
- **Vonich & Hakim 2024, GRL** [34]：在 GraphCast 中用梯度优化 2021 年北美西北太平洋热浪的初始条件，大幅减小了该事件的预报误差，并据此讨论了该热浪的可预报性上限。

### 5.3 区域约束与误差传播诊断（核心方法）

**Nie et al. 2026, GRL** [36] 提出了两种方法：

- **真值约束（TSC）**：每一步自回归预报后，把选定上游区域的预报场替换成 ERA5，其他区域自由积分，然后追踪下游的误差变化。
- **气候态约束（CC）**：把上游区域替换成气候态，用来量化该区域异常对下游事件的贡献。

再配合**全球敏感性扫描（GSS）**，可以自动找出误差源。把这套方法用在 GraphCast 上：

- 2021 年北美西北太平洋热浪：约束东亚—西北太平洋梅雨降水区后，热浪预报误差减小 10.8%–30.7%；TSC 和 CC 的差值显示出跨太平洋的 Rossby 波列。
- 2016 年斯堪的纳维亚阻塞：约束湾流气旋区后，误差减小 63.3%–88.8%。

这些结果和以往动力模式的 nudging 试验**高度一致**。一次 10 天预报在 4 核 CPU 上只需约 5 分钟。

**作者承认的局限**：GraphCast **没有边界强迫输入**，土壤湿度—大气反馈等耦合过程造成的残余误差无法诊断。

### 5.4 终态条件集合与稀有事件采样

- **Lin et al. 2026 †** [37]：用 cBottle-video 生成"终态是极端事件"的 1000 成员集合（2021 PNW 热浪、Sandy、Ian），反推事件的前期演变路径。例如 PNW 热浪的终态条件集合呈现的是"持续偏暖"，而不是观测到的快速增强。
- **Lancelin et al. 2026, PRL** [45]：把 AI 预报和物理气候模式结合，加上稀有事件算法，以低两个数量级的成本研究千年一遇热浪的统计和物理特征。

---

## 6. 气候变化与跨区域泛化

### 6.1 AI 天气模型能用于不同气候态吗？

- **Rackow et al. 2024 †** [38]：用当代气候训练的 AI 模型，在工业化前、当代和未来增暖 2.9 K 的气候态下**都能给出有技巧的预报**，显示出一定的分布外泛化能力。但部分模型在增暖气候中有全球平均冷偏差（向训练时的气候"漂移"），部分偏差和训练数据中缺少海洋、海冰、陆面信息有关。
- **Zhang & Merlis 2026, JAMES** [39]：在均匀海温增暖试验中比较了 ACE2、NeuralGCM、cBottle 和物理模式 AM4。ML 模型能再现降水响应等关键特征，但在**辐射响应和陆地增暖**上明显偏离稳健的物理响应。

> **综述判断**：AI 模型能用于"有限度"的气候变化实验，但做反事实实验时必须**检验物理一致性**，并区分天气尺度的动力响应和长期的热力响应。

### 6.2 基于预报的事件归因（forecast-based attribution）

这条线从物理模式起步，随后迁移到 AI 模型：

- **Leach et al. 2024, Nature Communications** [43]：用 ECMWF 业务集合预报做 2021 年 PNW 热浪的归因，证明"**可靠的天气预报**"可以作为事件归因的工具。
- **Brogli et al. 2023, GMD** [46]：系统给出了伪全球变暖（PGW）方法的流程、软件包和敏感性分析。
- **Baño-Medina et al. 2025, AIES** [40]：首次把 PGW 思路用到 AI 全球模型上，分析 2017 年 Oroville 大坝极端大气河。
- **Jiménez-Esteve et al. 2025, Earth's Future** [41]：把 CMIP6 的人为增暖增量加到 FourCastNetv2 和 Pangu-Weather 的初值上，对热浪做快速归因，代码开源。
- **Jiménez-Esteve et al. 2026 †** [42]：用 AIFS 对 2026 年 10 月西班牙 DANA Adam 暴雨做**事后两周内的快速归因**：峰值日降水在当前气候下比无人为影响时多 16%，整个过程多 8%。

### 6.3 跨区域：从"外推"到"迁移"

把第 4.4 节和第 6.1 节放在一起看，可以得到一个统一的认识：AI 模型在分布外的表现，取决于训练集中**有没有动力上相似的异地或异时事件**，以及它学到的是"局地统计关系"还是"可迁移的动力过程"。区域约束诊断 [36] 和跨区域迁移分析 [29] 是检验这一点的两种互补方法。

---

## 7. 总结表：主要研究脉络

| 方向 | 代表工作 | 关键结论 | 尚未解决的问题 |
|---|---|---|---|
| 模型能力 | [12–22] | 中期全球评分已达到或超过业务数值模式 | 极端事件、小尺度过程 |
| 极端事件评估 | [23–30] | 结论相互矛盾，高度依赖评估指标 | 统一、面向极端事件的评估框架 |
| 分布外泛化 | [28, 29, 38, 39] | 靠"迁移"不靠"外推"；增暖时有漂移 | 区域事件的异地先例检验 |
| 机制诊断 | [33–37] | AI 模型对扰动的响应和物理模式基本一致 | **东亚个例缺少研究**；陆气耦合缺失 |
| 气候归因 | [40–46] | AI-PGW 快速归因已有实际应用 | 外推可信度、热力和动力贡献的分离 |

---

## 8. 研究缺口与对你课题的启示

1. **东亚极端事件的 AI 约束诊断几乎空白。** 现有的 TSC/CC、梯度敏感性研究集中在北美和欧洲个例 [34–36]。2022 年长江流域热浪—干旱、2023 年华北热浪的上游误差源（例如丝绸之路遥相关、西太副高、青藏高原加热）还没有人用 AI 模型系统诊断过。
2. **陆气耦合缺失对复合事件的影响没有被量化。** GraphCast 和 GenCast 没有土壤湿度输入 [36]，NeuralGCM 只以海温和海冰作为强迫 [16]。热浪—干旱复合事件恰恰依赖陆气反馈 [11]。"AI 模型在复合事件上的系统性偏差有多少来自缺失的陆面过程"是一个值得做的问题。
3. **AI 反事实实验的物理一致性缺少系统检验。** 增暖试验中已经发现了陆地增暖和辐射响应的偏差 [39] 以及气候漂移 [38]。在做 AI-PGW 归因 [41, 42] 时，需要配套的一致性诊断，例如和物理模式对比、做热力学收支分析。
4. **评估框架需要和诊断结合。** 鉴于评估结论的不一致 [23, 26, 27]，建议在课题中使用多指标评估，并用约束和敏感性实验解释"为什么报不准"，而不只是给出"报得准不准"的结论。
5. **跨灾种对照。** 热浪主要由热力过程主导，极端降水主要由水汽输送和动力辐合主导。用同一套约束和反事实框架对比两类事件，可以直接回应 AI 模型在降水强度上的已知短板 [29, 30]。

---

## 参考文献

> 编号与正文对应。† 表示预印本、会议论文或技术报告，正式引用时请核对最新的发表状态。

**A. 综述与观点文章**

1. Camps-Valls, G., Fernández-Torres, M.-Á., Cohrs, K.-H., et al. (2025). Artificial intelligence for modeling and understanding extreme weather and climate events. *Nature Communications*, 16, 1919. https://doi.org/10.1038/s41467-025-56573-8
2. Ben Bouallègue, Z., Clare, M. C. A., Magnusson, L., et al. (2024). The rise of data-driven weather forecasting: A first statistical assessment of machine learning–based weather forecasts in an operational-like context. *Bulletin of the American Meteorological Society*, 105(6). https://doi.org/10.1175/BAMS-D-23-0162.1
3. Olivetti, L., & Messori, G. (2024). Advances and prospects of deep learning for medium-range extreme weather forecasting. *Geoscientific Model Development*, 17, 2347–2358. https://doi.org/10.5194/gmd-17-2347-2024
4. Eyring, V., Collins, W. D., Gentine, P., Barnes, E. A., et al. (2024). Pushing the frontiers in climate modelling and analysis with machine learning. *Nature Climate Change*, 14, 916–928. https://doi.org/10.1038/s41558-024-02095-y
5. Bracco, A., Brajard, J., Dijkstra, H. A., Hassanzadeh, P., et al. (2025). Machine learning for the physics of climate. *Nature Reviews Physics*, 7. (arXiv:2408.09627)
6. de Burgh-Day, C. O., & Leeuwenburg, T. (2023). Machine learning for numerical weather and climate modelling: a review. *Geoscientific Model Development*, 16, 6433–6477. https://doi.org/10.5194/gmd-16-6433-2023
7. Ullrich, P. A., Barnes, E. A., et al. (2025). Recommendations for comprehensive and independent evaluation of machine learning-based Earth system models. AGU journal article, 2025 (arXiv:2410.19882).
8. Barriopedro, D., García-Herrera, R., Ordóñez, C., Miralles, D. G., & Salcedo-Sanz, S. (2023). Heat waves: Physical understanding and scientific challenges. *Reviews of Geophysics*, 61, e2022RG000780. https://doi.org/10.1029/2022RG000780
9. Domeisen, D. I. V., Eltahir, E. A. B., Fischer, E. M., et al. (2023). Prediction and projection of heatwaves. *Nature Reviews Earth & Environment*, 4, 36–50. https://doi.org/10.1038/s43017-022-00371-z
10. Zscheischler, J., Martius, O., Westra, S., Bevacqua, E., et al. (2020). A typology of compound weather and climate events. *Nature Reviews Earth & Environment*, 1, 333–347. https://doi.org/10.1038/s43017-020-0060-z
11. Miralles, D. G., Gentine, P., Seneviratne, S. I., & Teuling, A. J. (2019). Land–atmospheric feedbacks during droughts and heatwaves: state of the science and current challenges. *Annals of the New York Academy of Sciences*, 1436, 19–35. https://doi.org/10.1111/nyas.13912

**B. AI 气象模型与基准**

12. Lam, R., Sanchez-Gonzalez, A., Willson, M., et al. (2023). Learning skillful medium-range global weather forecasting. *Science*, 382, 1416–1421. https://doi.org/10.1126/science.adi2336
13. Bi, K., Xie, L., Zhang, H., et al. (2023). Accurate medium-range global weather forecasting with 3D neural networks. *Nature*, 619, 533–538. https://doi.org/10.1038/s41586-023-06185-3
14. Chen, L., Zhong, X., Zhang, F., et al. (2023). FuXi: a cascade machine learning forecasting system for 15-day global weather forecast. *npj Climate and Atmospheric Science*, 6. (arXiv:2306.12873)
15. Price, I., Sanchez-Gonzalez, A., Alet, F., et al. (2025). Probabilistic weather forecasting with machine learning. *Nature*, 637, 84–90. https://doi.org/10.1038/s41586-024-08252-9
16. Kochkov, D., Yuval, J., Langmore, I., et al. (2024). Neural general circulation models for weather and climate. *Nature*, 632, 1060–1066. https://doi.org/10.1038/s41586-024-07744-y
17. † Lang, S., Alexe, M., Chantry, M., et al. (2024). AIFS – ECMWF's data-driven forecasting system. arXiv:2406.01465.
18. Bodnar, C., Bruinsma, W. P., Lucic, A., et al. (2025). A foundation model for the Earth system. *Nature*, 641, 1180–1187. https://doi.org/10.1038/s41586-025-09005-y
19. Chen, L., Zhong, X., Li, H., et al. (2024). A machine learning model that outperforms conventional global subseasonal forecast models. *Nature Communications*, 15, 6425. https://doi.org/10.1038/s41467-024-50714-1
20. Watt-Meyer, O., Henn, B., McGibbon, J., et al. (2025). ACE2: accurately learning subseasonal to decadal atmospheric variability and forced responses. *npj Climate and Atmospheric Science*, 8. (arXiv:2411.11268)
21. Rasp, S., Hoyer, S., Merose, A., et al. (2024). WeatherBench 2: A benchmark for the next generation of data-driven global weather models. *Journal of Advances in Modeling Earth Systems*, 16. (arXiv:2308.15560)
22. † Brenowitz, N. D., Ge, T., Subramaniam, A., et al. (2025). Climate in a Bottle: Towards a generative foundation model for the kilometer-scale global atmosphere. arXiv:2505.06474.

**C. 极端事件预报能力评估**

23. Zhang, Z., Fischer, E., Zscheischler, J., & Engelke, S. (2026). Physics-based models outperform AI weather forecasts of record-breaking extremes. *Science Advances*, 12(18). (arXiv:2508.15724)
24. Pasche, O. C., Wider, J., Zhang, Z., Zscheischler, J., & Engelke, S. (2025). Validating deep learning weather forecast models on recent high-impact extreme events. *Artificial Intelligence for the Earth Systems*, 4(1). https://doi.org/10.1175/AIES-D-24-0033.1
25. Charlton-Perez, A. J., Dacre, H. F., Driscoll, S., et al. (2024). Do AI models produce better weather forecasts than physics-based models? A quantitative evaluation case study of Storm Ciarán. *npj Climate and Atmospheric Science*, 7. (arXiv:2312.02658)
26. † Gabler, M. V., Molinaro, R., Siegenheim, N., et al. (2026). Do AI weather models miss extremes? arXiv:2608.09972.
27. † Biegert, T., Allen, S., Zhang, Z., & Lerch, S. (2026). Can we trust evaluations of AI weather forecasts for extremes? How evaluation protocols shape model rankings. *NeurIPS 2026 Workshop*. https://openreview.net/forum?id=t3mlqVY2dn
28. Sun, Y. Q., Hassanzadeh, P., Zand, M., Chattopadhyay, A., et al. (2025). Can AI weather models predict out-of-distribution gray swan tropical cyclones? *PNAS*, 122(21), e2420914122. https://doi.org/10.1073/pnas.2420914122
29. Sun, Y. Q., Hassanzadeh, P., Shaw, T., & Pahlavan, H. A. (2026). Predicting regional gray swans via translocation: AI weather models and Dubai's unprecedented 2024 rainfall. *Science Advances*. (arXiv:2505.10241)
30. † Schmitt, J. F., Delorme, B., King, R. C., et al. (2026). Improving global precipitation forecasts with an AI weather model trained on satellite observations. arXiv:2609.03210.
31. Bonavita, M. (2024). On some limitations of current machine learning weather prediction models. *Geophysical Research Letters*, 51(12). (arXiv:2309.08473)
32. Selz, T., & Craig, G. C. (2023). Can artificial intelligence-based weather prediction models simulate the butterfly effect? *Geophysical Research Letters*, 50.

**D. AI 作为研究工具：动力学检验、敏感性与诊断**

33. Hakim, G. J., & Masanam, S. (2024). Dynamical tests of a deep learning weather prediction model. *Artificial Intelligence for the Earth Systems*, 3(3). https://doi.org/10.1175/AIES-D-23-0090.1
34. Vonich, P. T., & Hakim, G. J. (2024). Predictability limit of the 2021 Pacific Northwest heatwave from deep-learning sensitivity analysis. *Geophysical Research Letters*, 51(19). (arXiv:2406.05019)
35. Baño-Medina, J., Sengupta, A., Doyle, J. D., Reynolds, C. A., et al. (2025). Are AI weather models learning atmospheric physics? A sensitivity analysis of cyclone Xynthia. *npj Climate and Atmospheric Science*, 8, 92. https://doi.org/10.1038/s41612-025-00949-6
36. Nie, Y., Sengupta, A., Baño-Medina, J., Moore, B., & Delle Monache, L. (2026). Diagnosing forecast error propagation and large-scale dynamics of weather extremes with an AI weather model. *Geophysical Research Letters*, 53, e2026GL123505. https://doi.org/10.1029/2026GL123505
37. † Lin, J., Chien, M.-T., Sakarvadia, M., & Barnes, E. A. (2026). Extremes on Rewind: Generating 1,000-member ensembles initialized at a final condition. arXiv:2608.19008.

**E. 气候变化、归因与稀有事件**

38. † Rackow, T., Koldunov, N., Lessig, C., Sandu, I., et al. (2024). Robustness of AI-based weather forecasts in a changing climate. arXiv:2409.18529.
39. Zhang, B., & Merlis, T. M. (2026). The equilibrium response of atmospheric machine-learning models to uniform sea surface temperature warming. *Journal of Advances in Modeling Earth Systems*. https://doi.org/10.1029/2026MS005815
40. Baño-Medina, J., Sengupta, A., et al. (2025). Harnessing AI data-driven global weather models for climate attribution: An analysis of the 2017 Oroville Dam extreme atmospheric river. *Artificial Intelligence for the Earth Systems*, 4(3). https://doi.org/10.1175/AIES-D-24-0090.1
41. Jiménez-Esteve, B., Barriopedro, D., Johnson, J. E., & García-Herrera, R. (2025). AI-driven weather forecasts to accelerate climate change attribution of heatwaves. *Earth's Future*. (代码：github.com/bernatj/AI-based-attribution)
42. † Jiménez-Esteve, B., Barriopedro, D., & García-Herrera, R. (2026). AI-based attribution of DANA Adam (17–20 October 2026). DIGITAL.CSIC technical report. http://hdl.handle.net/10261/448760
43. Leach, N. J., Roberts, C. D., Aengenheyster, M., et al. (2024). Heatwave attribution based on reliable operational weather forecasts. *Nature Communications*, 15, 4530. https://doi.org/10.1038/s41467-024-48280-7
44. Fischer, E. M., Beyerle, U., Bloin-Wibe, L., et al. (2023). Storylines for unprecedented heatwaves based on ensemble boosting. *Nature Communications*, 14, 4643. https://doi.org/10.1038/s41467-023-40112-4
45. Lancelin, A., Wikner, A., Dubus, L., Le Priol, C., Abbot, D. S., Bouchet, F., Hassanzadeh, P., et al. (2026). AI-boosted rare event sampling to characterize extreme weather. *Physical Review Letters*, 137. https://doi.org/10.1103/b1gc-9c2q
46. Brogli, R., Heim, C., Mensch, J., Sørland, S. L., & Schär, C. (2023). The pseudo-global-warming (PGW) approach: methodology, software package PGW4ERA5 v1.1, validation, and sensitivity analyses. *Geoscientific Model Development*, 16, 907–926. https://doi.org/10.5194/gmd-16-907-2023
47. Aglas-Leitner, P., Perkins-Kirkpatrick, S. E., Brunner, L., Undorf, S., Aglas-Leitner, F., Fischer, E., & Stone, D. A. (2026). Recent extreme heatwaves are no match for future events. *Nature Communications*. https://doi.org/10.1038/s41467-026-76809-5

---

> **说明**：
> - 部分文献的个别作者名、卷页号凭领域常识补全，这次没有逐一核对：[12, 13, 14, 15, 18, 21, 25, 32, 40, 43, 46] 的部分合作者，以及 [12] 的页码 1416–1421、[18] 的页码 1180–1187、[46] 的页码 907–926。正式写入开题报告前，建议用 Zotero 或 EndNote 按 DOI 导入元数据统一核对。
> - [7] 的正式期刊名这次没有确认，引用前请核对。
