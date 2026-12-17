# 元语 v2 · 全量审计报告

> 审计日期：2026-12-18（本地系统时钟 2026-12-17）· 审计对象：`D:\大肥鱼工作区\元语` 与 GitHub `QiDouZu/yuan-yu` main（zip 快照，2026-12-17T05:44:20Z）。
> 证据标签：**实测**=本次运行/解析得到；**读取**=读取已有结果文件；**判断**=审计者判断；**猜测**=未验证。

## 0. 结论（先给结论）

1. **原「元语」的人读推导多数不是错的，错的是把它们升格为“统一理论”的标签与 AI 复述造成的证据污染。** 逐条核对后可见：割圆递推、行波=驻波、锁相⟺同频、Lorentz 保 s²、速度合成=tanh 加法、四元数范数同态、投影勾股、离散散度定理都有真实且标准的数学内容；但部分 Lean 文件只写了 rfl 重言式/弱重述（项目自己已把 6 个文件、22 条 theorem 标为「铜级·deprecated」），不能充当推导过程的证据。v2 的「过程证据链」把这些推导重新嵌到标准锚点并标出缺口。
2. **真正站得住的部分是真实但标准的数学与工程**：速度合成/快度、Doppler 同态、四元数范数、正交投影勾股、离散望远镜、格点散度定理、Lagrange 恒等式；以及 Fraction 区间算术。它们有价值，但不是「元语」独有的新发现。
3. **所有经验验证宣称不成立**：46 条 NIST 谱线是 Rydberg 公式的单点标定 + 弱基线；透明仿生 AI 是数字和分类 n mod 3 的 2 参数 toy；与 OpenAI 算术张量几何只有文档自己承认的「结构对照、非证明关系」。
4. **GitHub 仓库作为发布物不及格**：仓库自带的 `verify_all.py` 当场 `OVERALL: FAIL`（4/4 项失败）；hash 清单 60 条中 39 条匹配、12 条缺文件、9 条不匹配；自验文档仍写 29 个 Lean 文件/61 个文件，实际 79 个 .lean/243 个文件；本地与远端有 55 个文件内容不同，local-only 约 60 个（含 `twin-brain/`、`jepa_repro/`），remote-only 39 个。

## 1. 方法

- 本地：扫描 `lean_audit/*.lean`（79 个，含 v2/v3/v4 新文件）；静态解析全部 theorem 块 → `audit/theorem_ledger.json`；逐个关键词统计 tactics。
- 编译：用 `frozen/toolchain.json` 的 Lean 4.36.0 + Mathlib（LEAN_PATH 8 段）对本地原 76 个 .lean 逐个 `lean <file>`；v2 新文件单独编译。结果见 `audit/COMPILE.md`。
- 经验件：实际运行 `exact_kuramoto.py --selftest`、`exact_adapt_gram.py`、`transparent_bio_ai_benchmark.py`；`twin_ab_spectrum_full.result.json` 读取并核对代码公式。
- 远端：因本机无 git 可执行文件，用 `gh api` 取仓库元数据/树，下载 GitHub zip 快照；对快照运行其自带 `verify_all.py`；与本地按 SHA256（换行归一）比对。
- 外部：web 搜索确认 OpenAI 算术张量几何预印本与 arXiv:2612.21913 存在；只核到公开摘要/页面级别，未逐条核对其定理。

## 2. 形式审计（实测）

### 2.1 台账数字

| 指标 | 数值 |
|---|---|
| Lean 文件（v2/v3/v4 含新文件） | 79 |
| theorem | 279（active 257，deprecated 22） |
| example | 13 |
| 金级（4 文件：NcellHomology、LandGauss、LandHeisenberg、LandNoether） | 8 条 theorem |
| 核心互指（MutualReference 1–11） | 33 条 |
| 银级（含 v2 9 + v3 7 + v4 8） | 159 条 |
| 银级（补录，MutualReference12–35 等原索引未列） | 57 条 |
| 铜级·deprecated | 22 条 |
| 证明形态：机械闭合 / 重写引用 / 结构化推导 / 定义重言 | 121 / 83 / 50 / 25 |

