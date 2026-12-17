# 审核契约 schema（CONTRACT/1 · 2026-12-18）

> 阿余口径：自造审核契约，摆脱外部现成形式依赖；每个契约有定理标注、可证伪（假设/实验形式）；可证伪的才是好的；被什么拦住要看得见。
> 与 seal_write 同源（can_refute 必填）；系统化覆盖大模型子模型/关系/假设。Lean/Mathlib 是兑现证明义务的工具之一，非唯一依赖。

## 契约字段
```
id                  唯一标识
kind                theorem(定理) | relation(连接) | hypothesis(假设) | bridge(桥) | rejected(拒收)
claim               陈述（假设用「我以为/我猜」开头，不写成裸断言）
assumptions[]       假设背景（各自独立成立）
theorem_annotation  { statement, lean_file?, lean_exit?, proof_obligation }  定理标注+证明义务
falsification       { condition(必填), experiment?, refutable(bool) }  证伪条件
status              proven | falsified | blocked | open
blocker             { kind, detail, discharge_path }  拦截（一等公民）
evidence[]          来源坐标
parents[]           衍生自哪些契约
```

## 硬规则（校验器强制）
1. **可证伪必填**：kind=theorem/relation/hypothesis/bridge 必须 falsification.condition 非空且 refutable=true。写不出推翻条件 → rejected（不可证伪拒收）。
   拒收两型：①不可证伪（refutable=false，如 P=NP/证明=1+1）；②被反例证伪（refutable=true 且 status=falsified，如一般投影损失=熵，有 BridgeLn2 反例）。可证伪而被推翻是好事。
2. **拦截显式**：status=blocked/open 必须有 blocker.kind≠none + discharge_path。
3. **状态凭证据**：status=proven 必须 theorem_annotation.lean_exit=0（若有 lean_file）；不由作者断言。
4. **覆盖对照**：claim 的词项必须被 theorem_annotation.statement 覆盖；超出 → coverage_gap（K1 那类）。
5. **拦截分类**：missing_definition(缺定义) | missing_formalization(缺形式化/Mathlib) | missing_experiment(缺实验) | external_conjecture(外部猜想) | coverage_gap(覆盖缺口) | none。

## 拦截 taxonomy（被什么拦住，看得见）
- missing_definition：ω_self/Φ/损失泛函/度规/信道 未定义 → 补定义。
- missing_formalization：Mathlib 缺 GR/QFT/密度矩阵 → 补形式化或公理化 toy。
- missing_experiment：无经验检验 → 设计实验/数值反例搜索。
- external_conjecture：ER=EPR/RT/Jacobson 非共形 是 suggest/proposed → 不能当已证前提。
- coverage_gap：声称超出定理陈述（投影损失=纠缠熵 一般）→ 缩声称或补形式化。


## 参考面（CONTRACT/2 · Lean 是其中一面，非唯一依赖）
每个契约可有多个参考面，审核更方便（多面交叉），缺面可补全：
```
faces[]: { kind, status, artifact, exit?, completable, completion_path }
  kind:   lean | authority | experiment | falsification | definition
  status: available | partial | missing | conjecture
completion: { completable, paths[] }  可补全性 + 补全路径
```
- **lean 面**：Mathlib 形式，编译 exit 0 机检。有则审核最硬；无则标 missing/partial，可补全。
- **authority 面**：权威文献坐标（一手/综述）。conjecture 状态=外部猜想（ER=EPR/RT），非已证前提。
- **experiment 面**：实验/数值反例。可兑现证伪（falsified）。
- **falsification 面**：证伪条件（必填）。不可证伪→拒收。
- **definition 面**：定义。missing_definition 拦截的补全对象。

### 补全（completable）
- missing/partial 面带 completion_path：补定义→toy→一般化；补形式化→Mathlib/公理化；补实验→反例搜索。
- 补全=解锁拦截：missing_formalization 补 lean 面；missing_definition 补 definition 面；missing_experiment 补 experiment 面。
- **Lean 作为参考面**：收入 Lean/Mathlib 形式作机检参考，方便审核；缺的面可补全，不强迫所有契约立刻有 Lean。

