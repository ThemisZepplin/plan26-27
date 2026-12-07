# 博士学位论文开题报告（初稿）

**拟定题目**：东亚极端热浪的次季节集合可预报性来源、增益上限与物理机制：基于业务 S2S 模式与 AI 气象模型的诊断研究

**学科方向**：大气科学 / 气象学（次季节—季节预测、极端天气气候事件与人工智能气象应用）

**研究周期**：3.5 年（42 个月）

---

## 摘要

在全球持续变暖背景下，东亚地区极端热浪及热浪—干旱复合事件频发、强度屡破纪录（如 2022 年长江流域极端高温干旱与 2023 年华北破纪录持续热浪），对能源安全、农业生产与人体健康造成严重威胁。次季节尺度（2–6 周）的提前预警是防灾减灾的关键窗口，但该时段既面临大气初始场混沌误差快速增长的制约，又受海洋、陆面等慢变边界强迫调制，业务数值集合预报（如 WMO S2S 数据库中的 ECMWF、CMA 等模式）在东亚极端热浪上的有效预报技巧仍然有限。另一方面，传统业务动力模式难以由研究者自主开展大批量区域松弛（nudging）或边界替换试验，制约了预报误差来源与可预报性增益潜力的系统因果诊断。

近年来，以 GraphCast、GenCast、NeuralGCM 与 AIFS 为代表的开源人工智能（AI）气象模型在中期至次季节预报中取得突破，其推理成本较传统动力模式降低数个量级，正从单纯的“预报工具”演变为可控的“大气动力学与误差诊断实验平台”。然而，现有 AI 约束诊断与敏感性研究几乎集中于北美和欧洲的短期—中期确定性个例，面向东亚极端热浪的次季节多源可预报性诊断仍近乎空白；同时，当前主流 AI 模型普遍缺乏陆气耦合过程且存在外推物理一致性风险，其作为气候与可预报性诊断工具的能力边界尚未得到系统检验。

基于前期《2023 年华北热浪次季节预报误差归因》研究基础，本课题拟构建**“业务 S2S 集合统计诊断 + AI 气象模型分时效控制实验 + 动力学路径与热力学收支诊断”**的闭环研究框架，聚焦中期—次季节无缝衔接尺度（第 1–4 周）：（1）基于 1979–2025 年 ERA5 再分析资料构建东亚典型热浪事件集，利用多指标体系公平评估业务 S2S 模式与开源 AI 模型的预报技巧，并借助 S2S 集合敏感性分析（ESA）锁定上游候选误差源；（2）分时效开展 AI 控制实验——第 1–2 周基于 GraphCast（辅以 GenCast 概率集合）实施真值约束（TSC）、气候态约束（CC）与全球敏感性扫描（GSS），第 2–4 周基于带海温强迫的 NeuralGCM（或经预测试验证的次季节 AI 集合模型）实施实况/持续/气候态海温替换集合试验——定量拆分上游中纬度波列（丝绸之路遥相关等）、西太副高、青藏高原加热与海温边界强迫的相对贡献，给出各来源的**条件可预报性增益上限**；（3）基于同一批实验输出开展差值场演变、Takaya–Nakamura 波作用通量与局地温度倾向收支分解，结合 ERA5 实况收支对比检验 AI 诊断的物理一致性，并借助干旱—热浪复合事件的残余误差间接量化 AI 缺失陆气耦合的影响边界；（4）提炼东亚热浪的“可预报窗口（Windows of Opportunity）”，并进一步开展东亚破纪录极端降水对照试验（或增暖反事实归因），检验框架的跨灾种普适性与物理边界。本研究预期为理解东亚极端热浪次季节可预报性来源、评估业务预报改进潜力以及规范 AI 气象模型在气候动力学诊断中的应用提供理论与方法支撑。

**关键词**：极端热浪；次季节集合预报；可预报性来源；条件增益上限；人工智能气象模型；区域约束实验；东亚

---

## 一、选题背景与研究意义

### 1.1 现实需求与科学背景

在人为温室气体排放驱动的全球变暖背景下，陆地极端高温事件的频率、强度、持续时间与空间覆盖范围均呈显著增加趋势 [1, 2]。最新基于 CMIP5/CMIP6 气候预估的研究指出，近年屡破纪录的极端热浪在未来气候背景下将被显著超越，成为常态化风险 [3]。东亚地区地处欧亚大陆东岸，受东亚夏季风、西太平洋副热带高压（西太副高）、中纬度丝绸之路遥相关波列、热带季节内振荡（BSISO）以及青藏高原大地形热力—动力强迫的共同影响，极端热浪的时空变率极为复杂。2022 年夏季长江流域发生百年一遇的极端热浪—干旱复合事件，2023 年夏季华北地区连续遭遇多轮破纪录极端高温，均在能源保供、水资源调度与公共卫生方面造成巨大社会经济损失。

次季节时间尺度（通常指提前 2–6 周）衔接了确定性天气预报与季节气候预测，被世界气象组织（WMO）视为当前无缝隙预报体系中最具挑战性也最具应用价值的“预报荒漠”[4]。若能在提前 2–4 周准确识别极端热浪的发生概率、持续时间与关键前兆信号，决策部门即可提前部署跨区域电力调度、农业抗旱与应急响应。然而，业务次季节—季节预测项目（S2S Database）的长期评估表明，主流业务动力集合模式在东亚地区第 3–4 周的温度预报技巧整体偏低，尤其在极端热浪爆发和维持阶段常出现显著的环流位相偏差与强度低估。

### 1.2 方法瓶颈与 AI 气象模型带来的范式机遇

揭示次季节预报误差来源与可预报性极限，传统上依赖两类途径：一是对业务集合成员开展统计诊断（如集合敏感性分析 ESA）[5, 6]，但统计相关难以严格剥离多源因子的因果贡献；二是在数值大气环流模式中开展区域松弛（relaxation / nudging）或下垫面强迫替换试验 [7–9]，但该类试验高度依赖业务级模式源码与巨量超级计算资源，普通研究团队难以对数十次历史极端事件开展系统性多组敏感性扫描。

