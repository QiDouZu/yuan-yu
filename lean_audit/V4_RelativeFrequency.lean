/-
元语 v4 · 相对频率的严格内核（V4_RelativeFrequency.lean）

这一份只做你刚说的那一层：同频时没有相对频率/相对相位漂移；切分产生相对频率；选择惯性参考系（Lorentz boost）后，频率与波数的读数按四维波矢变换，但色散不变量 ω²−k² 保持。

理论推导（人读）——
1. 相对频率差 Δω = ω1 − ω2。同时给两个频率加同一个 g（整体规范平移）差不变：
   (ω1+g)−(ω2+g)=ω1−ω2。所以同频(Δω=0)时绝对频率不可读，只有差可读。
2. 相位差 φ(t) = (ω1−ω2)t + (φ1−φ2)。Δω=0 ⇒ 相位差恒定（同频无相对漂移）；Δω≠0 ⇒ 相位差线性漂移。
3. 1+1 维 Lorentz boost（快度 u）：
   ω' = cosh u·ω − sinh u·k，k' = −sinh u·ω + cosh u·k。
   则 ω'²−k'² = (cosh²u−sinh²u)·(ω²−k²) = ω²−k²。
   光速/无质量色散 k=ω（c=1）时：ω'=ω(cosh u−sinh u)=ω·exp(−u)，k'=k·exp(−u)。这是 Doppler 因子 e^{−u} 的严格来源。

Lean 落地：以下全部 exit 0 才算数。
-/
import Mathlib

namespace YuanYuV4

open Real

/-- 两个频率的相对差。 -/
def relDiff (w1 w2 : ℝ) : ℝ := w1 - w2

theorem relDiff_shift_invariant (g w1 w2 : ℝ) :
    relDiff (w1 + g) (w2 + g) = relDiff w1 w2 := by
  unfold relDiff; ring

theorem relDiff_zero_iff (w1 w2 : ℝ) : relDiff w1 w2 = 0 ↔ w1 = w2 := by
  unfold relDiff; constructor <;> intro h <;> linarith

/-- 相位差的时间演化：只有相对频率 Δω 驱动漂移；Δω=0 时恒定。 -/
theorem phase_diff_drift (w1 w2 p1 p2 t : ℝ) :
    (w1 * t + p1) - (w2 * t + p2) = relDiff w1 w2 * t + (p1 - p2) := by
  unfold relDiff; ring

theorem same_freq_no_drift (w p1 p2 : ℝ) :
    ∀ t : ℝ, (w * t + p1) - (w * t + p2) = p1 - p2 := by
  intro t; ring

/-- 1+1 维 Lorentz boost 对四维波矢 (ω,k) 的变换。 -/
noncomputable def boostW (u w k : ℝ) : ℝ := Real.cosh u * w - Real.sinh u * k
noncomputable def boostK (u w k : ℝ) : ℝ := -Real.sinh u * w + Real.cosh u * k

/-- 色散不变量 ω²−k² 在 boost 下不变。 -/
theorem wave_boost_preserves_dispersion (u w k : ℝ) :
    (boostW u w k)^2 - (boostK u w k)^2 = w^2 - k^2 := by
  calc
    (boostW u w k)^2 - (boostK u w k)^2
        = (Real.cosh u ^ 2 - Real.sinh u ^ 2) * (w^2 - k^2) := by
          unfold boostW boostK; ring
    _ = w^2 - k^2 := by rw [Real.cosh_sq_sub_sinh_sq u]; ring

/-- 光速（无质量）情形 k=ω：读数被 Doppler 因子 cosh u − sinh u 缩放。 -/
theorem lightlike_doppler (u w : ℝ) :
    boostW u w w = w * (Real.cosh u - Real.sinh u) := by
  unfold boostW; ring

/-- 同一因子等于 exp(−u)：这就是 Doppler 因子的指数形式。 -/
theorem lightlike_doppler_exp (u w : ℝ) :
    boostW u w w = w * Real.exp (-u) := by
  calc
    boostW u w w = w * (Real.cosh u - Real.sinh u) := by unfold boostW; ring
    _ = w * Real.exp (-u) := by rw [Real.cosh_sub_sinh u]

/-- 抽象版本：若把整体频率加 g 看作规范平移，则相对频率差是唯一的规范不变量读数。 -/
theorem gauge_invariant_is_relDiff (g w1 w2 : ℝ) :
    (w1 + g) - (w2 + g) = relDiff w1 w2 := by
  unfold relDiff; ring

end YuanYuV4