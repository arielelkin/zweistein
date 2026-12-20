# Monochrome pentagon rows with arbitrary repeated lengths

19 December 2026. Analytic proof, [independently reviewed](../reviews/rail-low-monochrome.md). No
priority or new metric claim.

**Theorem.** In each of two genuine convex pentagons select two
nonadjacent X sides. Call the remaining sides Y, comprising the
base and the two-edge roof. Suppose a whole-edge plane tiling
matches X to X within species and Y to Y with either species.
Then the unmarked pair admits a doubly periodic tiling. There are
no length restrictions, and either hand is allowed throughout.

Use the [two-rail lemma](pentagon-two-rail.md) including its imported
singleton classification. Assume neither species tiles by itself.
Pass to the stack in that lemma. Rows are monochrome, the two Y
multisets agree, and on either bank of every n consecutive tiles
of a row we see n/2 + o(n) roofs and n/2 + o(n) bases, uniformly.
In particular runs of either have a uniform bound. The cited proof
covers three distinct Y lengths. We work with repetitions.

## Blocks

At a crossing both banks of the seam have tile breaks. Every other
seam vertex has a tip on one bank and a break on the other. Between
crossings there is either one base against one base (zero tips) or
a chain of k consecutive tips, alternating banks. Indeed a roof
occupies exactly the two edges at its tip. At each end of a chain
the first or last roof edge meets a base. Chains have bounded
length by the uniform run bound. The order and counts here are
along the abstract seam, independent of its shape.

An end tip of a chain with k at least two faces a roof corner
beside a base corner. Call this a cap. A cap cannot occur between
two rows of the same species. To see it write D,C,T,G,E for the
cyclic native corners, T the tip, DE the base, and C the other
roof's corner in the cap. In the case of three equal Y lengths
we can use this notation freely. With Y multiset a,a,b and
base b there is no cap by length. With base a, the end tip's
edge on the base has length a, so the shared roof edge CT has
length b and TG has length a. In all possible cases TG = ED
in length. The equation T+C+D = 2π gives G+E = π, and
T+C+E = 2π gives G+D = π. The first is a Type 1 singleton
and the second a Type 2 singleton by TG = ED, as in the
[six-length restrictions](pentagons-six-lengths.md).
Here letters in angle equations denote interior angles.

Thus a same-species seam could have only zero-tip blocks and
isolated tips. Every isolated tip would need two bases, violating
the equal asymptotic counts of bases and roofs on both banks
together. The species therefore alternate by row.

The [independent base choices](pentagon-rail-equal.md) apply
whenever each tip species has a cap with the same shared roof
length c, the other roof length equal to the foreign base in
each species, and consistent choices of which roof edge is c.
The construction there uses only the equalities. Its corner C
in each species is the one offered by that species at the
foreign cap, and if the base corner E is used, the two X
lengths agree by the observed X join. With repeated roof
lengths one may choose which edge to name c independently in
each species, using the corner offered. The construction permits
changing seam parity and gives the desired periodic alternative.

If Y is a,a,b and both bases are b, any roof would force an
infinite chain. If both bases are a, every chain begins and ends
with an a edge and alternates lengths, so k is even. A chain
exists and supplies both caps at c = b. If just one base is b,
any cap shares an a edge since only a occurs on both roofs,
and the two other roof lengths equal the foreign bases. With all
Y lengths equal the same conclusion about compatible caps holds
automatically. Consequently we may assume that one tip species,
say A, has no caps anywhere, even allowing a cap that could be
used in the construction by angle and length alone if the other
species has an actual cap.

## Two sides of a B row

The remaining blocks are

* Z, a base against a base,
* I, an isolated A tip against two B bases,
* J, an isolated B tip against two A bases,
* K, a chain B,A,...,A,B with j ≥ 1 tips A and j+1 tips B.

There are K blocks with positive lower frequency on long intervals
of every seam. Indeed every edge between roofs belongs to such
a block, and two roof edges per roof against only one edge per
base imply the assertion by bounded block sizes and bank balance.
In particular B has a cap, so even a usable A cap inferred from
equalities is excluded. On a given seam write the letters also
for counts over n consecutive tiles of the B bank, ignoring
bounded end errors. A corresponding interval on the A bank has
n + o(n) tiles since both use 3/2 + o(1) edges per tile. The
difference of tip counts gives

    I = J + K + o(n).

