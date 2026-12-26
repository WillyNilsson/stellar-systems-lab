"""Measure the two trace positions and extract relative count rates from the L2 WFI14 exposure."""
from romanchor import *
from scipy.optimize import curve_fit
from scipy.special import erf
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import interp1d
def dispersion():
 d=pd.read_csv(P/'disp.ecsv',comment='#')
 w=d.p_mean_lam.to_numpy();r=d.p_dispersion.to_numpy()
 edge=pd.read_csv(P/'edges.ecsv',comment='#').query('SCA==14').iloc[0]
 f=interp1d(w,cumulative_trapezoid(1/r,w,initial=0),fill_value='extrapolate')
 q=(f(w)-f(edge.Prism_blue))/(f(edge.Prism_red)-f(edge.Prism_blue))
 return interp1d(q,w,fill_value='extrapolate')
def findedge(y,z,k,low):
 m=abs(y-k)<10.5
 sig=1 if low else -1
 def step(t,h,grad,c,w,u):
  return u+(h+grad*(t-c))*.5*(1+erf(sig*(t-c)/w))
 b,_=curve_fit(step,y[m],z[m],p0=[max(z[m]),0,k,2,0],bounds=([1,-15,k-6,.3,-25],[750,15,k+6,7,25]))
 return b[2]
def extract(tag,sid,anchor):
 mf=positions('f158').loc[sid];mp=positions().loc[sid]
 ax=mp.x+grid(mp.x,mp.y)@anchor
 u,v=round(mf.x),round(mf.y)
 d=np.load(P/'cut_f158.npz');j=v-3570
 cut=d['data'][j-6:j+7,u-6:u+7]
 a,b=np.unravel_index(np.nanargmax(cut),cut.shape)
 xstar,ystar=u+b-6,v+a-6
 # The direct images have a partly saturated core. Their peak positions are a location check only.
 ph=np.load(P/'cut_prism.npz')
 ys=np.arange(round(mp.y)-120,round(mp.y)+138)
 xs=np.arange(round(ax)-31,round(ax)+32)
 frame,err,dq=[ph[k][np.ix_(ys-3570,xs)].astype(float if k!='dq' else np.uint32) for k in ['data','err','dq']]
 ok=np.isfinite(frame)&np.isfinite(err)&((dq&3)==0)
 base=ys-mp.y
 x0=np.zeros_like(base)+ax
 for it in range(3):
  dx=xs[None,:]-x0[:,None]
  bg=np.nanmedian(np.where((abs(dx)>17)&ok,frame,np.nan),axis=1)
  wt=np.where((abs(dx)<6)&ok,np.maximum(frame-bg[:,None],0),0)
  centroid=(wt@xs)/np.maximum(.001,wt.sum(axis=1))
  sel=(base>-73)&(base<92)&(wt.sum(axis=1)>30)&(abs(centroid-x0)<3)
  coef=np.polyfit(base[sel]/100.,centroid[sel],2)
  x0=np.polyval(coef,base/100.)
 dx=xs[None,:]-x0[:,None]
 bg=np.nanmedian(np.where(ok&(abs(dx)>16)&(abs(dx)<27),frame,np.nan),axis=1)
 bgerr=1.48*np.nanmedian(np.where(ok&(abs(dx)>16)&(abs(dx)<27),abs(frame-bg[:,None]),np.nan),axis=1)/np.sqrt(20)
 clean=np.where(ok,frame-bg[:,None],0.)
 out=pd.DataFrame({'y':ys,'x':x0,'bg':bg})
 for r in [4,7,11]:
  w=np.clip(r+.5-abs(dx),0,1)
  out['net'+str(r)]=np.sum(w*clean,axis=1)
  if r==7:
   out['uncorr_err']=np.sqrt(np.sum((w*np.where(ok,err,0.))**2,axis=1)+(2*r*bgerr)**2)
   out['bad_core']=np.sum((~ok)&(abs(dx)<3),axis=1)
   out['jump_core']=np.sum(((dq&4)>0)&(abs(dx)<3),axis=1)
   out['bad_ap']=np.sum((~ok)&(abs(dx)<7),axis=1)
   out['sat_core']=np.sum(((dq&2)>0)&(abs(dx)<3),axis=1)
 lo=findedge(ys,out.net7.to_numpy(),mp.y-85,True)
 hi=findedge(ys,out.net7.to_numpy(),mp.y+104,False)
 q=(hi-ys)/(hi-lo)
 out['nm_approx']=dispersion()(q)
 out['inband']=((q>=0)&(q<=1))
 out.to_csv(P/f'trace_{tag}.csv',index=False)
 use=out[out.inband]
 print(tag,'predicted x,y (WCS) direct',np.round([mf.x,mf.y],3),'direct peak',xstar,ystar,'WCS prism',np.round([mp.x,mp.y],3))
 print(' predicted + fitted trace x and offset',np.round([ax,coef[2],coef[2]-ax],3),'ends',np.round([lo,hi],3),'length',round(hi-lo,2))
 print(' median count / err',round(np.nanmedian(use.net7/use.uncorr_err),2),'bad rows',sum(use.bad_core>0),'saturated',sum(use.sat_core>0),'jump-tagged core rows',sum(use.jump_core>0),'of',len(use))
 return [tag,sid,mf.x,mf.y,xstar,ystar,mp.x,mp.y,ax,coef[2],lo,hi,coef[0],coef[1],coef[2]-ax]
def main():
 anchors=pd.read_csv(P/'anchors.csv')
 use=anchors[anchors.selected]
 X=grid(use.x.to_numpy(),use.y.to_numpy())
 b=least_squares(lambda p:X@p-use.delta_x.to_numpy(),np.linalg.lstsq(X,use.delta_x.to_numpy(),rcond=None)[0],loss='soft_l1',f_scale=1.).x
 print(len(use),'candidates for field calibration, within 1 3 & 10 px LOO',*[sum(abs(use.cv_delta_error)<=w) for w in [1,3,10]])
 rows=[extract(s,sid,b) for s,sid in zip('AB',IDS)]
 pd.DataFrame(rows,columns='label source_id x_direct y_direct x_peak y_peak x_wcs y_wcs expected_x trace_x low_y high_y curvature tilt error'.split()).to_csv(P/'tracepos.csv',index=False)
if __name__=='__main__':main()
