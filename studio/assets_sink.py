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
 'night': dict(sky=('030818', '0A1C38', '1A4766'), far='0C2A3E', far2='081E32', water=('256F7E', '124256', '082436', '04101E'), edge='8FD8D8', lit=.72, star=1.0, ramp=('4A5C7C', '2B3A58', '182440'), grass='15383C'),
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

# ---------------- the lake leans on the door ----------------
def lean37(c, t, push=0.0, him=None):
    """Under water, next to the car: a door, and everybody who is leaning on it."""
    lit = .84; ink = mink(lit); q = lambda v: mt(v, lit); c.rectangle(-300, -300, W + 600, H + 600); lgrad(c, 0, 0, 0, H, ((0, '2C8A90'), (.4, '15586A'), (1, '062230'))); c.fill(); R = random.Random(5)
    for i in range(7): a = -.25 + .12 * i; poly(c, [(200 + 170 * i, -200), (300 + 170 * i, -200), (300 + 170 * i + 900 * a + 160, 2000), (200 + 170 * i + 900 * a, 2000)]); fillc(c, 'BFF4F0', .05)
    c.save(); c.translate(-7 * push, 0); rr(c, -420, 330, 1010, 1240, 90); fill_stroke(c, mt(BODY, lit), 24, ink); rr(c, -420, 1000, 1010, 60, 10); fillc(c, mix(mt(BODY, lit), INK, .22)); rr(c, -160, 420, 640, 470, 80); c.save(); c.clip(); c.rectangle(-300, 300, 900, 700); lgrad(c, 0, 400, 0, 900, ((0, q('4A5C6E')), (1, q('2C3C4E')))); c.fill(); glow(c, 160, 700, 420, rgb('FFC070'), .30); (him(c) if him else None); poly(c, [(-40, 380), (120, 380), (-140, 920), (-300, 920)]); fillc(c, (1, 1, 1), .12); c.restore(); rr(c, -160, 420, 640, 470, 80); c.set_source_rgb(*ink); c.set_line_width(24); c.stroke(); rr(c, 330, 1090, 190, 54, 24); fill_stroke(c, q('DCE4EC'), 14, ink); c.restore()
    for i, (x, y, s, kd, rot) in enumerate(((742, 560, 330, 0, -.42), (756, 840, 400, 1, -.32), (720, 1130, 300, 2, -.46))): b = 5 * math.sin(t * 2.2 + i * 1.7); fish37(c, x + b, y, s, t + i, 1, kd, -1 if kd == 1 else 0, rot, .96)
    [bubble_(c, x + 12 * math.sin(v * 9 + i), 1700 - 1500 * v, 7 + 9 * R.random(), .7) for i in range(13) for v in [(t * .22 + R.random()) % 1] for x in [R.uniform(560, 1060)]]
def flow37(c, x, y, k, n=4, s=1.0, col='EFFFFF'):
    """How hard it pushes."""
    for i in range(n): yy = y + (i - (n - 1) / 2) * 190 * s; z = out_back(clamp(k * 1.6 - .18 * i), 1.5); (c.save(), c.translate(x, yy), c.scale(max(.01, z), max(.01, z)), poly(c, [(110, -30), (0, -30), (0, -66), (-92, 0), (0, 66), (0, 30), (110, 30)]), c.set_line_join(cairo.LINE_JOIN_ROUND), fill_stroke(c, rgb(col), 13), c.restore()) if z > .02 else None

