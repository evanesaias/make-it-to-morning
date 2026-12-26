"""Crooked Getaway CS06: the Goya, the bus driver and the frame, 1961 to 1965, as an evening of television. Every chapter is another channel (black and white, of course), and a gold picture frame is round the screen all the time. Nobody mentions it.
python3 cgs06.py info | sheet all | sheet 3,4 .2,.6 | render out.mp4 [t0 t1]"""
import sys
from cg_kit import *
G = .07
PLAN = [('hook', 0, .20), ('news', G, .20), ('note', G, .16), ('fee', G, .18), ('film', G, .20), ('lost', G, .20), ('trial', G, .22), ('frame', G, .26), ('law', G, .22), ('end', G, .95)]
L, TOTAL = timeline('cgs06', PLAN, .06); TOTAL = round(TOTAL * 30) / 30
hook, news, note, fee, film, lost, trial, fram, law, end = [L[k] for k, _, _ in PLAN]
def T_(l, i, k0=None): return l.at(i) - (l.at(k0) if k0 is not None else l.t0) + .06
def pop(t, a, d=.2, k=2): return out_back(ramp(t, a - .05, a + d - .05), k)
DARKGOLD = rgb('8A5F1C')
# ---------- the frame ----------
def goldframe(c, x0, y0, x1, y1, w, fringe=True):
    """A carved gold frame. The picture in it is x0..y1, w is how wide the wood is. It is drawn once per size and kept."""
    a = [(x0 - w, y0 - w), (x1 + w, y0 - w), (x1 + w, y1 + w), (x0 - w, y1 + w)]; b = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]; o = 14 * w / 80
    if fringe:
        for i in range(4):
            p, q = a[i], a[(i + 1) % 4]; n = max(5, int(math.hypot(q[0] - p[0], q[1] - p[1]) / (w * .8)))
            for j in range(n + 1): X, Y = lerp(p[0], q[0], j / n), lerp(p[1], q[1], j / n); dot(c, X, Y, w * .34 + 4, INK); dot(c, X, Y, w * .34, GOLD); dot(c, X + w * .05, Y + w * .06, w * .15, DARKGOLD)
    for i in range(4):
        q = [a[i], a[(i + 1) % 4], b[(i + 1) % 4], b[i]]; flat(c, q, GOLD); c.new_path(); poly(c, q); c.set_source_rgb(*INK); c.set_line_width(max(3, w * .07)); c.stroke()
        for k, cc, lw in ((.22, PAPER, .05), (.36, DARKGOLD, .09), (.80, DARKGOLD, .12)): line(c, [(lerp(q[0][0], q[3][0], k), lerp(q[0][1], q[3][1], k)), (lerp(q[1][0], q[2][0], k), lerp(q[1][1], q[2][1], k))], max(2, w * lw), cc)
        n = max(3, int(math.hypot(q[1][0] - q[0][0], q[1][1] - q[0][1]) / (w * 1.15))); mid = [(lerp(q[0][0], q[3][0], .58), lerp(q[0][1], q[3][1], .58)), (lerp(q[1][0], q[2][0], .58), lerp(q[1][1], q[2][1], .58))]
        for j in range(1, n): X, Y = lerp(mid[0][0], mid[1][0], j / n), lerp(mid[0][1], mid[1][1], j / n); c.save(); c.translate(X, Y); c.rotate(i * math.pi / 2); flat(c, [(-w * .34, 0), (0, -w * .17), (w * .34, 0), (0, w * .17)], DARKGOLD, True); dot(c, 0, 0, w * .07, PAPER); c.restore()
    for X, Y in a: X = X + (w * .5 if X < x0 else -w * .5); Y = Y + (w * .5 if Y < y0 else -w * .5); dot(c, X, Y, w * .62 + 5, INK); dot(c, X, Y, w * .62, GOLD); [dot(c, X + math.cos(t) * w * .36, Y + math.sin(t) * w * .36, w * .15, DARKGOLD) for t in [k * math.pi / 3 for k in range(6)]]; dot(c, X, Y, w * .17, PAPER)
    c.new_path(); poly(c, b); c.set_source_rgb(*INK); c.set_line_width(max(3, w * .09)); c.stroke()
# ---------- the set ----------
SX0, SY0, SX1, SY1 = 124, 150, 956, 1290; VS = (SX1 - SX0) / 1080; VH = (SY1 - SY0) / VS      # the screen, and what is drawn on it: 1080 wide, VH high
_set = [None]; TV = [False]
def R_(): return COAL if TV[0] else RED                              # there is no colour on television yet
def screen_path(c): x0, y0, x1, y1, r = SX0, SY0, SX1, SY1, 46; c.new_path(); c.arc(x0 + r, y0 + r, r, math.pi, 1.5 * math.pi); c.arc(x1 - r, y0 + r, r, 1.5 * math.pi, 0); c.arc(x1 - r, y1 - r, r, 0, .5 * math.pi); c.arc(x0 + r, y1 - r, r, .5 * math.pi, math.pi); c.close_path()
def cabinet(c):
    rect(c, 0, 0, W, H, INK); [rect(c, x, 0, x + 26, H, COAL) for x in range(14, W, 74)]; slab(c, 30, 1330, 1050, 1880, RED, d=(-16, -14), lw=11); slab(c, 70, 1540, 640, 1830, INK, d=None, rim=True, lw=8); [line(c, [(100, y), (610, y)], 11, PAPER) for y in range(1575, 1820, 34)]; goldframe(c, SX0, SY0, SX1, SY1, 74)
