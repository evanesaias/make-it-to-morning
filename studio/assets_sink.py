"""Set pieces for Night 37: an old blue car that drives into a lake and floats for a minute. Seen from the passenger's seat with a window, a crank and a water line that comes up outside (`cab37`), its dashboard with a tape deck and a clock that has a second hand (`dash37`, `clock37`, `deck37`), a cassette with handwriting on it (`tape37`), a crank from near (`crank37`), a door with a lake that leans on it (`lean37`),
the lake from the side with the car in it (`lake37`), from above (`pond37`), black (`black37`), and from below with the car on its way down (`deep37`), a boat ramp by night and at sunrise (`ramp37`), a tow truck, a diver, a room with a recorder and a moon in the window (`room37`), a clothesline with a tape on it (`washing37`), and the count of the minute in the corner (`count37`)."""
from assets import *
from assets_moose import path, flip_x, rrect_, mt, mink
from assets_ice import lgrad, soft, sun_, rays, splash, drops, bubble_
from assets_ski import cross_, tick_, shake
from assets_cave import soundword
from assets_sea import pill
from assets_tide import fd, print29, boot29, him29, walk29, away29, foot29
from assets_poles import folk26, face26
from assets_storm import moon25
from runstory import bow, heropack, carrier, RIB
from assets_seacave import once36 as once37, put36 as put37, smooth36 as smooth37, crag36, cracks36

BODY = rgb('86C3E4')
P37 = {
 'night': dict(sky=('02050F', '071327', '10304A'), far='0A2233', far2='07182A', water=('1C5A6A', '0D3346', '061C2C', '030D18'), edge='8FD8D8', lit=.72, star=1.0, ramp=('4A5C7C', '2B3A58', '182440'), grass='15383C'),
 'dawn':  dict(sky=('5C78CC', 'E09CB8', 'FFC28E', 'FFF1CB'), far='A87E9C', far2='7E6A92', water=('FFDCB0', 'D8A2B8', '8E88BC', '5A6498'), edge='FFF8E4', lit=1.0, star=0.0, ramp=('E4C4B4', 'B898A8', '8C7894'), grass='7C9A74'),
}
def night37(c, P, w, y1, seed=37, y0=0, n=150):
    m = len(P['sky']); c.rectangle(0, y0, w, y1 - y0 + 2); lgrad(c, 0, y0, 0, y1, [(i / (m - 1), q) for i, q in enumerate(P['sky'])]); c.fill(); R = random.Random(seed)
    for i in range(n if P['star'] > .02 else 0): x, y, r = R.uniform(0, w), y0 + 14 + (y1 - y0 - 60) * R.random() ** 1.2, 1.0 + 2.2 * R.random() ** 3; c.new_path(); c.arc(x, y, r, 0, 7); fillc(c, (1, 1, .97), R.uniform(.25, .85))
def shoreline37(c, P, w, y, seed=3, h=70, k=0.0):
    """Trees on the other side."""
    R = random.Random(seed); c.new_path(); c.move_to(-20, y + 6); [c.line_to(x, y - h * (.45 + .25 * math.sin(x * .006 + seed) + .10 * math.sin(x * .021))) for x in range(-20, int(w) + 21, 16)]; c.line_to(w + 20, y + 6); c.close_path(); fillc(c, mix(rgb(P['far2'] if k < .5 else P['far']), rgb(P['sky'][-1]), .10))
    for i in range(int(w / 26)): x = R.uniform(-10, w + 10); s = R.uniform(.7, 1.5) * h; pine(c, x, y + 4, s, rgb(P['far2'] if i % 2 else P['far']), i)
