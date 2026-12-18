# Compulsory short-side pairs with complementary neighbors

18 December 2026. **Internal proof. [Independent project review](../reviews/a2-seam-chord-independent.md) passed.** This
[mobile A2 design](a2-seam-exchange.md) produces real four-tile patches
of all three desired cluster types. Neither shape tiles alone. A separate
obstruction rules out plane extension. In particular these patches are
not evidence of an aperiodic pair.

## Geometry

Use the positive \(r=\sqrt3\), \(b=5/4\) and

\[
 (a,c,d,D)=\frac{1}{92}(128+31r,\ -11+110r,\ 18+73r,\ 44+43r).
\]

A list of headings gives the directions of consecutive edges in degrees,
starting at \((1,0)\), and a corner \(P_i\) or \(Q_i\) precedes edge \(i\),
numbered from zero.

| Tile | Heading list | Length list | Interior angles |
|---|---|---|---|
| P | 60,150,210,300,0 | \(a,b,c,d,1\) | 120,90,120,90,120 |
| Q | 60,150,210,270,330,0 | \(a,a,d,D,b,1\) | 120,90,120,120,120,150 |

The final edge goes from \((0,0)\) to \((1,0)\).
The closure equations in the sweep below verify these coordinates.
Positive lengths and positive successive turns totaling 360° give
strictly convex polygons. All six numerical lengths are distinct, in
\([1,2)\). The 21 sums of two lengths including repetitions are distinct,
by comparing the coefficients of \(1,r\).

## Forced contacts, allowing reflections and offsets

Here is a general observation used twice. Suppose all angles are at
least 90°, no tile has consecutive right angles, and every side length
lies in \([1,2)\). At a T junction two right angles fill the straight
sector on the opposite side. Call the two sides of the supporting line
its banks. A non-right corner cannot be a tile corner at a T. The
two right angles of a T share perpendicular sides of equal length,
since both distal corners are non-right and a shorter side would end
in the interior of a longer one.

Along the line, the two sides on the split bank reach non-right
corners in both directions. Each such endpoint must also be a vertex
on the other bank. The latter bank has at most one split in this
interval, since two consecutive splits would give adjacent right
corners of one tile. It cannot have none, since two sides span at least
2. Thus the split banks have two sides each and their sums agree. Their
splits are at different positions. This proves the claimed description
without assuming a common grid or ruling out infinite lines. In particular
at a vertex with no straight sector two unequal incident lengths along
one ray can occur only as the initial sides of such an arrangement.
Both of their distal corners must be right angles.

For the displayed shapes each nontrivial equality of bank totals
must just reverse the summands. In each bank its two unequal lengths
must have right corners with a common perpendicular length.
The possible leg pairs are

\[
 P_1:\{a,b\},\qquad P_3:\{c,d\},\qquad Q_1:\{a,a\}.
\]

The only way to have unequal lengths with a common perpendicular
length uses \(P_1,Q_1\) with perpendicular length \(a\) and bank
lengths \(b,a\). Thus any mismatch has lengths \(a,b\). At either
end of the staggered interval a \(P_2\) corner meets a \(Q_0\) or
\(Q_2\) corner. Both are 120°. The remaining 120° corner must face
\(c\) and either \(1\) or \(d\) at full length, because none of those
three lengths can take part in a mismatch. No such corner exists.
All contacts are therefore full.

Consequently the shortest side of every tile identifies its partner
intrinsically. Full contact permits two relative placements per partner
type. For native counterclockwise copies, one exchanges the two endpoints
by a half-turn, the other pairs like ends by a reflection. For a mixed
pair, use the displayed common orientation of the unit edge before
applying the half-turn or reflection. The following table gives the
required remaining angles and their neighboring lengths.

| Ordered pair | Half-turn gaps | Reflected obstruction |
|---|---|---|
| PP | twice 120° between \(a,d\), both \(Q_2\) | 120° between \(a,a\) is absent |
| PQ | 90° between \(a,b\) at \(P_1\), 120° between \(d,a\) at \(Q_2\) | 90° between \(d,b\) is absent |
| QQ | twice 90° between \(a,b\), both \(P_1\) | two 150° corners leave 60° |

All conclusions are invariant under reflection of the entire patch.
Since no gap admits two corners, the table is exhaustive. Thus **each
of the three clusters forces two complementary neighbors**, using one
of each species in the mixed case. This excludes both omissions.

The [exact coordinates](../certificates/a2-chord-metrics.json) under
**local.patches** witness all three placements simultaneously with
their respective end neighbors. Each listed patch is a packing of four
convex polygons and has two complete vertices at the ends of the central
unit edge. For each end, the producer enumerates both species, every
anchor corner and both hands at all twelve multiples of 30°. This is
exhaustive for matching the given incident sides. It checks full contact
at the two flanks and pairwise separation by a supporting edge. All
coordinates are exact strings over \(1,r\). Indices 0 and 1 denote
P and Q respectively. These finite packings separately verify the
local geometry even though the plane hypothesis fails below.

## Failure of extension

A P must have a neighbor across length \(c\), which occurs only from
\(P_2\) to \(P_3\). A half-turn gives 120° and 90° at one end. The
remaining 150° must face \(b,d\), whereas \(Q_5\) has lengths \(b,1\).
A reflection gives two 120° corners at \(P_2\), requiring a 120°
corner between \(b,b\). No such corner exists. This rules out P in
any plane tiling and the preceding table rules out Q alone.

