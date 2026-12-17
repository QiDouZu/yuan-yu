#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""validate_authorities.py — 校验 AUTHORITY/1 注册表 + AUTHORITY_COVERAGE/1"""
import hashlib, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))

def main():
    fails = []
    reg = json.load(open(os.path.join(HERE, 'authority_registry.json'), encoding='utf-8'))
    cov = json.load(open(os.path.join(HERE, 'authority_coverage.json'), encoding='utf-8'))
    if reg.get('schema') != 'AUTHORITY/1': fails.append('schema')
    entries = reg.get('entries', [])
    if reg.get('count') != len(entries): fails.append('count 不一致')
    ids = [e['id'] for e in entries]
    if len(ids) != len(set(ids)): fails.append('id 重复')
    sc = os.path.join(ROOT, 'bridge_20261218', 'SOURCES_证据索引_20261218.md')
    sha = hashlib.sha256(open(sc, 'rb').read()).hexdigest()
    for e in entries:
        if not e.get('name'): fails.append(e.get('id', '?') + ' name 空')
        if not e.get('urls') and e.get('url_status') != 'missing': fails.append(e.get('id', '?') + ' 无 URL 且非 missing')
        for u in e.get('urls', []):
            if not u.startswith('http'): fails.append(e['id'] + ' URL 非 http')
        if not e.get('urls') and not e.get('match_keys'): fails.append(e['id'] + ' 无 url 又无 match_keys')
        if e.get('local_anchor', {}).get('sha256') != sha: fails.append(e['id'] + ' local_anchor sha 不符')
        if e.get('original_sha256') is not None: fails.append(e['id'] + ' original_sha256 应为 null（未校验原件）')
        if e.get('sha256_status') != 'not_local_unverified': fails.append(e['id'] + ' sha256_status')
    if cov.get('local_index_sha256') != sha: fails.append('coverage local_index_sha256 不符')
    print('authority entries=%d | authority_refs=%d matched=%d unmatched=%d' % (len(entries), cov.get('authority_refs', 0), cov.get('matched_refs', 0), len(cov.get('unmatched_refs', []))))
    print('FAILS:', len(fails))
    for f in fails[:20]: print('  ', f)
    print('AUTHORITY VALIDATION:', 'PASS' if not fails else 'FAIL')
    return 0 if not fails else 1

if __name__ == '__main__':
    sys.exit(main())
