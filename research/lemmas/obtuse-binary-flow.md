# Contact separation in the binary pentagon and heptagon

18 December 2026. **Internal proof awaiting review.** Let P and Q be convex pentagon and heptagon with interior angles strictly between 90° and 180°, using two lengths 0 and 1 (labels only). Both hands and all contacts allowed. Use the [binary index](obtuse-binary-axis.md). The [formal contact theorem](obtuse-formal-contact.md) and its [review](../reviews/obtuse-formal-contact.md) are prerequisites.

## Eight changes and just one kind of homogeneous corner

**If the pair tiles, it admits a lattice tiling on at most sixteen face orbits** in each of the following three rows.

| Row | P | Q |
|---|---|---|
| 22 | 00101 | 0001001 |
| 34 | 00101 | 0000101 |
| 35 | 00001 | 0010101 |

Each row has eight corners between different labels and four between two 0 sides per pair. Whole edges and trivalence follow from strict obtuseness. Use simultaneous subsequential frequencies in growing squares per P, fixing native indexings. Each corner has frequency one, since P and Q counts agree up to boundary error. Indeed angle excesses above 90° sum to 90° per vertex and to 90° and 270° per tile respectively, while corner counts give three incidences per vertex. Errors are linear in the square width by bounded diameters and positive tile areas. Thus vertex frequency is four. Each vertex has zero or two changes by cyclic parity, so all positive stars have exactly two.

At such a star each 0 ray lies between a change and the homogeneous sector. Hence on each positive 0 seam the two native sides' numbers of homogeneous endpoints sum to two. Both endpoints obey the star condition since zero-frequency endpoint stars can support only zero-frequency seams. The 0 sides with one homogeneous endpoint therefore never meet those with zero or two in positive support. Both groups occur in each row (a double or longer run supplies an end, a run of four supplies an interior). Prototype symmetries preserve this partition. Apply the formal contact theorem. This proof uses no solver.

## Row 16 by exact linear arithmetic

**If the pair tiles, it admits a lattice tiling on at most sixteen face orbits** also for P=00001, Q=0111111. Assume there is no such lattice tiling. The contact theorem forces the positive seam graph augmented with actual symmetry edges to be connected within each length. The following finite model gives a contradiction. It neither requires a choice of quotient nor uses the quotient block loop, empty on row 16.

Use global corner indices 0 through 11, first P then Q. A side starts at its native corner with that index and ends at the next index on the same polygon. Each angle variable x is its excess over 90° in units of 90°, strictly in (0,1), with sums one and three. Use the [pentagon axis inequality](obtuse-binary-axis.md). Here the reflection of the word fixes corner 2. In order beginning there, write the five excesses as a,b,c,e,f. Choose the native traversal of P so either f=b and c=e, or 0<f−b<c−e. This choice uses only the word symmetry and still permits both hands.

Generate all triples of sectors (j,h) in cyclic order with corner j and bit h. The ray from this sector to the next sector is on native side j if h=1, and on the preceding side otherwise. The ray to the preceding sector uses the flipped bit. Quotient by cyclic permutation and reversal together with flipping all bits, preserving the unordered pair of incident corner and bit records for each ray. Require length matches at the three rays. Omit triples of three distinct P corners since their excess sum is less than one. This leaves 322 signed stars.

* Assign nonnegative real frequencies per P. Each native corner has total incidence one, with multiplicity. A positive star requires that its three x entries sum to one.
* Count each ray by its unordered pair of sector records, both bits now pointing along the ray. Reverse both records to obtain the opposite endpoint, taking (j,1) to (next(j),0) and its inverse. Each pair frequency must equal its reverse frequency by counting both ends of seams. This counts multiplicities including repeated sectors, irrespective of how a star was canonically reflected.
* Join native sides by positive ray counts, or by prototype dihedral actions preserving lengths and all corresponding angles. These actions include every genuine symmetry. For each label root the graph at the first side with that label. Require every other side to have some neighbor of strictly smaller real distance. Graph distances supply such values for any connected graph. Conversely strict descent in a finite graph forces a path to the root.

These constraints are necessary by the preceding limiting argument. The [script](../searches/obtuse_binary_flow.py) gives UNSAT with exact QF_LRA in Z3 4.16.0. This step relies on the solver without an independent proof trace. The following replays the row alone with no resource limit, one process, default seed and assertions enabled in the locked environment.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_binary_flow.py 16 0

## Row 53 with verified quotient blocks

**If the pair tiles, it admits a lattice tiling on at most sixteen face orbits** also for P=00000, Q=0001111. Assume otherwise. Use the same frequency proof as for 16 with the following changes.

