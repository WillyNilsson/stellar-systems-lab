"""Subtract the bright neighbour in matched Gaia scans and compare the short and long orbits."""
from reorbit import visits,Fit
from etv import orbit,model
from scipy.optimize import least_squares
import numpy as np,pandas as pd

def matched():
 a,b=(visits('q/86_'+str(i)+'.csv') for i in [1,2])
 j=np.argmin(abs(b[0,:,None]-a[0,None,:]),axis=1)
 d=b[0]-a[0,j]
 m=abs(d)<10/86400
 assert len(np.unique(j[m]))==m.sum()
 h=b[1,m]-a[1,j[m]]
 print('pairs, largest dt in s, largest angle difference in rad',m.sum(),abs(d[m]).max()*86400,abs(h).max())
 print('transits with multipeak or blended flags, B',pd.read_csv('q/86_2.csv')[['multipeak','blended']].any(axis=1).sum())
 ab=b[:,m].copy()
 ab[3]-=a[3,j[m]]
 ab[4]=np.hypot(ab[4],a[4,j[m]])
 return a[:,j[m]],b[:,m],ab
def test(d,name,long):
 t,h,p,y,err=d
 fit=Fit(d,.08);u=fit.s
 g=np.cumsum(np.r_[False,np.diff(t)>3])
 L=np.column_stack([fit.L,np.sin(3*h),np.cos(3*h),np.sin(5*h),np.cos(5*h)])
 B=fit.design(long)[:,5:]
 def circular(P):return fit.design([P,0,0])[:,5:]
 P=1/model(86,2).frequency
 S=np.column_stack([circular(P),circular(P/2)])
 W=lambda z:z/u[:,None]
 def solve(X,m):
  b=np.linalg.lstsq(W(X)[m],(y/u)[m],rcond=1e-10)[0]
  return X@b-y,b
 full=np.ones(len(y),bool)
 def rms(x):return np.sqrt(np.mean(x*x))
 def r(q):return solve(np.c_[L,fit.design(q)[:,5:]],full)[0]/u
 q=least_squares(r,long,bounds=([750,0,-12],[2000,.9,12])).x
 print(name,'local P, e and phase',q.round(4))
 rows=[]
 for kind,X in [('scan',L),('short',np.c_[L,S]),('long',np.c_[L,B]),('both',np.c_[L,S,B])]:
  err,b=solve(X,full)
  amp=np.linalg.norm(b[-4:].reshape(2,2),2) if kind in ['long','both'] else np.nan
  cv=np.hstack([solve(X,g!=k)[0][g==k] for k in np.unique(g)])
  rows.append([name,len(t),g.max()+1,kind,rms(err),rms(cv),amp,*q])
 return rows
def run():
 a,b,ab=matched()
 r=orbit(86)
 long=[r.period,r.eccentricity,(r.t_periastron*2*np.pi/r.period+np.pi)%(2*np.pi)-np.pi]
 out=[]
 for label,d in [('A',a),('B',b),('B-A',ab)]:out+=test(d,label,long)
 df=pd.DataFrame(out,columns='source n groups model rms_mas cv_rms_mas long_axis_mas local_period local_e local_phase'.split())
 df.to_csv('relative86.csv',index=False)
 print(df.iloc[:,:7].round(4).to_string(index=False))
 P=1/model(86,2).frequency
 print('Pinner [days], outer photocentre [AU]',P,r.semi_major_axis/r.parallax)
 for M in [2.91,4.,10.]:
  a=(M*(P/365.25)**2)**(1/3)
  print('Mtot [sun], relative inner a [AU], ratio outer / inner',M,a,(r.semi_major_axis/r.parallax)/a)
 print('Mass required if inner relative a equals long axis [sun]',(r.semi_major_axis/r.parallax)**3/(P/365.25)**2)
if __name__=='__main__':run()
