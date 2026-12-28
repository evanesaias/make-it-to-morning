"""Set pieces for Night 40 (a guided tour for bison): bison from the side (`bison40`: standing, walking, lying, with a tail that can go up like a question mark), from the front (`front40`, and only the face, `bface40`), from above (`btop40`), with hats, glasses, cameras (`KIND40`: who is who), the old cow who leads the tour, the smallest one (`calf40`, `cface40`, `cfront40`), one meadow in five kinds of light (`meadow40`), the herd around it (`herd40`), a tent that one can look into (`tent40`), a hoof and a thumb that measure (`hoofup40`, `thumbup40`), signs, a phone that has been licked, a queue."""
from assets import *
from assets_moose import path, flip_x, mt, mink, rrect_
from assets_ice import lgrad, soft
from assets_ski import cross_, tick_
from assets_cave import soundword
from assets_sea import pill
from assets_poles import folk26, face26
from runstory import bow, carrier, heropack, RIB

def fd(a, b, k): return mix(rgb(a) if isinstance(a, str) else a, rgb(b) if isinstance(b, str) else b, clamp(k))
_c40 = {}
def once40(key, w, h, fn, alpha=True):
    if key not in _c40:
        if len(_c40) > 90: _c40.pop(next(iter(_c40)))
        s, c = surface(w, h, alpha); fn(c); _c40[key] = s
    return _c40[key]
def put40(c, s, x, y, a=1.0, z=1.0):
    c.save(); c.translate(x, y); (c.scale(z, z) if z != 1 else None); c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint() if a > .998 else c.paint_with_alpha(a); c.restore()

# ---------------- wool ----------------
def smooth40(P, n=8):
    """A closed line through all the points P, as many points."""
    m = len(P); out = []
    for i in range(m):
        a, b, d, e = P[i - 1], P[i], P[(i + 1) % m], P[(i + 2) % m]
        for j in range(n):
            u = j / n; u2, u3 = u * u, u * u * u
            out.append(tuple(.5 * (2 * b[k] + (d[k] - a[k]) * u + (2 * a[k] - 5 * b[k] + 4 * d[k] - e[k]) * u2 + (3 * b[k] - a[k] - 3 * d[k] + e[k]) * u3) for k in (0, 1)))
    return out
def wool40(c, P, lock=.10, amp=.035, seed=1, lean=.55, t=0.0, sway=0.0):
    """A closed outline of locks along the points P (clockwise on the picture). lock: how wide one is, amp: how far it stands out, lean: how much it hangs over to the next one."""
    Q = smooth40(P); R = random.Random(seed); L_ = [0.0]
    for a, b in zip(Q, Q[1:] + Q[:1]): L_.append(L_[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    N = max(6, int(L_[-1] / lock)); Q2 = Q + [Q[0]]
    def at(s):
        s = s % L_[-1]; i = 0
        lo, hi = 0, len(L_) - 1
        while hi - lo > 1:
            m = (lo + hi) // 2
            if L_[m] <= s: lo = m
            else: hi = m
        u = (s - L_[lo]) / max(1e-9, L_[hi] - L_[lo]); return tuple(lerp(Q2[lo][k], Q2[hi][k], u) for k in (0, 1))
    S = [(i + R.uniform(-.22, .22)) * L_[-1] / N for i in range(N)]; c.new_path(); p0 = at(S[0]); c.move_to(*p0)
    for i in range(N):
        s0, s1 = S[i], S[(i + 1) % N] + (L_[-1] if i == N - 1 else 0); a, b, m = at(s0), at(s1), at((s0 + s1) / 2); dx, dy = b[0] - a[0], b[1] - a[1]; d = max(1e-9, math.hypot(dx, dy)); nx, ny = dy / d, -dx / d; h = amp * R.uniform(.65, 1.25); le = lean + sway * math.sin(t * 2.3 + i * .8)
        tip = (m[0] + nx * h + dx * le * .5, m[1] + ny * h + dy * le * .5); c.curve_to(lerp(a[0], m[0], .35) + nx * h * .9, lerp(a[1], m[1], .35) + ny * h * .9, lerp(m[0], tip[0], .7) + nx * h * .3, lerp(m[1], tip[1], .7) + ny * h * .3, *tip); c.curve_to(lerp(tip[0], b[0], .5) - nx * h * .15, lerp(tip[1], b[1], .5) - ny * h * .15, b[0], b[1], b[0], b[1])
    c.close_path()
def strands40(c, S, w, col, a=.6):
    """Short curved lines in the wool: (x, y, dx, dy)."""
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*col, a); c.set_line_width(w); c.new_path()
    for x, y, dx, dy in S: c.move_to(x, y); c.curve_to(x + dx * .2 + dy * .25, y + dy * .4, x + dx * .7 + dy * .2, y + dy * .8, x + dx, y + dy)
    c.stroke()

# ---------------- who is who ----------------
HEAD, WOOL, CAPE, CAPEL, HIND, LEGD, HORN, MUZ = '4B2E26', '5E3A2C', '8C5B3B', 'B98654', '74492F', '3A251F', 'F0E2C4', '6B5048'
KIND40 = [      # tint of the wool, what they wear
 dict(tint=0.0, hat='sun', cam=1), dict(tint=.10, hat='visor', bino=1), dict(tint=-.08, hat=None, cam=1), dict(tint=.16, hat='cap', lei=0), dict(tint=-.04, hat='bucket', bino=1), dict(tint=.06, hat=None, shades=1), dict(tint=-.12, hat=None, fringe=1), dict(tint=.12, hat='sun2', cam=1), dict(tint=.02, hat=None, lei=1), dict(tint=-.06, hat='visor2')]
def tint40(col, k): q = rgb(col); return mix(q, rgb('F0B070'), k) if k > 0 else mix(q, rgb('1E1220'), -k)

def hat40(c, kind, lw, q, ink):
    """On top of a head whose horns stand at x -.8 and .8, brim at y 0. One unit is half a head."""
    fs = lambda col, k=1.0: fill_stroke(c, q(col), lw * k, ink)
    if kind in ('sun', 'sun2'):
        a, b = ('F7D98A', 'F0283C') if kind == 'sun' else ('F2F2EA', '3F8FE0'); oval(c, 0, .02, 1.18, .26); fs(a); path(c, ('M', -.58, .0), ('C', -.62, -.62, -.30, -.80, 0, -.80), ('C', .30, -.80, .62, -.62, .58, .0), ('C', .30, .10, -.30, .10, -.58, .0), 'Z'); fs(a); path(c, ('M', -.60, -.06), ('L', -.60, -.26), ('C', -.30, -.14, .30, -.14, .60, -.26), ('L', .60, -.06), ('C', .30, .06, -.30, .06, -.60, -.06), 'Z'); fs(b, .7)
    elif kind in ('visor', 'visor2'):
        a = '35B7A6' if kind == 'visor' else 'F2578A'; path(c, ('M', -.72, .04), ('C', -.60, -.36, .60, -.36, .72, .04), ('C', .40, -.12, -.40, -.12, -.72, .04), 'Z'); fs(a); path(c, ('M', -.70, .02), ('C', -.86, .28, .86, .28, .70, .02), ('C', .40, -.10, -.40, -.10, -.70, .02), 'Z'); fs(a)
    elif kind == 'cap': path(c, ('M', -.62, .02), ('C', -.66, -.58, -.34, -.74, 0, -.74), ('C', .34, -.74, .66, -.58, .62, .02), ('C', .30, .12, -.30, .12, -.62, .02), 'Z'); fs('5B7BE0'); path(c, ('M', -.52, .02), ('C', -.60, .30, .60, .30, .52, .02), ('C', .30, .10, -.30, .10, -.52, .02), 'Z'); fs('4463C6')
    elif kind == 'bucket': path(c, ('M', -.52, -.58), ('C', -.30, -.70, .30, -.70, .52, -.58), ('L', .62, -.10), ('L', .92, .20), ('C', .40, .32, -.40, .32, -.92, .20), ('L', -.62, -.10), 'Z'); fs('8FBF5A'); line(c, [(-.62, -.10), (-.2, -.02), (.2, -.02), (.62, -.10)], lw * .6, ink)
def cam40(c, x, y, s, q, ink, lw, flash=0.0):
    """A camera on a strap."""
    rr(c, x - s, y - s * .62, 2 * s, 1.3 * s, s * .22); fill_stroke(c, q('3A3F5E'), lw, ink); rr(c, x - s * .8, y - s * .92, s * .6, s * .34, s * .1); fill_stroke(c, q('5A6088'), lw * .8, ink); oval(c, x + s * .1, y + s * .04, s * .46, s * .46); fill_stroke(c, q('8E97C4'), lw, ink); oval(c, x + s * .1, y + s * .04, s * .22, s * .22); fillc(c, ink); (glow(c, x - s * .5, y - s * .8, s * 5, (1, 1, 1), flash) if flash > .02 else None)

# ---------------- from the front ----------------
def beye40(c, x, y, r, look=(0, 0), lid=.45, blink=0.0, lit=1.0, brow=0.0, side=1, spark=0.0, skin=None, wide=0.0):
    """One eye. lid: 0 wide awake, 1 shut."""
    ink = mink(lit); r = r * (1 + .22 * wide); lid = lid * (1 - wide)
    if blink > .5: c.new_path(); c.arc(x, y - r * .30, r * 1.02, .14 * math.pi, .86 * math.pi); c.set_source_rgb(*ink); c.set_line_width(r * .34); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); return
    oval(c, x, y, r, r * 1.10); fill_stroke(c, mt('FFFBF0', max(.62, lit)), r * .26, ink); px, py = x + look[0] * r * .40, y + look[1] * r * .42 + r * .10; oval(c, px, py, r * .54, r * .60); fillc(c, mix((.03, .02, .05), INK, .4)); oval(c, px + r * .20, py - r * .24, r * (.17 + .06 * spark), r * (.18 + .06 * spark)); fillc(c, (1, 1, 1)); (oval(c, px - r * .20, py + r * .20, r * .10 * spark, r * .10 * spark), fillc(c, (1, 1, 1))) if spark > .02 else None
    if lid > .03:
        c.save(); oval(c, x, y, r * 1.14, r * 1.24); c.clip(); a = side * brow * .34; ly = y - r * 1.10 + 2.2 * r * lid; poly(c, [(x - 2 * r, ly - 2 * r * a * side - 3 * r), (x + 2 * r, ly - 3 * r), (x + 2 * r, ly + side * a * r * side), (x - 2 * r, ly - side * a * r * side)]); fillc(c, skin or mt(HEAD, lit)); line(c, [(x - 1.3 * r, ly - side * a * r * side * .65), (x + 1.3 * r, ly + side * a * r * side * .65)], r * .26, ink); c.restore(); oval(c, x, y, r, r * 1.10); c.set_source_rgb(*ink); c.set_line_width(r * .26); c.stroke()
def horn40(c, k, lw, q, ink, bent=0.0):
    """A short horn, one unit is half a head. k: side. bent: the old cow has one that has seen a tree."""
    c.save(); c.translate(k * .66, -.62); c.rotate(k * .95 * bent); P = [('M', -.02, .16), ('C', .30, .14, .66, .00, .74, -.36), ('C', .80, -.58, .74, -.74, .62, -.86), ('C', .60, -.60, .44, -.36, .02, -.26), 'Z']; path(c, *flip_x(P, k)); fill_stroke(c, q(HORN), lw, ink); path(c, *flip_x([('M', .56, -.30), ('C', .66, -.44, .70, -.64, .62, -.86), ('C', .74, -.74, .80, -.58, .74, -.36), 'Z'], k)); fillc(c, q('8C7A66'), .75); path(c, *flip_x(P, k)); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke(); c.restore()
