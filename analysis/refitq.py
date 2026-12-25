from reorbit import *
def scan(data):
 a=Fit(data,.08);pp,s,seeds=a.coarse()
 def fit_by(p):return min([a.opt([p,.28,ph]) for ph in [0,-2.,2.,-3.,3.]],key=lambda o:o.cost)
 fits=[fit_by(p) for _,p in seeds[:5]]
 best=min(fits,key=lambda o:o.cost)
 return a,best.x,seeds[:3]
def analyse(tag):
 data=visits('q/'+tag+'.csv')
 a,q,seeds=scan(data)
 print(tag,'seeds',np.round(np.array(seeds),2),flush=True)
 row=params(a,q)
 print('q',q,'params',row.round(5),flush=True)
 days=np.floor((data[0]-data[0][0])/2)
 loo=[]
 for g in np.unique(days):
  aa=Fit(data[:,days!=g],.08)
  loo.append(params(aa,aa.opt(q).x))
 print('block',len(loo),'min,max',np.min(loo,axis=0).round(3),np.max(loo,axis=0).round(3))
 cut=int(.75*data.shape[1])
 train,tq,_=scan(data[:,:cut]);test=Fit(data[:,cut:],.08)
 print('training fit',cut,params(train,tq).round(3))
 def rms(b,c,t):
  return np.mean((c.design(t)@b.solve(t)[1]-c.y)**2)**.5
 tests=[rms(a,a,None),rms(a,a,q),rms(train,test,None),rms(train,test,tq)]
 print('full, test',len(test.t),np.round(tests,4),flush=True)
 np.savetxt('q/revisit'+tag+'.csv',np.c_[a.t,a.y,a.s,a.design()@a.solve()[1],a.design(q)@a.solve(q)[1]],header='day_from_J2017_5,alongscan_mas,error_mas,single_model_mas,orbit_mas',delimiter=',',comments='')
 return [tag,len(a.t),*row,len(loo),np.min(loo,axis=0)[0],np.max(loo,axis=0)[0],cut,tq[0],*tests]
if __name__=='__main__':
 import sys
 out=[analyse(tag) for tag in (sys.argv[1:] or ['96_1','86_2','201_1','96_2','86_1','201_2'])]
 pd.DataFrame(out,columns='tag nvisits P e plx pmra pmdec alpha f chi2 nblocks Pmin Pmax cut Ptrain lin orbit lintest orbtest'.split()).to_csv('refits.csv',index=False)
