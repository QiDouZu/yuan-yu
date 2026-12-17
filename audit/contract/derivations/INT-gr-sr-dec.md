# 推导记录 · INT-gr-sr-dec

> 自动派生（来自 derivation_records.json / contracts.json；结构化记录，待人逐字复核）。

## 命题 P

大模型整合：GR/SR/DEC 统一链（曲率+切分观测+Regge缺陷角+∂²=0 子模型参考→共享平坦零结构→分层结论GR平坦极限=SR→整合即证伪全等价待验）

形式语句：平坦统一零（曲率0/缺陷0/作用量0=SR）+ 曲率非零=缺陷非零 + 平坦=SR；全等价 GR=DEC 是猜想

## 假设 H（模型 / 范围）

- 子模型已证（参考）
- 共享结构：曲率=离散缺陷=单纯复形
- toy 曲率/缺陷

scope.regime: toy

domain: 平坦统一零（曲率0/缺陷0/作用量0=SR）+ 曲率非零=缺陷非零 + 平坦=SR（toy）

## 规则 / 步骤（形式化参考：命题 ← 假设 ⇒ 规则 ⇒ 结论）

### gr_chain_integration_verified（bridge_20261218/MetaModel.lean:2103）
- P 命题：(geodesicCurved 0 v a = a) ∧ (deficitAngle (2 * Real.pi) = 0) ∧ (reggeAction n area (fun _ => 0) = 0) ∧ (geodesicCurved R v a ≠ a) ∧ (deficitAngle dihedralSum ≠ 0)
- H 假设：binders=(R v a : ℝ) (hR : R ≠ 0) (hv : v ≠ 0) (dihedralSum : ℝ) (hd : dihedralSum ≠ 2 * Real.pi) (n : ℕ) (area : Fin n → ℝ)；hypotheses=[{'name': 'hR', 'type': 'R ≠ 0'}, {'name': 'hv', 'type': 'v ≠ 0'}, {'name': 'hd', 'type': 'dihedralSum ≠ 2 * Real.pi'}]；typeclasses=[]；model_tags=['finn', 'nat', 'real']
- R 规则：style=term；tactics=[]；lemmas_used=['coupling_recursion_dimension', 'curvature_nonzero_deficit', 'curvature_nonzero_tidal', 'first_cut_one_to_two', 'iterate_contract_power_two', 'one_is_attractor', 'precisionError_halving', 'unify_flat_zero_action', 'unify_flat_zero_curvature', 'unify_flat_zero_deficit']；mathlib_hits=['Real.', 'Real.pi']
- C 结论：(geodesicCurved 0 v a = a) ∧ (deficitAngle (2 * Real.pi) = 0) ∧ (reggeAction n area (fun _ => 0) = 0) ∧ (geodesicCurved R v a ≠ a) ∧ (deficitAngle dihedralSum ≠ 0)

## 结论 C

平坦统一零（曲率0/缺陷0/作用量0=SR）+ 曲率非零=缺陷非零 + 平坦=SR；全等价 GR=DEC 是猜想

## 边界

全等价 GR=DEC 是猜想待验；一般曲率张量缺

## 证伪条件

找平坦极限≠SR 的反例；或曲率非零但缺陷0（对应断裂）

## 正例

R≠0,v≠0 ⇒ geodesicCurved≠a；dihedralSum≠2π ⇒ deficit≠0；平坦时曲率0/缺陷0/作用量0=SR。

---

Lean 形式化参考：见上（P/H/R/C）。它是推导的一次形式化参考，不是门槛。
