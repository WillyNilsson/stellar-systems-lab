from tracks import *
from reorbit import Fit,visits
import shutil
def motion(P,e,T,z,t,bias=0):
 B=z[-4:].reshape(2,2)
 val,vec=np.linalg.eigh(B@B.T)
 depth=vec[:,0]*np.sqrt(val[1]-val[0])
 M=(t-T)*2*np.pi/P
 E=M+0.85*e*np.sign(np.sin(M))
 for _ in range(20):E-=(E-e*np.sin(E)-M)/(1-e*np.cos(E))
 return 4.74047*2*np.pi/P/(z[2]+bias)*(-depth[0]*np.sin(E)+depth[1]*np.sqrt(1-e*e)*np.cos(E))/(1-e*np.cos(E))
def orbits(i,t):
 if i==-1:
  a=Fit(visits('tri/epoch'))
  q=a.opt([485,.08,0]).x;z=a.solve(q)[1]
  return motion(q[0]/365.25,q[1],q[2]*q[0]/(2*np.pi*365.25),z,(t-2739.375)/365.25)
 r=pd.read_csv('rv/redjoint.csv').iloc[0].to_numpy()
 return motion(*r[:3],r[3:],2010+t/365.25,.057)
def specall(i,s=22,dump=True):
 d,t,ph,f,u,med=readspec(i,1)
 vels=orbits(i,t)
 print('ID',i,len(t),'SNR approx',np.round([np.min(1/med),np.median(1/med),np.max(1/med),np.sum(1/med**2)**.5],3),'velocity',vels.min(),vels.max(),flush=True)
 g=np.arange(-500,501,2)
 z,q=scores(f,u,med,s=s,highpass=270.)
 C=[];W=[]
 for sign in [0,-1,1]:
  raw=np.array([np.interp(g+sign*vels[j],V,a) for j,a in enumerate(z)])
  den=np.array([np.interp(g+sign*vels[j],V,a) for j,a in enumerate(q)])
  C.append(raw);W.append(den)
 C=np.stack(C);W=np.stack(W);total=W.sum(axis=1)**.5
 k0=C.sum(axis=1)/total
 rng=np.random.default_rng(8552)
 signs=rng.choice([-1.,1.],size=(4096,len(t)))
 # approximate look-elsewhere diagnostic under symmetric noise
 null=(signs@(C/total[:,None,:]).transpose(1,0,2).reshape(len(t),-1)).max(axis=1)
 ix,j=np.unravel_index(k0.argmax(),k0.shape)
 print('maxima',g[k0.argmax(axis=1)],k0.max(axis=1).round(2),'null >= max',(null>=k0.max()).sum(),'/',len(null),'null q95',np.percentile(null,95).round(2))
 for k in [np.arange(len(t))%2==0,np.arange(len(t))<len(t)//2]:
  zz=[C[ix,take].sum(axis=0)/W[ix,take].sum(axis=0)**.5 for take in [k,~k]]
  print('halves',[(g[x.argmax()],round(x.max(),2),round(x[j],2)) for x in zz])
 if dump:
  stem='rv/stack'+str(i)
  np.savetxt(stem+'.csv',np.c_[g,k0.T],header='km_s,constant,minus,plus',delimiter=',',comments='')
  np.savetxt(stem+'_epochs.csv',np.c_[t,vels,med],header='TCB_day,one_RV_sign_km_s,noise',delimiter=',',comments='')
  mask=np.isfinite(f);w=mask/med[:,None]**2
  ff=np.sum(w*np.nan_to_num(f),axis=0)/w.sum(axis=0)
  np.savetxt(stem+'_flux.csv',np.c_[WAVE,ff,w.sum(axis=0)**-.5],header='nm,flux,noise_approx',delimiter=',',comments='')
if __name__=='__main__':
 for i in [-2,-1]:specall(i)
