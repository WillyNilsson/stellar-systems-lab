"""Model comparisons on Gaia transits. All log evidence ratios are conditional on these noise laws.
Run from analysis/. Numerical integration uses a prior + local multivariate t importance mixture.
"""
import numpy as np, pandas as pd
from scipy.special import logsumexp
from scipy.stats import multivariate_t
from scipy.optimize import least_squares
from reorbit import visits,Fit
from pathlib import Path
out=Path('challenges')
tags=['carbon1_1','carbon1_2','86_2','96_1','86_1','96_2']
lo,hi=np.log([200,6000]); emax=.8
volume=np.pi*emax**2*(hi-lo)
def decode(q):
 l,k,h=np.asarray(q).T
 return np.exp(l),np.hypot(k,h),np.arctan2(h,k)
def design(t,s,c,q):
 p,e,w=decode(q)
 M=t[None,:]*(2*np.pi/p[:,None])-w[:,None]
 e=e[:,None]
 E=M+.85*e*np.sign(np.sin(M))
 for _ in range(8): E-=(E-e*np.sin(E)-M)/(1-e*np.cos(E))
 X=np.cos(E)-e;Y=np.sqrt(1-e*e)*np.sin(E)
 return np.stack((s*X,c*X,s*Y,c*Y),axis=2)
def sampleprior(rng,n):
 w=rng.uniform(-np.pi,np.pi,n);e=emax*np.sqrt(rng.random(n))
 return np.c_[rng.uniform(lo,hi,n),e*np.cos(w),e*np.sin(w)]
def wquant(x,w):
 i=np.argsort(x)
 return np.interp([.025,.5,.975],np.cumsum(w[i]),x[i])
