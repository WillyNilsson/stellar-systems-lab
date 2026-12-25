from epochs import *
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
from scipy.ndimage import gaussian_filter1d
import zipfile,io
def raw(i,n):
 z=zipfile.ZipFile(f'T/{i}_{n}.zip')
 h=fits.open(io.BytesIO(z.read(next(t for t in z.namelist() if t.endswith('.fits')))))
 w=WCS(h[2].header)
 a=h[1].data
 d=a['FLUX'].astype(float);t=a['TIME'].astype(float);q=a['QUALITY']
 keep=(q==0)&np.isfinite(t)&np.isfinite(d).all(axis=(1,2))
 t,d=t[keep],d[keep]
 coords=pd.read_csv(f'cand/sky{i}',dtype={'source_id':str}).set_index('source_id')
 with np.errstate(invalid='ignore'):
  ra=coords.ra+coords.pmra.fillna(0)*(2014.99+np.median(t)/365.25-2017.5)/3.6e6/np.cos(np.deg2rad(coords.dec))
  dec=coords.dec+coords.pmdec.fillna(0)*(2014.99+np.median(t)/365.25-2017.5)/3.6e6
  coords['x'],coords['y']=w.all_world2pix(ra.to_numpy(),dec.to_numpy(),0)
 pos=coords.loc[[ta.at[i,k] for k in ('id1','id2')],['x','y']].to_numpy()
 return t,d,pos,coords
