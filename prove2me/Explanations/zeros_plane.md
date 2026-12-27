Let $K$ be a commutative ring. Assume $a+b+c+e=1$, both $c$ and $c+e$ are units, and for every pair of Boolean strings

$$
a f(0,1)+b f(1,0)+c f(s,t)+e f(s,1)=0.
$$

Then $f$ is identically zero. Here $0$ and $1$ denote constant strings.

Subtracting two equations that differ in only one argument eliminates the common terms. Two such subtractions force the function to be constant.

1. Hold $s$ fixed and compare $t$ with the all-true string. The difference is

$$
c(f(s,t)-f(s,1))=0.
$$

Cancel the unit $c$.

2. With the second argument now all true, compare $s$ with the all-false string. This gives

$$
(c+e)(f(s,1)-f(0,1))=0.
$$

Cancel the other unit.

3. Every term is now a multiple of the same value $f(0,1)$. The four coefficients sum to one, so this value must be zero.
