// Each note separates published antecedents from this repository's proof or adaptation.
const Attribution = {
  rank: {
    credit:"Earlier area methods · background to the period test",
    note:"Smith and coauthors compared repeating cells after changing lengths. The project’s earlier test used the area of a repeating cell. The stronger proof counts sign changes around tiles and combines that count with separate arguments for different shapes.",
    works:[
      ["David Smith et al.", "An aperiodic monotile", "§3, pp. 21–22", "https://arxiv.org/pdf/2303.10798#page=21"],
      ["Drew Reisinger and Matthias Weber", "Moduli of Parallelogram Tilings and Curve Systems", "§4.5, p. 21", "https://arxiv.org/pdf/1212.6535#page=21"]
    ]
  },
  banks: {
    credit:"Related work · contacts in tilings by one pentagon",
    note:"Rao considers full and partial contacts and shows how to remove rare vertex types when one pentagon tiles. The Zweistein Project counts mismatches along seams between two pentagons and uses the area obstruction to rule out the rank-nine case when neither tiles alone.",
    works:[
      ["Michael Rao", "Exhaustive search of convex pentagons which tile the plane", "§2, pp. 2–4, Lemma 2", "https://arxiv.org/pdf/1708.00274#page=2"]
    ]
  },
  eight: {
    credit:"Previous result · why two tiles cannot suffice",
    note:"Earlier work ruled out a two-tile repeat and described how four tiles could be connected. The Zweistein Project proves how many tiles suffice and gives examples that need that many.",
    works:[
      ["Ivan Izmestiev et al.", "There is no triangulation of the torus with vertex degrees 5, 6, …, 6, 7 and related results", "Theorem 1 and Fig. 2(a)", "https://arxiv.org/pdf/1207.3605#page=2"]
    ]
  },
  period: {
    credit:"Earlier work · whole edges, straight seams and sliding strips",
    note:"Grünbaum and Shephard proved the whole-edge case and asked what happens when tiles can slide. Brass, Moser and Pach listed the general question as Conjecture 5. The Zweistein Project proves the convex polygon case, including partial contacts.",
    works:[
      ["Branko Grünbaum and G. C. Shephard", "Tilings and Patterns", "§3.7, pp. 147–148, Statement 3.7.1 (Dover reprint)", "https://books.google.com/books?id=0x0vDAAAQBAJ&pg=PA147"],
      ["Branko Grünbaum and G. C. Shephard", "Tilings and Patterns", "p. 151, Exercise 2", "https://books.google.com/books?id=0x0vDAAAQBAJ&pg=PA151"],
      ["Peter Brass, William Moser and János Pach", "Research Problems in Discrete Geometry", "2005, §4.2, p. 172, Conjecture 5", "https://link.springer.com/chapter/10.1007/0-387-29929-7_5"],
      ["Richard Kenyon", "Rigidity of planar tilings", "1992, Corollary 3, p. 640, on long straight segments", "https://doi.org/10.1007/BF01231905"],
      ["David Smith et al.", "An aperiodic monotile", "p. 9 and Lemma A.3, pp. 54–55, on aligned strips", "https://arxiv.org/pdf/2303.10798#page=55"]
    ]
  },
  area: {
    credit:"Earlier result · area with fixed edge directions",
    note:"Bavard and Ghys proved the signature formula for a polygon with fixed edge directions. Izmestiev gives a deformation proof. The Zweistein Project controls changes along straight contacts and takes a large-scale limit to bound the number of deformations of a tileable pair.",
    works:[
      ["Christophe Bavard and Étienne Ghys", "Polygones du plan et polyèdres hyperboliques", "1992, §§1.2–1.3, pp. 209–210", "https://perso.ens-lyon.fr/ghys/articles/polygonesplan.pdf#page=4"],
      ["Ivan Izmestiev", "A general discrete Wirtinger inequality and spectra of discrete Laplacians", "Theorem 3, pp. 2 and 8–9", "https://arxiv.org/pdf/1502.03186#page=8"]
    ]
  },
  gold: {
    credit:"Adaptation of a stripe construction",
    note:"Equivalent density equations already appear in Kari, Labbé and Mostert’s analysis of Ammann’s Wang tiles. The Zweistein Project moves edges of hexagons so the crossing pattern can be read from their dimensions. The two-shape exclusion concerns this geometric template only.",
    works:[
      ["Jarkko Kari, Sébastien Labbé and Pieter Mostert", "An aperiodic set of Wang tiles for every quadratic irrational", "2026, pp. 3–5, Eq. (1.1) and Theorem B", "https://arxiv.org/pdf/2606.24693#page=3"]
    ]
  },
  junctions: {
    credit:"Adaptation of Kari’s multipliers",
    note:"Kari already used the multipliers 2 and ⅔ with balanced digit sequences on Wang tiles. The Zweistein Project turns one digit into a four-way junction. The geometry allows another tiling that repeats.",
    works:[
      ["Jarkko Kari", "A small aperiodic set of Wang tiles", "1996, pp. 260–263, Propositions 1–2", "https://vpoupet.github.io/coursM2/td/ref/kari96.pdf#page=2"]
    ]
  },
  sphinx: {
    credit:"Adaptation of the Sphinx substitution",
    note:"Gardner already showed nonperiodic Sphinx scaling and a periodic pairing. Lee and Moody describe the substitution. Goodman-Strauss enforces it using colors. Band and coauthors study periodic approximations for lattice substitutions. The Zweistein Project verifies a particular Sphinx repeat and uses it to rule out forcing by any fixed-radius recut of this unmarked source.",
    works:[
      ["Ram Band et al.", "Spectral approximation for substitution systems", "Proposition 1.3, p. 8 and Theorem 2.14, p. 12", "https://arxiv.org/pdf/2408.09282#page=8"],
      ["Martin Gardner", "Mathematical Games", "Scientific American, Jan. 1977, pp. 110 and 112", "https://web.ma.utexas.edu/users/radin/gardner.pdf#page=2"],
      ["Jeong-Yup Lee and Robert V. Moody", "Lattice Substitution Systems and Model Sets", "§5, pp. 15–16, Figs. 1–3", "https://arxiv.org/pdf/math/0002019#page=15"],
      ["Chaim Goodman-Strauss", "Matching Rules for the Sphinx Tiling Substitution", "2003 notes, 2016 preprint, theorem on p. 1", "https://arxiv.org/pdf/1608.07168#page=1"]
    ]
  }
};
