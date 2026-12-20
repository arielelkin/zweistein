"use strict";
(() => {
  const experiments = JSON.parse(document.getElementById("experiments-data").textContent);
  const statuses = {
    open: "Open question",
    retired: "Route closed",
    control: "Test case",
    "periodic-escape": "Repeat found"
  };
  const explanations = {
    open: "The test left a question unanswered. A patch that fits may still fail when we add more tiles.",
    retired: "This approach failed. If one arrangement gets stuck, another arrangement might still work.",
    control: "We used a comparison example to check what the search can detect and what it might miss.",
    "periodic-escape": "The shapes can tile the plane in a repeating pattern. Even one such tiling rules the pair out."
  };
  window.experimentStatus = record => statuses[record.status];
  const evidence = {exact: "Exact", heuristic: "Heuristic", mixed: "Exact + heuristic"};
  const fills = ["#df9f70", "#77a99a", "#aba3c5", "#e7ce85", "#91b5c3", "#b88276",
    "#bfc391", "#a9bad6", "#a89c83", "#c89fab", "#94b6ae"];
  const repo = "https://github.com/arielelkin/zweistein/blob/main/";
  const fmt = new Intl.DateTimeFormat("en-GB", {day: "numeric", month: "short", year: "numeric", timeZone: "UTC"});
  const get = name => document.getElementById("experiment-" + name);
  const svgNS = "http://www.w3.org/2000/svg";
  let active;
  let lastCard;
  const topic = record => ({
    "Growth and period search":"Growing patches", "Contact growth":"Growing patches", "Patch growth":"Growing patches",
    "Hosted junctions":"Joining sides", "Staggered seams":"Joining sides", "Directed contacts":"Joining sides",
    "Source recomposition":"Cutting and regrouping", "Rhomb recomposition":"Cutting and regrouping",
    "Substitution":"Cutting and regrouping", "Rotating triangles":"Cutting and regrouping",
    "Voronoi and power diagrams":"Moving boundaries", "Voronoi seam deformation":"Moving boundaries",
    "Coupled spacings":"Moving boundaries"
  })[record.mechanism] || record.mechanism;
  function route(id="", drawing=0) {
    const params=new URLSearchParams({experiments:id});
    for(const key of ["search","mechanism","status"]) if(get(key).value) params.set(key,get(key).value);
    if(drawing) params.set("drawing",drawing+1);
    return "#"+params;
  }
  let diagram, bounds, viewport;
  let drag;
  let zoom = 1;

  function element(tag, value = "", className = "") {
    const node = document.createElement(tag);
    node.textContent = value;
    if (className) node.className = className;
    return node;
  }

  function anchor(href, value = "") {
    const node = element("a", value);
    node.href = href;
    return node;
  }

  function statusTag(record) {
    const node = element("span", statuses[record.status], "experiment-state");
    node.dataset.state = record.status;
    return node;
  }

  for (const status of ["periodic-escape","retired","open","control"]) {
    const group = document.createElement("div"),term = document.createElement("dt");
    term.append(statusTag({status}));
    group.append(term,element("dd",explanations[status]));
    get("guide").append(group);
  }

  function fill(kind) {
    return fills[kind % fills.length];
  }

  function patchDiagram(patch) {
    const svg = document.createElementNS(svgNS, "svg");
    svg.classList.add("experiment-diagram");
    svg.setAttribute("role", "img");
    svg.setAttribute("aria-label", patch.name + " · " + patch.faces.length + " polygons");
    let left = Infinity, bottom = -Infinity, right = -Infinity, top = Infinity;
    const polygons = document.createDocumentFragment();
    const layers = patch.outline ? [[-1,patch.outline], ...patch.faces.entries()] : patch.faces.entries();
    for (const [i, face] of layers) {
      const polygon = document.createElementNS(svgNS, "polygon");
      const points = [];
      for (const [x, y] of face) {
        left = Math.min(left, x);
        right = Math.max(right, x);
        top = Math.min(top, -y);
        bottom = Math.max(bottom, -y);
        points.push(x + "," + -y);
      }
      polygon.setAttribute("points", points.join(" "));
      polygon.setAttribute("fill", i < 0 ? "#f7c1c6" : fill(patch.kinds[i]));
      polygons.append(polygon);
    }
    if (patch.bounds) {
      // Project the common Cartesian window into SVG coordinates.
      const [[minX,maxX],[minY,maxY]]=patch.bounds;
      left=minX; right=maxX; top=-maxY; bottom=-minY;
    }
    const pad = Math.max(right - left, bottom - top) * 0.065;
    svg.setAttribute("viewBox", [left - pad, top - pad, right - left + 2 * pad, bottom - top + 2 * pad].join(" "));
    svg.append(polygons);
    if (patch.joint) {
      const segment=document.createElementNS(svgNS,"line");
      patch.joint.forEach(([x,y],i)=>{
        segment.setAttribute("x"+(i+1),x);
        segment.setAttribute("y"+(i+1),-y);
      });
      segment.setAttribute("stroke","#af1434");
      segment.setAttribute("stroke-width",pad/4);
      segment.setAttribute("stroke-linecap","round");
      svg.append(segment);
    }
    if (patch.endpointAngles) {
      patch.endpointAngles.forEach((value,i)=>{
        const [x,y]=patch.joint[i], mark=document.createElementNS(svgNS,"circle");
        mark.setAttribute("cx",x);mark.setAttribute("cy",-y);mark.setAttribute("r",.105);
        mark.setAttribute("fill",value===135?"#175644":"#af1434");svg.append(mark);
        const text=document.createElementNS(svgNS,"text");
        text.setAttribute("x",x+(i?.15:.42));text.setAttribute("y",-y-(i?.58:.24));
        text.setAttribute("font-size",.46);text.setAttribute("font-weight","bold");
        text.setAttribute("fill",value===135?"#175644":"#af1434");
        text.setAttribute("stroke","#fffdf5");text.setAttribute("stroke-width",.095);
        text.setAttribute("paint-order","stroke");
        text.textContent=(value===135?135:value.toFixed(1))+"°";svg.append(text);
      });
    }
    if (patch.conflict) {
      for (const face of svg.children) face.setAttribute("fill-opacity", ".68");
      const dot = document.createElementNS(svgNS,"circle");
      dot.setAttribute("cx", patch.conflict[0]);
      dot.setAttribute("cy", -patch.conflict[1]);
      dot.setAttribute("r", pad/3);
      dot.setAttribute("fill", "#ac183f");
      dot.setAttribute("stroke", "white");
      dot.setAttribute("stroke-width", pad/12);
      svg.append(dot);
    }
    return svg;
  }
  window.patchDiagram = patchDiagram;

  function updateViewport() {
    diagram.setAttribute("viewBox", viewport.join(" "));
    get("scale").textContent = Math.round(100 * zoom) + "%";
    get("minus").disabled = zoom <= 1;
    get("plus").disabled = zoom >= 5;
  }

  function reset() {
    zoom = 1;
    viewport = [...bounds];
    updateViewport();
  }

  function changeZoom(factor) {
    const next = Math.min(5, Math.max(1, zoom * factor));
    if (next === 1) {
      reset();
      return;
    }
    const [x, y, width, height] = viewport;
    const scaledWidth = bounds[2] / next;
    const scaledHeight = bounds[3] / next;
    viewport = [x + (width - scaledWidth) / 2, y + (height - scaledHeight) / 2, scaledWidth, scaledHeight];
    zoom = next;
    updateViewport();
  }

  function renderPatch(index) {
    const patch = active.patches[index];
    diagram = patchDiagram(patch);
    get("plot").replaceChildren(diagram);
    drag = undefined;
    bounds = diagram.getAttribute("viewBox").split(" ").map(Number);
    reset();
    const layers=get("layers");
    layers.replaceChildren();
    layers.hidden=!patch.motif;
    if(patch.motif) {
      const modes=[
        ["All copies",()=>true,patch.note],
        ["H only",kind=>kind===0,"H leaves gaps here. To rule out other arrangements, the proof counts corners. A large patch would need more 60° corners than its tiles supply."],
        ["G only",kind=>kind===1,"G leaves different gaps. In any proposed tiling by G, following an edge from a required corner forces two incompatible side lengths."],
        ["One group",(_,i)=>i<patch.motif,"This group has a jagged boundary. Select All copies to see how its neighbors fill the indentations."]
      ];
      for(const [name,visible,note] of modes) {
        const button=element("button",name);
        button.onclick=()=>{
          for(const other of layers.children) other.setAttribute("aria-pressed",other===button);
          const mask=patch.kinds.map(visible);
          [...diagram.children].forEach((face,i)=>face.style.opacity=mask[i]?1:.055);
          diagram.setAttribute("aria-label",name+" · "+mask.filter(Boolean).length+" visible pentagons");
          renderLegend(patch,mask,note);
        };
        layers.append(button);
      }
      layers.firstChild.click();
    } else renderLegend(patch);
  }

  function renderLegend(patch,mask,note=patch.note) {
    const counts = Array(patch.legend.length).fill(0);
    patch.kinds.forEach((kind,i)=>{if(!mask||mask[i]) counts[kind]++});
    get("key").replaceChildren(...patch.legend.map((name, i) => {
      const label = element("span");
      const swatch = element("i");
      swatch.setAttribute("aria-hidden", "true");
      swatch.style.backgroundColor = fill(i);
      label.append(swatch, name + " · " + counts[i]);
      return label;
    }));
    get("patch-name").textContent = patch.name;
    get("patch-note").textContent = note || "";
    if (patch.repeat) get("patch-note").append(" ", anchor("#tiling="+patch.repeat+"&cell=1","See this repeat →"));
  }

  function renderDetail(record) {
    get("title").textContent = record.name;
    get("meta").replaceChildren(statusTag(record), element("span", evidence[record.evidence]),
      element("time", fmt.format(new Date(record.date))), element("span", record.mechanism));
    get("summary").textContent = record.summary;
    get("gloss").textContent = statuses[record.status]+" · "+explanations[record.status];
    get("outcome").textContent = record.outcome;
    if(record.id==="y-pentagons"){
      const prior=anchor("https://arxiv.org/pdf/1708.00274#page=2","Rao’s analysis of one pentagon (§2) ↗");
      get("outcome").append(" ",prior," distinguishes full and partial contacts. For this pair, the project follows both ends of a short side to rule out either neighbor.");
    }
    const facts = [];
    for (const [label, key] of [["Depth", "depth"], ["Diversity", "diversity"], ["Symmetry", "symmetry"]]) {
      if (record[key]) facts.push(element("dt", label), element("dd", record[key]));
    }
    get("facts").replaceChildren(...facts);
    get("facts").hidden = !facts.length;
    const sources = record.sources.map(source => {
      const a = anchor(repo + source.path, source.label + " ↗");
      a.target = "_blank";
      a.rel = "noopener";
      return a;
    });
    if (record.related) sources.unshift(anchor("#tiling=" + record.related, "Explore verified tiling ↗"));
    get("sources").replaceChildren(...sources.map(a => {
      const li = element("li");
      li.append(a);
      return li;
    }));
    get("patch-field").hidden = record.patches.length === 1;
    get("patch-name").hidden = record.patches.length !== 1;
    get("patch").replaceChildren(...record.patches.map((patch, i) => {
      const option = element("option", patch.name);
      option.value = i;
      return option;
    }));
    renderPatch(0);
    get("detail").hidden = false;
  }

  function makeCard(record) {
    const card = anchor("#experiments=" + record.id);
    card.className = "experiment-card";
    card.dataset.id = record.id;
    card.addEventListener("click", event => {
      if (!event.metaKey && !event.ctrlKey && !event.shiftKey && !event.altKey) {
        lastCard = {id:record.id, y:scrollY, url:route()};
      }
    });
    const preview = element("div", "", "experiment-thumb");
    const picture = patchDiagram(record.patches[0]);
    picture.setAttribute("aria-hidden", "true");
    preview.append(picture);
    const copy = element("div", "", "experiment-card-copy");
    const meta = element("div", "", "experiment-card-meta");
    meta.append(statusTag(record), element("time", fmt.format(new Date(record.date))));
    copy.append(meta, element("h3", record.name),
      element("p", record.caption || record.patches[0].faces.length + " polygons · " + evidence[record.evidence]));
    card.append(preview, copy);
    return card;
  }

  const cards = new Map(experiments.map(record => [record.id, makeCard(record)]));
  function filterCards() {
    const query = get("search").value.toLowerCase().trim();
    const status = get("status").value;
    const mechanism = get("mechanism").value;
    const visible = [...experiments].sort((a, b) => b.date.localeCompare(a.date)).filter(record => {
      const terms = [record.name, record.mechanism, record.summary, record.outcome, record.id, record.caption, topic(record), ...record.patches.flatMap(p=>[p.name,p.note,...p.legend])].join(" ").toLowerCase();
      return (!status || record.status === status) && (!mechanism || topic(record) === mechanism)
        && query.split(/\s+/).every(word => terms.includes(word));
    });
    for(const record of visible) cards.get(record.id).href=route(record.id);
    get("cards").replaceChildren(...visible.map(record => cards.get(record.id)));
    get("count").textContent = visible.length
      ? visible.length + " of " + experiments.length + " experiments · Newest first"
      : "No experiments match these filters. Clear the filters to see all experiments.";
    get("clear").disabled=!(query || status || mechanism);
    return visible;
  }

  function addOptions(key, options) {
    for (const [value, label] of options) {
      const option = element("option", label);
      option.value = value;
      get(key).append(option);
    }
  }

  addOptions("mechanism", [...new Set(experiments.map(topic))].sort().map(m => [m, m]));
  addOptions("status", Object.entries(statuses));
  function update() {
    filterCards();
    history.replaceState(null,"",route());
  }
  get("search").oninput=update;
  get("status").onchange=update;
  get("mechanism").onchange=update;
  get("clear").onclick=()=>{
    for(const key of ["search","status","mechanism"]) get(key).value="";
    update();get("search").focus();
  };
  get("patch").onchange=event=>{
    const i=Number(event.target.value);
    renderPatch(i);
    history.replaceState(null,"",route(active.id,i));
  };
  get("minus").addEventListener("click", () => changeZoom(0.8));
  get("plus").addEventListener("click", () => changeZoom(1.25));
  get("reset").addEventListener("click", reset);

  const plot = get("plot");
  plot.addEventListener("pointerdown", event => {
    if (event.button !== 0 || !diagram) return;
    plot.setPointerCapture(event.pointerId);
    drag = [event.pointerId, event.clientX, event.clientY];
  });
  plot.addEventListener("pointermove", event => {
    if (!drag || drag[0] !== event.pointerId) return;
    const scale = diagram.getScreenCTM().a;
    viewport[0] -= (event.clientX - drag[1]) / scale;
    viewport[1] -= (event.clientY - drag[2]) / scale;
    drag = [event.pointerId, event.clientX, event.clientY];
    updateViewport();
  });
  plot.addEventListener("lostpointercapture", () => { drag = undefined; });
  plot.addEventListener("keydown", event => {
    const steps = {ArrowLeft: [-0.08, 0], ArrowRight: [0.08, 0], ArrowUp: [0, -0.08], ArrowDown: [0, 0.08]};
    if (event.key in steps) {
      const [x, y] = steps[event.key];
      viewport[0] += viewport[2] * x;
      viewport[1] += viewport[3] * y;
      updateViewport();
    } else if (event.key === "+" || event.key === "=") changeZoom(1.25);
    else if (event.key === "-") changeZoom(0.8);
    else return;
    event.preventDefault();
  });

  window.showExperiments = params => {
    for(const key of ["search","mechanism","status"]) get(key).value=params.get(key)||"";
    const records=filterCards();
    active=records.find(e=>e.id===params.get("experiments"));
    for(const id of ["intro","gallery"]) get(id).hidden=!!active;
    for(const id of ["nav","detail"]) get(id).hidden=!active;
    if(!active) {
      const returning=lastCard && lastCard.url===route();
      window.scrollTo(0,returning?lastCard.y:0);
      if(returning) cards.get(lastCard.id).focus({preventScroll:true});
      return;
    }
    const pos=records.indexOf(active);
    get("back").href=route();
    get("position").textContent=(pos+1)+" of "+records.length;
    for(const [key,i] of [["prev",pos-1],["next",pos+1]]) {
      get(key).hidden=!records[i];
      if(records[i]) get(key).href=route(records[i].id);
    }
    renderDetail(active);
    const i=Number(params.get("drawing"))-1;
    if(i>0 && active.patches[i]){
      get("patch").value=i;
      renderPatch(i);
    }
    window.scrollTo(0,0);
    get("title").focus({preventScroll:true});
  };
})();
