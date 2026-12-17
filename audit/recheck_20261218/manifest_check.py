import json, os, hashlib
WS = r'D:\大肥鱼工作区'
m = json.load(open(os.path.join(WS, '研究', '底层重建_20261216', 'frozen', 'MANIFEST.json'), encoding='utf-8'))
ok = 0; bad = []
for it in m['items']:
    rel = it.get('path') or it['file']
    p = os.path.join(WS, rel)
    if not os.path.isfile(p):
        bad.append((it['file'], 'MISSING', rel)); continue
    data = open(p, 'rb').read()
    h = hashlib.sha256(data).hexdigest()
    if h == it.get('sha256') and len(data) == it.get('bytes', len(data)):
        ok += 1
    else:
        bad.append((it['file'], 'HASH-MISMATCH' if h != it.get('sha256') else 'BYTES-MISMATCH', rel))
print('MANIFEST %d/%d OK' % (ok, len(m['items'])))
for b in bad: print('BAD', b)