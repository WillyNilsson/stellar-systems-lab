from evaltiming import *
def offsets(i,t,ph):
 r=orbit(i);e=r.eccentricity;M=2*np.pi*((t-2739.375-r.t_periastron)/r.period+ph)
 E=M.copy()
 for _ in range(13):E-=(E-e*np.sin(E)-M)/(1-e*np.cos(E))
 w=np.deg2rad(r.arg_periastron)
 return r.semi_major_axis/r.parallax*499.0048*np.sin(np.deg2rad(r.inclination))*(np.sin(w)*(np.cos(E)-e)+np.cos(w)*np.sqrt(1-e*e)*np.sin(E))
def curve(d):
 f=d.groupby('sector').agg(day=('day','mean'),cycle=('cycle','mean'),OC=('OC','median'),n=('OC','size'),scatter=('OC','std'),delay=('delay','mean'))
 ph=np.linspace(-.5,.5,2001);T=f.day.values;y=f.OC.values
 D=np.stack([offsets(96,g.day.to_numpy()[:,None],ph[None,:]).mean(axis=0) for z,g in d.groupby('sector')])
 assert np.allclose(D[:,1000],f.delay.to_numpy())
 H=np.c_[np.ones(len(T)),(T-T.mean())/1000]
 def rms(a):return np.mean(a*a,axis=0)**.5
 def pred(A):return H@np.linalg.lstsq(H,A,rcond=None)[0]
 y0=y-pred(y);D0=D-pred(D)
 a=rms(y0[:,None]-D0);b=rms(y0[:,None]+D0)
 A=D0[:,1000];B=np.c_[H,A];q=np.linalg.lstsq(B,y,rcond=None)[0]
 print('offset fixed plus, fixed minus, best plus, fraction plus better, scale, scaled RMS',np.round([a[1000],b[1000],ph[a.argmin()],np.mean(a<=a[1000]),q[-1],rms(y-B@q)],4))
 return pd.DataFrame(dict(phase=ph,plus=a,minus=b))
if __name__=='__main__':
 d=select(pd.read_csv('etv.csv'));T=[]
 for typ in ['primary','secondary']:
  z=d[(d['mode']=='ap')&(d.i==96)&(d.typ==typ)];B=curve(z);B['typ']=typ;T.append(B)
 pd.concat(T).to_csv('phasecheck.csv',index=False)
