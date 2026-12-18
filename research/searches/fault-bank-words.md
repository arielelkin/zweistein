# Two exact pentagons and arbitrarily long staggered seams

18 December 2026. **Finite constructions.** This is a test of high
rational length rank combined with variable bank order. The
[companion endpoint argument](../lemmas/pentagon-fault-budget.md)
rules out the proposed extension to the plane. Both arguments
[passed independent review](../reviews/pentagon-fault-budget-independent.md). There is no verified plane tiling here.

## Exact geometry

Write r=√3, x=1, w=(11+√5)/10, y=3−rw, z=2r−2w.
In counterclockwise order A has vertices

    (0,0), (1,0), (3/2,r/2), ((3−y)/2,r(1+y)/2), (0,z).

These are the corners e,a,b,c,d in the proof. Its lengths are
x,x,y,w,z and angles 90,120,120,90,120, with 0<y<x.
Take k=√7, l=√29, m=√11, C=(√6+√2)/4, S=(√6−√2)/4, and set

    L=m/2+k/√2+Cl,       h=rm/2+Sl−k/√2.

B has consecutive vertices

    (0,0), (L,0), (L,h), (L−k/√2,h+k/√2), (m/2,rm/2).

Its lengths are L,h,k,l,m with successive edge directions
0,90,135,195,240 degrees. Both polygons are strictly convex by their
successive positive turns less than 180 summing to 360, with positive
lengths and the displayed closure. They are incongruent by their angles.

The total length rank is nine. The four distinct A lengths span
1, √5, √3, √15 over the rationals. The five B lengths are independent
modulo this space. In a rational dependence, √33 occurs only in h,
and after dropping h, √14 occurs only in L. The remaining three
radicals are independent modulo the first four. This uses the
standard basis of products of distinct prime square roots in a
multiquadratic field.

## Choosing the banks

All upper tiles have their base on the horizontal axis. A symbol
0 uses the base e→a of A and symbol 1 uses the base c→b, each
pointing to the right, with A above. The latter pose subtracts c
and applies the orthogonal matrix with rows (1/2,−r/2), (−r/2,−1/2).
Both bases have left angle 90 and right angle 120. Follow each A by
a B on its base of length L, with left angle 60 and right angle 90.
Translate so successive endpoints coincide. Build the lower bank by
reflection of an independently chosen word.

This always makes a packing. On one bank, consecutive tiles lie in
disjoint angular sectors by their complementary angles and convexity.
Every B projects into its base interval. The perimeter of A is less
than L, as checked by exact arithmetic in the script. Thus even
two A diameters cannot bridge a B base, and every nonconsecutive
A,B pair is separated by at least one intervening B or, in the
order A,B,A,B, by the first B. In the reverse order B,A,B,A,
the second B plays that role. The two banks lie on opposite sides.
An interior junction has both half-planes covered locally along
the common segment, by the complementary angles.

Use equal-length words with the same number of ones. They give a
common total span. Since x,y,L are rationally independent, internal
endpoints agree only at equal counts of each base. At an A end
this tests equal prefix counts immediately before its following B,
and at a B end it tests the same prefix counts. An A end cannot
agree with a B end. If the running difference of one counts is
nonzero strictly before the final symbol, the only common interior
endpoint is at the start of the final B. The first block therefore
has 2n−1 sides per bank for words of n symbols.

For example take 0 repeated j times followed by 1 repeated j times
against the reverse. The difference of the two prefix lengths at
the midpoint is j(x−y). The unbounded discrepancy also occurs in
rational coordinates of offsets measured **at the same physical
point**, even though physical offsets are bounded. At the end of
the jth upper B, compare to the last lower native endpoint before it.
The lower bank has completed at least j A bases of length y.
The coefficient of y in the difference therefore has magnitude at
least j. This realizes unbounded coefficients without introducing new
tile shapes. Annular or hierarchical continuation would require more
than the two rows.

## Sweep, control and replay

[Code](fault_bank_words.py) tests every ordered pair of binary words
of length n, 2≤n≤10, without a symmetry quotient. It keeps equal
content with no earlier prefix equality and bins by maximum absolute
running difference. [Output and diagnostic drawing](../certificates/fault-bank-words.json)
retain every bin. The numbers retained, in order, are
2, 4, 10, 28, 84, 264, 858, 2860, 9724. At n=10 the two peak-five
examples are the reversed constant halves. The script additionally
checks every pair among the 32 polygons at n=8, peak four, by exact
algebraic separating axes. The drawing lists the upper bank in A,B
order followed by the lower bank in A,B order. Only the displayed
coordinates use rounding.

Neither singleton helps. A alone is excluded by the reviewed
[private-arm Cairo argument](../lemmas/partial-contact-cairo-private-arms.md),
since its four right-angle arms have distinct lengths. For B alone
the B weights in the repeated-label section of the companion proof
give a positive sum per tile, impossible since the total is O(R).
In fact those same weights preclude positive B density in any mixed
tiling here. The proof uses no completeness theorem for pentagon
classification. Its scope is limited to the specified rank threshold.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/fault_bank_words.py
```

Append `--write` to recreate the JSON. Python 3.12.16 and Sage
in the repository lock, no solver limit, random seed or truncation.
The enumeration and the exact separation check completed. This
changes the previously tested
[staggered pilot](../discovery/staggered-seam-pilot.md) by permitting
unbounded bank lengths and exact independent radicals. No external
priority claim is made. A higher-sided partner changes the angle
budget, and a second independent length relation changes the permitted
short exchanges. Neither change is covered by this sweep.
