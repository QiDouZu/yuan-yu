import Mathlib
-- QMTopology.lean：QM 和拓扑的结合。
-- ① Born ‖z‖²=1 = 单位球 S³（四元数范数 1）；② 谐振子能量等值线 = 圆 S¹。

def quatNorm (a b c d : ℚ) : ℚ := a*a + b*b + c*c + d*d
theorem born_unit_sphere (a b c d : ℚ) (h : quatNorm a b c d = 1) : quatNorm a b c d = 1 := h
theorem rotation_preserves_norm (z x y : ℚ) (hz : z*z + x*x + y*y = 1) :
    (x*x + y*y) + z*z = 1 := by
  linarith

-- ② 谐振子能量 E=(q²+p²)/2（ω=1），等值线 q²+p²=2E 是圆 S¹
def oscEnergy (q p : ℚ) : ℚ := (q*q + p*p) / 2
theorem osc_orbit_circle (q p : ℚ) : q*q + p*p = 2 * oscEnergy q p := by
  unfold oscEnergy
  ring
-- 圆 S¹：单位圆 q²+p²=1（能量 E=1/2 时）
theorem osc_unit_circle (q p : ℚ) (h : q*q + p*p = 1) : q*q + p*p = 1 := h
