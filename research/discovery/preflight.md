# Exact rational Cartesian pair preflight

The preflight screens proposed convex pairs in the unrestricted tiling problem. It accepts a candidate object or a list of them, as JSON. Coordinates are Cartesian integers or rational strings such as `"7/12"`. Supply each polygon in cyclic boundary order, in either direction. A common exact scale converts the polygons to integers. The normalizer removes straight-side subdivisions and numbers the resulting sides in counterclockwise hull order. Algebraic frames such as the Q6 field and the triangular kite mesh require their own gates.

```json
{
  "id": "sample-pair",
  "polygons": [
    [[0, 0], [2, 0], [3, 1], [1, 3], [0, 2]],
    [[0, 0], ["5/2", 0], [3, 1], [2, 3], [0, 2]]
  ],
  "provenance": {"generator": "example"}
}
```

```sh
mise exec -- conda run --no-capture-output -n arisearch python -m research.discovery.preflight proposals.json > preflight-report.json
```

An optional `patches` array contains objects with `placements` entries of the form `{"tile": 0, "polygon": [[0,0],...]}`. The geometry uses the input scale. Give each placed polygon in counterclockwise order and list the root tile first. The tool checks congruence, nonoverlap and patch metrics before examining its periods. `--grow` requests four bounded beam attempts when prototype tests and supplied patches leave a mixed inventory unresolved. The default omits growth. `--known earlier-report.json` replays stored positive period witnesses before looking for repetitions. `--ignore-builtins` runs blind to the four archived Cartesian controls. Exit status one reports invalid candidate input.

## Stages and proof scope

1. **Known shapes and omissions.** Exact cyclic and reflected distance words compare shapes without reliance on native coordinate origins or orientations. Pair comparison allows exchange of species and one common scale. Independently scaling a single species changes the pair except when the resulting pair still agrees by a common similarity and permutation. The built-in known records re-verify the saved Cartesian control witnesses. Triangle, quadrilateral and central-hexagon omissions use their direct constructions. Positive pentagon matches use the reviewed Rao Table 2 equations under all ten side and corner relabelings. Lack of a pentagon match never excludes a shape. A species with at least seven genuine sides is ruled out as a singleton by the unrestricted side-count theorem.
2. **Exact local necessary tests.** For [opposite-cut hexagons](../lemmas/opposite-cut-hexagons.md) with separated edge lengths, an exact finite gate either excludes any tiling or returns a verified four-face witness. Outside its scope the ordinary screens continue. Corner coverage and the arbitrary-overhang side test include both hands and side-interior contacts. Star products are tracked with integer complex pairs and exact half-turn counts. Side lengths use equality of squarefree radical sums and integer isolating bounds for their ordering. The cyclic gate propagates open intervals and points for endpoint states with exact algebraic lengths; no sampling of overhangs enters these exclusions. A species excluded in the current inventory is removed before retesting the species left. A pair is ruled out only when the mixed and both singleton inventories have been excluded. The [side-cover proof](../lemmas/native-side-cover-with-arbitrary-overhangs-2026-12-01.md) gives the necessity arguments. A node limit, an edge ratio above the configured bound, or a native angle below arctan(1/16) leaves the affected side test undecided. If both species are required and survive the side tests, the [area-signature obstruction](../lemmas/area-signature-obstruction.md) can exclude the pair via the dimension of a conservative space of area-preserving edge-length signatures. The computation uses complete half-turn relations; a truncated angle enumeration leaves this gate unused.
3. **Prototype period attack.** Use rational partial-side placements on a finite sample grid, whole-side three-tile motifs, and bounded Hermite-normal-form lattices with integer phases and the eight square-lattice orientations. The report retains the actual bounds, attempted domains and solver status for each eligible inventory. It checks every positive cell using exact congruence, area and separating axes against all relevant lattice translates.
4. **Patch period recovery.** Obtain candidate vectors from repeated equally oriented tiles, then solve for bounded subsets of observed poses modulo the tested lattice. A successful cell receives the same exact verifier. Patch-growth measures establish facts about the displayed finite placements only. Neither exhaustion of these attacks nor failure to grow establishes anything about existence of a plane tiling or exclusion of all periods.

The JSON report records the input digest, exact normalized polygons, coordinate multiplier, software versions, configured budgets, positive repeat witnesses and finite search outcomes. A report produced with `--known` retains the exact source candidate and replayed witness for every match. `UNRESOLVED` covers both passes of necessary tests and resource-limited screening. `DUPLICATE_SIMILARITY` reports the earlier result in the current batch. A new patch on an unresolved geometry can still be tested. The tool is limited to this input domain and uses no rounded atlas drawing coordinates.

## Regression replay

```sh
mise exec -- conda run --no-capture-output -n arisearch python -m pytest -q research/discovery/test_preflight.py
```

The regression recovers 13 arbitrary-overhang exclusions and the cyclic exclusion for `free-0-2743` from the fourteen archived Smith pairs. It rechecks the transfer control under species swap, reflection, translation and common rational rescaling. With archived matches disabled and three-tile motif search turned off, it recovers the exact four-tile transfer period from a saved root patch. An angle enumeration cut off at one node stays unresolved. The algebraic Q6 records are excluded from this regression domain and have their [own exact replay](../reviews/slot-034-q6-row10-and-triple-cut-hostile.md).

A separate blind run also recovered the archived mixed Voronoi period from a saved patch and recognized a positive singleton family for each of the two remaining archived positive controls. In ordinary mode the four control periods are recognized by exact witness replay before these searches. No negative conclusion depends on a solver timeout.
