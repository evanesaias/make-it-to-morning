"""Long 12, shots of night five: the light from the side."""
from L12_set import *
from L12_a import writing12
from L12_b import sitting12
from pagekit import _hand, hw
FACTS = []; NOHUD = {'e_curt'}
class onsheet12:
    """with onsheet12(c, x, y, z, rot): one draws in the pixels of the sheet that lies there."""
    def __init__(s, c, x, y, z, rot=0.0): s.c, s.q = c, (x, y, z, rot)
    def __enter__(s): x, y, z, rot = s.q; c = s.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(z, z); c.translate(-PW / 2, -PH / 2)
    def __exit__(s, *e): s.c.restore()
def groove12(c, key, i, a=1.0, warm=.5):
    """Word i of a letter as a dent in the paper that the light has found. In the pixels of the sheet."""
    if a < .02: return
    x0, x1, y, w, k, g = layout12(key)[1][i]
    if warm > .02: glow(c, (x0 + x1) / 2, y - 24, (x1 - x0) * .55 + 70, rgb('FFE7A0'), .55 * warm * a)
    for dx, dy, col, q in ((3.6, 3.2, (.24, .18, .30), .85), (-2.6, -2.4, (1, 1, .96), .95), (0, 0, (.60, .53, .52), 1.0)): _hand(c, w, x0 + dx, y + dy, col, q * a)
def strip12(t, w=330):
    """The stripe of light on a sheet right now: (middle, half width, strength) or None."""
    s = sweep12(t); return (lerp(0, PW, s[0]), w, s[1]) if s else None
def found12(c, key, idx, t, T0, warm=.5):
    """The words idx stay readable once the stripe that starts at T0 has gone over them."""
    for i in idx: x0, x1, *_ = layout12(key)[1][i]; tc = T0 + SWD * ((x0 + x1) / 2 / PW + .12) / 1.24; groove12(c, key, i, ease((t - tc + .05) / .14), warm)
# ================ the morning ================
def n5_card(c, t, u, d): card12(c, u, t, 5)
def e_night(c, t, u, d):
    k = ease(u / d)
    def front(c):
        [frond12(c, x, y, 190, a, seed=i) for i, (x, y, a) in enumerate(((330, 820, .4), (700, 900, -.5), (1350, 850, 1.1), (1620, 930, .2), (1120, 1000, -.2)))]; him12(c, 960, 965, 560, t, mood='tired', look=(.1, .2), lean=.05 * math.sin(t * 1.4), hands=((-.14, .20), (.14, .20)), blink=1 if .9 < u < 1.05 else 0)
        crab12(c, 960 + 6 * math.sin(t * 1.4), 548 - 6, 130, t, 3, 1, (.2, .5), blink=bl(t, .8)); crab12(c, 1450, 975, 180, t, 6, -1, (-.7, -.3), blink=bl(t, 1.7)); crab12(c, 420, 985, 170, t, 0, 1, (.7, -.3), blink=bl(t, .4))
    shore12(c, t, 'morn12', (lerp(980, 960, k), lerp(585, 610, k), lerp(1.04, 1.12, k)), win=0, beam=False, front=front, seed=9, s=1.45, wind=.4)
def e_bottle(c, t, u, d):
    k = ease(u / d)
    def front(c, e): x = 960; oval(c, x + 40, 902, 190, 24); fillc(c, (.5, .34, .2), .25); [line(c, [(x + 250 * math.cos(a), 640 + 330 * math.sin(a) * .9), (x + (300 + 24 * math.sin(t * 5 + a)) * math.cos(a), 640 + (390 + 24 * math.sin(t * 5 + a)) * math.sin(a) * .9)], 13, (1, 1, .85), .9) for a in (math.pi + i * math.pi / 8 for i in range(1, 8))]; bottle12(c, x, 660, 480, .02 * math.sin(t * 2)); crab12(c, 1380, 910, 220, t, 9, -1, (-.8, -.5), blink=bl(t, 1.1))
    sea_side(c, t, 'morn12', (960, 600, lerp(1.04, 1.16, k)), front=front, y0=700, palm=False, seed=8)