2023–2026 年间，基于深度学习的全球气象预报模型（如 GraphCast [10]、Pangu-Weather [11]、FuXi [12]、GenCast [13]、NeuralGCM [14]、AIFS [15] 与 FuXi-S2S [16] 等）迅速成熟，在全球中期乃至部分次季节指标上达到或超越主流业务动力模式，且单次推理能耗降低 3–4 个数量级。更为关键的是，2024–2026 年的前沿研究开始将开源 AI 气象模型从“黑箱预报器”转化为**“低成本大气动力学与可预报性诊断实验平台”**：理想化动力学测试 [17]、梯度伴随敏感性分析 [18, 19] 与区域约束替换实验 [20] 相继证明，训练良好的 AI 气象模型在相当程度上学习到了大尺度大气动力学响应规律，能够在普通计算平台上复现动力模式 nudging 实验的核心结论。这一方法论转向，为系统破解东亚极端热浪次季节可预报性来源与机制难题提供了前所未有的技术窗口。

### 1.3 研究意义

- **科学意义**：针对东亚独特的多尺度环流与海陆气相互作用背景，定量阐明从中期（第 1–2 周）向次季节（第 2–4 周）过渡过程中，大气初值波列信号与海温边界强迫对热浪可预报性的竞争与接管机制，明确各来源的**条件可预报性增益上限**与动力学传播路径，并首次从误差诊断角度系统评估 AI 气象模型缺失陆气耦合对东亚复合热浪模拟的物理边界。
- **应用与方法意义**：将业务 S2S 集合的统计先验优势与 AI 模型的低成本因果控制实验优势相结合，形成一套可复现、可迁移的东亚极端事件可预报性诊断流程；提炼面向业务预警的“可预报窗口”判据与关键上游敏感区清单，为观测加密、资料同化重点区域选择及次季节集合预报改进提供直接参考。

---

## 二、国内外研究进展与存在的问题

### 2.1 极端热浪的物理形成机制与次季节可预报性来源

热浪的维持通常由大尺度准静止高压或大气阻塞主导，其局地升温机制可分解为水平暖平流、高压控制下的绝热下沉增温以及晴空短波辐射增强导致的非绝热加热 [1]。在持续性热浪—干旱复合事件中，前期土壤水分亏缺通过降低蒸散发（潜热通量）并将净辐射更多分配至感热通量，形成强烈的陆—气正反馈，显著放大并延长极端高温 [21, 22]。Wehrli 等（2019）在气候模式中通过分别约束大气环流（nudging）与设定土壤湿度，定量拆分了全球多次重大热浪中大气动力与陆面热力的相对贡献，确立了多因子剥离诊断的经典范式 [9]。

在东亚夏季，极端热浪的可预报性来源呈现显著的多源交织特征：（1）**中高纬大气内部过程**：沿欧亚副热带急流传播的丝绸之路遥相关（SRP）波列、欧亚阻塞高压与冷空气活动调控了华北及东北高压脊的建立与崩溃；（2）**热带与副热带系统**：西太副高西伸北跳、热带季节内振荡（BSISO）对流加热以及热带印度洋—太平洋海温异常为东亚提供了重要的第 2–4 周慢变可预报信号；（3）**大地形与陆面记忆**：青藏高原热力强迫及局地/上游土壤湿度异常在长江流域与华北复合高温中具有不可忽视的调制作用。Domeisen 等（2023）与 Mariotti 等（2020）指出，次季节预报技巧具有强烈的“状态依赖性”，即仅当关键遥相关或慢变强迫处于特定强振幅位相时，才会出现高技巧的**可预报窗口（Windows of Opportunity）**[2, 4]。

### 2.2 传统数值模式的误差归因与诊断方法

为了诊断中期至延伸期业务预报失败（forecast busts）的源头，国际气象界发展出三类互补技术：（1）**集合敏感性分析（ESA）**，利用集合成员间的协方差或好/差成员合成差异，在不重跑模式的前提下识别上游敏感区（Torn & Hakim, 2008）[5]；（2）**区域松弛实验（Relaxation / Nudging）**，在积分过程中将特定区域的大气环流或下垫面强迫向再分析资料松弛，直接度量该区域误差消除后的下游技巧增益（Jung, Miller & Palmer, 2010）[7, 8]；（3）**组合诊断框架**，Magnusson（2017）在 ECMWF 系统性地将手工误差追踪、集合敏感性分析与松弛实验联用，先由集合敏感性锁定候选源区，再以松弛实验进行因果验证，成为误差溯源的方法论标杆 [6]。然而，在次季节尺度和大样本事件集上全面运行动力模式松弛实验，算力成本极高，限制了其在东亚多事件统计研究中的推广。

### 2.3 AI 气象模型的发展及其在极端天气评估中的争议

近三年来，数据驱动与物理—AI 混合全球气象模型迅速演进：GraphCast [10]、Pangu-Weather [11] 与 FuXi [12] 在 0.25° 确定性中期预报上媲美甚至超越 ECMWF HRES；GenCast [13] 引入扩散生成模型实现高效概率集合预报；NeuralGCM [14] 将可微谱动力核心与神经网络物理参数化耦合，在海温与海冰强迫下支持次季节至气候尺度的长期稳定积分；FuXi-S2S [16]、ACE2 [23] 与 ECMWF AIFS [15] 进一步拓展了次季节集合与地球系统基础模型的能力边界。

