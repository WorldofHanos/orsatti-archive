"""Static SEO layer: per-person pages, crawlable index summary, JSON-LD, sitemap, robots.
Uses only existing text from data.json. Called at the end of assemble.py."""
import json, re, html, datetime, os
SITE = 'https://orsattifilmarchive.com'
D = json.load(open('data.json'))
e = lambda s: html.escape(s or '', quote=True)
short = lambda n: n.split(' (')[0]
def slug(n): return re.sub(r'[^a-z0-9]+', '-', short(n).lower()).strip('-')
TITLE = 'Orsatti Family Film Archive | A Hollywood Family Since 1923'
OG_TITLE = 'The Orsatti Film Archive | A Hollywood Family Since 1923'  # homepage share/preview title (og:title, twitter:title)
DESC = ("The Orsattis, a Hollywood family since 1923: stunt work by Ernie, Frank H., Ernie F., Noon and "
        f"Rowbie Orsatti, Ken Orsatti of SAG, and {D['boxOfficeSummary']['films'] + D['boxOfficeSummary']['tvShows']} films and series.")
IMG = SITE + '/og.png'  # legacy share image, kept in place
OG_IMG = SITE + '/og-v2.png'  # Option C poster wall, approved Dec 14, 2026
OG_ALT = 'The Orsatti Film Archive logo surrounded by film posters'
HOME_DESC = 'A Hollywood family since 1923. Photos, milestones and credits across 410 films and series, from the silent era to today.'
today = datetime.date.today().isoformat()

def credits_for(p):
    out = []
    if p.get('films'):  # Inez: own filmography list
        for f in p['films']:
            out.append((f.get('year'), f.get('title'), f.get('role'), f.get('imdb'), 'movie'))
    s = short(p['name'])
    for f in D['films']:
        for c in f.get('credits', []):
            if c['person'].startswith(s):
                out.append((c.get('year') or f.get('year'), f['title'], c.get('role'), f.get('imdb'), f.get('type'), f.get('releaseDate') or ''))
    seen, res = set(), []
    for r in sorted(out, key=lambda r: (r[0] or 0, r[5] if len(r) > 5 else '', r[1] or '')):
        k = (r[0], r[1], r[2])
        if k not in seen: seen.add(k); res.append(r[:5])
    return res

def milestones_for(p):
    s = short(p['name'])
    return [m for m in D['milestones'] if s in m.get('title', '') or s in m.get('text', '')]

def link(u):
    if isinstance(u, dict): u = u.get('url') or u.get('source') or ''
    if not isinstance(u, str): return ''
    mm = re.match(r'^(.+?):\s+(https?://\S+)$', u)
    if mm:
        return f'<a href="{e(mm.group(2))}" rel="noopener" title="{e(mm.group(1))}">{e(re.sub(r"\s*\(.*\)$", "", mm.group(1)))}</a>'
    out = []
    for x in re.split(r';\s+', u):
        m2 = re.match(r'^(https?://\S+)\s*(.*)$', x.strip())
        if not m2: out.append(e(x)); continue
        host = re.sub(r'^https?://(www\.)?', '', m2.group(1)).split('/')[0]
        note = re.sub(r'^\((.*)\)$', r'\1', m2.group(2))
        out.append(f'<a href="{e(m2.group(1))}" rel="noopener"' + (f' title="{e(note)}"' if note else '') + f'>{e(host)}</a>')
    return '; '.join(out)

