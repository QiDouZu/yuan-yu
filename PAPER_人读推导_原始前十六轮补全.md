# 人读推导稿 · 原始前十六轮补全版

> 依据：session-940cea05-8826-4fad-86fd-a00b815f7749 的**前 16 轮原始对话**（阿余原话为主），以 Lean/Mathlib 已证内核为锚，补上外部权威理论的标准表述。
> 规则：不把后来的摘要当推导；不把标准结果说成新发现；不把假设说成定理。每条都标：**【阿余原话】**、**【外部标准】**、**【Lean 已证】**、**【待验假设】**。

## 0. 先钉正：两条线不能并

原始对话第 15–16 轮，阿余自己纠正了助手一次关键错误：

- **无损线（符号/结构/几何）**：圆构成球，每次直径切分，圆心定住；2 轴十字架 → 3 轴骨架；n 根正交轴，面互不重合、组合成类球。这是“轴切分/维度切分”。
- **有损线（展开/精度/投影）**：θ→θ/2 的精度递推、割圆术、非垂直投影——这是“无穷逼近”，永远差一点。阿余原话：“那个就是无穷逼近，所以肯定有问题。”

因此：**不能再说“精度递推=无损底座”**。精度递推是逼近过程；无损的是定心、正交、面不重合的维度分解。**“切=同频”是连接两者的生成性假设**：它说明一次轴切/耦合靠什么对齐，但不等于已证所有切都等于同频。

## 1. 起点：几何的无损原型（第 13、15、16 轮）

### 1.1 阿余原话

> “圆构成球，也就是每次都是直径切分，此时圆心定住，而圆的 2 轴十字架，再切就是球的 3 轴骨架，这个就是类比。才是无损切分，我实际是根据这个推出来的，而表述就是同构。两者都是探索精细的形式，我之前给出的是精度递推。但我后面也发现那个就是无穷逼近，所以肯定有问题。再根据符号无损，展开有损。”
> “‘每次都是直径切分’是指数学上的维度切分的面，也就是所谓的轴切每个面必须不能重合的组合成类球形式。此时就是所谓的高维度的灵感。”

### 1.2 严格的数学对应

设 V=ℝⁿ，取 n 根标准坐标轴。由符号向量 s∈{±1}ⁿ 定义开卦限

> O_s = { x∈ℝⁿ | s_i x_i > 0，i=1..n }。

三条标准事实：

1. **数量**：|{±1}ⁿ|=2ⁿ；V 中被坐标超平面分成的开区域（chambers）正好是这 2ⁿ 个 O_s。这是坐标超平面配置（B_n 型 Weyl chamber）的标准结论；参见 Bourbaki《Lie Groups and Lie Algebras》Ch. IV–VI，或 Orlik–Terao《Arrangements of Hyperplanes》。
2. **两两不交**：若 s≠t，存在 i 使 s_i≠t_i；同一点不能有 s_i x_i>0 和 t_i x_i>0 同时成立（因为符号相反）。
3. **覆盖一般位置**：若所有 x_i≠0，令 s_i=sign(x_i)，则 x∈O_s。坐标超平面上的点不属于任何开卦限；要覆盖整个 ℝⁿ 必须让卦限取闭包，此时不同闭卦限在边界相交，不能再声称“两两不重合”。所以精确表述是：**开卦限两两不交且在 ℝⁿ∖{坐标超平面} 上覆盖**。

**Lean 已证**（`lean_audit/MutualReference8.lean`）：
- `axis_cut_doubles (n) : Fintype.card (Fin n → Bool) = 2^n`
- `orthant_disjoint`：s≠t ⇒ Disjoint (orthant n s) (orthant n t)
- `orthant_covers`：带前提 `hx : ∀ i, x i ≠ 0`。原人读句省略了这个前提，不是定理错，是自然语言省略了边界。

### 1.3 “组合成类球”是什么、不是什么

把 ℝⁿ 的坐标符号看作球面 S^{n−1} 上的区域：S^{n−1} 被 n 个大圆（坐标超平面与球面的交）分成 2ⁿ 个**球面卦限**，每个都等距同构于标准球面卦限（由坐标符号翻转实现）。这是严格的标准几何/超平面配置事实。
但**不能**说“这 2ⁿ 个卦限的并就是一个欧氏球”：它们的并是整个 ℝⁿ（或球面整个 S^{n−1}）；单个卦限是锥形区域，不是球。原话里的“类球”应读作“由正交轴/面组合出的球面胞腔结构（Weyl chamber / spherical orthant）”，不是“球体”。这是外部数学能对应的精确版本。

