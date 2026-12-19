# Exact univariate closure of three rank-two timeouts

18 December 2026. The [independent review](../reviews/three-angle-right-univariate.md)
confirmed the metric test and solver replay. The solver exclusions
have no standalone proof traces.

The three signatures are 00 ((0,7),(2,9)), 00 ((2,9),(4,7)),
and 01 ((1,7),(4,9)). These were the only timeouts still open after
the [targeted longer replay](../reviews/three-angle-right-reduced.md).
The underlying oriented incidence model and exact aliases are the
same as in the [reduced test](three-angle-right-reduced-closure.md).
The nonlinear metric oracle is replaced by exact real-root isolation
and strict linear inequality feasibility. The one-dimensional metric
chart includes isolated feasible angles.

Let t = tan(b/2), c = (1−t²)/(1+t²), and s = 2t/(1+t²).
The chart is √2−1 < t < 1 and excludes 1/√3. For each positive
block support, assemble the alias equations, the active bank equations
and the four direction closure equations as a matrix M(t) in the ten
native lengths. The bank equations are rational constants and the
angle-dependent rows have coefficients in Q(t).

Compute a basis K(t) of the nullspace over Q(t), taken as columns.
Its specialization spans at any point where it is defined and M(t)
has constant rank. The kernel returned by elimination has a unit
coordinate block on its free columns, so its independent columns stay
independent wherever defined. A nonzero maximal minor of M(t)
prevents rank drops away from its roots. The original matrix has no
poles in the real chart. At all exceptional points the checker
recomputes the kernel from the specialized matrix over the algebraic
reals. Away from the cut points admissibility means that every native
length, expressed as a row of K(t) on the free coordinates, is
strictly positive. In addition none of the required disequality forms
may be identically zero on the kernel. These tests are sufficient:
if the strict inequalities are feasible their solution set in the
kernel is a nonempty open set, and finitely many proper linear
hyperplanes cannot cover it.

All searched supports have generic nullity at most two. The checker
returns unknown for greater generic nullity. For nullity one, signs of
the entries determine feasibility. For nullity two, eliminating the
second free coordinate by strict Fourier–Motzkin produces one-variable
constraints whose coefficients are existing entries and signed
two-by-two determinants. Their signs likewise determine feasibility.
Thus inequalities and disequalities have constant feasibility between
roots of the numerators and denominators of these expressions and of
the selected rank minor. The checker isolates these real roots
exactly, checks one dyadic rational per open interval and checks
every permitted cut point itself. At a cut point it uses
Fourier–Motzkin regardless of the specialized kernel dimension.
There is no floating-point comparison or sampling assumption.

Every failed metric support supplies the same sound row blocker as
in the original reduction. A final UNSAT still depends on Z3's
linear support search. This replay supplies the exact independent
metric procedure and retained rows, but no independently checkable
proof trace for the last linear UNSAT.

## Results

The [retained replay](../certificates/three-angle-right-univariate.txt)
records all support rows. The two 00 signatures are UNSAT after one
and three metric support checks respectively. The 01 signature is
relaxed SAT on the second support, whose generic rank is ten and
whose kernel is nonzero at an isolated angle. Its
t is the unique root of 7t⁶−35t⁴+21t²−1 in (797/1000,798/1000).
The algebraic root, positive native lengths and nonaliased lengths
pass exact tests. The SAT result establishes incidence relaxation
feasibility only. A later [exact construction](three-angle-right-isolated-corona.md)
gives a periodic tiling at this particular metric.

The original 78 now comprise 34 exclusions and 44 relaxed SAT
signatures when combined with the original reduced sweep and its
targeted longer replay. The 44 signatures still need classification.

Run with Python in the locked arisearch environment, which includes
the Sage libraries. Cases 0, 1, and 2 correspond in order to the
signatures above.

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/three-angle-right-univariate.py 0
    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/three-angle-right-univariate.py 1
    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/three-angle-right-univariate.py 2

The linear check timeout is 15,000 ms and the support limit is 60.
The metric checker has no internal timeout. The verified replay
uses no numerical tolerance.
