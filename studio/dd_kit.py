"""The look of Dusty Disasters: a paper box theater. Everything is a piece of cut paper with a shadow, moved by hand (12 pictures a second).
Pieces have straight, slightly crooked scissor cuts. People are paper dolls with brass pins in their joints. The captions are printed strips.
Only the frame loop, the timeline and small helpers come from engine.py; nothing here looks like the other channels."""
import math, random, zlib
import numpy as np, cairocffi as cairo
from engine import W, H, FPS, CX, Cam, clamp, ease, out_back, out_cubic, lerp, ramp, surface, blit, timeline, render, stills
from rig import rgb, mix

MUST, NAVY, CREAM, BROWN = rgb('F2B33D'), rgb('1E2A44'), rgb('FFF4DC'), rgb('3B1F0E')
KRAFT, SAND, WHITE, INKY = rgb('C99A5E'), rgb('E8CF9E'), rgb('FFFDF6'), rgb('141B2E')
SKINS = [rgb('F3C9A0'), rgb('D9A06E'), rgb('A86F45'), rgb('70452B'), rgb('F7D9BC')]
STEP = 12           # pictures a second, like paper moved by hand
def hand(t): return math.floor(t * STEP + 1e-6) / STEP
_now = [0]          # which picture we are at: pieces tremble a little from one to the next
def shade(col, k): return mix(col, (0, 0, 0), k) if k > 0 else mix(col, (1, 1, 1), -k)
def seed_of(*a): return zlib.crc32(repr(a).encode())

# ---------- paper ----------
def _path(c, pts, smooth=False):
    c.new_path()
    if smooth:
        n = len(pts); mid = lambda i: ((pts[i % n][0] + pts[(i + 1) % n][0]) / 2, (pts[i % n][1] + pts[(i + 1) % n][1]) / 2); c.move_to(*mid(-1))
        for i in range(n):
            p, q, m = c.get_current_point(), pts[i], mid(i); c.curve_to(p[0] + (q[0] - p[0]) * .667, p[1] + (q[1] - p[1]) * .667, m[0] + (q[0] - m[0]) * .667, m[1] + (q[1] - m[1]) * .667, *m)
    else:
        c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]
    c.close_path()
SHADOW = [(.10, 1.5), (.12, 1.0), (.14, .55)]
def _shadow(c, path, sh):
    for a, k in SHADOW:
        c.save(); c.translate(9 * sh * k, 13 * sh * k); path(); c.set_source_rgba(.10, .05, .03, a); c.fill(); c.restore()
def cut(c, pts, col, sh=1.0, jit=2.0, smooth=False, tex=None, edge=1.0, sd=None):
    """One piece of paper. sh: how high it lies over the paper below. jit: how crooked the scissors were. tex: 'dots', 'lines' or 'grid' printed on it."""
    r = random.Random(sd if sd is not None else seed_of(len(pts), col, round(sum(p[0] for p in pts) - pts[0][0] * len(pts)), round(sum(p[1] for p in pts) - pts[0][1] * len(pts))))
    q = [(x + r.uniform(-jit, jit), y + r.uniform(-jit, jit)) for x, y in pts]; path = lambda: _path(c, q, smooth)
    c.save(); b = random.Random(r.random() + _now[0] // 3); c.translate(b.uniform(-.7, .7), b.uniform(-.7, .7))
    if sh: _shadow(c, path, sh)
    if edge: c.save(); c.translate(-1.6 * edge, -2.2 * edge); path(); c.set_source_rgb(*shade(col, -.38)); c.fill(); c.restore()
    path(); c.set_source_rgb(*col); c.fill()
    if tex: path(); c.save(); c.clip(); c.set_source(_print(tex, shade(col, .16 if sum(col) > .9 else -.14))); c.paint(); c.restore()
    c.restore()
_prints = {}
def _print(kind, col):
    k = (kind, tuple(round(x, 2) for x in col))
    if k not in _prints:
        S = 48; s, x = surface(S, S, True); x.set_source_rgba(*col, .75)
        if kind == 'dots': [(x.arc(a, b, 3.4, 0, 7), x.fill()) for a, b in ((12, 12), (36, 36))]
        if kind == 'lines': x.set_line_width(3); [(x.move_to(-4, y), x.line_to(S + 4, y), x.stroke()) for y in (8, 24, 40)]
        if kind == 'grid': x.set_line_width(2); x.move_to(0, 24); x.line_to(S, 24); x.move_to(24, 0); x.line_to(24, S); x.stroke()
        if kind == 'salt': x.set_line_width(2.4); [(x.move_to(a, b), x.line_to(a + 9, b - 5), x.stroke()) for a, b in ((6, 16), (30, 8), (20, 32), (36, 44))]
        p = cairo.SurfacePattern(s); p.set_extend(cairo.EXTEND_REPEAT); _prints[k] = p
    return _prints[k]
def box(c, x, y, w, h, col, rot=0, **k):
    c.save(); c.translate(x, y); c.rotate(rot); cut(c, [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)], col, **k); c.restore()
