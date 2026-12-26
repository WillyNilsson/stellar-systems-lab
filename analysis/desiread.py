from pathlib import Path
import numpy as np,pandas as pd
from astropy.io import fits
from astropy.table import Table
from astropy.time import Time
def sep(a,b):
 return 3600*np.hypot((a-246.21741818467646)*.7062,b-45.07625313920296)
def run():
 rows=[]
 for p,t in [('bright',39633166985597561),('backup',2305843019691070614)]:
  with fits.open(f'ex/redrock_{p}.fits') as h:
   print(p,[z.name for z in h])
   for x in h[1:]:
    a=Table(x.data)
    if 'TARGETID' not in a.colnames:continue
    a=a[a['TARGETID']==t];print(x.name,len(a))
    if len(a)==0:continue
    fields='TARGETID TARGET_RA TARGET_DEC REF_ID REF_CAT FIBERSTATUS COADD_FIBERSTATUS MEAN_FIBER_RA MEAN_FIBER_DEC COADD_NUMEXP COADD_EXPTIME SPECTYPE SUBTYPE Z ZERR ZWARN DELTACHI2 TSNR2_LRG MJD NIGHT EXPID FIBER'.split()
    d=a[[k for k in fields if k in a.colnames]]
    if len(d.colnames)>1:
     print(d[:3].to_pandas().to_string(index=False,max_colwidth=27))
     d.write(f'ex/{p}_{x.name}.csv',format='ascii.csv',overwrite=True)
    if x.name=='REDSHIFTS' and a['ZWARN'][0]==0:
     r=a[0];print('v av',r['Z']*299792.458,r['ZERR']*299792.458)
    if x.name=='FIBERMAP':
     r=a[0];print('sep',sep(r['TARGET_RA'],r['TARGET_DEC']))
  if not Path(f'ex/coadd_{p}.fits').exists():continue
  with fits.open(f'ex/coadd_{p}.fits') as h:
   yy=h['FIBERMAP'].data
   j=np.flatnonzero(yy['TARGETID']==t);assert len(j)==1
   for band in ['B','R','Z']:
    w=h[band+'_WAVELENGTH'].data;f=h[band+'_FLUX'].data[j[0]];iv=h[band+'_IVAR'].data[j[0]];ma=h[band+'_MASK'].data[j[0]]
    good=(iv>0)&(ma==0)
    print(band,'valid',good.sum(),'S/N',np.nanmedian(f[good]*np.sqrt(iv[good])) if good.any() else "unusable")
    rows.extend([[str(t),p,band,*q] for q in zip(w,f,iv,ma)])
 pd.DataFrame(rows,columns='targetid program band angstrom_vac flux ivar mask'.split()).to_csv('ex/desi_c1b.csv',index=False)
if __name__=='__main__':run()
