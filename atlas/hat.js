// Integer triangular coordinates until the final Cartesian projection.
function hatWindow({points,pieces,poses},heptagon=false) {
  const span=heptagon?10:22;
  const seams=heptagon?[[15,16],[15,13],[16,8],[14,4]]:[[0,14],[16,5],[16,9],[16,15]];
  function place([x,y,k,m]) {
    return points.map(([u,v])=>{
      if(heptagon){
        if(m)v=-v;
        for(let j=0;j<k;j++)[u,v]=[(u-3*v)/2,(u+v)/2];
        return [(u+x)/200,(v+y)*Math.sqrt(3)/200];
      }
      if(m)[u,v]=[u+v,-v];
      for(let j=0;j<k;j++)[u,v]=[-v,u+v];
      return [u+x+(v+y)/2,(v+y)*Math.sqrt(3)/2];
    });
  }
  const hats=poses.map(place),reference=place([0,0,0,0]);
  const center=[0,1].map(i=>hats.reduce((s,p)=>s+p[14][i],0)/hats.length);
  const record=heptagon?{
    id:"switch-heptagon",name:"Zweistein · Four pentagons and a heptagon",special:"hat",
    doc:"research/lemmas/switch-heptagon.md",kinds:[0,0,0,0,1],
    faces:pieces.map(piece=>piece.map(j=>reference[j])),
    details:"Fixed pair independently checked. This finite window shows 1,156 Hat relatives. Choose Group seams to highlight the four joins around each heptagon. Switch to Hat outlines to trace the recovered parents."
  }:{
    id:"switch-hat",name:"The five-piece Hat",special:"hat",
    doc:"research/lemmas/switch-hat.md",kinds:[0,0,1,1,1],
    faces:pieces.map(piece=>piece.map(j=>reference[j])),
    details:"A finite window of 1,156 Hats, including 147 reflected copies. Choose Group seams to see each pentagon pair and hexagon triple in red. Hat outlines show the original grouping. The proof uses the infinite parent tiling. The hexagons can also repeat alone."
  };
  // Include vertices throughout the window so that the camera can cross
  // a parent boundary smoothly even when one Hat fills the screen.
  const anchors=hats.flat();
  function limit(w,h,zoom,pan){
    // Keep a point of the finite patch in view even after a long drag.
    const s=Math.min(w,h)*zoom/span;
    let best=Infinity,offset=pan;
    const radius=.45*Math.min(w,h);
    for(const [x,y] of anchors){
      const dx=pan[0]+s*(x-center[0]),dy=pan[1]-s*(y-center[1]);
      const d=Math.hypot(dx,dy);
      if(d<=radius)return pan;
      if(d<best){
        best=d;
        const f=1-radius/d;
        offset=[pan[0]-dx*f,pan[1]-dy*f];
      }
    }
    return offset;
  }
  function draw(g,w,h,zoom,pan,palette,layer,solo=false) {
    const [cx,cy]=solo?[3,Math.sqrt(3)/4]:center;
    const s=solo?Math.min(w/10.5,h/7):Math.min(w,h)*zoom/span;
    const x=w/2+pan[0]-cx*s,y=h/2+pan[1]+cy*s;
    const ink=palette[2];
    g.lineJoin="round";
    for(const p of solo?[reference]:hats){
      if(Math.abs(x+p[14][0]*s-w/2)>w/2+9*s||Math.abs(y-p[14][1]*s-h/2)>h/2+9*s)continue;
      const v=p.map(([a,b])=>[x+a*s,y-b*s]);
      g.strokeStyle=ink;g.lineWidth=Math.min(1.6,s*.075);
      pieces.forEach((face,i)=>{
        path(g,face.map(j=>v[j]));
        g.fillStyle=palette[record.kinds[i]];g.fill();g.stroke();
      });
      if(layer==="groups"){
        g.strokeStyle="#ab2335";g.lineWidth=Math.min(5,s*.23);
        for(const [a,b] of seams){
          g.beginPath();g.moveTo(...v[a]);g.lineTo(...v[b]);g.stroke();
        }
      }
      if(layer==="parents"){
        path(g,v.slice(0,heptagon?13:14));g.lineWidth=Math.min(5,s*.25);
        g.strokeStyle="#fffdf5";g.stroke();
        g.strokeStyle=ink;g.lineWidth=Math.min(1.5,s*.075);g.stroke();
      }
    }
  }
  return {record,hats,draw,limit,reference,seams,pieces};
}
