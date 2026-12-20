# Independent audit of mismatch density

19 December 2026. **Verdict valid.**

## Claim and hypotheses

I reviewed [unequal starts](../lemmas/mismatch-density.md). Fix finitely
many genuine compact convex polygons of positive area. Allow either hand
and omission of species. If plane tilings exist and no whole-edge plane
tiling exists, some fixed radius forces a point with unequal sides
starting together on a common ray in every disk of every tiling. The
point may lie at a T on a different line. Density counts distinct points.

## Attempts to invalidate the proof

I tried a terminating boundary seam, an approach to a simultaneous
breakpoint under convergence, crossing seams, and accumulation of
parallel lines.

* In a disk without unequal starts, follow the two banks of the line
  through a T in either direction. A single break continues that bank
  along the still-straight opposite side by local coverage. At a first
  common break, the two incoming sides would have equal lengths. Their
  common origin looking back would have to be strictly after the T,
  at the T, or strictly before the T. The first contradicts firstness,
  the second the unsplit side, and the third puts the T in both side
  interiors. Positive tile area and bounded diameter bound all counts
  in a fixed disk, so this continuation reaches the disk boundary.
  At every interior point of the resulting chord an unsplit side fills
  one open half-neighborhood with tile interior. This excludes a
  transverse chord even at a junction with many rays.
* A T in the limit need not be approached by T's at precisely that
  position. Track the tile whose side is unsplit there. A sequence of
  whole mates of this side would have a convergent subsequence with a
  whole mate in the limit. The two opposite tile interiors would then
  leave no room for the limiting corner. Thus in all sufficiently late
  disks the tracked side lacks a whole mate. A break in its interior
  or a strictly containing opposite side supplies a T on its line
  within one tile diameter of it. Consequently its entire limiting
  line avoids every tile interior. For any two limiting T's, approximate
  both tracked tiles along the same subsequence. Nonparallel lines
  would give a crossing at bounded distance, which was excluded in the
  disks. These conclusions require no stability of the unequal starts
  themselves under convergence.
* The placement limit uses uniform bounds on tiles meeting each fixed
  disk by packing, compact poses for those tiles, and diagonal extraction
  on expanding windows. Coverage and interior disjointness are preserved.
  Every distinct boundary line meeting a disk contains a nonzero side
  segment in a slightly larger disk, so there are only finitely many
  such lines. If two parallel T lines exist, some consecutive pair
  exists. No tile straddles either line, and every interior T in that
  strip would give another parallel line strictly between them. The
  same argument gives a T-free half-plane for a single line. Successive
  reflections match the entire side partition along each reflecting
  boundary. Inside each copy, a failure of whole matching would give a
  T by the preceding side argument. A T-free plane already suffices.

This constructs a whole-edge witness in every limiting case. Failure of
a uniform radius would supply the growing disks required for this
construction. Centers on a grid of mesh 3D give disjoint radius D disks
and hence a uniform positive lower count per area of distinct points.

## Defects, repairs and limits

No defects found or repairs required. The radius can depend on the
metric, and the whole-edge alternative alone asserts no period. This
argument uses no finite search or lower bound on contact lengths.
