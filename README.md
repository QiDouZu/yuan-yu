# 元语 v3 · 大模型推导卷版（Meta Computing · integrated derivation edition）

> **口径（阿余 2026-12-18）**：**推导记录是主体**——命题 / 假设 / 规则（每一步凭什么）/ 结论 / 边界 / 证伪 / 正反例。**Lean 产物不降级**：它是一次**形式化推导的参考**，同样按「命题 / 假设 / 规则 / 结论」表述；**权威（文献·实验·标准）也按同样形式，是高价值参考**。参考是参考，不是门槛。见 [audit/contract/DERIVATION_RECORD_形式_20261218.md](audit/contract/DERIVATION_RECORD_形式_20261218.md)。

> 2026-12-18 · 原口径与署名：阿余 · 本版以《大模型推导卷（第一版）》为纲重写主入口。
> 状态：**v3.0，推导卷版**。理论为主；五态/元语口径为可选落地标注（能用就用、不能就换）。这不是「统一数学物理」的完成稿——已证的、待验的、被证伪的，下面分开写清楚。

## 一句话

**底层 = 切（唯一原语）；上层 = 参考系与参照物的变化。** 把七个各自独立成立的子模型（相位、投影、观测者、加速、熵、热力学、DEC）装进一个「大模型」：每个子模型只用自己的假设独立成立，之间的关系是**定理**而不是字段命名；再按大模型整合方法分层推理，产出七条整合链。

## 大模型整合方法（阿余确立，本阶段核心）

**小模型当参考依据 → 结构耦合整合 → 整合过程即证伪（查连接覆盖）→ 分层推理推新结论。** 不是往清单里加孤立定理，而是用大模型整合已有结论、再分层推出新结论。

## 先读这些（当前口径）

