# 验证入口（verify.md）

本文件给出三项互相独立的复核：① frozen_check 口径清单校验；② lean_audit/ 29 个 Lean 文件的编译；③ sha256sum.txt 逐文件字节核对。命令均为 PowerShell，在仓库根目录执行。

先说清仓库边界：本仓库是**公布副本**，`frozen_check.py` 和它读取的 `MANIFEST.json` 留在本地冻结工作区，**不在本仓库内**；因此第 1 项只能在本地冻结工作区跑（见下）。仓库内有 `sha256sum.txt`，可核对已公布的全部 61 个文件（`sha256sum.txt` 自身除外，清单 60 条）。

## 1. frozen_check：期望 `FROZEN_MANIFEST_CHECK 25/25 OK`

本地跑法（工作目录必须是冻结工作区根 `D:\大肥鱼工作区`；MANIFEST 里的 `path` 是相对该根目录的路径）：

```powershell
Set-Location 'D:\大肥鱼工作区'
python '研究\底层重建_20261216\frozen_check.py'
```

期望输出（就一行）：

```
FROZEN_MANIFEST_CHECK 25/25 OK
```

判据：`ok` 计数等于条目总数 25，`bad` 为空，才打印 `OK`。

脚本做什么（源码 13 行）：读 `研究\底层重建_20261216\frozen\MANIFEST.json`（`schema` = `BOTTOM-FROZEN-MANIFEST/7`，`items` 25 条，`count` = 25）；每条取 `path` 指向的文件算 sha256，与清单里记录的 `sha256` 比对；一致 `ok++`，否则把 `file` 记入 `bad`。

边界（如实说明）：

- `frozen_check.py` 与 `MANIFEST.json` 只在本地冻结工作区，不在本仓库内；**本仓库内不能直接跑** `frozen_check.py`。
- 本仓库 `frozen/` 只镜像了 MANIFEST 25 条中的 **11 个文件**；其余 14 条指向本地研究目录的其他文件（本仓库未收录）。
- 这 11 个文件的 sha256 与本地 MANIFEST 对应条目的 sha256 **逐一全部一致**（发布前用 `Get-FileHash -Algorithm SHA256` 对仓库文件实测）。它们的 sha256 就是 MANIFEST 记录值，也列在第 3 项 `sha256sum.txt` 里，审阅者可对照。
- `FROZEN_MANIFEST_CHECK 25/25 OK` 是本地完整冻结工作区（运行 `python 研究\底层重建_20261216\frozen_check.py`）的实测输出；没有本地完整冻结工作区的审阅者，用第 3 项核对仓库内已公布的文件即可。

## 2. Lean 编译：lean_audit/ 的 29 个文件

环境：Lean 4.36.0（elan 工具链 `leanprover--lean4---v4.36.0`）+ mathlib4 v4.36.0 源树且已 `lake build`（`.lake\build\lib\lean` 下有预编译产物）。工具链不在仓库内。

命令模板（单文件，把 `<file>` 换成下面清单里的文件名，不带 `.lean` 后缀）：

```powershell
$lean='D:\_down\elan-home\toolchains\leanprover--lean4---v4.36.0\bin\lean.exe'; $base='D:\_down\mathlib4-v4.36.0'; $paths=@("$base\.lake\build\lib\lean"); Get-ChildItem "$base\.lake\packages" -Directory | ForEach-Object { $b=Join-Path $_.FullName '.lake\build\lib\lean'; if(Test-Path $b){$paths+=$b} }; $env:LEAN_PATH=($paths -join ';'); & $lean 'lean_audit\<file>.lean'
```

`LEAN_PATH` 由 `$paths` 拼成：第 1 段是 Mathlib 本体 `$base\.lake\build\lib\lean`，其余是 `$base\.lake\packages` 下每个已构建依赖包的 `.lake\build\lib\lean`；参考环境共 **8 段**（1 + 7），可用 `$paths.Count` 查看。换机器只改 `$lean`、`$base` 两个前缀；必须在仓库根目录执行（模板里的文件参数是相对路径 `lean_audit\...`）。

29 个文件清单（按文件名序数排序）：

