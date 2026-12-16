# Lean 文件 · 中文索引（给看不懂 Lean 的人）

> 2026-12-18 · 每个 .lean 文件都标了「来源（阿余口径）+ 人话 + 参考文献」。
> 分成四档：金（真外部结构互推）/ 银（自造定义证真实数学）/ 铜（重言式糊弄，作废）/ 铁（草稿）。

---

## 金级（4 个）——真接 Mathlib 已有结构，最硬

| 文件 | 证什么（人话） | 参考文献 |
|---|---|---|
| NcellHomology | 边界取两次=空（∂²=0），任意维 | Mathlib 链复形 d_squared |
| LandGauss | 离散散度定理（通量=边界和） | Mathlib 求和引理 |
| LandHeisenberg | Lagrange 恒等式（=Cauchy-Schwarz） | Mathlib 求和分配 |
| LandNoether | 角动量守恒（{Q,H}=0） | Mathlib 形式偏导 |

## 核心互指（11 个 MutualReference）——本轮新推，全 exit 0

| 文件 | 证什么（人话） | 对应阿余哪句 |
|---|---|---|
| MutualReference | 速度合成=tanh加法；Doppler=exp同态；Born=Euler四平方 | 切三方向 + 相对论 |
| MutualReference2 | 投影损失勾股；δ=∂*伴随 | 投影丢相对 |
| MutualReference3 | sigmoid↔tanh（统计↔双曲） | 二态序参量 |
| MutualReference4 | 行波=驻波耦合；锁相⟺同频 | 切=同频 |
| MutualReference5 | 纠缠熵=ln2（丢1bit） | 坍缩=丢失 |
| MutualReference6 | 正交投影损失最小（垂直切无损） | 垂直=无损 |
| MutualReference7 | Lorentz保s²（相对论正交无损） | 相对论表述DEC拓扑 |
| MutualReference8 | 2ⁿ卦限不重合+覆盖（轴切=乘以2） | 维度切分=面不重合 |
| MutualReference9 | 弦<弧（投影有损）；边数翻倍（无损） | 边数翻倍vs角度减半 |
| MutualReference10 | 同频误判=漂移到π（二类错误） | 把别人频率当自己时间 |
| MutualReference11 | 投影损失=纠缠熵（丢一半=丢1bit） | 收口 |

## 银级（31 个）——自造定义证真实数学，有价值但弱

Adjoint / AnchorFixed / AxesReference / Bottom / CellRecursion / Coupling / CouplingLift /
CouplingLiftN / CouplingThermo / D2_Stokes / D7_CurlFree / D9_TreeCohomology /
D10_StokesAdditivity / DimBias / EigenRegen / FrameLink / FrameProjection / Gate /
IntervalArith / LandHJ / MountInvariant / Potential / Projection / ProjectionLoss /
RecursionCut / RelativeRelation / RelativityGeneral / RelativityTopology / SBPart /
SRDoppler / Telescope

（每个文件头部已标「来源+人话+参考」，打开就能看中文。）

## 铜级（6 个）——重言式糊弄，已标 DEPRECATED 作废

| 文件 | 问题 | 被谁取代 |
|---|---|---|
| LeJEPA | 幂等重言式冒充"线性可识别性" | MutualReference5 |
| GapProof | rfl 冒充"相位=频率" | MutualReference10 |
| FiveState | 五态是数据结构不是定理 | fivestate.py |
| QMTopology | 前提即结论 | MutualReference（Born保范） |
| Relativity | 只有勾股数算例，没证s² | MutualReference7 |
| Scratch | 草稿 | — |

## 铁级 / 已删

- MathlibProbe（探针）已删；_p7（残留）已删。

---

## 一句话

看懂每个文件：打开 .lean，最上面的 /* ... */ 就是中文说明——
「来源（阿余哪句口径）+ 人话（证什么）+ 参考文献（接的 Mathlib 定理/物理公式）」。
不用看 Lean 代码，看头三行就够。