Each I uses two consecutive B bases. On the other seam of this
B row they give two adjacent B roofs. All B roofs there belong
to J or K blocks. If the two are in different blocks, the join
is between two consecutive blocks of these kinds. The number of
such joins is at most J' + K' − εn + O(1), primes referring to
the other seam, for some fixed ε > 0. Indeed every run of B roofs
has bounded length and there are n/2 + o(n) roofs. Each run loses
one join. If no pair ever lay within a single block, we would
obtain I ≤ I' − εn + o(n) and the reverse inequality by exchanging
seams. Thus some pair lies within one K. The B base corners at
its join on one seam and the B roof corners at the very same X
join on the other both face A tips.

If the bases differ, B must have base a and roof a,b, since a
B base b could not occur in I. The two B roofs at the join
both present their a corners to the A tip (A roof a,a), so both
base corners opposite them are the corresponding native corner
at the same X slot. The two angle equations imply these roof
and base corners agree in measure, giving a usable A cap at a.
This finishes the unequal-base case.

Henceforth every Y length is the same. Put h = π − T_A > 0 and
write lower-case d,c,g,e for the angles D,C,G,E **minus π/2**,
with species subscripts. Their sum within a tile is its tip
deficit π − T. A pair facing an A tip sums to h and four
crossing angles in this notation sum to zero. At the join just
found the two B tiles must use different X slots. Otherwise
twice the same roof corner and twice the corresponding base corner
both give h and we have a usable A cap again. Thus B has equal X
lengths and

    c_B + g_B = d_B + e_B = h,       π − T_B = 2h.

## Equal legs

For either species with equal X lengths t in units of a Y edge
write the centered corners as

    d = m + w,   e = m − w,   c = u − m − v,   g = u − m + v,

where 2u is its tip deficit. Put the base horizontally from left
to right with D on the left and roof above the base line.
The chord from C to G is the following complex vector

    1 + 2t sin(m) exp(iw) = 2 cos(u) exp(i(w−v)).

The first expression follows by subtracting the X side vectors.
The roof is an isosceles triangle with angle T at its tip, so
the first roof edge has direction d+c and the chord direction
d+c−u. This gives the second expression. Since |w|,|v| < π/2,
taking imaginary parts after rotation by −w and also before
rotation gives

    sin w = 2 cos u sin v,
    sign(w−v) = sign(m w).

For B set w = p ≥ 0 by reflection and v = q. We have m = h/2,
u = h. The case p = 0 gives q = 0 and a usable A cap. Hence

    0 < q < p < π/2,      sin p = 2 cos h sin q.

In particular the B base corners are h/2 ± p, its roof corners
h/2 ± q, and at any I the two B bases must use different slots.

## The chain length is forced

In a K the A bank reads base, j roofs, base. Each of its j+1
internal joins has corner sum 2h. In this section omit A subscripts.

If j = 1 the two inward base corners sum to
4h − (c+g) = 3h + d+e. They must be the same larger base
corner. Thus c = g, and both roof ends join that same X slot,
requiring equal X lengths. The equal-leg identity gives d = e,
a contradiction.

If a join between roofs uses different slots then c+g = 2h and
d+e = −h. If c = g, both inward base corners equal h and the
same equal-X argument applies (the interior join already gives
equal X lengths). Otherwise every internal roof-roof join uses
different slots, so the two ends of the run present c and g
in some order. They require two different base corners summing
to 2h, impossible.

Thus every internal roof-roof join uses identical slots. The case
c = g would give c = g = h, d+e = −h and both inward base
corners equal to h. Therefore the other base corner is −2h,
so h < π/4. Even with unequal X lengths x,y this is impossible.
The roof chord has direction d+c−h/2 = (d−e)/2 = w and length
2 cos(h/2). Projecting the two X vectors and base onto this
direction gives

    2 cos(h/2) = cos w + (x+y) sin((d+e)/2) < 1,

contradicting h < π/4.

Now only one identical-slot join can be used, say c,c with
c = h. No roof can participate in two such joins. So j = 2,
and at both ends a base corner 2h − g joins g. The other
base corner is −2h. With unequal X lengths the inward corner
is necessarily e. With equal lengths we show next that
the inward corner is again e.

Each K has two A roofs with c facing inwards. Across the row
these tiles present two bases with d facing one another. If
d is the required inward corner and e differs, neither base
can be at a K end on that other seam. Both must occur in Z
or J. To deal with J, note that it requires two A base
corners summing to 2h. The choices have sums −4h, −g,
4h − 2g. Thus J requires g = −2h or g = h. The latter was
excluded. If g = −2h the base corners have values 4h and
−2h and J requires them both, forcing equal X lengths. In
that case |w| = 3h < π/2 and |v| = 3h/2, contrary to
sin(3h) = 2 cos(h/2) sin(3h/2). Thus J is absent.

