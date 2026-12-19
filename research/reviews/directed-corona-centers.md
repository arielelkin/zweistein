# Independent audit of fixed centers and common arcs

18 December 2026. **Valid** for [directed centers](../lemmas/directed-corona-centers.md)
and [subset paths](../lemmas/corona-subset-paths.md), including the
compactness assumptions for deletion and bounded gaps for the chosen
base mark. Neither test asserts a universal corona radius.

I checked the following possible failure modes.

* Strong connectivity gives a fixed outgoing path from the base to
  each state, so two return paths taking the common center to different
  points would contradict injectivity of that outgoing isometry.
  Products are asserted only in the forward direction. In the absence
  of translations, inverses follow from finite order. Rotation of a
  centered base tile cannot supply infinitely many indexed occurrences
  at that centroid. Thus the group step uses the uniqueness of indexing.
* Prescribed translations can point in different physical directions.
  Right composition is still injective with uniformly bounded physical
  displacement. Counting missing incoming edges by escaping images in
  a square gives O(R) missing placements. For any fixed radius, deleting
  their enlarged neighborhoods has area O(R), so arbitrarily large
  clean disks exist. A converging prescribed seam arc also cannot
  acquire an unlisted tile interior through a limit, by openness of
  interior incidence. Coincident tile poses from two unrelated tiles
  cannot newly merge, by positive inradii.
* At a point contact the segments from the two centroids reach the
  contact through their respective interiors by convexity. The lifted
  essential cycle requires no open corridor around the contact.
  Coalescing collinear subarcs during subdivision preserves the walk
  with multiplicities. On a shared seam segment the line direction
  is one of finitely many relative to the frame, and the adjacent
  side fixes the incident tile orientation up to finitely many choices.
  At an isolated vertex each outgoing segment either enters a sector
  or follows a ray, since only finitely many incident edges occur.
  Successive rays are separated by sector angles from the given finite
  list, with bounded total count. This also handles two crossing lines
  with no prescribed common tile.
* If each of finitely many frame classes had bounded transverse offsets,
  all the lines would be confined to finitely many strips. A ray oblique
  to all of them eventually leaves every fixed neighborhood, contrary
  to bounded gaps. Two separated copies with identical frame have
  disjoint translates under their offset vector because the parallel
  enclosing strips are disjoint at every successive step. Multiple
  crossings within one tile cause no ambiguity, since all its clipped
  parts along a given cut translate together. Tiles merely touching the
  cut lie entirely on one side by connectedness of their interiors.
* In the subset extension, a closed tile on the common geometric list
  excludes every competing tile interior even on its boundary. A seam
  point in the intersection of patch boundary unions is protected in
  every realization using its actual patch. The closed polygonal
  subdivision retains vertex-only connections. Each walk of subset
  implications works for the actual label at each step independently
  of any overlapping subset predicates. Only one base subset mark
  is needed for injectivity and recurrence. Empty-state deletion is
  sound in a fixed minimal space because absence is preserved on
  taking orbit closure with finite labels. This argument makes no
  assertion of recurrence in a general nonminimal witness.
