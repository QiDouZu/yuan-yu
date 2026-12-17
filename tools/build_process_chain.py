# -*- coding: utf-8 -*-
"""过程证据链生成器：theorem -> 人读推导 -> Lean 形态 -> Mathlib/标准锚点。"""
import json, os, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "audit")
ledger = json.load(open(os.path.join(A, "theorem_ledger.json"), encoding="utf-8"))
H = {}
H["V2_ReDerivation"] = ("已对齐（v2 重推·定义展开）", "设读数 P(p)=(p1+p2)/2、相对差 D(p)=p2−p1。完全分解：把 P、D 代入 L(a,d)=(a−d/2,a+d/2)，逐分量求平均/求差即回原值；反方向同理。只取读数不可逆：P(1,3)=P(2,2)=2 而两点不同；若存在 f 由读数恢复原点，则 f(2) 同时等于 (1,3) 与 (2,2)，矛盾。等分求和：m 个 x/m 相加得 x（m≠0）。E_n=θ0/2^(n+1)：E_{n+1}=E_n/2，且 E_n−E_{n+1}=E_{n+1}。", "定义展开 + ring / field_simp / norm_num；标准对象为 ℚ² 线性分解与列表求和。")
H["LandGauss"] = ("已对齐（人读推导→Lean→Mathlib）", "d 维长方体格点，divg F(x)=Σ_i(F(x+e_i)−F(x))。坐标按第 i 轴拆成 (k,y)（Equiv.piSplitAt）。固定 y：Σ_{k<N_i}[F(y,k+1)−F(y,k)]=F(y,N_i)−F(y,0)。再对 y 求和、对 i 求和，得 Σ_cells divg = Σ_i(Σ_{x_i=N_i}F−Σ_{x_i=0}F)=boundary F。", "Equiv.piSplitAt；Fintype.sum_prod_type；Finset.sum_comm；Fin.sum_univ_eq_sum_range；Finset.sum_range_sub；Finset.sum_sub_distrib；ring。")
H["LandHeisenberg"] = ("已对齐（人读推导→Lean→Mathlib）", "Lagrange 恒等式：(Σa_i²)(Σb_i²)−(Σa_i b_i)²=½Σ_{i,j}(a_i b_j−a_j b_i)²。展开右边：½(2(Σa²)(Σb²)−2(Σab)²)=左边；右边每项平方≥0 ⇒ 左边≥0 ⇒ Cauchy–Schwarz。二维情形即 (a1b2−a2b1)²。", "Finset.sum 的分配/交换；平方非负；nlinarith/ring。标准 Lagrange 恒等式与 Cauchy–Schwarz。")
H["LandNoether"] = ("已对齐（人读推导→Lean→Mathlib）", "变量 x,y,p_x,p_y ∈ ℚ。Q=x p_y−y p_x，H=½(p_x²+p_y²)+½ω²(x²+y²)，{f,g}=∂_x f∂_{p_x}g−∂_{p_x}f∂_x g+∂_y f∂_{p_y}g−∂_{p_y}f∂_y g。代入：∂_x Q=p_y，∂_{p_x}H=p_x，∂_{p_y}Q=x，∂_y H=ω²y，∂_{p_x}Q=−y，∂_x H=ω²x，∂_{p_y}H=p_y，∂_y Q=−p_x；{Q,H}=p_y p_x−(−y)ω²x+(−p_x)p_y−xω²y=0。", "MvPolynomial.pderiv（形式偏导）；simp 展开；ring 化简。标准角动量守恒的代数核验。")
H["MutualReference"] = ("已对齐（人读推导→Lean→Mathlib）", "① tanh 加法：tanh(u+v)=(sinh u cosh v+cosh u sinh v)/(cosh u cosh v+sinh u sinh v)=(tanh u+tanh v)/(1+tanh u tanh v)。令 t=tanh u、s=tanh v，即速度合成 compose(t,s)=tanh(u+v)；artanh∘tanh 还原 u+v。② k(t)=exp(artanh t)：k(compose t s)=exp(artanh tanh(artanh t+artanh s))=exp(artanh t+artanh s)=k(t)k(s)（|t|,|s|<1）。③ 四元数 normSq 是乘法同态：normSq(ab)=normSq(a)normSq(b)（Euler 四平方恒等式）。", "Real.tanh_eq_sinh_div_cosh；Real.sinh_add；Real.cosh_add；Real.cosh_pos；field_simp；Real.artanh_tanh；Real.tanh_artanh；Real.exp_add；Quaternion.normSq 的 map_mul。")
H["MutualReference2"] = ("已对齐（人读推导→Lean→Mathlib）", "① 勾股：<u,v>=0 ⇒ ‖u+v‖²=‖u‖²+2<u,v>+‖v‖²=‖u‖²+‖v‖²。② 正交投影：y=Py+(y−Py)，Py∈K、y−Py⊥K ⇒ <Py,y−Py>=0，用①得 ‖y‖²=‖Py‖²+‖y−Py‖²。③ 伴随：连续线性 d 的 adjoint 按定义 <d†y,x>=<y,dx>，直接引用 Mathlib。", "norm_add_sq；Submodule.starProjection_inner_eq_zero；ContinuousLinearMap.adjoint_inner_left；inner。")
H["MutualReference3"] = ("已对齐（人读推导→Lean→Mathlib）", "sigmoid x=1/(1+e^{−x})。2σ(x)−1=(1−e^{−x})/(1+e^{−x})=(e^{x/2}−e^{−x/2})/(e^{x/2}+e^{−x/2})=tanh(x/2)。", "Real.tanh_eq_sinh_div_cosh；sigmoid 展开；field_simp；ring。")
H["MutualReference4"] = ("已对齐（人读推导→Lean→Mathlib）", "① sin(kx−ωt)=sin(kx)cos(ωt)−cos(kx)sin(ωt)（差角公式），右边是两项同频 ω 的驻波组合。② 相位差 (ω1t+φ1)−(ω2t+φ2)=(ω1−ω2)t+(φ1−φ2)，对所有 t 等于 φ1−φ2 ⇔ ω1=ω2：取 t=1 得 ω1−ω2=0；反向代入。", "Real.sin_sub；ring；linarith；实数运算。")
H["MutualReference5"] = ("已对齐（人读推导→Lean→Mathlib）", "二点均匀分布熵 H=−½ln½−½ln½=−ln½=ln2。", "Real.log_div；Real.log_one；ring；field_simp。")
H["MutualReference6"] = ("已对齐（人读推导→Lean→Mathlib）", "正交投影 Py 是到子空间 U 的最近点：对任意 x∈U，y−Py⊥U，故 ‖y−x‖²=‖y−Py‖²+‖Py−x‖²≥‖y−Py‖²。", "Submodule.starProjection_minimal；ciInf_le；norm_nonneg；Hilbert 空间投影。")
H["MutualReference7"] = ("已对齐（人读推导→Lean→Mathlib）", "boost：t'=cosh u·t−sinh u·x，x'=−sinh u·t+cosh u·x。则 t'²−x'²=(cosh²u−sinh²u)(t²−x²)=t²−x²。快度：tanh²u+(1/cosh u)²=(sinh²u+1)/cosh²u=1。", "ring；Real.cosh_sq_sub_sinh_sq；Real.tanh_eq_sinh_div_cosh；Real.cosh_pos；field_simp；Real.sinh_sq。")
H["MutualReference8"] = ("已对齐（人读推导→Lean→Mathlib）", "每根轴取正/负两个符号，共 2^n 个符号向量对应 2^n 个卦限。若 s≠t，存在 i 使 s_i≠t_i：一个要求第 i 坐标同号于 s_i，另一个要求反号，不能同时满足，故不相交。x 各坐标非零时令 s_i=decide(0<x_i)，则同号，故覆盖除坐标超平面外的全空间。", "Fintype.card_fun/card_fin/card_bool；Set.disjoint_left；by_contra；cases；linarith。")
H["MutualReference9"] = ("已对齐（人读推导→Lean→Mathlib）", "sin x < x 对 x>0（Real.sin_lt）；取 x=π/2^n>0，乘 2：弦长 2sin(π/2^n) < 弧长 2π/2^n；差恒正。2^n 为 n 位符号数计数。", "Real.sin_lt；mul_lt_mul_of_pos_left；div_pos；linarith；Fintype.card_fun。")
H["MutualReference10"] = ("已对齐（人读推导→Lean→Mathlib）", "同频：ω1=ω2 ⇒ 相位差恒等于 φ1−φ2（无损）。若 ω1≠ω2，解 (ω1−ω2)t+(φ1−φ2)=π 得 t=(π−(φ1−φ2))/(ω1−ω2)，故必在某一时刻漂到 π（反相）；cos(t+π)=−cos t。这是确定性结论，不是随机统计错误。", "ring；field_simp；Real.cos_add_pi；exists 构造。")
H["MutualReference11"] = ("已对齐（人读推导→Lean→Mathlib）", "① Σ_{n<N}(1/2)^{n+1}=1−(1/2)^N：几何级数。② E_{n+1}=E_n/2：指数加一。③ 二点均匀分布熵=ln2。④ −ln(1/2)=ln2 只是对数化简；它不把几何级数与纠缠熵等同。", "Finset.mul_sum；geom_sum_eq；field_simp；ring；Real.log_div；Real.log_one。")
H["MutualReference12"] = ("已对齐（标准代数）", "normSq(ab)=normSq(a)normSq(b) ⇒ 范数为 1 的元乘法封闭；共轭 star 也保范；对幂归纳得 normSq(a^n)=1。", "Quaternion.normSq、map_mul、star、pow（Mathlib）。")
H["MutualReference13"] = ("已对齐（人读推导→Lean→Mathlib）", "由 ln x≤x−1（x=q/p）乘 p 得 p ln(q/p)≤q−p；取负得 p ln(p/q)≥p−q。二分量相加并用 p1+p2=q1+q2=1 得 D(p‖q)≥0。", "Real.log_le_sub_one_of_pos；Real.log_div；mul_le_mul_of_nonneg_left；linarith；field_simp。")
H["MutualReference14"] = ("已对齐（人读推导→Lean→Mathlib）", "p ln(p/(ab))≥p−ab；联合分布四项相加并边际化即得互信息 I(X;Y)=D(p_XY‖p_X p_Y)≥0。", "Real.log_le_sub_one_of_pos；Real.log_div；Finset.sum；linarith。")
H["MutualReference15"] = ("已对齐（标准代数）", "q 为单位四元数：normSq(q v q*)=normSq(q)normSq(v)normSq(q*)=1·normSq(v)·1=normSq(v)；球面范数 1 在共轭作用下保持；q=1 时不变式显然。", "Quaternion.normSq 乘法同态、star、normSq(1)；simp/ring。")
H["MutualReference16"] = ("已对齐（人读推导→Lean→Mathlib）", "ζ 为本原 N 次单位根、N∤m，则 ζ^m≠1 且 (ζ^m)^N=1；由几何级数 Σ_{k<N}(ζ^m)^k=(1−(ζ^m)^N)/(1−ζ^m)=0。m=N 时每项为 1，和为 N。", "IsPrimitiveRoot；geom_sum_eq；pow_mul；field_simp。")
H["MutualReference17"] = ("已对齐（标准代数）", "本原 N 次单位根（N≠0）的 N 次幂为 1 ⇒ ‖ζ‖^N=1，范数非负 ⇒ ‖ζ‖=1，normSq=1；乘单位复数保范。", "IsPrimitiveRoot；Complex.normSq；norm_pow；norm_mul。")
H["MutualReference18"] = ("已对齐（标准代数）", "ζ^{nk}=ζ^{mk}ζ^{(n−m)k}（指数相加，n≥m）；ζ^{mk}ζ^{lk}=ζ^{(m+l)k}，指数乘法。", "pow_add；pow_mul；ring_nf。")
H["MutualReference19"] = ("已对齐（标准分析）", "log(θ0/(θ0/2^n))=log(2^n)=n log2（θ0≠0）；n+1 时多一个 log2。", "Real.log_div；Real.log_pow；ring。")
H["MutualReference24"] = ("已对齐（标准分析）", "√x=x^{1/2}，log√x=½log x（x>0）；log(√x/x)=log√x−log x=−½log x。", "Real.log_sqrt；Real.log_div；ring。")
H["MutualReference20"] = ("已对齐（初等数论）", "n 奇 ⇒ 3n+1 偶；n 偶 ⇒ collatz(n)=n/2，按定义计算。", "Nat 奇偶定义、omega、unfold collatz。")
H["MutualReference21"] = ("已对齐（初等数论）", "3n+1 严格单调 ⇒ 单射；偶 n 上 n/2 严格单调 ⇒ 单射；n mod 2 把 2 与 4 映到同值 ⇒ 非单射。", "Nat 乘法消去/omega；Function.Injective；反例。")
H["MutualReference22"] = ("已对齐（初等数论）", "3≡1 mod2 ⇒ 3n≡n；奇 n 有 n≡1，3n+1≡0；n 奇 ⇒ n+1 偶。", "omega / Nat parity lemmas。")
H["MutualReference23"] = ("已对齐（初等数论）", "n 奇 ⇒ collatz n=3n+1 偶，再一步除以 2，得 collatz(collatz n)=(3n+1)/2；n 偶时 collatz n=n/2。", "unfold collatz；omega。")
H["MutualReference25"] = ("已对齐（初等数论）", "n/2≤n；3n+1 单射；n/2 非单射（2/2=3/2=1）。", "omega；Function.Injective 反例。")
H["MutualReference26"] = ("已对齐（初等数论）", "n>1 奇且 4|3n+1 ⇒ (3n+1)/4<n ⇔ n>1；4 整除保证一半仍偶，故两次减半。", "omega；整除定义。")
H["MutualReference27"] = ("已对齐（初等数论）", "3≡1 mod2 ⇒ 3n≡n；n+1 的奇偶性与 n 相反；和的模由各自模相加再取模。", "omega；Nat parity。")
H["MutualReference28"] = ("已对齐（初等数论）", "若 n 奇且 3n+1=2^k，则 collatz n=3n+1=2^k（一步到达 2 的幂），不声称等于 1。", "unfold collatz；omega。")
H["MutualReference29"] = ("已对齐（初等数论）", "n 奇：若 4|3n+1 则 (3n+1)/4<n（n>1）；若 3n+1 恰含一个因子 2 则 (3n+1)/2>n ⇔ n+1>0 恒真。", "omega；整除分解。")
H["MutualReference30"] = ("已对齐（初等数论）", "若 3n+1=2^k，则 3(4n+1)+1=12n+4=4(3n+1)=2^{k+2}；n=1 给 4=2²。", "ring；pow_succ。")
H["MutualReference31"] = ("已对齐（初等数论）", "n≡1 mod4 ⇒ 3n+1≡4≡0 mod4；n≡3 mod4 ⇒ 3n+1≡10≡2 mod4。", "omega；mod。")
H["MutualReference32"] = ("已对齐（初等数论）", "对 k 归纳：collatz(2^{k+1})=2^k，连做 k+1 次到 1。", "Function.iterate_succ_apply；collatz 定义；simp。")
H["MutualReference33"] = ("已对齐（初等数论）", "n≡1 mod4 ⇒ 3n+1≡0 mod4，故 (3n+1)/2 偶；n≡3 mod4 ⇒ (3n+1)/2≡1 mod2，奇。", "omega；mod。")
H["MutualReference34"] = ("已对齐（初等数论）", "n 奇 ⇒ 2∤n；3、n 奇 ⇒ 3n 奇 ⇒ 3n+1 偶，故 2|3n+1。", "omega；odd/even 定义。")
H["MutualReference35"] = ("已对齐（初等数论）", "collatz 1=4，collatz 4=2，collatz 2=1；迭代三次回 1。只是验证 1-4-2 循环。", "unfold collatz；Nat.iterate；decide/omega。")
H["NcellHomology"] = ("已对齐（引用 Mathlib）", "对单纯对象 X，交替面映射的复合 ∂_n∘∂_{n+1}=0；Mathlib 的 d_squared 已证。低维核对 (1−0)+(2−1)+(0−2)=0 是数值算例。", "AlternatingFaceMapComplex.d_squared；ModuleCat；SimplicialObject。")
H["Projection"] = ("已对齐（自包含）", "lift x m=m 份 x/m，collapse=列表和。π∘L(x)=m·(x/m)=x（m≠0）；幂等同式。反例：L(π([1/2,1/4]))=L(3/8)=[3/8,3/8]≠[1/2,1/4]。", "List.sum_replicate；field_simp；norm_num。")
H["CouplingLift"] = ("已对齐（自包含）", "P(p)=(p1+p2)/2、D(p)=p2−p1、L(a,d)=(a−d/2,a+d/2)。P(L(a,d))=a、D(L(a,d))=d；L(P(p),D(p))=p。P(1,3)=P(2,2)=2 非单射。", "ring；norm_num；ext。")
H["CouplingLiftN"] = ("已对齐（自包含）", "三维均值 P3(a,b,c)=(a+b+c)/3，相对差取两个差；由均值+两个差解出三坐标。反例 (1,3,5) 与 (3,3,3) 同均值 3。", "ring；norm_num；有序三元组展开。")
H["D2_Stokes"] = ("已对齐（自包含）", "沿路径 v0,…,vm 的和 Σ_i(f(v_{i+1})−f(v_i)) 望远镜消去中间项，只剩 f(vm)−f(v0)；闭链首尾同点 ⇒ 和 0。", "对 m 归纳：rw walkSum_eq；omega；List.Perm 保和。")
H["D9_TreeCohomology"] = ("已对齐（自包含）", "良基森林（非根点 rank(parent v)<rank v）：对 rank 归纳定义 pot(v)=pot(parent v)+w(v)，根为 0；则 pot(v)−pot(parent v)=w(v)，即 w=δpot。", "良基递归 pot；rw pot_step；omega/linarith。")
H["IntervalArith"] = ("已对齐（自包含）", "区间宽度 width a b=b−a；同时除以 2 宽度减半；加区间宽度相加；lo≤x≤hi 的包含性是假设重述；损失和零为具体值。", "ring；field_simp；linarith。")
H["DimBias"] = ("已对齐（自包含）", "E_n=θ0/2^{n+1}。θ0>0 ⇒ E_n>E_{n+1}（分母翻倍）；E_n−E_{n+1}=E_{n+1}；闭式差=θ0/2^{n+2}。纯算术，不涉及统计假设检验。", "unfold E；field_simp；nlinarith；ring_nf。")
H["LandHJ"] = ("已对齐（自包含）", "一维自由粒子：S=m(q−q0)²/(2t)，p=m(q−q0)/t，H=p²/(2m)。∂S/∂t=−m(q−q0)²/(2t²)=−p²/(2m)，故 ∂S/∂t+H=0。", "商法则（按定义）；field_simp；ring。")
H["SRDoppler"] = ("已对齐（自包含）", "k(t)=√((1+t)/(1−t))。k(t)k(−t)=√((1+t)/(1−t)·(1−t)/(1+t))=1；同态交叉相乘恒等式由代数展开。", "field_simp；ring；有理形式。")
H["RelativityGeneral"] = ("已对齐（自包含）", "速度合成相关代数：(1+t²)²−4t²=(1−t²)²；两倍分子/分母恒等式。", "ring / nlinarith。")
H["FrameLink"] = ("已对齐（自包含）", "二维旋转 (ca−sb,sa+cb) 保范：平方和=c²(a²+b²)+s²(a²+b²)=a²+b²（c²+s²=1）；平移差 (b+c)−(a+c)=b−a；boost 保 s² 的代数展开。", "nlinarith；ring；hyp h。")
H["AnchorFixed"] = ("已对齐（自包含）", "旋转保范特例；平移差 (a+c)−(a+c)=0。", "nlinarith；ring。")
H["AxesReference"] = ("已对齐（自包含）", "等分 lift 后求和=x；π∘L=id；π∘L∘π=π；损失和 1/8+(−1/8)=0；具体 2 样本勾股数例。", "List.sum_replicate；field_simp；norm_num。")
H["Coupling"] = ("已对齐（自包含）", "同 Projection；具体列表 [1/2,1/4] 均值=3/8，lift 后 [3/8,3/8]≠原；损失 [1/8,−1/8]，和零；相位差平移不变；锁相相位差恒定；差零⇔相等。", "List.sum_replicate；field_simp；norm_num；ring。")
H["CellRecursion"] = ("已对齐（自包含）", "ℚ² 上 wedge(u,v)=u1v2−u2v1：反称、自楔 0；非平行 (1,0),(0,1) wedge=1；平行 (1,0),(2,0) wedge=0；三角形边界和 (1−0)+(2−1)+(0−2)=0。", "norm_num；ring；unfold wedge。")
H["CouplingThermo"] = ("已对齐（自包含）", "两态 toy：p0=1/(1+x)、p1=x/(1+x)。和为 1；p1/p0=x；m=p0−p1=(1−x)/(1+x)；方差 C 的代数式。", "field_simp；ring。")
H["D7_CurlFree"] = ("已对齐（自包含）", "δf(a,b)=f(b)−f(a)。curl w(a,b,c)=w(a,b)+w(b,c)+w(c,a)。代入得 f(b)−f(a)+f(c)−f(b)+f(a)−f(c)=0；线性来自加法。", "unfold；ring；omega。")
H["D10_StokesAdditivity"] = ("已对齐（自包含）", "反称权重 w(b,a)=−w(a,b)。四边形环流 circ[a,b,c,d] 拆成两三角形 [a,b,d]+[b,c,d] 时公共边反向抵消；扇形归纳对任意列表同理；闭路 delta 和为零（望远镜）。", "List 递归 simp；omega；反称 hanti。")
H["EigenRegen"] = ("已对齐（自包含）", "两点 a,b：均值 m=(a+b)/2，方差 ((a−m)²+(b−m)²)/2=(a²+b²)/2−m²；具体谱 0,1,1,3,3,4 的和/平方和=6/36。", "ring；norm_num。")
H["FrameProjection"] = ("已对齐（自包含）", "均值投影 P(y)=(s/m,…)：每项 s/m，m 项和为 s；P(P(y)) 的均值=(m·(s/m))/m=s/m，再复制相同。", "List 求和；field_simp。")
H["Gate"] = ("已对齐（自包含）", "Certified p 携带证明 p；Verdict pass/fail；门控只接受 pass 且有证明。pass_admits/fail_not_admitted 由模式匹配直接成立；Certified 的证明可投影出 p。", "inductive/def 模式匹配；rfl；cases。")
H["MountInvariant"] = ("已对齐（自包含）", "boost 参数 g,v 满足 g²(1−v²)=1：t'=g(t−vx)，x'=g(x−vt)；平方差 g²[(t−vx)²−(x−vt)²]=g²(1−v²)(t²−x²)=t²−x²。光锥 s²=0 仍 0；proj2 幂等为特例。", "ring；nlinarith；field_simp。")
H["Potential"] = ("已对齐（自包含）", "按势定义直接展开：w=δpot；pot 定义使相邻差为 w。", "unfold；ring/omega。")
H["ProjectionLoss"] = ("已对齐（自包含）", "对 [1/2,1/4]：均值 3/8，损失 [1/8,−1/8]；‖y‖²=1/4+1/16=5/16；‖Lπy‖²=2·(3/8)²=9/32；‖loss‖²=2·(1/8)²=1/32；9/32+1/32=5/16。", "norm_num。")
H["RecursionCut"] = ("已对齐（自包含）", "θ/2=θ−θ/2；360 连除 5 次=360/32；compose(t,t)=2t/(1+t²)；compose(1/2,1/2)=4/5；proj2 幂等。", "unfold；ring；norm_num。")
H["RelativeRelation"] = ("已对齐（自包含）", "相位差 (b+g)−(a+g)=b−a；频率差定义即φ2−φ1；锁相时同加 δ 差不变；compose(1/2,1/2)=4/5；路径边界差相加的望远镜例。", "ring；norm_num；field_simp。")
H["RelativityTopology"] = ("部分对齐（rfl 重言式需修）", "光锥零点：t²−x²=0 ⇔ (t−x)(t+x)=0 ⇔ t=±x（真推导）。但名为 lightcone_lorentz_invariant 的定理只是 s2 t x = s2 t x（rfl），没做 boost；真正的 boost 证明在 MutualReference7/MountInvariant。", "nlinarith；mul_eq_zero；ring；真实 boost 锚点见 MutualReference7。")
H["Telescope"] = ("已对齐（自包含）", "对 n 归纳：Σ_{i<n+1}(f(i+1)−f(i))=[Σ_{i<n}…]+(f(n+1)−f(n))=(f(n)−f(0))+(f(n+1)−f(n))=f(n+1)−f(0)；闭链 f(n)=f(0) 时和 0。", "List.range_succ；List.foldl_append；rw 归纳假设；simp。")
H["Bottom"] = ("已对齐（自包含·初等）", "δf(u,v)=f(v)−f(u)。线性/反称/自零/乘积法则由展开和 ring/omega；望远镜是中间项相消；平方非负与 Dirichlet 是 x²≥0 的相加。", "unfold delta；ring；omega；Int.mul_nonneg。")
H["V3_IntermediateLinks"] = ("已对齐（v3 中间环节·Lean 已证）", "① P(x,y)=((x+y)/2,(x+y)/2)：P∘P=P；r=x−Px 与 Px 的内积=(x−y)(x+y)/4+(y−x)(x+y)/4=0；故 ‖x‖²=‖Px‖²+‖r‖²。② Q(x,y)=(x+2y,0)：Q²=Q；取 x=(0,1)，Qx=(2,0)，‖Qx‖²=4>1=‖x‖²，且 <x−Qx,Qx>=<(−2,1),(2,0)>=−4≠0，所以 Q 非正交。③ 对任意加群上 P，P x+(x−P x)=x（阿贝尔群恒等）。这就是正交切无损/斜切有损的 Lean 内核；它不声称任意投影都无损。", "V3_IntermediateLinks.lean：diagProj_idem / diagProj_orthogonal / pythagoras_diag / skewProj_idem / skewProj_not_orthogonal / skewProj_expands_norm2 / idem_add_decomp；Lean 4.36.0 exit 0。外部锚点：Hilbert 空间投影定理（Rudin Ch.12；Halmos）；斜幂等投影范数>1 的标准结论。")
H["V4_RelativeFrequency"] = ("已对齐（v4 相对频率·Lean 已证）", "相对频率差 relDiff w1 w2=w1−w2 在整体平移 (g,g) 下不变；relDiff=0⇔w1=w2；相位差 (w1t+p1)−(w2t+p2)=relDiff·t+(p1−p2)，同频时恒为 p1−p2（无漂移）。1+1 维 boost：ω'=cosh u·ω−sinh u·k，k'=−sinh u·ω+cosh u·k；平方差 =(cosh²u−sinh²u)(ω²−k²)=ω²−k²。光速 k=ω 时 ω'=ω(cosh u−sinh u)=ω·e^{−u}；这就是 Doppler 因子。整体频率平移是规范，相对差是唯一可读量。", "V4_RelativeFrequency.lean：relDiff_shift_invariant / relDiff_zero_iff / phase_diff_drift / same_freq_no_drift / wave_boost_preserves_dispersion / lightlike_doppler / lightlike_doppler_exp / gauge_invariant_is_relDiff；Lean 4.36.0 exit 0。外部锚点：Einstein 1905 §7 Doppler；Landau–Lifshitz《The Classical Theory of Fields》§7；四维波矢 k=(ω/c,k) 的 Lorentz 变换。")
H["Adjoint"] = ("已对齐（自包含·初等）", "边界 ∂ 与余边界 δ 的 0/1 维特例：C0 链（0-链）的边界是系数求和；δf 在边 [u,v] 上的值=f(v)−f(u)。由定义展开，配对 ⟨∂e,f⟩ 与 ⟨e,δf⟩ 同式；加法/数乘来自求和的线性。", "自造 Int 定义；ring/omega；Mathlib 的连续线性伴随版本见 MutualReference2。")
H["SBPart"] = ("已对齐（自包含）", "分部求和：对 n 归纳。sb f g 0=0，sb2 f g 0=0，右边 f0 g0−f0 g0−0=0。n+1 时 sb=sb(n)+f n(g(n+1)−g n)；用归纳假设替换 sb(n)，展开 sb2(n+1)=sb2(n)+g(n+1)(f(n+1)−f n)，整理各项得 f(n+1)g(n+1)−f0g0−sb2(n+1)。", "Nat 归纳（模式匹配 | 0 => / | n+1 =>）；simp only；rw 归纳假设；grind。")
COPPER_NOTE = {
 "FiveState": "作废记录：只有三值枚举与 rfl；按人读推导看，「五态」从未被定义为数学结构，不存在可核对的过程链；保留为数据结构/命名遗迹。",
 "GapProof": "作废记录：E_n 的算术递推是真的，但「一类错误=区间」「相位=频率」只是命名后的同式重述；保留算术核，撤回对应。",
 "QMTopology": "作废记录：born_unit_sphere/osc_unit_circle 是 h→h 前提重述；缺「四元数范数同态→Born 规则」这步；算术核由 MutualReference 的 normSq 证明替代。",
 "LeJEPA": "作废记录：meanProj 幂等是定义重言；「可识别性」未给出推导，是命名冒充。",
 "Relativity": "作废记录：只有 7 个整数勾股 example，无 theorem；人读意图（boost 保 s²）已在 MutualReference7/MountInvariant 完成。",
 "Scratch": "作废记录：草稿（整数平方非负）。",
}
rows=[]
for r in ledger["theorems"]:
    stem=r["file"].split("/")[-1][:-5]; tier=r["tier"]; status=r["status"]
    if status=="deprecated" or stem in COPPER_NOTE:
        chain_status="作废（不计入 active 证据）"; human=COPPER_NOTE.get(stem,"作废文件；不作过程证据。"); anchor="无有效锚点（作废）"
    elif stem in H:
        chain_status,human,anchor=H[stem]
    else:
        chain_status="已证（需补人读细化）"; tactics="、".join(r["tactics"]) or "rfl/term"
        human="结论见陈述；同文件人读推导：%s。证明由 Lean 策略 %s 检查。" % (r["note"],tactics)
        anchor="；".join(r["mathlib_refs"][:8]) if r["mathlib_refs"] else "自包含初等算术/定义展开（见 Lean proof）"
    rows.append({"id":r["id"],"file":r["file"],"line":r["line"],"tier":tier,"status":status,"statement":r["statement"],"proof_form":r["proof_form"],"tactics":r["tactics"],"lean_proof":r["proof"],"human_derivation":human,"anchor":anchor,"chain_status":chain_status})
