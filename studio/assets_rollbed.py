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
def flatpillow33(c, x, y, w, lit=1.0, rot=0.0):
    """A pillow from above. x, y: its middle."""
    ink = mink(lit); h = w * .60; c.save(); c.translate(x, y); c.rotate(rot); path(c, ('M', -w * .50, -h * .50), ('C', -w * .2, -h * .42, w * .2, -h * .42, w * .50, -h * .50), ('C', w * .45, -h * .2, w * .45, h * .2, w * .50, h * .50), ('C', w * .2, h * .42, -w * .2, h * .42, -w * .50, h * .50), ('C', -w * .45, h * .2, -w * .45, -h * .2, -w * .50, -h * .50), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); lgrad(c, 0, -h * .5, 0, h * .5, ((0, mt('FFFFFF', lit)), (1, mt('CBD2EE', lit)))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(w * .036); c.stroke(); [line(c, P_, w * .016, ink, .35) for P_ in ([(-w * .36, -h * .30), (-w * .20, -h * .16)], [(w * .34, -h * .30), (w * .20, -h * .14)], [(-w * .34, h * .30), (-w * .20, h * .14)], [(w * .36, h * .28), (w * .22, h * .16)])]; c.restore()
def under33(c, x, y, r, t=0.0, lit=1.0, pil=1.0, hold=1.0, look=(0, 0), mood='scared', lift=0.0, sides=(1, 1), **k):
    """His head with the pillow over it, chin on the edge of the bed. x, y: the middle of his head. lift: he lifts the pillow a little to see."""
    k.setdefault('halo', False); head(c, x, y, r, mood=mood, look=look, **k)
    if pil > .02:
        yy = y - r * .30 - lift * r * .55 - (1 - pil) * r * 3; pillow33(c, x, yy, r * 3.0, lit, .3 * hold, .4 * math.sin(t * 9))
        for s, on in zip((-1, 1), sides):
            if on: hx, hy = x + s * r * 1.22, y + r * .02 - lift * r * .50; sleeve(c, (x + s * r * 1.70, y + r * 1.02), (hx, hy), r * .86, s)
def bedside33(c, x, y, s, t=0.0, ph=0.0, spin=0.0, lit=.8, face=1, him=True, mood='scared', look=(1, 0), rot=0.0, hop=0.0, flut=0.0, ribbon=0.0, tag=None, feet=True, pil=1.0, lift=0.0, quilt_=True, hump=1.0, jump=0.0, arms=(1, 1)):
    """The bed from the side, his head in front. x, y: the ground under its middle; s: its length; face: 1 it goes to the right. ph: turn of the wheels. tag: a price tag with these words."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(face, 1); r = s * .046; lw = s * .016; T_ = -s * .205 - hop; W_ = s * .5
    for X in (-W_ * .86, W_ * .86): wheel33(c, X, 0, r, ph * face, lit, 1, spin); (bow(c, X, -r * 2.2, r * 2.6, t, .3, clamp(lit + .15), ink) if ribbon > .5 else None)
    line(c, [(-W_ * .92, -r * 2.75), (W_ * .92, -r * 2.75)], s * .040 + 2 * lw, ink); line(c, [(-W_ * .92, -r * 2.75), (W_ * .92, -r * 2.75)], s * .040, q(BR))
    tube33(c, [(-W_, -r * 2.2), (-W_, -s * .46)], s * .026, lit); knob33(c, -W_, -s * .485, s * .028, lit)      # the tall end behind him
    rr(c, -W_ * .96, T_ - s * .075, W_ * 1.92, s * .125, s * .04); fill_stroke(c, q('F4F1EA'), lw, ink); [line(c, [(X, T_ - s * .06), (X, T_ + s * .035)], s * .006, q('A8B4D8')) for X in [-W_ * .9 + s * .07 * i for i in range(14)]]
    if feet and him: [foot29(c, -W_ * 1.02, T_ - s * .085 - s * .035 * j, s * .034, -1.9, lit, -1) for j in (0, 1)]
    if quilt_:      # the quilt: a long hill with him under it, and an edge that flies behind
        hy = T_ - s * (.075 + .110 * hump) - jump * .55; f = flut * s * .05; E = [(W_ * .46, T_ + s * .070), (W_ * .20, T_ + s * .085), (-W_ * .10, T_ + s * .070), (-W_ * .42, T_ + s * .088), (-W_ * .74, T_ + s * .066 - f * .5), (-W_ * 1.00, T_ + s * .070 - f * (1 + .5 * math.sin(t * 13)))]
        Q_ = (('M', W_ * .50, T_ - s * .02), ('C', W_ * .46, hy + s * .01, W_ * .30, hy, W_ * .10, hy + s * .012), ('C', -W_ * .30, hy + s * .030, -W_ * .60, hy + s * .050, -W_ * .98, T_ - s * .080 - f), ('L', *E[5]), ('C', *E[4], *E[3], *E[2]), ('C', *E[1], *E[0], W_ * .50, T_ - s * .02), 'Z'); path(c, *Q_); c.save(); c.clip(); patch33(c, -W_ * 1.1, hy - s * .02, W_ * .6, T_ + s * .1, s * .085, lit, 2, .06); lgrad(c, 0, hy, 0, T_ + s * .1, ((0, (1, 1, 1), .16), (.5, ink, 0), (1, ink, .34))); c.paint(); c.restore(); path(c, *Q_); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    if him:
        R_ = s * .098; hx, hy = W_ * .66, T_ - s * .135 - jump; c.save(); (c.translate(hx, 0), c.scale(face, 1), c.translate(-hx, 0)); under33(c, hx, hy, R_, t, lit, pil, 1, (look[0] * face, look[1]), mood, lift, sides=arms); c.restore()
    tube33(c, [(W_, -r * 2.2), (W_, -s * .285 - hop * .3)], s * .026, lit); knob33(c, W_, -s * .310 - hop * .3, s * .028, lit)
    if tag: a = .12 * math.sin(t * 2.4); c.save(); c.translate(W_, -s * .27); c.rotate(a * face); c.scale(face, 1); line(c, [(0, 0), (0, s * .055)], s * .008, ink); rr(c, -s * .085, s * .05, s * .17, s * .085, s * .014); fill_stroke(c, PAPER, lw * .8, ink); text(c, tag, 0, s * .110, s * .055, EMBER_D); c.restore()
    c.restore()
def bedfront33(c, x, y, s, t=0.0, ph=0.0, spin=0.0, lit=.8, mood='scared', look=(0, 0), hop=0.0, lift=0.0, pil=1.0, tilt=0.0, ribbon=0.0, tag=None, him=True, knobs=(1, 1), hands=(1, 1), rail=True, grip=True, sit=None, **k):
    """The bed from the front, rolling at us. x, y: the ground under it; s: its width."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(tilt); r = s * .078; lw = s * .026; T_ = -s * .50 - hop
    path(c, ('M', -s * .47, T_ - s * .14), ('C', -s * .40, T_ - s * .34, s * .40, T_ - s * .34, s * .47, T_ - s * .14), ('L', s * .55, T_ + s * .20), ('L', -s * .55, T_ + s * .20), 'Z'); c.save(); c.clip(); patch33(c, -s * .6, T_ - s * .36, s * .6, T_ + s * .22, s * .15, lit, 1); c.set_source_rgba(*ink, .16); c.paint(); c.restore(); path(c, ('M', -s * .47, T_ - s * .14), ('C', -s * .40, T_ - s * .34, s * .40, T_ - s * .34, s * .47, T_ - s * .14), ('L', s * .55, T_ + s * .20), ('L', -s * .55, T_ + s * .20), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    for k_ in (-1, 1):
        X = k_ * s * .44; path(c, ('M', X - r * .6, -r * 3.0), ('L', X + r * .6, -r * 3.0), ('L', X + r * .46, -r * .9), ('L', X - r * .46, -r * .9), 'Z'); fill_stroke(c, q('9AA2BC'), lw * .7, ink); rr(c, X - r * .40, -r * 2.0, r * .80, r * 2.0, r * .30); fill_stroke(c, q('3A3F5C'), lw * .8, ink); [line(c, [(X - r * .34, -r * (.3 + .42 * ((ph * .5 + j / 4) % 1) * 4)), (X + r * .34, -r * (.3 + .42 * ((ph * .5 + j / 4) % 1) * 4))], lw * .4, q('8A90AE'), .8) for j in range(4) if .3 + .42 * ((ph * .5 + j / 4) % 1) * 4 < 1.9]
        if ribbon > .5: bow(c, X, -r * 2.5, r * 2.4, t, .3, clamp(lit + .15), ink)
    rr(c, -s * .47, T_ + s * .02, s * .94, s * .20, s * .05); fill_stroke(c, q('F4F1EA'), lw, ink); [line(c, [(X, T_ + s * .05), (X, T_ + s * .19)], s * .012, q('A8B4D8')) for X in [-s * .40 + s * .10 * i for i in range(9)]]
    if sit: sit(c, T_, s, lit)
    if him: under33(c, 0, T_ - s * .165, s * .175, t, lit, pil, 1, look, mood, lift, sides=hands, **k)
    if rail:
        for w_, col in ((s * .040 + 2 * lw * .7, ink), (s * .040, q(BR))): line(c, [(-s * .50, T_ + s * .10), (-s * .25, T_ + s * .055), (0, T_ + s * .042), (s * .25, T_ + s * .055), (s * .50, T_ + s * .10)], w_, col)
        line(c, [(-s * .50, -r * 3.0), (s * .50, -r * 3.0)], s * .044 + 2 * lw * .7, ink); line(c, [(-s * .50, -r * 3.0), (s * .50, -r * 3.0)], s * .044, q(BR)); [tube33(c, [(X, T_ + s * .09 - s * .035 * (1 - (X / (s * .5)) ** 2)), (X, -r * 3.1)], s * .022, lit, s * .012) for X in (-s * .34, -s * .17, 0, s * .17, s * .34)]
        for k_, on in zip((-1, 1), knobs): X = k_ * s * .50; tube33(c, [(X, -r * 2.6), (X, T_ - s * .02)], s * .042, lit, s * .016); (knob33(c, X, T_ - s * .055, s * .046, lit) if on else None)
    if him and pil < .02 and grip: [(line(c, [(k_ * s * .20, T_ + s * .04), (k_ * s * .27, T_ - s * .03)], s * .115, ink), line(c, [(k_ * s * .20, T_ + s * .04), (k_ * s * .27, T_ - s * .03)], s * .075, q(TEAL)), c.new_path(), c.arc(k_ * s * .26, T_ + s * .055, s * .058, 0, 7), fill_stroke(c, q(EMBER), lw * .8, ink)) for k_ in (-1, 1)]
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
class view33:
    """with view33(x, y, height): the street seen another way (its vanishing point, and how high we are)."""
    def __init__(s, x=540, y=806, h=1180): s.v = (x, y, h)
    def __enter__(s): global VX33, VY33, CAMH; s.o = (VX33, VY33, CAMH); VX33, VY33, CAMH = s.v
    def __exit__(s, *a): global VX33, VY33, CAMH; VX33, VY33, CAMH = s.o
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

# ---------------- his bedroom ----------------
def holepath33(c, x, y, s):
    """What is missing from the wall: two posts with knobs, a pillow, two elbows."""
    c.new_path(); q = lambda a, b: (x + a * s, y + b * s); pts = [('M', -.49, 0), ('L', -.555, -.02), ('L', -.555, -.50), ('C', -.61, -.53, -.61, -.63, -.54, -.635), ('C', -.47, -.63, -.46, -.56, -.475, -.52), ('L', -.42, -.62), ('C', -.40, -.70, -.33, -.74, -.27, -.76), ('C', -.27, -.96, -.14, -1.03, 0, -1.03), ('C', .14, -1.03, .27, -.96, .27, -.76), ('C', .33, -.74, .40, -.70, .42, -.62), ('L', .475, -.52), ('C', .46, -.56, .47, -.63, .54, -.635), ('C', .61, -.63, .61, -.53, .555, -.50), ('L', .555, -.02), ('L', .49, 0)]
    for p in pts:
        if p[0] == 'M': c.move_to(*q(*p[1:]))
        elif p[0] == 'L': c.line_to(*q(*p[1:]))
        else: c.curve_to(*q(*p[1:3]), *q(*p[3:5]), *q(*p[5:7]))
    c.close_path()
def cracks33(c, x, y, s, lit, seed=1, k=1.0, n=7, a0=0.0):
    R = random.Random(seed)
    for i in range(n):
        a = a0 + -math.pi * (.06 + .88 * (i + .5) / n) + R.uniform(-.1, .1); r0 = s * (.62 if abs(math.cos(a)) > .6 else 1.02) * .98; P_ = [(x + r0 * math.cos(a), y - s * .02 + r0 * math.sin(a))]
        for j in range(3): a += R.uniform(-.55, .55); L_ = s * R.uniform(.05, .11) * k; P_.append((P_[-1][0] + L_ * math.cos(a), P_[-1][1] + L_ * math.sin(a)))
        line(c, P_, s * .014, mink(lit), .85)
def lamp33(c, x, y0, L_, a, lit=.5, on=0.0, s=1.0):
    """A lamp that hangs from the ceiling. a: how far it swings."""
    ink = mink(lit); c.save(); c.translate(x, y0); c.rotate(a); line(c, [(0, -40), (0, L_)], 9 * s, ink); (glow(c, 0, L_ + 80 * s, 420 * s, rgb('FFD98A'), .8 * on) if on > .02 else None); c.new_path(); c.arc(0, L_ + 84 * s, 32 * s, 0, 7); fill_stroke(c, mix(mt('C8CCE0', lit), rgb('FFF6D8'), on), 8 * s, ink); path(c, ('M', -34 * s, L_), ('L', 34 * s, L_), ('L', 104 * s, L_ + 84 * s), ('L', -104 * s, L_ + 84 * s), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mix(mt('E8674F', lit), rgb('FF9A6A'), .5 * on), 11 * s, ink); line(c, [(-26 * s, L_ + 14 * s), (-78 * s, L_ + 76 * s)], 9 * s, (1, 1, 1), .22); c.restore()
def frame33(c, x, y, w, rot=0.0, lit=.5):
    """A picture of a quiet sea."""
    ink = mink(lit); h = w * .74; c.save(); c.translate(x, y); c.rotate(rot); line(c, [(-w * .30, -h * .5), (0, -h * .82), (w * .30, -h * .5)], 5, ink); rrect_(c, -w / 2, -h / 2, w, h, 6, mt('B07E4C', lit), 9, ink); rrect_(c, -w * .39, -h * .36, w * .78, h * .72, 3, mt('FFD9A0', lit), 6, ink); c.rectangle(-w * .39, h * .02, w * .78, h * .34); fillc(c, mt('3E8CB4', lit)); c.new_path(); c.arc(w * .1, h * .02, w * .13, math.pi, 0); fillc(c, mt('FF9A5A', lit)); [line(c, [(-w * .28 + w * .2 * i, h * (.12 + .07 * (i % 2))), (-w * .16 + w * .2 * i, h * (.12 + .07 * (i % 2)))], 5, (1, 1, 1), .6 * lit) for i in range(3)]; c.restore()
def window33(c, x, y, w, h, t, tod='night', lit=.6, flap=0.0, curt='E8B84A'):
    """A window with the town far below."""
    P = TOD33[tod]; ink = mink(lit); c.save(); c.rectangle(x, y, w, h); c.clip(); c.translate(x, y); g = cairo.LinearGradient(0, 0, 0, h); [g.add_color_stop_rgb(i / 4, *rgb(q)) for i, q in enumerate(P['sky'])]; c.set_source(g); c.paint(); R = random.Random(4)
    if P['stars']: [(c.new_path(), c.arc(R.uniform(0, w), R.uniform(0, h * .5), 2.6, 0, 7), fillc(c, (1, 1, 1), .8)) for _ in range(16)]; moon(c, w * .74, h * .24, w * .10)
    c.rectangle(0, h * .60, w, h); fillc(c, rgb(P['sea'][1])); [(rrect_(c, -20 + w * .17 * i, h * (.74 + .06 * ((i * 5) % 3)), w * .20, h, 2, mt(HC[i % 8], P['lit'] * .8), 5, ink), poly(c, [(-28 + w * .17 * i, h * (.745 + .06 * ((i * 5) % 3))), (-20 + w * .17 * i + w * .10, h * (.66 + .06 * ((i * 5) % 3))), (-12 + w * .17 * i + w * .20, h * (.745 + .06 * ((i * 5) % 3)))]), fillc(c, mix(mt(HC[(i + 3) % 8], P['lit'] * .5), INK, .3)), (rrect_(c, w * .17 * i + w * .04, h * (.80 + .06 * ((i * 5) % 3)), w * .05, h * .06, 1, rgb('FFD27A'), 2, ink) if i % 2 else None)) for i in range(7)]; c.restore()
    rrect_(c, x, y, w, h, 4, None, 16, ink) if False else (rr(c, x, y, w, h, 4), c.set_source_rgb(*ink), c.set_line_width(24), c.stroke(), rr(c, x, y, w, h, 4), c.set_source_rgb(*mt('F4F1EA', lit)), c.set_line_width(12), c.stroke()); line(c, [(x + w / 2, y), (x + w / 2, y + h)], 14, ink); line(c, [(x + w / 2, y), (x + w / 2, y + h)], 7, mt('F4F1EA', lit)); line(c, [(x, y + h * .5), (x + w, y + h * .5)], 14, ink); line(c, [(x, y + h * .5), (x + w, y + h * .5)], 7, mt('F4F1EA', lit))
    for k in (-1, 1): X = x + w / 2 + k * w * .62; f = 22 * math.sin(t * 7 + k) * flap; path(c, ('M', X - w * .16, y - 40), ('L', X + w * .16, y - 40), ('C', X + w * .20 + f, y + h * .4, X + w * .10 + f, y + h * .8, X + w * .20 + f * 1.6, y + h * 1.12), ('L', X - w * .18 + f * 1.6, y + h * 1.12), ('C', X - w * .10 + f, y + h * .8, X - w * .20 + f, y + h * .4, X - w * .16, y - 40), 'Z'); fill_stroke(c, mt(curt, lit), 11, ink); [line(c, [(X + j * w * .07, y - 20), (X + j * w * .07 + f, y + h * .5), (X + j * w * .07 + f * 1.5, y + h * 1.06)], 6, ink, .28) for j in (-1, 0, 1)]
    line(c, [(x - w * .42, y - 44), (x + w * 1.42, y - 44)], 22, ink); line(c, [(x - w * .42, y - 44), (x + w * 1.42, y - 44)], 11, mt(BR, lit))
def walls33(c, t, lit, fy, col=('464A8C', '34386E'), paper='5A60A8', floor=('7A5262', '4A3248'), seed=3, tilt=0.0):
    """Wallpaper and floor boards."""
    ink = mink(lit); c.rectangle(-300, -300, W + 600, fy + 320); lgrad(c, 0, -100, 0, fy, ((0, mt(col[0], lit)), (1, mt(col[1], lit)))); c.fill(); [(c.new_path(), c.arc(60 + 160 * i + 80 * (j % 2), 60 + 130 * j, 19, 0, 7), fillc(c, mt(paper, lit)), c.new_path(), c.arc(68 + 160 * i + 80 * (j % 2), 54 + 130 * j, 17, 0, 7), fillc(c, mt(mix(rgb(col[0]), rgb(col[1]), clamp((60 + 130 * j + 100) / (fy + 100))), lit))) for i in range(-1, 9) for j in range(-1, int(fy / 130))]
    c.rectangle(-300, fy, W + 600, H); lgrad(c, 0, fy, 0, H, ((0, mt(floor[0], lit)), (1, mt(floor[1], lit)))); c.fill(); rrect_(c, -320, fy - 46, W + 640, 50, 4, mt('E8E2EE', lit), 10, ink); [line(c, [(-300, fy + 34 + 62 * i + 8 * i * i), (W + 300, fy + 34 + 62 * i + 8 * i * i)], 6, ink, .55) for i in range(6)]; R = random.Random(seed); [line(c, [(X, fy + 34 + 62 * i + 8 * i * i), (X, fy + 34 + 62 * (i + 1) + 8 * (i + 1) ** 2)], 5, ink, .45) for i in range(5) for X in [R.uniform(-60, 200) + 420 * j for j in range(3)]]
def shards33(c, t, seed=2, n=15, a=1.0, x0=90, x1=990, y0=1250, y1=1700, glint=1.0, body=.5):
    """Broken glass on the floor. glint: how much of it catches the light, body: how much one sees of the rest."""
    R = random.Random(seed)
    for i in range(n):
        x, y, s, r = R.uniform(x0, x1), R.uniform(y0, y1), R.uniform(20, 58), R.uniform(0, 6.3); P_ = [(x + s * q * math.cos(r + b), y + s * q * .5 * math.sin(r + b)) for b, q in ((0, 1), (1.9, .62), (2.8, .8), (4.4, .55))]; poly(c, P_); fillc(c, rgb('BFD6F6'), .55 * a * body); poly(c, P_); c.set_source_rgba(.92, .97, 1, .9 * a * body); c.set_line_width(4); c.stroke(); g = max(0, math.sin(t * 3.1 + i * 2.4)) ** 6 * glint * a
        if g > .05: X, Y = P_[0]; L_ = 46 * g; [line(c, Q, 6, (1, 1, 1), g) for Q in ([(X - L_, Y), (X + L_, Y)], [(X, Y - L_), (X, Y + L_)])]
def bedtop33(c, x, y, s, t, lit=.7, flip=0.0, pil=0.0, mood='shock', hug=1.0):
    """The bed from above, the head end at the top. s: its width; flip: 0 he lies on his back, 1 on his face; pil: 0 to 1 the pillow comes over his head."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = s * .020; L_ = s * 1.72; rr(c, x - s * .54, y - L_ * .5 + s * .03, s * 1.12, L_ + s * .02, s * .06); fillc(c, (0, 0, .04), .42); rr(c, x - s * .48, y - L_ * .5, s * .96, L_, s * .06); fill_stroke(c, q('F4F1EA'), lw, ink); hy = y - L_ * .30; r = s * .165
    (flatpillow33(c, x, hy + s * .02, s * .70, lit) if pil < .02 else None); f = abs(math.cos(math.pi * flip)); up = math.sin(math.pi * flip)
    for k in (-1, 1): sleeve(c, (x + k * s * .16, hy + s * .24), (lerp(x + k * s * .36, x + k * s * .22, clamp(pil * 2 - 1) if pil else 0), lerp(hy + s * .10, hy + s * .01, clamp(pil * 2 - 1) if pil else 0)), s * .17, k)
    c.save(); c.translate(x, hy - up * s * .04); c.scale(max(.12, f), 1); head(c, 0, 0, r, mood=mood, face=flip < .5, halo=False, look=(0, 0)); c.restore()
    Q_ = (('M', x - s * .46, hy + s * .30), ('C', x - s * .20, hy + s * (.20 - .06 * up), x + s * .20, hy + s * (.20 - .06 * up), x + s * .46, hy + s * .30), ('L', x + s * .50, y + L_ * .49), ('C', x + s * .2, y + L_ * .515, x - s * .2, y + L_ * .50, x - s * .50, y + L_ * .49), 'Z'); path(c, *Q_); c.save(); c.clip(); patch33(c, x - s * .52, hy + s * .15, x + s * .52, y + L_ * .52, s * .148, lit, 1); w = .20 + .05 * up; path(c, ('M', x - s * w, hy + s * .24), ('C', x - s * (w + .06), y + s * .2, x - s * .14, y + L_ * .40, x, y + L_ * .43), ('C', x + s * .14, y + L_ * .40, x + s * (w + .06), y + s * .2, x + s * w, hy + s * .24), 'Z'); fillc(c, (1, 1, 1), .16); c.restore(); path(c, *Q_); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    if pil > .02: e = ease(pil); flatpillow33(c, lerp(x + s * 1.1, x, e), lerp(hy - s * .3, hy + s * .02, e) - s * .12 * math.sin(math.pi * e), s * .72, lit, .9 * (1 - e)); [(c.new_path(), c.arc(x + k * s * .22, hy + s * .01, s * .056, 0, 7), fill_stroke(c, mt(EMBER, lit), lw * .8, ink)) for k in (-1, 1)] if pil >= .98 else None
    for Y, b in ((y - L_ * .5, 0), (y + L_ * .5, 1)): line(c, [(x - s * .50, Y), (x + s * .50, Y)], s * .050 + 2 * lw, ink); line(c, [(x - s * .50, Y), (x + s * .50, Y)], s * .050, q(BR)); line(c, [(x - s * .48, Y - s * .012), (x + s * .48, Y - s * .012)], s * .012, q(BRL), .8); [knob33(c, x + k * s * .52, Y, s * .046, lit) for k in (-1, 1)]

# ---------------- an owl that comes along ----------------
def owl33(c, x, y, r, t=0.0, lit=.8, turn=0.0, blink=0.0, wide=1.0, wings=0.0, asleep=0.0, tilt=0.0):
    """Sits on something at x, y. turn: -1 to 1 where it looks (its head goes all the way); wings: 0 to 1 spread."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = .13; c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); c.set_line_join(cairo.LINE_JOIN_ROUND); [line(c, [(k * .30, -.10), (k * .30, .10)], .16, q('E8A040')) for k in (-1, 1)]
    if wings > .02:
        for k in (-1, 1): c.save(); c.translate(k * .62, -1.45); c.rotate(-k * (1.5 * wings + .25 * math.sin(t * 24) * wings)); path(c, ('M', -.2, 0), ('C', k * .5 - .1, .3, k * .3, 1.3, 0, 1.5), ('C', -.3 * k, 1.1, -.35 * k, .4, -.2, 0), 'Z'); fill_stroke(c, q('7A5238'), lw, ink); c.restore()
    path(c, ('M', -.70, -1.5), ('C', -.98, -.7, -.70, -.02, 0, 0), ('C', .70, -.02, .98, -.7, .70, -1.5), 'Z'); fill_stroke(c, q('9A6A48'), lw, ink); oval(c, 0, -.62, .46, .52); fillc(c, q('E8CFA8')); [line(c, [(dx - .09, dy), (dx, dy + .08), (dx + .09, dy)], .05, q('9A6A48')) for dx, dy in ((-.2, -.80), (.2, -.80), (0, -.62), (-.2, -.44), (.2, -.44))]
    for k in (-1, 1): poly(c, [(k * .74, -2.05), (k * .84, -2.72), (k * .30, -2.34)]); fill_stroke(c, q('7A5238'), lw, ink)
    c.save(); c.translate(0, -1.72); oval(c, 0, 0, .92, .74); fill_stroke(c, q('9A6A48'), lw, ink); lk = turn * .22
    for k in (-1, 1):
        ex = k * .40 + lk; c.new_path(); c.arc(ex, -.02, .40, 0, 7); fill_stroke(c, q('F6E6C8'), lw * .7, ink)
        if asleep > .5 or blink > .5: line(c, [(ex - .22, .02), (ex, .10), (ex + .22, .02)], .09, ink)
        else: c.new_path(); c.arc(ex, -.02, .27 * wide, 0, 7); fillc(c, q('FFC93A')); c.new_path(); c.arc(ex + turn * .08, -.02, .15 * wide, 0, 7); fillc(c, ink); c.new_path(); c.arc(ex + turn * .08 + .05, -.08, .05, 0, 7); fillc(c, (1, 1, 1))
    poly(c, [(lk - .13, .16), (lk + .13, .16), (lk, .44)]); fill_stroke(c, q('E8A040'), .07, ink); c.restore(); c.restore()

# ---------------- the rules ----------------
RULES33 = ('IN BED', 'OUTSIDE', 'DRIVING', 'IN A THEATER', 'NEAR THE SHORE')
def icon33(c, i, x, y, s, col=INK, col2='E8674F'):
    """0 bed, 1 house and tree, 2 car, 3 theater seat with a screen, 4 wave, 5 bed with a price tag."""
    w = s * .09; L_ = lambda P_, k=1.0: line(c, P_, w * k, col); c.save(); c.translate(x, y)
    if i in (0, 5): L_([(-s * .46, -s * .34), (-s * .46, s * .30)]); L_([(s * .46, -s * .10), (s * .46, s * .30)]); L_([(-s * .46, s * .12), (s * .46, s * .12)], 1.6); rr(c, -s * .02, -s * .12, s * .46, s * .20, s * .06); fillc(c, rgb(col2)); c.new_path(); c.arc(-s * .20, -s * .08, s * .13, 0, 7); fillc(c, col)
    elif i == 1: poly(c, [(-s * .50, -s * .04), (-s * .20, -s * .40), (s * .10, -s * .04)]); fillc(c, rgb(col2)); rrect_(c, -s * .40, -s * .04, s * .40, s * .38, 2, mix(rgb(col2), (1, 1, 1), .3), w * .5, col); L_([(s * .32, s * .34), (s * .32, 0)], 1.2); c.new_path(); c.arc(s * .32, -s * .14, s * .21, 0, 7); fillc(c, rgb('3E9A62'))
    elif i == 2: path(c, ('M', -s * .48, s * .16), ('L', -s * .46, -s * .04), ('L', -s * .26, -s * .08), ('L', -s * .12, -s * .30), ('L', s * .18, -s * .30), ('L', s * .32, -s * .08), ('L', s * .48, -s * .02), ('L', s * .48, s * .16), 'Z'); fillc(c, rgb(col2)); [(c.new_path(), c.arc(k * s * .27, s * .18, s * .12, 0, 7), fillc(c, col)) for k in (-1, 1)]
    elif i == 3: rrect_(c, -s * .46, -s * .40, s * .92, s * .40, 3, (1, 1, 1), w * .7, col); [(rr(c, dx - s * .11, s * .08, s * .22, s * .30, s * .06), fillc(c, rgb(col2))) for dx in (-s * .30, 0, s * .30)]
    elif i == 4: c.set_line_cap(cairo.LINE_CAP_ROUND); [(c.new_path(), c.move_to(-s * .46, yy), [c.curve_to(-s * .46 + s * .31 * j + s * .08, yy - s * .16, -s * .46 + s * .31 * j + s * .22, yy - s * .16, -s * .46 + s * .31 * (j + 1), yy) for j in range(3)], c.set_source_rgb(*rgb('2E7FB8')), c.set_line_width(w * 1.2), c.stroke()) for yy in (s * .02, s * .26)]; poly(c, [(-s * .1, -s * .16), (s * .22, -s * .46), (s * .5, -s * .16)]); fillc(c, rgb('3E9A62'))
    if i == 5: rrect_(c, s * .06, -s * .46, s * .34, s * .24, 3, PAPER, w * .6, col); text(c, '$', s * .23, -s * .27, s * .22, EMBER_D)
    c.restore()
def leaflet33(c, x, y, s, t=0.0, ticks=(), hi=None, last=None, rot=0.0, flut=0.0, lit=1.0, hands=True, cross=None):
    """The official sheet. x, y: its middle; s: its width; ticks: seconds since the tick of each row came (None: none); hi: the row that is lit; last: 0 to 1 the empty row at the bottom."""
    ink = mink(lit); h = s * 1.26; c.save(); c.translate(x, y); c.rotate(rot); f = flut * s * .03 * math.sin(t * 17)
    path(c, ('M', -s / 2, -h / 2), ('C', -s * .2, -h / 2 + f, s * .2, -h / 2 - f, s / 2, -h / 2), ('L', s / 2 + f, h / 2 - f), ('C', s * .2, h / 2 + f, -s * .2, h / 2 - f * 2, -s / 2 - f, h / 2 + f), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mt('FFF9EC', lit), s * .018, ink); c.save(); path(c, ('M', -s / 2, -h / 2), ('C', -s * .2, -h / 2 + f, s * .2, -h / 2 - f, s / 2, -h / 2), ('L', s / 2, -h / 2 + s * .24), ('L', -s / 2, -h / 2 + s * .24), 'Z'); fill_stroke(c, mt(EMBER, lit), s * .014, ink); c.restore(); text(c, 'WHAT TO DO', 0, -h / 2 + s * .098, s * .066, PAPER); text(c, 'IN AN EARTHQUAKE', 0, -h / 2 + s * .195, s * .092, PAPER)
    n = len(RULES33) + (last is not None); dy = (h - s * .30) / max(5.35, n)
    for i, w_ in enumerate(RULES33):
        Y = -h / 2 + s * .24 + dy * (i + .55)
        if hi == i: rr(c, -s * .47, Y - dy * .46, s * .94, dy * .92, s * .03); fillc(c, rgb('FFE08A'), .75)
        icon33(c, i, -s * .365, Y, s * .125, ink); text(c, w_, -s * .26, Y + s * .026, s * .072, ink, align='l'); rr(c, s * .345, Y - s * .040, s * .085, s * .085, s * .012); c.set_source_rgb(*ink); c.set_line_width(s * .010); c.stroke(); k = ticks[i] if i < len(ticks) and ticks[i] is not None else 0; ((tick_(c, s * .388, Y, s * .062, k) if k > 0 else cross_(c, s * .388, Y, s * .046, -k)) if k else None); (line(c, [(-s * .45, Y + dy * .5), (s * .45, Y + dy * .5)], s * .005, ink, .30) if i < 4 or last is not None else None)
    if last is not None: Y = -h / 2 + s * .24 + dy * 5.55; icon33(c, 5, -s * .365, Y, s * .125, ink); text(c, 'IN A STORE', -s * .26, Y + s * .026, s * .072, ink, align='l'); (text(c, '?', s * .388, Y + s * .040, s * .13 * max(.05, out_back(last / .25, 2)), rgb('F0283C')) if last > .02 else None)
    if hands: [(c.new_path(), c.arc(k * s * .52, s * .22, s * .070, 0, 7), fill_stroke(c, mt(EMBER, lit), s * .018, ink), c.new_path(), c.arc(k * s * .475, s * .16, s * .034, 0, 7), fill_stroke(c, mt(EMBER, lit), s * .016, ink)) for k in (-1, 1)]
    c.restore()
def card33(c, i, u, done=None, x=1012, y=318):
    """The rule of this place, small, at the top right. done: seconds since it was kept."""
    k = out_back(ramp(u, 0, .24), 1.3)
    if k < .02: return
    w_ = RULES33[i]; w = tw(w_, 44) + 128 + (66 if True else 0); X = x - w + (1 - k) * (w + 120); rr(c, X, y - 44, w, 88, 22); fill_stroke(c, PAPER, 7, INK); icon33(c, i, X + 56, y, 66, INK); text(c, w_, X + 104, y + 15, 44, INK, align='l'); rr(c, X + w - 70, y - 21, 42, 42, 7); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke(); ((tick_(c, X + w - 48, y, 30, done) if done > 0 else cross_(c, X + w - 49, y, 25, -done)) if done else None)

# ---------------- what stands in the way ----------------
def tree33(c, x, y, s, P, seed=1, owl=False, t=0.0):
    lit = P['lit']; ink = mink(lit); R = random.Random(seed); lw = s * .018; path(c, ('M', x - s * .06, y), ('C', x - s * .03, y - s * .2, x - s * .04, y - s * .4, x - s * .03, y - s * .5), ('L', x + s * .03, y - s * .5), ('C', x + s * .04, y - s * .4, x + s * .03, y - s * .2, x + s * .06, y), 'Z'); fill_stroke(c, mt('8A5E44', lit), lw, ink); B_ = [(-.22, -.62, .17), (.22, -.62, .17), (0, -.56, .18), (-.14, -.82, .18), (.15, -.82, .18), (0, -.95, .15)]; [(c.new_path(), c.arc(x + a * s, y + b * s, q * s + lw * .6, 0, 7), fillc(c, ink)) for a, b, q in B_]; [(c.new_path(), c.arc(x + a * s, y + b * s, q * s - lw * .4, 0, 7), fillc(c, rgb(P['tree'][0]))) for a, b, q in B_]; [(oval(c, x + a * s - s * .04, y + b * s - s * .05, q * s * .5, q * s * .34, -.4), fillc(c, (1, 1, 1), .13)) for a, b, q in B_]; line(c, [(x + s * .02, y - s * .40), (x + s * .20, y - s * .47)], s * .036, ink); line(c, [(x + s * .02, y - s * .40), (x + s * .20, y - s * .47)], s * .018, mt('8A5E44', lit)); (owl33(c, x + s * .15, y - s * .47, s * .045, t, max(lit, .8)) if owl else None)
def pole33(c, x, y, s, P, t=0.0, lean=0.0, spark=0.0, side=1):
    """A power pole. side: where its wires go."""
    lit = P['lit']; ink = mink(lit); c.save(); c.translate(x, y); c.rotate(lean); lw = s * .012; line(c, [(0, 0), (0, -s)], s * .050, ink); line(c, [(0, 0), (0, -s)], s * .030, mt('7A5A4C', lit))
    for yy, w in ((-.90, .22), (-.78, .16)): line(c, [(-w * s, yy * s), (w * s, yy * s)], s * .040, ink); line(c, [(-w * s, yy * s), (w * s, yy * s)], s * .022, mt('7A5A4C', lit)); [(rr(c, a * s - s * .012, yy * s - s * .055, s * .024, s * .045, s * .008), fill_stroke(c, mt('BFE0F0', lit), lw * .7, ink)) for a in (-w * .9, w * .9)]
    rrect_(c, s * .03, -s * .72, s * .09, s * .15, s * .02, mt('8A90A8', lit), lw, ink); [line(c, [(a * s, yy * s - s * .05), (a * s + side * s * .6, yy * s + s * .10), (a * s + side * s * 1.5, yy * s - s * .06)], s * .010, ink) for a, yy in ((-.198, -.90), (.198, -.90), (-.144, -.78), (.144, -.78))]; c.restore()
    if spark > .02: X, Y = x + s * .10 * side, y - s * .74; glow(c, X, Y, s * .4, rgb('BFE8FF'), .8 * spark); R = random.Random(int(t * 24)); [line(c, [(X, Y), (X + s * .06 * math.cos(a), Y + s * .06 * math.sin(a)), (X + s * R.uniform(.09, .17) * math.cos(a + .3), Y + s * R.uniform(.09, .17) * math.sin(a + .3))], s * .010, (1, 1, .8), spark) for a in [R.uniform(0, 6.3) for _ in range(6)]]
def signpost33(c, x, y, s, words, P, lit=None):
    """A green road sign."""
    lit = lit or max(.8, P['lit']); ink = mink(lit); [line(c, [(x + k * s * .3, y), (x + k * s * .3, y - s * .8)], s * .06, ink) for k in (-1, 1)]; rrect_(c, x - s * .55, y - s * 1.06, s * 1.10, s * .40, s * .05, mt('2E8A5A', lit), s * .035, ink); rr(c, x - s * .52, y - s * 1.03, s * 1.04, s * .34, s * .04); c.set_source_rgb(1, 1, 1); c.set_line_width(s * .014); c.stroke(); text(c, words, x, y - s * .80, s * .19, (1, 1, 1))

# ---------------- the hill from the side ----------------
def slope33(c, t, tod='night', k=.24, y0=1150, roll=0.0, moon_=None, seed=0, hz=700, walk=74):
    """A street that goes down to the right (k below 0: up). y0: the curb in the middle of the picture; roll: how far we have come in pixels."""
    P = TOD33[tod]; lit = P['lit']; ink = mink(lit); putsky33(c, tod, hz); (moon(c, moon_[0], moon_[1], 58) if moon_ else None); sea33(c, t, P, hz, 1300, moon_=moon_[0] if moon_ else None); Y = lambda x: y0 + k * (x - 540); Wd = 338; n0 = int(roll // Wd)
    for i in range(-2, 6):
        n = i + n0; R = random.Random(n * 13 + seed); x0 = i * Wd - roll % Wd; x1 = x0 + Wd - 8; h = 560 + 150 * R.random(); top = min(Y(x0), Y(x1)) - h; col = mt(HC[(n * 3 + seed) % 8], lit); poly(c, [(x0, Y(x0) + 8), (x0, top), (x1, top), (x1, Y(x1) + 8)]); lgrad(c, 0, top, 0, top + h, ((0, col), (1, mix(col, INK, .22)))); c.fill_preserve(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*ink); c.set_line_width(11); c.stroke()
        if n % 3 == 0: rrect_(c, x0 - 16, top - 34, Wd + 24, 44, 6, mix(col, INK, .4), 10, ink)
        else: poly(c, [(x0 - 26, top + 6), ((x0 + x1) / 2, top - 150), (x1 + 26, top + 6)]); fill_stroke(c, mix(mt(HC[(n * 3 + seed + 5) % 8], lit), INK, .35), 11, ink)
        for fl in range(3):
            for j in (0, 1):
                wx, wy = x0 + 52 + j * 138, top + 60 + fl * 190
                if wy + 120 > Y(wx) - 40 or (fl == 2 and j == 1): continue
                on = R.random() < .4; rrect_(c, wx, wy, 88, 112, 5, mix(mt('5A6A9A', lit), rgb('FFD27A'), .9 * P['win'] * on), 9, ink); line(c, [(wx + 44, wy), (wx + 44, wy + 112)], 7, ink); line(c, [(wx, wy + 52), (wx + 88, wy + 52)], 7, ink)
        dx = x0 + 214; rrect_(c, dx, Y(dx + 40) - 172, 84, 190, 6, mt(('8A3E3A', '2E5E7A', '3E6A4A')[n % 3], lit), 9, ink); c.new_path(); c.arc(dx + 66, Y(dx + 40) - 84, 6, 0, 7); fillc(c, mt(BR, lit))
    poly(c, [(-300, Y(-300)), (1400, Y(1400)), (1400, Y(1400) + walk), (-300, Y(-300) + walk)]); fill_stroke(c, rgb(P['walk'][0]), 9, ink); [line(c, [(X, Y(X) + 4), (X - 16, Y(X) + walk - 4)], 5, ink, .35) for X in [i * 170 - roll % 170 for i in range(-2, 9)]]
    poly(c, [(-300, Y(-300) + walk), (1400, Y(1400) + walk), (1400, H + 900), (-300, H + 900)]); lgrad(c, 0, y0, 0, H, ((0, P['road'][0]), (.6, P['road'][1]), (1, P['road'][2]))); c.fill(); line(c, [(-300, Y(-300) + walk), (1400, Y(1400) + walk)], 9, ink); [line(c, [(X, Y(X) + walk + 330), (X + 110, Y(X + 110) + walk + 330)], 16, mix(col_(P['walk'][0]), rgb('FFE28E'), .4), .8) for X in [i * 220 - roll * 1.25 % 220 for i in range(-2, 8)]]
    return P, Y

# ---------------- a movie theater ----------------
def theater33(c, t, u, bed=None, lit=.32):
    """From the last row: a big bright screen, and everybody with their arms over their heads. bed: a function(c) that draws what crosses in front of the screen, as a shadow."""
    ink = (.03, .02, .07); vgrad(c, [(0, '150C22'), (.6, '24122E'), (1, '120A1C')]); fl = .90 + .10 * math.sin(t * 31) * math.sin(t * 7.3); X0, X1, Y0, Y1 = 96, 984, 420, 1010; glow(c, 540, 720, 900, rgb('BFD0FF'), .42 * fl)
    c.save(); c.rectangle(X0, Y0, X1 - X0, Y1 - Y0); c.clip(); c.rectangle(X0, Y0, X1 - X0, Y1 - Y0); lgrad(c, 0, Y0, 0, Y1, ((0, (.72 * fl, .76 * fl, .86 * fl)), (1, (.96 * fl, .97 * fl, 1.0 * fl)))); c.fill()      # an old love film: two heads, almost a kiss
    c.new_path(); c.arc(540, 690, 190, 0, 7); fillc(c, (1, 1, 1), .75); lean = 10 * ease(ramp(u, 0, 2.0)); g1, g2 = (.18, .18, .24), (.30, .30, .37)
    for k in (-1, 1): hx = 540 + k * (112 - lean); path(c, ('M', hx + k * 210, Y1 + 20), ('C', hx + k * 200, 850, hx + k * 90, 820, hx + k * 30, 812), ('C', hx - k * 40, 830, hx - k * 60, 900, hx - k * 60, Y1 + 20), 'Z'); fillc(c, g1 if k < 0 else g2); c.new_path(); c.arc(hx + k * 26, 706, 84, 0, 7); fillc(c, g1 if k < 0 else g2); poly(c, [(hx - k * 50, 690), (hx - k * 82, 716), (hx - k * 48, 730)]); fillc(c, g1 if k < 0 else g2); (rr(c, hx + k * 26 - 104, 610, 208, 26, 13), fillc(c, g1), rr(c, hx + k * 26 - 62, 548, 124, 78, 18), fillc(c, g1)) if k < 0 else (c.new_path(), c.arc(hx + k * 98, 672, 46, 0, 7), fillc(c, g2))
    R = random.Random(int(t * 12)); [line(c, [(X, Y0), (X + 3, Y1)], 2.4, (1, 1, 1), .5) for X in [R.uniform(X0, X1) for _ in range(3)]]; [(c.new_path(), c.arc(R.uniform(X0, X1), R.uniform(Y0, Y1), R.uniform(2, 7), 0, 7), fillc(c, ink, .5)) for _ in range(4)]
    if bed: c.save(); c.translate(0, -150); c.translate(540, 1010); c.scale(1.22, 1.22); c.translate(-540, -1010); c.push_group(); bed(c); g = c.pop_group(); c.set_source_rgba(.05, .05, .12, .62); c.mask(g); c.restore()
    c.restore(); c.rectangle(X0, Y0, X1 - X0, Y1 - Y0); c.set_source_rgb(*ink); c.set_line_width(20); c.stroke()
    for k in (-1, 1):
        for i in range(5): X = 540 + k * (470 + 44 * i); path(c, ('M', X - 30, 360), ('L', X + 30, 360), ('C', X + 24, 700, X + 34, 1000, X + 26 + 6 * math.sin(t + i), 1120), ('L', X - 26 + 6 * math.sin(t + i), 1120), ('C', X - 34, 1000, X - 24, 700, X - 30, 360), 'Z'); fill_stroke(c, mix(rgb('A8283A'), ink, .35 + .09 * i), 8, ink)
    path(c, ('M', -60, 330), ('L', 1140, 330), ('L', 1140, 400)); c.new_path(); c.move_to(-60, 340); c.line_to(1140, 340); c.line_to(1140, 392); [c.curve_to(1140 - 150 * i - 40, 470, 1140 - 150 * i - 110, 470, 1140 - 150 * (i + 1), 392) for i in range(8)]; c.close_path(); fill_stroke(c, mix(rgb('C8324A'), ink, .30), 10, ink); [line(c, [(1140 - 150 * i - 75, 444), (1140 - 150 * i - 75, 470)], 9, rgb('D8A23A')) for i in range(8)]
    c.rectangle(-60, 1060, W + 120, H); lgrad(c, 0, 1060, 0, 1500, ((0, '3A2038'), (1, '160C1E'))); c.fill()
    if bed: c.push_group(); bed(c); g = c.pop_group(); c.set_source(g); c.paint(); c.set_source_rgba(.03, .02, .08, .52); c.mask(g)
    for row, (yy, s, n, off) in enumerate(((1190, 74, 7, 0), (1350, 98, 6, 50), (1580, 136, 5, -20))):
        for i in range(n): X = 540 + off + (i - (n - 1) / 2) * s * 2.35; crouch33(c, X, yy, s, row * 7 + i, t)
def crouch33(c, x, y, r, seed, t):
    """Somebody in a seat, from behind, in the light of the screen: arms over the head."""
    ink = (.03, .02, .07); R = random.Random(seed + 5); col = mix(rgb(('5A3A52', '3A4468', '6A4438', '3E5A50', '5A5A3A')[R.randrange(5)]), ink, .42); rim = (.62, .70, 1); d = 1.6 * math.sin(t * 13 + seed); rr(c, x - r * 1.05, y + r * .55, r * 2.1, r * 3, r * .4); fill_stroke(c, mix(rgb('8A2438'), ink, .45), r * .10, ink); line(c, [(x - r * .8, y + r * .60), (x + r * .8, y + r * .60)], r * .05, rim, .45)
    c.new_path(); c.arc(x + d, y, r * .72, 0, 7); fill_stroke(c, mix(rgb(('2A2030', '4A3028', '6A5A4A', '1E1826')[R.randrange(4)]), ink, .3), r * .10, ink); c.new_path(); c.arc(x + d, y, r * .70, math.pi * 1.15, math.pi * 1.85); c.set_source_rgba(*rim, .55); c.set_line_width(r * .06); c.stroke()
    for k in (-1, 1): P_ = [(x + k * r * .86, y + r * .72), (x + k * r * 1.02 + d, y - r * .30), (x + k * r * .10 + d, y - r * .62 - (k > 0) * r * .10)]; line(c, P_, r * .46, ink); line(c, P_, r * .30, col); line(c, [(x + k * r * 1.02 + d, y - r * .38), (x + k * r * .20 + d, y - r * .70 - (k > 0) * r * .10)], r * .05, rim, .6); c.new_path(); c.arc(x + k * r * .06 + d, y - r * .62 - (k > 0) * r * .10, r * .17, 0, 7); fill_stroke(c, mix(rgb(('E8B890', '8A5A3C', 'C8906A')[R.randrange(3)]), ink, .35), r * .08, ink)
SEATS33 = (12, 21, 41, 36, 7, 25, 49)
def crowd33(c, t, look=0.0, band=None, sip=0.0):
    """The same people from the front, in the light of the film. look: -1 to 1, where they all look; band: x of a shadow that passes."""
    ink = INK; vgrad(c, [(0, '1C1030'), (1, '2E1636')]); fl = .86 + .14 * math.sin(t * 31) * math.sin(t * 7.3); [line(c, [(540, -80), (540 + k * 900, 700)], 60, (1, 1, 1), .05) for k in (-1, -.4, .4, 1)]; glow(c, 540, 300, 60, (1, 1, .9), .9)
    for yy, s, L_, off in ((760, 104, SEATS33[4:], 0), (1070, 132, SEATS33[:4], 0)):
        n = len(L_); lit = (.70 if yy < 900 else .92) * fl
        for i, sd in enumerate(L_):
            x = 540 + (i - (n - 1) / 2) * s * (2.55 if n == 3 else 2.12); sh = clamp(1 - abs(x - band) / 260) if band is not None else 0; lt = lit * (1 - .55 * sh); q = lambda v: mt(v, lt); d = 1.8 * math.sin(t * 15 + i * 2); col = SHIRTS33[sd % 6]
            rr(c, x - s * 1.02, y0_(yy, s) - s * .1, s * 2.04, s * 4.4, s * .5); fill_stroke(c, q('B8324A'), s * .10, mink(lt)); path(c, ('M', x - s * .92, yy + s * 3.2), ('C', x - s * 1.0, yy + s * 1.5, x - s * .6, yy + s * 1.0, x, yy + s * .98), ('C', x + s * .6, yy + s * 1.0, x + s * 1.0, yy + s * 1.5, x + s * .92, yy + s * 3.2), 'Z'); fill_stroke(c, q(col), s * .10, mink(lt)); face26(c, x + d, yy, s * .66, sd, lit=lt, mood='calm' if sd != 25 else 'shock', look=(look, .1), talk=0)
            for k in (-1, 1): P_ = [(x + k * s * .74, yy + s * 1.36), (x + k * s * 1.02 + d, yy - s * .06), (x + k * s * .22 + d, yy - s * .74 - (k > 0) * s * .10)]; line(c, P_, s * .42, mink(lt)); line(c, P_, s * .27, q(col)); c.new_path(); c.arc(x + k * s * .12 + d, yy - s * .76 - (k > 0) * s * .10, s * .17, 0, 7); fill_stroke(c, q(SKIN33(sd)), s * .08, mink(lt))
            if (i + n) % 2 == 0: popcorn33(c, x, yy + s * 2.9, s * .9, lt)
    c.rectangle(-40, 1480, W + 80, 600); fillc(c, '1A0E26'); [rr(c, 60 + 340 * i, 1430, 290, 600, 60) or fill_stroke(c, mix(rgb('8A2438'), INK, .45), 12, INK) for i in range(3)]
def y0_(yy, s): return yy + s * .1
SHIRTS33 = ('5A8AC8', 'E8B84A', '5DAF7A', 'B878C8', 'F0EBE0', '4A5A88')
def SKIN33(sd):
    from assets_poles import SKIN
    return SKIN[random.Random(sd * 977 + 5).randrange(6)]
def popcorn33(c, x, y, s, lit=1.0):
    ink = mink(lit); [(c.new_path(), c.arc(x + a * s, y - s * (.62 + b), s * .16, 0, 7), fill_stroke(c, mt('FFF0B8', lit), s * .05, ink)) for a, b in ((-.26, 0), (0, .10), (.26, 0), (-.12, .14), (.14, .16))]; poly(c, [(x - s * .42, y - s * .60), (x + s * .42, y - s * .60), (x + s * .32, y + s * .1), (x - s * .32, y + s * .1)]); fill_stroke(c, mt('F4F1EA', lit), s * .06, ink); [(poly(c, [(x + a * s - s * .055, y - s * .57), (x + a * s + s * .055, y - s * .57), (x + a * s * .8 + s * .045, y + s * .07), (x + a * s * .8 - s * .045, y + s * .07)]), fillc(c, mt('E8475F', lit))) for a in (-.28, 0, .28)]

# ---------------- down at the water, and the way back up ----------------
def pier33(c, t, P, x1=930, y=1150, moon_=(250, 470)):
    """The end of the pier from the side. x1: where it ends."""
    lit = P['lit']; ink = mink(lit); hz = 860; putsky33(c, 'night', hz); moon(c, moon_[0], moon_[1], 60); sea33(c, t, P, hz, H, moon_=moon_[0])
    for X in [x1 - 40 - 250 * i for i in range(6)]: line(c, [(X, y), (X, 1760)], 50, ink); line(c, [(X, y), (X, 1760)], 32, mt('6A4C44', lit)); line(c, [(X, y + 60), (X - 210, y + 240)], 26, ink); line(c, [(X, y + 60), (X - 210, y + 240)], 13, mt('5A4038', lit)); [line(c, [(X - 46 - 10 * math.sin(t * 1.4 + X), 1744), (X + 46 + 10 * math.sin(t * 1.4 + X), 1744)], 8, (1, 1, 1), .35)]
    c.rectangle(-300, 1560, W + 600, 500); lgrad(c, 0, 1560, 0, 1700, ((0, rgb(P['sea'][2]), 0), (1, rgb(P['sea'][3]), .9))); c.fill()
    for X in [x1 - 120 - 270 * i for i in range(5)]: line(c, [(X, y), (X, y - 150)], 24, ink); line(c, [(X, y), (X, y - 150)], 11, mt('A07A64', lit))
    for yy in (138, 78): line(c, [(-300, y - yy), (x1 - 108, y - yy)], 24, ink); line(c, [(-300, y - yy), (x1 - 108, y - yy)], 11, mt('A07A64', lit))
    rrect_(c, -320, y, x1 + 330, 46, 6, mt('9A745E', lit), 12, ink); [line(c, [(X, y + 6), (X, y + 40)], 5, ink, .6) for X in range(-280, int(x1), 66)]
    return hz
_hf = {}
HOUSE33, STREET33 = (540, 500), ((540, 1236), (540, 548))
def hillfront33(c, t, tod='night', flick=1.0, home=1.0):
    """The whole town from the water: one long straight street, and his house at the very top, with a hole in it."""
    P = TOD33[tod]; key = ('hf', tod)
    if key not in _hf:
        s, q = surface(1500, 1920); q.save(); q.translate(210, 0); putsky33(q, tod, 900); ink = mink(P['lit']); top = lambda x: 560 + 660 * (abs(x - 540) / 780) ** 1.45; path(q, ('M', -300, 1300), *[('L', x, top(x)) for x in range(-300, 1420, 40)], ('L', 1420, 1300), 'Z'); fillc(q, mix(rgb(P['tree'][1]), INK, .25)); R = random.Random(9)
        for row in range(13):
            y = 600 + 52 * row + row * row * .4; sc = lerp(38, 86, row / 12); x = -260 + R.uniform(0, 40)
            while x < 1360:
                w = sc * R.uniform(.85, 1.25)
                if y - sc * .8 > top(x + w / 2) - 14 and not (x + w > 540 - lerp(24, 84, row / 12) and x < 540 + lerp(24, 84, row / 12)):
                    h = sc * R.uniform(.9, 1.35); col = mix(mt(HC[R.randrange(8)], P['lit']), INK, .12 + .10 * R.random()); rrect_(q, x, y - h, w, h, 2, col, max(3, sc * .06), ink); poly(q, [(x - sc * .08, y - h), (x + w / 2, y - h - sc * .42), (x + w + sc * .08, y - h)]); q.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(q, mix(col, INK, .4), max(3, sc * .06), ink)
                    for a, b in ((.24, .30), (.62, .30), (.24, .66)):
                        if R.random() < .55: rr(q, x + w * a - sc * .02, y - h * (1 - b) - sc * .14, sc * .17, sc * .20, 2); fillc(q, mix(mt('5A6A9A', P['lit']), rgb('FFD27A'), P['win'] * (R.random() < .62)))
                x += w + sc * .06
        poly(q, [(540 - 15, 548), (540 + 15, 548), (540 + 76, 1240), (540 - 76, 1240)]); q.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(q, rgb(P['road'][0]), 6, ink); [line(q, [(540, lerp(560, 1230, (i / 14) ** 1.3)), (540, lerp(560, 1230, ((i + .45) / 14) ** 1.3))], lerp(2, 7, i / 14), mix(col_(P['walk'][0]), rgb('FFE28E'), .4), .8) for i in range(14)]
        [(glow(q, 540 + k * lerp(26, 92, v), lerp(552, 1216, v) - lerp(14, 34, v), lerp(24, 60, v), rgb(P['glowc']), .9 * P['win']), q.new_path(), q.arc(540 + k * lerp(26, 92, v), lerp(552, 1216, v) - lerp(14, 34, v), lerp(3, 7, v), 0, 7), fillc(q, 'FFF3C9')) for v in [(i / 9) ** 1.2 for i in range(10)] for k in (-1, 1)]
        q.rectangle(-300, 1240, 1800, 30); fillc(q, mix(col_(P['walk'][1]), INK, .3)); q.restore(); _hf[key] = s
    c.set_source_surface(_hf[key], -210, 0); c.paint(); lit = P['lit']; ink = mink(lit); sea33(c, t, P, 1268, H); hx, hy = HOUSE33
    if home: w = 104; rrect_(c, hx - w / 2, hy - 30, w, 82, 3, mt('E8907C', max(.72, lit)), 7, ink); poly(c, [(hx - w * .62, hy - 26), (hx, hy - 86), (hx + w * .62, hy - 26)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mt('6A3E5A', max(.72, lit)), 7, ink); glow(c, hx, hy + 24, 90, rgb('FFD98A'), .7 * P['win'] * flick); holepath33(c, hx, hy + 52, 50); fillc(c, mix(rgb('3A2A4A'), rgb('FFD98A'), P['win'] * flick))
    return P
def feet33(c, x, y, r, wig=0.0, a=1.0, step=(0, 0)):
    """Two bare feet, toes toward us, drawn like the one with the light: dark, with a warm line around them."""
    col = rgb('FFF3C9'); dark = (.05, .05, .13)
    for k in (-1, 1):
        c.save(); c.translate(x + k * r * .78, y - r * step[k > 0]); c.scale(r, r); line(c, [(0, -2.6), (0, -.6)], .62, col, a); line(c, [(0, -2.6), (0, -.6)], .48, dark, a); path(c, ('M', -.40, -.80), ('C', -.60, -.30, -.64, .10, -.58, .40), ('C', -.50, .74, .50, .74, .58, .40), ('C', .64, .10, .60, -.30, .40, -.80), 'Z'); c.set_source_rgba(*dark, a); c.fill_preserve(); c.set_source_rgba(*col, a); c.set_line_width(.075); c.stroke()
        for i in (4, 3, 2, 1, 0): X = k * (-.44 + .235 * i + (.03 if i else -.04)); R_ = (.225, .165, .150, .135, .120)[i]; Y = .56 + .06 * math.sin(math.pi * (i + 1) / 6) - .055 * max(0, i - 2) - .07 * max(0, math.sin(wig * 7 + i * 1.3)) * (wig > 0); oval(c, X, Y, R_, R_ * 1.12); c.set_source_rgba(*dark, a); c.fill_preserve(); c.set_source_rgba(*col, a); c.set_line_width(.065); c.stroke()
        c.restore()

# ---------------- morning ----------------
def dawntop33(c, t, tod='dawn', sun=1.0, hz=720, sy=640, sx=560):
    """From the highest hill in town over the roofs to the sea."""
    P = TOD33[tod]; ink = mink(P['lit']); putsky33(c, tod, hz)
    if sun > .01: c.save(); c.rectangle(-300, -300, 1700, 300 + hz); c.clip(); rays(c, sx, sy, 1100, t, 16, 'FFF0B8', .30 * sun); glow(c, sx, sy, 460, rgb('FFE08A'), .8 * sun); c.new_path(); c.arc(sx, sy, 104, 0, 7); fill_stroke(c, rgb('FFD75E'), 9, mix(rgb('E8862E'), INK, .1)); c.restore()
    sea33(c, t, P, hz, 1200); [line(c, [(sx - w + 9 * math.sin(t * 2 + i), hz + 14 + 17 * i), (sx + w + 9 * math.sin(t * 2 + i), hz + 14 + 17 * i)], 9, (1, .95, .74), .75 * sun) for i, w in enumerate((60, 84, 52, 96, 70, 110, 80, 120))]; R = random.Random(12)
    for row in range(4):
        y = hz + 150 + 62 * row; s = 84 + 34 * row; x = -200 + 50 * (row % 2)
        while x < 1280:
            w = s * R.uniform(1.0, 1.5); col = mt(HC[R.randrange(8)], P['lit']); h = s * R.uniform(.5, .9); rrect_(c, x, y - h * .2, w, 400, 2, col, 8, ink); poly(c, [(x - 10, y - h * .2), (x + w / 2, y - h * .2 - s * .6), (x + w + 10, y - h * .2)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mix(col, INK, .35), 8, ink); (rrect_(c, x + w * .66, y - h * .2 - s * .46, s * .16, s * .34, 2, mt('A8604E', P['lit']), 6, ink) if R.random() < .5 else None); x += w + 8
    c.rectangle(-300, hz + 372, W + 600, H); lgrad(c, 0, hz + 372, 0, H, ((0, P['walk'][0]), (1, P['walk'][1]))); c.fill(); line(c, [(-300, hz + 372), (W + 300, hz + 372)], 12, ink); [line(c, [(540 + (x - 540) * .62, hz + 380), (540 + (x - 540) * 1.9, H)], 6, ink, .25) for x in range(-300, 1500, 240)]; line(c, [(-300, hz + 560), (W + 300, hz + 560)], 6, ink, .25)
    return P
def ribbonwheel33(c, x, y, r, t=0.0, lit=1.0, tied=1.0, ph=0.0):
    """A wheel that goes nowhere: a red ribbon wound around it, with a bow. tied: 1 to 0 comes off."""
    ink = mink(lit); wheel33(c, x, y, r, ph, lit)
    if tied > .3:
        for a in (-.42, -.10, .22): P_ = [(x - r * 1.05, y - r * (1.0 + a)), (x + r * 1.05, y - r * (1.12 + a))]; line(c, P_, r * .24, ink); line(c, P_, r * .15, mt('E8283C', lit))
        line(c, [(x - r * .40, y - r * 2.5), (x + r * .42, y - r * 1.0)], r * .22, ink); line(c, [(x - r * .40, y - r * 2.5), (x + r * .42, y - r * 1.0)], r * .13, mt('E8283C', lit)); bow(c, x, y - r * 1.12, r * 1.7, t, .3, lit, ink)

# ---------------- the store ----------------
def store33(c, t, P, fy=1180, seed=0):
    """The front of a bed store."""
    lit = P['lit']; ink = mink(lit); q = lambda v: mt(v, lit); c.rectangle(-300, -300, W + 600, fy + 320); lgrad(c, 0, 0, 0, fy, ((0, q('F2C86A')), (1, q('E0A85A')))); c.fill(); [line(c, [(-300, yy), (W + 300, yy)], 5, ink, .14) for yy in range(-240, fy, 56)]; rrect_(c, 60, 360, 960, 170, 16, q('7A4FC8'), 14, ink); text(c, 'BEDS', 540, 492, 150, PAPER); [(c.save(), c.translate(X, 440), c.scale(1, 1), text(c, 'Z', 0, 34, 88, SUN), c.restore()) for X in (190, 890)]
    rrect_(c, 60, 640, 640, fy - 700, 8, q('9AD0E8'), 16, ink); c.save(); c.rectangle(60, 640, 640, fy - 700); c.clip(); [bedside33(c, X, fy - 80, 330, t, lit=lit * .86, him=False, feet=False, face=k) for X, k in ((230, 1), (570, -1))]; poly(c, [(120, 640), (260, 640), (120, fy), (-20, fy)]); fillc(c, (1, 1, 1), .22); poly(c, [(420, 640), (480, 640), (340, fy), (280, fy)]); fillc(c, (1, 1, 1), .22); c.restore(); rrect_(c, 770, 660, 230, fy - 660, 8, q('5A3AA8'), 16, ink); rrect_(c, 806, 700, 158, 250, 6, q('9AD0E8'), 10, ink); c.new_path(); c.arc(962, 1010, 12, 0, 7); fill_stroke(c, q(BR), 6, ink); rrect_(c, 834, 770, 104, 60, 6, PAPER, 6, ink); text(c, 'OPEN', 886, 813, 38, EMBER_D)
    n = 9; w = 1080 / n; [(path(c, ('M', w * i, 560), ('L', w * (i + 1), 560), ('L', w * (i + 1), 650), ('C', w * (i + .8), 690, w * (i + .2), 690, w * i, 650), 'Z'), fill_stroke(c, q('E8475F') if i % 2 else q('FFF6E9'), 9, ink)) for i in range(n)]
    c.rectangle(-300, fy, W + 600, H); lgrad(c, 0, fy, 0, H, ((0, P['walk'][0]), (1, P['walk'][1]))); c.fill(); line(c, [(-300, fy), (W + 300, fy)], 12, ink); [line(c, [(540 + (x - 540) * .9, fy + 6), (540 + (x - 540) * 1.5, H)], 6, ink, .22) for x in range(-300, 1500, 260)]; line(c, [(-300, fy + 210), (W + 300, fy + 210)], 6, ink, .22)
def saleboard33(c, x, y, s, lit=1.0):
    ink = mink(lit); line(c, [(x - s * .32, y), (x - s * .24, y - s * .3)], s * .06, ink); line(c, [(x + s * .32, y), (x + s * .24, y - s * .3)], s * .06, ink); rrect_(c, x - s * .40, y - s * 1.0, s * .80, s * .80, s * .05, mt('2E3448', lit), s * .05, mt('B07E4C', lit)); text(c, 'SIDEWALK', x, y - s * .70, s * .155, PAPER); text(c, 'SALE', x, y - s * .40, s * .30, SUN)
LADY33, SELLER33, DRIVER33 = 34, 59, 33
def lady33(c, x, y, s, t=0.0, lit=1.0, talk=0.0, look=(0, 0), mood='calm', arm=None, swing=0.0, sq=0.0):
    """She sits on the edge of a bed and looks at us: purple coat, green purse on her lap. x, y: the edge she sits on; s: her height if she stood up. arm: where her right hand points; sq: how deep she sinks in."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = s * .020; skn = SKIN33(LADY33); r = s * .118; hy = y - s * (.345 - .03 * sq); K = [(x + k * s * .082, y + s * .055) for k in (-1, 1)]
    for (kx, ky), k in zip(K, (-1, 1)): a = .22 * math.sin(swing + k * .9); fx, fy = kx + s * .215 * math.sin(a), ky + s * .215 * math.cos(a); line(c, [(kx, ky), (fx, fy)], s * .080, ink); line(c, [(kx, ky), (fx, fy)], s * .046, q(skn)); c.save(); c.translate(fx, fy); c.rotate(-a); path(c, ('M', -s * .046, -s * .020), ('L', s * .046, -s * .020), ('C', s * .070, s * .040, s * .062, s * .062, 0, s * .062), ('C', -s * .062, s * .062, -s * .070, s * .040, -s * .046, -s * .020), 'Z'); fill_stroke(c, q('8A2E4A'), lw * .8, ink); c.restore()
    path(c, ('M', x - s * .10, hy + s * .05), ('C', x - s * .155, y - s * .16, x - s * .165, y - s * .08, x - s * .175, y - s * .01), ('L', x + s * .175, y - s * .01), ('C', x + s * .165, y - s * .08, x + s * .155, y - s * .16, x + s * .10, hy + s * .05), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, q('8E63C8'), lw, ink); line(c, [(x, hy + s * .08), (x, y - s * .02)], lw * .7, ink, .5); [(c.new_path(), c.arc(x + s * .022, hy + s * v, s * .012, 0, 7), fillc(c, q(SUN))) for v in (.14, .21)]
    rr(c, x - s * .190, y - s * .070, s * .380, s * .130, s * .060); fill_stroke(c, q('8E63C8'), lw, ink)      # her lap, toward us
    for kx, ky in K: c.new_path(); c.arc(kx, y + s * .008, s * .082, 0, 7); fill_stroke(c, q('A078D8'), lw, ink)
    def arm_(h, k): a = (x + k * s * .10, hy + s * .11); e = joint(*a, *h, s * .13, s * .13, -k); line(c, [a, e, h], s * .085, ink); line(c, [a, e, h], s * .050, q('8E63C8')); c.new_path(); c.arc(*h, s * .036, 0, 7); fill_stroke(c, q(skn), lw * .8, ink)
    rrect_(c, x - s * .115, y - s * .135, s * .19, s * .125, s * .03, q('3E9A62'), lw * .9, ink); c.new_path(); c.arc(x - s * .02, y - s * .135, s * .050, math.pi, 0); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke(); arm_((x - s * .09, y - s * .11), -1); arm_((x + arm[0] * s, y + arm[1] * s) if arm else (x + s * .06, y - s * .09), 1); rr(c, x - s * .075, hy + s * .005, s * .15, s * .07, s * .035); fill_stroke(c, q('FFC93A'), lw * .9, ink); face26(c, x, hy - s * .088, r, LADY33, lit=lit, talk=talk, look=look, mood=mood)

# ---------------- up her hill ----------------
def truck33(c, x, y, s, t=0.0, lit=1.0, load=None, spin=0.0):
    """A flatbed truck from the side, nose to the right. load(c, x, y, s): what stands on it."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = s * .013; oval(c, x, y, s * .54, s * .03); fillc(c, (0, 0, .03), .35); (load(c, x - s * .14, y - s * .205, s * .62) if load else None)
    rrect_(c, x - s * .50, y - s * .205, s * .70, s * .060, s * .01, q('B8C0D4'), lw, ink); path(c, ('M', x + s * .20, y - s * .08), ('L', x + s * .20, y - s * .44), ('C', x + s * .20, y - s * .47, x + s * .22, y - s * .48, x + s * .25, y - s * .48), ('L', x + s * .37, y - s * .48), ('C', x + s * .41, y - s * .47, x + s * .43, y - s * .32, x + s * .45, y - s * .28), ('L', x + s * .52, y - s * .25), ('L', x + s * .53, y - s * .08), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, q('5A3AA8'), lw, ink); poly(c, [(x + s * .245, y - s * .29), (x + s * .245, y - s * .43), (x + s * .36, y - s * .43), (x + s * .40, y - s * .29)]); fill_stroke(c, q('BFE4F4'), lw * .8, ink); text(c, 'BEDS', x + s * .315, y - s * .185, s * .068, PAPER); c.new_path(); c.arc(x + s * .515, y - s * .20, s * .020, 0, 7); fill_stroke(c, q('FFE9A8'), lw * .7, ink); rrect_(c, x - s * .48, y - s * .145, s * .70, s * .045, 2, q('3A3F5C'), lw, ink)
    for wx in (-.36, .37): X = x + wx * s; c.new_path(); c.arc(X, y - s * .072, s * .072, 0, 7); fill_stroke(c, q('2A2E44'), lw, ink); c.new_path(); c.arc(X, y - s * .072, s * .036, 0, 7); fill_stroke(c, q('C8CEE0'), lw * .7, ink); [line(c, [(X, y - s * .072), (X + s * .034 * math.cos(spin + a), y - s * .072 + s * .034 * math.sin(spin + a))], lw * .5, ink) for a in (0, 2.09, 4.19)]
def herroom33(c, t, lit=.62, sway=0.0, fy=1200, pic=(640, 610)):
    """Where she lives: high up, so the window looks down on everything."""
    walls33(c, t, lit, fy, ('6A4A86', '4A3468'), '7E5C9C', ('8A5E4E', '56383E'), 8); window33(c, 110, 400, 210, 270, t, 'night', lit, 0, 'E8674F'); frame33(c, *pic, 200, .03 * math.sin(t * 9) * min(1, abs(sway) * 6), lit); lamp33(c, 540, 0, 282, sway, lit, 0)

# ---------------- small things ----------------
def home33(c, x, y, s, lit=.7, on=1.0, flick=1.0):
    """His house, small, with the hole in the front. x, y: its door step; s: how wide."""
    ink = mink(lit); lw = max(3, s * .06); rrect_(c, x - s * .46, y - s * .78, s * .92, s * .78, 3, mt('E8907C', lit), lw, ink); poly(c, [(x - s * .60, y - s * .74), (x, y - s * 1.32), (x + s * .60, y - s * .74)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mt('6A3E5A', lit), lw, ink); glow(c, x, y - s * .25, s * .9, rgb('FFD98A'), .7 * on * flick); holepath33(c, x, y, s * .52); fillc(c, mix(rgb('3A2A4A'), rgb('FFD98A'), on * flick))
def upstreet33(c, t, roll=0.0, tod='night', s=150, vy=470, x=540):
    """The same street from below: up to his house."""
    with view33(x, vy, 1180): P = street33(c, t, tod, roll, vy - 40, True, None)
    home33(c, x, vy + 88, s, max(.62, P['lit'] * .95), P['win'], .85 + .15 * noise(t * 5)); return P
def pin33(c, x, y, s, k=1.0, words='YOU', side=1, gold=0.0):
    """A pin on a map, with his face."""
    if k < .03: return
    c.save(); c.translate(x, y); c.scale(k, k); path(c, ('M', 0, 0), ('C', -s * .16, -s * .34, -s * .50, -s * .52, -s * .50, -s * .92), ('C', -s * .50, -s * 1.56, s * .50, -s * 1.56, s * .50, -s * .92), ('C', s * .50, -s * .52, s * .16, -s * .34, 0, 0), 'Z'); fill_stroke(c, rgb('F0283C'), s * .07, INK); c.new_path(); c.arc(0, -s * .94, s * .38, 0, 7); fillc(c, PAPER); head(c, 0, -s * .92, s * .28, mood='worry' if False else 'calm', halo=False, sun=gold)
    if words: w = tw(words, s * .44) + s * .36; X = side * (s * .62 + w / 2); rr(c, X - w / 2, -s * 1.22, w, s * .60, s * .16); fill_stroke(c, INK, s * .05, PAPER); text(c, words, X, -s * .765, s * .44, SUN)
    c.restore()
def brake33(c, x, y, s, k, on=1.0):
    """The light for the parking brake."""
    if k < .03: return
    col = rgb('F0283C'); c.save(); c.translate(x, y); c.scale(k, k); glow(c, 0, 0, s * 1.3, col, .55 * on); c.new_path(); c.arc(0, 0, s * .50, 0, 7); fill_stroke(c, INK, s * .10, col); text(c, 'P', 0, s * .20, s * .58, col)
    for m in (-1, 1): c.new_path(); c.arc(0, 0, s * .70, (0 if m > 0 else math.pi) - .75, (0 if m > 0 else math.pi) + .75); c.set_line_width(s * .10); c.set_source_rgb(*col); c.stroke()
    c.restore()
def print33(c, x, y, s, rot=0.0, k=1, a=.5, col=(.25, .2, .32)):
    """A bare footprint."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * k, s); oval(c, 0, .42, .26, .30); fillc(c, col, a); oval(c, .02, -.10, .34, .30); fillc(c, col, a); rr(c, -.10, -.05, .26, .45, .1); fillc(c, col, a); [(c.new_path(), c.arc(-.30 + .16 * i, -.52 - .05 * math.sin(i * .9), .10 - .012 * i, 0, 7), fillc(c, col, a)) for i in range(5)]; c.restore()
def grade33(c, x, y, s, words='40%'):
    """The yellow sign for a steep hill."""
    line(c, [(x, y), (x, y - s * 1.2)], s * .10, INK); c.save(); c.translate(x, y - s * 1.35); c.rotate(math.pi / 4); rrect_(c, -s * .52, -s * .52, s * 1.04, s * 1.04, s * .10, rgb('FFD23A'), s * .06, INK); c.restore(); poly(c, [(x - s * .42, y - s * 1.12), (x + s * .42, y - s * 1.12), (x + s * .42, y - s * 1.50)]); fillc(c, INK); text(c, words, x, y - s * 1.60, s * .30, INK); c.save(); c.translate(x - s * .02, y - s * 1.34); c.rotate(-.42); rr(c, -s * .22, -s * .20, s * .34, s * .17, s * .02); fillc(c, INK); rr(c, s * .13, -s * .14, s * .10, s * .11, s * .02); fillc(c, INK); [(c.new_path(), c.arc(dx * s, -s * .015, s * .042, 0, 7), fillc(c, INK)) for dx in (-.14, .16)]; c.restore()
def leg33(c, x, y0, y1, w, lit=.7, bend=0.0, t=0.0, wig=0.0, k=-1):
    """One bare foot that wants to get out of bed. x, y0: where it comes from under the quilt; y1: its sole."""
    ink = mink(lit); r = w * .62; q = mt('3A4A8A', lit); kn = (x + bend, (y0 + y1) / 2 - r * .4); A = [(x, y0), kn, (x, y1 - r * 1.0)]; line(c, A, w * 1.36, ink); line(c, A, w, q); foot29(c, x, y1 - r * .40, r, 0, lit, k, False, wig=t if wig else 0); line(c, [(x - w * .52, y1 - r * 1.16), (x + w * .52, y1 - r * 1.16)], w * .44, ink); line(c, [(x - w * .52, y1 - r * 1.16), (x + w * .52, y1 - r * 1.16)], w * .20, mt(PAPER, lit))
