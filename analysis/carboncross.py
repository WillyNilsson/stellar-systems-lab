"""Recheck all 925 Islam (2026) pairs against all stars in Roulston et al. (2025) Table 2."""
import hashlib,sys,zipfile,io
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
import pandas as pd

CAT='gaia_dr4_wide_binary_pairs/catalogue/catalogue.csv'
def cross(p='prior/catalogue.csv',tab='ex/fasttable'):
 data=Path(p).read_bytes()
 if data[:2]==b'PK':data=zipfile.ZipFile(io.BytesIO(data)).read(CAT)
 t=pd.read_csv(io.BytesIO(data),dtype={'DR4A':str,'DR4B':str})
 v=pd.concat([pd.DataFrame({'seq':t.Seq,'star':k,'id':t['DR4'+k],'ra':t['RA'+k],'dec':t['DE'+k]}) for k in 'AB'],ignore_index=True)
 raw=Path(tab).read_bytes()
 rows=[r for r in raw.decode('utf-8',errors='replace').splitlines() if r[:19].strip().isdigit() and len(r)>202]
 c=pd.DataFrame([[s[:19].strip(),float(s[20:30]),float(s[31:41]),s[191:201].strip(),s[202]] for s in rows],columns=['id','ra','dec','obs','score'])
 def xyz(r):
  a,b=np.radians(r[['ra','dec']].values).T
  return np.stack([np.cos(b)*np.cos(a),np.cos(b)*np.sin(a),np.sin(b)],axis=1)
 print('Islam v2 catalogue.csv',len(t),'pairs, unique source IDs',v.id.nunique(),'SHA256',hashlib.sha256(data).hexdigest())
 print('Roulston T2',len(c),'candidates, unique source IDs',c.id.nunique(),'SHA256',hashlib.sha256(raw).hexdigest())
 print('FAST VI=5 in entire T2',sum(c.score=='5'))
 joined=v.merge(c,on='id',suffixes=('_DR4','_DR3'))
 sep,near=cKDTree(xyz(c)).query(xyz(v))
 arc=np.degrees(2*np.arcsin(sep/2))*3600
 print('Exact identifier matches',len(joined))
 print(joined.to_string(index=False))
 print('Nearest neighbour counts within 2, 5 and 15 arcsec',*[sum(arc<=z) for z in [2,5,15]])
 for j in np.argsort(arc)[:5]:print(v.seq[j],v.star[j],v.id[j],c.id[near[j]],round(arc[j],3),'arcsec, score',c.score[near[j]])
 out=joined.assign(sep_arcsec=arc[v.id.isin(joined.id)])
 out.to_csv('carboncross.csv',index=False)
if __name__=='__main__':cross(*sys.argv[1:])