# ---------------- from above, and in the dark ----------------
def carTop37(c, x, y, s, rot=0.0, lit=.85, lights=1.0, body=BODY):
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if lights > .02:
        for k in (-1, 1): poly(c, [(k * .13, -.48), (k * .13 + k * .10 - .22, -1.6), (k * .13 + k * .10 + .22, -1.6)]); g = cairo.LinearGradient(0, -.48, 0, -1.6); g.add_color_stop_rgba(0, 1, .97, .76, .62 * lights); g.add_color_stop_rgba(1, .8, 1, .9, 0); c.set_source(g); c.fill()
    rr(c, -.21, -.5, .42, 1.0, .10); fill_stroke(c, mt(body, lit), .026, ink); rr(c, -.165, -.24, .33, .16, .04); fill_stroke(c, q('2C3C4E'), .016, ink); rr(c, -.16, .24, .32, .12, .03); fill_stroke(c, q('2C3C4E'), .016, ink); rr(c, -.165, -.07, .33, .30, .03); fill_stroke(c, mix(mt(body, lit), (1, 1, 1), .22), .012, ink); [(rr(c, k * .15 - .035, -.495, .07, .035, .01), fill_stroke(c, mix(q('8E97A4'), rgb('FFF6C8'), lights), .010, ink), rr(c, k * .15 - .035, .462, .07, .03, .01), fill_stroke(c, mix(q('7E2338'), rgb('FF4A4A'), lights), .010, ink)) for k in (-1, 1)]; c.restore()
def pond37(c, t, k=0.0):
    """The whole lake, and how small a car is."""
    P = P37['night']; c.rectangle(-300, -300, W + 600, H + 600); g = cairo.RadialGradient(560, 1220, 80, 560, 1220, 1150); g.add_color_stop_rgb(0, *rgb('1F6472')); g.add_color_stop_rgb(.5, *rgb('0E3B4E')); g.add_color_stop_rgb(1, *rgb('051A2A')); c.set_source(g); c.fill(); R = random.Random(9)
    for i in range(70): x, y, L_ = R.uniform(-60, W + 60), R.uniform(840, 1960), R.uniform(30, 120); q = .5 + .5 * math.sin(t * R.uniform(.7, 2) + i); line(c, [(x, y), (x + L_, y + 4)], 4, rgb(P['edge']), .16 * q)
    for i in range(4): v = (t * .32 + i / 4) % 1; oval(c, 560, 1220, 120 + 560 * v, 96 + 430 * v); c.set_source_rgba(*rgb(P['edge']), .42 * (1 - v)); c.set_line_width(9 - 6 * v); c.stroke()
    carTop37(c, 560, 1220, 330, .42 + .05 * math.sin(t * 1.1), .92)
def swim37(c, t, x, y, r, P, lev=1.55, dark=0.0, hand=None, hand2=None, look=(0, 0), mood='scared', glow_=1.0, front=True, **k):
    """Him in the water up to his chest, with nothing but the light of his own head. lev: the water line, in heads below its middle."""
    b = 7 * math.sin(t * 2.1); y += b; glow(c, x, y, r * 4.2, rgb('9FB4F2'), .34 * glow_); (sleeve(c, (x - r * .82, y + r * 1.75), hand2, r, 1) if hand2 and not front else None); bust(c, x, y, r, t, hands=(None, None), pack=False, mood=mood, look=look, halo=True, **k); w = water37(c, t, y + r * lev, P, 9, a=.93, glint=.6); oval(c, x, y + r * lev + 12, r * 2.0, r * .22); c.set_source_rgba(*rgb('DCEBFF'), .5); c.set_line_width(7); c.stroke(); soft(c, x, y + r * (lev + 1.3), r * 1.6, r * 1.0, rgb('C9D6FF'), .34 * glow_)
    if hand2 and front: sleeve(c, (x - r * .95, y + r * 1.62), hand2, r, 1)
    if hand: sleeve(c, (x + r * .95, y + r * 1.62), hand, r, -1)
    return w
def ribbon37(c, pts, t, w=20, col=RIB, a=1.0, amp=9, ink=True):
    """A long red ribbon on the water."""
    S = smooth37(pts, 9); S = [(x, y + amp * math.sin(i * .42 - t * 3.2) * min(1, i / 8, (len(S) - i) / 8)) for i, (x, y) in enumerate(S)]
    if ink: line(c, S, w * 1.75, INK, a)
    line(c, S, w, col, a); line(c, [(x, y - w * .22) for x, y in S], w * .22, mix(col, (1, 1, 1), .5), .7 * a); return S

