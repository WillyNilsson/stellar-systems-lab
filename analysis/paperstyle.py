from pathlib import Path
import numpy as np,pandas as pd,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
ink='#172F47';gray='#526677';line='#d6e0e5';teal='#087F79';orange='#BF522B';blue='#375DA9';sand='#F5F6F4'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9.2,'axes.spines.right':False,'axes.spines.top':False,'axes.edgecolor':line,'axes.labelcolor':gray,'ytick.color':gray,'xtick.color':gray,'text.color':ink,'grid.color':line,'grid.alpha':.68,'grid.linewidth':.65,'axes.axisbelow':True,'figure.facecolor':'white','savefig.facecolor':'white','xtick.labelsize':8.4,'ytick.labelsize':8.4,'legend.frameon':False,'legend.fontsize':8.4,'axes.titleweight':'bold','axes.titlecolor':ink})
def make(title,note,header='01   /   ORBITAL EVIDENCE',h=8.2):
 fig=plt.figure(figsize=(11.6,h))
 fig.text(.074,.959,header.upper(),fontsize=9.7,fontweight='bold',color=teal)
 fig.text(.073,.901,title,fontsize=20.6,weight='bold')
 fig.text(.074,.861,note,fontsize=10,color=gray)
 return fig
def style(ax,title,x,y):
 ax.set_title(title,fontsize=11.4,loc='left',pad=10)
 ax.grid(axis='y');ax.tick_params(length=2.5,pad=4)
 ax.set_xlabel(x,labelpad=5);ax.set_ylabel(y,labelpad=5)
def save(fig,key,caption):
 fig.text(.074,.031,caption,fontsize=8.6,color=gray)
 folder=Path('figures');folder.mkdir(exist_ok=True)
 fig.savefig(folder/(key+'.png'),dpi=172)
 fig.savefig(folder/(key+'-thumb.png'),dpi=88)
 plt.close(fig)
