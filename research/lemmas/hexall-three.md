# Three lengths on each hexagon

20 December 2026. [Independently reviewed](../reviews/hexall-three.md).
No realization or priority claim.

**Theorem.** Two genuine convex hexagons each having at least
three distinct lengths admit a doubly periodic tiling whenever they
admit any tiling. All isometries, partial contacts and omission of a
species are allowed.

By the [four-length theorem](hexall.md) only the case where both
hexagons use exactly the same three lengths remains. Use its reduction
and conventions throughout. The verifier lists every length-six word
on 0,1,2 using all three names and retains the dihedral minimum without
renaming. Form all unordered pairs with repetition, then prune
trivalent links by far-ray matching. Require a mixed link and a link
cover of all twelve corners. After normalizing the surviving pairs
under simultaneous name permutation, the independent dihedral actions
and exchange, exactly 232 word orbits remain.

For every such orbit the necessary real linear system of the
four-length theorem with the indicated conditional periodic
witnesses and finite patch exclusions is infeasible. The same proof
applies because each patch uses the stated links, and each gluing
uses only equal-length sides. The [verifier](../searches/hexall_three.py)
compares the full set of orbit keys to the
[certificate](../certificates/hexall-three.json), verifies all 2,551
gluings and 1,003 failed disks and checks all 232 final systems.
This uses the same [checking functions](../searches/hexall.py)
with the second arithmetic solver in Z3 4.16.0 and no timeout.
The run on the pinned Python 3.12.16 environment completed.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/hexall_three.py

The words were tested first with the [four-length producer](../searches/hexall_produce.py)
procedure, changing the domain to exactly three pooled lengths.
Initial limits were 60 refinements and 4.5 seconds per solver check.
For interrupted systems use the same torus search earlier, on
positive triples up to lattice index 8, then all available triples up
to 12 and positive triples up to 24 before testing patches. The
remaining fallback uses all available triples up to index 36. The
densest cases used up to 400 refinements and 150 seconds per check,
switching to Z3 arithmetic solver 2 for 001002/000012 after timeout.
Only the final verified certificates are used in the proof.

The other three-length cases, where one species uses at most two
lengths, are outside this statement.
