import json, os, re
ROOT = r'D:\大肥鱼工作区\元语'
OUT = os.path.join(ROOT, 'audit', 'recheck_20261218')
lean_dir = os.path.join(ROOT, 'lean_audit')
def strip_comments(text):
    out = []; i = 0; depth = 0; n = len(text)
    while i < n:
        if depth == 0 and text.startswith('--', i):
            j = text.find('\n', i)
            if j == -1: j = n
            out.append(' ' * (j - i)); i = j
        elif text.startswith('/-', i):
            depth += 1; out.append('  '); i += 2
        elif depth > 0 and text.startswith('-/', i):
            depth -= 1; out.append('  '); i += 2
        else:
            c = text[i]
            if depth > 0 and c != '\n': out.append(' ')
            else: out.append(c)
            i += 1
    return ''.join(out)
decl = re.compile(r'^(theorem|example|def|noncomputable def|lemma|abbrev|instance)\b')
entries = []
for f in sorted(os.listdir(lean_dir)):
    if not f.endswith('.lean'): continue
    raw = open(os.path.join(lean_dir, f), encoding='utf-8').read()
    lines = strip_comments(raw).splitlines()
    decl_idx = [i for i, l in enumerate(lines) if decl.match(l)]
    for k, i in enumerate(decl_idx):
        nxt = decl_idx[k+1] if k+1 < len(decl_idx) else len(lines)
        j = i
        while j < nxt and ':=' not in lines[j] and not lines[j].lstrip().startswith('|'): j += 1
        stmt = '\n'.join(lines[i:j+1 if j < nxt else j]).rstrip()
        name_m = re.match(r'^(?:noncomputable\s+)?(?:theorem|example|def|lemma|abbrev|instance)\s+([^\s(:{]+)', lines[i])
        name = name_m.group(1) if name_m else '(anon)'
        entries.append({'file': f, 'line': i+1, 'kind': decl.match(lines[i]).group(1), 'name': name, 'statement': stmt})
thms = [e for e in entries if e['kind'] == 'theorem']
stripped_count = sum(len(re.findall(r'^theorem\s', strip_comments(open(os.path.join(lean_dir, f), encoding='utf-8').read()), re.M)) for f in os.listdir(lean_dir) if f.endswith('.lean'))
raw_count = sum(len(re.findall(r'^theorem\s', open(os.path.join(lean_dir, f), encoding='utf-8').read(), re.M)) for f in os.listdir(lean_dir) if f.endswith('.lean'))
with open(os.path.join(OUT, 'theorem_statements.json'), 'w', encoding='utf-8') as fh:
    json.dump({'total_theorems': len(thms), 'stripped_regex_count': stripped_count, 'raw_regex_count': raw_count, 'total_decls': len(entries), 'entries': entries}, fh, ensure_ascii=False, indent=1)
print('extracted=%d stripped_regex=%d raw_regex=%d' % (len(thms), stripped_count, raw_count))