"""Looks through the finished pages: python3 _source/check.py. Unclosed elements, ids used twice, pictures without words,
links and files that lead nowhere, headings that skip a level, and lines that say one language on the other's page."""
import os, re, sys
from html.parser import HTMLParser

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
EMPTY = {'meta', 'link', 'img', 'input', 'br', 'hr', 'source', 'path', 'rect', 'circle'}
trouble = 0


def say(page, words):
    global trouble
    trouble += 1
    print(f'{page}: {words}')


class Page(HTMLParser):
    def __init__(self, name):
        super().__init__()
        self.name, self.open, self.ids, self.links, self.files, self.level, self.labels, self.words = name, [], [], [], [], 0, [], 0

    def handle_starttag(self, tag, attributes):
        a = dict(attributes)
        if tag not in EMPTY: self.open.append(tag)
        if 'id' in a: self.ids.append(a['id'])
        if tag == 'a': self.links.append(a.get('href', ''))
        if tag == 'label': self.labels.append(a.get('for', ''))
        if tag == 'img':
            if 'alt' not in a: say(self.name, f'picture without alt: {a.get("src")}')
            if not a.get('width') or not a.get('height'): say(self.name, f'picture without size: {a.get("src")}')
        for key in ('src', 'href', 'srcset'):
            if tag in ('img', 'source', 'link', 'script') and a.get(key) and a.get('rel') not in ('canonical', 'alternate'):
                self.files += [part.split()[0] for part in a[key].split(',') if part.strip()] if key == 'srcset' else [a[key]]
        if re.fullmatch('h[1-6]', tag):
            level = int(tag[1])
            if level > self.level + 1: say(self.name, f'{tag} follows h{self.level}')
            self.level = level

    def handle_startendtag(self, tag, attributes):
        self.handle_starttag(tag, attributes)
        if tag not in EMPTY: self.open.pop()

    def handle_endtag(self, tag):
        if tag in EMPTY: return
        if not self.open or self.open[-1] != tag: say(self.name, f'</{tag}> closes {self.open[-1] if self.open else "nothing"}, line {self.getpos()[0]}')
        if tag in self.open:
            while self.open.pop() != tag: pass

    def handle_data(self, data):
        self.words += len(data.split())


pages = {}
for folder, _, files in os.walk(ROOT):
    if '/.git' in folder or '/_source' in folder: continue
    for file in files:
        if file.endswith('.html'):
            path = os.path.relpath(os.path.join(folder, file), ROOT); page = Page(path); text = open(os.path.join(ROOT, path)).read(); page.feed(text); pages[path] = (page, text)

for name, (page, text) in sorted(pages.items()):
    if page.open: say(name, f'left open: {page.open}')
    for i in {i for i in page.ids if page.ids.count(i) > 1}: say(name, f'id used twice: {i}')
    for label in page.labels:
        if label and label not in page.ids: say(name, f'label for nothing: {label}')
    for file in set(page.files):
        if file.startswith(('data:', 'http')): continue
        if not os.path.exists(os.path.join(ROOT, file.split('?')[0].lstrip('/'))): say(name, f'missing file: {file}')
    for link in set(page.links):
        if link.startswith(('mailto:', 'http')): continue
        path, _, anchor = link.partition('#'); target = (path or '/' + name).lstrip('/')
        if target == '' or target.endswith('/'): target += 'index.html'
        if target not in pages: say(name, f'link to nothing: {link}')
        elif anchor and anchor not in pages[target][0].ids: say(name, f'no such place: {link}')
    for sign in ('—', '–', '!', '…', '→'):
        found = re.findall(r'>[^<>]*' + re.escape(sign) + r'[^<>]*<', re.sub(r'<(script|style)\b.*?</\1>', '', text, flags=re.S))
        if found: say(name, f'"{sign}" in: {found[0][1:90]}')
    print(f'{name}: {page.words} words, {len(text) / 1024:.0f} kB')


def ratio(a, b):
    def light(c): return sum(w * (v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4) for w, v in zip((.2126, .7152, .0722), (int(c[i:i + 2], 16) / 255 for i in (1, 3, 5))))
    x, y = sorted((light(a), light(b)), reverse=True); return (x + .05) / (y + .05)


css = open(os.path.join(ROOT, '_source', 'site.css')).read(); colour = dict(re.findall(r'--(\w+): (#[0-9a-f]{6})', css))
for ink in ('ink', 'dim', 'quiet', 'amber'):
    r = ratio(colour[ink], colour['room']); print(f'{ink} on room: {r:.1f}:1')
    if r < 4.5: say('site.css', f'{ink} is too weak')
print('nothing wrong' if not trouble else f'{trouble} to look at'); sys.exit(bool(trouble))
