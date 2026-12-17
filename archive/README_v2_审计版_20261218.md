# 元语 v2 · 审计后重写版（Meta Computing · audited edition）

> 2026-12-18 · 原口径与署名：阿余 · 本次全量复核、撤回与重写：阿深（AI 助手）
> 状态：**v2.0，可审计版**。这不是「统一数学物理」的完成稿；它是对原项目的全量审计 + 可辩护部分的重写。

## 一句话

**保留：多数人读推导是有效的标准数学/物理事实（割圆递推、行波=驻波、锁相⟺同频、Lorentz 保 s²、速度合成=tanh 加法、四元数范数同态、投影勾股、离散散度定理等），并逐条接入「人读推导→Lean形态→Mathlib锚点」的过程证据链；保留一个严格的读法词典与两个精确计算件。撤回：把标准结果升格为「唯一原语/五态定理/统一理论」的越界说法、AI 复述造成的错配（同构 vs 互补、43 文件全编译等），以及与 OpenAI 类比的经验验证和产品化宣称。**

## 先读这二十二份（当前口径）

| 文件 | 内容 |
|---|---|
| [audit/MASTER_总整理_人读_Lean_外部假设.md](audit/MASTER_总整理_人读_Lean_外部假设.md) | **总入口**：原始前十六轮人读推导 + 当前 Lean 内核 + 外部定理/猜测的假设条件 + 问题清单（先看这一份） |
| [audit/HUMAN_DERIVATION_THREAD_人读总串.md](audit/HUMAN_DERIVATION_THREAD_人读总串.md) | **人读一页线**：判据→正交轴切→正切/投影→有损逼近→同频→参考系→二类先于一类→时空一体/零点能/引力→外部桥；按阿余口径串起来 |
| [audit/EXTERNAL_权威_假设_证伪条件_关系.md](audit/EXTERNAL_权威_假设_证伪条件_关系.md) | **外部权威逐条审计**：每条模型/假设、结论、失效/证伪条件、与元语的候选接口（Hilbert/Kuramoto/Lorentz/GR/Unruh/RT/ER=EPR/Landauer/Jaynes/Bell/宇称/光电…） |
| [audit/SAME_ASSUMPTIONS_BRIDGE.md](audit/SAME_ASSUMPTIONS_BRIDGE.md) | **同假设下的联系方法论**：共享公理/同一对象/交集模型/弱类比四分；列出 Hilbert↔正交切、Kuramoto↔同频、Lorentz↔相对频率、Gibbs↔温度/零点能、量子信息↔最小二分等强候选 |
| [audit/PROOF_FALSIFICATION_LEDGER_总账.md](audit/PROOF_FALSIFICATION_LEDGER_总账.md) | **证明与证伪总账**：已证条件命题、外部权威各自的假设/证明/证伪条件、仍待证命题（ω_self/Φ/二类→一类/零点能投影/引力桥等）的证明形态与证伪条件；不以作者判断代替证明/证伪 |
| [PAPER_v2_重推版.md](PAPER_v2_重推版.md) | 人读论文：定义 → 命题 → 推导 → 边界；v2 的主文档 |
| [PAPER_人读推导_原始前十六轮补全.md](PAPER_人读推导_原始前十六轮补全.md) | **按原始对话前 16 轮重建的人读推导稿**：无损原型（定心/直径/正交轴/2ⁿ面）与有损逼近（精度递推/割圆/斜投影）分开；同频的严格内核；外部权威文献对应；未证假设单列 |
| [audit/DICTIONARY.md](audit/DICTIONARY.md) | 「元语」词 → 标准数学/物理 的逐项对照与裁决 |
| [audit/REVIEW.md](audit/REVIEW.md) | 全量审计报告：证据、实测、缺陷与 v2 改动 |
| [audit/PROCESS_CHAIN.md](audit/PROCESS_CHAIN.md) | **过程证据链**：每条 theorem 的人读推导、Lean 形态、实际策略与 Mathlib/标准锚点；以及 G1–G8 未闭合桥 |
| [audit/NL_TEST_REPORT.md](audit/NL_TEST_REPORT.md) | **人读口径数值测试 + 文献补全**：对同频/锁相、行波、卦限边界、弦弧差率（1/8 vs 1/4）、信息 bit、Lorentz、Collatz 的逐条测试与外部文献/Mathlib 锚点 |
| [audit/RESEARCH_跨层桥接_权威锚点.md](audit/RESEARCH_跨层桥接_权威锚点.md) | **假设→Lean/Mathlib→外部权威**：正交/同频/参考系/Unruh/ER=EPR/RT/Jacobson/Landauer 的逐条定位、可做与不可做边界、下一步工单 |
| [audit/FRAME_FUSION_两参考系融合.md](audit/FRAME_FUSION_两参考系融合.md) | **惯性帧 + 广义局部帧/连接** 的融合研究稿：各自原理、结合后局部/全局如何同时成立、同频的帧依赖、ER=EPR/RT/Unruh 等猜想的定位 |
| [audit/PARITY_GRAVITY_信息交换_评估.md](audit/PARITY_GRAVITY_信息交换_评估.md) | 宇称（Z2、弱作用最大破坏）、连续频率/光电效应、引力红移与“一次耦合=信息交换=引力”的严格边界；“权威网不能充当证明”的逻辑说明 |
| [audit/DERIVATION_总补全_按阿余口径.md](audit/DERIVATION_总补全_按阿余口径.md) | **按阿余口径的总补全**：一类=高维投影/影子（无穷逼近）；二类=观测者无法感知自身推动、把外部耦合当自我时间（同频误判）；明确统计学只是举例；含 Lean 锚点与开放项 |
| [audit/CAUSAL_观测者自判_二类先于一类.md](audit/CAUSAL_观测者自判_二类先于一类.md) | **因果顺序纠正**：自判参考系→丢失自身推动频率（二类）→把外部频率当自我→错参考系下读高维投影→影子/无限逼近（一类）；最小模型与未形式化项 |
| [audit/PROOF_ROUTE_猜想严谨化.md](audit/PROOF_ROUTE_猜想严谨化.md) | **严谨证明路线与证据边界**：现有 Lean 内核能证什么、外部权威/外部猜想各自的位置、缺的 ω_self/自判映射/错认算子与最小有限维 Lean 模型 |
| [audit/BRIDGE_三缺项_候选定义.md](audit/BRIDGE_三缺项_候选定义.md) | **三缺项的候选数学对应**：ω_self↔相对论局部时间/频率；Φ↔广义局部帧下靠外部光的自模型；H/投影↔零点能/模式投影+Gibbs/Unruh 热力学；逐项列现有锚点与仍缺定义 |
| [audit/QUANTUM_COUPLING_TIME.md](audit/QUANTUM_COUPLING_TIME.md) | **量子耦合中的时间/频率**：H 生成演化、E=ℏω、同频=简并共振、g 与失谐、弯曲时空 QFT 无全局时间/真空；补 GR 读法不能覆盖 QM 耦合形式 |
| [audit/ONTOLOGY_时空一体_默认耦合_投影磨损.md](audit/ONTOLOGY_时空一体_默认耦合_投影磨损.md) | **时空一体/空间=默认耦合/投影磨损** 的本体论记录：与标准 GR/QM 的精确对应、有限维 toy（偏迹/约化熵/投影非增）、RT/ER=EPR 的定位 |
| [audit/ASSUMPTIONS_定理的假设背景原理.md](audit/ASSUMPTIONS_定理的假设背景原理.md) | **定理审计模板**：每个定理必须记录 假设/模型+原理+结论+适用域/失效条件；逐条列出关键 Lean 与外部权威的假设背景 |
| [audit/AUDIT.md](audit/AUDIT.md) | 逐文件分级、证明形态统计（自动生成） |
| [audit/THEOREMS.md](audit/THEOREMS.md) | 全部 279 条 theorem 的逐条陈述/位置/证明形态 |

