from swcheck import *
from paperstyle import *
def panel(ax,i,k):
 d=prepare(i)
 m=model(i,k);t=d.t.to_numpy()
 phi=phase(m,t)
 p=(phi-m.derived_primary_ecl_phase+.17)%1-.17
 source=[d.a.to_numpy(),d.b.to_numpy()]
 x=source[k-1];o=source[2-k];y=d.norm.to_numpy()
 # Robust fits with one intercept per camera / year. For display, leave within-night variability intact.
 X=np.c_[x,o,pd.get_dummies(d.cam,dtype=float).to_numpy()]
 b=least_squares(lambda v:X@v-y,np.linalg.lstsq(X,y,rcond=None)[0],loss='soft_l1',f_scale=.025 if i==86 else .08).x
 delta=100*(y-X[:,1:]@b[1:])
 hed=('ES 1056' if i==86 else 'TIC 89062612 field')+'   ·   '+('A' if k==1 else 'B')
 style(ax,hed+'   /   '+f'{1/m.frequency:.4f} days','Orbital phase from the deeper minimum','Flux change (%)')
 col=teal if k==1 else orange
 u=np.linspace(-.17,.83,1000)
 curve=100*b[0]*(10**(-.4*shape(m,u+m.derived_primary_ecl_phase))-1)
 edges=np.linspace(-.17,.83,51 if i==86 else 34)
 bins=np.digitize(p,edges)
 val=[]
 for j in np.unique(bins):
  h=bins==j
  if h.sum()<10:continue
  # The graph uses the middle half of nightly medians within each phase bin.
  nights=pd.Series(delta[h]).groupby(d.night.to_numpy()[h]).median()
  if len(nights)<5:continue
  q=np.quantile(nights,[.25,.5,.75])
  val.append([np.mean(p[h]),q[1],q[1]-q[0],q[2]-q[1]])
 a=np.array(val)
 ax.axhline(0,color=line,lw=.6)
 ax.plot(u,curve,color=col,lw=2.3,zorder=3)
 ax.errorbar(a[:,0],a[:,1],yerr=a[:,2:].T,fmt='o',ms=4.2,mec='white',mew=.55,c=ink,ecolor='#a9b8c5',elinewidth=1.2)
 ax.set_xlim(-.17,.83)
 ax.set_xticks(np.arange(-.1,.81,.2))
 if i==86:ax.set_ylim(-12,5)
 else:ax.set_ylim(-12,10)
def main():
 fig=make('Do the eclipse patterns persist in older data?', 'Each aperture contains two sources. Here the fitted variation from the other star has been subtracted.',header='07   /   SuperWASP DR1    ·    2004–2008')
 gs=fig.add_gridspec(2,2,left=.092,right=.965,top=.778,bottom=.132,hspace=.61,wspace=.265)
 for row,i in enumerate([86,105]):
  for col,k in enumerate([1,2]):panel(fig.add_subplot(gs[row,col]),i,k)
 save(fig,'wasp','Dots show median changes across nights. Bars span the middle half of nights. Curves use the Gaia periods and phases with amplitudes fitted to SuperWASP.')
if __name__=='__main__':main()
