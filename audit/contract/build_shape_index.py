#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_shape_index.py — 层 S：Lean 陈述形状索引（SHAPE/1，启发式语法索引，不是语义等价）

扫 bridge_20261218/*.lean + lean_audit/*.lean + transparent_student/*.lean 的 theorem/lemma，
对每条拆出：binders / hypotheses / conclusion / conclusion_shape / typeclasses / mathlib_hits /
project_constants / model_tags / line。

用法： python audit/contract/build_shape_index.py
输出： audit/contract/lean_shape_index.json
边界：纯文本/正则启发式，不做类型检查、不做语义等价证明；仅用于筛选与候选相似，不作已证依据。
"""
import glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(HERE, 'lean_shape_index.json')

DECL_RE = re.compile(r'^\s*(?:private\s+|protected\s+|noncomputable\s+)*(theorem|lemma)\s+([A-Za-z_][A-Za-z0-9_\'.]*)\b')
DEF_RE = re.compile(r'^\s*(?:private\s+|protected\s+|noncomputable\s+)*(?:def|structure|abbrev|inductive|class)\s+([A-Za-z_][A-Za-z0-9_\'.]*)')

# 常见 Mathlib 命名空间/类型类（出现即记 hit；不保证穷尽）
MATHLIB_HINT = [
    'Real.', 'Complex.', 'Nat.', 'Int.', 'Rat.', 'Finset.', 'Fintype.', 'Multiset.', 'List.', 'Set.', 'Filter.',
    'MeasureTheory.', 'ProbabilityTheory.', 'NNReal.', 'ENNReal.', 'BigOperators', 'Algebra.', 'LinearMap.', 'Submodule.',
    'AlternatingFaceMapComplex.', 'SimplicialObject.', 'ModuleCat.', 'CategoryTheory.', 'NormedAddCommGroup',
    'NormedSpace', 'InnerProductSpace', 'CompleteSpace', 'HasOrthogonalProjection', 'Real.exp', 'Real.log', 'Real.sin',
    'Real.cos', 'Real.sinh', 'Real.cosh', 'Real.tanh', 'Real.pi', 'Real.sqrt', 'Real.abs', 'Real.log_pos', 'Real.exp_pos',
    'Nat.iterate', 'Fintype.card', 'Classical', 'Decidable', 'Fintype', 'Ring', 'Field', 'CommRing', 'OrderedRing',
]
TYPECLASS_RE = re.compile(r'\[([A-Za-z_][A-Za-z0-9_\'.]*(?:\s+[A-Za-z0-9_ℝℕℚℤℂ]+)*(?:\s+[A-Za-z_][A-Za-z0-9_\'.]*)*)\]')
IDENT_RE = re.compile(r"[A-Za-z_\u03b1-\u03c9\u0391-\u03a9][A-Za-z0-9_'\u03b1-\u03c9\u0391-\u03a9\u2080-\u2089]*")

KEYWORDS = set('theorem lemma def by have let fun match with intro exact simp rw ring linarith norm_num omega simp_all apply refine constructor ext cases induction use obtain calc unfold subst rfl trivially trivial congrArg'.split())

def collect_project_consts(paths):
    out = set()
    for p in paths:
        try:
            for l in open(p, encoding='utf-8'):
                m = DEF_RE.match(l)
                if m: out.add(m.group(1).split('.')[-1])
        except Exception:
            pass
    return out

def strip_comments(lines):
    # 去掉 /- ... -/ 块与 -- 行注释（粗略，保留行数）
    out = []
    in_block = False
    for l in lines:
        s = l
        while True:
            if in_block:
                i = s.find('-/')
                if i < 0: s = ''; break
                s = s[i+2:]; in_block = False
            else:
                i = s.find('/-')
                if i < 0: break
                j = s.find('-/', i+2)
                if j < 0: s = s[:i]; in_block = True; break
                s = s[:i] + s[j+2:]
        # 行注释（避开 := 等无影响）
        j = s.find('--')
        if j >= 0: s = s[:j]
        out.append(s)
    return out

def split_binder_blocks(binders_raw):
    """把 binders 文本拆成顶层块：() {} []；返回 (name_or_None, type_str, block_kind)。"""
    blocks = []
    i = 0; n = len(binders_raw)
    while i < n:
        ch = binders_raw[i]
        if ch in '({[':
            depth = 0; j = i
            while j < n:
                if binders_raw[j] in '({[': depth += 1
                elif binders_raw[j] in ')}]':
                    depth -= 1
                    if depth == 0: break
                j += 1
            inner = binders_raw[i+1:j].strip()
            kind = ch
            # 顶层冒号（括号深度 0）
            depth = 0; k = None
            for idx, c in enumerate(inner):
                if c in '({[': depth += 1
                elif c in ')}]': depth -= 1
                elif c == ':' and depth == 0: k = idx; break
            if k is not None:
                nm = inner[:k].strip(); ty = inner[k+1:].strip()
            else:
                nm = None; ty = inner
            blocks.append((nm, ty.strip(), kind))
            i = j + 1
        else:
            i += 1
    return blocks

def shape_tags(conclusion):
    tags = []
    if '↔' in conclusion: tags.append('iff')
    if '∧' in conclusion: tags.append('and')
    if '∃' in conclusion: tags.append('exists')
    if '∀' in conclusion: tags.append('forall')
    if '→' in conclusion: tags.append('implies')
    if re.search(r'(?<![<>=!])≤', conclusion) or re.search(r'<', conclusion): tags.append('ineq')
    if re.search(r'(?<![<>=!])=(?![>=])', conclusion): tags.append('eq')
    if '∈' in conclusion: tags.append('mem')
    if not tags: tags.append('other')
    return sorted(set(tags))

def model_tags(conclusion, binders, full):
    tags = []
    if 'ℝ' in full or 'Real.' in full: tags.append('real')
    if 'ℚ' in full: tags.append('rat')
    if 'ℕ' in full or 'Nat.' in full: tags.append('nat')
    if 'Bool' in full: tags.append('bool')
    if 'Fin ' in full or 'Fin(' in full or 'Fin n' in full: tags.append('finn')
    if 'SimplicialObject' in full or 'ModuleCat' in full: tags.append('simplicial')
    if 'InnerProductSpace' in full or 'NormedAddCommGroup' in full or 'HasOrthogonalProjection' in full: tags.append('hilbert')
    if 'Complex' in full or 'ℂ' in full: tags.append('complex')
    if 'MeasureTheory' in full: tags.append('measure')
    return sorted(set(tags))

def parse_decl(srclines, start):
    """从声明起始行往后拼到顶层 := / where 为止；返回 (binders_raw, conclusion_raw, end_line_idx)。"""
    first = srclines[start]
    m = DECL_RE.match(first)
    rest = first[m.end():] if m else first
    # 注意：first 行可能有 name 后的 binders 与 : conclusion
    # 聚合直到遇到顶层 ':='（或行末 'where'）
    buf = rest
    i = start
    while True:
        flat = buf
        # find ':=' at depth 0
        depth = 0; pos = -1
        for k, c in enumerate(flat):
            if c in '({[': depth += 1
            elif c in ')}]': depth -= 1
            elif depth == 0 and flat.startswith(':=', k): pos = k; break
        if pos >= 0:
            stmt = flat[:pos]
            break
        i += 1
        if i >= len(srclines) or i > start + 25:
            stmt = flat; break
        buf = flat + ' ' + srclines[i].strip()
    # stmt = binders : conclusion （第一个顶层 ':'，且不是 ':=' 的一部分）
    depth = 0; colon = -1
    for k, c in enumerate(stmt):
        if c in '({[': depth += 1
        elif c in ')}]': depth -= 1
        elif depth == 0 and c == ':' and not stmt.startswith(':=', k): colon = k; break
    if colon >= 0:
        binders = stmt[:colon].strip(); conclusion = stmt[colon+1:].strip()
    else:
        binders = ''; conclusion = stmt.strip()
    return binders, conclusion, i

def main():
    files = []
    files += sorted(glob.glob(os.path.join(ROOT, 'bridge_20261218', '*.lean')))
    files += sorted(glob.glob(os.path.join(ROOT, 'lean_audit', '*.lean')))
    files += sorted(glob.glob(os.path.join(ROOT, 'transparent_student', '*.lean')))
    files = [f for f in files if os.path.isfile(f)]
    proj_consts = collect_project_consts(files)
    entries = []
    for fp in files:
        rel = os.path.relpath(fp, ROOT).replace(os.sep, '/')
        raw = open(fp, encoding='utf-8').read().splitlines()
        lines = strip_comments(raw)
        for i, l in enumerate(lines):
            m = DECL_RE.match(l)
            if not m: continue
            kind, name = m.group(1), m.group(2)
            try:
                binders_raw, conclusion, endi = parse_decl(lines, i)
            except Exception as e:
                binders_raw, conclusion = '', ''
            full = binders_raw + ' : ' + conclusion
            blocks = split_binder_blocks(binders_raw)
            hyps = []
            for nm, ty, bk in blocks:
                if bk == '[': continue
                if nm and (nm.startswith('h') or re.search(r'(?<![<>=!])(?:=|≠|≤|<|>|∈)', ty)):
                    hyps.append({'name': nm, 'type': ty})
            typeclasses = []
            for mm in TYPECLASS_RE.finditer(full):
                t = mm.group(1).strip()
                if t and t not in typeclasses: typeclasses.append(t)
            mh = sorted(set(h for h in MATHLIB_HINT if h in full))
            ids = set(IDENT_RE.findall(full))
            pcs = sorted(ids & proj_consts)
            entries.append({
                'name': name, 'kind': kind, 'file': rel, 'line': i + 1,
                'binders': binders_raw[:800], 'hypotheses': hyps[:20],
                'conclusion': conclusion[:900],
                'conclusion_shape': shape_tags(conclusion),
                'typeclasses': typeclasses, 'mathlib_hits': mh,
                'project_constants': pcs, 'model_tags': model_tags(conclusion, binders_raw, full),
            })
    out = {'schema': 'SHAPE/1', 'date': '2026-12-18',
           'note': 'Lean 陈述形状索引（启发式：正则抽 binders/conclusion/typeclasses/常量/形状标签）。不是语义等价、不做类型检查；仅用于筛选与候选相似；候选耦合仍需联合声明 exit 0。',
           'files': len(files), 'total': len(entries),
           'vocab': {'conclusion_shape': ['iff','and','exists','forall','implies','ineq','eq','mem','other'],
                     'model_tags': ['real','rat','nat','bool','finn','simplicial','hilbert','complex','measure']},
           'entries': entries}
    with open(OUT, 'w', encoding='utf-8', newline='\n') as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1); fh.write('\n')
    from collections import Counter
    print('files=%d theorem/lemma=%d' % (len(files), len(entries)))
    print('model_tags:', dict(Counter(t for e in entries for t in e['model_tags'])))
    print('shapes:', dict(Counter(t for e in entries for t in e['conclusion_shape'])))
    print('with hypotheses:', sum(1 for e in entries if e['hypotheses']), '| with typeclasses:', sum(1 for e in entries if e['typeclasses']), '| with mathlib_hits:', sum(1 for e in entries if e['mathlib_hits']), '| with project_consts:', sum(1 for e in entries if e['project_constants']))
    empty = [e['name'] for e in entries if not e['conclusion'] or len(e['conclusion']) < 3]
    print('empty conclusions:', len(empty), empty[:10])
    return 0

if __name__ == '__main__':
    sys.exit(main())
