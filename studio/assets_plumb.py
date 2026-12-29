"""Set pieces for Night 47 (a picture that will not hang straight). Everything in the house is drawn from a camera that is screwed to the house, so nobody sees that the house is tilting: only what hangs or lies loose shows it. `th` is how far the house has turned (radians, its right side lower), and whatever is plumb is drawn turned by -th (`Plumb`): the picture (`prud47`, a lady called PRUDENCE with an opinion), the lamp on its cord, the water in the fishbowl, a coat on its hook, and he himself. The living room (`room47`) in five kinds of light, the bedroom (`bed47`), a door that sticks (`corner47`, `door47`), a wall with a crack and a paint roller (`wall47`), nails and a hammer, a creek that has stopped (`creek47`), a little house from outside (`house47`), the hill with a street of them that creeps, cracks and comes down (`hill47`), the same hill cut open with the rain still in it (`wet47`), the one with the light from behind (`guest47`), a school gym (`gym47`)."""
import rig
from assets import *
from assets_moose import path, flip_x, mt, mink
from assets_ice import lgrad, soft, sun_, rays
from assets_ski import cross_, tick_
from assets_cave import soundword
from assets_sea import pill
from assets_poles import folk26, face26
from assets_roof import view
from assets_tide import fd, boot29, foot29
from assets_ash import darkarm39
from runstory import bow, heropack, RIB

def q47(v): return rgb(v) if isinstance(v, str) else v
def fs47(c, col, lw, ink=INK): rig.fill_stroke(c, q47(col), lw, q47(ink))
def st47(c, col, lw, a=1.0): c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(*q47(col), a); c.set_line_width(lw); c.stroke()
_c47 = {}
def once47(key, w, h, fn, alpha=True):
    if key not in _c47: s, c = surface(w, h, alpha); fn(c); _c47[key] = s
    return _c47[key]
def put47(c, s, x, y, k=1.0, a=1.0): c.save(); c.translate(x, y); c.scale(k, k); c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint() if a > .998 else c.paint_with_alpha(a); c.restore()
class Plumb:
    """with Plumb(c, x, y, th): what is drawn in here hangs straight down from (x, y), or stands straight up on it, whatever the house does."""
    def __init__(s, c, x, y, th): s.c, s.x, s.y, s.th = c, x, y, th
    def __enter__(s): s.c.save(); s.c.translate(s.x, s.y); s.c.rotate(-s.th); s.c.translate(-s.x, -s.y); return s.c
    def __exit__(s, *a): s.c.restore()
# ---------------- the picture ----------------
def nail47(c, x, y, s, lit=1.0, out=0.0, bent=0.0):
    """The head of a nail in the wall, or (out > 0) a whole one that has come out by that much."""
    ink = mink(lit)
    if out > .02: line(c, [(x, y), (x + s * .5 * out, y + s * 2.2 * out)], s * .50, ink); line(c, [(x, y), (x + s * .5 * out, y + s * 2.2 * out)], s * .22, mt('C9D0E0', lit))
    c.new_path(); c.arc(x, y, s * .5, 0, 7); fs47(c, mt('D9DFEC', lit), s * .20, ink); c.new_path(); c.arc(x - s * .12, y - s * .14, s * .13, 0, 7); fillc(c, (1, 1, 1), .9)
