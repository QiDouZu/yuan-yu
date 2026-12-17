# 推导记录 · S1-phase

> 自动派生（来自 derivation_records.json / contracts.json；结构化记录，待人逐字复核）。

## 命题 P

自由线性相位：相位差恒定 ⟺ ω₁=ω₂

形式语句：(∀t, phaseDiff p t = φ₁−φ₂) ↔ ω₁=ω₂

## 假设 H（模型 / 范围）

- θᵢ=ωᵢt+φᵢ
- 无耦合
- ℝ

scope.regime: exact

domain: ℝ 上自由线性相位 θᵢ=ωᵢt+φᵢ，无耦合（phase_lock_iff）

## 规则 / 步骤（形式化参考：命题 ← 假设 ⇒ 规则 ⇒ 结论）

### phase_lock_iff（bridge_20261218/MetaModel.lean:41）
- P 命题：(∀ t, phaseDiff p t = p.φ₁ - p.φ₂) ↔ p.ω₁ = p.ω₂
- H 假设：binders=(p : Phase)；hypotheses=[]；typeclasses=[]；model_tags=[]
- R 规则：style=tactic；tactics=['simp', 'ring', 'linarith', 'constructor', 'intro', 'have']；lemmas_used=[]；mathlib_hits=[]
- C 结论：(∀ t, phaseDiff p t = p.φ₁ - p.φ₂) ↔ p.ω₁ = p.ω₂

## 结论 C

(∀t, phaseDiff p t = φ₁−φ₂) ↔ ω₁=ω₂

## 边界

耦合振子、非线性相位、量子相位不在此定理内

## 证伪条件

在假设内找相位差恒定但 ω₁≠ω₂ 的反例（Lean 已证不存在）

## 正例

取 ω₁=ω₂=1, φ₁=φ₂=0：phaseDiff ≡ 0 恒定（同频 ⟺ 相位差恒定，正例）。

---

Lean 形式化参考：见上（P/H/R/C）。它是推导的一次形式化参考，不是门槛。
