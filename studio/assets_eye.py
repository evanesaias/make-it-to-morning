"""Set pieces for Night 34 (the eye of a hurricane): a pelican from the front, from the side and from above, with an opinion on everything and no voice; the inside of the eye at night, like a stadium of cloud (`eye34`);
the storm on a map (`map34`), a little house in the pines with boards on its windows (`house34`), the same from the air, a yard with the wall behind it, a bathroom without a window, a floor plan, a morning with a sky that goes all the way down, and the one with the light with a finger on his lips (`shh34`)."""
import rig
from assets import *
from assets_moose import path, flip_x, rrect_, mt, mink
from assets_ice import lgrad, soft, sun_, rays
from assets_ski import cross_, tick_, shake
from assets_sea import pill, torch
from assets_cave import soundword
from assets_poles import folk26, face26, hathat26
from assets_tide import boot29, foot29, print29
from runstory import carrier, bow, heropack, RIB

def fd(a, b, k): return mix(rgb(a) if isinstance(a, str) else a, rgb(b) if isinstance(b, str) else b, clamp(k))
def lump34(c, x, y, r, col, lo): c.new_path(); c.arc(x, y, r, 0, 7); fillc(c, lo); c.save(); c.new_path(); c.arc(x, y, r, 0, 7); c.clip(); c.new_path(); c.arc(x - r * .06, y - r * .16, r * .96, 0, 7); fillc(c, mix(lo, col, .55)); c.new_path(); c.arc(x - r * .10, y - r * .32, r * .90, 0, 7); fillc(c, col); c.restore()

# ---------------- the pelican ----------------
PW, PWS, PCR, PNK, PBD, PBDD, PWG, PBL, PPO, PPOD, PTIP, PSK = 'F7F0E4', 'D9CBD0', 'F3D98C', '6A4238', '9A8A92', '6E6074', '4E4460', 'C8C2D6', 'C47E62', '95543F', 'FF9A3C', 'EBA79C'
def tuft34(c, x, y, r, side, t, lit, n=5):
    """What four days of wind do to feathers. side: -1 to 1, where they point."""
    ink = mink(lit)
    for i in range(n):
        a = -math.pi / 2 + (i - (n - 1) / 2) * .30 * (1 - .55 * abs(side)) + side * 1.02 + .05 * math.sin(t * 3 + i); L = r * (.62 - .07 * abs(i - 2)); b = x + (i - (n - 1) / 2) * r * .15
        path(c, ('M', b - r * .10, y + r * .10), ('C', b - r * .08 + L * .3 * math.cos(a), y + L * .5 * math.sin(a), b + L * .8 * math.cos(a) - r * .03, y + L * .8 * math.sin(a), b + L * math.cos(a), y + L * math.sin(a)), ('C', b + L * .7 * math.cos(a) + r * .09, y + L * .6 * math.sin(a) + r * .04, b + r * .13, y + L * .3 * math.sin(a), b + r * .11, y + r * .10), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mt(PCR if i % 2 else PW, lit), r * .062, ink)
def peye34(c, x, y, r, look=(0, 0), lid=.45, blink=0.0, lit=1.0, brow=0.0, side=1, spark=None):
    """One of her eyes. lid: how far it is shut out of habit. spark: draws what is mirrored in it, in units of r."""
    ink = mink(lit); oval(c, x, y, r * 1.30, r * 1.34); fillc(c, mt(PSK, lit)); c.new_path(); c.arc(x, y, r, 0, 7); c.set_source_rgb(*mt('FFFDF2', .30 + .70 * lit)); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(r * .20); c.stroke()
    c.save(); c.new_path(); c.arc(x, y, r * .97, 0, 7); c.clip(); px, py = x + look[0] * r * .46, y + look[1] * r * .42 + r * .04; c.new_path(); c.arc(px, py, r * (.46 if not spark else .74), 0, 7); fillc(c, ink)
    if spark: c.save(); c.translate(px, py); c.scale(r, r); spark(c); c.restore()
    else: c.new_path(); c.arc(px + r * .16, py - r * .18, r * .15, 0, 7); fillc(c, (1, 1, 1))
    l = max(lid, blink)
    if l > .02: yy = y - r * 1.05 + r * 2.1 * l; c.rectangle(x - r * 1.3, y - r * 1.6, r * 2.6, yy - y + r * 1.6); fillc(c, mt('E9D6C6', lit)); line(c, [(x - r * 1.3, yy), (x + r * 1.3, yy)], r * .20, ink)
    c.restore()
    if brow is not None: line(c, [(x - side * r * .95, y - r * (1.62 + .30 * brow)), (x + side * r * .85, y - r * (1.42 - .55 * brow))], r * .30, ink)
def hat34(c, x, y, r, rot=0.0, lit=1.0, drip=0.0):
    """His cap, on its own. x, y: where the middle of his head would be."""
    c.save(); c.translate(x, y); c.rotate(rot); cap(c, r, r * .115, True, mt(EMBER, lit)); c.restore()
def pface34(c, x, y, r, t=0.0, look=(0, 0), lid=.45, blink=0.0, tuft=1.0, lit=1.0, brow=0.0, tilt=0.0, bill=1.0, pouch=.35, hat=0.0, neck=True, spark=None, sway=0.0):
    """Face to face. r: half the width of her head. bill: how much of it points at us (1 hangs down). hat: 1 his cap is in the bill. Everything on her face is an opinion."""
    ink = mink(lit); lw = r * .095; q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(tilt); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); F = lambda col, k=1.0: fill_stroke(c, q(col), lw * k, ink); R = r
    if neck: path(c, ('M', -.60 * R, .20 * R), ('C', -.72 * R, 1.3 * R, -.86 * R, 2.2 * R, -1.10 * R, 3.5 * R), ('C', -.9 * R, 4.5 * R, .9 * R, 4.5 * R, 1.10 * R, 3.5 * R), ('C', .86 * R, 2.2 * R, .72 * R, 1.3 * R, .60 * R, .20 * R), 'Z'); F(PNK); [(path(c, ('M', k * .40 * R, .5 * R), ('C', k * .52 * R, 1.4 * R, k * .60 * R, 2.4 * R, k * .74 * R, 3.6 * R), ('L', k * .94 * R, 3.6 * R), ('C', k * .74 * R, 2.4 * R, k * .66 * R, 1.4 * R, k * .56 * R, .5 * R), 'Z'), fillc(c, q(PW))) for k in (-1, 1)]
    tuft34(c, 0, -.90 * R, R, tuft, t, lit)
    path(c, ('M', 0, -1.02 * R), ('C', .62 * R, -1.02 * R, .98 * R, -.62 * R, .98 * R, -.06 * R), ('C', .98 * R, .42 * R, .66 * R, .86 * R, .40 * R, .98 * R), ('L', -.40 * R, .98 * R), ('C', -.66 * R, .86 * R, -.98 * R, .42 * R, -.98 * R, -.06 * R), ('C', -.98 * R, -.62 * R, -.62 * R, -1.02 * R, 0, -1.02 * R), 'Z'); F(PW); c.save(); c.clip_preserve() if False else None
    path(c, ('M', 0, -1.02 * R), ('C', .62 * R, -1.02 * R, .98 * R, -.62 * R, .98 * R, -.06 * R), ('C', .98 * R, .42 * R, .66 * R, .86 * R, .40 * R, .98 * R), ('L', -.40 * R, .98 * R), ('C', -.66 * R, .86 * R, -.98 * R, .42 * R, -.98 * R, -.06 * R), ('C', -.98 * R, -.62 * R, -.62 * R, -1.02 * R, 0, -1.02 * R), 'Z'); c.clip(); oval(c, 0, -1.10 * R, .82 * R, .42 * R); fillc(c, q(PCR), .85); oval(c, .92 * R, .20 * R, .30 * R, .90 * R); fillc(c, q(PWS), .8); oval(c, 0, .98 * R, .8 * R, .26 * R); fillc(c, q(PWS), .7); c.restore()
    for k in (-1, 1): peye34(c, k * .52 * R, -.10 * R, .285 * R, look, lid, blink, lit, brow, k, spark)
    L = 2.55 * R * bill; pw = (.44 + .55 * pouch) * R; sw = sway * R
    path(c, ('M', -.34 * R, .20 * R), ('C', -pw, .55 * R, -pw * 1.04 + sw, L * .55 + .2 * R, -.10 * R + sw, L + .14 * R), ('L', .10 * R + sw, L + .14 * R), ('C', pw * 1.04 + sw, L * .55 + .2 * R, pw, .55 * R, .34 * R, .20 * R), 'Z'); F(PPO)
    for k in (-1, 1): [line(c, [(k * (.30 + .10 * i) * R, .62 * R + .1 * i * R), (k * (.24 + .14 * i) * R + sw * .5, L * (.62 - .10 * i) + .2 * R)], lw * .42, q(PPOD), .8) for i in range(2)]
    if hat > .02: hat34(c, sw + .06 * R, .55 * L + .62 * R, .98 * R, .12 + .06 * math.sin(t * 5), lit)
    path(c, ('M', -.27 * R, -.16 * R), ('C', -.24 * R, .5 * R, -.17 * R + sw * .6, L * .7, -.15 * R + sw, L + .02 * R), ('C', -.15 * R + sw, L + .30 * R, .15 * R + sw, L + .30 * R, .15 * R + sw, L + .02 * R), ('C', .17 * R + sw * .6, L * .7, .24 * R, .5 * R, .27 * R, -.16 * R), ('C', .16 * R, -.30 * R, -.16 * R, -.30 * R, -.27 * R, -.16 * R), 'Z'); F(PBL)
    path(c, ('M', -.145 * R + sw, L - .04 * R), ('C', -.15 * R + sw, L + .30 * R, .15 * R + sw, L + .30 * R, .145 * R + sw, L - .04 * R), ('C', .06 * R + sw, L + .03 * R, -.06 * R + sw, L + .03 * R, -.145 * R + sw, L - .04 * R), 'Z'); F(PTIP, .8)
    line(c, [(0, .02 * R), (sw, L - .10 * R)], lw * .55, mix(q(PBL), ink, .45)); line(c, [(-.11 * R, .1 * R), (-.07 * R + sw * .8, L * .8)], lw * .5, (1, 1, 1), .45 * lit)
    for k in (-1, 1): line(c, [(k * .10 * R, .30 * R), (k * .09 * R, .46 * R)], lw * .45, ink, .8)
    c.restore()
