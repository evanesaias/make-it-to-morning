"""Episode 37. An old car in a lake at night. It floats for a minute, and the minute runs in real time in the corner. Not the phone, not the door: belt, window (twelve turns), out. Halfway the radio says "Lights out, sweetheart", and it is not the radio. It is the only tape of his mom, who worked nights, and it takes three seconds to get it out. He doesn't have three seconds, so he leaves her singing. Somebody on the shore pulls him in on a red ribbon and hums the last four notes of a song that is on the bottom of the lake. In the morning a diver brings the tape up. A tape can wait a night down there. You can't. No twist, a real ending. (Whoever looks: the moon is in the window whenever she worked, and there is none over the lake.) Facts: facts_ep37.md
python3 ep37.py sheet 0.. | at out.jpg 1.2 3 | big out.jpg 1.2 | render out.mp4 a b | shots"""
import sys
from assets_sink import *
from assets_rail import foil17
from assets_sink import _room37
from follow import night_tag, follow_button

NIGHT = 37
PLAN = [('hook', .10, .28), ('title', .34, .42), ('no', .10, .28), ('belt', .10, .34), ('win', .10, 1.15), ('m1', .40, .35), ('tape', .10, .42), ('grab', .12, .85), ('out', .12, .70), ('dark', .14, .32), ('light', .12, .80), ('down', .14, 3.30), ('fin', .10, 2.35), ('sun', .15, .62), ('dry', .15, 2.55), ('m2', .60, .40), ('end', .10, 1.60)]
L, TOTAL = timeline('ep37', PLAN); TOTAL = round(TOTAL * 30) / 30; SAY['soft'] = SAY['narrator']; SAY['mom'] = rgb('FFB3D1'); CH = [ch for ch in caption_chunks(L) if ch['key'] != 'title']
hook, title, no, belt, win, m1, tape, grab, out, dark, light, down, fin, sun, dry, m2, end = [L[k] for k, _, _ in PLAN]
def cut_(key, at): ch = [q for q in CH if q['key'] == key][-1]; ch['t1'] = min(ch['t1'], at)
# ---- one minute, in real time: the red hand jumps to 1 on "now"; the car is gone at 60 ----
T0 = hook.at(15) + .04 - 1; G = lambda n: T0 + .5 * n; GONE = G(83)      # everything sits on this half second: the ticks, the song, the crank, the bubbles
def SEC(t): return max(0.0, t - T0) if t < dark.t0 else min(60.0, 60 - (GONE - t))
_tk = [(0, 0), (G(25), 0), (G(26), 1), (G(27), 2), (G(28), 3), (G(29), 4), (G(31), 5), (G(33), 6), (G(35), 7), (G(37), 8), (G(51), 8), (G(52), 9), (G(53), 10), (G(54), 11), (G(55), 12), (99, 12)]
def TURN(t): return float(np.interp(t, *zip(*_tk)))
DONE = [G(52), G(53), G(54), G(55)]; POPS = [G(89), G(90), G(92)]; EMPTY = G(93)      # the last three notes that come up, and a bubble with nothing in it
def LEV(t): return float(np.interp(t, (0, T0, win.t0, tape.t0, grab.t0, grab.t1, out.t1), (-.12, -.06, .03, .06, .10, .16, .24)))
def INN(t): return float(np.interp(t, (0, no.t0, win.t0, m1.t0, grab.t0, grab.t1, out.t1), (0, .02, .12, .22, .40, .62, .92)))
def SLOPE(t): return float(np.interp(t, (0, 8, 30, 36), (-.05, -.06, -.13, -.18))) + .022 * math.sin(t * 1.9)
M0, M1 = 23 * 60 + 41, 1440 + 7 * 60 + 5      # 11:41 PM, 7:05 AM
CLOCK = clock([(0, 1421), (down.t0 - .4, 1421.95), (GONE - .1, 1421.98), (GONE, 1422), (fin.t0 - .1, 1424), (fin.t1 + 1.0, 1426), (sun.t0 - .1001, 1432), (sun.t0 - .10, 1865), (sun.at(7) - .10, 1866), (sun.at(7) - .0999, 1470), (sun.at(19) - .11, 1858), (sun.at(19) - .10, 1868), (TOTAL, 1870)])
NIGHT2 = clock([(0, 1277), (TOTAL, 1279)])      # a week later, 9:17 PM
START = {}; _now = ['']
def on(l, i): return l.at(i) - START[_now[0]]
def here(x): return x - START[_now[0]]
def lm(t, a, b, k=1.0): return k * math.exp(-(t - a) * b) if t > a else 0
def quake(u, a=9, f=61): return a * math.sin(u * f), a * .7 * math.sin(u * f * .83 + 1)
def cam(c, z, x, y, dx=0, dy=0, rot=0): return Cam(c, z, x, y, dx, dy, rot)
def blink_(u, *ts): return 1.0 if any(a < u < a + .11 for a in ts) else 0.0
N37, K37, D37 = P37['night'], P37['black'], P37['dawn']
def inside(c, t, him, open_=None, spill=0.0, z=1.0, zx=540, zy=900, dx=0, dy=0, **k):
    """The car from the passenger's seat; everything that rises or turns follows the minute."""
    with cam(c, z, zx, zy, dx, dy, .010 * math.sin(t * 1.9 + .6)): tn = TURN(t); cab37(c, t, LEV(t), SLOPE(t), tn / 12 * .97 if open_ is None else open_, INN(t), tn, 1.0, 0, him, spill, **k)
def digit(c, s, x, y, u, size=150, col=SUN):
    """A number that pops up and goes."""
    if 0 < u < .75: k = out_back(u / .14, 2.2) * (1 - ramp(u, .52, .75) * .4); c.save(); c.translate(x, y - 46 * u); c.scale(max(.01, k), max(.01, k)); c.push_group(); text(c, s, 0, size * .34, size, col, stroke=size * .13); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(1 - ramp(u, .52, .75)); c.restore()