```
Adjoint.lean               AnchorFixed.lean           AxesReference.lean
Bottom.lean                CellRecursion.lean         Coupling.lean
CouplingLift.lean          CouplingLiftN.lean         CouplingThermo.lean
D10_StokesAdditivity.lean  D2_Stokes.lean             D7_CurlFree.lean
D9_TreeCohomology.lean     EigenRegen.lean            FrameLink.lean
FrameProjection.lean       Gate.lean                  MathlibProbe.lean
MountInvariant.lean        NcellHomology.lean         Potential.lean
Projection.lean            ProjectionLoss.lean        Relativity.lean
RelativityGeneral.lean     SBPart.lean                Scratch.lean
SRDoppler.lean             Telescope.lean
```

清点：29 个 `.lean` 文件，全部在 `lean_audit/` 根下（无子目录）。

依赖事实（逐文件检索 `import` 行所得）：没有任何文件 import 本仓库其他 Lean 文件或 `lean_audit` 内模块；17 个文件 import Mathlib（16 个是 `import Mathlib`，`NcellHomology.lean` 是两行 Mathlib 子模块 import），其余 12 个不 import Mathlib、只用 Lean 4.36.0 核心。**所以文件间无编译顺序依赖，逐个独立调用 `lean` 即可。**

批量跑完 29 个（仓库根目录；每个文件单独调用 `lean`，汇总通过数，有失败则列出并 `exit 1`）：

```powershell
$lean='D:\_down\elan-home\toolchains\leanprover--lean4---v4.36.0\bin\lean.exe'; $base='D:\_down\mathlib4-v4.36.0'; $paths=@("$base\.lake\build\lib\lean"); Get-ChildItem "$base\.lake\packages" -Directory | ForEach-Object { $b=Join-Path $_.FullName '.lake\build\lib\lean'; if(Test-Path $b){$paths+=$b} }; $env:LEAN_PATH=($paths -join ';'); $files = Get-ChildItem 'lean_audit' -Filter '*.lean' -File | Sort-Object Name; $fail = @(); foreach($f in $files){ & $lean $f.FullName; if($LASTEXITCODE -ne 0){ $fail += $f.Name } }; "$($files.Count - $fail.Count)/$($files.Count) compiled OK"; if($fail.Count){ "FAILED: $($fail -join ', ')"; exit 1 }
```

判据：每个文件 `lean` 退出码为 0、无 `error` 输出（warning 不算失败）；期望汇总 `29/29 compiled OK`。上游（阿余一方）在发布环境实跑过 `MountInvariant.lean` 为 exit 0；其余文件的编译结果以审阅者本地按上述命令跑出的退出码为准。

## 3. sha256sum.txt：逐文件 sha256 清单

- 位置：仓库根目录 `sha256sum.txt`，标准 sha256sum 文本格式，每行 `<64 位小写十六进制>  <相对路径>`（两个空格分隔，路径用 `/`，按路径序数排序，UTF-8 无 BOM、LF 换行、末尾换行）。
- 生成：列出 GitHub 仓库 main 分支的全部 blob，逐个取原始字节到本地，用 `Get-FileHash -Algorithm SHA256` 计算。清单是对**仓库 blob 原始字节**算的（原样，不做 CRLF→LF 或 BOM 增删）。
- 覆盖：清单 **60 条** = 仓库全部 **61 个文件**中除 `sha256sum.txt` 自身外的 60 个：`README.md` 1、`LICENSE` 1、`verify.md` 1、`verify_all.py` 1、`exact/` 3、`frozen/` 11、`lean_audit/` 29、`twin-brain/` 12、`说辞对照表_20261218.md` 1。`sha256sum.txt` 不能包含自己的哈希，所以自身不在清单里。
- 核对（Linux / macOS / WSL / Git Bash，仓库根目录，文件为未经换行转换的原始字节）：`sha256sum -c sha256sum.txt`，期望 60 行全部 `OK`。Windows 上 `git clone` 请加 `-c core.autocrlf=false`，或直接用 GitHub 的 Download ZIP / raw 文件，避免换行转换改变字节。

Windows PowerShell 核对（不依赖 Git Bash，仓库根目录）：

```powershell
$bad = 0; $n = 0
Get-Content -Encoding UTF8 'sha256sum.txt' | ForEach-Object {
  $h, $rel = $_ -split '  ', 2
  $n++
  $got = (Get-FileHash -Algorithm SHA256 -LiteralPath $rel).Hash.ToLower()
  if ($got -ne $h) { $bad++; "MISMATCH $rel" }
}
"checked=$n bad=$bad"
```

期望输出 `checked=60 bad=0`。
