# Independent audit of the pentagonal gap cliques

18 December 2026. **Verdict — valid** for the three-letter bound and two-registration extensions in [the gap analysis](../searches/sphinx-gap-cliques.md). This review concerns the prior results only. The [four-letter extension](../lemmas/sphinx-gap-supports.md) was developed during this audit and needs a different reviewer.

## Assumptions checked

I checked the actual-offset convention, including a zero real value, distinctness under conjugation, the area bound, strict gap convexity, a possibly flat sixth contact on the hub and reflections of either tile. I examined the possibility that a face type occurs only along an interface of zero density. The existence of even one instance forces six closed spokes at each of its corners. Tests on every pose are valid by reflecting or rotating the whole plane. Thus no positive frequency is needed. The common area equation depends only on the two congruence classes.

I checked the two sample triples in the original integer script. Their five vertices satisfy the strict supporting determinants and the full squared-distance matrix up to cyclic order or reversal. In the equilateral case side square 19 also occurs as a diagonal, so a test based only on sorted distances would have been unsafe. The full reindexing test handles this. I also checked the conjugate reversal after the unique collapse is fixed. It reverses the endpoints of that pair and reads the remaining four in reverse order.

## Separate computation

I wrote [another implementation](../searches/sphinx_gap_supports.py) of the physical tests. It uses signed triple determinants and integer quadratic elimination as described in the [four-value argument](../lemmas/sphinx-gap-supports.md#exact-elimination). It tests all supports of size two in addition to the larger cliques. In particular it does not prune pairs by requiring mutual face adjacency. For each pose of each word, the implementation requires the **entire** sector to occur on a closed walk of six spokes. In contrast, the earlier wedge test requires only the two labels issuing from the same corner. I checked that these different necessary relaxations yield consistent conclusions.

For the three-letter rows the audit runs exact nonlinear feasibility on every surviving pair and triple with shared variables. The geometric pair counts for a real collapse alone, conjugate collapse alone and both are respectively 22,14,0. The numbers of simultaneously realizable triples are 4,2,0. No four-clique survives even the integer test. None of the triples has all its posed sectors supported by closed walks. This agrees with the earlier conclusion, even in the two cases where a walk exists for a proper subset of the sectors.

For the two-registration case on four letters, each branch first passes the same integer elimination, closed walks, and hub area tests. Next impose the original polynomial equations represented by the pivots, with actual products in place of their columns. The row operations preserve the equation space and added product equations follow from existing affine equations. Test each hub individually, including all six weak turn inequalities, then each pair of individually feasible hubs together. Require equality of their fifteen pairwise squared distances after one of twelve dihedral bijections or a flat turn on each. This disjunction includes congruent pentagons with different locations of the extra flat contact.

| Complement row in the new script | Gap pairs after elimination and renaming | Full sector coverage | Branches after hub test | Pairs of hubs tested jointly |
|---|---:|---:|---:|---:|
| one | 113 | 2 | 1 | 0 |
| both | 28 | 0 | 0 | 0 |
| cross | 65 | 0 | 0 | 0 |
| fixed | 32 | 2 | 2 | 0 |
| swap | 135 | 5 | 5 | 0 |
| LM | 186 | 19 | 12 | 1 |
| L | 73 | 9 | 2 | 3 |
| Z | 126 | 7 | 7 | 0 |

All four remaining joint tests returned infeasible. Thus two gap registrations on either four-letter alphabet require a single hub orbit. The prior [signed one-hub theorem](../lemmas/sphinx-chiral-hubs.md) applies.

I verified the additional long mask 6 on (2,2,4,7,7,4). One hub is regular and the other has three equally spaced occurrences of a common real letter and two distinct remaining values. That letter cannot vanish because the contacts must be distinct. The three points force the circumcenter at the lattice site and thus all six letters identical. I verified the two-real long mask enumeration in the integer script. Identical endpoint pairs imply a zero-or-three collapse count, and a constant hub with a nonconstant two-letter partner again forces a common circumcenter using any three equal-letter contacts. No defect needed repair.

## Reproduction and limitations

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/sphinx_slot_integers.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/sphinx_gap_supports.py --audit
~~~

Both commands completed with assertions. Python 3.12.16 and Z3 4.16.0, no resource limits or random search. A preliminary run using an incremental nonlinear solver exited with a canceled exception. The retained audit uses a fresh solver for each query and repeated the full enumeration successfully. The audit and original script both rely on Z3 for nonlinear decisions, without archived proof traces. The separate implementation checks the stated mathematical conclusions. No claim is made for supports beyond the indicated alphabets and registration counts.