def slab(c, x0, y0, x1, y1, col, **k): cut(c, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], col, **k)
def disc(c, x, y, r, col, n=None, ry=None, rot=0, **k):
    n = n or max(9, min(26, int(7 + r / 9))); ry = ry or r; k.setdefault('jit', min(2.5, r * .04)); k.setdefault('sd', n * 7 + int(r)); c.save(); c.translate(x, y); c.rotate(rot); cut(c, [(math.cos(2 * math.pi * i / n) * r, math.sin(2 * math.pi * i / n) * ry) for i in range(n)], col, **k); c.restore()
def strip(c, x0, y0, x1, y1, w, col, w1=None, **k):
    a = math.atan2(y1 - y0, x1 - x0); nx, ny = -math.sin(a), math.cos(a); w1 = w1 or w; k.setdefault('jit', min(2, w * .06)); k.setdefault('sd', int(w * 3) + 5)
    cut(c, [(x0 + nx * w / 2, y0 + ny * w / 2), (x0 - nx * w / 2, y0 - ny * w / 2), (x1 - nx * w1 / 2, y1 - ny * w1 / 2), (x1 + nx * w1 / 2, y1 + ny * w1 / 2)], col, **k)
def pin(c, x, y, r=8):
    """A brass paper pin."""
    c.new_path(); c.arc(x + 1.5, y + 2.5, r, 0, 7); c.set_source_rgba(0, 0, 0, .3); c.fill(); c.arc(x, y, r, 0, 7); c.set_source_rgb(*rgb('C98A1F')); c.fill(); c.arc(x - r * .25, y - r * .3, r * .5, 0, 7); c.set_source_rgb(*rgb('FFE09A')); c.fill()
def dot(c, x, y, r, col, a=1): c.new_path(); c.arc(x, y, max(.1, r), 0, 7); c.set_source_rgba(*col, a); c.fill()
def line(c, pts, w, col, a=1, dash=None):
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_dash(dash or []); c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.set_source_rgba(*col, a); c.set_line_width(w); c.stroke(); c.set_dash([])

# ---------- lettering ----------
_t, _tc = surface(8, 8)
def width(s, size, font='Anton'): _tc.select_font_face(font); _tc.set_font_size(size); return _tc.text_extents(s)[4]
def ink(c, s, x, y, size, col=NAVY, align='c', font='Anton'):
    """Printed letters. y is the baseline."""
    c.select_font_face(font); c.set_font_size(size); w = c.text_extents(s)[4]; c.move_to(x - (w / 2 if align == 'c' else w if align == 'r' else 0), y); c.set_source_rgb(*col); c.show_text(s); return w
def letters(c, s, x, y, size, col=MUST, sh=.9, rot=0, align='c'):
    """Big letters cut out of paper."""
    c.save(); c.translate(x, y); c.rotate(rot); c.select_font_face('Anton'); c.set_font_size(size); w = c.text_extents(s)[4]; x0 = -(w / 2 if align == 'c' else w if align == 'r' else 0)
    def path(): c.new_path(); c.move_to(x0, 0); c.text_path(s)
    _shadow(c, path, sh); c.save(); c.translate(-2, -3); path(); c.set_source_rgb(*shade(col, -.45)); c.fill(); c.restore(); path(); c.set_source_rgb(*col); c.fill(); c.restore(); return w
def label(c, s, x, y, size=54, paper=CREAM, col=NAVY, rot=0, pad=26, sh=.8, pins=False):
    """A strip of paper with print on it. x, y is its middle."""
    w = width(s, size) + pad * 2; h = size * 1.42; c.save(); c.translate(x, y); c.rotate(rot); cut(c, [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)], paper, sh=sh); ink(c, s, 0, size * .40, size, col)
    if pins: pin(c, -w / 2 + 14, 0, 6); pin(c, w / 2 - 14, 0, 6)
    c.restore(); return w

