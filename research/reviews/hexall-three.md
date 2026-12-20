# Review of the three-length hexagon theorem

20 December 2026.

## Claim and assumptions

The [lemma](../lemmas/hexall-three.md) asserts that two genuine convex
hexagons, each with at least three distinct side lengths, admit a doubly
periodic tiling whenever they admit any tiling. This permits reflections,
partial contacts and omission. If the union contains at least four
lengths the [reviewed four-length theorem](hexall.md) applies directly.
Otherwise each word must use the same three lengths. Merely having three
lengths pooled across the pair does not imply this hypothesis.

I checked the reduction against the [hexagon limit](../lemmas/hexagon-limit-and-periodicity.md)
and [indexed development](../lemmas/two-hexagon-global-sft-encoding.md).
Subdivision and valence defects have perimeter-order counts, so the input
provides a trivalent whole-edge witness by the defect-free limit. Original
contacts need not survive. The imported unrestricted monohedral result
supplies a periodic construction if a species tiles alone. Otherwise
omission is impossible even in a limit of translates of the indexed
field, since that limit would also develop to a tiling. Disks omitting
either species thus have bounded radius. Traveling to a different
species within this bound also supplies mixed vertices within bounded
distance. Hence both species and mixed vertices have positive lower
densities in lattice windows.

## Counterexample attempts and verifier audit

1. **Equal words and asymmetric length names.** Repeated length words
   can represent different shapes. The [verifier](../searches/hexall_three.py)
   retains pairs with repetition, and its individual six-word minimizations
   preserve the length names. The joint key quotients only by a simultaneous
   permutation, independent dihedral actions and exchange. Independent
   reversal of a native word is a change of reference allowed because
   both hands occur in the alphabet. Neither the global renaming nor
   reflection imposes an equality of angles between different indices.
2. **Repeated corners, reflected links and pruning.** In the
   [shared checker](../searches/hexall.py) a positive corner goes from
   side i−1 to i and a negative one from i to i−1. Reversing the traversal
   flips every sign and preserves the unordered incident pair of near
   endpoints at each ray. Far endpoints flip both start/end bits.
   A realized link cannot be pruned while all its actual neighbors
   survive, so induction protects every actual link. All twelve corners
   must occur, and mixing requires a mixed link.
3. **Sparse roots.** A positive limiting link need not recur uniformly.
   In a common subsequence of counting squares, all zero-weight links
   together occur subquadratically often, also in a fixed enlargement.
   Each such occurrence spoils boundedly many radius-r centers. Hence
   every positive-weight link or species has an occurrence avoiding
   every zero-weight link within the prescribed disk. With link
   (c,j,k), the origin exits toward D1 at slot zero and the two other
   cells are D1 at slot four and D0 at slot two. Rotation, translation
   and reflection place any occurrence into this order. A species root
   can likewise choose positive hand and initial corner. Thus a failed
   disk forces a positive weight outside its mask or zero weight of
   its link root. This implication does not assume any disk extends.
4. **Real system.** The checker uses two independent six-entry blocks
   of centered interior angles summing to zero. Opposite equal sides
   allow the two-face periodic gluing when the intermediate angle
   sum vanishes. The resulting disequalities are therefore necessary.
   Boundary errors in endpoint and corner incidences are of perimeter
   order, negligible under normalization by the first species count.
   Multiplicities are retained. Self-opposite rays need no balance
   constraint, and the far endpoint of every other surviving ray
   exists after pruning. Grouping by native triple is safe since the
   link weights are nonnegative. Every positive weight implies a
   vanishing centered angle sum. Requiring at least one failed sum
   in each candidate gluing is necessary under absence of a doubly
   periodic escape.
5. **Self-identifications and omitted species in certificates.**
   Opposite boundary traversals glue equal sides, even within a face.
   Each corner has two incident seams, and the endpoint classes are
   circular links of three sectors. If every angle sum succeeds,
   a component is a compact oriented flat surface. Development of
   its complete simply connected cover is an isometry to the plane.
   Nonidentity deck maps act freely and preserve orientation, hence
   are translations. Cocompactness gives two independent periods.
   This works with the actual polygons for any realization of the
   assumed equalities, without a metric realization test on formal
   solutions of the linear system.

## Independent domain and certificate checks

I replayed the original verifier and ran a [second check](hexall-three.py)
using the [four-length review's routines](hexall.py). Both completed
in pinned Python 3.12.16 with Z3 4.16.0, assertions enabled, no timeout
and no sampling.

    mise exec -- conda run --no-capture-output -n arisearch python -B research/searches/hexall_three.py
    mise exec -- conda run --no-capture-output -n arisearch python -B research/reviews/hexall-three.py

The second check starts with all 3⁶−3·2⁶+3 = 540 surjective words
per species. Explicit expansion under simultaneous name permutation,
both dihedral actions and exchange partitions all 291,600 ordered pairs
into 297 orbits. Enumerating closed length walks with repeated arcs
allowed, pruning by reversed near-to-far corner pairs and requiring
all corners and a mixed link leaves 232. These agree one for one with
the [certificate](../certificates/hexall-three.json). For each stored
representative I checked the ordered surviving links and every ray
against the original implementation.

All 2,551 gluings agree under direct seam endpoint merging. An independent
table of permitted labels on the 6r² triangles, with domain filtering
and exhaustive branching, rejects every retained disk. Species roots
account for 843 radius-two and 88 radius-three failures. Link roots
account for 62 radius-two and 10 radius-three failures. The original
verifier returned UNSAT on all 232 final systems.

**Verdict — valid.** No proof defect found and no repair made.
This relies on the stated geometric dependencies and the Z3 decisions
for real linear arithmetic with Boolean combinations. The second check
does not certify those solver decisions. I did not rerun the exploratory
producer or depend on any failure of its bounded searches. The theorem
does not by itself decide the cases where one hexagon has fewer than
three lengths and the pair has at most three pooled lengths.
