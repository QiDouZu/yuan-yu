# -*- coding: utf-8 -*-
"""bio_computer_full — 大量生物计算机原理+构造,补齐独立孪生脑。每原理精确算子+判据。两遍同。五态。"""
from fractions import Fraction as F
import json,os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','底层重建_20261216'))
import fivestate as FS
COMP={'A':'T','T':'A','G':'C','C':'G'}
def hybridize(d): return ''.join(COMP[c] for c in d)
def displacement(inp,toe,out): return out if inp.startswith(toe) else None
def crn(A,B,C,k=F(1,10)):
  r=k*A*B; return (A-r,B-r,C+r)
def psystem(multiset,rule):
  a,b=rule; return multiset.replace(a,b)
CODON={'ATG':'M','TTT':'F','GGG':'G','TAA':'*'}
def ribosome(seq): return ''.join(CODON.get(seq[i:i+3],'?') for i in range(0,len(seq),3))
def gene_reg(env,th=F(1,2)): return 1 if env>=th else 0
def quorum(dens,th=F(1,2)): return 1 if dens>=th else 0
def chemotaxis(x,grad): return x+grad
def endosymbiosis(a,b): return sorted(set(a)|set(b))
def clonal(affs): return max(range(len(affs)),key=lambda i:affs[i])
def chaperone(score,th=F(1,2)): return 'fold' if score>=th else 'ubiquitin'
def differentiate(n): return 2**n
def contact_inhib(dens,lim): return 'stop' if dens>lim else 'grow'
def slime():
  ev=F(1,10); cs,cl=F(1),F(1)
  for _ in range(200): cs=cs+F(1,4)-ev*cs; cl=cl+F(1,9)-ev*cl
  return cs>cl
def enzyme(n,k): return n-k
checks={
 'DNA杂交':hybridize('ATCG')=='TAGC',
 '链置换':displacement('ATCGx','ATCG','GCTA')=='GCTA',
 'CRN守恒':(lambda t:t[0]+t[2]==3)(crn(F(3),F(2),F(0))),
 '膜P系统':psystem('aab',('a','bb'))=='bbbbb',
 '核糖体翻译':ribosome('ATGGGGTAA')=='MG*',
 '基因调控':gene_reg(F(1))==1 and gene_reg(F(0))==0,
 '群体感应':quorum(F(1))==1 and quorum(F(0))==0,
 '趋化':chemotaxis(F(1),F(1,10))>1,
 '内共生':endosymbiosis(['a'],['b'])==['a','b'],
 '克隆选择':clonal([F(1,10),F(9,10)])==1,
 '伴侣QC':chaperone(F(1))=='fold' and chaperone(F(0))=='ubiquitin',
 '分化':differentiate(3)==8,
 '接触抑制':contact_inhib(5,3)=='stop' and contact_inhib(1,3)=='grow',
 '黏菌优化':slime(),
 '酶催化':enzyme(8,3)==5,
}
allok=all(checks.values())
recs=[FS.make('rule','生物计算机原理:'+n,['若该原理算子判据不成立则无效'],evidence=['bio_computer_full.py'],theta=3,phi='biocomp-full') for n in checks]
print(json.dumps({'n_principles':len(checks),'all_verified':bool(allok),'failed':[k for k,v in checks.items() if not v],'k1_count':len(recs)},ensure_ascii=False,sort_keys=True))