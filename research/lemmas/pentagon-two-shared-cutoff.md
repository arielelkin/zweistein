# Two shared lengths with a single mixed relation

18 December 2026. Synthesis of the linked proofs. Review status follows
the component reviews. No priority claim or new specific tiling.

Consider two genuine convex pentagons each having five distinct lengths,
exactly two shared. Assume neither has consecutive supplementary angles.
Among their eight distinct length symbols take the span over the rationals
of multiplicity differences for equal totals of two nonempty lists of
at most **50000 combined** entries, repetitions allowed. Assume this span
has dimension one and its generator has nonzero coefficients on a private
length of each species. Equivalently the short formal rank is seven and
both individual spans have rank five in that quotient.

If the pair tiles, it admits a tiling with at most 50000 combined
incidences in each block. If it tiles periodically, it admits such a
doubly periodic tiling. Both implications allow arbitrary contacts,
omissions and hands. Thus the finite angular signature and these short
length data suffice for both existence questions by
[angular transfer](finite-angular-signatures.md). The consecutive
supplementary case has a [singleton periodic alternative](coherent-pentagon-pair.md)
without requiring this bound.

**Proof.** The [finite sign obstruction](pentagon-extra-metric.md)
covers 8532 of 8538 signed cases in the three possible arrangements
of the shared labels. Its [replay](../searches/pentagon_extra_metric.py)
includes every admissible support up to overall sign, without testing
realizability. The [mixed adjacency argument](pentagon-extra-metric-adjacent.md)
removes the four exceptions with adjacent shared labels on one species.
The [separated argument](pentagon-extra-metric-separated.md) removes
the last two by excluding a forced opposite bank. Both use the same
cutoff and counts. This exhausts the hypotheses.

The result gives no decision for the finite signatures. Even among
pentagon pairs it does not cover short formal rank seven with fewer
than two shared lengths or with an individual species of formal rank
below five, including internal repetitions. Three shared lengths and
both species of rank five are treated [separately](pentagon-three-shared-cutoff.md).
No bound on coefficients in a basis of the full physical length kernel
is inferred. A physical rank-seven pair can have higher short formal
rank when its last relation is too long. No other side counts are
handled here.
