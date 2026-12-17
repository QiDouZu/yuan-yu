/- ⚠ DEPRECATED（作废）══════════════════════════════
来源：阿余口径：五态 σ/R_s/A/θ/φ+K1（canonical_five_state.json）
人话：此文件只有 inductive TriState 三个构造子 + rfl 定理，五态没接任何外部结构。
参考文献：无有效引用（rfl）
状态：铜级·deprecated：五态是数据结构不是定理，保留 fivestate.py 作记录
════════════════════════════════════════════════ -/
import Mathlib
-- FiveState.lean：五态（基底）的 Lean 形式化。σ/R_s/A/θ/φ + K1。

-- σ = 三值枚举（离散 3）
inductive TriState where | s0 | s1 | s2
deriving DecidableEq, Repr

-- θ = 角度切分：精度递推 θ→θ/2
def thetaHalving (θ : ℚ) : ℚ := θ / 2
theorem theta_halving_half (θ : ℚ) : thetaHalving θ = θ / 2 := rfl

-- φ = 相位差 = 频率不同（两个同频的东西耦合，切之后相位差=频率差）
def phaseDiff (φ1 φ2 : ℚ) : ℚ := φ2 - φ1
theorem phase_diff_is_freq_diff (φ1 φ2 : ℚ) : phaseDiff φ1 φ2 = φ2 - φ1 := rfl
-- 同频耦合创造频率不同：compose(t,t) 后读数变了（切之后频率差产生）
def compose (a b : ℚ) : ℚ := (a + b) / (1 + a*b)
theorem couple_creates_freq_diff_example : compose (1/2) (1/2) ≠ (1/2) := by
  norm_num [compose]

-- A = 读数（投影）：投影幂等 π(πy)=πy
def proj (a b : ℚ) : ℚ := (a + b) / 2
theorem proj_idempotent (a b : ℚ) : proj (proj a b) (proj a b) = proj a b := by
  unfold proj
  ring_nf

-- R_s = 参考系（轴数 n）：加轴/减轴
def axesAfterCut (n : ℕ) : ℕ := n + 1  -- 加轴
theorem add_axis (n : ℕ) : axesAfterCut n = n + 1 := rfl
