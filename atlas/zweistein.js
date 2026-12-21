// Map side 6→7 of the defining pentagon onto 8→7 by a −120° turn.
// Its right angle is now at 8. This copy belongs to a neighboring parent.
function outsidePentagon(model) {
  const p=model.reference;
  return model.record.faces[1].map(([x,y])=>{
    const a=x-p[6][0],b=y-p[6][1];
    return [p[8][0]+(-a+Math.sqrt(3)*b)/2,p[8][1]-(Math.sqrt(3)*a+b)/2];
  });
}
function walkthrough(canvas,controls,caption) {
  const steps=[
    ["Five pieces, two shapes","Trace the thick outline around the five convex pieces. It’s a concave relative of the Hat. The Hat and this relative can each tile the plane only in nonrepeating patterns. In this example, the cut divides a unit edge at x = 0.48 and the second step length is b ≈ 0.710."],
    ["Start anywhere","Pick any green tile. In this example its four red sides are equally long. Each orange tile has just one side of that length. The colors are guides, and you can flip or turn any tile."],
    ["The first join","Only one placement fits the angles at both 15 and 16. Flip an orange pentagon so its matching side runs exactly between those two points."],
    ["Two more joins","The angles and side lengths at 15 and 16 fix two more pentagons, one at each end of the first. Notice the square corner left open at 8."],
    ["An outside neighbor","Only a pentagon can fill that square corner. Its shorter adjoining edge runs from 8 to 9. Putting the longer edge there would leave 9 partway along it, which the angles at 9 forbid."],
    ["A T at point 14","Follow the blue tile’s edge from 8 to 7. It passes straight through 14. The green tile takes up 13/25 of that edge, leaving 12/25 for the last piece."],
    ["The fourth join","The gap at 14 needs a pentagon. Its short edge fits exactly from 14 to 7. A longer edge would put 7 partway along it, which the angles at 7 forbid. The blue tile belongs to another group. In Bayly’s December proof, this is pentagon E and point 14 is P (Figure 3)."],
    ["One Hat relative","The four red edges show how the five pieces fit together. Each pentagon has only one matching edge, so it can’t belong to two groups. The proof also shows that no pieces are left over."],
    ["Zoom out","Can you find the group of four orange pentagons around each green heptagon?"],
    ["Trace the groups","If you could slide the whole pattern onto itself, the outlines would match up too. But this relative of the Hat can never make a repeating pattern. So neither can the pieces."]
  ];
  let step=0;
  const prev=document.createElement("button"),next=document.createElement("button"),select=document.createElement("select");
  prev.textContent="←";prev.setAttribute("aria-label","Previous step");
  select.setAttribute("aria-label","Step in the argument");
  steps.forEach(([title],i)=>select.add(new Option((i+1)+" · "+title,i)));
  prev.onclick=()=>go(step-1);
  next.onclick=()=>go((step+1)%steps.length);
  select.onchange=()=>go(Number(select.value));
  controls.append(prev,select,next);
  function go(i){
    step=i;select.value=String(i);prev.disabled=!i;
    next.textContent=i===steps.length-1?"Restart":"Next →";
    caption.textContent=steps[i][1];
    canvas.setAttribute("aria-label",steps[i].join(". "));
    paint();
  }
  function paint(){
    const {g,w,h}=setup(canvas);
    if(!w||!h)return;
    const {record,reference:p,seams}=Zweistein;
    const [clay,green,ink]=schemes.clay,red="#9c2434";
    if(step>=8){
      Zweistein.draw(g,w,h,.8,[0,0],schemes.clay,step===8?"pieces":"parents");
      return;
    }
    const close=step===5||step===6;
    const [cx,cy,width,height]=close?[2.76,.46,2.52,2.76]:
      step===1?[1.5,-.27,3,2.35]:[1.5,step===4?.38:.18,4.7,step===4?3.65:3.1];
    const s=Math.min((w-16)/width,(h-12)/height);
    const xy=([x,y])=>[w/2+s*(x-cx),h/2-s*(y-cy)];
    const points=p.map(xy);
    g.lineJoin="round";
    function face(f,fill){
      path(g,f.map(xy));g.fillStyle=fill;g.fill();g.strokeStyle=ink;g.lineWidth=1.6;g.stroke();
    }
    function line(a,b,color=red,width=4){
      g.beginPath();g.moveTo(...points[a]);g.lineTo(...points[b]);g.lineWidth=width;g.strokeStyle=color;g.stroke();
    }
    function mark(i,dx,dy){
      const [x,y]=points[i];
      g.fillStyle=ink;g.beginPath();g.arc(x,y,3,0,Math.PI*2);g.fill();
      g.fillStyle="#fffdf5";g.beginPath();g.arc(x+dx,y+dy,11,0,Math.PI*2);g.fill();
      g.font="bold 13px Arial";g.textAlign="center";g.fillStyle=ink;g.fillText(i,x+dx,y+dy+4.5);
    }
    face(record.faces[4],green);
    const count=[4,0,1,3,3,3,4,4][step];
    for(const i of [3,0,2,1].slice(0,count))face(record.faces[i],clay);
    if(step>=4&&step<=6)face(outsidePentagon(Zweistein),"#a7c7ed");
    if(step!==0)for(const [a,b] of seams.slice(0,step===1?4:count))line(a,b);
    if(step===2||step===3){mark(15,-13,15);mark(16,-9,-18)}
    if(step===3||step===4){
      const [x,y]=points[8];
      g.strokeStyle=ink;g.lineWidth=2;g.beginPath();g.moveTo(x,y-11);g.lineTo(x+11,y-11);g.lineTo(x+11,y);g.stroke();
      mark(8,19,15);mark(9,16,0);
    }
    if(close){
      line(8,7,"#153f76");line(14,4);
      mark(8,-16,15);mark(14,-6,19);mark(7,16,13);
      for(const [a,b,t] of [[8,14,"13/25"],[14,7,"12/25"]]){
        const x=(points[a][0]+points[b][0])/2,y=points[8][1]-14;
        g.font="bold 13px Arial";g.textAlign="center";g.fillStyle="#143652";g.fillText(t,x,y);
      }
    }
    if(!step||step===7){
      path(g,points.slice(0,13));g.strokeStyle=ink;g.lineWidth=3;g.stroke();
    }
  }
  go(0);
  return paint;
}

