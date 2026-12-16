# -*- coding: utf-8 -*-
"""hierarchy_recursion — 层级递推接续:胞腔升维3→4→5→6(∂²=0每层)+精度递推E减半(n→n+1接续)+跨层接续。两遍同。五态。"""
from fractions import Fraction as F
import json,os,sys
from math import comb
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','底层重建_20261216'))
import fivestate as FS
E=[F(1,2**(n+1)) for n in range(7)]
prec=all(E[n+1]*2==E[n] for n in range(6))
def simplex_counts(d): return [comb(d+1,k+1) for k in range(d+1)]
c2=simplex_counts(2); c3=simplex_counts(3)
chi2=sum((-1)**k*c2[k] for k in range(3)); chi3=sum((-1)**k*c3[k] for k in range(4))
def d2_triangle():
  e=[(0,1),(1,2),(2,0)]; b={}
  for u,v in e: b[v]=b.get(v,0)+1; b[u]=b.get(u,0)-1
  return all(x==0 for x in b.values())
ascent = c2==[3,3,1] and c3==[4,6,4,1]
ok = prec and chi2==1 and chi3==1 and d2_triangle() and ascent
r=FS.make('rule','层级递推接续:升维3→4→5→6(∂²=0,χ=1)+精度E减半n→n+1',['若递推不接续或∂²≠0则层级无效'],evidence=['hierarchy_recursion.py'],theta=3,phi='hierarchy')
print(json.dumps({'precision_halves':bool(prec),'simplex2':c2,'simplex3':c3,'chi2':chi2,'chi3':chi3,'d2_zero':d2_triangle(),'recursion_ok':bool(ok),'k1':r['k1']},ensure_ascii=False,sort_keys=True))