out={"schema":"YUANYU-PROCESS-CHAIN/1","generated_from":"audit/theorem_ledger.json","counts":dict(collections.Counter(r["chain_status"] for r in rows)),"chains":rows}
json.dump(out,open(os.path.join(A,"process_chain.json"),"w",encoding="utf-8",newline="\n"),ensure_ascii=False,indent=1)
byfile=collections.OrderedDict()
for r in rows: byfile.setdefault(r["file"],[]).append(r)
L=[]
L.append("# 过程证据链（Process Evidence Chain · v2）\n")
L.append("> 每条 theorem：结论（Lean 陈述）→ 人读推导 → Lean 用了什么 → Mathlib/标准锚点。证据等级：人读段由审计者按原推导文档与 Lean 源码整理；Lean 形态为静态解析；编译为实测（见 COMPILE.md）。")
L.append("> 重要纠偏：多数人读推导本身是标准数学/物理的有效推导；问题是 AI 复述把它升格成「新定理/统一理论」、把未接的桥（G1/G3/G7/G8）说成已证、部分 Lean 只写了弱化重述。v2 把推导嵌到正确锚点，撤回错误标签与未证胶水。\n")
L.append("## 汇总（自动计数）\n")
for k,v in out["counts"].items(): L.append("- %s：%d 条" % (k,v))
L.append("\n## 逐文件过程链\n")
for fn,rs in byfile.items():
    first=rs[0]
    L.append("### %s（%s，%s，%d 条 theorem）" % (fn,first["tier"],first["chain_status"],len(rs)))
    L.append("")
    L.append("**人读推导（本文件）：** "+first["human_derivation"])
    L.append("")
    L.append("**Mathlib/标准锚点：** "+first["anchor"])
    L.append("")
    L.append("| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |")
    L.append("|---|---:|---|---|---|")
    for r in rs:
        st=r["statement"].replace("|","\\|")
        if len(st)>160: st=st[:160]+"…"
        L.append("| `%s` | %d | %s | %s | `%s` |" % (r["id"],r["line"],r["proof_form"],", ".join(r["tactics"]) or "rfl/term",st))
    L.append("")
