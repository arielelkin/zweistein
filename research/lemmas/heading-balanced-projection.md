# A balanced binary strip array and a rational periodic replacement

18 December 2026. Internal analytic proof awaiting independent review. Depends on the [triangular development](heading-two-species.md), [midpoint calculation](heading-species-midpoints.md), [row cut](heading-species-row-shifts.md) and [six-tile realization](heading-array-realization.md). No computation or particular plane tiling.

Assume directed selected headings coincide between species after a rotation. With k as remaining slot and e its directed native unit tangent, put the two k midpoints at zero. Let u,v be the differences between species in native i,j midpoints respectively. Assume

    e·u = e·v ≠ 0,       u ≠ v.

Then the pair admits a tiling with a nonzero translation. This permits arbitrary partner choices and arbitrary row hands.

## The row data

Suppose no periodic alternative exists. Number rows downwards by n. Use the seam comparison x,z,x' on the upper bank and y,w,y' on the lower from left to right with primes denoting the shift L by one, so x'=Lx. The upper row in lower-base order is (x,z) and the next row in its own lower-base order is (w,Ly), choosing origins accordingly. Use ordinary species bits. Write

    F_n=x+z,     G_n=z+Lx.

These are sums on consecutive steps without any hand multiplier. The equal-hand vector comparison forces the sums at each slot to agree, since u,v are linearly independent (their equal nonzero projections and unequal vectors suffice). Hence on an equal-hand seam

    F_{n+1}=F_n,       G_{n+1}=L G_n.