def bface40(c, x, y, r, t=0.0, look=(0, 0), lid=.45, blink=0.0, talk=0.0, tilt=0.0, brow=0.0, lit=1.0, kind=2, guide=False, wide=0.0, chew=0.0, mane=True, smile=0.0, ears=0.0, wink=0, hat=True, badge=True, steam=0.0, grass=0.0, turn=0.0):
    """Face to face. r: half the width of the head. guide: the old cow who leads the tour (grey nose, glasses, one bent horn, a card around her neck). wink: -1 or 1 shuts one eye."""
    K = KIND40[kind % len(KIND40)] if not guide else dict(tint=-.02); q = lambda v: mt(v, lit); z = K.get('tint', 0); Hd, Wo, Ca, CL = [mt(tint40(v, z), lit) for v in (HEAD, WOOL, CAPE, CAPEL)]; ink = mink(lit); lw = .075; fs = lambda col, k=1.0: fill_stroke(c, col, lw * k, ink)
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); br = .02 * math.sin(t * 1.9)
    if mane:      # the hump and the shoulders behind the head
        wool40(c, [(0, -1.92 - br), (.92, -1.70 - br), (1.62, -1.02), (1.92, -.02), (1.86, 1.10), (1.30, 2.10), (0, 2.42), (-1.30, 2.10), (-1.86, 1.10), (-1.92, -.02), (-1.62, -1.02), (-.92, -1.70 - br)], .36, .13, 5, .5); fs(Ca); c.save(); wool40(c, [(0, -1.92 - br), (.92, -1.70 - br), (1.62, -1.02), (1.92, -.02), (1.86, 1.10), (1.30, 2.10), (0, 2.42), (-1.30, 2.10), (-1.86, 1.10), (-1.92, -.02), (-1.62, -1.02), (-.92, -1.70 - br)], .36, .13, 5, .5); c.clip(); soft(c, 0, -1.7, 1.5, .8, CL, .85); soft(c, 0, 1.6, 1.8, 1.3, Hd, .75); R = random.Random(3); strands40(c, [(R.uniform(-1.7, 1.7), R.uniform(-1.7, 1.6), R.uniform(-.06, .06), R.uniform(.16, .30)) for _ in range(46)], .045, mix(Ca, ink, .45), .55); c.restore()
    if guide or K.get('cam') or K.get('bino') or K.get('lei'):      # what hangs around the neck
        if K.get('lei'): [(oval(c, 1.30 * math.cos(a), 1.15 + .95 * math.sin(a), .19, .19), fs(q(('F2578A', 'FFD24A', 'FFFFFF')[i % 3]), .7)) for i, a in enumerate([math.pi * (.02 + .96 * j / 12) for j in range(13)])]
        else: c.new_path(); c.move_to(-.70, -.10); c.curve_to(-1.36, .70, -.86, 2.05, 0, 2.50); c.curve_to(.86, 2.05, 1.36, .70, .70, -.10); c.set_source_rgb(*ink); c.set_line_width(.19); c.stroke_preserve(); c.set_source_rgb(*q('F2C53D' if guide else '3FA7C8')); c.set_line_width(.09); c.stroke()
    for k in (-1, 1):      # ears
        c.save(); c.translate(k * .92, -.30); c.rotate(k * (.30 + .5 * ears + .05 * math.sin(t * 4 + 2 * k) * (1 if int(t * .7 + k) % 3 == 0 else .2))); path(c, *flip_x([('M', -.05, -.17), ('C', .25, -.32, .55, -.22, .70, .06), ('C', .50, .26, .18, .28, -.05, .16), 'Z'], k)); fs(Wo); path(c, *flip_x([('M', .10, -.06), ('C', .28, -.14, .42, -.08, .52, .06), ('C', .38, .14, .22, .14, .10, .08), 'Z'], k)); fillc(c, q('B0776A'), .8); c.restore()
    for k in (-1, 1): horn40(c, k, lw, q, ink, .85 if guide and k > 0 else 0)
    by = 2.55 + .03 * math.sin(t * 2.4)      # the beard
    wool40(c, [(-.52, 1.12), (-.30, 1.0), (.30, 1.0), (.52, 1.12), (.46, 1.70), (.24, 2.22), (.02 + .10 * math.sin(t * 1.7), by), (-.24, 2.22), (-.46, 1.70)], .20, .07, 8, .6); fs(mix(Hd, q('B9B2B6'), .55) if guide else Hd)
    m = .10 * talk + .05 * abs(math.sin(chew)); dx = .10 * math.sin(chew)
    path(c, ('M', -.42 + dx, 1.12), ('C', -.44 + dx, 1.52 + m * 1.6, -.2 + dx, 1.66 + m * 2.2, dx, 1.66 + m * 2.2), ('C', .2 + dx, 1.66 + m * 2.2, .44 + dx, 1.52 + m * 1.6, .42 + dx, 1.12), 'Z'); fs(mix(q(MUZ), Hd, .4))
    if talk > .05: oval(c, 0, 1.42 + .05 * talk, .24, .05 + .13 * talk); fillc(c, q('4A1620'))
    face = [('M', 0, -.98), ('C', .56, -.98, .92, -.66, .92, -.22), ('C', .92, .12, .74, .42, .62, .70), ('C', .56, .92, .66, 1.02, .60, 1.20), ('C', .52, 1.42, .24, 1.46, 0, 1.46), ('C', -.24, 1.46, -.52, 1.42, -.60, 1.20), ('C', -.66, 1.02, -.56, .92, -.62, .70), ('C', -.74, .42, -.92, .12, -.92, -.22), ('C', -.92, -.66, -.56, -.98, 0, -.98), 'Z']
    path(c, *face); fs(Hd); c.save(); path(c, *face); c.clip(); soft(c, 0, .30, .42, .75, mix(Hd, q('8A5A48'), .7), .55); path(c, ('M', -.9, .98), ('C', -.4, .72, .4, .72, .9, .98), ('L', .9, 1.7), ('L', -.9, 1.7), 'Z'); fillc(c, q('8E8A92') if guide else mix(q(MUZ), q('9A7A6A'), .35)); c.restore(); path(c, *face); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    for k in (-1, 1): c.save(); c.translate(k * .29, 1.04); c.rotate(k * .5); oval(c, 0, 0, .12, .085 + .03 * steam); fillc(c, ink); c.restore()
    c.new_path(); c.move_to(-.26, 1.33); c.curve_to(-.12, 1.33 + .10 * smile, .12, 1.33 + .10 * smile, .26, 1.33); c.set_source_rgb(*ink); c.set_line_width(lw * .8); (c.stroke() if talk <= .05 else c.new_path())
    for k in (-1, 1): beye40(c, k * .47, .05, .205, look, lid if k * wink <= 0 else 1.0, 1.0 if blink > .5 or k * wink > 0 else 0.0, lit, brow, k, 0.0, mix(Hd, q('8A5A48'), .22), wide)
    wool40(c, [(-.86, -.42), (-.98, -.86), (-.62, -1.34), (0, -1.50), (.62, -1.34), (.98, -.86), (.86, -.42), (.42, -.20), (0, -.10 if not K.get('fringe') else .20), (-.42, -.20)], .22, .085, 11, .55); fs(mix(Wo, q('A9A2A6'), .30) if guide else Wo); R = random.Random(7); strands40(c, [(R.uniform(-.72, .72), R.uniform(-1.25, -.52), R.uniform(-.05, .05), R.uniform(.12, .24)) for _ in range(18)], .045, mix(Wo, ink, .5), .55)
    if K.get('fringe'): wool40(c, [(-.80, -.42), (-.4, -.62), (0, -.66), (.4, -.62), (.80, -.42), (.74, .10), (.38, .30), (0, .26), (-.38, .30), (-.74, .10)], .20, .09, 12, .4); fs(Wo, .8)
    if guide:
        for k in (-1, 1): oval(c, k * .47, .13, .33, .30); c.set_source_rgba(.80, .92, 1, .16); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(.105); c.stroke_preserve(); c.set_source_rgb(*q('F2C53D')); c.set_line_width(.052); c.stroke()
        for w_, col in ((.105, ink), (.052, q('F2C53D'))): c.new_path(); c.move_to(-.15, .10); c.curve_to(-.06, .02, .06, .02, .15, .10); c.set_source_rgb(*col); c.set_line_width(w_); c.stroke()
        if badge: c.save(); c.translate(0, 2.92); c.rotate(.05 * math.sin(t * 2.1)); rr(c, -.62, -.46, 1.24, .84, .10); fs(q('FFF6E9')); rr(c, -.62, -.46, 1.24, .30, .10); fs(q('2BB5A8'), .8); text(c, 'TOUR', 0, -.235, .24, q('FFF6E9')); text(c, 'GUIDE', 0, .22, .36, ink); c.restore()
    elif K.get('cam'): cam40(c, 0, 2.66, .46, q, ink, .07)
    elif K.get('bino'): [(rr(c, k * .24 - .22, 2.34, .44, .72, .14), fs(q('3A3F5E'), .9), oval(c, k * .24, 3.02, .24, .10), fs(q('9FD8FF'), .7)) for k in (-1, 1)]
    if K.get('shades'): [(rr(c, k * .46 - .35, -.18, .70, .44, .17), fillc(c, ink), line(c, [(k * .46 - .16, -.06), (k * .46 + .02, .12)], .05, (1, 1, 1), .5)) for k in (-1, 1)]; line(c, [(-.12, -.06), (.12, -.06)], .10, ink)
    if hat and K.get('hat'): c.save(); c.translate(0, -1.06); c.rotate(-.05); hat40(c, K['hat'], lw, q, ink); c.restore()
    if grass > .01: [line(c, [(dx * .3 + .1, 1.36), (.35 + .2 * i + dx, 1.30 - .12 * i + .05 * math.sin(t * 7 + i)), (.55 + .14 * i + dx, 1.52 - .16 * i)], .05, q('7FC35A')) for i in range(3)]
    if steam > .01:
        for k in (-1, 1):
            for i in range(5): v = (t * .8 + i / 5) % 1; puff(c, k * (.32 + .70 * v), 1.10 + .60 * v - .3 * v * v, .07 + .26 * v, (.90, .94, 1), .5 * steam * (1 - v) * min(1, v * 6))
    c.restore()
def front40(c, x, y, s, t=0.0, lit=1.0, kind=2, guide=False, step=0.0, shake_=0.0, hoof=0.0, shadow=True, **f):
    """The whole animal, face to us. x, y: the ground between its feet; s: the height of its hump. hoof: 0 to 1, it lifts one front hoof."""
    K = KIND40[kind % len(KIND40)] if not guide else dict(tint=-.02); Ca, Hd, Lg = [mt(tint40(v, K.get('tint', 0)), lit) for v in (CAPE, HEAD, LEGD)]; ink = mink(lit); lw = s * .017; r = s * .205
    if shadow: soft(c, x, y + s * .01, s * .46, s * .055, (0, .01, .05), .55)
    for k in (-1, 1):      # hind legs, further away
        line(c, [(x + k * s * .20, y - s * .42), (x + k * s * .19, y - s * .06)], s * .085 + 2 * lw, ink); line(c, [(x + k * s * .20, y - s * .42), (x + k * s * .19, y - s * .06)], s * .085, mix(Lg, ink, .3))
    for k in (-1, 1):
        if k > 0 and hoof > .03: continue
        a, b = (x + k * s * .155, y - s * .40), (x + k * s * .150, y - s * .03 - s * .03 * max(0, k * math.sin(step)))
        line(c, [a, b], s * .085 + 2 * lw, ink); line(c, [a, b], s * .085, Lg); c.save(); c.translate(*b); [(rr(c, d * s * .034 - s * .033, -s * .030, s * .066, s * .060, s * .022), fill_stroke(c, mt('241A1C', lit), lw * .8, ink)) for d in (-1, 1)]; c.restore()
        wool40(c, [(a[0] - s * .10, a[1] - s * .12), (a[0] + s * .10, a[1] - s * .12), (a[0] + s * .095, a[1] + s * .06), (lerp(a[0], b[0], .5) + s * .02, lerp(a[1], b[1], .5) + s * .06), (a[0] - s * .085, a[1] + s * .07)], s * .06, s * .022, 4 + k, .6); fill_stroke(c, mix(Ca, Hd, .55), lw, ink)
    bface40(c, x + shake_, y - s * (.62 - .02 * math.sin(t * 1.9)), r, t, lit=lit, kind=kind, guide=guide, **f)
    if hoof > .03: hoofarm40(c, (x + s * .20, y - s * .22), (x + s * lerp(.24, .400, hoof), y - s * lerp(.10, .30, hoof)), (x + s * lerp(.16, .300, hoof), y - s * lerp(.04, .66, hoof)), s, lit, K.get('tint', 0))
def hoofarm40(c, a, e, h, s, lit=1.0, tint=0.0):
    """A front leg that is held up: shoulder, knee, hoof."""
    ink = mink(lit); lw = s * .017; Lg = mt(tint40(LEGD, tint), lit); d = math.atan2(h[1] - e[1], h[0] - e[0]) + math.pi / 2; line(c, [a, e, h], s * .085 + 2 * lw, ink); line(c, [a, e, h], s * .085, mix(Lg, (1, 1, 1), .07)); c.save(); c.translate(*h); c.rotate(d); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for k in (-1, 1): path(c, *flip_x([('M', s * .003, s * .035), ('C', s * .003, -s * .02, s * .006, -s * .065, s * .022, -s * .080), ('C', s * .055, -s * .088, s * .080, -s * .040, s * .072, s * .015), ('C', s * .068, s * .042, s * .040, s * .050, s * .003, s * .035), 'Z'], k)); fill_stroke(c, mt('2C2024', lit), lw * .9, ink)
    wool40(c, [(-s * .062, s * .030), (0, s * .018), (s * .062, s * .030), (s * .058, s * .075), (0, s * .088), (-s * .058, s * .075)], s * .030, s * .012, 5, .5); fill_stroke(c, mt(tint40(WOOL, tint), lit), lw * .9, ink); c.restore()

# ---------------- from the side ----------------
TAIL0 = [(-.690, -.660), (-.735, -.610), (-.758, -.545), (-.765, -.475), (-.762, -.410), (-.758, -.355), (-.752, -.300)]
TAILQ = [(-.690, -.690), (-.688, -.790), (-.628, -.885), (-.560, -.985), (-.592, -1.100), (-.705, -1.130), (-.800, -1.060)]
def tail40(c, k, t, lit, Hi, lw, ink, dot=0.0, big=1.0):
    """k: 0 it hangs, 1 it stands up and is a question mark. dot: 0 to 1, the dot of it."""
    sw = .030 * math.sin(t * 2.6) * (1 - clamp(k)); P = [(lerp(a[0], b[0], k) + sw * i / 3, lerp(a[1], b[1], k) + .04 * math.sin(clamp(k) * math.pi) * i * -.3) for i, (a, b) in enumerate(zip(TAIL0, TAILQ))]; Q = smooth40(P + [P[-1]], 6)[:-10]; w = .052 * big
    line(c, Q, w + 2 * lw, ink); line(c, Q, w, Hi); X, Y = P[-1]; a = math.atan2(P[-1][1] - P[-2][1], P[-1][0] - P[-2][0]); c.save(); c.translate(X, Y); c.rotate(a); L_ = .150 * big; wool40(c, [(-.05, -.035), (.04, -.055), (L_ * .8, -.030), (L_ * 1.15, .0), (L_ * .8, .030), (.04, .055), (-.05, .035)], .045, .016, 3, .7); fill_stroke(c, mix(Hi, ink, .55), lw, ink); c.restore()
