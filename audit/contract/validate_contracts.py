#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""validate_contracts.py — 审核契约校验器 v3（CONTRACT/3：语料层 + 判据层 + 耦合记录）

用法： python audit/contract/validate_contracts.py
退出码 0 = VALIDATION PASS（FAILS: 0）；1 = 有 FAIL。
WARN 不阻断（目前唯一 WARN：parents/connects 指向不存在的契约 id —— 已知 S4-accel / S6-thermo 缺契约）。
"""
import glob, json, os, re, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
data = json.load(open(os.path.join(HERE, 'contracts.json'), encoding='utf-8'))
cs = data['contracts']
fails = []
def fail(cid, msg):
    fails.append((cid, msg))

BLOCKERS = {'missing_definition','missing_formalization','missing_experiment','external_conjecture','coverage_gap','none'}
CORPUS_VOCAB = {'research_note','authority','lean_proof','hypothesis','conjecture','experiment','retraction_record'}
REGIMES = {'exact','toy','conditional','candidate','withdrawn'}
ORIGINS = {'authority','research','hypothesis','lean','conjecture','retraction','experiment'}
EDGE_TYPES = {'same_object','same_axiom_special_case','shared_intersection_model','analogy_only'}

# ---------- 旧硬规则（CONTRACT/1+2）保留 ----------
for c in cs:
    cid = c['id']; kind = c['kind']; st = c['status']
    f = c.get('falsification', {})
    if kind != 'rejected' and not f.get('condition'):
        fail(cid, '可证伪条件缺失')
    if kind in ('hypothesis','bridge','relation') and not f.get('refutable'):
        fail(cid, 'hypothesis/bridge/relation 必须 refutable=true')
    if kind == 'rejected':
        if f.get('refutable') and st != 'falsified':
            fail(cid, 'refutable 的 rejected 必须 status=falsified（被反例证伪）')
        if not f.get('refutable') and not c.get('blocker', {}).get('detail'):
            fail(cid, '不可证伪的 rejected 必须说明拒收理由')
    if st in ('blocked','open'):
        b = c.get('blocker', {})
        if b.get('kind') in (None,'none') or not b.get('discharge_path'):
            fail(cid, 'blocked/open 必须有拦截 kind+discharge_path')
    if st == 'proven':
        # 口径 2026-12-18：推导记录是主体；Lean exit 0 不再是硬门（参考面）。
        # 硬门只查推导记录的骨架：命题/假设/结论/范围/证伪 五样非空。
        ta = c.get('theorem_annotation', {})
        if not str(c.get('claim','')).strip(): fail(cid, 'proven 缺 命题 claim')
        if not (c.get('assumptions') or []): fail(cid, 'proven 缺 假设 assumptions')
        if not str(ta.get('statement','')).strip(): fail(cid, 'proven 缺 结论 statement')
        if not str((c.get('scope') or {}).get('domain','')).strip(): fail(cid, 'proven 缺 范围 scope.domain')
        if not str((c.get('falsification') or {}).get('condition','')).strip(): fail(cid, 'proven 缺 证伪条件')
    b = c.get('blocker', {})
    if b.get('kind') and b['kind'] not in BLOCKERS:
        fail(cid, '未知拦截类型 ' + str(b['kind']))
    for fc in c.get('faces', []):
        if fc.get('kind') not in ('lean','authority','experiment','falsification','definition'):
            fail(cid, '未知参考面 ' + str(fc.get('kind')))
        if fc.get('status') not in ('available','partial','missing','conjecture'):
            fail(cid, '未知面状态 ' + str(fc.get('status')))
        if fc.get('kind') == 'lean' and fc.get('status') == 'available' and fc.get('exit') != 0:
            fail(cid, 'lean available 面必须 exit=0')
        if fc.get('completable') and not fc.get('completion_path'):
            fail(cid, 'completable 面必须有 completion_path')

# ---------- CONTRACT/3：语料层 ----------
if data.get('schema') != 'CONTRACT/3':
    fail('schema', 'contracts.json schema 必须 CONTRACT/3，实为 %r' % data.get('schema'))
idset = set(c['id'] for c in cs)
for c in cs:
    cid = c['id']
    cc = c.get('corpus_class')
    if not isinstance(cc, list) or not cc:
        fail(cid, 'corpus_class 必须非空 list')
    else:
        for x in cc:
            if x not in CORPUS_VOCAB: fail(cid, 'corpus_class 词表外: ' + str(x))
    sc = c.get('scope')
    if not isinstance(sc, dict):
        fail(cid, 'scope 缺失')
    else:
        if sc.get('regime') not in REGIMES: fail(cid, 'scope.regime 非法/缺失: %r' % sc.get('regime'))
        if not str(sc.get('domain','')).strip(): fail(cid, 'scope.domain 空')
        if not str(sc.get('outside','')).strip(): fail(cid, 'scope.outside 空')
    pv = c.get('provenance')
    if not isinstance(pv, dict):
        fail(cid, 'provenance 缺失')
    else:
        og = pv.get('origins')
        if not isinstance(og, list) or not og: fail(cid, 'provenance.origins 必须非空 list')
        else:
            for x in og:
                if x not in ORIGINS: fail(cid, 'provenance.origins 词表外: ' + str(x))
        if not str(pv.get('anchor','')).strip(): fail(cid, 'provenance.anchor 空')
        ei = pv.get('evidence_indices')
        nev = len(c.get('evidence') or [])
        if not isinstance(ei, list) or not ei: fail(cid, 'provenance.evidence_indices 必须非空 list')
        else:
            for i in ei:
                if not isinstance(i, int) or i < 0 or i >= nev: fail(cid, 'provenance.evidence_indices 越界: %r (len=%d)' % (i, nev))
    cr = c.get('coupling_refs')
    if not isinstance(cr, list): fail(cid, 'coupling_refs 必须 list')

# ---------- 悬空引用（WARN，不阻断） ----------
dangling = []
for c in cs:
    for p in (c.get('parents') or []) + (c.get('connects') or []):
        if p not in idset:
            dangling.append((c['id'], p))

# ---------- 耦合记录 COUPLING/1 ----------
edges_all = {}
coupling_files = sorted(glob.glob(os.path.join(HERE, 'coupling', '*.json')))
for fp in coupling_files:
    try:
        cf = json.load(open(fp, encoding='utf-8'))
    except Exception as e:
        fail('coupling:' + os.path.basename(fp), 'JSON 读失败: %s' % e); continue
    if cf.get('schema') != 'COUPLING/1': fail('coupling:' + os.path.basename(fp), 'schema != COUPLING/1')
    chain = cf.get('chain')
    if chain not in idset: fail('coupling:' + os.path.basename(fp), 'chain 不是契约 id: %r' % chain)
    jt = cf.get('joint_theorem') or {}
    if not jt.get('name'): fail('coupling', 'joint_theorem.name 缺失')
    for e in cf.get('edges', []):
        eid = e.get('id')
        if not eid: fail('coupling', 'edge 缺 id'); continue
        if eid in edges_all: fail(eid, '耦合边 id 重复')
        edges_all[eid] = e
        a, b = e.get('from'), e.get('to')
        if a not in idset or b not in idset: fail(eid, 'from/to 不是契约 id: %r -> %r' % (a, b)); continue
        for end in (a, b):
            if next(x for x in cs if x['id'] == end)['status'] != 'proven':
                fail(eid, '端点 %s 不是 proven（判据卡不存在）' % end)
        if e.get('type') not in EDGE_TYPES: fail(eid, 'type 非法: %r' % e.get('type'))
        for k in ('shared_object','statement','boundary','falsification'):
            if not str(e.get(k,'')).strip(): fail(eid, '字段空: ' + k)
        if e.get('status') not in ('proven','blocked'): fail(eid, 'status 非法: %r' % e.get('status'))
        w = e.get('witness') or {}
        wname = w.get('name'); wfile = w.get('file')
        if not wname or not wfile: fail(eid, 'witness.name/file 缺失')
        else:
            wp = os.path.join(ROOT, wfile.replace('/', os.sep))
            if not os.path.isfile(wp): fail(eid, 'witness 文件不存在: ' + wfile)
            else:
                lines = open(wp, encoding='utf-8').read().splitlines()
                pat = re.compile(r'^\s*(?:private\s+|protected\s+|noncomputable\s+)*(?:theorem|lemma)\s+' + re.escape(wname) + r'\b')
                hits = [i + 1 for i, l in enumerate(lines) if pat.search(l)]
                if not hits: fail(eid, 'witness 定理 %s 在 %s 中未按名命中' % (wname, wfile))
                else:
                    if w.get('line') is not None and w['line'] not in hits:
                        fail(eid, 'witness.line=%r 与源行号 %r 不符' % (w.get('line'), hits))
        if w.get('exit') != 0: fail(eid, 'witness.exit 必须 0（exit 0 才算见证）')
        # 双向登记
        for end in (a, b):
            ec = next(x for x in cs if x['id'] == end)
            if eid not in (ec.get('coupling_refs') or []):
                fail(eid, '%s 的 coupling_refs 缺此边 id（未双向登记）' % end)
    # joint theorem 也要按名命中
    if jt.get('name') and jt.get('file'):
        jp = os.path.join(ROOT, jt['file'].replace('/', os.sep))
        if not os.path.isfile(jp):
            fail('coupling:' + os.path.basename(fp), 'joint_theorem 文件不存在: ' + str(jt.get('file')))
        else:
            txt = open(jp, encoding='utf-8').read()
            if not re.search(r'^\s*(?:theorem|lemma)\s+' + re.escape(jt['name']) + r'\b', txt, re.M):
                fail('coupling:' + os.path.basename(fp), 'joint_theorem %s 未按名命中' % jt['name'])

# 反向：契约 coupling_refs 里的 id 必须存在
for c in cs:
    for eid in (c.get('coupling_refs') or []):
        if eid not in edges_all:
            fail(c['id'], 'coupling_refs 指向未登记边: ' + str(eid))

# ---------- 摘要 ----------
print('schema:', data.get('schema'), '| contracts:', len(cs))
print('by_status:', dict(Counter(c['status'] for c in cs)))
print('by_kind:', dict(Counter(c['kind'] for c in cs)))
print('blockers:', dict(Counter(c['blocker']['kind'] for c in cs if c['blocker']['kind'] != 'none')))
print('corpus_layer: corpus_class=%d scope=%d provenance=%d coupling_refs_nonempty=%d' % (
    sum(1 for c in cs if c.get('corpus_class')), sum(1 for c in cs if c.get('scope')),
    sum(1 for c in cs if c.get('provenance')), sum(1 for c in cs if c.get('coupling_refs'))))
print('coupling_files=%d edges=%d' % (len(coupling_files), len(edges_all)))
if dangling:
    print('WARN dangling refs=%d: %s' % (len(dangling), ', '.join('%s->%s' % d for d in dangling)))
print('FAILS:', len(fails))
for x in fails:
    print('  ', x)
print('VALIDATION:', 'PASS' if not fails else 'FAIL')
sys.exit(0 if not fails else 1)
