# Independent audit of XABDC

18 December 2026. **Verdict valid** for both witness bounds in
[the depth lemma](../lemmas/pentagon-flank-depth.md), with the
reviewed short sign and clean-limit results and Z3 exact linear
arithmetic. No new tiling is inferred.

* Reading the two words as CDAXB, AXCDB gives identical test strings
  +-+-+ and +-+-- on both. Thus 4 and 3 agree respectively. Reversal
  starting with X,D and relabeling X↔C,D↔A takes the alternate
  positive side pair to the negative pair, swapping the two tests up
  to negation. Any annulus built after this operation is equally a
  tiling of the original unmarked pair.
* A free join has the two corner changes and same-bank agreement on
  both tests. Thus the remaining opposite-bank gap changes and the
  half-fan has zero excess. At a mismatch of equal sign, permutation
  forces both sides to end internally and a change inside one bank
  would also occur in the other, exceeding the ordinary budget.
  This forbids the far agreement on a left flank. Two left flanks
  meeting whole would duplicate the same agreement. Thus the three
  middle tiles in a four-join run demand three distinct matched joins
  of the four. Two are consecutive and give both root rays and both
  required π sums.
* I walked the annulus separately. C and A identify reversed sides,
  giving bottom seams P0/Q1 and P1/Q0. The top vertices in order
  are P2/Q4, P3, P4/Q2, Q3, separated by X,B,D,B. Reversing the
  X,D edges between copies and swapping the B edges thus gives
  the required links, since the four top vertices total 4π. Matching
  the bottom circles in reverse orientation gives a connected closed
  orientable flat surface and hence a periodic plane development.
  This only needs the gluing part of the six-label argument.
* I tried to create false exclusions by allowing larger fans, mixed
  hands and differences between two occurrences of the same port.
  An agreement forces k≤3 at a full star and k≤2 at a half-fan by
  zero excess. The skipped tests only weaken the requirements. The
  masks correctly distinguish the last comparison along a bank from
  a paired gap. A shared Boolean says a port type can pass and never
  requires different realizations to make the same choice.
  My [second encoding](pentagon-flank-depth.py) uses ordered side
  pairs and directly expands the two ray trees. It counts gaps around
  signed strings, with no global port variables, and uses the same
  angle domain, both orientations and all twenty possible extra
  sectors. The author and independent encodings give SAT, SAT, SAT,
  UNSAT for depths 1–4 in the locked environment without a seed or
  timeout. Z3 remains trusted, with no standalone UNSAT proof.

      mise exec -- conda run --no-capture-output -n arisearch python research/searches/pentagon-flank-depth.py
      mise exec -- conda run --no-capture-output -n arisearch python research/reviews/pentagon-flank-depth.py

* I checked possible undercharging at a high-degree star and on a
  very long exceptional block. The walk excess on a bad star is at
  least max(1,k−4), so ten times the excess pays both native side
  ends at every corner. At a good star there are at most eight
  choices of incident native side leading back one step. A bad block
  is queried only at an end, even if unbounded. All steps to far
  stars follow single native sides, hence a fixed-width boundary
  collar suffices. Distinct marked starting T's can be charged by
  these walks even when they converge downstream. The sum of
  branching factors 585 times (2b+2p+10x) is at most 24570b+O(R)
  by the two-test Euler bound. A path of n≥3 sides has n−3 interior
  joins, so j marks leave at most 3(j+1) unmarked ones. Consequently
  n≤6+4j and the summed coefficient is 36+98280=98316. The strict
  difference from 100001 gives linear exceptional incidence and
  permits the reviewed clean-limit and periodic replication steps.

No repairs required. The result is a cutoff under a permutation
hypothesis. Neither general periodicity nor sufficiency of the
finite local constraints follows.
