# Hat dissection search, 20 December 2026

**Resumption.** Row 817 of the [corrected pilot](../certificates/switch-outer-full.txt)
gives the cyclic faces of the [exact pentagon and heptagon](../lemmas/switch-heptagon.md).
The [family proof](../proofs/zweistein.md) checks these faces from
scratch. It uses no claim of exhaustive search. [Bayly](https://doi.org/10.5281/zenodo.23845916)
already described the same dissection. The remaining pilot rows
are unnecessary for the construction.

## State at the earlier pause

All workers stopped. No new tiling verified. The reviewed
[one-parent construction](../lemmas/switch-hat.md) and
[three-hexagon obstruction](../lemmas/switch-fit.md) are unaffected.

Exploratory files only. No completeness or impossibility claim.
`switch-flow.py` enumerates 4/5-piece maps of the 13-corner Hat by
a simple outer adjacency graph, including straight boundary splits,
interior T vertices and flat sectors on reflexes. All pieces of size
at least five must touch an exterior segment since there are at most
four other neighbors. `switch-solve.py` uses that module and signed
integer elimination on angle sums and segment lengths with optional
angular drift t as in [the two-parent model](../lemmas/newparent.md).
The corrected pilot admits zero-length outer arcs at repeated switches.
The provisional transcript is `../certificates/switch-outer-full.txt`.
`switch-view.py` displays the remaining rows. A future replay from root
uses the following commands, only when research resumes.

    mise exec -- conda run --no-capture-output -n arisearch nice -n 15 taskset -c 6,7,14,15 python -B research/searches/switch-solve.py 1 4 5
    mise exec -- conda run --no-capture-output -n arisearch nice -n 15 taskset -c 6,7,14,15 python -B research/searches/switch-view.py research/certificates/switch-outer-full.txt

Check the surviving straight cases by vector closure first. Check
row 817 separately (heptagon). For opposite drifts compare the allowed
b(t) curves. Example row 170 has a pentagon with angles
120,120,90+t,120,90−t and outgoing lengths b+v,b,1,1,v. Closure
gives b=cos(t)/√3−sin(t), v=cos(t)/√3+sin(t).
An independent audit of enumeration, elimination and geometric arguments
is still needed. The earlier `switch-outer-pilot.txt` and
`switch-drift-pilot.txt` in certificates are discarded because they
omitted intermediate sectors at boundary points. A separate preliminary
whole-seam probe `switch-remap.py`, `switch-explore.py` and
`../certificates/switch-{remap,z}-pilot.txt` is discarded, including
an interrupted order-nine run. Do not rely on its counts as evidence.