def waves37(x, t, amp=8, sp=1.0): return amp * (math.sin(x * .0112 - t * 1.6 * sp) * .6 + math.sin(x * .026 + t * 2.4 * sp + 1) * .3 + math.sin(x * .055 - t * 3.6 * sp) * .1)
def water37(c, t, y0, P, amp=8, x0=-320, x1=W + 320, y1=H + 420, a=1.0, sp=1.0, edge=1.0, slope=0.0, glint=1.0):
    """The lake from y0 down."""
    X = [x0 + (x1 - x0) * i / 70 for i in range(71)]; Y = [y0 + slope * (x - W / 2) - waves37(x, t, amp, sp) for x in X]; c.new_path(); c.move_to(X[0], Y[0]); [c.line_to(*p) for p in zip(X[1:], Y[1:])]; c.line_to(x1, y1); c.line_to(x0, y1); c.close_path(); lgrad(c, 0, y0 - 10, 0, y0 + 720, [(p, q, a if i else min(1, a + .1)) for i, (p, q) in enumerate(zip((0, .22, .6, 1), P['water']))]); c.fill(); R = random.Random(4)
    for i in range(int(26 * glint)): v = R.random() ** 1.5; x = x0 + (x1 - x0) * R.random(); y = y0 + slope * (x - W / 2) + 26 + 560 * v; L_ = 50 + 150 * v; q = .5 + .5 * math.sin(t * R.uniform(.8, 2.4) + i); line(c, [(x - L_ / 2 + 14 * math.sin(t + i), y), (x + L_ / 2 + 14 * math.sin(t + i), y)], 3 + 5 * v, rgb(P['edge']), .20 * q * a * (1 - .5 * v))
    if edge > .01: [(poly(c, list(zip(X, Y)), False), c.set_line_width(w), c.set_source_rgba(*rgb(P['edge']), al * a * edge), c.stroke()) for w, al in ((22, .14), (8, .90))]
    return lambda x: y0 + slope * (x - W / 2) - waves37(x, t, amp, sp)

# ---------------- the clock with the second hand ----------------
def clock37(c, x, y, r, sec, lit=.95, mins=11 * 60 + 41, glow_=1.0, red=True):
    """The clock in the dashboard. sec: where the red hand is; it jumps once a second, and it does not stop for anybody."""
    ink = mink(lit); q = lambda v: mt(v, lit); s = math.floor(sec); f = sec - s; a = (s - 1 + (out_back(min(1, f / .16), 2.6) if sec >= 1 or f > 0 else 0)) / 60 * 2 * math.pi - math.pi / 2 if s >= 1 else -math.pi / 2; m = mins + sec / 60
    if glow_ > .02: glow(c, x, y, r * 1.7, rgb('FFC46A'), .30 * glow_)
    c.new_path(); c.arc(x, y, r * 1.08, 0, 7); fill_stroke(c, q('C9D2DE'), r * .07, ink); c.new_path(); c.arc(x, y, r * .94, 0, 7); fill_stroke(c, mix(q('F6E7C4'), rgb('FFE2A0'), .5 * glow_), r * .045, ink)
    for i in range(60): b = i * math.pi / 30; L_ = .13 if i % 5 == 0 else .055; line(c, [(x + math.cos(b) * r * .88, y + math.sin(b) * r * .88), (x + math.cos(b) * r * (.88 - L_), y + math.sin(b) * r * (.88 - L_))], r * (.035 if i % 5 == 0 else .016), ink)
    for n_, b in ((12, -math.pi / 2), (3, 0), (6, math.pi / 2), (9, math.pi)): text(c, str(n_), x + math.cos(b) * r * .60, y + math.sin(b) * r * .60 + r * .085, r * .25, ink)
    if red and sec > 0: c.new_path(); c.move_to(x, y); c.arc(x, y, r * .86, -math.pi / 2, max(-math.pi / 2, a)); c.close_path(); fillc(c, 'F0283C', .24)
    for v, L_, w in ((m / 720 * 2 * math.pi - math.pi / 2, .46, .075), (m / 60 * 2 * math.pi - math.pi / 2, .70, .052)): line(c, [(x, y), (x + math.cos(v) * r * L_, y + math.sin(v) * r * L_)], r * w, ink)
    line(c, [(x - math.cos(a) * r * .18, y - math.sin(a) * r * .18), (x + math.cos(a) * r * .82, y + math.sin(a) * r * .82)], r * .035, rgb('E8202E')); c.new_path(); c.arc(x, y, r * .065, 0, 7); fill_stroke(c, rgb('E8202E'), r * .02, ink)
    c.save(); c.new_path(); c.arc(x, y, r * .94, 0, 7); c.clip(); poly(c, [(x - r * .8, y - r), (x - r * .2, y - r), (x - r * .9, y + r * .3), (x - r * 1.2, y)]); fillc(c, (1, 1, 1), .16); c.restore()
