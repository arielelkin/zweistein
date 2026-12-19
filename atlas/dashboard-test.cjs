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
assert.deepEqual(chapters,["pentagons","regular","hexagons","eight","period","rank","finite","sphinx"]);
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
for(const words of ["00101-0010111","00001-0001011"]){
  const cell=verified.get("obtuse-binary-"+words);
  assert.equal(cell.doc,"research/lemmas/obtuse-binary-closure.md");
  assert.deepEqual(cell.faces.map(face=>face.length),[...Array(8).fill(5),...Array(8).fill(7)]);
}
for(const j of [2,3])for(const deformed of [false,true]){
  const cell=verified.get((deformed?"golden-filler-deformed-":"golden-filler-")+j);
  assert.equal(cell.doc,deformed?"research/reviews/golden-filler-deformation.md":"research/reviews/golden-filler-partial.md");
  assert.deepEqual(cell.faces.map(face=>face.length),[7,7,5,5,5,5]);
  const lengths=face=>face.map(([x,y],i)=>{
    const [u,v]=face[(i+1)%face.length];
    return Math.hypot(u-x,v-y);
  });
  const sides=lengths(cell.faces[2]);
  const unit=Math.min(...sides);
  assert.equal(new Set(sides.map(s=>(s/unit).toFixed(6))).size,deformed?3:1);
  const target=(j===2?Math.sqrt(5):2)+(deformed?0.001:0);
  assert(Math.abs(Math.max(...lengths(cell.faces[0]))/unit-target)<1e-8);
}
{
  const cell=verified.get("golden-filler-short-side-3");
  assert.equal(cell.doc,"research/searches/golden-filler-corona-extension.md");
  assert.deepEqual(cell.faces.map(face=>face.length),[5,5,5,5,7,7]);
  const face=cell.faces[4];
  const sides=face.map(([x,y],i)=>Math.hypot(x-face[(i+1)%7][0],y-face[(i+1)%7][1]));
  assert.equal(sides[4],Math.min(...sides));
  assert.equal((100*sides[4]/Math.max(...sides)).toFixed(3),"0.085");
}
for(const [id,p,q] of [[239,8,2],[906,8,2],[575,4,12],[759,16,4],[46,10,2],[49,5,1]]){
  const cell=verified.get("cairo-ring-"+id);
  assert.equal(cell.doc,"research/lemmas/cairo-ring.md");
  assert.deepEqual(cell.faces.map(face=>face.length),Array(p+q).fill(5));
  assert.deepEqual(cell.kinds.slice().sort(),[...Array(p).fill(0),...Array(q).fill(1)]);
}
// The chapter marks two right angles per tile. The two Cairo examples
// have six T-junctions each, distributed differently across the hosts.
for(const id of ["cairo-repeat-356-34-0","cairo-repeat-356-34-1","right-pentagon-isolated-angle",
  "opposite-cut-overlapping-lengths","opposite-cut-singleton-wheel"]){
  const {faces,kinds,basis:[u,v]}=verified.get(id);
  faces.forEach((face,i)=>{
    const right=[];
    let hosts=0;
    face.forEach(([x,y],j)=>{
      const [a,b]=face[(j+1)%face.length], [c,d]=face[(j+face.length-1)%face.length];
      if(Math.abs((a-x)*(c-x)+(b-y)*(d-y))<1e-8)right.push(j);
      if(!id.startsWith("cairo"))return;
      const cuts=new Set();
      for(const [p,q] of faces.flat())for(let m=-2;m<=2;m++)for(let n=-2;n<=2;n++){
        const dx=p+m*u[0]+n*v[0]-x, dy=q+m*u[1]+n*v[1]-y;
        const t=(dx*(a-x)+dy*(b-y))/((a-x)**2+(b-y)**2);
        if(t>1e-7&&t<1-1e-7&&Math.abs(dx*(b-y)-dy*(a-x))<1e-8)cuts.add(Math.round(t*1e6));
      }
      hosts+=cuts.size;
    });
    assert.equal(right.length,2,id);
    if(face.length===6)assert.equal(right[1]-right[0],3);
    if(id.startsWith("cairo"))assert.equal(hosts,id.endsWith("-0")?3*kinds[i]:1);
  });
}
const cairoMaps=JSON.parse(fs.readFileSync("research/certificates/cairo-repeated-maps.json"));
assert.equal(cairoMaps.length,14);
for(const [pattern,flat,chamber,faces] of cairoMaps){
  const cell=verified.get(`cairo-repeat-${pattern}-${flat}-${chamber}`);
  assert.equal(cell.doc,"research/lemmas/cairo-repeated.md");
  assert(cell.faces.every(f=>f.length===5));
  const copies=cell.faces.length/faces.length;
  assert(Number.isInteger(copies)&&copies>0);
  for(const kind of [0,1]){
    assert.equal(cell.kinds.filter(k=>k===kind).length,copies*faces.filter(f=>f.kind===kind).length);
  }
}
for(const [name,kinds] of [["glide-strips",[0,0,1,1]],["crossed-annulus",[0,1,0,1]]]){
  const cell=verified.get("right-pentagon-mixed-"+name);
  assert.equal(cell.doc,"research/lemmas/three-angle-right-"+name+".md");
  assert.deepEqual(cell.kinds,kinds);
  assert.deepEqual(cell.faces.map(face=>face.length),[5,5,5,5]);
}
{
  const cell=verified.get("right-pentagon-isolated-angle");
  assert.equal(cell.doc,"research/searches/three-angle-right-isolated-corona.md");
  assert.deepEqual(cell.kinds.slice().sort(),[0,0,0,0,0,0,1,1]);
  cell.faces.forEach((face,i)=>{
    const angles=face.map(([x,y],j)=>{
      const [a,b]=face[(j+4)%5], [c,d]=face[(j+1)%5];
      return Math.acos(((a-x)*(c-x)+(b-y)*(d-y))/(Math.hypot(a-x,b-y)*Math.hypot(c-x,d-y)));
    });
    const widest=angles.indexOf(Math.max(...angles));
    const neighbors=[angles[(widest+4)%5],angles[(widest+1)%5]].sort((a,b)=>a-b);
    assert(Math.abs(angles[widest]-6*Math.PI/7)<1e-8);
    assert(Math.abs(neighbors[0]-Math.PI/2)<1e-8);
    assert(Math.abs(neighbors[1]-(cell.kinds[i]?4*Math.PI/7:Math.PI/2))<1e-8);
  });
}
{
  const cell=verified.get("opposite-cut-overlapping-lengths");
  assert.equal(cell.doc,"research/lemmas/opposite-cut-mixed-contact-filter.md");
  assert.deepEqual(cell.kinds,[0,0,1,1]);
  assert.deepEqual(cell.faces.map(face=>face.length),[6,6,6,6]);
  const {pruning,witness}=JSON.parse(fs.readFileSync("research/certificates/opposite-cut-overlapping-lengths.json"));
  assert.deepEqual(pruning,[[72,24],[48,0]]);
  assert.equal(witness.coordinate_scale,1);
  assert.deepEqual(witness.period_vectors,[[36,-20],[-13,15]]);
}
{
  const cell=verified.get("opposite-cut-singleton-wheel");
  assert.equal(cell.doc,"research/lemmas/opposite-cut-symbolic-hexagonal-reduction.md");
  assert.deepEqual(cell.kinds,[1,1]);
  assert.deepEqual(cell.faces.map(face=>face.length),[6,6]);
  const {witness}=JSON.parse(fs.readFileSync("research/certificates/opposite-cut-singleton-wheel.json"));
  assert.deepEqual(witness.period_vectors,[[3,-9],[14,-6]]);
  const [first,second]=witness.placements;
  assert.deepEqual(first.polygon.map(([x,y])=>[14-x,7-y]),second.polygon);
}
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
assert.equal(audit.update,fs.readFileSync("research/literature/website-2026-12-19.md","utf8"));
for(const name of ["Pentagons","Hexagons","Nine independent lengths"])
  assert(audit.chapters[name].includes("19 December 2026"));
