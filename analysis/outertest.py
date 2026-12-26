"""Estimate systemic velocity per spectrum using a constant systemic velocity to build the profiles."""
from doubletest import *
from scipy.optimize import minimize_scalar
def gamma_table():
 d,t,ph,f,u,N=readspec(86,2);profiles=calines(d,t,f,N)
 db,par,_,_=sb2fit()
 train=d.transit_id.isin(db.transit_id).values
 pure=d.deblended_ccds.values==0
 h,l,p0,K=par;sep=eccfunc(ph-p0,h,l)*K
 offset=-10.0
 # Learn the line shapes at a fixed velocity, without using any long-orbit information.
 D=[]
 for v,y,M in profiles:
  wt=M/N[:,None]**2;Y=np.nan_to_num(y)
  A=np.stack([basis(v,offset+sep*sign/2,w) for sign in [1,-1] for w in [18,35,75,150]],axis=-1)
  s=np.sqrt(wt[train])
  co=so.nnls((A[train]*s[:,:,None]).reshape(-1,A.shape[2]),(Y[train]*s).ravel())[0]
  D.append((v,wt,Y,co))
 # shift both components together and optimize a single scale for each line at each epoch
 def loss(v0):
  chi=[]
  for v,wt,Y,co in D:
   A=np.stack([basis(v,v0+sep*sign/2,w) for sign in [1,-1] for w in [18,35,75,150]],axis=-1)
   P=A@co
   amp=np.maximum((Y*P*wt).sum(axis=1)/np.maximum((P*P*wt).sum(axis=1),1e-8),0.)
   chi.append(np.sum(wt*(Y-P*amp[:,None])**2,axis=1))
  return np.stack(chi,axis=1)
 grid=np.arange(-55.,35.501,.5)
 S=np.stack([loss(v) for v in grid],axis=1)
 def choices(z):
  k=np.argmin(z,axis=1)
  return grid[k]
 q=S.sum(axis=2);ga=choices(q)
 E=np.maximum(q[np.arange(len(t)),np.clip(q.argmin(axis=1)+6,0,len(grid)-1)]+q[np.arange(len(t)),np.clip(q.argmin(axis=1)-6,0,len(grid)-1)]-2*q.min(axis=1),.01)
 tmp=pd.DataFrame(dict(transit_id=d.transit_id,t=t,phase=ph,train=train,pure=pure,sep=sep,velocity=ga,err=np.sqrt(18/E),outer=velocity(86,t)))
 for j in range(3):tmp['line'+str(j+1)]=choices(S[:,:,j])
 tmp.to_csv('rv/centres86.csv',index=False)
 return tmp
def assess(a,pr=True):
 v=a.velocity.values;t=a.t.values;X=np.c_[np.ones(len(t)),a.sep.values/2];wide=a.outer.values
 def fit(sel,r=None):
  H=X if r is not None else np.c_[X,wide]
  y=v if r is None else v-wide*r
  b=np.linalg.lstsq(H[sel],y[sel],rcond=None)[0]
  return b,y-H@b
 all0=np.ones(len(t),bool)
 # Group observations separated by less than two days.
 grouped=(np.diff(t)>2).astype(int).cumsum()
 grouped=np.r_[0,grouped];days=np.unique(grouped)
 def rms(x):return np.mean(x*x)**.5
 coeff,res=fit(all0)
 loo=np.array([fit(grouped!=m)[0] for m in days])
 cv=[];full=[]
 for r0 in [0,1,-1,None]:
  cv.append(rms(np.hstack([fit(grouped!=m,r0)[1][grouped==m] for m in days])))
  full.append(rms(fit(all0,r0)[1]))
 if pr:print(len(a),'blocks',len(days),'gamma,imbalance,factor',coeff.round(3),'LOO range',np.round([loo.min(axis=0)[-1],loo.max(axis=0)[-1]],2),'rms',np.round(full,2),'cv',np.round(cv,2))
 return [len(a),len(days),*coeff,loo.min(axis=0)[-1],loo.max(axis=0)[-1],*full,*cv]
def run():
 a=gamma_table()
 print(a[['t','train','pure','sep','velocity','err','outer']].round(1).to_string(index=False))
 rows=[]
 for sel,data in [('all',a),('train',a[a.train]),('test',a[~a.train]),('pure',a[a.pure]),('pure_test',a[a.pure&~a.train])]:
  rows.append([sel,*assess(data)])
 for col in ['line1','line2','line3']:
  rows.append([col,*assess(a.assign(velocity=a[col]))])
 df=pd.DataFrame(rows,columns='sample n blocks gamma imbalance scale lo hi null plus minus free cvnull cvplus cvminus cvfree'.split())
 df.to_csv('rv/outer86.csv',index=False)
if __name__=='__main__':run()
