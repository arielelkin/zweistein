# Independent audit of the common-flank cutoff

18 December 2026. **Verdict valid for the corrected version** of
[the common-flank lemma](../lemmas/pentagon-common-flanks-cutoff.md),
conditional on the cited short sign and transfer results. I checked
the assumptions of genuine pentagons, five distinct lengths per cycle,
allowed coincidences X=Y and B=D, absence of consecutive supplementary
pairs, and the 160-entry permutation hypothesis.

* The three or five sign words have their unique unchanged tile gaps
  at the stated top corners. This remains true even when both label
  coincidences occur. At a mismatched transverse start a change of
  either bank forces a change on the other by the permutation hypothesis.
  A constant-sign pair instead forces the shorter far T to have an
  unchanged bank gap on the test of its top corner. Repeating one
  species at matched labels would repeat the same top corner.
* At U the two occupied tests with B,D equal exclude every corner
  of index 2 or 4, and both remaining rays vary on those two tests.
  A fixed-sign bottom corner therefore fails. The test with B positive
  and D negative when A is negative excludes Q3 unless B=D. Swapping
  species and U,V gives the V argument. Two half-fans would force
  the two apex angles to sum to 2π. The total 4π then supplies both
  required link equalities from either full triple.
* The four-edge cycle reads V,A,P3,B,U,A,Q3,D. Reflecting across
  the B and D midpoints in boundary length sends U to P3 and V to
  Q3. The A midpoint option exchanges these pairings when B=D.
  Straight-boundary gluing preserves orientation of the surface.
  Counting transverse failures by occurrences of top corners still
  works since the flank is determined by the indexed occurrence.
  Expansion gives 12b+4d+14x+4p+O(R), hence the claimed bound.

The initial table had an invalid ++---- test on YCBAD, agreeing at
YC, BA and DY. The author replaced this test by +-+---. I reran
[the direct checker](pentagon_common_flanks.py) against the corrected
table, inspecting every test on each of the two cycles for a unique
agreement and checking that the agreeing pairs cover every slot.
All four rows passed with respectively 5,7,5,5 tests. Deterministic
locked Python standard library, no seed or limits, no symmetry reductions.

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/pentagon_common_flanks.py

No unresolved defects in the stated implications. This audit makes
no assertion of exhaustiveness for the omitted words.
