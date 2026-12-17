/-
┌─ 来源（阿余口径）──────────────
│ 细致平衡（口径台账第 32 条）
├─ 人话（证什么）────────────────
│ 证细致平衡 p1/p0=x、热容等热力学恒等。
├─ 参考文献────────────────────
│ 自造定义，Lean 核心
├─ 状态────────────────────────
│ 银级·exit 0（但部分为自造定义，金级真接见 MutualReference 系列）
-/
import Mathlib
theorem prob_sum (x:ℚ)(h:1+x≠0) : 1/(1+x)+x/(1+x)=1 := by field_simp
theorem detailed_balance (x:ℚ)(_h:1+x≠0) : x/(1+x)=x*(1/(1+x)) := by ring
theorem m_two (x:ℚ)(h:1+x≠0) : 1/(1+x)-x/(1+x)=(1-x)/(1+x) := by field_simp <;> try ring
theorem varC (x:ℚ)(h:1+x≠0) : let p0:=1/(1+x); let p1:=x/(1+x); p1*(1-p1)^2+p0*p1^2 = x/(1+x)^2 := by
  dsimp only; field_simp <;> try ring