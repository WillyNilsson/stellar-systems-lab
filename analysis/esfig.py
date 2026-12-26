from paperstyle import *
from rvorbit import eccfunc,velocity
from doubletest import sb2fit
def es():
 fig=make('ES 1056   /   Two binaries and a possible fifth star','The stars are 4.77 arcseconds apart. Their short orbits are clear in the spectra. The longer orbit needs a separate test.')
 gs=fig.add_gridspec(2,2,left=.088,right=.966,top=.779,bottom=.132,hspace=.61,wspace=.265)
 u=np.linspace(0,1,700)
 a=fig.add_subplot(gs[0,0]);style(a,'A     One velocity track every 0.711 days','Phase of the shorter orbit','Velocity (km/s)')
 t=pd.read_csv('rv/sb1_86.csv')
 mat=lambda q:np.c_[np.ones(len(q)),np.sin(2*np.pi*q),np.cos(2*np.pi*q)]
 co=np.linalg.lstsq(mat(t.phase),t.linear,rcond=None)[0]
 a.plot(u,mat(u)@co,color=teal,lw=2)
 a.errorbar(t.phase,t.rv,yerr=t.err,fmt='o',ms=4.8,capsize=1.6,color=teal,mec='white',mew=.7,elinewidth=.9)
 a.set_xlim(0,1);a.set_ylim(-100,90)
 a=fig.add_subplot(gs[0,1]);style(a,'B     Two tracks every 6.635 days','Phase since the deeper eclipse','Velocity (km/s)')
 b=pd.read_csv('rv/sb2_86.csv');db,par,g,beta=sb2fit()
 h,l,p0,K=par;sp=eccfunc(u-p0,h,l)*K
 for name,sgn,c in [('first',1,teal),('second',-1,orange)]:
  a.plot(u,g+sp*(sgn+beta)/2,color=c,lw=2)
  a.scatter(b.phase,b[name]-b.outer,s=28,color=c,edgecolor='white',linewidth=.7,zorder=3)
 a.set_ylim(-120,110);a.set_xlim(0,1)
 a=fig.add_subplot(gs[1,0]);style(a,'B     Predicting 19 other spectra','Phase since the deeper eclipse','Improvement in fit score')
 z=pd.read_csv('rv/linecheck86.csv');z=z[~z.training]
 a.axhline(0,color=gray,lw=1)
 for sel,nm,c,ma in [(z.pure,'No deblending',teal,'o'),(~z.pure,'Deblended',blue,'D')]:
  a.scatter(z.phase[sel],(z.permuted_median-z.chi)[sel],label=nm,s=35,color=c,marker=ma,edgecolor='white',linewidth=.75,zorder=3)
 a.set_xlim(0,1);a.set_ylim(bottom=-8);a.legend(loc='upper center',ncols=2)
 a=fig.add_subplot(gs[1,1]);style(a,'B     Motion of the pair over 1,121 days','Year of observation','Pair velocity (km/s)')
 d=pd.read_csv('rv/centres86.csv');r=pd.read_csv('rv/outer86.csv').iloc[0]
 grid=np.linspace(d.t.min()-45,d.t.max()+50,550)
 a.plot(2010+grid/365.25,r.gamma+velocity(86,grid),color=orange,lw=1.9,label='Gaia orbit, fixed scale')
 a.axhline(r.gamma,ls=':',color=gray,lw=1)
 for sel,c,ma in [(d.train,gray,'o'),(~d.train,teal,'o')]:
  a.scatter(2010+d.t[sel]/365.25,(d.velocity-d.sep*r.imbalance/2)[sel],color=c,s=28,marker=ma,edgecolor='white',linewidth=.7,zorder=3)
 a.set_ylim(-23,2);a.set_xlim(2014.45,2020.25);a.legend(loc='upper left')
 save(fig,'es1056','Gaia DR4 RVS and astrometry. Upper right removes the predicted long orbit. Lower left compares each spectrum with its median shuffled fit.\nLower right shows estimates from 12 training visits in grey and 19 other visits in teal. The full sample favours 0.67 times the predicted amplitude.')
if __name__=='__main__':es()
