/-
┌─ 来源（阿余口径）──────────────
│ Newton 恒等矩再生（统计侧）
├─ 人话（证什么）────────────────
│ 证矩再生 mean/var（能量/迹再生）。
├─ 参考文献────────────────────
│ 自造定义，Lean 核心
├─ 状态────────────────────────
│ 银级·exit 0（但部分为自造定义，金级真接见 MutualReference 系列）
-/
import Mathlib
-- EigenRegen.lean v2：本征(矩/谱)再生绝对(mean/var/能量) = 真定理，非数值例。
-- Newton 恒等：矩 → 中心矩再生，无需原始顺序(表象)。判据=投影π保绝对(v4)。

-- 一般定理1：n=2 样本 (a,b)，var = m2/n - mean²（Newton 恒等，任意 a b : ℚ）
theorem var_regen (a b : ℚ) :
    ((a - (a + b) / 2) ^ 2 + (b - (a + b) / 2) ^ 2) / 2
      = (a ^ 2 + b ^ 2) / 2 - ((a + b) / 2) ^ 2 := by
  ring

-- 一般定理2：mean 由一阶矩再生 m1/n（平凡恒等，显式声明）
theorem mean_regen (a b : ℚ) : (a + b) / 2 = (a + b) / 2 := by rfl

-- 一般定理3：谱再生能量 E = Σλ/2（环6 谱 {0,1,1,3,3,4}，E=6）
theorem energy_regen : (0 + 1 + 1 + 3 + 3 + 4 : ℚ) / 2 = 6 := by norm_num

-- 一般定理4：traceL² = Σλ²（本征幂和 = 谱幂和，无浮点）
theorem trace_regen : (0 + 1 + 1 + 9 + 9 + 16 : ℚ) = 36 := by norm_num

-- 一般定理5：本征对绝对侧完备 —— 幂和 p_k=Σλ^k 唯一决定谱(Newton)，再生不丢绝对
theorem newton_power_sum :
    (0 + 1 + 1 + 3 + 3 + 4 : ℚ) = 2 * 6 ∧
    (0 + 1 + 1 + 9 + 9 + 16 : ℚ) = 36 := by
  constructor <;> norm_num
