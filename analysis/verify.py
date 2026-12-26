"""Verify the bundled archive inputs, cited paths, identifiers and headline measurements offline."""
from pathlib import Path
import re,hashlib,csv
import numpy as np,pandas as pd
from urllib.parse import unquote
A=Path(__file__).resolve().parent
R=A.parent
def run():
 files=list(csv.DictReader((R/'data/provenance.csv').open()))
 missing=[]
 for entry in files:
  f=A/entry['analysis_path']
  if not (f.is_file() and f.stat().st_size==int(entry['bytes']) and hashlib.sha256(f.read_bytes()).hexdigest()==entry['sha256']):
   missing.append(str(f.relative_to(R)))
 assert not missing,missing
 print(len(files),'linked survey inputs match the recorded sizes and hashes.')
 links=[]
 for f in R.rglob('*.md'):
  for u in re.findall(r'\]\(([^)\s]+)\)',f.read_text()):
   if '://' in u or u.startswith('#'):continue
   v=f.parent/unquote(u.split('#')[0])
   if not v.exists():missing.append((str(f.relative_to(R)),u))
   links.append(v)
 assert not missing,missing
 print(len(links),'relative Markdown links resolve.')
 m=pd.read_csv(A/'carboncross.csv',dtype=str);cat=pd.read_csv(A/'prior/islam591.csv',dtype=str)
 assert len(m)==1 and m.id[0]==cat.DR4A[0]=='1406625501955834368' and m.score[0]=='5' and m.seq[0]=='591'
 a=pd.read_csv(A/'roman/tracepos.csv',dtype={'source_id':str})
 assert list(a.source_id)==[cat.DR4A[0],cat.DR4B[0]]
 assert max(abs(a.error))<.25
 for r in a.itertuples():
  d=pd.read_csv(A/f'roman/trace_{r.label}.csv')
  assert d.inband.sum()>=189 and not d.loc[d.inband,'sat_core'].any()
  assert d.loc[d.inband,'jump_core'].gt(0).all()
 z=pd.read_csv(A/'relative86.csv').query("source=='B-A'").set_index('model')
 assert abs(z.loc['long','cv_rms_mas']-.1004)<.001 and z.loc['short','cv_rms_mas']>.49
 v=pd.read_csv(A/'rv/esstress.csv').set_index('sample')
 assert v.loc['test','cv_photocentre']<v.loc['test','cv_null']
 assert v.loc['scan_angle','cv_photocentre']>v.loc['scan_angle','cv_null']
 assert len(pd.read_csv(A/'wasp-phase.csv'))==8
 assert sum(sum(1 for line in open(A/f'ex/was{i}.tbl'))-22 for i in [86,105])==16026
 print('Carbon cross-match, Roman spectra, ES 1056 controls and SuperWASP counts verified.')
if __name__=='__main__':run()
