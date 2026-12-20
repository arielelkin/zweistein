// Run with node research/reviews/hat-colors.cjs. No canvas or DOM required.
"use strict";
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const {points,pieces} = require("../certificates/heptagon-window.json");
const source = fs.readFileSync(path.join(__dirname, "../searches/hat-colors.js"), "utf8");
const {modes,colors,palettes,legend} = eval(source + "\n;HatColors");

assert.deepEqual(modes.map(m => m.id), ["shape","position","hand","axis","metatile","supertile","strips"]);
const palette = {};
for (const {id,name,description,legend} of modes) {
  assert(name && description);
  palette[id] = legend.map(([label,hex]) => {
    assert(label);
    assert.match(hex, /^#[0-9a-f]{6}$/i);
    return hex;
  });
  assert.equal(new Set(palette[id]).size, legend.length);
}
assert.deepEqual(Object.values(palette).map(row => row.length), [2,5,2,3,4,4,4]);

// Read each polygon counterclockwise, starting at its unique unit edge.
// The other side lengths in order distinguish the two hands, even though
// the certificate gives *all* faces counterclockwise, including P₄.
function measure(face) {
  const edges = face.map(([x,y],i) => {
    const [u,v] = face[(i+1)%face.length];
    return {dx:u-x, dy:v-y, area:x*v-y*u, length:Math.hypot(u-x,v-y)};
  });
  if (edges.reduce((sum,e) => sum+e.area,0)<0) edges.reverse();
  const units = edges.filter(e => Math.abs(e.length-1)<1e-10);
  assert.equal(units.length,1);
  const [{dx,dy}] = units;
  const angle = 3*Math.atan2(dy,dx)/Math.PI;
  assert(Math.abs(angle-Math.round(angle))<1e-10);
  const start = edges.indexOf(units[0]);
  const rest = edges.slice(start+1).concat(edges.slice(0,start)).map(e => Math.round(e.length*1e8));
  return {axis:(Math.round(angle)+3)%3, rest};
}

const faces = pieces.map(piece => piece.map(i => [points[i][0]/200, points[i][1]*Math.sqrt(3)/200]));
const originals = {5:measure(faces[1]).rest, 7:measure(faces[4]).rest}; // §2
for (let k=0; k<6; ++k) for (const mirror of [0,1]) {
  const a = Math.cos(k*Math.PI/3), b = Math.sin(k*Math.PI/3);
  const rows = {};
  for (const id of ["shape","position","hand","axis"]) {
    rows[id] = colors(id,k,mirror,2,1);
    assert.equal(rows[id].length,5);
    assert.deepEqual(rows[id],colors(id,k,mirror,0,3));
  }
  faces.forEach((face,i) => {
    const {axis,rest} = measure(face.map(([x,y]) => {
      if (mirror) y = -y;
      return [a*x-b*y,b*x+a*y];
    }));
    const reference = originals[face.length];
    const hand = Number(rest[0] !== reference[0]);
    assert.deepEqual(rest, hand ? reference.slice().reverse() : reference);
    assert.equal(rows.hand[i],palette.hand[hand]);
    assert.equal(rows.axis[i],palette.axis[axis]);
    assert.equal(rows.shape[i],palette.shape[face.length===5 ? 0 : 1]);
    assert.equal(rows.position[i],palette.position[i]);
  });
}

// The H,T,P,F child counts give the sizes printed on the two legends.
const children = [[3,1,3,3],[1,0,0,0],[2,0,1,2],[2,0,1,3]];
const expand = sizes => children.map(row => row.reduce((sum,n,i) => sum+n*sizes[i],0));
const base = [4,1,2,2];
for (const [id,sizes] of [["metatile",base],["supertile",expand(expand(base))]]) {
  const {legend} = modes.find(m => m.id===id);
  sizes.forEach((n,i) => {
    assert.equal(legend[i][0],"HTPF"[i]+" · "+n+(n===1 ? " Hat" : " Hats"));
    for (let j=0; j<4; ++j) {
      const types = id==="metatile" ? [i,j] : [j,i];
      assert.deepEqual(colors(id,5,1,...types),Array(5).fill(palette[id][i]));
    }
  });
}
// Check assignments, not just colors. Changing palettes must preserve
// every equivalence class, including the neutral strip background.
assert.deepEqual(palettes.map(p => p.id),["original","lagoon","ember","iris","ink"]);
for (const mode of modes) {
  const keys = new Set();
  for (const {id,name,swatches} of palettes) {
    assert(name && swatches.length>=5);
    const table = legend(mode.id,id);
    assert.deepEqual(table.map(t=>t[0]),mode.legend.map(t=>t[0]));
    assert.equal(new Set(table.map(t=>t[1])).size,table.length);
    for(const [,hex] of table) assert.match(hex,/^#[a-f0-9]{6}$/i);
    keys.add(table.map(t=>t[1]).join(","));
    for (let k=0;k<6;k++) for (const m of [0,1]) for (let i=0;i<4;i++) {
      const row = colors(mode.id,k,m,i,3-i,id,i);
      const old = colors(mode.id,k,m,i,3-i,"original",i);
      assert.equal(row.length,5);
      assert.deepEqual(row,old.map(hex => table[palette[mode.id].indexOf(hex)][1]));
      if (mode.id==="strips") assert(row.every(hex => hex===table[i][1]));
    }
  }
  assert.equal(keys.size,palettes.length);
}
assert.deepEqual(legend("shape","unknown"),legend("shape","original"));
console.log("Verified seven modes, five palettes, 60 piece placements and 16 metatile type pairs.");
