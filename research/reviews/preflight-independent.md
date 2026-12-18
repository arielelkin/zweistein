# Exact Cartesian preflight review

**18 December 2026. Verdict valid for the reviewed decisions.** I examined
the [preflight](../discovery/preflight.py) with particular attention to
unwarranted eliminations. The separately authored opposite-cut theorem
and its gate are outside this review. A passing proposal has no general
existence or aperiodicity guarantee.

The normalizer removes per-species translations and clears all rational
denominators with a common multiplier. One common divisor acts on both
species. A cyclic squared-distance matrix determines a polygon up to
isometry since distances to three noncollinear points determine every
other vertex. Minimizing over cyclic order and both senses therefore
allows every hand. Dividing by the common gcd of the two integer words
tests common similarity even if the similarity scale itself is irrational.
Swapping species preserves the key. A separately rescaled species cannot
give a false hit unless the new pair is still similar after exchanging
species. Known hits use the exact source witness verified against its
own prototypes.

I checked the pentagon equations against
[Rao's Table 2, page 14](https://arxiv.org/pdf/1708.00274#page=14) and
the side indexing against the
[existing source audit](../literature/pentagrid-monohedral-source-audit.md).
The reflected side leaving index i corresponds to the old side ending at i.
Successive strict corner angles cross at most one half-turn boundary per
step. The product test counts those crossings and requires the final ray
to be real. This suffices for the table targets π or 2π. The family check
uses positive matches only. Completeness of the table is unnecessary.

For the [side test](../lemmas/native-side-cover-with-arbitrary-overhangs-2026-12-01.md),
I considered a single fully spanning edge, an overhang at both ends,
a partial first edge followed by a full last edge, and corners with a
third tile passing straight through. A single edge covering with one
or both ends partial must be longer than the host. For longer chains
the interiors have fixed lengths, the partial ends range over open
intervals, and the sum propagates exactly. Repeated angle values in
the star tests retain multiplicity. A root corner cannot have two
overhanging neighbors, and one strictly convex neighbor cannot cover
positive segments on both sides of that same corner without interior
overlap. The cyclic closure test may forget constraints between different
placements. This enlarges its state space safely for exclusion.

A node cutoff in the angle finder does not prove a missing angle. In
the side tests the incomplete stage returns an unknown reason without
removing a species. The pipeline can still retain an independently
verified period. The last active species must either pass a separate
exclusion or remain eligible. Finite period misses and growth failures
alone give no negative theorem. Resource settings cover specified search
stages only, without any guarantee of a whole-process time or memory bound.

The retained tests passed. In addition I called the side test directly
on all four reverified mixed controls, bypassing omission shortcuts.
All passed at default budgets, and each returned unknown with one side
node or an edge ratio limit of one. No mathematical defect or repair
was identified in this scope.

```sh
mise exec -- conda run --no-capture-output -n arisearch python -m pytest -q research/discovery/test_preflight.py
mise exec -- conda run --no-capture-output -n arisearch python - <<'PY'
from research.discovery.preflight import known_periods, normalized_candidate, side_screen
for entry in known_periods().values():
    pair, _ = normalized_candidate(entry["candidate"])
    for nodes, ratio in [(250000, 64), (1, 64), (250000, 1)]:
        row = side_screen(pair["polygons"], [0,1], star_nodes=100000,
                          side_nodes=nodes, edge_ratio=ratio)
        assert not row.get("excluded_species")
        assert ("unknown" in row) == (nodes == 1 or ratio == 1)
PY
```
