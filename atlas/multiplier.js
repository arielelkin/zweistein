// Integer lattice polygons. Keep the row parameter rational, including at negative sites.
const Multiplier = (() => {
  const rows=new Map([[0,[12n,11n]]]);
  function ratio(j) {
    if (!rows.has(j)) {
      let [n,d]=ratio(j-Math.sign(j));
      if(j>0) {
        if(2n*n>=3n*d) d*=3n;
        n*=2n;
      } else {
        if(n<2n*d) n*=3n;
        d*=2n;
      }
      while(n%2n===0n&&d%2n===0n){n/=2n;d/=2n}
      while(n%3n===0n&&d%3n===0n){n/=3n;d/=3n}
      rows.set(j,[n,d]);
    }
    return rows.get(j);
  }
  function split(i,j) {
    const [n,d]=ratio(j);
    const remainder=(BigInt(i)*n%d+d)%d;
    return Number(remainder+n<3n*d);
  }
  const kinds={"0011":0,"1100":0,"0111":1,"1101":1,"1011":2,"1110":2,"1111":3};
  function shape([a,b,c,d]) {
    const p=[[ -a,a ]];
    if(a)p.push([a,-a]);
    p.push([10-b,b],[10+c,10-c]);
    if(c)p.push([10-c,10+c]);
    p.push([d,10-d]);
    return p;
  }
  function tile(i,j) {
    const bits=[split(i,j),split(i+1,j),split(i+1,j+1),split(i,j+1)];
    return {kind:kinds[bits.join("")],polygon:shape(bits),four:!bits[0]};
  }
  const colors={
    clay:["#d99461","#e6c46e","#9887b1","#78ab9b"],
    blue:["#e1ac79","#91bfd3","#567fa6","#9fcdc2"],
    garden:["#dc9895","#efcdba","#acaa74","#88ab8c"]
  };
  function record(){
    return {id:"multiplier-junctions",special:"multiplier",name:"Multiplying rows",group:"Four shapes",
      doc:"research/searches/multiplier-junctions.md",kinds:[0,1,2,3],
      faces:["0011","0111","1011","1111"].map(s=>shape([...s].map(Number))),
      details:"The row rule specializes Kari’s Wang tile multipliers (Proposition 2). Four-way junctions have different frequencies in different rows. Short diagonals replace all other junctions. This arrangement has no translation symmetry. Using only the green hexagon in the terracotta palette gives a square repeat."};
  }
  function draw(g,w,h,zoom,pan,mode,row=null,uniform=false) {
    const unit=Math.max(w/56,h/14)*zoom;
    const x=w/2+pan[0], y=h/2+pan[1]+(row??0)*unit;
    const lo=Math.floor(-x/unit)-1,hi=Math.ceil((w-x)/unit)+1;
    g.lineWidth=Math.min(1.7,Math.max(.7,unit*.028));g.strokeStyle="#183a32";
    const all=shape([1,1,1,1]);
    for(let j=Math.floor((y-h)/unit)-1;j<=Math.ceil(y/unit)+1;j++) {
      for(let i=lo;i<=hi;i++) {
        const t=uniform?{kind:3,polygon:all}:tile(i,j);
        path(g,t.polygon.map(([a,b])=>[x+(i+a/10)*unit,y-(j+b/10)*unit]));
        g.fillStyle=colors[mode][t.kind];g.fill();g.stroke();
      }
    }
    if(row===null||uniform)return;
    g.fillStyle="#fffdf5aa";
    g.fillRect(0,0,w,h/2-unit);g.fillRect(0,h/2+unit,w,h/2-unit);
    for(let i=lo;i<=hi;i++)if(!split(i,row)){
      g.beginPath();g.arc(x+i*unit,h/2,5,0,Math.PI*2);
      g.fillStyle="#a52738";g.fill();g.strokeStyle="white";g.lineWidth=1.5;g.stroke();
    }
  }
  return {record,draw,colors,ratio,tile,split};
})();
