// Each note separates published antecedents from this repository's proof or adaptation.
const Attribution = {
  zweistein: {
    credit:"Hat relatives and convex dissections",
    note:"Andrew Bayly introduced this cut in October 2026 with a computer-assisted argument for Tile(299, 240), where x = 208/299 and b = 240/299. His December revision gives a geometric proof for Tile(4, 3), where x = 1/2 and b = 3/4. Section 8 of the revision cites this project for the two-parameter result. Our theorem proves forced grouping and aperiodicity across the region. Whether the October computation gives the same neighborhood counts throughout remains open. Smith and coauthors supply the Hat family. Sugimoto’s earlier Tile(1,1) cut uses two pentagon types and a heptagon and excludes reflections.",
    works:[
      ["Andrew Bayly","An Aperiodic Set of Two Convex Polygons","20 December 2026 · §§5, 8","https://doi.org/10.5281/zenodo.25464560"],
      ["Andrew Bayly","An Aperiodic Set of Two Convex Polygons","October 2026","https://doi.org/10.5281/zenodo.23845916"],
      ["Smith, Myers, Kaplan and Goodman-Strauss","An aperiodic monotile","§§1.3 and 6, Theorems 1.1, 2.1 and 6.1","https://arxiv.org/html/2303.10798v3#S6"],
      ["Teruhisa Sugimoto","Aperiodic sets of three types of convex polygons","§2.2, Figure 15","https://arxiv.org/pdf/2404.00534#page=14"]
    ]
  },
  contacts: {
    credit:"Whole sides and a repeating alternative",
    note:"Sugimoto establishes a periodic alternative when a single convex polygon tiles edge to edge. Zhu, Wang and Yan classify the hexagons that tile alone under their vertex condition. The project handles two convex shapes of any side counts when lengths are distinct within each one.",
    works:[
      ["Teruhisa Sugimoto","Convex Polygons for Aperiodic Tiling","Theorem 1 and §3","https://arxiv.org/pdf/1602.06372"],
      ["Ze Zhu, Erxiao Wang and Min Yan","Hexagonal Tiling of the Plane","Main Theorem","https://arxiv.org/pdf/2508.01404"]
    ]
  },
  pentagons: {
    credit:"Related work · one pentagon or two fixed pentagons",
    note:"Zhu and Wang classify symmetries of repeating mixtures of two specific pentagons. The project proves a repeat always exists for tileable two-angle pairs, across all side lengths. The three-angle reduction also uses Rao’s classification.",
    works:[
      ["Jie Zhu and Erxiao Wang", "The Full Wallpaper Groups of Doubly Periodic Mixed Cairo–Prismatic Tilings", "Theorem 1.1 and Lemma 2.1, pp. 2–3", "https://arxiv.org/pdf/2612.10328#page=2"],
      ["Michaël Rao", "Exhaustive search of convex pentagons which tile the plane", "§§2–4 and Table 2", "https://arxiv.org/pdf/1708.00274"]
    ]
  },
  hat: {
    credit:"The Hat family and its dissections",
    note:"Smith and coauthors established existence and aperiodicity for this Hat. Jowers and Moat connect vertices in related tilings to make several polygon types. Here each Hat splits into five pieces of just two shapes. The project transfers nonrepetition through the cut by matching groups. The separate repeat belongs to Reinhardt’s classical H3 family.",
    works:[
      ["Smith, Myers, Kaplan and Goodman-Strauss","An aperiodic monotile","Theorems 2.1 and 6.1","https://arxiv.org/pdf/2303.10798"],
      ["Jowers and Moat","What Lies Beneath a Family of Aperiodic Monotilings","Bridges 2025","https://www.archive.bridgesmathart.org/2025/bridges2025-169.pdf"]
    ]
  },
  squares: {
    credit:"Forced assemblies",
    note:"Sugimoto cuts a nonconvex tile into convex pieces of three types and restricts reflections to obtain aperiodicity. Here two types suffice to force a larger shape even with reflections. That shape is a square, so the pair can repeat. The project proves both minimum counts for this pair and a separate length criterion for pentagon pairs with an edge-to-edge tiling.",
    works:[
      ["Teruhisa Sugimoto","Aperiodic sets of three types of convex polygons","§§1–2","https://arxiv.org/abs/2404.00534"],
      ["David Eppstein","Dissection gallery","Rearranging pieces at prescribed densities","https://ics.uci.edu/~eppstein/junkyard/distile/"]
    ]
  },
  regular: {
    credit:"Regular pentagon partners",
    note:"Deza and coauthors studied these neighbor patterns, including the pentagon strips of D and isolated pentagon pairs. The project classifies the actual angles and lengths that fit, even with repeated 144° corners.",
    works:[
      ["Deza, Fowler, Shtogrin and Vietze","Pentaheptite Modifications of the Graphite Sheet","§§2–3","https://micheldeza.altervista.org/withFowler/penta.pdf#page=2"],
      ["Deza, Fowler, Shtogrin and Vietze","Pentagon strips","§5, Fig. 9(d)","https://micheldeza.altervista.org/withFowler/penta.pdf#page=5"]
    ]
  },
  finite: {
    credit:"Fixed numbers of shapes",
    note:"Rao uses angle counts and length constraints for one pentagon. Džuklevski asks about decision procedures for a fixed number of shapes. His definition appears to require all shapes to occur. The project allows unused shapes and proves that a finite formula exists for each list of side counts.",
    works:[
      ["Michaël Rao","Exhaustive search of convex pentagons which tile the plane","pp. 2 and 12","https://arxiv.org/pdf/1708.00274#page=12"],
      ["Džuklevski","Question on fixed cardinality","§3.2 and definitions on pp. 1–2","https://arxiv.org/pdf/2612.06357#page=15"]
    ]
  },
  hexagons: {
    credit:"Related work · partial contacts and single hexagons",
    note:"Frettlöh, Glazyrin and Lángi proved that normal hexagon tilings have only finitely many T-junctions. Zhu, Wang and Yan study congruent hexagons. The project bounds the repeat size for two shapes with opposite right angles and separately proves repetition from three or more distinct lengths across both shapes.",
    works:[
      ["Dirk Frettlöh, Alexey Glazyrin and Zsolt Lángi", "Hexagon tilings of the plane that are not edge-to-edge", "Corollary 1, p. 2", "https://arxiv.org/pdf/1911.12752#page=2"],
      ["Ze Zhu, Erxiao Wang and Min Yan", "Hexagonal Tiling of the Plane", "Main Theorem, p. 4", "https://arxiv.org/pdf/2508.01404#page=4"]
    ]
  },
  rank: {
    credit:"Earlier area and sign-change methods",
    note:"Bavard and Ghys proved the single-polygon area formula. Izmestiev gives a deformation proof. Smith and coauthors compared repeating cells after changing lengths. Connelly, Gortler and Theran give the local sign count. The project bounds length rank even without a repeat, using sign changes and the zero-perimeter argument. The staggered seam shows how rank nine can still allow long local fits.",
    works:[
      ["Christophe Bavard and Étienne Ghys", "Polygones du plan et polyèdres hyperboliques", "§§1.2–1.3, pp. 209–210", "https://perso.ens-lyon.fr/ghys/articles/polygonesplan.pdf#page=4"],
      ["Ivan Izmestiev", "A general discrete Wirtinger inequality and spectra of discrete Laplacians", "Theorem 3", "https://arxiv.org/pdf/1502.03186#page=8"],
      ["Connelly, Gortler and Theran", "Rigidity for sticky discs", "Lemmas 2.7–2.8", "https://pi.math.cornell.edu/~connelly/pdf/10.1098_rspa.2018.0773.pdf#page=7"],
      ["Oleg R. Musin", "Curvature extrema and four-vertex theorems for polygons and polyhedra", "A. D. Aleksandrov’s lemma, p. 4", "https://arxiv.org/pdf/0805.0629#page=4"],
      ["David Smith et al.", "An aperiodic monotile", "§3, pp. 21–22", "https://arxiv.org/pdf/2303.10798#page=21"],
      ["Drew Reisinger and Matthias Weber", "Moduli of Parallelogram Tilings and Curve Systems", "§4.5, p. 21", "https://arxiv.org/pdf/1212.6535#page=21"]
    ]
  },
  eight: {
    credit:"Previous result · why two tiles cannot suffice",
    note:"Earlier work ruled out a two-tile repeat and described how four tiles could be connected. Deza and coauthors classify patterns with one pentagon neighbor per pentagon and three heptagon neighbors per heptagon, including both 16-face binary examples. They also describe isolated pentagon triples. The project proves bounds using the side lengths and gives pairs attaining them. For row 45 the specified geometry forces the tiling.",
    works:[
      ["Deza, Fowler, Shtogrin and Vietze", "Pentaheptite Modifications of the Graphite Sheet", "§§2–3, pp. 1325–27", "https://micheldeza.altervista.org/withFowler/penta.pdf#page=2"],
      ["Deza, Fowler, Shtogrin and Vietze", "Pentaheptite Modifications of the Graphite Sheet", "§5, Figs. 9–10", "https://micheldeza.altervista.org/withFowler/penta.pdf#page=5"],
      ["Ivan Izmestiev et al.", "There is no triangulation of the torus with vertex degrees 5, 6, …, 6, 7 and related results", "Theorem 1 and Fig. 2(a)", "https://arxiv.org/pdf/1207.3605#page=2"]
    ]
  },
  period: {
    credit:"Earlier work · whole edges, straight seams and sliding strips",
    note:"Grünbaum and Shephard proved the whole-edge case and asked what happens when tiles can slide. Brass, Moser and Pach listed the general question as Conjecture 5. Smith and coauthors state an equivalence for normal tiles and repeat aligned strips. The project proof for convex polygons finds a minimum-width strip and bounds its internal straight runs even with partial contacts.",
    works:[
      ["Branko Grünbaum and G. C. Shephard", "Tilings and Patterns", "§3.7, pp. 147–148, Statement 3.7.1 (Dover reprint)", "https://books.google.com/books?id=0x0vDAAAQBAJ&pg=PA147"],
      ["Branko Grünbaum and G. C. Shephard", "Tilings and Patterns", "p. 151, Exercise 2", "https://books.google.com/books?id=0x0vDAAAQBAJ&pg=PA151"],
      ["Peter Brass, William Moser and János Pach", "Research Problems in Discrete Geometry", "2005, §4.2, p. 172, Conjecture 5", "https://link.springer.com/chapter/10.1007/0-387-29929-7_5"],
      ["Richard Kenyon", "Rigidity of planar tilings", "1992, Corollary 3, p. 640, on long straight segments", "https://doi.org/10.1007/BF01231905"],
      ["David Smith et al.", "An aperiodic monotile", "p. 4 and Lemma A.3, pp. 54–55, on aligned strips", "https://arxiv.org/pdf/2303.10798#page=55"]
    ]
  },
  sphinx: {
    credit:"Adaptation of the Sphinx substitution",
    note:"Gardner already showed nonperiodic Sphinx scaling and a periodic pairing. Lee and Moody describe the substitution. Goodman-Strauss enforces it using colors. Beckus and later Band and coauthors give criteria for periodic approximation. The Zweistein Project verifies a particular Sphinx repeat and uses it to rule out forcing by any fixed-radius recut of this unmarked source.",
    works:[
      ["Siegfried Beckus", "Doctoral thesis on periodic approximation", "Theorem 6.2.3 and Proposition 6.2.7", "https://arxiv.org/pdf/1610.05894#page=193"],
      ["Ram Band et al.", "Spectral approximation for substitution systems", "Proposition 1.3, p. 8 and Theorem 2.14, p. 12", "https://arxiv.org/pdf/2408.09282#page=8"],
      ["Martin Gardner", "Mathematical Games", "Scientific American, Jan. 1977, pp. 110 and 112", "https://web.ma.utexas.edu/users/radin/gardner.pdf#page=2"],
      ["Jeong-Yup Lee and Robert V. Moody", "Lattice Substitution Systems and Model Sets", "§5, pp. 15–16, Figs. 1–3", "https://arxiv.org/pdf/math/0002019#page=15"],
      ["Chaim Goodman-Strauss", "Matching Rules for the Sphinx Tiling Substitution", "2003 notes, 2016 preprint, theorem on p. 1", "https://arxiv.org/pdf/1608.07168#page=1"]
    ]
  }
};