// Parent outline only. The collinear steps along its base form one edge.
function hatOutline(b){
  const points=[[0,0]];
  for(const k of [-5,-2,0,2,-1,1,4,6,3,5,-4,6]){
    const length=k===0?2:k%2?b:1;
    const [u,v]=points.at(-1),angle=k*Math.PI/6;
    points.push([u+length*Math.cos(angle),v+length*Math.sin(angle)]);
  }
  return points;
}
// Theorem 2, §§2–3. The second control uses c to stay inside the open strip.
function familyGeometry(x,c){
  const root=Math.sqrt(3),b=(.5+x+c)/root;
  const points=hatOutline(b);
  points.push([points[2][0]+x,points[2][1]],[points[8][0]+1-x,points[8][1]],
    [root*b/2,-b/2],[1+x/2,b-root*x/2]);
  // The key follows P₂ and Q in their certificate order, starting at v4 and v15.
  const t=Math.atan2(root,2*c)*180/Math.PI,r=Math.sqrt(.75+c*c),s=1-x;
  const angles=[[30+t,120,90,120,180-t],[300-2*t,t,120,240-t,t,240-t,2*t]];
  return {points,b,t,angles,sides:[r,1+s,1,r,s,r,r]};
}
function familyExplorer(host){
  const panel=document.createElement("section");
  panel.className="family-explorer";
  panel.innerHTML='<h3>How far can the cut move?</h3>'+
    '<p>Point 14 is where the red segment meets the green heptagon along the outline. It divides a unit side into lengths 1 − x and x. The other step length around the parent is b. Theorem 2 covers the entire green region, excluding its boundary and the dashed line.</p>'+
    '<p class="bounds">0 &lt; x &lt; 1 &nbsp; · &nbsp; ½ + x &lt; √3 b &lt; 1 + x &nbsp; · &nbsp; b ≠ 1</p>'+
    '<canvas role="img"></canvas><div class="examples"></div>'+
    '<div class="variables"><label>Split x <input type="range" min="1" max="99"></label>'+
    '<label>Offset c <input type="range" min="1" max="49"></label></div>'+
    '<output aria-live="polite"></output>'+
    '<p>Move x to shift the red segment. The offset c measures how far the dot sits above the lower boundary, so √3 b = ½ + x + c. The angle t is the angle at point 14 inside the heptagon. The sliders sample the interior in hundredths. The proof covers all real values in the region.</p>'+
    '<p><strong>Try Bayly’s December example.</strong> In Figure 3 of his December 2026 proof, Bayly uses the same outside pentagon that appears in blue in step 6 above. In his original units, point 8 is 2 units from point 14. The pentagon’s sides at 8 have lengths 3 and 4, so either reaches past 14. The remaining corners there must add up to 180°. Bayly’s edge test then fixes the fourth pentagon. Elsewhere in the green region the side of length b can end before point 14, so we first use the angles at the far ends to determine which way the neighbor faces.</p>'+
    '<p>Even when lengths coincide, the four joins can be identified by their positions. Eight values of t allow extra corner sums, at 66°, 67.5°, 70°, 72°, 75°, 80°, 82.5° and 84°. At 75° two pairs of corner angles become equal, so the proof checks the possible exchanges separately. All eight cases still force the same grouping.</p>';
  host.append(panel);
  const cview=panel.querySelector("canvas"),out=panel.querySelector("output");
  const [cut,offset]=panel.querySelectorAll("input");
  const presets=[["Walkthrough",12/25,1/4],["Bayly · October",208/299,(240*Math.sqrt(3)-357.5)/299],
    ["Bayly · December",1/2,3*Math.sqrt(3)/4-1,"december"],["75° case",12/25,Math.sqrt(3)-1.5],["80° case",12/25,Math.sqrt(3)/(2*Math.tan(80*Math.PI/180))],["Above b = 1",.9,.45]];
  let x,c;
  const buttons=presets.map(([name,u,v,id])=>{
    const button=document.createElement("button");
    button.textContent=name;
    if(id)button.dataset.preset=id;
    button.onclick=()=>{x=u;c=v;cut.value=100*x;offset.value=100*c;paint()};
    panel.querySelector(".examples").append(button);
    return button;
  });
  cut.oninput=()=>{x=cut.value/100;paint()};
  offset.oninput=()=>{c=offset.value/100;paint()};
  function paint(){
    const {g,w,h}=setup(cview);
    const {points,b,t}=familyGeometry(x,c);
    const fixed=presets.findIndex(([,a,d])=>a===x&&d===c);
    buttons.forEach((v,i)=>v.setAttribute("aria-pressed",i===fixed));
    const text="x ≈ "+x.toFixed(4)+"   ·   c ≈ "+c.toFixed(4)+"   ·   b ≈ "+b.toFixed(5)+"   ·   t ≈ "+t.toFixed(2)+"°";
    out.textContent=text;
    cut.setAttribute("aria-valuetext",x.toFixed(5));
    offset.setAttribute("aria-valuetext",c.toFixed(5));
    cview.setAttribute("aria-label","Parameter point and corresponding five-piece parent. "+text);
    const stacked=w<480,H=stacked?h/2:h,W=stacked?w:w*.44;
    const ink="#20493d",red="#a32634";
    const xy=([u,v])=>[45+(W-66)*u,H-32-(H-56)*(v-.4)/1.7];
    function segment(a,d,color,width=1){
      g.beginPath();g.moveTo(...a);g.lineTo(...d);g.strokeStyle=color;g.lineWidth=width;g.stroke();
    }
    function label(str,p,dx,dy){
      g.fillStyle=ink;g.font="13px Arial";g.textAlign="center";g.fillText(str,p[0]+dx,p[1]+dy);
    }
    path(g,[[0,.5],[1,1.5],[1,2],[0,1]].map(xy));
    g.fillStyle="#a9d2be";g.fill();
    g.setLineDash([5,4]);segment(xy([0,Math.sqrt(3)]),xy([1,Math.sqrt(3)]),ink,1.5);g.setLineDash([]);
    label("b = 1",xy([.23,Math.sqrt(3)]),0,-7);
    segment(xy([0,.4]),xy([0,2.1]),ink);segment(xy([0,.4]),xy([1,.4]),ink);
    for(const v of [.5,1,1.5,2])label(v,xy([0,v]),-15,4);
    for(const u of [0,.5,1])label(u,xy([u,.4]),0,16);
    label("√3 b",xy([0,2.1]),0,-8);label("x",xy([1,.4]),13,3);
    g.beginPath();g.arc(...xy([x,b*Math.sqrt(3)]),6,0,2*Math.PI);
    g.fillStyle=red;g.fill();g.strokeStyle="white";g.lineWidth=1.5;g.stroke();
    const [xmin,ymin,xmax,ymax]=[0,1,0,1].map((k,i)=>(i<2?Math.min:Math.max)(...points.map(p=>p[k])));
    const s=Math.min(((stacked?w:w-W)-32)/(xmax-xmin),(H-32)/(ymax-ymin));
    const v=points.map(([u,z])=>[(stacked?w/2:(w+W)/2)+s*(u-(xmin+xmax)/2),
      h-H/2-s*(z-(ymin+ymax)/2)]);
    Zweistein.pieces.forEach((f,i)=>{
      path(g,f.map(j=>v[j]));
      g.fillStyle=schemes.clay[i===4?1:0];g.fill();g.strokeStyle=ink;g.lineWidth=1.4;g.stroke();
    });
    segment(v[14],v[7],red,4);
  }
  buttons[0].click();
  return paint;
}
