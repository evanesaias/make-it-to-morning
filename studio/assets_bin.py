"""Set pieces for Night 27: corn (kernels, a crust over a hole, corn that flows, corn that holds on), a steel grain bin from outside, from inside, cut open and seen from the bottom up to its hatch, an auger, a spout, a farm in Iowa at dusk, with the power out and at sunrise,
somebody at the hatch who can be a man with a cap or a crow, Carl the crow (sitting, flying, close, from below), a volunteer fire chief, a rescue tube, a look into the corn at crossed arms, a fire engine on a farm."""
from assets import *
from assets_moose import path, flip_x, rrect_, mt, mink
from assets_ice import lgrad, soft, sun_, rays
from assets_ski import cross_, tick_, shake
from assets_cave import soundword
from runstory import bow, heropack, RIB

def fd(a, b, k): return mix(rgb(a) if isinstance(a, str) else a, rgb(b) if isinstance(b, str) else b, clamp(k))
CORN = ('FFC93A', 'FFD866', 'F2A92E', 'FFE08C', 'E8982A'); CORND = '9A5A1E'
STEEL, STEELL, STEELD = 'A9B7CC', 'D6E0EE', '6C7C96'
# ---------------- corn ----------------
def kern27(c, x, y, s, rot=0.0, col='FFC93A', lit=1.0, ink=.9, tip=True):
    """One kernel. s: its length."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); path(c, ('M', -.10, .50), ('C', -.42, .20, -.52, -.20, -.36, -.42), ('C', -.22, -.54, .22, -.54, .36, -.42), ('C', .52, -.20, .42, .20, .10, .50), 'Z'); fillc(c, mt(col, lit))
    if tip: path(c, ('M', -.10, .50), ('C', -.24, .38, -.28, .26, -.30, .16), ('C', -.10, .28, .10, .28, .30, .16), ('C', .28, .26, .24, .38, .10, .50), 'Z'); fillc(c, mt('FFF3CE', lit)); oval(c, -.10, -.22, .13, .09, -.3); fillc(c, (1, 1, 1), .45 * lit)
    if ink > .02: path(c, ('M', -.10, .50), ('C', -.42, .20, -.52, -.20, -.36, -.42), ('C', -.22, -.54, .22, -.54, .36, -.42), ('C', .52, -.20, .42, .20, .10, .50), 'Z'); c.set_source_rgba(*mt(CORND, lit), ink); c.set_line_width(.085); c.stroke()
    c.restore()
_c27 = {}
def corntile27(s=26, S=520, seed=3):
    """A square of corn that repeats without a seam. s: length of a kernel."""
    if ('t', s) in _c27: return _c27['t', s]
    sf, c = surface(S, S); c.set_source_rgb(*rgb('B8701F')); c.paint(); R = random.Random(seed); n = int(S * S / (s * s) * 3.1)
    for i in range(n):
        x, y, r, col, q = R.uniform(0, S), R.uniform(0, S), R.uniform(0, 6.3), R.choice(CORN), s * R.uniform(.85, 1.1)
        for ox in (-S, 0, S):
            for oy in (-S, 0, S):
                if -s < x + ox < S + s and -s < y + oy < S + s: kern27(c, x + ox, y + oy, q, r, col)
    p = cairo.SurfacePattern(sf); p.set_extend(cairo.EXTEND_REPEAT); p.set_filter(cairo.FILTER_BILINEAR); _c27['t', s] = p; return p
def cornfill27(c, lit=1.0, s=26, dx=0.0, dy=0.0, shade=None):
    """Fill the current path with corn. shade: (y0, y1, how dark at y1)."""
    c.save(); c.clip(); c.save(); c.translate(dx, dy); c.set_source(corntile27(s)); c.paint(); c.restore(); wash(c, (.05, .05, .16), .80 * (1 - lit))
    if shade: lgrad(c, 0, shade[0], 0, shade[1], ((0, (.25, .10, .02), 0), (1, (.10, .03, .06), shade[2]))); c.paint()
    c.restore()
# ---------------- inside, on the corn ----------------
R27 = 4.5
class Bin27:
    """Somebody stands at the wall and looks across. y: metres above the corn."""
    def __init__(s, cy=1.5, f=800.0, hy=690, back=.9): s.cy, s.f, s.hy, s.b = cy, f, hy, back * R27
    def p(s, x, y, z): d = max(.4, z + s.b); return 540 + s.f * x / d, s.hy - s.f * (y - s.cy) / d
    def m(s, z): return s.f / max(.4, z + s.b)
def inwall27(c, lit=.5, light=0.0, v=None):
    """The steel wall in rings, with bolts, and the ladder on the right."""
    v = v or Bin27(); key = ('w', round(lit, 2), round(v.hy), round(v.cy, 2))
    if key not in _c27:
        s, x = surface(W, 1400); x.set_source_rgb(*mt(STEELD, lit)); x.paint(); A = [math.radians(a) for a in range(-66, 67, 6)]
        for i in range(44):
            y0, y1 = .28 * i - .3, .28 * (i + 1) - .3; q = .5 + .5 * math.cos(i * math.pi); P0 = [v.p(R27 * math.sin(a), y0, R27 * math.cos(a)) for a in A]; P1 = [v.p(R27 * math.sin(a), y1, R27 * math.cos(a)) for a in A]; poly(x, P0 + P1[::-1]); fillc(x, mix(mt(STEEL, lit), mt(STEELD, lit), .25 + .55 * q)); line(x, P1, 3, mink(lit), .30)
        for a in range(-60, 61, 20):
            b = math.radians(a + 6); line(x, [v.p(R27 * math.sin(b), y, R27 * math.cos(b)) for y in (-.3, 6, 12)], 5, mink(lit), .45)
            for j in range(40): X, Y = v.p(R27 * math.sin(b) + .10, .28 * j, R27 * math.cos(b)); x.new_path(); x.arc(X, Y, 4.5, 0, 2 * math.pi); fillc(x, mt(STEELL, lit)); x.new_path(); x.arc(X, Y, 4.5, 0, 2 * math.pi); x.set_source_rgba(*mink(lit), .6); x.set_line_width(2); x.stroke()
        b = math.radians(38)
        for d in (-.24, .24): line(x, [v.p(R27 * .96 * math.sin(b) + d, y, R27 * .96 * math.cos(b)) for y in (0, 12)], 17, mink(lit)); line(x, [v.p(R27 * .96 * math.sin(b) + d, y, R27 * .96 * math.cos(b)) for y in (0, 12)], 9, mt(STEELL, lit))
        for j in range(26): P = [v.p(R27 * .96 * math.sin(b) + d, .4 + .42 * j, R27 * .96 * math.cos(b)) for d in (-.24, .24)]; line(x, P, 14, mink(lit)); line(x, P, 7, mt(STEELL, lit))
        g = cairo.LinearGradient(0, 0, W, 0); [g.add_color_stop_rgba(p_, .03, .04, .12, a_) for p_, a_ in ((0, .62), (.32, .05), (.68, .05), (1, .62))]; x.set_source(g); x.paint(); _c27[key] = s
    blit(c, _c27[key])
def cornfloor27(c, t=0.0, lit=1.0, v=None, dip=0.0, flow=0.0, at=(0.0, 0.0), speed=1.0):
    """The corn he stands in, in perspective. dip: a funnel around the point at; flow: kernels slide into it."""
    v = v or Bin27(); key = ('f', round(v.hy), round(v.cy, 2))
    if key not in _c27:
        s, x = surface(W, H); yf = v.p(0, 0, R27)[1]; x.set_source_rgb(*rgb('D98E22')); x.paint(); R = random.Random(8); K = []
        for i in range(5200): z = -v.b + .62 + (R27 + v.b - .62) * R.random() ** 1.55; X = R.uniform(-1, 1) * 560 / v.m(z); K.append((z, X))
        for z, X in sorted(K, key=lambda q: -q[0]):
            if z ** 2 + X ** 2 > R27 ** 2: continue
            px, py = v.p(X, 0, z); kern27(x, px, py, max(5, .165 * v.m(z)), R.uniform(0, 6.3), R.choice(CORN), 1, .9, v.m(z) > 70)
        _c27[key] = (s, yf)
    s, yf = _c27[key]; c.save(); P = [v.p(R27 * math.sin(math.radians(a)), .02 + .03 * math.sin(a * .21), R27 * math.cos(math.radians(a))) for a in range(-80, 81, 5)]; poly(c, [(-400, H + 200)] + P + [(W + 400, H + 200)]); c.clip(); blit(c, s); lgrad(c, 0, 1200, 0, H, ((0, '7A3E12', 0), (1, '4A2010', .62))); c.paint(); cx, cy = v.p(at[0], 0, at[1]); m = v.m(at[1])
    if dip > .02:
        for i in range(5): oval(c, cx, cy + 6 * i, m * (1.55 - .27 * i) * dip, m * (.50 - .085 * i) * dip); fillc(c, (.36, .14, .02), .17)
    if flow > .02:
        R = random.Random(5)
        for i in range(230):
            a, r0, sp = R.uniform(0, 6.283), R.uniform(.0, 1), R.uniform(.7, 1.3); u = (r0 + t * .55 * sp * speed) % 1; q = 1.9 * (1 - u) ** 1.25 + .16; X, Z = at[0] + q * math.cos(a), at[1] + q * .95 * math.sin(a)
            if X ** 2 + Z ** 2 < R27 ** 2 and Z > -v.b + .7: px, py = v.p(X, -.30 * dip * max(0, 1 - q / 1.5), Z); kern27(c, px, py, .175 * v.m(Z), a * 3 + t * 5 * sp, CORN[i % 5], 1, .9, v.m(Z) > 70)
    wash(c, (.05, .06, .18), .84 * (1 - lit)); c.restore()
def beam27(c, x0, y0, x1, y1, w0, w1, a, col=(.80, .90, 1), t=0.0):
    """Light that falls through the hatch, with dust in it."""
    if a < .01: return
    poly(c, [(x0 - w0, y0), (x0 + w0, y0), (x1 + w1, y1), (x1 - w1, y1)]); lgrad(c, x0, y0, x1, y1, ((0, col, .44 * a), (1, col, .10 * a))); c.fill(); R = random.Random(2)
    for i in range(40): u = (R.random() + t * .03 * R.uniform(.4, 1)) % 1; k = R.uniform(-.9, .9); x = lerp(x0, x1, u) + k * lerp(w0, w1, u) + 6 * math.sin(t + i); c.new_path(); c.arc(x, lerp(y0, y1, u), R.uniform(1.5, 4), 0, 2 * math.pi); fillc(c, (1, 1, .95), .55 * a)
def stuck27(c, t, x=540, y=960, r=140, deep=0.0, arms='down', lit=1.0, ribbon=True, **k):
    """Him in the corn, up to the chest. y: the middle of his head; deep: 1 is up to the chin. arms: down, cross, up, hatch (one hand shows up)."""
    hd = {'down': ((-1.35, 2.15), (1.35, 2.15)), 'cross': ((.62, 1.62), (-.62, 1.80)), 'up': ((-1.45, -.55), (1.45, -.55)), 'hatch': ((-1.35, 2.15), (1.15, -.75)), 'spread': ((-1.9, 1.35), (1.9, 1.35))}[arms]; bd = {'cross': (1, -1), 'up': (-1, 1), 'hatch': (1, 1)}.get(arms, (1, -1)); yb = y + r * (2.10 - .75 * deep); c.save(); c.rectangle(-400, -400, W + 800, yb + 400 + 40); c.clip(); (rr(c, x - r * 1.5, y + r * 1.02, r * .72, r * 1.6, r * .2), fill_stroke(c, SUN, r * .10)) if ribbon else None; bust(c, x, y, r, t, hands=hd, bends=bd, **k); (bow(c, x - r * 1.18, y + r * 1.12, r * .52, t, .3, lit) if ribbon else None); c.restore(); collar27(c, x, yb, r * 1.75, r * .42, lit)
def collar27(c, x, y, a, b, lit=1.0, seed=4, back=False):
    """Loose corn around him, so that he stands in it and not behind it."""
    R = random.Random(seed); K = [(R.uniform(-1, 1), R.uniform(-.25, 1)) for _ in range(150)]
    for u, v in sorted(K, key=lambda q: q[1]):
        if u * u + max(0, v) ** 2 > 1.05: continue
        kern27(c, x + u * a, y + v * b, 31 + 8 * v, R.uniform(0, 6.3), R.choice(CORN), lit)
# ---------------- up to the hatch ----------------
def hatch27(c, t, sky='night', lit=.36, who=None, cx=540, cy=640, r=250, snowy=0.0, glow_=0.0):
    """From the bottom up: ribs of the roof, and a round piece of sky. who(c): somebody in it."""
    c.set_source_rgb(*mt('4A5A78', lit)); c.paint(); n = 16
    for i in range(n):
        a0, a1 = 2 * math.pi * i / n + .1, 2 * math.pi * (i + 1) / n + .1; P = [(cx + math.cos(a) * q, cy + math.sin(a) * q) for a, q in ((a0, r * 1.02), (a0, 1700), (a1, 1700), (a1, r * 1.02))]; poly(c, P); fillc(c, mix(mt(STEELD, lit), mt('3A4866', lit), .5 + .5 * math.cos(i * math.pi))); line(c, P[:2], 17, mink(lit)); line(c, [(p[0] + 5, p[1] - 3) for p in P[:2]], 5, mt(STEELL, lit), .5)
    for q in (430, 640, 900, 1230): c.new_path(); c.arc(cx, cy, q, 0, 2 * math.pi); c.set_source_rgba(*mink(lit), .55); c.set_line_width(9); c.stroke()
    S = {'dusk': ('3A3A78', 'E08A8A', 'FFC58A'), 'night': ('0A1030', '16204A', '2C3C78'), 'late': ('060A22', '0E1638', '1C2A58'), 'pre': ('1A2458', '5A4E8E', 'C07A9A'), 'dawn': ('6EA0E8', 'FFD9A0', 'FFE9B8')}[sky]; c.new_path(); c.arc(cx, cy, r, 0, 2 * math.pi); c.save(); c.clip(); lgrad(c, 0, cy - r, 0, cy + r, ((0, S[0], 1), (.6, S[1], 1), (1, S[2], 1))); c.paint(); R = random.Random({'night': 5, 'late': 9}.get(sky, 5))
    if sky in ('night', 'late'): [(c.new_path(), c.arc(cx + R.uniform(-r, r), cy + R.uniform(-r, r), R.uniform(1.5, 4.5), 0, 2 * math.pi), fillc(c, (1, 1, 1), R.uniform(.4, 1) * (.7 + .3 * math.sin(t * 3 + i)))) for i in range(60)]
    if glow_ > .02: soft(c, cx - 40, cy + 60, r * 1.2, r * 1.2, (1, .93, .72), glow_)
    (who(c) if who else None)
    if snowy > .02: snow(c, t, .15, .7, snowy, (0, 1), .8)
    c.restore(); c.new_path(); c.arc(cx, cy, r + 9, 0, 2 * math.pi); c.set_source_rgb(*mink(lit)); c.set_line_width(40); c.stroke(); c.new_path(); c.arc(cx, cy, r + 9, 0, 2 * math.pi); c.set_source_rgb(*mt(STEEL, lit)); c.set_line_width(20); c.stroke()
    [(c.new_path(), c.arc(cx + (r + 9) * math.cos(a), cy + (r + 9) * math.sin(a), 8, 0, 2 * math.pi), fill_stroke(c, mt(STEELL, lit), 4, mink(lit))) for a in [i * math.pi / 8 for i in range(16)]]
def shape27(c, x, y, s, t=0.0, tilt=0.0, talk=0.0, col=(.02, .03, .09), rim=(.55, .68, 1), a=.8):
    """Somebody at the hatch, dark against the sky: a head, the peak of a cap, two shoulders. Everybody takes it for a man. talk: the peak opens a little, and nobody notices. x, y: the middle of the head."""
    def go(c):
        path(c, ('M', x - s * 1.50, y + s * 3.2), ('C', x - s * 1.58, y + s * 1.62, x - s * 1.10, y + s * 1.02, x - s * .34, y + s * .86), ('L', x + s * .34, y + s * .86), ('C', x + s * 1.10, y + s * 1.02, x + s * 1.58, y + s * 1.62, x + s * 1.48, y + s * 3.2), 'Z'); c.fill(); c.save(); c.translate(x, y); c.rotate(tilt); peak27(c, s, talk); c.restore()
    c.set_source_rgba(*rim, a); c.save(); c.translate(-5, -6); go(c); c.restore(); c.set_source_rgb(*col); go(c)
def peak27(c, s, talk=0.0):
    """Head and peak as one dark shape. The same outline fits a man with a cap and a crow that looks up a little."""
    b = .12 * talk; path(c, ('M', -s * .80, s * .10), ('C', -s * .88, -s * .62, -s * .52, -s * .98, -s * .02, -s * .98), ('C', s * .42, -s * .98, s * .74, -s * .74, s * .80, -s * .40), ('C', s * .92, s * .30, s * .50, s * .86, 0, s * .86), ('C', -s * .50, s * .86, -s * .78, s * .50, -s * .80, s * .10), 'Z'); c.fill()
    path(c, ('M', s * .30, -s * .72), ('C', s * .70, -s * (.72 + b), s * 1.06, -s * (.64 + b), s * 1.34, -s * (.48 + b)), ('C', s * 1.44, -s * (.42 + b), s * 1.42, -s * (.29 + b), s * 1.30, -s * (.30 + b * .8)), ('C', s * 1.05, -s * .34, s * .85, -s * .33, s * .50, -s * .28), 'Z'); c.fill()
    path(c, ('M', s * .50, -s * .36), ('C', s * .80, -s * (.36 - b), s * 1.02, -s * (.35 - b), s * 1.22, -s * (.31 - b * 1.6)), ('C', s * 1.0, -s * (.22 - b * 1.4), s * .82, -s * .18, s * .52, -s * .12), 'Z')
    if talk > .1: c.fill()
    else: c.new_path()
# ---------------- Carl ----------------
FEA, FEAL, FEAD = '2A2E4E', '4C5AA0', '171A34'
def crowhead27(c, x, y, s, t=0.0, talk=0.0, tilt=0.0, look=(0, 0), blink=0.0, lit=1.0, face=1, lid=0.0):
    """Carl, close, in the light. The same outline as at night: what looked like the peak of a cap is his beak."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = s * .075; b = .20 * talk; c.save(); c.translate(x, y); c.scale(face, 1); c.rotate(tilt); c.set_line_join(cairo.LINE_JOIN_ROUND)
    path(c, ('M', s * .46, -s * .32), ('C', s * .85, -s * (.32 - b), s * 1.10, -s * (.31 - b), s * 1.38, -s * (.28 - b * 1.6)), ('C', s * 1.10, -s * (.16 - b * 1.4), s * .85, -s * .08, s * .46, s * .02), 'Z'); fill_stroke(c, q('5E6A88'), lw, ink)
    if talk > .1: path(c, ('M', s * .52, -s * .30), ('C', s * .80, -s * (.34 + b * .3), s * 1.0, -s * (.34 + b * .3), s * 1.18, -s * (.32 + b * .2)), ('L', s * 1.16, -s * (.30 - b * 1.1)), ('C', s * .95, -s * (.28 - b * .8), s * .75, -s * .26, s * .52, -s * .24), 'Z'); fillc(c, q('C24A54'))
    path(c, ('M', s * .12, -s * .78), ('C', s * .55, -s * (.80 + b), s * 1.10, -s * (.66 + b), s * 1.50, -s * (.40 + b)), ('C', s * 1.56, -s * (.32 + b), s * 1.46, -s * (.29 + b * .8), s * 1.38, -s * (.30 + b * .6)), ('C', s * 1.10, -s * .36, s * .85, -s * .34, s * .44, -s * .26), 'Z'); fill_stroke(c, q('7886A6'), lw, ink); line(c, [(s * .42, -s * .64), (s * .80, -s * (.63 + b * .5)), (s * 1.12, -s * (.52 + b * .8))], s * .06, (1, 1, 1), .35)
    oval(c, 0, 0, s * .80, s * .84); fill_stroke(c, q(FEA), lw, ink); c.save(); oval(c, 0, 0, s * .80, s * .84); c.clip(); soft(c, -s * .10, -s * .52, s * .75, s * .42, q(FEAL), .9); [line(c, [(s * (-.55 + .22 * i), s * (.52 + .10 * (i % 2))), (s * (-.47 + .22 * i), s * (.70 + .10 * (i % 2)))], s * .05, q(FEAD), .8) for i in range(6)]; c.restore()
    [line(c, [(-s * .10 + s * .10 * i, -s * .82), (-s * .22 + s * .12 * i, -s * (1.02 - .04 * i))], s * .07, ink) for i in range(3)]; ex, ey = s * .26, -s * .20
    c.new_path(); c.arc(ex, ey, s * .235, 0, 2 * math.pi); fill_stroke(c, q('FFFFFF'), lw * .8, ink)
    if blink < .5: c.new_path(); c.arc(ex + look[0] * s * .09, ey + look[1] * s * .09, s * .135, 0, 2 * math.pi); fillc(c, ink); c.new_path(); c.arc(ex + look[0] * s * .09 + s * .045, ey + look[1] * s * .09 - s * .05, s * .045, 0, 2 * math.pi); fillc(c, (1, 1, 1))
    if blink >= .5 or lid > .02: g = 1 if blink >= .5 else lid; c.save(); c.new_path(); c.arc(ex, ey, s * .235, 0, 2 * math.pi); c.clip(); c.rectangle(ex - s * .3, ey - s * .30, s * .6, s * (.06 + .50 * g)); fillc(c, q(FEAL)); line(c, [(ex - s * .3, ey - s * (.24 - .50 * g)), (ex + s * .3, ey - s * (.24 - .50 * g))], lw * .8, ink); c.restore()
    c.restore()
