#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""validate_experiment.py — 校验 EXPERIMENT/1 + contracts 的 experiment faces"""
import hashlib, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))

def main():
    fails = []
    er = json.load(open(os.path.join(HERE, 'experiment_registry.json'), encoding='utf-8'))
    data = json.load(open(os.path.join(HERE, 'contracts.json'), encoding='utf-8'))
    byid = {c['id']: c for c in data['contracts']}
    raw = open(os.path.join(ROOT, 'audit', 'nl_test_numeric.json'), 'rb').read()
    sha = hashlib.sha256(raw).hexdigest()
    if er.get('schema') != 'EXPERIMENT/1': fails.append('schema')
    if er.get('source_sha256') != sha: fails.append('source_sha256 不符')
    if er.get('count') != len(er.get('entries', [])): fails.append('count 不符')
    for e in er.get('entries', []):
        if e.get('is_proof') is not False: fails.append(e['id'] + ' is_proof 应为 false')
        if not e.get('claim') or not e.get('method') or not e.get('verdict'): fails.append(e['id'] + ' 字段空')
        if e.get('source_sha256') != sha: fails.append(e['id'] + ' sha 不符')
        for cid in e.get('contract_refs', []):
            c = byid.get(cid)
            if not c: fails.append(e['id'] + ' 指向不存在的契约 ' + cid); continue
            ok = any(f.get('kind') == 'experiment' and f.get('artifact') == e['artifact'] for f in c.get('faces', []))
            if not ok: fails.append(e['id'] + ' 的 experiment face 未挂到 ' + cid)
    nf = sum(1 for c in data['contracts'] if any(f.get('kind') == 'experiment' for f in c.get('faces', [])))
    print('experiment entries=%d; contracts with experiment face=%d' % (len(er.get('entries', [])), nf))
    print('FAILS:', len(fails))
    for f in fails[:20]: print('  ', f)
    print('EXPERIMENT VALIDATION:', 'PASS' if not fails else 'FAIL')
    return 0 if not fails else 1

if __name__ == '__main__':
    sys.exit(main())
