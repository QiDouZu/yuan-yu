#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""compile_collatz_finite.py — 编译 CollatzFinite.lean（import MetaModel + native_decide）"""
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
tmp = os.path.join(BD, '_olean_tmp')
shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp, exist_ok=True)
t0 = time.time()
p = subprocess.run([LEAN, '-o', os.path.join(tmp, 'MetaModel.olean'), os.path.join(BD, 'MetaModel.lean')], cwd=ROOT, env=env, capture_output=True, timeout=900)
print('MetaModel olean exit=%d %dms' % (p.returncode, int((time.time()-t0)*1000)), flush=True)
if p.returncode != 0: print(p.stdout.decode('utf-8','replace')[-1000:]); sys.exit(1)
env2 = dict(env); env2['LEAN_PATH'] = tmp + ';' + env['LEAN_PATH']
t0 = time.time()
p = subprocess.run([LEAN, os.path.join(BD, 'CollatzFinite.lean')], cwd=ROOT, env=env2, capture_output=True, timeout=1800)
ms = int((time.time()-t0)*1000)
out = p.stdout.decode('utf-8','replace'); err = p.stderr.decode('utf-8','replace')
open(os.path.join(BD, 'logs', 'CollatzFinite.lean.log'), 'w', encoding='utf-8').write('exit=%d ms=%d\n' % (p.returncode, ms) + out + '\n--stderr--\n' + err)
print('CollatzFinite exit=%d %dms' % (p.returncode, ms), flush=True)
if p.returncode != 0: print(out[-3000:]); print(err[-1000:])
shutil.rmtree(tmp, ignore_errors=True)
sys.exit(p.returncode)