def e_ans(c, t, u, d): k = u / d; letter12(c, 'w4', 'sand', lerp(1.06, 1.14, k), 960, 515, .012, rub=1.0, hot=hot12('g4', kept12('w4'), t))
def e_moon(c, t, u, d):
    sky12(c, 'morn12', 660, t, 4, 7); Sea12('morn12', 660).draw(c, t); q = t > A('e2', 5) - .1; glow(c, 960, 520, 760, rgb('FFF8DC'), .55 if q else .2); bust(c, 960, 530, 240, t, mood='tired' if not q else 'calm', look=(0, .2) if not q else (-.4, -.3), pack=False, hands=((-1.55, 1.25), (1.55, 1.25)) if q else ((-1.0, 3.0), (1.0, 3.0)), bends=(-1, 1) if q else (1, -1), blink=bl(t))
def e_curt(c, t, u, d):
    a = A('e2', 9) - .15; order = (5, 0, 8, 3, 10, 1, 6, 11, 2, 7, 4, 9); n = lambda i: ease((t - a - .115 * order.index(i)) / .16)
    curtains12(c, t, n, him=lambda c: (glow(c, 1050, 690, 520, rgb('E6EAFF'), .55), him12(c, 1050, 1012, 400, t, mood='happy' if t < a + .5 else 'sad', look=(-.4 + .3 * math.sin(t * 2), -.5), hands=((-.16, .17), (.22, -.24 + .03 * math.sin(t * 12))) if t < a + .35 else ((-.15, .19), (.15, .19)))))
def e_ships(c, t, u, d):
    sky12(c, 'dusk12', 470, t, 5, 9); w = Sea12('dusk12', 470, amp=.6); th = th12(t, 4.6); outbeam12(c, t, 470, .7, th, 960); w.draw(c, t, ins=((1, lambda c: ship12(c, 1500, 492, 200, t, -1)), (2, lambda c: ship12(c, 470, 534, 330, t, 1, col='6E2F4A')), (3, lambda c: seabeam12(c, t, 470, .5, th, 960)), (5, lambda c: ship12(c, lerp(1240, 1180, u / d), 668, 640, t, -1, col='2F5A4E')))); vignette(c, .3)
def e_sign(c, t, u, d):
    k = ease(clamp((t - A('e3', 10) + .12) / .22)); c.set_source_rgb(*rgb('35406E')); c.paint(); [line(c, [(0, y), (W, y)], 6, rgb('28325A')) for y in range(60, H, 190)]; z = lerp(620, 1050, k); sign36(c, 960, lerp(560, 640, k) - 20 + (6 * math.sin(t * 70) * math.exp(-(t - A('e3', 10)) * 8) if k > .9 else 0), z, .02)
def e_cant(c, t, u, d):
    q = ease((t - S0('e3') - 3.45) / .5) * (1 - ease((t - A('e3', 17)) / .4))
    lamp12(c, t, 'dusk12', (1340, 600, lerp(1.10, 1.22, ease(u / d))), actors=lambda c: (him12(c, 1180, 1100, 640, t, mood='sad', look=(.9, -.2) if q > .4 else (.2, .7), hands=((-.13, .12), (lerp(.14, .37, q), lerp(.14, -.13, q))), blink=bl(t, .6)), paperon12(c, 'w4', 1075, 890, 120, -.5)))
# ================ the evening: every time the lamp goes around ================
def e_table(c, t, u, d):
    a = A('e4', 10) - .1; n = int(clamp((t - a) / 1.25) * 4 + .999) if t > a else 0
    def act(c):
        for i, key in enumerate(('w1', 'w2', 'w3', 'w4')[:n]): k = out_cubic((t - a - .31 * i) / .22); x = 900 + (-330, -110, 112, 330)[i]; paperon12(c, key, x, lerp(560, 700, k) + (12, -14, 14, -8)[i], 226 * lerp(1.3, 1, k), (-.06, .03, -.02, .05)[i] + .4 * (1 - k))
    watch12(c, t, (930, 600, lerp(1.06, 1.14, u / d)), letters=(), amb=.60, actors=act, back=lambda c: him12(c, 900, 905, 540, t, mood='sad', look=(.1, .75), tilt=.10 + .02 * math.sin(t * 1.1), hands=((-.17, .06), (.10, -.03)), blink=bl(t, .2))); vignette(c, .35)
