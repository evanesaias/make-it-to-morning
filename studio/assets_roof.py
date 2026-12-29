"""Set pieces for Night 43 (locked out on a roof in January). A city at night, late, before sunrise and in the first sun (`city43`); the roof with its door, a water tower and a small wooden house (`roof43`), the door from near (`door43`), his slippers (`bunny43`, and `him43`: he in them, without his pack), a wall of windows with a little life in each (`wall43`), the street from the pavement and from straight above, where everybody can look up (`above43`), forty-one pigeons: from the front with a head that turns (`pig43`), in the air (`fly43`), and all of them in their house, always the same forty-one in the same places (`coop43in`); an old man called Sal (`sal43`), the stairs behind the door (`cut43`), the whole house cut open (`tower43`), a room with a cast in it (`ward43`), a key on a ribbon (`key43`)."""
import rig
from assets import *
from assets_moose import path, flip_x, rrect_, mt, mink
from assets_ice import lgrad, soft, sun_, rays
from assets_ski import cross_, tick_, shake
from assets_cave import soundword
from assets_sea import pill
from assets_poles import folk26, face26
from assets_white import barefoot41
from assets_home import crew, captain
from runstory import bow, carrier, RIB

TOD43 = {
 'night': dict(sky=('070B26', '141C4C', '34336E', '7A4F78'), far='2A2F66', mid='1F2452', near='161A40', win='FFC861', snow=('9FB0E4', '5E70B2'), brick='4A3A5E', lit=.70, on=.62),
 'late':  dict(sky=('050818', '0C1236', '1C2454', '40365E'), far='1C2250', mid='161A40', near='101330', win='F2B24E', snow=('7F92CC', '47588F'), brick='3A3050', lit=.58, on=.16),
 'pre':   dict(sky=('2C3A7E', '6C5C9C', 'D98A94', 'FFC08A'), far='7A6A9E', mid='544E84', near='3A3A6A', win='FFD27A', snow=('C9C4E8', '8C8CC4'), brick='7A4E62', lit=.84, on=.50),
 'sun':   dict(sky=('5C86D4', 'C9A6C4', 'FFBE8C', 'FFE9A6'), far='C79AAE', mid='96749E', near='6A5A8A', win='FFE9B0', snow=('FFF0DE', 'D8BCD4'), brick='B8685A', lit=1.0, on=.20),
}
def view(c, z, x, y, sx=540, sy=960, rot=0): return Cam(c, z, x, y, sx - x, sy - y, rot)      # zoom z, and the point x, y of the world lies at sx, sy of the picture (with Cam alone it stays where it is)
def P43(tod): return TOD43[tod] if isinstance(tod, str) else tod
def cq43(v): return rgb(v) if isinstance(v, str) else v
def fill_stroke(c, col, lw, ink=INK): rig.fill_stroke(c, cq43(col), lw, cq43(ink))      # takes names of colours, too
_c43 = {}
def once43(key, w, h, fn, alpha=True):
    if key not in _c43: s, c = surface(w, h, alpha); fn(c); _c43[key] = s
    return _c43[key]
def put43(c, s, x, y, a=1.0): c.save(); c.set_source_surface(s, x, y); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint() if a > .998 else c.paint_with_alpha(a); c.restore()
def back43(c, key, fn, dx=0.0, dy=0.0, w=1500, h=2300):
    s = once43(key, w, h, lambda q: (q.translate(210, 190), fn(q)), False); c.set_source_surface(s, -210 + dx, -190 + dy); c.get_source().set_extend(cairo.EXTEND_PAD); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint()

# ---------------- the city ----------------
def tower_(c, x, y, w, h, col, P, seed, cell=(26, 34), on=None, top=None, ink=None, lw=0):
    """One building: a box with windows, some of them lit. x: its left side, y: its foot."""
    R = random.Random(seed); c.rectangle(x, y - h, w, h); fillc(c, col)
    if lw: c.rectangle(x, y - h, w, h); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    kind = top if top is not None else R.choice((0, 0, 1, 2, 3))
    if kind == 1: c.rectangle(x + w * .2, y - h - w * .22, w * .6, w * .24); fillc(c, col)
    if kind == 2: line(c, [(x + w * .5, y - h), (x + w * .5, y - h - w * .7)], max(2, w * .03), cq43(col)); c.rectangle(x + w * .3, y - h - w * .14, w * .4, w * .16); fillc(c, col)
    if kind == 3: tank43(c, x + w * .62, y - h, w * .34, mix(cq43(col), INK, .15))
    cx, cy = cell; on = P['on'] if on is None else on; n, m = max(1, int((w - cx * .4) / cx)), int((h - cy * .5) / cy); ox = (w - n * cx) / 2
    for i in range(n):
        for j in range(m):
            if R.random() < on: c.rectangle(x + ox + i * cx + cx * .24, y - h + cy * .4 + j * cy, cx * .52, cy * .56); fillc(c, mix(rgb(P['win']), rgb('FFF3C9') if R.random() < .5 else rgb('FF9A5C'), R.uniform(0, .5)), R.uniform(.55, 1))
def tank43(c, x, y, s, col, ink=None, lw=0.0, snow=None):
    """A water tower on legs. x, y: the ground under its middle; s: how wide."""
    ink = ink or col; [line(c, [(x + m * s * .40, y), (x + m * s * .34, y - s * .75)], s * .07, ink) for m in (-1, 1, -.1)]; line(c, [(x - s * .38, y - s * .30), (x + s * .36, y - s * .52)], s * .04, ink); line(c, [(x + s * .38, y - s * .30), (x - s * .36, y - s * .52)], s * .04, ink)
    c.rectangle(x - s * .46, y - s * 1.72, s * .92, s * 1.0); (fill_stroke(c, col, lw, ink) if lw else fillc(c, col)); poly(c, [(x - s * .54, y - s * 1.70), (x, y - s * 2.18), (x + s * .54, y - s * 1.70)]); c.set_line_join(cairo.LINE_JOIN_ROUND); (fill_stroke(c, mix(cq43(col), INK, .15), lw, ink) if lw else fillc(c, mix(cq43(col), INK, .12)))
    if lw: [line(c, [(x - s * .46, y - s * (.95 + .26 * i)), (x + s * .46, y - s * (.95 + .26 * i))], lw * .6, ink, .5) for i in range(3)]
    if snow: path(c, ('M', x - s * .58, y - s * 1.68), ('C', x - s * .3, y - s * 1.98, x - s * .1, y - s * 2.24, x, y - s * 2.24), ('C', x + s * .1, y - s * 2.24, x + s * .3, y - s * 1.98, x + s * .58, y - s * 1.68), ('C', x + s * .3, y - s * 1.86, x + s * .1, y - s * 1.96, x, y - s * 1.96), ('C', x - s * .1, y - s * 1.96, x - s * .3, y - s * 1.86, x - s * .58, y - s * 1.68), 'Z'); fill_stroke(c, snow, lw * .8, ink)
def _city43(P, hz=1010, sun=None, moon_=False):
    def f(c):
        c.rectangle(-260, -260, 1700, hz + 400); lgrad(c, 0, -120, 0, hz - 40, [(i / 3, q) for i, q in enumerate(P['sky'])]); c.fill(); R = random.Random(43)
        if P['lit'] < .8: [(c.new_path(), c.arc(R.uniform(-200, 1280), R.uniform(-160, 420), R.uniform(1.0, 2.6), 0, 7), c.set_source_rgba(1, 1, 1, R.uniform(.2, .8)), c.fill()) for _ in range(70)]
        if sun: sun_(c, sun[0], sun[1], 58, 0, 1.0)
        for k, (col, n, w0, w1, h0, h1, cell, on) in enumerate(((mix(rgb(P['far']), rgb(P['sky'][3]), .35), 19, 60, 120, 130, 420, (13, 17), .30), (P['far'], 15, 80, 150, 120, 360, (19, 25), .8), (P['mid'], 11, 120, 210, 60, 250, (27, 36), 1.0))):
            x = -240
            for i in range(n):
                w = R.uniform(w0, w1); h = R.uniform(h0, h1) * (1.5 if R.random() < .16 and k < 2 else 1); tower_(c, x, hz + 30, w, h, col, P, i * 7 + k * 91, cell, P['on'] * on * (1 if k else .8)); x += w * R.uniform(.92, 1.25)
                if x > 1400: break
        c.rectangle(-260, hz - 120, 1700, 160); lgrad(c, 0, hz - 160, 0, hz + 30, ((0, P['sky'][3], 0), (1, P['sky'][3], .34))); c.fill()
    return f
def city43(c, t, tod='night', hz=1010, dx=0.0, sun=None): back43(c, f'city-{tod}-{hz}-{sun}', _city43(P43(tod), hz, sun), dx); twinkle43(c, t, tod, hz)
def twinkle43(c, t, tod, hz):
    R = random.Random(5)
    for i in range(9): x, y = R.uniform(-60, 1140), hz - R.uniform(60, 330); a = max(0, math.sin(t * R.uniform(.8, 2.0) + i * 2)); (glow(c, x, y, 26, rgb('FF5A4A') if i % 3 == 0 else rgb(P43(tod)['win']), .55 * a) if a > .1 else None)

# ---------------- pigeons ----------------
KIND43 = {      # body, wing, bars, neck, neck's shine
 'blue':  ('9CA8C4', '8392B4', '3A4468', '5E7FA8', '6FB58E'),
 'dark':  ('6A7398', '596288', '2A3050', '6A5A9C', '5EA88C'),
 'white': ('F4F2F6', 'E2E0EC', 'C4C2D8', 'E6DCEC', 'E0C8DC'),
 'red':   ('C79A84', 'B4826C', '7E4A3E', 'A86A74', 'C9808C'),
 'pied':  ('F0EEF4', '8E9ABC', '3A4468', '5E6FA8', '7A9AC0'),
}
KINDS43 = ('blue', 'blue', 'white', 'dark', 'red', 'blue', 'pied', 'dark', 'blue', 'red', 'white')
def pighead43(c, x, y, r, k, lit=1.0, turn=0.0, look=(0, 0), blink=0.0, tilt=0.0, wow=0.0, lw=None, t=0.0):
    """turn: 0 looks at us, 1 to the right, -1 to the left."""
    B_, W_, D_, N_, S_ = KIND43[k]; ink = mink(lit); q = lambda v: mt(v, lit); lw = lw or r * .16; c.save(); c.translate(x, y); c.rotate(tilt); c.set_line_join(cairo.LINE_JOIN_ROUND); hc = q(N_ if k not in ('white', 'red') else B_)
    if abs(turn) > .5:
        s = 1 if turn > 0 else -1; c.scale(s, 1); poly(c, [(r * .78, -r * .10), (r * 1.62, r * .22), (r * .74, r * .38)]); fill_stroke(c, q('4A4460'), lw * .8, ink); oval(c, r * .92, -r * .06, r * .24, r * .15, .3); fill_stroke(c, q('F4F2F6'), lw * .6, ink); c.new_path(); c.arc(0, 0, r, 0, 7); fill_stroke(c, hc, lw, ink); ex, ey = r * .34 + look[0] * r * .06 * s, -r * .14 + look[1] * r * .1
        if blink > .5: line(c, [(ex - r * .24, ey), (ex + r * .24, ey)], lw * .8, ink)
        else: c.new_path(); c.arc(ex, ey, r * .30 * (1 + .2 * wow), 0, 7); fill_stroke(c, q('FF8A3C'), lw * .7, ink); c.new_path(); c.arc(ex + r * .04, ey, r * .13, 0, 7); fillc(c, ink); c.new_path(); c.arc(ex + r * .09, ey - r * .06, r * .05, 0, 7); fillc(c, (1, 1, 1), lit)
    else:
        lx, ly = look[0] * r * .22, look[1] * r * .26; c.new_path(); c.arc(0, 0, r, 0, 7); fill_stroke(c, hc, lw, ink)
        for m in (-1, 1):
            ex, ey = m * r * .52 + lx, -r * .14 + ly
            if blink > .5: line(c, [(ex - r * .22, ey), (ex + r * .22, ey)], lw * .8, ink)
            else: c.new_path(); c.arc(ex, ey, r * .30 * (1 + .25 * wow), 0, 7); fill_stroke(c, q('FF8A3C'), lw * .7, ink); c.new_path(); c.arc(ex + look[0] * r * .08, ey + look[1] * r * .08, r * .13, 0, 7); fillc(c, ink); c.new_path(); c.arc(ex + r * .05, ey - r * .07, r * .05, 0, 7); fillc(c, (1, 1, 1), lit)
        poly(c, [(lx * 1.3 - r * .20, ly + r * .16), (lx * 1.3 + r * .20, ly + r * .16), (lx * 1.4, ly * 1.2 + r * .74)]); fill_stroke(c, q('4A4460'), lw * .7, ink); oval(c, lx * 1.3, ly + r * .14, r * .25, r * .13); fill_stroke(c, q('F4F2F6'), lw * .6, ink)
    c.restore()
def pig43(c, x, y, s, t=0.0, k='blue', lit=1.0, turn=0.0, look=(0, 0), blink=0.0, tilt=0.0, wow=0.0, seed=0, feet=True, puff=0.0, bob=1.0, coo=0.0):
    """A pigeon from the front. x, y: where it sits; s: its height. puff: it has made itself round. coo: its chest goes up."""
    B_, W_, D_, N_, S_ = KIND43[k]; ink = mink(lit); q = lambda v: mt(v, lit); lw = s * .034; br = .5 + .5 * math.sin(t * 2.6 + seed); w = s * (.31 + .05 * puff + .008 * br); r = s * .165; hy = y - s * .80 + s * .05 * puff - s * .012 * br * bob; c.set_line_join(cairo.LINE_JOIN_ROUND)
    if feet: [line(c, [(x + m * s * .10, y - s * .10), (x + m * s * .10, y)], s * .045, q('E0566A')) or line(c, [(x + m * s * .10 - s * .06, y), (x + m * s * .10 + s * .06, y)], s * .040, q('E0566A')) for m in (-1, 1)]
    path(c, ('M', x, y - s * .72), ('C', x + w * .75, y - s * .70, x + w * 1.12, y - s * .44, x + w * .92, y - s * .22), ('C', x + w * .72, y - s * .02, x - w * .72, y - s * .02, x - w * .92, y - s * .22), ('C', x - w * 1.12, y - s * .44, x - w * .75, y - s * .70, x, y - s * .72), 'Z'); fill_stroke(c, q(B_), lw, ink)
    for m in (-1, 1): path(c, ('M', x + m * w * .62, y - s * .58), ('C', x + m * w * 1.14, y - s * .46, x + m * w * 1.10, y - s * .20, x + m * w * .72, y - s * .10), ('C', x + m * w * .62, y - s * .26, x + m * w * .58, y - s * .44, x + m * w * .62, y - s * .58), 'Z'); fill_stroke(c, q(W_), lw * .8, ink); line(c, [(x + m * w * .72, y - s * .26), (x + m * w * .98, y - s * .30)], s * .028, q(D_))
    path(c, ('M', x - r * .92, hy + r * .2), ('C', x - w * .84, y - s * .60, x - w * .66, y - s * .44, x, y - s * (.42 - .05 * coo)), ('C', x + w * .66, y - s * .44, x + w * .84, y - s * .60, x + r * .92, hy + r * .2), 'Z'); fill_stroke(c, q(N_), lw * .9, ink); path(c, ('M', x - w * .56, y - s * .56), ('C', x - w * .3, y - s * .47, x + w * .3, y - s * .47, x + w * .56, y - s * .56), ('C', x + w * .3, y - s * .53, x - w * .3, y - s * .53, x - w * .56, y - s * .56), 'Z'); fillc(c, q(S_), .9)
    pighead43(c, x + look[0] * s * .012, hy + look[1] * s * .030, r, k, lit, turn, look, blink, tilt, wow, lw, t)
def side43(c, x, y, s, t=0.0, k='blue', lit=1.0, face=1, nod=0.0, step=0.0, blink=0.0, look=(0, 0), wow=0.0, bow_=0.0):
    """The same bird from the side, on its feet. nod: its head goes forward and back. bow_: how low it bows."""
    B_, W_, D_, N_, S_ = KIND43[k]; ink = mink(lit); q = lambda v: mt(v, lit); lw = s * .034; c.save(); c.translate(x, y); c.scale(face, 1); c.set_line_join(cairo.LINE_JOIN_ROUND); [line(c, [(m * s * .05, -s * .16), (m * s * .05 + s * .05 * step * m, 0), (m * s * .05 + s * .07 + s * .05 * step * m, 0)], s * .042, q('E0566A')) for m in (-1, 1)]
    c.rotate(.42 * bow_); path(c, ('M', -s * .34, -s * .36), ('L', -s * .74, -s * .16), ('L', -s * .70, -s * .05), ('L', -s * .26, -s * .16), 'Z'); fill_stroke(c, q(D_), lw, ink); path(c, ('M', s * .30, -s * .62), ('C', s * .42, -s * .36, s * .26, -s * .10, 0, -s * .10), ('C', -s * .26, -s * .10, -s * .46, -s * .20, -s * .50, -s * .30), ('C', -s * .30, -s * .48, -s * .02, -s * .56, s * .10, -s * .74), 'Z'); fill_stroke(c, q(B_), lw, ink)
    path(c, ('M', s * .10, -s * .74), ('C', s * .02, -s * .60, s * .06, -s * .46, s * .16, -s * .40), ('C', s * .28, -s * .40, s * .36, -s * .50, s * .30, -s * .66), 'Z'); fillc(c, q(N_)); path(c, ('M', s * .10, -s * .40), ('C', -s * .06, -s * .50, -s * .34, -s * .40, -s * .52, -s * .26), ('C', -s * .36, -s * .18, -s * .02, -s * .16, s * .10, -s * .40), 'Z'); fill_stroke(c, q(W_), lw * .8, ink); [line(c, [(-s * (.14 + .12 * i), -s * .42 + s * .02 * i), (-s * (.20 + .12 * i), -s * .22)], s * .035, q(D_)) for i in range(2)]
    pighead43(c, s * (.24 + .10 * nod), -s * .80 + s * .02 * nod, s * .165, k, lit, 1, look, blink, -.42 * bow_ * .3, wow, lw, t); c.restore()
