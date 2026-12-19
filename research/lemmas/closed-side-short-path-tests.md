# Additional short-path tests in the equal-spread case

18 December 2026. **Internal proof pending independent review.** Analytic supplement to the [three-edge path argument](closed-side-three-edge-paths.md), with the same hypotheses, notation and periodicity implication. Index the four native triangles by i and denote by i' the other triangle of that species. In the following tests A_i,B_i,C_i are lengths and α_i,β_i,γ_i the opposite angles. No distinctness of the lengths is assumed except where stated.

* A path of length two requires some i for which **both** A_i and B_i belong to the set of four C values. The bend belongs to a double run. The two sides opposite it are single runs since its endpoints are ends of the path.
* If the two single runs facing each other on a path of length one are copies of the **same indexed side** C_i, a triangle j must satisfy

      {A_j,B_j} = {B_(i'),C_(i')},     γ_j = π − α_(i'),

  with multiplicities. In particular j differs from i' and

      C_j² + A_(i')² = 2(B_(i')² + C_(i')²).

  Indeed the side C_i joins the transition of kind s and a transition of kind r or t. Its adjacent sides are C_(i') and B_(i'), respectively. Two copies of the same indexed side in the same path color have equal hand since a hand change exchanges colors for each indexed side, and the species fixes the cyclic order. Their directed boundaries traverse the seam oppositely. Thus at either end the third tile meets a C_(i') and a B_(i') with its double run. At the two transitions the exterior turns add to π−α_(i') by the triangle gap across C_i. This sum must equal the interior angle γ_j at the third tile's double run. The length identity now follows by the cosine law.
* More generally an isolated path using C_i and C_h requires C_i=C_h and both C_(i') and C_(h') among the A,B lengths. Indeed each of the two s corners abuts a monochromatic corner across the other-color seam. This statement concerns an isolated one-edge component only.

Thus when the four C lengths are distinct the first two tests alone can certify absence of both short lengths. They can be used separately or combined with the angle-sum test. When C values repeat, the second test only concerns like indices, and one must retain unlike indices unless another test excludes them.

A further necessary condition for **any** such equal-spread tiling is that at least one C value per species belongs to the A,B lengths. In fact if C_i is absent from the A,B lengths it must meet a single run, hence be an isolated path edge, forcing C_(i') into the A,B lengths. Here a pair of meeting single runs is necessarily isolated since neither has a monochromatic corner at either end. Neither species may be omitted by hypothesis.

The tests are local necessities. Passing them gives no extension assertion or example.
