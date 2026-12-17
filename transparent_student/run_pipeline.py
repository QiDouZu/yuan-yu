#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""透明学生流水线（toy）：黑箱教师 → 审计查询语料 → 强制拦截门 → 蒸馏透明学生（可读决策树）→ 留出保真 + 逐条追踪。
用法：python run_pipeline.py all
合成黑箱教师 = 固定随机权重 MLP(3-16-4, tanh)，只以查询接口返回标签。
"""
import argparse, hashlib, json, os, sys
import numpy as np
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
GATE_VERSION = 'audit-gate/v1'
SEED = 20261218
DOMAIN = (-1.0, 1.0)
ASSUMPTIONS = ['输入 x 在 [-1,1]^3 内', '教师确定性：同一输入返回同一标签', '教师版本 teacher-mlp-3-16-4-s20261218 固定']
FALSIFY = '对同一 input 重查教师返回不同 label，或教师版本/权重变更使该输入输出改变 → 本条语料被证伪，须回炉重标'

# ---------- 黑箱教师（只暴露 query 接口） ----------
_rng = np.random.default_rng(SEED)
_W1 = _rng.normal(0, 0.9, (3, 16)); _b1 = _rng.normal(0, 0.3, 16)
_W2 = _rng.normal(0, 0.9, (16, 4)); _b2 = _rng.normal(0, 0.2, 4)
TEACHER_VERSION = 'teacher-mlp-3-16-4-s20261218'
def teacher_query(X):
    X = np.asarray(X, dtype=float)
    h = np.tanh(X @ _W1 + _b1)
    return np.argmax(h @ _W2 + _b2, axis=1)

def stratum_of(x):
    bits = [1 if v >= 0 else 0 for v in x]
    return bits[0]*4 + bits[1]*2 + bits[2]
def box_of_stratum(k):
    bits = [(k >> 2) & 1, (k >> 1) & 1, k & 1]
    return [[0.0, 1.0] if b else [-1.0, 0.0] for b in bits]

def sha256_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''): h.update(chunk)
    return h.hexdigest()

# ---------- 生成候选语料 ----------
def make_corpus(n_train=3000, n_hold=1000, n_bad=200):
    os.makedirs(OUT, exist_ok=True)
    rng = np.random.default_rng(SEED + 1)
    X = rng.uniform(DOMAIN[0], DOMAIN[1], size=(n_train + n_hold, 3))
    y = teacher_query(X)
    recs = []
    for i in range(n_train + n_hold):
        prefix = 'TR' if i < n_train else 'HE'
        x = [float(v) for v in X[i]]
        k = stratum_of(x)
        rec = {
            'id': 'AUD-%s-%06d' % (prefix, i if i < n_train else i - n_train),
            'kind': 'teacher_query',
            'input': {'x1': round(x[0], 8), 'x2': round(x[1], 8), 'x3': round(x[2], 8)},
            'teacher_output': {'label': int(y[i])},
            'assumptions': list(ASSUMPTIONS),
            'scope': {'stratum': k, 'box': box_of_stratum(k), 'domain': '[-1,1]^3'},
            'falsification': {'condition': FALSIFY, 'refutable': True},
            'evidence': {'source': 'synthetic blackbox query', 'teacher_version': TEACHER_VERSION, 'query_log_sha256': hashlib.sha256(('%d:%.8f,%.8f,%.8f' % (i, *x)).encode()).hexdigest()},
            'audit': {'form': 'post-hoc-audit', 'version': 'v1'},
        }
        recs.append(rec)
    # 200 条“未经审计标注”的候选：故意缺字段，验证强制拦截
    bad = []
    kinds = ['missing_scope', 'missing_falsification', 'not_refutable', 'missing_source', 'missing_assumptions']
    for j in range(n_bad):
        base = json.loads(json.dumps(recs[j]))
        base['id'] = 'RAW-%06d' % j
        k = kinds[j % len(kinds)]
        if k == 'missing_scope': base.pop('scope', None)
        elif k == 'missing_falsification': base['falsification']['condition'] = ''
        elif k == 'not_refutable': base['falsification']['refutable'] = False
        elif k == 'missing_source': base['evidence']['source'] = ''
        elif k == 'missing_assumptions': base['assumptions'] = []
        bad.append((base, k))
    incoming = os.path.join(OUT, 'incoming_corpus.jsonl')
    with open(incoming, 'w', encoding='utf-8', newline='\n') as f:
        for r in recs: f.write(json.dumps(r, ensure_ascii=False) + '\n')
        for b, _ in bad: f.write(json.dumps(b, ensure_ascii=False) + '\n')
    meta = {'teacher_version': TEACHER_VERSION, 'weights_sha256': hashlib.sha256(_W1.tobytes()+_b1.tobytes()+_W2.tobytes()+_b2.tobytes()).hexdigest(), 'train_n': n_train, 'holdout_n': n_hold, 'raw_n': n_bad}
    json.dump(meta, open(os.path.join(OUT, 'teacher_manifest.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('incoming: %d audited + %d raw = %d' % (len(recs), len(bad), len(recs)+len(bad)))

# ---------- 强制拦截门 ----------
def _ne(v):
    return isinstance(v, str) and v.strip() != ''
def validate_record(r):
    reasons = []
    if not isinstance(r, dict): return ['not_object']
    if not _ne(r.get('id')): reasons.append('missing_id')
    if r.get('kind') != 'teacher_query': reasons.append('kind!=teacher_query')
    inp = r.get('input')
    if not isinstance(inp, dict) or not all(isinstance(inp.get(k), (int, float)) for k in ('x1','x2','x3')):
        reasons.append('missing_or_bad_input')
    else:
        vals = [float(inp[k]) for k in ('x1','x2','x3')]
        if not all(DOMAIN[0] <= v <= DOMAIN[1] for v in vals): reasons.append('input_out_of_domain')
    lab = (r.get('teacher_output') or {}).get('label') if isinstance(r.get('teacher_output'), dict) else None
    if not isinstance(lab, int) or not (0 <= lab <= 3): reasons.append('missing_or_bad_teacher_label')
    a = r.get('assumptions')
    if not (isinstance(a, list) and len(a) > 0 and all(_ne(s) for s in a)): reasons.append('missing_or_empty:assumptions')
    sc = r.get('scope')
    if not isinstance(sc, dict) or 'stratum' not in sc or 'box' not in sc:
        reasons.append('missing_or_empty:scope')
    elif isinstance(inp, dict) and all(isinstance(inp.get(k), (int, float)) for k in ('x1','x2','x3')):
        vals = [float(inp[k]) for k in ('x1','x2','x3')]
        k = stratum_of(vals)
        if sc.get('stratum') != k or sc.get('box') != box_of_stratum(k): reasons.append('scope_mismatch_input')
    fa = r.get('falsification')
    if not isinstance(fa, dict) or not _ne(fa.get('condition')): reasons.append('missing_or_empty:falsification.condition')
    if not (isinstance(fa, dict) and fa.get('refutable') is True): reasons.append('refutable!=true')
    ev = r.get('evidence')
    if not isinstance(ev, dict) or not _ne(ev.get('source')): reasons.append('missing_or_empty:evidence.source')
    au = r.get('audit')
    if not isinstance(au, dict) or au.get('form') != 'post-hoc-audit': reasons.append('audit.form!=post-hoc-audit')
    return reasons

def gate():
    inc = os.path.join(OUT, 'incoming_corpus.jsonl')
    if not os.path.isfile(inc): raise SystemExit('no incoming corpus; run make first')
    seen = 0; acc = []; rej = []; reasons_hist = {}; ids = set()
    with open(inc, encoding='utf-8') as f:
        for line in f:
            if not line.strip(): continue
            seen += 1
            r = json.loads(line)
            rs = validate_record(r)
            rid = r.get('id') if isinstance(r, dict) else None
            if rid in ids: rs.append('duplicate_id')
            if rs:
                rej.append({'record': r, 'reasons': rs})
                for x in rs: reasons_hist[x] = reasons_hist.get(x, 0) + 1
            else:
                ids.add(rid); acc.append(r)
    ap = os.path.join(OUT, 'accepted_corpus.jsonl'); ip = os.path.join(OUT, 'intercepted.jsonl')
    with open(ap, 'w', encoding='utf-8', newline='\n') as f:
        for r in acc: f.write(json.dumps(r, ensure_ascii=False) + '\n')
    with open(ip, 'w', encoding='utf-8', newline='\n') as f:
        for x in rej: f.write(json.dumps(x, ensure_ascii=False) + '\n')
    rep = {'gate': GATE_VERSION, 'seen': seen, 'accepted': len(acc), 'intercepted': len(rej), 'reason_hist': reasons_hist, 'accepted_sha256': sha256_file(ap), 'intercepted_sha256': sha256_file(ip)}
    json.dump(rep, open(os.path.join(OUT, 'gate_report.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('GATE seen=%d accepted=%d intercepted=%d' % (seen, len(acc), len(rej)))
    print('reasons:', json.dumps(reasons_hist, ensure_ascii=False))
    if len(acc) == 0: raise SystemExit(2)
    return rep

# ---------- 透明学生：可读决策树 ----------
def gini(y, K=4):
    if len(y) == 0: return 0.0
    c = np.bincount(y, minlength=K).astype(float)
    p = c / len(y)
    return 1.0 - float((p*p).sum())

def best_split(X, y, min_leaf, K=4):
    n, d = X.shape; base = gini(y, K); best = None
    for f in range(d):
        vals = X[:, f]; order = np.argsort(vals, kind='mergesort'); sv = vals[order]; sy = y[order]
        # 候选阈值 = 相邻不同值的中点
        diffs = np.nonzero(sv[1:] > sv[:-1])[0]
        for i in diffs:
            nl = i + 1
            if nl < min_leaf or n - nl < min_leaf: continue
            thr = (sv[i] + sv[i+1]) / 2.0
            yl = sy[:nl]; yr = sy[nl:]
            g = (nl * gini(yl, K) + (n - nl) * gini(yr, K)) / n
            gain = base - g
            if best is None or gain > best[0]: best = (gain, f, float(thr))
    return best

def build_tree(X, y, ids, depth, max_depth, min_leaf, K=4):
    c = np.bincount(y, minlength=K)
    label = int(np.argmax(c))
    if depth >= max_depth or len(y) < 2 * min_leaf or c.max() == len(y):
        return {'leaf': True, 'label': label, 'n': int(len(y)), 'counts': [int(v) for v in c], 'ids': list(ids)}
    bs = best_split(X, y, min_leaf, K)
    if bs is None or bs[0] <= 1e-12:
        return {'leaf': True, 'label': label, 'n': int(len(y)), 'counts': [int(v) for v in c], 'ids': list(ids)}
    gain, f, thr = bs
    m = X[:, f] <= thr
    return {'leaf': False, 'feature': int(f), 'threshold': float(thr),
            'left': build_tree(X[m], y[m], ids[m], depth+1, max_depth, min_leaf, K),
            'right': build_tree(X[~m], y[~m], ids[~m], depth+1, max_depth, min_leaf, K)}

def predict_tree(tree, x):
    t = tree
    while not t['leaf']:
        t = t['left'] if x[t['feature']] <= t['threshold'] else t['right']
    return t['label']

def rules_from_tree(tree, names=('x1','x2','x3')):
    rules = []
    def rec(t, conds, path):
        if t['leaf']:
            rid = 'R-%02d' % (len(rules) + 1)
            rules.append({'id': rid, 'label': t['label'], 'conditions': list(conds), 'path': path, 'support_n': t['n'], 'counts': t['counts'], 'support_ids': t['ids']})
            return
        f = t['feature']; thr = t['threshold']; nm = names[f]
        rec(t['left'], conds + ['%s <= %.6f' % (nm, thr)], '%s<=%.6f' % (nm, thr))
        rec(t['right'], conds + ['%s > %.6f' % (nm, thr)], '%s>%.6f' % (nm, thr))
    rec(tree, [], '')
    # 给叶子回填 rule_id
    it = iter(rules)
    def tag(t):
        if t['leaf']:
            r = next(it); t['rule_id'] = r['id']; t['label'] = r['label']
        else:
            tag(t['left']); tag(t['right'])
    tag(tree)
    return rules

def rule_scope(conds):
    low = {'x1': -1.0, 'x2': -1.0, 'x3': -1.0}; high = {'x1': 1.0, 'x2': 1.0, 'x3': 1.0}
    for c in conds:
        parts = c.split(' '); nm, op, thr = parts[0], parts[1], float(parts[2])
        if op == '<=': high[nm] = min(high[nm], thr)
        elif op == '>': low[nm] = max(low[nm], thr)
    return {k: [low[k], high[k]] for k in ('x1','x2','x3')}

def train():
    rep = json.load(open(os.path.join(OUT, 'gate_report.json'), encoding='utf-8'))
    ap = os.path.join(OUT, 'accepted_corpus.jsonl')
    if rep.get('gate') != GATE_VERSION or rep.get('accepted_sha256') != sha256_file(ap):
        raise SystemExit('REFUSE: gate report missing or hash mismatch; corpus not gated')
    recs = [json.loads(l) for l in open(ap, encoding='utf-8') if l.strip()]
    bad = [r['id'] for r in recs if validate_record(r)]
    if bad: raise SystemExit('REFUSE: accepted corpus contains unannotated records: %s' % bad[:5])
    tr = [r for r in recs if r['id'].startswith('AUD-TR-')]
    X = np.array([[r['input']['x1'], r['input']['x2'], r['input']['x3']] for r in tr], dtype=float)
    y = np.array([r['teacher_output']['label'] for r in tr], dtype=int)
    ids = np.array([r['id'] for r in tr])
    tree = build_tree(X, y, ids, 0, 6, 10)
    rules = rules_from_tree(tree)
    model = {'model': 'decision-tree/rules', 'max_depth': 6, 'min_leaf': 10, 'n_train': len(tr), 'tree': tree, 'rules': rules}
    json.dump(model, open(os.path.join(OUT, 'student_model.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    md = ['# 透明学生 · 可读规则（由通过拦截的语料训练）', '', '规则数：%d；训练样本：%d；标签=教师查询标签（蒸馏）。' % (len(rules), len(tr)), '']
    for r in rules:
        md.append('- **%s**  IF %s  THEN label = %d   （支持 %d 条；纯度 %.3f）' % (r['id'], ' AND '.join(r['conditions']) if r['conditions'] else 'TRUE', r['label'], r['support_n'], max(r['counts'])/max(1, r['support_n'])))
    open(os.path.join(OUT, 'rules.md'), 'w', encoding='utf-8').write('\n'.join(md) + '\n')
    print('STUDENT rules=%d train=%d' % (len(rules), len(tr)))

def evaluate():
    model = json.load(open(os.path.join(OUT, 'student_model.json'), encoding='utf-8'))
    recs = [json.loads(l) for l in open(os.path.join(OUT, 'accepted_corpus.jsonl'), encoding='utf-8') if l.strip()]
    by_id = {r['id']: r for r in recs}
    he = [r for r in recs if r['id'].startswith('AUD-HE-')]
    rules = {r['id']: r for r in model['rules']}
    tree = model['tree']
    ok = 0; traced = 0; support_ok = 0
    for r in he:
        x = np.array([r['input']['x1'], r['input']['x2'], r['input']['x3']], dtype=float)
        pred = predict_tree(tree, x)
        if pred == r['teacher_output']['label']: ok += 1
        t = tree
        while not t['leaf']: t = t['left'] if x[t['feature']] <= t['threshold'] else t['right']
        rid = t.get('rule_id'); rule = rules.get(rid)
        if rule is not None: traced += 1
        if rule is not None and all((sid in by_id and sid.startswith('AUD-TR-')) for sid in rule['support_ids']): support_ok += 1
    n = len(he)
    # 支持集来源溯源
    prow_ok = 0; prow_total = 0
    for rule in model['rules']:
        for sid in rule['support_ids']:
            prow_total += 1
            if sid in by_id and by_id[sid]['evidence']['source']: prow_ok += 1
    ev = {'holdout_n': n, 'fidelity_agreement_with_teacher': ok / n if n else 0.0, 'n_correct': ok, 'n_rules': len(model['rules']), 'traceable_rate': traced / n if n else 0.0, 'support_ids_are_accepted_train': support_ok / n if n else 0.0, 'support_provenance_rate': prow_ok / prow_total if prow_total else 0.0, 'holdout_scope': 'AUD-HE-*，训练未见（训练只用 AUD-TR-*）', 'fidelity_note': '与教师标签一致率；无独立真值，不能称准确率'}
    json.dump(ev, open(os.path.join(OUT, 'eval.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('EVAL', json.dumps(ev, ensure_ascii=False))
    # 追踪样例
    examples = []
    for r in he[:3]:
        x = np.array([r['input']['x1'], r['input']['x2'], r['input']['x3']], dtype=float)
        t = tree
        while not t['leaf']: t = t['left'] if x[t['feature']] <= t['threshold'] else t['right']
        rule = rules[t['rule_id']]
        sup = []
        for sid in rule['support_ids'][:2]:
            s = by_id[sid]
            sup.append({'id': s['id'], 'input': s['input'], 'teacher_output': s['teacher_output'], 'assumptions': s['assumptions'], 'scope': s['scope'], 'falsification': s['falsification']['condition'], 'source': s['evidence']['source']})
        examples.append({'holdout_id': r['id'], 'input': r['input'], 'teacher_label': r['teacher_output']['label'], 'student_label': rule['label'], 'matched_rule': rule['id'], 'conditions': rule['conditions'], 'scope_box': rule_scope(rule['conditions']), 'support_n': rule['support_n'], 'support_examples': sup})
    json.dump(examples, open(os.path.join(OUT, 'trace_examples.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('TRACE examples saved:', len(examples))

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=['make','gate','train','eval','all'])
    a = ap.parse_args()
    if a.cmd in ('make','all'): make_corpus()
    if a.cmd in ('gate','all'): gate()
    if a.cmd in ('train','all'): train()
    if a.cmd in ('eval','all'): evaluate()