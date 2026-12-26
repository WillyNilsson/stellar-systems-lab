"""Reproduce the two Roman detector cutouts and WCS projections. Input is archived L2 ASDF."""
import asdf,numpy as np,sys,json,hashlib
import pandas as pd
from pathlib import Path
from astropy.time import Time
P=Path('roman')
def targets():
 # VizieR output is tab-separated. Retain the full 64-bit identifier and allow missing proper motions.
 z=[s for s in (P/'dr3.tsv').read_text().splitlines() if s.split('\t',1)[0].strip().isdigit()]
 data=pd.DataFrame([s.split('\t')[:9] for s in z],columns='source_id ra dec pmra pmdec parallax G BP RP'.split())
 for col in data.columns[1:]:data[col]=pd.to_numeric(data[col],errors='coerce')
 return data
def make(tag,dest):
 with asdf.open(P/(tag+'.asdf')) as f:
  r=f['roman'];w=r['meta']['wcs']
  x=next(x for x in json.load(open('ex/mastC1'))['data'] if x['obs_collection']=='ROMAN' and x['filters'].lower()==tag and x['calib_level']==2)
  assert x['dataURL'].split('/')[-1]==r['meta']['filename']
  print(tag,x['obs_id'],x['t_exptime'],x['t_min'],flush=True)
  sub=np.s_[3570:,0:460];g={}
  for k in ['data','dq','err','var_poisson']:g[k]=np.asarray(r[k][sub])
  np.savez_compressed(dest/('cut_'+tag+'.npz'),**g)
  d=targets()
  dt=Time(x['t_min'],format='mjd').jyear-2016.
  a=d.ra.to_numpy()+d.pmra.fillna(0).to_numpy()*dt/3.6e6/np.cos(np.radians(d.dec.to_numpy()))
  b=d.dec.to_numpy()+d.pmdec.fillna(0).to_numpy()*dt/3.6e6
  d['x'],d['y']=w.invert(a,b,with_bounding_box=False)
  d=d[d.x.between(-40,4125)&d.y.between(-120,4208)]
  d.to_csv(dest/('field_'+tag+'.csv'),index=False)
  print(len(d),'in detector region',flush=True)
  if tag=='prism':
   # Retain short rows for independent checks of trace location across the whole detector.
   full=r['data'][:];samples={}
   for t in d.itertuples():
    x,y=round(t.x),round(t.y)
    if not (150<x<3928 and 155<y<3930):continue
    stamp=full[y-150:y+151,x-150:x+151]
    samples[t.source_id]=np.nan_to_num(stamp,nan=-9.,posinf=-9.,neginf=-9.).astype('f4')
   np.savez_compressed(dest/'comparisons.npz',**samples)
if __name__=='__main__':
 dest=Path(sys.argv[1]) if len(sys.argv)>1 else P/'rebuilt'
 dest.mkdir(exist_ok=True,parents=True)
 for tag in ['f158','prism']:make(tag,dest)
