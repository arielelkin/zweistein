# Independent audit of the two shared lengths and one extra equation

18 December 2026. **Valid** for the [revised proof](../lemmas/pentagon-extra-metric.md)
using both far stars and excluding four and two sign splits in rows 2
and 3. No verdict on those exceptions or on the classification of the
finite signatures.

The original early return after one missing third corner could skip the
required check of the opposite pair. The corrected test and this
independent check inspect both pairs. I also checked the change from
the intermediate six-plus-three exceptions to four-plus-two. In a
permutation block with unequal initial labels neither bank can have
only one side. Initial sign agreement before bank multiplication leaves
at most one change across the two bank interiors, whereas seeing both
signs would give at least one per bank. Thus each starting side ends
at a T with unchanged bank signs on all tests. Both far corners must
always change provided both far stars are good. If the count difference
is nonzero, every support label must occur. Nonempty masks can occur
on only one bank and are nested on it, justifying the pairwise tests
even in the presence of cancellations of empty masks. At the shorter
end there must be a T. An agreement of its corner needs a sign
change on that bank, and the next side with nonempty mask cannot
cancel. If no such agreement occurs, the final existential mask check
is vacuous since the generator has nonempty support.

The two surviving proportional-label cases use rays starting at
matched far triples. Their two labels are distinct, have identical
signs, and any nonempty mask there would have to belong to the
generator support, which has only empty masks. Each candidate shorter
corner agrees somewhere. This rules out the T required at that end.
For the half cases both far pairs have a corner agreeing somewhere,
and if just one pair is full, its only candidate apex leaves the
remaining apex angle π. Both halves would require two apex angles
summing to 2π.

Each failed far incidence at a star with k native corners specifies
at most 2k oriented side ends even when both far stars are checked.
Following each back to the original join or through one intervening
matched triple gives at most 8k charges. Since k ≤ 5 times the
positive excess there, the constant 50 is sufficient. Each failed
block end accounts for at most four charges. The count coefficient
is at most 25(2+10+34·51)=43650. Thus 50000 combined slots suffice.

I ran the primary test and a [separate verifier](pentagon-extra-metric-check.py)
using all binary label assignments normalized on U, bit columns for
the sign comparisons and sets of starting vertices of fixed-length
walks. The independent enumeration of 2846 generator splits per row
reproduced the stated exceptions individually, all five half cases
and both proportional cases.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/pentagon_extra_metric.py
    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/pentagon-extra-metric-check.py
