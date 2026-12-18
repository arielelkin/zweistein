# The Zweistein Project

[Explore the dashboard and tiling atlas](https://zweistein.arivibes.com/) or [browse the project on GitHub](https://github.com/arielelkin/zweistein).

From the repository root, build the standalone page and check its contents.

```sh
mise exec -- conda run --no-capture-output -n arisearch python atlas/build.py
mise exec -- conda run --no-capture-output -n arisearch node atlas/fibonacci-test.cjs
mise exec -- conda run --no-capture-output -n arisearch node atlas/golden-test.cjs
mise exec -- conda run --no-capture-output -n arisearch node atlas/dashboard-test.cjs
```

Open `dist/index.html` in a browser. Pull requests to main run these checks. A successful build on main deploys the page through GitHub Pages.

Drawings, filters, measurements and the Results proof reader work offline. Project Markdown sources open from the snapshot and can be saved. Links inside those documents require an internet connection when the referenced file is not embedded in the snapshot. External references, code and certificate links still require a connection and unpublished changes may be unavailable on GitHub. The build reads saved evidence without running the solvers.

- `#overview` displays the research question, a finite patch beside a separate periodic construction, one featured result and three recent experiments. Expand the diagram and search-data section for the Smith and Q6 outcomes and interactive replays.
- `#results` opens the interactive chapters, for example `#results=sphinx`. Each includes a comparison with previous work and a downloadable source audit.
- `#experiments` opens the filterable gallery. Filters and the selected drawing are preserved in the URL. Link to a specific record using `#experiments=regular-pentagon-deep-crown`.
- `#tiling` opens the verified plane tilings. Both `#crown-4` and `#tiling=crown-4&cell=1` work. The longer form can preserve viewer settings.

## Adding an experiment

Add an array of records in `experiments/catalog/*.json`. Use `experiments/history.json` and the projections in `experiments/build.py` for historical records reconstructed directly from retained data. Each record needs a permanent lowercase hyphenated `id`, a display `name`, a `date` in YYYY-MM-DD format, a `mechanism`, a `summary` of the question and an `outcome` explaining its scope. Choose `status` from `open`, `retired`, `control` or `periodic-escape`, and `evidence` from `exact`, `heuristic` or `mixed`.

Supply repository-relative evidence as `sources` with `label` and `path`. In `patches`, provide a `name`, polygon `faces` in Cartesian coordinates, one index in `kinds` per face and a `legend` array of labels indexed by kind. The first patch is the preview. Each patch may include a `note`. Use a short `caption` for the dashboard, optional prose fields `depth`, `diversity` and `symmetry`, and a `related` verified tiling ID when appropriate. Keep the underlying construction or certificate with the research files. A finite patch alone establishes only the displayed placement.

The four equilateral pairs in `unit-projection-motif.json` and `unit-projection-beta.json` have their own comparison at `#experiments=equilateral-partners`. The first three keep the central pentagon fixed in a common coordinate window. Each drawing uses the five actual whole-edge neighbors and links to the full repeating tiling. The repeat sizes here are examples.

The overview also reconstructs both staggered-seam trees from the exact closure certificate. The yellow and red sectors indicate the tested rays at each vertex. Their radius is illustrative. The three translation examples reuse the verified renderers.

The dashboard selects recent records by date at page load, skipping experiments with dedicated comparisons and prioritizing A2 and long growth trials on tied dates. The Smith chart in `dashboard.py` reads the retained angle screen and refined growth runs. It counts only pairs with both shapes remaining together. The final side tests and Q6 classifications are reviewed results with links to their arguments. Update the cited evidence and `dashboard-test.cjs` together if those conclusions change. The test also compares the displayed crown shapes under a common change of scale.

The ordinary build reads cached historical geometry. To regenerate the four-right cross, hosted caps, fourteen-gon rings and macro shells from the exact research replays, run `mise exec -- conda run --no-capture-output -n arisearch python atlas/experiments/export_geometry.py`.

## Adding a verified tiling

Compare the construction against the catalog for an equivalent repeat or a relabeling. Add a record to an appropriate JSON array in `catalog/` alongside its research certificate. Use a unique permanent lowercase hyphenated `id`, a display `name`, a `group`, a repository-relative source path in `doc`, and the two translation vectors in `basis`. Supply the motif polygons in `faces` with a corresponding species index in `kinds`. Include any distinction from earlier constructions in `details`. The ID is the permanent URL fragment, even if the display name changes.

The builder checks area, edge coverage across lattice translations, and graph coloring. Research certificates establish the exact claims. For a construction without two independent periods, supply its generating rule, renderer and verification in place of a two-vector lattice motif.

## Nested Sphinx tilings

The Sphinx chapter compares the uncut source, the convex refinement and the two singleton repeats. The triangle reuses the equivalent `kite-mesh-triangle` lattice. In either Sphinx plane view the cut button keeps the camera fixed. Only the three shape palettes are available for this hierarchy. The renderer expands the child-2 nesting until it contains the camera and skips offscreen descendants. The dashboard test compares all 256 source tiles and 512 convex pieces of order four with the independent certificate.

The forced overlap in the rotating-triangle experiment shows incompatible placements. Its red point is checked strictly inside both polygons. The long two-row seam has a separate close-up and full-packing view.

## Enlarged outlines and mirror cells

The inflation comparison uses the retained whole-side and partial-side samples, with an optional pink outline behind the packed polygons. The outline records the target area and is excluded from tile counts. All four control stages use the rectangular grid with vertical step √3. The dashboard test checks area ratios and branch sizes.

The six mirror-heptagon entries use both length words as identifiers. The duplicate 00121 / 3402043 fixture is represented by its all-direct cell, following the [independent comparison](../research/reviews/mirror-heptagon-independent.md).

## Oblique frontier and obtuse pairs

The growing patch slider replays the saved placement order with a fixed camera. The first run uses the bound-2 catalog. The remaining 23 examples use bound 3, with separate shape numbering. The reported saving compares growth states for the same starts and excludes the period tests themselves. The dashboard check compares each patch against its linked repeat under a common change of scale.

The three obtuse examples have minimum cell sizes 4, 6 and 8. The general upper bound needs strictly obtuse angles and at least five distinct lengths across the pentagon and heptagon. See [the theorem](../research/lemmas/unrestricted-obtuse.md).

## Interactive results

Use `#results` or a chapter link such as `#results=period`. The available keys are `eight`, `period`, `rank`, `area`, `banks`, `gold`, `junctions` and `sphinx`. Each chapter links to its proof. The rank bars illustrate formal length assignments, the signed-area diagram uses a rectangle and the golden slider draws stripe selections. The actual golden hexagons are linked separately. The pentagon seam uses the two base poses and connector from the saved 32-face drawing.

The oblique frontier follow-up includes an eight-way obstruction and five periodic controls. The 85 repeat cells are read directly from the [atlas-ready certificate](../research/certificates/oblique-frontier-atlas.json). Search for “Oblique lattice” in Verified tilings to isolate these records.

The first Results chapter includes the 12- and 16-tile minima for the four-length case and a separate 16-tile minimum for three lengths. Each selection links to the corresponding proof. Every chapter cites the earlier work in `attribution.js` and distinguishes it from the project contribution. Check the [source audit](../research/literature/results-priority-2026-12-18.md) before changing any claim about priority. A copy of the standalone build named `zweistein-results.html` opens directly on Results. Other filenames default to Overview.

The multiplying rows chapter marks the intact four-way sites on the center line. Its percentages give limiting frequencies on that row. The viewer evaluates the row rule with integer fractions and allows panning up to 300 grid steps from the initial center. Compare [the four polygons and constant hexagon](../research/searches/multiplier-junctions.md).
