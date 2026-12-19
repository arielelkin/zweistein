# A2 with coincident opposing chord ends on an open arc

18 December 2026. **Finite angle search.** Retain the junction graph and
strict piece corners of [the distinct-end construction](a2-junction.md).
On an open arc, opposite chord ends may now coincide. The shared mark
is a four-sector vertex and contributes one outer interval break to
either bank. It has no ordinary receiving corner. All original marks
of valence two stay suppressed. The two shapes are a pentagon and a
hexagon, each with a designated chord side.

## State and exact tests

Each arc carries an ordered sequence of ordinary sends, ordinary
receivers, or a single coincidence. The existing path-length bound
still prevents two same-bank sends in one open arc, even with coincidences.
If both opposite banks send, either there are two distinct marks with
the two possible orders or there is one coincident mark. If a face has
degree \(d\), its pieces have degrees \(n,m\) and \(j\) chord ends hit
junctions, the count of ordinary receivers remains \(n+m-4-d+j\).
Coincidence is counted as a send on each bank and contributes zero
ordinary receivers. The two boundary paths continue to require \(n-1\)
and \(m-1\) intervals.

Use angle units of \(180^\circ/h\). An arc token consists of an incidence
kind and an integer angle. A send stores its required receiving sector,
a receiver stores its own sector, and a coincidence stores the sum
of its two local chord sectors. Across the arc, reverse the word and
exchange sends with receivers. A coincidence must face a coincidence
with complementary stored angle, with sum \(2h\). For the motif filter
the other bank may contribute any two chord-end angles at a
coincidence, an overestimate that the shared arc check refines.
The order-nine scaffold, junction completion filters and rejection
tree method are those of the [independently reviewed distinct-end
search](../reviews/a2-junction.md).

The selected pentagon/hexagon grids are \(h=6,7\) with all angles
strictly between 60 and 180 degrees. Supplements are allowed except
for adjacent pentagon corners. No closure, metric lengths, or global
matching rules are imposed at this stage. The [retained record](../certificates/a2-coincident.json) has these counts.

| h | P/Q pairs | Motifs | Sectors | Faces | Arcs | Simultaneous |
|---|---:|---:|---:|---:|---:|---:|
| 6 | 222 | 222 | 222 | 105 | 0 | 0 |
| 7 | 6417 | 6209 | 6201 | 4490 | 60 | 0 |

In the distinct-end model only 104 pairs give nonempty face tables on
the first grid. The 60 arc survivors on the second grid each have a
retained simultaneous rejection tree. This certifies angular exclusion
only on the two grids and within the stated incidence model.

## Coincident incidence and its rational angle obstruction

The order-seven board admits a candidate incidence with a coincident
cut on face 0 arc 2 and face 4 arc 2. They have degrees six and four,
respectively. The [witness](../certificates/a2-coincident-incidence.json)
routes all 12 tracked faces and all five closed junction stars. In a
closed star the number of chord hits is at most five minus its valence,
as every individual corner must exceed 60 degrees. The saved pattern
passes this incidence check and the shared arc word checks. The
order-nine incidence attempt with at least one tracked degree-six
coincidence returned UNKNOWN at five deterministic CP-SAT units.

The order-seven incidence has no compatible pair of real angle words.
The [rational probe](a2_coincident_rational.py) tests this frozen pattern
with exact rational coefficients over the reals and no angle grid.
It allows every compatible ordered outer path and both hands of each
piece, all supplements, and independent choices on the faces. Each
strict angle lies between one third and one straight angle, pentagon
and hexagon sums are three and four, junction sectors sum to two,
ordinary arc angles agree after reversal, and coincident sectors
sum to two. Z3 reports UNSAT at the specified resource limit. This
solver result classifies the saved incidence and has a six-face
projection. Keep faces 1, 2, 4, 13, 14 and 18, their internal arc
equalities, and the junction at zero-based index 3 in `closed(7)`.
This projected system is still UNSAT. Any larger incidence assignment
with the same six face rows and relative positions inherits the
obstruction. The reduction keeps neither the mate face 0 nor its
coincident-angle equation with face 4. It does keep the local path
layout at face 4, which includes the endpoint of that coincidence.

The [exact independent arithmetic replay](../reviews/a2_coincident_core_check.py)
uses Sage rational polyhedra with the PPL backend in place of Z3.
For each of the six faces it deduplicates to four linear sector
assignments. Given any branch, introduce a common margin \(t\) with
\(1/3+t\le x\le 1-t\) for each piece angle \(x\), and \(t\ge 0\).
This yields a bounded rational polytope. The strict bounds are
feasible exactly when a vertex has \(t>0\). All 4096 branches survive
the checks made before imposing the last face and the retained
junction equation. All 4096 fail the final strict feasibility test.
The two solvers share the outer-path enumeration.

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/a2_coincident_incidence.py --depth 7
mise exec -- conda run --no-capture-output -n arisearch python research/searches/a2_coincident_rational.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/a2_coincident_rational.py --core
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/a2_coincident_core_check.py
~~~

## Interval balance over a patch

For a finite set of \(F\) fully routed faces write \(J\) for their
junction hits, \(C_i,C_b\) for interior and boundary coincidences,
and \(R_o,R_i\) for outgoing and incoming ordinary sends across
the boundary. Then
\[
  2J+2C_i+C_b+R_o-R_i=\sum_{f}(d_f+6-n_f-m_f).
\]
Indeed, every face sends two ends. An interior coincidence consumes
two ends, a boundary coincidence one. Each interior ordinary send
consumes one end and contributes one receiver. Summing the local
ordinary-receiver formula and eliminating the interior ordinary
send count gives the identity. Thus junction hits and coincidences
spend the same interval budget per interior event, up to boundary
flux. This constraint can filter proposed incidence patterns before
any angle choice.

## Replay

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/a2_coincident.py
~~~

Use `--write` to regenerate the angle record. The search uses integer
arithmetic and one process with deterministic iteration and no cap.
