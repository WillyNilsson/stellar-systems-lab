"""Show the individual detector traces and the relative count rate measured from each."""
from romcheck import spectrum
from paperstyle import *
def main():
 fig=make('Two separate infrared spectra in one exposure','Gaia positions identify the two stars. Other stars on the detector predict the horizontal offsets of their spectra.',header='08   /   Roman WFI14     ·     12 November 2026     ·     commissioning programme 1022',h=8.75)
 gs=fig.add_gridspec(2,2,left=.092,right=.965,top=.778,bottom=.133,hspace=.53,wspace=.16,height_ratios=[1.11,1])
 tab=pd.read_csv('roman/tracepos.csv')
 for col,key in enumerate(['f158','prism']):
  a=fig.add_subplot(gs[0,col]);p=np.load('roman/cut_'+key+'.npz');img=p['data']
  bg=np.nanmedian(img)
  a.imshow(np.arcsinh((img-bg)/(.16 if col==0 else .30)),origin='lower',extent=[-.5,img.shape[1]-.5,3569.5,len(img)+3569.5],vmin=-.3,vmax=6.9,cmap='magma',interpolation='nearest')
  a.set_xlim((12,370) if col==0 else (0,358));a.set_ylim(3780,4062)
  a.set_yticks([3800,3900,4000])
  a.set_title(['F158 direct image','Prism exposure'][col],loc='left',fontsize=11.8,pad=8)
  a.set_xlabel('Detector column (pixel)')
  if col==0:a.set_ylabel('Detector row (pixel)')
  for r in tab.itertuples():
   x=r.trace_x if col else r.x_direct
   y=r.high_y if col else r.y_direct
   a.text(x,y+(10 if col else 29),str(r.label),color='white',ha='center',weight='bold',size=10)
   if col:
    y0=np.linspace(r.low_y,r.high_y,50)
    x0=r.trace_x+r.tilt*(y0-r.y_wcs)/100+r.curvature*((y0-r.y_wcs)/100)**2
    for side in (-1,1):a.plot(x0+side*7.5,y0,color='white',lw=.8,alpha=.72)
   else:a.scatter([x],[y],s=285,facecolor='none',edgecolor='white',lw=.85)
 ax=fig.add_subplot(gs[1,:])
 style(ax,'Net counts along each trace','Approximate wavelength (µm)','Rate per row (detector units)')
 for tag,color,title in [('A',teal,'A   ·   published carbon dwarf'),('B',orange,'B   ·   K-type neighbour')]:
  r=pd.read_csv(f'roman/trace_{tag}.csv')
  r=r[r.inband].sort_values('nm_approx')
  yy=r.net7.to_numpy().copy();yy[r.bad_core>0]=np.nan
  ax.plot(r.nm_approx/1000.,yy,c=color,lw=1.6,label=title)
 ax.legend(loc='upper left',ncol=1);ax.set_xlim(.745,1.835);ax.set_ylim(0,470)
 ax.set_xticks(np.arange(.8,1.81,.1))
 fig.text(.074,.052,'Gaps mark masked cores. The rates include detector response and are unsuitable for absolute flux or abundance estimates.',fontsize=8.8,color=gray)
 save(fig,'roman-pair','Source   NASA / STScI MAST, commissioning programme 1022. Extraction and approximate wavelength scale are exploratory.')
if __name__=='__main__':main()
