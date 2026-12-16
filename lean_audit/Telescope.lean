-- Telescope.lean: Lean 归纳版 telescoping（路径求和 = 端点差）

theorem tele (f : Nat → Int) : ∀ n : Nat, (List.range n).foldl (fun acc i => acc + (f (i + 1) - f i)) 0 = f n - f 0
  | 0 => by simp
  | n + 1 => by
      rw [List.range_succ, List.foldl_append]
      simp [tele f n]
      omega

theorem tele_closed (f : Nat → Int) (n : Nat) : (List.range n).foldl (fun acc i => acc + (f (i + 1) - f i)) 0 + (f 0 - f n) = 0 := by
  rw [tele f n]
  omega
