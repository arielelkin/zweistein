// Run with node research/reviews/infinite-hat.cjs. Numerical rendering checks,
// independent of the substitution tables and their exact derivation.
"use strict";
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const saved = require("../certificates/heptagon-window.json");
const source = fs.readFileSync(path.join(__dirname, "../searches/infinite-hat.js"), "utf8");
const {create} = eval(source + "\n;InfiniteHat");
const patch = create();
const fixed = [.48, .25];
const sqrt3 = Math.sqrt(3);
let windows = 0, hats = 0;

// Reconstruct the perimeter from §3, keeping the unit midpoint on 2–3.
// Points 13 and 14 subdivide contacts in the dissection only.
function outline(x, c) {
  const b = (.5 + x + c) / sqrt3;
  const vertices = [];
  let u = 0, v = 0;
  for (const step of [-5,-2,0,0,2,-1,1,4,6,3,5,-4,6,-3]) {
    const length = step % 2 ? b : 1;
    vertices.push([u, v]);
    assert(Math.hypot(u, v) < 5);
    u += length * Math.cos(step * Math.PI / 6);
    v += length * Math.sin(step * Math.PI / 6);
  }
  assert(Math.hypot(u,v) < 1e-12);
  return vertices;
}

function visible([left,bottom,right,top], [u,v]) {
  return left-5 <= u && u <= right+5 && bottom-5 <= v && v <= top+5;
}

// Pair opposite edges of positively oriented parents. Any remaining edge
// must miss the viewport. The outside boundary must wind once around its
// center, excluding both an empty window and multiple covering sheets.
function check(box, shape) {
  const poses = patch.query(...box, ...shape);
  const typed = patch.query(...box,...shape,true);
  assert.deepEqual(typed.map(row => row.slice(0,4)),poses);
  assert(typed.every(row => row.length === 6 &&
    row.slice(4).every(t => Number.isInteger(t) && t >= 0 && t <= 3)));
  const [left,bottom,right,top] = box;
  const cx = (left+right)/2, cy = (bottom+top)/2;
  const tol = Math.max(1e-10, 16 * Number.EPSILON * Math.max(...box.map(Math.abs)));
  const context = JSON.stringify({box, shape});
  const vertices = outline(...shape);
  const buckets = new Map(), edges = new Map();
  let next = 0;
  // Search adjacent grid cells so that a rounding boundary cannot split a seam.
  function point(u,v) {
    const i = Math.floor(u/tol), j = Math.floor(v/tol);
    for (let a=i-1; a<=i+1; ++a) {
      for (let b=j-1; b<=j+1; ++b) {
        const p = buckets.get(a+","+b);
        if (p && Math.abs(p.u-u)<=tol && Math.abs(p.v-v)<=tol) return p;
      }
    }
    const p = {id: next++,u,v};
    buckets.set(i+","+j,p);
    return p;
  }
  for (const pose of poses) {
    const [tx,ty,k,m] = pose;
    assert(visible(box,pose) && Number.isInteger(k) && k>=0 && k<6 && (m===0 || m===1), context);
    const cos = Math.cos(k*Math.PI/3), sin = Math.sin(k*Math.PI/3);
    const loop = vertices.map(([u,v]) => {
      if (m) v = -v;
      return point((tx-cx) + u*cos - v*sin, (ty-cy) + u*sin + v*cos);
    });
    if (m) loop.reverse();
    let a = loop.at(-1);
    for (const b of loop) {
      const key = a.id+","+b.id;
      assert(!edges.has(key), "Duplicate directed edge in "+context);
      edges.set(key,[a,b]);
      a = b;
    }
  }
  let winding = 0;
  for (const [a,b] of edges.values()) {
    if (edges.has(b.id+","+a.id)) continue;
    // The entire bounding box of an unmatched edge should be outside, a
    // stronger check than segment exclusion for these padded viewports.
    assert(Math.min(a.u,b.u)>right-cx || Math.max(a.u,b.u)<left-cx ||
           Math.min(a.v,b.v)>top-cy || Math.max(a.v,b.v)<bottom-cy,
           "Unpaired edge in "+context);
    winding += Math.atan2(a.u*b.v-a.v*b.u, a.u*b.u+a.v*b.v);
  }
  assert(Math.abs(winding-2*Math.PI)<1e-9, "Wrong winding in "+context);
  ++windows;
  hats += poses.length;
  return typed;
}

function compare(box, shape, larger) {
  const actual = check(box,shape);
  const keys = poses => poses.map(p => p.join(",")).sort();
  assert.deepEqual(keys(actual), keys(larger.filter(p => visible(box,p))));
}

