"""Look up BOTH ends by position in the earlier wide-pair catalogue, tolerating changed DR3 IDs."""
import numpy as np,pandas as pd
from scipy.spatial import cKDTree
from screen import points,asec
def byposition(q,d,wfile='w.npz',tolerance=.8,epoch=2017.5):
 ids=np.unique(q[['source_id1','source_id2']].values.ravel())
 s=d.set_index('source_id').loc[ids].copy()
 ra=s.ra+(2016-epoch)*s.pmra/(3.6e6*np.cos(np.deg2rad(s.dec)))
 dec=s.dec+(2016-epoch)*s.pmdec/3.6e6
 xyz=points(ra.values,dec.values)
 w=dict(np.load(wfile))
 tree=cKDTree(xyz)
 matches=[]
 for start in range(0,len(w['ra1']),120000):
  stop=min(start+120000,len(w['ra1']))
  p=points(w['ra1'][start:stop],w['dec1'][start:stop])
  distance,left=tree.query(p,distance_upper_bound=tolerance/asec)
  l=np.where(np.isfinite(distance))[0]+start
  if not len(l):continue
  dist,right=tree.query(points(w['ra2'][l],w['dec2'][l]),distance_upper_bound=tolerance/asec)
  for t in np.flatnonzero(np.isfinite(dist)):
   j=l[t];a=ids[left[j-start]];b=ids[right[t]]
   if a==b:continue
   matches.append([a,b,w['source_id1'][j],w['source_id2'][j],distance[j-start]*asec,dist[t]*asec,w['R_chance_align'][j],w['sep_AU'][j]])
 names='source_id1 source_id2 dr3_id1 dr3_id2 offset1_arcsec offset2_arcsec R_chance_align catalog_AU'.split()
 ret=pd.DataFrame(matches,columns=names)
 flipped=ret[[names[i] for i in [1,0,3,2,5,4,6,7]]].copy();flipped.columns=names
 out=q[['source_id1','source_id2']].merge(pd.concat([ret,flipped]),on=['source_id1','source_id2'],how='inner')
 out['changed']=(out.source_id1!=out.dr3_id1)|(out.source_id2!=out.dr3_id2)
 return out
