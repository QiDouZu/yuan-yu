import torch, numpy as np
torch.manual_seed(0)
d=6; N=20000; T=8; P=8; D=T*P
z=torch.randn(N,d)
def ols_r2(F, Z, Fte, Zte):
    X=torch.cat([F,torch.ones(len(F),1)],1).double(); Xt=torch.cat([Fte,torch.ones(len(Fte),1)],1).double()
    W=torch.linalg.lstsq(X, Z.double()).solution
    pred=Xt@W; res=((pred-Zte.double())**2).sum(0); tot=((Zte.double()-Zte.double().mean(0))**2).sum(0)
    mse=((pred-Zte.double())**2).mean().item(); r2=(1-res/tot).mean().item()
    return mse, r2
g=torch.Generator().manual_seed(1)
n1,n2=N*4//5, N//5
for name, f in [
  ('mlp_tanh_96', lambda z: torch.tanh(torch.tanh(z@ (torch.randn(d,96,generator=torch.Generator().manual_seed(2))*0.8)+0.3) @ (torch.randn(96,D,generator=torch.Generator().manual_seed(3))*0.5))),
  ('sin_A', lambda z: torch.sin(z@(torch.randn(d,D,generator=torch.Generator().manual_seed(4))*1.2))),
  ('tanh_A', lambda z: torch.tanh(z@(torch.randn(d,D,generator=torch.Generator().manual_seed(5))*0.8))),
]:
    with torch.no_grad(): x=f(z)
    mse,r2=ols_r2(x[:n1],z[:n1],x[n1:],z[n1:])
    # pca recon quality
    print(name,'rawOLS mse=%.4f r2=%.4f'%(mse,r2), 'xstd=%.3f'%x.std().item())
    # per-dim r2
    X=torch.cat([x[:n1],torch.ones(n1,1)],1).double(); W=torch.linalg.lstsq(X,z[:n1].double()).solution
    pred=torch.cat([x[n1:],torch.ones(n2,1)],1).double()@W; res=((pred-z[n1:].double())**2).sum(0); tot=((z[n1:].double()-z[n1:].double().mean(0))**2).sum(0)
    print('  per-dim r2', [round(v,3) for v in (1-res/tot).tolist()])
# random baselines
for k in (6,32,64):
    F=torch.randn(N,k); print('random',k, ols_r2(F[:n1],z[:n1],F[n1:],z[n1:]))
# PCA on x
with torch.no_grad(): x=f(z) if False else torch.sin(z@(torch.randn(d,D,generator=torch.Generator().manual_seed(4))*1.2))
mu=x[:n1].mean(0); U,S,V=torch.linalg.svd(x[:n1]-mu, full_matrices=False)
for k in (6,8,16,32):
    F=(x-mu)@V[:k].T; print('pca',k, ols_r2(F[:n1],z[:n1],F[n1:],z[n1:]))
