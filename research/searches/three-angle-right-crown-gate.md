# Five-side crown compatibility in the continuous right profiles

18 December 2026. **Necessary-condition search. Independent review
requested.** The domain is the 44 rank-two signatures surviving the
reduced and univariate closure tests. Each row concerns all
continuous angles and all positive lengths with exactly the listed
right-incident aliases. No new tiling is verified here.

A complete crown chooses a bounded bank block at all five native
sides of a root pentagon. The [builder](three-angle-right-crown-gate.py)
requires the same metric to support one such combinatorial choice
for each species. Each side option stores two endpoint descriptors
and the disjunction of bank equations that can realize them.
For an obtuse root corner, a descriptor records the neighboring
native corner and its native slot along the common ray. The two
side choices must complete the persistent alpha–beta–beta triple.
The ray between the two neighboring corners must have a legal
bank block starting from their other incident slots. The builder
requires at least one of that ray's possible bank equations.

At a right root corner, exactly one incident side lies along an
ordinary block with an internal bank join. The other lies along the
transverse interface. The half-fan partner identified by the
ordinary block must have the same indexed corner and transverse
slot as the partner identified by the transverse block. This
is a necessary equality in the oriented native description,
including reflected placements. Whole transverse contacts are
also indexed as banks starting at their obtuse endpoints, so
the third ray of an obtuse triple can be transverse at its
opposite end.

Every true persistent tiling using both species yields these two
root choices. At every side the selected bank equality is true,
and all selected third-ray equalities hold. Unlike standalone
block and corner marginals, the test requires the metric to admit
a simultaneous selection at all five sides of each root species.
The test does not require that these particular root crowns
generate the feasible incidence flow, and it omits geometric
interior-overlap checks and two-ring compatibility. The
[corona-strata method](../lemmas/three-angle-right-crown-strata.md)
describes the stronger geometric test.

The two crown formulas are appended to the existing oriented
linear flow. Nontrivial alternative bank equalities have Boolean
flags with one-way implications to the relevant length equalities.
The linear model activates a finite set of such flags and of
positive-weight flow blocks. The inherited reduced metric check
imposes closure on the combined active equations. If this check
returns UNSAT, a true metric cannot satisfy the conjunction of
those equalities, so the existing row blocker also applies to the
new flags. Unknown and iteration limit leave the case open. SAT
gives only the relaxed conditions above.

The first development attempt omitted transverse third rays at
obtuse triples. It excluded a known periodic fixture and its
results were discarded. The exact fixture regression checks two
known periodic metrics by retaining only implication rows that
hold in their prescribed exact lengths. The crossed-annulus
fixture uses rational lengths. The isolated fixture reconstructs
the algebraic metric from its root and closure equations. Regression
success means the linear flow and crown formulas can both select
only valid bank equalities at those lengths.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/three-angle-right-crown-gate.py --fixture
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/three-angle-right-crown-gate.py --profile 00
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/three-angle-right-crown-gate.py --profile 01
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/three-angle-right-crown-gate.py --profile 11

The per-signature option counts summarize distinct endpoint
descriptor pairs per native edge before imposing their metric
alternatives. They are counts of options per side, not crown
counts. The defaults are 3000 ms per solver check and 25 support
iterations.

The corrected replay returned 32 SAT, 12 unknown (all timeout),
and no UNSAT. Both fixture checks were SAT. The full outputs are
retained for [00](../certificates/three-angle-right-crown-gate-00.txt),
[01](../certificates/three-angle-right-crown-gate-01.txt),
[11](../certificates/three-angle-right-crown-gate-11.txt),
and the [fixtures](../certificates/three-angle-right-crown-gate-fixture.txt).
The two root choices are compatible with incidence and closure for
at least one metric in each relaxed SAT case. Global existence and
absence of periodic escape remain undecided by this gate.
