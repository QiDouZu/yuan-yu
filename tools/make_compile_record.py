# -*- coding: utf-8 -*-
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p=os.path.join(ROOT,"audit","lean_compile_local.tsv")
rows=[]
for line in open(p,encoding="utf-8"):
    line=line.rstrip("\n")
    if not line.strip(): continue
    parts=line.split("\t")
    if len(parts)>=3: rows.append((parts[0],int(parts[1]),parts[2]))
ok=[r for r in rows if r[1]==0]; bad=[r for r in rows if r[1]!=0]
L=[]
L.append("# Lean 编译记录（实测）\n")
L.append("> 证据等级：**实测**。环境：Lean 4.36.0（leanprover--lean4---v4.36.0）+ Mathlib4 v4.36.0（LEAN_PATH 8 段，与 frozen/toolchain.json 一致）。\n")
L.append("## 1. 本地原 76 个 .lean 文件（v2 未修改正文；仅 v2 目录新增了 V2_ReDerivation.lean）\n")
L.append("- 命令：对每个文件单独执行 `lean.exe <绝对路径>`，工作目录 `D:\\大肥鱼工作区\\元语`，逐个记录退出码。")
L.append("- 结果：**%d/%d 通过，%d 失败**（exit code 0 视为通过）。" % (len(ok),len(rows),len(bad)))
L.append("- 原始逐文件结果：见 `audit/lean_compile_local.tsv`（文件名、退出码、耗时 ms）。\n")
if bad:
    L.append("失败文件：\n")
    for n,c,t in bad: L.append("- %s (exit %d)" % (n,c))
L.append("\n| 文件 | exit | 耗时 |")
L.append("|---|---:|---:|")
for n,c,t in rows: L.append("| %s | %d | %s |" % (n,c,t))
L.append("\n## 2. v2 新增重证文件\n")
L.append("- 文件：`lean_audit/V2_ReDerivation.lean`；同一 Lean 4.36.0 + Mathlib 环境，单独 `lean.exe <file>` 运行；**exit 0，无 error**。")
L.append("- 内容：9 条 theorem（P_L、D_L、L_PD、P_not_injective、P_cannot_recover、sum_diag、cut_lossless、E_succ、E_diff）。\n")
L.append("## 2b. v3 新增中间环节文件\n")
L.append("- 文件：`lean_audit/V3_IntermediateLinks.lean`；同一 Lean 4.36.0 + Mathlib 环境，单独运行，**exit 0，无 error/无 warning**。")
L.append("- 内容：7 条 theorem（diagProj_idem、diagProj_orthogonal、pythagoras_diag、skewProj_idem、skewProj_not_orthogonal、skewProj_expands_norm2、idem_add_decomp）。\n")
L.append("## 2c. v4 相对频率文件\n")
L.append("- 文件：`lean_audit/V4_RelativeFrequency.lean`；同一 Lean 4.36.0 + Mathlib 环境，单独运行，**exit 0，无 error/无 warning**。")
L.append("- 内容：8 条 theorem（relDiff_shift_invariant、relDiff_zero_iff、phase_diff_drift、same_freq_no_drift、wave_boost_preserves_dispersion、lightlike_doppler、lightlike_doppler_exp、gauge_invariant_is_relDiff）。\n")
L.append("## 3. 边界\n")
L.append("- 这是本地环境实测；GitHub 远端快照没有在本次重新编译（远端缺 twin-brain/ 等文件且版本旧）。")
L.append("- 编译通过只证明 Lean 接受证明项，不证明定理的自然语言解释/命名/应用正确；解释以 PAPER_v2 与 PROCESS_CHAIN 为准。")
open(os.path.join(ROOT,"audit","COMPILE.md"),"w",encoding="utf-8",newline="\n").write("\n".join(L)+"\n")
print("ok",len(ok),"bad",len(bad),"total",len(rows))