/-
┌─ 来源（阿余口径）──────────────
│ 冰雹的「底层」：奇数递推落到 2 的幂，递推能解
├─ 人话（证什么）────────────────
│ 3n+1=2^k 时 n 一步落到 2 的幂（bottom_step）；例子 5→16=2⁴、85→256=2⁸ 到 1
├─ 参考文献────────────────────
│ Mathlib：norm_num（具体例子的冰雹迭代）
└─ 状态：exit 0
-/
import Mathlib

/- 互指 31：冰雹的「底层」——奇数 n 落到 2 的幂，递推能解
   阿余洞察：数字 n = n 根轴的球；×3 升维、+1 换类、÷2 降维。
   解的结构：每个奇数 n 递推地落到 2 的幂（2^k），然后一路减半到 1。-/

namespace MutualReference28

def collatz (n : ℕ) : ℕ :=
  if n % 2 = 0 then n / 2 else 3 * n + 1

/-- 底层一步：若 3n+1 = 2^k 且 n 奇，则 collatz n = 2^k（n 一步落到 2 的幂）。 -/
theorem bottom_step (n k : ℕ) (hn : n % 2 = 1) (h : 3 * n + 1 = 2 ^ k) :
    collatz n = 2 ^ k := by
  unfold collatz
  simp [hn, h]

/-- 直接底层例子：5 → 16 = 2⁴ → 减半 4 次 → 1。 -/
example : collatz 5 = 16 := by
  norm_num [collatz]

example : Nat.iterate collatz 5 5 = 1 := by
  norm_num [collatz]

/-- 直接底层例子：85 → 256 = 2⁸ → 1。 -/
example : Nat.iterate collatz 9 85 = 1 := by
  norm_num [collatz]

/- 解的结构：每个奇数 n 递推地落到某个 2 的幂的底层（3n+1=2^k），
   然后一路减半到 1。冰雹猜想 = 这个「递推落到 2 的幂」对一切 n 成立。
   已证：直接底层（3n+1=2^k）一步到 2 的幂（bottom_step），例子 5、85 到 1。 -/

end MutualReference28
