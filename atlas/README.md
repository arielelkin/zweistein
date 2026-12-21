# The Zweistein Project

[Explore the dashboard and tiling atlas](https://zweistein.arivibes.com/) or [browse the project on GitHub](https://github.com/arielelkin/zweistein).

From the repository root, build the standalone page and check its contents. The build uses the Pandoc CLI from the project environment to typeset the saved Markdown, including MathML. The offline reader decompresses a single article at a time with the browser’s DecompressionStream API.

```sh
mise exec -- conda run --no-capture-output -n arisearch python atlas/build.py
mise exec -- conda run --no-capture-output -n arisearch node atlas/fibonacci-test.cjs
mise exec -- conda run --no-capture-output -n arisearch node atlas/golden-test.cjs
mise exec -- conda run --no-capture-output -n arisearch node atlas/dashboard-test.cjs
```

Open `dist/index.html` in a browser. Pull requests to main run these checks. A successful build on main deploys the page through GitHub Pages.

Drawings, filters, measurements and the Results proof reader work offline. Project Markdown sources open as formatted articles with links to their originals. The snapshot stores rendered pages and source checksums. Links inside those documents require an internet connection when the referenced file is not embedded in the snapshot. The reader marks online links with ↗. External references, code and certificate links still require a connection and unpublished changes may be unavailable on GitHub. The build reads saved evidence without running the solvers.

- `#overview` opens the pentagon–heptagon walkthrough, a full-width preview from the infinite tiling generator, a finite patch beside a separate periodic construction, links to the reviewed angle and length bounds and three recent experiments. Expand the diagram and search-data section for the Smith and Q6 outcomes and interactive replays.
- `#search` opens The search, an article built from [writeup.md](../writeup.md). The article’s diagrams are embedded from `research/figures/trajectory-*.svg`. The triangle and Hat family figures have interactive SVG versions in `story-geometry.js`. Play or scrub the half-turn and translations, or change the length of the orange step. With reduced motion enabled, playback advances one step at a time. Links into the site work in the offline snapshot. Select a heading in the contents to link to that section.
- `#explore` fills the viewport with the [procedurally generated tiling](../research/searches/infinite-hat.js). Drag, swipe or use the arrow keys to travel. Zoom with the wheel, pinch, double-click or + and −. Home resets the view. Adjust changes the geometry, independently highlights joins, Hat outlines and corners, and selects one of [seven structural colorings](../research/searches/hat-colors.js) and five independent palettes. Congruent pieces share a color by default. Long strips colors chains of at least 16 Hats by direction. The text above the color key explains the selected coloring. Selecting Long strips, Metatiles or Larger metatiles zooms out around the current center if needed. Wider views stay wide. Opening a saved link preserves its zoom. Try `#explore&x=99&c=49&inspect=1` for nearly straight corners. The inspector compares a numbered schematic with the true angles and side lengths. When a full heptagon and its labels fit, the same numbers appear on the tiling. The Corners overlay starts off. The URL remembers the location, zoom and settings. The finite window in the atlas remains available at `#tiling=switch-heptagon`.
- `#results` opens the interactive chapters starting with “Pentagon + heptagon” at `#results=zweistein`. Use `#results=sphinx` to jump to the Sphinx chapter. Each chapter includes a comparison with previous work and a downloadable source audit.
- `#experiments` opens the filterable gallery with an explanation of all four outcomes. Each experiment also explains its outcome when opened directly. Filters and the selected drawing are preserved in the URL. Link to a specific record using `#experiments=regular-pentagon-deep-crown`.
- `#tiling` opens fourteen highlights and the full collection. The collection starts with two shapes, followed by larger sets and finally single shapes. Within each set size, the sorted side counts determine the order, with ties left in catalog order. Thirteen selections repeat. The Sphinx dissection is a nonperiodic arrangement whose pieces also tile periodically. Choosing a highlight opens the interactive viewer with its palette and zoom. Both `#crown-4` and `#tiling=crown-4&cell=1` work. The longer form can preserve viewer settings.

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

The Sphinx chapter compares the six lattice points of the two-tile repeat against the matching points of the order-four substitution patch. Both views use [the certificate](../research/certificates/sphinx-periodic-approximants.json). The atlas retains the cut and uncut planes and the two singleton repeats. The triangle reuses the equivalent `kite-mesh-triangle` lattice. In either Sphinx plane view the cut button keeps the camera fixed. Only the three shape palettes are available for this hierarchy. The renderer expands the child-2 nesting until it contains the camera and skips offscreen descendants. The dashboard test compares all 256 source tiles and 512 convex pieces of order four with the independent certificate.

The forced overlap in the rotating-triangle experiment shows incompatible placements. Its red point is checked strictly inside both polygons. The long two-row seam has a separate close-up and full-packing view.

## Enlarged outlines and mirror cells

The inflation comparison uses the retained whole-side and partial-side samples, with an optional pink outline behind the packed polygons. The outline records the target area and is excluded from tile counts. All four control stages use the rectangular grid with vertical step √3. The dashboard test checks area ratios and branch sizes.

The six mirror-heptagon entries use both length words as identifiers. The duplicate 00121 / 3402043 fixture is represented by its all-direct cell, following the [independent comparison](../research/reviews/mirror-heptagon-independent.md).

## Oblique frontier and obtuse pairs

The growing patch slider replays the saved placement order with a fixed camera. The first run uses the bound-2 catalog. The remaining 23 examples use bound 3, with separate shape numbering. The reported saving compares growth states for the same starts and excludes the period tests themselves. The dashboard check compares each patch against its linked repeat under a common change of scale.

The three obtuse examples have minimum cell sizes 4, 6 and 8. The general upper bound needs strictly obtuse angles and at least five distinct lengths across the pentagon and heptagon. See [the theorem](../research/lemmas/unrestricted-obtuse.md).

## Interactive results

Use `#results` or a chapter link such as `#results=period`. The chapters are `zweistein`, `contacts`, `pentagons`, `squares`, `hat`, `regular`, `hexagons`, `eight`, `period`, `rank`, `finite` and `sphinx`. Each includes a proof and a comparison with earlier work. The length chapter also opens at `#results=area` and `#results=banks`. Its first two views use drawing 0 of [the exact four-tile certificate](../research/certificates/unrestricted-obtuse-motifs.json), in the original coordinates before atlas normalization. The first view compares the original repeat with a diagnostic change. Only the two green heptagons change. Every positive step increases rational rank from four to nine. See the [deformation](../research/lemmas/length-rank-demonstration.md) and its [independent review](../research/reviews/length-rank-demonstration.md). The second follows the signed areas of four polygons and their lattice cell through a collapse. Beyond collapse only formal outlines remain. The seam uses the two base poses and connector from the saved 32-face packing. Former `gold` and `junctions` chapter links open the corresponding verified tilings. See the [structural](../research/literature/priority-structural-2026-12-19.md) and [construction](../research/literature/priority-constructions-2026-12-19.md) source comparisons.

The oblique frontier follow-up includes an eight-way obstruction and five periodic controls. The 85 repeat cells are read directly from the [atlas-ready certificate](../research/certificates/oblique-frontier-atlas.json). Search for “Oblique lattice” in Tilings to isolate these records.

The minimum repeats chapter includes the 12- and 16-tile minima for the four-length case and a separate 16-tile minimum for three lengths. Each selection links to the corresponding proof. Every chapter cites the earlier work in `attribution.js` and distinguishes it from the project contribution. A copy of the standalone build named `zweistein-results.html` opens directly on Results. Other filenames default to Overview.

The multiplying rows atlas viewer evaluates the row rule with integer fractions and allows panning up to 300 grid steps from the initial center. Compare [the four polygons and constant hexagon](../research/searches/multiplier-junctions.md).


The builder follows linked Markdown recursively for the 32 exhibits from 18 December and the related angle and length proofs. The pentagon and hexagon chapters mark right angles in five verified tilings. Switch on the repeat cell to compare its size with the marked corners. The three-angle pentagon example is a single periodic witness. The general finite reduction still leaves the classification open. See the [19 December audit](../research/literature/website-2026-12-19.md) for these chapters and the rational perimeter ratio refinement in the length chapter.

See the [comparison with prior work](../research/literature/website-additions-2026-12-19.md) for the following views.

- `#results=regular` compares the four-tile and eight-tile repeats against the four tests for a regular pentagon and strictly obtuse heptagon. The drawing numbers the corners in the same order as the highlighted test.
- `#results=hexagons` also shows two distinct-length cases. A red side has a length unique to one species. Only the opposite-right-angle test gives the stated twelve-tile limit.
- `#results=finite` compares the certified contact at 19/42 with the other local split at 23/42. The second view does not change the plane tiling.
- `#experiments=y-pentagons` places both possible kinds of short side against the gap at t = 2. The two flanking copies are half-turns about the long side midpoints. The two orientations of Q exchange which corner fails.

The [forced squares](../research/lemmas/quarter-notch.md) chapter at `#results=squares` uses the first of the [two certified repeats](../research/certificates/quarter-notch.json). The first two views group the twelve pentagons by shape and then by triple. The close-ups translate or reflect the same square across the lower seam. Labels restore the original side lengths. Both repeats open in the atlas with the cell marked. See the [source comparison](../research/literature/two-convex-primary-boundary-2026-10-19.md#forced-assemblies-and-two-minimum-repeats-19-december-2026).

The [Hat dissection](../research/lemmas/switch-hat.md) chapter at `#results=hat` compares the original five pieces with the same three hexagons in a repeating plane. The atlas at `#tiling=switch-hat&layer=groups` marks the seams within each pair and triple. Switch to `parents` for the supplied outlines or `pieces` to hide them. The drawing uses all 1,156 placements in the [finite window](../research/searches/switch-drawing.md). The [independent review](../research/reviews/switch-review.md) checks both the finite drawing and the separate argument for the plane.

The hexagon chapter shows [three pooled lengths](../research/lemmas/hexall-rest.md) in `hexagon-weave-1` and four pooled lengths in `hexagon-weave-15`. The [length theorem](../research/lemmas/hexall.md) allows unrestricted contacts. The upper bound of twelve tiles still applies only to the separate right-angle test.

The [regular pentagon and 36° tip](../research/lemmas/regular-needle.md) share a side length. The builder reads the [four-tile repeat](../research/certificates/regular-needle.json) directly. Find a narrow corner where three regular pentagons touch.

The chapter `#results=contacts`, shows the [necessary condition for an aperiodic pair](../research/lemmas/distinct-whole.md). Hexagon weave 57 shares five lengths across the two shapes. The square pentagons admit both kinds of seam. For the Cairo example compare the [whole-edge obstruction](../research/lemmas/cairo-distinct-side-edge-obstruction.md) and [four-tile repeat](../research/lemmas/partial-contact-cairo-swapped-arms-periodic.md).

The [Zweistein manuscript](../research/proofs/zweistein.md) accompanies the interactive argument at `#results=zweistein` and on Overview. Compare Bayly’s [October construction](https://doi.org/10.5281/zenodo.23845916) and [December geometric proof](https://doi.org/10.5281/zenodo.25464560). Both examples have presets in the family diagram. The atlas entry `#tiling=switch-heptagon` uses the [1,156-parent window](../research/certificates/heptagon-window.json). The walkthrough constructs the outside neighbor by rotating side 6–7 of the defining pentagon through −120° and moving corner 6 to point 8. The dashboard test checks all poses, the four joins and the two segments made by the T at 14.

Below the fixed example in Results, the family diagram evaluates the manuscript’s second theorem using x and c. The red segment has length x. The chart excludes b = 1. The sliders sample hundredths while presets use the defining expressions. The reader embeds the four SVG figures from the manuscript. See the [whole-proof review](../research/reviews/heptagon-entire.md) and [comparison with Bayly](../research/literature/zweistein-2026-12-20.md).

The forced squares chapter also illustrates the [five-length implication](../research/lemmas/pentagons-five-short.md) for two pentagons with a whole-edge witness.
