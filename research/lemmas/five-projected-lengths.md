# A torus from five lengths independent modulo the other species

18 December 2026. **Draft for independent hostile review.** Analytic
argument. The extraction of complete fillings and the last bank gluings
especially require independent checking. No plane example or numerical
search is used.

## Claim

Suppose a plane tiling by A,B has positive upper quadratic count of B.
Use genuine convex polygons and allow arbitrary hands and contacts. Modulo
the rational span of all lengths of A, suppose the B lengths span a space
of dimension five. Then there is a doubly periodic tiling using two B
copies in a period cell. In particular a pair needing both types at joint
rank eight with one species of rank three cannot force aperiodicity.
The positive count in that application follows from
[compactness](block-sign-variation.md#removing-the-length-span-of-one-species).

Call B slots with nonzero projected lengths active. Let s be their count.
The argument will force s=5 or 6 and an antiparallel pair among these
slots. We never geometrically shrink a tile. A gap on B is the entire
boundary portion between consecutive active slots, including the native
corners. Its turn is the positive total exterior angle on that portion.

## Saturating the plane count

Use the graph and notation t,m,e,h,f of [block sign variation](block-sign-variation.md),
on squares of side R with t at least a positive multiple of R². Thus
e=st. Choose five independent active slots. Take five quotient functionals,
one for each basis gap, with the signs alternating around the five slots
except that they agree across that gap. Avoid zero on all active slots
by generic choices in the open sign cones. Each functional has exactly
four changes around B by that reference. In particular each individual B
gap is unchanged for at least one of the five functionals, since on the
basis arc with prescribed equal signs all intervening signs have to agree.

For each functional take the excess of unchanged gaps on each boundary
walk above 2−Δ/π, with Δ the turn sum there. Also take the excess of
changes at each nonexceptional block over two. These nonnegative integer
excesses together with 4h sum to O(R) by the same count, since every B
has exactly four changes and there are O(R) exceptional blocks. Thus
all but O(R) walks have zero excess for all five. Each such regular walk
has Δ=π and one unchanged gap per functional, since it has some unchanged
tile gap and Δ/π is a positive integer. No B gap index repeats in a
regular walk. There are O(R) tile incidences on the other walks as the
sum of Δ/π there is O(R), and every tile gap has a fixed positive turn.

It follows that f=2t+O(R) and m=(s−3)t+O(R). Since nonexceptional
blocks have degree at least two, 2m≤st+O(R), hence s≤6. When s=6,
all except O(R) incidences are at nonexceptional degree-two blocks
by summing degree minus two.

## Retaining actual fillings

Here is how to use bounded walks as pieces of the original tiling.
Use the embedded graph before contracting the intervals of selected
side points. A block rotation runs along one bank and back along the
other, so at most two of its gaps pass around an end of the selected
interval. Discard walks using such a gap of any exceptional block.
This costs O(R) more regular walks. Discard the outer walk per component
and any bounded walks enclosing another graph component in their face.
The latter cost at most h since each nested component has one immediate
parent face. Thus we may use the remaining bounded complementary regions
with a single boundary walk, read with multiplicities. Discard also those
containing an unselected B interior. Such a tile has its connected open
interior entirely off the graph, and its centroid would be in the
D enlargement of the square but outside the square, costing O(R) by
packing. Each regular walk has at most five B gaps.

A remaining face has the following finite records.

* It contains whole A interiors and sectors of the selected B interiors
  between consecutive spokes. Each such sector supplies the entire
  corresponding B gap. No other tile interiors occur. Indeed an open
  sector is connected and meets the face along its bounding spokes.
* On a straight block with no selected side, the open block misses the
  drawing, hence is wholly in one complementary region. If used in a
  bounded region it is finite and both whole bank lists are retained.
* At a block with selected sides, each gap of the block rotation on
  the walk supplies a record. Between successive selected sides on one
  bank take the intervening list of whole inactive sides, possibly empty.
  Call this a near join. At a turn around a finite end to the other bank
  take both inactive tails up to that end. Call this an opposite join.
  If only one bank has active sides, the remaining gap around both ends
  takes the two tails and the entire opposite bank. Call this a far join.
  These descriptions follow by following the boundary of a thin
  neighborhood of the selected interval. On its own bank the interior
  of each inactive side is adjacent to the indicated face, even where
  the opposite bank is cut differently. At an end the two bank tails
  belong to the same face since the selected interval stops strictly
  inside the block. The discarded exceptional gaps require no records.

Every native corner belongs to its own sector or whole tile. Full stars
remain complete in their face, since no graph line passes through one.
At a T the native fan remains complete in its face, since the only
possible cut through it follows its straight line and no spoke ends at
a vertex. Thus every end identification and every bank breakpoint fan
is retained, with incident active side ends treated as indexed stubs.

We can consequently take copies of such records, assigning each B gap
to the corresponding gap on a new B tile, once per gap of each new tile.
To finish it suffices to assemble the block joins with their specified
active sides into two opposing banks of equal physical total length per
block. Use the actual boundary directions, so successive sides on one
bank follow the same boundary traversal direction and opposite banks
traverse oppositely. Every whole native side is then used once. Glue
each bank pair by arclength aligning its ends, keeping the other whole
block records as well. This works even if a side pairs within one face
of the quotient. As in the [bank deformation argument](bank-length-deformation.md#rebuilding-the-surface),
end identifications give the retained cycles of full stars and paths
of half-fans. Each half-fan faces a straight sector or a second half-fan
in the new interval. Thus all links are circles of angle 2π. The
finite orientable flat surface has a plane universal cover on each
component, with a lattice of translations as deck group. In the
constructions below the two B copies are connected by a block on a
common slot. Every other tile in the selected records is connected
to them, as can also be seen by paths inside the retained regions.

## Five active sides

Label the slots by a five-cycle. Each tile gap accounts for the unique
unchanged index corresponding to that edge of the cycle. Across a block
join from slot i to slot j the unchanged indices form the even path from
i to j for opposite banks, or the odd path for the same bank. This
includes the empty path and full circuit for i=j. Indeed signs differ
along an even path exactly for its own indices, and agree along an odd
path exactly for its own indices. Bank multiplication toggles the
comparison across opposite banks.

Thus a regular walk concatenates these paths and its tile edges into
one circuit around the five-cycle, using every edge exactly once. All
B sectors there have the same hand, which we can take direct by
reflecting the whole record. There are at least two tile gaps, since
a tile cannot have two sides on one block. Every tile gap turn is
strictly below π because each occurs t times, hence in some regular
walk with at least two gaps. There cannot be four or five tile gaps
on a regular walk since their turns must sum to π and the full cycle
has turn 2π. We next show that almost all three-gap walks have all three joins opposite.
Indeed the two unused edges are either a single even path or two odd
paths. In the latter case the two odd joins are on the same bank.

To bound the latter possibility, observe the following. With five independent projected labels,
every nonexceptional block has the same active multiset on its two
banks. Its total same-bank joins are degree minus two. Exceptional
blocks also have at most two end gaps each, so throughout the graph
the total same-bank joins equal e−2m+O(R)=t+O(R). There are
t+O(R) two-gap walks and t+O(R) three-gap walks by counting walks
and incidences. Each two-gap walk needs one same-bank join by parity.
Hence at most O(R) three-gap walks have any same-bank joins. Discard
these. The remaining triples are consecutive since the missing two
edges form one even path.

There is an occurring two-gap filling and an occurring three-gap
filling with complementary gap sets. To see this, index the pairs of
gap indices whose turns sum to π. Two such pairs cannot be disjoint,
by the total 2π and the positive fifth turn. Their unsigned incidence
columns are independent since pairwise intersecting edges form a star
or a triangle. Count each pair among retained two-gap walks and also
as the missing pair among retained three-gap walks. The two count
vectors differ by O(R) in every entry, since their incidence sums
differ by O(R) at each index, using t+O(R) triples and t+O(R)
occurrences of each gap. Some pair therefore occurs both ways.

Write the active cycle as x,p,y,q,z so that the pair consists of xp,py.
The two-gap filling joins p to p across banks and y to x along a bank
(a near join, since independence forbids an empty active bank on a
nonexceptional block). The triple yq,qz,zx joins q to q, z to z and
x to y across banks. The turns from x to y sum to π.

Take two copies of each filling. In the pair use B indices i,1−i
respectively and in the triple use i,1−i,i respectively for i=0,1.
For each of p,q,z make a block with that slot on each B copy.
The two opposite joins come from identical copies of the same filling,
so their inactive tails interchange banks and the totals agree.
Make one remaining block with one bank traversing x on B0, the near
list, y on B1, and the other traversing x on B1, the identical list,
y on B0 in its own boundary direction. The two opposite x,y joins of
the triples cap these ends, one on each B index. Again the totals
agree, since each bank has the same list with the same two tail roles.
This gives the claimed assembly.

## Six active sides

Discard regular walks using any block except a nonexceptional degree-two
block, again O(R) walks. Such a block pairs equal projected slots across
banks or negative projected slots on the same bank. There is only one
independent relation on the six projections, so there is at most one
pair of distinct slots X,Y admitting such a pairing. If absent every
walk closes on the original six-cycle without repeated edges, impossible
since its total turn is 2π. If present identify X and Y in this cycle.
Every retained walk is a closed trail of distinct gap edges in the
resulting two cycles with one common vertex. It must traverse exactly
one cycle since both together have turn 2π. Both cycles occur and each
has at least two edges. Each is a consecutive arc of the original slots,
all its sectors of one hand. Its internal joins pair identical slots
across banks. Its closing join pairs X and Y. Both arcs have turn π.

Choose a degree-two X,Y block with both incident walks retained, possible
since all but O(R) incidences qualify and each B supplies X. The two
walks use complementary arcs, since at a given X incidence its two sides
are the two distinct gaps adjacent to X. Their hands agree because
both use that same occurrence. Reflect together if necessary. Keep this
pair of fillings, including the original two records on the X,Y block.

Write the first arc from X to Y with k gaps and the other from Y to X
with 6−k gaps. Take two copies of this pair. For each i=0,1 assign
the first arc alternating B indices starting with i. Start the second
arc with the last index of the first and alternate, so its last index
is i. Thus the two X stubs use the same B index, and likewise for Y.
For each internal slot join the two B copies across a block on that
slot. The opposite joins from duplicate fillings again interchange the
two inactive tails. For each pair of arcs restore the exact original
X,Y block using its two records, with the indicated X,Y slots. This
works also for a near and a far join on the same bank, since the far
record includes the full opposite bank. This completes the construction.

## Scope and status

The proposed implication includes arbitrary skipped sides and unbounded
blocks in the source tiling. It provides no decision for projected ranks
at most four on both sides. No independence before projection beyond the
stated quotient condition is used. No priority claim. Review should check
in particular the finite-face extraction in the presence of nested
components and the corner link records upon rejoining.
