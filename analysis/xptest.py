from pathlib import Path
import numpy as np,pandas as pd,glob
from gaiaxpy import calibrate
from scipy.spatial.distance import cdist
from scipy.ndimage import gaussian_filter1d
T='5746989086150710656'
def prepare():
 files=['tri/target.csv']+sorted(glob.glob('xp/c*.csv'))
 rows=pd.concat([pd.read_csv(x,dtype=str) for x in files],ignore_index=True)
 rows=rows.drop_duplicates('source_id')
 rows.to_csv('xp/inputs.csv',index=False)
 x,w=calibrate('xp/inputs.csv',save_file=False,sampling=np.arange(400.,1000.,2))
 assert len(x)==len(rows)
 a=np.array(x.flux.to_list())
 ids=x.source_id.astype(str).values
 if Path('../dct2').exists():
  tab={r[:19].strip():r for r in open('../dct2') if r[:19].strip().isdigit()}
  lab=[]
  for s in ids:
   q=tab[s];b=float(q[61:66])-float(q[67:72])
   lab.append([s,int(q[202]),float(q[55:60]),b,float(q[73:78]),float(q[79:83])])
  pd.DataFrame(lab,columns='source_id VI G colour XG RF'.split()).to_csv('xp/labels.csv',index=False)
 np.savez('xp/flux.npz',f=a,w=w,source_id=np.array(ids,dtype='U25'),err=np.asarray(x.flux_error.to_list()))
def load():
 z=np.load('xp/flux.npz')
 d=pd.read_csv('xp/labels.csv',dtype={'source_id':str}).set_index('source_id').loc[z['source_id']].reset_index()
 f=z['f'];w=z['w'];err=z['err']
 assert d.source_id.values[0]==T and d.VI.iloc[0]==9 and d.VI.iloc[1:].between(1,5).all()
 return d,w,f/np.nanmedian(f[:,(w>700)&(w<890)],axis=1)[:,None],err/np.nanmedian(f[:,(w>700)&(w<890)],axis=1)[:,None]
def shape(f,w,bl=36,lo=456,hi=950):
 # smooth on 4 nm sigma, compare to smooth pseudocontinuum
 top=gaussian_filter1d(f,2,axis=1)
 wide=gaussian_filter1d(f,bl/2,axis=1)
 return np.arcsinh((top-wide)/np.maximum(.17,wide))[:,(w>=lo)&(w<=hi)]
def diagnostic():
 d,w,f,err=load()
 y=(d.VI.values==5).astype(int)
 def band(a,b):return np.mean(f[:,(w>=a)&(w<=b)],axis=1)
 def trough(u,v):
  return (band(u-22,u-4)+band(v+4,v+22))/2-band(u,v)
 lines=np.stack([trough(j-12,j) for j in (474,516,564,620,710,784,814,910)],axis=1)
 results=[];neighbors=[];preds=[]
 for key,X in [('shape',shape(f,w)),('blue',shape(f,w,34,452,648)),('red',shape(f,w,40,682,948)),('bands',lines),('colour',d.colour.to_numpy()[:,None])]:
  A=cdist(X,X);np.fill_diagonal(A,np.inf);A[:,0]=np.inf
  ix=np.argsort(A,axis=1,kind='stable')
  for k in (3,7,15):
   count=y[ix[:,:k]].sum(axis=1);p=count/k
   predict=p[1:]>.5;t=y[1:]==1
   TP=(predict&t).sum();TN=(~predict&~t).sum()
   results.append([key,k,count[0],TP,(~predict&t).sum(),TN,(predict&~t).sum(),np.mean(predict==t),TP/max(1,predict.sum())])
   preds.append(pd.DataFrame(dict(method=key,k=k,source_id=d.source_id,n_carbon=count,VI=d.VI)))
  u=d.iloc[ix[0,:20]].copy();u['method']=key;u['distance']=A[0,ix[0,:20]];neighbors.append(u)
 out=pd.DataFrame(results,columns='method k target_positive TP FN TN FP accuracy precision'.split())
 print(out.round(3).to_string(index=False))
 out.to_csv('xp/tests.csv',index=False);pd.concat(neighbors).to_csv('xp/neighbors.csv',index=False);pd.concat(preds).to_csv('xp/loo.csv',index=False)
if __name__=='__main__':
 import sys
 if '--recalibrate' in sys.argv:prepare()
 diagnostic()
