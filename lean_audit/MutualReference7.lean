/-
┌─ 来源（阿余口径）──────────────────────────────
│ 阿余口径：借着相对论表述点线面的 DEC 拓扑；观测者看高维时空，正交=无损
├─ 人话（这个文件证什么）────────────────────────
│ 证明：Lorentz boost 保闵可夫斯基度规 s²=t²−x²（依据 cosh²u−sinh²u=1）。相对论变换是闵可夫斯基意义下的正交（无损垂直切分）。
├─ 参考文献───────────────────────────────────
│ Mathlib：Real.cosh_sq_sub_sinh_sq（双曲恒等式 cosh²−sinh²=1）
└─ 状态：Lean 4.36.0 编译 exit 0 已验证
-/
import Mathlib

/- 互指 10：Lorentz boost 保 s² = 相对论的「垂直切分」（无损）
   阿余：「借着相对论表述点线面的 DEC 拓扑」；观测者看高维时空，
   若是正交（保 s²）就是无损切分，若是斜投影就是一类错误（影子）。
   这里证：Lorentz boost（rapidity u 参数化）保闵可夫斯基度规 s² = t² - x²，
   依据是 cosh²u - sinh²u = 1 —— 所以 boost 是闵可夫斯基意义下的「正交」变换（无损）。-/

namespace MutualReference7

open Real

/-- Lorentz boost 的时间/空间分量（rapidity u，速度 v = tanh u，γ = cosh u，γv = sinh u）。-/
noncomputable def lorentz_t (u t x : ℝ) : ℝ := Real.cosh u * t - Real.sinh u * x
noncomputable def lorentz_x (u t x : ℝ) : ℝ := -Real.sinh u * t + Real.cosh u * x

/-- 闵可夫斯基度规 s² = t² - x²。-/
def minkowski_sq (t x : ℝ) : ℝ := t ^ 2 - x ^ 2

/-- 中间恒等式：boost 后 s² 的变化 = (cosh²u - sinh²u)(t² - x²)。-/
lemma lorentz_sq_diff (u t x : ℝ) :
    (Real.cosh u * t - Real.sinh u * x) ^ 2 - (-Real.sinh u * t + Real.cosh u * x) ^ 2
      = (Real.cosh u ^ 2 - Real.sinh u ^ 2) * (t ^ 2 - x ^ 2) := by
  ring

/-- 互指 10 主定理：Lorentz boost 保闵可夫斯基度规。
    cosh²u - sinh²u = 1 ⟹ s² 不变 ⟹ boost 是「正交」变换（无损垂直切分）。-/
theorem lorentz_boost_preserves_minkowski (u t x : ℝ) :
    minkowski_sq (lorentz_t u t x) (lorentz_x u t x) = minkowski_sq t x := by
  unfold minkowski_sq lorentz_t lorentz_x
  rw [lorentz_sq_diff]
  rw [Real.cosh_sq_sub_sinh_sq u]
  ring

/-- 推论：rapidity 单位双曲线 tanh²u + (1/cosh u)² = 1，
    即速度与 γ 的关系也是「单位圆/双曲线」的正交形式。-/
theorem rapidity_unit_hyperbola (u : ℝ) :
    Real.tanh u ^ 2 + (1 / Real.cosh u) ^ 2 = 1 := by
  rw [Real.tanh_eq_sinh_div_cosh]
  field_simp [(Real.cosh_pos u).ne']
  rw [Real.sinh_sq]
  ring

end MutualReference7