def fly43(c, x, y, s, ph, k='blue', lit=1.0, face=1, rot=0.0, feet=False):
    """In the air, from the side. s: from beak to tail; ph: where the wings are."""
    B_, W_, D_, N_, S_ = KIND43[k]; ink = mink(lit); q = lambda v: mt(v, lit); lw = s * .034; f = math.sin(ph); c.save(); c.translate(x, y); c.scale(face, 1); c.rotate(rot); c.set_line_join(cairo.LINE_JOIN_ROUND)
    def wing(a, col, dx, z=1.0):
        up = a * s * .66 * z; tx = dx - s * (.20 + .10 * (1 - abs(a))); path(c, ('M', dx + s * .17, -s * .05), ('C', dx + s * .20, -s * .05 - up * .55, dx + s * .06, -s * .05 - up * .95, tx + s * .04, -s * .05 - up), ('C', tx - s * .03, -s * .05 - up * .90, tx - s * .05, -s * .05 - up * .78, tx - s * .03, -s * .05 - up * .70), ('C', tx - s * .09, -s * .05 - up * .62, tx - s * .10, -s * .05 - up * .46, tx - s * .05, -s * .05 - up * .40), ('C', tx - s * .06, -s * .05 - up * .20, dx - s * .24, s * .02, dx - s * .12, s * .05), 'Z'); fill_stroke(c, q(col), lw * .95, ink)
        for g in (.34, .52): line(c, [(dx + s * .05 - s * .06 * g, -s * .05 - up * g), (tx + s * .02, -s * .05 - up * (g + .05))], s * .034, q(D_), .9)
    wing(f * .92 + .10, mix(cq43(W_), INK, .20), s * .07); path(c, ('M', -s * .20, -s * .06), ('L', -s * .52, -s * .15), ('L', -s * .58, -s * .02), ('L', -s * .53, s * .08), ('L', -s * .20, s * .10), 'Z'); fill_stroke(c, q(B_), lw, ink); line(c, [(-s * .50, -s * .13), (-s * .555, -s * .02), (-s * .51, s * .07)], s * .040, q(D_))
    if feet: [line(c, [(-s * .06 + m * s * .05, s * .14), (-s * .16 + m * s * .05, s * .22)], s * .035, q('E0566A')) for m in (0, 1)]
    path(c, ('M', s * .36, -s * .10), ('C', s * .34, s * .12, s * .06, s * .22, -s * .16, s * .15), ('C', -s * .30, s * .11, -s * .34, s * .02, -s * .26, -s * .07), ('C', -s * .10, -s * .18, s * .16, -s * .20, s * .36, -s * .10), 'Z'); fill_stroke(c, q(B_), lw, ink); path(c, ('M', s * .37, -s * .10), ('C', s * .36, s * .06, s * .24, s * .13, s * .15, s * .13), ('C', s * .12, s * .02, s * .16, -s * .12, s * .24, -s * .16), 'Z'); fillc(c, q(N_)); wing(f, W_, 0); pighead43(c, s * .41, -s * .16, s * .125, k, lit, 1, (0, 0), 0, -rot * .6, 0, lw); c.restore()
def back43pig(c, x, y, s, k='blue', lit=1.0, turn=0.0, t=0.0, seed=0, bob=1.0, rim=None):
    """From behind: what one sees of the ones who sit in front of us. turn: -1 to 1, where the head looks."""
    B_, W_, D_, N_, S_ = KIND43[k]; ink = mink(lit); q = lambda v: mt(v, lit); lw = s * .034; br = .5 + .5 * math.sin(t * 2.6 + seed); w = s * (.31 + .008 * br); r = s * .165; hy = y - s * .80 - s * .012 * br * bob; c.set_line_join(cairo.LINE_JOIN_ROUND)
    path(c, ('M', x - s * .12, y - s * .24), ('L', x - s * .15, y + s * .10), ('L', x + s * .15, y + s * .10), ('L', x + s * .12, y - s * .24), 'Z'); fill_stroke(c, q(D_), lw, ink); path(c, ('M', x, y - s * .72), ('C', x + w * .75, y - s * .70, x + w * 1.12, y - s * .44, x + w * .92, y - s * .20), ('C', x + w * .62, y - s * .01, x - w * .62, y - s * .01, x - w * .92, y - s * .20), ('C', x - w * 1.12, y - s * .44, x - w * .75, y - s * .70, x, y - s * .72), 'Z'); fill_stroke(c, q(B_), lw, ink)
    for m in (-1, 1): path(c, ('M', x + m * w * .20, y - s * .60), ('C', x + m * w * 1.10, y - s * .60, x + m * w * 1.16, y - s * .24, x + m * w * .16, y - s * .02), ('C', x + m * w * .30, y - s * .24, x + m * w * .34, y - s * .44, x + m * w * .20, y - s * .60), 'Z'); fill_stroke(c, q(W_), lw * .8, ink); line(c, [(x + m * w * .34, y - s * .26), (x + m * w * .84, y - s * .30)], s * .035, q(D_)); line(c, [(x + m * w * .28, y - s * .16), (x + m * w * .66, y - s * .18)], s * .035, q(D_))
    path(c, ('M', x - r * .9, hy + r * .2), ('C', x - w * .8, y - s * .62, x - w * .5, y - s * .54, x, y - s * .53), ('C', x + w * .5, y - s * .54, x + w * .8, y - s * .62, x + r * .9, hy + r * .2), 'Z'); fill_stroke(c, q(N_), lw * .9, ink); hx = x + r * .16 * turn
    if abs(turn) > .3: s_ = 1 if turn > 0 else -1; poly(c, [(hx + s_ * r * .70, hy - r * .06), (hx + s_ * r * 1.46, hy + r * .20), (hx + s_ * r * .66, hy + r * .36)]); fill_stroke(c, q('4A4460'), lw * .8, ink)
    c.new_path(); c.arc(hx, hy, r, 0, 7); fill_stroke(c, q(N_ if k not in ('white', 'red') else B_), lw, ink)
    if abs(turn) > .3: s_ = 1 if turn > 0 else -1; oval(c, hx + s_ * r * .86, hy - r * .06, r * .20, r * .13, .3 * s_); fill_stroke(c, q('F4F2F6'), lw * .6, ink); c.new_path(); c.arc(hx + s_ * r * .60, hy - r * .16, r * .19, 0, 7); fill_stroke(c, q('FF8A3C'), lw * .6, ink); c.new_path(); c.arc(hx + s_ * r * .66, hy - r * .16, r * .08, 0, 7); fillc(c, ink)
    if rim: c.new_path(); c.arc(hx, hy, r * 1.02, -math.pi * .9, -math.pi * .1); c.set_source_rgba(*rim); c.set_line_width(lw * 1.1); c.stroke()

# ---------------- his slippers ----------------
FUR = rgb('F7A8C4'); FURD = rgb('E07FA6')
def bunny43(c, x, y, s, lit=1.0, face=1, t=0.0, wind=0.0, snow=0.0, eyes='o', ear=0.0):
    """A bunny slipper from the side, on the ground. x, y: the ground under its middle; s: its length. ear: 0 hangs, 1 stands."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = s * .055; c.save(); c.translate(x, y); c.scale(face, 1); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for i, dx in enumerate((-.02, .10)):
        a = lerp(-2.5, -1.75, ear) - .18 * i - .16 * math.sin(t * 9 + i) * wind - .5 * wind; bx, by = s * dx, -s * .34; ex, ey = bx + s * .50 * math.cos(a), by + s * .50 * math.sin(a) + s * .06 * (1 - ear); line(c, [(bx, by), ((bx + ex) / 2, (by + ey) / 2 - s * .05), (ex, ey)], s * .20, ink); line(c, [(bx, by), ((bx + ex) / 2, (by + ey) / 2 - s * .05), (ex, ey)], s * .115, q(FUR)); line(c, [((bx + ex) / 2, (by + ey) / 2 - s * .05), (ex, ey)], s * .05, q('FFE0EC'))
    path(c, ('M', -s * .50, -s * .02), ('C', -s * .56, -s * .30, -s * .34, -s * .36, -s * .14, -s * .34), ('C', 0, -s * .50, s * .36, -s * .50, s * .48, -s * .24), ('C', s * .56, -s * .06, s * .48, 0, s * .40, 0), ('L', -s * .44, 0), 'Z'); fill_stroke(c, q(FUR), lw, ink); line(c, [(-s * .46, -s * .035), (s * .44, -s * .035)], s * .05, q(FURD))
    if eyes == 'o': [(c.new_path(), c.arc(s * dx, -s * .26, s * .038, 0, 7), fillc(c, ink)) for dx in (.16, .36)]
    else: [line(c, [(s * dx - s * .04, -s * .25), (s * dx, -s * .275), (s * dx + s * .04, -s * .25)], s * .030, ink) for dx in (.16, .36)]
    oval(c, s * .275, -s * .185, s * .042, s * .030); fillc(c, q('E0567E'))
    if snow: path(c, ('M', -s * .30, -s * .34), ('C', -s * .2, -s * .46, s * .30, -s * .60, s * .42, -s * .34), ('C', s * .3, -s * .44, -s * .1, -s * .36, -s * .30, -s * .34), 'Z'); fillc(c, q('F2F5FF'), snow)
    c.restore()
def him43(c, x, y, s, t=0.0, facing=1, lit=1.0, feet=((-.09, 0), (.09, 0)), wind=0.0, snow=0.0, slip=1.0, ear=0.0, eyes='o', **k):
    """Our hero without his pack, in bunny slippers."""
    r = hero(c, x, y, s, facing=facing, pack=False, feet=feet, **k)
    for i, (fx, fy) in enumerate(feet): bunny43(c, x + fx * s + facing * s * .022, y + fy * s + s * .008, s * .185 * slip, lit, facing, t + i, wind, snow, eyes, ear)
    return r
def bunnytop43(c, x, y, s, lit=1.0, t=0.0, look=(0, 0), mood='calm', leg=True, snow=0.0, ears=1.0, blink=0.0, wig=0.0, side=1):
    """The same slipper from the front, big. x, y: the ground under the toes; s: its width. leg: his leg comes out of it."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = s * .036; c.set_line_join(cairo.LINE_JOIN_ROUND)
    if leg: c.rectangle(x - s * .20, y - s * 2.6, s * .40, s * 2.05); fill_stroke(c, q('3A3F70'), lw, ink); [line(c, [(x + dx * s, y - s * 2.6), (x + dx * s, y - s * .6)], s * .030, q('5A62A8')) for dx in (-.09, .03, .14)]; oval(c, x, y - s * .56, s * .27, s * .12); fill_stroke(c, q(FURD), lw, ink)
    for m in (-1, 1):
        a = -math.pi / 2 + m * (.30 + 1.05 * (1 - ears)) + .10 * math.sin(t * 3 + m) * wig; bx, by = x + m * s * .17, y - s * .50; L_ = s * .52; ex, ey = bx + L_ * math.cos(a), by + L_ * math.sin(a); mx, my = (bx + ex) / 2 + m * s * .02, (by + ey) / 2 - s * .05 * (1 - ears); line(c, [(bx, by), (mx, my), (ex, ey)], s * .225, ink); line(c, [(bx, by), (mx, my), (ex, ey)], s * .155, q(FUR)); line(c, [(mx, my), (lerp(mx, ex, .9), lerp(my, ey, .9))], s * .070, q('FFE0EC'))
    path(c, ('M', x - s * .50, y - s * .10), ('C', x - s * .54, y - s * .46, x - s * .26, y - s * .64, x, y - s * .64), ('C', x + s * .26, y - s * .64, x + s * .54, y - s * .46, x + s * .50, y - s * .10), ('C', x + s * .48, y + s * .02, x - s * .48, y + s * .02, x - s * .50, y - s * .10), 'Z'); fill_stroke(c, q(FUR), lw, ink); path(c, ('M', x - s * .49, y - s * .10), ('C', x - s * .3, y - s * .02, x + s * .3, y - s * .02, x + s * .49, y - s * .10), ('C', x + s * .46, y + s * .02, x - s * .46, y + s * .02, x - s * .49, y - s * .10), 'Z'); fillc(c, q(FURD))
    lx, ly = look[0] * s * .03, look[1] * s * .03
    for m in (-1, 1):
        ex, ey = x + m * s * .19 + lx, y - s * .33 + ly
        if blink > .5 or mood == 'happy': c.new_path(); c.arc(ex, ey + s * .02, s * .045, math.pi * 1.1, math.pi * 1.9); c.set_source_rgb(*ink); c.set_line_width(s * .026); c.stroke()
        else: oval(c, ex, ey, s * .036, s * .048); fillc(c, ink); c.new_path(); c.arc(ex + s * .012, ey - s * .016, s * .012, 0, 7); fillc(c, (1, 1, 1), lit)
        if mood == 'sad': line(c, [(ex - m * s * .05, ey - s * .075), (ex + m * s * .05, ey - s * .05)], s * .020, ink)
        oval(c, ex + m * s * .09, ey + s * .10, s * .045, s * .026); fillc(c, q('EE6E9C'), .7)
    poly(c, [(x + lx - s * .035, y - s * .27 + ly), (x + lx + s * .035, y - s * .27 + ly), (x + lx, y - s * .235 + ly)]); fillc(c, q('E0567E')); line(c, [(x + lx, y - s * .235 + ly), (x + lx, y - s * .205 + ly)], s * .016, ink); [line(c, [(x + lx + m * s * .10, y - s * (.23 - .03 * i) + ly), (x + lx + m * s * .25, y - s * (.24 - .05 * i) + ly)], s * .010, ink, .6) for m in (-1, 1) for i in (0, 1)]
    for m in ((-1, 1) if mood == 'sad' else ()): c.new_path(); c.arc(x + lx + m * s * .028, y - s * .205 + ly + s * .018, s * .026, math.pi * 1.1, math.pi * 1.9); c.set_source_rgb(*ink); c.set_line_width(s * .016); c.stroke()
    for m in ((-1, 1) if mood != 'sad' else ()): c.new_path(); c.arc(x + lx + m * s * .028, y - s * .208 + ly, s * .026, math.pi * .1, math.pi * .9); c.set_source_rgb(*ink); c.set_line_width(s * .016); c.stroke()
    if snow: path(c, ('M', x - s * .30, y - s * .555), ('C', x - s * .22, y - s * .72, x + s * .22, y - s * .72, x + s * .30, y - s * .555), ('C', x + s * .16, y - s * .60, x + s * .08, y - s * .52, x, y - s * .57), ('C', x - s * .10, y - s * .52, x - s * .18, y - s * .60, x - s * .30, y - s * .555), 'Z'); fill_stroke(c, q('F2F5FF'), lw * .5, ink)

# ---------------- the door ----------------
def bricks43(c, x, y, w, h, col, P, seed=3, bw=62, bh=30, n=.20):
    R = random.Random(seed); c.save(); c.rectangle(x, y, w, h); c.clip(); c.rectangle(x, y, w, h); fillc(c, col); j = 0; yy = y
    while yy < y + h:
        line(c, [(x, yy), (x + w, yy)], 3, mix(cq43(col), INK, .34)); xx = x - (bw / 2 if j % 2 else 0)
        while xx < x + w:
            line(c, [(xx, yy), (xx, yy + bh)], 3, mix(cq43(col), INK, .34))
            if R.random() < n: c.rectangle(xx + 3, yy + 3, bw - 5, bh - 5); fillc(c, mix(cq43(col), (1, 1, 1) if R.random() < .4 else INK, .10))
            xx += bw
        yy += bh; j += 1
    c.restore()
