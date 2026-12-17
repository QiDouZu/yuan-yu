/-
┌─ 来源（阿余口径）──────────────
│ 切三方向（阿余口径 cut_threeway.json）
├─ 人话（证什么）────────────────
│ 证耦合不丢(π∘L=id)/投影丢(L∘π≠id)/相对差换帧不变/锁相。
├─ 参考文献────────────────────
│ 自造 List/ℚ 定义，Lean ring
├─ 状态────────────────────────
│ 银级·exit 0（但部分为自造定义，金级真接见 MutualReference 系列）
-/
import Mathlib
-- Coupling.lean：切三方向定理集 —— 耦合(升维不丢) / 相对关系(G4相位差) / 投影(同维丢相对)。
-- 对应口径：切=拓扑耦合结构切分；耦合=33→4 加轴不丢信息；投影=同维读数丢相对；相对关系=θj−θi。

-- 一、耦合：lift 加轴(升维) 再 collapse 投影回 id —— 不丢信息
def lift (x : ℚ) (m : ℕ) : List ℚ := List.replicate m (x / m)
def collapse (v : List ℚ) : ℚ := v.sum
theorem coupling_pi_L (x : ℚ) (m : ℕ) (hm : m ≠ 0) : collapse (lift x m) = x := by
  simp [collapse, lift, List.sum_replicate, hm]; field_simp

-- 二、投影：collapse 后 lift 回不去 —— 丢相对细节（同维投影有损）
theorem projection_L_pi_ne : lift (collapse [1/2, 1/4]) 2 ≠ [1/2, 1/4] := by
  norm_num [lift, collapse]

-- 三、投影损失正交（勾股）：‖y‖² = ‖Lπy‖² + ‖loss‖²，损失正交于可见分量
theorem projection_loss_orthogonal :
    (1/2 : ℚ)^2 + (1/4)^2 = (3/8)^2 + (3/8)^2 + (1/8)^2 + (-1/8)^2 := by
  norm_num
theorem projection_loss_sum_zero : (1/8 : ℚ) + (-1/8) = 0 := by norm_num

-- 四、相对关系：共同平移(换帧)下相对差不变 —— G4 相位差是换帧不变量
theorem relative_diff_shift_invariant (a b g : ℚ) :
    (b + g) - (a + g) = b - a := by
  ring

-- 五、相对关系锁相：同频共同漂移下相位差恒定 —— 锁相=相对差恒定的不动点
theorem phase_lock_constant_diff (θ₁ θ₂ ω t : ℚ) :
    (θ₂ + ω * t) - (θ₁ + ω * t) = θ₂ - θ₁ := by
  ring

-- 六、相对差为 0 ⇔ 两点重合 —— 相对关系度量「差」，差为 0 即无相对
theorem relative_diff_zero_iff (a b : ℚ) : b - a = 0 ↔ a = b := by
  constructor
  · intro h; linarith
  · intro h; linarith