def pbust34(c, x, y, r, t=0.0, lit=1.0, **k):
    """Her face with everything that belongs under it, down to the edge of the picture."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.set_line_join(cairo.LINE_JOIN_ROUND); B = (('M', -.70 * r, 1.7 * r), ('C', -1.1 * r, 2.8 * r, -2.4 * r, 2.7 * r, -2.75 * r, 4.0 * r), ('L', -3.0 * r, 11 * r), ('L', 3.0 * r, 11 * r), ('L', 2.75 * r, 4.0 * r), ('C', 2.4 * r, 2.7 * r, 1.1 * r, 2.8 * r, .70 * r, 1.7 * r), 'Z'); path(c, *B); fill_stroke(c, q(PBD), r * .095, ink); c.save(); path(c, *B); c.clip()
    for i in range(7):
        for j in range(3): a, b = (-1.5 + .5 * i + .25 * (j % 2)) * r, (4.4 + .8 * j) * r; line(c, [(a, b), (a + .04 * r, b + .42 * r)], r * .06, q(PBDD), .8)
    for kk in (-1, 1): path(c, ('M', kk * 1.5 * r, 2.4 * r), ('C', kk * 1.55 * r, 4.2 * r, kk * 1.9 * r, 6.5 * r, kk * 1.7 * r, 11 * r), ('L', kk * 4 * r, 11 * r), ('L', kk * 4 * r, 2 * r), 'Z'); fill_stroke(c, q(PBDD), r * .085, ink); [line(c, [(kk * (1.95 + .3 * i) * r, (4.2 + .3 * i) * r), (kk * (2.05 + .3 * i) * r, (5.6 + .3 * i) * r)], r * .06, ink, .5) for i in range(3)]
    c.restore(); c.restore(); pface34(c, x, y, r, t, lit=lit, **k)
def pwing34(c, x, y, s, k, fl, lit, t=0.0, back=False):
    """A wing that is spread. x, y: the shoulder; s: its length; k: -1 left, 1 right; fl: -1 down, 1 up."""
    ink = mink(lit); c.save(); c.translate(x, y); c.scale(k * s, s); c.rotate(-.30 * fl); c.set_line_join(cairo.LINE_JOIN_ROUND); lw = .026; e = -.16 * fl
    F = [(.985, -.05 + e * 1.5), (1.02, .05 + e * 1.5), (.97, .14 + e * 1.3), (.89, .21 + e * 1.1), (.80, .26 + e * .9)]
    for i, (fx, fy) in reversed(list(enumerate(F))): bx, by = .62 + .02 * i, -.02 + .035 * i + e * .5; a = math.atan2(fy - by, fx - bx); L = math.hypot(fx - bx, fy - by); c.save(); c.translate(bx, by); c.rotate(a); path(c, ('M', 0, -.045), ('C', L * .5, -.055, L * .9, -.040, L, 0), ('C', L * .9, .036, L * .5, .05, 0, .045), 'Z'); fill_stroke(c, mt(PWG, lit), lw * .8, ink); c.restore()
    path(c, ('M', 0, -.10), ('C', .16, -.22 + e * .3, .40, -.20 + e * .6, .70, -.10 + e * .8), ('C', .76, -.04 + e * .9, .78, .06 + e * .8, .74, .16 + e * .6), ('C', .66, .25 + e * .4, .58, .22 + e * .3, .52, .28 + e * .2), ('C', .46, .22 + e * .2, .40, .28 + e * .1, .34, .30), ('C', .28, .24, .22, .28, .15, .28), ('C', .08, .22, .03, .22, 0, .20), 'Z'); fill_stroke(c, mt(PBDD if back else PBD, lit), lw, ink)
    path(c, ('M', .02, -.05), ('C', .18, -.15 + e * .3, .40, -.13 + e * .6, .64, -.05 + e * .8), ('C', .60, .04 + e * .7, .44, .06 + e * .4, .34, .08), ('C', .22, .10, .10, .08, .02, .08), 'Z'); fillc(c, mt(PWS if not back else PBD, lit), .75); [line(c, [(.12 + .10 * i, .10 + e * .05 * i), (.13 + .105 * i, .22 + e * .07 * i)], lw * .5, ink, .55) for i in range(6)]; c.restore()
def pfly34(c, x, y, r, t=0.0, flap=0.0, lit=1.0, roll=0.0, feet=True, **k):
    """She comes toward us with her wings out. r: half the width of her head, she is about 9 r wide."""
    ink = mink(lit); c.save(); c.translate(x, y); c.rotate(roll); [pwing34(c, kk * r * .95, r * 1.10, r * 4.3, kk, flap, lit, t) for kk in (-1, 1)]
    path(c, ('M', 0, r * .3), ('C', r * 1.35, r * .5, r * 1.75, r * 1.7, r * 1.15, r * 2.7), ('C', r * .8, r * 3.25, -r * .8, r * 3.25, -r * 1.15, r * 2.7), ('C', -r * 1.75, r * 1.7, -r * 1.35, r * .5, 0, r * .3), 'Z'); fill_stroke(c, mt(PBD, lit), r * .10, ink); c.save(); path(c, ('M', 0, r * .3), ('C', r * 1.35, r * .5, r * 1.75, r * 1.7, r * 1.15, r * 2.7), ('C', r * .8, r * 3.25, -r * .8, r * 3.25, -r * 1.15, r * 2.7), ('C', -r * 1.75, r * 1.7, -r * 1.35, r * .5, 0, r * .3), 'Z'); c.clip(); oval(c, r * 1.3, r * 1.9, r * .7, r * 1.5); fillc(c, mt(PBDD, lit), .55); [line(c, [(r * (-.9 + .36 * i), r * (2.0 + .22 * (i % 2))), (r * (-.86 + .34 * i), r * (2.35 + .22 * (i % 2)))], r * .07, mt(PBDD, lit), .8) for i in range(6)]; c.restore()
    if feet: [(path(c, ('M', kk * r * .45, r * 2.95), ('L', kk * r * .80, r * 3.55), ('L', kk * r * .52, r * 3.46), ('L', kk * r * .30, r * 3.62), ('L', kk * r * .20, r * 3.0), 'Z'), c.set_line_join(cairo.LINE_JOIN_ROUND), fill_stroke(c, mt('F0A050', lit), r * .08, ink)) for kk in (-1, 1)]
    k.setdefault('neck', False); pface34(c, 0, 0, r, t, lit=lit, **k); c.restore()
def pel34(c, x, y, s, facing=1, t=0.0, lit=1.0, bill=.95, open_=0.0, look=(0, 0), lid=.42, blink=0.0, tuft=-1.0, hat=0.0, walk=None, wing=0.0, stretch=0.0, pouch=.0, brow=0.0, lean=0.0, legs=True, sink=0.0, hatrot=.25, nod=0.0, wear=0.0, lk=None):
    """Standing, seen from the side. x, y: the ground under her; s: her height. facing 1: to the right. bill: where it points (0 straight ahead, 1.2 down on her chest, -1 up). open_: 0 to 1. hat: 1 his cap is in the bill. walk: phase of her steps. stretch: her neck gets longer. wear: his cap is on her head."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = s * .017; c.save(); c.translate(x, y); c.scale(facing, 1); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); F = lambda col, k=1.0: fill_stroke(c, q(col), lw * k, ink)
    hp = 0.0
    if walk is not None: hp = abs(math.sin(walk)) * s * .030
    if legs:
        for i in (0, 1):
            ph = (walk if walk is not None else 0) + math.pi * i; fx = (-.02 + .09 * i) * s + (s * .13 * math.cos(ph) if walk is not None else 0); fy = -(s * .10 * max(0, math.sin(ph)) if walk is not None else 0); hx, hy = (-.05 + .07 * i) * s, -.24 * s - hp; line(c, [(hx, hy), (fx - s * .01, fy - s * .03)], s * .052, ink); line(c, [(hx, hy), (fx - s * .01, fy - s * .03)], s * .026, q('E89A4C'))
            tl = .5 * max(0, math.sin(ph)) if walk is not None else 0; c.save(); c.translate(fx, fy); c.rotate(-tl); path(c, ('M', -s * .045, -s * .036), ('L', s * .02, -s * .040), ('L', s * .125, -s * .004), ('L', s * .085, s * .008), ('L', s * .05, s * .002), ('L', s * .02, s * .010), ('L', -s * .045, s * .004), 'Z'); F('F0A050', .9); c.restore()
    c.save(); c.translate(0, -hp); c.rotate(lean)
    path(c, ('M', -.36 * s, -.30 * s), ('L', -.56 * s, -.22 * s), ('L', -.54 * s, -.29 * s), ('L', -.58 * s, -.33 * s), ('L', -.38 * s, -.44 * s), 'Z'); F(PWG)
    BD = (('M', .20 * s, -.52 * s), ('C', .27 * s, -.36 * s, .16 * s, -.17 * s, -.06 * s, -.17 * s), ('C', -.24 * s, -.17 * s, -.38 * s, -.24 * s, -.45 * s, -.33 * s), ('C', -.38 * s, -.50 * s, -.18 * s, -.64 * s, .02 * s, -.64 * s), ('C', .10 * s, -.64 * s, .17 * s, -.60 * s, .20 * s, -.52 * s), 'Z'); path(c, *BD); F(PBD); c.save(); path(c, *BD); c.clip(); oval(c, .10 * s, -.17 * s, .26 * s, .13 * s); fillc(c, q(PBDD), .6); oval(c, .20 * s, -.42 * s, .09 * s, .20 * s); fillc(c, q(PWS), .8); c.restore()
    # the neck: a long S
    a = -(bill if lk is None else lk); st = stretch * s * .16; hx, hy = .205 * s + .02 * s * nod, -.885 * s - st + .02 * s * nod; N = (('M', .12 * s, -.50 * s), ('C', .33 * s, -.60 * s, .06 * s, -.72 * s - st * .5, .150 * s, -.87 * s - st)); path(c, *N); c.set_source_rgb(*ink); c.set_line_width(s * .165); c.stroke(); path(c, *N); c.set_source_rgb(*q(PNK)); c.set_line_width(s * .132); c.stroke(); path(c, ('M', .165 * s, -.50 * s), ('C', .37 * s, -.60 * s, .115 * s, -.72 * s - st * .5, .195 * s, -.84 * s - st)); c.set_source_rgb(*q(PW)); c.set_line_width(s * .050); c.stroke()
    if wing > .02:      # raised: the shoulder is at (-.04, -.52)
        c.save(); c.translate(-.05 * s, -.52 * s); c.rotate(.30 + 1.05 * wing); W_ = .74 * s; [(c.save(), c.rotate(.10 * i), path(c, ('M', -W_ * .45, -.02 * s), ('C', -W_ * .8, -.06 * s, -W_ * 1.05, -.04 * s, -W_ * (1.10 - .06 * i), 0), ('C', -W_ * 1.0, .03 * s, -W_ * .7, .04 * s, -W_ * .45, .05 * s), 'Z'), F(PWG, .8), c.restore()) for i in range(4)]; path(c, ('M', .06 * s, -.04 * s), ('C', -.10 * s, -.13 * s, -W_ * .5, -.12 * s, -W_ * .72, -.03 * s), ('C', -W_ * .62, .10 * s, -W_ * .3, .16 * s, .02 * s, .12 * s), 'Z'); F(PBDD); c.restore()
    else: path(c, ('M', .08 * s, -.50 * s), ('C', .10 * s, -.36 * s, -.02 * s, -.26 * s, -.20 * s, -.25 * s), ('C', -.32 * s, -.25 * s, -.44 * s, -.28 * s, -.52 * s, -.31 * s), ('C', -.40 * s, -.44 * s, -.20 * s, -.58 * s, -.02 * s, -.58 * s), ('C', .04 * s, -.58 * s, .08 * s, -.55 * s, .08 * s, -.50 * s), 'Z'); F(PBDD); [line(c, [(-.02 * s - .09 * s * i, -.34 * s + .012 * s * i), (-.14 * s - .09 * s * i, -.30 * s + .010 * s * i)], lw * .7, ink, .55) for i in range(3)]; [line(c, [(.00 * s - .10 * s * i, -.45 * s + .02 * s * i), (-.10 * s - .10 * s * i, -.40 * s + .02 * s * i)], lw * .7, ink, .35) for i in range(3)]
    # head and bill
    R = .118 * s; c.save(); c.translate(hx, hy); B = .54 * s; up, lo = -a - .10 * open_ * 1.2, -a + .62 * open_
    if open_ > .03:      # the inside of her mouth
        A_, C_ = (R * .72 + B * .96 * math.cos(up), B * .96 * math.sin(up)), (R * .6 + B * .90 * math.cos(lo), R * .3 + B * .90 * math.sin(lo)); path(c, ('M', R * .55, -R * .05), ('L', *A_), ('L', *C_), ('L', R * .40, R * .5), 'Z'); fillc(c, q('7A2E3A'))
    c.save(); c.translate(R * .50, R * .34); c.rotate(lo); pd = (.10 + .16 * pouch + .10 * open_) * s; path(c, ('M', -R * .55, -R * .1), ('C', B * .10, pd * 1.15, B * .55, pd * 1.1, B * .98, -R * .02), ('L', B * .98, -R * .16), ('C', B * .6, -R * .02, B * .3, -R * .12, 0, -R * .22), 'Z'); F(PPO); [line(c, [(B * (.12 + .16 * i), pd * .16), (B * (.20 + .17 * i), pd * (.62 - .10 * i))], lw * .6, q(PPOD), .8) for i in range(3)]; c.restore()
    if hat > .02: b = -a + .30 * open_; hat34(c, R * .5 + B * .62 * math.cos(b), R * .5 + B * .62 * math.sin(b) + R * 1.55, R * 1.62, hatrot, lit)
    tuft34(c, -R * .30, -R * .72, R * 1.02, tuft, t, lit, 4) if wear < .5 else None
    path(c, ('M', -R * .98, R * .30), ('C', -R * 1.14, -R * .66, -R * .40, -R * 1.10, R * .10, -R * 1.02), ('C', R * .70, -R * .98, R * 1.02, -R * .52, R * .98, -R * .02), ('C', R * .92, R * .52, R * .40, R * .92, -R * .16, R * .92), ('C', -R * .62, R * .92, -R * .94, R * .72, -R * .98, R * .30), 'Z'); F(PW); oval(c, -R * .30, -R * .68, R * .55, R * .26, -.35); fillc(c, q(PCR), .9)
    c.save(); c.translate(R * .62, -R * .02); c.rotate(up); path(c, ('M', -R * .42, -R * .34), ('C', R * .3, -R * .34, B * .5, -R * .22, B * .98, -R * .12), ('C', B * 1.06, -R * .08, B * 1.05, R * .34, B * .99, R * .42), ('C', B * .985, R * .16, B * .95, R * .10, B * .88, R * .09), ('C', B * .5, R * .14, B * .2, R * .20, -R * .34, R * .24), 'Z'); F(PBL); path(c, ('M', B * .90, -R * .14), ('C', B * 1.06, -R * .10, B * 1.06, R * .34, B * .99, R * .42), ('C', B * .985, R * .16, B * .95, R * .10, B * .90, R * .09), 'Z'); F(PTIP, .8); line(c, [(R * .2, -R * .16), (B * .80, -R * .07)], lw * .7, (1, 1, 1), .5 * lit); c.restore()
    peye34(c, R * .30, -R * .22, R * .40, (look[0] * facing, look[1]), lid, blink, lit, brow, -1)
    if wear > .5: hat34(c, -R * .05, R * .10, R * 1.06, -.10, lit)
    c.restore(); c.restore(); c.restore(); return x + facing * hx, y + hy - hp
