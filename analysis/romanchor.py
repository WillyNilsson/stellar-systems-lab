"""Use independent Gaia field stars to predict trace locations relative to the direct-light WCS."""
import numpy as np,pandas as pd
from scipy.ndimage import gaussian_filter1d
from pathlib import Path
from scipy.optimize import least_squares
P=Path('roman')
IDS=['1406625501955834368','1406625536315572608']
def positions(tag='prism'):
 return pd.read_csv(P/('field_'+tag+'.csv'),dtype={'source_id':str}).set_index('source_id')
def grid(x,y):
 return np.stack([np.ones_like(x),(x-2044)/2000,(y-2044)/2000],axis=-1)
def field():
 d=positions()
 rows=[]
 with np.load(P/'comparisons.npz') as data:
  for sid in data.files:
   if sid in IDS:continue
   v=d.loc[sid]
   p=data[sid].astype(float)
   # Find a trace by its robust central segment. It is nearly parallel to detector columns.
   h=np.arange(-150,151)
   profile=np.nanmedian(p[110:191,:],axis=0)
   sm=gaussian_filter1d(profile,1)
   med=np.median(sm);mad=1.48*np.median(abs(sm-med))
   k=np.argmax(sm);snr=(sm[k]-med)/mad
   if k<9 or k>291 or snr<8:continue
   # Robust line centre in separate slices. Use the same procedure for every field star.
   cx=[]
   for mid in np.arange(-60,86,10):
    sl=np.nanmedian(p[150+mid-4:150+mid+5,k-8:k+9],axis=0)
    w=np.maximum(sl-np.median(np.r_[sl[:3],sl[-3:]]),0.)
    if w.sum()>0:cx.append((mid+round(v.y)-v.y,np.average(np.arange(-8,9),weights=w)+h[k]+round(v.x)-v.x))
   if len(cx)<10:continue
   c=np.array(cx);s,b=np.polyfit(c[:,0],c[:,1],1)
   rms=np.std(c[:,1]-b-s*c[:,0])
   mask=abs(h[None,:]-h[k]-s*h[:,None])<5
   z=np.sum(np.where(mask,np.clip(p-med,-5,3000),0),axis=1)
   hl=gaussian_filter1d(z,1.8)
   lo=np.argmax(np.gradient(hl[:132]))-150;hi=np.argmin(np.gradient(hl[170:]))+20
   rows.append([sid,v.x,v.y,v.G,v.BP-v.RP,snr,rms,b,s,lo,hi,float(np.mean(hl[80:220]))])
 a=pd.DataFrame(rows,columns='source_id x y G color SNR scatter delta_x slope low high signal'.split())
 a['selected']=(a.scatter<1.1)&a.slope.abs().lt(.11)&(a.high-a.low).between(173,203)
 z=a[a.selected].copy()
 print('field detections, selected',len(a),len(z))
 print(a[['G','x','y','SNR','delta_x','slope','low','high','selected']].round(2).to_string(index=False))
 y=z.delta_x.to_numpy()
 mat=grid(z.x.to_numpy(),z.y.to_numpy())
 def fit(m=...):
  return least_squares(lambda p:(mat@p-y)[m],np.linalg.lstsq(mat[m],y[m],rcond=None)[0],loss='soft_l1',f_scale=1.).x
 if len(y)<5:return
 b=fit()
 cv=np.array([mat[j]@fit(np.arange(len(y))!=j)-y[j] for j in range(len(y))])
 print('plane',b.round(4),'LOO RMS / median abs / max',np.round([np.sqrt(np.mean(cv**2)),np.median(abs(cv)),max(abs(cv))],3))
 a.loc[z.index,'cv_delta_error']=cv
 a.to_csv(P/'anchors.csv',index=False)
 for sid in IDS:
  v=d.loc[sid];print(sid,'WCS',round(v.x,3),round(v.y,3),'expected',round(v.x+grid(v.x,v.y)@b,3))
 return b
if __name__=='__main__':field()
