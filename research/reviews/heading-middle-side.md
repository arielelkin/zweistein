# Hostile review of the same-hand middle slot

18 December 2026. **Verdict valid** for [the stated progression](../lemmas/heading-middle-side.md). Depends on the cited array, turns, fixed-slot, row and middle-base arguments. No computation.

I checked orientation and parity, including reversing the enumeration of i steps. Equal hands give lower contribution 2(y−w)+(w−y'), while opposite hands give −(y−w)−2(w−y'). Reduction modulo two aligns exactly the species-change bits on i steps. Unbounded zero gaps give an all-preserving limit, where the fixed-slot exception is impossible since the two gaps differ by strictly less than a full turn.

With q=1 substitution gives y=1−x' for equal hands and y'=1−x' for opposite hands. With q=0 the respective differences or sums propagate. Bounded gaps suffice to propagate from the next or previous one, including arbitrarily irregular positive-gap patterns. Interchanging banks and reversing both hand signs preserves the left-to-right step order on each of the two interchanged rows and their i pairing. Hence on aligned i words the opposite-hand version of the equal-hand map is indeed its partial inverse. Complement preserves the relations, and no global surjectivity of this map is required.

A long uniform-hand limit allows any base because every transition is a half-turn in the formal triangle plane. Otherwise a shortest run exists and the flanking rows in the proof exist on both sides. The inverse composition works also for an isolated row. At distance two each repeated row still has its own uniform centroid collar and the intermediate row still joins their facing sides. There is no need to glue adjacent rows.

No defect or repair. This complements the middle-base case and does not address equal lifted differences.
