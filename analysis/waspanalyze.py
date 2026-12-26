"""Public SuperWASP DR1. Fit frozen Gaia templates on aperture photometry with camera terms."""
from epochs import *
from scipy.optimize import least_squares
def load(i,raw=False):
 f=f'ex/was{i}.tbl'
 cols=Path(f).read_text().splitlines()[18].strip('|').split('|')
 d=pd.read_csv(f,sep=r'\s+',skiprows=22,names=[x.strip() for x in cols],dtype={'IMAGEID':str})
 x=ta.loc[i]
 d['t']=timeconvert(d.HJD.to_numpy(),x.ra,x.dec)
 d['night']=np.floor(d.HJD).astype(int)
 d['cam']=d.IMAGEID.str.slice(0,7)
 d['f']=d.FLUX2 if raw else d.TAMFLUX2
 d['s']=d.FLUX2_ERR if raw else d.TAMFLUX2_ERR
 return d.sort_values('t')
def metrics(i):
 d=load(i);print(i,len(d))
 print(d.groupby('cam').agg({'f':['median','size','std'],'s':['median','max'],'night':'nunique','FLAG':'median','t':['min','max']}).round(2).to_string())
 for k in (1,2):
  m=model(i,k)
  print(k,m.frequency,m.frequency_error,m.derived_primary_ecl_phase,m.derived_secondary_ecl_phase,m.geom_model_gaussian1_depth,m.geom_model_gaussian2_depth)
  d['ph'+str(k)]=phase(m,d.t)
  d['q'+str(k)]=10**(-.4*pred(m,d.t))-1
 d=d[d.s.between(.0001,2 if i==86 else .3)&d.f.between(20 if i==86 else .1,95 if i==86 else 4)]
 for g,z in d.groupby('cam'):
  if len(z)<70:continue
  X=np.c_[z.q1,z.q2,np.ones(len(z))]
  y=z.f.to_numpy()
  beta=least_squares(lambda b:X@b-y,[y.mean()/2,y.mean()/2,y.mean()],loss='soft_l1',f_scale=1 if i==86 else .1).x
  print(g,len(z),'corr',np.corrcoef(X[:,:2].T,y)[-1,:2].round(2),'beta',beta.round(2),'median residual',np.median(abs(y-X@beta)).round(3))
if __name__=='__main__':metrics(86);metrics(105)
