"""Set pieces for a beach with a rip current (night 24): the open sea from the water with a current that runs to the horizon, breakers with a gap in them, the shore from the side, from above and cut open under water, a lifeguard tower,
an arm that waves far out, a big sun behind it, him swimming, floating, crawling out, things that float (cooler, beach ball, ring, flamingo), things full of water (bucket, fishbowl, diving helmet, vase, bathtub), a race against a current,
a help sign, a patrol helicopter's light, and an octopus who is a lifeguard (whole, bust, single arms)."""
from assets import *
from assets_moose import path, flip_x, rrect_, mt, mink
from assets_ice import lgrad, soft, sun_, rays, ripples, splash, drops
from assets_ski import cross_, tick_, shake
from assets_sea import pill, starfish, crab

T24 = {      # sky from the top down, sea from the horizon to us, foam, sand (dry, middle, shade), wet sand
 'sunset': dict(sky=('2B2272', '7C3790', 'E9567E', 'FF9352', 'FFD27C'), sea=('FFC06C', 'E8707C', '84468F', '34347C', '1A1F55'), foam='FFEBD6', glint='FFE7A0', sand=('F0B488', 'C27F8C', '6E4780'), wet='A15F82', cloud='FF9E7E', palm='4B2A60', star=0.0, lit=.94),
 'dusk':   dict(sky=('0B1140', '262A7C', '73469C', 'D26A8E', 'F7A57E'), sea=('E08A88', '7B4A92', '373A80', '1B2560', '0E1540'), foam='D9CFF5', glint='FFC9A0', sand=('A57A9E', '6E5590', '37316A'), wet='5B4888', cloud='C06A96', palm='231B52', star=.35, lit=.80),
 'night':  dict(sky=('040920', '081741', '10305C', '1C5472', '2C7C88'), sea=('2F858E', '124D66', '0A3049', '06203A', '031228'), foam='86EFE4', glint='9FF7EC', sand=('6073AE', '3E4C8C', '1D2558'), wet='2F3F7C', cloud='27607A', palm='0B1538', star=1.0, lit=.72),
 'dawn':   dict(sky=('4A7CD8', '86AEEE', 'C9BDEB', 'F9B9C6', 'FFDCC0'), sea=('BFE9EE', '6AD3D3', '2BB0BC', '178AA6', '106A90'), foam='FFFFFF', glint='FFFFFF', sand=('FFEABF', 'F7CF95', 'DDA574'), wet='D8B08C', cloud='FFE3DA', palm='2C7C70', star=0.0, lit=1.0),
}
_c24 = {}
def pal24(a, b=None, k=0.0):
    """One of the lights, or a blend of two."""
    P = T24[a]; f = lambda P: {q: ([rgb(x) for x in v] if isinstance(v, tuple) else rgb(v) if isinstance(v, str) else v) for q, v in P.items()}; P = f(P)
    if not b or k <= .001: return P
    Q = f(T24[b]); m = lambda x, y: [mix(p, q, k) for p, q in zip(x, y)] if isinstance(x, list) else mix(x, y, k) if isinstance(x, tuple) else lerp(x, y, k); return {q: m(P[q], Q[q]) for q in P}
def ramp24(cols, v):
    """A colour on a list of colours, v from 0 to 1."""
    v = clamp(v) * (len(cols) - 1); i = min(len(cols) - 2, int(v)); return mix(cols[i], cols[i + 1], v - i)
def sm24(t, sp, ph=0.0): return math.sin(t * sp + ph)

# ---------------- sky and open sea ----------------
def _sky24(tod, hz, w=1500):
    key = ('sky', tod, hz)
    if key in _c24: return _c24[key]
    P = pal24(tod); s, c = surface(w, hz + 40); n = len(P['sky']); R = random.Random(24); c.set_source_rgb(*P['sky'][0]); c.paint(); g = cairo.LinearGradient(0, 0, 0, hz)
    for i, q in enumerate(P['sky']): g.add_color_stop_rgb((0, .34, .62, .84, 1)[i], *q)
    c.set_source(g); c.paint()
    if P['star'] > 0:
        for _ in range(int(330 * P['star'])): r = R.uniform(1, 3); c.new_path(); c.arc(R.uniform(0, w), hz * R.random() ** 1.1 * .92, r, 0, 2 * math.pi); fillc(c, (1, 1, 1), R.uniform(.25, .95) * min(1, P['star'] + .2))
    for i in range(11):      # long flat clouds, lit from below
        y = hz * R.uniform(.30, .93); x = R.uniform(-80, w); L_ = R.uniform(170, 460) * (1.25 - .5 * y / hz); h = R.uniform(9, 24); q = mix(ramp24(P['sky'], y / hz), P['cloud'], .75 if tod != 'night' else .5)
        for j in range(5): dx = R.uniform(-.5, .5) * L_; rr(c, x + dx - L_ * .25, y + R.uniform(-1.2, 1.2) * h, L_ * R.uniform(.35, .7), h * R.uniform(.7, 1.1), h); fillc(c, q, .26)
        rr(c, x - L_ * .38, y + h * .3, L_ * .76, h * .55, h); fillc(c, mix(q, (1, 1, .92), .35), .30)
    _c24[key] = s; return s
def sky24(c, tod, hz, tod2=None, k=0.0, dx=-210):
    c.set_source_surface(_sky24(tod, hz), dx, 0); c.get_source().set_extend(cairo.EXTEND_PAD); c.rectangle(-500, -500, W + 1000, hz + 520); c.fill()
    if tod2 and k > .002: c.save(); c.rectangle(-500, -500, W + 1000, hz + 520); c.clip(); c.set_source_surface(_sky24(tod2, hz), dx, 0); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint_with_alpha(k); c.restore()
def crest24(x, t, v, i, chop=1.0):
    """Height of wave row i at x. v: 0 at the horizon, 1 next to us."""
    a = (1.2 + 15 * v) * chop; k = .055 - .043 * v ** .6; return a * (.62 * math.sin(x * k + i * 1.9 + t * (1.0 + .5 * (i % 3))) + .38 * math.sin(x * k * 2.3 - i * 2.7 - t * 1.3))
def sea24(c, t, P, hz, y1=H, n=22, chop=1.0, drift=0.0, x0=-60, x1=W + 60, glint=None, power=1.75, crest=1.0):
    """Water from the horizon to the bottom, in sheets that rock. drift: rows per second, away from us (+) or toward us (-). glint: x of the light on it."""
    lgrad(c, 0, hz, 0, y1, [(i / 4 if i else 0, q) for i, q in enumerate(P['sea'])]); c.rectangle(-500, hz, W + 1000, y1 - hz + 600); c.fill(); ph = (-drift * t) % 1; step = 24
    for i in range(n + 1):
        u = (i + ph) / n
        if u <= .01: continue
        v = u ** power; y = hz + (y1 - hz) * v; j = i + math.floor(-drift * t); col = ramp24(P['sea'], v); col = mix(col, P['sea'][0], .10) if j % 2 else mix(col, P['sea'][-1], .10); Q = [(x, y + crest24(x, t, v, j % 97, chop)) for x in range(x0, x1 + step, step)]
        poly(c, Q + [(x1 + 40, y1 + 700), (x0 - 40, y1 + 700)]); c.set_source_rgba(*col, .62); c.fill()
        R = random.Random(j % 97)      # short bright edges on the crests
        for m in range(3 + (1 - v) * 3 > R.random() * 6 and 3 or 2):
            a = R.uniform(x0, x1); L_ = (26 + 190 * v) * R.uniform(.5, 1.1); al = (.20 + .34 * R.random()) * crest * (.55 + .45 * math.sin(t * 1.3 + m * 2 + j)); c.new_path(); [c.line_to(a + L_ * q / 6, y + crest24(a + L_ * q / 6, t, v, j % 97, chop) - 1) for q in range(7)]; c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_width(1.6 + 6 * v); c.set_source_rgba(*mix(P['foam'], P['sea'][0], .30), al); c.stroke()
    if glint is not None:
        R = random.Random(9)
        for i in range(54):
            v = R.random() ** 1.5; y = hz + 6 + (y1 * .86 - hz) * v; L_ = (30 + 150 * v) * R.uniform(.5, 1.2); a = max(0, math.sin(t * R.uniform(1.4, 3.6) + R.uniform(0, 6.28))); x = glint + R.uniform(-1, 1) * (34 + 150 * v); line(c, [(x - L_ / 2, y), (x + L_ / 2, y)], 3 + 8 * v, P['glint'], .88 * a * (1 - .5 * v))
def current24(c, t, x0, y0, x1, y1, w0, w1, P, a=1.0, n=26, v=.42, seed=3, bend=0.0):
    """Foam that shows where the water goes: streaks that run from (x0, y0), w0 wide, to (x1, y1), w1 wide. A river in the sea."""
    R = random.Random(seed)
    for i in range(n):
        u = (R.random() + t * v * R.uniform(.8, 1.25)) % 1; s = R.uniform(-1, 1); q = lambda u: (lerp(x0, x1, u) + s * lerp(w0, w1, u) / 2 + bend * math.sin(math.pi * u), lerp(y0, y1, u)); L_ = .05 + .07 * R.random(); m = abs(w1 / w0) if abs(w1) < abs(w0) else 1; z = lerp(1, max(.05, m), u); al = a * min(1, 6 * u, 5 * (1 - u)) * R.uniform(.35, .95)
        line(c, [q(u), q(min(1, u + L_ * .5)), q(min(1, u + L_))], (3 + 11 * R.random()) * z, P['foam'], al)

def river24(c, t, x0, y0, w0, x1, y1, w1, P, a=1.0, v=.42, n=30, seed=3):
    """The current as a road on the sea: from (x0, y0), w0 wide, to (x1, y1) far away, with foam along both banks. Everything on it runs away from us."""
    E = lambda s_, u: (lerp(x0, x1, u) + s_ * lerp(w0, w1, u) / 2, lerp(y0, y1, u)); f = lambda q: 1 - (1 - q) ** 2.1; R = random.Random(seed); poly(c, [E(-1, f(i / 14)) for i in range(15)] + [E(1, f(i / 14)) for i in range(14, -1, -1)]); lgrad(c, 0, y0, 0, y1, ((0, P['foam'], .20 * a), (.6, P['foam'], .16 * a), (1, P['foam'], .05 * a))); c.fill()
    for i in range(n):
        for s_ in (-1, 1): q = (i / n + t * v * .5 + R.uniform(-.02, .02)) % 1; u = f(q); z = lerp(1, .07, u); x, y = E(s_ * R.uniform(.92, 1.06), u); r = 19 * z * R.uniform(.5, 1.15); oval(c, x, y, r * 1.9, r * .75); fillc(c, P['foam'], a * .85 * min(1, 8 * (1 - q), 8 * q))
    for i in range(16): q = (R.random() + t * v * R.uniform(.55, .8)) % 1; u = f(q); u2 = f(min(1, q + .045)); s_ = R.uniform(-.72, .72); line(c, [E(s_, u), E(s_, u2)], 9 * lerp(1, .10, u), P['foam'], a * .50 * min(1, 6 * (1 - q), 8 * q))
# ---------------- the one who waves ----------------
OCT, OCTD, OCTL, SUCK = rgb('FF6F7D'), rgb('C93E62'), rgb('FFA79A'), rgb('FFE3CF')
def curve24(P, n=12):
    """A smooth line through the points."""
    out = []; Q = [P[0]] + list(P) + [P[-1]]
    for i in range(1, len(Q) - 2):
        a, b, d, e = Q[i - 1:i + 3]
        for j in range(n): u = j / n; out.append(tuple(.5 * (2 * b[k] + (d[k] - a[k]) * u + (2 * a[k] - 5 * b[k] + 4 * d[k] - e[k]) * u * u + (3 * b[k] - a[k] - 3 * d[k] + e[k]) * u ** 3) for k in (0, 1)))
    return out + [P[-1]]
