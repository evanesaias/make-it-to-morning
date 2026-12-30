"""What the shots of Long 12 share: the top of the picture with a small mailbox that counts (`hud12`), a postage stamp for every night (`card12`), the beach toward the sea (`sea_side`) and toward the lighthouse (`shore12`), one page as big as the picture (`letter12`), him and crabs in common poses."""
from L12_base import *
from longform import fact_tag
# ---------------- top of the picture ----------------
def mailbox12(c, x, y, s, n=0, flag=1.0, pop=0.0, lw=.09):
    """A small mailbox with its flag up when there is mail."""
    with At(c, x, y, s * (1 + .25 * pop)):
        sv(c, 'M-.62 .40 L-.62 -.10 C-.62 -.48 -.34 -.56 -.18 -.56 L.46 -.56 C.70 -.56 .78 -.34 .78 -.10 L.78 .40 Z'); fill_stroke(c, rgb('4C8AE8'), lw, INK); sv(c, 'M-.62 .40 L-.62 -.10 C-.62 -.40 -.46 -.54 -.22 -.54 C.02 -.54 .16 -.40 .16 -.10 L.16 .40 Z'); fill_stroke(c, rgb('7FB0FF'), lw, INK); line(c, [(-.40, .02), (-.04, .02)], .09, INK)
        a = lerp(1.57, 0, flag); c.save(); c.translate(.50, -.02); c.rotate(a); line(c, [(0, 0), (0, -.72)], .16, INK); line(c, [(0, 0), (0, -.72)], .07, rgb('FF5A46')); rr(c, -.02, -.80, .34, .24, .03); fill_stroke(c, rgb('FF5A46'), .07, INK); c.restore()
def hud12(c, t, a=1.0):
    if a < .01: return
    c.push_group(); hm, ap = fmt(minute12(t)); lab = night12(t); w1, w2, w3 = tw(lab, 40), tw(hm, 40), tw(ap, 24); wd_ = 32 + w1 + 24 + 26 + w2 + 7 + w3 + 30; rr(c, 44, 34, wd_, 68, 34); c.set_source_rgba(*INK, .80); c.fill(); x = 44 + 32; text(c, lab, x, 82, 40, SUN, align='l'); x += w1 + 24; c.rectangle(x, 50, 4, 36); fillc(c, (1, 1, 1), .28); x += 26; text(c, hm, x, 82, 40, PAPER, align='l'); text(c, ap, x + w2 + 7, 82, 24, SUN, align='l')
    n = sum(t >= g for g in GOT) if t >= CS[1] else 3; new = since(t, GOT) if t >= CS[1] else 9; w_ = 150; x0 = W - 44 - w_; rr(c, x0, 34, w_, 68, 34); c.set_source_rgba(*INK, .80); c.fill(); mailbox12(c, x0 + 50, 72, 38, n, 1.0 if new < 6 else 0.0 if new > 6.3 else 1 - ramp(new, 6, 6.3), max(0, 1 - new / .5) if new < .5 else 0); text(c, str(n), x0 + 110, 84, 44, PAPER if n else rgb('8E96BC'))
    g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
