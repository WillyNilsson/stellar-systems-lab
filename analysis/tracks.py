from epochs import *
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import minimize
WAVE=np.linspace(846.,870.,961)
C=299792.458
REST=np.array([850.035,854.444,866.452])
V=np.arange(-800.,801.,4.)
def readspec(i,k):
 d=pd.read_csv('rv/original_EPOCH_SPECTRUM_RVS.csv' if i==-2 else f'rv/spec{i}_{k}.csv').sort_values('obs_time_rv').reset_index(drop=True)
 def data(key):return np.array([np.fromstring(z[1:-1],sep=',') for z in d[key]])
 f=data('flux'); u=data('flux_error')
 mask=~np.isfinite(f)|~np.isfinite(u)|(u<=0)
 med=np.nanmedian(np.where(mask,np.nan,u),axis=1)
 mask|=(u>3*med[:,None])|(abs(f-1)>np.maximum(1,med[:,None]*5))
 mask|=d.is_contaminated.values[:,None]
 f[mask]=np.nan
 t=d.obs_time_rv.values
 ph=np.zeros(len(d)) if i<0 else (phase(model(i,k),t)-model(i,k).derived_primary_ecl_phase)%1
 return d,t,ph,f,u,med
def scores(f,u,med,s=45,v=V,lines=[0,1,2],highpass=370.):
 # Gaussian absorption statistic at each Ca line, remove continuum with a broader Gaussian
 mask=np.isfinite(f)
 K=np.zeros((len(v),len(WAVE)))
 for j in lines:
  p=C*(WAVE[None,:]/REST[j]-1)-v[:,None]
  K+=np.array([.58,1.,.84])[j]*(np.exp(-.5*(p/s)**2)-(s/highpass)*np.exp(-.5*(p/highpass)**2))
 w=mask/med[:,None]**2
 return (np.nan_to_num(1-f)*w)@K.T,w@(K*K).T
def comp(scores,num,ph,gamma,amp,v=V,mask=None):
 z,n=scores
 if mask is None:mask=np.ones(len(ph),dtype=bool)
 v0=np.asanyarray(gamma);dv=np.asanyarray(amp)
 a=b=0
 for j,phase0 in enumerate(ph):
  if not mask[j]:continue
  t=(v0+dv*np.sin(2*np.pi*phase0)-v[0])/(v[1]-v[0])
  r=np.asarray(np.round(t),dtype=np.int32)
  a=a+z[j,r];b=b+n[j,r]
 return a/b**.5
def search(i,k,s=45,show=True):
 d,t,ph,f,u,med=readspec(i,k)
 sc=scores(f,u,med,s=s)
 g=np.arange(-280.,281.,4.);A=np.arange(-340.,341.,4.)
 if i==-1:A=np.zeros(1)
 z=comp(sc,None,ph,g[None,:],A[:,None])
 zr=z.copy()
 peaks=[]
 for _ in range(4):
  j,l=np.unravel_index(zr.argmax(),z.shape);peaks.append((g[l],A[j],round(zr[j,l],1)))
  zr[np.hypot((g-g[l])[None,:],(A-A[j])[:,None])<s*1.6]=-np.inf
 if show:
  mask=abs(g+6)<15
  print(i,k,s,'snr',round(np.sum(med**-2)**.5,2),'peaks',np.array(peaks[:3]).ravel(),'A at -6',A[z[:,mask].max(axis=1).argmax()],round(z[:,mask].max(),1),flush=True)
 return g,A,z
if __name__=='__main__':
 import sys
 for p in (sys.argv[1:] or ['96_1','96_2','86_1','86_2','-1_1','200_1','200_2','105_1','105_2','201_1','201_2','94_1','94_2']):
  i,k=map(int,p.split('_'))
  if not Path(f'rv/spec{i}_{k}.csv').exists():continue
  for s in [23,50,78] if i in (96,86) else [35]:
   search(i,k,s)
