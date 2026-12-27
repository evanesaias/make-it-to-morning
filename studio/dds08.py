"""Dusty Disasters DS08: six bats burn down an American airfield, 1943. The only question in every scene: are they asleep or awake?
Icicles hang from the frame of the box; they grow when the bats are cold and drip away when it gets warm. When the bats are at home the world hangs upside down. python3 dds08.py sheet all | sheet 3,4 .2,.6 | render out.mp4 [t0 t1] | info"""
import sys
import dd_kit as K
from dd_kit import *
G = .06
PLAN = [('hook', 0, .26), ('idea', G, .20), ('nut', G, .24), ('cold', G, .20), ('one', G, .26), ('two', G, .20), ('photo', G, .26), ('warm', G, .40), ('roof', G, .24), ('gate', G, .26), ('oops', .14, .10), ('oops2', .02, .26), ('end', G, .95)]
L, TOTAL = timeline('dds08', PLAN, .06); TOTAL = round(TOTAL * 30) / 30
hook, idea, nut, cold, one, two, photo, warm, roof, gate, oops, oops2, end = [L[k] for k, _, _ in PLAN]
def A(o, w, n=0): return [a for q, a, _ in o.words if q.lower().strip('.,!?') == w.lower()][n]
ICE, ICE2, ICE3, NIGHT, NIGHT2, DESERT, DESERT2, SKYW, SKYC, RED, FIRE, FIRE2, GREY, OLIVE, OLIVE2, WOOD, WOOD2, FUR, FUR2, WING, PINK, TEAL, PRINT, SMOKE, CACT, LILAC, COAL = [rgb(x) for x in ('BFDDE8', 'E3F1F5', '8DBBD0', '1F2748', '35406B', 'E3B273', 'C98D52', 'F6D08A', '9CC7D6', 'C8372D', 'F28A2E', 'FFD166', '8E9196', '6E7350', '4F5539', 'A8703F', '7C4D29', '7A5A48', '9B7863', '4E3A33', 'E79C97', '3F7F7B', '2D5C8F', '6F6670', '6B9155', 'B9A6CC', '2B2622')]
DARK = rgb('5E4A66')     # smoke in front of the sun
def popk(t, a, d=.22, k=1.8): return max(.06, out_back(clamp((t - a) / d), k)) if t >= a else 0
# ---------- bats ----------
def ears(c, s_=1):
    for a in (-1, 1): cut(c, [(a * 18, -48), (a * 26, -122), (a * 74, -138), (a * 96, -78), (a * 66, -22)], FUR, sh=.5, sd=3); cut(c, [(a * 36, -56), (a * 42, -106), (a * 68, -114), (a * 78, -76), (a * 58, -38)], PINK, sh=.1, sd=4)
def bathead(c, x, y, s, eyes=1.0, look=(0, 0), mood='flat', rot=0, mask=False):
    """The head of a free-tailed bat: round ears, a wrinkled lip. eyes: 0 asleep, 1 awake."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); ears(c); disc(c, 0, 0, 78, FUR2, 15, ry=70, sh=.8, sd=5); disc(c, 0, 30, 46, shade(FUR2, -.22), 13, ry=30, sh=.2, sd=6)
    for a in (-1, 1):
        if eyes < .15: c.new_path(); c.arc(a * 32, -14, 17, .35, math.pi - .35); c.set_source_rgb(*INKY); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        else:
            c.save(); c.translate(a * 32, -14); c.scale(1, eyes); dot(c, 0, 0, 23, WHITE); dot(c, look[0] * 9, look[1] * 9, 13, INKY); dot(c, look[0] * 9 - 4, look[1] * 9 - 5, 4, WHITE); c.restore()
    if mask: slab(c, -66, -36, 66, 8, LILAC, sh=.4, sd=7); line(c, [(-66, -16), (-76, -26)], 6, LILAC); line(c, [(66, -16), (76, -26)], 6, LILAC); [line(c, [(a * 32 - 14, -12), (a * 32, -4), (a * 32 + 14, -12)], 5, NAVY) for a in (-1, 1)]
    cut(c, [(-13, 14), (13, 14), (0, 28)], WING, sh=.1, sd=8)
    if mood == 'smile': c.new_path(); c.arc(0, 28, 20, .4, math.pi - .4); c.set_source_rgb(*INKY); c.set_line_width(5); c.stroke()
    elif mood == 'o': dot(c, 0, 46, 11, rgb('5A1F1A')); [cut(c, [(a * 7 - 4, 36), (a * 7 + 4, 36), (a * 7, 46)], WHITE, sh=0, sd=9, edge=0, jit=0) for a in (-1, 1)]
    else: line(c, [(-14, 44), (0, 40), (14, 44)], 5, INKY)
    c.restore()
def bomb(c, x, y, s, real=False, rot=0, word=None):
    """A tiny firebomb, or its dummy."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); cut(c, [(-26, -56), (26, -56), (30, 40), (20, 58), (-20, 58), (-30, 40)], RED if real else GREY, sh=.8, sd=2); slab(c, -30, -40, 30, -22, CREAM, sh=.2, sd=3); (strip(c, 0, -56, 0, -80, 9, BROWN, sh=.3)); (ink(c, word, 0, 26, 30, CREAM) if word else None); c.restore()
def hang(c, x, y, s, eyes=0.0, look=(0, 0), pack=None, t=0, k=0, mask=False, mood='flat', blanket=None, swing=.03, frost=0):
    """A bat that hangs by its feet at x, y, wrapped in its wings, head down (the head stays readable: it is drawn the bat's way round)."""
    c.save(); c.translate(x, y); c.rotate(swing * math.sin(t * 2.2 + k * 1.7)); c.scale(s, s); [line(c, [(a * 20, 0), (a * 22, 52)], 12, WING) for a in (-1, 1)]; [line(c, [(a * 20 + b * 10, -8), (a * 20, 6)], 6, WING) for a in (-1, 1) for b in (-1, 0, 1)]; line(c, [(0, 60), (0, 22)], 8, WING)
    cut(c, [(-46, 40), (46, 40), (84, 120), (76, 250), (0, 292), (-76, 250), (-84, 120)], FUR, sh=1, sd=2); cut(c, [(-50, 44), (-6, 60), (-10, 250), (-40, 286), (-94, 230), (-98, 110)], WING, sh=.6, sd=3); cut(c, [(50, 44), (6, 60), (10, 250), (40, 286), (94, 230), (98, 110)], shade(WING, -.10), sh=.6, sd=4)
    if blanket: cut(c, [(-104, 70), (104, 70), (110, 236), (-110, 236)], blanket, sh=.7, sd=5, tex='grid'); slab(c, -112, 214, 112, 244, CREAM, sh=.4, sd=6)
    if pack is not None: strip(c, -80, 150, 80, 150, 12, CREAM, sh=.3); bomb(c, 0, 158, .95, pack)
    bathead(c, 0, 312, .92, eyes, look, mood, math.pi, mask)
    if frost: [disc(c, a, b, 10 * frost, WHITE, 7, sh=.2, sd=i) for i, (a, b) in enumerate(((-60, 120), (40, 90), (62, 190), (-34, 220), (4, 150)))]
    c.restore()
