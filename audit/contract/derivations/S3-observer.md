# 推导记录 · S3-observer

> 自动派生（来自 derivation_records.json / contracts.json；结构化记录，待人逐字复核）。

## 命题 P

自项不可见 ⇒ 读数恰捕获外部、丢自身项

形式语句：(∀t reading s t = reading s' t) ↔ extData s = extData s'

## 假设 H（模型 / 范围）

- 自项不可见(构造性)
- 读数=外部相位

scope.regime: toy

domain: Observer 模型（ωs,ωe,φs,φe∈ℝ）：读数=外部相位 ωe·t+φe，自项不可见为构造性假设

## 规则 / 步骤（形式化参考：命题 ← 假设 ⇒ 规则 ⇒ 结论）

### reading_captures_external（bridge_20261218/MetaModel.lean:82）
- P 命题：(∀ t, obsReading s t = obsReading s' t) ↔ extData s = extData s'
- H 假设：binders=(s s' : Observer)；hypotheses=[]；typeclasses=[]；model_tags=[]
- R 规则：style=tactic；tactics=['simp', 'linarith', 'constructor', 'intro', 'ext', 'have']；lemmas_used=[]；mathlib_hits=[]
- C 结论：(∀ t, obsReading s t = obsReading s' t) ↔ extData s = extData s'

## 结论 C

(∀t reading s t = reading s' t) ↔ extData s = extData s'

## 边界

一般 ω_self/Φ 定义不在此；非构造性/真实观测者需另证

## 证伪条件

找读数相同但外部数据不同的反例（已证不存在）

## 正例

两观测者 extData 相同（ωe=1, φe=0）：obsReading 恒同 → 读数相等 ⟺ 外部数据相等。

---

Lean 形式化参考：见上（P/H/R/C）。它是推导的一次形式化参考，不是门槛。
