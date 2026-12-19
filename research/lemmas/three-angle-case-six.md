# Unequal three-angle case 6 outside a finite union of small subspaces

18 December 2026. **Internal proof awaiting review.** No novelty claim.
Use case 6 of the [unequal inventory](three-angle-whole.md). Angles
0,1,2 equal 3,4,5 in units of π/7. Use the indexed words

    P = 00222     sides A, L, C, D, l
    Q = 11112     sides x, y, z, v, u

in cyclic order, with the first side between the first two letters.
Use the six-dimensional space U of signed lengths satisfying vector
closure in each polygon. All actual lengths must be positive.

Outside an explicit finite union of subspaces of U of dimension at
most three, signatures of equalities between sums of up to 45
indexed lengths with repetition determine both existence of a tiling
and existence of a tiling with a nonzero translation. Thus this
complement reduces to finitely many algebraic samples as in
[the companion result](three-angle-unequal-banks.md). The exceptional
subspaces remain open, even as regards short signatures.

## Local compulsory equations

Use straight blocks cut at simultaneous endpoints and internal sides
as in the companion result. The only straight fan is 01. Hence every
bank's internal list alternates A with a choice among x,y,z.

Call a slot among x,y,z used if in some such list it occurs flanked
by two internal A sides. At either flank of this occurrence the
transverse side of P is L or l, ending at 2. Denote it by h. The
opposing Q side starts at 1. Its bank must end simultaneously with h,
since 2 cannot meet a flat and h has no earlier endpoint. Thus:

* If the opposing side is u or v, it also ends at 2, forcing h to
  equal that slot.
* Otherwise the opposing bank is an alternating list starting with
  that Q side. Every further side starts at 0 of P or 1 of Q in
  alternation, and only the final side can end at 2. Thus h equals
  a sum of Q slots and copies of A, with possibly one terminal L or l
  in place of the last P side.

All P sides other than A are shorter than 5A by the projection in the
companion result. More precisely write s = sin(π/14), t = cos(π/7).
Projection in the two coordinates gives

    A = s(L+l) + t(C+D),       |L−l| ≤ sin(π/7)(C+D)/cos(π/14).

Here s>1/5 by concavity as in the companion result, t>1/2, and
sin(π/7)/cos(π/14)=2s<1/2. Therefore

    max(L,l) ≤ (L+l)/2 + (C+D)/4 < 5A/2.

At most two copies of A fit, so the list has at most six terms,
including at most three Q terms. In fact if three Q terms occur,
h>2A and C+D < 6A/5, giving min(L,l)>7A/5. Its Q terms then sum
to less than A/2.

## The exceptional union

Take all subspaces obtained by imposing three independent (on U)
equations of sums with at most six terms per side. We claim any
witness using two of x,y,z of different numerical lengths places
its metric in this union. All equations below are the local equations
just derived. We show raw independence first.

If x,z are used with different lengths, u,v equal legs by their
flank equations. They must be different since projecting perpendicular
to Q side y gives

    sin(3π/7)(x−z) = ±sin(π/7)(u−v).

A transverse equation starting with y supplies a third independent
row, and the P projections of these three rows have rank at least two.

Otherwise suppose x,y are used with different lengths, reflecting
Q if needed. Then u equals a leg, and all three slots y,x,z start
transverse equations from the other flank of x and both flanks of y.
No such equation can have all three slots in its Q sum. Otherwise
x+y+z<A/2 and u>7A/5, contradicting projection along y,

    y + s(x+z) = t(u+v).

Therefore the Q projections onto x,y,z span at least two dimensions
(their union of supports has size three but no single support does).
Together with u this gives raw rank at least three. The P projections
also span at least two dimensions. Indeed, if all are proportional
to the leg slot identified with u, no equation uses A or subtracts
another leg. Subtracting the same leg would violate positivity.
Hence each of x,y,z would equal that same leg, a contradiction.
Select two rows with independent P projections and extend them
to three raw independent rows.

In either case the three selected rows stay independent on U.
The three slots A,L,l are free on P closure since the remaining
two directions are nonparallel. Thus any real dependence would be
proportional to a rational dependence after projecting to P, where
the three projected integer rows have rank two if dependent.
The resulting nonzero rational Q row cannot annihilate Q closure.
Indeed such a row would be evaluations of a fixed vector on the
five directions, ordered u,x,y,z,v with successive turn 3π/7.
At each interior index the neighboring entries sum to 2s times
the entry itself. Since 2s is an algebraic integer (a root of unity
plus its inverse) strictly between zero and one it is irrational.
Hence all interior entries vanish, as do the other two. This proves
the claim.

## Cancellation on the complement

If any slot is used, all used slots have one length B. Both adjacent
sides of a used Q slot are below 5A by the transverse equations.
The two remaining Q sides have directions separated by 2π/7 or 3π/7.
The magnitude of their sum is at least either length, since the dot
product is positive. Closure therefore bounds each by B+10A.
Every native length is below 10(A+B).

Remove the at most two noninternal ends of each bank. In the remaining
alternating list remove the first and last entries if they are Q
slots, counting each removed entry once. Every remaining Q entry
was flanked by internal A sides, so this remainder has total
k(A+B) plus at most one extra A. All removed and extra lengths total
less than 41(A+B) on each bank. To obtain a smaller cutoff, note that
the two neighbors of a used Q slot are actually below 5A/2 by the
leg bound. The same vector argument gives B+5A for either remaining
side, so every native length is below 5(A+B). The removed and extra
total is below 21(A+B). Thus k differs by at most 20 between banks.
Replace all used Q slots by one representative using their pairwise
equalities and cancel pairs, leaving at most 45 terms on either side.
If no slot is used each bank has at most five sides by alternation.
On periodic line blocks every Q side is used and cyclic alternation
forces equal pair counts per lap. All these equalities transfer
by the stated signature, including for different target orderings,
as in the companion result. No plane tiling or periodic map is
inferred from a surviving metric signature.
