# 元语 v2 · 重新推理版：从“切＝读法”到可检验的命题

> 版本：2.0 · 2026-12-18 · 署名：阿余（原口径）／本次复核与重写：阿深（AI 助手）
> 性质：审计后的可辩护版本。它保留原项目作为启发式词典的价值，撤回未被证明的统一性、经验与优先权主张。

## 摘要

原「元语」的人读推导链，多数环节本身是有效的标准数学/物理事实（割圆递推、行波=驻波、锁相⟺同频、Lorentz 保 s²、速度合成=tanh 加法、四元数范数同态、投影勾股、离散散度定理等）。问题出在 AI 整理与复述时产生的三类污染：① 把标准结果升格为「新定理/统一理论」；② 部分 Lean 文件只写了弱化的重述或 rfl，而没有把人读推导的过程嵌进去；③ 表述、计数、引用、旧稿与 README 互相矛盾（如「同构」与「互补」并存、43 文件全编译等）。本次把原 76 个 Lean 文件、255 条 theorem、精确计算件与经验材料逐项复核，并为每条 theorem 建了「人读推导 → Lean 形态 → Mathlib/标准锚点」的过程证据链（见 audit/PROCESS_CHAIN.md）。保留下来的不是一个新数学物理理论，而是三件可独立检验的东西：

1. 一个**定义词典**：切／投影／读数／补相对差，可以严格翻译为有限维线性代数里的投影分解与纤维分解；
2. 一个**标准数学与物理的练习语料**：速度合成与快度、Doppler 同态、四元数范数、正交投影、Lagrange 恒等式、离散散度定理等，均已在 Lean 4.36.0 + Mathlib 中重证或引用；
3. 一个**可复算的工程种子**：有理数/区间的精确计算件与账本式原型。

**撤回的不是推导本身**，而是对推导的误标与越界外推：把重言式当定理（「相位＝频率」「Born 保范＝单位球」等），把类比当同构（与 OpenAI 算术张量几何），把教科书公式当元语的经验验证（Rydberg 谱线），以及把 3 自由参数的 mod 3 玩具称为「透明仿生 AI 产品化完成」。六份铜级文件（FiveState、GapProof、QMTopology、Relativity、Scratch、LeJEPA）的 Lean 形式是 AI 幻觉的重灾区；它们背后的人读意图（五态作为数据模式、Born=四元数范数、boost 保 s²）多数在别处有标准对应或被真正证明，但**不能由这些文件本身**作为证据。

## 1. 最小定义：切不是唯一原语，切是「选一个线性读数」

设 V 是域 k 上的向量空间，P : V → V 是线性映射且 P² = P。则 V = im P ⊕ ker P（标准投影分解）：每个 v 唯一写成 v = P v + (v − P v)，前者是读数，后者是残差。若 k 上的有限维空间带内积，且 P 是正交投影，则还有勾股恒等式 ‖v‖² = ‖P v‖² + ‖v − P v‖²。

原项目最常用的「两个数取平均、再补相对差」是 k = ℚ、V = ℚ² 的特例。定义

- 读数 π(p₁, p₂) = (p₁ + p₂)/2；
- 相对差 δ(p₁, p₂) = p₂ − p₁；
- 重建 L(a, d) = (a − d/2, a + d/2)。

### 命题 1（完全分解）

对任意 p ∈ ℚ²，L(π(p), δ(p)) = p；且对任意 a, d ∈ ℚ，π(L(a,d)) = a、δ(L(a,d)) = d。

**推导。** 把定义展开：a − d/2 与 a + d/2 的平均是 a，后者减前者是 d；反过来，p₁ = (p₁+p₂)/2 − (p₂−p₁)/2，p₂ = (p₁+p₂)/2 + (p₂−p₁)/2。四则运算。**Lean 落地：** `lean_audit/V2_ReDerivation.lean` 的 `P_L`、`D_L`、`L_PD`，exit 0。

### 命题 2（只取读数不可逆）

π(1,3) = π(2,2) = 2，但 (1,3) ≠ (2,2)。因此不存在 f : ℚ → ℚ² 使 f(π(p)) = p 对所有 p 成立。

