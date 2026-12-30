"""Set pieces for Night 48 (a bat in the bedroom, and who is scared of whom). The bat (`bat48`) is one fuzzy ball with ears, wings and a lot of face: pinned to a window, wrapped in its wings, flying, with a roll of tape, or pointing at somebody; its right ear (on the picture's right) has a bite in it from the first frame on (`notch`). The bite is always the same three teeth (`BITE48`), wherever it is: in the ear, in the leaf of a peach that he dreams about, in two real peaches (`bitten48` takes it out of any drawing). A dream (`dream48`) and the same picture for real (`truth48`). The bedroom from his side (`win48`: the window with a branch of peaches in front of it) and from the bat's side (`bed48`: him in bed), in four kinds of light, with a ceiling fan (`fan48`). A cardboard box from outside, from inside and under a lot of tape (`box48`, `inbox48`, `flat48`). Leather gloves, a magnifying glass, a police photo, a lady from the health department (`ms48`), two people who sit on a bed with their backs to us (`backs48`)."""
import rig
from assets import *
from assets_moose import path, flip_x, mt, mink
from assets_ice import lgrad, soft, rays, sun_
from assets_ski import cross_, tick_
from assets_cave import soundword
from assets_sea import pill
from assets_roof import view
from assets_tide import foot29
from assets_ash import darkarm39
from assets_shell import lamp46
from runstory import bow, RIB

def q48(v): return rgb(v) if isinstance(v, str) else v
def fs48(c, col, lw, ink=INK): c.set_line_join(cairo.LINE_JOIN_ROUND); rig.fill_stroke(c, q48(col), lw, q48(ink))
def st48(c, col, lw, a=1.0): c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(*q48(col), a); c.set_line_width(lw); c.stroke()
_c48 = {}
def once48(key, w, h, fn, alpha=True):
    if key not in _c48: s, c = surface(w, h, alpha); fn(c); _c48[key] = s
    return _c48[key]
def put48(c, s, x=0, y=0, k=1.0, a=1.0): c.save(); c.translate(x, y); c.scale(k, k); c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint() if a > .998 else c.paint_with_alpha(a); c.restore()
# ---------------- the bite: always the same three teeth, and the last one is a little smaller ----------------
BITE48 = ((-.62, .06, .44), (.02, -.10, .46), (.60, .10, .32))
def bitten48(c, draw, shape, x, y, r, rot, lw, ink, flesh=None):
    """draw(c) paints a thing, shape(c) lays its outline as a path; then the three teeth take their piece out of it at x, y (r: how big, rot: which way)."""
    P = [(x + r * (a * math.cos(rot) - b * math.sin(rot)), y + r * (a * math.sin(rot) + b * math.cos(rot)), r * q) for a, b, q in BITE48]
    c.push_group(); draw(c); c.save(); shape(c); c.clip()
    if flesh: [(c.new_path(), c.arc(X, Y, R_ + lw * 2.6, 0, 7), c.set_source_rgb(*flesh), c.fill()) for X, Y, R_ in P]
    [(c.new_path(), c.arc(X, Y, R_ + lw, 0, 7), c.set_source_rgb(*ink), c.fill()) for X, Y, R_ in P]; c.restore(); c.set_operator(cairo.OPERATOR_DEST_OUT)
    [(c.new_path(), c.arc(X, Y, R_, 0, 7), c.set_source_rgba(0, 0, 0, 1), c.fill()) for X, Y, R_ in P + [(x + r * 1.16 * math.sin(rot), y - r * 1.16 * math.cos(rot), r * 1.08)]]; c.set_operator(cairo.OPERATOR_OVER); c.pop_group_to_source(); c.paint()      # the last circle: nothing is left hanging in the air
# ---------------- the bat ----------------
FUR48, FURL48, WING48, WINL48 = 'B9743F', 'E2AC72', '5E3B44', '8C5A5A'
def fuzz48(c, rx, ry, n=44, k=.055, seed=1):
    """A round thing with hair on it (a path)."""
    R = random.Random(seed); c.new_path()
    for i in range(n):
        a, b = 2 * math.pi * i / n, 2 * math.pi * (i + .62) / n; j = 1 + k * R.uniform(.55, 1.35); (c.move_to if i == 0 else c.line_to)(rx * math.cos(a), ry * math.sin(a)); c.line_to(rx * j * math.cos(b), ry * j * math.sin(b))
    c.close_path()
EAR48 = [('M', -.27, .16), ('C', -.33, -.22, -.17, -.66, .03, -.84), ('C', .20, -.66, .36, -.20, .27, .16), 'Z']
def ear48(c, k, lit, ink, lw, bite=0, turn=0.0, col=None, inner=None, vein=False):
    """k: 1 the ear on the picture's right, -1 the other one. Also the leaves of the peach (col, vein)."""
    q = lambda v: mt(v, lit); c.save(); c.translate(k * .56, -.72); c.rotate(k * (.34 + turn)); shape = lambda g: path(g, *EAR48)
    def ear(g):
        shape(g); fs48(g, q(col or WING48), lw, ink); g.save(); g.translate(0, .02); g.scale(.56, .66); shape(g); g.restore(); fillc(g, q(inner or 'D98A7C'), .9)
        if vein: line(g, [(0, .12), (.03, -.62)], lw * .7, ink, .55); [line(g, [(.01, y), (m * .13, y - .12)], lw * .5, ink, .45) for y in (-.1, -.3) for m in (-1, 1)]
    if bite: bitten48(c, ear, shape, .10, -.60, .31, .20, lw * .62, ink)
    else: ear(c)
    c.restore()
def wing48(c, k, a, lit, ink, lw, open_=1.0):
    """One spread wing. a: how far it is lifted; open_: 0 shut to 1 wide."""
    q = lambda v: mt(v, lit); sx, sy = k * .74, .05; rot = lambda x, y: (sx + k * ((x * math.cos(a) + y * math.sin(a)) * lerp(.35, 1, open_)), sy + (-x * math.sin(a) + y * math.cos(a))); W_ = rot(.80, -.66); T_ = [rot(2.00, -.52), rot(1.86, .46), rot(1.12, .98)]; hip = (k * .40, .86); mid = lambda A, B, d: ((A[0] + B[0]) / 2 + (W_[0] - (A[0] + B[0]) / 2) * d, (A[1] + B[1]) / 2 + (W_[1] - (A[1] + B[1]) / 2) * d)
    c.new_path(); c.move_to(sx, sy); c.line_to(*W_); m = mid(W_, T_[0], 0); c.line_to(*T_[0]); prev = T_[0]
    for P_ in (T_[1], T_[2], hip): m = mid(prev, P_, .36); c.curve_to(lerp(prev[0], m[0], .8), lerp(prev[1], m[1], .8), lerp(P_[0], m[0], .8), lerp(P_[1], m[1], .8), *P_); prev = P_
    c.close_path(); fs48(c, q(WINL48), lw, ink); [line(c, [W_, P_], lw * 1.5, ink) for P_ in T_]; [line(c, [W_, P_], lw * .75, q(WING48)) for P_ in T_]; line(c, [(sx - k * .1, sy), W_], lw * 3.2, ink); line(c, [(sx - k * .1, sy), W_], lw * 1.7, q(WING48)); tx, ty = W_[0] - k * .02, W_[1] - .16; line(c, [W_, (tx, ty), (tx + k * .10, ty - .05)], lw * 1.5, ink)
def arm48(c, k, to, lit, ink, lw, elbow=1, point=False):
    """A wing used as an arm: a thin arm with skin under it. to: where the hand is."""
    q = lambda v: mt(v, lit); S_ = (k * .72, .18); E_ = joint(*S_, *to, .62, .62, elbow * k); path(c, ('M', *S_), ('L', *E_), ('L', *to), ('C', lerp(to[0], k * .5, .35), to[1] + .42, k * .75, .78, k * .42, .84), 'Z'); fs48(c, q(WINL48), lw, ink); line(c, [S_, E_, to], lw * 2.9, ink); line(c, [S_, E_, to], lw * 1.5, q(WING48)); d = math.atan2(to[1] - E_[1], to[0] - E_[0]) if not point else -.10; [line(c, [to, (to[0] + .15 * math.cos(d + b), to[1] + .15 * math.sin(d + b))], lw * 1.25, ink) for b in (-.7, 0, .7)] if not point else (line(c, [to, (to[0] + .40 * math.cos(d), to[1] + .40 * math.sin(d))], lw * 3.4, ink), line(c, [to, (to[0] + .38 * math.cos(d), to[1] + .38 * math.sin(d))], lw * 1.7, q(WING48)), [line(c, [to, (to[0] + .13 * math.cos(d + b), to[1] + .13 * math.sin(d + b))], lw * 2.2, ink) for b in (1.5, 2.3)])
