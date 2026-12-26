"""Test whether the 1121-day light-centre orbit predicts the velocity of both sets of lines."""
from rvorbit import *
from reorbit import visits
from scipy.optimize import brentq
def analysis(d,name,extras=()):
 y=d.velocity.to_numpy();t=d.t.to_numpy()
 g=np.cumsum(np.r_[False,np.diff(t)>2])
 x=np.c_[np.ones(len(t)),d.sep.to_numpy()/2]
 if extras:x=np.column_stack([x,*[d[k].to_numpy() for k in extras]])
 v=d.outer.to_numpy()
 def fit(w,Z=x,b=y):return np.linalg.lstsq(Z[w],b[w],rcond=None)[0]
 def rms(z):return np.sqrt(np.mean(z**2))
 all=np.arange(len(t));xfree=np.column_stack([x,v])
 beta=fit(all,xfree)
 groups=np.unique(g)
 pred=[]
 for k in groups:
  f=g!=k;h=~f
  pred.append(np.column_stack([y[h]-x[h]@fit(f),y[h]-v[h]-x[h]@fit(f,b=y-v),y[h]-xfree[h]@fit(f,xfree)]))
 cv=np.vstack(pred)
 # Group-wise sign flips on residuals under the null. The statistic is two-sided.
 P=np.eye(len(t))-x@np.linalg.pinv(x)
 y0=P@y
 def score(z):
  a=P@z
  return abs(a.T@y0)/(np.linalg.norm(a,axis=0)*np.linalg.norm(y0))
 val=score(v)
 rng=np.random.default_rng(2160)
 sign=rng.choice([-1.,1.],size=(len(groups),10000))[g]
 null=P@(sign*y0[:,None])
 num=int((np.abs((P@v)@null)/(np.linalg.norm(null,axis=0)*np.linalg.norm(P@v))>=val-1.e-10).sum())
 # Shift the independent astrometric phase by every 1/1000 of a turn and allow either sign.
 periods=orbit(86).period*np.arange(1000)/1000
 z=velocity(86,t[:,None]+periods[None,:])
 phi=int((score(z)>=val-1.e-9).sum())
 return [name,len(y),len(groups),x.shape[1],beta[0],beta[-1],val,num,phi,*np.sqrt(np.mean(cv**2,axis=0))]
def run():
 d=pd.read_csv('rv/centres86.csv').sort_values('t')
 a=pd.read_csv('rv/sb1_86.csv')
 lookup=np.argmin(abs(d.t.to_numpy()[:,None]-a.t.to_numpy()[None,:]),axis=1)
 offset=a.t.to_numpy()[lookup]-d.t.to_numpy()
 d['Ares']=(a.rv-a.linear).to_numpy()[lookup];d['match']=abs(offset)<.01
 d['Acurve']=a.linear.to_numpy()[lookup]
 sky=visits('q/86_2.csv')
 lookup=np.argmin(abs(d.t.to_numpy()[:,None]-sky[0][None,:]-2739.375),axis=1)
 d['sangle']=np.sin(2*sky[1,lookup]);d['cangle']=np.cos(2*sky[1,lookup])
 d['sann']=np.sin(2*np.pi*d.t/365.25);d['cann']=np.cos(2*np.pi*d.t/365.25)
 d['scan']=abs(d.t-2739.375-sky[0,lookup])<.01
 d['drift']=(d.t-d.t.mean())/365.25
 train=d.train
 near=(abs(d.t.to_numpy()[:,None]-d[train].t.to_numpy()[None,:])<=2).any(axis=1)
 rows=[]
 for sel,name,extra in [(d,'all',()),(d[~train],'test',()),(d[~near],'new_groups',()),(d[d.pure],'unblended',()),(d[~train&d.pure],'unblended_test',()),(d,'annual',('sann','cann')),(d,'drift',('drift',)),(d[d.match],'A',('Ares','Acurve')),(d[d.scan],'scan_angle',('sangle','cangle')),(d[d.scan&~train],'test_scan_angle',('sangle','cangle'))]:
  if len(sel)>5:rows.append(analysis(sel,name,extra))
 T=pd.DataFrame(rows,columns='sample n groups nbase gamma scale absolute_partial_r sign_flips_10000 phase_matches_1000 cv_null cv_photocentre cv_free'.split())
 T.to_csv('rv/esstress.csv',index=False)
 print(T.round(3).to_string(index=False))
 r=orbit(86)
 P=1/model(86,2).frequency
 # Fixed inputs reproduced by doubletest.py.
 ecc=np.hypot(-.08359126,.06825393);K=162.733447
 m=1.036149e-7*P*K**3*(1-ecc**2)**1.5
 f=(r.semi_major_axis/r.parallax)**3/(r.period/365.25)**2
 print('P inner, minimum binary mass, outer photocentre mass function, dark tertiary mass at minimum binary mass',P,m,f,brentq(lambda z:z**3/(z+m)**2-f,0,10))
if __name__=='__main__':run()