# ---------------- into the lake ----------------
def s_splash(c, t, u, d):
    """The first picture. The light on the other side is there before the car is."""
    e = math.exp(-u * 1.7); tilt = .13 + .36 * e * math.cos(u * 3.4); y = 902 + 74 * e * math.cos(u * 4.1 + .3)
    with cam(c, lerp(1.10, 1.0, ease(ramp(u, 0, .9))), 560, 920, *quake(u + .05, 17 * math.exp(-u * 4), 47)):
        lakebg37(c, t, N37, 760); spark37(c, 962, 752, .75, t); water37(c, t * 1.6, 946, N37, 16 + 20 * e, a=.9); splash(c, 830, 1000, u + .17, 1.45, 4, 9, rgb('DFFBFB'), 1.35, 1.35); splash(c, 90, 990, u - .16, .75, 7, 7, rgb('DFFBFB'), 1.0); x_, y_ = floatcar37(c, 480, y, 980, t, tilt, driver=dict(mood='shock', look=(1, .2)), cabin_=.55, shade=.04); beams37(c, x_, y_, .40 + tilt * .6, 760, .8); water37(c, t * 1.6, 1006, N37, 15 + 24 * e, a=.70)
        splash(c, 930, 1016, u + .13, .82, 12, 7, rgb('DFFBFB'), 1.1, 1.2); R = random.Random(3)
        for i in range(22): a = -math.pi / 2 + R.uniform(-.5, 1.0); v = R.uniform(700, 1400); q = u + .10; X, Y = 850 + math.cos(a) * v * q, 990 + math.sin(a) * v * q + 1500 * q * q; (c.new_path(), c.arc(X, Y, R.uniform(4, 11), 0, 7), fillc(c, 'E8FFFF', .9)) if Y < 1040 else None
    vignette(c, .40)
def s_float(c, t, u, d):
    """The lake is already at the window."""
    j = lm(u, 0, 4); inside(c, t, lambda c_: him37(c_, 400, 800 + 26 * j * math.sin(u * 20), 165, t, hand=(884, 1250), mood='shock' if u < .75 else 'scared', look=(1, .2) if u < .5 else (-.9, .5) if u < 1.35 else (.8, .7), blink=blink_(u, .62)), z=lerp(1.0, 1.06, u / d), dx=0, dy=20 * j * math.sin(u * 17)); vignette(c, .40)
def s_now(c, t, u, d):
    """The minute starts."""
    q = on(hook, 15) + .04; b = lm(u, q, 9)
    with cam(c, lerp(2.62, 2.80, u / d) + .10 * b, 540, 600, 0, 270): dash37(c, t, SEC(t), wet=0, on=1.0)
    soundword(c, 'TICK', 800, 560, 130, EMBER, u - q, 1.0, 40, -60, .10); vignette(c, .44)
def s_title(c, t, u, d):
    """How big a lake is."""
    with cam(c, lerp(1.16, 1.0, ease(u / d)), 560, 1200, 0, 0, .03 * math.sin(t * .8)): pond37(c, t)
    kd = ease(ramp(u, .02, .20)); c.rectangle(0, 0, W, 1000); lgrad(c, 0, 0, 0, 1000, ((0, (.01, .04, .10), .66 * kd), (.7, (.01, .04, .10), .42 * kd), (1, (.01, .04, .10), 0))); c.fill(); (title_words(c, u - .10, 640) if u > .10 else None); vignette(c, .36)

# ---------------- not this, not that ----------------
def s_phone(c, t, u, d):
    """Not now."""
    q = on(no, 2); f = max(0, u - q - .12); hx, hy = 700, 760
    def him(c_): him37(c_, 372, 806, 165, t, hand=(hx, hy + 60) if f <= 0 else (lerp(hx, 760, ease(f / .2)), lerp(hy + 60, 980, ease(f / .2))), mood='calm' if u < q - .1 else 'scared', look=(1, -.1) if f <= 0 else (.6, -1))
    inside(c, t, him, z=1.04, zx=560, zy=820); px, py = hx + 250 * f * 2, hy - 60 - 1500 * f + 2300 * f * f; phone(c, px, py, .30, .10 + 9 * f, lambda c_: (text(c_, '9', 0, 60, 330, INK), text(c_, 'CALLING', 0, 270, 92, rgb('6A7490')))); cross_(c, hx + 16, hy - 66, 100, u - q); vignette(c, .40)
def s_door(c, t, u, d):
    """Who is leaning on it."""
    q = on(no, 6); sh = [on(no, 5) - .30, on(no, 5) + .02, on(no, 8), on(no, 10)]; tug = sum(math.exp(-((u - a) / .07) ** 2) for a in sh); pu = sum(math.exp(-((u - a - .16) / .09) ** 2) for a in sh)
    with cam(c, lerp(1.0, 1.05, u / d), 560, 860, 6 * tug, 0): lean37(c, t, pu, lambda c_: head(c_, 214 + 26 * tug, 694, 150, mood='cross' if u < q + .9 else 'scared', look=(.9, .1) if u < q + .5 else (1, .5), tilt=.10 * tug, halo=False), ramp(u, q, q + 1.0), tug)
    cross_(c, 250, 1110, 104, u - on(no, 5)); vignette(c, .36)
def s_belt(c, t, u, d):
    q = on(belt, 2) + .02; k = ease(ramp(u, .16, q - .02)); a = ease(ramp(u, q + .10, q + .34))
    with cam(c, lerp(1.0, 1.05, u / d) + .02 * lm(u, q, 10), 620, 1000): belt37(c, t, (lerp(lerp(1040, 806, k), 960, a), lerp(lerp(1330, 1146, k), 1290, a)), u - q)
    vignette(c, .40)
def dots37(c, y, k, slope, x0=-40, x1=W + 40):
    """The water line, drawn on."""
    n = 26
    for i in range(int(n * k)): x = x0 + (x1 - x0) * i / n; line(c, [(x, y + slope * (x - W / 2)), (x + 24, y + slope * (x + 24 - W / 2))], 11, INK, .8); line(c, [(x, y + slope * (x - W / 2)), (x + 24, y + slope * (x + 24 - W / 2))], 6, rgb('BFF4F0'))
def s_window(c, t, u, d):
    """Above the line."""
    q = on(win, 2); q2 = on(win, 6); x, y, w, h = WIN37; k = ease(ramp(u, q - .02, q + .22)); b = lm(u, q, 5)
    def him(c_): him37(c_, 372, 808, 160, t, hand=(790, 1090), mood='cross', look=(-.9, -.1) if u < q2 else (-.6, .9), blink=blink_(u, q + .6))
    inside(c, t, him, open_=0); c.save(); c.translate(540, 900); c.rotate(.010 * math.sin(t * 1.9 + .6)); c.translate(-540, -900)
    if k > .01: [(rr(c, x - 8 * b, y - 8 * b, w + 16 * b, h + 16 * b, 112), c.set_source_rgba(*SUN, a_ * k), c.set_line_width(w_), c.stroke()) for w_, a_ in ((40, .28), (15, 1))]
    yl = y + h * (1 - LEV(t)); dots37(c, yl, ease(ramp(u, q2 - .12, q2 + .28)), SLOPE(t))
    for i in range(3): v = out_back(clamp((u - q2 - .06 - .09 * i) / .2), 1.6); z = 7 * math.sin(u * 7 + i); (c.save(), c.translate(210 + 330 * i, yl + 96 + z + SLOPE(t) * (210 + 330 * i - W / 2)), c.scale(max(.01, v), max(.01, v)), poly(c, [(-22, 50), (-22, 0), (-54, 0), (0, -60), (54, 0), (22, 0), (22, 50)]), c.set_line_join(cairo.LINE_JOIN_ROUND), fill_stroke(c, rgb('7FE0E0'), 12), c.restore()) if v > .02 else None
    c.restore(); vignette(c, .38)
