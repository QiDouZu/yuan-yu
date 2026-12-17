#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""grow_cycle.py — 多轮补全：对一批代码沙箱任务逐个跑 workbench（真实槽位: 学生→失败才教师→沙箱验证），每轮后本地 digest 出候选条例。
不自动接受条例（判对错留给阿余/教师）。运行：python grow_cycle.py [T0001,T0006,...]"""
import os, sys, subprocess, json, time
HERE = os.path.dirname(os.path.abspath(__file__))
PY = r'D:\大肥鱼工作区\研究\cuda_env_20261212\venv\Scripts\python.exe'
WB = os.path.join(HERE, 'workbench_real.py')
RC = os.path.join(HERE, 'rule_cycle.py')

def run(cmd, timeout=600):
    env = dict(os.environ); env['PYTHONIOENCODING'] = 'utf-8'
    return subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env, timeout=timeout)

def main():
    tasks = sys.argv[1].split(',') if len(sys.argv) > 1 else ['T0001','T0006','T0007','T0010','T0011','T0013','T0014','T0015']
    t0 = time.time(); rows = []
    for tid in tasks:
        try:
            r = run([PY, WB, tid, '--json'])
            lines = [l for l in (r.stdout or '').split('\n') if l.strip()]
            ep = None
            for l in reversed(lines):
                try:
                    j = json.loads(l)
                    if isinstance(j, dict) and j.get('gap'): ep = j; break
                except Exception: pass
            if ep is None:
                rows.append({'task': tid, 'error': 'no episode', 'exit': r.returncode, 'tail': (r.stderr or r.stdout or '')[-200:]}); print(json.dumps(rows[-1], ensure_ascii=False), flush=True); continue
            rows.append({'task': tid, 'gap': ep.get('gap'), 'student_ok': ep.get('student_ok'), 'teacher_ok': ep.get('teacher_ok'), 'recommendation': ep.get('recommendation'), 'answered_by': ep.get('teacher_slot') if ep.get('teacher_ok') else 'student', 'rules_used': [x.get('id') for x in (ep.get('rules_used') or [])]})
            print(json.dumps(rows[-1], ensure_ascii=False), flush=True)
        except Exception as e:
            rows.append({'task': tid, 'error': str(e)[:200]}); print(json.dumps(rows[-1], ensure_ascii=False), flush=True)
        try:
            d = run([PY, RC, 'digest'], timeout=60)
            dl = [l for l in (d.stdout or '').split('\n') if l.strip()]
            if dl: print('  digest: ' + dl[-1][:200], flush=True)
        except Exception as e: print('  digest err ' + str(e)[:120], flush=True)
    out = os.path.join(HERE, 'out_real', 'grow_cycle_last.json')
    json.dump({'ts': time.strftime('%Y-%m-%dT%H:%M:%S'), 'elapsed_s': round(time.time()-t0, 1), 'rows': rows}, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('DONE ' + out + ' elapsed=' + str(round(time.time()-t0, 1)))

if __name__ == '__main__': main()
