# Independent review of three nonparallel matched sides

19 December 2026. **Verdict — valid.**

## Claim and assumptions

I checked [the geometric reduction](../lemmas/three-nonparallel.md).
For a finite family of genuine convex polygons with all isometries allowed,
suppose a plane witness has uniformly present A and three fixed pairwise
nonparallel side indices of A, with placement frames retained even for
symmetric shapes. Every positive contact involving a selected index must
meet the identical index on A. Arbitrarily large disks free of centroids
of violating owners also suffice, retaining uniform presence. The family
then admits a tiling with a nonzero translation. I checked the pentagon
corollary with a whole-edge witness and the stated external monohedral
classification.

## Attempted escapes through slides and disconnected components

* For any fixed radius, subquadratic failure count along growing squares
  leaves uncovered centers after excluding that radius around each failure
  and a collar at the frame. Translating and taking an indexed limit
  preserves uniform presence. A new positive violation would contain a
  point interior to both sides. Locally these two tiles already fill a
  disk. Any third tile entering a smaller concentric disk along a
  subsequence would persist there by compactness, contradicting this
  local picture. Hence the same two indexed sides must meet in approximants,
  as coverage would otherwise fail. No minimum contact length is needed.
* The [overhang reduction](private-triple-heading-overhang.md) uses the
  [stationary straight-run argument](straight-run-purification.md) before
  any heading restriction. Under absence of a periodic alternative, two
  parallel complete lines or three bounding a triangle are impossible.
  Complete lines are thus bounded in number, and maximal rays starting in
  a square use distinct collinear sides at exit from a larger square.
  Packing bounds those exits by perimeter order. Translation averaging
  gives a realization with no infinite runs, still in the indexed hull.
  Even if simultaneous endpoints separate overlap components, each
  component of positive overlaps covers an interval on both banks.
  The intervals agree by covering away from breakpoints and taking
  closures. Starting at the common left endpoint forces identical
  subdivisions for a component of one selected index. Later limits
  preserve these full matches by convergence of the two endpoints.
* For [connectivity](heading-contact-connectivity.md) I checked the use
  of signed coefficients in the [closed-group proof](closed-side-groups.md).
  Nonparallelism forces every coefficient nonzero. A reflected copy has
  both the reversed ordering and the reflected weighted vectors with
  signs reversed for traversal. Its signed triangle area is unchanged.
  One common reflection suffices for positivity. Each component map has
  bounded Lipschitz constant from the finitely many centroid extensions,
  positive integral of the determinant per active tile, and zero derivative
  on inactive tiles. The boundary length of an image graph ball is bounded
  by the outer layer count times the sum of absolute coefficients. The
  quadratic growth and noncollapse argument therefore applies to each of
  two putative disjoint components. Their simultaneous limits have
  invertible derivatives almost everywhere, whereas mixed scalar minors
  vanish tilewise and pass to distributions by locally uniform convergence
  and bounded gradients. This contradiction needs no hypothesis on
  arithmetic differences of headings.

## Attempted escapes through winding or missing parts of the surface

The centroid spokes are disjoint away from their prescribed joints by
convexity and the interior position of each centroid. The auxiliary
increments integrate even around regions containing other species, since
all unselected fragments have zero increment and finite planarized
circuits sum enclosed face boundaries. Positive triangle orientation puts
matched faces on opposite sides. In particular at a full-degree centroid
an ordered gap between spokes corresponds to one corner of its triangle.
The inherited order makes a walk turn consistently around its developed
corner, even before global injectivity. On returning to the starting
directed incidence, the ray is identical, so the positive angle total is
a whole number of turns.

