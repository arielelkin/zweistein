// The long-form article and the proof dialog share the Markdown renderer.
// The article stays mounted so returning to it preserves the reader's place.
function prepareStory(formatPaper){
  const root=$("story"),article=$("story-body"),index=$("story-index");
  const content=formatPaper(JSON.parse($("story-page").textContent),"writeup.md");
  const title=content.querySelector("h1");
  title.id="story-title";
  root.querySelector(".story-heading").append(title);
  article.append(content);
  const headings=Array.from(article.querySelectorAll("h2"));
  const wide=matchMedia("(min-width:1000px)");
  index.hidden=!headings.length;
  index.open=wide.matches;
  wide.addEventListener("change",()=>{index.open=wide.matches});
  const links=headings.map(heading=>{
    const a=document.createElement("a");
    a.href="#search&section="+encodeURIComponent(heading.dataset.heading);
    a.textContent=heading.textContent;
    heading.tabIndex=-1;
    index.querySelector("nav").append(a);
    return a;
  });
  const zoom=$("story-zoom"),pane=zoom.querySelector("div");
  for(const image of article.querySelectorAll("img")){
    const figure=document.createElement("figure"),caption=document.createElement("figcaption");
    const button=document.createElement("button"),expand=document.createElement("span");
    expand.textContent="Enlarge +";
    expand.setAttribute("aria-hidden","true");
    button.setAttribute("aria-label","Enlarge diagram. "+image.alt);
    caption.textContent=image.alt;
    button.onclick=()=>{
      pane.replaceChildren(image.cloneNode(true));
      zoom.showModal();
      pane.scrollTo(0,0);
    };
    const parent=image.parentElement;
    if(parent.matches("p")&&parent.childNodes.length===1)parent.replaceWith(figure);
    else image.replaceWith(figure);
    button.className="story-enlarge";
    button.append(image,expand);
    figure.append(button,caption);
    StoryGeometry.mount(figure,image.dataset.source);
  }
  function mark(){
    if(root.hidden||!headings.length)return;
    const active=headings.findLastIndex(h=>h.getBoundingClientRect().top<=innerHeight*.32);
    links.forEach((link,i)=>{
      if(i===active)link.setAttribute("aria-current","location");
      else link.removeAttribute("aria-current");
    });
  }
  window.addEventListener("scroll",mark,{passive:true});
  // Remember this history entry before following a chapter, experiment,
  // tiling or section link. Back should return to the same part of the text.
  document.addEventListener("click",event=>{
    if(root.hidden||event.defaultPrevented||event.ctrlKey||event.metaKey||event.shiftKey||event.altKey)return;
    const a=event.target.closest('a[href^="#"]');
    if(!a)return;
    if(a.hash===location.hash){
      event.preventDefault();
      history.replaceState(null,"");
      open(new URLSearchParams(a.hash.slice(1)));
    }else{
      history.replaceState({readingY:scrollY},"");
    }
  });
  function open(q){
    document.title=title.textContent+" · The Zweistein Project";
    if(!wide.matches)index.open=false;
    const section=headings.find(h=>h.dataset.heading===q.get("section"));
    if(history.state?.readingY!==undefined)window.scrollTo(0,history.state.readingY);
    else if(section){
      section.scrollIntoView();
      section.focus({preventScroll:true});
    }else window.scrollTo(0,0);
    mark();
  }
  return {open};
}