For opposite hands projection on e gives x−y=x'−y', so y=x unless x,y are both constant. Write u_N,v_N for the components normal to e. The normal component of the displacement from one k midpoint to the next in the initial upper frame is

    2c + u_N(x+z) − v_N(x'+z),

where c is the normal coordinate of the i midpoint minus that of the j midpoint on species zero, naming the first upper step i. The lower bank has the same step order and its normal component is reversed. Adding both expressions gives zero. Since u_N≠v_N, if y=x we have

    z+w = C − a x − (2−a)x',       C=−4c/(u_N−v_N),    a=2u_N/(u_N−v_N).

Interchanging i,j leaves C unchanged and exchanges a with 2−a. If x,y are constant then z+w is constant as well.

## Removing exceptional seams

First recenter horizontally at a minimal shift orbit closure of the **entire marked array**, keeping all row words and hands, by the same selected graph compactness as in the row theorem. As this is a compact product of finite alphabets, minimality makes each fixed row word uniformly recurrent. In particular every nonconstant binary row component contains both 01 and 10. By the mirror seam argument at most one seam has opposite hands and y=x, w=z. Consider a ray avoiding it. Call a row exceptional if x has period dividing two. On an opposite-hand seam with nonexceptional upper row both 01 and 10 occur in x and at least one of 00,11 occurs. These facts give integers C,a, since all the corresponding z+w are integers. Also C lies between 1 and 3 by adding the two mixed cases. When C=1 or 3 the mixed cases coincide at 0 or 2, forcing a=1. When C=2 the options are a=0,1,2. Either outer option forces z+w always zero or two and thus w=z, excluded. Hence on these seams

    F_{n+1}=C−F_n,       G_{n+1}=C−L G_n.

On an exceptional opposite-hand seam both x,y are 2-periodic and so is z+w. Thus the same update holds modulo addition of 2-periodic sequences. Consequently on the whole ray F_n and G_n agree modulo such sequences with a common sign times F and L^n G for a fixed pair F,G, resetting the origin of n if needed.

If two rows are exceptional then G_n−F_n=Lx−x is 2-periodic there. Subtracting in this quotient gives a nonzero shift h such that L^h G−G is 2-periodic. Boundedness implies L^(2h)G=G by iterating the shift 2h. This alone gives only finitely many row data up to shift, since the bounded integral 2-periodic errors take finitely many values. Each pair F_n,G_n determines the species up to an initial bit by the displayed difference identity. Including hands and phase gives a repeated row, impossible.

We can work on a downward infinite ray avoiding both kinds of exceptions (start below the possible mirror, then below the possible exceptional row). Every update is now exact. If either initial sequence is periodic, only finitely many pairs occur up to common shift, by the same reasoning, so assume both are nonperiodic. The proof below uses offsets of both signs. To ensure this, recenter vertically deep on this ray, retaining rows and indices by the selected graph compactness of the row theorem. Every fixed seam retains one of its exact updates and its hand change. This gives a full array with those identities for all n in Z, whether or not new exceptional rows appear. Also take a minimal horizontal orbit closure of its row-zero pair, so this pair is uniformly recurrent (each occurring finite factor has bounded gaps). The seam updates persist. In either limit periodicity of even one of the two sequences again gives a repeated row, so both remain nonperiodic. In particular with F=F_0 and G=G_0 we have

    (F_n,G_n) = (F,L^n G) or (C−F,C−L^n G),

with the second choice exactly for the opposite hand to row zero. If no hand change occurs only the first choice is used.

## Balanced words

For every positive integer h, let the window sums of F and G have respective ranges R_F(h), R_G(h), measured as maximum minus minimum. Any pair of h-windows occurs together at some offset n. Their sums differ by at most one since G_n−F_n=Lx−x. Thus the sum of the two ranges is at most two. Neither range vanishes by nonperiodicity (subtract consecutive window sums), so both equal one. The two sets of sums are identical since every cross difference is at most one. For h=1 the common alphabet is either {0,1} or {1,2}. If necessary complement both species globally to reduce it to {0,1}, replacing C by 4−C.

There is a common slope α in (0,1) such that each length-h count equals floor(hα) or ceil(hα). Here are details. Take any subsequential limit of initial segment averages of F. Partitioning these initial segments into h-windows shows hα is between the common minimum and maximum. In fact it lies strictly inside. Each extremal window occurs with bounded gaps by recurrence, so averaging over all sliding windows instead of disjoint windows gives strict inequalities, since the endpoints cost only bounded error for fixed h. Hence α is irrational and both counts are as claimed.

We spell out the phase representation. For F write P_m for its partial sums from 0 to m, with negative sums for negative m. All pairs of numbers P_m−mα differ by strictly less than one by the count property. With f their supremum we have

    P_m ≤ mα+f ≤ P_m+1.

The floor formula P_m=floor(mα+f) holds except possibly where mα+f is an integer, at most one index. Similarly take g for G. Thus at all ordinary positions F(m) is the indicator that t={mα+f} exceeds 1−α, and G(m+n) uses the phase {t+δ_n} with δ_n={g−f+nα}. Braces denote fractional part. Boundary ties can be ignored in the finite pattern argument below.

For 0<δ_n<1 the prefix difference for L^n G and F is, up to a constant, the indicator H of t>1−δ_n at ordinary positions. Both values occur by density of irrational rotation. Therefore x=H in the first update choice, x=1−H in the second, by binary values and the difference identity. In the first choice z=F−H is binary only if δ_n≤α. In the second z=C−F−1+H. Since C−F must lie in {0,1,2}, if this choice occurs C is either 1 or 2. For C=2 it requires δ_n≤α (on H=1,F=0 it would give two), and for C=1 it requires δ_n≥α. Density of the δ_n forces the second choice to occur and forces C=1. Thus off ties the full formula is

    h = [δ_n > α],                 hand = row-zero hand times (−1)^h,
    x = H if h=0 else 1−H,         z = |F−H|.

All statements here concern ordinary positions, avoiding phase equalities. The prefix comparison is global up to a constant even when an exceptional floor index exists, because the exact partial sums were used first.

## Rational replacement

Choose a rational α' strictly between zero and one sufficiently close to α. Use the same displayed formula everywhere with arbitrary intercepts f',g' avoiding all ties for the now finite sets of phases. This produces a horizontally periodic array of species and hands. We justify that all its face lists occur in the source.

A face list uses only two neighboring rows and boundedly many adjacent columns in the (x,z),(w,Ly) indexing. Its data away from ties depend solely on signs of a finite collection of strict affine inequalities in t,δ and the slope, with integer coefficients. Indeed one needs only values t+rα, δ+sα for fixed integer offsets r,s, their integer parts, and comparisons after reduction modulo one. Include 0<t,δ<1. Finitely many floor choices suffice for slopes in (0,1). For each sign pattern the set of slopes for which some t,δ realize it is an open interval with rational endpoints or empty, by eliminating the two real variables from strict rational linear inequalities. Thus near the irrational α all finitely many feasibility answers are unchanged. Choose α' in that neighborhood. Every pattern used at α' therefore occurs on a nonempty open set of (t,δ) at α. The actual source phases {mα+f}, {nα+g−f} are independently dense as m,n range over integers. They meet that open set away from all finitely many relevant ties, so the list indeed occurs. Whole-slot order is fixed by the row hands, so this comparison includes indexed incidences.

The six-tile realization lemma now supplies a periodic tiling, a contradiction. This is an existence argument for a replacement array, without specifying a new concrete polygon pair. It leaves equality of all three midpoint projections outside this test.
