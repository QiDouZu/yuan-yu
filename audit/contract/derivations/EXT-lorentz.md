# 推导记录 · EXT-lorentz

> 自动派生（来自 derivation_records.json / contracts.json；结构化记录，待人逐字复核）。

## 命题 P

Lorentz/Poincaré ↔ 相对频率、Doppler、惯性参考系

形式语句：boost 保 s²；Doppler exp；速度合成 tanh

## 假设 H（模型 / 范围）

- 平直闵氏
- 惯性系
- c 不变

scope.regime: toy

domain: 平直闵氏、惯性系、c 不变：1+1 boost 保 s²、Doppler exp、速度合成 tanh

## 规则 / 步骤（形式化参考：命题 ← 假设 ⇒ 规则 ⇒ 结论）

### accel_exp（bridge_20261218/MetaModel.lean:101）
- P 命题：accelReading a τ ω₀ = ω₀ * Real.exp (-(a * τ))
- H 假设：binders=(a τ ω₀ : ℝ)；hypotheses=[]；typeclasses=[]；model_tags=['real']
- R 规则：style=tactic；tactics=['ring', 'rw', 'calc', 'unfold']；lemmas_used=[]；mathlib_hits=['Real.', 'Real.exp']
- C 结论：accelReading a τ ω₀ = ω₀ * Real.exp (-(a * τ))

### lorentz_boost_preserves_minkowski（lean_audit/MutualReference7.lean:37）
- P 命题：minkowski_sq (lorentz_t u t x) (lorentz_x u t x) = minkowski_sq t x
- H 假设：binders=(u t x : ℝ)；hypotheses=[]；typeclasses=[]；model_tags=['real']
- R 规则：style=tactic；tactics=['ring', 'rw', 'unfold']；lemmas_used=['lorentz_sq_diff']；mathlib_hits=[]
- C 结论：minkowski_sq (lorentz_t u t x) (lorentz_x u t x) = minkowski_sq t x

### compose_tanh（lean_audit/MutualReference.lean:41）
- P 命题：compose (Real.tanh u) (Real.tanh v) = Real.tanh (u + v)
- H 假设：binders=(u v : ℝ)；hypotheses=[]；typeclasses=[]；model_tags=['real']
- R 规则：style=tactic；tactics=['rw', 'unfold']；lemmas_used=['tanh_add_real']；mathlib_hits=['Real.', 'Real.tanh']
- C 结论：compose (Real.tanh u) (Real.tanh v) = Real.tanh (u + v)

## 结论 C

boost 保 s²；Doppler exp；速度合成 tanh

## 边界

3+1 维 boost 与非惯性 Φ 未形式化；曲率不在假设内

## 证伪条件

假设内不守恒/因子≠e^{-u}（已证）；3+1/曲率不在假设

## 正例

u=1,t=1,x=0：minkowski_sq 保持；accel_exp(a=1,τ=1,ω₀=1)=e^{−1}；compose_tanh 合成。

---

Lean 形式化参考：见上（P/H/R/C）。它是推导的一次形式化参考，不是门槛。
