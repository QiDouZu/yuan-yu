# HYP-general-to-special 有限范围推进（2026-12-18）

> 猜想（open）：「广义收缩：任意 n>0 迭代 collatzStep 终到 1」= Collatz 型一般猜想（未证）。
> 本轮不是证明它，而是把数值观察 NL-09（n=1..10000 上限 1000 步）升级为 Lean 机器验证的有限范围命题。

## 结果
- 新文件 `bridge_20261218/CollatzFinite.lean`（import MetaModel；`compile_collatz_finite.py`）：
  - `collatz_range_10000 : ∀ m : Fin 9999, ∃ k : Fin 501, Nat.iterate collatzStep k.val (m.val + 1) = 1`
  - `collatz_list_all_true : (List.range 9999).all (fun m => collatzOk (m + 1)) = true`
- 编译：MetaModel olean exit 0（19136 ms）→ CollatzFinite exit 0（40238 ms），log `bridge_20261218/logs/CollatzFinite.lean.log`。
- 范围：1 ≤ n < 10000 全部在 < 501 步内到 1；数值上最大步数 261@6171（JS 复算）。
- 第一次编译 native_decide 判 false：因为 `∀ n : Fin 10000` 含 n=0，而 collatzStep 0=0 永远到不了 1 —— 这是真反例（n=0），所以把范围改成 `m:Fin 9999` 的 `m+1 ∈ [1,9999]`。猜想本身只说 n>0，不矛盾。

## 诚实边界
- **不证明一般 Collatz**，契约 `HYP-general-to-special` 状态仍 `open`。
- 证明靠 `native_decide`：依赖 Lean 编译器求值（trusted，等价于 `Lean.ofReduceBool`），不是纯内核项归约证明。
- 只到 10^4，范围外的数未触及；不声称渐近。
- contract 增加 evidence 两条 + `collatz_progress` 字段；statement 追加有限范围说明。