def door43(c, x, y, w, h, open_=0.0, lit=1.0, inside='FFC861', sign=True, who=None, hinge=-1, shut_=0.0, t=0.0, bang=0.0):
    """The red door of the roof, from outside: no handle on this side. x, y: its lower left corner. open_: 0 shut, 1 wide open; who(c): what one sees inside, in the light."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = w * .032; c.set_line_join(cairo.LINE_JOIN_ROUND); c.rectangle(x - w * .09, y - h - w * .09, w * 1.18, h + w * .09); fill_stroke(c, q('6A7090'), lw, ink); c.rectangle(x, y - h, w, h)
    if open_ > .01:
        c.save(); c.rectangle(x, y - h, w, h); lgrad(c, 0, y - h, 0, y, ((0, mix(cq43(inside), INK, .30)), (1, inside))); c.fill_preserve(); c.clip(); [line(c, [(x, y - h * .10 * i), (x + w, y - h * .10 * i)], w * .012, mix(cq43(inside), INK, .4), .5) for i in range(1, 4)]; (who(c) if who else None); c.restore(); c.rectangle(x, y - h, w, h); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    k = math.cos(min(1.45, open_ * 1.45)); sk = w * .26 * math.sin(min(1.45, open_ * 1.45)); hx = x if hinge < 0 else x + w; ox = hx + (-hinge) * w * k; P = [(hx, y - h), (ox, y - h - sk * .45), (ox, y + sk * .45), (hx, y)]
    poly(c, P); fill_stroke(c, q('D23A44'), lw, ink); f = lambda u, v: (lerp(hx, ox, u), lerp(lerp(y - h, y - h - sk * .45, u), lerp(y, y + sk * .45, u), v))
    if k > .10:
        for v0, v1 in ((.07, .40), (.50, .93)): poly(c, [f(.13, v0), f(.87, v0), f(.87, v1), f(.13, v1)]); fill_stroke(c, q('B92C3A'), lw * .6, mix(cq43('8E1F2E'), INK, .3))
        poly(c, [f(.80, .44), f(.93, .44), f(.93, .57), f(.80, .57)]); fill_stroke(c, q('AEB6CE'), lw * .6, ink); a, b = f(.865, .505); c.new_path(); c.arc(a, b, w * .022, 0, 7); fillc(c, ink); line(c, [(a, b), (a, b + w * .05)], w * .020, ink); [(c.new_path(), c.arc(*f(uu, vv), w * .008, 0, 7), fillc(c, ink)) for uu in (.82, .91) for vv in (.452, .558)]
        if sign:
            A, B, C, D = f(.20, .155), f(.80, .155), f(.80, .335), f(.20, .335); poly(c, [A, B, C, D]); fill_stroke(c, q('F6F2E4'), lw * .6, ink); c.save(); c.translate((A[0] + C[0]) / 2, (A[1] + C[1]) / 2); c.scale(max(.02, k), 1); text(c, 'DOOR LOCKS', 0, -h * .018, w * .086, INK); text(c, 'BEHIND YOU', 0, h * .038, w * .086, rgb('C9313F')); c.restore()
def lamp43(c, x, y, s, lit=1.0, on=1.0, t=0.0):
    """A lamp in a cage over the door."""
    ink = mink(lit); f = on * (.94 + .06 * noise(t * 3)); glow(c, x, y + s * .3, s * 5.2, rgb('FFC861'), .50 * f); rr(c, x - s * .5, y - s * .60, s, s * .34, s * .1); fill_stroke(c, mt('5A6080', lit), s * .09, ink); path(c, ('M', x - s * .34, y - s * .28), ('C', x - s * .42, y + s * .5, x + s * .42, y + s * .5, x + s * .34, y - s * .28), 'Z'); fill_stroke(c, mix(mt('8088A8', lit), rgb('FFF0B8'), f), s * .09, ink); [line(c, [(x + d * s, y - s * .26), (x + d * s * .8, y + s * .28)], s * .06, ink, .8) for d in (-.18, .02, .20)]
def bulkhead43(c, x, y, w, h, P, t=0.0, open_=0.0, lamp=1.0, who=None, dw=.52, snowy=1.0, sign=True, sag=0.0, inside='FFC861', hinge=-1):
    """The small brick house on the roof that the door is in. x, y: its lower left corner. sag: how far the snow on its edge has come down."""
    lit = P['lit']; ink = mink(lit); sn = cq43(P['snow'][0]); bricks43(c, x, y - h, w, h, P['brick'], P); c.rectangle(x, y - h, w, h); c.set_source_rgb(*ink); c.set_line_width(9); c.stroke(); D = w * dw; dh = D * 1.92; dx = x + (w - D) / 2; door43(c, dx, y, D, dh, open_, lit, inside, sign, who, hinge, t=t); lamp43(c, x + w / 2, y - dh - D * .36, D * .15, lit, lamp, t)
    rr(c, x - w * .07, y - h - w * .10, w * 1.14, w * .11, 8); fill_stroke(c, mt('5A6080', lit), 9, ink)
    if snowy: path(c, ('M', x - w * .09, y - h - w * .09), ('C', x - w * .05, y - h - w * .24, x + w * .2, y - h - w * .22, x + w * .4, y - h - w * .20), ('C', x + w * .7, y - h - w * .26, x + w * 1.05, y - h - w * .24, x + w * 1.09, y - h - w * .09), ('C', x + w * .95, y - h - w * .04, x + w * .85, y - h - w * .10, x + w * .7, y - h - w * .07), ('C', x + w * .5, y - h - w * .03, x + w * .3, y - h - w * .10, x + w * .1, y - h - w * .06), 'Z'); fill_stroke(c, sn, 8, ink)
    return dx, D, dh

# ---------------- the roof ----------------
def coop43(c, x, y, s, P, t=0.0, glow_=1.0, open_=0.0, eyes=0.0, lamp=1.0, ribbon=0.0, sign=True, pigs=True, hatch=None):
    """The small wooden house. x, y: the ground under its left corner; s: its width. open_: the little door; hatch(c): what sticks in it. Returns the little door (x, y, w, h)."""
    lit = P['lit']; ink = mink(lit); q = lambda v: mt(v, lit); h = s * .86; lw = 8; [line(c, [(x + s * d, y), (x + s * d, y - s * .12)], s * .05, ink) for d in (.08, .36, .64, .92)]; c.rectangle(x, y - h, s, h - s * .07); fill_stroke(c, q('4E9A8E'), lw, ink); [line(c, [(x + s * d, y - h), (x + s * d, y - s * .07)], 4, mix(q('4E9A8E'), INK, .35)) for d in (.1, .2, .3, .4, .5, .6, .7, .8, .9)]
    wx, wy, ww, wh = x + s * .08, y - h * .80, s * .54, h * .42; c.rectangle(wx, wy, ww, wh); lgrad(c, 0, wy, 0, wy + wh, ((0, mix(rgb('3A2A3E'), rgb('FFC861'), .95 * glow_)), (1, mix(rgb('2A2034'), rgb('F29A3E'), .85 * glow_)))); c.fill()
    if pigs:
        c.save(); c.rectangle(wx, wy, ww, wh); c.clip(); [pig43(c, wx + ww * (.10 + .20 * i), wy + wh * (.52 if j == 0 else 1.0), wh * .44, t, KINDS43[(i * 3 + j * 5) % 11], max(.42, lit * (.5 + .5 * glow_)), feet=False, seed=i + j * 7) for j in (0, 1) for i in range(5)]; line(c, [(wx, wy + wh * .53), (wx + ww, wy + wh * .53)], 7, mix(q('6A4A3A'), INK, .2)); c.restore()
    c.save(); c.rectangle(wx, wy, ww, wh); c.clip(); [line(c, [(wx + i * 18 - wh, wy), (wx + i * 18, wy + wh)], 2, ink, .55) for i in range(int((ww + wh) / 18) + 2)]; [line(c, [(wx + i * 18, wy), (wx + i * 18 - wh, wy + wh)], 2, ink, .55) for i in range(int((ww + wh) / 18) + 2)]; c.restore(); c.rectangle(wx, wy, ww, wh); c.set_source_rgb(*ink); c.set_line_width(14); c.stroke_preserve(); c.set_source_rgb(*q('E8E2D0')); c.set_line_width(6); c.stroke(); glow(c, wx + ww / 2, wy + wh / 2, s * .75, rgb('FFB648'), .34 * glow_)
    dx, dy, dw, dh = x + s * .70, y - s * .07, s * .22, s * .36; a = lambda e=0: path(c, ('M', dx - e, dy), ('L', dx - e, dy - dh * .62), ('C', dx - e, dy - dh * 1.04 - e, dx + dw + e, dy - dh * 1.04 - e, dx + dw + e, dy - dh * .62), ('L', dx + dw + e, dy), 'Z')
    a(8); fill_stroke(c, q('E8E2D0'), lw * .8, ink); a()
    if open_ > .02 or hatch:
        c.save(); a(); fillc(c, mix(rgb('2A1C2E'), rgb('F2A23E'), .85 * glow_)); a(); c.clip(); (hatch(c, dx, dy, dw, dh) if hatch else None); c.restore(); a(); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke(); W_ = dw * max(.12, math.cos(open_ * 1.4)); poly(c, [(dx + dw, dy), (dx + dw + W_ * .9, dy + dw * .16 * open_), (dx + dw + W_ * .9, dy - dh * .80 + dw * .10 * open_), (dx + dw, dy - dh * .74)]); fill_stroke(c, q('D23A44'), lw * .8, ink)
    else:
        fill_stroke(c, q('D23A44'), lw * .8, ink); line(c, [(dx + dw * .30, dy - 6), (dx + dw * .30, dy - dh * .84)], 4, mix(q('D23A44'), INK, .4)); line(c, [(dx + dw * .66, dy - 6), (dx + dw * .66, dy - dh * .84)], 4, mix(q('D23A44'), INK, .4)); rr(c, dx - 10, dy - dh * .52, dw * .36, 13, 5); fill_stroke(c, q('AEB6CE'), 5, ink)
    if ribbon: bow(c, dx + dw * .06, dy - dh * .46, dw * .62 * ribbon, t, .6, max(.8, lit))
    path(c, ('M', x - s * .08, y - h + 4), ('L', x - s * .01, y - h - s * .17), ('L', x + s * 1.01, y - h - s * .17), ('L', x + s * 1.08, y - h + 4), 'Z'); fill_stroke(c, q('8A4A4A'), lw, ink); path(c, ('M', x - s * .09, y - h - s * .02), ('C', x - s * .04, y - h - s * .26, x + s * .2, y - h - s * .28, x + s * .45, y - h - s * .24), ('C', x + s * .7, y - h - s * .31, x + s * 1.05, y - h - s * .27, x + s * 1.09, y - h - s * .02), ('C', x + s * .95, y - h + s * .03, x + s * .8, y - h - s * .05, x + s * .62, y - h - s * .01), ('C', x + s * .4, y - h + s * .02, x + s * .2, y - h - s * .06, x - s * .09, y - h - s * .02), 'Z'); fill_stroke(c, P['snow'][0], lw, ink)
    if sign: rr(c, x + s * .13, y - h * .955, s * .44, h * .115, 8); fill_stroke(c, q('F6E7B8'), 6, ink); text(c, 'THE COO-OP', x + s * .35, y - h * .867, s * .072, INK)
    return dx, dy, dw, dh
def roofbase43(c, t, tod='night', hz=1010, dx=0.0, sun=None, tank=True, floor=1100, stars=0):
    """City, the low wall at the edge, snow on the ground."""
    P = P43(tod); lit = P['lit']; ink = mink(lit); city43(c, t, tod, hz, dx * .35, sun)
    if tank: tank43(c, 596 + dx * .8, floor - 10, 250, mt('8A5A46', lit), ink, 8, P['snow'][0])
    c.rectangle(-300, floor - 92, W + 600, 100); fill_stroke(c, mix(cq43(P['brick']), INK, .10), 8, ink); bricks43(c, -300, floor - 88, W + 600, 92, mix(cq43(P['brick']), INK, .10), P, 8, 74, 31); c.rectangle(-300, floor - 104, W + 600, 20); fill_stroke(c, mt('8088A8', lit), 7, ink); c.new_path(); c.move_to(-300, floor - 100); X = -300; R = random.Random(12)
    while X < W + 300: w = R.uniform(110, 230); c.curve_to(X + w * .3, floor - 100 - R.uniform(18, 34), X + w * .7, floor - 100 - R.uniform(18, 34), X + w, floor - 104); X += w
    c.line_to(X, floor - 88); c.line_to(-300, floor - 88); c.close_path(); fill_stroke(c, P['snow'][0], 7, ink); c.rectangle(-300, floor, W + 600, H); lgrad(c, 0, floor, 0, floor + 520, ((0, P['snow'][0]), (1, P['snow'][1]))); c.fill(); line(c, [(-300, floor), (W + 300, floor)], 6, ink, .55); R = random.Random(4); [(oval(c, R.uniform(-100, 1180), R.uniform(floor + 60, floor + 640), R.uniform(60, 190), R.uniform(6, 14)), fillc(c, P['snow'][1], .55)) for _ in range(18)]
def roof43(c, t, tod='night', hz=1010, dx=0.0, sun=None, open_=0.0, coopopen=0.0, lamp=1.0, glow_=1.0, ribbon=0.0, who=None, sag=0.0, hatch=None, pigs=True, inside='FFC861', floor=1100):
    """The whole roof. The door on the left, the pigeons' house on the right."""
    P = P43(tod); roofbase43(c, t, tod, hz, dx, sun, True, floor); a = bulkhead43(c, 40 + dx, floor + 130, 400, 640, P, t, open_, lamp, who, sag=sag, inside=inside); b = coop43(c, 650 + dx, floor + 130, 400, P, t, glow_, coopopen, ribbon=ribbon, hatch=hatch, pigs=pigs); return P, a, b
def snowfall43(c, t, n=70, wind=0.0, lit=1.0, sp=170, s=(3, 8), seed=5, a=.9):
    R = random.Random(seed)
    for i in range(n): x0, y0, z = R.uniform(-200, 1280), R.uniform(0, 1920), R.uniform(.4, 1); y = (y0 + t * sp * z) % 1980 - 30; x = (x0 + t * wind * z + 26 * math.sin(t * 1.3 + i)) % 1400 - 160; c.new_path(); c.arc(x, y, lerp(s[0], s[1], z), 0, 7); fillc(c, (.94, .96, 1), a * (.4 + .6 * z) * (.55 + .45 * lit))

# ---------------- in the pigeons' house ----------------
def blinks(t, ts=(.7, 2.9, 5.3), d=.12, per=6.4): u = t % per; return 1.0 if any(q < u < q + d for q in ts) else 0.0
ROWS43 = (8, 8, 9, 8, 8)      # forty-one
def seats43():
    """Always the same forty-one in the same places: (x, y of the shelf, kind, number)."""
    out = []; i = 0
    for j, n in enumerate(ROWS43):
        w = 1064 / 9; x0 = 540 - w * (n - 1) / 2
        for k in range(n): out.append((x0 + w * k, 512 + 176 * j, KINDS43[(i * 7 + j * 3) % 11], i)); i += 1
    return out
SEATS43 = seats43(); LOVE43 = 34      # number 34, a white one, falls in love with his left slipper
SEATS43[LOVE43] = (*SEATS43[LOVE43][:2], 'white', LOVE43)
def wood43(c, x, y, w, h, col='7A5244', lit=1.0, n=9, seed=2, upright=True):
    R = random.Random(seed); c.rectangle(x, y, w, h); fillc(c, mt(col, lit)); q = mix(mt(col, lit), INK, .34)
    for i in range(n + 1): (line(c, [(x + w * i / n, y), (x + w * i / n, y + h)], 5, q) if upright else line(c, [(x, y + h * i / n), (x + w, y + h * i / n)], 5, q))
    for _ in range(n * 2): a, b = x + R.random() * w, y + R.random() * h; (line(c, [(a, b), (a, b + R.uniform(30, 90))], 3, q, .5) if upright else line(c, [(a, b), (a + R.uniform(40, 120), b)], 3, q, .5))
def bulb43(c, x, y, s, t=0.0, on=1.0, sway=0.0):
    """A bare bulb on its cord. x, y: the top of the cord; s: how long the cord is."""
    a = sway * math.sin(t * 1.7); ex, ey = x + s * math.sin(a), y + s * math.cos(a); line(c, [(x, y), (ex, ey)], 9, INK); f = on * (.95 + .05 * noise(t * 4)); glow(c, ex, ey + 34, 560, rgb('FFC861'), .55 * f); glow(c, ex, ey + 34, 170, rgb('FFE9B0'), .8 * f); rr(c, ex - 20, ey - 14, 40, 34, 8); fill_stroke(c, '5A6080', 8); path(c, ('M', ex - 17, ey + 18), ('C', ex - 52, ey + 60, ex - 30, ey + 96, ex, ey + 96), ('C', ex + 30, ey + 96, ex + 52, ey + 60, ex + 17, ey + 18), 'Z'); fill_stroke(c, mix(rgb('6A7090'), rgb('FFF3C9'), on), 8); return ex, ey + 50
def strawfloor43(c, lit=1.0, y=1500, things=True):
    """The floor under them: straw, and what somebody left here."""
    ink = mink(lit); c.rectangle(-300, y, W + 600, 1500); lgrad(c, 0, y, 0, y + 420, ((0, mt('A87A4E', lit)), (1, mt('5A3A34', lit)))); c.fill(); line(c, [(-200, y), (W + 200, y)], 8, ink); R = random.Random(9); [line(c, [(a, b), (a + l * math.cos(g), b + l * math.sin(g) * .4)], 6, mt(q, lit), .8) for a, b, l, g, q in [(R.uniform(-40, 1120), y + R.uniform(20, 420), R.uniform(30, 80), R.uniform(0, 6.3), R.choice(('F2C96A', 'E0A84A', 'C98A3A'))) for _ in range(70)]]
    if things: chair43(c, 880, y + 240, 460, lit); bowl43(c, 250, y + 170, 290, 0, lit, name='COO'); thermos43(c, 560, y + 130, 190, 0, lit, 0)
def coop43in(c, t, lit=1.0, f=None, skip=(), sky=None, bulb=1.0, shelf=True, s=150, only=None, floor=True):
    """The wall with all of them. f(i, x, y): what number i does, a dict for pig43 (dx and dy move it)."""
    wood43(c, -200, -200, W + 400, H + 400, '6E4A40', lit, 14); c.rectangle(-200, -200, W + 400, H + 400); g = cairo.RadialGradient(540, 420, 80, 540, 760, 1150); g.add_color_stop_rgba(0, 1, .80, .45, .20 * bulb); g.add_color_stop_rgba(.55, .1, .04, .10, .0); g.add_color_stop_rgba(1, .04, .02, .08, .62); c.set_source(g); c.fill(); ink = mink(lit)
    if shelf:
        for j in range(5): y = 512 + 176 * j; c.rectangle(-200, y, W + 400, 22); fill_stroke(c, mt('9A6A50', lit), 7, ink); c.rectangle(-200, y + 24, W + 400, 26); fillc(c, (0, 0, .03), .22)
        [line(c, [(x, -200), (x, 512 + 176 * 4)], 16, ink) or line(c, [(x, -200), (x, 512 + 176 * 4)], 8, mt('9A6A50', lit)) for x in (-6, W + 6)]
    if floor: strawfloor43(c, lit)
    for x, y, k, i in SEATS43:
        if i in skip or (only is not None and i not in only): continue
        d = dict(f(i, x, y)) if f else {}; dx, dy, z = d.pop('dx', 0), d.pop('dy', 0), d.pop('s', s); R = random.Random(i); b = blinks(t + R.uniform(0, 9), (.7, 2.9, 5.3)) if 'blink' not in d else d.pop('blink'); pig43(c, x + dx, y + dy, z, t, k, d.pop('lit', lit), blink=b, seed=i * 1.7, **d)
