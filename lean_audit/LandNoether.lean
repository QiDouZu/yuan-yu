/-
┌─ 来源（阿余口径）──────────────
│ 阿余口径：完整理论清单第 55 条「Noether 定理」QM 侧面
├─ 人话（证什么）────────────────
│ 证二维各向同性谐振子的角动量 Q=x·py−y·px 与哈密顿量 Poisson 括号为零（守恒）。
├─ 参考文献────────────────────
│ Mathlib：MvPolynomial.pderiv（形式偏导）；物理：Poisson 括号 {Q,H}=0
├─ 状态────────────────────────
│ 金级·外部结构互推，exit 0
-/
-- LandNoether.lean — 二维各向同性谐振子的 Noether 角动量 Q = x·p_y − y·p_x。
-- 在多项式 Poisson 括号 {f,g} = ∂_x f ∂_{p_x} g − ∂_{p_x} f ∂_x g + ∂_y f ∂_{p_y} g − ∂_{p_y} f ∂_y g 下，
-- 证明 {Q,H} = 0，其中 H = ½(p_x²+p_y²) + ½ω²(x²+y²)。系数环 ℚ。
import Mathlib

namespace LandNoether

open MvPolynomial

/-- 变量编号：0=x, 1=y, 2=p_x, 3=p_y。 -/
abbrev R := MvPolynomial (Fin 4) ℚ

noncomputable def vx : R := X 0
noncomputable def vy : R := X 1
noncomputable def vpx : R := X 2
noncomputable def vpy : R := X 3

/-- 角动量 Q = x·p_y − y·p_x。 -/
noncomputable def Q : R := vx * vpy - vy * vpx

/-- 谐振子哈密顿量 H = ½(p_x²+p_y²) + ½ω²(x²+y²)。 -/
noncomputable def H (ω : ℚ) : R := C (1/2) * (vpx^2 + vpy^2) + C (ω^2/2) * (vx^2 + vy^2)

/-- 二维 Poisson 括号（多项式版本，偏导为形式偏导 pderiv）。 -/
noncomputable def PB (f g : R) : R :=
    pderiv 0 f * pderiv 2 g - pderiv 2 f * pderiv 0 g
  + pderiv 1 f * pderiv 3 g - pderiv 3 f * pderiv 1 g

/-- 主定理：Noether 角动量 Q 与各向同性谐振子 H 的 Poisson 括号恒为零。 -/
theorem poisson_Q_H_zero (ω : ℚ) : PB Q (H ω) = 0 := by
  simp [PB, Q, H, vx, vy, vpx, vpy]
  ring

end LandNoether
