# Audit of five pooled lengths with at least four on each pentagon

19 December 2026. **Verdict valid** for the
[five-length implication](../lemmas/pentagons-five-more.md).

## Claim and hypotheses

The claim concerns genuine convex pentagons, each with at least four
lengths and at least five in their union. One whole-edge plane tiling
suffices to imply some doubly periodic unmarked alternative, possibly
omitting a species. Both hands are allowed. I used the reviewed
[six-length theorem](pentagons-six-lengths.md) for all larger palettes,
the [distinct case](pentagons-distinct-whole.md) when both have five,
and the [palette reductions](pentagon-rail-palette.md) and
[mark theorem](pentagon-marks.md) in the remaining domain.
The [337 audit](five-1134.md) treats the exceptional word separately.

The six-length monohedral and angle restrictions do not use the
number of distinct lengths. The verifier applies the table tests
directly to both cyclic orders as in the six-length audit. It keeps
both species at positive limiting density after the singleton
escape. For a fixed metric the positive minimum angle bounds valence,
even though there is no such bound in the search across metrics.
Hence zero limiting high vertex density forces zero high incidence.
All counts, including the anchor splits, have finitely many indices
for that metric. A common convergent subsequence suffices. Changing
from the position of a vertex to the centroid of one of its tiles
changes the cut by bounded width and incurs only perimeter error.

## Independent domain and coverage

[Verifier](pentagons-five-more.py), using the orbit, palette and
gluing helpers of the prior independent checker. Neither checker
imports a search producer. Replay from the repository root with
assertions enabled.

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/pentagons-five-more.py

Python 3.12.16 and Z3 4.16.0, exact QF_LRA, solver defaults without
explicit seed, timeout or resource limit. The complete run grouped
42,525 partitions of ten slots into five blocks by independent
rotations, reversals, species exchange and renaming by first
occurrence. Of 354 representatives, 63 escaped the palette tests
and had smaller internal distinct count exactly four. I checked
the mark reduction by deleting each possible pair of corners and
looking for any closed walk of length three in the remaining length
graph, including repetitions. The 19 remaining keys agree exactly
with the two certificates together.

I checked the possibility of missing mirrored links and of losing
information by merging links. Native side i has start flag 2i and
end flag 2i+1. List all cyclically compatible ordered triples and
quadruples, taking each corner in both orders of its flags. At each
corner record i and the two neighboring flags x,y opposite its
native incoming and outgoing sides. Merge only identical multisets
of these observations. They determine every quantity used, including
the multiplicity of each endpoint pair. Each ray is observed twice,
once by each incident sector, even when the two flags agree. Give
the unordered pair of flags the same total count as its opposite
pair obtained by toggling both low bits. The excess over its low
count is its high count. Every compatible pair is included, whether
it appears at a positive low link or not. Each flag's total incidence
is its species population. Subtracting low incidence gives the same
high count for both flags of a corner, as every low sector uses
both. Summing high ray counts gives total high valence.

## Conditioning and attempted failures

For a fixed central tile the neighboring flag at the start of side
i determines the flag at its end by toggling the low bit. It also
determines the signed neighbor state because the indexing and
which of the neighbor's two sides is shared specify the traversal
through that corner. Thus a low observation (i,x,y) relates state
x with its low bit toggled on side i−1 to state y on side i.
This gives the lemma's j+d after reversing a negative central
sector and negating both neighboring signs. A high ray contributes
one observation for each of its two flags, retaining just the
neighbor on that side. Iterating over both flag positions counts
both contributions even on a self-reversing ray.

For `0012301442` and `0012312413` the checker splits every observation
by the flag opposite the start of the chosen anchor. It tests that
flag at both endpoints of the anchor and balances all side states
within each part. Instead of the producer's intermediate nodes,
it requires that each part have the same total population on each
of its five outgoing sides. This is necessary because every actual
tile in a part supplies one observation per side. Equivalently, side
balance makes the incoming population at a corner equal to the
preceding outgoing population. Subtracting the low observations,
which occur on both sides of the corner, then gives exactly balance
of high observations there. Dropping this last equality would allow
a tile count in a part to change at a high corner. A preliminary
weaker relaxation omitting that check was discarded. No converse
from feasible flows to actual neighborhoods is used.

## Cells, outcome and limits

The [18-word certificate](../certificates/pentagon-five-more.json)
has SHA-256
`396a58af682e639e45dd3c9d9446f1c2a905bb428774088d416941940634854c`.
Its 78 cells use 4, 6, 8, 12 faces in 40, 22, 12, 4 instances.
The independent checker verifies matching, reversed gluing and
lengths, then finds all vertex links as connected components of
the corner adjacency graph, including repeated visits and all
valences. A successful cell is a closed orientable locally Euclidean
surface since every vertex has circular link and angle 2π.
A component's universal cover develops to the complete Euclidean
plane, and free orientation-preserving deck motions are translations.
Compactness gives rank two. This works independently of the contacts
or frequencies in the original witness.

Requiring at least one failed vertex equation per cell returned
UNSAT on each of the 18 words and on the exceptional word using
its own five cells and both pair inequalities. No defect found
or repair needed. This review relies on prior theorems including
the imported monohedral classification and on exact Z3 decisions
without verified solver traces. It gives no metric realization,
no restriction on the periods of a supplied witness, and no
conclusion for pairs requiring partial contacts.