def bison40(c, x, y, s, t=0.0, face=1, lit=1.0, kind=2, guide=False, ph=None, tail=0.0, nod=0.0, look=(0, 0), lid=.45, blink=0.0, talk=0.0, stride=.15, lying=False, shadow=True, dot=0.0, brow=0.0, chew=0.0, hat=True, wide=0.0, paw=0.0, rim=None, scarf=None, legs=True):
    """From the side, facing right. x, y: the ground under it; s: the height of its hump. ph: where it is in its step (None: it stands). tail: see tail40. nod: 0 the head hangs the way it does, 1 down in the grass, -1 up."""
    K = KIND40[kind % len(KIND40)] if not guide else dict(tint=-.02); z = K.get('tint', 0); q = lambda v: mt(v, lit); Hd, Wo, Ca, CL, Hi, Lg = [mt(tint40(v, z), lit) for v in (HEAD, WOOL, CAPE, CAPEL, HIND, LEGD)]; ink = mink(lit); lw = .017; fs = lambda col, k=1.0: fill_stroke(c, col, lw * k, ink)
    c.save(); c.translate(x, y); c.scale(face * s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); (soft(c, 0, .01, .80, .055, (0, .01, .05), .50) if shadow else None); bob = .012 * math.sin((ph or 0) * 2) if ph is not None else .004 * math.sin(t * 1.9); c.translate(0, bob + (.24 if lying else 0))
    def leg(hx, hy, p, far, hind):
        a = (ph + p) if ph is not None else None; fx = hx + (stride * math.cos(a) if a is not None else (.015 if not far else .06)); fy = -bob - .035 - (.09 * max(0, math.sin(a)) if a is not None else 0); kn = joint(hx, hy, fx, fy, .20, .20, 1 if hind else -1); col = mix(Lg, ink, .25) if far else Lg; line(c, [(hx, hy), kn, (fx, fy)], .072 + 2 * lw, ink); line(c, [(hx, hy), kn, (fx, fy)], .072, col); path(c, ('M', fx - .045, fy - .025), ('L', fx + .045, fy - .025), ('L', fx + .068, fy + .035), ('L', fx - .050, fy + .035), 'Z'); fs(q('241A1C'), .9); return kn
    if not lying and legs: leg(-.48, -.40, math.pi, True, True); leg(.26, -.38, .15, True, False)
    tail40(c, tail, t, lit, Hi, lw, ink, dot)
    hind = [('M', -.700, -.590), ('C', -.725, -.735, -.610, -.775, -.470, -.775), ('C', -.250, -.780, -.060, -.830, .080, -.900), ('L', .220, -.240), ('C', .020, -.225, -.200, -.265, -.360, -.295), ('C', -.460, -.300, -.520, -.250, -.600, -.285), ('C', -.690, -.340, -.690, -.470, -.700, -.590), 'Z']
    if not lying and legs: line(c, [(-.56, -.47), (-.56, -.36)], .20 + 2 * lw, ink)
    path(c, *hind); fs(Hi); c.save(); path(c, *hind); c.clip(); soft(c, -.35, -.80, .50, .16, CL, .45); soft(c, -.30, -.24, .55, .14, Hd, .60); c.restore()
    if not lying and legs: leg(-.58, -.42, 0, False, True); path(c, ('M', -.690, -.500), ('C', -.690, -.330, -.640, -.270, -.560, -.260), ('C', -.490, -.270, -.460, -.360, -.470, -.480), 'Z'); fillc(c, Hi)
    def cape(): wool40(c, [(-.085, -.600), (-.060, -.810), (.060, -.965), (.215, -1.020), (.370, -.975), (.500, -.850), (.590, -.660), (.560, -.450), (.465, -.290), (.330, -.205), (.180, -.180), (.060, -.235), (-.030, -.390)], .085, .030, 6, .55)
    if not lying and legs:
        kn = leg(.155, -.36, math.pi + .15, False, False); wool40(c, [(.060, -.420), (.260, -.420), (.265, -.260), (kn[0] + .055, kn[1] + .02), (kn[0] - .055, kn[1] + .02), (.070, -.250)], .06, .022, 4, .6); fs(Wo)
    cape(); fs(Ca); c.save(); cape(); c.clip(); soft(c, .20, -1.0, .36, .17, CL, .95); soft(c, .40, -.30, .42, .26, Hd, .80); R = random.Random(9); strands40(c, [(R.uniform(-.03, .52), R.uniform(-.93, -.28), R.uniform(-.02, .02), R.uniform(.04, .085)) for _ in range(30)], .012, mix(Ca, ink, .45), .55); c.restore()
    if scarf: scarf(c)
    c.save(); c.translate(.470, -.640); c.rotate(.05 + .55 * nod + .02 * math.sin(t * 1.5) + (.05 * math.sin((ph or 0) * 2) if ph is not None else 0)); m = .035 * talk + .018 * abs(math.sin(chew))
    wool40(c, [(.080, .185), (.150, .160), (.265, .275), (.245, .345), (.190, .470 + .01 * math.sin(t * 2)), (.120, .430), (.075, .310)], .055, .018, 8, .6); fs(mix(Hd, q('B9B2B6'), .55) if guide else Hd)      # beard
    path(c, ('M', .160, .200), ('C', .200, .330 + m, .290, .360 + m, .350, .320 + m), ('L', .360, .200), 'Z'); fs(mix(q(MUZ), Hd, .45), .8)
    hd = [('M', -.060, -.050), ('C', -.050, -.180, .080, -.230, .190, -.170), ('C', .270, -.110, .315, .010, .350, .110), ('C', .385, .170, .410, .210, .400, .260), ('C', .385, .310, .300, .315, .240, .285), ('C', .160, .250, .020, .240, -.040, .140), 'Z']; path(c, *hd); fs(Hd); c.save(); path(c, *hd); c.clip(); path(c, ('M', .310, .100), ('C', .270, .180, .280, .260, .300, .340), ('L', .5, .34), ('L', .5, .05), 'Z'); fillc(c, q('8E8A92') if guide else mix(q(MUZ), q('9A7A6A'), .35)); c.restore(); path(c, *hd); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    oval(c, .366, .205, .016, .022, .4); fillc(c, ink); line(c, [(.300, .275), (.365, .272)], lw * .8, ink)
    c.save(); c.translate(.020, .035); c.rotate(.55 + .05 * math.sin(t * 5) * (int(t * .6) % 2)); path(c, ('M', .02, -.045), ('C', -.06, -.085, -.15, -.060, -.185, .010), ('C', -.13, .060, -.04, .060, .02, .035), 'Z'); fs(Wo, .9); c.restore()      # ear
    beye40(c, .198, .020, .036, look, lid, blink, lit, brow, 1, 0.0, mix(Hd, q('8A5A48'), .22), wide)
    wool40(c, [(-.030, .020), (-.075, -.110), (-.010, -.235), (.110, -.275), (.215, -.215), (.262, -.095), (.215, -.030), (.120, -.055), (.050, -.010)], .052, .020, 11, .55); fs(mix(Wo, q('A9A2A6'), .30) if guide else Wo, .9)
    c.save(); c.translate(.085, -.130); c.rotate(.75 if guide else 0); path(c, ('M', -.040, .030), ('C', -.055, -.080, .000, -.180, .110, -.235), ('C', .085, -.150, .075, -.060, .062, .035), 'Z'); fs(q(HORN)); path(c, ('M', .050, -.165), ('L', .110, -.235), ('C', .092, -.170, .084, -.130, .078, -.090), 'Z'); fillc(c, q('8C7A66'), .75); c.restore()
    if guide: oval(c, .215, .030, .062, .058); c.set_source_rgba(.80, .92, 1, .18); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(.026); c.stroke_preserve(); c.set_source_rgb(*q('F2C53D')); c.set_line_width(.013); c.stroke(); line(c, [(.155, .025), (.030, -.010)], .013, q('F2C53D'))
    if K.get('shades'): rr(c, .150, -.020, .110, .078, .026); fillc(c, ink); line(c, [(.150, .0), (.02, -.02)], .016, ink)
    if hat and K.get('hat'): c.save(); c.translate(.10, -.232); c.rotate(.14); c.scale(.215, .225); hat40(c, K['hat'], .075, q, ink); c.restore()
    c.restore()
    if guide:
        for w_, col in ((.032, ink), (.016, q('F2C53D'))): c.new_path(); c.move_to(.452, -.880); c.curve_to(.300, -.700, .270, -.420, .372, -.262); c.set_source_rgb(*col); c.set_line_width(w_); c.stroke()
        c.save(); c.translate(.372, -.205); c.rotate(.06 * math.sin(t * 2.2)); rr(c, -.088, -.066, .176, .128, .014); fs(q('FFF6E9'), .8); rr(c, -.088, -.066, .176, .040, .010); fillc(c, q('2BB5A8')); text(c, 'GUIDE', 0, .040, .056, ink); c.restore()
    elif K.get('cam'): cam40(c, .33, -.215, .058, q, ink, lw * .8)
    elif K.get('bino'): [(rr(c, .28 + .05 * i, -.26, .05, .10, .015), fs(q('3A3F5E'), .7)) for i in (0, 1)]
    c.restore()

def back40(c, x, y, s, t=0.0, lit=1.0, kind=2, tail=0.0, guide=False, shadow=True, hat=True, sway=1.0, step=0.0, rim=0.0):
    """From behind: a rump, the hump above it, the tips of the horns, and a tail in the middle. x, y: the ground; s: the height of the hump."""
    K = KIND40[kind % len(KIND40)] if not guide else dict(tint=-.02); z = K.get('tint', 0); q = lambda v: mt(v, lit); Hd, Wo, Ca, CL, Hi, Lg = [mt(tint40(v, z), lit) for v in (HEAD, WOOL, CAPE, CAPEL, HIND, LEGD)]; ink = mink(lit); lw = .017; fs = lambda col, k=1.0: fill_stroke(c, col, lw * k, ink)
    c.save(); c.translate(x + s * .006 * math.sin(t * 1.3 + kind) * sway, y); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); (soft(c, 0, .01, .42, .05, (0, .01, .05), .5) if shadow else None); b = .005 * math.sin(t * 1.9 + kind)
    for k in (-1, 1):
        c.save(); c.translate(k * .285, -.90 + b); c.rotate(k * (.85 if guide and k > 0 else .1)); path(c, *flip_x([('M', -.03, .06), ('C', .06, .02, .10, -.06, .085, -.17), ('C', .05, -.10, .0, -.06, -.05, -.03), 'Z'], k)); fs(q(HORN)); c.restore()
    P = [(0, -1.03 + b), (.20, -.99 + b), (.345, -.84), (.375, -.62), (.330, -.42), (0, -.34), (-.330, -.42), (-.375, -.62), (-.345, -.84), (-.20, -.99 + b)]; wool40(c, P, .080, .028, 6, .5); fs(Ca); c.save(); wool40(c, P, .080, .028, 6, .5); c.clip(); soft(c, 0, -1.0, .34, .20, CL, .9); R = random.Random(4); strands40(c, [(R.uniform(-.30, .30), R.uniform(-.96, -.70), R.uniform(-.02, .02), R.uniform(.04, .08)) for _ in range(18)], .011, mix(Ca, ink, .45), .5); c.restore()
    if hat and K.get('hat'): c.save(); c.translate(0, -.985 + b); c.scale(.21, .21); hat40(c, K['hat'], .075, q, ink); c.restore()
    for k in (-1, 1): h = .05 * max(0, k * math.sin(step)); line(c, [(k * .145, -.40), (k * .150, -.05 - h)], .100 + 2 * lw, ink); line(c, [(k * .145, -.40), (k * .150, -.05 - h)], .100, Lg); [(rr(c, k * .150 + d * .027 - .028, -.055 - h, .056, .055, .016), fs(q('241A1C'), .8)) for d in (-1, 1)]
    rump = [('M', 0, -.790), ('C', .160, -.790, .262, -.700, .282, -.560), ('C', .300, -.430, .272, -.330, .235, -.290), ('C', .160, -.255, .070, -.262, 0, -.275), ('C', -.070, -.262, -.160, -.255, -.235, -.290), ('C', -.272, -.330, -.300, -.430, -.282, -.560), ('C', -.262, -.700, -.160, -.790, 0, -.790), 'Z']; path(c, *rump); fs(Hi); c.save(); path(c, *rump); c.clip(); soft(c, 0, -.80, .24, .16, CL, .55); soft(c, 0, -.30, .30, .12, Hd, .55); c.restore(); strands40(c, [(-.12, -.62, .0, .07), (.14, -.56, .0, .07), (-.17, -.46, .0, .06), (.05, -.42, .0, .06)], .011, mix(Hi, ink, .4), .45)
    c.save(); c.translate(.690, -.015); tail40(c, tail, t + kind, lit, Hi, lw, ink); c.restore(); c.restore()

