/-
┌─ 来源（阿余口径）──────────────
│ 二次切分：奇数不能一次切（÷2），必须二次切（×3+1 再 ÷2）
├─ 人话（证什么）────────────────
│ 奇数 ÷2 非整数（卡住），必须 ×3+1 变偶再 ÷2。切分本身从降维跳到升维
├─ 参考文献────────────────────
│ Mathlib：Nat.dvd_iff_mod_eq_zero / Nat.add_mod / Nat.mul_mod
└─ 状态：exit 0
-/
import Mathlib

/- 互指 37：二次切分——奇数不能一次切（÷2），必须二次切（×3+1 再 ÷2）
   阿余洞察：一次切分 = ÷2（一根轴，降维）；二次切分 = ×3+1 再 ÷2（跳步，升维）。
   奇数不能直接 ÷2（非整数），所以「先 ×3+1」改切法——切分本身规律在跳。 -/

namespace MutualReference34

/-- 奇数不能一次切：n 奇 ⟹ 2 不整除 n（÷2 非整数）。 -/
theorem odd_cannot_halve (n : ℕ) (hn : n % 2 = 1) :
    ¬ 2 ∣ n := by
  intro h
  rw [Nat.dvd_iff_mod_eq_zero] at h
  omega

/-- 奇数必须二次切：n 奇 ⟹ 2 整除 3n+1（先 ×3+1 变偶，才能 ÷2）。 -/
theorem odd_must_triple_first (n : ℕ) (hn : n % 2 = 1) :
    2 ∣ 3 * n + 1 := by
  rw [Nat.dvd_iff_mod_eq_zero]
  rw [Nat.add_mod, Nat.mul_mod, hn]

/- 二次切分 = 跳步：奇数的一次切分 n/2 非整数（卡住），
   二次切分 (3n+1)/2 是整数（先 ×3+1 跳步，再 ÷2）。
   切分本身从「÷2 降维」跳到「×3+1 再 ÷2 升维」。 -/

end MutualReference34
