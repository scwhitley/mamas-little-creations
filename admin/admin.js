(function(){
const KEY = "mlc-content", ROOT = "../";
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const esc = s => String(s ?? "").replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const src = p => !p ? "" : /^(data:|https?:|\/)/.test(p) ? p : ROOT + p;
const isPhoto = p => /^data:|\.(jpe?g|png|webp)$/i.test(p||"");
const MONTHS = ["January","February","March","April","May","June","July","August","September","October","November","December"];
let C, dirty = false, calMonth;

function toast(h){ const t = $("#toast"); t.innerHTML = h; t.classList.add("show"); clearTimeout(t._t); t._t = setTimeout(()=>t.classList.remove("show"), 4200); }
function mark(){ dirty = true; document.body.classList.add("dirty"); }
function get(o, path){ return path.split(".").reduce((a,k)=>a?.[k], o); }
function set(o, path, v){ const ks = path.split("."); const last = ks.pop(); ks.reduce((a,k)=>a[k] ||= {}, o)[last] = v; }

/* shrink uploads so they fit (demo stores them in the browser; live site stores files in the repo) */
function readImage(file, max=900){ return new Promise(res => { const r = new FileReader(); r.onload = () => { const im = new Image(); im.onload = () => {
  const s = Math.min(1, max/Math.max(im.width, im.height)); const cv = document.createElement("canvas"); cv.width = im.width*s; cv.height = im.height*s;
  cv.getContext("2d").drawImage(im,0,0,cv.width,cv.height); res(cv.toDataURL("image/jpeg",.82)); }; im.src = r.result; }; r.readAsDataURL(file); }); }
function pickImage(){ return new Promise(res => { const p = $("#pick"); p.value = ""; p.onchange = async () => p.files[0] && res(await readImage(p.files[0])); p.click(); }); }

function bindFields(){
  $$("[data-k]").forEach(el => { el.value = get(C, el.dataset.k) || ""; el.oninput = () => { set(C, el.dataset.k, el.value); mark(); stats(); }; });
  $("#flavors").value = (C.flavors||[]).join("\n"); $("#flavors").oninput = e => { C.flavors = e.target.value.split("\n").map(s=>s.trim()).filter(Boolean); mark(); };
}
function stats(){
  const t = new Date().toISOString().slice(0,10);
  $("#s-prod").textContent = C.products.length; $("#s-ev").textContent = C.events.filter(e=>e.date>=t).length; $("#s-ph").textContent = C.gallery.length;
  const n = C.business?.name || "there"; $("#ttl").textContent = `Hi, ${n.split(" ")[0].replace(/'s$/,"")}! 👋`;
}

/* products */
function products(){
  const cats = [...new Set(["Cotton Candy","Popcorn",...C.products.map(p=>p.category)])];
  $("#plist").innerHTML = C.products.map((p,i) => `<div class="box row" data-i="${i}">
  <div class="thumb" data-img title="Change photo"><img ${isPhoto(p.image)?'class="photo"':''} src="${esc(src(p.image))}" alt=""><span>Change photo</span></div>
  <div class="f"><div class="two"><label>Name<input data-p="name" value="${esc(p.name)}"></label><div class="two"><label>Price<input data-p="price" value="${esc(p.price)}" placeholder="$5"></label><label>Category<select data-p="category">${cats.map(c=>`<option ${c===p.category?"selected":""}>${esc(c)}</option>`).join("")}</select></label></div></div>
  <label>Short description<input data-p="desc" value="${esc(p.desc)}"></label>
  <label class="tog"><input type="checkbox" data-p="featured" ${p.featured?"checked":""}> Show on the home page</label></div>
  <div class="acts"><button class="ib" data-up title="Move up">↑</button><button class="ib" data-down title="Move down">↓</button><button class="ib" data-del title="Delete">🗑</button></div></div>`).join("");
  $$("#plist [data-i]").forEach(row => { const i = +row.dataset.i, p = C.products[i];
    row.querySelectorAll("[data-p]").forEach(el => el.oninput = el.onchange = () => { p[el.dataset.p] = el.type==="checkbox" ? el.checked : el.value; mark(); });
    row.querySelector("[data-img]").onclick = async () => { p.image = await pickImage(); mark(); products(); };
    row.querySelector("[data-del]").onclick = () => { if (confirm(`Remove "${p.name}"?`)) { C.products.splice(i,1); mark(); products(); stats(); } };
    row.querySelector("[data-up]").onclick = () => { if (i>0){ [C.products[i-1],C.products[i]] = [C.products[i],C.products[i-1]]; mark(); products(); } };
    row.querySelector("[data-down]").onclick = () => { if (i<C.products.length-1){ [C.products[i+1],C.products[i]] = [C.products[i],C.products[i+1]]; mark(); products(); } };
  });
}
$("#addp").onclick = () => { C.products.push({name:"New treat",category:"Cotton Candy",desc:"",price:"",image:"assets/img/cone.svg",featured:false}); mark(); products(); stats(); $("#plist .box:last-child input").focus(); };

/* calendar */
function cal(){
  const el = $("[data-adcal]"); const y = calMonth.getFullYear(), m = calMonth.getMonth();
  const first = new Date(y,m,1).getDay(), days = new Date(y,m+1,0).getDate(); const by = {}; C.events.forEach(e => (by[e.date] ||= []).push(e));
  let h = `<div class="card cal"><div class="cal-head"><button type="button" data-p>‹</button><h3>${MONTHS[m]} ${y}</h3><button type="button" data-n>›</button></div><div class="cal-grid">` + ["S","M","T","W","T","F","S"].map(x=>`<span class="dow">${x}</span>`).join("");
  for (let i=0;i<first;i++) h += `<span class="day empty"></span>`;
  for (let d=1; d<=days; d++){ const k = `${y}-${String(m+1).padStart(2,"0")}-${String(d).padStart(2,"0")}`; const ev = by[k]||[];
    h += `<button type="button" class="day ${ev.some(e=>!e.booked)?"pop":ev.length?"booked":""}" data-day="${k}" style="cursor:pointer">${d}</button>`; }
  h += `</div><p style="font-size:13px;color:var(--muted);margin-top:10px">Tap any day to add an event there.</p></div>`;
  el.innerHTML = h;
  el.querySelector("[data-p]").onclick = () => { calMonth.setMonth(m-1); cal(); }; el.querySelector("[data-n]").onclick = () => { calMonth.setMonth(m+1); cal(); };
  el.querySelectorAll("[data-day]").forEach(b => b.onclick = () => addEvent(b.dataset.day));
}
function events(){
  C.events.sort((a,b)=>a.date.localeCompare(b.date));
  const t = new Date().toISOString().slice(0,10);
  $("#elist").innerHTML = C.events.map((e,i) => `<div class="box ev f" data-i="${i}" ${e.date<t?'style="opacity:.55"':''}><div class="f">
  <div class="two"><label>Date<input type="date" data-e="date" value="${e.date}"></label><label>Time<input data-e="time" value="${esc(e.time)}" placeholder="10 AM – 4 PM"></label></div>
  <label>Event name<input data-e="title" value="${esc(e.title)}"></label><label>Where<input data-e="place" value="${esc(e.place)}" placeholder="Town or venue"></label>
  <label class="tog"><input type="checkbox" data-e="booked" ${e.booked?"checked":""}> Private booking (site shows "Booked", hides details)</label></div>
  <button class="ib" data-del title="Delete">🗑</button></div>`).join("");
  $$("#elist [data-i]").forEach(row => { const e = C.events[+row.dataset.i];
    row.querySelectorAll("[data-e]").forEach(el => el.onchange = el.oninput = () => { e[el.dataset.e] = el.type==="checkbox" ? el.checked : el.value; mark(); if (el.type!=="text") { cal(); stats(); } });
    row.querySelector("[data-del]").onclick = () => { C.events.splice(+row.dataset.i,1); mark(); events(); cal(); stats(); };
  });
}
function addEvent(date){ C.events.push({title:"Pop-up",date:date||new Date().toISOString().slice(0,10),time:"",place:"",booked:false}); mark(); events(); cal(); stats();
  const i = C.events.findIndex(e=>e.title==="Pop-up"&&e.date===date); const row = $(`#elist [data-i="${i}"]`); row?.scrollIntoView({behavior:"smooth",block:"center"}); row?.querySelector('[data-e="title"]').select(); }
$("#adde").onclick = () => addEvent();

/* photos */
function photos(){
  $("#pgrid").innerHTML = C.gallery.length ? C.gallery.map((g,i) => `<div class="box f" data-i="${i}"><img src="${esc(src(g.image))}" alt=""><input data-c value="${esc(g.caption)}" placeholder="Caption (optional)"><button class="btn sm" data-del type="button">Remove</button></div>`).join("") : `<p style="color:var(--muted)">No photos yet. Upload a few from your last event!</p>`;
  $$("#pgrid [data-i]").forEach(b => { const g = C.gallery[+b.dataset.i]; b.querySelector("[data-c]").oninput = e => { g.caption = e.target.value; mark(); }; b.querySelector("[data-del]").onclick = () => { C.gallery.splice(+b.dataset.i,1); mark(); photos(); stats(); }; });
}
$("#up").onchange = async e => { for (const f of e.target.files) C.gallery.unshift({image: await readImage(f), caption:""}); mark(); photos(); stats(); toast("Photos added. Hit <b>Save &amp; publish</b> to put them on the site."); };

/* tabs + save */
$$("[data-tab]").forEach(b => b.onclick = () => { $$("[data-tab]").forEach(x=>x.setAttribute("aria-selected", x===b)); $$("[data-panel]").forEach(p=>p.classList.toggle("on", p.dataset.panel===b.dataset.tab)); });
$("#save").onclick = () => { try { localStorage.setItem(KEY, JSON.stringify(C)); dirty = false; document.body.classList.remove("dirty");
  toast('Saved! See it on the <a href="../one-page/" target="_blank">one-pager</a>, <a href="../full/" target="_blank">full site</a> or <a href="../link/" target="_blank">link page</a>.'); }
  catch(e){ toast("That's a lot of photos for demo mode. Remove a few and try again (the live site has no such limit)."); } };
$("#reset").onclick = async () => { if (!confirm("Reset the demo to the starting content?")) return; localStorage.removeItem(KEY); await init(true); toast("Demo reset."); };
window.addEventListener("beforeunload", e => { if (dirty) { e.preventDefault(); e.returnValue = ""; } });

async function init(fresh){
  const local = !fresh && localStorage.getItem(KEY);
  C = local ? JSON.parse(local) : await (await fetch(ROOT+"content/site.json",{cache:"no-store"})).json();
  C.products ||= []; C.events ||= []; C.gallery ||= []; C.flavors ||= []; C.business ||= {};
  const t = new Date().toISOString().slice(0,10); const nx = C.events.filter(e=>e.date>=t).sort((a,b)=>a.date.localeCompare(b.date))[0];
  calMonth = nx ? new Date(nx.date+"T12:00") : new Date(); calMonth.setDate(1);
  dirty = false; document.body.classList.remove("dirty");
  bindFields(); products(); events(); cal(); photos(); stats();
}
init();
})();
