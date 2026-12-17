import json, os, hashlib
WS = r'D:\大肥鱼工作区'
m = json.load(open(os.path.join(WS, '研究', '底层重建_20261216', 'frozen', 'MANIFEST.json'), encoding='utf-8'))
for it in m['items']:
    if it['file'] in ('distinction_standard_v4.json', 'float_distinction.json', 'unified_caliber.json', 'axes_reference.json'):
        p = os.path.join(WS, it['path'])
        data = open(p, 'rb').read()
        h = hashlib.sha256(data).hexdigest()
        print(it['file'], 'manifest_bytes=%s actual=%s hash_match=%s' % (it.get('bytes'), len(data), h == it['sha256']))
        alt = os.path.join(WS, '元语', 'frozen', it['file'])
        if os.path.isfile(alt):
            d2 = open(alt, 'rb').read()
            print('   元语frozen copy: bytes=%d same_as_research=%s hash=%s' % (len(d2), d2 == data, hashlib.sha256(d2).hexdigest()[:16]))