def ptop34(c, x, y, s, rot=0.0, flap=0.0, lit=1.0, t=0.0, hat=0.0):
    """From straight above, wings out, bill first. s: her span. rot 0: she flies up the picture."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = max(2.0, s * .018); c.save(); c.translate(x, y); c.rotate(rot); c.set_line_join(cairo.LINE_JOIN_ROUND); w = 1 - .16 * abs(flap)
    path(c, ('M', -.05 * s, .22 * s), ('L', -.08 * s, .36 * s), ('L', .08 * s, .36 * s), ('L', .05 * s, .22 * s), 'Z'); fill_stroke(c, q(PWG), lw, ink)
    for k in (-1, 1): path(c, ('M', k * .05 * s, -.10 * s), ('C', k * .20 * s * w, -.17 * s, k * .36 * s * w, -.10 * s, k * .50 * s * w, .03 * s), ('L', k * .47 * s * w, .10 * s), ('L', k * .41 * s * w, .09 * s), ('L', k * .36 * s * w, .15 * s), ('C', k * .24 * s * w, .10 * s, k * .14 * s, .14 * s, k * .05 * s, .14 * s), 'Z'); fill_stroke(c, q(PBDD), lw, ink); path(c, ('M', k * .06 * s, -.06 * s), ('C', k * .18 * s * w, -.11 * s, k * .30 * s * w, -.07 * s, k * .38 * s * w, .02 * s), ('C', k * .26 * s * w, .05 * s, k * .14 * s, .05 * s, k * .06 * s, .06 * s), 'Z'); fillc(c, q(PBD), .9)
    oval(c, 0, .06 * s, .085 * s, .19 * s); fill_stroke(c, q(PBD), lw, ink); path(c, ('M', -.028 * s, -.16 * s), ('L', -.016 * s, -.42 * s), ('C', -.012 * s, -.45 * s, .012 * s, -.45 * s, .016 * s, -.42 * s), ('L', .028 * s, -.16 * s), 'Z'); fill_stroke(c, q(PBL), lw, ink); (c.new_path(), c.arc(0, -.36 * s, .075 * s, 0, 7), fill_stroke(c, q(EMBER), lw, ink)) if hat else None; c.new_path(); c.arc(0, -.15 * s, .062 * s, 0, 7); fill_stroke(c, q(PW), lw, ink); c.restore()
def bird34(c, x, y, s, ph, col, a=1.0):
    """One of the others, far away: two strokes."""
    u = .5 + .5 * math.sin(ph); path(c, ('M', x - s, y - s * .5 * u), ('C', x - s * .5, y - s * .62 * u - s * .06, x - s * .2, y - s * .1, x, y), ('C', x + s * .2, y - s * .1, x + s * .5, y - s * .62 * u - s * .06, x + s, y - s * .5 * u)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(max(2, s * .22)); c.set_source_rgba(*(rgb(col) if isinstance(col, str) else col), a); c.stroke()

# ---------------- the eye, from the inside ----------------
_c34 = {}
def tiers34(n=12):
    """The steps of the stadium, from the rim down: (0 to 1, height in the middle, how much it climbs at the sides, how big its lumps are)."""
    return [(e, lerp(1215, 560, e ** .92), lerp(-30, 900, e ** 1.25), lerp(34, 98, e)) for e in [1 - i / (n - 1) for i in range(n)]]
def ty34(x, yc, A): return yc - A * ((x - 780) / 780) ** 2
def _wall34(kind, w=1560, h=1900):
    """The far side of the wall, as steps of cloud, each one in front of the one above it. kind: dark, lit (lightning inside), rose (sunrise). Blit at (-240, 0). Above the rim it is empty."""
    if ('wall', kind) in _c34: return _c34['wall', kind]
    s, c = surface(w, h, True); R = random.Random(34); T = tiers34()
    P = {'dark': (('A9B4F2', '4C56A8'), ('5862B4', '2A3174'), ('232A66', '141A46')), 'lit': (('FBF8FF', 'B7A8FF'), ('CFC2FF', '8474E6'), ('8E80EA', '4B44A8')), 'rose': (('FFF0DC', 'F2A9A4'), ('F6B7A6', 'B478A8'), ('9A6CA6', '5C4A8C'))}[kind]
    def colr(e, j): a, b = (P[1][j], P[0][j]) if e > .5 else (P[2][j], P[1][j]); return fd(a, b, (e - .5) * 2 if e > .5 else e * 2)
    for i, (e, yc, A, r) in enumerate(T):
        hi, lo = colr(e, 0), colr(e, 1); step = r * 1.12; xs = [x * step - 40 + R.uniform(-.25, .25) * step for x in range(int((w + 120) / step) + 1)]
        c.new_path(); c.move_to(-60, h); [c.line_to(x, ty34(x, yc, A) + r * .30) for x in range(-60, w + 61, 30)]; c.line_to(w + 60, h); c.close_path(); g = cairo.LinearGradient(0, yc - A * .3, 0, yc + 260); g.add_color_stop_rgb(0, *mix(lo, hi, .35)); g.add_color_stop_rgb(1, *lo); c.set_source(g); c.fill()
        for x in xs:
            q = r * R.uniform(.62, 1.12); sh = clamp(.62 + .38 * math.cos((x - 420) / 520)); y = ty34(x, yc, A) + r * .34 + R.uniform(-.10, .20) * r; lump34(c, x, y, q, mix(lo, hi, .35 + .65 * sh), mix(lo, (0, 0, .05), .10))
        c.new_path(); [c.line_to(x, ty34(x, yc, A) + r * 1.0) for x in range(-60, w + 61, 30)]; [c.line_to(x, ty34(x, yc, A) + r * 1.0 + 46) for x in range(w + 60, -61, -30)]; c.close_path(); fillc(c, lo, .55)
    # the rain under it
    g = cairo.LinearGradient(0, 1060, 0, 1300); g.add_color_stop_rgba(0, *colr(0, 1), 0); g.add_color_stop_rgba(1, *colr(0, 1), 1); c.rectangle(0, 1060, w, h); c.set_source(g); c.fill()
    for _ in range(420): x, y, L = R.uniform(-20, w + 60), R.uniform(960, 1290), R.uniform(40, 150); line(c, [(x, y), (x - L * .42, y + L)], R.uniform(2, 4), colr(.3, 0), R.uniform(.05, .20))
    _c34['wall', kind] = s; return s
def _sky34(tod='night', w=1560, h=1900):
    if ('sky', tod) in _c34: return _c34['sky', tod]
    s, c = surface(w, h); R = random.Random(8); sk = {'night': ('050820', '0B1238', '1A2664', '35458E'), 'late': ('0A1238', '22306E', '5A5A9E', '9A86B4')}[tod]; vgrad(c, [(i / 3, q) for i, q in enumerate(sk)], 0, 900, w, h)
    for _ in range(330): x, y, q = R.uniform(0, w), R.uniform(0, 880), R.random() ** 3; c.new_path(); c.arc(x, y, 1.2 + 2.8 * q, 0, 7); fillc(c, (1, 1, .96), R.uniform(.35, 1))
    c.push_group(); [soft(c, 200 + 130 * i, 620 - 78 * i, 190, 120, rgb('A9B4FF'), .16, -.55) for i in range(9)]; g = c.pop_group(); c.set_source(g); c.paint_with_alpha(.8); _c34['sky', tod] = s; return s
def flashes34(t, times):
    v = 0.0
    for t0, k in times:
        u = t - t0
        if u >= 0: v = max(v, k * max(math.exp(-u * 10), .8 * math.exp(-(u - .14) * 6) if u >= .14 else 0))
    return min(1.0, v)
def spin34(c, t, a=.30, v=1.0, col=(.90, .93, 1), dx=-240):
    """The wall turns: light streaks that run to the left along its steps, all the time."""
    c.save(); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i, (e, yc, A, r) in enumerate(tiers34()):
        sp = lerp(620, 300, e) * v; c.set_dash([120 + 30 * (i % 3), 260 + 70 * (i % 4), 40, 330 + 50 * (i % 3)], t * sp + 97 * i); c.new_path(); [c.line_to(x + dx, ty34(x, yc, A) + r * .95) for x in range(-40, 1601, 40)]; c.set_line_width(lerp(4, 8, e)); c.set_source_rgba(*col, a * lerp(.5, 1, e)); c.stroke()
    c.set_dash([]); c.restore()
def eye34(c, t, k=0.0, turn=1.0, sky='night', pan=0.0, rose=0.0, stars=True):
    """Sky, stars and the far wall. k: lightning inside the wall. Nothing below y 1290: put a ground there."""
    blit(c, _sky34(sky), -240 + pan * .3, 0); dx = -240 + pan
    for kind, al in (('dark', 1.0), ('lit', k), ('rose', rose)):
        if al > .01: c.set_source_surface(_wall34(kind), dx, 0); c.paint_with_alpha(min(1, al)) if al < .999 else c.paint()
    spin34(c, t, .30 + .2 * k, turn, dx=dx)
def bolt34(c, x, y0, y1, seed, a=1.0, w=9):
    R = random.Random(seed); P = [(x, y0)]; n = 7
    for i in range(1, n + 1): P.append((x + R.uniform(-60, 60) + 18 * i, lerp(y0, y1, i / n)))
    glow(c, P[3][0], P[3][1], 420, rgb('CFC2FF'), .45 * a); line(c, P, w * 2.4, rgb('B7A8FF'), .45 * a); line(c, P, w, (1, 1, 1), a); q = P[3]; line(c, [q, (q[0] - 70, q[1] + 60), (q[0] - 90, q[1] + 130)], w * .6, (1, 1, 1), a)
def flock34(c, t, cx=540, cy=900, rx=430, ry=70, n=26, s=17, col='DDE4FF', seed=2, v=.32, front=None, a=.9):
    """The others. They go round with the wall, to the left on the far side. front: only those in front (True) or behind (False)."""
    R = random.Random(seed)
    for i in range(n):
        th = R.uniform(0, 6.283) - t * v * R.uniform(.85, 1.15); d = -math.sin(th); q = R.uniform(.72, 1.12); x, y = cx + rx * q * math.cos(th), cy + ry * q * d + R.uniform(-ry * .9, ry * .9); z = 1 + .55 * d
        if front is not None and (d > 0) != front: continue
        bird34(c, x, y, s * z * R.uniform(.8, 1.2), t * R.uniform(5, 8) + i, col, a * (.55 + .45 * (d + 1) / 2))
def land34(c, t, y0=1285, tod='night'):
    """The country far below: fields in the dark, a river with a piece of moon in it, clumps of pines."""
    if 'land' not in _c34:
        sf, x_ = surface(W + 600, 760); vgrad(x_, [(0, '27316E'), (.4, '182050'), (1, '0B1030')], 0, 640, W + 600, 760); R = random.Random(4); rows = [0, 16, 40, 78, 134, 214, 330, 500, 760]
        for j, (a, b) in enumerate(zip(rows, rows[1:])):
            za, zb = .22 + a / 330, .22 + b / 330; X = -1700 - R.uniform(0, 300)
            while X < 1700: w_ = R.uniform(150, 420); poly(x_, [(840 + X * za, a), (840 + (X + w_) * za, a), (840 + (X + w_) * zb, b), (840 + X * zb, b)]); fillc(x_, R.choice(('2C3878', '1E2A60', '34407F', '22305E', '2A3F6E')), .75); X += w_ + 14
        path(x_, ('M', 1000, 0), ('C', 940, 60, 1120, 120, 1000, 220), ('C', 860, 330, 1060, 470, 860, 760), ('L', 1200, 760), ('C', 1280, 470, 1060, 330, 1150, 220), ('C', 1220, 120, 1000, 60, 1016, 0), 'Z'); lgrad(x_, 0, 0, 0, 760, ((0, 'B9C4FF', .9), (.5, '6A78CE', .85), (1, '3A4590', .8))); x_.fill()
        for _ in range(58):
            v = R.random(); x, y, q = R.uniform(0, W + 600), 8 + 700 * v ** 2, 8 + 62 * v ** 1.3
            for _ in range(R.randint(2, 5)): u = x + R.uniform(-1.6, 1.6) * q; h = q * R.uniform(1.2, 2.0); poly(x_, [(u - q * .34, y + q * .2), (u, y - h), (u + q * .34, y + q * .2)]); fillc(x_, '0B1132', .96)
        _c34['land'] = sf
    c.set_source_surface(_c34['land'], -300, y0); c.get_source().set_extend(cairo.EXTEND_PAD); c.rectangle(-900, y0, W + 1800, H); c.fill()

# ---------------- the storm on a map ----------------
def _storm34(kind='day', N=1900, r0=150):
    """The whole hurricane from above, with a hole in the middle. It turns to the left (counterclockwise), so its arms trail to the right. kind: night is the same from below."""
    if ('storm', kind) in _c34: return _c34['storm', kind]
    s, c = surface(N, N, True); R = random.Random(12); C = N / 2; Q = []
    for arm in range(3):
        for i in range(300):
            v = i / 299; r = 190 + 740 * v ** 1.05; ph = arm * 2.094 + 1.75 * math.log(r / 150) + R.uniform(-.16, .16) * (1 + 1.2 * v); rr_ = r + R.uniform(-1, 1) * (26 + 88 * v); Q.append((rr_, ph, lerp(38, 74, v) * R.uniform(.7, 1.2), 1 - ramp(v, .72, 1.0) * .8))
    for i in range(210): Q.append((R.uniform(182, 300), R.uniform(0, 6.283), R.uniform(30, 52), 1))
    for i in range(330): Q.append((R.uniform(290, 470), R.uniform(0, 6.283), R.uniform(38, 66), 1))
    for r, ph, q, al in sorted(Q, reverse=True):
        x, y = C + r * math.cos(ph), C + r * math.sin(ph); k = clamp(1 - (r - 170) / 780); hi, lo = (fd('8D97DC', 'F2F3FF', k), fd('4C57A6', '9AA3E2', k)) if kind == 'day' else (fd('222C66', '5A66BA', k), fd('141A44', '2C3678', k)); al = al if kind == 'day' else 1; c.push_group(); lump34(c, x, y, q, hi, lo); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(al)
    c.save(); c.set_operator(cairo.OPERATOR_CLEAR); c.new_path(); c.arc(C, C, r0 + 8, 0, 7); c.fill(); c.restore()
    for i in range(46): b = i / 46 * 2 * math.pi; q = R.uniform(17, 27); lump34(c, C + (r0 + 12) * math.cos(b), C + (r0 + 12) * math.sin(b), q, rgb('FFFFFF' if kind == 'day' else '8A96E2'), rgb('A9B0EA' if kind == 'day' else '4450A0'))
    _c34['storm', kind] = s; return s
def storm34(c, x, y, z, t, v=.34, a=1.0, kind='day'):
    s = _storm34(kind); c.save(); c.translate(x, y); c.scale(z, z); c.rotate(-t * v); c.set_source_surface(s, -950, -950); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint_with_alpha(a); c.restore()
def coast34(c, dy=0.0, dx=0.0, z=1.0):
    """A map with no names: the sea below, the land above."""
    c.save(); c.translate(540 + dx, 960 + dy); c.scale(z, z); c.translate(-540, -960); c.rectangle(-2500, -2600, 6000, 6400); fillc(c, '1C3C86'); [line(c, [(x, y), (x + 60, y)], 6, rgb('4C70C0'), .5) for x, y in [(R_.uniform(-900, 2000), R_.uniform(1000, 3400)) for R_ in [random.Random(5)] for _ in range(90)]]
    P = [(-2500, 940), (-600, 900), (-260, 960), (-80, 900), (90, 930), (170, 1010), (260, 990), (300, 900), (420, 860), (520, 900), (560, 980), (680, 1010), (800, 940), (930, 960), (1040, 1040), (1130, 1000), (1240, 1100), (1420, 1090), (3500, 1000), (3500, -2600), (-2500, -2600)]
    for w_, col, al in ((46, '6E95DE', .35), (22, 'A9C6F2', .5)): c.new_path(); [c.line_to(*p) for p in P[:-2]]; c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_width(w_); c.set_source_rgba(*rgb(col), al); c.stroke()
    poly(c, P); fillc(c, '3E7A66'); c.save(); poly(c, P); c.clip(); R = random.Random(9); [oval(c, R.uniform(-900, 2000), R.uniform(-2400, 900), R.uniform(60, 200), R.uniform(30, 90), R.uniform(-.4, .4)) or fillc(c, R.choice(('48896F', '356D5E', '529478')), .7) for _ in range(120)]; [line(c, [(x, y) for x, y in zip([x0, x0 + 40, x0 - 20, x0 + 30, x0 + 10], [1040, 700, 300, -300, -1500])], 9, rgb('6E95DE'), .8) for x0 in (-300, 150, 760, 1300)]; c.restore(); poly(c, P); c.set_source_rgb(*INK); c.set_line_width(8); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); c.restore()
def home34(c, x, y, s, k=1.0):
    """The house as a sign on a map."""
    if k < .03: return
    c.save(); c.translate(x, y); c.scale(s * k, s * k); c.set_line_join(cairo.LINE_JOIN_ROUND); rr(c, -.36, -.42, .72, .46, .03); fill_stroke(c, PAPER, .07); poly(c, [(-.52, -.40), (0, -.86), (.52, -.40)]); fill_stroke(c, EMBER, .07); rr(c, -.09, -.24, .18, .28, .02); fill_stroke(c, SUN, .05); c.restore()
def wayarc34(c, x, y, r, a0, a1, k, col=PAPER, w=26):
    """An arrow along the wall, from the angle a0 to a1."""
    if k <= .02: return
    b = lerp(a0, a1, k); n = 24; P = [(x + r * math.cos(lerp(a0, b, i / n)), y + r * math.sin(lerp(a0, b, i / n))) for i in range(n + 1)]; d = math.copysign(1, a1 - a0); tx, ty = -math.sin(b) * d, math.cos(b) * d; e = P[-1]; hd = [(e[0] + tx * w * 2.3, e[1] + ty * w * 2.3), (e[0] - ty * w * 1.6, e[1] + tx * w * 1.6), (e[0] + ty * w * 1.6, e[1] - tx * w * 1.6)]
    for q, cl in ((w * 1.9, INK), (w, col)): line(c, P, q, cl); poly(c, hd); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*cl); c.set_line_width(q * .9 if cl == INK else 2); c.fill_preserve(); c.stroke()

# ---------------- the house and its yard ----------------
TD34 = {
 'night': dict(lit=.50, side='86A9C6', roof='4E5B8E', g=('33457E', '1B2656', '0E1538'), pine=('24345E', '182347', '3A2E4E'), far='1C2655'),
 'storm': dict(lit=.34, side='6E90B2', roof='3E4A7C', g=('26356A', '141D48', '0A1030'), pine=('1A2850', '111A3C', '2A2242'), far='141C44'),
 'dawn':  dict(lit=.96, side='A9CBE0', roof='7A86B4', g=('C9B87E', '7FA06C', '3F6E5E'), pine=('4F8A62', '356B55', '8A5A4A'), far='B98FA6'),
}
def lpine34(c, x, y, h, lean=0.0, P=None, seed=0, broken=False, t=0.0, shiver=0.0):
    """A tall southern pine: a long bare trunk and a few clumps at the top. lean: how far the wind bends it (in parts of h)."""
    P = P or TD34['night']['pine']; R = random.Random(seed); lean += shiver * .02 * math.sin(t * 11 + seed); f = lambda u: (x + lean * h * u ** 1.9, y - h * u * (1 - .10 * abs(lean) * u)); w = h * .030; top = .62 if broken else 1.0; pts = [f(i / 12 * top) for i in range(13)]
    for i in range(12): line(c, [pts[i], pts[i + 1]], w * (1.5 - .75 * i / 12), rgb(P[2]))
    if broken: a, b = pts[-1], pts[-2]; poly(c, [(a[0] - w * .6, a[1] + w), (a[0] - w * .7, a[1] - w * 2.4), (a[0] - w * .1, a[1] - w * .7), (a[0] + w * .5, a[1] - w * 1.9), (a[0] + w * .7, a[1] + w)]); fillc(c, 'E0B07A', .8); return
    for i in range(9):
        u = 1.02 - .055 * i; a = f(min(1.0, u)); q = h * (.070 + .013 * i) * R.uniform(.8, 1.2); dx = R.uniform(-1, 1) * h * (.03 + .020 * i) + lean * h * .16; line(c, [a, (a[0] + dx, a[1] - q * .1)], w * .5, rgb(P[2])); oval(c, a[0] + dx, a[1] - q * .15, q * 1.35, q * .72, lean * .6); fillc(c, P[1]); oval(c, a[0] + dx - q * .15, a[1] - q * .32, q * 1.15, q * .50, lean * .6); fillc(c, P[0])
def chime34(c, x, y, s, wind, t, lit):
    """A wind chime. It knows more than he does."""
    ink = mink(lit); a = wind * 1.05 + .10 * abs(wind) * math.sin(t * 17); line(c, [(x, y - s * .5), (x, y)], s * .05, ink); oval(c, x, y, s * .26, s * .07); fill_stroke(c, mt('C98A4A', lit), s * .05, ink)
    for i in range(4): b = a + .14 * abs(wind) * math.sin(t * 13 + i * 1.7); px = x + (-.18 + .12 * i) * s; L = s * (.62 + .10 * (i % 2)); line(c, [(px, y + s * .05), (px + L * math.sin(b), y + s * .05 + L * math.cos(b))], s * .085, ink); line(c, [(px, y + s * .07), (px + L * math.sin(b), y + s * .05 + L * math.cos(b))], s * .045, mt('E6E4F4', lit))
def plank34(c, x, y, w, h, word, size, lit, seed=1, drip=True):
    """A window with boards on it, and what he thinks of the storm."""
    ink = mink(lit); R = random.Random(seed); rrect_(c, x - w / 2 - 8, y - h / 2 - 8, w + 16, h + 16, 4, mt('F4EEE2', lit), 7, ink); n = 4
    for i in range(n): hh = h / n; rr(c, x - w / 2 - R.uniform(2, 9), y - h / 2 + hh * i, w + R.uniform(8, 18), hh, 3); fill_stroke(c, mt(('D9A868', 'CB9756', 'E2B679', 'D29F60')[i], lit), 6, ink); [(c.new_path(), c.arc(x + k * (w / 2 - 12), y - h / 2 + hh * (i + .5), 3.5, 0, 7), fillc(c, ink)) for k in (-1, 1)]
    text(c, word, x, y + size * .36, size, mt('E8202C', min(1, lit + .45))); [line(c, [(x + dx * w, y + size * .30), (x + dx * w, y + size * (.55 + .2 * R.random()))], 5, mt('E8202C', min(1, lit + .45))) for dx in (-.22, .27)] if drip else None
def house34(c, x, y, s, t, tod='night', open_=0.0, ribbon=0.0, wind=0.0, glow_=0.0, inside=None, lit=None, front=None, bowk=1.0):
    """His house from the front. x, y: the ground at the foot of the steps; s: 1 is 980 wide. open_: the door, 1 lies back against the wall. ribbon: it is tied to the post. inside(c): what one sees in the door (0, 0 is the middle of the threshold). wind: -1 to 1."""
    P = TD34[tod]; lit = P['lit'] if lit is None else lit; ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.rectangle(-440, -100, 880, 100); fill_stroke(c, q('5A4E62'), 9, ink); [line(c, [(-430 + 40 * i, -98), (-470 + 40 * i, 0)], 4, ink, .5) for i in range(24)]
    c.rectangle(-440, -580, 880, 490); fill_stroke(c, q(P['side']), 11, ink); [line(c, [(-434, -560 + 31 * i), (434, -560 + 31 * i)], 3.5, ink, .28) for i in range(16)]
    plank34(c, -350, -340, 160, 210, 'NOT', 84, lit, 3); plank34(c, 350, -340, 160, 210, 'TODAY', 60, lit, 6)
    # the doorway
    c.rectangle(-100, -448, 200, 356); fill_stroke(c, q('F4EEE2'), 9, ink); c.rectangle(-84, -432, 168, 340); fillc(c, mix(mt('2A2440', lit), rgb('FFC766'), .85 * glow_)); c.save(); c.rectangle(-84, -432, 168, 340); c.clip(); (c.save(), c.translate(0, -92), inside(c), c.restore()) if inside else None; c.restore(); c.rectangle(-84, -432, 168, 340); c.set_source_rgb(*ink); c.set_line_width(8); c.stroke()
    text(c, '34', 0, -462, 40, q('E8674F')) if False else None; rrect_(c, 122, -420, 46, 62, 8, q('55597E'), 7, ink); oval(c, 145, -388, 13, 19); fillc(c, q('8A90B8'))
    a = open_ * math.pi * .94; dw = 168 * math.cos(a); sk = 26 * math.sin(a); D = [(-84, -432), (-84 + dw, -432 - sk), (-84 + dw, -92 + sk), (-84, -92)]      # hinges on the left, opens toward us
    poly(c, D); fill_stroke(c, q('F2DFB4') if a < 1.57 else q('E2CDA0'), 9, ink); m = lambda u, v: (-84 + dw * u, lerp(-432 - sk * u, -92 + sk * u, v))
    for v0, v1 in ((.08, .46), (.56, .92)): poly(c, [m(.16, v0), m(.84, v0), m(.84, v1), m(.16, v1)]); c.set_source_rgb(*mix(q('F2DFB4'), ink, .30)); c.set_line_width(6); c.stroke()
    kx, ky = m(.90, .54); c.new_path(); c.arc(kx, ky, 11, 0, 7); fill_stroke(c, q(SUN), 5, ink)
    # porch
    rrect_(c, -478, -100, 956, 26, 5, q('C9B9AE'), 8, ink); [rrect_(c, -130 - 22 * i, -74 + 25 * i, 260 + 44 * i, 27, 4, q(('BBAAA2', 'AE9C98', 'A08E90')[i]), 7, ink) for i in range(3)]
    for k in (-1, 1): line(c, [(k * 262, -182), (k * 450, -182)], 16, ink); line(c, [(k * 262, -182), (k * 450, -182)], 7, q('F4EEE2')); [line(c, [(k * (282 + 24 * i), -178), (k * (282 + 24 * i), -100)], 10, ink) or line(c, [(k * (282 + 24 * i), -178), (k * (282 + 24 * i), -100)], 4, q('F4EEE2')) for i in range(7)]
    for px in (-456, -258, 258, 456): rrect_(c, px - 11, -590, 22, 492, 3, q('F4EEE2'), 7, ink)
    if ribbon > .02: bow(c, kx - 14 * open_, ky, 74 * ribbon * bowk, t, .15 + abs(wind), min(1, lit + .35))
    chime34(c, 196, -548, 92, wind, t, lit)
    poly(c, [(-500, -576), (-440, -664), (440, -664), (500, -576)]); fill_stroke(c, q(P['roof']), 11, ink); poly(c, [(-452, -656), (-330, -836), (330, -836), (452, -656)]); fill_stroke(c, mix(q(P['roof']), (1, 1, 1), .10), 11, ink)
    [line(c, [(-430 + 78 * i, -664), (-318 + 57.8 * i, -830)], 4, ink, .30) for i in range(12)]; [line(c, [(-430 + 78 * i, -664), (-486 + 88.4 * i, -580)], 4, ink, .30) for i in range(12)]; rrect_(c, 180, -900, 62, 110, 4, q('B4685A'), 9, ink)
    if front: front(c)
    c.restore()
def ground34(c, t, y, tod='night', puddles=True, seed=3):
    """Grass, flattened by the first half, with puddles that hold a few stars."""
    P = TD34[tod]; c.rectangle(-400, y, W + 800, H); lgrad(c, 0, y, 0, H, ((0, P['g'][0]), (.35, P['g'][1]), (1, P['g'][2]))); c.fill(); R = random.Random(seed); wt = {'night': 'A9B6F6', 'storm': '5A68B0', 'dawn': 'FFE3B8'}[tod]
    for i in range(70): v = R.random(); x, yy = R.uniform(-200, W + 200), y + 14 + 760 * v ** 1.5; q = 10 + 34 * v; line(c, [(x, yy), (x - q * 1.1, yy - q * .55)], 3 + 3 * v, mix(rgb(P['g'][0]), (1, 1, 1), .18), .45)
    if puddles: [(oval(c, x, yy, a, a * .16), fillc(c, wt, .50), oval(c, x - a * .1, yy - a * .02, a * .62, a * .07), fillc(c, (1, 1, 1), .22)) for x, yy, a in ((180, y + 128, 130), (900, y + 250, 170), (330, y + 560, 220), (820, y + 690, 180))]
def debris34(c, t, y, lit, seed=5, items=('branch', 'can', 'bird', 'branch')):
    ink = mink(lit); q = lambda v: mt(v, lit)
    def branch(x, y_, s, r): c.save(); c.translate(x, y_); c.rotate(r); [line(c, P_, w_, col) for P_, w in (([(0, 0), (s, 0)], .06), ([(s * .3, 0), (s * .55, -s * .22)], .04), ([(s * .5, 0), (s * .78, s * .16)], .04)) for w_, col in ((s * w * 2, ink), (s * w, q('8A6248')))]; [(oval(c, s * a, s * b, s * .16, s * .09, -.4), fill_stroke(c, q('3E7A5E'), s * .03, ink)) for a, b in ((.60, -.26), (.84, .18), (1.02, -.02))]; c.restore()
    if 'branch' in items: branch(60, y + 86, 170, -.12); branch(760, y + 356, 210, .10)
    if 'can' in items: c.save(); c.translate(950, y + 60); c.rotate(-1.45); rr(c, -36, -100, 72, 100, 8); fill_stroke(c, q('8A93B4'), 8, ink); [line(c, [(-20 + 20 * i, -90), (-20 + 20 * i, -10)], 4, ink, .5) for i in range(3)]; oval(c, 0, -100, 42, 12); fill_stroke(c, q('A9B2D0'), 7, ink); c.restore()
    if 'bird' in items: c.save(); c.translate(118, y + 236); c.rotate(-.30); [line(c, [(dx, 0), (dx + 4, -84)], 6, ink) for dx in (-8, 12)]; path(c, ('M', -52, -96), ('C', -40, -140, 30, -140, 44, -100), ('C', 30, -76, -30, -72, -52, -96), 'Z'); fill_stroke(c, q('F27BA6'), 8, ink); path(c, ('M', 34, -112), ('C', 70, -140, 20, -180, 52, -206)); c.set_source_rgb(*ink); c.set_line_width(24); c.stroke(); path(c, ('M', 34, -112), ('C', 70, -140, 20, -180, 52, -206)); c.set_source_rgb(*q('F27BA6')); c.set_line_width(12); c.stroke(); c.new_path(); c.arc(56, -206, 13, 0, 7); fill_stroke(c, q('F27BA6'), 6, ink); poly(c, [(66, -210), (88, -196), (66, -198)]); fill_stroke(c, q('FFF0D0'), 5, ink); c.restore()
def backwall34(c, t, k=0.0, tod='night', up=250, cover=0.0, hz=1130, wind=0.0, seed=1, pines=True, trail=1.0, z=1.0):
    """Behind house or yard: stars, the wall over the trees, a row of pines. cover: how far the next wall has come (1: it stands over the trees and the stars are gone)."""
    P = TD34[tod]
    if tod == 'dawn': c.rectangle(-400, -300, W + 800, hz + 340); lgrad(c, 0, 0, 0, hz, ((0, '6E93DC'), (.40, 'B9B4E2'), (.68, 'FFC6A2'), (.90, 'FFE7B0'), (1, 'FFF3CE'))); c.fill()
    else:
        c.save(); c.translate(540, hz); zz = z * (1 + 1.10 * cover); c.scale(zz, zz); c.translate(-540, -(1290 - up * 0) + up * .0); c.translate(0, 150 - 260 * cover); eye34(c, t, k, 1 + cover, stars=True); c.restore()
        if tod == 'storm': c.rectangle(-300, -300, W + 600, H + 600); fillc(c, (.04, .05, .16), .55)
    if pines:
        R = random.Random(seed * 7 + 2); c.rectangle(-300, hz - 46, W + 600, 80); fillc(c, P['far'])
        for i in range(15): x = -90 + 92 * i + R.uniform(-26, 26); lpine34(c, x, hz + 8, R.uniform(230, 400), -.16 + .9 * wind * .42 + R.uniform(-.05, .05) if tod != 'dawn' else -.05 + R.uniform(-.06, .06), P['pine'], seed * 100 + i, i in (3, 9), t, abs(wind) * 1.4)

# ---------------- him, for this night ----------------
def bare34(fn):
    """Draw something with his head in it, but without the cap."""
    keep = rig.cap; rig.cap = lambda *a, **k: None
    try: return fn()
    finally: rig.cap = keep
def bald34(c, x, y, r, **k):
    """His head without the cap. One can see why he wears it."""
    bare34(lambda: head(c, x, y, r, **k)); s = k.get('sun'); s = SUNNY[0] if s is None else s; a = k.get('tilt', 0.0); c.save(); c.translate(x, y); c.rotate(a)
    for cx, cy, q in ((-.30, -.62, .17), (.26, -.74, .11), (.42, -.44, .09), (-.04, -.86, .07)): c.new_path(); c.arc(cx * r, cy * r, q * r, 0, 7); fillc(c, mix(CRATER, rgb('FFC25E'), s)); c.new_path(); c.arc(cx * r, cy * r, q * r * .82, .15, 2.7); c.set_source_rgba(1, 1, 1, .55); c.set_line_width(q * r * .22); c.stroke()
    c.restore()
def deck34(c, x, y, s, lit=.6, col='E8674F'):
    """A folding lawn chair, from the front."""
    ink = mink(lit); q = lambda v: mt(v, lit)
    for k in (-1, 1): line(c, [(x + k * s * .34, y - s * .95), (x + k * s * .30, y)], s * .075, ink); line(c, [(x + k * s * .34, y - s * .95), (x + k * s * .30, y)], s * .038, q('DDE2F2')); line(c, [(x + k * s * .40, y - s * .44), (x + k * s * .42, y + s * .05)], s * .075, ink); line(c, [(x + k * s * .40, y - s * .44), (x + k * s * .42, y + s * .05)], s * .038, q('DDE2F2'))
    for i in range(5): yy = y - s * (.93 - .115 * i); line(c, [(x - s * .33, yy), (x + s * .33, yy)], s * .115, ink); line(c, [(x - s * .33, yy), (x + s * .33, yy)], s * .080, q(col if i % 2 == 0 else 'FFF1DC'))
    poly(c, [(x - s * .34, y - s * .36), (x + s * .34, y - s * .36), (x + s * .42, y - s * .20), (x - s * .42, y - s * .20)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, q(col), s * .030, ink)
    for k in (-1, 1): line(c, [(x + k * s * .36, y - s * .44), (x + k * s * .46, y - s * .42)], s * .09, ink); line(c, [(x + k * s * .36, y - s * .44), (x + k * s * .46, y - s * .42)], s * .05, q('F4F4FA'))
def lounge34(c, x, y, s, t, lit=.8, hands=None, soda=True, zz=0.0, bend=(1, -1), chair=True, hd=None, lean=0.0, **face):
    """Him in his lawn chair, facing us. x, y: ground; s: height of the chair. Returns where his head is."""
    ink = INK; (deck34(c, x, y, s, lit) if chair else None); r = s * .235; hx, hy = x + lean * s, y - s * .92 + .008 * s * math.sin(t * 2.2)
    c.new_path(); c.move_to(x - s * .20, y - s * .24); c.curve_to(x - s * .27, y - s * .50, x - s * .22, hy + r * 1.1, x + lean * s * .8, hy + r * .95); c.curve_to(x + s * .22, hy + r * 1.1, x + s * .27, y - s * .50, x + s * .20, y - s * .24); c.close_path(); fill_stroke(c, TEAL, r * .115)
    for k in (-1, 1): line(c, [(x + k * r * .50, hy + r * 1.35), (x + k * r * .56, y - s * .28)], r * .28, INK); line(c, [(x + k * r * .50, hy + r * 1.35), (x + k * r * .56, y - s * .28)], r * .14, SUN)
    for k in (-1, 1): a, b, d = (x + k * s * .10, y - s * .26), (x + k * s * .22, y - s * .30), (x + k * s * .20, y - s * .01); line(c, [a, b, d], s * .135, INK); line(c, [a, b, d], s * .095, rgb('3A3F70'))
    for k in (-1, 1): boot29(c, x + k * s * .20 - (s * .10 if k < 0 else -s * .10), y + s * .045, s * .27, max(lit, .8), 1.0, k, 0, 'ribbon' if k > 0 else 'yellow', 1, t)
    hands = hands or ((-.40, -.47), (.40, -.47)); H_ = [(x + h[0] * s, y + h[1] * s) if h else None for h in hands]
    for i, k in enumerate((-1, 1)):
        if H_[i]: sleeve(c, (x + k * s * .185, hy + r * 1.62), H_[i], r * .98, bend[i])
    if soda and H_[1]: sx, sy = H_[1][0] + r * .12, H_[1][1] - r * .10; rr(c, sx - r * .20, sy - r * .62, r * .40, r * .66, r * .08); fill_stroke(c, rgb('8DE0D2'), r * .10); c.rectangle(sx - r * .15, sy - r * .40, r * .30, r * .20); fillc(c, PAPER)
    rr(c, hx - r * .62, hy + r * .84, r * 1.24, r * .40, r * .2); fill_stroke(c, mix(TEAL, INK, .22), r * .10); face.setdefault('halo', False); (hd or head)(c, hx, hy, r, **face)
    if zz > 0:
        for i in range(3): u = (t * .55 + i / 3) % 1; text(c, 'Z', hx + r * (.9 + 1.2 * u), hy - r * (.8 + 1.9 * u), r * (.5 + .5 * u), rgb('DDE4FF'), stroke=r * .08) if u < .9 else None
    return hx, hy, r
def him34(c, x, y, s, t=0.0, bald=False, facing=1, wear=True, **k):
    """Him standing or running, with the ribbon on his pack; bald: she has his cap."""
    f = lambda: heropack(c, x, y, s, t, 1, facing, 1.0, **k)
    if not bald: return f()
    r = bare34(f); hd, q = r['head'], r['r']; g = SUNNY[0]
    for cx, cy, b in ((-.30, -.62, .17), (.26, -.74, .11), (.42, -.44, .09)): c.new_path(); c.arc(hd[0] + cx * q, hd[1] + cy * q, b * q, 0, 7); fillc(c, mix(CRATER, rgb('FFC25E'), g))
    return r

# ---------------- the one with the light, close ----------------
def ribbonline34(c, P, w, t, a=1.0):
    """The ribbon that comes out of the dark behind him and does not end."""
    c.new_path(); c.move_to(*P[0]); [c.curve_to(*P[i], *P[i + 1], *P[i + 2]) for i in range(1, len(P) - 2, 3)]; c.set_line_cap(cairo.LINE_CAP_ROUND); q = c.copy_path(); c.set_source_rgba(.03, .03, .10, .7 * a); c.set_line_width(w * 1.9); c.stroke(); c.append_path(q); c.set_source_rgba(*RIB, a); c.set_line_width(w); c.stroke()
def shh34(c, x, y, r, t, finger=0.0, lamp=1.0, swing=0.0, a=1.0):
    """He looks at us. x, y: where his face would be; r: half the width of his head. The lamp is in front of it, so there is no face, only light. finger: 0 to 1, it comes up."""
    K, C_ = (.04, .05, .13), rgb('FFF3C9'); lw = r * .055; f = .94 + .06 * noise(t * 1.6); lx, ly = x + swing * r, y - r * .04
    def arm(P, w=.74): c.set_line_join(cairo.LINE_JOIN_ROUND); line(c, P, r * w, C_, .85 * a); line(c, P, r * w - lw * 2, K, a)
    glow(c, x, y, r * 7.5, SUN, .50 * f * lamp); arm([(x - r * 1.35, y + r * 2.5), (x - r * 2.25, y + r * .9), (lx - r * .16, ly - r * 1.42)]); c.new_path(); c.arc(lx - r * .08, ly - r * 1.44, r * .36, 0, 7); c.set_source_rgba(*K, a); c.fill_preserve(); c.set_source_rgba(*C_, .85 * a); c.set_line_width(lw); c.stroke()
    body = (('M', x - r * 2.15, y + r * 13), ('C', x - r * 2.25, y + r * 3.2, x - r * 1.95, y + r * 1.75, x - r * .95, y + r * 1.25), ('L', x + r * .95, y + r * 1.25), ('C', x + r * 1.95, y + r * 1.75, x + r * 2.25, y + r * 3.2, x + r * 2.15, y + r * 13), 'Z'); path(c, *body); c.set_source_rgba(*K, a); c.fill_preserve(); c.set_source_rgba(*C_, .85 * a); c.set_line_width(lw); c.stroke(); line(c, [(x, y + r * 1.9), (x, y + r * 13)], lw * .8, C_, .5 * a); [(c.new_path(), c.arc(x + r * .16, y + r * (2.7 + .95 * i), r * .10, 0, 7), c.set_source_rgba(*C_, .8 * a), c.set_line_width(lw * .7), c.stroke()) for i in range(8)]
    for i in range(9): b = math.pi * (.08 + .105 * i); px, py = x + r * 1.18 * math.cos(b) * 1.05, y + r * (1.02 + .62 * math.sin(b)); c.new_path(); c.arc(px, py, r * (.33 + .05 * (i % 2)), 0, 7); c.set_source_rgba(.13, .15, .32, a); c.fill_preserve(); c.set_source_rgba(*C_, .75 * a); c.set_line_width(lw * .8); c.stroke()
    c.new_path(); c.arc(lx, ly - r * .98, r * .34, math.pi, 2 * math.pi); c.set_source_rgba(*K, a); c.set_line_width(r * .10); c.stroke(); glow(c, lx, ly, r * 3.2, SUN_L, .85 * f * lamp); glow(c, lx, ly, r * 1.8, (1, .98, .88), 1.0 * f * lamp); c.new_path(); c.arc(lx, ly, r * 1.02, 0, 7); c.set_source_rgba(1, .985, .90, .98 * lamp); c.fill()
    for dx in (-.62, .62): line(c, [(lx + dx * r, ly - r * .80), (lx + dx * r, ly + r * .80)], r * .055, K, .55 * a)
    rr(c, lx - r * .74, ly - r * 1.06, r * 1.48, r * .24, r * .08); c.set_source_rgba(*K, a); c.fill(); rr(c, lx - r * .74, ly + r * .84, r * 1.48, r * .24, r * .08); c.fill()
    if finger > .02:      # the other hand, from the right, a finger straight up in front of the light
        k = out_back(finger, 1.1); hx, hy = lerp(x + r * 1.3, x + r * .02, k), lerp(y + r * 3.8, y + r * 1.02, k); S_ = (x + r * 1.45, y + r * 2.7); arm([S_, (x + r * 1.95, y + r * 4.2), (hx + r * .42, hy + r * .62)]); c.new_path(); c.arc(S_[0] - r * .10, S_[1] - r * .02, r * .335, 0, 7); c.set_source_rgba(*K, a); c.fill()
        arm([(hx - r * .26, hy + r * .40), (hx + r * .34, hy + r * .34)], .78); line(c, [(hx - r * .06, hy + r * .1), (hx - r * .06, hy - r * .98)], r * .36, C_, .95 * a); line(c, [(hx - r * .06, hy + r * .25), (hx - r * .06, hy - r * .98)], r * .36 - lw * 1.4, K, a)
        [line(c, [(hx + r * (.14 + .17 * i), hy + r * .06), (hx + r * (.14 + .17 * i), hy + r * .34)], lw * .8, C_, .7 * a) for i in range(3)]

# ---------------- inside ----------------
def tiles34(c, lit, hz, w=132):
    c.rectangle(-400, -400, W + 800, H + 800); fillc(c, mt('CFE6DE', lit)); ink = mink(lit)
    for j in range(-3, 9):
        for i in range(-4, 13):
            if (i + j) % 2: c.rectangle(-60 + i * w, hz - (j + 1) * w, w, w); fillc(c, mt('E9F4EE', lit))
    for i in range(-4, 14): line(c, [(-60 + i * w, -400), (-60 + i * w, hz)], 4, mix(mt('CFE6DE', lit), ink, .22))
    for j in range(-1, 12): line(c, [(-400, hz - j * w), (W + 400, hz - j * w)], 4, mix(mt('CFE6DE', lit), ink, .22))
    c.rectangle(-400, hz, W + 800, H); lgrad(c, 0, hz, 0, H, ((0, mt('6E7FA8', lit)), (1, mt('3E4A78', lit)))); c.fill(); line(c, [(-400, hz), (W + 400, hz)], 12, ink)
def duck34(c, x, y, r, lit=1.0, rot=0.0):
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(rot); path(c, ('M', -r * 1.0, -r * .3), ('C', -r * 1.1, r * .5, r * .9, r * .5, r * .9, -r * .2), ('C', r * .6, -r * .45, r * .2, -r * .3, -r * .1, -r * .4), ('C', -r * .5, -r * .3, -r * .8, -r * .3, -r * 1.0, -r * .3), 'Z'); fill_stroke(c, q('FFD23E'), r * .14, ink); c.new_path(); c.arc(r * .36, -r * .72, r * .50, 0, 7); fill_stroke(c, q('FFD23E'), r * .14, ink); path(c, ('M', r * .78, -r * .80), ('L', r * 1.22, -r * .66), ('L', r * .78, -r * .50), 'Z'); fill_stroke(c, q('FF8A3C'), r * .11, ink); c.new_path(); c.arc(r * .46, -r * .80, r * .08, 0, 7); fillc(c, ink); c.restore()
def tub34(c, x, y, s, t, lit, slosh=0.0, behind=None, inside=None, water=True):
    """A bathtub on four feet, full to the brim. x, y: the floor under its middle; s: its length. inside(c, wy): who sits in it, drawn before the front wall."""
    ink = mink(lit); q = lambda v: mt(v, lit); L, T, B = s * .5, y - s * .43, y - s * .07; tilt = .035 * slosh * math.sin(t * 7.3)
    for k in (-1, 1): path(c, ('M', x + k * L * .74, B - s * .03), ('C', x + k * L * .92, B + s * .01, x + k * L * .86, y, x + k * L * .72, y), ('L', x + k * L * .60, y), ('C', x + k * L * .66, B + s * .02, x + k * L * .60, B, x + k * L * .54, B - s * .02), 'Z'); fill_stroke(c, q('E0B65A'), s * .014, ink)
    oval(c, x, T, L, s * .052); fill_stroke(c, q('BFD0E8'), s * .016, ink)
    if water: c.save(); oval(c, x, T + s * .004, L * .95, s * .044); c.clip(); c.rectangle(x - L, T - s * .1, 2 * L, s * .3); lgrad(c, 0, T - s * .05, 0, T + s * .05, ((0, mt('5FA6D8', lit)), (1, mt('9CD4F2', lit)))); c.fill(); [line(c, [(x - L * .8 + i * L * .3 + 14 * math.sin(t * 5 + i), T - s * .012 + s * .012 * (i % 3)), (x - L * .62 + i * L * .3 + 14 * math.sin(t * 5 + i), T - s * .012 + s * .012 * (i % 3))], s * .007, (1, 1, 1), .65) for i in range(6)]; c.restore()
    if inside: inside(c, T)
    F_ = (('M', x - L, T), ('C', x - L * .97, y - s * .14, x - L * .82, B, x - L * .62, B), ('L', x + L * .62, B), ('C', x + L * .82, B, x + L * .97, y - s * .14, x + L, T), ('C', x + L * .8, T + s * .075, x - L * .8, T + s * .075, x - L, T), 'Z'); path(c, *F_); fill_stroke(c, q('F7F9FF'), s * .017, ink); c.save(); path(c, *F_); c.clip(); oval(c, x + L * .95, y - s * .16, L * .42, s * .3); fillc(c, q('C3CCE6'), .8); oval(c, x - L * .55, T + s * .14, L * .20, s * .05, -.1); fillc(c, (1, 1, 1), .8); c.restore()
    path(c, ('M', x - L, T), ('C', x - L * .8, T + s * .075, x + L * .8, T + s * .075, x + L, T)); c.set_source_rgb(*ink); c.set_line_width(s * .050); c.stroke(); path(c, ('M', x - L, T), ('C', x - L * .8, T + s * .075, x + L * .8, T + s * .075, x + L, T)); c.set_source_rgb(*q('FFFFFF')); c.set_line_width(s * .024); c.stroke()
    if slosh > .05:
        for i in range(8): u = (t * 1.7 + i * .37) % 1; k = 1 if i % 2 else -1; px, py = x + k * (L * (.9 + .25 * u)), T - s * .10 * slosh * math.sin(math.pi * u) * 2 + s * .34 * u * u; c.new_path(); c.arc(px, py, s * .012 * (1.2 - u * .5), 0, 7); fill_stroke(c, q('9CD4F2'), s * .006, ink)
    return T
def bath34(c, t, lit=.8, hz=1180, dust=0.0, sway=0.0):
    """A small room in the middle of the house, without a window."""
    tiles34(c, lit, hz); ink = mink(lit); q = lambda v: mt(v, lit)
    rrect_(c, 770, 470, 210, 270, 12, q('F4EEE2'), 11, ink); line(c, [(875, 476), (875, 734)], 7, ink); [(c.new_path(), c.arc(875 + k * 18, 610, 8, 0, 7), fillc(c, ink)) for k in (-1, 1)]
    c.save(); c.translate(130, 560); c.rotate(.05 * sway); line(c, [(-90, 0), (110, 0)], 20, ink); line(c, [(-90, 0), (110, 0)], 9, q('E0B65A')); rr(c, -62, -8, 136, 250, 10); fill_stroke(c, q('F2A65A'), 10, ink); line(c, [(-58, 190), (70, 190)], 14, q('FFF1DC')); c.restore()
    if dust > .02: R = random.Random(int(t * 3)); [(c.new_path(), c.arc(R.uniform(0, W), R.uniform(330, hz) + 300 * ((t * 2 + i * .13) % .5), R.uniform(3, 8), 0, 7), fillc(c, 'FFFFFF', .5 * dust)) for i in range(22)]
def plan34(c, x, y, s, k=1.0, lit=1.0, hot=0.0, way=0.0, t=0.0, good=0.0, him=True, W_=None):
    """The house without its roof, from above. The windows are the danger, the little room in the middle is the place. way: 0 to 1, how far the two of them have come."""
    c.save(); c.translate(x, y); c.scale(s * k, s * k); c.set_line_join(cairo.LINE_JOIN_ROUND); wl = lambda P: (line(c, P, 34, INK), line(c, P, 16, rgb('F4EEE2')))
    c.rectangle(-380, -440, 760, 800); fill_stroke(c, rgb('C99E72'), 10); [line(c, [(-376, -400 + 62 * i), (376, -400 + 62 * i)], 3, INK, .22) for i in range(13)]
    c.rectangle(-150, -250, 300, 270); fillc(c, mix(rgb('CFE6DE'), rgb('8DF59A'), .7 * good)); [line(c, [(-150, -250 + 45 * i), (150, -250 + 45 * i)], 3, INK, .16) for i in range(7)]; [line(c, [(-150 + 50 * i, -250), (-150 + 50 * i, 20)], 3, INK, .16) for i in range(7)]
    rr(c, -300, 120, 210, 96, 26); fill_stroke(c, rgb('7A8FD0'), 10); rr(c, -300, 150, 210, 66, 20); fill_stroke(c, rgb('94A6E0'), 8); rr(c, 210, -390, 130, 150, 14); fill_stroke(c, rgb('E8A9A0'), 10); rr(c, 222, -382, 106, 44, 12); fill_stroke(c, PAPER, 7); c.rectangle(-350, -410, 130, 74); fill_stroke(c, rgb('A9B2D0'), 9); [(c.new_path(), c.arc(-318 + 64 * i, -373, 18, 0, 7), fill_stroke(c, rgb('55597E'), 6)) for i in (0, 1)]
    rr(c, -112, -222, 224, 96, 44); fill_stroke(c, rgb('F7F9FF'), 10); rr(c, -94, -206, 188, 64, 30); fillc(c, '7CC0E8')
    wl([(-380, -440), (380, -440), (380, 360), (70, 360)]); wl([(-70, 360), (-380, 360), (-380, -440)]); wl([(-150, 20), (-150, -250), (150, -250), (150, 20), (62, 20)]); wl([(-150, 20), (-40, 20)])
    for P in ([(-270, 360), (-150, 360)], [(180, 360), (300, 360)], [(-380, -160), (-380, 20)], [(380, -160), (380, 20)], [(-90, -440), (90, -440)]):
        b = .5 + .5 * math.sin(t * 9); line(c, P, 40, INK); line(c, P, 20, mix(rgb('9CC8FF'), rgb('F0283C'), hot * (.6 + .4 * b)))
    PT = [(0, 520), (0, 300), (10, 120), (12, 40), (0, -40), (0, -150)]
    def at_(u): u = clamp(u) * (len(PT) - 1); i = min(len(PT) - 2, int(u)); f = u - i; return lerp(PT[i][0], PT[i + 1][0], f), lerp(PT[i][1], PT[i + 1][1], f)
    if way > .01: c.set_dash([22, 20]); n = 30; line(c, [at_(way * i / n) for i in range(n + 1)], 13, EMBER); c.set_dash([])
    if him and way > .01:
        hx, hy = at_(max(0, way * 1.16 - .30)); px, py = at_(min(1, way * 1.16)); wob = 8 * math.sin(t * 24)
        if way * 1.16 - .30 > -.1: c.new_path(); c.arc(hx + wob, hy, 46, 0, 7); fill_stroke(c, MOON, 9); [(c.new_path(), c.arc(hx + wob + a, hy + b, q, 0, 7), fillc(c, CRATER)) for a, b, q in ((-16, -12, 10), (14, 8, 12), (10, -20, 6))]; [(c.new_path(), c.arc(hx + wob + kk * 50, hy - 26 + 10 * math.sin(t * 20 + kk), 15, 0, 7), fill_stroke(c, EMBER, 7)) for kk in (-1, 1)]
        ptop34(c, px - wob, py, 190, 0, .5 + .5 * math.sin(t * 20), 1.0, t, 1)
    c.restore()

# ---------------- from inside her bill, from behind, four days ago, and a mountain ----------------
def inbill34(c, t, k=1.0, lit=.8):
    """What the inside of her bill looks like from the inside. Draw what is outside first. k: how far it is open."""
    q = lambda v: mt(v, lit); o = lerp(.30, 1.0, k); top, bot = lerp(900, 430, o), lerp(960, 1255, o); H_ = lambda: path(c, ('M', 40, 905), ('C', 180, top + 40, 380, top - 10, 540, top - 20), ('C', 700, top - 10, 900, top + 40, 1040, 905), ('C', 960, bot - 40, 760, bot + 40, 540, bot + 40), ('C', 320, bot + 40, 120, bot - 40, 40, 905), 'Z')
    c.push_group(); c.rectangle(-300, -300, W + 600, H + 600); lgrad(c, 0, 0, 0, H, ((0, q('7C6A86')), (.36, q('5A3A52')), (.52, q('8A3A48')), (.75, q('A84E50')), (1, q('5E2434')))); c.fill()
    for i in range(-4, 5): path(c, ('M', 540 + i * 34, top - 10), ('C', 540 + i * 80, top - 200, 540 + i * 120, 200, 540 + i * 150, -200)); c.set_source_rgba(*q('3A2A44'), .55); c.set_line_width(9); c.stroke()
    for i in range(-6, 7): path(c, ('M', 540 + i * 70, bot + 30 - abs(i) * 14), ('C', 540 + i * 96, bot + 190, 540 + i * 110, 1650, 540 + i * 100, 2100)); c.set_source_rgba(*q('D9776E'), .45); c.set_line_width(12); c.stroke()
    [oval(c, 540 + dx, bot + dy, a, b, r_) or fillc(c, (1, 1, 1), .20) for dx, dy, a, b, r_ in ((-300, 250, 110, 22, .3), (250, 330, 140, 24, -.2), (-60, 470, 180, 26, 0))]
    H_(); c.set_operator(cairo.OPERATOR_CLEAR); c.fill(); c.set_operator(cairo.OPERATOR_OVER); g = c.pop_group(); c.set_source(g); c.paint(); H_(); c.set_source_rgb(*mink(lit)); c.set_line_width(26); c.stroke(); H_(); c.set_source_rgb(*q('C47E62')); c.set_line_width(9); c.stroke(); return bot
def bones34(c, x, y, s, rot, lit=.8):
    """Lunch."""
    c.save(); c.translate(x, y); c.rotate(rot)
    for w, col in ((s * .11, mink(lit)), (s * .055, mt('FFF6E9', lit))): line(c, [(-s * .45, 0), (s * .35, 0)], w, col); [line(c, [(-s * .3 + s * .15 * i, -s * .17 + .02 * s * i), (-s * .3 + s * .15 * i, s * .17 - .02 * s * i)], w, col) for i in range(4)]; line(c, [(s * .35, 0), (s * .55, -s * .18)], w, col); line(c, [(s * .35, 0), (s * .55, s * .18)], w, col)
    c.new_path(); c.arc(-s * .52, 0, s * .16, 0, 7); fill_stroke(c, mt('FFF6E9', lit), s * .035, mink(lit)); c.new_path(); c.arc(-s * .55, -s * .03, s * .035, 0, 7); fillc(c, mink(lit)); c.restore()
def pback34(c, x, y, r, t=0.0, flap=0.0, lit=.9, roll=0.0, tuft=1.0, turn=0.0):
    """She flies away from us."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(roll); [pwing34(c, k * r * .8, r * 1.0, r * 4.3, k, flap, lit, t, True) for k in (-1, 1)]; c.set_line_join(cairo.LINE_JOIN_ROUND)
    path(c, ('M', 0, -r * 1.7), ('C', r * .34, -r * 1.2, r * .30, r * .2, r * .5, r * .6), ('L', -r * .5, r * .6), ('C', -r * .30, r * .2, -r * .34, -r * 1.2, 0, -r * 1.7), 'Z'); fill_stroke(c, q(PNK), r * .09, ink); c.save(); c.translate(turn * r * .3, -r * 1.85); tuft34(c, 0, -r * .5, r * .8, tuft, t, lit); (path(c, ('M', r * .3 * turn, -r * .1), ('L', turn * r * 1.9, r * .12), ('L', turn * r * 1.85, r * .24), ('L', r * .3 * turn, r * .34), 'Z'), fill_stroke(c, q(PBL), r * .08, ink)) if abs(turn) > .2 else None; oval(c, 0, 0, r * .62, r * .60); fill_stroke(c, q(PW), r * .09, ink); oval(c, 0, -r * .22, r * .5, r * .32); fillc(c, q(PCR), .8); c.restore()
    path(c, ('M', 0, r * .2), ('C', r * 1.2, r * .3, r * 1.35, r * 1.4, r * .8, r * 2.2), ('L', r * .95, r * 2.95), ('L', 0, r * 2.75), ('L', -r * .95, r * 2.95), ('L', -r * .8, r * 2.2), ('C', -r * 1.35, r * 1.4, -r * 1.2, r * .3, 0, r * .2), 'Z'); fill_stroke(c, q(PBD), r * .10, ink); [line(c, [(k * r * .30, r * 2.0), (k * r * .42, r * 2.75)], r * .07, ink, .6) for k in (-1, 0, 1)]; [line(c, [(r * (-.6 + .3 * i), r * (.95 + .2 * (i % 2))), (r * (-.56 + .28 * i), r * (1.3 + .2 * (i % 2)))], r * .07, q(PBDD), .8) for i in range(5)]; c.restore()
