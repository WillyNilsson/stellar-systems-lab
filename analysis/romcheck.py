"""Test the direction of dispersion using existing optical data, and stability to aperture choice."""
from romantrace import *
from scipy.ndimage import gaussian_filter1d
def spectrum(tag,reverse=False,rad=7):
 t=pd.read_csv(P/f'trace_{tag}.csv')
 ab=pd.read_csv(P/'tracepos.csv').set_index('label').loc[tag]
 t=t[t.inband&(t.bad_core==0)].copy()
 s=(ab.high_y-t.y.to_numpy())/(ab.high_y-ab.low_y)
 t['w']=dispersion()(1.-s if reverse else s)
 t=t.sort_values('w')
 a=pd.read_csv(P/'area.ecsv',comment='#',skipinitialspace=True)
 d=pd.read_csv(P/'disp.ecsv',comment='#')
 w=t.w.to_numpy()
 area=np.interp(w,a.Wave*1000,a.Prism)
 step=np.interp(w,d.p_mean_lam,d.p_dispersion)
 t['shape']=t[f'net{rad}']/(step*w*np.maximum(area,.0001))
 return t
def refs(k):
 g=pd.read_csv('xp/'+IDS[k]+'.csv')
 out=[('Gaia',g.nm.to_numpy(),g.F_lambda_W_m2_nm.to_numpy())]
 if k==1:
  u=pd.read_csv('ex/desi_c1b.csv')
  v=u[(u.program=='bright')&(u.band=='Z')&(u['mask']==0)&(u.ivar>0)]
  out.append(('DESI',v.angstrom_vac.to_numpy()/10,v.flux.to_numpy()))
 return out
def compare(z,w,sigma=6):
 x,y=z
 return np.array([np.average(y,weights=np.exp(-.5*((x-v)/sigma)**2)) for v in w])
def main():
 rows=[]
 for k,tag in enumerate('AB'):
  for rad in [4,7,11]:
   for rev in [False,True]:
    t=spectrum(tag,rev,rad)
    for name,x,y in refs(k):
     lo,hi=(805,965) if name=='DESI' else (805,985)
     z=t[t.w.between(lo,hi)]
     w=z.w.to_numpy();r=z['shape'].to_numpy()
     ref=compare((x,y),w)
     pos=r/ref
     scale=np.median(pos)
     a=np.median(abs(pos/scale-1))
     b=np.sqrt(np.mean((pos/scale-1)**2))
     rows.append([tag,rad,rev,name,len(z),a,b,np.corrcoef(ref,r)[0,1]])
 tab=pd.DataFrame(rows,columns='star radius reversed reference n median_frac rms_frac r'.split())
 tab.to_csv(P/'shapes.csv',index=False)
 print(tab[tab.radius==7].round(4).to_string(index=False))
 rows=[]
 for rad in [4,7,11]:
  a,b=[spectrum(v,False,rad) for v in 'AB']
  for lo,hi in [(805,870),(870,930),(930,975),(1000,1100),(1100,1200),(1200,1300),(1300,1400),(1400,1500),(1500,1600),(1600,1700),(1700,1760)]:
   x=a[a.w.between(lo,hi)]
   rate=x['shape'].to_numpy()/np.interp(x.w,b.w,b['shape'])
   rows.append([rad,lo,hi,len(x),np.median(rate),np.std(rate)])
 tab=pd.DataFrame(rows,columns='radius lo hi n ratio scatter'.split())
 tab.to_csv(P/'ratio.csv',index=False)
 print(tab.pivot(index='lo',columns='radius',values='ratio').round(3).to_string())
if __name__=='__main__':main()
