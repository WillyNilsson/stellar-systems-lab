"""Independent edge-transfer check using nearby field stamps, excluding the two targets."""
from romantrace import dispersion,grid,IDS
from scipy.optimize import least_squares
from pathlib import Path
import numpy as np,pandas as pd
out=Path('challenges')
def run():
 a=pd.read_csv('roman/anchors.csv',dtype={'source_id':str}).query('selected').copy()
 assert set(a.source_id).isdisjoint(IDS)
 # romanchor stores the integer row of peak gradients relative to the centre of each stamp.
 for k in ['low','high']:a[k]+=a.y.round()-a.y
 L=grid(a.x.to_numpy(),a.y.to_numpy())
 E=a[['low','high']].to_numpy()
 def fit(which):
  x=L[which];z=E[which]
  return np.stack([least_squares(lambda v:x@v-y,np.linalg.lstsq(x,y,rcond=None)[0],loss='soft_l1',f_scale=1.).x for y in z.T],axis=1)
 mask=np.arange(len(L))
 coeff=np.stack([fit(mask!=i) for i in mask]);beta=fit(mask>=0)
 err=np.einsum('ij,ijk->ik',L,coeff)-E
 a['loo_low'],a['loo_high']=err.T
 a.to_csv(out/'fieldcv.csv',index=False)
 print('control count, median abs, 90th pct, max',len(a),np.quantile(abs(err),[.5,.9,1],axis=0))
 pos=pd.read_csv('roman/tracepos.csv')
 fun=dispersion();rows=[]
 for t in pos.itertuples():
  x=grid(t.x_wcs,t.y_wcs)
  low,high=x@beta+t.y_wcs
  jack=np.std(x@coeff,axis=0)*np.sqrt(len(L)-1)
  print(t.label,'predicted minus fitted',low-t.low_y,high-t.high_y,'jackknife se',jack)
  for v in [850,950,1200,1550,1750]:
   q=np.linspace(0,1,10001);z=np.interp(v,fun(q),q)
   y=t.high_y-z*(t.high_y-t.low_y)
   est=fun((high-y)/(high-low))
   # Move the predicted ends together by the withheld residual pairs.
   wl=fun((high-err[:,1]-y)/(high-err[:,1]-low+err[:,0]))
   rows.append([t.label,v,y,low,high,t.low_y,t.high_y,*jack,est,*np.quantile(wl,[.1,.5,.9])])
 pd.DataFrame(rows,columns='label nominal_nm row field_low field_high fit_low fit_high jack_low jack_high field_nm empirical10 empirical50 empirical90'.split()).to_csv(out/'fieldtransfer.csv',index=False)
if __name__=='__main__':run()
