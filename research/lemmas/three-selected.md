# Three sides matched to the same indices

19 December 2026. Synthesis of the independently reviewed
[nonparallel](../reviews/three-nonparallel.md) and
[parallel](../reviews/parallel-three.md) proofs.

**Theorem.** A finite family of genuine convex polygon species
admits a doubly periodic tiling if it admits a plane tiling
satisfying the following two conditions.

1. Some species A occurs within a fixed distance of every point.
2. After choosing a placement isometry for each A, there are three
   distinct side indices of A such that each of those sides contacts
   only the same index on another A along positive-length segments.

Both hands are available. Equalities of lengths and the other contacts
are unrestricted. The alternative need not retain the indexing or
the two conditions.

It suffices for condition 2 to hold for copies with centroids in
arbitrarily large disks. In particular it suffices that the number of
violating copies per unit area tend to zero in some growing squares.
Indeed packing disjoint disks of fixed radius would contradict such
decay if every disk contained a violation. Translate increasingly
large disks to the origin and use indexed placement compactness.
Condition 1 persists. Any positive-length contact in the limit
persists on a smaller open segment in all sufficiently late
approximants by looking away from vertices, as detailed in
[the overhang argument](private-triple-heading-overhang.md).
Thus condition 2 holds throughout the limit.

If two selected sides are parallel use [the chain proof](parallel-three.md).
Otherwise use [the triangle proof](three-nonparallel.md). Either gives
a translation period and the [one-period theorem](unrestricted-one-to-two-periods.md)
gives the conclusion.

**Two species.** In a whole-edge witness for any pair, if three side
lengths occur exactly once each among all slots and those slots are
on one species, a periodic alternative follows. Indeed absence of a
uniform presence bound for that species gives a whole-edge singleton
tiling by a placement limit, hence the [singleton escape](../reviews/four-private-path.md#singleton-dependencies).
Otherwise the three matches follow by length. More generally, take
limiting seam frequencies per unit area in growing squares, retaining
the indexing. In a counterexample each species has at most two slots
whose positive-frequency mates all have that same index on that
species. Otherwise all violations for three such slots have vanishing
density since there are finitely many indexed mate pairs.

Length uniqueness alone does not impose condition 2 across a
partial contact. No assertion here bounds the size of the periodic
alternative or requires use of all species.
