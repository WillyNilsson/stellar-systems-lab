from traces import *
from scipy.optimize import least_squares,minimize
from numpy.polynomial import polynomial as poly
def source(order):
 z=[]
 for side in ['a','b']:
  y,x,t=detect(side+order)
  z.append(y/np.median(y))
 f=np.mean(z,axis=0)
 w,a,e,q,n=archive(order)
 m=(np.isfinite(a))&(a>0)
 g=np.interp(np.linspace(w.min(),w.max(),len(f)),w[m],a[m])
 x=np.arange(len(f))
 # Robustly clip cosmic rays. The wavelength map uses both original frames equally.
 return x,high(f),high(g),np.linspace(w.min(),w.max(),len(f))
def coarse(order):
 x,a,b,w=source(order)
 for r in range(90,4060,135):
  n=76
  if r+n>len(x):continue
  t=a[r-n:r+n]
  d=correlate(b,t,mode='valid')/np.sqrt(correlate(b**2,np.ones(2*n),mode='valid')*(t@t))
  l=np.arange(len(d))-r+n
  d[abs(l)>180]=-2
  best=d.argmax()
  print('%4d %4d %.2f '%(r,l[best],d[best]),end='')
  if (r-90)//135%4==3:print()
 print()
if __name__=='__main__':
 for o in ['10','21']:print(o);coarse(o)
def solve(order,verbose=True):
 x,a,b,w=source(order)
 anchors={'10':[[225,8],[495,32],[900,61],[1035,70],[1305,92],[1440,98],[1845,107],[1980,109],[2115,110],[2250,109],[2385,107],[2655,102],[3060,78],[3465,50],[3735,21],[4005,-17]],
 '21':[[225,-53],[630,-16],[1035,21],[1305,39],[1440,43],[1575,50],[2115,69],[2250,70],[2385,70],[2520,70],[2655,69],[2790,67],[2925,63],[3060,60],[3195,53],[3330,46],[3465,38],[3870,6],[4005,-14]]}
 xp,yp=np.asarray(anchors[order]).T
 t=(x-2048)/2048
 co=poly.polyfit((xp-2048)/2048,yp,3)
 for width,degree in [(7,3),(4,3),(2,4),(1,5),(.55,5),(.1,5)]:
  l,r=gaussian_filter1d(a,width),gaussian_filter1d(b,width)
  co=np.pad(co,(0,degree+1-len(co)))
  def cost(p):
   q=x+poly.polyval(t,p)
   use=(q>0)&(q<len(x)-1)
   z=np.interp(q,x,r,left=0,right=0)
   return -(z@l)/np.sqrt((z@z)*(l@l))
  fit=minimize(cost,co,method='BFGS',options={'gtol':1.e-7})
  co=fit.x
  if verbose:print(order,width,round(-fit.fun,4),np.round(co,3))
 q=x+poly.polyval(t,co)
 assert min(np.diff(q))>0
 yr=np.interp(q,x,b)
 xx=w[0]+q*(w[-1]-w[0])/(len(w)-1)
 cc=[]
 for j in np.array_split(np.flatnonzero((q>0)&(q<len(x)-1)),16):
  lag=np.arange(-6,6.01,.1)
  sc=[np.corrcoef(a[j],np.interp(q[j]+k,x,b))[0,1] for k in lag]
  cc.append([lag[np.argmax(sc)],max(sc)])
 if verbose:print('chunks lag, r',np.round(np.array(cc).T,2))
 return xx,co,cc
if __name__=='__main__':
 for o in ['10','21']:solve(o)
