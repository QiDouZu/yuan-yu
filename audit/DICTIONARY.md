# 元语 → 标准数学：可辩护词典（v2）

> 规则：一个「元语」词只有在右边能写出标准定义、并且左边声称的定理能被右边证明时，才保留。写不出对应=比喻/撤回。

| 原口径 | 标准数学/物理对应 | 证据（Lean 文件::定理或说明） | v2 裁决 |
|---|---|---|---|
| 切＝读法 | 线性幂等 P:V→V, P²=P；带内积且正交时 V=im P⊕ker P 且保勾股 | `MutualReference2.projection_loss_pythagoras`；`MutualReference6.orthogonal_cut_loss_minimal`；`V2_ReDerivation.P_L/D_L/L_PD` | 保留为解释词典；不是唯一原语 |
| 切＝同频耦合＝创造频率不同＝观察者视角（五者同一） | 无标准定义；相位锁定的标准条件是 ω₁=ω₂（相位差恒定） | `MutualReference4.phase_lock_iff_same_frequency` 只涉及 ω、φ | 撤回等号，只保留相位锁定的标准命题 |
| 33→4＝两个点耦合成线 | 无；`Coupling` 里的 compose(t,t)=(t+t)/(1+t²) 是速度合成代入同值，且 (1,1) 代入选 F(1,1) 的同值技巧 | `RecursionCut.couple_example`（具体算例） | 撤回；不称「线」 |
| 五态 σ/R_s/A/θ/φ+K1 | 无标准的「五态」；σ 是三值枚举、θ 是角变量名、φ 是相位变量名、K1 是哈希锚；其余是工程记录字段 | `FiveState` 已 DEPRECATED；仅 `inductive TriState` 与 rfl | 撤回为定理；可保留为数据模式 |
| 两类错误：一类=高维投影/区间，二类=低维结构混用 | 统计学：第一类错误=原假设真而拒绝（弃真），第二类=原假设假而未拒绝（存伪）；需要样本空间、原假设、检验、损失函数 | `GapProof.interval_is_type1_error` 只是 E_n 算术递推；无统计模型 | 撤回对应；改写为「统计学定义」另立 |
| 补同频耦合回精确 | 对 (π,δ):ℚ²→ℚ×ℚ 有逆 L(a,d)=(a−d/2,a+d/2) | `CouplingLift.couple_reconstructs/couple_unique`；`V2_ReDerivation.L_PD` | 保留为二维线性双射 |
| 投影损失＝纠缠熵（丢 1 bit） | −½log½−½log½=log 2 与投影分解 ‖y‖²=‖Py‖²+‖y−Py‖² 无已知恒等；两者都出现 ln2 只是数值巧合 | `MutualReference5.bell_entanglement_entropy_eq_ln_two`、`MutualReference11.projection_loss_equals_entropy` | 撤回等式；两个标准事实保留 |
| 升维不丢 / 降维丢 | `lift x m = replicate m (x/m)`，`collapse = sum`：collapse∘lift=id；lift∘collapse≠id（有限反例） | `Projection.pi_L`、`Projection.L_pi_ne`；`AxesReference` | 保留为特定等分复制/求和，不称信息创造 |
| 每次切损失减半 E_n=θ0/2^(n+1) | 纯算术递推 E_{n+1}=E_n/2；非任意投影的普遍定理 | `DimBias.bias_gap_halves`；`V2_ReDerivation.E_succ/E_diff` | 保留为「若定义」的序列；撤回普适物理/统计含义 |
| 速度合成、半快度、Doppler | 狭义相对论标准：compose=tanh 加法、k=exp(artanh t) 为同态 | `MutualReference.tanh_add_real/compose_tanh/rapidity_additive/doppler_hom`；`MutualReference7.lorentz_boost_preserves_minkowski` | 保留为标准数学物理 |
| Born ‖z‖² 保乘＝Euler 四平方 | 四元数范数乘法同态 normSq(ab)=normSq(a)normSq(b) | `MutualReference.born_norm_mul`；`MutualReference12/15` | 保留为代数恒等式；不是 Born 测量公理 |
| 离散微积分 ∂²=0、Stokes | 任意维交替面同调复合零（Mathlib `d_squared`）；路径和望远镜；任意维格点散度定理 | `NcellHomology.ncell_d_squared`；`D2_Stokes.walk_stokes`；`LandGauss.sum_divg_eq_boundary` | 保留为标准离散数学 |
| 数论原理（base 可改） | 整除、模同类、进制位数、去掉 base 因子的核心 | `meta-computing/number_theory_principles.py` | 保留为工具函数；不是统一数论 |
| 透明仿生 AI（DNA 记忆/奇数核语义/进化学习） | 字典 + 进制位数 + 对 2 个权重的随机爬山 + 日志列表；目标 n mod 3 由数字和恒等决定 | `transparent_bio_ai_benchmark.py` | 降级为教学 toy；撤回产品化/真实 AI 宣称 |
| 与 OpenAI 算术张量几何互补（对偶/同构） | 无数值同态或结构保持映射的证明；OpenAI 结果在数论张量、adelic 位与超越性 | 原 `互补说明` 自认「非证明关系」 | 降级为待验类比（猜想），不列入定理 |

## 如何使用这张表

- 写 README、论文、对外摘要时，只用右栏能站住的词；
- 如果要用左栏的新词，先补一个标准定义与定理，否则只能出现在历史/猜测区；
- 撤回不等于删除记录：作废文件保留在 `legacy/` 或原路径但带 DEPRECATED 头。
