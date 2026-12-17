# 推导记录 · EXT-landauer-jaynes

> 自动派生（来自 derivation_records.json / contracts.json；结构化记录，待人逐字复核）。

## 命题 P

Landauer/Jaynes/Gibbs ↔ 信息—能量—温度、零点能

形式语句：Gibbs 细致平衡+β=0熵=ln2 ∧ Landauer 等温步 Q≥kBTln2（假设显式）

## 假设 H（模型 / 范围）

- 平衡MaxEnt
- 热库T
- 擦除逻辑不可逆

scope.regime: conditional

domain: 平衡 MaxEnt+热库 T+逻辑不可逆擦除：Gibbs 细致平衡、β=0 熵=ln2、等温步 Q≥kBTln2（Bennett 熵补偿为外部输入）

## 规则 / 步骤（形式化参考：命题 ← 假设 ⇒ 规则 ⇒ 结论）

### landauer_verified（bridge_20261218/MetaModel.lean:515）
- P 命题：k * T * Real.log 2 ≤ Q ∧ 0 < k * T * Real.log 2
- H 假设：binders=(T k ΔS_env Q : ℝ) (hT : 0 < T) (hk : 0 < k) (hS : k * Real.log 2 ≤ ΔS_env) (hQ : Q = T * ΔS_env)；hypotheses=[{'name': 'hT', 'type': '0 < T'}, {'name': 'hk', 'type': '0 < k'}, {'name': 'hS', 'type': 'k * Real.log 2 ≤ ΔS_env'}, {'name': 'hQ', 'type': 'Q = T * ΔS_env'}]；typeclasses=[]；model_tags=['real']
- R 规则：style=term；tactics=[]；lemmas_used=['landauer_bound', 'landauer_bound_positive']；mathlib_hits=['Real.', 'Real.log']
- C 结论：k * T * Real.log 2 ≤ Q ∧ 0 < k * T * Real.log 2

### gibbs_detailed_balance（bridge_20261218/MetaModel.lean:150）
- P 命题：(gibbsP β E₀ E₁).2 / (gibbsP β E₀ E₁).1 = Real.exp (-β * (E₁ - E₀))
- H 假设：binders=(β E₀ E₁ : ℝ)；hypotheses=[]；typeclasses=[]；model_tags=['real']
- R 规则：style=tactic；tactics=['simp', 'ring', 'linarith', 'field_simp', 'rw', 'have']；lemmas_used=[]；mathlib_hits=['Real.', 'Real.exp']
- C 结论：(gibbsP β E₀ E₁).2 / (gibbsP β E₀ E₁).1 = Real.exp (-β * (E₁ - E₀))

## 结论 C

Gibbs 细致平衡+β=0熵=ln2 ∧ Landauer 等温步 Q≥kBTln2（假设显式）

## 边界

非平衡/非广延/可逆绕过下界不适用；ΔS_env≥kln2 未 Lean 内证

## 证伪条件

可逆计算/无热库绕过下界（边界）；非平衡不适用

## 正例

T>0,k>0,ΔS_env=k·ln2,Q=T·ΔS_env：Q≥kTln2 取等。

---

Lean 形式化参考：见上（P/H/R/C）。它是推导的一次形式化参考，不是门槛。