def count37(c, sec, k=1.0, x=962, y=360, total=60):
    """The minute, small, in the corner. The ring closes."""
    if k <= .02: return
    s = clamp(sec, 0, total); r = 62; hot = s > 40; pl = 1 + .06 * math.exp(-((sec % 1) / .12)) * (sec > 0)
    with Cam(c, max(.02, k) * pl, x, y): c.new_path(); c.arc(x, y, r, 0, 7); c.set_source_rgba(*INK, .86); c.fill(); c.set_line_cap(cairo.LINE_CAP_BUTT); c.new_path(); c.arc(x, y, r - 9, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, .16); c.set_line_width(12); c.stroke(); c.new_path(); c.arc(x, y, r - 9, -math.pi / 2, -math.pi / 2 + 2 * math.pi * math.floor(s) / 60 + .001); c.set_source_rgb(*(EMBER if hot else SUN)); c.set_line_width(12); c.stroke(); text(c, str(int(s)), x, y + 19, 54, EMBER if hot else PAPER)

# ---------------- the tape ----------------
def tape37(c, x, y, s, rot=0.0, t=0.0, spin=0.0, lit=1.0, wet=0.0, full=.62, lab='FOR THE DARK'):
    """A cassette. Somebody has written on it by hand. s: its width; full: how much is on the left reel."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND)
    rr(c, -.5, -.32, 1.0, .64, .045); fill_stroke(c, q('E9DFC8'), .026, ink); rr(c, -.43, -.27, .86, .37, .03); fill_stroke(c, q('FFFDF4'), .016, ink); c.rectangle(-.43, -.055, .86, .055); fillc(c, q('F0463C')); c.rectangle(-.43, .0, .86, .03); fillc(c, q('F6A93C')); [line(c, [(-.38, -.145), (.38, -.145)], .006, q('9FB4D4'))]
    c.select_font_face('Gochi Hand'); text(c, lab, 0, -.125, .135, q('2A3F9E'), 'Gochi Hand'); rr(c, -.27, -.045, .54, .175, .085); fill_stroke(c, q('2A2438'), .018, ink)
    for k, f in ((-1, full), (1, 1 - full)):
        c.save(); rr(c, -.262, -.037, .524, .159, .078); c.clip(); c.new_path(); c.arc(k * .165, .042, .05 + .10 * f, 0, 7); fillc(c, q('6B4636')); c.restore(); c.new_path(); c.arc(k * .165, .042, .052, 0, 7); fill_stroke(c, q('FFFFFF'), .013, ink); [line(c, [(k * .165 + math.cos(b) * .050, .042 + math.sin(b) * .050), (k * .165 + math.cos(b) * .026, .042 + math.sin(b) * .026)], .013, ink) for b in [spin * t + i * math.pi / 3 for i in range(6)]]
    path(c, ('M', -.34, .32), ('L', -.29, .185), ('L', .29, .185), ('L', .34, .32), 'Z'); fill_stroke(c, q('D8CDB2'), .018, ink); [(c.new_path(), c.arc(a, b, .020, 0, 7), fillc(c, ink)) for a, b in ((-.46, -.28), (.46, -.28), (-.46, .28), (.46, .28), (-.17, .265), (.17, .265))]
    if wet > .02: [(oval(c, a, b + .06 * ((t * .5 + a) % 1), .016, .024), fillc(c, rgb('BFEFF4'), .9 * wet)) for a, b in ((-.40, -.10), (-.21, .20), (.05, -.22), (.30, .12), (.42, -.18), (.13, .22))]
    c.restore()
def deck37(c, x, y, s, t, on=1.0, spin=3.2, lit=.90, tape=True, eject=0.0, vu=1.0):
    """The radio in the dashboard, with a window one can see the tape through. s: its width."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND)
    rr(c, -.52, -.30, 1.04, .60, .045); fill_stroke(c, q('2B3140'), .022, ink); rr(c, -.485, -.265, .97, .53, .03); fill_stroke(c, q('3D4658'), .010, ink)
    rr(c, -.33, -.235, .66, .115, .018); fill_stroke(c, mix(q('231B1E'), rgb('FF9F2E'), .82 * on), .012, ink); [line(c, [(-.30 + .05 * i, -.215), (-.30 + .05 * i, -.19 - .02 * (i % 3 == 0))], .006, mix(q('4A3A34'), rgb('5A2608'), on)) for i in range(13)]; text(c, 'TAPE', -.225, -.138, .058, mix(q('4A3A34'), rgb('5A2608'), on)); R = random.Random(int(t * 9)); [(c.rectangle(-.10 + .034 * i, -.136 - .052 * h_, .022, .052 * h_), fillc(c, mix(q('4A3A34'), rgb('5A2608'), on))) for i in range(11) for h_ in [max(.15, vu * on * (.35 + .65 * R.random()) * (1 - .05 * i))]]
    rr(c, -.33, -.085, .66, .30, .02); fill_stroke(c, mix(q('151824'), rgb('6A3A12'), .55 * on), .016, ink)
    if tape: c.save(); rr(c, -.322, -.077, .644, .284, .016); c.clip(); glow(c, 0, .06, .42, rgb('FFB54A'), .75 * on); c.save(); c.translate(0, .066 - .25 * eject); c.scale(.60, .60); c.restore(); c.restore(); c.save(); rr(c, -.322, -.077 - .3 * (eject > .02), .644, .284 + .3 * (eject > .02), .016); c.clip(); tape37(c, 0, .070 - .26 * eject, .50, 0, t, spin * on, 1.0); c.restore()
    poly(c, [(-.31, -.07), (-.14, -.07), (-.24, .205), (-.31, .205)]); fillc(c, (1, 1, 1), .13)
    for k, a in ((-1, -2.2), (1, -.8)): c.new_path(); c.arc(k * .412, -.02, .058, 0, 7); fill_stroke(c, q('C9D2DE'), .014, ink); line(c, [(k * .412, -.02), (k * .412 + .042 * math.cos(a), -.02 + .042 * math.sin(a))], .014, ink)
    for k, lab in ((-1, ''), (1, '')): rr(c, k * .412 - .052, .10, .104, .085, .014); fill_stroke(c, q('8E98AA' if k < 0 else 'E8E2D4'), .012, ink)
    poly(c, [(.385, .150), (.439, .150), (.412, .118)]); fillc(c, ink); line(c, [(.387, .164), (.437, .164)], .010, ink); c.restore()

