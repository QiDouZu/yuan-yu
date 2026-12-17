#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""compile_coupling_bell_loss.py — 编译 CouplingBellLoss.lean（import MetaModel）

步骤：先把 MetaModel.lean 用 lean -o 编到系统临时目录的 MetaModel.olean；
     再以临时目录为 LEAN_PATH 首段编译 CouplingBellLoss.lean；日志写 logs/CouplingBellLoss.lean.log。
"""
import os, shutil, subprocess, sys, time
ROOT = r'D:\大肥鱼工作区\元语'
BD = os.path.join(ROOT, 'bridge_20261218')
LEAN = r'D:\大肥鱼工作区\_down\elan-home\toolchains\leanprover--lean4---v4.36.0\bin\lean.exe'
BASE = r'D:\大肥鱼工作区\_down\mathlib4-v4.36.0'
paths = [os.path.join(BASE, '.lake', 'build', 'lib', 'lean')]
for p in sorted(os.listdir(os.path.join(BASE, '.lake', 'packages'))):
    b = os.path.join(BASE, '.lake', 'packages', p, '.lake', 'build', 'lib', 'lean')
    if os.path.isdir(b): paths.append(b)
env = dict(os.environ); env['LEAN_PATH'] = ';'.join(paths)

def main():
    tmp = os.path.join(BD, '_olean_tmp')
    shutil.rmtree(tmp, ignore_errors=True)
    os.makedirs(tmp, exist_ok=True)
    t0 = time.time()
    p = subprocess.run([LEAN, '-o', os.path.join(tmp, 'MetaModel.olean'), os.path.join(BD, 'MetaModel.lean')], cwd=ROOT, env=env, capture_output=True, timeout=900)
    print('MetaModel olean exit=%d %dms' % (p.returncode, int((time.time()-t0)*1000)), flush=True)
    if p.returncode != 0:
        print(p.stdout.decode('utf-8','replace')[-1500:]); print(p.stderr.decode('utf-8','replace')[-800:]); return 1
    env2 = dict(env); env2['LEAN_PATH'] = tmp + ';' + env['LEAN_PATH']
    t0 = time.time()
    p = subprocess.run([LEAN, os.path.join(BD, 'CouplingBellLoss.lean')], cwd=ROOT, env=env2, capture_output=True, timeout=900)
    ms = int((time.time()-t0)*1000)
    out = p.stdout.decode('utf-8','replace'); err = p.stderr.decode('utf-8','replace')
    open(os.path.join(BD, 'logs', 'CouplingBellLoss.lean.log'), 'w', encoding='utf-8').write('exit=%d ms=%d\n' % (p.returncode, ms) + out + '\n--stderr--\n' + err)
    print('CouplingBellLoss exit=%d %dms' % (p.returncode, ms), flush=True)
    shutil.rmtree(tmp, ignore_errors=True)
    if p.returncode != 0: print(out[-2500:]); print(err[-1000:])
    return p.returncode

if __name__ == '__main__':
    sys.exit(main())