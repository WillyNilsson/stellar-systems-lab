"""Whole-night phase shifts in the SuperWASP data. The Gaia period and epoch are fixed on the actual trial."""
from swcheck import *
def score(i,k,data,seed,n=1999):
 m=model(i,k);t=data.t.to_numpy()
 night,v=pd.factorize(data.night);L=len(v)
 cam,cc=pd.factorize(data.nightCam)
 def center(x):return decor(cam,x,len(cc))
 y=center(np.clip(data.norm.to_numpy(),.73,1.27))
 o=center((data.a if k==2 else data.b).to_numpy())
 y-=o*(o@y)/(o@o)
 rng=np.random.default_rng(seed)
 shifts=np.vstack([np.zeros((1,L)),rng.random((n,L))])
 base=phase(m,t)
 stats=[]
 for block in np.array_split(shifts,50):
  pre=10**(-.4*shape(m,base[None,:]+block[:,night]))-1
  X=np.stack([center(row) for row in pre])
  X-=((X@o)/(o@o))[:,None]*o
  stats.extend((X@y)/(np.maximum(np.linalg.norm(X,axis=1),1e-10)*np.linalg.norm(y)))
 a=np.array(stats);return a[0],sum(a[1:]>=a[0]),np.quantile(a[1:],.99)
def main():
 rows=[]
 for i in [86,105]:
  for raw in [False,True]:
   d=prepare(i,raw)
   for k in [1,2]:
    res=score(i,k,d,2186+i+k)
    print(i,k,raw,np.round(res,6),flush=True)
    rows.append([i,k,raw,*res])
 pd.DataFrame(rows,columns='i k raw partial_r phase_exceed_1999 q99'.split()).to_csv('wasp-phase.csv',index=False)
if __name__=='__main__':main()
