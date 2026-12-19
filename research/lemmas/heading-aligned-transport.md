# Two aligned same-hand headings with variable species

18 December 2026. Internal analytic proof awaiting independent review. Depends on the [exact turn and displacement formulas](heading-exact-seam-turn.md) and the [row interlacing and cut](heading-species-row-shifts.md). No computation or particular plane tiling.

In the two-active-species array suppose d_i=d_j differs from d_k, where k is the remaining slot. Align the native i and j directed headings, and use the notation of the displacement formulas. Thus A=m_i−m_k, B=m_k−m_j, V=A+B and here write C=A−B. **If ΔV≠0 the pair admits a periodic alternative.** This includes the projected midpoint resonances missed by the earlier obstruction. There is no partner species restriction.

## Seam rules

Use centered species signs −1,1 instead of bits, retaining x,z,x' and y,w,y' for the banks. This doubles all differences without changing homogeneous identities. Use left-to-right indexing throughout. Write L for the shift (Lx)(m)=x(m+1). The upper row is indexed by (x,z) with x'=Lx. The next lower row in its own lower-base indexing is (w,Ly), up to a common shift which we fix accordingly. Let ε be +1 if the upper order is i,j and −1 otherwise. It depends only on the hand. Interchanging i,j preserves C and negates V.

By real turns either x,y are both constant sequences or both vary. In the varying case the relation holds on the whole seam, so y=x for equal hands and y=−x for opposite hands. For equal hands the displacement identity gives

    (z−w) ΔV = −ε (x−Lx) ΔC.

For opposite hands projection onto the reflection axis e gives the same scalar identity with e components. Both identities hold even at stationary steps because y is known on the entire seam. For opposite hands projection normal to e gives

    2(V_0+V_1)_normal + (z+w) ΔV_normal / 2 = 0.

Indeed reflection adds the two bank expressions in this component, and the x,y contributions add to one copy of each species. This formula is independent of upper order after canceling the common sign.

If x,y are constant, the fixed relative map of the two banks compares a constant plus the vector V at species z with a constant plus an orthogonal image of V at species w, possibly negated. Thus either z,w are both constant or w=±z with a single sign along the seam, since ΔV is nonzero.

## Linear reduction

Work first with sequences modulo addition of constants, denoting their classes by the same symbols. A nonzero class of a centered binary sequence has a unique centered binary representative. Write

    S_c(X,Z) = (Z+c(1−L)X, LX),    T(X,Z)=(Z,LX).

All operators commute with common shifts and are invertible. We show that, up to common shifts, signs on each component and interchange via T, the row pairs lie on a single orbit S_c^n for c in {−1,0,1}, visiting a consecutive set of integer exponents.

* If e·ΔV is nonzero put c=(e·ΔC)/(e·ΔV). A varying seam forces c in {−1,0,1} by a changing step. If all seams are constant there are already finitely many rows. On varying seams the next pair is
  (z+ε c(1−L)x, σ Lx), where σ is +1 for equal hands and −1 for opposite. Normalize a row as X=p x, Z=q z for signs p,q with pq=ε. For the next row take p'=q and q'=σ p, satisfying p'q'=σε as required. The normalized transition is exactly S_c. On a constant seam x=y=0 in the quotient and w=±z, so choose p' to absorb this sign and q' to satisfy the new product constraint. This still gives S_c. These choices can be made in either direction from any starting row.
* If e·ΔV=0 use c=ΔC_normal / ΔV_normal when an equal-hand varying seam occurs, and c=0 otherwise. Again c belongs to {−1,0,1}. On an equal-hand varying seam the map is S_{ε c}. On an opposite-hand varying seam the normal identity gives z+w constant, hence the map is −T in the quotient. Constant seams allow either common sign times S_{ε c} for equal hands or times T for opposite hands since x=y=0 there. Normalize common signs successively. Take the starting hand to have ε=+1 by interchanging i,j if needed. Rows of this hand now have form S_c^n applied to the starting pair up to shift. Rows of the other hand have form T S_c^n, since
  S_{−c} T = L T S_c^{−1} and T²=L.
  Thus equal-hand steps increase or decrease n by one according to the hand, and switches leave n unchanged.

If only finitely many normalized pairs occur up to shift, there are only finitely many actual rows up to shift, including signs, hands and constant representatives. The repeated-row cut then supplies the period. This covers c=0. For c=−1 conjugating by (X,Z)↦(X,−Z) changes S_{−1} to −S_1, so it remains to consider a consecutive unbounded set of exponents for S_1.

## The binary orbit

Write (X_n,Z_n)=S_1^n(X_0,Z_0) in the quotient. Then

    U=X_n+Z_n,       W_n=Z_n−LX_n,       W_{n+1}=−L W_n

with U independent of n. If X_n=0 at two distinct exponents then W_n=U at both, hence W has finite orbit under −L. This gives finitely many pairs. Indeed for any fixed U,W_n two possible X_n differ by a class in the kernel of 1+L, represented by a 2-periodic sequence. Differences of centered binary representatives take only the values −2,0,2, so there are finitely many such differences. Then Z_n is fixed in the quotient as well.

Otherwise restrict to an infinite integer ray where neither component vanishes, using Z_{n+1}=LX_n. On this ray the unique centered binary representatives satisfy the S_1 equations **exactly**. For detail, each edge between consecutive exponents is visited at some equal-hand transition in the second reduction, or at an ordinary transition in the first. Its two components are nonconstant, so it comes from a varying seam. The formulas on these transitions used no additive constants. The sign normalization, powers of T, common shifts and the conjugation for c=−1 all act on the centered representatives exactly, as does the inverse identity above. Thus each such edge gives the exact equation between its unique representatives.

For a pair of these representatives interleave the centered signs

    (−1)^m X_n(m),   (−1)^{m+1} Z_n(m)

in increasing m. Their successive differences are I(m)=(−1)^m U(m) and J_n(m)=(−1)^{m+1}W_n(m). The first sequence stays fixed and the second shifts by one per exponent, so nonzero entries alternate for every offset in a half-line.

To conclude without assuming recurrence of the original orbit, recenter the actual array horizontally by even shifts to a minimal orbit closure of its row-zero pair under even shifts. This can be done **before** the linear reduction, retaining the seam types, normalizing signs, common shifts and exponent walk as additional fixed data. All chosen linear identities modulo constants persist under limits, since constant sequences form a closed space. The exact identities on originally varying seams persist too. A seam originally constant remains constant. Hence the preceding alternative with two zero classes still applies in the limit, and otherwise every edge of the remaining ray has the same exact identities as above. The normalized starting pair and every fixed integer iterate are recurrent under even shifts since the operators and their inverses commute with these shifts and use finite windows. When using conjugation choose the starting exponent zero for these iterates.

Thus J at the start of the ray recurs in both directions. As in the row interlacing proof, any forbidden finite alternation at an arbitrary offset can be moved into the half-line by recurrence of the J block. If I,J are both nonzero, each has only one nonzero sign opposite to the other, and between consecutive occupied I indices at distance h every h-window of J contains exactly one occupied index. This makes J periodic. If J vanishes, its orbit is already finite. In both cases the kernel argument gives finitely many pairs. If I vanishes, then Z_n=−X_n on the ray and S_1 simply shifts the pair and negates it, giving finitely many pairs up to shift on the whole orbit by invertibility. The repeated-row cut now proves the claim.

The exceptional ΔV=0 case is not settled by this argument. The displacement of a constant bank then loses all information about the intervening species.
