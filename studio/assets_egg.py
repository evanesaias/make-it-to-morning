"""Set pieces for Night 22: a dark basement (stairs, furnace, boxes, a light switch close up and cut open), a giant spotted egg that can crack, lose its lid and stand empty, the lid as a seat, a green fuzzy hill that breathes, steams, grows and has two eyes,
the bump it makes under the snow, a snowy street that runs to his house (night, late, dawn), the house from the front and cut open from basement to door, a gas pipe with a bottle of rotten egg smell, Pam from the gas company with a clothespin on her nose, her machine with a nose, her van."""
from assets import *
from assets_moose import path, flip_x, rrect_, mt, mink
from assets_ice import lgrad, soft, sun_, rays
from assets_ski import cross_, tick_, shake
from assets_sea import pill

SHELL22, SHELLD22, SPOTA22, SPOTB22 = 'FFF1D4', 'DDB98C', '4B9C93', 'C97B48'
FUZZ22, FUZZD22, FUZZL22, SNOUT22 = '63B457', '2F7A47', 'A6DE6E', '86CC64'
STINK22 = (.68, .88, .30)
def sm22(t, sp, ph=0.0): return math.sin(t * sp + ph)

# ---------------- the egg ----------------
VZ22 = .70                                        # where the lid comes off (part of the height)
ZZ22 = [(-1, .015), (-.82, -.045), (-.64, .050), (-.44, -.032), (-.25, .056), (-.06, -.050), (.13, .044), (.33, -.040), (.52, .054), (.70, -.042), (.86, .034), (1, -.010)]
SP22 = [(-.20, .20, .060, 0), (.12, .14, .040, 1), (-.05, .36, .075, 1), (.24, .33, .052, 0), (-.28, .47, .046, 1), (.10, .52, .058, 0), (-.13, .60, .034, 0), (.27, .58, .036, 1), (-.20, .78, .044, 0), (.08, .80, .052, 1), (-.03, .92, .030, 0), (.20, .72, .030, 0), (-.33, .30, .028, 0), (.34, .46, .024, 0)]
def eggw22(v): a = (v - .42) / (.42 if v < .42 else .58); return .39 * math.sqrt(max(0, 1 - a * a))
WZ22 = eggw22(VZ22)
def _zz(sag=.0): return [(u * WZ22, -VZ22 - dv + sag * (1 - u * u)) for u, dv in ZZ22]
def _side(a0, a1, n=30):  # the right side of the shell from angle a0 to a1; 0 is the foot, pi the tip
    return [(.39 * math.sin(a), -(.42 - (.42 if a < math.pi / 2 else .58) * math.cos(a))) for a in [lerp(a0, a1, i / n) for i in range(n + 1)]]
AZ22 = math.pi - math.acos((VZ22 - .42) / .58)      # the angle where the lid comes off
def _low():  # the bottom part, rim included
    P = _side(0, AZ22); return [(-x, y) for x, y in P[::-1]] + P[1:] + _zz()[::-1]
def _top():
    P = _side(AZ22, math.pi, 22); return _zz() + P + [(-x, y) for x, y in P[::-1]]
def _whole(): P = _side(0, math.pi, 50); return P + [(-x, y) for x, y in P[::-1]]
def _shell(c, P, lit, lw=.016, spots=True, glow_=0.0):
    ink = mink(lit); poly(c, P); c.set_line_join(cairo.LINE_JOIN_ROUND); g = cairo.RadialGradient(-.13, -.66, .05, 0, -.45, .62)
    dk = 1 - clamp((lit - .14) / .22)      # in the dark: a shape without colour or spots
    for q, col in ((0, mix(rgb(SHELL22), (1, 1, 1), .6)), (.45, rgb(SHELL22)), (1, rgb(SHELLD22))): g.add_color_stop_rgb(q, *mix(mt(col, lit), rgb('1C2150'), dk))
    c.set_source(g); c.fill(); c.save(); poly(c, P); c.clip()
    if spots:
        for i, (x, v, r, k) in enumerate(SP22): oval(c, x, -v, r * (1.0 - .5 * abs(x)), r * .86, .5 * i); fillc(c, mt(SPOTA22 if k == 0 else SPOTB22, lit), .92 * (1 - .93 * dk)); oval(c, x - r * .2, -v - r * .2, r * .3, r * .22); fillc(c, (1, 1, 1), .22 * lit * (1 - dk))
    c.restore(); poly(c, P); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
def egg22(c, x, y, s, t=0.0, lit=1.0, crack=0.0, lid=None, rim=0.0, shadow=True, light_in=0.0, edge=0.0):
    """Giant egg. x, y: the ground under it; s: its height. crack: how far the zigzag line has run round (0 none, 1 all the way). lid: None = still on, (dx, dy, turn) = lifted, 'off' = gone. rim: 0 seen from the front, 1 from well above. edge: moonlight on one side of it, when the rest is dark."""
    if shadow: soft(c, x, y - s * .01, s * .46, s * .075, (0, 0, .02), .55)
    c.save(); c.translate(x, y); c.scale(s, s); ink = mink(lit)
    if lid is None:
        _shell(c, _whole(), lit); P = _zz(); n = max(0, int(round(crack * (len(P) - 1))))
        if crack > .01: P = P[:n + 1] if n else P[:2]; line(c, P, .017, ink); [line(c, [P[i], (P[i][0] + .03 * (-1) ** i, P[i][1] + (.05 if i % 2 else -.05))], .010, ink, .8) for i in range(1, len(P) - 1, 2)]
    else:
        ry = lerp(.030, .17, rim); c.new_path(); c.save(); c.translate(0, -VZ22); c.scale(WZ22, ry); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); fillc(c, mt(mix(rgb('3A2A3E'), rgb('FFD9A0'), .55 * light_in), lit))      # the hole, then the far side of the rim
        B = [(-1.0 * WZ22, -VZ22)] + [(u * WZ22, -VZ22 - ry * math.sqrt(max(0, 1 - u * u)) - dv * .9) for u, dv in [(-q[0], q[1]) for q in ZZ22[::-1]]] + [(WZ22, -VZ22)]; poly(c, B + [(u * WZ22, -VZ22 - ry * .55 * math.sqrt(max(0, 1 - u * u))) for u in [1 - i / 10 for i in range(21)]]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mt(mix(rgb(SHELLD22), rgb('8A5E50'), .35), lit), .014, ink)
        if rim > .3: c.save(); c.translate(0, -VZ22 + ry * .20); c.scale(WZ22 * .74, ry * .62); g = cairo.RadialGradient(0, .3, 0, 0, 0, 1); g.add_color_stop_rgba(0, *mt('120C1C', lit), 1); g.add_color_stop_rgba(1, *mt('120C1C', lit), 0); c.set_source(g); c.arc(0, 0, 1, 0, 2 * math.pi); c.fill(); c.restore()
        _shell(c, _low(), lit)
        if lid != 'off': dx, dy, an = lid; c.save(); c.translate(dx + WZ22, dy - VZ22); c.rotate(an); c.translate(-WZ22, VZ22); _shell(c, _top(), lit); c.restore()
    if edge > .01:
        c.save(); poly(c, _whole() if lid is None else _low()); c.clip(); P = [(x_ + .012, y_) for x_, y_ in _side(.5, 2.6, 30)]; P = [(-x_, y_) for x_, y_ in P]
        for w_, a in ((.10, .10), (.05, .16), (.018, .45)): line(c, P, w_, rgb('AEB6FF'), a * edge)
        c.restore()
    c.restore()
def shellcap22(c, x, y, w, lit=1.0, rot=0.0, snowy=0.0):
    """The lid of the egg, dome up, like a round stool. x, y: middle of the zigzag rim; w: how wide it is there."""
    s = w / (2 * WZ22); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.translate(0, VZ22); _shell(c, _top(), lit, .020)
    if snowy > .02: path(c, ('M', -.17, -.925), ('C', -.12, -1.04 - .02 * snowy, .12, -1.04 - .02 * snowy, .17, -.925), ('C', .13, -.90, .10, -.93, .06, -.905), ('C', .02, -.88, -.03, -.93, -.07, -.90), ('C', -.11, -.88, -.14, -.92, -.17, -.925), 'Z'); fill_stroke(c, mt('F4F7FF', max(.55, lit)), .014, mink(lit))
    c.restore()
def captop22(w): return w / (2 * WZ22) * (1 - VZ22)           # how high the top of the lid is above its rim

# ---------------- the hill ----------------
def dome22(x, y, w, h, n=60, p=.80):
    return [(x - w / 2 * math.copysign(abs(math.cos(a)) ** p, math.cos(a)), y - h * math.sin(a) ** p) for a in [math.pi * i / n for i in range(n + 1)]]
def steam22(c, x, y, s, t, a=1.0, seed=1, n=6, way=0.0):
    """Warm breath: it comes in puffs, in step with the hill."""
    per = 2.6
    for i in range(n):
        u = ((t / per) % 1) * 1.35 - i * .055
        if 0 < u < 1: r = s * (.22 + .62 * u); soft(c, x + way * s * 1.6 * u + s * .16 * math.sin(i * 2.1 + t * 1.3) * u, y - s * 1.9 * u - s * .05, r, r * .9, (.96, .98, 1), a * .80 * (1 - u) ** 1.1 * min(1, u * 9))
