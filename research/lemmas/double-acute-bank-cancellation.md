# Short equations for double-acute pentagon banks

18 December 2026. **Internal proof awaiting independent review.**

Consider two genuine convex pentagons of cyclic angle word
(60,60,150,120,150) in degrees, indexed in that order. In unrestricted
plane tilings, every finite straight block equality, and every lap
equality needed for periodic bank transfer, reduces after cancellation
to equality of sums of at most **six** native lengths on each side.
Consequently the finite short-sum signatures at cutoff six determine
both tileability and existence of a nonzero translation, even between
metrics of different size ordering. This covers the remaining isolated
word in the [equal-inventory reduction](three-angle-pentagon-bounded-banks.md).
No bound on actual bank size is claimed. No computation or novelty claim.

## A join between two internal sides

Call the side between acute corners the base and the two sides next
to it legs. Write lengths in cyclic order as a,b,c,d,e starting at
the base. For r=√3, closure in headings 0,120,150,210,240 gives

    b=e+(d−c)/r,    a=e+(c+2d)/r.

Thus a exceeds every other side. For the comparison with c use
c<d+r e from positivity of b, which gives
a−c>(2−r)e+(r−1)d>0. Denote the two species by L and S in order
of nonincreasing base lengths A and B, breaking ties arbitrarily.

Use [straight blocks cut at all simultaneous endpoints](bank-length-deformation.md).
An internal side on one bank has a flat opposite each endpoint.
The only half-fans are (60,120) and (60,60,60), in either order.
Thus internal sides must be bases since every other side has a 150
endpoint. Two consecutive internal sides must meet with a third
60 corner between their acute corners. The middle tile presents its
base to one of their legs and its leg to the other. In each comparison
the sides start together along their shared ray. A side ending at 150
cannot be shorter than its counterpart since 150 cannot meet a flat.

In particular the middle base is at most the length of the leg facing
it, strictly shorter than that leg owner's base. The middle tile must
be S, and the owner must be L with leg at least B. The middle leg
and the second owner's leg both end at 150 and hence are equal,
strictly shorter than B. All conclusions hold with arbitrary hands,
including when the base comparison is equality. For A=B there are
no consecutive internal sides.

## Two possible counts

If at most one L leg has length at least B, each join consumes a
different L occurrence among the internal sides. Indeed each such
occurrence can supply its long leg at only one end. Every string of
k consecutive internal sides therefore has at least k−1 copies of L
and at most one S. If both L legs are at least B, each join requires
one L and one S by the preceding two comparisons. The string alternates.

On a finite block let m,n count internal bases of L,S on one bank.
The remaining sides, counted just once each, number at most two and
have total length T between zero and 2A. Use primes for the opposite
bank, and put u=m−m', v=n−n'. Thus

    |u A + v B| = |T'−T| ≤ 2A.

In the first case |v|≤1 and |u|≤3. In the alternating case |v−u|≤2,
so |u|(A+B)≤2A+2B and |u|≤2, |v|≤4. If u,v are both strictly of
the same sign in this latter case then |u|<2, hence |u|=1 and
|v|≤3. In every case cancelling identical internal slots across
the banks leaves at most four internal lengths on either bank, plus
at most two others. A vacuous equality needs no constraint.

On a line block with a periodic stabilizer, all sides are internal.
Each bank in the first case has no S by repetition, and in the second
has equal counts of L and S per lap by cyclic alternation. Equal
lap totals therefore enforce identical counts across the banks,
so these identities always transfer.

## Transfer

Record all equalities of sums of one to six indexed native lengths
with repetition. Inclusion from source to target suffices for both
existence implications by [bank transfer](bank-length-deformation.md).
Angles are fixed, all finite block identities transfer as above, and
in the periodic case one first takes a rank-two witness by the
[strip theorem](unrestricted-one-to-two-periods.md), indexing
periodically. Unbounded blocks require only the lap check in that
case. The short relations are imposed on the same indexed slots,
without reordering the target. Equality of signatures gives both
directions. As in the bounded-bank reduction, semialgebraic sampling
now yields a finite effective list. The argument does not decide any
particular signature or exhibit a new tiling.
