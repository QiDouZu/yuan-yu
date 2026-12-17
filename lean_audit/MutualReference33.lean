/-
┌─ 来源（阿余口径）──────────────
│ 奇数对齐：奇数的归约 = (3n+1)/2 = 1.5n+0.5（去小数），向上部的奇数对齐
├─ 人话（证什么）────────────────
│ 3n+1 偶所以 ÷2 是整数（对齐）；对齐的奇偶由 n mod 4 决定（n≡1 继续、n≡3 停）
├─ 参考文献────────────────────
│ Mathlib：Nat.add_mod / Nat.mul_mod / omega
└─ 状态：exit 0
-/
import Mathlib

/- 互指 36：奇数对齐——奇数的归约 = (3n+1)/2 = 1.5n + 0.5（去小数）
   阿余洞察：归约无法验明是因为没对齐。奇数的归约规则 = (3n+1)/2，
   这是「向上部的奇数对齐」，奇数和奇数的递推结构。-/

namespace MutualReference33

/-- 奇数 n 的 3n+1 是偶数（被 2 整除），所以 (3n+1)/2 是整数（对齐）。 -/
theorem odd_three_n_plus_one_even (n : ℕ) (hn : n % 2 = 1) :
    (3 * n + 1) % 2 = 0 := by
  rw [Nat.add_mod, Nat.mul_mod, hn]

/-- 对齐后的奇偶由 n mod 4 决定（承接 MutualReference31）：
    n ≡ 1 (mod 4)：3n+1 被 4 整除，(3n+1)/2 还是偶（继续对齐）；
    n ≡ 3 (mod 4)：3n+1 只被 2 整除，(3n+1)/2 是奇（对齐到奇数，停）。-/
theorem align_parity_mod4 (n : ℕ) (hn : n % 4 = 1) :
    ((3 * n + 1) / 2) % 2 = 0 := by
  omega

theorem align_parity_mod4_odd (n : ℕ) (hn : n % 4 = 3) :
    ((3 * n + 1) / 2) % 2 = 1 := by
  omega

/- 核心：奇数的「对齐」n → (3n+1)/2，若偶继续 ÷2 直到奇。
   这是奇数和奇数的递推（对齐到上部奇数）。
   精确形式：(3n+1)/2 = 1.5n + 0.5（n 奇，去小数）。-/

end MutualReference33