# ---------------- the card of a night: an envelope, a stamp, a postmark ----------------
ENV = {1: ('F6EBD2', 'To whoever|finds this'), 2: ('E3F1EC', 'To the neighbor'), 3: ('FBE9DC', 'To the neighbor'), 4: ('D9E0EE', 'To the neighbor!!'), 5: ('EFE6F2', 'To the neighbor?'), 6: ('E6E9EE', 'To somebody'), 7: ('E9F0DC', 'To the thumb'), 8: ('FFF0D2', 'Home')}
def _stampart(c, n, t):
    """What is on the stamp of night n, in a frame from (-250, -290) to (250, 210)."""
    c.save(); c.rectangle(-250, -290, 500, 500); c.clip(); c.translate(-960, -540)
    if n == 1: sky12(c, 'dusk12', 640, t, 3, 2); Sea12('dusk12', 640).draw(c, t); isle12(c, 860, 716, .62, t, 'dusk12', 1, th=.6, sign=False, a=.5)
    elif n == 2: sky12(c, 'morn12', 560, t, 3, 4); w = Sea12('morn12', 560, amp=.9); w.draw(c, t, ins=((4, lambda c: bottle12(c, 960, w.at(4, 960, t) - 60, 330, .5 + .12 * math.sin(t * 3))),))
    elif n == 3: c.set_source_rgb(*rgb('7FE0EE')); c.paint(); c.rectangle(700, 560, 520, 300); fillc(c, '3AA6D0'); [oval(c, 960, 650, 90 + 70 * k, 14 + 10 * k) or (c.set_source_rgba(1, 1, 1, .7), c.set_line_width(7), c.stroke()) for k in range(3)]; sv(c, 'M960 300 C1000 380 1060 440 1060 520 C1060 580 1010 616 960 616 C910 616 860 580 860 520 C860 440 920 380 960 300 Z'); fill_stroke(c, rgb('D9F8FF'), 13); [disc(c, 930 + 60 * k, 520, 13) or fillc(c, INK) for k in (0, 1)]; c.new_path(); c.arc(960, 548, 24, .2, 2.9); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
    elif n == 4: c.set_source_rgb(*rgb('3A4E66')); c.paint(); [cloudbank(c, 680 + 190 * i, 430 - 20 * (i % 2), 300, 120, rgb('1E2A3E'), 1, i) for i in range(3)]; poly(c, [(990, 420), (930, 540), (985, 540), (940, 660), (1060, 500), (1000, 500), (1040, 420)]); fill_stroke(c, SUN, 10); w = Sea12('storm12', 600, amp=1.5, sharp=1, foam=.8); w.draw(c, t, start=3)
    elif n == 5: c.set_source_rgb(*rgb('4A3A6E')); c.paint(); [(poly(c, [(960, 520), (960 + 600 * math.cos(a), 520 + 600 * math.sin(a)), (960 + 600 * math.cos(a + .2), 520 + 600 * math.sin(a + .2))]), fillc(c, SUN_L, .40)) for a in (i * math.pi / 8 for i in range(16))]; lens12(c, 960, 520, 390, t, 1, .4)
    elif n == 6: c.set_source_rgb(*rgb('BFD0DC')); c.paint(); mitten12(c, 960, 520, 230, .08)
    elif n == 7: blit(c, allstars12(), -300, 60); Sea12('dark12', 620).draw(c, t); (lambda x, y: (glow(c, x, y, 120, SUN_L, .9), disc(c, x, y, 13), fillc(c, (1, 1, .9))))(1010, 606)
    else: sky12(c, 'dawn12', 600, t, 2, 6); sun3(c, 960, 560, 92); Sea12('dawn12', 600).draw(c, t)
    c.restore()
def stamp12(c, x, y, s, n, t, rot=0.0, word=None):
    """A postage stamp with the little teeth."""
    with At(c, x, y, s, rot):
        def S_(d=0): c.new_path(); c.rectangle(-300 + d, -350 + d, 600 - 2 * d, 700 - 2 * d)
        c.save(); c.translate(12, 18); S_(); fillc(c, (0, 0, .08), .28); c.restore(); S_(); c.set_source_rgb(*rgb('FFFDF6')); c.fill()
        c.save(); [(disc(c, -300 + 600 * i / 12, q, 15), c.set_source_rgb(*c.bg), c.fill()) for i in range(13) for q in (-350, 350)] if False else None; c.restore()
        _stampart(c, n, t); c.rectangle(-250, -290, 500, 500); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); text(c, word or f'NIGHT {n}', -2, 306, 92 if n < 8 else 84, INK, track=4)
def teeth12(c, x, y, s, col, rot=0.0):
    with At(c, x, y, s, rot): [(disc(c, -300 + 600 * i / 12, q, 16), fillc(c, col)) for i in range(13) for q in (-350, 350)]; [(disc(c, q, -350 + 700 * i / 14, 16), fillc(c, col)) for i in range(15) for q in (-300, 300)]
