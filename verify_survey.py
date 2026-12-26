"""Recompute the selection from broad candidates and exact prior pairs without network access."""
from pathlib import Path
import csv,math
from collections import Counter
S=Path(__file__).resolve().parent/'survey'
def read(p):
 with (S/p).open(encoding='utf-8') as f:return list(csv.DictReader(f))
def require(x):
 if not x:raise ValueError('survey replay mismatch')
def key(r):return frozenset([r['source_id1'],r['source_id2']])
def select(rows,local):
 out=Counter();sets={}
 for r in rows:
  ids=key(r);a,b=[local[r[c]] for c in ['source_id1','source_id2']]
  def get(c):return float(r[c])
  s=get('sep');d=get('AU')
  f=[float(a['frequency']),float(b['frequency'])];ratio=max(f)/min(f)
  mass=get('v')**2*d/42.121**2
  if not (get('ds')<=3 and get('snr')>=5 and d<20000 and get('dm')<.25*get('pm') and mass<5 and get('ve')<2 and float(r['ruwe'] or 'inf')<1.6):continue
  out['tight']+=1
  if not (ratio>1.01 and abs(ratio/2-1)>.01):continue
  out['distinct']+=1
  options={'more_ratios':all(abs(ratio*k/j-1)>.01 for j in range(1,5) for k in range(1,j+1)),
           'separation':s>=2,'both_ruwe':all(float(t['ruwe'] or 'inf')<1.4 for t in (a,b)),
           'parallax10':get('snr')>=10,'mass2':mass<2}
  clean=all(options.values());sparse=all(int(t['neighbors'])<6 for t in (a,b))
  options.update(combined=clean,lower_density=sparse,combined_sparse=clean and sparse)
  out.update(k for k,v in options.items() if v)
  sets[ids]=clean and sparse
 return out,sets
def main():
 local={r['source_id']:r for r in read('results/localquality.csv')}
 selections=[]
 for f,col in [('pairs','observed'),('control-pairs','ordered_shifts'),('annulus','annulus')]:
  c,sets=select(read('results/'+f+'.csv'),local)
  for r in read('results/sensitivity.csv'):require(int(r[col])==c[r['selection']])
  print(f,c)
  if f=='pairs':selections=[set(sets),{k for k,v in sets.items() if v}]
 wide={key(r) for r in read('results/widepos.csv') if max(float(r['offset1_arcsec']),float(r['offset2_arcsec']))<=.8}
 nss=set()
 for table in ['nss_resolved_pair','nss_resolved_pair_supp']:
  coverage=set()
  for k in ['0','70','140']:
   base='input/recheck/'+table+'_'+k
   coverage.update((S/(base+'.sql')).read_text().split('IN (')[1].strip().rstrip(')').split(','))
   for r in read(base+'.csv'):nss.add(frozenset([r['source_id'],r['source_id_secondary']]))
  require(len(coverage)==197 and set.union(*(set(x) for x in selections[0]))<=coverage)
 old=[r['source_id'] for r in read('input/recheck/fezenko.csv')]
 known={frozenset(z) for z in zip(old[::2],old[1::2])}
 for candidates,want in zip(selections,[(96,59,48,26,81,5),(35,29,14,12,31,5)]):
  result=(len(candidates),len(candidates&wide),len(candidates&nss),len(candidates&wide&nss),len(candidates&(wide|nss)),len(candidates&known))
  require(want==result)
  print('Pairs, 5 kpc, DR4 NSS, both, union and Fezenko et al.',result)
 for row,expected in [('105',28),('96',34)]:
  scores=[float(r['delta']) for r in read('../analysis/challenges/rvnull.csv') if r['i']==row]
  g=read('../analysis/challenges/rvgroups.csv')
  difference=sum(float(x['held_gain'])*(1 if x['kind']=='orbit' else -1) for x in g if x['i']==row)
  require(abs(difference-scores[0])<.0001 and len(scores)==250 and sum(z>=scores[0] for z in scores[1:])==expected)
  print(row,'moving minus static gain, shifts at least this strong',round(difference,3),expected)
if __name__=='__main__':main()
