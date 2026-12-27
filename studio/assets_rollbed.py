"""Set pieces for Night 33 (an earthquake, and a bed with wheels): a brass bed with a patchwork quilt from the side, the front, behind, above and from its wheels, him in it with a pillow over his head,
a town on hills by the sea at night, before dawn, at sunrise and by day: a very steep street seen down to the pier (`street33`), the same hill from the side (`slope33`), his bedroom with a hole in the wall that has the shape of a bed, a sheet with the official rules, a movie theater, the end of a pier,
a sidewalk sale in front of a bed store, a seller, a lady who bounces, her room with a cat."""
from assets import *
from assets_moose import path, flip_x, rrect_, mt, mink
from assets_ice import lgrad, soft, sun_, rays, QUILT
from assets_ski import cross_, tick_, shake
from assets_cave import soundword
from assets_tide import boot29, foot29
from assets_sea import torch
from assets_poles import side26, folk26, face26
from assets_street import cat_sit, cat_head
from runstory import carrier, bow, RIB

def fd(a, b, k): return mix(rgb(a) if isinstance(a, str) else a, rgb(b) if isinstance(b, str) else b, clamp(k))
def col_(v): return rgb(v) if isinstance(v, str) else v
TOD33 = {
 'night': dict(sky=('060A1E', '101A42', '223068', '3C4A8C', '56609E'), sea=('5A6CB0', '223468', '0E1838', '080E24'), road=('4A4F7A', '363A62', '242848'), walk=('6A6F9A', '4C5080'), lit=.60, win=1.0, stars=1.0, glowc='FFC766', tree=('24504E', '16363C')),
 'late':  dict(sky=('121C4A', '34408A', '7A68AC', 'DA8A9C', 'FFC492'), sea=('F0A894', '7A6AA8', '2E3A74', '161E48'), road=('5E5E8C', '464872', '2E3058'), walk=('8084AE', '5E6292'), lit=.74, win=.7, stars=.4, glowc='FFC766', tree=('30605A', '1E4448')),
 'dawn':  dict(sky=('5A7CCC', 'A898D0', 'F4B4A4', 'FFDA98', 'FFF0C0'), sea=('FFE6B4', 'E4A89C', '8A84B8', '4A5A98'), road=('A89CB0', '847C9C', '5E5A84'), walk=('DCCCC8', 'B4A4B4'), lit=.94, win=.2, stars=0, glowc='FFE9A8', tree=('5C9A6C', '3E7458')),
 'day':   dict(sky=('3E8EDC', '84C0F0', 'C2E2F8', 'EAF4F6', 'FFF6E0'), sea=('D2EEF6', '6CB8DA', '3A88BA', '24648E'), road=('A6A8BC', '8A8CA4', '6A6C88'), walk=('E6E0DC', 'C6BEC0'), lit=1.0, win=0, stars=0, glowc='FFFFFF', tree=('62B070', '408A5A')),
}
_r33 = {}
def sky33(tod, w=1500, h=1700, hz=1000, seed=33):
    if ('sky', tod) in _r33: return _r33['sky', tod]
    P = TOD33[tod]; s, c = surface(w, h); R = random.Random(seed); n = len(P['sky']); vgrad(c, [(i / (n - 1), q) for i, q in enumerate(P['sky'])], 0, hz, w, h)
    if P['stars']: [(c.new_path(), c.arc(R.uniform(0, w), R.uniform(6, hz * .8), R.uniform(1.2, 3.4), 0, 7), fillc(c, (1, 1, 1), R.uniform(.25, .95) * P['stars'])) for _ in range(170)]
    if tod == 'day': [[(oval(c, x + r * a, y - r * b, r * q, r * q * .66), fillc(c, (1, 1, 1), .95)) for a, b, q in ((-1.4, 0, .7), (-.5, .35, 1.0), (.5, .25, .95), (1.4, 0, .66), (0, -.05, 1.1))] for x, y, r in ((300, 300, 60), (900, 420, 74), (1250, 240, 50), (620, 620, 48))]
    elif tod != 'night': [(rr(c, R.uniform(-100, w), hz * R.uniform(.35, .85), R.uniform(240, 620), 16, 8), fillc(c, mix(col_(P['sky'][3]), (1, 1, 1), .3), .5)) for _ in range(12)]
    _r33['sky', tod] = s; return s