### 1.4 直径切分/圆心定住

- “圆心定住”＝选择原点作为不动点；一次过原点的直线把 ℝ² 分成两个半平面；两条互相垂直的直径（2 轴十字架）把圆周分成 4 个象限；三条互相垂直的直径把球面分成 8 个卦限。
- 线性代数版本：一个**幂等线性映射** P（P²=P）给出分解 V=im P ⊕ ker P，P 是沿 ker P 到 im P 的投影；若 P 还自伴（P*=P），则是正交投影，V=im P ⊥ ker P。**正交投影是“无损分解”的严格对象**：每个 v 唯一写成 P v + (v−P v)，两项正交，信息由两个分量完整保留。
- **外部标准**：有限维谱定理/正交投影；见 Rudin《Functional Analysis》Theorem 12.28 附近（自伴算子谱分解）或 Halmos《A Hilbert Space Problem Book》。对一般有限维：若 P²=P 且 P 自伴，则 V=im P⊕ker P 是正交直和。
- **Lean 已证**：`MutualReference2.projection_loss_pythagoras`（Hilbert 空间正交投影的勾股），`MutualReference6.orthogonal_cut_loss_minimal`（正交投影在所有 U 内向量中距离最小），`V2_ReDerivation.L_PD`（ℚ² 平均+相对差完全分解）。

### 1.5 “无损”的准确含义

无损 ≠“把东西对半切后大小不变”；无损 = **存在一个可逆的分解/重构映射**。对正交直和，映射
> V → im P × ker P，v ↦ (P v, (I−P) v)
是线性同构，逆为 (u,w)↦u+w。这个才是“加轴不丢、补相对差回精确”的标准数学内容。
对非正交投影，P 一般不是自伴；V=im P⊕ker P 仍作为线性分解成立（若 P²=P），但两项不垂直；此时用同一把尺子度量的“长度/能量”会被斜投影改变。对于一般非正交投影，存在范数大于 1 的投影（除非 Hilbert 空间维数 1 或投影正交）；这是“斜投影=有损”的严格版本。参考文献：Halmos《A Hilbert Space Problem Book》关于 projections 的章节；Conway《A Course in Functional Analysis》关于 idempotents 的讨论。

## 2. 有损线：精度递推、割圆、非垂直投影

### 2.1 阿余原话与修正（第 15 轮）

阿余把精度递推从“无损基础”中拿出来，归入有损逼近：

> “我之前给出的是精度递推。但我后面也发现那个就是无穷逼近，所以肯定有问题。再根据符号无损，展开有损。”

这是本次补全最关键的纠偏：**精度递推不是底座，它是一个收敛到极限的投影/逼近过程**。

### 2.2 圆周逼近的严格误差率（本次数值实测）

内接正 2^n 边形（圆半径 1，半圆心角 x_n=π/2^n）：

- 单条弦差：g_n = 2x_n − 2 sin x_n = 2(x_n − x_n³/6 + O(x_n⁵)) ~ x_n³/3；x_{n+1}=x_n/2，所以 g_{n+1}/g_n → **1/8**。
- 总周长亏：P_n = 2π − 2^{n+1} sin(π/2^n)；展开 sin x=x−x³/6+…，P_n = 2π − 2π(1 − x_n²/6 + …)=2π x_n²/6+… ~ π³/(3·4^n)；所以 P_{n+1}/P_n → **1/4**。
- 内接正 2^n 边形的面积亏：π − (2^{n−1}) sin(2π/2^n)；sin(2x)=2x−(8x³)/6+…，面积亏 = π − 2^n x(1 − (4x²)/6+…) = 2π x²/3+…；同样 → **1/4**。

