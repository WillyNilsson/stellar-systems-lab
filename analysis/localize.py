from tessplot import *
from scipy.special import erf
from scipy.ndimage import uniform_filter1d
def filtered(t,a,w=.56):
 # remove slow trends identically from every pixel and both predictors
 b=np.empty_like(a)
 dt=np.median(np.diff(t));n=int(w/dt+.5)//2*2+1
 for z in np.split(np.arange(len(t)),np.flatnonzero(np.diff(t)>max(.1,6*dt))+1):
  b[z]=a[z]-uniform_filter1d(a[z],n,axis=0,mode='reflect')
 return b
def curves(i,t):
 t0=timeconvert(t);dt=np.median(np.diff(t))
 B=[]
 for k in (1,2):
  m=model(i,k)
  b=np.mean([10**(-.4*pred(m,t0+dt*j/8)) for j in np.arange(-3.5,4,1)],axis=0)
  B.append(b)
 return np.column_stack(B)
def fitprf(a,ctr):
 y,x=np.indices(a.shape)
 def ps(t,k,s):return .5*(erf((t+.5-k)/s/np.sqrt(2))-erf((t-.5-k)/s/np.sqrt(2)))
 def func(v):
  x0,y0,amp,b,wx,wy=v
  return (amp*ps(x,x0,wx)*ps(y,y0,wy)+b-a).ravel()
 amp=max(a.max(),1e-4)
 r=least_squares(func,[*ctr,amp*3,0,.7,.7],bounds=([*(ctr-2.6),0,-np.inf,.32,.32],[*(ctr+2.6),np.inf,np.inf,1.42,1.42]),max_nfev=100)
 return r.x
def run(i,n):
 t,d,pos,coords=raw(i,n)
 ctr=pos.mean(axis=0)
 y,x=np.indices(d.shape[1:]);distance=np.hypot(x-ctr[0],y-ctr[1])
 ap=distance<1.6
 B=curves(i,t)
 d=d-np.nanmedian(d[:,distance>3.9],axis=1)[:,None,None]
 F=filtered(t,d);A=filtered(t,B)
 # robustly remove frames with high image-wide scatter or severe outliers after regression
 metric=np.median(abs(F),axis=(1,2));keep=metric<np.median(metric)*5
 Y=F.reshape(len(t),-1)
 for z in range(3):
  b=np.linalg.lstsq(A[keep],Y[keep],rcond=None)[0]
  r=(Y-A@b)[:,ap.ravel()].sum(axis=1)
  keep=(metric<np.median(metric)*5)&(abs(r-np.median(r))<6*1.4826*np.median(abs(r-np.median(r))))
 sub=Y[:,ap.ravel()].sum(axis=1)
 g=b.reshape(2,*x.shape)
 loc=np.array([fitprf(g[z],ctr) for z in range(2)])
 predap=b[:,ap.ravel()].sum(axis=1)
 e=sub-A@predap
 corr=[np.corrcoef(A[keep,k],(sub-A[:,1-k]*predap[1-k])[keep])[0,1] for k in range(2)]
 # day-cluster sandwich errors
 block=np.floor(t).astype(int);M=np.linalg.inv(A[keep].T@A[keep])
 v=np.array([M@A[w].T@e[w] for j in np.unique(block) if (w:=keep&(block==j)).any()])
 sig=np.sqrt(np.sum(v**2,axis=0))*np.sqrt(len(v)/(len(v)-1))
 proj=pos[1]-pos[0];rel=loc[1,:2]-loc[0,:2]
 cache=Path('tc');cache.mkdir(exist_ok=True)
 np.savez(cache/f'{i}_{n}.npz',t=t,F=F.astype('float32'),A=A,g=g,loc=loc,pos=pos,B=B,keep=keep,corr=corr,amp=predap,sub=sub,err=sig)
 return [i,n,len(t),sum(keep),np.round(t.min(),2),np.round(t.max(),2),*predap,*sig,*corr,np.linalg.norm(proj),np.linalg.norm(rel),rel@proj/(proj@proj),np.linalg.norm(rel-proj),*np.linalg.norm(loc[:,:2]-pos,axis=1)]