def fly(c, x, y, s, t, k=0, pack=None, rot=0, look=(.6, 0), mood='smile', eyes=1):
    """In the air, seen from the front, wings that beat."""
    w = math.sin(t * 17 + k * 2); c.save(); c.translate(x, y - 14 * w * s); c.rotate(rot); c.scale(s, s)
    for a in (-1, 1): c.save(); c.scale(a, 1); c.rotate(-.42 * w); cut(c, [(20, -30), (130, -120), (250, -70), (330, 40), (268, 30), (232, 78), (186, 36), (142, 88), (98, 40), (40, 70)], WING, sh=.9, sd=3); [line(c, [(34, -16), p], 6, FUR) for p in ((130, -112), (232, 66), (142, 74))]; c.restore()
    disc(c, 0, 50, 58, FUR, 14, ry=84, sh=.7, sd=2); line(c, [(0, 126), (0, 176)], 8, WING); (bomb(c, 0, 84, .8, pack) if pack is not None else None); bathead(c, 0, -40, .84, eyes, look, mood); c.restore()
def tinybat(c, x, y, s, t, k=0, col=WING): w = 16 * math.sin(t * 16 + k); cut(c, [(x - 44 * s, y - (8 + w) * s), (x - 16 * s, y - 10 * s), (x, y - 20 * s), (x + 16 * s, y - 10 * s), (x + 44 * s, y - (8 + w) * s), (x + 20 * s, y + 12 * s), (x, y + 20 * s), (x - 20 * s, y + 12 * s)], col, sh=.35, sd=k % 5, jit=.6)
def zed(c, x, y, t, s=1.0, col=CREAM): [ink(c, 'Z', x + 34 * i * s + 8 * math.sin(t * 3 + i), y - ((t * 50 + 60 * i) % 180) * s, (44 + 14 * i) * s, col) for i in range(3)]
# ---------- things ----------
def flame(c, x, y, s, t, k=0):
    a = math.sin(t * 11 + k * 2) * 18; q = 1 + .10 * math.sin(t * 14 + k); c.save(); c.translate(x, y); c.scale(s, s * q)
    for col, z in ((RED, 1), (FIRE, .74), (FIRE2, .44)): cut(c, [(-84 * z, 0), (-108 * z, -92 * z), (-48 * z, -150 * z), (-66 * z + a * .5, -236 * z), (4 * z, -178 * z), (30 * z + a, -330 * z), (60 * z, -176 * z), (96 * z + a * .4, -206 * z), (104 * z, -80 * z), (80 * z, 0)], col, sh=.7 * z, sd=int(z * 10))
    c.restore()
def smoke(c, x, y, t, n=4, s=1.0): [disc(c, x + 40 * math.sin(t + i) * s + 26 * i * s, y - (110 * i + (t * 70) % 110) * s, (58 + 20 * i) * s, shade(SMOKE, -.12 * (i % 2)), 11, sh=.5, sd=i) for i in range(n)]
def barracks(c, x, y, s, burn=0, t=0, sign=False):
    c.save(); c.translate(x, y); c.scale(s, s); slab(c, -330, -220, 330, 0, rgb('D8C39A'), sh=1, sd=2, tex='lines'); cut(c, [(-370, -210), (-300, -330), (300, -330), (370, -210)], OLIVE, sh=1, sd=3); [slab(c, -270 + 130 * i, -170, -200 + 130 * i, -80, FIRE2 if burn else NIGHT2, sh=.2, sd=4 + i) for i in range(5) if i != 2]; slab(c, -36, -170, 36, 0, WOOD2, sh=.2, sd=9)
    if sign: slab(c, -210, -302, 210, -236, CREAM, sh=.5, sd=6); ink(c, 'BARRACKS', 0, -248, 58, NAVY)
    if burn: [flame(c, a, b, burn * z, t, i) for i, (a, b, z) in enumerate(((-250, -300, .8), (-90, -322, 1.05), (90, -322, .95), (250, -300, .85), (-180, -100, .4), (190, -100, .45)))]
    c.restore()
def tower(c, x, y, s, burn=0, t=0):
    c.save(); c.translate(x, y); c.scale(s, s); [strip(c, a * 110, 0, a * 70, -520, 30, WOOD, sh=.7) for a in (-1, 1)]; [strip(c, -104 + 12 * i, -40 - 160 * i, 98 - 12 * i, -190 - 160 * i, 18, WOOD2, sh=.4) for i in range(3)]; slab(c, -160, -700, 160, -510, rgb('D8C39A'), sh=1, sd=2); slab(c, -146, -676, 146, -580, FIRE2 if burn else ICE, sh=.2, sd=3); [strip(c, a, -676, a, -580, 10, WOOD2, sh=0) for a in (-50, 50)]; cut(c, [(-190, -696), (-130, -770), (130, -770), (190, -696)], OLIVE, sh=.8, sd=4)
    if burn: [flame(c, a, b, burn * z, t, i) for i, (a, b, z) in enumerate(((-90, -690, .9), (60, -740, 1.4), (120, -680, .8), (-10, -560, .6)))]
    c.restore()
def base(c, t, g=1180, night=False):
    sheet(c, DARK if night else SKYW, 'dots'); [disc(c, 120 + 215 * i, 250 + 60 * (i % 2) + 10 * math.sin(t * 1.5 + i), 190, shade(DARK, .16 + .08 * (i % 2)), 13, ry=120, sh=.5, sd=i) for i in range(5)] if night else None; ridge(c, g - 60, rgb('6B4A4A') if night else DESERT2, 24, 620, 1, sd=3); ridge(c, g, rgb('8F6242') if night else DESERT, 9, 520, 2, sd=6, tex='dots')
