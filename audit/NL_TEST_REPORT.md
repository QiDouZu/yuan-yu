# 人读自然语言口径 · 数值测试与文献补全报告

> 方法：把《理论推导过程_人读版》《人读版 · 全逻辑推导链》《推导串讲》里的自然语言句子，逐句抽出其**量词、对象、边界与常数**，先用数值/穷举测试（`tools/nl_test_numerics.py`，结果 `audit/nl_test_numeric.json`），再对每条给出：成立的精确版本、需要补的桥、外部文献/Mathlib 锚点。
> 声明：数值测试只用于找反例与核对常数，**不是证明**；证明以 Lean 编译或文献定理为准。

## 一、总表（哪句话成立到什么程度）

| 编号 | 人读原话 | 判定 | 精确版本 / 需要补的桥 |
|---|---|---|---|
| NL-01 | 同频⟺锁相；把别人频率当自己的时间，相位差必漂到 π | **成立（确定性）** | 相位差=(ω1−ω2)t+(φ1−φ2)；ω1=ω2 恒为 φ1−φ2；ω1≠ω2 时 t=(π−(φ1−φ2))/(ω1−ω2) 时恰为 π。不是统计“错误”，是相位动力学的必然。Lean MR4/MR10 |
| NL-02 | 行波=两个同频驻波叠加 | **成立** | sin(kx−ωt)=sin(kx)cosωt−cos(kx)sinωt；Mathlib `Real.sin_sub` |
| NL-03 | n 根正交轴切 2^n 卦限，不重合、覆盖全空间 | **在一般位置成立，边界要写清** | 坐标全非零时，n 位符号向量给出 2^n 个开卦限，两两不交且恰覆盖；坐标超平面（x_i=0）上的点不属于任何开卦限（如 (1,0,−2)）。这是 a.e. 覆盖，不是全空间覆盖。Lean MR8 的 `orthant_covers` 明写 `hx : ∀ i, x i ≠ 0`，原人读句省略了这个前提。 |
| NL-04 | 弦<弧；误差每步“减半/÷4” | **成立但必须分清对象** | `sin x<x`（x>0）成立。以 π/2^n 为半圆心角：**单条弦差** 2x−2sin x ~ x³/3，n→n+1 的比值→**1/8**；**内接正 2^n 边形总周长亏** 2π−2^{n+1}sin(π/2^n) 与**面积亏** π−(2^{n−1})sin(2π/2^n) 的比值→**1/4**。没有一个是 E_n 的 1/2。`DimBias` 的 1/2 是另一个被定义的序列。 |
| NL-05 | Σ(1/2)^{n+1} 收敛到 1 | **成立** | Fraction 精确：Σ_{n<N}=1−2^{−N}；Lean MR11 `projection_loss_sum`（ℚ）。 |
| NL-06 | 投影损失=纠缠熵；丢一半=丢 ln2=1 bit | **两个标准事实分别成立；等式是待建模型，不是已证定理** | 二点均匀分布 Shannon/Bell 熵 H=ln2 nat=1 bit 成立；把误差减半 E_{n+1}=E_n/2，则 log(E_n/E_{n+1})=ln2，即信息量（以 2 为底）增加 1 bit 成立。**但**“几何级数的极限 1”与“量子纠缠熵”之间没有映射定理；正确说法：若把每一步二选一被丢弃建模为一次二元信息丢失（倍增映射 / Bernoulli(1/2)），则每步丢失 1 bit，KS 熵=ln2。这是**可补的模型**，不是已证的同一性。 |
| NL-07 | Lorentz 保 s²=t²−x² | **成立** | t'=cosh u·t−sinh u·x，x'=−sinh u·t+cosh u·x；t'²−x'²=(cosh²u−sinh²u)(t²−x²)。Lean MR7 |
| NL-08 | 速度合成=tanh 加法；Doppler=exp 同态 | **成立** | compose(tanh u, tanh v)=tanh(u+v)，k=exp∘artanh 为同态。Lean 基础 MR |
| NL-09 | 冰雹=数论耦合形式，偶数不存在 | **有限实验成立；通称结论不成立** | 1..10000 均在 ≤1000 步到 1（最大 6171 用 261 步）；这不能证明 Collatz。偶数显然存在；奇数核/收缩根只是命名。MR20–35 只证一步/奇偶/模 4/单射等初等引理。 |
| NL-10 | 五态 σ/R_s/A/θ/φ+K1 | **未证明为结构；是工程数据字段** | 铜级 FiveState 只有枚举与 rfl；若要保留，需给每个字段的标准类型与相互作用公理，否则只能当记录模式。 |
| NL-11 | 数论三个 1/2：临界线 σ=1/2、素数误差 O(√x)、θ 提升 m~√X | **开放/猜想，不是 Lean 结论** | 仓库只有 log√x=½log x 的标量恒等式（MR24）与 log2 对偶（MR19）；黎曼假设/素数误差/θ 提升没有形式化证明。方向可作类比，不能称“全等”。 |

