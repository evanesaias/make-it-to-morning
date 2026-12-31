"""Set pieces for Night 53 (two boots stick out of the snow, and everybody thinks that is only Gary). A ski slope in the Cascades at four times of day (`slope53`: late afternoon, dusk, night, sunrise) with a fir that carries half a winter (`fir53`), and the same place cut open, with the hole that nobody sees (`cut53`).
Two yellow ski boots, soles up (`boots53`, with or without a red bow), a board with any words (`sign53`), Gary, the dummy, head first in the snow, on a sled or by the stove (`ghead53`, `gary53`), the woman from the ski patrol (`phead53`, `patrol53`), people who ski past and wave (`skier53`, with a helmet, a banana, a dinosaur and somebody's grandmother), a rescue sled (`sled53`), a hut from outside and inside (`hut53`, `warm53`), a mountainside from the side for a long way up (`climb53`), what a light looks like from in there (`inside53`), a tally (`list53`)."""
import rig
from assets_walk import *
from assets_poles import folk26, face26, SKIN
from assets_shell import lamp46
from assets_dud import rrect_
from assets_search import shovel18
from assets_cave import soundword

HZ53 = 1010      # where the snow begins, at the tree
TOD53 = {
 'day': dict(sky=(('3D8FE0', 0), ('8CC8F4', .50), ('FFF0D2', 1)), peak=('B9CFF0', '8FA9DC', 'FFFFFF'), hill=('DDEBFF', '9DB9E8'), snow=('FFFFFF', 'D6E6FC', '9FBCEC'), fir=('2F7A63', '1F5A50'), load=('FFFFFF', 'BCD2F6'), lit=1.0, ink='1B2250', star=0),
 'dusk': dict(sky=(('26287A', 0), ('8C4AA4', .45), ('F2738E', .80), ('FFB886', 1)), peak=('7E5AB0', '5A448E', 'F4A8C0'), hill=('B98AD0', '6E5AB4'), snow=('F6CFE2', 'A892E0', '5C58B8'), fir=('2A4A78', '1E3460'), load=('F2C8E4', '9A86DA'), lit=.74, ink='17184A', star=0),
 'night': dict(sky=(('050926', 0), ('0F1C5C', .50), ('2C4AA6', 1)), peak=('2A3F90', '1C2C6E', '6E8AE0'), hill=('4A63BE', '26398A'), snow=('A6BCF8', '566ECC', '1C2A78'), fir=('1A2F6E', '122254'), load=('90A8F2', '4E66C6'), lit=.55, ink='0A1034', star=1),
 'sun': dict(sky=(('6E8CE4', 0), ('F6A0B4', .55), ('FFDB9C', .85), ('FFF2C8', 1)), peak=('D9A6C8', 'B084B8', 'FFF0DC'), hill=('FFDCC8', 'D8A6CC'), snow=('FFF8EE', 'FFDCC8', 'C8A8E4'), fir=('3C7464', '2A5A58'), load=('FFFDF6', 'FFCFC0'), lit=.96, ink='3A2450', star=0),
}
YB, RIBN = 'FFC52E', 'F0283C'
# ---------------- the mountain ----------------
def _slope53(tod):
    T = TOD53[tod]
    def d(g):
        G = cairo.LinearGradient(0, 0, 0, HZ53 - 120); [G.add_color_stop_rgb(p, *rgb(q)) for q, p in T['sky']]; g.set_source(G); g.paint(); R = random.Random(53); W_ = 1720; sky_ = True
        if T['star']: [(g.new_path(), g.arc(R.uniform(0, W_), 700 * R.random() ** 1.3 + 12, R.uniform(1, 3.1), 0, 7), fillc(g, (1, 1, 1), R.uniform(.25, .95))) for _ in range(150)]
        g.translate(220, 0)
        for (x, h, w, sd) in ((230, 430, 420, 1), (900, 520, 520, 2), (1330, 380, 380, 3), (560, 330, 380, 4), (-190, 380, 330, 5)):      # peaks
            y0 = 760; r = random.Random(sd); L_ = [(x - w * (1 - u) + r.uniform(-12, 12), y0 - h * u ** 1.12 + r.uniform(-10, 10)) for u in [i / 6 for i in range(7)]]; Q_ = [(x + w * u + r.uniform(-12, 12), y0 - h * (1 - u) ** 1.12 + r.uniform(-10, 10)) for u in [i / 6 for i in range(1, 7)]]; poly(g, L_ + Q_); fillc(g, T['peak'][0]); poly(g, [L_[-1]] + Q_ + [(x + w * .10, y0)]); fillc(g, T['peak'][1]); top = L_[-1]; c1 = [(lerp(top[0], L_[3][0], .8), lerp(top[1], L_[3][1], .62)), (x - w * .12, y0 - h * .70), (x - w * .02, y0 - h * .60), (x + w * .09, y0 - h * .73), (lerp(top[0], Q_[2][0], .8), lerp(top[1], Q_[2][1], .60))]; poly(g, [top] + c1); fillc(g, T['peak'][2], .92)
        ph = [R.uniform(0, 6) for _ in range(3)]; Y = lambda x: 742 + .10 * (x - 200) * .9 - 26 * math.sin(x / 210 + ph[0]) - 12 * math.sin(x / 83 + ph[1]); P = [(-240, 1300)] + [(x, Y(x)) for x in range(-240, W_ + 30, 20)] + [(W_ + 20, 1300)]; poly(g, P); lgrad(g, 0, 640, 0, 1040, ((0, T['hill'][0]), (1, T['hill'][1]))); g.fill()
        for i in range(92): x = R.uniform(-240, W_ + 20); dy = 14 + 230 * R.random() ** 1.6; s = 40 + dy * .52; pine(g, x, Y(x) + dy, s * R.uniform(.8, 1.2), mix(rgb(T['fir'][1]), rgb(T['hill'][1]), .55 - .40 * dy / 244), i)
        for i in range(-1, 5):      # an old lift
            x = 210 + 330 * i; y = Y(x) + 60 + 12 * i; h = 170 + 26 * i; line(g, [(x, y), (x, y - h)], 11, rgb(T['ink']), .85); line(g, [(x - 34, y - h), (x + 34, y - h)], 10, rgb(T['ink']), .85)
        Z = lambda x: HZ53 - 34 + 22 * math.sin(x / 260 + 1.2) + 8 * math.sin(x / 91); P = [(-240, 2200)] + [(x, Z(x)) for x in range(-240, W_ + 30, 20)] + [(W_ + 20, 2200)]; poly(g, P); lgrad(g, 0, HZ53 - 60, 0, 1920, ((0, T['snow'][0]), (.35, T['snow'][1]), (1, T['snow'][2]))); g.fill()
        for i in range(24): y = HZ53 + 20 + i * i * 1.55; x = R.uniform(-360, W_); l_ = R.uniform(170, 420); g.set_line_cap(cairo.LINE_CAP_ROUND); g.set_source_rgba(1, 1, 1, .34 if tod != 'night' else .16); g.set_line_width(4 + i * .7); g.move_to(x, y); g.curve_to(x + l_ * .3, y - 18, x + l_ * .7, y - 14, x + l_, y + 6); g.stroke()
    return tex49('sl' + tod, 1940, 2100, d)
