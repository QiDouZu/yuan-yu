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