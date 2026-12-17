# 定理审计必须带假设背景与原理（纠正只看结论的错误）

> 2026-12-18 · 阿余批评：看定理不能只看结果，必须看假设背景和原理。接受。本文建立“假设—模型—原理—结论—适用域—失效条件”的审计格式，并对关键定理逐条示范。

## 0. 我的错误

我之前把 Lean 定理名/外部文献名当作“锚点”，只看结论/类型，没有系统写出每个定理依赖的假设、模型、原理与适用域。结果：
- 把条件定理（Hilbert 空间、惯性系、线性相位振子、QFT 真空）说成元语普遍结论；
- 把外部猜想（ER=EPR、RT、Jacobson）与外部标准定理（Lorentz、Unruh、Landauer）混在一个“权威”栏；
- 把“Lean 编译通过”误当成“物理/观察论命题成立”。
**纠正原则：每条定理必须记录 A（假设/模型）+ P（原理/公理）+ C（结论）+ D（适用域/失效条件）。Lean 的 type 只暴露了一部分假设，注释/文档中的命名不是假设。**

## 1. 审计模板

每条记：
1. **来源与名称**（文件::定理；外部文献）；
2. **模型/空间**（例如实 Hilbert 空间、ℚ²、1+1 闵氏、线性相位振子、有限格点、QFT 真空）；
3. **假设/公理**（完备性、子空间闭/投影存在、惯性、频率常数、正质量、温度、边界条件…）；
4. **原理/推导机制**（内积/Pythagoras、群同态、三角恒等、归纳、热力学/统计、QFT 模…）；
5. **结论**（只写条件命题）；
6. **适用域与失效条件**（反例/边界：x_i=0、非惯性、曲率、开放系统、有限温度…）；
7. **未证/待验**（不能由该定理推出的更强命题）。

## 2. 关键 Lean 定理的假设背景（逐条）

### 2.1 正交投影族

| 定理 | 模型/假设 | 原理 | 结论 | 失效/边界 |
|---|---|---|---|---|
| MR2 `projection_loss_pythagoras` | 实 Hilbert 空间 E（NormedAddCommGroup+InnerProductSpace ℝ+CompleteSpace）；K 是 Submodule 且有 `[K.HasOrthogonalProjection]`；y∈E | 正交投影 Py：y−Py⊥K；Pythagoras ‖u+v‖²=‖u‖²+‖v‖²（inner=0） | ‖y‖²=‖Py‖²+‖y−Py‖² | 无完备性/无正交投影存在时不能套；这是 Hilbert 空间定理，不是 N 维/ℚ² 特例的普遍化；不给“损失=熵” |
| MR6 `orthogonal_cut_loss_minimal` | 实内积空间 E；U≤E 有 `[U.HasOrthogonalProjection]`；y∈E，x∈U | starProjection_minimal：Py 是到 U 的最小距离点 | ‖y−Py‖≤‖y−x‖ | 只对正交投影；非正交/斜投影不满足；不是“所有切=无损” |
| V3 `diagProj_*` | ℚ²，标准点积，P(x,y)=((x+y)/2,(x+y)/2) | 代数展开/环恒等 | P²=P、残差⊥像、勾股 | 仅 ℚ² 该公式；未形式化一般 Hilbert 投影；不涉及熵/时间 |
| V3 `skewProj_*` | ℚ²，Q(x,y)=(x+2y,0) | 计算 | Q²=Q；Q 非正交；‖Q(0,1)‖²=4>1 | 仅具体反例；一般斜投影范数>1 的通用版未在 Lean 写 |
| MR8 `orthant_*` | ℝ^n 坐标轴、开卦限 O_s、x_i≠0（覆盖） | 符号向量计数、反证、符号覆盖 | 2ⁿ 个开卦限两两不交、一般位置覆盖 | 边界 x_i=0 不属于开卦限；“并成球”不成立 |

