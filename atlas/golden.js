// Integer coordinates from research/searches/golden-stripe-hexagons.md.
// Only the final camera transform uses fractional drawing coordinates.
const GoldenStripes = (() => {
  function root(n) {
    if (n < 2n) return n;
    let r = 1n << BigInt(Math.ceil(n.toString(2).length / 2));
    for (;;) {
      const t = (r + n / r) / 2n;
      if (t >= r) return r;
      r = t;
    }
  }

  function floorAlpha(i) {
    if (i < 0) return -1 - floorAlpha(-i);
    if (i <= 40000000) {
      // Here 5*i*i and both comparison squares are safe integers.
      const n = 5 * i * i;
      let r = Math.floor(Math.sqrt(n));
      if (r*r > n) r--;
      if ((r+1)*(r+1) <= n) r++;
      return Math.floor((r-i)/2);
    }
    const a = BigInt(i);
    return Number((root(5n*a*a)-a)/2n);
  }

  function grid() {
    const cache = new Map();
    function p(i) {
      if (!cache.has(i)) cache.set(i, floorAlpha(i));
      return cache.get(i);
    }
    const bit = i => p(i+1) - p(i);
    const k = (i,j) => p(i*(j+p(j)));
    const X = (i,j) => 10*i - 3*j + 2 + p(i)*bit(j) - k(i,j+1) + k(i,j);
    const Y = (i,j) => 9*j - 3*i + 1 + k(i+1,j) - k(i,j);
    function face(i,j) {
      const left = X(i,j), right = X(i+1,j), bottom = Y(i,j), top = Y(i,j+1);
      return [[X(i,j-1),bottom], [right,bottom], [right,Y(i+1,j+1)],
              [X(i+1,j+1),top], [left,top], [left,Y(i-1,j)]];
    }
    return {face, bit};
  }

  function record() {
    const {face} = grid();
    return {
      id: "golden-stripe-hexagons", special: "golden", name: "Crossing golden stripes",
      doc: "research/searches/golden-stripe-hexagons.md",
      group: "Many hexagons", basis: null, kinds: [0,1], faces: [face(0,0),face(1,1)],
      details: "The stripe arithmetic follows Kari, Labbé and Mostert (Theorem 8.1). Color groups hexagons by width plus height. The larger total marks crossings of two sequences with irrational frequency. This tiling has no translation symmetry. Other arrangements of the same shapes could repeat."
    };
  }

  function draw(g,w,h,options) {
    const {zoom,pan,mode,minimum,thumbnail} = options;
    const s = (thumbnail ? Math.min(w/55,h/48) : Math.min(w/118,h/88)) * zoom;
    const ox = w/2 + pan[0], oy = h/2 + pan[1];
    // Invert the average grid map. Bound the floor and carry errors plus a face.
    const A = 10 - (Math.sqrt(5)-1)/2, det = 10*A-9;
    const x = -pan[0]/s, y = pan[1]/s;
    const ci = (10*x+3*y)/det, cj = (3*x+A*y)/det;
    const di = (10*w+3*h)/(2*s*det)+3, dj = (3*w+A*h)/(2*s*det)+3;
    const {face,bit} = grid();
    const col = schemes[mode] || schemes.clay;
    g.lineJoin = "round";
    g.lineWidth = Math.max(.55, Math.min(1.7, .18*s));
    g.strokeStyle = col[2];
    for (let i=Math.floor(ci-di); i<=ci+di; i++) {
      for (let j=Math.floor(cj-dj); j<=cj+dj; j++) {
        const a = bit(i), b = bit(j);
        g.fillStyle = mode === "graph" ? palette(mod(i+j,Math.max(3,minimum))) :
          mode === "bands" ? ["#e7bb80","#9db9a7","#aa8eaf","#9cbdc9"][a+2*b] : col[a*b];
        path(g,face(i,j).map(([x,y]) => [ox+s*x,oy-s*y]));
        g.fill();
        g.stroke();
      }
    }
  }
  return {record, grid, draw, floorAlpha};
})();
