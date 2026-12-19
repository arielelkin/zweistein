# Changing Cairo hubs

18 December 2026. **Verdict valid within the computational scope** of
[the claim and script](../searches/fan-cairo.md). No repair needed.
Two genuine pentagons of cyclic angles 90,120,90,120,120 admitting a
whole-edge plane assembly admit a periodic one with at most 36 tiles
per translation cell, allowing either species to be omitted.

I checked whether a missing base could spoil the grid. At a triple
every pair of emanating edges bounds a sector. Distinct bases there
would both be bases of that one sector, impossible. Each base endpoint
counts twice among the tiles and every triple counts three times, so
the O(R) defect estimate really follows. Sparse defects need not be
absent in the original tiling. The limit construction suffices because
every fixed edge-neighborhood has finitely many exact continuations
and bounded geometric extent. Complete edge-neighborhoods propagate
around a vertex by successive positive angles until no gap remains.
This supplies the claimed open and closed union.

Contraction does not identify a third vertex of the same tile with
the base. An edge from that vertex to either base endpoint would be a
diagonal inside a strictly convex pentagon. Local finiteness allows
disjoint surgery along the bases. Giving each resulting quadrilateral
a unit square metric yields a plane with flat stars. The finite-star
completeness argument works also if some neighboring squares recur,
since the eight-neighbor ring maps locally isometrically on its
interior. In the developed grid the alternating vertex types make
the two hub rays opposite at every contracted vertex. Splitting it
pairs each hub with a corner ray, never both hubs together. The
restored boundary belongs to two disks and has one turn of each sign.
Adjacent disks cannot reverse the two-edge-first convention since
the reversal exchanges both signs and order.

I checked the second role by reversing the boundary starting at C,
which gives b,a,d,g,c. In either role the spoke test compares last
and first lengths and the side triple is exactly the third, fourth
and next second lengths. Possible base and nonbase coincidences
cannot delete any compatible whole profile. All sectors in a hub
wedge fit by convexity and the glued disk relies only on the listed
profiles and fixed angles. A torus solution therefore develops to
the required whole-edge tiling, with four sectors per square.

I replayed the stated command and obtained 6818 empty cores, 1450
size-two tori and 12 size-three tori. The growth recursion starts
with 0 and either repeats a previous index or adds exactly the next
one, covering the Bell number 4140 once before doubling. Every disk
rotation is present, so direction-independent removal is safe. DFS
retains separate direction tests for repeated neighbors at size two,
reschedules every shrink and branches exhaustively. Trust remains
in the finite Python run without independent traces. This does not
extend to T junctions, where the base matching need not survive.
