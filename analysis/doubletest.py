"""Fit separation using Gaia double-lined solutions; test on the other epoch spectra."""
from tracks import *
from rvorbit import velocity,eccfunc
import scipy.optimize as so
def calines(d,t,f,N):
 out=[]
 for line in REST:
  vel=(WAVE/line-1)*C;idx=abs(vel)<450;v=vel[idx]
  depth=1-f[:,idx];M=np.isfinite(depth);bkg=[]
  for row,mask in zip(depth,M):
   sel=(abs(v)>245)&mask
   if sel.sum()<5:bkg.append(np.zeros(len(v)));continue
   bkg.append(np.polyval(np.polyfit(v[sel],row[sel],1),v))
  out.append([v,depth-np.array(bkg),M])
 return out
def basis(v,vr,sd):
 g=np.exp(-.5*((v[None,:]-vr[:,None])/sd)**2)
 wing=abs(v)>245
 A=np.c_[np.ones(len(v)),v]
 return g-(A@np.linalg.lstsq(A[wing],g[:,wing].T,rcond=None)[0]).T
def sb2fit():
 db=pd.read_csv('rv/db_86.csv');m=model(86,2)
 t=db.obs_time_rv.to_numpy()
 ph=(phase(m,t)-m.derived_primary_ecl_phase)%1
 v=np.array([db.radial_velocity_primary,db.radial_velocity_secondary])
 vel=velocity(86,t)
 delta=np.ptp(v,axis=0);avg=v.mean(axis=0)
 def model_sep(par,ph):
  h,l,p0,K=par
  return eccfunc(ph-p0,h,l)*K
 z=so.least_squares(lambda par:abs(model_sep(par,ph))-delta,[-.072,0.,0.,145],bounds=([-.3,-.4,-.05,80],[.3,.4,.05,250]),loss='soft_l1',f_scale=3.)
 delta_signed=delta*np.sign(model_sep(z.x,ph))
 X=np.c_[np.ones(len(t)),delta_signed/2]
 g,b=np.linalg.lstsq(X,avg-vel,rcond=None)[0]
 return db,z.x,g,b
def run():
 d,t,ph,f,u,N=readspec(86,2);profiles=calines(d,t,f,N)
 db,par,g,b=sb2fit();outer=velocity(86,t)
 train=d.transit_id.isin(db.transit_id).values
 pure=d.deblended_ccds.values==0
 test=~train
 h,l,p0,K=par
 sep=eccfunc(ph-p0,h,l)*K
 centre=g+outer+sep*b/2
 v1=centre+sep/2;v2=centre-sep/2
 print('train and test',train.sum(),test.sum(),'test free from deblending',sum(test&pure))
 print('prediction',par,g,b)
 score=np.zeros((len(t),len(t)));line_scores=[];static=np.zeros(len(t))
 for v,y,M in profiles:
  # Transfer a model trained on the 12 doubles. Width and strength of each line are fitted once.
  wt=M/N[:,None]**2;Y=np.nan_to_num(y)
  def design(v1,v2):return np.stack([basis(v,vv,w) for vv in [v1,v2] for w in [18,35,75,150]],axis=-1)
  A=design(v1,v2);s=np.sqrt(wt[train])
  co=so.nnls((A[train]*s[:,:,None]).reshape(-1,A.shape[2]),(Y[train]*s).ravel())[0]
  # likelihood in a grid of all epoch pairings. Correct outer motion for the actual observing date.
  def chi(vv1,vv2):
   model=design(vv1,vv2)@co
   return np.sum(wt*(Y-model)**2,axis=1)
  q=np.stack([chi(g+outer+sp*(1+b)/2,g+outer-sp*(1-b)/2) for sp in sep],axis=1)
  line_scores.append(q);score+=q
  static+=chi(g+outer,g+outer)
 ix=np.flatnonzero(test)
 rng=np.random.default_rng(986811)
 def scan(test,score):
  sub=score[np.ix_(test,test)]
  k=np.arange(len(sub))
  null=np.array([sub[k,rng.permutation(k)].sum() for _ in range(5000)])
  rank=np.diag(sub)-np.median(sub,axis=1)
  return [len(sub),np.trace(sub),np.median(null),np.mean(null<=np.trace(sub)),sum(rank<0),np.median(rank)]
 for keep in [test,test&pure]:
  print('N true shuffled pct better-count median',np.round(scan(keep,score),4))
 print('by line',np.round(np.array([scan(test,s) for s in line_scores]),4))
 # compare mean lines via LOO among test epochs as a strong phase-independent null
 avg=np.zeros(len(t))
 for v,y,M in profiles:
  w=M/N[:,None]**2;Y=np.nan_to_num(y)
  X=(Y*w)[test].sum(axis=0);T=w[test].sum(axis=0)
  mean=(X-(Y*w)*test[:,None])/np.maximum(T-w*test[:,None],1e-8)
  avg+=np.sum(w*(Y-mean)**2,axis=1)
 A=pd.DataFrame(dict(transit_id=d.transit_id,t=t,phase=ph,training=train,pure=pure,v1=v1,v2=v2,expected_sep=abs(sep),outer=outer,chi=np.diag(score),permuted_median=np.median(score[:,test],axis=1),static=static,empirical_loo=avg))
 print('test sums observed, static, empirical',A.loc[test,['chi','static','empirical_loo']].sum().round(1).to_list())
 A.to_csv('rv/linecheck86.csv',index=False)
if __name__=='__main__':run()
