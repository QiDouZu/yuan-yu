import json, os, re
ROOT = r'D:\大肥鱼工作区\元语'
lean_dir = os.path.join(ROOT, 'lean_audit')
data = json.load(open(os.path.join(ROOT, 'audit', 'recheck_20261218', 'theorem_statements.json'), encoding='utf-8'))
by_file = {}
for e in data['entries']:
    if e['kind'] == 'theorem': by_file.setdefault(e['file'], set()).add(e['line'])
total_missed = 0
for f in sorted(os.listdir(lean_dir)):
    if not f.endswith('.lean'): continue
    lines = open(os.path.join(lean_dir, f), encoding='utf-8').read().splitlines()
    raw = [i+1 for i, l in enumerate(lines) if re.match(r'^theorem\s', l)]
    mine = by_file.get(f, set())
    missed = [n for n in raw if n not in mine]
    if missed:
        total_missed += len(missed)
        print('%s raw=%d mine=%d missed_lines=%s' % (f, len(raw), len(mine & set(raw)), missed))
        for n in missed:
            print('   L%d: %s' % (n, lines[n-1][:120]))
print('TOTAL missed:', total_missed)