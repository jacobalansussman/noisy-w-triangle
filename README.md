# Pinned conditional squares and equality constraints for triangle inflation

**Author and responsible maintainer**  
Jacob Sussman

## License

Jacob Sussman licenses the Lean formalization and its accompanying project code in this package under the [Apache License, Version 2.0](LICENSE). This license covers code only. The manuscript license remains undecided.

SPDX-License-Identifier: Apache-2.0

This Lean 4.37.1 project uses Std only. Compare it to Sections 2, 3 and 6 of the [noisy W paper](https://github.com/jacobalansussman/noisy-w-triangle/blob/f1e7b91875d17177a65a4c43b978833049db63d6/paper/main.tex).

## Statement of record

The application studies three observers with one bit each and three independent pairwise sources. On redrawing one source, two observers produce an entire column of responses. Given the remaining hidden data, three redraws are independent with one common law. A first column can therefore choose a function to evaluate on each of the other two. The resulting mean product is a nonnegative square. This matters in the classical triangle because treating the three columns as merely exchangeable loses constraints.

* `NoisyW.pinned_square` is the one-row conditional inequality with the pin retained.
* `NoisyW.array_exclusion` combines any finite lists of disjoint tests and pinned products. It quantifies over arbitrary expectation functionals with the displayed properties. Substituting each relabeling of a centered table and each row of a Gram factor gives the rule used for the noisy W certificate.
* `NoisyW.ones_plane` and `NoisyW.zeros_plane` are the interpolation step in the equality obstruction. Every pair of bit strings may be used. In the first family the conditional law has two atoms with masses 1−d and d. In the second it has masses a,b,c,e on two constant atoms, a free pair, and a pair sharing the same first string. When the listed coefficients are units, zero conditional mean throughout a family forces the row to be identically zero. The same proof works for repeated positive pins.

The exact statement of each hypothesis is in [Challenge.lean](Challenge.lean). The placeholders there are the questions posed to Comparator. [Solution.lean](Solution.lean) proves the same statements without importing the questions. There is no Mathlib dependency.

## Boundaries

This is a formalization of the separation rule and algebraic consequences of equality. The physical sampling argument, the uniform pointwise inequality for the specific integers, the source-label substitutions, the lower construction and the visibility descent are outside these four statements. Consequently the decimal upper bound is not the statement offered for registration. A separate compiled Lean executable and two other programs check the numerical inequality. None of them is trusted as an axiom of this project.

## Reproduce

From a clean Linux checkout with the pinned toolchain and bubblewrap, before creating any .lake directory, run

```sh
lake comparator --paranoid --json
lake build
lake env lean Audit.lean
lake env leanchecker Solution
```

The [clean comparison](https://github.com/jacobalansussman/noisy-w-triangle/actions/runs/52150322621) ran before the build on a fresh checkout of the [original proof code](https://github.com/jacobalansussman/noisy-w-triangle/tree/d7c0eeb97b99999b10978b62a6676c430ca43e80). This branch isolates the same compared files for registration. The six kernel checks all passed. See [comparator-report.json](comparator-report.json). The six kernel reports concern one four-theorem proof development. They do not represent six independent assessments of the paper.

## Sources and scope

The [paper](https://github.com/jacobalansussman/noisy-w-triangle/blob/f1e7b91875d17177a65a4c43b978833049db63d6/paper/main.tex) explains the application, including the construction of the test rows. The [reproducibility files](https://github.com/jacobalansussman/noisy-w-triangle/tree/d7c0eeb97b99999b10978b62a6676c430ca43e80/certificate) give the data and exact enumeration. The paper and executable checks are separate from this Lean development.

This formalization covers four abstract statements only. The general exclusion theorem is conditional on the pointwise inequality, disjoint observations and the common law of the three columns. For example, the functional `Q` in `pinned_square` integrates a test on one column at fixed hidden data. Homogeneity lets us apply the functional twice to obtain a square. The functional `E` in `array_exclusion` integrates functions of the full array. Substituting each test and using additivity turns the pointwise bound into a contradiction.

Jacob Sussman directed the project. OpenAI ChatGPT generated the manuscript, proof development and checks. No independent human review is claimed.

## Mathematical provenance and special cases

The project used the name *recursive SAC* for a search heuristic inspired by [OpenAI’s synthetic arithmetic cohomology](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/paper.pdf). It led us to retain the conditional distribution of a whole six-bit column across three draws. The first draw selects the test. The other two give a square by conditional independence. No theorem of arithmetic cohomology enters the proof.

The earlier linked manuscript contains the same mathematics. Section 5 and reference [9] in the local revision `Noisy-W-Jacob-Sussman-SAC-v2.pdf` record this attribution.

The comparison with the three-copy visibility test and the descent argument in the paper uses Don et al., Appendices A and B. The zero-row problem comes from the lower construction of Eve and Nowicki, pages 8–10. Conditioning on a shared part and comparing two extensions uses a principle familiar from flag algebras. The causal application was also described by Gunderson, Poderini and Bravo-Hermsdorff. The README and the paper give the interpretation. The formal statements are direct algebraic abstractions of this paper's argument. They use Std only. No external proof development was imported or translated, and there is no priority claim for the general square argument.

The square uses two free draws at one fixed environment. The full theorem then assumes the three-column identity for each row. Its functionals are defined on all functions of the indicated types. It does not construct conditional expectations on general probability spaces. The independence conditions hold for every test function in their domains. No countable additivity, symmetry of a response, or independence between rows is assumed. Empty test lists and repeated rows are allowed. The interpolation results allow empty index sets and work in a commutative ring with only the specified unit conditions. Arbitrary coefficients in the formal theorem need not be probabilities. Without the required units no cancellation is claimed.

The only permitted axioms are propositional extensionality, the axiom of choice and soundness of the quotient construction. The four placeholders in Challenge.lean specify the targets. Solution.lean has no placeholders. There is no axiom for any computation or physical claim.
