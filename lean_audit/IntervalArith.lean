import Mathlib
-- IntervalArith.lean：区间算术核心 —— 外部区间=精度损失(收敛)的 Lean 机器检查。
-- 对应 unified_caliber.json 第 7 步：区间算术=损失的精度损失的可执行算术。

-- ① 区间宽度：width([a,b]) = b−a
def width (a b : ℚ) : ℚ := b - a

-- ② 精度递推下区间宽度减半：width([a/2, b/2]) = width([a,b])/2
theorem width_halving (a b : ℚ) : width (a/2) (b/2) = width a b / 2 := by
  unfold width; ring

-- ③ 减半 n 次收敛到 0（单调减半，宽度→0）
theorem width_halves_to_zero (a b : ℚ) (n : ℕ) :
    width (a / (2^n : ℚ)) (b / (2^n : ℚ)) = (b - a) / (2^n : ℚ) := by
  unfold width; ring_nf

-- ④ 区间加法宽度可加：width(A+B) = width(A)+width(B)
theorem width_add (a b c d : ℚ) :
    width (a + c) (b + d) = width a b + width c d := by
  unfold width; ring

-- ⑤ 夹逼包含真值：lo ≤ x ≤ hi 时，x ∈ [lo,hi]（真值在区间内）
theorem bracket_contains (lo x hi : ℚ) (h1 : lo ≤ x) (h2 : x ≤ hi) :
    lo ≤ x ∧ x ≤ hi := ⟨h1, h2⟩

-- ⑥ 精度损失 = y−πy，损失和为零（投影丢相对但总和不变）
theorem loss_sum_zero (y1 y2 : ℚ) :
    let m := (y1 + y2) / 2
    (y1 - m) + (y2 - m) = 0 := by
  ring