# ---------------- on its way down ----------------
def deep37(c, t, y=900, tilt=.55, lights=1.0, x=520, s=620, deck=1.0, dark=0.0, bub=1.0, floor=None):
    """Under the lake: the car, with its lights on."""
    c.rectangle(-300, -300, W + 600, H + 600); lgrad(c, 0, 0, 0, H, ((0, mix(rgb('2C8A90'), rgb('0A2A3A'), dark)), (.35, mix(rgb('12495A'), rgb('061A28'), dark)), (1, '020A14'))); c.fill()
    if floor: path(c, ('M', -300, floor + 30), ('C', 100, floor - 20, 500, floor + 40, 800, floor), ('C', 1000, floor - 20, 1200, floor + 10, 1400, floor + 20), ('L', 1400, 2400), ('L', -300, 2400), 'Z'); lgrad(c, 0, floor, 0, floor + 500, ((0, '2A5A5E'), (1, '0A1E28'))); c.fill()
    ca, sa = math.cos(tilt), math.sin(tilt); fx, fy = x + ca * s * .46 - sa * s * .05, y + sa * s * .46 + ca * s * .05; beams37(c, fx, fy, tilt + .06, 1250, lights, spread=.19); R = random.Random(6)
    for i in range(46): X, Y = R.uniform(-40, W + 40), (R.uniform(0, H) + 26 * t * R.uniform(.4, 1)) % H; c.new_path(); c.arc(X, Y, R.uniform(1.5, 4), 0, 7); fillc(c, 'DFFFF0', .34)
    bx, by = x - ca * s * .47 - sa * s * .05, y - sa * s * .47 + ca * s * .05; glow(c, bx, by, 170, rgb('FF4A3A'), .55 * lights); c.save(); c.translate(x, y); c.rotate(tilt); glow(c, s * .05, -s * .08, s * .5, rgb('FFB454'), .42 * deck); car(c, 0, s * .27, s, lights=lights, cabin=.72 * deck, cover=0, t=t, body=BODY, beam=False, shade=.34); c.restore()
    if bub > .02: [bubble_(c, x + 60 + 34 * math.sin(v * 8 + i) + 70 * (R.random() - .5), y - 160 - (y + 100) * v, 8 + 20 * R.random(), .85 * bub * (1 - v * .4)) for i in range(16) for v in [(t * .42 + R.random()) % 1]]
    return fx, fy
def note37(c, x, y, s, k=0, col=PAPER, a=1.0, ink=True):
    """A note that has got into a bubble. k: 0 to 2, which one."""
    c.save(); c.translate(x, y); c.scale(s, s); c.new_path(); c.arc(0, 0, .5, 0, 7); c.set_source_rgba(.75, 1, .98, .20 * a); c.fill_preserve(); c.set_source_rgba(.90, 1, 1, .95 * a); c.set_line_width(.06); c.stroke(); c.new_path(); c.arc(-.24, -.26, .09, 0, 7); fillc(c, (1, 1, 1), a)
    for w, q in ((.16, INK), (.075, col)): line(c, [(.10, .16), (.10, -.22)], w, q, a); (line(c, [(.10, -.22), (.25, -.10)], w, q, a) if k % 2 else line(c, [(.10, -.22), (.27, -.24), (.27, -.12)], w, q, a))
    oval(c, 0, .17, .125, .095, -.3); fillc(c, INK, a); oval(c, 0, .17, .085, .060, -.3); fillc(c, col, a); c.restore()

