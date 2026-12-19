# Completing the 61-slot reduction for case 5

18 December 2026. The [independent review](../reviews/three-angle-case-five-complete.md) confirmed the 61-slot reduction.
Under the [case 5 hypotheses](three-angle-case-five.md), including
arbitrary partial contacts and both hands, a signature of equalities
between sums of at most 61 slots on each side determines plane tilability
and the existence of a tiling with a nonzero translation, for **all**
positive metrics. Thus only finitely many algebraic samples are needed.
This does not decide the samples. No novelty or plane tiling claim.

Use angles 0,1,2 meaning 72°,108°,144°. The P word is 00212 with
sides A,L,C,D,l from its first corner. Q has all angles 1 and sides
x,y,z,v,u cyclically. The only straight fan is 01. Use the straight
blocks of the [deformation theorem](bank-length-deformation.md).
A used Q side is flanked on its bank by two internal A sides.
At each flank the P leg h (L or l) transverse to the bank meets a
side q of this same Q along one ray, starting together. The far end
of h is 2 and therefore simultaneous. By the
[transverse calculation](three-angle-case-five.md), the opposite
list on h is one of

    q, q g, q A, q A w

where g is the other indexed leg and w any Q side. In particular,
h<2A and |h−g|<A. We use also the calculation there that a base A
presenting a leg of length equal to either body side forces both
leg lengths below A. Indeed the proof that a terminal body cannot
follow A only uses that equality to obtain the strict bound.

## Two paths on one Q

From each end of a used side travel around Q away from that side.
In either list involving A, the far end of q lies inside h and the
next Q side starts against the leg of that A at the resulting straight
fan. Continue with this new leg and the same direction. At each step
the leg covers the **entire** Q side in question, beginning at its
initial endpoint. There are two ways to stop.

* In a direct stop q=h, angles 1 and 2 at the far end force a full
  211 star with exactly one further 1.
* In a split stop h=q+g, the far end of q is interior to h. The
  next Q side starts against the base A of the P providing g, at
  the resulting 01 fan.

Neither path can reach the original used side. That side has both
ends interior to sides on the opposite bank, so cannot start together
with a covering leg. The paths cannot cover the same slot. A leg
covering it from each end would have to be the very same side by
disjoint interiors, starting at 0 at both ends. Nor can the paths
cover adjacent slots at their last steps. Two direct stops there
would require angles 211 to include a second 2. A split stop already
puts A against the adjacent slot, precluding a covering leg there.
Thus both paths terminate, using two or three of the four other
slots in total. The gap consists of one or two consecutive sides.

If a split stop occurs, at least one gap side is at least A. To see
this, start at that stop and call the first gap side p. If p<A, its
far end lies inside the base and the next Q side starts against
either a base or a leg of a new P having angle 0 at this join. This
rules out a one-side gap, since the far end at the other stop must
be either a full star or a straight fan on a different line. With
a two-side gap, call the second gap side r. It cannot start against
a leg. Such a leg would cover all of r, ending there at 2 or
extending beyond. At the opposite stop the required neighbor across
r has corner 1 at a direct stop or a base starting at 0 at a split
stop. Thus r starts against a base, and r≥A by the same endpoint
argument.

## An extra equation at a split stop

At the end of h=q+g there are two 2 corners, leaving a single 0.
The leg k from this 0 opposes one of the body sides c incident to
those corners. Both k and the opposite list begin there and the 2
at the end of k requires simultaneous termination. If c ends first,
then at its 1 the next slot is a base A or a leg. A base would
present a leg against the other body side of the P providing c.
These two transverse sides both end in 2, forcing equality, hence
both leg lengths below A as above, impossible with k>A. A leg is
terminal and shorter than k, hence the other indexed leg m.
This gives

    k=c   or   k=c+m with C+D−c ≥ A.

Indeed at the internal join of c and m, the other body side
opposes a base A. It ends in 2, so cannot be shorter than A.
The calculation never treats a body side as having two forced ends.

## Exact search