def postmark12(c, x, y, s, a=.8, rot=-.2, word='FAR ENOUGH', col=INK):
    with At(c, x, y, s, rot):
        c.push_group(); [(disc(c, 0, 0, r), c.set_source_rgb(*col), c.set_line_width(w), c.stroke()) for r, w in ((150, 9), (96, 6))]
        for i, ch in enumerate(word): q = (i - (len(word) - 1) / 2) * .27; c.save(); c.rotate(q); text(c, ch, 0, -108, 36, col); c.restore()
        for i, ch in enumerate('LIGHT NO. 36'): q = (i - 5.5) * .20; c.save(); c.rotate(-q); text(c, ch, 0, 134, 30, col); c.restore()
        text(c, 'MAIL', 0, 20, 62, col); [line(c, [(150 + 30 * k, y0 + 13 * math.sin(k * 1.25)) for k in range(16)], 9, col) for y0 in (-66, -22, 22, 66)]; g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
def card12(c, u, t, n):
    col, to = ENV[n]; c.set_source_rgb(*rgb(col)); c.paint(); g = cairo.RadialGradient(960, 500, 200, 960, 540, 1200); g.add_color_stop_rgba(0, 1, 1, 1, .35); g.add_color_stop_rgba(1, .2, .16, .3, .22); c.set_source(g); c.paint()
    for e in range(2):      # the edge of an airmail letter
        for i in range(-2, 34): x = i * 64; y = 0 if e == 0 else H - 30; poly(c, [(x, y), (x + 40, y), (x + 24, y + 30), (x - 16, y + 30)]); fillc(c, ('E8503E', '3F6FC0')[i % 2])
    for i in range(18): y = i * 64; [(poly(c, [(x, y), (x + 30, y + 14), (x + 30, y + 50), (x, y + 36)]), fillc(c, ('E8503E', '3F6FC0')[i % 2])) for x in (0, W - 30)]
    k = popk(u + .02, .22, 1.3); rot = -.03 + .05 * (1 - min(1, k)); rows = to.split('|'); [(_hand(c, q, 150, 830 - 118 * (len(rows) - 1 - i), INKW, min(1, u / .3), 104), line(c, [(150, 862 - 118 * (len(rows) - 1 - i)), (150 + hw(q, 104), 862 - 118 * (len(rows) - 1 - i))], 6, INKW, .35)) for i, q in enumerate(rows)]
    with Cam(c, max(.02, 1.10 * k), 1270, 520): stamp12(c, 1270, 520, 1.06, n, t, rot, 'MORNING' if n == 8 else None); teeth12(c, 1270, 520, 1.06, mix(rgb(col), (1, 1, 1), .12), rot)
    if u > .42: q = 1 + .5 * (1 - out_cubic((u - .42) / .09)); postmark12(c, 760, 380, 1.32 * q, .84 * clamp((u - .42) / .05), -.16)
    fade_in(c, u, .10, (1, 1, 1))
from pagekit import _hand
# ---------------- the beach, toward the sea ----------------
def outbeam12(c, t, hz, a=.5, th=None, x0=960):
    """The beam of the lighthouse behind us, out over the sea."""
    th = th12(t) if th is None else th; dx, dz = math.cos(th), -math.sin(th)      # it points away from us when dz > 0
    if dz < .06: return
    xh = x0 + 760 * dx / max(.16, dz); q = a * min(1, dz * 2.2); g = cairo.LinearGradient(0, -80, 0, hz + 260); [g.add_color_stop_rgba(p, 1, .95, .76, v * q * .42) for p, v in ((0, .75), (.62, .42), (1, 0))]
    for m in (1.25, .85, .45): poly(c, [(x0 - 30 * m, -120), (x0 + 30 * m, -120), (xh + 190 * m, hz + 6), (xh - 190 * m, hz + 6)]); c.set_source(g); c.fill()
