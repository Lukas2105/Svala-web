"""The site's icons and the picture that is shown when somebody shares a link: python3 _source/icons.py <artwork>"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
INK, AMBER, GROUND = (242, 240, 227), (224, 184, 112), (20, 16, 13)
LEFT = [(-.31, -.21), (-.05, -.075), (.05, .035), (-.065, .24), (-.095, .005)]; RIGHT = [(-.05, -.075), (.31, -.205), (.125, .11), (.05, .035)]


def mark(size, scale, ground=GROUND, radius=0):
    big = size * 4; image = Image.new('RGBA', (big, big)); draw = ImageDraw.Draw(image)
    draw.rounded_rectangle([0, 0, big - 1, big - 1], radius * big, fill=(*ground, 255))
    at = lambda points: [(big / 2 + x * big * scale, big / 2 + (y - .012) * big * scale) for x, y in points]
    draw.polygon(at(LEFT), fill=INK); draw.polygon(at(RIGHT), fill=AMBER)
    return image.resize((size, size), Image.LANCZOS)


mark(180, 1.02).convert('RGB').save(os.path.join(ROOT, 'apple-touch-icon.png'), optimize=True)
mark(48, 1.34, radius=.22).save(os.path.join(ROOT, 'favicon.ico'), sizes=[(16, 16), (32, 32), (48, 48)])
open(os.path.join(ROOT, 'favicon.svg'), 'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="-37 -38 74 74"><rect x="-37" y="-38" width="74" height="74" rx="16" fill="#14100d"/><path fill="#f2f0e3" d="M-31-21-5-7.5 5 3.5-6.5 24-9.5.5z"/><path fill="#e0b870" d="M-5-7.5 31-20.5 12.5 11 5 3.5z"/></svg>\n')

# The shared picture: one of the invented films, the mark and what Svala is.
FONT = '/System/Library/Fonts/NewYork.ttf'; SANS = '/System/Library/Fonts/SFNS.ttf'
def font(path, size, weight=None):
    face = ImageFont.truetype(path, size)
    if weight:
        try: face.set_variation_by_name(weight)
        except Exception: pass
    return face
for lang, line, small in (('en', ['Your channels and films,', 'the way they should look.'], 'IPTV player for Apple TV, iPhone and iPad'),
                          ('sv', ['Dina kanaler och filmer,', 'som de borde se ut.'], 'IPTV-spelare för Apple TV, iPhone och iPad')):
    w, h = 1200, 630; wide = Image.open(os.path.join(sys.argv[1], 'northern-wide.jpg')).convert('RGB')
    height = round(w * wide.height / wide.width); card = wide.resize((w, height), Image.LANCZOS).crop((0, 0, w, h))
    shade = Image.new('L', (1, h))
    for y in range(h): shade.putpixel((0, y), round(255 * min(.94, max(0, (y / h - .3) * 1.75))))
    card.paste(Image.new('RGB', (w, h), (11, 12, 12)), (0, 0), shade.resize((w, h)))
    big = card.resize((w * 2, h * 2), Image.LANCZOS); draw = ImageDraw.Draw(big)
    at = lambda points: [(172 + x * 170, 742 + y * 170) for x, y in points]
    draw.polygon(at(LEFT), fill=INK); draw.polygon(at(RIGHT), fill=AMBER)
    draw.text((244, 740), 'svala', font=font(FONT, 74, 'Medium'), fill=INK, anchor='lm')
    face = font(FONT, 126, 'Medium')
    for i, words in enumerate(line): draw.text((116, 872 + i * 138), words, font=face, fill=INK, anchor='lm')
    draw.text((120, 1148), small, font=font(SANS, 44), fill=(190, 188, 178), anchor='lm')
    big.resize((w, h), Image.LANCZOS).save(os.path.join(ROOT, 'assets', f'share-{lang}.jpg'), quality=88, optimize=True, progressive=True)
