"use strict";
const entries=JSON.parse(document.getElementById("data").textContent);
const $=id=>document.getElementById(id);
const shapeNames={3:"triangle",4:"quadrilateral",5:"pentagon",6:"hexagon",7:"heptagon",8:"octagon",9:"nonagon",10:"decagon",12:"dodecagon"};
const schemes={clay:["#df9f70","#77a99a","#21453d"],blue:["#c0d8e6","#426889","#193b5b"],garden:["#efcbd5","#8b9771","#473e46"]};
const graphPaint=["#409085","#e6ab67","#819fc6","#c87988","#c7c875","#9a8bba","#e0b5ac","#718a66"];
const palette=k=>graphPaint[k]||("hsl("+((k*137.508)%360)+" 52% "+(46+(k%4)*8)+"%)");
let current=0,zoom=1,pan=[0,0],drag=null,mode="clay",floorColors=3,shown=[],frame=0;
const batch=24,mod=(a,n)=>((a%n)+n)%n, cap=s=>s[0].toUpperCase()+s.slice(1);
function typeName(n){return shapeNames[n]||n+"-gon"}
function metadata(e){
 const types=[...new Set(e.kinds)].sort((a,b)=>a-b).map(k=>({k,p:e.faces[e.kinds.indexOf(k)],count:e.kinds.filter(t=>t===k).length}));
 const counts=types.map(t=>t.p.length).sort((a,b)=>a-b);
 const family=e.special==="golden"?"Many shapes":types.length===1?"One shape":counts.join(" + ")+" sides";
 const label=e.special==="multiplier"?"Two pentagons and two hexagons":e.special==="golden"?"Many hexagons":types.length===3&&counts.every(n=>n===6)?"Three hexagons":types.length===1?cap(typeName(counts[0]))+" alone":counts[0]===counts[1]?"Two "+typeName(counts[0])+"s":counts.map(n=>cap(typeName(n))).join(" + ");
 // The two golden-stripe samples are legend swatches for many shapes.
 const shapeCount=e.special==="golden"?Infinity:types.length;
 return {types,family,label,shapeCount,sides:counts,search:[e.name,e.group,e.details||"",e.note||"",e.category||"",family,label,e.doc].join(" ").toLowerCase()};
}
const Hat=hatWindow(JSON.parse($("hat-window").textContent));
const Zweistein=hatWindow(JSON.parse($("heptagon-window").textContent),true);
function hatRenderer(e){return e.id==="switch-heptagon"?Zweistein:Hat}
entries.splice(13,0,Zweistein.record,FibonacciVoronoi.record(),GoldenStripes.record(),Sphinx.record(false),Sphinx.record(true),Multiplier.record(),Hat.record);
const meta=entries.map(metadata);
// Sort the collection indices only. Keep the records in their original order
// for stable ties, the independent Highlights list and existing references.
function compareShapes(a,b){
 if(a.shapeCount!==b.shapeCount){
  if(a.shapeCount===1)return 1;
  if(b.shapeCount===1)return -1;
  return a.shapeCount-b.shapeCount;
 }
 for(let i=0;i<a.sides.length;i++){
  const delta=a.sides[i]-b.sides[i];
  if(delta)return delta;
 }
 return 0;
}
const collectionOrder=meta.map((_,i)=>i).sort((a,b)=>compareShapes(meta[a],meta[b]));
current=collectionOrder[0];
function setup(c){const w=c.clientWidth,h=c.clientHeight,r=Math.min(devicePixelRatio||1,2);
 if(c.width!==Math.round(w*r)||c.height!==Math.round(h*r)){c.width=Math.round(w*r);c.height=Math.round(h*r)}
 const g=c.getContext("2d");g.setTransform(r,0,0,r,0,0);g.clearRect(0,0,w,h);return {g,w,h}}
