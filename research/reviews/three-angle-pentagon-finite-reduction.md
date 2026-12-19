# Finite reduction for three-angle pentagon pairs

**Verdict — valid** for the [synthesis](../lemmas/three-angle-pentagon-finite-reduction.md)
with the stated imported monohedral classification. I checked its use
of the reviewed branch results, including the [case 5 verification](three-angle-case-five-complete.md).
I did not reprove the monohedral classification or repeat all prior
finite searches.

* I tested for a missed unequal word or isolated domain. The unequal
  split accounts for 18 whole-edge cases and exactly eight cases
  0,1,2,5,6,7,8,9 with formal fans. Equal multiplicity gives eight
  continuous entries after persistent incidence and supplementary
  filters, and four inventory/triple combinations at crossings. The
  six-term cancellation covers the one omitted double-acute word.
  For 0 and 2 the needed result is the final purification section,
  which supersedes the earlier exception in the same file.
* A potential quantifier gap is a sampled pair admitting a singleton
  witness despite a no-singleton assumption on the source. Only
  filtering and the omission of whole-edge cases use this assumption.
  The short-bank proofs for the retained domains work with missing
  species. In particular no used Q side exists in cases 5 and 6
  without both species. Angular score purification sums to zero within
  each tile individually. Thus a period at the sample would transfer
  back, even for a missing species. The same argument does not require
  every tiling of the source to have short banks.
* Disconnected parameter domains do not obstruct sampling. Within
  one domain, the indexed words, required star identities and length
  signature are sufficient in both directions. The signature must
  preserve nonidentities too, so no extra short lap equality appears
  at a representative. Semialgebraic sampling includes noncongruence
  and strict angle and length conditions.

No defect or repair found. The uniform upper cutoff is 75 per side.
The finite list need not be explicitly enumerated for this existential
equivalence. Its members still require tilability and periodicity tests.

The common mechanism suggests looking for bounded cancellation in
other angular domains. For instance, suppose that after replacement
each finite bank consists in length of copies of one common positive
sum of at most d slots, plus at most e slots each bounded by M times
that sum, where M is a positive integer. Require each repeated sum
to have the same indexed expression or a short identity transferring
it, and periodic laps to consist only of copies. Then equality forces
the copy counts to differ by at most eM. Cancelling leaves at most
e+d eM slots per side and lap counts agree. This gives a sufficient
test even with unbounded banks. The difficult additional input in
cases 5 and 6 was proving the common length after deleting at most
one exceptional used occurrence per finite bank. No such input for
a larger angular family is claimed here.
