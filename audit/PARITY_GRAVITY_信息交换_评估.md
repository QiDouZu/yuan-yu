# 宇称、连续形式、光电效应与引力/信息交换：整理与评估

> 2026-12-18 · 先整理既有立场，再评估“用宇称守恒/极小不守恒 + 连续形式 + 光电效应 + 信息交换”把量接到引力上的提议。
> 原则：外部权威只在它的模型与假设内成立；‘权威+权威’不自动传递出第三个权威，除非给出结构保持映射或新定理。

## 0. 一句话结论

**宇称、连续频率、光电效应都有精确的标准内容；但它们各自属于不同理论层。把它们与引力/信息交换编成一张‘可能对应’的网，不能自动变成证明。** 可以成为寻找映射的研究纲领；证明需要：共同定义 + 结构保持 + 可检验的新预测（或 Lean 定理）。目前 ER=EPR、RT、Jacobson、Van Raamsdonk 原文都是 suggest/argue/propose/hypothesis，不是已证定理。

## 1. 先整理：三层现状

| 层 | 内容 | 状态 |
|---|---|---|
| 已证/标准数学 | 正交轴切/2ⁿ 卦限；正交投影勾股；斜投影有损；相对频率平移不变；Lorentz 保 s²；Doppler=e^{−u} | Lean MR2/MR6/MR8/MR7/MR1/V3/V4；外部标准 |
| 外部条件性结果 | Unruh、Rindler、Levi-Civita 连接/曲率、Landauer、Bell 熵、光电效应、宇称弱作用破坏 | 各自理论内成立，但未在 Lean 形式化 |
| 研究假设/猜想 | 同频=任意切、一次耦合=引力、信息交换=引力、投影损失=纠缠熵、熵=面积/几何、三侧面同构、涌现 | 未证；部分有权威文献作为猜想/提案 |

## 2. 宇称（Parity）：严格内容

- 定义：宇称 P 是空间反演 ((t,x)→(t,−x))；PM 粒子物理中是幺正、厄米、P²=1 的离散对称算符，本征值 ±1。
- 守恒的含义：若哈密顿量/相互作用 H 与 P 对易，[P,H]=0，则 P 守恒；否则宇称破坏。
- 标准事实：
  - 电磁、强相互作用（在可信的微扰层面）P 守恒；
  - **弱相互作用破坏宇称，且不是‘极小’：在标准模型带电弱流是 V−A，最大程度破坏**（Lee & Yang, Phys. Rev. 104, 254 (1956)；Wu et al., Phys. Rev. 105, 1413 (1957)，Co-60 β 衰变实验）。
  - QCD 的 θ 项若 θ̄≠0 会破坏 P/T；实验约束 |θ̄|≲10⁻¹⁰（中子电偶极矩），这是‘未被观测到’，不等于一个已证的极小不守恒机制。
- 引力：广义相对论本身是 P 不变的理论（Einstein–Hilbert 作用量为标量）；没有已确立的引力宇称不守恒。可能存在 P 破缺的修正引力（如动力学 Chern–Simons），但属于被约束的假说/研究，不是已有权威证明。
- **严格的 Lean 可实现**：有限维 Z2 表示 P²=I，证明 V=V₊⊕V₋（±1 本征空间直和）；定义 [P,H]=0 ⇔ 守恒；给出一个 2×2 的 P 破坏 toy（例如 H 含一个 P 反对易项，导致能级/跃迁混合）。这能证明‘宇称守恒/破坏’的线性代数内核，**不能证明标准模型弱作用 V−A 或引力 P 破缺**。

## 3. 连续形式：频率、能量、光电效应

### 3.1 频率的连续形式

- 对周期/准周期信号，Fourier 变换把时域映射为连续频率谱：(\hat f(\omega)=\int f(t)e^{-i\omega t}dt)；Parseval 保证能量守恒（L² 空间）；频率是连续参数。
- 量子：单模光子能量 (E=\hbar\omega=h\nu)；量子谐振子 (E_n=\hbar\omega(n+1/2))。这些是标准量子力学/QED；Mathlib 有 Fourier 变换的基础（实/复），但没有 QED。

### 3.2 光电效应

- Einstein (1905)：光由能量量子 (E=h\nu) 组成；金属中电子逸出需要功函数 (W)（逸出功），最大动能 (K_{\max}=h\nu-W)，存在阈值频率 (
u_0=W/h)；光电流密度与光强、频率关系等。
- 实验验证：Millikan, Phys. Rev. 7, 355 (1916)（光电效应精确测 h）。
- **可实现 Lean 内核**：作为算术/实数命题：(h\nu=W+K)、(\nu\ge W/h) 等；但原子/固体能带模型、逸出功、强度关系是外部物理，不能由算术 Lean 自动推出。

### 3.3 引力红移/频率与连续形式

- 在静态球对称弱场（Schwarzschild 近似）中，频率比 ( \omega_{\rm obs}/\omega_{\rm emit} = \sqrt{1-r_s/r} / \sqrt{1-r_s/r_{\rm obs}} \) 等；Pound–Rebka (1960) 测到地球引力红移（PRL 4, 337）。
- 这是 GR 标准结果；与光电效应无关。不能把 (E=h\nu) 与红移直接相加去生成引力耦合；它只是同一个频率的可观测变化。

## 4. “一次耦合为引力是因为信息交换”：外部的准确地位

