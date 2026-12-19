# Large dissections by similar pentagons force rational angles or a periodic escape

18 December 2026. The [first review](../reviews/similar-pentagon-rational-angles-sol.md) and
[second review](../reviews/similar-pentagon-revised.md) confirmed the revised proof.
The substitution corollary depends on the linear factor lemma.

## Statement

Let P be a genuine convex pentagon. Suppose P admits a finite dissection
by similar copies of P, of either hand, each of diameter strictly less
than every side of P. Then either two adjacent interior angles of P
sum to π, or every interior angle is a rational multiple of π.

In particular this applies if P admits *any* nontrivial dissection
by finitely many similar copies. In such a dissection each child has
strictly smaller area and hence smaller diameter. Iterating inside
each child achieves the diameter hypothesis. Partial contacts need
no separate restriction.

The adjacent supplementary case gives a monohedral periodic tiling
by the [half-turn construction](two-angle-pentagon-pair-cairo-reduction.md).
This result imposes no dissection hypothesis on general plane tilings.

## Two corner rules

Use angle units π. Assume no adjacent angles sum to 1. The five
entries sum to 3, so any three distinct **slots** sum to more than
1, whether their values repeat or not.

Call an angle flat-compatible if it occurs as a summand of 1 in
a sum of native angles with repetitions. Call it atomic if it
cannot be written as a sum of two or more native angles with
repetitions. Every angle is a nonnegative integer combination
of atomic values by descending in the finite set of values.

Every atomic value must have a native occurrence flanked by two
flat-compatible entries. Indeed, at the corresponding parent
corner a single child must occupy the entire angle. Each of the
two neighboring child corners lies in an open parent side by the
diameter bound, and there the child angles sum to 1. This rule
requires just one suitable occurrence per value.

Select an occurrence of the smallest angle a with such flanks,
possible because a is atomic. Write the cyclic list as

    a, X, U, V, Y.

In particular X,Y are flat-compatible.

## Reducing to one angle family

First suppose two slots among X,U,V,Y sum to 1. The remaining two
sum to 2−a, so each exceeds 1−a and cannot be flat-compatible.
Hence the supplementary slots must be X,Y. The nonflat U,V cannot
equal X or Y and exceed a since a < 1/2 (use a ≤ X,Y and no
adjacent supplementary pair). Neither U nor V can be atomic since
each occurrence is next to a nonflat slot. Likewise X,Y cannot be
atomic unless equal to a, since each occurrence is next to U or V.
All angles are therefore integer multiples of a and rational by
their sum.

We may now assume no two distinct slots among X,U,V,Y sum to 1.
For each flat-compatible entry Z among these four we have

    1 = h Z + k a,   h ≥ 1 and k ≥ 0 integers.

Indeed in a sum for 1 containing Z, a second slot W among the
four would give either a forbidden pair or a sum at least
Z+W+a > 1. Thus the terms use just the slot of Z and the
selected a. Repeating the same slot is permitted.

If a is rational all flat-compatible values are rational. If there
were irrational entries, both U and V would then be irrational
by the total sum, hence nonflat and adjacent. Neither can be atomic,
so every atom is rational, impossible. Hence assume a irrational.

Not all four can be flat-compatible. Otherwise the equations
above and total sum give ∑ 1/h = 3 and ∑ k/h = 1. The former
requires two h equal to 1 and two equal to 2. But h = 1
requires k ≥ 1, contradicting the latter equality.

By reversing order if necessary take V nonflat. Its two neighbors
U,Y cannot be atomic at those occurrences. If U too were nonflat,
each of the four slots would be adjacent to a nonflat angle.
Only a could be atomic, impossible. Thus U is flat-compatible.

Write X,U,Y as (1−k_i a)/h_i. At least two h_i equal 1.
Indeed

    V = 3 − ∑ 1/h_i + (∑ k_i/h_i − 1)a.

With just one h_i equal to 1, the constant term is at least 1
and the linear coefficient nonnegative. With none, V ≥ 3/2−a > 1
since a < 1/2 by flat compatibility of X and minimality of a.

