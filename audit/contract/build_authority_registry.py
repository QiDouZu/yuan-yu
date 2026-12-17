#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_authority_registry.py — L4（authority 面）：把 SOURCES_证据索引里的权威来源登记成可查注册表

来源：bridge_20261218/SOURCES_证据索引_20261218.md 的表格行（| 名 | URL | 级别 | 坐标 |）。
输出：audit/contract/authority_registry.json（AUTHORITY/1）
每条：id(AUTH-nn), name, urls[], level, coords, section, match_keys[],
      local_anchor{file, sha256}           —— 本地这份 SOURCES 文件的 sha256（可校验）
      original_sha256: null, sha256_status: "not_local_unverified"  —— 原文文件不在本地，不能声称校验过原件
诚实边界：本轮只做「注册 + URL + 本地索引文件 sha 锚 + 引用覆盖率」；
          原文 sha256 无法给（本地无原文副本，网络抓取不可靠），显式为 null。
"""
import hashlib, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, 'bridge_20261218', 'SOURCES_证据索引_20261218.md')
OUT = os.path.join(HERE, 'authority_registry.json')
EXTRA_KEYS = {
    'Nielsen-Chuang': ['N&C', 'Nielsen'],
    'Feynman-Gell-Mann 1958': ['F-G', 'Feynman'],
    'Lorentz 不变性实验证据': ['Mattingly'],
    'Kuramoto（经 Strogatz 2000）': ['Kuramoto', 'Strogatz'],
    'Landauer（经 Bennett 2003）': ['Landauer', 'Bennett'],
    'Unruh（经 Crispino 2008）': ['Unruh', 'Crispino'],
    'RT 2006': ['RT', 'Ryu-Takayanagi'],
    'ER=EPR 2013': ['ER=EPR'],
    'Carroll GR 讲义': ['Carroll'],
    'Bourbaki Ch.4-6/Orlik-Terao': ['Bourbaki', 'Orlik-Terao'],
    'Arnold Functional Analysis': ['Arnold'],
    'Archimedes 割圆术': ['Archimedes'],
}

def main():
    lines = open(SRC, encoding='utf-8').read().splitlines()
    local_sha = hashlib.sha256(open(SRC, 'rb').read()).hexdigest()
    rows = []; section = ''
    for ln in lines:
        if ln.startswith('## '):
            section = ln[3:].strip()
        if not ln.startswith('|') or 'http' not in ln: continue
        cells = [c.strip() for c in ln.strip().strip('|').split('|')]
        if len(cells) < 4: continue
        name, src, level, note = cells[0], cells[1], cells[2], cells[3]
        if name in ('权威',) or name.startswith('---'): continue
        urls = re.findall(r'https?://[^\s|)>]+', src + ' ' + note)
        keys = EXTRA_KEYS.get(name)
        if keys is None:
            keys = [w for w in re.findall(r"[A-Za-z][A-Za-z0-9\-]+", name) if w.lower() not in ('gr','sr','of','the')]
        rows.append({'id': 'AUTH-%02d' % (len(rows) + 1), 'name': name, 'urls': urls, 'level': level,
                     'coords': note, 'section': section, 'match_keys': keys})
    for r in rows:
        r['local_anchor'] = {'file': 'bridge_20261218/SOURCES_证据索引_20261218.md', 'sha256': local_sha}
        r['original_sha256'] = None
        r['sha256_status'] = 'not_local_unverified'
    out = {'schema': 'AUTHORITY/1', 'date': '2026-12-18',
           'note': 'L4 authority 面注册表：来源=SOURCES 证据索引表格；每条含 URL/级别/坐标/match_keys；local_anchor=本地 SOURCES 文件 sha256；original_sha256=null（原文不在本地，未校验原件）。',
           'count': len(rows), 'entries': rows}
    with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(out, f, ensure_ascii=False, indent=1); f.write('\n')
    # coverage over references.json authority-flagged refs
    refs = json.load(open(os.path.join(HERE, 'references.json'), encoding='utf-8'))['refs']
    auth_refs = [r for r in refs if 'authority' in r.get('kinds', [])]
    keyset = []
    for e in rows:
        for k in e['match_keys']: keyset.append((k.lower(), e['id']))
    matched = {}; unmatched = []
    for r in auth_refs:
        hit = sorted({eid for k, eid in keyset if k and k in r['text'].lower()})
        if hit: matched[r['ref_id']] = hit
        else: unmatched.append(r['ref_id'] + ' :: ' + r['text'][:80])
    print('authority entries=%d | authority refs=%d matched=%d unmatched=%d' % (len(rows), len(auth_refs), len(matched), len(unmatched)))
    print('unmatched sample:', unmatched[:12])
    # store coverage into a sidecar summary file
    cov = {'schema': 'AUTHORITY_COVERAGE/1', 'date': '2026-12-18', 'registry': 'audit/contract/authority_registry.json',
           'authority_refs': len(auth_refs), 'matched_refs': len(matched), 'unmatched_refs': unmatched,
           'matched': matched, 'local_index_sha256': local_sha}
    with open(os.path.join(HERE, 'authority_coverage.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(cov, f, ensure_ascii=False, indent=1); f.write('\n')
    return 0

if __name__ == '__main__':
    sys.exit(main())
