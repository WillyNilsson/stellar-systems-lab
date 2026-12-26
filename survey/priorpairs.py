"""Prior pair entries at exact Gaia identifier pairs, with a positional check for Fezenko et al."""
import csv,math
from pathlib import Path
src=Path('input/recheck')
def read(p):
 with open(p) as f:return list(csv.DictReader(f))
def run():
 x=read('results/annotated.csv')
 rows=[d for d in x if d['distinct']==d['tight']=='True']
 clean={d['source_id1'] for d in read('results/survival.csv') if d['combined_sparse']=='True'}
 expected=set(sum([[d['source_id1'],d['source_id2']] for d in rows],[]))
 nss={};total=0
 for kind in ['nss_resolved_pair','nss_resolved_pair_supp']:
  ids=set()
  for k in (0,70,140):
   f=src/(kind+'_'+str(k))
   query=f.with_suffix('.sql').read_text()
   selected=query.split('IN (')[1].strip().rstrip(')').split(',')
   ids.update(selected)
   data=read(f.with_suffix('.csv'))
   assert len(data)<10000
   for d in data:
    assert d['source_id'] in selected
    nss[frozenset((d['source_id'],d['source_id_secondary']))]=d['solution_type']
    total+=1
  assert len(ids)==197 and expected<=ids
 f=read(src/'fezenko.csv')
 assert len(f)==16
 def close(a,d,j):
  return 3600*math.hypot((float(a['ra'])-float(d['ra'+j]))*math.cos(math.radians(float(a['dec']))),float(a['dec'])-float(d['dec'+j]))<3.
 def Fez(key,d):
  for a,b in zip(f[::2],f[1::2]):
   if key=={a['source_id'],b['source_id']}:return 'ID'
   if any(close(a,d,j) and close(b,d,k) for j,k in ['12','21']):return 'position'
  return ''
 ans=[]
 for d in rows:
  a,b=d['source_id1'],d['source_id2'];key=frozenset((a,b))
  ans.append([a,b,d['local_row'],a in clean,d['wide_position_match']=='True',nss.get(key,''),Fez(key,d)])
 with open('results/priorpairs.csv','w') as f1:
  w=csv.writer(f1,lineterminator='\n');w.writerow('id1 id2 row sparse wide Gaia_model Fezenko'.split());w.writerows(ans)
 print('NSS rows including unrelated',total)
 for flag in [False,True]:
  z=[r for r in ans if not flag or r[3]]
  print('total, wide, NSS, both, either, Fezenko, neither',len(z),*[sum(bool(r[j]) for r in z) for j in [4,5]],sum(bool(r[4] and r[5]) for r in z),sum(bool(r[4] or r[5]) for r in z),sum(bool(r[6]) for r in z),sum(not(r[4] or r[5]) for r in z))
  if flag:print('outside wide',[(r[2],r[5],r[6]) for r in z if not r[4]])
if __name__=='__main__':run()