然而，在**极端天气预报能力**方面，当前评估结论存在明显分歧：
- **质疑与短板**：Bonavita（2024）指出 MSE 损失函数导致 AI 预报场高波数能量平滑与物理平衡欠缺 [24]；Selz & Craig（2023）发现当前确定性 AI 模型难以完整再现小尺度扰动快速增长的“蝴蝶效应”[25]；Zhang 等（2026）在 *Science Advances* 上证明，针对**破纪录极端事件**，物理模式（ECMWF HRES）在整体上仍优于主流 AI 模型 [26]；Schmitt 等（2026）通过卫星降水重训 AIFS 证明，AI 对极端降水的低估部分源于 ERA5 训练标签本身的系统偏差 [27]。
- **反证与机制**：Pasche 等（2025）与 Gabler 等（2026）基于站点观测与多模型对比发现，AI 模型在极端尾部并不存在一致性的系统劣势，所有模式均呈现“高值低估、低值高估”特征 [28, 29]；Biegert 等（2026）更进一步揭示，极端事件的模型排名高度依赖评估协议与指标选择（AI 偏漏报、物理模式偏空报）[30]；Sun、Hassanzadeh 等（2025, 2026）在 *PNAS* 与 *Science Advances* 中证实，AI 模型能够成功预报本地从未出现过的区域“灰天鹅”极端事件（如 2024 迪拜特大暴雨），其机理并非纯粹外推，而是通过学习全球其他区域的动力学类似事件实现**跨区域迁移（translocation）**[31, 32]。

这一评估争议表明：**仅依赖单一评分判断“AI 还是物理模式更准”已不足以推进科学认知，必须转向多指标评估与误差来源的物理机制诊断**。

### 2.4 AI 模型作为动力学与可预报性诊断工具的前沿探索

2024–2026 年，越来越多研究直接把冻结权重的开源 AI 模型当作实验平台：
1. **动力学合理性奠基**：Hakim & Masanam（2024）在 Pangu-Weather 上开展热带稳定加热、斜压波发展与地转调整等理想化测试，证实 AI 模型能复现基本的大尺度大气动力学响应 [17]。
2. **梯度敏感性与可预报性极限**：利用深度学习框架的自动微分（“免费伴随模式”），Baño-Medina 等（2025）证明 AI 对 Xynthia 气旋的初值敏感区与物理伴随模式高度相似 [19]；Vonich & Hakim（2024, 2026）在 GraphCast 中通过梯度优化初始条件，大幅降低了 2021 年北美西北太平洋热浪与全年样本的预报误差，并讨论了确定性可预报性极限延伸至 30 天以上的可能性 [18, 33]。
3. **区域约束与误差传播诊断（直接方法基线）**：Nie 等（2026）在 *Geophysical Research Letters* 提出**真值约束（TSC）**、**气候态约束（CC）**与**全球敏感性扫描（GSS）**三套轻量方法，在 GraphCast-small（1.0°，4 核 CPU 约 5 分钟完成 10 天预报）上成功诊断了 2021 北美热浪（约束东亚—西北太平洋梅雨区后误差降低 10.8%–30.7%）与 2016 斯堪的纳维亚阻塞（约束湾流区后误差降低 63.3%–88.8%），响应特征与传统动力模式 nudging 试验高度一致 [20]。
4. **反事实归因与物理一致性警示**：Jiménez-Esteve 等（2025, 2026）与 Baño-Medina 等（2025）将伪全球变暖（PGW）引入 AI 模型实现了事件快速归因 [34–36]；Lancelin 等（2026）结合 AI 预报与稀有事件算法大幅加速了千年一遇热浪采样 [37]。但 Rackow 等（2024）与 Zhang & Merlis（2026）在增暖气候测试中亦警示，AI 模型可能出现气候漂移以及辐射响应与陆地增暖偏离物理模式的问题 [38, 39]，提示一切 AI 反事实与诊断实验均须配套物理一致性检验。

### 2.5 现有研究缺口总结

综合上述进展，围绕本课题存在四处核心缺口：
1. **区域与尺度缺口**：现有 AI 区域约束与敏感性诊断集中于北美和欧洲的短期—中期（1–10 天）单个个例 [18–20]，针对**东亚极端热浪**且贯通**中期—次季节（1–4 周）多事件统计规律**的 AI 可预报性来源研究近乎空白。
2. **业务模式与 AI 平台割裂**：多数研究把业务 S2S 模式与 AI 模型停留在并列评分对比，尚未充分将 S2S 集合敏感性分析（先验锁定）与 AI 因果约束/边界替换实验（定量拆解）有机耦合，也未系统量化各来源的**条件可预报性增益上限**。
3. **机制诊断与陆气边界不足**：GraphCast 与 GenCast 均不含土壤湿度输入，NeuralGCM 仅含海温与海冰强迫 [14, 20]。东亚热浪（尤其是长江流域热浪—干旱复合事件）高度依赖陆气耦合，AI 模型缺失陆面反馈究竟造成多大系统性偏差、其内部温度收支是否与真实大气一致，尚缺乏定量刻画。
4. **单灾种局限**：现有 AI 诊断多集中于单一灾种，缺乏在同一套约束框架下对“热力主导型热浪”与“水汽/动力主导型极端降水”的跨灾种对比检验。

---

## 三、研究目标与核心科学问题

### 3.1 总体研究目标

构建融合业务 S2S 集合统计诊断与开源 AI 气象模型分时效控制实验的可预报性诊断体系，系统阐明东亚极端热浪在中期至次季节尺度（第 1–4 周）的**实际预报技巧、可预报性来源、条件增益上限、动力学传播路径与局地热力学机制**，识别面向业务的**可预报窗口**，并量化当前 AI 气象模型作为极端事件诊断工具的物理一致性边界。

### 3.2 核心科学问题

1. **科学问题一（中期—延伸期个例突破 · 第 1–2 周）**：
   以 2023 年华北破纪录热浪为核心解剖个例，通过 AI 区域约束实验（TSC/CC/GSS）能否定量识别上游关键误差源，并测算单源/多源理想预报下的**条件可预报性增益上限**？其诊断出的误差传播路径与业务 S2S 集合敏感性分析及前期误差归因结论是否一致？