def seabeam12(c, t, hz, a=.5, th=None, x0=960):
    """The same light on the water: a bright patch that runs along under the beam. Draw it after the sea."""
    th = th12(t) if th is None else th; dx, dz = math.cos(th), -math.sin(th)
    if dz < .06: return
    xh = x0 + 760 * dx / max(.16, dz); q = a * min(1, dz * 2.2); soft(c, xh, hz + 26, 560, 40, rgb('FFF3C6'), .75 * q); soft(c, lerp(xh, x0, .10), hz + 120, 470, 120, rgb('FFF0C0'), .42 * q); soft(c, lerp(xh, x0, .24), hz + 270, 420, 190, rgb('FFF0C0'), .20 * q); R = random.Random(12)
    for i in range(34): y = hz + 10 + 330 * R.random() ** 1.7; v = (y - hz) / 340; x = lerp(xh, x0, .25 * v) + R.uniform(-1, 1) * (330 + 90 * v); w = (18 + 70 * v) * R.uniform(.6, 1.3); line(c, [(x - w, y), (x + w, y)], 2.5 + 4 * v, (1, .97, .82), q * R.uniform(.25, .8) * (.5 + .5 * math.sin(t * 5 + i * 2)) * (1 - .5 * v))
def sand12(c, t, tod, y0=690, amp=20.0, x0=-200, x1=2120, bottom=1300, seed=1, wet=70, run=1.0, footline=True):
    """Sand from the foam line down to us. Returns fn(x): where the edge of the water is now."""
    P = OC[tod]; e = lambda x: y0 + amp * run * math.sin(t * 1.05 + x / 900) + 15 * math.sin(x / 210 + .4 * math.sin(t * .6)) + 6 * math.sin(x / 74 + t * .5); X = range(int(x0), int(x1) + 40, 40); s0, s1 = rgb(P['sand'][0]), rgb(P['sand'][1])
    poly(c, [(x0, bottom)] + [(x, e(x)) for x in X] + [(x1, bottom)]); g = cairo.LinearGradient(0, y0 - 30, 0, y0 + 420); g.add_color_stop_rgb(0, *mix(s1, rgb(P['sea'][2]), .30)); g.add_color_stop_rgb(.12, *mix(s1, rgb(P['sea'][2]), .12)); g.add_color_stop_rgb(.26, *s0); g.add_color_stop_rgb(1, *mix(s0, s1, .55)); c.set_source(g); c.fill(); R = random.Random(seed)
    for i in range(150): x, y = R.uniform(x0, x1), y0 + wet + R.random() ** .8 * (bottom - y0 - wet); disc(c, x, y, R.uniform(1.5, 5) * (.6 + (y - y0) / 500)); fillc(c, s1, .5)
    [curve(c, f'M{x} {y} C{x + 60} {y - 12} {x + 130} {y - 12} {x + 190} {y}', 5, P['sand'][1], .55, 1.0) for x, y in ((R.uniform(x0, x1), y0 + 130 + R.random() * 300) for _ in range(9))]
    A = [(x, e(x) - 2) for x in X]; line(c, A, 20, (1, 1, 1), .85 if AMB[0] > .5 or P['k'] > .5 else .40); line(c, [(x, y - 26 - 8 * math.sin(x / 90 + t)) for x, y in A], 7, (1, 1, 1), .40 if P['k'] > .5 else .18); [(disc(c, R.uniform(x0, x1), 0, 0), None) for _ in ()]
    for i in range(46): x = R.uniform(x0, x1); disc(c, x, e(x) + R.uniform(-10, 8), R.uniform(3, 11)); fillc(c, (1, 1, 1), .75 if P['k'] > .5 else .35)
    return e
def sea_side(c, t, tod, cam=(960, 540, 1.0), front=None, beam=0.0, y0=690, hz=430, clouds=5, seed=1, amp=.40, palm=True, th=None, far=None, run=1.0, storm=0.0, mid=None):
    """We stand on the beach and look out over the sea. front(c, e): people and things on the sand; e(x) is the edge of the water."""
    with Look(c, *cam, box=(-180, -80, 2100, 1160)):
        c.save(); sky12(c, tod, hz, t, clouds, seed); (far(c) if far else None); w = Sea12(tod, hz, amp=amp, rows=7, x0=-300, x1=2300, bottom=760, sharp=.8 * storm, foam=.7 * storm); w.draw(c, t, ins=((4, mid),) if mid else ()); (outbeam12(c, t, hz, .55 * beam, th) if beam > .02 else None); e = sand12(c, t, tod, y0, run=run)
        with light12(tod):
            _leaf[0] = OC[tod]['leaf']
            if palm: palm12(c, 1890, 960, 900, .20, 4, t, 1 + 2 * storm, face=-1)
            if front: front(c, e)
        c.restore()
