# 同步策略（2026-12-18 起）：阶段性同步，不实时同步

## 为什么改
- 2026-12-18 期间另一个会话在同一工作区里高频改 `workbench/`；此前用 `push_github.py` 每次整树推送，把它的临时文件一起带进了元语仓库（误推 23 个 workbench 文件）。
- 已处理：commit `4be7d9594fadcc793131490e60cd154556a76b07` 用 Git Data API 从远端删掉整个 `workbench/` 目录（只删远端索引，不改写历史；本地文件原样保留，不影响那个会话）。

## 现在的规则
1. **不实时同步**：平时只在本地改 + 本地校验；不在每个小步后推送。
2. **阶段性同步**：一个里程碑（一层/一批交付）完成并本地校验通过后，跑一次：
   ```powershell
   python tools/stage_sync.py --version <v> --note "<本阶段>" --message "<提交信息>" --apply
   ```
   它依次做：build_all →（可选）stamp_version → make_manifest → verify_all → push_github（不带 --delete）。任一步失败即停，不推半成品。去掉 `--apply` 只预览不推。
3. **发布树范围**：排除 `workbench/`（另一会话的临时工作区，不属于元语仓库）、`__pycache__/`、`*.pyc/*.pyo`、`.lake/`、`.git/`。push_github / make_manifest / verify_all 三处都用同一个 SKIP_DIRS 规则。
4. **推送安全**：不 force；非 fast-forward 就失败重读重试；默认不删远端多出的文件。本次清理是唯一一次带 `--delete`，且 dry-run 逐条核对后只删了 `workbench/*` 23 项。
5. **版本锚**：每个阶段同步用 `stamp_version.py` 追加一条 VERSION/1（version/time/note/counts/artifacts sha256）。

## 误推清理记录
- 进入过远端的 workbench 文件：23 个（`grow_cycle.py`、`memory_organ.py`、`ngram_prior.py`、`rule_cycle.py`、`workbench_core.py`、`workbench_real.py`、`out_demo/*`、`out_real/*` 其下全部）。
- 删除提交：`4be7d9594fad`（head after: 587 blobs，workbench=0）。历史 commit 仍留这些文件（不改写历史）。
- 本地 `workbench/` 目录未动。
