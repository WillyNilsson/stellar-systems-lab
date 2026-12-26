from tracks import *
from scipy.optimize import brentq
targets=[[1406625501955834368,1406625536315572608],[5540535956775983488,5540536472172023040]]
def vmodel(r,t):
 e=r.eccentricity;M=2*np.pi*(t-2739.375-r.t_periastron)/r.period
 E=M.copy()
 for _ in range(20):E-=(E-e*np.sin(E)-M)/(1-e*np.cos(E))
 w=np.deg2rad(r.arg_periastron)
 alpha=r.semi_major_axis/r.parallax
 return 2*np.pi*alpha*365.25/r.period*4.74047*np.sin(np.deg2rad(r.inclination))*(-np.sin(w)*np.sin(E)+np.cos(w)*np.sqrt(1-e*e)*np.cos(E))/(1-e*np.cos(E))
def spectra(d,sid):
 q=d[d.source_id==sid].sort_values('obs_time_rv')
 def arr(k):return np.array([np.fromstring(r[1:-1],sep=',') for r in q[k]])
 f=arr('flux');u=arr('flux_error')
 m=np.nanmedian(u,axis=1)
 mask=(u>0)&(u<3*m[:,None])&(abs(f-1)<np.maximum(1,m[:,None]*5))&(~q.is_contaminated.values[:,None])
 f[~mask]=np.nan
 return q.obs_time_rv.to_numpy(),f,u,m
def scan_rv(d,sid,r,s=23):
 t,f,u,m=spectra(d,sid)
 V0=vmodel(r,t)
 z,wt=scores(f,u,m,s=s,highpass=270.)
 gamma=np.arange(-400.,401.,2.)
 S=[]
 for sign in [0,-1,1]:
  P=np.stack([np.interp(gamma+sign*v,V,a) for v,a in zip(V0,z)])
  T=np.stack([np.interp(gamma+sign*v,V,a) for v,a in zip(V0,wt)])
  S.append(P/np.sqrt(T.sum(axis=0)))
 a=np.stack(S);y=a.sum(axis=1)
 rng=np.random.default_rng(864)
 N=rng.choice([-1.,1.],size=(4096,len(t)))
 null=(N@a.transpose(1,0,2).reshape(len(t),-1)).max(axis=1)
 print('spec',sid,len(t),'S/N',round(np.sum(m**-2)**.5,2),'peaks',gamma[y.argmax(axis=1)],y.max(axis=1).round(2),'null >= observed',sum(null>=y.max()))
 np.savetxt(f'q/v{sid}.csv',np.c_[gamma,y.T],delimiter=',',header='gamma,static,minus,plus',comments='')
def main():
 d=pd.read_csv('q/carbon_nr.csv').set_index('source_id')
 g=pd.read_csv('q/carbonG.csv').set_index('source_id')
 rows=[]
 for j,sids in enumerate(targets):
  s=g.loc[sids];p=s.parallax.mean();pm=np.hypot(*[np.diff(s[k].values)[0] for k in ['pmra','pmdec']]);sep=np.hypot(np.diff(s.ra)[0]*np.cos(np.deg2rad(s.dec.mean())),np.diff(s.dec)[0])*3600
  au=1000*sep/p;dv=4.74047*pm/p;ve=4.74047*np.sqrt((s.pmra_error**2+s.pmdec_error**2).sum())/p
  print('pair',j+1,'sep, AU, plx sig, v, v_uncert, vesc2',np.round([sep,au,abs(np.diff(s.parallax)[0])/np.linalg.norm(s.parallax_error),dv,ve,42.121*np.sqrt(2/au)],4))
  sp=pd.read_csv(f'q/carbon{j+1}spec.csv')
  for sid in sids:
   r=d.loc[sid]
   if r.ndim>1:r=r[r.solution_type=='Orbital'].iloc[0]
   alpha=r.semi_major_axis/r.parallax
   mf=alpha**3/(r.period/365.25)**2
   K=2*np.pi*4.74047*alpha*365.25/r.period*np.sin(np.deg2rad(r.inclination))/np.sqrt(1-r.eccentricity**2)
   mg=g.at[sid,'phot_g_mean_mag']+5*np.log10(r.parallax/100)
   print(sid,'alpha, f, K, MG',np.round([alpha,mf,K,mg],4))
   rows.append([j+1,sid,sep,au,dv,ve,r.period,r.period_error,alpha,mf,K,mg])
   if sid==targets[0][1]:
    mjd=pd.read_csv('ex/bright_EXP_FIBERMAP.csv').MJD.to_numpy();off=Time(mjd,format='mjd',scale='utc').tcb.jd-2455197.5
    vv=vmodel(r,off)
    print('DESI offsets',np.round(vv,2),'possible gamma',10.129+np.array([-1,1])*vv.mean())
   scan_rv(sp,sid,r)
 pd.DataFrame(rows,columns='pair source_id sep_arcsec proj_AU velocity velocity_uncertainty P Perr alpha_AU f K MG'.split()).to_csv('cphysics.csv',index=False)
if __name__=='__main__':main()
