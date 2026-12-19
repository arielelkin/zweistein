# A thin pentagon surrounded by thick pentagons

18 December 2026. Finite combinatorial lemma with a direct exhaustive
checker. Independent hostile review pending. Use the 430-face patch,
species, complete links and tree rules of the
[first expansion test](penrose-vertex-expand.md). Each face now gains
exactly one side. Any native side can play that role on each copy.
No source angles or lengths are preserved.

## Isolation lemma

Every such combinatorial expansion has a thin face with four complete
source links and **all five** resulting corners meeting thick neighbors
only. Starting at the single old degree-three link and traversing
in either direction, the valences at these
corners are (3,u,3,3,v), with u,v in {3,4}.

In particular, for any geometric realization by one genuine pentagon per
species with whole contacts, every thin side length belongs to the thick
length set. Each thin angle equals two straight angles less the sum of
two or three thick angles, with repetitions allowed. Summing these
expressions gives a sum of 10 to 12 thick angles equal to seven straight
angles. Its integer count vector is independent of the thick pentagon
sum vector, since a constant integer multiplicity would have to be 7/3.
Thus all ten angles together with π have rational span dimension at most
four. These are necessary conditions only.

### Finite proof

Use [the 55-node checker](penrose_vertex_isolation.py), which imports
just the board and species from the earlier expansion computation.
At each complete link, enumerate every subset of at most floor(n/2)
diagonals, rejecting repeated endpoints and alternating endpoint pairs.
Repeats are impossible as the incident face would gain twice. Regions
can be read off from the choices of closed sides of the cutting lines.
A diagonal cuts a convex link polygon exactly along the chord. Successive
noncrossing cuts have no intersections in its interior, so the resulting
regions have precisely the original vertices satisfying their respective
side choices. A choice with fewer than three vertices contributes no
region.

Each dissection row records per incident face the gain and the number
of its resulting corners in regions containing at least two thin faces.
To contradict the lemma require every thin face with four complete links
to have positive total count. Also require gain sum one on each face
with four complete links and at most one otherwise. No test on partial
links is needed. The checker deletes a row only when its pair of entries
on some face has no simultaneous support among the current domains of
the other links at that face. Changes requeue all other affected faces.
With a nonempty stable collection, branch over all rows of any remaining
nonsingleton domain. The relevance score affects only branch order.
Every branch ends at an empty support, in 55 calls including the root.
A solved singleton assignment would trip the assertion.

A thin face with an old trivalent link containing another thin face
cannot be isolated there. The checker finds 30 remaining fully interior
thin faces. Each has degrees 3,4,5,5 with a unique thin face at the
first two and two thin faces at each of the last two.The checker also verifies cyclic order 3,5,4,5 up to rotation.
At each five-link at most one diagonal fits, since two disjoint
noncrossing chords in a pentagon would require two disjoint ears
with distinct endpoints, consuming at least six vertices. Isolation
requires a cut separating the thin faces and neither can be an
endpoint, since that endpoint would belong to both regions. The only
possible gain is thus in the four-link, which splits into two triangles.
This proves the stated valences and all geometric consequences follow
from the full vertex equations.

[The CP-SAT cross-check](penrose_vertex_motif.py) independently cuts
regions by recursion and marks corners. Thick corners are unmarked.
Require a mark on every thin face without an old thin neighbor or missing
side neighbor. No complete resulting vertex may have a single mark.
Under failure of isolation one could mark every thin corner meeting
another thin, and all incomplete corners of thin faces. A thin face with
an old thin neighbor already fails isolation. The solver returns
INFEASIBLE.

## Angle grids and limits

