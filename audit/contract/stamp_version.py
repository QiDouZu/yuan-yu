#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""stamp_version.py — L3 判据级版本锚（VERSION/1，只追加）

用法：
  python audit/contract/stamp_version.py --version v3.0.3-framework-R-L2 --note "层 R 引用记录 + L2 推理谱系 + S2-proj 补证"

每条锚：version, time(UTC), actor, note, artifacts{相对路径: sha256}, counts(契约/判据/耦合/引用原子)。
哈希为文件字节 sha256（= sha256sum.txt 同口径）。只追加、不改旧条目；不改任何契约 status。
"""
import argparse, datetime, hashlib, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
LEDGER = os.path.join(HERE, 'version_ledger.json')
ARTIFACTS = ['audit/contract/contracts.json', 'audit/contract/criteria.json', 'audit/contract/framework.json',
             'audit/contract/lean_shape_index.json', 'audit/contract/references.json', 'audit/contract/reasoning.json', 'audit/contract/explanations.json', 'audit/contract/experiment_registry.json', 'audit/contract/authority_registry.json', 'audit/contract/redrill_tickets.json', 'audit/contract/redrill_ticket_actions.json', 'audit/contract/coupling_candidates.json',
             'audit/contract/corpus_annotations_v3.json', 'bridge_20261218/logs/MetaModel.lean.log']

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--version', required=True)
    ap.add_argument('--note', default='')
    ap.add_argument('--actor', default='阿深 (DSH agent)')
    a = ap.parse_args()
    ledger = {'schema': 'VERSION/1', 'note': '判据级版本锚：每次入框架/重蒸馏/重建在此追加一条；只追加不改旧条目。哈希=文件字节 sha256。', 'entries': []}
    if os.path.exists(LEDGER):
        ledger = json.load(open(LEDGER, encoding='utf-8'))
    if any(e['version'] == a.version for e in ledger['entries']):
        print('version already exists: ' + a.version); return 1
    arts = {}
    for rel in ARTIFACTS:
        p = os.path.join(ROOT, rel.replace('/', os.sep))
        if os.path.isfile(p): arts[rel] = hashlib.sha256(open(p, 'rb').read()).hexdigest()
    # coupling files
    cdir = os.path.join(HERE, 'coupling')
    if os.path.isdir(cdir):
        for fn in sorted(os.listdir(cdir)):
            if fn.endswith('.json'):
                rel = 'audit/contract/coupling/' + fn
                arts[rel] = hashlib.sha256(open(os.path.join(cdir, fn), 'rb').read()).hexdigest()
    contracts = json.load(open(os.path.join(HERE, 'contracts.json'), encoding='utf-8'))['contracts']
    crit = json.load(open(os.path.join(HERE, 'criteria.json'), encoding='utf-8'))
    rf = json.load(open(os.path.join(HERE, 'references.json'), encoding='utf-8'))
    counts = {'contracts': len(contracts), 'proven': sum(1 for c in contracts if c['status'] == 'proven'),
              'criteria_cards': len(crit['cards']), 'refs': rf['totals']['evidence_strings'],
              'ref_atoms': rf['totals']['atoms_resolved']}
    ent = {'version': a.version, 'time': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
           'actor': a.actor, 'note': a.note, 'counts': counts, 'artifacts': arts}
    ledger['entries'].append(ent)
    with open(LEDGER, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(ledger, f, ensure_ascii=False, indent=1); f.write('\n')
    print('stamped %s at %s | counts=%s | artifacts=%d' % (a.version, ent['time'], counts, len(arts)))
    return 0

if __name__ == '__main__':
    sys.exit(main())