def bat48(c, x, y, s, t=0.0, lit=1.0, wings='fold', wa=(0, 0), open_=1.0, hands=None, look=(0, 0), wide=0.0, lid=0.0, brow=None, mouth='flat', talk=0.0, blink=0.0, notch=1, ear=0.0, feet=True, sweat=0.0, shiver=0.0, tilt=0.0, rim=None, elbows=(1, 1), eyeglow=0.0, tears=0.0, point=False):
    """x, y: its middle; s: its radius. wings: 'fold' (wrapped in them), 'spread' (wa: how far each is lifted), 'arms' (hands: two places, or None for a folded one). wide: 0 calm to 1 terrified. mouth: flat, o, wob, smile, teeth."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = .062; c.save(); c.translate(x + shiver * s * .02 * math.sin(t * 61), y + shiver * s * .012 * math.sin(t * 47)); c.rotate(tilt); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if wings == 'spread': [wing48(c, k, wa[i], lit, ink, lw, open_) for i, k in enumerate((-1, 1))]
    if feet: [([line(c, [(k * .24, .90), (k * .24 + d, 1.16)], lw * 1.9, ink) for d in (-.09, 0, .09)], [line(c, [(k * .24, .90), (k * .24 + d, 1.13)], lw * .8, q('C98A6A')) for d in (-.09, 0, .09)]) for k in (-1, 1)]
    ear48(c, -1, lit, ink, lw, 0, ear); ear48(c, 1, lit, ink, lw, notch, ear)
    if wings == 'arms' and hands: [arm48(c, k, h, lit, ink, lw, elbows[i]) for i, (k, h) in enumerate(zip((-1, 1), hands)) if h and h[1] < .1 and not (point and k > 0)]
    fuzz48(c, 1.0, .98); fs48(c, q(FUR48), lw, ink); c.save(); fuzz48(c, 1.0, .98); c.clip(); soft(c, .30, .55, 1.0, .8, q('7A4630'), .55); oval(c, -.02, .30, .66, .62); fillc(c, q(FURL48), .55)
    R = random.Random(4); [line(c, [(a, b), (a + .03 * math.sin(i), b + .10)], .022, q('8A5230'), .55) for i in range(26) for a, b in [(R.uniform(-.85, .85), R.uniform(-.85, .85))] if a * a + b * b < .8 and not (abs(a) < .55 and -.35 < b < .5)]
    if rim: c.new_path(); c.arc(0, 0, .97, -2.5, -.6); st48(c, rim, .06, .8)
    c.restore(); lx, ly = look[0] * .085, look[1] * .075
    # face
    for k in (-1, 1):
        ex, ey = k * .335, -.10; rx, ry = .215 + .045 * wide, .235 + .07 * wide
        if eyeglow > .02: glow(c, ex, ey, .75, rgb('FFF0B0'), .55 * eyeglow)
        if blink > .5: line(c, [(ex - .19, ey + .03), (ex + .19, ey + .03)], lw * 1.1, ink); continue
        oval(c, ex, ey, rx, ry); fs48(c, mix(mt('FFFDF2', min(1, lit + .30)), rgb('FFF6C8'), eyeglow), lw * .95, ink); c.save(); oval(c, ex, ey, rx, ry); c.clip(); p = lerp(.115, .062, wide); c.new_path(); c.arc(ex + lx * (1 + .4 * wide), ey + ly * (1 + .4 * wide), p, 0, 7); fillc(c, ink); c.new_path(); c.arc(ex + lx * (1 + .4 * wide) + p * .35, ey + ly - p * .4, p * .32, 0, 7); fillc(c, (1, 1, 1))
        if lid > .02: c.rectangle(ex - .4, ey - .5, .8, .5 - ry + 2 * ry * lid); fillc(c, q('A2622F')); line(c, [(ex - .3, ey - ry + 2 * ry * lid), (ex + .3, ey - ry + 2 * ry * lid)], lw * .9, ink)
        c.restore()
        if brow is not None: line(c, [(ex - k * .20, ey - ry - .10 + .11 * brow), (ex + k * .18, ey - ry - .10 - .09 * brow)], lw * 1.15, ink)
        if tears: path(c, ('M', ex + k * .10, ey + ry), ('C', ex + k * .22, ey + ry + .14, ex + k * .18, ey + ry + .30, ex + k * .10, ey + ry + .30), ('C', ex + k * .02, ey + ry + .30, ex, ey + ry + .14, ex + k * .10, ey + ry), 'Z'); fs48(c, q('9ADCF6'), lw * .6, ink)
    oval(c, 0, .26, .23, .165); fillc(c, q('F2CBA0')); path(c, ('M', -.105, .17), ('C', -.06, .11, .06, .11, .105, .17), ('C', .08, .26, .03, .285, 0, .285), ('C', -.03, .285, -.08, .26, -.105, .17), 'Z'); fs48(c, q('4A2A30'), lw * .5, ink); [(oval(c, k * .56, .24, .12, .075), fillc(c, q('E8705A'), .38)) for k in (-1, 1)]
    my = .43; o = talk
    if mouth == 'teeth': path(c, ('M', -.26, my - .05), ('C', -.12, my + .01, .12, my + .01, .26, my - .05), ('C', .22, my + .25, -.22, my + .25, -.26, my - .05), 'Z'); fs48(c, q('6A2434'), lw * .7, ink); [(poly(c, [(k * .13 - .032, my - .028), (k * .13 + .032, my - .028), (k * .13, my + .055)]), fs48(c, q('FFFFFF'), lw * .28, ink)) for k in (-1, 1)]
    elif mouth == 'o' or o > .08: oval(c, 0, my + .03, .075, .05 + .09 * (o if o > .08 else 1)); fs48(c, q('6A2434'), lw * .6, ink)
    elif mouth == 'wob': c.new_path(); c.move_to(-.17, my); [c.line_to(-.17 + .34 * i / 6, my + (.045 if i % 2 else -.012)) for i in range(1, 7)]; st48(c, ink, lw * .85)
    elif mouth == 'smile': c.new_path(); c.arc(0, my - .10, .16, .45, 2.7); st48(c, ink, lw * .85)
    elif mouth == 'sad': c.new_path(); c.arc(0, my + .13, .14, 3.6, 5.8); st48(c, ink, lw * .85)
    else: line(c, [(-.12, my), (.12, my)], lw * .85, ink)
    if mouth in ('flat', 'wob', 'sad') and o < .08: [(poly(c, [(k * .075 - .024, my + .005), (k * .075 + .024, my + .005), (k * .075, my + .065)]), fs48(c, q('FFFFFF'), lw * .24, ink)) for k in (-1, 1)]
    if wings == 'fold':
        for k in (-1, 1): path(c, *flip_x([('M', .97, -.22), ('C', 1.16, .22, 1.02, .84, .10, 1.02), ('C', .30, .86, .34, .74, .30, .60), ('C', .50, .56, .66, .40, .66, .22), ('C', .80, .16, .92, .0, .97, -.22), 'Z'], k)); fs48(c, q(WINL48 if k > 0 else WING48), lw, ink); line(c, [(k * .97, -.20), (k * 1.03, .20), (k * .90, .58), (k * .30, .96)], lw * .9, ink, .5)
    if wings == 'arms': [arm48(c, k, h, lit, ink, lw, elbows[i], point and k > 0) for i, (k, h) in enumerate(zip((-1, 1), hands or (None, None))) if h and (h[1] >= .1 or (point and k > 0))]
    if sweat > .02: [(path(c, ('M', X, Y - .15), ('C', X + .11, Y + .02, X + .08, Y + .12, X, Y + .12), ('C', X - .08, Y + .12, X - .11, Y + .02, X, Y - .15), 'Z'), fs48(c, q('9ADCF6'), lw * .6, ink)) for X, Y in ((-.86, -.52 + .30 * ((t * .9) % 1)), (.90, -.38 + .30 * ((t * .9 + .5) % 1)))]
    c.restore()
# ---------------- the peach ----------------
def peach48(c, x, y, s, lit=1.0, fuzzy=0.0, bite=0, leaves=2, leafbite=0, rot=0.0, stem=True, seed=2, face=False, rb=-.55, flipx=False):
    """x, y: its middle; s: its radius. fuzzy: 0 as from a tree, 1 as in his dream. leaves: 2 stand up like ears, 1 as usual. bite: how many bites are missing; leafbite: the bite is in the leaf on the right."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = .062; c.save(); c.translate(x, y); c.rotate(rot); c.scale(-s if flipx else s, s); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if stem and leaves < 2: path(c, ('M', .02, -.84), ('C', .02, -1.0, .10, -1.12, .20, -1.18)); st48(c, ink, .15); path(c, ('M', .02, -.84), ('C', .02, -1.0, .10, -1.12, .20, -1.18)); st48(c, q('7A4A2E'), .07)
    if leaves == 2: ear48(c, -1, lit, ink, lw, 0, 0, '6DBB58', '9BD87A', True); ear48(c, 1, lit, ink, lw, leafbite, 0, '6DBB58', '9BD87A', True)
    elif leaves == 1: c.save(); c.translate(.16, -1.02); c.rotate(1.15); c.scale(.95, .95); path(c, *EAR48); fs48(c, q('6DBB58'), lw, ink); line(c, [(0, .12), (.03, -.62)], lw * .7, ink, .5); c.restore()
    shape = (lambda g: fuzz48(g, 1.0, .98, 60, .06 * fuzzy, seed)) if fuzzy > .05 else (lambda g: path(g, ('M', 0, -.84), ('C', .50, -1.10, 1.06, -.66, 1.0, .02), ('C', .96, .62, .46, .98, 0, .97), ('C', -.46, .98, -.96, .62, -1.0, .02), ('C', -1.06, -.66, -.50, -1.10, 0, -.84), 'Z'))
    def fruit(g):
        shape(g); fs48(g, q('FFB866'), lw, ink); g.save(); shape(g); g.clip(); soft(g, .55, .20, .95, 1.1, q('EF5E50'), .80); soft(g, -.45, -.45, .55, .5, q('FFE9A8'), .85)
        path(g, ('M', .02, -.90), ('C', .34, -.45, .36, .42, .06, .98)); st48(g, q('C9483E'), .055, .75)
        if fuzzy > .05: R = random.Random(seed); [line(g, [(a, b), (a + .02, b + .09)], .020, q('FFF0D0'), .75) for a, b in [(R.uniform(-.9, .9), R.uniform(-.9, .9)) for _ in range(70)] if a * a + b * b < .82]
        g.restore()
    if bite: bitten48(c, fruit, shape, .80, -.52, .46, rb + 1.25, lw * .62, ink, q('FFF1C2'))
    else: fruit(c)
    c.restore()
# ---------------- a box ----------------
def eyes48(c, x, y, r, look=(0, 0), wide=1.0, blink=0.0):
    """What one sees of it through two air holes."""
    for k in (-1, 1):
        ex = x + k * r * 1.55; c.new_path(); c.arc(ex, y, r, 0, 7); c.save(); c.clip_preserve(); fillc(c, (.10, .06, .08))
        if blink < .5: c.new_path(); c.arc(ex, y, r * 1.05, 0, 7); fillc(c, 'FFFDF2'); c.new_path(); c.arc(ex + look[0] * r * .4, y + look[1] * r * .35, r * lerp(.55, .30, wide), 0, 7); fillc(c, INK); c.new_path(); c.arc(ex + look[0] * r * .4 + r * .12, y + look[1] * r * .35 - r * .12, r * .10, 0, 7); fillc(c, (1, 1, 1))
        c.restore(); c.new_path(); c.arc(ex, y, r, 0, 7); st48(c, INK, r * .22)
