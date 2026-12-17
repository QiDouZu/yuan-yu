#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""沙箱即判据 · 原型：把既有 代码沙箱_20261212 的 150 题判分结果转成五态判据记录（工程标注）。
只读引用 研究/代码沙箱_20261212（grade.run_task + sandbox）；运行目录放 _tmp_meta；不写研究目录。
"""
import sys, os, json, hashlib, time
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
RES = r'D:\大肥鱼工作区\研究\代码沙箱_20261212'
sys.path.insert(0, RES)
from sandbox.sandbox import Sandbox
import grade as G
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
SB_BASE = r'D:\大肥鱼工作区\_tmp_meta\cc_sb_base'
TASKS = os.path.join(RES, 'tasks')
def read(p): return open(p, encoding='utf-8').read()
def sha(s): return hashlib.sha256(s.encode('utf-8')).hexdigest()

def blake_k1(ns, kind, payload, k=1, ver=1):
    body = {'ns': ns, 'kind': kind, 'payload': payload, 'k': k, 'ver': ver}
    c = json.dumps(body, ensure_ascii=False, sort_keys=True, separators=(',', ':'))
    h = hashlib.blake2b(c.encode('utf-8'), digest_size=16).hexdigest()
    return 'K1:' + ns + ':' + kind + ':' + h

def five_state(task, row, code_sha, spec_sha, passed):
    tid = task['id']
    sigma = 'rule' if passed else 'falsifier'
    payload = {'task': tid, 'type': task['type'], 'function': task['function'], 'ok': bool(passed), 'status': row.get('status'), 'deterministic': bool(row.get('deterministic')), 'tests_run': row.get('tests_run', 0), 'duration_ms': row.get('duration_ms'), 'code_sha256': code_sha}
    rs = [{'src': 'spec:' + tid + ':' + spec_sha[:16], 'dst': 'code:' + tid + ':' + code_sha[:16]},
          {'src': 'code:' + tid + ':' + code_sha[:16], 'dst': 'sandbox:' + str(row.get('status'))}]
    rec = {'sigma': sigma, 'R_s': rs, 'A': int(row.get('tests_run', 0)), 'theta': 2, 'phi': 'sandbox_pass' if passed else 'sandbox_reject',
           'K1': blake_k1('code_criterion', sigma, payload), 'payload': payload}
    return rec

def main():
    t0 = time.time()
    sb = Sandbox(SB_BASE, timeout=10.0, mem_mb=256)
    tids = sorted(d for d in os.listdir(TASKS) if d.startswith('T'))
    passed = []; rejected_neg = []; neg_pass = []; rows = []
    for i, tid in enumerate(tids):
        tdir = os.path.join(TASKS, tid); task = G.load(tdir)
        spec = read(os.path.join(tdir, 'spec.md')); spec_sha = sha(spec)
        if task['type'] == 'test':
            pos_code = read(os.path.join(tdir, task['files']['tests'])); neg_code = ''
        else:
            pos_code = read(os.path.join(tdir, task['files']['ref'])); neg_code = read(os.path.join(tdir, task['files']['solution']))
        pos = G.run_task(sb, tdir, task, pos_code, 'pos')
        neg = G.run_task(sb, tdir, task, neg_code, 'neg')
        rec_pos = five_state(task, pos, sha(pos_code), spec_sha, pos['ok'])
        rec_neg = five_state(task, neg, sha(neg_code), spec_sha, neg['ok'])
        rows.append({'task': tid, 'type': task['type'], 'pos_ok': pos['ok'], 'pos_status': pos['status'], 'pos_det': pos['deterministic'], 'pos_tests': pos['tests_run'], 'neg_ok': neg['ok'], 'neg_status': neg['status']})
        if pos['ok'] and pos['deterministic']: passed.append(rec_pos)
        else: rejected_neg.append({'task': tid, 'side': 'positive_control_failed', 'rec': rec_pos})
        if neg['ok']: neg_pass.append({'task': tid, 'neg_status': neg['status']})
        else: rejected_neg.append({'task': tid, 'side': 'negative_control_rejected', 'rec': rec_neg})
        if (i + 1) % 25 == 0: print('progress %d/%d' % (i + 1, len(tids)), flush=True)
    def cnt(rs, key): 
        d = {}
        for r in rs: d[r[key]] = d.get(r[key], 0) + 1
        return d
    rep = {'source': RES, 'tasks': len(tids), 'passed_criteria': len(passed), 'negatives_rejected': sum(1 for r in rejected_neg if r['side'] == 'negative_control_rejected'), 'negatives_ok_unexpected': len(neg_pass), 'positive_failed': sum(1 for r in rejected_neg if r['side'] == 'positive_control_failed'), 'by_type_pass': cnt(rows, 'type'), 'rows': rows, 'elapsed_s': round(time.time() - t0, 1)}
    json.dump(rep, open(os.path.join(OUT, 'gate_report.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(os.path.join(OUT, 'five_state_criteria.jsonl'), 'w', encoding='utf-8', newline='\n') as f:
        for r in passed: f.write(json.dumps(r, ensure_ascii=False) + '\n')
    with open(os.path.join(OUT, 'rejected.jsonl'), 'w', encoding='utf-8', newline='\n') as f:
        for r in rejected_neg: f.write(json.dumps(r, ensure_ascii=False) + '\n')
    print(json.dumps({k: v for k, v in rep.items() if k != 'rows'}, ensure_ascii=False))
    print('sample K1:', passed[0]['K1'] if passed else None)
    print('neg_pass examples:', neg_pass[:5])

if __name__ == '__main__': main()