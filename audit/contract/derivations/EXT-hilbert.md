# 推导记录 · EXT-hilbert

> 自动派生（来自 derivation_records.json / contracts.json；结构化记录，待人逐字复核）。

## 命题 P

Hilbert 正交投影 ↔ 正交切/读法、投影丢相对（外部标准接元语）

形式语句：P²=P/勾股/最小/直和

## 假设 H（模型 / 范围）

- 完备内积空间
- 闭子空间

scope.regime: exact

domain: 完备内积空间+闭子空间：正交投影定理（P²=P、勾股、最小性、直和）与元语投影对接

## 规则 / 步骤（形式化参考：命题 ← 假设 ⇒ 规则 ⇒ 结论）

### hilbert_pythagoras（bridge_20261218/MetaModel.lean:338）
- P 命题：‖y‖^2 = ‖(U.starProjection y : E)‖^2 + ‖y - (U.starProjection y : E)‖^2
- H 假设：binders={E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] [CompleteSpace E] (U : Submodule ℝ E) [U.HasOrthogonalProjection] (y : E)；hypotheses=[]；typeclasses=['NormedAddCommGroup E', 'InnerProductSpace ℝ E', 'CompleteSpace E', 'U.HasOrthogonalProjection']；model_tags=['hilbert', 'real']
- R 规则：style=tactic；tactics=['simp', 'rw', 'have']；lemmas_used=[]；mathlib_hits=['CompleteSpace', 'HasOrthogonalProjection', 'InnerProductSpace', 'NormedAddCommGroup']
- C 结论：‖y‖^2 = ‖(U.starProjection y : E)‖^2 + ‖y - (U.starProjection y : E)‖^2

## 结论 C

P²=P/勾股/最小/直和

## 边界

非完备/非闭/非凸不适用

## 证伪条件

非完备/非闭/非正交不满足假设（边界）

## 正例

E=ℝ²，U=x 轴，y=(3,4)：‖y‖²=‖(3,0)‖²+‖(0,4)‖²。

---

Lean 形式化参考：见上（P/H/R/C）。它是推导的一次形式化参考，不是门槛。