def cactus(c, x, y, s): c.save(); c.translate(x, y); c.scale(s, s); strip(c, 0, 0, 0, -300, 72, CACT, 62, sh=.9); disc(c, 0, -300, 32, CACT, 10, sh=0); [(strip(c, 0, -120 - 40 * (a > 0), a * 96, -120 - 40 * (a > 0), 44, CACT, sh=.6), strip(c, a * 96, -104 - 40 * (a > 0), a * 96, -230 - 40 * (a > 0), 44, CACT, 38, sh=.6)) for a in (-1, 1)]; [line(c, [(a, -60 - 60 * i), (a, -84 - 60 * i)], 4, CREAM) for a in (-14, 14) for i in range(4)]; c.restore()
def plane(c, x, y, s, t=0, flip=False):
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s); cut(c, [(-330, -20), (-380, -150), (-300, -150), (-240, -34)], OLIVE2, sh=.8, sd=2); cut(c, [(-340, -30), (-200, -62), (220, -66), (330, -24), (340, 10), (240, 46), (-200, 34)], OLIVE, sh=1.2, sd=3); cut(c, [(210, -60), (260, -104), (120, -108), (80, -64)], ICE, sh=.4, sd=4); cut(c, [(-90, 0), (120, 0), (60, 60), (-130, 60)], OLIVE2, sh=.9, sd=5); disc(c, -180, -12, 34, WHITE, 14, sh=.2); disc(c, 110, 30, 44, OLIVE2, 12, sh=.6); h = 100 * abs(math.sin(t * 31)) + 14; slab(c, 150, 30 - h, 162, 30 + h, GREY, sh=.3, sd=6); c.restore()
def hanger(c, x, y, s, words, col=TEAL, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); cut(c, [(-140, -200), (-100, -240), (100, -240), (140, -200), (140, 210), (-140, 210)], col, sh=1.3, sd=2); disc(c, 0, -150, 58, shade(col, .4), 16, sh=0); [ink(c, w, 0, -20 + 84 * i, 80, CREAM) for i, w in enumerate(words)]; c.restore()
def alarm(c, x, y, s, t, ring=0, m=0):
    j = 9 * math.sin(t * 60) * ring; c.save(); c.translate(x + j, y); c.rotate(.05 * math.sin(t * 50) * ring); c.scale(s, s); [strip(c, a * 80, 120, a * 120, 190, 26, WOOD2, sh=.6) for a in (-1, 1)]; [disc(c, a * 92, -150, 62, MUST, 14, ry=46, rot=a * .6, sh=.8) for a in (-1, 1)]; strip(c, 0, -150, 0, -210, 18, GREY, sh=.5); disc(c, 0, 0, 168, RED, 26, sh=1.2); disc(c, 0, 0, 136, CREAM, 26, sh=.2); [line(c, [(math.cos(i * .5236) * 110, math.sin(i * .5236) * 110), (math.cos(i * .5236) * 126, math.sin(i * .5236) * 126)], 8, NAVY) for i in range(12)]; line(c, [(0, 0), (54, -34)], 15, NAVY); a = -1.57 + m; line(c, [(0, 0), (math.cos(a) * 100, math.sin(a) * 100)], 9, NAVY); dot(c, 0, 0, 13, RED); c.restore()
def therm(c, x, y, h, p, s=1.0):
    slab(c, x - 60 * s, y - h - 50 * s, x + 60 * s, y + 80 * s, CREAM, sh=1.1, sd=2); [line(c, [(x + 20 * s, y - h * i / 6), (x + (46 if i % 2 == 0 else 36) * s, y - h * i / 6)], 5, NAVY) for i in range(7)]; line(c, [(x - 12 * s, y), (x - 12 * s, y - h)], 26 * s, ICE); col = mix(PRINT, RED, clamp(p * 1.3)); line(c, [(x - 12 * s, y), (x - 12 * s, y - h * p)], 18 * s, col); disc(c, x - 12 * s, y + 24 * s, 34 * s, col, 14, sh=.4)
# ---------- people ----------
def dentist(c, x, y, s, **f):
    f.setdefault('mouth', 'smile'); h = doll(c, x, y, s, skin=SKINS[0], coat=WHITE, legs=GREY, hair='rim', haircol=GREY, glasses=True, **f); q = s / 1000; fy = y - 790 * q; r = 1.18 * q; strip(c, x - 98 * r, fy - 56 * r, x + 98 * r, fy - 56 * r, 14 * r, COAL, sh=.2); disc(c, x + 6 * r, fy - 72 * r, 34 * r, ICE2, 14, sh=.5); disc(c, x + 6 * r, fy - 72 * r, 10 * r, NAVY, 8, sh=0); [dot(c, x + 60 * q, y - (600 - 60 * i) * q, 9 * q, GREY) for i in range(5)]; return h
def chemist(c, x, y, s, soot=0, **f):
    f.setdefault('mouth', 'smile'); h = doll(c, x, y, s, skin=SKINS[4], coat=rgb('8A6E4B'), legs=BROWN, hair='side', haircol=rgb('4A3324'), tie=TEAL, shirt=WHITE, stripe='lines', **f); q = s / 1000; fy = y - 790 * q; r = 1.18 * q
    if soot: [dot(c, x + a * r, fy + b * r, z * r, COAL, .55) for a, b, z in ((-60, 20, 24), (46, 44, 20), (20, -30, 14), (-20, 70, 16), (70, -20, 14))]; [cut(c, [(x + a * r, fy - 104 * r), (x + (a + 8) * r, fy - 168 * r), (x + (a + 26) * r, fy - 104 * r)], rgb('4A3324'), sh=.3, sd=i) for i, a in enumerate((-70, -30, 10, 44))]
    return h
def soldier(c, x, y, s, k=0, cap='cap', **f):
    f.setdefault('mouth', 'flat'); h = doll(c, x, y, s, skin=SKINS[(1, 0, 2)[k % 3]], coat=OLIVE, legs=OLIVE2, hair='short', haircol=COAL, tie=OLIVE2, badge=MUST if k == 1 else None, **f); q = s / 1000; fy = y - 790 * q; r = 1.18 * q
    if cap == 'helmet': cut(c, [(x - 116 * r, fy - 50 * r), (x - 98 * r, fy - 124 * r), (x - 44 * r, fy - 160 * r), (x + 44 * r, fy - 160 * r), (x + 98 * r, fy - 124 * r), (x + 116 * r, fy - 50 * r)], OLIVE2, sh=.8, sd=3)
    else: cut(c, [(x - 122 * r, fy - 112 * r), (x - 60 * r, fy - 164 * r), (x + 60 * r, fy - 164 * r), (x + 122 * r, fy - 112 * r), (x + 90 * r, fy - 84 * r), (x - 90 * r, fy - 84 * r)], OLIVE2, sh=.7, sd=4); cut(c, [(x - 84 * r, fy - 84 * r), (x + 84 * r, fy - 84 * r), (x + 64 * r, fy - 58 * r), (x - 64 * r, fy - 58 * r)], COAL, sh=.4, sd=5); disc(c, x, fy - 124 * r, 18 * r, MUST, 9, sh=.3)
    return h
