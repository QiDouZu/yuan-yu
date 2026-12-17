# 推导记录 · INT-time-freq-dimension

> 自动派生（来自 derivation_records.json / contracts.json；结构化记录，待人逐字复核）。

## 命题 P

大模型整合：时间/频率/维度统一链（S1相位+S4加速+时间耦合频率+维度递推+相对时间回狭义 子模型参考→共享相对时间结构→分层结论规范不变量→整合即证伪）

形式语句：unifiedRelativeTime=Δω·t=相位差 + 规范不变（平移不变）+ 同频零 + 证伪分界（≠绝对时间）

## 假设 H（模型 / 范围）

- 子模型已证（参考）
- 共享结构：耦合频率差→相对时间
- 线性相位 toy

scope.regime: toy

domain: 线性相位 toy：相对时间 Δω·t、平移规范不变、同频零漂移

## 规则 / 步骤（形式化参考：命题 ← 假设 ⇒ 规则 ⇒ 结论）

### time_chain_integration_verified（bridge_20261218/MetaModel.lean:1995）
- P 命题：(unifiedRelativeTime ω_self ω_ext t = (ω_ext * t) - (ω_self * t)) ∧ (unifiedRelativeTime (ω_self + g) (ω_ext + g) t = unifiedRelativeTime ω_self ω_ext t) ∧ (unifiedRelativeTime ω_self ω_self t = 0) ∧ ((ω_ext + g) * t ≠ ω_ext * t)
- H 假设：binders=(ω_self ω_ext g t : ℝ) (hg : g ≠ 0) (ht : t ≠ 0)；hypotheses=[{'name': 'hg', 'type': 'g ≠ 0'}, {'name': 'ht', 'type': 't ≠ 0'}]；typeclasses=[]；model_tags=['real']
- R 规则：style=term；tactics=[]；lemmas_used=['projN_noninjective', 'reading_captures_external', 'u2_general_implication', 'unify_relative_time_gauge', 'unify_relative_time_phase', 'unify_same_freq_zero_time', 'unify_time_falsification_check']；mathlib_hits=[]
- C 结论：(unifiedRelativeTime ω_self ω_ext t = (ω_ext * t) - (ω_self * t)) ∧ (unifiedRelativeTime (ω_self + g) (ω_ext + g) t = unifiedRelativeTime ω_self ω_ext t) ∧ (unifiedRelativeTime ω_self ω_self t = 0) ∧ ((ω_ext + g) * t ≠ ω_ext * t)

## 结论 C

unifiedRelativeTime=Δω·t=相位差 + 规范不变（平移不变）+ 同频零 + 证伪分界（≠绝对时间）

## 边界

一般耦合 H/无穷维未形式化；绝对时间不可读是分界

## 证伪条件

找相对时间随平移变的反例；或绝对时间=相对时间（分界消失）

## 正例

ω_self=1, ω_ext=3, t=1 → unifiedRelativeTime=2；+g=5 仍 2；ω 同 → 0。

---

Lean 形式化参考：见上（P/H/R/C）。它是推导的一次形式化参考，不是门槛。
