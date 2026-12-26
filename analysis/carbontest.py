from refitq import *
def extrapolate(data,m,other=None):
 train=Fit(data[:,m],.08);test=Fit(data[:,~m],.08)
 T=train.t;U=test.t
 def polynomial(x,p):
  return np.column_stack([x.L]+[x.L[:,:2]*(x.t[:,None]/1000.)**k for k in range(2,p+1)])
 def calc(A,B):
  coef=np.linalg.lstsq(A/train.s[:,None],train.y/train.s,rcond=None)[0]
  r=((A@coef-train.y)/train.s)
  e=B@coef-test.y
  return np.sum(r*r),np.mean(e*e)**.5,np.median(abs(e))
 rs=[]
 for d in [1,2,3]:
  rs.append(calc(polynomial(train,d),polynomial(test,d)))
 a,q,_=scan(data[:,m])
 rs.append(calc(train.design(q),test.design(q)))
 return [m.sum(),(~m).sum(),q[0],q[1],*np.array(rs).T.ravel()]
def makeD(tag):
 return visits('q/'+tag+'.csv')
def compare(tag):
 data=makeD(tag);t=data[0];n=len(t);sets=[('last_quarter',np.arange(n)<int(.75*n)),('first_quarter',np.arange(n)>=int(.25*n)),('odd_days',(np.floor(t)%2==0))]
 # One observing year held out at a time
 year=np.floor(2017.5+t/365.25).astype(int)
 sets.extend([(str(j),year!=j) for j in np.unique(year) if (year==j).sum()>=3])
 rows=[]
 for name,m in sets:
  rs=extrapolate(data,m);print(tag,name,np.round(rs[:4],2),np.round(rs[8:12],3),flush=True)
  rows.append([tag,name,*rs])
 return rows
def shared(a1,a2):
 d,e=map(makeD,[a1,a2]);t=d[0];s=e[0];ind=np.argmin(abs(t[:,None]-s),axis=1);ok=abs(t-s[ind])<.001
 out=[]
 for x in [d,e]:
  a,q,_=scan(x);z=a.solve(q)[1]
  res=a.design(q)@z-a.y
  orb=a.design(q)[:,5:]@z[5:]
  base=a.design()@a.solve()[1]-a.y
  out.append([base,res,orb])
 print('shared',a1,a2,'N',int(ok.sum()),'correlations,linear-residual,orbit-residual,orbital part',np.round([np.corrcoef(u[ok],v[ind][ok])[0,1] for u,v in zip(*out)],3),flush=True)
 return [a1,a2,ok.sum(),*[np.corrcoef(u[ok],v[ind][ok])[0,1] for u,v in zip(*out)]]
def run():
 pairs=[['carbon1_1','carbon1_2'],['carbon2_1','carbon2_2'],['carbon3_1','carbon3_2']]
 out=[analyse(tag) for pair in pairs for tag in pair]
 pd.DataFrame(out,columns='tag nvisits P e plx pmra pmdec alpha f chi2 nblocks Pmin Pmax cut Ptrain lin orbit lintest orbtest'.split()).to_csv('carbonrefits.csv',index=False)
 A=[]
 for tag in ['carbon1_1','carbon1_2','carbon2_1','carbon2_2','86_2','96_1']:
  A+=compare(tag)
  pd.DataFrame(A,columns='tag split ntrain ntest Ptrain etrain lin_chi acc_chi jerk_chi orb_chi lin_rms acc_rms jerk_rms orb_rms lin_mad acc_mad jerk_mad orb_mad'.split()).to_csv('carbonsplits.csv',index=False)
 C=[shared(*a) for a in pairs+[['86_1','86_2'],['96_1','96_2']]]
 pd.DataFrame(C,columns='A B nshared r_single_res r_orbit_res r_motion'.split()).to_csv('shared.csv',index=False)
if __name__=='__main__':run()