def camera(c, x, y, s, flash=0):
    c.save(); c.translate(x, y); c.scale(s, s); disc(c, -118, -120, 76, ICE2, 16, sh=.8); disc(c, -118, -120, 26, WHITE if not flash else FIRE2, 9, sh=0); strip(c, -118, -46, -118, 70, 24, GREY, sh=.5); slab(c, -90, -90, 90, 90, COAL, sh=1.1, sd=2); disc(c, 0, 0, 62, GREY, 16, sh=.7); disc(c, 0, 0, 44, NAVY, 14, sh=0); dot(c, -14, -14, 12, ICE); c.restore()
    if flash: [cut(c, [(x - 118 * s, y - 120 * s), (x - 118 * s + math.cos(i * .7) * 900, y - 120 * s + math.sin(i * .7) * 900), (x - 118 * s + math.cos(i * .7 + .22) * 900, y - 120 * s + math.sin(i * .7 + .22) * 900)], WHITE, sh=0, edge=0, sd=i) for i in range(9)]
# ---------- icicles on the frame ----------
def cold_at(t):
    P = [(0, 0), (A(hook, 'they') - .1, 0), (A(hook, 'they') + .25, .8), (idea.t0, .55), (A(idea, 'tie'), .15), (cold.t0, .1), (A(cold, 'chill'), .3), (A(cold, 'until') + .4, .9), (one.t0, .9), (A(one, 'cold'), 1.35), (one.t1, 1.3), (two.t0 + .1, .5), (two.t1, .35), (A(photo, 'cold'), .8), (photo.t1, .8), (warm.t0 + .1, .7), (A(warm, "it's"), .32), (warm.t1, .05), (roof.t0, 0), (end.t0, 0), (A(end, 'and') - .1, .1), (TOTAL - .2, .85), (TOTAL + 1, .85)]
    for (a, p), (b, q) in zip(P, P[1:]):
        if a <= t <= b: return lerp(p, q, ease((t - a) / max(.01, b - a)))
    return 0
_stage = K.stage
def stage_ice(c, **k):
    _stage(c, **k); t = K._now[0] / STEP; p = cold_at(t); r = random.Random(12)
    for i in range(23):
        x = 22 + 47 * i + r.uniform(-8, 8); h = r.uniform(70, 210) * p; w = r.uniform(17, 27)
        if h > 8: cut(c, [(x - w, 40), (x + w, 40), (x + w * .45, 46 + h * .55), (x, 46 + h), (x - w * .5, 46 + h * .5)], (ICE2, ICE, WHITE)[i % 3], sh=.6, sd=i, jit=1); line(c, [(x - w * .4, 54), (x - w * .15, 46 + h * .6)], 4, WHITE, .8) if h > 40 else None
        if warm.t0 < t < roof.t1 and i % 3 == 0: z = (t * 1.5 + i * .37) % 1; dot(c, x, 60 + h + 1200 * z * z, 9 * (1 - z * .3), ICE3)
K.stage = stage_ice
# ---------- the shots ----------
def s_fire(c, t, u, d):
    """The odd thing first: a cheerful bat with a small red parcel, and an airfield on fire."""
    base(c, t, 1180, True); smoke(c, 250, 560, t, 4, .8); tower(c, 215, 1190, .92, 1, t); barracks(c, 730, 1200, .80, 1, t); fly(c, 560 + 40 * math.sin(t * 2), 620 + 30 * math.sin(t * 3), 1.15, t, 0, None, .06 * math.sin(t * 2), (0, .5)); [fly(c, x + 34 * math.sin(t * 2.2 + k), y + 20 * math.sin(t * 3 + k), s, t, k, None, .1 * math.sin(t * 2 + k), (0, .5)) for x, y, s, k in ((850, 400, .5, 1), (220, 390, .42, 2), (560, 330, .4, 3), (900, 640, .4, 4), (380, 900, .36, 5))]
def s_new(c, t, u, d):
    """What was left of the opening day."""
    base(c, t, 1120, True); smoke(c, 230, 700, t, 4, .8); smoke(c, 800, 760, t + .5, 4, .8); [strip(c, x, 1140, x + dx, 1140 - h, 26, COAL, 16, sh=.7) for x, dx, h in ((120, 14, 260), (260, -10, 190), (760, 12, 220), (900, -20, 280), (1000, 6, 150))]; [flame(c, x, 1140, .34, t, i) for i, x in enumerate((190, 830, 960))]; [strip(c, x, 1330, x, 980, 26, WOOD2, sh=.8) for x in (250, 830)]; c.save(); c.translate(540, 940); c.rotate(-.05); slab(c, -390, -170, 390, 170, CREAM, sh=1.4, sd=3); cut(c, [(300, -174), (394, -174), (394, -60), (350, -90)], COAL, sh=.1, sd=4); cut(c, [(-394, 90), (-330, 130), (-300, 174), (-394, 174)], COAL, sh=.1, sd=5); ink(c, 'BRAND NEW', 0, -10, 170, NAVY); ink(c, 'AIRFIELD', 0, 124, 120, RED); c.restore()
def cave(c, t, y=330, col=rgb('3C3A5C')):
    sheet(c, col, 'dots'); cut(c, [(-60, -60), (W + 60, -60), (W + 60, y + 30), (900, y - 10), (740, y + 26), (560, y), (360, y + 28), (170, y - 6), (-60, y + 30)], shade(col, .35), sh=1.4, sd=3)
def s_asleep(c, t, u, d):
    cave(c, t, 390); [hang(c, x, y, s, 0, t=t, k=i, mask=i == 1, blanket=(TEAL, MUST, RED)[i % 3]) for i, (x, y, s) in enumerate(((200, 390, 1.0), (540, 400, 1.12), (880, 390, 1.0)))]; [hang(c, x, 880, .8, 0, t=t, k=i + 3, blanket=(MUST, RED, TEAL)[i % 3]) for i, x in enumerate((210, 540, 870))] ; strip(c, -60, 876, W + 60, 884, 30, shade(rgb('3C3A5C'), .35), sh=1); zed(c, 640, 760, t); zed(c, 300, 1240, t + .7, .8)
def s_dentist(c, t, u, d):
    """The next patient."""
    sheet(c, ICE2, 'grid'); slab(c, -60, 1300, W + 60, H + 60, TEAL, sh=1, sd=2, tex='dots'); cut(c, [(520, 760), (720, 700), (860, 1060), (1000, 1090), (980, 1190), (640, 1190)], RED, sh=1.2, sd=3); slab(c, 720, 1180, 800, 1330, GREY, sh=.7, sd=4); strip(c, 960, 260, 760, 420, 20, GREY, sh=.6); disc(c, 740, 440, 92, MUST, 14, sh=1); disc(c, 740, 446, 62, FIRE2, 14, sh=0)
    c.save(); c.translate(720, 940); c.rotate(.12); disc(c, 0, 90, 84, FUR, 14, ry=110, sh=.9); [cut(c, [(a * 50, 20), (a * 130, 60), (a * 116, 170), (a * 60, 150)], WING, sh=.6, sd=5) for a in (-1, 1)]; cut(c, [(-70, 20), (70, 20), (80, 130), (-80, 130)], WHITE, sh=.6, sd=6); bathead(c, 0, -50, 1.35, 1, (-.8, 0), 'o'); c.restore(); h = dentist(c, 300, 1560, 1130, look=(.9, .1), armR=(66, 16), armL=(20, 0)); hx, hy = h[1]; strip(c, hx - 10, hy, hx + 60, hy - 60, 12, GREY, sh=.5); disc(c, hx + 72, hy - 72, 26, ICE, 12, sh=.5); label(c, 'NEXT!', 270, 400, 110, CREAM, NAVY, -.04) if t > .5 else None
