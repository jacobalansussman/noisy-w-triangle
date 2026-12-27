from basic import *
def setupPSD():
 W,_,_=data()
 # oriented AB array and three other column types for each choice of free color
 edges=np.stack([(W>>(9*i))&511 for i in range(3)]).astype(int)
 i=np.arange(512)
 transpose=sum(((i>>(3*p+q))&1)<<(3*q+p) for p in range(3) for q in range(3))
 tri=[]
 for M,U,V in [(edges[0],edges[1],edges[2]),(edges[1],edges[0],transpose[edges[2]]),(edges[2],transpose[edges[0]],transpose[edges[1]])]:
  t=[sum(((U>>(3*j+k))&1)<<j|((V>>(3*j+k))&1)<<(j+3) for j in range(3)) for k in range(3)]
  tri.append(np.array([M,*t]))
 ar=np.hstack(tri)
 # choose canonical frame for A, remaining stabilizer
 labels=[];gm=[]
 I=np.arange(64)
 for p,q in it.product(it.permutations(range(3)),repeat=2):
  j=sum(((i>>(3*p[r]+q[s]))&1)<<(3*r+s) for r in range(3) for s in range(3))
  k=sum(((I>>p[r])&1)<<r|((I>>(q[r]+3))&1)<<(r+3) for r in range(3))
  labels.extend([j,transpose[j]]);gm.extend([k,((k&7)<<3)|(k>>3)])
 labels=np.array(labels); gm=np.array(gm)
 rep=labels.min(0);perm=labels.argmin(0)
 M=ar[0].copy()
 ar[1:]=gm[perm[M],ar[1:]]
 ar[0]=rep[M]
 print(len(np.unique(ar[0])))
 np.savez('frames.npz',ar=ar,labels=labels,gm=gm)
def frames():
 D=np.load('frames.npz')
 ar=D['ar'];gm=D['gm'];labels=D['labels']
 for r in np.unique(ar[0]):
    h=np.where(ar[0]==r)[0]
    stab=gm[labels[:,r]==r]
    ss=ar[1:,h]
    yield r,h%(ar.shape[1]//3),ss,stab
def pairlaw(t,w,st):
 N=np.zeros((64,64))
 for i in range(3):
    a,b=t[i],t[(i+1)%3]
    N+=np.bincount(a*64+b,weights=w,minlength=4096).reshape(64,64)
 N+=N.T
 return np.mean(N[st[:,:,None],st[:,None,:]],0)
def neg(N):
 d=N.sum(0)
 inv=1/np.sqrt(np.maximum(d,1e-8*d.max()+1.e-35))
 l,v=np.linalg.eigh(N*inv[:,None]*inv)
 return l,v.T*inv

