import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import logos as L
from build import FONTS, write
PV = {
 "link": '<i style="left:40%;top:14px;width:20%;height:30px"></i><i style="left:25%;top:56px;width:50%;height:16px"></i><i style="left:25%;top:80px;width:50%;height:16px"></i><i style="left:25%;top:104px;width:50%;height:16px"></i>',
 "one": '<i style="left:12px;top:12px;right:12px;height:14px"></i><i style="left:12px;top:40px;width:48%;height:56px"></i><i style="right:12px;top:36px;width:34%;height:70px;border-radius:50%"></i><i style="left:12px;top:110px;width:28%;height:22px"></i>',
 "full": '<i style="left:12px;top:12px;right:12px;height:14px"></i><i style="left:12px;top:30px;right:12px;height:10px;background:repeating-linear-gradient(90deg,#ff7eb6 0 14px,#fff 14px 28px)"></i><i style="left:12px;top:52px;right:12px;height:40px"></i><i style="left:12px;top:102px;width:22%;height:34px"></i><i style="left:28%;top:102px;width:22%;height:34px"></i><i style="left:52%;top:102px;width:22%;height:34px"></i><i style="left:76%;top:102px;width:20%;height:34px"></i>',
}
def opt(href, color, pv, tag, title, items, go):
    lis = "".join(f"<li>{x}</li>" for x in items)
    return f'<a class="opt" href="{href}" style="--c:{color}"><div class="pv">{pv}</div><span class="tag">{tag}</span><h2>{title}</h2><ul>{lis}</ul><span class="go">{go}</span></a>'
html = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Mama's Little Creations | Website concepts</title><meta name="description" content="Website, dashboard and logo concepts for Mama's Little Creations."><meta name="robots" content="noindex">
<meta name="theme-color" content="#ff7eb6"><link rel="icon" href="assets/img/favicon.svg">
{FONTS}<link rel="stylesheet" href="assets/css/base.css">
<style>
body{{background:linear-gradient(175deg,#ffe3f0 0,#fff8f1 420px)}}
.hero{{text-align:center;padding:46px 0 30px}}.hero .logo{{height:170px;display:flex;justify-content:center;margin-bottom:14px}}
.hero h1{{font-size:clamp(36px,6vw,64px)}}.hero h1 span{{color:var(--pink)}}.hero .lead{{max-width:620px;margin:16px auto 0;color:var(--muted);font-size:18px}}
.grid{{display:grid;gap:22px;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));padding-bottom:26px}}
.opt{{display:flex;flex-direction:column;gap:10px;padding:22px;background:#fff;border-radius:24px;text-decoration:none;border:3px solid var(--ink);box-shadow:0 6px 0 var(--ink);transition:transform .15s}}
.opt:hover{{transform:translateY(-4px)}}
.opt .pv{{height:150px;border-radius:16px;background:linear-gradient(135deg,var(--c),#3a2440);position:relative;overflow:hidden}}
.pv i{{position:absolute;background:#fff;border-radius:8px;opacity:.92}}
.opt h2{{font-size:32px}}.opt .tag{{font:800 13px var(--body);letter-spacing:.12em;text-transform:uppercase;color:var(--pink-d)}}
.opt ul{{margin:0;padding-left:20px;color:var(--muted);font-size:15px}}.opt .go{{margin-top:auto;font:700 17px var(--display)}}.opt .go::after{{content:" →"}}
h2.sec{{font-size:30px;text-align:center;margin:26px 0 18px}}
.note{{max-width:780px;margin:10px auto 20px;padding:18px 22px;border:2px dashed #e3c9d6;border-radius:18px;color:var(--muted);font-size:15px;background:rgba(255,255,255,.7)}}.note b{{color:var(--ink)}}.note p+p{{margin-top:8px}}
</style></head><body>
<div class="concept-bar">Website concepts for Mama's Little Creations, made by <a href="https://distortedbrands.com/web/">Distorted Web</a></div>
<main class="wrap">
<header class="hero"><span class="logo">{L.logo_a("s")}</span><p class="eyebrow">Mobile cotton candy &amp; popcorn · North Carolina</p>
<h1>Three sweet ways to get <span>online</span></h1>
<p class="lead">Each option shows your treats, a live events calendar so customers can find you, and a booking form for parties. All three are run from one easy dashboard you can update from your phone.</p></header>
<section class="grid" aria-label="Website options">
{opt("link/", "#ff7eb6", PV["link"], "Link page · from $100", "Link page", ["Perfect for your Instagram and Facebook bio", "Book, text, menu and next pop-ups in one tap", "Calendar and booking form in pop-ups"], "Open the link page")}
{opt("one-page/", "#7cc8f8", PV["one"], "One-page site · from $200", "One-page site", ["Menu, flavors, calendar, photos and booking on one scroll", "Pink days show where to find you, striped days show booked dates", "FAQ answers the usual party questions"], "Open the one-pager")}
{opt("full/", "#c9a8ff", PV["full"], "Full website · from $300", "Full website", ["Home, Menu, Events, Photos and Book pages", "Carnival-stand look with a striped awning", "Booking page checks availability next to the form"], "Open the full site")}
</section>
<h2 class="sec">Plus</h2>
<section class="grid" aria-label="Extras">
{opt("admin/", "#ffd35c", '<i style="left:12px;top:12px;bottom:12px;width:26%"></i><i style="left:34%;top:12px;right:12px;height:22px"></i><i style="left:34%;top:44px;right:12px;height:40px"></i><i style="left:34%;top:94px;right:12px;height:40px"></i>', "Dashboard add-on · +$150", "Your own dashboard", ["Add products, change prices and swap in photos", "Post pop-ups and block booked dates on the calendar", "Upload event photos from your phone. Try it live!"], "Try the dashboard")}
{opt("logo/", "#ff7eb6", '<i style="left:50%;top:50%;width:70px;height:70px;border-radius:50%;transform:translate(-50%,-50%)"></i><i style="left:14%;top:50%;width:40px;height:40px;border-radius:50%;transform:translateY(-50%);opacity:.6"></i><i style="right:14%;top:50%;width:40px;height:40px;border-radius:50%;transform:translateY(-50%);opacity:.6"></i>', "Logo · Set $60 · Kit $90 · half off with a site", "New logo concepts", ["Three directions: Cloud Cone, Sweet Stand Badge, Sweetheart", "Shown on Instagram, on a tub label and on dark", "Sites show Concept A, any of them drops in"], "See the logos")}
</section>
<div class="note"><p><b>What's real:</b> business name, phone number, Instagram and Facebook links, and the treats you sell (cotton candy cones, tubs and push pops, popcorn buckets and tubs) for schools, churches, festivals, corporate events and parties.</p>
<p><b>Placeholders to swap:</b> prices, flavor list, event dates and the illustrations. Send us real photos, prices and your upcoming dates, or add them yourself in the dashboard.</p></div>
</main><footer class="credit">Designed by <a href="https://distortedbrands.com/web/">Distorted Web</a> · Websites that cut through.</footer></body></html>'''
write("index.html", html)
print("chooser built")
