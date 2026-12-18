# Strictly obtuse equilateral pentagons and heptagons with rational angles cannot tile

18 December 2026. **[Independently reviewed](../reviews/regular-heptagons-independent.md).** No literature priority is asserted.

## Statement

Let P and Q be convex polygons with five and seven genuine sides respectively. Suppose each is equilateral, each interior angle lies strictly between 90° and 180°, and every angle is a rational multiple of π. Then there is no plane tiling by the two shapes. Reflections, arbitrary contacts, omission of a species and unequal side scales are allowed. There is no bound on angle denominators.

The companion [periodic construction](mixed-regular-heptagons.md) gives an actual equilateral tiling when the rationality hypothesis is dropped. It also provides the elementary counting and ordering arguments used below.

## Short rational direction sums

Rotate a side to the positive real axis and divide the edge vectors by their common length on each polygon. Its directed sides are distinct roots of unity summing to zero, in circular order. Their consecutive angular gaps are the exterior turns, all strictly between 0° and 90°.

The following elementary reduction supplies the necessary subset of the short-root classification. For a minimal vanishing sum of at most seven roots, divide by one of its terms and let N be the least common multiple of the resulting orders. We use the cyclotomic degree formula [Q(ζ_n) : Q] = φ(n), for ζ_n = exp(2πi/n). If p² divides N, group the powers of ζ_N by exponent modulo p. Over Q(ζ_(N/p)) the first p powers of ζ_N are linearly independent since the extension degree is p. Every group therefore vanishes separately. By minimality only the group containing 1 is present, contradicting minimality of N. Thus N is squarefree.

For its largest prime p write the sum as

    Σ_(j=0 to p−1) ζ_p^j S_j,

where S_j are sums of (N/p)-th roots. The extension on adjoining ζ_p to Q(ζ_(N/p)) has degree p−1, so the only relation up to scaling is the complete p-term orbit. Hence the S_j are all equal and nonzero. If they were zero then only one group could occur, contradicting the choice of N as above. In particular p ≤ 7.

* For p = 2 or 3 the common coefficients are sums of signs. No group can contain opposite signs and the identical signed multiplicity must be one by minimality. These are antipodal pairs and regular triangles.
* For p = 7 the weight must be seven and all groups are singletons, giving a regular heptagon.
* For p = 5 the weight is 5, 6 or 7. At weight 5 the orbit is regular. In the other cases divide by the common singleton coefficient so every group sums to 1 in sixth roots of unity. A two-term group must be the directions ±60°. A three-term group is impossible. Three real signs summing to 1 include cancellation. Otherwise two nonreal terms must cancel in imaginary part, and their real parts sum to −1, 0 or 1. Adding a real sign gives 1 only when the two terms sum to zero. This also violates minimality. Thus all terms at weight 7 have arguments congruent to 0°, 12° or −12° modulo 72°, up to common rotation. No two differ by 36°.

In particular there is no minimal sum of length four. The proof uses the elementary cyclotomic degree formula only. The earlier [pentagon and hexagon argument](new-angle-equilateral-rational-obstruction.md) gives related classifications via Lam and Leung.

## The pentagon and the required heptagon turn

If the length-five sum is decomposable it consists of a triangle and an antipodal pair. Some 120° triangle gap remains unsplit, violating strict obtuseness. Thus P is regular. By the [window count](mixed-regular-heptagons.md), a tiling would have both species at positive density, only trivalent whole-edge contacts, and PPQ vertices at positive density. In particular Q must have a 144° angle, equivalently a 36° turn. A mixed side forces the two side scales equal.

A minimal sum of weight seven was just seen to lack a 36° gap, including the regular heptagon. A decomposable sum of length seven splits into either a regular pentagon and an antipodal pair, or a triangle and two antipodal pairs. In the former, a gap of 36° could only occur at a midpoint of a 72° gap, but its antipode is then one of the five existing directions. Directions are distinct. This leaves the triangle with two pairs.

## The triangle with two antipodal pairs

Every 120° gap of the triangle must receive a direction. Rotate so the gap receiving two directions runs from 0° to 120°. Write the two arguments in this gap as a < b. Since their antipodes must occupy different other gaps, a < 60° < b. In order the seven turns are

    a, b−a, 120−b, 60+a, 60−a, b−60, 180−b.