from islekit import _leaf
# ---------------- the beach, toward the lighthouse ----------------
def shore12(c, t, tod, cam=(960, 540, 1.0), front=None, on=0.0, th=None, win=0.0, hz=520, clouds=4, seed=3, s=1.45, ix=820, iy=640, wind=1.0, beam=True, a=.5, tower_him=None, sign=True, water=True, house=True, door=0.0, flash=1.0):
    """We stand in the shallow water and look at the island: palms, the house, the tower. front(c): people on the sand at about y 900. Returns where the lamp is (in the pixels of the world)."""
    r = [None]
    with Look(c, *cam, box=(-300, -700, 2220, 1180)):
        c.save(); c.translate(0, 0); vgrad(c, [(0, OC[tod]['sky'][0]), (1, OC[tod]['sky'][0])], -400, 0, 2600, 2400) if False else None; c.rectangle(-400, -500, 2800, 520); fillc(c, OC[tod]['sky'][0]); sky12(c, tod, hz, t, clouds, seed); c.rectangle(-400, -760, 2800, 764); fillc(c, OC[tod]['sky'][0]); R0 = random.Random(6); [(disc(c, R0.uniform(-300, 2200), R0.uniform(-700, 0), R0.uniform(1.4, 3.6)), fillc(c, (1, 1, 1), R0.uniform(.25, .8))) for _ in range(90) if OC[tod]['st'] > .3]; Sea12(tod, hz, x0=-400, x1=2400, bottom=760, rows=6).draw(c, t); r[0] = isle12(c, ix, iy, s, t, tod, on, th, win, wind, sign=sign, beam=beam, a=a, tower_him=tower_him, house=house, flash=flash, door=door)
        P = OC[tod]; s0, s1 = rgb(P['sand'][0]), rgb(P['sand'][1]); sv(c, 'M-400 668 C-100 636 300 622 960 622 C1500 622 1900 634 2300 664 L2300 1400 L-400 1400 Z'); g = cairo.LinearGradient(0, 620, 0, 1060); g.add_color_stop_rgb(0, *s0); g.add_color_stop_rgb(1, *mix(s0, s1, .8)); c.set_source(g); c.fill(); R = random.Random(8); [(disc(c, R.uniform(-300, 2200), R.uniform(650, 1160), R.uniform(2, 6)), fillc(c, s1, .5)) for _ in range(130)]; [curve(c, f'M{x} {y} C{x + 60} {y - 14} {x + 140} {y - 14} {x + 210} {y}', 5, P['sand'][1], .6, 1.0) for x, y in ((R.uniform(-300, 2100), R.uniform(690, 1040)) for _ in range(10))]
        with light12(tod):
            if front: front(c)
        if water: e = [(x, 1078 + 14 * math.sin(t * 1.1 + x / 700) + 8 * math.sin(x / 150)) for x in range(-400, 2341, 40)]; poly(c, [(-400, 1500)] + e + [(2340, 1500)]); fillc(c, rgb(P['sea'][1]), .9); line(c, e, 16, (1, 1, 1), .8 if P['k'] > .5 else .35)
        c.restore()
    return r[0]
# ---------------- one page as big as the picture ----------------
DESK = {'day': ('C99A66', 'A87848'), 'eve': ('8E5A4E', '5E3A48'), 'night': ('4E3A52', '2A2140'), 'sand': ('F6DCA6', 'E2B97E'), 'gray': ('9A98A2', '6E6E80'), 'dark': ('141430', '080818'), 'rock': ('4E5272', '2C2F4C')}
def desk12(c, kind='day'):
    a, b = DESK[kind]; g = cairo.RadialGradient(960, 480, 100, 960, 560, 1250); g.add_color_stop_rgb(0, *rgb(a)); g.add_color_stop_rgb(1, *rgb(b)); c.set_source(g); c.paint()
    if kind in ('day', 'eve', 'night', 'gray'): R = random.Random(6); [line(c, [(-20, y), (500, y + R.uniform(-8, 8)), (1300, y + R.uniform(-8, 8)), (1960, y)], 5, rgb(b), .55) for y in range(40, H, 118)]
    elif kind == 'sand': R = random.Random(6); [(disc(c, R.uniform(0, W), R.uniform(0, H), R.uniform(2, 6)), fillc(c, rgb('C99A5E'), .5)) for _ in range(260)]
