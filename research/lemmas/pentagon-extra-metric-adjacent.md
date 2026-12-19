# Removing the four mixed-adjacency exceptions

18 December 2026. [Independent review](../reviews/pentagon-extra-metric-adjacent.md) passed. No new tiling or
novelty claim. Uses the [two shared metric test](pentagon-extra-metric.md)
with **unchanged** cutoff N=50000 and notation.

Its conclusions hold also for all four excluded sign patterns in row
2. Hence when the shared labels are adjacent on at least one pentagon,
the entire single mixed relation case in that lemma passes.

## Verification

Reversing both cycles and exchanging U,V interchanges a,c and e,f.
It suffices to treat the patterns Ub | f and b | cf on

    A = UVabc     B = UdVef.

Both have these same five retained tests, normalizing V positive.
They follow either from the agreeing-corner choices of the original
test or by reading the columns of the following table.

    label      signs
    V,b,f      +++++
    a,e        -----
    U          +----
    c          -++--
    d          --+-+

Thus the only possible interior bank states are a,e. Their transverse
sides belong to V,b,f. For a repeated bank slot the joined ends must
be identical, repeating a far corner that agrees on some test,
contradicting goodness. Only alternating species remain.

At unequal transverse starts the far corners are among UV,bc,dV,fU,
each agreeing somewhere. A good far T must therefore have a nonempty
mask on its successor. As proved in the metric test, permutation is
impossible and any used label of nonempty mask must lie on the
support. Only one such label exists (U or c respectively). Consequently
only one bank can continue past its starting side, and it can do so
only by taking this label immediately. All further labels on that bank
must have nonempty masks, hence be copies of the same label. The
singleton bank's label has coefficient opposite to both the starting
label and successor on the longer list. This forces the following
ordered lists for k≥1.

    Ub | f     b U^k against f
    b | cf     f c^k against b

In particular no V mismatch survives. At the shorter far T (end of
b or f respectively) goodness forces a two-corner half-fan. Write x
for the initial transverse label, y for its far neighbor on the same
tile, z for the successor and w for its incident neighbor at the T.
On each test precisely one of

    x=y, z=w, x=z, y≠w

holds on signs. In the first row (x,y,z)=(b,c,U), so w must match c
on tests 2 and 3, where b and c agree. Among U-neighbors V,c,d,f
only c qualifies after also requiring the sole agreement x=z on
test 1 (there w must be negative), since d is negative on test 2.
In the second row (x,y,z)=(f,U,c), tests 2 and 3 have x=z and
force w negative on both. Among c-neighbors b,U only U qualifies.

The first outcome makes bc and cU supplementary, excluded. The
second gives fU+cU=π (corner names now denote angles). Two successive
surviving joins would use both b/f and V/V, giving ab+ef=π and
Va+Ve=π. Hence the remaining angles satisfy

    bc + UV + Ud + dV = 3π.

At the V/V far star UV and dV either sum to π or belong to a full
triple, by goodness. In the latter the third corner must be Ud.
Indeed on tests 1,3,5 one of UV and dV already agrees. The sides of
the third corner must therefore match U and d respectively on those
tests, reading (+,−,−) and (−,+,+). Only U and d have these respective
patterns. Thus UV+Ud+dV ≤ 2π in either case, contradicting bc<π.

There are therefore no two consecutive unmarked interior joins, which
is stronger than the bound used in the original accounting. No additional
stars or blocks were charged. The original clean limit and periodic
conclusions follow. The two separated-label exceptions remain outside
this extension.