CRX, CRY = 838, 1168
def crankhand(t, s=118, r=165):
    a = TURN(t) * 2 * math.pi - 2.2; return CRX + math.cos(a) * s, CRY + math.sin(a) * s
def s_crank(c, t, u, d):
    """One. Two. Three."""
    hx, hy = crankhand(t)
    with cam(c, lerp(1.72, 1.80, u / d), CRX, CRY, 560 - CRX, 890 - CRY, .010 * math.sin(t * 1.9)): cab37(c, t, LEV(t), SLOPE(t), TURN(t) / 12 * .97, INN(t), TURN(t), 1.0, 0, None); sleeve(c, (420, 1290), (hx - 6, hy + 4), 150, -1)
    [digit(c, str(i), 820, 620, u - here(np.interp(i, [b for _, b in _tk[1:7]], [a for a, _ in _tk[1:7]])) + .06, 210) for i in (1, 2, 3)]; vignette(c, .40)
# ---------------- the voice ----------------
def s_voice(c, t, u, d):
    """He knows who that is."""
    q = on(m1, 0); hx, hy = crankhand(t); k = ramp(u, q, q + .25)
    inside(c, t, lambda c_: (glow(c_, 640, 1050, 700, rgb('FFB054'), .20 * k), him37(c_, 400, 806, 165, t, hand=(hx - 6, hy + 4), mood='scared' if u < q + .20 else 'shock' if u < q + .75 else 'sad', look=(-.8, .2) if u < q + .12 else (1, .8), blink=blink_(u, q + 1.05))), z=lerp(1.04, 1.14, u / d), zx=520, zy=820, dx=-10); vignette(c, .42)
def s_tape(c, t, u, d):
    """FOR THE DARK."""
    q = on(tape, 6); k = ease(ramp(u, on(tape, 4) - .10, q + .06))
    with cam(c, lerp(1.0, 1.5, k), 590, 930, lerp(-40, 0, k), lerp(0, 40, k), .008 * math.sin(t * 1.9)): dash37(c, t, SEC(t), wet=INN(t) * .5, on=1.0)
    vignette(c, .42)
def s_mom(c, t, u, d):
    """Whenever she worked, it was in the window."""
    q, q2, q3 = on(tape, 9), on(tape, 13), on(tape, 18); up = ease(ramp(u, q - .25, q + .75)); pr = ease(ramp(u, q2 + .02, q2 + .16)); lampo = ramp(u, q2 + .16, q2 + .4); h = ease(ramp(u, q - .1, q2 + .10)) * (1 - .55 * ease(ramp(u, q3 + .10, q3 + .5)))
    with cam(c, lerp(1.0, 1.07, u / d), 560, 860):
        put37(c, once37(('room',), 1560, 2360, _room37), -240, -220); wx, wy, wr = 330, 690, 236; c.save(); c.new_path(); c.arc(wx, wy, wr, 0, 7); c.clip(); c.rectangle(0, 400, 700, 600); lgrad(c, 0, wy - wr, 0, wy + wr, ((0, '0A1440'), (1, '2C4C92'))); c.fill(); R = random.Random(5); [(c.new_path(), c.arc(wx + R.uniform(-wr, wr), wy + R.uniform(-wr, wr), R.uniform(1.5, 4), 0, 7), fillc(c, (1, 1, 1), .8)) for _ in range(26)]; moon25(c, wx + 92, lerp(wy + 400, wy + 66, up), 128, t, .20, 0, 0, (0, 0), 0, 1.0, 0, 0, 1.0); c.restore(); winframe37(c, wx, wy, wr); poly(c, [(wx - wr * .5, wy + wr * .8), (wx + wr * .8, wy + wr * .6), (1100, 1500), (420, 1700)]); fillc(c, 'CFDAFF', .10 * up)
        stand37(c, 800, 1080, 420, .84); glow(c, 800, 880, 420, rgb('FFB454'), .42 * lampo); recorder37(c, 800, 890, 330, t, pr if u < q2 + .4 else 1, 3 * (u > q2 + .16), .88)
        kx, ky = 800, 890 + 330 * .40; hx, hy = lerp(430, kx - 22, h), lerp(1330, ky + 4, h); e = (lerp(400, 560, h), 1330); S = [(330, 1500), e, (hx, hy)]; [line(c, S, w_, col) for w_, col in ((86, INK), (60, rgb('8FC4EE')))]; [line(c, [(lerp(e[0], hx, v) - 20, lerp(e[1], hy, v) - 8), (lerp(e[0], hx, v) + 14, lerp(e[1], hy, v) + 26)], 9, rgb('FFFFFF'), .65) for v in (.25, .48, .71)]; c.new_path(); c.arc(hx, hy, 41, 0, 7); fill_stroke(c, EMBER, 13); quilt37(c, 400, 1236, 1700, .82)
    c.rectangle(0, 0, W, H); c.set_source_rgba(1, .82, .60, .07); c.fill(); vignette(c, .46, (.10, .06, .16))
def winframe37(c, wx, wy, wr, lit=.86):
    ink = mink(.8)
    for w_, col in ((58, ink), (32, mt('F4E9DC', lit))): c.new_path(); c.arc(wx, wy, wr + 14, 0, 7); c.set_source_rgb(*col); c.set_line_width(w_); c.stroke()
    for a, b in (((wx, wy - wr), (wx, wy + wr)), ((wx - wr, wy), (wx + wr, wy))): line(c, [a, b], 28, ink); line(c, [a, b], 12, mt('F4E9DC', lit))
def s_only(c, t, u, d):
    """His hand on the glass."""
    with cam(c, lerp(1.5, 1.56, u / d), 590, 930, 0, 44, .008 * math.sin(t * 1.9)): dash37(c, t, SEC(t), wet=INN(t) * .5, on=1.0); k = ease(ramp(u, .02, .45)); sleeve(c, (150, 1480), (lerp(320, 432, k), lerp(1300, 1060, k)), 128, 1)
    vignette(c, .44)
