import csv,numpy as np,glob
from scipy.optimize import least_squares,brentq
D=[]
for r in csv.DictReader(open('gaia_dr4_epoch_positions.csv')):
 def arr(k):return np.fromstring(r[k][1:-1],sep=',')
 m=np.array([i.strip()=='true' for i in r['used_by_agis_al'][1:-1].split(',')])
 if not m.any():continue
 w=arr('centroid_pos_error_al')[m]**-2
 def mean(k):return np.average(arr(k)[m],weights=w)
 D.append([2010+mean('obs_time_tcb')/86400e9/365.25,np.deg2rad(mean('scan_pos_angle')),float(r['parallax_factor_al']),mean('centroid_pos_al'),w.sum()**-.5])
t,h,p,y,s=np.array(D).T
print(len(t),min(t),max(t),np.median(s))
a,b=np.sin(h),np.cos(h)
L=np.array([a,b,p,a*(t-2017.5),b*(t-2017.5)]).T
def solve(A):
 z=np.linalg.lstsq(A/sig[:,None],y/sig,rcond=None)[0]
 return (A@z-y)/sig,z
def orbit(q):
 P,e,T=q
 M=(t-T)*2*np.pi/P
 E=M+0.85*e*np.sign(np.sin(M))
 for _ in range(12):E-=(E-e*np.sin(E)-M)/(1-e*np.cos(E))
 X=np.cos(E)-e;Y=np.sqrt(1-e**2)*np.sin(E)
 return solve(np.c_[L,a*X,b*X,a*Y,b*Y])
ng=len(t)
def read(f):return np.genfromtxt(f+'.csv',names=True,delimiter=',')
ps=read('panstarrs_positions')
zt=read('ztf_r_positions')
ra,dec=106.18098928,54.71340189
la=np.deg2rad(33.3563);dd=np.deg2rad(dec)
H=np.deg2rad((280.46061837+360.98564736629*(zt['mjd']-51544.5)-116.865-ra)%360)
cz=np.sin(la)*np.sin(dd)+np.cos(la)*np.cos(dd)*np.cos(H)
zt['E']+=15.7*np.cos(la)*np.sin(H)/cz
zt['N']+=14*(np.sin(la)*np.cos(dd)-np.cos(la)*np.sin(dd)*np.cos(H))/cz
rows=[]
for data,ps1 in [(ps,True),(zt,False)]:
 season=np.floor(data['yr']+(.3 if ps1 else -.55))
 for ss in np.unique(season):
  q=data[season==ss]
  if not ps1 and len(q)<15:continue
  yr=q['yr'].mean()
  for j,k in enumerate('EN'):
   v=q[k];offset=np.zeros(6)
   if ps1:
    w=1/(q['e'+k]**2+.49*q['s'+k]**2)
    val=np.average(v,weights=w);err=max(w.sum()**-.5,4);offset[j]=12
   else:
    val=np.median(v);err=max(7,1.85*np.median(abs(v-val))/len(v)**.5);offset[2+j]=12;offset[4+j]=1.2*(yr-2019)
   rows.append([yr,1-j,j,val,err,*offset])
for j,v in enumerate([220,-205]):rows.append([1999.01,1-j,j,v,80,*np.zeros(6)])
te,ae,be,ye,se,*off=np.array(rows).T
t,a,b,y,p=[np.r_[g,u,np.zeros(6)] for g,u in zip([t,a,b,y,p],[te,ae,be,ye,te*0])]
L=np.c_[a,b,p,a*(t-2017.5),b*(t-2017.5),np.vstack([np.zeros((ng,6)),np.array(off).T,np.eye(6)])]
sg=np.r_[np.hypot(s,.15),se,np.ones(6)]
idx=np.arange(len(t));ga=idx<ng; ground=~ga
def linear(H,obs=y):
 z=np.linalg.lstsq(H[mask]/err[:,None],obs[mask]/err,rcond=None)[0]
 return (H@z-obs)[mask]/err,z
def orbitcols(q):
 P,e,T=q; M=(t-T)*2*np.pi/P
 E=M+.85*e*np.sign(np.sin(M))
 for _ in range(13):E-=(E-e*np.sin(E)-M)/(1-e*np.cos(E))
 X=np.cos(E)-e;Y=np.sqrt(1-e*e)*np.sin(E)
 return np.column_stack((a*X,b*X,a*Y,b*Y))
def free(q):return linear(np.column_stack((L,orbitcols(q))))
def m2(f,m=.17907):return brentq(lambda x:x**3/(x+m)**2-f,0,100)
def rot(x):return np.array([[np.cos(x),-np.sin(x)],[np.sin(x),np.cos(x)]])
def fixed(w,f):
 P,e,T,u,c,v=w
 D=rot(u)@np.diag([1,c])@rot(v)
 o=orbitcols(w[:3])@D.ravel()*(P*P*f)**(1/3)
 H=L.copy();H[:,2]+=o
 return linear(H,y-.057*o)[0]
def chis(r):return r@r
def choose(which,inflate=1):
 global mask,err
 mask=which;err=(sg*np.where(ga,inflate,1))[mask]
def best():
 q=least_squares(lambda x:free(x)[0],[20,.9,2015.94],bounds=([5,.001,2014],[150,.997,2018]),x_scale='jac').x
 r,z=free(q)
 U,d,V=np.linalg.svd(z[-4:].reshape(2,2))
 f=(d[0]/(z[2]+.057))**3/q[0]**2
 w=np.r_[q,np.arctan2(U[1,0],U[0,0]),np.linalg.det(U@V)*d[1]/d[0],np.arctan2(-V[0,1],V[0,0])]
 assert abs(chis(fixed(w,f))-chis(r))<.001
 return q,f,chis(r),w,z
allrows=idx>=0
def multi(which):
 choose(which)
 fits=[]
 for x in [[20,.9,2015.94],[22,.98,2016],[22,.99,2015.92],[20,.98,2015.87],[20,.98,2016.11],[20,.97,2015.82],[35,.93,2015.96]]:
  q=least_squares(lambda x:free(x)[0],x,bounds=([5,.001,2014],[150,.9999,2018]),x_scale='jac').x
  r,z=free(q)
  d=np.linalg.svd(z[-4:].reshape(2,2),compute_uv=False)
  f=(d[0]/(z[2]+.057))**3/q[0]**2
  fits.append([chis(r),*q,f,m2(f),z[2],d[0]])
 return np.unique(np.round(fits,4),axis=0)
rows=[r for r in csv.DictReader(open('gaia_dr4_epoch_positions.csv')) if 'true' in r['used_by_agis_al']]
r=rows[52]
for k in ['transit_id','multipeak','blended','used_by_agis_al','centroid_pos_al','centroid_pos_error_al']:print(k,r[k])
select=np.array([i.strip()=='true' for i in r['used_by_agis_al'][1:-1].split(',')])
v=arr('centroid_pos_al')[select];u=arr('centroid_pos_error_al')[select]
print('within scan chi2',sum(((v-y[52])/u)**2),'dof',len(v)-1)
print('split sample, P e M2(.17907) M2(.25) chi2')
for half in (0,1):
 for k,r in enumerate(rows):
  m=np.array([i.strip()=='true' for i in r['used_by_agis_al'][1:-1].split(',')])
  subset=np.flatnonzero(m)[half::2]
  w=arr('centroid_pos_error_al')[subset]**-2
  y[k]=np.average(arr('centroid_pos_al')[subset],weights=w)
  sg[k]=np.hypot(w.sum()**-.5,.15)
 choose(allrows);q,f,ch,w,z=best()
 print(half,q[0],q[1],m2(f),m2(f,.25),ch)
