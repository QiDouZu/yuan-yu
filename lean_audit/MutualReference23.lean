/-
┌─ 来源（阿余口径）──────────────
│ 冰雹的「错误伪装成必要等式」：奇数必变偶、偶数必减半
├─ 人话（证什么）────────────────
│ 奇数 n 两步 T(T(n))=(3n+1)/2（奇数步后必跟减半）。耦合×3补配对+切÷2减半=一条必然规则
├─ 参考文献────────────────────
│ Mathlib：Nat.add_mod / Nat.mul_mod（3n+1 必偶）
└─ 状态：exit 0
-/
import Mathlib

/- 互指 26：冰雹的「错误伪装成必要等式」
   阿余洞察：包装奇数一定要变偶（3n+1 必偶），偶数一定要减半。
   把耦合（×3 补配对）+ 切（÷2 减半）伪装成一条必然规则：奇数两步 = (3n+1)/2。
   证：奇数 n 的两步 T(T(n)) = (3n+1)/2（奇数步后必跟减半）。-/

namespace MutualReference23

def collatz (n : ℕ) : ℕ :=
  if n % 2 = 0 then n / 2 else 3 * n + 1

/-- 奇数两步 = (3n+1)/2：奇数 n 先 3n+1（必偶），再减半。
    这是「包装伪装成必要等式」的数学形式：奇数步后必跟减半。-/
theorem odd_two_steps (n : ℕ) (hn : n % 2 = 1) :
    collatz (collatz n) = (3 * n + 1) / 2 := by
  unfold collatz
  -- 第一步：n 奇，collatz n = 3n+1
  simp [hn]
  -- 第二步：3n+1 偶，collatz (3n+1) = (3n+1)/2
  have h3n1_even : (3 * n + 1) % 2 = 0 := by
    rw [Nat.add_mod, Nat.mul_mod, hn]
  simp [h3n1_even]

/-- 奇数两步后的奇偶 = (3n+1)/2 的奇偶，取决于 3n+1 的 2-adic 赋值。
    这就是冰雹的关键：奇数步「包装成偶」后能减半几次，取决于 3n+1 能被 2 整除几次。-/
theorem odd_effective_step (n : ℕ) (hn : n % 2 = 1) :
    collatz (collatz n) = (3 * n + 1) / 2 := by
  exact odd_two_steps n hn

/-- 偶数一步 = 减半（诚实切）。-/
theorem even_one_step (n : ℕ) (hn : n % 2 = 0) :
    collatz n = n / 2 := by
  unfold collatz
  simp [hn]

end MutualReference23