def putsky33(c, tod, hz=900, dx=0.0): c.set_source_surface(sky33(tod), -210 + dx, hz - 1000); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint()
def sea33(c, t, P, hz, y1=H + 60, x0=-300, x1=W + 300, moon_=None):
    c.rectangle(x0, hz, x1 - x0, y1 - hz); lgrad(c, 0, hz, 0, hz + max(260, (y1 - hz) * .7), ((0, P['sea'][0]), (.18, P['sea'][1]), (.6, P['sea'][2]), (1, P['sea'][3]))); c.fill(); R = random.Random(17)
    for i in range(30): v = R.random() ** 1.6; y = hz + 6 + (y1 - hz) * v * .9; L_ = lerp(16, 130, v) * R.uniform(.5, 1.2); x = R.uniform(-80, W + 80) + 14 * math.sin(t * .8 + i); line(c, [(x - L_, y), (x + L_, y)], lerp(3, 7, v), mix(col_(P['sea'][0]), (1, 1, 1), .2), .30)
    if moon_: [line(c, [(moon_ - w + 8 * math.sin(t * 2 + i), hz + 12 + 20 * i), (moon_ + w + 8 * math.sin(t * 2 + i), hz + 12 + 20 * i)], 8, (1, .98, .88), .55 * (1 - i / 14)) for i, w in enumerate((26, 34, 22, 40, 30, 48, 36, 54, 40, 60, 44, 66))]

# ---------------- the bed ----------------
BR, BRD, BRL = 'E8B84A', 'B07E2C', 'FFE28E'      # brass
def tube33(c, P_, w, lit=1.0, lw=None):
    ink = mink(lit); lw = lw or w * .34; line(c, P_, w + 2 * lw, ink); line(c, P_, w, mt(BR, lit)); line(c, [(x - w * .18, y) for x, y in P_], w * .22, mt(BRL, lit), .8)
def knob33(c, x, y, r, lit=1.0): c.new_path(); c.arc(x, y, r, 0, 7); fill_stroke(c, mt(BR, lit), r * .30, mink(lit)); c.new_path(); c.arc(x - r * .3, y - r * .34, r * .28, 0, 7); fillc(c, mt(BRL, lit), .95)
def wheel33(c, x, y, r, ph=0.0, lit=1.0, fork=1.0, spin=0.0):
    """A small caster wheel. x, y: the ground under it. ph: how far it has turned."""
    ink = mink(lit); lw = r * .20
    if fork: path(c, ('M', x - r * .55, y - r * 2.7), ('L', x + r * .55, y - r * 2.7), ('L', x + r * .42, y - r * 1.0), ('L', x - r * .42, y - r * 1.0), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mt('9AA2BC', lit), lw, ink)
    c.new_path(); c.arc(x, y - r, r, 0, 7); fill_stroke(c, mt('3A3F5C', lit), lw, ink); c.new_path(); c.arc(x, y - r, r * .62, 0, 7); fill_stroke(c, mt('D8DCEA', lit), lw * .7, ink)
    if spin < .6: [line(c, [(x, y - r), (x + r * .52 * math.cos(ph + a), y - r + r * .52 * math.sin(ph + a))], lw * .6, ink) for a in (0, 2.09, 4.19)]
    else: [(c.new_path(), c.arc(x, y - r, r * .36, ph + a, ph + a + 1.2), c.set_source_rgba(*ink, .5), c.set_line_width(lw * .6), c.stroke()) for a in (0, 2.09, 4.19)]
    c.new_path(); c.arc(x, y - r, r * .16, 0, 7); fillc(c, ink)
def patch33(c, x0, y0, x1, y1, q, lit=1.0, off=0, skew=0.0):
    """Patches of the quilt inside whatever is clipped."""
    n, m = int((x1 - x0) / q) + 2, int((y1 - y0) / q) + 2
    for i in range(n):
        for j in range(m): X, Y = x0 + i * q + skew * j * q, y0 + j * q; c.rectangle(X, Y, q + 1, q + 1); fillc(c, mt(QUILT[(i * 2 + j * 3 + off) % 6], lit)); c.rectangle(X + q * .12, Y + q * .12, q * .76, q * .76); c.set_source_rgba(1, 1, 1, .50 * lit); c.set_line_width(q * .045); c.set_dash([q * .12, q * .10]); c.stroke(); c.set_dash([])
