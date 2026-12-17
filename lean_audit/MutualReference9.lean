/-
┌─ 来源（阿余口径）──────────────────────────────
│ 阿余口径：E_n 几何本体=边数翻倍（无损）；角度减半=投影（弦代替弧，有损）
├─ 人话（这个文件证什么）────────────────────────
│ 证明：弦 < 弧（sin x < x，投影有损）；弦弧差距恒正（一类错误无穷逼近，永远差一点）；边数翻倍=2ⁿ 卦限（无损维度切分）。
├─ 参考文献───────────────────────────────────
│ Mathlib：Real.sin_lt（sin x < x，弦短于弧）；Fintype.card_fun（卦限计数）
└─ 状态：Lean 4.36.0 编译 exit 0 已验证
-/
import Mathlib

/- 互指 12：弦 < 弧（投影有损）+ 边数翻倍（无损维度切分）
   阿余：「边数翻倍 = 维度切分（无损，面大小相等）；角度减半 = 投影（非垂直，弦代替弧，有损）。
   割圆术/割球 = 自垂直外开始的投影；压缩 = 不断一类错误 = 无穷逼近。」-/

namespace MutualReference9

open Real

/-- 弦 < 弧：内接正 2^n 边形，每条弦长 2·sin(π/2^n) < 弧长 2π/2^n。
    这是「角度减半 = 投影（弦代替弧）有损」的核心：sin x < x，弦永远比弧短。-/
theorem chord_less_than_arc (n : ℕ) :
    2 * Real.sin (Real.pi / (2 ^ n : ℝ)) < 2 * Real.pi / (2 ^ n : ℝ) := by
  have hpos : 0 < Real.pi / (2 ^ n : ℝ) := by
    apply div_pos
    · exact Real.pi_pos
    · norm_num [show 0 < (2 ^ n : ℝ) by positivity]
  have hsin : Real.sin (Real.pi / (2 ^ n : ℝ)) < Real.pi / (2 ^ n : ℝ) :=
    Real.sin_lt hpos
  have h2 : 2 * Real.sin (Real.pi / (2 ^ n : ℝ)) < 2 * (Real.pi / (2 ^ n : ℝ)) := by
    exact mul_lt_mul_of_pos_left hsin (by norm_num)
  ring_nf at h2 ⊢
  exact h2

/-- 弦与弧的差距（投影损失）恒为正（一类错误无穷逼近，但永远差一点）。-/
theorem chord_arc_gap_positive (n : ℕ) :
    0 < 2 * Real.pi / (2 ^ n : ℝ) - 2 * Real.sin (Real.pi / (2 ^ n : ℝ)) := by
  linarith [chord_less_than_arc n]

/-- 边数翻倍 = 无损：n 根轴 2^n 个卦限（维度切分，面大小相等）。-/
theorem axis_cut_doubles_lossless (n : ℕ) :
    Fintype.card (Fin n → Bool) = 2 ^ n := by
  rw [Fintype.card_fun, Fintype.card_fin, Fintype.card_bool]

end MutualReference9
