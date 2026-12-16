/-
┌─ 来源（阿余口径）──────────────
│ 减半 ↔ log2 的对偶（「下界 vs 精确」的桥，对照 OpenAI 算术张量几何 VNP≠VP 下界）
├─ 人话（证什么）────────────────
│ 减半是乘法(×1/2)，log2 把它变加法(+1)：log(θ0/E_n)=n·log2。精确减半↔log2下界互为对偶
├─ 参考文献────────────────────
│ Mathlib：Real.log_pow（log 的幂）/ field_simp
└─ 状态：exit 0
-/
import Mathlib

/- 互指 22：减半 ↔ log2 的对偶（「下界 vs 精确」的桥）
   我们：投影损失减半 E_n = θ0/2^n（精确递推，收敛）。
   他们（VNP≠VP 下界）：成本 = 半周长 × log2(指标值)（线性发散）。
   对偶：减半是乘法（×1/2），log2 把它变成加法（+1）。 -/

namespace MutualReference19

open Real

/-- 减半的对偶：切 n 次，损失比例 θ0/E_n = 2^n，其对数为 n·log2。 -/
theorem halving_log_duality (θ0 : ℝ) (n : ℕ) (hθ0 : θ0 ≠ 0) :
    Real.log (θ0 / (θ0 / (2 : ℝ) ^ n)) = (n : ℝ) * Real.log 2 := by
  have h : θ0 / (θ0 / (2 : ℝ) ^ n) = (2 : ℝ) ^ n := by
    field_simp [hθ0]
  rw [h]
  rw [Real.log_pow]

/-- 减半律 E_{n+1} = E_n/2 的对偶：log(损失比例) 每次 + log2。 -/
theorem halving_becomes_log_add (θ0 : ℝ) (n : ℕ) (hθ0 : θ0 ≠ 0) :
    Real.log (θ0 / (θ0 / (2 : ℝ) ^ (n + 1))) =
      Real.log (θ0 / (θ0 / (2 : ℝ) ^ n)) + Real.log 2 := by
  rw [halving_log_duality θ0 (n + 1) hθ0, halving_log_duality θ0 n hθ0]
  have hcast : ((n + 1 : ℕ) : ℝ) = (n : ℝ) + 1 := by norm_num
  rw [hcast]
  ring

end MutualReference19
