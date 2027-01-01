"""Render personal LinkedIn document carousels (1080x1350 pages) to PNG and PDF."""
import sys
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

D = Path(__file__).parent
F = D / "node_modules/@fontsource"
OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)

BG, INK, MUTED, ACC, ACC_SOFT = "#F5EFE6", "#1C1917", "#6B625A", "#9D174D", "#F3D9E3"
NAME = "Ganiyat Olajumoke Ajala · Founder, Worsship"

CSS = f"""
@font-face {{ font-family: 'Serif'; src: url('file://{F}/dm-serif-display/files/dm-serif-display-latin-400-normal.woff2'); }}
@font-face {{ font-family: 'Serif'; font-style: italic; src: url('file://{F}/dm-serif-display/files/dm-serif-display-latin-400-italic.woff2'); }}
@font-face {{ font-family: 'Inter'; font-weight: 400; src: url('file://{F}/inter/files/inter-latin-400-normal.woff2'); }}
@font-face {{ font-family: 'Inter'; font-weight: 600; src: url('file://{F}/inter/files/inter-latin-600-normal.woff2'); }}
@font-face {{ font-family: 'Inter'; font-weight: 800; src: url('file://{F}/inter/files/inter-latin-800-normal.woff2'); }}
* {{ box-sizing: border-box; margin: 0; }}
body {{ width: 1080px; height: 1350px; background: {BG}; color: {INK}; font-family: 'Inter', sans-serif; }}
.page {{ width: 1080px; height: 1350px; padding: 96px 96px 80px; display: flex; flex-direction: column; position: relative; }}
.kicker {{ font-size: 26px; font-weight: 600; letter-spacing: 4px; text-transform: uppercase; color: {ACC}; }}
h1 {{ font-family: 'Serif'; font-weight: 400; font-size: 104px; line-height: 1.02; letter-spacing: -1px; }}
h2 {{ font-family: 'Serif'; font-weight: 400; font-size: 78px; line-height: 1.06; }}
p {{ font-size: 38px; line-height: 1.45; color: {INK}; }}
.muted {{ color: {MUTED}; }}
.em {{ font-family: 'Serif'; font-style: italic; color: {ACC}; }}
.rule {{ width: 96px; height: 8px; background: {ACC}; border-radius: 4px; }}
.foot {{ position: absolute; left: 96px; right: 96px; bottom: 64px; display: flex; justify-content: space-between; font-size: 24px; color: {MUTED}; font-weight: 600; }}
.card {{ background: #FFFFFF; border-radius: 28px; padding: 44px 48px; box-shadow: 0 2px 0 rgba(28,25,23,0.06); }}
.pill {{ display: inline-block; padding: 14px 30px; border-radius: 999px; font-size: 34px; font-weight: 800; }}
.grow {{ flex: 1; }}
.stack > * + * {{ margin-top: 36px; }}
.bar {{ height: 44px; border-radius: 10px; background: {ACC}; }}
.barlabel {{ font-size: 26px; font-weight: 600; color: {MUTED}; width: 250px; flex: 0 0 250px; }}
.row {{ display: flex; align-items: center; gap: 24px; }}
"""


def page(body, n, total):
    return f"""<div class="page">{body}<div class="foot"><span>{NAME}</span><span>{n} / {total}</span></div></div>"""


def heart():
    return f'<svg width="120" height="110" viewBox="0 0 24 22"><path d="M12 21s-9-5.6-9-12A5 5 0 0 1 12 6a5 5 0 0 1 9 3c0 6.4-9 12-9 12z" fill="{ACC}"/></svg>'


AMEN = [
    f"""<div class="kicker">Notes from building Worsship</div><div class="grow"></div>
<div class="stack"><div class="rule"></div><h1>Every product carries values.</h1>
<p class="muted" style="font-size:44px">The only question is whether you chose them on purpose.</p></div><div class="grow"></div>""",
    f"""<div class="kicker">Two buttons, two meanings</div><div class="grow"></div>
<div class="stack"><div class="card"><p class="muted" style="font-size:30px;font-weight:600">A LIKE SAYS</p><h2 style="margin-top:14px">"I enjoyed this."</h2></div>
<div class="card" style="background:{ACC_SOFT}"><p style="font-size:30px;font-weight:600;color:{ACC}">AN AMEN SAYS</p><h2 style="margin-top:14px">"I receive this. <span class="em">I'm standing with you.</span>"</h2></div></div><div class="grow"></div>""",
    f"""<div class="kicker">The choice</div><div class="grow"></div>
<div class="stack"><h2>When someone shares a prayer, a testimony or a hard-won lesson, "like" isn't always the right word.</h2>
<div class="row" style="gap:40px;margin-top:56px">{heart()}<span class="pill" style="background:{ACC};color:#fff;font-size:48px;padding:20px 44px">Amen</span></div>
<p class="muted">So every video in the feed has both.</p></div><div class="grow"></div>""",
    f"""<div class="kicker">Same thinking, in the comments</div><div class="grow"></div>
<div class="stack"><div class="card"><h2 style="font-size:60px">A short, chosen set of reactions.</h2><p class="muted" style="margin-top:16px">Not everything on the keyboard.</p></div>
<div class="card"><h2 style="font-size:60px">One reaction per person, per comment.</h2></div>
<p style="font-size:44px">Closer to a <span class="em">church foyer</span> than a comment war.</p></div><div class="grow"></div>""",
    f"""<div class="kicker">Your turn</div><div class="grow"></div>
<div class="stack"><div class="rule"></div><h1 style="font-size:92px">What small feature in your product says the most about your values?</h1>
<p class="muted">Tell me in the comments.</p></div><div class="grow"></div>""",
]