# ---------------- the shore ----------------
def reeds37(c, t, x0, x1, y, h, P, n=22, seed=3):
    R = random.Random(seed); col = rgb('2E5A4E') if P['star'] else rgb('7C9A5E')
    for i in range(n): x = R.uniform(x0, x1); q = h * R.uniform(.6, 1.1); b = (6 + 5 * math.sin(t * 1.4 + x * .02)) * q / 200; c.new_path(); c.move_to(x, y); c.curve_to(x + b * .2, y - q * .4, x + b * .6, y - q * .7, x + b * 1.6, y - q); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*mix(col, INK, .35 * R.random())); c.set_line_width(max(4, h * .035)); c.stroke(); (rr(c, x + b * 1.4 - h * .035, y - q * 1.04, h * .07, h * .22, h * .035), fillc(c, mix(rgb('8A5A3A'), INK, .3 * P['star']))) if i % 3 == 0 else None
def post37(c, x, y, h, lit=.8, rib=1.0, t=0.0, tail=None):
    """The post at the boat ramp. rib: the ribbon that somebody has tied around it."""
    ink = mink(lit); w = h * .17; line(c, [(x, y), (x + h * .02, y - h)], w * 1.35, ink); line(c, [(x, y), (x + h * .02, y - h)], w, mt('9A7658', lit)); oval(c, x + h * .02, y - h, w * .52, w * .20); fill_stroke(c, mt('C79E78', lit), h * .025, ink); [line(c, [(x - w * .2 + w * .2 * i, y - h * (.2 + .18 * i)), (x - w * .16 + w * .2 * i, y - h * (.42 + .16 * i))], h * .014, ink, .5) for i in range(3)]
    if rib > .02: yy = y - h * .62; line(c, [(x - w * .62, yy + h * .02), (x + w * .66, yy - h * .02)], h * .085, INK); line(c, [(x - w * .60, yy + h * .02), (x + w * .64, yy - h * .02)], h * .052, RIB); bow(c, x + w * .1, yy, h * .36 * rib, t, .4, 1.0)
def ramp37(c, t, tod='night', hz=700, wl=1180):
    """The boat ramp: a slab of concrete that goes into the lake at the lower left."""
    P = P37[tod]
    def f(c):
        R = random.Random(12); night37(c, P, 1960, hz + 200, 21, 0, 170); c.translate(400, 200); c.save(); c.translate(-400, 0); shoreline37(c, P, 1960, hz, 5, 78, .6); c.restore(); c.rectangle(-400, hz, 1960, 1500); lgrad(c, 0, hz, 0, hz + 760, [(p, q) for p, q in zip((0, .3, 1), P['water'])]); c.fill(); [line(c, [(x, y), (x + 40 + 160 * v, y)], 2.5 + 5 * v, rgb(P['edge']), .16) for v in [R.random() ** 1.5 for _ in range(50)] for x, y in [(R.uniform(-380, 1500), hz + 16 + 600 * v)]]
        path(c, ('M', 1560, 860), ('C', 1240, 880, 1060, 930, 900, 1010), ('C', 720, 1100, 480, 1140, 200, 1240), ('C', 0, 1310, -200, 1360, -400, 1400), ('L', -400, 2200), ('L', 1560, 2200), 'Z'); lgrad(c, 0, 880, 0, 1700, ((0, P['grass']), (1, mix(rgb(P['grass']), INK, .45)))); c.fill(); path(c, ('M', 1560, 1010), ('C', 1300, 1040, 1050, 1080, 760, 1150), ('L', -60, 1330), ('L', 60, 2200), ('L', 1560, 2200), 'Z'); lgrad(c, 0, 1010, 0, 1900, ((0, P['ramp'][0]), (.5, P['ramp'][1]), (1, P['ramp'][2]))); c.fill()
        for i in range(12): u = i / 12; x0, y0 = lerp(1500, 20, u), lerp(1030, 1320, u); line(c, [(x0, y0), (x0 + 330 + 120 * u, y0 + 900)], 7, INK, .16)
        [line(c, [(x, y), (x + R.uniform(-8, 8), y - R.uniform(16, 40))], 5, mix(rgb(P['grass']), (1, 1, 1), .12)) for x, y in [(R.uniform(700, 1540), R.uniform(900, 1010)) for _ in range(80)]]
    put37(c, once37(('ramp', tod, hz), 1960, 2360, f), -400, -200); return P
