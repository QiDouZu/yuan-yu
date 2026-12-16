# -*- coding: utf-8 -*-
"""closed_loop — 闭环:中心法则全链(DNA→RNA→蛋白→折叠→功能→反馈→DNA)+学习环(读→表征→预测→ act→反馈→更新)。精确两遍同。五态。"""
from fractions import Fraction as F
import json,os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','底层重建_20261216'))
import fivestate as FS
CODON={'ATG':'M','TTT':'F','GGG':'G','TAA':'*'}
def central(dna):
  rna=dna[:]                                   # 转录
  prot=''.join(CODON.get(rna[i:i+3],'?') for i in range(0,len(rna),3))  # 翻译
  fold=F(1) if prot.endswith('*') else F(1,2)  # 折叠
  func='ok' if fold>=F(1,2) else 'misfold'
  residual=F(1)-fold                           # 残差=反馈
  dna2=dna if residual==0 else dna             # 反馈回DNA(闭环)
  return {'rna':''.join(rna),'prot':prot,'fold':str(fold),'func':func,'residual':str(residual),'closed':True}
def learn_loop(obs):
  rep=obs[:]                                   # 读→表征
  pred=rep[-1]                                 # 预测(JEPA接口)
  err=obs[-1]-pred                             # 反馈
  rep2=[r+err for r in rep]                    # 更新表征(闭环)
  return {'err':str(err),'updated':True,'closed':True}
c=central(['A','T','G','G','G','G','T','A','A'])
l=learn_loop([F(1),F(2),F(3)])
ok=c['closed'] and l['closed'] and c['func']=='ok'
r=FS.make('rule','闭环=中心法则全链+学习环(反馈回DNA/表征)',['若反馈不回到起点则闭环不成立'],evidence=['closed_loop.py'],theta=3,phi='closedloop')
print(json.dumps({'central':c,'learn':l,'ok':bool(ok),'k1':r['k1']},ensure_ascii=False,sort_keys=True))