### 2.2 相位/频率族

| 定理 | 模型/假设 | 原理 | 结论 | 失效/边界 |
|---|---|---|---|---|
| MR4 `phase_lock_iff_same_frequency` | θ_i(t)=ω_i t+φ_i，实 t，ω,φ∈ℝ；无耦合/无噪声 | 线性函数恒等 | 对所有 t 相位差恒为 φ₁−φ₂ ⇔ ω₁=ω₂ | 自由线性相位振子；非线性/噪声/耦合系统需另证；不定义观测者自身项 |
| MR10 `phase_drift_reaches_pi` | 同上，假设 ω₁≠ω₂；实数 t 可任意取值 | 一元一次方程解 | 存在 t 使相位差=π | 只是数学存在；不表示物理系统必能等那么久/不被破坏；“二类错误”是命名解释，不是 Lean 假设 |
| V4 `wave_boost_preserves_dispersion` | 1+1 维平直闵氏；rapidity u∈ℝ；boost 定义 ω′=cosh u·ω−sinh u·k, k′=−sinh u·ω+cosh u·k；实 ω,k | Real.cosh_sq_sub_sinh_sq；ring | ω′²−k′²=ω²−k² | 只 1+1 维；未 3+1；不涉及观测者/量子真空/曲率 |
| V4 `lightlike_doppler_exp` | 同上，k=ω（c=1，光速/无质量） | Real.cosh_sub_sinh | ω′=ω e^{−u} | 只惯性 boost；不是引力红移；不定义 ω_self |
| MR1 `compose_tanh`/`doppler_hom` | 实 rapidity u,v；|t|,|s|<1 时 exp/artanh；Quaternion ℚ normSq | 实 sinh/cosh/exp 加法；Map mul | 速度合成=tanh 加法；Doppler=exp 同态；normSq(ab)=normSq(a)normSq(b) | 标准运动学；不证明“任意耦合=引力”；不定义观察者自项 |

### 2.3 其他重要 Lean

| 定理 | 假设背景 | 结论 | 不能推出 |
|---|---|---|---|
| MR7 `lorentz_boost_preserves_minkowski` | 1+1 维平直闵氏，rapidity u∈ℝ，boost 定义；实 t,x | s²=t²−x² 不变 | 3+1 维/曲率/GR EFE；非惯性/Unruh |
| MR5 `bell_entanglement_entropy_eq_ln_two` | 只是实数表达式 −(½ln½+½ln½)=ln2 | 算术恒等式 | 没有定义密度矩阵/偏迹/量子公理；“Bell 熵”只是命名 |
| MR13 `kl_divergence_nonneg_two` | 两点分布 p,q>0，p1+p2=q1+q2=1；实数 log 不等式 | D(p‖q)≥0 | 不推出“一类/二类错误=纠缠熵=投影损失”；不涉及物理 |
| LandGauss `sum_divg_eq_boundary` | 有限 d 维长方体格点，F:(Fin d→ℕ)→ℤ，有限和；d,N 任意有限 | Σ_cells divg F=boundary F | 离散格点恒等式；不代表连续 Gauss/GR |
| NcellHomology `ncell_d_squared` | SimplicialObject (ModuleCat ℚ)（Mathlib 交替面映射）；n∈ℕ | AlternatingFaceMapComplex d_{n+1}∘d_n=0 | 只抽象链复形；不推出“切=唯一原语” |
| LandHeisenberg `lagrange_identity`/`cauchy_schwarz` | 有限和 ∑ over Fin n，ℝ/ℚ 内积 | Lagrange 恒等式；C-S 不等式 | 标准不等式；不推出物理熵/引力 |
| LandNoether `poisson_Q_H_zero` | MvPolynomial (Fin 4) ℚ；形式偏导 pderiv；Q,H 定义为多项式 | PB Q(H) =0 | 只形式多项式代数；不是量子算符/Noether 定理的 QFT 版 |
| LandHJ `dSdt_eq_neg_p_sq` | 一维自由粒子 S=m(q−q0)²/(2t)，t≠0,m≠0 的实数表达式 | ∂S/∂t=−p²/(2m) | 只自由粒子 toy；不推 GR/量子 |