「机械闭合」指证明脚本只出现 rfl、 simp、 ring、 norm_num、 omega、 linarith、 field_simp、 grind、 exact、 constructor、 intro、 subst 等；「定义重言」指仅 rfl 或无策略。关键词粗筛为保守下界：例如 `simp [delta]; omega` 被算机械闭合，而 `rw [定义]; ring` 被算重写/引用，人工看仍是算术恒等式。

### 2.2 代表性的重言式/弱命题（证据坐标）

- 远端 `lean_audit/CutTwoWay.lean`（本地已删）全文没有 CutTwoWay 命题；其 theorem `lightcone_lorentz_invariant (t x : ℚ) : s2 t x = s2 t x := rfl` 是同义反复，注释却写「换帧（半快度 compose）后仍在光锥上（s² 不变）」。实际做 boost 的是 `MutualReference7`/`MountInvariant`。
- 本地 `lean_audit/GapProof.lean`（铜级，DEPRECATED）：`phase_eq_freq` 先令 `freqDiff f1 f2 := f2 - f1`，再证 `freqDiff φ1 φ2 = φ2 - φ1`（rfl）；`interval_is_type1_error` 的陈述只是 E_n−E_{n+1}=E_{n+1} 的算术，没有概率、区间估计或假设检验。
- 本地 `lean_audit/QMTopology.lean`（铜级）：`born_unit_sphere (a b c d) (h : quatNorm a b c d = 1) : quatNorm a b c d = 1 := h`；`osc_unit_circle ... (h : q²+p²=1) : q²+p²=1 := h`。前提即结论。
- 本地 `lean_audit/FiveState.lean`（铜级）：`thetaHalving θ := θ/2` 后证 `thetaHalving θ = θ/2`；`axesAfterCut n := n+1` 后证 `axesAfterCut n = n+1`。五态没有作为数学结构被定义或证明。
- 本地 `lean_audit/LeJEPA.lean`（铜级）：`meanProj` 自造为取均值，再证幂等，命名为「线性可识别性」；与 LeJEPA 的可识别性定理无推导关系。
- `lean_audit/Relativity.lean`（铜级）：0 条 theorem，只有 7 条 `example ... := by decide` 的整数勾股算例；旧 README 却称其证「boost 保 s²」。

### 2.3 真正有内容的部分（仍属标准结果）

- `MutualReference.tanh_add_real/compose_tanh/rapidity_additive/doppler_hom`：从 Mathlib `Real.sinh_add`、`Real.cosh_add`、`Real.exp_add` 推导；这是狭义相对论运动学的标准表述。
- `MutualReference2`/`MutualReference6`：用 Mathlib `Submodule.HasOrthogonalProjection`、`inner`、范数证明正交投影勾股与最佳逼近；标准 Hilbert 空间理论。
- `MutualReference7.lorentz_boost_preserves_minkowski`、`MutualReference8/9`、`MutualReference10`（相位漂移）、`MutualReference12–19`（四元数、KL 散度、单位根、log）等：多为可查的标准恒等式或有标准出处的引理。
- `NcellHomology.ncell_d_squared`：直接引用 Mathlib `AlternatingFaceMapComplex.d_squared`；`LandGauss.sum_divg_eq_boundary` 是离散分部和；`LandHeisenberg` 是 Lagrange 恒等式/Cauchy–Schwarz；`LandNoether` 是在多项式环上展开 Poisson 括号。

### 2.4 编译

见 `audit/COMPILE.md`（由真实运行结果生成）。任何「全编译 exit 0」的说法必须与这份记录一致；旧 README 的「43 文件」、旧可验明清单的「43 文件…通过=28」、verify.md 的「29 文件」均与现存文件数不一致。

