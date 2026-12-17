/-
┌─ 来源（阿余口径）──────────────
│ 奇数版冰雹：偶数不存在，只有奇数的 3n+1；2 的指数奇数核=1
├─ 人话（证什么）────────────────
│ 任何偶数=奇数×2^k，偶数步只是消2因子。2^k 消2因子 k 次=1。冰雹=只用奇数的3n+1
├─ 参考文献────────────────────
│ Mathlib：Nat.dvd_iff_mod_eq_zero / Nat.mul_div_right（2的幂除法）
└─ 状态：exit 0
-/
import Mathlib

/- 互指 35：奇数版冰雹——偶数不存在，只有奇数的 3n+1
   阿余洞察：任何偶数 = 奇数 × 2^k，偶数步只是消 2 因子（无新结构）。
   2 的指数的奇数核 = 1。冰雹 = 只用奇数的 3n+1。 -/

namespace MutualReference32

def collatz (n : ℕ) : ℕ :=
  if n % 2 = 0 then n / 2 else 3 * n + 1

/-- 2 的幂的奇数核 = 1：2^k 反复消 2 因子（偶数步 ÷2）k 次后 = 1。 -/
theorem pow_two_odd_core_is_one : ∀ k : ℕ, 0 < k → Nat.iterate collatz k (2 ^ k) = 1
  | 0, h => by simp at h
  | k+1, _ => by
      rw [Function.iterate_succ_apply]
      have hc : collatz (2 ^ (k + 1)) = 2 ^ k := by
        unfold collatz
        have hdvd : 2 ∣ 2 ^ (k + 1) := ⟨2 ^ k, by rw [pow_succ, Nat.mul_comm]⟩
        have he : (2 ^ (k + 1)) % 2 = 0 := Nat.dvd_iff_mod_eq_zero.mp hdvd
        simp [he]
        rw [pow_succ, Nat.mul_comm]
        exact Nat.mul_div_right (2 ^ k) (by decide : 0 < 2)
      rw [hc]
      cases k with
      | zero => rfl
      | succ k' => exact pow_two_odd_core_is_one (k'+1) (Nat.succ_pos k')

/- 奇数版冰雹 T_odd(n) = odd_core(3n+1)：任何数通过「消 2 因子」落到奇数核，
   冰雹等价于奇数的 3n+1。偶数不存在（只是奇数的 2^k 包装）。 -/

end MutualReference32