def s_tie(c, t, u, d):
    sheet(c, SKYC, 'dots'); y = 760 + 20 * math.sin(t * 4); fly(c, 540, y, 1.75, t * .55, 0, None, .03 * math.sin(t * 3), (0, .9), 'o'); k = ease(clamp((t - .1) / .5)); strip(c, 540, y + 200, 540, y + 330, 10, CREAM, sh=.4); bomb(c, 540, lerp(1600, y + 380, k), 1.5, True, .08 * math.sin(t * 4)); label(c, 'ABOUT 17 GRAMS', 540, 380, 118, CREAM, NAVY, -.02) if t > .7 else None
def s_drop(c, t, u, d):
    sheet(c, SKYC, 'dots'); [cloud(c, x - 40 * t, y, s) for x, y, s in ((300, 1250, 1.0), (900, 1330, .8))]; plane(c, lerp(420, 620, u), 430, 1.15, t); y = lerp(520, 800, ease(clamp(t / .7))); r = random.Random(3); n = int(clamp((t - .4) / 1.0) * 90)
    for i in range(n): a, q = r.uniform(0, 6.283), r.uniform(.2, 1); z = clamp((t - .4 - .008 * i) / .9); tinybat(c, 540 + math.cos(a) * 470 * q * z, y + 90 + math.sin(a) * 330 * q * z + 60 * z, .62, t, i)
    cut(c, [(470, y), (610, y), (600, y + 190), (540, y + 230), (480, y + 190)], GREY, sh=1.2, sd=3); [strip(c, 474, y + 40 + 44 * i, 606, y + 40 + 44 * i, 10, shade(GREY, .3), sh=0) for i in range(3)]; label(c, '1,000 PASSENGERS', 540, 1255, 112, CREAM, NAVY, -.02) if t > .8 else None
def blueprint(c, t, k=1.0, extra=None):
    """The plan, white on blue: a wooden house and the place under its roof."""
    sheet(c, PRINT, 'grid'); w = 9; P = [[(230, 700), (540, 480), (850, 700)], [(230, 700), (300, 660)], [(850, 700), (780, 660)], [(300, 700), (300, 1180), (780, 1180), (780, 700)], [(470, 1180), (470, 880), (610, 880), (610, 1180)], [(200, 700), (880, 700)], [(150, 1180), (930, 1180)]]
    for i, p in enumerate(P): (line(c, p, w, ICE2, .95) if k * len(P) > i else None)
def s_roofplan(c, t, u, d):
    tt = t + T('s_roofplan'); blueprint(c, t, clamp(t / .5)); q = clamp((tt - A(idea, 'roost') + .15) / .5)
    for i, x in enumerate((345, 430, 650, 735)): z = clamp(q * 1.6 - .2 * i); (hang(c, lerp(x + (400 if i > 1 else -400), x, ease(z)), lerp(400, 706, ease(z)), .52, .9 if z < 1 else 0, t=t, k=i) if z > 0 else None)
    arrow(c, 170, 860, 180, 60, MUST, -.75) if q > .6 else None; label(c, 'THE PLAN', 540, 360, 130, CREAM, PRINT, -.02)
def s_nut(c, t, u, d):
    sheet(c, WOOD2, 'lines'); c.save(); c.translate(540, 790); c.rotate(-.03); slab(c, -400, -500, 400, 500, CREAM, sh=1.7, sd=3); ink(c, 'THE WHITE HOUSE', 0, -390, 74, NAVY); line(c, [(-300, -350), (300, -350)], 5, NAVY); [ink(c, w, 0, -200 + 150 * i, 140, NAVY) for i, w in enumerate(('THIS MAN', 'IS NOT', 'A NUT.')) if t > .25 + .30 * i]; line(c, [(-150, 300), (-60, 250), (0, 310), (90, 240), (170, 300)], 8, PRINT) if t > 1.3 else None; c.restore(); k = popk(t, .95)
    if k: c.save(); c.translate(800, 1200); c.rotate(.2); c.scale(k, k); disc(c, 0, 0, 128, rgb('B98A50'), 14, ry=104, sh=1.3); line(c, [(-10, -100), (10, 0), (-6, 100)], 9, WOOD2); [line(c, [(a, b), (a + 26, b + 12)], 6, WOOD2) for a, b in ((-80, -30), (-60, 30), (50, -40), (60, 20), (-40, -60), (30, 60))]; c.restore()
def s_sit(c, t, u, d):
    """Holding a bat still."""
    sheet(c, ICE2, 'grid'); slab(c, -60, 1300, W + 60, H + 60, TEAL, sh=1, sd=2, tex='dots'); a = t * 7; x, y = 540 + 330 * math.cos(a), 520 + 170 * math.sin(a * 1.4); lx, ly = (x - 540) / 330, (y - 760) / 300; dentist(c, 540, 1620, 1150, look=(lx, ly), mouth='o', brow=-1, armL=(120 + 30 * math.sin(a), 30), armR=(120 + 30 * math.cos(a), 30), lean=.06 * lx); fly(c, x, y, .72, t, 0, None, .3 * math.sin(a), (0, 0), 'o')