## 二、关键测试的实测结果

- **NL-04 数值**（double，n=10..13）：单弦差 g_n 从 9.6256e−9 → 1.2032e−9 → 1.5040e−10 → 1.8800e−11，比值≈0.125；总周长亏 9.8566e−6 → 2.4642e−6 → 6.1604e−7 → 1.5401e−7，比值≈0.25；面积亏同样≈0.25。**结论**：`原文档把“弦弧差÷4”与“E_n=θ0/2^(n+1)”并置，会让人以为同一个误差；它们不是同一个量。**
- **NL-03 穷举**：n=2..6，符号向量 4/8/16/32/64 个，各 200 个随机非零点恰好落入一个卦限（True）；边界反例 (1,0,−2) 不属于任何开卦限。
- **NL-06 数值**：−½ln½−½ln½=ln2=0.693147…；log(E_n/E_{n+1})=log2。两者数值相同，但这是不同对象的同一常数。
- **NL-07/08**：各 1000 组随机实数，误差上界 <1e−13（double）。

## 三、外部文献与 Mathlib 锚点（给“补全”用）

### 3.1 外部文献

- **Bell/二比特熵=ln2**：M. A. Nielsen & I. L. Chuang, *Quantum Computation and Quantum Information*, 10th Anniversary Ed. (2010), §11.3 / Chapter 11；Bell 态 ρ_A=I/2 ⇒ S(ρ_A)=−Tr(½I log½I)=ln2=1 bit。
- **倍增映射 KS 熵=ln2**：A. Katok & B. Hasselblatt, *Introduction to the Modern Theory of Dynamical Systems* (1995), §20（Rokhlin 公式：KS 熵=对分割的熵 h=ln2 for x↦2x mod1）；或 Bruin, *Ergodic Theory I* 讲义（univie 2020, lecture 12）关于 entropy 的部分。
- **非厄米相似变换 / metric operator**：N. Hatano & D. R. Nelson, “Localization Transitions in Non-Hermitian Quantum Mechanics”, *Phys. Rev. Lett.* 77, 570 (1996), DOI:10.1103/PhysRevLett.77.570；作为“非正交/非厄米度量需要双正交或 metric operator 修正”的经典物理例子（不要把它直接等同于本文的投影损失）。
- **经典→量子：Hamilton–Jacobi + 量子势/随机动量涨落**：M. J. W. Hall & M. Reginatto, “Schrödinger equation from an exact uncertainty principle”, *J. Phys. A* 35, 3289 (2002), arXiv:quant-ph/0102069；以及 quant-ph/0201084。它们给出“在经典 H–J 方程上加一个由位置不确定度决定的动量涨落，得到 Schr 方程”的严格推导——这是与“投影/丢失”最可类比的合法外部框架。
- **相对论/双曲几何**：标准狭义相对论教材（Landau & Lifshitz *The Classical Theory of Fields* §7；或 MTW §2.4）——tanh 快度加法、Doppler 因子 k=√((1+β)/(1−β))=e^{rapidity}。

### 3.2 Mathlib 4.36.0 实际声明（本地源文件路径）

| 引理 | 位置 |
|---|---|
| `Real.sin_lt` | `Mathlib\Analysis\SpecialFunctions\Trigonometric\Bounds.lean:44` |
| `Real.sin_sub` | `Mathlib\Analysis\Complex\Trigonometric.lean:326`（Real 版在 :609） |
| `Real.cosh_sq_sub_sinh_sq` | `Mathlib\Analysis\Complex\Trigonometric.lean:241`（Real 版 :823） |
| `Real.tanh_artanh` / `Real.artanh_tanh` | `Mathlib\Analysis\SpecialFunctions\Artanh.lean:76` / `:81` |
| `Real.log_sqrt` | `Mathlib\Analysis\SpecialFunctions\Log\Basic.lean:302` |
| `Real.log_le_sub_one_of_pos` | `Mathlib\Analysis\SpecialFunctions\Log\Basic.lean:306` |
| `geom_sum_eq` | `Mathlib\Algebra\Field\GeomSum.lean:43` |
| `norm_add_sq` | `Mathlib\Analysis\InnerProductSpace\Basic.lean:401` |
| `Submodule.starProjection_minimal` | `Mathlib\Analysis\InnerProductSpace\Projection\Basic.lean:227` |
| `Submodule.starProjection_inner_eq_zero` | `Mathlib\Analysis\InnerProductSpace\Projection\Basic.lean:164` |
| `ContinuousLinearMap.adjoint_inner_left` | `Mathlib\Analysis\InnerProductSpace\Adjoint.lean:120` |
| `AlternatingFaceMapComplex.d_squared` | `Mathlib\AlgebraicTopology\AlternatingFaceMapComplex.lean:73` |
| `Quaternion.normSq` 乘法同态 | `Mathlib\Algebra\Quaternion.lean` 的 `normSq` 映射（`map_mul'` 实例，约 :1012） |
| `Finset.sum_range_sub`（望远镜） | 由 `LandGauss.lean` 直接 `rw [Finset.sum_range_sub ...]` 使用；本报告不伪造其行号 |

