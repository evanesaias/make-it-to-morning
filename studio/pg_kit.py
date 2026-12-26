"""Look of Petty Gods (sample): a Greek vase that has come to life. Clay orange, black and cream, with aegean blue, wine and gold; patterned bands above and below; big eyes."""
import math, random
import numpy as np, cairocffi as cairo
from engine import W, H, FPS, CX, clamp, ease, out_back, out_cubic, lerp, ramp, surface, timeline, render, stills
from rig import rgb, mix
CLAY, CLAY2, CLAY3, BLK, CRM, GOLD, BLUE, SEA, WINE, RIB, SKIN, GREY, VIO = [rgb(x) for x in ('DE7B3F', 'C4602B', '8E3F1C', '1B1210', 'FAEBCD', 'F4B93A', '1E7F92', '0E3B49', '8C2A4A', 'EF3B2D', 'F9DDB8', '8D8791', '4B3A66')]
LW = 10
def curve(c, p, closed=True):
    n = len(p); g = (lambda i: p[i % n]) if closed else (lambda i: p[max(0, min(n - 1, i))]); c.move_to(*p[0])
    for i in range(n if closed else n - 1): a, b, d, e = g(i - 1), g(i), g(i + 1), g(i + 2); c.curve_to(b[0] + (d[0] - a[0]) / 6, b[1] + (d[1] - a[1]) / 6, d[0] - (e[0] - b[0]) / 6, d[1] - (e[1] - b[1]) / 6, *d)
    if closed: c.close_path()
def fin(c, col, lw=LW, edge=BLK):
    c.set_source_rgb(*col)
    if lw: c.fill_preserve(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*edge); c.set_line_width(lw); c.stroke()
    else: c.fill()
def blob(c, p, col, lw=LW, edge=BLK): c.new_path(); curve(c, p); fin(c, col, lw, edge)
def poly(c, p, col, lw=LW, edge=BLK): c.new_path(); c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); fin(c, col, lw, edge)
def rect(c, x, y, w, h, col, lw=0): poly(c, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], col, lw)
def circ(c, x, y, r, col, lw=LW, ry=None, edge=BLK): c.save(); c.translate(x, y); c.scale(1, (ry or r) / r); c.new_path(); c.arc(0, 0, r, 0, 7); c.restore(); fin(c, col, lw, edge)
def line(c, p, w, col=BLK, smooth=False, a=1):
    c.new_path(); (curve(c, p, False) if smooth else (c.move_to(*p[0]), [c.line_to(*q) for q in p[1:]])); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(*col, a); c.set_line_width(w); c.stroke()
def tube(c, p, w, col, lw=LW): line(c, p, w + lw * 1.8, BLK, True); line(c, p, w, col, True)
def glow(c, x, y, r, col, a=.8):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0); c.set_source(g); c.new_path(); c.arc(x, y, r, 0, 7); c.fill()
class At:
    def __init__(s, c, x, y, z=1, rot=0, sx=None): s.a = (c, x, y, max(.01, abs(z)), rot, sx)
    def __enter__(s): c, x, y, z, r, sx = s.a; c.save(); c.translate(x, y); c.rotate(r); c.scale(z * (sx or 1), z); return c
    def __exit__(s, *q): s.a[0].restore()
# ---- the vase ----
def meander(c, y, h=86, col=BLK, bg=CLAY, t=0):
    rect(c, 0, y, W, h, bg); rect(c, 0, y, W, 9, col); rect(c, 0, y + h - 9, W, 9, col); s = h - 18; u = s / 7; w = u * 9
    for i in range(-1, int(W / w) + 2):
        x = i * w + (t * 14) % w; line(c, [(x, y + 9 + u * 5.8), (x, y + 9 + u * 1.2), (x + u * 6, y + 9 + u * 1.2), (x + u * 6, y + 9 + u * 4.4), (x + u * 3, y + 9 + u * 4.4), (x + u * 3, y + 9 + u * 2.9)], u * .95, col); line(c, [(x, y + 9 + u * 5.8), (x + w, y + 9 + u * 5.8)], u * .95, col); line(c, [(x + w, y + 9 + u * 5.8), (x + w, y + 9 + u * 1.2)], u * .95, col)
