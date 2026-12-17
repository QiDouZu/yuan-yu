/-
┌─ 来源（阿余口径）──────────────
│ Doppler 互易/同态（口径台账相对论侧）
├─ 人话（证什么）────────────────
│ 证 Doppler 互易、同态。
├─ 参考文献────────────────────
│ 自造 ℚ 定义，Lean ring（真版见 MutualReference.lean doppler_hom）
├─ 状态────────────────────────
│ 银级·exit 0（但部分为自造定义，金级真接见 MutualReference 系列）
-/
import Mathlib
def k (t:ℚ) : ℚ := (1+t)/(1-t)
def comp (a b:ℚ) : ℚ := (a+b)/(1+a*b)
theorem doppler_recip (t:ℚ)(h1:1-t≠0)(h2:1+t≠0) : k t * k (-t) = 1 := by simp [k]; field_simp <;> try ring
-- 去分母多项式形式的一般同态 (ring, 无除法侧条件): k(comp)=k*k 的清分母恒等
theorem doppler_hom_cross (a b:ℚ) : (1+a*b+a+b)*(1-a)*(1-b) = (1+a*b-a-b)*(1+a)*(1+b) := by ring