# ---------------- three seconds ----------------
def s_three(c, t, u, d):
    """What three seconds are."""
    q = [here(G(48)), here(G(49)), here(G(50))]; k = ease(ramp(u, .05, .42)); bx, by = 590 + 820 * .412, 900 + 820 * .14
    with cam(c, lerp(1.0, 1.05, u / d), 590, 900, -80, -10, .010 * math.sin(t * 1.9)): dash37(c, t, SEC(t), wet=INN(t) * .8, on=1.0); sleeve(c, (1330, 1520), (lerp(1080, bx + 26, k), lerp(1290, by + 26, k)), 150, -1); glow(c, bx, by, 120, SUN, .5 * k)
    for i, a in enumerate(q): v = clamp((u - a) / .16); z = out_back(v, 2) if u > a else 0; X = 700 + 132 * i; Y = 506; (c.save(), c.translate(X, Y), c.scale(max(.01, z), max(.01, z)), c.new_path(), c.arc(0, 0, 60, 0, 7), fill_stroke(c, EMBER, 12), text(c, str(i + 1), 0, 30, 86, PAPER), c.restore()) if u > a else (c.new_path(), c.arc(X, Y, 52, 0, 7), c.set_source_rgba(*INK, .55), c.fill_preserve(), c.set_source_rgba(1, 1, 1, .55), c.set_line_width(6), c.set_dash([12, 12]), c.stroke(), c.set_dash([]))
    vignette(c, .42)
def s_dont(c, t, u, d):
    """Nine, ten, eleven, twelve."""
    hx, hy = crankhand(t); sp = ramp(u, .15, 1.3); q = on(grab, 8)
    inside(c, t, lambda c_: him37(c_, 400 + 5 * math.sin(u * 25), 812, 165, t, hand=(hx - 6, hy + 4), mood='sad' if u < q + .05 else 'scared', look=(1, .8) if u < q + .05 else (-.6, .5)), spill=sp, z=lerp(1.0, 1.05, u / d), zx=640, zy=900); [digit(c, str(9 + i), 800, 640, here(-0) * 0 + t - a + .06, 190) for i, a in enumerate(DONE)]; vignette(c, .42)
def s_leave(c, t, u, d):
    """She doesn't know."""
    k = ease(ramp(u, .05, .5))
    with cam(c, lerp(1.30, 1.38, u / d), 590, 930, 0, 0, .012 * math.sin(t * 1.9)): dash37(c, t, SEC(t), wet=lerp(.46, .74, u / d), on=1.0, clock_=True); (sleeve(c, (1300, 1500), (lerp(940, 1240, k), lerp(1010, 1330, k)), 130, -1) if k < .98 else None)
    vignette(c, .44)
def s_climb(c, t, u, d):
    """Through the window, not the door."""
    k = ease(ramp(u, .02, .55)); f = ramp(u, d - .34, d)
    with cam(c, lerp(1.0, 1.06, u / d), 520, 860, *quake(u, 5, 23)): outside37(c, t, lerp(.32, 1.0, k), u, lerp(.35, 1.0, u / d), 'scared', (1, .3) if u > .4 else (.2, .9)); [splash(c, x, 890 + dy, u - a, s_, sd, 7, rgb('DFFBFB'), .8) for x, dy, a, s_, sd in ((40, -30, .12, .40, 3), (1010, 70, .34, .44, 5))]
    vignette(c, .42)
# ---------------- black ----------------
def s_black(c, t, u, d):
    """The only two lamps there are."""
    with cam(c, lerp(1.0, 1.10, u / d), 640, 900):
        lakebg37(c, t, K37, 700); glow(c, 300, 930, 380, rgb('FFB054'), .36); floatcar37(c, 290, 890, 470, t, .46, cabin_=.95, shade=.36); x_, y_ = 290 + 196, 890 + 104; beams37(c, x_, y_, .80, 440, .60); water37(c, t, 944, K37, 8, a=.76); swim37(c, t, 860, 890, 46, K37, a=.0 + .96, amp=8, glint=.2, look=(-1, 0), mood='scared')
    vignette(c, .50)
def s_which(c, t, u, d):
    """Left? Right? Behind?"""
    q = on(dark, 4); lk = (-1, -.1) if u < q + .36 else (1, -.1) if u < q + .74 else (0, -.9)
    with cam(c, lerp(1.0, 1.08, u / d), 540, 900): lakebg37(c, t, K37, 700); swim37(c, t, 540, 900, 156, K37, hand=(800, 1056), hand2=(280, 1056), look=lk, mood='scared', tilt=.07 * lk[0], blink=blink_(u, q + .30, q + .68))
    for i, (x, y, a) in enumerate(((190, 700, .04), (890, 700, .42), (540, 520, .78))): v = out_back(clamp((u - q - a + .04) / .16), 2); (c.save(), c.translate(x, y + 8 * math.sin(t * 3 + i)), c.scale(max(.01, v), max(.01, v)), text(c, '?', 0, 60, 170, SUN if i < 2 else EMBER, stroke=22), c.restore()) if u > q + a - .04 else None
    vignette(c, .50)
LX, LY = 842, 690
def s_there(c, t, u, d):
    """Over there."""
    q = on(light, 2); a = out_cubic(ramp(u, q - .06, q + .20)); fl = a * (.8 + .2 * noise(t * 9)) if u < q + .4 else a
    with cam(c, lerp(1.0, 1.07, u / d), LX, 760):
        lakebg37(c, t, K37, 700); (soft(c, LX, 660, 520, 110, rgb('3A3A2A'), .8 * a), c.save(), c.translate(0, 0), [pine(c, LX + dx, 706, s, mix(rgb('0A141C'), rgb('5A4A2A'), .5 * a), i) for i, (dx, s) in enumerate(((-190, 100), (-130, 130), (-84, 84), (96, 120), (160, 150), (220, 96)))], c.restore()) if a > .02 else None; spark37(c, LX, LY, fl, t); (carrier(c, LX - 9, 706, 40, t, 0, 1, a, light=0) if a > .5 else None)
        swim37(c, t, 330, 900, 150, K37, look=(1, -.5) if u > q + .05 else (-.7, 0), mood='scared' if u < q + .15 else 'shock', glow_=1); [line(c, [(LX - 20 - 13 * i, 760 + 22 * i), (LX + 20 + 9 * i, 760 + 22 * i)], 6, SUN_L, .5 * a * (1 - i / 14)) for i in range(13)]
    vignette(c, .46)
