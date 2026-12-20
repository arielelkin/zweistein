# Hostile review of the Penrose contact exchange

19 December 2026. **Verdict valid** for the conditional counting obstruction
with the density and contact hypotheses below, and for the stated bounded
incidence results. The solver outcomes were independently reproduced with Z3.
[Result under review](../searches/penrose-exchange.md)

## Counting obstruction

The claim is that no old side can be deleted in a whole-edge convex plane
realization under the following hypotheses. There is one output tile per
source rhomb, both species have at least five genuine sides, each old
contact is retained or deleted jointly by the two incident tiles, and
the number deleted per tile is fixed within each species and at most
one. Two new sides may never be consecutive on a tile. The three
retained contacts at any untouched source trivalent vertex must meet
at a vertex of the output. Growing squares contain disjoint copies
of the source patch on a number of output tiles bounded below by
a positive fraction of the output tiles in those squares.

* Verified the complete source links from exact corner angles and exact
  segment endpoint pairs. The thin witness has four thick neighbors.
  The five thick witnesses form a closed odd component in the
  thick-induced graph. Each witness has all four neighbors, so a
  boundary pairing cannot repair either monochrome deletion case.
* If both species delete one side per tile, the deleted seams form a
  matching. A cut spoiling a complete trivalent link uses two of the
  420 tiles that touch those links. Each seam appears in at most one
  of the 215 links. Even if all possible matching edges spoil links,
  at least five per copy survive.
* Checked the boundary and angle counts. With `F` tiles counted by
  centroid, `S` their genuine sides and `V` the output vertices
  in the square, the angle sum gives `2V = S − 2F + O(R)`
  in units of π. Each tile has three old sides, so the count of
  incidences of old rays with vertices is `3F + O(R)`. A boundary
  strip of fixed width contains only `O(R)` tile incidences because
  both output polygons have positive area and bounded diameter.
  Strict angles and the whole-edge hypothesis give at least three
  sectors at every vertex. Since consecutive new rays violate the
  side restriction of their intervening tile, each vertex has at
  least two old rays. The total old-ray count beyond two per vertex
  is therefore bounded above by `O(R)`, using `S ≥ 5F`.
* Tried coincident images of multiple untouched source vertices.
  The density proof still works even without injectivity. If
  `k ≥ 1` counted links meet at one output vertex, their seam sets
  are pairwise disjoint within each copy and across tile-disjoint
  copies. The realizer represents those three sides per link as
  distinct edges, so at least `3k` old rays meet there. Their excess
  beyond two is at least `k`. This supplies the multiplicity
  justification behind the draft's density step. Containment in
  the growing squares makes their occurrences count there, with at
  most a fixed-width adjustment if squares are defined by tile
  centroids.

## Finite incidence tests

Checked the 15 degree-only inputs and both uniform variants for each
input, with the three stated choices of suppressed kind and the five
specified side-count pairs. In the original code a suppressed seam
consumes its trivalent link and replaces the exposed edge in the
opposite link with the two surviving edges of the triangle. No complete
trivalent links share an edge. A selected triangle therefore cannot be
consumed by another at an identified endpoint. At the boundary, an
unknown opposing link along an eligible seam can affect the known
link. Discarding that link, and its consumed triangles, removes this
ambiguity from the equations. Every kept occurrence counts one original
corner plus one for each adjacent deleted side fused into it. Thus the
test for imposing a degree equation covers exactly the tiles with all
four original corners accounted for, even when two triangles fuse into
one link at the same rhomb. The complete thick 5-link with rhombs
`1,3,43,33,10` has a selected trivalent leaf across each of its five
edges. Each of its five thick rhombs contributes three fused corners
to the merged 10-link. The draft's claim that an occurrence covers
at most two old corners required this correction. The script already
decrements the degree once for every suppressed contact.

The original crossing test forbids exactly cyclic strict
interleavings and admits shared endpoints. Restoring a deleted edge
as a diagonal is allowed. The cap of `n−3` diagonals is redundant
under noncrossing. In the uniform tests, a matching dihedral
permutation maps each template diagonal to precisely one diagonal
in the current polygon. Choosing a witness permutation independently
gives the flexible variant. Equating through every witness permutation
gives template invariance as well as consistent occurrence choices.
The tests cover all dissections so defined, including empty ones.

The independent checker shares the exact source rhombs, and neither
the original link generator nor the exchange models. It builds complete
links using full corner-angle sums, glues entire components of source
vertices along the chosen exact segments and recovers the oriented
boundary from the surviving arcs. It imposes a degree equation by
counting covered original corners directly. The Z3 encoding uses
pseudo-Boolean equalities, interleaving clauses, and either a disjunction
or a conjunction of exact dihedral-template equalities. The checked
outputs match the original scripts, including 330, 270 and 260 fully
tested tiles, the same eight degree-only passes, and infeasibility in
all 30 uniform tests.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/penrose_exchange_check.py
```

The density, multiplicity and corner-count clarifications repair the
written argument. The bounded models required no code change. Their
infeasibility results remain solver-dependent, with no retained
proof logs. Other target counts, a dissector that distinguishes
identical words by larger context, and simultaneous deletion rules
beyond selected monochrome triangle seams remain outside the finite
tests. The counting obstruction requires all its realization hypotheses.
No plane realization or shape-only forcing result follows from a
degree-only pass.
