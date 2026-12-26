"""Dusty Disasters DS03: Acoustic Kitty, the CIA's wired cat, told as a performance review. A red thread is the wire, and also the way the cat really went.
python3 dds03.py sheet | render out.mp4 [t0 t1] | info"""
import sys
from dd_kit import *
G = .06
PLAN = [('hook', 0, G), ('gear', G, G), ('job', G, G), ('good', G, .20), ('bad', G, .62), ('went', G, .10), ('cost', G, G), ('taxi', G, .12), ('home', G, .16), ('memo', G, .14), ('end', G, 1.05)]
L, TOTAL = timeline('dds03', PLAN, .06); TOTAL = round(TOTAL * 30) / 30
hook, gear, job, good, bad, went, cost, taxi, home, memo, end = [L[k] for k, _, _ in PLAN]
PLUM, PLUM2, MINT, MINT2, RED, FUR, FUR2, BELLY, PINK = rgb('4B3358'), rgb('33223F'), rgb('9CCBB5'), rgb('5F9E8A'), rgb('D8372B'), rgb('7C8796'), rgb('5A6472'), rgb('F1E9DA'), rgb('E59C94')
GRASS, WOOD, STEEL, BLACK, OFFICE = rgb('93AE62'), rgb('B07B45'), rgb('9AA5AD'), rgb('25222C'), rgb('C9BE9C')
EYE = rgb('E8D34A')
# ---------- the cat ----------
def yarn(c, pts, w=11, col=RED, u=1.0):
    """The red thread, with a small shadow. u: how much of it is there."""
    n = max(2, int(len(pts) * u)); p = pts[:n]
    if len(p) < 2: return
    line(c, [(x + 4, y + 7) for x, y in p], w, BROWN, .28); line(c, p, w, col); line(c, [(x - 1, y - 2) for x, y in p], w * .3, shade(col, -.4), .8)
def curve(P, k=14):
    """A smooth line through the points P."""
    out = []; Q = [P[0]] + list(P) + [P[-1]]
    for i in range(1, len(Q) - 2):
        a, b, d, e = Q[i - 1:i + 3]
        for j in range(k): t = j / k; out.append(tuple(.5 * (2 * b[m] + (d[m] - a[m]) * t + (2 * a[m] - 5 * b[m] + 4 * d[m] - e[m]) * t * t + (3 * b[m] - a[m] - 3 * d[m] + e[m]) * t ** 3) for m in (0, 1)))
    return out + [P[-1]]
def cat_head(c, x, y, r, look=(0, 0), blink=False, mood='flat', tilt=0, wide=0, back=False, ear=0, sh=.7):
    c.save(); c.translate(x, y); c.rotate(tilt); q = r / 100
    for s in (-1, 1): e = ear * (s > 0); cut(c, [(s * 26 * q, -72 * q), (s * (74 + 10 * e) * q, (-152 - 8 * e) * q), (s * 98 * q, -34 * q)], FUR, sh=sh * .7, jit=1.5 * q); back or cut(c, [(s * 45 * q, -76 * q), (s * (73 + 8 * e) * q, -126 * q), (s * 86 * q, -52 * q)], PINK, sh=0, edge=0, jit=q)
    cut(c, [(-60 * q, -84 * q), (60 * q, -84 * q), (106 * q, -34 * q), (112 * q, 22 * q), (70 * q, 78 * q), (0, 94 * q), (-70 * q, 78 * q), (-112 * q, 22 * q), (-106 * q, -34 * q)], FUR, sh=sh, jit=2 * q)
    for a in (-28, 0, 28): cut(c, [((a - 9) * q, -86 * q), ((a + 9) * q, -86 * q), (a * .8 * q, (-44 if a else -34) * q)], FUR2, sh=0, edge=0, jit=q)
    if not back:
        for s in (-1, 1): [cut(c, [(s * 111 * q, (b - 7) * q), (s * 111 * q, (b + 7) * q), (s * 80 * q, b * q)], FUR2, sh=0, edge=0, jit=q) for b in (-8, 18)]
        lx, ly = look[0] * 9 * q, look[1] * 9 * q
        disc(c, -21 * q, 47 * q, 30 * q, BELLY, 11, sh=.15); disc(c, 21 * q, 47 * q, 30 * q, BELLY, 11, sh=.15); disc(c, 0, 72 * q, 20 * q, BELLY, 9, sh=0, edge=0)
        for s in (-1, 1):
            ex, ey = s * 44 * q, -6 * q
            if blink: line(c, [(ex - 22 * q, ey + 2 * q), (ex, ey + 9 * q), (ex + 22 * q, ey + 2 * q)], 7 * q, INKY)
            else:
                disc(c, ex, ey, 27 * q, EYE, 12, ry=(24 + 5 * wide) * q, sh=.1); disc(c, ex + lx, ey + ly, (8 + 10 * wide) * q, INKY, 9, ry=19 * q, sh=0, edge=0); dot(c, ex + lx - 4 * q, ey + ly - 8 * q, 4.5 * q, WHITE)
                if mood in ('bored', 'judge'): cut(c, [(ex - 32 * q, ey - 32 * q), (ex + 32 * q, ey - 32 * q), (ex + 32 * q, ey - (6 if mood == 'bored' else 6 + s * 8) * q), (ex - 32 * q, ey - (6 if mood == 'bored' else 6 - s * 8) * q)], shade(FUR, .1), sh=.15, edge=0, jit=q)
        cut(c, [(-15 * q, 22 * q), (15 * q, 22 * q), (0, 40 * q)], PINK, sh=.2, jit=.6 * q)
        if mood == 'meow': disc(c, 0, 66 * q, 17 * q, rgb('7A2A2A'), 10, ry=21 * q, sh=0); disc(c, 0, 76 * q, 10 * q, PINK, 8, ry=7 * q, sh=0, edge=0)
        elif mood == 'happy': line(c, [(-24 * q, 50 * q), (-12 * q, 60 * q), (0, 50 * q), (12 * q, 60 * q), (24 * q, 50 * q)], 5 * q, INKY)
        else: line(c, [(0, 40 * q), (0, 52 * q)], 5 * q, INKY); line(c, [(-16 * q, 60 * q), (0, 52 * q), (16 * q, 60 * q)], 5 * q, INKY)
        for s in (-1, 1): [line(c, [(s * 46 * q, (44 + 8 * k) * q), (s * 132 * q, (36 + 22 * k) * q)], 3 * q, WHITE, .95) for k in (-1, 0, 1)]
    c.restore()
def tail(c, x, y, l, bend, w, up=1.0, sway=0):
    """Five strips that bend."""
    a = -math.pi / 2 * up + sway * .3; k = l / 5
    for i in range(5): x1, y1 = x + math.cos(a) * k, y + math.sin(a) * k; strip(c, x, y, x1 + math.cos(a) * 6, y1 + math.sin(a) * 6, w * (1 - .08 * i), (FUR, FUR2)[i % 2], w * (.92 - .08 * i), sh=.45); x, y = x1, y1; a += bend / 5 + sway * .14 * i
    disc(c, x, y, w * .36, FUR2, 8, sh=.3); return x, y
