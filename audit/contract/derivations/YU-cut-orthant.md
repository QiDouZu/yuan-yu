# 推导记录 · YU-cut-orthant

> 自动派生（来自 derivation_records.json / contracts.json；结构化记录，待人逐字复核）。

## 命题 P

切=数学面切（轴切/超平面切）：n 轴→2ⁿ 开卦限，两两不交，非零点恰属一个；维度=轴数=切次数（有定义，无损原型）

形式语句：card(Fin n→Bool)=2^n ∧ Disjoint(orthant s)(orthant t) ∧ covers(hx)

## 假设 H（模型 / 范围）

- ℝⁿ 坐标轴
- 开卦限 sign(x)
- xᵢ≠0
- 维度=轴数（面切次数）

scope.regime: exact

domain: ℝⁿ 坐标轴、开卦限 sign(x)、xᵢ≠0：n 轴→2ⁿ 开卦限两两不交且覆盖；维度=轴数=切次数（定义层）

## 规则 / 步骤（形式化参考：命题 ← 假设 ⇒ 规则 ⇒ 结论）

### axis_cut_doubles（lean_audit/MutualReference8.lean:23）
- P 命题：Fintype.card (Fin n → Bool) = 2 ^ n
- H 假设：binders=(n : ℕ)；hypotheses=[]；typeclasses=[]；model_tags=['bool', 'finn', 'nat']
- R 规则：style=tactic；tactics=['rw']；lemmas_used=[]；mathlib_hits=['Fintype', 'Fintype.', 'Fintype.card']
- C 结论：Fintype.card (Fin n → Bool) = 2 ^ n

### orthant_disjoint（lean_audit/MutualReference8.lean:28）
- P 命题：Disjoint (orthant n s) (orthant n t)
- H 假设：binders={n : ℕ} (s t : Fin n → Bool) (h : s ≠ t)；hypotheses=[{'name': 'h', 'type': 's ≠ t'}]；typeclasses=[]；model_tags=['bool', 'finn', 'nat']
- R 规则：style=tactic；tactics=['simp', 'linarith', 'exact', 'rw', 'apply', 'cases', 'rcases', 'intro', 'have']；lemmas_used=[]；mathlib_hits=[]
- C 结论：Disjoint (orthant n s) (orthant n t)

### orthant_covers（lean_audit/MutualReference8.lean:52）
- P 命题：∃ s : Fin n → Bool, x ∈ orthant n s
- H 假设：binders={n : ℕ} (x : Fin n → ℝ) (hx : ∀ i, x i ≠ 0)；hypotheses=[{'name': 'hx', 'type': '∀ i, x i ≠ 0'}]；typeclasses=[]；model_tags=['bool', 'finn', 'nat', 'real']
- R 规则：style=tactic；tactics=['simp', 'refine', 'intro', 'have']；lemmas_used=[]；mathlib_hits=[]
- C 结论：∃ s : Fin n → Bool, x ∈ orthant n s

## 结论 C

card(Fin n→Bool)=2^n ∧ Disjoint(orthant s)(orthant t) ∧ covers(hx)

## 边界

物理/本体论解释不在形式定理内

## 证伪条件

假设内找点同属两卦限或非零点不属任一（已证不存在）

## 正例

n=2：Fin 2→Bool 4 个卦限；x=(1,−1) 属符号 (+,−) 的卦限。

---

Lean 形式化参考：见上（P/H/R/C）。它是推导的一次形式化参考，不是门槛。