def s_ribbon(c, t, u, d):
    """It has been on its way for a while."""
    q = on(light, 7); k = ease(ramp(u, -.15, on(light, 10)))
    S = [(LX, 742), (780, 790), (880, 860), (700, 930), (560, 990), (640, 1060), (470, 1120), (300, 1160)]
    with cam(c, lerp(1.0, 1.06, u / d), 540, 900):
        lakebg37(c, t, K37, 700); [pine(c, LX + dx, 706, s, rgb('2E2A22'), i) for i, (dx, s) in enumerate(((-190, 100), (-130, 130), (-84, 84), (96, 120), (160, 150), (220, 96)))]; spark37(c, LX, LY, 1, t); carrier(c, LX - 9, 706, 40, t, 0, 1, 1, light=0); water37(c, t, 706, K37, 5, a=.30, edge=.3, glint=.5); P_ = smooth37(S, 10); m = max(3, int(len(P_) * lerp(.35, 1, k)))
        Q_ = [(x_, y_ + 9 * (i / len(P_)) * math.sin(i * .5 - t * 4)) for i, (x_, y_) in enumerate(P_[:m])]
        for m_, col, up in ((1.55, INK, 0), (1.0, RIB, 0), (.22, mix(RIB, (1, 1, 1), .5), .2)): [line(c, [(Q_[i][0], Q_[i][1] - up * lerp(5, 34, i / len(P_))), (Q_[i + 1][0], Q_[i + 1][1] - up * lerp(5, 34, i / len(P_)))], lerp(5, 34, i / len(P_)) * m_, col) for i in range(m - 1)]
        soft(c, 60, 1210, 460, 220, rgb('9FB4F2'), .46); h = ease(ramp(u, on(light, 7) - .05, d - .12)); (sleeve(c, (lerp(-260, -60, h), 1560), (lerp(-90, 262, h), lerp(1440, 1196, h)), 190, 1) if h > .02 else None)
    vignette(c, .46)
def s_hold(c, t, u, d):
    """With both hands."""
    q = on(light, 13); k = ease(ramp(u, .05, q + .02)); g = .5 * lm(u, q, 8)
    with cam(c, lerp(1.0, 1.05, u / d) + .02 * g, 540, 900):
        lakebg37(c, t, K37, 560); glow(c, 1020, 540, 420, SUN, .45); f = lambda x: 930 - .10 * (x - 540) + 10 * math.sin(x * .012 - t * 4) * (1 - k * .5); X = list(range(-60, 1200, 30)); [line(c, [(x, f(x)) for x in X], w_, col) for w_, col in ((96, INK), (62, RIB))]; line(c, [(x, f(x) - 14) for x in X], 13, mix(RIB, (1, 1, 1), .5))
        for i, (x0, x1) in enumerate(((180, 400), (640, 700))): yy = f(x1); hx, hy = lerp(x0 + 60, x1, k), lerp(1640, yy + 8, k); sleeve(c, (x0 - 40, hy + 560), (hx, hy), 215, 1); (c.save(), c.translate(hx + 4, hy - 4), [line(c, [(-44 + 34 * j, -56), (-44 + 34 * j, -10)], 10, INK, .55) for j in range(3)], c.restore()) if k > .9 else None
        water37(c, t, 1130, K37, 14, a=.955); R = random.Random(4); [(c.new_path(), c.arc(R.uniform(260, 820), 980 + 240 * v, R.uniform(5, 11), 0, 7), fillc(c, 'DFFBFB', .9)) for i in range(9) for v in [(t * 1.3 + R.random()) % 1]]
    vignette(c, .46)
def s_pull(c, t, u, d):
    """Whoosh."""
    q = on(light, 15); k = ease(ramp(u, q - .16, q + .30)); w_ = 1 - .5 * lm(u, q, 3); x = lerp(250, 470, ease(ramp(u, q - .1, d))); z = lerp(1.0, 1.12, k); far = lerp(.0, 1, ramp(u, q, d))
    with cam(c, z, 600, 900, *quake(u, 7 * lm(u, q, 3), 41)):
        lakebg37(c, t, K37, 700); [pine(c, 930 + dx, 706, s * lerp(1, 1.5, far), rgb('3A3226'), i) for i, (dx, s) in enumerate(((-190, 100), (-130, 130), (-84, 84), (96, 120), (160, 150)))]; spark37(c, 930, 676 - 18 * far, 1, t); glow(c, 930, 676, lerp(160, 330, far), SUN, .55); carrier(c, 918, 712, lerp(48, 78, far), t, 0, -1, 1, light=0, bend=.35)
        ty = 1000; y0 = lerp(1064, 1020, k); [line(c, [(x_ + (t * 900 + i * 210) % 1500 * -1 + 900, 1080 + 52 * i), (x_ + 170 + (t * 900 + i * 210) % 1500 * -1 + 900, 1080 + 52 * i)], 9, rgb('BFF4F0'), .5 * k) for i, x_ in enumerate((200, 500, 100, 640))]
        def rib(c_): a = (x + 268, y0); b = (918, 700); S = [(lerp(a[0], b[0], v), lerp(a[1], b[1], v) + (1 - k) * 60 * math.sin(v * 9) + k * 5 * math.sin(v * 22 + t * 50) * (1 - v)) for v in [j / 24 for j in range(25)]]; [[line(c_, [S[j], S[j + 1]], lerp(30, 6, j / 24) * m_, col) for j in range(24)] for m_, col in ((1.6, INK), (1, RIB))]
        swim37(c, t, x, 880, 150, K37, hand=(x + 268, y0), hand2=(x + 196, y0 + 8), bends=(-1, 1), look=(1, -.3), mood='shock' if u < q + .5 else 'scared', tilt=-.12 * k, rib=rib, amp=12); [splash(c, x + dx, 1110, (u - q - a) % .5 if u > q + a else 0, .40, 3 + int(dx), 6, rgb('DFFBFB'), .5) for dx, a in ((-190, .02), (-120, .24))]
    vignette(c, .44)
# ---------------- under ----------------
def s_under(c, t, u, d):
    """Fifty-nine. Sixty."""
    q = here(GONE); k = ramp(u, 0, q); y = lerp(930, 1120, k ** 1.6) + 130 * ramp(u, q, d); tl = lerp(.62, .98, ease(k)); a = 1 - ramp(u, q + .1, d) * .3
    with cam(c, lerp(1.0, 1.08, u / d), 520, 940):
        lakebg37(c, t, N37, 700); glow(c, 470, 1190, 520, rgb('FFE2A0'), .38 * a); water37(c, t, 930, N37, 10, a=.86); x_, y_ = floatcar37(c, 480, y, 760, t, tl, cabin_=.85, shade=.10); beams37(c, x_, y_, 1.18, 620, .75 * a); water37(c, t * 1.2, 962, N37, 13, a=.62); glow(c, 440, 1130, 420, rgb('FFC060'), .26 * a); R = random.Random(5)
        for i in range(18): v = (t * R.uniform(.8, 1.5) + R.random()) % 1; bubble_(c, 330 + 260 * R.random(), 1230 - 270 * v, R.uniform(8, 22), .85 * (1 - .4 * v)) if u > .3 else None
        [ripple37(c, 400 + dx, 972, u - q - a_, 1.9, 1.2) for dx, a_ in ((0, -.10), (30, .12), (-40, .34), (10, .56))]
    vignette(c, .42)
