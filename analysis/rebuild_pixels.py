"""Recompute the image localizations and compact light curves from available TESScut ZIPs."""
from compact_tess import *
import argparse
def rebuild(indices):
 items=[]
 for f in sorted(Path('T').glob('*.zip')):
  i,n=map(int,f.stem.split('_'))
  if indices and i not in indices:continue
  if not Path(f'cand/sky{i}').is_file():raise ValueError(f'No sky catalogue for {i}')
  print('Reducing',i,n,flush=True)
  result=run(i,n)
  time_cache(i,n,overwrite=True)
  reduce(i,n,'out-tc')
  items.append(result)
 if not items:raise SystemExit('No matching files under T/. See ../data/tess-sources.csv.')
 tab=pd.DataFrame(items,columns=pd.read_csv('tresults.csv',nrows=0).columns)
 tab.to_csv('rebuilt-sectors.csv',index=False)
if __name__=='__main__':
 p=argparse.ArgumentParser()
 p.add_argument('index',nargs='*',type=int)
 rebuild(p.parse_args().index)
