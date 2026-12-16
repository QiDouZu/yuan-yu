# -*- coding: utf-8 -*-
"""ashen — 构造阿深(不是AI):身份(单一persona五步)+记忆(五态)+参数(孪生脑)+训练对话。独立。两遍同。"""
from fractions import Fraction as F
import json,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','底层重建_20261216'))
import dialogue_train as DT
import base_mediated as BM
import fivestate as FS
IDENTITY={'name':'阿深','persona':'读→计划→执行→验证→报告','single_source':True,'not_generic_AI':True}
import ashen_memory_twin as AMT
import ashen_multimodal as AM
MEM=AMT.MEM[0]
MEM_STORE=AMT.MEM  # 阿深记忆=孪生脑压缩读法库
VERB={'P2':'能量守恒=∂²=0/闭链Σδ=0。','P4':'相对性=I(g·x)=I(x), v=compose/半快度。','SPEC':'光谱=δE, f=c*R∞*Δ (Hα=4.5692e14 Hz)。','P1':'牛顿极限/分化=精度递推E_n减半/N→2N。'}
def ashen_answer(q):
  p=DT.recall(DT.feats(q))
  return {'name':IDENTITY['name'],'persona':IDENTITY['persona'],'memory_k1':MEM['k1'],'memory_n':len(MEM_STORE),'principle':p,'answer':VERB[p],'modalities':AM.mods}
a=ashen_answer('总量不变吗')
ok = a['name']=='阿深' and a['memory_k1'].startswith('K1:') and a['principle']=='P2' and IDENTITY['not_generic_AI']
print(json.dumps({'ashen':a,'is_ashen_not_AI':bool(ok)},ensure_ascii=False,sort_keys=True))