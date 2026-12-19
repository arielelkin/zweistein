# A quadratic budget for local angular variations

18 December 2026. **Internal proof awaiting hostile review.** Analytic, no priority claim. An alternative to high length rank tests. Even logarithmically slow cumulative changes in frame can violate this test. The result also works for purely combinatorial variations with no homomorphism on physical directions.

## Data

Use a finite set of genuine convex polygons tiling the plane. Arbitrary contacts and both hands are allowed. On each polygon P write its counterclockwise edges as ℓ_j u_j with u_j unit. Write J for positive quarter-turn. Choose real numbers b_j per indexed side and a length change m_j satisfying

    Σ_j d_j = 0,          d_j = m_j u_j + ℓ_j b_j J u_j .

Use m_j = 0 for unrestricted contacts. For whole-edge tilings m is allowed to be any function of numerical length. Set the change of interior angle at the corner between j−1 and j to b_(j−1) − b_j. Require that the changes sum to zero at every actual full star and every actual T fan of native corners. A sufficient finite test imposes this at all lists summing to 2π or π, respectively. A special case uses an additive homomorphism on unit directions as in [logarithmic orientation](logarithmic-orientation.md), taking b_j = H(u_j). No actual realization by a family of polygons is required.

For each P interpolate the d_j as successive displacements around the reference boundary, starting at an arbitrary value and interpolating linearly on each side. Extend piecewise affinely on centroid triangles with the mean of corner values at the centroid. Denote the resulting map by g_P. Put

    M_P = mean_P Dg_P,     t_P = tr(M_P)/2,     w_P = ((M_P)21 − (M_P)12)/2,
    a_P = area(P),         c_P = w_P² + t_P² − Σ_(i<j) det(d_i,d_j)/(2 a_P).

All are prototype data. The sum divided by two is the integral of det Dg_P, by signed area of the image boundary (triangulate and cancel internal edges). Subtracting w_P from every b_j of P normalizes w_P to zero without changing c_P, since this subtracts w_P J from the gradient. Neither the spin normalization nor its omission affects the test.

## Height and test

On each placed tile T of hand ε_T = ±1 choose a real number h_T so that

    h_T + ε_T b_j = h_U + ε_U b_k

across each positive-length contact between sides j,k. Such numbers exist and are unique up to a common shift. Indeed the dual graph of the planarized tiling has faces around the stars. A circuit around one star accumulates the sum of the angle changes up to an overall sign, since reflection both reverses order and negates b. Flat sectors contribute zero. This vanishes, and finite circuits split into simple ones each enclosing finitely many faces by local finiteness. The dual embedded by joining centroids through elementary side midpoints covers the plane with these faces. Write

    z_T = (t_P, h_T + ε_T w_P).

Let z(x) and c(x) be z_T and c_P on the tile interiors. There exist squares Q of arbitrarily large side with

    mean_Q |z − mean_Q z|² ≤ mean_Q c + o(1).                         (1)

More generally take any finite list of independent or dependent data sets (b,m). On a common sequence of squares the inequality holds for all linear combinations, with error o(1) uniform on the coefficient unit ball.

In particular, for a fixed physical radius L let V_L(x) be the variance of z on the disk of radius L centered at x, normalized by disk area. This is purely local because only differences matter. On the same squares

    mean_Q V_L ≤ mean_Q c + o(1).                                    (2)

Indeed replace the local mean in the variance by the mean on Q as an upper bound and interchange the integrals. The collar error is o(1) by the logarithmic oscillation derived below. A pointwise strict positive uniform gap V_L(x) − c(x) is thus impossible. The same holds for any strict uniform average gap on all sufficiently large squares. This detects variance over bounded neighborhoods with no assumption that the orientations themselves are bounded.

## Proof

On a placed tile with orthogonal frame O use the map O g_P in the tile coordinates (precompose by the inverse placement) plus h_T Jx. The boundary tangential derivatives agree across every contact by the defining relation for h and the length rule. The continuous global piecewise affine map f therefore exists up to translation by integrating boundary increments and filling tiles. Simple boundary cycles enclose finitely many tiles, so closure suffices. The resulting gradient has bounded symmetric part everywhere off the triangle edges. The mean conformal component on T, represented by half-trace and spin, is z_T. Its mean determinant is |z_T|² − c_P by expanding det(D + h_T J). This identity is exact and requires no bound on h.

