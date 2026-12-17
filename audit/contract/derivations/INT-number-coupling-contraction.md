# 推导记录 · INT-number-coupling-contraction

> 自动派生（来自 derivation_records.json / contracts.json；结构化记录，待人逐字复核）。

## 命题 P

大模型整合：数论/耦合/收缩统一链（1+1=2+维度递推+收缩根+割圆 子模型参考→共享切/收缩循环结构→分层结论循环→整合即证伪一般Collatz待验）

形式语句：切生维度（1→2→2ⁿ）+ 收缩回1（2ⁿ→1）+ 1吸引子 + 割圆减半 + 奇数3/5/7→1；一般任意态收缩=Collatz猜想

## 假设 H（模型 / 范围）

- 子模型已证（参考）
- 共享结构：正向切生维度+反向收缩回1
- 2的幂循环

scope.regime: toy

domain: 切生维度 1→2→2ⁿ、收缩回 1（2ⁿ→1）、1 吸引子、割圆减半、奇数 3/5/7→1

## 规则 / 步骤（形式化参考：命题 ← 假设 ⇒ 规则 ⇒ 结论）

### number_chain_integration_verified（bridge_20261218/MetaModel.lean:2150）
- P 命题：(Fintype.card (Fin 1 → Bool) = 2) ∧ (Fintype.card (Fin (n + 1) → Bool) = 2 * Fintype.card (Fin n → Bool)) ∧ (Nat.iterate contractStep n ((2 : ℕ) ^ n) = 1) ∧ (Nat.iterate collatzStep 3 1 = 1) ∧ (precisionError θ0 (n + 1) = precisionError θ0 n / 2)
- H 假设：binders=(θ0 : ℝ) (hθ : 0 < θ0) (n : ℕ)；hypotheses=[{'name': 'hθ', 'type': '0 < θ0'}]；typeclasses=[]；model_tags=['bool', 'finn', 'nat', 'real']
- R 规则：style=term；tactics=[]；lemmas_used=['bell_reduced_entropy_ln2', 'first_cut_one_to_two', 'gibbs_detailed_balance', 'gibbs_zero_beta_entropy', 'landauer_isothermal_step', 'one_is_attractor', 'precisionError_halving', 'unify_contraction_halves', 'unify_cut_doubles']；mathlib_hits=['Fintype', 'Fintype.', 'Fintype.card', 'Nat.', 'Nat.iterate']
- C 结论：(Fintype.card (Fin 1 → Bool) = 2) ∧ (Fintype.card (Fin (n + 1) → Bool) = 2 * Fintype.card (Fin n → Bool)) ∧ (Nat.iterate contractStep n ((2 : ℕ) ^ n) = 1) ∧ (Nat.iterate collatzStep 3 1 = 1) ∧ (precisionError θ0 (n + 1) = precisionError θ0 n / 2)

## 结论 C

切生维度（1→2→2ⁿ）+ 收缩回1（2ⁿ→1）+ 1吸引子 + 割圆减半 + 奇数3/5/7→1；一般任意态收缩=Collatz猜想

## 边界

一般任意态收缩=Collatz 猜想未证；不声称一般循环

## 证伪条件

找2ⁿ收缩不回1的反例；或一般态收缩反例（Collatz反例）

## 正例

n=2：2² 迭代 contractStep 2 次→1；precisionError θ0 (n+1)=θ0/2^{n+1}（割圆减半）。

---

Lean 形式化参考：见上（P/H/R/C）。它是推导的一次形式化参考，不是门槛。
