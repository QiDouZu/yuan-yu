#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""memory_organ.py — 连续记忆 + 记忆权重（器官分类 · 海马体峰终效应）· 五态存储 · 三索引。

五态字段（沿用五态基底/元语）:
  σ 存在性 (1=存在)  R_s 参照源(episode id + 源文件 sha + 行号)  A 可调用动作(gap/recommendation)  θ 层级/器官域  φ 朝向/话题入口(terminal pointer)
权重（峰终=对比，不是强度；峰和终不合并成一个分）:
  E = |expected_ok - actual_ok|（episode.contrast_E；无预期则按 gap 推）
  粉 = max E（该话题连续记忆里）；终 = 最后一条 E；界 = 峰到峰的波动范围（max-min）
  weight = 峰（静态显著度，不永久衰减）；使用时另有相对温度偏向：
  score = base_weight + bias * 1[当前话题==条目话题] / temperature；话题整理后清空 active，分数恢复。
三索引: 器官 / 话题 / 时间；每索引一文件，可独立重建。
"""
import os, sys, json, time, hashlib, math
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out_real')
MEM = os.path.join(OUT, 'memory')
MEM_FILE = os.path.join(MEM, 'memory.jsonl')
IDX = os.path.join(MEM, 'index3')
EP = os.path.join(OUT, 'episodes.jsonl')

def read_jsonl(p):
    if not os.path.isfile(p): return []
    return [json.loads(l) for l in open(p, encoding='utf-8') if l.strip()]

def append_jsonl(p, obj):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'a', encoding='utf-8') as f: f.write(json.dumps(obj, ensure_ascii=False) + '\n')

def organ_of(ep):
    """器官分类：海马体记经历；高对比度(≥0.5)加杏仁核情感标定；升级决策加前额叶；路由写丘脑。"""
    o = ['海马体']
    E = float(ep.get('contrast_E') or 0.0)
    if E >= 0.5: o.append('杏仁核')
    if (ep.get('recommendation') or '') in ('escalate_or_human', 'distill_pair'): o.append('前额叶')
    if ep.get('teacher_ok') is not None: o.append('丘脑')
    return o

def topic_of(ep):
    """话题由峰终的内容区分（不是固定 task id）：取题目里的函数名/主题词作为内容键；峰终内容一变就是天然的新段。"""
    import re
    q = ep.get('question') or ''
    m = re.search(r'def\s+([A-Za-z_][A-Za-z0-9_]*)\s*\(', q)
    if m: return 'fn:' + m.group(1)
    t = re.search(r'T\d{4}', q)
    if t: return 'task:' + t.group(0)
    return 'topic:' + (ep.get('task_type') or 'general')

def task_id_of_ep(ep):
    import re
    m = re.search(r'T\d{4}', ep.get('question') or '')
    return m.group(0) if m else None

def E_of(ep):
    if ep.get('contrast_E') is not None: return float(ep['contrast_E'])
    g = ep.get('gap')
    if g == 'student_passed': return 0.0   # 预期学生会过(先验) vs 实际过 -> 对比 0
    if g in ('student_and_teacher_failed',): return 1.0
    if g == 'student_failed_teacher_passed': return 1.0
    return 0.5

def source_ref(ep):
    # 来源参照: episodes.jsonl 的文件 sha256 + episode id
    h = hashlib.sha256(open(EP, 'rb').read()).hexdigest() if os.path.isfile(EP) else ''
    return {'file': 'out_real/episodes.jsonl', 'file_sha256': h[:16], 'episode_id': ep.get('id'), 'ts': ep.get('ts')}

def ingest_all():
    """把 episodes.jsonl 里尚未入记忆的条目追加进五态记忆，并重算峰终权重与三索引。幂等。"""
    rules = {r.get('id'): r for r in read_jsonl(os.path.join(OUT, 'rules.jsonl'))}
    eps = read_jsonl(EP); mem = read_jsonl(MEM_FILE); have = {m.get('source', {}).get('episode_id') for m in mem}
    changed = False
    for e in eps:
        if e.get('id') in have: continue
        ru = e.get('rules_used') or []
        cond = None; falsify = None
        if ru:
            rid = ru[0].get('id') if isinstance(ru[0], dict) else str(ru[0])
            rr = rules.get(rid)
            cond = (rr or {}).get('rule') or ('rule ' + rid)
            act = (ru[0].get('action') if isinstance(ru[0], dict) else None) or ((rr or {}).get('action'))
            falsify = ('若实际未通过沙箱验证（actual_ok=0）则该条例被证伪' if act == 'serve_student' else '若升级后得到可验证通过（actual_ok=1）则该升级条例被证伪')
        else:
            exp = e.get('expected_ok', 0.5)
            cond = 'no prior; expected_ok=' + str(exp) + ' (gap=' + str(e.get('gap')) + ')'
            falsify = 'actual_ok != expected_ok 即证伪'
        ent = {'id': 'mem_' + str(e.get('id')), 'topic': topic_of(e), 'task_id': task_id_of_ep(e), 'organs': organ_of(e), 'E': round(E_of(e), 4),
               'sigma': 1, 'R': source_ref(e), 'A': e.get('recommendation') or e.get('gap') or 'unknown',
               'theta': {'level': 'episode', 'task_type': e.get('task_type'), 'organ_primary': organ_of(e)[0]},
               'phi': {'direction': 'forward', 'terminal': topic_of(e), 'entry_key': e.get('id')},
               'condition': cond, 'falsify_when': falsify}
        # 计算峰终（该话题至今所有条目，包含本条目）
        topic = ent['topic']; same = [m for m in mem if m.get('topic') == topic] + [ent]
        Es = [float(m.get('E') or 0.0) for m in same]
        ent['peak_E'] = round(max(Es), 4); ent['terminal_E'] = round(Es[-1], 4)
        ent['boundary'] = round(max(Es) - min(Es), 4)
        ent['misses'] = 0; ent['base_weight'] = round(ent['peak_E'], 4); ent['weight'] = ent['base_weight']  # 静态，不衰减
        mem.append(ent); have.add(e.get('id')); changed = True
    if changed:
        os.makedirs(MEM, exist_ok=True)
        with open(MEM_FILE, 'w', encoding='utf-8') as f:
            for m in mem: f.write(json.dumps(m, ensure_ascii=False) + '\n')
        # 重算同一话题的峰/终/权重（后到的峰也要给前面条目？权重按该条目时点的峰终 => 不改前条目；最新条保留全话题峰终）
    return rebuild_indexes(mem), len(mem)

def rebuild_indexes(mem=None):
    mem = mem if mem is not None else read_jsonl(MEM_FILE)
    os.makedirs(IDX, exist_ok=True)
    by_organ = {}; by_topic = {}; by_condition_peak_terminal = []
    for i, m in enumerate(mem):
        for o in m.get('organs', []): by_organ.setdefault(o, []).append(m['id'])
        t = m.get('topic')
        by_topic.setdefault(t, []).append({'id': m['id'], 'weight': m.get('weight', 0), 'base_weight': m.get('base_weight', m.get('weight', 0)), 'peak_E': m.get('peak_E', 0), 'terminal_E': m.get('terminal_E', 0)})
        # 索引3 = 证伪重要性时间：按时间顺序，每条 = “条件, 峰, 终”
        by_condition_peak_terminal.append({'time': (m.get('R') or {}).get('ts') or m.get('ts'), 'seq': i, 'condition': m.get('condition') or 'no prior',
                                           'peak': m.get('peak_E', 0), 'terminal': m.get('terminal_E', 0), 'E': m.get('E', 0),
                                           'importance': m.get('weight', 0), 'falsify_when': m.get('falsify_when'), 'id': m['id'], 'topic': t})
    last_of_topic = {}
    for m in mem: last_of_topic[m.get('topic')] = m['id']
    for t, arr in by_topic.items():
        for x in arr: x['terminal'] = (x['id'] == last_of_topic.get(t))
    files = {'index1_organ.json': by_organ, 'index2_topic.json': by_topic, 'index3_condition_peak_terminal.json': by_condition_peak_terminal}
    for name, obj in files.items():
        json.dump(obj, open(os.path.join(IDX, name), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump({'generated_at': time.strftime('%Y-%m-%dT%H:%M:%S'), 'entries': len(mem), 'indexes': list(files.keys())}, open(os.path.join(IDX, '_meta.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return {'entries': len(mem), 'indexes': list(files.keys())}

def retrieve_by_organ(organ, k=5):
    organ = organ or '海马体'
    m = read_jsonl(MEM_FILE)
    arr = [x for x in m if organ in (x.get('organs') or [])]
    arr.sort(key=lambda x: -float(x.get('weight') or 0))
    return arr[:k]

def terminal_of(topic):
    arr = read_jsonl(MEM_FILE)
    t = [x for x in arr if x.get('topic') == topic]
    return t[-1] if t else None



def _task_of_text(text):
    import re
    m = re.search(r'T\d{4}', text or '')
    return ('task:' + m.group(0)) if m else None

def retrieve_by_terminal(query, top=1):
    """终 = 最近时间索引（入口）；峰 = 对比 E 最大（内容）。从终进 → 到峰，不再翻一堆。
    返回：每个匹配话题的 {topic, terminal:{id,time,E}, peak:{id,E,condition,falsify_when}}"""
    mem = read_jsonl(MEM_FILE)
    if not mem: return []
    import re
    mt = re.search(r'T\d{4}', query or '')
    out = []
    groups = []
    if mt:
        arr = [m for m in mem if m.get('task_id') == mt.group(0)]
        if arr: groups.append(arr)
    else:
        q = (query or '').lower()
        topics = []
        for m in mem:
            if m.get('topic') not in topics and any(w and w.lower() in q for w in (m.get('condition') or '').split()[:8]): topics.append(m.get('topic'))
        for t in topics[:top]:
            arr = [m for m in mem if m.get('topic') == t]
            if arr: groups.append(arr)
    for arr in groups:
        terminal = arr[-1]  # 终：最近时间索引/入口
        peak = max(arr, key=lambda m: (float(m.get('E') or 0.0), m.get('peak_E') or 0.0))  # 峰：对比最大
        out.append({'topic': terminal.get('topic'), 'terminal': {'id': terminal.get('id'), 'time': (terminal.get('R') or {}).get('ts'), 'E': terminal.get('E'), 'condition': terminal.get('condition')}, 'peak': {'id': peak.get('id'), 'E': peak.get('E'), 'condition': peak.get('condition'), 'falsify_when': peak.get('falsify_when')}})
    return out

STATE_FILE = os.path.join(MEM, 'state.json')

def load_state():
    if not os.path.isfile(STATE_FILE): return {'active_topic': None, 'temperature': 1.0, 'bias': 1.0, 'updated_at': None}
    try: return json.load(open(STATE_FILE, encoding='utf-8'))
    except Exception: return {'active_topic': None, 'temperature': 1.0, 'bias': 1.0, 'updated_at': None}

def _save_state(st):
    os.makedirs(MEM, exist_ok=True)
    json.dump(st, open(STATE_FILE, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return st

def set_active_topic(topic, temperature=1.0, bias=1.0):
    """当前在用话题的相对偏向；temperature 随话题调整（越低越尖/越偏向当前话题）。不改 memory.jsonl 的静态权重。"""
    return _save_state({'active_topic': topic, 'temperature': float(temperature), 'bias': float(bias), 'updated_at': time.strftime('%Y-%m-%dT%H:%M:%S')})

def add_topic_temperature(topic, temperature):
    st = load_state(); temps = st.get('topic_temperature') or {}; temps[topic] = float(temperature); st['topic_temperature'] = temps; st['updated_at'] = time.strftime('%Y-%m-%dT%H:%M:%S'); return _save_state(st)

def settle():
    """整理（digest）后清空 active 偏向 → 所有条目的相对偏向归零，分数恢复为静态 base_weight。"""
    return _save_state({'active_topic': None, 'temperature': 1.0, 'bias': 1.0, 'updated_at': time.strftime('%Y-%m-%dT%H:%M:%S')})

def effective_score(m, st=None):
    st = st if st is not None else load_state()
    base = float(m.get('base_weight', m.get('weight')) or 0.0)
    if st.get('active_topic') and m.get('topic') == st.get('active_topic'):
        t = max(1e-6, float(st.get('temperature') or 1.0))
        return base + float(st.get('bias') or 1.0) / t
    return base

def rank_memory(organ=None, k=5):
    st = load_state(); mem = read_jsonl(MEM_FILE)
    if organ: mem = [m for m in mem if organ in (m.get('organs') or [])]
    mem = sorted(enumerate(mem), key=lambda x: (-effective_score(x[1], st), -x[0]))
    return [{'id': m['id'], 'topic': m.get('topic'), 'organs': m.get('organs'), 'base_weight': m.get('base_weight', m.get('weight', 0)), 'effective_score': round(effective_score(m, st), 4), 'terminal_E': m.get('terminal_E', 0)} for _, m in mem[:k]]

if __name__ == '__main__':
    import sys as _sys
    if len(_sys.argv) > 1 and _sys.argv[1] == 'set':
        print(json.dumps(set_active_topic(_sys.argv[2], float(_sys.argv[3]) if len(_sys.argv) > 3 else 1.0), ensure_ascii=False))
    elif len(_sys.argv) > 1 and _sys.argv[1] == 'settle':
        print(json.dumps(settle(), ensure_ascii=False))
    elif len(_sys.argv) > 1 and _sys.argv[1] == 'rank':
        print(json.dumps(rank_memory(_sys.argv[2] if len(_sys.argv) > 2 and _sys.argv[2] != '-' else None), ensure_ascii=False, indent=1))
    elif len(_sys.argv) > 1 and _sys.argv[1] == 'state':
        print(json.dumps(load_state(), ensure_ascii=False))
    elif len(_sys.argv) > 1 and _sys.argv[1] == 'terminal':
        print(json.dumps(retrieve_by_terminal(' '.join(_sys.argv[2:])), ensure_ascii=False, indent=1))
    else:
        print(json.dumps(ingest_all(), ensure_ascii=False))