/-
┌─ 来源（阿余口径）──────────────
│ 冰雹的数论耦合形式：奇数（切）、3（乘3升维）、+1（加1补配对）
├─ 人话（证什么）────────────────
│ 3 是奇数 ⟹ ×3 在 mod2 奇偶参照系下是恒等（不改类），+1 是平移（换类）。数论耦合形式=切的三件套
├─ 参考文献────────────────────
│ Mathlib：Nat.mul_mod / Nat.add_mod（奇偶运算）
└─ 状态：exit 0
-/
import Mathlib

/- 互指 25：冰雹的数论耦合形式——「3 是奇、×3 保持奇偶、+1 改变奇偶」
   阿余洞察：奇数（触发）、3（乘）、+1（加）三个都是耦合元素，全在 mod 2 奇偶参照系里。-/

namespace MutualReference22

/-- 3 是奇数：3 在 mod 2 参照系下是「奇」类。 -/
theorem three_is_odd : 3 % 2 = 1 := by norm_num

/-- ×3 保持奇偶性：3 是奇数，所以 n 的奇偶 = 3n 的奇偶。 -/
theorem mul_three_preserves_parity (n : ℕ) :
    (3 * n) % 2 = n % 2 := by
  rw [Nat.mul_mod, three_is_odd]
  omega

/-- n 奇 ⟹ 3n 奇：奇×奇=奇（×3 不把奇变偶）。 -/
theorem odd_times_three_odd (n : ℕ) (hn : n % 2 = 1) :
    (3 * n) % 2 = 1 := by
  rw [mul_three_preserves_parity, hn]

/-- +1 改变奇偶性：n 奇 ⟹ n+1 偶（+1 是奇偶参照系下的平移，换类）。 -/
theorem add_one_flips_parity (n : ℕ) (hn : n % 2 = 1) :
    (n + 1) % 2 = 0 := by
  omega

/-- 耦合形式合起来：奇数 n → ×3 保持奇 → +1 变偶（包装成偶）。 -/
theorem odd_to_even_via_three_plus_one (n : ℕ) (hn : n % 2 = 1) :
    (3 * n + 1) % 2 = 0 := by
  omega

end MutualReference22