# ---------------- inside ----------------
def cabout37(c, t, P, lev, slope, x, y, w, h, light=0.0, lx=790):
    """What one sees through the side window: the far shore, the lake, and from the water line down the lake from within. lev: 0 at the sill, 1 at the top."""
    c.save(); rr(c, x, y, w, h, 110); c.clip(); put37(c, once37(('cabsky',), 1500, 900, lambda c_: (night37(c_, P, 1500, 480, 5, 0, 90), shoreline37(c_, P, 1500, 480, 6, 84), c_.rectangle(0, 480, 1500, 420), lgrad(c_, 0, 480, 0, 800, ((0, '123A4A'), (1, '0A2636'))), c_.fill())), -210, y - 250); 
    if light > .02: glow(c, lx, y + 214, 90, SUN, .8 * light); c.new_path(); c.arc(lx, y + 214, 6, 0, 7); fillc(c, SUN_L, light); [line(c, [(lx - 10 - 5 * i, y + 236 + 13 * i), (lx + 10 + 5 * i, y + 236 + 13 * i)], 4, SUN_L, .5 * light * (1 - i / 6)) for i in range(6)]
    [line(c, [(xx - 40, yy), (xx + 40, yy)], 4, rgb(P['edge']), .18) for xx, yy in [(x + (i * 173 + t * 14) % w, y + 262 + (i * 37) % 220) for i in range(12)]]
    yl = lambda xx: y + h * (1 - lev) + slope * (xx - x - w / 2) - waves37(xx, t * 1.6, 11); X = [x - 40 + (w + 80) * i / 40 for i in range(41)]; poly(c, [(q, yl(q)) for q in X] + [(x + w + 60, y + h + 200), (x - 60, y + h + 200)]); lgrad(c, 0, y + h * (1 - lev) - 60, 0, y + h + 60, ((0, '2C8A90', .94), (.35, '14525E', .96), (1, '072633', .98))); c.fill(); poly(c, [(q, yl(q)) for q in X], False); [(c.set_line_width(w_), c.set_source_rgba(*rgb('BFF4F0'), a_), c.stroke_preserve()) for w_, a_ in ((24, .16), (8, .95))]; c.new_path()
    R = random.Random(8); [bubble_(c, xx, yl(xx) + 14 + (h * lev + 60) * (1 - v), R.uniform(4, 10), .8 * (1 - v)) for i in range(9) for v in [(t * R.uniform(.5, 1.0) + R.random()) % 1] for xx in [x + 40 + (w - 80) * R.random()]]; c.restore(); return yl
