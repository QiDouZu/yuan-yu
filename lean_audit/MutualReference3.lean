/-
┌─ 来源（阿余口径）──────────────────────────────
│ 阿余口径：二态序参量 m=tanh(β/2)（完整理论清单台账第 36 条）+ 信息侧 Boltzmann 分布
├─ 人话（这个文件证什么）────────────────────────
│ 证明：Logistic/Boltzmann sigmoid 与双曲正切互指 tanh(x/2)=2σ(x)−1。统计侧↔双曲几何↔相对论半快度。
├─ 参考文献───────────────────────────────────
│ Mathlib：Real.tanh_eq（双曲正切 exp 形式）；sigmoid_def（sigmoid 定义）；Real.exp_add / Real.exp_zero
└─ 状态：Lean 4.36.0 编译 exit 0 已验证
-/
import Mathlib
import Mathlib.Analysis.SpecialFunctions.Sigmoid

/- 互指 6：sigmoid ↔ tanh ↔ 相对论半快度（统计 ↔ 双曲 ↔ 相对论，三处互指）-/

namespace MutualReference3

open Real

/-- sigmoid 与 tanh 的精确互指：tanh(x/2) = 2·sigmoid(x) − 1。-/
theorem tanh_half_eq_two_sigmoid_sub_one (x : ℝ) :
    Real.tanh (x / 2) = 2 * sigmoid x - 1 := by
  rw [Real.tanh_eq, sigmoid_def]
  have hx : Real.exp (x / 2) + Real.exp (-(x / 2)) ≠ 0 := by
    have h1 : 0 < Real.exp (x / 2) := Real.exp_pos _
    have h2 : 0 < Real.exp (-(x / 2)) := Real.exp_pos _
    linarith
  have hden : 1 + Real.exp (-x) ≠ 0 := by
    have hp : 0 < Real.exp (-x) := Real.exp_pos _
    linarith
  field_simp [hx, hden]
  ring_nf
  rw [show Real.exp (x * (1 / 2)) * Real.exp (-x) = Real.exp (x * (-1 / 2)) by
        rw [← Real.exp_add]; congr 1; ring]
  rw [show Real.exp (x * (-1 / 2)) * Real.exp (-x) = Real.exp (x * (-3 / 2)) by
        rw [← Real.exp_add]; congr 1; ring]
  ring

/-- 二态序参量 m = tanh(β/2) 的 sigmoid 形式：m = 2σ(β) − 1。-/
theorem order_param_sigmoid (β : ℝ) :
    Real.tanh (β / 2) = 2 * sigmoid β - 1 := tanh_half_eq_two_sigmoid_sub_one β

end MutualReference3
