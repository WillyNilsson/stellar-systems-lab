"""Crossmatch both coordinates to their DR3 epoch and quantify sensitivity to proper-motion changes."""
from epochs import *
def read(i):
 lines=[s.split('\t') for s in Path(f'cand/g3astro{i}').read_text(errors='replace').splitlines() if not s.startswith('#') and s.strip()]
 cols=lines[0]
 rows=[{name:s.strip() for name,s in zip(cols,x)} for x in lines[3:] if len(x)==len(cols) and x[5].strip().isdigit()]
 w=pd.DataFrame(rows)
 for c in ('RA_ICRS','DE_ICRS','Plx','e_Plx','pmRA','pmDE','e_pmRA','e_pmDE'):w[c]=pd.to_numeric(w[c],errors='coerce')
 z=pd.read_csv(f'cand/sky{i}',dtype={'source_id':str}).set_index('source_id')
 out=[]
 for k in (1,2):
  key=ta.at[i,'id'+str(k)];x=z.loc[key];a=np.cos(np.deg2rad(x.dec))
  dist=np.hypot((w.RA_ICRS-x.ra)*3600*a+x.pmra*.0015,(w.DE_ICRS-x.dec)*3600+x.pmdec*.0015)
  v=w.loc[dist.idxmin()]
  assert dist.min()<.25
  t=Path(f'cand/tic{i}')
  lines=[s.split('\t') for s in t.read_text(errors='replace').splitlines() if not s.startswith('#') and s.strip()]
  alt=[]
  for r in lines:
   if len(r)<5 or not r[0].strip().isdigit():continue
   sep=np.hypot((float(r[1])-x.ra)*3600*a+x.pmra*.0175,(float(r[2])-x.dec)*3600+x.pmdec*.0175)
   if sep<.7:alt.append((sep,r[0].strip()))
  alt.sort()
  out.append([i,k,key,v.Source,dist.min(),','.join(s for _,s in alt),v.Plx,v.e_Plx,v.pmRA,v.pmDE,v.e_pmRA,v.e_pmDE,x.parallax,x.parallax_error,x.pmra,x.pmdec,x.pmra_error,x.pmdec_error])
 return out
def main():
 rows=[]
 for i in [105,200,210,212]:
  rows+=read(i)
 a=pd.DataFrame(rows,columns=['i','k','dr4','dr3','residual_arcsec','nearby_tic']+[k+'_'+v for v in ['dr3','dr4'] for k in 'plx eplx pmra pmdec epmra epmdec'.split()])
 a.to_csv('names.csv',index=False)
 print(a.iloc[:,:6].round(5).to_string(index=False))
 rows=[]
 for i,s in a.groupby('i'):
  for tag in ['dr3','dr4']:
   col=lambda k:s[k+'_'+tag].to_numpy()
   delta=lambda k:np.diff(col(k))[0]
   err=lambda k:np.linalg.norm(col('e'+k))
   p=col('plx').mean();ds=abs(delta('plx'))/err('plx')
   v=4.74047*np.hypot(delta('pmra'),delta('pmdec'))/p
   e=4.74047*np.hypot(err('pmra'),err('pmdec'))/p
   au=ta.at[i,'arcsec']*1000/p
   rows.append([i,tag,p,ds,au,v,e,v*v*au/42.121**2])
 d=pd.DataFrame(rows,columns='i release avg_plx sigma_plx AU v_proj err_vector min_mass'.split())
 d.to_csv('releases.csv',index=False)
 print(d.round(4).to_string(index=False))
if __name__=='__main__':main()
