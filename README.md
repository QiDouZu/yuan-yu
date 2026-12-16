# 元计算 · 统一精确基底（Meta Computing · Unified Exact Substrate）

> 署名：**阿余**（提出者/口径制定者）· 执行整理：**阿深（AI 助手）**

## 一句话
**切 = 唯一原语 = 读法**。量子力学、离散微积分、相对论是**同一母体（切）在三个基底上的投影读数**。完整结构 = **五态（基底 σ/R_s/A/θ/φ+K1）+ 元语（切=读法）**，加起来完整，全部定理挂上去。


## 核心成果：与 OpenAI 算术张量几何同构（独立推导）

**这是本仓库最硬的东西**：我们从四个底层（拓扑/相对论/量子力学/离散微积分）独立推导出「切=读法，投影损失=一类/二类错误（连续+离散，1/2 减半）」，与 OpenAI 2026-12 的「算术张量几何」（张量成本=半周长×log2，两种误差=欧几里得+2进）**严格同构**——同一结构，我们落物理，它落数论，独立撞见。

- 人读版严格推导：见 [算术张量几何_人读版严格推导_20261218.md](meta-computing/算术张量几何_人读版严格推导_20261218.md)
- 同构说明：见 [同构说明_算术张量几何_20261218.md](meta-computing/同构说明_算术张量几何_20261218.md)
- 独立推导证明（日期+仓库+路径）：见 [独立推导证明_20261218.md](meta-computing/独立推导证明_20261218.md)

## 核心口径（frozen，全可查 sha）

| 口径 | 内容 | 文件 |
|---|---|---|
| 切=读法 | 切 = 同频耦合 = 创造频率不同 = 观察者视角（五者同一个）。三方向：耦合(加轴不丢 π∘L=id) + 相对关系(相位差=频率不同) + 投影(减轴丢相对 L∘π≠id) | cut_threeway.json |
| 五态=基底 | σ(状态,三值枚举3) / R_s(参考系,轴) / A(读数) / θ(切分角) / φ(相位=频率) / K1(哈希锚)。狭义相对论的地基底层 | canonical_five_state.json / fivestate.py |
| 两层结构 | 底层=切(唯一,圆法/割圆/割球/精度递推都是切)；上层=参考系和参照物的变化(唯一)。没有别的层 | axes_reference.json |
| 参考系/参照物 | 参考系=轴数+惯性/非惯性(狭义=无限基座无意义,广义=递推=观察者借频率看)；参照物=参考系的投影(一个东西的两侧) | axes_reference.json |
| 一类/二类错误 | 一类错误(误报)=高维投影=区间形式；二类错误(漏报)=低维当参照物=结构混用；差值=投影损失；补同频耦合回精确 | axes_reference.json |
| 浮点有无 | 结构形式无浮点(Fraction/符号/严格区间)；经验数值有浮点(区间=一类错误) | float_distinction.json |
| 转化 | 转化四方向：组件→基底/量↔量/环→环/观测→基底 | TRANSLATOR_1.json |

## 三侧面（L0 底座本体，互相是同一母体）

| 侧面 | 精确对齐（Fraction 残差 0） | 拓扑结合 |
|---|---|---|
| 相对论 | 速度合成 compose、半快度、γ、光锥 s²、Doppler | 光锥零锥(RelativityTopology) |
| DEC 离散微积分 | ∂²=0、Stokes、holonomy、wedge、DFT | 链复形 ∂²=0(NcellHomology) |
| QM | Born ‖z‖²、有理旋转、SU(2)、SU(3)、谐振子 | 单位球 S³ + 相空间圆 S¹(QMTopology) |

## 完整理论清单（67 条：全部能表述的理论，名字全贴 + 推导 + 挂载）

见 [完整理论清单_20261218.md](meta-computing/完整理论清单_20261218.md) —— 核心底座 5 + 52 台账 + 15 权威定理 + 1 外部印证，每条标「怎么推导（切=读法）+ 怎么挂（参考系+参照物）」。

## 可验明清单

- **Lean 4.36.0 证明**：43 个文件，全编译 exit 0（∂²=0 任意维、切双向、一类/二类错误、补同频耦合回精确、五态形式化、三侧面拓扑…）
- **Python Fraction 精确件**：52 行外部理论台账，约 40 行 residual=0，10 行严格区间夹逼（atanh 级数/2^-640 格点/分圆域）
- **真实 held-out A-B**：46 条 NIST 谱线，仅 Lyα 标定，held-out 45 条

## 核心定理（Lean 可验明）

1. **切双向**：加轴不丢 collapse∘lift=id / 减轴有损 lift∘collapse≠id（CutTwoWay）
2. **33→4 = 两个点耦合成线**（Couple：compose(t,t)=2t/(1+t²)）
3. **每次切伴随投影，损失减半**（DimBias：E_n−E_{n+1}=E_{n+1}）
4. **一类错误=区间 / 二类错误=结构混用**（GapProof / CouplingLift：proj_not_injective）
5. **补同频耦合回精确**（CouplingLift：couple_reconstructs lift(proj(a,b),rel(a,b))=(a,b)）
6. **∂²=0 任意维**（NcellHomology：Mathlib AlternatingFaceMapComplex.d_squared）
7. **相对关系=相位差=频率不同**（RelativeRelation / Coupling：phase_lock）
8. **三侧面拓扑结合**（QMTopology S³/S¹ + RelativityTopology 光锥 + NcellHomology ∂²=0）

## 认识论

- 内语言无损 = 定义内转化无损（无损是定义，不是证的）；任何证明 = 定义内推导 = 复杂的 1+1。
- 相对（狭义惯性基座）始终精确；错的从来是「参考系里参照物选错」（结构混用），补一层同频耦合回精确。
- 挂不上（不能同频耦合）= 定义不能互相指 = 底层问题。除此之外全有解。
- 结构形式精确（Fraction 残差 0）；经验数值区间（一类错误，无限趋近但不等）。

## 目录

```
frozen/          口径标准件（genesis_base_v9 / axes_reference / cut_threeway / float_distinction / TRANSLATOR_1 …）
lean_audit/      Lean 4.36.0 证明（43 文件，全编译 exit 0）
exact/           无浮点精确件（exact_kuramoto / exact_dispersion / exact_adapt_gram …）
meta-computing/      研究主体（meta_ab_spectrum_full / complete_logic / real_parse / couple_lift_n …）
```

## 状态

持续整理中。能验明的逐步公布；每条定理带坐标 + sha + 编译/实测证据。

## 应用与主工程

本仓库是「元语」基底（切=唯一原语=读法，三侧面投影）。主工程是**单纯的透明 AI 形式**——不是仿生，参数/权重/每一步可查、可追溯、可审计。

三层结构：
- **底层**：切（元语，切=读法=同频耦合）
- **中间**：多维二进制的递推结构（multidim-binary：六行定值公式+套壳嵌套+坐标存取；精度递推 θ→θ/2，每切一次状态 ×2，S(n)=2^n 多维二进制）
- **上层（现在）**：透明 AI（参数=神经元矩阵，每步可查，五态 K1 + 权重透明）
- **上层（未来目标）**：JEPA 的逆向工程（观测→底座逆解析，real_parse.py）

（不声称「真实脑/真实生命已实现」，340 口径：外部理论也不落地，我们是生成性结构精确解。不是仿生，是单纯的透明 AI + JEPA 逆向。）