def e_lamp(c, t, u, d): lamp12(c, t, 'night12', (lerp(960, 930, u / d), 600, lerp(1.12, 1.22, u / d)), th=th12(t, .4)); vignette(c, .3)
def e_stairs(c, t, u, d):
    s = sweep12(t); watch12(c, t, (lerp(1080, 960, ease(u / d)), lerp(470, 590, ease(u / d)), lerp(1.12, 1.04, ease(u / d))), sw=s, amb=.40, back=lambda c: him12(c, 900, 905, 540, t, mood='calm' if t < S1('e4') + .75 else 'shock', look=(.8, -.7) if t < S1('e4') + .2 else (lerp(.8, -.8, clamp((t - SWEEPS[0]) / 1.0)) * -1, .7), hands=((-.18, .10), (.18, .10)), blink=bl(t, .2))); vignette(c, .3)
def e_else(c, t, u, d):
    k = u / d; z = lerp(1.06, 1.16, k); st = strip12(t); letter12(c, 'w1', 'dark', z, 960, 520, -.01, rub=1.0, dark=.52, strip=st, hands=True); vignette(c, .55)
# ---------------- a cut through the paper ----------------
def press12(c, t, cam=(960, 540, 1.0), pen=0.0, groove=0.0, ink=0.0, water=None, side=0.0, lab=0.0):
    """A cut through the paper, very big. pen: 0 up in the air, 1 it presses; groove, ink: 0..1; water: 0..1 a wave runs over it from left to right; side: light comes in from the left, low."""
    with Look(c, *cam, box=(-200, -200, 2120, 1280)):
        vgrad(c, [(0, '27305A'), (1, '3A4478')], -200, 700, 2400, 900) if False else (c.rectangle(-300, -300, 2600, 1800), fillc(c, mix(rgb('2C3766'), rgb('1A2040'), side)))
        gx, gd, gw = 960, 250 * groove, 190; top = 600
        P = [(-260, top)] + [(gx + q, top + gd * math.exp(-(q / (gw * .52)) ** 2) * 1.0) for q in range(-420, 421, 14)] + [(2180, top)]
        if side > .02:      # low light, it cannot get down into the groove
            c.save(); c.set_operator(cairo.OPERATOR_SCREEN); g = cairo.LinearGradient(-200, 0, 1900, 0); g.add_color_stop_rgba(0, 1, .90, .60, .75 * side); g.add_color_stop_rgba(1, 1, .90, .60, .12 * side); poly(c, [(-300, 330), (2200, 560), (2200, top), (-300, top)]); c.set_source(g); c.fill(); c.restore(); [line(c, [(-200 + 2300 * ((t * .35 + i / 7) % 1), 400 + 26 * i + 60 * ((t * .35 + i / 7) % 1)), (-200 + 2300 * ((t * .35 + i / 7) % 1) + 170, 404 + 26 * i + 60 * ((t * .35 + i / 7) % 1))], 7, (1, .96, .75), .5 * side) for i in range(7)]
        poly(c, [(-260, 1500)] + P + [(2180, 1500)]); fs(c, mix(PAPR, rgb('FFE9B0'), .5 * side), 14); c.save(); poly(c, [(-260, 1500)] + P + [(2180, 1500)]); c.clip(); R = random.Random(5); [curve(c, f'M{x} {y} C{x + 40} {y - 20} {x + 90} {y + 24} {x + 140} {y}', 5, rgb('CDBF9E'), .8) for x, y in ((R.uniform(-200, 2000), R.uniform(660, 1200)) for _ in range(80))]
        if ink > .02:
            Q_ = [(gx + q, top + gd * math.exp(-(q / (gw * .52)) ** 2) - 6) for q in range(-170, 171, 14)]; line(c, Q_, 62 * min(1, ink * 1.4), INKW, ink)
        if side > .02:      # the shadow in it
            Q_ = [(gx + q, top + gd * math.exp(-(q / (gw * .52)) ** 2)) for q in range(-186, 60, 14)]; line(c, Q_, 60, rgb('2A2348'), .82 * side); Q2 = [(gx + q, top + gd * math.exp(-(q / (gw * .52)) ** 2)) for q in range(70, 200, 14)]; line(c, Q2, 34, (1, 1, .90), .95 * side)
        c.restore(); line(c, P, 14, INK)
        if water is not None and 0 < water < 1:
            x = lerp(-900, 2700, water); W_ = [(x - 760 + 40 * i, top - 14 - 150 * math.sin(math.pi * i / 38) ** .8 - 10 * math.sin(i * .9 + t * 9)) for i in range(39)]; poly(c, W_ + [(x + 760, top + 270), (x - 760, top + 270)]) if False else None; c.save(); c.new_path(); c.move_to(*W_[0]); [c.line_to(*p) for p in W_]; [c.line_to(px, py) for px, py in [(px, py) for px, py in reversed([(q0, top + gd * math.exp(-((q0 - gx) / (gw * .52)) ** 2) * ease(min(q0 - x + 760, x + 760 - q0) / 230)) for q0 in np.arange(x - 760, x + 761, 20)])]]; c.close_path(); g = cairo.LinearGradient(x - 760, 0, x + 760, 0); g.add_color_stop_rgba(0, *mix(rgb('4FC3E8'), INKW, .55 * min(1, water * 1.6)), .80); g.add_color_stop_rgba(1, *rgb('7FE0F4'), .86); c.set_source(g); c.fill(); line(c, W_, 11, (1, 1, 1), .95); c.restore()
        if pen > .001: y = top + gd + lerp(-420, 0, pen); poly(c, [(gx, y), (gx - 88, y - 150), (gx + 96, y - 150)]); fs(c, INKW, 13); poly(c, [(gx - 92, y - 146), (gx + 100, y - 146), (gx + 176, y - 380), (gx - 156, y - 380)]); fs(c, 'E9EDF6', 13); rr(c, gx - 210, y - 1300, 440, 930, 30); fs(c, 'FDFDFF', 14); rr(c, gx + 130, y - 1290, 90, 910, 24); fillc(c, rgb('D3DAEA')); c.save(); c.translate(gx - 20, y - 800); c.rotate(-math.pi / 2); text(c, 'WASHABLE', -120, 60, 170, INKW, track=6); c.restore()
        if lab > .02: line(c, [(1330, 860), (1090, 800)], 9, INK, min(1, lab)); label12(c, 'GROOVE', 1500, 880, 84, lab)