# ---------------- the smallest one ----------------
RED, REDL, REDD = 'D9793F', 'F2B076', 'A9532B'
def cface40(c, x, y, r, t=0.0, look=(0, 0), blink=0.0, talk=0.0, tilt=0.0, lit=1.0, ears=0.0, spark=1.0, smile=1.0, wide=0.0, mane=True, hold=None, brow=0.0, lid=.12, chew=0.0):
    """The calf, face to face: orange-red, big ears, two bumps where horns want to be. hold(c): what it has in its mouth, drawn about its lips."""
    q = lambda v: mt(v, lit); F, Lt, D = q(RED), q(REDL), q(REDD); ink = mink(lit); lw = .078; fs = lambda col, k=1.0: fill_stroke(c, col, lw * k, ink); c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); br = .015 * math.sin(t * 2.6)
    if mane: P = [(0, -.60 - br), (.70, -.30), (1.12, .50), (1.14, 1.40), (.80, 2.10), (0, 2.30), (-.80, 2.10), (-1.14, 1.40), (-1.12, .50), (-.70, -.30)]; wool40(c, P, .17, .030, 5, .8); fs(F); c.save(); wool40(c, P, .17, .030, 5, .8); c.clip(); soft(c, 0, 2.0, 1.1, .8, D, .6); soft(c, 0, .9, .7, .9, Lt, .35); c.restore()
    for k in (-1, 1):
        fl = .10 * math.sin(t * 6 + k) * (1 if (t * .8 + .3 * k) % 2.2 < .5 else 0); c.save(); c.translate(k * .80, -.30); c.rotate(k * (.22 - .55 * ears + fl)); path(c, *flip_x([('M', -.06, -.20), ('C', .30, -.44, .78, -.36, .98, .02), ('C', .74, .32, .26, .36, -.06, .20), 'Z'], k)); fs(F); path(c, *flip_x([('M', .12, -.08), ('C', .36, -.22, .60, -.16, .76, .02), ('C', .56, .18, .30, .20, .12, .10), 'Z'], k)); fillc(c, q('F2A090')); c.restore()
    for k in (-1, 1): oval(c, k * .44, -.90, .12, .15, k * .3); fs(q('8A6A54'), .9)
    m = .05 * abs(math.sin(chew)); path(c, ('M', -.40, .90), ('C', -.40, 1.18 + .22 * talk + m, -.17, 1.30 + .34 * talk + m, 0, 1.30 + .34 * talk + m), ('C', .17, 1.30 + .34 * talk + m, .40, 1.18 + .22 * talk + m, .40, .90), 'Z'); fs(Lt); (oval(c, 0, 1.12 + .06 * talk, .22, .04 + .16 * talk), fillc(c, q('6A1C2C')), oval(c, 0, 1.19 + .14 * talk, .12, .06 * talk), fillc(c, q('F0788C'))) if talk > .05 else None
    P = [('M', 0, -.98), ('C', .56, -.98, .94, -.62, .94, -.14), ('C', .94, .24, .70, .40, .64, .60), ('C', .64, .72, .70, .78, .66, .90), ('C', .60, 1.10, .30, 1.12, 0, 1.12), ('C', -.30, 1.12, -.60, 1.10, -.66, .90), ('C', -.70, .78, -.64, .72, -.64, .60), ('C', -.70, .40, -.94, .24, -.94, -.14), ('C', -.94, -.62, -.56, -.98, 0, -.98), 'Z']; path(c, *P); fs(F); c.save(); path(c, *P); c.clip(); [(oval(c, k * .42, .02, .36, .40), fillc(c, Lt, .55)) for k in (-1, 1)]; path(c, ('M', -.8, .74), ('C', -.4, .46, .4, .46, .8, .74), ('L', .8, 1.3), ('L', -.8, 1.3), 'Z'); fillc(c, Lt); [(oval(c, k * (.66 + .07 * i), .34 + .07 * (i % 2), .035, .035), fillc(c, D, .8)) for k in (-1, 1) for i in range(3)]; c.restore(); path(c, *P); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    path(c, ('M', -.40, .70), ('C', -.36, .52, -.12, .54, 0, .56), ('C', .12, .54, .36, .52, .40, .70), ('C', .38, .86, .14, .88, 0, .88), ('C', -.14, .88, -.38, .86, -.40, .70), 'Z'); fs(q('5A3434'), .8); [(oval(c, k * .20, .72, .085, .055, k * .4), fillc(c, ink)) for k in (-1, 1)]; oval(c, -.10, .60, .10, .028); fillc(c, (1, 1, 1), .40 * lit)
    if talk <= .05 and not hold: c.new_path(); c.move_to(-.26, .985); c.curve_to(-.10, .985 + .07 * smile, .10, .985 + .07 * smile, .26, .985); c.set_source_rgb(*ink); c.set_line_width(lw * .75); c.stroke()
    for k in (-1, 1): beye40(c, k * .42, .04, .245, look, lid, blink, lit, brow, k, spark, F, wide)
    wool40(c, [(-.52, -.62), (-.46, -.98), (0, -1.22), (.46, -.98), (.52, -.62), (.22, -.50), (0, -.38), (-.22, -.50)], .20, .07, 9, .5); fs(mix(F, D, .30))
    if hold: hold(c)
    c.restore()
def cfront40(c, x, y, s, t=0.0, lit=1.0, step=0.0, hop=0.0, hoof=0.0, **f):
    """The calf, whole, facing us. s: how high it stands, ears not counted."""
    q = lambda v: mt(v, lit); ink = mink(lit); lw = s * .026; r = s * .235; y0 = y; y = y - hop * s * .22; soft(c, x, y0 + s * .01, s * .30 * (1 - .3 * hop), s * .045, (0, .01, .05), .5)
    for k in (-1, 1): line(c, [(x + k * s * .14, y - s * .34), (x + k * s * .13, y - s * .05)], s * .080 + 2 * lw, ink); line(c, [(x + k * s * .14, y - s * .34), (x + k * s * .13, y - s * .05)], s * .080, q(REDD))
    for k in (-1, 1):
        up = hoof if k > 0 else 0; a, b = (x + k * s * .105, y - s * .36), (x + k * s * (.110 + .10 * up), y - s * (.035 + .36 * up) - s * .05 * max(0, k * math.sin(step))); kn = (lerp(a[0], b[0], .5) + k * s * .05 * up, lerp(a[1], b[1], .5) + s * .09 * up); line(c, [a, kn, b], s * .080 + 2 * lw, ink); line(c, [a, kn, b], s * .080, q(RED)); [(rr(c, b[0] + d * s * .030 - s * .030, b[1] - s * .025, s * .060, s * .055, s * .020), fill_stroke(c, q('3A2622'), lw * .8, ink)) for d in (-1, 1)]
    cface40(c, x, y - s * .66 + s * .006 * math.sin(t * 2.6), r, t, lit=lit, **f)
def calf40(c, x, y, s, t=0.0, face=1, lit=1.0, ph=None, look=(0, 0), blink=0.0, nod=0.0, tail=0.0, hop=0.0, stride=.16, hold=None, talk=0.0, ears=0.0, stretch=0.0, wide=0.0):
    """The calf from the side, facing right. s: the height of its back. stretch: it leans forward to sniff at something."""
    q = lambda v: mt(v, lit); F, Lt, D = q(RED), q(REDL), q(REDD); ink = mink(lit); lw = .028; fs = lambda col, k=1.0: fill_stroke(c, col, lw * k, ink); c.save(); c.translate(x, y); c.scale(face * s, s); soft(c, 0, .01, .60 * (1 - .3 * hop), .05, (0, .01, .05), .5); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); bob = .02 * math.sin((ph or 0) * 2) if ph is not None else 0; c.translate(0, bob - .34 * hop)
    def leg(hx, p, far, hind):
        a = (ph + p) if ph is not None else None; fx = hx + (stride * math.cos(a) if a is not None else (.05 if far else 0) + (.06 * stretch if not hind else 0)); fy = -bob - .04 - (.11 * max(0, math.sin(a)) if a is not None else 0) + .10 * hop; kn = joint(hx, -.46, fx, fy, .22, .22, 1 if hind else -1); col = D if far else F; line(c, [(hx, -.46), kn, (fx, fy)], .085 + 2 * lw, ink); line(c, [(hx, -.46), kn, (fx, fy)], .085, col); path(c, ('M', fx - .05, fy - .03), ('L', fx + .05, fy - .03), ('L', fx + .075, fy + .04), ('L', fx - .055, fy + .04), 'Z'); fs(q('3A2622'), .9)
    leg(-.34, math.pi, True, True); leg(.26, .15, True, False)
    c.save(); c.translate(-.44 + .69 * .72, -.80 + .69 * .72); c.scale(.72, .72); tail40(c, tail, t, lit, F, lw / .72, ink); c.restore()
    P = [(-.46, -.62), (-.40, -.84), (-.10, -.88), (.18, -.96), (.40, -.90), (.44, -.62), (.30, -.42), (0, -.38), (-.30, -.40)]; wool40(c, P, .07, .010, 5, .8); fs(F); c.save(); wool40(c, P, .07, .010, 5, .8); c.clip(); soft(c, 0, -.36, .5, .18, Lt, .7); soft(c, .1, -.94, .4, .12, D, .5); c.restore()
    leg(-.36, 0, False, True); leg(.24, math.pi + .15, False, False)
    c.save(); c.translate(.38 + .10 * stretch, -.84 + .16 * stretch); c.rotate(.10 + .65 * nod - .10 * stretch); path(c, ('M', .08, .18), ('C', .18, .34 + .06 * talk, .34, .36 + .08 * talk, .42, .24), ('L', .40, .12), ('L', .12, .10), 'Z'); fs(Lt); hd = [('M', -.10, .02), ('C', -.12, -.20, .06, -.32, .22, -.24), ('C', .34, -.17, .40, -.04, .47, .06), ('C', .53, .14, .50, .24, .40, .25), ('C', .24, .27, -.06, .24, -.10, .02), 'Z']; path(c, *hd); fs(F); c.save(); path(c, *hd); c.clip(); path(c, ('M', .36, -.05), ('C', .30, .08, .32, .18, .36, .30), ('L', .6, .3), ('L', .6, -.05), 'Z'); fillc(c, Lt); c.restore(); path(c, *hd); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke(); oval(c, .478, .105, .040, .034, .5); fillc(c, q('4A2C2C'))
    oval(c, .08, -.25, .035, .05, .2); fs(q('8A6A54'), .8); wool40(c, [(-.06, -.12), (-.02, -.27), (.12, -.31), (.22, -.22), (.14, -.13)], .07, .022, 9, .5); fs(mix(F, D, .3), .8)
    c.save(); c.translate(-.01, -.08); c.rotate(.35 - .6 * ears + .12 * math.sin(t * 6) * ((t * .8) % 2.2 < .5)); path(c, ('M', .03, -.07), ('C', -.10, -.16, -.28, -.12, -.36, .02), ('C', -.26, .12, -.08, .12, .03, .06), 'Z'); fs(F, .9); path(c, ('M', -.04, -.02), ('C', -.12, -.07, -.21, -.05, -.27, .02), ('C', -.20, .07, -.10, .07, -.04, .03), 'Z'); fillc(c, q('F2A090')); c.restore(); beye40(c, .195, -.02, .062, look, .10, blink, lit, 0, 1, 1.0, F, wide)
    if hold: c.save(); c.translate(.45, .22); hold(c); c.restore()
    c.restore(); c.restore()

# ---------------- one meadow ----------------
TOD40 = {
 'dusk': dict(sky=('0B0F36', '1C2262', '4B3C8A', 'C0658E', 'F9A968'), mtn=('4A3C7E', '33306C'), pine='171A40', grass=('3A5560', '1B2C46', '101A34'), tuft='4C6E6E', lit=.72, stars=.75, warm=1.0),
 'night': dict(sky=('060920', '0C133E', '1B2966', '33498C', '4A66A4'), mtn=('263468', '1A2554'), pine='0C1230', grass=('25405A', '13223E', '0A1228'), tuft='37566E', lit=.60, stars=1.0, warm=1.0),
 'late': dict(sky=('040714', '091030', '142152', '26396F', '37507F'), mtn=('1D2A58', '141E46'), pine='090E26', grass=('1E3650', '101C36', '080E22'), tuft='2E4A62', lit=.54, stars=1.0, warm=1.0),
 'dawn': dict(sky=('3A4FA2', '8A6CB4', 'EE8A7A', 'FFC27A', 'FFEBB4'), mtn=('A87AA6', '7E5C94'), pine='553E70', grass=('E0B765', '94A05A', '4E7450'), tuft='F0D27C', lit=1.0, stars=0.0, warm=.4),
 'day': dict(sky=('3E8FE4', '7DBBF2', 'BEE0F8', 'E8F4F4', 'F6F6E2'), mtn=('8CA6D2', '6E8CC0'), pine='3C7A5C', grass=('A6D468', '74B454', '4C9650'), tuft='C2E47C', lit=1.0, stars=0.0, warm=0.0)}
