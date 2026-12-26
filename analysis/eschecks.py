"""Conditional tests of long-period motion using group holdouts in velocity and eclipse time."""
from pathlib import Path
import numpy as np,pandas as pd
from reorbit import visits
from etv import delay
from swcheck import prepare,phaseoffset
out=Path('challenges')
def solve(x,y):return np.linalg.lstsq(x,y,rcond=None)[0]
def rms(y):return np.mean(y**2)**.5
def err(x,y,v,training,test):
 b=solve(x[training],(y-v)[training])
 return (y-x@b-v)[test]
def comparison(x,y,v,groups):
 levels=np.unique(groups)
 full=np.c_[x,v]
 cv=[];bs=[]
 for k in levels:
  f=groups!=k
  b=solve(full[f],y[f]);bs.append(b[-1])
  cv.append([err(x,y,s*v,f,~f) for s in [0.,1.,-1.]]+[err(full,y,0*v,f,~f)])
 z=[np.hstack(r) for r in zip(*cv)]
 wins=[sum(rms(u[j])<rms(u[0]) for u in cv) for j in [1,2,3]]
 # A 2-season training set supplies only four summaries for ES 1056.
 rank_ok=all((groups!=k).sum()>full.shape[1] and np.linalg.matrix_rank(full[groups!=k])==full.shape[1] for k in levels)
 if not rank_ok:bs=[np.nan];wins[-1]=np.nan;z[-1]=np.array([np.nan])
 return [len(y),len(levels),x.shape[1],solve(full,y)[-1],min(bs),max(bs),*[rms(l) for l in z],*wins]
cols='n groups base scale min_omit max_omit cv_zero cv_plus cv_minus cv_free wins_plus wins_minus wins_free'.split()
def radial():
 d=pd.read_csv('rv/centres86.csv').sort_values('t')
 a=visits('q/86_2.csv')
 lookup=np.argmin(abs(d.t.to_numpy()[:,None]-a[0][None,:]-2739.375),axis=1)
 mask=abs(d.t-2739.375-a[0,lookup])<.01
 d=d[mask].copy()
 ang=a[1,lookup[mask]]
 # A-B east and north offsets, arcsec. PA is from north through east.
 dx=(26.471436-26.472312)*3600*np.cos(np.deg2rad(51.176293))
 dy=(51.175086-51.176293)*3600
 d['ac']=dx*np.cos(ang)-dy*np.sin(ang)
 d['al']=dx*np.sin(ang)+dy*np.cos(ang)
 d['angle']=ang
 d.to_csv(out/'scanvisits.csv',index=False)
 rows=[]
 for sel,u in [('all',d),('test',d[~d.train]),('test_ac2',d[(~d.train)&(abs(d.ac)>2)])]:
  t=u.t.to_numpy();g=np.cumsum(np.r_[False,np.diff(t)>2])
  x=np.c_[np.ones(len(t)),u.sep/2]
  angle=np.c_[np.sin(2*u.angle),np.cos(2*u.angle)]
  blend=(~u.pure).astype(float).to_numpy()
  opts={'base':x,'angle':np.c_[x,angle],'angle_blend':np.c_[x,angle,blend]}
  for width in [.5,1.,2.]:
   y=np.exp(-.5*(u.ac.to_numpy()/width)**2)
   opts['ac_'+str(width)]=np.c_[x,blend,y,y*u.al]
  for mode,X in opts.items():
   if np.linalg.matrix_rank(X)!=X.shape[1] or any(np.linalg.matrix_rank(X[g!=k])!=X.shape[1] for k in np.unique(g)):continue
   v=u.outer.to_numpy()
   for line in ['velocity','line1','line2','line3']:
    z=u[line].to_numpy()
    if not np.isfinite(z).all():continue
    rows.append([sel,mode,line,*comparison(X,z,v,g)])
 df=pd.DataFrame(rows,columns=['selection','controls','line',*cols])
 df.to_csv(out/'scancontrol.csv',index=False)
 print(df[(df.line=='velocity')&df.controls.isin(['base','angle','angle_blend','ac_1.0'])].round(2).to_string(index=False))
def times():
 t=pd.concat([pd.read_csv(x) for x in ['etv.csv','alternative.csv']])
 t=t[t.i.isin([86,96])]
 # Each reduction of the same pixels is kept separate.
 b=t.groupby(['i','mode','typ','sector'],as_index=False).agg(day=('day','mean'),oc=('OC','median'),n=('OC','size'),light=('delay','mean'))
 b.to_csv(out/'medians.csv',index=False)
 # External historical phase offsets by camera and reduction, never pooled.
 historical=[]
 for raw in [False,True]:
  u=prepare(86,raw)
  for camera in ['1432007','1452007']:
   q=u[u.cam==camera]
   for typ in ['primary','secondary']:
    shift=phaseoffset(q,typ[0])[0]
    historical.append([camera,raw,typ,np.mean(q.t),np.mean(delay(86,q.t.to_numpy())),shift])
 h=pd.DataFrame(historical,columns=['camera','raw','typ','day','light','oc'])
 rows=[];hist=[]
 def make(d,split):
  a=(d.typ=='primary').astype(float).to_numpy();t=(d.day.to_numpy()-4200)/1000
  return np.c_[a,1-a,t,a*t] if split else np.c_[a,1-a,t]
 for (i,mode),d in b.groupby(['i','mode']):
  groups=d.sector.to_numpy() if i==86 else np.digitize(d.sector,[20,48,75])
  for split in [False,True]:
   X=make(d,split)
   if any(np.linalg.matrix_rank(X[groups!=k])!=X.shape[1] for k in np.unique(groups)):continue
   v=d.light.to_numpy();y=d.oc.to_numpy()
   rows.append([i,mode,split,*comparison(X,y,v,groups)])
   if i==86 and mode=='ap':
    for s in [0,1,-1]:
     pred=make(h,split)@solve(X,y-s*v)+s*h.light
     for r,p in zip(h.itertuples(),pred):hist.append([r.camera,r.raw,r.typ,r.day,r.oc,split,s,p,r.oc-p])
 df=pd.DataFrame(rows,columns=['i','mode','split_slopes',*cols])
 df.to_csv(out/'clockcheck.csv',index=False)
 print(df[df['mode']=='ap'].round(2).to_string(index=False))
 pd.DataFrame(hist,columns='camera raw typ day oc split_slopes sign predicted residual'.split()).to_csv(out/'historic.csv',index=False)
if __name__=='__main__':radial();times()
