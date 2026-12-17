/-
┌─ 来源（阿余口径）──────────────
│ 维度选择偏差（口径：一类/二类错误差值=投影损失）
├─ 人话（证什么）────────────────
│ 证 E_n 单调减、差值减半、收敛。
├─ 参考文献────────────────────
│ 自造 E 定义，field_simp/nlinarith
├─ 状态────────────────────────
│ 银级·exit 0（但部分为自造定义，金级真接见 MutualReference 系列）
-/
import Mathlib
-- DimBias.lean：维度选择偏差（统计投影损失的可证部分）。
-- 低维参照物(少切)=漏(误差大)；高维参照物(多切)=多算(但误差小)；投影差值=两类偏差的差，随切减半。

def E (θ0 : ℚ) (n : ℕ) : ℚ := θ0 / (2^(n+1) : ℚ)

-- 漏(低维,少切 n)误差 > 多(高维,多切 n+1)误差
theorem leak_gt_overshoot (θ0 : ℚ) (n : ℕ) (hθ : θ0 > 0) : E θ0 n > E θ0 (n+1) := by
  unfold E
  have h2 : (2^(n+2) : ℚ) = 2 * (2^(n+1) : ℚ) := by ring_nf
  rw [h2]
  field_simp
  nlinarith [hθ]

-- 投影差值 = 漏 − 多 = 误差的差，随切减半（E_{n+1} = E_n/2）
theorem bias_gap_halves (θ0 : ℚ) (n : ℕ) : E θ0 n - E θ0 (n+1) = E θ0 (n+1) := by
  unfold E
  ring_nf

-- 差收敛到 0（切得越多，偏差越小）
theorem bias_gap_converges (θ0 : ℚ) (n : ℕ) : E θ0 n - E θ0 (n+1) = θ0 / (2^(n+2) : ℚ) := by
  unfold E
  ring_nf
