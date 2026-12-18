# Simultaneous fan constraints for staggered seams

18 December 2026.

The first staggered pilot's two surviving six-tile seeds both fail the [exact proper-sector closure test](staggered-seam-pilot.md#follow-up-of-013-and-015). The tests rule out those saved placements. They leave the classification of the fixed shapes open.

## What fails independently of metric

An angle census on the failure sectors distinguishes 31 leaves whose open gap has no native-corner sum from 24 whose angles can fill but whose authorized placements collide. For seed 013 the split is 13 angle-only and 12 geometric. For seed 015 it is 18 and 12. The impossible residual angles have unit rays ((4/5,3/5)), ((24/25,7/25)), and ((527/625,336/625)). Their exclusion depends only on the angle palette once the recorded incidence is present. The presence of that incidence can depend on the metric. The shared pentagon and hexagon words have 21 half- or full-turn multisets. An exact native-corner charge test did not separate the inventory.

This distinction motivates imposing far-end requirements before choosing shared lengths. Two native rays departing along a common seam may have unequal lengths. The shorter ray's far corner then sits on a straight side and must belong to a half-turn multiset. If the rays have equal lengths, the two far corners must occur together in a half- or full-turn multiset. Apply this exact disjunction to each chosen interface between fans. A fan with no available length relation is eliminated before solving for the metric.

## Stronger generation gate

The [inverse extension](staggered_seam_inverse.py) keeps the shared rational side-length variables of the six-face core. At each distal endpoint of a whole seam between a root and its remote cap, the remaining angular sector is independent of those positive lengths. Generate every ordered native fan in the proper sector with both hands. Select exactly one fan per site. Enforce all far-end length relations and disjoint interiors across all selected placements in one exact QF_LRA model. Two compatible fans may share an identical tile. This avoids treating a pair of individually favorable models as a simultaneous solution.

The first mode closes the distal P and Q native vertices. The second additionally requires the opposite tips of the central partial seam to lie inside the overhanging bank edges, and closes both corresponding hosted gaps. Both modes retain the earlier normalization (1leq L_ileq24) and use a unit margin on required positive intervals. The two initial angle words and two initial T-flank assignments are fixed from seeds 013 and 015. Each available pair of six-face remote cap poses is tested up to the per-seed cap. Larger sectors, different far-end topology and arbitrary angle words are outside this run. An infeasible result applies only to its tested template. A timeout is unresolved.

## Checkpoint and replay

The four-system [recorded prefix](../certificates/staggered-seam-inverse-checkpoint-2026-12-18.json) tested distal fans for the first four remote-cap variations of seed 013. One template is excluded before metric selection because its forced P sector has no ordered angular fan. In another template, the far-end conditions reduce the P fan domain from 22 to 14 and the Q fan domain from 18 to 16. The three systems with remaining fans are unknown under the solver budget. This prefix supplies no deeper verified patch or conclusion about the remaining family.

```sh
mise exec -- conda run --no-capture-output -n arisearch python -m research.discovery.staggered_seam_inverse /tmp/staggered-fans.json --skip-preflight
```

The program overwrites the designated output after each finished system, recording the site rays, raw angular fan counts, counts after the far-end filter, exact solver outcome and any positive drawing coordinates. Omitting `--skip-preflight` additionally runs the exact preflight on the retained models. A separate `--max-systems` flag is for retaining a short reproducible prefix. No larger patch should be described as a successful pilot result until its exact placement check has completed.
