-- Potential.lean: 势存在（路径版）：给定边上 w，定义累积势 pot，使 δpot = w
def delta (f : Int → Int) (u v : Int) : Int := f v - f u

def pot (w : Nat → Int) : Nat → Int
  | 0 => 0
  | n + 1 => pot w n + w n

theorem pot_delta (w : Nat → Int) (n : Nat) : pot w (n + 1) - pot w n = w n := by
  simp [pot]
  omega
