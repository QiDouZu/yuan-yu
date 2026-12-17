#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ngram_prior.py — ngram 温度（softmax(s/T)）+ 心理定势（用多了固定 → 标条件 → 快速先验）。
来源：旧研究 _tools/.../ngram与温度.py（T 小=集中，T 大=散）; 心理定势理解_20261207（定势只回答“先想到谁”，不回答对不对）。
本原型：候选=记忆条目（condition 文本）; score=字符 bigram 命中占比; P_i = softmax(score_i / T)。
用法温度：T_eff = T0 / (1 + log(1 + uses))  【构造】用多了降温 → 更集中 → 命中最稳。
定势：同一查询连续 uses>=3 且 top1 概率>=0.8 → 写一条 prior：{trigger, anticipates, when(条件), falsify_when, T, uses}。
“定势需要标注条件”：prior 只在 when 条件命中时生效（快速先验）；条件不满足不调用。
"""
import os, sys, json, math, re, time
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out_real')
MEM = os.path.join(OUT, 'memory', 'memory.jsonl')
STATE = os.path.join(OUT, 'ngram_state.json')
PRIORS = os.path.join(OUT, 'ngram_priors.jsonl')

def read_jsonl(p):
    if not os.path.isfile(p): return []
    return [json.loads(l) for l in open(p, encoding='utf-8') if l.strip()]

def bigrams(s):
    s = re.sub(r'\s+', '', (s or '').lower()); return [s[i:i+2] for i in range(max(0, len(s)-1))]

def score(query, cand):
    qb = set(bigrams(query)); cb = set(bigrams(cand))
    if not qb: return 0.0
    return float(len(qb & cb))  # ngram 命中个数（ngram 原始计数，温度才有可调空间）

def softmax(scores, T):
    T = max(1e-3, float(T)); mx = max(scores) if scores else 0.0
    ex = [math.exp((s - mx) / T) for s in scores]; z = sum(ex) or 1.0
    p = [x / z for x in ex]
    H = -sum(x * math.log(x + 1e-12) for x in p)
    return p, H

def candidates():
    mem = read_jsonl(MEM); seen = set(); out = []
    for m in mem:
        txt = m.get('condition') or ''
        if txt in seen: continue
        seen.add(txt)
        topic = m.get('topic') or ''
        out.append({'id': m['id'], 'topic': topic, 'text': ((m.get('task_id') or '') + ' ' + topic.split(':')[-1] + ' ' + txt), 'falsify_when': m.get('falsify_when'), 'task_id': m.get('task_id')})
    return out

def load_state():
    if not os.path.isfile(STATE): return {'uses': {}, 'T0': 1.0}
    try: return json.load(open(STATE, encoding='utf-8'))
    except Exception: return {'uses': {}, 'T0': 1.0}

def save_state(st): json.dump(st, open(STATE, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

def rank(query, T=1.0, k=5):
    cands = candidates(); sc = [score(query, c['text']) for c in cands]
    idx = sorted(range(len(cands)), key=lambda i: (-sc[i], i))[:max(k, 10)]
    p, H = softmax([sc[i] for i in idx], T)
    return [{'id': cands[i]['id'], 'topic': cands[i]['topic'], 'text': cands[i]['text'][:160], 'score': round(sc[i], 4), 'p': round(p[j], 4), 'T': T} for j, i in enumerate(idx[:k])], H

def effective_T(base=1.0, uses=0):
    return base / (1.0 + math.log1p(max(0, uses)))  # 【构造】用多了更集中

def use(query, top_id=None, base_T=1.0):
    """一次使用：对当前 q 做检索，top1 若与上次一致则 uses++；达到阈值→固定为定势（需条件）。"""
    st = load_state(); cands = candidates(); sc = [score(query, c['text']) for c in cands]
    idx = sorted(range(len(cands)), key=lambda i: (-sc[i], 0))[0] if cands else None
    if idx is None: return None
    tid = top_id or cands[idx]['id']; u = st['uses'].get(tid, 0) + 1; st['uses'][tid] = u; save_state(st)
    # 定势形成
    T = effective_T(base_T, u); top, H = rank(query, T, k=5)
    p1 = top[0]['p'] if top else 0.0
    formed = None
    if u >= 3 and p1 >= 0.8:
        existing = {r.get('id') for r in read_jsonl(PRIORS)}
        pid = 'prior_' + tid
        if pid not in existing:
            # 条件：从 query 抽内容键（函数名/任务号）
            m = re.search(r'def\s+([A-Za-z_][A-Za-z0-9_]*)', query) or re.search(r'(T\d{4})', query)
            key = m.group(1) if m else query[:30]
            formed = {'id': pid, 'kind': '心理定势', 'trigger': {'key': key, 'task_id': (re.search(r'T\d{4}', query).group(0) if re.search(r'T\d{4}', query) else None)},
                      'anticipates': tid, 'topic': cands[idx]['topic'], 'when': '问题含内容键 ' + key + ' 且 task 匹配时',
                      'falsify_when': '若按定势先想到的候选在真实结果中被证伪（actual_ok != expected_ok）则撤销/降级',
                      'uses_at_formation': u, 'T_eff': round(T, 4), 'p_top1': round(p1, 4), 'created_at': time.strftime('%Y-%m-%dT%H:%M:%S'), 'status': 'set'}
            with open(PRIORS, 'a', encoding='utf-8') as f: f.write(json.dumps(formed, ensure_ascii=False) + '\n')
    return {'top': top[:3], 'entropy': round(H, 4), 'uses': u, 'T_eff': round(T, 4), 'p_top1': round(p1, 4), 'formed': formed}

def main():
    if len(sys.argv) > 1 and sys.argv[1] == 'query':
        q = ' '.join(sys.argv[2:]) or '写一个 Python 函数 def kappa'
        for T in (1.0, 0.5, 0.2):
            top, H = rank(q, T, k=3)
            print('T=' + str(T), 'entropy=' + str(round(H, 4)), json.dumps(top[:3], ensure_ascii=False))
        for i in range(3):
            print('use#' + str(i + 1), json.dumps(use(q), ensure_ascii=False)[:400])
    else:
        q = '写一个 Python 函数 def kappa(mu, L) 返回 kappa'
        for T in (1.0, 0.5, 0.2):
            top, H = rank(q, T, k=3); print('T=' + str(T), 'entropy=' + str(round(H, 4)), 'top1p=' + str(top[0]['p'] if top else None), 'top=' + (top[0]['topic'] if top else ''))
        for i in range(3): print('use', json.dumps(use(q), ensure_ascii=False)[:350])

if __name__ == '__main__': main()