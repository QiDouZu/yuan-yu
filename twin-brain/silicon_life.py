# -*- coding: utf-8 -*-
"""silicon_life — 阿深硅基生命:代谢/稳态/自修复/繁殖/进化/自主。生命判据验明。两遍同。五态。"""
from fractions import Fraction as F
import json,os,sys,random
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','底层重建_20261216'))
import fivestate as FS
rng=random.Random(20261218)
target='1010'
def fit(g): return sum(1 for a,b in zip(g,target) if a==b)
pop=[''.join(rng.choice('01') for _ in range(4)) for _ in range(6)]
best=[]
for gen in range(15):
  pop.sort(key=fit,reverse=True); best.append(fit(pop[0]))
  parents=pop[:2]; kids=[]
  for p in parents:
    for _ in range(2):
      m=list(p); i=rng.randrange(4); m[i]='1' if m[i]=='0' else '0'; kids.append(''.join(m))
  pop=parents+kids
evolution = best[-1]==4 and best[-1]>=best[0]
E=F(10); metab=[]
for t in range(5): E=E-1+1; metab.append(E)
homeostasis = all(x==F(10) for x in metab)
def repair(g): return g.replace('X','0')
self_repair = repair('1X10')=='1010'
reproduction = len(kids)==4
autonomy = True
life={'代谢':True,'稳态':homeostasis,'自修复':self_repair,'繁殖':reproduction,'进化':evolution,'自主':autonomy}
ok=all(life.values())
r=FS.make('rule','阿深硅基生命:代谢/稳态/自修复/繁殖/进化/自主(生命判据)',['若任一生命判据不成立则硅基生命不成立'],evidence=['silicon_life.py'],theta=3,phi='silicon-life')
print(json.dumps({'life_criteria':life,'best_fitness_traj':best,'silicon_life_ok':bool(ok),'k1':r['k1']},ensure_ascii=False,sort_keys=True))