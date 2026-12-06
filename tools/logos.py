"""Logo concepts for Mama's Little Creations (inline SVG; fonts come from the page)."""
import itertools
_n = itertools.count()
INK = "#3a2440"; PINK = "#ff7eb6"; PINK2 = "#ffb3d6"; BLUE = "#7cc8f8"; LILAC = "#c9a8ff"; BUTTER = "#ffd35c"; CREAM = "#fff8f1"

def _grad(i, a, b, c=None):
    stops = f'<stop offset="0" stop-color="{a}"/>' + (f'<stop offset=".55" stop-color="{b}"/><stop offset="1" stop-color="{c}"/>' if c else f'<stop offset="1" stop-color="{b}"/>')
    return f'<linearGradient id="g{i}" x1="0" y1="0" x2="1" y2="1">{stops}</linearGradient>'

# ---------- Concept A: Cloud Cone ----------
def mark_a(mono=None, line=INK):
    i = next(_n)
    f1 = "#fff" if mono else f"url(#g{i})"; f2 = "#fff" if mono else BLUE; cone = "#fff" if mono else "#fff3e0"
    stripe = mono or PINK
    return f'''<g><defs>{_grad(i, PINK2, PINK, LILAC)}</defs>
<path d="M38 74 L50 128 L62 74 Z" fill="{cone}" stroke="{line}" stroke-width="4.5" stroke-linejoin="round"/>
<path d="M42 86 L58 83 M45 100 L56 98 M47 113 L53 112" stroke="{stripe}" stroke-width="4.5" stroke-linecap="round"/>
<g stroke="{line}" stroke-width="4.5"><circle cx="50" cy="44" r="30" fill="{f1}"/><circle cx="28" cy="56" r="18" fill="{f1}"/><circle cx="73" cy="54" r="19" fill="{f2}"/><circle cx="50" cy="64" r="18" fill="{f1}"/></g>
{'' if mono else '<g fill="#fff" opacity=".75"><circle cx="40" cy="30" r="5"/><circle cx="50" cy="22" r="2.6"/><circle cx="78" cy="48" r="3"/></g>'}</g>'''

def logo_a(layout="h", dark=False, mono=None):
    ink = mono or ("#fff" if dark else INK)
    sub = mono or (PINK2 if dark else "#e2558f")
    m = mark_a(mono=mono, line=ink if not mono else mono) if mono else mark_a(line=INK if not dark else "#fff")
    if layout == "h":
        return f'''<svg viewBox="0 0 430 140" role="img" aria-label="Mama's Little Creations"><g transform="translate(6,4)">{m}</g>
<text x="112" y="78" font-family="Fredoka" font-weight="700" font-size="64" fill="{ink}" letter-spacing="-1">Mama’s</text>
<text x="115" y="112" font-family="Nunito" font-weight="900" font-size="21" letter-spacing="4.2" fill="{sub}">LITTLE CREATIONS</text></svg>'''
    if layout == "s":
        return f'''<svg viewBox="0 0 300 250" role="img" aria-label="Mama's Little Creations"><g transform="translate(100,0)">{m}</g>
<text x="150" y="196" text-anchor="middle" font-family="Fredoka" font-weight="700" font-size="58" fill="{ink}" letter-spacing="-1">Mama’s</text>
<text x="150" y="230" text-anchor="middle" font-family="Nunito" font-weight="900" font-size="19" letter-spacing="3.8" fill="{sub}">LITTLE CREATIONS</text></svg>'''
    return f'<svg viewBox="-4 -4 108 140" role="img" aria-label="Mama\'s Little Creations">{m}</svg>'

