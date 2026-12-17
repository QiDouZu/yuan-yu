# 推导记录 · EXT-unruh

> 自动派生（来自 derivation_records.json / contracts.json；结构化记录，待人逐字复核）。

## 命题 P

Unruh/Rindler ↔ 观测者自判、频率—温度（加速观测者读数依赖参考系）

形式语句：加速读数 exp(−aτ) 运动学接口已证；温度 T=aℏ/2πckB 未形式化

## 假设 H（模型 / 范围）

- QFT Minkowski
- 匀加速Rindler楔
- Bogoliubov

scope.regime: toy

domain: 仅运动学接口已证：加速读数 exp(−aτ)、固有时（finite toy）

## 规则 / 步骤（形式化参考：命题 ← 假设 ⇒ 规则 ⇒ 结论）

### accel_exp（bridge_20261218/MetaModel.lean:101）
- P 命题：accelReading a τ ω₀ = ω₀ * Real.exp (-(a * τ))
- H 假设：binders=(a τ ω₀ : ℝ)；hypotheses=[]；typeclasses=[]；model_tags=['real']
- R 规则：style=tactic；tactics=['ring', 'rw', 'calc', 'unfold']；lemmas_used=[]；mathlib_hits=['Real.', 'Real.exp']
- C 结论：accelReading a τ ω₀ = ω₀ * Real.exp (-(a * τ))

### worldline_proper_time（bridge_20261218/MetaModel.lean:392）
- P 命题：worldlineX a τ ^ 2 - worldlineT a τ ^ 2 = 1 / a ^ 2
- H 假设：binders=(a τ : ℝ) (ha : a ≠ 0)；hypotheses=[{'name': 'ha', 'type': 'a ≠ 0'}]；typeclasses=[]；model_tags=['real']
- R 规则：style=tactic；tactics=['field_simp', 'rw', 'calc', 'unfold']；lemmas_used=[]；mathlib_hits=[]
- C 结论：worldlineX a τ ^ 2 - worldlineT a τ ^ 2 = 1 / a ^ 2

## 结论 C

加速读数 exp(−aτ) 运动学接口已证；温度 T=aℏ/2πckB 未形式化

## 边界

Unruh 温度 T=aℏ/2πckB 需 QFT/Bogoliubov，未形式化；非 QFT 不适用

## 证伪条件

非匀加速/非QFT不适用；探测器不进热谱（假设内）

## 正例

worldline_proper_time：x²−t²=1/a²（双曲世界线）；accel_exp toy。

---

Lean 形式化参考：见上（P/H/R/C）。它是推导的一次形式化参考，不是门槛。
