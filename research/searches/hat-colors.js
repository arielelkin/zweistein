// Structural views of the five convex pieces in §§2–3 of zweistein.md.
// All rows follow the order P₁, P₂, P₃, P₄, Q in heptagon-window.json.
const HatColors = (() => {
  "use strict";
  const modes = [
    {
      id: "shape", name: "Congruence",
      description: "Color by shape. All four pentagons in each five-piece group share one color, even when turned or flipped. The heptagon gets the other color.",
      legend: [["Pentagon", "#df9f70"], ["Heptagon", "#77a99a"]]
    },
    {
      id: "position", name: "Position in Hat",
      description: "Each color marks a different place in the five-piece group called a Hat. P₄ touches both P₁ and P₃. P₂ sits apart from the other pentagons.",
      legend: [["P₁", "#f7c467"], ["P₂", "#b894c9"], ["P₃", "#ee8b72"],
               ["P₄", "#77b1be"], ["Heptagon", "#f6e5bb"]]
    },
    {
      id: "hand", name: "Handedness",
      description: "Color separates a tile from its mirror image. Turning a tile keeps its color. Flipping it changes its color.",
      legend: [["Original", "#d2e8e4"], ["Reflected", "#c6779b"]]
    },
    {
      id: "axis", name: "Unit edge",
      description: "Each tile has one side of length 1. Tiles share a color when those sides are parallel, even if they point in opposite directions.",
      legend: [["Horizontal · 0°", "#70b7cf"], ["Rising · 60°", "#eba26b"], ["Falling · 120°", "#bdabda"]]
    },
    {
      id: "metatile", name: "Metatiles",
      description: "A metatile is a group of Hats. Each color identifies one kind of group. P and F both contain two Hats, but grow differently.",
      legend: [["H · 4 Hats", "#8fb598"], ["T · 1 Hat", "#f1d777"],
               ["P · 2 Hats", "#8eaacd"], ["F · 2 Hats", "#e89178"]]
    },
    {
      id: "supertile", name: "Larger metatiles",
      description: "Two levels up, each group contains 25 to 169 Hats. Neighboring groups share a color when they are the same type.",
      legend: [["H · 169 Hats", "#ac9bca"], ["T · 25 Hats", "#e99498"],
               ["P · 96 Hats", "#7ec5b0"], ["F · 112 Hats", "#edd298"]]
    },
    {
      id: "strips", name: "Long strips",
      description: "Follow a row of 16 or more heptagons. Its direction determines the color of the Hats around it. Shorter rows stay pale.",
      legend: [["Across", "#eb9056"], ["Rising", "#46999b"],
               ["Falling", "#ad83c9"], ["Other Hats", "#eeeade"]]
    }
  ];

  // The original uses a separate palette for each property. The others
  // have five ordered colors, plus a quieter background for short rows.
  const palettes = [
    {id:"original", name:"Original", swatches:["#df9f70","#77a99a","#b894c9","#f7c467","#77b1be"]},
    {id:"lagoon", name:"Lagoon", swatches:["#167389","#a8e7c4","#f6b369","#66bad7","#fae7a5"], paper:"#e7efec"},
    {id:"ember", name:"Ember", swatches:["#cd4951","#ffc45a","#8667ab","#ed8664","#fddea9"], paper:"#f9eae1"},
    {id:"iris", name:"Iris", swatches:["#5654a5","#f6aecf","#3cbea7","#a397ef","#f8dc83"], paper:"#eff0f8"},
    {id:"ink", name:"Ink", swatches:["#485057","#e5e9e9","#939da2","#667277","#bbc5c8"], paper:"#f7f5ee"}
  ];

  // Cache all rows once. Both the legend and the drawing use this table.
  function makePalette(palette) {
    const legends = new Map(), fills = {};
    for (const {id,legend} of modes) {
      const row = legend.map(([label,hex],i) => {
        if (palette.id==="original") return [label,hex];
        // Keep all three strip colors distinct from the paper.
        const index = id==="strips" && palette.id==="ink" ? [0,2,4][i] : i;
        return [label, id==="strips" && i===3 ? palette.paper : palette.swatches[index]];
      });
      legends.set(id,row);
      fills[id] = row.map(([,hex]) => hex);
    }
    const plain = row => row.map(hex => Array(5).fill(hex));
    return {
      legends, shape:[0,0,0,0,1].map(i => fills.shape[i]), position:fills.position,
      hand:[0,1].map(m => [m,m,m,1-m,m].map(i => fills.hand[i])),
      // Unit sides 1→2, 6→7, 10→11, 11→12 and 3→4. In sixth-turns
      // modulo 3, reflection negates a direction before rotation adds k.
      axis:[0,1].map(m => [0,1,2].map(k =>
        [2,2,1,0,1].map(d => fills.axis[(k + (m ? 3-d : d)) % 3]))),
      metatile:plain(fills.metatile), supertile:plain(fills.supertile),
      strips:plain(fills.strips)
    };
  }
  const themes = new Map(palettes.map(p => [p.id, makePalette(p)]));
  const resolve = palette => themes.get(palette) || themes.get("original");
  const legend = (id,palette) => resolve(palette).legends.get(id);
  function colors(id,k,mirror,base,supertype,palette,stripIndex=3) {
    const rows = resolve(palette);
    switch (id) {
      case "position": return rows.position;
      case "hand": return rows.hand[+mirror];
      case "axis": return rows.axis[+mirror][k%3];
      case "metatile": return rows.metatile[base];
      case "supertile": return rows.supertile[supertype];
      case "strips": return rows.strips[stripIndex];
      default: return rows.shape;
    }
  }

  return {modes, palettes, legend, colors};
})();