def prud47(c, x, y, s, t=0.0, lit=1.0, rot=0.0, look=(0, 0), brow=.35, mouth=-.35, lid=.18, open_=0.0, blink=0.0, nails=0, ribbon=0.0, wire=True, glow_=0.0, plate=True, blush=0.0, nailpop=None, sh=1.0, talk=0.0):
    """Great-aunt Prudence, in oil. x, y: the nail she hangs on; s: how wide the frame is; rot: how it hangs (0: in line with the wall). brow: 1 stern, -1 surprised; mouth: 1 pleased, -1 not. nails: how many corners are nailed down; ribbon: she hangs on a red ribbon now instead of the wire."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lw = .020; c.set_line_join(cairo.LINE_JOIN_ROUND)
    if sh > .02: rr(c, -.47, .30, .98, 1.30, .03); fillc(c, (0, 0, .04), .24 * sh)
    if ribbon > .02: [(line(c, [(0, 0), (k * .40, .29)], .046, ink), line(c, [(0, 0), (k * .40, .29)], .028, mt(RIB, clamp(lit + .15)))) for k in (-1, 1)]
    elif wire: line(c, [(-.40, .29), (0, 0), (.40, .29)], .012, ink)
    rr(c, -.50, .26, 1.0, 1.28, .035); fs47(c, q('D9A23C'), lw, ink); rr(c, -.475, .285, .95, 1.23, .03); c.set_source_rgba(1, .93, .62, .55 * lit); c.set_line_width(.014); c.stroke(); rr(c, -.43, .33, .86, 1.14, .02); fs47(c, q('A8742A'), lw * .8, ink); [(c.new_path(), c.arc(kx * .455, ky, .030, 0, 7), fs47(c, q('F2C65A'), lw * .5, ink)) for kx in (-1, 1) for ky in (.305, 1.495)]
    c.rectangle(-.385, .375, .77, 1.05); lgrad(c, 0, .375, 0, 1.425, ((0, q('3E6A5A')), (.6, q('2C4A44')), (1, q('1E3230')))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke(); c.save(); c.rectangle(-.385, .375, .77, 1.05); c.clip(); soft(c, -.06, .74, .42, .44, q('8FB89A'), .40)
    path(c, ('M', -.44, 1.5), ('C', -.42, 1.22, -.28, 1.14, -.10, 1.10), ('L', .10, 1.10), ('C', .28, 1.14, .42, 1.22, .44, 1.5), 'Z'); fs47(c, q('5A2E52'), lw, ink); path(c, ('M', -.13, 1.02), ('L', .13, 1.02), ('L', .16, 1.16), ('C', .05, 1.21, -.05, 1.21, -.16, 1.16), 'Z'); fs47(c, q('F6EEDC'), lw * .9, ink); [line(c, [(-.10 + .05 * i, 1.04), (-.12 + .06 * i, 1.16)], .008, ink, .5) for i in range(5)]; c.new_path(); c.arc(0, 1.155, .034, 0, 7); fs47(c, q('E8553A'), lw * .7, ink)
    [(c.new_path(), c.arc(k * .205, .80, .150, 0, 7), fs47(c, q('B8B4C6'), lw, ink)) for k in (-1, 1)]; c.new_path(); c.arc(0, .515, .098, 0, 7); fs47(c, q('B8B4C6'), lw, ink); [(c.new_path(), c.arc(0, .515, r, .4, 2.8), st47(c, ink, .010, .5)) for r in (.030, .062)]
    path(c, ('M', -.200, .80), ('C', -.225, .60, -.12, .575, 0, .575), ('C', .12, .575, .225, .60, .200, .80), ('C', .20, .96, .11, 1.055, 0, 1.055), ('C', -.11, 1.055, -.20, .96, -.200, .80), 'Z'); fs47(c, q('F0C8A4'), lw, ink); path(c, ('M', -.215, .77), ('C', -.22, .56, -.10, .545, 0, .56), ('C', .10, .545, .22, .56, .215, .77), ('C', .17, .68, .08, .635, 0, .665), ('C', -.08, .635, -.17, .68, -.215, .77), 'Z'); fs47(c, q('C9C5D6'), lw, ink)
    [(c.new_path(), c.arc(k * .212, .915, .022, 0, 7), fs47(c, q('FBF6EA'), lw * .55, ink)) for k in (-1, 1)]; [(oval(c, k * .125, .905, .042, .026), fillc(c, q('F08A7A'), .25 + .6 * blush)) for k in (-1, 1)]
    for k in (-1, 1):
        ex, ey = k * .088, .800
        if blink > .5: line(c, [(ex - .046, ey), (ex + .046, ey)], lw * .9, ink)
        else: wd = max(0, -brow) * .012; oval(c, ex, ey, .050 + wd * .5, .040 + wd); fs47(c, q('FFFFFF'), lw * .6, ink); c.save(); oval(c, ex, ey, .050, .040 + wd); c.clip(); c.new_path(); c.arc(ex + look[0] * .024, ey + look[1] * .016, .021, 0, 7); fillc(c, (.05, .05, .10)); c.rectangle(ex - .06, ey - .06, .12, .06 - .040 - wd + .08 * lid); fillc(c, q('E0AE88')); c.restore()
        line(c, [(ex - k * .055, ey - .064 + .026 * brow - .02 * max(0, -brow)), (ex + k * .060, ey - .072 - .014 * brow - .02 * max(0, -brow))], .017, q('8E889E')); line(c, [(ex - k * .055, ey - .064 + .026 * brow - .02 * max(0, -brow)), (ex + k * .060, ey - .072 - .014 * brow - .02 * max(0, -brow))], .007, ink, .8)
    [(c.new_path(), c.arc(k * .088, .800, .066, 0, 7), st47(c, q('F2C65A'), .011)) for k in (-1, 1)]; line(c, [(-.024, .795), (.024, .795)], .010, q('F2C65A')); path(c, ('M', .006, .83), ('C', .030, .87, .034, .895, -.004, .898)); st47(c, ink, .011)
    o = max(open_, talk)
    if o > .04: oval(c, 0, .965, .040 + .012 * o, .010 + .036 * o); fs47(c, q('7A2E3A'), lw * .6, ink)
    else: path(c, ('M', -.055, .962 - .020 * mouth), ('C', -.02, .962 + .022 * mouth, .02, .962 + .022 * mouth, .055, .962 - .020 * mouth)); st47(c, ink, .014)
    poly(c, [(-.385, .375), (-.14, .375), (-.385, .80)]); fillc(c, (1, 1, 1), .07); c.restore()
    if plate: rr(c, -.17, 1.468, .34, .066, .012); fs47(c, q('F2D27A'), lw * .6, ink); text(c, 'PRUDENCE', 0, 1.518, .052, mix(rgb('4A3018'), ink, .2))
    for i, (kx, ky) in enumerate(((-1, .305), (1, .305), (1, 1.495), (-1, 1.495))):
        if i < nails: p = 1.0 if nailpop is None else clamp(nailpop - i); nail47(c, kx * .455, ky, .062, lit, .55 * (1 - p))
    if glow_ > .02: c.rectangle(-.5, .26, 1.0, 1.28); fillc(c, 'FFE0A0', .16 * glow_)
    c.restore()
def onwall47(c, x, y, s, t, th, **k): prud47(c, x, y, s, t, rot=k.pop('rot', -th), **k); (nail47(c, x, y, s * .055, k.get('lit', 1.0)) if s > 60 else None)
# ---------------- things that hang, stand or swim ----------------
def lamp47(c, x, y0, L_, s, th, t, on=1.0, lit=1.0, col='E8674F'):
    """The lamp on its cord: it knows where down is."""
    ink = mink(lit)
    with Plumb(c, x, y0, th): y = y0 + L_; line(c, [(x, y0), (x, y)], s * .06, ink); (glow(c, x, y + s * .55, s * 4.2, rgb('FFD890'), .42 * on), poly(c, [(x - s * .55, y + s * .5), (x + s * .55, y + s * .5), (x + s * 2.4, y + s * 5.2), (x - s * 2.4, y + s * 5.2)]), lgrad(c, 0, y + s * .4, 0, y + s * 5.2, ((0, 'FFE6A8', .34 * on), (1, 'FFE6A8', 0))), c.fill()) if on > .02 else None; oval(c, x, y + s * .52, s * .60, s * .15); fs47(c, mix(mt('6A4A3A', lit), rgb('FFF2C8'), on), s * .06, ink); path(c, ('M', x - s * .62, y + s * .50), ('C', x - s * .56, y - s * .10, x - s * .16, y - s * .06, x - s * .14, y - s * .02), ('L', x + s * .14, y - s * .02), ('C', x + s * .16, y - s * .06, x + s * .56, y - s * .10, x + s * .62, y + s * .50), ('C', x + s * .3, y + s * .38, x - s * .3, y + s * .38, x - s * .62, y + s * .50), 'Z'); fs47(c, mt(col, lit), s * .075, ink)
def fish47(c, x, y, s, t, th, lit=1.0, look=1, wide=0.0, still=0.0):
    """A goldfish in a bowl. The bowl stands on the furniture, the water does not care. x, y: the middle of its foot; s: how wide it is."""
    ink = mink(lit); q = lambda v: mt(v, lit); r = s * .50; cx, cy = x, y - r * .88; shp = lambda: path(c, ('M', cx - r * .58, cy - r * .80), ('C', cx - r * 1.24, cy - r * .30, cx - r * 1.16, cy + r * .70, cx - r * .52, cy + r * .88), ('L', cx + r * .52, cy + r * .88), ('C', cx + r * 1.16, cy + r * .70, cx + r * 1.24, cy - r * .30, cx + r * .58, cy - r * .80), 'Z')
    shp(); c.set_source_rgba(.80, .94, 1, .22 * lit + .06); c.fill(); c.save(); shp(); c.clip(); sl = .02 * math.sin(t * 2.6) * (1 - still); c.translate(cx, cy - r * .22); c.rotate(-th + sl); c.rectangle(-r * 2, 0, r * 4, r * 3); c.set_source_rgba(*q('5EC4E8'), .80); c.fill(); line(c, [(-r * 2, 0), (r * 2, 0)], s * .034, q('DDF6FF')); c.restore()
    c.save(); shp(); c.clip(); [(c.new_path(), c.arc(cx + r * dx, cy + r * dy, r * .10, 0, 7), fs47(c, q(col), s * .014, ink)) for dx, dy, col in ((-.4, .82, 'F2A6B8'), (-.2, .86, 'F6E0A0'), (.05, .84, 'A8D8B0'), (.28, .86, 'F2A6B8'), (.46, .80, 'F6E0A0'))]; fx, fy = cx + r * .22 * math.sin(t * .9), cy + r * .34 + r * .06 * math.sin(t * 2.1); c.translate(fx, fy); c.rotate(-th); c.scale(r * look, r); w = .10 * math.sin(t * 9); path(c, ('M', -.26, 0), ('C', -.40, -.20 + w, -.54, -.22 + w, -.56, -.14 + w), ('C', -.50, 0 + w, -.50, .04 + w, -.56, .18 + w), ('C', -.48, .22 + w, -.36, .14, -.26, 0), 'Z'); fs47(c, q('F07A2E'), .045, ink); path(c, ('M', -.30, 0), ('C', -.16, -.26, .20, -.26, .36, .0), ('C', .20, .24, -.16, .24, -.30, 0), 'Z'); fs47(c, q('FF9A3C'), .050, ink); c.new_path(); c.arc(.17, -.05, .075 + .03 * wide, 0, 7); fs47(c, q('FFFFFF'), .026, ink); c.new_path(); c.arc(.19, -.05, .034, 0, 7); fillc(c, ink); c.restore()
    shp(); st47(c, ink, s * .040); shp(); st47(c, q('E8F8FF'), s * .012, .8); oval(c, cx, cy - r * .80, r * .60, r * .10); st47(c, ink, s * .034); path(c, ('M', cx - r * .78, cy - r * .20), ('C', cx - r * .86, cy + r * .10, cx - r * .80, cy + r * .34, cx - r * .70, cy + r * .46)); st47(c, (1, 1, 1), s * .030, .6)
def glass47(c, x, y, s, th, lit=1.0, t=0.0):
    """A glass of water on the bedside table."""
    ink = mink(lit); shp = lambda: poly(c, [(x - s * .30, y - s), (x + s * .30, y - s), (x + s * .24, y), (x - s * .24, y)]); shp(); c.set_source_rgba(.8, .94, 1, .16); c.fill(); c.save(); shp(); c.clip(); c.translate(x, y - s * .56); c.rotate(-th); c.rectangle(-s, 0, s * 2, s * 2); c.set_source_rgba(*mt('7CD0F0', lit), .85); c.fill(); line(c, [(-s, 0), (s, 0)], s * .06, mt('E6FAFF', lit)); c.restore(); shp(); c.set_line_join(cairo.LINE_JOIN_ROUND); st47(c, ink, s * .075)
def ball47(c, x, y, r, roll=0.0, lit=1.0, kind='toy'):
    ink = mink(lit); oval(c, x, y + r * .06, r * .95, r * .16); fillc(c, (0, 0, .04), .28); c.save(); c.translate(x, y - r); c.rotate(roll); c.new_path(); c.arc(0, 0, r, 0, 7); fs47(c, mt('E8703A' if kind == 'basket' else 'F05A5A', lit), r * .13, ink); c.save(); c.new_path(); c.arc(0, 0, r, 0, 7); c.clip()
    if kind == 'basket': line(c, [(-r, 0), (r, 0)], r * .09, ink); line(c, [(0, -r), (0, r)], r * .09, ink); [(c.new_path(), c.arc(k * r * 1.25, 0, r * .82, 0, 7), st47(c, ink, r * .09)) for k in (-1, 1)]
    else: poly(c, [(-r * 1.2, -r * .30), (r * 1.2, -r * .30), (r * 1.2, r * .30), (-r * 1.2, r * .30)]); fillc(c, mt('FFF3DC', lit)); line(c, [(-r * 1.2, -r * .30), (r * 1.2, -r * .30)], r * .08, ink); line(c, [(-r * 1.2, r * .30), (r * 1.2, r * .30)], r * .08, ink); c.new_path(); c.arc(0, 0, r * .20, 0, 7); fs47(c, mt('4A8FD8', lit), r * .08, ink)
    c.restore(); c.restore(); c.new_path(); c.arc(x - r * .36, y - r * 1.40, r * .18, 0, 7); fillc(c, (1, 1, 1), .55 * lit)
def hammer47(c, x, y, s, rot=0.0, lit=1.0):
    """x, y: where one holds it; rot 0: the head is up, its face to the left."""
    ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); line(c, [(0, .16), (0, -.80)], .150, ink); line(c, [(0, .16), (0, -.80)], .085, mt('C98A4A', lit)); line(c, [(0, .16), (0, -.16)], .105, mt('3A7FD0', lit)); path(c, ('M', -.32, -.98), ('L', -.32, -.76), ('L', .10, -.76), ('C', .22, -.76, .32, -.70, .40, -.62), ('C', .40, -.82, .28, -.98, .10, -.98), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fs47(c, mt('A9B2C6', lit), .050, ink); rr(c, -.40, -1.02, .10, .30, .03); fs47(c, mt('C9D0E0', lit), .045, ink); c.restore()
def coat47(c, x, y, s, th, lit=1.0, t=0.0):
    """His yellow raincoat on a hook. It drips, and it hangs straight."""
    ink = mink(lit); nail47(c, x, y, s * .10, lit)
    with Plumb(c, x, y, th): path(c, ('M', x - s * .06, y + s * .02), ('C', x - s * .30, y + s * .10, x - s * .36, y + s * .60, x - s * .38, y + s * 1.25), ('C', x - s * .2, y + s * 1.32, x + s * .2, y + s * 1.32, x + s * .38, y + s * 1.25), ('C', x + s * .36, y + s * .60, x + s * .30, y + s * .10, x + s * .06, y + s * .02), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fs47(c, mt('F6CE3A', lit), s * .045, ink); line(c, [(x, y + s * .20), (x, y + s * 1.28)], s * .030, ink, .7); [(c.new_path(), c.arc(x + s * .07, y + s * (.42 + .24 * i), s * .030, 0, 7), fillc(c, ink)) for i in range(4)]; path(c, ('M', x - s * .16, y + s * .06), ('C', x - s * .14, y + s * .30, x + s * .14, y + s * .30, x + s * .16, y + s * .06)); st47(c, ink, s * .035); [(oval(c, x + s * dx, y + s * 1.32 + s * .55 * v, s * .024, s * .040), fillc(c, mt('9ADCF6', lit), .9)) for dx, o in ((-.22, 0), (.1, .5)) for v in [((t * .9 + o) % 1) ** 2]]
# ---------------- the living room ----------------
LIT47 = {'lamp': dict(lit=1.0, wall=('5FA08E', '4C8A7C'), dark=0.0, win=('1E2E5E', '32508A')), 'dark': dict(lit=.62, wall=('3E6A70', '2E5460'), dark=.52, win=('101A44', '24407A')), 'dusk': dict(lit=.95, wall=('6A9E98', '4E8480'), dark=.10, win=('4A5A8A', '8A9ABA'))}
def _wall47(c, kind, w=1700, h=2100):
    A, B = LIT47[kind]['wall']; lit = LIT47[kind]['lit']; c.rectangle(0, 0, w, h); c.set_source_rgb(*rgb(A)); c.fill(); [(c.rectangle(x, 0, 42, h), fillc(c, B, .62)) for x in range(0, w, 105)]
    for i, x in enumerate(range(72, w, 105)):      # a small flower on every other stripe
        for j in range(24): y = 60 + 92 * j + (46 if i % 2 else 0); [(c.new_path(), c.arc(x + 9 * math.cos(a), y + 9 * math.sin(a), 5.5, 0, 7), fillc(c, 'EADFAE' if kind != 'dark' else '7E98A0', .55)) for a in (0, 1.57, 3.14, 4.71)]; c.new_path(); c.arc(x, y, 4.5, 0, 7); fillc(c, 'E8866A' if kind != 'dark' else '6A5A78', .7)
def floor47(c, y, lit, x0=-400, x1=1500):
    """Boards, and the white strip above them."""
    ink = mink(lit); c.rectangle(x0, y, x1 - x0, 1200); lgrad(c, 0, y, 0, y + 620, ((0, mt('D49A5E', lit)), (1, mt('8E5A3C', lit)))); c.fill()
    for i in range(9): yy = y + 26 + 46 * i + 5 * i * i; line(c, [(x0, yy), (x1, yy)], 6, ink, .30); [line(c, [(x, yy), (x, yy + 46 + 10 * i)], 5, ink, .28) for x in range(x0 + 130 * (i % 3), x1, 390)]
    rr(c, x0, y - 58, x1 - x0, 66, 6); fs47(c, mt('FBF3E2', lit), 11, ink); line(c, [(x0, y - 40), (x1, y - 40)], 5, ink, .20)
def window47(c, x, y, w, h, t, kind, rain=0.0, th=0.0, curtain=True, out=None):
    """The window to the hill. x, y: its upper left corner."""
    P = LIT47[kind]; lit = P['lit']; ink = mink(lit); c.save(); c.rectangle(x, y, w, h); c.clip(); lgrad(c, 0, y, 0, y + h, ((0, P['win'][0]), (1, P['win'][1]))); c.paint(); (out(c) if out else None); R = random.Random(3); [(line(c, [(X, Y), (X - 6, Y + 40)], 3.5, (.8, .9, 1), .6 * rain)) for i in range(40) for X, Y in [(x + R.uniform(0, w), y + (R.uniform(0, h) + t * 900 * R.uniform(.8, 1.2)) % (h + 60) - 40)]] if rain > .02 else None; c.restore(); c.rectangle(x, y, w, h); c.set_source_rgb(*ink); c.set_line_width(40); c.stroke(); c.rectangle(x, y, w, h); c.set_source_rgb(*mt('FBF3E2', lit)); c.set_line_width(20); c.stroke(); line(c, [(x + w / 2, y), (x + w / 2, y + h)], 24, ink); line(c, [(x + w / 2, y), (x + w / 2, y + h)], 9, mt('FBF3E2', lit)); line(c, [(x, y + h * .48), (x + w, y + h * .48)], 24, ink); line(c, [(x, y + h * .48), (x + w, y + h * .48)], 9, mt('FBF3E2', lit)); rr(c, x - 34, y + h + 6, w + 68, 34, 8); fs47(c, mt('FBF3E2', lit), 11, ink)
    if curtain:
        line(c, [(x - 60, y - 40), (x + w + 60, y - 40)], 22, ink); line(c, [(x - 60, y - 40), (x + w + 60, y - 40)], 9, mt('D9A23C', lit))
        for m, X in ((-1, x - 40), (1, x + w + 40)):
            with Plumb(c, X, y - 40, th): path(c, ('M', X - 52, y - 44), ('C', X - 48, y + h * .3, X - 62, y + h * .7, X - 50, y + h + 90), ('L', X + 50, y + h + 90), ('C', X + 60, y + h * .7, X + 46, y + h * .3, X + 52, y - 44), 'Z'); fs47(c, mt('E8674F', lit), 11, ink); [line(c, [(X + d, y - 30), (X + d * 1.1, y + h + 80)], 5, ink, .35) for d in (-24, 0, 24)]
def cabinet47(c, x, y, w, h, lit):
    """What the fishbowl stands on."""
    ink = mink(lit); [rr(c, X, y - 34, 26, 40, 5) or fs47(c, mt('6A3E2C', lit), 9, ink) for X in (x + 18, x + w - 44)]; rr(c, x, y - h, w, h - 28, 12); fs47(c, mt('A8623E', lit), 13, ink); rr(c, x - 16, y - h - 18, w + 32, 34, 10); fs47(c, mt('C27A4C', lit), 13, ink); [(rr(c, x + 22 + (w - 32) / 2 * i, y - h + 36, (w - 60) / 2, h - 100, 8), fs47(c, mt('96543A', lit), 9, ink), c.new_path(), c.arc(x + 22 + (w - 32) / 2 * i + ((w - 60) / 2 - 22 if i == 0 else 22), y - h * .52, 9, 0, 7), fs47(c, mt('F2C65A', lit), 5, ink)) for i in (0, 1)]
def doorway47(c, x, y, w, h, lit, th=0.0, open_=0.0, stuck=0.0, sand=0.0):
    """The bedroom door in its frame, and the frame isn't a rectangle any more. x, y: the floor at its left foot."""
    ink = mink(lit); sk = math.sin(th) * h * .42; F_ = [(x, y), (x + sk, y - h), (x + w + sk, y - h), (x + w, y)]; poly(c, [(x - 34, y), (x - 34 + sk, y - h - 34), (x + w + 34 + sk, y - h - 34), (x + w + 34, y)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fs47(c, mt('FBF3E2', lit), 12, ink); poly(c, F_); fs47(c, mix((.05, .05, .12), mt('2A2A4A', lit), .4), 11, ink); w_ = w * (1 - .72 * open_); D_ = [(x + 6, y), (x + 6, y - h + 10), (x + 6 + w_ - 12, y - h + 10 + 26 * open_), (x + 6 + w_ - 12, y - 4 + 20 * open_)]; c.save(); poly(c, F_ if open_ < .02 else [(x - 40, y + 60), (x - 40, y - h - 60), (x + w + 60, y - h - 60), (x + w + 60, y + 60)]); c.clip(); poly(c, D_); fs47(c, mt('E9B85E', lit), 11, ink); [(rr(c, x + 30, y - h * a, (w_ - 72), h * .34, 10), fs47(c, mt('D9A24A', lit), 8, ink)) for a in (.92, .48)] if w_ > 90 else None; c.new_path(); c.arc(x + w_ - 34, y - h * .47, 14, 0, 7); fs47(c, mt('F6E08A', lit), 8, ink); c.restore()
ROOMY = 1206
def room47(c, t, th, kind='lamp', pic=None, him=None, lampon=1.0, fish=True, ball=None, crack=0.0, paint=0.0, front=None, mid=None, rain=0.0, coat=True, door=None, wide=None, pool=None, picx=548, picy=430, pics=318, furniture=True, dust=0.0, th_door=None):
    """The whole room, from a camera that is screwed to the wall. pic: a dict for prud47 (rot: how it hangs, None is plumb); him(c), front(c), mid(c): drawn in the room; pool: (x, y, r) a pool of light in the dark; ball: where the ball has rolled to (x)."""
    P = LIT47[kind]; lit = P['lit']; ink = mink(lit); put47(c, once47(('wall', kind), 1700, 2100, lambda g: _wall47(g, kind)), -310, -60); c.rectangle(-400, -200, 1900, 330); lgrad(c, 0, -200, 0, 130, ((0, mt('F6EBD6', lit)), (1, mt('E4D2B8', lit)))); c.fill(); rr(c, -400, 112, 1900, 40, 4); fs47(c, mt('FBF3E2', lit), 11, ink)
    if lampon > .02: soft(c, 250, 560, 700, 620, rgb('FFE0A0'), .30 * lampon)
    doorway47(c, -26, ROOMY, 226, 690, lit, th if th_door is None else th_door, *(door or (0.0,))); window47(c, 948, 470, 210, 380, t, kind, rain, th)
    if crack > .01: crackline47(c, crack, lit, 794, 300, 14, 590)
    if paint > .01: patch47(c, 736, 290, 118, 610 * paint, kind)
    floor47(c, ROOMY, lit); oval(c, 560, ROOMY + 150, 470, 92); fs47(c, mt('C8443E', lit), 12, ink); oval(c, 560, ROOMY + 150, 400, 72); st47(c, mt('F6D06A', lit), 9)
    if coat: coat47(c, 262, 640, 200, th, lit, t)
    if furniture: cabinet47(c, 372, ROOMY + 4, 360, 212, lit)
    if pic is not None: pk = dict(pic); r = pk.pop('rot', None); prud47(c, picx, picy, pics, t, rot=(-th if r is None else r), lit=lit, **pk); nail47(c, picx, picy, 17, lit)
    if fish: fish47(c, 640, ROOMY - 226, 148, t, th, lit)
    if mid: mid(c)
    lamp47(c, 322, 140, 330, 88, th, t, lampon, lit)
    if ball is not None: ball47(c, ball, ROOMY + 92, 40, (ball - 300) / 40.0, lit)
    if him: him(c)
    if P['dark'] > 0:
        if pool: spot(c, pool[0], pool[1], pool[2], P['dark'], .75, (.02, .04, .13), pool[3] if len(pool) > 3 else .22)
        else: wash(c, (.02, .04, .13), P['dark'])
    if front: front(c)
def _crackpts47(x, y, n=15, h=520, seed=4):
    R = random.Random(seed); P_ = [(x, y)]
    for i in range(n): P_.append((x + (1 if i % 2 else -1) * R.uniform(4, 30) + 10 * math.sin(i * .8), P_[-1][1] + h / n * R.uniform(.6, 1.4)))
    return P_
def crackline47(c, k, lit, x=780, y=330, w=13, h=520, seed=4, n=15):
    """A crack that runs down the wall. k: how far it has come."""
    ink = mink(lit); P_ = _crackpts47(x, y, n, h, seed); m = k * n; i = min(n - 1, int(m)); Q = P_[:i + 1] + [(lerp(P_[i][0], P_[i + 1][0], m - i), lerp(P_[i][1], P_[i + 1][1], m - i))]
    for (a, b), j in zip(zip(Q, Q[1:]), range(99)): line(c, [a, b], w * (1.15 - .06 * j) if w * (1.15 - .06 * j) > 3 else 3, ink)
    R = random.Random(seed + 1); [line(c, [Q[j], (Q[j][0] + R.choice((-1, 1)) * R.uniform(24, 70), Q[j][1] + R.uniform(10, 60))], w * .45, ink) for j in range(1, len(Q) - 1) if R.random() < .55]; line(c, [(p[0] + w * .4, p[1]) for p in Q], w * .22, (1, 1, 1), .35)
def patch47(c, x, y, w, h, kind, wet=1.0):
    """Paint. It is nearly the same colour."""
    c.save(); path(c, ('M', x, y), ('C', x + w * .3, y - 16, x + w * .7, y + 8, x + w, y - 4), ('L', x + w + 6, y + h), ('C', x + w * .7, y + h + 14, x + w * .3, y + h - 14, x - 6, y + h + 4), 'Z'); fillc(c, '6FB09C' if kind == 'lamp' else '4A7880', 1); [line(c, [(x + w * u, y + 20), (x + w * u + 3, y + h - 20)], 5, (1, 1, 1), .12) for u in (.2, .45, .72)]; c.restore()
def roller47(c, x, y, s, lit=1.0, rot=0.0):
    ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); line(c, [(s * .62, 0), (s * .62, s * .40), (0, s * .50)], s * .09, ink); rr(c, -s * .60, -s * .20, s * 1.2, s * .40, s * .12); fs47(c, mt('6FB09C', lit), s * .055, ink); line(c, [(-s * .5, -s * .06), (s * .5, -s * .06)], s * .04, (1, 1, 1), .4); c.restore()
# ---------------- the bedroom ----------------
def bed47(c, t, th, kind='dark', him=None, slip=0.0, clockt='2:41', glass=True, moonl=0.0, z=1.0):
    """The bed from the side, his head on the left. slip: how far it has slid toward the wall on the right. him: his face."""
    P = LIT47[kind]; lit = P['lit']; ink = mink(lit); put47(c, once47(('wallb', kind), 1700, 2100, lambda g: (g.set_source_rgb(*rgb('4A5E8E' if kind == 'lamp' else '34457A')), g.paint(), [(g.rectangle(x, 0, 60, 2100), fillc(g, '425688' if kind == 'lamp' else '2C3C70', .8)) for x in range(0, 1700, 150)])), -310, -60); floor47(c, 1230, lit); window47(c, 700, 420, 250, 330, t, kind, 0, th); X = slip
    rr(c, 60, 1010, 150, 226, 10); fs47(c, mt('A8623E', lit), 13, ink); rr(c, 44, 990, 182, 34, 8); fs47(c, mt('C27A4C', lit), 12, ink)
    if glass: glass47(c, 176, 988, 92, th, min(1, lit * 1.5), t)
    rr(c, 62, 920, 78, 66, 12); fs47(c, mt('2A2F4E', lit), 9, ink); text(c, clockt, 101, 964, 34, rgb('FF6A5A'))
    [(rr(c, a + X, 1150, 34, 90, 6), fs47(c, mt('7A4630', lit), 11, ink)) for a in (290, 960)]; rr(c, 262 + X, 850, 44, 330, 16); fs47(c, mt('A8623E', lit), 13, ink); rr(c, 980 + X, 990, 40, 190, 14); fs47(c, mt('A8623E', lit), 13, ink); rr(c, 292 + X, 1080, 700, 100, 16); fs47(c, mt('C27A4C', lit), 13, ink); rr(c, 296 + X, 1010, 692, 100, 34); fs47(c, mt('F4EEF6', lit), 13, ink)
    with Plumb(c, 420 + X, 1010, 0): rr(c, 316 + X, 930, 230, 110, 46); fs47(c, mt('FFFFFF', lit), 12, ink); head(c, 440 + X, 930, 92, halo=False, **(him or dict(mood='calm', blink=1)))
    br = 8 * math.sin(t * 1.7); path(c, ('M', 500 + X, 1090), ('C', 480 + X, 980 - br, 540 + X, 930 - br, 640 + X, 950 - br), ('C', 760 + X, 925 - br, 860 + X, 965, 930 + X, 945), ('C', 990 + X, 960, 992 + X, 1050, 984 + X, 1110), ('L', 500 + X, 1120), 'Z'); fs47(c, mt('E8674F', lit), 13, ink); [line(c, [(560 + 90 * i + X, 968 - br), (556 + 92 * i + X, 1104)], 7, mt('F6D06A', lit), .8) for i in range(5)]; line(c, [(500 + X, 1052), (984 + X, 1052)], 7, mt('F6D06A', lit), .8)
    if P['dark'] > 0: wash(c, (.02, .04, .13), P['dark'] * .72)
# ---------------- a door that sticks ----------------
def corner47(c, t, th, k=0.0, light_=1.0):
    """The upper corner of the door and its frame, from near: they have not been the same shape for an hour. k: how hard somebody pulls."""
    lit = 1.0; put47(c, once47(('wall', 'lamp'), 1700, 2100, lambda g: _wall47(g, 'lamp')), -310, -60); sk = th; j = 4 * k * math.sin(t * 46)
    c.save(); c.translate(560, 760); c.transform(cairo.Matrix(1, 0, -math.tan(sk), 1, 0, 0)); rr(c, -760, -300, 1140, 2300, 8); fs47(c, 'FBF3E2', 17, INK); line(c, [(-760, -240), (330, -240), (330, 1900)], 8, INK, .25); c.rectangle(-900, -170, 1190, 2300); c.set_source_rgb(*rgb('2A2440')); c.fill(); c.restore()
    D_ = [(-300, 604 + j), (836 + j, 604 + j), (836 + j, 2100), (-300, 2100)]; poly(c, D_); c.set_line_join(cairo.LINE_JOIN_ROUND); fs47(c, 'E9B85E', 17, INK); rr(c, 200 + j, 720 + j, 520, 700, 22); fs47(c, 'D9A24A', 13, INK); rr(c, 240 + j, 760 + j, 440, 620, 14); st47(c, 'F2CE86', 8, .8)
    R = random.Random(int(t * 7)); [(oval(c, 846 + R.uniform(-30, 14), 640 + 520 * ((t * 1.3 + i / 9) % 1), R.uniform(3, 7), R.uniform(3, 6)), fillc(c, 'E9B85E', .9 * (1 - (t * 1.3 + i / 9) % 1))) for i in range(9)] if k > .02 else None
def shaving47(c, x, y, s, rot, lit=1.0):
    ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); P_ = [(s * (.10 + .035 * a) * math.cos(a), s * (.10 + .035 * a) * math.sin(a)) for a in [i * .45 for i in range(22)]]; line(c, P_, s * .15, ink); line(c, P_, s * .08, mt('F2D08A', lit)); c.restore()
