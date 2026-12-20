# A periodic alternative using only observed triangle stars

19 December 2026. [Independent review](../reviews/triangle-right.md) passed.

Use congruent nondegenerate triangles with indexed sides 0,1,2.
Require whole matches with the same side index. Both hands are
available. A word at a vertex lists the side indices on its rays,
up to cyclic shift and reversal. In any such plane tiling there
exists a doubly periodic triangle tiling with these matches using
only words occurring in the given tiling.

The triangle may be isosceles or equilateral. Indexing matters
even then. Equivalently, if some list of allowed words admits a
tiling, that list admits a periodic tiling. A single observed
word suffices as permission to use both of its reading directions.

## Angle restriction

Measure angles in units of π and number each by its opposite side.
At each vertex of degree d, the number of occurrences of angle i
is d minus twice the number of rays labeled i. This follows by
counting both sectors adjacent to each such ray. These three angle
counts have common parity.

If the triangle has no right angle, d is at least six. Degree three
would use all three angles once. Degree four uses four of one
angle or two each of two, forcing a right or zero angle. Degree five
uses one of each plus two of one, again requiring a right angle.
The mean degree is six up to vanishing boundary errors, by counting
corners and angles in growing squares. Indeed for T triangles the
vertex count is T/2 and the degree sum is 3T, up to perimeter error.
The excess above six therefore vanishes in density. Take arbitrarily
large disks without exceptions and a placement limit, using compactness
and finite local branching of the indexed whole matches. Every
vertex now has degree six, and every word occurred originally.

Replacing the triangles by equilateral triangles with the same
indexed sides gives the regular triangular lattice. In detail the
glued surface is homeomorphic to the plane by facewise maps and
is flat and complete. Completeness follows also from the uniform
bilipschitz bound for the affine maps of the original triangles.
Development gives the ordinary equilateral tessellation. Apply
[the three-color result](rainbow.md) to its edge labels. A periodic
colored pattern using only the allowed words gives a compact
oriented gluing after quotienting by periods. Replace each triangle
by the original model, using the hand prescribed by its labels.
All observed words have the correct angle sums. Thus the quotient
is flat and universal development gives a doubly periodic tiling.

## Right triangles

Label the angles a, 1/2−a, 1/2 in order, where 0<a≤1/4.
Write x,y,h for their counts. If x<y, then

    4−h−x = (1−2a)(y−x).

The left side is a positive even integer. If it is two, the
positive even difference y−x is greater than two and at most
four, so a=1/4. If it is four, that difference is six or eight,
so a is 1/6 or 1/4. Outside those two angles we have x≥y at every
vertex. Equal total counts of both acute indices up to perimeter
error give a limit with x=y everywhere, by the same clean-disk
argument. There x=y=4−h and d=8−h.

Use the following three finite domains of possible words, with
no identical consecutive entries including the wrap.

    restriction              words   maximal lists avoiding all maps
    x=y=4−h                    10                 2
    a=1/6                      15                 5
    a=1/4                      18                 8

For the first domain take degrees four to eight. For each of the
others enumerate all words of total angle two, charging the angle
of the missing label at each transition. Start with the smallest
letter present and stop a branch once the total reaches two.
Positive minimum angles imply degree at most twelve and eight
respectively. Keep the lexicographically least cyclic reading
among both directions.

## Finite coverage

The [35 maps](../certificates/triangle-right.json) are pairs of
lists. The first is a concatenation of triples, the positively
traversed edge labels of the faces. The second pairs their edges
by zero-based index. Check each label triple, the fixed-point-free
involution, and equality of paired labels. Glue reversing the
oriented traversal. Iterating mate then next edge gives the cycles
of outgoing labels at each vertex. If every resulting word belongs
to the allowed list, then each component is flat by the angle
equations of those words. As before, its universal cover gives
a periodic solution.

To check all lists simultaneously, start with the whole domain.
For each map, replace every surviving list containing all its
required words by each choice of removing one such word. Delete
proper subsets of other surviving lists. Inductively every list
avoiding all maps examined is contained in some surviving list.
The numbers of maximal survivors are in the table.

Each maximal survivor fails a local test. Give a central triangle
the positive label order 0,1,2 by reflecting the local picture if
needed. At its corner from i−1 to i, choose an allowed cyclic word
p starting with i−1,i. Indices of labels are cyclic modulo three.
For the next corner take q starting i,i+1. The other triangle on
side i has its two other sides given by the third letter of p
and the last letter of q, so these must differ.

Give side i the unordered pair of words at its ends, each starting
at i and reading **into the other triangle first**. These are p
shifted left once, and q reversed while retaining its initial i.
Viewed across side i the other triangle must supply the pair with
both readings reversed about their initial letters. Enumerate these
side records for all choices at the three corners. Delete any record
of a triangle lacking an available opposite record on any side,
repeating to stability. Every occurring triangle must survive by
induction, since its actual three neighbors witness the tests.
For all maximal lists the surviving domain is empty. This proves
coverage without assuming that any finite open patch extends.

## Replay

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/triangle_right.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/rainbow.py

The [right-triangle verifier](../searches/triangle_right.py) uses
finite sets, permutations and exact rational arithmetic in the pinned
Python environment. No seed or timeout. All checks completed.
Discovery first tried lists with balanced angular counts, then
grew finite gluings across unpaired sides, requiring each partial
link to be a subword of an allowed word. Remaining lists were
searched with the side records above. The proof uses only the
verified maps and coverage, so the discovery budgets, unsuccessful
branches and preliminary searches are discarded. No claim is made
about finding prescribed frequencies or a geometric example beyond
the given hypotheses.
