const fs = require("node:fs"), vm = require("node:vm"), assert = require("node:assert/strict");
const G = vm.runInNewContext(fs.readFileSync("atlas/golden.js","utf8")+";GoldenStripes");
const {face, bit} = G.grid();
const [entry] = JSON.parse(fs.readFileSync("atlas/experiments/catalog/golden-stripe-hexagons.json"));
const patch = entry.patches[0];
assert.equal(G.record().id, entry.related);
assert.equal(patch.faces.length,400);
const classes = new Set();
for (let t=0;t<400;t++) {
  const i=t%20-10, j=Math.floor(t/20)-10;
  const f = face(i,j);
  assert.equal(JSON.stringify(f),JSON.stringify(patch.faces[t]));
  assert.equal(bit(i)*bit(j),patch.kinds[t]);
  const keys=[];
  for (const sign of [-1,1]) {
    for(let k=0;k<6;k++) {
      const row = Array.from({length:6},(_,x)=>f[(6+k+sign*x)%6]);
      keys.push(JSON.stringify(row.map(([x,y])=>row.map(([u,v])=>(x-u)**2+(y-v)**2))));
    }
  }
  classes.add(keys.sort()[0]);
}
assert.equal(classes.size,67);
for (const n of [1,2,3,5,8,13,21,34,40000000,40000001,12345678901234]) {
  const q = BigInt(n), s = q+2n*BigInt(G.floorAlpha(n));
  assert(s*s < 5n*q*q && (s+2n)**2n > 5n*q*q);
  assert.equal(G.floorAlpha(-n), -1-G.floorAlpha(n));
}
console.log("Passed golden-stripe renderer, 400 cells and 67 sample shapes.");
