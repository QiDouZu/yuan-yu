# -*- coding: utf-8 -*-
"""forward_model — 小脑前向模型学趋势(ramp零lag):拟合s_{t+1}=a*s_t+b, held-out下一步精确。补ramp缺口。两遍同。五态。"""
from fractions import Fraction as F
import json,os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','底层重建_20261216'))
import fivestate as FS
def fit(trans):
  xs=[s for s,_ in trans]; ys=[t for _,t in trans]; n=len(trans)
  mx=sum(xs)/n; my=sum(ys)/n
  sxx=sum((x-mx)**2 for x in xs); sxy=sum((x-mx)*(y-my) for x,y in trans)
  a=sxy/sxx; b=my-a*mx; return a,b
trans=[(F(1),F(2)),(F(2),F(3)),(F(3),F(4))]
a,b=fit(trans)
pred=a*F(4)+b
ok = a==1 and b==1 and pred==F(5)
r=FS.make('rule','小脑前向模型学ramp:a=1,b=1,held-out下一步=5精确(零lag)',['若拟合不精确或held-out错则前向模型无效'],evidence=['forward_model.py'],theta=3,phi='cerebellum')
print(json.dumps({'a':str(a),'b':str(b),'heldout_pred':str(pred),'zero_lag_ok':bool(ok),'k1':r['k1']},ensure_ascii=False,sort_keys=True))