def sunny34(c, t, u, close=0.0):
    """Four days ago: a post in a warm sea, and a very good day. close: 0 to 1, the wall closes around it like a door."""
    vgrad(c, [(0, '3F9BE8'), (.55, '9ADBF4'), (.62, 'E9F9F2')], 0, 1100); sun_(c, 820, 470, 78, t, 1 - .5 * close); c.rectangle(-300, 1010, W + 600, H); lgrad(c, 0, 1010, 0, H, ((0, '6FE0D4'), (.3, '2BB5C4'), (1, '1B6FA8'))); c.fill(); R = random.Random(3)
    for i in range(40): v = R.random(); x, y = (R.uniform(-200, 1280) + 30 * math.sin(t * 1.3 + i)), 1026 + 800 * v ** 1.6; line(c, [(x, y), (x + 40 + 90 * v, y)], 4 + 7 * v, (1, 1, 1), .5)
    [(oval(c, x + 12 * t, y, a, b), fillc(c, (1, 1, 1), .9)) for x, y, a, b in ((180, 520, 90, 34), (240, 490, 60, 40), (120, 505, 50, 26))]
    ink = INK; rr(c, 452, 1130, 116, 520, 16); fill_stroke(c, rgb('A9744E'), 14, ink); [line(c, [(480 + 28 * i, 1170), (478 + 28 * i, 1560)], 6, ink, .35) for i in range(3)]; oval(c, 510, 1132, 58, 17); fill_stroke(c, rgb('D9A87A'), 12, ink); oval(c, 510, 1652, 120, 20); fillc(c, (1, 1, 1), .7); pel34(c, 500, 1140, 660, 1, t, 1.0, bill=.55 + .05 * math.sin(t * 5), lid=.25 if close < .3 else 0, look=(0, 0) if close < .3 else (.8, -.6), tuft=.0, legs=True)
    if close > .01:
        k = out_cubic(close); R = random.Random(6); c.rectangle(-300, -300, W + 600, H + 600); fillc(c, (.10, .12, .30), .50 * k)
        for sd in (-1, 1):
            for i in range(44): x = 540 + sd * (lerp(900, 330, k) + R.uniform(0, 420)); y = R.uniform(-60, 1250); q = R.uniform(80, 170); lump34(c, x, y, q, mix(rgb('E6E9FF'), rgb('8F99DE'), .5 * k), mix(rgb('A9B0E4'), rgb('4A549E'), .6 * k))