def tentacle24(c, P, w0, w1, lit=1.0, suck=1.0, side=1, club=1.35, sil=None, lw=None, n=11, curl=0.0):
    """An arm along the points P, w0 thick at its root and w1 at its tip, with a rounded end like a mitten. side: on which side the suckers sit. sil: one flat colour instead."""
    Q = curve24(P, n); m = len(Q) - 1; lw = lw or max(3, w0 * .13); L_, R_ = [], []; N = []
    for i, (x, y) in enumerate(Q):
        a, b = Q[max(0, i - 1)], Q[min(m, i + 1)]; d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; nx, ny = -(b[1] - a[1]) / d, (b[0] - a[0]) / d; u = i / m; w = lerp(w0, w1, u ** .85) * (1 + (club - 1) * ease(ramp(u, .80, .97))) / 2; N.append((nx, ny, w)); L_.append((x + nx * w, y + ny * w)); R_.append((x - nx * w, y - ny * w))
    ex, ey = Q[-1]; ax, ay = Q[-2]; an = math.atan2(ey - ay, ex - ax); wt = N[-1][2]; cap_ = [(ex + math.cos(an + q) * wt, ey + math.sin(an + q) * wt) for q in (1.2, .8, .4, 0, -.4, -.8, -1.2)]
    def body(): poly(c, L_ + cap_ + R_[::-1])
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    if sil is not None: body(); fillc(c, sil); return Q
    body(); lgrad(c, Q[0][0] - w0, 0, Q[0][0] + w0, 0, ((0, mt(OCTL, lit)), (.55, mt(OCT, lit)), (1, mt(OCTD, lit)))); c.fill()
    c.save(); body(); c.clip(); poly(c, [(x - s_ * side * w * .30 if False else x + nx * w * side * .28, y + ny * w * side * .28) for (x, y), (nx, ny, w), s_ in zip(Q, N, [1] * len(Q))] + [(x + nx * w * side * 1.6, y + ny * w * side * 1.6) for (x, y), (nx, ny, w) in list(zip(Q, N))[::-1]]); fillc(c, mt(SUCK, lit), .92)
    if suck > .05:
        d = 0
        for i in range(1, m):
            d += math.hypot(Q[i][0] - Q[i - 1][0], Q[i][1] - Q[i - 1][1]); (nx, ny, w), (x, y) = N[i], Q[i]
            if d > w * 1.15: d = 0; r = w * .36; px, py = x + nx * w * side * .68, y + ny * w * side * .68; c.new_path(); c.arc(px, py, r, 0, 2 * math.pi); fillc(c, mt('F6A7A0', lit)); c.new_path(); c.arc(px, py, r * .52, 0, 2 * math.pi); fillc(c, mt(OCTD, lit), .85)
    c.restore(); body(); c.set_source_rgb(*mink(lit)); c.set_line_width(lw); c.stroke(); return Q
def wavearm24(c, x, y, s, t, mode='wave', sil=None, lit=.8, suck=0.0, k=1.0, foam=(1, 1, 1), ring=1.0, ph=0.0, lean=0.0, rate=5.2):
    """One arm out of the water, s high. mode: wave, beckon, down. k: how far it is up. Far away it could be anybody."""
    if ring > .02: ripples(c, x, y, t, s * .62, 3, .20, .75 * ring, 1.7, foam)
    if k <= .02: return
    a = lean + (.46 * math.sin(t * rate + ph) if mode == 'wave' else .10 * math.sin(t * 2)); L_ = s * k; c.save(); c.rectangle(x - 3 * s, y - 3 * s, 6 * s, 3 * s + 1); c.clip()
    if mode == 'beckon': q = .5 + .5 * math.sin(t * 5.4); P = [(x - s * .02, y + s * .3), (x, y - L_ * .30), (x + s * .03, y - L_ * .62), (x + s * lerp(.04, -.04, q), y - L_ * lerp(.90, .86, q)), (x + s * lerp(.0, -.20, q), y - L_ * lerp(1.08, .96, q)), (x + s * lerp(-.06, -.36, q), y - L_ * lerp(1.20, .84, q))]
    else: P = [(x, y + s * .3), (x + math.sin(a * .25) * L_ * .30, y - L_ * .30), (x + math.sin(a * .55) * L_ * .60, y - L_ * .60), (x + math.sin(a) * L_ * .92, y - math.cos(a) * L_ * .92), (x + math.sin(a * 1.25) * L_ * 1.10, y - math.cos(a * 1.1) * L_ * 1.10)]
    Q = tentacle24(c, P, s * .24, s * .15, lit, suck, 1, 1.95, sil, s * .035); (ax, ay), (bx, by) = Q[-9], Q[-3]; b = math.atan2(by - ay, bx - ax) + 1.15; tx, ty = lerp(ax, bx, .55), lerp(ay, by, .55); T_ = [(tx, ty), (tx + math.cos(b) * s * .15, ty + math.sin(b) * s * .15), (tx + math.cos(b - .5) * s * .235, ty + math.sin(b - .5) * s * .235)]
    if sil is not None: line(c, T_, s * .10, sil)
    c.restore()

# ---------------- him, wet ----------------
def drip24(c, x, y, r, t, seed=2):
    """Water runs off his cap, left and right of the face."""
    for i, (dx, y0) in enumerate(((-1.10, -.30), (1.12, .05), (1.46, -.22))): v = (t * (.9 + .13 * i) + i * .37) % 1; px, py = x + dx * r, y + r * (y0 + 1.25 * v * v); path(c, ('M', px, py - r * .15), ('C', px + r * .10, py, px + r * .07, py + r * .10, px, py + r * .10), ('C', px - r * .07, py + r * .10, px - r * .10, py, px, py - r * .15), 'Z'); fill_stroke(c, rgb('BFF1FA'), r * .035)
def inwater24(c, x, y, r, t, P, hands=None, bends=(1, -1), front=(True, True), deep=1.35, bob=1.0, ring=1.0, foam=1.0, tilt=0.0, wet=1.0, under=1.0, **face):
    """Waist up in the water. y: his head; the water line is deep head sizes under it."""
    b = bob * r * .07 * math.sin(t * 2.3); yy = y + b; wl = y + r * deep; face.setdefault('halo', False)
    c.push_group(); bust(c, x, yy, r, t, hands=hands, bends=bends, front=front, pack=False, tilt=tilt, **face); g = c.pop_group()
    c.save(); poly(c, [(x - 9 * r, y - 9 * r), (x + 9 * r, y - 9 * r), (x + 9 * r, wl)] + [(x + q * r * .3, wl + r * .06 * math.sin(q * 1.4 + t * 4)) for q in range(12, -13, -1)] + [(x - 9 * r, wl)]); c.clip(); c.set_source(g); c.paint(); c.restore()
    if under > .02: c.save(); c.rectangle(x - 9 * r, wl, 18 * r, 9 * r); c.clip(); m = cairo.LinearGradient(0, wl, 0, wl + r * 2.6); m.add_color_stop_rgba(0, 0, 0, 0, .26); m.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); c.mask(m); c.restore()
    if ring > .02: ripples(c, x, wl, t, r * 2.7, 3, .20, .85 * ring, 1.5, P['foam'])
    if foam > .02:
        for i in range(9): u = i / 8 * 2 - 1; oval(c, x + u * r * 1.30, wl + r * (.07 + .05 * math.sin(i * 2.1 + t * 5)), r * (.24 - .06 * abs(u)), r * .10); fillc(c, P['foam'], .92 * foam)
    if wet > .02: drip24(c, x, yy, r, t)
    return wl

# ---------------- the beach, looking out: breakers left and right, and a gap ----------------
YS24 = 1120      # where the sand begins in front of us
def gap24(y, hz=640): v = clamp((y - hz) / (YS24 - hz)); return 540 - lerp(34, 205, v), 540 + lerp(34, 205, v)      # the edges of the smooth lane at height y
def sand24(c, P, y, h=900, bend=16, seed=4, x0=-80, x1=W + 80):
    """Sand from the height y down, a little darker further down."""
    c.new_path(); c.move_to(x0, y + h); [c.line_to(x, y + bend * math.sin(x / 210 + .6)) for x in range(x0, x1 + 20, 20)]; c.line_to(x1, y + h); c.close_path(); lgrad(c, 0, y, 0, y + h * .8, ((0, P['sand'][0]), (.45, P['sand'][1]), (1, P['sand'][2]))); c.fill(); R = random.Random(seed)
    for i in range(90): v = R.random(); q = 1.5 + 5 * v; oval(c, R.uniform(x0, x1), y + 40 + (h - 40) * v, q * 1.6, q * .7); fillc(c, P['sand'][2] if i % 3 else mix(P['sand'][0], (1, 1, 1), .5), .35)
    for i in range(16): v = R.random(); yy = y + 60 + (h - 80) * v; L_ = 60 + 240 * v; x = R.uniform(x0, x1); c.new_path(); c.move_to(x, yy); c.curve_to(x + L_ * .3, yy - 8 - 12 * v, x + L_ * .7, yy - 8 - 10 * v, x + L_, yy); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(3 + 8 * v); c.set_source_rgba(*P['sand'][2], .22); c.stroke()
def lump24(c, P, col, seed=1, t=0.0, a=1.0):
    """Foam along a line of (x, y, thickness): one soft band with an uneven edge."""
    R = random.Random(seed); Q = []; 
    for (x0, y0, r0), (x1, y1, r1) in zip(P, P[1:]):
        m = max(1, int(math.hypot(x1 - x0, y1 - y0) / max(5, (r0 + r1) * .30)))
        for j in range(m): u = j / m; Q.append((lerp(x0, x1, u), lerp(y0, y1, u), lerp(r0, r1, u)))
    line(c, [(x, y) for x, y, r in Q], 2 * .62 * sum(r for *_, r in Q) / len(Q), col, a)
    for i, (x, y, r) in enumerate(Q): q = r * (.55 + .62 * R.random()) * (1 + .10 * math.sin(t * 2.6 + i * 1.7)); c.new_path(); c.save(); c.translate(x + r * .3 * math.sin(i * 2.1 + t * 1.4), y + r * .34 * math.sin(i * 1.3)); c.scale(1.25, 1); c.arc(0, 0, q, 0, 2 * math.pi); c.restore(); fillc(c, col, a)
def breaker24(c, t, P, y, h, x0, x1, seed=1, tl=1, tr=1, a=1.0):
    """One breaking wave between x0 and x1, h high, its foot at y. tl, tr: 1 if that end runs out flat."""
    n = max(6, int((x1 - x0) / 26)); f = lambda u: (ease(ramp(u, 0, .22)) if tl else 1) * (ease(ramp(1 - u, 0, .22)) if tr else 1); R = random.Random(seed); top = [(lerp(x0, x1, i / n), y - h * f(i / n) * (.90 + .10 * math.sin(i * 1.3 + seed + t * 1.7))) for i in range(n + 1)]
    c.push_group(); poly(c, top + [(x1, y + 3), (x0, y + 3)]); hi = mix(P['sea'][0], P['foam'], .25); lgrad(c, 0, y - h, 0, y, ((0, hi), (.5, ramp24(P['sea'], .30)), (1, mix(ramp24(P['sea'], .62), P['foam'], .10)))); c.fill()
    for i in range(int(n * .8)): u = R.random(); x = lerp(x0, x1, u); hh = h * f(u); line(c, [(x, y - hh * .86), (x + h * .10, y - hh * .20)], max(1.5, h * .035), P['foam'], .30)
    lump24(c, [(lerp(x0, x1, i / n), y - h * f(i / n) * .93 + h * .06, h * (.10 + .20 * f(i / n))) for i in range(n + 1)], P['foam'], seed, t, .97)
    lump24(c, [(lerp(x0, x1, i / n), y + h * .06, h * (.07 + .14 * f(i / n))) for i in range(n + 1)], P['foam'], seed + 7, t * .7, .93)
    c.pop_group_to_source(); c.paint_with_alpha(a)