def eyes43(c, x, y, s, a=1.0, look=(0, 0), blink=0.0):
    """Only what one sees of a pigeon in the dark."""
    r = s * .165; hy = y - s * .80
    for m in (-1, 1):
        ex, ey = x + m * r * .52, hy - r * .14
        if blink > .5: line(c, [(ex - r * .22, ey), (ex + r * .22, ey)], r * .12, rgb('FF8A3C'), a * .6)
        else: glow(c, ex, ey, r * 1.1, rgb('FF7A2E'), .55 * a); c.new_path(); c.arc(ex, ey, r * .34, 0, 7); fillc(c, 'FF9A3C', a); c.new_path(); c.arc(ex + look[0] * r * .1, ey + look[1] * r * .1, r * .14, 0, 7); fillc(c, '1A0E14', a)
def heart43(c, x, y, s, a=1.0, col='F0567E', rot=0.0):
    if s <= 1: return
    c.save(); c.translate(x, y); c.rotate(rot); path(c, ('M', 0, s * .42), ('C', -s * .72, -s * .06, -s * .44, -s * .62, 0, -s * .22), ('C', s * .44, -s * .62, s * .72, -s * .06, 0, s * .42), 'Z'); c.push_group() if a < 1 else None; path(c, ('M', 0, s * .42), ('C', -s * .72, -s * .06, -s * .44, -s * .62, 0, -s * .22), ('C', s * .44, -s * .62, s * .72, -s * .06, 0, s * .42), 'Z'); fill_stroke(c, col, s * .12); (c.pop_group_to_source(), c.paint_with_alpha(a)) if a < 1 else None; c.restore()
def heat43(c, fn, cx, cy, r, stops):
    """What fn draws, as a heat camera sees it: only its shape, warm in the middle."""
    c.push_group(); fn(); p = c.pop_group(); g = cairo.RadialGradient(cx, cy, 0, cx, cy, r); [g.add_color_stop_rgb(a, *cq43(q)) for a, q in stops]; c.set_source(g); c.mask(p); c.new_path()
HOT43 = ((0, 'FFFDE8'), (.30, 'FFE25A'), (.58, 'FF9A2E'), (.82, 'F0484E'), (1, 'A8247A')); COLD43 = ((0, '58C6D8'), (.35, '3E7FD0'), (.7, '3A4AB0'), (1, '2C2A80'))
def hotpig43(c, x, y, s, t=0.0, seed=0, turn=0.0, k=1.0):
    """A pigeon in the heat camera."""
    w = s * .33; r = s * .165; hy = y - s * .80
    def body(e=0.0): path(c, ('M', x - r * .8 - e, hy), ('C', x - w * 1.0 - e, y - s * .60, x - w * 1.2 - e, y - s * .40, x - w * .95 - e, y - s * .18), ('C', x - w * .7, y + e, x + w * .7, y + e, x + w * .95 + e, y - s * .18), ('C', x + w * 1.2 + e, y - s * .40, x + w * 1.0 + e, y - s * .60, x + r * .8 + e, hy), 'Z')
    def hd(e=0.0): c.new_path(); c.arc(x, hy, r + e, 0, 7)
    [(f_(s * .035), fillc(c, '2A1048')) for f_ in (body, hd)]; q = .5 + .5 * math.sin(t * 5 + seed)
    for f_ in (body, hd): g = cairo.RadialGradient(x, y - s * .42, s * .02, x, y - s * .44, s * .60); [g.add_color_stop_rgb(a, *mix(rgb('4A2E9A'), rgb(v), k)) for a, v in ((0, 'FFFDE8'), (.34 + .05 * q, 'FFE25A'), (.62, 'FF9A2E'), (.90, 'F0484E'), (1, 'C8387A'))]; f_(); c.set_source(g); c.fill()
    for m in (-1, 1): c.new_path(); c.arc(x + m * r * .50, hy - r * .1, r * .20, 0, 7); fillc(c, '2A1048')
    poly(c, [(x - r * .18, hy + r * .18), (x + r * .18, hy + r * .18), (x, hy + r * .66)]); fillc(c, '6A2A9A')

# ---------------- what somebody left there ----------------
def bowl43(c, x, y, s, t=0.0, lit=1.0, drops=(), ice=0.0, name=''):
    """A metal bowl with water. x, y: the ground under it; s: its width. drops: seconds since something touched the water."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = s * .024; path(c, ('M', x - s * .42, y - s * .30), ('L', x - s * .52, y), ('L', x + s * .52, y), ('L', x + s * .42, y - s * .30), 'Z'); fill_stroke(c, q('A8B0CC'), lw, ink); poly(c, [(x - s * .30, y - s * .22), (x - s * .22, y - s * .22), (x - s * .26, y - s * .03), (x - s * .35, y - s * .03)]); fillc(c, (1, 1, 1), .5 * lit); oval(c, x, y - s * .30, s * .45, s * .14); fill_stroke(c, q('C9D0E6'), lw, ink); c.save(); oval(c, x, y - s * .29, s * .39, s * .110); fillc(c, q('3E9AD0') if not ice else q('D8ECFA')); oval(c, x, y - s * .29, s * .39, s * .110); c.clip()
    if not ice:
        for d in drops:
            if 0 < d < 1.3: [(oval(c, x + s * .02, y - s * .285, s * (.04 + .34 * d) * z, s * (.012 + .10 * d) * z), c.set_source_rgba(1, 1, 1, .85 * (1 - d / 1.3)), c.set_line_width(s * .012), c.stroke()) for z in (1, .6)]
        line(c, [(x - s * .26, y - s * .31), (x - s * .10, y - s * .335)], s * .018, (1, 1, 1), .75)
    else: [line(c, P, s * .012, (1, 1, 1), .9) for P in (((x - s * .2, y - s * .30), (x - s * .04, y - s * .26), (x + s * .1, y - s * .32), (x + s * .26, y - s * .28)), ((x - s * .04, y - s * .26), (x + s * .02, y - s * .20)))]
    c.restore(); oval(c, x, y - s * .29, s * .39, s * .110); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke()
    if name: text(c, name, x + s * .06, y - s * .07, s * .13, INK if lit > .5 else ink)
def bucket43(c, x, y, s, t=0.0, lit=1.0, ice=1.0, feed=0.0, handle=1.0, rot=0.0, spill=0.0):
    """A bucket: with ice in it, or with grain. x, y: the ground under it (or, tipped, under its middle); s: its height."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = s * .036; c.save(); c.translate(x, y); c.rotate(rot); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if handle: c.new_path(); c.arc(0, -s * .86, s * .40, math.pi * 1.02, math.pi * 1.98); c.set_source_rgb(*ink); c.set_line_width(s * .05); c.stroke()
    path(c, ('M', -s * .42, -s * .84), ('L', -s * .32, 0), ('L', s * .32, 0), ('L', s * .42, -s * .84), 'Z'); fill_stroke(c, q('7E8CB4' if ice else 'D8A03C'), lw, ink); [line(c, [(-s * (.42 - .1 * v), -s * .84 * (1 - v)), (s * (.42 - .1 * v), -s * .84 * (1 - v))], lw * .7, ink, .7) for v in (.22, .74)]; oval(c, 0, -s * .84, s * .42, s * .11); fill_stroke(c, q('4A5474'), lw, ink)
    if ice: path(c, ('M', -s * .38, -s * .85), ('C', -s * .30, -s * 1.02, s * .30, -s * 1.04, s * .38, -s * .85), ('C', s * .2, -s * .74, -s * .2, -s * .74, -s * .38, -s * .85), 'Z'); fill_stroke(c, q('CFE8FA'), lw * .8, ink); [line(c, P, s * .018, (1, 1, 1), .9) for P in (((-s * .2, -s * .90), (-s * .04, -s * .84), (s * .08, -s * .92), (s * .24, -s * .86)), ((-s * .04, -s * .84), (0, -s * .78)))]; [(poly(c, [(s * d - s * .04, -s * .80), (s * d + s * .04, -s * .80), (s * d, -s * (.80 - l))]), fill_stroke(c, q('E4F4FF'), lw * .5, ink)) for d, l in ((-.32, .30), (-.12, .20), (.10, .36), (.30, .24))]
    if feed: path(c, ('M', -s * .36, -s * .85), ('C', -s * .2, -s * (.85 + .24 * feed), s * .2, -s * (.85 + .24 * feed), s * .36, -s * .85), ('C', s * .2, -s * .76, -s * .2, -s * .76, -s * .36, -s * .85), 'Z'); fill_stroke(c, q('F4C95A'), lw * .8, ink); R = random.Random(3); [(oval(c, R.uniform(-.28, .28) * s, -s * R.uniform(.82, .92), s * .022, s * .016), fillc(c, q(R.choice(('B8742E', 'FFF0B8', 'D8432E'))))) for _ in range(16)]
    c.restore()
def grain43(c, x, y, w, h, n=60, lit=1.0, seed=4): R = random.Random(seed); [(oval(c, x + R.gauss(0, .3) * w, y + R.gauss(0, .3) * h, R.uniform(6, 10), R.uniform(4, 7), R.uniform(0, 3)), fillc(c, mt(R.choice(('F4C95A', 'E0A03C', 'FFF0B8', 'D8432E')), lit))) for _ in range(n)]
def thermos43(c, x, y, s, t=0.0, lit=1.0, steam=1.0):
    ink = mink(lit); q = lambda v: mt(v, lit); lw = s * .035; rr(c, x - s * .16, y - s * .74, s * .32, s * .74, s * .05); fill_stroke(c, q('C9443E'), lw, ink); c.save(); rr(c, x - s * .16, y - s * .74, s * .32, s * .74, s * .05); c.clip(); [(c.rectangle(x - s * .2, y - s * (.62 - .16 * i), s * .4, s * .06), fillc(c, q('F6E7B8'), .8)) for i in range(4)]; [(c.rectangle(x - s * .12 + s * .11 * i, y - s, s * .035, s), fillc(c, q('7E2338'), .55)) for i in range(3)]; c.restore(); rr(c, x - s * .13, y - s * .86, s * .26, s * .15, s * .03); fill_stroke(c, q('AEB6CE'), lw, ink); rr(c, x + s * .26, y - s * .26, s * .28, s * .26, s * .05); fill_stroke(c, q('AEB6CE'), lw, ink); c.new_path(); c.arc(x + s * .56, y - s * .14, s * .07, -math.pi * .5, math.pi * .5); c.set_source_rgb(*ink); c.set_line_width(s * .045); c.stroke()
    for i in range(2 if steam else 0): xx = x + s * (.34 + .13 * i); P = [(xx + s * .04 * math.sin(t * 2.4 + j * 1.1 + i), y - s * (.32 + .09 * j)) for j in range(5)]; line(c, P, s * .030, (1, 1, 1), .55)
def radio43(c, x, y, s, clock_='7:00', lit=1.0, on=1.0, t=0.0):
    """A small radio with a clock. x, y: the ground; s: its width."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = s * .022; line(c, [(x + s * .38, y - s * .50), (x + s * .62, y - s * 1.0)], s * .026, ink); rr(c, x - s * .5, y - s * .54, s, s * .52, s * .07); fill_stroke(c, q('8A4A3A'), lw, ink); rr(c, x - s * .44, y - s * .47, s * .56, s * .38, s * .03); fill_stroke(c, '1A1626', lw * .8, ink); glow(c, x - s * .16, y - s * .28, s * .5, rgb('FF5A3C'), .35 * on); text(c, clock_, x - s * .16, y - s * .205, s * .215, mix(rgb('5A2020'), rgb('FF6A44'), on)); [(c.new_path(), c.arc(x + s * .30, y - s * .28, s * r, 0, 7), c.set_source_rgb(*ink), c.set_line_width(lw * .8), c.stroke()) for r in (.13, .08, .035)]
def chair43(c, x, y, s, lit=1.0, coat=False):
    """A folding chair with a cushion that has seen a lot of evenings. x, y: the ground; s: its height."""
    ink = mink(lit); q = lambda v: mt(v, lit); w = s * .045
    for a, b in (((-.26, 0), (.20, -.52)), ((.26, 0), (-.20, -.52)), ((-.22, -.50), (-.26, -1.0)), ((.22, -.50), (.26, -1.0))): line(c, [(x + a[0] * s, y + a[1] * s), (x + b[0] * s, y + b[1] * s)], w * 1.8, ink); line(c, [(x + a[0] * s, y + a[1] * s), (x + b[0] * s, y + b[1] * s)], w, q('B07A4E'))
    rr(c, x - s * .29, y - s * 1.02, s * .58, s * .20, s * .03); fill_stroke(c, q('B07A4E'), w * .5, ink); rr(c, x - s * .31, y - s * .60, s * .62, s * .13, s * .06); fill_stroke(c, q('3E6FB4'), w * .5, ink); c.save(); rr(c, x - s * .31, y - s * .60, s * .62, s * .13, s * .06); c.clip(); [(c.rectangle(x - s * .31 + s * .11 * i, y - s * .7, s * .035, s * .3), fillc(c, q('F2C14E'), .75)) for i in range(6)]; c.rectangle(x - s * .4, y - s * .55, s * .8, s * .025); fillc(c, q('F2C14E'), .75); c.restore()
def shoe43(c, x, y, s, rot=0.0, a=.5, col=(.05, .03, .08)):
    c.save(); c.translate(x, y); c.rotate(rot); oval(c, 0, -s * .20, s * .17, s * .27); fillc(c, col, a); oval(c, 0, s * .28, s * .13, s * .15); fillc(c, col, a); c.restore()
def coopwin43(c, t, x, y, w, h, tod, tod2=None, k=0.0, lit=1.0, fn=None):
    """The window of the pigeons' house from inside, with wire in front of the city."""
    c.save(); c.rectangle(x, y, w, h); c.clip(); c.translate(x + w / 2 - 540, y + h / 2 - 880); city43(c, t, tod, 1010)
    if tod2 and k > .01: c.push_group(); city43(c, t, tod2, 1010); c.pop_group_to_source(); c.paint_with_alpha(k)
    (fn(c) if fn else None); c.restore(); c.save(); c.rectangle(x, y, w, h); c.clip(); [line(c, [(x + i * 46 - h, y), (x + i * 46, y + h)], 3, INK, .45) for i in range(int((w + h) / 46) + 2)]; [line(c, [(x + i * 46, y), (x + i * 46 - h, y + h)], 3, INK, .45) for i in range(int((w + h) / 46) + 2)]; c.restore(); c.rectangle(x, y, w, h); c.set_source_rgb(*mink(lit)); c.set_line_width(34); c.stroke_preserve(); c.set_source_rgb(*mt('B07A4E', lit)); c.set_line_width(18); c.stroke(); line(c, [(x + w / 2, y), (x + w / 2, y + h)], 26, mink(lit)); line(c, [(x + w / 2, y), (x + w / 2, y + h)], 13, mt('B07A4E', lit))
def pile43(c, x, y, r, t=0.0, k=9.0, lit=1.0, love=None, sleepy=0.0, seed=1, drop=0.0, n=41, z=1.0):
    """All of them on top of him: he sits in the middle, his head at x, y with radius r. k: seconds since the first one came. drop: how much they still move."""
    R = random.Random(seed); P = [(x + r * .1, y - r * 1.02, r * 1.02, -1)]
    for j, (nn, yy, w, sz) in enumerate(((4, 1.95, 3.9, 1.18), (7, 2.62, 5.6, 1.24), (8, 3.40, 6.3, 1.32), (8, 4.25, 6.6, 1.40), (7, 5.2, 6.4, 1.50), (6, 6.2, 6.0, 1.58))):
        for i in range(nn): P.append((x + r * (w * (i / (nn - 1) - .5) + R.uniform(-.12, .12)), y + r * (yy + R.uniform(-.10, .10) + (.35 * (2 * abs(i / (nn - 1) - .5)) ** 2)), r * sz * z, j))
    for i, (px, py, s, j) in enumerate(P[:n]):
        q = clamp((k - .035 * i) / .22); 
        if q <= 0: continue
        b = 1.0 if sleepy > .5 and i % 3 else blinks(t + i * 1.3, (.5, 2.7, 4.1)); pig43(c, px, py - (1 - ease(q)) * 520, s, t, KINDS43[(i * 7 + 2) % 11], lit, blink=b, seed=i, feet=j < 0, puff=.8, look=(clamp((x - px) / r * .3, -1, 1), clamp((y - py) / r * .2, -1, 1)) if not sleepy else (0, .6), tilt=.05 * math.sin(t * 2 + i))

# ---------------- eight million people ----------------
def cat43(c, x, y, s, t=0.0, lit=1.0, col='3A3048'):
    ink = mink(lit); q = mt(col, lit); P = [(x + s * .30, y - s * .04), (x + s * .62, y - s * .06), (x + s * .70 + s * .06 * math.sin(t * 2.4), y + s * .22), (x + s * .62 + s * .12 * math.sin(t * 2.4), y + s * .42)]; line(c, P, s * .16, ink); line(c, P, s * .08, q); path(c, ('M', x - s * .30, y), ('C', x - s * .40, y - s * .5, x - s * .2, y - s * .62, x, y - s * .62), ('C', x + s * .2, y - s * .62, x + s * .42, y - s * .5, x + s * .34, y), 'Z'); fill_stroke(c, q, s * .05, ink); hy = y - s * .72; [(poly(c, [(x + m * s * .26, hy - s * .06), (x + m * s * .25, hy - s * .38), (x + m * s * .05, hy - s * .22)]), fill_stroke(c, q, s * .05, ink)) for m in (-1, 1)]; oval(c, x, hy, s * .28, s * .24); fill_stroke(c, q, s * .05, ink); [(oval(c, x + m * s * .11, hy - s * .02, s * .045, s * .06), fillc(c, 'F2E05A')) for m in (-1, 1)]
