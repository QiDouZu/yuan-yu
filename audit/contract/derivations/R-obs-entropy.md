# 推导记录 · R-obs-entropy

> 自动派生（来自 derivation_records.json / contracts.json；结构化记录，待人逐字复核）。

## 命题 P

自项不可见 ⇒ 读数零信息 ⇒ 自项熵 ln2 不减（二类信息论内核）

形式语句：H2(1/2,1/2)=ln2 ∧ reading_blind ∧ posterior=prior

## 假设 H（模型 / 范围）

- 二点先验
- 常似然
- 自项不可见

scope.regime: toy

domain: 二点先验(1/2,1/2)+常似然+自项不可见：后验=先验、读数盲、自项熵 ln2 不减

## 规则 / 步骤（形式化参考：命题 ← 假设 ⇒ 规则 ⇒ 结论）

### obs_entropy_relation（bridge_20261218/MetaModel.lean:218）
- P 命题：H2 (1 / 2) (1 / 2) = Real.log 2 ∧ obsReading ⟨0, ωe, 0, φe⟩ t = obsReading ⟨1, ωe, 0, φe⟩ t ∧ (1 / 2 * L) / (1 / 2 * L + 1 / 2 * L) = 1 / 2
- H 假设：binders=(ωe φe t : ℝ) (L : ℝ) (hL : L ≠ 0)；hypotheses=[{'name': 'hL', 'type': 'L ≠ 0'}]；typeclasses=[]；model_tags=['real']
- R 规则：style=term；tactics=[]；lemmas_used=['H2_half_ln2', 'obs_self_posterior_eq_prior', 'reading_blind_to_self']；mathlib_hits=['Real.', 'Real.log']
- C 结论：H2 (1 / 2) (1 / 2) = Real.log 2 ∧ obsReading ⟨0, ωe, 0, φe⟩ t = obsReading ⟨1, ωe, 0, φe⟩ t ∧ (1 / 2 * L) / (1 / 2 * L + 1 / 2 * L) = 1 / 2

## 结论 C

H2(1/2,1/2)=ln2 ∧ reading_blind ∧ posterior=prior

## 边界

一般 ω_self/Φ 与连续/高维先验未定义，不外推

## 证伪条件

找自项不可见但读数减少自项熵的反例（toy 内已证不存在）

## 正例

ωs∈{0,1}、同一 ωe,φe：读数相同 → 后验=先验=1/2，自项熵 ln2 不减。

---

Lean 形式化参考：见上（P/H/R/C）。它是推导的一次形式化参考，不是门槛。