def surf24(c, t, tod='sunset', sun=None, gap=1.0, rows=4, speed=.15, hz=640, tod2=None, k=0.0, calm=1.0, near=True):
    """Standing on the sand, looking out. Waves break left and right; in the middle nothing breaks. gap 0: they break everywhere."""
    P = pal24(tod, tod2, k); sky24(c, tod, hz, tod2, k)
    if sun: x, dy, r = sun; c.save(); c.rectangle(-300, -300, W + 600, hz + 301); c.clip(); sun_(c, x, hz + dy, r, t, 1); c.restore()
    sea24(c, t, P, hz, YS24 + 40, n=15, glint=sun[0] if sun else None, chop=.8, power=1.5)
    if calm > .02 and gap > .5:      # the smooth lane: it looks lovely
        Q = [(gap24(y, hz)[0] + 8 * math.sin(y * .03 + t), y) for y in range(hz + 6, YS24 + 41, 14)] + [(gap24(y, hz)[1] + 8 * math.sin(y * .03 - t), y) for y in range(YS24 + 40, hz + 5, -14)]; poly(c, Q); lgrad(c, 0, hz, 0, YS24, ((0, mix(P['sea'][0], (1, 1, 1), .35), .10 * calm), (1, mix(P['sea'][1], (1, 1, .9), .55), .50 * calm))); c.fill()
    ph = (t * speed) % 1
    for j in range(rows, -1, -1):
        u = (j + ph) / (rows + 1)
        if u > .97: continue
        y = hz + (YS24 - 26 - hz) * u ** 1.45 + 8; h = 8 + 92 * u ** 1.3; a = min(1, u * 5) * (1 if u < .86 else 1 - (u - .86) / .11 * .75); l, r = gap24(y, hz); sd = (j - math.floor(t * speed)) % 31
        if gap > .5: breaker24(c, t, P, y, h, -90, l + 10, sd, 0, 1, a); breaker24(c, t, P, y + 3, h * .96, r - 10, W + 90, sd + 40, 1, 0, a)
        else: breaker24(c, t, P, y, h, -90, W + 90, sd, 0, 0, a)
    if near:      # the last thin wash on wet sand
        w = 14 + 20 * math.sin(t * 1.2); c.new_path(); c.move_to(-90, YS24 + 130); [c.line_to(x, YS24 + 6 + w * .5 + 16 * math.sin(x / 210 + .6)) for x in range(-90, W + 100, 20)]; c.line_to(W + 90, YS24 + 130); c.close_path(); fillc(c, P['wet']); sand24(c, P, YS24 + 62); lump24(c, [(x, YS24 + 10 + w * .5 + 16 * math.sin(x / 210 + .6), 9 + 3 * math.sin(x * .02 + t)) for x in range(-80, W + 90, 30)], P['foam'], 6, t, .94)
    return P

# ---------------- the shore from the side ----------------
HS24 = 690
def edge24(u): return curve24([(1200, 1330), (900, 1215), (640, 1090), (380, 960), (120, 868), (-140, 812)], 8)[int(clamp(u) * 40)]
_EDGE = [(1200, 1330), (900, 1215), (640, 1090), (380, 960), (120, 868), (-140, 812)]
def shoreline24(t, off=0.0, lap=1.0):
    """The water's edge from the lower right to the upper left. off: moved up the beach (+) or into the sea (-)."""
    Q = curve24(_EDGE, 9); n = len(Q); out = []
    for i, (x, y) in enumerate(Q): u = i / (n - 1); z = lerp(1.0, .18, u); d = off * z + lap * z * (15 * math.sin(t * 1.15 + u * 2.2) + 5 * math.sin(u * 26 + t * .8)); out.append((x - d * .45, y + d * .9))
    return out
def shore24(c, t, tod='dusk', tod2=None, k=0.0, tower=True, off=1.0, palms=True, sunspot=None, glint=None, him=None):
    """The beach from the side: sand on the lower left, sea on the upper right. off: the sign of the lifeguards is out."""
    P = pal24(tod, tod2, k); hz = HS24; sky24(c, tod, hz, tod2, k)
    if sunspot: x, y, r, a = sunspot; c.save(); c.rectangle(-300, -300, W + 600, hz + 301); c.clip(); sun_(c, x, y, r, t, a); c.restore()
    sea24(c, t, P, hz, 1500, n=17, glint=glint, chop=.75, power=1.6)
    # a far headland
    c.new_path(); c.move_to(-60, hz + 6); [c.line_to(x, hz + 5 - max(0, 92 * math.sin((x + 60) / 520 * math.pi) ** .8 * (1 + .18 * math.sin(x / 31) + .10 * math.sin(x / 11))) if x < 460 else hz + 6) for x in range(-60, 470, 10)]; c.close_path(); fillc(c, mix(P['sky'][3], P['sand'][2], .62)); line(c, [(-60, hz + 6), (460, hz + 6)], 5, P['foam'], .35)
    w = lerp(0, 1, .5 + .5 * math.sin(t * 1.15)); E = shoreline24(t); B = shoreline24(0, 74, 0)
    for j, (o, a) in enumerate(((-118, .30), (-64, .5))): F = shoreline24(t * .8 + j, o - 18 * math.sin(t * .7 + j)); [line(c, F[i:i + 3], 11 * lerp(1, .3, i / len(F)), P['foam'], a) for i in range(0, len(F) - 3, 4)]
    poly(c, E + [(-200, 2100), (1300, 2100)]); fillc(c, P['wet'], .96); poly(c, B + [(-200, 2100), (1300, 2100)]); lgrad(c, 0, 830, 0, 1700, ((0, P['sand'][0]), (.40, P['sand'][1]), (1, P['sand'][2]))); c.fill(); R = random.Random(8)
    for i in range(120):
        v = R.random(); y = 900 + 900 * v; x = R.uniform(-60, W + 60)
        if y < 40 + 850 + (x / 1080) * 400: continue
        q = 1.5 + 5 * v; oval(c, x, y, q * 1.6, q * .7); fillc(c, P['sand'][2] if i % 3 else mix(P['sand'][0], (1, 1, 1), .5), .35)
    lump24(c, [(x, y - 2, 11 * lerp(1, .20, i / len(E)) * (.75 + .35 * math.sin(i * .7 + t))) for i, (x, y) in enumerate(E)], P['foam'], 5, t, .95)
    if palms:
        q = P['palm']; palm24(c, 34, 985, 430, q, .10, 5, t); palm24(c, -30, 1010, 520, mix(q, (0, 0, .05), .25), .14, 9, t)
    if tower: tower24(c, 196, 1010, 300, t, P['lit'], off)
    return P
def palm24(c, x, y, h, col, lean=0.0, seed=1, t=0.0):
    """A palm against the light. It moves a little."""
    R = random.Random(seed); sw = .012 * math.sin(t * 1.1 + seed); tx, ty = x + (lean + sw) * h, y - h; w = h * .034; path(c, ('M', x - w * 1.3, y), ('C', x - w, y - h * .4, tx - w, y - h * .7, tx - w * .5, ty), ('L', tx + w * .5, ty), ('C', tx + w * .4, y - h * .7, x + w, y - h * .4, x + w * 1.3, y), 'Z'); fillc(c, col)
    for i in range(10):
        a = -math.pi * (-.06 + 1.12 * i / 9) + R.uniform(-.07, .07) + sw * 4; L_ = h * R.uniform(.34, .45); ex, ey = tx + math.cos(a) * L_, ty + math.sin(a) * L_ * .60 + h * .15; mx, my = tx + math.cos(a) * L_ * .55, ty + math.sin(a) * L_ * .80 - h * .03
        path(c, ('M', tx, ty), ('C', lerp(tx, mx, .5), lerp(ty, my, .7), mx, my, ex, ey), ('C', mx + (ex - mx) * .1, my + h * .06, lerp(tx, mx, .6), lerp(ty, my, .5) + h * .065, tx, ty + h * .02), 'Z'); fillc(c, col)
        for j in range(6): u = .32 + .12 * j; px, py = lerp(lerp(tx, mx, u), lerp(mx, ex, u), u), lerp(lerp(ty, my, u), lerp(my, ey, u), u); poly(c, [(px - w * .5, py), (px + w * .5, py), (px + math.cos(a) * h * .025, py + h * .09)]); fillc(c, col)
    for k in (-1, 1): c.new_path(); c.arc(tx + k * h * .018, ty + h * .022, h * .021, 0, 2 * math.pi); fillc(c, col)
def tower24(c, x, y, s, t=0.0, lit=1.0, off=1.0, face=1, flag=True):
    """The lifeguards' hut on its legs. x, y: the sand under its middle; s: height. off: how far the OFF DUTY sign is down."""
    c.save(); c.translate(x, y); c.scale(s * face, s); lw = .018; ink = mink(lit); q = lambda col: mt(col, lit); fs = lambda col, k=1.0: fill_stroke(c, q(col), lw * k, ink); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for a, b in ((-.27, -.31), (.27, .31), (-.09, -.10), (.09, .10)): line(c, [(a, -.42), (b, 0)], .050, ink); line(c, [(a, -.42), (b, 0)], .026, q('E9DCC8'))
    line(c, [(-.29, -.10), (.29, -.36)], .030, ink); line(c, [(-.29, -.10), (.29, -.36)], .013, q('E9DCC8')); poly(c, [(.30, -.42), (.36, -.42), (.80, 0), (.72, 0)]); fs('D9C2A0'); [line(c, [(.38 + .07 * i, -.365 + .066 * i), (.43 + .07 * i, -.375 + .066 * i)], .010, ink) for i in range(5)]
    rr(c, -.38, -.46, .78, .055, .01); fs('F1E4CE'); rr(c, -.25, -.80, .50, .345, .012); fs('FFC23D'); rr(c, -.25, -.80, .50, .06, .01); c.set_source_rgba(*q('D98E1E'), .55); c.fill()
    rr(c, -.185, -.735, .20, .155, .012); fs('2E3F86', .8); poly(c, [(-.165, -.59), (-.10, -.72), (-.05, -.72), (-.115, -.59)]); fillc(c, (1, 1, 1), .22 * lit); rr(c, .06, -.735, .13, .275, .012); fs('F7F1E6', .8)
    poly(c, [(-.33, -.795), (-.22, -.955), (.22, -.955), (.33, -.795)]); fs('F0484F'); [line(c, [(-.33 + .11 * i, -.80), (-.24 + .08 * i, -.95)], .006, ink, .5) for i in range(1, 6)]
    for a in (-.37, -.13, .12, .37): line(c, [(a, -.455), (a, -.565)], .022, ink); line(c, [(a, -.455), (a, -.565)], .008, q('F7F1E6'))
    line(c, [(-.37, -.565), (.37, -.565)], .024, ink); line(c, [(-.37, -.565), (.37, -.565)], .010, q('F7F1E6'))
    if flag: line(c, [(.20, -.95), (.20, -1.24)], .018, ink); w = [(.20 + .20 * u, -1.225 + .012 * math.sin(u * 7 - t * 6) * u) for u in (0, .33, .66, 1)]; poly(c, w + [(a, b + .115) for a, b in w[::-1]]); fs('F0484F', .8)
    rr(c, -.235, -.905, .47, .085, .012); fs('FFF6E9', .7)
    if face > 0: text(c, 'LIFEGUARD', 0, -.836, .078, ink)
    if off > .02:
        yy = -.40 + (1 - out_back(off, 1.4)) * -.1; c.save(); c.translate(0, yy); c.rotate(.05 * math.sin(t * 1.6)); [line(c, [(k * .13, 0), (k * .13, .05)], .010, ink) for k in (-1, 1)]; rr(c, -.20, .045, .40, .13, .015); fs('FFF6E9', .8); (text(c, 'OFF DUTY', 0, .137, .088, q('E23A44')) if face > 0 else None); c.restore()
    c.restore()

