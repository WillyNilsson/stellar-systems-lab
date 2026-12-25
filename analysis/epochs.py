from pathlib import Path
import numpy as np
import pandas as pd
import glob,io,zipfile
from functools import lru_cache
from astropy.time import Time
from astropy.coordinates import get_body_barycentric
from astropy import units as u
from astropy.constants import c
ta=pd.read_csv('targets.csv',index_col=0,dtype={'id1':str,'id2':str})
@lru_cache(None)
def models():
 return pd.read_csv('fullmodels.csv',dtype={'source_id':str}).set_index('source_id')
def model(i,k):
 return models().loc[ta.at[i,'id'+str(k)]]
def frac(x):
 return (x+.5)%1-.5
def phase(m,t):
 return (t-m.reference_time)*m.frequency%1
def shape(m,ph):
 y=np.zeros_like(ph)
 for k in ('1','2'):
  d=m['geom_model_gaussian'+k+'_depth']
  if not np.isfinite(d):continue
  y+=d*np.exp(-.5*(frac(ph-m['geom_model_gaussian'+k+'_phase'])/m['geom_model_gaussian'+k+'_sigma'])**2)
 a=m.geom_model_cosine_half_period_amplitude
 if np.isfinite(a):y+=a*np.cos(4*np.pi*(ph-m.geom_model_cosine_half_period_phase))
 return y
def pred(m,t):return shape(m,phase(m,t))
@lru_cache(None)
def getg():
 d=pd.concat([pd.read_csv(n,dtype={'source_id':str,'transit_id':str}) for n in glob.glob('A/*.csv') if not n.startswith('A/m')],ignore_index=True)
 return d.drop_duplicates(['source_id','transit_id'])
def gc(i,k):
 a=getg()
 return a[(a.source_id==ta.at[i,'id'+str(k)])&(a.g_flux>0)&(a.g_n_obs>=5)].dropna(subset=['g_mag']).copy()
def timeconvert(jd,ra=None,dec=None):
 # HJD UTC to Gaia TCB offset, including Sun-to-barycentre projected light time. Input TESS BTJD uses TDB.
 if ra is None:return Time(jd+2457000,format='jd',scale='tdb').tcb.jd-2455197.5
 t=Time(jd,format='jd',scale='utc')
 angles=np.deg2rad([ra,dec])
 n=np.array([np.cos(angles[1])*np.cos(angles[0]),np.cos(angles[1])*np.sin(angles[0]),np.sin(angles[1])])
 return t.tcb.jd-2455197.5+(n@get_body_barycentric('sun',t).xyz.to_value(u.m))/c.value/86400
@lru_cache(None)
def zdata(i,k):
 x=ta.loc[i];data=[]
 for band in 'rg':
  f=f'Z/{i}_{k}{band}.csv'
  if not Path(f).exists():continue
  d=pd.read_csv(f,dtype={'oid':str})
  d=d[(d.catflags==0)&(d.magerr<.15)&(d.magerr>0)&(d.mag<22)&(d.mag>5)].copy()
  if not len(d):continue
  d=d.sort_values('magerr').drop_duplicates('expid')
  d['b']=band
  data.append(d)
 if not data:return pd.DataFrame()
 v=pd.concat(data).sort_values('mjd')
 v['t']=timeconvert(v.hjd.to_numpy(),x.ra,x.dec)
 v['train']=v.mjd<59945
 return v
