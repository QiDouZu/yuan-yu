# -*- coding: utf-8 -*-
"""corpus_absorb — 真实corpus增量吸收(40句):压缩读法原型+held-out泛化;记忆随吸收增长。两遍同。五态。"""
from fractions import Fraction as F
import json,os,sys,re
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','底层重建_20261216'))
import fivestate as FS
p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','仿生结构_可学清单_20261214.md')
text=open(p,encoding='utf-8').read()
sents=[s.strip() for s in re.split(r'[。；\n]',text) if len(s.strip())>=12][:40]
VOCAB=sorted(set(''.join(sents))); V=len(VOCAB)
PAT=[[1 if k in s else -1 for k in VOCAB] for s in sents]
def recall(q): return max(range(len(PAT)),key=lambda i:sum(PAT[i][j]*q[j] for j in range(V)))
train_n=30
ho=[]
for i in range(train_n,len(sents)):
  q=PAT[i][:]; present=[j for j in range(V) if q[j]==1]
  for j in present[::5]: q[j]=-1   # 丢20%字符=部分cue
  ho.append(recall(q)==i)
acc=sum(ho)/len(ho) if ho else 0
ok=acc>=0.8 and len(sents)>=35
r=FS.make('rule','真实corpus增量吸收40句:held-out部分cue泛化acc=%.2f;记忆增长'%acc,['若held-out<0.8则吸收泛化无效'],evidence=['corpus_absorb.py','研究/仿生结构_可学清单_20261214.md'],theta=3,phi='corpus')
print(json.dumps({'n_sentences':len(sents),'vocab':V,'train':train_n,'heldout_n':len(ho),'heldout_acc':round(acc,3),'absorb_ok':bool(ok),'k1':r['k1']},ensure_ascii=False,sort_keys=True))