_song = [0, .5, 1.0, 1.5, 2.0]
def s_sing(c, t, u, d):
    """Still."""
    k = u / d; y = lerp(700, 1010, k); x = lerp(440, 500, k)
    with cam(c, 1.0, 540, 900): deep37(c, t, y, lerp(.50, .66, k), 1.0, x, 640, 1.0, .15 * k)
    for i in range(6):
        v = u - (-.5 + .5 * i)
        if 0 < v < 2.2: note37(c, x + 90 + 60 * math.sin(v * 3 + i * 2) + 26 * i, y - 190 - 330 * v, 118 * out_back(clamp(v / .2), 1.6), i, SUN_L if i % 2 else PAPER, 1.0)
    vignette(c, .40)
def s_bubbles(c, t, u, d):
    """The last ones."""
    Q = [here(x) for x in POPS + [EMPTY]]; dead = ramp(u, Q[2] + .05, Q[2] + .5); sp = [(400, 1090), (590, 1130), (470, 1050), (540, 1100)]
    with cam(c, lerp(1.24, 1.34, u / d), 590, 930):
        lakebg37(c, t, N37, 700); spark37(c, 900, 692, 1, t); water37(c, t, 706, N37, 5, a=.15, edge=.0, glint=.4); soft(c, 500, 1180, 460, 230, rgb('FFC060'), .55 * (1 - dead) * (.85 + .15 * noise(t * 8))); swim37(c, t, lerp(690, 742, u / d), 806, 34, N37, look=(-1, .3), mood='sad', glint=.5, a=.985, amp=4)
        for i, (x, y) in enumerate(sp):
            q = Q[i]; v = ramp(u, q - .62, q); r = lerp(16, 58 if i < 3 else 40, v)
            if q - .62 < u < q: yy = y + 90 * (1 - v); (note37(c, x, yy, r * 2, i, PAPER, 1.0) if i < 3 else bigbub37(c, x, yy, r, .95))
            ripple37(c, x, y + 12, u - q, 1.35 if i < 3 else .8, .9)
            if i < 3 and 0 < u - q < 1.1: w_ = u - q; c.push_group(); note37(c, x + 26 * math.sin(w_ * 4), y - 40 - 250 * w_, 150, i, SUN_L, 0.0) if False else fnote37(c, x + 26 * math.sin(w_ * 4 + i), y - 40 - 260 * w_, 120, i); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(1 - ramp(w_, .6, 1.1))
    vignette(c, .44)