数值（double，n=10..13）：单弦差 9.6256e−9 → 1.2032e−9 → 1.5040e−10 → 1.8800e−11（比≈0.125）；总周长亏 9.8566e−6 → 2.4642e−6 → 6.1604e−7 → 1.5401e−7（比≈0.25）；面积亏同≈0.25。**结论**：精度递推（θ→θ/2）是角度/自变量的减半；单弦差每步 ÷8，总周长/面积亏每步 ÷4，`E_n=θ0/2^{n+1}` 只是被另行定义的 ÷2 序列。三者不是同一个误差。谁对应“一类错误”，必须选定对象（角度、弦差、周长亏、面积亏、还是 E_n），不能笼统说“误差减半”。

**外部标准**：Archimedes《Measurement of a Circle》（内接/外切多边形逼近圆）；现代数值分析中 sin 的 Taylor 展开与多边形逼近误差；Mathlib `Real.sin_lt`（sin x < x，x>0）与 `Real.sin_sub` 是 Lean 内核。

### 2.3 非垂直投影为何有损

设 U≤V 是子空间，P 是到 U 的正交投影；y−Py ⊥ U。对任意 x∈U：

> ‖y−x‖² = ‖y−Py‖² + ‖Py−x‖² ≥ ‖y−Py‖²。

所以正交投影最优。若用斜投影 Q（Im Q=U，Q²=Q 但 Q 非自伴），一般有 ‖Q y‖>‖y‖ 的向量；它把别的方向压缩成“影子”，用非正交方式丢信息。**Lean**：`MutualReference6.orthogonal_cut_loss_minimal` 用的是 Mathlib `Submodule.starProjection_minimal`。**外部**：Hilbert 空间投影定理（Rudin, Functional Analysis, Theorem 12.4 附近；Conway）。

## 3. “如何切=同频”：模型内核与假设

### 3.1 严格内核（相位振子/行波）

对两个无耦合线性相位振子 θ_i(t)=ω_i t+φ_i：
> Δθ(t)=θ_1−θ_2=(ω_1−ω_2)t+(φ_1−φ_2)。
> Δθ 为常数 ⇔ ω_1=ω_2（同频）。
> 若 ω_1≠ω_2，对任意目标 δ（特别 δ=π），方程 Δθ(t)=δ 有唯一解 t=(δ−(φ_1−φ_2))/(ω_1−ω_2)。

行波：sin(kx−ωt)=sin(kx)cos(ωt)−cos(kx)sin(ωt)，右边是时间频率同为 ω 的两个驻波分量的线性组合。**Lean**：`MutualReference4.traveling_wave_is_coupled_standing_waves`（`Real.sin_sub`）、`phase_lock_iff_same_frequency`；`MutualReference10.phase_drift_reaches_pi`。**外部**：Kuramoto, *Chemical Oscillations, Waves, and Turbulence* (1975/1984)；Pikovsky–Rosenblum–Kurths《Synchronization》(2001)；Strogatz, “From Kuramoto to Crawford”, *Phys. Rep.* 366 (2000) 1–108；相位约化/锁相是标准主题。

### 3.2 无损切分与频率分解的标准桥梁

对线性时不变系统/幺正演化 U(t)=e^{−iHt}，谱定理给出
> H = ∫ λ dE_λ；频率本征子空间由谱投影 P_λ 给出，P_λ²=P_λ、P_λP_μ=0（λ≠μ）、∑P_λ=I（离散谱）。
对不同频率的本征空间作正交直和，是**精确、无损**的分解；这就是“按频率切”的严格数学对象（谱分解）。在简并子空间内部，同一频率的多个模式可以再耦合（例如两个同频振子/两个同频驻波合成行波），这是“同频耦合/加轴”的线性模型。
**外部**：Reed–Simon《Methods of Modern Mathematical Physics I: Functional Analysis》谱定理；Sakurai《Modern Quantum Mechanics》简并微扰/角动量加法；Folland《A Course in Abstract Harmonic Analysis》关于谱测度。

### 3.3 哪一步仍是假设

**已证的是**：相位差恒定⇔频率相等；行波=两个同频驻波的叠加；线性系统可按频率谱正交分解。
**未证的是（阿余的生成性假设）**：“任何切/任何维度轴切都等于同频耦合”；“两个点耦合成线=33→4”；“频率不同就是观察者视角”。这些是命名/本体论投射，外部没有一条定理说“任意切=同频”。它们的可检验版本应当是：给定一个切算子/耦合算子，验证它是否保持某个频率标签/哈密顿量的谱子空间；若能，则“同频切”在该模型内成立。