def _rope53(x): i = max(-1, min(3, int((x - 210) // 330))); a, b = 210 + 330 * i, 540 + 330 * i; Y = lambda q: 742 + .09 * (q - 200) + 60 + 12 * ((q - 210) / 330) - 170 - 26 * ((q - 210) / 330); u = (x - a) / 330; return Y(x) + 26 * 4 * u * (1 - u) * (0 <= u <= 1) - 10
def slope53(c, t=0.0, tod='day', dx=0.0, lift=True, sun=None, moon_=None):
    """The slope. lift: small empty chairs go by far away (at night they hang still)."""
    c.set_source_surface(_slope53(tod), -430 + dx, 0); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint(); T = TOD53[tod]
    if moon_: moon(c, *moon_)
    if sun: sun_(c, *sun, t, 1.0)
    if lift: P = [(x - 210 + dx, _rope53(x)) for x in range(-430, 1700, 30)]; line(c, P, 4, rgb(T['ink']), .75); [(line(c, [(X, Y_), (X, Y_ + 34)], 4, rgb(T['ink']), .8), line(c, [(X - 15, Y_ + 34), (X + 15, Y_ + 34)], 9, rgb(T['ink']), .9), line(c, [(X - 15, Y_ + 34), (X - 15, Y_ + 14)], 5, rgb(T['ink']), .9)) for X, Y_ in [(x - 210 + dx, _rope53(x)) for x in [((i * 150 + (t * 26 if tod in ('day', 'sun') else 40)) % 1950 - 420) for i in range(13)]]]
def _fir53(tod, s, seed, cutaway=False):
    T = TOD53[tod]; W_, H_ = int(s * 1.02), int(s * 1.10)
    def d(g):
        x, y = W_ / 2, s * 1.04; R = random.Random(seed); ink = rgb(T['ink']); n = 8; g.set_line_join(cairo.LINE_JOIN_ROUND); line(g, [(x, y), (x, y - s * .5)], s * .075, ink); line(g, [(x, y), (x, y - s * .5)], s * .055, mt('6E4A3C', T['lit']))
        for i in range(n):
            u = i / (n - 1); ty = y - s * (.10 + .77 * u); w = s * (.42 * (1 - u) ** .86 + .050); h = s * (.215 - .085 * u); k = 7 - int(u * 3); low = [(x - w + 2 * w * j / (2 * k), ty + (h * .20 if j % 2 else -h * .02) + h * .10 * (1 - abs(j / k - 1)) + R.uniform(-.02, .02) * h) for j in range(2 * k + 1)]
            poly(g, low + [(x + w * .24, ty - h), (x - w * .24, ty - h)]); fs48(g, mix(rgb(T['fir'][0]), rgb(T['fir'][1]), .55 * (i % 2)), s * .010, ink)
            m = 5 - int(u * 2); X = [x - w * .93 + 1.86 * w * j / m for j in range(m + 1)]; lob = [h * R.uniform(.24, .44) for _ in range(m)]; g.new_path(); g.move_to(X[0], ty - h * .22)      # the snow on it
            for j in range(m): g.curve_to(X[j] + (X[j + 1] - X[j]) * .10, ty - h * .22 + lob[j] * 1.15, X[j] + (X[j + 1] - X[j]) * .90, ty - h * .22 + lob[j] * 1.15, X[j + 1], ty - h * .22 - (0 if j == m - 1 else h * .06))
            g.curve_to(x + w * .86, ty - h * .72, x + w * .34, ty - h * 1.02, x, ty - h * 1.22); g.curve_to(x - w * .34, ty - h * 1.02, x - w * .86, ty - h * .72, X[0], ty - h * .22); g.close_path(); sh_ = g.copy_path(); fs48(g, T['load'][0], s * .010, ink); g.save(); g.new_path(); g.append_path(sh_); g.clip(); lgrad(g, x - w * .2, 0, x + w, 0, ((0, T['load'][1], 0), (1, T['load'][1], .95))); g.paint(); g.restore()
        g.new_path(); g.arc(x, y - s * 1.005, s * .030, 0, 7); fs48(g, T['load'][0], s * .010, ink)
    return tex49(f'fir{tod}{int(s)}{seed}', W_, H_, d)
def fir53(c, x, y, s, tod='day', seed=1, sway=0.0):
    """A fir that carries half a winter. x, y: where the trunk goes into the snow; s: how tall."""
    q = _fir53(tod, s, seed); c.save(); c.translate(x, y); c.transform(cairo.Matrix(1, 0, sway * .02, 1, 0, 0)); c.set_source_surface(q, -q.get_width() / 2, -s * 1.04); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint(); c.restore()
def drift53(c, y, tod='day', x0=-60, x1=1140, amp=22, seed=1, lw=0, bump=None, col=None):
    """Snow in front of things. bump: (x, height, width) of a heap."""
    T = TOD53[tod]; ph = seed * 1.7; Y = lambda x: y + amp * math.sin(x / 190 + ph) + amp * .4 * math.sin(x / 67 + ph * 2) - (bump[1] * math.exp(-((x - bump[0]) / bump[2]) ** 2) if bump else 0); P = [(x0, 2100)] + [(x, Y(x)) for x in range(int(x0), int(x1) + 20, 18)] + [(x1, 2100)]; poly(c, P); a = col or T['snow']; lgrad(c, 0, y - 60, 0, y + 900, ((0, a[0]), (.28, a[1]), (1, a[2]))); c.fill(); line(c, P[1:-1], 7, (1, 1, 1), .85 if tod != 'night' else .40)
def bow53(c, x, y, s, t, lit=1.0): bow(c, x, y, s, t, .5, lit, mink(lit))
# ---------------- two boots ----------------
def skiboot53(c, s, lit=1.0, col=YB, k=1):
    """One ski boot from the side, its sole at 0, 0; s: how tall. k: which way its toe points."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.scale(s * k, s); c.set_line_join(cairo.LINE_JOIN_ROUND); path(c, ('M', -.30, -.98), ('C', -.36, -.60, -.44, -.36, -.42, -.12), ('L', .66, -.12), ('C', .74, -.30, .60, -.42, .36, -.48), ('C', .24, -.56, .26, -.80, .24, -1.0), 'Z'); fs48(c, q(col), .055, ink); path(c, ('M', -.30, -.98), ('C', -.33, -.80, -.36, -.62, -.38, -.52), ('L', .30, -.56), ('C', .24, -.70, .25, -.84, .24, -1.0), 'Z'); fs48(c, q(mix(rgb(col), (1, 1, 1), .38)), .045, ink)
    rr(c, -.50, -.14, 1.30, .15, .04); fs48(c, q('3A3F62'), .05, ink); [line(c, [(-.02, y_), (.34 + dx, y_ + .02)], .075, ink) or line(c, [(-.02, y_), (.34 + dx, y_ + .02)], .035, q('E8ECFF')) for y_, dx in ((-.88, -.06), (-.68, -.04), (-.40, .14), (-.27, .22))]; rr(c, -.36, -1.10, .66, .15, .06); fs48(c, q('3A3F62'), .05, ink); c.restore()
def boots53(c, x, y, s, t=0.0, lit=1.0, bow_=1.0, wig=0.0, pants='C8372E', deep=0.0, legs=.55, ski=True):
    """Two boots, soles up. x, y: where the legs go into the snow; s: how tall a boot is. bow_: the red bow on the left one; wig: somebody in there moves a foot."""
    ink = mink(lit)
    if ski: c.save(); c.translate(x + s * 1.02, y + s * .10); c.rotate(.20); rr(c, -s * .09, -s * 2.05, s * .18, s * 2.2, s * .08); fs48(c, mt('2FB5A8', lit), s * .04, ink); line(c, [(0, -s * 1.8), (0, 0)], s * .035, mt('FFF6E9', lit), .8); [line(c, [(-s * .08, -s * (1.62 - .1 * i)), (s * .08, -s * (1.62 - .1 * i))], s * .03, mt('F0283C', lit)) for i in range(3)]; c.restore()
    for i, (dx, a, k, h) in enumerate(((.34, .13, 1, .86), (-.34, -.10, 1, 1.0))):
        w = wig * .10 * math.sin(t * 9 + i); X, Y = x + dx * s, y - s * (legs * h) * (1 - deep); c.save(); c.translate(X, Y); c.rotate(a + w); line(c, [(0, s * .2), (-s * .02 * i, s * 1.1)], s * .46, ink); line(c, [(0, s * .2), (-s * .02 * i, s * 1.1)], s * .36, mt(pants, lit)); c.translate(0, -s * .98); c.rotate(math.pi); skiboot53(c, s, lit, YB, -k); c.restore()
        if i == 1 and bow_ > .02: a_ = a + w; bx, by = -.03 * s, -s * .30; bow53(c, X + bx * math.cos(a_) - by * math.sin(a_), Y + bx * math.sin(a_) + by * math.cos(a_), s * .40 * bow_, t, min(1, lit + .15))
def sign53(c, x, y, s, words=('THIS IS', 'ONLY GARY'), small=("DIG HIM OUT!", "IT'S PRACTICE."), lit=1.0, tod='day', more='', k=1.0, tilt=0.0, wet=0.0):
    """A board on a post. x, y: the snow at its post; s: how wide the board is. more: a word that somebody has painted below; k: how much of it is there."""
    ink = mink(lit); q = lambda v: mt(v, lit); T = TOD53[tod]; c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); line(c, [(0, 0), (0, -1.0)], .105, ink); line(c, [(0, 0), (0, -1.0)], .070, q('9A6A44')); h = .70 if not more else .92; y0 = -1.34 if not more else -1.46
    rr(c, -.52, y0, 1.04, h, .04); fs48(c, q('E9B872'), .030, ink); [line(c, [(-.49, y0 + v), (.49, y0 + v + .006)], .010, mix(q('E9B872'), ink, .30)) for v in ((.232, .428) if not more else (.232, .432, .70))]; [(c.new_path(), c.arc(m * .46, yy, .017, 0, 7), fillc(c, ink)) for m in (-1, 1) for yy in (y0 + .06, y0 + h - .06)]
    [text(c, w, 0, y0 + .20 + .195 * i, .185, ink) for i, w in enumerate(words)]
    if more: text(c, more, 0, y0 + .650, .200, q('D8283C')) if k >= .999 else (c.save(), c.rectangle(-.50, y0 + .44, 1.0 * k, .27), c.clip(), text(c, more, 0, y0 + .650, .200, q('D8283C')), c.restore())
    [text(c, w, 0, y0 + (.512 if not more else .800) + .085 * i, .074, mix(q('E9B872'), ink, .82)) for i, w in enumerate(small)]
    path(c, ('M', -.56, y0 + .02), ('C', -.60, y0 - .10, -.30, y0 - .13, -.05, y0 - .10), ('C', .20, y0 - .15, .58, y0 - .12, .56, y0 + .02), ('C', .40, y0 + .055, .22, y0 + .00, .02, y0 + .035), ('C', -.2, y0 + .06, -.4, y0 + .0, -.56, y0 + .02), 'Z'); fs48(c, T['load'][0], .028, ink); c.restore()
# ---------------- Gary ----------------
SUITG = 'D9483C'
def ghead53(c, x, y, r, lit=1.0, tilt=0.0, snow_=0.0, look=0.0, hat=True, wink=0.0):
    """His head: a sack with two buttons and a smile that somebody has sewn on. He always looks like that."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); c.set_line_join(cairo.LINE_JOIN_ROUND); path(c, ('M', -.16, .98), ('C', -.70, .96, -1.02, .60, -1.0, 0), ('C', -1.0, -.62, -.58, -1.0, 0, -1.0), ('C', .58, -1.0, 1.0, -.62, 1.0, 0), ('C', 1.02, .60, .70, .96, .16, .98), 'Z'); fs48(c, q('E6C48E'), .105, ink)
    c.save(); c.new_path(); c.arc(0, 0, .93, 0, 7); c.clip(); [line(c, [(-1, v), (1, v + .10)], .016, mix(q('E6C48E'), ink, .22)) for v in [-.9 + .2 * i for i in range(10)]]; [line(c, [(v, -1), (v - .08, 1)], .016, mix(q('E6C48E'), ink, .18)) for v in [-.9 + .2 * i for i in range(10)]]; rr(c, .28, -.72, .42, .36, .05); c.restore(); c.save(); c.rotate(.2); rr(c, .24, -.82, .44, .36, .05); fs48(c, q('7FA8D8'), .045, ink); [line(c, [(a, b), (a + dx, b + dy)], .040, q(PAPER)) for a, b, dx, dy in ((.20, -.72, .09, .0), (.20, -.58, .09, 0), (.62, -.74, .09, 0), (.62, -.60, .09, 0), (.36, -.88, 0, .1), (.52, -.88, 0, .1), (.38, -.50, 0, .1), (.54, -.50, 0, .1))]; c.restore()
    for k, R_, col in ((-1, .20, '2A3158'), (1, .165, '3E8FD0')): c.new_path(); c.arc(k * .36 + look * .04, -.06, R_, 0, 7); fs48(c, q(col), .060, ink); [(c.new_path(), c.arc(k * .36 + look * .04 + a * R_ * .34, -.06 + b * R_ * .34, .026, 0, 7), fillc(c, q(PAPER))) for a in (-1, 1) for b in (-1, 1)]; line(c, [(k * .36 - R_ * .3, -.06 - R_ * .3), (k * .36 + R_ * .3, -.06 + R_ * .3)], .022, q(PAPER), .8)
    P = dense49([(-.56, .30), (-.34, .52), (0, .60), (.34, .52), (.56, .30)], 6); line(c, P, .070, ink); [line(c, [(P[i][0] - .045, P[i][1] - .075), (P[i][0] + .045, P[i][1] + .075)], .040, ink) for i in range(1, len(P) - 1, 3)]; path(c, ('M', -.09, .16), ('L', .09, .16), ('L', 0, .30), 'Z'); fs48(c, q('E0785A'), .05, ink)
    if hat: path(c, ('M', -.98, -.34), ('C', -1.02, -1.0, -.56, -1.30, 0, -1.30), ('C', .56, -1.30, 1.02, -1.0, .98, -.34), ('C', .5, -.60, -.5, -.60, -.98, -.34), 'Z'); fs48(c, q('2E9E8C'), .10, ink); rr(c, -1.06, -.56, 2.12, .26, .13); fs48(c, q('FFF1D8'), .085, ink); c.new_path(); c.arc(0, -1.38, .19, 0, 7); fs48(c, q('FFF1D8'), .085, ink)
    if snow_ > .02: [(oval(c, a, b, w_ * snow_, h_ * snow_), fillc(c, mt('F6FAFF', min(1, lit + .2)))) for a, b, w_, h_ in ((-.30, -1.18, .50, .20), (.38, -1.10, .40, .16), (0, -1.50, .20, .10))]
    c.restore()
def tagG53(c, x, y, s, lit=1.0, rot=0.0): c.save(); c.translate(x, y); c.rotate(rot); rr(c, -s * .5, -s * .20, s, s * .40, s * .06); fs48(c, mt('FFF6E9', lit), s * .05, mink(lit)); text(c, 'GARY', 0, s * .115, s * .30, mink(lit)); c.restore()
def gary53(c, x, y, s, t=0.0, lit=1.0, tilt=0.0, bow_=1.0, snow_=0.0, cocoa=0.0, blanket=0.0):
    """All of Gary, sitting. x, y: what he sits on; s: how tall he sits. His legs stick out toward us."""
    ink = mink(lit); q = lambda v: mt(v, lit); w = s * .15; hx, hy = x + s * .74 * math.sin(tilt), y - s * .74 * math.cos(tilt)
    for k in (-1, 1): line(c, [(x + k * s * .12, y - s * .10), (x + k * s * .20, y + s * .10)], w * 1.5, ink); line(c, [(x + k * s * .12, y - s * .10), (x + k * s * .20, y + s * .10)], w * 1.15, q(SUITG))
    c.save(); c.translate(x, y); c.rotate(tilt); path(c, ('M', -s * .24, 0), ('C', -s * .28, -s * .30, -s * .20, -s * .50, 0, -s * .52), ('C', s * .20, -s * .50, s * .28, -s * .30, s * .24, 0), 'Z'); fs48(c, q(SUITG), s * .020, ink); c.rectangle(-s * .245, -s * .20, s * .49, s * .055); fillc(c, q('F4F6FF')); line(c, [(0, -s * .02), (0, -s * .50)], s * .012, ink); tagG53(c, s * .105, -s * .345, s * .17, lit, .04); [line(c, [(a, b), (a + s * .02, b - s * .05)], s * .014, q('E9C46A')) for a, b in ((-s * .22, -s * .30), (-s * .19, -s * .31), (-s * .205, -s * .27))]; c.restore()
    for k in (-1, 1): A_ = [(x + k * s * .19, y - s * .40), (x + k * s * .33, y - s * .20), (x + k * s * .27, y - s * .02)] if not cocoa else [(x + k * s * .19, y - s * .40), (x + k * s * .31, y - s * .22), (x + k * s * .07, y - s * .24)]; line(c, A_, w * .92, ink); line(c, A_, w * .64, q(SUITG)); c.new_path(); c.arc(*A_[-1], w * .42, 0, 7); fs48(c, q('E6C48E'), s * .016, ink)
    for k in (-1, 1): c.save(); c.translate(x + k * s * .22, y + s * .24); c.scale(s * .20, s * .20); path(c, ('M', -.44, -.40), ('C', -.46, -.82, .46, -.82, .44, -.40), ('L', .54, .20), ('L', -.54, .20), 'Z'); fs48(c, q(YB), .09, ink); [line(c, [(-.30, v), (.30, v)], .13, ink) or line(c, [(-.30, v), (.30, v)], .06, q('E8ECFF')) for v in (-.38, -.12)]; rr(c, -.62, .14, 1.24, .24, .06); fs48(c, q('3A3F62'), .09, ink); c.restore()
    if bow_ > .02: bow53(c, x - s * .22, y + s * .125, s * .115 * bow_, t, min(1, lit + .15))
    ghead53(c, hx, hy, s * .215, lit, tilt * 1.6, snow_)
    if blanket > .02: path(c, ('M', x - s * .30, y - s * .50), ('C', x - s * .44, y - s * .2, x - s * .42, y + s * .10, x - s * .36, y + s * .12), ('L', x - s * .10, y + s * .02), ('C', x - s * .16, y - s * .2, x - s * .12, y - s * .4, x - s * .05, y - s * .49), 'Z'); fs48(c, q('7C5CC8'), s * .020, ink); path(c, ('M', x + s * .30, y - s * .50), ('C', x + s * .44, y - s * .2, x + s * .42, y + s * .10, x + s * .36, y + s * .12), ('L', x + s * .10, y + s * .02), ('C', x + s * .16, y - s * .2, x + s * .12, y - s * .4, x + s * .05, y - s * .49), 'Z'); fs48(c, q('7C5CC8'), s * .020, ink)
    if cocoa: mug53(c, x, y - s * .25, s * .13, t, lit)
def mug53(c, x, y, s, t, lit=1.0, col='F6F2E6'):
    ink = mink(lit); rr(c, x - s * .5, y - s * .5, s, s, s * .14); fs48(c, mt(col, lit), s * .11, ink); c.new_path(); c.arc(x + s * .58, y, s * .26, -1.4, 1.4); st48(c, ink, s * .13); oval(c, x, y - s * .46, s * .42, s * .10); fillc(c, mt('6A3E2A', lit)); [line(c, dense49([(x - s * .18 + s * .36 * i, y - s * .7), (x - s * .28 + s * .36 * i + s * .1 * math.sin(t * 2.4 + i), y - s * 1.05), (x - s * .12 + s * .36 * i, y - s * 1.4)], 5), s * .08, (1, 1, 1), .5) for i in (0, 1)]
# ---------------- the woman from the ski patrol ----------------
PSK, PHR, PJK = 'A9704A', '2A1C30', 'E2463C'
def phead53(c, x, y, r, t=0.0, look=(0, 0), mood='calm', talk=0.0, blink=0.0, tilt=0.0, lit=1.0, frost=0.0, whistle=0.0, helmet=True, brow=0.0, puff_=0.0, hang=0.0):
    """Her head. mood: calm, flat (she has been waiting), smile, laugh. frost: snow on her lashes and a red nose; whistle: it is between her teeth."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = .105; c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); c.set_line_join(cairo.LINE_JOIN_ROUND); sk = mix(rgb(PSK), rgb('9AA8E0'), .20 * frost); lx, ly = look[0] * .15, look[1] * .12
    [(path(c, *P_), fs48(c, q(PHR), lw, ink), c.new_path(), c.arc(*e_, .12, 0, 7), fs48(c, q('3E8FD0'), lw * .7, ink)) for P_, e_ in (((('M', .62, .30), ('C', 1.20, .55, 1.32, 1.20, 1.06, 1.72), ('C', .98, 1.86, .84, 1.80, .84, 1.64), ('C', .92, 1.2, .78, .86, .44, .70), 'Z'), (.95, 1.68)) if hang < .5 else ((('M', .74, .30), ('C', 1.30, .30, 1.62, -.30, 1.56, -1.10), ('C', 1.54, -1.40, 1.34, -1.40, 1.32, -1.12), ('C', 1.32, -.60, 1.20, -.10, .66, -.04), 'Z'), (1.44, -1.24)),)]; path(c, ('M', -1.0, -.30), ('C', -1.12, .2, -1.0, .60, -.80, .74), ('L', .80, .74), ('C', 1.0, .60, 1.12, .2, 1.0, -.30), 'Z'); fs48(c, q(PHR), lw, ink)
    c.new_path(); c.arc(0, .02, .94, 0, 7); fs48(c, q(sk), lw, ink); [(oval(c, m * .56 + lx * .6, .38 + ly * .5, .19, .12), fillc(c, q('F0566A'), .40 + .30 * frost)) for m in (-1, 1)]
    for m in (-1, 1):
        ex, ey = m * .37 + lx, .06 + ly; ln = lambda a: line(c, [(ex + math.cos(a) * .19, ey - math.sin(a) * .20), (ex + math.cos(a) * .32, ey - math.sin(a) * .33)], .055, ink if frost < .3 else mix(q('FFFFFF'), ink, .06))
        if blink > .5 or mood == 'laugh': c.new_path(); c.arc(ex, ey + .06, .17, math.pi * 1.1, math.pi * 1.9) if mood == 'laugh' else (c.move_to(ex - .15, ey), c.line_to(ex + .15, ey)); st48(c, ink, .085)
        else: oval(c, ex, ey, .185, .215); fs48(c, q('FFFFFF'), .055, ink); c.new_path(); c.arc(ex + lx * .5, ey + ly * .5, .098, 0, 7); fillc(c, '2A1C30'); c.new_path(); c.arc(ex + lx * .5 + .035, ey + ly * .5 - .040, .034, 0, 7); fillc(c, (1, 1, 1))
        if mood == 'flat' and blink < .5: c.save(); oval(c, ex, ey, .185, .215); c.clip(); c.rectangle(ex - .3, ey - .3, .6, .235); fillc(c, q(mix(sk, INK, .14))); line(c, [(ex - .3, ey - .065), (ex + .3, ey - .065)], .055, ink); c.restore(); oval(c, ex, ey, .185, .215); c.set_source_rgb(*ink); c.set_line_width(.055); c.stroke()
        [ln(a) for a in ((.9, 1.4, 2.0) if m < 0 else (2.24, 1.74, 1.14))]; line(c, [(ex - m * .17, ey - .40 + brow * .06 * m * m), (ex + m * .17, ey - .40 - (.06 if mood != 'flat' else -.02))], .085, q(PHR))
    oval(c, lx * 1.3, .30 + ly, .10, .085); fs48(c, q(mix(rgb('8E5838'), rgb('FF5A4E'), .75 * frost)), .05, ink); my = .56 + ly
    if whistle > .02: c.save(); c.translate(lx + .02, my); oval(c, 0, 0, .13, .10); fillc(c, ink); rr(c, -.10, -.11, .52, .22, .06); fs48(c, q('FFC52E'), .055, ink); c.new_path(); c.arc(.40, .10, .19, 0, 7); fs48(c, q('FFC52E'), .055, ink); c.rectangle(.10, -.10, .13, .07); fillc(c, ink); c.restore()
    elif talk > .06: oval(c, lx, my + .02, .17, .045 + .15 * talk); fs48(c, '5A1C2C', .055, ink)
    elif mood == 'laugh': path(c, ('M', lx - .30, my - .08), ('C', lx - .24, my + .30, lx + .24, my + .30, lx + .30, my - .08), 'Z'); fs48(c, '5A1C2C', .06, ink); c.rectangle(lx - .22, my - .07, .44, .08); fillc(c, q('FFFFFF'))
    elif mood == 'smile': c.new_path(); c.arc(lx, my - .16, .25, math.pi * .18, math.pi * .82); st48(c, ink, .085)
    else: line(c, [(lx - .16, my + .02), (lx + .16, my + (.02 if mood == 'flat' else .0))], .085, ink)
    if frost > .3: [(oval(c, a, b, .055 * frost, .040 * frost), fillc(c, (1, 1, 1), .92)) for a, b in ((-.70, .16), (-.62, .58), (.66, .52), (.74, .06), (-.10, .84), (.26, .80), (-.44, -.26), (.50, -.28))]
    if helmet:
        path(c, ('M', -1.10, -.16), ('C', -1.18, -1.02, -.66, -1.36, 0, -1.36), ('C', .66, -1.36, 1.18, -1.02, 1.10, -.16), ('C', .6, -.44, -.6, -.44, -1.10, -.16), 'Z'); fs48(c, q('F4F6FF'), lw, ink); path(c, ('M', -.98, -.62), ('C', -.6, -.92, .6, -.92, .98, -.62), ('L', .96, -.34), ('C', .6, -.62, -.6, -.62, -.96, -.34), 'Z'); fs48(c, q('2A3158'), lw * .7, ink); path(c, ('M', -.72, -.66), ('C', -.4, -.80, .4, -.80, .72, -.66), ('L', .70, -.52), ('C', .4, -.66, -.4, -.66, -.70, -.52), 'Z'); fs48(c, q('FF9A3D'), lw * .45, ink); line(c, [(-.5, -.66), (-.2, -.72)], .05, (1, 1, 1), .8); [line(c, [(m * .30, -1.28), (m * .34, -.92)], .06, mix(q('F4F6FF'), ink, .35)) for m in (-1, 0, 1)]
        if frost > .3: [(oval(c, a, b, w_, h_), fillc(c, (1, 1, 1), .95)) for a, b, w_, h_ in ((-.46, -1.14, .34, .13), (.40, -1.20, .30, .12), (.0, -1.02, .18, .07))]
    c.restore()
def patrol53(c, x, y, r, t=0.0, hands=(None, None), bends=(1, -1), lit=1.0, blanket=0.0, **k):
    """Her from the waist up. x, y: her head. hands: from the head, in r."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = r * .105; path(c, ('M', x - r * 1.36, y + r * 9), ('C', x - r * 1.40, y + r * 1.9, x - r * 1.08, y + r * 1.24, x - r * .42, y + r * 1.06), ('L', x + r * .42, y + r * 1.06), ('C', x + r * 1.08, y + r * 1.24, x + r * 1.40, y + r * 1.9, x + r * 1.36, y + r * 9), 'Z'); fs48(c, q(PJK), lw, ink)
    line(c, [(x, y + r * 1.4), (x, y + r * 9)], r * .07, mix(q(PJK), ink, .6)); c.rectangle(x - r * 1.30, y + r * 3.1, r * 2.6, r * .26); fillc(c, q('F4F6FF')); rrect_(c, x + r * .16, y + r * 1.86, r * .98, r * .56, r * .08, q('2A3158'), lw * .7, ink); text(c, 'SKI', x + r * .65, y + r * 2.11, r * .24, q(PAPER)); text(c, 'PATROL', x + r * .65, y + r * 2.34, r * .20, q('FFC52E')); path(c, ('M', x - r * .66, y + r * 1.24), ('C', x - r * .5, y + r * .82, x + r * .5, y + r * .82, x + r * .66, y + r * 1.24), ('C', x + r * .4, y + r * 1.46, x - r * .4, y + r * 1.46, x - r * .66, y + r * 1.24), 'Z'); fs48(c, q('2A3158'), lw * .9, ink)
    if blanket > .02: [(path(c, ('M', x + m * r * .30, y + r * 1.20), ('C', x + m * r * 1.2, y + r * 1.0, x + m * r * 1.8, y + r * 1.9, x + m * r * 1.75, y + r * 9), ('L', x + m * r * .34, y + r * 9), ('C', x + m * r * .5, y + r * 4, x + m * r * .5, y + r * 2.4, x + m * r * .30, y + r * 1.20), 'Z'), fs48(c, q('3C6CD8'), lw, ink)) for m in (-1, 1)]
    phead53(c, x, y, r, t, lit=lit, **k)
    for i, m in enumerate((-1, 1)):
        if hands[i]: a = (x + m * r * .98, y + r * 1.86); h = (x + hands[i][0] * r, y + hands[i][1] * r); e = joint(*a, *h, r * 1.2, r * 1.15, bends[i]); line(c, [a, e, h], r * .62, ink); line(c, [a, e, h], r * .42, q(PJK)); c.new_path(); c.arc(*h, r * .27, 0, 7); fs48(c, q('2A3158'), r * .09, ink)
# ---------------- the place, cut open ----------------
def hollow53(c, x, tx, surf): path(c, ('M', x - 128, surf - 8), ('C', x - 176, surf + 90, x - 246, surf + 210, x - 224, surf + 440), ('C', x - 210, surf + 610, x - 130, surf + 706, x + 40, surf + 722), ('C', tx - 60, surf + 748, tx + 120, surf + 740, tx + 178, surf + 600), ('C', tx + 236, surf + 440, tx + 196, surf + 190, tx + 150, surf - 8), 'Z')
def marmot53(c, x, y, s, t):
    """He does not care about any of this."""
    b = 1 + .03 * math.sin(t * 1.7); oval(c, x, y, s * 1.02, s * .60); fillc(c, '2A1A24'); oval(c, x + s * .08, y + s * .08, s * .74 * b, s * .42 * b); fs48(c, 'B07A4A', s * .06); oval(c, x - s * .50, y + s * .22, s * .27, s * .22); fs48(c, 'C08A58', s * .055); [(c.new_path(), c.arc(x - s * (.60 - .22 * m), y + s * .03, s * .07, 0, 7), fs48(c, 'B07A4A', s * .045)) for m in (0, 1)]; [(c.new_path(), c.arc(x - s * (.60 - .17 * m), y + s * .20, s * .045, .2, math.pi - .2), st48(c, INK, s * .035)) for m in (0, 1)]; oval(c, x - s * .54, y + s * .30, s * .04, s * .03); fillc(c, INK); c.save(); c.translate(x + s * .62, y + s * .30); oval(c, 0, 0, s * .26, s * .11, -.3); fs48(c, '8A5A36', s * .05); c.restore()
    for i in range(3): v = (t * .32 + i / 3) % 1; text(c, 'Z', x - s * .5 - s * .5 * v, y - s * .1 - s * .9 * v, s * (.16 + .14 * v), rgb('CFE0FF')) if v < .85 else None
def cut53(c, t=0.0, tod='day', who='gary', surf=560, x=430, tx=770, frost=1.0, blow=0.0, glow_=0.0, hole=1.0, bow_=1.0, side=0.0, ring=0.0, lit=None, empty=False, breath_=0.0, talk=0.0, crust=0.0, fall=1.0, wig=0.0, inside=None, fill=0.0, clear=0.0, dark=0.0):
    """The snow next to the tree, cut open: the branches have kept it away from the trunk, and that is the hole that nobody sees. who: 'gary' or 'her', head first. hole: how much of the cut one can see; side: how far somebody has already dug in from the left; crust: the thin roof of snow over it; fall: 0 to 1 somebody on the way in; inside: something else in the tunnel (a function)."""
    T = TOD53[tod]; dayl = tod in ('day', 'sun'); L_ = lit if lit is not None else (.97 if dayl else .82); ink = mink(.8); slope53(c, t, tod, lift=False)
    lay = ('F2F8FF', 'CFE0FA', '9DB8EC') if dayl else ('B9C8F8', '7E94E0', '3C50B0'); P = [(-320, 2000)] + [(q, surf + 10 * math.sin(q / 120)) for q in range(-320, 1400, 20)] + [(1400, 2000)]; poly(c, P); lgrad(c, 0, surf, 0, 1700, ((0, lay[0]), (.45, lay[1]), (1, lay[2]))); c.fill(); R = random.Random(5)
    for i in range(5): y = surf + 120 + 170 * i; line(c, [(q, y + 14 * math.sin(q / 170 + i * 1.9)) for q in range(-320, 1400, 30)], 7, rgb(lay[2]), .45 * hole)
    for i in range(46): flake53(c, R.uniform(0, 1080), surf + 40 + 860 * R.random(), R.uniform(7, 17), .55, i, lw=.16)
    gy = surf + 930; P = [(-320, 2000)] + [(q, gy + 16 * math.sin(q / 90 + 1)) for q in range(-320, 1400, 20)] + [(1400, 2000)]; soil = ('8A5E48', '3C2838') if dayl else ('4E3A54', '20183A'); poly(c, P); lgrad(c, 0, gy, 0, gy + 420, ((0, soil[0]), (1, soil[1]))); c.fill(); line(c, P[1:-1], 13, ink); [(oval(c, R.uniform(0, 1080), gy + R.uniform(50, 340), R.uniform(10, 34), R.uniform(8, 22), R.uniform(0, 3)), fillc(c, mix(rgb(soil[0]), (1, 1, 1), .16), .8)) for _ in range(30)]; marmot53(c, x - 190, gy + 210, 120, t)
    dk = ('3A56B0', '16246A') if dayl else ('24368E', '0A1244')
    if hole > .02:
        c.push_group(); hollow53(c, x, tx, surf); lgrad(c, 0, surf, 0, surf + 700, ((0, dk[0]), (1, dk[1]))); c.fill_preserve(); c.set_source_rgba(1, 1, 1, .8); c.set_line_width(11); c.stroke(); c.save(); hollow53(c, x, tx, surf); c.clip()
        if glow_ > .01: spot49(c, x - 240, surf + 500, 640, 560, rgb('FFB04A'), .95 * glow_); spot49(c, x - 210, surf + 490, 320, 300, rgb('FFE9B0'), .9 * glow_)
        if fill > .02: fill53(c, x, tx, surf, fill, clear, lay, dk)
        c.restore(); c.pop_group_to_source(); c.paint_with_alpha(min(1, hole))
    col = mt('7A5242', .80 if dayl else .52); c.save(); c.rectangle(-20, surf - 60 if hole > .02 else surf + 4000, 1200, 2000); c.clip(); (c.push_group() if hole < .99 else None); line(c, [(tx, surf - 40), (tx + 6, gy + 60)], 158, ink); [(line(c, [(tx + m * 30, gy - 40), (tx + m * 120, gy + 40), (tx + m * 230, gy + 120 + 30 * (m > 0))], 62, ink), line(c, [(tx + m * 30, gy - 40), (tx + m * 120, gy + 40), (tx + m * 230, gy + 120 + 30 * (m > 0))], 38, col)) for m in (-1, 1)]; line(c, [(tx, surf - 40), (tx + 6, gy + 60)], 134, col); [line(c, [(tx - 40 + 30 * i, surf + 30 + 70 * i), (tx - 44 + 30 * i, surf + 190 + 60 * i)], 9, ink, .35) for i in range(4)]
    for m, y, l_ in ((-1, surf + 84, 250), (1, surf + 60, 170), (-1, surf + 214, 170)): path(c, ('M', tx + m * 50, y - 26), ('C', tx + m * l_ * .5, y - 34, tx + m * l_ * .9, y + 10, tx + m * l_ * 1.1, y + 54), ('C', tx + m * l_ * .8, y + 34, tx + m * l_ * .4, y + 26, tx + m * 50, y + 20), 'Z'); fs48(c, mt(T['fir'][0], .85), 11, ink); [line(c, [(tx + m * l_ * v, y + 2 + 16 * v), (tx + m * l_ * (v + .06), y + 40 + 20 * v)], 9, mt(T['fir'][1], .85)) for v in (.4, .55, .7, .85)]
    (c.pop_group_to_source(), c.paint_with_alpha(hole)) if hole < .99 else None; c.restore(); c.save(); c.rectangle(-320, -400, 1800, surf + 404); c.clip(); fir53(c, tx, surf + 40, 1240, tod, 1); c.restore()
    if crust > .02:      # the thin roof
        P = [(x - 150, surf - 4), (x - 60, surf - 14), (x + 60, surf - 10), (tx - 70, surf - 2)]; line(c, dense49(P, 8), 46 * crust, rgb(lay[0])); line(c, dense49([(a, b + 22) for a, b in P], 8), 6, rgb(lay[2]), .8 * hole)
    if side > .01:      # the tunnel from the side
        X1 = lerp(-60, x - 100, side); y = surf + 500; tn = lambda: path(c, ('M', -340, y - 126), ('C', X1 * .5, y - 118, X1 - 60, y - 104, X1, y - 30), ('C', X1 + 20, y + 40, X1 - 40, y + 114, X1 * .5, y + 122), ('L', -340, y + 130), 'Z'); tn(); c.set_source_rgb(*rgb(dk[0] if glow_ < .3 else 'E08A4A')); c.fill_preserve(); c.set_source_rgba(1, 1, 1, .85); c.set_line_width(10); c.stroke(); c.save(); tn(); c.clip()
        if glow_ > .01: spot49(c, X1 - 170, y, 420, 300, rgb('FFE0A0'), 1.0 * glow_)
        if inside: inside(c, X1, y)
        c.restore()
    if not empty:
        c.save()
        if fall < .999: q = fall; z_ = lerp(.50, 1.0, q); c.translate(x - 268 * (1 - q), surf + 180 - (180 + 429 * .50) * (1 - q) - 190 * math.sin(math.pi * min(1, q * 1.15)) * (q < .87)); c.scale(z_, z_); c.rotate(-math.pi * (1 - q)); c.translate(-x, -surf - 180)
        if dark > .5: c.push_group(); down53(c, x, surf, t, who, L_, frost, blow, bow_, breath_, talk, wig); g_ = c.pop_group(); c.save(); c.rectangle(-60, surf + 30, 1300, 1400); c.clip(); c.set_source_rgb(*rgb('141B50')); c.mask(g_); c.restore(); c.save(); c.rectangle(-60, -100, 1300, surf + 130); c.clip(); c.set_source(g_); c.paint(); c.restore(); text(c, '?', x, surf + 524, 150, SUN, stroke=16)
        else: down53(c, x, surf, t, who, L_, frost, blow, bow_, breath_, talk, wig)
        c.restore()
    if ring > .01: c.new_path(); c.arc(x, surf + 480, 156 + 8 * math.sin(t * 7), 0, 7); c.set_dash([30, 22], t * 60); c.set_source_rgba(*rgb('FFD24A'), ring); c.set_line_width(14); c.stroke(); c.set_dash([])
def fill53(c, x, tx, surf, k, clear, lay, dk):
    """Loose snow that has come down after somebody. k: how high it stands; clear: how far it has been taken away from the face, from the left."""
    R = random.Random(12); base = mix(rgb(lay[1]), rgb(dk[0]), .42); y0 = lerp(surf + 740, surf + 60, k); P = [(-20, surf + 900)] + [(q, y0 + 26 * math.sin(q / 60)) for q in range(-20, 1110, 20)] + [(1110, surf + 900)]; poly(c, P); fillc(c, base)
    for i in range(150):
        X, Y, r = R.uniform(x - 260, tx + 240), R.uniform(surf + 40, surf + 740), R.uniform(20, 52)
        if Y - r < y0 or (clear > .02 and ((X - x + 60) / 250) ** 2 + ((Y - surf - 490) / 175) ** 2 < 1 and X < lerp(x - 320, x + 260, clear)): continue
        oval(c, X, Y, r, r * .72, R.uniform(-.4, .4)); fillc(c, mix(base, rgb(lay[0]), R.uniform(.05, .45)), .9)
    if clear > .02: c.save(); c.rectangle(-60, surf, lerp(x - 320, x + 260, clear) + 60, 900); c.clip(); oval(c, x - 40, surf + 490, 226, 162); fillc(c, 'F0A050'); spot49(c, x - 60, surf + 490, 300, 230, rgb('FFE9B0'), .9); c.restore()
def down53(c, x, surf, t, who='gary', lit=.9, frost=1.0, blow=0.0, bow_=1.0, breath_=0.0, talk=0.0, wig=.35):
    """Somebody upside down in there. x: the middle; the boots stick out above surf, the head hangs at surf + 480."""
    ink = mink(lit); q = lambda v: mt(v, lit); hy = surf + 480; col = SUITG if who == 'gary' else PJK; pts = 'C8372E' if who == 'gary' else '2A3158'; br = 1 + .02 * math.sin(t * 2.6) * (who != 'gary')
    for i, k in enumerate((1, -1)): a = [(x + k * 40, surf - 70), (x + k * 54, surf + 60), (x + k * 34, surf + 170)]; line(c, a, 92, ink); line(c, a, 70, q(pts))
    boots53(c, x, surf + 8, 168, t, lit, bow_ if who == 'gary' else 0, 0 if who == 'gary' else wig, pants=pts, ski=False)
    path(c, ('M', x - 86 * br, surf + 140), ('C', x - 112 * br, surf + 230, x - 108 * br, surf + 330, x - 66, surf + 384), ('L', x + 66, surf + 384), ('C', x + 108 * br, surf + 330, x + 112 * br, surf + 230, x + 86 * br, surf + 140), 'Z'); fs48(c, q(col), 14, ink); c.rectangle(x - 104, surf + 208, 208, 26); fillc(c, q('F4F6FF')); line(c, [(x, surf + 146), (x, surf + 380)], 8, mix(q(col), ink, .6))
    if who == 'gary': tagG53(c, x + 46, surf + 300, 78, lit, math.pi + .05); [line(c, P_, 60, ink) or line(c, P_, 42, q(col)) for P_ in ([(x - 92, surf + 350), (x - 128, surf + 440), (x - 118, surf + 560)], [(x + 92, surf + 350), (x + 130, surf + 450), (x + 122, surf + 570)])]; [(c.new_path(), c.arc(x + k * 120, surf + 578, 27, 0, 7), fs48(c, q('E6C48E'), 11, ink)) for k in (-1, 1)]; ghead53(c, x, hy, 104, lit, math.pi, hat=True)
    else:
        rrect_(c, x + 8, surf + 268, 84, 44, 7, q('2A3158'), 8, ink); A1 = [(x + 88, surf + 350), (x + 140, surf + 470), (x + 112, surf + 610)]; line(c, A1, 62, ink); line(c, A1, 44, q(col)); phead53(c, x, hy, 100, t, (0, -.1), 'flat', talk=talk, blink=1.0 if (t % 2.4) < .11 else 0, tilt=math.pi, lit=lit, frost=frost, whistle=1.0 if blow >= 0 else 0)
        A2 = [(x - 88, surf + 350), (x - 156, surf + 470), (x - 112, surf + 566)]; line(c, A2, 62, ink); line(c, A2, 44, q(col)); [(c.new_path(), c.arc(*p_, 31, 0, 7), fs48(c, q('2A3158'), 12, ink)) for p_ in (A2[-1], A1[-1])]
# ---------------- people who ski past ----------------
FOLK53 = {      # helmet, jacket, trousers, skis, seed of the face, a child or not
 'dino': dict(col='FFC52E', pts='3E8FD0', ski='F0283C', seed=12, kid=True, s=.70), 'banana': dict(col='FFD93B', pts='F6F0DC', ski='2A3158', seed=4, kid=False, s=1.0), 'gran': dict(col='8E5BD0', pts='4A3A78', ski='FF8FB4', seed=21, kid=False, s=.92),
 'board': dict(col='2FB5A8', pts='6A4A8C', ski='FF7A2E', seed=33, kid=False, s=1.0), 'dad': dict(col='E4573C', pts='2A3158', ski='3E8FD0', seed=8, kid=False, s=1.06), 'pink': dict(col='FF8FB4', pts='7C5CC8', ski='FFC52E', seed=40, kid=True, s=.64), 'race': dict(col='3E6CD8', pts='3E6CD8', ski='FFFFFF', seed=17, kid=False, s=1.0)}
def _helm53(c, x, y, r, kind, lit, t=0.0):
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.scale(r, r); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if kind == 'gran': [(c.new_path(), c.arc(m * .62, -.82 - .2 * (m == 0), .46, 0, 7), fs48(c, q('EDE6F4'), .13, ink)) for m in (-1, 1, 0)]; path(c, ('M', -1.04, -.30), ('C', -.6, -.72, .6, -.72, 1.04, -.30), ('L', 1.06, -.66), ('C', .6, -1.06, -.6, -1.06, -1.06, -.66), 'Z'); fs48(c, q('F0283C'), .12, ink); [(c.new_path(), c.arc(m * .38, .06, .33, 0, 7), c.set_source_rgba(*q('FFB46A'), .55), c.fill_preserve(), c.set_source_rgb(*ink), c.set_line_width(.12), c.stroke()) for m in (-1, 1)]; line(c, [(-.06, .02), (.06, .02)], .12, ink)
    elif kind == 'board': path(c, ('M', -1.06, -.22), ('C', -1.14, -1.1, -.5, -1.42, 0, -1.40), ('C', .5, -1.42, 1.14, -1.1, 1.06, -.22), 'Z'); fs48(c, q('F2603C'), .13, ink); rr(c, -1.14, -.52, 2.28, .34, .16); fs48(c, q('FFF1D8'), .12, ink); [(rr(c, m * 1.06 - .20, -.22, .40, .62, .16), fs48(c, q('2A3158'), .11, ink)) for m in (-1, 1)]
    else:
        col = {'dino': '58C04A', 'dad': 'F4F6FF', 'pink': 'B48CF0', 'race': 'F0283C'}.get(kind, 'F4F6FF')
        if kind == 'dino': [(poly(c, [(X - .20, Y + .14), (X + .02, Y - .46), (X + .26, Y + .14)]), fs48(c, q('F2A02E'), .11, ink)) for X, Y in ((-.74, -1.02), (-.30, -1.26), (.20, -1.28), (.68, -1.04))]
        if kind == 'pink': [(path(c, ('M', m * .30, -1.10), ('C', m * .16, -1.9, m * .70, -2.1, m * .76, -1.0), 'Z'), fs48(c, q('B48CF0'), .11, ink)) for m in (-1, 1)]
        path(c, ('M', -1.12, -.10), ('C', -1.20, -1.05, -.64, -1.38, 0, -1.38), ('C', .64, -1.38, 1.20, -1.05, 1.12, -.10), ('C', .6, -.46, -.6, -.46, -1.12, -.10), 'Z'); fs48(c, q(col), .13, ink); path(c, ('M', -1.0, -.62), ('C', -.6, -.94, .6, -.94, 1.0, -.62), ('L', .98, -.28), ('C', .6, -.60, -.6, -.60, -.98, -.28), 'Z'); fs48(c, q('2A3158'), .09, ink); path(c, ('M', -.72, -.66), ('C', -.4, -.80, .4, -.80, .72, -.66), ('L', .70, -.48), ('C', .4, -.64, -.4, -.64, -.70, -.48), 'Z'); fs48(c, q('4FD0E8' if kind != 'race' else 'FF9A3D'), .06, ink)
        if kind == 'dino': [(c.new_path(), c.arc(m * .46, -1.02, .13, 0, 7), fs48(c, (1, 1, 1), .06, ink), c.new_path(), c.arc(m * .46 + .03, -1.0, .055, 0, 7), fillc(c, ink)) for m in (-1, 1)]
    c.restore()
def skier53(c, x, y, s, t=0.0, kind='dino', lit=1.0, wave=1.0, lean=0.0, look=(.2, .1), mood='happy', talk=0.0, spray=1.0, pose='ski', ph=0.0, blink=0.0, flip=1):
    """Somebody on skis from the side, on the way to the right (flip -1: to the left). x, y: the snow under the middle of the skis; s: how tall a grown-up is. pose: ski, stand (no skis), dig (kneels and digs with both hands and a shovel)."""
    F = FOLK53[kind]; s = s * F['s']; ink = mink(lit); q = lambda v: mt(v, lit); kid = F['kid']; r = s * (.150 if kid else .118); w = s * .050; T_ = t * 9 + ph; c.save(); c.translate(x, y); c.scale(flip, 1); c.rotate(lean); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if spray > .02 and pose == 'ski':
        R = random.Random(int(ph * 10) + 3)
        for i in range(12): v = (t * 2.4 + R.random()) % 1; X = -s * (.40 + .75 * v) - R.uniform(0, .1) * s; Y = -s * (.02 + .30 * R.random() * math.sin(math.pi * min(1, v * 1.2))); oval(c, X, Y, s * .055 * (1.3 - v), s * .042 * (1.3 - v)); fillc(c, (1, 1, 1), .85 * (1 - v) * spray)
    k_ = .012 * math.sin(T_) * s; hip, kn, sh = ((-.05 * s, -.40 * s + k_), (.11 * s, -.23 * s + k_ * .6), (.09 * s, -.66 * s + k_)) if pose == 'ski' else ((0, -.40 * s), (.05 * s, -.22 * s), (.02 * s, -.68 * s)) if pose == 'stand' else ((-.10 * s, -.20 * s), (.10 * s, -.10 * s), (.10 * s, -.44 * s + k_ * 2))
    if pose == 'ski':
        board = kind == 'board'
        for j in ((0, 1) if not board else (0,)): yy = -s * .012 - j * s * .035; P = [(-.44 * s, yy), (.36 * s, yy), (.47 * s, yy - s * .02), (.53 * s, yy - s * .085)]; line(c, dense49(P, 5), s * (.050 if not board else .075), ink); line(c, dense49(P, 5), s * (.024 if not board else .045), q(F['ski']))
        FT = [(-.03 * s, -.05 * s), (.05 * s, -.085 * s)] if not board else [(-.17 * s, -.06 * s), (.16 * s, -.06 * s)]
    elif pose == 'stand': FT = [(-.06 * s, -.03 * s), (.07 * s, -.03 * s)]
    else: FT = [(-.24 * s, -.04 * s), (.12 * s, -.04 * s)]
    if kind == 'gran': b = .03 * math.sin(T_); P = dense49([(.04 * s, -.74 * s), (-.16 * s, (-.78 + b) * s), (-.34 * s, (-.70 - b) * s), (-.50 * s, (-.80 + b) * s)], 5); line(c, P, s * .085, ink); line(c, P, s * .055, q('F0283C')); [line(c, [(P[i][0], P[i][1] - s * .026), (P[i][0], P[i][1] + s * .026)], s * .016, q('FFF1D8')) for i in range(2, len(P), 3)]
    if pose == 'ski' and wave < .5 or kind == 'race': pass
    for i, f in enumerate(FT):
        K_ = kn if i else (kn[0] - s * .05, kn[1] + s * .005); K_ = (f[0] + (.08 if i else -.02) * s, K_[1]) if kind == 'board' else K_; line(c, [hip, K_, f], w * 2.1, ink); line(c, [hip, K_, f], w * 1.35, q(F['pts'])); rr(c, f[0] - s * .040, f[1] - s * .045, s * .115, s * .080, s * .022); fs48(c, q('E8ECFF' if kind != 'pink' else 'FFC52E'), w * .40, ink)
    A = (sh[0] - s * .02, sh[1] + s * .06)
    if pose == 'ski' and kind != 'race' and kind != 'board': h2 = (.26 * s, -.46 * s + k_); line(c, [h2, (-.12 * s, -.06 * s)], s * .022, ink); line(c, [A, joint(*A, *h2, s * .15, s * .15, 1), h2], w * 1.8, ink); line(c, [A, joint(*A, *h2, s * .15, s * .15, 1), h2], w * 1.05, q(mix(rgb(F['col']), INK, .22)))
    B0, B1 = (hip[0], hip[1] - s * .01), (sh[0], sh[1] + s * .05); line(c, [B0, B1], s * .205, ink); line(c, [B0, B1], s * .160, q(F['col']))
    hd = (sh[0] + s * .035, sh[1] - r * 1.15)
    if kind == 'banana': c.save(); c.translate(hd[0], hd[1]); path(c, ('M', -r * 1.25, r * 4.1), ('C', -r * 2.3, r * 1.6, -r * 1.9, -r * 1.6, -r * .55, -r * 2.5), ('L', -r * .62, -r * 3.0), ('L', -r * .10, -r * 3.05), ('L', r * .02, -r * 2.5), ('C', r * 1.5, -r * 1.9, r * 2.0, r * 1.0, r * .95, r * 4.2), ('C', r * .4, r * 4.7, -r * .8, r * 4.7, -r * 1.25, r * 4.1), 'Z'); fs48(c, q('FFD93B'), r * .15, ink); line(c, dense49([(-r * 1.2, r * 2.6), (-r * 1.45, r * .4), (-r * .9, -r * 1.7)], 6), r * .09, q('C99A1E')); rr(c, -r * .62, -r * 3.12, r * .54, r * .46, r * .1); fs48(c, q('6A4A2A'), r * .12, ink); c.restore()
    face26(c, hd[0], hd[1], r, F['seed'], kid, mood, look, lit, blink, talk, hat=True); _helm53(c, hd[0], hd[1], r, kind, lit, t) if kind != 'banana' else None
    if pose == 'dig': u = math.sin(T_ * .8); h1 = (.36 * s, (-.26 + .05 * u) * s); c.save(); c.translate(.44 * s, (-.17 + .05 * u) * s); c.rotate(-1.05 + .16 * u); line(c, [(0, -.36 * s), (0, .10 * s)], s * .045, ink); line(c, [(0, -.36 * s), (0, .10 * s)], s * .020, q('E9B872')); rr(c, -.075 * s, .08 * s, .15 * s, .18 * s, .03 * s); fs48(c, q('F2A93B'), s * .020, ink); c.restore(); e = joint(*A, *h1, s * .16, s * .16, 1)
    elif pose == 'stand': h1 = (.20 * s, (-.46 + .01 * math.sin(T_)) * s); e = joint(*A, *h1, s * .15, s * .15, 1)
    elif kind == 'race': h1 = (.32 * s, -.56 * s + k_); e = joint(*A, *h1, s * .15, s * .15, 1)
    else: a_ = .34 * math.sin(T_ * 1.6) * wave; h1 = (sh[0] + s * (-.17 + .10 * a_), sh[1] - s * (.27 + .015 * math.cos(T_))) if wave > .5 else (-.10 * s, -.44 * s); e = joint(*A, *h1, s * .15, s * .15, -1 if wave > .5 else 1)
    col = q(F['col']) if kind != 'banana' else q('FFE98A'); line(c, [A, e, h1], w * 1.95, ink); line(c, [A, e, h1], w * 1.15, col); c.new_path(); c.arc(*h1, w * .88, 0, 7); fs48(c, q('2A3158' if kind != 'pink' else 'F0283C'), w * .42, ink); c.restore(); return x + flip * hd[0], y + hd[1], r
def hi53(c, x, y, words='HI, GARY!', k=1.0, tail=(-40, 120), size=66, col='FFFDF4', ink=INK, rot=0.0):
    """What they all say."""
    if k <= .02: return
    w = tw(words, size) + 62; c.save(); c.translate(x, y); c.scale(k, k); c.rotate(rot); tx, ty = tail; h = size * 1.62; c.set_line_join(cairo.LINE_JOIN_ROUND); poly(c, [(tx * .3 - 24, h * .3), (tx, ty), (tx * .3 + 28, h * .3)]); fs48(c, col, 20, ink); rr(c, -w / 2, -h / 2, w, h, h * .42); fs48(c, col, 10, ink); poly(c, [(tx * .3 - 20, h * .3), (tx * .94, ty * .92), (tx * .3 + 23, h * .3)]); fillc(c, col); text(c, words, 0, size * .35, size, ink); c.restore()
def him53(c, x, y, s, t=0.0, lit=1.0, hands=((-.20, -.20), (.20, .10)), lean=.30, lamp=0.0, ski=True, flip=1, crouch=.42, ph=0.0, spray=1.0, **face):
    """Our hero on skis, on the way to the right."""
    ink = mink(lit); c.save(); c.translate(x, y); c.scale(flip, 1); u = .010 * math.sin(t * 9 + ph)
    if spray > .02 and ski:
        R = random.Random(9)
        for i in range(12): v = (t * 2.4 + R.random()) % 1; oval(c, -s * (.36 + .7 * v), -s * (.02 + .26 * R.random() * math.sin(math.pi * min(1, v * 1.2))), s * .05 * (1.3 - v), s * .04 * (1.3 - v)); fillc(c, (1, 1, 1), .85 * (1 - v) * spray * (.6 + .4 * lit))
    if ski: [(line(c, dense49([(-.42 * s, yy), (.34 * s, yy), (.45 * s, yy - s * .02), (.51 * s, yy - s * .085)], 5), s * .050, ink), line(c, dense49([(-.42 * s, yy), (.34 * s, yy), (.45 * s, yy - s * .02), (.51 * s, yy - s * .085)], 5), s * .024, mt('F2A02E', lit))) for yy in (-s * .035, 0)]
    hero(c, 0, -s * .03, s, feet=((-.05, 0), (.07, -.01)), hands=hands, lean=lean, crouch=crouch + u, facing=1, **face); c.restore()
# ---------------- the sled, the hut ----------------
def sled53(c, x, y, s, t=0.0, lit=1.0, empty=False, words='SKI PATROL', snow_=0.0):
    """The rescue sled from the side. x, y: the snow under its middle; s: how long it is."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for m in (0, 1): line(c, [(.40, -.12), (.66 + .05 * m, -.36 - .03 * m)], .034, ink); line(c, [(.40, -.12), (.66 + .05 * m, -.36 - .03 * m)], .016, q('C9D0EE'))
    line(c, [(.655, -.36), (.72, -.39)], .046, ink); path(c, ('M', -.52, -.20), ('L', .40, -.20), ('C', .50, -.20, .56, -.26, .58, -.31), ('C', .60, -.14, .52, 0, .40, 0), ('L', -.46, 0), ('C', -.52, 0, -.55, -.10, -.52, -.20), 'Z'); fs48(c, q('F2682E'), .022, ink); rr(c, -.545, -.235, .99, .05, .025); fs48(c, q('FFC52E'), .018, ink); line(c, [(-.44, .004), (.44, .004)], .020, q('3A3F62')); text(c, words, -.05, -.055, .105, q(PAPER)); [line(c, [(v, -.22), (v, -.02)], .022, q('2A3158')) for v in (-.42, .33)]
    if snow_ > .02: oval(c, -.36, -.245, .12 * snow_, .030 * snow_); fillc(c, q('FFFFFF'))
    c.restore()
def garysled53(c, x, y, s, t=0.0, lit=1.0, bow_=1.0, snow_=1.0, tilt=.05, **k): sled53(c, x, y, s, t, lit, words=''); gary53(c, x - s * .06, y - s * .19, s * .80, t, lit, tilt, bow_, snow_, **k); line(c, [(x - s * .30, y - s * .235), (x + s * .20, y - s * .235)], s * .030, mt('2A3158', lit))
def logs53(c, x, y, w, h, lit, n=6, col='8A5A3E'):
    ink = mink(lit); q = lambda v: mt(v, lit); hh = h / n
    for i in range(n): rr(c, x, y + i * hh, w, hh * 1.02, hh * .42); fs48(c, q(mix(rgb(col), INK, .10 * (i % 2))), 10, ink); line(c, [(x + w * .06, y + (i + .42) * hh), (x + w * (.40 + .12 * (i % 3)), y + (i + .42) * hh)], 5, ink, .30)
def hut53(c, x, y, s, t=0.0, tod='dusk', on=0.0, door=0.0):
    """The hut of the ski patrol. x, y: the snow in front of it; s: how wide. on: light in the windows."""
    T = TOD53[tod]; lit = T['lit'] * .92; ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); w, h = s, s * .46; c.set_line_join(cairo.LINE_JOIN_ROUND); [line(c, [(s * v, -h * .2), (s * (v + .03), -h * 1.14)], s * .030, ink) or line(c, [(s * v, -h * .2), (s * (v + .03), -h * 1.14)], s * .016, q(k_)) for v, k_ in ((-.60, 'F0283C'), (-.565, 'F0283C'))]
    logs53(c, -w * .5, -h, w, h, lit); poly(c, [(-w * .5, -h), (0, -h - s * .36), (w * .5, -h)]); fs48(c, q('7A4E36'), 12, ink); [line(c, [(-w * (.5 - .125 * i), -h - s * .09 * i), (w * (.5 - .125 * i), -h - s * .09 * i)], 6, ink, .4) for i in range(1, 4)]
    for m in (-1, 1): poly(c, [(m * -.02 * s, -h - s * .44), (m * w * .62, -h + s * .055), (m * w * .60, -h - s * .02), (m * w * .60, -h - s * .06), (0, -h - s * .52)]); fs48(c, q('5A3A2C'), 10, ink)
    path(c, ('M', -w * .66, -h + s * .03), ('C', -w * .70, -h - s * .06, -w * .60, -h - s * .10, -w * .54, -h - s * .10), ('L', -s * .05, -h - s * .56), ('C', 0, -h - s * .62, 0, -h - s * .62, s * .05, -h - s * .56), ('L', w * .54, -h - s * .10), ('C', w * .60, -h - s * .10, w * .70, -h - s * .06, w * .66, -h + s * .03), ('C', w * .60, -h + s * .05, w * .55, -h - s * .01, w * .50, -h - s * .03), ('L', 0, -h - s * .44), ('L', -w * .50, -h - s * .03), ('C', -w * .55, -h - s * .01, -w * .60, -h + s * .05, -w * .66, -h + s * .03), 'Z'); fs48(c, T['load'][0], 11, ink)
    rr(c, -w * .115, -h * .80, w * .23, h * .80, 8); fs48(c, q('4A6A8C' if on < .5 else 'FFC46A'), 11, ink); c.new_path(); c.arc(w * .075, -h * .40, s * .013, 0, 7); fillc(c, q('FFC52E')); rr(c, -w * .065, -h * .70, w * .13, h * .24, 6); fs48(c, mix(rgb('141B50'), rgb('FFD27A'), on), 9, ink)
    for m in (-1, 1): X = m * w * .315; rr(c, X - s * .105, -h * .76, s * .21, h * .42, 8); fs48(c, mix(rgb('141B50'), rgb('FFD27A'), on), 12, ink); line(c, [(X, -h * .76), (X, -h * .34)], 9, ink); line(c, [(X - s * .10, -h * .55), (X + s * .10, -h * .55)], 9, ink); line(c, [(X - s * .07, -h * .62), (X - s * .03, -h * .72)], 7, (1, 1, 1), .28 * (1 - on)); oval(c, X, -h * .315, s * .125, s * .020); fs48(c, T['load'][0], 8, ink)
    rr(c, -s * .27, -h - s * .19, s * .54, s * .135, 10); fs48(c, q('2A3158'), 12, ink); text(c, 'SKI PATROL', 0, -h - s * .092, s * .088, q(PAPER)); [(poly(c, [(X - s * .011, -h - s * .012), (X + s * .011, -h - s * .012), (X, -h + s * L_)]), fillc(c, q('DDEBFF'))) for X, L_ in ((-s * .42, .10), (-s * .37, .06), (-s * .20, .05), (s * .23, .07), (s * .39, .11), (s * .44, .05))]; c.restore()
def fire53(c, x, y, s, t):
    for r_, k_, a in ((1.0, 'FF7A2E', 0), (.68, 'FFB03A', 1.3), (.38, 'FFE9A0', 2.4)): q = 1 + .10 * math.sin(t * 9 + a); path(c, ('M', x - s * .5 * r_, y), ('C', x - s * .62 * r_, y - s * .5 * r_, x - s * .1 * r_, y - s * .5 * r_, x + s * .06 * math.sin(t * 7 + a), y - s * 1.15 * r_ * q), ('C', x + s * .2 * r_, y - s * .6 * r_, x + s * .62 * r_, y - s * .5 * r_, x + s * .5 * r_, y), 'Z'); fillc(c, k_)
def warm53(c, t=0.0, night=True):
    """Inside the hut: a stove, a window, mittens on a line."""
    c.set_source_rgb(*rgb('6A3E30')); c.paint()
    for i in range(12): y = 90 * i - 20; c.rectangle(-10, y, 1100, 86); fillc(c, mix(rgb('9A6242'), rgb('6A3E30'), .25 + .12 * (i % 3))); line(c, [(0, y + 88), (1080, y + 88)], 6, rgb('3A2030'), .8)
    c.rectangle(0, 1010, 1080, 920); lgrad(c, 0, 1010, 0, 1920, ((0, 'B07848'), (1, '5A3430'))); c.fill(); [line(c, [(540 + (x - 540) * .7, 1010), (540 + (x - 540) * 2.2, 1920)], 6, rgb('3A2030'), .5) for x in range(-60, 1200, 150)]; line(c, [(0, 1010), (1080, 1010)], 16, rgb('3A2030'))
    rr(c, 640, 330, 330, 330, 12); lgrad(c, 0, 330, 0, 660, ((0, '0A1238'), (1, '2C4AA6'))); c.fill_preserve(); c.set_source_rgb(*rgb('3A2030')); c.set_line_width(26); c.stroke(); c.save(); c.rectangle(650, 340, 310, 310); c.clip(); R = random.Random(4); [(c.new_path(), c.arc(650 + (R.uniform(0, 310) + 14 * math.sin(t + i)) % 310, 340 + (R.uniform(0, 310) + t * R.uniform(30, 60)) % 310, R.uniform(3, 6), 0, 7), fillc(c, (1, 1, 1), .9)) for i in range(26)]; oval(c, 800, 668, 200, 46); fillc(c, 'A6BCF8'); c.restore(); line(c, [(805, 330), (805, 660)], 14, rgb('3A2030')); line(c, [(640, 495), (970, 495)], 14, rgb('3A2030'))
    spot49(c, 170, 860, 820, 760, rgb('FF9A3C'), .75 + .08 * math.sin(t * 7)); line(c, [(170, -20), (170, 560)], 86, INK); line(c, [(170, -20), (170, 560)], 62, rgb('4A4E70')); rr(c, 20, 560, 300, 400, 40); fs48(c, '3A3F62', 16); rr(c, 66, 640, 208, 190, 26); fs48(c, '1A1022', 13); c.save(); rr(c, 72, 646, 196, 178, 22); c.clip(); fire53(c, 170, 826, 150, t); c.restore(); [line(c, [(66 + 42 * i, 640), (66 + 42 * i, 830)], 9, INK) for i in range(1, 5)]; [line(c, [(60 + 220 * m, 960), (50 + 240 * m, 1030)], 26, INK) for m in (0, 1)]
    P = [(330 + 26 * i, 250 + 60 * math.sin(math.pi * i / 12)) for i in range(13)]; line(c, P, 7, INK); [(fmitt53(c, X, Y, 60, col, .08 * math.sin(t * 1.7 + i))) for i, (X, Y, col) in enumerate(((400, 292, 'FF7A2E'), (500, 312, '2A3158'), (580, 308, '2A3158')))]
def fmitt53(c, x, y, s, col, rot=0.0): c.save(); c.translate(x, y); c.rotate(rot); path(c, ('M', -s * .36, 0), ('L', -s * .40, s * .9), ('C', -s * .40, s * 1.5, s * .40, s * 1.5, s * .40, s * .9), ('L', s * .36, 0), 'Z'); fs48(c, col, 10); oval(c, s * .50, s * .72, s * .19, s * .32, -.4); fs48(c, col, 9); rr(c, -s * .42, -s * .10, s * .84, s * .28, s * .1); fs48(c, 'FFF1D8', 9); c.restore()
# ---------------- a long way up ----------------
def Yc53(x): u = (x - 90) / 850; return 1150 - 610 * clamp(u) ** 1.12 + 10 * math.sin(x / 47) * (0 < u < 1) - max(0, u - 1) * 260 + (0 if u > 0 else 0)
def climb53(c, t=0.0, dark=0.0, at=None, lamp=0.0, way=1, down=0.0, up=0.0, whistle=0.0, boots=1.0, hut_on=0.0):
    """The whole hill from the side: the hut at the bottom, the tree at the top. at: where he is (0 the hut, 1 the tree). down, up: how much of the two ways is drawn. whistle: seconds since the first of three whistles up there."""
    m = lambda a, b: mix(rgb(a), rgb(b), dark); G = cairo.LinearGradient(0, 0, 0, 1000); [G.add_color_stop_rgb(p, *m(a, b)) for p, a, b in ((0, '26287A', '050926'), (.55, '9A4EA6', '12205E'), (1, 'FFB886', '2C4AA6'))]; c.set_source(G); c.paint(); R = random.Random(2)
    if dark > .1: [(c.new_path(), c.arc(R.uniform(0, 1080), R.uniform(0, 640), R.uniform(1, 3), 0, 7), fillc(c, (1, 1, 1), R.uniform(.3, .9) * dark)) for _ in range(110)]
    for x, h, w in ((250, 260, 420), (640, 330, 460), (1050, 250, 380)): poly(c, [(x - w, 960), (x - w * .4, 960 - h * .55), (x, 960 - h), (x + w * .45, 960 - h * .5), (x + w, 960), (x + w, 1400), (x - w, 1400)]); fillc(c, m('8A62B8', '1E2F78'))
    P = [(-300, 2000), (-300, 1166), (-20, 1158)] + [(x, Yc53(x)) for x in range(40, 1400, 14)] + [(1400, 2000)]; poly(c, P); lgrad(c, 0, 500, 0, 1700, ((0, m('F6CFE2', 'A6BCF8')), (.5, m('B49AE6', '566ECC')), (1, m('5C58B8', '1C2A78')))); c.fill(); line(c, P[1:-1], 11, (1, 1, 1), lerp(.9, .5, dark))
    for i, (x, s) in enumerate(((300, 130), (365, 170), (480, 150), (560, 190), (690, 170), (1040, 260), (985, 200))): pine(c, x, Yc53(x) + 8, s, m('2A4A78', '142660'), i)
    for i in range(12): x = R.uniform(0, 1080); y = Yc53(x) + R.uniform(90, 560); pine(c, x, y, R.uniform(60, 130), m('5A5AAE', '1A2C70'), i + 20)
    pine(c, 850, Yc53(850) + 10, 260, m('2A4A78', '142660'), 77); hut_ = (110, 1158)
    c.save(); c.translate(*hut_); c.scale(.30, .30); hut53(c, 0, 0, 560, t, 'night' if dark > .5 else 'dusk', hut_on); c.restore()
    if boots > .02: X, Y = 775, Yc53(775); [line(c, [(X + 13 * k, Y + 4), (X + 15 * k, Y - 26)], 13, INK) or line(c, [(X + 13 * k, Y - 26), (X + 13 * k + 14, Y - 30)], 13, INK) or line(c, [(X + 13 * k, Y - 22), (X + 13 * k + 12, Y - 28)], 7, rgb(YB)) for k in (-1, 1)]
    X0, X1 = 200, 745; W_ = lambda v, o: (lerp(X0, X1, v), Yc53(lerp(X0, X1, v)) - o)
    if down > .01: Q_ = [W_(1 - v * down, 46) for v in [i / 40 for i in range(41)]]; line(c, Q_, 26, INK); line(c, Q_, 13, rgb('6FE7D8')); a, b = Q_[-6], Q_[-1]; an = math.atan2(b[1] - a[1], b[0] - a[0]); poly(c, [(b[0] + 44 * math.cos(an), b[1] + 44 * math.sin(an)), (b[0] + 34 * math.cos(an + 2.0), b[1] + 34 * math.sin(an + 2.0)), (b[0] + 34 * math.cos(an - 2.0), b[1] + 34 * math.sin(an - 2.0))]); fs48(c, '6FE7D8', 9)
    if up > .01:
        n = int(34 * up)
        for i in range(n + 1): v = i / 34; p = W_(v, -34 + 9 * (i % 2)); c.new_path(); c.arc(*p, 8.5, 0, 7); fs48(c, SUN, 5)
    if at is not None:
        X = lerp(X0, X1, at); Y = Yc53(X); sl = math.atan2(Yc53(X + 20) - Yc53(X - 20), 40)
        if lamp > .02: spot49(c, X + 34, Y - 50, 330 * lamp, 330 * lamp, SUN_L, .8 * lamp)
        c.save(); c.translate(X, Y); him53(c, 0, 0, 150, t, .95, hands=((-.2, -.2), (.2, .1)), lean=.30, flip=way, spray=1.0) if way < 0 else (hero(c, 0, 0, 150, feet=((-.10 * math.cos(t * 9), -.05 * max(0, math.sin(t * 9))), (.10 * math.cos(t * 9), -.05 * max(0, -math.sin(t * 9)))), hands=((-.1, .16), (.21, .10)), lean=.32, facing=1, look=(.6, -.4), mood='worried'), lamp46(c, 48, -34, 46, t, 1.0) if lamp > .02 else None); c.restore()
    if whistle > 0:
        for i in range(3): u = whistle - i * .30; X, Y = 775, Yc53(775) - 60; [(c.new_path(), c.arc(X, Y, 40 + 190 * (u - .10 * j), math.pi * .80, math.pi * 1.45), c.set_source_rgba(*rgb('FFE27A'), max(0, .9 - (u - .1 * j) * 1.1)), c.set_line_width(11), c.set_line_cap(cairo.LINE_CAP_ROUND), c.stroke()) for j in range(2) if 0 < u - .1 * j < .8]
def bigword53(c, x, y, a, b, k=1.0, col='6FE7D8', size=150):
    """A number and what it counts."""
    if k <= .02: return
    c.save(); c.translate(x, y); c.scale(k, k); text(c, a, 0, 0, size, rgb(col), stroke=size * .16); text(c, b, 0, size * .52, size * .42, PAPER, stroke=size * .08); c.restore()
# ---------------- from in there ----------------
def flake53(c, x, y, r, a=1.0, rot=0.0, col=(1, 1, 1), lw=.12):
    for i in range(6):
        b = rot + i * math.pi / 3; ex, ey = x + r * math.cos(b), y + r * math.sin(b); line(c, [(x, y), (ex, ey)], r * lw, col, a)
        for v in (.55, .80): px, py = x + r * v * math.cos(b), y + r * v * math.sin(b); [line(c, [(px, py), (px + r * .30 * (1.2 - v) * math.cos(b + m * .9), py + r * .30 * (1.2 - v) * math.sin(b + m * .9))], r * lw * .8, col, a) for m in (-1, 1)]
def _snowwall53(c):
    G = cairo.RadialGradient(540, 760, 40, 540, 900, 1150); [G.add_color_stop_rgb(p, *rgb(q)) for q, p in (('7C9BEE', 0), ('4C6AD0', .40), ('22358E', .78), ('111C5C', 1))]; c.set_source(G); c.paint(); R = random.Random(8); L_ = []
    for _ in range(210): L_.append((R.uniform(-40, 1120), R.uniform(-40, 1960), R.uniform(70, 170)))
    for x, y, r in sorted(L_, key=lambda q: -q[2]):      # packed lumps: a light top, a dark foot
        d = clamp(math.hypot(x - 540, (y - 800) * .8) / 900); n = 9; P = [(x + r * R.uniform(.78, 1.05) * math.cos(i / n * math.tau), y + r * .74 * R.uniform(.78, 1.05) * math.sin(i / n * math.tau)) for i in range(n)]; c.new_path(); m = [((P[i][0] + P[(i + 1) % n][0]) / 2, (P[i][1] + P[(i + 1) % n][1]) / 2) for i in range(n)]; c.move_to(*m[-1])
        for i in range(n): q0 = m[i - 1]; q1 = m[i]; k_ = P[i]; c.curve_to(q0[0] + (k_[0] - q0[0]) * .66, q0[1] + (k_[1] - q0[1]) * .66, q1[0] + (k_[0] - q1[0]) * .66, q1[1] + (k_[1] - q1[1]) * .66, *q1)
        c.close_path(); hi, lo = mix(rgb('9DB6F6'), rgb('2A3E9C'), d), mix(rgb('5470D4'), rgb('16246E'), d); lgrad(c, 0, y - r * .7, 0, y + r * .7, ((0, hi), (1, lo))); c.fill_preserve(); c.set_source_rgba(*mix(rgb('4A64C8'), rgb('121E5C'), d), .38); c.set_line_width(4); c.stroke()
    for _ in range(26): x, y = R.uniform(0, 1080), R.uniform(0, 1920); d = clamp(math.hypot(x - 540, (y - 800) * .8) / 900); flake53(c, x, y, R.uniform(16, 34), .75 * (1 - .6 * d), R.uniform(0, 1))
def inside53(c, t=0.0, glow_=0.0, hole=0.0, face=None, mitten=0.0, whistle=1.0, glove=1.0, crumbs=0.0, twig=1.0):
    """What she sees, head down in the snow: blue, then gold, and then somebody who hangs from the ceiling. hole: how wide it is open; face: what our hero looks like in it (drawn upside down)."""
    c.set_source_surface(tex49('wall', 1080, 1920, _snowwall53), 0, 0); c.paint(); cx, cy = 560, 740
    if glow_ > .01: spot49(c, cx, cy, 760 * (.5 + .5 * glow_), 820 * (.5 + .5 * glow_), rgb('FF9A3C'), .95 * glow_); spot49(c, cx, cy, 420 * glow_, 460 * glow_, rgb('FFE9B0'), .85 * glow_)
    if hole > .01:
        R = random.Random(6); n = 26; rad = [1 + R.uniform(-.09, .09) for _ in range(n)]; P = [(cx + 430 * hole * rad[i] * math.cos(i / n * math.tau), cy + 480 * hole * rad[i] * math.sin(i / n * math.tau)) for i in range(n)]; poly(c, P); c.save(); c.clip(); lgrad(c, 0, cy - 500, 0, cy + 500, ((0, 'FFE9B0'), (.5, 'FFB04A'), (1, 'B8643C'))); c.paint(); [(c.new_path(), c.arc(R.uniform(100, 1000), R.uniform(200, 1250), R.uniform(3, 7), 0, 7), fillc(c, (1, 1, 1), .7)) for _ in range(34)]
        if face is not None: c.save(); c.translate(cx, cy); c.rotate(math.pi); lamp46(c, -236, 120, 200, t, 1.0); bust(c, 40, -20, 176, t, hands=(None, None), **face); c.restore()
        c.restore(); poly(c, P); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*rgb('F4F9FF')); c.set_line_width(26); c.stroke()
    if mitten > .01: L_ = lerp(-420, 0, mitten); c.save(); c.translate(cx + 40, cy + L_ * .3 + 20); c.scale(.55 + .45 * mitten, .55 + .45 * mitten); path(c, ('M', -96, 130), ('C', -130, -30, -100, -170, 0, -176), ('C', 100, -170, 130, -30, 96, 130), ('C', 50, 170, -50, 170, -96, 130), 'Z'); fs48(c, 'FF7A2E', 20); oval(c, 132, -6, 42, 84, .5); fs48(c, 'FF7A2E', 18); c.restore()
    if crumbs > .01:
        R = random.Random(3)
        for i in range(24): u = crumbs * R.uniform(.6, 1.4); X = cx + math.cos(i) * 300 + R.uniform(-60, 60); Y = cy - 60 - 900 * u * u + 200 * u * math.sin(i * 2); oval(c, X, Y, R.uniform(10, 30), R.uniform(8, 22), i); fillc(c, 'F4F9FF', .95)
    if twig > .02:
        for x0, y0, x1, y1, w_ in ((1130, 250, 830, 480, 1.0), (1140, 1010, 900, 900, .8)):
            line(c, [(x0, y0), (x1, y1)], 26 * w_, INK); an = math.atan2(y1 - y0, x1 - x0); L_ = math.hypot(x1 - x0, y1 - y0)
            for i in range(13): v = .10 + .07 * i; px, py = x0 + (x1 - x0) * v, y0 + (y1 - y0) * v; [(line(c, [(px, py), (px + 92 * w_ * (1.1 - v * .5) * math.cos(an + m * .75), py + 92 * w_ * (1.1 - v * .5) * math.sin(an + m * .75))], 22 * w_, INK), line(c, [(px, py), (px + 88 * w_ * (1.1 - v * .5) * math.cos(an + m * .75), py + 88 * w_ * (1.1 - v * .5) * math.sin(an + m * .75))], 11 * w_, mix(rgb('2F7A63'), rgb('1B2A6E'), .45 * (1 - glow_)))) for m in (-1, 1)]
    if glove > .02:
        c.save(); c.translate(235, 1120 + 10 * math.sin(t * 2.2)); c.rotate(.34); path(c, ('M', -130, 420), ('C', -170, 120, -150, -90, -20, -112), ('C', 100, -110, 130, 120, 100, 420), 'Z'); fs48(c, '2A3158', 20)
        if whistle > .02: c.save(); c.translate(96, -84); c.rotate(-.30); rr(c, -120, -48, 216, 96, 22); fs48(c, 'FFC52E', 18); c.new_path(); c.arc(104, 34, 86, 0, 7); fs48(c, 'FFC52E', 18); c.rectangle(-16, -45, 52, 32); fillc(c, INK); c.new_path(); c.arc(104, 34, 28, 0, 7); fs48(c, 'E89A1E', 11); c.restore()
        path(c, ('M', 40, 110), ('C', 60, 20, 60, -20, 96, -52), ('C', 150, -70, 172, -10, 140, 40), ('C', 120, 90, 100, 130, 80, 170), 'Z'); fs48(c, '2A3158', 18); line(c, [(-90, 30), (30, 44)], 9, rgb('5A66A8')); line(c, [(-96, 70), (26, 86)], 9, rgb('5A66A8')); c.restore()
# ---------------- her list ----------------
def tally53(c, x, y, n, s, col, dx=None, part=1.0, w=.11):
    """n strokes, in bundles of five. part: how much of the last one is there."""
    dx = dx or s * 1.5
    for i in range(n):
        g, j = divmod(i, 5); X = x + g * dx; k = part if i == n - 1 else 1.0
        P = [(X + j * s * .24, y), (X + j * s * .24 + s * .03, y + s)] if j < 4 else [(X - s * .14, y + s * .82), (X + s * .92, y + s * .16)]
        if k > .02: line(c, [P[0], (lerp(P[0][0], P[1][0], k), lerp(P[0][1], P[1][1], k))], s * w, col)
def list53(c, x, y, s, t=0.0, past=64, stopped=1, extra=0.0, rot=0.0, first=1.0, doodle=0.0):
    """Her clipboard. x, y: its middle; s: how wide."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s / 700, s / 700); rr(c, -350, -400, 700, 800, 40); fs48(c, 'A8683E', 18); c.rectangle(-305, -330, 610, 690); fs48(c, 'FFF8E8', 9); rr(c, -120, -446, 240, 92, 26); fs48(c, 'C9D0EE', 14); text(c, 'GARY, TODAY', 0, -232, 76, INK); line(c, [(-270, -204), (270, -204)], 7, INK); text(c, 'WENT PAST', -270, -140, 52, rgb('6A6F98'), align='l')
    for r_ in range(3): tally53(c, -262, -112 + 88 * r_, min(25, max(0, past - 25 * r_)), 62, INK, 108)
    text(c, str(past), 262, -140, 72, rgb('D8283C'), align='r'); line(c, [(-270, 168), (270, 168)], 7, INK); text(c, 'STOPPED', -270, 234, 52, rgb('6A6F98'), align='l'); tally53(c, -240, 250, stopped + (1 if extra > .01 else 0), 92, rgb('2E9E5C'), 108, extra if extra > .01 else first, .17)
    if doodle > .02: G_ = rgb('2E9E5C'); c.translate(-108, 296); c.scale(doodle, doodle); c.new_path(); c.arc(0, 0, 40, 0, 7); st48(c, G_, 9); [(c.new_path(), c.arc(m * 14, -3, 5.5, 0, 7), fillc(c, G_)) for m in (-1, 1)]; c.new_path(); c.arc(0, 6, 17, .5, math.pi - .5); st48(c, G_, 7); path(c, ('M', -42, -14), ('C', -40, -62, 40, -62, 42, -14), 'Z'); fs48(c, G_, 7, G_); line(c, [(30, -14), (72, -8)], 11, G_)
    c.restore()

# ---------------- her, as a whole; him, on his stomach ----------------
def pfull53(c, x, y, s, t=0.0, lit=1.0, hands=((-.16, .24), (.16, .24)), lean=0.0, feet=((-.07, 0), (.08, 0)), facing=1, neck=1.0, **k):
    """The woman from the ski patrol from head to toe. x, y: the snow between her boots; s: how tall."""
    ink = mink(lit); q = lambda v: mt(v, lit); w = s * .052; hip = (x - lean * s * .10, y - s * .42); sh = (hip[0] + math.sin(lean) * s * .28, hip[1] - math.cos(lean) * s * .28); r = s * .122
    def arm(h): h = (sh[0] + h[0] * s, sh[1] + h[1] * s); a = (sh[0], sh[1] + s * .05); e = joint(*a, *h, s * .15, s * .15, facing); line(c, [a, e, h], w * 1.85, ink); line(c, [a, e, h], w * 1.10, q(PJK)); c.new_path(); c.arc(*h, w * .82, 0, 7); fs48(c, q('2A3158'), w * .40, ink)
    arm(hands[0])
    for i, (fx, fy) in enumerate(feet): f = (x + fx * s, y + fy * s - s * .05); kn = joint(*hip, *f, s * .195, s * .195, -facing); line(c, [hip, kn, f], w * 2.1, ink); line(c, [hip, kn, f], w * 1.35, q('2A3158')); rr(c, f[0] - s * .042, f[1] - s * .05, s * .115, s * .095, s * .02); fs48(c, q(YB), w * .42, ink)
    A, B = (hip[0], hip[1] - s * .01), (sh[0], sh[1] + s * .05); line(c, [A, B], s * .215, ink); line(c, [A, B], s * .170, q(PJK)); m = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2 + s * .03); line(c, [(m[0] - s * .078, m[1]), (m[0] + s * .078, m[1])], s * .032, q('F4F6FF'))
    if neck > .02: [line(c, [(sh[0] + a * s * .05, sh[1] + s * .02), (sh[0] + s * .012, sh[1] + s * .135)], s * .010, ink) for a in (-1, 1)]; whistle53(c, sh[0] + s * .012, sh[1] + s * .155, s * .075, .25, lit, cord=False)
    arm(hands[1]); phead53(c, sh[0] + math.sin(lean) * r, sh[1] - r * 1.10, r, t, lit=lit, **k); return sh
def crawl53(c, X1, y, t, u=0.0, lit=1.0, look=(.6, .1), mood='worried'):
    """Our hero on his stomach in the tunnel, the lantern in front of him. X1: where the tunnel ends right now."""
    x = X1 - 214 + 10 * math.sin(t * 8); ink = INK; path(c, ('M', -200, y - 70), ('C', x - 200, y - 86, x - 90, y - 70, x - 50, y - 14), ('L', x - 40, y + 70), ('C', x - 160, y + 96, x - 260, y + 96, -200, y + 96), 'Z'); fs48(c, TEAL, 14); line(c, [(-200, y - 6), (x - 96, y - 22)], 30, INK); line(c, [(-200, y - 6), (x - 96, y - 22)], 15, SUN); a = math.sin(t * 13); line(c, [(x - 60, y + 40), (x + 40, y + 86), (x + 128 + 16 * a, y + 34)], 58, INK); line(c, [(x - 60, y + 40), (x + 40, y + 86), (x + 128 + 16 * a, y + 34)], 36, TEAL); c.new_path(); c.arc(x + 128 + 16 * a, y + 34, 31, 0, 7); fs48(c, EMBER, 12); head(c, x, y - 20, 76, mood=mood, look=look, halo=False)
def dawn53(c, t, k=1.0, wig=0.0):
    """Early, before everybody else: two bare feet in the snow, a light, and a bow."""
    slope53(c, t, 'sun', lift=False); fir53(c, 900, 1070, 1200, 'sun', 1); boots53(c, 610, 1110, 260, t, .95, 0, 0); drift53(c, 1120, 'sun', bump=(610, 40, 160), amp=16); K, G = (.05, .07, .19), rgb('FFE2A0'); lamp46(c, 420, 1206, 190, t, 1.0)
    x, y, r = 168, 1210, 56; [foot29(c, x + m * r * 1.05, y - r * .3, r, 0, .96, m, front=True) for m in (-1, 1)]; path(c, ('M', x - 40, -40), ('C', x - 176, 300, x - 176, 800, x - 140, y - 78), ('C', x - 50, y - 52, x + 70, y - 52, x + 142, y - 78), ('C', x + 150, 900, x + 200, 640, x + 262, 330), ('C', x + 280, 200, x + 250, 60, x + 190, -40), 'Z'); fs48(c, K, 8, G); hx, hy = 566, 866      # his coat, his hands, the knot
    A_ = [(x + 200, 250), (x + 330, 560), (hx - 40, hy - 8)]; line(c, A_, 104, G); line(c, A_, 88, K); line(c, [(x + 190, 200), (x + 215, 330)], 88, K); bow53(c, hx, hy, 126 * k, t, 1.0); [(line(c, [(hx - 60, hy + dy), (hx - 6, hy + dy + 4)], 40, G), line(c, [(hx - 60, hy + dy), (hx - 6, hy + dy + 4)], 26, K)) for dy in (-34, 6)]
def whistle53(c, x, y, s, rot=0.0, lit=1.0, k=1.0, cord=True):
    if k <= .02: return
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * k, s * k); c.set_line_join(cairo.LINE_JOIN_ROUND); (line(c, dense49([(.42, .10), (.78, .36), (.60, .74), (.16, .70)], 6), .055, ink), line(c, dense49([(.42, .10), (.78, .36), (.60, .74), (.16, .70)], 6), .026, q('F0283C'))) if cord else None; rr(c, -.62, -.26, .92, .40, .09); fs48(c, q('FFC52E'), .075, ink); c.new_path(); c.arc(.22, .10, .36, 0, 7); fs48(c, q('FFC52E'), .075, ink); c.rectangle(-.14, -.25, .22, .14); fillc(c, ink); c.new_path(); c.arc(.22, .10, .12, 0, 7); fs48(c, q('E89A1E'), .05, ink); line(c, [(-.50, -.14), (-.26, -.14)], .05, (1, 1, 1), .8); c.restore()
def phone53(c, x, y, s, t, rot=0.0, u=0.0, ans=0.0):
    """His phone, on speaker, stuck in the snow."""
    c.save(); c.translate(x, y); c.rotate(rot); spot49(c, 0, 0, s * 1.5, s * 1.7, rgb('8FC4FF'), .5); rr(c, -s * .30, -s * .58, s * .60, s * 1.16, s * .08); fs48(c, '2A3158', s * .05); rr(c, -s * .25, -s * .52, s * .50, s * 1.04, s * .05); fillc(c, '0E1A4A'); text(c, 'SKI PATROL', 0, -s * .30, s * .082, PAPER); text(c, 'ON SPEAKER', 0, -s * .20, s * .052, rgb('6FE7D8')); c.new_path(); c.arc(0, s * .02, s * .13, 0, 7); fillc(c, '39C46D'); b = 1 + .12 * math.sin(t * 12); [(c.new_path(), c.arc(0, s * .02, s * (.16 + .05 * i) * b, 0, 7), c.set_source_rgba(*rgb('39C46D'), .7 - .3 * i), c.set_line_width(s * .016), c.stroke()) for i in (0, 1)]; [(rr(c, -s * .18 + i * s * .06, s * .30 - s * .05 * abs(math.sin(t * 15 + i * 1.7)), s * .034, s * .10 * abs(math.sin(t * 15 + i * 1.7)) + s * .02, s * .015), fillc(c, '6FE7D8')) for i in range(7)]; c.restore()
def tracks53(c, tod='day', n=22, y0=1120, seed=2):
    """What the ones have left who went past."""
    T = TOD53[tod]; col = mix(rgb(T['snow'][2]), rgb(T['ink']), .10); R = random.Random(seed); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n):
        x0 = R.uniform(-500, 500); x1 = x0 + R.uniform(700, 1500); yy = y0 + 20 + 760 * (i + R.random()) / n; b = R.uniform(-50, 60)
        for off in (0, 1): d = (10 + 26 * (yy - y0) / 760) * off; c.new_path(); c.move_to(x0, yy + d - b * .4); c.curve_to(x0 + (x1 - x0) * .35, yy + d + b, x0 + (x1 - x0) * .65, yy + d - b, x1, yy + d + b * .5); c.set_source_rgba(*col, .42); c.set_line_width(4 + 7 * (yy - y0) / 760); c.stroke()

