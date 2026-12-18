# Independent audit of the short binary (5,7) exclusions

18 December 2026. **Verdict valid** for the [seven pilot words](../lemmas/obtuse-two-short.md).

I checked the reduction against omitted species, chirality, partial edges, repeated angles and native frame ambiguity. The full- and half-turn tests force trivalence and whole sides even for arbitrary contacts. A bounded-width boundary strip contains only linearly many tiles by the common diameter and positive area bounds. The two incidence and angle identities force equal leading species counts. Connectivity through edges follows by perturbing finite paths to avoid vertices. Thus a mixed seam supplies a mixed crown on each species.

I independently enumerated the simultaneous-renaming and dihedral orbits beginning with the label 0 and checked the crown-count products by traces of transition matrices with monochromatic counts subtracted. Of 70 shared-label words, exactly the seven recorded words have products at most 105,000,000, totaling 277,250,048. The [cross-check](verify_obtuse_binary.py) also compares all 2,312 signed transition types before imposing length labels, reconstructing transitions from two independently chosen neighbors. Sign changes under reflection preserve the hand product. Coincident native indices and repeated sectors cause no issue because only the presence of the endpoint is required.

I tested the logical handoff between the two search stages. Each selected-star endpoint needing support is either supplied by another chosen star or is a live obligation. After a successful child the later siblings can omit its star because its branch already covered any tiling using that choice. Failure of an equation under a strict box bound eliminates all corresponding stars. At the twelve-star switch selected incidence obligations may be dropped since the available set and the retained equations still contain every covered tiling. In the angular stage a group of proportional nonzero residual equations is an exact equivalence class on the current solution space. Failure of implied crowns leads to extra nonzero equations. Every true crown in a tiling survives cyclic composition and reciprocal pruning, including the two adjacent third-tile records. No inactive special closure test specific to larger palettes is required. The pilot aborts on any supported implied crowns and never invokes the quotient search.

I replayed all 164,582 visits and the independent domain and transition checks, with assertions enabled in the locked environment.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_two_short.py
    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/verify_obtuse_binary.py

No defect required repair. The negative descent is audited and replayed from the producer, without a second independent implementation of that descent. No verdict is given here on the subsequent axis search or geometric constructions.
