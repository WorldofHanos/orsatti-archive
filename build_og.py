"""Render og-v2.png (1200x630 share image, Option C "poster wall") chosen by the user on Dec 14, 2026.
The white logo and title sit in the centre, with whole film posters on each side.
The old og.png is kept in place for anything that still references it, but it is no longer regenerated.
The "films & series" count comes from data.json. The image is re-rendered only when that count changes
or og-v2.png is missing. Needs Playwright; if it is not installed the build continues and the existing image is kept."""
import json, os, base64, pathlib
HERE = pathlib.Path(__file__).parent
OUT = HERE / 'og-v2.png'
D = json.load(open(HERE / 'data.json'))
S = D['boxOfficeSummary']
films = S['films'] + S['tvShows']
sf = HERE / 'og-v2-stats.json'
if OUT.exists() and sf.exists() and json.load(open(sf)) == {'films': films} and not os.environ.get('OG_FORCE'):
    print('og-v2.png: up to date', films)
else:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print('og-v2.png: Playwright not installed, kept existing image (run with /workspace/.pwvenv/bin/python to refresh)')
    else:
        def b64(p):
            p = HERE / p; mt = 'image/png' if p.suffix == '.png' else 'image/jpeg'
            return f'data:{mt};base64,' + base64.b64encode(p.read_bytes()).decode()
        LOGO = b64('logo.png')
        left = ['posters/tt0014341.jpg', 'posters/tt0062765.jpg', 'posters/tt0349205.jpg', 'posters/648-the-incredible-hulk.jpg']
        right = ['posters/tt12263384.jpg', 'posters/66732-stranger-things.jpg', 'posters/tt20969586.jpg', 'posters/tt1228987.jpg']
        def grid(ps, cls=''):
            return f'<div class="pg {cls}">' + ''.join(f'<img class="po" src="{b64(p)}">' for p in ps) + '</div>'
        body = (grid(left) + '<div class="fade l"></div>' + grid(right, 'rt') + '<div class="fade r"></div>'
                + f'<div class="panel"><img src="{LOGO}" style="height:118px"><h1>The Orsatti<br>Film Archive</h1>'
                '<div class="rule" style="width:230px;margin:20px auto"></div>'
                f'<div class="tag gold it">A Hollywood Family Since 1923</div><div class="sub">{films} films &amp; series</div></div>')
        html = f'''<html><head><link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,600;1,400&family=Inter:wght@300;400;500&display=swap" rel="stylesheet"><style>
html,body{{margin:0;width:1200px;height:630px;background:#000;color:#f3eee4;font-family:'Playfair Display',serif;overflow:hidden;position:relative}}
.gold{{color:#c9a45c}}.it{{font-style:italic}}
.rule{{height:1px;background:linear-gradient(90deg,transparent,#c9a45c 30%,#c9a45c 70%,transparent);position:relative}}
.rule:after{{content:'';position:absolute;left:50%;top:-3px;width:7px;height:7px;background:#c9a45c;transform:translateX(-50%) rotate(45deg)}}
img{{display:block}}
.pg{{position:absolute;left:22px;top:12px;display:grid;grid-template-columns:repeat(2,196px);grid-template-rows:repeat(2,298px);gap:10px}}
.rt{{left:auto;right:14px}}
.po{{width:196px;height:294px;object-fit:contain;align-self:center;justify-self:center;border-radius:3px;box-shadow:0 4px 14px rgba(0,0,0,.7)}}
.fade{{position:absolute;top:0;width:560px;height:630px}}
.fade.l{{left:0;background:linear-gradient(90deg,rgba(0,0,0,.15),rgba(0,0,0,.45) 50%,#000 92%)}}
.fade.r{{right:0;background:linear-gradient(270deg,rgba(0,0,0,.15),rgba(0,0,0,.45) 50%,#000 92%)}}
.panel{{position:absolute;left:50%;top:0;transform:translateX(-50%);width:440px;height:630px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;background:radial-gradient(ellipse at center,#000 58%,rgba(0,0,0,.92) 72%,rgba(0,0,0,0) 100%)}}
h1{{font-weight:400;font-size:64px;line-height:1.08;margin:24px 0 0}}.tag{{font-size:25px}}
.sub{{font-family:Inter,sans-serif;font-size:13px;letter-spacing:3px;text-transform:uppercase;color:#c9a45c;margin-top:30px}}
</style></head><body>{body}</body></html>'''
        with sync_playwright() as p:
            b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1200, 'height': 630}, device_scale_factor=1)
            pg.set_content(html, wait_until='networkidle'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(800)
            pg.screenshot(path=str(OUT)); b.close()
        json.dump({'films': films}, open(sf, 'w'))
        print('og-v2.png: rendered', films)

# Person-page share cards (approved Dec 14, 2026)
try:
    import build_og_people
    build_og_people.main()
except ImportError:
    print('og/people: Playwright not installed, kept existing person share cards')
