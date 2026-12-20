// Independent check of the strip view. Use only visible plane coordinates,
// Euclidean contact and side directions, without integral addresses or the
// strip classification when rebuilding the chains.
"use strict";
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const source = fs.readFileSync(path.join(__dirname, "../searches/infinite-hat.js"),"utf8");
const {query} = eval(source+"\n;InfiniteHat").create();

function outline(x,c) {
  const b = (.5+x+c)/Math.sqrt(3);
  const pts = [[0,0]];
  for(const k of [-5,-2,0,2,-1,1,4,6,3,5,-4,6]) {
    const [u,v] = pts.at(-1), l = k===0 ? 2 : k%2 ? b : 1;
    pts.push([u+l*Math.cos(k*Math.PI/6),v+l*Math.sin(k*Math.PI/6)]);
  }
  return pts;
}
const totals = [0,0,0,0], sizes = new Set();
function check(x,c,cx,cy,r) {
  const box = w => [cx-w,cy-w,cx+w,cy+w,x,c,true];
  const inner = query(...box(r));
  const colored = query(...box(r),true);
  assert.deepEqual(colored.map(row=>row.slice(0,6)),inner);
  const outer = query(...box(r+82));
  const hat = outline(x,c);
  const points = outer.map(([u,v,k,m])=>{
    const co=Math.cos(k*Math.PI/3),si=Math.sin(k*Math.PI/3);
    return hat.map(([a,b])=>{
      if (m) b=-b;
      return [u-cx+a*co-b*si,v-cy+a*si+b*co];
    });
  });
  const tolerance = 2e-6;
  const cell = ([u,v]) => [Math.floor(u/tolerance),Math.floor(v/tolerance)];
  const cells = new Map();
  points.forEach((p,i)=>{
    const key=cell(p[11]).join(",");
    assert(!cells.has(key));
    cells.set(key,i);
  });
  const prev = new Map(), next = new Map();
  points.forEach((p,i)=>{
    const [u,v]=cell(p[3]);
    for (let a=u-1;a<=u+1;a++) for (let b=v-1;b<=v+1;b++) {
      const j=cells.get(a+","+b);
      if (j===undefined) continue;
      const q=points[j];
      if (Math.hypot(p[3][0]-q[11][0],p[3][1]-q[11][1])>=tolerance) continue;
      // The midpoint of the double edge and the end of the next unit
      // edge must be the two immediate neighbors of notch 11.
      const mid=p[2].map((x,k)=>(x+p[3][k])/2);
      for(const s of [mid,p[4]]) assert([q[10],q[12]].some(t=>
        Math.hypot(t[0]-s[0],t[1]-s[1])<tolerance));
      assert(!next.has(i) && !prev.has(j));
      next.set(i,j);
      prev.set(j,i);
    }
  });
  const expected = new Map();
  for(let i=0;i<outer.length;i++) if(!prev.has(i)) {
    const chain = [];
    for(let j=i;j!==undefined;j=next.get(j)) chain.push(j);
    const [u,v]=outer[i], [a,b]=outer[chain.at(-1)];
    const angle=Math.atan2(b-v,a-u)*3/Math.PI;
    const axis=chain.length<16 ? 3 : (Math.round(angle)+3)%3;
    if(!next.has(chain.at(-1)) && chain.every(j=>
      Math.max(Math.abs(outer[j][0]-cx),Math.abs(outer[j][1]-cy))<r+78))
      sizes.add(chain.length);
    for(const j of chain) expected.set(outer[j].join(","),axis);
  }
  assert.equal(expected.size,outer.length);
  for (const row of colored) {
    const axis=row[6];
    assert.equal(axis,expected.get(row.slice(0,6).join(",")));
    ++totals[axis];
  }
}

check(.48,.25,0,0,100);
check(.99,.49,260.9988042782375,103.26732068803264,4);
check(.01,.01,-19,7,18);
check(.81,.37,1e8,-3e8,33);
assert(totals.every(n=>n>0));
for(const n of [1,5,16,45,121]) assert(sizes.has(n),n);
console.log("Strip colors checked by independent vertex matching.",totals,"Complete lengths observed:",[...sizes].sort((a,b)=>a-b));