def letter12(c, key, kind='day', z=1.0, x=960, y=500, rot=0.0, hands=True, **k):
    """A sheet on a table (or on the sand), his mittens at its edges."""
    desk12(c, kind); page12(c, key, x, y, z, rot, **k)
    if hands: [mitten12(c, x + s * (PW / 2 * z - 10), y + PH / 2 * z - 60, 150, -s * .55, thumb=-s) for s in (-1, 1)]
def hot12(line_, words, t):
    """Lets the words of a letter glow while line_ reads them out: words are their numbers on the page, in the order in which they are said."""
    T = [(w[1], w[2]) for w in L[line_].words]; assert len(T) == len(words), (line_, len(T), words); m = dict(zip(words, T)); return lambda i: (ease((t - m[i][0] + .04) / .10) * (1 - .72 * ease((t - m[i][1] - .05) / .35))) if i in m else 0.0
def kept12(key): seg, ws = layout12(key); return [i for i, w in enumerate(ws) if seg[w[4]][4]]
# ---------------- without his cap, wind and rain, the gallery ----------------
import rig
class nohat12:
    """with nohat12(): everybody who is drawn by rig.head has no cap on."""
    def __enter__(s): s.k = rig.cap; rig.cap = lambda *a, **k: None
    def __exit__(s, *e): rig.cap = s.k
def cap12(c, x, y, r, rot=0.0, face=True, facing=1):
    """Only his cap, as it sits on a head of radius r at (x, y)."""
    with At(c, x, y, 1, rot, facing): rig.cap(c, r, r * .115, face)
def rain12(c, t, a=.5, n=130, slant=-.34, seed=3, y1=1100):
    R = random.Random(seed)
    for i in range(n): v = (t * R.uniform(1.6, 2.3) + R.random()) % 1; x = R.uniform(-60, W + 460); y = -80 + (y1 + 80) * v; k = R.uniform(.6, 1.2); line(c, [(x + slant * y, y), (x + slant * (y + 62 * k), y + 62 * k)], 2.5 + 2 * k, (.80, .90, 1), a * R.uniform(.4, 1))
def wind12(c, t, a=.6, n=7, seed=5, face=-1):
    R = random.Random(seed)
    for i in range(n): v = (t * R.uniform(.9, 1.5) + R.random()) % 1; x = lerp(W + 400, -500, v) if face < 0 else lerp(-500, W + 400, v); y = R.uniform(140, 860); L_ = R.uniform(180, 420); curve(c, f'M{x} {y} C{x + L_ * .35} {y - 26} {x + L_ * .65} {y + 26} {x + L_} {y}', 6, (1, 1, 1), a * math.sin(math.pi * v))
def bolt12(c, x, y, s, u, seed=1):
    """A flash of lightning that comes down from (x, y); u: seconds since it struck."""
    if u < 0 or u > .34: return
    R = random.Random(seed); P = [(x, y)]; [P.append((P[-1][0] + R.uniform(-.13, .13) * s, P[-1][1] + s / 7)) for _ in range(7)]; a = 1 if u < .22 else 1 - (u - .22) / .12
    for w, col in ((26, rgb('9DB4FF')), (11, (1, 1, 1))): line(c, P, w, col, a); line(c, [P[3], (P[3][0] + .16 * s, P[3][1] + .13 * s), (P[3][0] + .13 * s, P[3][1] + .27 * s)], w * .6, col, a)
