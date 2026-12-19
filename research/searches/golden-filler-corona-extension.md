# Adjacent side coronas on the nonregular golden filler lines

18 December 2026. **Exact finite exclusions by replay.** For the ten
nonregular lines of the [first-corona replay](golden-filler-corona-replay.md),
the two published controls and one further point survive the depth-three
test. All other metrics fail a necessary local test. In particular, 25 of
the 26 noncontrol metrics that passed both first-corona filters are
excluded from plane tilings.

The script first repeats the exact Q corner test at the cuts. It retains
17 cut appearances for j=2 and 19 for j=3, counting each of the five
registered lines per base separately. The control appears on all five
lines in each base, and each retained noncontrol profile appears once
within its base. Deduplication leaves 13 distinct input metrics for j=2
and 15 for j=3, including one control per base. In these two bases the
metrics surviving the corner test are exactly those that also passed
both original first-corona filters. The corner test already excludes
every positive open interval. Each side
corona covers all sides of its center with the finite carrier choices
and requires compatible star multisets at its native vertices. For P
the completed center must pay exactly once. The geometric polygons
are all in the oblique basis (1, exp(iπ/5)) and are checked by exact
separation. When a center has both possible native-slot registrations,
choosing one suffices: the other registration is a shape symmetry and
permutes all carrier choices for the physical sides.

For each Q side corona, test whether each of its neighbors can
individually complete a side corona within the common patch. The
individual completions may differ. If they all exist, enumerate joint
choices one center at a time, carrying forward the entire enlarged
patch as disjointness constraints. Repeat over the newly added
frontier. Each operation is necessary in an admitted clean tiling.
The enumeration uses the weakened first-corona constraints and
hence can be more permissive than a clean plane tiling. Its negative
results require neither filling isolated angular sectors nor asserting
consistent choices of unseen parts of carriers.

All 12 noncontrols in the j=2 input and 13 of the 14 noncontrols in
the j=3 input fail the individual-neighbor test. This excludes 25 of
the 26 distinct noncontrols. Both controls and the remaining j=3
noncontrol pass the joint depth-three test. Write r=√5. The surviving
noncontrol Q profile, with its original p fixed,
is

    (1+(r−1)/1000, 1, 1+(r−2)/1000, (3r−5)/2000,
     1+(r−2)/1000, 1+(r−2)/1000, 1+(r−1)/2000).

Replay from the repository root with assertions enabled.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/golden_filler_corona_extension.py
```

The output counts root coronas considered and those passing the
individual-neighbor test, stopping at the first successful joint
depth-three patch. The bound is specific to these lines.

## Periodic realization of the remaining metric

The [six-face certificate](../certificates/golden-filler-short-side-3.json)
defines the repeat golden-filler-short-side-3, with four copies of P and
two of Q. Exact basis vectors and polygon vertices use the oblique
basis (1, exp(iπ/5)). The Cartesian arrays are drawing data.

The [extraction](golden_filler_periodic_extract.py) tries lattice vectors
from differences between translates of equally oriented tiles in a
developed patch. For each tested lattice it reduces the patch modulo
the two vectors, then applies separation and area tests. The bound of
twelve tiles per species only restricts this witness search. The small
[motif verifier](verify_golden_filler_short_side.py) checks the retained
exact coordinates directly. It verifies congruence against the prescribed
tiles, weak separation of every pair of relevant lattice translates,
and motif area equal to the lattice determinant. Any intersecting
translates must have their integer displacements within the floor of
the coordinate span in both reciprocal directions. The finite union
on the torus is closed, so a nonempty uncovered set would be open with
positive area, contradicting area equality.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/verify_golden_filler_short_side.py
```

The ratio of shortest to longest Q side is below 1/1000 for this metric
and above 1/10 for each of the two regular and two nonregular controls,
as verified exactly. A numerical screen of the Cartesian drawings of
50 static atlas records with both five- and seven-vertex faces gave a
minimum heptagon ratio above 0.036, at record-8. Every metric on the
nonregular lines that admits a tiling has a verified periodic alternative.