WIN37 = (104, 400, 872, 600)
def cab37(c, t, lev=0.0, slope=-.07, open_=0.0, inn=0.0, crank=0.0, dash=1.0, light=0.0, him=None, spill=0.0, handle=True, P=None):
    """From the passenger's seat, looking at his window. lev: how high the lake stands on the glass; open_: how far the window is down; inn: water in the car, 0 to 1; crank: turns; him(c): he, in front of the window."""
    P = P or P37['night']; lit = .74; ink = mink(lit); q = lambda v: mt(v, lit); x, y, w, h = WIN37; c.rectangle(-400, -400, W + 800, H + 900); lgrad(c, 0, 200, 0, 1900, ((0, q('3E5C78')), (.42, q('35506A')), (1, q('1E3146')))); c.fill(); yl = cabout37(c, t, P, lev, slope, x, y, w, h, light)
    c.save(); rr(c, x, y, w, h, 110); c.clip(); gy = y + h * open_ - 6; c.rectangle(x - 10, gy, w + 20, h + 40); fillc(c, (.75, .95, 1), .10); poly(c, [(x + 120, gy), (x + 300, gy), (x + 60, y + h), (x - 60, y + h)]); fillc(c, (1, 1, 1), .10); poly(c, [(x + 600, gy), (x + 680, gy), (x + 460, y + h), (x + 380, y + h)]); fillc(c, (1, 1, 1), .07); (line(c, [(x - 10, gy), (x + w + 10, gy)], 13, rgb('D4F4FA'), .92) if open_ > .01 else None); c.restore()
    for wd, col in ((54, ink), (26, q('8FA8BC'))): rr(c, x, y, w, h, 110); c.set_source_rgb(*col); c.set_line_width(wd); c.stroke()
    rr(c, -120, y + h + 34, W + 240, 1100, 40); lgrad(c, 0, y + h, 0, 1900, ((0, q('9CC2D8')), (.30, q('7FA8C2')), (1, q('4A6C88')))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(16); c.stroke(); rr(c, 40, y + h + 120, 1000, 46, 20); fill_stroke(c, q('F0E6D0'), 12, ink); rr(c, 90, 1330, 520, 90, 40); fill_stroke(c, q('5E86A4'), 13, ink)
    if spill > .02: c.save(); c.rectangle(x + 40, y + h - 30, w - 80, 700); c.clip(); [(path(c, ('M', xx - w_, y + h - 20), ('C', xx - w_ * 1.1, y + h + 160, xx - w_ * .7, y + h + 330, xx - w_ * .9, 1600), ('L', xx + w_ * .9, 1600), ('C', xx + w_ * .8, y + h + 300, xx + w_ * 1.1, y + h + 150, xx + w_, y + h - 20), 'Z'), lgrad(c, 0, y + h, 0, 1600, ((0, 'A8ECEC', .9 * spill), (.5, '3FA4AC', .75 * spill), (1, '3FA4AC', .2 * spill))), c.fill()) for xx, w_ in ((x + 210 + 12 * math.sin(t * 5), 70), (x + 440 + 9 * math.sin(t * 6), 110), (x + 700 + 11 * math.sin(t * 4), 64))]; c.restore()
    glow(c, 1160, 1240, 720, rgb('FFAE52'), .34 * dash)
    if handle: hx, hy = 838, 1168; crankarm37(c, hx, hy, 118, crank, lit)
    if him: him(c)
    c.save(); c.translate(1064, 1520); c.scale(.62, 1); [(c.new_path(), c.arc(0, 0, 330, 0, 7), c.set_source_rgb(*k_), c.set_line_width(w_), c.stroke()) for w_, k_ in ((78, ink), (46, q('F0E6D0')))]; c.restore()
    if inn > .01: water37(c, t * 1.3, lerp(1980, 1470, inn), P, 9, a=.90, slope=slope * .8)
    return yl
def crankarm37(c, x, y, s, turn, lit=.8):
    """A window crank. turn: 1 is once around."""
    ink = mink(lit); q = lambda v: mt(v, lit); a = turn * 2 * math.pi - 2.2; hx, hy = x + math.cos(a) * s, y + math.sin(a) * s; c.new_path(); c.arc(x, y, s * .36, 0, 7); fill_stroke(c, q('B8C4D0'), s * .10, ink); line(c, [(x, y), (hx, hy)], s * .42, ink); line(c, [(x, y), (hx, hy)], s * .22, q('E4EAF0')); c.new_path(); c.arc(x, y, s * .15, 0, 7); fill_stroke(c, q('8E9CAC'), s * .07, ink); c.new_path(); c.arc(hx, hy, s * .30, 0, 7); fill_stroke(c, q('2B3140'), s * .10, ink); c.new_path(); c.arc(hx - s * .08, hy - s * .09, s * .08, 0, 7); fillc(c, (1, 1, 1), .5); return hx, hy
def him37(c, x, y, r, t, hand=None, hand2=None, **k):
    """Him at the wheel, without his backpack. hand: right mitten (his left arm hangs behind the picture)."""
    bust(c, x, y, r, t, hands=(None, None), pack=False, **{'halo': False, **k}); (sleeve(c, (x - r * .82, y + r * 1.75), hand2, r, 1) if hand2 else None); (sleeve(c, (x + r * .82, y + r * 1.75), hand, r, -1) if hand else None)
def dash37(c, t, sec, y0=0, wet=0.0, on=1.0, clock_=True, spin=3.2, eject=0.0, deckx=590, decky=900, decks=820):
    """The middle of the dashboard: the clock, the tape, a photo of nobody. wet: how far the water has come up."""
    P = P37['night']; lit = .78; ink = mink(lit); q = lambda v: mt(v, lit); c.rectangle(-400, -400, W + 800, H + 900); lgrad(c, 0, 0, 0, 480, ((0, '04101C'), (1, '0C2C3E'))); c.fill(); water37(c, t * 1.5, 330, P, 14, a=.95, slope=-.12); [(line(c, [(x, y), (x + 8, y + L_)], 7, rgb('BFF4F0'), .35)) for x, y, L_ in ((160, 60, 90), (380, 120, 70), (640, 40, 120), (900, 100, 80))]
    path(c, ('M', -200, 520), ('C', 100, 430, 900, 420, 1300, 500), ('L', 1300, 2300), ('L', -200, 2300), 'Z'); lgrad(c, 0, 440, 0, 1900, ((0, q('9CC2D8')), (.10, q('6E98B4')), (.4, q('4E7490')), (1, q('24384E')))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(18); c.stroke(); glow(c, deckx, decky, 760, rgb('FFAE52'), .40 * on); deck37(c, deckx, decky, decks, t, on, spin, .92, eject=eject)
    if clock_: clock37(c, 540, 600, 118, sec, .95)
    [(rr(c, 120 + 440 * i, 1210, 400, 150, 30), fill_stroke(c, q('2B3140'), 14, ink), [line(c, [(150 + 440 * i, 1246 + 26 * j), (490 + 440 * i, 1246 + 26 * j)], 9, q('5E7086')) for j in range(4)]) for i in range(2)]
    if wet > .01: water37(c, t * 1.3, lerp(1960, 1180, wet), P, 10, a=.90, slope=-.05)

# ---------------- outside ----------------
def lakebg37(c, t, P, hz=760, dx=0.0, seed=8):
    tod = 'night' if P['star'] > .5 else 'dawn'
    def f(c): night37(c, P, 1960, hz + 200, seed, 0, 170); c.translate(400, 200); c.save(); c.translate(-400, 0); shoreline37(c, P, 1960, hz, seed, 92, .6); c.restore(); c.rectangle(-400, hz, 1960, 1400); lgrad(c, 0, hz, 0, hz + 700, [(p, q) for p, q in zip((0, .3, 1), P['water'])]); c.fill(); R = random.Random(seed); [line(c, [(x, y), (x + 40 + 160 * v, y)], 2.5 + 5 * v, rgb(P['edge']), .16) for v in [R.random() ** 1.5 for _ in range(60)] for x, y in [(R.uniform(-380, 1500), hz + 16 + 600 * v)]]
    put37(c, once37(('lakebg', tod, hz, seed), 1960, 2360, f), -400 + dx, -200)
def spark37(c, x, y, a=1.0, t=0.0, hz=None):
    """The light on the other side, and what the water makes of it."""
    glow(c, x, y, 130, SUN, .80 * a); glow(c, x, y, 40, SUN_L, a); c.new_path(); c.arc(x, y, 7, 0, 7); fillc(c, (1, .97, .85), a); [line(c, [(x - 8 - 6 * i + 6 * math.sin(t * 3 + i), y + 34 + 20 * i), (x + 8 + 6 * i + 6 * math.sin(t * 3 + i), y + 34 + 20 * i)], 5, SUN_L, .55 * a * (1 - i / 9)) for i in range(9)]
def beams37(c, x, y, a, s, k=1.0, col='CFFFE0', spread=.16):
    """Headlights in the water."""
    for d in (-.02, .05): poly(c, [(x, y), (x + s * math.cos(a + d - spread), y + s * math.sin(a + d - spread)), (x + s * math.cos(a + d + spread), y + s * math.sin(a + d + spread))]); g = cairo.RadialGradient(x, y, 0, x, y, s); g.add_color_stop_rgba(0, *rgb('FFF6C8'), .75 * k); g.add_color_stop_rgba(.3, *rgb(col), .34 * k); g.add_color_stop_rgba(1, *rgb(col), 0); c.set_source(g); c.fill()
    glow(c, x, y, s * .22, rgb('FFF8D8'), .9 * k)
def floatcar37(c, x, y, s, t, tilt=.10, lights=1.0, driver=None, body=BODY, cabin_=.35, shade=.12, **k):
    """The car, turned about its middle. x, y: the middle of its body."""
    c.save(); c.translate(x, y); c.rotate(tilt); car(c, 0, s * .27, s, lights=lights, cabin=cabin_, cover=0, t=t, driver=driver, body=body, beam=False, antenna=True, shade=shade, **k); rr(c, -s * .345, -s * .215, s * .40, s * .012, s * .006); c.restore(); a = tilt; return (x + math.cos(a) * s * .46 - math.sin(a) * s * .04, y + math.sin(a) * s * .46 + math.cos(a) * s * .04)
def fish37(c, x, y, s, t=0.0, face=1, kind=0, mood=0.0, rot=0.0, lit=.9, arms=True):
    """Somebody who lives here. kind: 0 a bass, 1 a catfish, 2 a sunfish."""
    ink = mink(lit); A, B = (('7FA86A', 'E8EBC2'), ('7C6E8E', 'D9CBE0'), ('F0A84A', 'FFE6B0'))[kind]; q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * face, s); c.set_line_join(cairo.LINE_JOIN_ROUND); w = .10 * math.sin(t * 5 + kind)
    path(c, ('M', -.42, 0), ('C', -.60, -.10, -.72, -.26 + w, -.84, -.30 + w), ('C', -.76, -.08 + w, -.76, .08 + w, -.84, .30 + w), ('C', -.72, .26 + w, -.60, .10, -.42, 0), 'Z'); fill_stroke(c, q(A), .045, ink); path(c, ('M', -.18, -.24), ('C', -.08, -.44, .14, -.46, .24, -.26), 'Z'); fill_stroke(c, q(A), .045, ink)
    path(c, ('M', .56, .02), ('C', .48, -.22, .20, -.32, -.06, -.30), ('C', -.30, -.27, -.44, -.10, -.50, 0), ('C', -.44, .12, -.30, .27, -.06, .29), ('C', .22, .30, .48, .22, .56, .02), 'Z'); fill_stroke(c, q(A), .05, ink); c.save(); path(c, ('M', .54, .02), ('C', .46, -.20, .20, -.30, -.06, -.28), ('C', -.30, -.25, -.42, -.10, -.48, 0), ('C', -.42, .12, -.30, .25, -.06, .27), ('C', .22, .28, .46, .20, .54, .02), 'Z'); c.clip(); oval(c, .02, .26, .5, .16); fillc(c, q(B)); [(c.new_path(), c.arc(-.24 + .13 * i, -.06, .07, -1.1, 1.1), c.set_source_rgba(*ink, .35), c.set_line_width(.022), c.stroke()) for i in range(4)]; c.restore()
    c.new_path(); c.arc(.33, -.07, .085, 0, 7); fill_stroke(c, (1, 1, 1), .03, ink); c.new_path(); c.arc(.35, -.065, .042, 0, 7); fillc(c, ink); (line(c, [(.24, -.15), (.42, -.12)], .04, ink) if mood < 0 else None); c.new_path(); c.move_to(.40, .10); c.curve_to(.45, .08, .50, .08, .53, .05); c.set_source_rgb(*ink); c.set_line_width(.032); c.stroke(); ([(c.new_path(), c.move_to(.46, .10), c.curve_to(.56, .18 + j * .06, .60, .24 + j * .07, .54, .32 + j * .07), c.set_source_rgb(*ink), c.set_line_width(.026), c.stroke()) for j in (0, 1)] if kind == 1 else None)
    if arms: path(c, ('M', .10, .06), ('C', .02, .12, -.04, .24, .02, .30), ('C', .12, .28, .20, .18, .20, .08), 'Z'); fill_stroke(c, q(B), .035, ink)
    c.restore()
