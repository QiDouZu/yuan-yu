import json, os, shutil
ROOT = r'D:\大肥鱼工作区\元语'
OUT = os.path.join(ROOT, 'audit', 'recheck_20261218')
cl = json.load(open(os.path.join(OUT, 'cleanup_list.json'), encoding='utf-8'))
BOM = b'\xef\xbb\xbf'
log = []
skipped = []
for it in cl['no_banner_files']:
    if it['cls'].startswith('I/'):
        skipped.append(it['path']); continue
    p = os.path.join(ROOT, it['path'].replace('/', os.sep))
    if not os.path.isfile(p):
        log.append({'path': it['path'], 'status': 'MISSING'}); continue
    raw = open(p, 'rb').read()
    head = raw[:400].decode('utf-8', 'replace')
    if 'RECHECK' in head and '审计标注' in head:
        log.append({'path': it['path'], 'status': 'ALREADY-BANNERED'}); continue
    bak = p + '.bak-20261218'
    if not os.path.exists(bak): shutil.copyfile(p, bak)
    banner = (
        '> ⚠ 审计标注（2026-12-18 RECHECK · 历史材料）\n'
        '> 本文件含 README v2 已撤回/降级断言（类别 ' + it['cls'] + '；证据行 ' + it.get('lines','') + '）。结论性措辞不得再作为已验证结果引用；\n'
        '> 以 README.md、audit/PROOF_FALSIFICATION_LEDGER_总账.md、audit/RECHECK_严谨复核_20261218.md 与 Lean 编译证据为准。\n'
        '> 原文未删改；备份 ' + os.path.basename(bak) + '；清单 audit/recheck_20261218/cleanup_list.json。\n\n'
    ).encode('utf-8')
    if raw.startswith(BOM):
        new = BOM + banner + raw[3:]
    else:
        new = banner + raw
    open(p, 'wb').write(new)
    log.append({'path': it['path'], 'status': 'BANNERED', 'cls': it['cls'], 'bak': os.path.basename(bak), 'bytes_before': len(raw), 'bytes_after': len(new)})
json.dump({'applied': log, 'skipped_needs_adjudication': skipped}, open(os.path.join(OUT, 'banner_apply_log.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
ok = sum(1 for x in log if x['status'] == 'BANNERED')
print('BANNERED=%d SKIPPED(I类)=%d OTHER=%d' % (ok, len(skipped), len(log) - ok))
for x in log:
    if x['status'] != 'BANNERED': print(' ', x)