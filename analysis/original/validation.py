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
if __name__=='__main__':
 print('sample P e f M2(.17907) M2(.25) chi2')
 for name,which in [('joint',allrows),('Gaia',ga),('no_PS1',~((idx>=ng)&(idx<ng+12))),('no_ZTF',~((idx>=ng+12)&(idx<ng+28))),('no_2MASS',~((idx>=ng+28)&(idx<ng+30)))]+[('omit_'+str(j),~(ga&(np.floor(t)==j))) for j in range(2014,2020)]:
  choose(which)
  q,f,ch,w,z=best()
  print(name,*np.round([*q[:2],f,m2(f),m2(f,.25),ch],4))
  if name=='Gaia':
   # predict ground positions with survey offset and drift priors only
   prediction=np.c_[L,orbitcols(q)]@z
   choose(ground)
   print('ground residual chi2 for Gaia-only orbit',chis(linear(L[:,5:],y-prediction)[0]),'vs ground-only straight',chis(linear(L)[0]))
   choose(ga)
   H=L
   for k in range(1,5):
    if k>1:H=np.c_[H,a*(t-2017.5)**k,b*(t-2017.5)**k]
    print('Gaia polynomial degree',k,chis(linear(H)[0]))
 groups=np.cumsum(np.r_[True,np.diff(np.sort(t[ga]))>2/365.25])[np.argsort(np.argsort(t[ga]))]
 for gr in [np.arange(ng),groups]:
  ms=[]
  for j in np.unique(gr):
   keep=allrows.copy();keep[:ng]=gr!=j;choose(keep)
   q,f,ch,w,z=best();ms.append(m2(f))
  print('deletions',len(ms),'range',min(ms),max(ms))
 for name,which,inflate in [('joint',allrows,1),('Gaia',ga,1),('double',allrows,2),('omit2015',~(ga&(np.floor(t)==2015)),1),('omit2014_15',~(ga&(t<2016)),1)]:
  choose(which,inflate);q,f,ch,w,z=best()
  print('profile',name,'best chi2',round(ch,3),'M1 M2 delta_chi2 period e')
  for m,M in [(.17907,.6),(.17907,1),(.17907,1.2),(.17907,1.3),(.17907,1.4),(.17907,1.5),(.25,1.2),(.25,1.4),(.25,1.5),(.11028,1)]:
   F=M**3/(M+m)**2
   R=[]
   for start in [w,np.r_[10,.82,2015.9,w[3:]],np.r_[45,.95,2015.96,w[3:]]]:
    fit=least_squares(lambda x:fixed(x,F),start,bounds=([5,.001,2014,-10,-1,-10],[150,.997,2018,10,1,10]),x_scale='jac',max_nfev=250)
    R.append((2*fit.cost,*fit.x[:2]))
   c,P,e=min(R)
   print(m,M,*np.round([c-ch,P,e],3))