def gallery12(c, t, tod='night12', cam=(960, 540, 1.0), on=1.0, th=None, actors=None, front=None, storm=0.0, hz=520, far=None):
    """High up, on the balcony around the lamp. The lamp is on the left, the sea is far below; people stand on y 742."""
    th = th12(t) if th is None else th
    with Look(c, *cam, box=(-160, -80, 2080, 1160)):
        c.save(); c.rectangle(-200, -120, 2320, 1340); c.clip(); sky12(c, tod, hz, t, 5 if not storm else 0, 7); [cloudbank(c, -100 + 330 * i + 26 * math.sin(t * .5 + i), 150 + 50 * (i % 2), 420, 190, rgb('1A2438'), .92, i) for i in range(8) if storm]; w = Sea12(tod, hz, x0=-300, x1=2300, bottom=1180, **(dict(amp=.9, sharp=.9, foam=.8) if storm else {})); w.draw(c, t); (far(c) if far else None); c.restore()
        if on > .02: beam12(c, 420, 300, th, 2600, .55 * on, .12, flash=.6)
        with light12(tod, k=lerp(OC[tod]['k'], .86, on)):
            rr(c, 90, 742, 1330, 66, 12); fs(c, '6A749A', 11); [poly(c, [(180 + 230 * i, 808), (250 + 230 * i, 808), (180 + 230 * i, 880)]) or fs(c, '4A5276', 8) for i in range(5)]; c.rectangle(170, 808, 520, 400); fs(c, CREAM, 11); c.rectangle(560, 813, 124, 400); fl8(c, 'C9CBE0')
            rr(c, 160, -30, 520, 772, 18); fill_stroke(c, mix(Q('2B3A5E'), rgb('FFF1C0'), .85 * on), 13, inkk())
            c.save(); rr(c, 166, -24, 508, 760, 14); c.clip(); lens12(c, 420, 330, 620, t, on, th, lw=.014); c.restore(); [(line(c, [(q, -30), (q, 742)], 26, inkk()), line(c, [(q, -30), (q, 742)], 12, Q('35406E'))) for q in (160, 330, 510, 680)]; c.rectangle(140, 610, 560, 132); fs(c, '35406E', 11); c.rectangle(120, -90, 600, 74); fs(c, ROOF, 12)
            if actors: actors(c)
            [(line(c, [(x, 742), (x, 560)], 20, inkk()), line(c, [(x, 742), (x, 560)], 8, Q('4A5276'))) for x in range(770, 1420, 128)]; [(line(c, [(690, y), (1412, y)], 24, inkk()), line(c, [(690, y), (1412, y)], 11, Q('4A5276'))) for y in (560, 650)]
            if front: front(c)
# ---------------- small poses ----------------
def him12(c, x, y, s, t=0.0, vest=False, glow_=0.0, **k):
    if glow_ > .01: glow(c, x, y - s * .80, s * .9, rgb('DDE4FF'), .45 * glow_)
    k.setdefault('pack', False); return v12(c, x, y, s, **k) if vest else hero(c, x, y, s, halo=False, **k)
def row_of_crabs(c, t, x0, x1, y, s, n=19, look=(.3, 0), face=1, walk=0.0, mood='calm', start=0, hide=0.0, blinks=True): [crab12(c, lerp(x0, x1, i / max(1, n - 1)), y + 8 * math.sin(i * 2.7), s, t + i * .37, i + start, face, look, walk, blink=bl(t, i * .61) if blinks else 0, mood=mood, hide=hide) for i in range(n)]
if __name__ == '__main__':
    def draw(c, t):
        i = int(t); u = 1.7
        if i < 8: card12(c, 1.2, u, i + 1)
        elif i == 8: sea_side(c, u, 'morn12', front=lambda c, e: (bottle12(c, 800, 800, 260, 1.35), crab12(c, 1100, 860, 150, u, 2, -1))); hud12(c, CS[2] + 1)
        elif i == 9: sea_side(c, 4.2, 'night12', beam=1.0)
        elif i == 10: shore12(c, u, 'noon12', front=lambda c: him12(c, 700, 960, 420, u))
        elif i == 11: shore12(c, u, 'night12', on=1, win=1, front=lambda c: him12(c, 700, 960, 420, u, vest=True)); hud12(c, CS[1] + 40)
        elif i == 12: letter12(c, 'w1', 'day', rub=1.0)
        elif i == 13: shore12(c, u, 'dusk12', cam=(1100, 200, .9), on=1, front=lambda c: None)
    stills(draw, range(14), sys.argv[1], 4, .32)
