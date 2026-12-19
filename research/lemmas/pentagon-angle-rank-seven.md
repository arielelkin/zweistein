# High angular rank for two pentagons

18 December 2026. **Internal proof for independent review.** No computation or priority claim.

**Theorem.** Take two genuine convex pentagons P,Q, neither admitting a plane tiling alone. Suppose they tile the plane under unrestricted isometries and contacts. If the ten indexed interior angles span a rational vector space of dimension at least seven then the dimension is exactly seven and there exists a doubly periodic tiling. The periodic alternative has at most eight tiles per translation cell. In particular no side-length rank or metric genericity hypothesis is needed.

## A partition from the star inventory

Work in units of π and denote the vector of angles by x. Use the ten indexed corners even in the presence of equal numerical values. Write C,D for the indicator rows of P and Q, so C·x=D·x=3. Let H be the rational space of rows r with r·x rational. Its dimension equals eleven minus the angle rank, by applying rank-nullity to (r,h) ↦ r·x−h and projecting the kernel injectively onto r. The bound is therefore dim H ≤ 4.

A geometric vertex has genuine corner row of mass 2 or 1, the latter with one straight sector. For mass 1 double the row. All resulting rows are nonnegative integral, in H and of mass 2. There are finitely many by the minimum angle. The [unequal mixed point theorem](species-angle-intersection.md#residual-test-for-groups-with-a-larger-intersection) gives positive density of vertices with both species incident and one contributing less than 1. Such a vertex must have genuine corners of both species, since otherwise the straight and genuine contributions would each be 1. Retain the identity of an unequal type even if doubling gives the same row as some other type.

There are weights on occurring rows summing to one whose weighted sum lies in the real span of C,D, and with positive weight on an unequal mixed type. Indeed take subsequential limits of vertex counts in growing squares, weighting a doubled row by half the original count. Every native corner of one species has the same total incidence up to a perimeter error by bounded diameters and positive tile areas. The number of vertices grows quadratically by bounded valence and the same area estimates. Unequal mixed types retain positive total weight.

Choose such weights with minimum support, fixing one of the unequal types that must keep positive weight. Projection modulo C,D has dimension at most two on the span of the rows. Hence the support has at most three rows. Otherwise an affine dependence of the projected rows permits a perturbation, oriented so the fixed weight does not decrease, until a positive coefficient reaches zero.

Rescale this combination to

    Σ w_r r = a C + b D,      a+b=2,      a≥b>0,

interchanging species if necessary. Positivity on both follows from the mixed type. Taking masses gives Σ w_r=3. At least two rows contain Q, since each weight on such a row is at most b by integrality and one row can supply at most 2b of the required Q mass 3b. Every remaining weight is at most a. Thus

    3 ≤ 2b+a = 2+b ≤ 3.

Equality forces three rows with weights one and a=b=1. The ten indexed corners are partitioned by these three rows, each without repetitions, necessarily of sizes 3,3,4. The rows correspond to actual full vertices, since doubled rows would repeat labels. One block is mixed with unequal species contributions. The three block rows and C are independent since C is nonconstant on this mixed block. They span H, proving the rank equality.

## Every block is mixed

A pure block of four would leave just one corner of mass 1 in that species. Two pure triples would leave a mixed block with mass 1 from each species, contrary to the unequal type. Suppose the only pure block U consists of three P corners. The remaining P pair X has mass 1 and is nonadjacent by the [adjacent supplementary escape](two-angle-pentagon-pair-cairo-reduction.md#half-turn-periodic-escape) and the singleton hypothesis. Each of the other blocks V,W contains one X corner and some Q corners.

For any nonnegative integral row of mass 2, the representation in H shows its entries are constant u on U, v on the Q part of V and w on the Q part of W. On the two X corners they are v+t and w+t respectively with the same integer t. A negative t forces at least all of D, of mass 3. Thus t≥0 and the mass equation reads

    2u+2v+2w+t=2.

Only U,V,W and twice the indicator of X are possible. In particular the only potential mass-one fan is X.

At a V vertex, the P sector abuts Q on both sides. Take either common ray. The side of P leads to a U corner by nonadjacency of X. The other side leads to a Q corner. Unequal lengths would place one of these endpoints in a straight fan, impossible for either label. Equal lengths would place a U corner and a Q corner together in one vertex, also excluded by the list. This contradiction proves the assertion.

With all blocks mixed, every nonnegative integral mass-two row is one of the three blocks. Indeed the representation in the three blocks and C gives a common integer difference between P and Q entries within each block. A nonzero difference would include all of one species. A zero difference permits just one block once. There is no straight fan, since doubling it cannot give a block. All sides in the original tiling are therefore paired whole, and every vertex uses exactly the indexed corners of its block.

## Choosing consistent pairings

Color each indexed corner by its block. Think of each of the ten indexed sides as an edge between its endpoint colors. Both pentagon cycles visit all three colors. At a geometric vertex of color i the actual sectors supply one occurrence of every corner of that color. The successive sectors match the incident ends of indexed sides in pairs along the rays, with equal lengths and the same far color. Call this the local matching. In particular for distinct colors i,j, the number m of sides between them is even. At either color these m sides are paired by a perfect matching.

Each color has six or eight incident ends. At least four lead to other colors, two or more from each pentagon. Thus at most two sides loop at a given color. Also m cannot be six or greater. One of i,j has only six ends, so if m≥6 this color has no end going to the third color. At least four sides must then join the other color to the third, demanding at least ten ends there. Hence the nonzero counts between distinct colors are two or four.

Choose one actual local matching at each color to agree at both ends of all nonloop sides. Counts two need no choice. The color pairs with count four form a forest since a triangle would require eight ends at every color. Choose a vertex occurrence for each tree root and proceed away from the root. When a matching has been chosen at a parent, follow a ray of the four-side group to its opposite vertex to choose a matching at the child. One matched pair is preserved across that ray, and the other two sides are then forced to pair. This works independently at all children. For loops no further coordination is needed. A single loop pairs its own two ends. With two loops each pairs its own ends or else both ends of one are matched bijectively to the other.

Consequently the sides of the two abstract faces have been paired, allowing a side paired with itself by swapping its ends. The selected endpoint matchings make the link at each color one cycle, since they came from the cyclic order around an actual vertex. The mass of each such cycle is 2.

## Removing self-pairings

Take two sheets, each containing the two faces. A self-paired side glues across sheets to its duplicate with reversed endpoints. For each distinct pair glue the sides according to the chosen endpoint correspondence, either within sheets or across sheets, making the same choice for both copies. Each self-pair switches sheets once in its color link. A distinct loop pair contributes either zero or two switches to that link. A distinct nonloop pair chosen across sheets toggles the two corresponding link parities.

The number of self-paired sides is even since the total number of sides is ten. The graph of nonloop pairs on colors is connected since the polygon cycles visit all colors. Start all distinct pairs within sheets, and correct the odd link parities along a spanning tree from leaves to root, toggling a pair to the parent whenever necessary. The final root parity is even. Thus each one-sheet link lifts to two cycles, each of mass 2, rather than one doubled cycle.

The resulting four faces form a compact flat surface, possibly disconnected or nonorientable. No side is glued to itself and every link is circular with angle 2π. Take a connected component and, if necessary, its orientation double cover. The universal cover of this complete flat surface is the Euclidean plane. Orientation-preserving deck transformations act freely, so are translations, and compactness makes the translation group a rank-two lattice. The faces lift to a tiling with at most eight face orbits. This is a conditional gluing and requires no example of a realizable metric.

The argument leaves ranks at most six and other polygon sizes outside its conclusion. In particular the support reduction uses the three-dimensional affine-dependence test on projected rows and does not directly extend to a fourth row in the positive combination.