# Structured-data links to the family's public records (only IDs that exist and match the person).
EXT = {
    'Ernie Orsatti': ['https://en.wikipedia.org/wiki/Ernie_Orsatti', 'https://www.wikidata.org/wiki/Q5394666'],
    'Vic Orsatti': ['https://en.wikipedia.org/wiki/Victor_Orsatti', 'https://www.wikidata.org/wiki/Q7926210'],
    'Ken Orsatti (Alfred Kendall)': ['https://en.wikipedia.org/wiki/Ken_Orsatti', 'https://www.wikidata.org/wiki/Q16018873'],
    'Ernie F. Orsatti': ['https://www.wikidata.org/wiki/Q29509967'],
    'Noon Orsatti': ['https://www.wikidata.org/wiki/Q29481324'],
}
# Roles and dates exactly as the site already states them (bios / years lines).
JOBS = {
    'Al Orsatti': 'Talent agent',
    'Vic Orsatti': ['Talent agent', 'Film producer'],
    'Ernie Orsatti': ['Baseball player', 'Stunt double'],
    'Inez Gorman': 'Soprano',
    'Frank P. Orsatti (agent)': 'Talent agent',
    'Ernie F. Orsatti': ['Stunt performer', 'Stunt coordinator'],
    'Frank H. Orsatti (stuntman)': ['Stunt performer', 'Stunt coordinator', 'Second-unit director'],
    'Noon Orsatti': ['Stunt coordinator', 'Second-unit director'],
    'Rowbie Orsatti': ['Stunt performer', 'Actor', 'Stunt coordinator'],
    'Ken Orsatti (Alfred Kendall)': 'National executive director, Screen Actors Guild',
}
DATES = {
    'Vic Orsatti': ('1905-11-25', '1984-06-09'),
    'Ernie Orsatti': ('1902', '1968-09-04'),
    'Inez Gorman': ('1912-10-31', '1986-12-06'),
    'Ernie F. Orsatti': ('1940-02-13', '2020-09-12'),
    'Frank H. Orsatti (stuntman)': ('1942-02-26', '2004-12-23'),
    'Rowbie Orsatti': ('1991', None),
    'Ken Orsatti (Alfred Kendall)': ('1932-01-31', '2010-08-31'),
}
PURL = lambda n: f"{SITE}/people/{slug(n)}.html"
def ref(n): return {'@type': 'Person', 'name': short(n), 'url': PURL(n)}
# Family relationships as the site states them (relation lines / bios).
REL = {
    'Al Orsatti': {'sibling': ['Frank P. Orsatti (agent)', 'Vic Orsatti', 'Ernie Orsatti'], 'children': ['Ken Orsatti (Alfred Kendall)']},
    'Vic Orsatti': {'sibling': ['Ernie Orsatti', 'Frank P. Orsatti (agent)', 'Al Orsatti']},
    'Ernie Orsatti': {'sibling': ['Frank P. Orsatti (agent)', 'Vic Orsatti', 'Al Orsatti'], 'spouse': ['Inez Gorman'], 'children': ['Ernie F. Orsatti', 'Frank H. Orsatti (stuntman)']},
    'Inez Gorman': {'spouse': ['Ernie Orsatti'], 'children': ['Ernie F. Orsatti', 'Frank H. Orsatti (stuntman)']},
    'Frank P. Orsatti (agent)': {'sibling': ['Vic Orsatti', 'Ernie Orsatti', 'Al Orsatti']},
    'Ernie F. Orsatti': {'parent': ['Ernie Orsatti', 'Inez Gorman'], 'sibling': ['Frank H. Orsatti (stuntman)'], 'children': ['Noon Orsatti']},
    'Frank H. Orsatti (stuntman)': {'parent': ['Ernie Orsatti', 'Inez Gorman'], 'sibling': ['Ernie F. Orsatti']},
    'Noon Orsatti': {'parent': ['Ernie F. Orsatti'], 'children': ['Rowbie Orsatti']},
    'Rowbie Orsatti': {'parent': ['Noon Orsatti']},
    'Ken Orsatti (Alfred Kendall)': {'parent': ['Al Orsatti']},
}

