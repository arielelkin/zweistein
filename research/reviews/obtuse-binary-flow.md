# Hostile review of the binary contact flow

> Superseded for row 16. The original review missed the reflection-axis
> indexing error. Use the [corrected hostile review](obtuse-binary-flow-fixed.md)
> for the current verdict and replay counts. The original review follows
> as a historical record.

18 December 2026. Reviewed [contact separation](../lemmas/obtuse-binary-flow.md) for rows 16, 22, 34, 35, and 53.

**Verdict.** Valid for the three hand exclusions, using the reviewed formal contact theorem. The necessary-model argument for rows 16 and 53 is valid and both exact solver replays returned UNSAT. The latter results retain the stated Z3 trust boundary.

The angle and incidence count gives equal species densities up to an error linear in the square width. In detail the excess sum gives (P+3Q=V+O(R)) and the corner count gives (5P+7Q=3V+O(R)). Their difference yields (P=Q+O(R)); bounded tile areas and diameters give quadratic growth of both counts. All native corners thus have normalized incidence one, including corners coincident in a quotient.

For rows 22, 34, and 35 the independent word check gives four 00 corners and eight changes, with no 11 corner. Trivalence and parity allow at most two changes per star. Four stars per P on average exhaust the eight changes. Any zero-frequency star appears at endpoints of only zero-frequency seams, so along a positive 0 seam exactly one side contributes the homogeneous sector at each end. The numbers of 00 endpoints on the two native sides sum to two. The counts of 0 slots with zero, one, or two such endpoints are (1,6,1), (2,4,2), and (2,4,2), respectively. The middle class cannot join the outer classes, even after adding actual prototype symmetries.

For rows 16 and 53 I checked mirror reversal, orientations at each endpoint, repeated native indices, and normalization. Rotation and reversal with a bit flip preserve the multiset of unordered endpoint records. Reversing both endpoint records along a seam is an involution, also for self-reverse records and matches between copies of the same native slot. The contact graph excludes self-loops only in the descent condition, where they cannot change connectivity. Equality of the native angle word and length word under a dihedral permutation implies an actual isometry by edge-vector reconstruction. Distances can be graph distances in the positive graph, and need no bounds. Each model condition therefore follows from the limiting support of a tiling with no small lattice alternative. The order constraint for row 16 uses the unique nontrivial word reflection, and the order for row 53 uses the established nonregular equilateral ranking. The regular branch exits through the regular-polygon theorem.

Row 53 uses 22 four-face and two eight-face formal gluings. Boundary traversal reverses across each seam and the corner cycles are exactly the orbits of crossing and advancing. Checking the opposite hand uses side index (-1-j) but corner index (-j), as required. Connectedness and flat three-corner links give a compact orientable flat surface. Its deck isometries on the Euclidean universal cover are orientation preserving and fixed-point free, hence translations. Thus one failed vertex equation per code is necessary. A capped search that found these codes need only supply valid codes.

Exact reproduction in the locked environment:

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/obtuse_binary_flow.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_binary_flow.py 16 0
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_binary_flow.py 53 0

The independent checker enumerates stars with ordered native side pairs as sector records and reuses the independent quotient verifier. It yields 322 and 460 stars. Z3 returned UNSAT at resource counts 1,031,232 and 924,620. The checker verifies the discrete domains and geometry of the exclusion conditions. The linear arithmetic contradiction itself still rests on Z3. A proof trace with independent verification or a short combinatorial contradiction would close that trust gap.
