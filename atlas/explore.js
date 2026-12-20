// The mathematical generator returns parent isometries, never a bitmap or a
// repeating cell. Screen-space coordinates are relative to the camera.
// Only explicit mode selections widen the view. A saved link, a change
// of geometry or palette, and a view already farther out keep their zoom.
function explorerModeZoom(mode,zoom,unit){
  const ceiling={metatile:.32,supertile:.13,strips:7/unit}[mode];
  return ceiling===undefined?zoom:Math.min(zoom,ceiling);
}
const Explorer=(()=>{
  const root=$("explore"),get=id=>$("e-"+id),canvas=get("plane"),panel=get("settings");
  const homeTitle=document.title;
  const sliders=["x","c"],layers=["seams","parents","corners"];
  const inspectionScale=28;
  const ink="#183d35",alert="#ae2e24",ivory="#fffdf5";
  let mode="shape",palette="original";
  const values={},pointers=new Map();
  let patch,raf=0,timer,cache,zoom=1,cx=0,cy=0;
  let previousTap,anchor,previousFrame,selected,locate=false,returnView;
  const limit=(v,min,max)=>Math.max(min,Math.min(max,v));
  const unit=()=>limit(Math.min(canvas.clientWidth,canvas.clientHeight)/8,52,150);
  const minimum=()=>Math.max(4,Math.sqrt(canvas.clientWidth*canvas.clientHeight/130000))/unit();
  const modes=HatColors.modes.map(item=>{
    const button=document.createElement("button");
    button.textContent=item.id==="shape"?"Congruence":item.name;
    button.onclick=()=>{
      mode=item.id;
      const target=explorerModeZoom(mode,zoom,unit());
      if(target<zoom)move(target/zoom);
      update();
      // Keep the explanation and its swatches together on short displays.
      get("key").scrollIntoView({block:"nearest"});
    };
    panel.querySelector(".e-colors").append(button);
    return {item,button};
  });
  const palettes=HatColors.palettes.map(item=>{
    const button=document.createElement("button");
    button.setAttribute("aria-label",item.name);
    button.title=item.name;
    for(const color of item.swatches){
      const swatch=document.createElement("i");
      swatch.style.background=color;
      button.append(swatch);
    }
    button.onclick=()=>{palette=item.id;update()};
    get("palettes").append(button);
    return {item,button};
  });
  function legend(){
    palettes.forEach(({item,button})=>button.setAttribute("aria-pressed",item.id===palette));
    modes.forEach(({item,button})=>button.setAttribute("aria-pressed",item.id===mode));
    const legend=HatColors.legend(mode,palette);
    const {description}=modes.find(({item})=>item.id===mode).item;
    get("description").textContent=description;
    get("key").replaceChildren(...legend.map(([text,color])=>{
      const row=document.createElement("span"),chip=document.createElement("i");
      chip.style.background=color;
      row.append(chip,text);return row;
    }));
  }
  // Four heptagon corners can approach 180° (types C, E twice, F). Use
  // the theorem's vertex indices even after reflecting the parent.
  function nearlyStraight(angles){
    return new Set(Zweistein.pieces[4].filter((_,j)=>angles[1][j]>=170));
  }
  // Label the schematic in Q's cyclic order, starting at v15.
  // Compute every measurement from the live pair, never the schematic.
  const markers=Array.from(get("inspect").querySelector("polygon").points,({x,y},i)=>{
    const ns="http://www.w3.org/2000/svg";
    const g=document.createElementNS(ns,"g"),circle=document.createElementNS(ns,"circle"),text=document.createElementNS(ns,"text");
    g.setAttribute("transform","translate("+x+" "+y+")");
    circle.setAttribute("r",11);
    text.setAttribute("y",4);text.textContent=i+1;
    g.append(circle,text);
    get("indices").append(g);
    const row=get("measures").insertRow(),heading=document.createElement("th");
    heading.scope="row";heading.textContent=i+1;row.append(heading);
    const angle=row.insertCell();
    row.insertCell().textContent=(i+1)+"–"+((i+1)%7+1);
    return {g,row,angle,length:row.insertCell()};
  });
  const angleLists=Array.from(get("angles").children,(list,i)=>
    Array.from({length:i?7:5},(_,j)=>{
      const row=document.createElement("li"),label=document.createElement("span");
      label.textContent="θ"+String.fromCharCode(0x2081+j);
      row.append(label,document.createTextNode(""));
      list.append(row);
      return row;
    }));
  function measurements(angles,sides){
    angles.forEach((list,k)=>list.forEach((value,i)=>{
      const row=angleLists[k][i];
      row.lastChild.data=value.toFixed(2)+"°";
      row.classList.toggle("e-flat",value>=170);
    }));
    if(!get("inspect").open)return;
    markers.forEach(({g,row,angle,length},i)=>{
      for(const el of [g,row])el.classList.toggle("e-flat",angles[1][i]>=170);
      angle.textContent=angles[1][i].toFixed(2)+"°";
      length.textContent=sides[i].toFixed(4);
    });
  }
  function shapeKey(){
    if(!panel.open||root.hidden)return;
    const {g,w,h}=setup(get("shapes"));
    if(!w||!h)return;
    const {points,angles,sides}=familyGeometry(values.x/100,values.c/100);
    const near=nearlyStraight(angles);
    const faces=[1,4].map(i=>{
      const ids=Zweistein.pieces[i];
      const bounds=[0,1].map(k=>{
        const coords=ids.map(j=>points[j][k]),lo=Math.min(...coords),hi=Math.max(...coords);
        return {mid:(lo+hi)/2,span:hi-lo};
      });
      return {ids,bounds};
    });
    const scale=Math.min(...faces.flatMap(({bounds:[x,y]})=>[(w/2-14)/x.span,(h-30)/y.span]));
    const colors=HatColors.colors("shape",0,0,0,0,palette,0);
    faces.forEach(({ids,bounds:[x,y]},i)=>{
      const cx=w*(.25+.5*i);
      const pts=ids.map(j=>[cx+(points[j][0]-x.mid)*scale,(h-18)/2-(points[j][1]-y.mid)*scale]);
      path(g,pts);
      g.fillStyle=mode==="shape"?colors[i?4:1]:"#d5dfd7";g.fill();
      g.lineWidth=1.6;g.strokeStyle=ink;g.stroke();
      if(get("corners").checked||get("inspect").open)pts.forEach(([a,b],n)=>{
        const hot=i===1&&near.has(ids[n]);
        g.beginPath();g.arc(a,b,hot?3.7:2.7,0,2*Math.PI);
        g.fillStyle=hot?ivory:ink;g.fill();
        g.strokeStyle=hot?alert:ivory;g.lineWidth=hot?2:1;g.stroke();
      });
      g.font="12px Arial";g.fillStyle=ink;g.textAlign="center";
      g.fillText(i?"Heptagon · 7":"Pentagon · 5",cx,h-6);
    });
    measurements(angles,sides);
  }
  function update(keepCenter=false){
    const oldX=values.x,oldC=values.c;
    for(const id of sliders){
      const input=get(id),v=values[id]=Number(input.value);
      const text=(v/100).toFixed(2);
      input.nextElementSibling.textContent=text;
      input.setAttribute("aria-valuetext",text);
    }
    const x=values.x/100,c=values.c/100;
    if(keepCenter&&(values.x!==oldX||values.c!==oldC)){
      // Always reproject the last camera placement to avoid accumulating
      // rounding errors as the two sliders move back and forth.
      returnView=null;
      anchor??=[cx,cy,oldX/100,oldC/100];
      [cx,cy]=patch.reframe(...anchor,x,c);
    }
    const {b,t}=familyGeometry(x,c);
    get("size").textContent="Side b ≈ "+b.toFixed(5)+"   ·   Angle t ≈ "+t.toFixed(2)+"°";
    if(!keepCenter)legend();
    shapeKey();
    schedule();
  }
  function defaults(){
    for(const id of sliders)get(id).value=get(id).defaultValue;
    for(const id of layers)get(id).checked=get(id).defaultChecked;
    mode="shape";palette="original";get("inspect").open=false;legend();update(true);
  }
  function save(){
    if(root.hidden||!location.hash.startsWith("#explore"))return;
    // Finish a rapid pan with a fresh antialiased render of the whole view.
    if(previousFrame?.shifted&&!raf){
      previousFrame=null;
      raf=requestAnimationFrame(render);
    }
    const q=new URLSearchParams("explore");
    for(const id of sliders)if(get(id).value!==get(id).defaultValue)q.set(id,get(id).value);
    if(panel.open&&get("inspect").open)q.set("inspect","1");
    if(palette!=="original")q.set("palette",palette);
    if(mode!=="shape")q.set("mode",mode);
    for(const id of layers)if(get(id).checked!==get(id).defaultChecked)q.set(id,get(id).checked?"1":"0");
    const [u,v,z]=returnView??[cx,cy,zoom];
    if(u||v)q.set("center",[u,v].join(","));
    if(z!==1)q.set("zoom",z);
    const hash="#"+q.toString().replace("explore=","explore");
    if(hash!==location.hash)history.replaceState(null,"",hash);
  }
  function open(q){
    document.title="Tiling explorer · The Zweistein Project";
    if(!patch){
      patch=InfiniteHat.create();
      panel.open=matchMedia("(min-width: 880px) and (min-height: 640px)").matches;
    }
    selected=returnView=null;
    locate=get("inspect").open=q.get("inspect")==="1";
    if(get("inspect").open)panel.open=true;
    for(const id of sliders)get(id).value=q.get(id)??get(id).defaultValue;
    for(const id of layers)get(id).checked=q.has(id)?q.get(id)==="1":get(id).defaultChecked||q.get("layer")===id;
    palette=palettes.some(({item})=>item.id===q.get("palette"))?q.get("palette"):"original";
    mode=modes.some(({item})=>item.id===q.get("mode"))?q.get("mode"):"shape";
    anchor=null;
    const coords=(q.get("center")||"").split(",").map(Number);
    // Reject malformed URL coordinates outside floating-point unit precision.
    [cx,cy]=coords.length===2&&coords.every(n=>Math.abs(n)<=2**40)?coords:[0,0];
    zoom=limit(Number(q.get("zoom"))||1,minimum(),16);
    update();
    // A direct #explore fragment can reset focus after scripts have run.
    // Wait for that navigation and leave any controls the user picked alone.
    function focusPlane(){
      if(!root.hidden&&[document.body,root].includes(document.activeElement))
        canvas.focus({preventScroll:true});
    }
    requestAnimationFrame(focusPlane);
    if(document.readyState!=="complete")
      window.addEventListener("load",()=>requestAnimationFrame(focusPlane),{once:true});
  }
  function close(){
    clearTimeout(timer);previousFrame=null;
    cancelAnimationFrame(raf);raf=0;cache=null;pointers.clear();
    document.title=homeTitle;
    if(document.fullscreenElement===root)document.exitFullscreen();
  }
  function schedule(){
    if(root.hidden)return;
    if(!raf)raf=requestAnimationFrame(render);
    clearTimeout(timer);timer=setTimeout(save,180);
  }

  function poses(dx,dy,x,c){
    const strips=mode==="strips";
    if(!cache||cache.strips!==strips||cache.x!==x||cache.c!==c||dx<cache.dx*.4||dy<cache.dy*.4||
       Math.abs(cx-cache.cx)+dx>cache.dx||Math.abs(cy-cache.cy)+dy>cache.dy){
      const a=dx*1.12,b=dy*1.12;
      const list=patch.query(cx-a,cy-b,cx+a,cy+b,x,c,true,strips);
      cache={cx,cy,dx:a,dy:b,x,c,list,strips};
    }
    return cache.list;
  }
  // Label the true vertices of one complete heptagon. Its outward angle
  // bisectors separate the labels even when side 5–6 nearly vanishes.
  function showExample(g,r,s,w,h,visible,near){
    const sheet=panel.getBoundingClientRect();
    const mobile=matchMedia("(max-width:640px)").matches;
    const right=mobile?w:sheet.left,bottom=mobile?sheet.top:h;
    const obstacles=[root.querySelector(".e-home"),root.querySelector(".e-dock")].map(el=>el.getBoundingClientRect());
    const margin=44;
    let best,distance=Infinity,nearest,closest=Infinity;
    for(const [shape,px,py,u,v] of visible){
      const pts=shape.face.map(([a,b])=>[a*s+px/r,b*s+py/r]);
      if(locate){
        const xs=pts.map(p=>p[0]),ys=pts.map(p=>p[1]);
        const x=(Math.min(...xs)+Math.max(...xs))/2,y=(Math.min(...ys)+Math.max(...ys))/2;
        const d=Math.hypot(x-right/2,y-bottom/2);
        if(d<closest){
          closest=d;
          nearest={x,y,u,v,width:Math.max(...xs)-Math.min(...xs),height:Math.max(...ys)-Math.min(...ys)};
        }
      }
      if(pts.some(([x,y])=>x<margin||x>right-margin||y<margin||y>bottom-margin||
        obstacles.some(box=>x>box.left-margin&&x<box.right+margin&&y>box.top-margin&&y<box.bottom+margin)))continue;
      const x=pts.reduce((a,p)=>a+p[0],0)/7,y=pts.reduce((a,p)=>a+p[1],0)/7;
      const d=selected&&selected[0]===u&&selected[1]===v?-1:Math.hypot(x-right/2,y-bottom/2);
      if(d<distance){distance=d;best={pts,u,v}}
    }
    // A one-time fit on explicit inspection. Never chase slider or pan events.
    if(!best&&nearest&&locate){
      const {x,y,u,v,width,height}=nearest;
      const top=obstacles[0].bottom,low=Math.min(bottom,obstacles[1].top);
      const f=Math.min(1,(right-2*margin-4)/width,(low-top-2*margin-4)/height);
      if(f*s>=inspectionScale){
        returnView??=[cx,cy,zoom];
        cx+=(x-w/2)/s+(w-right)/(2*s*f);
        cy-=(y-h/2)/s+(h-low-top)/(2*s*f);
        zoom*=f;anchor=null;selected=[u,v];
        schedule();
        return;
      }
    }
    if(!best){selected=null;return}
    const {pts,u,v}=best;
    selected=[u,v];
    g.save();
    g.setTransform(r,0,0,r,0,0);
    path(g,pts);
    g.strokeStyle=ivory;g.lineWidth=7;g.stroke();
    g.strokeStyle=ink;g.lineWidth=3;g.stroke();
    g.fillStyle="#fffdf533";g.fill();
    g.font="bold 13px Arial";g.textAlign="center";g.textBaseline="middle";
    pts.forEach(([x,y],i)=>{
      const unit=([a,b])=>{const n=Math.hypot(x-a,y-b);return [(x-a)/n,(y-b)/n]};
      const [a,b]=unit(pts[(i+6)%7]),[c,d]=unit(pts[(i+1)%7]);
      const k=29/Math.hypot(a+c,b+d),tx=x+(a+c)*k,ty=y+(b+d)*k;
      const color=near.has(Zweistein.pieces[4][i])?alert:ink;
      g.beginPath();g.moveTo(x,y);g.lineTo(tx,ty);
      g.strokeStyle=ivory;g.lineWidth=3.5;g.stroke();
      g.strokeStyle=color;g.lineWidth=1.6;g.stroke();
      g.beginPath();g.arc(tx,ty,11,0,2*Math.PI);
      g.fillStyle=color;g.fill();g.strokeStyle=ivory;g.lineWidth=2;g.stroke();
      g.fillStyle=ivory;g.fillText(i+1,tx,ty+.5);
    });
    g.restore();
  }
  function render(){
    raf=0;
    if(root.hidden)return;
    const w=canvas.clientWidth,h=canvas.clientHeight;
    if(!w||!h)return;
    zoom=limit(zoom,minimum(),16);
    const s=unit()*zoom,dx=w/(2*s),dy=h/(2*s),x=values.x/100,c=values.c/100;
    const {points,angles}=familyGeometry(x,c);
    const [seams,parents,corners]=layers.map(id=>get(id).checked);
    const showCorners=corners&&s>=14;
    get("corner-hint").hidden=!corners||showCorners;
    const line=1.65*Math.min(1,s/30);
    const near=nearlyStraight(angles);
    const shapes=Array.from({length:12},(_,i)=>{
      const angle=(i%6)*Math.PI/3,a=Math.cos(angle),b=Math.sin(angle),sign=i<6?1:-1;
      const v=points.map(([u,t])=>[u*a-sign*t*b,-u*b-sign*t*a]);
      const parent=new Path2D(),joins=new Path2D(),details=new Path2D();
      v.slice(0,13).forEach(p=>parent.lineTo(...p));parent.closePath();
      const parts=Zweistein.pieces.map(ids=>{
        const poly=new Path2D();
        ids.forEach(j=>poly.lineTo(...v[j]));poly.closePath();return poly;
      });
      for(const [j,k] of Zweistein.seams){joins.moveTo(...v[j]);joins.lineTo(...v[k])}
      details.addPath(joins);
      for(const [j,k] of [[0,15],[11,16]]){details.moveTo(...v[j]);details.lineTo(...v[k])}
      const dots=new Path2D(),rings=new Path2D();
      if(showCorners)v.forEach(([u,y],j)=>{
        const hot=near.has(j),radius=Math.min(hot?4.5:2.25,s*(hot ? .095 : .055))/s;
        const path=hot?rings:dots;
        path.moveTo(u+radius,y);path.arc(u,y,radius,0,2*Math.PI);
      });
      return {parent,parts,joins,details,dots,rings,face:Zweistein.pieces[4].map(j=>v[j]),paints:[]};
    });
    let list;
    try{
      list=poses(dx,dy,x,c);
      get("message").hidden=true;
    }catch(error){
      get("message").hidden=false;
      get("message").textContent="Unable to draw this view. Reset the view to return to the center.";
      console.error(error);
      return;
    }
    // When thousands of parents are visible, reuse the exact pixel overlap
    // of two equal-scale views. Rasterize only the newly exposed strips.
    const r=Math.min(devicePixelRatio||1,2),W=canvas.width,H=canvas.height;
    const inspecting=panel.open&&get("inspect").open&&s>=inspectionScale;
    const style=[w,h,r,s,inspecting,seams,parents,corners,mode,palette,x,c].join("/");
    const shiftX=previousFrame?(previousFrame.cx-cx)*s*r:0;
    const shiftY=previousFrame?(cy-previousFrame.cy)*s*r:0;
    const ix=Math.round(shiftX),iy=Math.round(shiftY);
    const reuse=!inspecting&&list.length>1500&&style===previousFrame?.style&&
      Math.abs(ix-shiftX)<1e-6&&Math.abs(iy-shiftY)<1e-6&&Math.abs(ix)<W&&Math.abs(iy)<H;
    previousFrame={cx,cy,style,shifted:reuse};
    const g=canvas.getContext("2d");
    if(reuse){
      if(!ix&&!iy)return;
      g.resetTransform();
      g.globalCompositeOperation="copy";
      g.drawImage(canvas,ix,iy);
      g.globalCompositeOperation="source-over";
      g.save();g.beginPath();
      g.rect(ix<0?W+ix:0,0,Math.abs(ix),H);
      g.rect(0,iy<0?H+iy:0,W,Math.abs(iy));
      g.clip();
      g.clearRect(0,0,W,H);
    }else setup(canvas);
    g.lineJoin="round";
    const visible=[];
    for(const [u,v,k,m,base,supertype,stripIndex] of list){
      if(Math.abs(u-cx)>dx+6||Math.abs(v-cy)>dy+6)continue;
      const shape=shapes[k+6*m],px=r*(w/2+(u-cx)*s),py=r*(h/2-(v-cy)*s);
      if(reuse){
        const pad=5*s*r+8;
        if(px>Math.max(0,ix)+pad&&px<W+Math.min(0,ix)-pad&&
           py>Math.max(0,iy)+pad&&py<H+Math.min(0,iy)-pad)continue;
      }
      g.setTransform(r*s,0,0,r*s,px,py);
      // Each orientation and pair of ancestor types uses the same five
      // fills. Painting the common color first avoids hairline gaps.
      const id=mode==="strips"?stripIndex:4*base+supertype;
      const colors=shape.paints[id]??=HatColors.colors(mode,k,m,base,supertype,palette,stripIndex);
      g.fillStyle=g.strokeStyle=colors[0];
      g.lineWidth=1/(r*s);g.stroke(shape.parent);g.fill(shape.parent);
      for(let j=1;j<5;j++)if(colors[j]!==colors[0]){
        g.fillStyle=colors[j];g.fill(shape.parts[j]);
      }
      visible.push([shape,px,py,u,v]);
    }
    // Draw boundaries after all fills so a later neighbor cannot cover a join.
    for(const [shape,px,py] of visible){
      g.setTransform(r*s,0,0,r*s,px,py);
      g.strokeStyle=ink;g.lineWidth=line/s;g.stroke(shape.details);
      if(parents){
        g.strokeStyle=ivory;g.lineWidth=(line+Math.min(4,s*.1))/s;g.stroke(shape.parent);
        g.strokeStyle=ink;g.lineWidth=Math.max(.6,line*.75)/s;
      }
      g.stroke(shape.parent);
      if(seams){
        g.strokeStyle="#af1736";g.lineWidth=(line+Math.min(2.5,s*.06))/s;g.stroke(shape.joins);
      }
    }
    // Draw dots last. A neighboring parent may have a straight edge at
    // this corner, so its outline must not overwrite the marker.
    if(showCorners)for(const [shape,px,py] of visible){
      g.setTransform(r*s,0,0,r*s,px,py);
      g.strokeStyle=ivory;g.lineWidth=Math.min(1,s*.026)/s;g.stroke(shape.dots);
      g.fillStyle=ink;g.fill(shape.dots);
    }
    if(showCorners&&near.size)for(const [shape,px,py] of visible){
      g.setTransform(r*s,0,0,r*s,px,py);
      g.fillStyle=ivory;g.fill(shape.rings);
      g.lineWidth=Math.min(2.3,s*.045)/s;g.strokeStyle=alert;g.stroke(shape.rings);
    }
    if(reuse)g.restore();
    if(inspecting)showExample(g,r,s,w,h,visible,near);
    locate=false;
    get("zoom").textContent=Math.round(zoom*100)+"%";
    get("out").disabled=zoom<=minimum();
    get("in").disabled=zoom>=16;
  }

  function move(factor=1,from=[0,0],to=from){
    anchor=returnView=null;
    const scale=unit();
    const next=limit(zoom*factor,minimum(),16);
    cx+=(from[0]/zoom-to[0]/next)/scale;
    cy-=(from[1]/zoom-to[1]/next)/scale;
    zoom=next;schedule();
  }
  function reset(){anchor=returnView=null;cx=cy=0;zoom=1;schedule()}
  function local(e){
    const rect=canvas.getBoundingClientRect();
    return [e.clientX-rect.left-rect.width/2,e.clientY-rect.top-rect.height/2];
  }
  function gesture(){
    const [a,b]=pointers.values();
    return b?{center:[(a[0]+b[0])/2,(a[1]+b[1])/2],span:Math.max(1,Math.hypot(a[0]-b[0],a[1]-b[1]))}:
      {center:a,span:1};
  }
  let tap;
  canvas.onpointerdown=e=>{
    if(e.button!==0)return;
    canvas.focus({preventScroll:true});canvas.setPointerCapture(e.pointerId);
    const point=local(e);
    pointers.set(e.pointerId,point);
    tap=e.pointerType==="touch"&&pointers.size===1?point:null;
  };
  canvas.onpointermove=e=>{
    if(!pointers.has(e.pointerId))return;
    const old=gesture(),point=local(e);
    if(tap&&Math.hypot(point[0]-tap[0],point[1]-tap[1])>6)tap=null;
    pointers.set(e.pointerId,point);
    const now=gesture();
    move(now.span/old.span,old.center,now.center);
  };
  canvas.onlostpointercapture=canvas.onpointercancel=canvas.onpointerup=e=>{
    if(!pointers.delete(e.pointerId))return;
    if(tap&&e.type==="pointerup"){
      if(previousTap&&e.timeStamp-previousTap.time<320&&Math.hypot(tap[0]-previousTap.x,tap[1]-previousTap.y)<28){
        move(2,tap);previousTap=null;
      }else previousTap={time:e.timeStamp,x:tap[0],y:tap[1]};
    }
    tap=null;
  };
  canvas.ondblclick=e=>{if(!e.sourceCapabilities?.firesTouchEvents)move(e.shiftKey ? .5 : 2,local(e))};
  canvas.addEventListener("wheel",e=>{
    e.preventDefault();
    const delta=e.deltaY*(e.deltaMode===1?16:e.deltaMode===2?canvas.clientHeight:1);
    move(Math.exp(-limit(delta,-500,500)*.002),local(e));
  },{passive:false});
  canvas.onkeydown=e=>{
    const d={ArrowLeft:[60,0],ArrowRight:[-60,0],ArrowUp:[0,60],ArrowDown:[0,-60]}[e.key];
    if(d)move(1,[0,0],d);
    else if(e.key==="+"||e.key==="=")move(1.35);
    else if(e.key==="-")move(1/1.35);
    else if(e.key==="Home"||e.key==="0")reset();
    else return;
    e.preventDefault();
  };
  root.onkeydown=e=>{if(e.key==="Escape"&&panel.open){panel.open=false;canvas.focus()}};
  get("out").onclick=()=>move(1/1.35);
  get("in").onclick=()=>move(1.35);
  get("zoom").onclick=()=>move(1/zoom);
  get("center").onclick=reset;
  get("defaults").onclick=defaults;
  get("full").hidden=!document.fullscreenEnabled;
  get("full").onclick=async()=>{
    if(document.fullscreenElement)await document.exitFullscreen();
    else await root.requestFullscreen();
  };
  document.addEventListener("fullscreenchange",()=>{
    get("full").setAttribute("aria-pressed",document.fullscreenElement===root);
    schedule();
  });
  for(const id of sliders)get(id).oninput=()=>update(true);
  for(const id of layers)get(id).onchange=()=>{shapeKey();schedule()};
  get("locate").onclick=()=>{
    returnView??=[cx,cy,zoom];
    zoom=1;anchor=selected=null;locate=true;schedule();
  };
  function inspectionChanged(){
    locate=panel.open&&get("inspect").open;
    if(!locate&&returnView){
      [cx,cy,zoom]=returnView;
      returnView=anchor=selected=null;
    }
    shapeKey();schedule();
  }
  get("inspect").addEventListener("toggle",()=>{
    inspectionChanged();
    if(get("inspect").open){
      const item=get("inspect"),scroller=panel.querySelector(".e-scroll");
      const delta=item.getBoundingClientRect().top-scroller.getBoundingClientRect().top;
      scroller.scrollTop+=Math.max(0,Math.min(delta,delta+item.offsetHeight-scroller.clientHeight));
    }
  });
  panel.addEventListener("toggle",inspectionChanged);
  window.addEventListener("resize",()=>{shapeKey();schedule()});
  // Show the same camera, geometry and congruence colors as the linked view.
  // Keep the overview independent of the last interactive explorer session.
  function preview(c){
    const {g,w,h}=setup(c);
    if(!w||!h)return;
    const x=Number(get("x").defaultValue)/100,b=Number(get("c").defaultValue)/100;
    const {points}=familyGeometry(x,b);
    const scale=Number(new URLSearchParams(c.parentElement.hash.slice(1)).get("zoom"))*Math.min(w,h)/8;
    const dx=w/(2*scale),dy=h/(2*scale);
    const generator=InfiniteHat.create();
    const fills=HatColors.colors("shape",0,0,0,0,"original");
    g.strokeStyle=ink;g.lineWidth=1.1;g.lineJoin="round";
    for(const [u,v,k,m] of generator.query(-dx,-dy,dx,dy,x,b)){
      const a=Math.cos(k*Math.PI/3),d=Math.sin(k*Math.PI/3);
      const vertices=points.map(([X,Y])=>{
        if(m)Y=-Y;
        return [w/2+(u+a*X-d*Y)*scale,h/2-(v+d*X+a*Y)*scale];
      });
      Zweistein.pieces.forEach((face,i)=>{
        path(g,face.map(j=>vertices[j]));
        g.fillStyle=fills[i];g.fill();g.stroke();
      });
    }
  }
  return {open,close,preview};
})();
