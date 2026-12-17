/-
┌─ 来源（阿余口径）──────────────
│ 势存在（DEC 侧面，闭1-cochain⇒势）
├─ 人话（证什么）────────────────
│ 证势存在。
├─ 参考文献────────────────────
│ 自造定义，Lean 核心
├─ 状态────────────────────────
│ 银级·exit 0（但部分为自造定义，金级真接见 MutualReference 系列）
-/
-- Potential.lean: 势存在（路径版）：给定边上 w，定义累积势 pot，使 δpot = w
def delta (f : Int → Int) (u v : Int) : Int := f v - f u

def pot (w : Nat → Int) : Nat → Int
  | 0 => 0
  | n + 1 => pot w n + w n

theorem pot_delta (w : Nat → Int) (n : Nat) : pot w (n + 1) - pot w n = w n := by
  simp [pot]
  omega