# ---------------- arrows and signs ----------------
def flow24(c, P, w, col, k=1.0, t=0.0, a=1.0, head_=1.0, chev=True, ink=True):
    """A thick arrow along the points, k of it drawn, with chevrons that run along it."""
    Q = curve24(P, 12); D = [0]
    for p, q in zip(Q, Q[1:]): D.append(D[-1] + math.hypot(q[0] - p[0], q[1] - p[1]))
    if k <= .03: return
    L_ = D[-1] * k; at = lambda d: next(((lerp(Q[i][0], Q[i + 1][0], (d - D[i]) / (D[i + 1] - D[i] + 1e-6)), lerp(Q[i][1], Q[i + 1][1], (d - D[i]) / (D[i + 1] - D[i] + 1e-6)), math.atan2(Q[i + 1][1] - Q[i][1], Q[i + 1][0] - Q[i][0])) for i in range(len(Q) - 1) if D[i + 1] >= d), (*Q[-1], math.atan2(Q[-1][1] - Q[-2][1], Q[-1][0] - Q[-2][0])))
    h = w * 1.25 * head_; body = [at(max(0, L_ - h) * i / 24)[:2] for i in range(25)]; x, y, an = at(L_); c.push_group()
    def tip(g): c.save(); c.translate(x, y); c.rotate(an); poly(c, [(g * .9, 0), (-h - g * .3, -w * 1.02 - g), (-h - g * .3, w * 1.02 + g)]); c.restore()
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    if ink: line(c, body, w + 22, INK); tip(16); fillc(c, INK)
    line(c, body, w, col); tip(0); fillc(c, col)
    if chev:
        n = max(2, int(D[-1] / (w * 1.9)))
        for i in range(n):
            d = ((i + (t * 1.6) % 1) / n) * D[-1]
            if w * .4 < d < L_ - h * 1.1: px, py, b = at(d); c.save(); c.translate(px, py); c.rotate(b); line(c, [(-w * .16, -w * .26), (w * .14, 0), (-w * .16, w * .26)], w * .13, (1, 1, 1), .62); c.restore()
    c.pop_group_to_source(); c.paint_with_alpha(a)
def helpsign24(c, x, y, s, t=0.0, lit=1.0, k=1.0, post=1.0):
    """A yellow board at the beach: a hand up in the water means HELP."""
    c.save(); c.translate(x, y); c.scale(s * max(.02, k), s * max(.02, k)); ink = mink(lit); q = lambda col: mt(col, lit); lw = .022
    if post: line(c, [(0, .3), (0, 1.6)], .085, ink); line(c, [(0, .3), (0, 1.6)], .045, q('B98A5E'))
    rr(c, -.62, -.66, 1.24, 1.32, .09); fill_stroke(c, q('FFC93A'), lw * 1.3, ink); rr(c, -.55, -.59, 1.10, 1.18, .06); c.set_source_rgb(*ink); c.set_line_width(lw * .7); c.stroke()
    a = .42 * math.sin(t * 6); c.new_path(); c.arc(0, -.16, .115, 0, 2 * math.pi); fillc(c, ink); line(c, [(-.02, .04), (0, .20)], .20, ink); line(c, [(-.13, .10), (-.27, .24)], .075, ink); line(c, [(.10, .04), (.23, -.12), (.23 + .24 * math.sin(a), -.12 - .27 * math.cos(a))], .075, ink); c.new_path(); c.arc(.23 + .24 * math.sin(a), -.12 - .27 * math.cos(a), .062, 0, 2 * math.pi); fillc(c, ink)
    for j in (0, 1): c.new_path(); [c.line_to(-.47 + .94 * i / 24, .23 + .075 * j + .030 * math.sin(i * .95 + t * 3 + j)) for i in range(25)]; c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(.045); c.set_source_rgb(*q('2BB5A8')); c.stroke()
    for m in (-1, 1): c.new_path(); c.arc(.23, -.40, .20, -math.pi / 2 + m * .75 - .28, -math.pi / 2 + m * .75 + .28); c.set_line_width(.028); c.set_source_rgb(*ink); c.stroke()
    text(c, 'HELP!', 0, .535, .205, q('E23A44')); c.restore()

# ---------------- things that float ----------------
def cooler24(c, x, y, s, rot=0.0, lit=1.0, sticker=1.0):
    """A cooler. x, y: its middle; s: width."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lw = .042; ink = mink(lit); q = lambda col: mt(col, lit); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.new_path(); c.arc(0, -.20, .40, math.pi * 1.08, math.pi * 1.92); c.set_source_rgb(*ink); c.set_line_width(.105); c.stroke_preserve(); c.set_source_rgb(*q('C9D3E8')); c.set_line_width(.045); c.stroke()
    rr(c, -.46, -.16, .92, .52, .06); fill_stroke(c, q('E9414C'), lw, ink); c.save(); rr(c, -.46, -.16, .92, .52, .06); c.clip(); c.rectangle(-.5, .20, 1, .2); fillc(c, q('B72B3C')); c.rectangle(-.5, -.02, 1, .05); fillc(c, q('F7F1E6'), .9); c.restore()
    rr(c, -.50, -.34, 1.0, .20, .06); fill_stroke(c, q('F7F1E6'), lw, ink); rr(c, -.09, -.19, .18, .11, .03); fill_stroke(c, q('C9D3E8'), lw * .8, ink)
    if sticker: c.save(); c.translate(.0, .13); c.new_path(); c.arc(0, 0, .085, math.pi, 2 * math.pi); c.close_path(); fillc(c, q('FFC23D')); [line(c, [(math.sin(a) * .115, -math.cos(a) * .115), (math.sin(a) * .155, -math.cos(a) * .155)], .022, q('FFC23D')) for a in (-1.1, -.55, 0, .55, 1.1)]; c.restore()
    c.restore()
def ball24(c, x, y, s, rot=0.0, lit=1.0):
    """A beach ball. s: radius."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); q = lambda col: mt(col, lit)
    for i, col in enumerate(('E9414C', 'F7F1E6', 'FFC23D', 'F7F1E6', '2F8FE0', 'F7F1E6')): a = i * math.pi / 3; c.new_path(); c.move_to(-.18, -.22); c.arc(0, 0, 1, a, a + math.pi / 3); c.close_path(); fillc(c, q(col)); line(c, [(-.18, -.22), (math.cos(a), math.sin(a))], .05, mink(lit), .8)
    c.new_path(); c.arc(-.18, -.22, .19, 0, 2 * math.pi); fill_stroke(c, q('F7F1E6'), .07, mink(lit)); c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.set_source_rgb(*mink(lit)); c.set_line_width(.13); c.stroke(); c.new_path(); c.arc(0, 0, .80, math.pi * 1.12, math.pi * 1.42); c.set_source_rgba(1, 1, 1, .8 * lit); c.set_line_width(.09); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore()
def flamingo24(c, x, y, s, rot=0.0, lit=1.0):
    """A big inflatable flamingo. s: width of the ring."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lw = .034; ink = mink(lit); q = lambda col: mt(col, lit); c.set_line_join(cairo.LINE_JOIN_ROUND); P = curve24([(.26, .02), (.40, -.16), (.36, -.40), (.44, -.60), (.60, -.62)], 8)
    path(c, ('M', -.40, -.04), ('C', -.62, -.12, -.70, -.26, -.66, -.38), ('C', -.52, -.36, -.36, -.28, -.28, -.10), 'Z'); fill_stroke(c, q('FF9EC0'), lw, ink)
    rr(c, -.52, -.13, 1.04, .30, .15); fill_stroke(c, q('FF86B4'), lw, ink); oval(c, -.02, -.06, .30, .055); fillc(c, q('B8457C')); line(c, [(-.36, .08), (.34, .08)], .03, (1, 1, 1), .35 * lit)
    line(c, P, .19, ink); line(c, P, .125, q('FF86B4')); c.new_path(); c.arc(.60, -.62, .105, 0, 2 * math.pi); fill_stroke(c, q('FF86B4'), lw, ink); path(c, ('M', .68, -.67), ('C', .84, -.66, .88, -.56, .80, -.46), ('C', .76, -.52, .72, -.55, .67, -.56), 'Z'); fill_stroke(c, q('F7F1E6'), lw * .8, ink); path(c, ('M', .85, -.60), ('C', .87, -.54, .85, -.50, .80, -.46), ('L', .775, -.52), 'Z'); fillc(c, ink); c.new_path(); c.arc(.62, -.65, .026, 0, 2 * math.pi); fillc(c, ink); c.restore()
def ring24(c, x, y, s, rot=0.0, lit=1.0, col='FF8A3D'):
    """A swim ring, from the front. s: radius."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.new_sub_path(); c.arc(0, 0, .46, 0, 2 * math.pi); fill_stroke(c, mt(col, lit), .11, mink(lit)); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    for i in range(4): a = i * math.pi / 2 + .4; c.new_path(); c.arc(0, 0, .73, a, a + .55); c.set_line_width(.44); c.set_source_rgb(*mt('F7F1E6', lit)); c.stroke()
    for r in (1, .46): c.new_path(); c.arc(0, 0, r, 0, 2 * math.pi); c.set_source_rgb(*mink(lit)); c.set_line_width(.11); c.stroke()
    c.restore()

# ---------------- things full of water ----------------
WATER24 = ('9FF0F0', '45C3D6', '1F8FB4')
def slosh24(c, x0, x1, y, h, t, amp=.03, lit=1.0, seed=0): c.new_path(); c.move_to(x0, y + h); [c.line_to(lerp(x0, x1, i / 14), y + amp * math.sin(i * .9 + t * 5 + seed)) for i in range(15)]; c.line_to(x1, y + h); c.close_path(); lgrad(c, 0, y, 0, y + h, ((0, mt(WATER24[0], lit), .96), (.25, mt(WATER24[1], lit), .96), (1, mt(WATER24[2], lit), .96))); c.fill()
def dribble24(c, x, y, s, t, seed=1, n=5, lit=1.0):
    R = random.Random(seed)
    for i in range(n): u = (t * R.uniform(1.1, 1.8) + R.random()) % 1; a = R.choice((-1, 1)) * R.uniform(.35, .6); c.new_path(); c.arc(x + s * (a + .16 * a * u), y - s * .10 * math.sin(math.pi * min(1, u * 2)) + s * .7 * u * u, s * .035 * (1 - .4 * u), 0, 2 * math.pi); fill_stroke(c, mt(WATER24[0], lit), s * .014, mink(lit))
