# Hostile review of the Penrose tree expansion

18 December 2026. **Verdict valid** for the [bounded solver claims](../searches/penrose-vertex-expand.md), including the designated-side qualification.

* Source. Compared the exact recurrence in the prefix of
  `penrose-center-voronoi-quadrilateral-2026-10-19.py` to the retained
  [author code](../sources/penrose-preshing-author-2026-10-19.py).
  The initial decagon differs by rotation through 18 degrees, with the
  same parity swaps. Both child lists agree term by term. The prefix
  scales level five uniformly, pairs identical ordered bases of the
  same color with opposite apices and checks unit sides. The branch-edge
  prefix orients all 430 faces positively. Replayed `audit_source()`
  from the spoke module to check seam cancellation including discarded
  boundary triangles. Its directed outer pieces lie on forward decagon
  edges. Since each piece contributes the same positive cross product
  per unit length, area equality and boundary chain closure give one
  traverse. Winding therefore excludes overlaps. No theorem identifying
  the whole Penrose hull is needed or verified.
* Attacked missing and spurious links by checking the ordered rays.
  Each positive face contributes the counterclockwise gap from successor
  to predecessor. The closed cycle condition and no overlaps give a
  full turn. Open stars remain free at missing sectors. Counts for
  degrees 3 through 7 are 215, 35, 101, 10, 25. The diagonal recursion
  omits boundary edges and excludes just strict interleavings. Shared
  endpoints are allowed. A fan gives the claimed individual bound.
  The gain equality on boundary tiles is necessary for embeddings
  retaining all four original sides, even if a neighbor is absent here.
* Tried vanishing or negative effective sectors, rational solutions
  with even denominator, and reflections with swapped endpoints. For
  fixed placements a real solution to the equalities has a rational
  replacement by echelon reduction with straight angle 1. No inequalities
  are needed. Dividing by the common gcd after clearing denominators
  leaves either odd scale (target 2 modulo 4) or even scale with at least
  one odd sector (target 0). Contracting each gained side subtracts
  exactly one straight angle per face at that side. The two endpoint
  sectors need only occur through their sum. Reflection fixes position
  zero and reverses the remaining three, so the residue ordering loses
  no words. The metric reversal instead starts at edge j−1, as implemented.
  Its second inequality is vacuous for a strict first-bit comparison
  and enforces lexicographic order otherwise. Global complement before
  reversal suffices to attain first bit zero.
* All three replay commands in the search note returned exactly the
  stated outcomes. Extra check from the repository root, locked environment

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python -c 'import sys; sys.path.insert(0,"research/searches"); from penrose_vertex_expand import board, Counter; from penrose_spoke_geometry import audit_source; audit_source(); print(Counter(map(len,board())))'
~~~

No defects or repairs. Solver infeasibility remains dependent on CP-SAT.
The argument does not eliminate varying native sides or establish plane
tilability of any expansion.
