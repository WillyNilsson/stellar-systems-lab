"""Optional upstream rebuild. Run from survey/. No downloads without an explicit flag."""
import argparse,hashlib,time,requests
from pathlib import Path
import numpy as np,pandas as pd
from esa import upload
from screen import screen
cache=Path('cache')
def fetch(url,p,expected,algorithm='md5'):
 def digest(path):
  with path.open('rb') as f:return hashlib.file_digest(f,algorithm).hexdigest()
 p.parent.mkdir(exist_ok=True,parents=True)
 if p.exists():
  if digest(p)==expected:return
  raise ValueError(f'Checksum failed for existing {p}')
 temp=p.with_name(p.name+'.part')
 for i in range(3):
  try:
   with requests.get(url,timeout=(30,160),stream=True) as r:
    r.raise_for_status()
    with temp.open('wb') as h:
     for block in r.iter_content(2**19):h.write(block)
   if digest(temp)!=expected:raise ValueError(f'Checksum mismatch for {p}')
   temp.rename(p)
   return
  except Exception:
   if i==2:raise
   time.sleep(20*2**i)
def binaries():
 data=[]
 base='https://cdn.gea.esac.esa.int/Gaia/gdr4/Variability/VariEclipsingBinary/'
 for line in Path('input/ebchecksum').read_text().splitlines():
  checksum,where=line.split()
  f=cache/'eb'/Path(where).name
  fetch(base+where.removeprefix('./'),f,checksum)
  data.append(pd.read_parquet(f,columns=['source_id','frequency']))
 d=pd.concat(data,ignore_index=True).sort_values('source_id')
 assert len(data)==1788 and len(d)==2392500 and d.source_id.is_unique
 return d.reset_index(drop=True)
def query(ids,table='gaia_source',chunk=10000):
 rows=[]
 for a in range(0,len(ids),chunk):
  section=ids[a:a+chunk]
  name=cache/table/(str(section[0])+'_'+str(section[-1])+'.csv')
  if not upload(section,name,table):raise RuntimeError('TAP job failed. The cache allows a later retry.')
  d=pd.read_csv(name,dtype={'source_id':'int64'})
  assert d.source_id.isin(section).all() and d.source_id.is_unique
  if len(d):rows.append(d)
  time.sleep(2)
 return pd.concat(rows,ignore_index=True) if rows else pd.DataFrame({'source_id':np.array([],dtype=np.int64)})
def rematch():
 # Optional independent position match to the earlier catalogue.
 from astropy.io import fits
 from matchwide import byposition
 row=pd.read_csv('input/manifest.csv').set_index('file').loc['wide.fits.gz']
 f=cache/'wide.fits.gz'
 fetch(row.source,f,row.sha256,'sha256')
 with fits.open(f,memmap=False) as t:
  b=t[1].data
  cols=['source_id1','source_id2','sep_AU','R_chance_align','ra1','dec1','ra2','dec2']
  np.savez(cache/'w.npz',**{k:np.asarray(b[k],dtype=np.int64 if k.startswith('source') else np.float64) for k in cols})
 d=pd.concat([pd.read_parquet(n) for n in sorted(Path('eligible').glob('*.parquet'))],ignore_index=True)
 q=pd.read_csv('results/pairs.csv')
 out=byposition(q,d,cache/'w.npz')
 Path('rerun').mkdir(exist_ok=True)
 out.to_csv('rerun/widepos.csv',index=False)
 print(len(out),'position matches,',out.changed.sum(),'with a changed ID')
def whole():
 eb=binaries()
 ids=eb.source_id.to_numpy()
 d=query(ids)
 missing=np.setdiff1d(ids,d.source_id.values)
 if len(missing):
  check=query(missing)
  if len(check):d=pd.concat([d,check],ignore_index=True)
 missing=np.setdiff1d(ids,d.source_id.values)
 print('missing',len(missing))
 if len(missing):
  auxiliary=query(missing,'all_source_astrometry')
  auxiliary.to_csv(cache/'auxiliary.csv',index=False)
  print('All-source coverage',len(auxiliary))
 assert d.source_id.is_unique
 m=d[(d.parallax>3*d.parallax_error)&d.pmra.notna()].merge(eb,on='source_id',validate='one_to_one')
 m.to_parquet(cache/'eligible.parquet',index=False)
 screen(m,'rerun/esa')
if __name__=='__main__':
 arg=argparse.ArgumentParser(description=__doc__)
 arg.add_argument('--download-wide',action='store_true')
 arg.add_argument('--download-all',action='store_true')
 args=arg.parse_args()
 if args.download_wide:rematch()
 if args.download_all:whole()
 if not args.download_all and not args.download_wide:arg.print_help()
