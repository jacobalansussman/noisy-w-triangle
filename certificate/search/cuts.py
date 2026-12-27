from psd import *
from solve import solve
import sys
def makecuts(sol,modes=('pin','pair'),ratio=0.005):
 x=np.load(sol+'.npz')['x']
 n=len(x);gs=[];info=[]
 for r,h,t,st in frames():
    for pin in modes:
        if pin=='pair':
            N=pairlaw(t,x[h],st)
            N=N[None]
        else:
            # pinned third, two draws free
            j=t[0]*4096+t[1]*64+t[2]
            A=np.bincount(j,weights=x[h],minlength=64**3).reshape(64,64,64)
            A=A+A.transpose(1,2,0)+A.transpose(2,0,1)
            A=A+A.transpose(0,2,1)
            N=np.zeros_like(A)
            for g in st:N+=A[np.ix_(g,g,g)]
            N/=len(st)
        d=N.sum(-1)
        s=1./np.sqrt(d+np.maximum(d.max(1)[:,None]*ratio,1.e-28))
        l,V=np.linalg.eigh(N*s[:,:,None]*s[:,None,:])
        F=V.swapaxes(1,2)*s[:,None,:]*np.sqrt(np.maximum(-l,0))[:,:,None]
        # normalize each pinned matrix, emphasizing effects of likely events
        F*=np.sqrt(d.max(1))[:,None,None]
        F*=1000./max(abs(F).max(),1.e-15)
        F=np.rint(F).astype(np.int32)
        R=F.swapaxes(1,2).astype(float)@F
        if pin=='pair':R=np.broadcast_to(R,(64,64,64))
        Rg=np.zeros_like(R)
        for g in st:Rg+=R[np.ix_(g,g,g)]
        val=sum(Rg[t[i],t[(i+1)%3],t[(i+2)%3]] for i in range(3))
        row=np.bincount(h,weights=val,minlength=n)
        mult=max(abs(row).max()/20,1.)
        if row@x/mult<-1.e-10:
            gs.append(sp.csr_matrix(row/mult))
            info.append((r,pin,mult,F))
 print('cuts',len(gs),'violation',sum((a@x)[0] for a in gs),flush=True)
 return sp.vstack(gs,format='csr'),info