_tuft22 = [(R_.uniform(-.94, .94), R_.uniform(.05, .93), R_.uniform(.6, 1.25), R_.random()) for R_ in [random.Random(22)] for _ in range(150)]
def hill22(c, x, y, w, h, t=0.0, lit=1.0, eye=0.0, look=(0, 0), lids=0.0, snowy=.6, steam=1.0, cap=230, him=None, hint=.55, sunline=None, smile=0.0, breathe=1.0, ground='B7C3F2', face=0.0):
    """A little green hill. x, y: the ground in the middle; w, h: its size. It breathes, and two warm vents steam at its foot. cap: width of the seat on top (it does not grow); him(c, x, y) sits on it. eye: 0 shut (they look like creases in the grass), 1 open. face: 0 = just two holes in the grass, 1 = the whole snout. sunline: 0..1, how far the sun has come down from the top."""
    b = 1 + .016 * sm22(t, 2 * math.pi / 2.6, -1.2) * breathe; h *= b; ink = mink(lit); lw = max(9, min(17, w * .020)); P = dome22(x, y, w, h); tu = 11 + .016 * w; Q = []
    if not ground: soft(c, x, y + 6, w * .60, h * .13 + 14, (.02, .02, .10), .42)
    for i, (px, py) in enumerate(P):
        a = math.pi * i / 60; nx, ny = -math.cos(a), -math.sin(a); k = tu * (.35 if i % 2 else 1.0) * (.75 + .25 * math.sin(i * 2.7)); Q.append((px + nx * k * .8 + 3 * sm22(t, 1.7, i) * (1 - i % 2), py + ny * k))
    poly(c, Q); c.set_line_join(cairo.LINE_JOIN_ROUND); lgrad(c, 0, y - h, 0, y, ((0, mt(FUZZL22, lit), 1), (.34, mt(FUZZ22, lit), 1), (1, mt(FUZZD22, lit), 1))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    c.save(); poly(c, Q); c.clip()
    soft(c, x - w * .20, y - h * .84, w * .34, h * .26, mt((1, 1, .8), lit), .20)
    for u, v, z, q in _tuft22:
        ww = math.sqrt(max(0, 1 - v ** 2.4)); px, py = x + u * ww * w / 2, y - v * h; k = (9 + .013 * w) * z; line(c, [(px - k * .55, py - k * .72), (px, py), (px + k * .16, py - k)], 4.2 + .0035 * w, mt(FUZZD22 if q < .62 else FUZZL22, lit), .60 if q < .62 else .75)
    if sunline is not None:
        yy = y - h + (h * 1.06) * sunline; g = cairo.LinearGradient(0, yy - 60, 0, yy + 50); g.add_color_stop_rgba(0, 1, .86, .48, .46); g.add_color_stop_rgba(1, 1, .70, .40, 0); c.set_source(g); c.rectangle(x - w, y - h * 1.2, 2 * w, h * 1.4); c.fill()
    # the snout, with two warm holes
    sx, sy = x, y - h * .165
    if face > .02:
        oval(c, sx, sy, w * .245, h * .165); lgrad(c, 0, sy - h * .16, 0, sy + h * .16, ((0, mt(mix(rgb(SNOUT22), rgb(FUZZL22), .4), lit), face), (1, mt(FUZZ22, lit), face))); c.fill()
        path(c, ('M', sx - w * .245, sy + h * .01), ('C', sx - w * .22, sy - h * .21, sx + w * .22, sy - h * .21, sx + w * .245, sy + h * .01)); c.set_source_rgba(*mt(FUZZD22, lit), .8 * face); c.set_line_width(lw * .62); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    else: [soft(c, sx + k * w * .080, sy - h * .03, w * .075, h * .075, mt(FUZZD22, lit * .6), .75) for k in (-1, 1)]
    for k in (-1, 1): oval(c, sx + k * w * .080, sy - h * .035, w * .030, h * .036, k * .3); fillc(c, mt('16301F', lit)); oval(c, sx + k * w * .080, sy - h * .020, w * .022, h * .018, k * .3); fillc(c, mt('F08A6A', lit), .55)
    if smile > .02: path(c, ('M', sx - w * .13, sy + h * .07), ('C', sx - w * .06, sy + h * (.07 + .06 * smile), sx + w * .06, sy + h * (.07 + .06 * smile), sx + w * .13, sy + h * .07)); c.set_source_rgba(*ink, smile); c.set_line_width(lw * .8); c.stroke()
    # the eyes: creases first, eyes later
    for k in (-1, 1):
        ex, ey, r = x + k * w * .235, y - h * .515, min(w * .118, h * .15)
        if eye < .97:
            path(c, ('M', ex - r * 1.05, ey - r * .02), ('C', ex - r * .5, ey + r * .55, ex + r * .5, ey + r * .55, ex + r * 1.05, ey - r * .02)); c.set_source_rgba(*mt(mix(rgb(FUZZD22), INK, .45), lit), hint * (1 - eye)); c.set_line_width(lw * .75); c.stroke()
            [line(c, [(ex + q * r, ey + r * (.34 - .20 * abs(q))), (ex + q * r * 1.25, ey + r * (.66 - .25 * abs(q)))], lw * .55, mt(mix(rgb(FUZZD22), INK, .45), lit), hint * (1 - eye)) for q in (-.7, 0, .7)]
        if eye > .02:
            o = clamp(eye); c.save(); c.translate(ex, ey); c.scale(1, max(.04, o)); c.new_path(); c.arc(0, 0, r, 0, 2 * math.pi); fill_stroke(c, mt('FFF6DC', max(lit, .92)), lw * 1.05, ink); c.save(); c.new_path(); c.arc(0, 0, r * .95, 0, 2 * math.pi); c.clip()
            ix, iy = look[0] * r * .26, look[1] * r * .26; c.new_path(); c.arc(ix, iy, r * .74, 0, 2 * math.pi); g = cairo.RadialGradient(ix, iy + r * .2, r * .1, ix, iy, r * .74); g.add_color_stop_rgb(0, *rgb('FFE14D')); g.add_color_stop_rgb(1, *rgb('E8862E')); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(lw * .5); c.stroke(); c.new_path(); c.arc(ix, iy, r * .50, 0, 2 * math.pi); fillc(c, INK)
            for dx, dy, q in ((-.20, -.24, .17), (.20, .18, .09)): c.new_path(); c.arc(ix + dx * r, iy + dy * r, r * q, 0, 2 * math.pi); fillc(c, (1, 1, 1))
            if lids > .02: c.rectangle(-r * 1.2, -r * 1.2, r * 2.4, r * 1.2 * lids); fillc(c, mt(FUZZ22, lit)); line(c, [(-r, -r + r * 1.0 * lids + r * .2 * lids), (r, -r + r * 1.0 * lids + r * .2 * lids)], lw * .9, ink)
            c.restore(); c.restore()
    # snow that has not melted yet
    if snowy > .02:
        R = random.Random(5); sn = mt('F3F6FF', max(.62, lit))
        for u, v, z in ((-.62, .74, 1.0), (.50, .82, 1.15), (-.20, .955, .9), (.78, .52, .8), (-.86, .40, .8)):
            ww = math.sqrt(max(0, 1 - v ** 2.4)); px, py = x + u * ww * w / 2, y - v * h; a = w * .085 * z * snowy; path(c, ('M', px - a, py), ('C', px - a * .8, py - a * .62, px + a * .7, py - a * .70, px + a, py), ('C', px + a * .7, py + a * .30, px + a * .3, py + a * .05, px, py + a * .22), ('C', px - a * .4, py + a * .40, px - a * .7, py + a * .1, px - a, py), 'Z'); fillc(c, sn, .95)
    c.restore()
    cy = y - h - tu * .2; cy += captop22(cap) * .10
    if cap: shellcap22(c, x, cy, cap, max(lit, .30), snowy=0)
    if him: him(c, x, cy - captop22(cap) * .93)
    if ground:       # the edge of the snow, melted away a little round it
        gg = rgb(ground) if isinstance(ground, str) else ground; path(c, ('M', x - w * .72, y + 46), ('C', x - w * .64, y + 6, x - w * .56, y - h * .07 - 16, x - w * .45, y - h * .03 - 12), ('C', x - w * .34, y - 2, x - w * .24, y - 26, x - w * .12, y - 14), ('C', x + w * .01, y, x + w * .13, y - 28, x + w * .25, y - 16), ('C', x + w * .35, y - 2, x + w * .44, y - h * .07 - 14, x + w * .54, y - h * .03 - 8), ('C', x + w * .62, y - 2, x + w * .68, y + 20, x + w * .74, y + 46), 'Z'); lgrad(c, 0, y + 12, 0, y + 46, ((0, gg, 1), (1, gg, 0))); c.fill()
    if steam > .02: [steam22(c, x + k * w * .080, y - h * .22, (70 + w * .10), t, steam, k, way=k * .22) for k in (-1, 1)]
    return cy - captop22(cap)
def mole22(c, x, y, s, t=0.0, lit=.8, col='C9D2FA', trail=None):
    """Something moves along under the snow, and it wears a lid. x, y: ground; s: width of the bump. trail: points (x, y, width) it has come along."""
    q = mt(col, lit)
    if trail:
        for k, a in ((0, 1.0), (1, .55)):
            L_, R2 = [], []
            for i, (px, py, w_) in enumerate(trail): L_.append((px - w_ * (.5 - .22 * k), py - (0 if not k else w_ * .10))); R2.append((px + w_ * (.5 - .22 * k), py - (0 if not k else w_ * .10)))
            poly(c, L_ + R2[::-1]); fillc(c, mix(q, rgb('5E67B4'), .55) if k == 0 else mix(q, (1, 1, 1), .35), a * .75)
    b = 1 + .06 * sm22(t, 15); P = dome22(x, y, s, s * .52 * b, 24, .9); soft(c, x, y + 4, s * .62, s * .10, (.05, .05, .20), .40); poly(c, P); lgrad(c, 0, y - s * .5, 0, y, ((0, mix(q, (1, 1, 1), .55), 1), (1, q, 1))); c.fill(); poly(c, P[2:-2], False); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(*mink(lit), .9); c.set_line_width(max(4, s * .035)); c.stroke()
    for i in range(5): u = ((t * 2.3 + i / 5) % 1); a = -.4 - i * .5; puff(c, x + (.40 + .3 * u) * s * math.cos(a), y - (.18 + .55 * u) * s * abs(math.sin(a)), s * .055 * (1 - u) + 1, (1, 1, 1), .9 * (1 - u))
    shellcap22(c, x, y - s * .47 * b, s * .52, max(.5, lit), .06 * sm22(t, 11))

# ---------------- the street: it runs straight to his house ----------------
VX22, VY22 = 540, 716                             # where the street ends on the screen; surfaces are drawn at -210, -190
T22 = {
 'night': dict(sky=('0A0A2C', '211A5A', '4E3B90', '9A609E'), far='34296F', snow=('C9CCFA', '888DD6', '4F53A4'), road=('AEB2EC', '6A6EBE'), bank='D9DCFF', house=.62, on=1.0, star=1.0),
 'late':  dict(sky=('060720', '141344', '2C2869', '57488C'), far='221C52', snow=('A9AEEA', '6A70BE', '393D86'), road=('8E94D6', '5054A0'), bank='BFC4F6', house=.46, on=.25, star=1.0),
 'dawn':  dict(sky=('5B67C6', 'C784BC', 'FFAB8C', 'FFE6AA'), far='B47CA6', snow=('FFF4EA', 'F0D0DE', 'BBA2D0'), road=('FBE2E2', 'C2A5D2'), bank='FFFFFF', house=.97, on=.0, star=0.0),
}
HC22 = ('E0787F', '6FA9CC', 'E6B75E', '9382CE', '6FB79C', 'D98B5A')
def flat22(c, x, y, s, col, lit=1.0, on=1.0, seed=1, sn='E9ECFF', chimney=True):
    """One narrow house of the street, seen from the front. x, y: ground at the middle; s: width."""
    R = random.Random(seed); ink = mink(lit); q = lambda v: mt(v, lit); lw = .020; h = R.uniform(1.18, 1.42); g = R.uniform(.40, .62); wn = lambda k: mix(q('2A2F5E'), rgb('FFCB6B'), k * on)
    c.save(); c.translate(x, y); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if chimney: k = R.choice((-1, 1)); rrect_(c, k * .27 - .06, -h - g * .72, .12, .42, .01, q('A35B56'), lw, ink); rrect_(c, k * .27 - .075, -h - g * .72 - .035, .15, .055, .02, mt(sn, max(lit, .6)), lw, ink)
    poly(c, [(-.46, .06), (-.46, -h), (0, -h - g), (.46, -h), (.46, .06)]); fill_stroke(c, q(col), lw, ink); [line(c, [(-.45, -.10 * i - .06), (.45, -.10 * i - .06)], .006, ink, .22) for i in range(int(h / .10))]
    poly(c, [(-.56, -h + .06), (0, -h - g - .11), (.56, -h + .06), (.50, -h + .13), (0, -h - g + .06), (-.50, -h + .13)]); fill_stroke(c, mt(sn, max(lit, .6)), lw, ink)
    for wx, wy, k in ((-.22, -h * .76, R.random() > .45), (.22, -h * .76, R.random() > .45), (.20, -h * .34, R.random() > .3)):
        if on * k > .05: glow(c, wx, wy, .30, SUN, .30 * on)
        rrect_(c, wx - .105, wy - .145, .21, .29, .012, q('FFF3E0'), lw * .8, ink); c.rectangle(wx - .080, wy - .120, .16, .24); fill_stroke(c, wn(k), lw * .6, ink); line(c, [(wx, wy - .12), (wx, wy + .12)], .012, ink); line(c, [(wx - .08, wy), (wx + .08, wy)], .012, ink)
    rrect_(c, -.34, -.50, .23, .56, .015, q(R.choice(('5B3F7E', '2F6E77', '8A3F55'))), lw, ink); c.new_path(); c.arc(-.155, -.22, .016, 0, 2 * math.pi); fillc(c, SUN, .5 + .5 * lit)
    c.restore()
def lamp22(c, x, y, s, on=1.0, lit=.6):
    """Street lamp with a round head. x, y: foot; s: height."""
    ink = mink(lit); line(c, [(x, y), (x, y - s * .90)], s * .042, ink); line(c, [(x, y), (x, y - s * .90)], s * .020, mt('6A6FA6', lit)); rrect_(c, x - s * .05, y - s * .05, s * .10, s * .06, s * .015, mt('4A4F86', lit), s * .012, ink)
    if on > .02: glow(c, x, y - s * .95, s * .62, rgb('FFB34A'), .62 * on); soft(c, x, y, s * .42, s * .10, rgb('FFC46A'), .50 * on)
    c.new_path(); c.arc(x, y - s * .95, s * .070, 0, 2 * math.pi); fill_stroke(c, mix(mt('9AA0CF', lit), rgb('FFE9A8'), on), s * .017, ink); path(c, ('M', x - s * .085, y - s * .99), ('C', x - s * .05, y - s * 1.06, x + s * .05, y - s * 1.06, x + s * .085, y - s * .99), 'Z'); fill_stroke(c, mt('5A5F96', lit), s * .014, ink)
_s22 = {}
def street22(tod='night', w=1500, h=2300, seed=22, home=True):
    key = (tod, home)
    if key in _s22: return _s22[key]
    P = T22[tod]; s, c = surface(w, h); R = random.Random(seed); vx, vy = VX22 + 210, VY22 + 190; vgrad(c, [(i / 3, q) for i, q in enumerate(P['sky'])], 0, vy + 40, w, h)
    if P['star']:
        for _ in range(150): c.new_path(); c.arc(R.uniform(0, w), R.uniform(0, vy - 260), R.uniform(1, 2.8), 0, 2 * math.pi); fillc(c, (1, 1, 1), R.uniform(.2, .9) * P['star'])
    c.new_path(); c.move_to(-10, vy + 60); [c.line_to(x, vy - 70 - 34 * math.sin(x / 170 + 1) - 18 * math.sin(x / 61)) for x in range(-10, w + 21, 20)]; c.line_to(w + 20, vy + 60); c.close_path(); fillc(c, P['far'])
    for i in range(26): x = i * 60 + R.uniform(-14, 14); pine(c, x, vy + 24, R.uniform(70, 150), mix(rgb(P['far']), rgb(P['sky'][1]), .35), i)
    lgrad(c, 0, vy, 0, h, ((0, P['snow'][0], 1), (.35, P['snow'][1], 1), (1, P['snow'][2], 1))); c.rectangle(0, vy + 14, w, h); c.fill()
    # the road, with tracks
    path(c, ('M', vx - 20, vy + 26), ('C', vx - 120, vy + 260, vx - 330, vy + 620, vx - 620, h + 20), ('L', vx + 620, h + 20), ('C', vx + 330, vy + 620, vx + 120, vy + 260, vx + 20, vy + 26), 'Z'); lgrad(c, 0, vy, 0, h, ((0, P['road'][0], 1), (1, P['road'][1], 1))); c.fill()
    for k in (-1, 1):
        for m in (.34, .42): path(c, ('M', vx + k * 7, vy + 30), ('C', vx + k * 120 * m, vy + 260, vx + k * 330 * m, vy + 620, vx + k * 640 * m, h + 20)); c.set_source_rgba(*rgb(P['snow'][2]), .30); c.set_line_width(13); c.stroke()
    for i in range(34):
        v = R.random() ** 1.3; y = vy + 60 + (h - vy) * v; x = R.uniform(-60, w); L_ = 60 + 260 * v; c.new_path(); c.move_to(x, y); c.curve_to(x + L_ * .3, y - 10, x + L_ * .7, y - 8, x + L_, y + 4); c.set_source_rgba(1, 1, 1, .13 if tod != 'dawn' else .35); c.set_line_width(4 + 12 * v); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    n = 0
    for d in (62, 104, 172, 282, 460):
        for k in (-1, 1): n += 1; flat22(c, vx + k * (d * 1.62 + 24), vy + d * .62 + 6, d * 1.02, HC22[(n * 2 + (k > 0)) % 6], P['house'], P['on'], n, '#' + P['bank'])
        for k in (-1, 1): soft(c, vx + k * (d * 1.62 + 24), vy + d * .66 + 8, d * .75, d * .13, rgb(P['bank']), .85)
    for d in (90, 196, 392):
        for k in (-1, 1): lamp22(c, vx + k * (d * 1.02 + 10), vy + d * .74 + 12, d * 1.55, P['on'] if tod != 'late' else .9, P['house'])
    if home: home22(c, vx, vy + 40, 150, 0, P['house'], tod, 0)
    _s22[key] = s; return s
def bstreet22(c, tod='night', dx=0, dy=0, tod2=None, k=0.0):
    c.set_source_surface(street22(tod), -210 + dx, -190 + dy); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint()
    if tod2 and k > .01: c.set_source_surface(street22(tod2), -210 + dx, -190 + dy); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint_with_alpha(k)
def home22(c, x, y, s, t=0.0, lit=1.0, tod='night', door=0.0, who=None, sill=0.0, stink=0.0, bell=0.0):
    """His house. x, y: ground at the middle; s: width. door 0..1; who(c): in the doorway, drawn with 0,0 at its foot and 1 = the door's height; sill: snow blown in over the step."""
    ink = mink(lit); q = lambda v: mt(v, lit); sn = mt('F1F3FF', max(lit, .62)); lw = .013; c.save(); c.translate(x, y); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND)
    rrect_(c, .22, -1.62, .13, .40, .01, q('A35B56'), lw, ink); rrect_(c, .205, -1.65, .16, .05, .02, sn, lw, ink)
    poly(c, [(-.48, 0), (-.48, -1.10), (0, -1.60), (.48, -1.10), (.48, 0)]); fill_stroke(c, q('5FB3A6'), lw, ink); [line(c, [(-.47, -.07 * i - .20), (.47, -.07 * i - .20)], .0045, ink, .25) for i in range(13)]
    poly(c, [(-.60, -1.05), (0, -1.74), (.60, -1.05), (.53, -.97), (0, -1.55), (-.53, -.97)]); fill_stroke(c, sn, lw, ink)
    rrect_(c, -.49, -.13, .98, .14, .008, q('8E8AA8'), lw, ink)
    for k in (-1, 1): rrect_(c, k * .32 - .085, -.105, .17, .072, .02, q('1B2142'), lw * .9, ink); line(c, [(k * .32, -.105), (k * .32, -.033)], .008, ink)
    for wx, wy, a, b in ((-.27, -.86, .20, .27), (.27, -.86, .20, .27), (-.30, -.42, .20, .27), (.30, -.42, .20, .27)):
        rrect_(c, wx - a / 2 - .022, wy - b / 2 - .022, a + .044, b + .044, .012, q('FFF3E0'), lw, ink); c.rectangle(wx - a / 2, wy - b / 2, a, b); fill_stroke(c, q('2A3468'), lw * .7, ink); line(c, [(wx, wy - b / 2), (wx, wy + b / 2)], .010, ink); line(c, [(wx - a / 2, wy), (wx + a / 2, wy)], .010, ink); rrect_(c, wx - a / 2 - .03, wy + b / 2 + .012, a + .06, .028, .012, sn, lw * .7, ink); poly(c, [(wx - a * .34, wy + b * .40), (wx - a * .05, wy - b * .40), (wx + .02, wy - b * .40), (wx - a * .20, wy + b * .40)]); fillc(c, (1, 1, 1), .10 * lit)
    c.new_path(); c.arc(0, -1.20, .075, 0, 2 * math.pi); fill_stroke(c, q('2A3468'), lw, ink)
    # door
    rrect_(c, -.145, -.66, .29, .53, .012, q('FFF3E0'), lw, ink); c.rectangle(-.112, -.63, .224, .50); fill_stroke(c, mt('120F26', max(.35, lit)), lw * .8, ink)
    if door > .04 and who: c.save(); c.rectangle(-.112, -.63, .224, .50); c.clip(); c.translate(0, -.13); c.scale(.50, .50); who(c); c.restore()
    if stink > .02:
        for i in range(3): X = -.06 + .06 * i; c.new_path(); [c.line_to(X + .022 * math.sin(j * .7 - t * 3 + i) - .04 * j * .1, -.40 - .30 * j / 14 + .0 * i) for j in range(15)]; c.set_source_rgba(*STINK22, .75 * stink); c.set_line_width(.016); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    a = door * 1.95; wd = .224 * math.cos(a); sk = .085 * math.sin(a); poly(c, [(-.112, -.63), (-.112 + wd, -.63 - sk), (-.112 + wd, -.13 + sk * .8), (-.112, -.13)]); fill_stroke(c, q('F2A33C') if door < .8 else q('C97F2A'), lw * .9, ink)
    if door < .8: c.new_path(); c.arc(-.112 + wd * .84, -.36, .014, 0, 2 * math.pi); fill_stroke(c, q(SUN_L), lw * .5, ink)
    c.new_path(); c.arc(.185, -.40, .016, 0, 2 * math.pi); fill_stroke(c, mix(q('F4F1FF'), rgb('FF9A3D'), bell), lw * .6, ink)
    text(c, '22', 0, -.70, .085, q('FFF3E0'), stroke=.012, stroke_col=ink)
    for i in range(3): rrect_(c, -.17 - .035 * i, -.13 + .045 * i, .34 + .07 * i, .05, .01, q('A8A4C4'), lw * .8, ink); rr(c, -.17 - .035 * i, -.14 + .045 * i, .34 + .07 * i, .022, .01); fillc(c, sn)
    if sill > .02: path(c, ('M', -.20, .02), ('C', -.17, -.10 * sill, -.10, -.19 * sill - .02, 0, -.20 * sill - .02), ('C', .10, -.19 * sill - .02, .17, -.10 * sill, .20, .02), 'Z'); fill_stroke(c, sn, lw * .8, ink)
    c.restore()

