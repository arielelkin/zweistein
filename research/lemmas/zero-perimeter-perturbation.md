# Four-dimensional bound without a bound on block lengths

18 December 2026. The [fresh review](../reviews/zero-perimeter-revised.md)
confirmed the revised proof. Analytic.
The [first review](../reviews/zero-perimeter-perturbation.md) identified
a quantifier gap. The new mixed-block argument chooses a suitable tiling
of the pair and treats tileable strips separately. It removes the line
hypothesis on S and replaces the periodic area argument.

## Theorem

Suppose two genuine convex polygons tile the plane, neither alone, with
reflections and arbitrary partial contacts allowed. Let W be the real
space of rational-linear assignments on the joint rational span of the
native lengths closing both polygons in their given unit directions. Let
U ⊆ W require zero sum of assigned values on each polygon separately.
Then

    dim U ≤ 2,    d = dim W ≤ 4.

No cycle constraints or bounds on straight boundary runs are assumed.

## A sign lemma

Use the following slightly more general setting. Let S be a real linear
space of slot assignments, each obtained from a rational-linear assignment
on the joint length span. On **each** species assume every nonzero
restriction from S has exactly four cyclic sign changes after deleting
its zeros. Assume each species restriction has rank at most two and both
are nonzero. We show that dim S ≤ 2.

### Choosing a tiling with many mixed blocks

The assignments depend only on the prototypes. It suffices to choose
**one** plane tiling having Ω(R²) distinct blocks with sides of both
species and all incident centroids inside a square of side R, for
arbitrarily large R.

If the pair tiles no complete strip of positive width, no plane tiling
by the pair contains two distinct parallel complete boundary lines.
Indeed tile interiors cannot cross either line, and local finiteness
gives coverage of the closed strip by the tiles inside it. The exclusion
therefore holds also in every placement limit. Apply the geometric
mixed-block count and collar estimate in [mixed walks](zero-perimeter-mixed.md).
They use only this exclusion and uniform relative density of both
species from singleton exclusion, independently of d and visibility.

Otherwise, by [the strip theorem, §2](unrestricted-one-to-two-periods.md),
choose a minimum-width strip tiled periodically in its long direction.
Every internal straight run in it is bounded by the same section,
which applies to any tiling of that width. Both species occur, since
stacking a singleton strip would tile the plane. Join interior points
of unlike tiles inside the open strip by a path avoiding vertices and
crossing sides transversely. Some positive-length contact between
unlike tiles lies on an internal run. Stack identical strips by normal
translation through their width. The contact belongs to a finite mixed
block in the plane. A parallel internal run stays inside its strip.
If a transverse run continues through a seam, no native side along it
can straddle the seam, so both banks break there and the block ends.
The two independent translations replicate this block in Ω(R²) copies
with all incident centroids inside the square, since the incident set
is bounded and a bounded nonempty block has no nonzero period.

### Evaluation spaces

Suppose dim S ≥ 3. Let E and F denote the spans in S* of the slot
evaluations of A and B. These span S* together. Name the species so
that dim E = 2. Call a slot visible if its evaluation is nonzero.
A generic s in S avoids the kernels of all visible slots.

### Reinserting zeros

First, on **any** rank-two species, consecutive visible slots in cyclic
order (ignoring invisible slots) cannot be negative multiples of one
another. Otherwise choose a nonzero restriction annihilating the
common line of those evaluations. The surviving slots have four sign
changes. In the gap between successive survivors containing the indicated
pair, reinsert the deleted visible slots by a small generic perturbation
and also by its negative, preserving every survivor's sign. Each gap
retains at least its old number of changes, zero or one, by comparison
of its endpoints. The indicated pair contributes a change in both
perturbations. If the endpoints agree this already increases the count.
If they disagree, retaining just one change requires the ordered pair
of opposite signs to match the ordered endpoint signs. It cannot do
so for both perturbations. Either way some restriction exceeds four
changes. This argument allows arbitrarily many other slots vanishing
on the same line, even in the same gap.

Now take s generic on S. Add a sufficiently small positive or negative
multiple of the physical length assignment. This leaves all visible
signs unchanged and gives every invisible slot the same freely chosen
sign. The result is rational-linear, so it balances all finite blocks.
No species loses changes by inserting these signs. Neither can gain
any by [block sign variation](block-sign-variation.md), since both
species have uniform positive lower quadratic counts. Thus **each**
resulting full list has exactly four changes on each species.
In particular, a run of invisible slots must have visible endpoints
with opposite signs for every generic s. Otherwise choose the inserted
sign opposite their common sign. Such endpoints are necessarily
negative multiples, since independent evaluations admit matching
signs on an open set. Hence rank-two species have no invisible slots.

### Full graph and all sign tests

For bookkeeping replace each invisible evaluation by the same vector z,
a basis vector in a new summand of S* ⊕ ℝz. Keep the other evaluations
unchanged. Every generic sign pattern of this augmented list is realized
by the preceding small perturbation. Only signs are represented this
way. The augmented vectors themselves need not balance a block.

Take the [block graph](block-sign-variation.md) on **all** slots in a
square of side R. For each of the finitely many augmented sign patterns
use one actual perturbed assignment. By the counting identity of
[zero-perimeter assignments](zero-perimeter.md), all but O(R) walks
have exactly 2−Δ/π unchanged gaps simultaneously for all these patterns,
where Δ is their sum of tile turns. Indeed all tile counts equal four,
finite complete blocks contribute at least two changes and the number
of unbounded or incomplete blocks is O(R). Thus for each pattern the
total walk excess over 2−Δ/π is O(R). Since Δ/π is a positive integer,
retained walks have at most one unchanged gap and bounded length.
There are O(R) incidences on discarded walks, by summing Δ/π bounded
by two plus the excess for one fixed pattern, and using the positive
minimum tile turn and alternation of tile and block gaps.

On each retained walk the **augmented** evaluations span at most two
dimensions. Three independent occurrences in walk order allow signs
forcing at least one unchanged gap between the first and second and
another between the second and third. Indeed given the initial sign,
changing at all intervening gaps prescribes the terminal sign uniquely
with the fixed bank factors. Prescribe the other sign at both steps
and perturb to generic. This uses only sign realizability.
Also, if a tile gap always agrees, every other gap must always change,
so its two evaluations are collinear, whatever the bank factors.
In this case the entire walk is collinear.

Each of the Ω(R²) mixed blocks in the chosen tiling supplies a distinct
gap changing species in cyclic order, since all its incidences are
included. Thus some retained walk is mixed.

### Contradiction on that walk

Take any A tile gap there. Its two evaluations are visible. If independent,
the whole walk lies in E. If dependent, they are positive multiples by
reinsertion, so the gap always agrees and the whole walk is collinear
in E. In either case every B incidence lies in E and hence cannot be z.
Thus E and F intersect nontrivially. Since their sum has dimension at
least three, F has rank two and their intersection is a line.

A B tile gap on the walk therefore joins two collinear visible evaluations.
By reinsertion they are positive multiples. The gap always agrees,
forcing the entire walk collinear. Then the A gap always agrees as well,
a contradiction. This proves the sign lemma.

## Application and limits

For S = U the four-change and rank conclusions follow from
[zero-perimeter assignments](zero-perimeter.md). If dim U ≥ 3 both
species restrictions are nonzero, contradicting the sign lemma.

Finally U has codimension at most two in W, proving d ≤ 4. In particular
the d ≥ 5 criterion cannot yield a tileable aperiodic pair. Nothing
here supplies a period for d ≤ 4 or proves that the weighted areas
then admit a determinant representation over the direction field.