def bucket24(c, x, y, s, t=0.0, rot=0.0, lit=1.0, peek=0.0, wet=1.0, handle=True):
    """A bucket, full of water. x, y: its foot; s: height. peek: somebody small looks out."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lw = .040; ink = mink(lit); q = lambda col: mt(col, lit); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if handle: c.new_path(); c.save(); c.translate(0, -.92); c.scale(1, .62); c.arc(0, 0, .46, math.pi * 1.02, math.pi * 1.98); c.restore(); c.set_source_rgb(*ink); c.set_line_width(.075); c.stroke_preserve(); c.set_source_rgb(*q('C9D3E8')); c.set_line_width(.030); c.stroke()
    oval(c, 0, -.90, .47, .11); fill_stroke(c, q('1C5F96'), lw, ink); c.save(); oval(c, 0, -.90, .45, .095); c.clip(); slosh24(c, -.5, .5, -.95, .3, t, .014, lit)
    if peek > .02: fish(c, 0, -.90 + .16 * (1 - peek), .34, t, 1)
    c.restore(); poly(c, [(-.47, -.90), (-.33, 0), (.33, 0), (.47, -.90)]); c.save(); c.clip(); c.rectangle(-.6, -1, 1.2, 1.1); lgrad(c, -.47, 0, .47, 0, ((0, q('59B4F2'), 1), (.55, q('2F8FE0'), 1), (1, q('1C68B4'), 1))); c.fill(); c.new_path(); c.save(); c.translate(0, -.90); c.scale(1, .235); c.arc(0, 0, .47, 0, math.pi); c.restore(); c.set_source_rgb(*ink); c.set_line_width(.05); c.stroke(); line(c, [(-.30, -.62), (-.235, -.14)], .055, (1, 1, 1), .42 * lit); c.restore()
    c.new_path(); c.move_to(-.47, -.90); c.line_to(-.33, 0); c.curve_to(-.15, .035, .15, .035, .33, 0); c.line_to(.47, -.90); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke(); c.new_path(); c.save(); c.translate(0, -.90); c.scale(1, .235); c.arc(0, 0, .47, 0, math.pi); c.restore(); c.set_line_width(lw); c.stroke()
    if wet > .02: dribble24(c, 0, -.90, .8, t, 3, 5, lit)
    c.restore()
def fish(c, x, y, s, t=0.0, face=1, col='FF8A3D', lit=1.0, look=0.0, sad=0.0, flat=0.0):
    """A small round fish from the side. flat: it lies there."""
    c.save(); c.translate(x, y); c.scale(face * s, s); lw = .055; ink = mink(lit); q = lambda col: mt(col, lit); w = .10 * math.sin(t * 9) * (1 - flat * .5); c.set_line_join(cairo.LINE_JOIN_ROUND)
    path(c, ('M', -.32, 0), ('C', -.42, -.06, -.60, -.30 + w, -.66, -.24 + w), ('C', -.60, -.08, -.60, .08, -.66, .24 + w), ('C', -.58, .30 + w, -.42, .06, -.32, 0), 'Z'); fill_stroke(c, q(mix(rgb(col), INK, .12)), lw, ink); path(c, ('M', -.14, -.26), ('C', -.05, -.46, .12, -.46, .18, -.28), 'Z'); fill_stroke(c, q(mix(rgb(col), INK, .12)), lw, ink)
    oval(c, 0, 0, .40, .30); fill_stroke(c, q(col), lw, ink); c.save(); oval(c, 0, 0, .38, .28); c.clip(); oval(c, 0, .20, .36, .16); fillc(c, q('FFD9A8'), .8); [line(c, [(-.12 - .0 * i + .16 * i, -.3), (-.16 + .16 * i, .3)], .05, q('F7F1E6'), .85) for i in (0,)]; c.restore()
    c.new_path(); c.arc(.20, -.06, .085, 0, 2 * math.pi); fill_stroke(c, (1, 1, 1), lw * .6, ink); c.new_path(); c.arc(.215 + .02 * look, -.055, .038, 0, 2 * math.pi); fillc(c, ink); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if sad: c.new_path(); c.arc(.31, .13, .055, math.pi * 1.15, math.pi * 1.85); c.set_source_rgb(*ink); c.set_line_width(.04); c.stroke()
    else: oval(c, .37, .055, .035, .045 + .02 * math.sin(t * 7)); fillc(c, ink)
    c.restore()
def bowl24(c, x, y, s, t=0.0, rot=0.0, lit=1.0, who=True, wet=1.0):
    """A fishbowl, full to the brim. x, y: its foot; s: height."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lw = .040; ink = mink(lit); c.set_line_join(cairo.LINE_JOIN_ROUND)
    def glass_(): path(c, ('M', -.30, -.93), ('C', -.62, -.78, -.66, -.20, -.32, 0), ('L', .32, 0), ('C', .66, -.20, .62, -.78, .30, -.93), 'Z')
    glass_(); fillc(c, mt('DDF6FF', lit), .30); c.save(); glass_(); c.clip(); slosh24(c, -.7, .7, -.86, .9, t, .018, lit); [oval(c, -.36 + .12 * i, -.02, .10, .06) or fillc(c, mt(('FFB3C7', 'FFE08A', 'B7A6F5')[i % 3], lit)) for i in range(7)]
    if who: fish(c, .16 * math.sin(t * .9), -.45 + .04 * math.sin(t * 2), .40, t, 1 if math.cos(t * .9) > 0 else -1, lit=lit)
    [(c.new_path(), c.arc(.25 + .03 * math.sin(t * 3 + i), -.30 - .45 * ((t * .6 + i / 3) % 1), .022, 0, 2 * math.pi), c.set_source_rgba(1, 1, 1, .8), c.set_line_width(.014), c.stroke()) for i in range(3)]; c.restore()
    c.new_path(); c.arc(-.12, -.46, .36, math.pi * .85, math.pi * 1.22); c.set_source_rgba(1, 1, 1, .75 * lit); c.set_line_width(.05); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); glass_(); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke(); rr(c, -.34, -.98, .68, .085, .04); fill_stroke(c, mt('DDF6FF', lit), lw, ink)
    if wet > .02: dribble24(c, 0, -.93, .7, t, 5, 4, lit)
    c.restore()
def dhelm24(c, x, y, s, t=0.0, rot=0.0, lit=1.0):
    """An old diving helmet with the water on the inside. x, y: its foot; s: height."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lw = .038; ink = mink(lit); q = lambda col: mt(col, lit); c.set_line_join(cairo.LINE_JOIN_ROUND); path(c, ('M', -.50, 0), ('C', -.50, -.16, -.40, -.22, -.30, -.24), ('L', .30, -.24), ('C', .40, -.22, .50, -.16, .50, 0), 'Z'); fill_stroke(c, q('C98A35'), lw, ink); c.new_path(); c.arc(0, -.58, .40, 0, 2 * math.pi); fill_stroke(c, q('E8AE4A'), lw, ink)
    c.save(); c.new_path(); c.arc(0, -.58, .39, 0, 2 * math.pi); c.clip(); c.new_path(); c.arc(-.12, -.64, .42, 0, 2 * math.pi); c.rectangle(1, -2, -2, 3); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); fillc(c, q('A86E24'), .6); c.set_fill_rule(cairo.FILL_RULE_WINDING); c.restore()
    for k in (-1, 1): c.new_path(); c.arc(k * .37, -.58, .09, 0, 2 * math.pi); fill_stroke(c, q('C98A35'), lw, ink)
    rr(c, -.08, -1.06, .16, .10, .03); fill_stroke(c, q('C98A35'), lw, ink); c.new_path(); c.arc(0, -.56, .245, 0, 2 * math.pi); fill_stroke(c, q('C98A35'), lw, ink); c.save(); c.new_path(); c.arc(0, -.56, .185, 0, 2 * math.pi); c.clip(); slosh24(c, -.2, .2, -.70, .4, t, .010, lit); fish(c, 0, -.55, .24, t, 1, 'FFD24A', lit); c.restore(); c.new_path(); c.arc(0, -.56, .185, 0, 2 * math.pi); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke(); [(c.new_path(), c.arc(.215 * math.cos(i * math.pi / 3), -.56 + .215 * math.sin(i * math.pi / 3), .018, 0, 2 * math.pi), fillc(c, ink)) for i in range(6)]; [(c.new_path(), c.arc(-.36 + .18 * i, -.12, .028, 0, 2 * math.pi), fill_stroke(c, q('F7DFA0'), .012, ink)) for i in range(5)]; dribble24(c, 0, -.40, .7, t, 8, 4, lit); c.restore()
def boot24(c, x, y, s, t=0.0, rot=0.0, lit=1.0, col='FFD24A'):
    """A rubber boot, full of water."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lw = .044; ink = mink(lit); path(c, ('M', -.22, -.95), ('L', -.24, -.06), ('C', -.24, 0, -.20, 0, -.16, 0), ('L', .46, 0), ('C', .56, -.02, .56, -.28, .34, -.32), ('C', .20, -.34, .18, -.40, .18, -.52), ('L', .20, -.95), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mt(col, lit), lw, ink); line(c, [(-.22, -.05), (.50, -.05)], .05, ink, .5); line(c, [(-.12, -.80), (-.13, -.30)], .05, (1, 1, 1), .5 * lit); oval(c, -.01, -.95, .21, .065); fill_stroke(c, mt(WATER24[0], lit), lw, ink); dribble24(c, 0, -.93, .42, t, 2, 3, lit); c.restore()
