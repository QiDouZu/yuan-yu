# 推导记录 · INT-projection-loss-unified

> 自动派生（来自 derivation_records.json / contracts.json；结构化记录，待人逐字复核）。

## 命题 P

大模型整合：投影损失统一链（S2投影+S3观测者+S5熵+割圆+纠缠熵 子模型参考→共享读数熵结构耦合→分层结论→整合即证伪）

形式语句：unifiedProjectionLoss 各实例一致=ln2（S5/纠缠/退相干）+ 正性 + 证伪分界（≠经典信息损失0）

## 假设 H（模型 / 范围）

- 子模型已证（参考依据）
- 共享结构：投影丢信息→读数熵增
- 均匀二点实例

scope.regime: toy

domain: 均匀二点实例的统一读数熵=ln2（S5/纠缠/退相干）且≠经典信息损失 0

## 规则 / 步骤（形式化参考：命题 ← 假设 ⇒ 规则 ⇒ 结论）

### big_model_integration_verified（bridge_20261218/MetaModel.lean:1939）
- P 命题：(unifiedProjectionLoss (1/2) (1/2) = Real.log 2) ∧ (unifiedProjectionLoss (bellRhoA true true) (bellRhoA false false) = Real.log 2) ∧ (0 < unifiedProjectionLoss (1/2) (1/2)) ∧ (unifiedProjectionLoss (1/2) (1/2) ≠ loss_info (H2 (1/2) (1/2)) (H2 (1/2) (1/2)))
- H 假设：binders=；hypotheses=[]；typeclasses=[]；model_tags=['real']
- R 规则：style=term；tactics=[]；lemmas_used=['accel_exp', 'coupling_recursion_dimension', 'phase_lock_iff', 'relative_time_back_to_sr', 'unified_loss_positive', 'unify_S5_entropy', 'unify_entanglement', 'unify_falsification_check']；mathlib_hits=['Real.', 'Real.log']
- C 结论：(unifiedProjectionLoss (1/2) (1/2) = Real.log 2) ∧ (unifiedProjectionLoss (bellRhoA true true) (bellRhoA false false) = Real.log 2) ∧ (0 < unifiedProjectionLoss (1/2) (1/2)) ∧ (unifiedProjectionLoss (1/2) (1/2) ≠ loss_info (H2 (1/2) (1/2)) (H2 (1/2) (1/2)))

## 结论 C

unifiedProjectionLoss 各实例一致=ln2（S5/纠缠/退相干）+ 正性 + 证伪分界（≠经典信息损失0）

## 边界

一般投影损失泛函/非均匀/无穷维待

## 证伪条件

找某子模型投影损失≠统一读数熵的反例；或经典信息损失=读数熵（覆盖分界消失）

## 正例

均匀二点 (1/2,1/2)：unifiedProjectionLoss=ln2 ∧ loss_info=0。

---

Lean 形式化参考：见上（P/H/R/C）。它是推导的一次形式化参考，不是门槛。
