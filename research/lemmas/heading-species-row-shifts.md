# Physical turns force repetition of an entire row

18 December 2026. Internal analytic proof awaiting independent review. Depends on [two active species and their triangular development](heading-two-species.md). No priority claim or particular plane tiling.

## Statement

Under the two-active-species hypotheses there, **allow arbitrary partner species**. Write d_r for the physical directed native heading of side r on B minus that on A, in R/2πZ, taking both models in their indexed counterclockwise orders. Suppose there is no relation

    Σ c_r d_r = 0,     Σ c_r = 0,     c_r integers in [−2,2], not all zero.

Then the pair admits a tiling with a nonzero translation. The headings here are physical even if the consistency condition uses unrelated formal frames. In particular this extra condition does not cover the case of identical selected headings.

## Two sequences transported through the rows

Suppose there is no period. Use the triangular development from the cited lemma, with same-hand slots i,j and remaining slot k. In its plane take k edges horizontal. Along each horizontal seam there is a bi-infinite sequence of k matches. Each strip between seams is a row of alternating triangles with bases on one seam and the other. The hand ε is constant in the row. Each step to the right in a row crosses i or j alternately. Write x=0,1 for A,B. Record on a rightward step T to U the number

    D = ε (x_T − x_U).

At each slot separately this gives a bi-infinite sequence, indexed by successive occurrences from left to right.

Compare consecutive horizontal k bases on a seam. The upper bank has three successive triangles x,z,x' from the first base through the intervening triangle to the next base, and the lower has y,w,y'. Use the same letters for species bits. In each bank one step uses i and the other j. The order is reversed between banks for equal hands, unchanged for opposite hands. Indeed in a triangle based on the seam the side towards the right depends on its cyclic order and whether it is above or below. Write D_r^+,D_r^- for the two banks' step values at r.

The directed physical k heading in counterclockwise boundary traversal of a polygon of species x and hand ε differs from its directed physical r heading by

    ε (p_k − p_r + x(d_k − d_r)),

where p denotes native physical headings on A. Across a whole selected match the counterclockwise headings differ by π. Thus in a rightward step across r the physical k heading changes by π+D_r(d_r−d_k). Across the two k matches the upper and lower k headings are opposite at both ends. Subtracting the two-step changes gives

    (D_i^+ − D_i^-)(d_i − d_k) + (D_j^+ − D_j^-)(d_j − d_k) = 0.

The sum of the two integer coefficients is ε_upper(x−x')−ε_lower(y−y'), also between −2 and 2. Hence both coefficients vanish. Each sequence is copied exactly, in order, from row to row.

Index each row by pairing its successive steps into groups of two, starting with i. Relative to the resulting indices the two sequences undergo possibly different translations between adjacent rows. Indeed the comparison on each seam also groups the steps into pairs, starting either always with i or always with j. In the latter case the j of one index is grouped with the i of the next. Therefore the difference of the two index shifts is 0 or ±1. After shifting each entire row's indices to align its i sequence with row zero, the data everywhere read

    I(m), J(m+s_l)       on row l,  m in Z,

where s_0=0 and successive s_l differ by at most one. These choices of index origin depend only on the indexed graph. Given this data and the hand, the species word has at most two possibilities since one initial bit determines the rest.

## Recurrence and interlacing

We may first arrange that every finite factor of the joint sequence (I,J) on row zero recurs arbitrarily far in both directions. Indeed take a minimal nonempty compact shift-invariant subset of its orbit closure (nested compact intersections), then any point of that subset. Every cylinder around any shift of this point has translates covering the subset by minimality, hence a finite subcover, giving bounded gaps. Realize this sequence by translating physical tilings to center successive row-zero triangles at the chosen shifts by whole pairs, retaining indexed placements and passing to a limit. Every finite selected neighborhood persists exactly in the graph by uniqueness of the matched whole neighbor and packing. Distinct tiles cannot coalesce by their positive inradii. The graph remains the same row array since the hand of each row is unchanged, and there are no other tiles by selected connectivity. In detail the row array is invariant combinatorially under a shift by one full base on every seam, so all finite words in selected slots from the shifted origins have the same identifications. The same shifts s_l apply. The limit need not be periodic.

