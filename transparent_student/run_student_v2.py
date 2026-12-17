#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""透明学生 v2：只用审计通过的语料训练（决策树→可读规则+叶原型），留出评估；并做未审计 vs 审计的 A/B。"""
import json, os, sys, hashlib
import numpy as np
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import run_pipeline as rp
import audit_pipeline as ap
OUT = os.path.join(HERE, 'out_v2')
def load(p): return [json.loads(l) for l in open(p, encoding='utf-8') if l.strip()]
def arr(rs): return np.array([[r['input']['x1'], r['input']['x2'], r['input']['x3']] for r in rs], float), np.array([r['teacher_output']['label'] for r in rs], int), np.array([r['id'] for r in rs])
def sha_file(p):
    h = hashlib.sha256();
    with open(p, 'rb') as fh:
        for c in iter(lambda: fh.read(1<<20), b''): h.update(c)
    return h.hexdigest()
def leaf_of(tree, x):
    t = tree
    while not t['leaf']: t = t['left'] if x[t['feature']] <= t['threshold'] else t['right']
    return t
def fit_and_eval(tr, he, tag):
    X, y, ids = arr(tr); Xh, yh, idh = arr(he)
    tree = rp.build_tree(X, y, ids, 0, 6, 10)
    rules = rp.rules_from_tree(tree)
    by_id = {r['id']: r for r in tr}
    # 每叶原型（centroid）+ 半径：可读原型
    for rule in rules:
        pts = []
        for sid in rule['support_ids']:
            r = by_id[sid]; pts.append([r['input']['x1'], r['input']['x2'], r['input']['x3']])
        P = np.array(pts, float); c = P.mean(axis=0); rad = float(np.sqrt(((P - c) ** 2).sum(axis=1)).max()) if len(P) else 0.0
        rule['prototype'] = {'centroid': [round(float(v), 6) for v in c], 'radius': round(rad, 6), 'support_n': len(P)}
    ok = 0; traced = 0; sup_ok = 0; in_scope = 0
    for i in range(len(he)):
        x = Xh[i]; t = leaf_of(tree, x); pred = t['label']
        if pred == yh[i]: ok += 1
        rule = next((r for r in rules if r['id'] == t.get('rule_id')), None)
        if rule is None: continue
        traced += 1
        if all(sid in by_id for sid in rule['support_ids']): sup_ok += 1
        sc = rp.rule_scope(rule['conditions'])
        if all(sc[k][0] <= x[j] <= sc[k][1] + 1e-9 for j, k in enumerate(('x1','x2','x3'))): in_scope += 1
    n = len(he)
    res = {'tag': tag, 'n_train': len(tr), 'n_holdout': n, 'n_rules': len(rules), 'fidelity': ok / n, 'n_correct': ok, 'traceable_rate': traced / n, 'support_is_accepted_train_rate': sup_ok / n, 'input_in_rule_scope_rate': in_scope / n}
    return tree, rules, res

tr = load(os.path.join(OUT, 'accepted_train.jsonl')); he = load(os.path.join(OUT, 'accepted_holdout.jsonl'))
rep = json.load(open(os.path.join(OUT, 'audit_report.json'), encoding='utf-8'))
assert len(tr) == rep['accepted_train'] and len(he) == rep['accepted_holdout'], 'accepted count mismatch with audit report'
tree, rules, resA = fit_and_eval(tr, he, 'audited')
# A/B：未审计（所有 schema 通过、未做算法审计的训练语料）
train_raw, hold_raw, raw_raw, Mtr, Mhe = ap.build_candidates()
resB_tree, resB_rules, resB = fit_and_eval(train_raw, he, 'unaudited_schema_only')
ev = {'audited_student': resA, 'unaudited_schema_only_student': resB, 'delta_fidelity_audited_minus_unaudited': resA['fidelity'] - resB['fidelity'], 'holdout': 'accepted_holdout（847 条：审计通过的留出；已剔污染 40/1239 与低置信）', 'note': 'fidelity = 与教师查询标签一致率，不是准确率；教师=合成 MLP toy'}
json.dump(ev, open(os.path.join(OUT, 'eval_v2.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump({'model': 'decision-tree + leaf prototype', 'n_train': len(tr), 'tree': tree, 'rules': rules}, open(os.path.join(OUT, 'student_model_v2.json'), 'w', encoding='utf-8'), ensure_ascii=False)
md = ['# 透明学生 v2 · 审计后语料训练出的可读规则 + 叶原型', '', '规则数 %d；训练 %d；留出 %d；留出一致率 %.1f%%（审计后）。' % (len(rules), len(tr), len(he), resA['fidelity']*100), '']
for r in rules:
    md.append('- **%s**  IF %s  THEN label = %d  （支持 %d，纯度 %.3f；原型 centroid=%s，半径 %.3f）' % (r['id'], ' AND '.join(r['conditions']) if r['conditions'] else 'TRUE', r['label'], r['support_n'], max(r['counts'])/max(1, r['support_n']), r['prototype']['centroid'], r['prototype']['radius']))
open(os.path.join(OUT, 'rules_v2.md'), 'w', encoding='utf-8').write('\n'.join(md) + '\n')
# 追踪样例 + K1 链（blake2b 逐条串联）
by_id = {r['id']: r for r in tr}
ex = []; prev = 'GENESIS'
for r in he[:5]:
    x = [r['input']['x1'], r['input']['x2'], r['input']['x3']]; t = leaf_of(tree, x)
    rule = next(q for q in rules if q['id'] == t['rule_id'])
    sup = [by_id[s] for s in rule['support_ids'][:2]]
    k1 = hashlib.blake2b((prev + '|' + r['id'] + '|' + str(r['input']) + '|' + str(rule['label'])).encode(), digest_size=16).hexdigest(); prev = k1
    ex.append({'holdout_id': r['id'], 'input': r['input'], 'teacher_label': r['teacher_output']['label'], 'student_label': rule['label'], 'matched_rule': rule['id'], 'conditions': rule['conditions'], 'scope_box': rp.rule_scope(rule['conditions']), 'leaf_prototype': rule['prototype'], 'support_n': rule['support_n'], 'support_examples': [{'id': s['id'], 'input': s['input'], 'label': s['teacher_output']['label'], 'scope': s['scope'], 'falsification': s['falsification']['condition'], 'source': s['evidence']['source']} for s in sup], 'k1': k1, 'prev_k1': 'GENESIS' if len(ex)==0 else ex[-1]['k1']})
json.dump(ex, open(os.path.join(OUT, 'trace_v2.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps(ev, ensure_ascii=False, indent=1))