| 文件 | 内容 |
|---|---|
| [bridge_20261218/META_大模型推导卷_20261218.md](bridge_20261218/META_大模型推导卷_20261218.md) | **总入口**：§0–§14 推导骨架、逐环权威证据、Lean 坐标、诚实分界、余 frontier |
| [bridge_20261218/MetaModel.lean](bridge_20261218/MetaModel.lean) | **大模型本体**：225 定理，exit 0，0 sorry/admit/axiom，0 顶层 rfl；自包含 |
| [audit/contract/contracts.json](audit/contract/contracts.json) | **契约台账 49 条**（proven 34 / blocked 4 / open 7 / falsified 4）；已补 S4-accel / S6-thermo，悬空引用 0 |
| [audit/contract/validate_contracts.py](audit/contract/validate_contracts.py) · [CONTRACT_审核契约_schema.md](audit/contract/CONTRACT_审核契约_schema.md) | 契约校验器（FAILS: 0）与 schema：可证伪必填、拦截显式、状态凭证据 |
| [audit/contract/README_框架层_v0_20261218.md](audit/contract/README_框架层_v0_20261218.md) | **框架层 v0（P1–P4 已落地）**：语料层 CONTRACT/3 → 判据卡 → 耦合试点 → framework.json + query.py；实测与缺口 |
| [audit/contract/criteria.json](audit/contract/criteria.json) · [CRITERIA_判据卡索引_20261218.md](audit/contract/CRITERIA_判据卡索引_20261218.md) | **判据层**：proven 32 条六件套判据卡（P/H/R/F/L/S）+ 依赖图 |
| [audit/contract/framework.json](audit/contract/framework.json) · [query.py](audit/contract/query.py) | **透明框架 v0**：49 节点 / 196 边 / 20 耦合边（7 个文件）；查询 `--id/--theorem/--corpus-class/--status/--refs`；**形状筛选** `--shape/--model/--mathlib/--const/--hyp/--like`（读 lean_shape_index.json） |
| [audit/contract/lean_shape_index.json](audit/contract/lean_shape_index.json) | **层 S · Lean 陈述形状索引**（SHAPE/1）：88 个 .lean 文件 / 547 条 theorem/lemma（含 ObservationGeneral.lean、CouplingBellLoss.lean、CollatzFinite.lean） 的 binders、假设、结论形状、类型类、Mathlib 命中、项目常量、模型标签（启发式，仅筛选/候选） |
| [audit/contract/references.json](audit/contract/references.json) | **层 R · 引用记录**（REFERENCES/1）：201 条 evidence → 类型化引用（lean_local/mathlib/authority/external_conjecture/internal_hypothesis/audit_record/lean_module/internal_derivation）+ **251 个 Lean 原子**（191 theorem + 58 def + 2 structure，含 22 个缩写经 ALIASES 上下文映射 aliased_from）逐个解析到 file:line；未解析=0 |
| [audit/contract/reasoning.json](audit/contract/reasoning.json) | **L2 推理谱系**（REASONING/1）：7 条 INT 链 × 4 步（参考 → 共享结构 → 分层结论+Lean 联合定理 → 证伪分界） |
| [audit/contract/explanations.json](audit/contract/explanations.json) · [build_explanations.py](audit/contract/build_explanations.py) | **解释层**（EXPLAIN/1）：49 条每条 = 假设模型（scope+assumptions+Lean binders/hypotheses/typeclasses/model_tags）+ 推导（Lean proof block 的 tactic/引理/证明风格，或推理链步骤）+ 正例/反例说明 + 分界 + blocker；`query.py --explain <id>` |
| [audit/contract/derivation_records.json](audit/contract/derivation_records.json) · [lean_forms.json](audit/contract/lean_forms.json) · [build_derivation_records.py](audit/contract/build_derivation_records.py) | **推导记录 + Lean 四段式形式**（DERIVATIONS/1 · LEAN_FORMS/1）：49 条契约的推导记录（P/H/L 形式化参考 C/边界/证伪/正例反例）；**547 条 shape 定理/引理全部翻成「命题 P / 假设 H / 规则 R / 结论 C」**（**547/547 条 R 都从源 proof block 抽了 tactics/proof_style/lemmas_used/proof_lines**）；`query.py --derivation <id>` / `--lean-form <name>`；contracts 每条已带 `derivation_ref` |
| [audit/contract/redrill_tickets.json](audit/contract/redrill_tickets.json) · [scan_redrill_tickets.py](audit/contract/scan_redrill_tickets.py) | **重蒸馏票据扫描**（TICKET/1，只提案不改状态）：扫 blocked/open 契约自述里已有反例/证伪措辞 → 出票；首轮 1 张 RT-20261218-01 已由 R-20261218-02 收窄重蒸馏处置（ticket_resolution 记录），现在 **0 张未处置票**；`query.py --tickets` |
| [audit/contract/coupling_candidates.json](audit/contract/coupling_candidates.json) · [propose_couplings.py](audit/contract/propose_couplings.py) | **候选耦合提案**（CANDIDATE/2，不是 proven）：按三维近似结构（model_conditions 0.4 / derivation_process 0.3 / location 0.3）在 proven 契约间提 **36 条候选**（CC-001 已升级，已从候选排除）；`query.py --candidates` |
| [audit/contract/version_ledger.json](audit/contract/version_ledger.json) · [stamp_version.py](audit/contract/stamp_version.py) | **L3 判据级版本锚**（VERSION/1，只追加）：version / time / actor / note / counts / artifacts sha256 |
| [SYNC_POLICY_阶段同步_20261218.md](SYNC_POLICY_阶段同步_20261218.md) · [tools/stage_sync.py](tools/stage_sync.py) | **阶段性同步**：平时不推；里程碑达成才 `stage_sync.py --version ... --apply`；发布树排除 workbench/（误推 23 文件已在 4be7d959 清理） |
| [audit/contract/COVERAGE_语料层覆盖矩阵_20261218.md](audit/contract/COVERAGE_语料层覆盖矩阵_20261218.md) | **语料层覆盖矩阵**：49/49 有 corpus_class+scope+provenance；缺口显式登记 |
| [bridge_20261218/BRIDGE_验明与连接_20261218.md](bridge_20261218/BRIDGE_验明与连接_20261218.md) | 权威验明：假设背景 / 推导过程 / 得到什么 / 得不到什么 |
| [bridge_20261218/SOURCES_证据索引_20261218.md](bridge_20261218/SOURCES_证据索引_20261218.md) | 证据索引：逐环坐标 |
| [PLAN_透明框架_条件与规划_20261218.md](PLAN_透明框架_条件与规划_20261218.md) | **条件与规划（草案 v0.1）**：准入硬门、判据六件套、耦合准入、重蒸馏规程、P0–P6 |
| [transparent_student/README_透明学生_20261218.md](transparent_student/README_透明学生_20261218.md) | **透明学生原型**：强制拦截审计语料 → 蒸馏可读规则学生 → 追踪 |
| [code_criterion/README_沙箱判据_20261218.md](code_criterion/README_沙箱判据_20261218.md) | **沙箱即判据原型**：既有真实沙箱 150 题 → 150 条五态判据记录（σ/R_s/A/θ/φ/K1） |
| [audit/RECHECK_严谨复核_20261218.md](audit/RECHECK_严谨复核_20261218.md) | 前序全量复核：K1–K16 冲突（32 横幅已加）；CALIBER 建议稿 C1–C7 待批 |
| [audit/theorem_ledger.json](audit/theorem_ledger.json) · [audit/THEOREMS.md](audit/THEOREMS.md) | lean_audit 基线台账：79 文件 / 279 定理（本阶段未动） |
| [PAPER_v2_重推版.md](PAPER_v2_重推版.md) | v2 人读论文（审计后重写版，仍为基线材料） |