def life43(c, w, h, kind, t, seed):
    """What goes on behind one window: 0, 0 is the middle of its lower edge."""
    R = random.Random(seed); ph = R.uniform(0, 6); A = rgb(R.choice(('FFC861', 'FFB85A', 'FFD98A', 'F2A25A')))
    c.rectangle(-w / 2, -h, w, h); lgrad(c, 0, -h, 0, 0, ((0, mix(A, INK, .10)), (1, mix(A, rgb('C9603C'), .45)))) if kind not in ('tv', 'sleep', 'lap', 'fish') else c.set_source_rgb(*rgb({'tv': '2C3E7A', 'sleep': '141838', 'lap': '232A5A', 'fish': '1E3A5E'}[kind])); c.fill(); s = h
    f = lambda x, s_, k, y=0, **q: folk26(c, x, y, s_, k, **q)
    if kind == 'tv': g = .55 + .45 * noise(t * 7 + ph); glow(c, 0, 0, h * 1.1, rgb('8FC4FF'), .55 * g); rr(c, -w * .46, -h * .34, w * .92, h * .6, 16); fill_stroke(c, '7A3E5A', 6); [face26(c, m * w * .2, -h * .44, h * .15, seed + (m > 0), look=(0, .4), lit=.72 + .2 * g, mood='happy') for m in (-1, 1)]; rr(c, -w * .16, -h * .20, w * .32, h * .16, 5); fill_stroke(c, 'F6E7B8', 5); [(c.new_path(), c.arc(-w * .1 + w * .05 * i, -h * .21, h * .035, 0, 7), fillc(c, 'FFF3C9')) for i in range(5)]
    if kind == 'yoga': c.save(); c.translate(0, -h * .04); c.rotate(math.pi + .05 * math.sin(t * 3 + ph)); folk26(c, 0, h * .80, h * .84, seed, feet=((-.10, 0), (.12, -.05)), hands=((-.16, -.16), (.16, -.16))); c.restore(); rr(c, -w * .36, -h * .05, w * .72, h * .05, 3); fill_stroke(c, 'E0567E', 4)
    if kind == 'cat': rr(c, -w * .42, -h * .62, w * .22, h * .62, 6); fill_stroke(c, '5E8E5A', 5); cat43(c, w * .08, 0, h * .58, t + ph)
    if kind == 'cook': a = (t * .9 + ph / 6) % 1; f(-w * .14, h * .90, seed, hands=((.28, .06), (.30, .10)), look=(.7, -.6)); px, py = w * .20, -h * .47; line(c, [(px - w * .14, py), (px + w * .16, py)], h * .06, INK); oval(c, px + w * .06, py - h * .05 - h * .36 * math.sin(math.pi * a), h * .10, h * .035, a * 6.3); fill_stroke(c, 'E8B45A', 4)
    if kind == 'piano': f(-w * .16, h * .80, seed, facing=1, hands=((.24, .13 + .02 * math.sin(t * 13)), (.28, .13 + .02 * math.cos(t * 11))), look=(.8, .4)); rr(c, w * .10, -h * .56, w * .44, h * .56, 5); fill_stroke(c, '3A2A3E', 6); c.rectangle(w * .02, -h * .42, w * .16, h * .06); fill_stroke(c, 'F6F2E4', 4); [soundword(c, '\u266a', w * (.1 + .1 * i), -h * .66, h * .16, PAPER, (t * .8 + i * .5) % 1.2, 1.1, 10, -26) for i in range(2)]
    if kind == 'dance': a = t * 2.6 + ph; x = w * .06 * math.sin(a); f(x - w * .13, h * .86, seed, hands=((.24, .02), (.22, .16)), lean=.08 * math.sin(a), look=(1, 0), mood='happy'); f(x + w * .13, h * .80, seed + 3, hands=((-.24, .02), (-.22, .16)), lean=-.08 * math.sin(a), facing=-1, look=(-1, 0), mood='happy')
    if kind == 'baby': b = abs(math.sin(t * 3 + ph)) * h * .03; f(-w * .02, h * .92, seed, y=-b * .4, hands=((.16, .14), (.20, .08)), look=(.6, .3), mood='happy'); face26(c, w * .16, -h * .50 - b, h * .085, seed + 5, kid=True, mood='calm', blink=1); line(c, [(w * .08, -h * .42 - b), (w * .24, -h * .42 - b)], h * .10, rgb('9CD8E8')); line(c, [(w * .36, -h), (w * .36, -h * .78)], 3, INK); [(c.new_path(), c.arc(w * .36 + m * w * .07, -h * .74 + h * .02 * math.sin(t * 2 + m), h * .03, 0, 7), fill_stroke(c, q, 3)) for m, q in ((-1, 'F0567E'), (1, 'FFD24A'))]
    if kind == 'read': glow(c, -w * .26, -h * .70, h * .7, rgb('FFF0C0'), .8); line(c, [(-w * .26, 0), (-w * .26, -h * .66)], 7, INK); poly(c, [(-w * .40, -h * .62), (-w * .33, -h * .82), (-w * .19, -h * .82), (-w * .12, -h * .62)]); fill_stroke(c, 'E0567E', 5); rr(c, -w * .08, -h * .52, w * .46, h * .52, 14); fill_stroke(c, '3E8E7A', 6); face26(c, w * .15, -h * .50, h * .14, seed, look=(0, .9)); poly(c, [(-w * .02, -h * .30), (w * .15, -h * .24), (w * .32, -h * .30), (w * .32, -h * .08), (w * .15, -h * .02), (-w * .02, -h * .08)]); fill_stroke(c, 'F6F2E4', 5); line(c, [(w * .15, -h * .24), (w * .15, -h * .02)], 4, INK)
    if kind == 'party':
        for i, x in enumerate((-.28, 0, .28)): b = abs(math.sin(t * 5 + i * 1.3 + ph)) * h * .05; face26(c, x * w, -h * .34 - b, h * .13, seed + i, kid=i == 1, mood='happy', look=(0, .3)); poly(c, [(x * w - h * .09, -h * .44 - b), (x * w, -h * .72 - b), (x * w + h * .09, -h * .44 - b)]); fill_stroke(c, ('F0567E', 'FFD24A', '39C4B0')[i], 4)
        rr(c, -w * .20, -h * .16, w * .40, h * .16, 6); fill_stroke(c, 'FBE3EC', 5); line(c, [(0, -h * .16), (0, -h * .24)], 6, rgb('5AA8F0')); glow(c, 0, -h * .27, h * .16, rgb('FFE08A'), .9); [(c.rectangle((R.uniform(-.45, .45)) * w, -h + ((R.random() + t * .35) % 1) * h * .8, 7, 7), fillc(c, R.choice(('F0567E', 'FFD24A', '39C4B0', 'FFFFFF')))) for _ in range(12)]
    if kind == 'sleep': rr(c, -w * .42, -h * .30, w * .84, h * .30, 14); fill_stroke(c, '4A5AA0', 5); face26(c, -w * .18, -h * .34, h * .12, seed, blink=1, lit=.6); [soundword(c, 'z', -w * .02 + 14 * i, -h * .5 - 12 * i, h * .20, rgb('C4CEFF'), (t * .6 + i * .45) % 1.4, 1.3, 16, -30) for i in range(2)]
    if kind == 'lift': k = .5 + .5 * math.sin(t * 3.4 + ph); y = lerp(.06, -.34, k); f(0, h * .82, seed, hands=((-.24, y), (.24, y)), mood='scared' if k > .5 else 'calm'); yy = -h * .82 * .73 + y * h * .82; line(c, [(-w * .42, yy), (w * .42, yy)], 8, INK); [(rr(c, m * w * .38 - 9, yy - h * .13, 18, h * .26, 5), fill_stroke(c, '4A5474', 4)) for m in (-1, 1)]
    if kind == 'lap': glow(c, 0, -h * .1, h * .8, rgb('BFE0FF'), .6); face26(c, 0, -h * .40, h * .16, seed, look=(0, .8), lit=.86); rr(c, -w * .24, -h * .24, w * .48, h * .22, 6); fill_stroke(c, 'AEB6CE', 5); c.new_path(); c.arc(0, -h * .13, h * .025, 0, 7); fillc(c, 'FFFFFF')
    if kind == 'fish': rr(c, -w * .40, -h * .60, w * .80, h * .50, 8); fill_stroke(c, '48B8D8', 6); [(oval(c, xx, yy, h * .075, h * .045), fill_stroke(c, q, 4), poly(c, [(xx - sg * h * .06, yy), (xx - sg * h * .13, yy - h * .05), (xx - sg * h * .13, yy + h * .05)]), fill_stroke(c, q, 4)) for xx, yy, sg, q in [(w * .28 * math.sin(t * .9 + i * 2.1), -h * (.22 + .12 * i), 1 if math.cos(t * .9 + i * 2.1) > 0 else -1, q) for i, q in enumerate(('FF8A3C', 'FFD24A', 'F0567E'))]]; rr(c, -w * .44, -h * .10, w * .88, h * .10, 3); fill_stroke(c, '5A3A34', 5)
    if kind == 'sax': f(-w * .04, h * .86, seed, hands=((.10, .10), (.16, .20)), lean=-.10 + .08 * math.sin(t * 4), look=(.3, 0), blink=1); line(c, [(w * .02, -h * .62), (w * .10, -h * .56), (w * .12, -h * .30), (w * .20, -h * .26), (w * .24, -h * .38)], h * .075, INK); line(c, [(w * .02, -h * .62), (w * .10, -h * .56), (w * .12, -h * .30), (w * .20, -h * .26), (w * .24, -h * .38)], h * .040, rgb('FFCB4A')); [soundword(c, '\u266b', w * (.24 + .05 * i), -h * .54, h * .18, SUN_L, (t * .9 + i * .55) % 1.2, 1.1, 14, -30) for i in range(2)]
LIFE43 = ('tv', 'yoga', 'read', 'cat', 'cook', 'piano', 'sleep', 'party', 'dance', 'lap', 'baby', 'lift', 'fish', 'sax', 'tv', 'sleep', 'cook', 'dance', 'cat', 'lap', 'party', 'read', 'yoga', 'piano')
def wall43(c, t, cols=4, rows=6, x0=-10, y0=300, cw=276, ch=296, lit=.8):
    """The house across the street: a small life in every window."""
    P = TOD43['night']; bricks43(c, -400, -300, W + 800, H + 700, '4A3A64', P, 7, 74, 34, .14); ink = mink(lit)
    for j in range(-1, rows):
        for i in range(-1, cols + 1):
            n = (j * 4 + i * 5 + 40) % 24 if (i < 0 or i >= cols or j < 0) else j * cols + i; x, y = x0 + cw * (i + .5), y0 + ch * j + 240; w, h = cw * .74, ch * .70; glow(c, x, y - h / 2, cw * .72, rgb('FFB85A') if LIFE43[n % 24] not in ('tv', 'sleep', 'lap', 'fish') else rgb('6A8AE0'), .30); c.save(); c.rectangle(x - w / 2, y - h, w, h); c.clip(); c.translate(x, y); life43(c, w, h, LIFE43[n % 24], t, n * 3 + 11); c.restore(); c.rectangle(x - w / 2, y - h, w, h); c.set_source_rgb(*ink); c.set_line_width(17); c.stroke_preserve(); c.set_source_rgb(*rgb('B8B0D8')); c.set_line_width(7); c.stroke()
            rr(c, x - w * .60, y + 2, w * 1.20, 20, 4); fill_stroke(c, '8078A8', 6, ink); path(c, ('M', x - w * .60, y + 2), ('C', x - w * .5, y - 18, x + w * .1, y - 16, x + w * .2, y - 14), ('C', x + w * .4, y - 20, x + w * .58, y - 14, x + w * .60, y + 2), 'Z'); fill_stroke(c, 'B8C6F0', 5, ink)
def look_down43(c, t, z=lambda X, Y, Z: (X, Y), vy=760, P=None, k=0.0, lit=.8):
    """Over the edge of the roof: eleven floors down to the street."""
    P = P or TOD43['night']; ink = mink(lit); F = lambda X, Y, Z: (540 + X / Z, vy + Y / Z); ZF = 10.4; c.rectangle(-400, -400, W + 800, H + 800); fillc(c, '0A0E2C')
    a, b = F(-6000, 0, ZF)[0], F(6000, 0, ZF)[0]; y0, y1 = vy - 1400 / ZF, vy + 1250 / ZF; c.rectangle(a, y0, b - a, y1 - y0); fillc(c, '3E4680'); c.rectangle(a, y0 + 26, b - a, y1 - y0 - 56); fillc(c, '2A3060'); [(c.rectangle(-60 + 70 * i, vy - 12, 34, 5), fillc(c, 'F2D06A', .8)) for i in range(18)]
    R = random.Random(3)
    for i in range(7): d = 1 if i % 2 else -1; x = (R.uniform(0, 1300) + d * t * 90) % 1300 - 110; y = vy + (24 if d > 0 else -46); rr(c, x, y, 54, 25, 7); fill_stroke(c, R.choice(('F2C230', 'C8463E', '6A8AE0', 'F2C230', 'E8E8F4')), 4, ink); glow(c, x + (62 if d > 0 else -8), y + 12, 36, rgb('FFF0B8'), .8)
    for i in range(16): x = (R.uniform(0, 1250) + (1 if i % 2 else -1) * t * 14) % 1250 - 90; y = vy + (R.uniform(66, 88) if i % 3 else -R.uniform(76, 104)); c.new_path(); c.arc(x, y, 6, 0, 7); fillc(c, R.choice(('F0A08A', 'FFD24A', '9CD8E8', 'F6F2E4', '8E5A3A')))
    def walls(c):
        for sg, Y, col in ((-1, -1400, '3A2E5C'), (1, 1250, '4E3E70')):
            XX = 6400; poly(c, [F(-XX, Y, 1 if sg > 0 else .9), F(XX, Y, 1 if sg > 0 else .9), F(XX, Y, ZF), F(-XX, Y, ZF)]); g = cairo.LinearGradient(0, F(0, Y, 1)[1], 0, F(0, Y, ZF)[1]); g.add_color_stop_rgb(0, *mix(rgb(col), rgb('8A78C0'), .10)); g.add_color_stop_rgb(1, *mix(rgb(col), INK, .45)); c.set_source(g); c.fill(); Q = random.Random(7 + sg)
            for f in range(11):
                za, zb = 1.25 + f * .84, 1.25 + f * .84 + .50
                for i in range(-23, 24):
                    X = i * 270 + (60 if abs(i) > 6 else 0) * (1 if i > 0 else -1); on = Q.random() < .50
                    if abs(X) / zb > 700: continue
                    poly(c, [F(X - 74, Y, za), F(X + 74, Y, za), F(X + 74, Y, zb), F(X - 74, Y, zb)]); fill_stroke(c, mix(rgb('FFC861'), rgb('FF9A5C'), Q.random() * .6) if on else '1C1A40', 11 / za, ink); poly(c, [F(X - 96, Y - sg * 26, zb), F(X + 96, Y - sg * 26, zb), F(X + 96, Y, zb), F(X - 96, Y, zb)]); fillc(c, 'A8B6E8', .9)
                A, B = F(-XX, Y, zb + .20), F(XX, Y, zb + .20); line(c, [A, B], 9 / za, ink, .55)
            for X in (-1880, 1880, -4200, 4200): line(c, [F(X, Y, 1), F(X, Y, ZF)], 5, ink, .8)
    put43(c, once43(f'walls{vy}', W, H, walls), 0, 0)
    return F
def fallword43(c, F, s, u, X=0, Y=420, z0=1.15, z1=9.6, d=1.4, size=300):
    """A word that falls down between the houses."""
    v = clamp(u / d); z = lerp(z0, z1, v ** 1.6); x, y = F(X, Y, z); c.save(); c.translate(x, y); c.rotate(.10 * math.sin(u * 5)); text(c, s, 0, 0, size / z, PAPER, stroke=.16 * size / z, stroke_col=INK); c.restore(); return z