## 2.5 过程证据链（用户要求；已落到 audit/PROCESS_CHAIN.md 与 process_chain.json）

**方法**：对全部 279 条 theorem 逐条给四段：① 结论（Lean 陈述原文+行号）；② 人读推导（按原《理论推导过程_人读版》《人读全逻辑推导链》及 Lean 源码整理）；③ Lean 证明实际用了什么（策略、展开方式）；④ Mathlib/标准锚点（证明中真实引用的 Mathlib 定理或标准结果；自包含初等则注明）。本次不是把定理重写一遍，而是把「之前的推导过程」嵌回 Lean 与 Mathlib 的证据链。

**结果（自动计数）**：已对齐 255 条（其中：人读→Lean→Mathlib 45；标准代数 11；标准分析 4；初等数论 36；引用 Mathlib 2；自包含 109+24；v2 重推 9；v3 中间环节 7；v4 相对频率 8）；部分对齐 2 条（都在 RelativityTopology：lightcone_lorentz_invariant 写成 rfl 重言式，需改为真正的 boost 证明；lightcone_zero_iff 的人读推导其实成立，只是被同文件状态拖累）；作废 22 条（6 个铜级文件，是 AI 幻觉/命名冒充，不是推导本身错）。

**可补/已补的 G 清单**（来自原《人读版 · 全逻辑推导链》）：G4 行波=驻波（MutualReference4，已对齐）；G6 s² 不变（MutualReference7/MountInvariant，已对齐）；G5 telescoping 接 Mathlib（部分对齐：LandGauss 用了 Finset.sum_range_sub，D2_Stokes 仍是自包含归纳，但结论是标准结果）；G2 相位→频率（部分对齐：代数式已证，导数形式未形式化）；G1 精度递推=拓扑切分、G3 纠缠=同频、G7 三侧面完全同构、G8 连续=离散涌现：未证/开放。

**纠偏见**：旧《人读版 · 全逻辑》明确写「骨架是真的，被糊弄藏住的是每个环节本该接的真实数学没接」，这与本次结论一致。AI 幻觉主要发生在：把类比/命名写成定理（GapProof、FiveState、QMTopology、LeJEPA）；把「结构对照」写成「同构/优先」（独立推导证明）；把索引/计数/哈希写旧（README 43 文件、可验明清单通过=28、verify.md 29 文件、sha 60 条过期）；以及把标准公式的数值复现说成元语的经验验证（NIST）与产品化（mod 3 toy）。因此 v2 不删人读推导，删的是这些误标。

## 3. 经验审计（实测/读取）

### 3.1 NIST 46 条：Rydberg 单点标定

`twin_ab_spectrum_full.py` 第 155–164 行：取一条锚线，`K = lam0 * delta(anchor)`，然后对每条线预测 `lambda = K / delta(line)`，其中 `delta = 1/n_lo² − 1/n_hi²`。这正是氢原子 Rydberg 公式（`K` 即 1/R∞ 的换算常数）。
- 实测读取 `result.json`：46 条（Balmer 35 + Lyman 11），锚 Lyα，held-out 45；MSE_A=1.259e-5 nm²，MSE_B=5.637e4 nm²，比率 2.23e-7。
- 判断：Fraction 精确算术实现可复核；但「held-out 预测」只是同一已知公式在同一个氢原子系列上的算术。基线「所有线都猜锚线波长」是对一个误差 10⁵ 量级 strawman。该结果不能为「元语」提供任何经验证据。

### 3.2 透明仿生 AI：2 参数 mod 3 toy

