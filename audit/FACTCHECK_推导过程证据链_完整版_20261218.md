# 事实核查：《推导过程证据链_完整版_20261218.md》

> 核查对象：`meta-computing/推导过程证据链_完整版_20261218.md`（本地创建 2026-12-17 14:15:33；远端由提交 `0da86380` 加入）。
> 核查依据：本仓库 `audit/theorem_ledger.json`、`audit/PROCESS_CHAIN.md`、实际 Lean 源码；`Lean 4.36.0` 编译记录见 `audit/COMPILE.md`。
> 结论：**该文件不能作为过程证据链引用。** 它把「完整理论清单」的条号误当成 `MutualReferenceN` 的文件号，造成大面积错引；同时重复了若干未被 Lean/数学证明的越界等式。下文逐条列出。

## 1. 正确的 MR 映射（从 audit/theorem_ledger.json 读取）

| 文件 | 实际核心定理 |
|---|---|
| MutualReference.lean | tanh_add_real / compose_tanh / rapidity_additive / doppler_hom / born_norm_mul |
| MR2 | pythagoras_of_orthogonal / projection_loss_pythagoras / codiff_is_adjoint_of_diff |
| MR3 | tanh_half_eq_two_sigmoid_sub_one / order_param_sigmoid |
| MR4 | traveling_wave_is_coupled_standing_waves / phase_lock_iff_same_frequency 等 |
| MR5 | bell_entanglement_entropy_eq_ln_two |
| MR6 | orthogonal_cut_loss_minimal / orthogonal_cut_loss_ge_zero |
| MR7 | lorentz_boost_preserves_minkowski / rapidity_unit_hyperbola |
| MR8 | axis_cut_doubles / orthant_disjoint / orthant_covers |
| MR9 | chord_less_than_arc / chord_arc_gap_positive / axis_cut_doubles_lossless |
| MR10 | same_frequency_phase_lock / phase_drift_reaches_pi / phase_pi_is_opposite / freq_mismatch_drifts |
| MR11 | projection_loss_sum / projection_loss_halves / bell_entropy_ln_two / projection_loss_equals_entropy |
| MR12 | unit_quaternion_closed / unit_quaternion_conj / unit_quaternion_pow |
| MR13 | kl_lemma / kl_divergence_nonneg_two |
| MR14 | kl_pair / mutual_information_nonneg_2x2 |
| MR15 | conj_action_preserves_norm / conj_action_on_sphere / one_conj_action |
| MR16 | root_of_unity_orthogonality / root_of_unity_diagonal |
| MR17 | root_of_unity_norm_eq_one / root_of_unity_normSq_eq_one / unit_root_scaling_preserves_norm |
| MR18 | shift_becomes_phase / conv_scalar_kernel |
| MR19 | halving_log_duality / halving_becomes_log_add |
| MR20–MR35 | Collatz 奇偶/反称/单射/一步化简等初等引理（详见 PROCESS_CHAIN.md） |

**没有 MR36、MR37、MR38 文件。** `MutualReference` 系列共 35 个文件。

## 2. 逐处错引（按该文件行号）