# ---------------- the one with the light, from behind ----------------
def caller47(c, x, y, s, t=0.0, arms=None, lamp=1.0, tilt=0.0, lampx=.40, feet=True):
    """Somebody stands in the living room, with his back to us: a long coat, bare feet, and the lamp in front of him. x, y: the floor; s: his height."""
    K, G = (.035, .045, .11), rgb('FFE2A0'); w = s * .012
    def sh(*q): path(c, *q); c.set_source_rgb(*K); c.fill_preserve(); c.set_source_rgba(*G, .92); c.set_line_width(w); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    if feet: [(sh(('M', x + k * s * .030, y - s * .13), ('L', x + k * s * .028, y - s * .02), ('C', x + k * s * .02, y + s * .008, x + k * s * .10, y + s * .008, x + k * s * .092, y - s * .02), ('L', x + k * s * .090, y - s * .13), 'Z')) for k in (-1, 1)]
    if arms: [([line(c, [(x + k * s * .10, y - s * .70), e, h], s * .080 + w * 1.8, G, .92), line(c, [(x + k * s * .10, y - s * .70), e, h], s * .080, K)], c.new_path(), c.arc(*h, s * .046, 0, 7), c.set_source_rgb(*K), c.fill_preserve(), c.set_source_rgba(*G, .92), c.set_line_width(w), c.stroke()) for k, (e, h) in zip((-1, 1), arms)]
    sh(('M', x - s * .115, y - s * .745), ('C', x - s * .155, y - s * .60, x - s * .150, y - s * .30, x - s * .185, y - s * .115), ('C', x - s * .08, y - s * .085, x + s * .08, y - s * .085, x + s * .185, y - s * .115), ('C', x + s * .150, y - s * .30, x + s * .155, y - s * .60, x + s * .115, y - s * .745), 'Z'); line(c, [(x, y - s * .56), (x + s * .006, y - s * .10)], w * .7, G, .35)
    c.new_path(); c.arc(x + tilt * s * .02, y - s * .865, s * .112, 0, 7); c.set_source_rgb(*K); c.fill_preserve(); c.set_source_rgba(*G, .92); c.set_line_width(w); c.stroke(); sh(('M', x - s * .125, y - s * .735), ('C', x - s * .12, y - s * .81, x - s * .04, y - s * .80, x, y - s * .785), ('C', x + s * .04, y - s * .80, x + s * .12, y - s * .81, x + s * .125, y - s * .735), ('C', x + s * .05, y - s * .705, x - s * .05, y - s * .705, x - s * .125, y - s * .735), 'Z')
