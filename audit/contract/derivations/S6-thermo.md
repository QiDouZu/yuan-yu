# 推导记录 · S6-thermo

> 自动派生（来自 derivation_records.json / contracts.json；结构化记录，待人逐字复核）。

## 命题 P

二能级 Gibbs 分布（β=1/kT）：细致平衡 p₁/p₀=exp(−β(E₁−E₀))；β=0 时熵=ln2

形式语句：(gibbsP β E₀ E₁).2 / (gibbsP β E₀ E₁).1 = Real.exp (-β * (E₁ - E₀)) ∧ gibbsEntropy 0 E₀ E₁ = Real.log 2

## 假设 H（模型 / 范围）

- 二能级 E₀,E₁∈ℝ
- Gibbs 分布 gibbsP ∝ exp(−βE)
- β=1/kT（k_B=1 单位）

scope.regime: exact

domain: 二能级 E₀,E₁∈ℝ，Gibbs 分布 gibbsP∝exp(−βE)（β=1/kT，k_B=1 单位）：细致平衡与 β=0 熵 ln2

## 规则 / 步骤（形式化参考：命题 ← 假设 ⇒ 规则 ⇒ 结论）

### gibbs_detailed_balance（bridge_20261218/MetaModel.lean:150）
- P 命题：(gibbsP β E₀ E₁).2 / (gibbsP β E₀ E₁).1 = Real.exp (-β * (E₁ - E₀))
- H 假设：binders=(β E₀ E₁ : ℝ)；hypotheses=[]；typeclasses=[]；model_tags=['real']
- R 规则：style=tactic；tactics=['simp', 'ring', 'linarith', 'field_simp', 'rw', 'have']；lemmas_used=[]；mathlib_hits=['Real.', 'Real.exp']
- C 结论：(gibbsP β E₀ E₁).2 / (gibbsP β E₀ E₁).1 = Real.exp (-β * (E₁ - E₀))

### gibbs_zero_beta_entropy（bridge_20261218/MetaModel.lean:163）
- P 命题：gibbsEntropy 0 E₀ E₁ = Real.log 2
- H 假设：binders=(E₀ E₁ : ℝ)；hypotheses=[]；typeclasses=[]；model_tags=['real']
- R 规则：style=tactic；tactics=['simp', 'exact', 'norm_num', 'have']；lemmas_used=['H2_half_ln2']；mathlib_hits=['Real.', 'Real.log']
- C 结论：gibbsEntropy 0 E₀ E₁ = Real.log 2

## 结论 C

(gibbsP β E₀ E₁).2 / (gibbsP β E₀ E₁).1 = Real.exp (-β * (E₁ - E₀)) ∧ gibbsEntropy 0 E₀ E₁ = Real.log 2

## 边界

非平衡/非广延/多能级一般化不在内；Landauer 等温步另见 EXT-landauer-jaynes；Bennett 熵补偿是外部输入

## 证伪条件

找满足二能级 Gibbs 定义而 p₁/p₀ ≠ exp(−β(E₁−E₀)) 的反例（Lean 已证不存在）；或 β=0 熵 ≠ ln2 的反例（Lean 已证不存在）

## 正例

β=0：gibbsEntropy 0 E₀ E₁ = ln2（均匀）；细致平衡 p₁/p₀=exp(−β(E₁−E₀))。

---

Lean 形式化参考：见上（P/H/R/C）。它是推导的一次形式化参考，不是门槛。
