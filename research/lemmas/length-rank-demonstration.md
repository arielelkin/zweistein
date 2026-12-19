# Length rank in the four-tile example

The two controls start at `obtuse-minimum-4`, drawing 0 of the
[exact certificate](../certificates/unrestricted-obtuse-motifs.json).
Both keep the pentagon and all reference edge directions fixed. They change the
heptagon in different ways. This is an illustration of the
[eight-rank bound](eight-length-rank.md) and the
[area argument](area-signature-obstruction.md).

## Starting data

Write $L_j$ for row $j$ of `length_zeta48_coefficients` evaluated at
$\zeta_{48}=\exp(2\pi i/48)$. Index from zero. Use faces 0 and 2 as drawn,
with the heptagon reflected relative to its native word.

| Face | Length indices | Edge headings in degrees |
|---|---|---|
| Pentagon $P$ | 0 1 2 3 4 | 0 60 135 210 285 |
| Heptagon $H$ | 7 4 6 3 5 2 0 | 210 285 315 30 60 135 180 |

Take $P_0=H_0=(0,0)$ and accumulate the side vectors to get vertices.
The other two faces are their images under $x\mapsto C-x$ with
$C=P_1+P_2$. The [four-face quotient](unrestricted-obtuse.md#sharpness)
certifies the starting tiling.

All eight lengths belong to $K=\mathbb Q(\sqrt2,\sqrt3)$. Only even
powers occur, and the lengths are real, so taking the real parts uses
only cosines of multiples of 15°. The pentagon alone spans $K$ over the
rationals. Indeed the first four rows in power columns 0, 2, 4 and 10
reduce modulo 13 to

    3  12  10  12
    4   9  12   6
    8   4   8  11
    4  10   2  11

with determinant 2 modulo 13. These columns are part of the power
basis since the cyclotomic degree is 16. Thus the starting rank is four.

For checking the slider ranges, the integer parts of $1000L_j$ in order
are 78, 72, 92, 83, 89, 222, 158 and 203. To check with rational bounds,
write the eight even-power coefficients as $a,b,c,d,e,f,g,h$. Use

$$
L_j=a+e/2+(b+2d-f+h)\sqrt2/4+c\sqrt3/2+(b+f-h)\sqrt6/4.
$$

Bound each radical between $m/10^9$ and $(m+1)/10^9$, taking $m$ in
order as 1414213562, 1732050807 and 2449489742. Substitution with the
sign of each coefficient gives the indicated integer parts.

## Breaking the fit

For a rational slider value $0<t\le 35/1000$, set

$$
d=t\sqrt5/2,\qquad k=t\sqrt7/10,\qquad e=t\sqrt{11}/10,
\qquad c=2\sin(15^\circ)=(\sqrt6-\sqrt2)/2.
$$

Add the following increments to the seven heptagon lengths in drawn order.

$$
(\sqrt3d+k+e,\ 0,\ ck,\ e,\ d+k,\ 0,\ -d).
$$

For the unit vector $u_j$ at heading $j$ degrees, the identities

$$
\sqrt3 u_{210}+u_{60}-u_{180}=0,\quad
u_{210}+c u_{315}+u_{60}=0,\quad u_{210}+u_{30}=0
$$

give closure. Only the last length decreases and $d<0.040<L_0$.
Positive lengths with the original cyclic headings give a strictly
convex polygon. Its last side falls short of the old pentagon side by $d$.

The five changed lengths are independent modulo $K$ over the rationals.
One can read the coefficients of a putative rational relation directly
from the increments. The radical $\sqrt{15}$ occurs only at position 0,
and $\sqrt{42}$ only at 2, forcing both coefficients to vanish.
Among the remaining positions, $\sqrt{11}$ occurs only at 3 and
$\sqrt7$ only at 4. Finally $\sqrt5$ forces the last coefficient,
at 6, to vanish. This uses the
standard multiquadratic basis of products of distinct square roots of
the primes 2, 3, 5, 7 and 11. The five independent additions to the
pentagon's four give **rank nine**. The five pentagon lengths and the
five changed lengths give ten distinct values. The two unchanged
heptagon lengths are also pentagon lengths.

All corners are strictly obtuse. In any tiling there must be three
corners per vertex with no partial contacts, and neither shape can tile
alone by the [corner count](unrestricted-obtuse.md#reduction-to-a-finite-test).
Thus the rank theorem excludes every tiling at these positive steps.
The visible mismatch only checks the starting arrangement. For this
special pair the distinct-length bound for whole edges also suffices.

## Signed area

Return to the original pair. Write $s$ for the area control's parameter
(displayed as $t$). Change the heptagon lengths by $(-s,0,-cs,0,-s,0,0)$. The second vector identity above
proves closure. Positivity holds for $0\le s<L_7$, since
$L_7<L_5$ and $cL_7<L_6$. The last positive slider step before the first
reversal is $203/1000$. The first collapse preset uses $s=L_7$ exactly.

Write $Q_i$ for the changed heptagon vertices. Vertices 1 and 2 move by
$A=s(\sqrt3,1)/2$, vertices 3 and 4 by $B=s(1,\sqrt3)/2$, and the
others stay fixed. The period vectors are

$$
U=Q_2+Q_3-C,\qquad V=Q_3-P_4.
$$

They change by $A+B$ and $B$. To check the gluings, denote the
half-turned copies by primes. For each oriented side in the left column,
translate the partner on the right by the listed vector to identify the
two sides with opposite traversals.

| Side | Partner | Translation |
|---|---|---|
| $P_0$ | $Q_6$ | 0 |
| $P_1$ | $P'_1$ | 0 |
| $P_2$ | $Q'_5$ | 0 |
| $P_3$ | $Q_3$ | $-V$ |
| $P_4$ | $Q'_1$ | $U-V$ |
| $Q_0$ | $Q'_0$ | $U-V$ |
| $Q_2$ | $Q'_2$ | $U$ |
| $Q_4$ | $Q'_4$ | $V$ |

Here subscripts label sides by starting vertex. The half-turn gives
the remaining matches with negated translations. These identities
follow by vertex subtraction using $Q_2=Q_1-P_4$,
$Q_4=Q_3+P_3-P_4$, $Q_5=C-P_3$ and $Q_6=P_1$.
Thus while all lengths are positive the same flat quotient applies,
with unchanged corner sums. The translations across sides generate
the period lattice of this quotient. Every side translation is in
$\mathbb ZU+\mathbb ZV$, and both generators occur between copies of
faces connected by zero-translation gluings. The dashed cell uses
$U-V,V$, which generate the same lattice and have the same determinant.

Consequently the sum of the four oriented polygon areas equals
$\det(U,V)$ on that interval, with the positive orientation of the
starting basis. Both expressions are polynomials of degree at most two
in $s$, so equality persists even after reversal. From the first
zero onward only formal outlines and signed areas are intended. This
calculation illustrates the area identity, without by itself proving
the rank bound.