I allowed for bridges, repeated vertices, nested components and isolated
vertices in the clipped graph. Walking each component separately counts
both sides of a bridge and gives one walk for an isolated vertex. Every
component has a vertex missing a neighbor. Only perimeter order many
walks can visit such vertices. Each complete walk uses distinct corner
incidences, even upon repeated visits. With C complete walks the total
unused angle plus the sum of excess angles is πV − 2πC, of perimeter
order by Euler and the degree count. Each excessive walk costs at least
one extra turn, hence its entire angle is at most twice its excess. The
positive minimum angle thus bounds all exceptional incidences together
by perimeter order. Excluding fixed-radius neighborhoods of their
centroids leaves arbitrarily large clean disks by increasing the frame
size. In the limit each corner cycle persists because its length is at
most 2π divided by the minimum angle, matched neighbors converge, and
distinct centroids have a common positive separation.

In the abstract gluing, a link is precisely the cycle generated by edge
endpoint identifications. Coincident developed points do not create
extra identifications. Full-turn links and opposing orientations make
the integral a local isometry. The finite closed star of a triangle
includes all sectors at all its vertices. Its exit boundary is compact
and disjoint from that triangle, giving positive intrinsic separation,
uniform over the finitely many possible star gluings. This traps a
Cauchy tail in a compact set. Completeness gives a covering of the
plane, and connectedness and simple connectivity of the target give
injectivity. Thus one may now use distinct incident faces around each
developed vertex.

## Attempted escapes through incompatible fillings

A vertex cycle is simple in the physical graph and the unused spokes
leave on a common side by the cyclic order. Connectedness excludes
additional graph on the other side. If that empty side were unbounded,
a bounded region would contain the entire infinite locally finite graph.
Consequently the empty interiors are bounded complementary regions.
Their boundaries cannot duplicate one another since each ordered gap
is used once. Both sides of every edge and all centroid sectors occur,
and bounded cycle diameters give local finiteness. This proves coverage
by the open and closed union. A centroid sector may be reflex, but its
interior remains connected and misses the graph. Every other species'
tile interior is also connected and misses the graph. Taking closures
retains the entire filling, including any partial contacts.

I used the [separately audited triangle result](triangle-right.md)
and its [rainbow dependency](rainbow.md). The triangle hypotheses now
hold with literal indices, including for equal lengths. Around a new
vertex each successive pair of ray labels determines the corner of one
triangle. Its oriented order determines the cyclic order of all three
indices, hence the hand of the physical A. Reversing a word reflects
the entire chosen disk and changes the hands accordingly. In particular
the two disks meeting along a dual edge agree on the hands of **both**
endpoint tiles, since each reads a corner of the same indexed triangle
at each end. Given one endpoint tile, the other has a unique placement
by the matched side, opposite interior and prescribed hand. Thus the
two bent paths agree up to a direct isometry respecting the endpoint
tiles, and the two disk angles at the midpoint are complementary to a
full turn. Matching spoke lengths alone would have been insufficient.

At each centroid the three intervening sectors are the three sectors
of one indexed A. They agree by direct isometries on their shared
spokes and have total angle one turn. There is no requirement that
two neighboring disks have correlated interior fillings. The only
seams run inside these endpoint tiles and through the interiors of
matched sides. Enlarging the period cell keeps the dual disks embedded.
Their boundary identifications extend topologically over the disks,
so the resulting compact flat surface is a torus. Its universal
development is an isometry onto the plane. All three sectors at a
lifted centroid therefore reassemble without overlap, and each other
tile lifts whole. The oriented deck group acts freely, so a nonidentity
element is a nonzero translation preserving the entire lifted tiling.

## Defects, repairs and limits

No defect required repair. No unresolved qualification remains on the
geometric implication. For pentagons, parallel sides are separated by
two successive exterior turns in one traversal direction, and these
turns must sum to π. The intervening adjacent supplementary angles
give the half-turn construction. Otherwise the three unique lengths
force the indexed matches in a whole-edge witness. If neither singleton
tiles, uniform occurrence follows by placement compactness. The singleton
case uses the imported classification as stated. This corollary gives
no rule enforcing unique-length matches in an unrestricted witness.
The review is analytic and uses the existing independent finite checks
linked above.
