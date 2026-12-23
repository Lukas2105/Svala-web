"""Writes the site: python3 _source/build.py

Words are in words.py and pages.py, looks in site.css, pictures come from pictures.py. The pages themselves are plain
HTML with nothing to run on a server. No fonts, scripts or pictures from anywhere else, so nobody is told who reads them.
"""
import hashlib, html, json, os, re
from words import EN, SV, ROWS, FILMS, IN_SWEDISH
import pages

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..'); SITE = 'https://svalatv.com'
PICTURES = json.load(open(os.path.join(HERE, 'pictures.json')))
e = html.escape

MARK = '<svg viewBox="-32 -22 64 47" aria-hidden="true"><path fill="#f2f0e3" d="M-31-21-5-7.5 5 3.5-6.5 24-9.5.5z"/><path fill="#e0b870" d="M-5-7.5 31-20.5 12.5 11 5 3.5z"/></svg>'


def stamp(path):
    return hashlib.sha256(open(os.path.join(ROOT, path), 'rb').read()).hexdigest()[:8]


def known(key):
    """A picture that is not taken yet is stood in for by its English sister, and said."""
    if key in PICTURES: return key
    print('NOT TAKEN:', key)
    for other in (key.replace('sv/', 'en/'), 'en/' + key.split('/')[-1].split('-')[0] + '-home', 'en/tv-home'):
        if other in PICTURES: return other