def tub24(c, x, y, s, t=0.0, rot=0.0, lit=1.0, duck_=True, wet=1.0):
    """A bathtub on claw feet, full of water. x, y: under its middle; s: length."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lw = .026; ink = mink(lit); q = lambda col: mt(col, lit); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for k in (-1, 1): path(c, ('M', k * .26, -.10), ('C', k * .40, -.10, k * .40, -.02, k * .34, 0), ('L', k * .24, 0), ('C', k * .28, -.03, k * .27, -.06, k * .22, -.08), 'Z'); fill_stroke(c, q('E8AE4A'), lw * .9, ink)
    line(c, [(.40, -.44), (.40, -.60), (.31, -.60), (.31, -.55)], .050, ink); line(c, [(.40, -.44), (.40, -.60), (.31, -.60), (.31, -.55)], .024, q('E8AE4A'))
    oval(c, 0, -.42, .47, .075); fill_stroke(c, q('CFE2EE'), lw, ink); c.save(); oval(c, 0, -.42, .455, .064); c.clip(); slosh24(c, -.5, .5, -.455, .2, t, .010, lit); c.restore()
    if duck_: c.save(); c.translate(-.12 + .05 * math.sin(t * 1.3), -.455 + .008 * math.sin(t * 4)); c.rotate(.10 * math.sin(t * 2.2)); oval(c, 0, 0, .070, .045); fill_stroke(c, q('FFD24A'), lw * .7, ink); c.new_path(); c.arc(.045, -.060, .037, 0, 2 * math.pi); fill_stroke(c, q('FFD24A'), lw * .7, ink); poly(c, [(.078, -.062), (.115, -.052), (.078, -.040)]); fill_stroke(c, q('FF8A3D'), lw * .5, ink); c.new_path(); c.arc(.052, -.067, .008, 0, 2 * math.pi); fillc(c, ink); c.restore()
    def body(): path(c, ('M', -.50, -.42), ('C', -.48, -.18, -.38, -.07, -.22, -.07), ('L', .22, -.07), ('C', .38, -.07, .46, -.18, .48, -.42), ('C', .30, -.325, -.30, -.325, -.50, -.42), 'Z')
    body(); lgrad(c, -.5, 0, .5, 0, ((0, q('FFFFFF'), 1), (.6, q('EEF2FA'), 1), (1, q('B9C6E0'), 1))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke(); line(c, [(-.40, -.30), (-.33, -.16)], .035, (1, 1, 1), .9 * lit); c.new_path(); c.save(); c.translate(0, -.42); c.scale(1, .19); c.arc(0, 0, .49, 0, math.pi); c.restore(); c.set_source_rgb(*ink); c.set_line_width(lw * 1.5); c.stroke()
    if wet > .02: dribble24(c, 0, -.40, .85, t, 4, 7, lit)
    c.restore()

# ---------------- the other lifeguard ----------------
def octohead24(c, x, y, r, t=0.0, look=(0, 0), mood='worried', blink=0.0, talk=0.0, tilt=0.0, lit=1.0, cap_=True, whistle_=1.0, wide=1.0, zinc=True, back=False, sweat=0.0, blow=0.0):
    """The head: a big soft bulb with a red GUARD cap, eyes low down, a whistle. x, y: between the eyes; r: half the width of the bulb. mood: worried, happy, gasp."""
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); lw = .060; ink = mink(lit); q = lambda col: mt(col, lit); br = .012 * math.sin(t * 2.0); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    def bulb(): path(c, ('M', 0, -1.78 - br), ('C', .72, -1.80 - br, 1.16, -1.32, 1.04, -.62), ('C', .98, -.22, .80, .02, .84, .34), ('C', .84, .72, .48, .86, 0, .86), ('C', -.48, .86, -.84, .72, -.84, .34), ('C', -.80, .02, -.98, -.22, -1.04, -.62), ('C', -1.16, -1.32, -.72, -1.80 - br, 0, -1.78 - br), 'Z')
    bulb(); lgrad(c, -1, -1.4, .9, .7, ((0, q(OCTL), 1), (.42, q(OCT), 1), (1, q(OCTD), 1))); c.fill()
    c.save(); bulb(); c.clip(); R = random.Random(4)
    for i in range(26): a, d = R.uniform(0, 6.28), R.uniform(.35, 1.2); c.new_path(); c.arc(math.cos(a) * d, -.62 + math.sin(a) * d * 1.05, R.uniform(.02, .062), 0, 2 * math.pi); fillc(c, q(OCTD), .38)
    path(c, ('M', .55, -1.7), ('C', 1.0, -1.2, .80, -.4, .62, -.1), ('C', .58, .3, .66, .6, .4, .9), ('L', 1.4, .9), ('L', 1.4, -1.8), 'Z'); fillc(c, q(OCTD), .42); c.restore()
    if cap_:      # a tight red cap with the word on it
        def cap24(): path(c, ('M', -1.075, -.80), ('C', -1.12, -1.36, -.72, -1.80 - br, 0, -1.79 - br), ('C', .72, -1.80 - br, 1.12, -1.36, 1.075, -.80), ('C', .70, -1.02, -.70, -1.02, -1.075, -.80), 'Z')
        cap24(); lgrad(c, -1, -1.6, 1, -.8, ((0, q('FF5A5F'), 1), (.5, q('E8323F'), 1), (1, q('B01E34'), 1))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
        c.new_path(); c.move_to(-1.075, -.80); c.curve_to(-.70, -1.02, .70, -1.02, 1.075, -.80); c.set_source_rgb(*q('FFF6E9')); c.set_line_width(.055); c.stroke(); c.new_path(); c.arc(-.42, -1.33, .34, math.pi * 1.0, math.pi * 1.42); c.set_source_rgba(1, 1, 1, .55 * lit); c.set_line_width(.065); c.stroke()
        if not back:
            word = 'GUARD'; ws = [tw(ch, 100) / 100 * .46 for ch in word]; x0 = -sum(ws) / 2
            for ch, w in zip(word, ws): m = x0 + w / 2; c.save(); c.translate(m, -1.165 + .16 * m * m); c.rotate(.33 * m); text(c, ch, 0, 0, .46, q('FFF6E9')); c.restore(); x0 += w
        line(c, [(-1.04, -.80), (-1.00, -.40)], .05, ink); line(c, [(1.04, -.80), (1.00, -.40)], .05, ink)
    bulb(); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    if back: c.restore(); return
    w = {'worried': 1.0, 'gasp': 1.18, 'happy': 1.0}[mood] * wide
    for k in (-1, 1):
        ex, ey = k * .43, .0
        if blink > .6: c.new_path(); c.arc(ex, ey - .05, .22, math.pi * .15, math.pi * .85); c.set_source_rgb(*ink); c.set_line_width(.07); c.stroke(); continue
        if mood == 'happy' and wide < 1.05: c.new_path(); c.arc(ex, ey + .12, .23, math.pi * 1.12, math.pi * 1.88); c.set_source_rgb(*ink); c.set_line_width(.085); c.stroke()
        else:
            oval(c, ex, ey, .315 * w, .375 * w); fill_stroke(c, (1, 1, 1), lw * .8, ink); px, py = ex + .085 * look[0], ey + .10 * look[1]; rr(c, px - .15, py - .085, .30, .17, .07); fillc(c, ink); c.new_path(); c.arc(px + .085, py - .045, .042, 0, 2 * math.pi); fillc(c, (1, 1, 1)); c.new_path(); c.arc(px - .08, py + .04, .022, 0, 2 * math.pi); fillc(c, (1, 1, 1))
        dy = {'worried': (-.40, -.56), 'gasp': (-.56, -.70), 'happy': (-.44, -.44)}[mood]; line(c, [(ex + k * .24, ey + dy[0]), (ex - k * .16, ey + dy[1])], .085, ink)
        if zinc: line(c, [(ex - .13 + k * .10, .47), (ex + .13 + k * .10, .47)], .13, ink); line(c, [(ex - .13 + k * .10, .47), (ex + .13 + k * .10, .47)], .070, q('FFFFFF'))
    my = .52
    if whistle_ > .5 and blow > .02: whistlein24(c, .0, my + .02, .42, t, lit, blow)
    elif talk > .05 or mood == 'gasp': oval(c, 0, my, .10 + .03 * talk, .10 + .10 * max(talk, .5 if mood == 'gasp' else 0)); fillc(c, q('5A1C2C')); oval(c, 0, my, .10 + .03 * talk, .10 + .10 * max(talk, .5 if mood == 'gasp' else 0)); c.set_source_rgb(*ink); c.set_line_width(.05); c.stroke()
    elif mood == 'happy': c.new_path(); c.arc(0, my - .10, .17, math.pi * .14, math.pi * .86); c.set_source_rgb(*ink); c.set_line_width(.065); c.stroke()
    else: c.new_path(); c.move_to(-.17, my + .03); [c.line_to(-.17 + .34 * i / 6, my + (.045 if i % 2 else -.035)) for i in range(1, 7)]; c.set_source_rgb(*ink); c.set_line_width(.062); c.stroke()
    if sweat > .02:
        for i in range(3): u = (t * .8 + i / 3) % 1; sx, sy = (-1.02, -.35, 1.05)[i], (-.30, -.74, -.42)[i]; path(c, ('M', sx, sy + .5 * u - .12), ('C', sx + .07, sy + .5 * u, sx + .07, sy + .5 * u + .09, sx, sy + .5 * u + .09), ('C', sx - .07, sy + .5 * u + .09, sx - .07, sy + .5 * u, sx, sy + .5 * u - .12), 'Z'); fill_stroke(c, q('9FEFFF'), .03, ink) if u < .9 else None
    c.restore()
def whistlein24(c, x, y, s, t=0.0, lit=1.0, blow=0.0):
    """The orange whistle, in its mouth. blow: it is being blown."""
    c.save(); c.translate(x, y); c.rotate(.05 * math.sin(t * 40) * blow); c.scale(s, s); ink = mink(lit); q = lambda col: mt(col, lit); rr(c, -.16, -.34, .32, .36, .06); fill_stroke(c, q('FFB02E'), .10, ink); c.new_path(); c.arc(0, .28, .38, 0, 2 * math.pi); fill_stroke(c, q('FFC93A'), .11, ink); c.new_path(); c.arc(0, .28, .15, 0, 2 * math.pi); fillc(c, ink); line(c, [(-.10, -.04), (.10, -.04)], .09, ink)
    if blow > .02: [line(c, [(math.cos(a) * (.62 + .10 * math.sin(t * 30 + i)), .28 + math.sin(a) * (.62 + .10 * math.sin(t * 30 + i))), (math.cos(a) * 1.05, .28 + math.sin(a) * 1.05)], .11, q('FFFFFF'), blow) for i, a in enumerate((.35, .95, 1.57, 2.19, 2.79))]
    c.restore()
def whistlehang24(c, x, y, s, t=0.0, lit=1.0, sw=0.0):
    """The same whistle on its cord. x, y: the middle of the neck."""
    a = sw + .08 * math.sin(t * 2.4); line(c, [(x - s * .75, y - s * .55), (x + math.sin(a) * s * .7, y + s * .55), (x + s * .75, y - s * .55)], s * .13, mink(lit)); line(c, [(x - s * .75, y - s * .55), (x + math.sin(a) * s * .7, y + s * .55), (x + s * .75, y - s * .55)], s * .065, mt('FFF6E9', lit)); c.save(); c.translate(x + math.sin(a) * s * .7, y + s * .55); c.rotate(-a); whistlein24(c, 0, s * .22, s * .52, t, lit); c.restore()
ARMS24 = [      # where the eight arms go, in units of the head: root, two bends, tip. They lie in the water unless somebody gives them something to do
 [(-.70, .55), (-1.35, .95), (-2.05, .75), (-2.45, 1.05)], [(-.60, .70), (-1.10, 1.30), (-1.75, 1.35), (-2.10, 1.62)], [(-.40, .80), (-.70, 1.45), (-1.20, 1.75), (-1.50, 1.55)], [(-.15, .85), (-.25, 1.50), (-.55, 1.90), (-.85, 1.95)],
 [(.15, .85), (.25, 1.50), (.55, 1.90), (.85, 1.95)], [(.40, .80), (.70, 1.45), (1.20, 1.75), (1.50, 1.55)], [(.60, .70), (1.10, 1.30), (1.75, 1.35), (2.10, 1.62)], [(.70, .55), (1.35, .95), (2.05, .75), (2.45, 1.05)]]
def octo24(c, x, y, r, t=0.0, arms={}, lit=1.0, water=None, foam=(1, 1, 1), hold={}, neck=1.0, hsw=0.0, skip=(), order=None, w0=.46, w1=.20, **f):
    """All of it. x, y: between the eyes; r: half the width of the head. arms: {number 0-7: points in head units} for arms that do something; hold: {number: fn(c, x, y, angle)} for what they hold. water: height (px) under which it is in the water."""
    pts = {}
    for i, P in enumerate(ARMS24):
        Q = arms.get(i, [(px + .05 * math.sin(t * 1.6 + i + j) * j, py + .06 * math.sin(t * 1.9 + i * 2 + j) * j) for j, (px, py) in enumerate(P)]); pts[i] = [(x + px * r, y + py * r) for px, py in Q]
    back_ = [i for i in range(8) if i not in arms and i not in skip]; front_ = [i for i in (order or sorted(arms)) if i not in skip]
    if water is not None: c.save(); c.rectangle(x - 9 * r, y - 9 * r, 18 * r, water - (y - 9 * r)); c.clip()
    for i in back_: tentacle24(c, pts[i], r * w0, r * w1, lit, 1, -1 if i < 4 else 1, 1.05)
    octohead24(c, x, y, r, t, lit=lit, **f); (whistlehang24(c, x, y + r * .86, r * .44, t, lit, hsw) if neck > .02 else None)
    for i in front_:
        Q = tentacle24(c, pts[i], r * w0, r * w1, lit, 1, -1 if i < 4 else 1, 1.15)
        if i in hold: (ax, ay), (bx, by) = Q[-3], Q[-1]; hold[i](c, bx, by, math.atan2(by - ay, bx - ax))
    if water is not None:
        c.restore(); lump24(c, [(x + u * r * 1.05, water + r * .03 * math.sin(u * 5 + t * 3), r * (.10 + .05 * math.cos(u * 1.5))) for u in (-1, -.75, -.5, -.25, 0, .25, .5, .75, 1)], foam, 3, t, .95)
    return pts
def binoc24(c, x, y, s, rot=0.0, lit=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); ink = mink(lit)
    for k in (-1, 1): rr(c, k * .28 - .20, -.42, .40, .80, .10); fill_stroke(c, mt('2F3870', lit), .07, ink); rr(c, k * .28 - .25, .20, .50, .24, .08); fill_stroke(c, mt('4A57A8', lit), .07, ink); oval(c, k * .28, -.42, .17, .07); fill_stroke(c, mt('9FEFFF', lit), .05, ink)
    rr(c, -.12, -.16, .24, .26, .05); fill_stroke(c, mt('F0484F', lit), .06, ink); c.restore()
def clip24(c, x, y, w, rot=0.0, lit=1.0, fn=None):
    """A clipboard; fn(c) draws on a sheet 100 wide and 130 high, 0,0 at its upper left."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(w / 100, w / 100); ink = mink(lit); rr(c, -58, -72, 116, 150, 8); fill_stroke(c, mt('B9794A', lit), 5, ink); c.rectangle(-50, -58, 100, 130); fill_stroke(c, mt('FFFDF6', lit), 3, ink)
    if fn: c.save(); c.translate(-50, -58); c.rectangle(0, 0, 100, 130); c.clip(); fn(c); c.restore()
    rr(c, -20, -80, 40, 18, 5); fill_stroke(c, mt('C9D3E8', lit), 4, ink); c.restore()