1. For regular P the [regular theorem](regular-multiple.md) already supplies a lattice alternative. For nonregular P, use the [equilateral order](obtuse-three-completion.md) to index the excesses in native order as (a,d,c,b,e) with a<e, either a=b and d=c or 0<b−a<d−c, and either e=d and c=b or 0<e−d<c−b.
2. There are 460 signed stars. For each of the 24 formal oriented gluing codes on this row in the [axis records](../certificates/obtuse-binary-axis.jsonl) require at least one of its vertex triples to fail the excess sum. The prior search need not have been exhaustive. These codes have 22 four-face and two eight-face quotients. The checker verifies the signs specifying traversal of equal numbers of P then Q faces from native corner zero, and reads the base64 bytes as zero-based mates of the concatenated sides. It checks matching labels, a fixed-point-free involution, connectedness and trivalent links by crossing each seam then advancing one side. Because seams reverse boundary traversal, the result is an oriented compact surface with those vertex cycles. If every triple sums correctly the surface is flat everywhere and develops on its universal cover to a lattice tiling by the [flat quotient argument](obtuse-three.md). Thus these blocks are necessary.

The exact solver returns UNSAT. Same environment and trust boundary as for 16.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_binary_flow.py 53 0

## Rows 13 and 14

**If the pair tiles, it admits a lattice tiling on at most sixteen face orbits** also for P=00001 and either Q=0101111 (13) or Q=0110111 (14). Use precisely the row 16 axes, angle constraints, frequency and connectivity argument with the indicated words. The resulting signed stars number 278 in each case. As in row 53 additionally block all checked axis codes of the corresponding row. There are three four-face codes in 13 and two six-face codes in 14. The solver gives UNSAT for both in the corrected pass below.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_binary_flow.py 13 0
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_binary_flow.py 14 0

## Correction to the exploratory pass

The [superseded prefix](../certificates/obtuse-binary-flow.jsonl) and [superseded tail](../certificates/obtuse-binary-flow-tail.txt) used the angle inequality at the wrong vertex for nonconstant P. Discard the original solver results. The old code used v as the fixed vertex of the map j ↦ v−j mod 5. The corrected code finds the fixed point 3v mod 5 (since twice it equals v mod 5) and checks that the permutation fixes it. In particular P=00001 uses v=4 and fixed vertex 2. The uncapped row 16 call returns UNSAT with the correction. Row 53 uses no such inequality. The three eight-change hand proofs are independent of all solver results. The same issue was corrected in the experimental eight-change projection before any use. Earlier individual probes and an attempted continuation of the old prefix, manually interrupted at 62 with larger indices potentially in flight, are discarded.

## Corrected exploratory pass

The same model ran on the 57 outstanding rows 7–69 except 33,36,40,41,51,55. In each case use the axis convention for nonconstant P and the nonregular equilateral convention for constant P. Omit stars without changes when there are eight change corners. Block all axis quotients of the same words, including any larger codes (so the general pilot tests absence of *all* periodic alternatives). The only UNSAT rows were 13,14,16,22,34,35,53. On those rows no quotient larger than sixteen is used. SAT occurred on 23 rows and 27 ended unknown at the resource limit. SAT means that abstract frequencies pass the tests, with neither polygon closure nor local crowns imposed. No new realized tiling or priority claim follows.

[Rows below 62](../certificates/obtuse-binary-flow-fixed.jsonl) store fresh-process console outputs, including SAT x entries and lists of positive (signed triple, frequency) entries. Use the same locked environment, assertions enabled, no explicit seed or wall-clock limit, Z3 resource limit 1,500,000 per row. Three workers, one process per solver. The [replacement pass](../searches/obtuse_binary_flow_tail.py) for 62–69 uses the same limit and arithmetic engine 2, one process at a time. All eight [tail results](../certificates/obtuse-binary-flow-tail-fixed.txt) were unknown. The last number after solver status records a resource counter including setup. Replay from the repository root.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_binary_flow.py
    mise exec -- conda run --no-capture-output -n arisearch bash -c 'for i in {62..69}; do python research/searches/obtuse_binary_flow_tail.py "$i"; done | diff - research/certificates/obtuse-binary-flow-tail-fixed.txt'

The first command compares to saved records. Its generation mode appends missing records with --write. For proof purposes the four standalone uncapped calls suffice alongside the three manual proofs and prerequisite results. A separate [projected pass](obtuse-binary-eight.md) tests nine surviving rows.
