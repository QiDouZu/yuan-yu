# 已被 v2 口径取代的旧文件（仅作历史）

> 本表不是删除清单；这些文件仍保留用于追溯。**自 2026-12-18 v2 起，下列文件的结论性措辞不得再作为已验证结果引用。** 以 `README.md`、`PAPER_v2_重推版.md`、`audit/DICTIONARY.md`、`audit/REVIEW.md` 为准。

## A0. 2026-12-17 14:15 新加入但未通过审计的摘要

- `meta-computing/推导过程证据链_完整版_20261218.md`（2026-12-17 14:15 新增，提交 0da86380）：事后摘要 + MR 编号大面积错引 + 重复未证等式；已在文件头加审计横幅，核查见 `audit/FACTCHECK_推导过程证据链_完整版_20261218.md`，不得作过程证据。

## A. 经验/产品类（撤回结论，代码可作为教学/工具保留）

- `meta-computing/twin_ab_spectrum_full.py` 及其 result/run1/run2/报告：Rydberg 单点标定，不是元语经验验证。
- `meta-computing/透明仿生AI_*_第N轮_*.md`（第2–12轮）、`meta-computing/transparent_bio_ai*.py`：2 参数 mod 3 教学 toy；撤回「产品化完成」「真落地四条全部达标」「真实 held-out 收益」。
- `meta-computing/人读版推导_全逻辑_20261218.md`、`推导串讲_从底层一路串_20261218.md`、`完整理论清单_20261218.md`、`冻结口径_v2_统一_20261218.md`、`论文_切同频_统一基底_英文_20261218.md`、`论文_一类二类错误与算术张量几何互补_20261218.md`：把定义、标准结果与类比写成统一理论；以 v2 撤回。

## B. 与 OpenAI 关系（降级为待验类比）

- `meta-computing/互补说明_算术张量几何_20261218.md` 及 `twin-brain/` 同名副本
- `twin-brain/独立推导证明_20261218.md`（含「同构」「独立优先」措辞）
- `meta-computing/仓库独立推导时间线_严谨版_20261218.md`
- `meta-computing/arXiv背书请求材料_20261218.md`（其中 “prove the correspondence is a duality / prove independence” 删除后方可考虑投稿）

## C. Lean 作废文件（已 DEPRECATED，不计入 active 证据）

- `lean_audit/FiveState.lean`（22 条 deprecated 的一部分）：只有枚举/rfl；五态是数据结构命名，不是定理。
- `lean_audit/GapProof.lean`：rfl/ring 重言式。
- `lean_audit/QMTopology.lean`：h→h 前提即结论。
- `lean_audit/Relativity.lean`：7 个 decide 数值例，0 theorem。
- `lean_audit/Scratch.lean`：草稿。
- `lean_audit/LeJEPA.lean`：幂等重言式冒充可识别性。

## D. 旧索引/验证文档（数字过期，已由 v2 取代）

- `lean_audit/README_中文索引.md`：只列 52 个文件；实际 76→77；未列 MutualReference12–35。其金/银/铜分级可沿用，但计数以 `audit/AUDIT.md` 为准。
- 远端 `verify.md`、旧 `sha256sum.txt`、旧 `verify_all.py`、旧 `可验明清单_20261218.md`、旧 `README.md`：由 v2 新文件与 `audit/COMPILE.md` 取代。v2 已重写 `verify_all.py` 并重新生成清单。

## E. 保留但需重新命名的工程件

- `meta-computing/number_theory_principles.py`、`transparent_bio_ai.py` 等：可作教学 demo；其中「数论原理」是整除/取模/进制的命名，不是新数论；「DNA 记忆」是进制展开；「语义」是去掉 base 因子的核。
- `jepa_repro/`：本次未审计（本地独有）；其 README 与日志不得被当作已验证结论，直到另做逐件复核。