def e_press(c, t, u, d):
    a = A('e6', 4) - .08; p = ease((t - a + .35) / .35); lift = ease((t - A('e6', 5) + .15) / .45); w = (t - A('e6', 7) + .10) / 1.35; ink = clamp((t - a) / .25) * (1 - clamp((w - .38) / .24)); j = 5 * math.sin(t * 60) * math.exp(-max(0, t - a) * 7) if t > a else 0
    w2 = (t - A('e6', 13) + .10) / 1.35; z = ease((t - A('e6', 11)) / 1.4); press12(c, t, (lerp(960, 1010, z), lerp(560, 640, z) + j, lerp(.98, 1.05, clamp((t - S0('e6')) / 3)) + .17 * z), p * (1 - lift) if lift < 1 else 0, clamp((t - a) / .14), ink, w if w < 1 else w2, lab=popt(t, wd('e6', 'groove') - .1, .25))
def e_side(c, t, u, d):
    k = ease((t - A('e6', 20) + .25) / .5); press12(c, t, (960, lerp(600, 560, u / d), 1.06), 0, 1, 0, None, side=k)
    with At(c, 120, 455, 1, .10): rr(c, -190, -70, 210, 140, 26); fs(c, '4A5276', 11); sv(c, 'M20 -78 L96 -112 L96 112 L20 78 Z'); fs(c, '6A749A', 11); (oval(c, 96, 0, 20, 100), fillc(c, (1, 1, .85), k), glow(c, 100, 0, 260, rgb('FFF0B0'), .8 * k)) if k > .02 else None
    r = popt(t, A('e6', 26) - .1, .3)
    if r > .02:      # an eye that looks straight down on it
        with At(c, 960, 210, r): sv(c, 'M-210 0 C-110 -120 110 -120 210 0 C110 120 -110 120 -210 0 Z'); fs(c, 'FFFDF6', 13); disc(c, 0, 14, 66); fs(c, EMBER, 9); disc(c, 0, 26, 34); fillc(c, INK); disc(c, 18, 4, 12); fillc(c, (1, 1, 1))
        [line(c, [(960, 330 + 30 * i), (960, 346 + 30 * i)], 9, PAPER, .8) for i in range(8)]
    fact_tag(c, t, A('e6', 18), S0('e7') + 1, 'U.S. DEPT. OF JUSTICE', y=850)