# ---------- captions: one printed strip, the spoken word on yellow ----------
CAP_SZ, CAP_W, CAP_AT = (56, 1180, 985) if W > H else (80, 850, 1448)
def captions(L):
    out = []
    for o in L.values():
        ph, cur = [], []
        for i, w in enumerate(o.words):
            cur.append(w); full = width(' '.join(q[0] for q in cur), CAP_SZ)
            if w[0][-1] in '.?!:”' or (w[0][-1] == ',' and full > CAP_W * .38) or i + 1 == len(o.words): ph.append(cur); cur = []
        for p in ph:
            W_ = [width(q[0], CAP_SZ) for q in p]; sp = width(' ', CAP_SZ); tot = lambda a, b: sum(W_[a:b]) + sp * (b - a - 1); n = max(1, math.ceil(tot(0, len(p)) / CAP_W)); best = None
            while best is None:             # the most even way to break it into n strips
                def go(a, k):
                    if k == 1: return (tot(a, len(p)), [len(p)]) if tot(a, len(p)) <= CAP_W else None
                    r = [(max(tot(a, b), g[0]), [b] + g[1]) for b in range(a + 1, len(p) - k + 2) if tot(a, b) <= CAP_W for g in (go(b, k - 1),) if g]; return min(r, default=None)
                best = go(0, n); n += 1
            a = 0
            for b in best[1]: out.append(dict(words=p[a:b], key=o.key)); a = b
    for i, ch in enumerate(out): ch['t0'] = ch['words'][0][1] - .04; ch['t1'] = min(out[i + 1]['words'][0][1] - .04 if i + 1 < len(out) else 1e9, ch['words'][-1][2] + .5)
    return out
def draw_captions(c, chunks, t, y=None, paper=CREAM, col=NAVY, hot=MUST):
    y = y or CAP_AT
    for i, ch in enumerate(chunks):
        if ch['t0'] <= t < ch['t1']:
            ws = ch['words']; sp = width(' ', CAP_SZ); wd = [width(w[0], CAP_SZ) for w in ws]; full = sum(wd) + sp * (len(ws) - 1); h = CAP_SZ * 1.5; k = ease((t - ch['t0']) / .09)
            c.save(); c.translate(CX, y + 14 * (1 - k)); c.rotate((-.012, .010, -.006, .013)[i % 4]); cut(c, [(-full / 2 - 34, -h / 2), (full / 2 + 30, -h / 2 - 3), (full / 2 + 34, h / 2), (-full / 2 - 30, h / 2 + 3)], paper, sh=1.1, sd=i); x = -full / 2
            for (w, a, b), ww in zip(ws, wd):
                if a - .03 <= t < b + .06: c.rectangle(x - 9, -h * .37, ww + 18, h * .74); c.set_source_rgb(*hot); c.fill()
                ink(c, w, x, CAP_SZ * .40, CAP_SZ, col, 'l'); x += ww + sp
            c.restore(); return

# ---------- paper dolls ----------
def _limb(c, x, y, a1, a2, l, w, col, hand_, side, cuff=None, sh=.5):
    """Two strips with a pin at the shoulder and one at the elbow. Angles in degrees: 0 hangs down, 90 points away from the body, 180 up. a2 counts from the upper arm."""
    a, b = math.radians(a1), math.radians(a1 + a2); ex, ey = x + side * math.sin(a) * l, y + math.cos(a) * l; hx, hy = ex + side * math.sin(b) * l, ey + math.cos(b) * l
    disc(c, hx + side * math.sin(b) * w * .4, hy + math.cos(b) * w * .4, w * .62, hand_, 9, sh=sh); strip(c, ex, ey, hx, hy, w, col, w * .86, sh=sh); strip(c, x, y, ex, ey, w * 1.1, col, w, sh=sh)
    if cuff: strip(c, hx - side * math.sin(b) * w * .5, hy - math.cos(b) * w * .5, hx, hy, w * 1.02, cuff, sh=0)
    pin(c, ex, ey, w * .17); return hx + side * math.sin(b) * w * .4, hy + math.cos(b) * w * .4
