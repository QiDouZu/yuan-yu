/-
┌─ 来源（阿余口径）──────────────
│ 完整理论清单第 24 条「DFT 正交 F F*=NI」
├─ 人话（证什么）────────────────
│ 单位根正交性：不同频率成分正交（垂直、无损切分），这是 DFT 正交的内核
├─ 参考文献────────────────────
│ Mathlib：IsPrimitiveRoot + geom_sum_eq（几何级数）
└─ 状态：exit 0
-/
import Mathlib

/- 互指 19：单位根正交性（台账第 24 条 DFT 正交 F F* = NI 的内核）
   N 次本原单位根 ζ，m 不是 N 的倍数，则 Σ_{k<N} ζ^(m·k) = 0（几何级数求和的零）。
   这是 DFT 正交 F F* = NI 的数学内核：不同频率成分正交（垂直、无损切分）。
   完整陈述：F[j,k]=ζ^(jk)，(F F*)[j,l]=Σ_k ζ^((j−l)k)，j≠l 为 0，j=l 为 N，故 F F* = N·I。 -/

namespace MutualReference16

open scoped BigOperators

/-- 单位根正交性：ζ 是 N 次本原单位根，m 不是 N 的倍数，
    则 Σ_{k<N} ζ^(m·k) = 0。接 Mathlib 的 IsPrimitiveRoot + geom_sum_eq。 -/
theorem root_of_unity_orthogonality (ζ : ℂ) (N : ℕ) (hζ : IsPrimitiveRoot ζ N)
    (m : ℕ) (hm : ¬ N ∣ m) :
    (∑ k ∈ Finset.range N, (ζ ^ m) ^ k) = 0 := by
  have hζm_ne : ζ ^ m ≠ 1 := by
    intro h
    exact hm (IsPrimitiveRoot.dvd_of_pow_eq_one hζ m h)
  have hgeom := geom_sum_eq hζm_ne N
  have hpow : (ζ ^ m) ^ N = 1 := by
    rw [← pow_mul ζ m N]
    rw [Nat.mul_comm m N]
    rw [pow_mul ζ N m]
    rw [IsPrimitiveRoot.pow_eq_one hζ]
    simp
  rw [hgeom, hpow]
  field_simp
  norm_num

/-- DFT 对角项：Σ_{k<N} 1 = N（j=l 时正交性给 N）。 -/
theorem root_of_unity_diagonal (N : ℕ) :
    (∑ _k ∈ Finset.range N, (1 : ℂ)) = N := by
  simp

end MutualReference16
