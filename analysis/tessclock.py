from localize import *
from astropy.coordinates import get_body_barycentric
from astropy.constants import c
from astropy import units as units
def corr(i,n,t):
 z=zipfile.ZipFile(f'T/{i}_{n}.zip')
 h=fits.open(io.BytesIO(z.read(next(t for t in z.namelist() if t.endswith('.fits')))))
 a=h[1].data
 times=np.asarray(a['TIME'],float)
 v=np.isfinite(times)
 tc=np.interp(t,times[v],a['TIMECORR'][v])
 x=ta.loc[i]
 ra,de=np.deg2rad([x.ra,x.dec]);direction=np.array([np.cos(ra)*np.cos(de),np.sin(ra)*np.cos(de),np.sin(de)])
 tbase=np.linspace(t.min()-.2,t.max()+.2,90)
 pos=get_body_barycentric('earth',Time(tbase+2457000,scale='tdb',format='jd')).xyz.to_value(units.m)
 b=direction@pos/c.value/86400
 return t-tc+np.interp(t-tc,tbase,b)
def time_cache(i,n,overwrite=False):
 p=Path(f'tc/{i}_{n}.npz')
 if not p.exists():return
 z=np.load(p)
 if 'btjd' in z and not overwrite:return
 t=z['t'];b=corr(i,n,t)
 print(i,n,'dt',np.round(np.percentile((b-t)*86400,[0,50,100]),1),flush=True)
 a=dict(z);a['btjd']=b
 np.savez(p,**a)
if __name__=='__main__':
 for f in glob.glob('tc/*.npz'):time_cache(*map(int,Path(f).stem.split('_')))