# ---------------- the smell ----------------
def stink22(c, x, y, s, t, a=.8, seed=1, n=3, col=STINK22, w=.10, rise=1.0):
    """Green waves that climb from x, y. s: their height."""
    for i in range(n):
        X = x + (i - (n - 1) / 2) * s * .36; u = (t * .35 * rise + i * .37 + seed * .21) % 1; L_ = 16; c.new_path()
        for j in range(L_ + 1): v = j / L_; c.line_to(X + s * .11 * math.sin(v * 7.5 - t * 3.2 + i * 1.7), y - s * (.25 * u + .85 * v))
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(*mix(col, INK, .60), a * .55 * math.sin(math.pi * u) ** .6); c.set_line_width(s * w * 1.7); c.stroke_preserve(); c.set_source_rgba(*col, a * math.sin(math.pi * u) ** .6); c.set_line_width(s * w); c.stroke()
def haze22(c, t, a=.30, y0=300, y1=1500, seed=3, n=9):
    """A thin green cloud that drifts across the room."""
    R = random.Random(seed)
    for i in range(n): v = R.uniform(.02, .06) * R.choice((-1, 1)); x = (R.uniform(-300, W + 300) + t * v * 900 + 400) % (W + 800) - 400; y = R.uniform(y0, y1) + 26 * math.sin(t * .7 + i); soft(c, x, y, R.uniform(240, 460), R.uniform(70, 150), STINK22, a * R.uniform(.5, 1))

