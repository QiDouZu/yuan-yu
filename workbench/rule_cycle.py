#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""rule_cycle.py — 本地消化 → 候选条例（给阿余/教师审）→ 判对错 → 进入已接受条例库 → 检索条件补充。
工程化地实现“反哺”：episodes.jsonl 不在本地闭环就完了，而是产出一条条带证据的条例，由教师（阿余/外部模型）裁决。
命令：digest | list | accept <id> [note] | reject <id> [note] | search <query> | inbox
"""
import os, sys, json, re, time, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out_real')
EP = os.path.join(OUT, 'episodes.jsonl')
INBOX = os.path.join(OUT, 'rules_inbox.jsonl')
INBOX_MD = os.path.join(OUT, 'rules_inbox.md')
RULES = os.path.join(OUT, 'rules.jsonl')

def now(): return time.strftime('%Y-%m-%dT%H:%M:%S')

def read_jsonl(p):
    if not os.path.isfile(p): return []
    return [json.loads(l) for l in open(p, encoding='utf-8') if l.strip()]

def append_jsonl(p, obj):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'a', encoding='utf-8') as f: f.write(json.dumps(obj, ensure_ascii=False) + '\n')

def bigrams(s):
    s = re.sub(r'\s+', '', (s or '').lower())
    return set(s[i:i+2] for i in range(max(0, len(s)-1)))

def task_id_of(q):
    m = re.search(r'T\d{4}', q or '')
    return m.group(0) if m else None

def sig_of(q):
    m = re.search(r'函数签名[：:]\s*([^\n]+)', q or '')
    return m.group(1).strip() if m else ''

def digest():
    eps = read_jsonl(EP)
    existing = {r.get('id') for r in read_jsonl(INBOX) + read_jsonl(RULES)}
    groups = {}
    for e in eps:
        tid = task_id_of(e.get('question')) or ('hash:' + hashlib.sha1((e.get('question') or '').encode()).hexdigest()[:8])
        groups.setdefault(tid, []).append(e)
    new = []
    for tid, es in groups.items():
        ev = [x['id'] for x in es]
        passed = [x for x in es if x.get('gap') == 'student_passed']
        both_failed = [x for x in es if x.get('gap') == 'student_and_teacher_failed']
        fail_teacher_pass = [x for x in es if x.get('gap') == 'student_failed_teacher_passed']
        q0 = es[0].get('question') or ''
        sig = sig_of(q0)
        if passed:
            rid = 'rule_' + re.sub(r'[^A-Za-z0-9_]', '_', tid) + '_serve_student'
            if rid not in existing:
                hint = ''; 
                for x in passed:
                    a = x.get('verified_answer') or x.get('student_answer') or ''
                    if a: hint = a[:500]; break
                new.append({'id': rid, 'when': {'task_id': tid, 'signature': sig, 'keywords': sig.split('(')[0].strip() if sig else ''},
                    'rule': '任务 ' + tid + ((' 的函数签名 ' + sig) if sig else '') + '：学生（Qwen+LoRA）已独立通过沙箱验证时，优先学生直接作答（serve_student），无需调用教师。',
                    'action': 'serve_student', 'evidence_episodes': ev, 'verified_by': 'sandbox:grade.run_task', 'status': 'candidate',
                    'hint': hint, 'created_at': now(), 'asked_by': 'workbench digest (候阿余/教师判对错)'})
                existing.add(rid)
        if both_failed:
            rid = 'rule_' + re.sub(r'[^A-Za-z0-9_]', '_', tid) + '_escalate'
            if rid not in existing:
                new.append({'id': rid, 'when': {'task_id': tid, 'signature': sig, 'keywords': sig.split('(')[0].strip() if sig else ''},
                    'rule': '任务 ' + tid + ((' 的函数签名 ' + sig) if sig else '') + '：学生与本地无 LoRA 基座教师都未通过沙箱时，升级到外部教师或人工（escalate_or_human），不把错误答案记为已验证解答。',
                    'action': 'escalate_or_human', 'evidence_episodes': ev, 'verified_by': 'sandbox:grade.run_task', 'status': 'candidate',
                    'hint': '', 'created_at': now(), 'asked_by': 'workbench digest (候阿余/教师判对错)'})
                existing.add(rid); new.append(new[-1])
        if fail_teacher_pass:
            rid = 'rule_' + re.sub(r'[^A-Za-z0-9_]', '_', tid) + '_distill_pair'
            if rid not in existing:
                new.append({'id': rid, 'when': {'task_id': tid, 'signature': sig, 'keywords': sig.split('(')[0].strip() if sig else ''},
                    'rule': '任务 ' + tid + '：学生未过而教师通过沙箱验证时，把教师已验证答案做成蒸馏对（distill_pair）喂给慢路训练。',
                    'action': 'distill_pair', 'evidence_episodes': ev, 'verified_by': 'sandbox:grade.run_task', 'status': 'candidate',
                    'hint': '', 'created_at': now(), 'asked_by': 'workbench digest (候阿余/教师判对错)'})
                existing.add(rid); new.append(new[-1])
    for r in new:
        append_jsonl(INBOX, r)
    # rewrite inbox md
    with open(INBOX_MD, 'w', encoding='utf-8') as f:
        f.write('# 条例候选 · 待阿余/教师判对错\n\n')
        for r in read_jsonl(INBOX):
            f.write('## ' + r['id'] + '  [' + r['status'] + ']\n- 条例: ' + r['rule'] + '\n- 动作: ' + r['action'] + '\n- 证据: ' + ', '.join(r['evidence_episodes']) + '\n\n')
    print(json.dumps({'new_candidates': len(new), 'inbox_total': len(read_jsonl(INBOX)), 'ids': [r['id'] for r in new]}, ensure_ascii=False))

def _set_status(rid, status, note=''):
    inbox = read_jsonl(INBOX); rule = None
    for r in inbox:
        if r['id'] == rid: rule = r; break
    if rule is None: print(json.dumps({'ok': False, 'error': 'no such candidate: ' + rid})); return
    rule['status'] = status; rule['verdict_by'] = '阿余/lead'; rule['verdict_note'] = note; rule['verdict_at'] = now()
    append_jsonl(RULES, rule)
    # update inbox status in place
    with open(INBOX, 'w', encoding='utf-8') as f:
        for r in inbox: f.write(json.dumps(r, ensure_ascii=False) + '\n')
    print(json.dumps({'ok': True, 'id': rid, 'status': status}, ensure_ascii=False))

def latest_rules(status='accepted'):
    byid = {}
    for r in read_jsonl(RULES):
        byid[r['id']] = r
    return [r for r in byid.values() if r.get('status') == status]

def search(query, k=3, status='accepted'):
    qid = task_id_of(query)
    qb = bigrams(query); scored = []
    for r in latest_rules(status):
        tid = r.get('when', {}).get('task_id')
        if qid and tid != qid: continue  # task-scoped rules: only same-task rules may be injected
        text = ' '.join([json.dumps(r.get('when', {}), ensure_ascii=False), r.get('rule', ''), r.get('hint', '')])
        rb = bigrams(text)
        score = len(qb & rb) / len(qb | rb) if (qb and rb) else 0.0
        if qid and tid == qid: score += 0.5
        scored.append((score, r))
    scored.sort(key=lambda x: -x[0])
    return [{'score': round(s, 3), 'rule': r} for s, r in scored[:k] if s > 0]

def main():
    if len(sys.argv) < 2: print('usage: digest | inbox | list | accept <id> | reject <id> | search <query>'); return
    cmd = sys.argv[1]
    if cmd == 'digest': digest()
    elif cmd == 'inbox':
        for r in read_jsonl(INBOX): print(r['id'], '|', r['status'], '|', r['rule'])
    elif cmd == 'list':
        for r in latest_rules(): print(r['id'], '|', r['action'], '|', r['rule'])
    elif cmd in ('accept', 'reject'):
        _set_status(sys.argv[2], 'accepted' if cmd == 'accept' else 'rejected', sys.argv[3] if len(sys.argv) > 3 else '')
    elif cmd == 'search':
        print(json.dumps(search(' '.join(sys.argv[2:])), ensure_ascii=False, indent=1))

if __name__ == '__main__': main()