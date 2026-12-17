/-
┌─ 来源（阿余口径）──────────────────────────────
│ 阿余口径：投影丢相对（L∘π≠id，损失正交勾股）+ DEC 的 δ=∂* 伴随
├─ 人话（这个文件证什么）────────────────────────
│ 证明：投影损失勾股（正交投影分解 ‖y‖²=‖πy‖²+‖损失‖²）；余边界 δ 是边界 ∂ 的伴随（⟨∂†y,x⟩=⟨y,∂x⟩）。
├─ 参考文献───────────────────────────────────
│ Mathlib：norm_add_sq（勾股定理）；Submodule.starProjection_inner_eq_zero（正交投影）；ContinuousLinearMap.adjoint_inner_left（伴随）
└─ 状态：Lean 4.36.0 编译 exit 0 已验证
-/
import Mathlib
import Mathlib.Analysis.InnerProductSpace.Projection.Basic
import Mathlib.Analysis.InnerProductSpace.Adjoint

/- 互指 4/5：投影损失勾股 + δ=∂* 伴随（接 Mathlib 内积空间结构，2026-12-18）
   互指 4：DEC 的"投影有损、损失正交勾股" = 内积空间勾股定理 norm_add_sq
   互指 5：DEC 的"δ=∂* 伴随" = 连续线性映射伴随 adjoint_inner_left
-/

namespace MutualReference2

open scoped InnerProductSpace

-- ============ 互指 4：投影损失勾股 ============

/-- 勾股定理：正交 ⟹ 范数平方可加。
    Mathlib 的 norm_add_sq 在 inner=0 时退化——投影损失的交叉项消失。-/
theorem pythagoras_of_orthogonal {E : Type*} [NormedAddCommGroup E]
    [InnerProductSpace ℝ E] (u v : E) (h : inner (𝕜 := ℝ) u v = 0) :
    ‖u + v‖ ^ 2 = ‖u‖ ^ 2 + ‖v‖ ^ 2 := by
  rw [norm_add_sq (𝕜 := ℝ)]
  simp [h]

/-- 互指 4 主定理：正交投影分解的勾股。
    y 分解成投影分量（在 K 内）与损失（在 K⊥ 内），两者正交，
    所以 ‖y‖² = ‖投影‖² + ‖损失‖² —— 投影损失可量化、有界。-/
theorem projection_loss_pythagoras {E : Type*} [NormedAddCommGroup E]
    [InnerProductSpace ℝ E] [CompleteSpace E]
    (K : Submodule ℝ E) [K.HasOrthogonalProjection] (y : E) :
    ‖y‖ ^ 2 = ‖(K.starProjection y : E)‖ ^ 2 + ‖y - (K.starProjection y : E)‖ ^ 2 := by
  let py : E := (K.starProjection y : E)
  have hinner : inner (𝕜 := ℝ) (y - py) py = 0 := by
    have hpy_mem : (K.starProjection y : E) ∈ K := Submodule.coe_mem _
    simpa [py] using (Submodule.starProjection_inner_eq_zero (K := K) y (K.starProjection y) hpy_mem)
  have hsymm : inner (𝕜 := ℝ) py (y - py) = 0 := by
    simpa [real_inner_comm] using hinner
  have hpyth := pythagoras_of_orthogonal (E := E) py (y - py) hsymm
  simpa [py] using hpyth

-- ============ 互指 5：δ=∂* 伴随 ============

/-- 互指 5 主定理：连续线性映射的伴随关系 ⟨A†y, x⟩ = ⟨y, Ax⟩。
    这是 DEC 里"余边界 δ = 边界 ∂ 的伴随"在 Mathlib 里的精确形式：
    δ 就是 ∂†。-/
theorem codiff_is_adjoint_of_diff {E F : Type*}
    [NormedAddCommGroup E] [NormedAddCommGroup F]
    [InnerProductSpace ℝ E] [InnerProductSpace ℝ F] [CompleteSpace E] [CompleteSpace F]
    (d : E →L[ℝ] F) (x : E) (y : F) :
    inner (𝕜 := ℝ) ((ContinuousLinearMap.adjoint d) y) x = inner (𝕜 := ℝ) y (d x) := by
  exact ContinuousLinearMap.adjoint_inner_left d x y

end MutualReference2
