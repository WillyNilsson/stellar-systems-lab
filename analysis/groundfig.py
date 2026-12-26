"""Replot the independent observations. Leave the Gaia phase and period fixed."""
from paperstyle import *
from epochs import zdata,shape,phase,model,frac
def main():
 fig=make("Two pairs, each with two eclipse periods","Dots show ZTF measurements from 2023 onward. Each curve uses the published Gaia phase, period and eclipse shape.","04   /   RESOLVED PAIRS     •     GROUND-BASED PHOTOMETRY",8.6)
 gs=fig.add_gridspec(2,2,left=.090,right=.967,bottom=.157,top=.779,wspace=.265,hspace=.61)
 s=pd.read_csv('periods.csv',dtype={'oid':str})
 for row,(i,label) in enumerate([(105,'TIC 89062612 / 89062610'),(200,'STI 2097')]):
  for c in range(2):
   k=c+1; clr=teal if c==0 else orange
   ax=fig.add_subplot(gs[row,c])
   r=s[(s.i==i)&(s.k==k)&(s.split=='after')].iloc[0]
   d=zdata(i,k)
   d=d[(~d.train)&(d.oid==r.oid)]
   assert len(d)==r.n
   m=model(i,k)
   ref=m.derived_primary_ecl_phase
   ph=phase(m,d.t.to_numpy())
   x=(ph-ref+.25)%1-.25
   y=d.mag.to_numpy()
   a,b=np.polyfit(shape(m,ph),y,1)
   grid=np.linspace(-.25,.75,900)
   z=shape(m,(grid+ref)%1)
   baseline=b+a*np.min(z)
   ax.scatter(x,y-baseline,color=clr,s=16,alpha=.72,linewidths=0)
   ax.plot(grid,z*a+b-baseline,c=ink,lw=1.55)
   ax.invert_yaxis()
   ax.set_xticks(np.arange(-.25,.76,.25))
   ax.set_xlim(-.255,.755)
   style(ax,f"{label}   ·   {'AB'[c]}     {1/m.frequency:.6f} d","Orbital phase from primary minimum","Dimming (mag)")
   ax.text(.5,-.35,f"ZTF {r.band}    {r.n} observations    r = {r.r:.2f}    swapped r = {r.r_other:.2f}",ha='center',transform=ax.transAxes,color=gray,fontsize=8.7)
 save(fig,'resolved-pairs','Only amplitude and zero point are fitted for display. The swapped test applies the neighbour’s clock at the same observing times.')
if __name__=='__main__':main()