def lantern47(c, x, y, s, t=0.0, a=1.0):
    from assets_shell import lamp46
    lamp46(c, x, y, s, t, a)
# ---------------- outside ----------------
HOUSES47 = {'him': ('F2C65A', '3F6E9A', '47'), 'red': ('E07A5F', '5A3E5E', '45'), 'blue': ('8FC4E0', '7A4650', '49'), 'green': ('9CC48A', '4E4A6E', '51')}
def house47(c, x, y, s, t=0.0, th=0.0, kind='him', lit=.8, on=1.0, inwin=None, door=0.0, broken=0.0):
    """One of the little houses below the hill. x, y: the ground under its middle; s: how wide; th: how it stands. inwin(c, i): who is behind window i."""
    ink = mink(lit); col, roof, num = HOUSES47[kind]; q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(th); c.scale(s, s); lw = .018; c.set_line_join(cairo.LINE_JOIN_ROUND)
    rr(c, .22, -1.06, .12, .32, .01); fs47(c, q('B8604A'), lw, ink); rr(c, .205, -1.09, .15, .05, .01); fs47(c, q('8A4438'), lw, ink)
    rr(c, -.46, -.10, .92, .14, .01); fs47(c, q('8A8694'), lw, ink); poly(c, [(-.42, -.08), (-.42, -.56), (.42, -.56), (.42, -.08)]); fs47(c, q(col), lw, ink); [line(c, [(-.41, -.08 - .08 * i), (.41, -.08 - .08 * i)], .007, ink, .22) for i in range(1, 6)]
    poly(c, [(-.52, -.54), (-.06, -.94), (.06, -.94), (.52, -.54)]); fs47(c, q(roof), lw, ink); [line(c, [(-.47 + .08 * i, -.585 - .08 * i), (.47 - .08 * i, -.585 - .08 * i)], .008, ink, .35) for i in range(4)]; c.new_path(); c.arc(0, -.70, .055, 0, 7); fs47(c, mix(q('2A3560'), rgb('FFDD8A'), on), lw * .8, ink)
    for i, X in enumerate((-.27, .27)):
        rr(c, X - .10, -.46, .20, .21, .01); fs47(c, mix(q('26305A'), rgb('FFDD8A'), on), lw, ink)
        if inwin: c.save(); c.rectangle(X - .10, -.46, .20, .21); c.clip(); c.translate(X, -.25); inwin(c, i); c.restore()
        line(c, [(X, -.46), (X, -.25)], .010, ink); line(c, [(X - .10, -.36), (X + .10, -.36)], .010, ink); rr(c, X - .10, -.46, .20, .21, .01); c.set_source_rgb(*q('FBF3E2')); c.set_line_width(.016); c.stroke()
    rr(c, -.085, -.40, .17, .32, .01); fs47(c, (.06, .05, .12) if door > .02 else q('C8443E'), lw, ink)
    if door > .02: poly(c, [(-.085, -.40), (-.085 - .13 * door, -.38), (-.085 - .13 * door, -.05), (-.085, -.08)]); fs47(c, q('C8443E'), lw, ink)
    else: c.new_path(); c.arc(.055, -.23, .012, 0, 7); fs47(c, q('F6E08A'), lw * .5, ink); text(c, num, 0, -.31, .062, q('FFF3DC'))
    rr(c, -.13, -.08, .26, .05, .01); fs47(c, q('A8A4B2'), lw, ink); rr(c, -.16, -.04, .32, .05, .01); fs47(c, q('C2BECC'), lw, ink)
    if broken > .02: [line(c, P_, .016 * broken, ink) for P_ in ([(-.40, -.52), (-.30, -.44), (-.34, -.30), (-.22, -.12)], [(.12, -.54), (.18, -.42), (.10, -.30)])]
    if on > .3: [glow(c, X, -.35, .30, rgb('FFD98A'), .26 * on) for X in (-.27, .27)]
    c.restore()
