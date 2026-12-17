# 推导记录 · S5-entropy-max

> 自动派生（来自 derivation_records.json / contracts.json；结构化记录，待人逐字复核）。

## 命题 P

二点熵 H(p,1−p)≤ln2，均匀取最大

形式语句：binEntropy p ≤ Real.log 2

## 假设 H（模型 / 范围）

- 0<p<1
- Shannon 自然对数

scope.regime: exact

domain: 二点分布 p∈(0,1)，自然对数 Shannon 熵 H(p,1−p)≤ln2，p=1/2 取等

## 规则 / 步骤（形式化参考：命题 ← 假设 ⇒ 规则 ⇒ 结论）

### binEntropy_max（bridge_20261218/MetaModel.lean:302）
- P 命题：binEntropy p ≤ Real.log 2
- H 假设：binders=(p : ℝ) (hp0 : 0 < p) (hp1 : p < 1)；hypotheses=[{'name': 'hp0', 'type': '0 < p'}, {'name': 'hp1', 'type': 'p < 1'}]；typeclasses=[]；model_tags=['real']
- R 规则：style=tactic；tactics=['simp', 'ring', 'linarith', 'field_simp', 'rw', 'norm_num', 'positivity', 'have']；lemmas_used=['H2_half_ln2']；mathlib_hits=['Real.', 'Real.log']
- C 结论：binEntropy p ≤ Real.log 2

## 结论 C

binEntropy p ≤ Real.log 2

## 边界

多点/连续分布的最大熵不在此定理内

## 证伪条件

找 p 使 H(p,1−p)>ln2（已证不存在）

## 正例

p=1/2：binEntropy(1/2)=ln2 取最大（NL-06 数值核对）。

---

Lean 形式化参考：见上（P/H/R/C）。它是推导的一次形式化参考，不是门槛。
