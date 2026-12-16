# -*- coding: utf-8 -*-
"""neuroscience_enrich — 按神经学/人脑研究丰富孪生脑:海马/皮层预测编码/丘脑/基底核/小脑/杏仁核/前额叶/注意/睡眠/奖赏预测误差/全局工作空间。每机制精确算子+底座映射。两遍同。五态。"""
from fractions import Fraction as F
import json,os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','底层重建_20261216'))
import fivestate as FS
def hippocampus_consolidate(stm,ltm,th=F(1,2)):
  for x in stm:
    if x[1]>=th: ltm.append(x[0])
  return ltm
def predictive_coding(obs,pred,lr=F(1,2)):
  err=obs-pred; pred2=pred+lr*err; return pred2, abs(obs-pred2)
def thalamus_relay(x,gate): return x if gate else None
def basal_ganglia(vals): return max(range(len(vals)),key=lambda i:vals[i])
def cerebellum_forward(state,model): return model(state)
def amygdala(x,val): return x*val
def pfc_maintain(buf,gate,new): return buf+[new] if gate else buf
def attention(err,gain): return err*gain
def sleep_downscale(w,f=F(9,10)): return [x*f for x in w]
def reward_pe(reward,pred): return reward-pred
def global_workspace(vals): return [max(vals)]*len(vals)
ltm=hippocampus_consolidate([('a',F(1)),('b',F(0))],[])
p2,e2=predictive_coding(F(1),F(0)); e0=abs(F(1)-F(0))
checks={
 '海马固化':ltm==['a'],
 '预测编码误差降':e2<e0,
 '丘脑relay':thalamus_relay(5,True)==5 and thalamus_relay(5,False) is None,
 '基底核选择':basal_ganglia([F(1),F(3),F(2)])==1,
 '小脑前向模型':cerebellum_forward(F(2),lambda s:s+1)==3,
 '杏仁核调幅':amygdala(F(2),F(3))==6,
 '前额叶工作记忆':pfc_maintain([1],True,2)==[1,2] and pfc_maintain([1],False,2)==[1],
 '注意增益':attention(F(2),F(3))==6,
 '睡眠下调稳态':sleep_downscale([F(10),F(20)])==[F(9),F(18)],
 '奖赏预测误差':reward_pe(F(1),F(1,2))==F(1,2),
 '全局工作空间':global_workspace([F(1),F(5)])==[F(5),F(5)],
}
BASEMAP={'海马固化':'π/联想','预测编码误差降':'δ误差/Dirichlet','丘脑relay':'∂路由','基底核选择':'相对选择/π','小脑前向模型':'JEPA接口/δ','杏仁核调幅':'参照物权重','前额叶工作记忆':'π门控','注意增益':'精度加权','睡眠下调稳态':'精度递推/稳态','奖赏预测误差':'δ残差','全局工作空间':'33→4耦合/广播'}
ok=all(checks.values())
recs=[FS.make('rule','人脑机制:'+n+'→'+BASEMAP[n],['若该机制算子判据不成立则无效'],evidence=['neuroscience_enrich.py'],theta=3,phi='neuro') for n in checks]
print(json.dumps({'n_mechanisms':len(checks),'all_verified':bool(ok),'base_map':BASEMAP,'k1_count':len(recs)},ensure_ascii=False,sort_keys=True))