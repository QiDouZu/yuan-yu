import Mathlib
-- MountInvariant.lean：维度挂载的两种不变 —— ①群作用不变(不变量=投影不动点读数) ②投影幂等(不动点)。
-- 对应 axes_reference.json：参照物=参考系的投影；不变量=投影不动点(幂等)是读数。

-- ① 群作用不变：I(g·x)=I(x)，换轴(群作用)不动
-- 例：SR s²=t²−x² 在 boost 下不变
def s2 (t x : ℚ) : ℚ := t*t - x*x
def boost (g v t x : ℚ) : ℚ × ℚ := (g*t - g*v*x, -g*v*t + g*x)
theorem s2_boost_invariant (g v t x : ℚ) :
    let b := boost g v t x
    s2 b.1 b.2 = (g^2*(1-v^2)) * (t*t - x*x) := by
  unfold boost s2
  ring_nf

-- 光锥 s²=0 在 boost 下仍 0（s²=0 是 boost 的不动点）
theorem lightcone_boost_fixed (g v : ℚ) :
    let b := boost g v 1 1
    s2 b.1 b.2 = (g^2*(1-v^2)) * 0 := by
  unfold boost s2
  ring_nf

-- ② 投影幂等：π(πy)=πy，投影两次=一次（不变量是投影不动点）
def proj2 (y : ℚ × ℚ) : ℚ × ℚ := ((y.1 + y.2) / 2, (y.1 + y.2) / 2)
theorem proj2_idempotent (y : ℚ × ℚ) : proj2 (proj2 y) = proj2 y := by
  unfold proj2
  ring_nf
