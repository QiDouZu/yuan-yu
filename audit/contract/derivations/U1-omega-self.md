# 推导记录 · U1-omega-self

> 自动派生（来自 derivation_records.json / contracts.json；结构化记录，待人逐字复核）。

## 命题 P

我以为 ω_self=观测者自身推动/时间/自耦合项（切/维度已有定义；ω_self 自项对象待定义），外部光只给相对读数

形式语句：H_self/(ℏN)=ω_self ∧ 自项不可见（toy）；一般 −g(k,u_s) 待 GR

## 假设 H（模型 / 范围）

- 待定义观测者自模型

scope.regime: toy

domain: 有限维自模型自项本征频率 H_self=ℏω_self·N：ω_self 有定义、自项不可见（toy 已验明）

## 规则 / 步骤（形式化参考：命题 ← 假设 ⇒ 规则 ⇒ 结论）

### u1_omega_self_verified（bridge_20261218/MetaModel.lean:441）
- P 命题：H_self m / (m.hbar * m.N) = m.ω_self ∧ extReading m t = extReading ⟨ωs₂, m.ω_ext, m.hbar, m.N⟩ t
- H 假设：binders=(m : SelfModel) (hh : m.hbar ≠ 0) (hN : m.N ≠ 0) (ωs₂ t : ℝ)；hypotheses=[{'name': 'hh', 'type': 'm.hbar ≠ 0'}, {'name': 'hN', 'type': 'm.N ≠ 0'}]；typeclasses=[]；model_tags=['real']
- R 规则：style=term；tactics=[]；lemmas_used=['omega_self_is_self_frequency', 'self_term_invisible']；mathlib_hits=[]
- C 结论：H_self m / (m.hbar * m.N) = m.ω_self ∧ extReading m t = extReading ⟨ωs₂, m.ω_ext, m.hbar, m.N⟩ t

## 结论 C

H_self/(ℏN)=ω_self ∧ 自项不可见（toy）；一般 −g(k,u_s) 待 GR

## 边界

一般相对论 ω_self=−g(k,u_s) 需 GR 四速形式化；Φ 自判一般定义仍缺

## 证伪条件

模型内自身项可被外部读数直接确定且与定义冲突；或某观测改变自身项而不变读数

## 正例

SelfModel：H_self=ℏ·ω_self·N；ω_s=0 与 ω_s=1 外部读数相同。

---

Lean 形式化参考：见上（P/H/R/C）。它是推导的一次形式化参考，不是门槛。
