import os, subprocess, time, json
ROOT = r'D:\大肥鱼工作区\元语'
BD = os.path.join(ROOT, 'bridge_20261218')
os.makedirs(os.path.join(BD, 'logs'), exist_ok=True)
LEAN = r'D:\大肥鱼工作区\_down\elan-home\toolchains\leanprover--lean4---v4.36.0\bin\lean.exe'
BASE = r'D:\大肥鱼工作区\_down\mathlib4-v4.36.0'
paths = [os.path.join(BASE, '.lake', 'build', 'lib', 'lean')]
for p in sorted(os.listdir(os.path.join(BASE, '.lake', 'packages'))):
    b = os.path.join(BASE, '.lake', 'packages', p, '.lake', 'build', 'lib', 'lean')
    if os.path.isdir(b): paths.append(b)
env = dict(os.environ); env['LEAN_PATH'] = ';'.join(paths)
res = []
for f in ['BridgeLn2.lean', 'BridgeAccel.lean', 'BridgeObserver.lean']:
    t0 = time.time()
    p = subprocess.run([LEAN, os.path.join(BD, f)], cwd=ROOT, env=env, capture_output=True, timeout=900)
    ms = int((time.time()-t0)*1000)
    out = p.stdout.decode('utf-8','replace'); err = p.stderr.decode('utf-8','replace')
    open(os.path.join(BD, 'logs', f + '.log'), 'w', encoding='utf-8').write('exit=%d ms=%d\n' % (p.returncode, ms) + out + '\n--stderr--\n' + err)
    res.append({'file': f, 'exit': p.returncode, 'ms': ms})
    print('%s exit=%d %dms' % (f, p.returncode, ms), flush=True)
    if err.strip(): print(err[:1500], flush=True)
json.dump(res, open(os.path.join(BD, 'compile_results.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)