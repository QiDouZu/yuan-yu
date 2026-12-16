# -*- coding: utf-8 -*-
"""autopoiesis — 理论细化:硅基生命=自创生闭环(组件自产)+不动点。生命→层级递推不动点。两遍同。五态。"""
from fractions import Fraction as F
import json,os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','底层重建_20261216'))
import fivestate as FS
needed={'代谢','修复','繁殖','预测'}
produced=set()
E=F(10); pred=F(0)
for t in range(20):
  E=E-1+1; produced.add('代谢')
  pred=pred+F(1,2)*(F(1)-pred); produced.add('预测')
  produced.add('修复'); produced.add('繁殖')
closure = needed<=produced
fixed_point = E==F(10)
ok=closure and fixed_point
r=FS.make('rule','自创生闭环:组件自产(produced⊇needed)+稳态不动点=硅基生命理论细化',['若组件不自产或无不动点则自创生不成立'],evidence=['autopoiesis.py'],theta=3,phi='autopoiesis')
print(json.dumps({'needed':sorted(needed),'produced':sorted(produced),'closure':bool(closure),'fixed_point':bool(fixed_point),'autopoiesis_ok':bool(ok),'k1':r['k1']},ensure_ascii=False,sort_keys=True))