def face(c, x, y, r, skin, hair=None, haircol=BROWN, hat=None, hatcol=MUST, look=(0, 0), mouth='flat', brow=0, blink=False, glasses=False, tash=False, tilt=0, beard=False, back=False, lamp=0, cheeks=True):
    c.save(); c.translate(x, y); c.rotate(tilt); q = r / 100
    if hair == 'long': cut(c, [(-112 * q, -60 * q), (-60 * q, -118 * q), (60 * q, -118 * q), (112 * q, -60 * q), (124 * q, 95 * q), (-124 * q, 95 * q)], haircol, sh=.5)
    if hair == 'bun': disc(c, 0, -128 * q, 44 * q, haircol, sh=.4)
    box(c, 0, 105 * q, 62 * q, 80 * q, shade(skin, .12), sh=0, jit=1)
    for s in (-1, 1): disc(c, s * 92 * q, 8 * q, 21 * q, shade(skin, .06), 9, sh=.3)
    cut(c, [(-88 * q, -72 * q), (-52 * q, -106 * q), (52 * q, -106 * q), (88 * q, -72 * q), (90 * q, 34 * q), (56 * q, 92 * q), (0, 108 * q), (-56 * q, 92 * q), (-90 * q, 34 * q)], skin, sh=.55, jit=2 * q)
    if back: cut(c, [(-94 * q, -72 * q), (-52 * q, -112 * q), (52 * q, -112 * q), (94 * q, -72 * q), (92 * q, 40 * q), (50 * q, 70 * q), (-50 * q, 70 * q), (-92 * q, 40 * q)], haircol, sh=.2)
    else:
        lx, ly = look[0] * 13 * q, look[1] * 10 * q
        if cheeks:
            for s in (-1, 1): dot(c, s * 58 * q + lx * .5, 36 * q, 17 * q, mix(skin, rgb('E0604A'), .42))
        if beard: cut(c, [(-90 * q, 6 * q), (-50 * q, 40 * q), (50 * q, 40 * q), (90 * q, 6 * q), (84 * q, 70 * q), (0, 138 * q), (-84 * q, 70 * q)], haircol, sh=.3)
        for s in (-1, 1):
            ex, ey = s * 36 * q + lx, -4 * q + ly
            if blink: line(c, [(ex - 12 * q, ey), (ex + 12 * q, ey)], 6 * q, INKY)
            elif mouth == 'gasp': dot(c, ex, ey, 21 * q, WHITE); dot(c, ex + lx * .5, ey + ly * .5, 9 * q, INKY)
            else: dot(c, ex, ey, 10.5 * q, INKY)
            line(c, [(ex - 18 * q, ey - (30 - s * brow * 9) * q), (ex + 18 * q, ey - (30 + s * brow * 9) * q)], 8 * q, haircol if haircol != WHITE else shade(WHITE, .35))
            if glasses: c.new_path(); c.arc(ex, ey, 27 * q, 0, 7); c.set_source_rgb(*INKY); c.set_line_width(5 * q); c.stroke()
        cut(c, [(lx - 4 * q, 2 * q + ly), (lx + 17 * q, 36 * q + ly), (lx - 12 * q, 37 * q + ly)], shade(skin, .14), sh=.2, jit=.6, edge=0)
        my = 62 * q + ly * .6; mx = lx * .8
        if tash: cut(c, [(mx - 46 * q, my - 2 * q), (mx - 20 * q, my - 22 * q), (mx, my - 14 * q), (mx + 20 * q, my - 22 * q), (mx + 46 * q, my - 2 * q), (mx + 18 * q, my + 2 * q), (mx, my - 4 * q), (mx - 18 * q, my + 2 * q)], haircol, sh=.25, jit=.8); my += 16 * q
        if mouth == 'flat': line(c, [(mx - 20 * q, my), (mx + 20 * q, my)], 7 * q, INKY)
        elif mouth == 'smile': c.new_path(); c.arc(mx, my - 20 * q, 28 * q, .5, math.pi - .5); c.set_source_rgb(*INKY); c.set_line_width(7 * q); c.stroke()
        elif mouth == 'frown': c.new_path(); c.arc(mx, my + 26 * q, 26 * q, math.pi + .6, 2 * math.pi - .6); c.set_source_rgb(*INKY); c.set_line_width(7 * q); c.stroke()
        elif mouth in ('o', 'gasp'): dot(c, mx, my + 4 * q, 13 * q, rgb('5A1F1A'))
        elif mouth in ('grin', 'talk'): cut(c, [(mx - 30 * q, my - 12 * q), (mx + 30 * q, my - 12 * q), (mx + 18 * q, my + 13 * q), (mx - 18 * q, my + 13 * q)], rgb('5A1F1A'), sh=0, edge=0, jit=.5); box(c, mx, my - 8 * q, 46 * q, 7 * q, WHITE, sh=0, edge=0, jit=0)
        if hair in ('short', 'long', 'bun'): cut(c, [(-94 * q, -40 * q), (-92 * q, -84 * q), (-50 * q, -120 * q), (52 * q, -120 * q), (94 * q, -82 * q), (94 * q, -38 * q), (76 * q, -62 * q), (20 * q, -76 * q), (-40 * q, -58 * q), (-76 * q, -64 * q)], haircol, sh=.35)
        if hair == 'side': cut(c, [(-96 * q, -20 * q), (-94 * q, -84 * q), (-40 * q, -122 * q), (60 * q, -118 * q), (96 * q, -70 * q), (94 * q, -30 * q), (74 * q, -70 * q), (-52 * q, -64 * q), (-78 * q, -30 * q)], haircol, sh=.35)
        if hair == 'curls': [disc(c, a * q, b * q, 34 * q, haircol, 9, sh=.3) for a, b in ((-84, -56), (-52, -98), (0, -112), (52, -98), (84, -56))]
        if hair == 'rim': [cut(c, [(s * 98 * q, -46 * q), (s * 104 * q, 22 * q), (s * 78 * q, 8 * q), (s * 78 * q, -44 * q)], haircol, sh=.3) for s in (-1, 1)]
    if hat == 'hard': cut(c, [(-96 * q, -62 * q), (-84 * q, -112 * q), (-42 * q, -146 * q), (42 * q, -146 * q), (84 * q, -112 * q), (96 * q, -62 * q)], hatcol, sh=.6); box(c, 0, -62 * q, 236 * q, 24 * q, shade(hatcol, .10), sh=.5); box(c, 0, -112 * q, 26 * q, 72 * q, shade(hatcol, -.22), sh=0)
    if hat == 'hard' and lamp is not None and lamp > 0: disc(c, 0, -96 * q, 28 * q, INKY, sh=.4); disc(c, 0, -96 * q, 20 * q, mix(rgb('8A8F99'), rgb('FFF3B0'), lamp), sh=0)
    if hat == 'flat': cut(c, [(-100 * q, -66 * q), (-88 * q, -112 * q), (-20 * q, -132 * q), (70 * q, -124 * q), (126 * q, -70 * q), (100 * q, -58 * q)], hatcol, sh=.6)
    if hat == 'chef': [disc(c, a * q, -168 * q, 48 * q, WHITE, sh=.4) for a in (-52, 0, 52)]; box(c, 0, -112 * q, 168 * q, 66 * q, shade(WHITE, .05), sh=.4)
    if hat == 'bowler': cut(c, [(-72 * q, -76 * q), (-66 * q, -136 * q), (-30 * q, -166 * q), (30 * q, -166 * q), (66 * q, -136 * q), (72 * q, -76 * q)], hatcol, sh=.6); box(c, 0, -80 * q, 224 * q, 20 * q, hatcol, sh=.5); box(c, 0, -98 * q, 140 * q, 16 * q, shade(hatcol, -.25), sh=0)
    if hat == 'cap': cut(c, [(-94 * q, -58 * q), (-86 * q, -108 * q), (-30 * q, -134 * q), (40 * q, -132 * q), (88 * q, -104 * q), (94 * q, -58 * q)], hatcol, sh=.5); cut(c, [(20 * q, -66 * q), (150 * q, -56 * q), (146 * q, -40 * q), (10 * q, -46 * q)], shade(hatcol, .15), sh=.5)
    c.restore()
