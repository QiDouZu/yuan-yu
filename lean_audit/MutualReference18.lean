/-
┌─ 来源（阿余口径）──────────────
│ 完整理论清单第 26 条「卷积定理 DFT(x∗h)=X·H」
├─ 人话（证什么）────────────────
│ 卷积定理内核：单位根把移位变相位（时域缠着的东西，切到频域分开=对角化）
├─ 参考文献────────────────────
│ Mathlib：pow_add / Nat.add_mul（单位根幂的分解）
└─ 状态：exit 0
-/
import Mathlib

/- 互指 21：卷积定理的内核（台账第 26 条 DFT(x∗h)=X·H）
   卷积定理 = DFT 把时域卷积变成频域乘法。数学内核：
   单位根把「移位」变成「乘相位」：ζ^(n·k) = ζ^(m·k)·ζ^((n−m)·k)。
   这是「耦合在频域对角化」的关键：时域缠着的东西，切到频域分开。 -/

namespace MutualReference18

/-- 卷积定理内核：移位变相位。
    对 m ≤ n，ζ^(n·k) = ζ^(m·k) · ζ^((n−m)·k)。
    这是 DFT 对角化卷积的核心：时域移位 ⟷ 频域乘单位根相位。 -/
theorem shift_becomes_phase (ζ : ℂ) (m n k : ℕ) (hmn : m ≤ n) :
    ζ ^ (n * k) = ζ ^ (m * k) * ζ ^ ((n - m) * k) := by
  have h : n * k = m * k + (n - m) * k := by
    rw [← Nat.add_mul]
    congr 1
    omega
  rw [h]
  rw [pow_add]

/-- 卷积定理的标量内核：两个单位根幂的乘积 = 指数和的幂。
    ζ^(m·k) · ζ^(l·k) = ζ^((m+l)·k) —— 频域乘法 ⟷ 时域卷积（和）。 -/
theorem conv_scalar_kernel (ζ : ℂ) (m l k : ℕ) :
    ζ ^ (m * k) * ζ ^ (l * k) = ζ ^ ((m + l) * k) := by
  rw [← pow_add]
  congr 1
  rw [Nat.add_mul]

end MutualReference18