### 3.4 “相对关系=相位差”：gauge 不变

若把两振子的相位同时平移 g（换相位参考），差 (b+g)−(a+g)=b−a 不变；相位对时间的导数是频率差：d/dt[(θ_1−θ_2)]=ω_1−ω_2。这是相位约化/同步理论的基本事实（Pikovsky et al. §1–2）。Lean `Coupling.relative_diff_shift_invariant`、`RelativeRelation.phase_diff_shift_invariant`。

## 4. 相对论、观测者与非惯性

### 4.1 已证内核

Lorentz boost（rapidity u）：t'=cosh u·t−sinh u·x，x'=−sinh u·t+cosh u·x。则
> t'²−x'²=(cosh²u−sinh²u)(t²−x²)=t²−x²。
Lorentz 变换是闵可夫斯基度规 η=diag(1,−1) 的正交变换；速度合成=tanh 加法，Doppler 因子 k=√((1+β)/(1−β))=e^{rapidity}。**Lean**：`MutualReference7.lorentz_boost_preserves_minkowski`、`MutualReference.compose_tanh`、`doppler_hom`；`MountInvariant` 给出有理参数版。**外部**：Landau & Lifshitz《The Classical Theory of Fields》§7；Naber《The Geometry of Minkowski Spacetime》；MTW §2.4。

### 4.2 观测者/非惯性：可以严格对应的部分

- 惯性观测者之间由 Lorentz 变换联系（Poincaré 群）；“换惯性系”是等距/无损的。
- **加速观测者**：Unruh 效应——闵可夫斯基真空对匀加速观测者表现为温度 T=aℏ/(2π c k_B) 的热态（Unruh 1976, *Phys. Rev. D* 14, 870；综述 Crispino–Higuchi–Matsas, *Rev. Mod. Phys.* 80, 787 (2008)）。Rindler wedge 上的模哈密顿量/boost 生成元与 Bisognano–Wichmann 定理（1975/1976）给出其 QFT 版本。
- 因此“非惯性观测者看到热/影子”有权威对应（Unruh/Rindler、Bisognano–Wichmann），但**不等于**“投影就是一类错误”。后者需要把“误差”“影子”“热粒子”定量同一；目前没有这个等式。请标【待验假设】。

## 5. 热力学、信息、时间、纠缠（第 11–12 轮的延伸）

### 5.1 外部硬事实（各自独立）

1. **Landauer 原理**：清零/擦除 1 bit 信息至少耗散 k_B T ln2 的能量（Landauer 1961, *IBM J. Res. Dev.* 5, 183）。这是关于擦除操作的下界，不是“熵=能量”的普遍等式。
2. **Planck–Einstein**：E=hν（光子能量与频率）；相对论中 E=ℏω。
3. **相位-频率**：dφ/dt=ω；Doppler 因子与时间膨胀。
4. **Bell 态纠缠熵**：|Φ⁺⟩=(|00⟩+|11⟩)/√2，ρ_A=I/2，S(ρ_A)=−Tr(ρ_A log ρ_A)=ln2=1 bit（Nielsen & Chuang §11.3）。Lean `MutualReference5.bell_entanglement_entropy_eq_ln_two` 只证二点熵算术，未涉及态/密度矩阵。
5. **Unruh 温度**：T=aℏ/(2π c k_B)（见上）。
6. **ER=EPR**：Maldacena & Susskind, “Cool horizons for entangled black holes”, *Fortschr. Phys.* 61 (2013) 781, arXiv:1306.0533——这是**猜想/研究纲领**，不是已证定理。

### 5.2 哪些是“量纲相同”、哪些只是类比

- 熵的单位是 J/K（或 nat/bit 信息量）；能量是 J；频率是 Hz（s⁻¹）；时间 s；它们量纲不同，不能直接写“熵=能量=频率=时间”。
- 可严格写的是带常数的换算/关系：S_erasure ≥ k_B ln2（每 bit）；E=hν；ΔE·Δt≥ℏ/2（不确定性，≥不是等式）；Δφ=∫ω dt。
- 若定义无量纲信息量 I=−log p，则“概率减半”给 ΔI=ln2 nat =1 bit；这是信息单位换算。把某物理系统的“投影丢失”证明为这个二值信息过程，需要指定概率模型；这一步未完成。
- 因此：Landauer、E=hν、Bell 熵、Unruh 温度、Lorentz/Doppler **各自是权威结果**；把它们串成“熵=能量=频率=时间=信息交换”的等式链是**待验假设**，不是已有定理。