# ---------- Concept B: Sweet Stand badge ----------
def logo_b(layout="badge", dark=False, mono=None):
    i = next(_n)
    ink = mono or INK; ring = mono or ("#fff" if dark else CREAM)
    p = mono or PINK; b = mono or BLUE; y = mono or BUTTER
    fillw = "none" if mono else "#fff"
    stripes = "".join(f'<path d="M{50+k*20} 92 L{60+k*20} 92 L{60+k*20} 62 L{50+k*20} 62 Z" fill="{p if k%2==0 else fillw}"/>' for k in range(10))
    badge = f'''<defs><path id="arcB{i}" d="M58 150 A92 92 0 0 0 242 150"/><path id="arcT{i}" d="M66 150 A84 84 0 0 1 234 150"/><clipPath id="cl{i}"><circle cx="150" cy="150" r="74"/></clipPath></defs>
<circle cx="150" cy="150" r="120" fill="{ring if not mono else 'none'}" stroke="{ink}" stroke-width="6"/>
<circle cx="150" cy="150" r="76" fill="{mono and 'none' or '#eaf7ff'}" stroke="{ink}" stroke-width="5"/>
<g clip-path="url(#cl{i})">{stripes}<path d="M70 92 Q80 104 90 92 Q100 104 110 92 Q120 104 130 92 Q140 104 150 92 Q160 104 170 92 Q180 104 190 92 Q200 104 210 92 Q220 104 230 92" fill="none" stroke="{ink}" stroke-width="4"/>
<path d="M74 62 H226" stroke="{ink}" stroke-width="4"/>
<g transform="translate(96,108) scale(.42)" stroke="{ink}" stroke-width="10" stroke-linejoin="round"><path d="M78 150 L100 250 L122 150 Z" fill="{mono and 'none' or '#fff3e0'}"/><circle cx="100" cy="100" r="58" fill="{p}"/><circle cx="62" cy="118" r="32" fill="{p}"/><circle cx="140" cy="114" r="34" fill="{b}"/></g>
<g transform="translate(150,124) scale(.36)" stroke="{ink}" stroke-width="11" stroke-linejoin="round"><g fill="{mono and 'none' or '#fff6d8'}"><circle cx="70" cy="88" r="26"/><circle cx="104" cy="72" r="28"/><circle cx="136" cy="88" r="24"/></g><path d="M40 108 H160 L146 230 H54 Z" fill="{fillw}"/><path d="M60 112 L66 226 M100 112 V226 M140 112 L134 226" stroke="{p}" stroke-width="16"/></g></g>
<text font-family="Fredoka" font-weight="700" font-size="25" letter-spacing="3" fill="{ink if not dark or mono else INK}"><textPath href="#arcT{i}" startOffset="50%" text-anchor="middle">MAMA’S LITTLE</textPath></text>
<text font-family="Fredoka" font-weight="700" font-size="25" letter-spacing="3" fill="{ink if not dark or mono else INK}"><textPath href="#arcB{i}" startOffset="50%" text-anchor="middle" dominant-baseline="hanging">CREATIONS</textPath></text>
<g fill="{y}" stroke="{ink}" stroke-width="3"><path d="M44 150 l5 -10 l5 10 l-5 10z"/><path d="M246 150 l5 -10 l5 10 l-5 10z"/></g>'''
    if layout == "badge":
        return f'<svg viewBox="22 22 256 256" role="img" aria-label="Mama\'s Little Creations">{badge}</svg>'
    # horizontal: badge + wordmark
    tc = "#fff" if dark else INK
    return f'''<svg viewBox="0 0 640 200" role="img" aria-label="Mama's Little Creations"><g transform="translate(-6,-6) scale(.7)">{badge}</g>
<text x="214" y="96" font-family="Fredoka" font-weight="700" font-size="60" fill="{mono or tc}">Mama’s Little</text>
<text x="216" y="148" font-family="Fredoka" font-weight="500" font-size="40" fill="{mono or (PINK2 if dark else '#e2558f')}" letter-spacing="1">Creations</text>
<text x="218" y="178" font-family="Nunito" font-weight="800" font-size="15" letter-spacing="3" fill="{mono or (BLUE if dark else '#2f7fc1')}">COTTON CANDY · POPCORN</text></svg>'''

# ---------- Concept C: Sweetheart script ----------
def mark_c(mono=None, line=INK):
    i = next(_n)
    f = "#fff" if mono else f"url(#g{i})"
    return f'''<g><defs>{_grad(i, PINK2, PINK, BLUE)}</defs>
<path d="M50 96 V132" stroke="{mono or BUTTER}" stroke-width="7" stroke-linecap="round"/>
<path d="M50 96 V132" stroke="{line}" stroke-width="2" stroke-linecap="round" opacity="{0 if mono else .35}"/>
<path d="M50 96 C20 76 4 58 8 38 C12 16 38 10 50 30 C62 10 88 16 92 38 C96 58 80 76 50 96 Z" fill="{f}" stroke="{line}" stroke-width="4.5" stroke-linejoin="round"/>
<path d="M30 46 C36 34 52 38 50 50 C48 60 64 62 70 50" fill="none" stroke="{line if mono else '#fff'}" stroke-width="5" stroke-linecap="round" opacity="{1 if mono else .85}"/></g>'''

def logo_c(layout="h", dark=False, mono=None):
    ink = mono or ("#fff" if dark else INK)
    acc = mono or (PINK if not dark else PINK2)
    m = mark_c(mono=mono, line=ink)
    if layout == "h":
        return f'''<svg viewBox="0 0 470 150" role="img" aria-label="Mama's Little Creations"><g transform="translate(8,6)">{m}</g>
<text x="114" y="84" font-family="Pacifico" font-size="58" fill="{acc}">Mama’s</text>
<text x="118" y="126" font-family="Fredoka" font-weight="600" font-size="31" fill="{ink}" letter-spacing=".5">little creations</text>
<g fill="{mono or BLUE}"><circle cx="362" cy="44" r="5"/><circle cx="380" cy="30" r="3.5"/></g><circle cx="392" cy="52" r="4" fill="{mono or BUTTER}"/></svg>'''
    if layout == "s":
        return f'''<svg viewBox="0 0 320 270" role="img" aria-label="Mama's Little Creations"><g transform="translate(110,0)">{m}</g>
<text x="160" y="206" text-anchor="middle" font-family="Pacifico" font-size="54" fill="{acc}">Mama’s</text>
<text x="160" y="248" text-anchor="middle" font-family="Fredoka" font-weight="600" font-size="29" fill="{ink}">little creations</text></svg>'''
    return f'<svg viewBox="0 0 100 140" role="img" aria-label="Mama\'s Little Creations">{m}</svg>'