## 大模型里有什么（S1–S7，各自独立成立）

| 子模型 | 独立假设 | 核心定理（MetaModel.lean） |
|---|---|---|
| S1 相位 Phase | 自由线性相位 θᵢ=ωᵢt+φᵢ，无耦合 | `phase_lock_iff`：相位差恒定 ⟺ ω₁=ω₂ |
| S2 投影 Proj | ℝ² 均值投影 / 粗粒化 | `proj_lift` / `lift_proj_rel` / `proj_noninjective` |
| S3 观测者 Observer | 自项不可见（构造性），读数 = 外部相位 | `reading_captures_external` |
| S4 加速 Accel | 匀固有加速 a，光like，瞬时共动 | `accel_exp`：读数 = ω₀exp(−aτ) |
| S5 熵 Entropy | 二点谱 H₂=−Σp ln p；粗粒化 = 对纤维求和 | `marginal_coarseGrain` / `H2_half_ln2` |
| S6 热力学 | 二能级 Gibbs，β=1/kT | `gibbs_detailed_balance` / `gibbs_zero_beta_entropy` |
| S7 DEC | 离散外微积分 / 单纯对象 ∂²=0；望远镜 | `dec_d_squared` / `tele_sum` / `loss_telescope` |

## 关系是定理（不是字段拼接）

`R_obs_proj` 观测者读数 = 投影非单射的实例；`R_accel_lorentz` 加速读数 = boost 读数；`R_entropy_proj` 边缘熵 = 粗粒化后熵；`R_phase_lorentz` 相对频率差平移不变；`R_dec_cut` / `R_dec_loss` DEC ↔ 切/投影/熵；`R_obs_entropy` 观测者 ↔ 熵（二类错误信息论内核）；`R_lorentz_gr` Lorentz ↔ GR 局部惯性（平坦极限）；`R_phase_entropy` 相位 ↔ 熵；`R_coupling_info` 一次耦合 → 信息交换。

`big_independent_and_related` 证：给定 Big，独立假设各自成立 ∧ 关系同时持有。

## 七条整合链（分层结论与证伪分界）

| 整合链 | 统一结构 | 分层结论 | 证伪分界 |
|---|---|---|---|
| INT-projection-loss-unified | 投影损失 = 读数熵 | 各实例统一 = ln2 | ≠ 经典信息损失 0 |
| INT-time-freq-dimension | 相对时间 = Δω·t | 规范不变量（绝对频率不可读） | ≠ 绝对时间 |
| INT-observation-theory | 观测 = 投影丢自身 | 二类 → 一类统一 | 捕获外部 ≠ 恢复自身 |
| INT-gr-sr-dec | 曲率 = 离散缺陷 | GR 平坦极限 = SR | 全等价 GR=DEC 待验 |
| INT-number-coupling-contraction | 切生维度 / 收缩回 1 | 1 是吸引子循环 | 一般 Collatz 待验 |
| INT-thermo-info-entropy | 熵连接信息-能量-温度 | ln2 = 1 bit = kTln2/kT | 等温 / 平衡假设 |
| INT-three-sides | QM / DEC / 相对论共享切=读法 | Z2 / 投影 / 群作用共享 | 全同构 G7 待验 |

