from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'analysis'))
from paperstyle import *
def main():
 d=pd.read_csv('results/annotated.csv')
 c=pd.read_csv('results/counts.csv')
 z=d[d.tight&d.distinct]
 fig=make('96 pairs survive the tighter sky search','Each dot on the left represents two Gaia sources. The shifted skies on the right test accidental alignments.','05   /   ALL-SKY SEARCH     •     GAIA DR4',7.9)
 gs=fig.add_gridspec(1,2,width_ratios=[1.25,1],left=.088,right=.963,bottom=.209,top=.75,wspace=.31)
 ax=fig.add_subplot(gs[0,0]); other=d[~(d.tight&d.distinct)]
 ax.set_xscale('log');ax.set_yscale('log')
 ax.scatter(other.AU,other.v,c='#c1cdd4',s=14,label='Broad screen only',alpha=.9)
 for a,val,lab in [(True,teal,'Matched to the 5 kpc catalogue'),(False,orange,'No position match in that catalogue')]:
  s=z[z.wide_position_match==a];ax.scatter(s.AU,s.v,c=val,s=24,label=lab,alpha=.89,edgecolor='white',linewidths=.3)
 for i,label,dx,dy in [(86,'ES 1056',-47,-17),(105,'TIC 89062612',8,8),(200,'STI 2097',8,7)]:
  r=z[z.local_row==i].iloc[0]
  ax.scatter(r.AU,r.v,s=66,edgecolors=ink,facecolors='none',linewidths=1)
  ax.annotate(label,(r.AU,r.v),xytext=(dx,dy),textcoords='offset points',color=ink,fontsize=8,fontweight='bold',bbox=dict(facecolor='white',alpha=.85,edgecolor='none',pad=.9))
 style(ax,'Projected separation and relative motion','Projected separation (AU)','Relative transverse speed (km/s)')
 ax.legend(loc='lower left',bbox_to_anchor=(-.04,-.30),ncol=1,fontsize=8.2,handletextpad=.4,labelspacing=.33)
 ax=fig.add_subplot(gs[0,1])
 cols=['broad','tight','distinct_tight']
 labels=['Broad','Tighter','Tighter + distinct periods']
 y=np.array([2,1,0])
 actual=c[cols].iloc[0].to_numpy();bg=c[cols][1:].mean().to_numpy()/2
 for j,row in enumerate(y):
  ax.barh(row+.12,actual[j],height=.21,color=teal)
  ax.barh(row-.14,bg[j],height=.21,color='#B4C4CE')
  ax.text(0,row+.35,labels[j],weight='bold',fontsize=9.7)
  ax.text(actual[j]+5,row+.12,str(actual[j]),va='center',color=ink,weight='bold',fontsize=10)
  ax.text(max(bg[j],0)+5,row-.14,f"{bg[j]:.3f}".rstrip('0').rstrip('.'),va='center',color=gray,fontsize=9)
 style(ax,'Observed versus chance matches','Pairs per sky','')
 ax.set_yticks([]);ax.set_xlim(0,249);ax.set_ylim(-.5,2.7);ax.spines['left'].set_visible(False)
 ax.grid(axis='x')
 from matplotlib.patches import Patch
 ax.legend(handles=[Patch(color=teal,label='Observed count'),Patch(color='#B4C4CE',label='Average of 32 displaced comparisons')],loc='upper left',bbox_to_anchor=(-.03,-.13),fontsize=8.2)
 save(fig,'sky-search','Some systems were already known. A low chance-alignment count cannot exclude blends, false periods or shared motion in a cluster.')
if __name__=='__main__':main()
