# Distinct normal midpoint shifts with a noncentral base

18 December 2026. Internal analytic proof awaiting independent review. Depends on the [two-active-species array](heading-two-species.md), [midpoint projection](heading-midpoint-projection.md), [middle-side evolution](heading-middle-side.md), and [row cut](heading-species-row-shifts.md). No computation or particular plane tiling.

Assume directed selected headings coincide between species after rotation, i,j are same-hand slots and k is the remaining slot. Align the k midpoints at zero. Suppose the i,j midpoint changes between species are normal to the native k direction, with respective signed components u,v. If

    u,v are nonzero and distinct,     u+v ≠ 0,

then there is a periodic alternative. In particular three distinct shifts need be checked here only when k is not their midpoint.

## Opposite-hand seams

Suppose no periodic alternative exists. As in the [balanced proof](heading-balanced-projection.md) first pass to a minimal horizontal orbit closure of the entire array, ensuring uniform recurrence in every individual row and every pair of rows. Use its notation x,z,x' above and y,w,y' below, x'=Lx for left shift L. On an opposite-hand seam put P=x+y and Q=z+w. The normal equation from the midpoint calculation reads

    Q = H−P+r(P'−P),       r=v/(u−v),

with H a constant and the first upper step named i. This follows by adding the two displacement formulas in their own frames, since the reflected normal reverses. Interchanging the step order replaces r by −1−r. Here r avoids 0,−1,−1/2.

We claim P,Q have a common period of 1,2 or 3. Draw transitions p→s of P on the alphabet {0,1,2}. Every occurring edge lies on a cycle by recurrence. If r is a positive integer an increasing edge forces H≤2, because Q=H−p+r(s−p)≤2, p≤1 and r≥1. A decreasing edge forces H≥2 by the reverse bounds. Equality requires both kinds of edge to start at 1, impossible on a nonconstant cycle. For r≤−2 integral use reversed indexing with r replaced by −1−r, shifting Q at the same time. Therefore integral r forces P constant.

Otherwise two different successors from p require their difference times r integral. Hence they must be 0,2 and r a nonintegral half-integer. A self-loop at 0 or 2 would require integral H, and then only even jumps are possible. A cycle using both directions of the jump 0↔2 requires |2+4r|≤2 by subtracting the two Q values, impossible here. If H is nonintegral in the branching case, all jumps are odd, so both cycles 1↔0 and 1↔2 are required. The four values of Q−H are r,−1−r,−1+r,−2−r. Their range is 1+|1+2r|>2. Thus no branching is possible. The deterministic recurrent walk is a single cycle of length at most three. Q has the same period by its formula.

When P is nonconstant at most one residue per period has P=1. There cannot be Q=1 at both that index and the preceding one. Indeed writing a,b for the preceding and following P (each 0 or 2), equality of these two Q values gives

    (1−a) + r(2−a−b) = 0,

which is impossible unless r=−1/2. Consequently either P and Q never equal one simultaneously or P' and Q never equal one simultaneously.

## Nonarithmetic shifts

First assume u,v,0 are not in arithmetic progression. Write I,J for the two sequences of species sums across i,j steps in every row, each read left to right. At an equal-hand seam the two sequences are transported without change at the aligned steps. Indeed the scalar equality there is u times the difference of the i sums equals v times the difference of the j sums. The two coefficients and their difference are bounded by two, since the intermediate species cancels in subtracting the coefficients. As in midpoint projection, a nonzero relation would force an arithmetic progression.

At opposite hands, at corresponding steps the two i sums add to P+Q or P'+Q, and the same holds for the two j sums. These are 6-periodic. Thus each of I,J throughout the array separately belongs up to shift to a finite list, namely its initial sequence up to sign and a bounded integral 6-periodic correction. All shifts here are by whole pairs.

If infinitely many switches have nonconstant P, some infinitely many of their upper rows can be recovered up to shift from just one of these two sequences and finitely many choices. Indeed outside the residues with P=1 the bit x is fixed, and outside those with Q=1 so is z. By the last observation above, one of x+z or z+x' has at most one unknown summand at every position. Whichever it is, the other bit can be recovered. The P,Q templates and their relative phases with the shift have finitely many choices. Thus these rows repeat with hand and phase, a contradiction.

We are left on a downward ray with P,Q constant at switches. If infinitely many switches have either x or z constant, the other component is read directly from one of I,J, again giving repeated rows. Otherwise drop a finite initial segment. Each remaining switch now has P=Q=1, and its lower row word is the complement of the upper word when indexed by corresponding i pairs.

## Arithmetic shifts with i or j in the middle

The only remaining coefficients are r=1 or −2, with P,Q constant at every switch by the integral case. Name the middle slot i. At equal-hand seams use the checkerboard species transformation of midpoint projection, so the scalar equation becomes precisely the middle-side turn relation. Thus the bit recording a change of transformed species across i is copied at corresponding steps. Equivalently this bit records equality of the original species. At switches x+y and z+w are constant, so each component below is obtained by either preserving or complementing the corresponding component uniformly (if the component is constant any target constant is possible). Hence this bit sequence is copied or complemented throughout the array up to an index shift.

If infinitely many switches have one constant component, the bit sequence plus that constant recovers the other, giving repeated rows. Otherwise on a downward ray all switches complement both components in the original bits. Between switches propagation of the transformed bits follows the equal-hand uniqueness proof of the middle-side argument. Here are details concerning possible zero gaps. The horizontal minimality makes the change sequence either identically zero or have bounded gaps between ones. In the zero case each transformed i step has equal species and the j differences are transported by the remaining nonzero coefficient. In a row with both components nonconstant these differences fix the whole row. Equivalently the data I,J on the original bits are both transported across these equal-hand seams. In the bounded-gap case the middle-side recurrence determines the next row uniquely in both directions. The choice of checkerboard phase introduces no ambiguity, since its change complements both row words in the transformed equations.

## Reversing runs

For completeness the following precise cancellation covers both cases. Long runs of constant hand would give an all-same-hand array by vertical recentering and hence a periodic alternative by midpoint projection on an arbitrary axis, using distinct vectors. Thus on the ray hand runs have bounded lengths. In the nonarithmetic case encode each row at its i pairs, which fixes the j index phase, and use I,J as data. Each equal-hand transition simply translates the two sequences separately by the slot alignments, and the other hand has the inverse alignments. Switches complement the sums (s↦2−s) in place. If there are rows undetermined by I,J, all their step sums are one, making the words alternating. This already forces repeated rows since the sequences remain one under all transitions. Otherwise the data determine the entire word.

In the arithmetic case index the same way. On a switch the geometric checkerboard phase at corresponding i pairs reverses. Therefore the transformed words are identical on either side since both original components complement. The transformed change sequence is fixed along the ray. If it is identically zero the same I,J argument applies, since the corresponding equal-hand slot sums are transported. Otherwise use the reversible equal-hand maps of the middle-side proof, which are mutual inverses at opposite hands.

Choose a shortest run occurring infinitely often sufficiently far down the ray that both neighboring runs are at least as long. In its length h there are h−1 inverse steps canceling the preceding h−1 forward steps. The two switches cancel on sums and preserve the transformed words, respectively. Thus two rows at distance 2h repeat with the same hand and phase, including checkerboard phase for transformed words, contradicting the repeated-row cut. This proves the claim.

The excluded arithmetic case u+v=0 can have nondeterministic P transitions and is not settled by this argument.
