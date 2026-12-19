# Covering all real angles in the three-length case

18 December 2026. Finite exact search, independent review pending.
Use the [corona hypotheses](penrose-vertex-corona.md) and its checker.
In particular assume a 430-face vertex expansion, whole side contacts,
one genuine pentagon per species, exactly three lengths, no adjacent
supplementary angles. The [palette result](penrose-vertex-palette.md)
is needed to restrict the order of the lengths. With the two orders
as input, no infeasibility answer from an external solver is needed.

## Finite reduction

The [line checker](penrose_vertex_lines.py) works in ten angle
coordinates (thick then thin) and a straight angle h, up to scale.
After normalization h>0 can be set to any fixed positive value.
The corona argument eliminates all dependent thick split rows. For
each remaining split let X,Y,Z be an integer basis over the rationals
of the kernel of the three thick equations, obtained from the standard
free-column basis by clearing denominators. If the last column is a
pivot all vectors have h=0, since it has no free columns to its right.
Otherwise X,Y have h=0 and Z has h positive. Thus the real solutions
after normalization lie in the affine plane Z+sX+tY. Extend these
vectors to all ten angles by each isolated corona as before.

Write f,g,h' for the evaluations of the thin pentagon sum equation on
the three extended vectors. When f or g is nonzero, interchange X,Y
if necessary so f is nonzero. The solutions lie on the line generated
homogeneously by fZ−h'X and fY−gX. Reduce each generator by a common
factor and normalize the first generator to have positive straight
angle. This is generate. For f=g=0 the equation either discards the
plane or is automatic. Keep automatic cases in planes, excluding only
identically degenerate corners and identically supplementary adjacent
pairs.

Use only the complete source links of size at most five in subsequent
propagation. An angle equation of a region depends only on the multiset
of its native corners. To list all possible multisets, encode thick by
1 and thin by 0. Up to rotation and reflection the board links of
size at most five are 011, 001, 0111, 11111 and 01011. Splitting a
four-link adds only triangle types already listed or 111. A five-link
can split only into a triangle and quadrilateral, additionally allowing
1111, 0011 and 0101. Each type may be read in either direction because
native faces may be reflected. The routine signatures lists the corner
multisets from all these words with matching lengths, by setting angles
and straight angle to zero in the region enumerator. This trick does
not constrain the actual angles.

On an automatic plane, either some realized region equation is
nonidentical there or every equation used by propagation is identical
there. In the first case more intersects the plane with every
nonconstant region equation in turn by the same two-generator rule.
In the second case the corona checker already rejects the realization.
Indeed all used equations would survive its one projected vector,
including the required mixed triples and split triple, since the
projection preserves all identities on the plane. Its excluded
equalities could hold there only if they held identically as shown
in the corona proof. This argument uses the replay of the corona
checker, even in ranks less than three.

## Intersections on a line

Let the line be u+tV, with h positive in u and zero in V.
The test routine intersects all open intervals imposed by strict
corner bounds exactly using fractions. It rejects identically
supplementary adjacent pairs. For each region multiset p let a,b be
the evaluations on u,V of its sum minus twice the straight angle.
Store all identities in a bit mask base. A nonconstant equation can
hold only at −a/b. Group these using reduced fractions, with b positive.
At that parameter the signature (mask of available equations) is
base together with its group. Check the actual angle inequalities at
that point by taking the primitive integer vector proportional to
bu−aV. Only masks supporting both required mixed triples are needed.

The dictionary maps each retained mask to an angle vector supporting
at least that mask. If a valid point was retained on the line or
already has a representative in the dictionary, that mask covers
the generic base mask too. Otherwise the generic mask, if it supports
both mixed triples, receives an arbitrary point u+10000V. This need
not preserve inequalities, since only region equalities are tested
downstream. Equal masks can share a representative regardless of
which lines or isolated coronas produced them. Finally process masks
in decreasing cardinality, omitting a mask if a previously kept one
contains it. For each bit, by records the indices of previously kept
masks containing that bit. Intersecting these lists tests containment.

All true placements of a proposed realization therefore occur in
the local tables for at least one retained vector. The propagation
procedure of the corona checker is unchanged. Empty support for all
vectors rules out the original realization. Neither this procedure
nor the line reduction requires a grid hypothesis or vector closure.

## Replay and status

Pinned arisearch environment, assertions enabled, no seed or time
limit, one process per command. Run the corona replay as well.

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_vertex_corona.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_vertex_lines.py 00012
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_vertex_lines.py 00102
~~~

Each line command emits prefix counters every 1000 cases. Optional
--start and --end specify a zero-based half-open subrange after
deterministic mask generation. Subrange results alone cover only that
interval. The first run used the same exhaustive and propagate functions
with the loop supplied at the shell, now included in the script.
A prior reconnaissance run restricted the nonautomatic case to
mixed triples and generic parameters and is superseded.

* Thick AAABC gave 11080 masks, all maximal. All failed propagation,
  with the first observed empty support at link sizes 3, 4 and 5 in
  4816, 460 and 5804 cases respectively.
* Thick AABAC gave 26848 masks, all maximal. All failed propagation,
  with 10116, 4888 and 11844 cases respectively.

Thus exactly three lengths are excluded under the stated assumptions.
This leaves one and two lengths open and says nothing about alternative
constructions or actual plane tilings.
