"""Set pieces for Night 44 (somebody falls off his fishing boat at half past three in the morning, a true story). An open sea in four kinds of light whose swells have rows, so that anything can float between two of them (`Sea44`: `S.y(row, x)` is the water line there, `S.draw(c, {row: [function, ...]})` draws something right behind the next row); his old boots as tall sea boots, any way up, with the air in them if one cuts them open (`rb44`); him in the water, held up by them (`him44`), seen half from below (`split44`), from his feet (`toes44`) and from straight above (`top44`); a lobster boat called BACK SOON from behind (`stern44`), from the side (`side44`), its deck (`deck44`), its wheel that turns by itself (`helm44`) and its two bunks (`bunk44`); a cooler with a handle that breaks (`cooler44`), a life jacket on its hook, two blue sharks with an opinion (`shark44`), a burger, a chart with a line on it (`chart44`), an ocean full of light in which one of the spots is a head (`find44`), a rescue helicopter from outside and inside, a fuel gauge, a rescue swimmer, a basket, and a tag that says what is true (`tag44`)."""
import rig
from assets import *
from assets_moose import path, flip_x, mt, mink
from assets_ice import lgrad, soft, sun_, rays, bubble_
from assets_ski import cross_, tick_, shake
from assets_cave import soundword
from assets_sea import pill
from assets_poles import folk26, face26
from assets_roof import view
from assets_white import ring41, barefoot41
from runstory import bow, carrier, RIB
from assets_tide import fd

def q44(v): return rgb(v) if isinstance(v, str) else v
def fs44(c, col, lw, ink=INK): rig.fill_stroke(c, q44(col), lw, q44(ink))
_c44 = {}
def once44(key, w, h, fn, alpha=True):
    if key not in _c44: s, c = surface(w, h, alpha); fn(c); _c44[key] = s
    return _c44[key]
def put44(c, s, x, y, a=1.0, pad=False):
    c.save(); c.set_source_surface(s, x, y); p = c.get_source(); p.set_filter(cairo.FILTER_BILINEAR); (p.set_extend(cairo.EXTEND_PAD) if pad else None); c.paint() if a > .998 else c.paint_with_alpha(a); c.restore()
TOD44 = {
 'night': dict(sky=('060A24', '111F58', '2A4590', '6482C8'), sea=('38589F', '1C3278', '0E1A4C', '070E2E'), crest='A9C0F5', face='4164B4', glint='F0F4FF', lit=.88, star=1.0),
 'late':  dict(sky=('060920', '131C50', '34417F', '7F6CA8'), sea=('4C5594', '22306E', '101A46', '080E2C'), crest='B0B8EA', face='505A9E', glint='EAEAFF', lit=.86, star=.9),
 'dawn':  dict(sky=('34479A', '8A6CB2', 'F2907E', 'FFD28E'), sea=('F0A880', 'A06CA0', '4C5098', '2A3672'), crest='FFE2A8', face='D08E94', glint='FFF4CC', lit=1.0, star=0),
 'day':   dict(sky=('2A7FD6', '58AAEC', '9CD6F6', 'DDF4FB'), sea=('46B8DE', '2390CF', '1668B4', '0E4890'), crest='D4F6FC', face='54C4E4', glint='FFFFFF', lit=1.0, star=0),
}
def P44(tod): return TOD44[tod]
def sky44(c, t, tod='night', hz=740, moon_=None, sun=None, moonr=74):
    P = P44(tod)
    def f(q):
        q.rectangle(0, 0, 1700, hz + 360); lgrad(q, 0, 180, 0, hz + 300, [(p, v) for p, v in zip((0, .42, .78, 1), P['sky'])]); q.fill(); R = random.Random(44)
        if P['star']: [(q.new_path(), q.arc(R.uniform(10, 1690), R.uniform(20, hz + 200), r, 0, 7), q.set_source_rgba(1, 1, 1, R.uniform(.25, .95) * P['star']), q.fill()) for r in [R.choice((1.3, 1.6, 2.1, 2.9, 3.8)) for _ in range(150)]]
        if tod == 'day':
            for x, y, s in ((330, hz + 40, 1.0), (900, hz - 60, 1.3), (1330, hz + 90, .8), (700, hz + 170, .7)): [(q.new_path(), q.arc(x + a * s, y + b * s, r * s, 0, 7), fillc(q, 'FFFFFF', .92)) for a, b, r in ((0, 0, 46), (52, -22, 58), (112, -8, 50), (160, 8, 34), (-44, 12, 30))]; q.rectangle(x - 70 * s, y + 8 * s, 262 * s, 36 * s); fillc(q, 'FFFFFF', .92)
        if tod == 'dawn':
            for x, y, w, h, a in ((500, hz - 40, 330, 16, .55), (1100, hz + 40, 420, 20, .6), (800, hz + 130, 300, 14, .7), (1300, hz - 150, 260, 14, .4)): soft(q, x, y, w, h * 1.5, rgb('FFE0B8'), a)
    put44(c, once44(('sky', tod, hz), 1700, hz + 360, f, False), -310, -300, 1, True)
    if moon_: glow(c, *moon_, moonr * 7, rgb('BFD0FF'), .30); moon(c, *moon_, moonr)
    if sun: sun_(c, sun[0], sun[1], sun[2] if len(sun) > 2 else 74, t, 1.0)
class Sea44:
    """The open sea. Nine rows of swell from the horizon to the lower edge; row k goes up and down at x with S.y(k, x). px: where the light lies on the water."""
    def __init__(s, t, tod='night', hz=740, n=9, amp=1.0, px=None, pw=1.0, dx=0.0, sp=1.0, pa=1.0): s.t, s.tod, s.P, s.hz, s.n, s.amp, s.px, s.pw, s.dx, s.sp, s.pa = t, tod, P44(tod), hz, n, amp, px, pw, dx, sp, pa
    def d(s, k): return (k + 1) / s.n
    def base(s, k): return s.hz + 8 + (H * 1.0 - s.hz) * s.d(k) ** 1.65
    def y(s, k, x):
        d = s.d(k); a = s.amp * (2.5 + 40 * d ** 1.4); L_ = 230 + 1050 * d; u = (x + s.dx * d) * 6.283 / L_ - s.t * s.sp * (1.7 - .7 * d) + k * 1.9; v = (x + s.dx * d) * 6.283 / (L_ * .43) + s.t * s.sp * 1.9 + k * 2.7
        return s.base(k) - a * (.70 * (math.sin(u) - .22 * math.cos(2 * u)) + .22 * math.sin(v))
    def slope(s, k, x): return math.atan((s.y(k, x + 40) - s.y(k, x - 40)) / 80)
    def col(s, k): d = s.d(k); S_ = [rgb(v) for v in s.P['sea']]; q = d * 3; i = min(2, int(q)); return mix(S_[i], S_[i + 1], q - i)
    def row(s, c, k, x0=-330, x1=1410, y1=H + 460):
        d = s.d(k); st = 26; X = [x0 + st * i for i in range(int((x1 - x0) / st) + 2)]; Y = [s.y(k, x) for x in X]; m = min(Y); q = s.col(k)
        c.new_path(); c.move_to(X[0], y1); [c.line_to(*p) for p in zip(X, Y)]; c.line_to(X[-1], y1); c.close_path(); lgrad(c, 0, m, 0, m + 60 + 230 * d, ((0, mix(rgb(s.P['face']), q, .15 + .35 * d)), (1, q))); c.fill()
        line(c, list(zip(X, Y)), 2.2 + 5.5 * d, rgb(s.P['crest']), .55 + .25 * d); R = random.Random(k * 7 + 1)
        for i in range(int(9 - 4 * d)):      # short lines on the back of each swell
            w = (30 + 120 * d) * R.uniform(.5, 1.2); x = (R.uniform(0, 1700) + s.t * s.sp * 14 * (1 if i % 2 else -1) * (.5 + d)) % 1740 - 330; o = (14 + 74 * d) * R.uniform(.35, 1.2); line(c, [(x + w * j / 4, s.y(k, x + w * j / 4) + o) for j in range(5)], 1.8 + 4 * d, rgb(s.P['crest']), .30)
        if s.px is not None:
            for i in range(int(7 + 5 * d)):
                f = math.sin(s.t * 3.1 * (1 + .3 * (i % 3)) + i * 2.3 + k); w = (12 + 74 * d) * R.uniform(.5, 1.3) * s.pw; x = s.px + R.uniform(-1, 1) * (34 + 150 * d) * s.pw + 9 * f; o = R.uniform(.05, 1) * (12 + 86 * d); al = (.35 + .55 * R.random()) * (.6 + .4 * f) * s.pa
                if al > .06: c.save(); c.translate(x, s.y(k, x) + o); oval(c, 0, 0, w * .5, 1.8 + 4.6 * d); fillc(c, s.P['glint'], al); c.restore()
    def draw(s, c, at=None, lo=0, hi=None):
        at = at or {}
        if lo == 0: c.rectangle(-330, s.hz, 1740, H); fillc(c, s.P['sea'][0]); line(c, [(-330, s.hz), (1410, s.hz)], 3, rgb(s.P['crest']), .7)
        [f() for f in at.get(-1, ())]
        for k in range(lo, s.n if hi is None else hi): s.row(c, k); [f() for f in at.get(k, ())]
def rings44(c, x, y, r, t, col='FFFFFF', a=.5, n=3, sp=.6, sq=.24, w=5):
    """Rings that go out over the water."""
    for i in range(n): u = (t * sp + i / n) % 1; oval(c, x, y, r * (.5 + 1.1 * u), r * (.5 + 1.1 * u) * sq); c.set_source_rgba(*q44(col), a * (1 - u) * min(1, u * 5)); c.set_line_width(w * (1 - .5 * u)); c.stroke()