_tex = []
def clay(c):
    """Grain and a few hairline cracks, so that it is pottery and not a screen."""
    if not _tex:
        r = np.random.default_rng(4); s, x = surface(W, H, True); s.flush(); b = np.frombuffer(s.get_data(), np.uint8).reshape(H, -1, 4); import cv2; g = cv2.resize(r.normal(0, 1, (H // 2, W // 2)).astype(np.float32), (W, H)); b[:, :W, 3] = np.clip(np.abs(g) * 13, 0, 40).astype(np.uint8); v = g > 0
        for k in range(3): b[:, :W, k] = np.where(v, b[:, :W, 3], 0)
        s.mark_dirty(); q = random.Random(8)
        for _ in range(7):
            a, d = q.choice([0, W]) + q.uniform(-60, 60), q.uniform(0, H); p = [(a, d)]
            for _ in range(6): a += q.uniform(-70, 70); d += q.uniform(20, 90); p.append((a, d))
            line(x, p, 2.4, BLK, a=.35)
        _tex.append(s)
    c.set_source_surface(_tex[0]); c.paint()
def frame(c, t, bg=CLAY, ink=BLK): meander(c, 0, 96, ink, bg, t); meander(c, H - 96, 96, ink, bg, -t); clay(c)
def ground(c, y, col=BLK, pat=True):
    rect(c, 0, y, W, H - y, col)
    if pat: [blob(c, [(x, y + 74), (x + 22, y + 34), (x + 44, y + 74), (x + 22, y + 92)], mix(col, CLAY, .55), 0) for x in range(-10, W, 66)]; rect(c, 0, y + 12, W, 6, mix(col, CLAY, .55)); rect(c, 0, y + 106, W, 6, mix(col, CLAY, .55))
# ---- faces and bodies ----
def eye(c, x, y, s, look, mood, k, t, iris=BLK):
    """One big vase eye. k: -1 left, 1 right."""
    if (t + .4) % 3.1 < .10 and mood != 'wide': line(c, [(x - 30 * s, y), (x, y + 8 * s), (x + 30 * s, y)], 9 * s, BLK, True); return
    h = dict(ok=26, wide=38, smug=15, angry=22, sad=25, sly=13, shut=0)[mood] * s
    if mood == 'shut': line(c, [(x - 30 * s, y - 2 * s), (x, y + 12 * s), (x + 30 * s, y - 2 * s)], 9 * s, BLK, True)
    else:
        p = [(x - 40 * s, y + 3 * s), (x - 16 * s, y - h), (x + 18 * s, y - h), (x + 40 * s, y + 3 * s), (x + 14 * s, y + h * .8), (x - 16 * s, y + h * .8)]; blob(c, p, (1, 1, .97), 7 * s); c.save(); c.new_path(); curve(c, p); c.clip(); r = (13 if mood == 'wide' else 19) * s; ex, ey = x + look[0] * 17 * s, y + look[1] * 13 * s
        if iris != BLK: circ(c, ex, ey, r * 1.35, iris, 0)
        circ(c, ex, ey, r * (.75 if iris != BLK else 1), BLK, 0); circ(c, ex + 6 * s, ey - 7 * s, 5 * s, (1, 1, 1), 0); c.restore(); line(c, [(x + k * 34 * s, y - 2 * s), (x + k * 54 * s, y - 12 * s)], 8 * s)
    b = dict(ok=(-52, -48), wide=(-66, -62), smug=(-34, -58), angry=(-26, -56), sad=(-60, -40), sly=(-34, -46), shut=(-46, -42))[mood]; line(c, [(x - k * 32 * s, y + b[0] * s), (x, y + (b[0] + b[1]) / 2 * s - 6 * s), (x + k * 36 * s, y + b[1] * s)], 10 * s, BLK, True)
def lips(c, x, y, s, kind, t=0):
    if kind == 'talk': q = .35 + .65 * abs(math.sin(t * 15)); blob(c, [(x - 30 * s, y), (x, y - 8 * s), (x + 30 * s, y), (x, y + 38 * s * q)], WINE, 6 * s)
    if kind == 'smile': line(c, [(x - 30 * s, y - 4 * s), (x, y + 13 * s), (x + 30 * s, y - 6 * s)], 8 * s, BLK, True)
    if kind == 'smirk': line(c, [(x - 24 * s, y + 5 * s), (x + 4 * s, y + 7 * s), (x + 32 * s, y - 12 * s)], 8 * s, BLK, True)
    if kind == 'flat': line(c, [(x - 25 * s, y + 3 * s), (x + 25 * s, y + 3 * s)], 8 * s)
    if kind == 'grit': rect(c, x - 32 * s, y - 9 * s, 64 * s, 25 * s, (1, 1, .97), 6 * s); [line(c, [(x + k * s, y - 8 * s), (x + k * s, y + 15 * s)], 4 * s) for k in (-14, 2, 17)]
    if kind == 'o': circ(c, x, y + 8 * s, 14 * s, WINE, 6 * s, 20 * s)
    if kind == 'sad': line(c, [(x - 24 * s, y + 12 * s), (x, y), (x + 24 * s, y + 12 * s)], 8 * s, BLK, True)
def ribbon(c, x, y, s, rot=0, t=0):
    """Arachne's red ribbon. It stays when everything else goes."""
    with At(c, x, y, s, rot): f = 6 * math.sin(t * 5); [line(c, [(0, 0), (k * 26, 40 + f * k), (k * 20, 78)], 15, RIB, True) for k in (-1, 1)]; [blob(c, [(0, 0), (k * 44, -34), (k * 58, 4), (k * 34, 24)], RIB, 7) for k in (-1, 1)]; circ(c, 0, 0, 13, RIB, 6)
def face(c, x, y, s, who, mood='ok', mth='smile', look=(0, 0), t=0, tilt=0, bald=0):
    """x, y: the middle of the face; 240 wide at s = 1."""
    with At(c, x, y, s, tilt):
        if who == 'arachne' and bald < 1:
            with At(c, 0, 0, 1): c.push_group(); blob(c, [(-128, -10), (-124, -110), (-50, -168), (50, -168), (124, -110), (132, 0), (120, 90), (0, 60), (-120, 90)], BLK, 8, BLK); circ(c, 40, -186, 62, BLK, 0); [line(c, [(-96 + 34 * i, -140 + 8 * abs(i - 3)), (-112 + 38 * i, -40)], 4, CLAY, a=.6) for i in range(7)]; c.pop_group_to_source(); c.paint_with_alpha(1 - bald)
        if who == 'nymph': blob(c, [(-130, 60), (-128, -80), (-60, -150), (60, -150), (128, -80), (130, 60), (100, 170), (0, 120), (-100, 170)], BLUE, 8); 
        if who == 'old': blob(c, [(-150, 130), (-150, -60), (-84, -164), (40, -178), (134, -100), (154, 40), (150, 150), (0, 190)], GREY, 9)
        if who == 'athena': blob(c, [(-118, 150), (-130, 0), (-90, -110), (90, -110), (130, 0), (118, 150), (0, 110)], CLAY3, 8)
        [circ(c, k * 104, 16, 20, SKIN, 7) for k in (-1, 1)] if who != 'old' else None
        blob(c, [(-98, -40), (-76, -104), (0, -122), (76, -104), (98, -40), (92, 40), (52, 108), (0, 128), (-52, 108), (-92, 40)], SKIN if who != 'nymph' else mix(SKIN, SEA, .12), 9)
        [circ(c, k * 66, 48, 20, mix(SKIN, RIB, .38), 0, 13) for k in (-1, 1)]
        iris = GOLD if who in ('athena', 'old') else BLK; [eye(c, k * 45 + look[0] * 5, -6, .92, look, mood, k, t, iris) for k in (-1, 1)]; line(c, [(4 + look[0] * 8, 6), (16 + look[0] * 10, 38), (2 + look[0] * 8, 44)], 7, BLK, True); lips(c, look[0] * 7, 76, .95, mth, t)
        if who == 'arachne':
            if bald < 1: c.push_group(); blob(c, [(-100, -36), (-92, -100), (-20, -136), (60, -130), (102, -76), (102, -30), (60, -84), (0, -94), (-50, -84)], BLK, 0); c.pop_group_to_source(); c.paint_with_alpha(1 - bald)
            circ(c, 58, 66, 6, BLK, 0); ribbon(c, 44, -132, .92, .12, t)
        if who == 'old': blob(c, [(-104, -30), (-96, -96), (-20, -134), (66, -124), (106, -60), (106, -24), (56, -86), (-40, -92)], CRM, 7); [line(c, [(k * 72, 20), (k * 88, 30)], 5) for k in (-1, 1)]; [line(c, [(k * 36, 104), (k * 48, 84)], 5) for k in (-1, 1)]; circ(c, 0, 124, 9, mix(SKIN, CLAY2, .5), 5)
        if who == 'nymph': [blob(c, [(x, -132 + a), (x - 22, -176 + a), (x + 6, -200 + a), (x + 22, -160 + a)], rgb('4C9A5B'), 6) for x, a in ((-80, 30), (-40, 6), (0, 0), (40, 6), (80, 30))]; blob(c, [(-100, -30), (-90, -100), (0, -132), (90, -100), (100, -30), (40, -92), (-30, -92)], BLUE, 0)
        if who == 'athena':
            blob(c, [(-20, -150), (-60, -250), (30, -330), (170, -300), (230, -170), (220, -30), (176, 60), (160, -60), (110, -150), (40, -180)], WINE, 9); [line(c, [(6 + 32 * i, -178 + 10 * i * (i > 2)), (30 + 42 * i, -268 + 26 * i)], 6, mix(WINE, CRM, .5)) for i in range(5)]
            blob(c, [(-124, 10), (-126, -90), (-66, -160), (0, -176), (66, -160), (126, -90), (124, 10), (100, 20), (94, -50), (36, -84), (0, -40), (-36, -84), (-94, -50), (-100, 20)], GOLD, 9); [circ(c, k * 70, -112, 15, CLAY2, 6) for k in (-1, 1)]; line(c, [(0, -168), (0, -56)], 6)
def arm(c, x, y, hx, hy, col, w=34, bend=None, side=0, skin=SKIN, sleeve=True, fingers=True):
    """Shoulder to hand; bend -1 or 1 says which way the elbow goes."""
    d = math.dist((x, y), (hx, hy)); L_ = max(150, d / 1.92); m = math.sqrt(max(0, L_ * L_ - d * d / 4)); ux, uy = (hx - x) / (d or 1), (hy - y) / (d or 1); E_ = [((x + hx) / 2 - uy * m * b, (y + hy) / 2 + ux * m * b) for b in (1, -1)]; ex, ey = E_[0 if (bend or 0) > 0 else 1] if bend else max(E_, key=lambda q: q[1] * .8 + side * q[0])
    line(c, [(x, y), (ex, ey), (hx, hy)], w + 17); line(c, [(x, y), (ex, ey), (hx, hy)], w, skin)
    if sleeve: q = (lerp(x, ex, .62), lerp(y, ey, .62)); line(c, [(x, y), q], w + 34); line(c, [(x, y), q], w + 17, col)
    circ(c, hx, hy, w * .72, skin, 8)
    if fingers: a = math.atan2(hy - ey, hx - ex); [line(c, [(hx, hy), (hx + math.cos(a + k) * w * 1.12, hy + math.sin(a + k) * w * 1.12)], w * .40 + 9) for k in (-.42, 0, .40)]; [line(c, [(hx, hy), (hx + math.cos(a + k) * w * 1.12, hy + math.sin(a + k) * w * 1.12)], w * .40, skin) for k in (-.42, 0, .40)]
DRESS = dict(arachne=(CRM, BLUE), nymph=(rgb('4C9A5B'), CRM), athena=(BLUE, GOLD), old=(VIO, GREY))
def gown(c, x, y, s, who, sway=0, h=560, scales=True):
    """A long dress. x, y: the ground."""
    col, trim = DRESS[who]
    with At(c, x, y, s):
        blob(c, [(-84, -h), (84, -h), (104, -h + 120), (92, -h * .56), (150 + sway, -90), (168 + sway, 0), (0, 14), (-168 + sway, 0), (-150 + sway, -90), (-92, -h * .56), (-104, -h + 120)], col, 10)
        [line(c, [(a * 66, -h * .54), (a * 90 + sway * .6, -h * .28), (a * 118 + sway, -84)], 5, mix(col, BLK, .5), True) for a in (-1, -.5, 0, .5, 1)]; line(c, [(-150 + sway, -70), (0, -56), (150 + sway, -70)], 20, trim, True); line(c, [(-94, -h * .56), (0, -h * .56 + 12), (94, -h * .56)], 22, trim, True)
        if who == 'athena' and scales: [circ(c, -60 + 40 * i, -h + 64 + 34 * j, 21, GOLD if (i + j) % 2 else CLAY, 5) for j in range(3) for i in range(4)]
def body(c, x, y, s, who, mood='ok', mth='smile', look=(0, 0), t=0, L=None, R=None, tilt=0, bald=0, back=(), h=560):
    """Whole figure, about 860 high. L, R: where the hands are, in the picture (None: resting)."""
    sh = y - (h - 50) * s; hd = y - (h + 130) * s; sw = 7 * math.sin(t * 2); col = DRESS[who][0]
    for k, q in ((-1, L), (1, R)):
        if k in back: arm(c, x + k * 78 * s, sh, *(q or (x + k * 150 * s, y - 250 * s)), col, 34 * s, None, k)
    gown(c, x, y, s, who, sw, h); line(c, [(x, sh - 10 * s), (x, hd + 70 * s)], 62 * s); line(c, [(x, sh - 10 * s), (x, hd + 70 * s)], 44 * s, SKIN)
    for k, q in ((-1, L), (1, R)):
        if k not in back: arm(c, x + k * 78 * s, sh, *(q or (x + k * 150 * s, y - 250 * s)), col, 34 * s, None, k)
    face(c, x, hd + 5 * s * math.sin(t * 2.4), s, who, mood, mth, look, t, tilt, bald)
def bust(c, x, y, s, who, mood='ok', mth='smile', look=(0, 0), t=0, tilt=0, bald=0, L=None, R=None, scales=True):
    """Close up: head, neck, shoulders. x, y: the middle of the face."""
    q = s * 1.12; sh = y + 176 * s; gown(c, x, sh + 555 * q, q, who, 0, 555, scales); col = DRESS[who][0]
    for k, h in ((-1, L), (1, R)): arm(c, x + k * 82 * q, sh + 48 * q, *(h or (x + k * 190 * q, sh + 380 * q)), col, 40 * q, None, k)
    line(c, [(x, sh + 26 * s), (x, y + 80 * s)], 84 * s); line(c, [(x, sh + 26 * s), (x, y + 80 * s)], 64 * s, SKIN); line(c, [(x - 60 * q, sh + 4), (x, sh + 34 * q), (x + 60 * q, sh + 4)], 14 * q, DRESS[who][1], True); face(c, x, y, s, who, mood, mth, look, t, tilt, bald)
def owl(c, x, y, s, t, mood='ok', shawl=False, cover=0):
    with At(c, x, y, s):
        [line(c, [(k * 20, -8), (k * 26, 12)], 10, GOLD) for k in (-1, 1)]; blob(c, [(-62, -40), (-66, -120), (-58, -178), (-30, -160), (30, -160), (58, -178), (66, -120), (62, -40), (0, 0)], CLAY3, 9); [line(c, [(-22 + 22 * (i % 3), -70 + 18 * (i // 3)), (-14 + 22 * (i % 3), -62 + 18 * (i // 3))], 5, CRM) for i in range(6)]
        for k in (-1, 1): circ(c, k * 28, -118, 28 if mood == 'wide' else 25, CRM, 7); circ(c, k * 28 + 4 * math.sin(t * 1.4), -118, 7 if mood == 'wide' else 12, BLK, 0)
        poly(c, [(-9, -102), (9, -102), (0, -82)], GOLD, 5)
        if shawl: blob(c, [(-78, -60), (-80, -140), (-40, -192), (40, -192), (80, -140), (78, -60), (56, -130), (0, -166), (-56, -130)], GREY, 8)
        if cover > 0: [blob(c, [(k * 66, -40), (k * 84, -100), (k * lerp(80, 6, cover), -150), (k * lerp(70, 2, cover), -90), (k * 40, -50)], CLAY2, 8) for k in (-1, 1)]
def spider(c, x, y, s, t, mood='ok', mth='flat', look=(0, 0), crawl=1, rib=True):
    """What is left of her: the eyes, the mole, the ribbon."""
    with At(c, x, y, s):
        for k in (-1, 1):
            for i in range(4): a = (-.9, -.35, .25, .85)[i]; w = .10 * math.sin(t * 8 + i * 1.7 + k) * crawl; p = [(k * 60, 6 + 14 * i - 20), (k * (150 + 16 * (i in (1, 2))), -96 + 62 * i + 90 * w), (k * (212 + 14 * (i in (1, 2))), 10 + 74 * i - 40 + 140 * w)]; line(c, p, 23); line(c, p, 9, CLAY)
        circ(c, 0, -10, 108, BLK, 0, 98); c.new_path(); c.arc(0, -10, 104, 3.5, 5.9); c.set_source_rgb(*CLAY); c.set_line_width(6); c.stroke(); [eye(c, k * 44, -14, .95, look, mood, k, t) for k in (-1, 1)]; 
        c.save(); [line(c, [(k * 44 - 32, -14 + dict(ok=-50, smug=-46).get(mood, -48)), (k * 44 + 32, -14 - 48)], 9, CLAY, True) for k in (-1, 1)] if mood != 'shut' else None; c.restore()
        if mth == 'smirk': line(c, [(-20, 50), (4, 52), (28, 36)], 8, CLAY, True)
        elif mth == 'flat': line(c, [(-18, 48), (18, 48)], 8, CLAY)
        elif mth == 'sad': line(c, [(-20, 56), (0, 45), (20, 56)], 8, CLAY, True)
        circ(c, 62, 44, 6, CLAY, 0)
        if rib: ribbon(c, 40, -106, .8, .12, t)
def web(c, x, y, r, k=1, col=CRM, w=5, n=12, a0=0, spread=2 * math.pi, rings=9, torn=0):
    A = [a0 + spread * i / n for i in range(n + (spread < 6.2))]; [line(c, [(x, y), (x + math.cos(a) * r * min(1, k * 2), y + math.sin(a) * r * min(1, k * 2))], w, col) for a in A]
    tot = rings * (len(A) - (spread < 6.2)); m = clamp(k * 1.5 - .5) * tot; j = 0
    for q in range(rings):
        rr = r * (q + 1.2) / (rings + .6)
        for i in range(len(A) - (1 if spread < 6.2 else 0)):
            j += 1
            if j > m: return
            a, b = A[i], A[(i + 1) % len(A)]; b = b if b > a else b + 2 * math.pi; md = (a + b) / 2; line(c, [(x + math.cos(a) * rr, y + math.sin(a) * rr), (x + math.cos(md) * rr * .90, y + math.sin(md) * rr * .90), (x + math.cos(b) * rr, y + math.sin(b) * rr)], w * .8, col, True)
def column(c, x, y0, y1, w, col=CRM): rect(c, x - w * .7, y0, w * 1.4, 46, col, 9); rect(c, x - w * .7, y1 - 40, w * 1.4, 40, col, 9); rect(c, x - w / 2, y0 + 46, w, y1 - y0 - 86, col, 9); [line(c, [(x - w * .28 + w * .28 * i, y0 + 66), (x - w * .28 + w * .28 * i, y1 - 60)], 6, mix(col, CLAY2, .7)) for i in range(3)]
# ---- captions ----
F, Z = 'Caprasimo', 74
_t, _tc = surface(8, 8)
def width(s, z): _tc.select_font_face(F); _tc.set_font_size(z); return _tc.text_extents(s)[4]
def text(c, s, x, y, z, col=CRM, edge=BLK, k=1, rot=0, maxw=940):
    if k <= 0: return
    z = min(z, z * maxw / max(1, width(s, z)))
    with At(c, x, y, k, rot):
        c.select_font_face(F); c.set_font_size(z); w = c.text_extents(s)[4]; c.set_line_join(cairo.LINE_JOIN_ROUND)
        if edge: c.new_path(); c.move_to(-w / 2, z * .33); c.text_path(s); c.set_source_rgb(*edge); c.set_line_width(z * .24); c.stroke()
        c.new_path(); c.move_to(-w / 2, z * .33); c.text_path(s); c.set_source_rgb(*col); c.fill()
SAYCOL = dict(narrator=(CRM, GOLD), arachne=(rgb('FFB3A6'), RIB), athena=(GOLD, CRM), oldlady=(rgb('D8CFE6'), CRM))
def captions(L):
    out = []
    for o in L.values():
        cur = []
        for i, w in enumerate(o.words):
            cur.append(w); full = width(' '.join(q[0] for q in cur), Z); nx = o.words[i + 1][0] if i + 1 < len(o.words) else None
            if nx is None or w[0][-1] in '.?!' or full + width(' ' + nx, Z) > 800 or (w[0][-1] == ',' and full > 300): out.append(dict(words=cur, who=o.who)); cur = []
    for i, q in enumerate(out): q['t0'] = q['words'][0][1] - .04; q['t1'] = min(out[i + 1]['words'][0][1] - .04 if i + 1 < len(out) else 1e9, q['words'][-1][2] + .45)
    return out
def draw_caps(c, CH, t, y=1490):
    for q in CH:
        if q['t0'] <= t < q['t1']:
            col, hot = SAYCOL[q['who']]; ws = q['words']; sp = width(' ', Z); wd = [width(w[0], Z) for w in ws]; full = sum(wd) + sp * (len(ws) - 1); k = out_back((t - q['t0']) / .14, 1.3); x = -full / 2
            with At(c, CX, y, .92 + .08 * k):
                poly(c, [(-full / 2 - 74, 0), (-full / 2 - 34, -66), (full / 2 + 34, -66), (full / 2 + 74, 0), (full / 2 + 34, 66), (-full / 2 - 34, 66)], BLK, 8, hot if q['who'] != 'narrator' else CLAY); c.select_font_face(F); c.set_font_size(Z)
                for (w, a, b), ww in zip(ws, wd): on = a - .03 <= t; c.move_to(x, 25); c.set_source_rgb(*(hot if on and t < b + .05 else col)); c.show_text(w); x += ww + sp
            return
