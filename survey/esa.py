"""Re-query public Gaia data by integer source ID via the ESA TAP async endpoint."""
from pathlib import Path
from astropy.table import Table
import numpy as np,pandas as pd,pyarrow.parquet as pq,sys,time,io,requests
import urllib.parse as u
endpoint='https://gea.esac.esa.int/tap-server/tap/async'
def upload(ids,path,table='gaia_source'):
 ids=np.asarray(ids,dtype=np.int64)
 n=Path(path);n.parent.mkdir(parents=True,exist_ok=True)
 i=n.name; batch=len(ids)
 b=io.BytesIO()
 Table({'sid':ids}).write(b,format='votable',table_id='ids')
 q="select a.source_id,a.ra,a.dec,a.parallax,a.parallax_error,a.pmra,a.pmdec,a.pmra_error,a.pmdec_error"
 if table=='gaia_source':q+=',a.ruwe,a.phot_g_mean_mag'
 elif table=='all_source_astrometry':q+=',a.in_gaia_source'
 else:raise ValueError(table)
 q+=' from tap_upload.ids as t join gaiadr4.'+table+' as a on a.source_id=t.sid'
 if n.exists():return True
 url=endpoint
 s=requests.Session()
 f={'infile':('ids.xml',b.getvalue(),'application/x-votable+xml')}
 r=s.post(url,data=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',MAXREC=str(batch+20),UPLOAD='ids,param:infile',QUERY=q,PHASE='RUN'),files=f,allow_redirects=False,timeout=(36,185))
 print('start',i,r.status_code,len(r.content),time.ctime(),flush=True)
 if r.status_code not in (303,302) or not r.headers.get('Location'):
  print(r.text[-430:],flush=True);return False
 link=u.urljoin(url,r.headers['Location'])
 assert u.urlparse(link).hostname==u.urlparse(url).hostname
 for count in range(90):
  time.sleep(4 if count<6 else 15)
  r=s.get(link+'/phase',timeout=(35,75))
  status=r.text.strip()
  if count%4==0:print(r.status_code,status[:30],time.ctime(),flush=True)
  if status=='PENDING':s.post(link+'/phase',data={'PHASE':'RUN'},timeout=(25,70))
  elif status=='COMPLETED':break
  elif status in ['ERROR','ABORTED']:
   print('UWS error',s.get(link+'/error',timeout=(35,75)).text[-300:]);return False
 else:return False
 r=s.get(link+'/results/result',timeout=(45,190))
 print('end',i,r.status_code,len(r.content),r.content[:50],flush=True)
 if r.status_code==200 and r.content.lower().lstrip(b'"').startswith(b'source_id'):
  table_out=pd.read_csv(io.BytesIO(r.content),dtype={'source_id':'int64'})
  assert table_out.source_id.isin(ids).all() and not table_out.source_id.duplicated().any()
  n.write_bytes(r.content)
  Path(str(n)+'.url').write_text(url+'\n'+q)
  return True
 return False
