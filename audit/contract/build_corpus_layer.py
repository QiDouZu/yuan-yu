#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_corpus_layer.py — P1 语料层合并器（CONTRACT/2 → CONTRACT/3）

做三件事：
  1. 读 audit/contract/contracts.json（CONTRACT/2）+ corpus_annotations_v3.json（人工标注）；
  2. 给每条契约加四个字段：corpus_class / scope / provenance / coupling_refs；
  3. 写回 contracts.json（schema=CONTRACT/3），并生成覆盖矩阵：
       audit/contract/COVERAGE_语料层覆盖矩阵_20261218.json
       audit/contract/COVERAGE_语料层覆盖矩阵_20261218.md

约束：不改 status / theorem_annotation / blocker / falsification / evidence / parents / connects。
      不改 Lean 源，不改 frozen。
用法： python audit/contract/build_corpus_layer.py
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
CJ = os.path.join(HERE, 'contracts.json')
AJ = os.path.join(HERE, 'corpus_annotations_v3.json')
DATE = '2026-12-18'

def load(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)

def main():
    data = load(CJ)
    ann = load(AJ)
    annotations = ann['annotations']
    contracts = data['contracts']
    ids = [c['id'] for c in contracts]
    missing = [i for i in ids if i not in annotations]
    extra = [i for i in annotations if i not in ids]
    if missing or extra:
        print('annotation mismatch missing=%s extra=%s' % (missing, extra)); sys.exit(1)

    vocab = set(ann['vocabularies']['corpus_class'].keys())
    regimes = set(ann['vocabularies']['scope_regime'].keys())
    origins_vocab = set(ann['vocabularies']['provenance_origins'])

    for c in contracts:
        a = annotations[c['id']]
        ev = c.get('evidence') or []
        assert ev, 'evidence empty: ' + c['id']
        cc = list(a['corpus_class'])
        assert cc and all(x in vocab for x in cc), (c['id'], cc)
        sc = dict(a['scope'])
        assert sc['regime'] in regimes and sc['domain'].strip() and sc['outside'].strip(), c['id']
        og = list(a['origins'])
        assert og and all(x in origins_vocab for x in og), c['id']
        c['corpus_class'] = cc
        c['scope'] = sc
        c['provenance'] = {
            'origins': og,
            'anchor': ev[0],
            'evidence_indices': list(range(len(ev))),
            'note': 'anchor=evidence[0]；evidence_indices 指向本契约 evidence[] 的下标（全部为据）。',
        }
        if not isinstance(c.get('coupling_refs'), list):
            c['coupling_refs'] = []

    data['schema'] = 'CONTRACT/3'
    data['corpus_layer'] = {
        'version': 'CORPUS-ANNOT/1',
        'date': DATE,
        'annotation_file': 'audit/contract/corpus_annotations_v3.json',
        'fields': {
            'corpus_class': '语料类（可多值，受控词表见 annotations.vocabularies.corpus_class）',
            'scope': '{regime, domain, outside}：使用范围（在什么对象/假设内成立、不在什么范围）',
            'provenance': '{origins, anchor, evidence_indices}：来源（origin 类目 + 首要坐标 + 证据下标）',
            'coupling_refs': '耦合边 id 列表（指向 audit/contract/coupling/*.json 的 edges[].id；未登记 = []）',
        },
        'discipline': 'P1 纯登记：不改 status / theorem_annotation / blocker / falsification / evidence / parents / connects；不改 Lean 源。',
    }

    with open(CJ, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write('\n')

    rows = []
    for c in contracts:
        prov = c['provenance']
        rows.append({
            'id': c['id'], 'kind': c['kind'], 'status': c['status'], 'blocker': c['blocker']['kind'],
            'corpus_class': c['corpus_class'], 'regime': c['scope']['regime'],
            'domain': c['scope']['domain'], 'outside': c['scope']['outside'],
            'origins': prov['origins'], 'anchor': prov['anchor'],
            'n_evidence': len(c['evidence']), 'coupling_refs': c['coupling_refs'],
        })
    counts = {}
    for r in rows:
        for k in r['corpus_class']:
            counts[k] = counts.get(k, 0) + 1
    reg = {}
    for r in rows:
        reg[r['regime']] = reg.get(r['regime'], 0) + 1
    dangling = []
    idset = set(ids)
    for c in contracts:
        for p in (c.get('parents') or []) + (c.get('connects') or []):
            if p not in idset:
                dangling.append({'from': c['id'], 'to': p})
    matrix = {
        'schema': 'COVERAGE/1', 'date': DATE, 'total': len(rows),
        'filled': {'corpus_class': sum(1 for r in rows if r['corpus_class']),
                   'scope': sum(1 for r in rows if r['domain'] and r['outside']),
                   'provenance': sum(1 for r in rows if r['anchor']),
                   'coupling_refs_nonempty': sum(1 for r in rows if r['coupling_refs'])},
        'by_corpus_class': counts, 'by_regime': reg,
        'rows': rows, 'dangling_references': dangling,
        'gaps': (['悬空引用：%d 条，见 dangling_references；P1 不改状态，只显式登记。' % len(dangling)] if dangling else []) + [
            'coupling_refs 为空 = 未登记耦合边（不是 missing）；P3 试点只登记了 INT-observation-theory 链相关的边。',
        ],
    }
    with open(os.path.join(HERE, 'COVERAGE_语料层覆盖矩阵_20261218.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(matrix, f, ensure_ascii=False, indent=1); f.write('\n')

    md = []
    md.append('# 语料层覆盖矩阵（P1 · CONTRACT/3 · 2026-12-18）')
    md.append('')
    md.append('> 由 audit/contract/build_corpus_layer.py 从 contracts.json 生成；标注源 corpus_annotations_v3.json（人工，据每条契约现有文本）。P1 纯登记：不改 status / 证明 / 拦截 / 证伪条件 / evidence。')
    md.append('')
    md.append('## 覆盖率（机器统计）')
    md.append('')
    md.append('| 字段 | 已填 / 总数 |')
    md.append('|---|---|')
    md.append('| corpus_class（语料类） | %d / %d |' % (matrix['filled']['corpus_class'], len(rows)))
    md.append('| scope（使用范围：domain+outside+regime） | %d / %d |' % (matrix['filled']['scope'], len(rows)))
    md.append('| provenance（来源：origins+anchor+indices） | %d / %d |' % (matrix['filled']['provenance'], len(rows)))
    md.append('| coupling_refs（非空=已登记耦合边） | %d / %d |' % (matrix['filled']['coupling_refs_nonempty'], len(rows)))
    md.append('')
    md.append('语料类分布：' + '，'.join('%s=%d' % (k, v) for k, v in sorted(counts.items(), key=lambda x: -x[1])))
    md.append('')
    md.append('范围 regime 分布：' + '，'.join('%s=%d' % (k, v) for k, v in sorted(reg.items(), key=lambda x: -x[1])))
    md.append('')
    md.append('## %d 条逐条覆盖' % len(rows))
    md.append('')
    md.append('| id | kind | status | blocker | corpus_class | regime | scope.domain（节选） | origins | coupling_refs |')
    md.append('|---|---|---|---|---|---|---|---|---|')
    for r in rows:
        dom = r['domain'].replace('|', '／')
        if len(dom) > 46: dom = dom[:44] + '…'
        md.append('| %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (
            r['id'], r['kind'], r['status'], r['blocker'], ', '.join(r['corpus_class']), r['regime'], dom,
            ', '.join(r['origins']), ', '.join(r['coupling_refs']) if r['coupling_refs'] else '—'))
    md.append('')
    md.append('## 缺口（显式登记，不硬填）')
    md.append('')
    for i, g in enumerate(matrix['gaps'], 1):
        md.append('%d. %s' % (i, g))
    md.append('')
    if dangling:
        md.append('悬空引用明细：')
        md.append('')
        md.append('| from | → missing |')
        md.append('|---|---|')
        for d in dangling:
            md.append('| %s | %s |' % (d['from'], d['to']))
        md.append('')
    md.append('## 词表')
    md.append('')
    for k, v in ann['vocabularies']['corpus_class'].items():
        md.append('- %s：%s' % (k, v))
    md.append('')
    for k, v in ann['vocabularies']['scope_regime'].items():
        md.append('- %s：%s' % (k, v))
    md.append('')
    with open(os.path.join(HERE, 'COVERAGE_语料层覆盖矩阵_20261218.md'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(md) + '\n')

    print('contracts=%d filled: corpus_class=%d scope=%d provenance=%d coupling_refs=%d' % (
        len(rows), matrix['filled']['corpus_class'], matrix['filled']['scope'],
        matrix['filled']['provenance'], matrix['filled']['coupling_refs_nonempty']))
    print('dangling refs=%d: %s' % (len(dangling), ', '.join('%s->%s' % (d['from'], d['to']) for d in dangling)))
    return 0

if __name__ == '__main__':
    sys.exit(main())
