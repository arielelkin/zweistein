# Periodic alternatives for finite-radius resections of product grids

18 December 2026. **Internal proof. Independent review requested.**

Let u and v be bi-infinite words on finite alphabets U and V. Fix
independent planar vectors e and f and positive step sizes a(s) for
s in U and b(t) for t in V. Define X and Y up to separate additive
constants by X(i+1)−X(i)=a(u_i) and Y(j+1)−Y(j)=b(v_j). The grid anchors
are p(i,j)=X(i)e+Y(j)f, and each base cell is the parallelogram of
anchors with indices (i,j), (i+1,j), (i,j+1), (i+1,j+1).

Choose an integer r≥0 and a table that assigns a finite patch of
positioned compact polygons to the pair of length 2r+1 word windows
centered at i and j. At (i,j), translate that patch by p(i,j).
Empty patches are allowed. The polygons may cross cell boundaries.
Suppose the union of the placed patches is a tiling by a finite
set of prototiles. Identical polygon placements copied from several
anchors may be counted only once. Then those same unmarked
prototiles admit a tiling with two independent translations.

## Proof

Write D for the largest distance of a point in any used patch from
the patch origin. The table has finitely many used entries, so D is
finite. Use the linear coordinates defined by e,f. A tile meeting
the cell (i,j) must come from an anchor whose two coordinate offsets
from that cell are bounded uniformly, since the candidate tile
lies within Euclidean distance D of its anchor. Step sizes have
positive minima. Hence some integer K bounds the absolute difference
from i and j of every anchor index capable of contributing a tile
to that cell. The same K works for any word pair and the original
used patch entries.

Take N=2(K+r+1)+1. Every relative anchor position and every table
entry for the anchors within the K-index neighborhood, together with
the base cell geometry, is determined by the two centered N-windows.
For each of u and v make a directed graph of its N-windows, each
edge running from its N−1 prefix to its N−1 suffix. A forward tail
is an infinite walk in this finite graph, so it contains a directed
closed walk of positive length. Repeating that walk in both directions
defines a periodic word whose every N-window occurs in the original
word. In the case N=1, edges are loops at the empty window and the
argument is identical.

Use the two periodic words to reconstruct the anchors and apply the
same patch table. For each new cell, its two N-windows occur at some
indices i and j of the original words. The Cartesian product makes
(i,j) an actual original cell. The list of tiles meeting the new cell
therefore agrees with the corresponding list at that original cell,
up to one common translation. Coverage follows for all points of
every cell. Any overlap of interiors would be open and would meet a
base cell interior, where the original tiling excludes it. Identical
placements, if allowed, are again identified.

The positive accumulated step in one period of the first word gives
a translation along e, with the second word unchanged. The positive
accumulated step of the second word likewise gives a translation along
f. These translations are independent.

## Construction consequence

This applies to a finite-radius resection of two crossed independent
Sturmian words with fixed geometric step sizes. Irrational letter
frequencies in the selected source cannot force irrational
frequencies in all realizations of the unmarked pieces. The periodic
table run can use a proper subset of the original entries, which is
allowed by the tiling problem. The same proof applies to a source
array with a periodic point in each of its finite-window relaxations
if periodicity of the source arrays yields a corresponding pair of
geometric anchor translations. For this extension also require a
base-cell partition in each realization and a common finite K bounding
the anchor indices that can meet each base cell, with the cell geometry
and those relative anchor positions fixed by a finite source window.

The existing [crossing golden stripes](../searches/golden-stripe-hexagons.md)
include a coupled bounded-flow condition. Their geometry was not
assumed to come from a finite-radius table, so the theorem does
not extend that documented obstruction to every coupled-flow rule.
Similarly the [three-direction Sturmian macro](../searches/sturmian-four-cell-chord-gate-2026-11-21.md)
has jointly constrained windows and is outside the product hypothesis.
A candidate based on local resection needs a geometric source whose
finite-window relaxations cannot all have periodic points, or an
assembly rule beyond the given local-table form. Neither is a
sufficient condition for forcing by two unmarked shapes.

No plane tiling with new pieces is asserted here. The proof transfers
an assumed existing geometry and gives a finite period-word
construction whenever its finite window graphs have been supplied.
