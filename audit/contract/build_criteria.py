#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_criteria.py — P2 判据层：proven 32 条 → 六件套判据卡 + 依赖图

输入： audit/contract/contracts.json (CONTRACT/3)
输出： audit/contract/criteria.json (CRITERIA/1)
       audit/contract/CRITERIA_判据卡索引_20261218.md

判据 = proven 条目 + (P 命题 / H 假设 / R 范围 / F 证伪 / L Lean 坐标 / S 来源)
- 只为 status=proven 的条目造卡；blocked/open/falsified 不造卡（不冒充）。
- L 面把 theorem_annotation.lean_file 解析成 {file, names, lines}，行号引用到源文件取定理名。
- 任一必填为空 → 报错退出 1，不写半成品。
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
DATE = '2026-12-18'
CJ = os.path.join(HERE, 'contracts.json')
OUT = os.path.join(HERE, 'criteria.json')
OUT_MD = os.path.join(HERE, 'CRITERIA_判据卡索引_20261218.md')

BRIDGE = os.path.join(ROOT, 'bridge_20261218')
LEANAUDIT = os.path.join(ROOT, 'lean_audit')
# 短名 → 真实文件
SHORT = {
    'MetaModel': 'bridge_20261218/MetaModel.lean',
    'MetaModel.lean': 'bridge_20261218/MetaModel.lean',
    'BridgeLn2.lean': 'bridge_20261218/BridgeLn2.lean',
    'BridgeAccel.lean': 'bridge_20261218/BridgeAccel.lean',
    'BridgeObserver.lean': 'bridge_20261218/BridgeObserver.lean',
    'V2': 'lean_audit/V2_ReDerivation.lean',
}

def resolve_file(tok):
    tok = tok.strip()
    if tok in SHORT: return SHORT[tok]
    if tok.endswith('.lean'):
        p = 'lean_audit/' + tok
        if os.path.isfile(os.path.join(ROOT, p)): return p
        return None
    # 无扩展名：MetaModel / MutualReference7 / V2 ...
    p = 'lean_audit/' + tok + '.lean'
    if os.path.isfile(os.path.join(ROOT, p)): return p
    return None

def theorem_name_at(relpath, lineno):
    lines = open(os.path.join(ROOT, relpath), encoding='utf-8').read().splitlines()
    if lineno < 1 or lineno > len(lines): return None
    m = re.match(r'^\s*(?:private\s+|protected\s+|noncomputable\s+)*(?:theorem|lemma|def)\s+([A-Za-z_][A-Za-z0-9_\']*)', lines[lineno - 1])
    return m.group(1) if m else None

def parse_lean_file(raw):
    """解析 theorem_annotation.lean_file（形如 'MetaModel.lean:a/b' 或 'X.lean:26 / Y:34'）。
    返回 [{file, names[], lines[], unresolved_raw[]}]，并保留原文 raw。"""
    refs = []
    cur_file = None
    for tok in [t.strip() for t in raw.split(' / ') if t.strip()]:
        # 以最后一个 ':' 之前的全部为文件名（V2:34 → V2 / 34）
        if ':' in tok:
            fn, rest = tok.rsplit(':', 1)
            cur_file = resolve_file(fn)
        else:
            rest = tok
        entry = {'file': cur_file, 'names': [], 'lines': [], 'unresolved': []}
        if cur_file is None:
            entry['unresolved'].append(tok); refs.append(entry); continue
        for piece in rest.split('/'):
            piece = piece.strip()
            if not piece: continue
            if piece.isdigit():
                ln = int(piece); entry['lines'].append(ln)
                nm = theorem_name_at(cur_file, ln)
                if nm: entry['names'].append(nm)
                else: entry['unresolved'].append('line %s (no theorem/def at line)' % piece)
            elif re.match(r'^[A-Za-z_][A-Za-z0-9_\']*$', piece):
                entry['names'].append(piece)
            else:
                entry['unresolved'].append(piece)
        refs.append(entry)
    # merge same file
    merged = {}
    for e in refs:
        if e['file'] is None:
            merged.setdefault(None, {'file': None, 'names': [], 'lines': [], 'unresolved': []})
            merged[None]['unresolved'] += e['unresolved']; continue
        m = merged.setdefault(e['file'], {'file': e['file'], 'names': [], 'lines': [], 'unresolved': []})
        for k in ('names', 'lines', 'unresolved'):
            for x in e[k]:
                if x not in m[k]: m[k].append(x)
    return list(merged.values())

