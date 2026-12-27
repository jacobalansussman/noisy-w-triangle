from ipm import *
import sys
def solve(v,G=None,its=60,save='sol',reg=2.e-14,warm=None,stop=1.e-7):
 t=time.time()
 M,D=load(v);n=M.shape[1];k=D.shape[0]-1
 g=0 if G is None else G.shape[0]
 if g:
    M=sp.vstack([M[:-1],G,M[-1]],format='csc')
    D=sp.block_diag([D[:-1,:-1],sp.eye(g+1)],format='csr')
    M.sort_indices()
 # min 1 residual (plus one-sided G slack), b=(0...,1)
 def mul(x):
    a=D@(M@x[:n]);a[:-1]+=x[n:n+k+g];a[:k]-=x[n+k+g:n+2*k+g]
    if g:a[k:-1]-=x[n+2*k+g:]
    return a
 def tmul(y):
    return np.r_[M.T@(D.T@y),y[:-1],-y[:k],-y[k:-1]]
 cost=np.r_[np.zeros(n),np.ones(2*k+g),np.zeros(g)]
 b=np.r_[np.zeros(k+g),1.]
 x=np.r_[np.ones(n)/n,np.ones(2*(k+g))/n]
 y=np.zeros(k+g+1);y[-1]=-1
 s=cost-tmul(y)
 if warm is not None:
    q=np.load(warm+'.npz');x[:n]=q['x']/q['x'].sum();xo=q['y']
    if len(xo)<=len(y):y[:len(xo)-1]=.92*xo[:-1]
    x[:n]=.997*x[:n]+.003/n
 y[k:-1]=np.maximum(y[k:-1],2.e-5)
 y[-1]=0
 y[-1]=-max(.0001,tmul(y)[:n].max()+.0001)
 s=cost-tmul(y)
 # strictly positive and equality feasible
 resid=mul(x)[:-1]*0.
 x[n:n+k+g]=np.maximum(-resid,0.)+0.0001/n
 x[n+k+g:]=np.maximum(resid,0.)+0.0001/n
 if g:x[-g:]=np.maximum(0,G@x[:n])+1.e-4
 def step(x,dx):return 1/max(1.,(-dx/x).max())
 def stats():
    print('%d %.2fs pr %.3g du %.3g gap %.3g infeas %.3g %.3g a,b %.3g %.3g cert %.5g'%(it,time.time()-t,cost@x,y[-1],s@x,np.linalg.norm(r),np.linalg.norm(h),a,beta,ce),flush=True)
 a=beta=0
 for it in range(its):
    r=b-mul(x);h=cost-s-tmul(y)
    mu=(x@s)/len(x)
    # genuine dual certificate
    z=y.copy();z[-1]=0
    if g:z[k:-1]=np.maximum(z[k:-1],0.)
    ce=-np.max(tmul(z)[:n])
    stats()
    if it%4==0 or ce>stop or it==its-1 or (cost@x<1.e-8 and np.linalg.norm(r)<1.e-8):
        np.savez(save+'.npz',x=x[:n],y=y,z=z,ce=ce,res=mul(x),v=v)
        if ce>stop or (cost@x<1.e-8 and np.linalg.norm(r)<1.e-8):break
    W=x/s
    H=schur(M,D,W[:n])
    H[np.arange(k+g),np.arange(k+g)]+=W[n:n+k+g]+W[n+k+g:]
    scale=1/np.sqrt(np.maximum(1.e-30,H.diagonal()))
    H*=scale;H*=scale[:,None]
    H.flat[::len(H)+1]+=reg
    C=cho_factor(H,overwrite_a=True,check_finite=False)
    def direction(corr):
        u=(corr-h*x)/s-x
        dy=scale*cho_solve(C,(r-mul(u))*scale,check_finite=False)
        ds=h-tmul(dy)
        dx=(corr-ds*x)/s-x
        return dx,dy,ds
    dx,dy,ds=direction(0.)
    a=step(x,dx);beta=step(s,ds)
    sigma=((x+a*dx)@(s+beta*ds)/(len(x)*mu))**3
    dx,dy,ds=direction(np.clip(sigma,.00001,.7)*mu-np.clip(dx*ds,-max(50*mu,mu/np.sqrt(a*beta)),max(50*mu,mu/np.sqrt(a*beta))))
    a=.995*step(x,dx);beta=.995*step(s,ds)
    x+=a*dx;y+=beta*dy;s+=beta*ds
 return x,y