For precision we give the compactness argument, since boundary integration of a growing height directly would lose the constant in (1). For each chord with displacement v the projection of the f increment onto v has magnitude at most C |v|², by integrating the bounded symmetric part, with the same conclusion along edges by continuity. Write that increment as s Jv plus an error parallel to v of size ≤ C |v|. Chord reversal preserves s. For a triangle of comparable side lengths and angles bounded away from 0 and π the three spins s differ by O(1), by summing increments and solving a two-by-two linear system. Thus at one basepoint a chord of length l and one of length 2l in the same direction have spins differing by O(1), via a perpendicular chord of length l. Any two equal-length directions there can likewise be compared using an intermediate direction making angles bounded away from 0 and π with both.

Normalize f on scale R by

    F_R(x) = ( f(Rx) − f(0) )/R − s_R Jx

where s_R is the spin from 0 to (R,0). On each fixed compact disk these maps are uniformly bounded and equicontinuous. To see the modulus, a chord of length δ≤1 in scaled variables has spin before subtraction differing from s_R by O(1+|log δ|), by doubling it up to unit scale. For unit chords in a fixed disk, connect their basepoints to 0 in boundedly many steps of lengths between one and two. Each such step is comparable at each endpoint to any unit chord via perpendicular comparison and the equal-length direction comparison. Longer chords in a fixed disk can be split into boundedly many shorter ones. This gives modulus O(δ(1+|log δ|)). At unscaled distances ≤1, neighboring tile heights differ by O(1) along bounded contact chains by packing and the contact equation, so unit chord spin at a point differs from its tile height by O(1). Hence on a disk of radius O(R) all h_T differ from s_R by O(log(2+R)). The same estimate applies on any translated square relative to its own chord spin.

The gradients DF_R are uniformly locally square integrable in the sense of bounded L² norms. In fact for a smooth cutoff η of compact support the determinant is the squared spin plus a uniformly bounded term, by the symmetric part bound. The identity

    det DF = ∂₁(F₁ ∂₂F₂) − ∂₂(F₁ ∂₁F₂)

tested against η² bounds the absolute value of its integral with this weight by C_η ||η DF_R||₂, using uniform boundedness of F_R on the support. Since |DF_R|² ≤ 2 det DF_R + C, the asserted bound follows. These identities apply to locally Lipschitz maps by smoothing.

Pass to a common locally uniform limit F along a subsequence and weak L² limits of gradients on compact disks. The determinant identity gives distributional convergence of the determinants to det DF by uniform convergence and weak convergence, with the same identity for F by local Sobolev smoothing. Write Z_R(x)=z(Rx)−(0,s_R). This field is the tilewise mean conformal component of DF_R. It converges weakly locally in L² to Z, the conformal component of DF, since averaging a smooth test function on tiles of diameter O(1/R) introduces o(1) error. Likewise |Z_R|²−c(Rx) converges distributionally to det DF by the tile mean identity and the uniform local L¹ bound on determinants. This convergence passes to integrals on each fixed square by sandwiching the indicator with continuous cutoffs, since adding a fixed constant makes these densities nonnegative and the limit absolutely continuous. For each such square S we get

    lim [mean_(RS) |z−mean_(RS) z|² − mean_(RS) c]
      = mean_S det DF − |mean_S Z|².

At almost every point the right hand side tends on shrinking squares to a nonpositive value, since det DF ≤ |Z|² pointwise by the two-by-two identity. Take a diagonal sequence with R growing fast enough that physical side lengths tend to infinity. For multiple data sets run this argument on the basis and pairwise sums, taking consistent linear choices of height and map origins. All quadratic coefficients converge by polarization, and the pointwise determinant bound holds for every linear combination at a common differentiation point. This proves (1).

## Scope

This proof applies at every length rank. At rank one the variations with m=0 still allow one unknown per side, modulo one frame per polygon, subject to closure and local angle relations. The space can vanish, e.g. if the full lists of star relations force every angle variation to zero. Purely rational angles do not themselves require imposing every formal star relation if some are geometrically excluded. Small height variance is necessary only. No periodicity or plane construction follows. The argument does not allow arbitrary m on mismatched edges because tangential derivatives could fail to match.

