/* Mama's Little Creations: renders products, flavors, gallery and the events calendar from content/site.json.
   In the admin demo, edits are saved in this browser (localStorage) and shown here instead. */
(function(){
const ROOT = document.documentElement.dataset.root || "";
const KEY = "mlc-content";
const MONTHS = ["January","February","March","April","May","June","July","August","September","October","November","December"];
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const src = p => !p ? "" : /^(data:|https?:|\/)/.test(p) ? p : ROOT + p;
const parse = d => { const [y,m,dd] = d.split("-").map(Number); return new Date(y, m-1, dd); };
const today = () => { const t = new Date(); t.setHours(0,0,0,0); return t; };

async function load(){
  const local = localStorage.getItem(KEY);
  if (local) { try { const c = JSON.parse(local); c.__demo = true; return c; } catch(e){} }
  const r = await fetch(ROOT + "content/site.json", {cache:"no-store"});
  return r.json();
}

function product(p){
  const photo = /^(data:|https?:)/.test(p.image||"") || /\.(jpe?g|png|webp)$/i.test(p.image||"");
  return `<article class="card product"><div class="pic"><img ${photo?'class="photo"':''} src="${esc(src(p.image||"assets/img/cone.svg"))}" alt="${esc(p.name)}" loading="lazy"></div>
  <span class="cat">${esc(p.category)}</span><h3>${esc(p.name)}</h3><p>${esc(p.desc)}</p><span class="price">${esc(p.price || "Ask about pricing")}</span></article>`;
}

function eventRow(e){
  const d = parse(e.date);
  return `<div class="event ${e.booked?"booked":""}"><div class="d"><small>${MONTHS[d.getMonth()].slice(0,3)}</small><b>${d.getDate()}</b></div>
  <div><h4>${e.booked ? "Booked" : esc(e.title)}</h4><p>${e.booked ? "Private event · this date is taken" : [esc(e.time), esc(e.place)].filter(Boolean).join(" · ")}</p></div></div>`;
}

function calendar(el, events){
  const byDay = {}; events.forEach(e => (byDay[e.date] ||= []).push(e));
  const t = today(); const up = events.filter(e => parse(e.date) >= t);
  let cur = up.length ? parse(up[0].date) : new Date(t); cur.setDate(1);
  el.classList.add("card","cal");
  function draw(){
    const y = cur.getFullYear(), m = cur.getMonth();
    const first = new Date(y, m, 1).getDay(), days = new Date(y, m+1, 0).getDate();
    let h = `<div class="cal-head"><button type="button" data-p aria-label="Previous month">‹</button><h3>${MONTHS[m]} ${y}</h3><button type="button" data-n aria-label="Next month">›</button></div><div class="cal-grid">`;
    h += ["S","M","T","W","T","F","S"].map(x => `<span class="dow">${x}</span>`).join("");
    for (let i=0;i<first;i++) h += `<span class="day empty"></span>`;
    for (let d=1; d<=days; d++){
      const key = `${y}-${String(m+1).padStart(2,"0")}-${String(d).padStart(2,"0")}`;
      const ev = byDay[key] || []; const isT = +new Date(y,m,d) === +t;
      const cls = ev.some(e=>!e.booked) ? "pop" : ev.length ? "booked" : "";
      h += `<button type="button" class="day ${cls} ${isT?"today":""}" data-day="${key}" ${ev.length?"":"tabindex=-1"}>${d}</button>`;
    }
    h += `</div><div class="cal-legend"><span><i style="background:var(--pink)"></i>Find us here</span><span><i style="background:#d9cfe0"></i>Booked</span><span><i style="border:2px solid var(--ink)"></i>Today</span></div><div class="cal-detail" aria-live="polite">Tap a pink day to see where we'll be.</div>`;
    el.innerHTML = h;
    el.querySelector("[data-p]").onclick = () => { cur.setMonth(cur.getMonth()-1); draw(); };
    el.querySelector("[data-n]").onclick = () => { cur.setMonth(cur.getMonth()+1); draw(); };
    el.querySelectorAll(".day.pop,.day.booked").forEach(b => b.onclick = () => {
      el.querySelectorAll(".sel").forEach(x=>x.classList.remove("sel")); b.classList.add("sel");
      el.querySelector(".cal-detail").innerHTML = byDay[b.dataset.day].map(e => e.booked ? "<b>Booked</b> for a private event. Pick another date to book us." : `<b>${esc(e.title)}</b><br>${[esc(e.time),esc(e.place)].filter(Boolean).join(" · ")}`).join("<hr>");
    });
  }
  draw();
}

function render(c){
  const b = c.business || {};
  document.querySelectorAll("[data-biz]").forEach(el => { const v = b[el.dataset.biz]; if (v) el.textContent = v; });
  document.querySelectorAll("[data-tel]").forEach(el => el.href = "tel:" + (b.phone||"").replace(/[^\d+]/g,""));
  document.querySelectorAll("[data-sms]").forEach(el => el.href = "sms:" + (b.phone||"").replace(/[^\d+]/g,""));
  document.querySelectorAll("[data-ig]").forEach(el => el.href = b.instagram || "#");
  document.querySelectorAll("[data-fb]").forEach(el => el.href = b.facebook || "#");
  document.querySelectorAll("[data-announce]").forEach(el => { el.hidden = !b.announcement; el.querySelector("span") ? el.querySelector("span").textContent = b.announcement : el.textContent = b.announcement; });
  document.querySelectorAll("[data-products]").forEach(el => {
    let list = c.products || []; const f = el.dataset.products;
    if (f === "featured") list = list.filter(p => p.featured); else if (f) list = list.filter(p => p.category === f);
    if (el.dataset.limit) list = list.slice(0, +el.dataset.limit);
    el.innerHTML = list.map(product).join("");
  });
  document.querySelectorAll("[data-flavors]").forEach(el => el.innerHTML = (c.flavors||[]).map(f => `<span class="chip">${esc(f)}</span>`).join(""));
  document.querySelectorAll("[data-services]").forEach(el => el.innerHTML = (c.services||[]).map(s => `<li><span>${esc(s.icon)}</span>${esc(s.name)}</li>`).join(""));
  document.querySelectorAll("[data-gallery]").forEach(el => {
    const g = c.gallery || []; const n = +(el.dataset.gallery || 6);
    let h = g.slice(0,n).map(x => `<figure><img src="${esc(src(x.image))}" alt="${esc(x.caption||"")}" loading="lazy">${x.caption?`<figcaption>${esc(x.caption)}</figcaption>`:""}</figure>`).join("");
    for (let i=g.length; i<Math.min(n, 4); i++) h += `<figure class="ph"><span>📸 Event photo<br><small>Add from the dashboard</small></span></figure>`;
    el.innerHTML = h;
  });
  const evs = (c.events||[]).slice().sort((a,b2) => a.date.localeCompare(b2.date));
  document.querySelectorAll("[data-calendar]").forEach(el => calendar(el, evs));
  document.querySelectorAll("[data-upcoming]").forEach(el => {
    const n = +(el.dataset.upcoming || 3); const t = today();
    const list = evs.filter(e => parse(e.date) >= t && (el.dataset.public === undefined || !e.booked)).slice(0, n);
    el.innerHTML = list.length ? list.map(eventRow).join("") : `<p>No public events on the calendar yet. Follow us for pop-up dates!</p>`;
  });
  if (c.__demo) {
    const f = document.createElement("div"); f.className = "demo-flag";
    f.innerHTML = `Showing your dashboard edits (this browser only) · <a href="#" data-reset>Reset</a>`;
    document.body.appendChild(f);
    f.querySelector("[data-reset]").onclick = ev => { ev.preventDefault(); localStorage.removeItem(KEY); location.reload(); };
  }
}

/* modals */
document.addEventListener("click", e => {
  const o = e.target.closest("[data-open]"); if (o) { e.preventDefault(); document.getElementById(o.dataset.open)?.showModal(); }
  const x = e.target.closest("dialog .x"); if (x) x.closest("dialog").close();
  if (e.target.tagName === "DIALOG") e.target.close();
});
/* booking form (Netlify Forms on the live site) */
document.querySelectorAll("form[data-netlify]").forEach(f => f.addEventListener("submit", async e => {
  e.preventDefault();
  try { await fetch("/", {method:"POST", headers:{"Content-Type":"application/x-www-form-urlencoded"}, body:new URLSearchParams(new FormData(f)).toString()}); } catch(_){}
  f.innerHTML = `<p class="sent">Thank you! We got your request and will text or call you within one business day. 🍭</p>`;
}));

load().then(render).catch(err => console.error("content", err));
})();