def everest34(c, x, y, h, t, lit=.85):
    """The highest mountain there is, with somebody on it who was proud until now."""
    ink = mink(lit); q = lambda v: mt(v, lit); P = [(-.86, 0), (-.58, -.30), (-.46, -.27), (-.26, -.62), (-.16, -.60), (0, -1), (.12, -.78), (.22, -.80), (.40, -.42), (.52, -.46), (.90, 0)]; pt = [(x + a * h, y + b * h) for a, b in P]; poly(c, pt); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, q('6A78A8'), h * .020, ink); c.save(); poly(c, pt); c.clip()
    poly(c, [(x, y - h), (x + h, y - h), (x + h, y), (x + h * .16, y), (x + h * .04, y - h * .5)]); fillc(c, q('46548A')); S_ = [(-.40, -.40), (-.30, -.34), (-.22, -.44), (-.12, -.30), (-.04, -.48), (.06, -.40), (.13, -.56), (.22, -.48), (.30, -.60), (.5, -.52), (.5, -1.1), (-.5, -1.1)]; poly(c, [(x + a * h, y + b * h) for a, b in S_]); fillc(c, q('F4F7FF')); poly(c, [(x, y - h), (x + h * .5, y - h), (x + h * .5, y - h * .52), (x + h * .30, y - h * .60), (x + h * .22, y - h * .48), (x + h * .13, y - h * .56), (x + h * .06, y - h * .44)]); fillc(c, q('BFCBEC')); c.restore(); poly(c, pt); c.set_source_rgb(*ink); c.set_line_width(h * .020); c.stroke()
    fx, fy = x + h * .012, y - h * 1.0; s = h * .15; folk26(c, fx - s * .30, fy + s * .16, s, 4, shirt='E8475F', lit=1.0, hands=((-.2, -.1), (.2, -.30)), look=(.6, -1), mood='shock'); line(c, [(fx + s * .12, fy + s * .22), (fx + s * .12, fy - s * 1.0)], s * .06, ink); a = .10 * math.sin(t * 6); poly(c, [(fx + s * .14, fy - s * 1.0), (fx + s * .74, fy - s * (.86 + a)), (fx + s * .14, fy - s * .62)]); fill_stroke(c, rgb('F0283C'), s * .05, ink)