def pillow33(c, x, y, w, lit=1.0, squash=0.0, flap=0.0):
    """The pillow, as it lies over his head: soft corners that hang down. x, y: middle of its lower edge."""
    ink = mink(lit); h = w * (.40 - .10 * squash); f = flap * w * .05; path(c, ('M', x - w * .56, y + h * .30 + f), ('C', x - w * .60, y - h * .25, x - w * .46, y - h * .95, x, y - h * .98), ('C', x + w * .46, y - h * .95, x + w * .60, y - h * .25, x + w * .56, y + h * .30 - f), ('C', x + w * .48, y + h * .36, x + w * .36, y + h * .10, x + w * .24, y + h * .02), ('C', x + w * .10, y - h * .06, x - w * .10, y - h * .06, x - w * .24, y + h * .02), ('C', x - w * .36, y + h * .10, x - w * .48, y + h * .36, x - w * .56, y + h * .30 + f), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); lgrad(c, 0, y - h, 0, y + h * .3, ((0, mt('FFFFFF', lit)), (1, mt('CBD2EE', lit)))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(w * .042); c.stroke()
    [line(c, P_, w * .018, ink, .35) for P_ in ([(x - w * .34, y - h * .60), (x - w * .20, y - h * .34)], [(x + w * .30, y - h * .66), (x + w * .22, y - h * .36)], [(x - w * .02, y - h * .74), (x + w * .02, y - h * .46)])]
def under33(c, x, y, r, t=0.0, lit=1.0, pil=1.0, hold=1.0, look=(0, 0), mood='scared', lift=0.0, sides=(1, 1), **k):
    """His head with the pillow over it, chin on the edge of the bed. x, y: the middle of his head. lift: he lifts the pillow a little to see."""
    k.setdefault('halo', False); head(c, x, y, r, mood=mood, look=look, **k)
    if pil > .02:
        yy = y - r * .30 - lift * r * .55 - (1 - pil) * r * 3; pillow33(c, x, yy, r * 3.0, lit, .3 * hold, .4 * math.sin(t * 9))
        for s, on in zip((-1, 1), sides):
            if on: hx, hy = x + s * r * 1.22, y + r * .02 - lift * r * .50; sleeve(c, (x + s * r * 1.70, y + r * 1.02), (hx, hy), r * .86, s)
def bedside33(c, x, y, s, t=0.0, ph=0.0, spin=0.0, lit=.8, face=1, him=True, mood='scared', look=(1, 0), rot=0.0, hop=0.0, flut=0.0, ribbon=0.0, tag=None, feet=True, pil=1.0, lift=0.0, quilt_=True, hump=1.0):
    """The bed from the side, his head in front. x, y: the ground under its middle; s: its length; face: 1 it goes to the right. ph: turn of the wheels. tag: a price tag with these words."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(face, 1); r = s * .046; lw = s * .016; T_ = -s * .205 - hop; W_ = s * .5
    for X in (-W_ * .86, W_ * .86): wheel33(c, X, 0, r, ph * face, lit, 1, spin); (bow(c, X, -r * 2.2, r * 2.6, t, .3, clamp(lit + .15), ink) if ribbon > .5 else None)
    line(c, [(-W_ * .92, -r * 2.75), (W_ * .92, -r * 2.75)], s * .040 + 2 * lw, ink); line(c, [(-W_ * .92, -r * 2.75), (W_ * .92, -r * 2.75)], s * .040, q(BR))
    tube33(c, [(-W_, -r * 2.2), (-W_, -s * .46)], s * .026, lit); knob33(c, -W_, -s * .485, s * .028, lit)      # the tall end behind him
    rr(c, -W_ * .96, T_ - s * .075, W_ * 1.92, s * .125, s * .04); fill_stroke(c, q('F4F1EA'), lw, ink); [line(c, [(X, T_ - s * .06), (X, T_ + s * .035)], s * .006, q('A8B4D8')) for X in [-W_ * .9 + s * .07 * i for i in range(14)]]
    if feet and him: [foot29(c, -W_ * 1.02, T_ - s * .085 - s * .035 * j, s * .034, -1.9, lit, -1) for j in (0, 1)]
    if quilt_:      # the quilt: a long hill with him under it, and an edge that flies behind
        hy = T_ - s * (.075 + .110 * hump); f = flut * s * .05; E = [(W_ * .46, T_ + s * .070), (W_ * .20, T_ + s * .085), (-W_ * .10, T_ + s * .070), (-W_ * .42, T_ + s * .088), (-W_ * .74, T_ + s * .066 - f * .5), (-W_ * 1.00, T_ + s * .070 - f * (1 + .5 * math.sin(t * 13)))]
        Q_ = (('M', W_ * .50, T_ - s * .02), ('C', W_ * .46, hy + s * .01, W_ * .30, hy, W_ * .10, hy + s * .012), ('C', -W_ * .30, hy + s * .030, -W_ * .60, hy + s * .050, -W_ * .98, T_ - s * .080 - f), ('L', *E[5]), ('C', *E[4], *E[3], *E[2]), ('C', *E[1], *E[0], W_ * .50, T_ - s * .02), 'Z'); path(c, *Q_); c.save(); c.clip(); patch33(c, -W_ * 1.1, hy - s * .02, W_ * .6, T_ + s * .1, s * .085, lit, 2, .06); lgrad(c, 0, hy, 0, T_ + s * .1, ((0, (1, 1, 1), .16), (.5, ink, 0), (1, ink, .34))); c.paint(); c.restore(); path(c, *Q_); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    if him:
        R_ = s * .098; hx, hy = W_ * .66, T_ - s * .135; c.save(); (c.translate(hx, 0), c.scale(face, 1), c.translate(-hx, 0)); under33(c, hx, hy, R_, t, lit, pil, 1, (look[0] * face, look[1]), mood, lift, sides=(1, 1)); c.restore()
    tube33(c, [(W_, -r * 2.2), (W_, -s * .285 - hop * .3)], s * .026, lit); knob33(c, W_, -s * .310 - hop * .3, s * .028, lit)
    if tag: a = .12 * math.sin(t * 2.4); c.save(); c.translate(W_, -s * .27); c.rotate(a * face); c.scale(face, 1); line(c, [(0, 0), (0, s * .055)], s * .008, ink); rr(c, -s * .085, s * .05, s * .17, s * .085, s * .014); fill_stroke(c, PAPER, lw * .8, ink); text(c, tag, 0, s * .110, s * .055, EMBER_D); c.restore()
    c.restore()
def bedfront33(c, x, y, s, t=0.0, ph=0.0, spin=0.0, lit=.8, mood='scared', look=(0, 0), hop=0.0, lift=0.0, pil=1.0, tilt=0.0, ribbon=0.0, tag=None, him=True, knobs=(1, 1), hands=(1, 1), rail=True, **k):
    """The bed from the front, rolling at us. x, y: the ground under it; s: its width."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(tilt); r = s * .078; lw = s * .026; T_ = -s * .50 - hop
    path(c, ('M', -s * .47, T_ - s * .14), ('C', -s * .40, T_ - s * .34, s * .40, T_ - s * .34, s * .47, T_ - s * .14), ('L', s * .55, T_ + s * .20), ('L', -s * .55, T_ + s * .20), 'Z'); c.save(); c.clip(); patch33(c, -s * .6, T_ - s * .36, s * .6, T_ + s * .22, s * .15, lit, 1); c.set_source_rgba(*ink, .16); c.paint(); c.restore(); path(c, ('M', -s * .47, T_ - s * .14), ('C', -s * .40, T_ - s * .34, s * .40, T_ - s * .34, s * .47, T_ - s * .14), ('L', s * .55, T_ + s * .20), ('L', -s * .55, T_ + s * .20), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    for k_ in (-1, 1):
        X = k_ * s * .44; path(c, ('M', X - r * .6, -r * 3.0), ('L', X + r * .6, -r * 3.0), ('L', X + r * .46, -r * .9), ('L', X - r * .46, -r * .9), 'Z'); fill_stroke(c, q('9AA2BC'), lw * .7, ink); rr(c, X - r * .40, -r * 2.0, r * .80, r * 2.0, r * .30); fill_stroke(c, q('3A3F5C'), lw * .8, ink); [line(c, [(X - r * .34, -r * (.3 + .42 * ((ph * .5 + j / 4) % 1) * 4)), (X + r * .34, -r * (.3 + .42 * ((ph * .5 + j / 4) % 1) * 4))], lw * .4, q('8A90AE'), .8) for j in range(4) if .3 + .42 * ((ph * .5 + j / 4) % 1) * 4 < 1.9]
        if ribbon > .5: bow(c, X, -r * 2.5, r * 2.4, t, .3, clamp(lit + .15), ink)
    rr(c, -s * .47, T_ + s * .02, s * .94, s * .20, s * .05); fill_stroke(c, q('F4F1EA'), lw, ink); [line(c, [(X, T_ + s * .05), (X, T_ + s * .19)], s * .012, q('A8B4D8')) for X in [-s * .40 + s * .10 * i for i in range(9)]]
    if him: under33(c, 0, T_ - s * .165, s * .175, t, lit, pil, 1, look, mood, lift, sides=hands, **k)
    if rail:
        for w_, col in ((s * .040 + 2 * lw * .7, ink), (s * .040, q(BR))): line(c, [(-s * .50, T_ + s * .10), (-s * .25, T_ + s * .055), (0, T_ + s * .042), (s * .25, T_ + s * .055), (s * .50, T_ + s * .10)], w_, col)
        line(c, [(-s * .50, -r * 3.0), (s * .50, -r * 3.0)], s * .044 + 2 * lw * .7, ink); line(c, [(-s * .50, -r * 3.0), (s * .50, -r * 3.0)], s * .044, q(BR)); [tube33(c, [(X, T_ + s * .09 - s * .035 * (1 - (X / (s * .5)) ** 2)), (X, -r * 3.1)], s * .022, lit, s * .012) for X in (-s * .34, -s * .17, 0, s * .17, s * .34)]
        for k_, on in zip((-1, 1), knobs): X = k_ * s * .50; tube33(c, [(X, -r * 2.6), (X, T_ - s * .02)], s * .042, lit, s * .016); (knob33(c, X, T_ - s * .055, s * .046, lit) if on else None)
    if tag: a = .10 * math.sin(t * 2.4); c.save(); c.translate(s * .34, T_ + s * .07); c.rotate(a); line(c, [(0, 0), (0, s * .08)], s * .012, ink); rr(c, -s * .13, s * .07, s * .26, s * .15, s * .02); fill_stroke(c, PAPER, lw * .7, ink); text(c, tag, 0, s * .175, s * .095, EMBER_D); c.restore()
    c.restore()
def bedback33(c, x, y, s, t=0.0, ph=0.0, lit=.8, hop=0.0, tilt=0.0, wig=0.0):
    """The bed from behind, rolling away: the tall end with its bars, two bare feet, a hill of quilt and the top of a pillow."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(tilt); r = s * .078; lw = s * .026; T_ = -s * .50 - hop; pillow33(c, 0, T_ - s * .34, s * .46, lit); [(c.new_path(), c.arc(k * s * .20, T_ - s * .33, s * .042, 0, 7), fill_stroke(c, mt(EMBER, lit), lw * .7, ink)) for k in (-1, 1)]
    B_ = (('M', -s * .47, T_ + s * .06), ('C', -s * .42, T_ - s * .20, -s * .22, T_ - s * .38, 0, T_ - s * .38), ('C', s * .22, T_ - s * .38, s * .42, T_ - s * .20, s * .47, T_ + s * .06), ('L', s * .56, T_ + s * .22), ('L', -s * .56, T_ + s * .22), 'Z'); path(c, *B_); c.save(); c.clip(); patch33(c, -s * .6, T_ - s * .40, s * .6, T_ + s * .24, s * .15, lit, 3); c.restore(); path(c, *B_); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    [foot29(c, k * s * .12, T_ - s * .02, s * .085, .12 * k + .1 * math.sin(t * 9 + k) * wig, lit, k, True, wig=t if wig else 0) for k in (-1, 1)]
    for k_ in (-1, 1): X = k_ * s * .44; rr(c, X - r * .40, -r * 2.0, r * .80, r * 2.0, r * .30); fill_stroke(c, q('3A3F5C'), lw * .8, ink)
    line(c, [(-s * .50, -r * 3.0), (s * .50, -r * 3.0)], s * .044 + 2 * lw * .7, ink); line(c, [(-s * .50, -r * 3.0), (s * .50, -r * 3.0)], s * .044, q(BR)); top = [(-s * .50, T_ - s * .02), (-s * .28, T_ - s * .11), (0, T_ - s * .14), (s * .28, T_ - s * .11), (s * .50, T_ - s * .02)]; [line(c, top, w_, col) for w_, col in ((s * .040 + 2 * lw * .7, ink), (s * .040, q(BR)))]; [tube33(c, [(X, T_ - s * .02 - s * .11 * (1 - (X / (s * .5)) ** 2)), (X, -r * 3.1)], s * .020, lit, s * .012) for X in (-s * .36, s * .36, -s * .25, s * .25)]
    for k_ in (-1, 1): X = k_ * s * .50; tube33(c, [(X, -r * 2.6), (X, T_ - s * .10)], s * .042, lit, s * .016); knob33(c, X, T_ - s * .135, s * .046, lit)
    c.restore()

# ---------------- the street, from the top of the hill down to the pier ----------------
VX33, VY33, CAMH = 540, 806, 1180
HC = ('E8907C', 'F2C86A', '7FB4C8', 'B48CC8', '8CC49A', 'F0A8B8', 'E6DCC8', '6E9ED8')
def pr33(X, d, h=0.0): s = 1 / d; return VX33 + X * s, VY33 + (CAMH - h) * s
def facade33(c, sd, d0, d1, col, P, t, seed=0, Hh=1500, XR=620):
    """One house front along the street, in perspective. sd: -1 left, 1 right; d0 near, d1 far."""
    ink = mink(P['lit']); R = random.Random(seed); C = mt(col, P['lit']); X = sd * XR; q = lambda u, v: pr33(X, 1 / lerp(1 / d0, 1 / d1, u) if False else lerp(d0, d1, u), v); A = [q(0, 0), q(0, Hh), q(1, Hh), q(1, 0)]; poly(c, A); lgrad(c, A[0][0], 0, A[3][0], 0, ((0, mix(C, INK, .10)), (1, mix(C, INK, .30)))); c.fill_preserve(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*ink); c.set_line_width(max(3, 13 / d0)); c.stroke()
    rf = [q(-.02, Hh), q(.5, Hh + 330), q(1.02, Hh)]; poly(c, rf); fill_stroke(c, mix(C, INK, .45), max(3, 11 / d0), ink)
    for fl in (0, 1, 2):
        for u0, u1 in ((.10, .40), (.58, .88)):
            v0, v1 = 180 + fl * 440, 460 + fl * 440
            if v1 > Hh - 40: continue
            if fl == 0 and u0 > .5: W_ = [q(u0, 0), q(u0, 420), q(u1, 420), q(u1, 0)]; poly(c, W_); fill_stroke(c, mt(('8A3E3A', '2E5E7A', '3E6A4A')[seed % 3], P['lit']), max(2, 9 / d0), ink); continue
            W_ = [q(u0, v0), q(u0, v1), q(u1, v1), q(u1, v0)]; on = R.random() < .45; poly(c, W_); fill_stroke(c, mix(mt('5A6A9A', P['lit']), rgb('FFD27A'), .9 * P['win'] * on), max(2, 9 / d0), ink); m0, m1 = q((u0 + u1) / 2, v0), q((u0 + u1) / 2, v1); line(c, [m0, m1], max(2, 6 / d0), ink)
    line(c, [q(0, Hh - 60), q(1, Hh - 60)], max(2, 10 / d0), mix(C, (1, 1, 1), .35), .8)
DS33 = [1.0, 1.42, 2.0, 2.8, 3.9, 5.5, 7.8, 11.0, 15.0]
def street33(c, t, tod='night', roll=0.0, hz=640, lamps=True, moon_=(800, 420), sway=0.0, lights=True):
    """Down the street to the pier and the sea. roll: how far we have come (houses move toward us)."""
    P = TOD33[tod]; ink = mink(P['lit']); putsky33(c, tod, hz); (moon(c, moon_[0], moon_[1], 62) if tod == 'night' and moon_ else None); sea33(c, t, P, hz, 1200, moon_=moon_[0] if tod == 'night' and moon_ else None); R = random.Random(2)
    poly(c, [(-300, hz + 4), (-300, hz - 60), (-60, hz - 90), (180, hz - 40), (330, hz + 4)]); fillc(c, mix(col_(P['sky'][2]), INK, .25)); poly(c, [(900, hz + 4), (1010, hz - 44), (1180, hz - 80), (1400, hz - 60), (1400, hz + 4)]); fillc(c, mix(col_(P['sky'][2]), INK, .25)); [(c.new_path(), c.arc(R.uniform(-60, 300), hz - R.uniform(4, 40), 3, 0, 7), fillc(c, P['glowc'], .8 * P['win'])) for _ in range(18)]; [(c.new_path(), c.arc(R.uniform(930, 1140), hz - R.uniform(4, 40), 3, 0, 7), fillc(c, P['glowc'], .8 * P['win'])) for _ in range(14)]
    far = 15.0; a, b = pr33(-300, far), pr33(300, far); poly(c, [(a[0] - 200, a[1]), (b[0] + 200, b[1]), (b[0] + 700, 1000), (a[0] - 700, 1000)]); fillc(c, mix(col_(P['walk'][1]), INK, .25))      # the front by the water
    py = pr33(0, far)[1]; poly(c, [(526, py), (532, py - 74), (548, py - 74), (554, py)]); fillc(c, mix(mt('8A6A58', P['lit']), INK, .1)); [(line(c, [(X, py - 74 + 20 * i), (X, py - 88 + 18 * i)], 3, ink), glow(c, X, py - 90 + 18 * i, 26, rgb(P['glowc']), .8 * P['win'])) for i in range(4) for X in (531 - 1.5 * i, 549 + 1.5 * i)]      # the pier
    for sd in (-1, 1): poly(c, [pr33(sd * 430, .7), pr33(sd * 430, far), pr33(sd * 640, far), pr33(sd * 640, .7)]); fillc(c, mix(col_(P['walk'][0]), col_(P['walk'][1]), .5))
    poly(c, [pr33(-430, .62), pr33(-430, far), pr33(430, far), pr33(430, .62)]); lgrad(c, 0, VY33, 0, H, ((0, P['road'][0]), (.5, P['road'][1]), (1, P['road'][2]))); c.fill()
    for i in range(16):
        d = (i + 1 - roll % 1) * .9 + .3
        if d > .55: poly(c, [pr33(-12, d), pr33(-12, d + .38), pr33(12, d + .38), pr33(12, d)]); fillc(c, mix(col_(P['walk'][0]), rgb('FFE28E'), .4), .8)
    for sd in (-1, 1): line(c, [pr33(sd * 430, .62), pr33(sd * 430, far)], 7, ink, .7)
    k0 = int(roll / 1.0); hs = []
    for i in range(11, -1, -1):
        d0, d1 = .62 + 1.12 * i - (roll % 1.12), .62 + 1.12 * (i + .94) - (roll % 1.12)
        if d1 < .45: continue
        d0 = max(.42, d0); n = i + int(roll / 1.12)
        for sd in (-1, 1): facade33(c, sd, d0, d1, HC[(n * 3 + (sd > 0) * 5) % 8], P, t, n * 2 + (sd > 0), Hh=1330 + 170 * ((n * 7 + (sd > 0) * 3) % 3) / 2)
        if lamps and n % 2 == 0:
            for sd in (-1, 1): d = d1 + .1; x0, y0 = pr33(sd * 470, d); x1, y1 = pr33(sd * 470, d, 760); x2, y2 = pr33(sd * 400, d, 800); line(c, [(x0, y0), (x1, y1), (x2, y2)], max(3, 22 / d), ink); (glow(c, x2, y2, 300 / d, rgb(P['glowc']), .8 * P['win']), c.new_path(), c.arc(x2, y2, max(3, 26 / d), 0, 7), fillc(c, 'FFF3C9')) if lights and P['win'] > .1 else None
    return P
