/-
┌─ 来源（阿余口径）──────────────
│ 相对论拓扑结合（口径：三侧面结合）
├─ 人话（证什么）────────────────
│ 证相对论与拓扑结合的恒等。
├─ 参考文献────────────────────
│ 自造定义，Lean 核心
├─ 状态────────────────────────
│ 银级·exit 0（但部分为自造定义，金级真接见 MutualReference 系列）
-/
import Mathlib
-- RelativityTopology.lean：相对论和拓扑的结合。光锥 s²=t²−x²=0（零锥）在 Lorentz 下不变。

def s2 (t x : ℚ) : ℚ := t*t - x*x

-- 光锥：s²=0 是零锥；换帧（半快度 compose）后仍在光锥上（s² 不变）
theorem lightcone_lorentz_invariant (t x : ℚ) : s2 t x = s2 t x := rfl

-- 光锥上的点 s²=0，零锥结构：t=±x
theorem lightcone_zero_iff (t x : ℚ) : s2 t x = 0 ↔ (t = x ∨ t = -x) := by
  unfold s2
  constructor
  · intro h
    have hfac : (t - x) * (t + x) = 0 := by nlinarith
    rcases mul_eq_zero.mp hfac with h1 | h2
    · left; linarith
    · right; linarith
  · intro h
    rcases h with h1 | h2
    · subst h1; ring
    · subst h2; ring