def tv(c, t, fn, ch=1, snow=True):
    """The set. fn draws in its own space, 1080 wide and VH high."""
    if _set[0] is None: s, x = surface(); cabinet(x); _set[0] = s
    c.set_source_surface(_set[0]); c.paint(); c.save(); screen_path(c); c.clip(); c.set_source_rgb(*INK); c.paint(); c.translate(SX0, SY0); c.scale(VS, VS); TV[0] = True; c.save(); (c.translate(0, (-260 * (1 - ramp(t, .10, .30))) if snow and t < .30 else 0)); fn(); c.restore(); TV[0] = False
    [rect(c, 0, y, 1080, y + 5, INK, .16) for y in range(0, int(VH), 16)]; yb = (t * 420) % (VH + 500) - 250; rect(c, 0, yb, 1080, yb + 130, PAPER, .07)
    if snow and t < .20:
        r = random.Random(int(t * 30)); rect(c, 0, 0, 1080, VH, INK, 1 - ramp(t, .08, .20)); [rect(c, x, y, x + r.uniform(20, 90), y + 14, PAPER, 1 - ramp(t, .10, .20)) for x, y in ((r.uniform(-20, 1080), r.uniform(0, VH)) for _ in range(300))]
    c.restore(); screen_path(c); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke()
    a = -2.2 + ch * .62 - (.62 * (1 - ease(ramp(t, 0, .16))) if snow else 0); disc(c, 840, 1685, 136, PAPER, d=None, lw=10)
    for k in range(1, 8): b = -2.2 + k * .62; put(c, str(k), 840 + math.sin(b) * 108, 1685 - math.cos(b) * 108 + 15, 44, RED if k == ch else INK, font='Anton')
    disc(c, 840, 1685, 74, INK, d=(-8, -8), lw=8); line(c, [(840, 1685), (840 + math.sin(a) * 62, 1685 - math.cos(a) * 62)], 18, RED)
def on(ch, snow=False):
    """A shot that is shown on channel ch. snow: the channel has just been changed."""
    def deco(fn):
        def g(c, t, u, d): tv(c, t, lambda: fn(c, t, u, d), ch, snow)
        g.__name__ = fn.__name__; g.__doc__ = fn.__doc__; return g
    return deco
# ---------- people and things ----------
def duke(c, x, y, s, look=0.0, bg=True, w=1.0, eyes='wide'):
    """Our own Duke: a coat full of medals and a man who has seen worse. Fills a canvas of 720 x 880 round (x, y)."""
    c.save(); c.translate(x, y); c.scale(s, s); c.rectangle(-360, -440, 720, 880); c.save(); c.clip(); rect(c, -360, -440, 360, 440, INK if bg else PAPER); c.save(); c.translate(-40, 40); c.scale(1, 1); tint(c, [(-330, -480), (420, -480), (420, 460), (-330, 460)], PAPER, k=.10, size=20); c.restore()
    ink(c, [(-360, 470), (-330, 250), (-190, 150), (-80, 110), (80, 110), (190, 150), (330, 250), (360, 470)], R_(), d=(-24, -10), lw=10); ink(c, [(-90, 70), (90, 70), (110, 160), (0, 210), (-110, 160)], INK, smooth=False, d=None, rim=True, lw=7); head(c, 0, -90, 150, hat=None, hair_='x', eyes=eyes, mouth='flat', look=look); ink(c, [(-128, -150), (-140, -230), (-60, -262), (20, -250), (90, -262), (132, -210), (124, -150), (70, -204), (10, -180), (-60, -206)], INK, d=None, rim=True, lw=6)
    line(c, [(-190, 160), (150, 440)], 44, INK); line(c, [(-190, 160), (150, 440)], 28, PAPER)
    for a, b, q in ((150, 260, 46), (240, 330, 40), (180, 390, 46)): flat(c, [(a + math.cos(i * math.pi / 8) * q * (1 if i % 2 == 0 else .45), b + math.sin(i * math.pi / 8) * q * (1 if i % 2 == 0 else .45)) for i in range(16)], INK); flat(c, [(a + math.cos(i * math.pi / 8) * (q - 8) * (1 if i % 2 == 0 else .45), b + math.sin(i * math.pi / 8) * (q - 8) * (1 if i % 2 == 0 else .45)) for i in range(16)], PAPER); dot(c, a, b, 9, INK)
    c.restore(); c.restore()
def canvas(c, x, y, s, rot=0, framed=False, **k):
    """The painting: 720 x 880 on its stretcher, with or without the gold."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if framed: goldframe(c, -360, -440, 360, 440, 100)
    else: rect(c, -344, -420, 376, 460, INK); slab(c, -372, -452, 372, 452, PAPER, d=None, lw=9)
    duke(c, 0, 0, 1, **k); c.restore()
def bunton(c, x, y, s, **k):
    """A big man in a raincoat and a trilby, glasses. Nobody's likeness."""
    c.save(); c.translate(x, y); c.scale(1.34, 1); k.setdefault('hat', 'fedora'); k.setdefault('coat', R_()); k.setdefault('legs', COAL); h = person(c, 0, 0, s, hatcol=INK, band=PAPER, shadow=False, specs=True, belt=False, buttons=True, collar=True, **k); c.restore(); return [(x + a * 1.34, y + b) for a, b in h]
def bobby(c, x, y, s, **k):
    """A London policeman: a tall helmet."""
    k.setdefault('eyes', 'dot'); h = person(c, x, y, s, hat='none', coat=COAL, legs=COAL, belt=True, buttons=True, collar=False, long_=False, **k); q = s / 1000; X = x; Y = y - 838 * q; ink(c, [(X - 92 * q, Y - 40 * q), (X - 86 * q, Y - 130 * q), (X - 40 * q, Y - 214 * q), (X + 40 * q, Y - 214 * q), (X + 86 * q, Y - 130 * q), (X + 92 * q, Y - 40 * q)], INK, d=(-14 * q, -8 * q), rim=True, lw=6 * q); slab(c, X - 112 * q, Y - 56 * q, X + 112 * q, Y - 30 * q, INK, d=None, lw=5 * q); disc(c, X, Y - 120 * q, 26 * q, PAPER, d=None, lw=4 * q); return h
