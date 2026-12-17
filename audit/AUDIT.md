# 全量 Lean 审计台账（静态解析）

> 证据等级：解析器实测（对 lean_audit 全部文件跑 `tools/build_ledger.py`）；编译结果另见 `audit/COMPILE.md`。

- 文件数：79；theorem 数：279；active：257；deprecated：22
- 分级（沿用现有口径）：银级 159 条；铜级 22 条；金级 8 条；核心互指 33 条；银级（补录） 57 条
- 证明形态（关键词自动分类，粗筛）：机械闭合 121 条；重写/引用 83 条；结构化推导 50 条；定义重言 25 条
- 读法：`定义重言`=只靠 rfl 或定义即成立；`机械闭合`=只调用 simp/ring/omega/norm_num 等；`重写/引用`=rw/exact 等引用已有引理；`结构化推导`=含 induction/cases/have/calc/refine 等。自动分类是保守下界，人工复核以逐条 `proof` 字段为准。

## 文件级汇总

| 文件 | 级别 | 状态 | 定理数 | 证明形态 | 说明 |
|---|---|---|---:|---|---|
| lean_audit/Adjoint.lean | 银级 | active | 3 | 机械闭合（omega+simp） 1；重写/引用（rw+simp+omega） 2 | 离散边界/余边界的 0/1 维伴随（自造 Int 定义） |
| lean_audit/AnchorFixed.lean | 银级 | active | 2 | 结构化推导（have） 1；机械闭合（ring） 1 | 旋转保范；平移差不变 |
| lean_audit/AxesReference.lean | 银级 | active | 4 | 机械闭合（field_simp+simp） 2；机械闭合（norm_num） 2 | 等分 lift 后求和：π∘L=id；有限算例 |
| lean_audit/Bottom.lean | 银级 | active | 21 | 机械闭合（simp） 2；重写/引用（rw+simp+omega） 2；机械闭合（omega+simp） 6；机械闭合（omega） 5；结构化推导（have） 5；重写/引用（rw+grind） 1 | 整数一阶差分：线性/Leibniz/望远镜/平方非负（自造 delta） |
| lean_audit/CellRecursion.lean | 银级 | active | 5 | 机械闭合（ring+simp） 2；机械闭合（norm_num） 3 | ℚ² 叉积反称；二维 ∂²；计数 |
| lean_audit/Coupling.lean | 银级 | active | 7 | 机械闭合（field_simp+simp） 1；机械闭合（norm_num） 3；机械闭合（ring） 2；机械闭合（constructor+intro+linarith） 1 | 等分 lift 投影无损；具体算例有损；相位差平移不变 |
| lean_audit/CouplingLift.lean | 银级 | active | 3 | 机械闭合（constructor+norm_num） 1；重写/引用（ring_nf+unfold） 1；重写/引用（ring_nf+unfold+constructor） 1 | (proj,rel) 为 ℚ² 到 ℚ² 的线性双射；投影非单射 |
| lean_audit/CouplingLiftN.lean | 银级 | active | 2 | 机械闭合（ring_nf+simp） 1；机械闭合（constructor+norm_num） 1 | ℚ³ 的均值+二维相对差重构 |
| lean_audit/CouplingThermo.lean | 银级 | active | 4 | 机械闭合（field_simp） 1；机械闭合（ring） 1；机械闭合（field_simp+ring） 1；结构化推导（let） 1 | 热容 toy 代数（自造 p0/x） |
| lean_audit/D10_StokesAdditivity.lean | 银级 | active | 5 | 结构化推导（have） 3；机械闭合（omega+simp） 1；机械闭合（simp） 1 | 反称权重下四边形/扇形的加性 |
| lean_audit/D2_Stokes.lean | 银级 | active | 7 | 重写/引用（rw+simp+omega） 3；重写/引用（rw+omega） 1；定义重言（rfl/无策略） 2；结构化推导（have） 1 | 路径和望远镜（离散线积分） |
| lean_audit/D7_CurlFree.lean | 银级 | active | 8 | 机械闭合（omega+simp） 6；定义重言（rfl/无策略） 2 | 离散 curl 的线性与 exact⇒curl-free |
| lean_audit/D9_TreeCohomology.lean | 银级 | active | 5 | 重写/引用（rw+simp） 2；重写/引用（rw+simp+omega） 1；机械闭合（exact+simp） 1；结构化推导（refine） 1 | 良基森林上势函数构造：树上 1-上闭链 exact |
| lean_audit/DimBias.lean | 银级 | active | 3 | 结构化推导（have） 1；重写/引用（ring_nf+unfold） 2 | E_n=θ0/2^(n+1) 的纯算术性质 |
| lean_audit/EigenRegen.lean | 银级 | active | 5 | 机械闭合（ring） 1；定义重言（rfl/无策略） 1；机械闭合（norm_num） 2；机械闭合（constructor+norm_num） 1 | 二点方差再生与 Newton 幂和数值例 |
| lean_audit/FiveState.lean | 铜级 | deprecated | 5 | 定义重言（rfl/无策略） 3；机械闭合（norm_num） 1；重写/引用（ring_nf+unfold） 1 | 只有枚举与 rfl，五态是数据结构不是定理（已撤） |
| lean_audit/FrameLink.lean | 银级 | active | 3 | 结构化推导（have） 2；机械闭合（ring） 1 | 二维旋转保范；boost 的代数恒等式 |
| lean_audit/FrameProjection.lean | 银级 | active | 2 | 机械闭合（field_simp+simp） 1；机械闭合（simp） 1 | 列表等分投影的幂等与和 |
| lean_audit/GapProof.lean | 铜级 | deprecated | 8 | 重写/引用（ring_nf+unfold） 1；定义重言（rfl/无策略） 3；机械闭合（ring） 3；机械闭合（ring+subst） 1 | rfl/ring 重言式（已撤） |
| lean_audit/Gate.lean | 银级 | active | 5 | 定义重言（rfl/无策略） 4；重写/引用（rw） 1 | Certified/Verdict 门控数据类型与简单性质 |
| lean_audit/IntervalArith.lean | 银级 | active | 5 | 重写/引用（ring+unfold） 2；重写/引用（ring_nf+unfold） 1；定义重言（rfl/无策略） 1；机械闭合（ring） 1 | 有理区间的宽度、加法、包含性 |
| lean_audit/LandGauss.lean | 金级 | active | 1 | 结构化推导（have+refine） 1 | 一般维离散散度定理（telescoping 求和） |
| lean_audit/LandHJ.lean | 银级 | active | 3 | 重写/引用（unfold+field_simp） 1；重写/引用（rw+ring+unfold） 1；重写/引用（norm_num+unfold） 1 | 一维自由粒子 Hamilton–Jacobi 的算术核验 |
| lean_audit/LandHeisenberg.lean | 金级 | active | 4 | 机械闭合（ring） 1；结构化推导（have+refine） 1；重写/引用（rw+ring） 1；结构化推导（have） 1 | Lagrange 恒等式与 Cauchy–Schwarz（ℚ 上） |
| lean_audit/LandNoether.lean | 金级 | active | 1 | 机械闭合（ring+simp） 1 | 二维各向同性谐振子 {Q,H}=0（形式偏导） |
| lean_audit/LeJEPA.lean | 铜级 | deprecated | 4 | 重写/引用（ring_nf+unfold） 3；机械闭合（norm_num） 1 | 幂等重言式冒充线性可识别性（已撤） |
| lean_audit/MountInvariant.lean | 银级 | active | 3 | 重写/引用（ring_nf+unfold） 3 | boost 保 s² 的具体代数证明；幂等 |
| lean_audit/MutualReference.lean | 核心互指 | active | 5 | 结构化推导（have） 2；重写/引用（rw+unfold） 1；重写/引用（rw） 1；机械闭合（exact） 1 | 速度合成=tanh加法；Doppler=exp同态；四元数范数乘法同态 |
| lean_audit/MutualReference10.lean | 核心互指 | active | 4 | 机械闭合（intro+ring） 1；结构化推导（have+refine） 1；重写/引用（rw） 1；机械闭合（ring） 1 | 同频相位差恒定；异频相位漂移至 π |
| lean_audit/MutualReference11.lean | 核心互指 | active | 4 | 结构化推导（have） 2；机械闭合（field_simp+ring） 1；重写/引用（rw+ring+norm_num） 1 | 几何级数；二点均匀分布熵=ln2 |
| lean_audit/MutualReference12.lean | 银级（补录） | active | 3 | 重写/引用（rw+norm_num） 2；重写/引用（rw+exact） 1 | MutualReference 系列补录；未在原中文索引逐条说明 |
| lean_audit/MutualReference13.lean | 银级（补录） | active | 2 | 结构化推导（calc+have） 2 | MutualReference 系列补录；未在原中文索引逐条说明 |
| lean_audit/MutualReference14.lean | 银级（补录） | active | 2 | 结构化推导（have） 1；结构化推导（have+let） 1 | MutualReference 系列补录；未在原中文索引逐条说明 |
| lean_audit/MutualReference15.lean | 银级（补录） | active | 3 | 重写/引用（rw+ring） 1；重写/引用（rw+exact） 1；机械闭合（simp） 1 | MutualReference 系列补录；未在原中文索引逐条说明 |
| lean_audit/MutualReference16.lean | 银级（补录） | active | 2 | 结构化推导（have） 1；机械闭合（simp） 1 | MutualReference 系列补录；未在原中文索引逐条说明 |
| lean_audit/MutualReference17.lean | 银级（补录） | active | 3 | 结构化推导（have） 1；重写/引用（rw+norm_num） 2 | MutualReference 系列补录；未在原中文索引逐条说明 |
| lean_audit/MutualReference18.lean | 银级（补录） | active | 2 | 结构化推导（have） 1；重写/引用（rw） 1 | MutualReference 系列补录；未在原中文索引逐条说明 |
| lean_audit/MutualReference19.lean | 银级（补录） | active | 2 | 结构化推导（have） 2 | MutualReference 系列补录；未在原中文索引逐条说明 |
| lean_audit/MutualReference2.lean | 核心互指 | active | 3 | 重写/引用（rw+simp） 1；结构化推导（have+let） 1；机械闭合（exact） 1 | 内积空间正交投影勾股；微分算子伴随 |
| lean_audit/MutualReference20.lean | 银级（补录） | active | 2 | 重写/引用（rw） 1；重写/引用（simp+unfold） 1 | MutualReference 系列补录；未在原中文索引逐条说明 |
| lean_audit/MutualReference21.lean | 银级（补录） | active | 3 | 机械闭合（omega） 2；结构化推导（have） 1 | MutualReference 系列补录；未在原中文索引逐条说明 |
| lean_audit/MutualReference22.lean | 银级（补录） | active | 5 | 机械闭合（norm_num） 1；重写/引用（rw+omega） 1；重写/引用（rw） 1；机械闭合（omega） 2 | MutualReference 系列补录；未在原中文索引逐条说明 |
| lean_audit/MutualReference23.lean | 银级（补录） | active | 3 | 结构化推导（have） 1；机械闭合（exact） 1；重写/引用（simp+unfold） 1 | MutualReference 系列补录；未在原中文索引逐条说明 |
| lean_audit/MutualReference24.lean | 银级（补录） | active | 2 | 重写/引用（rw+ring） 2 | MutualReference 系列补录；未在原中文索引逐条说明 |
| lean_audit/MutualReference25.lean | 银级（补录） | active | 3 | 机械闭合（exact） 1；机械闭合（omega） 1；结构化推导（have） 1 | MutualReference 系列补录；未在原中文索引逐条说明 |
| lean_audit/MutualReference26.lean | 银级（补录） | active | 2 | 机械闭合（omega） 2 | MutualReference 系列补录；未在原中文索引逐条说明 |
| lean_audit/MutualReference27.lean | 银级（补录） | active | 3 | 重写/引用（rw+norm_num） 1；机械闭合（omega） 1；重写/引用（rw） 1 | MutualReference 系列补录；未在原中文索引逐条说明 |
| lean_audit/MutualReference28.lean | 银级（补录） | active | 1 | 重写/引用（simp+unfold） 1 | MutualReference 系列补录；未在原中文索引逐条说明 |
| lean_audit/MutualReference29.lean | 银级（补录） | active | 2 | 机械闭合（omega） 2 | MutualReference 系列补录；未在原中文索引逐条说明 |
| lean_audit/MutualReference3.lean | 核心互指 | active | 2 | 结构化推导（have） 1；定义重言（rfl/无策略） 1 | tanh(x/2)=2·sigmoid(x)−1 |
| lean_audit/MutualReference30.lean | 银级（补录） | active | 2 | 结构化推导（calc） 1；机械闭合（norm_num） 1 | MutualReference 系列补录；未在原中文索引逐条说明 |
| lean_audit/MutualReference31.lean | 银级（补录） | active | 2 | 机械闭合（omega） 2 | MutualReference 系列补录；未在原中文索引逐条说明 |
| lean_audit/MutualReference32.lean | 银级（补录） | active | 1 | 结构化推导（cases+have） 1 | MutualReference 系列补录；未在原中文索引逐条说明 |
| lean_audit/MutualReference33.lean | 银级（补录） | active | 3 | 重写/引用（rw） 1；机械闭合（omega） 2 | MutualReference 系列补录；未在原中文索引逐条说明 |
| lean_audit/MutualReference34.lean | 银级（补录） | active | 2 | 重写/引用（rw+omega+intro） 1；重写/引用（rw） 1 | MutualReference 系列补录；未在原中文索引逐条说明 |
| lean_audit/MutualReference35.lean | 银级（补录） | active | 2 | 机械闭合（norm_num） 2 | MutualReference 系列补录；未在原中文索引逐条说明 |
| lean_audit/MutualReference4.lean | 核心互指 | active | 4 | 机械闭合（exact） 1；重写/引用（rw） 1；结构化推导（have） 1；机械闭合（intro+ring） 1 | 行波=驻波叠加；锁相⟺同频 |
| lean_audit/MutualReference5.lean | 核心互指 | active | 1 | 结构化推导（have） 1 | −log(1/2)=log 2（二点均匀分布熵） |
| lean_audit/MutualReference6.lean | 核心互指 | active | 2 | 重写/引用（rw+exact） 1；定义重言（rfl/无策略） 1 | 正交投影损失最小（Hilbert 空间） |
| lean_audit/MutualReference7.lean | 核心互指 | active | 2 | 重写/引用（rw+ring+unfold） 1；重写/引用（rw+ring+field_simp） 1 | Lorentz boost 保 Minkowski 范数；快度双曲恒等式 |
| lean_audit/MutualReference8.lean | 核心互指 | active | 3 | 重写/引用（rw） 1；结构化推导（cases+have+rcases） 1；结构化推导（have+refine） 1 | 正交卦限互斥且覆盖；轴切 2^n |
| lean_audit/MutualReference9.lean | 核心互指 | active | 3 | 结构化推导（have） 1；机械闭合（linarith） 1；重写/引用（rw） 1 | 弦<弧；2^n 计数 |
| lean_audit/NcellHomology.lean | 金级 | active | 2 | 机械闭合（exact） 1；机械闭合（norm_num） 1 | 接 Mathlib AlternatingFaceMapComplex.d_squared：任意维 ∂²=0 |
| lean_audit/Potential.lean | 银级 | active | 1 | 机械闭合（omega+simp） 1 | 离散势函数（自造定义） |
| lean_audit/Projection.lean | 银级 | active | 3 | 机械闭合（field_simp+simp） 1；定义重言（rfl/无策略） 1；机械闭合（norm_num） 1 | 等分 lift/collapse：π∘L=id；反例 L∘π≠id |
| lean_audit/ProjectionLoss.lean | 银级 | active | 3 | 机械闭合（norm_num） 3 | 有限有理算例的勾股与损失和零 |
| lean_audit/QMTopology.lean | 铜级 | deprecated | 4 | 定义重言（rfl/无策略） 2；机械闭合（linarith） 1；重写/引用（ring+unfold） 1 | 前提即结论/加法交换（已撤） |
| lean_audit/RecursionCut.lean | 银级 | active | 7 | 机械闭合（ring） 2；机械闭合（norm_num） 2；重写/引用（ring_nf+unfold） 2；结构化推导（let） 1 | 角度减半、compose 具体值、幂等 |
| lean_audit/RelativeRelation.lean | 银级 | active | 6 | 机械闭合（ring） 3；定义重言（rfl/无策略） 1；机械闭合（norm_num） 1；重写/引用（rw） 1 | 相位差平移不变；具体算例 |
| lean_audit/Relativity.lean | 铜级 | deprecated | 0 |  | 只有勾股数算例（已撤） |
| lean_audit/RelativityGeneral.lean | 银级 | active | 3 | 机械闭合（ring） 3 | 速度合成相关的代数恒等式 |
| lean_audit/RelativityTopology.lean | 银级 | active | 2 | 定义重言（rfl/无策略） 1；结构化推导（have+rcases） 1 | 光锥 s²=0 ⟺ t=±x；不变性写成 rfl 重言式 |
| lean_audit/SBPart.lean | 银级 | active | 1 | 重写/引用（rw+simp+grind） 1 | 整数分部求和 |
| lean_audit/SRDoppler.lean | 银级 | active | 2 | 机械闭合（field_simp+ring+simp） 1；机械闭合（ring） 1 | Doppler 因子的代数互易/同态恒等式 |
| lean_audit/Scratch.lean | 铜级 | deprecated | 1 | 结构化推导（have） 1 | 草稿（已撤） |
| lean_audit/Telescope.lean | 银级 | active | 2 | 重写/引用（rw+simp+omega） 1；重写/引用（rw+omega） 1 | 列表望远镜求和 |
| lean_audit/V2_ReDerivation.lean | 银级 | active | 9 | 重写/引用（ring+unfold） 2；重写/引用（simp+ring+ext） 1；机械闭合（constructor+norm_num） 1；结构化推导（calc+have） 1；机械闭合（field_simp+simp） 1；定义重言（rfl/无策略） 1；重写/引用（rw+ring+unfold） 1；重写/引用（rw+ring） 1 | v2 本次重证：二维读数/相对差完全分解、不可恢复反例、等分求和、折半误差递推（新增，见 PAPER_v2 第1–2节） |
| lean_audit/V3_IntermediateLinks.lean | 银级 | active | 7 | 重写/引用（simp+ext） 2；机械闭合（ring+simp） 2；机械闭合（norm_num） 1；机械闭合（constructor+norm_num） 1；定义重言（rfl/无策略） 1 | v3 中间环节：ℚ² 均值方向正交投影的勾股分解；斜投影 Q(x,y)=(x+2y,0) 幂等但非正交且把 ‖(0,1)‖² 放大到 4；任意幂等分解 x=Px+(x−Px)。新增。 |
| lean_audit/V4_RelativeFrequency.lean | 银级 | active | 8 | 重写/引用（ring+unfold） 4；重写/引用（linarith+unfold+constructor+intro） 1；机械闭合（intro+ring） 1；结构化推导（calc） 2 | v4 相对频率内核：相对频率差平移不变；同频无相位漂移；四维波矢 Lorentz boost 保 ω²−k²；光速 Doppler=e^{−u}。新增。 |
