# Independent audit of endpoint matching and the sparse pentagon supports

19 December 2026. **Verdict valid** for the [conditional lemma](../lemmas/sparse-tori.md)
and the stated necessary test, including cuts with high rays.

## Claim and assumptions

Take a whole-edge plane tiling by the two genuine convex pentagons with
the specified length equalities, allowing both hands. Fix native indices
per tile even if its symmetry would allow multiple choices. For positive
limiting vertex frequencies along one common subsequence, I checked
the following implications.

* On `00112 00314`, containment in `0055 166 278 399 4488 5577` is impossible.
* On `00012 03044`, containment in
  `0066 0088 155 177 258 267 3366 3388 4444 999` or in
  `0055 0077 166 188 258 267 3355 3377 4444 999` is impossible.
  Containment in their union gives a doubly periodic alternative.
* With any whole-edge pentagon pair, filtering an allowed set containing
  the actual positive signed links of sizes three and four and actual
  positive individual high rays cannot delete any of them. A cut C for
  target t in that universe implies that positive t forces positive
  frequency of at least one member of C.

## Attempts to break the test

**Rare defects.** Arbitrarily many exceptional vertices of density
zero are harmless. For a fixed metric the positive minimum angle bounds
the valence, so vanishing density implies vanishing incident-ray density.
Positive area and bounded diameter bound all counts per unit area and
make fixed-width boundary errors negligible. Refining the subsequence
to include all signed and tile records preserves the unsigned limits.
At least one term has positive frequency by area coverage and bounded
valence. Neither a positive lower bound for each species nor uniformity
over different metrics is needed.

**Reversal, repeated labels and high vertices.** Mark each end of native
side i by flag 2i at its start and 2i+1 at its finish. Across a ray one
sees two flags x,y, possibly equal. At the opposite endpoint both flags
change by toggling the low bit. With the central side read from its
native start, the neighbor's positive sign there means y is odd. Its
native order then exchanges the endpoints. With y even the neighbor
starts there and needs reversed link traversal. These are exactly the
two cases of `neighbor`, including for two-sector records. For a low
link all choices of central occurrence are required, with reversal
available to normalize its sign. Coincident normalized readings express
identical obligations.

A high ray has no cyclic rotation symmetry imposed. In `entries`, the
first endpoint requires the displayed pair in the ray or its reversed,
sign-negated form. The last endpoint requires the swapped pair in those
same two forms. Thus the rotations used by `readings` cannot introduce
a wrong obligation. Each endpoint with its role fixed uniquely determines
its canonical term, so dictionary assignment cannot overwrite a distinct
term pair. Only graph nodes merge different high readings at the same
central corner. This allows free choice of the other ray there, which
can weaken the test. It preserves every actual tile. Even a high ray
with identical flags needs only a surviving occurrence. No assumption
about extending such rays to a complete high star is used.

**Spurious paths and iterations.** At a given layer the forward masks
record exactly the starts reaching each node. A backward bit can be
propagated along a particular edge precisely when the same start can
reach its tail and be reached again from its head in the remaining
steps. Pruning backward bits by the prefix never removes a closed walk.
The minimum-size choice of initial layer changes no closed walk. At
each deletion stage the opposite of every positive record remains by
side pairing, every such record occurs on some positive tile description
by finiteness, and each required reading of every positive low link is
witnessed. This proves survival by induction. All tests are monotone in
the available records, so larger inputs preserve all survivors of smaller
inputs. The loop only deletes, and equality of cardinalities for retained
and active records therefore suffices at termination.

**Cuts.** In [the implementation](../searches/sparse-tori.py), the starting
set contains the rejected target. Every successful block addition preserves
rejection by direct evaluation. Failed blocks split or leave a singleton
out. At termination U minus C contains the initial set and still rejects
t. If the true support avoided C, survival there would contradict positivity
of t. This includes an empty cut, which rules out t in U. Each omitted
singleton would restore t when added to the final set by monotonicity,
since it already did so when tested. This proves inclusion minimality
for this filter only. The argument requires canonical terms and a universe
covering the actual support, including all positive high rays.

## Independent finite checks

The [verifier](sparse-tori.py) enumerates all permutations and both orders
of each corner's two flags for the listed multisets, tests side equality
and identifies circular reorderings and reversed traversal. It marks
individual positions within each low link. Directed side choices match
both toggled flags. Each choice must have a four-step return, checked
by recursion, and a valid opposite choice. Requiring coverage of every
low position is safe even with repeated readings because every occurrence
of the link realizes all positions. The verifier imports no producer for
these claims or the cell verification.

The three lists give 9, 13, 13 links and all disappear. The union gives
19, of which 11 survive. Removing any one of these 11 from the surviving
set empties it. Any genuine nonempty support in the union therefore
requires all 11. Their corner multisets are
`0055 0088 166 177 258 3366 3377 4444 999`.

For the [cell](../certificates/sparse-tori.json) I used the independent
[corner adjacency checker](pentagons-six-lengths.py). Its 15 vertex
components have types `0058 167 258 3367 4444 999` with multiplicities
2, 4, 4, 2, 1, 2. Subtracting the equations for 0055 and 0088 gives
equal angles at 5 and 8. Subtracting those for 166 and 177 gives equality
at 6 and 7. These substitutions give every required angle sum, including
3367 from 3366. The checked reversing side identifications with circular
links of angle 2π yield a compact oriented flat surface. As in the
[six-length review](pentagons-six-lengths.md), the universal cover of
a component is the Euclidean plane and its free cocompact deck group
acts by translations. Lifting the glued disks gives a doubly periodic
tiling. Discovery search completeness is immaterial.

A separate comparison imports the producer and uses the 19-link union
plus all 74 unordered compatible flag pairs, allowing repetition, for
`00012 03044`. It checks the full set, every single deletion, rays alone,
and two cuts. The least rejected target in the low set gives a cut of
size ten. The singleton least ray gives a cut of size two. Independent
filtering confirms rejection on each complement and survival on restoring
any one cut term. The producer's 256 cell projections also passed.

Completed in the pinned environment on Python 3.12.16 with assertions
enabled, no solver decisions, seed or time limit. Replay from the root.

    mise exec -- conda run --no-capture-output -n arisearch python -B research/searches/sparse-tori.py
    mise exec -- conda run --no-capture-output -n arisearch python -B research/reviews/sparse-tori.py

## Defects, repairs and limits

No defect found. No repair required. These finite comparisons supplement
the general survival argument. The tests do not establish sufficiency,
realizability of any metric, or conclusions for other supports or
essential partial contacts. No new plane tiling is asserted.