In terms of the construction tests, the isolated shapes fail to tile,
the complementary contacts and unit-side grouping have direct local
proofs, and four-tile witnesses exist. Extension fails before a legal
source atlas or iterated hierarchy can be decoded. There is no plane
existence proof for these shapes because the extension obstruction
precludes one.

## Varying all nine outer lengths

The following bounded combinatorial search includes continuous metric
parameters. It excludes a mixed plane tiling over its stated domain.
It does not assert an obstruction for other angle lists, length ranges
or receiver choices. In particular an exceptional metric retains
pentagon-only stars.

Keep the headings and unit edge, and allow arbitrary outer lengths in
\((1,2)\), with words \((a,b,c,d,1)\) and \((A,B,C,D,E,1)\).
Require local models for direct PP receiving Q twice, direct QQ receiving
P twice, and at least one of the two PQ orientations receiving P in the
90° gap and Q in the 120° gap. Here direct means the half-turn as above.
These requirements are on the fully flanked motifs intended for
construction. **The subsequent obstruction allows non-native contacts
in an arbitrary plane tiling of any metric passing this test.** It does
not assume repetition of the motifs.

Rotate all headings back 60°. With unit length homogenized to \(u\),
vector closure gives

\[
\begin{aligned}
 2a-rc-d+u&=0,&2b+c-rd-ru&=0,\\
 2A-rC-rD+u&=0,&2B+C-D-2E-ru&=0.
\end{aligned}
\]

The PP flanks \(a,d\) must equal one of the ordered pairs
\(B,C\), \(C,D\), \(D,E\), allowing reversal. The QQ flanks \(A,E\)
must equal \(a,b\) or \(c,d\), allowing reversal. At PQ the Q-receiving
flanks are \(k,A\), the P-receiving flanks \(k',E\), with
\((k,k')=(a,d)\) or \((d,a)\). These give
\(6\cdot4\cdot2\cdot6\cdot4=1152\) linear systems. A second identical
gap imposes no extra equality since the same receiver can be used
in the opposite order. The search uses necessary equalities, so
incidental collisions would only enlarge the search domain.

The nullities 0, 1, 2 occur 896, 236, 20 times. Intersecting with
\(u=1\) and the strict length bounds leaves two parameterized solutions,
one the reversal of P in the other. The first is

\[
\begin{aligned}
 b&=t,\qquad A=B=a,\quad C=d,\quad E=b,\\
 23(a,c,d,D)
 &=(17+14r,21+20r,-3+7r,31+12r)\\
 &\quad + t(12-5r,-19+6r,6+9r,-16-r),\\
 (10r-5)/11 &< t < 2-r/3 .
\end{aligned}
\]

The second reverses \((a,b,c,d)\) and uses the new second entry as its
parameter. The certificate stores both parameterizations. Each interval
has 16 distinct internal events where two sums of two lengths become
equal without being identically equal. They include all new single
equalities by cancellation. The 16 points and 17 open components per
parameterization suffice because the next test only uses these equalities.
The sample in each open component is its exact midpoint.

For each of the 66 cases the producer enumerates cyclic lists of native
corners with hands summing to 360°. Such lists represent vertices with
no straight sector. The starting corner is lexicographically minimal,
with possible repetitions retained. There are at most four corners.
Adjacent rays may have the same lengths. For unequal lengths \(x,y\)
both distal angles must be 90° and there must be lengths \(z,w\)
with \(x+z=y+w\), where \(x,z\) have a common perpendicular leg at
right corners, as do \(y,w\). This is the necessary bank test proved
above. It can allow unrealizable transitions.

For an equal-length pair with at least one non-right distal corner, the
other end must be a vertex without a straight sector. Hence the reversed
far pair with the same physical placements must be present in a surviving
cyclic list. Delete lists failing this test until stable. When both
distal angles are right the producer does not impose that test. Induction
shows that no actual vertex without a straight sector is ever deleted.
Every non-right corner must occur at such a vertex. The certificate lists
the absent non-right corners, indexed P0 through P4 then Q0 through Q5
as integers 0 through 10. Every case loses at least one Q corner, which
suffices to exclude a mixed plane tiling. At
\(t=(7+5r)/13\) in the first parameterization, \(c=a\), and the screen
retains 13 cyclic lists using P alone. It does not settle their extension.

To retain the chord mechanism in a changed search, one can keep the
unit edge unique and shortest, isolate all right angles, keep all angles
at least 90° and all other lengths strictly between 1 and 2. A unit edge
with both endpoints non-right then pairs fully, by the bank argument,
even if partial contacts remain elsewhere. The mobile A2 obstruction
requires changing another assumption as well. A concrete choice is an
exterior Q angle above 120° and re-solving closure with altered endpoint
gaps. No success is claimed for that change.

## Reproduction

[Producer](../searches/a2_chord_metrics.py) and
[certificate](../certificates/a2-chord-metrics.json). SageMath 10.9,
Python 3.12.16, exact quadratic field, no seed or cap. All searches
completed. Omitting the flag regenerates the certificate.

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/a2_chord_metrics.py --check
~~~
