/-
┌─ 来源（阿余口径）──────────────
│ 验明 C1：数论的「1/2 次方」= 我们的「减半」，通过 log 对偶
├─ 人话（证什么）────────────────
│ log(sqrt x)=(1/2)log x：1/2 次方（指数轴）变成取半（值轴）。数论三合一的核心桥
├─ 参考文献────────────────────
│ Mathlib：Real.log_sqrt（开方的 log）
└─ 状态：exit 0
-/
import Mathlib

/- 互指 27：验明 C1 —— 数论的「1/2 次方」= 我们的「减半」，通过 log 对偶
   数论的 1/2 是「1/2 次方」（sqrt x = x^(1/2)，指数轴）；
   我们的 1/2 是「减半」（×1/2，值轴）。
   log 把指数变乘法：log(sqrt x) = (1/2)·log x —— 1/2 次方变成取半。-/

namespace MutualReference24

open Real

/-- 数论的 1/2 次方 = 对数轴的取半：log(sqrt x) = (1/2)·log x。 -/
theorem sqrt_log_half (x : ℝ) (hx : 0 < x) :
    Real.log (Real.sqrt x) = (1 / 2 : ℝ) * Real.log x := by
  rw [Real.log_sqrt (le_of_lt hx)]
  ring

/-- 数论 1/2（平方根）与我们的减半（×1/2）的对偶：
    sqrt(x)/x = 1/sqrt(x)，其 log = -(1/2)·log x。 -/
theorem sqrt_ratio_log (x : ℝ) (hx : 0 < x) :
    Real.log (Real.sqrt x / x) = - (1 / 2 : ℝ) * Real.log x := by
  rw [Real.log_div (Real.sqrt_pos_of_pos hx).ne' (ne_of_gt hx)]
  rw [sqrt_log_half x hx]
  ring

/- 验明 C1 的核心桥：减半（值轴 ×1/2）与 1/2 次方（指数轴 ÷2）通过 log 互换。
   结合已证 halving_log_duality（log(θ0/E_n)=n·log2）：
   我们的减半 2^(-n) ↔ 数论的 1/2 次方 x^(1/2)，都是「1/2」在值轴/指数轴的两个读数。 -/

end MutualReference24