**推导。** 若存在，f(π(1,3)) = (1,3) 且 f(π(2,2)) = (2,2)；左边相等，故 (1,3) = (2,2)，矛盾。**Lean：** `P_not_injective`、`P_cannot_recover`。

**边界。** 这两个命题是初等线性代数，不是新物理。它们支持一个有限的哲学句子：「读数的损失来自把残差 δ 丢掉」；它们不支持「切是宇宙唯一原语」。

## 2. 等分复制与损失序列

原文件把 lift 定义为 `List.replicate m (x/m)`、把 collapse 定义为求和。对 m ≠ 0：

### 命题 3（π∘L = id）

sum(replicate m (x/m)) = x。**推导。** m 个 x/m 相加。**Lean：** `V2_ReDerivation.sum_diag`、`cut_lossless`（与旧 `Projection.pi_L` 同型）。

**注意。** `lift` 不是「升维创造出新的独立信息」，它只是把一维标量复制成 m 个相等的分量；因此 L∘π 只在原列表每个分量都等于均值时才是恒等。旧文件的反例 `lift (collapse [1/2,1/4]) 2 ≠ [1/2,1/4]` 说的正是这一点。把它叫「耦合升维」是命名，不是数学结论。

### 命题 4（减半序列）

若定义 E_n = θ₀ / 2^(n+1)，则 E_{n+1} = E_n / 2，且 E_n − E_{n+1} = E_{n+1}。**推导。** 2^(n+2) = 2·2^(n+1)。**Lean：** `DimBias.bias_gap_halves`、`V2_ReDerivation.E_succ`、`E_diff`。

**边界。** 这只是一个**被假设的递推**。原项目把它解释成「每切一次的投影损失」，但投影并不自动使某个量按 1/2 缩小；需要额外定义切分规则并证明误差满足递推。现有 Lean 只证了递推本身的算术，没有证明任意投影或任意统计误差服从它。因此 E_n 不能作为「一类错误=区间」「投影损失=纠缠熵」的证据。

## 3. 保留的标准结果：不是元语定理，是已有数学

以下命题在 Lean 中有真正内容；它们的前缀多是 `MutualReference*`，但「互指」是解释，不是证明。

### 3.1 相对论运动学

- **命题 5（速度合成＝快度加法）** 设 |t|<1，u = artanh t 等，则 tanh(u+v) = (tanh u + tanh v)/(1 + tanh u tanh v)。等价地，速度合成 map compose(t,s) = (t+s)/(1+ts) 在 t = tanh u、s = tanh v 时等于 tanh(u+v)。
  **推导。** sinh(u+v)=sinh u cosh v + cosh u sinh v，cosh(u+v)=cosh u cosh v + sinh u sinh v，相除即得；或用 Mathlib `Real.tanh_add` 的直接形式。Lean 原证用 `Real.sinh_add`、`Real.cosh_add`、`field_simp`；`MutualReference.tanh_add_real`、`compose_tanh`、`rapidity_additive` 编译通过。
- **命题 6（Doppler 因子同态）** k(t)=exp(artanh t) 满足 k(compose(t,s))=k(t)k(s)（|t|,|s|<1）。**推导。** compose(t,s)=tanh(artanh t+artanh s)，再用 cosh 正性与 exp 加法。那是 `MutualReference.doppler_hom`。
- **边界。** 这是狭义相对论的数学骨架，是 1905 年以来的标准内容；把它叫「切三方向之一」不增加定理。

### 3.2 四元数与范数

- **命题 7** 对 a,b ∈ ℍ_ℚ，normSq(ab)=normSq(a)normSq(b)。**推导。** Mathlib 的 `map_mul Quaternion.normSq`；原始四平方恒等式展开也是多项式恒等式。Lean：`MutualReference.born_norm_mul`。
- **边界。** 这只说明四元数范数是乘法同态，说明「单位四元数对乘法封闭」。它**不是** Born 规则，也不含测量公理、希尔伯特空间或概率解释。旧 `QMTopology` 把 h → h 命名成 Born 单位球，已作废。

### 3.3 正交投影与内积

