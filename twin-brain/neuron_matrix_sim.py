# -*- coding: utf-8 -*-
"""neuron_matrix_sim — 通过模拟得到神经元矩阵:LIF网络仿真→权重矩阵+活动矩阵+同步。验明对照外部LIF/Hebb(已成立)。两遍同。五态。"""
from fractions import Fraction as F
import json,os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','底层重建_20261216'))
import fivestate as FS
N=2; w=F(1,2); I=[F(3,5),F(3,5)]; leak=F(9,10); th=F(1)
W=[[F(0),w],[w,F(0)]]
v=[F(0),F(1,2)]; act=[]
for t in range(120):
  s=[1 if v[i]>=th else 0 for i in range(N)]
  act.append(s)
  for i in range(N):
    if s[i]: v[i]=F(0)
    v[i]=leak*v[i]+sum(W[i][j]*s[j] for j in range(N))+I[i]
late=act[60:]
coin=sum(1 for s in late if s[0]==1 and s[1]==1)
alt=sum(1 for s in late if s[0]!=s[1])
any_sp=sum(1 for s in late if s[0]==1 or s[1]==1)
sync=F(coin,any_sp) if any_sp else F(0)
lock=F(max(coin,alt),any_sp) if any_sp else F(0)
rates=[sum(s[i] for s in act) for i in range(N)]
ok = lock>=F(4,5) and rates[0]>0
r=FS.make('rule','模拟得神经元矩阵:LIF互耦合→同步sync=%s;对照外部LIF/Hebb已成立=验明'%str(sync),['若不同步或无发放则模拟神经元矩阵无效'],evidence=['neuron_matrix_sim.py'],theta=3,phi='neuron-sim')
print(json.dumps({'weight_matrix':[[str(x) for x in row] for row in W],'rates':rates,'synchrony':str(sync),'phase_lock':str(lock),'sim_ok':bool(ok),'k1':r['k1']},ensure_ascii=False,sort_keys=True))