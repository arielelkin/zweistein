# Independent review of symbolic bank packing and forced rotation order

18 December 2026.

**Valid as a necessary condition for the specified persistent mixed witnesses.**
The modeled angle chart is the first-quadrant unit circle with sine greater
than cosine and cosine different from 1/2. I checked the native directions
by successively applying exterior turns in each word. The pose has the
correct tangent and inward normal on both banks, including when the source
atom runs backward. The indexed root itself is omitted from pair checks:
opposite-bank tiles lie on the opposite side of the root line, and the
other same-bank tile is separated from the root by the perpendicular at
their right join. For selected pairs, coincident geometric pentagons
have the same cyclic vertex list up to reversal and shift. Otherwise
convex polygon separation is detected by weak projection separation
along an edge normal. Exact specialized projection tests and symbolic
guard predicates implement the same criterion. The guard excludes only
assignments that select both contributing banks (or just one bank when
both poses come from it).

I attacked omitted root collisions, reversed atom orientation, the
strictness of the bank-prefix test, polygon coincidences, and Sage/Z3
arithmetic at the specialization step. Strict prefix mismatch follows
from the exclusion of opposing coincident right joins on a maximal
two-bank run. I independently replayed both controls with flow enabled,
obtaining SAT in round zero for each. Certificate transcripts contain
statuses rather than exact SAT model assignments or independently
checkable UNSAT proofs. Timeout outcomes are machine-dependent. The
SAT status concerns the encoded relaxation only. In particular chosen
end labels need not match outgoing rays, and the separately feasible
mixed flow need not use the banks selected in the packing model.
No repair to the mathematical claim was required.

**Valid under the universal indexed-implication assumptions** for
the rotation-order obstruction. Iteration of a closed walk is valid
because the target has the source state. Even if the chosen interior
disk center happened to coincide with the rotation center, the first two
disk images would overlap, contradicting distinctness of the tiles.
Distinctness for all powers below the order follows from the unique
alpha vertex and the distinct interior centroid. The shortest chord
calculation therefore applies. In the handedness lift, multiplication
is of the form (phi,h)(psi,k)=(phi+h psi,h k), giving the signed
exponent in the lemma. The integer potential argument needs strong
connectivity in the **lifted** graph and works there by appending
return paths. Infinite order and nonzero exponent at irrational
b/pi then preclude every occurrence of the base. Compactness
is used only for the stated conditional finite-exception argument
where the rotation stays away from identity and the inscribed
radius is bounded below. A useful qualification for implementations
is that existential or alternative successor edges cannot be used as
universal implications. No repair to the mathematical claim was required.