assert.equal(audit.raw,fs.readFileSync("research/literature/results-priority-2026-12-18.md","utf8"));
for(const [,title] of html.matchAll(/^    \["\w+","([^"]+)","[^"]+","[^"]+",$/gm)){
  assert(audit.chapters[title]?.includes("<a href="),title);
  assert(!audit.chapters[title].includes("]("),title);
  assert(!/\b(?:Keep|Retire) /.test(audit.chapters[title]),title);
}

assert(!html.includes("r-origin"));
assert(audit.chapters.Pentagons.includes("three-angle-pentagon-finite-reduction.md"));
assert(audit.chapters.Hexagons.includes("opposite-mark-mixed.md"));
assert(html.indexOf('id="r-credit"')>html.indexOf('id="r-explain"'));
for(const group of ["constructions","structural"])
  assert.equal(audit[group],fs.readFileSync("research/literature/priority-"+group+"-2026-12-19.md","utf8"));
const starWitness=embedded("star-witness");
const seed=JSON.parse(fs.readFileSync("research/certificates/sphinx-periodic-approximants.json"));
assert.deepEqual(starWitness,{stars:seed.stars,...seed.drawing});
assert.equal(starWitness.stars.length,6);
for(const {centered_polygons,vertex,order4_vertex} of starWitness.stars){
  for(const [patch,[x,y]] of [[starWitness.periodic_patch,vertex],[starWitness.order4_sphinxes,order4_vertex]]){
    for(const f of centered_polygons)
      assert(patch.some(other=>JSON.stringify(other)===JSON.stringify(f.map(([a,b])=>[a+x,b+y]))));
  }
}
const motif=embedded("length-motif");
const original=JSON.parse(fs.readFileSync("research/certificates/unrestricted-obtuse-motifs.json")).drawings[0];
assert.deepEqual(motif,{faces:original.faces,basis:original.basis});
const geometry=vm.runInNewContext(fs.readFileSync("atlas/result-geometry.js","utf8")+";ResultGeometry");
const side=(face,i)=>Math.hypot(...face[i].map((x,j)=>x-face[(i+1)%face.length][j]));
const close=(a,b)=>assert(Math.abs(a-b)<1e-10,a+" ≠ "+b);
const collapse=side(motif.faces[2],0);
for(const t of [...Array.from({length:451},(_,i)=>i/1000),collapse]){
  const {faces,basis}=geometry.change(motif,t,true);
  close(faces.reduce((sum,f)=>sum+geometry.area(f),0),geometry.det(...basis));
  close(side(faces[2],0),Math.abs(collapse-t));
  if(t===.45)assert(geometry.det(...basis)<0);
  faces.forEach((f,i)=>f.forEach((a,j)=>{
    const [k,l]=original.partners[i][j];
    const v=f[(j+1)%f.length], w=faces[k][l], b=faces[k][(l+1)%faces[k].length];
    for(const d of [0,1])close(a[d]-v[d],b[d]-w[d]);
    const shift=a.map((z,d)=>z-b[d]);
    for(const u of basis){
      const offset=geometry.det(u,shift)/geometry.det(...basis);
      close(offset,Math.round(offset));
    }
  }));
}
for(let j=1;j<=35;j++){
  const t=j/1000,d=t*Math.sqrt(5)/2,k=t*Math.sqrt(7)/10,e=t*Math.sqrt(11)/10;
  const {faces}=geometry.change(motif,t,false);
  const increments=[Math.sqrt(3)*d+k+e,0,2*Math.sin(Math.PI/12)*k,e,d+k,0,-d];
  for(const idx of [2,3]){
    const f=faces[idx],h=motif.faces[idx];
    f.forEach((v,i)=>{
      const factor=1+increments[i]/side(h,i);
      for(const axis of [0,1])close(f[(i+1)%7][axis]-v[axis],factor*(h[(i+1)%7][axis]-h[i][axis]));
    });
  }
  close(side(faces[0],0)-side(faces[2],6),d);
  assert.equal(new Set([faces[0],faces[2]].flatMap(f=>f.map((_,i)=>side(f,i).toFixed(8)))).size,10);
}
const papers=embedded("documents");
assert.equal(papers["research-protocol.md"],fs.readFileSync("research-protocol.md","utf8"));
for(const name of ["structural","constructions"])
  assert.equal(papers["research/literature/priority-"+name+"-2026-12-19.md"],audit[name]);
