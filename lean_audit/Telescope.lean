/-
┌─ 来源（阿余口径）──────────────
│ telescoping（DEC 侧面）
├─ 人话（证什么）────────────────
│ 证 telescoping 任意 n + 闭链 holonomy 零。
├─ 参考文献────────────────────
│ 自造定义，omega
├─ 状态────────────────────────
│ 银级·exit 0（但部分为自造定义，金级真接见 MutualReference 系列）
-/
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
