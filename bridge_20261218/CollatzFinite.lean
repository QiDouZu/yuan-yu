/-
CollatzFinite · 对 HYP-general-to-special 的一个有限范围推进（2026-12-18）

阿余口径：猜想形式「广义收缩：任意 n>0 迭代 collatzStep 终到 1」（HYP-general-to-special，open）。
这个文件不证明一般 Collatz 猜想，只把 NL-09 的数值观察升级成 Lean 机器验证的有限范围命题：
  n < 10000 时存在 k < 501 使 iterate collatzStep k n = 1。
方法：native_decide（对有限 Fintype 命题做编译器求值）。
诚实边界：有限范围 ≠ 对所有 n；不改变 HYP-general-to-special 的 open 状态；
          native_decide 依赖 Lean 的求值/编译器，不是纯内核项归约证明。
-/
import MetaModel

namespace CollatzFinite

open MetaModel

/-- 有限范围 Collatz 验证：所有 1 ≤ n < 10000（即 m+1, m:Fin 9999）都在 < 501 步内到 1。 -/
theorem collatz_range_10000 :
    ∀ m : Fin 9999, ∃ k : Fin 501, Nat.iterate collatzStep k.val (m.val + 1) = 1 := by
  native_decide

/-- 等价的可计算版（Bool）：range 上 all collatzOk。 -/
def collatzOk (n : ℕ) : Bool :=
  (List.range 501).any (fun k => decide (Nat.iterate collatzStep k n = 1))

theorem collatz_list_all_true : (List.range 9999).all (fun m => collatzOk (m + 1)) = true := by
  native_decide

end CollatzFinite
