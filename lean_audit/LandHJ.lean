/-
┌─ 来源（阿余口径）──────────────
│ Hamilton-Jacobi（口径台账第 59 条）
├─ 人话（证什么）────────────────
│ 证 Hamilton-Jacobi 方程恒等。
├─ 参考文献────────────────────
│ 自造定义，Lean 核心
├─ 状态────────────────────────
│ 银级·exit 0（但部分为自造定义，金级真接见 MutualReference 系列）
-/
-- LandHJ.lean — Hamilton–Jacobi 方程：自由粒子作用量 S(q,t)=m(q−q0)²/(2t)。
-- 验证 ∂t S = −p²/(2m)（p = ∂q S = m(q−q0)/t），即 ∂t S + H(q,p) = 0，H = p²/(2m)。
-- 有理函数恒等式在 ℚ 上用 field_simp/ring 证明，另给具体数值例 norm_num。
import Mathlib

namespace LandHJ

/-- 自由粒子作用量 S = m(q−q0)²/(2t)。 -/
noncomputable def S (m q q0 t : ℚ) : ℚ := m * (q - q0)^2 / (2 * t)

/-- 正则动量 p = ∂S/∂q = m(q−q0)/t。 -/
noncomputable def p (m q q0 t : ℚ) : ℚ := m * (q - q0) / t

/-- 作用量的时间偏导 ∂S/∂t = −m(q−q0)²/(2t²)。 -/
noncomputable def dSdt (m q q0 t : ℚ) : ℚ := -(m * (q - q0)^2 / (2 * t^2))

/-- 自由粒子哈密顿量 H(q,p) = p²/(2m)。 -/
noncomputable def H (m pv : ℚ) : ℚ := pv^2 / (2 * m)

/-- 关键恒等式：∂t S = −p²/(2m)，其中 p = m(q−q0)/t。 -/
theorem dSdt_eq_neg_p_sq (m q q0 t : ℚ) (ht : t ≠ 0) (hm : m ≠ 0) :
    dSdt m q q0 t = -((p m q q0 t)^2 / (2 * m)) := by
  unfold dSdt p
  field_simp

/-- 主定理：自由粒子 Hamilton–Jacobi 方程 ∂t S + H(q, ∂q S) = 0。 -/
theorem hj_free (m q q0 t : ℚ) (ht : t ≠ 0) (hm : m ≠ 0) :
    dSdt m q q0 t + H m (p m q q0 t) = 0 := by
  unfold H
  rw [dSdt_eq_neg_p_sq m q q0 t ht hm]
  ring

/-- 具体数值例（m=2, q=5, q0=1, t=3）：S=16/3, p=8/3, ∂tS=−16/9, H=16/9，∂tS+H=0。 -/
theorem hj_free_numeric :
    dSdt 2 5 1 3 + H 2 (p 2 5 1 3) = 0 ∧ p 2 5 1 3 = 8/3 ∧
      S 2 5 1 3 = 16/3 ∧ dSdt 2 5 1 3 = -(16/9) := by
  unfold dSdt p H S
  norm_num

end LandHJ