# ---------------- the street ----------------
def dachs43(c, x, y, s, t=0.0, lit=1.0, face=1, up=0.0, wag=1.0, walk=0.0, blink=0.0, wow=0.0, sweater='E0463C'):
    """A long dog in a sweater. x, y: the ground under its middle; s: its length; up: how far its head goes up."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = s * .024; col, dk = 'B8693A', '7E4428'; c.save(); c.translate(x, y); c.scale(face, 1); c.set_line_join(cairo.LINE_JOIN_ROUND)
    a = -2.2 + .45 * math.sin(t * 13) * wag; line(c, [(-s * .44, -s * .25), (-s * .44 + s * .22 * math.cos(a), -s * .25 + s * .22 * math.sin(a))], s * .075, ink); line(c, [(-s * .44, -s * .25), (-s * .44 + s * .22 * math.cos(a), -s * .25 + s * .22 * math.sin(a))], s * .035, q(col))
    for i, dx in enumerate((-.36, -.27, .20, .29)): d = s * .05 * math.sin(t * 11 + i * 1.7) * walk; line(c, [(s * dx, -s * .14), (s * dx + d, -s * .02)], s * .095, ink); line(c, [(s * dx, -s * .14), (s * dx + d, -s * .02)], s * .048, q(dk if i % 2 else col))
    rr(c, -s * .48, -s * .34, s * .92, s * .22, s * .11); fill_stroke(c, q(col), lw, ink); rr(c, -s * .30, -s * .355, s * .56, s * .25, s * .08); fill_stroke(c, q(sweater), lw, ink); [line(c, [(s * dx, -s * .345), (s * dx, -s * .115)], s * .030, q('F6E7B8')) for dx in (-.20, -.08, .04, .16)]
    c.translate(s * .36, -s * .30); c.rotate(-1.05 * up); line(c, [(0, 0), (s * .08, -s * .10)], s * .20, ink); line(c, [(0, 0), (s * .08, -s * .10)], s * .145, q(col)); hx, hy = s * .12, -s * .16; path(c, ('M', hx - s * .12, hy - s * .02), ('C', hx - s * .12, hy - s * .16, hx + s * .06, hy - s * .16, hx + s * .12, hy - s * .07), ('L', hx + s * .30, hy - s * .02), ('C', hx + s * .35, hy + s * .02, hx + s * .33, hy + s * .07, hx + s * .28, hy + s * .08), ('L', hx, hy + s * .10), ('C', hx - s * .10, hy + s * .10, hx - s * .12, hy + s * .06, hx - s * .12, hy - s * .02), 'Z'); fill_stroke(c, q(col), lw, ink)
    c.new_path(); c.arc(hx + s * .315, hy - s * .005, s * .034, 0, 7); fillc(c, ink)
    if blink > .5: line(c, [(hx + s * .02, hy - s * .05), (hx + s * .09, hy - s * .05)], s * .018, ink)
    else: c.new_path(); c.arc(hx + s * .055, hy - s * .05, s * (.026 + .012 * wow), 0, 7); fillc(c, ink); c.new_path(); c.arc(hx + s * .064, hy - s * .06, s * .009, 0, 7); fillc(c, (1, 1, 1))
    e = .25 * math.sin(t * 7) * walk; path(c, ('M', hx - s * .10, hy - s * .10), ('C', hx - s * .22, hy - s * .02, hx - s * (.20 - .1 * e), hy + s * .14, hx - s * (.10 - .1 * e), hy + s * .15), ('C', hx - s * .02, hy + s * .14, hx + s * .01, hy + s * .02, hx - s * .02, hy - s * .09), 'Z'); fill_stroke(c, q(dk), lw, ink); c.restore()
def phones43(c, x, y, r, lit=1.0, col='F0567E'):
    """Headphones on a head at x, y."""
    c.new_path(); c.arc(x, y - r * .06, r * 1.18, math.pi * 1.02, math.pi * 1.98); c.set_source_rgb(*mink(lit)); c.set_line_width(r * .34); c.stroke(); c.new_path(); c.arc(x, y - r * .06, r * 1.18, math.pi * 1.02, math.pi * 1.98); c.set_source_rgb(*mt(col, lit)); c.set_line_width(r * .16); c.stroke()
    for m in (-1, 1): rr(c, x + m * r * 1.10 - r * .22, y - r * .22, r * .44, r * .66, r * .18); fill_stroke(c, mt(col, lit), r * .12, mink(lit))
def shop43(c, x, y, w, h, name, col, P, lit, seed=1, t=0.0):
    """A shop at night, on the ground floor."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.rectangle(x, y - h, w, h); fill_stroke(c, q('5A4A72'), 8, ink); c.rectangle(x + w * .07, y - h * .62, w * .58, h * .50); fill_stroke(c, 'FFD98A', 8, ink); R = random.Random(seed); c.save(); c.rectangle(x + w * .07, y - h * .62, w * .58, h * .50); c.clip(); [(rr(c, x + w * (.10 + .11 * i), y - h * (.14 + R.uniform(.10, .24)), w * .08, h * .3, 6), fill_stroke(c, R.choice(('E0567E', '39C4B0', 'F2C14E', '5AA8F0', 'C9603C')), 5, ink)) for i in range(5)]; c.restore(); c.rectangle(x + w * .72, y - h * .64, w * .20, h * .64); fill_stroke(c, q('3E4A7A'), 8, ink); c.rectangle(x + w * .755, y - h * .58, w * .13, h * .30); fill_stroke(c, 'FFD98A', 6, ink); glow(c, x + w * .36, y - h * .36, w * .6, rgb('FFC861'), .40)
    for i in range(8): c.rectangle(x + w * (.02 + .12 * i), y - h * .76, w * .12, h * .13); fillc(c, q(col) if i % 2 else q('F6F2E4'))
    c.rectangle(x + w * .02, y - h * .76, w * .96, h * .13); c.set_source_rgb(*ink); c.set_line_width(7); c.stroke(); rr(c, x + w * .06, y - h * .97, w * .88, h * .16, 10); fill_stroke(c, q(col), 7, ink); text(c, name, x + w * .5, y - h * .855, h * .105, PAPER)
def street43(c, t, u=0.0, dog=1.0, up=0.0, hey=None, dx=0.0):
    """Down on the pavement at midnight: everybody looks at something else."""
    P = TOD43['night']; lit = .80; ink = mink(lit); c.rectangle(-300, -300, W + 600, H + 600); lgrad(c, 0, 0, 0, 1200, ((0, '1C1A44'), (1, '3A3468'))); c.fill(); bricks43(c, -300, -200, W + 600, 1100, '40365E', P, 5, 70, 32); R = random.Random(8)
    for i in range(6): x = -60 + 215 * i + dx * .6; c.rectangle(x, 120, 120, 200); fill_stroke(c, rgb('FFC861') if R.random() < .6 else rgb('1C1A40'), 8, ink); c.rectangle(x, 440, 120, 160); fill_stroke(c, rgb('FFB85A') if R.random() < .4 else rgb('1C1A40'), 8, ink)
    shop43(c, -90 + dx * .6, 1120, 620, 440, 'PIZZA', 'C9443E', P, lit, 3, t); shop43(c, 560 + dx * .6, 1120, 620, 440, 'SHOES', '3E8E7A', P, lit, 5, t); c.rectangle(-300, 1120, W + 600, 900); lgrad(c, 0, 1120, 0, 1700, ((0, '8C98D0'), (1, '4A5598'))); c.fill(); line(c, [(-300, 1120), (W + 300, 1120)], 8, ink); path(c, ('M', -300, 1420), ('C', 0, 1380, 200, 1440, 420, 1410), ('C', 700, 1370, 900, 1450, W + 300, 1400), ('L', W + 300, 1960), ('L', -300, 1960), 'Z'); fill_stroke(c, 'B8C6F2', 8, ink); [oval(c, R.uniform(-60, 1140), R.uniform(1170, 1340), R.uniform(20, 60), 6) or fillc(c, '6A78BC', .6) for _ in range(12)]
    hx, hy = 900, 1560; rr(c, hx - 44, hy - 150, 88, 150, 14); fill_stroke(c, 'D8323F', 9, ink); rr(c, hx - 74, hy - 112, 148, 36, 12); fill_stroke(c, 'D8323F', 9, ink); path(c, ('M', hx - 48, hy - 150), ('C', hx - 48, hy - 206, hx + 48, hy - 206, hx + 48, hy - 150), 'Z'); fill_stroke(c, 'D8323F', 9, ink); path(c, ('M', hx - 54, hy - 168), ('C', hx - 40, hy - 232, hx + 40, hy - 232, hx + 54, hy - 168), ('C', hx + 20, hy - 186, hx - 20, hy - 178, hx - 54, hy - 168), 'Z'); fill_stroke(c, 'F2F5FF', 7, ink)
def passers43(c, t, u, look=0.0):
    """Four who do not look up. Their way: left and right."""
    lit = .92; out = []
    for i, (x0, v, s, seed, f, pants) in enumerate(((170, 110, 500, 4, 1, '3A4468'), (1050, -130, 530, 9, -1, '2E3350'), (560, 105, 470, 14, 1, '5A3A52'))):
        x = x0 + v * u; p = t * 6.2 + i * 2; st = .10 * math.sin(p); r = folk26(c, x, 1262, s, seed, feet=((st, -.03 * max(0, math.cos(p))), (-st, -.03 * max(0, -math.cos(p)))), hands=((.14, .15), (.17, .13)) if i == 1 else ((.12 * math.sin(p), .26), (-.12 * math.sin(p), .26)), facing=f, lit=lit, pants=pants, look=(.7 * f, .9 if i == 1 else .2), mood='happy' if i == 0 else 'calm', blink=1 if i == 0 else 0); h, q = r['head'], r['r']
        if i == 0: phones43(c, h[0], h[1], q, lit); [soundword(c, '\u266a', h[0] + 60 + 20 * k, h[1] - 60, 60, PAPER, (t * .9 + k * .5) % 1.2, 1.1, 24, -50) for k in range(2)]
        if i == 1: sh = r['shoulder']; hx, hy = sh[0] + f * s * .20, sh[1] + s * .10; glow(c, hx, hy, 130, rgb('BFE0FF'), .7); rr(c, hx - 17, hy - 32, 34, 60, 7); fill_stroke(c, '1A1626', 5)
        if i == 2: bx, by = h[0] + f * s * .20, r['shoulder'][1] + s * .13; rr(c, bx - 78, by - 14, 156, 26, 4); fill_stroke(c, 'D8A86A', 6); text(c, 'PIZZA', bx, by + 8, 22, INK); [line(c, [(bx + 26 * (k - 1) + 5 * math.sin(t * 4 + k + j), by - 24 - 16 * j) for j in range(4)], 5, (1, 1, 1), .5) for k in range(3)]
        out.append(r)
    return out
HAIR43 = ('2A1E2E', '4A2E22', '7A4A2A', 'C98A3A', 'E8C86A', '8A8698', 'B8432E', '1E1A26')
def topman43(c, x, y, r, i, t=0.0, up=0.0, lit=1.0, rot=0.0, phone=False, wave=False):
    """Somebody from straight above. up: 0 one sees hair, 1 the face looks at us."""
    R = random.Random(i * 13 + 5); ink = mink(lit); q = lambda v: mt(v, lit); hr = R.choice(HAIR43); sh = R.choice(('C9443E', '3E6FB4', '39A08E', 'F2B23E', '7A4A8E', '5A6A8E', 'E0708A', '4A8E4A')); lw = r * .13; c.save(); c.translate(x, y); c.save(); c.rotate(rot); st = .35 * math.sin(t * 6 + i)
    if up < .5: [oval(c, m * r * .45, -r * .9 * st * m, r * .24, r * .40) or fill_stroke(c, q('2A2F42'), lw * .8, ink) for m in (-1, 1)]
    oval(c, 0, 0, r * 1.42, r * .82); fill_stroke(c, q(sh), lw, ink)
    for m in (-1, 1): hx, hy = (m * r * 1.35, -r * .5 * st * m) if not (wave and m > 0 and up > .5) else (r * 1.5, -r * (1.3 + .3 * math.sin(t * 12))); line(c, [(m * r * 1.05, 0), (hx, hy)], r * .52, ink); line(c, [(m * r * 1.05, 0), (hx, hy)], r * .30, q(sh)); c.new_path(); c.arc(hx, hy, r * .20, 0, 7); fill_stroke(c, q(SKINS43[i % 6]), lw * .7, ink)
    c.restore()
    if up < .5: c.new_path(); c.arc(0, 0, r, 0, 7); fill_stroke(c, q(hr), lw, ink); c.new_path(); c.arc(-r * .15, -r * .2, r * .5, 3.4, 4.9); c.set_source_rgba(1, 1, 1, .22); c.set_line_width(r * .14); c.stroke()
    else:
        k = out_back(clamp((up - .5) * 2), 2.4); c.scale(max(.3, k), max(.3, k)); face26(c, 0, 0, r * 1.08, i * 3 + 2, mood='shock' if i % 3 == 0 else 'happy', look=(0, -.4), lit=lit)
        if phone: rr(c, r * 1.02, -r * .7, r * .62, r * 1.05, r * .12); fill_stroke(c, '1A1626', lw * .8, ink); c.new_path(); c.arc(r * 1.22, -r * .48, r * .09, 0, 7); fillc(c, 'AEB6CE'); c.new_path(); c.arc(r * 1.36, r * .38, r * .22, 0, 7); fill_stroke(c, q(SKINS43[i % 6]), lw * .7, ink)
    c.restore()
SKINS43 = ('F4C9A4', 'E0A67E', 'B87A52', '8A5638', '5E3A28', 'FBDCC2')
CROWD43 = [(random.Random(i).uniform(-1, 1), i) for i in range(30)]
def above43(c, t, up=lambda i: 0.0, lit=1.0, birds=None, dog=0.0):
    """The same street in the first sun, from the roof: hair and hats, until they look up. up(i): 0 to 1."""
    ink = mink(lit); c.rectangle(-300, -300, W + 600, H + 600); fillc(c, 'E8D8D8'); c.rectangle(300, -300, 480, H + 600); fillc(c, '7A7090'); [(c.rectangle(526, -260 + 170 * i, 28, 92), fillc(c, 'F6DE8A')) for i in range(14)]
    for x in (300, 780): line(c, [(x, -300), (x, H + 300)], 16, ink); line(c, [(x, -300), (x, H + 300)], 7, rgb('B8A8B8'))
    [(c.rectangle(322 + 63 * i, 820, 40, 230), fillc(c, 'F6F0F0')) for i in range(7)]; R = random.Random(6)
    for i in range(24): sx = -1 if i % 2 else 1; x = 540 + sx * R.uniform(268, 300); y = R.uniform(-200, 2100); oval(c, x, y, R.uniform(18, 40), R.uniform(50, 130)); fillc(c, 'FFFFFF', .9)
    for x, y, col, f in ((420, 380, 'F2C230', 1), (655, 1520, 'F2C230', -1), (425, 1620, 'C8463E', 1), (660, 180, '5AA0D8', -1)):
        yy = y; rr(c, x - 78, yy - 150, 156, 300, 46); fill_stroke(c, mt(col, lit), 9, ink); rr(c, x - 60, yy - f * 60 - 34, 120, 68, 16); fill_stroke(c, '2A3454', 7, ink); rr(c, x - 58, yy + f * 96 - 22, 116, 44, 12); fill_stroke(c, '2A3454', 7, ink)
        if col == 'F2C230': rr(c, x - 34, yy - 4, 68, 30, 6); fill_stroke(c, 'FFF3C9', 6, ink); text(c, 'TAXI', x, yy + 21, 24, INK)
    P = [(150, 330), (90, 560), (215, 700), (120, 900), (225, 1060), (80, 1180), (190, 1480), (100, 1660), (240, 1780), (930, 280), (1010, 470), (870, 620), (985, 800), (865, 960), (1000, 1110), (900, 1470), (1010, 1620), (880, 1780), (400, 900), (520, 980), (640, 880), (590, 1090), (250, 480), (855, 1290 - 90)]
    for i, (x, y) in enumerate(P):
        k = up(i); w = 0 if k > .3 else 1; yy = y + (26 * math.sin(t * .8 + i) if not k else 0); oval(c, x + 34, yy + 44, 66, 34, .7); fillc(c, (.25, .12, .30), .28); topman43(c, x, yy, 47, i, t * w, k, lit, (0 if i % 2 else math.pi) + (.0 if i < 18 else 1.57), phone=i % 4 == 1, wave=i % 5 == 2)
    if birds is not None:
        c.push_group()
        for x, y, z, ph in birds:
            a = .5 + .5 * math.sin(ph); oval(c, x, y + z * .04, z * .13, z * .34); fillc(c, '2A1838'); poly(c, [(x - z * .12, y + z * .56), (x, y + z * .22), (x + z * .12, y + z * .56)]); fillc(c, '2A1838')
            for m in (-1, 1): path(c, ('M', x, y - z * .16), ('C', x + m * z * .30, y - z * (.30 - .1 * a), x + m * z * (.40 + .30 * a), y - z * .20, x + m * z * (.45 + .45 * a), y + z * (.16 - .1 * a)), ('C', x + m * z * (.34 + .3 * a), y + z * .02, x + m * z * .24, y + z * .10, x, y + z * .20), 'Z'); fillc(c, '2A1838')
        c.pop_group_to_source(); c.paint_with_alpha(.34)