def crow27(c, x, y, s, t=0.0, lit=1.0, face=1, ribbon=True, pose='sit', fl=0.0, **hd):
    """All of Carl. x, y: his feet; s: the size of his head; fl: 0 to 1 wings folded or spread. The red ribbon is tied to his leg."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = s * .085; c.save(); c.translate(x, y); c.scale(face, 1); c.set_line_join(cairo.LINE_JOIN_ROUND)
    path(c, ('M', -s * 1.2, -s * 1.3), ('L', -s * 2.75, -s * .30), ('L', -s * 2.45, -s * .02), ('L', -s * 1.95, -s * .10), ('L', -s * .8, -s * .75), 'Z'); fill_stroke(c, q(FEAD), lw, ink)
    if pose == 'sit':
        for k in (-.20, .32):
            line(c, [(s * k, -s * .9), (s * (k + .03), -s * .06)], s * .24, ink); line(c, [(s * k, -s * .9), (s * (k + .03), -s * .06)], s * .12, q('5E6A88')); [(line(c, [(s * (k + .03), -s * .06), (s * (k + .03 + d), s * .04)], s * .20, ink), line(c, [(s * (k + .03), -s * .06), (s * (k + .03 + d), s * .04)], s * .09, q('5E6A88'))) for d in (.34, .10, -.22)]
        if ribbon: bow(c, s * .35, -s * .42, s * .62, t, .5, lit, ink)
    path(c, ('M', s * .55, -s * 2.55), ('C', s * 1.25, -s * 1.9, s * 1.05, -s * .75, s * .10, -s * .62), ('C', -s * .75, -s * .52, -s * 1.45, -s * .95, -s * 1.42, -s * 1.55), ('C', -s * 1.35, -s * 2.15, -s * .75, -s * 2.55, -s * .45, -s * 2.75), 'Z'); fill_stroke(c, q(FEA), lw, ink); soft(c, s * .45, -s * 1.55, s * .45, s * .75, q(FEAL), .7)
    if fl < .5:
        path(c, ('M', -s * .30, -s * 2.35), ('C', s * .35, -s * 2.05, s * .30, -s * 1.30, -s * .35, -s * 1.02), ('C', -s * 1.0, -s * .80, -s * 1.75, -s * .72, -s * 2.15, -s * .52), ('C', -s * 1.85, -s * 1.15, -s * 1.35, -s * 2.0, -s * .30, -s * 2.35), 'Z'); fill_stroke(c, mix(q(FEA), q(FEAL), .35), lw, ink); [line(c, [(-s * (.10 + .25 * i), -s * (1.35 - .10 * i)), (-s * (.95 + .30 * i), -s * (.92 - .09 * i))], s * .06, ink, .7) for i in range(3)]
    else:
        up = math.sin(t * 16); P = [(-s * .1, -s * 2.0), (-s * .9, -s * (2.6 + 1.3 * up)), (-s * 2.2, -s * (3.0 + 2.6 * up)), (-s * 3.4, -s * (2.4 + 2.6 * up)), (-s * 2.9, -s * (1.8 + 1.7 * up)), (-s * 2.4, -s * (1.6 + 1.1 * up)), (-s * 1.6, -s * (1.4 + .5 * up)), (-s * .6, -s * 1.2)]; poly(c, P); fill_stroke(c, mix(q(FEA), q(FEAL), .35), lw, ink)
    c.restore(); crowhead27(c, x + face * s * .12, y - s * 3.0, s, t, face=face, lit=lit, **hd)
def feather27(c, x, y, s, rot, lit=1.0, rim=(.66, .76, 1)):
    """A black feather with a light edge. s: length."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND)
    def vane(): path(c, ('M', .10, -.50), ('C', .17, -.47, .185, -.36, .175, -.24), ('L', .115, -.24), ('L', .172, -.17), ('C', .17, -.06, .155, .02, .135, .10), ('L', .075, .06), ('L', .118, .16), ('C', .10, .24, .06, .30, .01, .33), ('C', -.035, .22, -.055, .06, -.04, -.10), ('C', -.03, -.28, .02, -.44, .10, -.50), 'Z')
    vane(); c.set_source_rgba(*rim, .9 * lit); c.set_line_width(.045); c.stroke_preserve(); c.save(); c.clip(); lgrad(c, -.05, 0, .19, 0, ((0, '10132A', 1), (.40, '1B2044', 1), (.46, '39458C', 1), (1, '20264E', 1))); c.paint(); c.restore(); c.new_path(); c.move_to(.095, -.47); c.curve_to(.035, -.25, .015, .1, -.02, .56); c.set_source_rgba(*rim, lit); c.set_line_width(.022); c.stroke(); c.restore()
