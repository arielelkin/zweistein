// Vertex order in obtuse-minimum-4 (unrestricted-obtuse-motifs, drawing 0).
// The two mates are half turns about the midpoint of P's second edge.
const ResultGeometry = (() => {
  const sub=([x,y],[a,b])=>[x-a,y-b];
  const add=([x,y],[a,b])=>[x+a,y+b];
  const det=([x,y],[a,b])=>x*b-y*a;
  const area=f=>f.reduce((sum,p,i)=>sum+det(p,f[(i+1)%f.length]),0)/2;
  function change(cell,t,formal) {
    const [p,,h]=cell.faces, center2=add(p[1],p[2]);
    // Signed-area mode shortens the three H-only sides at 210°, 315°, 60°
    // by t, 2 sin(15°) t, t. Their increments add to zero.
    // Rank mode adds three exactly closing changes, with t in thousandths.
    // See research/lemmas/length-rank-demonstration.md for the independence check.
    const d=t*Math.sqrt(5)/2,k=t*Math.sqrt(7)/10,e=t*Math.sqrt(11)/10;
    const r=Math.sqrt(3);
    const q=h.map(([x,y],i)=>{
      if(!i)return [x,y];
      if(formal){
        if(i>4)return [x,y];
        return i<3?[x+t*r/2,y+t/2]:[x+t/2,y+t*r/2];
      }
      const first=r*d+k+e;
      if(i<3)return [x-r*first/2,y-first/2];
      if(i===3)return [x-r*first/2+(r-1)*k/2,y-first/2-(r-1)*k/2];
      if(i===4)return [x-1.5*d-k/2,y-r*(d+k)/2];
      return [x-d,y];
    });
    const rotate=f=>f.map(z=>sub(center2,z));
    const basis=formal?[sub(add(q[2],q[3]),center2),sub(q[3],p[4])]:cell.basis;
    return {faces:[p,rotate(p),q,rotate(q)],basis};
  }
  return {change,area,det,add};
})();
