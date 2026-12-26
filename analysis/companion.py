"""Recompute after orbitcompare.py. Output conditional sensitivity summaries, not class probabilities."""
from carbonmass import sequence
import sys
import pandas as pd,numpy as np
from pathlib import Path
out=Path('challenges')
def q(x):return np.quantile(x,[.025,.5,.975])
def root(f,m):
 low=f*0;high=np.ones_like(f)*10.
 for j in range(45):
  mid=.5*(low+high)
  below=mid**3/(m+mid)**2<f
  low=np.where(below,mid,low);high=np.where(below,high,mid)
 return high
def test(seq):
 ids=['1406625501955834368','1406625536315572608']
 g=pd.read_csv('q/carbonG.csv',dtype={'source_id':str}).set_index('source_id')
 phot=Path('q/carbon1tmass').read_text().splitlines()
 M,G,K=sequence(seq)
 scale=np.arange(.09,.901,.005)
 sg=10**(-.4*np.interp(scale,M,G));sk=10**(-.4*np.interp(scale,M,K))
 ii,jj=np.triu_indices(len(scale))
 limits=[];orb=[];sep=[];vlist=[]
 for mode in ['standard','group','large','plain']:
  both=[np.load(out/('carbon1_'+str(j)+'-'+mode+'.npy')) for j in [1,2]]
  for label,sid,key,m,s in zip('AB',ids,['16245138+4504262','16245217+4504346'],[.62,.593],both):
   P,e,alpha,plx,mu,north,f=s.T[:7]
   assert np.all(plx>0)
   g0=g.loc[sid].phot_g_mean_mag
   k0=float(next(v for v in phot if key in v).split('\t')[15])
   # Projected orbit speed semiamplitude for negligible companion light.
   inc_cos=np.linalg.det(s[:,8:].reshape(-1,2,2))/alpha**2
   vel=2*np.pi*4.74047*alpha/plx*np.sqrt(np.maximum(0,1-inc_cos**2)/(1-e**2))/(P/365.25)
   orb.append([label,mode,*q(plx),*q(f),*q(root(f,m)),*q(vel)])
   if mode!='standard':continue
   # Envelope computed on a parallax grid, then interpolated at each joint draw.
   for n,sm,gflux,kflux in [(1,scale,sg,sk),(2,scale[ii]+scale[jj],sg[ii]+sg[jj],sk[ii]+sk[jj])]:
    for dim in [0,1,2]:
     for m1 in [.35,m,.8]:
      grid=np.linspace(plx.min(),plx.max(),121)
      top=[];mid=[]
      for px in grid:
       mod=5*np.log10(px/1000)+5
       beta=gflux*10**(.4*(g0+mod-dim));bk=kflux*10**(.4*(k0+mod-dim))
       ok=(beta<=.5)&(bk<1.)
       val=(m1+sm)*np.abs(sm/(m1+sm)-beta)**3
       top.append(np.max(val[ok]));mid.append(np.max(val[ok&(bk<=.5)]))
      env=np.interp(plx,grid,top);alt=np.interp(plx,grid,mid)
      limits.append([label,m1,n,dim,*q(env),int((env>=f).sum()),int((alt>=f).sum()),len(f)])
  a,b=both
  mean=.5*(a[:,3]+b[:,3]);r=11775/mean
  v=4.74047*np.hypot(a[:,4]-b[:,4],a[:,5]-b[:,5])/mean
  for mass in (1.5,2.,2.5,3.):
   for ratio in (1.,1.5,2.):
    esc2=42.121**2*mass/(r*ratio)
    cap=np.sqrt(np.maximum(0,esc2-v*v))
    sep.append([mode,mass,ratio,*q(v),*q(np.sqrt(esc2)),*q(cap),*(int(np.sum(v*v+vr**2<esc2)) for vr in [0,.3,.5,1.]),len(v)])
  # Perspective term across 11.8 arcsec is neglected. Assumes independent fits, common distance for the conversion.
 pd.DataFrame(orb,columns='source model pi025 pi50 pi975 f025 f50 f975 dark025 dark50 dark975 K025 K50 K975'.split()).to_csv(out/'physical.csv',index=False)
 pd.DataFrame(limits,columns='source m1 count dimming max025 max50 max975 reach reach_half_K total'.split()).to_csv(out/'limits.csv',index=False)
 pd.DataFrame(sep,columns='model mass ratio sky025 sky50 sky975 esc025 esc50 esc975 cap025 cap50 cap975 vr0 vr03 vr05 vr10 total'.split()).to_csv(out/'wide.csv',index=False)
if __name__=='__main__':test(sys.argv[1])