Consequently on every seam the counts of I and K agree up to
o(n). B roof and base balance gives 3K = 2I + Z + o(n), so
I, K and Z each have count n/6 + o(n), using either row to
measure n. Two Z blocks per K on the opposite seam are
impossible. Also d = e with equal X lengths would imply c = g.
We conclude that all K use e inward and d outward, with

    d = −2h,      c = h,      e = 2h − g,      h < π/4.

## Crossing constraints

In this paragraph only, suppose A has equal X lengths. Then

    w = g/2 − 2h,     v = (g−h)/2,     m = −g/2,     w−v = −3h/2.

As 2 cos(h/2) > 1, the sine identity implies |w| > |v|
with the same sign. Hence w < 0 and the sign identity gives
g < 0. In fact −2h < g < 0. Otherwise t = |v| ≥ 3h/2 and

    sin(t+3h/2)/sin t ≤ 2 cos(3h/2) < 2 cos(h/2),

by the decreasing cotangent, contradicting the same identity.

Consider a long seam interval. Each K on the other seam of its
A row requires a crossing here between two d corners, at the
position of its internal c,c join. Indeed the two bases have
no intervening B tip since J is absent. Thus n/6 + o(n) such
crossings are required. The available d corners are two per K
and one per Z (counting slots, even in case of angle ties). At
least one such crossing uses a K end. The B angle there is a
roof corner h/2 ± q, and the other B angle is a roof corner
or a base corner h/2 ± p. Therefore

    3h ∈ {2q, p+q, p−q}.

Thus p = 2h or p ≥ 3h. Indeed p < 2h would give q < h by
the sine identity since 2h < π/2, excluding all three choices.
If p > 2h the sine identity
for B gives q > h, so p+q > 3h, while p−q < p. If 2q = 3h,
then sin p = 2 cos h sin(3h/2) > sin(3h), excluding p < 3h
for 3h ≤ π/2. For π/6 < h < π/4 the product on the right
of the equality exceeds 1.

Each I has an A end c. It cannot meet a K end at a crossing,
as the sum c+d plus the two B angles would be ±p ±q, nonzero.
If X lengths in A differ, only the d end of a Z or the c end
of another I has the right X length among remaining options. In
the latter case the crossing would require 2p = 3h. This is
impossible by the displayed three choices unless p+q = 2p,
2q = 2p or p−q = 2p, all excluded by 0 < q < p.
If X lengths agree the same exclusions hold. An additional
partner g from I would require 2h+g in {0, ±2p} and e from
Z would require 4h−g in {0, ±2p}. Neither works, since
−2h < g < 0 puts the first sum strictly between 0 and 2h,
and the second strictly between 4h and 6h, while 2p equals
4h or is at least 6h.

Thus all but o(n) of the Z ends d must meet I ends c. The
required d,d crossings now use all but o(n) of the K ends,
so almost every K on this seam adjoins another K on both
sides. This contradicts the uniform bound on consecutive B
roofs, since each K presents three B roofs. This proves the
theorem.

## Local consequence

Suppose now that X matches may change species and that at least
one species has a repetition among its Y lengths. In the limit
stack, **four consecutive monochrome rows suffice** for the same
conclusion. Indeed for any two adjacent monochrome rows the
frequency argument of the two-rail lemma is local to them.
A same-species seam is impossible by the cap argument above
for repeated Y. For distinct Y the bases match only bases,
so every roof would force an infinite chain, also impossible.
The four rows therefore alternate and share a repeated Y multiset.
Apply the proof just to their three intervening seams. Caps
can be taken on any of the three. Both A and B have an inner
row with both seams available. Use the inner B row for the
two-sided count of isolated tips and the inner A row for the
opposite-seam counts and crossing argument.

In particular for a pair lacking a periodic alternative, arbitrarily
long aligned monochrome stretches on four rows cannot occur.
Here alignment means starting at one tile on each row, with the
four starting tiles forming a chain of successive Y contacts,
and taking n tiles on both sides of each. Otherwise recenter
there with one tile fixed and take a placement limit, as in
the two-rail lemma. Whole edges, labels and strip incidence
persist, giving four monochrome rows.

The argument does not treat general changes of species across X
joins, prove that a suitable whole-edge witness exists, or restrict
partial contacts. No computation or metric realizability test is used.
