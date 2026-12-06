import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from logos import mark_a
from build import FONTS, ROOT, write
CSS = '''<style>
body{background:#f6f1f7}
.adm{display:grid;grid-template-columns:240px 1fr;min-height:calc(100vh - 34px)}
.side{background:var(--ink);color:#fff;padding:22px 16px;display:flex;flex-direction:column;gap:6px}
.side .brand{display:flex;gap:10px;align-items:center;margin-bottom:20px}.side .brand svg{width:40px;height:52px}.side .brand b{font:700 18px var(--display);line-height:1.1}.side .brand small{display:block;font:600 12px var(--body);opacity:.7}
.side button{all:unset;cursor:pointer;padding:11px 14px;border-radius:12px;font:600 16px var(--display);display:flex;gap:10px}
.side button[aria-selected=true]{background:var(--pink)}.side button:hover:not([aria-selected=true]){background:rgba(255,255,255,.08)}
.side .views{margin-top:auto;display:grid;gap:6px;font-size:14px}.side .views a{color:var(--butter)}
.main{padding:28px 34px 60px;max-width:1000px}
.top{display:flex;justify-content:space-between;align-items:center;gap:14px;margin-bottom:6px;flex-wrap:wrap}.top h1{font-size:34px}
.demo{background:#fff4cf;border:2px dashed #e0b93a;border-radius:14px;padding:10px 14px;font-size:14px;margin:12px 0 22px}
.panel{display:none}.panel.on{display:block}
.box{background:#fff;border-radius:18px;padding:20px;box-shadow:0 4px 18px rgba(58,36,64,.07);margin-bottom:16px}
.row{display:grid;grid-template-columns:110px 1fr auto;gap:16px;align-items:start}
.thumb{width:110px;height:110px;border-radius:14px;background:var(--blue-l);display:grid;place-items:center;overflow:hidden;position:relative;cursor:pointer;border:2px dashed #c7b6cf}
.thumb img{width:100%;height:100%;object-fit:contain}.thumb img.photo{object-fit:cover}
.thumb span{position:absolute;bottom:4px;left:4px;right:4px;background:rgba(58,36,64,.8);color:#fff;font-size:11px;font-weight:800;border-radius:6px;text-align:center;padding:2px}
.f{display:grid;gap:10px}.f .two{display:grid;grid-template-columns:1fr 1fr;gap:10px}.f .three{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px}
.f label{display:grid;gap:4px;font-weight:800;font-size:13px;color:var(--muted)}
.f input,.f select,.f textarea{font:inherit;font-size:15px;padding:9px 12px;border-radius:10px;border:2px solid #e4d9e8;color:var(--ink);background:#fff}
.f input:focus,.f textarea:focus,.f select:focus{outline:none;border-color:var(--pink)}
.tog{display:flex!important;grid-template-columns:none;align-items:center;gap:8px;color:var(--ink)!important;font-size:14px!important}
.acts{display:flex;flex-direction:column;gap:6px}.ib{all:unset;cursor:pointer;width:34px;height:34px;border-radius:10px;background:#f3ecf5;display:grid;place-items:center;font-size:16px}.ib:hover{background:#ffe3f0}
.add{all:unset;cursor:pointer;display:block;text-align:center;padding:16px;border:3px dashed #d9c8e0;border-radius:18px;font:600 17px var(--display);color:var(--muted);width:100%;box-sizing:border-box}.add:hover{border-color:var(--pink);color:var(--pink-d)}
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-bottom:16px}.stats .box{margin:0}.stats b{font:700 34px var(--display);display:block;color:var(--pink-d)}
.calwrap{display:grid;grid-template-columns:1fr 1fr;gap:16px;align-items:start}
.calwrap .card{box-shadow:none;border-width:2px}
.ev{display:grid;grid-template-columns:1fr auto;gap:10px;align-items:start}
.pgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:14px}
.pgrid .box{padding:10px;margin:0}.pgrid img{width:100%;aspect-ratio:1;object-fit:cover;border-radius:12px}
.toast{position:fixed;right:20px;bottom:20px;background:var(--ink);color:#fff;padding:14px 18px;border-radius:14px;font-weight:700;transform:translateY(120px);transition:transform .25s;z-index:60}.toast.show{transform:none}.toast a{color:var(--butter)}
.savebar{position:sticky;top:0;z-index:5;background:#f6f1f7;padding:10px 0}
.dirty .btn.pink{animation:pulse 1.2s infinite}@keyframes pulse{50%{box-shadow:0 4px 0 var(--ink),0 0 0 6px rgba(255,126,182,.35)}}
@media (max-width:820px){.adm{grid-template-columns:1fr}.side{flex-direction:row;overflow:auto;padding:10px}.side .brand,.side .views{display:none}.main{padding:18px}.row{grid-template-columns:80px 1fr}.row .acts{flex-direction:row;grid-column:1/-1}.thumb{width:80px;height:80px}.calwrap,.f .two,.f .three,.stats{grid-template-columns:1fr}}
</style>'''

