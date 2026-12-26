"""Recompute Gaia light time and refit held-out eclipse timing and line-centre predictions."""
import csv,math,statistics
from pathlib import Path
from collections import defaultdict
A=Path(__file__).resolve().parent/'analysis'
def read(name):
 with (A/name).open(encoding='utf-8') as f:return list(csv.DictReader(f))
def require(x):
 if not x:raise ValueError('timing/velocity verification failed')
def dot(a,b):return sum(u*v for u,v in zip(a,b))
def ls(X,y):
 # Gaussian elimination with pivoting on small, scaled normal equations
 cols=list(zip(*X));n=len(cols)
 M=[[dot(a,b) for b in cols]+[dot(a,y)] for a in cols]
 for k in range(n):
  j=max(range(k,n),key=lambda j:abs(M[j][k]))
  M[k],M[j]=M[j],M[k]
  require(abs(M[k][k])>1e-10)
  M[k]=[v/M[k][k] for v in M[k]]
  for j in range(n):
   if j!=k:M[j]=[v-M[j][k]*w for v,w in zip(M[j],M[k])]
 return [r[-1] for r in M]
def score(rows,sign):
 sq=[]
 for group in set(r[0] for r in rows):
  train=[(x,y-sign*v) for g,x,y,v in rows if g!=group]
  X,y=zip(*train)
  b=ls(X,y)
  sq.extend((a-dot(x,b)-sign*v)**2 for g,x,a,v in rows if g==group)
 return math.sqrt(statistics.mean(sq))
def delay(z,t):
 P,e,t0,w,axis,plx,inc=[float(z[k]) for k in ('period','eccentricity','t_periastron','arg_periastron','semi_major_axis','parallax','inclination')]
 M=(t-2739.375-t0)*math.tau/P;E=M;w=math.radians(w)
 for _ in range(14):E-=(E-e*math.sin(E)-M)/(1-e*math.cos(E))
 return (axis/plx)*499.0048*math.sin(math.radians(inc))*(math.sin(w)*(math.cos(E)-e)+math.cos(w)*math.sqrt(1-e*e)*math.sin(E))
def run():
 orbits={x['source_id']:x for x in read('q.csv') if x['solution_type']=='Orbital'}
 for i,sid in [('86','406105650514254080'),('96','5316825163457537024')]:
  for mode in ['ap','psf','tight']:
   by=defaultdict(list)
   for r in read('etv.csv'):
    if r['i']!=i or r['mode']!=mode:continue
    t=float(r['day']);v=delay(orbits[sid],t)
    require(abs(v-float(r['delay']))<.01)
    by[(int(r['sector']),r['typ'])].append([float(r['OC']),t,v])
   rows=[]
   for (sector,typ),events in by.items():
    yy,t,v=zip(*events)
    g=sector if i=='86' else sum(sector>j for j in [20,48,75])
    a=int(typ=='primary');x=(statistics.mean(t)-4200)/1000
    rows.append((g,[a,1-a,x,a*x],statistics.median(yy),statistics.mean(v)))
   gains=[score(rows,k) for k in [0,1,-1]]
   ref=next(r for r in read('challenges/clockcheck.csv') if r['i']==i and r['mode']==mode and r['split_slopes']=='True')
   require(all(abs(a-float(ref[k]))<.01 for a,k in zip(gains,['cv_zero','cv_plus','cv_minus'])))
   if mode=='ap':require(abs(gains[1]-{'86':227.97,'96':56.85}[i])<.01)
   print(i,mode,'sector summaries, held-out seconds (zero, +, -)',len(rows),[round(v,2) for v in gains])
 for hold in [False,True]:
  z=orbits['406105650514254080'];r=[];g=0;last=0
  for x in read('challenges/scanvisits.csv'):
   if hold and x['train']=='True':continue
   t=float(x['t']);theta=float(x['angle'])
   if t-last>2:g+=1
   last=t
   v=(delay(z,t+.01)-delay(z,t-.01))*299792.458/1728
   require(abs(v-float(x['outer']))<.0001)
   X=[1,float(x['sep'])/2,math.sin(2*theta),math.cos(2*theta),int(x['pure']=='False')]
   r.append((g,X,float(x['velocity']),v))
  gain=[score(r,s) for s in [0,1]]
  require(all(abs(a-b)<.01 for a,b in zip(gain,[3.7566,3.2358] if hold else [2.9482,3.1127])))
  print('Line velocities (km/s), visits and groups',len(r),g,[round(a,3) for a in gain])
if __name__=='__main__':run()
