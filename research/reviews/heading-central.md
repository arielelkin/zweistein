# Central normal changes u and −u

18 December 2026. **Valid** for both [odd](../lemmas/heading-central-odd.md) and [even](../lemmas/heading-central-even.md) cases under their stated array and realization dependencies. No repairs. This audit does not independently establish those dependencies.

In a counterclockwise tangent frame the normal component has no hand factor, since the reflected traversal reverses the tangent as well as reversing orientation. The first step contributes 2c_i+u(x+z) and the next step contributes −2c_j+u(z+x'). The other bank reverses the initial normal, and reverses the step order exactly for equal hands. This gives both stated equations including the factor four and sign. With no switch the one-hand projection applies. With a switch the bounds, integrality and species complementation follow by substitution.

I checked the equal-hand exceptions. Copying constant triples repeat everywhere. Complementation with equal endpoints forces opposite intervening bit upstairs and the original endpoint downstairs, so the same upper triple recurs after toggling the base parity. For C=1 each interval has one equal base with both bits zero and both intervening bits zero. The other base is complemented. Thus only residue-class complements are needed even with arbitrarily many switches. For C=0 all-zero switches repeat with alternating hands, using left-right reflection to obtain either step order. For C=4 the substitution into the middle-base equation cancels constants in equal hands and gives exactly the reflected total in opposite hands. The subsequent difference argument needs only that equation for binary words. The checkerboard contributes a finite phase when converting back.

I tested whether decoding the masks accidentally authorized a nonphysical permutation. A list with upper order d, switch f and banks U,V is equivalent under left-right reflection to (1−d,reverse U,reverse V), and under bank exchange to (d XOR 1 XOR f,V,U). These preserve indexed lists up to simultaneous reflection of geometry or direct traversal, and generate the complete four operations used. The C=3 equal-base parity alternates, so both classes distinguished by its side XOR d occur. For C=2 one switch type suffices.

[Independent verifier](heading-central.py) runs with

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/heading-central.py

It enumerates the 256 binary choices of d, f and six bits for each C in 2,3. It tests the actual sums, removes equal-hand exceptions, forms orbits directly and joins consecutive lower triples on overlapping bits, including wraparound. It tests precisely the widths and all masks of the source via simultaneous bitset fixed points, with no seed or timeout. Output was

    2 [7936, 3392, 1095, 198, 0]
    3 [12544, 2693, 632, 551, 63, 0]

Open intervals leave outside bits free. On a wrapped cycle, returning to the same base parity and upper order restores both incidence phases, and every seam is authorized by source lists. This justifies both directions needed in the elimination. No implication about arbitrary masks being geometrically realizable is used.