def barefeet37(c, x, y, s, a=1.0, lift=0.0, col=(.03, .04, .10), edge='FFF3C9'):
    """Two bare feet and the ends of two legs, dark, with the light behind them (the one with the light, from below)."""
    for k in (-1, 1):
        X = x + k * s * .34; Y = y - lift * s * (k > 0); path(c, ('M', X - s * .13, Y - s * 1.5), ('L', X - s * .14, Y - s * .30), ('C', X - s * .20, Y - s * .10, X - s * .24, Y, X - s * .10, Y + s * .02), ('L', X + s * .20, Y + s * .02), ('C', X + s * .32, Y - s * .02, X + s * .22, Y - s * .16, X + s * .13, Y - s * .30), ('L', X + s * .13, Y - s * 1.5), 'Z'); fillc(c, col, a); c.set_line_join(cairo.LINE_JOIN_ROUND); path(c, ('M', X - s * .13, Y - s * 1.5), ('L', X - s * .14, Y - s * .30), ('C', X - s * .20, Y - s * .10, X - s * .24, Y, X - s * .10, Y + s * .02), ('L', X + s * .20, Y + s * .02), ('C', X + s * .32, Y - s * .02, X + s * .22, Y - s * .16, X + s * .13, Y - s * .30), ('L', X + s * .13, Y - s * 1.5)); c.set_source_rgba(*rgb(edge), .9 * a); c.set_line_width(s * .045); c.stroke(); [(c.new_path(), c.arc(X + s * (-.03 + .062 * i), Y + s * .005, s * (.050 - .004 * i), 0, 7), c.set_source_rgba(*col, a), c.fill_preserve(), c.set_source_rgba(*rgb(edge), .8 * a), c.set_line_width(s * .022), c.stroke()) for i in range(5)]

