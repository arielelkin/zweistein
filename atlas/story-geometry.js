// Coordinates are Cartesian. Only the SVG group flips the vertical axis.
const StoryGeometry=(()=>{
  const ink="#183d35",clay="#df9f70",green="#77a99a",orange="#bf561a";
  const ordinary=Math.sqrt(3),example=41*Math.sqrt(3)/100;
  const triangle=[[0,0],[5,0],[1,3]],mid=[3,1.5];
  const clamp=x=>Math.max(0,Math.min(x,1));
  function turn(p){
    const theta=Math.PI*clamp(p/.6);
    const c=Math.cos(theta),s=p>=.6?0:Math.sin(theta);
    return triangle.map(([x,y])=>{
      const u=x-mid[0],v=y-mid[1];
      return [mid[0]+c*u-s*v,mid[1]+s*u+c*v];
    });
  }
  // Move identical cells first along AB, then along AC.
  function shift(i,j,p){
    const across=clamp(5*p-3),along=clamp(5*p-4);
    return [5*i*across+j*along,3*j*along];
  }
  function hat(b){
    const outline=hatOutline(b);
    // The straight base consists of two collinear unit steps.
    outline.splice(3,0,[outline[2][0]+1,outline[2][1]]);
    return outline;
  }
  function svg(parent,name,attrs){
    const el=document.createElementNS("http://www.w3.org/2000/svg",name);
    for(const [key,value] of Object.entries(attrs))el.setAttribute(key,value);
    parent.append(el);
    return el;
  }
  function controls(host){
    const row=document.createElement("div");
    row.className="story-demo-controls";
    host.append(row);
    return row;
  }
  function action(host,name,fn){
    const button=document.createElement("button");
    button.type="button";button.textContent=name;button.onclick=fn;
    host.append(button);return button;
  }
  function range(row,min,max,step,label){
    const input=document.createElement("input");
    input.type="range";input.min=min;input.max=max;input.step=step;
    input.setAttribute("aria-label",label);row.append(input);
    return input;
  }
  function triangles(host){
    const drawing=svg(host,"svg",{viewBox:"-7 -3.8 14 7.6",role:"img"});
    const plot=svg(drawing,"g",{transform:"scale(1 -1) translate(-3 -1.5)",stroke:ink,
      "stroke-width":.048,"stroke-linejoin":"round"});
    const lattice=svg(plot,"g",{});
    const copies=[];
    for(const j of [-2,2,-1,1,0])for(const i of [-2,2,-1,1,0]){
      if(!i&&!j)continue;
      const pair=svg(lattice,"g",{});
      svg(pair,"polygon",{points:triangle.join(" "),fill:"#f1caa9"});
      svg(pair,"polygon",{points:turn(1).join(" "),fill:"#afd3c9"});
      copies.push({i,j,pair});
    }
    const target=svg(plot,"polygon",{points:turn(1).join(" "),fill:"none","stroke-dasharray":".14 .1"});
    svg(plot,"polygon",{points:triangle.join(" "),fill:clay});
    const moving=svg(plot,"polygon",{fill:green});
    const arc=svg(plot,"path",{stroke:"#9c3d20","stroke-dasharray":".1 .09",fill:"none"});
    const dot=svg(plot,"circle",{r:.09,fill:orange,stroke:"#fffdf5"});
    const outline=svg(plot,"polygon",{points:"0,0 5,0 6,3 1,3",fill:"none","stroke-width":.085,opacity:0});
    svg(plot,"circle",{cx:3,cy:1.5,r:.115,fill:ink,stroke:"#fffdf5"});
    const row=controls(host),motion=matchMedia("(prefers-reduced-motion: reduce)");
    const play=action(row,"Play",toggle);
    const slider=range(row,0,1000,1,"Triangle turn and repeat");
    const status=document.createElement("div");
    status.className="story-demo-status";host.append(status);
    let frame=0,progress=.6,initial=true;
    function draw(p){
      progress=p;
      const pts=turn(p),done=p>=.6,angle=Math.round(180*clamp(p/.6));
      slider.value=Math.round(p*1000);
      moving.setAttribute("points",pts.join(" "));
      moving.setAttribute("fill-opacity",done?1:.75);
      outline.setAttribute("opacity",done?1:0);
      target.setAttribute("opacity",done?0:1);
      const [x,y]=pts[0];
      dot.setAttribute("cx",x);dot.setAttribute("cy",y);
      dot.setAttribute("opacity",done?0:1);
      const radius=Math.hypot(...mid);
      arc.setAttribute("d",done?"":"M0 0 A"+radius+" "+radius+" 0 0 1 "+x+" "+y);
      lattice.setAttribute("visibility",p>.6?"visible":"hidden");
      if(p>.6)for(const {pair,i,j} of copies)pair.setAttribute("transform","translate("+shift(i,j,p)+")");
      const message=!done?"Turn the green copy around the black dot ("+angle+"° of 180°).":
        p<=.6?"At 180° the two triangles make a parallelogram.":
        p<=.8?"Slide copies sideways to make a row.":"Slide the row along the sloping side to cover the plane.";
      status.textContent=message;
      drawing.setAttribute("aria-label",message);
      slider.setAttribute("aria-valuetext",message);
      play.textContent=motion.matches?"Next step":frame?"Pause":p===1?"Replay":"Play";
    }
    function stop(){
      cancelAnimationFrame(frame);frame=0;draw(progress);
    }
    function toggle(){
      if(frame){stop();return}
      if(initial){initial=false;progress=0;if(motion.matches){draw(0);return}}
      if(motion.matches){draw([0,.3,.6,.8,1].find(x=>x>progress)??0);return}
      if(progress>=1)progress=0;
      const start=performance.now()-progress*6500;
      function tick(now){
        if(!host.getClientRects().length){stop();return}
        const p=clamp((now-start)/6500);
        frame=p<1?requestAnimationFrame(tick):0;
        draw(p);
      }
      frame=requestAnimationFrame(tick);
    }
    slider.oninput=()=>{initial=false;cancelAnimationFrame(frame);frame=0;draw(slider.valueAsNumber/1000)};
    motion.addEventListener("change",stop);
    draw(progress);
  }
  function family(host){
    const drawing=svg(host,"svg",{viewBox:"-3.85 -3.18 10.7 5.55",role:"img"});
    const plot=svg(drawing,"g",{transform:"scale(1 -1)","stroke-linejoin":"round"});
    const ghost=svg(plot,"polygon",{points:hat(ordinary).join(" "),fill:"none",stroke:"#7a857d",
      "stroke-width":.037,"stroke-dasharray":".13 .09"});
    const fill=svg(plot,"polygon",{fill:"#dfeadf","fill-opacity":.8});
    const steps=hat(ordinary).map(()=>svg(plot,"line",{"stroke-width":.105}));
    const dots=steps.map(()=>svg(plot,"circle",{fill:ink,r:.069,stroke:"#fffdf5","stroke-width":.022}));
    const key=document.createElement("div");
    key.className="story-step-key";
    key.innerHTML="<span>Fixed step · 1</span><span></span>";
    host.append(key);
    const row=controls(host);
    const slider=range(row,.45,2,"any","Length of the orange step");
    const presets=controls(host);
    const choices=[["Shorter · 0.71",example],["Equal · 1",1],["Hat · √3",ordinary]]
      .map(([text,b])=>[action(presets,text,()=>draw(b)),b]);
    function draw(b){
      slider.value=b;
      const points=hat(b);
      fill.setAttribute("points",points.join(" "));
      ghost.setAttribute("opacity",b===ordinary?0:1);
      points.forEach(([x,y],i)=>{
        const [u,v]=points[(i+1)%points.length];
        const line=steps[i];
        line.setAttribute("x1",x);line.setAttribute("y1",y);
        line.setAttribute("x2",u);line.setAttribute("y2",v);
        line.setAttribute("stroke",[0,5,6,9,10,13].includes(i)?orange:ink);
        dots[i].setAttribute("cx",x);dots[i].setAttribute("cy",y);
      });
      const value=b===ordinary?"√3 ≈ 1.732":b===1?"1":b.toFixed(3);
      key.lastChild.textContent="Variable step · "+value;
      drawing.setAttribute("aria-label","Hat relative with fixed step 1 and orange step "+value+". The turns stay fixed.");
      slider.setAttribute("aria-valuetext",value);
      choices.forEach(([button,v])=>button.setAttribute("aria-pressed",v===b));
    }
    slider.oninput=()=>draw(slider.valueAsNumber);
    draw(ordinary);
  }
  function mount(figure,src){
    const build={"trajectory-triangle.svg":triangles,"trajectory-family.svg":family}[src?.split("/").pop()];
    if(!build)return;
    const host=document.createElement("div");
    host.className="story-demo";
    host.id=build===family?"story-family":"story-triangle";
    build(host);
    figure.firstElementChild.replaceWith(host);
  }
  return {mount,hat,turn,shift};
})();