def chip53(c, x, y, label, num, k=1.0, col='FFD24A', size=58, w=None, bg=INK, a=.86):
    """A word and a number on a dark plate. x: its middle."""
    if k <= .02: return
    num = str(num); W_ = w or tw(label, size) + tw(num, size * 1.5) + 96; c.save(); c.translate(x, y); c.scale(k, k); rr(c, -W_ / 2, -size * .92, W_, size * 1.84, size * .5); c.set_source_rgba(*bg, a); c.fill(); text(c, label, -W_ / 2 + 34, size * .35, size, PAPER, align='l'); text(c, num, W_ / 2 - 32, size * .52, size * 1.5, rgb(col), align='r'); c.restore()
def plate53(c, x, y, words, k=1.0, col='FFF8E8', ink=INK, size=62, rot=0.0):
    """A short label on a light plate."""
    if k <= .02: return
    w = tw(words, size) + 60; c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); rr(c, -w / 2, -size * .78, w, size * 1.56, size * .34); fs48(c, col, 10, ink); text(c, words, 0, size * .35, size, ink); c.restore()
def puff53(c, x, y, u, s=200, n=16, seed=1, life=.7, col=(1, 1, 1)):
    """Snow that flies up. u: seconds since."""
    if not 0 < u < life: return
    R = random.Random(seed); v = u / life
    for i in range(n): b = R.uniform(-math.pi * .98, -.06); d = s * R.uniform(.35, 1.15) * out_cubic(v); r = s * R.uniform(.07, .17) * (1 - v * .55); X = x + math.cos(b) * d; Y = y + math.sin(b) * d + s * .9 * v * v; c.new_path(); c.arc(X, Y, r, 0, 7); fillc(c, col, .95 * (1 - v) ** .7)
