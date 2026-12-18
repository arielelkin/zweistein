const Results = (() => {
  const chapters = [
    ["eight","Minimum repeats","Sharp bounds","How small can a repeat be?",
      "Every angle must lie strictly between 90° and 180°. Count distinct side lengths across both shapes. With five or more lengths, eight tiles suffice for a repeat. With three or four lengths, sixteen suffice. Both bounds are attained. The one-length proof gives no such size claim.",
      "Exactly three corners meet at every vertex. Counting corners and angles forces equal numbers of both shapes in a cell.",
      "lemmas/unrestricted-obtuse.md", eight],
    ["period","One period implies two","Existence theorem","A second direction to repeat",
      "If a finite set of convex polygons tiles the plane with one translation symmetry, it can also tile with two independent translations. The new tiling may rearrange the pieces, omit some shapes and change the original period.",
      "Drag any row sideways. Each row still repeats horizontally after one orange and one green rectangle. Copying three rows vertically builds a second period. This example starts with straight strips. The proof also handles partial contacts and tilings without visible strips.",
      "lemmas/unrestricted-one-to-two-periods.md", period],
    ["rank","Nine independent lengths","Nonexistence theorem","Why nine independent lengths rule out a tiling",
      "If two convex polygons tile together but neither tiles alone, the rational span of all their side lengths has dimension at most eight. Any number of sides, arbitrary orientations, reflections and partial side contacts are allowed.",
      "Count a length as independent if you cannot build it by adding or subtracting rational multiples of the lengths already counted. For example, 1, 2 and 3 count as one. Adding √2 raises the count to two. Adding 1 + √2 leaves it at two. In the diagram, green bars are independent and orange bars are multiples of √2. These are sample lengths, without a proposed pair of polygons.",
      "lemmas/eight-length-rank.md", rank],
    ["area","Signed area","Area obstruction","How can area turn negative?",
      "Keep a rectangle’s edge axes fixed. Add t to its width and subtract t from its height. The boundary always closes. Past zero height, the signed edge lengths reverse two arrows and the area becomes negative.",
      "One negative value is harmless. What matters is how many independent changes can give negative area in every combination except zero. The rectangle only demonstrates the sign. For two convex polygons neither of which tiles alone, the test counts changes that close both shapes and scale the totals around allowed cycles of straight contacts by a common factor. If the pair tiles, at most four independent changes pass these conditions.",
      "lemmas/area-signature-obstruction.md", area],
    ["banks","Pentagon seams","Nonexistence theorem","A long seam can still lead nowhere",
      "Two convex pentagons that cannot tile individually cannot tile together if at least nine side lengths are independent over the rational numbers. That means no one of the nine is a sum of rational multiples of the others. The pair shown here meets those conditions and makes arbitrarily long seams. Here the small pentagon switches between two bases, in opposite orders above and below.",
      "Dots mark legal T-junctions where endpoints miss each other. Each adds one unit to the block account. A complete mismatched block receives two units back at its ends. The proof balances these costs against corner contributions throughout the plane. One positive block alone does not prove a contradiction.",
      "lemmas/pentagon-fault-budget.md", banks],
    ["gold","Golden stripes","Nonperiodic construction","A repeat that keeps growing",
      "Cross two copies of a binary sequence. A green square marks a crossing of two selected stripes. Move through rational approximations to the inverse golden ratio, then switch to the irrational limit.",
      "Select a stripe each time the running sum of the slope crosses or reaches another integer. At slope p/q the selection pattern repeats every q positions along both axes. At the limit the density is irrational, ruling out a repeating sequence. This grid shows the stripe choices. In the actual hexagon construction the crossings are recoverable from width plus height. That tiling has no translation symmetry and requires more than two shapes.",
      "searches/golden-stripe-hexagons.md", gold],
    ["junctions","Multiplying rows","Nonperiodic construction","Where did the fourth corner go?",
      "Replace some four-way meetings on a square grid with short diagonals. Two pentagons and two hexagons fill the plane. Slide between rows to find the junctions left intact, marked in red.",
      "Each row has a number α. Double it below 1½, otherwise multiply by ⅔. No row number recurs. Above 2, the fraction of intact junctions along the infinite row is α − 2. Distinct positive fractions rule out any shift to a different row, and infinitely many of them rule out a shared horizontal repeat. Split every junction instead and a single repeating hexagon remains.",
      "searches/multiplier-junctions.md", junctions],
    ["sphinx","Cutting the Sphinx","Nonperiodic construction","One pattern, two convex pieces",
      "Four smaller Sphinxes fit into one doubled copy. Cut off the triangular caps and the remaining trapezoids still fit. Toggle the cut to follow each tile in place.",
      "The geometry uniquely recovers the larger groups. Any period would halve again and again on the same triangular lattice, leaving only zero. But a half-turn pairs either convex piece with a copy to form a repeating parallelogram. The arrangement has no period, while the shapes still permit one.",
      "lemmas/sphinx-triangle-trapezoid-plane.md", sphinx]
  ];
  const get = id => $("r-"+id);
  const c=get("picture"), controls=get("controls");
  const repo="https://github.com/arielelkin/zweistein/blob/main/research/";
  const audit=JSON.parse($("source-audit").textContent);
  get("download").href=URL.createObjectURL(new Blob([audit.raw],{type:"text/markdown;charset=utf-8"}));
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
  function viewer(id) {
    const a=link("","Open in atlas →"); get("links").append(a);
    return (slug=id,cell=true)=>{
      a.href="#tiling="+slug+(cell?"&cell=1":"");
      draw(c,bySlug.get(slug),false,cell);
    };
  }
  function label(g,x,y,text,size=15,color=ink) {
    g.font="600 "+size+"px Arial";g.textAlign="center";g.fillStyle=color;g.fillText(text,x,y);
  }
  function dashed(g,x,y,w,h) {
    g.save();g.strokeStyle="#fffdf5";g.lineWidth=5;g.strokeRect(x,y,w,h);
    g.strokeStyle=ink;g.lineWidth=2;g.setLineDash([6,4]);g.strokeRect(x,y,w,h);g.restore();
  }
  function eight() {
    let n=4, lengths=8;
    const show=viewer();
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
      " the pentagons meet in trios. ",link(repo+"lemmas/obtuse-binary-six.md","Why six are necessary"));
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
    return ()=>{
      show(n>8?"obtuse-"+lengths+"-lengths-"+n:"obtuse-minimum-"+n);
      message(lengths+" distinct lengths · "+n/2+" pentagons and "+n/2+" heptagons. No smaller repeat exists for this pair.");
      reason.replaceChildren(explanations[n]+" ",
        link(repo+"lemmas/"+(lengths===3?"obtuse-three":lengths===4?"obtuse-four":"unrestricted-obtuse")+".md","Why "+n+" tiles ↗"));
    };
  }
  function junctions() {
    const row=slider("Row",0,16,1);
    let uniform=false;
    options(["Four shapes","Split every junction"],i=>{uniform=!!i;row.disabled=uniform});
    const a=link("","Open in atlas →"); get("links").append(a);
    return ()=>{
      const {g,w,h}=setup(c), j=Number(row.value);
      Multiplier.draw(g,w,h,2,[0,0],"clay",j,uniform);
      a.href=uniform?"#tiling=multiplier-hexagon-alone&cell=1":"#tiling=multiplier-junctions";
      const [n,d]=Multiplier.ratio(j), intact=n>2n*d?n-2n*d:0n;
      message(uniform?"One hexagon repeats in both directions. The original pattern is optional.":
        "Row "+j+" · α = "+n+"/"+d+" · "+(100*Number(intact)/Number(d)).toFixed(2)+"% four-way junctions along this row");
    };
  }
  function sphinx() {
    const ids=["sphinx-substitution-plane","sphinx-triangle-trapezoid-plane","sphinx-trapezoid-alone","kite-mesh-triangle","sphinx-legal-star-periodic"];
    const show=viewer();
    let i=0;
    const limit=document.createElement("p");
    limit.append("Choose any viewing radius. Start with the two-tile uncut repeat and repeatedly replace each enlarged tile by four smaller ones. Eventually this repeating tiling has exactly the same set of views of that radius as the nonrepeating pattern. Even a fixed number of parent levels can be included. A cut chosen from those views must work on a repeating tiling too. The repeat can depend on the radius. Extra markings or unlimited information are outside this argument.");
    get("explain").append(limit);
    get("links").append(link(repo+"lemmas/sphinx-periodic-approximants.md","Local recut proof"),
      link(repo+"reviews/sphinx-approximants-independent.md","Extension to equal views"),
      link(repo+"reviews/sphinx-approximants-equality-review.md","Independent review"));
    options(["Uncut","Cut","Trapezoids","Triangles","Uncut repeat"],j=>i=j);
    return ()=>{
      show(ids[i],i>=2);
      message(["A nonconvex pentagon in twelve orientations.","The same view after cutting every pentagon.","Two trapezoids make one repeat.","Two triangles make one repeat.","Two uncut Sphinxes repeat. Their local vertex arrangements also appear in the substitution."][i]);
    };
  }
  function period() {
    get("links").append(link(repo+"reviews/unrestricted-one-to-two-periods-review.md","Independent review"),
      link(repo+"literature/2026-12-18-one-period-priority.md","History of the conjecture"));
    // At row j the offset is a quadratic irrational modulo one horizontal period.
    const offsets=Array.from({length:7},(_,j)=>mod(j*j*Math.sqrt(2),1));
    let repeat=false,row=3,drag;
    options(["Slide rows","Repeat three rows"],i=>repeat=!!i);
    const shift=slider("Shift row 4",0,100,Math.round(offsets[3]*100));
    shift.oninput=()=>{offsets[3]=shift.value/100;paint()};
    c.style.touchAction="none"; c.style.cursor="grab";
    const unit=()=>Math.min(c.clientWidth/2.5,c.clientHeight*.65);
    c.onpointerdown=e=>{
      c.setPointerCapture(e.pointerId);
      const y=Math.min(6,Math.floor(7*e.offsetY/c.clientHeight));
      row=repeat?2+mod(y-2,3):y;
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
        const d=offsets[repeat?2+mod(j-2,3):j];
        for(let x=(d-1)*u;x<w;x+=u) {
          g.fillStyle=terracotta;g.fillRect(x,j*v,.4*u,v);g.strokeRect(x,j*v,.4*u,v);
          g.fillStyle=green;g.fillRect(x+.4*u,j*v,.6*u,v);g.strokeRect(x+.4*u,j*v,.6*u,v);
        }
      }
      if(repeat)dashed(g,(w-u)/2,2*v,u,3*v);
      else dashed(g,(w-u)/2,3*v,u,v);
      message(repeat?"Rows 3–5 now repeat vertically. Drag a row to move all its copies.":"One horizontal period per row. The dashed strip can slide independently.");
    };
  }
  function rank() {
    const input=slider("Rational rank",5,10,9);
    const primes=[2,3,5,7,11,13,17,19,23,29];
    let earlier=false;
    options(["Tiling test","Earlier repeat test"],i=>earlier=!!i);
    const more=document.createElement("details"), summary=document.createElement("summary");
    summary.textContent="How can signs rule out a tiling without a repeat?";
    const paragraph=text=>{const p=document.createElement("p");p.textContent=text;more.append(p)};
    more.append(summary);
    paragraph("Here is one case. Suppose a pentagon accounts for at most three independent lengths. To reach nine, its partner must add at least six more. Give every pentagon side the value zero. Give six independent new lengths, in order around the partner, alternating values +1, −1, +1, −1, +1, −1. These are bookkeeping values. The physical lengths stay positive.");
    paragraph("Extend the assignment by respecting rational sums. Where two rows of sides begin and end together along a straight seam, their values now add to the same total. Ignore zero entries. Each partner has at least six sign changes around its boundary, including the last turn back to the start.");
    paragraph("A planar graph count allows at most four changes per active tile on average in the large-scale limit. The extra changes would grow with the area, while the boundary can absorb only an amount proportional to its length. Both shapes must keep appearing because neither can tile alone. That gives a contradiction. Other pentagon ranks and the hexagon case need additional arguments.");
    const frontier=document.createElement("p");
    frontier.append("What remains open? At rank eight or below, this test alone cannot decide whether a tiling exists or repeats. A ",
      link(repo+"lemmas/five-projected-lengths.md","draft argument")," studies the case where one polygon adds five independent lengths beyond the other.");
    get("explain").append(more,frontier);
    get("links").append(link(repo+"lemmas/block-sign-variation.md","Sign variation proof"),
      link(repo+"reviews/block-sign-and-eight-independent.md","Independent review"),
      link(repo+"lemmas/periodic-area-pencil.md","Earlier period test"),
      link("#results=banks","See a seam that fails →"));
    return ()=>{
      const q=Number(input.value), {g,w,h}=setup(c),u=w/12;
      label(g,w/2,28,"10 lengths · "+q+" independent",17);
      for(let j=0;j<10;j++){
        const a=j<q, v=a?Math.sqrt(primes[j]):Math.sqrt(2)*(j-2);
        const x=(j+1.5)*u,y=h*.49;
        g.fillStyle=a?green:terracotta;
        g.fillRect(x-.28*u,y-v*h*.032,.56*u,v*h*.032);
        label(g,x,y+18,a?"√"+primes[j]:(j-2)+"√2",Math.min(14,u*.43));
      }
      const limit=earlier?4:8, count=earlier?q-4:q;
      label(g,w/2,h*.67,earlier?"At least "+count+" freedoms after closure":"Rational rank · "+count,15);
      const d=Math.min(u*1.1,47), start=(w-(limit+2)*d)/2;
      for(let i=0;i<limit+2;i++) {
        g.fillStyle=i>=count?"#e8e7dc":i<limit?ink:red;
        g.fillRect(start+i*d+2,h*.73,d-4,h*.1);
      }
      g.strokeStyle=ink;g.lineWidth=1.5;g.strokeRect(start,h*.73-3,limit*d,h*.10+6);
      label(g,w/2,h*.93,earlier?"Limit for a repeat · 4":"Limit for any tiling · 8",14);
      const premise="If neither shape tiles alone, ";
      if(earlier) message("Assign one free value per independent length. Closing both polygons uses at most four freedoms. "+(q>8?
        premise+"this earlier test excludes repeats. The stronger test also excludes tiling.":"The earlier count alone is inconclusive."));
      else message(q>8?premise+"rank "+q+" makes any plane tiling impossible, even a nonrepeating one.":
        "Rank "+q+" is within the bound. This alone tells us neither whether the shapes tile nor whether they can repeat.");
    };
  }
  function area() {
    const more=document.createElement("details"), summary=document.createElement("summary");
    summary.textContent="Why four dimensions? The argument behind the test";
    more.append(summary, "Suppose the pair tiles. Viewed at large scale, the weighted sum of the signed areas must equal a two-by-two determinant. That determinant can be negative for every nonzero vector in a subspace of dimension at most two. The polygon formulas give such a subspace of dimension at least d − 2, where d counts allowed independent changes. So d − 2 ≤ 2.");
    get("explain").append(more);
    const input=slider("Change t",0,4,1,.05);
    return ()=>{
      const {g,w,h}=setup(c), t=Number(input.value), a=3+t,b=2-t,A=a*b;
      const s=Math.min(w/8,h/8),x=(w-a*s)/2,y=h*.37,top=y-b*s;
      const color=b<0?red:ink;
      g.fillStyle=b<0?"#f4b7a5":"#a5cdbb";g.fillRect(x,y,a*s,-b*s);
      g.strokeStyle=color;g.lineWidth=2;g.strokeRect(x,y,a*s,-b*s);
      for(const [u,v,r] of [[w/2,y,0],[w/2,top,Math.PI],[x,y-b*s/2,Math.sign(b)*Math.PI/2],[x+a*s,y-b*s/2,-Math.sign(b)*Math.PI/2]]) {
        if(!b|| (Math.abs(Math.cos(r))<.1&&Math.abs(b*s)<15)) continue;
        g.save();g.translate(u,v);g.rotate(r);path(g,[[6,0],[-5,5],[-5,-5]]);g.fillStyle=color;g.fill();g.restore();
      }
      label(g,w/2,24,"Signed area = (3 + t)(2 − t)",17);
      const px=z=>w*.12+w*.76*z/4,py=z=>h*(.78-.012*(3+z)*(2-z));
      g.strokeStyle="#acb6a8";g.beginPath();g.moveTo(px(0),py(2));g.lineTo(px(4),py(2));g.stroke();
      g.beginPath();for(let j=0;j<=100;j++)g.lineTo(px(j/25),py(j/25));
      g.strokeStyle=ink;g.stroke();g.beginPath();g.arc(px(t),py(t),6,0,Math.PI*2);g.fillStyle=red;g.fill();
      label(g,px(0),h*.87,"t = 0",13);label(g,px(2),h*.87,"t = 2",13);label(g,px(4),h*.87,"t = 4",13);
      message("t = "+t.toFixed(2)+" · "+a.toFixed(2)+" × "+b.toFixed(2)+" = "+A.toFixed(3)+" · "+(b>0?"counterclockwise":b<0?"clockwise":"collapsed to a line"));
    };
  }
  function gold() {
    const pairs=[[1,2],[2,3],[3,5],[5,8],[8,13],[13,21],[21,34],null];
    const input=slider("Approximation",1,pairs.length,4);
    get("links").append(link("#tiling=golden-stripe-hexagons","Actual hexagons →"));
    return ()=>{
      const {g,w,h}=setup(c),pair=pairs[input.value-1];
      const p=i=>pair?Math.floor(i*pair[0]/pair[1]):GoldenStripes.floorAlpha(i);
      const bit=i=>p(i+1)-p(i),u=Math.min(w,h)/38;
      const q=pair?pair[1]:0,x=(w-q*u)/2,y=(h-q*u)/2;
      for(let i=-Math.ceil(w/u);i<Math.ceil(w/u);i++)for(let j=-Math.ceil(h/u);j<Math.ceil(h/u);j++) {
        g.fillStyle=["#f7ecd5","#e4b38a","#337969"][bit(i)+bit(j)];
        g.fillRect(x+i*u,y+j*u,u+.4,u+.4);
      }
      if(q)dashed(g,x,y,q*u,q*u);
      message(pair?pair.join("/")+" · "+q+" × "+q+" = "+q*q+" positions per stripe cell.":"(√5 − 1) / 2 ≈ 0.618034 · No finite stripe cell.");
    };
  }
  function banks() {
    const input=slider("Pairs per row",2,8,4,2);
    const faces=patches.find(p=>p.id==="fault-bank-words").patches[1].faces;
    get("links").append(link("#experiments=fault-bank-words","Full packing →"));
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
      const end=points[0].at(-2),s=Math.min((w-30)/points[0].at(-1),h/14);
      const xy=([x,y])=>[15+x*s,h/2-y*s];
      g.lineWidth=.85;g.strokeStyle=ink;
      rows.forEach(row=>row.forEach((face,i)=>{
        path(g,face.map(xy));g.fillStyle=i%2?green:terracotta;g.fill();g.stroke();
      }));
      points.forEach((xs,j)=>xs.slice(0,-2).forEach(x=>{
        g.beginPath();g.arc(15+x*s,h/2+(j?1:-1)*3,Math.min(3,s*.32),0,Math.PI*2);g.fillStyle=red;g.fill();
      }));
      g.strokeStyle=ink;g.lineWidth=1.6;
      for(const x of [15,15+end*s]){g.beginPath();g.moveTo(x,h*.17);g.lineTo(x,h*.83);g.stroke()}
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
    eight:"For these strictly obtuse pentagon–heptagon pairs, one common length or at least three distinct lengths guarantees a repeating alternative whenever the pair tiles. The two-length case remains open in general.",
    period:"To rule out every kind of repeat, we only need to exclude repeating cells, however large. Even a single direction of repeat would give us a cell in some arrangement.",
    rank:"Choosing nine independent lengths once looked like a way to prevent repeats. It also prevents the pair from tiling at all when neither shape tiles alone.",
    area:"A local fit can hide a global impossibility. Too many independent ways to change the side lengths can rule out a pair before we try growing it.",
    banks:"Here is one case of the general length bound. Even an endless row of these pentagons cannot grow into a plane tiling.",
    gold:"The stripes break every repeat, but encoding the crossings this way needs at least three shapes. We would need another way to get down to two.",
    junctions:"One pattern can avoid every repeat even when a single shape in it can repeat by itself. That disqualifies this four-shape construction.",
    sphinx:"The cut gives two convex shapes in a pattern that never repeats. Yet any cut chosen by a fixed local rule here also lets the pieces repeat."
  };
  function credit(key) {
    const {credit,note,works}=Attribution[key];
    const section=get("credit"), head=document.createElement("strong");
    head.textContent=credit;
    section.replaceChildren(head);
    for(const [author,title,locator,url] of works) {
      const row=document.createElement("p"), cite=document.createElement("cite");
      row.className="citation";
      cite.append(link(url,title+" ↗"));
      row.append(author,", ",cite," · ",locator);
      section.append(row);
    }
    get("why").textContent=implications[key];
    const detail=document.createElement("p"), status=document.createElement("small");
    detail.textContent=note;
    const scope = {
      eight:"Priority for the sharp metric bounds remains unresolved.",
      period:"Priority is unresolved.",
      rank:"Priority for the stronger result has not been assessed.",
      area:"Priority for the plane-tiling obstruction remains unresolved.",
      banks:"Priority for this two-pentagon obstruction remains unresolved.",
      gold:"No priority claim for the hexagon adaptation.",
      junctions:"No priority claim for the four-shape adaptation.",
      sphinx:"No priority claim for this unmarked cut or its analysis."
    };
    const sources=link("#r-credit","Sources & audit ↓");
    sources.onclick=e=>{e.preventDefault();section.scrollIntoView()};
    if(key==="rank") status.append(link(repo+"lemmas/eight-length-rank.md","Read theorem"),
      link(repo+"lemmas/block-sign-variation.md","Sign argument"),
      link(repo+"reviews/block-sign-and-eight-independent.md","Review"));
    status.append(sources," ",scope[key]);
    get("origin").replaceChildren(detail,status);
  }
  function open(slug) {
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
    paint=start();paint();window.scrollTo(0,0);
  }
  return {open,paint:()=>paint()};
})();
