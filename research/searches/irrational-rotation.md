# Can branching whole-edge contacts force irrational rotation?

18 December 2026. **Computational evidence.** The stated two-hexagon
search is complete. Internal check only. No classification of all
hexagon pairs or aperiodicity claim follows.

## Design

A trivalent edge-to-edge tiling can change orientation on crossing
an equal-length seam. The chosen native rays are quarter turns of
(5,0), (3,4), (3,−4). All have length 5 and direction
i^j z^h for z=(3+4i)/5, h=0,1,−1 respectively. The exponent is
unique since z has infinite order, as shown in the [periodic escape](irrational-period.md).
In a connected tiling with an initial tile normalized to its native
frame, each tile's rotation is also of this form with integer exponent,
using a reflected native template for the opposite hand. An unbounded
set of exponents rules out any torus, even a huge one.

For two hexagons the [defect-free limit](../lemmas/hexagon-limit-and-periodicity.md)
allows a search for this construction among trivalent whole-edge
tilings. Any unrestricted plane tiling implies existence of at least
one such tiling. The limit need not preserve its original translation
symmetries. Conversely any torus of hexagons is defect-free by periodic
repetition and the boundary order estimate of that lemma. The proposed
mechanism was to enforce movement to larger exponents from every
tile, allowing choices of path to avoid the bounded orbit of a repeated
fixed rotation. The [conditional drift bound](../lemmas/logarithmic-orientation.md)
is independent of the enumeration.

## Finite domain and early gates

[Generator](irrational_hexagons.py) and [record](../certificates/irrational-hexagons.json).
Take all six distinct rays in circular order from these twelve, with
successive gaps below π, and multipliers in 1 through 6 independently.
Match the first and last three vector sums to obtain closure. Congruence
uses complete squared distance words under cyclic shifts and both hands.
There is no rescaling reduction. Of 1,903 shapes, 900 are centrally
symmetric. Another 260 pass the singleton vertex-support screen below
and are set aside as higher risk of a periodic omission, with no
positive tiling assertion. This leaves 743 shapes, hence 275,653
unordered pairs. This pruning is part of the domain.

Represent a corner by its hand, shape and native index in a
counterclockwise template. A triple (a,b,c) in positive sector order
needs the incoming length of a equal to the outgoing length of b
and likewise cyclically. The two-angle product on integral
(dot, determinant) representatives must have negative imaginary
part, and its conjugate must have the direction of the third corner.
Strict convexity makes this equivalent to total angle 2π.
Across a shared side, an ordered incidence (a,b) needs a triple
containing (next(b),previous(a)) at the other end. Delete unsupported
triples to stability. Require every indexed corner to occur. Reflecting
the entire tiling accounts for both hands and each of the selected
shapes fails the singleton test alone. Thus the 275,257 failed pairs
cannot support the desired trivalent tiling. All pruning is necessary,
not sufficient.

On crossing from a to b, matching incoming to outgoing, the height
increment equals h(in a)−h(out b), negating native heights under
reflection. Test on the graph of four shape/hand states whether every
increment equals a difference of vertex potentials. In the 385
consistent cases every trivalent tiling has finite orientations, since
the increments telescope on each path. The other eleven have a cycle
with nonzero weight on the formal graph. A graph walk need not be
geometrically possible.

## Neighbor consistency

[Refinement](irrational_transport.py) and [record](../certificates/irrational-transport.json).
Around a root tile enumerate the six cyclic corner triples, agreeing on
the actual opposite side at both ends of each root edge. In (a,b,c),
b is the opposite edge index on the preceding root side and previous(c)
on the next side is the opposite edge index there. Here each triple
is iterated by position, including repeated labels. An initial
dictionary keyed by corner conflated repeated labels and was replaced
before the retained run. The corrected rotor-1487-1776 count is 48.
Repeat deletion of triples missing a ring for a participating
shape/hand. Such formal rings need not pack.

Use each ring as a state carrying six opposite edge indices. If the
root list is t and its edge i meets d=t[i], the neighbor's list at d
must point back to the root side i, with the two flanking entries
at d−1 and d+1 equal respectively to next(t[i+1]) and previous(t[i−1]).
This follows by reading the two trivalent vertices on the shared side
in reverse. Delete states lacking support on an edge, then delete
arcs lacking a common third neighboring state at either end or
pointing to a state missing a side. Iterate until stable. Recompute
the potential test on this graph. Eight of the eleven now have
conservative increments, so no orientation growth is possible even
in the larger graph of formal rings.

The three remaining 208-state graphs admit nonzero closed walk sums.
An additional height test starts each state at zero, increasing its
bound to the largest over sides of the smallest neighbor bound plus
the height increment, retaining old bounds. This lower bounds the
greatest height gain within the current radius. All stabilize with
minimum zero before twice the number of states. This provides no
forced ascent. The [four-face cells](irrational-period.md) settle
the three survivors positively for periodicity. The quotient search
targets precisely these cases, without classifying the conservative
ones by periodicity or existence. No negative period test is used.

The branch stops at this geometry. The key distinction is between a
formal nonzero cycle, a geometrically realizable growing walk, and
its compulsory occurrence in every tiling. A new search could include
z² rays so adjacent rings have a second way to change the exponent,
retaining only metrics that fail the first-order deformation test.

## Replay

Locked Python 3.12.16 with Sage 10.9. Integer arithmetic, no random
seed, time limit or solver. Run from the repository root in order.
Generator IDs count from zero, including removed shapes.

```sh
mise exec -- conda run --no-capture-output -n arisearch python -m research.searches.irrational_hexagons 6 /tmp/rotor.json
mise exec -- conda run --no-capture-output -n arisearch cmp /tmp/rotor.json research/certificates/irrational-hexagons.json
mise exec -- conda run --no-capture-output -n arisearch python -m research.searches.irrational_transport /tmp/rotor-transport.json
mise exec -- conda run --no-capture-output -n arisearch cmp /tmp/rotor-transport.json research/certificates/irrational-transport.json
```

No external result beyond the linked repository lemmas is needed for
the finite search. No priority claim.