# ---------------- the fire chief ----------------
def chief27(c, x, y, r, t=0.0, mood='calm', look=(0, 0), talk=0.0, blink=0.0, lit=1.0, tilt=0.0, arms=None, body=True):
    """A volunteer: a coat from the fire house, a cap from the seed shop, a grey moustache."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = r * .115; coat = q('B98A4E')
    if body:
        def coat_(): path(c, ('M', x - r * 1.55, y + r * 9), ('C', x - r * 1.60, y + r * 2.0, x - r * 1.2, y + r * 1.25, x, y + r * 1.08), ('C', x + r * 1.2, y + r * 1.25, x + r * 1.60, y + r * 2.0, x + r * 1.55, y + r * 9), 'Z')
        coat_(); c.save(); c.clip_preserve(); c.set_source_rgb(*coat); c.fill(); [(line(c, [(x - r * 2, y + r * yy), (x + r * 2, y + r * yy)], r * .38, q('E9F04E')), line(c, [(x - r * 2, y + r * yy), (x + r * 2, y + r * yy)], r * .15, q('EEF3F8'))) for yy in (3.05, 5.2)]; line(c, [(x, y + r * 1.3), (x, y + r * 9)], r * .10, ink, .6); [(rrect_(c, x - r * .14, y + r * (1.75 + .75 * i), r * .28, r * .14, r * .05, q('8C98A8'), lw * .5, ink)) for i in range(4)]; c.restore(); coat_(); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
        for k in (-1, 1): path(c, ('M', x, y + r * 1.62), ('L', x + k * r * .78, y + r * 1.50), ('L', x + k * r * .86, y + r * .80), ('L', x + k * r * .30, y + r * .92), 'Z'); fill_stroke(c, mix(coat, ink, .18), lw * .8, ink)
    c.save(); c.translate(x, y); c.rotate(tilt); c.translate(-x, -y)
    for k in (-1, 1): c.new_path(); c.arc(x + k * r * .98, y + r * .06, r * .19, 0, 2 * math.pi); fill_stroke(c, q('E9B48E'), lw * .8, ink)
    c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); fill_stroke(c, q('F0BE98'), lw, ink); lx, ly = look[0] * r * .13, look[1] * r * .10; oval(c, x + lx * 1.3, y + r * .22 + ly, r * .19, r * .15); fill_stroke(c, q('E89C7C'), lw * .7, ink)
    for k in (-1, 1):
        px, py = x + k * r * .36 + lx, y - r * .02 + ly
        if blink > .5: line(c, [(px - r * .13, py), (px + r * .13, py)], lw * .8, ink)
        else: c.new_path(); c.arc(px, py, r * .105, 0, 2 * math.pi); fillc(c, ink); c.new_path(); c.arc(px + r * .035, py - r * .04, r * .035, 0, 2 * math.pi); fillc(c, (1, 1, 1))
        dy = {'grim': .09, 'huh': -.14 if k > 0 else .02, 'tired': .03}.get(mood, -.03) * r; line(c, [(px - k * r * .20, py - r * .24 + dy), (px + k * r * .20, py - r * .28 - dy * .35)], lw * 1.5, q('C9CDDA'))
    if talk > .08: oval(c, x + lx, y + r * .74, r * .20, r * (.06 + .15 * talk)); fill_stroke(c, q('7A2F38'), lw * .6, ink)
    mv = r * .05 * talk; path(c, ('M', x + lx, y + r * .40 - mv), ('C', x + lx - r * .28, y + r * .34 - mv, x + lx - r * .62, y + r * .46, x + lx - r * .74, y + r * .78), ('C', x + lx - r * .44, y + r * .74, x + lx - r * .16, y + r * .70, x + lx, y + r * .58), ('C', x + lx + r * .16, y + r * .70, x + lx + r * .44, y + r * .74, x + lx + r * .74, y + r * .78), ('C', x + lx + r * .62, y + r * .46, x + lx + r * .28, y + r * .34 - mv, x + lx, y + r * .40 - mv), 'Z'); fill_stroke(c, q('D9DCE8'), lw * .85, ink)
    path(c, ('M', x - r * 1.03, y - r * .30), ('C', x - r * 1.08, y - r * 1.05, x - r * .60, y - r * 1.34, x, y - r * 1.34), ('C', x + r * .60, y - r * 1.34, x + r * 1.08, y - r * 1.05, x + r * 1.03, y - r * .30), ('C', x + r * .5, y - r * .52, x - r * .5, y - r * .52, x - r * 1.03, y - r * .30), 'Z'); fill_stroke(c, q('2F7D4F'), lw, ink); path(c, ('M', x + r * .02, y - r * .50), ('C', x + r * .60, y - r * .66, x + r * 1.35, y - r * .62, x + r * 1.70, y - r * .36), ('C', x + r * 1.74, y - r * .24, x + r * 1.6, y - r * .20, x + r * 1.4, y - r * .22), ('C', x + r * 1.0, y - r * .28, x + r * .5, y - r * .30, x + r * .10, y - r * .30), 'Z'); fill_stroke(c, q('276B43'), lw, ink)
    rr(c, x - r * .52, y - r * 1.16, r * .86, r * .52, r * .1); fill_stroke(c, q('FFF6E9'), lw * .6, ink); text(c, 'CHIEF', x - r * .09, y - r * .80, r * .30, ink); c.restore()
    if arms: chiefarms27(c, x, y, r, arms, lit)
def chiefarms27(c, x, y, r, arms, lit=1.0):
    """His sleeves, from the shoulder through the elbow to the glove. arms: ((elbow, hand), (elbow, hand)) in head sizes from the middle of his head, or None."""
    [arm3(c, (x + k * r * 1.18, y + r * 1.95), (x + a_[0][0] * r, y + a_[0][1] * r), (x + a_[1][0] * r, y + a_[1][1] * r), r * 1.15, mt('B98A4E', lit), mt('4A5478', lit)) for k, a_ in zip((-1, 1), arms) if a_]
# ---------------- the farm ----------------
T27 = {'first': dict(sky=('2A3C86', '7A6CB4', 'F0A08A', 'FFB46E'), sn=('DCCBE4', '9698D0'), far='6E68A6', lit=.93), 'dusk': dict(sky=('232A66', '6A54A4', 'E8807E', 'FFC48A'), sn=('C9C2EA', '8C8AC8'), far='5A5490', lit=.90), 'dark': dict(sky=('060A20', '0D1536', '1B2756', '2C3A70'), sn=('46569A', '232E60'), far='141C42', lit=.50), 'dawn': dict(sky=('4F92E6', '9CC6F6', 'FFE2A6', 'FFBE68'), sn=('FFF6E6', 'BFD4F4'), far='8A9CC8', lit=1.0)}
def bin27(c, x, y, w, h, lit=.9, ladder=True, open_=1.0, who=None, snowy=1.0, seed=2):
    """A steel bin from outside: corrugated rings, a roof like a hat, a ladder, and a hatch near the top. x: middle, y: ground. who(c, x, y): somebody at the hatch."""
    ink = mink(lit); q = lambda v: mt(v, lit); L_, R_ = x - w / 2, x + w / 2; n = max(5, int(h / 46)); lw = max(5, w * .017)
    c.save(); path(c, ('M', L_, y - h), ('L', R_, y - h), ('L', R_, y), ('C', x + w * .25, y + w * .05, x - w * .25, y + w * .05, L_, y), 'Z'); c.save(); c.clip(); lgrad(c, L_, 0, R_, 0, ((0, q('8C9CB6'), 1), (.28, q('EDF3FB'), 1), (.62, q('AEBCD2'), 1), (1, q('5C6C88'), 1))); c.paint()
    for i in range(n + 2): yy = y - h + (h / n) * i; line(c, [(L_ + w * u, yy + w * .035 * math.sin(math.pi * u)) for u in (0, .1, .25, .5, .75, .9, 1)], max(2, w * .010), ink, .34); line(c, [(L_ + w * u, yy + h / n * .32 + w * .035 * math.sin(math.pi * u)) for u in (0, .1, .25, .5, .75, .9, 1)], max(2, w * .008), (1, 1, 1), .30 * lit)
    for u in (.18, .5, .80): line(c, [(L_ + w * u, y - h), (L_ + w * u, y + 40)], max(2, w * .007), ink, .38)
    c.restore(); path(c, ('M', L_, y - h), ('L', R_, y - h), ('L', R_, y), ('C', x + w * .25, y + w * .05, x - w * .25, y + w * .05, L_, y), 'Z'); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke(); ht = w * .36; ty = y - h - ht; e = w * .045
    path(c, ('M', L_ - e, y - h + 4), ('L', x - w * .075, ty), ('L', x + w * .075, ty), ('L', R_ + e, y - h + 4), ('C', x + w * .2, y - h + w * .06, x - w * .2, y - h + w * .06, L_ - e, y - h + 4), 'Z'); c.save(); c.clip(); lgrad(c, L_, 0, R_, 0, ((0, q('9AA9C2'), 1), (.34, q('F4F8FD'), 1), (.7, q('B6C3D8'), 1), (1, q('66768F'), 1))); c.paint(); [line(c, [(x + w * .075 * u, ty), (x + (w / 2 + e) * u, y - h + 8 + w * .04 * (1 - u * u))], max(2, w * .010), ink, .45) for u in (-.72, -.42, -.12, .18, .48, .78)]
    if snowy > .02: path(c, ('M', x + w * .02, ty - 4), ('L', R_ + e + 6, y - h - 10), ('L', R_ + e + 6, y - h + 14), ('C', x + w * .40, y - h - w * .06, x + w * .30, y - h - w * .03, x + w * .24, y - h - w * .09), ('C', x + w * .15, y - h - w * .10, x + w * .10, y - h - w * .20, x + w * .02, ty - 4), 'Z'); fillc(c, mix(q('FFFFFF'), q('B8C8EA'), .12))
    c.restore(); path(c, ('M', L_ - e, y - h + 4), ('L', x - w * .075, ty), ('L', x + w * .075, ty), ('L', R_ + e, y - h + 4), ('C', x + w * .2, y - h + w * .06, x - w * .2, y - h + w * .06, L_ - e, y - h + 4), 'Z'); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke(); rrect_(c, x - w * .09, ty - w * .05, w * .18, w * .07, w * .015, q('C8D2E2'), lw * .8, ink)
    hx, hy = x - w * .235, y - h - ht * .47; lx = L_ + w * .20
    if ladder:
        for d in (-.036, .036): line(c, [(lx + d * w, y - 4), (lx + d * w, y - h + 6), (hx + d * w, hy + w * .05)], lw * 1.5, ink); line(c, [(lx + d * w, y - 4), (lx + d * w, y - h + 6), (hx + d * w, hy + w * .05)], lw * .7, q('E3EAF4'))
        for i in range(int(h / (w * .07))): yy = y - w * .05 - i * w * .07; (line(c, [(lx - w * .036, yy), (lx + w * .036, yy)], lw * 1.2, ink), line(c, [(lx - w * .036, yy), (lx + w * .036, yy)], lw * .5, q('E3EAF4'))) if yy > y - h else None
    if who: who(c, hx, hy)
    c.save(); c.translate(hx, hy); c.rotate(-.64); rrect_(c, -w * .080, -w * .038, w * .160, w * .085, w * .015, mt('10162E', max(lit, .7)) if open_ > .1 else q('8C9CB6'), lw * .8, ink); (rrect_(c, -w * .095, -w * .038 - w * .125 * open_, w * .190, w * .125 * open_, w * .015, q('D6E0EE'), lw * .8, ink) if open_ > .1 and not who else None); c.restore(); c.restore(); return dict(hatch=(hx, hy), ladder=lx, eave=y - h, top=(x, ty))
def barn27(c, x, y, w, lit=.9, light=1.0):
    """The red barn, small, far behind."""
    ink = mink(lit); q = lambda v: mt(v, lit); h = w * .52; lw = max(4, w * .02); path(c, ('M', x - w / 2, y), ('L', x - w / 2, y - h * .72), ('L', x - w * .34, y - h * 1.22), ('L', x, y - h * 1.52), ('L', x + w * .34, y - h * 1.22), ('L', x + w / 2, y - h * .72), ('L', x + w / 2, y), 'Z'); fill_stroke(c, q('B8383A'), lw, ink); line(c, [(x - w * .53, y - h * .68), (x - w * .355, y - h * 1.24), (x, y - h * 1.56), (x + w * .355, y - h * 1.24), (x + w * .53, y - h * .68)], lw * 3.6, ink); line(c, [(x - w * .53, y - h * .68), (x - w * .355, y - h * 1.24), (x, y - h * 1.56), (x + w * .355, y - h * 1.24), (x + w * .53, y - h * .68)], lw * 2.0, q('FFFFFF')); rrect_(c, x - w * .20, y - h * .72, w * .40, h * .72, 4, q('A32C30'), lw * .8, ink); [line(c, P, lw * .9, q('FFF4E6')) for P in ([(x - w * .18, y - h * .68), (x + w * .18, y - 6)], [(x + w * .18, y - h * .68), (x - w * .18, y - 6)])]; rrect_(c, x - w * .07, y - h * 1.14, w * .14, h * .22, 3, mix(q('2A3050'), rgb('FFD98A'), light), lw * .7, ink)
def house27(c, x, y, w, lit=.9, light=1.0):
    """The white farmhouse. Its windows say if there is power."""
    ink = mink(lit); q = lambda v: mt(v, lit); h = w * .60; lw = max(4, w * .022); rrect_(c, x + w * .22, y - h * 1.75, w * .11, h * .6, 3, q('A85444'), lw * .8, ink); c.rectangle(x - w / 2, y - h, w, h); fill_stroke(c, q('F6F1EA'), lw, ink); [line(c, [(x - w / 2 + 4, y - h + h * u), (x + w / 2 - 4, y - h + h * u)], 2, ink, .18) for u in (.2, .4, .6, .8)]; poly(c, [(x - w * .60, y - h * .96), (x, y - h * 1.72), (x + w * .60, y - h * .96)]); fill_stroke(c, q('FFFFFF'), lw, ink); poly(c, [(x - w * .46, y - h * 1.0), (x, y - h * 1.52), (x + w * .46, y - h * 1.0)]); fill_stroke(c, q('F6F1EA'), lw * .7, ink); W_ = mix(q('27305A'), rgb('FFDB86'), light)
    for wx, wy in ((-.30, -.62), (.30, -.62), (0, -1.10)):
        if light > .05: glow(c, x + w * wx, y + h * wy, w * .30, rgb('FFC766'), .55 * light)
        rrect_(c, x + w * wx - w * .08, y + h * wy - h * .15, w * .16, h * .32, 3, W_, lw * .7, ink); line(c, [(x + w * wx, y + h * wy - h * .13), (x + w * wx, y + h * wy + h * .15)], lw * .5, ink)
    rrect_(c, x - w * .075, y - h * .52, w * .15, h * .52, 3, q('4B7BC0'), lw * .7, ink)
def pickup27(c, x, y, s, lit=.9, col='E8A13A', face=1, light=0.0, load=.6):
    """His truck, with some corn on it. x, y: ground under the middle; s: length."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.scale(face * s, s); lw = .018; c.set_line_join(cairo.LINE_JOIN_ROUND)
    if load > .02: path(c, ('M', -.47, -.24), ('C', -.38, -.24 - .10 * load, -.20, -.26 - .14 * load, -.02, -.24), 'Z'); fill_stroke(c, q('F6B93A'), lw * .8, ink); [kern27(c, -.42 + .045 * i, -.255 - .055 * load * math.sin(math.pi * (i + .5) / 9), .034, i * 1.3, CORN[i % 5], lit, .8, False) for i in range(9)]
    path(c, ('M', -.50, -.08), ('L', -.50, -.25), ('L', 0, -.25), ('L', .05, -.41), ('C', .06, -.43, .08, -.43, .10, -.43), ('L', .22, -.43), ('C', .26, -.43, .28, -.40, .31, -.26), ('L', .45, -.23), ('C', .49, -.22, .50, -.18, .50, -.14), ('L', .50, -.08), 'Z'); fill_stroke(c, q(col), lw, ink); path(c, ('M', .055, -.27), ('L', .095, -.395), ('L', .21, -.395), ('C', .235, -.395, .25, -.35, .265, -.27), 'Z'); fill_stroke(c, q('A9CDF2'), lw * .8, ink); line(c, [(-.49, -.17), (.49, -.17)], .012, ink, .35); line(c, [(.02, -.24), (.02, -.09)], .010, ink, .5)
    [(c.new_path(), c.arc(wx, -.075, .078, 0, 2 * math.pi), fill_stroke(c, q('23264A'), lw, ink), c.new_path(), c.arc(wx, -.075, .035, 0, 2 * math.pi), fill_stroke(c, q('C9D0EE'), lw * .7, ink)) for wx in (-.31, .32)]
    if light > .02: glow(c, .50, -.18, .22, rgb('FFF0B8'), .8 * light)
    c.restore()
