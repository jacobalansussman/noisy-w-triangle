# Lean integer replay

With Lean 4.37.1, from this directory and using the [archived W.bin.xz](../certificate/W.bin.xz), run

```sh
xz -dc ../certificate/W.bin.xz > W.bin
lean -c Check.c Check.lean
leanc -O3 -o Check Check.c
./Check W.bin
```

Use the certificate's actual path if running outside the repository. The two visibility numerators, denominators and exact maxima are hardcoded as checks on the recomputed result. The code recomputes both centerings, every inner product and every orbit sum using Int. Nat is used for nonnegative bit words and indices. The complete run took about two minutes on a hosted Linux runner. This is a compiled program, with no import into the mathematical proofs.
