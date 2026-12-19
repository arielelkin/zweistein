"use strict";
(() => {
  const experiments = JSON.parse($("experiments-data").textContent);
  const data = JSON.parse($("snapshot").textContent);
  const repo = "https://github.com/arielelkin/zweistein/blob/main/";
  const pages = ["overview", "results", "experiments", "verified"];
  const formatDate = new Intl.DateTimeFormat("en-GB", {
    day: "numeric", month: "short", year: "numeric", timeZone: "UTC"
  });
  function element(tag, text, className) {
    const node = document.createElement(tag);
    if (text) node.textContent = text;
    if (className) node.className = className;
    return node;
  }
  function link(href, text) {
    const a = element("a", text);
    a.href = href;
    return a;
  }

  function highlights() {
    const featured = experiments.find(e => e.id === "regular-pentagon-deep-crown");
    $("crown-patch").append(window.patchDiagram(featured.patches[0]));
    const priority = e => ["sliding-contact", "equilateral-partners", "penrose-moving-chords"].indexOf(e.id);
    const newest = experiments.filter(e => e !== featured && !["dimer-inflation", "oblique-frontier"].includes(e.id))
      .sort((a, b) => b.date.localeCompare(a.date) || priority(b) - priority(a)).slice(0, 3);
    for (const e of newest) {
      const card = link("#experiments=" + e.id);
      const diagram = element("div", "", "diagram");
      diagram.append(window.patchDiagram(e.patches[0]));
      const status = window.experimentStatus(e);
      const label = element("div", formatDate.format(new Date(e.date)) + " · " + status, "label");
      card.append(diagram, label, element("h3", e.name), element("p", e.caption || e.outcome));
      $("recent").append(card);
    }
  }

  function smith() {
    const {sample, joint, candidates, controls} = data;
    const steps = [
      [sample, "Generated pairs"],
      [joint, "Both shapes pass the corner test together"],
      [candidates.length, "Neither shape passes alone"],
      [1, "Every side passes the cover test"],
      [0, "Side covers can join around a tile"]
    ];
    for (const [value, name] of steps) {
      const li = element("li");
      li.append(element("strong", value.toLocaleString("en-US")), element("span", name));
      $("funnel").append(li);
    }
    const best = row => Math.max(...row.depths);
    const chart = $("depth-chart");
    const scale = 1.6;
    const rows = [candidates[0], ...controls];
    for (const [index, row] of rows.entries()) {
      const line = element("div", "", "depth-line");
      const bar = element("div");
      const fill = element("span");
      fill.style.width = (best(row) / scale * 100) + "%";
      bar.append(fill);
      line.append(element("span", index === 0 ? "Best of 14 pairs" : row.name),
                  bar, element("strong", best(row).toFixed(3)));
      chart.append(line);
    }
    $("depth-result").append("The four periodic controls all grew farther than the candidates. ",
      link(repo + "research/discovery/smith-refinement-2026-12-01.md", "Shallow growth"),
      " alone cannot rule out a tiling.");
    for (const row of [...candidates, ...controls]) {
      const tr = element("tr"), name = element("th");
      name.append(link(repo + row.path, row.name));
      tr.append(name, ...row.depths.map(d => element("td", d.toFixed(3))));
      $("depths").append(tr);
    }
  }

  function seamExplorer() {
    const select = $("fan-seed"), back = $("fan-back"), reset = $("fan-reset");
    const choices = $("fan-choices");
    data.trials.forEach(({name}, i) => select.add(new Option(name, i)));
    let trail = [0];
    function render() {
      const {states, name} = data.trials[select.selectedIndex];
      const state = states[trail.at(-1)];
      const {vertex: [x, y], rays, children, faces} = state;
      const svg = window.patchDiagram({...state, name: "Seed " + name});
      const box = svg.viewBox.baseVal;
      const r = Math.max(box.width, box.height) * .046;
      const [a, b] = rays.map(([u, v]) => [x + r*u, -y - r*v].join(","));
      const sector = document.createElementNS(svg.namespaceURI, "path");
      sector.setAttribute("d", `M ${x} ${-y} L ${a} A ${r} ${r} 0 0 0 ${b} Z`);
      sector.setAttribute("fill", children.length ? "#ffdb35" : "#b21839");
      sector.setAttribute("stroke", "#351020");
      sector.setAttribute("stroke-width", r * .055);
      svg.append(sector);
      $("fan-plot").replaceChildren(svg);
      back.disabled = reset.disabled = trail.length === 1;
      choices.replaceChildren();
      $("fan-verdict").textContent = faces.length + " tiles · " +
        (children.length ? "Choose one of " + children.length + " ways to fill the yellow gap."
                         : "Blocked. No corners can fill the red gap without overlap.");
      children.forEach((id, i) => {
        const button = element("button", String(i + 1));
        button.type = "button";
        button.setAttribute("aria-label", "Move " + (i + 1) + ", add " +
          (states[id].faces.length - faces.length) + " tile(s)");
        button.onclick = () => {
          trail.push(id);
          render();
          back.focus({preventScroll:true});
        };
        choices.append(button);
      });
    }
    reset.onclick = select.onchange = () => { trail = [0]; render(); };
    back.onclick = () => { trail.pop(); render(); };
    render();
  }

  function periods() {
    const {total, repeats, review} = data.q6;
    $("q6-total").textContent = total;
    $("q6-out").textContent = total - repeats.length;
    $("q6-review").href = repo + review;
    for (const n of repeats) {
      const a = link("#tiling=record-" + n + "&cell=1");
      const c = element("canvas");
      c.dataset.slug = "record-" + n;
      c.setAttribute("aria-hidden", "true");
      a.append(c, element("span", "Record " + n + " ↗"));
      $("q6").append(a);
    }
  }

  const motifGroups = new Map([["Rotor hexagons", "rotor-list"],
    ["Mirror pentagons", "mirror-list"], ["Mirror heptagons", "heptagon-list"]]);
  for (const e of entries) {
    if (motifGroups.has(e.group))
      $(motifGroups.get(e.group)).append(
        link("#tiling=" + e.id + "&cell=1", e.name.split(" · ")[1] + " ↗"));
  }

  function inflation() {
    const {patches} = experiments.find(e => e.id === "dimer-inflation");
    const buttons = [...$("grow-controls").children];
    function compare(index) {
      buttons.forEach((b,i) => b.setAttribute("aria-pressed", String(i === index)));
      const control = index === 2;
      const stages = control ? [4,5,6,7] : [2*index+1, 2*index];
      $("grow-pair").replaceChildren(...stages.map(i => {
        const panel = element("div"), plot = element("div", "", "diagram");
        plot.append(window.patchDiagram(patches[i]));
        panel.append(plot, element("span", control ? patches[i].faces.length + " rectangles" :
          i % 2 ? "Original pair" : "Triple width and height · 8 tiles"));
        return panel;
      }));
      $("grow-note").textContent = control ?
        "Four smaller chairs fit inside a doubled chair. Every step fills the outline completely. Each view is scaled to fit." :
        "Erase the join and triple every length. Tiles can cross the old seam. Pink marks the area left uncovered in one saved attempt. The views are scaled to fit.";
    }
    buttons.forEach((b,i) => b.onclick = () => compare(i));
    compare(0);
  }
  inflation();

  function earlyGrowth() {
    const {patches} = experiments.find(e => e.id === "oblique-frontier");
    const run = $("early-run"), count = $("early-count");
    const totals = [0,0];
    patches.forEach((p,i) => {
      run.add(new Option(i ? p.name : "66 tiles · initial run", i));
      if (p.costs) p.costs.forEach((v,j) => totals[j]+=v);
    });
    const format = n => n.toLocaleString("en-US");
    $("early-saved").textContent = format(totals[1]-totals[0]) + " growth states (" +
      format(totals[0]) + " instead of " + format(totals[1]) + ")";
    function preview() {
      const patch = patches[run.selectedIndex];
      const svg = window.patchDiagram(patch);
      const n = Number(count.value);
      $("early-size").textContent = n;
      [...svg.children].slice(n).forEach(face => face.remove());
      svg.setAttribute("aria-label", n + " tiles in placement order");
      $("early-patch").replaceChildren(svg);
    }
    run.onchange = () => {
      const patch = patches[run.selectedIndex];
      count.max = patch.faces.length;
      count.value = count.max;
      const link = $("early-link");
      link.dataset.slug = patch.repeat;
      link.href = "#tiling=" + patch.repeat + "&cell=1";
      link.querySelector("span").textContent = entries[bySlug.get(patch.repeat)].faces.length + "-tile repeat ↗";
      $("early-observation").textContent = patch.note;
      preview();
      growthRepeat();
    };
    count.oninput = preview;
    run.onchange();
  }

  function growthRepeat() {
    const id = $("early-link").dataset.slug;
    draw($("early-repeat"), bySlug.get(id), false, true);
  }

  function drawOverview() {
    growthRepeat();

    draw($("crown-repeat"), bySlug.get("crown-4"), false, true);
    draw($("stripe-preview"), bySlug.get("golden-stripe-hexagons"));
    draw($("row-preview"), bySlug.get("staggered-fibonacci-voronoi"), false, true);
    draw($("cut-preview"), bySlug.get("opposite-cut-skew-hexagons"), false, true);
    for (const c of $("q6").querySelectorAll("canvas")) draw(c, bySlug.get(c.dataset.slug));
  }

  document.querySelector("#nav-experiments span").textContent = experiments.length;
  document.querySelector("#nav-verified span").textContent = entries.length;
  function route() {
    const raw = location.hash.slice(1) || (location.pathname.endsWith("/zweistein-results.html") ? "results" : "overview");
    const q = new URLSearchParams(raw);
    const archive = new Map([["gold","golden-stripe-hexagons"],["junctions","multiplier-junctions"]]);
    if (archive.has(q.get("results"))) {
      location.replace("#tiling="+archive.get(q.get("results")));
      return;
    }
    const page = q.has("results") ? "results" : q.has("experiments") ? "experiments" :
      q.has("tiling") || bySlug.has(raw) ? "verified" : "overview";
    const entering = $(page).hidden;
    for (const name of pages) {
      $(name).hidden = page !== name;
      const nav = $("nav-" + name);
      if (page === name) nav.setAttribute("aria-current", "page");
      else nav.removeAttribute("aria-current");
    }
    if (page === "verified") replay();
    else if (page === "results") Results.open(q.get("results"));
    else if (page === "experiments") window.showExperiments(q);
    else drawOverview();
    if (entering && page !== "experiments") window.scrollTo(0, 0);
  }
  for (const section of $("notebook").querySelectorAll("details")) section.addEventListener("toggle",drawOverview);
  earlyGrowth();
  highlights();
  seamExplorer();
  smith();
  periods();
  window.addEventListener("hashchange", route);
  window.addEventListener("resize", () => {
    if (!$("overview").hidden) drawOverview();
    if (!$("results").hidden) Results.paint();
  });
  route();
})();

