#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""workbench_real.py — 真实槽位的多教师工作台 demo：
Student = Qwen2.5-1.5B-Instruct + qwen_lora.pt（LoRA）
TeacherBase = Qwen2.5-1.5B-Instruct（无 LoRA）
Verifier = 代码沙箱 grade.run_task（隐藏测试）
任务：T0004（学生此前实测失败、无 LoRA 基座实测通过）→ 应产出 student_failed_teacher_passed + 蒸馏对。
"""
import os, sys, subprocess, re, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from workbench_core import Slot, Router, EpisodeStore, Workbench, retrieve, classify
from rule_cycle import search as search_rules

PY = r'D:\大肥鱼工作区\研究\cuda_env_20261212\venv\Scripts\python.exe'
BRIDGE = r'D:\大肥鱼工作区\研究\DSH插件_二次消化_20261215\dsh-meta-matrix\qwen_bridge.py'
SANDBOX_DIR = r'D:\大肥鱼工作区\研究\代码沙箱_20261212'
STUDENT_LORA = r'D:\大肥鱼工作区\蒸馏\dsh-meta-matrix\qwen_lora\qwen_lora.pt'
sys.path.insert(0, SANDBOX_DIR)
import grade as G
from sandbox.sandbox import Sandbox

class SubprocessSlot(Slot):
    def __init__(self, name, kind, extra_args, desc=''):
        self.extra = extra_args
        super().__init__(name, kind, self._ask, desc)
    def _ask(self, question, **kw):
        args = [PY, BRIDGE, 'generate', '--prompt', question, '--max-new', '300', '--temperature', '0'] + self.extra
        env = dict(os.environ); env['PYTHONIOENCODING'] = 'utf-8'
        r = subprocess.run(args, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env, timeout=600)
        lines = [l for l in (r.stdout or '').split('\n') if l.strip()]
        for l in reversed(lines):
            try:
                j = json.loads(l)
                if 'text' in j: return j['text']
            except Exception: pass
        raise RuntimeError('qwen_bridge failed: ' + (r.stderr or r.stdout or '')[-400:])

def extract_code(text):
    m = re.search(r'```(?:python)?\s*\n(.*?)\n?```', text or '', re.S)
    return (m.group(1) if m else (text or '')).strip() + '\n'

_sb = Sandbox(r'D:\大肥鱼工作区\_tmp_meta\wb_real_sb', timeout=10.0, mem_mb=256)
def verifier_code(question, answer):
    m = re.search(r'T\d{4}', question or '')
    if not m: return False
    tdir = os.path.join(SANDBOX_DIR, 'tasks', m.group(0))
    if not os.path.isdir(tdir): return False
    task = G.load(tdir)
    code = extract_code(answer)
    if not code.strip(): return False
    row = G.run_task(_sb, tdir, task, code, 'wb')
    return bool(row.get('ok'))

def main():
    out = os.path.join(HERE, 'out_real')
    store = EpisodeStore(out)
    student = SubprocessSlot('student', 'student', ['--lora', STUDENT_LORA], 'Qwen2.5-1.5B + qwen_lora.pt')
    teacher = SubprocessSlot('teacher_base', 'teacher', ['--no-lora'], 'Qwen2.5-1.5B-Instruct without LoRA')
    router = Router({'code': 'teacher_base', 'general': None})
    wb = Workbench(store, router, {'student': student, 'teacher_base': teacher}, {'code': verifier_code})
    pos = [a for a in sys.argv[1:] if not a.startswith('--')]
    tid = pos[0] if pos else 'T0004'
    tdir = os.path.join(SANDBOX_DIR, 'tasks', tid)
    spec = open(os.path.join(tdir, 'spec.md'), encoding='utf-8').read()[:1500]
    base_q = '请解答代码沙箱任务 ' + tid + '。只输出 Python 代码块。\n\n' + spec
    hits = search_rules(base_q, k=2)
    rule_ctx = ''
    if hits:
        lines = []
        for h in hits:
            r = h['rule']
            lines.append('- ' + r['rule'] + (('\n  参考已验证解答：\n' + r['hint']) if r.get('hint') else ''))
        rule_ctx = '\n\n【已审核条例补充（本地事后消化 → 阿余判对错 → 检索命中）】\n' + '\n'.join(lines)
    q = base_q + rule_ctx
    ep = wb.ask(q)
    ep['rules_used'] = [{'id': h['rule']['id'], 'score': h['score'], 'action': h['rule']['action']} for h in hits]
    if '--json' in sys.argv:
        print(json.dumps(ep, ensure_ascii=False)); return
    print(json.dumps({'id': ep['id'], 'task_type': ep['task_type'], 'route_to': ep['route_to'], 'student_ok': ep['student_ok'], 'teacher_slot': ep['teacher_slot'], 'teacher_ok': ep['teacher_ok'], 'gap': ep['gap'], 'recommendation': ep['recommendation'], 'verified_by': ep['verified_by'], 'teacher_answer_head': (ep['teacher_answer'] or '')[:160]}, ensure_ascii=False, indent=1))
    mem = retrieve(store, 'T0004 kappa')
    print('retrieved:', json.dumps(mem[:1], ensure_ascii=False)[:400])

if __name__ == '__main__':
    main()
