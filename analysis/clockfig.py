from paperstyle import *
from etv import delay
def figure():
 f=make('Do the eclipses follow Gaia’s 904-day orbit?','TIC 45523745   •   177 measured eclipses of a 2.399-day binary, grouped into nine TESS sectors over four seasons.',header='03   /   ECLIPSE TIMING')
 spec=f.add_gridspec(2,2,left=.09,right=.965,top=.778,bottom=.132,hspace=.61,wspace=.265)
 d=pd.read_csv('seasons.csv');d=d[d['mode']=='ap']
 base=pd.read_csv('timing.csv');base=base[base['mode']=='ap']
 offsets=pd.read_csv('phasecheck.csv')
 for j,(typ,c,title) in enumerate([('primary',teal,'Primary eclipses'),('secondary',orange,'Secondary eclipses')]):
  a=f.add_subplot(spec[0,j]);g=d[d.typ==typ]
  style(a,title,'Year of observation','Timing residual (s)')
  t=g.day.to_numpy();x=2010+t/365.25
  tgrid=np.linspace(t.min()-55,t.max()+55,1100)
  X=lambda q:np.c_[np.ones(len(q)),(q-t.mean())/1000]
  coeff=np.linalg.lstsq(X(t),g.delay.values,rcond=None)[0]
  y=delay(96,tgrid)-X(tgrid)@coeff
  a.axhline(0,color=gray,ls=':',lw=.85)
  a.plot(2010+tgrid/365.25,y,color=gray,lw=1.6,label='Gaia prediction')
  a.errorbar(x,g.zero_line,yerr=g.scatter,fmt='o',ms=5.8,color=c,mec='white',mew=.7,capsize=1.5,lw=.95,label='TESS, sector median',zorder=4)
  a.set_ylim(-720,400);a.set_xlim(2018.82,2025.62);a.set_xticks(np.arange(2019,2026))
  if j==0:a.legend(loc='lower left',handlelength=1.6)
 a=f.add_subplot(spec[1,0]);style(a,'Prediction error when a season is left out','Timing model','RMS error (s)')
 xx=np.arange(3)
 for j,(name,c) in enumerate([('Primary',teal),('Secondary',orange)]):
  y=base[['linear_cv','quadratic_cv','positive_cv']].iloc[j].values
  bc=a.bar(xx+(j-.5)*.32,y,.30,color=c,label=name)
  a.bar_label(bc,fmt='%.0f',padding=3,fontsize=8)
 a.set_xticks(xx,labels=['Linear','Quadratic','Gaia delay']);a.set_ylim(0,420);a.legend()
 a=f.add_subplot(spec[1,1]);style(a,'How much does orbital phase matter?','Shift from Gaia phase (cycles)','RMS error (s)')
 for typ,c in [('primary',teal),('secondary',orange)]:
  g=offsets[offsets.typ==typ];a.plot(g.phase,g.plus,color=c,label=typ.title(),lw=1.8)
 a.axvline(0,color=gray,ls='--',lw=1.1);a.set_xlim(-.5,.5);a.set_ylim(bottom=0);a.legend(loc='lower right')
 save(f,'eclipse-timing','Top panels subtract a fitted epoch and constant period. Error bars show the scatter within each sector. Grey curves extrapolate through the gaps.\nThe phase sweep fixes the published photocentre amplitude and the preferred sign. Primary and secondary measurements share a light curve.')
if __name__=='__main__':figure()