## 数字（实测）

- **MetaModel.lean：225 定理，exit 0，0 sorry/admit/axiom，0 顶层 rfl**（编译日志 `bridge_20261218/logs/MetaModel.lean.log`）。
- **三桥接** `BridgeLn2` / `BridgeAccel` / `BridgeObserver`：全 exit 0（`bridge_20261218/compile_results.json`）。
- **lean_audit 基线：79 文件 / 279 定理**，本阶段未动；审计覆盖合计 **504 定理**。
- **契约 47 条**：proven 32 / blocked 5 / open 7 / falsified 3；校验器输出 `FAILS: 0, VALIDATION: PASS`。
- **静态自检 `verify_all.py`：5/5 PASS**；`sha256sum.txt` 覆盖全部发布文件（条数由 `tools/make_manifest.py` 生成）。

## 诚实分界（证伪形式核心）

- **已证**：各子模型内核 + 七条整合链的具体共享结构 + 割圆三比率（E_n 1/2 精确 / 单弦差 ≤ 1/8 / 周长亏 ≤ 1/4）+ 纠缠熵 = 投影损失的依据（纯态全局熵 0）。
- **待验假设**（立 Prop/契约，不冒充已证）：一般 Collatz（任意态 → 1）、GR=DEC 全等价（Regge 连续极限 → EFE）、全同构 G7、一般涌现 G8、RT 全等价、精确 1/8 渐近（sin 五阶）。
- **拒收**：证明=1+1、P=NP（不可证伪）；一般投影损失=熵（被反例证伪：经典信息损失 0）。

## 口径（不变的部分）

- 五态 = 基底 σ/R_s/A/θ/φ+K1；元语 = 切/读法（同频耦合、观察者视角）。**本阶段口径优先级：理论为主；五态是可选落地标注，能用就用、不能就换；元语口径后续再定；当前大模型不依赖五态。**
- 不宣称「统一数学物理」完成；标准结果不是新发现；外部权威只是锚点不是证明；仅类比不进已证。
- v2 审计仍为基线：撤回的 rfl 重言式（FiveState、GapProof、QMTopology、Relativity、Scratch、LeJEPA 等）保持 DEPRECATED，不计入证据；`lean_audit/` 的 12 条 rfl 已全分类、active 无冒充。
- v3 的 225 定理全部在 `bridge_20261218/`，未改 `lean_audit/` 基线；`bridge_20261218/MetaModel.lean` 自包含，不 import lean_audit。

## 下一步推进（据推导卷 §14.5 + PLAN）

推导卷 §14 是**阶段收尾**，不是终点。下一步分两条线：工程线按 PLAN 走，理论线按推导卷余 frontier 走；两条线都遵守同一条纪律——已证 / 待验假设 / 被证伪分开写，待验只立 Prop + 证伪条件，不冒充已证。

### A. 工程线：透明框架（按 [PLAN_透明框架_条件与规划_20261218.md](PLAN_透明框架_条件与规划_20261218.md) §4）——**P1–P4 已落地，P5 演练已记录（2026-12-18）**

已落地（实测，详见 [框架层 v0 说明](audit/contract/README_框架层_v0_20261218.md)）：

