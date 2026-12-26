"""Cross-band and half-period prediction with DR4 eclipse shapes held fixed."""
from epochs import gc,model,phase,shape,pd,np,Path
out=Path('challenges')
def residual(y,t,shapes):
 g=np.cumsum(np.r_[False,np.diff(t)>2])
 r=[]
 for m in np.unique(g):
  a=g!=m
  X=np.column_stack([np.ones(len(t)),*shapes])
  b=np.linalg.lstsq(X[a],y[a],rcond=None)[0]
  r.extend((y[~a]-X[~a]@b).tolist())
 return np.sqrt(np.mean(np.square(r)))
rows=[]
for i in [200,204,208,215,219,221,95,203,86,96]:
 for k in [1,2]:
  d=gc(i,k)
  for band in ['g','bp','rp']:
   sel=d[(d[band+'_flux_over_error']>10)&np.isfinite(d[band+'_mag'])].sort_values(band+'_obs_time')
   t=sel[band+'_obs_time'].to_numpy();mag=sel[band+'_mag'].to_numpy()
   if len(t)<10:continue
   own=model(i,k);other=model(i,3-k)
   p=phase(own,t)
   fixed=shape(own,p);swap=shape(other,phase(other,t))
   even=(fixed+shape(own,p+.5))/2
   tests=[[],[swap],[fixed],[swap,even],[swap,fixed]]
   scores=[residual(mag,t,x) for x in tests]
   b=np.linalg.lstsq(np.c_[np.ones(len(t)),swap,fixed],mag,rcond=None)[0]
   rows.append([i,k,band,len(t),*scores,b[2],b[1]])
v=pd.DataFrame(rows,columns='i k band n constant swap own swap_half both own_scale swap_scale'.split())
v.to_csv(out/'colour.csv',index=False)
v['ratio']=v.both/v.swap
v['half_ratio']=v.both/v.swap_half
print(v.groupby(['i','k'])[['ratio','half_ratio','own_scale']].median().round(3))
