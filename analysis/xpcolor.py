from xptest import *
def matched():
 d,w,f,err=load()
 y=(d.VI.values==5).astype(int);b=d.colour.values
 X=shape(f,w);XX=shape(f,w,34,452,648)
 out=[]
 for c in [.1,.2,.3,.4]:
  for key,D in [('spectral shape',X),('blue',XX),('colour only',b[:,None])]:
   A=cdist(D,D);ok=abs(b[:,None]-b[None,:])<=c
   np.fill_diagonal(ok,False);ok[:,0]=False
   A[~ok]=np.inf;ix=np.argsort(A,axis=1,kind='stable')
   for k in [7,15]:
    eligible=ok.sum(axis=1)>=k;eligible[0]=False
    score=y[ix[:,:k]].sum(axis=1)
    pred=score>k/2;truth=y==1
    tar=score[0] if ok[0].sum()>=k else np.nan
    tp=sum(pred&truth&eligible);tn=sum(~pred&~truth&eligible)
    fp=sum(pred&~truth&eligible);fn=sum(~pred&truth&eligible)
    out.append([key,c,k,sum(eligible),ok[0].sum(),sum(ok[0]&truth),tar,tp,fn,tn,fp,(tp+tn)/sum(eligible)])
 M=pd.DataFrame(out,columns='method colour_window k usable eligible_target positive_pool target_count TP FN TN FP accuracy'.split())
 M.to_csv('xp/colour.csv',index=False)
 print(M[(M.colour_window==.2)&(M.k==15)].round(3).to_string(index=False))
def x4():
 for name in ['carbon0','carbon1','carbon2','carbon3']:
  d,w=calibrate(f'q/{name}xp.csv',save_file=False,sampling=np.arange(392.,1010.,2),release='dr4',basis_type='basic')
  print(name,d.source_id.to_list())
  for r in d.itertuples():
   np.savetxt(f'xp/{r.source_id}.csv',np.c_[w,r.flux,r.flux_error],delimiter=',',header='nm,F_lambda_W_m2_nm,error',comments='')
if __name__=='__main__':matched();x4()