def picture(key, alt, sizes, first=False, low=False):
    key = known(key); fact = PICTURES[key]; widths = fact['widths']; middle = widths[len(widths) // 2]
    def sources(kind): return ', '.join(f'/assets/img/{key}-{w}.{kind} {w}w' for w in widths)
    how = ' fetchpriority="high"' if first else ' loading="lazy"' + (' fetchpriority="low"' if low else '')
    how = ('' if first else ' decoding="async"') + how
    return (f'<picture><source type="image/avif" srcset="{sources("avif")}" sizes="{sizes}">'
            f'<img src="/assets/img/{key}-{middle}.webp" srcset="{sources("webp")}" sizes="{sizes}" width="{fact["w"]}" height="{fact["h"]}" alt="{e(alt)}"{how}></picture>')


def sections(body):
    """Each heading of the long pages with what belongs to it, so that they can stand beside each other."""
    parts = [p.strip() for p in re.split(r'(?=<h2)', body.strip()) if p.strip()]
    return '\n'.join('<section>\n{}\n<div>\n{}\n</div>\n</section>'.format(*p.split('\n', 1)) for p in parts)


def title(words):
    """A heading of two sentences breaks between them when there is room."""
    parts = [p for p in words.replace('. ', '.|').split('|') if p]
    return ' '.join(f'<span>{e(p)}</span>' for p in parts) if len(parts) > 1 else e(words)


def light(key): return f'style="background-image:url({PICTURES[known(key)].get("light", "")})"'


def head(t, title, description, path, other, kind='website', index=True):
    en, sv = (path, other) if t['code'] == 'en' else (other, path)
    links = f'''
<link rel="canonical" href="{SITE}{path}">
<link rel="alternate" hreflang="en" href="{SITE}{en}">
<link rel="alternate" hreflang="sv" href="{SITE}{sv}">
<link rel="alternate" hreflang="x-default" href="{SITE}{en}">''' if index else '\n<meta name="robots" content="noindex">'
    facts = f'''
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "Svala", "url": SITE + path, "description": description,
        "applicationCategory": "MultimediaApplication", "operatingSystem": "tvOS 17.4, iOS 17.4, iPadOS 17.4", "inLanguage": ["en", "sv"], "image": SITE + "/assets/share-" + t["code"] + ".jpg"}, ensure_ascii=False)}</script>''' if path in ('/', '/sv/') else ''
    return f'''<!DOCTYPE html>
<html lang="{t['code']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<meta name="theme-color" content="#0b0c0c">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src 'self' data:; style-src 'self' 'unsafe-inline'; script-src 'self'; base-uri 'none'; form-action 'none'">
<meta name="referrer" content="no-referrer">{links}
<meta property="og:type" content="{kind}">
<meta property="og:site_name" content="Svala">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:locale" content="{t['locale']}">
<meta property="og:image" content="{SITE}/assets/share-{t['code']}.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/site.css?{stamp('assets/site.css')}">{facts}
</head>
'''


def bar(t, here, other):
    def link(name, to): return f'<a href="{to}"' + (' aria-current="page"' if to == here else '') + (' class="wide"' if '#' in to else '') + f'>{e(name)}</a>'
    return f'''<a class="skip" href="#content">{e(t['skip'])}</a>
<header class="wrap bar">
  <a class="brand" href="{t['home']}">{MARK}svala</a>
  <nav aria-label="{e(t['nav_label'])}">{''.join(link(*n) for n in t['nav'])}</nav>
  <a href="{other}" lang="{t['other_code']}" hreflang="{t['other_code']}">{t['other_name']}</a>
</header>
'''


def foot(t, other):
    return f'''<footer class="foot"><div class="wrap">
  <div class="bar"><a class="brand" href="{t['home']}">{MARK}svala</a>
    <nav aria-label="{e(t['foot_label'])}">{''.join(f'<a href="{to}">{e(name)}</a>' for name, to in t['nav'])}<a href="{other}" lang="{t['other_code']}" hreflang="{t['other_code']}">{t['other_name']}</a></nav></div>
  {''.join(f'<p>{e(p)}</p>' for p in t['foot'])}
  <p>© 2026 Svala</p>
</div></footer>
'''


def start(t):
    L = t['code']; views = t['views']; other = (SV if L == 'en' else EN)['home']
    tv_size = '(max-width: 700px) 100vw, (max-width: 1380px) 90vw, 1240px'; phone_size = '(max-width: 700px) 52vw, (max-width: 1380px) 18vw, 236px'
    def rows():
        out = []
        for text, film in ROWS:
            if L == 'sv':
                for a, b in IN_SWEDISH.items(): text = text.replace(a, b)
            out.append(f'<li{f" data-f={film}" if film else ""}{" class=on" if film == "northern" else ""}><i>#EXTINF:-1,</i>{e(text)}</li>')
        return ''.join(out)
    def films():
        out = []
        for film, name, year in FILMS:
            count = sum(1 for _, f in ROWS if f == film); name = IN_SWEDISH.get(name, name) if L == 'sv' else name
            said = t['copies'][0] if count == 1 else t['copies'][1].format(count)
            out.append(f'<li><button type="button" data-f="{film}" aria-pressed="{"true" if film == "northern" else "false"}">{picture("film-" + film, "", "(max-width: 700px) 132px, 170px")}<b>{e(name)}</b><span>{year} · {e(said)}</span></button></li>')
        return ''.join(out)
    chosen = ''.join(f'#v-{v[0]}:checked~.devices .view-{v[0]},#v-{v[0]}:checked~.devices .light-{v[0]}{{opacity:1}}#v-{v[0]}:checked~.choices [for=v-{v[0]}]{{color:var(--ink)}}#v-{v[0]}:checked~.choices [for=v-{v[0]}]::after{{transform:none}}#v-{v[0]}:focus-visible~.choices [for=v-{v[0]}]{{outline:2px solid var(--amber);outline-offset:4px;border-radius:4px}}#v-{v[0]}:checked~.captions .say-{v[0]}{{opacity:1;visibility:visible}}' for v in views)
    return head(t, t['title'], t['description'], t['home'], other) + f'''<body>
{bar(t, t['home'], other)}
<main id="content">
<div class="wrap intro">
  <h1>{e(t['h1'])}</h1>
  <div class="intro-side"><p class="lead">{e(t['lead'])}</p><p class="soon">{e(t['soon'])}</p></div>
</div>

<style>{chosen}#v-player:checked~.devices .phone{{opacity:0;transform:translateY(5%)}}</style>
<form class="wrap"><fieldset class="theatre">
  <legend class="sr">{e(t['choose'])}</legend>
  {''.join(f'<input type="radio" name="view" id="v-{v[0]}"{" checked" if i == 0 else ""}>' for i, v in enumerate(views))}
  <div class="devices">
    <div class="lights" aria-hidden="true">{''.join(f'<i class="light light-{v[0]}" {light(f"{L}/tv-{v[0]}")}></i>' for v in views)}</div>
    <div class="tv"><div class="screen">{''.join(f'<div class="view view-{v[0]}">{picture(f"{L}/tv-{v[0]}", v[3], tv_size, first=i == 0, low=i > 0)}</div>' for i, v in enumerate(views))}</div></div>
    <div class="phone"><div class="screen">{''.join(f'<div class="view view-{v[0]}">{picture(f"{L}/phone-{v[0]}", v[4], phone_size, first=i == 0, low=i > 0)}</div>' for i, v in enumerate(views) if v[4])}</div></div>
  </div>
  <div class="choices">{''.join(f'<label for="v-{v[0]}">{e(v[1])}</label>' for v in views)}</div>
  <div class="captions" aria-live="polite">{''.join(f'<p class="say-{v[0]}">{e(v[2])}</p>' for v in views)}</div>
</fieldset></form>

<section class="wrap section sorting" id="features">
  <div class="head"><h2>{title(t['sort_title'])}</h2><p class="lead">{e(t['sort_text'])}</p></div>
  <div class="sorter">
    <div class="rows" role="img" aria-label="{e(t['sort_label'])}"><ol aria-hidden="true">{rows()}</ol></div>
    <div><ul class="films">{films()}</ul><p class="note point">{e(t['sort_note'])}</p><p class="note touch">{e(t['sort_touch'])}</p></div>
  </div>
</section>

<section class="wrap section beside">
  <div class="words"><h2>{title(t['live_title'])}</h2><p class="lead">{e(t['live_text'])}</p>
    <ul class="facts">{''.join(f'<li>{e(f)}</li>' for f in t['live_facts'])}</ul></div>
  <div class="device off-right lit"><i class="light" {light(f"{L}/pad-guide")}></i><div class="pad"><div class="screen">{picture(f"{L}/pad-guide", t['live_alt'], "(max-width: 1000px) 105vw, 860px")}</div></div></div>
</section>

<section class="wrap section record">
  <div class="phone"><div class="screen">{picture(f"{L}/phone-channel", t['record_alt'], "(max-width: 700px) 74vw, 320px")}</div></div>
  <div class="words"><h2>{title(t['record_title'])}</h2>
    <ol class="steps">{''.join(f'<li><div><h3>{e(a)}</h3><p>{e(b)}</p></div></li>' for a, b in t['record_steps'])}</ol>
    <p class="note">{e(t['record_note'])}</p></div>
</section>

<section class="wrap section carry">
  <div class="words"><h2>{title(t['carry_title'])}</h2><p class="lead">{e(t['carry_text'])}</p></div>
  <div class="lit"><i class="light" {light(f"{L}/phone-player")}></i><div class="phone lying"><div class="screen">{picture(f"{L}/phone-player", t['carry_alt'], "(max-width: 1180px) 92vw, 1080px")}</div></div></div>
</section>

<section class="wrap section beside left">
  <div class="device off-left lit"><i class="light" {light(f"{L}/tv-kids")}></i><div class="tv"><div class="screen">{picture(f"{L}/tv-kids", t['family_alt'], "(max-width: 1000px) 105vw, 860px")}</div></div></div>
  <div class="words"><h2>{title(t['family_title'])}</h2><p class="lead">{e(t['family_text'])}</p>
    <dl class="facts">{''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in t['family_facts'])}</dl></div>
</section>

<section class="wrap section also">
  <div class="phone"><div class="screen">{picture(f"{L}/phone-search", t['also_alt'], "(max-width: 700px) 74vw, 300px")}</div></div>
  <div class="words"><h2>{title(t['also_title'])}</h2>
    <dl class="list">{''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in t['also'])}</dl></div>
</section>

<section class="wrap section" id="privacy"><div class="private">
  <h2>{title(t['private_title'])}</h2>
  <ul>{''.join(f'<li><strong>{e(a)}</strong>{e(b)}</li>' for a, b in t['private'])}</ul>
  <a class="more" href="{t['privacy']}">{e(t['private_more'])}</a>
</div></section>

<section class="wrap section need">
  <div class="words"><h2>{title(t['need_title'])}</h2><p class="lead">{e(t['need_text'])}</p></div>
  <dl class="table">{''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in t['need'])}</dl>
</section>

<section class="wrap section ask" id="support">
  <h2>{title(t['ask_title'])}</h2><p class="lead">{e(t['ask_text'])}</p>
  <a class="mail" href="mailto:support@svalatv.com">support@svalatv.com</a>
  <a href="{t['support']}">{e(t['ask_more'])}</a>
</section>
</main>
{foot(t, other)}<script src="/assets/site.js?{stamp('assets/site.js')}" defer></script>
</body>
</html>
'''


def text(t, page, path, other):
    return head(t, page['title'], page['description'], path, other, 'article') + f'''<body>
{bar(t, path, other)}
<main id="content" class="wrap page">
<h1>{e(page['h1'])}</h1>
<p class="lead">{page['lead']}</p>
<div class="text">
{sections(page['body'].strip())}
</div>
</main>
{foot(t, other)}</body>
</html>
'''


def lost():
    def half(t, h='h1'): return f'<{h} lang="{t["code"]}">{e(t["lost_title"])}</{h}>\n<p class="lead" lang="{t["code"]}">{e(t["lost_text"])} <a href="{t["home"]}">{e(t["lost_link"])}</a></p>'
    page = head(EN, EN['lost_title'], EN['lost_text'], '/404.html', '/404.html', index=False)
    return page + f'<body>\n{bar(EN, "", "/sv/")}\n<main id="content" class="wrap page">\n{half(EN)}\n<div class="section twin">{half(SV, "h2")}</div>\n</main>\n{foot(EN, "/sv/")}</body>\n</html>\n'


def write(path, words):
    path = os.path.join(ROOT, path); os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w').write(words); print(f'{os.path.relpath(path, ROOT):28}{len(words.encode()) / 1000:7.1f} kB')


os.makedirs(os.path.join(ROOT, 'assets'), exist_ok=True)
for name in ('site.css', 'site.js'): open(os.path.join(ROOT, 'assets', name), 'w').write(open(os.path.join(HERE, name)).read())
write('index.html', start(EN)); write('sv/index.html', start(SV))
for t, words in ((EN, pages.EN), (SV, pages.SV)):
    twin = SV if t is EN else EN
    write(t['support'].strip('/') + '/index.html', text(t, words['support'], t['support'], twin['support']))
    write(t['privacy'].strip('/') + '/index.html', text(t, words['privacy'], t['privacy'], twin['privacy']))
write('404.html', lost())
write('robots.txt', f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + ''.join(
    f'<url><loc>{SITE}{t[k]}</loc><xhtml:link rel="alternate" hreflang="en" href="{SITE}{EN[k]}"/><xhtml:link rel="alternate" hreflang="sv" href="{SITE}{SV[k]}"/></url>\n' for k in ('home', 'support', 'privacy') for t in (EN, SV)) + '</urlset>\n')