def yard27(c, x, y, h, lit, on):
    ink = mink(lit); line(c, [(x, y), (x, y - h)], h * .040, ink); line(c, [(x, y), (x, y - h)], h * .018, mt('9A6A48', lit)); line(c, [(x, y - h), (x + h * .14, y - h * 1.03)], h * .032, ink); lx, ly = x + h * .16, y - h * 1.0; path(c, ('M', lx - h * .07, ly), ('C', lx - h * .05, ly - h * .07, lx + h * .05, ly - h * .07, lx + h * .07, ly), 'Z'); fill_stroke(c, mt('B6C3D8', lit), h * .014, ink)
    if on > .02: glow(c, lx, ly + h * .03, h * .75, rgb('FFE09A'), .60 * on); poly(c, [(lx - h * .05, ly), (lx + h * .05, ly), (lx + h * .34, y), (lx - h * .34, y)]); lgrad(c, 0, ly, 0, y, ((0, rgb('FFE9B0'), .42 * on), (1, rgb('FFE9B0'), .04 * on))); c.fill(); c.new_path(); c.arc(lx, ly + h * .012, h * .030, 0, 2 * math.pi); fillc(c, 'FFF7DC', on)
def farm27(c, t, tod='dusk', on=(1, 1, 1), engine=None, who=None, him=None, sun=0.0, flakes=.5, truck=True, front=None):
    """A farm in Iowa in January: snow, stubble, a house, a barn, and three steel bins. on: light of the house, the barn, the yard. engine: x of the fire engine. who(c, x, y): at the hatch. him(c, B): on the ladder. Returns the big bin."""
    P = T27[tod]; lit = P['lit']; S = P['sky']; ink = mink(lit); lgrad(c, 0, 0, 0, 1010, ((0, S[0], 1), (.45, S[1], 1), (.82, S[2], 1), (1, S[3], 1))); c.paint(); R = random.Random(4)
    if tod == 'dark': [(c.new_path(), c.arc(R.uniform(12, W - 12), R.uniform(12, 860), R.uniform(1.4, 4.2), 0, 2 * math.pi), fillc(c, (1, 1, 1), R.uniform(.35, .95) * (.75 + .25 * math.sin(t * 2.5 + i)))) for i in range(130)]
    if tod in ('dusk', 'first'): soft(c, 200 if tod == 'dusk' else 420, 1000, 620, 200, rgb('FFD890'), .75 if tod == 'dusk' else .4 + .5 * sun); [(oval(c, x_ + 6 * t, y_, a, b), fillc(c, col, .55)) for x_, y_, a, b, col in ((260, 420, 330, 24, 'C76A9A'), (820, 520, 300, 20, 'E88A8A'), (420, 640, 380, 22, 'FFB08A'), (900, 700, 260, 15, 'FFC89A'))]
    if tod == 'dawn': rays(c, 318, 870, t, .20 * sun, 18, rgb('FFF1C2'), 1700); sun_(c, 318, lerp(1040, 850, sun), 62, t, .5 + .5 * sun); [(oval(c, x_ + 6 * t, y_, a, b), fillc(c, col, .75)) for x_, y_, a, b, col in ((760, 430, 280, 24, 'FFFFFF'), (330, 560, 260, 18, 'FFF0D0'), (900, 660, 230, 16, 'FFE6B8'))]
    path(c, ('M', -200, 1010), ('C', 100, 960, 380, 990, 560, 984), ('C', 800, 976, 1000, 950, 1300, 990), ('L', 1300, 1100), ('L', -200, 1100), 'Z'); fillc(c, P['far']); [(oval(c, -40 + 62 * i, 985 - 10 * (i * 7 % 5), 34, 30 + 9 * (i * 3 % 4)), fillc(c, mix(rgb(P['far']), ink, .25))) for i in range(20) if i % 7 < 5]
    path(c, ('M', -300, 1040), ('C', 60, 1000, 420, 1030, 700, 1016), ('C', 900, 1008, 1100, 1024, 1400, 1010), ('L', 1400, 2200), ('L', -300, 2200), 'Z'); lgrad(c, 0, 1010, 0, 1700, ((0, P['sn'][0], 1), (1, P['sn'][1], 1))); c.fill()
    barn27(c, 1010, 1070, 250, lit, on[1]); house27(c, 128, 1082, 270, lit, on[0]); yard27(c, 306, 1112, 430, lit, on[2]); bin27(c, 905, 1140, 270, 290, lit, False, 0)
    lx, ly = 798, 330; c.save(); [line(c, [(lx + d, ly), (lx + d, 1150)], 13, ink) for d in (-24, 24)]; [line(c, [(lx + d, ly), (lx + d, 1150)], 6, mt('D6E0EE', lit)) for d in (-24, 24)]; [line(c, [(lx - 24, ly + 40 * i), (lx + 24, ly + 40 * (i + 1))][::1 if i % 2 else -1] if False else [(lx - 24 * (1 if i % 2 else -1), ly + 40 * i), (lx + 24 * (1 if i % 2 else -1), ly + 40 * (i + 1))], 5, ink) for i in range(20)]; line(c, [(lx, ly + 10), (606, 545)], 34, ink); line(c, [(lx, ly + 10), (606, 545)], 20, mt('C8D2E2', lit)); line(c, [(lx, ly + 10), (908, 730)], 30, ink); line(c, [(lx, ly + 10), (908, 730)], 17, mt('C8D2E2', lit)); rrect_(c, lx - 46, ly - 60, 92, 84, 12, mt('E3EAF4', lit), 11, ink); (glow(c, lx, ly - 78, 90, rgb('FF4A3A'), .8 * on[2]) if on[2] > .02 else None); c.new_path(); c.arc(lx, ly - 76, 15, 0, 2 * math.pi); fill_stroke(c, mix(mt('6A2430', lit), rgb('FF5A48'), on[2]), 7, ink); c.restore()
    soft(c, 600, 1214, 330, 26, ink, .30); B = bin27(c, 600, 1200, 470, 480, lit, True, 1.0, who); (him(c, B) if him else None)
    RR = random.Random(11)
    for i in range(12):
        yy = 1232 + 20 * i ** 1.42; g = 24 + 7.5 * i; k = .55 + .115 * i; xx = -80 + 13 * (i % 3)
        while xx < W + 60:
            hh, a_ = RR.uniform(13, 27) * k, RR.uniform(-.28, .28); line(c, [(xx, yy + 5 * k), (xx + 16 * k, yy + 7 * k)], 5 * k, ink, .14); line(c, [(xx, yy + 5 * k), (xx + hh * a_, yy - hh)], 8.5 * k, mt('9A6426', lit)); line(c, [(xx, yy + 4 * k), (xx + hh * a_, yy - hh + 1)], 5.2 * k, mt(('E3B25C', 'D39A40', 'F0C878')[RR.randrange(3)], lit)); xx += g * RR.uniform(.75, 1.25)
    if truck: soft(c, 235, 1262, 210, 20, ink, .35); pickup27(c, 235, 1262, 370, lit)
    if engine is not None: from assets_fire import truck19; soft(c, engine, 1300, 330, 22, ink, .35); truck19(c, engine, 1304, 640, t, lit)
    if front: front(c)
    if flakes > .02: snow(c, t, .45, .8, flakes, (0, 1), .8)
    return B