- **命题 8（勾股分解）** 若 P 是实内积空间上的正交投影，则 ‖y‖² = ‖Py‖² + ‖y−Py‖²。**推导。** 令 u=Py∈K、v=y−Py∈K⊥，<u,v>=0，展开范数。Lean：`MutualReference2.projection_loss_pythagoras`、`MutualReference6.orthogonal_cut_loss_minimal`（均用 `Submodule.HasOrthogonalProjection` 等 Mathlib 结构）。
- **边界。** 这是 Hilbert 空间理论的标准定理，且 Lean 形式化接的是 Mathlib 的抽象结构；它比旧 `ProjectionLoss` 里的具体有理数算例强得多，但仍是标准结果，不是新发现。

### 3.4 离散微积分与组合

- **命题 9（望远镜）** 对任意 f : α → ℤ 与路径 v₀,…,v_m，Σ_{i<m}(f(v_{i+1})−f(v_i)) = f(v_m)−f(v_0)。Lean：`D2_Stokes.walk_stokes`、`Telescope.tele`、`Bottom` 的整数差分系列。
- **命题 10（一般维离散散度定理）** 在 d 维长方体格点上，散度 sum 等于各轴两端面的通量差之和。**推导。** 按轴拆分坐标（`Equiv.piSplitAt`）→ `Fintype.sum_prod_type` → 单轴望远镜求和 `Finset.sum_range_sub`。Lean：`LandGauss.sum_divg_eq_boundary`。
- **命题 11（Lagrange 恒等式 / Cauchy–Schwarz）** (Σaᵢ²)(Σbᵢ²) − (Σaᵢbᵢ)² = (1/2)Σ_{i,j}(aᵢbⱼ−aⱼbᵢ)² ≥ 0。Lean：`LandHeisenberg.lagrange_identity`、`cauchy_schwarz`。
- **命题 12（角动量与各向同性谐振子）** 在四变量多项式环 ℚ[x,y,pₓ,p_y] 上定义多项式 Poisson 括号，证明 {Q,H}=0。**推导。** 展开形式偏导，化简，`ring`。Lean：`LandNoether.poisson_Q_H_zero`。
- **边界。** 以上是正确且有用的练习，但属于标准教科书的离散版本；「金级」只是本仓库所用分类，不代表外部同行已认定为重大结果。

## 4. 被撤回和不进入 v2 的内容

以下文件已在本地标注 DEPRECATED（作废）：「FiveState、GapProof、QMTopology、Relativity、Scratch、LeJEPA」，其 22 条 theorem 在 v2 中只作 legacy 存档，不计入证据。具体原因：

- `FiveState` 只有三值枚举与 rfl；「五态」是数据结构命名，不是定理。
- `GapProof` 的 `phase_eq_freq` 把 freqDiff 定义为 φ₂−φ₁ 再证同式；`interval_is_type1_error` 只是 E_n−E_{n+1}=E_{n+1} 的算术重现。
- `QMTopology` 的 `born_unit_sphere` 是 h → h，`osc_unit_circle` 是 h → h。
- `Relativity` 只有 7 个 `example ... := by decide` 的整数勾股算例，无 theorem。
- `LeJEPA` 把 meanProj 的幂等重言式命名为 `linear_identifiability_idempotent`；这与 LeJEPA 论文的可识别性不是同一命题。

另外，原 README 的核心定理清单和「43 文件全编译」的说法与现存文件不一致：本地 76 个 Lean 文件（v2 加 1 个重证文件后 77 个），旧索引只列 52 个；`CutTwoWay.lean` 在本地已不存在，远端同名文件内容是光锥重言式。v2 不再引用它，统一在 `audit/AUDIT.md` 里按文件给证据。

## 5. 经验材料的边界

