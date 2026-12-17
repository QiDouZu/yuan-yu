#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""语料审计算法 v2：在 v1 的元数据门之上，加真正的语料审计算法（去重/近重复/标签一致性/置信度/污染/溯源/覆盖）。
输出到 transparent_student/out_v2/；训练只读审计通过的 accepted_train。
"""
import json, os, sys, math, hashlib
import numpy as np
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import run_pipeline as rp
OUT = os.path.join(HERE, 'out_v2'); os.makedirs(OUT, exist_ok=True)
SEED = 20261218 + 7
EPS_NEAR = 0.005      # 近重复网格边长
TAU_MARGIN = 0.25     # 教师 softmax 置信边际阈值（低于则隔离）

def logits(X):
    X = np.asarray(X, float); h = np.tanh(X @ rp._W1 + rp._b1)
    return h @ rp._W2 + rp._b2
def softmax(Z):
    Z = Z - Z.max(axis=1, keepdims=True); E = np.exp(Z); return E / E.sum(axis=1, keepdims=True)
def teacher_all(X):
    L = logits(X); P = softmax(L); lab = P.argmax(axis=1); s = np.sort(P, axis=1)
    return lab, (s[:,-1]-s[:,-2])
def prov_sha(rid, x, lab):
    return hashlib.sha256(('%s|%.8f,%.8f,%.8f|%d' % (rid, x[0], x[1], x[2], lab)).encode()).hexdigest()
def mk(rid, x, lab):
    x = [float(v) for v in x]; k = rp.stratum_of(x)
    return {'id': rid, 'kind': 'teacher_query', 'input': {'x1': round(x[0],8), 'x2': round(x[1],8), 'x3': round(x[2],8)},
            'teacher_output': {'label': int(lab)}, 'assumptions': list(rp.ASSUMPTIONS),
            'scope': {'stratum': k, 'box': rp.box_of_stratum(k), 'domain': '[-1,1]^3'},
            'falsification': {'condition': rp.FALSIFY, 'refutable': True},
            'evidence': {'source': 'synthetic blackbox query', 'teacher_version': rp.TEACHER_VERSION, 'query_log_sha256': prov_sha(rid, x, int(lab))},
            'audit': {'form': 'post-hoc-audit', 'version': 'v1'}}
def cellkey(x, eps):
    return tuple(int(math.floor((float(v) + 1.0) / eps)) for v in x)
def xof(r): return [r['input']['x1'], r['input']['x2'], r['input']['x3']]

def build_candidates():
    rng = np.random.default_rng(SEED)
    n_tr, n_he = 3200, 1200
    Xtr = rng.uniform(-1, 1, (n_tr, 3)); Xhe = rng.uniform(-1, 1, (n_he, 3))
    Ltr, Mtr = teacher_all(Xtr); Lhe, Mhe = teacher_all(Xhe)
    train = [mk('AUD-TR-%06d' % i, Xtr[i], Ltr[i]) for i in range(n_tr)]
    # 注入 1：精确重复 100
    for i in range(100):
        j = int(rng.integers(0, n_tr)); r = json.loads(json.dumps(train[j])); r['id'] = 'AUD-TR-D%04d' % i
        r['evidence']['query_log_sha256'] = prov_sha(r['id'], xof(r), r['teacher_output']['label']); train.append(r)
    # 注入 2：近重复 100（扰动 5e-5）
    for i in range(100):
        j = int(rng.integers(0, n_tr)); x = np.clip(Xtr[j] + rng.normal(0, 5e-5, 3), -1, 1)
        lab = int(teacher_all(x[None,:])[0][0]); train.append(mk('AUD-TR-N%04d' % i, x, lab))
    # 注入 3：标签噪声 60（与教师重新查询不一致）
    noise_idx = rng.choice(n_tr, size=60, replace=False)
    for j in [int(v) for v in noise_idx]:
        r = train[j]; r['teacher_output']['label'] = (r['teacher_output']['label'] + 1) % 4
        r['evidence']['query_log_sha256'] = prov_sha(r['id'], xof(r), r['teacher_output']['label'])
    # 注入 4：留出污染 40（复制训练点当留出）
    hold = [mk('AUD-HE-%06d' % i, Xhe[i], Lhe[i]) for i in range(n_he)]
    for i in range(40):
        j = int(rng.integers(0, n_tr)); hold.append(mk('AUD-HE-%06d' % (n_he + i), Xtr[j], int(Ltr[j])))
    # 注入 5：未标注 raw 100（元数据门应拦）
    kinds = ['missing_scope', 'missing_falsification', 'not_refutable', 'missing_source', 'missing_assumptions']
    raw = []
    for i in range(100):
        b = json.loads(json.dumps(train[i])); b['id'] = 'RAW-%06d' % i; k = kinds[i % 5]
        if k == 'missing_scope': b.pop('scope', None)
        elif k == 'missing_falsification': b['falsification']['condition'] = ''
        elif k == 'not_refutable': b['falsification']['refutable'] = False
        elif k == 'missing_source': b['evidence']['source'] = ''
        elif k == 'missing_assumptions': b['assumptions'] = []
        raw.append(b)
    return train, hold, raw, Mtr, Mhe

def audit():
    train, hold, raw, Mtr, Mhe = build_candidates()
    allr = train + hold + raw
    print('margin quantiles (train base):', {q: round(float(np.quantile(Mtr, q)), 3) for q in (0.01,0.05,0.1,0.25,0.5)})
    report = {'algorithms': ['schema_gate', 'provenance_sha256', 'teacher_reequery_label_consistency', 'exact_dedup', 'near_dup_grid_%.4f' % EPS_NEAR, 'teacher_confidence_margin_%.2f' % TAU_MARGIN, 'holdout_train_contamination', 'coverage_report'], 'eps_near': EPS_NEAR, 'tau_margin': TAU_MARGIN}
    seen = 0; schema_rej = 0; reasons = {}; rejected = []
    train_cells = {}; hold_cells = {}; hold_cell_any = {}
    all_train_exact = set(); all_train_cells = set()
    acc_train = []; acc_hold = []
    tr_seen = 0; he_seen = 0
    for r in allr:
        seen += 1
        rs = rp.validate_record(r)
        if rs:
            schema_rej += 1; rejected.append({'id': r.get('id'), 'reasons': rs}); [reasons.__setitem__(('schema:' + x), reasons.get(('schema:' + x), 0) + 1) for x in rs]; continue
        x = xof(r); lab = r['teacher_output']['label']; is_hold = r['id'].startswith('AUD-HE-')
        # 溯源校验
        if r['evidence'].get('query_log_sha256') != prov_sha(r['id'], x, lab) or r['evidence'].get('teacher_version') != rp.TEACHER_VERSION:
            rs.append('provenance_mismatch')
        # 教师重查标签一致性
        tl = int(teacher_all(np.array(x)[None,:])[0][0])
        if tl != lab: rs.append('teacher_reequery_label_mismatch')
        # 教师置信度（softmax 边际）
        P = softmax(logits(np.array(x)[None,:])); m = float(np.sort(P[0])[-1] - np.sort(P[0])[-2])
        if m < TAU_MARGIN: rs.append('low_confidence_margin')
        ck = cellkey(x, EPS_NEAR)
        key_exact = tuple(round(v, 6) for v in x)
        if not is_hold:
            if key_exact in all_train_exact: rs.append('exact_duplicate')
            elif ck in all_train_cells: rs.append('near_duplicate_same_grid_cell')
            all_train_exact.add(key_exact); all_train_cells.add(ck)
        else:
            if key_exact in all_train_exact or ck in all_train_cells: rs.append('holdout_train_contamination')
        if rs:
            rejected.append({'id': r['id'], 'reasons': rs}); [reasons.__setitem__(x, reasons.get(x, 0) + 1) for x in rs]; continue
        # 通过全部算法
        if not is_hold:
            acc_train.append(r); tr_seen += 1
        else:
            acc_hold.append(r); he_seen += 1
    # 记录训练集 exact keys 供下一次（仅本函数一次调用即可；这里确保顺序：train 先于 hold）
    # 实际顺序：train 全部先处理，因此 _train_exact 需在训练通过时填充
    report.update({'seen': seen, 'schema_rejected': schema_rej, 'reason_hist': reasons, 'accepted_train': len(acc_train), 'accepted_holdout': len(acc_hold), 'rejected_total': len(rejected)})
    # 覆盖报告
    def stat(rs):
        st = {}; cl = {}
        for r in rs:
            st[str(r['scope']['stratum'])] = st.get(str(r['scope']['stratum']), 0) + 1
            cl[int(r['teacher_output']['label'])] = cl.get(int(r['teacher_output']['label']), 0) + 1
        return {'by_stratum': st, 'by_label': cl}
    report['coverage'] = {'train': stat(acc_train), 'holdout': stat(acc_hold)}
    json.dump(report, open(os.path.join(OUT, 'audit_report.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(os.path.join(OUT, 'accepted_train.jsonl'), 'w', encoding='utf-8', newline='\n') as f:
        for r in acc_train: f.write(json.dumps(r, ensure_ascii=False) + '\n')
    with open(os.path.join(OUT, 'accepted_holdout.jsonl'), 'w', encoding='utf-8', newline='\n') as f:
        for r in acc_hold: f.write(json.dumps(r, ensure_ascii=False) + '\n')
    with open(os.path.join(OUT, 'rejected.jsonl'), 'w', encoding='utf-8', newline='\n') as f:
        for r in rejected: f.write(json.dumps(r, ensure_ascii=False) + '\n')
    print('AUDIT seen=%d schema_rejected=%d acc_train=%d acc_holdout=%d rejected_total=%d' % (seen, schema_rej, len(acc_train), len(acc_hold), len(rejected)))
    print('reasons:', json.dumps(reasons, ensure_ascii=False, indent=0))
    print('coverage:', json.dumps(report['coverage'], ensure_ascii=False))
    return acc_train, acc_hold

if __name__ == '__main__':
    audit()