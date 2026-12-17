import Mathlib

/- 互指 38：湿件散热保温的「恒温稳态」= 冰雹吸引子循环 1→4→2→1
   理论推导：
   1 奇 → 3·1+1=4（升维产热）；4 偶 → 4÷2=2（降维散热）；2 偶 → 2÷2=1（散热回 1）。
   所以 1→4→2→1 是周期 3 的循环 = 冰雹的恒温稳态（不动点）= 散热保温的稳态维持。 -/

namespace MutualReference35

def collatz (n : ℕ) : ℕ :=
  if n % 2 = 0 then n / 2 else 3 * n + 1

/-- 恒温稳态：1→4→2→1 是周期 3 的循环（散热保温的稳态维持）。 -/
theorem collatz_cycle_one_four_two :
    collatz 1 = 4 ∧ collatz 4 = 2 ∧ collatz 2 = 1 := by
  norm_num [collatz]

/-- 循环回到起点：连续三步 1→4→2→1 回到 1（稳态，不动点）。 -/
theorem collatz_cycle_returns :
    Nat.iterate collatz 3 1 = 1 := by
  norm_num [collatz, Nat.iterate]

/- 散热保温的对应：
   1→4（升维产热）→2（降维散热）→1（散热回稳态）。
   周期 3 循环 = 恒温稳态（吸引子），对应生命/自创生的「自环/不动点」。 -/

end MutualReference35