def above34(c, t, e, pel=None):
    """House and yard from straight above. e: 0 to 1, how much of it is already in the calm; it comes from below."""
    c.rectangle(-300, -300, W + 600, H + 600); fillc(c, '2C4470'); R = random.Random(11); [oval(c, R.uniform(-60, 1140), R.uniform(-60, 1980), R.uniform(50, 160), R.uniform(40, 110), R.uniform(0, 3)) or fillc(c, R.choice(('335083', '263C64', '3A5A86')), .8) for _ in range(60)]
    P_ = [(540, 1240), (536, 1500), (600, 1700), (560, 2100)]; line(c, P_, 116, rgb('1B2A50')); line(c, P_, 98, rgb('7A84A8')); [(oval(c, x, y, a, a * .6), fillc(c, 'A9B6F6', .65), oval(c, x - a * .2, y - a * .1, a * .5, a * .2), fillc(c, (1, 1, 1), .3)) for x, y, a in ((190, 1420, 84), (900, 1300, 100), (300, 420, 90), (880, 1660, 70))]
    ink = INK; c.save(); c.translate(540, 960); c.rotate(-.05); c.rectangle(-268, -244, 560, 540); fillc(c, (0, 0, .05), .35); c.rectangle(-290, -270, 560, 440); fill_stroke(c, rgb('56649C'), 14, ink); c.rectangle(-290, -50, 560, 220); fillc(c, '46538A'); [line(c, [(-290 + 56 * i, -270), (-290 + 56 * i, 170)], 5, ink, .45) for i in range(1, 10)]; line(c, [(-290, -50), (270, -50)], 14, ink); c.rectangle(-300, 170, 580, 86); fill_stroke(c, rgb('3E4A7C'), 13, ink); [line(c, [(-300 + 58 * i, 170), (-300 + 58 * i, 256)], 5, ink, .45) for i in range(1, 10)]; [rrect_(c, -90 + 6 * i, 256 + 20 * i, 160 - 12 * i, 22, 3, rgb('8E8CA6'), 8, ink) for i in range(2)]; rrect_(c, 130, -210, 66, 66, 6, rgb('8A5A5A'), 11, ink); c.rectangle(146, -194, 34, 34); fillc(c, ink); c.restore()
    storm = lambda y: clamp((lerp(2150, -260, e) - y) / 200)
    T_ = [(70, 640), (180, 900), (60, 1160), (150, 230), (420, 190), (700, 260), (960, 330), (1010, 640), (930, 960), (1040, 1130), (90, 1640), (260, 1800), (820, 1840), (1010, 1500), (330, 560), (780, 520)]
    for i, (x, y) in enumerate(T_):
        w = storm(y); dx = -26 * w + 16 * w * math.sin(t * 19 + i); q = 86 + 18 * (i % 3); oval(c, x + 26, y + 30, q, q * .9); fillc(c, (0, 0, .05), .35)
        for j in range(3): n = 9; c.new_path(); [c.line_to(x + dx * (j + 1) * .5 + q * (1 - .28 * j) * (1.0 if k % 2 == 0 else .68) * math.cos(k * math.pi / n + i), y + q * (1 - .28 * j) * (1.0 if k % 2 == 0 else .68) * math.sin(k * math.pi / n + i)) for k in range(2 * n)]; c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb(('1E3A4E', '28505C', '35656A')[j]), 9 if j == 0 else 0.1, ink)
    ye = lerp(2150, -260, e)
    if ye > -200:      # the storm that is just leaving
        c.save(); c.new_path(); c.rectangle(-300, -400, W + 600, ye + 400); c.clip(); c.rectangle(-300, -400, W + 600, ye + 400); fillc(c, (.05, .07, .20), .66); R = random.Random(int(t * 30)); [line(c, [(x, y), (x - 190, y + 46)], R.uniform(3, 7), rgb('C6D2FF'), R.uniform(.2, .55)) for x, y in [(R.uniform(-100, W + 300), R.uniform(-200, max(0, ye))) for _ in range(120)]]; c.restore(); R = random.Random(5)
        for i in range(34): x = (-120 + 40 * i - t * 90) % 1440 - 180; lump34(c, x, ye - 30 + 26 * math.sin(i * 2.1) - 40 * math.sin((x + 180) / 1440 * math.pi), R.uniform(54, 92), rgb('8F9BE4'), rgb('4C57A8'))
        for i in range(30): x = (-120 + 46 * i - t * 130) % 1440 - 180; lump34(c, x, ye - 130 + 30 * math.sin(i * 1.7), R.uniform(70, 110), rgb('6B77C8'), rgb('353E86'))
    if pel: px, py, s = pel; c.save(); c.translate(px + 60, py + 90); c.scale(1, 1); c.push_group(); ptop34(c, 0, 0, s, 0, .3, 1, t); g = c.pop_group(); c.set_source_rgba(0, 0, .05, .30); c.mask(g); c.restore(); ptop34(c, px, py, s, .03 * math.sin(t * 2), .4 * math.sin(t * 9), 1.0, t)
