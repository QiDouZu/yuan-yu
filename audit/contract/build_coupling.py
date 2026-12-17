#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_coupling.py — P3 把 audit/contract/coupling/*.json 的边登记回契约 coupling_refs。

规则：每条边两端契约的 coupling_refs 必须含该边 id；chain 契约（整合链本身）的 coupling_refs 也登记该链全部边 id。
重跑幂等：先清空所有 coupling_refs，再按耦合文件重建。不改 status / 证明 / scope / 其它字段。
"""
import glob, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
CJ = os.path.join(HERE, 'contracts.json')
def main():
    data = json.load(open(CJ, encoding='utf-8'))
    cs = data['contracts']; byid = {c['id']: c for c in cs}
    for c in cs: c['coupling_refs'] = []
    files = sorted(glob.glob(os.path.join(HERE, 'coupling', '*.json')))
    n = 0
    for fp in files:
        cf = json.load(open(fp, encoding='utf-8'))
        chain = cf['chain']
        for e in cf.get('edges', []):
            for end in (e['from'], e['to'], chain):
                if end in byid and e['id'] not in byid[end]['coupling_refs']:
                    byid[end]['coupling_refs'].append(e['id'])
            n += 1
    data['coupling_pilot'] = {
        'schema': 'COUPLING/1', 'date': '2026-12-18',
        'files': [os.path.relpath(fp, HERE).replace(os.sep, '/') for fp in files],
        'note': 'P3 耦合试点：int-observation chain 的边；coupling_refs 由 build_coupling.py 从 coupling/*.json 重建。',
    }
    with open(CJ, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(data, f, ensure_ascii=False, indent=1); f.write('\n')
    print('coupling files=%d edges=%d; coupling_refs_nonempty=%d' % (len(files), n, sum(1 for c in cs if c['coupling_refs'])))
if __name__ == '__main__':
    main()
