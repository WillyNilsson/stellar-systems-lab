"""Empirical velocities from individual detector frames. Never use eclipse predictions in the spectral fit."""
from gesdouble import *
from scipy.ndimage import median_filter,maximum_filter1d
def extract(o,side,sky=True):
 data=pd.read_csv(f'eso/views{o}.csv')
 w=data.nm.to_numpy(); y=data['y_'+side].to_numpy()
 s=np.median(abs(np.diff(y)))/.954
 continuum=median_filter(y,size=151,mode='nearest')
 clipped=np.clip(y,continuum-6*s,continuum+6*s)
 low=gaussian_filter1d(clipped,54)
 yy=clipped/low-1
 ok=(y>0)&(abs(y-continuum)<6*s)
 # Reject intervals of strong background lines using the difference between archive reductions.
 g,gy,ge=spectrum('HR'+o)
 ok&=(w>g.min()+.2)&(w<g.max()-.2)
 if sky:
  with fits.open(f'eso/archive{o}.fits') as h:
   u,v=[np.array(h[1].data[k][0],float) for k in ['WAVE','FLUX_REDUCED']]
  yr=np.interp(w,u,v);yg=np.interp(w,g,gy)
  def relative(y):
   smooth=median_filter(y,size=151,mode='nearest')
   return y/np.maximum(np.abs(smooth),1)-1
  diff=relative(yr)-relative(yg)
  thresh=.06 if o=='21' else .17
  ok&=maximum_filter1d(np.abs(diff),size=9)<thresh
 yy=yy-gaussian_filter1d(yy,(190/C)*np.median(w)/np.median(np.diff(w)))
 return w,yy,s/np.maximum(low,1.),ok
def run():
 rows=[]
 for o in ['10','21']:
  for side in ['a','b']:
   for sky in [True,False]:
    data=extract(o,side,sky)
    for j in range(5):
     for line in fit('HR'+o,j,data=data):rows.append([side,sky,*line])
   print(o,side,flush=True)
 a=pd.DataFrame(rows,columns='side mask_sky band target reference train n_profiles width v_1 v_2 a_1 a_2 train_rms test_rms test_r'.split())
 a.to_csv('eso/individual.csv',index=False)
 x=a[(a.train=='all')&(a.n_profiles==2)].copy()
 x['delta']=x.v_2-x.v_1
 print(x.groupby(['band','side','mask_sky']).agg({'v_1':['min','median','max'],'v_2':['min','median','max'],'delta':['median'],'test_r':'median'}).round(2).to_string())
 print(x[(x.mask_sky)&(x.reference==0)].round(3).to_string(index=False))
if __name__=='__main__':run()
