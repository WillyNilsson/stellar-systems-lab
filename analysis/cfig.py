from paperstyle import *
from scipy.ndimage import gaussian_filter1d
def carbon():
 fig=make('A carbon dwarf with a binary next door?','The spectra identify the visible stars. Repeated Gaia positions test whether each of them has a close companion.',header='02   /   TIC 219503670 + TIC 219503667')
 gs=fig.add_gridspec(2,2,left=.09,right=.965,top=.778,bottom=.132,hspace=.61,wspace=.265)
 for col,tag in enumerate(['carbon1_1','carbon1_2']):
  a=fig.add_subplot(gs[0,col]);c=[teal,orange][col]
  d=pd.read_csv(f'q/revisit{tag}.csv');r=pd.read_csv('carbonrefits.csv').set_index('tag').loc[tag]
  x=d.orbit_mas-d.single_model_mas;y=d.alongscan_mas-d.single_model_mas
  lim=max(abs(x).max(),abs(y).max())*1.14
  a.plot([-lim,lim],[-lim,lim],lw=1.2,color=gray,ls='--')
  a.scatter(x,y,s=23,facecolor=c,edgecolor='white',linewidth=.6,zorder=3)
  a.set(xlim=(-lim,lim),ylim=(-lim,lim))
  a.text(.045,.925,f'{len(x)} visits     {r.P:,.0f}-day fit',color=c,transform=a.transAxes,weight='bold',va='top',fontsize=9.4)
  style(a,['A     FAST-confirmed carbon star','B     Nearby cool dwarf'][col],'Predicted displacement (mas)','Observed displacement (mas)')
 a=fig.add_subplot(gs[1,0])
 for j,(s,c,title) in enumerate([(1406625501955834368,teal,'A  ·  carbon'),(1406625536315572608,orange,'B  ·  neighbour')]):
  w,f,e=np.loadtxt(f'xp/{s}.csv',delimiter=',',skiprows=1).T
  denom=np.median(f[(w>720)&(w<820)])
  a.plot(w,gaussian_filter1d(f,1.3)/denom,color=c,label=title,lw=1.65)
 a.set_xlim(410,980);a.set_ylim(0,1.55)
 a.legend(ncol=2,loc='upper right',handlelength=1.5)
 style(a,'A + B     Their Gaia spectra differ','Wavelength (nm)','Relative flux')
 a=fig.add_subplot(gs[1,1])
 d=pd.read_csv('ex/desi_c1b.csv')
 d=d[(d.program=='bright')&(d.ivar>0)&(d['mask']==0)]
 for j,band in enumerate(['B','R','Z']):
  x=d[d.band==band];m=(x.angstrom_vac>=[3800,5760,7540][j])&(x.angstrom_vac<[5760,7540,9700][j])
  a.plot(x.angstrom_vac[m]/10,gaussian_filter1d(x.flux[m],5),lw=1,color=orange)
 a.set_xlim(380,965);a.set_ylim(bottom=0);a.yaxis.set_major_locator(MaxNLocator(5))
 a.text(.045,.91,'3 exposures     +10.1 km/s',color=orange,transform=a.transAxes,weight='bold')
 style(a,'B     DESI records a cool stellar spectrum','Wavelength (nm)','Flux (10⁻¹⁷ erg s⁻¹ cm⁻² Å⁻¹)')
 save(fig,'carbon-pair','Upper panels use along-scan residuals after subtraction of a single-star fit. The diagonal marks agreement. The orbit fits reuse the Gaia data.\nLower panels show smoothed Gaia DR4 XP and DESI DR1 spectra. The FAST identification comes from Roulston et al. (2025), table 2.')
if __name__=='__main__':carbon()