2. **科学问题二（东亚事件集次季节多源竞争与机制 · 第 2–4 周，博士核心）**：
   面向 1979–2025 年东亚典型热浪事件集，随着预报时效由第 1–2 周向第 3–4 周过渡，大气初始场（丝绸之路遥相关、西太副高、青藏高原等）与慢变海温边界强迫对可预报性的相对贡献如何转换？不同环流型热浪的波列传播路径与温度收支结构有何系统差异？缺失陆气耦合对复合热浪残余误差的贡献边界有多大？
3. **科学问题三（可预报窗口与跨灾种/增暖边界拓展）**：
   在何种前期大尺度环流或海温配置下，东亚热浪存在高技巧的**可预报窗口**？进一步将同一套诊断框架应用于东亚破纪录极端降水对照个例（优先）或气候增暖反事实试验（备选），热力主导与水汽/动力主导极端事件的可预报性来源与 AI 诊断物理边界有何本质区别？

---

## 四、研究内容、技术路线与实验设计

### 4.1 总体技术路线

课题严格贯彻**“分时效匹配模型能力、先统计锁定再因果验证、同一批实验输出完成来源—路径—收支三层诊断”**的设计原则，避免时间尺度错配和无效算力消耗：

```mermaid
flowchart TD
    D1["ERA5 再分析资料 1979-2025\n检验真值 / AI初值 / 约束真值"] --> WP1
    D2["业务 S2S 集合回报\nECMWF / CMA / NCEP 等"] --> WP1
    D3["开源 AI 气象模型\n第1-2周: GraphCast / GenCast\n第2-4周: NeuralGCM 等"] --> WP1

    WP1["WP1: 基准评估与先验锁定\n东亚热浪事件集构建\n多指标技巧评估 + S2S 集合敏感性分析"] --> WP2A

    WP2A["WP2a: AI 控制实验与增益上限\nEXP-1/2/3: 区域约束 TSC/CC/GSS\nEXP-4: 实况/持续/气候态海温替换\n产出: 误差降幅与有效时效延长上限"] --> WP2B

    WP2B["WP2b: 传播路径与热力学机制\n差值场演变 / 波作用通量 WAF\n温度倾向收支分解 + ERA5 物理一致性对比\n复合事件残余误差量化陆气耦合缺口"] --> WP3

    WP3["WP3: 可预报窗口与拓展验证\n条件化可预报窗口判据提炼\n拓展(三选一): 极端降水对照 / 增暖反事实 / SST误差移植"]
```

### 4.2 数据来源、模型选型与公平对比准则

| 类别 | 具体资料 / 模型 | 空间/时间特征 | 课题角色与核实要点 |
|---|---|---|---|
| **再分析真值** | ECMWF ERA5（1979–2025） | 1.0°（及关键个例 0.25°），6 小时 / 逐日，13 气压层 | ① 统一检验基准；② AI 自由预报初值；③ TSC 约束与实况海温强迫真值；④ 局地温度收支物理一致性对照基准 |
| **辅助站点观测** | 中国国家级地面气象观测站日最高/平均气温（可选） | 站点逐日 | 复核 ERA5 在极端高温尾部的代表性，回应“AI 在 ERA5 上训练占优”的公平性质疑 |
| **业务 S2S 集合** | WMO S2S 数据库（ECMWF、CMA 等） | 1.5°，逐日，提前 1–46 天回报与实时集合 | ① 业务次季节技巧基准；② 利用集合成员离散度开展**集合敏感性分析（ESA）**，零成本圈定候选误差源 |
| **中期 AI 模型** | **GraphCast-small**（1.0°，13 层，训练期 1979–2015）；按需辅以 **GenCast**（1.0° 概率集合） | 6 小时步长，1–15 天 | 第 1–2 周区域约束（TSC/CC/GSS）主平台；2022、2023 年事件均严格位于训练期外；**不含 SST 与土壤湿度输入**，仅用于大气环流约束 |
| **次季节 AI 模型** | **NeuralGCM**（1.4° / 2.8° 确定性与随机集合）；预备替代：**AIFS-ENS / FuXi-S2S** | 含 SST 与海冰强迫，支持第 2–6 周稳定积分 | 第 2–4 周海温边界替换与大集合可预报性实验主平台（第 1 年末经门控测试确认东亚夏季热浪表征能力） |

**公平对比与防数据泄漏规范**：
1. 统一起报日期、预报时效与目标网格分辨率；
2. 针对集合成员数不一致问题，概率评估采用对成员数无偏的 **fair CRPS** 与 Brier Skill Score，并联合确定性 RMSE/ACC 及极端命中率/空报率（参考 Biegert et al., 2026 [30]），避免单一指标结论反转；
3. 明确区分各 AI 模型的样本外时间窗口，核心检验与个例剖析严格聚焦样本外年份（如 2016–2025，特别是 2022、2023 年）。

### 4.3 三大工作包（WP）具体研究内容

#### 工作包 1（WP1）：东亚热浪事件集构建、多指标技巧评估与 S2S 集合敏感性诊断

1. **东亚热浪事件集构建**：采用相对阈值（日平均/最高温超过同期 90 分位或 95 分位）与空间连片面积及持续天数（≥5 天）标准，从 1979–2025 年 ERA5 中筛选东亚典型大范围持续性热浪，按主导环流型聚类（如华北中纬度高压脊型、长江流域副高主导型及热浪—干旱复合型）。
2. **多模型技巧基准评估**：系统评估业务 S2S 模式与开源 AI 模型在第 1、2、3、4 周对热浪强度、持续时间与极端概率的预报技巧衰减规律，定位技巧陡降的关键时段。
3. **S2S 集合敏感性分析（ESA）**：以目标区域热浪峰值温度误差 $J$ 为响应函数，基于业务 S2S 集合成员（$M$ 个成员）计算前置时刻 $t_0$ 上游关键变量 $x_i(t_0)$（如 $Z_{500}, T_{850}, U_{200}$）的标准化回归敏感度：
   $$\frac{\partial J}{\partial x_i} = \frac{\text{cov}(J, x_i)}{\text{var}(x_i)}$$
   并辅以最佳/最差成员子集（如前 10% 与后 10% 成员）合成差异检验，客观圈定上游候选误差源区域，直接指导 WP2 的约束实验设计。