# ---------------- from above, from below, and a race ----------------
def top24(c, t, tod='sunset', rip=1.0, sand=1080, dy=0.0, k=0.0, tod2=None):
    """The beach from the air: sand at the bottom, open sea at the top. rip: how clearly one sees the river in it."""
    P = pal24(tod, tod2, k); deep = mix(P['sea'][3], P['sky'][0], .35); mid = mix(P['sea'][3], rgb('2BA5B0'), .30); sh = mix(P['sea'][1], rgb('59D0C8'), .42); y0 = sand + dy; c.set_source_rgb(*deep); c.paint()
    lgrad(c, 0, dy, 0, y0, ((0, mix(deep, (0, 0, .08), .25), 1), (.40, deep, 1), (.72, mid, 1), (1, sh, 1))); c.paint(); R = random.Random(6)
    for i in range(70): y = R.uniform(-200, sand - 20); x = R.uniform(-60, W + 60); L_ = R.uniform(40, 150); a = (.5 + .5 * math.sin(t * R.uniform(.8, 2) + i)) * .30; c.new_path(); c.move_to(x, y + dy); c.curve_to(x + L_ * .3, y + dy - 11, x + L_ * .7, y + dy + 9, x + L_, y + dy - 3); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(R.uniform(3, 6)); c.set_source_rgba(*mix(sh, (1, 1, 1), .4), a); c.stroke()
    if rip > .02:      # the neck in the gap and the head behind the breakers
        lgrad(c, 0, y0 - 560, 0, y0, ((0, mix(sh, P['foam'], .25), 0), (.35, mix(sh, P['foam'], .30), .55 * rip), (1, mix(sh, P['foam'], .35), .85 * rip))); path(c, ('M', 330, y0 + 10), ('C', 450, y0 - 60, 470, y0 - 130, 468, y0 - 230), ('C', 460, y0 - 330, 330, y0 - 370, 310, y0 - 460), ('C', 330, y0 - 580, 750, y0 - 580, 770, y0 - 460), ('C', 750, y0 - 370, 620, y0 - 330, 612, y0 - 230), ('C', 610, y0 - 130, 630, y0 - 60, 750, y0 + 10), 'Z'); c.fill()
        current24(c, t, 540, y0 - 10, 540, y0 - 540, 250, 380, P, rip, 34, .55, 5)
    for j, (yy, h) in enumerate(((-250, 13), (-168, 17), (-92, 21))):
        for side in (0, 1): X = (-60, 452 - 16 * j) if side == 0 else (628 + 16 * j, W + 60); m = 14; w = 10 * math.sin(t * .9 + j * 2 + side); lump24(c, [(lerp(*X, i / m), y0 + yy + w + 13 * math.sin(i * .8 + j * 2 + side) - 22 * ((i / m if side == 0 else 1 - i / m) ** 3) * 1.6, h * (.55 + .45 * math.sin(math.pi * clamp((i if side == 0 else m - i) / m * .96 + .12)))) for i in range(m + 1)], P['foam'], j * 2 + side, t, .95)
    e = 9 * math.sin(t * 1.2); S = [(x, y0 + 14 * math.sin(x / 150 + .8) + 7 * math.sin(x / 61) + e) for x in range(-80, W + 100, 20)]; poly(c, S + [(W + 200, 2900), (-200, 2900)]); fillc(c, P['wet']); S2 = [(x, y0 + 46 + 14 * math.sin(x / 150 + .8) + 7 * math.sin(x / 61)) for x in range(-80, W + 100, 20)]; poly(c, S2 + [(W + 200, 2900), (-200, 2900)]); lgrad(c, 0, y0, 0, y0 + 900, ((0, P['sand'][0], 1), (.6, P['sand'][1], 1), (1, P['sand'][2], 1))); c.fill(); lump24(c, [(x, y, 10) for x, y in S[::2]], P['foam'], 9, t, .95)
    R = random.Random(12); [(oval(c, R.uniform(-20, W + 20), y0 + 80 + 760 * R.random(), R.uniform(3, 7), R.uniform(2, 5)), fillc(c, P['sand'][2] if i % 3 else mix(P['sand'][0], (1, 1, 1), .5), .5)) for i in range(70)]
    return P, y0
def umbrella24(c, x, y, r, rot=0.0, lit=1.0, a='F0484F', b='FFF6E9'):
    c.save(); c.translate(x + r * .14, y + r * .20); c.new_path(); c.arc(0, 0, r, 0, 2 * math.pi); fillc(c, (.15, .06, .20), .25); c.restore(); c.save(); c.translate(x, y); c.rotate(rot)
    for i in range(10): c.new_path(); c.move_to(0, 0); c.arc(0, 0, r, i * math.pi / 5, (i + 1) * math.pi / 5); c.close_path(); fillc(c, mt(a if i % 2 else b, lit))
    c.new_path(); c.arc(0, 0, r, 0, 2 * math.pi); c.set_source_rgb(*mink(lit)); c.set_line_width(r * .09); c.stroke(); c.new_path(); c.arc(0, 0, r * .10, 0, 2 * math.pi); fill_stroke(c, mt('FFC23D', lit), r * .06, mink(lit)); c.restore()
def towel24(c, x, y, w, h, rot=0.0, lit=1.0, col='2F8FE0'):
    c.save(); c.translate(x, y); c.rotate(rot); rr(c, -w / 2, -h / 2, w, h, 6); fill_stroke(c, mt(col, lit), w * .07, mink(lit)); [(c.rectangle(-w / 2 + w * .05, -h / 2 + h * (.12 + .26 * i), w * .90, h * .10), fillc(c, mt('FFF6E9', lit))) for i in range(3)]; c.restore()
def topswim24(c, x, y, s, rot=0.0, t=0.0, lit=1.0, mode='swim', foam=(1, 1, 1)):
    """Him in the water from above, swimming up the picture (rot 0). mode: swim, wave, float."""
    c.save(); c.translate(x, y); (ripples(c, 0, 0, t, s * 1.15, 3, 1.0, .8, 1.5, foam)); c.rotate(rot); c.scale(s, s); lw = .075; ink = mink(lit); q = lambda col: mt(col, lit); a = t * 8
    if mode == 'swim': [line(c, [(k * .10, .70), (k * (.12 + .05 * math.sin(t * 16 + k)), 1.15)], .15, ink) for k in (-1, 1)]; H_ = [(k * (.42 + .10 * math.cos(a + (k > 0) * math.pi)), -.05 - .62 * math.cos(a + (k > 0) * math.pi)) for k in (-1, 1)]
    elif mode == 'wave': H_ = [(k * (.62 + .16 * math.sin(t * 9 + k)), -.40) for k in (-1, 1)]
    else: H_ = [(-.72, .10), (.72, .10)]; [line(c, [(k * .12, .60), (k * .34, 1.10)], .17, ink) for k in (-1, 1)]
    oval(c, 0, .30, .30, .46); fill_stroke(c, q(TEAL), lw, ink)
    for k, h in zip((-1, 1), H_): line(c, [(k * .22, .12), h], .23, ink); line(c, [(k * .22, .12), h], .13, q(TEAL)); c.new_path(); c.arc(*h, .115, 0, 2 * math.pi); fill_stroke(c, q(EMBER), lw * .8, ink)
    path(c, ('M', -.24, -.20), ('C', -.30, -.62, -.12, -.74, 0, -.74), ('C', .12, -.74, .30, -.62, .24, -.20), 'Z'); fill_stroke(c, mix(q(EMBER), ink, .14), lw, ink); c.new_path(); c.arc(0, -.12, .32, 0, 2 * math.pi); fill_stroke(c, q(EMBER), lw, ink); c.new_path(); c.arc(0, -.12, .05, 0, 2 * math.pi); fillc(c, mix(q(EMBER), ink, .3)); [(c.new_path(), c.move_to(0, -.12), c.curve_to(k * .10, -.30, k * .16, -.34, k * .20, -.36), c.set_source_rgba(*ink, .4), c.set_line_width(.03), c.stroke()) for k in (-1, 1)]; c.restore()
def under24(c, t, tod='sunset', wl=600, floor=1160, flow=0.0):
    """Sea cut open: sky, water line, a sandy floor. flow: how fast things drift to the right."""
    P = pal24(tod); sky24(c, tod, wl); c.save(); c.rectangle(-300, -300, W + 600, wl + 301); c.clip(); sun_(c, 850, wl - 30, 84, t, 1); c.restore(); Q = [(x, wl + 6 * math.sin(x * .017 + t * 2) + 3 * math.sin(x * .041 - t * 2.7)) for x in range(-80, W + 100, 16)]; poly(c, Q + [(W + 100, 2600), (-100, 2600)]); lgrad(c, 0, wl, 0, floor + 160, ((0, mix(P['sea'][0], rgb('58D8D0'), .62), 1), (.22, '37B4BE', 1), (.62, '1C7FA6', 1), (1, '1B4E8C', 1))); c.fill()
    for i in range(7): x0 = 120 + i * 150 + 26 * math.sin(t * .5 + i); poly(c, [(x0 - 26, wl + 6), (x0 + 30, wl + 6), (x0 + 210 + 50 * math.sin(i * 2), floor + 60), (x0 + 60, floor + 60)]); lgrad(c, 0, wl, 0, floor + 60, ((0, (1, .97, .80), .30), (1, (1, .97, .80), 0))); c.fill()
    R = random.Random(5)
    for i in range(20): y = R.uniform(wl + 40, floor - 40); x = (R.uniform(0, 1300) + t * flow * R.uniform(.7, 1.2)) % 1300 - 110; L_ = R.uniform(50, 150) * (1 if flow else .3); line(c, [(x, y), (x + L_, y + 3 * math.sin(t + i))], R.uniform(3, 6), (1, 1, 1), .28)
    F = [(x, floor + 16 * math.sin(x / 130 + 1) + 6 * math.sin(x / 47)) for x in range(-80, W + 100, 16)]; poly(c, F + [(W + 100, 2600), (-100, 2600)]); lgrad(c, 0, floor, 0, floor + 700, ((0, 'E8C79A', 1), (.25, 'B99A9A', 1), (1, '3E4C8C', 1))); c.fill(); [line(c, [(x, y + 30), (x + 60, y + 24), (x + 120, y + 32)], 5, rgb('A9867E'), .5) for x, y in F[3::9]]
    starfish(c, 214, floor + 62, 40, .3); starfish(c, 830, floor + 96, 30, 1.1, 'FFC23D'); crab(c, 640, floor + 66, 64, t, .5 + .5 * math.sin(t * 5)); line(c, Q, 9, P['foam'], .95); return P