## 四、修补后的口径（可直接写进论文）

1. **同频/锁相**：两个频率为 ω1,ω2 的振子，相位差恒为常数 ⇔ ω1=ω2；若 ω1≠ω2，相位差线性漂移，并必在唯一时刻达到 π。此结论不依赖概率。
2. **正交切分**：n 根坐标轴把 {x:∀i,x_i≠0} 分成 2^n 个互不相交的开卦限；每个非零点恰属其一。边界超平面需单独处理。
3. **弦弧差**：0<x≤π/2 时 sin x<x；以 x=π/2^n，单弦差为 2(x−sin x)（每步约 ÷8），内接正 2^n 边形总周长亏/面积亏每步约 ÷4。它们都趋于 0，但**不等于**被定义的 E_n（每步 ÷2）。
4. **误差减半→1 bit**：定义 E_n=θ0/2^{n+1}，则 E_{n+1}=E_n/2，且 log₂(E_n/E_{n+1})=1。若把“每步保留/丢弃一个二元选择”作为模型，则每步信息丢失 1 bit、熵率 ln2；与 Bell 二点均匀熵 ln2 nat 的数值一致。**从误差序列到具体物理系统仍须给出映射**；目前这是一个可检验的建模假设，不是定理。
5. **Collatz/黎曼/数论 1/2**：全部标为“有限实验/猜想/待定义”，不得写成已证。

## 五、还缺什么（下一轮补全的明确工单）

- **B1（可做，Lean）**：把“每步减半⇔1 bit”形式化：定义 `H2(p)= - (p log2 p + (1-p) log2(1-p))` 或 `log₂(E_n/E_{n+1})=1`；把 `half_is_one_bit` 补进 Lean，避免把数值巧合写成等式。
- **B2（可做，Lean）**：`orthant_covers` 目前只覆盖非零点；可补上坐标超平面的归属约定（按 ≤ 或 =0 的符号约定），把“覆盖全空间”改成真正全空间（此时不同卦限在边界相交，不再两两不交；需要二者取一的精确陈述）。
- **B3（可做，Lean）**：`RelativityTopology.lightcone_lorentz_invariant` 改为真正的 boost；直接复用 MR7 的证明或删除该重言式。
- **B4（可做，Lean）**：增加 `CFC`/`D2_Stokes` 的 `Finset.sum_range_sub` 版本，把 G5 从“部分对齐”升为“已对齐”。
- **B5（难，未做）**：G1（精度递推=拓扑切分的共同结构）、G3（纠缠=同频）、G7（三侧面完全同构）、G8（连续=离散涌现）——需要新定义与定理，不是文案能补。
