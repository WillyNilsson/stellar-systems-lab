"""Offline replay of row 591, FAST match, luminosity constraint and actual-data orbit grid.
Python standard library only. Run at repository root. The full noise trials and integration
are in analysis/. This independent calculation uses sequential whitening and Gram-Schmidt.
"""
import csv,math
from pathlib import Path
from operator import mul,sub
from math import sin,cos,sqrt,pi
A=Path(__file__).resolve().parent/'analysis'
def check(b):
 if not b:raise ValueError('carbon replay mismatch')
def rows(name):
 with (A/name).open(encoding='utf-8') as f:return list(csv.DictReader(f))
def visits(tag):
 result=[]
 for r in rows('q/'+tag+'.csv'):
  use=[v.strip()=='true' for v in r['used_by_agis_al'][1:-1].split(',')]
  if not any(use):continue
  def arr(k):return [float(x) for x,v in zip(r[k][1:-1].split(','),use) if v]
  w=[1/x**2 for x in arr('centroid_pos_error_al')]
  def avg(k):return sum(map(mul,w,arr(k)))/sum(w)
  result.append([avg('obs_time_tcb')/86400e9-2739.375,math.radians(avg('scan_pos_angle')),
    float(r['parallax_factor_al']),avg('centroid_pos_al'),sqrt(1/sum(w)+.08**2)])
 return sorted(result)
def dot(a,b):return sum(map(mul,a,b))
def remove(x,u):
 b=dot(x,u)
 return [v-b*y for v,y in zip(x,u)]
def orth(x,columns):
 for v in columns:x=remove(x,v)
 a=sqrt(dot(x,x))
 return [z/a for z in x]
def grid(data):
 t,h,p,y,err=zip(*data)
 # Whitening for independent variance err^2 plus a group-common 0.12 mas offset.
 init=[];prev=-1e9
 for k,s in zip(t,err):
  reset=k-prev>2
  if reset:w=.12**-2
  init.append((reset,1/sqrt(s*s+1/w),(s*s)**-1/(w+(s*s)**-1)))
  w+=s**-2;prev=k
 def whiten(x):
  out=[];mu=0
  for v,(reset,scale,gain) in zip(x,init):
   if reset:mu=0
   out.append((v-mu)*scale);mu+=gain*(v-mu)
  return out
 def axes(z):
  return [[f(a)*r for a,r in zip(h,z)] for f in [sin,cos]]
 basis=[]
 for col in axes([1]*len(t))+[p]+axes(t)+[[f(j*a) for a in h] for j in [3,5] for f in [sin,cos]]:
  basis.append(orth(whiten(col),basis))
 wy=whiten(y)
 for v in basis:wy=remove(wy,v)
 def gain(cols):
  extra=[];total=0.
  for u in cols:
   v=orth(whiten(u),basis+extra);total+=dot(wy,v)**2;extra.append(v)
  return total
 cubic=gain(axes([x*x for x in t])+axes([x**3 for x in t]))
 phases=[(0,0)]+[(r,j*pi/4) for r in (.25,.5,.7) for j in range(8)]
 best=(-math.inf,0)
 for j in range(181):
  P=200*30**(j/180)
  for e,w in phases:
   x=[];b=[];c=sqrt(1-e*e)
   for d in t:
    M=2*pi*d/P-w;E=M
    for _ in range(9):E-=(E-e*sin(E)-M)/(1-e*cos(E))
    x.append(cos(E)-e);b.append(c*sin(E))
   best=max(best,(gain(axes(x)+axes(b))-cubic,P))
 return best
def main():
 r=rows('prior/islam591.csv')[0]
 check(r['Seq']=='591' and r['DR4A']=='1406625501955834368' and r['DR4B']=='1406625536315572608')
 text=(A/'xp/fast-subset.txt').read_text(encoding='utf-8').splitlines()
 match=[s.split() for s in text if s.startswith(r['DR4A']+' ')]
 check(len(match)==1 and match[0][-2:]==['2024.0506','5'])
 f=(float(r['a0A'])/float(r['plxA']))**3/(float(r['PA'])/365.25)**2
 check(.137<f<.138)
 lo=0;hi=3
 for _ in range(60):
  m=(lo+hi)/2
  if m**3/(.62+m)**2<f:lo=m
  else:hi=m
 print('Published row A, FAST score 5, photocentre mass function and zero-light mass at M1=0.62',f,hi)
 check(.58<hi<.59)
 cases=rows('challenges/inject.csv')
 for label,span,expected in [('carbon1_1','all',374.07),('carbon1_2','all',51.25),('carbon1_2','early',6.20)]:
  v=visits(label)
  if span=='early':v=v[:int(.75*len(v))]
  delta,p=grid(v)
  row=next(z for z in cases if z['source']==label and z['span']==span)
  print(label,span,len(v),'grid day, gain over cubic',round(p,3),round(delta,4),flush=True)
  check(abs(delta-expected)<.01 and abs(float(row['delta_chi2'])-delta)<.001 and abs(p-float(row['best_grid_P']))<.01)
if __name__=='__main__':main()