- **P1 语料层**：`contracts.json` 升 CONTRACT/3；49/49 有 corpus_class / scope（regime+domain+outside）/ provenance（origins+anchor+indices）；覆盖矩阵 `COVERAGE_语料层覆盖矩阵_20261218.{md,json}`。
- **P2 判据层**：34/34 proven 成卡（P/H/R/F/L/S 六件套全非空）；L 面 **46 个定理名引用逐个按名命中（41 唯一名）**；依赖图 126 条 proven→proven 边 + 20 条外部引用。V2:34 已解析为 lean_audit/V2_ReDerivation.lean:34 theorem L_PD，criteria 的 unresolved refs = 0。
- **P3→L1 耦合**：7 条 INT 链全部有耦合登记（7 个文件 / **20 条边**：**13 substantive + 7 definitional**）。观察论链 5 条（CPL-OBS-01..05）：01/02/03 经 L1 一般 Hilbert 见证升级为 substantive，04/05 原样；另六链 14 条（只登记 proven 端点之间的边）。联合定理 `observation_chain_integration_verified` exit 0；一般 Hilbert 联合陈述 `obsProj_chain_general`（ObservationGeneral.lean:90）exit 0。
- **P4 透明框架 v0**：`framework.json` 49 节点 / 196 边 / 20 耦合边 / 悬空引用 0；`query.py` 可按 id / 定理名 / 语料类 / 状态 / 依赖闭包查询，并可按 Lean 形状/模型/Mathlib/常量/假设筛选与 --like 相似候选；判据层孤儿 0。
- **P5 重蒸馏演练**：REJ-loss-entropy-general（falsified）桌面演练（触发→影响面仅自身→维持 falsified→留痕），不改任何 status；见 [reevidence_drill_20261218.md](audit/contract/reevidence_drill_20261218.md)。
- 校验：`validate_contracts.py` v3 FAILS 0、**WARN 0（悬空引用已清零）**；`validate_framework.py` PASS；`build_all.py` 一键重建 PASS（含 build_shape_index）。Lean 本轮重跑 `compile_meta.py` → MetaModel.lean exit 0（56812 ms）。
- **层 R（引用记录）已落地**：`references.json` 把 199→201 条 evidence（S2-proj 补 2 条后）全部类型化；primary 分布 internal_derivation 75 / authority 35 / lean_local 49 / internal_hypothesis 15 / audit_record 10 / external_conjecture 9 / mathlib 4 / lean_module 4；**251 个 Lean 原子**（189 theorem + 58 def + 2 structure），其中 22 个原先未解析的缩写 token 已按 ref 上下文映射到真实声明名（`aliased_from` 保留原名，如 verified→kuramoto_verified / landauer_verified、deficit→unify_flat_zero_deficit、z2→unify_three_sides_z2），**未解析 token = 0**。查询：`--ref-summary / --ref-kind / --refs-of / --ref-atom / --unresolved-refs`。
- **L2 推理谱系已落地**：`reasoning.json` 七条 INT 链各 4 步（references → shared_structure → layered_conclusion（Lean 联合定理）→ falsification_boundary）；`query.py --chains / --chain <id>`。只有 INT-observation-theory 有 coupling_edges（5 条），另六条标 `not_registered`（不冒充）。
- **L3 版本锚已落地**：`version_ledger.json` 首条 `v3.0.3-framework-R-L2`（2026-12-17T15:36:44Z，counts 49/34/34/201/227，9 个 artifact sha256）；`stamp_version.py --version ... --note ...` 只追加。
- **S2-proj 覆盖复核已补证**：原 claim 里的「最小性」由 `lean_audit/MutualReference6.lean:orthogonal_cut_loss_minimal`（‖y−starProjection y‖ ≤ ‖y−x‖）承载；「斜投影放大范数」由 `lean_audit/V3_IntermediateLinks.lean:skewProj_expands_norm2`（Q(x,y)=(x+2y,0)，‖(0,1)‖²=1→4）承载；两文件 recompile 日志 exit 0。已追加进 S2-proj 的 evidence（references.json 原子 +2），claim 未改。
- **L1 耦合强化已落地**：新增 [bridge_20261218/ObservationGeneral.lean](bridge_20261218/ObservationGeneral.lean)（compile exit 0 · 16853 ms；8 theorem + 2 def）：观测一般化为实 Hilbert 空间到闭子空间 U 的正交投影 `obsProj U x := U.starProjection x`；`obsProj_eq_zero_of_mem_orthogonal` / `obsProj_add_mem_orthogonal`（自项不可见）/ `obsProj_self_decomp` / `obsProj_self_loss_ne_zero` / `obsProj_noninjective` / `misEstimate` / `misEstimate_fixes_reading` / `misEstimate_wrong` / `obsProj_chain_general`。CPL-OBS-01/02/03 的 witness 换成这些一般维定理（旧 toy 见证留 `witness_toy_previous`）；另六条 INT 链新增耦合文件（投影 2 边、时间 3、GR 2、数论 1、热力学 3、三侧面 3）。**未动 MetaModel.lean（仍 225 定理）与 lean_audit 279 基线；新文件单独计、不混入旧数字。**
- **L4（authority 面）**：新增 [authority_registry.json](audit/contract/authority_registry.json)（AUTHORITY/1，**19→30 条**：原 19 条来自 SOURCES 索引表；补 11 条引用里有但 SOURCES 没列的——Arnold、Cover-Thomas、Preskill、Mashhoon、Regge、Rinaldo、Lalley、Zanchini 带 URL；Wald/MTW、Bourbaki-Orlik-Terao、Archimedes 无 URL 标 `url_status: missing`）。[authority_coverage.json](audit/contract/authority_coverage.json)：authority-flagged 引用 42 条，**匹配 42，未匹配 0**（匹配是 match_keys 关键词，含 1 条 `MetaModel.lean:reggeAction…` 因含 Regge 被误标 authority 的噪声项）。**original_sha256 = null / sha256_status = not_local_unverified**（原文不在本地，未校验原件 sha）。
- **L4 experiment 面（已挂）**：`experiment_registry.json`（EXPERIMENT/1，9 条 NL-01..NL-09 数值/穷举测试，is_proof=false，source_sha256=audit/nl_test_numeric.json）挂到 8 条契约的 faces（kind=experiment, status=available, artifact=audit/nl_test_numeric.json#NL-xx）：S1-phase、YU-cut-orthant、YU-lossy-approx、REL-circle-method-closure、S5-entropy-max、R-ln2-bridge、EXT-lorentz、HYP-general-to-special。`validate_experiment.py` PASS。
- **真重蒸馏演练 R-20261218-01 已做（真实状态变更）**：`U3-general-equation` 由 `blocked`（kind hypothesis）**改判为 `falsified`**（kind rejected）；触发=BridgeLn2 `loss_not_reading_entropy` 反例；影响闭包=仅自身；`reclassification` 留 from/to/trigger；scope.regime candidate→withdrawn。计数 blocked 5→4、falsified 3→4。见 [reevidence_drill_R-01_20261218.md](audit/contract/reevidence_drill_R-01_20261218.md)。
- **解释层 EXPLAIN/1（本轮新增，工具化）**：`build_explanations.py` → `explanations.json`（49 条）+ `validate_explanations.py` PASS。每条含：`assumption_model{assumptions, regime, domain, outside, lean[{theorem,file,line,binders,hypotheses,typeclasses,model_tags}]}`；`derivation{proofs[{theorem,file,start_line,end_line,tactics[],proof_style,lemmas_used[],mathlib_hits[]}], chain_steps?}`；`proof_explanation`（34/34 proven）；`positive_example`（34/34）；`refutation_explanation` + `counterexample`（2 条有显式反例：REJ-loss-entropy-general、U3-general-equation；另 2 条 REJ-* 是「不可证伪拒收」说明）；`boundary`、`blocker`。查询：`query.py --explain S4-accel` / `--explain U3-general-equation`。
- **工具化两件（本轮）**：① `scan_redrill_tickets.py` → `redrill_tickets.json`（TICKET/1）：扫 11 条 blocked/open，按 R1「自述已有反例」出票 **1 张** `RT-20261218-01 → U3-loss-entropy-area`（quote：「一般等式见 U3-general-equation 有反例」），auto_apply=false，只提议人审；② `propose_couplings.py` → `coupling_candidates.json`（CANDIDATE/1）：按 shape index 特征 Jaccard 在 proven 契约间提 **37 条候选耦合**（排除已有依赖/耦合边、同名定理、纯通用 Mathlib 重叠；top: CC-001 EXT-bell-vn~INT-projection-loss-unified 0.70 共享 H2/bellRhoA；CC-002 R-ln2-bridge~YU-causal-chain 0.667 共享 H2；CC-012 U2-type2-to-type1~YU-three-sides-shared 0.5 共享 highDim/readR）。`validate_proposals.py` PASS；query `--tickets` / `--candidates`。
- **CC-001 升级为正式耦合边 CPL-PROJ-03（本轮）**：先检索——`query.py --const bellRhoA` 命中 7 条（bellRhoA_diag/offdiag/is_half_I、bell_reduced_entropy_ln2、bell_verified、unify_entanglement、big_model_integration_verified），`--like bell_verified` 把 `bridge_reduced_reading`（0.75）、`big_model_integration_verified`（0.70）排在前；然后写小定理 `bridge_20261218/CouplingBellLoss.lean:21 cc001_bell_entropy_bridge`（import MetaModel，compile exit 0 · 16831 ms）：`bellReducedEntropy = unifiedProjectionLoss (bellRhoA true true) (bellRhoA false false)` ∧ 两者 = ln2 ∧ bellRhoA 对角=1/2。诚实强度 **definitional**（两定义同为 `H2 (bellRhoA true true) (bellRhoA false false)` + 引 unify_entanglement/bellReducedEntropy_ln2）。登记进 `coupling/INT-projection-loss-unified.json` 的 CPL-PROJ-03（from EXT-bell-vn → to INT-projection-loss-unified，type same_object）；`coupling_promotions.json` 记录；候选 37→36。
- **Lean 形式 → 推导记录四段式翻译（本轮，已落）**：`build_derivation_records.py` → `derivation_records.json`（49 条：34 proven 带 lean_forms、正例/边界/证伪；15 非 proven 只有 P/H/边界/blocker）+ `lean_forms.json`（**547/547 条 theorem/lemma**：P=conclusion，H=binders+hypotheses+typeclasses+model_tags，R=tactics+lemmas_used+mathlib_hits+proof_style（41 条有抽取），C=conclusion）+ `DERIVATIONS_推导记录索引_20261218.md`；`validate_derivations.py` PASS；query 新增 `--derivation <id>` / `--derivations` / `--lean-form <name>`。
- **R 全补齐 + 权威四段式（本轮）**：`build_derivation_records.py` 改为对 547 条**全部**从源 proof block 抽 R（tactics/proof_style/lemmas_used/proof_lines）→ R filled **547/547**（此前 41）；新增 `build_authority_forms.py` → `authority_forms.json`（30 条权威 P/H/R/C；16 条 curated H；其余 `not_extracted_from_original`）；`build_explanations.py` 的 `proof_explanation` 改为按定理名+proof_style+tactics 拼接（不再是模板句）；`contracts.json` 每条加 `derivation_ref: audit/contract/derivation_records.json#<id>`；`validate_authority_forms.py` + `validate_derivations.py` 收紧 R 必填，全 PASS。
- **推导记录 md 补全（本轮）**：`build_derivation_md.py` 为 **34/34 proven 契约**各生成一份 `audit/contract/derivations/<id>.md`（命题 P / 假设 H / 规则·Lean 形式化参考 P←H⇒R⇒C / 结论 C / 边界 / 证伪 / 正例），外加 `derivations/INDEX.md` 与原有 3 份手写样例；`validate_derivations.py` 加校验「每个 proven 必须有 derivations/<id>.md」。权威四段式的 H：30/30 curated（此前 16）。
- **还没做**：authority 原文 sha 仍无法给（原文非本地；3 条无 URL 的靠关键词匹配）；层 S 形状索引是启发式语法索引（不是语义等价）；open/blocked 假设节点不作耦合端点——端点必须 proven，故这些链只连了 proven 那部分。

