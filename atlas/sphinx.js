// Integer triangular lattice. The central child is fixed as the parent grows.
const Sphinx = (() => {
  const shape = [[0,0],[3,0],[2,1],[1,1],[0,2]];
  const pieces = [[[0,0],[3,0],[2,1],[0,1]], [[0,1],[1,1],[0,2]]];
  const rule = [[[1,2],[3,0]],[[0,4],[0,4]],[[1,5],[1,2]],[[1,2],[6,0]]];
  const xy = ([x,y]) => [x+y/2,y*Math.sqrt(3)/2];
  function pose([x,y], mirror, turns, [a,b], side) {
    if (mirror) [x,y] = [y,x];
    for (let i=0; i<turns; ++i) [x,y] = [-y,x+y];
    return [a+side*x,b+side*y];
  }
  function visit(order, split, visible, paint) {
    let origin = [0,0];
    for (let i=0; i<order; ++i) origin = pose(origin,0,2,[4,0],2);
    function walk(m,k,t,s) {
      const place = p => pose(p,m,k,t,s);
      if (!visible(t,s)) return;
      if (s === 1) {
        (split ? pieces : [shape]).forEach((face,i) => paint(face.map(place),i,m));
        return;
      }
      for (const [[f,r],p] of rule)
        walk(m^f,(k+(m ? -r : r)+6)%6,pose(p,m,k,t,s/2),s/2);
    }
    walk(0,2*order%6,origin,2**order);
  }
  function record(split) {
    return {special:"sphinx", split, group:"Sphinx substitution",
      id:split ? "sphinx-triangle-trapezoid-plane" : "sphinx-substitution-plane",
      name:split ? "Sphinx · triangle and trapezoid" : "Sphinx · uncut source",
      doc:"research/lemmas/sphinx-triangle-trapezoid-plane.md",
      details:split ? "Each trapezoid and its triangular cap recover one Sphinx. The hierarchy prevents a repeat in this arrangement. Each convex piece also tiles periodically on its own." :
        "Four smaller Sphinxes fill a doubled copy of this nonconvex pentagon. Any period would have to halve indefinitely on the triangular lattice.",
      faces:(split ? pieces : [shape]).map(f=>f.map(xy)), kinds:split ? [0,1] : [0]};
  }
  function draw(g,w,h,split,zoom,pan,mode) {
    const s = Math.min(w/12,h/8)*zoom, a=w/2+pan[0], b=h/2+pan[1];
    // The fixed point (4/7,8/7) has a disk of radius 1/10 inside the top triangle.
    const order = Math.ceil(Math.log2(10*(3+Math.hypot(w+Math.abs(a),h+Math.abs(b))/s)));
    const pixel = p => {const [x,y]=xy(p); return [a+s*x,b-s*y]};
    const visible = (t,size) => {
      const [x,y]=pixel(t), radius=3*s*size+2;
      return x>=-radius && y>=-radius && x<=w+radius && y<=h+radius;
    };
    const colors=schemes[mode] || schemes.clay;
    g.lineJoin="round"; g.lineWidth=1.15; g.strokeStyle=colors[2];
    visit(order,split,visible,(face,i)=>{
      path(g,face.map(pixel)); g.fillStyle=colors[i]; g.fill(); g.stroke();
    });
  }
  return {visit,record,draw};
})();