def fir47(c, x, y, s, rot, lit, seed=1, col='2F6E58'):
    """A fir. rot: how it leans, and nobody has pushed it."""
    ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); line(c, [(0, 4), (0, -s * .3)], s * .085, ink); line(c, [(0, 4), (0, -s * .3)], s * .045, mt('7A5640', lit)); R = random.Random(seed)
    for i in range(4): w = s * (.30 - .055 * i); y0 = -s * (.14 + .19 * i); path(c, ('M', -w, y0), ('C', -w * .5, y0 + s * .04, -w * .2, y0 + s * .01, 0, y0 + s * .035), ('C', w * .2, y0 + s * .01, w * .5, y0 + s * .04, w, y0), ('L', 0, y0 - s * .32), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fs47(c, mix(mt(col, lit), (1, 1, 1), .03 * i), s * .026, ink)
    c.restore()
G47 = ((-400, 210), (-120, 330), (60, 470), (190, 640), (330, 770), (650, 800), (800, 930), (960, 1090), (1180, 1180), (1500, 1230))
def gy47(x):
    """The slope: high on the left, a step in the middle where the street is, down to the creek on the right."""
    for (a, p), (b, r) in zip(G47, G47[1:]):
        if x <= b: return lerp(p, r, ease((x - a) / (b - a)) * .55 + .45 * (x - a) / (b - a))
    return G47[-1][1]
SKY47 = {'night': ('0A1236', '1C2C62', '4A5C96'), 'rain': ('2A3450', '4A5876', '7A8AA4'), 'day': ('5FB0EC', 'A6D8F6', 'E6F4F0'), 'dawn': ('5C6CC2', 'E89AA8', 'FFDCA8')}
def sky47(c, tod, hz=900, stars=1.0): c.rectangle(-500, -500, 2100, H + 1000); S = SKY47[tod]; lgrad(c, 0, 0, 0, hz, ((0, S[0]), (.6, S[1]), (1, S[2]))); c.fill(); R = random.Random(5); [(c.new_path(), c.arc(R.uniform(-60, 1140), R.uniform(20, hz * .7), R.choice((1.8, 2.4, 3.4)), 0, 7), fillc(c, (1, 1, 1), stars * R.uniform(.3, .95))) for _ in range(90)] if tod == 'night' and stars > .02 else None
def hillmass47(c, dx, dy, lit, x0=-20, x1=1040, seed=2, cracks=0.0, body='7A5238', wet=0.0):
    """The part that moves: grass on top, brown below. dx, dy: how far it has come."""
    ink = mink(lit); X = [x0 + (x1 - x0) * i / 46 for i in range(47)]; T = [(x + dx, gy47(x) + dy + 5 * math.sin(x * .05)) for x in X]; depth = lambda x: 190 * math.sin(math.pi * clamp((x - x0) / (x1 - x0))) ** .7; Bt = [(x + dx, gy47(x) + dy + depth(x)) for x in reversed(X)]
    poly(c, T + Bt); lgrad(c, 0, 500 + dy, 0, 1250 + dy, ((0, mt(body, lit)), (1, mt('4E3430', lit)))); c.fill(); R = random.Random(seed); [(oval(c, x + dx, gy47(x) + dy + depth(x) * R.uniform(.25, .9), R.uniform(6, 20), R.uniform(5, 13), R.uniform(0, 3)), fillc(c, mt('9A7A62', lit), .8)) for x in [R.uniform(x0 + 60, x1 - 60) for _ in range(40)]]
    line(c, T, 40, ink); line(c, T, 26, mt('5E9A54', lit)); [line(c, [(x + dx, gy47(x) + dy - 12), (x + dx + d, gy47(x) + dy - 34)], 5, mt('7ABA66', lit)) for x in range(int(x0) + 20, int(x1), 26) for d in (-7, 6)]
    if cracks > .02: [(line(c, [(x + dx, gy47(x) + dy - 12), (x + dx + 12, gy47(x) + dy + 30 * cracks), (x + dx + 2, gy47(x) + dy + 74 * cracks)], 15 * cracks + 3, ink)) for x in (150, 292, 700, 862)]
def ground47(c, lit, scar=0.0):
    """What stays: rock under the grass, and the scar when the grass has left."""
    ink = mink(lit); X = list(range(-400, 1500, 24)); D = lambda x: 176 * math.sin(math.pi * clamp((x + 20) / 1060)) ** .7 * scar; poly(c, [(x, gy47(x) + D(x)) for x in X] + [(1500, 2400), (-400, 2400)]); lgrad(c, 0, 420, 0, 1500, ((0, mt('6A5A6E', lit)), (.5, mt('4E4258', lit)), (1, mt('2E2840', lit)))); c.fill()
    [line(c, [(x, gy47(x) + D(x) + 90 + 90 * j + 12 * math.sin(x * .012 + j)) for x in X], 9, mt('7E6E82', lit), .35) for j in range(8)]
    if scar < .02: line(c, [(x, gy47(x)) for x in X], 40, ink); line(c, [(x, gy47(x)) for x in X], 26, mt('5E9A54', lit))
    else: line(c, [(x, gy47(x) + D(x)) for x in X if x < 0 or x > 1030], 30, ink) if False else None; [(line(c, Q, 40, ink), line(c, Q, 26, mt('5E9A54', lit))) for Q in ([(x, gy47(x)) for x in X if x <= -10], [(x, gy47(x)) for x in X if x >= 1044]) if len(Q) > 1]; line(c, [(x, gy47(x) + D(x)) for x in X if -20 <= x <= 1050], 16, mt('8A5E44', lit))
def pole47(c, x, y, h, rot, lit):
    ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); [line(c, P_, w, col) for P_, a in (([(0, 0), (0, -h)], 24), ([(-h * .16, -h * .88), (h * .16, -h * .88)], 18)) for w, col in ((a, ink), (a * .5, mt('8A6448', lit)))]; c.restore(); return [(x + h * (.88 * math.sin(rot) + m * .14 * math.cos(rot)), y - h * (.88 * math.cos(rot) - m * .14 * math.sin(rot))) for m in (-1, 1)]