def wide34(c, t, k, hz=1090, z=1.0):
    """After four days: a sky that goes all the way down. k: how far the sun is up."""
    vgrad(c, [(0, '4F7FD6'), (.34, '9FB2E8'), (.62, 'F7C6B4'), (.84, 'FFDC9C'), (1, 'FFF2C8')], 0, hz); y = lerp(hz + 40, hz - 120, k); [(oval(c, x, yy, a, b), fillc(c, 'FFF4EA', .55)) for x, yy, a, b in ((160, 520, 330, 13), (840, 610, 380, 12), (400, 760, 460, 11), (980, 850, 360, 9), (60, 915, 300, 8))]; c.save(); c.rectangle(-300, -300, W + 600, hz + 300); c.clip(); rays(c, 540, y, t, .06); sun_(c, 540, y, 74, t); c.restore()
    c.rectangle(-300, hz, W + 600, H); lgrad(c, 0, hz, 0, H, ((0, 'F2CF92'), (.10, 'C9BE7E'), (.40, '7FA06C'), (1, '3F6E5E'))); c.fill(); R = random.Random(21)
    for j, (a, b) in enumerate(((0, 22), (22, 56), (56, 112), (112, 210), (210, 380), (380, 860))):
        X = -300 - R.uniform(0, 200)
        while X < W + 300: w_ = R.uniform(150, 420) * (1 + j * .5); poly(c, [(540 + (X - 540) * (1 + a / 500), hz + a), (540 + (X + w_ - 540) * (1 + a / 500), hz + a), (540 + (X + w_ - 540) * (1 + b / 500), hz + b), (540 + (X - 540) * (1 + b / 500), hz + b)]); fillc(c, R.choice(('FFE3A8', 'A9B86E', '8FAE72', 'D9C27E', '6E9A6C')), .30); X += w_
    [(oval(c, x, hz + yy, a, a * .14), fillc(c, 'FFF0C8', .85)) for x, yy, a in ((540, 26, 210), (540, 70, 150), (540, 132, 190), (250, 250, 170), (860, 330, 210), (420, 470, 240))]; [lpine34(c, x, hz + 14 + q * .1, q, -.06, TD34['dawn']['pine'], i, i in (2, 7)) for i, (x, q) in enumerate(((40, 120), (96, 170), (150, 130), (220, 110), (850, 120), (910, 160), (978, 190), (1040, 130)))]