#### 工作包 2（WP2）：AI 约束与海温替换实验、条件增益上限量化与机制诊断（核心）

在正式实验前，参照 Hakim & Masanam（2024）[17] 对所用 AI 模型执行简化的动力学合理性校验（检查大尺度涡度/加热扰动激发的 Rossby 波列结构与基本平衡特征）。随后执行以下控制实验矩阵：

| 实验组 | 模型与时效 | 控制设置 | 核心定量输出 |
|---|---|---|---|
| **EXP-0（自由对照）** | GraphCast（1–15 天）；NeuralGCM（1–30 天） | ERA5 初值自由积分（次季节加持续初值海温） | 验证 AI 自由预报能否复现与业务 S2S 相似的系统误差型 |
| **EXP-1（真值约束 TSC）** | GraphCast（1–15 天） | 每步（6 小时）将候选上游区（丝绸之路沿线、西太副高、青藏高原、贝加尔湖等）按带缓冲带权重松弛替换为 ERA5 真值（复现 Nie et al., 2026 [20]） | **单源/多源条件可预报性增益上限**：误差降幅 $\Delta E(\tau)$ 与有效预报时效延长 $\Delta \tau$ |
| **EXP-2（气候态约束 CC）** | GraphCast（1–15 天） | 将同一上游区替换为 1979–2023 逐日同期气候态 | 剥离上游异常本身对东亚热浪强度的动力学贡献（TSC − CC） |
| **EXP-3（全球敏感性扫描 GSS）** | GraphCast（1–15 天） | 滑动空间窗口遍历北半球关键区执行 TSC | 无偏识别人工先验可能遗漏的远程误差源 |
| **EXP-4（海温替换集合）** | NeuralGCM（第 2–4 周集合） | 分别以“实况演变海温”“持续初值海温”“气候态海温”驱动大集合预报，并视显著信号分海盆（热带印太、西北太平洋、北大西洋）替换 | 定量拆分第 2–4 周**海温边界强迫 vs. 大气初始场**的可预报性相对贡献及海温增益上限 |
| **EXP-5（陆气缺失边界诊断）** | 2022 长江复合热浪 vs. 2023 华北热浪 | 在充分约束大气上游环流（EXP-1）后，系统对比强干旱耦合事件与非显著干旱事件的**局地残余温度误差** | 间接量化当前 AI 模型缺失土壤湿度—大气正反馈所造成的偏差下界与诊断局限 |

> **概念界定**：EXP-1 与 EXP-4 所测算的是**条件可预报性增益上限**（给定某关键源区或海温边界完美信息时的最大技巧提升），旨在量化业务预报的现实改进空间；其有别于全局初值梯度优化所探索的大气**内在可预报性极限**（Vonich & Hakim, 2024, 2026 [18, 33]）。

**机制与一致性诊断（直接后处理 EXP-0 至 EXP-4 输出，不增加额外模型积分）**：
1. **误差与信号传播路径诊断**：计算“约束/替换试验 − 对照试验”逐日 500 hPa 位势高度与 850 hPa 温度差值场演变；结合 Takaya–Nakamura 波作用通量（WAF）与 Rossby 波源，可视化误差与可预报信号沿副热带西风急流波导的频散路径，并参照 Nie 等（2026）计算视热源 $Q_1$ 诊断上游非绝热加热异常 [20]。
2. **局地温度倾向收支分解**：利用模型输出的水平风场 $\mathbf{V}_h=(u,v)$、垂直速度 $\omega$ 与气温 $T$，对东亚目标热浪区进行等压面热力学方程诊断：
   $$\frac{\partial T}{\partial t} = -\mathbf{V}_h \cdot \nabla_h T + \omega \left(\frac{R_d T}{c_p p} - \frac{\partial T}{\partial p}\right) + Q_{\text{res}}$$
   其中右侧三项依次表征水平温度平流项、垂直绝热下沉增温项及包含辐射与地表感热/潜热在内的非绝热残差项 $Q_{\text{res}}$。
3. **物理一致性校验**：将 AI 对照与约束试验计算出的温度收支各项与 **ERA5 实况收支**逐日比对，检验动力项（平流、下沉）与非绝热残差项在量级和位相上的吻合度，识别 AI 模型内部能量平衡偏差；若研究条件许可，对 1 个核心个例辅以物理模式（WRF / OpenIFS）nudging 结果交叉印证。

#### 工作包 3（WP3）：可预报窗口提炼与高价值拓展

1. **条件化可预报窗口提炼（必做）**：基于 WP1–WP2 事件集结果，按前期关键可预报性来源（如特定海温异常振幅、BSISO 位相、丝绸之路波列指数）进行条件分层，定量绘制“条件技巧图谱”，明确东亚热浪在何种环流与海温背景下具备第 3–4 周高可信预警窗口，并提出面向资料同化与观测布局的上游敏感区建议。
2. **拓展验证（三选一，结合前两年进展与导师意见定稿）**：
   - **优先方案（跨灾种对照）**：选取东亚破纪录极端降水个例（2021 年河南“7·20”或 2023 年华北“23·7”特大暴雨），复用 WP2 的 TSC/CC/GSS 与收支诊断框架，系统对比“热力主导型热浪”与“水汽/动力主导型极端降水”在可预报性来源、传播路径及 AI 增益上限上的差异，回应极端降水低估问题。
   - **备选方案一（增暖反事实归因）**：基于 AI-PGW [34] 或 NeuralGCM 均匀/模态海温增暖试验，定量评估人为气候变暖对东亚典型热浪强度与可预报性的影响，并检验 AI 外推试验的热力学一致性 [39]。
   - **备选方案二（S2S 海温误差移植）**：将业务 S2S 模式预报的二维海温场直接作为强迫输入 NeuralGCM，检验其能否在目标热浪区复现业务 S2S 的系统偏差，建立业务模式误差的跨平台因果闭环验证。

