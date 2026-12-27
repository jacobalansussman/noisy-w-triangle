# An unrestricted upper bound for the noisy W law in the classical binary triangle

**Jacob Sussman** · 27 December 2026 · Computer-assisted proof with a partial Lean formalization

[Read the paper](paper/Noisy-W.pdf) · [LaTeX](paper/main.tex) · [Reproduce the computation](certificate/) · [Lean proofs](Solution.lean) · [Prior work](NOVELTY.md)

Three observers receive independent pairwise sources. For the uniform one-excitation distribution mixed with uniform noise, the classical visibility satisfies

$$
0.60632429357911\ldots = \rho \le v_{\mathrm{cl}} < 0.6164934.
$$

The upper bound allows arbitrary source spaces and asymmetric stochastic responses. Combined with the cited quantum realization and visibility descent, it gives quantum–classical separation throughout $[0.6164934,0.6245]$. The exact endpoint remains open, including the status of $0.61$.

## What the certificate checks

Fix the samples from two sources. Three independent redraws of the third source give three columns with one common conditional law. The first column chooses a test on the other two. Their expected product is nonnegative because it averages a square. The certificate combines these products with two centered observations and sums over 1,296 relabelings. Every classical realization at the tested visibility would give a nonnegative expectation. The computed maximum is strictly negative on every orbit.

| Visibility | Maximum integer score | Maximizing packed word |
|---|---:|---:|
| 0.6165 | −212262800457744 | 805270 |
| 0.6164934 | −4683547964560752 | 511 |

There are 123,744 orbits. The integer scales differ between rows. The [C++ checker](certificate/verify.cpp), [Python enumeration](certificate/audit.py) and [compiled Lean replay](replay/) agree on both maxima. The [search code](certificate/search/) is unnecessary for verification.

## Formal scope

[Challenge.lean](Challenge.lean) gives four statements. [Solution.lean](Solution.lean) proves the pinned-square inequality, the abstract exclusion criterion and two interpolation results. The solutions use only Std and the three permitted standard axioms. The general exclusion theorem assumes both the joint-law identities and the pointwise bound. The original sampling argument, exact numerical enumeration, descent and lower construction remain outside the kernel proof.

[Verification run](https://github.com/jacobalansussman/noisy-w-triangle/actions/runs/52150322621) · [Clean Comparator report](verification/comparator-report.json) · [Selected output](verification/checks.txt) · [Palomar project](https://github.com/jacobalansussman/noisy-w-triangle/tree/33e369f96ab4468dead3e700289e3f52f87bc1fe)

## Publication files

| Venue | Material | Status |
|---|---|---|
| Hexagon | [Source ZIP](submissions/Noisy-W-Hexagon.zip) · [Submission fields](submissions/Hexagon.md) | One self-contained pdfLaTeX file |
| Palomar | [Isolated project](https://github.com/jacobalansussman/noisy-w-triangle/tree/33e369f96ab4468dead3e700289e3f52f87bc1fe) · [ZIP](submissions/Noisy-W-Palomar-draft.zip) · [Intake details](submissions/Palomar.md) | Four compared theorems. License approval pending |
| Prove2Me | [Mission package](submissions/Noisy-W-Prove2Me.zip) · [Guide](prove2me/) | Four standalone proofs, target statements and explanations tested with Lean 4.33.1 |

[Checksums](submissions/SHA256SUMS) can be verified from the repository root with `sha256sum -c submissions/SHA256SUMS`. No platform acceptance or independent review is claimed.

Jacob Sussman initiated and directed this work. OpenAI ChatGPT generated the mathematical arguments, numerical search, verification programs, Lean formalization and manuscript.