原计划表（P1–P6）保留如下：


| 阶段 | 做什么 | 交付 | 验收 |
|---|---|---|---|
| P1 语料层 | 契约 schema 升级（CONTRACT/3）：增 corpus_class / scope / provenance / coupling_refs；先备份旧文件 | 新 schema + 47 条覆盖矩阵 | 47/47 有语料类与范围（缺的显式标 blocked）；validator PASS |
| P2 判据层 | 为 proven 32 条生成判据卡（P 命题 / H 假设 / R 范围 / F 证伪 / L Lean 坐标 / S 来源）+ 依赖图 | `audit/contract/criteria.json` + 可读索引 | 32/32 卡齐；可按 id / 定理名 / 语料类查询 |
| P3 耦合试点 | 选一条整合链（建议先 INT-observation-theory 或 INT-projection-loss-unified），每条边登记「两端判据 + 共享对象 + 联合定理 Lean 坐标 + 证伪分界」 | 1 条链的耦合记录 | 联合陈述 exit 0；缺的标 blocked 回候选关系 |
| P4 透明框架 v0 | 节点 + 边的机读框架 + 指回查询 | 框架 json + 查询脚本 | 抽查 ≥10 节点全部指回；判据层孤儿 0 |
| P5 重蒸馏演练 | 拿一条 blocked / falsified 走回炉（触发 → 影响面 → 动作 → 留痕） | 演练记录 + 状态变更 | 重跑 validator PASS |
| P6 学习层（远） | 带标注语料接学习 / 推理 | 待定 | 指标待定；**现在不做** |