机器可读台账：[audit/theorem_ledger.json](audit/theorem_ledger.json)；编译记录：[audit/COMPILE.md](audit/COMPILE.md)。

## 清单（数字由 `tools/build_ledger.py` 从磁盘实测生成）

- Lean 文件：**79** 个；`theorem`：**279** 条（active 257，deprecated 22）；`example`：**13** 个。
- 分级（沿用旧口径）：金级 8 条（4 文件）、核心互指 33 条（11 文件）、银级 159 条（34 文件，含 v2 新重证 9 + v3 中间环节 7 + v4 相对频率 8）、银级（补录）57 条（24 文件）、铜级/作废 22 条（6 文件）。
- 证明形态（关键词粗筛，非人工逐行复核）：机械闭合 121；重写/引用 83；结构化推导 50；定义重言 25。
- 本地 Lean 4.36.0 + Mathlib 完整编译结果见 [audit/COMPILE.md](audit/COMPILE.md)。**不把未编译通过的文件计为验证通过。**

## 保留 / 降级 / 撤回

| 类别 | 内容 | 处理 |
|---|---|---|
| 保留（过程证据链） | 279 条 theorem 全部有：结论原文/行号、人读推导、Lean 形态（策略）、Mathlib/标准锚点；其中 255 条已对齐、2 条部分对齐（rfl 重言式需修）、22 条作废 | 见 audit/PROCESS_CHAIN.md 与 process_chain.json；标准结果，不是新发现 |
| 保留（严格） | 二维读数+相对差完全分解；正交投影勾股；速度合成=tanh加法；Doppler 同态；四元数范数乘法同态；离散望远镜；一般维离散 Gauss 散度定理；Lagrange 恒等式/Cauchy–Schwarz；形式 Poisson 括号 {Q,H}=0 | 见 PAPER_v2 第 1–3 节；标准结果，不是新发现 |
| 保留（工程） | `exact/exact_kuramoto.py`（Fraction 区间算术，--selftest 19/19 通过）；`exact/exact_dispersion.py`、`exact/exact_adapt_gram.py` | 数值可靠性工具箱；验证算法误差，不验证统一理论 |
| 降级 | 「五态」→ 工程数据模式；「切=同频=观察者视角」→ 启发式词典；透明仿生 AI → 2 特征线性 mod 3 分类教学 toy | 不称定理/产品 |
| 降级为待验类比 | 与 OpenAI「算术张量几何」的关系 | 原文档自认「结构对照，不是证明关系」；不再称同构/对偶/优先权 |
| 撤回 | 六份铜级文件（FiveState、GapProof、QMTopology、Relativity、Scratch、LeJEPA）；「投影损失=纠缠熵」「一类=区间/二类=结构混用」「67 条全部定理」；NIST held-out 作为元语验证；透明仿生 AI 产品化/真落地四条 | 文件保留并带 DEPRECATED 或标注历史；不计入证据 |