As in [case 6](three-angle-case-six-complete.md), call an occurrence
mixed when its two flanks present different leg indices. Keep all
mixed occurrences, and keep pure ones only when both pure types occur
somewhere. Suppose two kept occurrences have different numerical Q
lengths. By the dihedral symmetries of the indexed Q word take the
first index to be 0 and the second j=1 or 2. Reflect P to make the
first decreasing flank use L. The four leg bits, decreasing then
increasing at each index, cannot be all zero. If exactly one occurrence
is pure, require another pure occurrence of opposite type at any
index. This covers every pair and leaves seven bit patterns per j.

The [script](../searches/three_angle_five_cones.py) uses the positive
square root of 5 in Sage. Writing T=(1+√5)/2, b=T−1, projection of
the side headings in the case 5 proof and of Q about y gives

    T(C+D)=2A−b(L+l),   D−C=T(L−l),
    v=u+T(x−z),         2y=T(u+v)−b(x+z).

The six free lengths A,L,l,x,z,u are normalized to sum one.
Start with nonnegative lengths and enumerate vertices by all choices
of five active slot constraints. Further equations cut the polytope
exactly by the vertex and edge method of case 6. The minimal face
containing two vertices is defined by their common active slot zeros,
so a third vertex there excludes an edge. Reject empty sections or
a slot identically zero. Averaging vertices gives strict positivity
otherwise. A linear form can be nonnegative somewhere on the strictly
positive section precisely when positive at some vertex or identically
zero. Indeed a nonzero form nonpositive throughout can vanish only on
a proper face, requiring a zero slot. Test each weak inequality
separately, which can retain extra metrics.

Function propagate tries each of the four lists, either leg on
continuation, and a shared budget of three steps for the two paths.
Function event records every split gap in order from a split stop
and remembers whether both stops split. For decreasing path length
3−t and increasing length t−e from index i, the gap runs down from
i+t+1 through i+t+1−e modulo five. Impose one extra body equation
if any split was recorded, check the gap bounds, and drop sections
forcing the two selected lengths equal. Only j=2 and bits 0110
survive. The four resulting cones of dimension two (before
normalization) each have one split gap, two sides p,r from split
to direct stop, and satisfy

    p=L,   l<L<A,   r<2A.

These are checked on each whole positive section, retaining the
actual gap indices from the enumeration.

## Final contacts

As proved above, p<A means r starts opposite a new base and
r≥A. At its far end the direct stop forces simultaneous termination
with a 1 opposite r. Thus r=A or r=A+a for a Q or body slot a.
Indeed after A a side starting at 1 is needed. A body ends at 2.
After a Q slot only a leg or another A could follow, excluded by
the final 1 and r<2A. Allowing a body or r=A as extra possibilities
is harmless. The cut leaves eight normalized points.

At the join after p the new base opposing r presents a leg k along
the extension of p, against the rest of the original base.
The end of k requires simultaneity, hence k≥A−p. Any excess
k+p−A is below A. It must start with a side at 1, so a Q or body
side, and can continue only with a terminal leg shorter than k,
necessarily l. Therefore

    k+L−A = a+g,    a in {0,C,D,x,y,z,v,u},   g in {0,l}.

No point survives these choices. This contradicts the two different
kept lengths.

## Transfer and replay

In each finite block bank all used occurrences are consecutive in
the internal Q subsequence. Intervening A sides supply one leg of
each index. Thus the absolute leg imbalance is at most two and at
most one pure occurrence was discarded. On periodic lines repetition
forbids any discarded occurrence. If there are no kept occurrences,
there are at most nine sides per finite bank and no periodic line.
Otherwise with B the common kept length the [case 5 cancellation](three-angle-case-five.md)
applies verbatim with numerical equality replacing indexed equality.
Every native slot is below 4(A+B), at most seven terms remain outside
pairs, and the difference in pair counts is at most 27, leaving at
most 61 terms per bank. Periodic laps have equal pair counts.
Apply bank deformation and [period promotion](unrestricted-one-to-two-periods.md)
in both directions.

Locked environment with assertions enabled, no solver, timeout,
random choices or input files. The deterministic search completed.
Earlier path-only and trial gap filters were discarded reconnaissance.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/three_angle_five_cones.py
