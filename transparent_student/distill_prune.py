import sys, numpy as np, json, time
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.path.insert(0, r'D:\大肥鱼工作区\元语\transparent_student')
import bio_slime_student as b
def softmax(Z):
    Z=Z-Z.max(axis=1,keepdims=True); E=np.exp(Z); return E/E.sum(axis=1,keepdims=True)
def train_init(X,y,W1,b1,W2,b2,lr=0.01,epochs=500):
    H=W1.shape[1]; K=4; n=len(X); Y=np.eye(K)[y]
    ps=[W1,b1,W2,b2]; ms=[np.zeros_like(p) for p in ps]; vs=[np.zeros_like(p) for p in ps]; t=0
    for ep in range(epochs):
        h=np.tanh(X@W1+b1); P=softmax(h@W2+b2)
        dz=(P-Y)/n; gW2=h.T@dz; gb2=dz.sum(0); dh=(dz@W2.T)*(1-h*h); gW1=X.T@dh; gb1=dh.sum(0); t+=1
        for p,g,m,v in zip(ps,[gW1,gb1,gW2,gb2],ms,vs):
            m[:]=0.9*m+0.1*g; v[:]=0.999*v+0.001*g*g
            p-=lr*(m/(1-0.9**t))/(np.sqrt(v/(1-0.999**t))+1e-8)
    return ps
rng=np.random.default_rng(20261218+100)
Xtr=rng.uniform(-1,1,(4000,3)); ytr=b.teacher_query(Xtr)
Xe=rng.uniform(-1,1,(1500,3)); yT=b.teacher_query(Xe)
S=b.train_mlp(Xtr,ytr,H=16,lr=0.01,epochs=700)
W1,b1,W2,b2=S
def pred(P,X): W1,b1,W2,b2=P; return (np.tanh(X@W1+b1)@W2+b2).argmax(1)
base=float((pred(S,Xe)==yT).mean()); print('full params=148 H=16 fidelity=%.4f'%base)
# unit importance: norm of in-column * norm of out-row
imp=np.linalg.norm(W1,axis=0)*np.linalg.norm(W2,axis=1)
order=np.argsort(-imp)
print('importance order:', order.tolist())
res=[{'k':16,'params':148,'fidelity':base,'note':'full (no prune)'}]
for k in [12,10,8,6,5,4,3,2,1]:
    keep=order[:k]
    W1k=W1[:,keep].copy(); b1k=b1[keep].copy(); W2k=W2[keep,:].copy(); b2k=b2.copy()
    P=train_init(Xtr,ytr,W1k,b1k,W2k,b2k,lr=0.01,epochs=600)
    fid=float((pred(P,Xe)==yT).mean()); res.append({'k':k,'params':8*k+4,'fidelity':round(fid,4)})
    print('k=%d params=%d fidelity=%.4f'%(k,8*k+4,fid),flush=True)
import os
json.dump(res,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'out_prune','prune_curve.json'),'w'),indent=1)