HZ40, MW, MH = 800, 1700, 2300      # the horizon, and the size of the painted meadow (put it at -310, -190)
def _meadow40(tod, seed=40):
    P = TOD40[tod]
    def fn(c):
        R = random.Random(seed); hz = HZ40 + 190; n = len(P['sky']); vgrad(c, [(i / (n - 1), q) for i, q in enumerate(P['sky'])], 0, hz, MW, MH)
        if P['stars'] > 0:
            c.save(); c.translate(1050, 330); c.rotate(-.62)      # the Milky Way
            for i in range(150): x = R.uniform(-1150, 1150); w = 120 * (1 - abs(x) / 1500); y = R.gauss(0, w * .55); soft(c, x, y, R.uniform(60, 190), R.uniform(24, 64), rgb(('8E8FE0', 'C79AD6', 'A9C6F6')[i % 3]), .040 * P['stars'])
            for i in range(420): x = R.uniform(-1150, 1150); y = R.gauss(0, 74); r = R.uniform(.7, 1.7); c.new_path(); c.arc(x, y, r, 0, 7); c.set_source_rgba(1, 1, 1, R.uniform(.2, .75) * P['stars']); c.fill()
            c.restore()
            for _ in range(230): r = R.uniform(1, 2.8); c.new_path(); c.arc(R.uniform(0, MW), R.uniform(20, hz - 170), r, 0, 7); c.set_source_rgba(1, 1, 1, R.uniform(.25, .95) * P['stars']); c.fill()
        else:
            for _ in range(7): x, y = R.uniform(0, MW), R.uniform(330, 700); col = rgb('FFFFFF') if tod == 'day' else rgb('FFD9B0'); [soft(c, x + dx * 60, y + 10 * math.sin(dx), R.uniform(80, 170), R.uniform(12, 26), col, .42) for dx in range(-2, 3)]
        for j, (base, amp, step, sd) in enumerate(((hz - 60, 210, 120, 3), (hz - 22, 120, 90, 8))):      # two rows of mountains
            Q = random.Random(sd); pts = [(-60, hz + 40)]; x = -60; up = True
            while x < MW + 120: h = Q.uniform(.55, 1) if up else Q.uniform(.12, .42); pts.append((x, base - amp * h)); x += step * Q.uniform(.7, 1.3); up = not up
            pts.append((MW + 120, hz + 40)); poly(c, pts); g = cairo.LinearGradient(0, base - amp, 0, hz); col = rgb(P['mtn'][j]); g.add_color_stop_rgb(0, *col); g.add_color_stop_rgb(1, *mix(col, rgb(P['sky'][-1]), .30)); c.set_source(g); c.fill()
            for (x0, y0), (x1, y1), (x2, y2) in zip(pts, pts[1:], pts[2:]):
                if y1 < y0 and y1 < y2 and y1 < base - amp * .5:      # snow, and the side away from the light
                    poly(c, [(x1, y1), (x2, y2), (lerp(x1, x2, .55), lerp(y1, y2, .96)), (x1 + (x2 - x1) * .10, lerp(y1, max(y0, y2), .55))]); fillc(c, mix(col, INK, .35), .28); sn = mix(rgb('FFFFFF'), col, .45 if P['stars'] else .08); L_, R_ = (lambda u: (lerp(x1, x0, u), lerp(y1, y0, u))), (lambda u: (lerp(x1, x2, u), lerp(y1, y2, u))); a, b = L_(.34), R_(.36); d = amp * .10; M = [(lerp(a[0], b[0], v), lerp(a[1], b[1], v) + (d if q % 2 else -d * .7) * Q.uniform(.7, 1.3)) for q, v in enumerate((.18, .34, .5, .66, .83))]; poly(c, [(x1, y1), b] + M[::-1] + [a]); fillc(c, sn, .75 if P['stars'] else .95)
        for i in range(74): x = i * MW / 72 + R.uniform(-13, 13); pine(c, x, hz + 12 + 6 * math.sin(x * .01), R.uniform(54, 104), mix(rgb(P['pine']), rgb(P['mtn'][1]), R.uniform(0, .35)), i)
        g = cairo.LinearGradient(0, hz, 0, MH); [g.add_color_stop_rgb(p_, *rgb(q_)) for p_, q_ in zip((0, .34, 1), P['grass'])]; c.new_path(); c.move_to(-10, MH); [c.line_to(x, hz + 6 * math.sin(x * .01) + 4 * math.sin(x * .027)) for x in range(-10, MW + 30, 20)]; c.line_to(MW + 20, MH); c.close_path(); c.set_source(g); c.fill()
        for i in range(34): v = R.random() ** 1.6; y = hz + 14 + (MH - hz) * v; soft(c, R.uniform(0, MW), y, R.uniform(120, 340) * (.5 + v), 8 + 30 * v, rgb(P['tuft']) if i % 2 else rgb(P['grass'][2]), .20)
        for i in range(560):
            v = R.random() ** 1.55; y = hz + 10 + (MH - hz) * v; x = R.uniform(0, MW); k = 6 + 30 * v; col = mix(rgb(P['tuft']), rgb(P['grass'][1]), R.uniform(0, .7)); [line(c, [(x + d * k * .10, y), (x + d * k * .45, y - k * (1.1 - .18 * abs(d)))], 1.6 + 2.6 * v, col, .85) for d in (-1, 0, 1)]
        for i in range(90):
            v = R.random() ** 1.3; y = hz + 24 + (MH - hz) * v; x = R.uniform(0, MW); r = 2 + 6 * v; col = mix(rgb(('FFFFFF', 'FFD24A', 'E88AD0')[i % 3]), rgb(P['grass'][1]), .0 if not P['stars'] else .55); line(c, [(x, y), (x, y + r * 3)], 1 + 2 * v, mix(rgb(P['tuft']), INK, .2)); [(oval(c, x + r * .9 * math.cos(a), y + r * .9 * math.sin(a), r * .62, r * .62), fillc(c, col)) for a in (0, 1.57, 3.14, 4.71)]; oval(c, x, y, r * .5, r * .5); fillc(c, mix(SUN, rgb(P['grass'][1]), .2 if not P['stars'] else .5))
    return once40('meadow' + tod, MW, MH, fn, False)
def meadow40(c, t, tod='night', dx=0.0, dy=0.0, tod2=None, k=0.0, pool=None, twinkle=True, sun=None):
    """The whole picture. dx, dy: where we look (up to 300 to each side). pool: (x, y, r, a), warm light of the tent on the grass."""
    put40(c, _meadow40(tod), -310 + dx, -190 + dy)
    if tod2 and k > .002: put40(c, _meadow40(tod2), -310 + dx, -190 + dy, k)
    if sun: x, y, a = sun; glow(c, x, y, 620, SUN, .55 * a); glow(c, x, y, 260, SUN_L, .8 * a); oval(c, x, y, 62, 62); fillc(c, 'FFF6D0', a)
    if twinkle and TOD40[tod]['stars'] and k < .5:
        R = random.Random(9)
        for i in range(12): x, y = R.uniform(0, W), R.uniform(330, 610); a = max(0, math.sin(t * R.uniform(1, 2.4) + i * 1.7)) ** 3; (line(c, [(x - 9 * a, y), (x + 9 * a, y)], 2, (1, 1, 1), .8 * a), line(c, [(x, y - 9 * a), (x, y + 9 * a)], 2, (1, 1, 1), .8 * a)) if a > .1 else None
    if pool: x, y, r, a = pool; c.save(); c.translate(x, y); c.scale(1, .30); glow(c, 0, 0, r, rgb('FFB04A'), .62 * a); glow(c, 0, 0, r * .55, rgb('FFE09A'), .45 * a); c.restore()
def fore40(c, t, y, tod='night', seed=1, s=120, a=1.0, wind=.5):
    """High grass right in front of us, so that nobody is cut off by the frame."""
    P = TOD40[tod]; R = random.Random(seed); col0 = mix(rgb(P['grass'][2]), rgb(P['tuft']), .16); c.rectangle(-60, y + s * .5, W + 120, H); fillc(c, mix(rgb(P['grass'][2]), INK, .25) if P['stars'] else rgb(P['grass'][2]), a)
    for i in range(150): x = R.uniform(-60, W + 60); h = s * R.uniform(.5, 1.25); b = s * .16 * math.sin(t * 1.4 * wind + x * .01) + s * R.uniform(-.25, .25); yy = y + s * R.uniform(.35, .75); path(c, ('M', x - s * .055, yy), ('C', x - s * .03, yy - h * .5, x + b * .5, yy - h * .8, x + b, yy - h), ('C', x + b * .5 + s * .03, yy - h * .6, x + s * .05, yy - h * .4, x + s * .055, yy), 'Z'); fillc(c, mix(col0, rgb(P['tuft']), R.uniform(0, .35)), a)

# ---------------- his tent ----------------
CLOTH = 'FF8536'
def tentpath40(w, h):
    return [('M', -w * .50, 0), ('C', -w * .47, -h * .42, -w * .30, -h * .98, 0, -h), ('C', w * .30, -h * .98, w * .47, -h * .42, w * .50, 0), ('C', w * .30, h * .045, -w * .30, h * .045, -w * .50, 0), 'Z']
def zipline40(w, h, k0=0.0, k1=1.0, n=22):
    """The zipper runs up the left side of the door and down the right one."""
    P = []
    for i in range(n + 1):
        u = lerp(k0, k1, i / n); a = math.pi * (1 - u); P.append((w * .185 * math.cos(a) * (1.0 if math.sin(a) < .5 else 1.0), -h * .03 - h * .70 * math.sin(a) ** .72))
    return P
def tent40(c, x, y, s, t=0.0, lit=.6, on=1.0, open_=0.0, shade=None, inside=None, bowk=0.0, zipk=0.0, flap=0.0, reach=None, rot=0.0, peg=True):
    """A dome tent, lit from inside, door to us. x, y: the ground under its middle; s: width. open_: 0 shut, 1 the flap is rolled to the side; inside(c, w, h): what is in the open door; shade(c, w, h): somebody's shadow on the cloth; zipk: how far the zipper is open from below (0 to 1); bowk: the red bow at its lower end; reach(c, w, h): on top of everything."""
    w, h = s, s * .64; ink = mink(max(.5, lit)); C = mt(CLOTH, lerp(lit, 1, .8 * on)); c.save(); c.translate(x, y); c.rotate(rot); soft(c, 0, h * .03, w * .62, h * .08, (0, .01, .05), .55)
    if on > .02: glow(c, 0, -h * .45, s * 1.05, rgb('FFA042'), .42 * on)
    if peg:
        for k in (-1, 1): line(c, [(k * w * .40, -h * .42), (k * w * .66, h * .06)], s * .008, mix(ink, PAPER, .35)); line(c, [(k * w * .655, h * .0), (k * w * .67, h * .09)], s * .018, ink)
    P = tentpath40(w, h); path(c, *P); g = cairo.RadialGradient(0, -h * .34, s * .03, 0, -h * .38, s * .62); g.add_color_stop_rgb(0, *mix(C, rgb('FFF2C0'), .80 * on)); g.add_color_stop_rgb(.45, *mix(C, rgb('FFC05A'), .42 * on)); g.add_color_stop_rgb(1, *mix(C, rgb('8A2A2A') if on > .3 else INK, .42)); c.set_source(g); c.fill()
    c.save(); path(c, *P); c.clip()
    if shade: shade(c, w, h)
    for k in (-1, 1): c.new_path(); c.move_to(k * w * .41, h * .03); c.curve_to(k * w * .38, -h * .60, k * w * .12, -h * .98, -k * w * .16, -h * 1.0); c.set_source_rgba(*mix(ink, C, .25), .75); c.set_line_width(s * .012); c.stroke()
    c.restore(); path(c, *P); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*ink); c.set_line_width(s * .022); c.stroke()
    D = zipline40(w, h); dk = lambda: (poly(c, D + [(w * .185, 0), (-w * .185, 0)]))
    if open_ > .02 or inside:
        dk(); g = cairo.RadialGradient(0, -h * .30, s * .02, 0, -h * .30, s * .40); g.add_color_stop_rgb(0, *mix(rgb('5A2A34'), rgb('FFE8A8'), .92 * on)); g.add_color_stop_rgb(1, *mix(rgb('2A1C38'), rgb('E8823A'), .80 * on)); c.set_source(g); c.fill(); c.save(); dk(); c.clip(); (inside(c, w, h) if inside else None); c.restore(); dk(); c.set_source_rgb(*ink); c.set_line_width(s * .018); c.stroke()
        path(c, ('M', w * .185, 0), ('C', w * .21, -h * .30, w * .16, -h * .56, w * .06, -h * .70), ('C', w * .17, -h * .66, w * .27, -h * .40, w * .245, 0), 'Z'); fill_stroke(c, mix(C, rgb('8A2A2A'), .25), s * .014, ink)
    else:
        line(c, D + [(w * .185, 0)], s * .020, ink); c.set_dash([s * .012, s * .014]); poly(c, D, False); c.set_line_cap(cairo.LINE_CAP_BUTT); c.set_source_rgb(*mix(mt('FFE9C0', max(.7, lit)), C, .2)); c.set_line_width(s * .010); c.stroke(); c.set_dash([])
        if zipk > .02:      # open from below on the left: a dark gap
            Q = zipline40(w, h, 0, zipk * .5); wd = w * .060 * min(1, zipk * 3); gap = [(X + wd * math.sin(math.pi * i / (len(Q) - 1)) * .9 + (wd if i == 0 else 0), Y) for i, (X, Y) in enumerate(Q)]; poly(c, [(Q[0][0], 0)] + Q + gap[::-1] + [(Q[0][0] + wd, 0)]); c.set_source_rgb(*mix(rgb('2A1C38'), rgb('FFE09A'), .85 * on)); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(s * .012); c.stroke()
        X, Y = zipline40(w, h, zipk * .5, zipk * .5 + .01)[0]; c.save(); c.translate(X, Y); rr(c, -s * .016, -s * .016, s * .032, s * .036, s * .008); fill_stroke(c, mt('D8DEF4', max(.7, lit)), s * .008, ink); rr(c, -s * .009, s * .016, s * .018, s * .056, s * .008); fill_stroke(c, mt(SUN, max(.7, lit)), s * .008, ink); c.restore()
        if bowk > .02: k = out_back(bowk, 1.7); bow(c, X, Y + s * .026, s * .15 * max(.05, k), t, .4, max(.85, lit))
    if reach: reach(c, w, h)
    c.restore()
