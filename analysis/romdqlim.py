"""Flagged-core diagnostic. A wings-only trace provides a check on the identifications, not flux calibration."""
from romantrace import *
def main():
 p=np.load(P/'cut_prism.npz')
 for label in 'AB':
  t=pd.read_csv(P/f'trace_{label}.csv')
  j=t.y.to_numpy()-3570
  dx=np.arange(460)[None,:]-t.x.to_numpy()[:,None]
  q=p['dq'][j,:]
  z=p['data'][j,:]-t.bg.to_numpy()[:,None]
  mask=(abs(dx)>4)&(abs(dx)<10)&((q&7)==0)&np.isfinite(z)
  # Summing only unflagged wings of each row avoids using the flagged core. No correction for lost area.
  v=np.where(mask,z,0).sum(axis=1)
  lo=t.inband&(t.bad_core==0)
  mid=t.nm_approx.between(835,1700)&lo
  ref=t.net7.to_numpy()
  side=np.arange(len(t));out=(side<20)|(side>len(t)-15)
  print(label,'unflagged wing median in and outside band, correlation with full 835-1700',np.round([np.median(v[mid]),np.median(v[out]),np.corrcoef(v[mid],ref[mid])[0,1]],3))
  print('intervals with core flagged JUMP_DET',int((t.jump_core[t.inband]>0).sum()),'of',int(t.inband.sum()))
  a=pd.DataFrame({'y':t.y,'wing_rate':v,'n_wing':mask.sum(axis=1),'use':lo,'wavelength_nm':t.nm_approx})
  a.to_csv(P/f'wing_{label}.csv',index=False)
 r=pd.read_csv(P/'ratio.csv')
 print('maximum relative spread between aperture medians',round(float((r.groupby('lo').ratio.agg(lambda x:np.ptp(x)/np.median(x))).max()),5))
if __name__=='__main__':main()
