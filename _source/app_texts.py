"""Writes the app's own copies of the support page and the privacy policy, so that the two always say the same.

    python3 _source/app_texts.py "<the app>/Resources/Legal"

Privacy.txt and Support.txt are Swedish, en/ is English. A blank line divides the paragraphs, and a heading is the first
line of the paragraph it belongs to: that is how the app reads them (LegalDocumentView).
"""
import html, os, re, sys
import pages

# On the page only: how the website itself is run.
LEFT_OUT = ('This website', 'Den här webbplatsen')


def plain(words):
    words = re.sub(r'<li><strong>(.*?)</strong>\s*', r'<li>\1 ', words, flags=re.S)
    words = re.sub(r'<[^>]+>', '', words)
    return re.sub(r'\s+', ' ', html.unescape(words)).strip()


def paragraphs(body):
    """[(heading, [paragraph])] in the order of the page. A question is the heading of its answer."""
    out, group = [], ''
    for kind, words in re.findall(r'<(h2|details|p|ul|ol)\b[^>]*>(.*?)</\1>', body, flags=re.S):
        if kind == 'h2':
            group = plain(words); out.append((group, [])); continue
        if kind == 'details':
            question, answer = re.match(r'\s*<summary>(.*?)</summary>(.*)', words, flags=re.S).groups()
            parts = re.findall(r'<(p|ul|ol)\b[^>]*>(.*?)</\1>', answer, flags=re.S); out.append((plain(question), [lines(k, w) for k, w in parts])); continue
        out[-1][1].append(lines(kind, words))
    return [(h, p) for h, p in out if p and h not in LEFT_OUT]


def lines(kind, words):
    if kind == 'p': return plain(words)
    items = [plain(i) for i in re.findall(r'<li>(.*?)</li>', words, flags=re.S)]
    return '\n'.join(f'{n}. {i}' if kind == 'ol' else f'• {i}' for n, i in enumerate(items, 1))


def write(path, page):
    said = [plain(page['lead'])]
    for heading, parts in paragraphs(page['body']):
        said.append(heading + '\n' + parts[0]); said += parts[1:]
    words = '\n\n'.join(said) + '\n'
    words = words.replace('It covers the Svala app and this website.', 'It covers the Svala app and svalatv.com.').replace('Den gäller appen Svala och den här webbplatsen.', 'Den gäller appen Svala och svalatv.com.')
    os.makedirs(os.path.dirname(path), exist_ok=True); open(path, 'w').write(words); print(path, len(words))


to = sys.argv[1]
for folder, language in (('', pages.SV), ('en', pages.EN)):
    write(os.path.join(to, folder, 'Privacy.txt'), language['privacy']); write(os.path.join(to, folder, 'Support.txt'), language['support'])