# ---------------- Sal ----------------
SAL = dict(skin='EDB890', cap='6E7F62', coat='8E3A4A', scarf='F2B23E', pants='4A4460')
def salhead43(c, x, y, r, t=0.0, mood='calm', look=(0, 0), talk=0.0, blink=0.0, tilt=0.0, lit=1.0):
    """An old man with a flat cap, a big moustache and round glasses."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = r * .115; c.save(); c.translate(x, y); c.rotate(tilt); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for m in (-1, 1): oval(c, m * r * 1.0, r * .10, r * .20, r * .28); fill_stroke(c, q(SAL['skin']), lw * .9, ink); path(c, ('M', m * r * .84, -r * .42), ('C', m * r * 1.22, -r * .44, m * r * 1.20, r * .02, m * r * .98, r * .02), ('C', m * r * .90, -r * .06, m * r * .86, -r * .2, m * r * .84, -r * .42), 'Z'); fill_stroke(c, q('F4F4FA'), lw * .7, ink)
    oval(c, 0, 0, r * .98, r * 1.04); fill_stroke(c, q(SAL['skin']), lw, ink); lx, ly = look[0] * r * .13, look[1] * r * .10
    for m in (-1, 1): oval(c, m * r * .60 + lx * .6, r * .34 + ly * .5, r * .16, r * .10); fillc(c, q('E8806A'), .55)
    for m in (-1, 1):
        ex, ey = m * r * .37 + lx, -r * .06 + ly
        if blink > .5 or mood == 'happy': c.new_path(); c.arc(ex, ey + r * .05, r * .13, math.pi * 1.1, math.pi * 1.9); c.set_source_rgb(*ink); c.set_line_width(lw * .85); c.stroke()
        else: oval(c, ex + lx * .3, ey + ly * .2, r * .085, r * (.13 if mood != 'shock' else .16)); fillc(c, ink)
        c.new_path(); c.arc(ex, ey, r * .29, 0, 7); c.set_source_rgba(1, 1, 1, .20); c.fill_preserve(); c.set_source_rgb(*mix(ink, q('C98A3A'), .55)); c.set_line_width(lw * .62); c.stroke(); bi, bo = {'sad': (.54, .36), 'shock': (.58, .54), 'pain': (.36, .48), 'happy': (.50, .44)}.get(mood, (.42, .40)); [line(c, [(ex - m * r * .22, ey - r * bi), (ex + m * r * .20, ey - r * bo)], w_, q_) for w_, q_ in ((r * .19, ink), (r * .11, q('F4F4FA')))]
    line(c, [(-r * .10 + lx, -r * .08 + ly), (r * .10 + lx, -r * .08 + ly)], lw * .5, mix(ink, q('C98A3A'), .55))
    if talk > .02 or mood in ('shock', 'happy'): oval(c, lx * 1.1, r * .70 + ly * .6, r * .20, r * (.08 + .16 * max(talk, .35 if mood == 'happy' else 0))); fill_stroke(c, q('7A2038'), lw * .7, ink)
    path(c, ('M', lx * 1.2, r * .34 + ly * .8), ('C', lx + r * .22, r * .22 + ly, lx + r * .56, r * .36 + ly, lx + r * .66, r * .62 + ly), ('C', lx + r * .44, r * .72 + ly - r * .05 * talk, lx + r * .16, r * .70 + ly - r * .05 * talk, lx, r * .56 + ly - r * .03 * talk), ('C', lx - r * .16, r * .70 + ly - r * .05 * talk, lx - r * .44, r * .72 + ly - r * .05 * talk, lx - r * .66, r * .62 + ly), ('C', lx - r * .56, r * .36 + ly, lx - r * .22, r * .22 + ly, lx * 1.2, r * .34 + ly * .8), 'Z'); fill_stroke(c, q('F4F4FA'), lw * .8, ink)
    oval(c, lx * 1.4, r * .24 + ly * 1.1, r * .20, r * .16); fill_stroke(c, mix(q(SAL['skin']), q('E8705A'), .30), lw * .8, ink)
    path(c, ('M', -r * 1.06, -r * .44), ('C', -r * 1.16, -r * 1.02, -r * .60, -r * 1.34, r * .06, -r * 1.30), ('C', r * .70, -r * 1.26, r * 1.12, -r * .92, r * 1.10, -r * .50), ('C', r * .60, -r * .68, -r * .50, -r * .70, -r * 1.06, -r * .44), 'Z'); fill_stroke(c, q(SAL['cap']), lw, ink); c.save(); path(c, ('M', -r * 1.06, -r * .44), ('C', -r * 1.16, -r * 1.02, -r * .60, -r * 1.34, r * .06, -r * 1.30), ('C', r * .70, -r * 1.26, r * 1.12, -r * .92, r * 1.10, -r * .50), ('C', r * .60, -r * .68, -r * .50, -r * .70, -r * 1.06, -r * .44), 'Z'); c.clip(); [line(c, [(-r * 1.3 + r * .34 * i, -r * 1.5), (-r * 1.1 + r * .34 * i, -r * .3)], r * .035, mix(q(SAL['cap']), INK, .32), .8) for i in range(9)]; line(c, [(-r * 1.3, -r * .95), (r * 1.3, -r * .95)], r * .035, mix(q(SAL['cap']), INK, .32), .8); c.restore()
    path(c, ('M', -r * .72 + lx, -r * .56), ('C', -r * .4 + lx, -r * .40, r * .5 + lx, -r * .40, r * .84 + lx, -r * .58), ('C', r * .6 + lx, -r * .82, -r * .5 + lx, -r * .82, -r * .72 + lx, -r * .56), 'Z'); fill_stroke(c, mix(q(SAL['cap']), INK, .18), lw * .9, ink); c.new_path(); c.arc(0, -r * 1.30, r * .09, 0, 7); fill_stroke(c, q(SAL['cap']), lw * .7, ink); c.restore()
def salarm43(c, a, h, r, bend=1, lit=1.0, l=1.25, e=None):
    e = e or joint(*a, *h, r * l, r * l, bend); line(c, [a, e, h], r * .60, mink(lit)); line(c, [a, e, h], r * .40, mt(SAL['coat'], lit)); d = math.atan2(h[1] - e[1], h[0] - e[0]); c.save(); c.translate(*h); c.rotate(d); rr(c, -r * .22, -r * .26, r * .18, r * .52, r * .08); fill_stroke(c, mt('F6E7B8', lit), r * .08, mink(lit)); c.new_path(); c.arc(r * .16, 0, r * .25, 0, 7); fill_stroke(c, mt(SAL['skin'], lit), r * .10, mink(lit)); c.restore()
def salbust43(c, x, y, r, t=0.0, hands=((-1.2, 3.4), (1.2, 3.4)), bends=(1, -1), lit=1.0, front=(True, True), l=1.25, **face):
    """Waist up. hands: from the middle of his head, in r."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = r * .115; A = ((x - r * .86, y + r * 1.80), (x + r * .86, y + r * 1.80)); H_ = [(x + h[0] * r, y + h[1] * r) if h else None for h in hands]; [salarm43(c, A[i], H_[i], r, bends[i], lit, l) for i in (0, 1) if H_[i] and not front[i]]
    path(c, ('M', x - r * 1.26, y + r * 9), ('C', x - r * 1.34, y + r * 1.9, x - r * 1.06, y + r * 1.2, x, y + r * 1.04), ('C', x + r * 1.06, y + r * 1.2, x + r * 1.34, y + r * 1.9, x + r * 1.26, y + r * 9), 'Z'); fill_stroke(c, q(SAL['coat']), lw, ink); poly(c, [(x - r * .30, y + r * 1.0), (x, y + r * 2.3), (x + r * .30, y + r * 1.0)]); fill_stroke(c, q('F2EDE0'), lw * .7, ink); line(c, [(x, y + r * 2.3), (x, y + r * 9)], lw * .7, ink); [(c.new_path(), c.arc(x + r * .16, y + r * (2.7 + .62 * i), r * .08, 0, 7), fill_stroke(c, q('F2C14E'), lw * .5, ink)) for i in range(4)]
    rr(c, x - r * .74, y + r * .84, r * 1.48, r * .44, r * .2); fill_stroke(c, q(SAL['scarf']), lw * .9, ink); salhead43(c, x, y, r, t, lit=lit, **face); [salarm43(c, A[i], H_[i], r, bends[i], lit, l) for i in (0, 1) if H_[i] and front[i]]
def salsit43(c, x, y, s, t=0.0, lit=1.0, face=1, hands=((-.20, .30), (.30, .20)), bad=(.52, .20), good=(.34, .30), sore=1.0, tilt=0.0, lean=0.0, cast=0.0, **f):
    """He sits. x, y: where he sits; s: his height when he stands. bad, good: his feet, in s, from there."""
    ink = mink(lit); q = lambda v: mt(v, lit); r = s * .130; c.save(); c.translate(x, y); c.scale(face, 1); hip = (0, -s * .05); sh = (s * .02 + s * .28 * math.sin(lean), -s * .33); hd = (sh[0] + s * .03, sh[1] - r * 1.16); w = s * .062
    def leg(ft, col, k_=-1, bandage=0): k = joint(*hip, *(ft[0] * s, ft[1] * s), s * .24, s * .24, k_); line(c, [hip, k, (ft[0] * s, ft[1] * s)], w * 1.9, ink); line(c, [hip, k, (ft[0] * s, ft[1] * s)], w * 1.15, q(col)); fx, fy = ft[0] * s, ft[1] * s; rr(c, fx - s * .035, fy - s * .030, s * .13, s * .062, s * .026); fill_stroke(c, q('2A2436'), w * .4, ink)
    leg(good, SAL['pants']); h = [(sh[0] + a * s, sh[1] + b * s) for a, b in hands]
    def arm(p, b): a = (sh[0], sh[1] + s * .05); e = joint(*a, *p, s * .165, s * .165, b); line(c, [a, e, p], w * 1.75, ink); line(c, [a, e, p], w * 1.0, q(SAL['coat'])); c.new_path(); c.arc(*p, w * .72, 0, 7); fill_stroke(c, q(SAL['skin']), w * .4, ink)
    arm(h[0], 1); line(c, [hip, (sh[0], sh[1] + s * .06)], s * .235, ink); line(c, [hip, (sh[0], sh[1] + s * .06)], s * .185, q(SAL['coat'])); leg(bad, SAL['pants'], -1)
    if sore: fx, fy = bad[0] * s + s * .01, bad[1] * s - s * .04; g = .6 + .4 * math.sin(t * 6); glow(c, fx, fy, s * .16 * (1 + .1 * g), rgb('FF4A3C'), .65 * sore); [line(c, [(fx + s * .075 * math.cos(b), fy + s * .075 * math.sin(b)), (fx + s * (.10 + .02 * g) * math.cos(b), fy + s * (.10 + .02 * g) * math.sin(b))], s * .016, rgb('FF6A5A')) for b in (-2.6, -2.0, -1.4, -.8)]
    rr(c, hd[0] - r * .72, hd[1] + r * .74, r * 1.44, r * .42, r * .2); fill_stroke(c, q(SAL['scarf']), r * .10, ink); salhead43(c, hd[0], hd[1], r, t, tilt=tilt, lit=lit, **f); arm(h[1], -1); c.restore(); return dict(head=(x + face * hd[0], y + hd[1]), r=r, hands=[(x + face * a, y + b) for a, b in h])
def cane43(c, x0, y0, x1, y1, s, lit=1.0):
    """A walking stick, handle at x0, y0."""
    a = math.atan2(y1 - y0, x1 - x0); P = [(x1, y1), (x0, y0), (x0 - s * .10 * math.sin(a) * 0 + s * .14 * math.cos(a + 1.5708), y0 + s * .14 * math.sin(a + 1.5708))]; line(c, P, s * .10, mink(lit)); line(c, P, s * .050, mt('C98A4E', lit))

# ---------------- the stairs behind the door ----------------
def cut43(c, t, tod='pre', him=None, sal=None, knock=0.0, FL=1080, fallen=1.0, sleeper=True, snow=0.0):
    """The house cut open right at the door: he on the left in the cold, Sal on the right under a bulb. him(c), sal(c): who stands there."""
    P = P43(tod); lit = P['lit']; ink = INK; city43(c, t, tod, 1010); c.rectangle(-300, FL, 830, 60); fill_stroke(c, P['snow'][0], 8, ink); snowfall43(c, t, 40, -60, lit) if snow else None
    c.rectangle(560, 470, 900, FL + 700 - 470); lgrad(c, 0, 470, 0, FL + 300, ((0, 'C98A5A'), (.5, 'E8B06A'), (1, '8A5A4E'))); c.fill(); c.rectangle(560, FL - 240, 900, 1000); fillc(c, '7E9A7A', .85); line(c, [(560, FL - 240), (1400, FL - 240)], 12, mix(rgb('7E9A7A'), INK, .4)); glow(c, 800, 600, 620, rgb('FFE0A0'), .62); bulb43(c, 800, 500, 60, t, 1, .05)
    ST = [(760 + 100 * i, FL + 58 * i) for i in range(6)]; c.new_path(); c.move_to(520, FL); c.line_to(760, FL)
    for x, y in ST: c.line_to(x, y + 58); c.line_to(x + 100, y + 58)
    c.line_to(1500, H + 200); c.line_to(520, H + 200); c.close_path(); fill_stroke(c, '6A5A7E', 9, ink); [line(c, [(x - (240 if i == 0 else 100) + 6, y + 9), (x + 8, y + 9)], 9, rgb('A898C0')) for i, (x, y) in enumerate(ST)]
    line(c, [(640, FL - 210), (770, FL - 210), (1300, FL - 210 + 307)], 26, ink); line(c, [(640, FL - 210), (770, FL - 210), (1300, FL - 210 + 307)], 14, rgb('C98A4E')); [line(c, [(x, y0), (x, y1)], 10, ink) for x, y0, y1 in ((650, FL - 206, FL), (860, FL - 158, FL + 58), (1060, FL - 42, FL + 174))]
    c.rectangle(-300, FL + 58, 820, 60); fill_stroke(c, mt('5A5078', lit), 9, ink); [line(c, [(-300 + 46 * i, FL + 118), (-270 + 46 * i, FL + 58)], 5, ink, .6) for i in range(19)]
    if sleeper:      # right under his feet somebody sleeps with earplugs
        c.rectangle(-300, FL + 118, 830, 1100); fillc(c, '5A4A70'); c.rectangle(-300, FL + 118, 760, 1100); fillc(c, '1E2350'); c.save(); c.rectangle(-300, FL + 118, 760, 1100); c.clip(); c.rectangle(60, FL + 180, 150, 130); fill_stroke(c, mix(rgb(P['sky'][2]), INK, .1), 9, ink); rr(c, -60, FL + 420, 470, 130, 26); fill_stroke(c, '4A5AA0', 9, ink); rr(c, -40, FL + 372, 150, 80, 26); fill_stroke(c, 'DCE4FA', 8, ink); face26(c, 60, FL + 396, 46, 21, blink=1, lit=.75, look=(.4, 0)); [soundword(c, 'z', 130 + 26 * i, FL + 350 - 16 * i, 66, rgb('C4CEFF'), (t * .7 + i * .5) % 1.5, 1.4, 24, -50) for i in range(2)]; c.restore(); line(c, [(460, FL + 118), (460, H + 200)], 18, ink)
    c.rectangle(520, 470, 44, FL - 470); fill_stroke(c, mix(rgb(P['brick']), rgb('B8685A'), .4), 9, ink); [line(c, [(520, 470 + 34 * i), (564, 470 + 34 * i)], 4, ink, .6) for i in range(int((FL - 470) / 34))]; c.rectangle(500, 430, 1000, 46); fill_stroke(c, mt('5A6080', lit), 9, ink); path(c, ('M', 484, 434), ('C', 520, 372, 700, 392, 900, 384), ('C', 1100, 376, 1200, 380, 1500, 384), ('L', 1500, 434), 'Z'); fill_stroke(c, P['snow'][0], 8, ink)
    k = knock * 5 * math.sin(t * 90); c.rectangle(514 + k, FL - 470, 54, 470); fill_stroke(c, 'D23A44', 9, ink); c.rectangle(514 + k, FL - 440, 14, 410); fillc(c, (1, 1, 1), .14); rr(c, 566 + k, FL - 236, 40, 16, 6); fill_stroke(c, 'AEB6CE', 6, ink)
    (sal(c) if sal else None); (him(c) if him else None); return ST
def stairs43(c, t, sal=None, beam=0.0, floor='11', flick=0.0, y0=640):
    """The last flight, from its foot: up to the red door, with nobody but him on it."""
    c.rectangle(-300, -300, W + 600, H + 600); lgrad(c, 0, 0, 0, H, ((0, '6A4A5E'), (.4, 'B87A5A'), (1, '4A3A58'))); c.fill(); poly(c, [(-300, -300), (360, 240), (360, y0), (-300, 1500)]); fillc(c, '7E9A7A'); poly(c, [(1380, -300), (720, 240), (720, y0), (1380, 1500)]); fillc(c, '6E8A6E'); c.rectangle(360, 240, 360, y0 - 240); fillc(c, 'C98A5A'); [line(c, P_, 9, INK) for P_ in ([(360, 240), (360, y0)], [(720, 240), (720, y0)], [(-300, -300), (360, 240)], [(1380, -300), (720, 240)])]; door43(c, 450, y0, 180, 330, 0, 1.0, sign=False); glow(c, 540, 300, 420, rgb('FFE0A0'), .5)
    n = 11
    for i in range(n): a, b = i / n, (i + 1) / n; f = lambda v: (lerp(360, -230, v ** 1.25), lerp(720, 1310, v ** 1.25), lerp(y0, 1980, v ** 1.35)); x0, x1, y_ = f(a); X0, X1, Y_ = f(b); m = lerp(y_, Y_, .42); poly(c, [(x0, y_), (x1, y_), (lerp(x1, X1, .42), m), (lerp(x0, X0, .42), m)]); fill_stroke(c, 'B0A0CC', 7, INK); poly(c, [(lerp(x0, X0, .42), m), (lerp(x1, X1, .42), m), (X1, Y_), (X0, Y_)]); fill_stroke(c, '6A5A84', 7, INK)
    [line(c, [(x0, y0 - 130), (x1, 1220)], w, q) for x0, x1 in ((372, -210), (708, 1290)) for w, q in ((40, INK), (24, rgb('C98A4E')))]
    if sal: sal(c)
    if beam: c.save(); c.set_operator(cairo.OPERATOR_OVER); g = cairo.RadialGradient(540, 900, 90, 540, 900, 760); g.add_color_stop_rgba(0, .04, .02, .10, 0); g.add_color_stop_rgba(.42, .04, .02, .10, 0); g.add_color_stop_rgba(.62, .04, .02, .10, .72 * beam); g.add_color_stop_rgba(1, .04, .02, .10, .86 * beam); c.set_source(g); c.rectangle(-300, -300, W + 600, H + 600); c.fill(); c.restore()