function path(g,p){g.beginPath();p.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.closePath()}
const textures=new Map();
function colors(e,style,minimum){
 if(style==="graph"){
  let [w,h,seed]=e.graph,n=e.faces.length,more=Math.ceil(minimum/seed.length),W=w*Math.max(1,more);
  const c=[];for(let y=0;y<h;y++)for(let x=0;x<W;x++)for(let i=0;i<n;i++)c.push(seed[((y*w+x%w)*n)+i]);
  let used=Math.max(...seed)+1;const freq=new Map();for(const id of c)freq.set(id,(freq.get(id)||0)+1);
  // Splitting an independent color class preserves every edge inequality.
  for(let i=0;i<c.length&&used<minimum;i++)if(freq.get(c[i])>1){freq.set(c[i],freq.get(c[i])-1);c[i]=used++}
  return {w:W,h,used,ink:"#253c3c",at:(i,x,y)=>palette(c[(mod(y,h)*W+mod(x,W))*n+i])};
 }
 if(style==="bands")return {w:2,h:2,ink:"#3d3f39",at:(i,x,y)=>[["#e7bb80","#9db9a7"],["#aa8eaf","#9cbdc9"]][mod(x+y,2)][e.kinds[i]===e.kinds[0]?0:1]};
 const p=schemes[style];return {w:1,h:1,ink:p[2],at:i=>p[metaKind(e,i)]};
}
function metaKind(e,i){return e.kinds[i]===Math.min(...e.kinds)?0:1}
function texture(id,style,minimum,thumb){
 const key=[id,style,minimum,thumb].join("/");if(textures.has(key))return textures.get(key);
 const e=entries[id],col=colors(e,style,minimum),[[ux,uy],[vx,vy]]=e.basis,D=ux*vy-uy*vx;
 const W=col.w,H=col.h;
 const base=thumb?170:720;
 const tx=Math.max(40,Math.min(2600,Math.round(base*W*Math.hypot(ux,uy)))),ty=Math.max(40,Math.min(2600,Math.round(base*H*Math.hypot(vx,vy))));
 const c=document.createElement("canvas");c.width=tx;c.height=ty;const g=c.getContext("2d");
 g.fillStyle=col.ink;g.fillRect(0,0,tx,ty);
 g.setTransform(tx*vy/(W*D),-ty*uy/(H*D),-tx*vx/(W*D),ty*ux/(H*D),0,0);
 const lc=([x,y])=>[(x*vy-y*vx)/D,(ux*y-uy*x)/D];
 const stroke=.014/Math.sqrt(e.faces.length);
 g.lineWidth=stroke;g.strokeStyle=col.ink;g.lineJoin="round";
 e.faces.forEach((face,i)=>{const a=face.map(lc),x=a.map(p=>p[0]),y=a.map(p=>p[1]);
  for(let m=Math.ceil(-Math.max(...x)-.02);m<=Math.floor(W-Math.min(...x)+.02);m++)for(let n=Math.ceil(-Math.max(...y)-.02);n<=Math.floor(H-Math.min(...y)+.02);n++){
   g.fillStyle=col.at(i,m,n);path(g,face.map(([x,y])=>[x+m*ux+n*vx,y+m*uy+n*vy]));g.fill();g.stroke()
  }
 });
 const result={c,W,H};textures.set(key,result);
 // Keep memory bounded when browsing hundreds of certificates or changing palettes.
 if(textures.size>20)textures.delete(textures.keys().next().value);
 return result;
}
function draw(canvas,id,large=false,previewCell=false,annotate=null,frame=null){
 drawAt(canvas,id,large,previewCell,annotate,frame,{zoom,pan,mode,cell:$("cell").checked})
}
function drawAt(canvas,id,large,previewCell,annotate,frame,{zoom,pan,mode,cell,vector=false}){
 const {g,w,h}=setup(canvas);if(!w||!h)return;
 const e=entries[id];
 if(e.special==="hat"){hatRenderer(e).draw(g,w,h,large?zoom:1.55,large?pan:[0,0],schemes[large?mode:"clay"],large?$("hat-layer").value:"parents");return}
 if(e.special==="multiplier"){Multiplier.draw(g,w,h,large?zoom:2,large?pan:[0,0],large?mode:"clay");return}
 if(e.special==="sphinx"){Sphinx.draw(g,w,h,e.split,large?zoom:1,large?pan:[0,0],large?mode:"clay");return}
 if(e.special){(e.special==="golden"?GoldenStripes:FibonacciVoronoi).draw(g,w,h,{zoom:large?zoom:1,pan:large?pan:[0,0],mode:large?mode:"clay",minimum:floorColors,period:previewCell||(large&&cell),thumbnail:!large&&!previewCell});return}
 const [[ux,uy],[vx,vy]]=e.basis;
 let s=(large?Math.min(w/4.5,h/2.8)*zoom:previewCell?Math.min(w/2.8,h/2.5):Math.min(w/2.1,h/1.2))/Math.sqrt(Math.abs(ux*vy-uy*vx));
 if(previewCell)s=Math.min(s,.88*w/(Math.abs(ux)+Math.abs(vx)),.88*h/(Math.abs(uy)+Math.abs(vy)));
 if(frame)s=Math.min(w,h)/frame.span;
 const [cx,cy]=frame?frame.center:[(ux+vx)/2,(uy+vy)/2];
 const ox=w/2-cx*s+(large?pan[0]:0),oy=h/2+cy*s+(large?pan[1]:0);
 if(vector||annotate||previewCell||large&&zoom>=.5){
  const col=colors(e,large?mode:"clay",floorColors),det=ux*vy-uy*vx;
  const lc=([x,y])=>[(x*vy-y*vx)/det,(ux*y-uy*x)/det];
  const corners=[[0,0],[0,h],[w,0],[w,h]].map(([x,y])=>lc([(x-ox)/s,(oy-y)/s]));
  const limits=[0,1].map(k=>[Math.min(...corners.map(p=>p[k])),Math.max(...corners.map(p=>p[k]))]);
  g.lineJoin="round";g.strokeStyle=col.ink;g.lineWidth=Math.max(.65,Math.min(2,s*.021/Math.sqrt(e.faces.length)));
  e.faces.forEach((face,i)=>{const a=face.map(lc),ranges=[0,1].map(k=>[Math.ceil(limits[k][0]-Math.max(...a.map(p=>p[k]))),Math.floor(limits[k][1]-Math.min(...a.map(p=>p[k])))]);
   for(let m=ranges[0][0];m<=ranges[0][1];m++)for(let n=ranges[1][0];n<=ranges[1][1];n++){
    const points=face.map(([x,y])=>[ox+(x+m*ux+n*vx)*s,oy-(y+m*uy+n*vy)*s]);
    g.fillStyle=col.at(i,m,n);path(g,points);g.fill();g.stroke();
    if(annotate)annotate(g,points,i,m,n)
   }
  });
 }else{
 const {c,W,H}=texture(id,large?mode:"clay",large?floorColors:3,!large);
 const pattern=g.createPattern(c,"repeat");
 pattern.setTransform(new DOMMatrix([s*ux*W/c.width,-s*uy*W/c.width,s*vx*H/c.height,-s*vy*H/c.height,ox,oy]));
 g.fillStyle=pattern;g.fillRect(0,0,w,h);
 }
 if(previewCell||large&&cell){path(g,[[0,0],[ux,uy],[ux+vx,uy+vy],[vx,vy]].map(([x,y])=>[ox+x*s,oy-y*s]));g.strokeStyle="#fffbe8";g.lineWidth=5;g.stroke();g.strokeStyle="#182b28";g.lineWidth=2;g.setLineDash([6,4]);g.stroke();g.setLineDash([])}
}
function icon(c,p,col){const {g,w,h}=setup(c),xs=p.map(v=>v[0]),ys=p.map(v=>v[1]),x0=Math.min(...xs),x1=Math.max(...xs),y0=Math.min(...ys),y1=Math.max(...ys),s=Math.min((w-10)/(x1-x0),(h-10)/(y1-y0));path(g,p.map(([x,y])=>[w/2+s*(x-(x1+x0)/2),h/2-s*(y-(y1+y0)/2)]));g.fillStyle=col;g.fill();g.lineWidth=1.6;g.strokeStyle="#21453d";g.stroke()}
function shortSideDetail(face){
 const figure=document.createElement("figure"),canvas=document.createElement("canvas"),label=document.createElement("figcaption");
 label.textContent="Short side enlarged";
 figure.append(canvas,label);
 $("legend").append(figure);
 const {g,w,h}=setup(canvas);
 const [a,b]=face.slice(4,6);
 const scale=.53*h/Math.hypot(a[0]-b[0],a[1]-b[1]);
 const points=face.map(([x,y])=>[w/2+scale*(x-(a[0]+b[0])/2),h/2-scale*(y-(a[1]+b[1])/2)]);
 path(g,points);
 g.fillStyle=(schemes[mode]||schemes.clay)[1];g.fill();
 g.lineWidth=1.6;g.strokeStyle=g.fillStyle="#21453d";g.stroke();
 for(const [x,y] of points.slice(4,6)){g.beginPath();g.arc(x,y,3,0,2*Math.PI);g.fill()}
}
function render(){
 const e=entries[current],m=meta[current];$("name").textContent=e.name;$("family").textContent=m.label;$("info").textContent="Repeat cell: "+m.types.map(t=>t.count+" "+typeName(t.p.length)+(t.count===1?"":"s")+(m.types.length===2&&m.types[0].p.length===m.types[1].p.length?" "+(t===m.types[0]?"A":"B"):"")).join(" and ")+".";
 const golden=e.special==="golden";
 const sphinx=e.special==="sphinx",multi=e.special==="multiplier",hat=e.special==="hat";
 $("hat-options").hidden=!hat;
 $("hat-links").hidden=e.id==="switch-heptagon"||(!hat&&e.id!=="switch-h3");
 const waves=$("wave-links");
 waves.hidden=true;
 for(const link of waves.querySelectorAll("a")){
   if(link.hash==="#tiling="+e.id){link.setAttribute("aria-current","page");waves.hidden=false}
   else link.removeAttribute("aria-current");
 }
 $("hat-other").href=hat?"#tiling=switch-h3&cell=1":"#tiling=switch-hat";
 $("hat-other").textContent=hat?"See the hexagon repeat":"See the dissected Hats";
 $("cell").parentElement.hidden=golden||sphinx||multi||hat;
 for(const option of $("scheme").options) if(["bands","graph"].includes(option.value)) option.disabled=sphinx||multi||hat;
 if((sphinx||multi||hat)&&!schemes[mode]) $("scheme").value=mode="clay";
 $("swap-cut").hidden=!sphinx;
 $("swap-cut").textContent=e.split?"Show uncut source":"Show convex pieces";
 if(golden)$("info").textContent="No translation period. A sample of 400 hexagons contains 67 distinct shapes.";
 else if(e.id==="switch-heptagon")$("info").textContent="Five pieces per parent · No imposed matching rules.";
 else if(sphinx||multi||hat)$("info").textContent="No translation period in this arrangement.";
 else if(e.special)$("info").textContent="Vertical repeat: 4 units. Three distinct hexagons.";
 $("repeat-label").textContent=e.special?"Show vertical period":"Show repeat cell";
 $("local-proof").hidden=!e.verifier;if(e.verifier)$("local-proof").href="data:text/plain;charset=utf-8,"+encodeURIComponent(e.verifier);
 $("description").textContent=e.details||e.note||"";$("proof").href="https://github.com/arielelkin/zweistein/blob/main/"+e.doc;
 $("selected-tiles").textContent=m.label+" · "+(e.special?e.name:e.faces.length+"-tile repeat");
 $("selected-source").href=$("proof").href;
 $("legend").replaceChildren();m.types.forEach((t,i)=>{let f=document.createElement("figure"),c=document.createElement("canvas"),l=document.createElement("figcaption");l.textContent=multi?cap(typeName(t.p.length))+" "+(i%2?"B":"A"):golden?"Span "+(19+i):cap(typeName(t.p.length))+(m.types.length>1&&m.types.every(u=>u.p.length===t.p.length)?" "+String.fromCharCode(65+i):"");f.append(c,l);$("legend").append(f);icon(c,t.p,((multi?Multiplier.colors[mode]:e.special==="fibonacci"?FibonacciVoronoi.colorsByShape[mode]:schemes[mode])||["#d7dcce","#b3beaf"])[i]||"#ccd5c4")});
 if(e.id==="golden-filler-short-side-3")shortSideDetail(e.faces[4]);
 $("graph-controls").hidden=mode!=="graph";$("graph-result").textContent=mode==="graph"?(e.special?FibonacciVoronoi.colorsUsed(floorColors):colors(e,mode,floorColors).used)+" colors used. Tiles sharing an edge segment have different colors.":"";
 redraw();
}
function minimumZoom(){return entries[current].special==="multiplier"?.35:["multiplier","golden","sphinx"].includes(entries[current].special)?0.25:0.04}
function limitCamera(){
 if(entries[current].special==="hat"){
   pan=hatRenderer(entries[current]).limit($("view").clientWidth,$("view").clientHeight,zoom,pan);
   return;
 }
 if(entries[current].special==="multiplier"){
   zoom=Math.max(.35,zoom);
   const max=300*Math.max($("view").clientWidth/56,$("view").clientHeight/14)*zoom;
   pan=pan.map(n=>Math.max(-max,Math.min(max,n)));
   return;
 }
 if(["multiplier","golden","sphinx"].includes(entries[current].special)){zoom=Math.max(minimumZoom(),zoom);pan=pan.map(n=>Math.max(-2000000,Math.min(2000000,n)))}
}
function redraw(){limitCamera();cancelAnimationFrame(frame);frame=requestAnimationFrame(()=>{draw($("view"),current,true);$("zoom-value").textContent=Math.round(100*zoom)+"%";$("minus").disabled=zoom<=minimumZoom();$("plus").disabled=zoom>=8})}
const slugs=entries.map(e=>e.id);
const bySlug=new Map(slugs.map((s,i)=>[s,i]));
const rail=$("rail"),grid=$("cards");
function urlFor(i){return "#tiling="+slugs[i]}
function saveView(push=false){
 const q=new URLSearchParams({tiling:slugs[current]});
 if(entries[current].special==="hat")q.set("layer",$("hat-layer").value);
 if(mode!=="clay")q.set("scheme",mode);
 if(mode==="graph"&&floorColors!==3)q.set("colors",floorColors);
 if(zoom!==1)q.set("zoom",Number(zoom.toFixed(5)));
 if(pan.some(n=>n!==0))q.set("pan",pan.map(n=>Number(n.toFixed(2))).join(","));
 if($("cell").checked)q.set("cell",1);
 const hash="#"+q;if(location.hash!==hash)history[push?"pushState":"replaceState"](null,"",hash)
}
// The contact sheet's chosen views, in the same order. For periodic
// examples the scale is relative to the square root of the motif size.
const picks=[
 ["right-pentagon-isolated-angle","garden",.33,"Two corner orders","The bands look curved, but every edge is straight. Compare the order of the angles on the two pentagons."],
 ["cairo-ring-759","blue",.235,"Cairo ring 759","Follow a pale diagonal seam to find corners that land partway along an edge."],
 ["obtuse-three-267","garden",.42,"Three lengths, twelve tiles","Pink pentagons meet in threes. Heptagons pair across their short edges."],
 ["sphinx-triangle-trapezoid-plane","clay",.83,"Sphinx dissection","This arrangement never repeats. The same triangles and trapezoids also admit a repeating tiling."],
 ["adjacent-corner-octagon-chains","garden",.42,"Octagon chains","Pairs of pentagons bridge the vertical chains of octagons."],
 ["oblique-lattice-511bde448085","blue",.44,"Oblique lattice 13/16","The dark tiles look triangular. Find the short edges that make them pentagons."],
 ["cairo-repeat-522-8-0","clay",.28,"Cairo stars","Four small pentagons form each star. Look between them for T-junctions."],
 ["cairo-ring-46","blue",0.27,"Cairo ring 46","The repeat contains ten pale pentagons and one dark pair. Follow the pale seams to find T-junctions where two right angles meet a longer edge."],
 ["affine-mirror-hexagons","blue",0.43,"Affine mirror hexagons","Two dark hexagons mirror each other across a horizontal line beside each pale arrowhead."],
 ["penrose-spoke-36-pentagon-alone","graph",0.47,"The 36° seam","Alternating cuts on a grid of 36° rhombs give one repeating pentagon, shown in three colors."],
 ["obtuse-octagon-12","blue",0.36,"Paired octagons","The dark octagons pair off in alternating directions. Eight pentagons fill the gaps in each repeat."],
 ["cairo-orbit7-flat459-2","clay",0.32,"Cairo orbit 7","The orange pairs alternate between horizontal and vertical seams. Both tile shapes are pentagons."],
 ["exceptional-flank","garden",0.405,"Exceptional flank","Zoom in on a pink pentagon. Two of its edges are less than 2% as long as its longest side."],
 ["crown-3","clay",0.355,"Crown 3","Four regular pentagons and four elongated hexagons make a repeat. Two hexagons are reflected."]
].map(([slug,mode,factor,name,caption])=>{
 const id=bySlug.get(slug),e=entries[id],zoom=Number((factor*(e.special?1:Math.sqrt(e.faces.length))).toFixed(5));
 const link=document.createElement("a"),canvas=document.createElement("canvas");
 link.dataset.slug=slug;
 link.href="#"+new URLSearchParams({tiling:slug,scheme:mode,zoom});
 canvas.setAttribute("aria-hidden","true");
 const title=document.createElement("h3"),note=document.createElement("p");
 title.textContent=name;note.textContent=caption;
 link.append(canvas,title,note);$("picks").append(link);
 return ()=>drawAt(canvas,id,true,false,null,null,{mode,zoom,pan:[0,0],cell:false,vector:true});
});
function showPicks(show){
 $("tiling-highlights").hidden=!show;
 $("back-picks").hidden=show;
 if(show)picks.forEach(paint=>paint());
}
$("nav-verified").addEventListener("click",()=>{if(location.hash==="#tiling"){rail.scrollTop=0;window.scrollTo(0,0)}});
$("browse-tiles").onclick=()=>{$("collection").scrollIntoView();$("search").focus({preventScroll:true})};
function select(i){
 if(!$("tiling-highlights").hidden){
   showPicks(false);
   if(i===current)saveView(true);
 }
 if(matchMedia("(max-width:700px)").matches){$("view").focus({preventScroll:true});window.scrollTo(0,0)}
 else if($("view").getBoundingClientRect().top<0)document.querySelector(".workspace").scrollIntoView({block:"start"});
 if(i===current)return;
 current=i;zoom=1;pan=[0,0];saveView(true);render();mark()
}
function mark(){for(const c of grid.children)c.setAttribute("aria-current",String(+c.dataset.index===current))}
const thumbs=new IntersectionObserver(items=>{for(const it of items)if(it.isIntersecting){
 draw(it.target,+it.target.parentElement.dataset.index);thumbs.unobserve(it.target)
}},{root:rail,rootMargin:"80px"});
function append(to=grid.children.length+batch){
 const start=grid.children.length,end=Math.min(to,shown.length),fragment=document.createDocumentFragment();
 for(const i of shown.slice(start,end)){
  const a=document.createElement("a"),c=document.createElement("canvas"),t=document.createElement("span"),sub=document.createElement("small");
  a.className="card";a.dataset.index=i;a.href=urlFor(i);a.setAttribute("aria-current",String(i===current));c.setAttribute("aria-hidden","true");t.textContent=entries[i].name;sub.textContent=meta[i].label+(entries[i].special?"":" · "+entries[i].faces.length+" tiles");t.append(sub);a.append(c,t);fragment.append(a);thumbs.observe(c);
  a.onclick=e=>{if(e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;e.preventDefault();select(i)}
 }
 grid.append(fragment)
}
function filter(){
 const f=$("group").value,q=$("search").value.trim().toLowerCase().split(/\s+/);
 shown=collectionOrder.filter(i=>(!f||meta[i].family===f)&&q.every(t=>meta[i].search.includes(t)));
 thumbs.disconnect();grid.replaceChildren();rail.scrollTop=0;append();
 $("count").textContent=shown.length?shown.length+" tilings":"No matching tilings"
}
new IntersectionObserver(items=>{if(items.some(it=>it.isIntersecting))append()},{root:rail,rootMargin:"180px"}).observe($("sentinel"));
function replay(){
 const q=new URLSearchParams(location.hash.slice(1));
 const selected=bySlug.get(q.get("tiling")||location.hash.slice(1));
 current=selected??shown[0]??collectionOrder[0];
 mode=["clay","blue","garden","bands","graph"].includes(q.get("scheme"))?q.get("scheme"):"clay";
 floorColors=Math.max(2,Math.min(32,Math.round(Number(q.get("colors"))||3)));
 zoom=Math.max(.04,Math.min(8,Number(q.get("zoom"))||1));
 const coords=(q.get("pan")||"").split(",").map(Number);pan=coords.length===2&&coords.every(Number.isFinite)?coords:[0,0];
 $("hat-layer").value=["pieces","groups"].includes(q.get("layer"))?q.get("layer"):"parents";
 $("cell").checked=q.get("cell")==="1";$("scheme").value=mode;$("colors").value=floorColors;
 if(selected!==undefined&&!shown.includes(current)){$("group").value="";$("search").value="";filter()}
 const pos=shown.indexOf(current);if(pos>=grid.children.length)append(pos+batch);
 render();mark();
 if(selected===undefined){rail.scrollTop=0;return}
 const item=grid.children[pos];if(item){const dy=item.getBoundingClientRect().top-rail.getBoundingClientRect().top;if(dy<0||dy+item.offsetHeight>rail.clientHeight)rail.scrollTop+=dy}
}

for(const f of new Set(collectionOrder.map(i=>meta[i].family))){let o=new Option(f,f);$("group").add(o)}
$("search").oninput=$("group").onchange=filter;
$("scheme").onchange=()=>{mode=$("scheme").value;render()};$("colors").onchange=()=>{floorColors=Math.min(32,Math.max(2,Math.round(Number($("colors").value)||3)));$("colors").value=floorColors;render()};
function zoomAt(factor,x=0,y=0){const prev=zoom;zoom=Math.min(8,Math.max(minimumZoom(),zoom*factor));const r=zoom/prev;pan=[x+(pan[0]-x)*r,y+(pan[1]-y)*r];redraw()}
$("swap-cut").onclick=()=>{
 current=bySlug.get(Sphinx.record(!entries[current].split).id);
 saveView(true); replay();
};
$("hat-layer").onchange=redraw;
$("cell").onchange=redraw;$("plus").onclick=()=>zoomAt(1.35);$("minus").onclick=()=>zoomAt(1/1.35);$("reset").onclick=()=>{pan=[0,0];zoom=1;redraw()};
$("colors").oninput=()=>{const v=$("colors").valueAsNumber;if(Number.isInteger(v)&&v>=2&&v<=32){floorColors=v;render()}};
const view=$("view");view.addEventListener("wheel",e=>{e.preventDefault();const rect=view.getBoundingClientRect();const delta=e.deltaY*(e.deltaMode===1?16:e.deltaMode===2?rect.height:1);zoomAt(Math.exp(-Math.max(-600,Math.min(600,delta))*.002),e.clientX-rect.left-rect.width/2,e.clientY-rect.top-rect.height/2)},{passive:false});
view.onpointerdown=e=>{if(e.button!==0)return;drag=[e.clientX,e.clientY];view.setPointerCapture(e.pointerId)};view.onpointermove=e=>{if(!drag)return;pan[0]+=e.clientX-drag[0];pan[1]+=e.clientY-drag[1];drag=[e.clientX,e.clientY];redraw()};view.onpointerup=view.onpointercancel=()=>drag=null;
view.onkeydown=e=>{const d={ArrowLeft:[25,0],ArrowRight:[-25,0],ArrowUp:[0,25],ArrowDown:[0,-25]}[e.key];if(d){e.preventDefault();pan=pan.map((x,i)=>x+d[i]);redraw()}else if(["+","=","-"].includes(e.key)){e.preventDefault();zoomAt(e.key==="-"?1/1.35:1.35)}};
filter();
for(const event of ["change","input","click","pointerup","wheel","keydown"]){
 document.querySelector(".plot").addEventListener(event,()=>saveView(),{passive:true})
}
let resize;window.addEventListener("resize",()=>{clearTimeout(resize);resize=setTimeout(()=>{if($("verified").hidden)return;if(!$("tiling-highlights").hidden)picks.forEach(paint=>paint());render();for(const c of grid.querySelectorAll("canvas"))thumbs.observe(c)},80)});