By isolation, a common grid π/h on **thick angles alone** gives the
same grid on the thin species. [The angle test](penrose_vertex_angles.py)
excludes h=5 and h=6 for the aperiodicity target. An adjacent supplementary
pair on either pentagon already gives a periodic tiling by that species
[alone](../lemmas/pentagrid-pentagon-angular-reduction.md#the-adjacent-supplementary-escape).
Otherwise enumerate all five-tuples of integers from 1 through h−1
summing to 3h with no adjacent sum h, keeping the minimum under cyclic
shift and reversal. There are respectively three and seven choices,
independently for each species. Each copy can take any cyclic shift in
either sense. Place two successive entries at any one of the four old
corners, and the remaining entries singly in cyclic order with a zero
padding slot. Every complete link chooses a dissection with no shared
diagonal endpoints. At a gain the first entry belongs to the region
containing the next face in counterclockwise link order, since that
neighbor meets the incoming edge of the counterclockwise face. The other
region uses the second entry. Every region sum must be 2h. CP-SAT returns
INFEASIBLE in both domains. These two grid exclusions depend on the
solver, with no separate UNSAT proof.

There is a pitfall in applying primitive reduction directly to all ten
angles. At straight angle zero modulo any modulus, the two identical
words (1,−1,0,0,0) cancel at both ends of each gained contact by
traversing faces positively and placing the first two entries there.
Even placing those entries on selected *old* sides works, independently
of the gains. The [matching certificate](../certificates/penrose-vertex-matching.json)
specifies the outgoing side index on each of 430 faces. Reversal of
every interior selected edge is selected too, leaving 14 selected boundary
edges with no complete endpoints. Thus the raw modular checks always
admit a primitive residue row. This does not invalidate the earlier
contracted test or assert any lift to true angles.

## Replay

From repository root, pinned arisearch environment, assertions enabled.
All solvers use one worker and default seed. Only the angle runs have
limits, 20 and 140 deterministic units respectively. A preliminary
20-unit h=6 attempt returned UNKNOWN. The extended run completed.
The matching check needs no solver run unless regenerating with
`--write`. Additional [incidence checks](penrose_vertex_capacity.py)
reapply the same substitution and one-gain conditions on levels 6–8,
respectively 1140, 3010 and 7920 faces, all feasible. Those checks use
paired triangle bases and full link cycles only. They are ancillary
computational evidence and do not enter the proof. Preliminary propagation,
alternate support tests and a slower interrupted branching order were
discarded reconnaissance.

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_vertex_isolation.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_vertex_motif.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_vertex_angles.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_vertex_matching.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_vertex_capacity.py
~~~

Neither existence nor a complete obstruction for arbitrary angles follows.

## An all-thick split and the maximal rank case

The direct checker also reruns with no contact-count restriction and
with only the empty dissection (first row) allowed at every all-thick
link. All such links have size five. Propagation exhausts a domain
before any branching. Thus some all-thick link splits, supplying thick
count rows c,d of weights 3 and 4 respectively, each with angle sum 2π.

If the joint rational span dimension is four, the only linear relations
among the five thick angles and π are generated by the pentagon sum and
the triple, since the thin angles are already in this span. Write r for
the all-ones vector of length five. Then d = a r + b c, where
5a + 3b = 4 by weights and 3a + 2b = 2 by angle sums. Thus d = 2r − 2c.
Consequently c selects three distinct native slots, and d doubles
the complementary pair. This pair is supplementary and must be
nonconsecutive to avoid a periodic escape. Moreover every thick triple
and quadruple summing to 2π has these same respective count vectors.
A thick quintuple summing to 2π would have row 4r − 5c, impossible by
nonnegativity. Hence in this case every all-thick link splits.

For the total thick multiplicity K at the isolated face, the row is
(2K−21)r + (35−3K)c by the same two equations with right sides K and
7. Nonnegativity excludes K=10.

### Rank four exclusion for the aperiodicity target

In rank four there is a rational-linear functional on the span that
takes π to 6, each of the three c slots to 4, and each of the two
complementary slots to 3. Indeed the only two independent relations
on these generators are satisfied by the assigned values. Up to cyclic
relabeling, the projected thick word is (3,4,3,4,4), using the
nonconsecutive condition above. This step excludes a periodic escape
only for the original tiles.

Use the isolated thin face to order the projected thin word. Its
positions 0,2,3 lie in {4,5,6}, being 12 minus a sum of two projected
thick angles. Choose sense so position 1 lies
in {0,1,2,3} by K>10. Position 4 lies in {0,…,6}. The sum is 18.
No positivity, supplementary-pair exclusion or strict upper bound
is imposed on this image.

[The projection test](penrose_vertex_rank.py) requires precisely these
word domains and the same dissection constraints as the grid test,
requiring all all-thick links to split. Thick faces use a table of
both traversal directions and all rotations and gain locations.
On thin faces, with gain at j, native start k and sign s, the gain
slots read k and k+s and the next three corners read k+2s through
k+4s modulo five. Separate Boolean gain flags allow zero projected
angles. The solver returns INFEASIBLE (one worker, default seed, limit
40 deterministic units, no independent solver certificate). Replay

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_vertex_rank.py
~~~

Thus for an aperiodicity candidate from this construction the joint
angle rank including π is at most three, conditional on this solver
result. Additional independent relations in lower ranks can prevent the
projection. The next step is to classify those extra relations using
the isolated face and all-thick split. Other projection experiments
were discarded reconnaissance.
