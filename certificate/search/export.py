from psd import *
import struct,os
from fractions import Fraction as F
def bitlift(j,positions):
    return sum(((j>>i)&1)<<k for i,k in enumerate(positions))
def lift(y):
    ds=np.load('setup.npz')
    a=np.arange(1<<15,dtype=np.int64)
    u=bitlift(a,[0,9,18]+[9*i+j for i in range(3) for j in (4,5,7,8)])
    b=np.arange(1<<17,dtype=np.int64)
    s=bitlift(b,[0,4,5,7,8]+list(range(12,18))+list(range(21,27)))
    # canonicalize ordered pivot + complement under stabilizers
    def canon(W,three):
        low=W.copy()
        for p in it.permutations(range(3)) if three else [(0,1,2),(1,0,2)]:
            for c in it.product([0,1],[0,1],[(0,1,2),(0,2,1)] if three else it.permutations(range(3))):
                def phi(a):
                    i,j=divmod(a,3)
                    return 3*p[i]+(c[2][j] if i==2 else (3-j if c[i] and j else j))
                def idx(a,b):
                    if a>b:a,b=b,a
                    return 9*(a//3+b//3-1)+3*(a%3)+b%3
                h=0
                for i,j in it.combinations(range(9),2):
                    if i//3!=j//3:h=h+(((W>>idx(i,j))&1)<<idx(phi(i),phi(j)))
                low=np.minimum(low,h)
        return low
    xx,xi=np.unique(canon(u,True),return_inverse=True)
    yy,yi=np.unique(canon(s,False),return_inverse=True)
    assert (xx==ds['X']).all() and (yy==ds['Y']).all()
    return np.r_[y[xi],y[yi+len(xx)]]
def export(sol,dst,info,scale=2**20):
    d=np.load(sol+'.npz')
    z=d['z'];v=F(str(float(d['v']))).limit_denominator(10**7)
    print(v,d['ce'],flush=True)
    y=coeff(float(v)).T@z[:2749]
    h=lift(y)
    H=np.rint(h*scale**2).astype('<i8')
    assert abs(H).max()<10**18
    print('H',abs(H).max(),flush=True)
    check=counts().T@y
    with open(dst,'wb') as out:
        out.write(struct.pack('<II',v.numerator,v.denominator))
        out.write(H.tobytes())
        for r,idx,t,st in frames():
            R=np.zeros((64,64,64))
            for (rr,kind,mult,T),k in zip(info,z[2749:-1]):
                if r!=rr or k==0:continue
                assert k>=0
                R+=k/mult*(T.swapaxes(1,2).astype(float)@T)
            G=np.zeros_like(R)
            for g in st:G+=R[np.ix_(g,g,g)]
            Fm=np.zeros_like(R)
            for c in np.unique(st.min(0)):
                l,V=np.linalg.eigh(G[c]/(st[:,c]==c).sum())
                fac=np.rint(np.sqrt(np.maximum(l,0))[:,None]*V.T*scale)
                assert abs(fac).max()<2**31
                fac=fac[np.any(fac,1)].astype('<i4')
                if len(fac):
                    out.write(struct.pack('<HBB',r,c,len(fac)))
                    out.write(fac.tobytes())
                    Fm[c]=(fac.T.astype(float)@fac)/scale**2
            CG=np.zeros_like(R)
            for g in st:CG+=Fm[np.ix_(g,g,g)]
            val=sum(CG[t[i],t[(i+1)%3],t[(i+2)%3]] for i in range(3))
            check+=np.bincount(idx,weights=val,minlength=len(check))
        out.write(struct.pack('<HBB',65535,0,0))
    print('predicted max',check.max(),'size',os.path.getsize(dst),flush=True)
