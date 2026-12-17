import difflib, os
WS = r'D:\大肥鱼工作区'
pairs = ['unified_caliber.json', 'axes_reference.json', 'float_distinction.json']
out = []
for f in pairs:
    a = open(os.path.join(WS, '研究', '底层重建_20261216', 'frozen', f), encoding='utf-8').read().splitlines()
    b = open(os.path.join(WS, '元语', 'frozen', f), encoding='utf-8').read().splitlines()
    d = list(difflib.unified_diff(a, b, fromfile='研究sealed/' + f, tofile='元语frozen/' + f, lineterm='', n=1))
    out.append('\n'.join(d))
    print('=== %s: sealed_lines=%d yuanyu_lines=%d diff_lines=%d' % (f, len(a), len(b), len(d)))
txt = '\n\n'.join(out)
open(os.path.join(WS, '元语', 'audit', 'recheck_20261218', 'frozen_copy_diff.txt'), 'w', encoding='utf-8').write(txt)
print(txt[:6000])