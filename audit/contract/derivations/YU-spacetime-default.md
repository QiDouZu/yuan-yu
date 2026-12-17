# 推导记录 · YU-spacetime-default

> 自动派生（来自 derivation_records.json / contracts.json；结构化记录，待人逐字复核）。

## 命题 P

我以为 时空一体；空间=默认耦合形式，默认又是投影；投影磨损

形式语句：空间=默认耦合（耦合图→距离→投影）+ 时间=耦合频率（H 生成时间，频率=谱隙，同频⟺同谱隙）

## 假设 H（模型 / 范围）

- 待定义耦合H/g/空间graph-metric/磨损量

scope.regime: toy

domain: 空间=默认耦合（耦合图→距离→投影非单射）+ 时间=耦合频率（H 生成、谱隙）toy 已编译

## 规则 / 步骤（形式化参考：命题 ← 假设 ⇒ 规则 ⇒ 结论）

### space_default_coupling_verified（bridge_20261218/MetaModel.lean:874）
- P 命题：(couplingDist n (fun _ _ => c) i j = 1 / (1 + c)) ∧ (∃ g₁ g₂ : Fin n → Fin n → ℝ, g₁ ≠ g₂ ∧ spaceProj n k (le_of_lt hk) g₁ = spaceProj n k (le_of_lt hk) g₂)
- H 假设：binders=(n k : ℕ) (hk : k < n) (c : ℝ) (i j : Fin n)；hypotheses=[{'name': 'hk', 'type': 'k < n'}]；typeclasses=[]；model_tags=['finn', 'nat', 'real']
- R 规则：style=term；tactics=[]；lemmas_used=['default_coupling_uniform', 'spaceProj_noninjective']；mathlib_hits=[]
- C 结论：(couplingDist n (fun _ _ => c) i j = 1 / (1 + c)) ∧ (∃ g₁ g₂ : Fin n → Fin n → ℝ, g₁ ≠ g₂ ∧ spaceProj n k (le_of_lt hk) g₁ = spaceProj n k (le_of_lt hk) g₂)

## 结论 C

空间=默认耦合（耦合图→距离→投影）+ 时间=耦合频率（H 生成时间，频率=谱隙，同频⟺同谱隙）

## 边界

一般度规/曲率/GR 与耦合动力学待；RT/Jacobson 仅条件性提及

## 证伪条件

模型内频率与时间不能对应(量纲/守恒)；耦合图改变但空间读数不变

## 正例

n=2,k=1,c=1：couplingDist=1/(1+1)=1/2（均匀耦合→均匀距离）；g₁≡0 与 g₂(1,1)=1 的 spaceProj n 1 读数相同而 g₁≠g₂（投影非单射）；couplingFreq E₀=0,E₁=2,ħ=1 → 2（谱隙），timePhase t=1 → 2。

---

Lean 形式化参考：见上（P/H/R/C）。它是推导的一次形式化参考，不是门槛。
