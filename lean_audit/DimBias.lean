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