## Consequence for hierarchical constructions

Here is a use independent of searching for negative values of a local inequality. Suppose a tiling contains arbitrarily high iterates of a fixed primitive similarity substitution by finite polygonal patches on finitely many labels, possibly carrying extra marks. For this consequence use b_j = H(u_j) as above. Write the expansion as a positive scalar, recording all orthogonal parts on the child placements. Choose reference frames for all labels so the child rotation coefficients belong to the domain of H, enlarging the finitely generated direction group if needed. Include there the frame of the root of each iterate considered, or rotate each patch globally to bring its root to the identity. Assume the leaves have the prescribed native frames in that convention. Then **two descendants of the same label and same hand at equal depth inside one parent have equal H on their rotation coefficients**.

Indeed the proof above before taking limits gives a uniform bound on the variance of h on every square of side ≥1, by the local L² estimate applied at the square center and the bounded difference from the gradient spin. Therefore h also has uniformly bounded variance on every high supertile, using a containing square of comparable area and minimizing the mean-square deviation over constant centers. Heights within any supertile can be computed as H of leaf frame rotations up to a common additive constant by the contact equation, since its interior is connected. Global rotation merely shifts this constant and reflection negates differences.

Suppose two depth-k occurrences of the same signed label in a given parent have H difference δ ≠ 0. By primitivity, at some fixed positive depth d every parent contains a copy of that given parent, of either hand. Thus each parent has two descendants at depth K=d+k as above with height difference of magnitude |δ|. Sample a point uniformly by area in a supertile of depth nK, following its sequence of nested descendants K steps at a time. At each step, conditional on the path so far, those two distinguished choices have probabilities at least p>0 independent of n, by finite labels and fixed K. Their conditional means of eventual leaf height differ by ±δ since the two remaining subtrees have identical signed label and depth and differ by an overall rotation and translation. The variance of the conditional means at that step is at least p²δ² by the pairwise difference formula. Iterating conditional variance gives at least np²δ² at the root, contradicting the uniform bound. This proof assumes fixed deterministic dissection per label and does not apply to a free choice of dissection at each node.

For example, consider whole-edge leaves and the real linear system for m from the two closure rows per native polygon. If this coefficient matrix has full row rank, every H admits a solution. Two descendants as above must then differ by a rotation of finite order. Indeed a nontorsion quotient in a finitely generated abelian group is detected by some homomorphism to the reals (tensor the group with the rationals and extend a nonzero vector to a basis). For unrestricted contacts the analogous exclusion applies to H satisfying the closure equations with m=0. Thus a primitive hierarchy exhibiting two such equal-depth descendants of infinite relative rotation order must have an angular obstruction to the infinitesimal equations. Bounded drift per substitution level alone would miss this conclusion. It does not exclude hierarchies with finite relative rotations or with rigid angles.

## Restart

* For a proposed lower-rank pair, index sides even when lengths repeat. Compute a basis modulo constant shifts per polygon for the linear conditions on b and m. For partial contacts set m=0. Impose angle variations on a proved superset of actual full stars and T fans. A zero quotient ends this test for those conditions. With a nonzero quotient, evaluate c and z differences on bounded patches. For a finite candidate neighborhood list avoid disk integrals by using the tile containing x and a fixed finite set of translated points x+v with equal weights, including v=0. Inequality (2) holds for this discrete variance by the identical translation and collar argument. Average by polygon intersection areas for each local neighborhood. A uniformly positive excess over c on tile averages rejects that cover of neighborhoods. A failure to reject gives no extension.
* For a pinwheel-type recomposition, keep auxiliary marks as substitution labels and verify primitivity and determinism, including hand transport. Find equal-depth same-label same-hand descendants with relative direction q. Append q and all child rotations to the native group. Solve the real linear system for H and m with H(q)=1, including all multiplicative relations or verifying a proposed H directly. A solution kills the hierarchy under the indicated contact hypothesis. In the full row rank whole-edge case only infinite order of q needs checking. Failure to solve, nonprimitive components, or unknown contact type are blockers for this application. No individual pinwheel recomposition or new tiling is claimed.
