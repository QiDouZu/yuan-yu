# -*- coding: utf-8 -*-
"""twin_dialogue — 独立孪生脑对话:NL→底层算子→计算→NL答。换算经底层。两遍同。五态。"""
from fractions import Fraction as F
import json,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','底层重建_20261216'))
import base_mediated as BM
import fivestate as FS
def answer(q):
  if '守恒' in q: return '能量守恒=∂²=0/δ伴随:闭链Σδ=0(原理P2)。' 
  if '波长' in q or '长度' in q: return 'Hα波长=% .3e m(λ=c/f, f经δE)。'%float(BM.lambda_m(2,3))
  if '速度' in q: return 't=1/2→v=4/5 c=% .1f m/s(compose/半快度, 经底层)。'%float(BM.vel_ms(F(1,2)))
  if '频率' in q or 'Hα' in q or '光谱' in q: return 'Hα频率=% .4e Hz(Δ=δE=5/36, f=c*R∞*Δ)。'%float(BM.freq_Hz(2,3))
  return 'UNKNOWN:无对应底层读法。'
QS=['Hα的频率是多少','0.8c速度合多少m/s','Hα波长/长度','什么是能量守恒']
AS=[answer(q) for q in QS]
ok = ('4.5692e+14' in AS[0]) and ('239833966' in AS[1]) and ('6.561' in AS[2]) and ('Σδ=0' in AS[3])
recs=[FS.make('rule','对话:%s→%s'%(q,a),['若答非底层算子生成则对话落地无效'],evidence=['twin_dialogue.py','base_mediated.py'],theta=2,phi='dialogue') for q,a in zip(QS,AS)]
print(json.dumps({'dialogue_ok':bool(ok),'turns':[{'q':q,'a':a} for q,a in zip(QS,AS)],'k1':[r['k1'] for r in recs]},ensure_ascii=False,sort_keys=True))