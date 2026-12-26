"""Stress-test long periods against scan-angle effects, smooth drift and grouped randomizations."""
from reorbit import *
def regress(D,y,s):
 return np.linalg.lstsq(D/s[:,None],y/s,rcond=1e-10)[0]
def columns(data,drift):
 t,h,p,y,err=data
 u=(t-np.mean(t))/365.25
 a=Fit(data,.08); D=a.L
 extras=[np.sin(3*h),np.cos(3*h),np.sin(5*h),np.cos(5*h)]
 for m in range(2,drift+1):extras.extend([a.a*u**m,a.b*u**m])
 return np.column_stack([D,*extras])
def periodscan(data,drift,seed,repeats=2500):
 t,h,px,y,err=data
 a=Fit(data,.08);D=columns(data,drift)
 s=a.s;X=D/s[:,None];Y=y/s
 U=np.linalg.qr(X,mode='reduced')[0]
 I=np.eye(len(t))-U@U.T
 residual=I@Y
 # 3 day independent groups. Preserve simultaneous directions and multiple Gaia transits.
 groups=np.cumsum(np.r_[False,np.diff(t)>3])
 rng=np.random.default_rng(seed)
 signs=rng.choice([-1.,1.],size=(repeats,groups.max()+1))[:,groups]
 sims=np.column_stack([residual,(signs*residual).T])
 sims=I@sims
 norm=np.sum(sims*sims,axis=0)
 # All four projected circular coefficients are free. The same period grid applies to every trial.
 P=1/np.linspace(1/5000,1/60,501)
 basis=[]
 for p in P:
  S=a.design([p,0,0])[:,5:]/s[:,None]
  basis.append(np.linalg.qr(I@S,mode='reduced')[0].T)
 F=(np.vstack(basis)@sims).reshape(len(P),4,-1)
 score=(F**2).sum(axis=1)/norm[None,:]
 peak=np.argmax(score[:,0])
 n=(score[:,1:].max(axis=0)>=score[peak,0]-1e-12).sum()
 pp=P[peak]
 rms=lambda x:np.sqrt(np.mean(x*x))
 A=np.column_stack([D,a.design([pp,0,0])[:,5:]])
 return [len(t),groups.max()+1,np.ptp(t),drift,pp,score[peak,0],n,repeats,np.quantile(score[:,1:].max(axis=0),.99),rms(y-D@regress(D,y,s)),rms(y-A@regress(A,y,s))]
def run():
 rows=[]
 for j,tag in enumerate(['86_2','96_1','carbon1_1','carbon1_2','86_1','96_2','201_1','carbon2_1','carbon3_1','C0']):
  d=visits('q/'+tag+'.csv' if tag!='C0' else 'tri/epoch')
  for drift in [1,2,3]:
   v=periodscan(d,drift,1972+j)
   print(tag,*np.round(v,4),flush=True)
   rows.append([tag,*v])
 pd.DataFrame(rows,columns='tag n groups span drift peak_days fraction_removed null_count trials null99 before_rms after_rms'.split()).to_csv('wobblecheck.csv',index=False)
if __name__=='__main__':run()