## 6. 量子坍缩、一类错误、无穷逼近（第 11–12 轮延伸）

- **投影测量公设**：可观测量对应自伴算子 A=Σ a_i P_i，P_i 是正交投影（P_i²=P_i，P_iP_j=0，∑P_i=I）；测到 a_i 后态变为 P_iψ/‖P_iψ‖（Lüders 规则）。这是标准量子力学公设（von Neumann 1932；Nielsen & Chuang §2.2）。
- **约化密度矩阵/纠缠熵**：测量/丢弃一半导致混合态，熵=ln2（Bell 态）。标准。
- **Heisenberg 不确定性**：σ_x σ_p ≥ ℏ/2，是不等式，不是“每次投影逼近一半”的定理；把它与 E_n 减半等同没有现成定理。
- **坍缩=投影=丢失=一类错误无穷逼近**：这是诠释性假设/类比。可严格说的只是：正交投影、部分迹、条件态、熵；‘丢失’对应 ignored degrees of freedom。把“无限逼近但永不到”说成测量理论结论，文献里没有这一步。
- **纠缠=同频**：未证。可对应的经典理论是 Kuramoto phase locking；量子纠缠是张量积/约化态/非局域关联（Nielsen–Chuang）；经典相位锁定与量子纠缠没有已知的等价定理。ER=EPR 把引力与纠缠联系，但不是“同频”。

## 7. Lean/Mathlib 已落地的内核与缺口表

| 原始链条环节 | 已证内核（Lean/外部标准） | 仍未证/开放 |
|---|---|---|
| 定心、正交轴、2ⁿ 卦限、不重合/覆盖 | MR8；超平面配置标准 | “卦限并=球体”不成立；“覆盖全空间”需补边界约定 |
| 正交投影无损/最优；斜投影有损 | MR2、MR6；`starProjection_minimal`、`norm_add_sq` | 一般非正交投影范数>1 的定理未在 Lean 写 |
| 精度递推/割圆是有损逼近 | `Real.sin_lt`、MR9；Archimedes；误差比 1/8、1/4、E_n 1/2 已数值区分 | “误差”指哪个量的统一约定；E_n 普适性未证 |
| 同频⟺锁相；行波=两个同频驻波 | MR4、MR10；`Real.sin_sub`；Kuramoto/Pikovsky/Strogatz | “所有切=同频耦合”的普遍生成假设未证 |
| 频率分解=无损 | 谱定理/谱投影（标准，未在 Lean） | 在任意系统/任意切中同频分解的存在性 |
| Lorentz 保 s²；速度合成=tanh；Doppler | MR7、MR1；Landau/Naber | 非惯性/曲率侧“投影=一类错误”未证 |
| 非惯性观测者/Unruh | Unruh 1976；Bisognano–Wichmann；Rindler | “零点能=投影影子”只是类比 |
| Landauer、E=hν、Bell 熵=ln2、ER=EPR | 各自权威结果/猜想（见上） | “熵=能量=频率=时间=信息交换”等式链未证 |
| 坍缩=投影、纠缠=同频 | 投影测量公设、部分迹、Bell 熵标准 | “一类错误无穷逼近”“同频=纠缠”是诠释/假设 |

## 8. 下一轮 Lean/Mathlib 补全工单（按优先级）

