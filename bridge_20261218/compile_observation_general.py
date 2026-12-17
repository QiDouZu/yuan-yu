#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""compile_observation_general.py — 编译 ObservationGeneral.lean（L1 一般化）并写 logs/ObservationGeneral.lean.log"""
import os, subprocess, time
ROOT = r'D:\大肥鱼工作区\元语'
BD = os.path.join(ROOT, 'bridge_20261218')
LEAN = r'D:\大肥鱼工作区\_down\elan-home\toolchains\leanprover--lean4---v4.36.0\bin\lean.exe'
BASE = r'D:\大肥鱼工作区\_down\mathlib4-v4.36.0'
paths = [os.path.join(BASE, '.lake', 'build', 'lib', 'lean')]
for p in sorted(os.listdir(os.path.join(BASE, '.lake', 'packages'))):
    b = os.path.join(BASE, '.lake', 'packages', p, '.lake', 'build', 'lib', 'lean')
    if os.path.isdir(b): paths.append(b)
env = dict(os.environ); env['LEAN_PATH'] = ';'.join(paths)
f = 'ObservationGeneral.lean'
t0 = time.time()
p = subprocess.run([LEAN, os.path.join(BD, f)], cwd=ROOT, env=env, capture_output=True, timeout=900)
ms = int((time.time()-t0)*1000)
out = p.stdout.decode('utf-8','replace'); err = p.stderr.decode('utf-8','replace')
open(os.path.join(BD, 'logs', f + '.log'), 'w', encoding='utf-8').write('exit=%d ms=%d\n' % (p.returncode, ms) + out + '\n--stderr--\n' + err)
print('%s exit=%d %dms' % (f, p.returncode, ms), flush=True)
if p.returncode != 0:
    print(out[-3000:]); print(err[-1500:])