### B. 理论线：推导卷 §14.5 余 frontier（全部是「待验 / 待做」，不是已证）

- 一般 n×n 算符偏迹 / 非对角密度矩阵（Mathlib 缺）→ 先把 Density2 推广到 n 维。
- Regge 连续极限 → EFE；GR = DEC 全等价（契约 HYP-gr-dec-topology）。
- 一般 Collatz / 任意态 → 1（HYP-general-to-special 的一般形式；可证特例 2ⁿ→1、1→4→2→1、奇数 3/5/7→1 已证）。
- 全同构 G7 映射 φ、一般涌现 G8、RT 全等价、精确 1/8 渐近（sin 五阶）。
- 自动结构匹配算法；非平衡 / 非广延热力学。
- 审计留痕补齐：0 sorry / 0 顶层 rfl 是全量扫描；逐条人读审在卷里只声明到 158 定理（§13.7），158 → 225 新增 67 条的逐条审记录待补。
- 元语口径（切 = 同频 = 读法）待阿余后续定；五态可选落地标注不阻塞理论线。

### C. 要阿余点头的两件事（PLAN §7）

1. 是否按 P0 → P5 这个顺序开；
2. P3 先选哪条整合链试点。

## 复现

环境见 [frozen/toolchain.json](frozen/toolchain.json)（Lean 4.36.0 + Mathlib 4.36.0、Python 路径）。