# ---------------- the basement, cut open with the rest of the house. World: basement floor at 1500, ground floor at 880, snow outside at 900 ----------------
BF22, GF22 = 1500, 880
_b22 = {}
def _brick(c, x0, y0, w, h, bw, bh, cols, ink, seed=2):
    R = random.Random(seed); c.save(); c.rectangle(x0, y0, w, h); c.clip(); j = 0; y = y0
    while y < y0 + h:
        x = x0 - (bw * .5 if j % 2 else 0)
        while x < x0 + w:
            if R.random() < .30: rr(c, x + 4, y + 4, bw - 8, bh - 8, 7); fillc(c, cols[1 if R.random() < .5 else 2])
            x += bw
        y += bh; j += 1
    c.restore()
def duct22(c, P, w, lit, col='8E93B4'):
    line(c, P, w + 18, mink(lit)); line(c, P, w, mt(col, lit)); line(c, [(x, y - w * .24) for x, y in P], w * .14, mt((1, 1, 1), lit), .25)
def furnace22(c, x, y, s, lit=1.0, t=0.0, flame=1.0, face=0.0):
    """The old furnace with its arms. x, y: floor; s: height of the body."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = s * .030
    rr(c, x - s * .30, y - s, s * .60, s, s * .05); fill_stroke(c, q('B7584E'), lw, ink); rr(c, x - s * .30, y - s, s * .60, s * .14, s * .04); fill_stroke(c, q('8E3F42'), lw, ink)
    rr(c, x - s * .19, y - s * .46, s * .38, s * .25, s * .03); fill_stroke(c, q('2A2440'), lw, ink)
    if flame > .02:
        glow(c, x, y - s * .33, s * .42, rgb('4FA3FF'), .45 * flame)
        for i in range(5): X = x - s * .13 + s * .065 * i; h = s * (.12 + .03 * math.sin(t * 9 + i * 2)) * flame; path(c, ('M', X - s * .026, y - s * .235), ('C', X - s * .03, y - s * .235 - h * .6, X - s * .01, y - s * .235 - h * .8, X, y - s * .235 - h), ('C', X + s * .01, y - s * .235 - h * .8, X + s * .03, y - s * .235 - h * .6, X + s * .026, y - s * .235), 'Z'); fillc(c, '7CC8FF', .95)
    [line(c, [(x - s * .20, y - s * (.62 + .05 * i)), (x + s * .20, y - s * (.62 + .05 * i))], lw * .7, ink) for i in range(3)]; c.new_path(); c.arc(x + s * .15, y - s * .82, s * .045, 0, 2 * math.pi); fill_stroke(c, q(PAPER), lw * .6, ink); line(c, [(x + s * .15, y - s * .82), (x + s * .175, y - s * .845)], lw * .5, rgb('F0283C'))
def boxes22(c, x, y, s, lit, labs=('XMAS', 'EASTER')):
    ink = mink(lit)
    for i, (dx, dy, w, h, lab) in enumerate(((0, 0, 1.0, .62, labs[0]), (.10, -.62, .84, .50, labs[1]))):
        X, Y = x + dx * s, y + dy * s; rrect_(c, X, Y - h * s, w * s, h * s, s * .02, mt('C79257' if i == 0 else 'B57F4A', lit), s * .030, ink); c.rectangle(X + w * s * .42, Y - h * s, w * s * .16, h * s * .30); fillc(c, mt('E7CB94', lit)); text(c, lab, X + w * s / 2, Y - h * s * .20, s * .19, mt('4A2E2A', lit))
def switchplate22(c, x, y, s, lit=1.0, on=0.0, glow_=1.0, xray=0.0, press=0.0):
    """A light switch. x, y: middle; s: height of the plate. on: 0 down, 1 up."""
    ink = mink(max(lit, .5)); lw = s * .035
    if glow_ > .02: glow(c, x, y, s * 1.15, rgb('FFB25A'), .30 * glow_)
    rr(c, x - s * .31, y - s * .47, s * .62, s, s * .07); c.set_source_rgba(0, 0, .05, .35); c.fill(); rrect_(c, x - s * .31, y - s * .5, s * .62, s, s * .07, mt('FFF3DC', lit), lw, ink)
    for k in (-1, 1): c.new_path(); c.arc(x, y + k * s * .40, s * .030, 0, 2 * math.pi); fill_stroke(c, mt('C9C2D6', lit), lw * .6, ink); line(c, [(x - s * .016, y + k * s * .40 - s * .010), (x + s * .016, y + k * s * .40 + s * .010)], lw * .4, ink)
    rrect_(c, x - s * .095, y - s * .21, s * .19, s * .42, s * .03, mt('4A4560', lit), lw * .8, ink)
    k = lerp(1, -1, on); path(c, ('M', x - s * .070, y - k * s * .02), ('L', x + s * .070, y - k * s * .02), ('L', x + s * .088, y + k * s * .20), ('C', x + s * .06, y + k * s * .235, x - s * .06, y + k * s * .235, x - s * .088, y + k * s * .20), 'Z'); fill_stroke(c, mt('FFFDF4', lit), lw * .85, ink); line(c, [(x - s * .05, y + k * s * .165), (x + s * .05, y + k * s * .165)], lw * .5, mt('C9BFB4', lit))
    if glow_ > .02: c.new_path(); c.arc(x, y - k * s * .125, s * .020, 0, 2 * math.pi); fillc(c, 'FF9A3D'); glow(c, x, y - k * s * .125, s * .12, rgb('FFB25A'), .9 * glow_)
    text(c, 'OFF', x, y + s * .335 if on < .5 else y - s * .27, s * .075, mt('9A8F9E', lit))
def base22(lit=.42, w=1700, h=2600, lamp=0.0):
    """Everything that does not move: earth, cellar walls, slab, ground floor. Drawn once. World x 0..1700, y -500..2100."""
    key = (round(lit, 2), round(lamp, 2))
    if key in _b22: return _b22[key]
    s, c = surface(w, h); c.translate(0, 500); ink = mink(lit); q = lambda v, k=1.0: mt(v, clamp(lit * k)); R = random.Random(7)
    lgrad(c, 0, -500, 0, 900, ((0, '0A0A2C', 1), (.55, '2A1F64', 1), (1, '6A4F96', 1))); c.rectangle(0, -500, w, 1420); c.fill()
    for _ in range(120): c.new_path(); c.arc(R.uniform(0, w), R.uniform(-500, 500), R.uniform(1, 2.8), 0, 2 * math.pi); fillc(c, (1, 1, 1), R.uniform(.2, .8))
    lgrad(c, 0, 900, 0, 2100, ((0, '46305A', 1), (.5, '2A1C40', 1), (1, '1A1230', 1))); c.rectangle(0, 900, w, 1300); c.fill()
    for _ in range(70): oval(c, R.uniform(0, w), R.uniform(960, 2080), R.uniform(8, 34), R.uniform(6, 20), R.uniform(0, 3)); fillc(c, '5A4170', R.uniform(.25, .6))
    path(c, ('M', -10, 930), ('C', 60, 880, 90, 900, 130, 896), ('L', 130, 960), ('L', -10, 960), 'Z'); fillc(c, mt('DCE0FF', max(lit, .6))); path(c, ('M', 1310, 960), ('L', 1310, 902), ('C', 1420, 880, 1540, 906, 1720, 890), ('L', 1720, 960), 'Z'); fillc(c, mt('DCE0FF', max(lit, .6)))
    # the house in section: basement and ground floor
    c.rectangle(100, 330, 1240, 1190); fillc(c, q('A9A3BE')); c.rectangle(100, 330, 1240, 1190); c.set_source_rgb(*ink); c.set_line_width(16); c.stroke()
    lgrad(c, 0, 960, 0, 1500, ((0, q('4E5388'), 1), (1, q('3A3C70'), 1))); c.rectangle(150, 962, 1140, 538); c.fill(); _brick(c, 150, 962, 1140, 538, 96, 44, (0, q('5C6198'), q('454A80')), ink); c.rectangle(150, 962, 1140, 538); c.set_source_rgb(*ink); c.set_line_width(12); c.stroke()
    lgrad(c, 0, 380, 0, 880, ((0, q('6FA59A', 1.1), 1), (1, q('5B8F8C', 1.1), 1))); c.rectangle(150, 380, 1140, 500); c.fill(); [line(c, [(150 + 57 * i, 380), (150 + 57 * i, 880)], 4, q('4F8080', 1.1), .6) for i in range(1, 20)]; c.rectangle(150, 720, 1140, 160); fillc(c, q('E8DCC6', 1.05)); line(c, [(150, 720), (1290, 720)], 10, ink); [line(c, [(150 + 95 * i, 724), (150 + 95 * i, 876)], 5, ink, .35) for i in range(1, 12)]; c.rectangle(150, 380, 1140, 500); c.set_source_rgb(*ink); c.set_line_width(12); c.stroke()
    # roof
    poly(c, [(60, 345), (720, -170), (1380, 345), (1320, 400), (720, -60), (120, 400)]); c.set_line_join(cairo.LINE_JOIN_ROUND); poly(c, [(130, 340), (720, -110), (1310, 340)]); fill_stroke(c, q('5FB3A6'), 14, ink); poly(c, [(40, 352), (720, -190), (1400, 352), (1336, 404), (720, -84), (104, 404)]); fill_stroke(c, mt('EEF0FF', max(lit, .6)), 15, ink)
    # opening in the slab, and the stairs up through it
    c.rectangle(560, 872, 250, 100); fillc(c, q('30346A')); line(c, [(560, 876), (560, 966)], 12, ink); line(c, [(810, 876), (810, 966)], 12, ink)
    P = [(320, 1500)]
    for i in range(10): P += [(320 + 48 * i, 1500 - 62 * (i + 1)), (320 + 48 * (i + 1), 1500 - 62 * (i + 1))]
    poly(c, P + [(800, 972), (392, 1500)]); fill_stroke(c, q('8B5E48'), 10, ink); line(c, [(322, 1372), (770, 792)], 15, ink); line(c, [(322, 1372), (770, 792)], 6, q('C08A5E')); [line(c, [(344 + 96 * i, 1436 - 124 * i), (344 + 96 * i, 1344 - 124 * i)], 11, ink) for i in range(5)]; [line(c, [(320 + 48 * i, 1500 - 62 * (i + 1)), (320 + 48 * (i + 1), 1500 - 62 * (i + 1))], 13, q('C08A5E')) for i in range(10)]
    # kitchen: window, stove, shelf, front door frame on the right wall
    rrect_(c, 905, 470, 190, 170, 10, q('FFF3E0'), 12, ink); c.rectangle(925, 490, 150, 130); fill_stroke(c, mix(q('33407A'), rgb('6A5AA8'), .3), 9, ink); line(c, [(1000, 490), (1000, 620)], 8, ink)
    rrect_(c, 900, 700, 200, 180, 12, q('F2EDE2'), 12, ink); rrect_(c, 925, 760, 150, 96, 10, q('3A3F70'), 10, ink); [(c.new_path(), c.arc(930 + 46 * i, 730, 12, 0, 2 * math.pi), fill_stroke(c, q('E5484F'), 6, ink)) for i in range(4)]; rrect_(c, 935, 640, 86, 58, 10, q('E5484F'), 9, ink); line(c, [(925, 654), (905, 650)], 12, ink); rrect_(c, 925, 626, 106, 18, 8, q('C23A48'), 7, ink)
    rrect_(c, 260, 560, 150, 320, 12, q('EFF2F8'), 12, ink); line(c, [(260, 680), (410, 680)], 8, ink); line(c, [(392, 610), (392, 650)], 11, ink); line(c, [(392, 710), (392, 770)], 11, ink)
    c.rectangle(1282, 560, 62, 320); fillc(c, q('3A3560')); 
    # basement: window, ducts, furnace, washing machine
    rrect_(c, 940, 1000, 150, 84, 8, q('FFF3E0'), 11, ink); c.rectangle(956, 1014, 118, 56); fill_stroke(c, mix(rgb('5B63B8'), (1, 1, 1), .15), 7, ink); path(c, ('M', 956, 1070), ('C', 980, 1040, 1040, 1054, 1074, 1036), ('L', 1074, 1070), 'Z'); fillc(c, 'DCE0FF')
    if lamp > .02: glow(c, 640, 1060, 760, rgb('FFD98A'), .55 * lamp); line(c, [(700, 962), (700, 1020)], 7, ink); c.new_path(); c.arc(700, 1040, 24, 0, 2 * math.pi); fill_stroke(c, SUN_L, 8, ink)
    _b22[key] = s; return s
def cut22(c, t, lit=.42, lamp=0.0, door=0.0, him=None, egg=dict(), pam=None, things=True, flame=.0):
    """The house cut open. him(c), pam(c): drawn in world coordinates after the furniture."""
    c.set_source_surface(base22(lit, lamp=lamp), 0, -500); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint(); ink = mink(lit)
    if things:
        for a, b in (((700, 1010), (500, 1000)), ((700, 1010), (880, 1000))): duct22(c, [(a[0] - 0, 1180), a, b], 40, lit)
        furnace22(c, 700, 1500, 330, lit, t, flame); boxes22(c, 870, 1500, 150, lit)
    if egg is not None: egg22(c, 1120, 1500, 500, t, egg.get('lit', lit * .7), egg.get('crack', 0.0), egg.get('lid'), egg.get('rim', 0.0), edge=egg.get('edge', 0.0))
    if him: him(c)
    if pam: pam(c)
    a = door * 1.35; poly(c, [(1290, 560), (1290 + 170 * math.sin(a), 560 + 26 * math.sin(a)), (1290 + 170 * math.sin(a), 880 + 26 * math.sin(a)), (1290, 880)] if door > .05 else [(1284, 560), (1318, 560), (1318, 880), (1284, 880)]); fill_stroke(c, mt('F2A33C', max(lit, .5)), 11, ink)
def darkroom22(c, t, lit=.40, egg=dict(), boxes=True):
    """The basement as it looks from the foot of the stairs, for close pictures: wall, ducts, window with moonlight, and something big and round in the corner."""
    ink = mink(lit); q = lambda v: mt(v, lit); lgrad(c, 0, 250, 0, 1240, ((0, q('4A5190'), 1), (1, q('343A74'), 1))); c.rectangle(-200, -200, W + 400, 1460); c.fill(); _brick(c, -120, 330, W + 260, 920, 176, 82, (0, q('5A62A4'), q('424886')), ink, 4)
    lgrad(c, 0, 1240, 0, H, ((0, q('6A5F94'), 1), (.4, q('4A4376'), 1), (1, q('2A2650'), 1))); c.rectangle(-200, 1240, W + 400, H); c.fill(); line(c, [(-200, 1240), (W + 200, 1240)], 12, ink); [line(c, [(540 + (x - 540) * 1.0, 1244), (540 + (x - 540) * 2.6, H + 60)], 6, ink, .30) for x in range(-300, 1400, 170)]
    c.rectangle(-200, -200, W + 400, 480); fillc(c, q('5E4650')); [rrect_(c, x, 120, 70, 190, 4, q('7A5A5E'), 10, ink) for x in range(-90, 1200, 230)]
    duct22(c, [(-120, 372), (300, 372), (620, 372), (1300, 372)], 54, lit); [line(c, [(x, 340), (x, 404)], 12, ink) for x in (150, 520, 900)]
    wx, wy = 720, 560; rrect_(c, wx - 130, wy - 86, 260, 172, 10, q('CFCBE6'), 13, ink); c.rectangle(wx - 106, wy - 64, 212, 128); fill_stroke(c, '#7C86DA' and rgb('7C86DA'), 9, ink); path(c, ('M', wx - 106, wy + 64), ('C', wx - 60, wy + 4, wx + 40, wy + 34, wx + 106, wy - 6), ('L', wx + 106, wy + 64), 'Z'); fillc(c, 'EEF0FF'); line(c, [(wx, wy - 64), (wx, wy + 64)], 10, ink)
    for k, al in ((1.25, .10), (.8, .13)): poly(c, [(wx - 100 * k, wy + 60), (wx + 100 * k, wy + 60), (wx + 330 * k + 60, 1330), (wx - 250 * k + 60, 1330)]); lgrad(c, 0, wy, 0, 1330, ((0, 'C9CEFF', al * 1.5), (1, 'C9CEFF', al * .2))); c.fill()
    if egg is not None: egg22(c, 905, 1290, 720, t, egg.get('lit', .10), egg.get('crack', 0.0), egg.get('lid'), egg.get('rim', 0.0), edge=egg.get('edge', .6))
    if boxes: boxes22(c, 560, 1330, 250, lit * .95)

# ---------------- where the smell comes from: a pipe, a bottle, a nose ----------------
def pipe22(c, t, y=760, r=150, green=0.0, x0=-60, x1=1140, front=None, lit=1.0):
    """A gas pipe with a long window in it. The gas runs to the right, first without any colour. green: how far along (screen x) the smell has come. front: the first place that is green."""
    lgrad(c, 0, y - r, 0, y + r, ((0, '7E86B8', 1), (.25, 'C6CCEE', 1), (.6, '8088BE', 1), (1, '4A4F86', 1))); c.rectangle(x0, y - r, x1 - x0, 2 * r); c.fill(); line(c, [(x0, y - r), (x1, y - r)], 14, INK); line(c, [(x0, y + r), (x1, y + r)], 14, INK)
    h = r * .62; rr(c, x0 + 40, y - h, x1 - x0 - 80, 2 * h, h); c.set_source_rgb(*rgb('121538')); c.fill_preserve(); c.save(); c.clip()
    if front is not None: lgrad(c, front - 40, 0, front + 60, 0, ((0, STINK22, 0), (1, STINK22, .42))); c.rectangle(front - 40, y - h, max(0, green - front + 40), 2 * h); c.fill()
    for i in range(7):
        yy = y - h * .78 + h * 1.56 * i / 6; c.new_path(); [c.line_to(x, yy + 9 * math.sin(x / 62 - t * 7 + i * 1.3)) for x in range(int(x0), int(x1) + 1, 16)]; c.set_source_rgba(.80, .88, 1, .30); c.set_line_width(7); c.stroke()
        if front is not None and green > front: c.save(); c.rectangle(front, y - h, green - front, 2 * h); c.clip(); c.new_path(); [c.line_to(x, yy + 15 * math.sin(x / 50 - t * 8 + i * 1.3)) for x in range(int(x0), int(x1) + 1, 12)]; c.set_source_rgba(*STINK22, .95); c.set_line_width(12); c.stroke(); c.restore()
    for i in range(16): x = x0 + ((t * 420 + i * 137) % (x1 - x0)); c.new_path(); c.arc(x, y - h * .7 + (i * 53 % int(h * 1.4)), 6, 0, 2 * math.pi); fillc(c, (.86, .92, 1) if not (front is not None and front < x < green) else STINK22, .6)
    c.restore(); rr(c, x0 + 40, y - h, x1 - x0 - 80, 2 * h, h); c.set_source_rgb(*INK); c.set_line_width(13); c.stroke()
    for x in (x0 + 10, x1 - 60): rrect_(c, x, y - r - 22, 50, 2 * r + 44, 10, rgb('9AA1D2'), 12, INK); [(c.new_path(), c.arc(x + 25, y + k * (r - 14), 10, 0, 2 * math.pi), fill_stroke(c, rgb('D9DDF6'), 6)) for k in (-1, 0, 1)]
def perfume22(c, x, y, s, squeeze=0.0, lab=('EAU DE', 'YUCK')):
    """The bottle: perfume, only the other way round. x, y: its foot; s: height of the glass. The nozzle points down to the left."""
    lw = s * .035; rr(c, x - s * .42, y - s, s * .84, s, s * .16); lgrad(c, 0, y - s, 0, y, ((0, 'D8F59A', 1), (.45, 'A6DB4A', 1), (1, '6FA82E', 1))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke(); rr(c, x - s * .34, y - s * .92, s * .10, s * .62, s * .05); fillc(c, (1, 1, 1), .45)
    rrect_(c, x - s * .30, y - s * .68, s * .60, s * .46, s * .05, PAPER, lw * .8); text(c, lab[0], x, y - s * .53, s * .115, INK); text(c, lab[1], x, y - s * .335, s * .19, rgb('5C8F22')); 
    rrect_(c, x - s * .13, y - s * 1.16, s * .26, s * .18, s * .04, SUN, lw); bx, by = x + s * .52, y - s * 1.20; k = 1 - .28 * squeeze; c.new_path(); c.move_to(x + s * .10, y - s * 1.10); c.curve_to(x + s * .24, y - s * 1.14, x + s * .30, y - s * 1.24, bx - s * .16, by); c.set_source_rgb(*INK); c.set_line_width(lw * 2.6); c.stroke_preserve(); c.set_source_rgb(*SUN); c.set_line_width(lw * 1.1); c.stroke(); oval(c, bx, by, s * .20 * (1 + .1 * squeeze), s * .17 * k); fill_stroke(c, rgb('F2578A'), lw); oval(c, bx - s * .06, by - s * .06 * k, s * .05, s * .03, -.5); fillc(c, (1, 1, 1), .5)
    path(c, ('M', x - s * .13, y - s * 1.13), ('L', x - s * .32, y - s * 1.10), ('L', x - s * .32, y - s * 1.03), ('L', x - s * .13, y - s * 1.02), 'Z'); fill_stroke(c, SUN, lw * .8)
def bolt22(c, x, y, s, a=1.0, rot=0.0, col='BFE8FF'):
    """A tiny spark: a star with crooked arms."""
    if a <= .02: return
    glow(c, x, y, s * 2.6, rgb('7CC8FF'), .75 * a); c.save(); c.translate(x, y); c.rotate(rot)
    for w, q in ((.30, INK), (.16, rgb(col)), (.06, (1, 1, 1))):
        for i in range(8): an = i * math.pi / 4; L_ = s * (1.0 if i % 2 == 0 else .62); line(c, [(0, 0), (math.cos(an + .22) * L_ * .45, math.sin(an + .22) * L_ * .45), (math.cos(an - .10) * L_ * .70, math.sin(an - .10) * L_ * .70), (math.cos(an) * L_, math.sin(an) * L_)], s * w * (.6 if i % 2 else 1), q, a)
    c.restore()
def doorbell22(c, x, y, s, press=0.0, lit=1.0):
    rrect_(c, x - s * .30, y - s * .5, s * .60, s, s * .14, mt('C9A24A', lit), s * .045); rrect_(c, x - s * .22, y - s * .42, s * .44, s * .84, s * .10, mt('E9CB7C', lit), s * .030); glow(c, x, y + s * .10, s * .34, rgb('FF9A3D'), .7); c.new_path(); c.arc(x, y + s * .10, s * .135 * (1 - .08 * press), 0, 2 * math.pi); fill_stroke(c, mix(rgb('FFF6E6'), rgb('FFB25A'), .35 + .5 * press), s * .035); text(c, '22', x, y - s * .16, s * .20, INK)
def handset22(c, x, y, s, rot=0.0, lab='911'):
    c.save(); c.translate(x, y); c.rotate(rot); rrect_(c, -s * .27, -s * .5, s * .54, s, s * .09, rgb('2B2F5C'), s * .04); rr(c, -s * .22, -s * .42, s * .44, s * .80, s * .05); lgrad(c, 0, -s * .4, 0, s * .4, ((0, 'D9F0FF', 1), (1, '9CC8F2', 1))); c.fill(); text(c, lab, 0, -s * .12, s * .19, INK); [(c.new_path(), c.arc((i % 3 - 1) * s * .13, s * (.02 + .11 * (i // 3)), s * .040, 0, 2 * math.pi), fillc(c, INK, .75)) for i in range(9)]; c.restore()

# ---------------- Pam ----------------
SKP22, HAIR22, VESTP22 = rgb('D9A079'), rgb('8B8798'), 'FF7A3C'
def pamhead22(c, x, y, r, look=(0, 0), talk=0.0, blink=0.0, lids=.50, tilt=0.0, brow=0.0, lit=1.0, pin=True, lamp=0.0, smile=0.0):
    """Pam from the gas company: yellow hard hat, grey bun, thick round glasses, a clothespin on her nose. Nothing surprises her."""
    q = lambda v: mt(v, lit); lw = r * .115; ink = mink(lit); c.save(); c.translate(x, y); c.rotate(tilt); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for k in (-1, 1): oval(c, k * r * .90, r * .26, r * .24, r * .44); fill_stroke(c, q(HAIR22), lw, ink); c.new_path(); c.arc(k * r * 1.03, r * .62, r * .085, 0, 2 * math.pi); fill_stroke(c, q(SUN), lw * .6, ink)
    path(c, ('M', -r * .95, -r * .20), ('C', -r * 1.06, r * .62, -r * .62, r * 1.06, 0, r * 1.06), ('C', r * .62, r * 1.06, r * 1.06, r * .62, r * .95, -r * .20), ('C', r * .80, -r * 1.0, -r * .80, -r * 1.0, -r * .95, -r * .20), 'Z'); fill_stroke(c, q(SKP22), lw, ink)
    lx, ly = look[0] * r * .10, look[1] * r * .08
    for k in (-1, 1): oval(c, k * r * .62, r * .52, r * .17, r * .11); fillc(c, q('D9705A'), .50)
    line(c, [(-r * .98, r * .02), (-r * .70, r * .06)], lw * .8, ink); line(c, [(r * .98, r * .02), (r * .70, r * .06)], lw * .8, ink)
    for k in (-1, 1):
        gx, gy = k * r * .40, r * .10; c.new_path(); c.arc(gx, gy, r * .335, 0, 2 * math.pi); c.set_source_rgba(*q('EAF6FF'), .96); c.fill(); c.save(); c.new_path(); c.arc(gx, gy, r * .32, 0, 2 * math.pi); c.clip()
        if blink > .6: line(c, [(gx - r * .15, gy + r * .05), (gx + r * .15, gy + r * .05)], lw * .8, ink)
        else:
            oval(c, gx + lx, gy + r * .05 + ly, r * .125, r * .155); fillc(c, ink); oval(c, gx + lx + r * .04, gy - r * .01 + ly, r * .040, r * .045); fillc(c, (1, 1, 1))
            c.rectangle(gx - r * .4, gy - r * .4, r * .8, r * (.40 - .02 + .22 * (lids - .5) * 2 - .06)); fillc(c, q(mix(SKP22, INK, .10))); yy = gy + r * (-.08 + .22 * (lids - .5) * 2); line(c, [(gx - r * .4, yy), (gx + r * .4, yy)], lw * .72, ink)
        c.restore(); c.new_path(); c.arc(gx, gy, r * .335, 0, 2 * math.pi); c.set_source_rgb(*ink); c.set_line_width(lw * 1.05); c.stroke(); c.new_path(); c.arc(gx, gy, r * .27, 3.6, 4.4); c.set_source_rgba(1, 1, 1, .8); c.set_line_width(lw * .45); c.stroke()
        c.new_path(); c.move_to(gx - r * .20, gy - r * (.42 + .10 * brow + (.04 if k < 0 else 0))); c.curve_to(gx - r * .06, gy - r * (.50 + .12 * brow), gx + r * .08, gy - r * (.50 + .12 * brow), gx + r * .20, gy - r * (.42 + .10 * brow + (.04 if k > 0 else 0))); c.set_source_rgb(*q(mix(HAIR22, INK, .4))); c.set_line_width(lw * .95); c.stroke()
    line(c, [(-r * .08, r * .08), (r * .08, r * .08)], lw * .9, ink); oval(c, 0, r * .42, r * .13, r * .11); fill_stroke(c, q(mix(SKP22, rgb('D9705A'), .25)), lw * .7, ink)
    if pin:       # the clothespin
        c.save(); c.translate(0, r * .44); c.rotate(.10); [(rr(c, -r * .30 if k < 0 else r * .03, -r * .075, r * .27, r * .16, r * .04), fill_stroke(c, q('E2AE6A'), lw * .62, ink)) for k in (-1, 1)]; line(c, [(-r * .16, -r * .075), (-r * .16, r * .085)], lw * .5, q('8A93C4')); line(c, [(r * .16, -r * .075), (r * .16, r * .085)], lw * .5, q('8A93C4')); c.restore()
    my = r * .76 + ly * .4
    if talk > .08: oval(c, lx * .6, my, r * .15, r * (.04 + .10 * min(1, talk))); fill_stroke(c, q('7A2A38'), lw * .6, ink)
    elif smile > .1: c.new_path(); c.arc(lx * .6, my - r * .10, r * .17, math.pi * .2, math.pi * .8); c.set_source_rgb(*ink); c.set_line_width(lw * .75); c.stroke()
    else: line(c, [(lx * .6 - r * .13, my), (lx * .6 + r * .13, my)], lw * .78, ink)
    # hard hat
    path(c, ('M', -r * 1.02, -r * .30), ('C', -r * 1.04, -r * 1.12, -r * .55, -r * 1.42, 0, -r * 1.42), ('C', r * .55, -r * 1.42, r * 1.04, -r * 1.12, r * 1.02, -r * .30), 'Z'); fill_stroke(c, q('FFCB3A'), lw, ink); path(c, ('M', -r * .17, -r * 1.42), ('C', -r * .20, -r * 1.0, -r * .20, -r * .7, -r * .18, -r * .36), ('L', r * .18, -r * .36), ('C', r * .20, -r * .7, r * .20, -r * 1.0, r * .17, -r * 1.42), 'Z'); fill_stroke(c, q('FFE07A'), lw * .7, ink)
    path(c, ('M', -r * 1.20, -r * .30), ('C', -r * .7, -r * .56, r * .7, -r * .56, r * 1.20, -r * .30), ('C', r * .8, -r * .16, -r * .8, -r * .16, -r * 1.20, -r * .30), 'Z'); fill_stroke(c, q('F2B21E'), lw, ink)
    c.new_path(); c.arc(0, -r * .82, r * .17, 0, 2 * math.pi); fill_stroke(c, mix(q('C9D0EE'), rgb('FFF6C0'), lamp), lw * .8, ink)
    if lamp > .02: glow(c, 0, -r * .82, r * 1.1, rgb('FFF3B8'), .85 * lamp)
    c.restore()
def pam22(c, x, y, r, t=0.0, hands=None, bends=(1, -1), front=(True, True), lit=1.0, **f):
    """Pam to the waist. hands: offsets from the middle of the head, in r."""
    q = lambda v: mt(v, lit); lw = r * .115; ink = mink(lit); a = ((x - r * .95, y + r * 1.90), (x + r * .95, y + r * 1.90)); hands = hands or ((-1.05, 3.4), (1.05, 3.4)); H_ = [(x + h[0] * r, y + h[1] * r) if h else None for h in hands]
    for i in (0, 1):
        if H_[i] and not front[i]: sleeve(c, a[i], H_[i], r, bends[i], q('35508E'), q('E9E2D4'))
    B = [('M', x - r * 1.36, y + r * 9), ('C', x - r * 1.42, y + r * 1.9, x - r * 1.12, y + r * 1.22, x, y + r * 1.06), ('C', x + r * 1.12, y + r * 1.22, x + r * 1.42, y + r * 1.9, x + r * 1.36, y + r * 9), 'Z']; path(c, *B); fill_stroke(c, q('35508E'), lw, ink); c.save(); path(c, *B); c.clip()
    for k in (-1, 1): poly(c, [(x + k * r * .26, y + r * 1.0), (x + k * r * 1.02, y + r * 1.3), (x + k * r * 1.22, y + r * 9), (x + k * r * .06, y + r * 9), (x + k * r * .06, y + r * 2.0)]); fill_stroke(c, q(VESTP22), lw * .8, ink); c.rectangle(x + (r * .10 if k > 0 else -r * 1.3), y + r * 2.72, r * 1.2, r * .30); fillc(c, q('F4F6C8')); c.rectangle(x + (r * .10 if k > 0 else -r * 1.3), y + r * 4.3, r * 1.2, r * .30); fillc(c, q('F4F6C8'))
    c.restore(); rrect_(c, x + r * .34, y + r * 2.04, r * .66, r * .36, r * .06, q(PAPER), lw * .6, ink); text(c, 'PAM', x + r * .67, y + r * 2.31, r * .28, ink); rr(c, x - r * .58, y + r * .92, r * 1.16, r * .38, r * .18); fill_stroke(c, q('27406F'), lw * .9, ink)
    pamhead22(c, x, y, r, lit=lit, **f)
    for i in (0, 1):
        if H_[i] and front[i]: sleeve(c, a[i], H_[i], r, bends[i], q('35508E'), q('E9E2D4'))
def pamsmall22(c, x, y, s, t=0.0, feet=None, hands=None, lean=0.0, face=1, lit=1.0, lamp=0.0, tool=None, back=False, **f):
    """All of Pam, small. x, y: ground; s: height."""
    q = lambda v: mt(v, lit); ink = mink(lit); r = s * .155; w = s * .050; hip = (x - lean * s * .10, y - s * .34); sh = (hip[0] + math.sin(lean) * s * .26, hip[1] - math.cos(lean) * s * .26); hd = (sh[0] + math.sin(lean) * r, sh[1] - r * 1.02); feet = feet or ((-.085, 0), (.085, 0)); hands = hands or ((-.17, .20), (.17, .20))
    def arm(h): h = (sh[0] + h[0] * s, sh[1] + h[1] * s); a = (sh[0], sh[1] + s * .045); e = joint(*a, *h, s * .14, s * .14, face); limb(c, [a, e, h], w * 1.85, ink); limb(c, [a, e, h], w * 1.05, q('35508E')); c.new_path(); c.arc(*h, w * .78, 0, 2 * math.pi); fill_stroke(c, q('E9E2D4'), w * .42, ink); return h
    h0 = arm(hands[0])
    for fx, fy in feet: g = (x + fx * s, y + fy * s - s * .02); k = joint(*hip, *g, s * .175, s * .175, -face); limb(c, [hip, k, g], w * 1.8, ink); limb(c, [hip, k, g], w * 1.0, q('35508E')); c.save(); c.translate(g[0] + face * s * .018, g[1]); rr(c, -s * .052, -s * .034, s * .115, s * .060, s * .022); fill_stroke(c, q('5A3A32'), w * .42, ink); c.restore()
    limb(c, [(hip[0], hip[1] - s * .01), (sh[0], sh[1] + s * .055)], s * .205, ink); limb(c, [(hip[0], hip[1] - s * .01), (sh[0], sh[1] + s * .055)], s * .160, q(VESTP22)); m = (lerp(hip[0], sh[0], .4), lerp(hip[1], sh[1], .4)); limb(c, [(m[0] - s * .060, m[1]), (m[0] + s * .060, m[1])], s * .038, q('F4F6C8'))
    pamhead22(c, hd[0], hd[1], r, lit=lit, lamp=lamp, **f); h1 = arm(hands[1])
    if tool: tool(c, *h1)
    return dict(head=hd, hand=h1)
def sniffer22(c, x, y, s, t=0.0, wand=(-.9, -.9), read='0', face=None, sniff=0.0, lit=1.0, rot=0.0):
    """The machine: a yellow box with a screen, and a hose with a little nose on its end. x, y: middle of the box; s: its height; wand: where the nose is, in s; read: words on the screen, or face: 'ok' / 'phew'."""
    q = lambda v: mt(v, lit); ink = mink(lit); lw = s * .045; nx, ny = x + wand[0] * s, y + wand[1] * s; c.new_path(); c.move_to(x - s * .12, y - s * .42); c.curve_to(x - s * .10, y - s * .95, nx + s * .55, ny + s * .35, nx + s * .10, ny); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*ink); c.set_line_width(s * .115); c.stroke_preserve(); c.set_source_rgb(*q('5A5F96')); c.set_line_width(s * .050); c.stroke()
    c.save(); c.translate(x, y); c.rotate(rot); rrect_(c, -s * .40, -s * .5, s * .80, s, s * .12, q('FFCB3A'), lw, ink); rrect_(c, -s * .30, -s * .38, s * .60, s * .42, s * .05, q('163A2E'), lw * .8, ink)
    if face:
        g = rgb('8DF59A') if face == 'ok' else rgb('FFB25A')
        for k in (-1, 1): (line(c, [(k * s * .11 - s * .035, -s * .26), (k * s * .11 + s * .035, -s * .19)], lw * .8, g), line(c, [(k * s * .11 - s * .035, -s * .19), (k * s * .11 + s * .035, -s * .26)], lw * .8, g)) if face != 'ok' else (c.new_path(), c.arc(k * s * .11, -s * .22, s * .030, 0, 2 * math.pi), fillc(c, g))
        c.new_path(); (c.arc(0, -s * .13, s * .07, math.pi * .15, math.pi * .85) if face == 'ok' else c.arc(0, -s * .04, s * .07, math.pi * 1.15, math.pi * 1.85)); c.set_source_rgb(*g); c.set_line_width(lw * .8); c.stroke()
    else: text(c, read, 0, -s * .10, s * (.26 if len(read) < 3 else .17), rgb('8DF59A'))
    [(c.new_path(), c.arc((i - 1) * s * .20, s * .22, s * .065, 0, 2 * math.pi), fill_stroke(c, q(('E5484F', 'F4F1FF', '39C46D')[i]), lw * .7, ink)) for i in range(3)]; c.restore()
    k = 1 + .10 * sniff * abs(sm22(t, 16)); c.save(); c.translate(nx, ny); c.scale(k, k); path(c, ('M', s * .12, -s * .16), ('C', -s * .02, -s * .18, -s * .20, -s * .06, -s * .24, s * .04), ('C', -s * .26, s * .14, -s * .14, s * .18, -s * .06, s * .15), ('C', 0, s * .20, s * .10, s * .16, s * .13, s * .08), 'Z'); fill_stroke(c, q('F29BB0'), lw * .9, ink); oval(c, -s * .13, s * .09, s * .032, s * .022, .2); fillc(c, ink); oval(c, -s * .02, s * .105, s * .032, s * .022, -.2); fillc(c, ink); c.restore()
    return nx, ny
def van22(c, x, y, s, t=0.0, lit=.8, beacon=1.0, face=1, load=1.0):
    """The van of the gas company, from the side. x, y: ground in the middle; s: length."""
    q = lambda v: mt(v, lit); ink = mink(lit); lw = .016; c.save(); c.translate(x, y); c.scale(s * face, s); b = .5 + .5 * math.sin(t * 9)
    if beacon > .02: glow(c, .02, -.60, .55, rgb('FFB02E'), (.35 + .6 * b) * beacon)
    path(c, ('M', -.48, -.10), ('L', -.48, -.50), ('C', -.48, -.545, -.46, -.56, -.42, -.56), ('L', .16, -.56), ('C', .22, -.56, .25, -.53, .29, -.44), ('L', .335, -.335), ('L', .45, -.30), ('C', .485, -.285, .495, -.26, .495, -.22), ('L', .495, -.10), 'Z'); fill_stroke(c, q('F4F2FA'), lw, ink); c.rectangle(-.475, -.235, .965, .075); fillc(c, q('FF7A3C')); path(c, ('M', .11, -.50), ('L', .175, -.50), ('C', .20, -.50, .215, -.485, .23, -.45), ('L', .275, -.335), ('L', .11, -.335), 'Z'); fill_stroke(c, q('2A3468'), lw * .8, ink); line(c, [(.07, -.54), (.07, -.11)], lw * .6, ink)
    c.save(); c.scale(face, 1); text(c, 'GAS CO.', -.21 * face, -.335, .115, q('35508E')); c.restore(); flame = [('M', -.415, -.33), ('C', -.45, -.37, -.43, -.42, -.405, -.45), ('C', -.40, -.42, -.375, -.41, -.375, -.37), ('C', -.375, -.345, -.39, -.33, -.415, -.33), 'Z']
    rrect_(c, -.02, -.615, .09, .06, .02, mix(q('C96A00'), rgb('FFD45A'), b * beacon), lw * .8, ink); rrect_(c, .455, -.255, .045, .06, .015, mix(q('8E97C4'), rgb('FFF3B8'), beacon), lw * .7, ink); glow(c, .49, -.225, .22, SUN_L, .8 * beacon)
    for wx in (-.29, .30): c.new_path(); c.arc(wx, -.085, .100, 0, 2 * math.pi); fillc(c, ink); c.new_path(); c.arc(wx, -.080, .080, 0, 2 * math.pi); fill_stroke(c, q('2A2C52'), lw * .8, ink); c.new_path(); c.arc(wx, -.080, .036, 0, 2 * math.pi); fill_stroke(c, q('C9D0EE'), lw * .7, ink)
    if load > .02: path(c, ('M', -.47, -.55), ('C', -.44, -.60, -.30, -.605, -.15, -.60), ('C', 0, -.595, .12, -.60, .19, -.555), 'Z'); fill_stroke(c, mt('F4F7FF', max(lit, .6)), lw * .8, ink)
    c.restore()

# ---------------- places seen once ----------------
def stairsdown22(c, t, dark=0.0, him=None, lit=.55):
    """From the kitchen door down the cellar stairs. him(c): drawn at the foot, 540, 1010, about 210 high."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.set_source_rgb(*q('2E3468')); c.paint(); poly(c, [(-60, 2000), (-60, 0), (330, 640), (330, 1080)]); fill_stroke(c, q('444B8C'), 13, ink); poly(c, [(W + 60, 2000), (W + 60, 0), (750, 640), (750, 1080)]); fill_stroke(c, q('3B417E'), 13, ink); poly(c, [(-60, -60), (W + 60, -60), (750, 640), (330, 640)]); fill_stroke(c, q('5E4650'), 13, ink)
    c.rectangle(330, 640, 420, 440); fill_stroke(c, q('262B5C'), 13, ink); soft(c, 540, 900, 260, 300, q('6A74C8'), .35)
    if him: him(c)
    n = 9
    for i in range(n):
        a, b = (i / n) ** 1.7, ((i + 1) / n) ** 1.7; y0, y1 = lerp(1060, 1980, a), lerp(1060, 1980, b); w0, w1 = lerp(200, 640, a), lerp(200, 640, b); poly(c, [(540 - w0, y0), (540 + w0, y0), (540 + w1, y1), (540 - w1, y1)]); fill_stroke(c, q('9A6A50'), 11, ink); poly(c, [(540 - w1, y1 - (y1 - y0) * .30), (540 + w1, y1 - (y1 - y0) * .30), (540 + w1, y1), (540 - w1, y1)]); fill_stroke(c, q('6E4A40'), 9, ink)
    for k in (-1, 1): line(c, [(540 + k * 205, 900), (540 + k * 720, 1500)], 34, ink); line(c, [(540 + k * 205, 900), (540 + k * 720, 1500)], 18, q('C08A5E'))
    if dark > .01: c.push_group(); c.set_source_rgba(.02, .02, .08, dark); c.paint(); c.set_operator(cairo.OPERATOR_DEST_OUT); soft(c, 540, 950, 210, 190, (0, 0, 0), .9); c.set_operator(cairo.OPERATOR_OVER); g = c.pop_group(); c.set_source(g); c.paint()