def fnote37(c, x, y, s, k=0, col=PAPER, rot=0.0):
    """A note that is free."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    for w, q in ((.21, INK), (.09, col)): line(c, [(.13, .30), (.13, -.34)], w, q); (line(c, [(.13, -.34), (.38, -.14)], w, q) if k % 2 else line(c, [(.13, -.34), (.42, -.38), (.42, -.18)], w, q))
    oval(c, -.02, .32, .20, .15, -.3); fillc(c, INK); oval(c, -.02, .32, .145, .10, -.3); fillc(c, col); c.restore()
# ---------------- somebody ----------------
HUM = [G(99 + i) for i in range(4)]      # the four notes that are missing
def s_hum(c, t, u, d):
    """The other end of the ribbon."""
    k = ease(ramp(u, 0, .9))
    with cam(c, lerp(1.0, 1.07, u / d), 600, 860):
        P = ramp37(c, t); reeds37(c, t, 930, 1120, 1080, 230, P); stands37(c, 740, 1010, 142, t); x = lerp(230, 300, k); S = smooth37([(728, 590), (700, 740), (640, 900), (530, 1020), (x + 194, 1088)], 9); [line(c, S, w_, col) for w_, col in ((26, INK), (15, RIB))]; c.set_source_rgba(1, .86, .5, .10); c.paint(); lamp37(c, 726, 520, 1, t, 118)
        swim37(c, t, x, 960, 132, N37, hand=(x + 196, 1090), bends=(1, 1), look=(1, -.9), mood='calm' if u > .7 else 'scared', blink=1 if .25 < u < .70 else blink_(u, 1.5), tilt=-.06, lev=1.40, glow_=.6)
        for i, a in enumerate(HUM):
            w_ = t - a
            if 0 < w_ < 1.3: c.push_group(); fnote37(c, 660 - 250 * w_, 660 + 34 * w_ + 26 * math.sin(w_ * 5 + i * 1.6), 130 * out_back(clamp(w_ / .16), 2), i, SUN_L); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(1 - ramp(w_, .85, 1.3))
    vignette(c, .34, (.10, .06, .02))
def s_gone(c, t, u, d):
    """And then only the ribbon."""
    with cam(c, lerp(1.0, 1.08, u / d), 660, 900):
        P = ramp37(c, t); a = ramp(u, 0, d); gx = lerp(872, 930, a); glow(c, gx, 760, 300, SUN, .45 * (1 - .5 * a)); carrier(c, gx, 862, lerp(150, 122, a), t, 1, 1); reeds37(c, t, 960, 1130, 1010, 250, P); [print29(c, x, y, s_, 1.12, 1 if i % 2 else -1, dict(dark='18263F'), 1.4) for i, (x, y, s_) in enumerate(((600, 1190, 80), (690, 1130, 70), (742, 1080, 60), (806, 1030, 50), (846, 986, 42), (890, 950, 35)))]; post37(c, 566, 1130, 360, .84, 1, t); S = smooth37([(566, 906), (470, 1010), (430, 1120), (350, 1170)], 9); [line(c, S, w_, col) for w_, col in ((22, INK), (12, RIB))]
        swim37(c, t, 250, 1010, 120, N37, hand=(352, 1168), look=(1, -.4), mood='calm', glow_=.7, blink=blink_(u, .5))
        for i, a_ in enumerate(HUM):
            w_ = t - a_
            if 0 < w_ < 1.3: c.push_group(); fnote37(c, gx - 60 - 250 * w_, 716 - 70 * w_ + 20 * math.sin(w_ * 5 + i * 1.6), 100 * out_back(clamp(w_ / .16), 2), i, SUN_L); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(1 - ramp(w_, .85, 1.3))
    vignette(c, .40)
# ---------------- morning ----------------
def s_dawn(c, t, u, d):
    """Up it comes."""
    q = on(sun, 3); k = ease(ramp(u, 0, d)); hold = ease(ramp(u, q - .1, q + .28))
    with cam(c, lerp(1.0, 1.06, u / d), 540, 940):
        P = ramp37(c, t, 'dawn'); sun_(c, 300, 676, 54, t, 1.0); cx, cy = lerp(180, 236, k), lerp(1190, 1150, k); ax, ay = towtruck37(c, 800, 1070, 640, t); line(c, [(ax, ay), (cx + 250, cy - 60)], 9, INK); floatcar37(c, cx, cy, 600, t, -.27, 0, cabin_=.05, shade=0); drain37(c, cx - 60, cy + 84, 60, 150, t, .8); drain37(c, cx + 118, cy + 34, 34, 170, t + 1, .75); water37(c, t, 1330, P, 9, a=.0, edge=0, glint=0) if False else None
        dx, dy = lerp(1330, 812, out_cubic(ramp(u, .45, .95))), 1086; diver37(c, dx, dy, 118, t, hand2=(lerp(dx - 160, 560, hold), lerp(1430, dy - 150, hold)), look=(-.7, -.3), blink=blink_(u, q + .7), lab=3.3); tape37(c, lerp(640, 552, hold), lerp(1520, dy - 190, hold), 236, -.10 + .05 * math.sin(u * 9), t, 0, wet=1) if hold > .02 else None
        tx, ty = 552, dy - 190; [(oval(c, tx - 80 + 40 * i, ty + 90 + 200 * v, 6, 11), fillc(c, 'BFEFF4', .9 * (1 - v))) for i in range(5) for v in [(t * 1.4 + i * .37) % 1]] if hold > .9 else None; [line(c, [(tx + math.cos(a_) * 150, ty + math.sin(a_) * 120), (tx + math.cos(a_) * 200, ty + math.sin(a_) * 162)], 11, SUN_L, lm(u, q + .28, 1.5)) for a_ in [i * math.pi / 5 for i in range(10)]] if hold > .99 else None
    vignette(c, .22, (.3, .12, .2))
def s_bottom(c, t, u, d):
    """It had company."""
    day = ease(ramp(u, .3, d)); b = 6 * math.sin(t * 1.5)
    with cam(c, lerp(1.0, 1.10, u / d), 540, 900):
        bottom37(c, t, u, day); fish37(c, lerp(110, 214, ease(ramp(u, 0, .8))), 1146 + b, 300, t * .5, 1, 1, 0, -.22, .92); fish37(c, lerp(1010, 878, ease(ramp(u, .1, .9))), 1104 - b, 262, t * .5 + 1, -1, 0, 0, -.18, .92); fish37(c, lerp(980, 850, ease(ramp(u, .3, 1.2))), 756 + b * .7, 196, t * .5 + 2, -1, 2, 0, .16, .92); fish37(c, lerp(80, 236, ease(ramp(u, .7, 1.6))), 770 - b, 150, t * .5 + 3, 1, 2, 0, .2, .92)
        [bubble_(c, x + 10 * math.sin(v * 9), 1100 - 900 * v, 8 + 5 * i, .8 * (1 - v)) for i, x in enumerate((330, 372, 700)) for v in [(t * .28 + i * .31) % 1]]
    vignette(c, .42)
def s_cant(c, t, u, d):
    """You can't."""
    q = on(sun, 20); k = ease(ramp(u, 0, .35)); r = 156
    with cam(c, lerp(1.0, 1.07, u / d), 420, 860):
        ramp37(c, t, 'dawn'); sun_(c, 140, 640, 46, t, .9); c.save(); c.translate(0, 0); diver37(c, 850, 790, 130, t, hand2=(lerp(700, 610, k), 1010), look=(-.9, .1), blink=blink_(u, .75)); c.restore(); hy = 830 + 8 * lm(u, q + .20, 4) * math.sin(u * 30); foil17(c, 330, hy, r, t); head(c, 330, hy, r, mood='sad' if u < q + .10 else 'calm', look=(1, .5) if u < q - .05 else (0, .1), tilt=.05, blink=blink_(u, q + .02, q + .62), halo=False); tape37(c, lerp(690, 590, k), 990, 236, -.08, t, 0, wet=1)
        [(oval(c, 330 + dx, hy - 40 + 340 * v, 7, 12), fillc(c, 'BFEFF4', .95 * (1 - v))) for i, dx in enumerate((-170, 210, -120, 150)) for v in [(t * 1.1 + i * .29) % 1]]
    vignette(c, .22, (.3, .12, .2))
def s_rinse(c, t, u, d):
    k = .10 * math.sin(u * 7)
    with cam(c, lerp(1.0, 1.05, u / d), 540, 860): rinse37(c, t, u + .1, k, (334, 966), (748, 966))
    vignette(c, .24, (.2, .1, .1))
def s_wait(c, t, u, d):
    """He has been told not to touch it."""
    day = lerp(0.0, 3.0, u / d); f = day % 1; nt_ = clamp(1 - abs(f - .5) * 3.2); slp = nt_ > .5
    with cam(c, lerp(1.0, 1.05, u / d), 540, 960): wait37(c, t, day, lambda c_: head(c_, 540, 902 + (14 if slp else 0), 164, mood='tired' if slp else 'calm', blink=1 if slp else 0, look=(0, 1), halo=False, tilt=.10 * slp), wet=1 - u / d, strokes=0)
    vignette(c, .24, (.15, .1, .2))
def s_play(c, t, u, d):
    """Three seconds, or as long as it likes."""
    q = on(dry, 10) + .10; k = ease(ramp(u, .0, q)); pr = ease(ramp(u, q - .02, q + .07)); go = u > q + .28
    with cam(c, lerp(1.0, 1.10, u / d), 540, 860): c.rectangle(-300, -300, W + 600, H + 600); lgrad(c, 0, 0, 0, H, ((0, '232A5C'), (.6, '323C78'), (1, '1A1E48'))); c.fill(); rr(c, -300, 1236, W + 600, 1200, 10); fill_stroke(c, mt('C58A62', .86), 18, mink(.86)); glow(c, 540, 800, 700, rgb('FFB454'), .22 + .30 * ramp(u, q + .1, q + .5)); recorder37(c, 540, 800, 780, t, pr, 3 * go, .94, float(go)); kx, ky = 540, 800 + 780 * .40; a = ease(ramp(u, q + .30, q + .65)); hx, hy = lerp(lerp(760, kx + 24, k), 1290, a), lerp(lerp(1330, ky + 26, k), 1760, a) + 10 * pr; (sleeve(c, (1240, 1760), (hx, hy), 190, -1) if a < .7 else None)
    for i in range(4):
        w_ = t - HUM2[i]
        if 0 < w_ < 1.2: c.push_group(); fnote37(c, 356 - 110 * w_ + 18 * math.sin(w_ * 5 + i), 930 - 330 * w_, 158 * out_back(clamp(w_ / .16), 2), i, rgb('FFB3D1')); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(1 - ramp(w_, .75, 1.2))
    vignette(c, .40)