def tower43(c, t, tod='pre', ring=1.0, sal=True, lift=None, him=True, lit_=1.0):
    """The whole house cut open: eleven floors, everybody in the elevator, and one flight of stairs at the top."""
    P = P43(tod); ink = INK; city43(c, t, tod, 1010); X0, X1, G, FH, S0, S1 = 90, 990, 1250, 68, 486, 594; top = G - 11 * FH; c.rectangle(-300, G, W + 600, 900); lgrad(c, 0, G, 0, G + 300, ((0, P['snow'][0]), (1, P['snow'][1]))); c.fill(); line(c, [(-300, G), (W + 300, G)], 8, ink); [tower_(c, x, G - 4, w, h, P[k], P, 60 + x, (30, 40), .4) for x, w, h, k in ((-220, 190, 420, 'mid'), (-60, 170, 300, 'near'), (980, 150, 340, 'near'), (1100, 200, 450, 'mid'))]; c.rectangle(X0 - 16, top - 14, X1 - X0 + 32, G - top + 14); fill_stroke(c, 'A85A54', 10, ink)
    for f in range(11):
        y = G - f * FH
        for i, (a, b) in enumerate(((X0, 220), (220, 352), (352, S0), (S1, 728), (728, 860), (860, X1))):
            n = (f * 5 + i * 7) % 24; c.save(); c.rectangle(a + 4, y - FH + 5, b - a - 8, FH - 9); c.clip(); c.translate((a + b) / 2, y - 4); c.scale(1.15, 1); life43(c, (b - a) * .92, FH - 9, LIFE43[n], t, n * 3 + f + 40); c.restore(); c.rectangle(a + 4, y - FH + 5, b - a - 8, FH - 9); c.set_source_rgb(*ink); c.set_line_width(6); c.stroke()
    c.rectangle(S0, top, S1 - S0, G - top); fill_stroke(c, '2A2648', 8, ink); lf = lift if lift is not None else .5 - .5 * math.cos(t * 1.5); ly = lerp(G, top + FH, lf); line(c, [(540, top), (540, ly - FH)], 5, rgb('8A84B8')); c.rectangle(S0 + 8, ly - FH + 4, S1 - S0 - 16, FH - 8); fill_stroke(c, 'FFD98A', 7, ink); [face26(c, 516 + 24 * i, ly - 26 - 6 * (i % 2), 13, 31 + i, mood='calm', look=(0, -.4)) for i in range(3)]; [text(c, str(f + 1), S0 - 0 + 54, G - f * FH - 22, 26, rgb('6A64A0')) for f in range(11) if abs(G - f * FH - ly) > 50]
    # the last flight
    c.rectangle(S1 - 4, top - 150, 190, 150); fill_stroke(c, 'E8B06A', 9, ink); c.new_path(); c.move_to(S1 + 4, top); [(c.line_to(S1 + 4 + 34 * i, top - 24 * (i + 1)), c.line_to(S1 + 38 + 34 * i, top - 24 * (i + 1))) for i in range(3)]; c.line_to(S1 + 182, top - 72); c.line_to(S1 + 182, top); c.close_path(); fill_stroke(c, '6A5A84', 6, ink); c.rectangle(S1 + 172, top - 142, 18, 76); fill_stroke(c, 'D23A44', 6, ink); path(c, ('M', S1 - 16, top - 150), ('C', S1 + 20, top - 186, S1 + 160, top - 186, S1 + 200, top - 150), 'Z'); fill_stroke(c, P['snow'][0], 7, ink); c.new_path(); c.move_to(X0 - 20, top - 10); c.curve_to(200, top - 34, 400, top - 26, S1 - 6, top - 14); c.line_to(S1 - 6, top - 6); c.line_to(X0 - 20, top - 6); c.close_path(); fill_stroke(c, P['snow'][0], 6, ink)
    c.rectangle(S1 + 188, top - 78, X1 + 14 - S1 - 188, 14); fill_stroke(c, P['snow'][0], 6, ink); c.rectangle(S1 + 188, top - 66, X1 + 14 - S1 - 188, 66); fill_stroke(c, 'A85A54', 6, ink); coop43(c, 868, top - 78, 112, P, t, 1, sign=False)
    if sal: salsit43(c, S1 + 74, top - 48, 110, t, 1, 1, bad=(.40, .12), good=(.28, .24), mood='sad', look=(1, -.3))
    if him: him43(c, S1 + 220, top - 78, 92, t, facing=-1, mood='scared', look=(-1, 0), hands=((-.20, .02), (-.18, .10)))
    if ring: a = (t * 1.4) % 1; [(c.new_path(), c.arc(S1 + 78, top - 86, 74 + 60 * ((a + k * .5) % 1), 0, 7), c.set_source_rgba(1, .30, .25, (1 - (a + k * .5) % 1) * ring), c.set_line_width(9), c.stroke()) for k in (0, 1)]
    return top

# ---------------- they all look at the door ----------------
def thermo43(c, x, y, r, f=11, t=0.0, lit=1.0, wob=0.0):
    """A round thermometer on the wall."""
    ink = mink(lit); c.new_path(); c.arc(x, y, r, 0, 7); fill_stroke(c, mt('F6F2E4', lit), r * .14, ink); [line(c, [(x + r * .74 * math.cos(a), y + r * .74 * math.sin(a)), (x + r * .86 * math.cos(a), y + r * .86 * math.sin(a))], r * .05, ink) for a in [math.pi * (.75 + .15 * i) for i in range(11)]]; a = math.pi * (.75 + 1.5 * clamp((f + 20) / 140)) + .05 * math.sin(t * 31) * wob; line(c, [(x, y), (x + r * .60 * math.cos(a), y + r * .60 * math.sin(a))], r * .10, rgb('E0303C')); c.new_path(); c.arc(x, y, r * .11, 0, 7); fillc(c, ink); text(c, f'{f}\u00b0F', x, y + r * .62, r * .40, mt('2E6FD0', lit))
def himback43(c, x, y, r, t=0.0, tilt=0.0, bird=True, lit=1.0, shiver=0.0, hands=None):
    """Our hero from behind, waist up, with one of them on his cap."""
    x += shiver * r * .02 * math.sin(t * 58); lw = r * .115; path(c, ('M', x - r * 1.18, y + r * 9), ('C', x - r * 1.22, y + r * 1.9, x - r * 1.02, y + r * 1.16, x, y + r * 1.02), ('C', x + r * 1.02, y + r * 1.16, x + r * 1.22, y + r * 1.9, x + r * 1.18, y + r * 9), 'Z'); fill_stroke(c, TEAL, lw); line(c, [(x - r * .9, y + r * 2.2), (x + r * .9, y + r * 2.2)], r * .06, mix(TEAL, INK, .4)); rr(c, x - r * .62, y + r * .86, r * 1.24, r * .42, r * .2); fill_stroke(c, mix(TEAL, INK, .22), lw * .9); head(c, x, y, r, face=False, tilt=tilt)
    if bird: back43pig(c, x + r * .05, y - r * .98, r * 1.05, 'white', lit, 1, t)
def watch43(c, t, tod='pre', tod2=None, k=0.0, open_=0.0, who=None, him=True, turn=lambda i: 1.0, inside='FFC861', lamp=1.0, sun=None, snow=0.0, hop=0.0, dx=0.0):
    """From the pigeons' house over their heads: the red door, on the other side of the roof."""
    def world(td):
        P = P43(td); roofbase43(c, t, td, 960, 0, sun if td == 'sun' else None, True, 1050); bulkhead43(c, 420 + dx, 1100, 460, 700, P, t, open_, lamp, who, inside=inside); thermo43(c, 474 + dx, 620, 40, 11 if td != 'sun' else 14, t, P['lit'])
    world(tod)
    if tod2 and k > .01: c.push_group(); world(tod2); c.pop_group_to_source(); c.paint_with_alpha(k)
    lit = P43(tod)['lit'] if not tod2 else lerp(P43(tod)['lit'], P43(tod2)['lit'], k); snowfall43(c, t, 40, -40, lit) if snow else None
    [line(c, [(i * 62 - 1500, -100), (i * 62, 1400)], 3, INK, .34) for i in range(46)]; [line(c, [(i * 62, -100), (i * 62 - 1500, 1400)], 3, INK, .34) for i in range(46)]; c.rectangle(-300, 1235, W + 600, 900); fill_stroke(c, mt('6E4A40', lit * .8), 9, INK); c.rectangle(-300, 1215, W + 600, 44); fill_stroke(c, mt('9A6A50', lit * .9), 9, INK); [(c.rectangle(x, -200, w, 1440), fill_stroke(c, mt('9A6A50', lit * .85), 9, INK)) for x, w in ((-160, 190), (W - 30, 200))]; c.rectangle(-300, -200, W + 600, 560); fill_stroke(c, mt('7A5244', lit * .8), 9, INK); [line(c, [(x, -200), (x, 356)], 5, INK, .5) for x in range(60, 1080, 120)]
    xs = (70, 420, 560, 700, 850, 1000)
    if him: himback43(c, 240, 1078, 104, t, .10, lit=lit)
    else: xs = (70, 215, 360, 500, 640, 780, 920, 1050)
    for i, x in enumerate(xs): back43pig(c, x, 1452 + 16 * (i % 2) - 60 * abs(math.sin(t * 9 + i)) * hop, 330, KINDS43[(i * 4 + 1) % 11], lit * .96, turn(i), t, i, rim=(1, .80, .45, .75) if lit > .8 else None)
# ---------------- up in the air ----------------
def flock43(c, t, u, fn, n=41, lit=1.0, s=120, feet=False):
    """All of them in the air. fn(i, u): x, y, size and which way (1 or -1) of number i, or None."""
    for i in range(n):
        p = fn(i, u)
        if p: fly43(c, p[0], p[1], s * p[2], t * 21 + i * 1.9, KINDS43[(i * 7) % 11], lit, p[3], p[4] if len(p) > 4 else 0, feet)
def ribbon43(c, x, y, L_, t, s=30, a=0.0, amp=.28, lit=1.0, n=26):
    """A long red ribbon in the wind, held at x, y. a: which way it blows; it turns, so that one sees it wide and narrow."""
    ca, sa = math.cos(a), math.sin(a); P = [(v * L_, L_ * amp * (.25 + .75 * v) * math.sin(6.5 * v - t * 9) * .42, s * (.30 + .70 * abs(math.cos(4.6 * v - t * 5.2))), math.cos(4.6 * v - t * 5.2) > 0) for v in [i / n for i in range(n + 1)]]; P[0] = (0, 0, s * .4, P[0][3]); T_ = lambda px, py: (x + px * ca - py * sa, y + px * sa + py * ca); up = [T_(px, py - w / 2) for px, py, w, _ in P]; dn = [T_(px, py + w / 2) for px, py, w, _ in P]
    c.set_line_join(cairo.LINE_JOIN_ROUND); poly(c, up + dn[::-1]); c.set_source_rgb(*INK); c.set_line_width(max(7, s * .42)); c.stroke(); [(poly(c, [up[i], up[i + 1], dn[i + 1], dn[i]]), c.set_source_rgb(*(mt(RIB, lit) if P[i][3] else mix(mt(RIB, lit), INK, .30))), c.fill_preserve(), c.set_line_width(1.5), c.stroke()) for i in range(n)]; return T_(*P[-1][:2])
# ---------------- afterwards ----------------
def key43(c, x, y, s, rot=0.0, lit=1.0, tag=True, t=0.0, ribbon=1.0):
    """The key of the roof, hanging from x, y. s: its length."""
    ink = mink(lit); q = mt('F2C14E', lit); lw = s * .040; c.save(); c.translate(x, y); c.rotate(rot); c.new_path(); c.arc(0, s * .20, s * .165, 0, 7); c.set_source_rgb(*ink); c.set_line_width(s * .17); c.stroke(); c.new_path(); c.arc(0, s * .20, s * .165, 0, 7); c.set_source_rgb(*q); c.set_line_width(s * .09); c.stroke(); rr(c, -s * .050, s * .36, s * .10, s * .62, s * .03); fill_stroke(c, q, lw, ink); [(rr(c, s * .035, s * yy, s * w_, s * .085, s * .02), fill_stroke(c, q, lw, ink)) for yy, w_ in ((.72, .17), (.86, .22))]; rr(c, -s * .085, s * .40, s * .17, s * .07, s * .03); fill_stroke(c, q, lw, ink); line(c, [(-s * .015, s * .50), (-s * .015, s * .92)], s * .02, (1, 1, 1), .7); (bow(c, 0, s * .045, s * .44, t, .4, lit) if ribbon else None)
    if tag: c.save(); c.translate(-s * .10, s * .30); c.rotate(.5 + .06 * math.sin(t * 3)); poly(c, [(-s * .02, 0), (-s * .14, s * .10), (-s * .14, s * .42), (s * .12, s * .42), (s * .12, s * .10)]); fill_stroke(c, mt('F6F2E4', lit), lw, ink); c.save(); c.translate(-s * .01, s * .27); c.rotate(-math.pi / 2); text(c, 'ROOF', 0, s * .04, s * .115, INK); c.restore(); c.restore()
    c.restore()
def doodle43(c, x, y, s, col, rot=0.0, k=1.0):
    """A pigeon drawn with a marker."""
    if k <= .02: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); line(c, [(-s * .50, -s * .16), (-s * .16, -s * .34), (s * .10, -s * .36), (s * .16, -s * .62), (s * .34, -s * .64), (s * .40, -s * .50), (s * .54, -s * .46), (s * .40, -s * .42), (s * .32, -s * .16), (0, -s * .06), (-s * .28, -s * .08), (-s * .50, -s * .16)], s * .07, cq43(col)); line(c, [(-s * .10, -s * .26), (-s * .22, -s * .14), (s * .06, -s * .16)], s * .055, cq43(col)); c.new_path(); c.arc(s * .28, -s * .54, s * .035, 0, 7); fillc(c, col); [line(c, [(s * d, -s * .06), (s * d, s * .05)], s * .05, cq43(col)) for d in (-.02, .10)]; c.restore()
def cast43(c, x, y, s, t=0.0, n=41, k=99.0, toes=True, wig=0.0):
    """A leg in plaster that lies there, foot on the left, with n pigeons drawn on it. x, y: the middle of its lower edge; s: its length."""
    lw = s * .016; path(c, ('M', x - s * .46, y - s * .40), ('C', x - s * .52, y - s * .30, x - s * .52, y - s * .06, x - s * .44, y), ('L', x + s * .60, y), ('L', x + s * .60, y - s * .27), ('L', x - s * .16, y - s * .25), ('C', x - s * .24, y - s * .28, x - s * .30, y - s * .42, x - s * .46, y - s * .40), 'Z')
    if toes: [(oval(c, x - s * (.475 - .008 * i), y - s * (.41 - .052 * i) - s * .02 * math.sin(t * 5 + i) * wig, s * (.038 - .003 * i), s * .034), fill_stroke(c, SAL['skin'], lw, INK)) for i in range(5)]
    P_ = lambda: path(c, ('M', x - s * .46, y - s * .42), ('C', x - s * .50, y - s * .30, x - s * .50, y - s * .06, x - s * .43, y), ('L', x + s * .60, y), ('L', x + s * .60, y - s * .27), ('L', x - s * .12, y - s * .25), ('C', x - s * .20, y - s * .28, x - s * .28, y - s * .44, x - s * .46, y - s * .42), 'Z'); P_(); fill_stroke(c, 'FBFAF6', lw, INK); c.save(); P_(); c.clip(); [line(c, [(x - s * .5 + s * .11 * i, y - s * .5), (x - s * .44 + s * .11 * i, y)], s * .006, rgb('CFCCE0'), .9) for i in range(11)]; c.rectangle(x - s, y - s * .05, s * 2, s * .06); fillc(c, 'D8D4EA', .8); c.restore(); R = random.Random(2); cols = ('E0463C', '3E6FD0', '2E9E6A', 'F08A2E', '8A4AB0'); i = 0
    for r_, m, x0 in ((0, 12, -.36), (1, 15, -.40), (2, 14, -.40)):
        for j in range(m):
            if i < n: doodle43(c, x + s * (x0 + .068 * j), y - s * (.20 - .068 * r_) + s * .012 * R.uniform(-1, 1), s * .062, cols[(i * 3) % 5], R.uniform(-.15, .15), out_back(clamp((k - .03 * i) / .2)) if k < 90 else 1); i += 1
def home43(c, t, lit=1.0, dx=0.0):
    """Sal's room, by day."""
    c.rectangle(-300, -300, W + 600, H + 600); fillc(c, 'E8A86A'); [(c.rectangle(-300 + 90 * i, -300, 34, 1500), fillc(c, 'F0BC82', .8)) for i in range(20)]; c.rectangle(-300, 1130, W + 600, 900); fill_stroke(c, '9A5A4A', 9, INK); [line(c, [(-300, 1130 + 90 * i), (W + 300, 1130 + 90 * i)], 5, INK, .35) for i in range(1, 9)]; c.save(); c.rectangle(90 + dx, 420, 330, 420); c.clip(); c.translate(90 + dx + 165 - 540, 640 - 900); city43(c, t, 'sun', 1010); snowfall43(c, t, 60, -20, 1, seed=3); c.restore(); c.rectangle(90 + dx, 420, 330, 420); c.set_source_rgb(*INK); c.set_line_width(34); c.stroke_preserve(); c.set_source_rgb(*rgb('F6F2E4')); c.set_line_width(18); c.stroke(); line(c, [(255 + dx, 420), (255 + dx, 840)], 20, INK); line(c, [(255 + dx, 420), (255 + dx, 840)], 10, rgb('F6F2E4')); oval(c, 540, 1400, 620, 150); fillc(c, 'C9443E', .55)
def photo43(c, x, y, w, k='blue', rot=0.0, t=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); rr(c, -w / 2, -w * .62, w, w * 1.24, 8); fill_stroke(c, '7A4A3A', 7); rr(c, -w * .38, -w * .50, w * .76, w, 4); fill_stroke(c, '9CD0E8', 5); c.save(); rr(c, -w * .38, -w * .50, w * .76, w, 4); c.clip(); pig43(c, 0, w * .56, w * .92, t, k); c.restore(); c.restore()
def calendar43(c, x, y, w, k=0.0, t=0.0):
    """Six weeks, crossed out one after the other. k: 0 to 6."""
    rr(c, x - w / 2, y, w, w * 1.22, 10); fill_stroke(c, 'FBFAF6', 8); rr(c, x - w / 2, y, w, w * .24, 10); fill_stroke(c, 'E0463C', 8); text(c, '6 WEEKS', x, y + w * .175, w * .15, PAPER)
    for r_ in range(6):
        yy = y + w * (.33 + .143 * r_); [(rr(c, x - w * .44 + w * .127 * i, yy - w * .045, w * .10, w * .10, 3), fillc(c, 'D8D4EA')) for i in range(7)]; q = clamp(k - r_)
        if q > 0: line(c, [(x - w * .45, yy + w * .02), (lerp(x - w * .45, x + w * .45, q), yy + w * .02 - w * .02 * q)], w * .035, rgb('E0463C'))
def armchair43(c, x, y, s, lit=1.0, col='3E7A8E'):
    """x, y: the floor under its middle; s: its width."""
    q = lambda v: mt(v, lit); rr(c, x - s * .40, y - s * 1.12, s * .80, s * 1.0, s * .16); fill_stroke(c, q(col), 9); [(c.new_path(), c.arc(x + s * dx, y - s * yy, s * .016, 0, 7), fillc(c, INK)) for dx in (-.2, 0, .2) for yy in (.95, .80)]; rr(c, x - s * .36, y - s * .46, s * .72, s * .30, s * .08); fill_stroke(c, mix(q(col), (1, 1, 1), .12), 9); [(rr(c, x + m * s * .40 - s * .13, y - s * .66, s * .26, s * .60, s * .12), fill_stroke(c, mix(q(col), INK, .10), 9)) for m in (-1, 1)]; [(c.rectangle(x + m * s * .36 - 12, y - s * .08, 24, s * .10), fill_stroke(c, '5A3A34', 7)) for m in (-1, 1)]
