"""Check primary/secondary asymmetry in independent, filtered TESS pixels with a half-period control."""
from localize import filtered
from epochs import *
def split(i,n):
 c=np.load(f'tc/{i}_{n}.npz')
 t=c['t'];Y=c['sub'];keep=c['keep']
 if keep.sum()<100:return []
 x=timeconvert(t);dt=np.median(np.diff(t))
 basis=[]
 for k in (1,2):
  m=model(i,k)
  b1=c['B'][:,k-1]
  b2=np.mean([10**(-.4*shape(m,phase(m,x+dt*j/8)+.5)) for j in np.arange(-3.5,4,1)],axis=0)
  basis.extend([.5*(b1+b2),.5*(b1-b2)])
 A=filtered(t,np.array(basis).T)
 A=A[keep];y=Y[keep];block=np.floor(t[keep]).astype(int)
 def fit(X):
  scale=np.sqrt((X*X).sum(axis=0))
  design=X/np.maximum(scale,1e-14)
  beta=np.linalg.lstsq(design,y,rcond=1e-8)[0]/np.maximum(scale,1e-14)
  e=y-X@beta
  return beta,e
 result=[]
 for k in (1,2):
  j=2*k-1;l=2*(2-k)
  X=np.column_stack([A[:,j-1],A[:,j],A[:,l]+A[:,l+1]])
  if np.std(X[:,1])<1e-8:continue
  b,e=fit(X)
  # Sandwich uncertainties grouped by TESS day. The odd term vanishes for equal successive minima.
  inv=np.linalg.pinv(X.T@X)
  V=np.array([inv@X[q].T@e[q] for g in np.unique(block) if (q:=block==g).any()])
  se=np.sqrt((V**2).sum(axis=0)*len(V)/(len(V)-1))
  # Hold out the last half of the sector. New weights only in the first half.
  mask=t[keep]<np.median(t[keep])
  def test(Z):
   v=np.linalg.lstsq(Z[mask],y[mask],rcond=1e-8)[0]
   return np.mean((y[~mask]-Z[~mask]@v)**2)**.5
  result.append([i,k,n,b[0],se[0],b[1],se[1],b[1]/se[1],test(X[:,[0,2]]),test(X),np.std(X[:,1])/np.std(X[:,0])])
 return result
def run(seq):
 out=[]
 for i in seq:
  for f in sorted(glob.glob('tc/'+str(i)+'_*.npz')):
   n=int(Path(f).stem.split('_')[1]);out.extend(split(i,n))
 a=pd.DataFrame(out,columns='i k sector even even_err odd odd_err odd_snr half_rms full_rms ratio'.split())
 a.to_csv('oddcheck.csv',index=False)
 print(a.groupby(['i','k']).odd_snr.agg(['min','median','max']).round(2).to_string())
if __name__=='__main__':run([94,105,200,203,210,212,216,217,220,221,222])
