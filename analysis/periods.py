"""Look for frequency peaks without feeding in Gaia's period. Then compare templates on held-out nights."""
from zcheck import *
from astropy.timeseries import LombScargle
from scipy.optimize import minimize_scalar
import sys
def blind(t,Y):
 t=t-t.min()
 fit=LombScargle(t,Y)
 f,P=fit.autopower(method='fast',samples_per_peak=6,minimum_frequency=.1,maximum_frequency=12.)
 ids=np.argsort(np.where(np.isfinite(P),P,-np.inf))[::-1]
 choice=[]
 for j in ids:
  if any(abs(f[j]-v)<1.2/np.ptp(t) for v,p in choice):continue
  z=minimize_scalar(lambda q:-fit.power(q,method='chi2'),bounds=(f[j]-.3/np.ptp(t),f[j]+.3/np.ptp(t)),method='bounded',options={'xatol':1e-10})
  choice.append([z.x,-z.fun])
  if len(choice)==10:break
 return np.array(choice)
def check(i,k):
 d=zdata(i,k)
 if len(d)<40:return []
 d=d.groupby('oid',group_keys=False).filter(lambda g:len(g)>=15).copy()
 if len(d)<40:return []
 d['ym']=d.mag-d.groupby('oid').mag.transform('median')
 d=d[abs(d.ym)<2.8].copy()
 out=[]
 for label,g in [('before',d[d.train]),('after',d[~d.train]),('all',d)]:
  if len(g)<40:continue
  t=g.t.to_numpy();Y=g.ym.to_numpy()
  peaks=blind(t,Y)
  model1=model(i,k);model2=model(i,3-k)
  a=model1.frequency;b=model2.frequency
  delta=lambda nu:np.min(np.abs(peaks[:,0,None]-np.array([nu,2*nu])[None,:]),axis=1)*np.ptp(t)
  r1=delta(a);r2=delta(b)
  # use a single object id for the largest homogeneous series in the time range
  oid=g.oid.value_counts().index[0];L=g[g.oid==oid]
  t2=L.t.to_numpy();y=L.mag.to_numpy()
  x=pred(model1,t2);z=pred(model2,t2)
  def score(x,y):
   x=x-x.mean(axis=-1,keepdims=True)
   y=y-y.mean()
   with np.errstate(divide='ignore',invalid='ignore'):
    return x@y/np.sqrt((x*x).sum(axis=-1)*(y@y))
  r=score(x,y);ro=score(z,y)
  ph=np.arange(1024)/1024
  series=score(shape(model1,phase(model1,t2)[None,:]+ph[:,None]),y)
  # resample entire observing nights to preserve within-night clustering
  keys,group=np.unique(np.floor(L.mjd),return_inverse=True)
  rng=np.random.default_rng(1083+i*2+k)
  def boot():
   idx=[np.flatnonzero(group==j) for j in range(len(keys))]
   v=[]
   for _ in range(1200):
    q=np.hstack([idx[j] for j in rng.integers(len(idx),size=len(idx))]);v.append(score(x[q],y[q])-score(z[q],y[q]))
   return np.nanpercentile(v,[2.5,50,97.5])
  ci=boot() if label=='after' else [np.nan]*3
  best=int(np.nanargmax(series)) if np.isfinite(series).any() else 0
  out.append([i,k,label,len(g),np.ptp(t),1/a,*peaks[0],int(np.rint(peaks[0,0]/a)),r1[0],r2[0],int(np.argmax(r1<1))+1 if (r1<1).any() else 0,oid,L.b.iloc[0],len(L),len(keys),r,ro,frac(ph[best]),series[best],*ci])
 return out
def run(seq):
 out=[]
 for i in seq:
  for k in [1,2]:out+=check(i,k)
 d=pd.DataFrame(out,columns='i k split allN span P frequency power harmonic d_own d_other own_rank oid band n nights r r_other phase best_r diff_low diff_mid diff_high'.split())
 d.to_csv('periods.csv',index=False)
 print(d[(d.split=='after')|(d.split=='all')][['i','k','split','allN','P','frequency','power','harmonic','d_own','own_rank','r','r_other','phase','diff_low']].round(3).to_string(index=False))
if __name__=='__main__':run(list(map(int,sys.argv[1:])) or [105,200,94,203,210,212,216,217])