TREES47 = ((-60, 210, -.02), (30, 250, .16), (120, 230, -.20), (212, 200, .24), (760, 190, -.26), (858, 230, .30), (952, 180, -.14), (1090, 220, .02))
def hill47(c, t, tod='night', k=0.0, creep=0.0, on=(1, 1, 1), scar=0.0, houses=True, dust=0.0, him=None, front=None, lit=None, tip=0.0, people=None, creek=1.0):
    """The hill with the street on it. creep: 0 to 1, what one sees when one finally looks out (everything leans); k: 0 to 1, it comes down. tip: how far the houses fall over on their way."""
    lit = lit or {'night': .74, 'rain': .86, 'day': 1.0, 'dawn': 1.0}[tod]; sky47(c, tod, 1000); far = {'night': '22305E', 'rain': '5A6A84', 'day': '9CC4B0', 'dawn': '9A7AA0'}[tod]; [(poly(c, [(x, yy + 60 * math.sin(x * .004 + i * 2) + 22 * math.sin(x * .013 + i)) for x in range(-400, 1500, 40)] + [(1500, 1800), (-400, 1800)]), fillc(c, mix(rgb(far), rgb(SKY47[tod][2]), .45 - .3 * i))) for i, yy in enumerate((720, 850))]
    ground47(c, lit, scar if scar else 1.0 * (k > 0 or creep > 0)); e = k ** 1.9; dx, dy = 26 * creep + 900 * e, 34 * creep + 640 * e; jit = 7 * math.sin(t * 53) * min(1, k * 6) * (k < 1)
    if people: people(c)
    hillmass47(c, dx + jit, dy, lit, cracks=creep)
    A = None
    for i, (x, s, l) in enumerate(TREES47):
        mv = 10 < x < 1000; X, Y = x + (dx + jit) * mv, gy47(x) + dy * mv - 8; r = l * creep * mv + (l * 3.4 * k + .5 * k * (1 if i % 2 else -1)) * mv; fir47(c, X, Y, s, r + .012 * math.sin(t * 1.3 + i), lit, i)
    P1 = pole47(c, 268 + dx + jit, gy47(268) + dy, 280, .24 * creep - .9 * k, lit); P0 = pole47(c, -130, gy47(-130), 280, 0, lit)
    if k < .12: [c.new_path() or c.move_to(*a) or c.curve_to(lerp(a[0], b[0], .33), lerp(a[1], b[1], .33) + 60 - 50 * creep, lerp(a[0], b[0], .66), lerp(a[1], b[1], .66) + 60 - 50 * creep, *b) or st47(c, mink(lit), 5) for a, b in zip(P0, P1)]
    if houses:
        for i, (kind, x, s, l) in enumerate((('red', 356, 170, .06), ('him', 524, 196, .165), ('blue', 690, 170, .11))): house47(c, x + dx + jit, gy47(x) + dy + 6, s, t, l * creep + (.5 + .42 * i) * tip, kind, lit, on[i] * (1 if k < .30 + .12 * i or on[i] < 0 else 0), inwin=None, broken=min(1, creep * .8 + k * 2))
        for j in range(7): x = 600 + 22 * j; line(c, [(x + dx + jit, gy47(x) + dy - 4), (x + dx + jit + 10 * creep * math.sin(j * 2.1), gy47(x) + dy - 46)], 12, mink(lit)) if j > 5 else None
    if front: front(c)
    if dust > .02: cloud47(c, t, lit, min(1, dust * 1.5), rgb(SKY47[tod][1]), lerp(1500, 760, ease(dust)))
def cloud47(c, t, lit, k, sky=(.2, .25, .45), y0=780, x0=150, x1=1200):
    """Dust that rolls down behind it: three rows of lumps, each of one piece."""
    for j in range(3):
        R = random.Random(20 + j); c.new_path(); [(c.new_sub_path(), c.arc(lerp(x0 - 200, x1, (i + .5) / 9) + 36 * math.sin(t * 1.3 + i + j), y0 + 170 * j + 95 * math.sin(i * 1.7 + j) + 26 * math.sin(t * 2 + i), R.uniform(110, 190), 0, 7)) for i in range(9)]; c.rectangle(x0 - 260, y0 + 170 * j + 60, x1 - x0 + 420, 900); c.set_fill_rule(cairo.FILL_RULE_WINDING); fillc(c, mix(mt(('A78C78', '947A6A', '7E685E')[j], lit), sky, .30 - .08 * j), k * (.55 + .14 * j))
def wet47(c, t, days, slip=0.0, tod='day', sunx=0.0, wl=0.0):
    """The hill cut open: above it the rain is long over, inside it the rain is still on its way down. days: 0 to 3; slip: how far the wet part has moved; wl: how high the water stands on the hard layer."""
    lit = 1.0; sky47(c, tod, 1000, 0); (sun_(c, 200 + 700 * sunx, 560 - 240 * math.sin(math.pi * sunx), 54, t) if 0 <= sunx <= 1 else None); S = lambda x: 640 + .34 * x + 10 * math.sin(x * .011); B = lambda x: S(x) + 330 + 26 * math.sin(x * .008 + 1); X = list(range(-200, 1301, 24)); d = 40 * slip
    poly(c, [(x, B(x)) for x in X] + [(1300, 2300), (-200, 2300)]); lgrad(c, 0, 800, 0, 1700, ((0, '7E7290'), (.6, '554B6A'), (1, '332C48'))); c.fill(); [line(c, [(x, B(x) + 80 + 90 * j + 12 * math.sin(x * .013 + j)) for x in X], 10, rgb('9A8EAC'), .35) for j in range(7)]
    poly(c, [(x + d, S(x) + d * .34) for x in X] + [(x, B(x)) for x in reversed(X)]); lgrad(c, 0, 640, 0, 1350, ((0, 'B47E54'), (.6, '8E5C40'), (1, '6A4434'))); c.fill(); R = random.Random(4); [(oval(c, x + d, lerp(S(x) + 40, B(x) - 20, R.random()), R.uniform(6, 22), R.uniform(5, 14), R.uniform(0, 3)), fillc(c, 'D0A67E', .7)) for x in [R.uniform(-60, 1140) for _ in range(44)]]
    h = 170 * wl; poly(c, [(x, B(x) - h * (.6 + .4 * math.sin(math.pi * clamp((x + 100) / 1280)))) for x in X] + [(x, B(x)) for x in reversed(X)]); fillc(c, '4AA8E0', .62); line(c, [(x, B(x) - h * (.6 + .4 * math.sin(math.pi * clamp((x + 100) / 1280))) + 4 * math.sin(x * .05 + t * 5)) for x in X], 9, rgb('BFECFF'), .9 * min(1, wl * 4))
    for i in range(60): x = R.uniform(-60, 1140); u = (R.random() + t * R.uniform(.25, .5)) % 1; y = lerp(S(x) + 30, B(x) - h * .8, u); s = R.uniform(7, 13); path(c, ('M', x, y - s * 1.7), ('C', x + s * .3, y - s * .8, x + s, y - s * .2, x + s, y + s * .3), ('C', x + s, y + s * 1.2, x - s, y + s * 1.2, x - s, y + s * .3), ('C', x - s, y - s * .2, x - s * .3, y - s * .8, x, y - s * 1.7), 'Z'); fillc(c, '7CD0F6', .95 * min(1, u * 5) * min(1, (1 - u) * 5))
    line(c, [(x + d, S(x) + d * .34) for x in X], 42, INK); line(c, [(x + d, S(x) + d * .34) for x in X], 27, rgb('6FB25E')); [line(c, [(x + d, S(x) + d * .34 - 12), (x + d + q, S(x) + d * .34 - 36)], 5, rgb('9AD67E')) for x in range(-150, 1200, 28) for q in (-7, 6)]
    fir47(c, 160 + d, S(160) + d * .34 - 8, 250, .10 * slip, lit, 3); fir47(c, 930 + d, S(930) + d * .34 - 8, 230, -.16 * slip, lit, 5); house47(c, 540 + d, S(540) + d * .34 + 24, 300, t, .06 + .06 * slip, 'him', lit, 0)
def duck47(c, x, y, s, t, swim=1.0, look=0.0, lit=.8):
    """She lives on this creek. x, y: the water line, or the ground under her feet."""
    ink = mink(lit); q = lambda v: mt(v, lit); up = s * .20 * (1 - swim); c.save(); c.translate(x, y - up + s * .03 * math.sin(t * 4) * swim); c.scale(s, s); lw = .045; c.set_line_join(cairo.LINE_JOIN_ROUND)
    if swim < .95: [(line(c, [(k, .0), (k + .01, .19)], .075, ink), line(c, [(k, .0), (k + .01, .19)], .035, q('F29A3C')), poly(c, [(k - .02, .20), (k + .15, .22), (k - .04, .22)]), fs47(c, q('F29A3C'), .035, ink)) for k in (-.10, .10)]
    path(c, ('M', -.50, -.26), ('C', -.46, .10, .36, .14, .40, -.16), ('C', .40, -.30, .26, -.34, .10, -.30), ('C', -.10, -.26, -.30, -.22, -.50, -.26), 'Z'); fs47(c, q('C9B79E'), lw, ink); path(c, ('M', -.30, -.20), ('C', -.20, .02, .16, .02, .20, -.18), ('C', .06, -.26, -.14, -.26, -.30, -.20), 'Z'); fs47(c, q('A08A70'), lw * .9, ink)
    c.save(); c.translate(.30, -.52); c.scale(1 if look >= 0 else -1, 1); line(c, [(-.02 if look >= 0 else .02, .24), (0, .04)], .20, ink); line(c, [(-.02 if look >= 0 else .02, .24), (0, .04)], .12, q('FBF6EA')); c.new_path(); c.arc(0, 0, .155, 0, 7); fs47(c, q('2F8A62'), lw, ink); path(c, ('M', .12, -.03), ('C', .24, -.04, .32, .0, .33, .035), ('C', .26, .07, .18, .06, .12, .05), 'Z'); fs47(c, q('F2C23C'), lw * .8, ink); c.new_path(); c.arc(.045, -.035, .040, 0, 7); fs47(c, (1, 1, 1), .02, ink); c.new_path(); c.arc(.055, -.030, .018, 0, 7); fillc(c, ink); c.restore(); c.restore()
