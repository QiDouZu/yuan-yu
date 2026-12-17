# 推导记录 · S4-accel

> 自动派生（来自 derivation_records.json / contracts.json；结构化记录，待人逐字复核）。

## 命题 P

匀固有加速 a、光like、瞬时共动：加速读数 = boost 读数 = ω₀exp(−aτ)

形式语句：accelReading a τ ω₀ = ω₀ * Real.exp (-(a * τ))

## 假设 H（模型 / 范围）

- 匀固有加速 a（光like 轨迹，瞬时共动系）
- 读数 = boostW(aτ) ω₀ ω₀（boost 快度 u=aτ）
- ℝ toy（1+1 维）

scope.regime: toy

domain: ℝ toy（1+1 维）：匀固有加速 a、光like、瞬时共动；accelReading a τ ω₀ = ω₀·exp(−aτ)（boostW(aτ) 经 Real.cosh_sub_sinh）

## 规则 / 步骤（形式化参考：命题 ← 假设 ⇒ 规则 ⇒ 结论）

### accel_exp（bridge_20261218/MetaModel.lean:101）
- P 命题：accelReading a τ ω₀ = ω₀ * Real.exp (-(a * τ))
- H 假设：binders=(a τ ω₀ : ℝ)；hypotheses=[]；typeclasses=[]；model_tags=['real']
- R 规则：style=tactic；tactics=['ring', 'rw', 'calc', 'unfold']；lemmas_used=[]；mathlib_hits=['Real.', 'Real.exp']
- C 结论：accelReading a τ ω₀ = ω₀ * Real.exp (-(a * τ))

## 结论 C

accelReading a τ ω₀ = ω₀ * Real.exp (-(a * τ))

## 边界

Unruh 温度需 QFT，不在内；一般 3+1 加速/曲率未形式化；Mashhoon locality 限短波列

## 证伪条件

找满足匀固有加速光like瞬时共动假设而 accelReading a τ ω₀ ≠ ω₀·exp(−aτ) 的反例（Lean 已证不存在，用 Real.cosh_sub_sinh）

## 正例

a=1, τ=1, ω₀=1：accelReading = e^{−1} = 1·exp(−1)。

---

Lean 形式化参考：见上（P/H/R/C）。它是推导的一次形式化参考，不是门槛。
