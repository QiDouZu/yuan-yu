# -*- coding: utf-8 -*-
"""observational_alignment — 干净孪生脑建立联系:现实观测量(长度/速度/频率/光谱)↔读法对齐;JEPA观测形式;描述性词汇落地。两遍同。五态。"""
from fractions import Fraction as F
import json,os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','底层重建_20261216'))
import fivestate as FS
C=299792458; RINF=F(10973731568160,10**6)
delta=F(1,4)-F(1,9)                      # Hα n=2,m=3 内部读数 Δ=5/36
f=C*RINF*delta                          # 频率观测形式 f=c*R∞*Δ
lam=F(C)/f                              # 长度/波长 λ=c/f
v_int=F(4,5); v_ms=v_int*C              # 速度:内部v(c分数)↔m/s
f_ok=abs(float(f)-4.568e14)/4.568e14<1e-3
lam_ok=abs(float(lam)-6.563e-7)/6.563e-7<1e-3
# JEPA观测形式:context(n,m)→表征Δ→预测f=真实公式
def obs_f(n,m): return C*RINF*(F(1,n*n)-F(1,m*m))
jepa_obs = obs_f(2,3)==f
VOCAB=[('长度','x/λ','∂/δ·Δx','λ=c/f→m'),('速度','v=Δx/Δt','相对·c分数','v*c→m/s'),('频率','f=1/T','相对时间','c=λf→Hz'),('光谱','{Δ=1/n²−1/m²}','δE·本征','f=c*R∞*Δ→Hz'),('颜色','ω带','频率读数','ω↔colour(164)')]
recs=[FS.make('rule','%s→%s→%s→%s'%(w,qt,rd,un),['若观测量与读法对齐不成立则词汇落地无效'],evidence=['observational_alignment.py','参考/external/qn_interface.json'],theta=2,phi='vocab') for w,qt,rd,un in VOCAB]
print(json.dumps({'Halpha_f_Hz':float(f),'Halpha_lambda_m':float(lam),'f_aligned':bool(f_ok),'lambda_aligned':bool(lam_ok),'v_ms':float(v_ms),'jepa_observational':bool(jepa_obs),'vocab_k1':[r['k1'] for r in recs]},ensure_ascii=False,sort_keys=True))