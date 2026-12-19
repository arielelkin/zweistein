# Reduced continuous closure on the remaining right-angle signatures

18 December 2026. **Exact solver evidence. Independent review requested.**

The replay takes the 78 remaining rank-two right signatures from the
[reviewed count](../reviews/three-angle-right-glide-strips.md).
It keeps the original oriented incidence relaxation and requires a
mixed block. This is necessary for the prospective aperiodic pairs
by the [original mixed-contact argument](three-angle-right-continuous-flow.md).
For the persistent inventory both nonright angles are distinct
and obtuse, so the metric also imposes s>c and c≠1/2 in the
original chart c,s>0 and c²+s²=1. The original relaxed chart had
allowed extra convex angles.

Every active block imposes a homogeneous rational linear equation
among indexed lengths. Before each metric check, form the matrix
of these rows and the exact aliases. Its rational reduced row
echelon form expresses each pivot length as a linear combination
of free lengths. Substitute these expressions simultaneously into
the positivity and exact signature constraints and the polynomial
closure equations. This is a linear parametrization of the entire
equation kernel and preserves satisfiability of the metric check.
It also eliminates variables before nonlinear solving.

If the resulting system is UNSAT, rule out simultaneous use of
the active equality rows in the linear system. Each row is encoded
as a disjunction over all the blocks supplying it, after identifying
rows differing by sign. Any compatible metric on a support using
those rows would contradict the nonlinear result. No timeout or
iteration-limit model is blocked. A final UNSAT return either
finds no incidence with required mixed support or exhausts the
row supports through sound metric exclusions.

The [retained 78 cases](../certificates/three-angle-right-reduced-sweep.txt)
give 30 UNSAT, 43 relaxed SAT, 4 unknown and 1 iteration limit.
This leaves 48 signatures in the original rank-two domain.
The 30 are additional solver exclusions, without independently
checkable UNSAT certificates. SAT still gives no plane-tiling result.
Higher alias ranks and the geometric realization or exclusion of
the remaining metrics are open. The
[crossed-annulus escape](../lemmas/three-angle-right-crossed-annulus.md)
decides a metric subfamily of one survivor.

The default uses a 3000 ms timeout per check and ten support
checks per signature. Each signature uses a fresh process, with
three processes scheduled at a time. Timeout outcomes may vary.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/three-angle-right-reduced-sweep.py