def doll(c, x, y, s, skin=SKINS[0], coat=NAVY, legs=BROWN, armL=(12, 0), armR=(12, 0), lean=0, tie=None, shirt=None, apron=None, stripe=None, walk=0, flip=False, sit=False, legless=False, badge=None, **f):
    """A person. x, y: the ground between the feet, s: height. armL is the arm on the left of the picture. Gives back the places of both hands."""
    c.save(); c.translate(x, y); c.rotate(lean); c.scale(-1 if flip else 1, 1); q = s / 1000; w = 74 * q
    if not legless:
        for k in (-1, 1):
            fx = k * 58 * q + (walk * k * 70 * q); strip(c, k * 48 * q, -340 * q, fx, -26 * q, 84 * q, legs, 66 * q, sh=.4); cut(c, [(fx - 46 * q, 0), (fx - 40 * q, -40 * q), (fx + 34 * q, -40 * q), (fx + 58 * q, 0)], INKY, sh=.4)
    hl = _limb(c, -118 * q, -610 * q, *armL, 150 * q, w, shade(coat, .08), skin, -1, shirt)
    cut(c, [(-104 * q, -662 * q), (104 * q, -662 * q), (138 * q, -600 * q), (124 * q, -310 * q), (-124 * q, -310 * q), (-138 * q, -600 * q)], coat, sh=.7, jit=3 * q, tex=stripe)
    if shirt or tie: cut(c, [(-46 * q, -664 * q), (46 * q, -664 * q), (0, -500 * q)], shirt or WHITE, sh=0, edge=0)
    if tie: cut(c, [(-15 * q, -650 * q), (15 * q, -650 * q), (22 * q, -480 * q), (0, -452 * q), (-22 * q, -480 * q)], tie, sh=.25)
    if apron: cut(c, [(-72 * q, -590 * q), (72 * q, -590 * q), (112 * q, -470 * q), (116 * q, -240 * q), (-116 * q, -240 * q), (-112 * q, -470 * q)], apron, sh=.4)
    if badge: box(c, 66 * q, -560 * q, 54 * q, 40 * q, badge, sh=.2)
    face(c, 0, -790 * q, 118 * q, skin, **f)
    hr = _limb(c, 118 * q, -610 * q, *armR, 150 * q, w, coat, skin, 1, shirt); pin(c, -118 * q, -612 * q, w * .19); pin(c, 118 * q, -612 * q, w * .19)
    m = c.get_matrix(); base = cairo.Matrix(); c.restore(); inv = c.get_matrix(); inv.invert(); P = lambda p: inv.transform_point(*m.transform_point(*p)); return P(hl), P(hr)