L.append("## 未闭合的桥（G 清单，v2 状态）\n")
L.append("| 编号 | 位置 | 状态（审计判断） | 说明 |")
L.append("|---|---|---|---|")
L.append("| G1 | 精度递推=拓扑切分（同一件事） | **未证/开放** | θ/2 与 2^n 计数都是标准事实，但「同一个切」需给出共同结构的同构，仓库未给。 |")
L.append("| G2 | 相位差→频率差 | **部分对齐** | 相位差对时间求导=ω1−ω2 是标准结论；Lean 只证代数式，未对求导形式化。 |")
L.append("| G3 | 纠缠=同频 | **未证/开放** | 无耦合振子↔纠缠态的映射；经典相位与量子非局域关联范畴不同。 |")
L.append("| G4 | 行波=驻波叠加 | **已对齐** | MutualReference4 用 Real.sin_sub 证明。 |")
L.append("| G5 | telescoping 接 Mathlib | **部分对齐** | D2_Stokes 的 walkSum 是自包含归纳；LandGauss 用了 Finset.sum_range_sub；标准结果都在，同一过程的映射可再细化。 |")
L.append("| G6 | s² 不变真证 | **已对齐** | MutualReference7 用 cosh²−sinh²=1 证明；MountInvariant 给出有理参数版。 |")
L.append("| G7 | 三侧面完全同构 | **未证/开放** | 只有若干两两标准对应（相对论↔双曲几何、QM 范数↔四元数），无三边同构定理。 |")
L.append("| G8 | 连续=离散涌现（4 由 3 生） | **未证/开放** | 「涌现」未定义为标准数学对象，无形式化。 |")
L.append("\n## 使用方式\n")
L.append("- 论文/README 只把「已对齐」条目标为标准结果；")
L.append("- 「部分对齐/需补人读细化」只作练习或待办；")
L.append("- 「作废」只留历史，不作证据。\n")
open(os.path.join(A,"PROCESS_CHAIN.md"),"w",encoding="utf-8",newline="\n").write("\n".join(L)+"\n")
print(json.dumps(out["counts"],ensure_ascii=False)); print("rows",len(rows))