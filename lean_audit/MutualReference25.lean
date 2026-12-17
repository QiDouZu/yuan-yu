/-
┌─ 来源（阿余口径）──────────────
│ 数论的转化 = 切（耦合/投影）。数论是一根直线，也能是维度切分
├─ 人话（证什么）────────────────
│ +1、×3=加轴（耦合单射无损）；÷2=减轴（投影非单射有损）。冰雹=切双向反复
├─ 参考文献────────────────────
│ Mathlib：Function.Injective / Nat.div_le_self / omega
└─ 状态：exit 0
-/
import Mathlib

/- 互指 28：数论的「转化」= 切（耦合/投影）
   阿余洞察：数论是一根直线（一维），转化（+1、×3、÷2）是维度切分（切=耦合）。
   升维（+1、×3）不丢信息（单射）；降维（÷2）丢信息（非单射）。-/

namespace MutualReference25

/-- ÷2 = 减半（减轴，投影）。偶数 n 减半到 n/2（降维）。 -/
theorem halve_is_projection (n : ℕ) :
    n / 2 ≤ n := by exact Nat.div_le_self n 2

/-- 升维（3n+1）不丢信息（单射，耦合）：n ↦ 3n+1 是单射。 -/
theorem three_n_plus_one_injective (n m : ℕ) (h : 3 * n + 1 = 3 * m + 1) : n = m := by
  omega

/-- 降维（÷2）丢信息（非单射，投影）：0 和 1 都 ÷2 到 0。 -/
theorem halve_not_injective : ¬ (Function.Injective (fun n : ℕ => n / 2)) := by
  intro hinj
  have hdiv : (0 : ℕ) / 2 = (1 : ℕ) / 2 := by norm_num
  have hbad : (0 : ℕ) = (1 : ℕ) := hinj hdiv
  norm_num at hbad

/- 总结：数论的转化 = 切的双向。
   +1、×3 = 加轴（耦合，单射无损）；÷2 = 减轴（投影，非单射有损）。
   冰雹 = 奇数耦合升维（3n+1）→ 偶数投影降维（÷2），反复。 -/

end MutualReference25