def person_ld(p):
    n = p['name']
    ld = {'@type': 'Person', 'name': short(n), 'url': PURL(n)}
    if p.get('birthName'): ld['alternateName'] = p['birthName']
    ld['familyName'] = 'Gorman' if n == 'Inez Gorman' else 'Orsatti'
    first = (p.get('note') or '').split('\n')[0].strip()
    if first: ld['description'] = first
    elif p.get('relation'): ld['description'] = p['relation']
    if n in JOBS: ld['jobTitle'] = JOBS[n]
    b, d = DATES.get(n, (None, None))
    if b: ld['birthDate'] = b
    if d: ld['deathDate'] = d
    if p.get('photo'): ld['image'] = SITE + '/' + p['photo']
    same = ([p['imdb']] if p.get('imdb') else []) + EXT.get(n, [])
    if same: ld['sameAs'] = same
    for k, v in REL.get(n, {}).items():
        ld[k] = [ref(x) for x in v] if len(v) > 1 else ref(v[0])
    return ld

def org_sameas():
    out = [p['imdb'] for p in D['people'] if p.get('imdb')]
    order = ['Ernie Orsatti', 'Vic Orsatti', 'Ken Orsatti (Alfred Kendall)', 'Ernie F. Orsatti', 'Noon Orsatti']
    out += [u for n in order for u in EXT[n] if 'wikipedia.org' in u]
    out += [u for n in order for u in EXT[n] if 'wikidata.org' in u]
    return out

def _img_size(u):
    """(width, height) of a local image given its absolute site URL, or None."""
    import struct
    path = u[len(SITE) + 1:] if u.startswith(SITE + '/') else u
    try: d = open(path, 'rb').read()
    except OSError: return None
    if d[:8] == b'\x89PNG\r\n\x1a\n': return struct.unpack('>II', d[16:24])
    i = 2
    while i < len(d) - 9:
        if d[i] != 0xFF: i += 1; continue
        m = d[i+1]
        if m in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
            h, w = struct.unpack('>HH', d[i+5:i+9]); return w, h
        if m in (0xD8, 0x01) or 0xD0 <= m <= 0xD7: i += 2; continue
        i += 2 + struct.unpack('>H', d[i+2:i+4])[0]
    return None

def head(title, desc, url, img, ld, prefix='', alt=None, share_title=None, share_desc=None):
    share_desc = share_desc or desc
    share_title = share_title or title
    size = _img_size(img)
    dims = (f'<meta property="og:image:width" content="{size[0]}"><meta property="og:image:height" content="{size[1]}">' if size else '')
    dims += (f'<meta property="og:image:alt" content="{e(alt)}"><meta name="twitter:image:alt" content="{e(alt)}">' if alt else '')
    return (f'<title>{e(title)}</title><meta name="description" content="{e(desc)}"><meta name="robots" content="max-image-preview:large">'
            f'<link rel="canonical" href="{e(url)}">'
            f'<meta property="og:site_name" content="The Orsatti Film Archive"><meta property="og:type" content="website">'
            f'<meta property="og:title" content="{e(share_title)}"><meta property="og:description" content="{e(share_desc)}">'
            f'<meta property="og:url" content="{e(url)}"><meta property="og:image" content="{e(img)}">{dims}'
            f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(share_title)}">'
            f'<meta name="twitter:description" content="{e(share_desc)}"><meta name="twitter:image" content="{e(img)}">'
            f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>')