If the set of offsets s_l is finite, some entire indexed row word repeats with identical hand at arbitrarily separated row indices. Otherwise the offsets include one entire half-line of integers. In each row the nonzero entries of the interleaved D sequence alternate in sign since they record differences of successive bits times one fixed hand. This alternation also holds for **every** offset s in Z. Any finite violation in the interleaving I(m),J(m+s) would use two finite blocks. Keep the I block fixed and move the J block by recurrence sufficiently far in the appropriate direction to obtain the same violation at an attained offset.

If either sequence vanishes identically all rows agree in their D data up to a common shift, giving repeated rows as before. Otherwise any nonzero entry of I can be placed immediately beside any nonzero entry of J. Their signs must be opposite, so each sequence has a fixed nonzero sign wherever nonzero. The supports are bi-infinite by recurrence. Between successive occupied I indices a,b there is exactly one occupied J index in [a+s,b+s) for every integer s by alternation. Thus J has period b−a by subtracting consecutive window counts. Only finitely many shifted J sequences occur, and again entire rows repeat with identical hand. In all cases choose two such rows at least three strips apart.

## Cutting on repeated rows

For clarity, the repeated rows need not be straight in the physical tiling. Connect each row's successive selected side midpoints by spokes through its polygon centroids. This is a simple proper line by convexity, unique whole contacts, the bi-infinite row and local finiteness. Along the two chosen lines the polygon lists coincide under one direct isometry, since the initial species and hand agree and whole matches with specified hands determine all placements in both directions. It takes the oriented first line to the oriented second. The closed region between the lines is on opposite local sides of them. Indeed the spokes to k alternate sides of each oriented line exactly as in the oriented triangle array by the cyclic order. Paths in the embedded graph through intermediate rows connect the facing sides without meeting either line elsewhere. Proper simple lines separate the plane, so these are the sides facing each other.

Take a chain indexed by Z of identical copies of this closed region with consecutive boundaries identified by the indicated isometry, matching the first line of the next copy to the second of the preceding copy. This is an oriented locally Euclidean surface without boundary. The cut tiles reassemble exactly since the whole lists agree and the retained portions are complementary. Each tile cut by a line is traversed by just one centroid arc and cannot meet the other line. The surface is simply connected. Each region is simply connected since a simple loop in its interior bounds a disk avoiding both proper lines, and loops can be moved into the interior by collars. Finite chains are simply connected by gluing along collared lines, and every compact loop is contained in a finite subchain by local finiteness of the pieces.

For metric completeness each single closed region is complete in its intrinsic path metric, since a Cauchy sequence converges in the plane to the closed region and the polygonal local charts there give intrinsic convergence. The lines have positive uniform separation. In fact each centroid arc has a uniform positive neighborhood lying within its row tiles, using the finite polygon list and the two whole matches near its endpoints. This also supplies local collars along the lines. A bounded-length path can thus cross only finitely many entire pieces. More explicitly, map each piece to [0,1] by distance to its first line divided by the separation and truncated at one, and add its integer index. These functions agree on seams and give a globally Lipschitz function in the path metric. A Cauchy sequence stays within finitely many pieces and has a subsequence in one piece. To see convergence even allowing shortcuts, develop the chain by successive direct isometries into the plane. Development preserves path lengths, so the subsequence is Euclidean Cauchy in that single placement and converges intrinsically there as above.

A complete simply connected flat surface develops isometrically onto the plane by continuation of paths. The index shift is a fixed-point-free orientation-preserving isometry, hence a nonzero translation, and preserves the reassembled tiling. This contradiction proves the assertion.

The remaining angle resonances and the hypotheses needed for the formal development are genuine limitations of this argument.
