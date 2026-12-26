"""Use ZTF alone to compare periods near the old and new catalogue values."""
from epochs import *
from scipy.optimize import minimize_scalar
def design(f,t,h):
 ph=2*np.pi*f*t[:,None]*np.arange(1,h+1)
 return np.column_stack((np.ones(len(t)),np.cos(ph),np.sin(ph)))
def match_period(d,f,h=12):
 # One filter and one object record per fit. Profile the frequency using earlier visits only.
 tr=d.train.to_numpy()
 if tr.sum()<110 or (~tr).sum()<32:return
 t=d.t.to_numpy(); t=t-t[tr].mean();y=d.mag.to_numpy(); y=y-y[tr].mean()
 span=np.ptp(t[tr])
 def fit(x):
  A=design(x,t[tr],h)
  beta=np.linalg.solve(A.T@A+np.eye(A.shape[1])*.5,A.T@y[tr])
  return beta,np.mean((y[tr]-A@beta)**2)
 grid=f+np.linspace(-.45,.45,51)/span
 j=np.argmin([fit(x)[1] for x in grid])
 best=minimize_scalar(lambda x:fit(x)[1],bounds=(grid[max(j-1,0)],grid[min(j+1,len(grid)-1)]),method='bounded',options={'xatol':3e-10}).x
 beta,mse=fit(best)
 a=design(best,t[~tr],h)@beta
 e=y[~tr]-a
 return [f,best,1/best,np.sqrt(mse),np.mean(e**2)**.5,np.corrcoef(a,y[~tr])[0,1],int(tr.sum()),int((~tr).sum())]
def old(i,k):
 p=Path(f'cand/gaia3{i}')
 if not p.exists():return None
 lines=[s.split('\t') for s in p.read_text(errors='replace').splitlines() if not s.startswith('#') and s.strip()]
 if len(lines)<4:return None
 sky=pd.read_csv(f'cand/sky{i}',dtype={'source_id':str}).set_index('source_id')
 x=sky.loc[ta.at[i,'id'+str(k)]]
 for row in lines[3:]:
  if len(row)<43:continue
  dist=3600*np.hypot((float(row[-2])-x.ra)*np.cos(np.deg2rad(x.dec)),float(row[-1])-x.dec)
  if dist<.8:return float(row[6])
def run(seq):
 out=[]
 for i in seq:
  for k in (1,2):
   f=model(i,k).frequency
   v=old(i,k)
   d=zdata(i,k)
   if not len(d):continue
   for oid,w in d.groupby('oid'):
    for label,q in [('DR4',f),('half_period',2*f),('DR3',v)]:
     if q is None:continue
     try:
      y=match_period(w[abs(w.mag-w.mag.median())<2.8],q)
      if y:out.append([i,k,oid,w.b.iloc[0],label,*y])
     except ValueError:pass
 a=pd.DataFrame(out,columns='i k oid band seed frequency train_frequency period train_rms test_rms test_r n_train n_test'.split())
 a.to_csv('aliases.csv',index=False)
 print(a[a.i.isin([94,210,212])].sort_values(['i','k','n_test']).round(5).drop(columns=['frequency','train_frequency','train_rms','oid']).to_string(index=False))
if __name__=='__main__':run([94,105,200,203,210,212,216,217])
