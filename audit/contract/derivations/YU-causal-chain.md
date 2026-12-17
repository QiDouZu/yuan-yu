# 推导记录 · YU-causal-chain

> 自动派生（来自 derivation_records.json / contracts.json；结构化记录，待人逐字复核）。

## 命题 P

二类(自判丢ω_self)→错认ω_ext为自身→一类(错参考系读高维只得影子)——因果序，非统计

形式语句：mis_hides_drift_and_loses_self（模型内蕴含）

## 假设 H（模型 / 范围）

- 线性相位
- 自项不可见(构造性)
- Φ_mis=频率替换
- 读数=外部相位

scope.regime: toy

domain: 线性相位 + 自项不可见 + Φ_mis=频率替换 + 读数=外部相位的 toy 因果序（mis_hides_drift_and_loses_self）

## 规则 / 步骤（形式化参考：命题 ← 假设 ⇒ 规则 ⇒ 结论）

### mis_hides_drift_and_loses_self（bridge_20261218/BridgeObserver.lean:63）
- P 命题：(∀ t, misRel s t = s.φe - s.φs) ∧ (∃ t, trueRel s t ≠ s.φe - s.φs) ∧ (∃ s₁ s₂ : ObsState, s₁ ≠ s₂ ∧ ∀ t, reading s₁ t = reading s₂ t)
- H 假设：binders=(s : ObsState) (h : s.ωe ≠ s.ωs)；hypotheses=[{'name': 'h', 'type': 's.ωe ≠ s.ωs'}]；typeclasses=[]；model_tags=[]
- R 规则：style=tactic；tactics=['linarith', 'rw', 'refine', 'use', 'apply', 'intro']；lemmas_used=['misRel_no_drift', 'reading_noninjective', 'trueRel_drift']；mathlib_hits=[]
- C 结论：(∀ t, misRel s t = s.φe - s.φs) ∧ (∃ t, trueRel s t ≠ s.φe - s.φs) ∧ (∃ s₁ s₂ : ObsState, s₁ ≠ s₂ ∧ ∀ t, reading s₁ t = reading s₂ t)

### obs_entropy_relation（bridge_20261218/MetaModel.lean:218）
- P 命题：H2 (1 / 2) (1 / 2) = Real.log 2 ∧ obsReading ⟨0, ωe, 0, φe⟩ t = obsReading ⟨1, ωe, 0, φe⟩ t ∧ (1 / 2 * L) / (1 / 2 * L + 1 / 2 * L) = 1 / 2
- H 假设：binders=(ωe φe t : ℝ) (L : ℝ) (hL : L ≠ 0)；hypotheses=[{'name': 'hL', 'type': 'L ≠ 0'}]；typeclasses=[]；model_tags=['real']
- R 规则：style=term；tactics=[]；lemmas_used=['H2_half_ln2', 'obs_self_posterior_eq_prior', 'reading_blind_to_self']；mathlib_hits=['Real.', 'Real.log']
- C 结论：H2 (1 / 2) (1 / 2) = Real.log 2 ∧ obsReading ⟨0, ωe, 0, φe⟩ t = obsReading ⟨1, ωe, 0, φe⟩ t ∧ (1 / 2 * L) / (1 / 2 * L + 1 / 2 * L) = 1 / 2

## 结论 C

mis_hides_drift_and_loses_self（模型内蕴含）

## 边界

一般 ω_self/Φ/高维 H 未定义；不作统计因果推断

## 证伪条件

找自判丢自身项后仍完全恢复高维状态的系统；或二类不导致读数变化

## 正例

ObsState ωs=0,ωe=1,φs=0,φe=0：misRel≡0（无漂移）而 trueRel=t≠0；读数对 ωs 不敏感。

---

Lean 形式化参考：见上（P/H/R/C）。它是推导的一次形式化参考，不是门槛。