## 复现

环境见 [frozen/toolchain.json](frozen/toolchain.json)（Python 路径、Lean 4.36.0、Mathlib 4.36.0）。

```powershell
# 1. 静态自检（不编译 Lean）
python verify_all.py
# 2. 重新生成逐条台账
python tools/build_ledger.py
# 3. 重新生成 sha256 清单（改完文件后）
python tools/make_manifest.py
# 4. Lean 单文件编译模板见 audit/COMPILE.md；exact 自检：
python exact/exact_kuramoto.py --selftest
```

## 目录

- `lean_audit/`：79 个 Lean 文件（含 v2 `V2_ReDerivation.lean`、v3 `V3_IntermediateLinks.lean`、v4 `V4_RelativeFrequency.lean`）；已作废文件仍在但文件头写 DEPRECATED。
- `audit/`：本次审计产物（报告、词典、逐条台账、编译记录）。
- `exact/`：有理/区间精确计算件。
- `tools/`：台账与清单生成器。
- `meta-computing/`、`twin-brain/`、`frozen/`、`frozen_deprecated/`、`jepa_repro/`：原研究材料。除本 README 指向的 v2 文件外，**均为历史材料**；其中的「统一理论」「同构」「优先权」「产品化」表述以本次审计裁决为准，不得再当作已验证结论引用。
- `archive/README_v1.md`：v1 README 原文（仅存档）。

## 致谢与边界

原项目正确的地方——把判断写成可证伪形式、发现并撤回 rfl 重言式、把证明核心落到 Lean/Mathlib、用 Fraction 做严格区间——保留了下来。错误的地方不是「不够宏大」，而是把标准结果、定义重排和类比包装成了已经完成的统一理论。v2 只做一件事：把能站住的部分写清楚，把站不住的部分标明。