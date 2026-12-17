
$repo = 'QiDouZu/yuan-yu'
$root = 'D:\大肥鱼工作区\元语'
$files = Get-ChildItem $root -Recurse -File
$ok = 0; $fail = 0
foreach ($f in $files) {
    $rel = $f.FullName.Substring($root.Length + 1).Replace('\', '/')
    $b64 = [Convert]::ToBase64String([System.IO.File]::ReadAllBytes($f.FullName))
    $body = @{ message = "add $rel"; content = $b64 } | ConvertTo-Json -Compress
    try {
        $r = gh api --method PUT "repos/$repo/contents/$rel" --input - 2>&1 <<< $body
        if ($LASTEXITCODE -eq 0) { $ok++ } else { $fail++; Write-Output ("FAIL $rel : " + $r) }
    } catch { $fail++; Write-Output ("ERR $rel : " + $_.Exception.Message) }
}
Write-Output ("上传完成 成功=$ok 失败=$fail 总数=" + ($ok+$fail))
