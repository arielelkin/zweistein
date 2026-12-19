# Hostile review of the univariate closure

18 December 2026. **Verdict: valid as a metric decision and solver replay.**

I reran cases 0, 1, and 2 exactly as specified. The two 00
cases give UNSAT after one and three metric checks. The 01 case
has a failed first support and a feasible second support of generic
nullity zero. I also reran 00 index 29 and 01 index 1 using the
longer reduced closure commands. Their UNSAT steps were 1 and 11,
respectively. This reproduces the four additional signature exclusions
after the original 30, and the tally of 44 relaxed SAT signatures.

I checked the chart against all four closure rows and the exact
alias parser against the independent flow builder. The strict
Fourier–Motzkin step pairs every positive coefficient of the
eliminated variable with every negative coefficient and preserves
the zero-coefficient constraints. A terminal zero constant
falsifies strict feasibility. A nullity-two open interval needs only
entry signs for the first elimination and signs of two-by-two
determinants for the second. Every identically zero form is
handled directly. The generic basis specializes with its unit
free-coordinate block, and the separate minor prevents a change
of rank between the cuts. Roots of its denominator can be included
even where the original matrix is regular. Recomputing at each
exceptional point avoids losing nullity jumps. Strict positivity
makes the admissible set relatively open in the kernel, so each
proper disequality hyperplane can be avoided simultaneously.

I independently rebuilt the ten isolated-support rows, including
four vector closures, two aliases, and four bank equalities, in
the [corona replay](../searches/three-angle-right-isolated-corona.py).
Over the algebraic reals the kernel has dimension one. Its generator
normalized at slot 0 is strictly positive and the right-incident
slot equality class is exactly the required alias signature.
For an angle interpretation, the displayed degree-six equation is
the vanishing real part of (1+it)^7. The angle chart places
7 arctan(t) between 7π/8 and 7π/4, so it equals 3π/2.
Hence b=3π/7, alpha=6π/7, beta=4π/7. In units of π/14
the corner entries are 7, 12 and 8. The only sums to 28 are
four right angles and one alpha with two betas. The only sum to
14 is two right angles. There is no exceptional extra angular star
at this isolated metric.

No repair was necessary. The final linear exhaustion and the
two longer nonlinear exclusions remain solver decisions without
proof traces. The successful support proves exact feasibility of
the relaxation and leaves geometric realization open.
