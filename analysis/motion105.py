"""With raw velocities frozen, compare the light-curve prediction and the neighbouring period."""
from rawcheck import sine,Time,EarthLocation,SkyCoord,u,phase,model,frac
from paperstyle import *
from scipy.optimize import least_squares
def meta():
 # UTC midpoints from start times and exposure lengths, in Modified Julian Days.
 t=np.array([56208.24711661156,56208.26854067118,56208.33781400266,56208.35579035034])
 ph,s=sine(t)
 loc=EarthLocation.from_geodetic(-70.404*u.deg,-24.627*u.deg,2635*u.m)
 star=SkyCoord(54.576875*u.deg,-27.3759167*u.deg)
 t0=Time(t,format='mjd',scale='utc',location=loc)
 y=t0.tcb.jd-2455197.5+t0.light_travel_time(star).to_value(u.day)
 m=model(105,2)
 alt=abs(np.sin(2*np.pi*frac(phase(m,y)-m.derived_primary_ecl_phase)))*np.sinc(m.frequency*1500/86400)
 return t,ph,s,alt
def compare(z,s):
 sep=z[:,1]-z[:,0]
 D=np.r_[np.c_[np.ones(4),-s,s*0],np.c_[np.ones(4),0*s,s]]
 yy=np.r_[z[:,0],z[:,1]]
 par=np.linalg.lstsq(D,yy,rcond=None)[0]
 cv=[]
 for j in range(len(s)):
  sel=np.arange(4)!=j
  K=(s[sel]@sep[sel])/(s[sel]@s[sel])
  cv.append([sep[j]-s[j]*K,sep[j]-sep[sel].mean()])
 return [*par,par[1]+par[2],np.mean((D@par-yy)**2)**.5,*np.sqrt(np.mean(np.asarray(cv)**2,axis=0))]
def results():
 t,ph,s,alt=meta()
 d=pd.read_csv('eso/individual.csv')
 f=d[(d.n_profiles==2)&(d.train=='all')].copy()
 m=f[f.mask_sky].groupby(['band','side'])[['v_1','v_2']].median()
 b=m.reset_index();z=m.to_numpy();sep=z[:,1]-z[:,0]
 b['mjd_utc']=t;b['phase']=ph;b['sine']=s;b['separation']=sep
 a=compare(z,s)
 print('median template results',np.round(a,3))
 print('alternate',np.round(compare(z,alt),3))
 print('P',1/model(105,1).frequency,'mass_sum_sini_cubed',1.036149e-7*a[3]**3/model(105,1).frequency)
 b['prediction']=s*a[3]
 b.to_csv('eso/measurements.csv',index=False)
 print(b.round(3).to_string(index=False))
 rows=[]
 for sel,r in f.groupby(['reference','mask_sky']):
  x=r.sort_values(['band','side'])[['v_1','v_2']].to_numpy()
  rows.append([*sel,*compare(x,s)])
 cols='ref sky_filter gamma K_blue K_red K_sum rms cv_sep cv_constant'.split()
 p=pd.DataFrame(rows,columns=cols)
 p.to_csv('eso/velocity_models.csv',index=False)
 print(p.round(2).to_string(index=False))
 return b,a,f
if __name__=='__main__':results()
