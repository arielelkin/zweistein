# Hostile review of the rotating pentagon–heptagon fit

19 December 2026. **Verdict valid** for the [finite obstruction](../lemmas/rotating-fit.md).

## Claim and hypotheses

I checked the second line of the [degree certificate](../certificates/rotating-dual.txt)
only. A realization of its closed fans by congruent convex pentagons
at degree five and congruent convex heptagons at degree seven requires
at least four different interior angles in the union, with at least
three on some one shape. This assumes genuine corners in the prescribed
cyclic orders, whole sides identified as indicated and a triple meeting
at each complete triangle. Both hands are allowed independently. There
is no assumption about angle rationality, inherited directions or
aperiodicity.

## Attempts to evade the angle reduction

A pure triangle excludes a constant angle on its species by forcing
120°, inconsistent with that polygon's sum. If both species have two
angles and their alphabets are disjoint, one has deviations avoiding
zero. Its pure triangle gives x,x,−2x. The mixed triangle with two of
that species forces 4x on the other. The other pure triangle allows
only −8x or zero as its second value once common symbols are excluded.
The possible sums of two of its symbols in units of x lie in
{−16,−4,0,4,8}, missing both −1 and 2. Both mixed types really occur.

For three symbols, I checked the exceptional case of only one row of
triangle counts. A fully surrounded copy of each species puts every
symbol into complete meetings. Thus the row is 111. Both pure types
force all symbols onto both shapes. Three native occurrences of a
symbol could furnish at most 591 incidences against 641 required.
So all three have four occurrences each across the two words.
Multiplicity 221 on the pentagon forces the angle occurring once to
be 180°. Multiplicity 311 forces the repeated angle to be 90°. The
other two angles are constrained only by their sum at this stage.
In the review computation I checked literal distinctness in this
branch independently of the numerical zero-sum test.

For rank two, a primitive integer vector orthogonal to two different
rows has every coordinate bounded by 9, since each minor is a
difference of products in [0,9]. I enumerated all sorted triples
in [−9,9] with gcd one and at least two distinct zero-sum triples
with repetition. For two symbols I used the same bound and one
zero-sum triple, sufficient by the ratio argument. Positivity, strict
convexity, polygon sums, joint alphabet coverage and pure triangles
give the same finite input count including the exceptional branch.
The scale comes from the pentagon sum and need not be assumed rational.

## Independent finite checks

The [review computation](rotating-fit.py) shares only the source cells,
dissection indexing and triangle area routine with the degree checker.
[Earlier review](rotating-dual.md) independently reconstructed these.
I rebuilt each closed fan by chaining sectors of positively oriented
triangles, checked both degree counts and all four complete triangle
counts, and verified the fully surrounded configurations.

To attack reversal indexing, I used whole alternating strings of
side labels and angles, reversed as strings before alignment on a
side. I kept all rotations of each hand, identifying identical strings.
The least masks among readings with the given angle word implement
the stabilizer quotient directly. For the host test I joined decorated
endpoints by comparing their actual labels and checking the three
angles, in every dihedral order of each neighbor list. For triangle
support I used full cyclic readings at the three positions. Starting
with the side toward the next position in a counterclockwise triangle,
the current corner lies just after that side. The opposite triangle
starts one side earlier at this position and one side later at the
next, with those positions swapped. This compares entire readings
by cyclic shifts and never packs indices. The reversed word handles
either sign. A global realization supplies its own support at every
deletion, irrespective of holes in the patch.

The two tests gave 162 then 23 survivors from 413 angle inputs.
For the 34,734 binary pairs they gave 1,386 then one. I compared
every surviving angle row, its three mask counts and the last mask
pair to the [transcript](../certificates/rotating-fit.txt). I also
checked the [positive matching](../certificates/rotating-fit-matching.txt)
by putting the exceptional side on each listed edge and choosing an
actual exterior neighbor for each uncovered position. All 159 pairs
are disjoint and unlike, all 54 exterior choices exist, and the
angle sum at every complete meeting is 360°.

## Metric attacks

I checked the pentagon exclusions against the 23 rows. Adjacent turns
108° and 72° cancel two equal sides and leave three unit directions
that cannot be 120° apart on a 36° grid. Four equal successive turns
of 540°/7 give a nonclosing five-term geometric series. Three
successive right turns cancel four sides, including in the free-angle
branch. The remaining two-right word has horizontal unit sum 1−√3.
So a nonconstant binary test exists. Both labels must reach the
heptagon through the all-heptagon neighborhood of a pentagon.

A unique surviving binary pattern might in general conceal different
length classes under different symmetries. Here the two distinguished
sides are fixed by their endpoints. Isolating any pentagon length of
multiplicity at most two therefore picks the very same single side.
There must be exactly two lengths on the pentagon. Toggling any
additional heptagon length would alter the successful mask while
leaving the pentagon mask unchanged, impossible. The six other
heptagon sides now have equal lengths and their directions pair
antipodally, leaving the exceptional side with length zero. This
contradicts a genuine polygon even though the formal matching exists.

## Defects, repairs and limits

I found no defect requiring a repair. The check covers the given
finite incidence pattern. It leaves larger angle alphabets, other
triangulations, partial contacts and the unrestricted tiling question
open. No infinite extension is inferred.

## Replay

All runs completed with assertions enabled in the locked Python 3.12.16
environment, without time limits. The review and main enumeration use
no solver. I also regenerated the same matching with OR-Tools 9.15.6755,
one worker, seed zero, intercepting the write to preserve the certificate.

    mise exec -- conda run --no-capture-output -n arisearch python -B research/reviews/rotating-fit.py
    mise exec -- conda run --no-capture-output -n arisearch bash -o pipefail -c 'python -B research/searches/rotating-fit.py | diff -u research/certificates/rotating-fit.txt -'
    mise exec -- conda run --no-capture-output -n arisearch python -B -c '
    from pathlib import Path
    import runpy, sys
    from unittest.mock import patch
    sys.path.insert(0,"research/searches")
    with patch.object(Path,"write_text",autospec=True) as mock:
        runpy.run_path("research/searches/rotating-fit-matching.py")
        mock.assert_called_once()
        path, data = mock.call_args.args
        assert path.read_text()==data
    '
