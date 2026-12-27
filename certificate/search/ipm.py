from basic import *
import ctypes as ct
from scipy.linalg import cho_factor,cho_solve
cg=ct.CDLL('./gram.dylib').gram
cg.argtypes=[ct.c_int,ct.c_int]+[ct.c_void_p]*5
cg.restype=None
def gram(M,x):
 if not (M.format=='csc' and M.has_sorted_indices and M.indices.dtype==np.int32 and M.indptr.dtype==np.int32 and M.data.dtype==np.float64 and x.dtype==np.float64 and all(t.flags.c_contiguous for t in (M.indptr,M.indices,M.data,x)) and len(x)==M.shape[1]):
    raise ValueError('Requires contiguous float64 arrays and sorted CSC with int32 indices')
 h=np.zeros((M.shape[0],)*2)
 cg(M.shape[1],M.shape[0],*[z.ctypes.data for z in (M.indptr,M.indices,M.data,x,h)])
 return h
def schur(M,D,x):
 lo=gram(M,x)
 # D lo D' + transpose minus diagonal
 a=(D@((D@lo).T)).T
 a=a+a.T
 e=D.copy()
 e.data*=lo.diagonal()[e.indices]
 a-=(e@D.T).toarray()
 return a
def load(v):
 m=counts()
 M=sp.vstack([m,sp.csc_matrix(np.ones((1,m.shape[1])))],format='csc')
 D=sp.block_diag([coeff(v),np.ones((1,1))],format='csr')
 return M,D