// Keep the reader on the same chapter while inspecting the saved Markdown.
(() => {
  const papers=JSON.parse($("documents").textContent);
  const base="https://github.com/arielelkin/zweistein/blob/main/";
  const saved=url=>url.startsWith(base)&&Object.hasOwn(papers,url.slice(base.length).split("#")[0]);
  let download, current;
  const stack=[];
  const dialog=$("paper");
  function show(url,offset=0) {
    current=url;
    const path=url.slice(base.length).split("#")[0];
    const raw=papers[path];
    if(download) URL.revokeObjectURL(download);
    download=URL.createObjectURL(new Blob([raw],{type:"text/markdown;charset=utf-8"}));
    $("paper-download").href=download;
    $("paper-download").download=path.split("/").pop();
    $("paper-url").href=url;
    $("paper-path").textContent=path;
    $("paper-back").hidden=!stack.length;
    const text=$("paper-text");
    text.replaceChildren();
    let start=0;
    for(const m of raw.matchAll(/\[([^\]]+)\]\(([^)]+)\)/g)) {
      let target;
      try {target=new URL(m[2],base+path)} catch {continue}
      if(target.protocol!=="https:") continue;
      const a=document.createElement("a");
      a.href=target.href;a.textContent=m[1]+(saved(a.href)?"":" ↗");a.target="_blank";a.rel="noopener";
      text.append(raw.slice(start,m.index),a);
      start=m.index+m[0].length;
    }
    text.append(raw.slice(start));
    if(!dialog.open) dialog.showModal();
    dialog.scrollTop=offset;
  }
  $("paper-back").onclick=()=>show(...stack.pop());
  document.addEventListener("click",event=>{
    const a=event.target.closest("a");
    if(!a || event.defaultPrevented || a.id==="paper-url" || event.ctrlKey || event.metaKey ||
        event.altKey || event.shiftKey || !saved(a.href)) return;
    event.preventDefault();
    if(dialog.open) stack.push([current,dialog.scrollTop]);
    else stack.length=0;
    show(a.href);
  });
})();
