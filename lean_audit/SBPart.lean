-- SBPart.lean: 任意 n 的分部求和（归纳）
def sb (f g : Nat → Int) : Nat → Int
  | 0 => 0
  | n + 1 => sb f g n + f n * (g (n + 1) - g n)

def sb2 (f g : Nat → Int) : Nat → Int
  | 0 => 0
  | n + 1 => sb2 f g n + g (n + 1) * (f (n + 1) - f n)

theorem sbp (f g : Nat → Int) : ∀ n, sb f g n = f n * g n - f 0 * g 0 - sb2 f g n
  | 0 => by simp [sb, sb2]
  | n + 1 => by
      simp only [sb, sb2]
      rw [sbp f g n]
      simp only [Int.mul_sub]
      rw [Int.mul_comm (g (n + 1)) (f (n + 1)), Int.mul_comm (g (n + 1)) (f n)]
      grind
