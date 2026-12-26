"""Reproduce the included 49-column cutouts using the four original, LZW-compressed ESO data products."""
import numpy as np,pandas as pd,hashlib,subprocess,io
from pathlib import Path
from astropy.io import fits
def crop(h,dest):
 img=h[0].data
 fiber=h[1].data[h[1].data['BUTTON']==76][0]
 assert fiber['OBJECT']=='G_1_r_4_188'
 assert abs(fiber['RA']-54.576875)<.00001
 assert abs(fiber['DEC']+27.3759167)<.00001
 amap=h[2].data
 slit=amap[amap['Slit']=='Medusa2']
 assert int(slit[43]['RP'])==76 and int(slit[43]['FPS'])==44
 start=h[0].header['MJD-OBS'];duration=h[0].header['EXPTIME']
 np.savez_compressed(dest,detector=img[:,679:728],left=679,button=76,fiber=44,name=fiber['OBJECT'],ra=fiber['RA'],dec=fiber['DEC'],start=start,duration=duration)
def main():
 for row in pd.read_csv('../data/giraffe-raw.csv').itertuples():
  f=Path(row.local_path)
  if not f.exists():raise FileNotFoundError(f'Download {row.public_url} to {f} first')
  assert hashlib.sha256(f.read_bytes()).hexdigest()==row.sha256
  raw=subprocess.run(['gzip','-dc'],input=f.read_bytes(),capture_output=True,check=True)
  dest=Path('eso/rebuilt');dest.mkdir(parents=True,exist_ok=True)
  with fits.open(io.BytesIO(raw.stdout)) as h:crop(h,dest/(row.key+'.npz'))
  with np.load(dest/(row.key+'.npz')) as a,np.load(f'eso/frames/{row.key}.npz') as b:
   for key in a.files:np.testing.assert_equal(a[key],b[key])
 print('All four cutouts match.')
if __name__=='__main__':main()
