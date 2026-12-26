from tessclock import *
from scipy.optimize import minimize_scalar
def orbit(i):
 df=pd.read_csv('q.csv',dtype={'source_id':str})
 return df[(df.source_id==ta.at[i,'id'+str(2 if i==86 else 1)])&(df.solution_type=='Orbital')].iloc[0]
def delay(i,t):
 r=orbit(i);e=r.eccentricity;M=2*np.pi*(t-2739.375-r.t_periastron)/r.period
 E=M.copy()
 for _ in range(20):E-=(E-e*np.sin(E)-M)/(1-e*np.cos(E))
 w=np.deg2rad(r.arg_periastron)
 return r.semi_major_axis/r.parallax*499.0048*np.sin(np.deg2rad(r.inclination))*(np.sin(w)*(np.cos(E)-e)+np.cos(w)*np.sqrt(1-e*e)*np.sin(E))
def getraw(i,n,mode='ap'):
 v=np.load(f'tc/{i}_{n}.npz');t=timeconvert(v['btjd']);pos=v['pos'];j,k=(1,0) if i==86 else (0,1)
 if mode=='ap':s=v['sub']
 elif mode in v.files:s=v[mode]
 else:
  y,x=np.indices(v['F'].shape[1:])
  d=np.hypot(x-pos[j,0],y-pos[j,1])
  w=np.exp(-.5*(d/.85)**2)
  if mode=='tight':w=np.exp(-.5*(d/.52)**2)
  s=v['F'].reshape(len(t),-1)@w.ravel()
 m=model(i,1+j);o=model(i,1+k)
 per=1/m.frequency
 ref=m.reference_time+m.derived_primary_ecl_phase*per
 mask=(abs(frac(phase(m,t)-m.derived_primary_ecl_phase))>.06)&(abs(frac(phase(m,t)-m.derived_secondary_ecl_phase))>.06)&v['keep']
 # empirical subtraction of the other star's fast modulation
 ph=phase(o,t)
 if np.min([o.geom_model_gaussian1_sigma,o.geom_model_gaussian2_sigma])<.025:
  H=filtered(t,10**(-.4*pred(o,t)))[:,None]
 else:
  x=2*np.pi*ph[:,None]*np.arange(1,11)
  H=filtered(t,np.c_[np.sin(x),np.cos(x)])
 for z in range(3):
  b=np.linalg.lstsq(H[mask],s[mask],rcond=None)[0]
  r=s-H@b
  mask&=abs(r-np.median(r[mask]))<5*np.median(abs(r[mask]-np.median(r[mask])))*1.48
 return t,r,m,per,ref,v['keep']
def measure(i,n,mode='ap',typ='primary'):
 t,y,m,P,ref,keep=getraw(i,n,mode)
 if typ=='secondary':ref=m.reference_time+m.derived_secondary_ecl_phase*P
 sig=P*(m.geom_model_gaussian1_sigma if abs(frac((ref-m.reference_time)/P-m.geom_model_gaussian1_phase))<.05 else m.geom_model_gaussian2_sigma)
 dt=np.median(np.diff(t));cycles=np.rint((t-ref)/P).astype(int);lines=[]
 for count in np.unique(cycles):
  mid=ref+count*P;win=min(3.2*sig,.195)
  k=(abs(t-mid)<win) # event points can be clipped by the unshifted template, so keep original times
  if k.sum()<max(8,1.32*win/dt) or sum((abs(t-mid)<sig)&k)<sig/dt:continue
  tx=t[k]-mid;yy=y[k]
  u=np.linspace(-.45,.45,10)*dt
  def profile(z):
   centre,width,b,z0,scale,slope=z
   return z0+slope*tx/sig-scale*np.mean(np.exp(-.5*abs((tx[:,None]+u-centre)/width)**b),axis=1)
  scale0=np.ptp(yy)
  if scale0<1e-5:continue
  e0=max(np.median(abs(np.diff(yy)))*1.1,scale0*.02)
  op=least_squares(lambda z:profile(z)-yy,[0,sig,2.,np.percentile(yy,85),scale0,0],bounds=([-sig*1.25,sig*.45,1.25,-np.inf,0,-np.inf],[sig*1.25,sig*1.7,6.,np.inf,np.inf,np.inf]),loss='soft_l1',f_scale=e0,max_nfev=100)
  z=op.x;rr=op.fun;scale=np.std(rr);s=1.48*np.median(abs(rr-np.median(rr)))
  error=(np.linalg.pinv(op.jac.T@op.jac)[0,0])**.5*max(s,scale*.6)
  lines.append([i,n,typ,int(count),mid,z[0]*86400,error*86400,z[4]/max(scale,1e-7),z[1]/sig,z[2],sum(k),mode])
 return lines
def series(i,mode='ap',typ='primary'):
 t=pd.read_csv('tresults.csv')
 j='A' if i!=86 else 'B'
 W=t[(t.i==i)&(t['r'+j]>.18)&(t['amp'+j]>5)]
 out=pd.DataFrame([r for n in W.sector for r in measure(i,n,mode,typ)],columns='i sector typ cycle day OC err snr width exponent N mode'.split())
 if i in (96,86,201):out['delay']=delay(i,out.day.to_numpy())
 return out
def compare(d):
 d=d[(d.snr>4)&(d.err<240)&(d.width>.46)&(d.width<1.68)]
 print('events',len(d))
 a=d.groupby('sector').agg({'day':'mean','OC':['median','std','count'],'err':'median','delay':'mean'});print(a.round(1).to_string())
 if len(a)<3:return
 y=a.OC['median'].values;t=a.day['mean'].values;T=(t-t.mean())/1000;S=a.delay['mean'].values
 X=np.c_[T,np.ones(len(t))]
 def residual(y):return y-X@np.linalg.lstsq(X,y,rcond=None)[0]
 r=residual(y);p=residual(S)
 print('linear residuals sec',np.round(r,1),'vs photocentre',np.round(p,1))
 print('ratio',r@p/(p@p),'corr',np.corrcoef(r,p)[0,1],'rms',np.round([np.std(r),np.std(p),np.std(r-p),np.std(r+p)],1))
if __name__=='__main__':
 all=[]
 for i in [96,86,201]:
  for typ in ['primary','secondary']:
   for mode in ['ap','psf','tight']:
    d=series(i,mode,typ);all.append(d)
    if mode=='ap':
     print(i,typ,flush=True)
     compare(d)
     print('',flush=True)
 pd.concat(all).to_csv('etv.csv',index=False)