def place53(c, t, tod='day', bow_=1.0, pants='C8372E', wig=0.0, sign=True, boots=True, more='', k=1.0, tracks=22, bump=50, ski=True, lift=True, sun=None, small=("DIG HIM OUT!", "IT'S PRACTICE."), deep=0.0, moon_=None, dx=0.0):
    """The place: the sign at x -60, the boots at 500, the fir at 850, the snow at 1120."""
    T = TOD53[tod]; slope53(c, t, tod, dx, lift=lift, sun=sun, moon_=moon_); fir53(c, 850, 1090, 1240, tod, 1, .3 * math.sin(t * .9)); (boots53(c, 500, 1120, 250, t, T['lit'], bow_, wig, pants, deep, ski=ski) if boots else None); drift53(c, 1130, tod, x0=-420, x1=1560, bump=(500, bump, 160)); tracks53(c, tod, tracks) if tracks else None
    if sign: sign53(c, -60, 1168, 330, small=small, lit=T['lit'], tod=tod, more=more, k=k)

def upgary53(c, x, y, t, k=.50, lit=.97, wob=0.0):
    """Gary on skis, on his feet for once. x, y: the snow under him."""
    c.save(); c.translate(x, y); c.rotate(wob); [(line(c, [(-150, dy), (130, dy), (176, dy - 8), (200, dy - 34)], 21, mink(lit)), line(c, [(-150, dy), (130, dy), (176, dy - 8), (200, dy - 34)], 10, mt('2FB5A8', lit))) for dy in (-10, 4)]; c.translate(0, -429 * k - 6); c.scale(k, k); c.rotate(math.pi); c.translate(-430, -560 - 180); down53(c, 430, 560, t, 'gary', lit); c.restore()
