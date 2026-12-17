# 推导记录 · HEB-struct-coupling

> 自动派生（来自 derivation_records.json / contracts.json；结构化记录，待人逐字复核）。

## 命题 P

启发=结构耦合：两结构共享子结构 S（部分原理相似），相似点=耦合点，耦合映射 f:A→S/g:B→S，重组=纤维积{(a,b):f(a)=g(b)}，重组保持共享结构

形式语句：纤维积 + 函子两律 + 相似点检测（similarCoupling 共享不变量→耦合非空→蕴含结构耦合，Z2 实例）

## 假设 H（模型 / 范围）

- 两结构 A,B
- 共享子结构 S
- 耦合映射 f,g
- 重组沿 S 约束

scope.regime: exact

domain: 任意类型 A,B,S 的集合层纤维积结构耦合 + 函子两律（保恒等/保合成/自然性）+ 相似点检测（Z2 实例）

## 规则 / 步骤（形式化参考：命题 ← 假设 ⇒ 规则 ⇒ 结论）

### coupling_functorial_verified（bridge_20261218/MetaModel.lean:808）
- P 命题：∃ ab2 : structCoupling A2 B2 S2 f2 g2, ab2.val.1 = hA ab.val.1 ∧ ab2.val.2 = hB ab.val.2
- H 假设：binders=(A B S A2 B2 S2 : Type) (f : A → S) (g : B → S) (f2 : A2 → S2) (g2 : B2 → S2) (hA : A → A2) (hB : B → B2) (hS : S → S2) (hf : ∀ a, f2 (hA a) = hS (f a)) (hg : ∀ b, g2 (hB b) = hS (g b)) (ab : structCoupling A B S f g)；hypotheses=[{'name': 'hA', 'type': 'A → A2'}, {'name': 'hB', 'type': 'B → B2'}, {'name': 'hS', 'type': 'S → S2'}, {'name': 'hf', 'type': '∀ a, f2 (hA a) = hS (f a)'}, {'name': 'hg', 'type': '∀ b, g2 (hB b) = hS (g b)'}]；typeclasses=[]；model_tags=[]
- R 规则：style=tactic；tactics=['exact', 'refine']；lemmas_used=['coupling_naturality']；mathlib_hits=[]
- C 结论：∃ ab2 : structCoupling A2 B2 S2 f2 g2, ab2.val.1 = hA ab.val.1 ∧ ab2.val.2 = hB ab.val.2

### struct_coupling_verified（bridge_20261218/MetaModel.lean:772）
- P 命题：(f ab.val.1 = g ab.val.2) ∧ (∃ ab2 : structCoupling ℝ (ℝ × ℝ) ℝ phaseToReading projToReading, ab2.val.1 = ω ∧ ab2.val.2 = x)
- H 假设：binders=(A B S : Type) (f : A → S) (g : B → S) (ab : structCoupling A B S f g) (ω : ℝ) (x : ℝ × ℝ) (h : phaseToReading ω = projToReading x)；hypotheses=[{'name': 'h', 'type': 'phaseToReading ω = projToReading x'}]；typeclasses=[]；model_tags=['real']
- R 规则：style=term；tactics=[]；lemmas_used=['coupling_preserves_shared', 'same_freq_is_struct_coupling']；mathlib_hits=[]
- C 结论：(f ab.val.1 = g ab.val.2) ∧ (∃ ab2 : structCoupling ℝ (ℝ × ℝ) ℝ phaseToReading projToReading, ab2.val.1 = ω ∧ ab2.val.2 = x)

## 结论 C

纤维积 + 函子两律 + 相似点检测（similarCoupling 共享不变量→耦合非空→蕴含结构耦合，Z2 实例）

## 边界

自动结构匹配算法/一般相似点检测待；非形式化的「启发」类比不作证明

## 证伪条件

找重组态耦合点不一致（f(a)≠g(b)）的反例（纤维积定义已排除）；或共享子结构不存在则耦合无定义

## 正例

Z2 共享 Bool：structCoupling Bool Bool Bool z2QM z2DEC 的见证 (true,true)。

---

Lean 形式化参考：见上（P/H/R/C）。它是推导的一次形式化参考，不是门槛。