def tape48(c, a, b, w, lit=1.0, col='F1E2B0', al=.94, k=1.0):
    """A strip of tape from a to b."""
    b = (lerp(a[0], b[0], k), lerp(a[1], b[1], k)); d = math.atan2(b[1] - a[1], b[0] - a[0]); L_ = math.hypot(b[0] - a[0], b[1] - a[1]); c.save(); c.translate(*a); c.rotate(d); n = 5; c.new_path(); c.move_to(0, -w / 2); [c.line_to(-(w * .10) * (i % 2), -w / 2 + w * i / n) for i in range(1, n + 1)]; c.line_to(L_, w / 2); [c.line_to(L_ + (w * .10) * (i % 2), w / 2 - w * i / n) for i in range(1, n + 1)]; c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(*mt(col, lit), al); c.fill_preserve(); c.set_source_rgb(*mink(lit)); c.set_line_width(w * .13); c.stroke(); line(c, [(w * .3, -w * .18), (L_ - w * .3, -w * .18)], w * .08, (1, 1, 1), .55 * lit); c.restore()
def box48(c, x, y, s, t=0.0, lit=1.0, eyes=None, look=(0, 0), wide=1.0, blink=0.0, tapes=3, bowed=0.0, label=True, rot=0.0, lid=0.0, holes=True, part=None, flaps=True):
    """The box from the front. x, y: the ground under its middle; s: how wide it is. eyes: somebody looks out of two of the holes. lid: 0 shut to 1 open. part: 'back' is what lies behind somebody who looks out of the open box, 'front' the rest."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = s * .030; h = s * .74; c.save(); c.translate(x, y); c.rotate(rot); c.set_line_join(cairo.LINE_JOIN_ROUND); d = s * .17; b = lid
    if lid > .02 and part != 'front': poly(c, [(-s * .42, -h - d), (-s * .46, -h - d - s * .30 * b), (s * .46, -h - d - s * .30 * b), (s * .42, -h - d)]); fs48(c, q('EFC184'), lw, ink); poly(c, [(-s * .5, -h), (-s * .42, -h - d), (s * .42, -h - d), (s * .5, -h)]); fs48(c, q('5A3626'), lw, ink)
    if part == 'back': c.restore(); return
    poly(c, [(-s * .5, 0), (-s * .5, -h), (s * .5, -h), (s * .5, 0)]); fs48(c, q('D9A262'), lw, ink)
    if lid <= .02: poly(c, [(-s * .5, -h), (-s * .42, -h - d), (s * .42, -h - d), (s * .5, -h)]); fs48(c, q('EFC184'), lw, ink)
    elif flaps: [(poly(c, [(k * s * .5, -h), (k * s * .42, -h - d), (k * (s * .42 + s * .26 * b), -h - d + s * .02), (k * (s * .5 + s * .26 * b), -h + s * .06)]), fs48(c, q('EFC184'), lw, ink)) for k in (-1, 1)]
    line(c, [(-s * .46, -s * .05), (s * .46, -s * .05)], lw * .5, ink, .16)
    if label: rr(c, -s * .41, -s * .30, s * .52, s * .20, s * .02); c.set_source_rgba(*q('B5763C'), .55); c.fill(); text(c, 'PACKING', -s * .15, -s * .212, s * .085, mix(q('5E3420'), ink, .15)); text(c, 'TAPE', -s * .15, -s * .128, s * .085, mix(q('5E3420'), ink, .15)); [(poly(c, [(X, -s * .30), (X + s * .05, -s * .225), (X - s * .05, -s * .225)]), fillc(c, q('8A5230')), line(c, [(X, -s * .23), (X, -s * .13)], lw * .9, q('8A5230'))) for X in (s * .25, s * .36)]
    if holes:
        for i in range(4):
            hx = -s * .27 + s * .18 * i
            if not (eyes and i in (1, 2)): c.new_path(); c.arc(hx, -h * .70, s * .036, 0, 7); fs48(c, (.10, .06, .08), lw * .5, ink)
        if eyes: eyes48(c, 0, -h * .70, s * .066, look, wide, blink)
    if tapes >= 1: tape48(c, (-s * .53, -h - d * .45), (s * .53, -h - d * .45), s * .10, lit)
    if tapes >= 2: tape48(c, (-s * .20, -h - d * 1.05), (-s * .235, -h * .80), s * .10, lit)
    if tapes >= 3: tape48(c, (s * .24, -h - d * 1.05), (s * .275, -h * .80), s * .10, lit)
    if bowed > .02: [(line(c, P_, s * .075, ink), line(c, P_, s * .045, mt(RIB, clamp(lit + .15)))) for P_ in ([(0, -h - d), (0, -s * .015)],)]; (line(c, [(-s * .5, -h * .42), (s * .5, -h * .42)], s * .075, ink), line(c, [(-s * .5, -h * .42), (s * .5, -h * .42)], s * .045, mt(RIB, clamp(lit + .15)))); bow(c, 0, -h * .42, s * .30 * bowed, t, .1, clamp(lit + .1), ink)
    c.restore()
# ---------------- the bedroom ----------------
KIND48 = {      # wall, sprig, lit, dark (a wash of night over all of it), sky
 'night': dict(wall=('474794', '3C3C80'), sprig='6464B4', lit=.66, dark=.16, sky=('0F1C54', '2A4A9A', '5F86CC')),
 'lamp':  dict(wall=('A884BE', '9774B0'), sprig='C4A2D4', lit=1.0, dark=0.0, sky=('101A4A', '243C86', '4668B0')),
 'three': dict(wall=('343A7A', '2C3068'), sprig='4A5094', lit=.56, dark=.24, sky=('0A1440', '1E3A80', '4A70BA')),
 'morn':  dict(wall=('EBB4C4', 'E09EB4'), sprig='F8D0D8', lit=1.0, dark=0.0, sky=('7FC4F0', 'FFD9A8', 'FFF0C4')),
}
def _wall48(c, kind, w=1700, h=2100):
    P = KIND48[kind]; lgrad(c, 0, 0, 0, h, ((0, P['wall'][1]), (.35, P['wall'][0]), (1, P['wall'][1]))); c.paint(); col = rgb(P['sprig'])
    for i in range(16):
        for j in range(18):
            x, y = 40 + 112 * i, 40 + 124 * j + (62 if i % 2 else 0); line(c, [(x, y + 22), (x, y - 16)], 4.5, col, .75); [(c.save(), c.translate(x, y + dy), c.rotate(k * .95), oval(c, 0, -13, 6.5, 13), fillc(c, col, .75), c.restore()) for k, dy in ((-1, 12), (1, 4), (-1, -6), (1, -12))]; oval(c, x, y - 24, 6.5, 13); fillc(c, col, .75)
def wall48(c, kind): S_ = once48(('wall', kind), 1700, 2100, lambda g: _wall48(g, kind)); put48(c, S_, -310, -60 - 1984); put48(c, S_, -310, -60)
FLOOR48 = 1330
def floor48(c, kind, y=FLOOR48):
    """White boards along the foot of the wall, and a wooden floor."""
    lit = KIND48[kind]['lit']; ink = mink(lit); c.rectangle(-400, y - 240, 1900, 240); fillc(c, mt('F4E6DA', lit * .96)); line(c, [(-400, y - 240), (1500, y - 240)], 13, ink); [line(c, [(x, y - 226), (x, y)], 7, ink, .32) for x in range(-400, 1500, 74)]; rr(c, -420, y - 40, 1960, 50, 6); fs48(c, mt('FFF6EA', lit), 11, ink)
    c.rectangle(-400, y + 8, 1900, 1400); lgrad(c, 0, y, 0, y + 700, ((0, mt('C98A58', lit)), (1, mt('8A543C', lit)))); c.fill()
    for i in range(10): yy = y + 34 + 46 * i + 6 * i * i; line(c, [(-400, yy), (1500, yy)], 6, ink, .28); [line(c, [(x, yy), (x, yy + 46 + 12 * i)], 5, ink, .26) for x in range(-400 + 140 * (i % 3), 1500, 430)]
BRANCH48 = ((652, 470, 40), (742, 560, 44))      # two peaches in front of the window: where they hang (when nobody has picked them)
WIN48 = (250, 400, 580, 640)
def outside48(c, t, kind, peaches=2, ribbon=0.0, flies=1.0):
    """A garden in Georgia in August."""
    P = KIND48[kind]; lit = P['lit']; X, Y, W_, H_ = WIN48; morn = kind == 'morn'; lgrad(c, 0, Y, 0, Y + H_, ((0, P['sky'][0]), (.62, P['sky'][1]), (1, P['sky'][2]))); c.rectangle(X, Y, W_, H_); c.fill(); R = random.Random(8)
    if not morn: [(c.new_path(), c.arc(R.uniform(X, X + W_), R.uniform(Y, Y + 380), R.choice((2, 2.8, 4)), 0, 7), fillc(c, (1, 1, 1), R.uniform(.45, 1))) for _ in range(46)]
    else: sun_(c, X + 120, Y + 420, 46, t)
    for i, (yy, col) in enumerate(((Y + 470, '2E5E78'), (Y + 530, '1E4660'))): poly(c, [(x, yy + 26 * math.sin(x * .021 + i * 2) + 14 * math.sin(x * .05 + i)) for x in range(X - 20, X + W_ + 30, 14)] + [(X + W_ + 30, Y + H_ + 20), (X - 20, Y + H_ + 20)]); fillc(c, mix(rgb(col), rgb('8FCB7A'), .75) if morn else mt(col, .4 + .6 * lit))
    if flies > .02 and not morn:
        for i in range(11): a = R.uniform(0, 6); fx, fy = R.uniform(X + 30, X + W_ - 30) + 34 * math.sin(t * .7 + a), R.uniform(Y + 300, Y + H_ - 40) + 22 * math.sin(t * .9 + 2 * a); g_ = max(0, math.sin(t * 2.1 + a * 3)) ** 2; (glow(c, fx, fy, 42, rgb('D8FF7A'), .9 * g_ * flies), c.new_path(), c.arc(fx, fy, 5, 0, 7), fillc(c, 'F2FFB0', g_ * flies)) if g_ > .04 else None
    l2 = min(1, lit + .10); ink = mink(l2); sw = 5 * math.sin(t * .9); Bp = [(X + W_ + 30, Y + 10), (X + W_ - 60, Y + 40 + sw * .3), (X + W_ - 190, Y + 36 + sw), (X + W_ - 300, Y + 60 + sw * 1.4)]; line(c, Bp, 26, ink); line(c, Bp, 13, mt('7A5038', l2))
    for i, (px, py, r) in enumerate(BRANCH48): (line(c, [(px, py - r - 46 + sw), (px, py - r + sw)], 9, ink), peach48(c, px, py + sw, r, l2, 0, 0, 0, 0, .06 * math.sin(t + i), False)) if i < peaches else None
    for i, (dx, dy, r_) in enumerate(((-80, 26, 2.3), (-130, 8, 3.6), (-190, 60, 2.0), (-240, 20, 3.9), (-292, 66, 2.6), (-30, 34, 3.4))): c.save(); c.translate(X + W_ + dx, Y + dy + sw); c.rotate(r_ + .05 * math.sin(t * 1.2 + i)); c.scale(78, 78); path(c, *EAR48); fs48(c, mt('6DBB58', l2), .10, ink); line(c, [(0, .12), (.03, -.62)], .05, ink, .5); c.restore()
    if ribbon > .02: bow(c, X + W_ - 180, Y + 44 + sw, 120 * ribbon, t, .4, min(1, l2 + .15), ink)
def win48(c, t, kind='night', peaches=2, ribbon=0.0, open_=0.0, flies=1.0, on=None, beam=0.0, sway=.0):
    """The wall with the window: what he sees from his bed. open_: how far the lower half is pushed up. on(c): something on the glass."""
    P = KIND48[kind]; lit = P['lit']; ink = mink(lit); X, Y, W_, H_ = WIN48; wall48(c, kind); floor48(c, kind)
    c.save(); c.rectangle(X, Y, W_, H_); c.clip(); outside48(c, t, kind, peaches, ribbon, flies); c.restore()
    wh = mt('FFF6EA', lit); my = Y + H_ * .50; up = H_ * .44 * open_
    def sash(y0, y1, pane=1.0): c.save(); c.rectangle(X, y0, W_, y1 - y0); c.set_source_rgba(.85, .94, 1, .07 * pane); c.fill(); poly(c, [(X + 60, y1), (X + 190, y0), (X + 270, y0), (X + 140, y1)]); c.save(); c.clip(); c.rectangle(X, y0, W_, y1 - y0); fillc(c, (1, 1, 1), .07); c.restore(); rr(c, X + 6, y0 + 6, W_ - 12, y1 - y0 - 12, 4); c.set_source_rgb(*ink); c.set_line_width(42); c.stroke(); rr(c, X + 6, y0 + 6, W_ - 12, y1 - y0 - 12, 4); c.set_source_rgb(*wh); c.set_line_width(22); c.stroke(); line(c, [(540, y0 + 10), (540, y1 - 10)], 24, ink); line(c, [(540, y0 + 10), (540, y1 - 10)], 9, wh); c.restore()
    sash(Y, my + 14); sash(my - 14 - up, Y + H_ - up); rr(c, 508, my - 34 - up, 64, 26, 8); fs48(c, mt('E8B84A', lit), 9, ink)
    if on: on(c)
    rr(c, X - 26, Y - 26, W_ + 52, H_ + 46, 8); c.set_source_rgb(*ink); c.set_line_width(46); c.stroke(); rr(c, X - 26, Y - 26, W_ + 52, H_ + 46, 8); c.set_source_rgb(*wh); c.set_line_width(26); c.stroke(); rr(c, X - 70, Y + H_ + 14, W_ + 140, 44, 10); fs48(c, wh, 12, ink)
    line(c, [(70, Y - 66), (1010, Y - 66)], 30, ink); line(c, [(70, Y - 66), (1010, Y - 66)], 14, mt('C98A4A', lit)); [(c.new_path(), c.arc(x, Y - 66, 26, 0, 7), fs48(c, mt('E8B84A', lit), 11, ink)) for x in (62, 1018)]
    for k, x0, x1 in ((-1, 80, 232), (1, 848, 1000)):
        w_ = 10 * math.sin(t * 1.5 + k) * (sway + open_); path(c, ('M', x0, Y - 60), ('L', x1, Y - 60), ('C', x1 + k * 6 + w_, Y + 200, x1 - k * 10 + w_ * 2, Y + 460, x1 + k * 16 + w_ * 3, Y + H_ + 110), ('L', x0 + w_ * 3 - k * 8, Y + H_ + 116), ('C', x0 + w_ * 2, Y + 460, x0 + w_, Y + 200, x0, Y - 60), 'Z'); fs48(c, mt('F6A860', lit), 13, ink); [line(c, [(lerp(x0, x1, u), Y - 50), (lerp(x0, x1, u) + w_ * 2.6, Y + H_ + 96)], 7, ink, .30) for u in (.26, .52, .78)]
    if beam > .02: poly(c, [(X, Y), (X + W_, Y), (X + W_ + 240, 2100), (X - 120, 2100)]); lgrad(c, 0, Y, 0, 1700, ((0, 'FFF0C0', .34 * beam), (1, 'FFF0C0', 0))); c.fill()
    if P['dark'] > 0: wash(c, (.03, .04, .16), P['dark'])
def fan48(c, x, y, r, a, lit=1.0, on=None):
    """A ceiling fan from a little below. a: how far it has turned. on(c, x, y, z): something that hangs from blade 0."""
    ink = mink(lit); f = .20; rr(c, x - 14, y - 150, 28, 120, 8); fs48(c, mt('C98A4A', lit), 11, ink); order = sorted(range(4), key=lambda i: math.sin(a + i * math.pi / 2)); tip = lambda b, d, w: (x + d * r * math.cos(b) - w * math.sin(b) * r, y + f * (d * r * math.sin(b) + w * math.cos(b) * r))
    for i in order:
        b = a + i * math.pi / 2
        if i == order[2]: oval(c, x, y, r * .20, r * .085); fs48(c, mt('E8B84A', lit), 12, ink)
        poly(c, [tip(b, .16, -.05), tip(b, .98, -.11), tip(b, 1.02, .0), tip(b, .98, .11), tip(b, .16, .05)]); fs48(c, mt('B5734A', lit), 12, ink); line(c, [tip(b, .24, 0), tip(b, .9, 0)], 6, ink, .3)
        if i == 0 and on: q = tip(b, .80, 0); on(c, q[0], q[1], math.sin(b))
    rr(c, x - r * .13, y - 4, r * .26, 40, 14); fs48(c, mt('E8B84A', lit), 11, ink); line(c, [(x + 22, y + 34), (x + 22, y + 118)], 6, ink); c.new_path(); c.arc(x + 22, y + 126, 9, 0, 7); fs48(c, mt('E8B84A', lit), 6, ink)
QUILT48 = ('F2C66D', 'E88A6A', '7FB7C9', 'F4EBD9', '9B7BB8', '8CC08A')
def _quilt48(c, w, h, s=92):
    R = random.Random(6)
    for j in range(int(h / s) + 1):
        for i in range(int(w / s) + 1): c.rectangle(i * s, j * s, s, s); fillc(c, QUILT48[R.randrange(6)]); (None if (i + j) % 3 else ([line(c, [(i * s + 14, j * s + 14), (i * s + s - 14, j * s + s - 14)], 5, (1, 1, 1), .45), line(c, [(i * s + s - 14, j * s + 14), (i * s + 14, j * s + s - 14)], 5, (1, 1, 1), .45)]))
    [line(c, [(i * s, 0), (i * s, h)], 5, INK, .28) for i in range(int(w / s) + 2)]; [line(c, [(0, j * s), (w, j * s)], 5, INK, .28) for j in range(int(h / s) + 2)]
def quilt48(c, shape, lit, x=0, y=0, k=1.0, lw=14):
    """The quilt as a filling for any shape."""
    c.save(); shape(c); c.clip(); put48(c, once48('quilt', 1300, 1300, lambda g: _quilt48(g, 1300, 1300)), x, y, k); (wash(c, (.07, .07, .24), (1 - lit) * .86) if lit < 1 else None); c.restore(); shape(c); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*mink(lit)); c.set_line_width(lw); c.stroke()
def radio48(c, x, y, s, txt, lit=1.0, pm='AM'):
    ink = mink(lit); rr(c, x - s * .5, y - s * .46, s, s * .46, s * .08); fs48(c, mt('3A3F66', lit), s * .045, ink); rr(c, x - s * .42, y - s * .38, s * .84, s * .29, s * .04); fillc(c, (.06, .04, .10)); glow(c, x, y - s * .23, s * .6, rgb('FF5A4A'), .25); text(c, txt, x - s * .06, y - s * .135, s * .27, rgb('FF6A5A')); text(c, pm, x + s * .33, y - s * .15, s * .10, rgb('FF9A7A'))
def lampb48(c, x, y, s, on, lit=1.0):
    """The lamp on his bedside table."""
    ink = mink(lit); (glow(c, x, y - s * .85, s * 3.2, rgb('FFD890'), .55 * on) if on > .02 else None); path(c, ('M', x - s * .20, y), ('C', x - s * .30, y - s * .30, x - s * .08, y - s * .38, x - s * .05, y - s * .56), ('L', x + s * .05, y - s * .56), ('C', x + s * .08, y - s * .38, x + s * .30, y - s * .30, x + s * .20, y), 'Z'); fs48(c, mt('5FB4AE', lit), s * .06, ink); poly(c, [(x - s * .24, y - s * 1.16), (x + s * .24, y - s * 1.16), (x + s * .42, y - s * .56), (x - s * .42, y - s * .56)]); fs48(c, mix(mt('D9826A', lit), rgb('FFEFC0'), on), s * .06, ink)
def bed48(c, t, kind='lamp', him=None, fan=None, txt='12:41', lamp=None, onfan=None, front=None, knees=0.0, hug=True, look2=None, by=930, pillows=True):
    """The wall with his bed: what the bat sees. him: a dict for his face (None: nobody in it); fan: how far it has turned; front(c): something on the quilt."""
    P = KIND48[kind]; lit = P['lit']; ink = mink(lit); on = (1.0 if kind == 'lamp' else 0.0) if lamp is None else lamp; wall48(c, kind); c.rectangle(-400, -300, 1900, 420); lgrad(c, 0, -300, 0, 120, ((0, mt('FFF3E2', lit)), (1, mt('EAD8D0', lit)))); c.fill(); rr(c, -420, 104, 1960, 44, 4); fs48(c, mt('FFF6EA', lit), 11, ink)
    if on > .02: soft(c, 120, 820, 760, 760, rgb('FFE0A0'), .42 * on)
    path(c, ('M', 170, 1500), ('L', 170, 820), ('C', 190, 700, 400, 640, 540, 640), ('C', 680, 640, 890, 700, 910, 820), ('L', 910, 1500), 'Z'); fs48(c, mt('B5734A', lit), 16, ink); path(c, ('M', 226, 1500), ('L', 226, 850), ('C', 246, 760, 420, 704, 540, 704), ('C', 660, 704, 834, 760, 854, 850), ('L', 854, 1500), 'Z'); fs48(c, mt('C98A58', lit), 11, ink); [line(c, [(x, 730 + abs(x - 540) * .18), (x, 1400)], 7, ink, .30) for x in (330, 435, 540, 645, 750)]
    if pillows: [(rr(c, x - 150, 890 + d, 300, 200, 70), fs48(c, mt(col, lit), 14, ink), line(c, [(x - 90, 930 + d), (x - 60, 1040 + d)], 6, ink, .25)) for x, d, col in ((380, 14, 'F0E4F2'), (700, 0, 'FFFFFF'))]
    if fan is not None: fan48(c, 540, 452, 430, fan, lit, onfan)
    if him is not None: hk = dict(him); bust(c, 540 + hk.pop('dx', 0), by + hk.pop('dy', 0), hk.pop('r', 128), t, hands=hk.pop('hands', (None, None)), pack=False, halo=False, **hk)
    top = by + 200; kn = 46 * knees; shape = lambda g: path(g, ('M', -200, top + 300), ('C', -40, top + 40, 210, top + 10, 330, top - kn), ('C', 420, top - 60 - kn, 500, top - 10, 540, top - 6), ('C', 580, top - 10, 660, top - 60 - kn, 750, top - kn), ('C', 870, top + 10, 1120, top + 40, 1280, top + 300), ('L', 1280, 2100), ('L', -200, 2100), 'Z'); quilt48(c, shape, lit, -210, top - 140)
    path(c, ('M', 168, top + 30), ('C', 300, top - 16 - kn, 430, top - 26 - kn * .5, 540, top - 20), ('C', 650, top - 26 - kn * .5, 780, top - 16 - kn, 912, top + 30), ('L', 926, top + 104), ('C', 790, top + 58 - kn, 650, top + 46 - kn * .5, 540, top + 52), ('C', 430, top + 46 - kn * .5, 290, top + 58 - kn, 154, top + 104), 'Z'); fs48(c, mt('FFFFFF', lit), 13, ink); path(c, ('M', 176, top + 84), ('C', 300, top + 40 - kn, 430, top + 28 - kn * .5, 540, top + 34), ('C', 650, top + 28 - kn * .5, 780, top + 40 - kn, 904, top + 84)); st48(c, mt('E88A6A', lit), 8, .8)
    [(rr(c, x - 120, 1120, 240, 700, 12), fs48(c, mt('A8623E', lit), 14, ink), rr(c, x - 134, 1096, 268, 40, 10), fs48(c, mt('C98A58', lit), 13, ink), rr(c, x - 92, 1170, 184, 120, 8), fs48(c, mt('96543A', lit), 10, ink)) for x in (70, 1010)]
    lampb48(c, 84, 1096, 200, on, lit); radio48(c, 1000, 1094, 176, txt, lit)
    if front: front(c)
    if P['dark'] > 0: wash(c, (.03, .04, .16), P['dark'])

# ---------------- his mouth ----------------
def maw48(c, x, y, r, o=0.0, tilt=0.0, lit=1.0, eyes='happy', look=(0, 0), chew=0.0, blink=0.0, hair=0.0, lick=0.0):
    """His head, asleep, with a mouth that opens as far as a dream needs it. o: how far; chew: it is full. The three upper teeth are the ones that one sees in every bite. hair: something brown on his lip."""
    head(c, x, y, r, mood=eyes, tilt=tilt, halo=False, look=look, blink=blink); lw = r * .115; c.save(); c.translate(x, y); c.rotate(tilt); mx, my = -r * .10 + look[0] * r * .13, r * .47
    if o > .04:
        w, h0, h1 = r * lerp(.30, .60, o), r * lerp(.06, .30, o), r * lerp(.16, .50, o); shape = lambda: path(c, ('M', mx - w, my - h0 * .4), ('C', mx - w * .8, my - h0 * 1.25, mx + w * .8, my - h0 * 1.25, mx + w, my - h0 * .4), ('C', mx + w * 1.05, my + h1 * 1.25, mx - w * 1.05, my + h1 * 1.25, mx - w, my - h0 * .4), 'Z'); c.save(); c.new_path(); c.arc(0, 0, r * .965, 0, 7); c.clip(); shape(); c.set_source_rgb(*rgb('5A1C2C')); c.fill(); c.save(); shape(); c.clip(); oval(c, mx, my + h1 * .95, w * .66, h1 * .62); c.set_source_rgb(*rgb('F08A94')); c.fill(); a = mx - w * .92
        for v, z in ((.68, 1.0), (.70, 1.0), (.46, .72)): X0 = a; a += w * v; rr(c, X0, my - h0 * 1.6, w * v, h0 * .9 + h1 * .62 * z, r * .07); fs48(c, (1, 1, 1), lw * .42)
        [(rr(c, mx - w * .62 + w * .42 * i, my + h1 * .72, w * .42, h1, r * .06), fs48(c, (1, 1, 1), lw * .36)) for i in range(3)]; c.restore(); shape(); st48(c, INK, lw * .85); c.restore()
    if chew > .02: oval(c, mx, my + r * .02, r * .26, r * (.10 + .05 * math.sin(chew * 17))); c.set_source_rgb(*mix(MOON, GOLD, SUNNY[0])); c.fill(); path(c, ('M', mx - r * .17, my), ('C', mx - r * .06, my + r * .07 * math.sin(chew * 17), mx + r * .06, my - r * .07 * math.sin(chew * 17), mx + r * .17, my)); st48(c, INK, lw * .8); [(c.new_path(), c.arc(k * r * .62, my - r * .02, r * (.22 + .03 * math.sin(chew * 17 + k)), .3 if k > 0 else 1.6, 1.6 if k > 0 else 2.9), st48(c, INK, lw * .5)) for k in (-1, 1)]
    if lick > .02: q = lick; oval(c, mx + r * .24 * math.cos(q * math.pi), my + r * .10, r * .12, r * .15); fs48(c, 'F08A94', lw * .55)
    if hair > .02: line(c, [(mx + r * .10, my + r * .02), (mx + r * .20, my + r * .13), (mx + r * .34, my + r * .15)], r * .045, rgb('7A4630'), hair); line(c, [(mx + r * .02, my + r * .03), (mx + r * .06, my + r * .16)], r * .035, rgb('7A4630'), hair)
    c.restore()
# ---------------- the dream, and the same thing for real ----------------
PX48, PY48, PS48 = 408, 966, 246       # where the peach is, and where the bat is
def cloud48(c, x, y, s, col, a=1.0, seed=1):
    R = random.Random(seed); c.new_path(); [(c.new_sub_path(), c.arc(x + s * dx, y - s * dy, s * r, 0, 7)) for dx, dy, r in ((-.62, .0, .30), (-.26, .18, .40), (.18, .24, .44), (.58, .02, .32), (.0, -.05, .42))]; fillc(c, col, a)
def dreamsky48(c, t):
    lgrad(c, 0, 0, 0, H, ((0, 'F78FB0'), (.40, 'FFB99A'), (.72, 'FFE3A6'), (1, 'FFF3D2'))); c.paint(); rays(c, PX48, PY48, t * .6, .16, 14, rgb('FFFFFF'), 1900); [cloud48(c, (x + t * v) % 1500 - 200, y, s, 'FFFFFF', a, i) for i, (x, y, s, v, a) in enumerate(((200, 520, 170, 16, .55), (900, 440, 130, 11, .45), (1300, 640, 200, 20, .5), (640, 1500, 260, 14, .7)))]
    R = random.Random(3); [(lambda x, y, s: (path(c, ('M', x, y - s), ('C', x + s * .1, y - s * .1, x + s * .1, y - s * .1, x + s, y), ('C', x + s * .1, y + s * .1, x + s * .1, y + s * .1, x, y + s), ('C', x - s * .1, y + s * .1, x - s * .1, y + s * .1, x - s, y), ('C', x - s * .1, y - s * .1, x - s * .1, y - s * .1, x, y - s), 'Z'), fillc(c, (1, 1, 1), .9)))(R.uniform(30, 1050), R.uniform(400, 1180), 30 * max(0, math.sin(t * 2.4 + i * 1.7))) for i in range(12)]
def _him48(c, t, k, o, chew, lit, eyes='happy', bib=True, lick=0.0, hair=0.0, blink=0.0):
    """He comes from the right. k: 0 far, 1 with his mouth at it."""
    x, y, r = lerp(842, 748, k), lerp(716, 596, k) + 5 * math.sin(t * 3), 208; ink = INK; path(c, ('M', x - r * 1.1, 2100), ('C', x - r * 1.18, y + r * 2.1, x - r * .90, y + r * 1.24, x + r * .10, y + r * 1.02), ('C', x + r * 1.2, y + r * 1.24, x + r * 1.5, y + r * 2.1, x + r * 1.5, 2100), 'Z'); fs48(c, mt(TEAL, lit), r * .115); rr(c, x - r * .58, y + r * .84, r * 1.24, r * .42, r * .2); fs48(c, mix(mt(TEAL, lit), INK, .22), r * .10)
    if bib: path(c, ('M', x - r * .62, y + r * 1.10), ('C', x - r * .3, y + r * 1.30, x + r * .4, y + r * 1.30, x + r * .72, y + r * 1.10), ('L', x + r * .92, y + r * 2.35), ('C', x + r * .4, y + r * 2.66, x - r * .4, y + r * 2.66, x - r * .80, y + r * 2.35), 'Z'); fs48(c, 'FFFFFF', r * .10); peach48(c, x + r * .05, y + r * 1.94, r * .34, 1, 0, 0, 1)
    c.push_group() if lit < 1 else None; maw48(c, x, y, r, o, lerp(0, -.20, k), lit, eyes, (-.5, .1), chew, blink, hair, lick)
    if lit < 1: g = c.pop_group(); c.set_source(g); c.paint(); c.set_source_rgba(.04, .06, .22, (1 - lit) * .55); c.mask(g)
def dream48(c, t, k=0.0, o=0.0, bite=0, chew=0.0, lick=0.0, eyes='happy', frame=1.0, z=1.0):
    """The peach of his dreams. It has two leaves that stand up, and a lot of fuzz."""
    dreamsky48(c, t); bob = 7 * math.sin(t * 2.2); [cloud48(c, x, y, s, col, 1, i) for i, (x, y, s, col) in enumerate(((180, 1240, 300, 'FFD9CC'), (560, 1260, 330, 'FFE6D8'), (900, 1310, 340, 'FFEDE2')))]
    _him48(c, t, k, o, chew, 1.0, eyes, True, lick); [cloud48(c, x, y, s, col, 1, i + 2) for i, (x, y, s, col) in enumerate(((330, 1330, 330, 'FFF4EC'), (760, 1390, 330, 'FFF8F2')))]; oval(c, PX48, PY48 + PS48 * .98, PS48 * .86, 24); fillc(c, 'E88A6A', .28); peach48(c, PX48, PY48 + bob * .3, PS48, 1, 1, 0, 2, bite)
    [cloud48(c, x, y, s, col, 1, i + 4) for i, (x, y, s, col) in enumerate(((60, 1500, 340, 'FFE3DA'), (560, 1560, 380, 'FFEDE4'), (1030, 1510, 340, 'FFE3DA'), (260, 1760, 380, 'FFD3CC'), (840, 1800, 420, 'FFDCD2')))]; c.rectangle(-10, 1840, 1100, 200); fillc(c, 'FFDCD2')
    if frame > .02: c.push_group(); c.set_source_rgba(1, 1, 1, .92 * frame); c.paint(); c.set_operator(cairo.OPERATOR_DEST_OUT); c.save(); c.translate(540, 880); c.scale(1, 1.62); g = cairo.RadialGradient(0, 0, 470, 0, 0, 680); g.add_color_stop_rgba(0, 0, 0, 0, 1); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); c.arc(0, 0, 690, 0, 7); c.fill(); c.restore(); c.set_operator(cairo.OPERATOR_OVER); c.pop_group_to_source(); c.paint_with_alpha(.85)
def truth48(c, t, k=1.0, o=1.0, notch=0, chew=0.0, wide=1.0, hair=0.0):
    """The same picture, only this is what it was."""
    lit = .74; wall48(c, 'night'); path(c, ('M', 90, 2000), ('L', 90, 640), ('C', 120, 520, 400, 450, 600, 450), ('C', 800, 450, 1120, 520, 1150, 640), ('L', 1150, 2000), 'Z'); fs48(c, mt('B5734A', lit), 18, mink(lit)); path(c, ('M', 160, 2000), ('L', 160, 690), ('C', 190, 590, 430, 530, 600, 530), ('C', 780, 530, 1050, 590, 1080, 690), ('L', 1080, 2000), 'Z'); fs48(c, mt('C98A58', lit), 12, mink(lit)); [line(c, [(x, 560), (x, 1300)], 8, mink(lit), .3) for x in (300, 450, 600, 750, 900)]
    rr(c, 470, 640, 640, 420, 130); fs48(c, mt('FFFFFF', lit), 16, mink(lit)); _him48(c, t, k, o, chew, .80, 'happy', False, 0, hair)
    quilt48(c, lambda g: path(g, ('M', -60, 1180), ('C', 160, 1080, 420, 1080, 640, 1120), ('C', 800, 1150, 960, 1130, 1140, 1080), ('L', 1140, 2100), ('L', -60, 2100), 'Z'), lit, -40, 1040, 1.15); bat48(c, PX48, PY48, PS48, t, .95, 'fold', look=(1, -.6), wide=wide, brow=-1, mouth='o', notch=notch, shiver=1)
# ---------------- 3 AM ----------------
def hold48(c, x, y, r, t, o=1.0, box=True, eyes=True, look=(0, -1), lit=.74, mit=True, chew=0.0, lift=0.0, hands=None, tapes=3, blink=0.0):
    """He stands there, fast asleep, and holds the box in front of his mouth."""
    ink = INK; path(c, ('M', x - r * 1.18, y + r * 9), ('C', x - r * 1.22, y + r * 1.9, x - r * 1.02, y + r * 1.16, x, y + r * 1.02), ('C', x + r * 1.02, y + r * 1.16, x + r * 1.22, y + r * 1.9, x + r * 1.18, y + r * 9), 'Z'); fs48(c, mt(TEAL, lit), r * .115); line(c, [(x, y + r * 1.2), (x, y + r * 9)], r * .075, mix(mt(TEAL, lit), INK, .62)); rr(c, x - r * .62, y + r * .86, r * 1.24, r * .42, r * .2); fs48(c, mix(mt(TEAL, lit), INK, .22), r * .10); c.push_group(); maw48(c, x, y, r, o, .04 * math.sin(t * 1.4), 1, 'happy', (.5, .1), chew); g = c.pop_group(); c.set_source(g); c.paint(); c.set_source_rgba(.04, .06, .22, (1 - lit) * .55); c.mask(g)
    if box: box48(c, x, y + r * (2.86 - lift), r * 2.05, t, min(1, lit + .10), eyes, look, 1.0, blink, tapes)
    if mit: H_ = hands or ((x - r * 1.05, y + r * (2.10 - lift)), (x + r * 1.05, y + r * (2.10 - lift))); [arm3(c, (x + k * r * .92, y + r * 1.75), (x + k * r * 1.55, y + r * 2.75), h, r * .92, mt(TEAL, lit), mt(EMBER, min(1, lit + .1))) for k, h in zip((-1, 1), H_) if h]
def coat48(c, x, y, s, t, lamp=None, a=1.0):
    """The one with the light, from the front, from the collar down: the long coat, and his face is above the picture. x, y: his collar; s: how wide his shoulders are."""
    K, G = (.05, .07, .19), rgb('FFE2A0'); path(c, ('M', x - s * .30, y - s * .02), ('C', x - s * .56, y + s * .08, x - s * .56, y + s * .5, x - s * .66, y + s * 4.6), ('L', x + s * .66, y + s * 4.6), ('C', x + s * .56, y + s * .5, x + s * .56, y + s * .08, x + s * .30, y - s * .02), 'Z'); fs48(c, K, s * .022, G); line(c, [(x, y + s * .16), (x + s * .01, y + s * 4.6)], s * .018, G, .5); [(c.new_path(), c.arc(x - s * .07, y + s * (.46 + .34 * i), s * .030, 0, 7), fillc(c, G, .8)) for i in range(5)]; R = random.Random(4); c.new_path(); [(c.new_sub_path(), c.arc(x + s * .40 * math.cos(b), y + s * .10 * math.sin(b) + s * .02, s * R.uniform(.085, .115), 0, 7)) for b in [math.pi * i / 9 for i in range(10)]]; c.set_fill_rule(cairo.FILL_RULE_WINDING); c.set_source_rgb(*mix(rgb('D8CDB8'), rgb('5A5A7A'), .30)); c.fill()
def barefeet48(c, x, y, r, t, step=0.0):
    """Two bare feet and the hem of a coat."""
    K, G = (.05, .07, .19), rgb('FFE2A0'); [foot29(c, x + k * r * 1.05, y - r * .5 - (abs(math.sin(step + (k > 0) * 1.57)) * r * .35 if step else 0), r, 0, .92, k, front=True) for k in (-1, 1)]; path(c, ('M', x - r * 2.0, y - r * 16), ('C', x - r * 2.1, y - r * 4, x - r * 2.5, y - r * 2.4, x - r * 2.7, y - r * 1.25), ('C', x - r * 1.2, y - r * .85, x + r * 1.2, y - r * .85, x + r * 2.7, y - r * 1.25), ('C', x + r * 2.5, y - r * 2.4, x + r * 2.1, y - r * 4, x + r * 2.0, y - r * 16), 'Z'); fs48(c, K, r * .12, G); line(c, [(x, y - r * 16), (x, y - r * .95)], r * .09, G, .5)
def handpeach48(c, x, y, s, m=1, bite=0, lit=1.0, rot=0.0):
    """A dark hand that holds a peach out to somebody. m: 1 it comes from the right."""
    K, G = (.05, .07, .19), rgb('FFE2A0'); hx, hy = x + m * s * .55, y + s * .86; A = [(x + m * 900, y + 620), (x + m * 420, y + 330), (hx, hy)]
    line(c, A, 104, G); line(c, A, 88, K); oval(c, hx - m * s * .1, hy + s * .06, s * .86, s * .46, m * .22); fs48(c, K, 8, G); peach48(c, x, y, s, lit, 0, bite, 1, 0, rot)
    for i, (dx, dy, a) in enumerate(((.98, .16, -.5), (.86, .52, -.25))): P_ = [(x + m * s * 1.10, y + s * (dy + .30)), (x + m * s * dx, y + s * dy), (x + m * s * (dx - .42), y + s * (dy - .10))]; line(c, P_, s * .40, G); line(c, P_, s * .40 - 16, K)
def backs48(c, t, bite=0, lean=1.0, chomp=0.0, lit=.60):
    """Two of them on the edge of the bed, from behind. One is asleep. They both have a peach, and they both bite at the same moment."""
    ink = INK; K, G = (.05, .07, .19), rgb('FFE2A0'); y = 1130
    quilt48(c, lambda g: path(g, ('M', -60, y - 6), ('C', 200, y - 34, 380, y + 10, 540, y - 4), ('C', 700, y + 10, 880, y - 34, 1140, y - 6), ('L', 1140, 2100), ('L', -60, 2100), 'Z'), lit + .10, -40, y - 40, 1.1); box48(c, 158, y + 26, 236, t, .78, True, (1, -.1), .55, 0, 3, 1.0); lamp46(c, 1000, y + 14, 190, t)
    def arm(P_, col, edge, w, hand): line(c, P_, w + 16, edge); line(c, P_, w, col); c.new_path(); c.arc(*P_[-1], w * .62, 0, 7); fs48(c, hand, 8, edge)
    up = -26 * math.sin(math.pi * clamp(chomp))
    # the coat
    X = 748; arm([(X + 92, y - 236), (X + 196, y - 150), (X + 140, y - 330 + up)], K, G, 56, K); path(c, ('M', X - 104, y - 286), ('C', X - 186, y - 200, X - 170, y - 70, X - 196, y + 46), ('L', X + 196, y + 46), ('C', X + 170, y - 70, X + 186, y - 200, X + 104, y - 286), 'Z'); fs48(c, K, 9, G); line(c, [(X, y - 200), (X, y + 40)], 6, G, .4); c.new_path(); c.arc(X, y - 388, 104, 0, 7); fs48(c, K, 9, G); R = random.Random(4); c.new_path(); [(c.new_sub_path(), c.arc(X + 112 * math.cos(b), y - 284 + 24 * math.sin(b), R.uniform(24, 34), 0, 7)) for b in [math.pi * i / 8 for i in range(9)]]; c.set_fill_rule(cairo.FILL_RULE_WINDING); c.set_source_rgb(*mix(rgb('D8CDB8'), rgb('4A4E78'), .42)); c.fill(); peach48(c, X + 158, y - 392 + up, 62, .95, 0, bite, 1)
    # him, asleep on that shoulder
    x = 486; tl = .20 * lean + .02 * math.sin(t * 1.6); c.save(); c.translate(x, y); c.rotate(tl * .55); c.translate(-x, -y); arm([(x - 80, y - 200), (x - 190, y - 110), (x - 150, y - 270 + up)], mt(TEAL, .84), ink, 54, mt(EMBER, .9)); path(c, ('M', x - 92, y - 246), ('C', x - 160, y - 170, x - 146, y - 60, x - 160, y + 44), ('L', x + 160, y + 44), ('C', x + 146, y - 60, x + 160, y - 170, x + 92, y - 246), 'Z'); fs48(c, mt(TEAL, .84), 15); peach48(c, x - 172, y - 330 + up, 62, .95, 0, bite, 1, flipx=True); rr(c, x - 76, y - 272, 152, 52, 26); fs48(c, mix(mt(TEAL, .84), INK, .22), 13); head(c, x + 14, y - 352, 112, face=False, halo=False, tilt=tl); c.restore()

# ---------------- how one catches it ----------------
def inbox48(c, t, k=0.0, tapek=0.0, look=(0, -.8), wide=1.0, blink=0.0, mood='wob', wipe=0.0, jump=0.0):
    """Inside the box. Four air holes let the lamp in, and somebody is busy. k: how much is already taped; tapek: the strip in its hands."""
    lgrad(c, 0, 0, 0, H, ((0, '7A4C2E'), (.5, '9A6238'), (1, '5E3824'))); c.paint(); F_ = [(150, 520), (930, 520), (930, 1300), (150, 1300)]; poly(c, F_); lgrad(c, 0, 520, 0, 1300, ((0, 'C08850'), (1, '9A6238'))); c.fill()
    for A, B in (((0, 0), (150, 520)), ((1080, 0), (930, 520)), ((0, 1960), (150, 1300)), ((1080, 1960), (930, 1300))): line(c, [A, B], 13, INK)
    poly(c, F_); st48(c, INK, 13); [line(c, [(150 + 78 * i, 526), (150 + 78 * i, 1294)], 5, INK, .10) for i in range(1, 10)]
    poly(c, [(0, 0), (1080, 0), (930, 520), (150, 520)]); lgrad(c, 0, 0, 0, 520, ((0, 'E0AE6E'), (1, 'B87E48'))); c.fill(); poly(c, [(0, 0), (1080, 0), (930, 520), (150, 520)]); st48(c, INK, 13); line(c, [(540, 0), (540, 520)], 20, INK); (line(c, [(540, 0), (540, 520)], 8, rgb('FFF0B8'), 1 - k) if k < .98 else None)
    for i, (yy, w_) in enumerate(((452, 80), (376, 96), (290, 112))):
        if k * 3 > i: tape48(c, (540 - w_ * 2.1, yy + 8), (540 + w_ * 2.1, yy - 8), w_ * .78, 1, 'F1E2B0', 1, min(1, k * 3 - i))
    for i in range(4): hx = 270 + 180 * i; poly(c, [(hx - 26, 610), (hx + 26, 610), (hx + 150 - 60 * i, 1400), (hx - 60 - 60 * i, 1400)]); lgrad(c, 0, 610, 0, 1400, ((0, 'FFF0B8', .42), (1, 'FFF0B8', 0))); c.fill(); c.new_path(); c.arc(hx, 610, 32, 0, 7); fs48(c, 'FFF6CC', 9, INK)
    y = 960 - 60 * jump; hands = ((-.62, -1.02), (.62, -1.02)) if wipe < .02 else ((-.30, -.62 + .05 * math.sin(t * 20)), (.95, .55)); oval(c, 540, 1246, 230, 34); fillc(c, (0, 0, .04), .35); bat48(c, 540, y, 200, t, 1, 'arms', hands=hands, look=look, wide=wide, brow=-.9, mouth=mood, blink=blink, sweat=1, shiver=.5 if wipe < .02 else 0)
    if wipe < .02: tape48(c, (540 - 130, y - 214), (540 + 130, y - 214), 66, 1, 'F1E2B0', 1, max(.05, tapek)); X = 540 + 130 * (2 * max(.05, tapek) - 1) + 40; c.new_path(); c.arc(X, y - 232, 48, 0, 7); fs48(c, 'F1E2B0', 11, INK); c.new_path(); c.arc(X, y - 232, 20, 0, 7); fs48(c, 'B5763C', 9, INK)
    else: c.new_path(); c.arc(540 + 200 * .95 + 44, y + 120, 48, 0, 7); fs48(c, 'F1E2B0', 11, INK); c.new_path(); c.arc(540 + 200 * .95 + 44, y + 120, 20, 0, 7); fs48(c, 'B5763C', 9, INK)
def flat48(c, x, y, s, card=0.0, lit=1.0, jolt=0.0):
    """The box, held against the wall: one sees its bottom. card: how far the cardboard has been pushed under it."""
    ink = mink(lit); q = lambda v: mt(v, lit); (poly(c, [(x + s * (1.45 - 1.02 * card), y - s * .60), (x + s * (2.6 - 1.02 * card), y - s * .56), (x + s * (2.6 - 1.02 * card), y + s * .58), (x + s * (1.45 - 1.02 * card), y + s * .60), (x - s * .62, y + s * .60), (x - s * .62, y - s * .60)]) if card > .98 else poly(c, [(x + s * (1.70 - 2.32 * card), y - s * .60), (x + s * 2.6, y - s * .56), (x + s * 2.6, y + s * .58), (x + s * (1.70 - 2.32 * card), y + s * .60)])); fs48(c, q('F3E3C4'), s * .035, ink)
    c.save(); c.translate(x, y); c.rotate(.03 * math.sin(jolt * 40) * math.exp(-jolt * 5)); rr(c, -s * .52, -s * .52, s * 1.04, s * 1.04, s * .03); fs48(c, q('D9A262'), s * .035, ink); line(c, [(-s * .52, 0), (s * .52, 0)], s * .022, ink, .6); tape48(c, (-s * .56, 0), (s * .56, 0), s * .16, lit); c.save(); c.translate(-s * .02, s * .34); text(c, 'PACKING TAPE', 0, 0, s * .12, mix(q('5E3420'), ink, .1)); c.restore(); [(poly(c, [(X, -s * .42), (X + s * .07, -s * .32), (X - s * .07, -s * .32)]), fillc(c, q('8A5230')), line(c, [(X, -s * .33), (X, -s * .19)], s * .035, q('8A5230'))) for X in (-s * .30, -s * .12)]; c.restore()
def glove48(c, a, e, h, r, m=1, lit=1.0, open_=1.0, sleeve_=True, col=TEAL):
    """A thick leather glove, pulled over his mitten. h: the palm; m: which side the thumb is on."""
    q = lambda v: mt(v, lit); ink = mink(lit); d = math.atan2(h[1] - e[1], h[0] - e[0]); (line(c, [a, e, h], r * .92, ink), line(c, [a, e, h], r * .66, q(col))) if sleeve_ else None; c.save(); c.translate(*h); c.rotate(d); c.scale(r, r); lw = .10
    poly(c, [(-1.05, -.62), (-.22, -.44), (-.22, .44), (-1.05, .62)]); fs48(c, q('E0A458'), lw, ink); line(c, [(-.92, -.50), (-.92, .50)], .05, ink, .5); [line(c, [(-.9 + .2 * i, .0), (-.8 + .2 * i, .0)], .04, ink, .4) for i in range(3)]
    line(c, [(.05, m * .30), (.42, m * .82)], .46, ink); line(c, [(.05, m * .30), (.42, m * .82)], .28, q('C98A4A'))
    for i in range(4): yy = (-.36 + .24 * i) * (1 if m > 0 else -1); L_ = (.98, 1.12, 1.08, .90)[i] * (.62 + .38 * open_); line(c, [(.10, yy), (L_, yy * (1 + .35 * open_))], .34, ink); line(c, [(.10, yy), (L_, yy * (1 + .35 * open_))], .18, q('C98A4A'))
    rr(c, -.30, -.52, .74, 1.04, .26); fs48(c, q('C98A4A'), lw, ink); [line(c, [(.30, -.30 + .2 * i), (.42, -.30 + .2 * i)], .05, ink, .45) for i in range(4)]; c.restore()
def lens48(c, x, y, r, inside, rot=.7):
    """A magnifying glass. inside(c): what one sees in it."""
    dx, dy = math.cos(rot), math.sin(rot); line(c, [(x + dx * r, y + dy * r), (x + dx * r * 2.15, y + dy * r * 2.15)], r * .30, INK); line(c, [(x + dx * r * 1.15, y + dy * r * 1.15), (x + dx * r * 2.12, y + dy * r * 2.12)], r * .17, rgb('C8553E')); c.save(); c.new_path(); c.arc(x, y, r, 0, 7); c.clip(); inside(c); soft(c, x - r * .3, y - r * .4, r * .5, r * .3, (1, 1, 1), .35); c.restore(); c.new_path(); c.arc(x, y, r, 0, 7); st48(c, INK, r * .20); c.new_path(); c.arc(x, y, r, 0, 7); st48(c, 'E8B84A', r * .10)
def mug48(c, t, u, side=False, flash=0.0):
    """The police photo. It is four and a half inches tall and has done nothing."""
    c.set_source_rgb(*rgb('C9D6E2')); c.paint()
    for i in range(9): yy = 330 + 118 * i; line(c, [(-10, yy), (1090, yy)], 9 if i % 2 == 0 else 4, rgb('6A7C96'), .75 if i % 2 == 0 else .5); (text(c, f'{6 - i // 2}', 62, yy - 12, 62, rgb('4A5A76')), text(c, f'{6 - i // 2}', 1018, yy - 12, 62, rgb('4A5A76'))) if i % 2 == 0 and i < 8 else None
    text(c, 'INCHES', 540, 428, 54, rgb('6A7C96')); oval(c, 540, 1192, 250, 26); fillc(c, INK, .20)
    c.save()
    if side: c.translate(540, 0); c.scale(.86, 1); c.translate(-540, 0)
    bat48(c, 540, 860, 212, t, 1, 'arms', hands=((-.62, .74), (.62, .74)), look=(-1.6 if side else 0, 0), wide=.7, brow=-.9, mouth='wob', elbows=(-1, -1)); c.restore(); rr(c, 384, 1012, 312, 142, 12); fs48(c, '2A2E48', 13, INK); text(c, 'BAT', 540, 1074, 62, PAPER); text(c, 'NO. 48', 540, 1132, 46, SUN); [(line(c, [(540 + k * 160, 1066), (540 + k * 140, 1070)], 24, INK)) for k in (-1, 1)]
    if flash > .01: wash(c, (1, 1, 1), flash)
# ---------------- the lady from the health department ----------------
def ms48(c, x, y, r, t=0.0, look=(0, 0), brow=0.0, mouth='calm', talk=0.0, blink=0.0, tilt=0.0, hands=None, lit=1.0, light=0.0):
    """She has seen everything, but not this. x, y: her head; r: its size. hands: two places for her gloves."""
    q = lambda v: mt(v, lit); ink = mink(lit); lw = r * .115; path(c, ('M', x - r * 1.36, y + r * 9), ('C', x - r * 1.44, y + r * 2.0, x - r * 1.0, y + r * 1.32, x - r * .36, y + r * 1.14), ('L', x + r * .36, y + r * 1.14), ('C', x + r * 1.0, y + r * 1.32, x + r * 1.44, y + r * 2.0, x + r * 1.36, y + r * 9), 'Z'); fs48(c, q('F4EFE6'), lw, ink)
    for k in (-1, 1): path(c, ('M', x + k * r * .30, y + r * 1.20), ('C', x + k * r * .86, y + r * 1.34, x + k * r * 1.10, y + r * 1.62, x + k * r * 1.14, y + r * 2.1), ('L', x + k * r * 1.16, y + r * 9), ('L', x + k * r * .16, y + r * 9), ('L', x + k * r * .20, y + r * 1.9), 'Z'); fs48(c, q('3E6E9E'), lw, ink)
    rr(c, x + r * .34, y + r * 2.02, r * .66, r * .52, r * .06); fs48(c, q('FFFFFF'), lw * .55, ink); text(c, 'COUNTY', x + r * .67, y + r * 2.24, r * .155, rgb('2A4A76')); text(c, 'HEALTH', x + r * .67, y + r * 2.44, r * .155, rgb('2A4A76')); [line(c, [(x + k * r * .30, y + r * 3.3), (x + k * r * 1.15, y + r * 3.3)], r * .20, q('F2C23C')) for k in (-1, 1)]
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); w = .115; c.new_path(); c.arc(.05, -1.22, .44, 0, 7); fs48(c, q('B9B4C6'), w, ink); line(c, [(-.28, -1.50), (.42, -1.06)], .13, ink); line(c, [(-.28, -1.50), (.42, -1.06)], .06, q('F2C23C')); poly(c, [(-.24, .8), (.24, .8), (.28, 1.3), (-.28, 1.3)]); fs48(c, q('8A5638'), w, ink)
    for k in (-1, 1): c.new_path(); c.arc(k * .98, .10, .17, 0, 7); fs48(c, q('8A5638'), w * .8, ink); c.new_path(); c.arc(k * 1.0, .32, .07, 0, 7); fs48(c, q('F2C23C'), w * .5, ink)
    path(c, ('M', -1, -.05), ('C', -1.02, .62, -.55, 1.04, 0, 1.04), ('C', .55, 1.04, 1.02, .62, 1, -.05), ('C', 1, -.7, .55, -1.02, 0, -1.02), ('C', -.55, -1.02, -1, -.7, -1, -.05), 'Z'); fs48(c, q('8A5638'), w, ink); path(c, ('M', -1.06, .06), ('C', -1.20, -.72, -.62, -1.18, .02, -1.16), ('C', .66, -1.18, 1.20, -.72, 1.06, .06), ('C', .92, -.36, .62, -.62, .10, -.66), ('C', -.42, -.66, -.88, -.36, -1.06, .06), 'Z'); fs48(c, q('B9B4C6'), w, ink); [(path(c, ('M', a, -.70 - .1 * abs(a)), ('C', a * 1.3, -.95, a * .9, -1.1, a * .7, -1.13)), st48(c, ink, .045, .5)) for a in (-.6, -.2, .3, .7)]
    lx, ly = look[0] * .13, look[1] * .12
    for k in (-1, 1):
        ex, ey = k * .36, .06
        if blink > .5: line(c, [(ex - .15, ey), (ex + .15, ey)], .09, ink)
        else: oval(c, ex, ey, .19, .17); fs48(c, (1, 1, 1), .055, ink); c.new_path(); c.arc(ex + lx * .8, ey + ly * .7, .085, 0, 7); fillc(c, ink); c.new_path(); c.arc(ex + lx * .8 + .03, ey + ly * .7 - .04, .028, 0, 7); fillc(c, (1, 1, 1))
        c.new_path(); c.arc(ex, ey, .275, 0, 7); st48(c, q('E8553A'), .075); line(c, [(ex - k * .17, ey - .36 + .10 * brow), (ex + k * .19, ey - .40 - .07 * brow)], .085, q('8E899E'))
    line(c, [(-.10, .03), (.10, .03)], .07, q('E8553A')); path(c, ('M', -.03, .14), ('C', .10, .26, .12, .34, -.02, .36)); st48(c, ink, .055, .8)
    if talk > .08: oval(c, lx * .5, .62, .15, .045 + .14 * talk); fs48(c, q('6A2434'), .06, ink)
    elif mouth == 'hm': line(c, [(-.14, .64), (.16, .58)], .085, ink)
    elif mouth == 'o': oval(c, 0, .62, .09, .10); fs48(c, q('6A2434'), .06, ink)
    else: c.new_path(); c.arc(0, .44, .24, .6, 2.54); st48(c, ink, .085)
    c.restore()
    if hands: [glove48(c, (x + k * r * 1.02, y + r * 1.95), (x + k * r * 1.5 + (h[0] - x) * .15, y + r * 3.1), h, r * .62, -k, lit, .35) if h else None for k, h in zip((-1, 1), hands)]
def teeth48(c, x, y, r, rot, a, lw=9, col='39E07A'):
    """Three green arcs: the shape of the bite."""
    P = [(x + r * (p * math.cos(rot) - b * math.sin(rot)), y + r * (p * math.sin(rot) + b * math.cos(rot)), r * q) for p, b, q in BITE48]; c.save(); [(c.new_path(), c.arc(X, Y, R_, rot + .55, rot + math.pi - .55), st48(c, INK, lw * 2.3, a)) for X, Y, R_ in P]; [(c.new_path(), c.arc(X, Y, R_, rot + .55, rot + math.pi - .55), st48(c, col, lw * 1.2, a)) for X, Y, R_ in P]; c.restore()
def table48(c, y=1150, lit=1.0):
    rr(c, -60, y, 1200, 70, 14); fs48(c, mt('D9A262', lit), 15); line(c, [(-40, y + 22), (1120, y + 22)], 8, rgb('F6D6A0'), .7); c.rectangle(-60, y + 76, 1200, 900); lgrad(c, 0, y + 70, 0, y + 700, ((0, 'B5784A'), (1, '7E4C34'))); c.fill(); [line(c, [(x, y + 84), (x, 2000)], 7, INK, .25) for x in range(40, 1100, 170)]

def earbite48(x, y, s, tilt=0.0):
    """Where the bite in its ear is, for a bat at x, y: middle, size and direction (for teeth48)."""
    a, b = .10, -.60; r_ = .34; u, v = .56 + a * math.cos(r_) - b * math.sin(r_), -.72 + a * math.sin(r_) + b * math.cos(r_); return x + s * (u * math.cos(tilt) - v * math.sin(tilt)), y + s * (u * math.sin(tilt) + v * math.cos(tilt)), s * .31, r_ + .20 + tilt
def peachbite48(x, y, s, rot=0.0, rb=-.55): u, v = .80, -.52; return x + s * (u * math.cos(rot) - v * math.sin(rot)), y + s * (u * math.sin(rot) + v * math.cos(rot)), s * .46, rb + 1.25 + rot
def roll48(c, x, y, r, lit=1.0): c.new_path(); c.arc(x, y, r, 0, 7); fs48(c, mt('F1E2B0', lit), r * .22, mink(lit)); c.new_path(); c.arc(x, y, r * .42, 0, 7); fs48(c, mt('B5763C', lit), r * .18, mink(lit))
def handset48(c, x, y, s, rot=0.0, lit=1.0): c.save(); c.translate(x, y); c.rotate(rot); rr(c, -s * .30, -s * .62, s * .60, s * 1.24, s * .12); fs48(c, mt('3A3F66', lit), s * .09, mink(lit)); rr(c, -s * .22, -s * .50, s * .44, s * .94, s * .05); fs48(c, 'BFE4F4', s * .04, mink(lit)); c.restore()
def armdark48(c, A, w=88, thumb=1, turn=0.0, only=None):
    """An arm of the one with the light: a sleeve, and a hand with a thumb. thumb: which side it is on; turn: how the hand is bent. only: 'hand' or 'arm'."""
    K, G = (.05, .07, .19), rgb('FFE2A0'); h = A[-1]; d = math.atan2(h[1] - A[-2][1], h[0] - A[-2][0]) + turn
    if only != 'hand': line(c, A, w + 15, G); line(c, A, w, K)
    c.save(); c.translate(*h); c.rotate(d)
    def hand(o): oval(c, w * .34, 0, w * .74 + o, w * .54 + o); c.fill(); c.set_line_cap(cairo.LINE_CAP_ROUND); c.new_path(); c.move_to(w * .15, thumb * w * .25); c.line_to(w * .62, thumb * w * .86); c.set_line_width(w * .42 + 2 * o); c.stroke()
    c.set_source_rgb(*G); hand(7.5); c.set_source_rgb(*K); hand(0); line(c, [(-w * .2, 0), (w * .1, 0)], w * .9, K) if only != 'hand' else None; [line(c, [(w * .62, w * y), (w * .92, w * y)], 5, G, .45) for y in (-.18, .10)]; c.restore()
