const Results = (() => {
  const chapters = [
    ["pentagons","Pentagons","Two angles · periodic alternative","Can two angles prevent a repeat?",
      "Count the different interior angles across both convex pentagons. If there are at most two and the pair covers the plane, some tiling repeats in two independent directions. There are no restrictions on side lengths. Flips, partial contacts and even a tiling by just one shape are allowed.",
      "Red squares mark right angles. Each pentagon in the first two examples has two 90° corners and three 120° corners per tile. Find two squares side by side. Two right angles add to 180°, so they can rest against a straight side, forming a T. Three 120° corners fill a complete turn.",
      "lemmas/two-angle-pentagon-pairs.md", pentagons],
    ["regular","Regular pentagons","Exact classification","Which heptagons fit a regular pentagon?",
      "Take a regular pentagon with side length one and any convex heptagon whose angles all lie strictly between 90° and 180°. Four tests cover every possibility, including flipped tiles. If one passes, these shapes repeat in a cell of four or eight tiles.",
      "Start at the red dot. Two 108° corners leave exactly 144° for the heptagon. Change examples, then number the sides to compare the highlighted row in the table below.",
      "lemmas/regular-multiple.md", regular],
    ["hexagons","Hexagons","Two routes to a repeat","What makes two hexagons repeat?",
      "For two convex hexagons that tile the plane, opposite right angles on each give a repeat of at most twelve tiles. Alternatively, six different side lengths on one shape, or at least five on each, guarantee a repeat without a stated size bound.",
      "In the first two views red dashes connect opposite right angles. In the full view exactly one red square appears at each vertex. Try the length examples to see a different constraint. Red edges have lengths found on only one shape. In a whole-edge tiling, that shape must meet another copy of itself there.",
      "lemmas/opposite-mark-mixed.md", hexagons],
    ["eight","Minimum repeats","Sharp bounds","How small can a repeat be?",
      "Take a pentagon and a heptagon that tile the plane. Every angle must lie strictly between 90° and 180°. Count distinct side lengths across both shapes. With five or more lengths, eight tiles suffice for a repeat. With three or four lengths, sixteen suffice. Both bounds are attained. The one-length proof gives no such size claim.",
      "The colored tiles represent one repeat. The dashed cell has the same area and can cut across tiles. Exactly three corners meet at every vertex. Counting corners and angles forces equal numbers of both shapes in a cell.",
      "lemmas/unrestricted-obtuse.md", eight],
    ["period","One period implies two","Existence theorem","A second direction to repeat",
      "If a finite set of convex polygons tiles the plane with one translation symmetry, it can also tile with two independent translations. The new tiling may rearrange the pieces, omit some shapes and change the original period.",
      "Drag any row sideways. Each row still repeats horizontally after one orange and one green rectangle. Copying three rows vertically builds a second period. This example starts with straight strips. The proof also handles partial contacts and tilings without visible strips.",
      "lemmas/unrestricted-one-to-two-periods.md", period],
    ["rank","Nine independent lengths","Length bound","What happens at the ninth independent length?",
      "Suppose two convex polygons cover the plane and neither can do it alone. At most eight side lengths can be independent over the rationals. A rational ratio of perimeters lowers the limit to seven. Reflections and partial contacts are allowed.",
      "Count a length only when no sum of rational multiples of the earlier lengths gives it. For example, 1, √2 and 1 + √2 count as two. The edge and area views use an obtuse pentagon and heptagon. The seam uses two different pentagons of proven rank nine.",
      "lemmas/eight-length-rank.md", rank],
    ["finite","Finite tests","Specialist result","Can a finite list of tests decide which shapes tile?",
      "Fix the number of convex polygons and the side count of each. A finite list of alternative tests determines whether the shapes can tile the plane. Each test requires angle sums of 180° or 360° and integer linear equations on side lengths. Reflections, partial contacts and unused shapes are allowed.",
      "In this repeat one long side meets two shorter ones. Their lengths must add up. The same straight boundary allows a different local split, with the two lengths reversed. The comparison isolates the orange tile. It does not show that the junction can slide independently in a plane tiling. Lengths use the unscaled units of the construction.",
      "lemmas/finite-tileability-relations.md", finite],
    ["sphinx","Cutting the Sphinx","Local rules","Can a cut distinguish two Sphinx tilings?",
      "Two Sphinxes repeat across the plane. Around each of six lattice points in that repeat, the exact same group of tiles occurs in the nonrepeating substitution. Switch views to compare them. Color distinguishes opposite orientations.",
      "Each point represents one class under translation by the repeat vectors. Enlarge the repeating pattern and subdivide every Sphinx into four. After enough rounds, any disk of a chosen radius sees only part of one enlarged group. Its contents also occur in the nonrepeating tiling. The repeat grows with the radius. Even a fixed number of parent levels can be included. A cut based on those views therefore works on a repeating plane too. This argument leaves rules using unlimited information open.",
      "lemmas/sphinx-periodic-approximants.md", sphinx]
  ];
  const get = id => $("r-"+id);
  const c=get("picture"), controls=get("controls");
  const repo="https://github.com/arielelkin/zweistein/blob/main/research/";
  const audit=JSON.parse($("source-audit").textContent);
  for(const key of ["raw","update","structural","constructions","additions"]){
    get(key==="raw"?"download":key).href=URL.createObjectURL(new Blob([audit[key]],{type:"text/markdown;charset=utf-8"}));
  }
  const patches=JSON.parse($("experiments-data").textContent);
  const ink="#20493d", terracotta="#de9e6d", green="#77aa9a", red="#ad3841";
  let paint=()=>{};
  function link(href,label) {
    const a=document.createElement("a");
    a.href=href; a.textContent=label; return a;
  }
  function options(labels,callback) {
    const buttons=labels.map((label,i)=>{
      const b=document.createElement("button"); b.textContent=label;
      b.onclick=()=>{buttons.forEach((v,j)=>v.setAttribute("aria-pressed",i===j));callback(i);paint()};
      controls.append(b); return b;
    });
    buttons[0].setAttribute("aria-pressed","true");
  }
  function slider(label,min,max,value,step=1) {
    const l=document.createElement("label"), input=document.createElement("input");
    Object.assign(input,{type:"range",min,max,step,value});
    input.oninput=()=>paint(); l.append(label,input); controls.append(l);
    return input;
  }
  function message(text) {get("readout").textContent=text;c.setAttribute("aria-label",text)}
  function label(g,x,y,text,size=15,color=ink) {
    g.font="600 "+size+"px Arial";g.textAlign="center";g.fillStyle=color;g.fillText(text,x,y);
  }
  function dashed(g,x,y,w,h) {
    g.save();g.strokeStyle="#fffdf5";g.lineWidth=5;g.strokeRect(x,y,w,h);
    g.strokeStyle=ink;g.lineWidth=2;g.setLineDash([6,4]);g.strokeRect(x,y,w,h);g.restore();
  }
  // Only for the certified examples below. Edge vectors come from the atlas drawing.
  function rightAngles(g,face) {
    g.save();
    g.fillStyle=red;
    g.strokeStyle="#fffbe8";
    g.lineWidth=1;
    const marks=[];
    face.forEach(([x,y],i)=>{
      const side=j=>[face[j][0]-x,face[j][1]-y];
      const a=side((i+1)%face.length), b=side((i+face.length-1)%face.length);
      const u=Math.hypot(...a), v=Math.hypot(...b);
      if(Math.abs(a[0]*b[0]+a[1]*b[1])>1e-6*u*v)return;
      marks.push([x,y]);
      const d=Math.min(11,.35*u,.35*v);
      g.save();
      g.transform(a[0]/u,a[1]/u,b[0]/v,b[1]/v,x,y);
      g.fillRect(1,1,d,d);g.strokeRect(1,1,d,d);
      g.restore();
    });
    if(face.length===6&&marks.length===2){
      g.strokeStyle=red;g.lineWidth=1.5;g.setLineDash([4,4]);
      g.beginPath();g.moveTo(...marks[0]);g.lineTo(...marks[1]);g.stroke();
    }
    g.restore();
  }
  function corners(examples) {
    let i=0;
    options(examples.map(row=>row[0]),j=>i=j);
    const toggle=document.createElement("input"), caption=document.createElement("label");
    toggle.type="checkbox";toggle.onchange=()=>paint();
    caption.append(toggle,"Isolate one repeat"); controls.append(caption);
    const atlas=link("","Open in atlas →"); get("links").append(atlas);
    return ()=>{
      const [,id,note]=examples[i];
      atlas.href="#tiling="+id+"&cell=1";
      const record=entries[bySlug.get(id)],lengths=id==="resonant-honeycomb"||id==="hexagon-weave-32";
      const highlighted=[];
      draw(c,bySlug.get(id),false,toggle.checked,(g,f,i,m,n)=>{
        if(toggle.checked&&(m||n)){
          path(g,f);g.fillStyle="rgba(251,251,237,.68)";g.fill();
        }else if(!lengths)rightAngles(g,f);
        else{
          const face=record.faces[i],other=record.faces[record.kinds.indexOf(1-record.kinds[i])];
          face.forEach((v,j)=>{
            const size=distance(v,face[(j+1)%6]);
            if(!other.some((u,k)=>Math.abs(distance(u,other[(k+1)%6])-size)<1e-6))
              highlighted.push([g,f[j],f[(j+1)%6]]);
          });
        }
      });
      for(const [g,a,b] of highlighted){g.save();edge(g,a,b,red,toggle.checked?2.5:4);g.restore()}
      message(note);
    };
  }
  function pentagons() {
    const more=document.createElement("p"), third=document.createElement("p");
    more.append("Why these angles? Both pentagons have the same angle sum, 540°. With only two values, that fixes how often each occurs on both tiles. Counting corners around vertices rules out most combinations. After cases where one shape repeats alone, the hardest family has the two right angles separated, as here. The proof sorts the four sides touching them by which lengths match. ",
      link(repo+"lemmas/two-angle-pentagon-pair-cairo-reduction.md","Angle argument")," · ",
      link(repo+"lemmas/cairo-repeated.md","Six-tile examples"));
    third.append("With exactly three angles the question remains open. Using Rao’s computer-assisted classification of pentagons that tile alone, the project reduces the search to a computable finite list. Within each remaining angle case, compare sums of side lengths along seams. Only finitely many comparisons matter, at most 75 terms per side. One example with algebraic coordinates for each realizable pattern of equalities suffices. The full list still needs to be built and classified. ",
      link(repo+"lemmas/three-angle-pentagon-finite-reduction.md","Finite reduction")," · ",
      link(repo+"reviews/three-angle-pentagon-finite-reduction.md","Case review")," · ",
      link(repo+"reviews/three-angle-pentagon-synthesis.md","Sampling review"));
    get("explain").append(more,third);
    get("links").append(link(repo+"reviews/two-angle-pentagons-final.md","Two-angle review"));
    get("links").append(link("#experiments=y-pentagons","A pentagon pair that fails →"));
    return corners([
      ["T-junctions on green","cairo-repeat-356-34-0","Six tiles per repeat. Each green pentagon carries three T-junctions on its sides. Orange carries none."],
      ["On both colors","cairo-repeat-356-34-1","Different side lengths, same angles. Each of the six tiles now carries one T-junction."],
      ["Three angles","right-pentagon-isolated-angle","Eight tiles repeat for these lengths. The widest corner (6π/7) sits between two right angles on orange, but next to a 4π/7 corner on green."]
    ]);
  }
  function edge(g,a,b,color=red,width=4){
    g.beginPath();g.moveTo(...a);g.lineTo(...b);g.lineWidth=width;g.strokeStyle=color;g.stroke();
  }
  function dot(g,p,color=red,r=5){
    g.beginPath();g.arc(...p,r,0,Math.PI*2);g.fillStyle=color;g.fill();
    g.strokeStyle="#fff";g.lineWidth=1.6;g.stroke();
  }
  const midpoint=([x,y],[a,b])=>[(x+a)/2,(y+b)/2];
  const distance=([x,y],[a,b])=>Math.hypot(x-a,y-b);
  function regular(){
    const table=document.createElement("table");
    table.className="r-tests";
    const rows=[
      ["Test","144° at","Pairs totaling 252°","Unit sides","Also equal","Tiles"],
      ["S","0","12, 34, 56","0246","—","4"],
      ["A","0","13, 24, 56","0246","1 and 3","8"],
      ["B","0","15, 26, 34","0246","1 and 5","8"],
      ["D","1, 2","03","012","3 and 6","4"]
    ];
    rows.forEach((values,j)=>{
      const row=table.insertRow();
      for(const value of values){
        const td=document.createElement(j?"td":"th");td.textContent=value;row.append(td);
      }
    });
    const caption=document.createElement("p");
    caption.textContent="Try every starting corner and both directions around the heptagon. Number corners 0 through 6. Side 0 runs from 0 to 1, and so on. The pair 12 means angles 1 and 2 add to 252°. Each digit under unit sides marks a side as long as a pentagon side. One complete row suffices. If every numbering fails every row, the pair cannot tile.";
    const why=document.createElement("p");
    why.textContent="Each angle is greater than 90°, so no corners can fill a straight angle and exactly three meet in a full turn. Counting shows that somewhere two pentagons meet a heptagon. With just one pentagon at a vertex, the two heptagon corners must add to 252°. Checking how these vertices connect gives the four tests.";
    const wrap=document.createElement("div");wrap.className="r-scroll";wrap.append(table);
    get("explain").append(why,caption,wrap);
    const atlas=link("","Open in atlas →");
    get("links").append(link(repo+"reviews/rank-regular-independent.md","Classification review"),
      link(repo+"lemmas/mixed-regular-heptagons.md","First three constructions"),
      link(repo+"reviews/regular-heptagons-independent.md","Eight-tile review"),atlas);
    let example=0,mode=0;
    options(["Four tiles · D","Eight tiles · A"],i=>example=i);
    const tabs=document.createElement("div");tabs.className="r-tabs";
    tabs.append(...controls.children);controls.append(tabs);
    options(["Meeting point","Number the sides","Repeat cell"],i=>mode=i);
    return ()=>{
      const id=example?"regular-heptagon-partner-abbccbc":"regular-multiple",index=bySlug.get(id);
      atlas.href="#tiling="+id+"&cell=1";
      const r=entries[index],q=r.faces.find(f=>f.length===7);
      const unit=distance(...r.faces[0]),corner=q[example?0:1];
      const center=mode?q.reduce(([x,y],[a,b])=>[x+a/7,y+b/7],[0,0]):corner;
      const frame={center,span:unit*(mode?4.7:3.9)};
      const focus=[];
      if(mode===2)draw(c,index,false,true);
      else {
        draw(c,index,false,false,(g,f,i,m,n)=>{
          if(mode?(!m&&!n&&r.faces[i]===q):f.some(p=>distance(p,[c.clientWidth/2,c.clientHeight/2])<.001)){
            focus.push([g,f]);return;
          }
          path(g,f);g.fillStyle="#faf9efaa";g.fill();
        },frame);
        for(const [g,f] of focus){
          if(mode){
            f.forEach((p,i)=>{
              const next=f[(i+1)%7];
              if((example?[0,2,4,6]:[0,1,2]).includes(i))edge(g,p,next);
              else if((example?[1,3]:[3,6]).includes(i))edge(g,p,next,"#43338b");
            });
            f.forEach(([x,y],i)=>{
              dot(g,[x,y],ink,10);label(g,x,y+4,String(i),12,"white");
            });
          }else{
            const [x,y]=f.reduce(([a,b],[u,v])=>[a+u/f.length,b+v/f.length],[0,0]);
            label(g,x,y+5,f.length===7?"144°":"108°",16);
          }
        }
        if(!mode)dot(focus[0][0],[c.clientWidth/2,c.clientHeight/2]);
      }
      table.rows[example?2:4].classList.add("current");table.rows[example?4:2].classList.remove("current");
      message(mode===0?"108° + 108° + 144° = 360°. The heptagon fills the space between the two pentagons.":
        mode===1?(example?"A · Red sides 0, 2, 4 and 6 are unit. Purple 1 and 3 agree. Each required pair adds 124° + 128°.":
          "D · Red sides 0, 1 and 2 are unit. Purple 3 and 6 agree. Corners 1 and 2 are 144° each. Corners 0 and 3 add 126° + 126°."):
          (example?"Eight":"Four")+" tiles per repeat. No smaller cell works for these particular shapes.");
    };
  }
  function finite(){
    const id="sphinx-sliding-slot",index=bySlug.get(id),[a,b]=entries[index].faces[0].slice(2,4);
    let mode=0;
    options(["Split in the tiling","Other local split","Six-tile repeat"],i=>mode=i);
    const proof=document.createElement("p");
    proof.append("Why finite? Fix exactly which angle sums hold. If every candidate neighborhood fails at some common finite depth under the current equations, any tiling with exactly those angle sums must satisfy at least one of a finite list of additional length equations. Each branch adds an independent equation. There are only as many independent equations as side positions. The hard step is knowing whether a failure will ever appear. The proof gives no computable bound on the number or size of the tests. Compare the ",
      link("#results=regular","four explicit heptagon tests"),".");
    const consequence=document.createElement("p");
    consequence.append("For each fixed maximum number of shapes, some algorithm decides tileability from exactly specified real algebraic vertices. The proof does not give a procedure for constructing these algorithms as the maximum varies. Nor does it decide whether every tiling avoids repeats. ",
      link(repo+"reviews/fixed-cardinality.md","Review of the algorithmic consequence"));
    get("explain").append(proof,consequence);
    get("links").append(link(repo+"reviews/finite-tileability-relations.md","Theorem review"),
      link(repo+"counterexamples/sphinx-sliding-slot.md","Exact split positions"),
      link(repo+"reviews/sphinx-slots-independent.md","Geometry review"),
      link("#experiments=sliding-contact","Explore the six tiles →"));
    return ()=>{
      if(mode===2){
        draw(c,index,false,true);
        message("Two orange and four green pentagons form a repeat. The two shapes are both necessary for this pair.");
        return;
      }
      let host;
      draw(c,index,false,false,(g,f,i,m,n)=>{
        if(i===0&&!m&&!n)host=[g,f];

      },{center:midpoint(a,b),span:distance(a,b)*1.3});
      const [g,f]=host,[x,y]=f[2],end=f[3],top=mode?23:19;
      if(mode){
        g.clearRect(0,0,c.clientWidth,c.clientHeight);
        path(g,f);g.fillStyle=terracotta;g.fill();g.strokeStyle=ink;g.lineWidth=1.6;g.stroke();
      }
      const split=[x,y+(end[1]-y)*top/42];
      edge(g,f[2],split);edge(g,split,end,"#43338b");
      for(const p of [f[2],end,split])dot(g,p,ink);
      label(g,x+36,(y+split[1])/2+5,top+"√3",15);
      label(g,x+36,(end[1]+split[1])/2+5,(42-top)+"√3",15);
      message(mode?"Local comparison only · 23√3 + 19√3 = 42√3. The second mark need not extend to a whole tiling.":
        "19√3 + 23√3 = 42√3. Two green sides meet one long orange side.");
    };
  }
  function hexagons() {
    const proof=document.createElement("p");
    proof.append("For the right-angle case the proof passes to a tiling with whole edges and three corners per vertex. A count and a second limit give one chosen right angle at each vertex. Their positions line up in rows. A finite check of length and angle matches between rows yields a repeating alternative. Twelve is an upper bound. Compare a four-tile repeat with one that uses just two tiles. ",
      link(repo+"lemmas/two-hexagon-global-sft-encoding.md","Whole edges")," · ",
      link(repo+"lemmas/opposite-cut-rows.md","Row argument"));
    get("explain").append(proof);
    const lengths=document.createElement("p");
    lengths.append("The length proofs allow arbitrary orientations, partial contacts and even tilings with a shape omitted. The six-length argument first gives one translation. The ",
      link("#results=period","strip theorem")," gives two independent translations, possibly in a different arrangement. When both shapes have at least five lengths the earlier argument already gives two. The twelve-tile limit applies only to the opposite-right-angle test.");
    get("explain").append(lengths);
    get("links").append(link(repo+"lemmas/hexagon-six-distinct-unrestricted-periodic-escape-2026-10-15.md","Length proof"),
      link(repo+"reviews/hexagon-six-four-double-pair-hostile-2026-10-15.md","Six-length review"),
      link(repo+"lemmas/hexagon-five-unequal-adjacent-periodicity-2026-10-15.md","Five-length proof"),
      link(repo+"reviews/hexagon-five-unequal-adjacent-hostile-2026-10-15.md","Five-length review"));
    get("links").append(link(repo+"reviews/opposite-mark-mixed.md","Review of the proof and code (no full rerun)"));
    return corners([
      ["Right angles · pair","opposite-cut-overlapping-lengths","Four tiles repeat. Horizontal, vertical and sloping edges can all have length 5 in the source coordinates. The corners constrain which ones fit."],
      ["Right angles · single","opposite-cut-singleton-wheel","A different example. Turn a hexagon halfway around the midpoint of its longest edge to get its neighbor. That pair repeats by itself."],
      ["6 + 3 lengths","resonant-honeycomb","Orange has six lengths. Green has three, all shared with orange. The three remaining lengths join orange to orange. Six tiles repeat in this example."],
      ["5 + 5 lengths","hexagon-weave-32","Only orange has length 1 and only green has length 4. Both have lengths 2, 3, 5 and 6. Four tiles repeat here."]
    ]);
  }
  function eight() {
    let n=4, lengths=8;
    const atlas=link("","Open in atlas →");
    get("links").append(atlas,link(repo+"reviews/unrestricted-obtuse-independent.md","Five-length and higher review"));
    let highlight=true;
    function show(id){
      atlas.href="#tiling="+id+"&cell=1";
      draw(c,bySlug.get(id),false,true,highlight?(g,f,i,m,n)=>{
        if(m||n){path(g,f);g.fillStyle="rgba(251,251,237,.70)";g.fill()}
      }:null);
    }
    const more=document.createElement("p");
    more.append("The three- and four-length proofs allow cells of 4, 6, 8, 12 or 16 tiles. Compare the ",
      link(repo+"lemmas/obtuse-three-final.md","three-length theorem"), " (",
      link(repo+"reviews/obtuse_three_final_audit.md","review"), ") and ",
      link(repo+"lemmas/obtuse-four.md","four-length theorem"), " (",
      link(repo+"reviews/obtuse-four-independent.md","review"), ").");
    const related=document.createElement("details"), title=document.createElement("summary");
    title.textContent="One length, two lengths and the octagon case";
    related.append(title);
    function branch(...pieces) {
      const row=document.createElement("p");row.append(...pieces);related.append(row);
    }
    branch("One length. If all twelve sides are equal and all angles are strictly between 90° and 180°, any tileable pair also admits a repeat in two directions. Other arrangements may be nonperiodic. ",
      link(repo+"lemmas/unit-census.md","Census proof")," · ",link(repo+"reviews/unit-census-independent.md","Review")," · ",
      link("#experiments=equilateral-partners","Compare four examples →"));
    branch("Two lengths remain open in general. In ",
      link("#tiling=obtuse-binary-six&cell=1","one six-tile repeat"),
      " the pentagons meet in trios. ",link(repo+"lemmas/obtuse-binary-six.md","Why six are necessary"),
      ". For a different pair, ",
      link("#tiling=obtuse-binary-00001-0001011&cell=1","eight pentagons and eight heptagons"),
      " form the smallest repeat. Matching neighbors forces the whole tiling for these particular shapes. ",
      link(repo+"lemmas/obtuse-binary-closure.md","Row 45 proof")," · ",
      link(repo+"reviews/obtuse-binary-closure.md","Independent review"));
    branch("Octagon partner. With the same angle bounds and at least five distinct lengths, any tileable pair has a repeat with twice as many pentagons as octagons. Explore the smallest repeats for four different pairs. ",
      ...[3,6,9,12].map(n=>link("#tiling=obtuse-octagon-"+n+"&cell=1",n+" tiles → ")),
      link(repo+"lemmas/obtuse-octagon.md","Proof")," · ",link(repo+"reviews/obtuse-octagon-hostile.md","Review"));
    const reason=document.createElement("p");
    const explanations={
      4:"A pentagon must meet another pentagon by a half-turn. The two orientations cannot be related by a translation. At least two of each shape are needed.",
      6:"A particular pentagon corner always meets two copies of that same corner. The pentagon count is therefore divisible by three, and so is the heptagon count.",
      8:"Pentagons pair by half-turns. These pairs preserve handedness, and both mirror images occur equally often. That requires at least four pentagons and four heptagons.",
      12:"One pentagon corner occurs in triples. Heptagons pair across a unique side length. Each shape count must therefore be divisible by both three and two.",
      16:"Count the ways a tile and its neighbors fit together, including mirror images. Eight local arrangements must occur equally often. One arrangement always comes in half-turn pairs, so each appears at least twice."
    };
    get("explain").append(reason,more,related);
    options(["4 tiles","6 tiles","8 tiles","12 tiles","16 tiles · 4 lengths","16 tiles · 3 lengths"],i=>{
      n=[4,6,8,12,16,16][i];lengths=[8,6,7,4,4,3][i];
    });
    const focus=document.createElement("input"), caption=document.createElement("label");
    focus.type="checkbox";focus.checked=true;focus.onchange=()=>{highlight=focus.checked;paint()};
    caption.append(focus,"Highlight one copy of each tile in the repeat");controls.append(caption);
    return ()=>{
      show(n>8?"obtuse-"+lengths+"-lengths-"+n:"obtuse-minimum-"+n);
      message(lengths+" distinct lengths · "+n/2+" pentagons and "+n/2+" heptagons. No smaller repeat exists for this pair.");
      reason.replaceChildren(explanations[n]+" ",
        link(repo+"lemmas/"+(lengths===3?"obtuse-three":lengths===4?"obtuse-four":"unrestricted-obtuse")+".md","Why "+n+" tiles ↗"));
    };
  }
  function sphinx() {
    const data=JSON.parse($("star-witness").textContent);
    const star=slider("Lattice point",1,6,2);
    let source=false;
    options(["Two-tile repeat","Substitution patch"],i=>source=!!i);
    get("links").append(link(repo+"reviews/sphinx-approximants-independent.md","Equal views"),
      link(repo+"reviews/sphinx-approximants-equality-review.md","Independent review"),
      link("#tiling=sphinx-legal-star-periodic&cell=1","Open repeat →"),
      link("#tiling=sphinx-substitution-plane","Nested plane →"));
    return ()=>{
      const {g,w,h}=setup(c), item=data.stars[star.value-1];
      const [a,b]=source?item.order4_vertex:item.vertex;
      const s=Math.min(w/7,h/4.5);
      const project=([x,y])=>[w/2+s*(x+y/2),h/2-s*y*Math.sqrt(3)/2];
      g.lineJoin="round";g.strokeStyle=ink;g.lineWidth=1.1;
      for(const f of source?data.order4_sphinxes:data.periodic_patch){
        path(g,f.map(([x,y])=>project([x-a,y-b])));
        g.fillStyle="#dbe4d9";g.fill();g.stroke();
      }
      for(const f of item.centered_polygons){
        path(g,f.map(project));g.fillStyle=f[1][0]>f[0][0]?terracotta:green;g.fill();g.stroke();
      }
      g.beginPath();g.arc(w/2,h/2,5,0,Math.PI*2);g.fillStyle=red;g.fill();
      g.strokeStyle="white";g.lineWidth=2;g.stroke();
      message("Point "+star.value+" of 6 · "+item.centered_polygons.length+" tiles touch the dot. "+
        (source?"Order-four patch at ("+a+", "+b+"). Blank space is outside the patch.":"Repeating plane at ("+a+", "+b+"). Switch views and watch the colored tiles stay put."));
    };
  }
  function period() {
    get("links").append(link(repo+"reviews/unrestricted-one-to-two-periods-review.md","Independent review"),
      link(repo+"literature/2026-12-18-one-period-priority.md","History of the conjecture"));
    // At row j the offset is a quadratic irrational modulo one horizontal period.
    const offsets=Array.from({length:7},(_,j)=>mod(j*j*Math.sqrt(2),1));
    let repeat=false,row=3,drag;
    options(["Slide rows","Repeat three rows","Repeat one row"],i=>repeat=i);
    const strip=document.createElement("p");
    strip.textContent="Try repeating one row. The region between two consecutive horizontal seams is already a strip of minimum possible width for these rectangles. In the proof a narrower strip can emerge inside a larger one. At minimum width, internal straight contacts cannot extend arbitrarily far. That bound lets a section recur and close up along the strip.";
    get("explain").append(strip);
    const sourceRow=j=>repeat===2?3:repeat?2+mod(j-2,3):j;
    const shift=slider("Shift row 4",0,100,Math.round(offsets[3]*100));
    shift.oninput=()=>{offsets[3]=shift.value/100;paint()};
    c.style.touchAction="none"; c.style.cursor="grab";
    const unit=()=>c.clientHeight*.55;
    c.onpointerdown=e=>{
      c.setPointerCapture(e.pointerId);
      const y=Math.min(6,Math.floor(7*e.offsetY/c.clientHeight));
      row=sourceRow(y);
      drag=[e.clientX,offsets[row]];
    };
    c.onpointermove=e=>{
      if(!drag)return;
      offsets[row]=mod(drag[1]+(e.clientX-drag[0])/unit(),1);
      if(row===3)shift.value=offsets[row]*100;
      paint();
    };
    c.onpointerup=c.onpointercancel=()=>drag=null;
    return ()=>{
      const {g,w,h}=setup(c),u=unit(),v=h/7;
      g.strokeStyle=ink;g.lineWidth=1.3;
      for(let j=0;j<7;j++){
        const d=offsets[sourceRow(j)];
        for(let x=(d-1)*u;x<w;x+=u) {
          g.fillStyle=terracotta;g.fillRect(x,j*v,.4*u,v);g.strokeRect(x,j*v,.4*u,v);
          g.fillStyle=green;g.fillRect(x+.4*u,j*v,.6*u,v);g.strokeRect(x+.4*u,j*v,.6*u,v);
        }
      }
      if(repeat===1)dashed(g,(w-u)/2,2*v,u,3*v);
      else dashed(g,(w-u)/2,3*v,u,v);
      message(repeat===2?"Every row now copies row 4. One strip supplies both periods.":repeat?"Rows 3–5 now repeat vertically. Drag a row to move all its copies.":"One horizontal period per row. The dashed strip can slide independently.");
    };
  }
  function rank(start) {
    const cell=JSON.parse($("length-motif").textContent);
    const {change,area,det,add}=ResultGeometry;
    const tabs=document.createElement("div");tabs.className="r-tabs";
    const note=document.createElement("p");get("explain").prepend(note);
    get("links").append(link(repo+"lemmas/area-signature-obstruction.md","Area argument"),
      link(repo+"reviews/area-signature-independent.md","Area review"),
      link(repo+"lemmas/unrestricted-obtuse.md","Four-tile example"),
      link("#tiling=obtuse-minimum-4&cell=1","Open repeat →"),
      link(repo+"searches/fault-bank-words.md","Exact rank-nine pair"),
      link(repo+"lemmas/pentagon-fault-budget.md","Seam proof"),
      link(repo+"reviews/pentagon-fault-budget-independent.md","Seam review"),
      link("#experiments=fault-bank-words","Full packing →"));
    const more=document.createElement("details"), summary=document.createElement("summary");
    summary.textContent="How can signs rule out a tiling without a repeat?";
    const paragraph=text=>{const p=document.createElement("p");p.textContent=text;more.append(p)};
    more.append(summary);
    paragraph("Here is one case. Suppose a pentagon accounts for at most three independent lengths. To reach nine, its partner must add at least six more. Give every pentagon side the value zero. Give six independent new lengths, in order around the partner, alternating values +1, −1, +1, −1, +1, −1. These are bookkeeping values. The physical lengths stay positive.");
    paragraph("Extend the assignment by respecting rational sums. Where two rows of sides begin and end together along a straight seam, their values now add to the same total. Ignore zero entries. Each partner has at least six sign changes around its boundary, including the last turn back to the start.");
    paragraph("A planar graph count allows at most four changes per active tile on average in the large-scale limit. The extra changes would grow with the area, while the boundary can absorb only an amount proportional to its length. Both shapes must keep appearing because neither can tile alone. That gives a contradiction. Other pentagon ranks and the hexagon case need additional arguments.");
    const frontier=document.createElement("p");
    frontier.append("What remains open? At or below the applicable limit, the rank count alone cannot decide whether a tiling exists or repeats. A ",
      link(repo+"lemmas/five-projected-lengths.md","draft argument")," studies the case where one polygon adds five independent lengths beyond the other.");
    const ratio=document.createElement("p");
    ratio.append("If one perimeter is a rational multiple of the other, the limit drops to seven. Assign a free value to each independent length, respecting rational sums. Closing the two shapes imposes at most four scalar equations. Making both perimeter sums zero now costs at most one more equation because the sums are proportional. The ",
      link(repo+"lemmas/zero-perimeter-perturbation.md","zero-perimeter proof")," (",
      link(repo+"reviews/zero-perimeter-revised.md","revised proof confirmed"),") leaves at most two independent freedoms. So the rank is at most 4 + 1 + 2 = 7.");
    get("explain").append(ratio,more,frontier);
    get("links").append(link(repo+"lemmas/block-sign-variation.md","Sign variation proof"),
      link(repo+"reviews/block-sign-and-eight-independent.md","Independent review"),
      link(repo+"lemmas/periodic-area-pencil.md","Earlier period test"),
      link(repo+"lemmas/zero-perimeter-perturbation.md","Four-dimensional bound"));
    const areaProof=document.createElement("details"), heading=document.createElement("summary");
    heading.textContent="How does the signed area test work?";
    areaProof.append(heading,"Assign one number per distinct length in a whole-edge tiling with both species uniformly present. Closing both shapes costs at most four scalar equations. Nine lengths leave at least five free changes. The classical polygon area formula would then give at least three independent directions on whose span the weighted area is negative except at zero. But the large-scale area is a two-by-two determinant, which allows only two. The contradiction rules out the tiling. For unrestricted contacts the later zero-perimeter proof bounds the dimension by four for assignments respecting rational sums.");
    const formula=document.createElement("p");
    formula.textContent="In the area view, shorten the heptagon sides pointing at 210°, 315° and 60° by t, 2 sin(15°) × t and t respectively. Their vector changes sum to zero. This uses the whole-edge version of the argument.";
    areaProof.append(formula);get("explain").append(areaProof);
    const support=document.createElement("details"), title=document.createElement("summary");
    title.textContent="Supporting proofs and checks";
    const links=get("links"), list=document.createElement("div");
    list.append(...[...links.children].slice(1));
    support.append(title,list);
    links.append(link(repo+"lemmas/length-rank-demonstration.md","Exact slider geometry"),
      link(repo+"reviews/length-rank-demonstration.md","Independent slider check"),support);
    const modes=["rank","area","banks"];
    const chapter=chapters.find(row=>row[0]==="rank");
    const headers={
      rank:[chapter[3],implications.rank,chapter[4]],
      area:["Why compare a tile with its repeat cell?",
        "A repeating patch has two ways to measure area. Adding the tiles must agree with measuring the parallelogram that repeats.",
        "Shorten three sides of the green heptagon. The dashed cell follows the changing pattern. Even when the red sides collapse and then reverse, both signed totals agree. Too many independent changes would make that agreement impossible."],
      banks:["Can two long rows grow into a plane?",
        "These pentagons make arbitrarily long seams, yet no arrangement of them can cover the plane.",
        "Neither shape tiles alone. Together they have nine independent lengths. Slide to add pairs and see the two rows line up again despite the mismatched contacts."]
    };
    let render;
    function select(key){
      controls.replaceChildren(tabs);
      ["title","why","intro"].forEach((id,i)=>get(id).textContent=headers[key][i]);
      [...tabs.children].forEach((b,i)=>b.setAttribute("aria-pressed",modes[i]===key));
      if(key==="banks"){
        note.textContent="A different pair. The small pentagon contributes four independent lengths, the large one five more. The rows use the same bases in opposite orders, so the totals agree. Red dots mark legal T-junctions between the end lines. The seam proof subtracts two ends from the junction count and balances these costs across the plane. A positive count on this block alone proves nothing about extension.";
        render=banks();return;
      }
      const formal=key==="area";
      note.textContent=formal?
        "Follow the dashed cell and the red arrows. Shorten three sides belonging only to the heptagon so the boundary still closes. At first the heptagons and cell shrink together. Beyond zero, a side runs backwards. Only the four oriented outlines and their period vectors are shown then. Their signed areas still balance. A negative total alone is harmless.":
        "Move the slider one step. The red heptagon side gets shorter and four other sides change to keep the polygon closed. White gaps open and the green tiles overlap pale neighbors. That rules out this particular fit. The length bound goes further. The pentagon already supplies four independent lengths. At every positive step the five changed lengths add five more. Since neither strictly obtuse shape tiles alone, no rearrangement can cover the plane.";
      const input=slider(formal?"Shorten by t":"Shorten the red edge",0,formal?450:35,0);
      const collapse=Math.hypot(...cell.faces[2][1]);
      let atCollapse=false;
      options(formal?["Original","Smaller cell","First collapse","Reversed edges"]:["Fits","Break the fit"],i=>{
        atCollapse=formal&&i===2;
        input.value=formal?[0,125,Math.round(collapse*1000),450][i]:[0,35][i];
      });
      input.oninput=()=>{
        atCollapse=false;
        controls.querySelectorAll(":scope > button").forEach(b=>b.setAttribute("aria-pressed","false"));
        paint();
      };
      render=()=>{
        const {g,w,h}=setup(c),t=atCollapse?collapse:input.value/1000;
        const {faces,basis}=change(cell,t,formal);
        const diagnostic=formal?t>=collapse:t>0;
        const s=Math.min(w/.78,h/.78);
        const xy=([x,y])=>[w/2+s*(x-.09),h/2-s*(y-.03)];
        function polygon(f,i,ghost=false){
          path(g,f.map(xy));g.fillStyle=ghost?"#e1e6dc":i<2?terracotta:green;
          g.strokeStyle=ghost?"#a8b7ab":ink;g.lineWidth=ghost?.9:1.55;
          g.globalAlpha=diagnostic&&!ghost?.68:1;g.fill();g.stroke();g.globalAlpha=1;
        }
        g.lineJoin="round";
        // When the cell folds only draw its four formal polygons.
        if(!formal||!diagnostic){
          const [u,v]=basis;
          const copies=Math.ceil((w/s+2)/.20);
          for(let m=-copies;m<=copies;m++)for(let n=-2*copies;n<=2*copies;n++){
            if(!m&&!n)continue;
            const x=m*u[0]+n*v[0],y=m*u[1]+n*v[1];
            if(Math.abs(x)>w/(2*s)+.6||Math.abs(y)>.95)continue;
            (formal?faces:cell.faces).forEach((f,i)=>polygon(f.map(z=>add(z,[x,y])),i,true));
          }
        }
        faces.forEach((f,i)=>polygon(f,i));
        if(formal){
          // Replacing U by U−V preserves the lattice and its determinant.
          const [a,v]=basis,u=[a[0]-v[0],a[1]-v[1]], origin=add([.09,.03],add(u,v).map(x=>-x/2));
          path(g,[[0,0],u,add(u,v),v].map(p=>xy(add(origin,p))));
          g.strokeStyle="#fff";g.lineWidth=5;g.stroke();g.setLineDash([6,4]);
          g.strokeStyle=ink;g.lineWidth=2;g.stroke();g.setLineDash([]);
          for(const f of faces.slice(2)){
            const a=xy(f[0]),b=xy(f[1]);
            g.strokeStyle=red;g.lineWidth=3;g.beginPath();g.moveTo(...a);g.lineTo(...b);g.stroke();
            g.beginPath();g.arc(...a,4,0,Math.PI*2);g.fillStyle=red;g.fill();
            if(Math.hypot(a[0]-b[0],a[1]-b[1])>11){
              g.save();g.translate(...b);g.rotate(Math.atan2(b[1]-a[1],b[0]-a[0]));
              path(g,[[0,0],[-10,5],[-10,-5]]);g.fill();g.restore();
            }
          }
          const total=faces.reduce((a,f)=>a+area(f),0);
          message((atCollapse?"Red sides shrink to points":diagnostic?"Formal outlines · red arrows reversed":"Tiling")+(atCollapse?" · t ≈ "+t.toFixed(5):" · t = "+t.toFixed(3))+" · Signed area of four tiles "+total.toFixed(4)+" · Cell determinant "+det(u,v).toFixed(4));
        }else{
          for(const [i,j] of [[2,6],[3,6]]){
            const a=xy(faces[i][j]),b=xy(faces[i][0]);
            g.strokeStyle=red;g.lineWidth=4;g.beginPath();g.moveTo(...a);g.lineTo(...b);g.stroke();
            for(const z of [a,b]){
              g.beginPath();g.arc(...z,4,0,2*Math.PI);g.fillStyle=red;g.fill();g.lineWidth=1.5;g.strokeStyle="white";g.stroke();
            }
          }
          message(t?"Rank 9 · 10 distinct lengths · t = "+t.toFixed(3)+" · Each red edge falls short by ≈ "+(t*Math.sqrt(5)/2).toFixed(4)+". Pale neighbors show the old fit.":"Rank 4 · 8 distinct lengths · The four colored tiles repeat across the plane. Each red edge fits its orange neighbor exactly.");
        }
      };
    }
    modes.forEach((key,i)=>{
      const b=document.createElement("button");b.textContent=["Edge fit","Signed area","Rank-nine seam"][i];
      b.onclick=()=>{select(key);history.replaceState(null,"","#results="+key);paint()};
      tabs.append(b);
    });
    select(start);
    return ()=>render();
  }
  function banks() {
    const input=slider("Pairs per row",2,8,4,2);
    let detail=false;
    options(["Full seam","Enlarge junctions"],i=>detail=!!i);
    const faces=patches.find(p=>p.id==="fault-bank-words").patches[1].faces;
    return ()=>{
      const {g,w,h}=setup(c), n=Number(input.value);
      const rows=[[],[]],points=[[],[]];
      for(const j of [0,1]) {
        let start=0;
        for(let i=0;i<n;i++)for(const f of [faces[(i<n/2)===!j?0:8],faces[1]]) {
          const base=f.filter(p=>p[1]===0).map(p=>p[0]), left=Math.min(...base);
          rows[j].push(f.map(([x,y])=>[start+x-left,j?-y:y]));
          start+=Math.max(...base)-left; points[j].push(start);
        }
      }
      const end=points[0].at(-2);
      const s=detail?Math.min(w/4.5,h/3.5):Math.min((w-30)/points[0].at(-1),h/14);
      const offset=detail?w/2-s*(points[0][n-1]+points[1][n])/2:15;
      const xy=([x,y])=>[offset+x*s,h/2-y*s];
      g.lineWidth=.85;g.strokeStyle=ink;
      rows.forEach(row=>row.forEach((face,i)=>{
        path(g,face.map(xy));g.fillStyle=i%2?green:terracotta;g.fill();g.stroke();
      }));
      points.forEach((xs,j)=>xs.slice(0,-2).forEach(x=>{
        g.beginPath();g.arc(offset+x*s,h/2,detail?5:Math.min(3,s*.32),0,Math.PI*2);g.fillStyle=red;g.fill();
        if(detail){g.strokeStyle="white";g.lineWidth=1.5;g.stroke()}
      }));
      if(detail){
        message("Close-up · Red points mark T-junctions near the middle of the seam. The two rows change bases here.");
        return;
      }
      g.strokeStyle=ink;g.lineWidth=1.6;
      for(const x of [offset,offset+end*s]){g.beginPath();g.moveTo(x,h*.17);g.lineTo(x,h*.83);g.stroke()}
      const t=4*n-4;
      label(g,w/2,h*.1,(2*n-1)+" sides per row between markers",15);
      label(g,w/2,h*.94,t+" junctions − 2 ends = "+(t-2),17);
      message(4*n+" tiles · The first endpoints to coincide again lie just before the final large pentagon.");
    };
  }
  chapters.forEach(([slug,name],i)=>{
    const a=link("#results="+slug,name),n=document.createElement("span");
    n.textContent=String(i+1).padStart(2,"0");a.prepend(n);get("menu").append(a);
    get("select").add(new Option(name,slug));
  });
  get("select").onchange=()=>location.hash="results="+get("select").value;
  const implications = {
    pentagons:"To force aperiodicity with two pentagons, we need at least three angle values. A single repeating arrangement disqualifies a pair.",
    regular:"A single missing angle or mismatched side can rule out a partner. Every pair that fits can repeat.",
    finite:"Even with staggered seams, finitely many angle and length equations suffice to tell whether a tiling exists. Finding that list is a separate problem.",
    hexagons:"Two different tests rule out forced aperiodicity. One compares opposite corners. The other counts lengths on each shape.",
    eight:"For these strictly obtuse pentagon–heptagon pairs, one common length or at least three distinct lengths guarantees a repeating alternative whenever the pair tiles. The two-length case remains open in general.",
    period:"To rule out every kind of repeat, we only need to exclude repeating cells, however large. Even a single direction of repeat would give us a cell in some arrangement.",
    rank:"Choosing nine independent lengths once looked like a way to prevent repeats. It also prevents the pair from tiling at all when neither shape tiles alone.",
    sphinx:"Even if a cut produces two convex pieces in a nonrepeating pattern, a rule with a fixed viewing radius also lets the pieces repeat."
  };
  function credit(key) {
    const {note,works}=Attribution[key];
    const section=get("credit"), head=document.createElement("strong");
    head.textContent="Earlier work and project contribution";
    const detail=document.createElement("p");
    detail.textContent=note;
    section.replaceChildren(head,detail);
    for(const [author,title,locator,url] of works) {
      const row=document.createElement("p"), cite=document.createElement("cite");
      row.className="citation";
      cite.append(link(url,title+" ↗"));
      row.append(author,", ",cite," · ",locator);
      section.append(row);
    }
    const study=["regular","finite"].includes(key)?"literature/website-additions-2026-12-19.md":
      ["pentagons","hexagons","sphinx"].includes(key)?
      "literature/priority-constructions-2026-12-19.md":"literature/priority-structural-2026-12-19.md";
    section.append(link(repo+study,"19 December comparison and search record →"));
    if(key==="hexagons")section.append(" · ",link(repo+"literature/website-additions-2026-12-19.md","Length comparison →"));
    get("why").textContent=implications[key];
  }
  function open(slug) {
    const mode=["banks","area"].includes(slug)?slug:"rank";
    if(mode!=="rank")slug="rank";
    const i=Math.max(0,chapters.findIndex(d=>d[0]===slug));
    const [key,,kind,title,intro,text,source,start]=chapters[i];
    [...get("menu").children].forEach((a,j)=>j===i?a.setAttribute("aria-current","page"):a.removeAttribute("aria-current"));
    get("select").value=key;
    credit(key);
    get("audit").open=false;
    get("notes").innerHTML=audit.chapters[chapters[i][1]];
    get("title").textContent=title;get("kind").textContent=kind;
    get("intro").textContent=intro;get("explain").textContent=text;
    controls.replaceChildren();get("links").replaceChildren(link(repo+source,key==="eight"?"Proof for five or more lengths":"Read the project proof"));
    c.onpointerdown=c.onpointermove=c.onpointerup=c.onpointercancel=null;
    c.removeAttribute("style");
    const next=chapters[(i+1)%chapters.length];
    get("next").href="#results="+next[0];get("next").textContent="Next · "+next[1]+" →";
    paint=start(mode);paint();window.scrollTo(0,0);
  }
  return {open,paint:()=>paint()};
})();
