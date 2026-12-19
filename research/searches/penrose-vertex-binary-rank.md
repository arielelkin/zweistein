# A compulsory trivalent ring and the two-length rank bound

18 December 2026. Finite exact result pending independent review.
In the [isolation setting](penrose-vertex-isolation.md), assume exactly
two lengths and no periodic singleton tiling. Conditional on the
[two-length incidence test](penrose-vertex-two.md), the rational span
of the ten angles and π has dimension at most two.

## Ring

At least one all-thick five-link splits with **all five outer endpoints
of its old radial edges trivalent**. Each such endpoint contains
exactly one thin and two thick faces. Indeed the restriction routine of
[the checker](penrose_vertex_binary_rank.py) tests this local pattern on
every all-thick link. In positive link order the shared radial seam
of a face and its successor runs to the preceding corner on the face
and the following corner on the successor. Their common other endpoint
must be a complete source link of the prescribed type. Sixteen links
pass. Requiring all sixteen unsplit exhausts a domain, using the
isolation check with no contact constraint and one tree node. Since a
trivalent link cannot split, the required trivalent stars persist.

## Projecting the angle data

Write w for the thick binary side word and v for the thin one, with
corner i at the beginning of side i. Exclude adjacent supplementary
corners. Also exclude a nonadjacent supplementary pair with equal
outgoing sides or equal incoming sides. This is precisely the classical
periodic Type 2 sufficiency direction from [Rao, Table 2 and Figure 2](https://arxiv.org/pdf/1708.00274),
checked at arXiv on 18 December 2026 by direct lookup of Table 2.
Label the two corners c,e so their complementary triple is a,b,d.
Reversing the cycle exchanges the incoming and outgoing conditions.
This is the same imported construction as in the
[equilateral case](penrose-vertex-equal.md).

Use the [corona enumeration](penrose-vertex-corona.md) with the split
at the required ring and any isolated thin face. As there the thin
angles are determined by the thick ones. For each split the thick sum,
triple and quadruple give a rational kernel on six generators including
the straight angle. Use a standard free-column basis with positive
denominators cleared. Its last vector is the only one with nonzero
straight-angle coordinate if that coordinate is free. If it is a
pivot, all straight-angle coordinates vanish. Reject subspaces where
a forbidden relation is identical. Deduplicate identical bases.

Suppose the actual rank is at least three. In a three-dimensional
kernel every true angle equation must be identical there, by the
dimension of the rational relation space. Substitute the isolated
corona into each basis vector. Require the thin sum on each vector
and exclude thin-forbidden identities. For efficiency the code uses
integer matrix operations. The thick basis entries have magnitudes
at most 125 by the determinant bound in the corona proof. Substitution
gives entries of magnitude at most 625. Thus multiplication by
1,10000,100000000 and addition, and all subsequent sums of at most
five such values, are well within signed 64-bit arithmetic. Use that
combination as a projection. Require both mixed trivalent types and
the ring test below, then the corona propagation for links of size
at most five. These tests require equality preservation only.

There is one four-dimensional thick kernel to consider for thick
00101 only. Its basis in the order used by the checker is

    (−1, 0,1,0,0,0)
    ( 0,−1,0,1,0,0)
    ( 0,−1,0,0,1,0)
    ( 1, 2,0,0,0,1).

Extend by the isolated thin angles. If the thin sum is nonidentical,
restrict to it. Otherwise project by powers of 10000 and check that
the ring test fails on this full space. Thus at least one of the
actual ring equations is nonidentical. Enumerate every length-matched
multiset of a thick triple, thick quadruple or one-thin two-thick
triple, imposing one nonidentical equation at a time. For evaluations
f on the extended basis A and first nonzero slot p, the three new
vectors are f[p]A[i]−f[i]A[p] for i other than p. They span the
restricted kernel. If p is the last index the straight angle is zero
there. Otherwise use this basis as before. Here the extended entries
are bounded by 8 and evaluations by 48. Restricted entries are bounded
by 768, again safe for the final three-vector projection. Projection
using four vectors occurs only in the full-space ring check and is
also safe. No hypothesis about the rank of the isolated sum is needed.

## Ring test

Rotate the split chord to join positions 0 and 2, with the triangle
on 0,1,2. List the corners of a face at the centre in positive link
order, starting at native index k and advancing by d=±1. In this
order one meets the outgoing old side first on a positively oriented
tile. A gained face has two corners k,k+d, with the new side between
them. The triangle takes the last corner of 0, only corner of 1, and
first corner of 2. The quadrilateral takes the other four. The length
following corner k in direction d is w[k] if d=1 and w[k−1] otherwise,
all indices taken modulo five.

Across the seam from a face ending with central corner t to the
successor starting with j and step e, check the following length of
t against the preceding length of j. At the outer endpoint the thick
corners are t+d and j−e. Their remaining incident sides must be the
two lengths at a common thin slot in either order. Check that the
three projected angles sum to twice the straight angle. The code
also checks the central chord length and both central angle sums.
It visits all ten choices (k,d) per face, pruning failures on each
prefix. Each bit in the integer masks represents an angle projection.
Intersections require simultaneous validity, unions allow alternative
choices. Surviving vectors undergo the same necessary propagation as in
the corona proof. This last test need not use the same ring or corona.

## Replay

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_vertex_binary_rank.py 00001
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_vertex_binary_rank.py 00011
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_vertex_binary_rank.py 00101
~~~

Pinned arisearch, assertions enabled, no seed or time limit. Counts
are projected cases before and after the ring filter, thin words in
the order of the incidence note. In every case propagation exhausts
a domain (no count at key 0).

| Thick | Before / after |
| --- | --- |
| 00001 | 89720 / 40, 86710 / 156, 28228 / 116, 22640 / 48 |
| 00011 | 12850 / 52, 8076 / 72, 6684 / 8, 6706 / 128, 3912 / 24 |
| 00101 | 10678 / 0, 21510 / 0, 15060 / 36 |

Earlier angular plane counts, an interrupted attempt at testing a
different class of all-thick links, and a CP-SAT cross-check were
discarded reconnaissance. Ranks one and two remain open. No existence
claim follows.
