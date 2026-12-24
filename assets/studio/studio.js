(()=>{"use strict";
const reduced=matchMedia("(prefers-reduced-motion: reduce)");
const root=document.documentElement,bar=document.querySelector(".top-progress"),menu=document.querySelector(".menu-toggle"),nav=document.querySelector(".site-nav");
function updateScroll(){document.querySelector(".site-header")?.classList.toggle("scrolled",scrollY>30);if(bar){const max=root.scrollHeight-innerHeight;bar.style.width=(max>0?Math.min(100,scrollY/max*100):0)+"%"}}
addEventListener("scroll",updateScroll,{passive:true});addEventListener("resize",updateScroll,{passive:true});updateScroll();
if(menu&&nav){menu.addEventListener("click",()=>{const open=menu.getAttribute("aria-expanded")!=="true";menu.setAttribute("aria-expanded",String(open));nav.classList.toggle("open",open)});nav.addEventListener("click",()=>{menu.setAttribute("aria-expanded","false");nav.classList.remove("open")})}
document.addEventListener("click",e=>document.querySelectorAll(".locale[open]").forEach(d=>{if(!d.contains(e.target))d.open=false}));
const reel=document.querySelector("#hero-reel"),toggle=document.querySelector("#motion-toggle"),shot=document.querySelector("#shot-title"),fill=document.querySelector("#reel-progress");
const cues=[[0,"ENDLESS EDGE"],[7,"GWIMUN"],[10,"ONE MORE DAY"],[13,"SWORD WITHIN"]];
if(reel&&toggle){let paused=reduced.matches;let visible=true;function sync(){toggle.textContent=paused?"▶":"Ⅱ";toggle.setAttribute("aria-label",paused?toggle.dataset.play:toggle.dataset.pause);toggle.setAttribute("aria-pressed",String(paused))}
function play(){if(!reel.src&&reel.dataset.src)reel.src=reel.dataset.src;reel.play().then(()=>{paused=false;sync()}).catch(()=>{paused=true;sync()})}
function setPause(){paused=true;reel.pause();sync()}
toggle.addEventListener("click",()=>paused?play():setPause());
if(!paused)play();else sync();reel.addEventListener("timeupdate",()=>{if(fill&&Number.isFinite(reel.duration))fill.style.width=(100*reel.currentTime/reel.duration)+"%";const current=cues.filter(c=>reel.currentTime>=c[0]).pop();if(shot&&current)shot.textContent=current[1]});
reduced.addEventListener?.("change",e=>{if(e.matches)setPause()});
if("IntersectionObserver"in window){new IntersectionObserver(([e])=>{visible=e.isIntersecting;if(!visible)reel.pause();else if(!paused&&!document.hidden)reel.play().catch(()=>setPause())},{threshold:.08}).observe(reel)}
document.addEventListener("visibilitychange",()=>{if(document.hidden)reel.pause();else if(visible&&!paused)reel.play().catch(()=>setPause())});
}
const filter=document.querySelector(".filters");if(filter){const cards=[...document.querySelectorAll(".catalog .game-card")],groups=[...document.querySelectorAll("[data-catalog-group]")],tabs=[...filter.querySelectorAll("[data-filter]")],search=filter.querySelector("input"),genre=filter.querySelector("select"),empty=document.querySelector("#no-games"),reset=document.querySelector("#clear-filters");
let stage=new URLSearchParams(location.search).get("status")||"all";if(!tabs.some(b=>b.dataset.filter===stage))stage="all";
function apply(){const q=search.value.trim().toLocaleLowerCase(),cat=genre.value;let visible=0;
cards.forEach(c=>{const match=(stage==="all"||c.dataset.status===stage)&&(cat==="all"||c.dataset.category===cat)&&(!q||c.dataset.search.toLocaleLowerCase().includes(q));c.hidden=!match;if(match)visible++});
groups.forEach(g=>g.hidden=![...g.querySelectorAll(".game-card")].some(c=>!c.hidden));empty.hidden=visible!==0;
tabs.forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.filter===stage)));
}
tabs.forEach(b=>b.addEventListener("click",()=>{stage=b.dataset.filter;apply()}));search.addEventListener("input",apply);genre.addEventListener("change",apply);reset.addEventListener("click",()=>{stage="all";genre.value="all";search.value="";apply();search.focus()});apply()}
const storeSearch=document.querySelector("#store-search");
if(storeSearch){const rows=[...document.querySelectorAll("[data-store-search]")],groups=[...document.querySelectorAll("[data-store-group]")],empty=document.querySelector("#store-empty");storeSearch.addEventListener("input",()=>{const q=storeSearch.value.toLocaleLowerCase().trim();rows.forEach(r=>r.hidden=!r.dataset.storeSearch.toLocaleLowerCase().includes(q));groups.forEach(g=>g.hidden=![...g.querySelectorAll("[data-store-search]")].some(r=>!r.hidden));empty.hidden=rows.some(r=>!r.hidden)})}
const spotlight=document.querySelector("[data-spotlight]");
if(spotlight){const slides=[...spotlight.querySelectorAll("[data-spot-panel]")],tabs=[...spotlight.querySelectorAll("[data-spot-tab]")];let active=0;
function show(index){active=(index+slides.length)%slides.length;slides.forEach((s,i)=>s.hidden=i!==active);tabs.forEach((b,i)=>b.setAttribute("aria-pressed",String(i===active)))}
tabs.forEach((b,i)=>b.addEventListener("click",()=>show(i)));spotlight.querySelectorAll("[data-spot-direction]").forEach(b=>b.addEventListener("click",()=>show(active+Number(b.dataset.spotDirection))));show(0);}
const dialog=document.querySelector("#media-dialog"),body=document.querySelector("#modal-body"),title=document.querySelector("#modal-title"),external=document.querySelector("#modal-external");
if(dialog&&typeof dialog.showModal==="function"){let trigger=null;
function openMedia(a){trigger=a;body.replaceChildren();title.textContent=a.dataset.title||a.textContent.trim();external.hidden=true;external.removeAttribute("href");
if(a.dataset.youtube){if(!/^[\w-]{11}$/.test(a.dataset.youtube))return false;const iframe=document.createElement("iframe");iframe.src="https://www.youtube-nocookie.com/embed/"+a.dataset.youtube+"?autoplay=1&rel=0&playsinline=1";iframe.title=title.textContent;iframe.allow="accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture; web-share";iframe.allowFullscreen=true;iframe.referrerPolicy="strict-origin-when-cross-origin";body.append(iframe);external.href=a.href;external.hidden=false}
else if(a.dataset.video){const video=document.createElement("video");video.src=a.href;video.controls=true;video.autoplay=true;video.playsInline=true;video.muted=true;body.append(video)}
else if(a.dataset.image){const img=document.createElement("img");img.src=a.href;img.alt=title.textContent;body.append(img)}else return false;
dialog.showModal();dialog.querySelector(".modal-close").focus();return true}
document.addEventListener("click",e=>{const a=e.target.closest("a[data-youtube],a[data-video],a[data-image]");if(!a||e.defaultPrevented||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;if(openMedia(a)){e.preventDefault();if(reel)reel.pause()}});
dialog.querySelector(".modal-close").addEventListener("click",()=>dialog.close());dialog.addEventListener("click",e=>{if(e.target===dialog)dialog.close()});dialog.addEventListener("close",()=>{body.replaceChildren();trigger?.focus();if(reel&&toggle?.getAttribute("aria-pressed")==="false"&&!document.hidden)reel.play().catch(()=>{})});
}
})();