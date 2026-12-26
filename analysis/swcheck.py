from waspanalyze import *
from etv import delay
from scipy.optimize import minimize_scalar

def prepare(i,raw=False):
 d=load(i,raw)
 d=d[d.s.between(.0001,2 if i==86 else .3)&d.f.between(20 if i==86 else .1,95 if i==86 else 4)].copy()
 d=d[d.cam.map(d.cam.value_counts())>=100]
 d['a']=10**(-.4*pred(model(i,1),d.t))-1
 d['b']=10**(-.4*pred(model(i,2),d.t))-1
 d['nightCam']=d.cam+'_'+d.night.astype(str)
 d['norm']=d.f/d.groupby('cam').f.transform('median')
 return d.reset_index(drop=True)
def decor(g,X,n):
 # Remove one free offset for each night and camera. Ignore absolute offsets.
 tab=np.bincount(g,minlength=n)
 return X-(np.bincount(g,weights=X,minlength=n)/np.maximum(tab,1))[g]
def analysis(i,d,raw=False):
 rows=[]
 for sel,data in [('all',d)]+list(d.groupby('cam')):
  if len(data)<200:continue
  t=data.t.to_numpy()
  night,v=pd.factorize(data.night);L=len(v)
  cam,cc=pd.factorize(data.nightCam)
  def center(x):return decor(cam,x,len(cc))
  y=data.norm.to_numpy()
  # Winsorize large excursions relative to the camera median without peeking at phase.
  y=center(np.clip(y,.73,1.27))
  a=center(data.a.to_numpy());b=center(data.b.to_numpy())
  if not min(np.std(a),np.std(b))>1.e-6:continue
  def proj(v,z):return v-z*(z@v)/(z@z)
  for k,target,other in [(1,a,b),(2,b,a)]:
   x=proj(target,other);r=proj(y,other);beta=(x@r)/(x@x)
   # Sum the score within observing night, retaining contemporaneous cameras together.
   z=np.bincount(night,weights=x*r)
   rng=np.random.default_rng(4332+i+k)
   f=rng.choice([-1,1],(10000,L))@z
   count=(abs(f)>=abs(z.sum())-1.e-10).sum()
   v0=[];v1=[]
   for n in range(L):
    keep=n!=night;X=np.c_[target,other]
    bfit=np.linalg.lstsq(X[keep],y[keep],rcond=None)[0]
    v1.extend((X[~keep]@bfit-y[~keep])**2)
    v0.extend((other[~keep]*((other[keep]@y[keep])/(other[keep]@other[keep]))-y[~keep])**2)
   rows.append([i,raw,sel,k,len(t),L,beta,np.corrcoef(x,r)[0,1],count,np.mean(v0)**.5,np.mean(v1)**.5])
 return rows
def phaseoffset(d,kind):
 t=d.t.to_numpy()
 a,b=[model(86,k) for k in (1,2)]
 ecl=b.derived_primary_ecl_phase if kind=='p' else b.derived_secondary_ecl_phase
 pos=frac(phase(b,t)-ecl)/b.frequency
 # exclude the opposite eclipse
 keep=abs(pos)<2.57
 y=np.clip(d.norm.to_numpy(),.75,1.25)
 g,_=pd.factorize(d.nightCam)
 def center(v):return decor(g,v,g.max()+1)[keep]
 # Empirical shape for A. Use 6 harmonics with no prior on phase.
 phi=2*np.pi*phase(a,t)[:,None]*np.arange(1,7)
 X=np.column_stack([center(l) for l in np.c_[np.sin(phi),np.cos(phi)].T])
 q=np.linalg.qr(X)[0]
 def resid(v):
  z=center(v)
  return z-q@(q.T@z)
 r=resid(y)
 def obj(shift):
  x=resid(10**(-.4*pred(b,t-shift/86400))-1)
  return -(x@r)/np.linalg.norm(x)
 z=minimize_scalar(obj,bounds=[-3600,3600],method='bounded')
 return z.x,-z.fun,-obj(0)
if __name__=='__main__':
 rows=[]
 for i in [86,105]:
  for raw in [False,True]:
   d=prepare(i,raw)
   rows+=analysis(i,d,raw)
   if i==86:
    for s,k in [('2007',d[d.cam.isin(['1432007','1452007'])]),('143',d[d.cam=='1432007']),('145',d[d.cam=='1452007'])]:
     print(s,raw,len(k),[np.round(phaseoffset(k,m),3) for m in 'ps'],round(np.median(delay(86,k.t.to_numpy()))),flush=True)
 a=pd.DataFrame(rows,columns='i raw cam k n nights beta partial_r flips_10000 rms_other rms_both'.split())
 a.to_csv('wasp-test.csv',index=False)
 print(a.round(5).to_string(index=False))