# ---------------- the bin cut open ----------------
CR27 = 800      # top of the crust in the cut view
def _hole27(c, k=1.0, w=1.0):
    """The hollow under the crust. k: 0 to 1, how high it reaches."""
    top = lerp(1380, 852, k); path(c, ('M', 540 - 330 * w, 1500), ('C', 540 - 356 * w, 1330, 540 - 330 * w, 1120, 540 - 262 * w, top + 120), ('C', 540 - 212 * w, top + 34, 540 - 120 * w, top + 4, 540, top), ('C', 540 + 130 * w, top + 2, 540 + 226 * w, top + 40, 540 + 280 * w, top + 128), ('C', 540 + 346 * w, 1130, 540 + 366 * w, 1330, 540 + 330 * w, 1500), 'Z')
def cut27(c, t, him=None, crack=0.0, gone=0.0, run=1.0, lit=.95, light=1.0, lamp=1.0):
    """Side view through the bin. Corn left and right, a thin crust, and below it nothing, down to the screw. him(c): he stands on the crust (his feet at y=CR27). crack: 0 to 1. gone: seconds since it broke."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.set_source_rgb(*q('5B6B88')); c.paint()
    for i in range(34): yy = -40 + 52 * i; line(c, [(xx, yy + 16 * math.sin(math.pi * clamp((xx + 10) / 1100))) for xx in range(0, W + 40, 60)], 20, q('74859F'), .75); line(c, [(xx, yy + 14 + 16 * math.sin(math.pi * clamp((xx + 10) / 1100))) for xx in range(0, W + 40, 60)], 4, ink, .28)
    [line(c, [(x_, -20), (x_, 1700)], 6, ink, .30) for x_ in (210, 430, 650, 870)]; lgrad(c, 0, 0, W, 0, ((0, (.03, .04, .12), .55), (.35, (.03, .04, .12), .05), (.65, (.03, .04, .12), .05), (1, (.03, .04, .12), .55))); c.paint()
    if light > .02: beam27(c, 330, -60, 560, 1000, 90, 300, light, (1, .93, .74), t)
    br = gone > 0; g = max(0, gone); GAP = (('M', 330, 600), ('L', 346, 804), ('L', 318, 838), ('L', 362, 878), ('L', 340, 930), ('L', 540, 985), ('L', 742, 930), ('L', 716, 880), ('L', 756, 842), ('L', 728, 806), ('L', 748, 600), 'Z')
    # the corn and the hollow
    if br: c.save(); path(c, *GAP); c.clip(); lgrad(c, 0, 770, 0, 960, ((0, '1C0E16', 0), (.35, '1C0E16', .9), (1, '1C0E16', 1))); c.paint(); c.restore(); c.save(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); path(c, *GAP); c.rectangle(-50, -50, W + 100, H + 100); c.clip(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    c.save(); path(c, ('M', 40, 742), ('C', 150, 750, 240, 786, 340, CR27 - 2), ('C', 460, CR27 + 4, 620, CR27 + 4, 740, CR27 - 2), ('C', 850, 786, 930, 752, 1040, 738), ('L', 1040, 1560), ('L', 40, 1560), 'Z'); c.save(); c.clip_preserve(); c.new_path(); c.set_fill_rule(cairo.FILL_RULE_WINDING); c.rectangle(0, 0, W, H); cornfill27(c, lit, 30, 0, 0, (900, 1560, .55))
    k = 1.0; _hole27(c, k); c.save(); c.clip(); c.save(); c.rectangle(0, 0, W, H); cornfill27(c, .16 * lit, 24, 9, 5); c.restore(); lgrad(c, 0, 840, 0, 1500, ((0, '1C0E16', .82), (.5, '120A1A', .72), (1, '1E1014', .40))); c.paint(); soft(c, 540, 1500, 420, 130, rgb('C9772A'), .55 * lit)
    if br: poly(c, [(300, 700), (780, 700), (700, 1500), (380, 1500)]); lgrad(c, 0, 800, 0, 1500, ((0, (1, .93, .74), .26 * light), (1, (1, .93, .74), .03))); c.fill()
    R = random.Random(9); n = 26 if not br else 0
    for i in range(n): sp = R.uniform(.55, 1.0); u = (t * sp * .8 + R.random()) % 1; x_ = 540 + R.uniform(-1, 1) * 210; y0 = 866 + 60 * abs(x_ - 540) / 210; kern27(c, x_, y0 + 640 * u * u, 26, t * 6 * sp + i, CORN[i % 5], lit * .9) if (i / n) < .10 + .9 * crack else None
    path(c, ('M', 150, 1620), ('L', 208, 1470), ('C', 330, 1440, 460, 1498, 540, 1506), ('C', 640, 1498, 760, 1438, 880, 1476), ('L', 930, 1620), 'Z'); c.save(); c.clip(); c.rectangle(0, 0, W, H); cornfill27(c, lit * .72, 30, 7, 11); c.restore(); c.restore()
    _hole27(c, k); c.set_source_rgba(.24, .10, .04, .95); c.set_line_width(15); c.stroke(); c.restore(); c.restore()
    if br:      # the middle of the crust is missing: a gap over the hollow, and what fell
        c.restore(); [line(c, P, 15, (.24, .10, .04)) for P in ([(345, 803), (318, 838), (362, 878), (342, 926)], [(729, 805), (756, 842), (716, 880), (738, 926)])]
        for i, (x0, w_, rv) in enumerate(((392, 88, -1.4), (478, 96, .9), (566, 92, -.7), (656, 98, 1.6), (520, 66, 2.4))):
            v = max(0, g - .02 * i); y_ = 822 + 1500 * v * v; c.save(); c.translate(x0 + 20 * v * (1 if i % 2 else -1), y_); c.rotate(rv * v * 2.2); path(c, ('M', -w_ / 2, -24), ('L', w_ / 2, -20), ('L', w_ * .42, 26), ('L', w_ * .05, 18), ('L', -w_ * .40, 28), 'Z'); c.save(); c.clip_preserve(); c.new_path(); c.rectangle(-90, -60, 180, 120); cornfill27(c, lit, 30, 11 * i, 5 * i); c.restore(); path(c, ('M', -w_ / 2, -24), ('L', w_ / 2, -20), ('L', w_ * .42, 26), ('L', w_ * .05, 18), ('L', -w_ * .40, 28), 'Z'); c.set_source_rgb(.24, .10, .04); c.set_line_width(9); c.stroke(); c.restore()
        R = random.Random(3); [kern27(c, (350 if i % 2 else 726) + (1 if i % 2 else -1) * (30 + 260 * v * R.uniform(.3, 1)), 800 + 40 * R.random() + 1300 * v * v - 60 * v, 27, 9 * v + i, CORN[i % 5], lit) for i in range(70) for v in [((g * .9 + R.random()) % .62)] if g > .05]
    if him: him(c)
    if crack > .01 and not br:
        R = random.Random(6)
        for i, (x0, y0, dx) in enumerate(((540, CR27 + 4, -1), (556, CR27 + 4, 1), (520, CR27 + 6, -.35), (574, CR27 + 6, .38), (500, CR27 + 2, -1.7), (596, CR27 + 2, 1.8))):
            q_ = clamp(crack * 1.5 - .10 * i); P = [(x0, y0)]
            for j in range(4): P.append((P[-1][0] + dx * 26 + R.uniform(-9, 9), P[-1][1] + (13 if j % 2 else 9)))
            m = max(2, int(1 + 4 * q_)); (line(c, P[:m], 11, (.24, .10, .04)), line(c, [(a_ + 3, b_ - 5) for a_, b_ in P[:m]], 3, rgb('FFF0B8'), .7)) if q_ > .05 else None
    # floor, trough and screw
    c.rectangle(-20, 1560, W + 40, 500); fillc(c, q('3A4560')); rrect_(c, -30, 1548, W + 60, 34, 6, q('A9B7CC'), 10, ink); screw27(c, 540, 1660, 1200, 74, t * run, lit); 
    for x_ in (0, W): c.rectangle(x_ - 48, -40, 96, 1640); fill_stroke(c, q('C8D2E2'), 13, ink); [line(c, [(x_ - 40, yy), (x_ + 40, yy)], 5, ink, .35) for yy in range(0, 1560, 52)]
    if lamp > .02: glow(c, 930, 1660, 170, rgb('FF4A3A'), .8 * lamp)
def screw27(c, x, y, w, r, t, lit=1.0, corn=True, seed=1):
    """An auger, from the side: a shaft with a band that winds round it. t: runs with the time."""
    ink = mink(lit); q = lambda v: mt(v, lit); p = r * 1.9; off = (t * p * 1.5) % p; rrect_(c, x - w / 2, y - r * 1.12, w, r * 2.24, r * .2, q('1E2640'), r * .14, ink); c.save(); rr(c, x - w / 2 + 4, y - r * 1.06, w - 8, r * 2.12, r * .2); c.clip()
    if corn: R = random.Random(seed); [kern27(c, x - w / 2 + (R.uniform(0, w) + t * p * 1.5) % w, y + r * R.uniform(.35, .95), r * .40, R.uniform(0, 6), CORN[i % 5], lit) for i in range(int(w / r * 2.6))]
    n = int(w / p) + 3; X0 = x - w / 2 - p + off
    for i in range(n): xx = X0 + i * p; path(c, ('M', xx + p * .62, y - r * .95), ('C', xx + p * .30, y - r * .3, xx + p * .30, y + r * .3, xx + p * .02, y + r * .95), ('L', xx + p * .20, y + r * .95), ('C', xx + p * .46, y + r * .3, xx + p * .46, y - r * .3, xx + p * .80, y - r * .95), 'Z'); fill_stroke(c, q('5E6E8C'), r * .10, ink)
    line(c, [(x - w / 2, y), (x + w / 2, y)], r * .52, ink); line(c, [(x - w / 2, y), (x + w / 2, y)], r * .32, q('B6C3D8')); line(c, [(x - w / 2, y - r * .07), (x + w / 2, y - r * .07)], r * .08, (1, 1, 1), .5 * lit)
    for i in range(n): xx = X0 + i * p; path(c, ('M', xx - p * .10, y - r * .98), ('C', xx + p * .28, y - r * .5, xx + p * .30, y + r * .5, xx + p * .62, y + r * .98), ('L', xx + p * .84, y + r * .98), ('C', xx + p * .50, y + r * .5, xx + p * .48, y - r * .5, xx + p * .12, y - r * .98), 'Z'); fill_stroke(c, q('D6E0EE'), r * .11, ink); line(c, [(xx + p * .06, y - r * .80), (xx + p * .33, y), (xx + p * .62, y + r * .74)], r * .07, (1, 1, 1), .75 * lit)
    c.restore(); rr(c, x - w / 2, y - r * 1.12, w, r * 2.24, r * .2); c.set_source_rgb(*ink); c.set_line_width(r * .14); c.stroke()
# ---------------- nothing comes out ----------------
def spout27(c, t, flow=0.0, last=None, lit=.92, him=None):
    """The pipe over the truck. flow: 0 to 1, how much corn comes; last: list of times (seconds of the shot) at which one last kernel falls. him(c): drawn between the sky and the pipe."""
    P = T27['dusk']; ink = mink(lit); q = lambda v: mt(v, lit); S = P['sky']; lgrad(c, 0, 0, 0, 1150, ((0, S[0], 1), (.45, S[1], 1), (.82, S[2], 1), (1, S[3], 1))); c.paint(); soft(c, 260, 1080, 700, 220, rgb('FFD890'), .6); c.rectangle(-200, 1090, W + 400, 1200); lgrad(c, 0, 1090, 0, 1700, ((0, P['sn'][0], 1), (1, P['sn'][1], 1))); c.fill(); bin27(c, 1010, 1330, 760, 1200, lit, False, 0)
    if him: him(c)
    X, Y = 470, 640; ang = .62; c.save(); c.translate(X, Y); c.rotate(-ang); rrect_(c, 20, -92, 900, 184, 8, q('B6C3D8'), 17, ink); [line(c, [(xx, -84), (xx, 84)], 9, ink, .5) for xx in (170, 350, 530, 710)]; c.rectangle(20, -82, 900, 40); fillc(c, (1, 1, 1), .35 * lit); c.rectangle(20, 40, 900, 44); fillc(c, ink, .20); c.restore()
    path(c, ('M', X - 96, Y - 66), ('L', X + 60, Y - 100), ('L', X + 118, Y + 40), ('L', X + 112, Y + 130), ('L', X - 104, Y + 130), 'Z'); fill_stroke(c, q('C8D2E2'), 17, ink); rrect_(c, X - 124, Y + 112, 256, 62, 12, q('E3EAF4'), 17, ink); oval(c, X + 4, Y + 176, 102, 22); fillc(c, q('141A30'))
    R = random.Random(7)
    if flow > .02: [kern27(c, X + 4 + R.uniform(-1, 1) * 66, Y + 190 + 560 * u * u, 34, t * 8 + i, CORN[i % 5], lit) for i in range(int(80 * flow)) for u in [((t * 1.5 + R.random()) % 1)]]
def bed27(c, t, lit=.92, level=1.0, y=1230):
    """The bed of the truck with a sad little heap of corn, in front."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); path(c, ('M', 60, y + 60), ('C', 220, y + 40, 330, y - 110 * level, 474, y - 120 * level), ('C', 620, y - 110 * level, 760, y + 30, 980, y + 60), ('L', 980, y + 200), ('L', 60, y + 200), 'Z'); c.save(); c.clip_preserve(); c.new_path(); c.rectangle(0, y - 200, W, 700); cornfill27(c, lit, 34, 0, y % 520); c.restore(); path(c, ('M', 60, y + 60), ('C', 220, y + 40, 330, y - 110 * level, 474, y - 120 * level), ('C', 620, y - 110 * level, 760, y + 30, 980, y + 60)); c.set_source_rgb(*rgb(CORND)); c.set_line_width(13); c.stroke(); c.restore(); path(c, ('M', -60, y + 30), ('L', W + 60, y + 30), ('L', W + 60, y + 900), ('L', -60, y + 900), 'Z'); fill_stroke(c, q('E8A13A'), 18, ink); rrect_(c, -60, y + 6, W + 120, 58, 14, q('F6BC5C'), 16, ink); line(c, [(-60, y + 190), (W + 60, y + 190)], 13, ink, .4); line(c, [(-60, y + 420), (W + 60, y + 420)], 40, q('FFF1D6'))
