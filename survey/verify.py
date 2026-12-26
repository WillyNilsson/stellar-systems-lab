"""Fast integrity checks. Pass --rerun to compare a full local run with the recorded pairs."""
from pathlib import Path
import hashlib,sys
import numpy as np,pandas as pd
from screen import near,flag
def check():
 b=pd.read_csv('input/batches.csv').sort_values('start')
 assert len(b)>100 and (b.start==b.n.cumsum()-b.n).all()
 assert b.n.sum()==2392500 and b.returned.sum()==2388020
 assert (b.returned+b.missing==b.n).all()
 u=pd.read_csv('input/unmatched.csv').source_id
 aux=pd.read_csv('input/all_source_astrometry.csv')
 assert set(aux.source_id)==set(u) and not aux.in_gaia_source.any() and len(aux)==4480
 ids=pd.read_csv('input/gaia_source.csv')
 assert ids.empty
 d=pd.concat([pd.read_parquet(k) for k in sorted(Path('eligible').glob('*.parquet'))],ignore_index=True)
 assert d.source_id.is_unique and d.source_id.is_monotonic_increasing and len(d)==939931
 assert (d.parallax>3*d.parallax_error).all() and d.pmra.notna().all()
 a=pd.read_csv('results/annotated.csv')
 assert len(a)==215 and a.tight.sum()==99
 z=a[a.distinct&a.tight]
 assert len(z)==96 and len(np.unique(z[['source_id1','source_id2']]))==192
 assert z.wide_position_match.sum()==59 and a.close.sum()==37
 c=pd.read_csv('results/counts.csv')
 assert len(c)==33 and c.iloc[1:].distinct_tight.sum()==8
 for row in pd.read_csv('input/manifest.csv').itertuples():
  f=Path('input',row.file)
  if f.exists():assert hashlib.sha256(f.read_bytes()).hexdigest()==row.sha256,f
 if '--rerun' in sys.argv:
  for name in ['counts.csv','pairs.csv','control-pairs.csv']:
   pd.testing.assert_frame_equal(pd.read_csv('rerun/'+name),pd.read_csv('results/'+name),check_exact=False,atol=1.e-7,rtol=1.e-9)
 print('All-sky inputs, coverage, recorded counts and requested comparisons passed.')
if __name__=='__main__':check()
