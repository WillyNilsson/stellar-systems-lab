from etv import *
def select(df):
 return df[(df.snr>4)&(df.err<240)&(df.width>.46)&(df.width<1.68)]
def fixed(y,t,d,train,amp=0,deg=1):
 t=(t-t.mean())/1000
 X=np.vander(t,deg+1,increasing=True)
 co=np.linalg.lstsq(X[train],(y-d*amp)[train],rcond=None)[0]
 return X@co+amp*d,co
def evalset(f):
 a=f.groupby('sector').agg(day=('day','mean'),cycle=('cycle','mean'),OC=('OC','median'),n=('OC','size'),scatter=('OC','std'),delay=('delay','mean'))
 sec=a.index.values
 t=a.day.values;y=a.OC.values;D=a.delay.values
 all=np.ones(len(t),dtype=bool)
 a['season']=np.searchsorted([25,50,80],sec)
 for method,amp,deg in [('linear',0,1),('quadratic',0,2),('positive',1,1),('negative',-1,1)]:
  est,co=fixed(y,t,D,all,amp,deg)
  a[method]=est
  a[method+'_cv']=np.nan
  for s in np.unique(a.season):
   test=a.season.values==s
   a.loc[test,method+'_cv']=fixed(y,t,D,~test,amp,deg)[0][test]
 a['cvsign']=np.nan
 for s in np.unique(a.season):
  test=a.season.values==s
  def cost(r):return np.sum((fixed(y,t,D,~test,r)[0]-y)[~test]**2)
  sign=min([1,-1],key=cost)
  a.loc[test,'cvsign']=sign
 a['zero_line']=a.OC-a.linear
 a['pred_line']=D-fixed(D,t,D,all)[0]
 return a
def metrics(a):
 r={}
 for col in ['linear','quadratic','positive','negative','linear_cv','quadratic_cv','positive_cv','negative_cv']:
  r[col]=np.mean((a.OC-a[col])**2)**.5
 r['ratio']=a.zero_line@a.pred_line/(a.pred_line@a.pred_line)
 r['sign_consistent']=min(a.cvsign)
 return r
if __name__=='__main__':
 d=pd.read_csv('etv.csv')
 X=[d]
 if Path('alternative.csv').exists():X.append(pd.read_csv('alternative.csv'))
 d=select(pd.concat(X));All=[];sub=[]
 for (mode,typ),f in d[d.i==96].groupby(['mode','typ']):
  a=evalset(f)
  sub.append(dict(mode=mode,typ=typ,n=len(f),**metrics(a)))
  a['mode']=mode;a['typ']=typ
  All.append(a.reset_index())
 q=pd.concat(All)
 q.to_csv('seasons.csv',index=False)
 r=pd.DataFrame(sub)
 r.to_csv('timing.csv',index=False)
 print(r.round(1).to_string(index=False))
