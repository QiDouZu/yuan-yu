import os, subprocess, time, hashlib
ROOT = r'D:\大肥鱼工作区\元语'
LEAN = r'D:\大肥鱼工作区\_down\elan-home\toolchains\leanprover--lean4---v4.36.0\bin\lean.exe'
BASE = r'D:\大肥鱼工作区\_down\mathlib4-v4.36.0'
paths = [os.path.join(BASE, '.lake', 'build', 'lib', 'lean')]
for p in sorted(os.listdir(os.path.join(BASE, '.lake', 'packages'))):
    b = os.path.join(BASE, '.lake', 'packages', p, '.lake', 'build', 'lib', 'lean')
    if os.path.isdir(b): paths.append(b)
env = dict(os.environ); env['LEAN_PATH'] = ';'.join(paths)
oleans = [
  os.path.join(BASE, '.lake', 'build', 'lib', 'lean', 'Mathlib', 'AlgebraicTopology', 'SimplicialSet', 'AnodyneExtensions', 'IsUniquelyCodimOneFace.olean.private'),
  os.path.join(BASE, '.lake', 'build', 'lib', 'lean', 'Mathlib', 'Algebra', 'Order', 'Group', 'Pointwise', 'Bounds.olean'),
]
for o in oleans:
    print('olean exists=%s size=%s : %s' % (os.path.isfile(o), os.path.getsize(o) if os.path.isfile(o) else '-', os.path.basename(o)))
for f in ['MountInvariant.lean', 'MutualReference.lean']:
    t0 = time.time()
    p = subprocess.run([LEAN, os.path.join(ROOT, 'lean_audit', f)], cwd=ROOT, env=env, capture_output=True, timeout=900)
    ms = int((time.time()-t0)*1000)
    print('RETRY %s exit=%d %dms' % (f, p.returncode, ms))
    err = p.stderr.decode('utf-8','replace'); out = p.stdout.decode('utf-8','replace')
    if out.strip(): print('  stdout:', out[:600])
    if err.strip(): print('  stderr:', err[:600])
    with open(os.path.join(ROOT, 'audit', 'recheck_20261218', 'logs', f + '.retry.log'), 'w', encoding='utf-8') as fh:
        fh.write('exit=%d ms=%d\n' % (p.returncode, ms)); fh.write(out); fh.write('\n--stderr--\n'); fh.write(err)
for d in [r'D:\大肥鱼工作区\研究\孪生脑_独立_20261218', r'D:\大肥鱼工作区\研究\元计算_独立_20261218']:
    print('dir exists=%s : %s' % (os.path.isdir(d), d))