def stairsup22(c, t, door=1.0, lit=.42):
    """From below: the way out, a door with light around it."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.set_source_rgb(*q('2A2F60')); c.paint(); poly(c, [(-60, 2000), (-60, -60), (400, 470), (400, 900)]); fill_stroke(c, q('454C90'), 13, ink); poly(c, [(W + 60, 2000), (W + 60, -60), (680, 470), (680, 900)]); fill_stroke(c, q('3A407E'), 13, ink); poly(c, [(-60, -60), (W + 60, -60), (680, 470), (400, 470)]); fill_stroke(c, q('5E4650'), 13, ink)
    c.rectangle(400, 470, 280, 430); fill_stroke(c, q('3A4080'), 13, ink); glow(c, 540, 700, 620, rgb('FFC46A'), .55 * door); c.rectangle(440, 520, 200, 380); fill_stroke(c, mix(q('F2A33C'), rgb('FFE7A8'), door), 12, ink)
    n = 9
    for i in range(n):
        a, b = (i / n) ** 1.7, ((i + 1) / n) ** 1.7; y0, y1 = lerp(890, 1990, a), lerp(890, 1990, b); w0, w1 = lerp(150, 640, a), lerp(150, 640, b); m = lerp(y0, y1, .34); poly(c, [(540 - w0, y0), (540 + w0, y0), (540 + lerp(w0, w1, .34), m), (540 - lerp(w0, w1, .34), m)]); fill_stroke(c, mix(q('A87556'), rgb('FFC98A'), .55 * door * (1 - i / n)), 10, ink); poly(c, [(540 - lerp(w0, w1, .34), m), (540 + lerp(w0, w1, .34), m), (540 + w1, y1), (540 - w1, y1)]); fill_stroke(c, q('5E4038'), 10, ink)
_r22 = {}
def roofs22(c, t, sun=1.0, low=0.0, shade=1.0):
    """Over the roofs at sunrise. The street below is still blue. sun: how far it is up; low: moves the roofs down."""
    if 'sky' not in _r22:
        s, x = surface(W, H); vgrad(x, [(0, '4C5CC4'), (.30, 'B678BE'), (.52, 'FF9F86'), (.66, 'FFE3A2'), (1, 'FFF0C8')], 0, 1240); _r22['sky'] = s
        s, x = surface(1500, 1200, True); R = random.Random(9)
        for row, (y, a, col, k, lt) in enumerate(((196, 104, 'C79ABC', .62, .9), (330, 176, '8F7CC4', .46, .8), (560, 300, '5A5FB4', .30, .62))):
            X = -60 - 40 * row; j = 0; x.push_group()
            while X < 1560: j += 1; q = a * R.uniform(.90, 1.12); flat22(x, X, y + R.uniform(-.10, .10) * a, q, HC22[(j * 5 + row) % 6], lt, 1.0 if row == 2 else .5, 40 * row + j, 'F4F2FF'); X += q * R.uniform(1.02, 1.24)
            x.pop_group_to_source(); x.paint(); x.push_group()
            X = -60 - 40 * row; R2 = random.Random(9); x.rectangle(0, 0, 1500, 1200); x.set_source_rgb(*rgb(col)); x.fill(); g = x.pop_group(); x.set_operator(cairo.OPERATOR_ATOP); x.set_source(g); x.paint_with_alpha(k); x.set_operator(cairo.OPERATOR_OVER)
            lgrad(x, 0, y - 10, 0, y + 70, ((0, mix(rgb(col), (1, 1, 1), .55), 0), (.5, mix(rgb(col), (1, 1, 1), .55), 1), (1, mix(rgb(col), (1, 1, 1), .45), 1))); x.rectangle(0, y - 10, 1500, 1200 - y); x.fill()
        _r22['roofs'] = s
    blit(c, _r22['sky']); sy = lerp(1010, 760, sun); c.save(); c.rectangle(-300, -300, W + 600, 1290 + low); c.clip(); rays(c, 300, sy, t, .16 * sun, 16); sun_(c, 300, sy, 66, t, min(1, .3 + sun)); c.restore(); c.set_source_surface(_r22['roofs'], -200, 780 + low); c.get_source().set_extend(cairo.EXTEND_PAD); c.rectangle(-300, 780 + low, W + 600, 2400); c.fill()
def fromabove22(c, t, pam=None):
    """Down from his seat: his boots, the lid, a long green slope, and the street far below."""
    lgrad(c, 0, 250, 0, 1300, ((0, 'A9B0EA', 1), (1, '8F96DC', 1))); c.paint(); poly(c, [(300, -50), (760, -50), (840, 1200), (200, 1200)]); fillc(c, 'BCC2F2'); [line(c, [(x, -50), (x + (x - 530) * .25, 1200)], 9, rgb('8F96DC'), .5) for x in (440, 480, 590, 630)]
    for x, y, a, col in ((70, 470, 210, 'E6B75E'), (1010, 560, 230, 'E0787F'), (60, 830, 240, '9382CE'), (1040, 930, 240, '6FA9CC')): rr(c, x - a / 2 + 14, y - a / 2 + 18, a, a, 8); fillc(c, '5A60B0', .45); rrect_(c, x - a / 2, y - a / 2, a, a, 8, mt('F4F6FF', .92), 10, INK); line(c, [(x, y - a / 2), (x, y + a / 2)], 8, INK, .55); rrect_(c, x + a * .18, y - a * .30, a * .14, a * .14, 4, rgb('A35B56'), 7, INK)
    if pam: pam(c)
    P = [(540 + 760 * math.cos(math.pi + math.pi * i / 60) * (1 + (.012 if i % 2 else -.006)), 1560 + 720 * math.sin(math.pi + math.pi * i / 60) * (1 + (.014 if i % 2 else -.006))) for i in range(61)]; poly(c, P + [(1400, 2100), (-300, 2100)]); c.set_line_join(cairo.LINE_JOIN_ROUND); lgrad(c, 0, 840, 0, 1500, ((0, FUZZD22, 1), (.5, FUZZ22, 1), (1, FUZZL22, 1))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(15); c.stroke(); R = random.Random(3)
    for _ in range(70): v = R.random(); x = 540 + R.uniform(-1, 1) * (300 + 400 * v); y = 890 + 520 * v; k = 14 + 16 * v; line(c, [(x - k * .55, y - k * .7), (x, y), (x + k * .2, y - k)], 6, rgb(FUZZD22 if R.random() < .5 else FUZZL22), .7) if (x - 540) ** 2 / 740 ** 2 + (y - 1560) ** 2 / 700 ** 2 < .92 else None
def window22(c, t, fn, lit=.62):
    """A kitchen window from outside, with light in it. fn(c) draws behind the glass."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.set_source_rgb(*q('5FB3A6')); c.paint(); [line(c, [(-20, 100 + 78 * i), (W + 20, 100 + 78 * i)], 6, ink, .28) for i in range(26)]; x, y, w, h = 170, 420, 740, 740; glow(c, 540, 790, 900, SUN, .34); rrect_(c, x - 60, y - 60, w + 120, h + 120, 16, q('FFF3E0'), 17, ink); c.save(); c.rectangle(x, y, w, h); c.clip(); lgrad(c, 0, y, 0, y + h, ((0, 'FFE2A0', 1), (1, 'F2B46A', 1))); c.paint(); fn(c); c.restore()
    c.rectangle(x, y, w, h); c.set_source_rgb(*ink); c.set_line_width(16); c.stroke(); line(c, [(540, y), (540, y + 250)], 15, ink); line(c, [(x, y + 250), (x + w, y + 250)], 15, ink); poly(c, [(230, 640), (360, 440), (410, 440), (280, 640)]); fillc(c, (1, 1, 1), .22); sn = mt('F1F3FF', .85); path(c, ('M', x - 96, y + h + 100), ('C', x - 80, y + h + 20, x + 60, y + h + 26, x + 180, y + h + 34), ('C', x + 340, y + h + 6, x + 560, y + h + 40, x + 700, y + h + 18), ('C', x + 800, y + h + 10, x + 840, y + h + 50, x + 836, y + h + 100), 'Z'); fill_stroke(c, sn, 14, ink)
