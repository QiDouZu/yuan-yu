# _upload.ps1 — 元语仓库上传入口（v3 · 2026-12-18）
# 旧版是逐文件 PUT contents（无 sha 会 422）且带 bash here-string，已废弃；原文备份在 _upload.ps1.bak-20261218。
# 现在只做一件事：调用 tools/push_github.py —— 先比对本地与远端 blob 哈希，只提交差异（Git Data API：blob → tree → commit → ref）。
# 用法： .\_upload.ps1            # 预览差异（dry-run）
#        .\_upload.ps1 --apply    # 真正提交
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$tc = Get-Content -LiteralPath (Join-Path $root 'frozen\toolchain.json') -Raw -Encoding UTF8 | ConvertFrom-Json
$py = $tc.python.path
& $py -X utf8 (Join-Path $root 'tools\push_github.py') @args
exit $LASTEXITCODE
