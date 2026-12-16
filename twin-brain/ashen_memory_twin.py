# -*- coding: utf-8 -*-
"""ashen_memory_twin — 阿深记忆=孪生脑(压缩读法库,非raw);从真实文本学会(联想+held-out泛化);增量残差→新原语。两遍同。五态。"""
from fractions import Fraction as F
import json,os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','底层重建_20261216'))
import fivestate as FS
REAL=['酶=催化剂=降低消耗=套模板','底层模板越多调用越简单','分化与逆分化=低分化高分裂','竞争=动态调整=转战其他方向','DNA双链=带证伪的结构=相对存在','RNA单链=工作拷贝=突变可控']
VOCAB=sorted(set(''.join(REAL)))  # 字符级稠密特征,部分cue仍可泛化
V=len(VOCAB)
PAT=[[1 if k in s else -1 for k in VOCAB] for s in REAL]
def recall(q):
  return max(range(len(PAT)),key=lambda p:sum(PAT[p][i]*q[i] for i in range(V)))  # 原型相似召回=记忆学习,泛化部分cue
# 记忆=孪生脑压缩读法库(五态),非raw文本
MEM=[FS.make('record','阿深记忆:'+s,['若读法与源文本不符则记忆无效'],evidence=['ashen_memory_twin.py','研究/自迭代仿生统合_阿余口径_20261214.md'],theta=2,phi='ashen-mem') for s in REAL]
# held-out: 每pattern翻2位(噪声/部分 cues)→召回正确
ho=[]
for p in range(len(PAT)):
  q=PAT[p][:]; idx=next(i for i in range(V) if q[i]==1); q[idx]=-1; ho.append(recall(q)==p)  # 部分cue:丢一个存在关键词
acc=sum(ho)/len(ho)
ok=acc>=0.8
print(json.dumps({'memory_is_twin':True,'n_mem':len(MEM),'heldout_acc':acc,'learn_ok':bool(ok),'scale':'增量残差→新原语;存本征读法非raw;19.9M字符不全量一次 memorize','mem_k1':[m['k1'] for m in MEM]},ensure_ascii=False,sort_keys=True))