def motor27(c, t, run=1.0, lit=.9, stop=0.0, ph=None):
    """Under the corn: the screw, a motor and a switch box. stop: 0 to 1, how far the red lamp has gone out; ph: how far the screw has turned."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.set_source_rgb(*q('2E3854')); c.paint(); [line(c, [(-20, 60 + 130 * i), (W + 20, 60 + 130 * i)], 6, ink, .35) for i in range(16)]; [line(c, [(xx + 90 * (i % 2), 60 + 130 * i), (xx + 90 * (i % 2), 190 + 130 * i)], 6, ink, .35) for i in range(16) for xx in range(-60, W + 100, 180)]; sh = run * 5
    path(c, ('M', 300, -40), ('L', 780, -40), ('L', 700, 470), ('L', 380, 470), 'Z'); c.save(); c.clip_preserve(); c.new_path(); c.rectangle(0, -60, W, 700); cornfill27(c, lit, 40); c.restore(); path(c, ('M', 300, -40), ('L', 780, -40), ('L', 700, 470), ('L', 380, 470), 'Z'); c.set_source_rgb(*ink); c.set_line_width(22); c.stroke(); [line(c, [(a, -40), (b, 470)], 30, q('A9B7CC')) for a, b in ((288, 368), (792, 712))]; rrect_(c, 340, 440, 400, 54, 10, q('C8D2E2'), 16, ink)
    c.save(); c.translate(sh * math.sin(t * 70), sh * .6 * math.cos(t * 61)); screw27(c, 540, 760, 1240, 190, t * .8 if ph is None else ph, lit); c.restore()
    x, y = 540, 1085; c.save(); c.translate(x + sh * .5 * math.sin(t * 64), y); rrect_(c, -330, -110, 660, 230, 26, q('C9A227'), 18, ink); [(c.save(), c.rectangle(-318, -98, 636, 40), c.clip(), [poly(c, [(xx, -98), (xx + 36, -98), (xx + 8, -58), (xx - 28, -58)]) or fillc(c, ink) for xx in range(-340, 360, 72)], c.restore())]; text(c, 'RUNNING' if stop < .5 else 'NO POWER', 74, 62, 98 if stop < .5 else 86, ink); k = 1 - stop; b = .72 + .28 * math.sin(t * 9)
    glow(c, -232, 26, 260, rgb('FF3B2E'), .95 * b * k); c.new_path(); c.arc(-232, 26, 56, 0, 2 * math.pi); fill_stroke(c, mix(q('5A2230'), rgb('FF5140'), k * b), 15, ink); oval(c, -250, 4, 17, 11, -.6); fillc(c, (1, 1, 1), .7 * k + .12); c.restore()
# ---------------- a look into the corn ----------------
def dig27(c, t, arms=1.0, air=0.0, tight=0.0, wig=0.0, lit=.62, y=620, r=150, **face):
    """The corn cut open in front of him: his arms, his chest, and the room around them. arms: 0 hang down, 1 crossed in front of the chest. air: how bright the room is; it breathes. tight: 0 to 1, how close the corn has come. wig: -1 to 1, he wiggles."""
    inwall27(c, lit * .86); x = 540 + 18 * wig; top = y + r * 1.55; ink = mink(lit); q = lambda v_: mt(v_, lit); br = math.sin(t * 2.6) * air * (1 - .6 * tight)
    def ground(): path(c, ('M', -40, top - 16), ('C', 200, top - 34, 330, top + 4, 400, top + 6), ('L', 680, top + 6), ('C', 780, top + 2, 900, top - 30, W + 40, top - 14), ('L', W + 40, H + 40), ('L', -40, H + 40), 'Z')
    ground(); c.save(); c.clip_preserve(); c.new_path(); c.rectangle(0, 0, W, H); cornfill27(c, lit, 38, 0, 0, (top, 1900, .60)); c.restore(); c.new_path(); w0 = r * lerp(1.62, 1.18, tight) * (1 + .035 * br) + r * .34; bot = y + r * lerp(4.75, 4.45, tight)
    def room(): path(c, ('M', x - w0 * .72, top - 6), ('C', x - w0 * 1.06, y + r * 1.9, x - w0 * 1.20, y + r * 2.5, x - w0 * 1.16, y + r * 3.2), ('C', x - w0 * 1.10, y + r * 4.1, x - w0 * .8, bot, x, bot), ('C', x + w0 * .8, bot, x + w0 * 1.10, y + r * 4.1, x + w0 * 1.16, y + r * 3.2), ('C', x + w0 * 1.20, y + r * 2.5, x + w0 * 1.06, y + r * 1.9, x + w0 * .72, top - 6), 'Z')
    room(); c.save(); c.clip_preserve(); c.set_source_rgb(*q('5A2E12')); c.paint(); c.save(); c.rectangle(0, 0, W, H); cornfill27(c, lit * .40, 30, 5, 9); c.restore(); wash(c, rgb('8FE0FF'), .78 * air); soft(c, x, y + r * 2.8, w0 * 1.3, r * 2.2, rgb('E8FBFF'), .55 * air); c.restore(); c.set_source_rgb(*mix(q('3E1C0C'), rgb('E8FBFF'), .85 * air)); c.set_line_width(15); c.stroke(); lw = r * .115; tb = q('2BB3A3'); b_ = .035 * br
    [rrect_(c, x + k * r * 1.04 - r * .26, y + r * 1.25, r * .52, r * 2.0, r * .2, q('F6B92E'), lw, ink) for k in (-1, 1)]; bow(c, x - r * 1.16, y + r * 1.50, r * .50, t, .3, max(lit, .8))
    path(c, ('M', x - r * .92, y + r * 1.25), ('C', x - r * (1.10 + b_), y + r * 2.0, x - r * (1.05 + b_), y + r * 3.2, x - r * .92, y + r * 4.9), ('L', x + r * .92, y + r * 4.9), ('C', x + r * (1.05 + b_), y + r * 3.2, x + r * (1.10 + b_), y + r * 2.0, x + r * .92, y + r * 1.25), 'Z'); fill_stroke(c, tb, lw, ink); line(c, [(x, y + r * 1.4), (x, y + r * 4.8)], r * .07, ink, .5); [line(c, [(x + k * r * .55, y + r * 1.20), (x + k * r * .60, y + r * 4.8)], r * .30, ink) or line(c, [(x + k * r * .55, y + r * 1.20), (x + k * r * .60, y + r * 4.8)], r * .17, q('F6B92E')) for k in (-1, 1)]
    for k in (1, -1):      # arms: the lower one first
        sx, sy = x + k * r * .98, y + r * 1.62; h1 = (x + k * r * 1.22, y + r * 3.75); h2 = (x - k * r * .66, y + r * (2.45 if k > 0 else 2.80)); hx, hy = lerp(h1[0], h2[0], arms), lerp(h1[1], h2[1], arms); e1, e2 = (x + k * r * 1.40, y + r * 2.6), (x + k * r * 1.36, y + r * 3.10); ex, ey = lerp(e1[0], e2[0], arms), lerp(e1[1], e2[1], arms); P = [(sx, sy), (ex, ey), (hx, hy)]; line(c, P, r * .62, ink); line(c, P, r * .42, tb); c.new_path(); c.arc(hx, hy, r * .27, 0, 2 * math.pi); fill_stroke(c, q('FF6438'), lw * .9, ink)
    # the corn below holds his legs
    c.save(); path(c, ('M', -40, bot - r * .10), ('C', 300, bot - r * .02, 380, bot - r * .30, x, bot - r * .26), ('C', 700, bot - r * .30, 780, bot - r * .02, W + 40, bot - r * .10), ('L', W + 40, H + 40), ('L', -40, H + 40), 'Z'); c.clip(); c.rectangle(0, 0, W, H); cornfill27(c, lit, 38, 0, 0, (top, 1900, .60)); c.restore()
    R = random.Random(12)
    for i in range(150):      # loose kernels at the edge of the room: they are what moves in
        a = math.pi * (.02 + .96 * (i / 149)); X = x + w0 * 1.19 * math.cos(a) * (1.02 + R.uniform(-.03, .10) - tight * R.uniform(0, .05)); f = math.sin(a) ** .55; Y = lerp(y + r * 1.85, bot - r * .12, f) + R.uniform(-8, 8); kern27(c, X, Y, r * .25, R.uniform(0, 6.3) + tight * R.uniform(-1.4, 1.4), R.choice(CORN), lit)
    head(c, x, y, r, halo=False, **face); rrect_(c, x - r * .72, y + r * .98, r * 1.44, r * .46, r * .22, q('23857C'), lw, ink); collar27(c, x, top + 6, r * 1.70, r * .30, lit, 9)
def push27(c, x, y, k, a, s=1.0, col='FFF6E9'):
    """A thick arrow that pushes to the left or to the right (k)."""
    P = [(x - k * 92 * s, y - 24 * s), (x + k * 4 * s, y - 24 * s), (x + k * 4 * s, y - 62 * s), (x + k * 84 * s, y), (x + k * 4 * s, y + 62 * s), (x + k * 4 * s, y + 24 * s), (x - k * 92 * s, y + 24 * s)]; c.save(); c.push_group(); poly(c, P); fill_stroke(c, rgb(col), 15 * s); c.pop_group_to_source(); c.paint_with_alpha(clamp(a)); c.restore()
# ---------------- how they get him out ----------------
def tube27(c, x, y, a, b, k, lit=1.0, front=True, h=250, n=5):
    """Yellow walls pushed into the corn around him. front: the half in front of him, else the half behind. k: 0 to n, how many stand."""
    ink = mink(lit); q = lambda v: mt(v, lit); ang = [math.pi * (i + .5) / n for i in range(n)] if front else [-math.pi * (i + .5) / n for i in range(n)]
    for i, an in sorted(enumerate(ang), key=lambda p_: math.sin(p_[1])):
        z = clamp(k - i); 
        if z <= .01: continue
        d = math.pi / n / 2 * .97; P0, P1 = (x + a * math.cos(an - d), y + b * math.sin(an - d)), (x + a * math.cos(an + d), y + b * math.sin(an + d)); up = h * (1 - .36 * ease(z)) + 420 * (1 - out_cubic(z)); lo = h * .22
        poly(c, [(P0[0], P0[1] - up), (P1[0], P1[1] - up), (P1[0], P1[1] + lo), (P0[0], P0[1] + lo)]); fill_stroke(c, mix(q('F7C92E'), q('B97F18'), .5 - .5 * abs(math.cos(an)) if front else .55), 13, ink); m = lambda u, v: (lerp(P0[0], P1[0], u), lerp(P0[1], P1[1], u) - up + v); line(c, [m(.30, 34), m(.30, 58), m(.70, 58), m(.70, 34)], 17, ink); line(c, [m(.30, 34), m(.30, 58), m(.70, 58), m(.70, 34)], 7, q('EEF3F8'))
# ---------------- the fire house ----------------
def station27(c, t, him=None, tap=0.0, lit=.62):
    """A small brick fire house at five in the morning. Behind the window it is warm; on the sill sits somebody who knocks. him(c): inside."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.set_source_rgb(*q('8E3E3C')); c.paint(); R = random.Random(2)
    for i in range(30):
        yy = -10 + 66 * i
        for j in range(-1, 9): xx = j * 142 + (71 if i % 2 else 0); rr(c, xx + 5, yy + 5, 132, 56, 6); fillc(c, q(('A44A44', '9A4340', 'B0544A')[R.randrange(3)])); 
    x0, y0, w, h = 170, 520, 740, 640; rrect_(c, 190, 306, 700, 130, 16, q('F4EEE2'), 18, ink); text(c, 'VOLUNTEER FIRE DEPT.', 540, 391, 63, q('B8272F')); glow(c, 540, 840, 760, rgb('FFB04A'), .50); rrect_(c, x0 - 34, y0 - 34, w + 68, h + 68, 16, q('F6F1EA'), 20, ink); c.save(); c.rectangle(x0, y0, w, h); c.clip(); lgrad(c, 0, y0, 0, y0 + h, ((0, 'FFD27A', 1), (1, 'E88A3E', 1))); c.paint(); rrect_(c, 206, 548, 190, 132, 8, rgb('FFF6E9'), 12, INK); text(c, 'BINGO', 301, 604, 48, rgb('B8272F')); text(c, 'FRIDAY', 301, 660, 48, INK); (him(c) if him else None); poly(c, [(x0, y0 + 60), (x0 + 60, y0), (x0 + 260, y0), (x0, y0 + 260)]); fillc(c, (1, 1, 1), .16); poly(c, [(x0 + 400, y0 + h), (x0 + 480, y0 + h), (x0 + w, y0 + 330), (x0 + w, y0 + 250)]); fillc(c, (1, 1, 1), .13); c.restore(); c.rectangle(x0, y0, w, h); c.set_source_rgb(*ink); c.set_line_width(18); c.stroke(); line(c, [(540, y0), (540, y0 + h)], 34, ink); line(c, [(540, y0), (540, y0 + h)], 17, q('F6F1EA')); rrect_(c, x0 - 64, y0 + h + 20, w + 128, 52, 10, q('F6F1EA'), 18, ink); path(c, ('M', x0 - 60, y0 + h + 24), ('C', x0 + 60, y0 + h - 22, x0 + 180, y0 + h + 10, x0 + 300, y0 + h - 6), ('C', x0 + 470, y0 + h - 24, x0 + 640, y0 + h + 10, x0 + w + 58, y0 + h + 24), 'Z'); fillc(c, q('FFFFFF'))