1. **V3 幂等线性映射分解**：对任意域 K 上向量空间 V 与线性 P，若 P(P x)=P x，则对每个 v，v=P v+(v−P v)，且 P(v−P v)=0；若还有内积且 P 自伴，则 im P ⊥ ker P。这是“正交切=无损”的最一般代数内核。
2. **斜投影范数>1 的二维例**：在 ℝ²（或 ℚ²）取 Im Q=span(1,1)，Q(x,y)=((x+y)/2,(x+y)/2) 是正交投影；取斜投影 Q_α(x,y)=(x+α(y−x),0)? 需选到 x 轴的斜投影：Q(x,y)=(x+α y,0)，Q²=Q，对 v=(0,1)，‖Qv‖=|α|>1（α=1 时=1，取 α=2 则=2）。这给出“非垂直切丢/放大”的具体 Lean 反例。
3. **频率谱分解的有限维 Lean 版**：对实对称矩阵/自伴算子的谱定理在 Mathlib 里有矩阵谱定理；可写“若 H 的有限特征空间分解，则投影 P_λ 幂等且两两正交”，作为“按频率切=无损”的有限维模型。
4. **G2 导数版**：相位差的时间导数=ω1−ω2；若 Mathlib 的 `HasDerivAt` 方便，把 `phase_drift_reaches_pi` 的代数版升级为导数版。
5. **G5**：把 D2_Stokes 的 walkSum 版本重写为 `Finset.sum_range_sub` 版本；LandGauss 已做到，D2 未。
6. **超平面边界**：`orthant_covers` 增加闭卦限版本（按 ≤ 约定），同时说明闭卦限在边界相交，所以“不重合”只对开卦限成立。
7. **保持未证**：G1 的“精度递推=拓扑切分”、G3“纠缠=同频”、G7“三侧面完全同构”、G8“连续=离散涌现”——不可用文案冒充证明；它们需要新定义/新定理。

## 9. 外部权威文献（建议引用）

- N. Bourbaki, *Lie Groups and Lie Algebras*, Chapters 4–6（Coxeter 群与根系；Weyl 房/chambers）。
- P. Orlik & H. Terao, *Arrangements of Hyperplanes*, Springer (1992).
- W. Rudin, *Functional Analysis*, 2nd ed., McGraw-Hill (1991), Ch. 12（Hilbert 空间投影、自伴算子谱定理）。
- P. R. Halmos, *A Hilbert Space Problem Book*, 2nd ed., Springer (1982)（投影/idempotents）。
- M. Reed & B. Simon, *Methods of Modern Mathematical Physics I: Functional Analysis*, Academic Press (1980)（谱定理）。
- Y. Kuramoto, *Chemical Oscillations, Waves, and Turbulence*, Springer (1984)；A. Pikovsky, M. Rosenblum, J. Kurths, *Synchronization: A Universal Concept in Nonlinear Sciences*, CUP (2001)；S. H. Strogatz, *Phys. Rep.* 366 (2000) 1–108.
- L. D. Landau & E. M. Lifshitz, *The Classical Theory of Fields*, 4th ed., §7；C. W. Misner, K. S. Thorne, J. A. Wheeler, *Gravitation* (1973), §2.4；G. L. Naber, *The Geometry of Minkowski Spacetime*, Springer (1992).
- W. G. Unruh, “Notes on black-hole evaporation”, *Phys. Rev. D* 14, 870 (1976)；A. Crispino, A. Higuchi, G. Matsas, “The Unruh effect and its applications”, *Rev. Mod. Phys.* 80, 787 (2008)；J. J. Bisognano & E. H. Wichmann, *J. Math. Phys.* 16, 985 (1975); 17, 303 (1976).
- R. Landauer, “Irreversibility and heat generation in the computing process”, *IBM J. Res. Dev.* 5, 183 (1961).
- M. A. Nielsen & I. L. Chuang, *Quantum Computation and Quantum Information*, 10th Anniversary ed., CUP (2010), §2.2, §11.3.
- J. Maldacena & L. Susskind, “Cool horizons for entangled black holes”, *Fortschr. Phys.* 61, 781 (2013), arXiv:1306.0533（ER=EPR，猜想）。
- J. von Neumann, *Mathematische Grundlagen der Quantenmechanik*, Springer (1932)（投影测量/坍缩公设）.

## 10. 一句话收束

**原始前十六轮的推导不是一团错，而是一条清晰的几何主线：以“圆心定住、直径/正交轴切、面不重合、2ⁿ 卦限”为无损原型；以“精度递推/割圆/非垂直投影”为有损逼近；用“同频”说明一次轴切/耦合如何对齐，用相对论说明观测者如何看；再把热力学、信息、量子测量作为下一层的物理假设外接。** 已经落 Lean 的是其中可形式化的内核；未落的不是失败，而是待补的桥。以后任何人（包括 AI）不得再把“精度递推=无损底座”“E_n 减半=纠缠熵”“同频=所有切”写成已证。