BARS_SEQ = "".join(
    f'<div class="row"><span class="barlabel">Step {i+1}</span><div style="flex:1;position:relative;height:44px"><div class="bar" style="position:absolute;left:{i*16.6}%;width:16%"></div></div></div>'
    for i in range(6))
BARS_PAR = (f'<div class="row"><span class="barlabel">Profile</span><div style="flex:1;position:relative;height:44px"><div class="bar" style="position:absolute;left:0;width:16%"></div></div></div>'
            + "".join(f'<div class="row"><span class="barlabel">Data {i+1}</span><div style="flex:1;position:relative;height:44px"><div class="bar" style="position:absolute;left:16.6%;width:16%;opacity:0.75"></div></div></div>' for i in range(5)))

MS = [
    f"""<div class="kicker">Building from Nigeria</div><div class="grow"></div>
<div class="stack"><h1 style="font-size:220px;color:{ACC}">600 ms</h1><h2>What building from Lagos taught me about distance.</h2></div><div class="grow"></div>""",
    f"""<div class="kicker">Every request travels</div><div class="grow"></div>
<div class="stack"><div class="row" style="justify-content:space-between;margin:20px 0 40px">
<div class="card" style="text-align:center;width:330px"><p style="font-size:64px">📱</p><p style="font-weight:800">Phone</p><p class="muted" style="font-size:30px">Lagos</p></div>
<svg width="170" height="60" viewBox="0 0 170 60"><path d="M4 30 H150" stroke="{ACC}" stroke-width="6" stroke-dasharray="14 10"/><path d="M146 14 L166 30 L146 46" fill="none" stroke="{ACC}" stroke-width="6"/></svg>
<div class="card" style="text-align:center;width:330px"><p style="font-size:64px">🗄️</p><p style="font-weight:800">Database</p><p class="muted" style="font-size:30px">Europe</p></div></div>
<h2>Each trip takes time. When a page needs several, <span class="em">one after another</span>, people feel it as a slow app.</h2></div><div class="grow"></div>""",
    f"""<div class="kicker">Before</div><div class="grow"></div>
<div class="stack"><h2>Our profile page asked for its data in six steps, each waiting for the last.</h2>
<div class="card stack" style="margin-top:48px">{BARS_SEQ}</div><p class="muted" style="font-size:26px">Illustration, not to scale.</p></div><div class="grow"></div>""",
    f"""<div class="kicker">After</div><div class="grow"></div>
<div class="stack"><h2>Fetch the profile first, then <span class="em">everything else at the same time.</span></h2>
<div class="card stack" style="margin-top:48px">{BARS_PAR}</div><p class="muted" style="font-size:26px">Illustration, not to scale.</p></div><div class="grow"></div>""",
    f"""<div class="kicker">The result</div><div class="grow"></div>
<div class="stack"><div class="rule"></div><h1>Roughly 600 ms off every profile load.</h1>
<p class="muted" style="font-size:42px">On a busy mobile network, that's the difference between an app that feels alive and one you give up on.</p></div><div class="grow"></div>""",
    f"""<div class="kicker">Your turn</div><div class="grow"></div>
<div class="stack"><div class="rule"></div><h1 style="font-size:92px">What's the smallest change that made the biggest difference to your users?</h1>
<p class="muted">Tell me in the comments.</p></div><div class="grow"></div>""",
]

DOCS = {"small-features-big-values": AMEN, "six-hundred-milliseconds": MS}

with sync_playwright() as pw:
    b = pw.chromium.launch()
    for name, pages in DOCS.items():
        files = []
        for i, body in enumerate(pages, 1):
            html = f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{page(body, i, len(pages))}</body></html>"
            tmp = OUT / f"{name}-{i}.html"
            tmp.write_text(html)
            pg = b.new_page(viewport={"width": 1080, "height": 1350})
            pg.goto("file://" + str(tmp))
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(300)
            png = OUT / f"{name}-{i}.png"
            pg.screenshot(path=str(png))
            pg.close()
            tmp.unlink()
            files.append(png)
        ims = [Image.open(f).convert("RGB") for f in files]
        ims[0].save(OUT / f"{name}.pdf", save_all=True, append_images=ims[1:], resolution=144, quality=90)
    b.close()
print("ok")