# ---------------- whose letter it is ----------------
FINE1, TROUBLE1 = (4, 5), tuple(range(24, 30))
def e_fine(c, t, u, d):
    k = u / d; x, y, z, rot = 960, lerp(610, 470, ease((t - A('e7', 2) + .5) / .7)), lerp(1.12, 1.18, k), -.008; desk12(c, 'dark'); page12(c, 'w1', x, y, z, rot, rub=1.0, dark=.62, strip=strip12(t, 360))
    with onsheet12(c, x, y, z, rot): found12(c, 'w1', FINE1, t, SWEEPS[3], .9); found12(c, 'w1', TROUBLE1, t, SWEEPS[4], .7)
    vignette(c, .55)
def e_not(c, t, u, d):
    s = sweep12(t); k = s[1] if s else 0; vgrad(c, [(0, '10142C'), (1, '1A1E3E')]); [line(c, [(0, y), (W, y)], 5, rgb('0A0E20'), .8) for y in range(80, H, 130)]
    with light12('night12', k=lerp(.52, .92, k)): bust(c, 960, 500, 260, t, mood='shock', look=(-.1, .8), pack=False, hands=((-1.0, 2.3), (1.0, 2.3)))
    if s: x = lerp(-200, W + 200, s[0]); c.save(); c.set_operator(cairo.OPERATOR_SCREEN); g = cairo.LinearGradient(x - 380, 0, x + 380, 0); [g.add_color_stop_rgba(p, 1, .93, .68, v * k) for p, v in ((0, 0), (.4, .40), (.5, .52), (.6, .40), (1, 0))]; c.set_source(g); c.paint(); c.restore()
    c.save(); c.translate(960, 1010); c.scale(1, .42); page12(c, 'w1', 0, 0, .74, 0, rub=1.0, dark=.35 * (1 - k)); c.restore(); vignette(c, .55)
