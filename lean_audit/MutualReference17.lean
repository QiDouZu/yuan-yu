/-
┌─ 来源（阿余口径）──────────────
│ 完整理论清单第 25 条「Parseval 定理 Σ|x|²=(1/N)Σ|X|²」
├─ 人话（证什么）────────────────
│ 单位根在单位圆上（|ζ|=1），所以 DFT 变换保范=不丢能量（无损切分）
├─ 参考文献────────────────────
│ Mathlib：IsPrimitiveRoot + norm_pow + pow_eq_one_iff_of_nonneg
└─ 状态：exit 0
-/
import Mathlib

/- 互指 20：单位根在单位圆上（台账第 25 条 Parseval 保能量的核心）
   |ζ| = 1 ⟹ DFT 变换保范（不丢能量）。
   从 ζ^N = 1 推出 ‖ζ‖^N = 1，再推 ‖ζ‖ = 1（用 norm_pow + pow_eq_one_iff_of_nonneg）。 -/

namespace MutualReference17

open scoped BigOperators

/-- 单位根在单位圆上：ζ^N = 1（N≠0）⟹ ‖ζ‖ = 1。
    这是 Parseval（DFT 保能量）的核心：|ζ|=1 才保范。 -/
theorem root_of_unity_norm_eq_one (ζ : ℂ) (N : ℕ) (hζ : IsPrimitiveRoot ζ N) (hN : N ≠ 0) :
    ‖ζ‖ = 1 := by
  have hpow : ‖ζ ^ N‖ = 1 := by
    rw [IsPrimitiveRoot.pow_eq_one hζ]
    exact NormOneClass.norm_one
  have hnorm : ‖ζ‖ ^ N = 1 := by
    rw [← norm_pow ζ N]
    exact hpow
  exact (pow_eq_one_iff_of_nonneg (norm_nonneg ζ) hN).mp hnorm

/-- 等价形式：normSq ζ = 1（即 ζ 的模平方 = 1）。 -/
theorem root_of_unity_normSq_eq_one (ζ : ℂ) (N : ℕ) (hζ : IsPrimitiveRoot ζ N) (hN : N ≠ 0) :
    Complex.normSq ζ = 1 := by
  rw [Complex.normSq_eq_norm_sq]
  rw [root_of_unity_norm_eq_one ζ N hζ hN]
  norm_num

/-- Parseval 的标量内核：‖ζ·x‖ = ‖x‖（单位根乘向量不改变范数，保能量）。 -/
theorem unit_root_scaling_preserves_norm (ζ x : ℂ) (hζ : ‖ζ‖ = 1) :
    ‖ζ * x‖ = ‖x‖ := by
  rw [norm_mul]
  rw [hζ]
  norm_num

end MutualReference17
