"""Look for motion across many templates and account for phase searches by resampling visit groups."""
from recheckrv import *
def batched(k,repeats=999):
 d,t,p,f,u,noise=readspec(105,k)
 group=np.cumsum(np.r_[False,np.diff(t)>1])
 gamma=np.arange(-240,241,12,dtype=float)
 amp=np.arange(-240,241,12,dtype=float)
 G,K=np.meshgrid(gamma,amp)
 phases=np.arange(1024)/1024
 surfaces=[table(k,j,s)[:2] for j in range(5) for s in [15,40]]
 Z=np.stack([z for z,q in surfaces],axis=-1).astype('float32')
 W=np.stack([q for z,q in surfaces],axis=-1).astype('float32')
 print('starting',k,len(t),group.max()+1,flush=True)
 g=G.ravel();a=K.ravel()
 # Compare the strongest anywhere, and the strongest near the independently fitted VLT velocity.
 near=(abs(g-12)<=24)&(abs(a)>=60)&(abs(a)<=180)
 rnd=np.random.default_rng(4113+int(k))
 draw=rnd.random((repeats+1,group.max()+1));draw[0]=0
 out=[]
 for start in range(0,len(draw),16):
  phase=draw[start:start+16,group]+p
  weights=0.;zscore=0.
  for j in range(len(t)):
   vel=g[None,:]+a[None,:]*np.sin(2*np.pi*phase[:,j,None])
   pix=np.rint((vel-V[0])/(V[1]-V[0])).astype(int)
   zscore=zscore+Z[j,pix];weights=weights+W[j,pix]
  score=zscore/np.sqrt(weights)
  results=[]
  for pick in [score,score[:,near],score[:,:,:2],score[:,near,:2]]:
   results.append(np.max(pick,axis=(1,2)))
  out.append(np.array(results).T)
  if start==0:
   for choose in [np.ones(len(g),dtype=bool),near]:
    q=np.where(choose[:,None],score[0],-np.inf)
    ix,j=np.unravel_index(q.argmax(),q.shape)
    print(k,'highest grid',g[ix],a[ix],j//2,[15,40][j%2],q[ix,j],flush=True)
 a=np.vstack(out)
 print(k,a[0].round(3),'trials at least observed',(a[1:]>=a[0]).sum(axis=0),repeats,flush=True)
 pd.DataFrame(a,columns=['max','near_VLT','coolest','near_coolest']).to_csv(f'rv/shuffled{k}.csv',index=False)
if __name__=='__main__':
 for k in [2,1]:batched(k)