// Check the entire old patch, including orientations and handedness.
const xs = saved.poses.map(p => p[0]/200), ys = saved.poses.map(p => p[1]*sqrt3/200);
const initial = [Math.min(...xs),Math.min(...ys),Math.max(...xs),Math.max(...ys)];
const first = check(initial, fixed);
const grid = new Set(first.map(([u,v,k,m]) => {
  const i = Math.round(200*u), j = Math.round(200*v/sqrt3);
  assert(Math.hypot(u-i/200,v-j*sqrt3/200) < 1e-10);
  return [i,j,k,m].join(",");
}));
assert.equal(saved.poses.length,1156);
for (const pose of saved.poses) assert(grid.has(pose.join(",")), "Missing "+pose);

// The fixed reference patch was emitted in the recursive order of
// source-decoration-hat-patch.py. Reconstruct only its ancestry, without
// using the geometry generator's templates, and look up labels by pose.
const children = {H:"HHHTPFPFPF",T:"H",P:"FHPHF",F:"FHPHFF"};
const sizes = {H:4,T:1,P:2,F:2};
const names = "HTPF";
const types = new Map(first.map(([u,v,k,m,base,outer]) =>
  [[Math.round(200*u),Math.round(200*v/sqrt3),k,m].join(","),[names[base],names[outer]]]));
let index = 0;
for (const outer of children.H) for (const mid of children[outer])
  for (const base of children[mid]) for (let j=0;j<sizes[base];++j) {
    const pose = saved.poses[index++];
    assert.deepEqual(types.get(pose.join(",")),[base,outer]);
  }
assert.equal(index,saved.poses.length);

// Real parameter changes, all exceptional angles of §7, the b=1 rendering
// case, and the two ends of the parent side ratio range.
const shapes = [
  fixed, [208/299, (240*sqrt3-357.5)/299], [Math.SQRT2/3,Math.PI/10],
  [.9, sqrt3-1.4], [1e-8,1e-8], [1-1e-8,.5-1e-8],
  ...[66,67.5,70,72,75,80,82.5,84].map(t => [Math.PI/t, sqrt3/2/Math.tan(t*Math.PI/180)])
];
for (const shape of shapes) {
  const wide = check([-22,-14,31,17],shape);
  compare([-19,2,-4,9],shape,wide);
  compare([-4,2,11,9],shape,wide);
  compare([0,0,0,0],shape,wide);
  compare([2.123,-.019,2.12301,-.01899],shape,wide);
}

// Two overlapping pans straddle each level-selection threshold. The larger
// query is an independent check of both crops, including the 5-unit margins.
const growth = (3+Math.sqrt(5))/2;
for (let n=5; growth**n/32 < 1e9; ++n) {
  const r = growth**n/32;
  const y = r*.31;
  const shape = shapes[n%shapes.length];
  function rect(lo,hi) {
    const [a,b] = n%2 ? [-hi,-lo] : [lo,hi];
    return n%4<2 ? [a,y-2,b,y+2] : [y-2,a,y+2,b];
  }
  const large = check(rect(r-7,r+2),shape);
  compare(rect(r-7,r-.25),shape,large);
  compare(rect(r-5,r+1.75),shape,large);
}
for (const s of [-1,1]) for (const t of [-1,1]) {
  const x = s*999999980, y = t*999999980;
  const wide = check([x-15,y-15,x+15,y+15],fixed);
  compare([x-4,y-2,x+7,y+6],fixed,wide);
}
// Small slider changes at a distant camera move the world by thousands
// of units. Verify that every local pose tracks this change to within .001,
// then undo a much larger change and check the camera round trip.
const camera = [8e8,-5e8], delta = [.4801,.25];
const moved = patch.reframe(...camera,...fixed,...delta);
const near = ([u,v],d) => [u-d,v-d,u+d,v+d];
const before = check(near(camera,5),fixed);
const after = check(near(moved,7),delta);
for (const [u,v,k,m,t,h] of before) {
  const [a,b] = patch.reframe(u,v,...fixed,...delta);
  assert(after.some(([i,j,r,s,l,q]) => k===r && m===s && t===l && h===q && Math.hypot(i-a,j-b)<.001));
}
for (const shape of shapes) {
  const center = patch.reframe(...camera,...fixed,...shape);
  const [u,v] = patch.reframe(...center,...shape,...fixed);
  assert(Math.hypot(u-camera[0],v-camera[1]) < 1e-6);
}

const cap = 2**41;
check([cap-20,-cap,cap,-cap+20],fixed);
for (const u of [cap+1,-cap-1,Number.MAX_VALUE]) {
  assert.throws(() => patch.query(u,0,u,0,...fixed), RangeError);
}
assert.deepEqual(patch.query(...initial,...fixed,true),first);
assert.deepEqual(create().query(...initial,...fixed,true),first);
console.log("Passed",windows,"viewports,",hats,"parent appearances and all 1,156 stored poses with both metatile levels.");
