"""Keplerian photocentre scale vs the contemporary mean dwarf sequence. Diagnostic only."""
from pathlib import Path
import numpy as np,pandas as pd,sys,hashlib
from scipy.optimize import brentq


def sequence(f):
 raw=Path(f).read_bytes()
 print('Stellar sequence SHA256',hashlib.sha256(raw).hexdigest())
 rows=[]
 for line in raw.decode(errors='replace').splitlines():
  r=line.split()
  if len(r)!=32 or not r[0].endswith('V') or r[0][0] not in 'FGKM':continue
  try:vals=[float(r[j].strip(':')) for j in (30,13,22)]
  except ValueError:continue
  rows.append(vals)
 a=np.array(sorted(rows))
 assert len(a)>25 and a[:,0].min()<.15 and a[:,0].max()>1.
 x,ind=np.unique(a[:,0],return_index=True)
 print('Interpolated mean sequence nodes',len(x),'mass range',x[0],x[-1])
 return x,a[ind,1],a[ind,2]

def test(f):
 M,G,K=sequence(f)
 # Test an equivalent amount of G light supplied by one ordinary dwarf or a group of similar dwarfs.
 # Allow uncertainty in both luminosity and primary mass. Use the measured integrated G flux.
 ids=['1406625501955834368','1406625536315572608']
 t=pd.read_csv('q/carbon_nr.csv',dtype={'source_id':str})
 t=t[t.solution_type=='Orbital'].set_index('source_id')
 g=pd.read_csv('q/carbonG.csv',dtype={'source_id':str}).set_index('source_id')
 m=pd.read_csv('q/carbon_sm.csv',dtype={'source_id':str}).set_index('source_id')
 phot=Path('q/carbon1tmass').read_text().splitlines()
 rows=[];grid=[];summary=[];other=[]
 for label,j,key in zip('AB',ids,['16245138+4504262','16245217+4504346']):
  magK=float(next(v for v in phot if key in v).split('\t')[15])
  r=t.loc[j];Gtot=g.loc[j].phot_g_mean_mag
  plx=r.parallax;P=r.period;alpha=r.semi_major_axis
  shift=5*np.log10(plx/1000)+5;MG=Gtot+shift;MK=magK+shift
  M1=m.loc[j].m1
  axis=alpha/plx
  massfn=axis**3/(P/365.25)**2
  print(label,'G,K,MG,MK,M1,a0AU,f,AMRF',np.round([Gtot,magK,MG,MK,M1,axis,massfn,(massfn/M1)**(1/3)],4))
  # Simultaneously move all 3 quoted errors by two sigma in the direction reducing f. This is a stress case only.
  down=((alpha-2*r.semi_major_axis_error)/(plx+2*r.parallax_error))**3/((P+2*r.period_error)/365.25)**2
  print('two-error corner f',round(down,4))
  for primary in np.unique([.35,.45,.55,M1,.7,.8,.9]):
   for beta in [0,.01,.05,.1,.2,.3,.4,.5]:
    def root(z):return (primary+z)**(1/3)*(z/(primary+z)-beta)-massfn**(1/3)
    mc=brentq(root,0.,20.)
    mag=MG-2.5*np.log10(max(beta,1e-10)) if beta else np.nan
    rows.append([label,primary,beta,mc,mag])
    if primary==M1 and beta in [0,.05,.1,.2]:print('  current primary / beta / required mass / MG2',np.round([primary,beta,mc,mag],4))
  # An unresolved sub-binary can have unequal masses. Test both parts explicitly.
  z=np.arange(.09,.901,.002)
  v1,v2=np.triu_indices(len(z));s=z[v1]+z[v2]
  c=10**(-.4*(np.interp(z,M,G)-MG))
  for dmag in [0,1,2]:
   b=(c[v1]+c[v2])*10**(-.4*dmag)
   for primary in np.unique([.35,.45,.55,M1,.7,.8,.9]):
    fv=(primary+s)*abs(s/(primary+s)-b)**3
    im=np.argmax(np.where(b<=.5,fv,-1.))
    other.append([label,primary,dmag,z[v1[im]],z[v2[im]],b[im],fv[im]])
  for count in [1,2,3]:
   q=np.linspace(max(.09,M[0]),1.2,4001)
   og=np.interp(q,M,G)
   for dmag in [0,1,2]:
    b=count*10**(-.4*(og+dmag-MG))
    # Retain cases in which the named primary supplies at least half the total G light.
    valid=b<=.5
    for primary in np.unique([.35,.45,.55,M1,.7,.8,.9]):
     mt=primary+count*q
     ff=mt*abs(count*q/mt-b)**3
     jmax=np.argmax(ff*valid)
     summary.append([label,count,dmag,primary,ff[jmax],q[jmax],b[jmax],massfn,down,MG,MK])
     if dmag==0 and primary==M1:
      print('  normal companions / max f / mass each / beta',np.round([count,ff[jmax],q[jmax],b[jmax]],4))
      for x,u,w in zip(q[valid][::20],b[valid][::20],ff[valid][::20]):grid.append([label,count,x,u,w])
 pd.DataFrame(other,columns='source m1 extra_dim_mag m2a m2b fraction_G max_f'.split()).to_csv('unresolved.csv',index=False)
 pd.DataFrame(rows,columns='source m1 beta required_m2 required_abs_G2'.split()).to_csv('masslight.csv',index=False)
 pd.DataFrame(summary,columns='source count extra_dim_mag m1 max_f mass_each fraction_G measured_f low_f MG MK'.split()).to_csv('maxlight.csv',index=False)
 pd.DataFrame(grid,columns='source count mass_each fraction_G f'.split()).to_csv('lightgrid.csv',index=False)
if __name__=='__main__':test(sys.argv[1] if len(sys.argv)>1 else 'ex/seq')
