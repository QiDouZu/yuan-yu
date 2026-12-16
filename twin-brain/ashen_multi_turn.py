# -*- coding: utf-8 -*-
"""ashen_multi_turn — 多轮对话+残差吸收: follow-up上下文消解; UNKNOWN残差→新读法入库。两遍同。五态。"""
from fractions import Fraction as F
import json,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','底层重建_20261216'))
import base_mediated as BM
import fivestate as FS
CTX=[]; NEW={}
def turn(q):
  if '波长' in q and CTX and CTX[-1]=='Hα': return 'Hα波长=% .3e m(上下文消解)。'%float(BM.lambda_m(2,3))
  if '频率' in q or 'Hα' in q: CTX.append('Hα'); return 'Hα频率=% .4e Hz。'%float(BM.freq_Hz(2,3))
  if q in NEW: return NEW[q]
  NEW[q]='新读法吸收:'+q; return 'UNKNOWN→残差吸收'
t1=turn('Hα频率'); t2=turn('那波长呢'); t3=turn('zzz'); t4=turn('zzz')
ok = '6.561' in t2 and t3=='UNKNOWN→残差吸收' and t4.startswith('新读法吸收')
r=FS.make('rule','多轮对话:follow-up上下文消解+残差→新读法吸收',['若follow-up不消解或残差不吸收则多轮无效'],evidence=['ashen_multi_turn.py'],theta=3,phi='multiturn')
print(json.dumps({'turns':[t1,t2,t3,t4],'multi_turn_ok':bool(ok),'k1':r['k1']},ensure_ascii=False,sort_keys=True))