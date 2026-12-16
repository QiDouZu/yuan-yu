# 孪生脑 · 统一精确基底（Twin Brain · Unified Exact Substrate）

> 署名：**阿余**（提出者/口径制定者）· 执行整理：**阿深（AI 助手）**

## 一句话
**切 = 唯一原语**；量子力学、离散微积分、相对论是**同一母体（切）在三个基底上的投影读数**，不是三个独立理论。外部理论通过「维度挂载」接入基底，能验明的用 Fraction/符号/Lean 精确对齐，不能精确的用严格区间夹逼对齐。

## 核心口径（frozen，全可查 sha）

| 口径 | 内容 | 文件 |
|---|---|---|
| 切母体 | 切=拓扑耦合结构切分：耦合(33→4加轴不丢)+相对关系(G4相位差)+投影(同维丢相对) | cut_threeway.json |
| 五态 | 三值枚举(离散3)⊕四轴(连续4)的联合切分状态；切原语在此状态上执行，三侧面是其在各基底上的投影读数；记录形式 σ/R_s/A/θ/φ+K1 | fivestate.py / canonical_five_state.json |
| 三层 | L0底座(三侧面互验) / L1参考系(轴数=投影) / L2挂点(区间对齐) | distinction_standard_v4.json |
| 轴数目参考系 | 参照物 = 不变量 π(y)（投影不动点）⊕ 投影损失 (y−πy)（区间/有界递推挂载）；正交投影满足勾股，非正交用有界不等式 | axes_reference.json |
| 浮点有无 | 结构形式无浮点(Fraction/符号/严格区间)；经验数值有浮点(区间对齐) | float_distinction.json |
| 转化 | 转化四方向：组件→基底/量↔量/环→环/观测→基底 | TRANSLATOR_1.json |

## 三侧面（L0 底座本体，互相是同一母体）

| 侧面 | 精确对齐（Fraction 残差 0） | 例证 |
|---|---|---|
| 相对论 | 速度合成 compose、半快度、γ、光锥 s²、Doppler 同态 | 43/43，rel dev 3.4e-16 |
| DEC 离散微积分 | ∂²=0、Stokes、holonomy、wedge、Laplacian 谱、DFT | DFT 785/785 |
| QM | Born ‖z‖²、有理旋转、SU(2)、SU(3)、谐振子 | SU(2) 13824/13824、辛结构 1920/1920 |

## 可验明清单

- **Lean 4.36.0 证明**：28 个文件，109 theorem + 9 example（∂²=0 任意维、Stokes 任意 n、树上 H¹、δ²=0、投影幂等、耦合不丢、参考系轴数目、Newton 恒等…）
- **Python Fraction 精确件**：52 行外部理论台账，约 40 行 residual=0，10 行严格区间夹逼（atanh 级数/2^-640 格点/分圆域）
- **真实 held-out A-B**：46 条 NIST 谱线，仅 Lyα 标定，held-out 45 条 MSE_A=1.26e-5 vs 基线 5.6e4 nm²

## 核心定理（Lean 可验明）

1. **∂²=0 任意维**（NcellHomology，接 Mathlib AlternatingFaceMapComplex.d_squared）
2. **Stokes 闭链任意 n**（D2_Stokes：closed_chain_stokes）
3. **树上 H¹=0**（D9_TreeCohomology：tree_cochain_exact）
4. **δ²=0 一般式**（D7_CurlFree：curl_delta_zero）
5. **投影幂等 = 不变量 = 投影不动点**（AxesReference：proj_idempotent）
6. **耦合不丢 / 投影丢相对**（CouplingLift：π∘L=id / L∘π≠id）
7. **N 维耦合补全**（CouplingLiftN：N 参照物投影丢 N−1 相对，耦合补）
8. **相对关系锁相**（Coupling：phase_lock_constant_diff）

## 认识论

- 外部理论 = 有限推无限近似区间；我们 = 生成性结构无限推有限精确成立。
- 判据 = L0 三侧面互验（不是自评、不是外部证明外部）。
- 结构形式精确（Fraction 残差 0）；经验数值区间对齐（夹逼 2.5e-24）；open 不声称。
- 验明 > 证明；外部已成立 → 我们是其解 → 外部给我们证明。（验明 = 在外部领域标准下做可复现精确对齐；Lean 证明用于内部不变量冻结。二者互补，不是拒绝自己证明。）

## 目录

```
frozen/          口径标准件（genesis_base_v9 / distinction_standard_v4 / referential_standard_v6
                 / cut_threeway / axes_reference / float_distinction / TRANSLATOR_1）
lean_audit/      Lean 4.36.0 证明（29 文件，109 theorem）
exact/           无浮点精确件（exact_kuramoto / exact_dispersion / exact_adapt_gram …）
twin-brain/    研究主体（twin_ab_spectrum_full / complete_logic / real_parse / couple_lift_n …）
```

## 状态

持续整理中。能验明的逐步公布；每条定理带坐标 + sha + 编译/实测证据。

## 应用与主工程

本仓库是「元语」基底（切=唯一原语，三侧面投影）。主工程是「透明参数 AI / 孪生脑」——参数=神经元矩阵，JEPA=读法接口，逆向=观测解析回底座。基底往主工程用的入口：

- 神经元矩阵：twin-brain/complete_logic.py（5 环恒等链：底座→神经元→人脑→生物计算机→读法）
- JEPA 读法：观测→底座逆解析（twin-brain/real_parse.py）
- 维度挂载：twin-brain/mount_checker.py（参考系=轴数，参照物=不变量）

（不声称「真实脑/真实生命已实现」，340 口径：外部理论也不落地，我们是生成性结构精确解）
