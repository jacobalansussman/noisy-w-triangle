# Prove2Me proposal

**Suggested mission title**  
Conditional square certificates for the classical binary triangle

**Paper**  
[An unrestricted upper bound for the noisy W law in the classical binary triangle](https://github.com/jacobalansussman/noisy-w-triangle/blob/f1e7b91875d17177a65a4c43b978833049db63d6/paper/Noisy-W.pdf)

**Public description**  
In triangle inflation a first column can select a test on two independent redraws. Prove a general incompatibility theorem using these products and disjoint observations. Establish two interpolation results showing why conditional laws at a candidate optimum force whole families of test rows to vanish. The pointwise score bound is an input to the separation theorem. The mission covers four proof obligations from the paper. The visibility constant itself remains a computer-assisted claim outside this mission.

[Proof explanations](Explanations/) · [Clean verification](https://github.com/jacobalansussman/noisy-w-triangle/actions/runs/52150322621) · [Compared source](https://github.com/jacobalansussman/noisy-w-triangle/blob/d7c0eeb97b99999b10978b62a6676c430ca43e80/Solution.lean)

## Items

| Role | Declaration | Proof |
|---|---|---|
| Goal | NoisyW.array_exclusion | [solution](Solutions/Sol_NoisyW_array_exclusion.lean) |
| Milestone | NoisyW.pinned_square | [solution](Solutions/Sol_NoisyW_pinned_square.lean) |
| Milestone | NoisyW.ones_plane | [solution](Solutions/Sol_NoisyW_ones_plane.lean) |
| Milestone | NoisyW.zeros_plane | [solution](Solutions/Sol_NoisyW_zeros_plane.lean) |

[items.json](items.json) lists each natural-language statement, preamble, formal statement, fully qualified name, standalone proof source, proof explanation and pinned source range. It is a staging manifest, not an API request. The four pairs were emitted from the same declaration templates as the Comparator project. The main proof contains its short pinned-square lemma inline, so there is no dependency on a server-issued theorem ID. No custom definitions or Mathlib imports are needed.

Use the documented default environment Lean v4.33.1. All eight files compile there. The target files have deliberate statement stubs. Each standalone proof defines a top-level `solution`. Check locally with the matching toolchain from this directory

```sh
for f in Theorems/*.lean Solutions/*.lean; do lean "$f" || exit 1; done
```

Online acceptance, account attribution, license choices and mission review are separate. No item has been uploaded to the platform. See the [proposal form](https://prove2.me/my-missions/propose), [current environment FAQ](https://prove2.me/faq) and [platform format guide](https://prove2.me/references/upload_full_project.md).

## Submission order

Use the [new mission form](https://prove2.me/my-missions/propose). Stage the goal and three milestones as independent items with the supplied names, source ranges, statements and preambles. Use the corresponding solution file and explanation for each proof. The explanations describe the mathematics without relying on server IDs. The solution to the main goal includes a local proof of the pinned square, so there is no unresolved import.

The four statements and proofs are from Jacob Sussman's noisy W investigation, generated with OpenAI ChatGPT under his direction. Their platform compilation was tested with the matching Lean version on GitHub Actions. No platform verification or mission approval is claimed.