### 审核便利
- 多面交叉：lean 面机检 + authority 面来源 + falsification 面可推翻 + experiment 面实证。
- 拦截显式：哪面 missing/partial 一目了然，补全路径明确。
- 状态凭证据：proven 需 lean 面 exit 0（若有）；falsified 需反例/实验；blocked 需拦截+补全路径。
## 与外部形式的关系
- 契约自包含：假设/证明义务/证伪条件/拦截 都在契约内写明，不依赖 Mathlib 现成。
- Lean 兑现：能形式化的用 Lean exit 0 兑现证明义务；不能的标 blocked=missing_formalization，不伪造。
- 实验/反例兑现：证伪条件可由实验/数值反例兑现（falsified 状态）。
- 全透明可审计：每契约有证据坐标+拦截+状态；校验器强制规则；存储外置（契约台账），推导内置（Lean）。

---

## CONTRACT/3 · 语料层 / 判据层（2026-12-18 · P1 + P2 落地）

> 落地文件：`corpus_annotations_v3.json`（人工标注源）→ `build_corpus_layer.py` 合并进 `contracts.json`（schema=CONTRACT/3）→ `COVERAGE_语料层覆盖矩阵_20261218.{md,json}`。
> 纪律：P1 纯登记——不改 status / theorem_annotation / blocker / falsification / evidence / parents / connects；不改 Lean 源。

### 每条契约新增 4 字段

```
corpus_class[]        语料类（可多值，受控词表）：这条契约的根据来自哪类语料
  research_note       内部研究推导/文档（DERIVATION、thread、CAUSAL、PROOF_ROUTE、总账、MR*、number_theory_discrete…）
  authority           外部权威教材/论文/标准事实（Einstein、Carroll、Arnold、N&C、Strogatz、Jaynes、Cover-Thomas、Preskill、Bennett、Regge、Bourbaki…）
  lean_proof          本地 Lean/Mathlib 机检产物（MetaModel.lean、Bridge*.lean、CouplingLift、MutualReference*、Mathlib 定理）
  hypothesis          阿余提出的假设/猜想/口径（尚未成外部定理）
  conjecture          外部未证猜想/提案（RT、ER=EPR、Jacobson、未证 Collatz…）
  experiment          实验/观测数据（当前台账暂无独立实验面，保留类目）
  retraction_record   撤回/复核/审计记录（RECHECK、unified_caliber retracted）

scope                 { regime, domain, outside }  使用范围
  regime: exact       在所列假设内已证的一般陈述（exit 0 或标准定理）
          toy         有限维/低维具体模型实例已证，一般化未做
          conditional 有外部输入或额外条件时已证（如 Bell 约化态输入、等温假设）
          candidate   锚点/半侧已证或待验，整体仍 blocked/open，不冒充已证
          withdrawn   撤回/被证伪，不作定理引用
  domain              在什么对象/假设内成立（必填）
  outside             不在什么范围成立 / 不能外推到哪（必填）

provenance            { origins[], anchor, evidence_indices[], note }  来源
  origins[]           受控词表：authority | research | hypothesis | lean | conjecture | retraction | experiment
  anchor              首要坐标 = evidence[0]（必填）
  evidence_indices[]  指向本契约 evidence[] 的下标（必须都在范围内）

coupling_refs[]       耦合边 id 列表（指向 audit/contract/coupling/*.json 的 edges[].id）
                      未登记 = []（不是 missing）；登记后须双向一致：边两端契约的 coupling_refs 都含该边 id
```

### 判据卡（P2 · 由 proven 契约派生，不新增状态）

