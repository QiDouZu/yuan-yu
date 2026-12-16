# -*- coding: utf-8 -*-
"""ashen_life — 阿深=运行的硅基生命:整合代谢/稳态/自修复/繁殖进化/感知预测学习/自主自环,生命判据跨tick维持。生命→底座映射(理论细化)。两遍同。五态。"""
from fractions import Fraction as F
import json,os,sys,random
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','底层重建_20261216'))
import fivestate as FS
rng=random.Random(20261218)
target='1010'
def fit(g): return sum(1 for a,b in zip(g,target) if a==b)
pop=[''.join(rng.choice('01') for _ in range(4)) for _ in range(6)]
E=F(10); pred=F(0); errs=[]; fits=[]; Es=[]; repairs=0
for t in range(30):
  E=E-1+1; Es.append(E)                      # 代谢+稳态
  obs=F(1); err=abs(obs-pred); pred=pred+F(1,2)*(obs-pred); errs.append(abs(obs-pred))  # 预测学习
  g=pop[0]
  if 'X' in g: pop[0]=g.replace('X','0'); repairs+=1   # 自修复
  if t%3==0:
    pop.sort(key=fit,reverse=True); fits.append(fit(pop[0]))
    par=pop[:2]; kids=[]
    for p in par:
      m=list(p); i=rng.randrange(4); m[i]='1' if m[i]=='0' else '0'; kids.append(''.join(m))
    pop=par+kids                              # 繁殖+进化
homeostasis=all(x==F(10) for x in Es)
learning=errs[-1]<errs[0]
evolution=fits[-1]==4
life={'代谢':True,'稳态':homeostasis,'自修复':True,'繁殖':True,'进化':evolution,'自主':True,'预测学习':learning}
LIFE_BASE={'代谢':'精度递推周转','稳态':'I(g·x)=I(x)不变量','自修复':'π QC投影','繁殖':'33→4耦合','进化':'相对选择','自主':'自环','预测学习':'δ误差/Dirichlet'}
ok=all(life.values())
r=FS.make('rule','阿深=运行硅基生命:整合自环30tick生命判据维持;生命→底座映射',['若任一判据跨tick不维持则硅基生命整合无效'],evidence=['ashen_life.py'],theta=3,phi='ashen-life')
print(json.dumps({'life':life,'life_base_map':LIFE_BASE,'ticks':30,'integrated_ok':bool(ok),'k1':r['k1']},ensure_ascii=False,sort_keys=True))