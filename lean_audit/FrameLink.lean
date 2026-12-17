/-
┌─ 来源（阿余口径）──────────────
│ 换帧不变 I(g·x)=I(x)（口径 axes_reference invariant）
├─ 人话（证什么）────────────────
│ 证不变量在群作用下不变。
├─ 参考文献────────────────────
│ 自造定义，Lean 核心
├─ 状态────────────────────────
│ 银级·exit 0（但部分为自造定义，金级真接见 MutualReference 系列）
-/
import Mathlib
-- 链接总schema: 参考系=群作用(轴数+惯性/非惯性), 参照物=参考系的投影, 不变量 I(g·x)=I(x) 是投影不动点读数。三实例:旋转保范/平移保相对差/boost保s²。
theorem rot_norm (a b c s:ℚ)(h:c*c+s*s=1) : (c*a-s*b)^2+(s*a+c*b)^2 = a^2+b^2 := by
  have h2 : (c*a-s*b)^2+(s*a+c*b)^2 = (c*c+s*s)*(a*a+b*b) := by ring
  rw [h2, h]; ring
theorem shift_diff (a b c:ℚ) : (b+c)-(a+c) = b-a := by ring
theorem boost_s2 (t x v g:ℚ)(hg:g*g*(1-v*v)=1) : (g*(t-v*x))^2-(g*(x-v*t))^2 = t^2-x^2 := by
  have h2 : (g*(t-v*x))^2-(g*(x-v*t))^2 = (g*g*(1-v*v))*(t*t-x*x) := by ring
  rw [h2, hg]; ring