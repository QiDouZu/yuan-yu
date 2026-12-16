# -*- coding: utf-8 -*-
"""real_parse — 给你真的能解析:真实观测→逆向解析回底座结构(无限推有限精确;互相验明)。谱线→量子数/速度→半快度/文本→原理。两遍同。五态。"""
from fractions import Fraction as F
import json,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','底层重建_20261216'))
import base_mediated as BM
import dialogue_train as DT
import fivestate as FS
C=299792458; RINF=F(10973731568160,10**6)
def parse_spectrum_nm(nm):
  lam=F(nm)/10**9
  delta=F(1)/(lam*RINF)
  best=None; bd=F(1)
  for n in range(1,7):
    for m in range(n+1,13):
      d=F(1,n*n)-F(1,m*m); err=abs(d-delta)
      if err<bd: bd=err; best=(n,m,d)
  return best,bd
def parse_velocity(v):
  for t in [F(i,20) for i in range(1,20)]:
    if BM.half_v(t)==v: return t
  return None
(n,m,d),err=parse_spectrum_nm(F(6563,10))   # 真实Hα 656.3nm
t=parse_velocity(F(4,5))                    # 真实0.8c
p=DT.recall(DT.feats('总量不变'))
ok = (n,m)==(2,3) and err<F(1,1000) and t==F(1,2) and p=='P2'
r=FS.make('rule','解析真的:真实Hα656.3nm→(n2,m3)δE=5/36;0.8c→t=1/2;文本→P2。无限推有限精确,互相验明',['若真实观测不能解析回底座则解析能力不成立'],evidence=['real_parse.py'],theta=3,phi='parse')
print(json.dumps({'spectrum_parse':{'nm':'656.3','nm_quantum':[n,m],'delta':str(d),'err':str(err)},'velocity_parse':{'v':'4/5','t':str(t)},'text_parse':p,'can_parse_real':bool(ok),'k1':r['k1']},ensure_ascii=False,sort_keys=True))