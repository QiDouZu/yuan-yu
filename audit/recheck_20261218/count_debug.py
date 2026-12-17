import os, re
ROOT = r'D:\大肥鱼工作区\元语'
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
targets = {'D10_StokesAdditivity.lean':[33,55,82],'D2_Stokes.lean':[26,34,68,79],'Gate.lean':[20],'Potential.lean':[18],'SBPart.lean':[20],'Telescope.lean':[20]}
in_comment = 0; real = 0
for f, lns in targets.items():
    raw = open(os.path.join(lean_dir, f), encoding='utf-8').read()
    stripped = strip_comments(raw).splitlines()
    rawlines = raw.splitlines()
    for n in lns:
        s = stripped[n-1].strip() if n-1 < len(stripped) else ''
        tag = 'IN-COMMENT' if not s else 'REAL-CODE'
        if not s: in_comment += 1
        else: real += 1
        print('%s L%d %s | stripped=%r' % (f, n, tag, s[:80]))
print('SUMMARY in_comment=%d real=%d' % (in_comment, real))