def oldies(c, x, y, s, t, back=False, happy=False):
    m = 'smile' if happy else 'frown'; person(c, x - 170 * s, y, 900 * s, coat=COAL, hat='cap', hatcol=INK, shadow=False, eyes='dot', mouth=m, back=back, belt=False, collar=False, specs=not back, armL=(14, -60), armR=(14, -60)); person(c, x + 180 * s, y, 860 * s, coat=PAPER, hat=None, hair=PAPER if not back else PAPER, hair_='bun', dress=True, eyes='dot', mouth=m, back=back, specs=not back, armL=(14, -60), armR=(14, -60))
def telly(c, x, y, s, on_=False, t=0):
    c.save(); c.translate(x, y); c.scale(s, s); [line(c, [(k * 60, -160), (k * 150, -330)], 9, PAPER) for k in (-1, 1)]; slab(c, -250, -170, 250, 180, COAL, d=(-16, -14), lw=10); slab(c, -210, -135, 120, 140, PAPER if on_ else INK, d=None, lw=9, rim=not on_); [disc(c, 185, b, 24, PAPER, d=(-4, -4), lw=6) for b in (-90, -20)]; [slab(c, k * 180 - 16, 180, k * 180 + 16, 330, PAPER, d=(-6, 0), lw=6) for k in (-1, 1)]; c.restore()
def licence(c, x, y, s, rot=0, title='TELEVISION', free=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); sheet(c, 0, 0, 760, 560); c.rectangle(-350, -250, 700, 500); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); put(c, title, 0, -130, 116, INK, font='Anton'); put(c, 'LICENCE', 0, -10, 116, INK, font='Anton'); typed_lines(c, -300, 50, 380, 4, 42, 9); ring(c, 220, 130, 84, 10, INK); put(c, '£4', 220, 164, 100, INK, font='Anton') if not free else None; stamp(c, 'FREE', 60, 130, 190, RED, -.12, free) if free else None; c.restore()
def bulbs(c, x0, y0, x1, y1, t, n=(12, 7), r=15):
    P = [(lerp(x0, x1, i / n[0]), y0) for i in range(n[0])] + [(x1, lerp(y0, y1, i / n[1])) for i in range(n[1])] + [(lerp(x1, x0, i / n[0]), y1) for i in range(n[0])] + [(x0, lerp(y1, y0, i / n[1])) for i in range(n[1])]
    for i, (x, y) in enumerate(P): lit = (i + int(t * 7)) % 3 == 0; disc(c, x, y, r + 4 * lit, PAPER if lit else COAL, d=None, lw=5, rim=True)
# ---------- the shots ----------
def s_man(c, t, u, d):
    """The odd thing first: a man in a cell with a gold frame round his neck."""
    rect(c, 0, 0, W, H, PAPER); [line(c, [(x, 0), (x, 1330)], 5, INK, a=.2) for x in range(40, W, 90)]; slab(c, 330, 110, 750, 330, INK, d=None, rim=False, lw=11); put(c, 'H.M. PRISON', 540, 262, 104, PAPER, font='Anton') if 0 else put(c, 'PRISON', 540, 275, 150, PAPER, font='Anton'); rect(c, 0, 1330, W, H, INK); bunton(c, 540, 1700, 1240, look=.18 * math.sin(t * 2.4), mouth='flat', eyes='dot', armL=(10, 4), armR=(10, 4)); goldframe(c, 330, 860, 750, 1220, 74)
    [line(c, [(x, -20), (x, H + 20)], 58, INK) or line(c, [(x, -20), (x, H + 20)], 36, COAL) or line(c, [(x - 11, -20), (x - 11, H + 20)], 7, PAPER) for x in (70, 285, 795, 1010)]
def s_slip(c, t, u, d):
    """The painting walks out of the picture, the frame stays."""
    rect(c, 0, 0, W, H, RED); halftone(c, 'fx', lambda X, Y: .5 * np.clip((Y - 500) / 1300, 0, 1), INK); k = ease(ramp(t, .15, .95)); goldframe(c, 200, 270, 880, 1100, 96); rect(c, 204, 274, 876, 1096, INK); canvas(c, 540 + 1050 * k, 685 + 60 * math.sin(k * 9), .92, .16 * k, look=-.8 * k); q = ramp(t, .5, .8); (put(c, '?', 540, 830, 420, PAPER, font='Anton', a=q) if q > 0 else None)
@on(1, True)
def s_news(c, t, u, d):
    rect(c, 0, 0, 1080, VH, INK); [ring(c, 540, 520, 150 + 130 * i, 7, PAPER, a=.5) for i in range(5)]; person(c, 540, 1500, 1160, coat=COAL, hat=None, hair_='x', tie=PAPER, belt=False, collar=False, long_=False, eyes='dot', mouth='talk' if int(t * 8) % 2 else 'flat', specs=True, armL=(18, -86), armR=(18, -86)); slab(c, 60, 1130, 1020, VH + 40, PAPER, d=(0, -16), lw=11); put(c, 'NEWS', 540, 1360, 230, INK, font='Anton'); label(c, 'AUGUST 1961', 540, 170, 110, rot=-.02) if t > T_(news, 1) - .05 else None
