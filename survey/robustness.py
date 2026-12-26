"""Sensitivity of the eclipse screen to cuts and to a local, unshifted annulus comparison."""
from screen import points,asec,cKDTree
import pandas as pd,numpy as np,glob
from pathlib import Path
out=Path('results')
def local(d,tree,xyz):
 # Each unordered pair in the annulus is remapped by equal area to the 0.5-60 arcsec disc.
 # Area ratio is ~8, so a diffuse field should contribute about 8x the corresponding count.
 a,b=tree.query_pairs(180/asec,output_type='ndarray').T
 sep=np.linalg.norm(xyz[a]-xyz[b],axis=1)*asec
 keep=sep>60
 a,b=a[keep],b[keep]
 radius=np.sqrt(.25+(sep[keep]**2-3600)*(3600-.25)/(180**2-3600))
 A=d.iloc[a].reset_index(drop=True);B=d.iloc[b].reset_index(drop=True)
 p=(A.parallax+B.parallax)/2
 ds=abs(A.parallax-B.parallax)/np.hypot(A.parallax_error,B.parallax_error)
 dm=np.hypot(A.pmra-B.pmra,A.pmdec-B.pmdec)
 pm=np.minimum(np.hypot(A.pmra,A.pmdec),np.hypot(B.pmra,B.pmdec))
 sigma=np.hypot(np.hypot(A.pmra_error,B.pmra_error),np.hypot(A.pmdec_error,B.pmdec_error))
 ve=4.74047*sigma/p;v=4.74047*dm/p
 au=1000*radius/p
 ruwe=np.fmax(A.ruwe,B.ruwe)
 snr=np.minimum(A.parallax/A.parallax_error,B.parallax/B.parallax_error)
 mmin=v**2*au/42.121**2
 tight=(ds<=3)&(snr>=5)&(au<20000)&(dm<.25*pm)&(mmin<5)&(ve<2)&(ruwe<1.6)
 z=pd.DataFrame(dict(source_id1=A.source_id,source_id2=B.source_id,P1=1/A.frequency,P2=1/B.frequency,snr=snr,ruwe=ruwe,
    Mmin=mmin,ds=ds,sep=radius,actual=sep[keep],AU=au,v=v,ve=ve,dm=dm,pm=pm,tight=tight))
 return z[tight].copy()
def cuts(q,d,crowd):
 a=q.source_id1;b=q.source_id2
 ratio=np.maximum(q.P1,q.P2)/np.minimum(q.P1,q.P2)
 z=q.tight&(ratio>1.01)&(abs(ratio/2-1)>.01)
 harmonic=np.logical_or.reduce([abs(ratio/(j/k)-1)<=.01 for j in range(1,5) for k in range(1,j+1)])
 r=d.ruwe
 ok=(a.map(r)<1.4)&(b.map(r)<1.4)
 sky=(a.map(crowd)<crowd.quantile(.9))&(b.map(crowd)<crowd.quantile(.9))
 clean=z&(~harmonic)&ok&(q.sep>=2)&(q.snr>=10)&(q.Mmin<2)
 return pd.DataFrame(dict(tight=q.tight,distinct=z,more_ratios=z&~harmonic,separation=z&(q.sep>=2),
    both_ruwe=z&ok,parallax10=z&(q.snr>=10),mass2=z&(q.Mmin<2),lower_density=z&sky,combined=clean,combined_sparse=clean&sky))
if __name__=='__main__':
 d=pd.concat([pd.read_parquet(x) for x in sorted(glob.glob('eligible/*.parquet'))],ignore_index=True).sort_values('source_id').reset_index(drop=True)
 xyz=points(d.ra.to_numpy(),d.dec.to_numpy());tree=cKDTree(xyz)
 n=tree.query_ball_point(xyz,300/asec,return_length=True)-1
 sky=pd.Series(n,index=d.source_id)
 print('crowding threshold',sky.quantile(.9),flush=True)
 x=pd.read_csv(out/'annotated.csv');y=pd.read_csv(out/'control-pairs.csv')
 a=local(d,tree,xyz);a.to_csv(out/'annulus.csv',index=False)
 ids=set(pd.concat([z[j] for z in [x,y,a] for j in ['source_id1','source_id2']]))
 sub=d.loc[d.source_id.isin(ids)].copy()
 sub['neighbors']=sub.source_id.map(sky)
 sub.to_csv(out/'localquality.csv',index=False)
 table=d.set_index('source_id')
 A,B,C=[cuts(v,table,sky) for v in [x,y,a]]
 assert (A.distinct==(x.tight&x.distinct)).all() and (B.distinct==(y.tight&y.distinct)).all()
 q=pd.DataFrame({'observed':A.sum(),'catalogued':A[x.wide_position_match].sum(),'ordered_shifts':B.sum(),'per_sky':B.sum()/64,'annulus':C.sum(),'area_scaled':C.sum()*(3600-.25)/(180**2-3600)})
 print(q.round(3).to_string())
 q.to_csv(out/'sensitivity.csv',index_label='selection')
 v=pd.concat([x[['source_id1','source_id2','local_row','wide_position_match']],A],axis=1)
 v['near1']=x.source_id1.map(sky);v['near2']=x.source_id2.map(sky)
 v.to_csv(out/'survival.csv',index=False)
