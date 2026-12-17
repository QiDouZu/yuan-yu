# 推导记录的形式 · 统一四段式（2026-12-18 · 口径）

> 阿余：「推导记录是主体；Lean 产物不降级，而是表述其命题与假设和规则与结论，作为一次推导的形式，作为参考；权威的这种形式作为高价值参考。」

## 1. 推导记录是主体（每条结论都要有）

```
推导记录 =
  命题 P      一句话 + 式子（要得到什么）
  假设 H      模型对象、量词、范围（在什么里谈）——每条都要能被单独检验
  规则 R / 步骤 D  每一步：做什么 / 依据（定义展开、代数恒等、已有定理、权威标准、实验）/ 中间式
  结论 C      与 P 逐字对上（从 D 推出）
  边界 R     成立范围、不能外推到哪、近似/极限/模型级限定
  证伪 F     怎么推翻（找什么反例、什么条件失效）
  正例 / 反例  可代入核对的例子
```

样例：`audit/contract/derivations/R_accel_lorentz.md`、`R_obs_proj.md`、`R_ln2_bridge.md`。

## 2. Lean 产物 = 一次形式化推导的参考（不降级）

Lean 定理不写成「optional footnote」，按同一四段式表述它：

| 段 | 在 Lean 产物里对应什么 | 例：`accel_exp`（MetaModel.lean:101） |
|---|---|---|
| 命题 P | theorem 的结论（type 的结论部分） | `accelReading a τ ω₀ = ω₀ * Real.exp (-(a * τ))` |
| 假设 H | binders、hypotheses、typeclasses（`[InnerProductSpace ℝ E]` 之类） | `(a τ ω₀ : ℝ)` |
| 规则 R | Lean 的推理规则 + 用到的 tactic/引理（形状索引的 tactics/lemmas_used/mathlib_hits） | `ring,rw,calc,unfold`；`Real.cosh_sub_sinh` |
| 结论 C | 闭项证明给出的结论（`by ...` 之后的闭项） | `ω₀·(cosh(aτ)−sinh(aτ)) = ω₀·exp(−aτ)` |
| 边界 | scope.outside / blocker（Lean type 未写的物理背景不证） | 瞬时共动 toy；不是 Unruh 温度 |

**它证了什么、没证什么要写清**：`accel_exp` 只覆盖 D4–D5 的代数化简；D1（世界线→快度 aτ）、D3（boost 频率律）不在 Lean type 里，只在假设/模型里。Lean 是一次**形式化推导的参考**，不是结论的代理人。

## 3. 权威 = 同一形式的高价值参考

权威（Einstein / Carroll / N&C / Arnold / Strogatz / Jaynes / Cover–Thomas / Preskill…）也按四段式登记它**自己的**：

- 命题 P：原文声称什么（带坐标、页码/节号）；
- 假设 H：原文自己的模型、公理、适用条件（必填；不能只抄结论）；
- 规则 R：原文是一手证明、综述转述、实验数据、还是 conjecture/suggest（级别 lead实测 / 子代理实测 / 未验）；
- 结论 C + 边界：原文的成立域；**外推到我们模型时的落差**。

例：Einstein §7 Doppler 的命题是 ω′=ωβ(1−lv/c)，它的假设是惯性系、光速不变、接收器瞬时速度；我们的 `accel_exp` 用它来支撑 D3 的局部瞬时共动读数——**这是把权威当高价值参考，不是当证明**。

## 4. 三者的位置（按权重排）

1. **推导记录（主体）**：命题—假设—规则—结论—边界—证伪—正反例；
2. **Lean 产物（形式化参考）**：同一四段式，机检覆盖其中哪几步要明说；
3. **权威（高价值参考）**：同一四段式，带原文坐标与原文假设。

参考面不是门槛：`proven` 的判据是推导记录完整 + 依据可复核；Lean exit 0 不再是硬门（改为参考面说明）。

