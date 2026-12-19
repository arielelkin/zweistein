# Three selected contacts without the common-neighbor test

18 December 2026. Internal analytic proof awaiting independent review. No computation or priority claim.

## Statement

In [the three-heading theorem](private-triple-heading-period.md) and its [overhang extension](private-triple-heading-overhang.md), discard test 3. In test 2 it suffices to check for every pair of distinct slots i,j that

    t_i−t_j is outside D, and at least one of t_i−s_i, t_j−s_j is outside D.

Keep test 1. Thus in an indexed plane tiling by finitely many convex polygons, three chosen sides on a uniformly present species A, each meeting only the same slot of A across positive contacts, imply a periodic alternative under these two heading conditions. The clean-disk qualification of the overhang extension is unchanged. For clarity all quantities are in R/πZ. With p_i the three side headings, put s_i = Σ p_k − 2p_i, t_i = Σ s_k − 2s_i, and D the set of six ordered differences of distinct s slots, required distinct and nonzero by test 1.

## Connectivity

In any such indexed tiling, even prior to removing overhangs, all A tiles belong to one connected component under the three selected contacts. For this part only pairwise nonparallelism of the three slots is needed, and every selected contact must satisfy the matching condition.

Indeed let u_i be the directed native unit vectors. Choose nonzero real λ_i with Σ λ_i u_i = 0, possible by pairwise nonparallelism. For each component integrate physical unit tangents times λ_i per whole selected side i of its tiles, prorating for fractions and using zero elsewhere. The increments agree on contacts because the same slot on opposite sides has identical length. They close on each tile. The resulting signed area on each component tile is det(λ_1 u_1, λ_2 u_2)/2, indexing in native cyclic order. Both physical reflection and reversal of traversal change sign, hence the value is constant. Postcompose by a fixed reflection if needed for positive sign.

Apply the proof of [closed groups](closed-side-groups.md), through its joint density conclusion, to these maps. To detail its hypotheses, the finitely many triangle-cone models up to isometry give uniform Lipschitz bounds, each map is constant on inactive tiles, and its integrated determinant on each active tile is the same positive constant. Every nonconstant boundary increment faces another active tile. Thus the graph-ball count there works with the sum of absolute λ_i in place of the perimeter bound. The rescaled limits have the same derivative bound by active density and determinant lower bound by a positive multiple of active density. The noncollapse proof therefore gives almost everywhere invertibility for either of any two component maps in simultaneous limits. On disjoint components all mixed scalar Jacobians vanish on every tile, so also in those limits, impossible. Convexity of the image boundary in the original order and positivity of individual coefficients are unnecessary.

## Restricting flips

Use the overhang proof to obtain a whole-match tiling on the three slots, assuming no periodic alternative. Use the heading maps, rescaling, and common Lebesgue point of the three-heading proof. Through the first paragraph of its section on at most two states, only test 1 was used. In particular every positive-density A state has three active labels with nonzero row spaces, and any pair among its three spaces admits independent rows. Nonzero spaces whose labels differ outside D coincide as lines. Take the clean limit described in the section on passing from densities to a plane tiling, keeping **all** positive-density states as allowable. That extraction only needs a single positive anchor state and finite possibilities in each fixed-radius disk from that anchor. All A states in the resulting plane tiling obey these row-space constraints simultaneously.

Make a graph on the realized A states (hand, shifted heading). Use as edges the actual transitions across the three slots. It is connected by the connectivity just proved, applied to this limit tiling. Half-turns are loops. A reflection at slot i from a state (ε,h) goes to (−ε,h+2εp_i). In the coordinates q ↦ ε(q−h) the starting label triangle is S = {s_1,s_2,s_3} and this neighbor replaces s_i by t_i, keeping the other two labels. This normalization preserves the difference test since D = −D.

Suppose two distinct reflection slots i,j occur from this same state, possibly at different copies. Then both t_i and t_j have nonzero spaces. By the weakened test 2 these coincide as lines. Suppose by symmetry that t_i−s_i lies outside D. Then s_i also has this same line, impossible since the j-neighbor contains both s_i and t_j with independent rows available. (Test 1 ensures t_j differs from both retained labels.) Thus at each state at most one reflection slot occurs. Each reflection transition is its own inverse with the same slot. A connected graph of this form has at most two states, with at most one common reflection slot throughout. On the other two slots every A has prescribed half-turn neighbors. The [prescribed-neighbor theorem](three-forced-neighbors.md) yields a nonzero translation in an admitted tiling, as claimed.

This argument does not infer indexed matching from lengths in unrestricted tilings. It constructs no particular new tiling.
