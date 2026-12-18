# A2 with movable interfaces

18 December 2026. **Proofs and computational evidence. [Independent project review](../reviews/a2-seam-chord-independent.md) passed.** Three progressively freer constructions fail. The
[last one](a2-chord-contacts.md) gives genuine convex pairs with compulsory
contacts locally. None gives a plane tiling by an aperiodic convex pair.

## Source and finite geometry

On 18 December 2026 I searched the web for “Ammann A2 golden bee aperiodic
unmarked tilings periodic counterexamples markings on edges tiling substitution
A2”. The primary source used here is [S. Akiyama, *A Note on Aperiodic
Ammann Tiles*](https://math.tsukuba.ac.jp/~akiyama/papers/SpiralFibonacci_revise2.pdf),
Theorem 1 and Figures 1, 4, 5 and 10. Its matching condition requires the
marked edges to meet end to end. Reflections are allowed. The paper proves
existence for that source and unique iterated composition. Its conclusion
cannot be transferred to bare outlines. The constructions below test such
a transfer and make no priority claim.

Write \(g=\sqrt{(1+\sqrt5)/2}\). Thus \(g^4=g^2+1\).
Number boundary vertices from zero in the following cyclic order, including
the collinear marks. The two rows are A and B respectively.

\[
\begin{aligned}
 &(0,g^4),(0,2),(0,1),(0,0),(g,0),(g^3,0),(g^3,1),
 (g^3,g^2),(g,g^2),(g,g^4),\\
 &(0,g^3),(0,1/g),(0,0),(1,0),(g^2,0),(g^2,g),
 (1,g),(1,g^3).
\end{aligned}
\]

Inflate by \(g\). The image of B is A. The image of A is the union of
A under \((x,y)\mapsto(g^4-y,x)\) and B under
\((x,y)\mapsto(x,g^5-y)\). In the image of A the first child fills
\(0\le y\le g\) across the entire width \(g^4\), then the part
\(1\le x\le g^4\) up to \(y=g^3\). The second fills the missing left
strip from \(g\) to \(g^3\) and continues upward to \(g^5\) with width
\(g^2\). This checks the support dissection. The order-six patch is
obtained by six iterations starting from A. It has 21 faces, numbered
in recursive child order, A child first. The exact coordinates and edge
cancellations in the [certificate](../certificates/a2-seam-exchange.json)
and [producer](../searches/a2_seam_exchange.py) use coefficients of
\(1,g,g^2,g^3\) in this order. A signed frame \((i,j)\) selects and
signs the corresponding 1-based coordinates. The two types have codes
0 and 1. Each pose gives type, translation, frame. The source claims
below only need this patch. Every hierarchy with these children contains
such a patch, since every subdivided parent contains an A child.

## Fixed source outlines force a periodic escape

Suppose one congruent polygonal cluster per type realizes the order-six
patch with the same marked vertices and incidence at each interior star.
Index its boundary so all corresponding interior angles agree, including
when the image has opposite orientation. Require the sides between
successive marks to be straight and nonzero. Allow all lengths and angles
to vary, including movement across old interfaces. Dissections inside a
cluster are unrestricted.

There are 56 interior stars, in 20 multisets. In right-angle units the
sum of the angles at each is four. Each multiset gives a row counting the
18 angle indices. Taking rows 0 through 14 and 16 through 18 of the
certificate's sorted atlas gives determinant 256 by exact elimination.
Thus the unique solution is

\[
 (1,2,2,1,2,1,2,1,3,1),\qquad (1,2,1,2,1,1,3,1),
\]

as one can also check by substitution. For example, two A1 corners
alone already force that mark to stay flat. All six originally collinear
marks remain flat.

Consequently either outline alone, forgetting marks, is congruent to
an L of width \(W\), height \(H\), left arm width \(0<s<W\) and
bottom arm height \(0<t<H\). The L is the union of the bottom and left
rectangles in \([0,W]\times[0,H]\). It tiles by translations

\[
 u=(W,t-H),\qquad v=(s-W,H).
\]

Indeed, a nonzero lattice vector \(m u+n v\) with coefficients of
opposite sign or one zero separates the bounding boxes on some axis.
When both are positive and distinct, the larger coefficient gives
displacement at least \(W\) in x or \(H\) in y. When both equal \(k>0\),
the translation is \((ks,kt)\), which fits into the missing corner.
Negating treats both negative. The determinant equals the area of
the L. Thus the closed, locally finite packing covers, since any open
hole would have positive area on the quotient. Repeat any one cluster
dissection by this lattice, regardless of type frequencies. Its copies
give a legal periodic tiling under the actual unmarked contact convention.

For the original B the drawing uses \((W,H,s,t)=(g^2,g^3,1,g)\)
and atlas ID **golden-bee-unmarked**. A gives the same lattice pattern
after scaling. The catalog check searched names and screened first
motifs for an orthogonal six-sided reflex face. No equivalent was found.
Only this fixed representative is supplied as a drawing. The argument
also covers all deformed positive arm dimensions.

## Variable outlines, cuts at existing marks

Now forget congruence of the source outlines. Preserve marked star
incidences. Within each A or B use either a straight chord joining two
marks or three rays from an interior junction to three distinct marks.
Require all resulting convex pieces to have at least five native sides.
There are no other bend locations. The two-chord-end case needs at least
four boundary intervals on either path. The three-ray case needs at least
three on each path. Thus B can only use a chord between opposite marks.
In A no two consecutive marks can both receive cuts.

In the 21-tile patch the two B copies numbered 9 and 19 each have
corners B6 and B7 opposite A7 and A8 of one A copy, respectively
numbered 8 and 18. These are two-face vertices. A B chord cannot cut
both of B6 and B7. If it cuts neither, both must receive A cuts, since
a B corner uncut in the four-plus-four split is strict and a single
opposite convex sector cannot fill the remainder. Thus every such B cuts
one of B6 and B7. Its other end is B2 or B3. But B1 of 9 and B1 of
19 meet each other alone. Both must stay strict. This is impossible.
The reasoning allows a mark to be flat wherever the side budget permits.

## Suppress all two-face points and insert new cuts

Keep only junctions of three or more source faces. A cluster with \(d\)
junctions now sends its two chord ends into the interiors of boundary
arcs and receives two from neighbors, at four distinct movable points.
These points are actual bends, allowing portions of one source face to
pass to another. Require all external segments between consecutive
points or junctions to be straight, and all uncut sectors strict. Use
a pentagon P and a hexagon Q, each with a designated common chord side.
A boundary has \(d+4\) intervals. The two pieces therefore have types
PP, PQ and QQ for \(d=4,5,6\) respectively. No arc may contain both
chord ends of a cluster. One of the two outer paths would then receive
at most two additional points, yielding at most three external sides.
This applies equally to both neighbors.

The local states record each arc counterclockwise as an empty word, one
sign, or two unlike signs. A plus sends a chord end, a minus receives
one. The other bank reverses order and swaps signs. Each piece must
span four or five external intervals. There are 18, 70 and 60 states
for degrees 4, 5 and 6. The certificate gives a compatible assignment
to all 169 cells whose marked vertices lie off the exterior boundary
of the order-11 patch. Only common arcs of the selected cells are
matched. This is a finite combinatorial witness before imposing angles,
lengths or coverage. The deterministic CP-SAT search used one worker,
seed zero and five units of deterministic time. An exploratory order-12
attempt returned UNKNOWN at that cap. Neither conclusion about larger
patches nor plane existence is drawn.

### Angular obstruction

Suppose every angle except at the two chord ends in each piece belongs
to \([90^\circ,120^\circ]\). The chord angles themselves may be arbitrary.
Every original three-way junction needs only 120° corners and every
four-way junction only 90° corners. Order six gives these four lists of
junction valences in counterclockwise order.

| Cluster | Types | Junction valences |
|---|---|---|
| 0 | QQ | 3,3,3,3,3,4 |
| 1 | PP | 4,3,4,3 |
| 8 | QQ | 4,4,3,3,3,3 |
| 18 | PQ | 4,4,3,3,4 |

Cluster 0 needs five 120° and one 90° from two copies of Q. Thus Q has
three 120° and one 90° outside its chord endpoints. Cluster 18 needs
three 90° from P and Q together, so P has at least two 90°. Cluster 1
needs two 120° from its P copies. This fixes P's remaining angle at 120°.

The chord angles of Q sum to 270°. The gaps at the ends of a QQ chord
therefore sum to 180°. Each receives a single external sector of at least
90°, so both gaps are 90°.

The first two junctions of 8 bound its common arc with 18. Both are
four-way, so both require right angles in 8. Each Q has exactly one such
available angle. Hence the arc must contain an end of 8's chord. The
corresponding 90° in 18 is unavailable, since all three right angles
of its P and Q are already used at the four-way junctions. This
contradiction is independent of every metric choice. The replay also
checks the four internal angle orders up to independent reflection,
allowing each mixed chord to send its 90° and 120° demands in either
order. It finds disjoint possible traces on this arc in all four cases.

Changing lengths cannot repair the contradiction. A concrete redesign
must allow an exterior angle below 90° or above 120°, change the number
of received ends, move an end onto a junction or change the junction
graph. None is claimed to succeed.

## Replay

Run from the root with Python 3.12.16 and OR-Tools 9.15.6755.

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/a2_seam_exchange.py --check
~~~

Omitting the flag regenerates the certificate. No time cap applies to
source enumeration or elimination. The floating-point viewer entry is
independent of these exact decisions.