# ---------------- morning ----------------
def towtruck37(c, x, y, s, t=0.0, lit=1.0):
    """A tow truck from the side, looking to the right, its arm at the left. Returns the end of the arm."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); lw = .016
    rr(c, -.46, -.27, .92, .13, .02); fill_stroke(c, q('F0A93C'), lw, ink); path(c, ('M', .10, -.26), ('L', .10, -.56), ('C', .10, -.60, .13, -.62, .17, -.62), ('L', .33, -.62), ('C', .37, -.62, .39, -.60, .41, -.56), ('L', .47, -.40), ('C', .50, -.38, .52, -.36, .52, -.32), ('L', .52, -.14), ('L', .10, -.14), 'Z'); fill_stroke(c, q('F0A93C'), lw, ink); path(c, ('M', .15, -.40), ('L', .15, -.56), ('L', .34, -.56), ('L', .42, -.40), 'Z'); fill_stroke(c, q('CDEBF4'), lw, ink); rr(c, .16, -.67, .16, .05, .02); fill_stroke(c, mix(q('C96A00'), rgb('FFD45A'), .5 + .5 * math.sin(t * 11)), lw * .8, ink)
    line(c, [(.02, -.26), (-.50, -.66)], .065, ink); line(c, [(.02, -.26), (-.50, -.66)], .038, q('DCE4EC')); line(c, [(-.18, -.26), (-.24, -.46)], .05, ink); line(c, [(-.18, -.26), (-.24, -.46)], .026, q('DCE4EC')); [(c.new_path(), c.arc(wx, -.10, .10, 0, 7), fill_stroke(c, q('2A2C42'), lw, ink), c.new_path(), c.arc(wx, -.10, .045, 0, 7), fill_stroke(c, q('C9D0DE'), lw * .8, ink)) for wx in (-.30, .34)]; text(c, 'TOW', .28, -.21, .085, INK); c.restore(); return x - s * .50, y - s * .66
def drain37(c, x, y, w, h, t, a=1.0):
    """Water that runs out of a car."""
    path(c, ('M', x - w * .5, y), ('C', x - w * .62, y + h * .4, x - w * .7, y + h * .8, x - w * .9, y + h), ('L', x + w * .7, y + h), ('C', x + w * .6, y + h * .7, x + w * .55, y + h * .3, x + w * .5, y), 'Z'); lgrad(c, 0, y, 0, y + h, ((0, 'F2FFFF', .95 * a), (1, '9FD8E4', .55 * a))); c.fill(); R = random.Random(3); [line(c, [(x + dx, y + h * v), (x + dx * 1.1, y + h * min(1, v + .18))], 6, (1, 1, 1), .8 * a) for dx in [R.uniform(-.4, .4) * w for _ in range(9)] for v in [(t * 1.7 + R.random()) % 1]]
def diver37(c, x, y, r, t=0.0, look=(0, 0), hand=None, hand2=None, blink=0.0, lit=1.0, up=1.0):
    """The diver of the county, waist up, with her mask pushed up."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = r * .115; suit = q('2B3140'); a = ((x - r * .9, y + r * 1.75), (x + r * .9, y + r * 1.75)); (sleeve(c, a[0], hand2, r, 1, suit, q('4A5670')) if hand2 else None)
    path(c, ('M', x - r * 1.24, y + r * 9), ('C', x - r * 1.28, y + r * 1.9, x - r * 1.06, y + r * 1.16, x, y + r * 1.02), ('C', x + r * 1.06, y + r * 1.16, x + r * 1.28, y + r * 1.9, x + r * 1.24, y + r * 9), 'Z'); fill_stroke(c, suit, lw, ink); [line(c, [(x + k * r * .55, y + r * 1.25), (x + k * r * .62, y + r * 9)], r * .16, q('F0A93C')) for k in (-1, 1)]; rr(c, x - r * .62, y + r * 2.3, r * 1.24, r * .44, r * .08); fill_stroke(c, q('F0A93C'), lw * .7, ink); text(c, 'DIVE TEAM', x, y + r * 2.62, r * .235, INK)
    c.new_path(); c.arc(x, y, r * 1.10, 0, 7); fill_stroke(c, suit, lw, ink); oval(c, x, y + r * .12, r * .80, r * .84); fill_stroke(c, q('B87A54'), lw * .8, ink); lx, ly = look[0] * r * .12, look[1] * r * .10
    for k in (-1, 1): px, py = x + k * r * .32 + lx, y + r * .06 + ly; ((oval(c, px, py, r * .10, r * .145), fillc(c, ink), c.new_path(), c.arc(px + r * .035, py - r * .05, r * .036, 0, 7), fillc(c, (1, 1, 1))) if blink < .5 else line(c, [(px - r * .11, py), (px + r * .11, py)], r * .07, ink)); line(c, [(px - r * .14, py - r * .26), (px + r * .14, py - r * .27)], r * .065, q('3A2A28')); oval(c, x + k * r * .50 + lx * .5, y + r * .36, r * .12, r * .075); fillc(c, 'E8735A', .45)
    c.new_path(); c.arc(x + lx * 1.2, y + r * .42 + ly, r * .20, .15 * math.pi, .85 * math.pi); c.set_source_rgb(*ink); c.set_line_width(r * .075); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); my = y - r * .62 * up; rr(c, x - r * .84, my - r * .34, r * 1.68, r * .58, r * .24); fill_stroke(c, q('F0463C'), lw * .8, ink); rr(c, x - r * .66, my - r * .22, r * 1.32, r * .34, r * .15); fill_stroke(c, q('BFEAF4'), lw * .6, ink); line(c, [(x - r * .42, my - r * .12), (x - r * .20, my - r * .12)], r * .06, (1, 1, 1))
    if hand: sleeve(c, a[1], hand, r, -1, suit, q('4A5670'))