```powershell
python verify_all.py                 # 静态自检 5 项
python tools/make_manifest.py        # 改完文件后重生成 sha256sum.txt
python bridge_20261218/compile_meta.py      # 编译 MetaModel.lean（exit 0）
python bridge_20261218/compile_bridges.py   # 编译三桥接
python audit/contract/validate_contracts.py # 契约校验器
```

## 目录

- `bridge_20261218/`：**本阶段主产物**——推导卷、MetaModel.lean、三桥接、证据索引、编译脚本。
- `audit/`：v2 审计产物 + 本轮复核（RECHECK）与契约台账 `audit/contract/`。
- `lean_audit/`：v2 基线 79 个 Lean 文件 / 279 定理（未动）。
- `exact/`：有理 / 区间精确计算件；`tools/`：台账、自检与清单生成器；`frozen/`：冻结口径。
- `meta-computing/`、`twin-brain/`、`jepa_repro/`：历史研究材料，结论以本 README 与推导卷分界为准。
- `archive/README_v1.md`、`archive/README_v2_审计版_20261218.md`：旧版 README 存档。

## 致谢与边界

把判断写成可证伪形式、把证明核心落到 Lean/Mathlib、用 Fraction 做严格区间——这些保留。v3 改的只是主入口：从「审计后重写」推进到「大模型整合」——可证的给出 Lean 坐标与 exit 0，待验的立假设写证伪条件，不可证伪的拒收。
