"""Experimental cut loop. Run in a scratch directory with the compiled helpers."""
import sys
import numpy as np
import scipy.sparse as sp
from basic import setup
from psd import setupPSD
from cuts import makecuts
from solve import solve
from export import export

def discover(v,passes,steps):
    setup()
    setupPSD()
    matrices,info=[],[]
    warm=None
    for j in range(passes):
        dst='trial%02d'%j
        G=sp.vstack(matrices,format='csr') if matrices else None
        try:
            solve(v,G=G,its=steps,warm=warm,save=dst,stop=5e-5,reg=1e-13)
        except np.linalg.LinAlgError:
            print('Ill-conditioned numerical iteration, trying cuts from last saved iterate')
        with np.load(dst+'.npz') as z:
            score=float(z['ce'])
        if score>1e-5:
            export(dst,dst+'.bin',info)
            print('Candidate only. Run the exact verifier on '+dst+'.bin')
            return
        g,rows=makecuts(dst)
        matrices.append(g)
        info.extend(rows)
        warm=dst
    print('No verified conclusion. Increase passes or change the trial visibility.')

if __name__=='__main__':
    discover(float(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))
