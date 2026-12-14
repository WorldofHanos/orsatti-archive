"""Render og/people/<slug>.png (1200x630 share cards for the person pages): the full portrait on black,
the person's name, and the white logo. Called by build_og.py."""
import base64, pathlib
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).parent
OUT = pathlib.Path(__file__).parent / 'og' / 'people'
PEOPLE = [  # slug, display name, portrait
 ('ernie-orsatti', 'Ernie Orsatti', 'photos/ernie-portrait.jpg'),
 ('ernie-f-orsatti', 'Ernie F. Orsatti', 'photos/ernie-f.jpg'),
 ('frank-h-orsatti', 'Frank H. Orsatti', 'photos/frank-h-orsatti-portrait.jpg'),
 ('inez-gorman', 'Inez Gorman', 'photos/fam-inez-fox-1936.jpg'),
 ('ken-orsatti', 'Ken Orsatti', 'photos/ken-orsatti-portrait.jpg'),
 ('noon-orsatti', 'Noon Orsatti', 'photos/noon.jpg'),
 ('rowbie-orsatti', 'Rowbie Orsatti', 'photos/rowbie.jpg'),
 ('vic-orsatti', 'Vic Orsatti', 'photos/victor-orsatti.png'),
]
def b64(p):
    p = R / p; mt = 'image/png' if p.suffix == '.png' else 'image/jpeg'
    return f'data:{mt};base64,' + base64.b64encode(p.read_bytes()).decode()
LOGO = b64('logo.png')
def _size(path):
    import struct
    d = (R / path).read_bytes()
    if d[:8] == b'\x89PNG\r\n\x1a\n':
        return struct.unpack('>II', d[16:24])
    i = 2
    while i < len(d):
        if d[i] != 0xFF: i += 1; continue
        m = d[i+1]
        if m in (0xC0,0xC1,0xC2,0xC3,0xC5,0xC6,0xC7,0xC9,0xCA,0xCB,0xCD,0xCE,0xCF):
            h, w = struct.unpack('>HH', d[i+5:i+9]); return w, h
        if m in (0xD8, 0x01) or 0xD0 <= m <= 0xD7: i += 2; continue
        i += 2 + struct.unpack('>H', d[i+2:i+4])[0]
    raise ValueError(path)
def fit(photo):
    w, h = _size(photo)
    k = min(480 / w, 550 / h)
    return round(w * k), round(h * k)
def html(name, photo):
    size = 64 if len(name) <= 14 else 56
    return f'''<html><head><link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,600;1,400&family=Inter:wght@300;400;500&display=swap" rel="stylesheet"><style>
html,body{{margin:0;width:1200px;height:630px;background:#000;color:#f3eee4;font-family:'Playfair Display',serif;overflow:hidden}}
.wrap{{display:flex;height:630px}}
.left{{width:560px;height:630px;display:flex;align-items:center;justify-content:center}}
.left img{{max-width:480px;max-height:550px;width:auto;height:auto;display:block;border:1px solid rgba(201,164,92,.55);box-shadow:0 6px 22px rgba(0,0,0,.8)}}
.right{{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding-right:30px}}
.right img{{height:120px;display:block}}
h1{{font-weight:400;font-size:{size}px;margin:34px 0 0;letter-spacing:.5px}}
.rule{{width:220px;height:1px;margin-top:26px;background:linear-gradient(90deg,transparent,#c9a45c 30%,#c9a45c 70%,transparent);position:relative}}
.rule:after{{content:'';position:absolute;left:50%;top:-3px;width:7px;height:7px;background:#c9a45c;transform:translateX(-50%) rotate(45deg)}}
</style></head><body><div class="wrap"><div class="left"><img src="{b64(photo)}" style="width:{fit(photo)[0]}px;height:{fit(photo)[1]}px"></div>
<div class="right"><img src="{LOGO}"><h1>{name}</h1><div class="rule"></div></div></div></body></html>'''
def main():
    OUT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1200, 'height': 630})
        for slug, name, photo in PEOPLE:
            pg.set_content(html(name, photo), wait_until='networkidle'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(600)
            pg.screenshot(path=str(OUT / f'{slug}.png'))
        b.close()
    print('og/people: rendered', len(PEOPLE), 'person share cards')

if __name__ == '__main__':
    main()
