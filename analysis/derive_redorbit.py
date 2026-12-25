"""Recompute the original target's joint orbital coefficients."""
from pathlib import Path
import os,sys
import numpy as np
root=Path(__file__).resolve().parent
os.chdir(root/'original')
sys.path.insert(0,str(root/'original'))
import validation as v
v.choose(v.allrows)
q,f,ch,w,z=v.best()
np.savetxt(root/'rv/redjoint.csv',np.r_[q,z][None,:],delimiter=',',header='period,e,T,E,N,px,pmra,pmdec,a,b,c,d,e1,f,Xa,Xb,Ya,Yb',comments='')