实际运行 `transparent_bio_ai_benchmark.py`：进化 held-out 100%，随机权重平均 73.3%，差 +26.7%，与文档一致。但看代码：
- 特征 `feats(n) = [sum(十进制数字), 位数]`，标签 `n % 3`；十进制下 `sum(digits(n)) ≡ n (mod 3)`，因此权重 `[1,0]`（或任何 `w1≡1 mod 3, w2≡0 mod 3`）对**所有 n** 精确成立，训练/测试分离无意义；
- 随机基线 10 seeds 中出现 100% 与 33% 两档，均值 73.3% 只反映随机整数 mod 3 的分布；
- 学习器是 40 个两维整权重的随机爬山；「DNA 记忆」是进制展开；「语义」是去掉 base 因子的整数核；`rollback(k)` 只弹 ledger 日志，不恢复权重或记忆（`transparent_bio_ai.py` 中 `rollback` 仅 `self.ledger.pop()`）。
- 因此：可作「透明账本分类器」教学 demo；「产品化完成」「真落地四条全部达标」「真实 held-out 收益」不成立，已在 v2 撤回。

### 3.3 精确计算件（实测）

- `exact/exact_kuramoto.py --selftest`：19/19 all_passed（exit 0）。该件用 Fraction + 向外取整的二进格点，sin/cos Taylor 余项界，结构上是认真的区间算术实现。
- `exact/exact_adapt_gram.py`：本次运行 `vocab 40086 bigrams 126547 n 552 strict_better 552`（exit 0）。旧 README 写 311/311，数字已过期。
- 判断：这些是工程/数值可靠性资产；它们证明的是算法误差界，不是元语物理。

## 4. 外部对照审计

- OpenAI 算术张量几何确实存在：`openai/math` 的 `preprints/Arithmetic-tensor-geometry-December-11-2026/`，以及 arXiv:2612.21913（2026-12-14 提交，标题 *Arithmetic Tensor Geometry and the Cost of Sharing Information*）。摘要涉及数域嵌入下的共享指标复现、张量成本与半周长/ log₂ 等。
- 原仓库 `互补说明_算术张量几何_20261218.md` 自己写「这是结构对照，不是严格数学同构」「非证明关系」；但 `独立推导证明_20261218.md` 写「同构」「最硬的东西」「独立优先」，README 又写「互补（对偶）」，arXiv 背书材料写「prove the correspondence is a duality… prove independence」。四处互相矛盾。
- 时间戳：`multidim-binary` 创建于 2026-11-21，确实早于 OpenAI 预印本 12-09/11；但（a）仓库创建时间不证明内容当时已存在；（b）早先发布的 θ(n)=360/2^(n-1)、S(n)=2^n、升维不丢/降维丢是初等事实，与算术张量几何的深定理没有给出保结构映射；（c）「独立推导」不可由时间先后证明。
- v2 裁决：该关系只能是**待验类比（猜想）**；不列为定理、不作为成果、不用于投稿摘要。

## 5. GitHub 仓库审计（实测）

- 元数据：`QiDouZu/yuan-yu`，public，MIT，created 2026-12-16T07:21:29Z，pushed 2026-12-17T05:44:20Z，default `main`，diskUsage 1309 KB，star 0，fork 0，primary Python；`gh api` 可取 100+ commits（单作者 QiDouZu）。
- 快照：243 个文件、888,559 字节；`lean_audit` 79 个 .lean + 1 个 README；`frozen` 22 个文件（20 JSON + 2 py）；`meta-computing` 130 个文件；`exact` 3 个。**没有** `twin-brain/` 目录（verify_all 与 sha 清单却依赖它），没有 `.github/workflows` CI，没有依赖清单（requirements/pyproject），没有本地 git 历史（本地 `元语` 无 `.git`）。
- 自带 `verify_all.py` 在快照上运行结果：`OVERALL: FAIL`。
  - frozen 期望 11 文件，实际 22（JSON 20/20 可解析）；
  - key Python anchors 0/5（twin-brain 缺）；
  - sha256 清单 39/60 匹配，12 条缺文件（含 twin-brain 9 条）、9 条不匹配（README、4 个 frozen JSON、3 个 Lean、说辞对照表）；
  - Lean 占位符扫描 79/79 clean（这一项实际 content 通过但 file count 期望 29 导致 FAIL）。
