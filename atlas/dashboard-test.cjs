// Test the assembled artifact with the same Node installation as the Fibonacci check.
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const html = fs.readFileSync(process.argv[2] || "dist/index.html", "utf8");
assert(html.includes("<title>The Zweistein Project · Two convex tiles</title>"));
assert(html.includes('rel="canonical" href="https://zweistein.arivibes.com/"'));
assert(html.includes('class="repo" href="https://github.com/arielelkin/zweistein"'));
assert(html.includes('aria-label="The Zweistein Project home"'));
assert(html.includes('endsWith("/zweistein-results.html")'));
const ids = [...html.matchAll(/\sid="([^"]+)"/g)].map(m => m[1]);
assert.equal(new Set(ids).size, ids.length, "duplicate DOM id");
assert.doesNotMatch(html, /<(?:script|img)\b[^>]*\ssrc=/, "must work offline");
new vm.Script(html.match(/<script>([\s\S]+?)<\/script>/)[1]);
function embedded(id) {
  const match = html.match(new RegExp('<script id="' + id + '" type="application/json">(.+?)</script>'));
  return JSON.parse(match[1]);
}
const data = embedded("snapshot");
const verified = new Map(embedded("data").map(e => [e.id, e]));
const experiments = new Map(embedded("experiments-data").map(e => [e.id, e]));
for (const [, path] of html.matchAll(/href="https:\/\/github.com\/arielelkin\/zweistein\/blob\/main\/([^"#]+)/g)) {
  assert(fs.existsSync(path), path);
}
for (const id of ["overview", "experiments", "verified", "view", "recent", "experiment-plot"]) {
  assert(ids.includes(id), id);
}

// Catch changes in species identity or relative scale across the two renderers.
// Match cyclic pairwise distances, allowing either hand and one global rescaling.
function distances(face) {
  return face.map(([x, y]) => face.map(([a, b]) => Math.hypot(x - a, y - b)));
}
const crown = experiments.get("regular-pentagon-deep-crown");
assert.equal(crown.related, "crown-4");
const patch = crown.patches[0], cell = verified.get(crown.related);
assert.equal(patch.faces.length, 161);
assert.equal(cell.faces.length, 4);
const diameter = p => Math.max(...p.faces.flatMap(f => distances(f).flat()));
const scale = diameter(patch) / diameter(cell);
for (const [j, face] of patch.faces.entries()) {
  const D = distances(face), n = face.length;
  const E = distances(cell.faces[cell.kinds.indexOf(patch.kinds[j])]);
  assert.equal(E.length, n);
  assert(E.some((_, k) => [1, -1].some(hand => {
    const pos = i => (k + n + i * hand) % n;
    return D.every((row, i) => row.every((d, l) =>
      Math.abs(d - scale * E[pos(i)][pos(l)]) < 1e-7));
  })), "crown geometry mismatch");
}

assert.deepEqual([data.sample, data.joint, data.candidates.length], [1000, 126, 14]);
assert.equal(data.candidates[0].name, "free-0-1306");
assert.equal(Math.max(...data.candidates.flatMap(r => r.depths)).toFixed(3), "0.368");
assert.equal(data.controls.length, 4);
assert(data.controls.every(row => Math.max(...row.depths) > 1.5));
assert.equal(data.q6.total, 45);
assert.deepEqual(data.q6.repeats, [8, 10, 13, 15, 16, 37]);
for (const n of data.q6.repeats) assert(verified.has("record-" + n));

assert.deepEqual(data.trials.map(t => [t.name, t.states.length]), [["013", 28], ["015", 33]]);
for (const {states} of data.trials) {
  assert.equal(states[0].children.length, 12);
  assert.deepEqual(states.flatMap(s => s.children).sort((a,b) => a-b),
    states.slice(1).map((_, i) => i+1));
  for (const [i, state] of states.entries()) {
    const [[a,b],[c,d]] = state.rays;
    assert(a*d-b*c > 0, "counterclockwise gap under 180 degrees");
    for (const id of state.children) {
      assert(id > i && state.faces.length < states[id].faces.length);
      assert.deepEqual(states[id].faces.slice(0, state.faces.length), state.faces);
    }
  }
}

// Both renderings must agree with the independent order-four expansion.
const Sphinx = vm.runInNewContext(fs.readFileSync("atlas/sphinx.js","utf8")+"; Sphinx");
const cert = JSON.parse(fs.readFileSync("research/certificates/sphinx-plane-examples-2026-12-18.json"));
for (const split of [false,true]) {
  const polygons=[];
  Sphinx.visit(4,split,()=>true,face=>polygons.push(face));
  const canonical = faces=>faces.map(face=>JSON.stringify(face)).sort();
  const expected = split ? cert.drawing.triangle_trapezoid_faces.map(t=>t.polygon) : cert.drawing.source_sphinxes;
  assert.deepEqual(canonical(polygons),canonical(expected));
}

const collision=experiments.get("pinwheel-forced-overlap").patches[0];
const spin=JSON.parse(fs.readFileSync("research/certificates/pinwheel-spin.json")).results[4].diagnostic;
assert.deepEqual(collision.faces,spin.choices.map(c=>c.polygon));
for(const face of collision.faces) {
  const [x,y]=collision.conflict;
  face.forEach(([a,b],i)=>{
    const [c,d]=face[(i+1)%face.length];
    assert((c-a)*(y-b)-(d-b)*(x-a)>0,"strict interior overlap");
  });
}
assert.deepEqual(experiments.get("fault-bank-words").patches[1].faces,
 JSON.parse(fs.readFileSync("research/certificates/fault-bank-words.json")).drawing.polygons);
assert.equal([...verified.keys()].filter(id=>id.startsWith("mirror-pentagon-")).length,6);
assert.equal([...verified.keys()].filter(id=>id.startsWith("rotor-")).length,3);

const assemblies=experiments.get("dimer-inflation").patches;
const faceArea=face=>Math.abs(face.reduce((sum,[x,y],i)=>{
  const [u,v]=face[(i+1)%face.length];
  return sum+x*v-y*u;
},0))/2;
const tileArea=p=>p.faces.reduce((sum,f)=>sum+faceArea(f),0);
assert.deepEqual(assemblies.map(p=>p.faces.length),[8,2,8,2,2,8,32,128]);
for (const i of [0,2]) {
  const target=faceArea(assemblies[i].outline);
  assert(Math.abs(target/tileArea(assemblies[i+1])-9)<1e-8);
  assert(tileArea(assemblies[i])<target);
}
for (const i of [5,6,7]) assert(Math.abs(tileArea(assemblies[i])/tileArea(assemblies[i-1])-4)<1e-8);
assert.equal(experiments.get("cairo-shared-connectors").patches[0].faces.length,24);
assert.equal(experiments.get("fault-bank-words").status,"retired");
assert.equal([...verified.keys()].filter(id=>id.startsWith("mirror-heptagon-")).length,6);

const frontier=experiments.get("oblique-frontier").patches;
assert.equal(frontier.length,24);
assert.equal(new Set(frontier.map(p=>p.repeat)).size,24);
assert.equal(frontier.slice(1).reduce((sum,p)=>sum+p.costs[1]-p.costs[0],0),2139);
for(const [i,p] of frontier.entries()) {
  const motif=verified.get(p.repeat);
  assert.equal(p.faces.length,i?24:66);
  if(!i) assert.equal(motif.faces.length,6);
  const ratio=diameter(p)/diameter(motif);
  for (const [j,f] of p.faces.entries()) {
    const target=motif.faces[motif.kinds.indexOf(p.kinds[j])];
    const chords=face=>distances(face).flat().sort((x,y)=>x-y);
    const ds=chords(target);
    assert.equal(f.length,target.length);
    assert(chords(f).every((v,k)=>Math.abs(v-ds[k]*ratio)<1e-7));
  }
}
for(const n of [4,6,8]) {
  const cell=verified.get("obtuse-minimum-"+n);
  assert.equal(cell.faces.length,n);
  assert.equal(cell.faces.filter(f=>f.length===5).length,n/2);
  assert.equal(cell.faces.filter(f=>f.length===7).length,n/2);
}
assert.equal(experiments.get("cairo-shared-connectors").status,"retired");


assert(ids.includes("results") && ids.includes("nav-results"));
const chapters=[...html.matchAll(/^    \["(\w+)","[^"]+","[^"]+","[^"]+",$/gm)].map(m=>m[1]);
assert.deepEqual(chapters,["eight","period","rank","area","banks","gold","junctions","sphinx"]);
for(const [,path] of html.matchAll(/^      "((?:lemmas|searches)\/[^"]+\.md)", \w+\],?$/gm))
  assert(fs.existsSync("research/"+path), path);
assert.equal([...verified.keys()].filter(k=>k.startsWith("oblique-lattice-")).length,85);
for(const [k,n] of [[4,12],[4,16],[3,16]])
  assert.equal(verified.get("obtuse-"+k+"-lengths-"+n).faces.length,n);
const conflicts=experiments.get("oblique-blocker").patches.filter(p=>p.conflict);
assert.equal(conflicts.length,8);
for(const p of conflicts){
  const [x,y]=p.conflict;
  for(const f of p.faces.slice(-2))
    assert(f.every(([a,b],i)=>{
      const [u,v]=f[(i+1)%f.length];
      return (a-x)*(v-y)-(b-y)*(u-x)>0;
    }));
}
for(const p of experiments.get("oblique-long-controls").patches)
  assert.equal(verified.get(p.repeat).faces.length,8);
for(const [,path] of html.matchAll(/link\(repo\+"((?:lemmas|reviews)\/[^"]+\.md)"/g))
  assert(fs.existsSync("research/"+path), path);
const Multiplier=vm.runInNewContext(fs.readFileSync("atlas/multiplier.js","utf8")+"; Multiplier");
const species=new Set();
for(let j=-60;j<=60;j++){
  const [n,d]=Multiplier.ratio(j);
  assert(n>=d && n<3n*d);
  const [u,v]=Multiplier.ratio(j+1);
  assert.equal(2n*n*v,(2n*n>=3n*d?3n:1n)*u*d);
  for(let i=-40;i<40;i++){
    const t=Multiplier.tile(i,j);
    species.add(t.kind);
    const ref=Multiplier.record().faces[t.kind];
    const chords=face=>distances(face).flat().sort((x,y)=>x-y);
    assert.deepEqual(chords(t.polygon),chords(ref));
    assert.equal(Multiplier.split(i,j),Number(Math.floor((i+1)*Number(n)/Number(d))-Math.floor(i*Number(n)/Number(d))!==3));
  }
}
assert.equal(species.size,4);
assert.equal(experiments.get("cairo-resonant-seam").patches[2].faces.length,84);

const exactJunctions=[
  [[0,0],[10,0],[11,9],[9,11],[1,9]],
  [[0,0],[9,1],[11,9],[9,11],[1,9]],
  [[-1,1],[1,-1],[10,0],[11,9],[9,11],[1,9]],
  [[-1,1],[1,-1],[9,1],[11,9],[9,11],[1,9]]
];
assert.deepEqual(JSON.parse(JSON.stringify(Multiplier.record().faces)),exactJunctions);
for(const [id,n] of [["obtuse-three-197",4],["obtuse-three-267",12],["obtuse-binary-six",6],
  ["multiplier-hexagon-alone",1]])assert.equal(verified.get(id).faces.length,n);
assert.equal(verified.get("regular-multiple").faces.length,
  JSON.parse(fs.readFileSync("research/certificates/regular-multiple.json")).drawing.faces.length);


const credits=vm.runInNewContext(fs.readFileSync("atlas/attribution.js","utf8")+"; Attribution");
assert.deepEqual(Object.keys(credits).sort(),[...chapters].sort());
for(const [chapter,{credit,note,works}] of Object.entries(credits)){
  assert(credit && note && works.length,chapter);
  for(const [author,title,locator,href] of works){
    assert(author && title && locator && new URL(href).protocol==="https:",chapter);
    assert(html.includes(href),href);
  }
}
assert(fs.existsSync("research/literature/results-priority-2026-12-18.md"));
for(const n of [3,6,9,12]){
  const octagon=verified.get("obtuse-octagon-"+n);
  assert.equal(octagon.faces.filter(f=>f.length===5).length,2*n/3);
  assert.equal(octagon.faces.filter(f=>f.length===8).length,n/3);
}
assert.equal(verified.get("sphinx-legal-star-periodic").faces.length,2);
console.log("Dashboard geometry, sources, evidence, and cohort counts passed.");
const audit=embedded("source-audit");
assert.equal(audit.raw,fs.readFileSync("research/literature/results-priority-2026-12-18.md","utf8"));
for(const [,title] of html.matchAll(/^    \["\w+","([^"]+)","[^"]+","[^"]+",$/gm)){
  assert(audit.chapters[title]?.includes("<a href="),title);
  assert(!audit.chapters[title].includes("]("),title);
}

const papers=embedded("documents");
for(const [,path] of html.matchAll(/^      "((?:lemmas|searches)\/[^"]+\.md)", \w+\],?$/gm))
  assert.equal(papers["research/"+path], fs.readFileSync("research/"+path,"utf8"));
for(const path of ["lemmas/obtuse-three-final.md","lemmas/obtuse-four.md","lemmas/sphinx-periodic-approximants.md",
  "reviews/sphinx-approximants-equality-review.md"]) assert(papers["research/"+path]);

const bee=experiments.get("a2-labels");
assert.equal(bee.related,"golden-bee-unmarked");
assert.equal(verified.get(bee.related).faces.length,1);
assert.deepEqual(bee.patches.map(p=>p.faces.length),[21,169]);
const a2=JSON.parse(fs.readFileSync("research/certificates/a2-seam-exchange.json"));
const states=a2.assignment.states;
assert.deepEqual(bee.patches[1].kinds,Object.keys(states).map(i=>states[i].length-4));
const cuts=experiments.get("a2-forced-neighbors").patches;
assert.deepEqual(cuts.map(p=>p.kinds),[[0,0,1,1],[0,1,0,1],[1,1,0,0]]);
for(const p of cuts) {
  for(const [x,y] of p.joint)
    assert.equal(p.faces.filter(f=>f.some(([u,v])=>x===u&&y===v)).length,3);
  assert(p.faces.every((f,i)=>f.length===5+p.kinds[i]));
}

const slot=experiments.get("sliding-contact").patches[0];
assert.equal(slot.repeat,"sphinx-sliding-slot");
assert.equal(slot.motif,6);
assert.equal(verified.get(slot.repeat).faces.length,6);
assert.equal(slot.faces.length,90);
assert.deepEqual(slot.kinds.slice(0,6),[0,1,1,0,1,1]);
assert(Math.abs(tileArea(slot)-15*Math.sqrt(3))<1e-8);
const shifts=new Set();
for(let i=0;i<slot.faces.length;i+=6) {
  const offset=slot.faces[i][0].map((x,j)=>x-slot.faces[0][0][j]);
  const [col,row]=[offset[0],offset[1]/Math.sqrt(3)];
  assert(Math.abs(col-Math.round(col))+Math.abs(row-Math.round(row))<1e-8);
  shifts.add([Math.round(col),Math.round(row)].join(","));
  for(let k=0;k<6;k++){
    assert.equal(slot.kinds[i+k],slot.kinds[k]);
    slot.faces[i+k].forEach((p,v)=>p.forEach((x,j)=>assert(Math.abs(x-slot.faces[k][v][j]-offset[j])<1e-8)));
  }
}
assert.equal(shifts.size,15);
assert(papers["research/counterexamples/sphinx-sliding-slot.md"]);
assert(papers["research/reviews/a2-seam-chord-independent.md"]);

const unit=experiments.get("equilateral-partners").patches;
assert.deepEqual(unit.map(p=>verified.get(p.repeat).faces.length),[4,6,8,4]);
assert.equal(new Set(unit.map(p=>JSON.stringify(p.faces[0]))).size,2);
assert.equal(new Set(unit.slice(0,3).map(p=>JSON.stringify(p.faces[0]))).size,1);
for(const p of unit) {
  assert.deepEqual(p.bounds,unit[0].bounds);
  assert.equal(p.faces.length,6);
  for(const [i,f] of p.faces.entries()){
    assert.equal(f.length,p.kinds[i]?7:5);
    for(const [j,[x,y]] of f.entries()){
      const [u,v]=f[(j+1)%f.length];
      assert(Math.abs(Math.hypot(u-x,v-y)-1)<1e-8);
    }
    if(i>0)for(const j of [i-1,i%5]){
      const [x,y]=p.faces[0][j];
      assert(f.some(([u,v])=>Math.hypot(u-x,v-y)<1e-8));
    }
  }
}
for(const file of ["unit-projection","sphinx-slots","a2-acute"])
  assert(papers["research/reviews/"+file+"-independent.md"]);
assert.equal(papers["research/literature/2026-12-18-one-period-priority.md"],
  fs.readFileSync("research/literature/2026-12-18-one-period-priority.md","utf8"));

for(const doc of ["lemmas/eight-length-rank.md","lemmas/block-sign-variation.md",
  "reviews/block-sign-and-eight-independent.md","lemmas/periodic-area-pencil.md"])
  assert.equal(papers["research/"+doc],fs.readFileSync("research/"+doc,"utf8"));
assert(audit.chapters["Nine independent lengths"].includes("eight-length-rank.md"));
assert(!html.includes("Here the missing step is existence."));

for(const path of [data.q6.review, "research/discovery/smith-refinement-2026-12-01.md",
  "research/searches/staggered-fibonacci-voronoi-sol-2026-10-19.md",
  "research/lemmas/unit-census.md","research/reviews/unit-census-independent.md"])
  assert.equal(papers[path],fs.readFileSync(path,"utf8"));
for(const excerpt of Object.values(audit.chapters))
  for(const [,path] of excerpt.matchAll(/arielelkin\/zweistein\/blob\/main\/([\w./-]+\.md)/g))
    assert(papers[path],path);
const [turn,shifted]=experiments.get("penrose-moving-chords").patches;
assert.equal(shifted.repeat,"split-hexagon-a-alone");
assert.equal(shifted.faces.length,18);
assert.equal(turn.joint.length,2);
const midpointSum=turn.joint[0].map((x,i)=>x+turn.joint[1][i]);
for(const [x,y] of turn.faces[0])
  assert(turn.faces[1].some(([u,v])=>x+u===midpointSum[0]&&y+v===midpointSum[1]));
