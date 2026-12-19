# Testing common cuts through branching corona lists

18 December 2026. **Internal corollary awaiting review.**
Depends on [directed corona centers](directed-corona-centers.md).
The following finite test permits ambiguous target states and routes
through unforced tiles along their seams. It requires no extension
from local agreement.

Suppose a compact invariant space of indexed tilings has a finite
state per tile as in the directed test. For each state assume a finite
nonempty list of indexed patches rooted at the tile in model position.
Each patch includes states on all its tiles. The lists may contain
extra possibilities, but every actual realization must contain at
least one entire listed patch with the stated poses and labels.
One can use finite two-ring assignments for this purpose. All
conditions can be checked with exact coordinates, for example in
the [geometric strata](three-angle-right-crown-strata.md).

Create one vertex U per nonempty subset of states of **one** species,
with the meaning that the tile's state belongs to U. Pool all listed
patches of its members. For any target pose g of one species present
with the same indexed frame throughout this pool, let V be the
nonempty set of all labels at that pose. Assume a unique label per
pose in each individual patch. The goal is to add U→V with motion g.
The following test suffices.

* Let F be the union of closed tiles whose geometry occurs identically
  in every patch in the pool. Their indexing and state can differ.
* For each patch P let E(P) be the union of the boundaries of its
  tiles, including any external boundary. Form

      K = F ∪ ⋂_P E(P).

* Add the edge if the source and target centroids belong to the same
  connected component of K. Also allow edges U→W with identity map
  whenever U⊆W within the species.

Indeed K is a finite polygonal set, including possible isolated points.
Subdivide the plane by the finitely many supporting lines of all
patch sides and lines through the two centroids in two independent
directions. Intersect with a large bounding rectangle containing the
patches. K is a subcomplex of this finite closed cell decomposition
(given by unions and intersections of closed polygonal faces, edges
and vertices). Connectivity of the marked vertices can be tested
on its one-skeleton, since the boundary graph of every included
two-cell is connected. A polygonal path so obtained can only meet
tile interiors of the common geometric tiles. Indeed a point on a
listed boundary cannot belong to another tile interior even where
its other neighbors are unknown, and points of F are protected
by those same common tiles. Thus the arc condition holds in every
realization. There is no need to specify which tiles abut the path
on its unforced seam portions.

Overlapping subset predicates cause no difficulty. For the proof of
the directed test at one chosen base U, relabel every tile of state
in U by a single new base mark, retaining its original indexed
placement. Every closed walk from U to U prescribes a return of
this mark, since step by step the actual label belongs to the next
subset. The same holds for all the prescribed geometric lists,
ignoring intermediate labels. The fixed-point argument needs only
this base mark. The finite symmetries of a polygon also suffice when
a common tile's geometry has varying indexed descriptions. Minimality
gives bounded gaps for each realized mark. An inconsistent strongly
connected component therefore excludes **all** states in each of
its subsets from a minimal witness with no periodic alternative.
Delete excluded states and patches using them, delete states with
empty lists, and repeat as long as a deletion is possible.

This test is finite even if the remaining lists disagree at almost
every neighboring crown. If only a restricted set of subsets or
possible edges is used, each inconsistency remains sufficient.
No claim of efficiency or completeness is made.
