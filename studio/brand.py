"""Channel art: icon (800x800) and banner (2560x1440, text kept in YouTube's safe area)."""
import math, random
import cairocffi as cairo
from rig import *

def sky(c, x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for p, col in stops:
        g.add_color_stop_rgb(p, *rgb(col))
    c.set_source(g); c.paint()

def stars(c, w, h, n, seed, xmax=1.0, fade=True):
    R = random.Random(seed)
    for _ in range(n):
        x = R.random() * w * xmax; y = R.random() * h
        a = (1 - x / (w * xmax)) if fade else 1
        r = R.choice([1.6, 2.2, 3.0, 4.2])
        c.set_source_rgba(1, 0.96, 0.86, (0.35 + 0.65 * R.random()) * a)
        c.arc(x, y, r, 0, 2 * math.pi); c.fill()

def icon(path, S=800):
    sf = cairo.ImageSurface(cairo.FORMAT_RGB24, S, S); c = cairo.Context(sf)
    k = S / 800
    c.scale(k, k)
    sky(c, 0, 0, 0, 800, [(0, '17184A'), (0.45, '4A2A86'), (0.78, 'C2447F'), (1, 'FF7A45')])
    R = random.Random(4)
    for _ in range(26):
        a = R.uniform(math.pi * 1.02, math.pi * 1.98); d = R.uniform(345, 395)
        c.set_source_rgba(1, 0.95, 0.85, R.uniform(0.5, 1))
        c.arc(400 + math.cos(a) * d, 400 + math.sin(a) * d, R.uniform(2.5, 5.5), 0, 2 * math.pi); c.fill()
    # sun behind the head
    glow(c, 400, 410, 420, SUN, 0.85, 0.5)
    c.arc(400, 410, 326, 0, 2 * math.pi); c.set_source_rgb(*SUN); c.fill()
    c.arc(400, 410, 292, 0, 2 * math.pi); c.set_source_rgb(*SUN_L); c.fill()
    # shoulders and pack straps
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(205, 830); c.curve_to(215, 725, 300, 690, 400, 690); c.curve_to(500, 690, 585, 725, 595, 830); c.close_path()
    fill_stroke(c, TEAL, 26)
    c.set_source_rgb(*INK); c.set_line_width(46)
    for s in (-1, 1):
        c.move_to(400 + s * 92, 700); c.line_to(400 + s * 104, 830); c.stroke()
    c.set_source_rgb(*SUN); c.set_line_width(22)
    for s in (-1, 1):
        c.move_to(400 + s * 92, 712); c.line_to(400 + s * 104, 830); c.stroke()
    rr(c, 268, 622, 250, 92, 42); fill_stroke(c, mix(TEAL, INK, .2), 24)
    head(c, 388, 446, 208, mood='tired', tilt=-0.05, lw=26, halo=False, sun=0)
    plaster(c, 524, 574, 33, -0.7)
    sf.write_to_png(path)

def ridge(c, w, h, base, amp, seed, col, step=40, jag=0.0):
    R = random.Random(seed)
    ph = [R.uniform(0, 6.28) for _ in range(4)]
    c.move_to(-20, h + 20)
    x = -20
    while x <= w + 20:
        u = x / w
        y = base + amp * (0.55 * math.sin(u * 5.1 + ph[0]) + 0.3 * math.sin(u * 11.3 + ph[1]) + 0.15 * math.sin(u * 23 + ph[2]))
        if jag: y += R.uniform(-jag, jag)
        c.line_to(x, y); x += step
    c.line_to(w + 20, h + 20); c.close_path()
    c.set_source_rgb(*col) if not isinstance(col, cairo.Pattern) else c.set_source(col)
    c.fill()

def pine(c, x, y, s, col):
    c.set_source_rgb(*col)
    c.rectangle(x - s * 0.035, y - s * 0.15, s * 0.07, s * 0.2); c.fill()
    for i in range(4):
        w = s * (0.30 - i * 0.06); yy = y - s * (0.1 + i * 0.2)
        c.move_to(x - w, yy); c.line_to(x, yy - s * 0.34); c.line_to(x + w, yy); c.close_path(); c.fill()

def eyes(c, x, y, s, col=SUN):
    for d in (-1, 1):
        c.save(); c.translate(x + d * s, y); c.scale(1, 0.62); c.arc(0, 0, s * 0.55, 0, 2 * math.pi); c.restore()
        c.set_source_rgb(*col); c.fill()
        c.save(); c.translate(x + d * s, y); c.scale(0.3, 0.6); c.arc(0, 0, s * 0.5, 0, 2 * math.pi); c.restore()
        c.set_source_rgb(*INK); c.fill()

def banner(path, guide=False):
    W, H = 2560, 1440
    sf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(sf)
    sky(c, 0, 250, W, 1000, [(0, '0D0E30'), (0.32, '1D1B57'), (0.58, '5A2C88'), (0.78, 'D14C80'), (0.92, 'FF8A4C'), (1, 'FFC55A')])
    stars(c, W, 900, 240, 11, xmax=0.74)
    # moon, inside the strip desktop viewers see
    glow(c, 330, 610, 250, rgb('BFC7FF'), 0.5, 0.2)
    c.arc(330, 610, 74, 0, 2 * math.pi); c.set_source_rgb(*rgb('EEF0FF')); c.fill()
    c.set_source_rgb(*rgb('CDD2F4'))
    for dx, dy, r in ((-24, -14, 15), (20, 18, 20), (14, -34, 9), (-22, 32, 10)):
        c.arc(330 + dx, 610 + dy, r, 0, 2 * math.pi); c.fill()
    # sun coming up
    glow(c, 2190, 830, 620, SUN, 0.85, 0.12)
    c.arc(2190, 850, 178, 0, 2 * math.pi); c.set_source_rgb(*SUN_L); c.fill()
    c.arc(2190, 850, 146, 0, 2 * math.pi); c.set_source_rgb(*rgb('FFF1C4')); c.fill()
    def across(stops):
        g = cairo.LinearGradient(0, 0, W, 0)
        for p, col in stops: g.add_color_stop_rgb(p, *rgb(col))
        return g
    ridge(c, W, H, 862, 58, 3, across([(0, '16174A'), (0.5, '3C2473'), (0.8, 'A83F78'), (1, 'E8694F')]))
    ridge(c, W, H, 918, 34, 8, across([(0, '101138'), (0.5, '2A1C5C'), (0.8, '6E2F68'), (1, 'A8485A')]))
    R = random.Random(21)
    for i in range(22):
        x = i * 46 - 20 + R.uniform(-14, 14); s = R.uniform(210, 380) * (1.12 - 0.55 * i / 22)
        pine(c, x, 975 + R.uniform(-8, 14), s, rgb('0B0C2B'))
    for x, y, s in ((92, 838, 15), (262, 872, 11), (468, 880, 9)):
        eyes(c, x, y, s)
    # foreground path
    def ground(x): return 916 + 12 * math.sin(x / 260.0) - 20 * max(0, (x - 1400) / 1160)
    c.move_to(-10, H + 10)
    for x in range(-10, W + 41, 30): c.line_to(x, ground(x))
    c.line_to(W + 40, H + 10); c.close_path()
    c.set_source(across([(0, '08091F'), (0.55, '17123B'), (1, '3A1C44')])); c.fill()
    # nearer hills and grass, only seen on TVs
    ridge(c, W, H, 1120, 46, 31, across([(0, '0A0B26'), (0.6, '1C1442'), (1, '4A2149')]))
    ridge(c, W, H, 1275, 40, 44, across([(0, '060717'), (0.6, '130F31'), (1, '331739')]))
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(150):
        x = R.uniform(0, W); y = ground(x) + 3
        c.set_source_rgb(*mix(rgb('08091F'), rgb('3A1C44'), x / W)); c.set_line_width(4)
        c.move_to(x, y); c.line_to(x + R.uniform(-7, 7), y - R.uniform(8, 20)); c.stroke()
    for x, s_ in ((70, 520), (250, 380), (2380, 430), (2510, 560)):
        pine(c, x, 1420, s_, rgb('05060F') if x < 1000 else rgb('1E0F2B'))
    # hero walking out of the dark
    hx = 1888; hy = ground(hx) + 4; S = 292
    glow(c, hx - 78, hy - 118, 190, SUN, 0.65, 0.05)
    p = hero(c, hx, hy, S, feet=((-0.17, -0.015), (0.15, 0)), hands=((-0.23, 0.10), (0.15, 0.15)), lean=0.10, facing=1, mood='tired', look=(0.9, -0.1), tilt=0.02, halo=True)
    lantern(c, p['shoulder'][0] - 0.23 * S, p['shoulder'][1] + 0.10 * S + 36, 62)
    # wordmark in the safe area
    X = 1130
    text(c, 'MAKE IT TO', X, 668, 134, PAPER, stroke=15, track=3)
    g = cairo.LinearGradient(0, 700, 0, 850)
    for q, col in ((0, 'FFE79A'), (0.45, 'FFC23D'), (1, 'FF6438')): g.add_color_stop_rgb(q, *rgb(col))
    text(c, 'MORNING', X, 838, 206, source=g, stroke=18, track=4)
    text(c, 'ONE NIGHT. YOUR CALLS. REAL SURVIVAL FACTS.', X, 903, 40, PAPER, stroke=7, track=1.5)
    if guide:
        c.set_source_rgba(0, 1, 0.4, 0.9); c.set_line_width(4)
        c.rectangle((W - 1546) / 2, (H - 423) / 2, 1546, 423); c.stroke()
        c.set_source_rgba(1, 1, 1, 0.8); c.rectangle(0, (H - 423) / 2, W, 423); c.stroke()
    sf.write_to_png(path)

if __name__ == '__main__':
    import os
    os.makedirs('out', exist_ok=True)
    icon('out/icon.png'); banner('out/banner.png'); banner('out/banner_guide.png', guide=True)
