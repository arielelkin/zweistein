# Independent review of the ten nonregular golden filler lines

18 December 2026. **Valid after correction of the intermediate counts.** The 25
noncontrol exclusions among the 26 first-corona survivors and the periodic
alternative for the last survivor are both supported.

I rechecked the repaired second and fourth paragraphs of the
[extension report](../searches/golden-filler-corona-extension.md). They
now give 13/15 distinct input metrics and 12/14 input noncontrols.
The larger numbers count cut appearances across five registered lines per
base. The control occurs once per line and the surviving noncontrol cuts
occur on distinct profiles within each base. The extension deduplicates
before testing. All 12 j=2 and 13 of the 14 j=3 noncontrols fail the
individual-neighbor test. The two controls and short-side j=3 survivor
passed the joint depth-three test.

I checked the closure-domain enumeration, endpoint directions including
both hands, equal prefixes, symmetry at coincident registrations, length
cuts, and overlap and patch pruning. The closure kernel implements exactly
the four fixed shared slots, and branches are constant on the prefix
intervals for the scalar corner test. Every comparison between prefixes
comes from zero, a native length, or a sum of one P and one Q length.
A full clean tiling supplies a root Q, and each extension can follow its
actual carriers. Extra carriers within the chosen patch are checked only
for necessary conditions. Distinct present sectors are counted once by
the canonical geometric pose. Multiset containment, individual-neighbor
tests, and the omission of unseen same-bank tiles relax feasibility.
Frontier registration can choose any valid representation of a geometric
pose because the rules on species, native angles and lengths are intrinsic
and the alternatives include either hand. A patch surviving depth three
alone gives no guarantee of plane extension.

The disputed general restriction on the P neighbor at the tip of a
divided Q side in [the prior review](golden-filler-corona.md) is unnecessary.
The generator imposes the two-side bank bound and unique Q2 split for
a double bank. It permits the native Q2/P contact even when a distinct
F23 ray occurs there.

I replayed both the extension and the retained motif verifier.
The accompanying independent verifier uses exact Euclidean edge
lengths and scalar products to check congruence, and reciprocal-bounded
Minkowski hulls to test all torus shifts. It reproduced 36 directed
contacts and verified the Cartesian drawing arrays.
Replay using python research/reviews/golden-filler-corona-extension.py
inside the repository Conda environment. The atlas build uses the
certificate under the ID golden-filler-short-side-3.