def shadowman40(c, w, h, t, x=0.0, y=0.0, z=1.0, arms=None, tilt=0.0, a=.62, bends=(1, -1), face=1, light=None, item=None):
    """His shadow on the cloth: a round head, a cap, shoulders. arms: points for the hands, counted in heads from his face. light: a point with a small light (his phone)."""
    r = h * .150 * z; X, Y = x * w, -h * .46 + y * h; col = (.34, .09, .10); c.save(); c.translate(X, Y); c.push_group()
    path(c, ('M', -r * 1.55, r * 7), ('C', -r * 1.60, r * 2.4, -r * 1.25, r * 1.25, -r * .3, r * 1.02), ('L', r * .3, r * 1.02), ('C', r * 1.25, r * 1.25, r * 1.60, r * 2.4, r * 1.55, r * 7), 'Z'); fillc(c, col); line(c, [(0, 0), (0, r * 1.5)], r * .8, col)
    for k, H_, bn in zip((-1, 1), arms or (None, None), bends):
        if H_: a0 = (k * r * 1.0, r * 1.75); h0 = (H_[0] * r, H_[1] * r); e = joint(*a0, *h0, r * 1.55, r * 1.55, bn); line(c, [a0, e, h0], r * .62, col); oval(c, *h0, r * .44, r * .44); fillc(c, col)
    c.save(); c.rotate(tilt); c.scale(face, 1); oval(c, 0, 0, r, r); fillc(c, col); path(c, ('M', -r * 1.05, -r * .28), ('C', -r * 1.1, -r * 1.0, -r * .6, -r * 1.36, 0, -r * 1.36), ('C', r * .6, -r * 1.36, r * 1.1, -r * 1.0, r * 1.05, -r * .42), ('L', r * 1.80, -r * .34), ('L', r * 1.74, -r * .12), ('L', r * .3, -r * .24), 'Z'); fillc(c, col); c.restore()
    if item: item(c, r, col)
    c.pop_group_to_source(); c.paint_with_alpha(a)
    if light: lx, ly = light[0] * r, light[1] * r; glow(c, lx, ly, r * 2.6, (.85, .93, 1), .9); rr(c, lx - r * .20, ly - r * .34, r * .40, r * .68, r * .08); fillc(c, 'F4F9FF')
    c.restore()
def eyes40(c, x, y, s, t, seed=0, a=1.0, blink=True):
    """Two eyes in the dark and the outline of what they belong to. s: the height of the hump."""
    b = blink and (t * .9 + seed * .37) % 3.1 < .12; col = rgb('FFD98A'); wool40(c, [(x, y - s), (x + s * .30, y - s * .86), (x + s * .40, y - s * .55), (x + s * .34, y - s * .18), (x, y - s * .08), (x - s * .34, y - s * .18), (x - s * .40, y - s * .55), (x - s * .30, y - s * .86)], s * .09, s * .03, seed + 1, .5); c.set_source_rgba(.02, .03, .10, .92 * a); c.fill_preserve(); c.set_source_rgba(*rgb('6F86D8'), .38 * a); c.set_line_width(max(1.5, s * .012)); c.stroke()
    for k in (-1, 1):
        path(c, ('M', x + k * s * .17, y - s * .80), ('C', x + k * s * .26, y - s * .82, x + k * s * .33, y - s * .90, x + k * s * .29, y - s * 1.02)); c.set_source_rgba(*rgb('6F86D8'), .5 * a); c.set_line_width(s * .030); c.stroke(); X, Y = x + k * s * .105, y - s * .58
        if b: line(c, [(X - s * .035, Y), (X + s * .035, Y)], s * .014, col, a)
        else: glow(c, X, Y, s * .22, col, .60 * a); oval(c, X, Y, s * .056, s * .060); fillc(c, col, a); oval(c, X, Y, s * .022, s * .044); fillc(c, INK, a)

# ---------------- from above ----------------
def btop40(c, x, y, s, rot=0.0, lit=.6, kind=2, guide=False, calf=False, sway=0.0):
    """From straight above, its nose to the right. s: how long it is."""
    K = KIND40[kind % len(KIND40)] if not guide else dict(tint=-.02); z = K.get('tint', 0); q = lambda v: mt(v, lit); ink = mink(lit); lw = .030; fs = lambda col, k=1.0: fill_stroke(c, col, lw * k, ink); Hd, Wo, Ca, Hi = [mt(tint40(v, z), lit) for v in ((HEAD, WOOL, CAPE, HIND) if not calf else (RED, REDD, RED, RED))]
    c.save(); c.translate(x, y); c.rotate(rot + sway); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); soft(c, .02, .05, .62, .34, (0, .01, .05), .45); line(c, [(-.46, 0), (-.60, .03), (-.68, -.02)], .055, ink); oval(c, -.23, 0, .30, .165); fs(Hi); wool40(c, [(-.12, -.18), (.08, -.245), (.28, -.19), (.36, 0), (.28, .19), (.08, .245), (-.12, .18), (-.18, 0)], .085, .026, 5, .5); fs(Ca); soft(c, .08, 0, .20, .12, q(CAPEL) if not calf else q(REDL), .7)
    for k in (-1, 1): c.new_path(); c.move_to(.38, k * .11); c.curve_to(.36, k * .22, .44, k * .27, .50, k * .22); c.set_source_rgb(*ink); c.set_line_width(.085); c.stroke_preserve(); c.set_source_rgb(*q(HORN)); c.set_line_width(.040); c.stroke()
    path(c, ('M', .32, -.12), ('C', .46, -.13, .56, -.09, .62, -.055), ('L', .62, .055), ('C', .56, .09, .46, .13, .32, .12), 'Z'); fs(Hd); wool40(c, [(.30, -.11), (.42, -.12), (.47, 0), (.42, .12), (.30, .11), (.27, 0)], .06, .02, 3, .5); fs(Wo)
    if K.get('hat') and not calf: col = dict(sun='F7D98A', sun2='F2F2EA', visor='35B7A6', visor2='F2578A', cap='5B7BE0', bucket='8FBF5A')[K['hat']]; oval(c, .36, 0, .20, .20); fs(q(col)); oval(c, .35, 0, .10, .10); fs(q(col), .7)
    c.restore()
def ttop40(c, x, y, s, lit=.7, on=1.0):
    """The tent from above."""
    ink = mink(lit); glow(c, x, y, s * 1.6, rgb('FFA042'), .55 * on); C = mt(CLOTH, 1); path(c, *[(p if p == 'Z' else (p[0],) + tuple(v * s + (x if i % 2 == 0 else y) for i, v in enumerate(p[1:]))) for p in (('M', -.5, -.12), ('C', -.5, -.42, -.42, -.5, -.12, -.5), ('L', .12, -.5), ('C', .42, -.5, .5, -.42, .5, -.12), ('L', .5, .12), ('C', .5, .42, .42, .5, .12, .5), ('L', -.12, .5), ('C', -.42, .5, -.5, .42, -.5, .12), 'Z')]); g = cairo.RadialGradient(x, y, 2, x, y, s * .62); g.add_color_stop_rgb(0, *mix(C, rgb('FFF6D0'), .85 * on)); g.add_color_stop_rgb(1, *mix(C, rgb('B0402A'), .25)); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(s * .035); c.stroke(); [line(c, [(x + a * s * .44, y - s * .44), (x - a * s * .44, y + s * .44)], s * .022, ink, .55) for a in (-1, 1)]

# ---------------- how far is far enough ----------------
def hoofup40(c, x, y, s, lit=.7, wob=0.0, kind=2, calf=False):
    """Our own hoof, held up in front of the thing we want to measure. x, y: the middle of the hoof; s: how wide it is."""
    q = lambda v: mt(v, lit); ink = mink(lit); lw = s * .045; Lg, Fr = (q(LEGD), q(WOOL)) if not calf else (q(RED), q(REDD)); c.save(); c.translate(x, y); c.rotate(wob); c.set_line_join(cairo.LINE_JOIN_ROUND)
    path(c, ('M', -s * .30, s * .30), ('L', -s * .34, s * 6), ('L', s * .34, s * 6), ('L', s * .30, s * .30), 'Z'); fill_stroke(c, Lg, lw, ink); lgrad(c, -s * .3, 0, s * .3, 0, ((0, mix(Lg, (1, 1, 1), .10), .7), (.5, Lg, 0), (1, ink, .35))); c.rectangle(-s * .30, s * .5, s * .60, s * 5); c.fill()
    for k in (-1, 1): path(c, *flip_x([('M', s * .02, s * .34), ('C', s * .02, -s * .10, s * .03, -s * .42, s * .13, -s * .58), ('C', s * .34, -s * .66, s * .55, -s * .28, s * .52, s * .16), ('C', s * .50, s * .34, s * .30, s * .42, s * .02, s * .34), 'Z'], k)); fill_stroke(c, q('2C2024'), lw, ink); path(c, *flip_x([('M', s * .16, -s * .46), ('C', s * .30, -s * .48, s * .42, -s * .22, s * .42, s * .04), ('C', s * .36, -s * .18, s * .26, -s * .34, s * .16, -s * .46), 'Z'], k)); fillc(c, (1, 1, 1), .16)
    wool40(c, [(-s * .46, s * .30), (0, s * .20), (s * .46, s * .30), (s * .44, s * .62), (0, s * .70), (-s * .44, s * .62)], s * .20, s * .07, 5, .5); fill_stroke(c, Fr, lw, ink); c.restore()
def thumbup40(c, x, y, s, lit=1.0, col=EMBER, sleeve_=TEAL, rot=0.0, back=True):
    """His hand at the end of his arm, thumb up, the way one measures. x, y: the middle of the thumb; s: how wide the thumb is."""
    q = lambda v: mt(v, lit); ink = mink(lit); lw = s * .13; m = q(col); c.save(); c.translate(x, y); c.rotate(rot); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    line(c, [(s * .60, s * 3.6), (s * 1.1, s * 9)], s * 2.5, ink); line(c, [(s * .60, s * 3.6), (s * 1.1, s * 9)], s * 2.24, q(sleeve_)); c.save(); c.translate(s * .52, s * 3.05); c.rotate(-.09); rr(c, -s * 1.32, -s * .30, s * 2.64, s * .74, s * .26); fill_stroke(c, q(PAPER), lw, ink); c.restore()
    path(c, ('M', -s * .52, s * 1.5), ('C', -s * .56, s * .7, -s * .54, -s * .2, -s * .46, -s * .52), ('C', -s * .38, -s * .98, s * .38, -s * .98, s * .48, -s * .50), ('C', s * .56, -s * .1, s * .52, s * .5, s * .52, s * 1.0), ('C', s * 1.0, s * .92, s * 1.62, s * 1.02, s * 1.72, s * 1.40), ('C', s * 1.90, s * 1.95, s * 1.72, s * 2.62, s * 1.30, s * 2.86), ('L', -s * .62, s * 2.86), ('C', -s * .92, s * 2.4, -s * .74, s * 1.8, -s * .52, s * 1.5), 'Z'); fill_stroke(c, m, lw, ink)
    [line(c, [(s * .70, yy * s), (s * 1.60, (yy + .02) * s)], s * .10, mix(m, ink, .50)) for yy in (1.46, 1.90, 2.34)]; path(c, ('M', -s * .28, -s * .55), ('C', -s * .30, -s * .2, -s * .30, s * .2, -s * .28, s * .6)); c.set_source_rgba(1, 1, 1, .30); c.set_line_width(s * .13); c.stroke(); c.restore()
def dashes40(c, a, b, k, w=9, col=PAPER, dash=30, a_=1.0):
    """A dashed line that draws itself, with a stop at both ends."""
    X, Y = lerp(a[0], b[0], k), lerp(a[1], b[1], k); d = math.atan2(b[1] - a[1], b[0] - a[0]); nx, ny = -math.sin(d) * w * 2.4, math.cos(d) * w * 2.4; c.set_line_cap(cairo.LINE_CAP_BUTT)
    for w_, cc in ((w * 2.1, INK), (w, col)): c.set_dash([dash, dash * .62]); c.new_path(); c.move_to(*a); c.line_to(X, Y); c.set_source_rgba(*cc, a_); c.set_line_width(w_); c.stroke(); c.set_dash([])
    for w_, cc in ((w * 2.1, INK), (w, col)): [line(c, [(px - nx, py - ny), (px + nx, py + ny)], w_, cc, a_) for px, py in ((a, (X, Y)) if k > .97 else (a,))]
def woodboard40(c, x, y, w, h, lit=1.0, posts=300, col='9A6A42', rot=0.0, lw=13):
    ink = mink(lit); C = mt(col, lit); c.save(); c.translate(x, y); c.rotate(rot)
    if posts: [(rr(c, k * w * .36 - 20, -h * .4, 40, h * .9 + posts, 8), fill_stroke(c, mix(C, ink, .30), lw, ink)) for k in (-1, 1)]
    rr(c, -w / 2, -h / 2, w, h, 22); fill_stroke(c, C, lw, ink); R = random.Random(int(w)); c.save(); rr(c, -w / 2 + 8, -h / 2 + 8, w - 16, h - 16, 16); c.clip()
    for i in range(12): yy = -h / 2 + h * (i + .5) / 12; line(c, [(-w / 2, yy + R.uniform(-6, 6)), (0, yy + R.uniform(-9, 9)), (w / 2, yy + R.uniform(-6, 6))], 4, mix(C, ink, .4), .35)
    c.restore(); c.restore()
def binoc40(c, t, a=1.0, x=540, y=850, r=372):
    """What one sees through binoculars."""
    c.push_group(); c.set_source_rgba(.02, .02, .07, 1); c.paint(); c.set_operator(cairo.OPERATOR_DEST_OUT); [(c.new_path(), c.arc(x + k * r * .52, y, r, 0, 7), c.set_source_rgba(0, 0, 0, 1), c.fill()) for k in (-1, 1)]; c.set_operator(cairo.OPERATOR_OVER); c.pop_group_to_source(); c.paint_with_alpha(a)
    c.save(); c.new_path(); c.arc(x - r * .52, y, r, math.pi * .33, math.pi * 1.67); c.arc(x + r * .52, y, r, -math.pi * .67, math.pi * .67); c.close_path(); c.set_source_rgba(*rgb('8FA0E0'), .35 * a); c.set_line_width(9); c.stroke(); c.restore()