- **纠缠 ≠ 信息传输**：无通信定理（no-communication theorem）说明仅靠共享纠缠不能超光速传经典信息（Peres–Terno, Rev. Mod. Phys. 76, 93 (2004) 综述；Eberhard 1978）。因此若把“信息交换”理解为经典信号传递，纠缠本身不构成交换。
- **ER=EPR**：Maldacena & Susskind (2013) “Cool horizons for entangled black holes” 原文 “We suggest that similar bridges might be present for more general entangled states.” 是**猜想/建议**，不是定理。
- **Van Raamsdonk (2010)** “Building up spacetime with quantum entanglement” 原文 “we argue that…”：是量子引力研究纲领。
- **Ryu–Takayanagi (2006)** 摘要 “A holographic derivation ... is proposed ... We argue...” ：AdS/CFT 对偶中的提案/公式，不是普通 QFT 定理。
- **Jacobson (2016)** “Entanglement Equilibrium and the Einstein Equation” 摘要：“A link between the semiclassical Einstein equation and a maximal vacuum entanglement hypothesis is established ... for nonconformal fields, the same conclusion follows modulo a conjecture ...”：条件性、含猜想。
- **结论**：外部权威能给你“一个可能映射”的候选（全息/纠缠/热力学），但**没有**给出“一次耦合=引力”的定理；‘信息交换’如果指量子信息/纠缠，必须定义具体信道/模哈密顿量，不能只靠词。

## 5. “权威+权威=别的权威 / 一堆网能证明吗？”

**不能。** 逻辑上：
1. 权威 A 的定理 T_A 只在模型 A、假设 H_A 中成立；权威 B 的 T_B 只在模型 B、假设 H_B 中成立。
2. 要得到 T_C（例如“一次切分产生引力”），必须给出一个映射 F（态/算子/哈密顿量/几何）使 F(T_A) 与 T_B 在同一结构中对齐，并证明 F 保持运算。没有 F，就只是两个孤立事实。
3. 「很多可能对应」构成的是一个类比网络；它增加的是**启发式一致性**，不是逻辑必然性。一个错误理论也可以和许多正确事实分别“对应”。**一个成功映射就足以证明该映射存在；一堆未证映射不能反过来证明存在。**
4. 要让网本身有证明力，需要：预注册的映射、独立可检验的新预测、误差界、可否证条件；在形式侧是 Lean 中同一定义下的定理，而不是多条不同定义的定理并列。

**权威的传递性不成立**：权威+权威不是权威的“加法”；不同理论都含假设，不能消去。可使用的正确方式是：把外部定理当引理/接口，显式写出它在你定义中的翻译与假设。

## 6. 可执行的下一次 Lean 工单（能做的）

1. **Parity toy**：V=ℝ²/ℂ²，P=diag(1,−1)，P²=I；V=V₊⊕V₋；给定 H，证明 [P,H]=0 时 H 保持 V±、否则存在混合矩阵元。这是“宇称守恒/破坏”的线性代数内核；不声称标准模型。
2. **Photoelectric arithmetic**：变量 h,ν,W,K:ℝ，定义 K=hν−W；证明 hν≥W ⇒ K≥0，阈值 ν0=W/h（h>0）等价 hν≥W。只是能量账本，不声称固体物理。
3. **Gravitational redshift toy（1+1 维/弱场）**：在 Schwarzschild 弱场近似下，给出 ω_obs/ω_emit=√((1−r_s/r_obs)/(1−r_s/r_emit)) 的代数恒等式；不声称从 GR 场方程推出。
4. **谱投影/共振 toy/二值熵界**（前份 RESEARCH 文档已列）：有限维 Hermitian 矩阵谱投影、两能级 Rabi、H₂(p)≤1；这是目前最接近“把外部权威变成 Lean 真定理”的三件。
5. **不做**：把 ER=EPR、RT、Jacobson、Unruh、引力=一次切分写成 Lean 已证；Mathlib 没有 QFT/Lorentzian 流形 Levi-Civita 全链；只能列外部参考/假设。

## 7. 权威参考（供后续精确引用）

- Lee & Yang, Phys. Rev. 104, 254 (1956)；Wu et al., Phys. Rev. 105, 1413 (1957)（弱作用宇称不守恒）。
- Einstein, Ann. Phys. 17, 132 (1905)（光量子/光电效应）；Millikan, Phys. Rev. 7, 355 (1916)。
- Pound & Rebka, Phys. Rev. Lett. 4, 337 (1960)（引力红移）。
- Wald, General Relativity, Ch.3–4；MTW §8–9。
- Maldacena & Susskind, arXiv:1306.0533；Van Raamsdonk, arXiv:1005.3035；Ryu & Takayanagi, arXiv:hep-th/0603001；Jacobson, arXiv:1505.04753；Crispino et al., arXiv:0710.5373；Landauer 1961；Nielsen & Chuang §2.2, §11.3。
- Peres & Terno, Rev. Mod. Phys. 76, 93 (2004)（量子信息综述，含 no-communication/纠缠非信号）。

## 8. 结论

**宇称守恒/弱作用最大破坏、连续频率/光电效应、引力红移、ER=EPR/RT/Jacobson 都是真实的外部知识，但属于不同理论层；它们能做‘候选粘合剂’，不能做‘自动证明’。** 一堆权威的网只能给出研究方向和可检验猜想；证明要求一个明确的映射/共同定义并推出新结论（或 Lean 中同一定义下的定理）。下一步应把能形式化的 toy（宇称 Z2 分解、光电能量账、有限维谱投影/共振/熵界）落 Lean，把引力/全息/Unruh 留在外部条件性层并明确标猜。
