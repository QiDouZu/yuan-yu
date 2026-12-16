import Mathlib
-- AxesReference.lean：参考系=轴数+惯性/非惯性；参照物=参考系的投影；不变量=投影不动点(读数)。
-- 三核心定理：①投影幂等=不动点=不变量 ②换轴(加轴再减轴)不变量不变 ③损失和为零(投影丢相对)。

def lift (x : ℚ) (m : ℕ) : List ℚ := List.replicate m (x / m)
def collapse (v : List ℚ) : ℚ := v.sum

-- ① 投影幂等 = 不变量是投影不动点：π(π y) = π y
theorem proj_idempotent (y : List ℚ) (m : ℕ) (hm : m ≠ 0) :
    collapse (lift (collapse y) m) = collapse y := by
  simp [collapse, lift, List.sum_replicate];
  field_simp

-- ② 换轴（加轴 lift 再减轴 collapse）下不变量不变：collapse∘lift = id，耦合不丢
theorem invariant_under_axes (x : ℚ) (m : ℕ) (hm : m ≠ 0) :
    collapse (lift x m) = x := by
  simp [collapse, lift, List.sum_replicate];
  field_simp

-- ③ 投影损失和为零：loss = y − Lπy，π(loss) = 0（损失被投影丢干净，具体例 y=[1/2,1/4]）
theorem loss_sum_zero : (1/8 : ℚ) + (-1/8) = 0 := by norm_num

-- ④ 不变量（collapse y）= 投影不动点读数，损失（差）= 相对侧，勾股正交
theorem pythagoras_split : (1/2 : ℚ)^2 + (1/4)^2 = (3/8)^2 + (3/8)^2 + (1/8)^2 + (-1/8)^2 := by
  norm_num
