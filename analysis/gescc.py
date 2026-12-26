"""Empirical, same-instrument cross-correlation with five Gaia–ESO cool dwarfs."""
from astropy.io import fits
from scipy.ndimage import gaussian_filter1d
from scipy.signal import find_peaks
import numpy as np,pandas as pd
from pathlib import Path
C=299792.458
rv=np.array([12.38,20.91,39.35,1.66,-26.05])
def spectrum(f):
 with fits.open(f'eso/{f}.fits',checksum=True) as hd:
  return [x.astype(float) for x in hd[1].data[0]]
def normalized(f,width=190):
 w,y,s=spectrum(f)
 keep=np.isfinite(y)&np.isfinite(s)&(s>0)
 yy=np.interp(w,w[keep],y[keep])
 y0=gaussian_filter1d(yy,100)
 y1=yy/y0-1
 sn=np.median(s[keep]/y0[keep])
 y1=np.clip(y1,-.8,max(.1,6*sn))
 y1-=gaussian_filter1d(y1,width/C*np.median(w)/np.median(np.diff(w)))
 return w,y1,s/y0,keep
def curves(h,wid=25,high=200):
 w,y,e,ok=normalized(h,high)
 ok[:100]=ok[-100:]=False
 if h=='HR21':
  for c in [849.802,854.209,866.214]:ok[abs(w-c)<.68]=False
 ok&=np.abs(y)<max(.22,5*np.nanmedian(e[ok]))
 x=(y-y[ok].mean())
 vel=np.arange(-400.,401.,1)
 curves=[]
 for j in range(len(rv)):
  u,z,q,_=normalized(f'ref{j}_{h}',high)
  yy=gaussian_filter1d(z,wid/C*np.median(u)/np.median(np.diff(u)))
  cc=[]
  for dv in vel:
   v=np.interp(w*(1.-(dv-rv[j])/C),u,yy)
   v=v-v[ok].mean()
   cc.append(np.sum(x[ok]*v[ok])/np.sqrt(np.sum(x[ok]**2)*np.sum(v[ok]**2)))
  curves.append(cc)
 return vel,np.array(curves)
def run():
 for h in ['HR10','HR21']:
  for width in [13,34,60]:
   vel,cc=curves(h,width)
   np.savetxt(f'eso/cc_{h}_{width}.csv',np.c_[vel,cc.T],header='km_s,C0,C1,C2,C3,C4',delimiter=',',comments='')
   print(h,width)
   for i,z in enumerate([*cc,cc.mean(axis=0)]):
    peaks=find_peaks(z,distance=55)[0];ss=peaks[np.argsort(-z[peaks])[:3]]
    print(i,vel[ss].astype(int),z[ss].round(3))
if __name__=='__main__':run()
