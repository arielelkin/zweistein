# Independent review of the length-rank demonstration

**Verdict — valid.** The [worked example](../lemmas/length-rank-demonstration.md)
starts from drawing 0 of the [four-face certificate](../certificates/unrestricted-obtuse-motifs.json).
I checked the exact construction and its use in the Edge fit and Signed area
views in [result-geometry.js](../../atlas/result-geometry.js) and
[results.js](../../atlas/results.js). This review uses the existing
[rank theorem](../lemmas/eight-length-rank.md) and
[whole-edge bound](../lemmas/area-signature-obstruction.md).

## Attempts to invalidate the example

* **Starting rank and handedness.** Reversing the native heptagon word
  gives 7463520. Reconstructing the polygons from the listed headings
  gives the certificate poses and periods. I checked the mod-13 minor
  and the rational enclosures for all eight lengths. The power matrix
  has rank four, already attained by the first four pentagon rows.
* **Accidental equalities.** Over the rationals, modulo the original
  length span, read the coefficients of √15, √42, √11, √7, √5 in that
  order. They force the multipliers of changed sides 0, 2, 3, 4, 6 to
  vanish successively. Every pivot is a nonzero rational multiple of
  the slider value. The five changed lengths are therefore distinct
  from each other and from every pentagon length. Sides 1 and 5 still
  duplicate pentagon lengths. This gives ten distinct lengths and rank
  nine for every rational step in (0, 35/1000]. Arbitrary irrational
  values are outside this argument.
* **Closure and convexity.** The three components proportional to
  d, k and e close separately by the listed unit-vector identities.
  Only side 6 shortens and it stays longer than 0.038. The positive
  edge vectors turn once in cyclic order, with turns strictly between
  0° and 90°. For each directed edge the heights of the other vertices
  above its line first increase and then decrease back to zero, proving
  strict convexity. The changed edges in the renderer follow by
  differencing the vertex displacements. In particular vertices 5 and
  6 both shift by (−d,0). The shortfall at the red edge is d.
* **Excluding all tilings.** A straight angle cannot be filled with
  these strictly obtuse corners. Every vertex therefore has three
  corners and all contacts are whole edges, regardless of reflections.
  In a square of side R, if m and n count the two species, summing
  corner angles and subtracting 120° per corner gives
  60°(n−m) = O(R) from the boundary strip. Since m+n grows quadratically,
  neither singleton tiles. Both cited bounds exclude the deformed
  pair at every positive rank step. The mismatch visible in the old
  placement alone would establish much less.
* **Formal versus physical geometry.** I checked both endpoints of all
  twelve gluings with the stated translations. Zero-shift matches
  connect all four faces, and U and V occur as shifts. The positive
  interval thus develops the same flat quotient. The displayed basis
  U−V,V preserves its determinant. With the area parameter denoted
  by s, the first collapse is at L₇ in (0.203,0.204). The other two
  occur at L₅ in (0.222,0.223) and L₆/c in (0.306,0.307). The heptagon's
  signed area crosses zero in (0.270952,0.270953) and the four-face
  total in (0.368300,0.368301). Both decrease throughout [0,0.45].
  At the latter root the two vectors are dependent. The shoelace
  identity survives even this degeneracy. Beyond the first collapse
  the view makes no assertion of an actual tiling.

There was no mathematical defect requiring repair. The display now
distinguishes the exact collapse preset from step 203. I ran the
[geometry checks](../../atlas/dashboard-test.cjs) on the source motif
for all 35 positive rank steps, all 451 area steps and the collapse
preset. Those are numerical checks of the drawing. The exact argument
does not depend on rendering precision. This review covers the two
controls above and makes no claim of novelty or resolution of the
general aperiodicity problem.

## Independent exact replay

Run the following from the repository root with assertions enabled.
It checks the source ranks and both polynomial identities over the
cyclotomic field, including integer translates of every paired edge.
The algebraic-real comparisons isolate the thresholds without sampling.
No search, solver or random choices are involved.

```sh
mise exec -- conda run --no-capture-output -n arisearch python - <<'PY'
import json
from sage.all import AA, QQ, QQbar, ZZ, GF, CyclotomicField, PolynomialRing, matrix

a = json.load(open("research/certificates/unrestricted-obtuse-motifs.json"))["drawings"][0]
M = matrix(QQ, a["length_zeta48_coefficients"])
assert M.rank() == 4 and GF(13)(M[:4, [0,2,4,10]].det()) == 2
assert all(row[i] == 0 for row in M for i in range(1,16,2))
K = CyclotomicField(24)
z = K.gen()
R = PolynomialRing(K, "t")
t = R.gen()
c = (z - z**(-1)) / z**6
L = [sum(row[i]*z**(i//2) for i in range(0,16,2)) for row in M]
A = lambda x: AA(QQbar(x))
assert len(set(L)) == 8 and min(map(A,L)) > QQ(7)/100
for x,b in zip([L[7], L[5], L[6]/c], [203,222,306]):
    assert b < 1000*A(x) < b+1

def walk(labels, degrees, delta):
    f = [R.zero()]
    for i,angle,d in zip(labels,degrees,delta):
        f.append(f[-1] + (L[int(i)]+d)*z**(angle//15))
    assert f.pop() == 0
    return f

p = walk("01234", [0,60,135,210,285], [0]*5)
h = walk("7463520", [210,285,315,30,60,135,180], [-t,0,-c*t,0,-t,0,0])
o = p[1]+p[2]
faces = [p, [o-x for x in p], h, [o-x for x in h]]
U, V = h[2]+h[3]-o, h[3]-p[4]
bar = lambda q: R([x.conjugate() for x in q])
det = lambda x,y: (bar(x)*y-bar(y)*x)/(2*z**6)
area = lambda f: sum(det(x,y) for x,y in zip(f,f[1:]+f[:1]))/2
D = det(U,V)
assert D == sum(map(area,faces)) and D[2] == QQ(1)/2
for i,f in enumerate(faces):
    for j,(k,l) in enumerate(a["partners"][i]):
        g = faces[k]
        J = f[j]-g[(l+1)%len(g)]
        assert J == f[(j+1)%len(f)]-g[l]
        r,s = ZZ((det(J,V)//D)[0]), ZZ((det(U,J)//D)[0])
        assert J == r*U+s*V
for q,b in [(area(h),270952),(D,368300)]:
    Q = PolynomialRing(AA,"t")([A(x) for x in q])
    assert Q.derivative()(QQ(45)/100) < 0 and Q[2] > 0
    assert Q(QQ(b)/10**6) > 0 > Q(QQ(b+1)/10**6)
print("passed")
PY
```