@on(1)
def s_gallery(c, t, u, d):
    rect(c, 0, 0, 1080, VH, PAPER); [line(c, [(x, 0), (x, 1150)], 4, INK, a=.25) for x in range(60, 1080, 80)]; rect(c, 0, 1150, 1080, VH, INK); canvas(c, 540, 560, .80, framed=True, look=.5 * math.sin(t * 1.6)); n = int(lerp(1, 19, ramp(t, T_(news, 5, 3), T_(news, 14, 3)))); [person(c, x, 1560 + b, 620, coat=COAL, hat=h_, back=True, belt=False, hatcol=INK, band=PAPER, armL=(8, 4), armR=(8, 4)) for x, h_, b in ((130, 'bowler', 0), (330, 'lady', 30), (760, 'fedora', 10), (950, 'cap', 30))]; label(c, f'DAY {n}', 880, 160, 110, rot=.05)
@on(1)
def s_price(c, t, u, d):
    rect(c, 0, 0, 1080, VH, INK); r = random.Random(3); [disc(c, r.uniform(0, 1080), ((r.uniform(0, VH) + t * r.uniform(900, 1300)) % (VH + 200)) - 100, 48, PAPER, 48 * abs(math.cos(t * 6 + i)) + 5, d=None, lw=7) for i in range(26)]; canvas(c, 540, 620, .74, look=0); c.save(); c.translate(560, 1130); c.rotate(-.05); q = pop(t, T_(news, 19, 16)); c.scale(max(.01, q), max(.01, q)); ink(c, [(-480, 0), (-390, -140), (440, -140), (440, 140), (-390, 140)], PAPER, smooth=False, d=(-10, -10), lw=10); disc(c, -395, 0, 24, INK, d=None); put(c, '£140,000', 30, 70, 192, INK, font='Anton'); c.restore()
@on(1)
def s_gone(c, t, u, d):
    rect(c, 0, 0, 1080, VH, PAPER); [line(c, [(x, 0), (x, 1150)], 4, INK, a=.25) for x in range(60, 1080, 80)]; rect(c, 0, 1150, 1080, VH, INK); c.save(); c.set_dash([34, 24]); c.rectangle(170, 130, 740, 860); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); c.restore(); disc(c, 540, 220, 20, INK, d=None, rim=False); ink(c, [(528, 220), (552, 220), (552, 290), (590, 290), (590, 250), (614, 250), (614, 316), (528, 316)], INK, smooth=False, d=None, rim=False, lw=3); big(c, 'GONE', 540, 760, 280, col=INK, edge=PAPER, drop=None, k=pop(t, T_(news, 25, 22)), rot=-.05); w = 14 * math.sin(t * 14); bobby(c, 850, 1560, 860, look=-.7, eyes='wide', mouth='o', armL=(160, -20 + w), armR=(10, 6))
@on(2, True)
def s_letter(c, t, u, d):
    """Block letters, as the real one was."""
    rect(c, 0, 0, 1080, VH, COAL); fall(c, 300, 1500, top=.3); k = out_cubic(ramp(t, .12, .42)); c.save(); c.translate(540, lerp(1900, 640, k)); c.rotate(-.04); sheet(c, 0, 0, 860, 1010, fold=True); put(c, 'THE SAME AGAIN:', 0, -330, 92, INK); (put(c, '£140,000', 0, -90, 210, INK, font='Anton') if t > T_(note, 5) - .05 else None); (put(c, 'TO CHARITY', 0, 130, 130, INK) if t > T_(note, 8) - .05 else None); typed_lines(c, -330, 220, 660, 5, 52, 10); c.restore()
    big(c, 'RANSOM', 540, 1290, 190, k=pop(t, .3), rot=.02, drop=INK)
@on(2)
def s_poor(c, t, u, d):
    """Two old people in front of a set they may not switch on."""
    rect(c, 0, 0, 1080, VH, INK); pool(c, 520, 500, 700, core=.1, top=.6) if 0 else None; rect(c, 0, 1240, 1080, VH, COAL); line(c, [(0, 1240), (1080, 1240)], 8, PAPER); slab(c, 90, 120, 330, 430, PAPER, d=None, lw=9); line(c, [(210, 120), (210, 430)], 9, INK); line(c, [(90, 275), (330, 275)], 9, INK); oldies(c, 330, 1330, 1.08, t); telly(c, 830, 960, .95); [line(c, [(700, 870), (870, 1050)], 18, PAPER), line(c, [(870, 870), (700, 1050)], 18, PAPER)]
def s_lic(c, t, u, d):
    rect(c, 0, 0, W, H, RED); rays(c, 540, 700, 20, 0, 1700, INK, k=.25, turn=t * .1); k = out_back(ramp(t, 0, .22), 1.4); licence(c, 540, 700, 1.22 * max(.02, k), -.04)
def s_knock(c, t, u, d):
    """Somebody has come to ask."""
    rect(c, 0, 0, W, H, PAPER); [([line(c, [(x, y - 16), (x, y + 16)], 5, INK, a=.35)], [line(c, [(x - 16, y), (x + 16, y)], 5, INK, a=.35)]) for x in range(60, W, 120) for y in range(80, 1330, 130)]; rect(c, 0, 1330, W, H, INK); slab(c, 90, 230, 640, 1400, INK, d=None, rim=False, lw=11); person(c, 365, 1440, 1060, coat=COAL, hat='bowler', band=RED, belt=False, eyes='slit', mouth='flat', look=.6, armL=(16, 6), armR=(44, 62)); slab(c, 470, 800, 640, 1020, PAPER, rot=0, d=(-10, -8), lw=8) if 0 else box(c, 560, 900, 190, 250, PAPER, .08, d=(-10, -8), lw=8); put(c, 'LICENCE', 560, 850, 44, INK, font='Anton'); put(c, '?', 562, 990, 120, RED, font='Anton'); telly(c, 850, 1060, .72, True); (big(c, '£4 A YEAR', 560, 220, 170, k=pop(t, T_(fee, 14, 3)), rot=-.03, drop=RED) if t > T_(fee, 14, 3) - .06 else None)
