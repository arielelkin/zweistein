# Tightening the saturated eight-change test

18 December 2026. **Experimental, pending review.** Same strict binary P,Q setting and prerequisites as [contact separation](obtuse-binary-flow.md). No classification follows from a feasible system.

## Two refinements of the pentagon reflection inequality

Use the [reflection axis](obtuse-binary-axis.md), choosing the traversal so that d=(θ₁−θ₄)/2 is nonnegative, where θ are exterior turns beginning at the word's reflection-fixed vertex. Put h=(θ₃−θ₂)/2, U=θ₀/2, T=(θ₂+θ₃)/2. Either d=h=0 or 0<d<h<45°. In the second case the closing equation for lengths a,b,c,b,a is

    2a cos U = 2b cos T exp(id) + c exp(i(d−h)).

For **00101**, the centered word is 01010, so a=c. Multiply by exp(−id) and take imaginary parts, giving sin h=2 cos U sin d. Now d<U<45° by the pentagon excess sum, so √2 sin d<sin h<sin(2d). As sin z/z decreases on (0,π/2), this forces 7d/5<h<2d.

For **00011** the centered word is 10001, so b=c. Taking imaginary parts directly gives sin(h−d)=2 cos T sin d. Since T>45° by the same excess sum, sin(h−d)<√2 sin d. If h≥5d/2 then d<18° and 3d/2<27°<1/2 radian. Thus in radians sin(3d/2)>(23/24)(3d/2)>√2 d by the cubic Taylor bound, impossible. Hence h<5d/2.

## A projected frequency test

The nine previously unsettled rows 7–12,19,20,27 all have eight changes and therefore exactly one homogeneous sector per positive vertex. Record a triple (u,v,y) with homogeneous corner u and change corners v and y across the sides immediately before and after u in native order. Their remaining sides have the opposite length and meet each other. This specifies the star up to a global reflection. Drop triples of three distinct P corners and iteratively remove stars with no far-end support at any ray.

The [script](../searches/obtuse_binary_eight.py) assigns frequencies as in the binary flow proof, balancing each pair of incident (corner, side) records against the opposite pair obtained by switching endpoints. It requires positive contact or a genuine symmetry across each cut of each label, the strengthened pentagon bounds above, and failure of all axis codes for the corresponding row. No rotational symmetry needs testing since a nonconstant word of prime length has no nontrivial rotational symmetry.

At each corner u of either species make a transition from the preceding side's contact (recorded at the start of that native side) to the current side's contact at u. Its frequency F sums all inducing sector frequencies with multiplicity. For each positive transition a→b at u in a trial solution, start at b on side u and proceed around this polygon along positive transitions at the remaining corners, stopping just before u. If a is unreachable, form the set R of reached states, keeping the side index as part of the state. Require F to be at most the sum of all transition frequencies at corners other than u leaving R. Every genuine occurrence of a→b must complete a closed walk of one lap, leaving R at least once. Counting each host proves the inequality up to boundary error. Thus this added inequality preserves all true limiting frequencies and excludes the trial assignment. Repeat up to 40 solver checks per case. Stopping with all positive transitions supported by closed walks does not imply a decomposition into crown frequencies.

## Replay and status

Use the locked environment (Z3 4.16.0), assertions enabled, one process at a time, no random input or wall-clock cutoff. Set Z3's resource limit to 2,000,000 for each check. The [transcript](../certificates/obtuse-binary-eight.txt) gives the row and surviving star count, then the row, zero-based trial and solver result. At a supported assignment the last two lines contain the exact excess values and positive triples with their frequencies. Earlier attempts at full split flows or an incorrect axis are discarded. No proof uses this transcript.

    mise exec -- conda run --no-capture-output -n arisearch bash -c 'for i in 7 8 9 10 11 12 19 20 27; do python research/searches/obtuse_binary_eight.py "$i" 2000000; done | diff - research/certificates/obtuse-binary-eight.txt'

Rows 8 and 9 stopped at the solver limit. The other seven gave supported assignments, including row 19 with eight positive triples, each of frequency 1/2. These are formal local data. The angular tests do not imply closure, and the walk tests do not impose reciprocal frequencies of whole crowns. A sharper next step on 19 would impose simultaneous contact frequencies for the two stars at either end of each seam and closed walks with these frequencies at both species, then attempt a flat quotient on the surviving angular loci.

## Row 19 has a further formal escape

The [small lift](../searches/obtuse_binary_19_lift.py) gives a conditional eight-face code covering this trial support. The eight required triples in global indices are

    0 1 10    0 8 11    1 7 8    2 6 7    2 9 10    3 4 5    3 6 9    4 5 11.

Each has excess sum one for the transcript's formal values. Pair the twenty-four side slots of two P and two Q faces as in the script, initially allowing self matches. Take two copies exchanging sheets on the marked pairs, including each self match. The script checks the resulting eight-face gluing directly with the same verifier as in the flow proof. An exhaustive search is unnecessary. The construction came from assigning each corner's two occurrences to separate copies and solving the sheet parity choices. The intermediate four-face data alone are not a surface certificate.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_binary_19_lift.py

Any actual closed shapes of this length pattern satisfying these eight equations admit a lattice tiling by the flat quotient argument. Metric feasibility of the locus is **unknown**. No actual tile pair or atlas geometry is claimed. For the next pass add this block to the axis codes before enforcing the stronger two-ended seam and crown frequencies. This removes the indicated trial support but leaves the row open.
