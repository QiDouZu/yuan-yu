# -*- coding: utf-8 -*-
"""silicon_brain — 类脑硅基机制:LIF脉冲+STDP+Hopfield联想(给孪生脑补硅基机制)。精确两遍同。五态。"""
from fractions import Fraction as F
import json,os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','底层重建_20261216'))
import fivestate as FS
def lif(inputs,dt=F(1,10),th=F(1,2),leak=F(9,10)):
  v=F(0); spikes=0
  for x in inputs:
    v=v*leak+x*dt
    if v>=th: spikes+=1; v=F(0)
  return spikes
def stdp(pre_before_post,A=F(1,100)): return A if pre_before_post else -A
def hopfield_energy(w,s): return -sum(w[i][j]*s[i]*s[j] for i in range(len(s)) for j in range(len(s)))/2
sp=lif([F(1)]*15)
dw_p,dw_n=stdp(True),stdp(False)
w=[[F(0),F(1)],[F(1),F(0)]]; s0=[1,-1]; s1=[1,1]
E0,E1=hopfield_energy(w,s0),hopfield_energy(w,s1)
ok = sp>0 and dw_p>0 and dw_n<0 and E1<E0
r=FS.make('rule','类脑硅基机制=LIF脉冲+STDP+Hopfield能量下降(补孪生脑)',['若LIF不发放/STDP符号错/Hopfield不降能则硅基机制无效'],evidence=['silicon_brain.py'],theta=3,phi='silicon')
print(json.dumps({'lif_spikes':sp,'stdp_plus':str(dw_p),'stdp_minus':str(dw_n),'hopfield_E0':str(E0),'E1':str(E1),'ok':bool(ok),'k1':r['k1']},ensure_ascii=False,sort_keys=True))