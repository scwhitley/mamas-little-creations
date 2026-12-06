"""Builds every page. Run: python3 tools/build.py (from the repo root)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from logos import logo_a, logo_b, logo_c, mark_a, mark_c
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&family=Nunito:wght@400;600;800;900&family=Pacifico&display=swap">'
NAME = "Mama's Little Creations"

def head(title, root, extra_css="", desc="Fresh-spun cotton candy and popcorn for events across North Carolina."):
    return f'''<!doctype html>
<html lang="en" data-root="{root}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><meta name="robots" content="noindex">
<meta name="theme-color" content="#ff7eb6">
<link rel="icon" href="{root}assets/img/favicon.svg">
{FONTS}
<link rel="stylesheet" href="{root}assets/css/base.css">{extra_css}
</head>
<body>
<div class="concept-bar"><a class="back" href="{root}">← All concepts</a>Website concept for {NAME}, made by <a href="https://distortedbrands.com/web/">Distorted Web</a></div>
'''

def foot(root):
    return f'''<footer class="credit">Designed by <a href="https://distortedbrands.com/web/">Distorted Web</a> · Websites that cut through.</footer>
<script src="{root}assets/js/site.js"></script>
</body></html>'''

BOOK_FORM = '''<form class="form" name="booking" method="POST" data-netlify="true" netlify-honeypot="company">
<input type="hidden" name="form-name" value="booking"><p hidden><label>Leave blank <input name="company"></label></p>
<div class="two"><label>Your name<input name="name" required autocomplete="name"></label><label>Phone<input name="phone" type="tel" required autocomplete="tel"></label></div>
<div class="two"><label>Event date<input name="date" type="date" required></label><label>Guests (about)<input name="guests" type="number" min="1" placeholder="75"></label></div>
<label>Type of event<select name="type"><option>Birthday or private party</option><option>School or PTA</option><option>Church event</option><option>Corporate or team event</option><option>Festival or fair</option><option>Fundraiser or party favors</option><option>Something else</option></select></label>
<div><b style="font-size:14px">What should we bring?</b><div class="checks" style="margin-top:6px"><label><input type="checkbox" name="treats" value="Cotton candy" checked> Cotton candy</label><label><input type="checkbox" name="treats" value="Popcorn"> Popcorn</label><label><input type="checkbox" name="treats" value="Pre-packed favors"> Pre-packed favors</label></div></div>
<label>Where, and anything else?<textarea name="notes" rows="3" placeholder="City or venue, start time, favorite flavors..."></textarea></label>
<button class="btn pink" type="submit">Send booking request</button>
</form>'''

def dialog(id_, title, body):
    return f'<dialog id="{id_}"><button class="x" aria-label="Close">×</button><div class="in"><h3>{title}</h3>{body}</div></dialog>'

def write(path, html):
    p = os.path.join(ROOT, path); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(html)

# ---------------------------------------------------------------- favicon
open(os.path.join(ROOT, "assets/img/favicon.svg"), "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="-4 -4 108 140">' + mark_a() + '</svg>')

# ---------------------------------------------------------------- link page
LINK_CSS = '''<style>
body{background:linear-gradient(170deg,#ffd6ea 0%,#e9dcff 45%,#cdeeff 100%);min-height:100vh}
.lp{max-width:480px;margin:0 auto;padding:34px 18px 10px;text-align:center;position:relative}
.cloud{position:fixed;border-radius:50%;background:#fff;opacity:.55;filter:blur(2px);z-index:-1}
.lp .logo{height:150px;display:flex;justify-content:center;margin-bottom:8px}
.lp .tag{color:var(--muted);font-weight:700;margin:4px auto 16px;max-width:340px}
.ann{display:inline-block;background:var(--butter);border:2px solid var(--ink);border-radius:999px;padding:6px 14px;font:600 14px var(--display);margin-bottom:18px}
.links{display:grid;gap:14px}.links .btn{width:100%;padding:17px;font-size:18px}
.next{margin:26px 0 8px;text-align:left}.next h2{font-size:22px;margin-bottom:10px;text-align:center}
.socials{display:flex;justify-content:center;gap:14px;margin:22px 0 6px}
.socials a{width:54px;height:54px;border-radius:50%;background:#fff;border:3px solid var(--ink);display:grid;place-items:center;box-shadow:0 4px 0 var(--ink)}
.socials svg{width:24px;height:24px}
#menu .products{grid-template-columns:1fr 1fr;gap:12px}#menu .product{padding:10px}#menu .product h3{font-size:16px}#menu .product p{display:none}
</style>'''
IG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>'
FB = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M14 8h3V4h-3c-2.8 0-4.5 1.8-4.5 4.6V11H7v4h2.5v7h4v-7h3l.5-4h-3.5V8.8c0-.5.3-.8.8-.8z"/></svg>'
PH = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2"/></svg>'
write("link/index.html", head(f"{NAME} | Links", "../", LINK_CSS) + f'''
<span class="cloud" style="width:220px;height:120px;left:-60px;top:120px"></span><span class="cloud" style="width:260px;height:140px;right:-80px;top:420px"></span><span class="cloud" style="width:200px;height:110px;left:10%;bottom:40px"></span>
<main class="lp">
<div class="logo">{logo_a("s")}</div>
<p class="tag" data-biz="tagline">Fresh-spun cotton candy and popcorn for every celebration</p>
<div class="ann" data-announce><span></span></div>
<nav class="links">
<a class="btn pink" href="#" data-open="book">🎉 Book us for your event</a>
<a class="btn" href="#" data-open="menu">🍭 Treats &amp; flavors</a>
<a class="btn" href="#" data-open="cal">📅 Where we'll be next</a>
<a class="btn blue" href="#" data-sms>💬 Text us</a>
</nav>
<section class="next"><h2>Catch us at</h2><div class="events" data-upcoming="2" data-public></div></section>
<div class="socials"><a data-ig aria-label="Instagram" target="_blank" rel="noopener">{IG}</a><a data-fb aria-label="Facebook" target="_blank" rel="noopener">{FB}</a><a data-tel aria-label="Call">{PH}</a></div>
</main>
{dialog("book", "Book the treat stand", BOOK_FORM)}
{dialog("menu", "Treats &amp; flavors", '<div class="products" data-products></div><h4 style="margin:18px 0 10px">Flavors</h4><div class="flavors" data-flavors></div>')}
{dialog("cal", "Where we'll be", '<div data-calendar></div>')}
''' + foot("../"))

# ---------------------------------------------------------------- one-page
OP_CSS = '''<style>
.nav{position:sticky;top:0;z-index:20;background:rgba(255,248,241,.92);backdrop-filter:blur(8px);border-bottom:2px solid var(--line)}
.nav .wrap{display:flex;align-items:center;justify-content:space-between;gap:16px;height:76px}
.nav .logo{height:56px}.nav nav{display:flex;gap:22px;align-items:center}.nav nav a{text-decoration:none;font:600 16px var(--display)}
.hero{position:relative;overflow:hidden;background:radial-gradient(600px 400px at 85% 30%,#ffd6ea,transparent 70%),radial-gradient(500px 360px at 70% 85%,#d4efff,transparent 70%)}
.hero .wrap{display:grid;grid-template-columns:1.1fr .9fr;gap:30px;align-items:center;padding:60px 0 80px}
.hero h1{font-size:clamp(44px,6.4vw,80px);letter-spacing:-1.5px}.hero h1 em{font-style:normal;color:var(--pink)}
.hero p.lead{font-size:20px;color:var(--muted);margin:18px 0 28px;max-width:520px}
.hero .ctas{display:flex;gap:14px;flex-wrap:wrap}
.hero .art{position:relative;height:440px}
.hero .art img{position:absolute;filter:drop-shadow(0 12px 18px rgba(58,36,64,.18))}
.hero .art .a1{width:58%;left:6%;top:0;transform:rotate(-8deg)}.hero .art .a2{width:44%;right:0;top:34%;transform:rotate(9deg)}.hero .art .a3{width:30%;left:0;bottom:0;transform:rotate(-4deg)}
.ann{background:var(--ink);color:#fff;text-align:center;padding:10px;font:600 16px var(--display)}
section.s{padding:80px 0}section.s h2{font-size:clamp(34px,4.6vw,52px);margin:8px 0 14px}.s .intro{color:var(--muted);max-width:620px;font-size:18px;margin-bottom:34px}
.center{text-align:center}.center .intro{margin-left:auto;margin-right:auto}
.wave{display:block;width:100%;height:60px}
.blue-bg{background:var(--blue-l)}.pink-bg{background:var(--pink-l)}
.where{display:grid;grid-template-columns:1.2fr .8fr;gap:28px;align-items:start}
.svc{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px}
.svc li{display:flex;align-items:center;gap:14px;background:#fff;border:3px solid var(--ink);border-radius:18px;padding:16px 18px;font:600 18px var(--display);box-shadow:0 5px 0 var(--ink)}
.svc li span{font-size:28px}
.bookgrid{display:grid;grid-template-columns:.9fr 1.1fr;gap:34px;align-items:start}
.bookgrid .card{padding:26px}
.steps{display:grid;gap:16px;margin-top:20px}.steps div{display:grid;grid-template-columns:44px 1fr;gap:12px;align-items:start}.steps b{width:44px;height:44px;border-radius:50%;background:var(--butter);border:3px solid var(--ink);display:grid;place-items:center;font:700 18px var(--display)}
.faq details{background:#fff;border:2px solid var(--line);border-radius:16px;padding:16px 20px;margin-bottom:10px}.faq summary{font:600 19px var(--display);cursor:pointer}.faq p{margin-top:8px;color:var(--muted)}
.foot{background:var(--ink);color:#fff;padding:50px 0}.foot .wrap{display:flex;flex-wrap:wrap;gap:30px;justify-content:space-between;align-items:center}.foot .logo{height:70px}.foot a{color:var(--butter)}
@media (max-width:860px){.hero .wrap,.where,.bookgrid{grid-template-columns:1fr}.hero .art{height:320px}.nav nav a:not(.btn){display:none}}
</style>'''
WAVE = lambda c1, c2: f'<svg class="wave" viewBox="0 0 1440 60" preserveAspectRatio="none" style="background:{c1}"><path d="M0 30 Q120 0 240 30 T480 30 T720 30 T960 30 T1200 30 T1440 30 V60 H0Z" fill="{c2}"/></svg>'
write("one-page/index.html", head(NAME, "../", OP_CSS) + f'''
<header class="nav"><div class="wrap"><a class="logo" href="#top" aria-label="Home">{logo_a("h")}</a>
<nav><a href="#treats">Treats</a><a href="#events">Events</a><a href="#gallery">Photos</a><a class="btn pink sm" href="#book">Book us</a></nav></div></header>
<div class="ann" data-announce><span></span></div>
<section class="hero" id="top"><div class="wrap"><div>
<p class="eyebrow">Mobile cotton candy &amp; popcorn · <span data-biz="area">North Carolina</span></p>
<h1>Spun fresh. <em>Served sweet.</em></h1>
<p class="lead" data-biz="about">Family-owned treat stand serving fresh-spun cotton candy and hot popcorn at events across North Carolina.</p>
<div class="ctas"><a class="btn pink" href="#book">Book us for your event</a><a class="btn" href="#events">Find us this week</a></div></div>
<div class="art" aria-hidden="true"><img class="a1" src="../assets/img/cone.svg" alt=""><img class="a2" src="../assets/img/popcorn.svg" alt=""><img class="a3" src="../assets/img/pushpop.svg" alt=""></div></div></section>
{WAVE("transparent","#e4f4ff")}
<section class="s blue-bg center" id="treats"><div class="wrap"><p class="eyebrow">The menu</p><h2>Treats we spin &amp; pop</h2><p class="intro">Every order is made fresh at the stand. Mix flavors, grab a favor tub for later, or add popcorn for the salty crowd.</p>
<div class="products" data-products></div>
<h3 style="font-size:28px;margin:46px 0 16px">Flavors on the wheel</h3><div class="flavors" data-flavors></div></div></section>
{WAVE("#e4f4ff","#fff8f1")}
<section class="s" id="events"><div class="wrap"><p class="eyebrow">Calendar</p><h2>Where to find us</h2><p class="intro">Pink days are public pop-ups you can visit. Striped days are already booked, so pick another date for your event.</p>
<div class="where"><div data-calendar></div><div><h3 style="font-size:24px;margin-bottom:14px">Coming up</h3><div class="events" data-upcoming="4"></div></div></div></div></section>
<section class="s pink-bg"><div class="wrap center"><p class="eyebrow">Who we serve</p><h2>Bring the stand to you</h2><p class="intro">We set up a bright, family-friendly booth and spin on the spot. Indoors or out.</p><ul class="svc" data-services></ul></div></section>
<section class="s" id="gallery"><div class="wrap"><p class="eyebrow">Photos</p><h2>Sweet moments</h2><p class="intro">Snapshots from the stand. Tag us on Instagram so we can share yours!</p><div class="gallery" data-gallery="8"></div></div></section>
<section class="s blue-bg" id="book"><div class="wrap bookgrid"><div><p class="eyebrow">Booking</p><h2>Book the treat stand</h2><p class="intro" style="margin-bottom:0">Tell us about your event and we'll text you a quote.</p>
<div class="steps"><div><b>1</b><p><strong>Send the form.</strong> Date, guest count and what you'd like.</p></div><div><b>2</b><p><strong>Get your quote.</strong> We reply within one business day.</p></div><div><b>3</b><p><strong>We show up and spin.</strong> You enjoy the party.</p></div></div>
<p style="margin-top:22px">Rather talk? <a data-tel href="#"><b data-biz="phone">(919) 249-8711</b></a></p></div>
<div class="card">{BOOK_FORM}</div></div></section>
<section class="s faq"><div class="wrap" style="max-width:800px"><p class="eyebrow">Questions</p><h2>Good to know</h2>
<details><summary>How far do you travel?</summary><p>We're based in the Raleigh area and serve events across North Carolina. Travel outside the Triangle may add a small fee.</p></details>
<details><summary>Do you need power?</summary><p>One standard outlet within 50 feet is perfect. For outdoor events without power, let us know in the form.</p></details>
<details><summary>Can we order favors without the stand?</summary><p>Yes! Pre-packed cotton candy tubs make great party, wedding and school favors. Just pick "Pre-packed favors" on the form.</p></details>
<details><summary>How far ahead should we book?</summary><p>Two to four weeks is ideal, and spring weekends fill up fast. Check the calendar for open dates.</p></details></div></section>
<footer class="foot"><div class="wrap"><span class="logo">{logo_a("h", dark=True)}</span><div><p>Call or text <a data-tel href="#" data-biz="phone">(919) 249-8711</a></p><p>Serving <span data-biz="area">North Carolina</span></p><p><a data-ig target="_blank" rel="noopener">Instagram</a> · <a data-fb target="_blank" rel="noopener">Facebook</a></p></div></div></footer>
''' + foot("../"))

# ---------------------------------------------------------------- full site
FULL_CSS = '<link rel="stylesheet" href="../assets/css/full.css">'
PAGES = [("index.html","Home"),("menu/","Menu"),("events/","Events"),("gallery/","Photos")]
def full_page(slug, title, body, root):
    navs = "".join(f'<a href="{root}full/{p if p!="index.html" else ""}" {"aria-current=page" if p==slug else ""}>{t}</a>' for p,t in PAGES)
    return head(f"{title} | {NAME}" if title!="Home" else NAME, root, FULL_CSS.replace("../", root)) + f'''
<div class="topbar"><div class="wrap"><span>📍 <span data-biz="area">North Carolina</span></span><span><a data-tel href="#">📞 <span data-biz="phone">(919) 249-8711</span></a> · <a data-ig target="_blank" rel="noopener">Instagram</a> · <a data-fb target="_blank" rel="noopener">Facebook</a></span></div></div>
<header class="fh"><div class="wrap"><a class="logo" href="{root}full/" aria-label="Home">{logo_a("h")}</a><nav>{navs}<a class="btn pink sm" href="{root}full/book/">Book us</a></nav></div></header>
<div class="awning" aria-hidden="true"></div>
{body}
<footer class="ff"><div class="wrap"><div><span class="logo">{logo_a("s", dark=True)}</span></div>
<div><h4>Visit</h4><p>Pop-ups across <span data-biz="area">North Carolina</span></p><p><a href="{root}full/events/">See the calendar →</a></p></div>
<div><h4>Contact</h4><p><a data-tel href="#" data-biz="phone">(919) 249-8711</a></p><p><a data-ig target="_blank" rel="noopener">Instagram</a> · <a data-fb target="_blank" rel="noopener">Facebook</a></p></div>
<div><h4>Book</h4><p>Parties, schools, churches, festivals and more.</p><p><a class="btn butter sm" href="{root}full/book/">Request a date</a></p></div></div>
<p class="legal">© 2026 Mama's Little Creations LLC</p></footer>
''' + foot(root)

write("full/index.html", full_page("index.html", "Home", f'''
<section class="fhero"><div class="wrap"><div class="txt"><span class="pill" data-announce><span></span></span>
<h1>The sweetest stop at <span>every event.</span></h1>
<p data-biz="tagline">Fresh-spun cotton candy and popcorn for every celebration</p>
<div class="ctas"><a class="btn pink" href="book/">Book the stand</a><a class="btn" href="events/">Find us next</a></div></div>
<div class="stand" aria-hidden="true"><div class="win"><img src="../assets/img/cone.svg" alt=""><img src="../assets/img/popcorn.svg" alt=""></div><div class="sign">TREATS</div></div></div></section>
<section class="band"><div class="wrap three"><div><b>Spun on the spot</b><p>Fresh cotton candy, made in front of you.</p></div><div><b>Hot popcorn</b><p>Buckets and tubs, popped at the stand.</p></div><div><b>We come to you</b><p>Schools, churches, parties and festivals.</p></div></div></section>
<section class="fs"><div class="wrap"><div class="sh"><h2>Crowd favorites</h2><a href="menu/">Full menu →</a></div><div class="products" data-products="featured" data-limit="4"></div></div></section>
<section class="fs alt"><div class="wrap split"><div><h2>Next pop-ups</h2><p class="sub">Come say hi and grab a cone.</p><div class="events" data-upcoming="3" data-public></div><p style="margin-top:16px"><a class="btn sm" href="events/">Open the calendar</a></p></div>
<div class="quote card"><h3>Planning a party?</h3><p>Tell us the date and guest count, and we'll text you a quote within one business day.</p><a class="btn pink" href="book/">Start a booking</a><ul class="svc" data-services></ul></div></div></section>
<section class="fs"><div class="wrap"><div class="sh"><h2>From the stand</h2><a href="gallery/">All photos →</a></div><div class="gallery" data-gallery="4"></div></div></section>
''', "../"))

write("full/menu/index.html", full_page("menu/", "Menu", '''
<section class="ph-head"><div class="wrap"><h1>Menu</h1><p>Made fresh at every event. Ask about bulk pricing for favors and fundraisers.</p></div></section>
<section class="fs"><div class="wrap"><h2 class="cat-h">🍭 Cotton candy</h2><div class="products" data-products="Cotton Candy"></div>
<h2 class="cat-h">🍿 Popcorn</h2><div class="products" data-products="Popcorn"></div>
<h2 class="cat-h">🎨 Flavors</h2><p class="sub">Mix any two on one cone. Flavors rotate with the seasons.</p><div class="flavors" data-flavors style="justify-content:flex-start"></div></div></section>
''', "../../"))

write("full/events/index.html", full_page("events/", "Events", '''
<section class="ph-head"><div class="wrap"><h1>Events calendar</h1><p>Pink days are public pop-ups. Striped days are booked. Everything else is open for your event.</p></div></section>
<section class="fs"><div class="wrap split"><div data-calendar></div><div><h2 style="font-size:28px;margin-bottom:14px">Coming up</h2><div class="events" data-upcoming="6"></div>
<div class="card" style="padding:20px;margin-top:20px"><h3>See an open date?</h3><p class="sub">Grab it before it's gone.</p><a class="btn pink sm" href="../book/">Book that date</a></div></div></div></section>
''', "../../"))

write("full/gallery/index.html", full_page("gallery/", "Photos", '''
<section class="ph-head"><div class="wrap"><h1>Photos</h1><p>Smiles, sugar clouds and setups from events around North Carolina.</p></div></section>
<section class="fs"><div class="wrap"><div class="gallery" data-gallery="24"></div></div></section>
''', "../../"))

write("full/book/index.html", full_page("book/", "Book us", f'''
<section class="ph-head"><div class="wrap"><h1>Book the treat stand</h1><p>Two to four weeks ahead is ideal. We reply within one business day.</p></div></section>
<section class="fs"><div class="wrap split"><div class="card" style="padding:26px">{BOOK_FORM}</div>
<div><h2 style="font-size:28px;margin-bottom:12px">Check availability</h2><div data-calendar></div>
<div class="faq-mini"><h3>Good to know</h3><p><b>Power:</b> one outlet within 50 ft, or tell us if there's none.</p><p><b>Travel:</b> Triangle area included; farther trips may add a small fee.</p><p><b>Favors:</b> pre-packed tubs for parties, weddings and schools.</p></div></div></div></section>
''', "../../"))
print("built")
