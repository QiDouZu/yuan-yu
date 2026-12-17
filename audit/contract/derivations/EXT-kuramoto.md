# 推导记录 · EXT-kuramoto

> 自动派生（来自 derivation_records.json / contracts.json；结构化记录，待人逐字复核）。

## 命题 P

Kuramoto/同步 ↔ 同频、锁相（注意：耦合层≠自由线性相位层）

形式语句：平均场恒等式 ∧ 锁相充要 |ω|≤Kr⟺∃θ ω=Kr·sinθ（有限N）

## 假设 H（模型 / 范围）

- 弱耦合近全同极限环
- 相位约化
- 全连接正弦

scope.regime: toy

domain: 弱耦合近全同极限环、相位约化、全连接正弦、有限 N：平均场恒等式+锁相必要条件

## 规则 / 步骤（形式化参考：命题 ← 假设 ⇒ 规则 ⇒ 结论）

### kuramoto_verified（bridge_20261218/MetaModel.lean:475）
- P 命题：(∑ j, Real.sin (θ j - θ i) = (∑ j, Real.sin (θ j)) * Real.cos (θ i) - (∑ j, Real.cos (θ j)) * Real.sin (θ i)) ∧ (|ω| ≤ Kr ↔ ∃ θx : ℝ, ω = Kr * Real.sin θx)
- H 假设：binders=(N : ℕ) (θ : Fin (N + 1) → ℝ) (i : Fin (N + 1)) (ω Kr : ℝ) (hKr : 0 < Kr)；hypotheses=[{'name': 'hKr', 'type': '0 < Kr'}]；typeclasses=[]；model_tags=['finn', 'nat', 'real']
- R 规则：style=tactic；tactics=['exact', 'constructor', 'refine', 'intro']；lemmas_used=['kuramoto_locking_condition', 'kuramoto_locking_necessary', 'kuramoto_mean_field_identity']；mathlib_hits=['Real.', 'Real.cos', 'Real.sin']
- C 结论：(∑ j, Real.sin (θ j - θ i) = (∑ j, Real.sin (θ j)) * Real.cos (θ i) - (∑ j, Real.cos (θ j)) * Real.sin (θ i)) ∧ (|ω| ≤ Kr ↔ ∃ θx : ℝ, ω = Kr * Real.sin θx)

## 结论 C

平均场恒等式 ∧ 锁相充要 |ω|≤Kr⟺∃θ ω=Kr·sinθ（有限N）

## 边界

N→∞ 自洽方程/K_c/相变稳定性待；强耦合/噪声超出相位约化

## 证伪条件

强耦合/大频差/噪声超出相位约化（边界）

## 正例

N+1 振子平均场恒等式；|ω|≤Kr ⟺ ω=Kr·sinθx（正例 ω=0→θx=0）。

---

Lean 形式化参考：见上（P/H/R/C）。它是推导的一次形式化参考，不是门槛。
