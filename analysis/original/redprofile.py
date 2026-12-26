"""Sensitivity of the original red-star inference to scan terms, individual scans and noise floors."""
import numpy as np,pandas as pd
from scipy.optimize import least_squares
import validation as v
base=v.L.copy()
extra=np.zeros((len(v.y),4))
extra[:v.ng]=np.column_stack([f(k*v.h) for k in (3,5) for f in (np.sin,np.cos)])
idx=v.idx
critical=np.argmin(abs(v.t[:v.ng]-2015.8092))
assert abs(v.t[critical]-2015.8092)<.0001
print('critical',critical,v.t[critical])
rows=[]
m1,m2=.194,.092
fmax=max(m1,m2)**3/(m1+m2)**2
for name,which,harm,factor in [('default',v.allrows,False,1),('angle',v.allrows,True,1),('omit_scan',idx!=critical,True,1),
        ('inflate',v.allrows,True,2),('omit_2015',~(v.ga&(np.floor(v.t)==2015)),True,1),
        ('omit_2015_inflate',~(v.ga&(np.floor(v.t)==2015)),True,2)]:
 v.L=np.c_[base,extra] if harm else base
 v.choose(which,factor)
 q,f,ch,w,z=v.best()
 for tag,F in [('catalog_max',fmax),('dark06',.6**3/(.6+.17907)**2),('dark10',1/(1+.17907)**2),('dark14',1.4**3/(1.4+.17907)**2)]:
  options=[]
  for p,e,dt in [(q[0],q[1],q[2]),(8,.8,2015.82),(35,.95,2015.95),(98,.99,2015.97)]:
   r=least_squares(lambda x:v.fixed(x,F),np.r_[p,e,dt,w[3:]],bounds=([5,.001,2014,-10,-1,-10],[150,.997,2018,10,1,10]),x_scale='jac',max_nfev=2000,ftol=1.e-7)
   options.append([2*r.cost,*r.x[:3],r.success])
  chi,p1,e1,t1,ok=min(options)
  rows.append([name,tag,F,ch,f,*q,v.m2(f),chi-ch,p1,e1,t1,ok])
 print(name,q,v.m2(f),np.round([z[9] for z in rows[-4:]],3),flush=True)
df=pd.DataFrame(rows,columns='model trial f_trial best_chisq f period_yr ecc tp dark_m2 delta_chisq fixed_period fixed_e fixed_tp converged'.split())
df.to_csv('../challenges/red.csv',index=False)
