import json, os
ROOT = r'D:\大肥鱼工作区\元语\audit\contract'
data = json.load(open(os.path.join(ROOT, 'contracts.json'), encoding='utf-8'))
cs = data['contracts']
fails = []
BLOCKERS = {'missing_definition','missing_formalization','missing_experiment','external_conjecture','coverage_gap','none'}
for c in cs:
    cid = c['id']; kind = c['kind']; st = c['status']
    f = c.get('falsification', {})
    if kind != 'rejected' and not f.get('condition'):
        fails.append((cid, '可证伪条件缺失'))
    if kind in ('hypothesis','bridge','relation') and not f.get('refutable'):
        fails.append((cid, 'hypothesis/bridge/relation 必须 refutable=true'))
    if kind == 'rejected':
        if f.get('refutable') and st != 'falsified':
            fails.append((cid, 'refutable 的 rejected 必须 status=falsified（被反例证伪）'))
        if not f.get('refutable') and not c.get('blocker', {}).get('detail'):
            fails.append((cid, '不可证伪的 rejected 必须说明拒收理由'))
    if st in ('blocked','open'):
        b = c.get('blocker', {})
        if b.get('kind') in (None,'none') or not b.get('discharge_path'):
            fails.append((cid, 'blocked/open 必须有拦截 kind+discharge_path'))
    if st == 'proven':
        ta = c.get('theorem_annotation', {})
        if ta.get('lean_file') and ta.get('lean_exit') != 0:
            fails.append((cid, 'proven 必须 lean_exit=0'))
    b = c.get('blocker', {})
    if b.get('kind') and b['kind'] not in BLOCKERS:
        fails.append((cid, '未知拦截类型 ' + str(b['kind'])))
    for fc in c.get('faces', []):
        if fc.get('kind') not in ('lean','authority','experiment','falsification','definition'):
            fails.append((cid, '未知参考面 ' + str(fc.get('kind'))))
        if fc.get('status') not in ('available','partial','missing','conjecture'):
            fails.append((cid, '未知面状态 ' + str(fc.get('status'))))
        if fc.get('kind') == 'lean' and fc.get('status') == 'available' and fc.get('exit') != 0:
            fails.append((cid, 'lean available 面必须 exit=0'))
        if fc.get('completable') and not fc.get('completion_path'):
            fails.append((cid, 'completable 面必须有 completion_path'))
from collections import Counter
print('contracts:', len(cs))
print('by_status:', dict(Counter(c['status'] for c in cs)))
print('by_kind:', dict(Counter(c['kind'] for c in cs)))
print('blockers:', dict(Counter(c['blocker']['kind'] for c in cs if c['blocker']['kind'] != 'none')))
faces = [f for c in cs for f in c.get('faces', [])]
print('faces_by_kind:', dict(Counter(f['kind'] for f in faces)))
print('faces_by_status:', dict(Counter(f['status'] for f in faces)))
print('completable_contracts:', sum(1 for c in cs if c.get('completion', {}).get('completable')))
print('FAILS:', len(fails))
for x in fails: print('  ', x)
print('VALIDATION:', 'PASS' if not fails else 'FAIL')