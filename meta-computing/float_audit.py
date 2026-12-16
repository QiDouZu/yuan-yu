# -*- coding: utf-8 -*-
"""float_audit v2 — 浮点有无审计器（剥离注释/字符串后计数，避免误判）。

二元判定：无浮点(结构形式) vs 有浮点(经验数值/数值核)。
先剥 # 注释、'''...'''/\"\"\"...\"\"\"/'...'/\"...\" 字符串，再数 float(/np./math./字面量/Fraction。
"""
import os, re, sys, json

def strip_comments_strings(text):
    # 剥离块字符串
    text = re.sub(r'(""".*?"""|\'\'\'.*?\'\'\')', '', text, flags=re.S)
    # 剥离行注释
    text = re.sub(r'#[^\n]*', '', text)
    # 剥离单行字符串
    text = re.sub(r'(\'(?:\\.|[^\'\\])*\'|\"(?:\\.|[^\"\\])*\")', '', text)
    return text

def audit(path, raw):
    t = strip_comments_strings(raw)
    float_call = len(re.findall(r'\bfloat\(', t))
    float_lit  = len(re.findall(r'(?<![\w.])\d+\.\d+(?:e[-+]?\d+)?', t))
    numpy      = len(re.findall(r'\bnp\.|import numpy', t))
    math       = len(re.findall(r'\bmath\.', t))
    fraction   = len(re.findall(r'\bFraction\b', t))
    exact_marker = ('exact' in os.path.basename(path).lower()
                    or '区间' in raw or '夹逼' in raw or '余项界' in raw
                    or '向外' in raw or '格点' in raw or '严格' in raw)
    if numpy > 0 and fraction == 0:
        v = '有浮点(numpy核)'
    elif float_call > 0 and fraction == 0 and math > 0:
        v = '有浮点(math核)'
    elif float_call == 0 and numpy == 0 and math == 0:
        v = '无浮点'
    elif fraction > 0 and exact_marker:
        v = '无浮点(严格区间,float仅对照)'
    elif fraction > 0:
        v = '无浮点(结构,float仅显示)'
    else:
        v = '混合(需查)'
    return {'file': os.path.basename(path), 'verdict': v,
            'float_call': float_call, 'float_lit': float_lit,
            'numpy': numpy, 'math': math, 'fraction': fraction}

def scan(root):
    rows = []
    for dp, _, fns in os.walk(root):
        if '__pycache__' in dp or '参考' in dp or '.venv' in dp or 'archive' in dp:
            continue
        for fn in sorted(fns):
            if not fn.endswith('.py'): continue
            p = os.path.join(dp, fn)
            try: raw = open(p, encoding='utf-8', errors='replace').read()
            except Exception: continue
            rows.append(audit(p, raw))
    return rows

if __name__ == '__main__':
    roots = sys.argv[1:] or [r'D:\大肥鱼工作区\研究\底层重建_20261216',
                             r'D:\大肥鱼工作区\研究\孪生脑_独立_20261218']
    rows = []
    for r0 in roots: rows += scan(r0)
    nof = [r for r in rows if r['verdict'].startswith('无浮点')]
    haf = [r for r in rows if r['verdict'].startswith('有浮点')]
    mix = [r for r in rows if r['verdict'].startswith('混合')]
    print('=== 浮点有无审计 v2 ===')
    print('无浮点 %d | 有浮点 %d | 混合 %d' % (len(nof), len(haf), len(mix)))
    print()
    print('--- 有浮点 %d 件 ---' % len(haf))
    for r in haf:
        print('  %s | %s (float_call=%d np=%d math=%d)' % (r['verdict'], r['file'], r['float_call'], r['numpy'], r['math']))
    print()
    print('--- 混合 %d 件 ---' % len(mix))
    for r in mix:
        print('  %s (call=%d lit=%d np=%d math=%d frac=%d)' % (r['file'], r['float_call'], r['float_lit'], r['numpy'], r['math'], r['fraction']))