def fridge(c, t, eyes, frost=1.0):
    sheet(c, ICE3, 'dots'); slab(c, 150, 270, 930, 1370, WHITE, sh=1.6, sd=2); slab(c, 200, 320, 880, 1320, ICE2, sh=.2, sd=3); [slab(c, 200, y, 880, y + 22, GREY, sh=.7, sd=4 + i) for i, y in enumerate((330, 820))]
    for i in range(6): hang(c, 320 + 220 * (i % 3), 352 + 490 * (i // 3), .98, eyes, (0, 0), None, t, i, swing=.03 * (1 if eyes else .3), frost=frost, mood='flat')
def s_chill(c, t, u, d):
    tt = t + T('s_chill'); q = ease(clamp((tt - A(cold, 'chill')) / 1.1)); fridge(c, t, 1 - q, q); therm(c, 968, 1180, 700, lerp(.8, .14, q), .9); r = random.Random(2); [dot(c, r.uniform(200, 880), 320 + (r.uniform(0, 1000) + t * 160) % 1000, r.uniform(5, 10), WHITE) for _ in range(int(40 * q))]; k = popk(tt, A(cold, 'hibernates') + .05); hanger(c, 330, 1130, 1.0 * k, ('DO NOT', 'DISTURB'), TEAL, .08 * math.sin(t * 5)) if k else None
def s_alarm(c, t, u, d):
    tt = t + T('s_alarm'); sheet(c, LILAC, 'dots'); strip(c, -60, 400, W + 60, 400, 34, WOOD2, sh=1); r = tt > A(cold, 'time') - .12; hang(c, 760, 410, 1.6, 1 if r else 0 if tt < A(cold, 'wake') else .25 * abs(math.sin(t * 9)), (-1, 0), t=t, mood='o' if r else 'flat'); slab(c, 90, 1210, 600, 1260, WOOD, sh=1, sd=2); alarm(c, 340, 1010, 1.05, t, 1 if r else 0, t * 3)
def s_plane1(c, t, u, d): sheet(c, SKYC, 'dots'); [cloud(c, (x - 200 * t) % 1500 - 200, y, s) for x, y, s in ((300, 900, 1.0), (1000, 1180, .8), (800, 480, .5))]; plane(c, 540, 760 + 14 * math.sin(t * 4), 1.4, t); label(c, 'TEST 1', 540, 420, 190, CREAM, NAVY, -.03, sh=1.4)
def s_cube(c, t, u, d):
    """Too cold."""
    sheet(c, ICE3, 'grid'); ridge(c, 1250, WHITE, 16, 420, 1, sd=3); hang(c, 540, 520, 1.9, 0, t=0, swing=0, frost=1.6); j = 5 * math.sin(t * 40) * (t < .3); c.save(); c.translate(j, 0); c.new_path(); c.rectangle(270, 480, 540, 810); c.set_source_rgba(*ICE2, .55); c.fill(); slab(c, 230, 440, 850, 500, ICE2, sh=.8, sd=4); [strip(c, x, 480, x, 1290, 44, ICE2, sh=.7) for x in (250, 830)]; slab(c, 230, 1270, 850, 1320, ICE2, sh=.8, sd=5); [line(c, [(a, b), (a + 60, b - 90)], 14, WHITE, .9) for a, b in ((330, 760), (380, 800), (680, 1160))]; c.restore()
def s_late(c, t, u, d):
    sheet(c, rgb('5C7FA0'), 'dots'); strip(c, -60, 420, W + 60, 420, 34, WOOD2, sh=1); [hang(c, 190 + 235 * i, 430, 1.05, 1 if i == 3 else 0, (-.8, 0), t=t * (i == 3), k=i, frost=1 if i < 3 else 0, mood='o' if i == 3 else 'flat') for i in range(4)]; slab(c, 300, 1260, 780, 1310, WOOD, sh=1, sd=2); alarm(c, 540, 1080, .95, t, 1, 0)
def s_mexico(c, t, u, d):
    base(c, t, 1180); disc(c, 880, 520, 110, MUST, 20, sh=.7); cactus(c, 170, 1240, 1.15); cactus(c, 960, 1210, .7); plane(c, lerp(200, 760, u), 660, .8, t); label(c, 'TEST 2', 540, 400, 190, CREAM, RED, -.03, sh=1.4); [strip(c, x, 1330, x, 1100, 20, WOOD2, sh=.6) for x in (400, 760)]; slab(c, 340, 1020, 820, 1170, CREAM, sh=1, sd=4); ink(c, 'NEW MEXICO', 580, 1136, 104, NAVY)
def s_dummy(c, t, u, d):
    tt = t + T('s_dummy'); sheet(c, MUST, 'dots'); bomb(c, 540, 830, 5.2, False, .05 * math.sin(t * 4)); label(c, 'DUMMY', 540, 850, 190, CREAM, NAVY, -.05, sh=1.3); k = popk(tt, A(two, 'works') - .08); label(c, 'IT WORKS', 540, 400, 170 * k, TEAL, CREAM, .03, sh=1.4) if k else None
def s_off(c, t, u, d):
    base(c, t, 1260); disc(c, 860, 420, 100, MUST, 20, sh=.7); cactus(c, 120, 1310, .9); r = random.Random(5); [(lambda x0, y0, s, k: fly(c, (x0 + t * 520 * (.7 + .5 * s)) % 1500 - 200, y0 + 40 * math.sin(t * 4 + k), s, t, k, False, .1, (.8, 0)))(r.uniform(-200, 1200), 420 + 125 * i, r.uniform(.45, .75), i) for i in range(7)]
def s_pose(c, t, u, d):
    """Smile, please."""
    tt = t + T('s_pose'); base(c, t, 1180); barracks(c, 760, 1190, .5); tower(c, 120, 1190, .5); fl = 0 < tt - A(photo, 'pictures') + .02 < .17; soldier(c, 880, 1560, 860, 0, look=(-.9, 0), armL=(82, 60), armR=(30, 110)); camera(c, 660, 860, .9, fl); chemist(c, 330, 1570, 1100, look=(.6, 0), mouth='grin', armR=(38, 120), armL=(38, 120))
def s_sixc(c, t, u, d):
    """Six on a plank, and now the parcels are red."""
    tt = t + T('s_sixc'); a = A(photo, 'real') - .1; sheet(c, SKYW, 'dots'); [(strip(c, -60, y, W + 60, y, 34, WOOD2, sh=1)) for y in (300, 830)]
    for i in range(6): real = tt > a + .05 * i; hang(c, 210 + 330 * (i % 3), 312 + 530 * (i // 3), 1.06 * (1 + .08 * max(0, 1 - abs(tt - a - .05 * i - .05) * 9) if real else 1), 0, pack=real if tt > A(photo, 'and') else None, t=t, k=i, frost=1)
def s_nice(c, t, u, d):
    sheet(c, rgb('E9C9A6'), 'dots'); bathead(c, 540, 830 + 8 * math.sin(t * 2.4), 3.4, 0, mood='smile', rot=.03 * math.sin(t * 1.5)); zed(c, 790, 520, t, 1.5, NAVY); k = popk(t, .35); hanger(c, 190, 500, .75 * k, ('DO NOT', 'DISTURB'), TEAL, .06 * math.sin(t * 5)) if k else None
def s_desert(c, t, u, d):
    """The one thing nobody had asked: where are we?"""
    base(c, t, 1200); disc(c, 540, 620, 250 + 8 * math.sin(t * 5), MUST, 26, sh=1); [strip(c, 540 + math.cos(i * .449 + t * .4) * 290, 620 + math.sin(i * .449 + t * .4) * 290, 540 + math.cos(i * .449 + t * .4) * 380, 620 + math.sin(i * .449 + t * .4) * 380, 40, FIRE, 16, sh=.6) for i in range(14)]; cactus(c, 230, 1300, 1.2); therm(c, 880, 1240, 620, lerp(.3, 1.0, ease(clamp(u * 1.2))), 1.1)
def s_eye(c, t, u, d):
    """One eye. Then the other."""
    tt = t + T('s_eye'); q = tt - A(warm, 'warm') - .05; sheet(c, FIRE2, 'dots'); c.save(); c.translate(540, 830); c.scale(3.6, 3.6); ears(c); disc(c, 0, 0, 78, FUR2, 15, ry=70, sh=.4, sd=5); disc(c, 0, 30, 46, shade(FUR2, -.22), 13, ry=30, sh=.1, sd=6)
    for a, e in ((-1, clamp(q / .16)), (1, clamp((q - .30) / .16))):
        if e < .1: c.new_path(); c.arc(a * 32, -14, 17, .35, math.pi - .35); c.set_source_rgb(*INKY); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        else: c.save(); c.translate(a * 32, -14); c.scale(1, e); dot(c, 0, 0, 24, WHITE); lx = 8 if q > .55 and int(t * 4) % 2 else 0; dot(c, lx, 0, 13, INKY); dot(c, lx - 4, -5, 4, WHITE); c.restore()
    cut(c, [(-13, 14), (13, 14), (0, 28)], WING, sh=.1, sd=8); line(c, [(-14, 44), (0, 40), (14, 44)], 4, INKY); c.restore()
def s_under(c, t, u, d):
    """Home, seen the bat's way: everybody else stands on their head."""
    c.save(); k = ease(clamp(t / .35)); c.translate(540, 800); c.rotate(math.pi * k); c.translate(-540, -800); sheet(c, SKYW); slab(c, -700, -900, W + 700, 2700, SKYW, sh=0, sd=1); slab(c, -700, 1260, W + 700, 2700, DESERT, sh=.8, sd=3); cactus(c, 930, 1290, .8); cut(c, [(-700, -900), (W + 700, -900), (W + 700, 420), (-700, 420)], OLIVE, sh=1.6, sd=4); slab(c, -700, 420, W + 700, 470, WOOD2, sh=1, sd=5); [hang(c, 165 + 150 * i, 470, .76, .55, (0, 0), True, t, i, mood='smile') for i in range(6)]; c.restore(); hourglass(c, 860, 460, .95, clamp(u * 1.05), sand=RED) if k > .9 else None; label(c, '15 MINUTES', 400, 460, 130, CREAM, RED, -.03, sh=1.2) if k > .9 else None
def s_barr(c, t, u, d):
    tt = t + T('s_barr'); b = clamp((tt - A(roof, 'goes') + .15) / .3); base(c, t, 1180, b > .5); smoke(c, 560, 640, t, 4, 1.0) if b > .5 else None; barracks(c, 540, 1220, 1.22 + .03 * b, b * 1.1, t, True); [tinybat(c, 200 + 150 * i + 60 * t, 480 + 40 * (i % 2) - 70 * t, .9, t, i) for i in range(6)] if b else None
def s_tower(c, t, u, d):
    """A candle, they said, that could be seen for miles."""
    base(c, t, 1240, True); tower(c, 540, 1290, 1.15, min(1.35, .5 + t * 1.4), t); barracks(c, 170, 1260, .45, 1, t)
def engine(c, x, y, s, t, k=0):
    c.save(); c.translate(x, y + 5 * math.sin(t * 26 + k)); c.scale(s, s); slab(c, -260, -170, 110, -40, RED, sh=1, sd=2); cut(c, [(110, -40), (110, -240), (220, -240), (262, -130), (262, -40)], RED, sh=1, sd=3); cut(c, [(136, -140), (136, -216), (208, -216), (234, -140)], ICE, sh=.2, sd=4); strip(c, -250, -196, 90, -196, 14, WOOD, sh=.6); [strip(c, -230 + 50 * i, -210, -230 + 50 * i, -182, 10, WOOD, sh=.2) for i in range(7)]; disc(c, 166, -256, 24, FIRE2 if int(t * 8 + k) % 2 else MUST, 9, sh=.4); [(disc(c, a, -30, 58, COAL, 16, sh=.7), disc(c, a, -30, 26, GREY, 10, sh=.2)) for a in (-160, 160)]; c.restore()
def s_engines(c, t, u, d):
    base(c, t, 1160); [cloud(c, 160 - 60 * i, 900 - 30 * i, .6, SMOKE) for i in range(2)]; q = out_cubic(clamp(t / 1.2)); [engine(c, lerp(-900, 0, q) + x, y, .92, t, i) for i, (x, y) in enumerate(((760, 860), (460, 1100), (730, 1350)))]; label(c, 'THE BASE COMMANDER', 540, 400, 108, CREAM, NAVY, -.02)
def fence(c, y0, y1): [line(c, [(x, y1), (x + (y1 - y0), y0)], 5, GREY, .9) for x in range(-900, W + 100, 90)]; [line(c, [(x, y0), (x + (y1 - y0), y1)], 5, GREY, .9) for x in range(-900, W + 100, 90)]; [strip(c, -60, y, W + 60, y, 22, GREY, sh=.7) for y in (y0, y1)]
def s_gate(c, t, u, d):
    tt = t + T('s_gate'); base(c, t, 1100, True); tower(c, 200, 1090, .6, 1, t); barracks(c, 800, 1090, .5, 1, t); fence(c, 760, 1320); box(c, 540, 1040, 120, 100, MUST, sh=1.2); c.new_path(); c.arc(540, 990, 40, math.pi, 0); c.set_source_rgb(*GREY); c.set_line_width(18); c.stroke(); dot(c, 540, 1035, 14, INKY); soldier(c, 225, 1600, 900, 1, 'cap', look=(.9, 0), mouth='talk' if int(t * 8) % 2 else 'o', brow=1, armR=(112, 20), armL=(20, 100)); soldier(c, 870, 1600, 950, 0, 'helmet', look=(-.8, 0), mouth='flat', armL=(78, 98), armR=(14, 0))
def s_secret(c, t, u, d):
    base(c, t, 1180, True); [flame(c, 90 + 150 * i, 1190, 1.5 + .4 * (i % 2), t, i) for i in range(7)]; h = soldier(c, 540, 1680, 1200, 0, 'helmet', look=(0, 0), mouth='flat', armR=(30, 134), armL=(14, 0)); k = popk(t, .2); label(c, 'WHAT FIRE?', 540, 340, 160 * k, CREAM, RED, -.03, sh=1.4) if k else None
def s_oops(c, t, u, d):
    sheet(c, rgb('C9A98A'), 'dots'); ridge(c, 1180, rgb('8F6242'), 10, 500, 1, sd=3); smoke(c, 180, 900, t, 4, .9); smoke(c, 850, 860, t + .6, 4, .9); tl = int(t * 9) % 3; h = chemist(c, 540, 1680, 1300, 1, look=(0, .2), mouth=('o', 'flat', 'talk')[tl], brow=-1, armR=(16, 0), armL=(30, 100))
def s_ash(c, t, u, d):
    """How little."""
    base(c, t, 1060); [strip(c, x, 1100 + dy, x + dx, 1100 + dy - h, 26, COAL, 14, sh=.7) for x, dx, h, dy in ((90, 10, 300, 0), (210, -16, 420, 10), (330, 8, 200, 40), (620, -12, 260, 0), (760, 14, 380, 20), (900, 0, 230, 0), (1000, -14, 330, 40))]; [smoke(c, x, 760, t + i, 3, .6) for i, x in enumerate((200, 740))]; c.save(); c.translate(540, 1370); chemist(c, 0, 0, 430, 1, look=(0, -.6), mouth='o', brow=-1); c.restore(); cactus(c, 850, 1300, .6)
def s_never(c, t, u, d):
    """Back in the store."""
    tt = t + T('s_never'); sheet(c, rgb('6B5D52'), 'lines'); [slab(c, -60, y, W + 60, y + 30, WOOD2, sh=1, sd=i) for i, y in enumerate((640, 1300))]; [bomb(c, 170 + 150 * i, 580, .95, i % 2 == 0) for i in range(6)]; slab(c, 200, 800, 880, 1300, KRAFT, sh=1.4, sd=4); slab(c, 200, 800, 880, 850, shade(KRAFT, .15), sh=.4, sd=5); ink(c, 'BATS', 540, 1040, 190, NAVY); ink(c, 'WAKE GENTLY', 540, 1170, 92, NAVY); k = popk(tt, A(end, 'never') + .15); label(c, 'CANCELLED 1944', 540, 380, 140 * k, RED, CREAM, -.04, sh=1.4) if k else None
def s_whole(c, t, u, d):
    blueprint(c, t); [hang(c, x, 706, .52, 0, t=t, k=i) for i, x in enumerate((345, 430, 650, 735))]; label(c, 'THE PLAN', 540, 360, 130, CREAM, PRINT, -.02)
def s_list(c, t, u, d):
    tt = t + T('s_list'); a = A(end, 'bats', 1) - .05; sheet(c, SKYC, 'dots'); slab(c, 130, 270, 950, 1340, CREAM, sh=1.6, sd=3); ink(c, 'THINGS BATS DO', 540, 410, 118, NAVY); line(c, [(210, 450), (870, 450)], 6, NAVY)
    for i, w in enumerate(('SLEEP', 'WAKE UP', 'FIND A ROOF')):
        y = 640 + 230 * i; z = clamp((tt - a - .34 * i) / .2); slab(c, 210, y - 80, 320, y + 30, WHITE, sh=.6, sd=5 + i); ink(c, w, 370, y + 18, 112, NAVY, 'l'); (line(c, [(226, y - 30), (258, y + 6), (lerp(258, 346, z), lerp(y + 6, y - 116, z))], 20, RED) if z > 0 else None)
def s_did(c, t, u, d):
    """Asleep, at last, all six."""
    cave(c, t, 430); [hang(c, 165 + 150 * i, 432, .74 + .10 * (i % 2), 0, t=t, k=i, mood='smile') for i in (0, 2, 4, 1, 3, 5)]; zed(c, 640, 1010, t, 1.4); zed(c, 230, 960, t + .6, 1.0)
SHOTS = [(0, s_fire), (A(hook, 'brand') - .08, s_new), (A(hook, 'they') - .10, s_asleep), (idea.t0 - .06, s_dentist), (A(idea, 'tie') - .08, s_tie), (A(idea, 'drop') - .08, s_drop), (A(idea, 'and') - .08, s_roofplan), (nut.t0 - .06, s_nut), (cold.t0 - .06, s_sit), (A(cold, 'so') - .08, s_chill), (A(cold, 'then') - .10, s_alarm),
         (one.t0 - .06, s_plane1), (A(one, 'too') - .08, s_cube), (A(one, 'most') - .08, s_late), (two.t0 - .06, s_mexico), (A(two, 'the') - .08, s_dummy), (A(two, 'the', 1) - .08, s_off), (photo.t0 - .06, s_pose), (A(photo, 'six') - .08, s_sixc), (A(photo, "they're") - .10, s_nice), (warm.t0 - .06, s_desert), (A(warm, 'and') - .10, s_eye),
         (roof.t0 - .06, s_under), (A(roof, 'a') - .08, s_barr), (A(roof, 'then') - .08, s_tower), (gate.t0 - .06, s_engines), (A(gate, 'the', 1) - .08, s_gate), (A(gate, "it's") - .08, s_secret), (oops.t0 - .10, s_oops), (oops2.t0 - .06, s_ash), (end.t0 - .06, s_never), (A(end, 'but') - .08, s_whole), (A(end, 'bats', 1) - .10, s_list), (A(end, 'and') - .16, s_did)]
_T = {f.__name__: round(a * STEP) / STEP for a, f in SHOTS}
def T(n): return _T[n]
CH = captions(L)
SHOW = Show(SHOTS, TOTAL, CH, slides=dict(s_dentist=(1, 0), s_drop=(0, -1), s_nut=(1, 0), s_chill=(-1, 0), s_plane1=(1, 0), s_mexico=(1, 0), s_pose=(-1, 0), s_engines=(1, 0), s_never=(0, -1), s_whole=(1, 0)), frame=dict(col=ICE3, inner=NAVY, kind='cut', w=28))
STARTS, SHOTS, draw = SHOW.STARTS, SHOW.SHOTS, SHOW.draw
if __name__ == '__main__':
    import os; os.makedirs('/tmp/s', exist_ok=True); m = sys.argv[1]
    if m == 'info': print('TOTAL', TOTAL); [print(f'{i:2d} {a:6.2f} {b - a:5.2f} {f.__name__}') for i, ((a, f), b) in enumerate(zip(SHOTS, STARTS[1:]))]
    if m == 'sheet': w = [float(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [.75]; ids = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 and sys.argv[2] != 'all' else range(len(SHOTS)); stills(draw, [STARTS[i] + (STARTS[i + 1] - STARTS[i]) * q for i in ids for q in w], '/tmp/s/dd8.jpg', 9 if len(ids) * len(w) > 8 else 4, .22 if len(ids) * len(w) > 8 else .42)
    if m == 'render': render(draw, TOTAL, sys.argv[2], *(float(x) for x in sys.argv[3:5]))
