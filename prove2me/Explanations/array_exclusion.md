Let $E$ be an additive, constant-preserving, monotone functional on arrays over an ordered commutative ring. Write $a_i$ for each pivot test, $b_i$ for the same test averaged over the prescribed pivot law, and $g_j$ for a product of two row evaluations selected by a common pin. Assume the stated independent-pivot identities and conditional factorizations, with positive outer and inner functionals and the stated scalar rules for the inner ones. For finite lists and $d<0$, it is impossible that every array $w$ satisfies

$$
\sum_i a_i(w)+\sum_j g_j(w)\leq d+\sum_i b_i(w).
$$

Take expectations before cancelling the centered tests. The row products may have either sign on individual arrays. Their expectations are nonnegative.

1. For each pivot occurrence, the disjoint-observation identity applied to its test gives

$$
E(a_i)=E(b_i).
$$

2. Condition each product on its own environment. Hold its pin fixed. The common functional for the two fresh columns changes the product into the square of the mean row value. Positivity at the pin and environment levels gives $E(g_j)\geq 0$.

3. Apply monotonicity to the assumed inequality. Induction on each list and additivity allow the expectations to pass through the sums. Preservation of constants evaluates the empty sums and the constant $d$.

4. Cancel corresponding pivot expectations. We would obtain

$$
0\leq\sum_j E(g_j)\leq d<0.
$$

This contradiction allows repeated indices. It requires no independence between distinct tests. The uniform bound is a hypothesis supplied separately in applications.
