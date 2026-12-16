# -*- coding: utf-8 -*-
"""bio_computer — 生物计算机=核心(DNA/RNA/酶/黏菌/分化/膜);JEPA降级为可插拔接口(非核心)。独立。两遍同。五态。"""
from fractions import Fraction as F
import json,os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','底层重建_20261216'))
import fivestate as FS
def rna_copy(dna): return list(dna)                      # RNA=工作拷贝(单链)
def enzyme_cost(n,k): return n-k                        # 酶=模板催化降消耗
def slime_shortest():
  evap=F(1,10); fs=F(1,4); fl=F(1,9); cs,cl=F(1),F(1)
  for _ in range(200): cs=cs+fs-evap*cs; cl=cl+fl-evap*cl
  return 'short' if cs>cl else 'long'
def differentiate(n): return 2**n                       # 分化=层化
def membrane(inner): return ('boundary',inner)          # 膜=边界/模块隔离
def bio_compute():
  dna=['A','T','C','G']; rna=rna_copy(dna)
  return {'dna':''.join(dna),'rna':''.join(rna),'enzyme_cost':enzyme_cost(8,3),'slime':slime_shortest(),'layers':differentiate(3),'membrane':membrane('core')[0]}
def jepa_interface(ctx,predictor=None):
  return predictor(ctx) if predictor is not None else None   # 降级:可插拔接口,非核心
core=bio_compute()
no_jepa = jepa_interface('x') is None                   # 核心不依赖JEPA
with_jepa = jepa_interface('x',predictor=lambda c:'pred')=='pred'
ok = core['slime']=='short' and core['enzyme_cost']==5 and core['layers']==8 and no_jepa and with_jepa
recs=[FS.make('rule','生物计算机=DNA/RNA/酶/黏菌/分化/膜(核心)',['若生物算子不成立则生物计算机无效'],evidence=['bio_computer.py'],theta=3,phi='biocomp'),
 FS.make('rule','JEPA降级为可插拔接口(非核心);核心=数学孪生脑+生物计算机',['若核心依赖JEPA或JEPA不可插拔则降级不成立'],evidence=['bio_computer.py'],theta=3,phi='jepa-iface')]
print(json.dumps({'bio_compute':core,'core_without_jepa':bool(no_jepa),'jepa_pluggable':bool(with_jepa),'ok':bool(ok),'k1':[r['k1'] for r in recs]},ensure_ascii=False,sort_keys=True))