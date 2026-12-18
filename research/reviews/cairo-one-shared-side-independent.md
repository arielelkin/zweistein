# Hostile review of the one-shared-side Cairo budget

18 December 2026. **Verdict invalid for one payment as submitted.**
The [proof](../lemmas/cairo-one-shared-side.md) now corrects this
arithmetic. A [fresh project review](cairo-one-shared-side-fresh.md)
subsequently accepted the correction. I found sufficient capacity for the corrected
amount at every block type.

The claim excludes a plane tiling by the stated 120,120,90,120,90
pentagon A with lengths x,y,w,z,x and an arbitrary n-gon B, n ≥ 6,
with distinct lengths sharing one of those four. The n+3 different
values must be rationally independent. Reflections, partial contacts
and omission are permitted. The
[connector audit](cairo-shared-connectors-independent.md) is separate.

## Defect and repair

Take s=w, a 120-degree B corner q on s and its other label u.
Two d corners present the walk w,z,w, followed by w,u at q.
The three angles sum to 360. There is one mismatch, so the full
star costs zero. Deducted weights total 2/3+2/3−1/3 = **one**.
The original list assigned 2/3. The same issue applies for s=z.
This is a local bookkeeping error, without a plane counterexample.
I replaced 2/3 by one in the second demand. Consequently all
ordinary demands are at most one. Two ordinary ends can now need
two units in total. The checks below use those larger bounds.

## Exhaustiveness checks

The unweighted identity is 3Σk−10F−5H, giving −2(n−5) per B.
The A weights sum to zero. A B total of at least −2(n−5)
suffices. For n ≥ 7 even lowering two endpoints works. For n=6
and exactly one lowered endpoint, at most one corner away from
s can be excluded by adjacency to the other endpoint with sum
240. If only one of the four differs from 120 it sums to 300
with that endpoint. If both endpoints are 60, at least three
other angles differ from 120 and none sums to 240 with a 60.
So the stipulated compensations exist.

A T with d and just one other native corner has a 60-degree B
corner opposite d. An equal spoke forces the shared label w or z,
and hence the lowered B weight. With k ≥ 3 the cost after weights
is at least 3−2/3. Full k ≥ 4 stars fit two d's or fewer.
At a full trivalent star, two d's force another 120 corner, with
weight −1/3 unless it too is d. Three d's give odd mismatch count
by parity of w,z. These bounds cover m ≥ 2.

A closed three-step walk in the corner graph must use the loop.
The non-loop retracing pair must have 120 angles to fit. Even for
a B retracing pair at s=x, their weights are −1/3 each. With
one mismatch and a d, the graph after restricting to pure A
angles of 120 has d isolated from a,b. The pure-A demand can
therefore only be ddd. With two A steps and a B step, the B
step cannot connect two A steps. Its only A-compatible label is s.
The A part is either two d's, or d with c or e. In the latter
case the B angle must be 150 and its weight is −1/3, giving
demand 1/3. With one d and two B steps, d must be outermost.
The B angles sum to 240. The step at s cannot be raised, and
its neighbor cannot be raised by the sum-240 exclusion. Retracing
at a single 120 endpoint gives the same bound.

## Capacity with the revised demand

* At t=2 and ordinary demand one, u is private and the far
  endpoint from q must be right if both T's have k=2, since
  the A side from d ends right. The private B spoke at that
  endpoint cannot match an A spoke or a B spoke at the opposite
  end of s. Both T's pay at least one. For demand 1/3 with
  s=x or y the same right corner argument applies. With s=w
  or z the A side instead ends at a or b, and the far end of
  u is 60. Endpoints of the exchanged x or y side supplying a
  120 angle have nonpositive weights. Again the private spokes
  differ and both T's pay at least one. A T with k ≥ 3 alone
  pays two. Neither end can have a large demand since u is
  private.
* At t=4 with no large demand, two units suffice. With a large
  demand the third label on a bank repeating its first label
  must be the other of w,z. The repeat ends at d, so that third
  side must be B. This is impossible on the bank starting at the
  shared label and impossible on either bank for two large ends.
  When s=x or y neither bank can use that repeat. At most one
  of the two first T's can have a B match on its spoke, since
  the two A spokes differ. Thus at least one extra unit is
  available for one large plus one ordinary end, and at least
  two for two large ends by using distinct first T's at each end.
* A w,z swap starting at ddd uses right c,e corners on arrival
  at its two T's. With k=2 each T pays at least one by unequal
  spokes. If one outgoing side is B, the far end cannot be
  ddd, and at most one further unit is needed. A T with k ≥ 3
  needs a B side, since two A angles here already sum to at
  least 180. The other bank must still be A and its T pays
  one. If both banks stay A, their two T spokes x,y can each
  draw an extra unit. Along those spokes the first sides end
  at a,b. A swap would require a T containing 120 together
  with a corner of the private one of x,y, impossible even
  with more corners. A block with three sides per bank starting
  on x,y cannot have a w,z demand too. Its two units cover an
  ordinary demand of **one** or another spoke claim at the
  opposite end. The spoke claim spends a block increment at
  its T end, separately from that T's own star cost passed to
  the swap.
* With six or more interior T's or an unbounded block the first
  three increments pay two at each finite end. Deeper T's remain
  unspent. The possible second transfer through a spoke has
  bounded range. Thus the window accounting and limiting step
  in the [reviewed budget](pentagon-fault-budget-independent.md)
  apply unchanged.

The four A arms are distinct as required by the singleton result.
B alone has the simple n-cycle, no zero-mismatch trivalent star
and no one-T block, contradicting the strictly negative quadratic
total. Thus the bounded-block limit, if reached, has both species
relatively dense. It contradicts the area rank bound. No claim is
made for any further rational dependence or a second shared label.