def creek47(c, t, flow, look=0.0, lit=.80):
    """The creek behind his house. flow: 1 as always, 0 nothing at all."""
    sky47(c, 'night', 700); [fir47(c, x, 700 + 10 * (i % 2), s, .10 * (-1) ** i, lit * .8, i, '24564C') for i, (x, s) in enumerate(((60, 330), (190, 280), (900, 300), (1030, 350)))]; house47(c, 700, 690, 300, t, .15, 'him', lit, .25)
    c.rectangle(-100, 680, 1300, 1400); lgrad(c, 0, 680, 0, 1500, ((0, mt('4E8A5A', lit)), (1, mt('274A48', lit)))); c.fill(); L_ = lambda v: (lerp(500, -70, v ** 1.15) + 26 * math.sin(v * 9) * min(1, v * 5), lerp(690, 2160, v)); R_ = lambda v: (lerp(536, 1130, v ** 1.15) + 22 * math.sin(v * 8 + 2) * min(1, v * 5), lerp(690, 2160, v)); V = [i / 24 for i in range(25)]; bed = [L_(v) for v in V] + [R_(v) for v in reversed(V)]; poly(c, bed); c.set_line_join(cairo.LINE_JOIN_ROUND); fs47(c, mt('6A5648', lit), 20, mink(lit)); c.save(); poly(c, bed); c.clip(); R = random.Random(7)
    st = sorted([(R.random() ** .8, R.uniform(-.92, .92), R.uniform(.6, 1.3), i) for i in range(46)]); 
    for v, u, z, i in st: a, b = L_(v), R_(v); x = (a[0] + b[0]) / 2 + u * (b[0] - a[0]) / 2; r = (14 + 62 * v) * z; oval(c, x, a[1], r, r * .56); fs47(c, mt(('A8A0B0', '8E8698', 'BDB4C0')[i % 3], lit), 7 + 4 * v, mink(lit)); oval(c, x - r * .25, a[1] - r * .18, r * .4, r * .14); fillc(c, (1, 1, 1), .18)
    if flow > .02:
        P_ = [(lerp((L_(v)[0] + R_(v)[0]) / 2, L_(v)[0], .25 + .75 * flow), L_(v)[1]) for v in V] + [(lerp((L_(v)[0] + R_(v)[0]) / 2, R_(v)[0], .25 + .75 * flow), R_(v)[1]) for v in reversed(V)]; poly(c, P_); lgrad(c, 0, 700, 0, 1700, ((0, mt('6AA8D8', lit), .96 * flow), (1, mt('3A78B4', lit), .96 * flow))); c.fill(); [line(c, [(x + 12 * math.sin(j + t * 6), y + 26 * j * (.4 + v)) for j in range(4)], 5 + 7 * v, rgb('DDF4FF'), .6 * flow) for v, u in [((R.random() + t * .55) % 1, R.uniform(-.85, .85)) for _ in range(38)] for a, b in [(L_(v), R_(v))] for x, y in [((a[0] + b[0]) / 2 + u * flow * (b[0] - a[0]) / 2, a[1])]]
    else: [(oval(c, x, y, w, w * .28), fillc(c, mt('5A98C8', lit), .8)) for x, y, w in ((520, 1010, 60), (640, 1180, 84), (400, 1110, 50))]
    c.restore(); [(c.new_path(), [(c.new_sub_path(), c.arc(X + dx, 706 + dy, r, 0, 7)) for dx, dy, r in ((-36, 4, 30), (0, -12, 38), (36, 6, 28))], c.set_fill_rule(cairo.FILL_RULE_WINDING), fillc(c, mt('2F6E50', lit))) for X in (452, 590)]; duck47(c, 545, lerp(1120, 1080, flow), 300, t, flow, look, lit + .1)
# ---------------- the gym ----------------
GYMY = 1120
def _gym47(c, w=1700, h=2100):
    c.rectangle(0, 0, w, h); lgrad(c, 0, 0, 0, 1200, ((0, 'F6E6C2'), (1, 'EED8AE'))); c.fill(); [line(c, [(0, y), (w, y)], 4, rgb('C8AE82'), .35) for y in range(60, 1180, 46)]; [line(c, [(x + (43 if j % 2 else 0), 60 + 46 * j), (x + (43 if j % 2 else 0), 106 + 46 * j)], 4, rgb('C8AE82'), .35) for j in range(24) for x in range(0, w, 86)]
    c.rectangle(0, 900, w, 90); fillc(c, '3E7FC0'); c.rectangle(0, 990, w, 26); fillc(c, 'F6B83A'); line(c, [(0, 900), (w, 900)], 9, INK); line(c, [(0, 1016), (w, 1016)], 9, INK)
