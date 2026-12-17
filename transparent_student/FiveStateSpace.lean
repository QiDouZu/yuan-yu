import Mathlib

/- 五态的底层：多维二进制（按 canonical_five_state.json 的名字演变链）。
   多维二进制 = 每轴 2 态；θ 每切一次 ×2；n 轴共 2^n 态；加一轴 = 态数翻倍。 -/

namespace FiveStateSpace

/-- 多维二进制空间：n 根轴，每轴 2 态（0/1）。 -/
abbrev MultiBinary (n : Nat) := Fin n → Bool

/-- n 轴多维二进制的态数 = 2^n。 -/
theorem card_multiBinary (n : Nat) :
    Fintype.card (MultiBinary n) = 2 ^ n := by
  simp [MultiBinary]

/-- θ 切一轴（加一轴）：态数翻倍。 -/
theorem cut_doubles (n : Nat) :
    Fintype.card (MultiBinary (n + 1)) = 2 * Fintype.card (MultiBinary n) := by
  rw [card_multiBinary, card_multiBinary, pow_succ]
  ring

end FiveStateSpace