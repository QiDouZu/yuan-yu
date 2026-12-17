# 推导记录 · S2-proj

> 自动派生（来自 derivation_records.json / contracts.json；结构化记录，待人逐字复核）。

## 命题 P

正交投影勾股/最小性；斜投影丢相对放大范数

形式语句：‖y‖²=‖Py‖²+‖y−Py‖²

## 假设 H（模型 / 范围）

- Hilbert 完备
- 闭子空间 HasOrthogonalProjection

scope.regime: exact

domain: Hilbert 完备内积空间 + 闭子空间（HasOrthogonalProjection）：勾股/最小性；附 ℝⁿ 坐标投影非单射

## 规则 / 步骤（形式化参考：命题 ← 假设 ⇒ 规则 ⇒ 结论）

### hilbert_pythagoras（bridge_20261218/MetaModel.lean:338）
- P 命题：‖y‖^2 = ‖(U.starProjection y : E)‖^2 + ‖y - (U.starProjection y : E)‖^2
- H 假设：binders={E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] [CompleteSpace E] (U : Submodule ℝ E) [U.HasOrthogonalProjection] (y : E)；hypotheses=[]；typeclasses=['NormedAddCommGroup E', 'InnerProductSpace ℝ E', 'CompleteSpace E', 'U.HasOrthogonalProjection']；model_tags=['hilbert', 'real']
- R 规则：style=tactic；tactics=['simp', 'rw', 'have']；lemmas_used=[]；mathlib_hits=['CompleteSpace', 'HasOrthogonalProjection', 'InnerProductSpace', 'NormedAddCommGroup']
- C 结论：‖y‖^2 = ‖(U.starProjection y : E)‖^2 + ‖y - (U.starProjection y : E)‖^2

## 结论 C

‖y‖²=‖Py‖²+‖y−Py‖²

## 边界

非完备/非闭子空间不适用；斜投影只作对比，不满足正交勾股

## 证伪条件

假设内找勾股/最小性失败反例（Mathlib 已证）

## 正例

E=ℝ²，U=x 轴，y=(3,4)：starProjection y=(3,0)，‖y‖²=25=9+16（勾股正例）；非单射例：proj(1,3)=2=proj(2,2)。

---

Lean 形式化参考：见上（P/H/R/C）。它是推导的一次形式化参考，不是门槛。