SHELL = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
{head}<link rel="icon" href="{pre}favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="48x48" href="{pre}favicon-48.png"><link rel="icon" type="image/png" sizes="96x96" href="{pre}favicon-96.png"><link rel="icon" type="image/png" sizes="192x192" href="{pre}favicon-192.png"><link rel="apple-touch-icon" sizes="180x180" href="{pre}apple-touch-icon.png"><link rel="manifest" href="{pre}site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,600;1,400&family=Inter:wght@300;400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{pre}styles.css"><link rel="stylesheet" href="{pre}seo.css"></head><body class="sp">
<div class="grain"></div>
<header class="sp-top"><a href="{pre}"><img src="{pre}logo.png" alt="Orsatti family crest – comedy and tragedy masks"></a><a class="sp-home" href="{pre}">The Orsatti Film Archive</a></header>
<main class="sp-main">{body}</main>
<footer><div class="deco"><span></span>◆<span></span></div><p class="sp-foot"><a href="{pre}">Explore the full timeline ›</a> · <a href="{pre}people/">The family</a></p></footer>
</body></html>
'''

def paras(t): return ''.join(f'<p>{e(x)}</p>' for x in (t or '').split('\n') if x.strip())

pages = []
for p in D['people']:
    s = slug(p['name']); url = f'{SITE}/people/{s}.html'
    first = (p.get('note') or '').split('\n')[0]
    desc = first if len(first) <= 160 else first[:157].rsplit(' ', 1)[0] + '…'
    title = f"{p['name']}{', ' + p['years'] if p.get('years') else ''} | The Orsatti Film Archive"
    card = f'og/people/{s}.png'
    if p.get('photo') and os.path.exists(card):
        img, alt = SITE + '/' + card, f"{short(p['name'])} portrait, The Orsatti Film Archive"
    else:
        img, alt = OG_IMG, OG_ALT
    b = '<article class="sp-person">'
    if p.get('photo'):
        b += f'<img class="sp-portrait" src="../{e(p["photo"])}" alt="{e(p.get("photoCaption") or p["name"])}">'
    b += '<div class="k">Family Member</div>' + f'<h1>{e(p["name"])}</h1>'
    if p.get('birthName'): b += f'<div class="sp-meta">Born {e(p["birthName"])}</div>'
    if p.get('relation'): b += f'<div class="sp-meta">{e(p["relation"])}</div>'
    if p.get('years'): b += f'<div class="sp-meta">{e(p["years"])}</div>'
    b += f'<div class="sp-bio">{paras(p.get("note"))}</div>'
    if p.get('imdb'): b += f'<p><a class="btn" href="{e(p["imdb"])}" rel="noopener">View on IMDb</a></p>'
    cr = credits_for(p)
    if cr:
        b += f'<h2>Credits in the archive ({len(cr)})</h2><ul class="sp-list">'
        for y, t, role, imdb, typ in cr:
            tt = f'<a href="{e(imdb)}" rel="noopener">{e(t)}</a>' if imdb else e(t)
            tag = ' <i>TV</i>' if typ == 'tv' else ' <i>Music Video</i>' if typ == 'music_video' else ' <i>Short</i>' if typ == 'short' else ''
            b += f'<li><span class="fy">{e(str(y or ""))}</span> {tt}{tag}{" <span class=fr>" + e(role) + "</span>" if role else ""}</li>'
        b += '</ul>'
    ms = milestones_for(p)
    if ms:
        b += '<h2>On the timeline</h2>'
        for m in sorted(ms, key=lambda m: m.get('year') or 0):
            b += f'<section class="sp-ms"><div class="fy">{e(str(m.get("year") or ""))}</div><h3>{e(m["title"])}</h3>{paras(m.get("text"))}</section>'
    srcs = [x for x in ([p.get('photoSource')] + (p.get('noteSources') or []) + (p.get('nameSources') or [])) if x]
    srcs = [x for i, x in enumerate(srcs) if json.dumps(x) not in [json.dumps(y) for y in srcs[:i]]]
    if srcs: b += '<p class="src">Sources: ' + ' · '.join(link(x) for x in srcs) + '</p>'
    b += '</article>'
    ld = {'@context': 'https://schema.org', **person_ld(p)}
    open(f'people/{s}.html', 'w').write(SHELL.format(head=head(title, desc, url, img, ld, alt=alt), body=b, pre='../'))
    pages.append((p, s, desc))

# family hub page
hub = '<article class="sp-person"><div class="k">The Family</div><h1>The Orsatti Family</h1><ul class="sp-fam">'
for p, s, desc in pages:
    hub += f'<li><a href="{s}.html"><b>{e(p["name"])}</b></a>{" <span class=fy>" + e(p["years"]) + "</span>" if p.get("years") else ""}<br><span>{e(desc)}</span></li>'
hub += '</ul></article>'
hub_ld = {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'The Orsatti Family', 'url': SITE + '/people/',
          'hasPart': [person_ld(p) for p, _, _ in pages]}
open('people/index.html', 'w').write(SHELL.format(head=head('The Orsatti Family | The Orsatti Film Archive', DESC, SITE + '/people/', OG_IMG, hub_ld, alt=OG_ALT), body=hub, pre='../'))

# index.html: generated head block + noscript summary between markers
site_ld = {'@context': 'https://schema.org', '@graph': [
    {'@type': 'WebSite', 'name': 'The Orsatti Film Archive', 'url': SITE + '/', 'description': DESC, 'image': SITE + '/logo-square.png'},
    {'@type': 'WebPage', 'url': SITE + '/', 'name': TITLE, 'primaryImageOfPage': {'@type': 'ImageObject', 'url': SITE + '/logo-square.png', 'width': 1200, 'height': 1200}},
    {'@type': 'Organization', 'name': 'The Orsatti Film Archive', 'alternateName': 'Orsatti Archive', 'url': SITE + '/', 'logo': SITE + '/logo-square.png', 'sameAs': org_sameas()},
    *[person_ld(p) for p, _, _ in pages]]}
H = '<!--SEO:HEAD-->' + head(TITLE, DESC, SITE + '/', OG_IMG, site_ld, alt=OG_ALT, share_title=OG_TITLE, share_desc=HOME_DESC) + '<link rel="stylesheet" href="seo.css"><!--/SEO:HEAD-->'
N = ('<!--SEO:BODY--><noscript><section class="sp-main"><h2>The Orsatti Family</h2><ul class="sp-fam">' +
     ''.join(f'<li><a href="people/{s}.html"><b>{e(p["name"])}</b></a>{" <span class=fy>" + e(p["years"]) + "</span>" if p.get("years") else ""}<br><span>{e(desc)}</span></li>' for p, s, desc in pages) +
     '</ul></section></noscript><!--/SEO:BODY-->')
F = ('<!--SEO:FAM--><nav class="famnav" aria-label="The family"><span class="famk">The family</span>' +
     ''.join(f'<a href="people/{s}.html">{e(short(p["name"]))}</a>' for p, s, _ in pages) +
     '<a class="famall" href="people/">All family pages ›</a></nav><!--/SEO:FAM-->')
ix = open('index.html').read()
if '<!--SEO:HEAD-->' not in ix:
    # first run: replace the hand-written title/description/og/twitter tags with the generated block
    ix = re.sub(r'<title>.*?</title>', '', ix, count=1, flags=re.S)
    ix = re.sub(r'<meta (name="description"|property="og:[^"]+"|name="twitter:[^"]+")[^>]*>', '', ix)
    ix = ix.replace('<link rel="icon"', H + '<link rel="icon"', 1)
    ix = ix.replace('<footer>', N + '\n<footer>', 1)
else:
    ix = re.sub(r'<!--SEO:HEAD-->.*?<!--/SEO:HEAD-->', lambda _: H, ix, flags=re.S)
    ix = re.sub(r'<!--SEO:BODY-->.*?<!--/SEO:BODY-->', lambda _: N, ix, flags=re.S)
if '<!--SEO:FAM-->' not in ix:
    ix = ix.replace('<p id="foot"></p>', '<p id="foot"></p>' + F, 1)
else:
    ix = re.sub(r'<!--SEO:FAM-->.*?<!--/SEO:FAM-->', lambda _: F, ix, flags=re.S)
open('index.html', 'w').write(ix)

urls = [SITE + '/', SITE + '/people/'] + [f'{SITE}/people/{s}.html' for _, s, _ in pages]
open('sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    ''.join(f'  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n' for u in urls) + '</urlset>\n')
open('robots.txt', 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
print('seo pages:', len(pages) + 1)
