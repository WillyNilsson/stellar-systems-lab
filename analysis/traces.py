"""Experimental extraction of the four original GIRAFFE visits, keeping wavelength calibration separate."""
from astropy.io import fits
from scipy.ndimage import gaussian_filter1d,median_filter
from scipy.signal import correlate
import numpy as np
from pathlib import Path
C=299792.458
def detect(f,nominal=703,debug=False):
 with np.load(f'eso/frames/{f}.npz') as frame:
  assert int(frame['button'])==76 and int(frame['fiber'])==44
  img=frame['detector'].astype(float);left=int(frame['left'])
  mid=float(frame['start']+frame['duration']/172800)
 n=len(img)
 cut=img[:,nominal-12-left:nominal+13-left].reshape(64,-1,25)
 profile=np.median(cut,axis=1)
 ix=profile.argmax(axis=1)
 peak=profile.max(axis=1)-np.median(profile,axis=1)
 x=np.arange(25)
 weights=np.clip((profile-np.median(profile,axis=1)[:,None])*(abs(x-ix[:,None])<=3),0,None)
 c0=np.sum(weights*x,axis=1)/np.maximum(weights.sum(axis=1),1)
 y=np.arange(len(c0))*(n/len(c0))+(n/len(c0)-1)/2.
 g=(peak>5)&(ix>=3)&(ix<=21)
 for _ in range(3):
  poly=np.polyfit(y[g]/n,c0[g],3)
  g&=abs(np.polyval(poly,y/n)-c0)<.5
 xp=np.polyval(poly,np.arange(n)/n)+nominal-12
 if debug:print(f,mid,peak[::10].astype(int),ix[::10],c0[::10].round(1),sum(g),xp[::1024].round(1))
 off=np.arange(-9,10)[None,:]
 xi=xp[:,None]+off
 # Direct integration over a seven-pixel aperture with two background strips.
 pix=np.arange(n)[:,None]
 a=xi.astype(int);b=xi-a
 Z=img[pix,a-left]*(1-b)+img[pix,a+1-left]*b
 bg=np.median(Z[:,abs(off[0])>=6],axis=1)
 flux=(Z[:,abs(off[0])<=3]-bg[:,None]).sum(axis=1)
 return flux,xp,mid
def archive(order):
 with fits.open('eso/archive'+str(order)+'.fits') as h:
  d=h[1].data[0]
  return [np.array(d[k],float) for k in ['WAVE','FLUX_REDUCED','ERR_REDUCED','QUAL_REDUCED','CONTRIB_REDUCED']]
def high(x,s=20):
 x=np.nan_to_num(x)
 y0=median_filter(x,size=81,mode='nearest')
 y=x-y0
 scale=max(np.median(abs(y)),1.e-6)
 y=np.clip(y,-6*scale,6*scale)
 return (y-gaussian_filter1d(y,s))/scale
def findlaw(order):
 data=[]
 for prefix in ['a','b']:
  y,x,t=detect(prefix+order,debug=True);data.append(y)
 z=(data[0]/np.median(data[0])+data[1]/np.median(data[1]))/2
 w,a,e,q,n=archive(order)
 print(w[[0,-1]],np.nanpercentile(a,[.5,50,99.5]),np.unique(n,return_counts=True))
 v=np.interp(np.linspace(w.min(),w.max(),len(z)),w,a)
 for s in [1,-1]:
  y1=high(z);y2=high(v[::s])
  c=correlate(y1,y2,mode='full')/(np.linalg.norm(y1)*np.linalg.norm(y2))
  l=np.arange(1-len(z),len(z))
  print(s,'whole',l[c.argmax()],round(c.max(),2))
  for j in range(0,len(z),512):
   f=y1[j:j+512]
   u=correlate(y2,f,mode='valid')
   den=np.sqrt(correlate(y2**2,np.ones(512),mode='valid'))*np.linalg.norm(f)
   c=u/den;l=np.arange(len(c))-j
   c[abs(l)>250]=-1
   print((l[c.argmax()],round(c.max(),2)),end=' ')
  print()
if __name__=='__main__':
 for o in ['10','21']:findlaw(o)