def wing27(c, k, lit=1.0):
    """A wing that sweeps up over the picture until all is black. k: 0 to 1."""
    if k <= .01: return
    ink = mink(lit); y = lerp(2300, -900, ease(k)); c.save(); c.translate(0, y); path(c, ('M', -300, 5000), ('L', -300, 300)); 
    for i in range(7): x_ = -300 + 250 * i; c.curve_to(x_ + 40, 60 - 40 * math.sin(i * 1.4), x_ + 190, -10 - 60 * math.sin(i * .9), x_ + 235, 180)
    c.line_to(1500, 5000); c.close_path(); fill_stroke(c, rgb(FEA), 26, INK); [line(c, [(-300 + 250 * i + 120, 150), (-300 + 250 * i + 60 + 30 * i, 2600)], 16, rgb(FEAL), .5) for i in range(7)]; c.restore()
def heart27(c, x, y, s, n, lit=.8, size=.34, col='FFF3C4'):
    """A heart laid out of kernels on the corn. n: how many of 22 lie already."""
    P = [(16 * math.sin(a) ** 3, -(13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))) for a in [2 * math.pi * i / 400 for i in range(401)]]; D = [0]
    for p, q in zip(P, P[1:]): D.append(D[-1] + math.dist(p, q))
    for i in range(22):
        if i < n: j = min(range(401), key=lambda j_: abs(D[j_] - D[-1] * i / 22)); px, py = P[j]; soft(c, x + px * s / 16 + 4, y + py * s / 16 * .86 + 10, s * size * .6, s * size * .5, rgb('4A2010'), .5); kern27(c, x + px * s / 16, y + py * s / 16 * .86, s * size, math.atan2(py + 2, px) - 1.57, col, lit)
