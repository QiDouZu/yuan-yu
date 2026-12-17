/-
┌─ 来源（阿余口径）──────────────
│ 冰雹的「补配对耦合=无损的耦合形式」
├─ 人话（证什么）────────────────
│ 3n+1 单射（包装不丢信息）；mod2 非单射（抹除有损）。一类错误可无损，抹除有损
├─ 参考文献────────────────────
│ Mathlib：Function.Injective / omega
└─ 状态：exit 0
-/
import Mathlib

/- 互指 24：冰雹的「补配对耦合 = 无损的耦合形式」
   阿余洞察：3n+1 的 +1 是把奇数伪装成偶数的「一类错误（误读）」，但 3n+1 是单射，
   所以这个一类错误是「无损的」（保留 n 全部信息，无舍入）。-/

namespace MutualReference21

/-- 3n+1 是单射：包装不丢信息（无损的一类错误）。-/
theorem three_n_plus_one_injective (n m : ℕ) (h : 3 * n + 1 = 3 * m + 1) :
    n = m := by
  omega

/-- 减半（偶数）是单射：对偶数 n、m，n/2 = m/2 ⟹ n = m。 -/
theorem halving_injective_on_even (n m : ℕ) (hn : n % 2 = 0) (hm : m % 2 = 0)
    (h : n / 2 = m / 2) : n = m := by
  omega

/-- 真正有损的错误（非单射）：mod 2 抹掉高位信息。0 和 2 同余 mod 2，但 0 ≠ 2。 -/
theorem mod_two_not_injective : ¬ (Function.Injective (fun n : ℕ => n % 2)) := by
  intro hinj
  have hmod : (0 : ℕ) % 2 = (2 : ℕ) % 2 := by norm_num
  have hbad : (0 : ℕ) = (2 : ℕ) := hinj hmod
  norm_num at hbad

/- 总结：包装（3n+1）单射无损 vs 抹除（mod 2）非单射有损。 -/

end MutualReference21