def champ24(c, x, y, s, t=0.0, lit=1.0):
    """An Olympic swimmer in lane one, seen from the side, swimming to the right. x, y: the water line under the head."""
    a = t * 9; ink = mink(lit); q = lambda col: mt(col, lit); c.save(); c.translate(x, y); c.scale(s, s); lw = .06; c.set_line_join(cairo.LINE_JOIN_ROUND); SK = 'C98A5E'
    c.save(); c.rectangle(-9, -9, 18, 9.06); c.clip(); b = .04 * math.sin(a * 2)
    for off in (math.pi,): h = (.30 + .95 * math.cos(a + off), -.10 - .92 * max(0, math.sin(a + off))); (line(c, [(-.15, -.05), h], .25, ink), line(c, [(-.15, -.05), h], .15, q(mix(rgb(SK), INK, .25)))) if math.sin(a + off) > -.1 else None
    path(c, ('M', -1.75, .15), ('C', -1.4, -.12, -.6, -.30 + b, .0, -.18 + b), ('L', .1, .3), ('L', -1.7, .3), 'Z'); fill_stroke(c, q(SK), lw, ink); c.new_path(); c.arc(.42, -.16 + b, .36, 0, 2 * math.pi); fill_stroke(c, q(SK), lw, ink); path(c, ('M', .08, -.05 + b), ('C', -.02, -.60 + b, .60, -.72 + b, .76, -.30 + b), ('C', .55, -.32 + b, .30, -.22 + b, .08, -.05 + b), 'Z'); fill_stroke(c, q('2F8FE0'), lw, ink); rr(c, .50, -.26 + b, .26, .15, .06); fill_stroke(c, q('2B2F5C'), lw * .8, ink); line(c, [(.50, -.19 + b), (.10, -.13 + b)], .05, ink); line(c, [(.60, .02 + b), (.74, -.01 + b)], .05, ink)
    h = (.30 + .95 * math.cos(a), -.10 - .92 * max(0, math.sin(a)))
    if math.sin(a) > -.1: line(c, [(-.05, -.02), h], .28, ink); line(c, [(-.05, -.02), h], .17, q(SK))
    c.restore(); sw = .12 * math.sin(a); line(c, [(.05, .02), (-.42, -.42 + sw)], .10, q('E9414C')); c.new_path(); c.arc(-.52, -.52 + sw, .19, 0, 2 * math.pi); fill_stroke(c, q('FFD24A'), lw * .9, ink); text(c, '1', -.52, -.43 + sw, .26, ink)
    for i in range(7): u = (t * 2.2 + i / 7) % 1; c.new_path(); c.arc(-1.7 - .8 * u + .1 * math.sin(i * 3), -.35 * math.sin(math.pi * u) * (1 + (i % 3) * .4), .11 * (1 - .6 * u), 0, 2 * math.pi); fillc(c, (1, 1, 1), .9 * (1 - u))
    c.restore()
def rope24(c, y, t, v=0.0, lit=1.0):
    """A lane line of floats."""
    line(c, [(-40, y), (W + 40, y)], 6, mink(lit)); n = 24; [(rr(c, x - 19, y - 13, 38, 26, 11), fill_stroke(c, mt(('E9414C', 'F7F1E6', '2F8FE0', 'F7F1E6')[i % 4], lit), 6, mink(lit))) for i in range(n) for x in [((i * 48 - t * v) % (n * 48)) - 40]]
def patrol24(c, x, y, s, t=0.0, face=1, lit=.8, tx=None, ty=None, a=.55):
    """The rescue helicopter, with its light on the water at tx, ty."""
    ink = mink(lit); q = lambda col: mt(col, lit)
    if tx is not None: lx, ly = x + face * s * .22, y + s * .16; w = s * .40; lgrad(c, 0, ly, 0, ty, ((0, (1, .98, .82), a), (1, (1, .98, .82), a * .45))); poly(c, [(lx - 5, ly), (lx + 5, ly), (tx + w, ty), (tx - w, ty)]); c.fill(); soft(c, tx, ty, w * 1.25, w * .34, (1, 1, .9), .95); oval(c, tx, ty, w, w * .24); fillc(c, (1, 1, .92), .40)
    c.save(); c.translate(x, y + 5 * math.sin(t * 3)); c.scale(face * s, s); c.rotate(.06); lw = .022; c.set_line_join(cairo.LINE_JOIN_ROUND); poly(c, [(-.18, -.08), (-.82, -.13), (-.84, -.07), (-.18, .06)]); fill_stroke(c, q('F0484F'), lw, ink); poly(c, [(-.80, -.12), (-.90, -.30), (-.80, -.30), (-.72, -.12)]); fill_stroke(c, q('F7F1E6'), lw, ink); w = abs(math.sin(t * 40)); line(c, [(-.86, -.20 - .12 * w), (-.86, -.20 + .12 * w)], .018, ink)
    path(c, ('M', -.30, -.10), ('C', -.24, -.22, .10, -.26, .26, -.18), ('C', .42, -.10, .46, .04, .34, .10), ('C', .18, .16, -.14, .16, -.24, .08), 'Z'); fill_stroke(c, q('F0484F'), lw, ink); path(c, ('M', .12, -.21), ('C', .30, -.20, .42, -.06, .41, .01), ('L', .14, .01), 'Z'); fill_stroke(c, q('9FD8F0'), lw, ink); rr(c, -.16, -.12, .20, .15, .02); fill_stroke(c, q('9FD8F0'), lw * .8, ink); c.rectangle(-.24, .045, .60, .026); fillc(c, q('F7F1E6')); line(c, [(-.18, .20), (.30, .20)], .026, ink); [line(c, [(a_, .12), (a_, .20)], .018, ink) for a_ in (-.08, .20)]; line(c, [(.02, -.24), (.02, -.31)], .03, ink); L_ = .62 * (.35 + .65 * abs(math.sin(t * 31))); line(c, [(.02 - L_, -.315), (.02 + L_, -.315)], .022, ink, .85); oval(c, .02, -.315, .66, .030); fillc(c, (1, 1, 1), .22); c.restore()

# ---------------- the beach seen from the water ----------------
def coast24(c, t, tod='sunset', hz=700, tower=True, y1=H, drift=-.5, off=1.0):
    """What he looks at while he swims: hills, palms, a strip of sand, the hut, small surf. Then the water up to us."""
    P = pal24(tod); sky24(c, tod, hz - 60); far = mix(P['sky'][2], P['palm'], .55); c.rectangle(-500, hz - 62, W + 1000, 130); fillc(c, far); c.new_path(); c.move_to(-200, hz); [c.line_to(x, hz - 70 - 90 * math.sin(x / 260 + 1) - 34 * math.sin(x / 90)) for x in range(-200, W + 220, 16)]; c.line_to(W + 220, hz); c.close_path(); fillc(c, far)
    [palm24(c, x, hz - 6, h, P['palm'], l, sd, t) for x, h, l, sd in ((90, 250, -.10, 3), (230, 330, .12, 5), (820, 290, -.12, 8), (960, 360, .08, 11), (1060, 260, .12, 4))]
    c.new_path(); c.move_to(-200, hz + 60); [c.line_to(x, hz - 26 + 7 * math.sin(x / 90)) for x in range(-200, W + 220, 20)]; c.line_to(W + 220, hz + 60); c.close_path(); lgrad(c, 0, hz - 30, 0, hz + 50, ((0, P['sand'][0], 1), (1, P['sand'][1], 1))); c.fill()
    if tower: tower24(c, 560, hz + 16, 200, t, P['lit'], off, 1)
    umbrella_side24(c, 330, hz + 22, 86, P['lit']); sea24(c, t, P, hz + 34, y1, n=18, drift=drift); lump24(c, [(x, hz + 34 + 5 * math.sin(x * .02 + t * 2), 8) for x in range(-60, W + 80, 24)], P['foam'], 4, t, .95); lump24(c, [(x, hz + 62 + 6 * math.sin(x * .016 - t * 2), 7 + 3 * math.sin(x * .03)) for x in range(-60, W + 80, 24)], P['foam'], 6, t, .8); return P
def umbrella_side24(c, x, y, s, lit=1.0): line(c, [(x, y), (x + s * .10, y - s * .9)], s * .07, mink(lit)); c.save(); c.translate(x + s * .10, y - s * .86); c.rotate(.12); [(c.new_path(), c.move_to(0, -s * .42), c.curve_to(-s * .62 + i * s * .26, -s * .40, -s * .66 + i * s * .26, -s * .2, -s * .65 + i * s * .26, 0), c.line_to(-s * .39 + i * s * .26, 0), c.curve_to(-s * .40 + i * s * .26, -s * .2, -s * .3 + i * s * .2, -s * .40, 0, -s * .42), c.close_path(), fillc(c, mt(('F0484F', 'FFF6E9')[i % 2], lit))) for i in range(5)]; path(c, ('M', -s * .65, 0), ('C', -s * .62, -s * .30, -s * .32, -s * .42, 0, -s * .42), ('C', s * .32, -s * .42, s * .62, -s * .30, s * .65, 0), 'Z'); c.set_source_rgb(*mink(lit)); c.set_line_width(s * .06); c.stroke(); c.restore()
def binomask24(c, k=1.0, r=300, y=800):
    """The world through binoculars."""
    c.push_group(); c.set_source_rgb(*rgb('0A0B22')); c.paint(); c.set_operator(cairo.OPERATOR_CLEAR); [(c.new_path(), c.arc(540 + m * 190, y, r * k, 0, 2 * math.pi), c.fill()) for m in (-1, 1)]; c.set_operator(cairo.OPERATOR_OVER); [(c.new_path(), c.arc(540 + m * 190, y, r * k, 0, 2 * math.pi), c.set_source_rgba(.35, .42, .80, .5), c.set_line_width(10), c.stroke()) for m in (-1, 1)]; c.save(); c.set_operator(cairo.OPERATOR_CLEAR); [(c.new_path(), c.arc(540 + m * 190, y, r * k - 6, 0, 2 * math.pi), c.fill()) for m in (-1, 1)]; c.restore(); c.pop_group_to_source(); c.paint()
def bowling24(c, x, y, s, rot=0.0, lit=1.0): c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); fill_stroke(c, mt('4A3F9E', lit), .13, mink(lit)); [(oval(c, a, b, .13, .16), fillc(c, mink(lit))) for a, b in ((-.12, -.46), (.24, -.42), (.06, -.10))]; c.new_path(); c.arc(0, 0, .78, math.pi * 1.05, math.pi * 1.35); c.set_source_rgba(1, 1, 1, .6); c.set_line_width(.10); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore()
def noodle24(c, x, y, s, rot=0.0, lit=1.0): c.save(); c.translate(x, y); c.rotate(rot); P = curve24([(-s * .5, s * .06), (-s * .2, -s * .06), (s * .2, s * .05), (s * .5, -s * .05)], 8); line(c, P, s * .15, mink(lit)); line(c, P, s * .10, mt('5FD35F', lit)); c.restore()
def furrow24(c, x0, y0, x1, y1, P, w=16, gap=54): [line(c, [(x0 + d * .3, y0 + d), (lerp(x0, x1, .5) + d * .3, lerp(y0, y1, .5) + d + 8), (x1 + d * .3, y1 + d)], w, P['sand'][2], .75) or line(c, [(x0 + d * .3, y0 + d - w * .4), (lerp(x0, x1, .5) + d * .3, lerp(y0, y1, .5) + d + 8 - w * .4), (x1 + d * .3, y1 + d - w * .4)], w * .3, mix(P['sand'][0], (1, 1, 1), .4), .6) for d in (0, gap)]