def over27(c, t, sun=0.0, hands=None, who=None, lit=1.0):
    """From the roof of the bin over the fields at sunrise. sun: 0 to 1, how far it is up; who(c): somebody behind the ladder, on his way up; hands(c): what he has in front of it."""
    P = T27['dawn']; S = P['sky']; lgrad(c, 0, 0, 0, 960, ((0, mix(rgb('2A3C86'), rgb(S[0]), sun), 1), (.45, mix(rgb('7A6CB4'), rgb(S[1]), sun), 1), (.80, mix(rgb('F0A08A'), rgb(S[2]), sun), 1), (1, mix(rgb('FFB46E'), rgb(S[3]), sun), 1))); c.paint(); sy = lerp(1050, 690, ease(sun)); rays(c, 540, sy, t, .22 * sun, 20, rgb('FFF1C2'), 1700); sun_(c, 540, sy, 118, t, .6 + .4 * sun)
    [(oval(c, x_ + 7 * t, y_, a, b), fillc(c, col, .8)) for x_, y_, a, b, col in ((210, 500, 250, 22, 'FFF3DC'), (850, 420, 280, 24, 'FFFFFF'), (900, 640, 220, 15, 'FFE0B0'), (120, 720, 200, 14, 'FFE6C0'))]; hz = 930; c.rectangle(-200, hz, W + 400, 1200); lgrad(c, 0, hz, 0, 1700, ((0, mix(rgb('C9B8DA'), rgb('FFF1DA'), sun), 1), (1, mix(rgb('8C92CC'), rgb('C6D8F6'), sun), 1))); c.fill()
    [poly(c, P_) or fillc(c, col, .55) for P_, col in (([(-200, 960), (330, 950), (120, 1130), (-200, 1160)], 'E9C98C'), ([(620, 948), (1300, 955), (1300, 1080), (760, 1060)], 'E6CC98'), ([(-200, 1250), (90, 1200), (-40, 1500), (-200, 1560)], 'E0C08A'))]; [line(c, [(-200, y_), (1300, y_ + d)], 4, rgb('8A7A9A'), .35) for y_, d in ((950, 0), (1000, 8), (1090, -10))]; poly(c, [(520, hz), (548, hz), (800, 1920), (280, 1920)]); fillc(c, 'E4DDEC', .9); [line(c, [(lerp(528, 540, k_), hz + 4), (lerp(400, 680, k_), 1920)], 7, rgb('9A94B4'), .6) for k_ in (0, 1)]; [(oval(c, x_, 926, 26, 13), fillc(c, '6E78A8')) for x_ in (60, 92, 300, 706, 738, 960, 1010)]; barn27(c, 236, 1100, 120, lit, 0); house27(c, 860, 1130, 130, lit, .4)
    from assets_fire import truck19; truck19(c, 640, 1262, 250, t, lit)
    if who: who(c)
    ink = mink(lit)
    for x_ in (330, 750): path(c, ('M', x_, 2000), ('L', x_, 1150), ('C', x_, 1040, x_ + (60 if x_ < 540 else -60), 1040, x_ + (60 if x_ < 540 else -60), 1130)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*ink); c.set_line_width(62); c.stroke_preserve(); c.set_source_rgb(*mt('DDE6F2', lit)); c.set_line_width(36); c.stroke(); line(c, [(x_ - 8, 1160), (x_ - 8, 2000)], 8, (1, 1, 1), .8)
    [(line(c, [(330, yy), (750, yy)], 50, ink), line(c, [(330, yy), (750, yy)], 27, mt('C6D2E4', lit))) for yy in (1480, 1700, 1900)]
    if hands: hands(c)
