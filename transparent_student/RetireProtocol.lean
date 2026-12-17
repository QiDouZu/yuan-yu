import Mathlib

/- 透明学生 · 退休协议（抽象形式骨架，不绑定真实权重）。
   状态：hot/cold/frozen/retired。retired = 不再调用但记录保留（可回滚、可审计）。
   energy = 活跃块的分数（retired 计 0）；替换判据 = 新形式分数 ≥ 旧块分数。 -/

namespace RetireProtocol

inductive Status where
  | hot | cold | frozen | retired
  deriving DecidableEq, Repr

structure Block where
  id : Nat
  score : Nat
  status : Status
  deriving Repr

namespace Block

def energy (b : Block) : Nat :=
  if b.status = Status.retired then 0 else b.score

end Block

/-- 热调用：只提升分数，不改状态 -/
def promote (b : Block) (d : Nat) : Block :=
  { b with score := b.score + d }

/-- 冷调用：冻结（记录保留、分数不动；仍可兜底调用） -/
def freeze (b : Block) : Block :=
  { b with status := Status.frozen }

/-- 替换判据：新形式的分数 ≥ 旧块分数才允许退休旧块 -/
def dominates (o n : Block) : Bool :=
  decide (o.score ≤ n.score)

/-- 一步协议：替代尝试。成功 → 旧块 retired（不再调用，记录保留）；否则旧块保持原状态（接续调用兜底） -/
def attempt (o n : Block) : Block :=
  if dominates o n then { o with status := Status.retired } else o

theorem dominates_iff (o n : Block) :
    dominates o n = true ↔ o.score ≤ n.score := by
  simp [dominates]

theorem promote_mono (b : Block) (d : Nat) :
    b.energy ≤ (promote b d).energy := by
  unfold Block.energy promote
  split <;> simp_all <;> omega

theorem freeze_no_loss (b : Block) (hb : b.status ≠ Status.retired) :
    (freeze b).energy = b.energy := by
  unfold Block.energy freeze
  cases hs : b.status with
  | retired => exact absurd hs hb
  | hot => simp
  | cold => simp
  | frozen => simp

theorem attempt_keeps_id (o n : Block) :
    (attempt o n).id = o.id := by
  unfold attempt
  split <;> simp

theorem retire_iff_of_active (o n : Block) (ho : o.status ≠ Status.retired) :
    (attempt o n).status = Status.retired ↔ o.score ≤ n.score := by
  unfold attempt
  by_cases h : dominates o n = true
  · rw [if_pos h]
    constructor
    · intro _; exact (dominates_iff o n).mp h
    · intro _; simp
  · rw [if_neg h]
    constructor
    · intro hs; exact absurd hs ho
    · intro hle; exact absurd ((dominates_iff o n).mpr hle) h

theorem fallback_keeps_block (o n : Block) (h : ¬ o.score ≤ n.score) :
    attempt o n = o := by
  unfold attempt
  have hb : dominates o n = false := by
    simp [dominates, h]
  rw [hb]
  simp

theorem replacement_no_loss (o n : Block) (ho : o.status ≠ Status.retired)
    (hn : n.status ≠ Status.retired) (h : o.score ≤ n.score) :
    o.energy ≤ n.energy := by
  unfold Block.energy
  rw [if_neg ho, if_neg hn]
  exact h

theorem retired_energy_zero (o n : Block) (h : dominates o n = true) :
    (attempt o n).energy = 0 := by
  unfold attempt
  rw [if_pos h]
  simp [Block.energy]

theorem no_worse_required (o n : Block) :
    (attempt o n).status = Status.retired → o.score ≤ n.score ∨ o.status = Status.retired := by
  intro hs
  unfold attempt at hs
  by_cases h : dominates o n = true
  · left; exact (dominates_iff o n).mp h
  · rw [if_neg h] at hs; right; exact hs

end RetireProtocol