import Mathlib

/- 互指 34：冰雹升维/降维的「精确规律」——由 n mod 4 决定
   玩冰雹发现：n ≡ 1 (mod 4) ⟹ 3n+1 被 4 整除（降维）；n ≡ 3 (mod 4) ⟹ 3n+1 只被 2 整除（升维）。
   这是确定的关系（非概率）。-/

namespace MutualReference31

/-- n ≡ 1 (mod 4) ⟹ 3n+1 被 4 整除（降维 ≥2 次，净收缩）。 -/
theorem mod4_one_gives_div4 (n : ℕ) (h : n % 4 = 1) :
    (3 * n + 1) % 4 = 0 := by
  omega

/-- n ≡ 3 (mod 4) ⟹ 3n+1 只被 2 整除一次（v2=1，净升维）。 -/
theorem mod4_three_gives_v2_one (n : ℕ) (h : n % 4 = 3) :
    (3 * n + 1) % 4 = 2 := by
  omega

/- 精确规律：奇数 n 的冰雹第一步由 n mod 4 决定。
   n ≡ 1 (mod 4)：3n+1 被 4 整除，降维≥2，净收缩；
   n ≡ 3 (mod 4)：3n+1 只被 2 整除，降维1，净升维。各占一半。 -/

end MutualReference31