def jay53(c, x, y, s, t, look=(0, 0), fly=0.0, flip=1, lit=1.0, peck=0.0):
    """A gray jay. They live up there all winter, and they are not afraid of anybody who might have a sandwich. x, y: under its feet; fly: 1 in the air."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.scale(s * flip, s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.rotate(.55 * peck - .30 * fly); f = math.sin(t * 34)
    path(c, ('M', -.30, -.34), ('L', -.98, -.20), ('L', -.96, -.02), ('L', -.26, -.14), 'Z'); fs48(c, q('6E7A9A'), .055, ink)
    if fly < .5: [(line(c, [(a, -.14), (a + .02, 0)], .055, ink), line(c, [(a - .05, 0), (a + .12, 0)], .045, ink)) for a in (-.04, .13)]
    path(c, ('M', -.42, -.30), ('C', -.40, -.04, .16, .02, .34, -.20), ('C', .46, -.36, .40, -.62, .26, -.70), ('C', .02, -.78, -.40, -.62, -.42, -.30), 'Z'); fs48(c, q('B9C2D8'), .060, ink)
    if fly > .5: path(c, ('M', -.10, -.50), ('C', -.30, -.5 - .75 * f, -.62, -.6 - 1.0 * f, -.86, -.5 - .85 * f), ('C', -.60, -.34 - .4 * f, -.30, -.24, .08, -.28), 'Z'); fs48(c, q('8A96B4'), .055, ink)
    else: path(c, ('M', -.02, -.46), ('C', -.28, -.50, -.54, -.32, -.70, -.12), ('C', -.42, -.10, -.10, -.12, .06, -.28), 'Z'); fs48(c, q('8A96B4'), .055, ink)
    hx, hy = .30 + .03 * look[0], -.80 + .03 * look[1]; c.new_path(); c.arc(hx, hy, .27, 0, 7); fs48(c, q('F4F6FF'), .060, ink); path(c, ('M', hx - .27, hy + .02), ('C', hx - .28, hy - .34, hx + .06, hy - .36, hx + .10, hy - .24), ('C', hx - .06, hy - .16, hx - .10, hy - .02, hx - .14, hy + .14), 'Z'); fillc(c, q('4A5474')); poly(c, [(hx + .20, hy - .06), (hx + .46, hy + .03), (hx + .20, hy + .10)]); fs48(c, q('2A2F42'), .045, ink); b_ = (t % 1.9) < .10
    (line(c, [(hx + .02, hy - .02), (hx + .13, hy - .02)], .045, ink) if b_ else (c.new_path(), c.arc(hx + .08 + .02 * look[0], hy - .03, .055, 0, 7), fillc(c, ink), c.new_path(), c.arc(hx + .10, hy - .05, .018, 0, 7), fillc(c, (1, 1, 1)))); c.restore()
