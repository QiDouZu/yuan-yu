/-
┌─ 来源（阿余口径）──────────────
│ 冰雹猜想（3n+1）的「切」结构
├─ 人话（证什么）────────────────
│ 偶数步=减半（切）；奇数步 3n+1 后必偶数（包装误导后必跟切）
├─ 参考文献────────────────────
│ Mathlib：Nat.add_mod / Nat.mul_mod（奇偶）
└─ 状态：exit 0
-/
import Mathlib

/- 互指 23：冰雹函数的「切」结构（可证子结构）
   冰雹函数 T：偶数减半（=切），奇数 3n+1（=包装成偶数，一类错误）。
   证：奇数步后必偶数（包装后必跟切）；偶数步就是减半（切）。-/

namespace MutualReference20

def collatz (n : ℕ) : ℕ :=
  if n % 2 = 0 then n / 2 else 3 * n + 1

/-- 奇数步后必偶数：n 奇 ⟹ 3n+1 偶（包装误导后必跟减半）。 -/
theorem collatz_odd_gives_even (n : ℕ) (hn : n % 2 = 1) :
    (3 * n + 1) % 2 = 0 := by
  rw [Nat.add_mod, Nat.mul_mod, hn]

/-- 偶数步 = 减半：collatz 对偶数就是 n/2（切）。 -/
theorem collatz_even_halves (n : ℕ) (hn : n % 2 = 0) :
    collatz n = n / 2 := by
  unfold collatz
  simp [hn]

end MutualReference20