def splash44(c, x, y, u, s=1.0, col='DDE9FF', seed=3, n=22, dur=.95):
    """Water that goes up and comes down again."""
    if not 0 < u < dur: return
    k = u / dur; R = random.Random(seed); a = 1 - ramp(k, .75, 1)
    for m in (-1, -.55, 0, .55, 1): h = s * (330 - 90 * abs(m)) * math.sin(math.pi * min(1, k * 1.05)) ; w = s * 62; xx = x + m * s * (90 + 190 * k); poly(c, [(xx - w, y), (xx - w * .25 + m * 40 * s, y - h * .7), (xx + m * s * 74, y - h), (xx + w * .35 + m * 34 * s, y - h * .62), (xx + w, y)]); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(*q44(col), a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(8 * s); c.stroke()
    for i in range(n): b = R.uniform(-2.7, -.44); v = R.uniform(420, 1150) * s; xx, yy = x + math.cos(b) * v * u * .62, y + math.sin(b) * v * u + 1500 * s * u * u; (c.new_path(), c.arc(xx, yy, s * R.uniform(7, 19), 0, 7), c.set_source_rgba(*q44(col), a), c.fill_preserve(), c.set_source_rgba(*INK, a), c.set_line_width(5 * s), c.stroke()) if yy < y + 30 else None
# ---------------- the boots ----------------
BT44 = (('M', -.34, -1.36), ('C', -.35, -.92, -.42, -.44, -.42, -.12), ('L', .62, -.12), ('C', .70, -.37, .48, -.51, .22, -.55), ('C', .10, -.66, .13, -.95, .17, -1.36), 'Z')
def rb44(c, x, y, s, rot=0.0, lit=1.0, side=1, tie=1.0, t=0.0, air=None, lace=True, a=1.0, drip=0.0):
    """One of his old boots, as tall as a sea boot. x, y: the middle of its sole; rot: pi is upside down; tie: 1 the red lace is a bow, 0 it has come undone; air: None, or how far down from the sole (0 to 1.36) it is full of air, and then one sees into it."""
    ink = mink(lit); col = mt(fd(EMBER, 'CC8560', .38), lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * side, s); c.set_line_join(cairo.LINE_JOIN_ROUND); lw = .050
    path(c, *BT44); fs44(c, col, lw, ink); c.save(); path(c, *BT44); c.clip(); oval(c, -.40, -.6, .17, .9); fillc(c, ink, .15); oval(c, .30, -.37, .16, .05, .2); fillc(c, (1, 1, 1), .25); [line(c, P_, .024, ink, .30) for P_ in ([(.30, -.30), (.43, -.24)], [(-.30, -.55), (-.18, -.48)], [(-.26, -.98), (-.12, -1.02)])]; rr(c, -.32, -.98, .22, .20, .02); fs44(c, mt('B8705A', lit), .022, ink)
    if air is not None:      # the front of it is glass now
        c.rectangle(-1, -1.5, 2, 1.5); fillc(c, '0E2A62', .92); c.rectangle(-1, -air, 2, air); lgrad(c, 0, -air, 0, 0, ((0, 'BDEBFF'), (1, 'F4FDFF'))); c.fill(); line(c, [(-1 + .1 * i, -air + .014 * math.sin(i * 1.9 + t * 7)) for i in range(21)], .030, (1, 1, 1), .95)
    c.restore(); path(c, *BT44); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke(); rr(c, -.47, -.14, 1.14, .15, .05); fs44(c, mt('5A4C62', lit), lw, ink); [line(c, [(-.34 + .16 * i, -.02), (-.28 + .16 * i, -.10)], .022, ink, .8) for i in range(6)]
    rr(c, -.42, -1.50, .67, .17, .06); fs44(c, mt('E2CDB0', lit), lw, ink); c.restore()
    if lace:
        k = 1.06; W_ = lambda a_, b_: (x + s * (a_ * side * math.cos(rot) - b_ * math.sin(rot)), y + s * (a_ * side * math.sin(rot) + b_ * math.cos(rot))); line(c, [W_(-.40, -.62), W_(-.05, -.56), W_(.19, -.63)], s * .085, ink); line(c, [W_(-.40, -.62), W_(-.05, -.56), W_(.19, -.63)], s * .052, mix(INK, RIB, .3 + .7 * lit)); X, Y = W_(.10, -.62)
        if tie > .5: bow(c, X, Y, s * .36 * out_back(clamp((tie - .5) * 2.6), 2), t, .45, clamp(lit + .15), ink)
        else:
            for m in (-1, 1): Q_ = [(X + m * s * (.05 + .05 * j) + s * .035 * math.sin(t * 2.6 + j * 1.1 + m), Y + s * .105 * j) for j in range(7)]; line(c, Q_, s * .085, ink); line(c, Q_, s * .052, mix(INK, RIB, .3 + .7 * lit))
def sole44(c, x, y, s, rot=0.0, lit=1.0):
    """The sole of a boot that looks at us."""
    ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lw = .045; Q = (('M', -.30, .50), ('C', -.42, .10, -.34, -.10, -.36, -.42), ('C', -.38, -.92, .38, -.96, .36, -.42), ('C', .34, -.10, .40, .10, .30, .50), ('C', .22, .78, -.22, .78, -.30, .50), 'Z'); path(c, *Q); fs44(c, mt('5A4C62', lit), lw * 1.5, ink); c.save(); path(c, *Q); c.clip(); [line(c, [(-.5, b), (0, b + .10), (.5, b)], .062, mix(ink, rgb('5A4C62'), .22)) for b in (-.72, -.54, -.36, -.18, .32, .48, .64)]; c.restore(); oval(c, 0, .06, .16, .11); fs44(c, mt('E2CDB0', lit), .030, ink); text(c, '10', 0, .115, .15, ink); c.restore()
# ---------------- him in the water ----------------
def him44(c, x, yw, r, t, boots=2, up=None, mood='scared', look=(0, 0), hands=None, tie=(1, 0), lit=1.0, tilt=0.0, lean=0.0, wig=0.0, **face):
    """He looks at us from the water. yw: the water line where he is; draw the row in front of him afterwards. boots: 0, 1 (his left arm) or 2, under his arms. hands: instead of the arms that hold the boots. Returns the middle of his head."""
    up = (1.92 if boots == 2 else 1.40 if boots == 1 else .86) if up is None else up; y = yw - r * up; face.setdefault('halo', True); c.save(); c.translate(x, yw); c.rotate(lean); c.translate(-x, -yw)
    B = {1: (1,), 2: (-1, 1)}.get(boots, ())
    for m in B: rb44(c, x + m * r * 1.68, yw - r * (1.22 + .05 * math.sin(t * 2.3 + m)), r * 1.34, math.pi + m * (.10 + wig * .3), lit, -m, tie[0 if m < 0 else 1], t)
    H_ = hands or [None if (-1, 1)[i] in B else ((-1, 1)[i] * 1.7, 1.75) for i in (0, 1)]; bust(c, x, y, r, t, pack=False, hands=H_, bends=(-1, 1), mood=mood, look=look, tilt=tilt, **face)
    for m in B: (arm3(c, (x + m * r * .80, y + r * 1.66), (x + m * r * 2.30, yw - r * .10), (x + m * r * 1.36, yw + r * .10), r * .92) if not (hands and hands[0 if m < 0 else 1]) else None)
    c.restore(); return x, y
def sock44(c, x, y, s, rot=0.0, lit=1.0, hole=False, t=0.0):
    """A foot in a striped sock, toes to the right."""
    ink = mink(lit); Q = (('M', -.20, -.92), ('L', -.22, -.20), ('C', -.24, .08, -.02, .12, .22, .10), ('C', .52, .10, .62, -.10, .46, -.20), ('C', .32, -.28, .20, -.28, .18, -.42), ('L', .18, -.92), 'Z'); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if hole: c.new_path(); c.arc(.55 + .02 * math.sin(t * 9), -.06, .12, 0, 7); fs44(c, mix(MOON, INK, .12 * (1 - lit)), .05, ink)
    path(c, *Q); fs44(c, mt('FFF6E9', lit), .07, ink); c.save(); path(c, *Q); c.clip(); [(c.rectangle(-.5, b, 1, .10), fillc(c, mt(k_, lit))) for b, k_ in ((-.86, 'F0463C'), (-.62, '2BB5A8'), (-.38, 'F0463C'))]; oval(c, .50, -.04, .20, .20); fillc(c, mt('F0463C', lit)); c.restore(); path(c, *Q); c.set_source_rgb(*ink); c.set_line_width(.07); c.stroke(); c.restore()
def legs44(c, x, y, r, t, lit=.9, socks=True, k=1.0):
    """His legs under water, slowly going round. x, y: his belt."""
    ink = mink(lit); w = r * .56
    for m in (-1, 1): a = t * 2.2 + (0 if m < 0 else 2.4); kn = (x + m * r * (.55 + .10 * math.sin(a)), y + r * (1.25 + .10 * math.cos(a)) * k); ft = (kn[0] + r * (.10 * m + .42 * math.cos(a)), kn[1] + r * (1.10 + .22 * math.sin(a)) * k); line(c, [(x + m * r * .30, y - r * .2), kn, ft], w, ink); line(c, [(x + m * r * .30, y - r * .2), kn, ft], w * .72, mt('3A3F70', lit)); sock44(c, ft[0], ft[1] + r * .52, r * .86, .25 * math.cos(a), lit, m > 0, t)
def top44(c, x, y, s, t, boots=True, wave=0.0, lit=1.0, rot=0.0, gold=1.0, ring=1.0):
    """He from straight above. s: how wide his head is."""
    ink = mink(lit); r = s / 2
    if ring > .01: rings44(c, x, y, s * 1.5, t, 'FFFFFF', .55 * ring, 3, .5, 1.0, max(1.5, s * .05))
    c.save(); c.translate(x, y); c.rotate(rot)
    if boots:
        for m in (-1, 1): v = math.sin(t * 11 + m) * wave; c.save(); c.translate(m * r * (1.7 + .35 * wave), -r * .9 * wave - r * .5 * v); c.rotate(m * (.35 + .5 * v)); c.scale(r, r); rr(c, -.42, -.95, .84, 1.7, .40); fs44(c, mt(fd(EMBER, 'CC8560', .38), lit), .16, ink); rr(c, -.30, -.80, .60, 1.3, .30); fillc(c, mt('5A4C62', lit)); c.restore(); line(c, [(m * r * .7, r * .15), (m * r * 1.45, -r * .3 * wave)], r * .62, ink); line(c, [(m * r * .7, r * .15), (m * r * 1.45, -r * .3 * wave)], r * .38, mt(TEAL, lit))
    oval(c, 0, r * .25, r * 1.12, r * .72); fs44(c, mt(TEAL, lit), r * .15, ink); c.new_path(); c.arc(0, 0, r, 0, 7); fs44(c, mt(mix(MOON, GOLD, gold), lit), r * .15, ink); c.new_path(); c.arc(0, -r * .10, r * .86, 0, 7); fs44(c, mt(EMBER, lit), r * .13, ink); path(c, ('M', -r * .72, -r * .62), ('C', -r * .7, -r * 1.55, r * .7, -r * 1.55, r * .72, -r * .62), ('C', r * .3, -r * .95, -r * .3, -r * .95, -r * .72, -r * .62), 'Z'); fs44(c, mt('D9431F', lit), r * .13, ink); c.new_path(); c.arc(0, -r * .10, r * .14, 0, 7); fs44(c, mt('D9431F', lit), r * .07, ink); c.restore()
# ---------------- the boat ----------------
def cooler44(c, x, y, w, h, t=0.0, handle=1.0, lit=1.0, open_=0.0, lid='F4F7FF', body='2F7FD0', stub=0.0, wob=0.0, latch=True):
    """A big plastic cooler. x, y: the middle of its lower edge. handle: 1 whole, 0 gone (then two ends of it are left, and stub moves one of them)."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(wob); lw = max(5, w * .032) if w > 20 else w * .045
    if open_ > .02: c.save(); c.translate(0, -h); c.rotate(-.9 * open_); rr(c, -w * .53, -h * .20, w * 1.06, h * .22, h * .07); fs44(c, q(lid), lw, ink); c.restore()
    rr(c, -w / 2, -h, w, h, h * .10); fs44(c, q(body), lw, ink); c.save(); rr(c, -w / 2, -h, w, h, h * .10); c.clip(); c.rectangle(-w / 2, -h, w * .10, h); fillc(c, (1, 1, 1), .22); c.rectangle(-w / 2, -h * .18, w, h * .2); fillc(c, ink, .18); c.restore(); rr(c, -w * .36, -h * .62, w * .72, h * .34, h * .07); c.set_source_rgba(*ink, .35); c.set_line_width(lw * .7); c.stroke()
    if open_ <= .02: rr(c, -w * .53, -h * 1.10, w * 1.06, h * .24, h * .08); fs44(c, q(lid), lw, ink)
    if latch: rr(c, w * .12, -h * .98, w * .12, h * .24, w * .02); fs44(c, q('C8D2E8'), lw * .7, ink)
    for m in (-1,):      # the handle on the left side
        X = -w / 2; rr(c, X - w * .055, -h * .74, w * .075, h * .14, w * .012); fs44(c, q('E8EDF8'), lw * .7, ink); rr(c, X - w * .055, -h * .34, w * .075, h * .14, w * .012); fs44(c, q('E8EDF8'), lw * .7, ink)
        if handle > .5: line(c, [(X - w * .04, -h * .67), (X - w * .17, -h * .60), (X - w * .17, -h * .34), (X - w * .04, -h * .27)], w * .080, ink); line(c, [(X - w * .04, -h * .67), (X - w * .17, -h * .60), (X - w * .17, -h * .34), (X - w * .04, -h * .27)], w * .044, q('F4F7FF'))
        else:
            for a_, b_, k in ((-.67, -.60, 1), (-.27, -.34, -1)): E_ = (X - w * .13, h * (b_ + .02 * stub * k)); line(c, [(X - w * .04, h * a_), E_], w * .080, ink); line(c, [(X - w * .04, h * a_), E_], w * .044, q('F4F7FF')); poly(c, [(E_[0] - w * .02, E_[1] - h * .05), (E_[0] - w * .055, E_[1] - h * .015), (E_[0] - w * .025, E_[1] + h * .005), (E_[0] - w * .05, E_[1] + h * .045), (E_[0], E_[1] + h * .04)]); fs44(c, q('F4F7FF'), lw * .5, ink)
    c.restore()
def grip44(c, x, y, s, rot=0.0, lit=1.0):
    """The piece of the handle that came along."""
    ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); line(c, [(0, -s * .5), (0, s * .5)], s * .30, ink); line(c, [(0, -s * .5), (0, s * .5)], s * .16, mt('F4F7FF', lit)); [(poly(c, [(-s * .14, m * s * .48), (-s * .05, m * s * .70), (s * .02, m * s * .54), (s * .10, m * s * .66), (s * .14, m * s * .46)]), fs44(c, mt('F4F7FF', lit), s * .05, ink)) for m in (-1, 1)]; c.restore()
def vest44(c, x, y, s, t=0.0, lit=1.0, sad=0.0, sw=1.0):
    """A life jacket that nobody has put on. x, y: the hook."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(.07 * sw * math.sin(t * 1.9)); c.scale(s, s); lw = .035; line(c, [(0, -.02), (0, .10)], .05, ink)
    for m in (-1, 1): path(c, *flip_x([('M', .02, .30), ('C', .04, .16, .10, .06, .20, .06), ('C', .34, .06, .40, .16, .42, .34), ('L', .46, 1.02), ('C', .46, 1.12, .40, 1.14, .30, 1.14), ('L', .04, 1.14), 'Z'], m)); fs44(c, q('FF7A2E'), lw, ink)
    [(c.rectangle(-.47, b, .94, .07), fs44(c, q('F2F5FF'), .018, ink)) for b in (.52, .84)]; line(c, [(0, .30), (0, 1.14)], .030, ink); rr(c, -.09, .62, .18, .10, .02); fs44(c, q('2C3154'), .02, ink)
    if sad > .02: [(oval(c, m * .24, .42, .035, .05), fillc(c, ink, sad)) for m in (-1, 1)]; c.new_path(); c.arc(0, .52, .07, math.pi * 1.15, math.pi * 1.85); c.set_source_rgba(*ink, sad); c.set_line_width(.03); c.stroke()
    c.restore()
def trap44(c, x, y, w, h, lit=1.0, col='FFD23F'):
    """A lobster trap: yellow wire."""
    ink = mink(lit); rr(c, x - w / 2, y - h, w, h, h * .12); fillc(c, mt('3A4270', lit), .75); [line(c, [(x - w / 2 + w * i / 6, y - h * .97), (x - w / 2 + w * i / 6, y - h * .03)], w * .016, mt(col, lit), .9) for i in range(1, 6)]; [line(c, [(x - w * .48, y - h * j / 4), (x + w * .48, y - h * j / 4)], w * .016, mt(col, lit), .9) for j in range(1, 4)]; rr(c, x - w / 2, y - h, w, h, h * .12); c.set_source_rgb(*ink); c.set_line_width(w * .060); c.stroke_preserve(); c.set_source_rgb(*mt(col, lit)); c.set_line_width(w * .030); c.stroke()
def stern44(c, x, y, s, t, lit=1.0, night=1.0, roll=0.0, crew=None, name='BACK SOON', stuff=True, vest=True, wash=1.0):
    """The boat from behind: no wall there, one looks right onto the deck. x, y: the water line in the middle; s: how wide she is. crew: a function (c, x, y, s) for somebody on deck."""
    ink = mink(max(.4, lit)); q = lambda v, k=1.0: mt(v, lit * k); warm = lambda v: mix(q(v), rgb('FFD27A'), .30 * night); c.save(); c.translate(x, y); c.rotate(roll); c.scale(s, s); lw = .013
    if night > .02: glow(c, 0, -.62, .95, rgb('FFE2A0'), .55 * night)
    # wheelhouse
    c.rectangle(-.29, -.95, .58, .68); fs44(c, warm('F4F1EA'), lw, ink); c.rectangle(-.29, -.45, .58, .05); fillc(c, q('1F8F86'))
    rr(c, -.20, -.84, .20, .56, .02); fs44(c, mix(q('FFC861', .9), q('8FB6D8'), 1 - night), lw, ink); rr(c, .06, -.82, .19, .20, .02); fs44(c, mix(q('FFC861'), q('8FB6D8'), 1 - night), lw, ink); line(c, [(.155, -.82), (.155, -.62)], .008, ink)
    rr(c, -.36, -1.02, .72, .085, .03); fs44(c, q('1F8F86'), lw, ink); rr(c, -.25, -1.155, .50, .125, .02); fs44(c, warm('FFF6E2'), lw, ink); text(c, name, 0, -1.062, .084, ink)
    line(c, [(.0, -1.155), (0, -1.50)], .020, ink); line(c, [(-.09, -1.36), (.09, -1.36)], .014, ink); c.new_path(); c.arc(0, -1.52, .022, 0, 7); fs44(c, 'FFFFFF' if night > .3 else 'E6ECFA', .008, ink); (glow(c, 0, -1.52, .20, (1, 1, 1), .8 * night) if night > .02 else None)
    if vest: vest44(c, -.243, -.80, .165, t, lit, 0, .6)
    # deck and sides
    poly(c, [(-.40, -.135), (-.30, -.275), (.30, -.275), (.40, -.135)]); fs44(c, warm('C9B8A0'), lw, ink); [line(c, [(-.40 + .1 * i, -.135), (-.30 + .075 * i, -.275)], .005, ink, .35) for i in range(1, 8)]
    if stuff: trap44(c, .215, -.225, .15, .10, lit); trap44(c, .215, -.325, .15, .10, lit); cooler44(c, -.12, -.215, .20, .12, t, 0, lit); cooler44(c, -.11, -.338, .18, .10, t, 1, lit, body='E0453C')
    if crew: crew(c)
    for m in (-1, 1): poly(c, [(m * .40, -.135), (m * .30, -.275), (m * .31, -.42), (m * .47, -.34), (m * .47, -.10)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fs44(c, warm('E8E4DC'), lw, ink)
    path(c, ('M', -.47, -.34), ('L', -.47, -.10), ('C', -.46, .06, -.40, .14, -.34, .16), ('L', .34, .16), ('C', .40, .14, .46, .06, .47, -.10), ('L', .47, -.34), ('L', .41, -.33), ('L', .40, -.130), ('L', -.40, -.130), ('L', -.41, -.33), 'Z'); fs44(c, q('F4F1EA'), lw, ink); c.save(); path(c, ('M', -.47, -.12), ('C', -.46, .06, -.40, .14, -.34, .16), ('L', .34, .16), ('C', .40, .14, .46, .06, .47, -.12), 'Z'); c.clip(); c.rectangle(-.5, -.075, 1, .035); fillc(c, q('1F8F86')); c.rectangle(-.5, .02, 1, .2); fillc(c, q('B4382F')); c.restore()
    if night > .02:
        for m in (-1, 1): rr(c, m * .30 - .045, -1.045, .09, .05, .01); fs44(c, 'FFF6D8', .008, ink); poly(c, [(m * .27, -1.0), (m * .33, -1.0), (m * .46, -.13), (m * .02, -.13)]); g = cairo.LinearGradient(0, -1.0, 0, -.13); g.add_color_stop_rgba(0, 1, .93, .7, .50 * night); g.add_color_stop_rgba(1, 1, .93, .7, .05); c.set_source(g); c.fill(); glow(c, m * .30, -1.02, .22, rgb('FFF3C9'), .9 * night)
    c.restore()
    if wash > .02:
        R = random.Random(5)
        for i in range(26): u = (t * 1.3 + i / 26) % 1; xx = x + s * R.uniform(-.42, .42) * (1 + .7 * u); yy = y + s * (.02 + .30 * u); oval(c, xx, yy, s * (.030 + .06 * u) * R.uniform(.6, 1.3), s * (.014 + .02 * u)); fillc(c, mix(rgb('DCE8FF'), (1, 1, 1), lit * .6), wash * (1 - u) * .85)
def side44(c, x, y, s, t, lit=1.0, night=0.0, face=1, roll=0.0, crew=None, him=None, name='BACK SOON', cool=True, up=0.0):
    """The boat from the side, her bow to the right. x, y: the water line under her middle; s: her length. crew: a function (c) in units of her length for people on deck (deck: y -.085)."""
    ink = mink(max(.4, lit)); q = lambda v, k=1.0: mt(v, lit * k); c.save(); c.translate(x, y); c.rotate(roll); c.scale(s * face, s); lw = .0075; c.set_line_join(cairo.LINE_JOIN_ROUND)
    rr(c, -.02, -.335, .27, .25, .012); fs44(c, q('F4F1EA'), lw, ink); [(rr(c, a, -.305, b, .095, .010), fs44(c, mix(q('FFC861'), q('8FC4E8'), 1 - night), lw, ink)) for a, b in ((.005, .07), (.095, .06))]; poly(c, [(.175, -.305), (.215, -.305), (.243, -.21), (.175, -.21)]); fs44(c, mix(q('FFC861'), q('8FC4E8'), 1 - night), lw, ink); rr(c, -.075, -.365, .36, .036, .012); fs44(c, q('1F8F86'), lw, ink)
    line(c, [(.08, -.365), (.08, -.53)], .009, ink); line(c, [(.08, -.50), (-.03, -.365)], .003, ink); line(c, [(.08, -.50), (.25, -.18)], .003, ink); rr(c, .045, -.425, .07, .025, .008); fs44(c, q('FFFFFF'), lw * .8, ink)
    if crew: c.save(); crew(c); c.restore()
    if cool: cooler44(c, -.27, -.075, .085, .055, t, 0, lit); cooler44(c, -.268, -.135, .078, .046, t, 1, lit, body='E0453C')
    H_ = [('M', -.46, -.115), ('L', .20, -.125), ('C', .33, -.135, .43, -.165, .53, -.215), ('C', .50, -.12, .46, -.03, .40, .045), ('L', -.42, .045), ('C', -.455, .0, -.465, -.06, -.46, -.115), 'Z']; path(c, *H_); fs44(c, q('F4F1EA'), lw * 1.2, ink); c.save(); path(c, *H_); c.clip(); c.rectangle(-.6, -.105, 1.2, .020); fillc(c, q('1F8F86')); c.rectangle(-.6, -.004, 1.3, .08); fillc(c, q('B4382F')); c.restore(); path(c, *H_); c.set_source_rgb(*ink); c.set_line_width(lw * 1.2); c.stroke()
    c.save(); c.translate(.30, -.045); c.scale(face, 1); text(c, name, 0, .0, .040, ink); c.restore(); line(c, [(-.46, -.115), (-.46, -.165)], .008, ink); line(c, [(-.46, -.165), (-.30, -.165)], .006, ink); c.restore()
def deck44(c, t, lit=1.0, broke=0.0, stub=0.0, dy=0.0, him=None, hatch=True):
    """The open end of her deck, from the side: no wall, and behind the edge the sea. Floor at y 1150, the edge at x 300."""
    ink = mink(.95); q = lambda v: mt(v, lit)
    c.rectangle(930, 250, 900, 920); lgrad(c, 930, 0, 1400, 0, ((0, q('E8DCC4')), (1, q('BBA98E')))); c.fill(); [line(c, [(930, 330 + 104 * i), (1500, 330 + 104 * i)], 5, ink, .18) for i in range(9)]; line(c, [(930, 250), (930, 1160)], 14, ink); rr(c, 1010, 560, 230, 620, 16); fs44(c, 'FFC861', 13, ink); rr(c, 1010, 560, 230, 620, 16); c.save(); c.clip(); glow(c, 1120, 760, 420, rgb('FFF3C9'), .8); c.restore()
    rr(c, 780, 300, 700, 66, 20); fs44(c, q('1F8F86'), 13, ink); rr(c, 790, 366, 100, 62, 12); fs44(c, 'FFF6D8', 12, ink)
    c.save(); poly(c, [(790, 430), (890, 430), (980, 1150), (180, 1150)]); g = cairo.LinearGradient(0, 420, 0, 1150); g.add_color_stop_rgba(0, 1, .93, .70, .55); g.add_color_stop_rgba(1, 1, .93, .70, .12); c.set_source(g); c.fill(); c.restore(); glow(c, 840, 410, 330, rgb('FFF3C9'), .95)
    c.rectangle(300, 1150, 1500, 52); fs44(c, q('B79C78'), 12, ink); [line(c, [(300 + 88 * i, 1156), (300 + 88 * i, 1196)], 5, ink, .4) for i in range(1, 13)]; c.rectangle(312, 1204, 1500, 1200); fs44(c, q('F4F1EA'), 12, ink); c.rectangle(318, 1262, 1500, 34); fillc(c, q('1F8F86')); c.rectangle(318, 1430, 1500, 900); fillc(c, q('B4382F'))
    cooler44(c, 742, 1148, 300, 186, t, 0 if broke > .5 else 1, lit, stub=stub); cooler44(c, 752, 948, 270, 150, t, 1, lit, body='E0453C')
def wake44(c, x0, y0, x1, y1, w0, w1, t, a=.8, n=40, col='E6EEFF', seed=4):
    """The white road a boat leaves behind. From the boat (x0, y0) to us."""
    R = random.Random(seed)
    for i in range(n): u = ((t * .28 + i / n) % 1) ** 1.3; m = -1 if i % 2 else 1; w = lerp(w0, w1, u); xx = lerp(x0, x1, u) + m * w * R.uniform(.55, 1.0) + 5 * math.sin(t * 3 + i); yy = lerp(y0, y1, u); oval(c, xx, yy, lerp(5, 46, u) * R.uniform(.5, 1.3), lerp(1.6, 9, u)); fillc(c, col, a * (1 - u) ** .7 * R.uniform(.5, 1))
def map44(c, t, k=1.0, u=0.0):
    """From high above and far away: the last lamps of the land, forty miles of nothing, and him. k: how much of the line is there."""
    c.rectangle(-300, -300, W + 600, H + 700); lgrad(c, 0, 300, 0, 1500, ((0, '213B86'), (1, '0A143C'))); c.fill(); R = random.Random(8)
    [line(c, [(x, y), (x + w * .5, y - 7), (x + w, y)], 4, rgb('6E8CDA'), .22) for _ in range(120) for x, y, w in [(R.uniform(-200, 1200), 560 + 1300 * R.random(), R.uniform(26, 70))]]
    path(c, ('M', -300, -300), ('L', W + 300, -300), ('L', W + 300, 470), ('C', 1050, 500, 960, 470, 860, 520), ('C', 760, 572, 700, 520, 600, 560), ('C', 520, 590, 470, 540, 360, 545), ('C', 230, 552, 160, 500, 60, 512), ('L', -300, 540), 'Z'); fs44(c, '2C5A58', 12, '0C1838'); c.save(); path(c, ('M', -300, 380), ('L', W + 300, 330), ('L', W + 300, 470), ('C', 1050, 500, 960, 470, 860, 520), ('C', 760, 572, 700, 520, 600, 560), ('C', 520, 590, 470, 540, 360, 545), ('C', 230, 552, 160, 500, 60, 512), ('L', -300, 540), 'Z'); c.clip(); [(glow(c, x, y, 26, SUN, .7), c.new_path(), c.arc(x, y, 4.5, 0, 7), fillc(c, 'FFE9B0')) for _ in range(46) for x, y in [(R.uniform(0, 1080), R.uniform(395, 540))]]; c.restore()
    x, y = 540, 1010; line(c, [(x - 40, 560), (x - 40, 560)], 4, INK); sweep = .5 + .5 * math.sin(t * 3); glow(c, 600, 548, 60 + 90 * sweep, SUN_L, .8); rr(c, 588, 498, 24, 54, 5); fs44(c, 'FFF6E9', 6)
    yy = lerp(600, y - 74, k); n = int((yy - 600) / 34); [line(c, [(x, 604 + 34 * i), (x, 604 + 34 * i + 17)], 9, PAPER, .95) for i in range(n)]
    if k > .5: pill(c, '40 MILES', x, 772, 66, out_back(ramp(k, .5, .8), 1.7), INK, SUN_L)
    glow(c, x, y, 130, rgb('BFD0FF'), .7); rings44(c, x, y + 6, 84, t, 'CFE0FF', .7, 3, .6, .62, 5); c.save(); c.translate(x, y); head(c, 0, 0, 34, 'scared', halo=False, tilt=.06 * math.sin(t * 7)); c.restore()
    by = y + 128 + 96 * u; bx = x + 8; c.save(); c.translate(bx, by); path(c, ('M', -22, -46), ('L', 22, -46), ('L', 22, 14), ('C', 20, 34, 8, 48, 0, 56), ('C', -8, 48, -20, 34, -22, 14), 'Z'); fs44(c, 'F4F1EA', 7); rr(c, -15, -16, 30, 34, 5); fs44(c, '1F8F86', 5); glow(c, 0, -34, 70, rgb('FFE2A0'), .8); c.restore(); [line(c, [(bx + m * (12 + 7 * j), by - 58 - 13 * j), (bx + m * (18 + 7 * j), by - 68 - 13 * j)], 5, (1, 1, 1), .7 - .12 * j) for m in (-1, 1) for j in range(5)]
# ---------------- on board ----------------
FR44, MATE44 = 23, 22      # his friend and the other one (seeds of face26)
def bibs44(c, x, y, r, col='FFC83A', shirt='C7413B', lit=1.0):
    """Shoulders in yellow oilskins, for a face from face26."""
    ink = mink(lit); q = lambda v: mt(v, lit); path(c, ('M', x - r * 1.5, y + r * 12), ('C', x - r * 1.5, y + r * 1.7, x - r * 1.1, y + r * 1.15, x, y + r * 1.05), ('C', x + r * 1.1, y + r * 1.15, x + r * 1.5, y + r * 1.7, x + r * 1.5, y + r * 12), 'Z'); fs44(c, q(shirt), r * .11, ink); path(c, ('M', x - r * .78, y + r * 12), ('L', x - r * .72, y + r * 2.1), ('L', x + r * .72, y + r * 2.1), ('L', x + r * .78, y + r * 12), 'Z'); fs44(c, q(col), r * .11, ink); [(line(c, [(x + m * r * .55, y + r * 2.15), (x + m * r * .78, y + r * 1.22)], r * .34, ink), line(c, [(x + m * r * .55, y + r * 2.15), (x + m * r * .78, y + r * 1.22)], r * .20, q(col))) for m in (-1, 1)]
def armp44(c, a, e, h, w, sl='C7413B', skin='B9754F', lit=1.0):
    ink = mink(lit); line(c, [a, e, h], w * 1.36, ink); line(c, [a, e, h], w, mt(sl, lit)); c.new_path(); c.arc(h[0], h[1], w * .62, 0, 7); fs44(c, mt(skin, lit), w * .18, ink)
def helm44(c, t, roll=0.0):
    """The wheelhouse. Nobody is there, and the wheel turns by itself."""
    q = lambda v: mt(v, .80); c.rectangle(-300, -300, W + 600, H + 700); lgrad(c, 0, 0, 0, 1700, ((0, '6B5648'), (1, '3E3036'))); c.fill()
    c.save(); rr(c, 60, 430, 960, 420, 26); c.clip(); c.translate(540, 640); c.rotate(roll); c.translate(-540, -640); sky44(c, t, 'night', 690, (830, 560), None, 44); S = Sea44(t, 'night', 690, px=830, amp=.8); S.draw(c, hi=5); path(c, ('M', 330, 900), ('C', 420, 770, 500, 740, 540, 735), ('C', 580, 740, 660, 770, 750, 900), 'Z'); fs44(c, '8FA0CC', 9); c.restore(); rr(c, 60, 430, 960, 420, 26); c.set_source_rgb(*INK); c.set_line_width(20); c.stroke_preserve(); c.set_source_rgb(*q('F4F1EA')); c.set_line_width(8); c.stroke(); line(c, [(540, 430), (540, 850)], 26, INK); line(c, [(540, 430), (540, 850)], 12, q('F4F1EA'))
    c.rectangle(-300, 850, W + 600, 1200); fs44(c, q('8A6A50'), 12); c.rectangle(-300, 850, W + 600, 46); fillc(c, q('B38A66'))
    rr(c, 640, 930, 350, 210, 26); fs44(c, q('2C3154'), 11); g = .75 + .25 * math.sin(t * 5); rr(c, 672, 962, 286, 84, 16); fs44(c, mix(rgb('1E4A3C'), rgb('59F08E'), g), 8); text(c, 'AUTOPILOT', 815, 1022, 52, INK); [(c.new_path(), c.arc(700 + 56 * i, 1094, 15, 0, 7), fs44(c, v, 6)) for i, v in enumerate(('E0453C', 'FFC23D', '59F08E', '6F7CB8', '6F7CB8'))]; glow(c, 815, 1004, 220, rgb('59F08E'), .30 * g)
    X, Y, R_, a = 330, 1120, 236, .16 * math.sin(t * 1.7) + .10 * math.sin(t * 2.9); c.save(); c.translate(X, Y); c.rotate(a)
    for i in range(8): b = i * math.pi / 4; line(c, [(math.cos(b) * 40, math.sin(b) * 40), (math.cos(b) * R_ * 1.24, math.sin(b) * R_ * 1.24)], 30, INK); line(c, [(math.cos(b) * 40, math.sin(b) * 40), (math.cos(b) * R_ * 1.22, math.sin(b) * R_ * 1.22)], 15, rgb('C98A50'))
    for w_, col in ((56, INK), (36, rgb('A8683A'))): c.new_path(); c.arc(0, 0, R_ * .88, 0, 7); c.set_source_rgb(*col); c.set_line_width(w_); c.stroke()
    c.new_path(); c.arc(0, 0, 52, 0, 7); fs44(c, 'FFC23D', 12); c.restore()
    m = 28 * math.sin(t * 1.3); rr(c, 498 + m, 768, 74, 84, 10); fs44(c, 'FF6438', 8); c.new_path(); c.arc(582 + m, 806, 20, -1.4, 1.4); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke(); [line(c, [(520 + m + 26 * i + 7 * math.sin(t * 3 + j * .9 + i), 750 - 16 * j) for j in range(5)], 6, PAPER, .6) for i in (0, 1)]
def bunk44(c, t, awake=0.0, light='night', clk='3:31', look=(0, 0), up=0.0):
    """Two bunks. In the lower one somebody sleeps, the upper one is made. On the post: WAKE ME AT 11:30."""
    L_ = .62 if light == 'night' else .95; q = lambda v, k=1.0: mt(v, L_ * k); ink = mink(L_ + .2); c.rectangle(-300, -300, W + 600, H + 700); lgrad(c, 0, 200, 0, 1700, ((0, q('8E6E56')), (1, q('5C4444')))); c.fill(); [line(c, [(-300, 130 + 118 * i), (W + 300, 130 + 118 * i)], 6, ink, .28) for i in range(16)]
    x, y, r = 830, 560, 92; c.save(); c.new_path(); c.arc(x, y, r, 0, 7); c.clip(); (sky44(c, t, 'night', 560 + 22 * math.sin(t * 1.5), (850, 520), None, 26), c.rectangle(700, 575 + 22 * math.sin(t * 1.5), 260, 200), fillc(c, '16255E')) if light == 'night' else (c.rectangle(700, 400, 300, 200), fillc(c, 'BFE6FA'), c.rectangle(700, 572 + 18 * math.sin(t * 1.5), 260, 200), fillc(c, '2390CF')); c.restore(); c.new_path(); c.arc(x, y, r, 0, 7); c.set_source_rgb(*ink); c.set_line_width(38); c.stroke_preserve(); c.set_source_rgb(*q('D9A441')); c.set_line_width(20); c.stroke()
    (glow(c, 830, 560, 460, rgb('BFD0FF'), .30) if light == 'night' else glow(c, 830, 560, 620, rgb('FFF0C8'), .55))
    def bed(yy, col, flat): rr(c, -80, yy, 1130, 92, 16); fs44(c, q('F4EBDD'), 11, ink); rr(c, 40, yy - 74, 250, 96, 40); fs44(c, q('FFFFFF'), 10, ink); path(c, *((('M', 270, yy + 60), ('L', 270, yy - 26), ('L', 1060, yy - 26), ('L', 1060, yy + 60), 'Z') if flat else (('M', 250, yy + 62), ('C', 270, yy - 130, 420, yy - 150, 560, yy - 128), ('C', 760, yy - 100, 900, yy - 96, 1060, yy - 40), ('L', 1060, yy + 62), 'Z'))); fs44(c, q(col), 11, ink)
    bed(800, '4A7FB8', True); [line(c, [(270, 800 + 60 - 28 * i), (1060, 800 + 60 - 28 * i)], 5, ink, .3) for i in (1, 2)]; path(c, ('M', 92, 756), ('C', 120, 786, 200, 786, 236, 754)); c.set_source_rgba(*ink, .5); c.set_line_width(8); c.stroke(); c.rectangle(-100, 890, 1180, 52); fs44(c, q('A87C58'), 11, ink)
    if awake < .5: h = 5 * math.sin(t * 2.2); c.save(); c.translate(190, 1090 + h * .3); c.rotate(-1.32); face26(c, 0, 0, 96, FR44, mood='calm', blink=1, lit=L_ + .15); c.restore(); bed(1160 - h, 'C7413B', False); [(c.rectangle(330 + 150 * i, 1130 - 10 * i, 46, 90), fillc(c, q('FFC83A'), .8)) for i in range(5)]
    else:
        bed(1160, 'C7413B', False); fy = lerp(1040, 1000, up); bibs44(c, 330, fy, 104, '5E7FC0', '3E5AA0', L_); face26(c, 330, fy, 108, FR44, mood='shock', look=look, lit=1.0); path(c, ('M', 150, 1262), ('C', 170, 1150, 480, 1150, 560, 1190), ('L', 1060, 1200), ('L', 1060, 1262), 'Z'); fs44(c, q('C7413B'), 11, ink)
    c.rectangle(-100, 1252, 1180, 700); fs44(c, q('7A5848'), 11, ink); c.rectangle(1046, 380, 60, 1500); fs44(c, q('A87C58'), 11, ink); c.save(); c.translate(925, 1010); c.rotate(.05 + .015 * math.sin(t * 1.5)); rr(c, -118, -88, 236, 160, 8); fs44(c, 'FFE169', 9, ink); text(c, 'WAKE ME', 0, -18, 50, INK); text(c, 'AT 11:30', 0, 40, 50, INK); c.new_path(); c.arc(0, -78, 11, 0, 7); fs44(c, 'E0453C', 5, ink); c.restore()
    rr(c, 330, 480, 260, 120, 18); fs44(c, '1C2038', 11, ink); text(c, clk, 460, 568, 84, rgb('FF6B4A')); glow(c, 460, 540, 170, rgb('FF6B4A'), .25)
def hand44(c, x, y, s, rot=0.0, skin='B9754F', lit=1.0, point=True):
    """A hand that points (up at rot 0)."""
    ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lw = .055; q = mt(skin, lit)
    (rr(c, -.13, -1.02, .26, .75, .13), fs44(c, q, lw, ink)) if point else None; rr(c, -.36, -.46, .72, .74, .26); fs44(c, q, lw, ink); [(rr(c, -.02 + .17 * i, -.52 + .05 * i, .20, .42, .10), fs44(c, q, lw * .8, ink)) for i in range(2)]; rr(c, -.52, -.24, .46, .24, .12); fs44(c, q, lw, ink); rr(c, -.36, .22, .72, 1.6, .10); fs44(c, mt('C7413B', lit), lw, ink); c.restore()
def chart44(c, t, k=1.0, ring=0.0, blob=0.0, hand=None, z0=540):
    """A sea chart: the coast on top, one dead straight line to the south with the hours on it, and a ring round one of them."""
    c.rectangle(-300, -300, W + 600, H + 700); fillc(c, 'F1E3C2'); R = random.Random(4); [line(c, [(-300, 120 + 190 * i), (W + 300, 120 + 190 * i)], 3, rgb('B79C6A'), .5) for i in range(10)]; [line(c, [(80 + 184 * i, -300), (80 + 184 * i, H + 300)], 3, rgb('B79C6A'), .5) for i in range(6)]
    [text(c, str(R.randrange(12, 60)), x, y, 34, rgb('B79C6A')) for _ in range(44) for x, y in [(R.uniform(30, 1050), R.uniform(640, 1800))] if abs(x - 540) > 130 and not (780 < x and 840 < y < 1240)]
    path(c, ('M', -300, -300), ('L', W + 300, -300), ('L', W + 300, 460), ('C', 980, 500, 900, 470, 800, 530), ('C', 720, 580, 640, 520, 560, 560), ('C', 470, 600, 400, 540, 250, 555), ('L', -300, 520), 'Z'); fs44(c, 'D9BE84', 11, '7A5E3C')
    y0, y1 = 590, 1235; yy = lerp(y0, y1, k); line(c, [(540, y0), (540, yy)], 11, rgb('C9313F')); c.save(); c.translate(540, yy); poly(c, [(-24, -30), (24, -30), (0, 16)]); fillc(c, 'C9313F'); c.restore() if k > .02 else c.restore()
    for y, s_, big in ((676, '11:30 PM', 0), (950, '3:30 AM', 1), (1160, '6:05 AM', 0)):
        if yy > y - 6: line(c, [(512, y), (568, y)], 11, rgb('C9313F')); w = tw(s_, 62 if big else 50); (rr(c, 596, y - 44, w + 40, 80, 14), fs44(c, 'FFF6E2' if not big else 'FFE169', 7, '7A5E3C')); text(c, s_, 616, y + 18, 62 if big else 50, INK, align='l')
    if blob > .02: oval(c, 520, 940, 400 * blob, 330 * blob); c.set_source_rgba(.79, .19, .25, .16); c.fill(); oval(c, 520, 940, 400 * blob, 330 * blob); c.set_source_rgba(.79, .19, .25, .8); c.set_line_width(9); c.set_dash([26, 20]); c.stroke(); c.set_dash([])
    if ring > .02:
        c.save(); c.translate(540, 950); c.rotate(-.1); c.scale(1.9, 1); c.new_path(); c.arc(38, 0, 128, -1.9, -1.9 + 6.7 * ring); c.restore(); c.set_source_rgb(*rgb('2D53C8')); c.set_line_width(15); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    if hand: hand44(c, hand[0], hand[1], 210, hand[2], lit=1.0)
# ---------------- sharks, and other thoughts ----------------
def shark44(c, x, y, s, t, face=1, look=(0, 0), brow=0.0, blink=0.0, tilt=0.0, lit=.9, mouth=0.0, turn=0.0, wag=1.0):
    """A blue shark from the side, head to the right. s: its length. brow: what it thinks of it; mouth: -1 not impressed, 1 hungry."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.scale(face, 1); c.rotate(tilt); c.scale(s, s); lw = .011; b = .018 * wag * math.sin(t * 5); c.set_line_join(cairo.LINE_JOIN_ROUND)
    path(c, ('M', -.34, -.01 + b), ('C', -.40, -.03 + b, -.45, -.12 + b * 2, -.50, -.20 + b * 2), ('C', -.47, -.08 + b * 2, -.46, .0 + b * 2, -.49, .10 + b * 2), ('C', -.44, .07 + b * 2, -.39, .04 + b, -.34, .03 + b), 'Z'); fs44(c, q('3E63C4'), lw, ink)
    path(c, ('M', .02, -.09), ('C', -.01, -.16, -.04, -.21, -.09, -.23), ('C', -.09, -.17, -.10, -.12, -.13, -.075), 'Z'); fs44(c, q('3E63C4'), lw, ink); path(c, ('M', .13, .07), ('C', .08, .14, .00, .21, -.09, .24), ('C', -.06, .17, -.02, .12, .01, .07), 'Z'); fs44(c, q('3355B0'), lw, ink)
    B_ = (('M', .50, -.025), ('C', .42, -.09, .28, -.115, .14, -.110), ('C', -.04, -.105, -.22, -.05, -.36, -.02 + b), ('L', -.36, .035 + b), ('C', -.20, .075, .0, .105, .16, .10), ('C', .30, .095, .38, .07, .43, .035), ('C', .47, .02, .52, .005, .50, -.025), 'Z'); path(c, *B_); fs44(c, q('4A78DC'), lw, ink); c.save(); path(c, *B_); c.clip(); path(c, ('M', -.4, .02 + b), ('C', -.1, .02, .10, .045, .30, .015), ('L', .60, .0), ('L', .60, .3), ('L', -.4, .3), 'Z'); fillc(c, q('F2F6FF')); c.restore(); path(c, *B_); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke(); [line(c, [(.165 - .026 * i, -.03), (.158 - .026 * i, .045)], .008, ink, .7) for i in range(4)]
    ex, ey = .315, -.036
    if blink > .5: line(c, [(ex - .030, ey), (ex + .030, ey)], .012, ink)
    else: c.new_path(); c.arc(ex, ey, .040, 0, 7); fs44(c, 'FFFFFF', .008, ink); c.new_path(); c.arc(ex + .014 * look[0], ey + .014 * look[1], .023, 0, 7); fillc(c, INK); c.new_path(); c.arc(ex + .014 * look[0] + .008, ey + .014 * look[1] - .009, .007, 0, 7); fillc(c, 'FFFFFF')
    line(c, [(ex - .045, ey - .055 - .018 * brow), (ex + .040, ey - .050 + .012 * brow)], .013, ink)
    path(c, ('M', .425, .034), ('C', .39, .050 + .020 * mouth, .34, .058 + .016 * mouth, .285, .044 - .022 * mouth)); c.set_source_rgb(*ink); c.set_line_width(.011); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore()
def fin44(c, x, y, s, face=1, lit=.9): ink = mink(lit); path(c, *[('M', x + face * s * .55, y + s * .30), ('C', x + face * s * .30, y - s * .45, x - face * s * .10, y - s * .95, x - face * s * .50, y - s * 1.05), ('C', x - face * s * .32, y - s * .6, x - face * s * .30, y - s * .2, x - face * s * .46, y + s * .30), 'Z']); fs44(c, mt('4A78DC', lit), s * .085, ink)
def burger44(c, x, y, s, t=0.0, steam=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); lw = .035; rr(c, -.50, .20, 1.0, .24, .10); fs44(c, 'E9A24A', lw); rr(c, -.53, .06, 1.06, .19, .09); fs44(c, '7A4630', lw); path(c, ('M', -.56, .02), ('L', .56, .02), ('L', .40, .10), ('L', .22, .06), ('L', .10, .20), ('L', -.06, .07), ('L', -.30, .10), 'Z'); fs44(c, 'FFC93C', lw); path(c, ('M', -.57, .02), *[('C', -.57 + .19 * i + .05, .10, -.57 + .19 * i + .14, .10, -.57 + .19 * (i + 1), .02) for i in range(6)], ('L', .50, -.08), ('L', -.50, -.08), 'Z'); fs44(c, '6BC04B', lw); rr(c, -.48, -.14, .96, .09, .04); fs44(c, 'E0453C', lw)
    path(c, ('M', -.52, -.12), ('C', -.56, -.62, .56, -.62, .52, -.12), 'Z'); fs44(c, 'F0AE55', lw); [(oval(c, a, b, .035, .022, .4), fillc(c, 'FFF0CC')) for a, b in ((-.25, -.30), (-.05, -.40), (.18, -.33), (.32, -.22), (-.36, -.18), (.04, -.24))]; oval(c, -.22, -.38, .12, .04, -.3); fillc(c, (1, 1, 1), .35); c.restore()
    [line(c, [(x + s * (.26 * i) + s * .05 * math.sin(t * 3 + j + i), y - s * (.66 + .09 * j)) for j in range(5)], s * .035, PAPER, .75 * steam) for i in (-1, 0, 1)] if steam > .02 else None
def quote44(c, x, y, k, t=0.0):
    """What he told a newsroom, word for word."""
    if k < .02: return
    with Cam(c, k, x, y, rot=-.03): rr(c, x - 400, y - 235, 800, 470, 12); fs44(c, 'F6F1E4', 11); text(c, 'IN HIS OWN WORDS', x, y - 172, 40, rgb('8A7F70')); line(c, [(x - 350, y - 148), (x + 350, y - 148)], 5, rgb('8A7F70'), .6); text(c, '\u201cYOU JUST GOTTA', x, y - 62, 82, INK); text(c, 'LIVE \u2019TIL', x, y + 28, 82, INK); text(c, 'MORNING.\u201d', x, y + 124, 96, rgb('E0453C')); text(c, 'CBS NEWS', x, y + 190, 36, rgb('8A7F70'))
def job44(c, x, y, k, tick=0.0, t=0.0):
    """A list with one thing on it."""
    if k < .02: return
    with Cam(c, k, x, y, rot=.03 + .01 * math.sin(t * 2)):
        rr(c, x - 330, y - 200, 660, 400, 14); fs44(c, 'FFF6E2', 11); [line(c, [(x - 300, y - 60 + 66 * i), (x + 300, y - 60 + 66 * i)], 4, rgb('9CC4E8'), .8) for i in range(4)]; line(c, [(x - 236, y - 190), (x - 236, y + 190)], 4, rgb('F0A0A0'), .9); text(c, 'TO DO TONIGHT', x + 20, y - 108, 62, rgb('E0453C')); rr(c, x - 208, y - 38, 56, 56, 8); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); text(c, 'LIVE TILL', x - 130, y + 12, 66, INK, align='l'); text(c, 'MORNING', x - 130, y + 82, 66, INK, align='l'); (tick_(c, x - 178, y - 14, 34, tick) if tick > 0 else None)
# ---------------- half from below ----------------
def split44(c, t, wl=720, tod='night', at=None, over=None, amp=11, moon_=(820, 480), deep=1.0, hz=None):
    """Above and under the water in one picture. wl: where the water begins. at: draws him, over both halves; what is below the line turns blue afterwards. over: things that stay clear (labels)."""
    P = P44(tod); w = lambda x: wl + amp * (math.sin(x * .0085 - t * 1.7) + .35 * math.sin(x * .021 + t * 2.3)); sky44(c, t, tod, wl - 60 if hz is None else hz, moon_ if P['star'] else None, None if P['star'] else (820, 520, 60))
    S = Sea44(t, tod, wl - 60 if hz is None else hz, px=moon_[0], amp=.5); S.draw(c, hi=3)
    X = list(range(-330, 1430, 24)); body = lambda: (c.new_path(), c.move_to(-330, H + 460), [c.line_to(x, w(x)) for x in X], c.line_to(1430, H + 460), c.close_path())
    top, low = (rgb('2F62C4'), rgb('050B2C')) if P['star'] else (rgb('38B0DC'), rgb('0C3F86')); body(); lgrad(c, 0, wl, 0, wl + 900 / deep, ((0, top), (.5, mix(top, low, .6)), (1, low))); c.fill()
    for i in range(5): x = 120 + 210 * i + 40 * math.sin(t * .5 + i); poly(c, [(x, wl + 10), (x + 70, wl + 10), (x - 60 + 50 * math.sin(t * .4 + i), wl + 860), (x - 220, wl + 860)]); g = cairo.LinearGradient(0, wl, 0, wl + 860); g.add_color_stop_rgba(0, .8, .9, 1, .17); g.add_color_stop_rgba(1, .8, .9, 1, 0); c.set_source(g); c.fill()
    if at: at(w)
    c.save(); body(); c.clip(); c.set_source_rgba(*mix(top, low, .3), .30); c.paint(); c.restore(); line(c, [(x, w(x)) for x in X], 11, rgb(P['crest']), .95); line(c, [(x, w(x) + 12) for x in X], 5, (1, 1, 1), .28)
    R = random.Random(6); [(bubble_(c, x + 9 * math.sin(t * 3 + i), y, r, .5)) for i in range(16) for x, r in [(R.uniform(40, 1040), R.uniform(4, 11))] for y in [wl + 30 + (R.uniform(0, 900) - t * 70) % 900]]
    if over: over(w)
    return w
def body44(c, x, yw, r, t, boots=2, tie=(1, 0), air=None, up=1.92, mood='calm', look=(0, 0), legs=True, lit=1.0, hands=None, **face):
    """All of him in the water, from the front. air: how far down the boots are full of it (one sees into them then)."""
    if legs: legs44(c, x, yw + r * 1.75, r * .98, t, lit)
    y = yw - r * up
    for m in ((-1, 1) if boots == 2 else (1,) if boots == 1 else ()): rb44(c, x + m * r * 1.70, yw - r * (1.22 + .05 * math.sin(t * 2.3 + m)), r * 1.34, math.pi + m * .10, lit, -m, tie[0 if m < 0 else 1], t, air)
    c.save(); c.rectangle(-400, -400, W + 800, yw + r * 2.25 + 400); c.clip(); bust(c, x, y, r, t, pack=False, hands=hands or [None if boots == 2 or (boots == 1 and i == 1) else ((-1, 1)[i] * 2.0, 2.2) for i in (0, 1)], bends=(-1, 1), mood=mood, look=look, halo=False, **face); c.restore(); path(c, ('M', x - r * 1.20, yw + r * 2.2), ('C', x - r * .9, yw + r * 2.6, x + r * .9, yw + r * 2.6, x + r * 1.20, yw + r * 2.2)); c.set_source_rgb(*INK); c.set_line_width(r * .115); c.stroke()
    for m in ((-1, 1) if boots == 2 else (1,) if boots == 1 else ()): arm3(c, (x + m * r * .80, y + r * 1.66), (x + m * r * 2.32, yw - r * .10), (x + m * r * 1.36, yw + r * .12), r * .92) if not hands or not hands[0 if m < 0 else 1] else None
    return x, y
# ---------------- a thousand square miles ----------------
def topsea44(c, t, col=('1C86CC', '0F55A4'), n=150, seed=5, a=.38, z=1.0):
    """The sea from straight above, by day."""
    c.rectangle(-400, -400, W + 800, H + 900); lgrad(c, 0, 0, 900, 1900, ((0, col[0]), (1, col[1]))); c.fill(); R = random.Random(seed)
    for i in range(n): x, y, w = R.uniform(-200, 1280), R.uniform(-100, 2020), R.uniform(50, 150) * z; f = math.sin(t * 1.1 + i); line(c, [(x + w * j / 6, y + 10 * z * math.sin(j * 1.05 + t * 1.4 + i) - 7 * j) for j in range(7)], 6 * z, rgb('8FE0F4'), a * (.55 + .45 * f))
def spots44(seed=11, n=120):
    """Where the light glitters. Always the same places; he is not one of them."""
    R = random.Random(seed); out = []
    while len(out) < n:
        x, y, r = R.uniform(40, 1040), R.uniform(400, 1800), R.uniform(13, 31)
        if all(math.hypot(x - a, y - b) > r + q + 26 for a, b, q in out) and math.hypot(x - HIM44[0], y - HIM44[1]) > 74 and not (abs(x - 540) < 330 and 1225 < y < 1430): out.append((x, y, r))
    return out
HIM44 = (772, 1012)
def find44(c, t, wave=0.0, seen=0.0, grid=0.0):
    """The sea by day, full of round spots of light, and one of them is his head. It is not hidden, it is only one of very many."""
    topsea44(c, t, a=.26)
    if grid > .02: [line(c, P_, 4, (1, 1, 1), .22 * grid) for i in range(8) for P_ in ([(154 * i, -300), (154 * i, H + 300)], [(-300, 154 * i + 380), (W + 300, 154 * i + 380)])]
    for i, (x, y, r) in enumerate(once_spots()):
        f = .62 + .38 * math.sin(t * 2.7 + i * 1.7); y += 5 * math.sin(t * 1.6 + i); glow(c, x, y, r * 2.1, rgb('FFF6D0'), .32 * f); c.new_path(); c.arc(x, y, r * (.80 + .20 * f), 0, 7); fillc(c, mix(rgb('FFE394'), rgb('FFFBE8'), f), .95)
        if i % 5 == 0: [line(c, [(x - math.cos(b) * r * 1.6 * f, y - math.sin(b) * r * 1.6 * f), (x + math.cos(b) * r * 1.6 * f, y + math.sin(b) * r * 1.6 * f)], r * .16, (1, 1, 1), .8 * f) for b in (0, 1.57)]
        if i % 7 == 3: oval(c, x + r * .1, y - r * .5, r * .55, r * .22, -.3); fillc(c, 'FFC861', .55)
    top44(c, HIM44[0], HIM44[1] + 5 * math.sin(t * 1.6), 47, t, True, wave, 1.0, .3, 1.0, .35 + .65 * wave)
_sp = []
def once_spots():
    if not _sp: _sp.extend(spots44())
    return _sp
def rhode44(c, x, y, s, a=1.0):
    """The smallest state, laid on the water: a thousand square miles of land."""
    Q = [(-.30, -.50), (.16, -.50), (.17, -.36), (.27, -.33), (.26, -.18), (.34, -.12), (.36, .10), (.30, .30), (.24, .16), (.19, .02), (.13, .12), (.17, .30), (.10, .42), (-.02, .47), (-.20, .52), (-.34, .50), (-.30, .30)]; c.save(); c.translate(x, y); c.scale(s, s); poly(c, Q); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(1, .88, .54, .30 * a); c.fill_preserve(); c.set_source_rgba(1, .93, .7, a); c.set_line_width(.022); c.set_dash([.05, .035]); c.stroke(); c.set_dash([]); c.restore()
# ---------------- somebody comes ----------------
def heli44(c, x, y, s, t=0.0, face=1, tilt=0.0, lit=1.0, door=None, line_=0.0, blur=1.0):
    """The rescue helicopter from the side, white and orange. s: its length. door: somebody in it. line_: how much rope hangs out."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.scale(face, 1); c.rotate(tilt); c.scale(s, s); lw = .0095; c.set_line_join(cairo.LINE_JOIN_ROUND); f = lambda col, k=1.0: fs44(c, q(col), lw * k, ink)
    [line(c, P_, .013, ink) for P_ in ([(-.08, .10), (-.10, .165)], [(.24, .10), (.25, .165)])]; [(c.new_path(), c.arc(a, .175, .026, 0, 7), f('5A6080')) for a in (-.10, .25)]
    path(c, ('M', -.12, -.035), ('C', -.30, -.045, -.50, -.050, -.60, -.045), ('L', -.655, -.19), ('L', -.600, -.19), ('L', -.52, -.080), ('C', -.38, -.10, -.22, -.12, -.10, -.13), 'Z'); f('FF7A2E'); path(c, ('M', -.60, -.04), ('L', -.68, .0), ('L', -.62, .012), ('L', -.52, -.02), 'Z'); f('F4F7FF')
    B_ = (('M', -.18, .055), ('C', -.21, -.10, -.10, -.150, .06, -.150), ('C', .22, -.150, .33, -.085, .385, .01), ('C', .42, .07, .37, .115, .22, .115), ('L', -.06, .115), ('C', -.13, .115, -.17, .10, -.18, .055), 'Z'); path(c, *B_); f('F8FAFF'); c.save(); path(c, *B_); c.clip(); c.rectangle(-.25, .040, .8, .1); fillc(c, q('FF7A2E')); poly(c, [(.20, -.2), (.30, -.2), (.20, .2), (.10, .2)]); fillc(c, q('FF7A2E')); c.restore(); path(c, *B_); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    path(c, ('M', .215, -.120), ('C', .30, -.090, .355, -.040, .372, .018), ('L', .235, .018), 'Z'); f('8FD0F4'); rr(c, -.075, -.105, .175, .165, .018); f('2C3154'); c.save(); rr(c, -.075, -.105, .175, .165, .018); c.clip(); (door(c) if door else None); c.restore(); rr(c, -.075, -.105, .175, .165, .018); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke(); c.save(); c.translate(.03, .097); c.scale(face, 1); text(c, 'RESCUE', 0, 0, .042, q(PAPER)); c.restore()
    rr(c, -.06, -.195, .19, .055, .02); f('D4DCEE'); line(c, [(.03, -.195), (.03, -.235)], .020, ink); w = .55 * abs(math.cos(t * 29)) + .05; line(c, [(.03 - .60, -.238), (.03 + .60, -.238)], .012, ink, .22 * blur); line(c, [(.03 - w, -.238), (.03 + w, -.238)], .015, ink, .9); a = t * 26; [line(c, [(-.628, -.12), (-.628 + .085 * math.cos(a + b), -.12 + .085 * math.sin(a + b))], .011, ink, .85) for b in (0, math.pi)]
    if line_ > .01: line(c, [(.10, -.10), (.13, -.10)], .016, ink); line(c, [(.125, -.10), (.125, line_)], .005, ink)
    c.restore()
def fuel44(c, x, y, s, k, t=0.0, lit=1.0):
    """A fuel gauge. k: 0 empty, 1 full."""
    c.new_path(); c.arc(x, y, s, 0, 7); fs44(c, '10142E', s * .09); c.new_path(); c.arc(x, y, s * .93, 0, 7); c.set_source_rgb(*rgb('C8D2E8')); c.set_line_width(s * .045); c.stroke(); A = lambda v: math.pi * (1.22 - (1.44 * v)) * -1 - math.pi * 0
    ang = lambda v: math.pi + (-.22 + 1.44 * v) * math.pi
    for i in range(9): a = ang(i / 8); line(c, [(x + math.cos(a) * s * .80, y + math.sin(a) * s * .80), (x + math.cos(a) * s * (.62 if i % 4 == 0 else .70), y + math.sin(a) * s * (.62 if i % 4 == 0 else .70))], s * (.055 if i % 4 == 0 else .03), rgb('FF5A4A') if i < 2 else PAPER)
    c.new_path(); c.arc(x, y, s * .86, ang(0), ang(.16)); c.set_source_rgb(*rgb('FF5A4A')); c.set_line_width(s * .06); c.stroke(); a = ang(0); text(c, 'E', x + math.cos(a) * s * .44, y + math.sin(a) * s * .44 + s * .09, s * .26, rgb('FF7A6A')); a = ang(1); text(c, 'F', x + math.cos(a) * s * .44, y + math.sin(a) * s * .44 + s * .09, s * .26, PAPER); text(c, 'FUEL', x, y + s * .62, s * .20, PAPER)
    a = ang(k); line(c, [(x - math.cos(a) * s * .14, y - math.sin(a) * s * .14), (x + math.cos(a) * s * .72, y + math.sin(a) * s * .72)], s * .055, rgb('FFC23D')); c.new_path(); c.arc(x, y, s * .10, 0, 7); fs44(c, 'FFC23D', s * .03)
def swimmer44(c, x, y, r, t, talk=0.0, look=(0, 0), hands=None, lit=1.0, tilt=0.0, happy=False):
    """The rescue swimmer: orange suit, bright helmet, mask and snorkel. x, y: the middle of the face."""
    ink = mink(lit); q = lambda v: mt(v, lit); sk = q('C98A62'); path(c, ('M', x - r * 1.35, y + r * 8), ('C', x - r * 1.38, y + r * 1.8, x - r * 1.1, y + r * 1.15, x, y + r * 1.0), ('C', x + r * 1.1, y + r * 1.15, x + r * 1.38, y + r * 1.8, x + r * 1.35, y + r * 8), 'Z'); fs44(c, q('FF6A2A'), r * .11, ink); [line(c, [(x + m * r * .52, y + r * 1.25), (x + m * r * .40, y + r * 5)], r * .34, q('2C3154')) for m in (-1, 1)]; rr(c, x - r * .55, y + r * 2.0, r * 1.1, r * .34, r * .08); fs44(c, q('F2F5FF'), r * .08, ink)
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); lw = .10; c.set_line_join(cairo.LINE_JOIN_ROUND); c.new_path(); c.arc(0, .02, .94, 0, 7); fs44(c, sk, lw, ink); path(c, ('M', -1.02, .30), ('C', -1.20, -1.42, 1.20, -1.42, 1.02, .30), ('C', .92, .05, .84, -.22, .72, -.34), ('L', -.72, -.34), ('C', -.84, -.22, -.92, .05, -1.02, .30), 'Z'); fs44(c, q('D8F23C'), lw, ink); line(c, [(-.10, -1.10), (-.10, -.44)], .07, ink, .4); line(c, [(.12, -1.10), (.12, -.44)], .07, ink, .4); rr(c, -.24, -.98, .48, .20, .06); fs44(c, q('F2F5FF'), .06, ink)
    line(c, [(.98, .52), (1.18, .10), (1.20, -1.30)], .24, ink); line(c, [(.98, .52), (1.18, .10), (1.20, -1.30)], .12, q('FF6A2A')); rr(c, -.78, -.36, 1.56, .72, .28); fs44(c, q('2C3154'), lw, ink); rr(c, -.64, -.24, 1.28, .48, .18); fs44(c, mix(q('BDEBFF'), (1, 1, 1), .2), .05, ink)
    for m in (-1, 1):
        ex, ey = m * .30 + look[0] * .08, .0 + look[1] * .06
        if happy: c.new_path(); c.arc(ex, ey + .05, .10, math.pi * 1.1, math.pi * 1.9); c.set_source_rgb(*INK); c.set_line_width(.07); c.stroke()
        else: oval(c, ex, ey, .085, .115); fillc(c, INK); c.new_path(); c.arc(ex + .03, ey - .045, .028, 0, 7); fillc(c, 'FFFFFF')
    line(c, [(-.55, -.16), (-.38, .16)], .045, (1, 1, 1), .7); my = .62
    if talk > .08: oval(c, 0, my, .19, .05 + .14 * min(1, talk)); fs44(c, '6A2430', .06, ink)
    else: c.new_path(); c.arc(0, my - .16, .22, math.pi * .2, math.pi * .8); c.set_source_rgb(*INK); c.set_line_width(.075); c.stroke()
    c.restore()
    for i, h in enumerate(hands or ()): (arm3(c, (x + (-1, 1)[i] * r * .95, y + r * 1.85), h[0], h[1], r, q('FF6A2A'), q('2C3154')) if h else None)
def basket44(c, x, y, s, t, him=None, rope=1.0, sw=0.0):
    """The basket on its rope. x, y: its floor; him: a function (c) that draws who sits in it."""
    c.save(); c.translate(x, y - s * 1.7); c.rotate(sw); c.translate(-x, -(y - s * 1.7)); line(c, [(x, y - s * 6), (x, y - s * 1.62)], 9, INK); [line(c, [(x, y - s * 1.62), (x + m * s * .78, y - s * .52)], 10, INK) for m in (-1, 1)]; oval(c, x, y - s * 1.62, s * .07, s * .09); fs44(c, 'FFC23D', 7)
    if him: him(c)
    for w_, col in ((20, INK), (9, rgb('D4DCEE'))): [line(c, P_, w_, col) for P_ in ([(x - s * .78, y - s * .52), (x + s * .78, y - s * .52)], [(x - s * .78, y - s * .52), (x - s * .66, y), (x + s * .66, y), (x + s * .78, y - s * .52)], [(x - s * .72, y - s * .26), (x + s * .72, y - s * .26)])] + [line(c, [(x + s * (-.52 + .26 * i), y - s * .52), (x + s * (-.44 + .22 * i), y)], w_ * .8, col) for i in range(5)]
    [(rr(c, x + m * s * .80 - s * .10, y - s * .78, s * .20, s * .52, s * .06), fs44(c, 'FF7A2E', 9)) for m in (-1, 1)]; c.restore()
# ---------------- true or not ----------------
def tag44(c, t, S_, y=318, right=996):
    """Says all the time whether this really happened, and turns round when it changes. S_: a list of (second, words, colour) in the order of time."""
    i = max(j for j in range(len(S_)) if S_[j][0] <= t or j == 0); u = t - S_[i][0]; k = 1.0; now = S_[i]
    if i and u < .11: now, k = S_[i - 1], math.cos(u / .11 * math.pi / 2)
    elif i and u < .30: k = out_back((u - .11) / .19, 1.8)
    words, col = now[1], now[2]; w = tw(words, 44) + 118; k = max(.03, k); z = 1 + .16 * math.exp(-((u - .30) / .12) ** 2) * (i > 0); c.save(); c.translate(right - w / 2, y); c.scale(z, k * z); rr(c, -w / 2, -40, w, 80, 40); fs44(c, col, 7, PAPER if now[3:] else INK); text(c, words, 26, 16, 44, INK if col != 'E8375A' else PAPER); X = -w / 2 + 48
    if col == 'E8375A': c.save(); c.translate(X, 0); c.rotate(.75); rr(c, -8, -26, 16, 40, 3); fs44(c, 'FFC23D', 5); poly(c, [(-8, 14), (8, 14), (0, 30)]); fs44(c, 'FFF6E9', 5); rr(c, -8, -32, 16, 10, 3); fs44(c, 'F59AB8', 5); c.restore()      # a pencil
    else: c.new_path(); c.arc(X, 0, 25, 0, 7); fs44(c, '2FB463', 5); line(c, [(X - 11, 1), (X - 3, 10), (X + 12, -9)], 8, PAPER)
    c.restore()
def hours44(c, clk, ap, n, a=1.0, y=214, pop=0.0):
    """After sunrise the bar of the night is full. Then it counts the hours in the water: twelve small lamps, n of them on (the first two were night)."""
    if a <= .01: return
    c.push_group(); rr(c, 84, y - 62, 912, 124, 62); c.set_source_rgba(*INK, .82); c.fill(); text(c, clk, 122, y + 25, 74, PAPER, align='l'); text(c, ap, 128 + tw(clk, 74), y + 25, 36, SUN, align='l'); text(c, 'HOURS IN THE WATER', 700, y - 16, 32, PAPER)
    for i in range(12):
        x = 440 + 47.4 * i; k = clamp(n - i); yy = y + 24; c.new_path(); c.arc(x, yy, 15, 0, 7); c.set_source_rgba(1, 1, 1, .17); c.fill()
        if k > .02: glow(c, x, yy, 34, SUN if i > 1 else rgb('C8D2FF'), .5 * k); c.new_path(); c.arc(x, yy, 15 * out_back(k, 2) * (1 + .5 * pop * (i == int(n) - 1)), 0, 7); fillc(c, SUN if i > 1 else 'DDE4FF')
    g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
def panel44(c, x, y, w, h, fn, k=1.0, rot=0.0):
    if k < .02: return
    with Cam(c, k, x + w / 2, y + h / 2, rot=rot): rr(c, x, y, w, h, 30); c.save(); c.clip(); c.translate(x, y); fn(c); c.restore(); rr(c, x, y, w, h, 30); c.set_source_rgb(*INK); c.set_line_width(24); c.stroke_preserve(); c.set_source_rgb(*PAPER); c.set_line_width(9); c.stroke()
