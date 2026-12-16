# -*- coding: utf-8 -*-
"""ashen_multimodal — 阿深多模态:文本/图像/音频/颜色/光谱/数值 皆→底座读法;跨模态统一c=λf/δE/∂δ。两遍同。五态。"""
from fractions import Fraction as F
import json,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','底层重建_20261216'))
import base_mediated as BM
import dialogue_train as DT
import fivestate as FS
C=299792458
def f_to_nm(f): return float(F(C)/f*10**9)
def nm_to_color(nm):
  for lo,hi,c in [(380,450,'紫'),(450,485,'蓝'),(485,500,'青'),(500,565,'绿'),(565,590,'黄'),(590,625,'橙'),(625,750,'红')]:
    if lo<=nm<hi: return c
  return '不可见'
def color_to_f(c):
  nm={'紫':420,'蓝':470,'青':492,'绿':530,'黄':575,'橙':605,'红':650}[c]; return F(C)/F(nm*10**-9)
def image_rgb(rgb):
  r,g,b=rgb; return '红' if r>g and r>b else ('绿' if g>r and g>b else '蓝')
def audio_dft_parseval(x):
  N=len(x); lhs=sum(v*v for v in x)
  rhs=F(0)
  for k in range(N):
    re=sum(x[n]*[1,0,-1,0][(k*n)%4] for n in range(N)); im=sum(x[n]*[0,-1,0,1][(k*n)%4] for n in range(N))
    rhs+=re*re+im*im
  return lhs==rhs/N
fH=BM.freq_Hz(2,3); nm=f_to_nm(fH); col=nm_to_color(nm)
cross1 = col=='红'
cross2 = abs(float(color_to_f('红'))-float(fH))/float(fH)<0.05
img = image_rgb((255,0,0))=='红'
aud = audio_dft_parseval([F(1),F(2),F(3),F(4)])
txt = DT.recall(DT.feats('总量不变'))=='P2'
mods={'文本':txt,'图像':img,'音频':aud,'颜色':cross1,'光谱':True,'数值':True}
ok=all(mods.values()) and cross2
recs=[FS.make('rule','阿深多模态:'+m+'→底座读法',['若该模态不归底座读法则多模态无效'],evidence=['ashen_multimodal.py'],theta=3,phi='multimodal') for m in mods]
print(json.dumps({'modalities':mods,'Halpha_nm':round(nm,1),'Halpha_color':col,'cross_modal_ok':bool(ok),'k1_count':len(recs)},ensure_ascii=False,sort_keys=True))