def gym47(c, t, th=0.0, sun=1.0, pic=None, hoop=True, people=None, front=None, ball=None, ropes=True, picx=548, picy=430, pics=318, door=0.0, cots=True, banner=True):
    """The school gym, from a camera that is screwed to the gym. th: well."""
    put47(c, once47('gym', 1700, 2100, _gym47), -310, -60)
    for i, x in enumerate((-40, 330, 700, 1070)): c.rectangle(x - 130, 30, 260, 180); lgrad(c, 0, 30, 0, 210, ((0, 'A6DCFA'), (1, 'FFF3D0'))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(16); c.stroke(); [line(c, [(x - 130 + 65 * j, 30), (x - 130 + 65 * j, 210)], 8, INK) for j in (1, 2, 3)]; poly(c, [(x - 130, 210), (x + 130, 210), (x + 520, 1500), (x + 60, 1500)]); lgrad(c, 0, 210, 0, 1300, ((0, 'FFF6D8', .30 * sun), (1, 'FFF6D8', 0))); c.fill()
    if banner: rr(c, 610, 262, 400, 96, 10); fs47(c, '3E7FC0', 11, INK); text(c, 'GO OTTERS', 810, 330, 60, PAPER)
    c.rectangle(-400, GYMY, 1900, 1200); lgrad(c, 0, GYMY, 0, GYMY + 640, ((0, 'F2BE78'), (1, 'C98A4C'))); c.fill(); [line(c, [(-400, GYMY + 34 + 40 * i + 5 * i * i), (1500, GYMY + 34 + 40 * i + 5 * i * i)], 5, INK, .16) for i in range(12)]; line(c, [(-400, GYMY), (1500, GYMY)], 12, INK); oval(c, 540, GYMY + 250, 420, 100); st47(c, PAPER, 16, .85); line(c, [(-400, GYMY + 150), (1500, GYMY + 150)], 15, rgb('D8443E'), .75)
    if hoop:
        rr(c, 26, 420, 250, 170, 10); fs47(c, 'FFFFFF', 13, INK); c.rectangle(106, 480, 92, 74); st47(c, 'E8553A', 9); oval(c, 151, 590, 62, 13); st47(c, INK, 21); oval(c, 151, 590, 62, 13); st47(c, 'E8553A', 11)
        with Plumb(c, 151, 590, th): [line(c, [(151 + 60 * u, 596), (151 + 34 * u, 690)], 6, (1, 1, 1)) for u in (-1, -.5, 0, .5, 1)]; [line(c, [(151 - (56 - 9 * j), 612 + 24 * j), (151 + (56 - 9 * j), 612 + 24 * j)], 5, (1, 1, 1)) for j in range(4)]
    if ropes:
        for x in (1046, 1112):
            with Plumb(c, x, -40, th): line(c, [(x, -40), (x, 1010)], 27, INK); line(c, [(x, -40), (x, 1010)], 15, rgb('D8B070')); oval(c, x, 1016, 22, 26); fs47(c, 'D8B070', 10, INK)
    if door > .01 or door < 0: rr(c, 60, 700, 230, 424, 10); fs47(c, 'D8443E' if door < 0 else (.99, .97, .86), 14, INK)
    if pic is not None: pk = dict(pic); r = pk.pop('rot', None); prud47(c, picx, picy, pics, t, rot=(-th if r is None else r), lit=1.0, **pk); nail47(c, picx, picy, 17)
    if cots: [cot47(c, x, y, w, col) for x, y, w, col in ((150, 1200, 250, '7AB0D8'), (900, 1190, 240, 'E8886A'))]
    if people: people(c)
    if ball is not None: ball47(c, ball, GYMY + 216, 50, ball / 50.0, 1.0, 'basket')
    if front: front(c)
def cot47(c, x, y, w, col='7AB0D8'): [line(c, [(x + k * w * .40, y - 50), (x - k * w * .30, y + 14)], 15, INK) for k in (-1, 1)]; rr(c, x - w / 2, y - 78, w, 34, 14); fs47(c, 'F4EEF6', 11, INK); path(c, ('M', x - w * .30, y - 46), ('C', x - w * .30, y - 104, x + w * .1, y - 96, x + w * .44, y - 92), ('L', x + w * .48, y - 40), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fs47(c, col, 11, INK)
def blanketed47(c, x, y, s, seed, t=0.0, col='E8886A', kid=False, sit_=False, lit=1.0, **face):
    """A neighbor in a blanket. x, y: the ground; s: height."""
    ink = mink(lit); r = s * (.150 if kid else .118); hy = y - s * (.62 if sit_ else .86); [(rr(c, x + k * s * .06 - s * .045, y - s * .05, s * .09, s * .055, s * .02), fs47(c, mt('FBF3E2', lit), s * .02, ink)) for k in (-1, 1)]; path(c, ('M', x - s * .19, y - s * .03), ('C', x - s * .21, y - s * .30, x - s * .19, hy + r * 1.1, x - s * .05, hy + r * .78), ('L', x + s * .05, hy + r * .78), ('C', x + s * .19, hy + r * 1.1, x + s * .21, y - s * .30, x + s * .19, y - s * .03), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fs47(c, mt(col, lit), s * .024, ink); path(c, ('M', x - s * .05, hy + r * .9), ('C', x + s * .01, y - s * .4, x + s * .03, y - s * .2, x + s * .02, y - s * .04)); st47(c, ink, s * .016, .6); face26(c, x, hy, r, seed, kid, lit=lit, **face)

# ---------------- a few more ----------------
def tool47(c, x, y, s, lit=1.0):
    """A hand plane: it makes a door smaller."""
    ink = mink(lit); rr(c, x - s * .60, y - s * .24, s * 1.2, s * .24, s * .04); fs47(c, mt('8A5636', lit), s * .05, ink); poly(c, [(x - s * .05, y - s * .24), (x + s * .12, y - s * .62), (x + s * .22, y - s * .58), (x + s * .08, y - s * .24)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fs47(c, mt('C9D0E0', lit), s * .045, ink); c.new_path(); c.arc(x - s * .40, y - s * .32, s * .11, 0, 7); fs47(c, mt('C27A4C', lit), s * .045, ink); rr(c, x + s * .30, y - s * .50, s * .14, s * .28, s * .05); fs47(c, mt('C27A4C', lit), s * .045, ink)
def gutter47(c, t, u):
    """The very last drop of three days."""
    sky47(c, 'night', 1500); lit = .82; ink = mink(lit); glow(c, 850, 720, 250, rgb('C8D4FF'), .45); c.new_path(); c.arc(850, 720, 74, 0, 7); fs47(c, 'E8ECFF', 9, ink); [(c.new_path(), c.arc(850 + a, 720 + b, r, 0, 7), fillc(c, 'BEC6EC')) for a, b, r in ((-24, -18, 15), (22, 10, 20), (-14, 30, 10))]; [(path(c, ('M', x0, y0), ('C', x0 + w * .1, y0 - 46, x0 + w * .3, y0 - 60, x0 + w * .42, y0 - 34), ('C', x0 + w * .5, y0 - 80, x0 + w * .78, y0 - 70, x0 + w * .80, y0 - 26), ('C', x0 + w * .95, y0 - 30, x0 + w, y0 - 8, x0 + w, y0), 'Z'), fillc(c, '4A5A92', .92)) for x0, y0, w in ((640 - 40 * u, 800, 330), (-80 - 26 * u, 700, 420))]; poly(c, [(-60, 260), (1140, 260), (1140, 470), (-60, 470)]); fs47(c, mt('3F6E9A', lit), 15, ink); [line(c, [(x, 270), (x, 460)], 6, ink, .3) for x in range(-20, 1140, 90)]; rr(c, -60, 456, 1200, 74, 30); fs47(c, mt('FBF3E2', lit), 15, ink); line(c, [(-40, 478), (1120, 478)], 8, (1, 1, 1), .5)
    fall = ramp(u, .55, .98); y = lerp(560, 1130, fall ** 2); k = ease(ramp(u, .0, .5)); s = 30 * k + 4
    c.rectangle(-60, 1140, 1200, 900); fillc(c, mt('2A4A4E', lit)); oval(c, 540, 1190, 430, 66); lgrad(c, 0, 1130, 0, 1260, ((0, '3A5AA0'), (1, '1E2E66'))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(12); c.stroke(); [(c.new_path(), c.arc(540 + dx, 1190 + dy, 3, 0, 7), fillc(c, (1, 1, 1), .8)) for dx, dy in ((-220, 6), (-90, -24), (140, 14))]; w_ = math.exp(-max(0, u - .98) * 2.2) * (u > .98); oval(c, 750 + 26 * w_ * math.sin(t * 26), 1188, 74 + 10 * w_ * math.sin(t * 19), 17); fillc(c, 'E8ECFF', .85)
    if fall < 1: path(c, ('M', 540, y - s * 1.9), ('C', 540 + s * .3, y - s * .9, 540 + s, y - s * .3, 540 + s, y + s * .3), ('C', 540 + s, y + s * 1.25, 540 - s, y + s * 1.25, 540 - s, y + s * .3), ('C', 540 - s, y - s * .3, 540 - s * .3, y - s * .9, 540, y - s * 1.9), 'Z'); fs47(c, 'A6E0FA', 8, ink); c.new_path(); c.arc(540 - s * .3, y + s * .2, s * .2, 0, 7); fillc(c, (1, 1, 1), .9)
    else: [(oval(c, 540, 1180, 40 + 330 * v, (40 + 330 * v) * .16), st47(c, 'CFF0FF', 9 * (1 - v) + 1, 1 - v)) for v in [clamp((u - .98 - .16 * i) / .8) for i in range(3)] if 0 < v < 1]
def way47(c, t, k, zone=1.0, people=8):
    """The hill from the front: what will come down is red, the way out of it is green, first to the side and then up. k: how far they have come."""
    sky47(c, 'night', 800); lit = .80; ink = mink(lit); H_ = lambda x: 650 - 160 * math.cos((x - 660) / 420) + .00016 * (x - 660) ** 2; X = range(-60, 1161, 20); poly(c, [(x, H_(x)) for x in X] + [(1160, 2100), (-60, 2100)]); lgrad(c, 0, 480, 0, 1500, ((0, mt('6AA85E', lit)), (.6, mt('3E7A56', lit)), (1, mt('24504A', lit)))); c.fill(); line(c, [(x, H_(x)) for x in X], 14, ink); [line(c, [(x, H_(x) + 90 + 100 * j + 14 * math.sin(x * .011 + j)) for x in X], 6, mt('8AC47A', lit), .22) for j in range(9)]
    Z = (('M', 300, 600), ('C', 240, 760, 150, 900, 90, 1140), ('C', 60, 1300, 40, 1500, 20, 1700), ('L', 700, 1700), ('C', 690, 1480, 660, 1240, 620, 1080), ('C', 580, 900, 520, 720, 470, 566), ('C', 420, 540, 340, 550, 300, 600), 'Z')
    if zone > .02: path(c, *Z); fillc(c, 'E8364A', .50 * zone); c.save(); path(c, *Z); c.clip(); [line(c, [(x, 400), (x - 560, 1800)], 17, rgb('FF6A6A'), .45 * zone) for x in range(100, 1500, 84)]; c.restore(); path(c, *Z); c.set_dash([30, 22], -t * 30); st47(c, 'FF8A8A', 10, zone); c.set_dash([])
    house47(c, 210, 1080, 190, t, .10, 'red', lit, .9); house47(c, 392, 1110, 200, t, .16, 'him', lit, .9); house47(c, 560, 1140, 180, t, .12, 'blue', lit, .9)
    sx, sy = 860, H_(860) + 14; c.save(); c.translate(sx, sy); rr(c, -120, -120, 240, 126, 6); fs47(c, mt('E8A06A', lit), 10, ink); poly(c, [(-60, -120), (0, -178), (60, -120)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fs47(c, mt('C8664A', lit), 10, ink); [(rr(c, x, -92, 32, 40, 4), fs47(c, 'FFDD8A', 6, ink)) for x in (-104, -60, 28, 72)]; rr(c, -18, -56, 36, 62, 4); fs47(c, mt('7A3E34', lit), 7, ink); line(c, [(0, -178), (0, -250)], 9, ink); poly(c, [(0, -250), (62, -232), (0, -212)]); fs47(c, 'F0283C', 7, ink); text(c, 'SCHOOL', 0, -98 + 6, 0.1, PAPER); c.restore()
    cu = lambda q, P_: tuple(sum(math.comb(3, i) * (1 - q) ** (3 - i) * q ** i * p[m] for i, p in enumerate(P_)) for m in (0, 1)); W1, W2 = ((420, 1140), (560, 1200), (760, 1200), (850, 1100)), ((850, 1100), (940, 1000), (930, 820), (sx + 6, sy + 30)); at = lambda q: cu(min(1, q * 2), W1) if q < .5 else cu(min(1, q * 2 - 1), W2); n = max(2, int(40 * clamp(k * 1.25))); Q = [at(i / 40) for i in range(n + 1)]
    for w, col in ((48, INK), (28, rgb('39C46D'))): line(c, Q, w, col)
    a = math.atan2(Q[-1][1] - Q[-2][1], Q[-1][0] - Q[-2][0]); c.save(); c.translate(*Q[-1]); c.rotate(a); poly(c, [(-8, -46), (70, 0), (-8, 46)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fs47(c, '39C46D', 13, INK); c.restore()
    for i in range(people): v = k * 1.05 - .055 * i; (glow(c, *at(clamp(v)), 40, rgb('FFE9A8'), .9), oval(c, *at(clamp(v)), 11, 11), fs47(c, 'FFF3C8', 5, INK)) if .02 < v < .97 else None
def coach47(c, x, y, s, t, hands, lean=0.0, facing=1, look=(0, 0), mood='happy', blink=0.0):
    """He looks after the gym."""
    return folk26(c, x, y, s, 11, hands=hands, lean=lean, facing=facing, shirt='D8443E', pants='3A4468', look=look, mood=mood, blink=blink)
def faces47(c, t, blink=0.0, look=(0, -.2)):
    """What Prudence sees: all of them."""
    R = random.Random(9); K_ = ('E8886A', '7AB0D8', '9CC48A', 'F2C65A', 'B89AD8')
    for j, (y, r, n) in enumerate(((760, 66, 7), (930, 84, 6), (1140, 108, 5))):
        for i in range(n): x = 540 + (i - (n - 1) / 2) * (1180 / n) + (20 if j % 2 else -10); kid = (i * 3 + j) % 4 == 1; yy = y + (46 if kid else 0) + 6 * math.sin(i * 2.1); (None if (j == 2 and i == 2) else (path(c, ('M', x - r * 1.5, yy + r * 9), ('C', x - r * 1.6, yy + r * 1.8, x - r * .9, yy + r * 1.0, x, yy + r * .9), ('C', x + r * .9, yy + r * 1.0, x + r * 1.6, yy + r * 1.8, x + r * 1.5, yy + r * 9), 'Z'), fs47(c, K_[(i + j * 2) % 5], r * .10, INK), face26(c, x, yy, r, 30 + j * 10 + i, kid, 'worry', look, 1, blink)))
