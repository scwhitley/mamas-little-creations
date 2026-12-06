import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import logos as L
from build import FONTS, ROOT, write
def concept(key, name, idea, prim, stack, icon, dark, mono, avatar, cup):
    return f'''<section class="concept" id="{key}"><div class="ch"><span class="k">Concept {key.upper()}</span><h2>{name}</h2><p>{idea}</p></div>
<div class="hero-logo">{prim}</div>
<div class="tiles">
<figure><div class="t light">{stack}</div><figcaption>Stacked</figcaption></figure>
<figure><div class="t sky">{icon}</div><figcaption>Icon / sticker</figcaption></figure>
<figure><div class="t dark">{dark}</div><figcaption>On dark</figcaption></figure>
<figure><div class="t light">{mono}</div><figcaption>One color (stamps, bags)</figcaption></figure>
<figure><div class="t phone"><div class="av">{avatar}</div><b>mamaslittlecreationsllc</b></div><figcaption>Instagram profile</figcaption></figure>
<figure><div class="t cupt"><div class="tubm"><div class="lbl">{cup}</div></div></div><figcaption>Tub label</figcaption></figure>
</div></section>'''

A = concept("a", "Cloud Cone", "A fluffy pink-and-blue cotton candy cloud on a striped cone, with a friendly rounded wordmark. Simple, readable from across a festival, and the cone works alone as an icon.",
    L.logo_a("h"), L.logo_a("s"), L.logo_a("i"), L.logo_a("s", dark=True), L.logo_a("h", mono="#3a2440"), L.logo_a("i"), L.logo_a("s"))
B = concept("b", "Sweet Stand Badge", "A round carnival badge: striped awning, cotton candy and a popcorn bag inside, name around the ring. Feels like a classic treat stand and shows both products at a glance.",
    L.logo_b("h"), L.logo_b("badge"), L.logo_b("badge"), L.logo_b("h", dark=True), L.logo_b("badge", mono="#3a2440"), L.logo_b("badge"), L.logo_b("badge"))
C = concept("c", "Sweetheart", "A heart-shaped cotton candy on a stick, with a warm script \"Mama's\". The most personal and boutique of the three, great for favors, weddings and gifting.",
    L.logo_c("h"), L.logo_c("s"), L.logo_c("i"), L.logo_c("s", dark=True), L.logo_c("h", mono="#3a2440"), L.logo_c("i"), L.logo_c("s"))
CSS = '''<style>
body{background:#fff8f1}
.lh{text-align:center;padding:50px 0 20px}.lh h1{font-size:clamp(38px,6vw,64px)}.lh p{color:var(--muted);max-width:640px;margin:12px auto 0;font-size:18px}
.jump{display:flex;gap:10px;justify-content:center;margin:20px 0 10px;flex-wrap:wrap}
.concept{background:#fff;border:3px solid var(--ink);border-radius:30px;box-shadow:0 8px 0 var(--ink);padding:34px;margin:40px 0}
.ch{display:grid;gap:6px;max-width:760px}.ch .k{font:800 13px var(--body);letter-spacing:.16em;text-transform:uppercase;color:var(--pink-d)}.ch h2{font-size:40px}.ch p{color:var(--muted)}
.hero-logo{display:grid;place-items:center;padding:40px 20px;margin:24px 0;border-radius:22px;background:radial-gradient(500px 220px at 50% 50%,#ffe3f0,#fff8f1)}
.hero-logo svg{width:min(560px,100%);height:auto}
.tiles{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.tiles figure{margin:0}.tiles figcaption{font:700 14px var(--body);color:var(--muted);margin-top:8px;text-align:center}
.t{height:220px;border-radius:18px;display:grid;place-items:center;padding:22px;border:2px solid var(--line)}
.t svg{max-height:100%;max-width:100%;width:auto;height:100%}
.t.light{background:#fff}.t.sky{background:linear-gradient(160deg,#ffd6ea,#cdeeff)}.t.dark{background:#3a2440}
.t.phone{background:#fafafa;display:flex;flex-direction:column;gap:10px}.t.phone b{font:700 14px var(--body)}
.av{width:120px;height:120px;border-radius:50%;background:linear-gradient(160deg,#ffe3f0,#e4f4ff);display:grid;place-items:center;padding:14px;border:3px solid #ff7eb6;outline:3px solid #fff;outline-offset:-6px}.av svg{height:100%}
.t.cupt{background:#e4f4ff}
.tubm{width:150px;height:170px;background:#fff;border:3px solid var(--ink);border-radius:10px 10px 26px 26px;position:relative;display:grid;place-items:center;clip-path:polygon(0 0,100% 0,92% 100%,8% 100%)}
.tubm::before{content:"";position:absolute;top:0;left:0;right:0;height:16px;background:#7cc8f8;border-bottom:3px solid var(--ink)}
.lbl{width:104px;height:104px;display:grid;place-items:center}.lbl svg{height:100%}
.pick{background:var(--ink);color:#fff;border-radius:24px;padding:28px;margin:30px 0}.pick h2{font-size:30px;color:var(--butter)}.pick ul{margin:10px 0 0;padding-left:20px}.pick a{color:var(--butter)}
@media (max-width:760px){.tiles{grid-template-columns:1fr 1fr}.concept{padding:20px}}
</style>'''
write("logo/index.html", f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Logo concepts | Mama's Little Creations</title><meta name="robots" content="noindex"><link rel="icon" href="../assets/img/favicon.svg">
{FONTS}<link rel="stylesheet" href="../assets/css/base.css">{CSS}</head><body>
<div class="concept-bar"><a class="back" href="../">← All concepts</a>Logo concepts for Mama's Little Creations, made by <a href="https://distortedbrands.com/web/">Distorted Web</a></div>
<main class="wrap"><header class="lh"><p class="eyebrow">New logo · 3 directions</p><h1>A logo as sweet as the treats</h1>
<p>Three directions for Mama's Little Creations, each shown the way it would really be used: on the stand, on Instagram and on a cotton candy tub.</p>
<div class="jump"><a class="btn sm" href="#a">A · Cloud Cone</a><a class="btn sm" href="#b">B · Sweet Stand Badge</a><a class="btn sm" href="#c">C · Sweetheart</a></div></header>
{A}{B}{C}
<section class="pick"><h2>Next step: pick a favorite</h2><ul><li><b>Logo Set ($60):</b> your favorite concept, refined, with stacked, horizontal and icon versions.</li><li><b>Full Logo Kit ($90):</b> all three concepts developed, every file type, a one-page brand guide and profile pictures.</li><li><b>Half off with a website</b> (Set $30, Kit $45).</li></ul><p style="margin-top:12px">The website concepts show Concept A, but any of these drops right in.</p></section>
</main><footer class="credit">Designed by <a href="https://distortedbrands.com/web/">Distorted Web</a> · Websites that cut through.</footer></body></html>''')
print("logo built")