Here and below the numbers in angle equations are degrees. The strict bounds give 0 < a < 30 and 90 < b < 120. Consequently a 36° turn requires 60−a = 36 or b−60 = 36. Reflecting if necessary we may take a = 24. We also have b < 114.

If b ≠ 96 there is exactly one 36° turn. By the [unique-corner theorem](mixed-regular-heptagons.md), the other six turns must pair to sums of 108°. Remove the pair 24 and 84, which are mutual complements regardless of which equal copies are paired. Among the remaining four turns

    b−24, 120−b, b−60, 180−b

the turn 120−b added to the other three gives 96, 60 and 300−2b respectively. None is 108 unless b = 96.

## Two adjacent 144° corners

The last possible turn sequence, with indices 0 to 6, is

    24, 72, 24, 84, 36, 36, 84.

Here an angular test at two neighboring tiles finishes the argument. Write a word of side neighbors around a host, reading its sides counterclockwise. The letter P means a regular pentagon. A digit j means that a heptagon meets the host along the heptagon's side j. The turn list above has a reflection fixing corner 1, so a reflected copy can be relabeled in the same counterclockwise order. Equilateral sides make this a metric symmetry. The ordered angles at the host side's start and end, contributed by that neighbor, are

| Letter | P | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|---|
| Start | 108 | 108 | 156 | 96 | 144 | 144 | 96 | 156 |
| End | 108 | 156 | 108 | 156 | 96 | 144 | 144 | 96 |

At each host corner the previous end plus the next start plus the host angle must be 360. Running this rule round the seven heptagon corners gives exactly four words

    P3P1PP6, P30PPP6, 5P2PPP1, 5P2PP0P.

The finite replay below performs this small enumeration. The first P in each word has to see the central Q and both flanking Q copies on three consecutive sides. On the first two words that P sees 405. Indeed the Q across side 1 uses side 3, hence continues along its side 4 against P. The Q across side 6 uses side 6, hence continues along its side 5 against P. On the last two words the analogous triple is 314, using the successor of 2 and the predecessor of 5. All these continuations are forced by trivalence, with the order reversed around the opposite face.

Both triples start and end with 144°. The last two neighbors to complete the P word must start at 108° and end at 108°, with their intermediate angles adding to 252°. From the table the first is P or 0, ending at 108° or 156°. The last is P or 1, starting at 108° or 156°. No two of these values add to 252°. Thus neither triple can be completed, and no copy of Q can occur. This exhausts the cases.

## Finite replay and scope

The [replay](../searches/rational_equilateral_heptagons.py) also checks the short-root step independently within its reduced finite domain. It scans subsets of 30th roots with 1 included, of sizes 5 and 7. These cover every minimal case with largest prime at most 5 by the squarefree reduction. A nontrivial decomposition at these weights must include a zero pair or a triangle, since no minimal weight four exists. The script tests those subsets explicitly. It finds 21 vanishing sums among 23,751 five-element subsets, one minimal, and 182 among 475,020 seven-element subsets, fourteen minimal. No minimal seven-element set contains two terms differing by 36°. This enumeration does not assume that arbitrary nonminimal sums consist of 30th roots. Relative rotations of the vanishing components were handled continuously above.

For the exceptional turns the program enumerates the words on the eight displayed letters for both hosts, rejecting wrong corner sums as soon as the two neighboring letters are assigned. It checks all cyclic windows of the surviving 32 pentagon words against the prescribed triples of all four heptagon words. The [certificate](../certificates/rational-equilateral-heptagons.json) retains the lists. This is a completed deterministic run in the locked Sage environment with exact arithmetic, no solver, seed or timeout.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/rational_equilateral_heptagons.py

An earlier attempted window argument at the double-144° case was discarded. Summing QQQ incidences over Q copies gives three per vertex, so a bound on the number of QQQ vertices cannot be used unchanged for those incidences. The final local test uses no such count. The theorem leaves arbitrary irrational angles outside its scope, including the case of nonregular equilateral pentagons.