def check_names(ref):
    """按名核对：每个 name 在 file 里必须命中 theorem/lemma/def（def 亦算见证声明）。"""
    if ref['file'] is None: return True, []
    txt = open(os.path.join(ROOT, ref['file']), encoding='utf-8').read()
    bad = []
    for nm in ref['names']:
        if not re.search(r'^\s*(?:private\s+|protected\s+|noncomputable\s+)*(?:theorem|lemma|def)\s+' + re.escape(nm) + r'\b', txt, re.M):
            bad.append(nm)
    return (not bad), bad

def main():
    data = json.load(open(CJ, encoding='utf-8'))
    cs = data['contracts']
    proven = [c for c in cs if c['status'] == 'proven']
    problems = []
    cards = []
    for c in proven:
        cid = c['id']; ta = c['theorem_annotation']; f = c['falsification']; pv = c['provenance']; sc = c['scope']
        # ---- 六件套非空检查 ----
        if not str(c.get('claim','')).strip(): problems.append((cid, 'P.claim 空'))
        if not str(ta.get('statement','')).strip(): problems.append((cid, 'P.statement 空'))
        if not (c.get('assumptions') or []): problems.append((cid, 'H 空'))
        for k in ('regime','domain','outside'):
            if not str(sc.get(k,'')).strip(): problems.append((cid, 'R.%s 空' % k))
        if not str(f.get('condition','')).strip(): problems.append((cid, 'F.condition 空'))
        if f.get('refutable') is not True: problems.append((cid, 'F.refutable 非 true'))
        raw = ta.get('lean_file') or ''
        if not raw.strip(): problems.append((cid, 'L.lean_file 空'))
        if ta.get('lean_exit') != 0: problems.append((cid, 'L.exit != 0'))
        if not (c.get('evidence') or []): problems.append((cid, 'S.evidence 空'))
        if not (c.get('corpus_class') or []): problems.append((cid, 'S.corpus_class 空'))
        if not (pv.get('origins') or []): problems.append((cid, 'S.origins 空'))
        if not str(pv.get('anchor','')).strip(): problems.append((cid, 'S.anchor 空'))
        # ---- L 解析 ----
        refs = parse_lean_file(raw)
        allnames = []
        for r in refs:
            ok, bad = check_names(r)
            if not ok: problems.append((cid, 'L 名称未命中: %s %s' % (r['file'], bad)))
            for nm in r['names']:
                if nm not in allnames: allnames.append(nm)
        if not allnames: problems.append((cid, 'L 无可解析定理名'))
        # ---- 卡 ----
        cards.append({
            'id': cid,
            'kind': c['kind'],
            'P': {'claim': c['claim'], 'statement': ta['statement'], 'proof_obligation': ta.get('proof_obligation','')},
            'H': list(c.get('assumptions') or []),
            'R': {'regime': sc['regime'], 'domain': sc['domain'], 'outside': sc['outside']},
            'F': {'condition': f['condition'], 'refutable': f['refutable']},
            'L': {'raw': raw, 'exit': ta.get('lean_exit'), 'refs': refs, 'theorem_names': allnames},
            'S': {'corpus_class': c['corpus_class'], 'origins': pv['origins'], 'anchor': pv['anchor'], 'evidence': c['evidence']},
            'depends_on': list(c.get('parents') or []),
            'connects': list(c.get('connects') or []),
            'coupling_refs': list(c.get('coupling_refs') or []),
        })
    if problems:
        print('FAIL: %d problems' % len(problems))
        for x in problems[:40]: print('  ', x)
        return 1
    card_ids = set(x['id'] for x in cards)
    # ---- 依赖图（仅 proven 节点之间；外部/缺失引用另列） ----
    edges = []; external = []
    for c in proven:
        for kind, arr in (('depends_on', c.get('parents') or []), ('connects', c.get('connects') or [])):
            for t in arr:
                if t in card_ids and t != c['id']:
                    edges.append({'from': c['id'], 'to': t, 'kind': kind})
                else:
                    external.append({'from': c['id'], 'to': t, 'kind': kind, 'reason': ('not_proven_or_self' if t in set(x['id'] for x in cs) else 'missing_contract')})
    # dedupe
    seen = set(); ue = []
    for e in edges:
        k = (e['from'], e['to'], e['kind'])
        if k not in seen: seen.add(k); ue.append(e)
    out = {
        'schema': 'CRITERIA/1', 'date': DATE,
        'source': 'audit/contract/contracts.json (CONTRACT/3)',
        'definition': '判据 = proven 条目 + 六件套 (P 命题 / H 假设 / R 范围 / F 证伪 / L Lean 坐标 / S 来源)',
        'total_proven': len(cards),
        'non_proven_not_carded': {'blocked': sum(1 for c in cs if c['status']=='blocked'), 'open': sum(1 for c in cs if c['status']=='open'), 'falsified': sum(1 for c in cs if c['status']=='falsified')},
        'cards': cards,
        'dependency_graph': {'nodes': sorted(card_ids), 'edges': ue, 'external_refs': external},
    }
    with open(OUT, 'w', encoding='utf-8', newline='\n') as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1); fh.write('\n')

    md = []
    md.append('# 判据卡索引（P2 · CRITERIA/1 · 2026-12-18）')
    md.append('')
    md.append('> 判据 = proven 条目 + 六件套（P 命题 / H 假设 / R 范围 / F 证伪 / L Lean 坐标 / S 来源）。由 build_criteria.py 从 contracts.json（CONTRACT/3）派生；不新增 status，不改证明。')
    md.append('')
    md.append('**proven %d 条全部成卡（%d/%d）**；blocked %d / open %d / falsified %d 不成卡（不冒充）。机读：criteria.json。' % (
        len(cards), len(cards), len(cards), out['non_proven_not_carded']['blocked'], out['non_proven_not_carded']['open'], out['non_proven_not_carded']['falsified']))
    md.append('')
    md.append('| id | P 命题（节选） | H 假设 | R regime | F 证伪（节选） | L Lean 坐标 | S 语料类 | 依赖(proven) |')
    md.append('|---|---|---|---|---|---|---|---|')
    def cut(s, n):
        s = str(s).replace('|', '／').replace('\n', ' ')
        return s if len(s) <= n else s[:n-1] + '…'
    for card in cards:
        deps = [e['to'] for e in ue if e['from'] == card['id']]
        md.append('| %s | %s | %s | %s | %s | %s → %s | %s | %s |' % (
            card['id'], cut(card['P']['claim'], 46), cut('；'.join(card['H']), 40), card['R']['regime'],
            cut(card['F']['condition'], 36), card['L']['raw'], cut(','.join(card['L']['theorem_names']), 50),
            ','.join(card['S']['corpus_class']), ','.join(deps) if deps else '—'))
    md.append('')
    md.append('## 依赖图')
    md.append('')
    md.append('- proven 节点 %d，proven→proven 边 %d（depends_on+connects 去重）。' % (len(card_ids), len(ue)))
    md.append('- 指向外部/未成卡/缺失的引用 %d 条：' % len(external))
    for e in external:
        md.append('  - %s → %s（%s，%s）' % (e['from'], e['to'], e['kind'], e['reason']))
    md.append('')
    md.append('## 洞（显式，不掩盖）')
    md.append('')
    md.append('- 悬空引用来自契约台账既有 parents/connects（S4-accel / S6-thermo 缺契约），本轮只登记不改状态。')
    md.append('- L 列中以行号给出的引用已由源文件行解析成定理名（MutualReference8/9、CouplingLift、MutualReference7、MutualReference、BridgeObserver）；V2:34 不是 Lean 文件，未解析，原样保留在 L.raw。')
    md.append('')
    with open(OUT_MD, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('\n'.join(md) + '\n')

    # 统计
    print('criteria cards=%d/%d edges=%d external_refs=%d' % (len(cards), len(proven), len(ue), len(external)))
    from collections import Counter
    print('card theorem names total=%d unique=%d' % (sum(len(x['L']['theorem_names']) for x in cards), len(set(n for x in cards for n in x['L']['theorem_names']))))
    un = [(c['id'], r['unresolved']) for c in cards for r in c['L']['refs'] if r['unresolved']]
    print('unresolved refs:', un)
    return 0

if __name__ == '__main__':
    sys.exit(main())