@on(3, True)
def s_map(c, t, u, d):
    """The weather: no sign of a Duke anywhere."""
    rect(c, 0, 0, 1080, VH, COAL); [line(c, [(0, y + 14 * math.sin(y)), (1080, y)], 4, PAPER, a=.16) for y in range(60, int(VH), 90)]; gb = [(470, 90), (600, 110), (560, 210), (680, 230), (640, 350), (580, 420), (680, 480), (720, 620), (790, 700), (780, 800), (880, 830), (880, 930), (800, 1010), (840, 1070), (640, 1110), (520, 1120), (330, 1220), (400, 1090), (500, 1020), (400, 980), (420, 850), (520, 810), (500, 690), (430, 640), (470, 540), (380, 520), (360, 380), (400, 200)]; ink(c, gb, PAPER, d=(-16, -14), lw=10); ink(c, [(130, 640), (250, 560), (320, 640), (300, 840), (180, 930), (90, 860)], PAPER, d=(-12, -10), lw=8, tone=False) if 0 else None
    for i, (x, y) in enumerate(((520, 300), (600, 560), (690, 760), (560, 930), (720, 960), (450, 460))): big(c, '?', x, y + 60, 170, col=INK, edge=PAPER, drop=None, k=pop(t, .16 + .09 * i), rot=.1 * (-1) ** i)
    label(c, 'POLICE REPORT', 540, 1330, 96, rot=-.015)
@on(4, True)
def s_den(c, t, u, d):
    """A den for any villain: a glass wall with the sea behind it, a big chair, and on an easel..."""
    rect(c, 0, 0, 1080, VH, INK); slab(c, 60, 90, 1020, 760, COAL, d=None, rim=True, lw=12); c.save(); c.rectangle(66, 96, 948, 658); c.clip(); [line(c, [(x, 760), (x + 30 * math.sin(t * 2 + x), 640), (x - 10, 520)], 16, PAPER, smooth=True) for x in (120, 190, 930, 985)]; X = lerp(-150, 760, u); w = 26 * math.sin(t * 9); ink(c, [(X + 210, 330), (X + 90, 262), (X + 10, 150), (X - 10, 268), (X - 160, 310), (X - 270, 230 + w), (X - 250, 330 + w), (X - 280, 430 + w), (X - 160, 356), (X + 90, 392)], PAPER, d=(-10, -12), lw=9); dot(c, X + 140, 318, 10, INK); [ring(c, 300 + 260 * i + 20 * math.sin(t * 3 + i), 740 - ((t * 260 + i * 230) % 640), 16 + 5 * i, 5, PAPER) for i in range(3)]; c.restore(); [slab(c, x, 90, x + 18, 760, PAPER, d=None, lw=6) for x in (370, 690)]
    ink(c, [(60, VH + 20), (70, 900), (130, 780), (380, 780), (440, 900), (450, VH + 20)], INK, d=(-18, -14), rim=True, lw=11); head(c, 255, 800, 92, hat=None, back=True); [line(c, [(760, 640), (660, VH)], 24, PAPER), line(c, [(780, 640), (930, VH)], 24, PAPER)]; canvas(c, 780, 850, .52, .03, framed=True, look=-.8)
def s_ward(c, t, u, d):
    """Really: a back bedroom, a wardrobe, and somebody who looks out from behind it."""
    rect(c, 0, 0, W, H, PAPER); [([dot(c, x, y, 17, RED)], [dot(c, x + math.cos(a) * 22, y + math.sin(a) * 22, 10, INK, .3) for a in (0, 1.57, 3.14, 4.71)]) for i, x in enumerate(range(60, W, 140)) for y in range(80 + 60 * (i % 2), 1290, 130)]; rect(c, 0, 1290, W, H, INK); k = ease(ramp(t, .15, .55)) - .9 * ease(ramp(t, d - .42, d - .12)) * (d > 1.6); canvas(c, lerp(560, 770, k), 850, .74, .03 * k, look=lerp(-.2, .9, k)); slab(c, 120, 250, 660, 1290, COAL, d=(-20, -14), lw=12); [slab(c, a, 330, a + 220, 1090, INK, d=None, rim=True, lw=7) for a in (160, 400)]; [disc(c, a, 720, 19, GOLD, lw=6) for a in (360, 420)]; slab(c, 150, 1130, 630, 1240, INK, d=None, rim=True, lw=7); disc(c, 390, 1185, 17, GOLD, lw=6); slab(c, 200, 150, 420, 252, RED, d=(-10, -8), lw=9); line(c, [(210, 200), (410, 200)], 8, INK); label(c, 'NEWCASTLE', 760, 200, 88, RED, rot=.03) if t > T_(film, 23, 17) - .06 else None; slab(c, -30, 1250, 1110, 1310, INK, d=None, rim=False) if 0 else None