```
判据 = proven 条目 + 六件套（P 命题 / H 假设 / R 范围 / F 证伪 / L Lean 坐标 / S 来源）
  P { claim, statement }
  H assumptions[]
  R { regime, domain, outside }           ← 取 CONTRACT/3 的 scope
  F { condition, refutable }               ← 取 falsification
  L { file, theorems, exit, raw }          ← 取 theorem_annotation.lean_file / lean_exit
  S { corpus_class[], origins[], anchor, evidence[] }
派生文件：audit/contract/criteria.json（机读）+ audit/contract/CRITERIA_判据卡索引_20261218.md（人读）
硬规则：proven 32 条六件套任一为空 = FAIL；非 proven 不生成判据卡（列 blocked/open/rejected，不冒充）。
```

### 耦合记录（P3 · 试点链）

```
文件：audit/contract/coupling/<chain_id>.json（schema=COUPLING/1）
字段：chain, joint_theorem {file,name,line,exit}, edges[]
边：{ id, from, to, type, shared_object, statement, witness {file,name,line,exit}, boundary, falsification, status }
  type ∈ same_object | same_axiom_special_case | shared_intersection_model | analogy_only
  status ∈ proven | blocked；两端的契约必须 status=proven（判据卡存在）
  见证定理必须在该 Lean 文件里按名检索命中（theorem/lemma <name>），exit=0 取日志/实测
  双向登记：两端契约 coupling_refs 含该边 id
```

### 校验器 v3（validate_contracts.py）强制项

- 旧硬规则全部保留（可证伪必填、拦截显式、状态凭证据、面状态合法…）。
- 新增：schema 必须 CONTRACT/3；每条契约 corpus_class 非空且词表内；scope.regime 词表内且 domain/outside 非空；provenance.origins 词表内且 anchor 非空、evidence_indices 在范围内且非空；coupling_refs 为 list 且每个 id 在耦合文件中存在并双向一致。
- 新增：耦合文件逐边校验（端点 proven、type 合法、见证定理在 Lean 源中按名命中、boundary/falsification 非空）。
- 悬空引用（parents/connects 指向不存在的契约 id）目前只报 WARN（已知 S4-accel/S6-thermo 缺契约），不掩盖。

### CONTRACT/3.1 · L0 更新 + 层 S 形状索引（2026-12-18 晚）

- 契约台账补 2 条：`S4-accel`（MetaModel.lean:accel_exp）、`S6-thermo`（MetaModel.lean:gibbs_detailed_balance/gibbs_zero_beta_entropy）；**49 条 / proven 34**；悬空引用 0。
- `lean_shape_index.json`（**SHAPE/1**）：启发式 Lean 陈述形状索引（不是语义等价）：每条 theorem/lemma 记 `binders / hypotheses / conclusion / conclusion_shape / typeclasses / mathlib_hits / project_constants / model_tags`。
- `query.py` 新形状筛选：`--shape / --model / --mathlib / --const / --hyp / --like`；候选相似只是线索，升级为耦合边仍需联合声明 Lean exit 0。
- 旧硬规则里固定的数目（32 proven）不再写死：校验器以实际 status 计算。

### 口径修订（2026-12-18，阿余）：推导记录为主体；Lean / 权威为参考

- **推导记录是主体**：命题 P / 假设 H / 规则·步骤 D（每步依据+中间式）/ 结论 C / 边界 R / 证伪 F / 正反例。见 `DERIVATION_RECORD_形式_20261218.md`。
- **Lean 产物不降级**：它是**一次形式化推导的参考**——把它的命题（theorem 结论）、假设（binders/hypotheses/typeclasses）、规则（Lean 推理规则 + tactics/引理）、结论写清；同时写明它只覆盖推导的哪几步。
- **权威同样是参考（高价值）**：按同一四段式登记原文的命题/假设/规则/结论 + 坐标 + 级别；引用要带原文自己的假设。
- **硬门修订**：原「proven 必须 theorem_annotation.lean_exit=0」取消；proven 的硬门改为推导记录骨架非空（claim / assumptions / statement / scope.domain / falsification.condition）。Lean exit 0 不再是状态判据，只在参考面里说明。
- 旧文里的「Lean 是其中一面，非唯一依赖」（CONTRACT/2）继续有效；「Lean 事后验证」的旧表述改为「Lean 作为形式化参考」。