# ---------- scenery ----------
def sheet(c, col, tex=None):
    c.set_source_rgb(*col); c.paint()
    if tex: c.set_source(_print(tex, shade(col, .07))); c.paint()
def ridge(c, y, col, amp=40, lam=260, ph=0, bottom=None, sd=1, sharp=False, x0=-60, x1=None, **k):
    """A hill, a wave or a cloud bank: paper with a cut top edge, down to `bottom`."""
    r = random.Random(sd); x1 = x1 or W + 60; n = int((x1 - x0) / (lam / (2 if sharp else 6))) + 1; a = [r.uniform(.6, 1.2) for _ in range(5)]
    pts = [(x, y - (amp * (1 if i % 2 else -1) * (.6 + .4 * a[i % 5]) if sharp else amp * (math.sin(x / lam * 2 * math.pi + ph) * .7 + math.sin(x / lam * 2.9 + ph * .6 + sd) * .4))) for i in range(n + 1) for x in (x0 + (x1 - x0) * i / n,)]
    cut(c, pts + [(x1, bottom or H + 60), (x0, bottom or H + 60)], col, jit=0, sd=sd, **k)
def cloud(c, x, y, s, col=WHITE, sh=1.0):
    cut(c, [(x - 150 * s, y + 34 * s), (x - 168 * s, y), (x - 130 * s, y - 38 * s), (x - 84 * s, y - 34 * s), (x - 56 * s, y - 84 * s), (x + 10 * s, y - 96 * s), (x + 58 * s, y - 56 * s), (x + 112 * s, y - 60 * s), (x + 158 * s, y - 18 * s), (x + 150 * s, y + 34 * s)], col, sh=sh); line(c, [(x, y - 90 * s), (x, y - 1500)], 2.5, BROWN, .35)     # it hangs on a thread
def tree(c, x, y, s, col=rgb('5E7F4B'), trunk=BROWN, kind=0, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); strip(c, 0, 0, 0, -90 * s, 20 * s, trunk, 12 * s, sh=.4)
    if kind: [cut(c, [(-w * s, -b * s), (0, -(b + 100) * s), (w * s, -b * s)], shade(col, .05 * i), sh=.5) for i, (w, b) in enumerate(((78, 70), (62, 128), (44, 184)))]
    else: disc(c, -34 * s, -120 * s, 52 * s, shade(col, .08), sh=.5); disc(c, 34 * s, -128 * s, 50 * s, shade(col, .04), sh=.5); disc(c, 0, -166 * s, 56 * s, col, sh=.5)
    c.restore()