@on(5, True)
def s_left(c, t, u, d):
    """Left luggage: a shelf of cases, and one of them has a face."""
    rect(c, 0, 0, 1080, VH, INK); r = random.Random(6); [slab(c, 0, y, 1080, y + 26, PAPER, d=(0, -8), lw=8) for y in (430, 830, 1230)]
    for y, cs in ((430, ((60, 250, 200), (350, 200, 270), (590, 300, 190), (920, 200, 240))), (830, ((40, 200, 260), (820, 260, 220))), (1230, ((60, 330, 230), (430, 240, 170), (720, 300, 280)))):
        for x, w, h in cs: slab(c, x, y - h, x + w, y, COAL, d=(-12, -10), lw=9); [slab(c, x + w * q, y - h, x + w * q + 22, y, PAPER, d=None, lw=5) for q in (.2, .7)]; line(c, [(x + w * .4, y - h), (x + w * .42, y - h - 34), (x + w * .6, y - h - 34), (x + w * .62, y - h)], 11, PAPER)
    c.save(); c.rectangle(262, 456, 540, 374); c.clip(); k = ease(ramp(t, T_(lost, 3), T_(lost, 3) + .4)); canvas(c, 530, lerp(1100, 700, k), .52, .05, look=.6 * math.sin(t * 2)); c.restore(); q = pop(t, T_(lost, 10)); (tag(c, 700, 560, '?', .9 * q, .1 * math.sin(t * 3), col=INK) if q > .05 else None); label(c, 'LEFT LUGGAGE', 540, 1370, 116, rot=-.01)
@on(5)
def s_yard(c, t, u, d):
    rect(c, 0, 0, 1080, VH, PAPER); rect(c, 0, 1200, 1080, VH, INK); slab(c, 60, 110, 1020, 290, INK, d=None, rim=False); put(c, 'SCOTLAND YARD', 540, 252, 150, PAPER, font='Anton'); slab(c, 640, 420, 1000, 1200, COAL, d=(-16, -10), lw=11); [line(c, [(x, 420), (x, 1200)], 9, PAPER) for x in (820,)]; disc(c, 560, 460, 62, PAPER, d=(-10, -10), lw=9); line(c, [(560, 330), (560, 400)], 12, INK); X = lerp(60, 560, ease(u)); w = math.sin(t * 11); bunton(c, X, 1290, 900, look=.7, mouth='flat', eyes='dot', walk=.45 * w, armL=(14 + 12 * w, 14), armR=(14 - 12 * w, 14))
@on(5)
def s_says(c, t, u, d):
    """He puts his hand up like a boy in school."""
    rect(c, 0, 0, 1080, VH, INK); pool(c, 380, 420, 760, core=.12, top=.7); k = out_back(ramp(t, .08, .34), 1.5); bunton(c, 360, 1720, 1240, look=.5, mouth='talk' if int(t * 8) % 2 else 'flat', eyes='dot', armL=(10, 4), armR=(lerp(10, 158, k), 6)); bobby(c, 930, 1660, 900, look=-.8, eyes='wide', mouth='o', armL=(20, -70), armR=(20, -70)); slab(c, 560, 1180, 1100, VH + 40, COAL, d=(0, -14), lw=11)
def podium(c, x, y, s, name): c.save(); c.translate(x, y); c.scale(s, s); ink(c, [(-230, 0), (230, 0), (190, 560), (-190, 560)], PAPER, smooth=False, d=(-18, -12), lw=11); put(c, name, 0, 130, 86, INK, font='Anton'); disc(c, 0, 240, 46, INK, d=None); c.restore()
@on(6, True)
def s_quiz(c, t, u, d):
    """The trial is a quiz show."""
    rect(c, 0, 0, 1080, VH, INK); rays(c, 540, 560, 18, 0, 1300, COAL, turn=t * .15); bulbs(c, 50, 50, 1030, 1380, t); big(c, 'STEAL OR DEAL', 540, 250, 170, k=1, rot=-.03, drop=None, out=0) if 0 else big(c, 'DID HE STEAL IT?', 540, 250, 150, rot=-.02, drop=COAL); w = math.sin(t * 7); person(c, 330, 1420, 960, coat=INK, hat=None, hair_='x', tie=PAPER, belt=False, collar=False, eyes='dot', mouth='talk' if int(t * 8) % 2 else 'flat', look=.5, armL=(24, 20), armR=(96 + 14 * w, 34)); [disc(c, 330 + e * (84 + 6 * (i % 2)), 590 + 40 * i, 34, PAPER, d=(-6, -5), lw=6) for e in (-1, 1) for i in range(3)]; ink(c, [(238, 590), (250, 510), (330, 480), (410, 510), (422, 590), (380, 546), (280, 546)], PAPER, d=(-8, -6), lw=7); podium(c, 330, 960, .92, 'LAWYER'); bunton(c, 780, 1440, 900, look=-.5, mouth='flat', eyes='dot'); podium(c, 780, 980, .92, 'MR BUNTON')
@on(6)
def s_isnt(c, t, u, d):
    rect(c, 0, 0, 1080, VH, PAPER); bulbs(c, 50, 50, 1030, 1380, t); put(c, 'THE LAW OF 1965', 540, 240, 104, INK, font='Anton')
    for i, (y, s, k0) in enumerate(((420, 'TAKING IT', 0), (640, 'HIDING IT', .25), (860, 'GIVING IT BACK', .5))):
        k = ramp(t, k0 + .02, k0 + .16); slab(c, lerp(1200, 130, k), y - 80, lerp(2130, 950, k) if k < 1 else 950, y + 80, INK, d=None, rim=False); (put(c, s, 460, y + 42, 116, PAPER, font='Anton') if k >= 1 else None); (put(c, '+', 890, y + 44, 130, PAPER, font='Anton') if k >= 1 and i < 2 else None)
    q = pop(t, T_(trial, 14, 10)); (c.save(), c.translate(540, 1120), c.rotate(-.04), c.scale(max(.01, q), max(.01, q)), put(c, '= NOT STEALING', 0, 60, 170, INK, font='Anton'), c.restore()) if q > .02 else None
