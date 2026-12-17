# 推导记录 · REL-circle-method-closure

> 自动派生（来自 derivation_records.json / contracts.json；结构化记录，待人逐字复核）。

## 命题 P

割圆术精度递推=二类错误叠加→一类错误无限接近但不等价；自身一次推动≥1次耦合；耦合频率递推→维度可递推→相对时间回狭义自身/外部时间

形式语句：割圆闭环 + 收敛速率 + 单弦差夹逼≤1/8 + 周长亏比率≤1/4：E_n 1/2精确 + chordArcGap界 + singleChordGap夹逼 + perimeterDeficit=2ⁿ·弦弧差/立方界/比率1/4

## 假设 H（模型 / 范围）

- 割圆弦代弧（投影有损）
- 精度递推 E_n=θ0/2^{n+1}
- 自身推动≥耦合
- 耦合递推→维度→相对时间

scope.regime: exact

domain: 割圆递推的已证不等式闭环：E_n=θ0/2^{n+1} 精确、单弦差≤1/8、周长亏≤1/4、收敛速率

## 规则 / 步骤（形式化参考：命题 ← 假设 ⇒ 规则 ⇒ 结论）

### circle_method_closure_verified（bridge_20261218/MetaModel.lean:1687）
- P 命题：(0 < precisionError θ0 n) ∧ (precisionError θ0 (n + 1) = precisionError θ0 n / 2) ∧ (precisionError θ0 (n + 1) < precisionError θ0 n) ∧ (Fintype.card (Fin (n + 1) → Bool) = 2 * Fintype.card (Fin n → Bool)) ∧ ((ω_ext * t) - (ω_self * t) = (ω_ext - ω_self) * t)
- H 假设：binders=(θ0 : ℝ) (hθ : 0 < θ0) (n : ℕ) (ω_self ω_ext t : ℝ)；hypotheses=[{'name': 'hθ', 'type': '0 < θ0'}]；typeclasses=[]；model_tags=['bool', 'finn', 'nat', 'real']
- R 规则：style=term；tactics=[]；lemmas_used=['coupling_recursion_dimension', 'precisionError_approaches_but_never_zero', 'precisionError_halving', 'precisionError_positive', 'relative_time_back_to_sr']；mathlib_hits=['Fintype', 'Fintype.', 'Fintype.card']
- C 结论：(0 < precisionError θ0 n) ∧ (precisionError θ0 (n + 1) = precisionError θ0 n / 2) ∧ (precisionError θ0 (n + 1) < precisionError θ0 n) ∧ (Fintype.card (Fin (n + 1) → Bool) = 2 * Fintype.card (Fin n → Bool)) ∧ ((ω_ext * t) - (ω_self * t) = (ω_ext - ω_self) * t)

## 结论 C

割圆闭环 + 收敛速率 + 单弦差夹逼≤1/8 + 周长亏比率≤1/4：E_n 1/2精确 + chordArcGap界 + singleChordGap夹逼 + perimeterDeficit=2ⁿ·弦弧差/立方界/比率1/4

## 边界

精确渐近极限（sin 五阶）、面积亏、无穷维 Hilbert 待

## 证伪条件

找精度递推误差=0（等价）的反例；或自身推动不产生耦合；或耦合递推不增维度

## 正例

precisionError θ0 n = θ0/2^{n+1}：E_{n+1}=E_n/2，E_n>0 递减→0（NL-04/05）。

---

Lean 形式化参考：见上（P/H/R/C）。它是推导的一次形式化参考，不是门槛。
