"""Fit one versus two shifted, smoothed empirical stellar spectra. Hold out wavelength intervals."""
from gescc import *
from scipy.optimize import minimize,minimize_scalar,nnls
import sys
def fit(h,j,target=None,widths=(18,30,45,65,90),data=None):
 if data is None:w,y,e,ok=normalized(h if target is None else f'ref{target}_{h}',190)
 else:w,y,e,ok=[v.copy() for v in data]
 ok[:100]=ok[-100:]=False
 if h=='HR21':
  for c in [849.802,854.209,866.214]:ok[abs(w-c)<.83]=False
 ok&=np.abs(y)<max(.26,5*np.nanmedian(e[ok]))
 w0,z,q,_=normalized(f'ref{j}_{h}',190)
 # A fixed template per test. Heliocentric wavelengths in the same spectrograph setting.
 seg=np.floor((w-w.min())/((w.max()-w.min())/12)).astype(int)
 def calc(width):
  convolved=gaussian_filter1d(z,width/C*np.median(w0)/np.median(np.diff(w0)))
  def shifted(v):return np.interp(w*(1.-(v-rv[j])/C),w0,convolved)
  def solve(selected,centres):
   X=np.stack([shifted(a) for a in centres],axis=1)
   beta=nnls(X[selected],y[selected])[0]
   pred=(X*beta).sum(axis=1)
   return np.mean((y-pred)[selected]**2),beta,pred
  # Grid search both velocities with no preference for opposite signs.
  grid=np.arange(-260.,261.,10.)
  bank=np.column_stack([shifted(a) for a in grid])
  def best(mask,n):
   def rss(v):return solve(mask,v)[0]*1e5
   A=bank[mask]
   b=A.T@y[mask]
   W=A.T@A
   w=np.diag(W)
   j=int(np.argmax(np.maximum(b,0)**2/w))
   if n==1:
    v=minimize_scalar(lambda t:rss([t]),bounds=(max(-260,grid[j]-12),min(260,grid[j]+12)),method='bounded').x
    return np.array([v]),solve(mask,[v])
   det=np.maximum(w[:,None]*w[None,:]-W*W,1e-14)
   amp=(b[:,None]*w[None,:]-b[None,:]*W)/det
   gain=b[:,None]*amp+b[None,:]*amp.T
   gain[(amp<0)|(amp.T<0)|(grid[None,:]-grid[:,None]<20)]=-np.inf
   ix=np.unravel_index(gain.argmax(),gain.shape)
   u=grid[list(ix)] if np.isfinite(gain[ix]) else np.sort([grid[j],(210. if grid[j]<0 else -210.)])
   v=minimize(rss,u,method='Nelder-Mead',bounds=[(-260,260)]*2,options={'initial_simplex':np.stack([u,u+[2.,0.],u+[0.,2.]]),'xatol':.1,'fatol':.0001,'maxiter':90}).x
   v=np.sort(v)
   return v,solve(mask,v)
  return best
 solvers=[(width,calc(width)) for width in widths]
 rows=[]
 for cut,mask in [('even',ok&(seg%2==0)),('odd',ok&(seg%2==1)),('all',ok)]:
  test=ok&~mask if cut!='all' else ok
  for n in [1,2]:
   trials=[(width,*solver(mask,n)) for width,solver in solvers]
   wid,v,(rss,beta,yhat)=min(trials,key=lambda t:t[2][0])
   cv=np.sqrt(np.mean((y-yhat)[test]**2))
   rows.append([h,target if target is not None else -1,j,cut,n,wid,v[0],v[1] if n==2 else np.nan,*np.pad(beta,(0,2-n)),rss**.5,cv,np.corrcoef(yhat[test],y[test])[0,1] if np.std(yhat[test]) else np.nan])
 return rows
def run():
 rows=[]
 for h in ['HR10','HR21']:
  for j in range(5):
   rows+=fit(h,j)
   # Cross-star single-object control, not an artificial noise-free copy of a template.
   rows+=fit(h,j,3 if j!=3 else 1)
   print(h,j,flush=True)
 a=pd.DataFrame(rows,columns='band target reference train n_profiles width v_1 v_2 a_1 a_2 train_rms test_rms test_r'.split())
 a.to_csv('eso/profile.csv',index=False)
 print(a[(a.train=='all')&(a.n_profiles==2)&(a.target==-1)].round(3).to_string(index=False))
 b=a[a.train!='all'].pivot(index=['band','target','reference','train'],columns='n_profiles',values='test_rms').reset_index()
 b['gain']=1-b[2]/b[1]
 print(b.groupby(['band','target']).gain.agg(['min','median','max']).round(4))
if __name__=='__main__':run()