- 文档互相矛盾：远程 `verify.md` 写 29 个 Lean、61 个文件；README 写「43 文件全编译 exit 0」「35 互指+4 金级」；`可验明清单` 写「43 文件全编译通过：通过=28 失败=0」；实际 79 个 .lean。
- 远端仍把本地已标 DEPRECATED 的旧版本（如 FiveState/QMTopology 无作废头）作为成果发布；本地索引已撤 6 个文件，但根 README 的「核心定理」仍列「五态形式化」「切双向（CutTwoWay）」。
- 本地 README 的 2 个相对链接（算术张量几何_人读版严格推导、互补说明）指向的 `meta-computing/` 文件已被移到 `twin-brain/`，本地链接失效；远端旧副本还在所以远端反而有效。

## 6. 价值评估（判断）

**有真实价值，但价值不在它自称的地方。**

1. **形式化练习库（高）**：279 条 theorem/13 example 覆盖初等数论、四元数、内积空间、离散微积分、多项式；其中 4 个金文件与 MutualReference 系列可作为 Lean 学习/教学/复用素材。价值是「正确的练习与接口示例」，不是「新定理」。
2. **严谨工程习惯（中高）**：`exact_kuramoto` 的 Fraction+区间包络、`exact_dispersion`/`exact_adapt_gram` 的严格界技术是真正可复用的数值可靠性工具。
3. **证伪与撤回记录（中）**：本地索引明确标出 6 个 rfl 重言式作废，这在同类「宏大理论」项目里少见，应当保留为方法论资产。
4. **叙事与灵感（低-中）**：把投影/读法作为组织教学与联想的线索可以；但现有的「统一」「同构」「优先权」「仿生 AI 产品」叙事会把项目带向不可辩护，必须以 v2 的词典方式降级。
5. **不能算价值的部分**：没有新的数学定理；没有统一 QM/DEC/GR；没有求解 Riemann/Collatz/P vs NP（仓库相关文件只是猜想/骨架）；没有经验验证；没有可工作的透明仿生 AI。

## 7. v2 已做的改动

- 新增 `PAPER_v2_重推版.md`：人读定义→命题→推导→边界的论文形式，含撤回清单。
- 新增 `audit/DICTIONARY.md`：逐词映射到标准数学并裁决。
- 新增 `audit/theorem_ledger.json`（机器可读，279 条）、`audit/AUDIT.md`（文件级）、`audit/THEOREMS.md`（逐条陈述）；生成器 `tools/build_ledger.py`。
- 新增 `lean_audit/V2_ReDerivation.lean`（9 条定理，单独编译 exit 0）：二维读数/相对差完全分解、不可恢复反例、等分求和、E_n 折半递推。
- 重写 `verify_all.py`：一致性自检（JSON 严格、占位符扫描、台账↔磁盘计数、sha 清单）；`tools/make_manifest.py` 全量重算。
- 重写 `README.md` 为 v2；原 README 存档 `archive/README_v1.md`。
- 未删除任何旧文件（保留可追溯）；旧稿在本 README 中统一标注为历史材料。

## 8. 没完成什么（诚实边界）

- 没有逐行人工重证 255 条旧 theorem 的每一步 tactic；证明形态统计是关键词粗筛，最终证据以编译 exit code 和逐条 `proof` 字段为准。
- 没有编译远端快照（只在本地环境编译了本地文件）；远端版本因缺少 `twin-brain/` 等本来也无法按 verify_all 自洽。
- 没有逐条核对 OpenAI 预印本定理，也没有证明或否定「未来可能存在深层对应」；本节只否定现有仓库已给出的证明。
- 没有修复旧研究笔记（`meta-computing/` 中大量「统一/同构/优先」叙述）正文；只在 README 标为历史并用 v2 文件取代口径。要做的话应逐篇加状态头或移入 archive，工作量大。