---

## 五、拟解决的关键科学问题与主要创新点

### 5.1 拟解决的关键难点

1. **中期与次季节时间尺度的无缝衔接难点**：确定性中期 AI 模型（GraphCast）在 2 周后存在平滑漂移且缺少海洋边界输入，须通过双模型分工设计（1–2 周大气约束 + 2–4 周海温强迫集合）解决尺度错配问题。
2. **AI 诊断结果的物理可信度验证难点**：AI 模型缺乏显式非绝热加热输出与陆面水分方程，须通过前置动力学检验、ERA5 温度收支一致性对照以及复合事件残余误差分析，严密界定结论的适用边界。
3. **区域约束边界人工扰动抑制**：TSC/CC 替换边界处可能产生虚假梯度，需继承并测试平滑过渡缓冲带（buffer zone）宽度与松弛系数敏感性，确保下游响应由真实大尺度波列传播主导而非数值噪音。

### 5.2 主要创新点

1. **研究范式创新**：将物理模式中经典的松弛实验溯源框架（Jung et al., 2010; Magnusson, 2017）与最新 AI 区域约束技术（Nie et al., 2026）深度融合，并从中期确定性个例拓展为**“S2S 集合敏感性先验锁定 + AI 分时效控制实验因果验证”**的 1–4 周无缝衔接集合诊断框架。
2. **科学认知创新**：面向东亚热浪事件集，首次系统定量拆分上游中纬度波列、西太副高、青藏高原及海温边界强迫在第 1–4 周的贡献权重转换规律，测算各来源的**条件可预报性增益上限**并构建面向业务的**可预报窗口**判据，填补东亚极端事件 AI 约束诊断的空白。
3. **机制与工具边界创新**：贯通“误差来源—波列路径—局地温度收支”三层诊断链，并利用干旱—热浪复合事件残余误差与 ERA5 收支一致性检验，定量刻画当前主流 AI 气象模型缺失陆气耦合对东亚极端热浪诊断的系统性影响边界。
4. **（WP3 拓展）跨灾种普适性检验**：在同一诊断框架下对比热浪与极端降水两类主导物理过程迥异的东亚极端事件，揭示 AI 气象模型在热力主导与水汽/动力主导事件上的可预报性差异。

---

## 六、研究基础、算力条件与可行性分析

### 6.1 前期研究基础

- **领域积累**：申请人已完成《2023 年华北热浪次季节预报误差归因》前期论文工作，熟悉 WMO S2S 数据库结构、ERA5 再分析处理、大气动力学诊断（波作用通量、温度收支）以及东亚夏季热浪环流机制，可直接作为 WP1–WP2 个例突破的物理参照。
- **代码与环境基础**：核心方法论文 Nie et al. (2026) 已公开完整代码（`CW3E/AI-experiments`），Google DeepMind 已开源 `graphcast@v0.2` 及 `GraphCast_small`（1.0°，13 层，权重约 137 MB），本课题组已在当前计算环境中初步搭建起 GraphCast-small 推理与 TSC/CC 约束验证脚本，能够在无 GPU 的普通 CPU 环境下完成开发调试与单次 10 天个例验证。

### 6.2 风险分级与可行性门控

为确保 3.5 年内高质量按期毕业，课题采取“**保底线—主体线—加分线**”三层风险控制，并设置两个硬性前期门控点：
- **门控 1（第 6 个月）**：完成 2023 华北热浪 GraphCast-small 自由预报与 TSC/CC 复现，确认 AI 自由预报与业务 S2S 存在可比误差型；若单一模型误差型差异较大，及时纳入 GenCast 1.0° 或 AIFS 开展多 AI 模型交叉验证。
- **门控 2（第 12 个月）**：在实验室 GPU 上完成 NeuralGCM 对东亚典型夏季热浪的预测试；若 NeuralGCM 在东亚夏季高温表征不佳或显存受限，则切换至粗分辨率档位（2.8°/1.4°）或替换为经评估验证的次季节 AI 集合模型（如 FuXi-S2S / AIFS-ENS），确保第 2 年主体工作不受单点模型风险阻塞。

---

## 七、3.5 年研究进度与预期成果

| 阶段 | 时间周期 | 核心研究任务 | 阶段里程碑与预期成果 |
|---|---|---|---|
| **第一阶段：方法落地与个例突破（保底线）** | 第 1–12 月 | 精读核心文献；完善 GraphCast-small TSC/CC/GSS 代码库；完成 2023 华北热浪 S2S ESA 与 AI 全套区域约束试验、条件增益上限测算、波作用通量及温度收支诊断；第 10–12 月预测试 NeuralGCM | 通过开题答辩；建立可复用约束诊断代码库；**完成并投稿论文 1**（聚焦 2023 华北热浪的 AI 约束误差溯源、条件增益上限与物理机制） |
| **第二阶段：东亚事件集与次季节多源拆分（主体线）** | 第 13–24 月 | 构建 1979–2025 东亚热浪事件集（精选 15–25 次典型强热浪开展深度控制试验）；完成 S2S 与 AI 多指标公平评估；开展第 1–2 周区域约束与第 2–4 周海温替换集合试验；对比 2022 长江复合热浪残余误差与 ERA5 收支一致性 | 揭示东亚热浪 1–4 周多源可预报性转换规律与陆气耦合缺口边界；**完成并投稿论文 2**（博士学位论文核心章节） |
| **第三阶段：可预报窗口与拓展验证（加分线）** | 第 25–36 月 | 提炼东亚热浪次季节“可预报窗口”判据与上游敏感区建议；完成 WP3 选定拓展任务（优先“21·7”或“23·7”极端降水对照试验，或增暖反事实归因） | **完成并投稿论文 3**（可预报窗口与跨灾种对比 / 反事实物理边界） |
| **第四阶段：综合凝练与学位论文撰写** | 第 37–42 月 | 返修已投论文；整合各章理论与诊断结论；撰写博士学位论文并完成预答辩与正式答辩 | 提交并顺利通过博士学位论文答辩 |

