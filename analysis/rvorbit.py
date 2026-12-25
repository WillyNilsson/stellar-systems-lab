from etv import *
def velocity(i,t):
 return (delay(i,t+.01)-delay(i,t-.01))*(299792.458/86400/.02)
def eccfunc(phase,h,l):
 e=np.sqrt(h*h+l*l);om=np.arctan2(l,h);f0=np.pi/2-om
 E0=2*np.arctan2(np.sqrt(1-e)*np.sin(f0/2),np.sqrt(1+e)*np.cos(f0/2))
 M=E0-e*np.sin(E0)+phase*2*np.pi;E=M.copy()
 for _ in range(10):E-=(E-e*np.sin(E)-M)/(1-e*np.cos(E))
 return (np.cos(om)*(np.cos(E)-e)-np.sin(om)*np.sqrt(1-e*e)*np.sin(E))/(1-e*np.cos(E))+h
def sb2():
 d=pd.read_csv('rv/db_86.csv');m=model(86,2)
 t=d.obs_time_rv.to_numpy()
 ph=(phase(m,t)-m.derived_primary_ecl_phase)%1
 v=np.array([d.radial_velocity_primary,d.radial_velocity_secondary])
 vel=velocity(86,t)
 delta=np.ptp(v,axis=0);avg=v.mean(axis=0)
 def fit(k):
  def loss(z):
   h,l,phase0,K=z
   return K*abs(eccfunc(ph[k]-phase0,h,l))-delta[k]
  return least_squares(loss,[-.072,0.,0.,145],bounds=([-.3,-.4,-.05,80],[.3,.4,.05,250]),loss='soft_l1',f_scale=3.)
 use=np.ones(len(t),bool);full=fit(use)
 h,l,p0,K=full.x
 from scipy.optimize import brentq
 phase2=brentq(lambda p:eccfunc(np.array([p]),h,l)[0]-h,.24,.70)+p0
 print('86 B [h,l,phase zero,Ksum],phi2; predicted Mtot sini^3',full.x,phase2,1.036149e-7*(1-h*h-l*l)**1.5*K**3/m.frequency)
 f=eccfunc(ph-p0,h,l)
 other=np.where(f>0,np.min(v,axis=0),np.max(v,axis=0))
 first=2*avg-other
 print('sep fit, errors',np.round(np.c_[ph,first,other,delta,full.fun,avg,vel],2))
 L=[]
 for jj in range(len(t)):
  k=np.arange(len(t))!=jj
  h1,l1,p1,K1=fit(k).x;L.append([K1*abs(eccfunc(ph[jj:jj+1]-p1,h1,l1))[0],np.median(delta[k])])
 pred0=np.array(L)
 print('sep loo RMS predicted vs constant',np.mean((pred0-delta[:,None])**2,axis=0)**.5)
 # fit centre velocity, use pair difference sign inferred from eclipses, no reliance on Gaia ordering
 delta_signed=first-other
 D=pd.DataFrame(dict(day=t,phase=ph,first=first,second=other,mean=avg,delta=delta_signed,outer=vel,primary_rv_model=f*K/2,expected_sep=abs(f)*K,sep_loo=pred0[:,0]))
 for tag,s in [('linear',0),('positive',1),('negative',-1),('free',None)]:
  X=np.c_[np.ones(len(t)),delta_signed/2];y=avg.copy()
  if s is None:X=np.c_[X,vel]
  else:y-=s*vel
  co=np.linalg.lstsq(X,y,rcond=None)[0];res=y-X@co
  print(tag,co,'rms',np.mean(res**2)**.5)
  D[tag]=avg-res
 D.to_csv('rv/sb2_86.csv',index=False)
def sb1(i):
 df=pd.read_csv(f'rv/s{i}_1.csv');d=df[df.rv_validity_flag].dropna(subset=['radial_velocity'])
 m=model(i,1)
 t=d.obs_time_rv.to_numpy();rv=d.radial_velocity.to_numpy();err=d.radial_velocity_error.to_numpy()
 ph=(phase(m,t)-m.derived_primary_ecl_phase)%1
 vel=velocity(i,t) if i in (96,201) else t*0
 S=np.c_[np.ones(len(t)),np.sin(2*np.pi*ph),np.cos(2*np.pi*ph)]
 D=pd.DataFrame(dict(t=t,phase=ph,rv=rv,err=err,outer=vel))
 print(i,len(t))
 for tag,s in [('linear',0),('positive',1),('negative',-1),('free',None)]:
  X=S.copy();y=rv.copy()
  if s is None:X=np.c_[X,vel]
  else:y-=s*vel
  def fit(k):
   e=np.hypot(err[k],2)
   fit=least_squares(lambda p:(X[k]@p-y[k])/e,np.zeros(X.shape[1]),loss='soft_l1',f_scale=1.5)
   return fit.x
  co=fit(np.ones(len(t),bool));res=y-X@co
  cv=[y[j]-X[j]@fit(abs(t-t[j])>1) for j in range(len(t))]
  print(tag,co.round(2),'rms',round(np.mean(res**2)**.5,2),'loo',round(np.mean(np.array(cv)**2)**.5,2),'MAD',round(np.median(abs(res)),2))
  D[tag]=rv-res
 D.to_csv(f'rv/sb1_{i}.csv',index=False)
if __name__=='__main__':
 sb2()
 for i in [86,96,201]:sb1(i)
