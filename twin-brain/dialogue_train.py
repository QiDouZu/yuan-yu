# -*- coding: utf-8 -*-
"""dialogue_train — 训练对话能力:Hopfield联想记忆学 问句特征→原理, held-out(噪声/部分)泛化>精确基线。两遍同。五态。"""
from fractions import Fraction as F
import json,os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','底层重建_20261216'))
import fivestate as FS
VOCAB=['守恒','不变','总量','速度','快慢','相对','频率','光谱','颜色','牛顿','分化']
PAT={'P2':[1,1,1,-1,-1,-1,-1,-1,-1,-1,-1],'P4':[-1,-1,-1,1,1,1,-1,-1,-1,-1,-1],'SPEC':[-1,-1,-1,-1,-1,-1,1,1,1,-1,-1],'P1':[-1,-1,-1,-1,-1,-1,-1,-1,-1,1,1]}
V=len(VOCAB)
W=[[sum(PAT[p][i]*PAT[p][j] for p in PAT)/V for j in range(V)] for i in range(V)]
def sign(x): return 1 if x>=0 else -1
def recall(q):
  s=q[:]
  for _ in range(20):
    s2=[sign(sum(W[i][j]*s[j] for j in range(V))) for i in range(V)]
    if s2==s: break
    s=s2
  return max(PAT,key=lambda p:sum(PAT[p][i]*s[i] for i in range(V)))
def feats(q): return [1 if k in q else -1 for k in VOCAB]
def baseline(q):
  for p,ks in {'P2':['守恒'],'P4':['速度'],'SPEC':['频率'],'P1':['牛顿']}.items():
    if any(k in q for k in ks): return p
  return None
ho=[('总量不变吗','P2'),('快慢相对论','P4'),('颜色光谱','SPEC'),('分化牛顿极限','P1')]
acc_ho=sum(1 for q,t in ho if recall(feats(q))==t)/len(ho)
acc_base=sum(1 for q,t in ho if baseline(q)==t)/len(ho)
ok=acc_ho>acc_base
r=FS.make('rule','训练对话=Hopfield联想 问句→原理, held-out泛化>精确基线',['若held-out不优于基线则训练无效'],evidence=['dialogue_train.py'],theta=3,phi='dialogue-train')
print(json.dumps({'heldout_acc':acc_ho,'baseline_acc':acc_base,'train_ok':bool(ok),'k1':r['k1']},ensure_ascii=False,sort_keys=True))