---

## 八、主要参考文献

> 注：† 表示预印本、会议论文或技术报告；正式定稿提交前请通过 Zotero / EndNote 按 DOI 统一复核部分文献的合作者与卷页信息（详见 `docs/02_review_ai_weather_extremes.md` 文末核查清单）。

1. Barriopedro, D., García-Herrera, R., Ordóñez, C., Miralles, D. G., & Salcedo-Sanz, S. (2023). Heat waves: Physical understanding and scientific challenges. *Reviews of Geophysics*, 61, e2022RG000780. https://doi.org/10.1029/2022RG000780
2. Domeisen, D. I. V., Eltahir, E. A. B., Fischer, E. M., et al. (2023). Prediction and projection of heatwaves. *Nature Reviews Earth & Environment*, 4, 36–50. https://doi.org/10.1038/s43017-022-00371-z
3. Aglas-Leitner, P., Perkins-Kirkpatrick, S. E., Brunner, L., Undorf, S., Aglas-Leitner, F., Fischer, E., & Stone, D. A. (2026). Recent extreme heatwaves are no match for future events. *Nature Communications*. https://doi.org/10.1038/s41467-026-76809-5
4. Mariotti, A., Baggett, C., Barnes, E. A., Becker, E., Butler, A., Collins, D. C., et al. (2020). Windows of opportunity for skillful forecasts subseasonal to seasonal and beyond. *Bulletin of the American Meteorological Society*, 101(5), E608–E625. https://doi.org/10.1175/BAMS-D-18-0326.1
5. Torn, R. D., & Hakim, G. J. (2008). Ensemble-based sensitivity analysis. *Monthly Weather Review*, 136(2), 663–677. https://doi.org/10.1175/2007MWR2132.1
6. Magnusson, L. (2017). Diagnostic methods for understanding the origin of forecast errors. *Quarterly Journal of the Royal Meteorological Society*, 143(706), 2129–2142. (ECMWF Technical Memorandum No. 796)
7. Jung, T., Miller, M. J., & Palmer, T. N. (2010). Diagnosing the origin of extended-range forecast errors. *Monthly Weather Review*, 138(6), 2434–2446. https://doi.org/10.1175/2010MWR3255.1
8. Jung, T., Balsamo, G., Bechtold, P., Beljaars, A. C. M., Köhler, M., Miller, M. J., et al. (2010). The ECMWF model climate: Recent progress through improved physical parametrizations / Understanding the anomalously cold European winter of 2005/06 using relaxation experiments. *Monthly Weather Review*, 138(8). https://doi.org/10.1175/2010MWR3258.1
9. Wehrli, K., Guillod, B. P., Hauser, M., Leclair, M., & Seneviratne, S. I. (2019). Identifying key driving processes of major recent heat waves. *Journal of Geophysical Research: Atmospheres*, 124(22), 11746–11765. https://doi.org/10.1029/2019JD030635
10. Lam, R., Sanchez-Gonzalez, A., Willson, M., et al. (2023). Learning skillful medium-range global weather forecasting. *Science*, 382, 1416–1421. https://doi.org/10.1126/science.adi2336
11. Bi, K., Xie, L., Zhang, H., et al. (2023). Accurate medium-range global weather forecasting with 3D neural networks. *Nature*, 619, 533–538. https://doi.org/10.1038/s41586-023-06185-3
12. Chen, L., Zhong, X., Zhang, F., et al. (2023). FuXi: a cascade machine learning forecasting system for 15-day global weather forecast. *npj Climate and Atmospheric Science*, 6.
13. Price, I., Sanchez-Gonzalez, A., Alet, F., et al. (2025). Probabilistic weather forecasting with machine learning. *Nature*, 637, 84–90. https://doi.org/10.1038/s41586-024-08252-9
14. Kochkov, D., Yuval, J., Langmore, I., et al. (2024). Neural general circulation models for weather and climate. *Nature*, 632, 1060–1066. https://doi.org/10.1038/s41586-024-07744-y
15. † Lang, S., Alexe, M., Chantry, M., et al. (2024). AIFS – ECMWF's data-driven forecasting system. arXiv:2406.01465.
16. Chen, L., Zhong, X., Li, H., et al. (2024). A machine learning model that outperforms conventional global subseasonal forecast models. *Nature Communications*, 15, 6425. https://doi.org/10.1038/s41467-024-50714-1
17. Hakim, G. J., & Masanam, S. (2024). Dynamical tests of a deep learning weather prediction model. *Artificial Intelligence for the Earth Systems*, 3(3). https://doi.org/10.1175/AIES-D-23-0090.1
18. Vonich, P. T., & Hakim, G. J. (2024). Predictability limit of the 2021 Pacific Northwest heatwave from deep-learning sensitivity analysis. *Geophysical Research Letters*, 51(19). (arXiv:2406.05019)
19. Baño-Medina, J., Sengupta, A., Doyle, J. D., Reynolds, C. A., et al. (2025). Are AI weather models learning atmospheric physics? A sensitivity analysis of cyclone Xynthia. *npj Climate and Atmospheric Science*, 8, 92. https://doi.org/10.1038/s41612-025-00949-6
20. Nie, Y., Sengupta, A., Baño-Medina, J., Moore, B., & Delle Monache, L. (2026). Diagnosing forecast error propagation and large-scale dynamics of weather extremes with an AI weather model. *Geophysical Research Letters*, 53, e2026GL123505. https://doi.org/10.1029/2026GL123505
21. Miralles, D. G., Gentine, P., Seneviratne, S. I., & Teuling, A. J. (2019). Land–atmospheric feedbacks during droughts and heatwaves: state of the science and current challenges. *Annals of the New York Academy of Sciences*, 1436, 19–35. https://doi.org/10.1111/nyas.13912
22. Zscheischler, J., Martius, O., Westra, S., Bevacqua, E., et al. (2020). A typology of compound weather and climate events. *Nature Reviews Earth & Environment*, 1, 333–347. https://doi.org/10.1038/s43017-020-0060-z
23. Watt-Meyer, O., Henn, B., McGibbon, J., et al. (2025). ACE2: accurately learning subseasonal to decadal atmospheric variability and forced responses. *npj Climate and Atmospheric Science*, 8.
24. Bonavita, M. (2024). On some limitations of current machine learning weather prediction models. *Geophysical Research Letters*, 51(12).
25. Selz, T., & Craig, G. C. (2023). Can artificial intelligence-based weather prediction models simulate the butterfly effect? *Geophysical Research Letters*, 50.
26. Zhang, Z., Fischer, E., Zscheischler, J., & Engelke, S. (2026). Physics-based models outperform AI weather forecasts of record-breaking extremes. *Science Advances*, 12(18).
27. † Schmitt, J. F., Delorme, B., King, R. C., et al. (2026). Improving global precipitation forecasts with an AI weather model trained on satellite observations. arXiv:2609.03210.
28. Pasche, O. C., Wider, J., Zhang, Z., Zscheischler, J., & Engelke, S. (2025). Validating deep learning weather forecast models on recent high-impact extreme events. *Artificial Intelligence for the Earth Systems*, 4(1). https://doi.org/10.1175/AIES-D-24-0033.1
29. † Gabler, M. V., Molinaro, R., Siegenheim, N., et al. (2026). Do AI weather models miss extremes? arXiv:2608.09972.
30. † Biegert, T., Allen, S., Zhang, Z., & Lerch, S. (2026). Can we trust evaluations of AI weather forecasts for extremes? How evaluation protocols shape model rankings. *NeurIPS 2026 Workshop*.
31. Sun, Y. Q., Hassanzadeh, P., Zand, M., Chattopadhyay, A., et al. (2025). Can AI weather models predict out-of-distribution gray swan tropical cyclones? *PNAS*, 122(21), e2420914122. https://doi.org/10.1073/pnas.2420914122
32. Sun, Y. Q., Hassanzadeh, P., Shaw, T., & Pahlavan, H. A. (2026). Predicting regional gray swans via translocation: AI weather models and Dubai's unprecedented 2024 rainfall. *Science Advances*.
33. Vonich, P. T., & Hakim, G. J. (2026). Atmospheric predictability beyond 30 days with machine learning. *Artificial Intelligence for the Earth Systems*. (arXiv:2504.20238)
34. Jiménez-Esteve, B., Barriopedro, D., Johnson, J. E., & García-Herrera, R. (2025). AI-driven weather forecasts to accelerate climate change attribution of heatwaves. *Earth's Future*.
35. † Jiménez-Esteve, B., Barriopedro, D., & García-Herrera, R. (2026). AI-based attribution of DANA Adam (17–20 October 2026). DIGITAL.CSIC technical report. http://hdl.handle.net/10261/448760
36. Baño-Medina, J., Sengupta, A., et al. (2025). Harnessing AI data-driven global weather models for climate attribution: An analysis of the 2017 Oroville Dam extreme atmospheric river. *Artificial Intelligence for the Earth Systems*, 4(3). https://doi.org/10.1175/AIES-D-24-0090.1
37. Lancelin, A., Wikner, A., Dubus, L., Le Priol, C., Abbot, D. S., Bouchet, F., Hassanzadeh, P., et al. (2026). AI-boosted rare event sampling to characterize extreme weather. *Physical Review Letters*, 137. https://doi.org/10.1103/b1gc-9c2q
38. † Rackow, T., Koldunov, N., Lessig, C., Sandu, I., et al. (2024). Robustness of AI-based weather forecasts in a changing climate. arXiv:2409.18529.
39. Zhang, B., & Merlis, T. M. (2026). The equilibrium response of atmospheric machine-learning models to uniform sea surface temperature warming. *Journal of Advances in Modeling Earth Systems*. https://doi.org/10.1029/2026MS005815
40. Camps-Valls, G., Fernández-Torres, M.-Á., Cohrs, K.-H., et al. (2025). Artificial intelligence for modeling and understanding extreme weather and climate events. *Nature Communications*, 16, 1919. https://doi.org/10.1038/s41467-025-56573-8
41. Ben Bouallègue, Z., Clare, M. C. A., Magnusson, L., et al. (2024). The rise of data-driven weather forecasting: A first statistical assessment of machine learning–based weather forecasts in an operational-like context. *Bulletin of the American Meteorological Society*, 105(6). https://doi.org/10.1175/BAMS-D-23-0162.1
42. Olivetti, L., & Messori, G. (2024). Advances and prospects of deep learning for medium-range extreme weather forecasting. *Geoscientific Model Development*, 17, 2347–2358. https://doi.org/10.5194/gmd-17-2347-2024
43. Eyring, V., Collins, W. D., Gentine, P., Barnes, E. A., et al. (2024). Pushing the frontiers in climate modelling and analysis with machine learning. *Nature Climate Change*, 14, 916–928. https://doi.org/10.1038/s41558-024-02095-y
44. Bracco, A., Brajard, J., Dijkstra, H. A., Hassanzadeh, P., et al. (2025). Machine learning for the physics of climate. *Nature Reviews Physics*, 7.
