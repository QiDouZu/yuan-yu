# Lean 编译记录（实测）

> 证据等级：**实测**。环境：Lean 4.36.0（leanprover--lean4---v4.36.0）+ Mathlib4 v4.36.0（LEAN_PATH 8 段，与 frozen/toolchain.json 一致）。

## 1. 本地原 76 个 .lean 文件（v2 未修改正文；仅 v2 目录新增了 V2_ReDerivation.lean）

- 命令：对每个文件单独执行 `lean.exe <绝对路径>`，工作目录 `D:\大肥鱼工作区\元语`，逐个记录退出码。
- 结果：**76/76 通过，0 失败**（exit code 0 视为通过）。
- 原始逐文件结果：见 `audit/lean_compile_local.tsv`（文件名、退出码、耗时 ms）。


| 文件 | exit | 耗时 |
|---|---:|---:|
| Adjoint.lean | 0 | 669ms |
| AnchorFixed.lean | 0 | 15902ms |
| AxesReference.lean | 0 | 15866ms |
| Bottom.lean | 0 | 684ms |
| CellRecursion.lean | 0 | 15861ms |
| Coupling.lean | 0 | 16055ms |
| CouplingLift.lean | 0 | 15739ms |
| CouplingLiftN.lean | 0 | 15797ms |
| CouplingThermo.lean | 0 | 16075ms |
| D10_StokesAdditivity.lean | 0 | 650ms |
| D2_Stokes.lean | 0 | 622ms |
| D7_CurlFree.lean | 0 | 656ms |
| D9_TreeCohomology.lean | 0 | 625ms |
| DimBias.lean | 0 | 15597ms |
| EigenRegen.lean | 0 | 15506ms |
| FiveState.lean | 0 | 15529ms |
| FrameLink.lean | 0 | 15770ms |
| FrameProjection.lean | 0 | 15762ms |
| GapProof.lean | 0 | 15902ms |
| Gate.lean | 0 | 625ms |
| IntervalArith.lean | 0 | 15689ms |
| LandGauss.lean | 0 | 15725ms |
| LandHeisenberg.lean | 0 | 16121ms |
| LandHJ.lean | 0 | 16055ms |
| LandNoether.lean | 0 | 16095ms |
| LeJEPA.lean | 0 | 15917ms |
| MountInvariant.lean | 0 | 15797ms |
| MutualReference.lean | 0 | 16134ms |
| MutualReference10.lean | 0 | 16378ms |
| MutualReference11.lean | 0 | 17739ms |
| MutualReference12.lean | 0 | 16994ms |
| MutualReference13.lean | 0 | 17717ms |
| MutualReference14.lean | 0 | 19021ms |
| MutualReference15.lean | 0 | 17397ms |
| MutualReference16.lean | 0 | 17360ms |
| MutualReference17.lean | 0 | 17004ms |
| MutualReference18.lean | 0 | 17405ms |
| MutualReference19.lean | 0 | 17141ms |
| MutualReference2.lean | 0 | 16234ms |
| MutualReference20.lean | 0 | 16719ms |
| MutualReference21.lean | 0 | 17150ms |
| MutualReference22.lean | 0 | 17743ms |
| MutualReference23.lean | 0 | 17675ms |
| MutualReference24.lean | 0 | 18065ms |
| MutualReference25.lean | 0 | 18062ms |
| MutualReference26.lean | 0 | 17950ms |
| MutualReference27.lean | 0 | 19024ms |
| MutualReference28.lean | 0 | 18354ms |
| MutualReference29.lean | 0 | 18171ms |
| MutualReference3.lean | 0 | 19265ms |
| MutualReference30.lean | 0 | 17495ms |
| MutualReference31.lean | 0 | 17337ms |
| MutualReference32.lean | 0 | 16822ms |
| MutualReference33.lean | 0 | 16513ms |
| MutualReference34.lean | 0 | 16966ms |
| MutualReference35.lean | 0 | 17128ms |
| MutualReference4.lean | 0 | 16621ms |
| MutualReference5.lean | 0 | 16419ms |
| MutualReference6.lean | 0 | 15509ms |
| MutualReference7.lean | 0 | 15714ms |
| MutualReference8.lean | 0 | 15775ms |
| MutualReference9.lean | 0 | 15934ms |
| NcellHomology.lean | 0 | 6329ms |
| Potential.lean | 0 | 616ms |
| Projection.lean | 0 | 16003ms |
| ProjectionLoss.lean | 0 | 15906ms |
| QMTopology.lean | 0 | 16169ms |
| RecursionCut.lean | 0 | 16277ms |
| RelativeRelation.lean | 0 | 16222ms |
| Relativity.lean | 0 | 619ms |
| RelativityGeneral.lean | 0 | 16183ms |
| RelativityTopology.lean | 0 | 16267ms |
| SBPart.lean | 0 | 684ms |
| Scratch.lean | 0 | 617ms |
| SRDoppler.lean | 0 | 17003ms |
| Telescope.lean | 0 | 692ms |

## 2. v2 新增重证文件

- 文件：`lean_audit/V2_ReDerivation.lean`；同一 Lean 4.36.0 + Mathlib 环境，单独 `lean.exe <file>` 运行；**exit 0，无 error**。
- 内容：9 条 theorem（P_L、D_L、L_PD、P_not_injective、P_cannot_recover、sum_diag、cut_lossless、E_succ、E_diff）。

## 2b. v3 新增中间环节文件

- 文件：`lean_audit/V3_IntermediateLinks.lean`；同一 Lean 4.36.0 + Mathlib 环境，单独运行，**exit 0，无 error/无 warning**。
- 内容：7 条 theorem（diagProj_idem、diagProj_orthogonal、pythagoras_diag、skewProj_idem、skewProj_not_orthogonal、skewProj_expands_norm2、idem_add_decomp）。

## 2c. v4 相对频率文件

- 文件：`lean_audit/V4_RelativeFrequency.lean`；同一 Lean 4.36.0 + Mathlib 环境，单独运行，**exit 0，无 error/无 warning**。
- 内容：8 条 theorem（relDiff_shift_invariant、relDiff_zero_iff、phase_diff_drift、same_freq_no_drift、wave_boost_preserves_dispersion、lightlike_doppler、lightlike_doppler_exp、gauge_invariant_is_relDiff）。

## 3. 边界

- 这是本地环境实测；GitHub 远端快照没有在本次重新编译（远端缺 twin-brain/ 等文件且版本旧）。
- 编译通过只证明 Lean 接受证明项，不证明定理的自然语言解释/命名/应用正确；解释以 PAPER_v2 与 PROCESS_CHAIN 为准。
