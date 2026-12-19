# Area index on the first feasible right-angle supports

18 December 2026. **Independent review requested.** This replay
tests one feasible active row support for each of the 43 SAT
signatures in the reduced sweep. The 44th, exposed by the univariate
replay, is addressed by the [isolated corona search](three-angle-right-isolated-corona.md).
Additional supports within these signatures are outside the replay.

For each support, put the active bank equalities, aliases, and
four closure rows into a matrix over Q(t), with t the tangent of
half the beta exterior turn. A full-rank minor determines all
possible rank drops in the angle chart. The script checks the ranks
exactly at its algebraic roots. This includes rank drops for
which the native lengths might fail to realize the support.

For 36 of the first 43 supports the kernel dimension is at most
three at every angle in the chart. The realized metric supplies a
positive direction for every positive-density combination of the
two area forms, so the negative index on that kernel is at most
two. The 44th support at its feasible angle has a one-dimensional
kernel and likewise passes.

The other seven supports have dimension four with no rank drop
in the chart. Their equation rows span a two-dimensional annihilator
of the signed closure space. Use the inverse-form test from the
[bounded-bank area lemma](../lemmas/three-angle-bank-area-test.md).
Each turn matrix H contributes -cot(turn) to its two neighboring
diagonal entries and csc(turn) between them. The dual combination
is proportional to H(P)+rH(Q) after multiplying by r, where r is
the positive ratio from rQ(P)+Q(Q). The code further multiplies
by the positive product d*s to clear all sine denominators. The
right, alpha, and beta turns have respectively the cosine/sine
pairs (0,1), (a,d), and (c,s). The inequalities enforce nonpositive
diagonal and nonnegative two-row principal minors on the full
list of equality rows. This tests negative semidefiniteness on
their span, because some pair spans the two-dimensional quotient
and those two diagonals and determinant suffice on that pair.

All seven retain SAT for a positive density ratio and valid metric
with the same active equations. This is solver evidence about the
area relaxation. The [retained gate replay](../certificates/three-angle-right-support-area-gate.txt)
contains the dimension calculations and solver outcomes.
Area tests are diagnostic and add no support blockers. Enlarging
a bank support can shrink its kernel and remove negative directions,
so row blockers based on this area test would need a separate
justification.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/three-angle-right-support-area.py --area