def e_all(c, t, u, d):
    desk12(c, 'dark'); s = sweep12(t); z = .515; T1 = SWEEPS[6]
    for i, key in enumerate(('w1', 'w2', 'w3', 'w4')):
        x, y, rot = (510, 1410)[i % 2], (292, 806)[i // 2], (-.015, .012, .010, -.012)[i]; st = None
        if s: sx = lerp(-60, W + 60, s[0]); st = ((sx - (x - PW * z / 2)) / z, 430, s[1])
        page12(c, key, x, y, z, rot, rub=1.0, dark=.58, strip=st)
        with onsheet12(c, x, y, z, rot):
            for j, (x0, x1, yy, w, k, g) in enumerate(layout12(key)[1]):
                if layout12(key)[0][k][4]: continue
                scx = x + ((x0 + x1) / 2 - PW / 2) * z; tc = T1 + SWD * ((scx + 60) / (W + 120) + .12) / 1.24; groove12(c, key, j, ease((t - tc + .05) / .14), .25)
    vignette(c, .45)
def e_tide(c, t, u, d):
    k = .02 + .98 * ease(u / (d * .93)); P = upto12(tidepath12(), k); x, y = P[-1]; map12(c, t, (lerp(1000, 960, u / d), 500, 1.24), tide=k, over=lambda c: bottle12(c, x, y - 36, 120, .5 + .25 * math.sin(t * 5))); vignette(c, .3)
def e_cork(c, t, u, d):
    vgrad(c, [(0, '2FB4C4'), (1, '0A4E78')]); R = random.Random(4); [(disc(c, R.uniform(0, W), H - (t * R.uniform(120, 260) + R.uniform(0, H)) % (H + 60), R.uniform(5, 18)), c.set_source_rgba(1, 1, 1, .5), c.set_line_width(4), c.stroke()) for _ in range(26)]
    bottle12(c, 900, 640, 860, .62 + .03 * math.sin(t * 2), fat=1.0)
    for i in range(6): v = (t * 1.6 + i / 6) % 1; a = .62 - math.pi / 2; x0, y0 = 1204, 226; x, y = x0 - 120 * v, y0 + 130 * v; sv(c, f'M{x} {y - 26} C{x + 17} {y} {x + 14} {y + 18} {x} {y + 18} C{x - 14} {y + 18} {x - 17} {y} {x} {y - 26} Z'); c.set_source_rgba(*rgb('CFF6FF'), 1 - .6 * v); c.fill()
    boom12(c, 'DRIP', 1500, 260, 130, u - .25, rgb('BDF4FF'), .08, 1.1); vignette(c, .35)
def e_wash(c, t, u, d):
    k = ease((t - A('e9', 21) + .3) / .8); q = ease((t - A('e9', 23) + .25) / .8); desk12(c, 'night'); page12(c, 'w5', 900, 900, 1.5, -.05, ink=lambda i: 0.0); _hand(c, "I'm fine!", 470, 838, INKW, 1 - .85 * q, 220); smear12(c, 470, 470 + hw("I'm fine!", 220), 838, q, 9, 1, 190)
    v = clamp((t - A('e9', 23) + .62) / .38); (sv(c, f'M{760} {lerp(520, 740, v * v) - 60} C{800} {lerp(520, 740, v * v)} {792} {lerp(520, 740, v * v) + 46} {760} {lerp(520, 740, v * v) + 46} C{728} {lerp(520, 740, v * v) + 46} {720} {lerp(520, 740, v * v)} {760} {lerp(520, 740, v * v) - 60} Z'), fs(c, '9CE4FF', 9)) if 0 < v < 1 else None
    pen12(c, lerp(260, 60, k), lerp(480, 330, k), lerp(1150, 1980, k), -.03); r = ease((t - A('e9', 23) + .08) / .25)
    if r > .01: x0 = lerp(260, 60, k) + .20 * lerp(1150, 1980, k); y = lerp(480, 330, k) + 70; curve(c, f'M{x0} {y} C{x0 + 300 * r} {y - 26} {x0 + 600 * r} {y - 22} {x0 + 900 * r} {y - 34}', 20, EMBER)
    vignette(c, .35)
def e_guy(c, t, u, d):
    m = 1.6 * clamp((t - A('e10', 3) - .05) / (d - (A('e10', 3) - S0('e10')) - .15)); inkpaper12(c, 1); inkisle12(c, 1240, 830, 600, t, beam=.5 + .5 * math.sin(t * 5)); neigh12(c, 430, 1000, 760, t, 'wave' if m < .5 else 'calm', 'happy' if m < .4 else 'calm', melt=m); label12(c, 'NEIGHBOR', 860, 250, 70, 1 - ease((m - .02) / .2), PAPER, rgb('3F6FC0')) if m < .25 else None
def e_you(c, t, u, d):
    k = popt(t, A('e10', 15) - .12, .3); inkpaper12(c, 1); inkisle12(c, 1330, 830, 420, t, beam=.4, house=False) if False else None; neigh12(c, 560, 1000, 770, t, 'calm', 'calm', melt=1.6, look=.7)
    if k > .02:
        with light12('night12', k=.96): him12(c, 1300, 1000 + 900 * (1 - min(1, k)), 760, t, mood='shock' if t < A('e10', 16) + .5 else 'sad', look=(-.8, 0), hands=((-.16, .19), (.16, .19)), facing=-1)
def rowstrip12(c, key, row, x, y, w, h, z=1.0, dx=0.0, rot=0.0, marks=None, **k):
    """A strip torn out of a letter: only row number `row`."""
    yy = [s for s in layout12(key)[0] if s[0] == row][0][5] - 24
    with At(c, x, y, 1, rot):
        c.save(); rr(c, -w / 2 + 6, -h / 2 + 10, w, h, 8); c.set_source_rgba(0, 0, .05, .35); c.fill(); rr(c, -w / 2, -h / 2, w, h, 8); c.clip(); page12(c, key, (PW / 2 - dx) * z - w / 2, (PH / 2 - yy) * z, z, 0, **k)
        if marks:
            with onsheet12(c, (PW / 2 - dx) * z - w / 2, (PH / 2 - yy) * z, z): marks(c)
        c.restore(); rr(c, -w / 2, -h / 2, w, h, 8); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
ROWF = {'w1': (1, 4, 5), 'w2': (3, 26, 27), 'w3': (1, 8, 9), 'w4': (2, 25, 26)}      # the row with "I'm fine!" and the numbers of its two words
def finewords12(key):
    ws = layout12(key)[1]; i = next(j for j in range(len(ws) - 1) if ws[j][3] == "I'm" and ws[j + 1][3] == 'fine!'); r = next(s[0] for s in layout12(key)[0] if abs(s[5] - ws[i][2]) < 2); return r, i, i + 1
STRIP12 = [A('e11', q) - .10 for q in (1, 2, 4, 5)]      # the four strips come while he says it; an empty table for two seconds was too long
def e_once(c, t, u, d, came=False):
    desk12(c, 'night'); label12(c, 'CAME BACK' if came else 'SENT', 960, 190, 84, 1, PAPER, rgb('E8404A') if came else rgb('3F6FC0'))
    for j, key in enumerate(('w1', 'w2', 'w3', 'w4')):
        k = 1 if came else popt(t, STRIP12[j], .22, 1.2)
        if k < .02: continue
        r, a, b = finewords12(key); ws = layout12(key)[1]; x0, x1, yy = ws[a][0], ws[b][1], ws[a][2]; y = 330 + 152 * j; dx = max(14, min(x0 - 560, PW - 1290 - 14))
        def marks(c, key=key, x0=x0, x1=x1, yy=yy, j=j):
            if came: q = popt(t, A('e11', 13) - .2 + .16 * j, .2); (_hand(c, '?', (x0 + x1) / 2 - 26, yy + 6, rgb('E8404A'), min(1, q), 130) if q > .05 else None)
            else: q = ease((t - A('e11', 9) + .05 - .07 * j) / .25); P = circ12((x0 + x1) / 2, yy - 24, (x1 - x0) / 2 + 18, 40, -2.2, -2.2 + 2 * math.pi * 1.06 * q, 56); (line(c, P, 9, EMBER) if q > .02 else None)
        rowstrip12(c, key, r, 960 + (-26, 22, -14, 18)[j] + (0 if came else 1900 * (1 - min(1, k)) * (1 if j % 2 else -1)), y, 1290, 132, 1.0, dx, (-.010, .008, .006, -.008)[j], marks, rub=1.0 if came else 0.0, print_a=0.0)
    n = 4 if not came else 0; q = popt(t, A('e11', 9) if not came else A('e11', 16) - .1, .22, 2.0); (text(c, str(n), 1770, 640, 260 * q, SUN if n else rgb('FF6A5A'), stroke=30 * q) if q > .03 else None); vignette(c, .3)
def e_never(c, t, u, d): e_once(c, t, u, d, True)
def e_need(c, t, u, d):
    q = ease((t - A('e12', 3) + .15) / .75); s = 250; desk12(c, 'dark'); k = ease(clamp((t - A('e12', 6)) / .9)); rr(c, 180, 96, 1560, 760, 20); c.set_source_rgb(*PAPR); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(11); c.stroke(); w1 = hw("I'm fine!", s); y1, y2 = 400, lerp(700, 580, k); a1 = 1 - ease((t - A('e12', 6)) / .6)
    if a1 > .02: c.push_group(); _hand(c, "I'm fine!", 960 - w1 / 2, y1, INKW, 1 - .9 * q, s); smear12(c, 960 - w1 / 2, 960 + w1 / 2, y1, q, 5, 1, 200); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a1)
    W3 = ('I', 'need', 'help.'); x = 960 - hw('I need help.', s) / 2; sp = hw(' ', s)
    for i, w in enumerate(W3): T = A('e12', 9 + i); h = ease((t - T + .05) / .14); glow(c, x + hw(w, s) / 2, y2 - 70, 260, SUN_L, .6 * h); _hand(c, w, x, y2, mix(rgb('9FB0E8'), INKW, h), 1, s); x += hw(w, s) + sp
    if q > .02 and q < 1: thumb = None
    vignette(c, .5)
