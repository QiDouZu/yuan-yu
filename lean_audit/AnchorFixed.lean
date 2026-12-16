import Mathlib
-- 参照物(绝对锚)被参考系群固定: g·anchor=anchor。旋转保锚范/平移保锚差0。
theorem anchor_norm_fixed (a b c s:ℚ)(h:c*c+s*s=1)(hab:a*a+b*b=1) : (c*a-s*b)^2+(s*a+c*b)^2=1 := by
  have h2:(c*a-s*b)^2+(s*a+c*b)^2=(c*c+s*s)*(a*a+b*b):=by ring
  rw [h2,h,hab]; ring
theorem anchor_diff_fixed (a c:ℚ) : (a+c)-(a+c)=0 := by ring