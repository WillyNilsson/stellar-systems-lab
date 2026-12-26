from epochs import *
def reg(x,y):
 y=y-y.mean()
 m=x-x.mean()
 if np.sum(m*m)<1e-8:return np.nan,np.nan
 return m@y/(m@m),m@y/np.sqrt((m@m)*(y@y))
def test(i,k,m=None):
 if m is None:m=model(i,k)
 d=zdata(i,k)
 if len(d)<3:return []
 out=[]
 for oid,x in d.groupby('oid'):
  if len(x)<20:continue
  # Only gross outliers are excised. Keep deep eclipses.
  x=x[abs(x.mag-x.mag.median())<2.8].copy()
  for train,g in x.groupby('train'):
   if len(g)<8:continue
   t=g.t.to_numpy();a=pred(m,t);b=pred(model(i,3-k),t)
   y=g.mag.to_numpy()
   amp,r=reg(a,y);amp2,r2=reg(b,y)
   dep=abs(frac(phase(m,t)-m.derived_primary_ecl_phase))
   sec=abs(frac(phase(m,t)-m.derived_secondary_ecl_phase))
   p=dep<m.derived_primary_ecl_duration*.3
   s=sec<m.derived_secondary_ecl_duration*.3
   baseline=(dep>m.derived_primary_ecl_duration*.55)&(~np.isfinite(sec)|(sec>m.derived_secondary_ecl_duration*.55))
   def depth(q):
    if not q.any() or not baseline.any():return np.nan
    return np.median(y[q])-np.median(y[baseline])
   out.append([i,k,oid,g.b.iloc[0],train,len(t),amp,r,r2,p.sum(),s.sum(),depth(p),depth(s),np.ptp(t),len(set(np.floor(g.mjd)))])
 return out
if __name__=='__main__':
 a=pd.DataFrame([row for i in sorted(set(int(Path(f).name.split('_')[0]) for f in glob.glob('Z/*.csv'))) for k in (1,2) for row in test(i,k)],columns='i k oid band train n amp r r_other nprim nsec D1 D2 days nights'.split())
 a.to_csv('ground.csv',index=False)
 print(a.sort_values('n',ascending=False).drop_duplicates(['i','k','train']).sort_values(['i','k','train']).drop(columns='oid days nights'.split()).round(3).to_string(index=False))