def cat_walk(c, x, y, s, ph=0, flip=False, wire=0, look=(0, 0), mood='flat', still=False, blink=False, sway=0, **h):
    """From the side. x, y: the ground under it, s: height of the back is about .55 s."""
    c.save(); c.translate(x, y); c.scale((-1 if flip else 1) * s / 100, s / 100); tail(c, -72, -58, 92, .9, 15, 1.0, sway + .3 * math.sin(ph))
    for i, (lx, far) in enumerate(((48, 1), (-52, 1), (62, 0), (-64, 0))):
        a = 0 if still else math.sin(ph + (0, math.pi, math.pi, 0)[i]) * 19; strip(c, lx, -40, lx + a, -4, 19, shade(FUR, .22) if far else FUR, 15, sh=.35); disc(c, lx + a + 4, -4, 11, BELLY if not far else shade(BELLY, .2), 9, ry=7, sh=.3)
    cut(c, [(-86, -58), (-70, -76), (-20, -72), (36, -78), (74, -72), (82, -48), (64, -28), (0, -22), (-62, -26), (-84, -40)], FUR, sh=.7, jit=1.2); [cut(c, [(a - 7, -75), (a + 7, -75), (a - 1, -48)], FUR2, sh=0, edge=0, jit=.6) for a in (-48, -22, 4, 30)]
    if wire: yarn(c, curve([(118, -126), (104, -104), (70, -92), (44, -84), (0, -80), (-50, -80), (-72, -66), (-74, -110), (-70, -150)]), 5, u=wire)
    cat_head(c, 88, -92, 40, look, blink, mood, .04 * math.sin(ph * 2), sh=.6, **h); c.restore()
def cat_sit(c, x, y, s, look=(0, 0), blink=False, mood='flat', tilt=0, back=False, sway=0, wide=0, ear=0, flip=False, paw=0):
    """Sitting, from the front or from behind. s: height of the body without the ears."""
    c.save(); c.translate(x, y); c.scale((-1 if flip else 1) * s / 200, s / 200); tail(c, 54, -14, 128, -2.0, 20, .15, sway)
    cut(c, [(-34, -124), (34, -124), (60, -70), (74, -14), (56, 0), (-56, 0), (-74, -14), (-60, -70)], FUR, sh=.8, jit=1.5)
    if back: [cut(c, [(-34 - 6 * i, -104 + 30 * i), (34 + 6 * i, -104 + 30 * i), (0, -90 + 30 * i)], FUR2, sh=0, edge=0) for i in range(3)]
    else:
        cut(c, [(-24, -118), (24, -118), (30, -60), (0, -34), (-30, -60)], BELLY, sh=.1, jit=1.5)
        for k in (-1, 1): p = paw if k > 0 else 0; strip(c, k * 21, -74, k * 23 + 34 * p, -10 - 92 * p, 25, FUR, 22, sh=.35); disc(c, k * 23 + 34 * p, -8 - 98 * p, 17, BELLY, 10, ry=11 + 5 * p, sh=.35)
    cat_head(c, 0, -166, 56, look, blink, mood, tilt, wide, back, ear); c.restore()
