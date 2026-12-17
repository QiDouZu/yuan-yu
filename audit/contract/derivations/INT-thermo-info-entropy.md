# 推导记录 · INT-thermo-info-entropy

> 自动派生（来自 derivation_records.json / contracts.json；结构化记录，待人逐字复核）。

## 命题 P

大模型整合：热力学/信息/熵统一链（Landauer+Jaynes+Bell+退相干 子模型参考→共享熵泛函连接信息-能量-温度→分层结论→整合即证伪等温/平衡假设）

形式语句：熵统一ln2（Gibbs β=0/Bell约化/最大混合）+ 信息-能量连接（Landauer Q≥kBTln2）+ 正性；等温/平衡假设显式

## 假设 H（模型 / 范围）

- 子模型已证（参考）
- 共享结构：熵泛函H=−Σp ln p
- 均匀二点/平衡/等温

scope.regime: toy

domain: 均匀二点/平衡/等温：熵统一 ln2（Gibbs β=0/Bell 约化/最大混合）+ Landauer Q≥kBTln2

## 规则 / 步骤（形式化参考：命题 ← 假设 ⇒ 规则 ⇒ 结论）

### thermo_chain_integration_verified（bridge_20261218/MetaModel.lean:2202）
- P 命题：(gibbsEntropy 0 E₀ E₁ = Real.log 2) ∧ (bellReducedEntropy = Real.log 2) ∧ (H2 (1/2) (1/2) = Real.log 2) ∧ (0 < k * T * Real.log 2)
- H 假设：binders=(E₀ E₁ T k : ℝ) (hT : 0 < T) (hk : 0 < k)；hypotheses=[{'name': 'hT', 'type': '0 < T'}, {'name': 'hk', 'type': '0 < k'}]；typeclasses=[]；model_tags=['real']
- R 规则：style=term；tactics=[]；lemmas_used=['landauer_bound_positive', 'unify_bell_entropy', 'unify_gibbs_entropy', 'unify_maxmixed_entropy']；mathlib_hits=['Real.', 'Real.log']
- C 结论：(gibbsEntropy 0 E₀ E₁ = Real.log 2) ∧ (bellReducedEntropy = Real.log 2) ∧ (H2 (1/2) (1/2) = Real.log 2) ∧ (0 < k * T * Real.log 2)

## 结论 C

熵统一ln2（Gibbs β=0/Bell约化/最大混合）+ 信息-能量连接（Landauer Q≥kBTln2）+ 正性；等温/平衡假设显式

## 边界

非平衡/非广延/一般态待；等温/平衡假设不可去

## 证伪条件

找均匀二点熵≠ln2反例；或Landauer下界无等温仍成立（假设可去）

## 正例

β=0：gibbsEntropy=ln2；Bell 约化=ln2；H2(1/2,1/2)=ln2；k,T>0 ⇒ 0<kTln2。

---

Lean 形式化参考：见上（P/H/R/C）。它是推导的一次形式化参考，不是门槛。