def phonepic40(c, x, y, s, fn, rot=0.0, n='1', slide=0.0, prev=None, lit=1.0, total='43'):
    """His phone, upright, with a picture on it: fn(c) draws it in a space 552 wide and 1052 high about 0,0. slide: 0 to 1, the next one comes in from the right."""
    def scr(c_):
        if slide > .01 and prev: c_.save(); c_.translate(-552 * slide, 0); prev(c_); c_.restore(); c_.save(); c_.translate(552 * (1 - slide), 0); c_.rectangle(-276, -526, 552, 1052); c_.clip(); fn(c_); c_.restore()
        else: fn(c_)
        c_.rectangle(-276, -526, 552, 84); fillc(c_, (0, 0, 0), .45); text(c_, n + ' OF ' + total, 0, -470, 40, PAPER)
    phone(c, x, y, s, rot, scr, lit)

# ---------------- many of them ----------------
def spr40(c, view, x, y, s, lit, kind=2, flip=1, a=1.0, base=330, **k):
    """A bison that is drawn once and then only put into the picture (for the herd). view: front, back or side."""
    lit = round(lit, 2); W_, H_ = int(base * (2.3 if view == 'side' else 1.35)), int(base * 1.62); oy = base * 1.52
    sf = once40(('spr', view, kind, lit, base, tuple(sorted(k.items()))), W_, H_, lambda c_: dict(front=front40, back=back40, side=bison40)[view](c_, W_ * (.5 if view != 'side' else .47), oy, base, .4, lit=lit, kind=kind, **k)); z = s / base
    c.save(); c.translate(x, y); c.scale(z * flip, z); c.set_source_surface(sf, -W_ * (.5 if view != 'side' else .47), -oy); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint() if a > .998 else c.paint_with_alpha(a); c.restore()
def scale40(y): return max(40.0, (y - HZ40) * .66 + 58)      # how tall a bison is that stands at this height of the picture
def herdrow40(c, t, y, X, lit, view='front', seed=0, s=None, **k):
    """A row of them, shoulder to shoulder."""
    for i, x in enumerate(X): S = (s or scale40(y)) * (1 + .05 * math.sin(i * 2.7 + seed)); n = (i * 7 + seed * 3) % 10; bl = view == 'front' and (t * .8 + n * .41 + i * .23) % 3.3 < .12; q = dict(k); (q.update(blink=1.0) if bl else None); spr40(c, view, x, y + 5 * math.sin(i * 1.9 + seed) + S * .004 * math.sin(t * 1.7 + i), S, lit, n, **q)
def flash40(c, x, y, u, r=260):
    """Somebody takes a picture."""
    if 0 < u < .16: a = 1 - u / .16; glow(c, x, y, r, (1, 1, 1), a); [line(c, [(x - r * .5 * a * math.cos(q), y - r * .5 * a * math.sin(q)), (x + r * .5 * a * math.cos(q), y + r * .5 * a * math.sin(q))], 5, (1, 1, 1), a) for q in (0, .8, 1.57, 2.36)]
def marsh40(c, x, y, x1, y1, s, burnt=0.0, bite=0.0):
    """A marshmallow on a stick."""
    line(c, [(x, y), (x1, y1)], s * .30, INK); line(c, [(x, y), (x1, y1)], s * .14, rgb('B98654')); a = math.atan2(y1 - y, x1 - x); c.save(); c.translate(x1, y1); c.rotate(a); rr(c, -s * .75, -s * .55, s * 1.5 * (1 - .4 * bite), s * 1.1, s * .32); fill_stroke(c, mix(rgb('FFF9EE'), rgb('8A5A34'), burnt * .5), s * .17); c.restore()

# ---------------- pictures and boards ----------------
def polaroid40(c, x, y, w, rot, k, fn, lab='', lit=1.0):
    """A photo that lands on the table. fn(c, w, h): the picture, with 0,0 at its upper left corner."""
    if k <= .01: return
    z = lerp(1.7, 1, out_cubic(k)); h = w * .92; c.save(); c.translate(x, y); c.rotate(rot * (2 - k)); c.scale(z, z); c.push_group(); c.rectangle(-w / 2 - w * .065 + 10, -h / 2 - w * .065 + 14, w * 1.13, h + w * .30); fillc(c, (0, 0, 0), .32); rr(c, -w / 2 - w * .065, -h / 2 - w * .065, w * 1.13, h + w * .30, 8); fill_stroke(c, mt('FFFDF6', lit), 9); c.save(); c.rectangle(-w / 2, -h / 2, w, h); c.clip(); c.translate(-w / 2, -h / 2); fn(c, w, h); c.restore(); c.rectangle(-w / 2, -h / 2, w, h); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); text(c, lab, 0, h / 2 + w * .155, w * .125, INK); c.pop_group_to_source(); c.paint_with_alpha(min(1, k * 3)); c.restore()
def picbg40(c, w, h, tod='day', z=.62, hz=.42):
    """The meadow, small enough for a picture."""
    s = _meadow40(tod); zz = w / MW * 1.55 * z / .62; c.save(); c.translate(w / 2, h * hz); c.scale(zz, zz); c.set_source_surface(s, -MW / 2, -(HZ40 + 190)); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint(); c.restore()
def visitor40(c, x, y, s, seed, hold=None, sun=True, **k):
    """Somebody on holiday, with a phone in front of him."""
    r = folk26(c, x, y, s, seed, **k); sh = r['shoulder']; hx, hy = r['head']; R_ = r['r']
    if sun: path(c, ('M', hx - R_ * 1.05, hy - R_ * .35), ('C', hx - R_ * 1.0, hy - R_ * 1.35, hx + R_ * 1.0, hy - R_ * 1.35, hx + R_ * 1.05, hy - R_ * .35), 'Z'); fill_stroke(c, rgb('F7F2E2'), R_ * .13); oval(c, hx, hy - R_ * .36, R_ * 1.65, R_ * .26); fill_stroke(c, rgb('F7F2E2'), R_ * .13)
    if hold: px, py = sh[0] + hold[0] * s, sh[1] + hold[1] * s; rr(c, px - s * .030, py - s * .085, s * .060, s * .115, s * .012); fill_stroke(c, rgb('2B2F5C'), s * .014); rr(c, px - s * .020, py - s * .072, s * .040, s * .085, s * .006); fillc(c, 'CFE8FF')
    return r
def closer40(i):
    """Three summers. Every time a little closer."""
    def pic(c, w, h):
        picbg40(c, w, h); g = h * .93
        if i == 0: bison40(c, w * .74, g, h * .50, 1.0, -1, 1, 4, hat=False, look=(.4, 0), nod=.5); visitor40(c, w * .16, g, h * .56, 3, (.20, .04), hands=((-.12, .24), (.20, .06)), facing=1, mood='happy', look=(1, 0))
        elif i == 1: bison40(c, w * .66, g + h * .05, h * .70, 1.0, -1, 1, 4, hat=False, look=(.7, -.2), lid=.35); visitor40(c, w * .20, g, h * .62, 3, (.21, -.06), hands=((-.14, .22), (.21, -.04)), facing=1, mood='happy', look=(1, -.1))
        else:
            bison40(c, w * .58, g + h * .05, h * .72, 1.0, -1, 1, 4, hat=False, look=(.2, -.9), lid=.45, tail=1.0)
            c.save(); c.translate(w * .17, h * .24); c.rotate(-.35)
            for dx, a_ in ((-h * .10, -.22), (h * .10, .25)): c.save(); c.translate(dx, 0); c.rotate(a_); line(c, [(0, -h * .40), (0, 0)], h * .085, INK); line(c, [(0, -h * .40), (0, 0)], h * .055, rgb('F2C9A4')); line(c, [(0, -h * .40), (0, -h * .20)], h * .105, INK); line(c, [(0, -h * .40), (0, -h * .20)], h * .072, rgb('3A4468')); rr(c, -h * .045, -h * .02, h * .15, h * .075, h * .030); fill_stroke(c, rgb('E8475F'), 6); c.restore()
            c.restore(); [line(c, [(w * (.10 + .10 * j), h * .46), (w * (.12 + .095 * j), h * .60)], 7, PAPER, .9) for j in range(3)]
            oval(c, w * .36, h * .66, h * .085, h * .022, .5); fill_stroke(c, rgb('F7F2E2'), 5)
    return pic
def know40(c, x, y, i, k, t):
    """A picture on the board: one of us, looking calm."""
    if k <= .01: return
    w = 236; z = max(.02, out_back(k, 1.6)); c.save(); c.translate(x, y); c.rotate((-.03, .02, -.015)[i]); c.scale(z, z); rr(c, -w / 2, -w * .62, w, w * 1.24, 10); fill_stroke(c, PAPER, 9); c.save(); c.rectangle(-w * .43, -w * .55, w * .86, w * .80); c.clip(); c.rectangle(-w, -w, 2 * w, 2 * w); fillc(c, ('9FD6EE', 'F6C98A', 'BFE3A8')[i])
    if i == 0: bust(c, 0, -w * .10, w * .22, t, mood='calm', pack=False)
    else:
        path(c, ('M', -w * .34, w * .5), ('C', -w * .32, w * .14, -w * .1, w * .12, 0, w * .12), ('C', w * .1, w * .12, w * .32, w * .14, w * .34, w * .5), 'Z'); fill_stroke(c, rgb(('', 'E8475F', '7A6BD0')[i]), 8); face26(c, 0, -w * .08, w * .205, (0, 11, 23)[i], mood='calm')
        if i == 1: path(c, ('M', -w * .21, -w * .19), ('C', -w * .1, -w * .25, w * .1, -w * .25, w * .21, -w * .19), ('L', w * .21, -w * .13), ('C', w * .1, -w * .19, -w * .1, -w * .19, -w * .21, -w * .13), 'Z'); fill_stroke(c, rgb('FFFFFF'), 6)
    c.restore(); c.rectangle(-w * .43, -w * .55, w * .86, w * .80); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); text(c, 'CALM', 0, w * .49, w * .22, INK); c.new_path(); c.arc(0, -w * .60, 13, 0, 7); fill_stroke(c, EMBER, 6); c.restore()
def sit40(c, x, y, s, i, t, hop=0.0, mood='calm'):
    hero(c, x, y - hop, s, feet=((-.07, 0), (.07, 0)), hands=((-.17, .10 - .12 * min(1, hop / 40)), (.17, .10 - .12 * min(1, hop / 40))), mood=mood, look=(-.6, .2), pack=False, blink=1.0 if (t * .7 + i * .33) % 2.6 < .1 else 0)

def rulesign40(c, x, y, w, k, ok, t, lit=1.0):
    """The sign for people: a thumb, and something large behind it. k: how far away it is (0 near, 1 far enough); ok: the tick or the cross."""
    h = w * 1.06; [(rr(c, x + q * w * .34 - 20, y + h * .3, 40, h, 8), fill_stroke(c, mt('6B4A34', lit), 11)) for q in (-1, 1)]; rr(c, x - w / 2, y - h / 2, w, h, 46); fill_stroke(c, mt('6B4430', lit), 15); rr(c, x - w / 2 + 20, y - h / 2 + 20, w - 40, h - 40, 32); c.set_source_rgb(*mt('FFF3DC', lit)); c.set_line_width(8); c.stroke(); text(c, 'RULE OF THUMB', x, y - h / 2 + w * .155, w * .108, mt('FFF3DC', lit))
    c.save(); rr(c, x - w / 2 + 30, y - h / 2 + w * .20, w - 60, h - w * .235, 24); c.clip(); c.rectangle(x - w, y - w, 2 * w, 2 * w); fillc(c, mt('BFE0F2', lit)); c.rectangle(x - w, y + w * .10, 2 * w, w); fillc(c, mt('9CCB62', lit)); z = lerp(w * .62, w * .150, k); yy = lerp(y + w * .30, y + w * .055, k); bison40(c, x - w * .07 - z * .05, yy, z, t, 1, max(.9, lit), 4, hat=False, look=(.5, 0), shadow=False); thumbup40(c, x - w * .07, y - w * .06, w * .150, max(.9, lit)); c.restore()
    if ok > 0: tick_(c, x + w * .36, y - h * .06, w * .13, ok)
    elif k < .2: cross_(c, x + w * .34, y - h * .10, w * .11, 1)
def screen40(c, x, y, s, t, rot=0.0, lit=1.0, light=1.0):
    """His phone from behind, with its little light on. x, y: the middle; s: how high it is."""
    if light > .02: glow(c, x - s * .16, y - s * .36, s * 2.4, (.86, .93, 1), .75 * light)
    c.save(); c.translate(x, y); c.rotate(rot); rr(c, -s * .27, -s * .5, s * .54, s, s * .09); fill_stroke(c, mt('3E4A8C', lit), s * .05, mink(lit)); rr(c, -s * .22, -s * .45, s * .19, s * .26, s * .05); fill_stroke(c, mt('2A3060', lit), s * .025, mink(lit)); oval(c, -s * .125, -s * .375, s * .045, s * .045); fillc(c, mt('9FC8F0', lit)); oval(c, -s * .125, -s * .260, s * .034, s * .034); fillc(c, (1, 1, 1) if light > .3 else mt('8890B8', lit)); c.restore(); (glow(c, x - s * .125, y - s * .26, s * .5, (1, 1, 1), light) if light > .02 else None)

