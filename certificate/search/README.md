# Experimental search for noisy W certificates

These are floating-point discovery tools. To check the paper, use the two exact verifiers in the parent directory. No optimization is needed to check the bounds.

The small driver reproduces the search procedure and permits trying other parameters. It need not discover the same tables. The published factors came from adaptive trials at several visibilities, carrying forward violated inequalities, changing the starting point and stopping early once an integer separation could be obtained. There is no claim of solver optimality or of deterministic numerical replay.

Use a fresh scratch directory for each run. The two compiled helpers expect a 64-bit little-endian machine with 32-bit C++ int. Use current NumPy (2.0 or later) and SciPy. The script writes arrays.bin, setup.npz, frames.npz, trial*.npz and possibly a candidate binary. The working set can reach several GB. Example on macOS

```sh
c++ -O3 -std=c++17 orbits.cpp -o orbits
c++ -O3 -std=c++17 -fPIC -dynamiclib gram.cpp -o gram.dylib
./orbits
python3 -u discover.py .617 16 40
```

On Linux use `-shared` in place of `-dynamiclib`, keeping the same output filename. The three arguments are visibility, maximum number of passes, and maximum number of interior-point iterations per pass. Each pass adds weighted eigenvector inequalities from the previous array masses, with a separate aggregation per plane and pinning mode. For a short installation test use two passes and two iterations. This short test is not a certificate search.

- `orbits.cpp` and `basic.py` construct the orbit representatives and two families of linear constraints.
- `gram.cpp`, `ipm.py` and `solve.py` implement a floating-point primal-dual search with a sparse Schur complement calculation. The compiled helper is only for numerical optimization.
- `psd.py` and `cuts.py` build matrices of conditional column probabilities and test them with negative eigenvectors.
- `export.py` converts dual weights to uncentered integer tables and Gram factors.

A small or negative score, a numerical error, or exhaustion of the loop gives no conclusion about compatibility. Test any candidate .bin with the parent's exact C++ checker. Rounding can destroy separation. The second checker also requires table symmetries and its stated integer-size bounds.