assert(html.includes('id="paper-note"'));
assert(html.includes("#tiling=obtuse-binary-00001-0001011&cell=1"));
for(const name of ["lemmas/golden-filler-partial","reviews/golden-filler-realization",
  "reviews/opposite-cut-mixed-contact-filter","reviews/opposite-cut-symbolic-hexagonal-reduction",
  "reviews/obtuse-binary-closure","reviews/zero-perimeter-revised"]){
  const filename="research/"+name+".md";
  assert.equal(papers[filename],fs.readFileSync(filename,"utf8"),filename);
}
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
  "lemmas/length-rank-demonstration.md","reviews/length-rank-demonstration.md",
  "reviews/block-sign-and-eight-independent.md","lemmas/periodic-area-pencil.md"])
  assert.equal(papers["research/"+doc],fs.readFileSync("research/"+doc,"utf8"));
assert(audit.chapters["Nine independent lengths"].includes("zero-perimeter-perturbation.md"));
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

assert.equal(audit.additions,fs.readFileSync("research/literature/website-additions-2026-12-19.md","utf8"));
assert.equal(audit.additions,papers["research/literature/website-additions-2026-12-19.md"]);
for(const name of ["reviews/opposite-mark-involutions","reviews/fixed-cardinality","reviews/rank-regular-independent",
  "reviews/regular-heptagons-independent","reviews/finite-tileability-relations","reviews/hexagon-six-four-double-pair-hostile-2026-10-15",
  "reviews/hexagon-five-unequal-adjacent-hostile-2026-10-15","reviews/y-unrestricted-and-family-hostile-2026-10-15"]){
  const filename="research/"+name+".md";
  assert.equal(papers[filename],fs.readFileSync(filename,"utf8"));
}
function interior(f,j){
  const ray=k=>f[(k+f.length)%f.length].map((x,i)=>x-f[j][i]);
  const a=ray(j-1),b=ray(j+1);
  return Math.acos((a[0]*b[0]+a[1]*b[1])/(Math.hypot(...a)*Math.hypot(...b)))*180/Math.PI;
}
for(const [id,n,angles,units,equal] of [
  ["regular-multiple",4,[126,144,144,126,120,120,120],[0,1,2],[3,6]],
  ["regular-heptagon-partner-abbccbc",8,[144,124,124,128,128,124,128],[0,2,4,6],[1,3]]
]){
  const {faces}=verified.get(id),h=faces.find(f=>f.length===7);
  assert.equal(faces.length,n);
  assert.deepEqual(h.map((_,j)=>Math.round(interior(h,j))),angles);
  assert.deepEqual(h.flatMap((_,j)=>Math.abs(side(h,j)-side(faces[0],0))<1e-6?[j]:[]),units);
  assert(Math.abs(side(h,equal[0])-side(h,equal[1]))<1e-6);
}
for(const [id,counts] of [["resonant-honeycomb",[6,3]],["hexagon-weave-32",[5,5]]]){
  const {faces,kinds}=verified.get(id);
  const lengths=counts.map((_,i)=>{
    const f=faces[kinds.indexOf(i)];
    return new Set(f.map((_,j)=>side(f,j).toFixed(6)));
  });
  assert.deepEqual(lengths.map(s=>s.size),counts);
  assert.equal([...lengths[0]].filter(x=>lengths[1].has(x)).length,id==="resonant-honeycomb"?3:4);
}
// The actual split is 19/42 measured from vertex 2 of face 0.
{
  const {faces,basis:[u,v]}=verified.get("sphinx-sliding-slot"),[a,b]=faces[0].slice(2,4);
  for(const [i,j,k] of [[1,0,1],[2,4,0]])for(const d of [0,1])
    assert(Math.abs(faces[i][j][d]-u[d]+k*v[d]-a[d]-(b[d]-a[d])*19/42)<1e-8);
}
const yPair=experiments.get("y-pentagons");
assert.equal(yPair.patches.length,4);
for(const [i,p] of yPair.patches.entries()){
  const [host,right,left,guest]=p.faces;
  assert.deepEqual(host,[[0,0],[2,0],[3,2],[2,3],[0,2]]);
  close(side(host,2),Math.SQRT2);
  assert.deepEqual(p.joint,host.slice(2,4));
  for(const [j,neighbor,k] of [[0,right,1],[1,left,4]]){
    const target=p.joint[j];
    assert.deepEqual(neighbor[k],target);
    close(interior(host,j+2)+interior(neighbor,k)+135,360);
    if(i){
      const idx=guest.findIndex(([x,y])=>x===target[0]&&y===target[1]);
      assert(idx>=0);
      assert(Math.abs(interior(guest,idx)-p.endpointAngles[j])<.001);
    }
  }
  if(i)assert(p.endpointAngles.some(v=>v<135));
}
