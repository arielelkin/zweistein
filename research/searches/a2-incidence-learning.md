# Incidence-first real-angle pilots on the A2 scaffold

18 December 2026. **Bounded computational results.** The domain is
the pentagon–hexagon one-chord model of [the coincident-end search](
a2-coincident.md), including direct and reflected pieces, both
orders of opposing ordinary sends, and coincidences. The incidence
solver proposes whole face rows without an angle grid. The angle
solver then uses exact linear rational arithmetic, testing the full
set of outer-path layouts for those rows against polygon angle sums,
open arcs and closed junction stars. The standard runs require every
angle to exceed 60 degrees and disallow adjacent pentagon supplements.
The relaxed run requires angles greater than 45 degrees and allows
every supplement.

## Reusable exclusions

Each angular face relation is guarded by a Boolean. A shared arc is
guarded by both face Booleans and a star by every incident face
Boolean. Therefore an UNSAT assumption subset is already UNSAT with
only its internal arcs and complete stars. Replacing the discarded
face rows cannot cure it. The exact negative result is rechecked with
the recorded subset, and CP-SAT forbids the corresponding conjunction
of rows on later proposals.

The projection variant retains each core face’s arc codes and its
possible joint linear angle expressions on the internal core arcs
and retained star ports. Substituting any row with the same projection
leaves the equations and alternatives on those ports identical. The
first projected learned clause admits 6, 3, 1, 1, 15, 1, and 2 original
row replacements on the seven faces, respectively, and forbids their
entire Cartesian product. This equivalence ignores angles on arcs
leaving the core. Expression equality uses normalized linear terms,
so a failure to recognize equivalent expressions merely weakens the
projection.

## Runs

| Domain | Seed | Result |
|---|---:|---|
| Order seven, a degree-six coincidence required | 0 | All 50 proposals UNSAT |
| Order seven, coincidence optional | 19 | All 100 proposals UNSAT |
| Order seven, a degree-six coincidence required, projected learning | 0 | Six proposals UNSAT, then incidence UNKNOWN |
| Order nine, a degree-six coincidence required | 0 | Incidence UNKNOWN before any proposal |
| Order seven, a degree-six coincidence required, angles above 45 degrees, supplements allowed | 23 | All 100 proposals UNSAT |

The [script](a2_incidence_learning.py) records all proposed rows and
the assumption subset for each failure. These are Z3 exact linear
arithmetic outcomes. Independent arithmetic checks of each new core
remain open. CP-SAT uses one worker and five deterministic time units
per call. Z3 has ten million resource units per angle fit. The search
includes no length, closure, global extension or aperiodicity tests.
A fixed proposal count or UNKNOWN leaves the rest of the domain open.

Replay the commands below from the repository root with each
`python` preceded by
`mise exec -- conda run --no-capture-output -n arisearch`.
The optional `--output` argument creates a new JSONL file and refuses
to overwrite a retained run.

~~~sh
python research/searches/a2_incidence_learning.py --coincidence --steps 50
python research/searches/a2_incidence_learning.py --steps 100 --seed 19
python research/searches/a2_incidence_learning.py --coincidence --project --steps 50
python research/searches/a2_incidence_learning.py --depth 9 --coincidence --steps 10
python research/searches/a2_incidence_learning.py --coincidence --minimum 1/4 --allow-supplements --steps 100 --seed 23
~~~

Order-seven streams are retained as
[a2-incidence-learning-d7.jsonl](../certificates/a2-incidence-learning-d7.jsonl),
[a2-incidence-learning-d7-free.jsonl](../certificates/a2-incidence-learning-d7-free.jsonl),
[a2-incidence-projection-d7.jsonl](../certificates/a2-incidence-projection-d7.jsonl), and
[a2-incidence-learning-d7-acute.jsonl](../certificates/a2-incidence-learning-d7-acute.jsonl).

## The 60-degree threshold of the original six-face core

The lower threshold for the **projected** six-face obstruction in
[a2-coincident.md](a2-coincident.md) is sharp. Normalize a straight
angle to one. The two angle vectors, listing the five pentagon
entries followed by the six hexagon entries, are

\[
\begin{aligned}
v_0={}&(5/6,1/3,1/3,1,1/2,\quad 1/2,1,5/6,5/6,1/3,1/2),\\
v_1={}&(1501/1800,151/450,299/900,299/300,301/600,\quad
449/900,1799/1800,749/900,1499/1800,299/900,227/450).
\end{aligned}
\]

The [exact replay](../reviews/a2_coincident_layout_check.py) checks that
both use the same path assignment on every retained face and satisfy
all retained equalities. Thus `(1-t)v0+t v1` has the same compatibility
for every `0<t<=1`. Its angles are all strictly below 180 degrees
and the minimum can be made arbitrarily close to 60 degrees. The
original exact exclusion supplies the other direction of sharpness.
This certificate concerns local angle equations. It has no prescribed
side lengths and gives no geometric realization. The added sharpness
claim awaits independent hostile review.

## Conditions for reopening

The pilot concentrated many independent proposals around the same
central stars. A finite classification would need a stronger
incidence mechanism, such as exhaustive port-state elimination for
the repeated three- and four-face neighborhoods with projection
classes indexed by relative orientation and matched across their
occurrences. Another concrete reopening is a metric-first scaffold
that fixes a constructive length assignment with positive polygon
closure, then uses its angle equations to limit incidence. Extending
the proposal count alone offers no coverage guarantee. The sharp
threshold also prevents transferring the six-face obstruction to
the relaxed lower-angle domain without a new mechanism.
