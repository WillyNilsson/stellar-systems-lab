import numpy as np,csv,math
from scipy.optimize import least_squares,brentq
from pathlib import Path
import pandas as pd
def visits(f):
 d=[]
 for r in csv.DictReader(open(f)):
  def arr(k):return np.fromstring(r[k][1:-1],sep=',')
  m=np.array([i.strip()=='true' for i in r['used_by_agis_al'][1:-1].split(',')])
  if not m.any():continue
  w=arr('centroid_pos_error_al')[m]**-2
  def mean(k):return np.average(arr(k)[m],weights=w)
  d.append([mean('obs_time_tcb')/86400e9-7.5*365.25,np.deg2rad(mean('scan_pos_angle')),float(r['parallax_factor_al']),mean('centroid_pos_al'),w.sum()**-.5])
 return np.asarray(sorted(d)).T
class Fit:
 def __init__(self,data,floor=.14):
  t,h,p,y,s=data
  self.t=t;self.y=y;self.s=np.hypot(s,floor)
  self.a=a=np.sin(h);self.b=b=np.cos(h)
  self.L=np.column_stack([a,b,p,a*t/365.25,b*t/365.25])
 def design(self,q=None):
  if q is None:return self.L
  P,e,ph=q
  M=self.t*2*np.pi/P-ph
  E=M+0.85*e*np.sign(np.sin(M))
  for _ in range(10):E-=(E-e*np.sin(E)-M)/(1-e*np.cos(E))
  X=np.cos(E)-e;Y=np.sqrt(1-e**2)*np.sin(E)
  return np.c_[self.L,self.a*X,self.b*X,self.a*Y,self.b*Y]
 def solve(self,q=None):
  A=self.design(q)
  z=np.linalg.lstsq(A/self.s[:,None],self.y/self.s,rcond=None)[0]
  return (A@z-self.y)/self.s,z
 def residuals(self,q):return self.solve(q)[0]
 def opt(self,seed):
  return least_squares(self.residuals,seed,bounds=([20,0,-12],[5000,.95,12]),x_scale=[490,.12,1.],max_nfev=120)
 def coarse(self):
  pp=1/np.linspace(1/3200,1/60,440)
  yy=[np.linalg.norm(self.residuals([p,0,0]))**2 for p in pp]
  seeds=sorted([(yy[i],pp[i]) for i in range(1,len(pp)-1) if yy[i]<min(yy[i-1],yy[i+1])])
  return pp,np.array(yy),seeds
def params(a,q):
 r,z=a.solve(q);alpha=np.linalg.norm(z[5:].reshape(2,2),2)
 f=(alpha/z[2])**3/(q[0]/365.25)**2
 return np.array([q[0],q[1],z[2],*z[3:5],alpha,f,r@r])
def analysis():
 data=visits('tri/epoch');c=visits('tri/epochC')
 a=Fit(data);b=Fit(c)
 print('visits and span',len(a.t),np.ptp(a.t),len(b.t),np.ptp(b.t))
 print('single',[(x.solve()[0]@x.solve()[0],x.solve()[1]) for x in [a,b]])
 pp,ch,seeds=a.coarse();print('circular peaks',seeds[:5])
 fits=[a.opt([p,.06,ph]) for _,p in seeds[:4] for ph in [0,-2.,2.]]
 best=min(fits,key=lambda o:o.cost)
 q=best.x
 print('fit P e phase, P e plx pmra pmdec alpha f chisq',q,params(a,q))
 r,z=a.solve(q)
 joint=np.c_[a.design(q)/a.s[:,None],best.jac]
 # covariance of linear coefficients alone is conditional
 print('conditional parallax uncertainty',np.sqrt(np.diag(np.linalg.inv(joint[:,:9].T@joint[:,:9])))[2])
 for floor in [0,.08,.2,.4]:
  aa=Fit(data,floor);print('floor',floor,params(aa,aa.opt(q).x))
 loo=[]
 days=np.floor((data[0]-data[0][0])/2)
 for g in np.unique(days):
  aa=Fit(data[:,days!=g]);loo.append(params(aa,aa.opt(q).x))
 print('omit 2day blocks',len(loo),'min,max',np.min(loo,axis=0),np.max(loo,axis=0))
 cut=int(.75*data.shape[1]);train=Fit(data[:,:cut]);test=Fit(data[:,cut:])
 pv=train.coarse()[2][0][1]
 tq=min([train.opt([pv,.08,ph]) for ph in [0,-2.,2.]],key=lambda o:o.cost).x
 print('training fit',cut,params(train,tq))
 for par in [None,tq]:
  coef=train.solve(par)[1];testres=test.design(par)@coef-test.y
  print('test N rms_mas mad_mas weightedchi2',len(testres),np.mean(testres**2)**.5,np.median(abs(testres)),np.sum((testres/test.s)**2))
 f=params(a,q)[6]
 for m in [.35,.45,.547,.65,.75]:
  print('dark',m,brentq(lambda z:z**3/(m+z)**2-f,0,6))
 print('other fit residual chi2 orbit at same period',b.residuals(q)@b.residuals(q))
 np.savetxt('tri/revisit.csv',np.c_[a.t,a.y,a.s,a.design()@a.solve()[1],a.design(q)@z],header='day_from_J2017_5,alongscan_mas,error_mas,single_model_mas,orbit_mas',delimiter=',',comments='')
 np.savetxt('tri/scan.csv',np.c_[pp,ch],header='period_day,circular_chi2',delimiter=',',comments='')
if __name__=='__main__':analysis()
