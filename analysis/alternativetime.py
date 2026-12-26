from etv import *
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize_scalar
def ap(i,n):
 v=np.load(f'tc/{i}_{n}.npz')
 j=1 if i==86 else 0
 if 'raw_ap' in v.files:
  f=v['raw_ap'];t=timeconvert(v['btjd'])
 else:
  t,d,pos,coords=raw(i,n)
  j=1 if i==86 else 0
  y,x=np.indices(d.shape[1:]);r=np.hypot(x-pos[j,0],y-pos[j,1])
  bg=np.nanmedian(d[:,r>4.0],axis=1)
  f=(d[:,r<1.38]-bg[:,None]).sum(axis=1)
  t=timeconvert(corr(i,n,t))
 m=model(i,1+j);o=model(i,2-j)
 per=1/m.frequency
 mask=(abs(frac(phase(m,t)-m.derived_primary_ecl_phase))>.062)&(abs(frac(phase(m,t)-m.derived_secondary_ecl_phase))>.062)
 # Estimate contribution from the other photometric binary on out-of-eclipse points only.
 ph=2*np.pi*phase(o,t)[:,None]*np.arange(1,9)
 # suppress slow drifts using a piecewise cubic spline
 tk=np.linspace(t.min(),t.max(),int(np.ptp(t)/1.4)+2)
 mat=CubicSpline(tk,np.identity(len(tk)))(t)
 H=np.c_[np.sin(ph),np.cos(ph),mat]
 for _ in range(4):
  b=np.linalg.lstsq(H[mask],f[mask],rcond=None)[0]
  r=f-H@b
  mask&=abs(r)<4*max(np.median(abs(r[mask]))*1.48,1e-6)
 return t,r,m,per
def symmetry(i,n):
 t,r,m,P=ap(i,n);dt=np.median(np.diff(t));rows=[]
 for typ in ['primary','secondary']:
  ep=m['derived_'+typ+'_ecl_phase']
  ref=m.reference_time+ep*P
  sig=P*(m.geom_model_gaussian1_sigma if abs(frac(ep-m.geom_model_gaussian1_phase))<.05 else m.geom_model_gaussian2_sigma)
  for count in np.unique(np.rint((t-ref)/P).astype(int)):
   mid=ref+count*P;win=4.75*sig
   k=abs(t-mid)<win
   if k.sum()<max(10,1.63*win/dt):continue
   tx=t[k]-mid;yy=r[k]
   if np.max(np.diff(tx))>1.8*dt:continue
   mask=abs(tx)>2.75*sig
   if mask.sum()<5:continue
   y=yy-np.polyval(np.polyfit(tx[mask],yy[mask],1),tx)
   scale=np.std(y[mask]);depth=np.median(y[mask])-np.median(y[abs(tx)<.68*sig])
   if depth<8*scale:continue
   # Compare the two observed wings by reflection using cubic interpolation.
   curve=CubicSpline(tx,y);g=np.linspace(.08,2.38,70)*sig
   def loss(d):return np.mean((curve(d+g)-curve(d-g))**2)
   opt=minimize_scalar(loss,bounds=(-.65*sig,.65*sig),method='bounded',options={'xatol':1e-7})
   err=86400*scale/max(depth,1e-6)*np.sqrt(dt*sig)
   rows.append([i,n,typ,int(count),mid,opt.x*86400,err,depth/scale,1.,np.nan,k.sum(),'reflection'])
 return rows
if __name__=='__main__':
 all=[]
 for i,ns in [(96,[8,9,10,35,36,62,63,89,90]),(86,[18,58,85])]:
  rows=[r for n in ns for r in symmetry(i,n)]
  d=pd.DataFrame(rows,columns='i sector typ cycle day OC err snr width exponent N mode'.split())
  d['delay']=delay(i,d.day.to_numpy());all.append(d)
 pd.concat(all).to_csv('alternative.csv',index=False)
