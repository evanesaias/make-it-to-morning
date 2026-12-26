"""Uneasy Street: icon (800x800) and banner (2560x1440, words inside the 1546x423 safe area). python3 ss_brand.py"""
import math, random
import cairocffi as cairo
import ss_kit as K
from ss_kit import *
import sss01 as S
def size(w, h): K.W, K.H, K.CX = w, h, w / 2; K._cache.clear(); K._post.clear(); return cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
def window(c, x, y, w, h, a=1):
    c.save(); c.rectangle(x, y, w, h); c.clip(); c.rectangle(x, y, w, h); g = cairo.RadialGradient(x + w / 2, y + h * .4, 4, x + w / 2, y + h / 2, h * .8); g.add_color_stop_rgba(0, *mix(LAMP, (1, 1, 1), .4), a); g.add_color_stop_rgba(1, *LAMP2, a); c.set_source(g); c.fill(); c.restore()
def icon(path):
    q = size(800, 800); c = cairo.Context(q); rect(c, 0, 0, 800, 800, vgrad([(0, N2), (1, N0)], 0, 800)); [rect(c, 0, y, 800, 5, N1) for y in range(20, 800, 62)]
    layer(c, lambda x: glow(x, 400, 390, 620, LAMP2, .75), 0, .25); X, Y, w, h = 168, 112, 464, 576; rect(c, X - 40, Y - 40, w + 80, h + 80, rgb('0A1318')); window(c, X, Y, w, h)
    c.save(); c.rectangle(X, Y, w, h); c.clip(); layer(c, lambda x: S.tall(x, 338, 378, .86, (.025, .03, .04), 1, 1, .6, .12), 1.2, 1.0); c.restore(); rect(c, X, 452, w, 16, rgb('0A1318')); rect(c, X - 62, Y + h + 34, w + 124, 34, rgb('142730'))
    q.flush(); q.write_to_png(path)
def home(c, x, y, s, sd, lit=None):
    """One house of the row. x, y: the middle of its foot."""
    r = random.Random(sd); w, h = r.randint(210, 270), r.randint(230, 330); col = mix(rgb('223A45'), rgb('12222A'), r.random() * .8); d = rgb('091217'); c.save(); c.translate(x, y); c.scale(s, s)
    poly(c, [(-w / 2, 0), (-w / 2, -h), (0, -h - 150), (w / 2, -h), (w / 2, 0)], col); top = -h - 130; [rect(c, -w / 2, -i, w, 2, d, .5) for i in range(16, h, 16)]; line(c, [(-w / 2 - 18, -h + 14), (0, -h - 172 + 20), (w / 2 + 18, -h + 14)], 16, d, smooth=False)
    rect(c, -22, -92, 44, 92, d); rect(c, -w / 2 - 12, -112, w + 24, 12, d); W_ = [(-w / 2 + 26, -h + 24), (w / 2 - 76, -h + 24)]
    for i, (a, b) in enumerate(W_):
        rect(c, a - 5, b - 5, 60, 86, d)
        if lit == i: window(c, a, b, 50, 76); c.save(); c.rectangle(a, b, 50, 76); c.clip(); S.tall(c, a + 20, b + 38, .115, (.02, .02, .03), 1, 1, .6, .1); c.restore(); rect(c, a, b + 42, 50, 4, d)
        else: rect(c, a, b, 50, 76, rgb('0B161C'))
    c.restore()
def banner(path):
    q = size(2560, 1440); c = cairo.Context(q); rect(c, 0, 0, 2560, 1440, vgrad([(0, N0), (.35, N1), (.60, N2), (.72, N3), (.75, N1), (1, N0)], 0, 1440)); layer(c, lambda x: glow(x, 1280, 800, 1300, FOG, .40), 0, .25)
    layer(c, lambda x: [S.tree(x, a, 1010, b, rgb('1A3038'), s) for a, b, s in ((150, .8, 3), (760, .7, 5), (1290, .8, 8), (1900, .75, 6), (2420, .85, 9))], 5, .5); K.fog(c, 2, .5, 560, 1100, FOG, 2)
    X = [110, 390, 670, 960, 1250, 1530, 2210, 2480]; layer(c, lambda x: [home(x, a, 1030, .92, 10 + i) for i, a in enumerate(X)], 5, .5); layer(c, lambda x: (glow(x, 1800, 740, 520, LAMP2, .60)), 0, .25); home(c, 1868, 1034, 1.32, 15, 0)
    rect(c, 0, 1028, 2560, 412, vgrad([(0, N2), (.25, N1), (1, N0)], 1028, 1440)); layer(c, lambda x: poly(x, [(1745, 1040), (1835, 1040), (2020, 1440), (1560, 1440)], LAMP, .16), 26, .25); K.fog(c, 9, .35, 860, 1300, FOG, 7); layer(c, lambda x: rect(x, 420, 540, 1190, 300, N0, .80), 80, .25)
    font(c, 134); s = 'UNEASY STREET'; w = c.text_extents(s)[4]; c.move_to(530, 712); c.set_source_rgba(*mix(LAMP, (1, 1, 1), .45)); c.show_text(s); font(c, 45); s = 'Every house has a story. Keep your voice down.'; w = c.text_extents(s)[4]; c.move_to(536, 794); c.set_source_rgba(.86, .90, .88, 1); c.show_text(s)
    K.post(c, 1, vig=.6, grain=.6); q.flush(); q.write_to_png(path)
if __name__ == '__main__': icon('out/uneasy-street-icon.png'); banner('out/uneasy-street-banner.png')
