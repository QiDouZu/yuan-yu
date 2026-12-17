import concurrent.futures as cf, json, os, re, subprocess, sys, time
ROOT = r'D:\大肥鱼工作区\元语'
OUT = os.path.join(ROOT, 'audit', 'recheck_20261218')
os.makedirs(os.path.join(OUT, 'logs'), exist_ok=True)
LEAN = r'D:\大肥鱼工作区\_down\elan-home\toolchains\leanprover--lean4---v4.36.0\bin\lean.exe'
BASE = r'D:\大肥鱼工作区\_down\mathlib4-v4.36.0'
paths = [os.path.join(BASE, '.lake', 'build', 'lib', 'lean')]
pkgdir = os.path.join(BASE, '.lake', 'packages')
for p in sorted(os.listdir(pkgdir)):
    b = os.path.join(pkgdir, p, '.lake', 'build', 'lib', 'lean')
    if os.path.isdir(b): paths.append(b)
env = dict(os.environ)
env['LEAN_PATH'] = ';'.join(paths)
env['PYTHONIOENCODING'] = 'utf-8'
env['PYTHONUTF8'] = '1'
files = sorted(f for f in os.listdir(os.path.join(ROOT, 'lean_audit')) if f.endswith('.lean'))
FORB = re.compile(r"(?<![\w'])(sorry|admit|axiom)(?![\w'])")
THM = re.compile(r'^theorem\s+(\S+)', re.M)
def run(f):
    src = open(os.path.join(ROOT, 'lean_audit', f), encoding='utf-8').read()
    thms = THM.findall(src)
    forb = FORB.findall(src)
    t0 = time.time()
    try:
        p = subprocess.run([LEAN, os.path.join(ROOT, 'lean_audit', f)], cwd=ROOT, env=env, capture_output=True, timeout=900)
        ms = int((time.time()-t0)*1000)
        out = p.stdout.decode('utf-8', 'replace'); err = p.stderr.decode('utf-8', 'replace')
        code = p.returncode
    except subprocess.TimeoutExpired:
        ms = int((time.time()-t0)*1000); out = ''; err = 'TIMEOUT 900s'; code = -999
    with open(os.path.join(OUT, 'logs', f + '.log'), 'w', encoding='utf-8') as fh:
        fh.write('exit=%d ms=%d\n' % (code, ms)); fh.write(out); fh.write('\n--stderr--\n'); fh.write(err)
    return {'file': f, 'exit': code, 'ms': ms, 'theorems': len(thms), 'theorem_names': thms, 'forbidden': forb, 'stderr_head': err[:400]}
results = []
with cf.ThreadPoolExecutor(max_workers=3) as ex:
    for r in ex.map(run, files):
        results.append(r)
        print('%s exit=%d %dms thm=%d' % (r['file'], r['exit'], r['ms'], r['theorems']), flush=True)
with open(os.path.join(OUT, 'recompile_results.json'), 'w', encoding='utf-8') as fh:
    json.dump({'lean_version': '4.36.0', 'lean_path_segments': len(paths), 'generated_local': time.strftime('%Y-%m-%dT%H:%M:%S'), 'workers': 3, 'results': results}, fh, ensure_ascii=False, indent=1)
with open(os.path.join(OUT, 'recompile_results.tsv'), 'w', encoding='utf-8') as fh:
    fh.write('file\texit\tms\ttheorems\tforbidden\n')
    for r in results:
        fh.write('%s\t%d\t%d\t%d\t%s\n' % (r['file'], r['exit'], r['ms'], r['theorems'], ','.join(r['forbidden'])))
ok = sum(1 for r in results if r['exit'] == 0)
print('SUMMARY %d/%d exit0; total theorems=%d' % (ok, len(results), sum(r['theorems'] for r in results)), flush=True)