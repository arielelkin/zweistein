# Two angle values cannot force aperiodicity for two pentagons

18 December 2026. The [independent review](../reviews/two-angle-pentagons-final.md) confirmed this synthesis.

Let P and Q be two distinct congruence classes of compact convex pentagons
with nonempty interiors and five genuine corners each. Suppose the union
of their sets of interior angle values has cardinality at most two.
Then either they do not tile the Euclidean plane or together they admit
a doubly periodic tiling. All isometries, partial contacts and omission
of one species are allowed. No restriction on lengths, commensurability
or the field of the coordinates is required.

## Proof by cases

The [angle reduction](two-angle-pentagon-pair-cairo-reduction.md)
uses aperture equations, square-window incidence counts and strictly
obtuse edge forcing. Its contradictions rule out tiling except for the
Cairo word or cases with a periodic singleton obtained by a half-turn
and a centrally symmetric hexagon lattice. Thus it remains to consider
two pentagons with nonadjacent right angles and three 120° angles each.
Label their lengths a,b,c,d,e on successive directions 0°,90°,150°,240°,300°,
choosing representatives independently. The four sides a,b,c,d between
right angles and 120° corners are the arms. Native closure requires
b−c=√3(d−a) and e=√3c+d−2a.

* A repeated arm within either species is covered by the
  [repeated-arm theorem](cairo-repeated.md), using the
  [monohedral test](partial-contact-cairo-monohedral-classification.md)
  before assuming both species occur.
* With four distinct arms per species, [zero or one shared arm](partial-contact-cairo-one-shared-classification.md)
  prevents tiling. For exactly two, the [six-target reduction](partial-contact-cairo-mixed-quotient-six-stratum-reduction.md)
  gives untileability or a periodic alternative outside its residual
  domains. The [ring constructions](cairo-ring.md) supply periodic
  alternatives throughout the six remaining domains. For three or
  four, the [dense classification](cairo-dense.md) is exhaustive.

The computational arguments use the [native switch invariant](partial-contact-cairo-two-t-switch.md)
and [complete arm equality registry](partial-contact-cairo-generic-repeated-pattern-dichotomy.md).
A numerical sample alone never decides the behavior of nearby metrics.
The linear forms use Q(√3) coefficients acting on real parameters.
Event equalities, strict comparison chambers and exact length identities
give the coverage of exceptional as well as generic parameters. All
positive witnesses used for periodic escape are geometric constructions.
Negative results use necessary conditions for arbitrary plane tilings.
The three linked new proofs include their exact replay commands,
certificate files and scope. See the [ring review](../reviews/cairo-rings.md)
and [dense review](../reviews/cairo-dense.md).

This proves the implication for the stated pair class only. It allows
nonperiodic tilings to coexist with periodic ones. It does not cover
three or more angle values or a polygon with a different side count.
