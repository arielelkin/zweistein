# Hostile review of the two unequal-inventory refinements

18 December 2026. **Verdict invalid as originally written** for
the rank computation, **unresolved pending fresh review** of the
repaired arguments. Both cutoff claims retain their original scope.

In [case 5 propagation](../lemmas/three-angle-case-five-propagation.md)
I tested a 1 of P at a straight fan, repeated slots and reversal.
A 1 of P need not be Q. This creates a missing terminal body side
in the inherited [case 5 proof](../lemmas/three-angle-case-five.md).
I added its exclusion by simultaneous termination and vertical
projection, and required a Q side explicitly in the enlarged fan
definition. Every fan used in the induction qualifies because the
next side belongs to that same Q. In the disjoint pair case the
cyclic traversal really is x,u,v,z. At an interior support point
all indices from both extremes occur, even if a slot repeats.
The exceptional singleton count uses the imbalance bound of two
on each contiguous run, and there is only one run on a bank.
No other defect found.

In [case 6](../lemmas/three-angle-case-six-body.md) the inequality
15>14 forces at least one lower neighbor, and the 22 side forces
simultaneous ends. The bound of five W entries uses at most one
internal A, up to two internal Q slots and two ends.
From T=2−β², βT=T−1 one gets T/β=2T+β.
This reproduces the body formula. Dividing by T gives independent
nonconstant parts on A and H modulo rational coefficients.
The only remaining possible rational plane has zero G coordinate.
A terminal leg could affect that coordinate only if the other
leg starts the equation, giving a nonzero G coefficient itself.
Consecutive occurrences therefore exclude this plane. The rational
basis extension and coverage test use the irrational neighbor
recurrence on Q and all three P coordinates. The three identities
follow also in basis 1,β,β² as checked in the independent script.

The original determinant solution negated l. In particular its
putative survivor at d=1 had negative l vector relative to the
equation l=2A+x+v. I replaced the sign and removed the spurious
survivor. The corrected test and independent enumeration both
give 130 possible rows and zero survivors. The latter generates
directed lists of lengths one through five before forgetting order,
including terminal legs only in length two. Six would require
three A sides or two A sides and a terminal leg, both impossible.
It solves each nonsingular triple with SymPy rational inversion.
An initial development loop included length six and failed the
row count assertion. No result depends on that run.

Locked environment, no timeout or randomness, assertions enabled.
Both replays completed.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/three_angle_six_rank.py
    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/three_angle_body.py

The rank defect is confined to the body refinement. The fan defect
affects the original case 5 proof and propagation, not case 6 where
P lacks a 1. This review supplies repairs and cannot serve as their
independent validation. No metric classification follows.