HTML = f'''<!doctype html>
<html lang="en" data-root="../"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Dashboard | Mama's Little Creations</title><meta name="robots" content="noindex"><link rel="icon" href="../assets/img/favicon.svg">
{FONTS}<link rel="stylesheet" href="../assets/css/base.css">{CSS}</head>
<body>
<div class="concept-bar"><a class="back" href="../">← All concepts</a>Admin dashboard demo for Mama's Little Creations, made by <a href="https://distortedbrands.com/web/">Distorted Web</a></div>
<div class="adm">
<aside class="side" role="tablist">
<div class="brand"><svg viewBox="-4 -4 108 140">{mark_a(line="#fff")}</svg><b>Mama's Little<br>Creations<small>Site dashboard</small></b></div>
<button role="tab" aria-selected="true" data-tab="home">🏠 Overview</button>
<button role="tab" data-tab="products">🍭 Products</button>
<button role="tab" data-tab="calendar">📅 Calendar</button>
<button role="tab" data-tab="photos">📸 Photos</button>
<button role="tab" data-tab="info">✏️ Business info</button>
<div class="views">See your changes on:<a href="../link/" target="_blank">Link page ↗</a><a href="../one-page/" target="_blank">One-page site ↗</a><a href="../full/" target="_blank">Full website ↗</a></div>
</aside>
<main class="main">
<div class="savebar"><div class="top"><h1 id="ttl">Hi there! 👋</h1><div style="display:flex;gap:10px"><button class="btn sm" id="reset" type="button">Reset demo</button><button class="btn pink sm" id="save" type="button">Save &amp; publish</button></div></div></div>
<p class="demo"><b>Demo mode:</b> try anything. Changes save in this browser only, so open any of the three site concepts afterward to see them. On the live site, <b>Save &amp; publish</b> updates the website for everyone in about a minute, behind a private login.</p>

<section class="panel on" data-panel="home">
<div class="stats"><div class="box"><b id="s-prod">0</b>products on the menu</div><div class="box"><b id="s-ev">0</b>upcoming dates</div><div class="box"><b id="s-ph">0</b>photos in the gallery</div></div>
<div class="box"><h3 style="margin-bottom:8px">What you can do here</h3><ul style="margin:0;padding-left:20px;color:var(--muted)"><li><b>Products:</b> add a new treat, change prices, swap in a real photo, pick what shows on the home page.</li><li><b>Calendar:</b> post where you'll pop up next, or block a date once a party is booked.</li><li><b>Photos:</b> upload event pictures straight from your phone.</li><li><b>Business info:</b> change your tagline, phone, flavors or the announcement banner.</li></ul></div>
<div class="box f"><label>Announcement banner (shows across the top of the site)<input data-k="business.announcement"></label></div>
</section>

<section class="panel" data-panel="products"><div id="plist"></div><button class="add" id="addp" type="button">+ Add a product</button>
<div class="box f" style="margin-top:16px"><label>Flavors (one per line)<textarea id="flavors" rows="6"></textarea></label></div></section>

<section class="panel" data-panel="calendar"><div class="calwrap"><div data-adcal></div><div><div id="elist"></div><button class="add" id="adde" type="button">+ Add a date</button></div></div></section>

<section class="panel" data-panel="photos"><div class="box"><label class="btn blue" style="cursor:pointer">📤 Upload photos<input type="file" accept="image/*" multiple id="up" hidden></label> <span style="color:var(--muted);margin-left:10px">Tip: you can pick several at once from your phone.</span></div><div class="pgrid" id="pgrid"></div></section>

<section class="panel" data-panel="info"><div class="box f">
<label>Business name<input data-k="business.name"></label><label>Tagline<input data-k="business.tagline"></label>
<label>About (one short paragraph)<textarea data-k="business.about" rows="4"></textarea></label>
<div class="two"><label>Phone<input data-k="business.phone"></label><label>Email<input data-k="business.email" type="email"></label></div>
<label>Service area<input data-k="business.area"></label>
<div class="two"><label>Instagram link<input data-k="business.instagram"></label><label>Facebook link<input data-k="business.facebook"></label></div></div></section>
</main></div>
<div class="toast" id="toast"></div>
<input type="file" accept="image/*" id="pick" hidden>
<script src="admin.js"></script>
</body></html>'''
write("admin/index.html", HTML)
print("admin built")