def hourglass(c, x, y, s, p, sand=MUST, frame=BROWN, rot=0):
    """The mark of the channel. Once in a video, somewhere else each time. p: how much has run through."""
    c.save(); c.translate(x, y); c.rotate(rot); g = rgb('F7EBD0')
    cut(c, [(-70 * s, -120 * s), (70 * s, -120 * s), (62 * s, -50 * s), (10 * s, 0), (62 * s, 50 * s), (70 * s, 120 * s), (-70 * s, 120 * s), (-62 * s, 50 * s), (-10 * s, 0), (-62 * s, -50 * s)], g, sh=.8, jit=1)
    y0 = lerp(-96, -8, p); w0 = 62 if y0 < -50 else lerp(8, 58, (-y0) / 50)
    if p < .98: cut(c, [(-w0 * s, y0 * s), (w0 * s, y0 * s), (min(w0, 54) * s, max(y0, -46) * s), (5 * s, -2 * s), (-5 * s, -2 * s), (-min(w0, 54) * s, max(y0, -46) * s)], sand, sh=0, jit=0); line(c, [(0, 0), (0, 108 * s)], 6 * s, sand)
    h = lerp(4, 74, p); cut(c, [(-60 * s, 114 * s), (-50 * s, (114 - h * .55) * s), (0, (114 - h) * s), (50 * s, (114 - h * .55) * s), (60 * s, 114 * s)], sand, sh=0, jit=0)
    for k in (-1, 1): box(c, 0, k * 128 * s, 176 * s, 24 * s, frame, sh=.6)
    for k in (-1, 1): strip(c, k * 78 * s, -120 * s, k * 78 * s, 120 * s, 12 * s, frame, sh=.4)
    c.restore()
def arrow(c, x, y, l, w, col, rot=0, sh=.8): c.save(); c.translate(x, y); c.rotate(rot); cut(c, [(-l / 2, -w * .28), (l / 2 - w * .8, -w * .28), (l / 2 - w * .8, -w * .7), (l / 2, 0), (l / 2 - w * .8, w * .7), (l / 2 - w * .8, w * .28), (-l / 2, w * .28)], col, sh=sh); c.restore()
def rule(c, x, y0, y1, step, names, w=86, col=MUST, side=1):
    """A carpenter's rule that runs down the picture. names: {y: text}."""
    slab(c, x - w / 2, y0, x + w / 2, y1, col, sh=.8, jit=1, sd=3); y = y0 + step / 2
    while y < y1: line(c, [(x + side * w / 2 - side * 26, y), (x + side * w / 2 - side * 4, y)], 4, BROWN); y += step