@on(6)
def s_jury(c, t, u, d):
    rect(c, 0, 0, 1080, VH, INK); r = random.Random(12); hats = [None, 'cap', 'lady', None, 'fedora', None, 'bowler', None, 'lady', 'cap', None, None]; g = T_(trial, 19, 16)
    for i in range(12): x, y = 150 + 156 * (i % 6), 420 + 330 * (i // 6); a = math.sin(t * 9 + i) * (t < g); [slab(c, x - 80, y + 90, x + 80, y + 190, COAL, d=(-8, -8), lw=7)]; head(c, x, y + 7 * a, 66, hat=hats[i], shadow=False, hair_='x' if hats[i] is None else None, eyes='dot', mouth='flat', tash=i in (4, 6), specs=i in (3, 10), look=r.uniform(-.6, .6), hatcol=INK, band=PAPER)
    [disc(c, 540 + math.cos(k * math.pi / 6) * 0, 0, 1) for k in range(0)]; q = pop(t, g, .16); c.save(); c.translate(540, 1130); c.scale(max(.01, q), max(.01, q)); slab(c, -460, -150, 460, 150, PAPER, d=None, lw=12); put(c, 'NOT GUILTY', 0, 74, 204, INK, font='Anton'); c.restore(); bulbs(c, 60, 940, 1020, 1320, t * 2, (12, 5)) if q > .5 else None
def s_never(c, t, u, d):
    """Off the air for a moment: the painting is back, on a nail, and looks naked."""
    rect(c, 0, 0, W, H, PAPER); [line(c, [(x, 0), (x, 1330)], 4, INK, a=.25) for x in range(60, W, 80)]; rect(c, 0, 1330, W, H, INK); canvas(c, 540, 730, 1.0, .02 * math.sin(t * 3), look=.8 * math.sin(t * 2.2)); k = ramp(t, T_(fram, 6), T_(fram, 7) + .2); c.save(); c.set_dash([40, 26]); c.set_line_dash if 0 else None; c.rectangle(90, 180, 900, 1100); c.set_source_rgba(*RED, k); c.set_line_width(20); c.stroke(); c.restore(); [big(c, '?', x, y, 200, col=RED, edge=PAPER, drop=None, k=pop(t, T_(fram, 7) + .1), rot=q) for x, y, q in ((130, 290, -.2), (950, 290, .2))]
@on(6)
def s_guilty(c, t, u, d):
    rect(c, 0, 0, 1080, VH, PAPER); rays(c, 540, 640, 20, 0, 1400, INK, k=.35, turn=.2 * t); goldframe(c, 330, 440, 750, 900, 74); rect(c, 334, 444, 746, 896, INK); q = pop(t, .06, .16); big(c, 'GUILTY', 540, 320, 260, k=q, rot=-.03, drop=COAL); m = pop(t, T_(fram, 9, 8)); (big(c, '3 MONTHS', 540, 1240, 230, k=m, rot=.02, drop=COAL) if m > 0 else None); [line(c, [(x, 444), (x, 896)], 30, INK) or line(c, [(x, 444), (x, 896)], 18, PAPER) for x in (420, 500, 580, 660)] if m > .5 else None
@on(7, True)
def s_law(c, t, u, d):
    """The new law, on a long roll."""
    rect(c, 0, 0, 1080, VH, COAL); k = ease(ramp(t, .1, .8)); slab(c, 150, 170, 930, 170 + 1060 * k, PAPER, d=None, lw=10); c.save(); c.rectangle(150, 170, 780, 1060 * k); c.clip(); put(c, 'THEFT ACT', 540, 380, 170, INK, font='Anton'); put(c, '1968', 540, 560, 170, INK, font='Anton'); typed_lines(c, 230, 620, 620, 4, 46, 10); put(c, 'NO BORROWING', 540, 930, 108, INK, font='Anton'); put(c, 'OF PAINTINGS', 540, 1060, 108, INK, font='Anton'); typed_lines(c, 230, 1110, 620, 2, 46, 10); c.restore(); [slab(c, 110, y - 42, 970, y + 42, PAPER, d=(0, -14), lw=11) or [disc(c, x, y, 52, INK, d=(-8, -8), lw=8, rim=True) for x in (110, 970)] for y in (170, 170 + 1060 * k)]
@on(7)
def s_files(c, t, u, d):
    """An open drawer. Who the other man was stays in the dark, and so does the picture."""
    rect(c, 0, 0, 1080, VH, INK); pool(c, 700, 420, 620, core=.1, top=.7); person(c, 700, 1200, 1000, coat=INK, legs=INK, hat='fedora', band=PAPER, skin=INK, eyes='none', mouth='none', look=0, armL=(12, 5), armR=(12, 5)); big(c, '?', 700, 470, 260, drop=None, k=pop(t, T_(law, 18, 12)), rot=.04); k = ease(ramp(t, 0, .5)); slab(c, 40, 760, 560, VH + 20, COAL, d=(-16, -14), lw=11); [slab(c, 70, y, 530, y + 190, INK, d=None, rim=True, lw=8) or slab(c, 230, y + 80, 370, y + 115, PAPER, d=None, lw=6) for y in (1010, 1220)]; [box(c, 300 + 6 * i, 780 - 60 * k + 24 * i, 440, 330, PAPER, .02 * (i - 1), d=(-10, -8), lw=8) for i in range(3)]; slab(c, 40, 830 + 30 * k, 580, 990 + 30 * k, COAL, d=(-14, -14), lw=11); slab(c, 220, 895 + 30 * k, 390, 930 + 30 * k, PAPER, d=None, lw=6); label(c, 'SECRET', 300, 640, 90, rot=-.03)
@on(7)
def s_shut(c, t, u, d):
    rect(c, 0, 0, 1080, VH, PAPER); [line(c, [(0, y), (1080, y + 40)], 4, INK, a=.2) for y in range(40, 1500, 90)]; c.save(); c.translate(540, 700); c.rotate(-.03); ink(c, [(-400, -430), (-60, -430), (-10, -500), (330, -500), (380, -430), (400, -430), (400, 440), (-400, 440)], COAL, smooth=False, d=(-18, -16), lw=12); stamp(c, 'NOT CHARGED', 0, 20, 146, PAPER, -.10, ramp(t, .22, .34)); c.restore()
def s_free(c, t, u, d):
    """Colour at last."""
    rect(c, 0, 0, W, H, INK)
    for i, (x, y) in enumerate(((220, 330), (860, 260), (560, 180), (140, 620), (940, 600))):
        q = (t * .9 + i * .21) % 1; [line(c, [(x + math.cos(a) * 200 * q, y + math.sin(a) * 200 * q + 60 * q * q), (x + math.cos(a) * 240 * q, y + math.sin(a) * 240 * q + 60 * q * q)], 11 * (1 - q) + 1, (RED, PAPER)[i % 2]) for a in [k * math.pi / 7 for k in range(14)]]
    big(c, '2000', 540, 420, 330, k=pop(t, .10), rot=-.03); oldies(c, 540, 1560, 1.12, t, happy=True); k = ramp(t, T_(end, 10) - .05, T_(end, 10) + .12); licence(c, 540, lerp(1900, 1090, out_cubic(ramp(t, T_(end, 8), T_(end, 8) + .25))), .92, .02, free=k) if t > T_(end, 8) else None
def room_(c, t, z):
    """The living room. The set in the middle of it is the set we have been looking at."""
    c.save(); c.translate(540, 720); c.scale(z, z); c.translate(-540, -720)
    if _set[0] is None: s, x = surface(); cabinet(x); _set[0] = s
    rect(c, -2600, -2600, 3700, 3200, PAPER); [rect(c, x, -2600, x + 40, 2060, RED, .9) for x in range(-2600, 3700, 190)]; rect(c, -2600, 2060, 3700, 5200, INK); slab(c, -500, 1900, 1580, 2080, COAL, d=(0, -20), lw=20); [slab(c, x, 2080, x + 110, 2700, COAL, d=(-20, 0), lw=18) for x in (-440, 1410)]; [line(c, [(540 + k * 90, 40), (540 + k * 420, -560)], 26, INK) for k in (-1, 1)]; c.set_source_surface(_set[0]); c.paint()
    disc(c, 840, 1685, 136, PAPER, d=None, lw=10); disc(c, 840, 1685, 74, INK, d=None, lw=8); line(c, [(840, 1685), (880, 1640)], 18, RED); c.save(); screen_path(c); c.clip(); rect(c, 0, 0, W, H, COAL); q = ramp(t, .35, .55); c.translate(540, 720); w, h = lerp(430, 60, ease(q)), lerp(590, 10, ease(q)); flat(c, [(math.cos(a) * w, math.sin(a) * h) for a in [i * math.pi / 14 for i in range(28)]], PAPER); c.restore(); screen_path(c); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke()
    for x, h_ in ((-400, 0), (1500, 1)): c.save(); c.translate(x, 3050); person(c, 0, 0, 1950, coat=COAL if not h_ else PAPER, hat='cap' if not h_ else None, hatcol=INK, hair=PAPER, hair_='bun' if h_ else None, dress=bool(h_), back=True, belt=False, armL=(12, 6), armR=(12, 6)); c.restore()
    c.restore()
def s_zoom(c, t, u, d):
    """And there it is, round the telly. Nobody in the room says a word."""
    z = lerp(1.0, .54, ease(ramp(t, .05, .62))); room_(c, t, z); g = t - .85
    if g > 0: x, y = 540 + 455 * .54, 720 - 608 * .54; r = 150 * math.sin(math.pi * min(1, g / .5)); [line(c, [(x - math.cos(a) * r, y - math.sin(a) * r), (x + math.cos(a) * r, y + math.sin(a) * r)], 14, PAPER) for a in (0, 1.57)] if r > 4 else None
A = lambda l, i, b=.06: l.at(i) - b
S0 = lambda l: l.t0 - .06
SHOTS = [(0, s_man), (A(hook, 9), s_slip), (S0(news), s_news), (A(news, 3), s_gallery), (A(news, 16), s_price), (A(news, 22), s_gone), (S0(note), s_letter), (A(note, 10), s_poor), (S0(fee), s_lic), (A(fee, 3), s_knock), (S0(film), s_map), (A(film, 4), s_den), (A(film, 17), s_ward),
         (S0(lost), s_left), (A(lost, 13), s_yard), (A(lost, 23), s_says), (S0(trial), s_quiz), (A(trial, 10), s_isnt), (A(trial, 16), s_jury), (S0(fram), s_never), (A(fram, 8), s_guilty), (S0(law), s_law), (A(law, 12), s_files), (A(law, 23), s_shut), (S0(end), s_free), (A(end, 13), s_zoom)]
CH = captions(L)
FULL = ('s_man', 's_slip', 's_lic', 's_knock', 's_ward', 's_never', 's_free', 's_zoom')
SHOW = Show(SHOTS, TOTAL, CH, turns=dict(s_slip='left', s_knock='left', s_ward='up', s_free='ink'), bare=[f.__name__ for _, f in SHOTS if f.__name__ not in FULL or f.__name__ == 's_zoom'])
STARTS, SHOTS, draw = SHOW.STARTS, SHOW.SHOTS, SHOW.draw
if __name__ == '__main__': main(globals(), 'cgs06')