| 该文件行 | 该文件的说法 | 实际对应 | 判定 |
|---|---|---|---|
| 26 | MR7 同频=切；MR4 锁相⟺同频、行波=驻波 | MR7 是 Lorentz 保 s²；同频/行波在 MR4 | MR7 错引 |
| 32 | MR11 轴切=2ⁿ；MR12 边数翻倍 | 轴切/2ⁿ 在 MR8；MR9 也有 axis_cut_doubles_lossless；MR11 是投影损失/熵；MR12 是四元数 | 错引 |
| 35 | MR12 弦<弧；MR9 垂直无损 vs 非垂直有损 | 弦<弧在 MR9；MR12 是四元数；正交投影最小损失在 MR6 | 错引 |
| 42 | MR13 同频误判漂移 π；MR10 二类错误 | 相位漂移在 MR10；MR13 是 KL 散度 | MR13 错引 |
| 50 | MR10 Lorentz 保 s²；MR1 速度合成；MR2 Doppler | Lorentz 在 MR7；速度合成/Doppler 在 base `MutualReference.lean`；MR2 是勾股/伴随 | 错引 |
| 59 | MR14 投影损失=纠缠熵；MR8 纠缠熵=ln2 | 相关数值恒等式在 MR11（projection_loss_equals_entropy、bell_entropy_ln_two）与 MR5（bell...）；MR14 是互信息；MR8 是卦限 | 错引 |
| 64-65 | MR3 Born；MR15 SU(2)≅四元数；MR18 SU(2)→SO(3) 2:1 | Born 范数在 base；单位四元数封闭/共轭在 MR12/MR15（只有共轭保范，**未证 2:1 覆盖/满射**）；MR18 是移位/卷积内核 | 错引+越界 |
| 67 | MR4 勾股；MR5 伴随 | 勾股/伴随在 MR2；MR4 是行波/锁相；MR5 是二点熵 | 错引 |
| 70 | MR19-21 DFT 三件套（正交/Parseval/卷积） | MR16/17/18 只有单位根正交、|ζ|=1、移位相位这些**内核**；没有完整 DFT 矩阵酉性/Parseval/卷积定理的 Lean 定理；MR19 是 log 对偶，MR20-21 是 Collatz | 越界 |
| 78 | MR22 减半↔log2；MR27 数论 1/2 次方 | 减半↔log2 在 MR19（halving_log_duality）；√x 的 log=½log x 在 MR24（sqrt_log_half）；MR22/27 是 Collatz 奇偶 | 错引 |
| 86 | MR23-38（16 个） | 实际 Collatz 系列是 MR20–MR35（共 16 个文件）；没有 MR36-38 | 编号越界 |
| 99 | 金级四定理：LandGauss、LandHeisenberg、LandNoether、LandHJ | 金级四文件是 **NcellHomology、LandGauss、LandHeisenberg、LandNoether**；LandHJ 在索引与台账中是银级 | 错列 |

## 3. 未被证明、却被写成结论的句子

1. **第 55–57 行「投影损失=纠缠熵（收口）」**：Lean 中 `projection_loss_sum` 是几何级数，`bell_entanglement_entropy_eq_ln_two` 是二点均匀分布熵 H=ln2，`projection_loss_equals_entropy` 只是 −ln(1/2)=ln2。三条都是真的，但**没有任何定理把投影损失的几何级数与量子纠缠熵建立函数关系**。把「都出现 ln2」叫「同一件事的两种读数」是类比，不是证明。
2. **第 75–79 行「数论三个 1/2：临界线 σ=1/2、素数误差 O(√x)、θ 提升链 m~√X，全部=我们的减半」**：Lean 中只有 `Real.log_sqrt` 的代数恒等式（MR24）与 log2 的离散对偶（MR19）。没有临界线、素数误差、θ 提升的定理；黎曼猜想/黎曼 θ 相关文件是猜想/骨架，不是证明。
3. **第 83–87 行「冰雹 3n+1 = 数论耦合形式…偶数不存在（奇数核）…」**：Collatz 文件只有初等模运算/单射/一步化简/1-4-2 循环等引理（见 MR20–MR35）；没有证明 Collatz 对所有 n 收敛，也没有「偶数不存在」这一说法（n=2、4 等偶数显然存在）。这是把命名当结构。
4. **第 91–93 行「黎曼 θ 提升=同构」**：仓库只有一份黎曼猜想/对照文档，没有 Lean 定理，也没有给出结构保持映射；不能称同构。OpenAI 算术张量几何的「互补（对偶）」也一样：原文档自己写的是「结构对照，不是证明关系」。
5. **第 104–105 行「35 互指 + 4 金级 Lean 证明（exit 0），全程…不造词」**：35 个 MR 文件与 4 个金文件确实都存在且本地编译通过；但其中大量是初等算术/标准恒等式（详见 `audit/PROCESS_CHAIN.md`），不能据此说「全程统一推导」。`不造词` 与仓库里五态、同频耦合、内嵌形式等自定义命名矛盾；本审计已将这些词按标准数学重命名或降级。

## 4. 正确处理

- 保留该文件作为历史/反例（已在文件头加审计横幅）；
- **有效过程证据链以 `audit/PROCESS_CHAIN.md` 与 `audit/process_chain.json` 为准**；
- 引用 Lean 定理时用完整文件名与真实 theorem 名（如 `MutualReference7.lorentz_boost_preserves_minkowski`），不用 MR 编号简称；
- 任何「=」「同构」「互补」「唯一」都要有一个可检查的定义或映射；否则写「类比/猜想」。
