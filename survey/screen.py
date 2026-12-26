"""All-sky search for pairs of Gaia eclipsing-binary candidates and displaced-field controls."""
import glob
from pathlib import Path
import numpy as np,pandas as pd
from scipy.spatial import cKDTree
def points(ra,dec):
 t,q=np.deg2rad(ra),np.deg2rad(dec)
 return np.stack((np.cos(t)*np.cos(q),np.sin(t)*np.cos(q),np.sin(q)),axis=-1)
asec=206264.806
def near(D,control=0,bearing=0):
 p=D.parallax.values;pe=D.parallax_error.values
 a=points(D.ra.values,D.dec.values)
 spatial=cKDTree(a)
 radius=60/asec
 if not control:L,R=spatial.query_pairs(radius,output_type='ndarray').T
 else:
  # Great-circle step at the same local position angle for each star.
  t,h=np.deg2rad(D.ra.values),np.deg2rad(D.dec.values)
  east=np.stack([-np.sin(t),np.cos(t),np.zeros_like(t)],axis=1)
  north=np.cross(a,east)
  v=np.deg2rad(bearing)
  b=a*np.cos(control/asec)+(np.cos(v)*north+np.sin(v)*east)*np.sin(control/asec)
  del t,h,east,north
  rr=spatial.sparse_distance_matrix(cKDTree(b),radius,output_type='coo_matrix')
  L,R=rr.row,rr.col
 if not control:b=a
 sep=np.linalg.norm(a[L]-b[R],axis=1)*asec
 px=p[L];py=p[R]
 sepAU=sep*2000/(px+py)
 ds=abs(px-py)/np.hypot(pe[L],pe[R])
 snr=np.minimum(px/pe[L],py/pe[R])
 pm=np.hypot(D.pmra.values,D.pmdec.values)
 def delta(col):return D[col].values[L]-D[col].values[R]
 def err(col):return np.hypot(D[col].values[L],D[col].values[R])
 dm=np.hypot(delta('pmra'),delta('pmdec'))
 es=np.hypot(err('pmra_error'),err('pmdec_error'))
 v=4.74047*2*dm/(px+py)
 ve=4.74047*2*es/(px+py)
 lo=np.minimum(pm[L],pm[R])
 ru=np.fmax(D.ruwe.values[L],D.ruwe.values[R])
 # two-stage exploratory screen on catalogued values before more expensive light curves
 base=(L!=R)&(ds<=4)&(snr>=3)&(sep>=.5)&(sepAU<=40000)&(dm<.5*lo)&(v<42.121*np.sqrt(6/sepAU)+ve*1.5)
 tight=(ds<=3)&(snr>=5)&(sepAU<20000)&(dm<.25*lo)&(v<42.121*np.sqrt(5/sepAU))&(ve<2)&(ru<1.6)
 a1=D.source_id.values[L];b1=D.source_id.values[R]
 z=pd.DataFrame({'source_id1':a1,'source_id2':b1,'sep':sep,'AU':sepAU,'p':(px+py)/2,'snr':snr,'ds':ds,'dm':dm,'pm':lo,'v':v,'ve':ve,'ruwe':ru,'Mmin':v**2*sepAU/42.121**2,'tight':tight,'shift':control})
 return z[base].copy()
def flag(q,d):
 q=q.copy()
 f=d.set_index('source_id')
 for k in ('1','2'):
  a=f.loc[q['source_id'+k]]
  for col in ['ra','dec','parallax','pmra','pmdec','frequency']:
   q[col+k]=a[col].values
  q['P'+k]=1./q.pop('frequency'+k)
 ratio=np.maximum(q.P1,q.P2)/np.minimum(q.P1,q.P2)
 q['distinct']=(ratio>1.01)&(abs(ratio/2-1)>.01)
 q['close']=q.distinct&(q.snr>20)&(q.v<1)&(q.Mmin<2)&(q.sep>=2)&(q.sep<=30)&(q.ds<3)&(q.dm<.2*q.pm)
 return q
shifts=[0,180,300,480,720,900,1200,1500,1800]
def screen(M,out=Path('.')):
 out=Path(out)
 out.mkdir(parents=True,exist_ok=True)
 M=M.sort_values('source_id').reset_index(drop=True)
 assert not M.source_id.duplicated().any()
 assert (M.parallax>3*M.parallax_error).all() and M.pmra.notna().all()
 print('Eligible',len(M),flush=True)
 counts=[];results=[]
 for shift,bearing in [(0,0)]+[(gap,pa) for pa in (0,45,90,135) for gap in shifts[1:]]:
  q=flag(near(M,shift,bearing),M)
  q['bearing']=bearing
  q=q.sort_values(['source_id1','source_id2']).reset_index(drop=True)
  c=[shift,bearing,len(q),int(q.tight.sum()),int((q.tight&q.distinct).sum()),int(q.close.sum())]
  counts.append(c);results.append(q)
  print(c,flush=True)
 a=pd.DataFrame(counts,columns=['offset_arcsec','bearing_deg','broad','tight','distinct_tight','close'])
 a.to_csv(out/'counts.csv',index=False)
 results[0].to_csv(out/'pairs.csv',index=False)
 pd.concat(results[1:]).to_csv(out/'control-pairs.csv',index=False)
 print('Mean equivalent counts',a.iloc[1:,2:].mean().to_numpy()/2)
 return results[0]
if __name__=='__main__':
 files=sorted(glob.glob('eligible/*.parquet'))
 if not files:raise SystemExit('See README for the eligible source table or run the rebuild script first')
 screen(pd.concat([pd.read_parquet(x) for x in files],ignore_index=True),'rerun')