# ---------------- the room ----------------
def recorder37(c, x, y, s, t=0.0, press=0.0, spin=0.0, lit=.9, lamp_=1.0, tape=True):
    """A flat cassette recorder with five keys, a speaker and a handle. press: the PLAY key."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); rr(c, -.36, -.68, .72, .20, .08); c.set_source_rgb(*ink); c.set_line_width(.085); c.stroke_preserve(); c.set_source_rgb(*q('C9D0DE')); c.set_line_width(.045); c.stroke()
    rr(c, -.52, -.54, 1.04, 1.08, .07); fill_stroke(c, q('E8705A'), .024, ink); rr(c, -.47, -.49, .94, .98, .05); fill_stroke(c, q('F4DFC4'), .012, ink); rr(c, -.38, -.42, .76, .44, .03); fill_stroke(c, mix(q('3A3140'), rgb('6A4A2A'), .4 * lamp_), .018, ink)
    if tape: tape37(c, 0, -.20, .62, 0, t, spin, lit + .08)
    poly(c, [(-.36, -.40), (-.18, -.40), (-.28, .0), (-.36, .0)]); fillc(c, (1, 1, 1), .16); [(c.new_path(), c.arc(-.33 + .066 * i, .10 + .056 * j, .014, 0, 7), fillc(c, ink)) for i in range(6) for j in range(4)]; c.new_path(); c.arc(.33, .13, .05, 0, 7); fill_stroke(c, q('8E98AA'), .014, ink); c.new_path(); c.arc(.33, .24, .022, 0, 7); fill_stroke(c, mix(q('6A2A2A'), rgb('FF4A3A'), lamp_ * (spin > 0)), .010, ink)
    for i in range(5): yy = .33 + (.030 * press if i == 2 else 0); rr(c, -.42 + .17 * i, yy, .155, .125, .015); fill_stroke(c, q('2B3140' if i != 2 else 'FFC23D'), .016, ink); (poly(c, [(-.375 + .17 * i, yy + .032), (-.375 + .17 * i, yy + .092), (-.325 + .17 * i, yy + .062)]), fillc(c, INK)) if i == 2 else line(c, [(-.38 + .17 * i, yy + .062), (-.33 + .17 * i, yy + .062)], .014, q('DCE4EC'))
    c.restore()
def _room(c):
    w, h = 1560, 2360; c.translate(240, 220); c.rectangle(-240, -220, w, h); lgrad(c, 0, 0, 900, 1500, ((0, '232A5C'), (.6, '323C78'), (1, '262E62'))); c.fill(); R = random.Random(4); [(c.new_path(), [c.line_to(x + (15 if i % 2 == 0 else 6) * math.cos(-math.pi / 2 + i * math.pi / 5), y + (15 if i % 2 == 0 else 6) * math.sin(-math.pi / 2 + i * math.pi / 5)) for i in range(10)], c.close_path(), fillc(c, '55619E', .55)) for j in range(9) for k in range(10) for x, y in [(-200 + 160 * k + 80 * (j % 2), 290 + 130 * j)]]; c.rectangle(-240, 1560, w, 700); fillc(c, '1A1E48'); c.rectangle(-240, 1530, w, 40); fillc(c, '45508E')
def room37(c, t, moon=1.0, wx=560, wy=700, wr=290, look=0.0, open_=0.0, blink=0.0, smile=0.0):
    """A bedroom with a round window, and in the window the moon."""
    put37(c, once37(('room',), 1560, 2360, _room), -240, -220); ink = mink(.8); c.save(); c.new_path(); c.arc(wx, wy, wr, 0, 7); c.clip(); c.rectangle(wx - 400, wy - 400, 800, 800); lgrad(c, 0, wy - wr, 0, wy + wr, ((0, '0A1440'), (1, '2C4C92'))); c.fill(); R = random.Random(5); [(c.new_path(), c.arc(wx + R.uniform(-wr, wr), wy + R.uniform(-wr, wr), R.uniform(1.5, 4), 0, 7), fillc(c, (1, 1, 1), .8)) for _ in range(26)]; (moon25(c, wx + 30, wy - 10, wr * .52, t, look, 0, open_, (0, .6), blink, 1.0, 0, smile, 1.0) if moon > .02 else None); c.restore()
    for w_, col in ((58, ink), (32, mt('F4E9DC', .86))): c.new_path(); c.arc(wx, wy, wr + 14, 0, 7); c.set_source_rgb(*col); c.set_line_width(w_); c.stroke()
    for a, b in (((wx, wy - wr), (wx, wy + wr)), ((wx - wr, wy), (wx + wr, wy))): line(c, [a, b], 28, ink); line(c, [a, b], 12, mt('F4E9DC', .86))
    if moon > .02: poly(c, [(wx - wr * .7, wy + wr * .8), (wx + wr * .7, wy + wr * .8), (wx + wr * .2, 1960), (wx - wr * 2.0, 1960)]); fillc(c, 'CFDAFF', .10 * moon)
def stand37(c, x, y, w, lit=.86): ink = mink(lit); q = lambda v: mt(v, lit); rr(c, x - w * .46, y, w * .92, 700, 14); fill_stroke(c, q('A8704E'), 14, ink); rr(c, x - w * .36, y + 90, w * .72, 150, 14); fill_stroke(c, q('C58A62'), 12, ink); c.new_path(); c.arc(x, y + 165, 20, 0, 7); fill_stroke(c, q('FFC23D'), 9, ink); rr(c, x - w * .54, y - 30, w * 1.08, 60, 20); fill_stroke(c, q('C58A62'), 14, ink)
def washing37(c, t, tapex=560, P=None):
    """Everything that was in the lake, in the sun: a jacket, one sock, a cap, and a tape."""
    P = P or P37['dawn']; c.rectangle(-300, -300, W + 600, H + 600); lgrad(c, 0, 0, 0, 1300, ((0, '5FA4DC'), (.6, 'A9D8F0'), (1, 'FFF0D0'))); c.fill(); R = random.Random(3); [([oval(c, x + dx, y + dy, a, b) or fillc(c, (1, 1, 1), .8) for dx, dy, a, b in ((0, 0, 120, 44), (-70, 14, 80, 32), (76, 12, 90, 34), (10, -26, 70, 40))]) for x, y in ((210 + 8 * t, 520), (860 + 6 * t, 640))]; path(c, ('M', -300, 1360), ('C', 200, 1280, 700, 1300, 1400, 1370), ('L', 1400, 2300), ('L', -300, 2300), 'Z'); lgrad(c, 0, 1290, 0, 1900, ((0, '9CCB6E'), (1, '4E8E54'))); c.fill()
    sw = 8 * math.sin(t * 1.5); f = lambda x: 760 + 46 * math.sin(math.pi * clamp((x + 100) / 1280)) + sw * .3; line(c, [(x, f(x)) for x in range(-100, 1201, 40)], 13, INK); line(c, [(x, f(x)) for x in range(-100, 1201, 40)], 6, PAPER)
    def peg(x, y): rr(c, x - 9, y - 26, 18, 60, 7); fill_stroke(c, rgb('F0C27A'), 7, INK)
    a = .05 * math.sin(t * 1.7); c.save(); c.translate(190, f(190)); c.rotate(a); path(c, ('M', -120, 6), ('L', 120, 6), ('L', 196, 210), ('L', 132, 240), ('L', 104, 150), ('L', 104, 420), ('L', -104, 420), ('L', -104, 150), ('L', -132, 240), ('L', -196, 210), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, TEAL, 15, INK); line(c, [(0, 10), (0, 414)], 8, INK, .5); c.restore(); peg(90, f(90)); peg(290, f(290)); c.save(); c.translate(930, f(930)); c.rotate(-a * 1.6); path(c, ('M', -40, 4), ('L', 40, 4), ('L', 40, 150), ('C', 44, 180, 130, 180, 134, 214), ('C', 130, 250, 20, 250, -10, 236), ('C', -40, 220, -42, 180, -40, 150), 'Z'); fill_stroke(c, rgb('F6E9D8'), 13, INK); c.rectangle(-36, 22, 72, 22); fillc(c, EMBER); c.restore(); peg(930, f(930)); return f(tapex)
