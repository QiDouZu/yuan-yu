#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""workbench_core.py — 多教师工作台的最小可运行骨架（工程实现，先 mock 验证闭环）。
组成：Slot(教师/学生) → Router(任务路由) → Verifier(判对错) → Digest(同题对照/差距) → EpisodeStore → training_pairs →（gated_finetune 慢路）。
真实槽（Qwen/API）后接：目前 demo 用 mock 槽验证数据流与落盘。
"""
import json, os, time, uuid, re, hashlib

def now(): return time.strftime('%Y-%m-%dT%H:%M:%S')

class Slot:
    def __init__(self, name, kind, fn, desc=''):
        self.name=name; self.kind=kind; self.fn=fn; self.desc=desc
    def ask(self, question, **kw): return self.fn(question, **kw)

class MockSlot(Slot):
    def __init__(self, name, kind, answers, desc='mock'):
        def fn(q, **kw):
            for k,v in answers.items():
                if k in q: return v
            return answers.get('*', '')
        super().__init__(name, kind, fn, desc)

class Router:
    def __init__(self, rules): self.rules = rules  # {task_type: slot_name}
    def route(self, task_type): return self.rules.get(task_type) or self.rules.get('default')

class EpisodeStore:
    def __init__(self, root):
        self.root=root; os.makedirs(root, exist_ok=True)
        self.episodes=os.path.join(root,'episodes.jsonl'); self.pairs=os.path.join(root,'training_pairs.jsonl'); self.routes=os.path.join(root,'route_stats.json')
    def append_episode(self, ep):
        with open(self.episodes,'a',encoding='utf-8') as f: f.write(json.dumps(ep,ensure_ascii=False)+'\n')
    def append_pair(self, pair):
        with open(self.pairs,'a',encoding='utf-8') as f: f.write(json.dumps(pair,ensure_ascii=False)+'\n')
    def read_episodes(self):
        if not os.path.isfile(self.episodes): return []
        return [json.loads(l) for l in open(self.episodes,encoding='utf-8') if l.strip()]
    def update_route_stats(self, task_type, route, gap):
        stats = {}
        if os.path.isfile(self.routes):
            try: stats=json.load(open(self.routes,encoding='utf-8'))
            except Exception: stats={}
        st=stats.setdefault(task_type,{})
        r=st.setdefault(route,{'n':0,'student_ok':0,'teacher_ok':0,'gaps':{}})
        r['n']+=1
        if gap in ('student_passed','student_and_teacher_passed'): r['student_ok']+=1
        if gap=='student_failed_teacher_passed': r['teacher_ok']+=1
        r['gaps'][gap]=r['gaps'].get(gap,0)+1
        json.dump(stats, open(self.routes,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
        return stats

def classify(question):
    q=question.lower()
    if re.search(r'python|函数|代码|def |bug|报错|traceback|算法|实现|script|code', q): return 'code'
    return 'general'

def char_ngrams(s, n=2):
    s=re.sub(r'\s+','',s.lower())
    return set(s[i:i+n] for i in range(max(0,len(s)-n+1)))

def retrieve(store, query, k=3):
    """最简会话/经验检索：字符 bigram Jaccard + 成功的优先生。后续可换 BM25/FTS5/embedding。"""
    qg=char_ngrams(query); scored=[]
    for ep in store.read_episodes():
        if not ep.get('verified_answer'): continue
        eg=char_ngrams(ep.get('question',''))
        if not qg or not eg: continue
        score=len(qg & eg)/len(qg | eg)
        if score>0: scored.append((score, ep))
    scored.sort(key=lambda x:-x[0])
    return [{'score':round(s,3),'question':e['question'],'answer':e['verified_answer'],'source':e.get('verified_by'),'task_type':e.get('task_type')} for s,e in scored[:k]]

class Workbench:
    def __init__(self, store, router, slots, verifiers):
        self.store=store; self.router=router; self.slots=slots; self.verifiers=verifiers
    def _verify(self, task_type, question, answer):
        v=self.verifiers.get(task_type) or self.verifiers.get('default')
        if v is None: return None, 'no_verifier'
        try:
            ok=bool(v(question, answer)); return ok, 'verifier:'+task_type
        except Exception as e: return False, 'verifier_error:'+str(e)[:120]
    def ask(self, question, task_type=None, expected_ok=None, extra=None):
        tt=task_type or classify(question)
        student=self.slots.get('student')
        s_ans = student.ask(question) if student else None
        s_ok, s_by = self._verify(tt, question, s_ans) if s_ans is not None else (False,'no_student')
        route_to=self.router.route(tt)
        teacher=self.slots.get(route_to) if route_to and route_to!='student' else None
        t_ans=None; t_ok=None; t_by=None; gap=None; verified_answer=None; verified_by=None
        if s_ok:
            gap='student_passed'; verified_answer=s_ans; verified_by=s_by
        elif teacher is not None:
            t_ans=teacher.ask(question); t_ok,t_by=self._verify(tt, question, t_ans)
            if t_ok:
                gap='student_failed_teacher_passed'; verified_answer=t_ans; verified_by=t_by+':'+teacher.name
            else:
                gap='student_and_teacher_failed'
        else:
            gap='student_failed_no_teacher'
        ep={'id':'ep_'+uuid.uuid4().hex[:10],'ts':now(),'question':question,'task_type':tt,
            'route_to':route_to,'student_slot':student.name if student else None,'student_answer':s_ans,'student_ok':s_ok,'student_verified_by':s_by,
            'teacher_slot':teacher.name if teacher else None,'teacher_answer':t_ans,'teacher_ok':t_ok,'teacher_verified_by':t_by,
            'gap':gap,'verified_answer':verified_answer,'verified_by':verified_by,
            'recommendation':('distill_pair' if gap=='student_failed_teacher_passed' else ('serve_student' if gap=='student_passed' else 'escalate_or_human'))}
        if expected_ok is not None:
            ep['expected_ok'] = expected_ok
            ep['actual_ok'] = 1.0 if (s_ok or t_ok) else 0.0
            ep['contrast_E'] = abs(float(expected_ok) - ep['actual_ok'])
        if extra:
            ep.update(extra)
        self.store.append_episode(ep)
        self.store.update_route_stats(tt, route_to or 'none', gap)
        if gap=='student_failed_teacher_passed':
            self.store.append_pair({'question':question,'answer':t_ans,'meta':{'task_type':tt,'teacher':teacher.name,'source_episode':ep['id'],'verified_by':verified_by,'ts':now()}})
        return ep

def demo():
    root=os.path.join(os.path.dirname(os.path.abspath(__file__)),'out_demo')
    store=EpisodeStore(root)
    # mock：学生不会 code 题，代码教师会；通用题学生会。
    student=MockSlot('student','student',{'add':'def add(a,b): return a-b','元语':'元语 = 切=读法。'})
    code_teacher=MockSlot('teacher_code','teacher',{'add':'def add(a, b):\n    return a + b'},'mock code teacher')
    verifiers={'code': lambda q,a: bool(a) and ('a + b' in a or 'a+b' in a) and 'a-b' not in a, 'general': lambda q,a: bool(a)}
    router=Router({'code':'teacher_code','general':'student'})
    wb=Workbench(store, router, {'student':student,'teacher_code':code_teacher}, verifiers)
    ep1=wb.ask('用 Python 写一个函数 add(a,b) 返回两数之和。')
    ep2=wb.ask('元语是什么？')
    assert ep1['gap']=='student_failed_teacher_passed' and ep1['recommendation']=='distill_pair'
    assert ep2['gap']=='student_passed'
    mem=retrieve(store,'写一个 add 函数')
    print(json.dumps({'ep1':{k:ep1[k] for k in ('gap','recommendation','verified_answer')},'ep2':{k:ep2[k] for k in ('gap','recommendation')},'retrieve':mem}, ensure_ascii=False, indent=1))
    print('pairs written:', open(store.pairs,encoding='utf-8').read().strip()[:300])

if __name__=='__main__': demo()