1. **NIST 46 条谱线**：代码取一条 Lyα 线，令 K = λ_anchor·(1/n_lo² − 1/n_hi²)，再对所有线预测 λ = K/(1/n_lo² − 1/n_hi²)。这就是氢原子 Rydberg 公式的单点标定；45 条「held-out」是同一公式在其他能级上的算术。基线「所有线都猜锚线波长」是极端弱基线。它能验证脚本的 Fraction 算术与公式实现，不能验证元语。
2. **透明仿生 AI**：特征只有「十进制数字和」与「位数」，任务为 n mod 3；十进制数字和 ≡ n (mod 3)，所以单个权重 w=[1,0] 本来就能完美分类所有 n。10 个 seeds 的进化得到 100%，随机权重平均 73.3%（因为随机取到 mod 3 等于 1 的权重也常常碰巧正确）。+26.7% 不是学习带来的规律发现，而是对一个已知同余式的随机搜索；模型仅 2 个权重、无隐藏层、无表示学习。`rollback()` 只从 ledger 弹日志，不回滚权重或 memory；称「可回滚」不成立。

## 6. 与 OpenAI 算术张量几何的关系

OpenAI 2026-12-09/11 的预印本存在（`openai/math` 仓库 preprints/Arithmetic-tensor-geometry-December-11-2026；另有 arXiv:2612.21913）。原仓库的 `互补说明` 已自己写明：这是「结构对照，不是证明关系」「不是严格数学同构」。但 `独立推导证明` 仍写「同构」「最硬的证据」「独立优先」，README 又写「互补（对偶）」，三处互相矛盾。

严格地说：

- 公开时间戳只能证明仓库创建在何时，不能证明内容先在、也不能证明独立推导；
- 一边的假设是几何割圆的角 θ/2，一边的结论是数论张量的成本半周长·log₂；没有给出保运算的映射 φ，也没有证明任何一方的定理可翻译为另一方；
- 因此 v2 把该关系**降级为待验证的类比（猜想）**，不列入成果，也不用于 arXiv 投稿摘要。`arXiv背书请求材料` 中「prove the correspondence is a duality / prove independence」应删去或改为「提出类比并列出待检验的对应表」。

## 6.5 过程证据链（本次新增）

每一条 theorem 都不是只看结论，而是按四段记录：

1. **结论（Lean 陈述）**：原文抽取，位置精确到行；
2. **人读推导**：这一步为什么成立，从定义/假设到结论的每一句人话；
3. **Lean 证明使用了什么**：策略（rfl/simp/ring/rw/induction…）与关键表达式；
4. **Mathlib/标准锚点**：实际引用的 Mathlib 定理或标准教科书结果（或明确写「自包含初等」）。

证据分级：**已对齐**=人读推导与 Lean 陈述/证明及锚点一致；**部分对齐**=人读推导存在但 Lean 只写了较弱/重言式版本；**未解/开放**=人读骨架有洞（G1/G3/G7/G8）；**作废**=AI 幻觉/命名冒充，不计入。原 255 条中，除 22 条作废与 2 条需修的 rfl 外，其余均有可读的人读推导与锚点；v2 新增 9 条重证也全部对齐。这是本次「重推一版」的实际含义：不是另造一套理论，而是逐条把推导放回它应该嵌的位置。

## 7. 接续：怎样把启发式变成可检验的工作

- **第一步（形式）**：以 Mathlib 的 `Submodule`, `HasOrthogonalProjection`, `inner`, `Real.tanh`, `Quaternion.normSq`, `AlternatingFaceMapComplex.d_squared` 为标准词汇，只保留能映射到这些结构的定理；每个映射写出定义与定理陈述的双向对应，不能写对应就删。
- **第二步（经验）**：预注册预测。任何「元语」若声称超出标准理论，就要给出在标准理论之外的可测数值或可证的新命题；否则只能作为教学/启发式。
- **第三步（工程）**：把 `exact_kuramoto.py` 这类真正使用 Fraction 与严格区间包络的件保留为数值可靠性工具箱，并明确它验证的是算法误差，不是元语物理。
- **第四步（仓库）**：v2 重新生成 sha256、README 计数、`verify_all.py`；用 CI 跑 Lean 与 Python 自检。旧仓库保留为历史，不删除，避免抹去纠错记录。

## 8. 局限

本次复核没有逐行检查 255 条证明的每一个 tactic 是否都能独立最小化，也没有证明 OpenAI 预印本的每条定理；对 OpenAI 只读到了公开摘要与页面的级别。对元语是否可能在未来形式化出新的统一结构，本文不作否定预言；这里只否定**当前仓库已证明**的说法。