## 3. 外部权威的假设背景/原理/结论（不能只记名字）

| 外部结果 | 必须连同的假设/模型 | 结论/原理 | 不能推出 |
|---|---|---|---|
| Landauer 1961 | 计算过程/擦除操作；热力学平衡、温度 T、信息 bit 可区分；物理实现 | 擦除 1 bit 至少耗散 kBT ln2 | 不是“熵=能量”的普遍等式；不涉及引力/一/二类错误 |
| Unruh 1976 | QFT on Minkowski，均匀加速观测者（Rindler）、场模、真空选择；观测者探测 | 加速观测者见热谱 T=aℏ/(2π c kB) | 不是经典狭义/广义 GR 的“换坐标系”；不是有限维正交投影；不等于“投影=误差” |
| Ryu–Takayanagi 2006 | AdS/CFT 对偶、全息 CFT、极小曲面、大 N/半经典近似；边界 CFT 区域 A | 提案 S_A=Area(γ_A)/(4G_N) | 不是普通 QFT/任意时空定理；不证“投影损失=熵” |
| Maldacena–Susskind 2013 | 量子引力/全息，两个黑洞/ER 桥/最大纠缠；猜想 | 建议 ER=EPR（更一般纠缠态） | 不是定理；不证“引力=连接=一次切分” |
| Jacobson 2016 | 半经典 Einstein 方程；局域测地小球的真空纠缠熵；固定体积最大/驻值；共形场一阶变分；非共形需 conjecture | 条件性联系熵平衡与 Einstein 方程 | 不是“任何时空=熵/投影”；非普适 |
| Van Raamsdonk 2010 | 量子引力/全息论证；分离区域使时空拉开发散 | 论证性（we argue） | 不是已证定理 |
| Kuramoto/Strogatz/Pikovsky | 耦合相位振子模型（极限环、弱耦合/相位约化），线性相位方程 | 同步/锁相的条件 | 不是任意“切”的普遍动力学；不定义观察者自身项 |
| Einstein 1905/Millikan 1916 | 光量子假说、金属/逸出功、实验条件 | 光电 Kmax=hν−W；阈值 ν0=W/h | 不是引力/熵；不能直接拼等式 |
| Lee–Yang 1956/Wu 1957 | 弱相互作用、β 衰变、极化 Co-60 等实验条件 | 弱作用中宇称破坏（V−A，最大破坏） | 不是“极小不守恒”；不是引力 P 破缺 |
| 广义相对论（Wald） | Lorentz 流形、Levi-Civita 连接、度规动态、EFE、物质满足能量条件 | 局部惯性/曲率/时空几何 | 标准 GR 不含“频率切分=时空”、不含“引力=信息交换”定理 |

## 4. 结论（这也是回答“只看结果怎么严谨”）

**不能只看结果。** 一条形式化定理的严谨性 = **假设/模型 + 原理/公理 + 演绎 + 结论 + 适用域/失效条件** 完整写出；Lean type 只把假设写成参数，文档注释/名称不构成假设。对元语框架：
- 目前能严格说的是：**在明确模型/假设下**，MR2/MR6/MR8/MR7/MR1/MR4/MR10/V2/V3/V4 等条件命题成立；
- 不能把它们脱离假设写成“切=唯一原语”“二类错误→一类错误”“投影损失=纠缠熵”“一次耦合=引力”；
- 外部权威也必须读其原文的 model/assumptions（上面表已列）；权威不是结论孤岛，不能只拿名字。
下一步审计应从“定理清单”改为“带假设的证据卡”，任何未写清假设的条目不得进入结论。
