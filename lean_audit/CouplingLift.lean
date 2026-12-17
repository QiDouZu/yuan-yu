/-
┌─ 来源（阿余口径）──────────────
│ 耦合补投影丢（阿余口径：看到无法接入=用耦合升维补）
├─ 人话（证什么）────────────────
│ 证投影丢相对、耦合(π,Δ)唯一重建、lift 是逆。
├─ 参考文献────────────────────
│ 自造 ℚ 定义，Lean ring
├─ 状态────────────────────────
│ 银级·exit 0（但部分为自造定义，金级真接见 MutualReference 系列）
-/
import Mathlib
-- CouplingLift.lean：耦合接入落地验证 —— 投影丢相对 vs 耦合(加相对差轴)补全。
-- 回应阿余诊断：看到无法接入=该用耦合升维补，不是继续同维投影逼近。

def proj (y : ℚ × ℚ) : ℚ := (y.1 + y.2) / 2
def rel (y : ℚ × ℚ) : ℚ := y.2 - y.1
def lift (p d : ℚ) : ℚ × ℚ := (p - d / 2, p + d / 2)

-- 定理A：投影丢（不是单射）—— π([1,3])=π([2,2]) 但 [1,3]≠[2,2]
theorem proj_not_injective : proj (1, 3) = proj (2, 2) ∧ ((1, 3) : ℚ × ℚ) ≠ (2, 2) := by
  constructor
  · norm_num [proj]
  · norm_num

-- 定理B：耦合补（(proj,rel) 唯一重建 y）
theorem couple_reconstructs (a b : ℚ) : lift (proj (a, b)) (rel (a, b)) = (a, b) := by
  unfold lift proj rel
  ring_nf

-- 唯一性：lift 是 (proj,rel) 的逆（给定 p,d 唯一回到投影+相对差）
theorem couple_unique (p d : ℚ) : proj (lift p d) = p ∧ rel (lift p d) = d := by
  constructor
  · unfold proj lift; ring_nf
  · unfold rel lift; ring_nf
