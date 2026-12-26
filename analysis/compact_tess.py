"""Store the small aperture series needed for timing while leaving large cutouts upstream."""
from tessclock import *
import sys
def reduce(i,n,destination):
 v=dict(np.load(f'tc/{i}_{n}.npz'))
 j=1 if i==86 else 0
 if i in (86,96,201):
  t,d,pos,coords=raw(i,n)
  assert np.allclose(t,v['t'])
  y,x=np.indices(v['F'].shape[1:]);r=np.hypot(x-pos[j,0],y-pos[j,1])
  bg=np.nanmedian(d[:,r>4.0],axis=1)
  v['raw_ap']=(d[:,r<1.38]-bg[:,None]).sum(axis=1)
  for key,wid in [('psf',.85),('tight',.52)]:
   w=np.exp(-.5*(r/wid)**2)
   v[key]=v['F'].reshape(len(t),-1)@w.ravel()
 v.pop('F')
 path=Path(destination)/f'{i}_{n}.npz'
 path.parent.mkdir(parents=True,exist_ok=True)
 np.savez_compressed(path,**v)
def pack(seq,destination):
 for i in seq:
  for f in sorted(glob.glob('tc/'+str(i)+'_*.npz')):
   n=int(Path(f).stem.split('_')[1]);reduce(i,n,destination)
if __name__=='__main__':pack(list(map(int,sys.argv[1:])),'out-tc')