class Model:
 def __init__(self,data,floor=.08,group=0.,harm=True):
  self.data=data
  t,h,p,y,err=data
  self.t=t;self.s=np.sin(h);self.c=np.cos(h)
  self.g=np.cumsum(np.r_[False,np.diff(t)>2])
  V=np.diag(err**2+floor**2)+group**2*(self.g[:,None]==self.g)
  self.W=np.linalg.inv(np.linalg.cholesky(V))
  X=Fit(data).L
  if harm:X=np.c_[X,np.sin(3*h),np.cos(3*h),np.sin(5*h),np.cos(5*h)]
  self.X=X
  self.B=np.linalg.pinv(self.W@X)
  self.P=(np.eye(len(t))-self.W@X@self.B)@self.W
  self.Y=self.P@y
  self.drift=np.concatenate([X[:,:2]*(t[:,None]/1000)**j for j in (2,3)],axis=1)
 def trace(self,q):return design(self.t,self.s,self.c,q)
 def score(self,Z,tau,full=False):
  D=self.P@Z
  H=D.swapaxes(-1,-2)
  K=H@D+np.eye(Z.shape[-1])/tau**2
  b=H@self.Y;C=np.linalg.inv(K)
  m=(C@b[...,None])[...,0]
  if full:return m,C
  return .5*((m*b).sum(-1)-np.linalg.slogdet(K*tau**2)[1])
 def peak(self,q):
  # Local Gaussian proposal only. The broad prior component covers other modes.
  def resid(x):
   p,e,w=x
   D=self.P@Fit(self.data).design((np.exp(p),e,w))[:,5:]
   return self.Y-D@np.linalg.lstsq(D,self.Y,rcond=None)[0]
  best=min((least_squares(resid,[np.log(q),.2,ph],bounds=([lo,0,-12],[hi,emax,12]),max_nfev=140)
             for ph in [-2.7,-1.2,0.,1.4,2.7]),key=lambda u:u.cost)
  l,e,w=best.x
  J=np.array([[1.,0.,0.],[0,np.cos(w),-e*np.sin(w)],[0,np.sin(w),e*np.cos(w)]])
  C=J@np.linalg.pinv(best.jac.T@best.jac)@J.T
  return np.array([l,e*np.cos(w),e*np.sin(w)]),C+np.diag([1e-8,1e-6,1e-6])
 def draw(self,start,rng,n):
  if start is None:return sampleprior(rng,n),np.zeros(n)
  mu,C=self.peak(start)
  law=multivariate_t(loc=mu,shape=1.6*C,df=4)
  q=np.vstack((sampleprior(rng,n//4),law.rvs(size=3*n//4,random_state=rng)))
  p,e,w=decode(q)
  q=q[(p>=200)&(p<=6000)&(e<=emax)]
  return q,-np.log(.25+.75*volume*law.pdf(q))
 def coeff(self,q,rng,tau):
  Z=self.trace(q)
  m,C=self.score(Z,tau,True)
  z=m+(np.linalg.cholesky(C)@rng.normal(size=m.shape+(1,)))[...,0]
  resid=self.data[3]-(Z@z[...,None])[...,0]
  c=(resid@self.W.T + rng.normal(size=resid.shape))@self.B.T
  alpha=np.linalg.norm(z.reshape(-1,2,2),2,axis=(1,2))
  p,e,w=decode(q)
  f=(alpha/c[:,2])**3/(p/365.25)**2
  return np.c_[p,e,alpha,c[:,2:5],f,w,z]
def run(tag,idx):
 raw=visits('q/'+tag+'.csv')
 start=[1273,1703,1121,904,None,None][idx]
 rng=np.random.default_rng(5720+idx)
 rows=[]
 configurations=[('standard',.08,0.,True),('group',.08,.12,True),('large',.2,0.,True),('plain',.08,0.,False)]
 for mode,floor,group,harm in configurations:
  obj=Model(raw,floor,group,harm)
  n=16384 if start else 32768
  scales=[.3,1.,3.] if mode=='standard' else [1.]
  allq=[];score=[];wgt=[]
  for j in range(2):
   q,w=obj.draw(start,rng,n);allq.append(q);wgt.append(w)
   v=[]
   for b in np.array_split(q,16):
    z=obj.trace(b)
    v.append(np.array([obj.score(z,s) for s in scales]).T)
   score.append(np.vstack(v))
  q=np.vstack(allq);p,e,w=decode(q)
  for l,tau in enumerate(scales):
   ref=np.array([0,obj.score(obj.drift[:,:2],tau),obj.score(obj.drift,tau)])
   for which in (['disk','uniform_e'] if mode=='standard' and tau==1. else ['disk']):
    L=np.concatenate([u[:,l]+a for u,a in zip(score,wgt)])
    if which=='uniform_e':L+=np.log(emax/(2*e))
    parts=[logsumexp(z)-np.log(n) for z in np.split(L,[len(allq[0])])]
    ell=logsumexp(L)-np.log(2*n);weights=np.exp(L-logsumexp(L))
    interval=wquant(p,weights)
    rows.append([tag,mode,which,tau,len(obj.t),ell,ell-ref[1],ell-ref[2],ell-max(ref),abs(parts[0]-parts[1]),1/(weights@weights),*interval])
    if tau==1 and which=='disk' and idx<2:
     pick=rng.choice(len(q),size=8192,p=weights)
     sample=np.vstack([obj.coeff(x,rng,tau) for x in np.array_split(q[pick],8)])
     # Optional draws stay local. Summaries in companion.py are portable.
     np.save(out/(tag+'-'+mode+'.npy'),sample)
 print(tag,'standard',np.round(rows[1][5:],3),flush=True)
 return rows
if __name__=='__main__':
 rows=[]
 for idx,tag in enumerate(tags):
  rows+=run(tag,idx)
  pd.DataFrame(rows,columns='source noise eccentricity tau n lnK_linear lnK_accel lnK_cubic lnK_best repeat_difference ess p025 p50 p975'.split()).to_csv(out/'models.csv',index=False)