def cat_sleep(c, x, y, s, t=0):
    c.save(); c.translate(x, y); b = 1 + .025 * math.sin(t * 2.6); c.scale(s / 100, s / 100 * b); cut(c, [(-104, 0), (-112, -40), (-70, -86), (0, -98), (70, -84), (108, -40), (100, 0)], FUR, sh=.9, jit=1.5); [cut(c, [(a - 8, -92 + abs(a) * .22), (a + 8, -92 + abs(a) * .22), (a, -58)], FUR2, sh=0, edge=0) for a in (-20, 12, 44)]
    cat_head(c, -58, -36, 44, blink=True, mood='happy', tilt=-.12); P = curve([(98, -14), (60, 6), (0, 4), (-40, -2)], 5); [strip(c, *P[i], *P[i + 1], 21, (FUR, FUR2)[i // 3 % 2], sh=.3) for i in range(len(P) - 1)]; c.restore()
# ---------- people and things ----------
def agent(c, x, y, s, shades=True, phones=False, k=0, **f):
    f.setdefault('hat', 'fed'); hat = f.pop('hat'); r = doll(c, x, y, s, skin=SKINS[(0, 2, 4, 1)[k % 4]], coat=(BLACK, rgb('5B5548'), rgb('3D4A5C'), rgb('6A4E42'))[k % 4], shirt=WHITE, tie=(RED, BLACK, MUST, MINT2)[k % 4], legs=BLACK, hair=('side', 'short')[k % 2], haircol=(BROWN, INKY, rgb('8B8178'), rgb('4A3324'))[k % 4], **f); q = s / 1000 * 1.18; l = f.get('lean', 0); hx, hy = x + 790 * s / 1000 * math.sin(l), y - 790 * s / 1000 * math.cos(l)
    c.save(); c.translate(hx, hy); c.rotate(l); lx = f.get('look', (0, 0))[0] * 13 * q
    if shades: [cut(c, [(lx + a * 36 * q - 31 * q, -20 * q), (lx + a * 36 * q + 31 * q, -20 * q), (lx + a * 36 * q + 24 * q, 17 * q), (lx + a * 36 * q - 24 * q, 17 * q)], INKY, sh=.25, jit=q) for a in (-1, 1)]; line(c, [(lx - 90 * q, -14 * q), (lx + 90 * q, -14 * q)], 6 * q, INKY)
    if hat: cut(c, [(-78 * q, -82 * q), (-70 * q, -150 * q), (-18 * q, -140 * q), (0, -150 * q), (30 * q, -142 * q), (70 * q, -152 * q), (78 * q, -82 * q)], rgb('6E6456') if k % 2 else rgb('4A4652'), sh=.5); box(c, 0, -88 * q, 160 * q, 20 * q, INKY, sh=0); cut(c, [(-140 * q, -80 * q), (140 * q, -80 * q), (120 * q, -60 * q), (-120 * q, -60 * q)], rgb('6E6456') if k % 2 else rgb('4A4652'), sh=.5)
    if phones: c.new_path(); c.arc(0, -10 * q, 106 * q, math.pi * 1.02, -math.pi * .02); c.set_source_rgb(*INKY); c.set_line_width(16 * q); c.stroke(); [disc(c, a * 102 * q, 8 * q, 34 * q, RED, 10, sh=.4) for a in (-1, 1)]
    c.restore(); return r
def reels(c, x, y, s, t, on=True):
    """A tape recorder."""
    c.save(); c.translate(x, y); c.scale(s, s); box(c, 0, 0, 340, 300, STEEL, sh=1.1); box(c, 0, -46, 306, 164, shade(STEEL, .35), sh=0)
    for a in (-78, 78): disc(c, a, -46, 66, CREAM, 18, sh=.4); disc(c, a, -46, 50, rgb('6B4A3A'), 16, sh=0); [box(c, a + 0, -46, 16, 92, CREAM, t * 3.2 * on + i * math.pi / 3, sh=0, edge=0, jit=0) for i in range(3)]; disc(c, a, -46, 13, BLACK, 8, sh=0)
    [disc(c, -110 + i * 44, 92, 15, (RED, MUST, CREAM, CREAM)[i], 9, sh=.3) for i in range(4)]; box(c, 106, 92, 84, 50, CREAM, sh=.2); a = -2.2 + (1.2 * abs(math.sin(t * 7)) if on else 0); line(c, [(106, 112), (106 + math.cos(a) * 36, 112 + math.sin(a) * 36)], 5, RED); c.restore()
def bench(c, x, y, w, s=1.0): [strip(c, x + a * w * .4, y, x + a * w * .4, y - 260 * s, 24 * s, BLACK, sh=.5) for a in (-1, 1)]; [slab(c, x - w / 2, y - b * s, x + w / 2, y - (b - 34) * s, shade(WOOD, .06 * i), sh=.7, sd=i) for i, b in enumerate((262, 216, 120))]
def stranger(c, x, y, s, k=0, **f): return doll(c, x, y, s, skin=SKINS[(1, 0)[k]], coat=(rgb('7A6A4A'), rgb('55606E'))[k], legs=(rgb('5E5238'), rgb('3C4552'))[k], shirt=CREAM, tie=(MINT2, PLUM)[k], hat='bowler' if k else 'flat', hatcol=(rgb('5E5238'), BLACK)[k], hair='rim', haircol=(BROWN, INKY)[k], tash=k == 1, **f)
def seated(c, x, y, s, k, **f):
    """A stranger on a bench: the legs come forward and down."""
    col = (rgb('5E5238'), rgb('3C4552'))[k]; stranger(c, x, y, s, k, legless=True, **f); q = s / 1000
    for a in (-1, 1): strip(c, x + a * 60 * q, y - 330 * q, x + a * 80 * q, y - 200 * q, 104 * q, shade(col, -.08), 96 * q, sh=.5); strip(c, x + a * 80 * q, y - 215 * q, x + a * 80 * q, y + 20 * q, 84 * q, col, 72 * q, sh=.4); box(c, x + a * 86 * q, y + 30 * q, 110 * q, 40 * q, INKY, sh=.4)
def clipb(c, x, y, w, h, rot=0): c.save(); c.translate(x, y); c.rotate(rot); box(c, 0, 0, w, h, WOOD, sh=1.4); box(c, 0, h * .02, w * .90, h * .91, CREAM, sh=.4); box(c, 0, -h * .47, w * .34, h * .06, STEEL, sh=.7); disc(c, 0, -h * .50, w * .05, STEEL, 9, sh=.3)
def tickmark(c, x, y, s, u, col=MINT2):
    a, b, d = (x - 90 * s, y), (x - 20 * s, y + 80 * s), (x + 120 * s, y - 110 * s)
    if u > 0: k = clamp(u * 2.4); strip(c, *a, lerp(a[0], b[0], k), lerp(a[1], b[1], k), 42 * s, col, sh=.7)
    if u > .42: k = clamp((u - .42) / .58); strip(c, b[0] - 8 * s, b[1] + 10 * s, lerp(b[0], d[0], k), lerp(b[1], d[1], k), 42 * s, col, sh=.7)
def blinks(t, p=2.3, o=0): return (t + o) % p < .13
def park(c, y=880, sky=rgb('C7DCD4'), n=1):
    sheet(c, sky, 'dots'); cloud(c, 820, 470, .8); ridge(c, y - 60, shade(GRASS, .16), 26, 420, 1, sd=4); [tree(c, a, y - 40, s, shade(GRASS, .34)) for a, s in ((110, 2.0), (960, 2.3), (330, 1.4))[:3 * n]]; ridge(c, y + 30, GRASS, 10, 600, 2, sd=6, sh=.8)
def fish(c, x, y, s, rot=0, col=rgb('5FA3B8')): c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); cut(c, [(60, 0), (110, -44), (104, 40)], shade(col, .15), sh=.5); disc(c, 0, 0, 78, col, 14, ry=40, sh=.7); dot(c, -44, -8, 8, INKY); line(c, [(-18, -26), (-10, 0), (-18, 26)], 5, shade(col, .3)); c.restore()
def ball(c, x, y, r, rot=0): disc(c, x, y, r, RED, 20, sh=1); c.save(); c.translate(x, y); c.rotate(rot); [c.new_path() or c.arc(a * r, b * r, q * r, u, v) or c.set_source_rgb(*shade(RED, .25)) or c.set_line_width(r * .06) or c.stroke() for a, b, q, u, v in ((-.6, 0, .9, -.8, .8), (-.9, 0, .9, -.7, .7), (0, .7, .9, -2.4, -.75), (0, 1.0, .9, -2.2, -.95), (.7, -.2, .8, 2.3, 3.9))]; c.restore()
def dash(c, w, x, y, sz, col=INKY, al='l'): ink(c, w, x, y, sz, col, al)
# ---------- the shots ----------
def s_mic(c, t, u, d):
    sheet(c, MINT, 'dots'); slab(c, -60, 1290, W + 60, H + 60, rgb('8A5A3A'), sh=1.2, sd=3, tex='lines')
    with Cam(c, 1 + .06 * ease(u), 440, 800):
        ph = t * 5; yarn(c, [(690 + 6 * i + 0 * t, 590 + 10 * i + 30 * math.sin(i * .55 + ph) * math.sin(math.pi * i / 45)) for i in range(20)] + [(804 + (i * 1.1), 780 + i * 9 + 8 * math.sin(i * .6 + ph)) for i in range(28)], 13)
        cat_sit(c, 430, 1330, 830, look=(.7 * math.sin(t * 1.3), .1), blink=1.55 < t < 1.7, mood='judge', sway=.4 * math.sin(t * 2), flip=True)
        c.save(); c.translate(632, 560); c.rotate(.5); strip(c, 0, 50, 0, -10, 40, BLACK, sh=.6); disc(c, 0, -46, 48, STEEL, 14, sh=.8); [line(c, [(-40, -46 + a), (40, -46 + a)], 4, BLACK, .6) for a in (-22, 0, 22)]; [line(c, [(a, -86), (a, -6)], 4, BLACK, .6) for a in (-22, 0, 22)]; c.restore()
    reels(c, 846, 1160, .98, t + 1)
def s_review(c, t, u, d):
    tt = t + T('s_review'); sheet(c, OFFICE, 'lines'); box(c, 800, 470, 260, 330, CREAM, .02, sh=.8); box(c, 800, 470, 210, 280, rgb('A9CFCB'), .02, sh=0); [slab(c, 690, 330 + 40 * i, 910, 344 + 40 * i, WHITE, sh=.4, sd=i) for i in range(7)]
    agent(c, 770, 1420, 860, k=1, shades=False, hat=None, glasses=True, look=(-.8, .4), mouth='flat', brow=.9, armL=(48, 70), armR=(28, 60)); cat_sit(c, 250, 1180, 440, look=(.9, 0), mood='bored', blink=blinks(t, 1.9), sway=.5 * math.sin(t * 3)); slab(c, 60, 1170, 430, 1200, RED, sh=.8, sd=6); [strip(c, a, 1200, a, 1500, 26, BLACK, sh=.4) for a in (100, 390)]; slab(c, 70, 780, 100, 1180, RED, sh=.5, sd=5)
    slab(c, 480, 1160, W + 60, 1210, WOOD, sh=1.3, sd=2); slab(c, 510, 1210, W + 60, H + 60, shade(WOOD, .28), sh=.4, sd=4); box(c, 640, 1140, 130, 60, CREAM, -.05, sh=.4); disc(c, 960, 1120, 44, BLACK, 10, ry=40, sh=.6)
    if tt > hook.at(14) - .08: label(c, 'PERFORMANCE', 540, 330, 118, CREAM, PLUM, -.02, sh=1.3)
    if tt > hook.at(15) - .08: label(c, 'REVIEW', 540, 480, 118, RED, CREAM, .015, sh=1.3)
def s_badge(c, t, u, d):
    tt = t + T('s_badge'); sheet(c, PLUM, 'grid'); c.save(); c.translate(540, 200); c.rotate(.06 * math.sin(t * 3.4) * math.exp(-t * .6)); strip(c, -130, -300, -14, 170, 26, RED, sh=.6); strip(c, 130, -300, 14, 170, 26, RED, sh=.6); box(c, 0, 620, 760, 900, CREAM, sh=1.6); box(c, 0, 206, 140, 26, BLACK, sh=0); box(c, 0, 520, 470, 500, MINT, sh=.3); c.save(); c.rectangle(-233, 272, 466, 496); c.clip(); cat_sit(c, 0, 900, 560, look=(0, 0), mood='judge', blink=blinks(t, 1.6)); c.restore()
    if tt > gear.at(2) - .06: ink(c, 'ACOUSTIC KITTY', 0, 900, 112, PLUM)
    box(c, -60, 980, 480, 34, BLACK, sh=0, edge=0); box(c, 264, 980, 120, 34, BLACK, sh=0, edge=0); c.restore()
def diagram(c, t, z, x, y, dx=0, dy=0, show=1.0, parts=(0, 0, 0)):
    """The cat cut out on dark paper, with its fittings."""
    sheet(c, PLUM2, 'grid')
    with Cam(c, z, x, y, dx=dx, dy=dy):
        cat_walk(c, 480, 1160, 540, 0, still=True, wire=show, look=(.4, 0), mood='bored', blink=blinks(t, 2), sway=.1 * math.sin(t * 2))
        if parts[1]: k = out_back(parts[1], 2); c.save(); c.translate(560, 735); c.scale(max(.06, k), max(.06, k)); box(c, 0, 0, 130, 64, MUST, .02, sh=.8); disc(c, -36, 0, 16, RED, 8, sh=.3); [line(c, [(0, a), (48, a)], 5, BROWN) for a in (-14, 0, 14)]; c.restore()
        if parts[0]: k = out_back(parts[0], 2); disc(c, 1086, 478, 27 * k, STEEL, 10, sh=.8); disc(c, 1086, 478, 13 * k, BLACK, 8, sh=0)
def s_ear(c, t, u, d):
    tt = t + T('s_ear'); diagram(c, t + 1, 1.55 + .05 * u, 960, 640, -420, 290, .22, (clamp((tt - gear.at(4) + .08) / .2), 0, 0)); label(c, 'MICROPHONE', 540, 350, 120, MUST, BROWN, -.02, sh=1.3)
    [c.new_path() or c.arc(770, 660, r, -.9, .3) or c.set_source_rgba(*CREAM, 1 - r / 260) or c.set_line_width(9) or c.stroke() for r in [60 + ((t * 170 + 70 * i) % 200) for i in range(3)]]
def s_skin(c, t, u, d):
    tt = t + T('s_skin'); diagram(c, t + 1, 1.02 + .04 * u, 560, 760, -130, 150, .55, (1, clamp((tt - gear.at(8) + .08) / .2), 0)); label(c, 'TRANSMITTER', 540, 350, 120, MUST, BROWN, .02, sh=1.3)
def s_fur(c, t, u, d):
    tt = t + T('s_fur'); diagram(c, t, .76 + .03 * u, 620, 800, -80, 60, lerp(.55, 1, ease(clamp((tt - gear.at(12)) / .9))), (1, 1, 0)); label(c, 'ANTENNA', 540, 350, 120, MUST, BROWN, -.02, sh=1.3)
def s_park(c, t, u, d):
    park(c, 860); bench(c, 700, 1240, 620, 1.35); seated(c, 560, 1200, 640, 0, look=(.8, .2), mouth='talk' if int(t * 7) % 2 else 'flat', armL=(20, 30), armR=(38, 90)); seated(c, 850, 1200, 640, 1, look=(-.8, .1), mouth='o' if int(t * 5) % 3 == 0 else 'flat', armL=(38, 96), armR=(18, 26))
    x = lerp(-120, 230, u); ph = t * 9; yarn(c, [(xx, 1320 + 14 * math.sin(xx * .03)) for xx in range(-60, int(x) - 60, 12)], 10); cat_walk(c, x, 1330, 230, ph, look=(.6, -.1), mood='flat')
def s_under(c, t, u, d):
    sheet(c, rgb('C7DCD4'), 'dots'); ridge(c, 900, shade(GRASS, .16), 20, 420, 1, sd=4); ridge(c, 1130, GRASS, 10, 600, 2, sd=6, sh=.8)
    for i, x in enumerate((130, 330, 760, 960)): col = (rgb('5E5238'), rgb('3C4552'))[i // 2]; strip(c, x, 540, x + 6 * math.sin(t * 6 + i) * (i == 3), 1180, 150, col, 120, sh=.8, sd=i); cut(c, [(x - 90, 1240), (x - 84, 1160), (x + 60, 1160), (x + 110, 1240)], INKY, sh=.7)
    slab(c, -60, 380, W + 60, 470, WOOD, sh=1.4, sd=2); slab(c, -60, 500, W + 60, 580, shade(WOOD, .1), sh=1.4, sd=3); e = abs(math.sin(t * 7)); cat_sit(c, 545, 1260, 540, look=(0, -.9), mood='flat', ear=e, blink=blinks(t, 1.7, .4), sway=.3 * math.sin(t * 2)); yarn(c, curve([(630, 690), (700, 740), (690, 900), (740, 1060), (700, 1230), (830, 1300), (1100, 1290)]), 11)
    for s, x in ((1, 210), (-1, 880)): [c.new_path() or c.arc(x, 640, r, *((-.5, .9) if s > 0 else (math.pi - .9, math.pi + .5))) or c.set_source_rgba(*PLUM, clamp(1.2 - r / 200)) or c.set_line_width(9) or c.stroke() for r in [40 + ((t * 160 + 55 * i) % 165) for i in range(3)]]
def s_van(c, t, u, d, sad=False):
    sheet(c, rgb('544A60'), 'grid'); slab(c, 60, 300, W - 60, 560, rgb('3A3246'), sh=1, sd=1); [disc(c, 170 + 148 * i, 430, 56, CREAM, 14, sh=.6) or line(c, [(170 + 148 * i, 452), (170 + 148 * i + 40 * math.cos(-1.57 + .9 * math.sin(t * 5 + i)), 452 + 50 * math.sin(-1.57 + .9 * math.sin(t * 5 + i)))], 6, RED) for i in range(6)]
    [agent(c, x, 1430, 830, k=i, phones=True, hat=None, shades=True, look=((.5, .2), (-.5, .2))[i], mouth='smile', armL=((20, 30), (140, -160))[i] if i else (24, 40), armR=((140, -160), (24, 40))[i], brow=.2, lean=.02 * math.sin(t * 2 + i)) for i, x in enumerate((290, 790))]
    slab(c, -60, 1200, W + 60, 1250, STEEL, sh=1.2, sd=3); slab(c, -60, 1250, W + 60, H + 60, rgb('3A3246'), sh=.3, sd=4); reels(c, 540, 1110, .9, t)
def formrow(c, word, col, t): sheet(c, PLUM, 'lines'); clipb(c, 540, 830, 900, 1160, -.012 + .01 * math.sin(t)); w = ink(c, word, 0, -330, 150, col); line(c, [(-w / 2, -300), (w / 2, -300)], 9, col)
def s_good(c, t, u, d):
    tt = t + T('s_good'); formrow(c, 'STRENGTHS', MINT2, t); box(c, 0, 0, 720, 330, BLACK, sh=.6); n = 60; line(c, [(-330 + 11 * i, 100 * math.sin(i * .9 + t * 16) * math.sin(i * .21 + t * 5) * .9) for i in range(n + 1)], 9, rgb('8FE0A0')); ink(c, 'EQUIPMENT', -330, 370, 116, INKY, 'l'); tickmark(c, 240, 340, .9, clamp((tt - good.at(2) - .10) / .26)); c.restore()
def s_bad(c, t, u, d):
    tt = t + T('s_bad'); formrow(c, 'WEAKNESSES', RED, t); [line(c, [(-340, -160 + 110 * i), (340, -160 + 110 * i)], 5, SAND) for i in range(6)]; c.restore(); a = bad.at(1) - .12
    if tt > a: k = out_back(clamp((tt - a) / .30), 1.4); cat_sit(c, 540, 1360 + 900 * (1 - k), 760, look=(0, 0), mood='judge' if tt < bad.t1 + .30 else 'flat', blink=bad.t1 + .16 < tt < bad.t1 + .36, sway=.5 * math.sin(t * 3))
WAY = curve([(150, 1180), (300, 1050), (250, 900), (400, 850), (560, 960), (500, 1120), (350, 1200), (560, 1290), (760, 1200), (700, 1010), (860, 900), (930, 720), (790, 610), (640, 700), (520, 610), (330, 690), (200, 560), (330, 440), (520, 470)], 12)
def s_way(c, t, u, d):
    sheet(c, GRASS, 'dots'); cut(c, [(60, 1260), (1020, 380), (1080, 460), (120, 1340)], SAND, sh=.2); disc(c, 640, 830, 150, rgb('8FC3CC'), 16, ry=110, sh=.5); disc(c, 640, 830, 120, rgb('A9D6DA'), 16, ry=84, sh=0)
    for x, y, s in ((230, 760, 80), (420, 1010, 70), (860, 1080, 90), (440, 560, 74), (160, 380, 80), (900, 1290, 80)): disc(c, x, y, s, shade(GRASS, .34), 13, sh=1); disc(c, x - 10, y - 12, s * .6, shade(GRASS, .24), 11, sh=.4)
    box(c, 905, 480, 190, 60, WOOD, .7, sh=.9); [disc(c, 905 + a, 480 + b, 34, k, 11, sh=.6) for a, b, k in ((-36, -44, rgb('5E5238')), (30, 16, BLACK))]; label(c, 'TARGET', 840, 350, 72, CREAM, RED, .02)
    k = ease(clamp(u * 1.08)); yarn(c, WAY, 14, u=max(.03, k)); i = min(len(WAY) - 2, max(1, int(len(WAY) * k) - 1)); x, y = WAY[i]; back = WAY[i + 1][0] < WAY[i - 1][0]; cat_walk(c, x, y + 30, 120, t * 14, flip=back)
def s_tree(c, t, u, d):
    park(c, 1000, n=0); strip(c, 420, 1240, 440, 420, 150, BROWN, 120, sh=1); strip(c, 430, 780, 860, 640, 70, BROWN, 44, sh=.8); [disc(c, x, y, r, shade(GRASS, q), 15, sh=1) for x, y, r, q in ((200, 420, 190, .36), (640, 340, 200, .42), (430, 330, 200, .30), (930, 480, 150, .36))]
    cat_sit(c, 720, 690, 300, look=(0, .9), mood='bored', blink=blinks(t, 1.5, .8), sway=.6 * math.sin(t * 3)); yarn(c, curve([(760, 560), (800, 600), (776, 720), (790, 900), (720, 1060), (760, 1230), (690, 1330)]), 10)
    agent(c, 760, 1400, 560, k=0, look=(-.1, -1), mouth='talk' if int(t * 7) % 2 else 'flat', brow=-.6, armL=(120 + 10 * math.sin(t * 6), 30), armR=(120 - 10 * math.sin(t * 6), 30)); agent(c, 270, 1400, 520, k=1, look=(.8, -1), mouth='flat', brow=-.7, armL=(20, 20), armR=(30, 110))
def s_hungry(c, t, u, d):
    sheet(c, rgb('E9B98A'), 'dots'); cat_head(c, 540, 1010, 300, look=(0, -1), wide=.9, mood='flat', ear=.6 * abs(math.sin(t * 5)), tilt=.04 * math.sin(t * 2.4)); k = out_back(clamp(t / .22), 1.8); [disc(c, x, y, r * k, WHITE, 11, sh=.7) for x, y, r in ((700, 640, 26), (740, 570, 38))]; cloudy = [(330, 430), (430, 330), (600, 300), (760, 340), (840, 430), (740, 510), (560, 530), (410, 510)]; cut(c, [(560 + (a - 560) * k * 1.12, 420 + (b - 420) * k * 1.2) for a, b in cloudy], WHITE, sh=1); fish(c, 560, 415, 1.5 * k, .08 * math.sin(t * 6))
def s_off(c, t, u, d):
    """The cat clocks out."""
    tt = t + T('s_off'); sheet(c, OFFICE, 'lines'); slab(c, -60, 1330, W + 60, H + 60, rgb('7A6A58'), sh=1, sd=3); box(c, 300, 690, 330, 520, shade(MINT2, .25), sh=1.3); disc(c, 300, 580, 118, CREAM, 22, sh=.5); line(c, [(300, 580), (300 + 60, 580 + 34)], 11, INKY); line(c, [(300, 580), (300, 490)], 8, INKY); ink(c, 'TIME CLOCK', 300, 935, 56, CREAM); p = clamp((tt - went.at(22) + .1) / .12); box(c, 300, 810, 190, 26, BLACK, sh=0); box(c, 300, 800 - 50 * (1 - p), 140, 90, CREAM, sh=.5) if p < 1 else None; box(c, 300, 848, 210, 52, shade(MINT2, .25), sh=0, edge=0)
    box(c, 860, 800, 330, 1080, BROWN, sh=1); box(c, 860, 810, 280, 1040, rgb('BFE0E6'), sh=0); ridge(c, 1130, GRASS, 8, 260, 1, bottom=1330, sd=3, x0=720, x1=1000, sh=0); label(c, 'EXIT', 860, 380, 100, RED, CREAM, sh=.9); x = lerp(330, 720, ease(clamp((tt - went.at(20)) / 1.5))); cat_walk(c, x, 1350, 400, t * 9 if x < 719 else 0, look=(.7, -.1), mood='bored', sway=.2)
def s_years(c, t, u, d):
    tt = t + T('s_years'); sheet(c, MINT2, 'grid'); box(c, 540, 700, 640, 700, CREAM, sh=1.4); box(c, 540, 380, 640, 110, RED, sh=.6); [disc(c, 300 + 160 * i, 330, 20, STEEL, 9, sh=.5) for i in range(4)]; n = 1 + min(4, int(t / .24)); ink(c, str(n), 540, 910, 470, INKY); ink(c, 'YEAR' if n == 1 else 'YEARS', 540, 412, 90, CREAM); f = (t % .24) / .24
    if n < 5: c.save(); c.translate(540 + 300 * f, 700 + 500 * f * f); c.rotate(f * .9); box(c, 0, 60, 600, 520, WHITE, sh=1); ink(c, str(n - 1) if n > 1 else '', 0, 200, 400, INKY); c.restore()
    slab(c, -60, 1290, W + 60, H + 60, WOOD, sh=1.2, sd=4); cat_sleep(c, 640, 1300, 260, t)
def s_money(c, t, u, d):
    tt = t + T('s_money'); sheet(c, rgb('D9C27A'), 'dots'); G2 = rgb('6E9A6A')
    for r in range(6): [(box(c, 540 + (i - (7 - r) / 2 + .5) * 128, 1330 - 74 * r, 120, 66, shade(G2, .1 * ((i + r) % 3)), .02 * (-1) ** (i + r), sh=.7), disc(c, 540 + (i - (7 - r) / 2 + .5) * 128, 1330 - 74 * r, 20, CREAM, 10, sh=0)) for i in range(7 - r)]
    cat_sit(c, 540, 930, 400, look=(.8 * math.sin(t * 2), .1), mood='judge', blink=blinks(t, 1.7), sway=.5 * math.sin(t * 3)); q = tt > cost.at(7) - .05
    for i, (s, x, y, r) in enumerate((('$10 MILLION?', 292, 400, -.07), ('$15 MILLION?', 800, 330, .05), ('$20 MILLION?', 800, 560, -.04))):
        if q and tt > cost.at(7) - .05 + .22 * i: label(c, s, x, y, 74, (CREAM, RED, NAVY)[i], (RED, CREAM, CREAM)[i], r, sh=1.2)
def s_curtain(c, t, u, d):
    k = ease(clamp((t - .15) / (d - .3))) * .82; street(c, t); X = 540 * (1 - k)
    for s in (-1, 1): x0 = 540 + s * 540; [cut(c, [(x0 - s * (j * (X + 40) / 5), -60), (x0 - s * ((j + 1) * (X + 40) / 5), -60), (x0 - s * ((j + 1) * (X + 40) / 5 - 10), 1420), (x0 - s * (j * (X + 40) / 5), 1430)], shade(RED, .05 + .14 * (j % 2)), sh=.9, sd=j + 9) for j in range(5)]
    cut(c, [(-60, -60), (W + 60, -60), (W + 60, 250)] + [(W - 180 * i, 330 if i % 2 else 250) for i in range(7)] + [(-60, 250)], shade(RED, .1), sh=1.3); slab(c, -60, 1420, W + 60, H + 60, WOOD, sh=1.4, sd=4, tex='lines'); label(c, 'THE FAMOUS ENDING', 540, 410, 104, CREAM, RED, -.015, sh=1.3)
def street(c, t):
    sheet(c, rgb('BFC9D6'), 'dots'); [(slab(c, x, y, x + 210, 1000, k, sh=.8, sd=x), [box(c, x + 60 + 90 * (i % 2), y + 80 + 120 * (i // 2), 46, 70, rgb('F6DE9A'), sh=0) for i in range(6)]) for x, y, k in ((-40, 420, rgb('8E6A5C')), (190, 520, rgb('A98A6A')), (430, 390, rgb('7C7A86')), (660, 500, rgb('9C6B5E')), (890, 430, rgb('8A8F7A')))]; slab(c, -60, 980, W + 60, 1050, rgb('CFC8BA'), sh=.8, sd=1); slab(c, -60, 1050, W + 60, H + 60, rgb('5C5A66'), sh=.3, sd=2); [box(c, x, 1220, 130, 16, CREAM, sh=0) for x in range(60, 1100, 240)]
def cab(c, x, y, s, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); cut(c, [(-250, -60), (-244, -150), (-160, -170), (-110, -262), (90, -262), (160, -168), (240, -146), (250, -60)], MUST, sh=1); cut(c, [(-130, -170), (-92, -240), (-16, -240), (-16, -170)], rgb('BFD6D6'), sh=0); cut(c, [(6, -170), (6, -240), (78, -240), (126, -170)], rgb('BFD6D6'), sh=0); [box(c, -200 + 40 * i, -112, 40, 22, (INKY, CREAM)[i % 2], sh=0, edge=0, jit=0) for i in range(11)]; box(c, -10, -286, 110, 44, CREAM, sh=.5); ink(c, 'TAXI', -10, -270, 38, INKY); [(disc(c, a, -44, 48, INKY, 14, sh=.5), disc(c, a, -44, 20, STEEL, 9, sh=0)) for a in (-150, 150)]; disc(c, -240, -118, 16, WHITE, 8, sh=.2); c.restore()
def s_taxi(c, t, u, d):
    tt = t + T('s_taxi'); street(c, t); a = taxi.at(8) - .12; k = out_cubic(clamp((tt - a) / .34)); x = lerp(1500, 925, k); cat_walk(c, lerp(110, 235, clamp((tt - T('s_taxi')) / 1.1)), 1330, 250, t * 9 if tt < a else 0, look=(.9, -.2), wide=1 if tt > a else 0, mood='flat'); cab(c, x, 1350, 1.35, -.035 * math.sin(math.pi * clamp((tt - a) / .5)))
    if tt > a + .30: [line(c, [(1040 + 14 * i, 1130 + 60 * i), (1080 + 14 * i, 1130 + 60 * i)], 8, CREAM) for i in range(3)]
def s_officer(c, t, u, d):
    sheet(c, rgb('7D5A4E'), 'lines'); box(c, 860, 1000, 380, 700, shade(MINT2, .3), sh=1.2); box(c, 700, 1130, 90, 320, shade(MINT2, .4), sh=.8); agent(c, 830, 1500, 880, k=2, shades=False, hat=None, look=(-.7, -.2), mouth='talk' if int(t * 7) % 2 else 'grin', brow=.3, armL=(70 + 20 * math.sin(t * 5), 50), armR=(20, 40)); box(c, 1010, 1190, 110, 330, shade(MINT2, .4), sh=.9)
    k = out_back(clamp(t / .25), 1.5); c.save(); c.translate(360, 640); c.scale(max(.06, k), max(.06, k)); cut(c, [(-290, -260), (270, -280), (300, 130), (220, 190), (330, 330), (110, 210), (-270, 200)], CREAM, sh=1.3); slab(c, -240, 100, 240, 118, rgb('5C5A66'), sh=0, sd=3); cab(c, 100 - 14 * math.sin(t * 6), 104, .52); cat_walk(c, -160, 104, 110, t * 9, look=(.6, 0)); c.restore()
def s_joke(c, t, u, d):
    """The taxi is a flat piece of cardboard on a stick."""
    tt = t + T('s_joke'); street(c, t); f = clamp((tt - taxi.at(21) + .10) / .34); w = math.cos(math.pi * f); agent(c, 800, 1440, 700, k=2, shades=False, hat=None, look=(-.5, 0), mouth='grin' if f > .5 else 'flat', brow=.4 if f > .5 else 0, armL=(66, 40), armR=(110 if f > .5 else 20, 30)); strip(c, 500, 1440, 500, 1000, 26, WOOD, sh=.7); c.save(); c.translate(500, 1130); c.scale((abs(w) if abs(w) > .06 else .06) * (1 if w > 0 else -1), 1)
    if w > 0: cab(c, 0, 120, 1.25)
    else: c.scale(1.25, 1.25); cut(c, [(-250, 36), (-244, -54), (-160, -74), (-110, -166), (90, -166), (160, -72), (240, -50), (250, 36), (190, 96), (-190, 96)], KRAFT, sh=1, tex='lines'); strip(c, -170, -20, 170, -10, 22, shade(KRAFT, .3), sh=.3)
    c.restore(); cat_sit(c, 180, 1400, 330, look=(.8, -.2), mood='bored', blink=blinks(t, 1.8), paw=.8 * abs(math.sin(t * 5)) if f >= 1 else 0)
    if tt > taxi.at(24) - .1: letters(c, 'JOKE!', 540, 480, 260, MUST, rot=-.05, sh=1.3)
def s_out(c, t, u, d):
    sheet(c, rgb('E7C9B0'), 'dots'); slab(c, -60, 1250, W + 60, H + 60, WOOD, sh=1.2, sd=4, tex='lines'); r = lerp(60, 170, ease(u)); bx = 790; yarn(c, curve([(400, 640), (500, 560 + 50 * math.sin(t * 7)), (620, 760 + 40 * math.sin(t * 8)), (700, 900), (bx - 30, 1250 - r * 1.4)]), 13); ball(c, bx, 1250 - r, r, t * 6); cat_sit(c, 330, 1330, 700, look=(1, .5), wide=.9, mood='flat', paw=.5 + .5 * math.sin(t * 6), sway=.6 * math.sin(t * 4))
def s_happy(c, t, u, d):
    sheet(c, rgb('EFD9A8'), 'lines'); box(c, 540, 720, 760, 820, WHITE, sh=1.2); box(c, 540, 720, 680, 740, rgb('BFE0E6'), sh=0); disc(c, 720, 520, 92, MUST, 18, sh=.4); c.save(); c.rectangle(200, 350, 680, 740); c.clip(); ridge(c, 930, GRASS, 24, 380, 1, sd=4, sh=.4); tree(c, 330, 960, 1.6, shade(GRASS, .3)); c.restore(); [box(c, 540, 720, *q, WHITE, sh=.3) for q in ((22, 740), (680, 22))]; slab(c, 60, 1130, W - 60, 1190, WHITE, sh=1.2, sd=3)
    [cut(c, [(540 + s * 480, 250), (540 + s * 260, 250), (540 + s * 400, 1140), (540 + s * 490, 1140)], RED, sh=1, tex='lines') for s in (-1, 1)]; hourglass(c, 860, 1010, .85, .2 + .3 * u); cut(c, [(180, 1130), (200, 1080), (700, 1080), (720, 1130)], PLUM, sh=.8); cat_sleep(c, 450, 1090, 250, t); [ink(c, 'z', 330 + 44 * i + 10 * math.sin(t * 3 + i), 780 - 80 * i - 20 * (t % 1), 80 + 26 * i, PLUM) for i in range(3) if t > .15 * i]
def s_cia(c, t, u, d):
    tt = t + T('s_cia'); sheet(c, rgb('6C6A74'), 'lines'); [agent(c, x, 1420, 960, k=i, mouth='flat' if tt < home.at(20) + .2 or i else 'smile', armL=((20, 20), (62, 76))[i], armR=((62, 76), (20, 20))[i], look=(0, 0), brow=.1) for i, x in enumerate((300, 780))]; c.save(); c.translate(540, 1080); c.rotate(-.02); box(c, 0, 0, 380, 320, WOOD, sh=1.3); box(c, 0, 0, 330, 270, rgb('EFD9A8'), sh=0); cat_sleep(c, 0, 90, 120, t); c.restore()
    if tt > home.at(17) - .06: label(c, 'TRUST US', 540, 300, 140, CREAM, BLACK, -.03, sh=1.3)
def s_report(c, t, u, d):
    tt = t + T('s_report'); sheet(c, WOOD, 'lines'); c.save(); c.translate(540, 800); z = 1 + .05 * u; c.scale(z, z); c.rotate(-.025); box(c, 0, 0, 800, 1040, CREAM, sh=1.5); ink(c, 'VIEWS ON', 0, -350, 120, INKY); ink(c, 'TRAINED CATS', 0, -220, 120, INKY); r = random.Random(4)
    for i in range(8):
        x = -330
        while x < 300: w = min(r.uniform(60, 240), 330 - x); k = r.random(); (box(c, x + w / 2, -110 + 66 * i, w, 40, BLACK, sh=.1, edge=0) if k > .35 and t > .06 * i else line(c, [(x + 6, -110 + 66 * i), (x + w - 8, -110 + 66 * i)], 7, shade(SAND, .2))); x += w + 16
    c.restore()
    if tt > memo.at(3) - .08: label(c, '1967', 800, 1240, 150, RED, CREAM, -.08, sh=1.3)
def s_prize(c, t, u, d):
    tt = t + T('s_prize'); sheet(c, PLUM, 'dots'); [c.save() or c.translate(540, 900) or c.rotate(i * math.pi / 8 + t * .25) or cut(c, [(-26, -200), (26, -200), (110, -1500), (-110, -1500)], shade(PLUM, -.10), sh=0, edge=0) or c.restore() for i in range(16)]
    [doll(c, x, 1430, 640, skin=SKINS[k], coat=WHITE, shirt=MINT, tie=RED, legs=NAVY, hair=h, haircol=q, glasses=True, mouth='grin', armL=(150, 10 + 14 * math.sin(t * 7)), armR=(150, 10 - 14 * math.sin(t * 7)), look=(.6 if x < 500 else -.6, .1)) for x, k, h, q in ((190, 0, 'side', BROWN), (890, 3, 'curls', INKY))]
    [box(c, 540, 1360 - 90 * i, 420 - 90 * i, 90, (MUST, shade(MUST, .12))[i % 2], sh=.8) for i in range(3)]; cat_sit(c, 540, 1140, 420, look=(0, 0), mood='bored', blink=blinks(t, 1.6)); strip(c, 500, 900, 540, 1010, 24, RED, sh=.4); strip(c, 580, 900, 540, 1010, 24, RED, sh=.4); disc(c, 540, 1030, 44, MUST, 16, sh=.7); ink(c, '1', 540, 1048, 54, BROWN)
    for i in range(18): r = random.Random(i); x, y = r.uniform(80, 1000), (r.uniform(0, 1300) + t * 330) % 1300 + 80; box(c, x, y, 26, 14, (RED, MUST, MINT, CREAM)[i % 4], t * 5 + i, sh=.3) if y < 760 else None
    label(c, 'REMARKABLE', 540, 390, 140, CREAM, PLUM, -.03, sh=1.3)
def s_short(c, t, u, d):
    tt = t + T('s_short'); sheet(c, MINT, 'lines'); slab(c, -60, 1180, W + 60, H + 60, rgb('8A5A3A'), sh=1.2, sd=3); go = ease(clamp((tt - memo.at(12) + .1) / 1.35)); x = lerp(270, 730, go)
    for a, s in ((190, 'START'), (870, 'FINISH')): strip(c, a, 1190, a, 720, 20, BROWN, sh=.6); label(c, s, a + (30 if a < 500 else -30), 740, 84, (CREAM, RED)[a > 500], (RED, CREAM)[a > 500], .02, sh=.9)
    [doll(c, xx, 1130, 420, skin=SKINS[k], coat=WHITE, shirt=MINT, tie=RED, legs=NAVY, hair='short', haircol=INKY, glasses=True, mouth='o' if go < 1 else 'grin', look=(clamp((x - xx) / 300, -1, 1), .8), armR=(30, 100), armL=(30, 100)) for xx, k in ((420, 4), (620, 2))]; yarn(c, [(xx, 1350 + 6 * math.sin(xx * .05)) for xx in range(200, int(x) - 60, 12)] or [(0, 0)], 11)
    if go < 1: cat_walk(c, x, 1360, 230, t * 9, look=(.6, 0), mood='bored')
    else: cat_sleep(c, 740, 1360, 170, t)
def s_hist(c, t, u, d):
    tt = t + T('s_hist'); sheet(c, rgb('5B463C'), 'lines')
    for r, y in enumerate((560, 860, 1160)):
        rr = random.Random(r); x = 50; slab(c, 30, y, W - 30, y + 30, WOOD, sh=1, sd=r)
        while x < 1010: w = rr.uniform(34, 74); h = rr.uniform(150, 220); slab(c, x, y - h, x + w - 4, y, rr.choice([RED, MINT2, MUST, CREAM, PLUM, NAVY]), sh=.5, sd=int(x)); x += w
    q = tt > end.at(12) - .1; doll(c, 540, 1500, 940, skin=SKINS[1], coat=MINT2, shirt=CREAM, legs=NAVY, hair='short', haircol=rgb('5A5048'), glasses=True, look=(0, .8 if not q else 0), mouth='flat', brow=-.3 if not q else .4, armL=(38, 96), armR=(38, 96) if not q else (150, 16)); box(c, 470 if q else 540, 1190, 340, 230, KRAFT, -.05, sh=1); box(c, 470 if q else 540, 1180, 150, 44, CREAM, -.05, sh=.3); ink(c, 'CATS', 470 if q else 540, 1196, 40, INKY)
def s_ask(c, t, u, d):
    tt = t + T('s_ask'); sheet(c, rgb('E9B98A'), 'dots'); k = ease(clamp((tt - end.at(12) + .15) / .25)); doll(c, 540, 1830, 1330, skin=SKINS[1], coat=MINT2, shirt=CREAM, legs=NAVY, hair='short', haircol=rgb('5A5048'), glasses=True, look=(.2, -.5 * k), mouth='talk' if tt > end.at(13) and int(t * 7) % 2 else 'flat', brow=-.6 * k, armL=(16, 20), armR=(lerp(16, 150, k), 18), tilt=.05 * k)
    if tt > end.at(12) - .1: label(c, 'ONE QUESTION', 540, 340, 130, RED, CREAM, -.02, sh=1.3)
def s_room(c, t, u, d):
    """Everybody who was there, and nobody puts a hand up."""
    tt = t + T('s_room'); sheet(c, OFFICE, 'grid'); late = tt > end.t1 + .12; box(c, 540, 420, 520, 230, MINT2, sh=1); ink(c, 'OPERATION: CAT', 540, 445, 76, CREAM)
    for i, (x, y, s) in enumerate(((135, 1190, 570), (345, 1140, 540), (735, 1140, 540), (945, 1190, 570))): w = math.sin(t * 2.2 + i * 1.7); agent(c, x, y, s, k=i, hat=None, shades=False, look=((-1 if i % 2 else 1) * (1 if late or tt > end.at(16) else .3), .2 if not late else 0), mouth='flat', brow=-.8, armL=(16, 16), armR=(16, 16), blink=blinks(t, 2.1, i * .5))
    cut(c, [(120, 1060), (960, 1060), (1140, 1400), (-60, 1400)], WOOD, sh=1.4, tex='lines'); slab(c, -60, 1400, W + 60, H + 60, shade(WOOD, .35), sh=.2, sd=3); [box(c, x, 1120, 120, 60, CREAM, r, sh=.3) for x, r in ((230, .1), (850, -.08))]; cat_sit(c, 540, 1350, 470, look=(0, 0), mood='meow' if end.t1 + .30 < tt < end.t1 + .74 else 'judge', blink=end.t1 + .02 < tt < end.t1 + .16, sway=.6 * math.sin(t * 3))
SHOTS = [(0, s_mic), (hook.at(11) - .10, s_review), (gear.t0 - .06, s_badge), (gear.at(4) - .10, s_ear), (gear.at(8) - .10, s_skin), (gear.at(12) - .10, s_fur), (job.t0 - .06, s_park), (job.at(11) - .08, s_under), (job.at(14) - .08, s_van), (good.t0 - .06, s_good), (bad.t0 - .06, s_bad), (went.t0 - .06, s_way), (went.at(8) - .10, s_tree), (went.at(12) - .08, s_hungry), (went.at(17) - .08, s_off), (cost.t0 - .06, s_years), (cost.at(4) - .08, s_money),
         (taxi.t0 - .06, s_curtain), (taxi.at(4) - .08, s_taxi), (taxi.at(9) - .08, s_officer), (taxi.at(15) - .08, s_joke), (home.t0 - .06, s_out), (home.at(6) - .08, s_happy), (home.at(15) - .08, s_cia), (memo.t0 - .06, s_report), (memo.at(4) - .08, s_prize), (memo.at(8) - .08, s_short), (end.t0 - .06, s_hist), (end.at(9) - .08, s_ask), (end.at(14) - .10, s_room)]
_T = {f.__name__: round(a * STEP) / STEP for a, f in SHOTS}
def T(n): return _T[n]
CH = captions(L)
SHOW = Show(SHOTS, TOTAL, CH, slides=dict(s_badge=(0, -1), s_good=(1, 0), s_way=(-1, 0), s_years=(0, 1), s_out=(1, 0), s_report=(-1, 0)), frame=dict(col=MUST, inner=PLUM, kind='scallop', w=32))
STARTS, SHOTS, draw = SHOW.STARTS, SHOW.SHOTS, SHOW.draw
if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'info': print('TOTAL', TOTAL); [print(f'{i:2d} {a:6.2f} {b - a:5.2f} {f.__name__}') for i, ((a, f), b) in enumerate(zip(SHOTS, STARTS[1:]))]
    if m == 'sheet': w = [float(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [.6]; ids = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 and sys.argv[2] != 'all' else range(len(SHOTS)); stills(draw, [STARTS[i] + (STARTS[i + 1] - STARTS[i]) * q for i in ids for q in w], '/tmp/claude-0/s3.jpg', 5 if len(ids) * len(w) > 8 else 4, .36 if len(ids) * len(w) > 8 else .45)
    if m == 'render': render(draw, TOTAL, sys.argv[2], *(float(x) for x in sys.argv[3:5]))
