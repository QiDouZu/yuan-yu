/-
┌─ 来源（阿余口径）──────────────
│ 树上 H¹=0（DEC 侧面，口径台账）
├─ 人话（证什么）────────────────
│ 证任意树上任意 1-cochain 都是 δf（势存在，沿父链累加）。
├─ 参考文献────────────────────
│ 自造 pot 定义，omega（递归势）
├─ 状态────────────────────────
│ 银级·exit 0（但部分为自造定义，金级真接见 MutualReference 系列）
-/
-- D9_TreeCohomology.lean
-- D9 树上 H¹=0：任意树（根 + 父指针 + 严格下降的秩 = 无环且连通到根）上，
-- 任意 1-cochain w 都是某个 0-cochain 的 δ：w = δf（势沿父链累加存在）。
-- 不 import Mathlib；只用 Lean 4.36.0 核心。

namespace D9Tree

variable {α : Type} [DecidableEq α]

/-- 树上沿父指针累加的势：根处 0；非根 v 处 w(v)+pot(parent v)。
    终止性由 rank 严格下降 hdec 保证（→ 无环、每点沿父链必到根）。 -/
def pot (root : α) (parent : α → α) (rank : α → Nat)
    (hdec : ∀ v : α, v ≠ root → rank (parent v) < rank v)
    (w : α → Int) (v : α) : Int :=
  if _hv : v = root then 0 else w v + pot root parent rank hdec w (parent v)
termination_by rank v
decreasing_by
  exact hdec v _hv

/-- 根处势为 0。 -/
theorem pot_root (root : α) (parent : α → α) (rank : α → Nat)
    (hdec : ∀ v : α, v ≠ root → rank (parent v) < rank v) (w : α → Int) :
    pot root parent rank hdec w root = 0 := by
  rw [pot]
  simp

/-- D9 主定理（父边）：任意非根 v，势沿父边之差正是 cochain w(v)。 -/
theorem pot_delta (root : α) (parent : α → α) (rank : α → Nat)
    (hdec : ∀ v : α, v ≠ root → rank (parent v) < rank v) (w : α → Int) (v : α)
    (hv : v ≠ root) :
    pot root parent rank hdec w v - pot root parent rank hdec w (parent v) = w v := by
  rw [pot]
  simp only [hv, ↓reduceDIte]
  omega

/-- 树 cochain 的 δ 形式：对每条父边 (parent v → v)，δ(pot)(parent v, v) = w v。 -/
def delta (f : α → Int) (u v : α) : Int := f v - f u

theorem pot_is_delta (root : α) (parent : α → α) (rank : α → Nat)
    (hdec : ∀ v : α, v ≠ root → rank (parent v) < rank v) (w : α → Int) (v : α)
    (hv : v ≠ root) :
    delta (pot root parent rank hdec w) (parent v) v = w v := by
  simp only [delta]
  exact pot_delta root parent rank hdec w v hv

/-- H¹=0 的存在形式：任意树上任意 1-cochain w，都存在势 f 使 f(v)−f(parent v)=w(v)。 -/
theorem tree_cochain_exact (root : α) (parent : α → α) (rank : α → Nat)
    (hdec : ∀ v : α, v ≠ root → rank (parent v) < rank v) (w : α → Int) :
    ∃ f : α → Int, ∀ v : α, v ≠ root → f v - f (parent v) = w v := by
  refine ⟨pot root parent rank hdec w, ?_⟩
  intro v hv
  exact pot_delta root parent rank hdec w v hv

/-- 势的显式闭式（沿父链逐步展开，对步数归纳）：
    pot(v) = Σ_{i<k} w(parent^i v)，当 parent^k v = root。这里只给一步展开式。 -/
theorem pot_step (root : α) (parent : α → α) (rank : α → Nat)
    (hdec : ∀ v : α, v ≠ root → rank (parent v) < rank v) (w : α → Int) (v : α)
    (hv : v ≠ root) :
    pot root parent rank hdec w v = w v + pot root parent rank hdec w (parent v) := by
  rw [pot]
  simp [hv]

end D9Tree
