from tracecal import *
from gescc import spectrum,normalized
from astropy.coordinates import SkyCoord,EarthLocation
from astropy.time import Time
from astropy.utils import iers
from astropy import units as u
from epochs import phase,model,frac
iers.conf.auto_download=False
def sine(mid):
 m=model(105,1)
 t0=Time(mid,format='mjd',scale='utc',location=EarthLocation.from_geodetic(-70.404*u.deg,-24.627*u.deg,2635*u.m))
 star=SkyCoord(54.576875*u.deg,-27.3759167*u.deg)
 t=t0.tcb.jd-2455197.5+t0.light_travel_time(star).to_value(u.day)
 x=frac(phase(m,t)-m.derived_primary_ecl_phase)
 return x,np.sin(x*2*np.pi)*np.sinc(m.frequency*1500/86400)
def archive_alignment(order):
 v,a,e,q,n=archive(order)
 ok=np.isfinite(a)&(a>0)
 w,z,s=spectrum('HR'+order)
 y=high(a[ok]);x=high(z)
 shift=np.arange(-145.,145.01,.5)
 ratios=[]
 for j in np.array_split(np.flatnonzero((w>v[ok].min()+.7)&(w<v[ok].max()-.7)),8):
  score=np.array([np.corrcoef(x[j],np.interp(w[j]*(1.+r/C),v[ok],y))[0,1] for r in shift])
  ratios.append([shift[score.argmax()],score.max()])
 return np.array(ratios)
def run():
 for o in ['10','21']:
  print(o,'GES to archive alignment',archive_alignment(o).T.round(2),flush=True)
  xx,co,cc=solve(o,False)
  save=[xx]
  for side in ['a','b']:
   y,xp,mid=detect(side+o)
   print(side,o,'phase',mid,sine(mid), 'flux',np.percentile(y,[5,50,95]))
   save+=[y,xp]
  np.savetxt(f'eso/views{o}.csv',np.column_stack(save),header='nm,y_a,pix_a,y_b,pix_b',comments='',delimiter=',')
if __name__=='__main__':run()
