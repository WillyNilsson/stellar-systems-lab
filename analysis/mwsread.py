from pathlib import Path
prefix=['rvco','rvep','spco']
from astropy.io import fits
from astropy.table import Table
import hashlib, numpy as np
for k in prefix:
 p=Path(f'ex/{k}_9994.fits')
 digest=hashlib.sha256(p.read_bytes()).hexdigest()
 assert digest in Path('ex/'+k+'checksum').read_text()
 with fits.open(p) as h:
  z=h[1];t=Table(z.data)
  q=t[t['TARGETID']==39633166985597561]
  assert (q['REF_ID']==1406625536315572608).all() and len(q)>0
  use='TARGETID REF_ID EXPID SUCCESS RVS_WARN VRAD VRAD_ERR TEFF TEFF_ERR LOGG LOGG_ERR ALPHAFE ALPHAFE_ERR FEH FEH_ERR VSINI BESTGRID RV_ADOP RV_ERR SNR_MED SN_R'.split()
  tab=q[[c for c in use if c in q.colnames]]
  tab.write(f'ex/{k}_C1B.csv',format='ascii.csv',overwrite=True)
  print(k,tab.to_pandas().drop(columns=['TARGETID','REF_ID']).round(3).to_string(index=False))
  if k=='spco':
   print('AUX',h['AUX'].columns.names, q['ELEM'].shape)
   print(str(h['AUX'].data[0])[:199],q['ELEM'][0].round(2))