def sketch34(c, x, y, s, k, rot=0.0):
    """The deputy's notebook. k: how much of it is drawn."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); rr(c, -300, -400, 600, 800, 24); c.save(); c.translate(14, 18); c.restore(); fill_stroke(c, rgb('FFF6DC'), 13); [line(c, [(-270, -230 + 62 * i), (270, -230 + 62 * i)], 3, rgb('9CC8FF'), .8) for i in range(10)]; [(c.new_path(), c.arc(-240 + 60 * i, -392, 13, 0, 7), fill_stroke(c, rgb('55597E'), 6)) for i in range(9)]; text(c, 'SUSPECT', 0, -280, 92, rgb('D8242F'))
    P = [[(-30, -60), (-70, -90), (-70, -140), (-30, -170), (20, -150), (30, -100), (-6, -62)], [(26, -128), (120, -90), (214, -28), (222, -4), (206, -12), (110, -62), (24, -96)], [(24, -92), (60, -20), (130, 16), (206, -12)], [(-62, -96), (-86, -30), (-60, 20), (-80, 60)], [(-8, -66), (-26, -20), (0, 30), (-16, 70)], [(-80, 60), (-160, 80), (-230, 140), (-160, 170), (-60, 176), (0, 130), (-16, 70)], [(-150, 100), (-90, 110), (-40, 100)], [(-90, 176), (-92, 240), (-60, 246)], [(-40, 172), (-38, 240), (-6, 246)], [(-26, -118), (-10, -118)], [(-34, -134), (0, -134)]]
    n = sum(len(p) for p in P) * clamp(k); u = 0
    for p in P: m = int(min(len(p), n - u)); u += len(p); (line(c, p[:m], 11, rgb('3A3F70')) if m > 1 else None)
    if k > .9: text(c, '4 FT TALL. NO COMMENT.', 0, 334, 46, rgb('3A3F70'))
    c.restore()