def e_step(c, t, u, d):
    def front(c): sitting12(c, 1120, 985, 700, t, 1.0, hands=((-.20, .20), (.20, .08 + .004 * math.sin(t * 20)))); pad12(c, 1330, 850, 250, .10, pen=False); pen12(c, 1250 + 6 * math.sin(t * 20), 800, 170, -.9); crab12(c, 860, 960, 170, t, 0, 1, (.8, -.6), blink=bl(t, .8)); crab12(c, 700, 985, 150, t, 5, 1, (.8, -.6), blink=bl(t, 1.9))
    shore12(c, t, 'night12', (1080, lerp(640, 655, u / d), lerp(1.26, 1.34, u / d)), on=1, th=th12(t, 2.0), win=1, a=.6, front=front, door=0)
def e_short(c, t, u, d):
    a = A('e13', 13) - .1; q = clamp((t - a) / .75); w = layout12('w5')[1]; ink = lambda i: q; px, py = wordat12('w5', 0, q); z = lerp(1.10, 1.18, u / d); desk12(c, 'night'); page12(c, 'w5', 960, 500, z, 0, ink=ink); dn = ease((t - a - 1.15) / .5); x, y = onpage12(960, 500, z, 0, px, py); hand12(c, x + 80 * dn, y + 620 * dn, 190, t, wob=1 if 0 < q < 1 else 0); vignette(c, .45)
SHOTS_C = [(CS[5], n5_card), (S0('e1') - .10, e_night), (A('e1', 7) - .10, e_bottle), (S0('g4') - .12, e_ans), (S0('e2') - .12, e_moon), (A('e2', 8) - .10, e_curt), (S0('e3') - .12, e_ships), (A('e3', 6) - .10, e_sign), (A('e3', 11) - .10, e_cant), (S0('e4') - .12, e_table), (A('e4', 17) - .10, e_lamp), (A('e4', 24) - .10, e_stairs), (S0('e5') - .06, e_else), (S0('e6') - .12, e_press), (A('e6', 17) - .10, e_side), (S0('e7') - .40, e_fine), (S0('e8') - .12, e_not), (A('e8', 4) - .10, e_all), (S0('e9') - .12, e_tide), (A('e9', 11) - .10, e_cork), (A('e9', 14) - .10, e_wash), (S0('e10') - .12, e_guy), (A('e10', 15) - .14, e_you), (S0('e11') - .12, e_once), (A('e11', 11) - .10, e_never), (S0('e12') - .12, e_need), (S0('e13') - .12, e_step), (A('e13', 12) - .10, e_short)]
