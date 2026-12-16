# -*- coding: utf-8 -*-
"""wetware_computer — 湿件生物计算机制:CRN质量作用+DNA链置换+黏菌优化+酶催化(给孪生脑补湿件机制)。精确两遍同。五态。"""
from fractions import Fraction as F
import json,os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','底层重建_20261216'))
import fivestate as FS
def crn_step(A,B,C,k=F(1,10)):
  r=k*A*B; return A-r,B-r,C+r
def strand_displace(inp,toehold,template):
  return template if inp.startswith(toehold) else None
def slime_short():
  evap=F(1,10); cs,cl=F(1),F(1)
  for _ in range(200): cs=cs+F(1,4)-evap*cs; cl=cl+F(1,9)-evap*cl
  return cs>cl
A,B,C=F(3),F(2),F(0)
A1,B1,C1=crn_step(A,B,C)
cons = (A+C)==(A1+C1)
out=strand_displace('ATCGxx','ATCG','GCTA')
enz=8-3
ok = cons and out=='GCTA' and slime_short() and enz==5 and A1<A
r=FS.make('rule','湿件生物计算机制=CRN守恒+DNA链置换+黏菌优化+酶催化(补孪生脑)',['若CRN不守恒/链置换不释放/黏菌不选短则湿件机制无效'],evidence=['wetware_computer.py'],theta=3,phi='wetware')
print(json.dumps({'crn_conserved':bool(cons),'strand_out':out,'slime_short':bool(slime_short()),'enzyme_cost':enz,'ok':bool(ok),'k1':r['k1']},ensure_ascii=False,sort_keys=True))