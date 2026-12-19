# Second review of the similar pentagon dissection argument

18 December 2026. **Verdict valid** for the [revised proof](../lemmas/similar-pentagon-rational-angles.md)
and its stated corollary conditional on the [linear factor lemma](../lemmas/substitution-linear-angle-field.md).

I tested whether repeated slots could invalidate the atomic corner rule. A
single child covering an atomic corner may indeed switch to a different
occurrence of that value or reverse the order. The proof chooses only one
occurrence with suitable neighbors. At a neighboring endpoint on an open side
the other incident angles are native since another straight incidence would
take the full half plane. In the supplementary branch the two nonflat slots
are isolated from X,Y by value and exceed a. In the nonsupplementary branch
the three-slot inequality also applies to equal values at distinct indices.
The equations for 1 therefore hold even with repeated slots. For irrational
a, four flat entries would require exactly two unit denominators (three
would already exhaust the constant sum), producing excessive linear deficit.
The choice of two unit denominators with at least one adjacent to a is sound
since only U can avoid adjacency among X,U,Y.

I tested the exceptional constant collisions in the inventory directly.
For h=2, V and Z both have constant 1/2. Their joint coefficient w is
positive, and two V plus a unit-constant angle have coefficient at least
k+2w−max(r,s)>0. For h>2, two V leave constant room for at most two
Z and no unit-constant slot. Thus at most one V and at least one Z
per nonparent V star, even with straight incidences. At the parent V
the alternative with h−1 Z would leave only N−h slots of Z after also
accounting for the parent Z, yet require N elsewhere. Hence the unique
V is realized by a single corner and can be used to force the extra
boundary Z when Z=U. For h=1 the tie p=q with t>1 already prevents
any nonparent V. Otherwise when t>1 one would need two largest slots
per such V, including when N=2 where the parent p reservation matters.
For t=1 the two large parent slots consume at least two large child
slots because additions of small angles only reduce deficits. The
open-side flanks then exceed capacity. No assumption of exact
edge matching or common scale entered these counts.

For the corollary the one-child image must swap sizes, and primitivity
requires b,d positive in the other image (the d=0 matrix has period
two). This other image scaled back is a genuine similar dissection.
The field lemma applies since a pentagon cannot be a parallelogram.
For irrational μ the other root is −b/μ and λ has a nonreal conjugate,
contradicting total reality in the rational-angle branch. The adjacent
supplementary branch allows omission via a doubled centrally symmetric
hexagon. The census has 25+20+15+10+5=75 integer pairs before deleting
squares, with the [existing arithmetic check](../lemmas/two-size-pentagon-small-inflation-and-boundary-module.md)
giving 67 after deletion.

No further defect or repair. The review does not independently reprove
the field theorem, exclude integer area inflation or constrain tilings
lacking the dissection hypothesis.
