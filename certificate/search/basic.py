import numpy as np,itertools as it,time
from scipy import sparse as sp
def data():
 w=np.fromfile('arrays.bin',dtype=np.uint32).reshape(-1,55)
 return w[:,0],w[:,1:28],w[:,28:]
PIV=(1<<18)|(1<<9)|1
def comb(V):
 a=np.array([[((v>>(9*i))&511) for i in range(3)] for v in V],int)
 def mask(u,v):
  if u>v:u,v=v,u
  return 1<<(9*(u//3+v//3-1)+3*(u%3)+v%3)
 perms=list(it.permutations(range(3)))
 maps=[]
 for p in perms:
  for c in it.product([0,1],repeat=3):
   phi=[3*p[i]+(0 if j==0 else 3-j if c[i] else j) for i in range(3) for j in range(3)]
   q=np.zeros(len(V),int)
   for i,j in it.combinations(range(9),2):
    if i//3!=j//3:q+=((V&mask(i,j))>0)*mask(phi[i],phi[j])
   maps.append(q)
 T=np.array(maps)
 assert (T.min(0)==V).all()
 return T
def setup():
 W,A,B=data()
 X,Xi=np.unique(A,return_inverse=True);Y,Yi=np.unique(B,return_inverse=True)
 T=comb(X)
 R=(T&~PIV).min(0)
 pat=np.bitwise_count(X&PIV)
 # frequency of pivot class within each base
 z,c=np.unique(R,return_counts=True)
 ns=np.array([len(np.unique(t)) for t in T.T])
 m=np.array([len(np.unique(t)) for t in (T&~PIV).T])
 assert (np.bincount(np.searchsorted(z,R),weights=ns/m)==8).all()
 assert np.all(Y[1::2]-Y[::2]==1)
 print('frames',len(X),len(z),len(Y),np.max(c),flush=True)
 np.savez('setup.npz',X=X,Y=Y,R=R,pat=pat,rep=ns//m)
def coeff(v):
 d=np.load('setup.npz')
 X,Y,R,pat,rep=[d[i] for i in ('X','Y','R','pat','rep')]
 t=rep*((1-v)/8+(pat==1)*v/3)
 M=(R[:,None]==R).astype(float)
 D=np.eye(len(R))-t[:,None]*M
 inds=np.setdiff1d(np.arange(len(R)),np.unique(R,return_index=True)[1])
 p=(3-v)/6
 return sp.block_diag([sp.csr_matrix(D[inds]),sp.kron(sp.eye(len(Y)//2),np.array([[-p,1-p]]))],format='csr')
def counts():
 W,A,B=data()
 def make(V):
  r,idx=np.unique(V,return_inverse=True)
  return sp.coo_matrix((np.ones(idx.size),(idx.ravel(),np.repeat(np.arange(len(W)),27))),shape=(len(r),len(W))).tocsc()
 return sp.vstack((make(A),make(B)),format='csc')
def mat(v):
 return (coeff(v)@counts()).tocsc()