# ---------- the box itself ----------
_grain = {}
def grain(c, a=1.0):
    """Paper fibres and a little print dust over everything: three sheets that take turns."""
    k = (_now[0] // 3) % 3
    if k not in _grain:
        import cv2
        r = np.random.default_rng(40 + k); n = r.normal(0, 1, (H, W)).astype(np.float32); f = cv2.GaussianBlur(n, (0, 0), 1.1) * 2.2 + cv2.GaussianBlur(n, (0, 0), 6, sigmaY=1.2) * 3.4 + cv2.GaussianBlur(n, (0, 0), 90) * 60 * .5
        g = np.clip(246 + f * 5.2, 205, 255); sp = r.random((H, W)) > .99994; g[cv2.dilate(sp.astype(np.uint8), np.ones((2, 2), np.uint8)) > 0] = 180
        s, x = surface(W, H); s.flush(); buf = np.frombuffer(s.get_data(), np.uint8).reshape(H, -1, 4); buf[:, :W, 0] = np.clip(g - 5, 0, 255); buf[:, :W, 1] = np.clip(g - 1, 0, 255); buf[:, :W, 2] = np.clip(g + 1, 0, 255); buf[:, :W, 3] = 255; s.mark_dirty(); _grain[k] = s
    c.save(); c.set_source_surface(_grain[k]); c.set_operator(cairo.OPERATOR_MULTIPLY); c.paint(); c.restore()
_frames = {}
def stage(c, col=NAVY, inner=BROWN, kind='wave', w=30):
    """The front of the box: two paper frames with their shadow on the scene."""
    key = (col, inner, kind, w)
    if key not in _frames:
        s, x = surface(W, H, True); r = random.Random(5)
        def ring(m, amp, colr, sh):
            pts = []; per = 2 * (W + H); n = int(per / (54 if kind == 'wave' else 14 if kind in ('scallop', 'flag') else 30 if kind == 'notch' else 17 if kind == 'perf' else 72))
            for i in range(n):
                d = per * i / n; k = amp * (math.sin(i * 1.7) * .5 + r.uniform(-.5, .5)) if kind == 'wave' else amp * (1 if i % 5 < 3 else -1) if kind == 'perf' else amp * (1 if i % 2 else -1) if kind == 'zig' else amp * (1.6 * abs(math.sin(math.pi * i / 6)) - .8) if kind == 'scallop' else amp * (2.4 * abs((i % 8) / 4 - 1) - 1.2) if kind == 'flag' else amp * (1 if i % 4 < 2 else -1) if kind == 'notch' else r.uniform(-3, 3); q = m + k
                pts.append((d, q) if d < W else (W - q, d - W) if d < W + H else (2 * W + H - d, H - q) if d < 2 * W + H else (q, per - d))
            pts = [(min(max(a, m - amp), W - m + amp), min(max(b, m - amp), H - m + amp)) for a, b in pts]
            def path(): x.new_path(); x.rectangle(-60, -60, W + 120, H + 120); x.move_to(*pts[0]); [x.line_to(*p) for p in pts[1:]]; x.close_path()
            x.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
            for a, k in SHADOW + [(.08, 2.3)]: x.save(); x.translate(8 * sh * k, 12 * sh * k); path(); x.set_source_rgba(.08, .04, .02, a); x.fill(); x.restore()
            path(); x.set_source_rgb(*colr); x.fill()
            x.set_line_width(3); x.new_path(); x.move_to(*pts[0]); [x.line_to(*p) for p in pts[1:]]; x.close_path(); x.set_source_rgba(1, 1, 1, .22); x.stroke()
        ring(w + 20, 9, inner, 1.5); ring(w, 7, col, 1.2); _frames[key] = s
        if kind == 'holes':         # the edge of an exercise book: punched holes down the left side
            for i in range(H // 64): dot(x, 17, 40 + 64 * i, 9.5, shade(col, .55)); dot(x, 18.5, 42 + 64 * i, 7.5, INKY)
    c.set_source_surface(_frames[key]); c.paint()

# ---------- cuts ----------
def slide(c, a, b, u, way=(1, 0)):
    """The next scene is pushed over the last one like a flat in a theater. a, b: functions that draw the two scenes."""
    a(); k = 1 - out_cubic(u); dx, dy = way[0] * W * k, way[1] * H * k; c.save()
    for al, q in ((.12, 34), (.16, 18)): c.rectangle(dx - way[0] * q, dy - way[1] * q, W, H); c.set_source_rgba(0, 0, 0, al); c.fill()
    c.translate(dx, dy); c.rectangle(0, 0, W, H); c.clip(); b(); c.restore()
class Show:
    """Puts a video together: shots = [(start, function(c, t, u, d))], slides = {name: direction}, frame = look of the box."""
    def __init__(s, shots, total, chunks, slides={}, frame={}, nocap=(), cap_y={}):
        s.SHOTS = [(round(a * STEP) / STEP, f) for a, f in shots]; s.SHOTS[0] = (0.0, shots[0][1]); s.TOTAL = total; s.STARTS = [a for a, _ in s.SHOTS] + [total]; s.chunks, s.slides, s.frame, s.cap_y = chunks, slides, frame, cap_y
    def one(s, c, i, t): a, b = s.STARTS[i], s.STARTS[i + 1]; c.save(); s.SHOTS[i][1](c, t - a, clamp((t - a) / (b - a)), b - a); c.restore()
    def draw(s, c, tt):
        t = hand(tt); _now[0] = int(round(t * STEP)); i = max(k for k, a in enumerate(s.STARTS[:-1]) if a <= t + 1e-4); a = s.STARTS[i]; nm = s.SHOTS[i][1].__name__
        c.set_source_rgb(*CREAM); c.paint()
        if nm in s.slides and i and t - a < .30: slide(c, lambda: s.one(c, i - 1, s.STARTS[i] - .01), lambda: s.one(c, i, t), (t - a + 1 / STEP) / .32, s.slides[nm])
        else: s.one(c, i, t)
        stage(c, **s.frame); draw_captions(c, s.chunks, tt, s.cap_y.get(nm)); grain(c)
