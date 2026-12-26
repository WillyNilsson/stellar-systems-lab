"""Exploratory velocity scoring using empirical GIRAFFE templates on Gaia RVS samples."""
from tracks import *
from gescc import normalized,rv
def table(k,j,s,mask='all'):
 d,t,ph,f,u,noise=readspec(105,k)
 valid=(t>0)
 if mask=='clean':valid=d.deblended_ccds.to_numpy()==0
 elif mask=='early':valid=t<np.median(t)
 elif mask=='late':valid=t>=np.median(t)
 w,y,_,ok=normalized(f'ref{j}_HR21',190)
 y=gaussian_filter1d(y,s/C*np.median(w)/np.median(np.diff(w)))
 # Air/vacuum relation here is adequate for template scoring at RVS resolution.
 x=WAVE/1.0002747
 u0=np.isfinite(f)&(x>849.)&(x<869.7)
 weights=(u0*valid[:,None])/noise[:,None]**2
 target=np.nan_to_num(f-1)
 u0=u0.astype(float)
 K=np.array([np.interp(x*(1-(v-rv[j])/C),w,y) for v in V])
 K-=gaussian_filter1d(K,190/C*859/.025,axis=1)
 K[:,x<848.0]=0
 z=(target*weights)@K.T
 q=weights@(K*K).T
 return z,q,ph
def run():
 rows=[]
 for k in (1,2):
  for j in [0,1,2,3,4]:
   for width in [15,40]:
    for mask in ['all','clean','early','late']:
     if j>0 and mask not in ['all']:continue
     z,q,p=table(k,j,width,mask)
     gamma=np.arange(-236,237,4);amp=np.arange(-244,245,4)
     a=comp((z,q),None,p,gamma[None,:],amp[:,None])
     drange=abs(gamma-16)<=24
     best=np.unravel_index(a.argmax(),a.shape)
     b=np.where(drange[None,:],a,-np.inf)
     c=np.unravel_index(b.argmax(),b.shape)
     rows.append([k,j,width,mask,gamma[best[1]],amp[best[0]],a.max(),gamma[c[1]],amp[c[0]],a[c],a[amp==0].max()])
     if mask=='all' and j==0:np.savez(f'rv/cc{k}_{width}.npz',gamma=gamma,amp=amp,score=a)
 v=pd.DataFrame(rows,columns='k template width subset gamma amplitude peak restricted_gamma restricted_k restricted_peak stationary'.split())
 v.to_csv('rv/empirical.csv',index=False)
 print(v.round(2).to_string(index=False))
if __name__=='__main__':run()
