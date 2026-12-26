"""Fixed-grid selection diagnostic. Simulate new transits at the actual times and scan angles.
The null is fitted cubic drift. The injection is the projected, locally fitted orbit.
The same unconstrained grid search is used for all realizations including the real data.
"""
import numpy as np,pandas as pd
from orbitcompare import Model,visits,out,tags
def grid():
 p=np.geomspace(200,6000,181)
 e=[(0,0)]+[(r*np.cos(w),r*np.sin(w)) for r in (.25,.5,.7) for w in np.arange(8)*np.pi/4]
 return np.array([[np.log(t),a,b] for t in p for a,b in e])
def basis(X):
 return np.linalg.qr(X,mode='reduced')[0]
def trial(tag,period,seed,n=512):
 rng=np.random.default_rng(seed)
 d=visits('q/'+tag+'.csv')
 m=Model(d,group=.12)
 center,_=m.peak(period)
 shape=m.trace(center[None,:])[0]
 def signal(z):
  x=np.c_[m.X,z]
  return x@np.linalg.lstsq(m.W@x,m.W@d[3],rcond=None)[0]
 # Noiseless fitted signals with fresh noise. Neither simulated series contains real residuals.
 a=signal(m.drift);b=signal(shape)
 noise=np.linalg.solve(m.W,rng.normal(size=(len(m.t),2*n)))
 sims=np.c_[d[3],a[:,None]+noise[:,:n],b[:,None]+noise[:,n:]]
 gr=grid();p=np.exp(gr[:,0]);rows=[]
 for label,k in [('all',len(m.t)),('early',int(len(m.t)*.75))]:
  obj=Model(d[:,:k],group=.12)
  Y=obj.P@sims[:k]
  cubic=np.sum((basis(obj.P@obj.drift).T@Y)**2,axis=0)
  top=np.full(len(cubic),-np.inf);win=top.copy()
  for subset in np.array_split(np.arange(len(p)),12):
   Q=basis(obj.P@obj.trace(gr[subset]))
   Z=Q.transpose(0,2,1).reshape(-1,k)@Y
   score=(Z.reshape(len(Q),4,-1)**2).sum(1)-cubic
   take=np.argmax(score,axis=0);best=score[take,np.arange(len(top))]
   change=best>top;top[change]=best[change];win[change]=p[subset[take[change]]]
  z=top[1:n+1];v=top[n+1:];w=win[n+1:]
  threshold=np.quantile(z,.99);ref=np.exp(center[0])
  r=[tag,label,k,n,ref,win[0],top[0],threshold,int((z>=top[0]).sum()),int((v>threshold).sum()),int((abs(w/ref-1)<.15).sum()),int((w>5900).sum()),*np.quantile(w,[.05,.5,.95])]
  rows.append(r);print(np.round(r[2:],2),flush=True)
 return rows
if __name__=='__main__':
 rows=[]
 for j,period in enumerate([1273,1703,1121,904]):
  print(tags[j],flush=True);rows+=trial(tags[j],period,4179+j)
  pd.DataFrame(rows,columns='source span nvisits trials injected_P best_grid_P delta_chi2 cubic_null_q99 null_ge_observed injections_above_q99 injections_within_15pct injections_near_cap p05 p50 p95'.split()).to_csv(out/'inject.csv',index=False)
