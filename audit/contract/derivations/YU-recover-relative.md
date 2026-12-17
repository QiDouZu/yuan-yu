# 推导记录 · YU-recover-relative

> 自动派生（来自 derivation_records.json / contracts.json；结构化记录，待人逐字复核）。

## 命题 P

投影丢相对，补回相对差 D 可完全重建（正切耦合恢复精确）

形式语句：lift(proj x)(rel x)=x ∧ L∘R≠id

## 假设 H（模型 / 范围）

- ℚ² 均值投影
- 相对差 rel=y−x

scope.regime: exact

domain: ℚ² 均值投影 proj=(x+y)/2、相对差 rel=y−x：lift(proj)(rel)=id，补差可完全重建

## 规则 / 步骤（形式化参考：命题 ← 假设 ⇒ 规则 ⇒ 结论）

### couple_reconstructs（lean_audit/CouplingLift.lean:26）
- P 命题：lift (proj (a, b)) (rel (a, b)) = (a, b)
- H 假设：binders=(a b : ℚ)；hypotheses=[]；typeclasses=[]；model_tags=['rat']
- R 规则：style=tactic；tactics=['unfold', 'ring_nf']；lemmas_used=[]；mathlib_hits=[]
- C 结论：lift (proj (a, b)) (rel (a, b)) = (a, b)

### L_PD（lean_audit/V2_ReDerivation.lean:34）
- P 命题：L (P p) (D p) = p
- H 假设：binders=(p : ℚ × ℚ)；hypotheses=[]；typeclasses=[]；model_tags=['rat']
- R 规则：style=tactic；tactics=['simp', 'ring', 'ext']；lemmas_used=[]；mathlib_hits=[]
- C 结论：L (P p) (D p) = p

## 结论 C

lift(proj x)(rel x)=x ∧ L∘R≠id

## 边界

一般维度/一般线性投影未形式化

## 证伪条件

找补差后仍不可重建的反例（已证可重建）

## 正例

(a,b)=(1,2)：proj=3/2, rel=1 → lift(3/2,1)=(1,2)（couple_reconstructs）。

---

Lean 形式化参考：见上（P/H/R/C）。它是推导的一次形式化参考，不是门槛。