The two entries with denominator 1 will be called 1−r a and
1−s a, with s ≥ 2 since at least one is adjacent to a.
Call the third entry Z=(1−k a)/h. When all denominators equal
1 take Z=X, hence k ≥ 2 in that case. Thus

    V = 1−Z+(r+s−1)a,    r ≥ 1, s ≥ 2, k ≥ 0.

## Star inventory in the dissection

Write N for the number of children. Below all counts use indexed
slots, including repetitions. At a point in the dissection, angles
of incident child corners sum to 2, to 1 (including an interior
straight incidence), or to a parent corner angle. At most one
child can contribute a straight incidence at a child corner.
In any equality compare constant and linear coefficients in a,
since a is irrational.

First take h ≥ 2. Put w = r+s−1 ≥ 2. Then Z = 1/h − (k/h)a
and V = (h−1)/h + (k/h+w)a. Each nonparent-corner star with
V must include at least one Z. Indeed without Z the constant
equation is

    m(h−1)/h + l = 1 or 2,

where m ≥ 1 counts V and l counts the two denominator-1 slots together. For l=0
all present coefficients of a are positive. Otherwise l=1
and m=h/(h−1), forcing h=m=2. Then the two V coefficients
sum to k+2w, greater than the deficit r or s
of the denominator-1 slot present. Again the linear equation fails. Furthermore
no such star has two or more V even allowing Z. If m ≥ 2
then the constant equation leaves at most two Z, and if
l=1 it allows none as just discussed. With l=0 the m positive
coefficients k/h+w outweigh at most two coefficients −k/h.

At parent corners V can occur only at the V corner and at most
once there. For a denominator-1 slot the constant 1 precludes a further denominator-1 slot alongside V. It allows at most one Z alongside V, so
the total linear coefficient would be positive. At the other
parent corners the same comparisons suffice. In detail the parent a has
zero constant. The parent Z requires exactly one child Z
and no other angle since the only alternative positive constant
could come from V when h=2, with a strictly larger linear
coefficient. The parent V requires one child V with no other
angle, or h−1 copies of Z plus possibly copies of a.
Hence at least N−1 copies of Z are required by the V stars
away from parent corners. The parent Z requires one more.
Consequently the parent V cannot take any Z and must use one
child V. If Z is adjacent to a, the atomic parent a puts Z
at an open-side flat star. Otherwise Z=U and the parent V
puts Z at such a star. Indeed a and V are each unique by
the constant and linear coefficients. But a flat star cannot
include V, since its constant allows only one V and one Z
or two V when h=2, with positive linear coefficient in either
case. This exceeds the N copies available.

Finally take h=1. There are two small angles a and V=j a,
where j=k+r+s−1, and three angles of constant 1 with
deficits k,r,s. Let their sorted deficits be p ≥ q ≥ t.
Then q ≥ 2 and j ≥ p+q. At a nonparent star containing V
the constant term requires one or two constant-1 angles.
One cannot supply deficit j. Two must both have deficits
at least q (a smaller deficit paired with at most p would
fall short). Two V are impossible as 2j > 2p. At parent
corners only the V corner can take V, once at most, by the
same deficit bound and the small parent a. Hence at least
2(N−1) slots of deficit at least q are needed away from
parent corners. If t ≥ 2 then j > p+q so only two copies
of a unique largest deficit could work. These require
2(N−1) copies while the parent of deficit p also requires
one, impossible. If t=1 there are exactly two slots of
deficit at least q per child. The parent corners of deficits
p,q require one each, using up the entire supply. Yet the
atomic parent a places both X,Y on open sides with deficits
at least 2, thus at least q. These flat stars cannot include
V. This final contradiction proves the claim.

## Scope

Combining with the [linear inflation field test](substitution-linear-angle-field.md),
a primitive two-size substitution with irrational area multiplier,
a one-child image and a pentagonal base can only meet the adjacent supplementary
escape. This includes all 67 positive-d irrational small multipliers
in the [two-size census](two-size-pentagon-small-inflation-and-boundary-module.md)
and requires no upper bound on the multiplier. It does not settle
rational-angle pentagons at integer area multiplier, positive-conjugate
area multipliers with both images nontrivial, substitutions
of unrelated shapes, or general plane tilings.
