"""Use velocities flagged valid in the epoch tables. Compare each binary's own photometric clock to the other."""
from epochs import *
from scipy.optimize import least_squares
def cycles(i,k,t):
 m=model(i,k)
 return (phase(m,t)-m.derived_primary_ecl_phase)%1
def runone(i,k):
 d=pd.read_csv(f'rv/s{i}_{k}.csv').sort_values('obs_time_rv')
 f=d[d.rv_validity_flag&d.radial_velocity.notna()&(d.radial_velocity_error>0)]
 print(i,k,'rows',len(d),'velocities',d.radial_velocity.notna().sum(),'valid',len(f),flush=True)
 if len(f)<9:return []
 t=f.obs_time_rv.to_numpy()
 y=f.radial_velocity.to_numpy()
 er=np.maximum(f.radial_velocity_error.to_numpy(),2)
 tgap=np.cumsum(np.r_[False,np.diff(t)>1.])
 g=np.unique(tgap)
 rng=np.random.default_rng(6920+i+k)
 out=[]
 for label,j,h in [('constant',k,0),('own',k,1),('half_period',k,2),('swapped',3-k,1),('free_phase',k,1)]:
  ph=2*np.pi*cycles(i,j,t)*h
  X=np.ones((len(t),1))
  if h:X=np.c_[X,np.sin(ph)]
  if label=='free_phase':X=np.c_[X,np.cos(ph)]
  def fit(x,y1=None):
   v=(y if y1 is None else y1)
   return least_squares(lambda p:(X[x]@p-v[x])/er[x],np.zeros(X.shape[1]),loss='soft_l1',f_scale=1.5).x
  b=fit(np.ones(len(t),bool));yp=X@b
  test=np.zeros(len(y))
  for block in g:
   test[tgap==block]=X[tgap==block]@fit(tgap!=block)
  se=np.full(4,np.nan);tail=np.nan
  if label=='own':
   idx=[np.flatnonzero(tgap==q) for q in g]
   boot=np.array([fit(np.hstack([idx[j] for j in rng.integers(len(idx),size=len(idx))])) for _ in range(1500)])
   se=np.percentile(boot,[2.5,97.5],axis=0).T.ravel()
   # Sign-flip entire visits around a fitted constant, preserving errors and grouping.
   # The test statistic is the absolute weighted covariance with the pre-specified sine.
   W=1./er**2
   s=X[:,1]-np.average(X[:,1],weights=W)
   z=W*s*(y-np.average(y,weights=W))
   by=np.array([z[a].sum() for a in idx])
   null=rng.choice([-1.,1.],size=(10000,len(g)))@by
   tail=(np.abs(null)>=abs(by.sum())-1e-10).sum()
   pd.DataFrame(dict(time=t,group=tgap,phase=ph/(2*np.pi),velocity=y,err=er,model=yp,leave_out=test)).to_csv(f'rv/check{i}_{k}.csv',index=False)
  out.append([i,k,label,len(f),len(g),*np.pad(b,(0,3-len(b)),constant_values=np.nan),np.mean((y-yp)**2)**.5,np.mean((y-test)**2)**.5,np.median(abs(y-test)),*se,tail])
 return out
def main():
 rows=[]
 for i in [105,200,220,221,222]:
  for k in (1,2):rows.extend(runone(i,k))
 a=pd.DataFrame(rows,columns='i k model n groups gamma sin_k cos_k fit_rms cv_rms cv_mad lo_gamma hi_gamma lo_k hi_k flips'.split())
 a.to_csv('pairrv.csv',index=False)
 print(a.round(2).to_string(index=False))
if __name__=='__main__':main()