# ---------------- 3:12 AM ----------------
def bed40(c, x, y, s, lit, tod='late'):
    """Where the smallest one was lying: the grass is flat, and small prints lead away."""
    P = TOD40[tod]; soft(c, x, y, s * .62, s * .13, mix(rgb(P['tuft']), (1, 1, 1), .30), .62); oval(c, x, y, s * .46, s * .085); fillc(c, mix(rgb(P['grass'][1]), rgb(P['tuft']), .75), .85); R = random.Random(3); [line(c, [(x + s * R.uniform(-.40, .40), y + s * R.uniform(-.06, .06)), (x + s * R.uniform(-.40, .40), y + s * R.uniform(-.06, .06))], 3, mix(rgb(P['tuft']), (1, 1, 1), .25), .6) for _ in range(14)]
    c.set_dash([s * .05, s * .035]); oval(c, x, y, s * .52, s * .115); c.set_source_rgba(*SUN, .85); c.set_line_width(s * .016); c.set_line_cap(cairo.LINE_CAP_BUTT); c.stroke(); c.set_dash([])
def hprint40(c, x, y, s, rot, lit=1.0, a=1.0):
    """The print of a small hoof."""
    c.save(); c.translate(x, y); c.rotate(rot); [(path(c, *flip_x([('M', s * .04, s * .5), ('C', s * .04, -s * .1, s * .10, -s * .5, s * .22, -s * .55), ('C', s * .44, -s * .35, s * .48, s * .3, s * .40, s * .5), 'Z'], k)), fillc(c, (.02, .03, .08), a)) for k in (-1, 1)]; c.restore()
def sleeper40(c, x, y, s, t, lit, kind, face=1, tod='late', blink=1.0):
    """Lying in the grass."""
    bison40(c, x, y, s, t, face, lit, kind, lying=True, blink=blink, nod=.45, shadow=False, hat=True); P = TOD40[tod]; R = random.Random(kind); [line(c, [(x + dx, y + s * .10), (x + dx + R.uniform(-9, 9), y - s * R.uniform(.02, .12))], 5, mix(rgb(P['grass'][1]), rgb(P['tuft']), R.random())) for dx in np.arange(-s * .85, s * 1.0, 13)]; c.rectangle(x - s * .9, y + s * .07, s * 1.95, s * .06); lgrad(c, 0, y + s * .06, 0, y + s * .13, ((0, rgb(P['grass'][1]), .9), (1, rgb(P['grass'][1]), 0))); c.fill()
def number40(c, n, x, y, u, col=PAPER, s=120):
    k = out_back(min(1, u / .18), 1.8) if u > 0 else 0
    if k > .02: c.save(); c.translate(x, y); c.scale(k, k); text(c, n, 0, s * .34, s, col, stroke=s * .13); c.restore()
def grin40(c, x, y, s, t, on=1.0, rot=0.0):
    """The phone in the mouth of the calf. Drawn about its lips, one unit is half a head."""
    c.save(); c.translate(x, y); c.rotate(rot); rr(c, -s, -s * .50, 2 * s, s, s * .16); fill_stroke(c, rgb('3E4A8C'), s * .12); rr(c, -s * .84, -s * .36, s * 1.68, s * .72, s * .07); fillc(c, mix(rgb('10142E'), rgb('DDF0FF'), on)); (glow(c, 0, 0, s * 2.2, (.8, .92, 1), .35 * on) if on > .1 else None); c.restore()
def warm40(c, x, y, r, a=.5): glow(c, x, y, r, rgb('FFB85A'), a)
def snap40(i, t=0.0):
    """What a phone photographs when a tongue pushes the button. 0: a nose. 1: an eye. 2: somebody (two bare feet, and a lamp, far too bright). 3: everybody."""
    def fn(c):
        if i == 0: c.rectangle(-276, -526, 552, 1052); fillc(c, 'C4632E'); c.save(); c.translate(0, -300); c.rotate(-.12); cface40(c, 0, -330, 760, .4, lit=1.0, look=(0, .6)); c.restore()
        elif i == 1: c.rectangle(-276, -526, 552, 1052); fillc(c, 'D9793F'); wool40(c, [(-400, -700), (400, -700), (420, -260), (0, -190), (-420, -270)], 120, 46, 3, .5); fill_stroke(c, rgb('B8602F'), 26); beye40(c, 20, 60, 210, (-.4, -.3), .05, 0, 1, 0, 1, 1.0, rgb(RED)); [(oval(c, x, y, 13, 13), fillc(c, 'A9532B')) for x, y in ((-170, 380), (-90, 430), (170, 400))]
        elif i == 2:
            c.rectangle(-276, -526, 552, 1052); fillc(c, '0B1230'); c.rectangle(-276, 262, 552, 300); lgrad(c, 0, 262, 0, 520, ((0, 'C9A860', 1), (1, '3A3E44', 1))); c.fill(); glow(c, 30, -210, 800, SUN, .9); glow(c, 30, -210, 440, SUN_L, 1); glow(c, 30, -210, 260, (1, 1, .95), 1); dk = (.05, .05, .12); path(c, ('M', -96, -330), ('C', -120, -160, -150, -40, -168, 66), ('C', -60, 82, 110, 82, 208, 62), ('C', 186, -50, 150, -170, 136, -330), 'Z'); lgrad(c, 0, -250, 0, 60, ((0, dk, 0), (.45, dk, .20), (1, dk, .92))); c.fill()
            for k in (-1, 1): X = k * 78 + 20; line(c, [(X, 50), (X, 282)], 58, dk); oval(c, X + k * 10, 304, 52, 27); fillc(c, dk); [(oval(c, X + k * 10 - 38 + 19 * j, 324 - 3 * abs(j - 2), 11, 10), fillc(c, dk)) for j in range(5)]
        else:
            c.save(); c.rectangle(-276, -526, 552, 1052); c.clip(); c.save(); c.scale(.72, .72); c.translate(-560, -1010); meadow40(c, .4, 'late', pool=(560, 900, 620, 1), twinkle=False); tent40(c, 560, 900, 470, .4, .80, 1, open_=1, inside=lambda c_, w, h: bust(c_, 0, -h * .36, 46, .4, mood='shock', pack=False, look=(0, .3), sun=0.0)); c.restore()
            for x, y, r, n in ((-222, 40, 58, 3), (222, 40, 58, 1), (-120, 84, 60, 8), (118, 84, 60, 9)): bface40(c, x, y, r, .4 + n, lit=.92, kind=n, lid=.18, smile=1.6)
            bface40(c, -190, 210, 84, .4, lit=.98, kind=0, lid=.12, smile=1.6); bface40(c, 214, 214, 84, 1.4, lit=.98, kind=5, smile=1.6); bface40(c, 60, 250, 98, .4, guide=True, lit=1.0, lid=.34, smile=1.6, badge=False); cface40(c, -86, 400, 116, .4, lit=1.0, talk=.9, wide=.35, lid=0, tilt=-.16, ears=.4); c.restore(); glow(c, 0, 120, 760, (.92, .96, 1), .16)
    return fn

# ---------------- morning ----------------
def walkers40(c, t, y, X, s, lit=1.0, v=6.0, face=1):
    """Some of them, on their way."""
    for i, x in enumerate(X): bison40(c, x, y + 7 * math.sin(i * 2.1), s * (1 + .06 * math.sin(i * 1.7)), t, face, lit, (i * 3 + 1) % 10, ph=t * v + i * 1.3, look=(.4, 0), nod=.1 * math.sin(i * 1.3))
def tentwall40(c, t, sun=1.0):
    """Inside his tent, early in the morning."""
    C = rgb(CLOTH); c.rectangle(-300, -300, W + 600, H + 600); g = cairo.RadialGradient(250, 520, 60, 300, 700, 1400); g.add_color_stop_rgb(0, *mix(C, rgb('FFF0C4'), .72 * sun)); g.add_color_stop_rgb(.5, *mix(C, rgb('FFC271'), .35 * sun)); g.add_color_stop_rgb(1, *mix(C, rgb('8A3030'), .45)); c.set_source(g); c.fill()
    for k in (-1, 1): c.new_path(); c.move_to(540 + k * 690, 1700); c.curve_to(540 + k * 600, 900, 540 + k * 330, 380, 540 - k * 260, 120); c.set_source_rgba(*INK, .55); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgba(*rgb('F2D6A8'), .9); c.set_line_width(11); c.stroke()
    c.rectangle(-300, 1560, W + 600, 700); fillc(c, mix(C, INK, .60)); line(c, [(-300, 1560), (W + 300, 1560)], 14, INK, .8)
def meshwin40(c, x, y, w, h, fn):
    """A window with a net in it."""
    c.save(); rr(c, x, y, w, h, 70); c.clip(); fn(c); c.set_source_rgba(*INK, .10); c.set_line_width(2); c.new_path(); [(c.move_to(x, yy), c.line_to(x + w, yy)) for yy in range(int(y), int(y + h), 14)]; [(c.move_to(xx, y), c.line_to(xx, y + h)) for xx in range(int(x), int(x + w), 14)]; c.stroke(); c.restore(); rr(c, x, y, w, h, 70); c.set_source_rgb(*INK); c.set_line_width(24); c.stroke_preserve(); c.set_source_rgb(*mix(rgb(CLOTH), rgb('8A3030'), .35)); c.set_line_width(10); c.stroke()
def wrist40(c, x, y, s, lab='5:38', rot=0.0):
    """A watch."""
    c.save(); c.translate(x, y); c.rotate(rot); rr(c, -s * .34, -s * .9, s * .68, s * 1.8, s * .12); fill_stroke(c, rgb('3A3F66'), s * .09); rr(c, -s * .52, -s * .42, s * 1.04, s * .84, s * .16); fill_stroke(c, rgb('E8ECFA'), s * .10); text(c, lab, 0, s * .15, s * .44, INK); c.restore()
def toursign40(c, x, y, w, lit=1.0, rot=0.0):
    woodboard40(c, x, y, w, w * .62, lit, 420, rot=rot); c.save(); c.translate(x, y); c.rotate(rot); text(c, 'WILD HUMAN', 0, -w * .115, w * .150, mt('FFE9B8', lit), stroke=9); text(c, 'TOURS', 0, w * .040, w * .150, mt('FFE9B8', lit), stroke=9); text(c, 'NEXT ONE 9:00 PM', 0, w * .195, w * .090, mt(SUN, lit), stroke=8); c.restore()
def rope40(c, X, y, h, lit=1.0):
    """Posts and a red rope, for people who queue."""
    ink = mink(lit); [(rr(c, x - 8, y - h, 16, h, 5), fill_stroke(c, mt('E8B84A', lit), 7, ink), c.new_path(), c.arc(x, y - h, 16, 0, 7), fill_stroke(c, mt('FFD76A', lit), 7, ink)) for x in X]
    for a, b in zip(X, X[1:]): P = [(lerp(a, b, i / 14), y - h * .82 + h * .30 * math.sin(math.pi * i / 14)) for i in range(15)]; line(c, P, 21, ink); line(c, P, 10, mt('D8344A', lit))

if __name__ == '__main__':
    import sys
    def draw(c, n):
        n = int(n); c.set_source_rgb(*rgb('3A4A6E') if n < 4 else rgb('8FB26A')); c.paint()
        if n == 0: bface40(c, 540, 700, 230, .4, guide=True, talk=.0)
        elif n == 1: bface40(c, 540, 700, 230, .4, kind=0, lid=.2)
        elif n == 2: bison40(c, 540, 900, 700, .4, guide=True); bison40(c, 540, 1700, 700, .4, kind=1, tail=1)
        elif n == 4: cface40(c, 540, 600, 230, .4); calf40(c, 300, 1500, 420, .4); cfront40(c, 800, 1500, 440, .4, talk=.6)
        elif n == 5: back40(c, 280, 900, 560, .4, kind=0); back40(c, 800, 900, 560, .4, kind=4, tail=1); back40(c, 540, 1700, 640, .4, guide=True, tail=1); calf40(c, 250, 1700, 300, .4, ph=1.0, tail=1)
        elif n in (6, 7, 8, 9): tod = ('dusk', 'night', 'dawn', 'day')[n - 6]; meadow40(c, .4, tod, pool=(540, 1010, 620, 1) if n < 8 else None); tent40(c, 540, 1010, 420, .4, TOD40[tod]['lit'], 1 if n < 8 else .1, shade=(lambda c_, w, h: shadowman40(c_, w, h, .4, arms=((-2.4, .9), (2.3, -2.2)), z=1.15)) if n < 8 else None, bowk=1 if n == 7 else 0); fore40(c, .4, 1600, tod)
        elif n == 10:
            c.set_source_rgb(.10, .18, .26); c.paint(); ttop40(c, 540, 800, 150); [btop40(c, 540 + 400 * math.cos(i * 6.283 / 20), 800 + 400 * math.sin(i * 6.283 / 20), 150, i * 6.283 / 20 + math.pi, .7, i, guide=i == 8, calf=i == 9) for i in range(20)]; dashes40(c, (540, 730), (540, 500), 1)
        elif n == 11: hoofup40(c, 300, 500, 260); thumbup40(c, 760, 500, 130); woodboard40(c, 540, 1500, 700, 360)
        elif n == 3: front40(c, 300, 1000, 640, .4, kind=7); front40(c, 800, 1000, 640, .4, kind=5, hoof=1); front40(c, 540, 1800, 740, .4, guide=True)
    stills(draw, [float(a) for a in sys.argv[2:]] or [0, 1, 2, 3], sys.argv[1], 4, .5)
