"""Line splitting in four original VLT frames, with velocities estimated before testing phases."""
from motion105 import *
from singleges import extract
from gescc import normalized,rv,C
from scipy.ndimage import gaussian_filter1d
def curve(o,side,ref=0):
 w,y,s,keep=extract(o,side,True)
 keep[:100]=keep[-100:]=False
 if o=='21':
  for c0 in [849.802,854.209,866.214]:keep[abs(w-c0)<.83]=False
 keep&=abs(y)<max(.26,5*np.nanmedian(s[keep]))
 v,z,q,_=normalized(f'ref{ref}_HR'+o,190)
 zz=gaussian_filter1d(z,32/C*np.median(v)/np.median(np.diff(v)))
 x=np.arange(-250.,251.,2)
 c=[]
 for g in x:
  a=np.interp(w*(1.-(g-rv[ref])/C),v,zz)
  c.append(np.corrcoef(a[keep],y[keep])[0,1])
 return x,np.array(c)
def main():
 b,a,f=results()
 fig=make('Two sets of stellar lines move in opposite directions','TIC 89062612   •   ESO VLT / GIRAFFE   •   Four 25-minute exposures on 8 October 2012   •   Orbital period 7.84 hours','06   /   SPECTROSCOPY     •     A BINARY RESOLVED IN VELOCITY',8.4)
 gs=fig.add_gridspec(1,2,left=.090,right=.957,bottom=.307,top=.75,wspace=.31)
 ax=fig.add_subplot(gs[0,0]);vax=fig.add_subplot(gs[0,1])
 for j,r in b.iterrows():
  x,c=curve(r.band[2:],r.side)
  line=3-j+(c-c.mean())/np.ptp(c)*.72
  ax.plot(x,line,lw=1.5,color=ink)
  for v,col in [(r.v_1,teal),(r.v_2,orange)]:
   ax.scatter(v,np.interp(v,x,line),s=42,color=col,zorder=3,edgecolors='white',linewidths=.8)
 ax.set_xticks(np.arange(-200,201,100));ax.set_xlim(-252,252);ax.set_ylim(-.48,3.69)
 ax.set_yticks(range(4),['HR21 b','HR21 a','HR10 b','HR10 a'])
 style(ax,'Two peaks in each exposure','Heliocentric velocity (km/s)','')
 ax.tick_params(axis='y',length=0)
 xx=np.linspace(0,.5,301)
 for key,index,sign,col in [('v_1',1,-1,teal),('v_2',2,1,orange)]:
  vax.plot(xx,a[0]+sign*a[index]*np.sin(2*np.pi*xx),color=col,lw=1.65)
  for j,r in b.iterrows():
   u=f[(f.band==r.band)&(f.side==r.side)]
   vax.vlines(r.phase,u[key].min(),u[key].max(),color=col,alpha=.7,lw=1.5)
   vax.scatter(r.phase,r[key],color=col,s=42,edgecolors='white',linewidths=.8,zorder=3)
 vax.axhline(a[0],linestyle='--',color=gray,lw=.85)
 vax.set_xlim(0,.5);vax.set_xticks(np.arange(0,.51,.1))
 vax.set_ylim(-160,200)
 style(vax,'Motion follows the eclipse period','Orbital phase from primary minimum','Velocity (km/s)')
 for j,(label,val) in enumerate([('Own period','14 km/s'),('Constant separation','50 km/s'),('Neighbour’s period','98 km/s')]):
  left=.091+j*.297
  fig.text(left,.183,label,fontsize=9.6,color=gray)
  fig.text(left,.135,val,weight='bold',color=teal if j==0 else ink,fontsize=15.4)
 fig.text(.09,.084,'Prediction error in line separation, leaving out one exposure at a time. Smaller values indicate closer agreement.',fontsize=9,color=gray)
 save(fig,'ges105','The left panel shows scaled correlations with a cool comparison star. Dots show two-profile fits across five templates. The curves at right assume a circular orbit.')
if __name__=='__main__':main()
