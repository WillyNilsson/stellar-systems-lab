"""Audit whether the GALEX catalog non-detection has information about carbon pair A."""
from pathlib import Path
import pandas as pd,numpy as np,json
from astropy.coordinates import SkyCoord
from astropy.table import Table
from collections import Counter
def check():
 f=Path('ex/galcentersC1')
 t=pd.read_csv(f)
 pos=SkyCoord(246.214146,45.073937,unit='deg')
 t['sep_deg']=pos.separation(SkyCoord(t.s_ra,t.s_dec,unit='deg')).deg
 print('Distinct GALEX field centres returned',len(t),'minimum separation in degrees',round(t.sep_deg.min(),5),'within 0.65 deg',sum(t.sep_deg<.65))
 for f in sorted(Path('ex').glob('*mas*.xml')):
  a=Table.read(f,format='votable');print(f,len(a))
 for f in ['ex/galexcone','ex/mastC1','ex/mastES','ex/mastTIC']:
  q=json.loads(Path(f).read_text());print(f,q.get('status'),len(q['data']),sorted(Counter(x.get('obs_collection') for x in q['data']).items()))
if __name__=='__main__':check()
