"""Nested velocity grid comparison. Train a line model on other visit groups, score held-out flux."""
import numpy as np,pandas as pd
from tracks import readspec,V,WAVE,C
from gescc import normalized,rv
from scipy.ndimage import gaussian_filter1d
from pathlib import Path
out=Path('challenges')
def templates(i):
 d,t,p,f,u,noise=readspec(i,2)
 z=[];q=[]
 x=WAVE/1.0002747
 weights=(np.isfinite(f)&(x>849.)&(x<869.7))/noise[:,None]**2
 target=np.nan_to_num(f-1)
 for j in range(5):
  for s in [15,40]:
   w,y,_,ok=normalized(f'ref{j}_HR21',190)
   y=gaussian_filter1d(y,s/C*np.median(w)/np.median(np.diff(w)))
   K=np.array([np.interp(x*(1-(v-rv[j])/C),w,y) for v in V])
   K-=gaussian_filter1d(K,190/C*859/.025,axis=1)
   K[:,x<848.0]=0
   z.append((target*weights)@K.T);q.append(weights@(K*K).T)
 return t,p,np.stack(z,axis=-1),np.stack(q,axis=-1)
def nested(i,repeats=249):
 t,p,Z,W=templates(i)
 group=np.cumsum(np.r_[False,np.diff(t)>1]);start=np.where(np.r_[True,np.diff(group)>0])[0]
 rng=np.random.default_rng(4138+i)
 gam,amp=np.meshgrid(np.arange(-240,241,12),np.arange(-240,241,12))
 g=gam.ravel();a=amp.ravel();stat=np.flatnonzero(np.repeat(a==0,10))
 rows=[];null=[]
 for rep in range(repeats+1):
  ph=p+(rng.random(len(start))[group] if rep else 0)
  pix=np.rint((g+a*np.sin(2*np.pi*ph[:,None])-V[0])/4).astype(int)
  def surface(X):
   return np.add.reduceat(X[np.arange(len(t))[:,None],pix],start,axis=0).reshape(len(start),-1)
  z=surface(Z);w=surface(W)
  train=z.sum(0)-z;info=w.sum(0)-w
  sn=train/np.sqrt(np.maximum(info,1e-12))
  ix=sn.argmax(1);fixed=stat[sn[:,stat].argmax(1)]
  score=[]
  for label,idx in [('orbit',ix),('static',fixed)]:
   select=(np.arange(len(start)),idx)
   u=np.maximum(0,train[select]/np.maximum(info[select],1.e-12))
   effect=(2*u*z[select]-u*u*w[select])
   if not rep:
    for m,c in enumerate(idx):
     rows.append([i,label,m,t[start[m]],g[c//10],a[c//10],c%10,u[m],effect[m]])
   score.append(effect.sum())
  null.append([i,rep,*score,score[0]-score[1]])
  if not rep:
   top=(z.sum(0)/np.sqrt(w.sum(0))).argmax()
   print(i,'global',g[top//10],a[top//10],top%10,'n groups',len(start),'cv',score,flush=True)
 print('exceed',i,sum(y[-1]>=null[0][-1] for y in null[1:]),flush=True)
 return rows,null
if __name__=='__main__':
 R=[];N=[]
 for i in [105,96]:
  r,n=nested(i);R+=r;N+=n
  pd.DataFrame(R,columns='i kind group day gamma K filter scale held_gain'.split()).to_csv(out/'rvgroups.csv',index=False)
  pd.DataFrame(N,columns='i rep orbital static delta'.split()).to_csv(out/'rvnull.csv',index=False)