HUM2 = [G(124 + i) for i in range(4)]      # and here she finishes it herself
def bed(c, t, eyes, look=(0, 0), moon_=0.0, mk=0.0, smile=0.0, up=0.0, mood='calm', spin=3):
    put37(c, once37(('room',), 1560, 2360, _room37), -240, -220); wx, wy, wr = 268, 690, 206; c.save(); c.new_path(); c.arc(wx, wy, wr, 0, 7); c.clip(); c.rectangle(0, 400, 700, 700); lgrad(c, 0, wy - wr, 0, wy + wr, ((0, '0A1440'), (1, '2C4C92'))); c.fill(); R = random.Random(5); [(c.new_path(), c.arc(wx + R.uniform(-wr, wr), wy + R.uniform(-wr, wr), R.uniform(1.5, 4), 0, 7), fillc(c, (1, 1, 1), .8)) for _ in range(26)]; moon25(c, wx + 82, wy + 60, 116, t, .16, .04, moon_, (.5, .9), mk, 1.0, 0, smile, 1.0); c.restore(); winframe37(c, wx, wy, wr); poly(c, [(wx - wr * .3, wy + wr * .8), (wx + wr * .9, wy + wr * .5), (1000, 1500), (260, 1700)]); fillc(c, 'CFDAFF', .12)
    stand37(c, 868, 1050, 330, .84); glow(c, 868, 900, 340, rgb('FFB454'), .40); recorder37(c, 868, 902, 256, t, 1, spin, .9); pillow37(c, 444, 1176, 590, 262, .88, -.03); head(c, 456, 1094 + 3 * math.sin(t * 1.6), 140, mood=mood, look=look, blink=eyes, tilt=-.10, halo=True); quilt37(c, 480, 1222, 1500, .84)
def s_ask(c, t, u, d):
    """The question is older than the channel."""
    with cam(c, lerp(1.0, 1.05, u / d), 560, 960): bed(c, t, blink_(u, .5), (1, -.2), 0)
    vignette(c, .42)
def s_every(c, t, u, d):
    """Every time."""
    q = on(end, 1); k = ramp(u, q + .30, q + .40); o = ease(ramp(u, q + .72, q + .95)) * (1 - ease(ramp(u, d - .12, d)))
    with cam(c, lerp(1.05, 1.12, u / d), 560, 960): bed(c, t, 1.0 if k > .5 else 0.0, (0, 0) if u > q - .1 else (1, -.2), o, 0, o)
    vignette(c, .42)

SHOTS = [(0, s_splash), (hook.at(7) - .07, s_float), (hook.at(14) - .10, s_now), (title.t0 - .32, s_title), (no.t0 - .10, s_phone), (no.at(3) - .06, s_door), (belt.t0 - .12, s_belt), (win.t0 - .10, s_window), (win.at(9) - .07, s_crank), (m1.t0 - .28, s_voice), (tape.t0 - .12, s_tape), (tape.at(7) - .10, s_mom), (tape.at(20) - .08, s_only), (grab.t0 - .12, s_three), (grab.at(8) - .22, s_dont), (out.t0 - .10, s_leave), (out.at(5) - .06, s_climb), (dark.t0 - .12, s_black), (dark.at(4) - .10, s_which), (light.t0 - .10, s_there), (light.at(3) - .08, s_ribbon), (light.at(11) - .08, s_hold), (light.at(14) - .10, s_pull), (down.t0 - .10, s_under), (down.at(8) - .08, s_sing), (down.t1 + .62, s_bubbles), (fin.t0 - .10, s_hum), (G(101) - .03, s_gone), (sun.t0 - .10, s_dawn), (sun.at(7) - .10, s_bottom), (sun.at(19) - .10, s_cant), (dry.t0 - .10, s_rinse), (dry.at(3) - .06, s_wait), (dry.at(7) - .06, s_play), (m2.t0 - .12, s_ask), (end.t0 - .08, s_every)]
START.update({f.__name__: a for a, f in SHOTS}); STARTS = [a for a, _ in SHOTS] + [TOTAL]; [ch.__setitem__('t1', q) for ch in CH for q in STARTS if ch['words'][-1][2] - .02 < q < ch['t1']]
NOCLOCK = {'s_title', 's_mom'}; LATER = {'s_rinse', 's_wait', 's_play', 's_ask', 's_every'}; GOLDFACE = {'s_dawn', 's_cant'}; COUNT = {'s_title', 's_phone', 's_door', 's_belt', 's_window', 's_crank', 's_voice', 's_tape', 's_only', 's_three', 's_dont', 's_leave', 's_climb', 's_under'}
def draw(c, t):
    c.set_source_rgb(*rgb('0B0E2A')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; nm = f.__name__; _now[0] = nm; u = t - STARTS[i]; SUNNY[0] = 1.0 if nm in GOLDFACE else 0.0
    c.save(); f(c, t, u, STARTS[i + 1] - STARTS[i]); c.restore(); SUNNY[0] = 0.0
    if nm in LATER: (night_clock(c, NIGHT2(t), M0 - 150, M1) if nm not in ('s_rinse', 's_wait') else None)
    elif nm not in NOCLOCK: night_clock(c, CLOCK(t), M0, M1, pulse=.5 + .5 * math.sin(t * 5) if nm in ('s_dawn',) else 0)
    if nm in COUNT: count37(c, SEC(t), out_back(ramp(t, START['s_title'] + .5, START['s_title'] + .7), 1.6) * (1 - ease(ramp(t, GONE + .45, GONE + .65)) if t > dark.t0 else 1))
    night_tag(c, NIGHT); draw_caption(c, CH, t, CAP_Y); (follow_button(c, t - TOTAL + 1.0, 664) if t > TOTAL - 1.0 else None)
if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2), '; count at the window', round(SEC(START['s_climb']), 1)); m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet': P_ = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P_ * 10:P_ * 10 + 10], f'out/ep37_s{P_}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'words': [print(k, [(i, w[0]) for i, w in enumerate(L[k].words)]) for k, _, _ in PLAN]
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
