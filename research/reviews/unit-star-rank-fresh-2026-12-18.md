# Fresh hostile review of the common-length star rank theorem

18 December 2026. **Verdict valid.** The
[theorem](../lemmas/unit-star-rank.md) covers a common side length and
strictly obtuse pentagon and heptagon whose limiting positive star support
has rational rank at most six. Angle-span dimension at least six implies
that condition. The conclusion is existence of a periodic tiling with
4, 6 or 8 face orbits.

## Coverage and geometric assumptions

The strictly obtuse angle bound forces three native corners at every
vertex. A straight side interior would leave 180 degrees, which one
genuine corner cannot fill and two strictly obtuse corners exceed. A
positive star cannot lose all its signed realizations during deletion.
Every instance supplies an adjacent star at each spoke, and a count of
neighboring instances changes these frequencies by a bounded multiplicity
and boundary error only. The same count for the five corners of the host
tile justifies the crown test. Taking a further subsequence for signed
realizations preserves the unsigned positive limits.

An independent placement replay expands every proposed placement
under all 140 dihedral site actions and recovers 15,400, 61,600 and
9,240 labeled objects for residual sizes 0, 3 and 6. These are the
unrestricted multinomial counts. It also recovers the 2,737 rank
systems for size-four extreme supports using partition incidence
components. Each size-four support covers every corner exactly once.
The first partition has rank four, and any extension contributing
two dimensions already spans a rank-six support. If every other
partition contributes only one dimension relative to the first, the
union of extreme supports supplies two independent such extensions
whenever the total rank is six. At size five or six, the residual
incidence bound in the lemma accounts for every possibility. The
five-row case permits at most one extra spanning row. The six-row case
is already a basis. There is no assumption that all branches retained
by the enumeration have a feasible positive balance.

In the signed test, reversing the cyclic order and negating all
signs preserves the set of unordered directed rays. The unsigned
prefilter drops only configurations missing a required endpoint
pair. For the certificates I independently traversed vertex links as
cycles of the side-mate permutation followed by the face successor
permutation. All 50 recorded quotients have a connected flag graph and
three distinct corner flags on every link. A consistent angle sum
makes the resulting closed oriented surface flat. The deck group
of its Euclidean universal cover acts by translations since every
nontranslational orientation-preserving plane isometry has a fixed
point.

## Zero rows and the two size-four exceptions

The strict open-box inequality applies to a nonzero coefficient vector.
For a zero coefficient vector, only a nonzero right side is a
contradiction. The repaired `any(row)` guard tests the entire
augmented row. It skips `0=0` and still rejects `0=b` for nonzero
b. In particular every presented partition pair has a redundant total
row equation.

The replay isolates the two uncovered size-four systems, written in
hexadecimal corner labels.

* `(012,356,47b,89a)` and `(046,135,27b,89a)`. The first
  row `012` says the three corresponding excesses sum to one.
  The pentagon sum says all five sum to one. The two remaining
  positive excesses must sum to zero. Thus this exclusion is
  independent of how row elimination presents the contradiction.
* `(015,267,38b,49a)` and `(04a,18b,359,267)`. All the
  required stars admit the strict-box excess vector
  `(1,1,1,1,1,3,2,2,2,1,3,2)/5`. The independent checker
  uses all cyclic placements and both directions, computes the
  signed deletion fixed point and traces the possible host paths
  starting at the `015` star at label 0. The number of distinct
  initial and terminal signature pairs after one through five
  transitions is 1, 1, 1, 1, 2. Neither pair at length five
  has equal signatures. Hence no host pentagon has this star
  at 0 while using the surviving signed stars at all its corners.

## Replay and scope

The production run yielded 25, 32 and 488 quotient-covered placed
systems for m=6,5,4 respectively. The other endpoint survivors were
eight box exclusions for m=6 and the two exceptions above for m=4.
The [independent exception checker](unit_star_rank_exceptions.py)
imports neither the producer nor its cross-check. The
[placement replay](rank_regular_coverage.py) compares independent
enumerations with the producer's orbit coverage.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/unit_star_crosscheck.py
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/rank_regular_coverage.py
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/unit_star_rank_exceptions.py
```

The review required no further repair. The result leaves the
higher-rank cases open.
