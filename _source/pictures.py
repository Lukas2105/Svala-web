"""Cuts the site's pictures from full-size ones.

    python3 _source/pictures.py <folder with raw pictures> <folder with artwork>

Raw pictures are named tv-en/home-1.png and so on (Scripts/invented in the app's repository tells how they are taken).
Each becomes AVIF and WebP in a few widths under assets/img, and a tiny picture of its light for the wall behind it.
"""
import base64, io, json, os, sys
from PIL import Image, ImageFilter, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', 'assets', 'img')

# name on the site -> (device, raw name, widths)
TV = {'home': 'home-1', 'live': 'live-1', 'guide': 'guide-2', 'film': 'film-0', 'series': 'show-0', 'player': 'player-0', 'profiles': 'profiles-1', 'kids': 'kids-1'}
PHONE = {'home': 'home-1', 'live': 'live-1', 'guide': 'guide-1', 'film': 'film-1', 'series': 'show-3', 'profiles': 'profiles-2', 'channel': 'channel-2', 'search': 'search-3'}
WIDTHS = {'tv': (860, 1500, 2400), 'phone': (330, 660), 'lying': (900, 1600, 2400), 'pad': (900, 1500, 2200), 'poster': (180, 360)}


def save(image, name, widths, quality=58):
    made = []
    for width in widths:
        if width > image.width * 1.02: continue
        small = image.resize((width, round(image.height * width / image.width)), Image.LANCZOS) if width != image.width else image
        path = os.path.join(OUT, f'{name}-{width}'); os.makedirs(os.path.dirname(path), exist_ok=True)
        small.save(path + '.avif', quality=quality, speed=4, subsampling='4:4:4'); small.save(path + '.webp', quality=82, method=6)
        made.append(width)
    return dict(widths=made, w=image.width, h=image.height)


ASIDE, OVER = .3, .52      # how far the light reaches beside and over a picture, in parts of its own size (site.css: .light)


def light(image):
    """What a picture throws on the wall: a near glow in its own colours and a far one in their mean, both gone before
    the edge. It is 96 pixels wide and stretched by the browser, so it costs less than a line of text."""
    w = 96; inner_w = round(w / (1 + 2 * ASIDE)); inner_h = round(inner_w * image.height / image.width); h = round(inner_h * (1 + 2 * OVER))
    x, y = (w - inner_w) // 2, (h - inner_h) // 2
    small = image.convert('RGB').resize((inner_w, inner_h), Image.BOX)
    def spread(sigma, inset):
        colours = Image.new('RGB', (w, h)); colours.paste(small, (x, y)); cover = Image.new('L', (w, h)); ImageDraw.Draw(cover).rectangle([x + inset, y + inset, x + inner_w - 1 - inset, y + inner_h - 1 - inset], fill=255)
        soft = ImageFilter.GaussianBlur(sigma)
        return colours.filter(soft), cover.filter(soft)
    (near, near_cover), (far, far_cover) = spread(3.4, 0), spread(9.5, 0)
    out = Image.new('RGBA', (w, h)); put = out.load(); n, nc, f, fc = near.load(), near_cover.load(), far.load(), far_cover.load()
    for py in range(h):
        for px in range(w):
            # Colours are divided by how much of the picture is in them, so the glow keeps its strength away from the edge.
            a, b = nc[px, py] / 255, fc[px, py] / 255
            colour = [n[px, py][c] / max(a, .04) * a * .62 + f[px, py][c] / max(b, .04) * b * .8 for c in range(3)]
            grey = sum(colour) / 3; colour = [max(0, grey + (c - grey) * 1.3) for c in colour]; strength = max(colour)
            if strength < 1: continue
            shine = 1 - 2.718 ** (-strength * 2.5 / 255)
            edge = min(1, px / 9, (w - 1 - px) / 9, py / 7, (h - 1 - py) / 7)
            put[px, py] = (*(round(c / strength * 255) for c in colour), round(255 * shine * .5 * edge))
    box = io.BytesIO(); out.save(box, 'WEBP', quality=80, method=6)
    return 'data:image/webp;base64,' + base64.b64encode(box.getvalue()).decode()


def main(raw, art):
    known = os.path.join(HERE, 'pictures.json'); facts = json.load(open(known)) if os.path.exists(known) else {}
    def one(key, path, kind, lit=False, crop=None):
        if not os.path.exists(path): print('missing', path); return
        image = Image.open(path).convert('RGB')
        if crop: image = image.crop(crop(image))
        facts[key] = save(image, key, WIDTHS[kind], 52 if kind == 'poster' else 58)
        if lit: facts[key]['light'] = light(image)
        print(key, facts[key]['widths'], image.size)
    only = sys.argv[3:]
    def wanted(key): return not only or any(key.startswith(o) for o in only)
    for lang in ('en', 'sv'):
        for name, source in TV.items():
            if wanted(f'{lang}/tv-{name}'): one(f'{lang}/tv-{name}', f'{raw}/tv-{lang}/{source}.png', 'tv', lit=True)
        for name, source in PHONE.items():
            if wanted(f'{lang}/phone-{name}'): one(f'{lang}/phone-{name}', f'{raw}/phone-{lang}/{source}.png', 'phone')
        if wanted(f'{lang}/phone-player'): one(f'{lang}/phone-player', f'{raw}/phone-{lang}/player-1.png', 'lying', lit=True)
        if wanted(f'{lang}/pad-guide'): one(f'{lang}/pad-guide', f'{raw}/pad-{lang}/guide-1.png', 'pad', lit=True)
    for film in ('northern', 'meridian', 'keeper', 'island', 'deepfield', 'secondmoon', 'comet', 'ember'):
        if wanted(f'film-{film}'): one(f'film-{film}', f'{art}/{film}-poster.jpg', 'poster')
    json.dump(facts, open(known, 'w'), indent=1, sort_keys=True)


main(sys.argv[1], sys.argv[2])
