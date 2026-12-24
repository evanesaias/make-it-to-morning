"""Set pieces for a kayak that a shark goes round (night 12): a view that turns (everything has a compass direction, so the fin, the lighthouse, the sun and the stars pass by together),
a sea that can sink into a bowl, a lighthouse island, a kayak from the side, from the front, from the cockpit, from behind and from above, a paddle whose blades are quiz cards, tally marks, a lap board,
a shark (fin, whole, from above, with a bib, out of breath), a mako in a hurry, a radar sign on a buoy, a pig with a snorkel, a whirlpool from any height."""
from assets import *
from assets_ice import lgrad, soft, bubble_, bubbles, splash, ripples, fish, drops
from assets_sea import nt, bustv, pill, cross_, tick_, shake, vest_big, CREAM, CORAL, VEST

SUNSET, SUNRISE, LIGHT, SHARK = 267, 93, 300, 314      # compass directions. The shark is always just to the right of the lighthouse: that is the clue
FOAM = rgb('F2FFFB')
DAY = {      # sky from the top down, sea from the horizon down, light on the clouds
 'dusk':  dict(sky=('0E3550', '2F6A80', 'E58A5C', 'FFC871'), sea=('F2A565', '3C8490', '12495C', '062233'), cloud='FFB27A', star=.25, lit=.95),
 'night': dict(sky=('020A15', '06212F', '0F4757', '2E7F88'), sea=('2C7682', '0E4252', '062632', '02101A'), cloud='3F8B96', star=1.0, lit=.86),
 'late':  dict(sky=('020711', '071A30', '143A5C', '2F6584'), sea=('2A6078', '0E3850', '062236', '020D18'), cloud='3D6E8E', star=1.0, lit=.84),
 'blue':  dict(sky=('0B2244', '23568A', '6FA6BE', 'F6D9A6'), sea=('7FB6BE', '2A7C92', '104E68', '07283C'), cloud='E9C6A6', star=.35, lit=.92),
 'dawn':  dict(sky=('2A6FAE', '6DB4C8', 'FFB878', 'FFDD94'), sea=('FFD796', '5CC0BE', '1C8E9C', '0A4C64'), cloud='FFE9C4', star=0.0, lit=1.0),
}
def day(a, b=None, k=0.0):
    """One of the lights above, or a blend of two."""
    P = DAY[a]
    if not b or k <= 0: return dict(sky=[rgb(q) for q in P['sky']], sea=[rgb(q) for q in P['sea']], cloud=rgb(P['cloud']), star=P['star'], lit=P['lit'])
    Q = DAY[b]; m = lambda x, y: mix(rgb(x), rgb(y), k); return dict(sky=[m(x, y) for x, y in zip(P['sky'], Q['sky'])], sea=[m(x, y) for x, y in zip(P['sea'], Q['sea'])], cloud=m(P['cloud'], Q['cloud']), star=lerp(P['star'], Q['star'], k), lit=lerp(P['lit'], Q['lit'], k))

# ---------- a view that turns ----------
def wrap(d): return (d + 180) % 360 - 180
class View:
    """Looking in compass direction az, fov degrees across the frame. He turns to the left, so everything out there moves to the right."""
    def __init__(s, az, fov=60.0, hz=860, curve=0.0, tod=None, rate=0.0): s.az, s.k, s.hz, s.curve, s.P, s.rate = az, W / fov, hz, curve, tod or day('dusk'), rate
    def x(s, az): return CX + wrap(az - s.az) * s.k
    def y(s, x): return s.hz - s.curve * ((x - CX) / 540) ** 2      # inside a bowl the rim bends up at both ends
    def sees(s, az, m=300): return -m < s.x(az) < W + m
def turning(az0, sec, u): return az0 - 360.0 * u / sec      # one lap takes sec seconds

def _stars():
    R = random.Random(31); return [(R.uniform(0, 360), R.random() ** .8, R.uniform(1.1, 3.1), R.uniform(.25, 1), R.uniform(1, 4)) for _ in range(900)]
def _clouds():
    R = random.Random(12); return [(i * 360 / 17 + R.uniform(-8, 8), R.uniform(.10, .62), R.uniform(120, 330), R.uniform(12, 26), R.randrange(99)) for i in range(17)]
def _crests():
    R = random.Random(5); return [(R.uniform(0, 360), R.random() ** 1.25, R.uniform(.5, 1.2), R.uniform(.35, 1), R.uniform(0, 6.28)) for _ in range(430)]
STARS, CLOUDS, CRESTS = _stars(), _clouds(), _crests()

def sky_(c, V, t, clouds=1.0, sun=None, stars=1.0):
    """sun: (compass direction, height of its middle over the horizon in px, radius)."""
    P = V.P; n = len(P['sky']); top = V.hz - V.curve; lgrad(c, 0, min(0, top - 900), 0, V.hz + 20, [(i / (n - 1), q) for i, q in enumerate(P['sky'])]); c.rectangle(-500, -500, W + 1000, V.hz + 640); c.fill(); st = P['star'] * stars; px = abs(V.rate) * V.k
    if st > .02:
        for az, h, r, a, w in STARS:
            x = V.x(az)
            if -90 < x < W + 90: y = -120 + (V.hz + 60) * h; b = a * st * (.75 + .25 * math.sin(t * w + az)) * (1 - .6 * h); (c.new_path(), c.arc(x, y, r, 0, 2 * math.pi), fillc(c, (1, 1, 1), b)) if px < 260 else line(c, [(x, y), (x - px * .035, y)], r * 1.6, (1, 1, 1), b)
    if sun:
        az, h, r = sun; x = V.x(az); y = V.y(x) - h
        if -900 < x < W + 900:
            glow(c, x, y, 900, rgb('FF9A46'), .50); glow(c, x, y, 420, rgb('FFD27A'), .80)
            if P['star'] < .02:
                for i in range(14): a = i * math.pi / 7 + t * .25; q = r * (2.05 if i % 2 else 1.72); poly(c, [(x + math.cos(a - .11) * r * 1.22, y + math.sin(a - .11) * r * 1.22), (x + math.cos(a) * q, y + math.sin(a) * q), (x + math.cos(a + .11) * r * 1.22, y + math.sin(a + .11) * r * 1.22)]); fillc(c, 'FFF3C6', .95)
            c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); fillc(c, 'FFF6D8')
    if clouds > .02:
        for az, h, w, hh, sd in CLOUDS:
            x = V.x(az)
            if -w * 1.6 < x < W + w * 1.6:
                R = random.Random(sd); y = V.hz - 90 - (V.hz - 260) * h; m = max(.7, V.k / 18)
                for j in range(4): dx = R.uniform(-.6, .6) * w * m; soft(c, x + dx, y + R.uniform(-1, 1) * hh, w * R.uniform(.45, .9) * m, hh * R.uniform(.6, 1.1), P['cloud'], .38 * clouds)
                soft(c, x, y + hh * .9, w * .8 * m, hh * .5, mix(P['sky'][0], P['cloud'], .45), .24 * clouds)
def rimline(V, dy=0, step=36): return [(x, V.y(x) + dy) for x in range(-540, W + 541, step)]
def sea_(c, V, t, near=.12, crest=1.0, glint=None, foam=0.0, chop=1.0):
    """The water from the horizon down. Close to him it turns with him, far out it does not: near is what is left of the turning at his hands. glint: direction of the sun on it. foam: white water, as in a bowl."""
    P = V.P; hz = V.hz; w = (lambda x: chop * (4 * math.sin(x * .021 + t * 2.1) + 3 * math.sin(x * .047 - t * 2.9))); Q = [(x, V.y(x) + w(x)) for x in range(-540, W + 541, 18)]
    poly(c, Q + [(W + 560, H + 560), (-560, H + 560)]); top = hz - V.curve * .5; lgrad(c, 0, top, 0, H, [(0, P['sea'][0]), (.10 + .10 * min(1, V.curve / 160), P['sea'][1]), (.46, P['sea'][2]), (1, P['sea'][3])]); c.fill()
    if glint is not None and V.sees(glint, 500):
        gx = V.x(glint); R = random.Random(9)
        for i in range(46):
            v = R.random() ** 1.3; y = V.y(gx) + 10 + (H * .80 - hz) * v; L_ = (26 + 130 * v) * R.uniform(.5, 1.2); a = max(0, math.sin(t * R.uniform(1.4, 3.6) + R.uniform(0, 6.28))); x = gx + R.uniform(-1, 1) * (26 + 150 * v); line(c, [(x - L_ / 2, y), (x + L_ / 2, y)], 3 + 7 * v, rgb('FFE7AE'), .85 * a * (1 - .55 * v))
    for az, v, l, a, ph in CRESTS:
        f = lerp(1, near, v ** .5); x = CX + wrap(az - V.az * f) * V.k
        if not -420 < x < W + 420: continue
        y = V.y(x) * (1 - v) + (hz + 0) * v + 14 + (H - hz) * v; L_ = (24 + 250 * v) * l; b = 3 + 11 * v; s_ = 5 * math.sin(t * 1.6 + ph) * chop
        c.new_path(); c.move_to(x - L_ / 2, y + s_ + b * .5); c.curve_to(x - L_ * .2, y + s_ - b, x + L_ * .2, y + s_ - b, x + L_ / 2, y + s_ + b * .5); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(2 + 6.5 * v); c.set_source_rgba(*mix(P['sea'][0], FOAM, .35), (.13 + .22 * a) * crest); c.stroke()
    if foam > .02:      # long streaks that run along the wall
        R = random.Random(3)
        for i in range(120):
            v = R.random(); az = R.uniform(0, 360); f = lerp(1, near, v ** .5); x = CX + wrap(az - V.az * f) * V.k; L_ = R.uniform(140, 520) * (1 + abs(V.rate) / 90)
            if not -L_ - 60 < x < W + L_ + 60: continue
            y = V.y(x) + 16 + (H - hz) * v * .80; y2 = V.y(x + L_) + 16 + (H - hz) * v * .80 + 26 * foam; c.new_path(); c.move_to(x, y); c.curve_to(x + L_ * .3, y + 4, x + L_ * .7, y2 - 8, x + L_, y2); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(R.uniform(2, 9) * (.6 + v)); c.set_source_rgba(*FOAM, R.uniform(.10, .46) * foam); c.stroke()
        line(c, [(x, y + 5) for x, y in Q], 10, FOAM, .30 * foam); line(c, [(x, y + 12 + 5 * math.sin(x * .013 + t * 3)) for x, y in Q], 5, FOAM, .34 * foam)
        for i in range(260):
            az = i * 360 / 260 + R.uniform(-1.2, 1.2); r = R.uniform(2.5, 13) * R.random() ** .5; dy = R.uniform(-9, 24); x = V.x(az)
            if -30 < x < W + 30: puff(c, x, V.y(x) + dy + 5 * math.sin(t * 4 + i), r, FOAM, R.uniform(.12, .55) * foam)

# ---------- the island ----------
def isle(c, x, y, s, t=0, P=None, sink=0.0, beam=1.0, home=True, ph=0.0):
    """A small island with spruces, a lighthouse and one lit window. x, y: water line under the tower; s: height of the tower. sink: how much of it the sea hides. beam: its light goes round once in four seconds."""
    P = P or day('dusk'); lit = P['lit']; dk = lambda col, k: mix(P['sky'][1], rgb(col) if isinstance(col, str) else col, k); c.save(); c.rectangle(x - 6 * s, y - 6 * s, 12 * s, 6 * s + 1); c.clip(); y += sink * s; ink = mix(P['sky'][0], INK, .6); lw = max(1.5, s * .022)
    c.new_path(); c.move_to(x - s * 1.55, y + 8); c.curve_to(x - s * 1.25, y - s * .16, x - s * .8, y - s * .20, x - s * .45, y - s * .30); c.curve_to(x - s * .15, y - s * .36, x + s * .25, y - s * .34, x + s * .55, y - s * .22); c.curve_to(x + s * .9, y - s * .14, x + s * 1.1, y - s * .12, x + s * 1.32, y + 8); c.close_path(); fillc(c, dk('4A5560', .62)); R = random.Random(6)
    for i in range(26): xx = x + s * R.uniform(-1.25, -.28) if i % 4 else x + s * R.uniform(.50, .98); h = s * R.uniform(.26, .52) * (1 if xx < x else .8); base = y - s * (.24 - .13 * abs((xx - x) / s) ** 1.2) + s * .05; pine(c, xx, base, h, dk('12353A', .80 - .15 * R.random()), i)
    if home:
        bx, by, w, h = x + s * .22, y - s * .28, s * .34, s * .17; rr(c, bx, by - h, w, h, 1); fill_stroke(c, dk('E9DCC8', .6 + .3 * lit), lw, ink); poly(c, [(bx - s * .04, by - h), (bx + w * .5, by - h - s * .13), (bx + w + s * .04, by - h)]); fill_stroke(c, dk('A8453A', .75), lw, ink); glow(c, bx + w * .35, by - h * .5, s * .20, SUN, .8); c.rectangle(bx + w * .22, by - h * .74, w * .24, h * .46); fillc(c, 'FFD977')
    tx, ty = x, y - s * .30; q = lambda v: (tx + s * lerp(.115, .078, v), ty - s * .80 * v)      # the tower gets narrower
    for i in range(5): v0, v1 = i / 5, (i + 1) / 5; w0, y0 = q(v0)[0] - tx, q(v0)[1]; w1, y1 = q(v1)[0] - tx, q(v1)[1]; poly(c, [(tx - w0, y0), (tx + w0, y0), (tx + w1, y1), (tx - w1, y1)]); fillc(c, dk('F7F1E6' if i % 2 == 0 else 'D8413C', .55 + .42 * lit))
    poly(c, [(tx - s * .115, ty), (tx + s * .115, ty), (tx + s * .078, ty - s * .80), (tx - s * .078, ty - s * .80)]); c.set_source_rgb(*ink); c.set_line_width(lw * 1.3); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    rr(c, tx - s * .115, ty - s * .835, s * .23, s * .045, 2); fill_stroke(c, dk('2A3044', .9), lw, ink); ly = ty - s * .92; rr(c, tx - s * .062, ly - s * .065, s * .124, s * .13, 2); fill_stroke(c, rgb('FFE9A0'), lw, ink); poly(c, [(tx - s * .085, ly - s * .065), (tx, ly - s * .165), (tx + s * .085, ly - s * .065)]); fill_stroke(c, dk('D8413C', .85), lw, ink); c.restore()
    if beam > .02 and sink < .98:
        a = 2 * math.pi * (t / 4.0) + ph; ca, sa = math.cos(a), math.sin(a); glow(c, tx, ly, s * (.55 + .9 * max(0, sa) ** 6), rgb('FFF0B8'), beam * (.55 + .45 * max(0, sa) ** 6))
        for k in (-1, 1):      # two arms of light, short when they point at us
            L_ = s * 5.2 * abs(ca); wd = s * (.10 + .62 * abs(ca))
            if L_ > s * .3: lgrad(c, tx, 0, tx + k * L_ * (1 if ca > 0 else -1), 0, ((0, 'FFF3C4', .50 * beam * abs(ca)), (1, 'FFF3C4', 0))); dx = k * L_ * (1 if ca > 0 else -1); poly(c, [(tx, ly - s * .03), (tx + dx, ly - wd * .8), (tx + dx, ly + wd * .35), (tx, ly + s * .03)]); c.fill()
def far_isles(c, V):
    """Low land in other directions, so that the horizon is never the same twice."""
    for az, w, h, sd in ((24, 11, 34, 1), (150, 15, 46, 2), (196, 7, 26, 3), (228, 12, 40, 4)):
        if not V.sees(az, w * V.k): continue
        x = V.x(az); R = random.Random(sd); W2 = w * V.k / 2; m = V.k / 18; col = mix(V.P['sky'][-1], V.P['sky'][0], .62); c.new_path(); c.move_to(x - W2, V.y(x - W2) + 6)
        for i in range(13): u = i / 12; xx = x - W2 + 2 * W2 * u; c.line_to(xx, V.y(xx) - h * m * math.sin(math.pi * u) ** .6 * R.uniform(.7, 1.1))
        c.line_to(x + W2, V.y(x + W2) + 6); c.close_path(); fillc(c, col, .9)
def buoy(c, x, y, s, t=0, lit=1.0, col='3FAE6A'):
    """A bell buoy that leans in the swell."""
    c.save(); c.translate(x, y); c.rotate(.13 * math.sin(t * 1.9)); c.scale(s, s); lw = .035; ink = mix((.02, .03, .08), INK, lit); q = lambda v: nt(v, lit); poly(c, [(-.20, -.25), (-.09, -.86), (.09, -.86), (.20, -.25)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, q(col), lw, ink); [line(c, [(-.17 + .03 * i, -.42 - .20 * i), (.17 - .03 * i, -.42 - .20 * i)], lw * .7, ink) for i in range(2)]; rr(c, -.34, -.27, .68, .30, .08); fill_stroke(c, q(col), lw, ink); c.arc(0, -.93, .085, 0, 2 * math.pi); fill_stroke(c, rgb('FFE9A0'), lw, ink); glow(c, 0, -.93, .5, rgb('9BFFB4'), .6 * (.5 + .5 * math.sin(t * 3))); c.restore()

# ---------- the kayak ----------
PINK, PINK_D = rgb('F2578A'), rgb('B93468')
def _hull_side(c):
    c.new_path(); c.move_to(-.505, -.098); c.curve_to(-.42, -.058, -.30, -.056, -.12, -.066); c.line_to(.12, -.070); c.curve_to(.30, -.060, .43, -.066, .515, -.122); c.curve_to(.480, -.030, .40, .022, .24, .034); c.line_to(-.24, .034); c.curve_to(-.40, .022, -.470, -.022, -.505, -.098); c.close_path()
def kayak_side(c, x, yw, s, t=0, rot=0.0, lit=1.0, him=None, over=None, sub=.30, marks=0, name='ROUND TRIP', face=1, bob=1.0):
    """From the side, bow to the right. x, yw: middle of the water line; s: length. him(c): drawn in the cockpit, with the seat at 0, 0 and s = 1."""
    b = 5 * math.sin(t * 1.5) * bob; r = rot + .016 * math.sin(t * 1.15 + .6) * bob; ink = mix((.02, .03, .08), INK, lit); q = lambda v: nt(v, lit)
    def it(c):
        c.save(); c.translate(x, yw + b); c.rotate(r); c.scale(s * face, s); lw = .0125; c.set_line_join(cairo.LINE_JOIN_ROUND); oval(c, 0, -.070, .100, .017); fill_stroke(c, q('20304A'), lw, ink)
        if him: c.save(); c.rectangle(-.6, -1.6, 1.2, 1.532); c.clip(); him(c); c.restore()
        _hull_side(c); fill_stroke(c, q(CREAM), lw, ink); c.save(); _hull_side(c); c.clip(); c.new_path(); c.move_to(-.6, -.2); c.line_to(.6, -.2); c.line_to(.6, -.030); c.curve_to(.3, -.012, -.3, -.012, -.6, -.030); c.close_path(); fillc(c, q(PINK)); c.rectangle(-.6, -.020, 1.2, .012); fillc(c, q(SUN)); c.restore()
        c.new_path(); c.move_to(-.40, -.052); c.curve_to(-.30, -.050, .28, -.056, .42, -.066); c.set_source_rgba(1, 1, 1, .45 * lit); c.set_line_width(.012); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); _hull_side(c); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
        c.new_path(); c.arc(0, 0, 1, 0, 0); c.new_path(); c.save(); c.translate(0, -.068); c.scale(.104, .020); c.arc(0, 0, 1, .06, math.pi - .06); c.restore(); c.set_source_rgb(*ink); c.set_line_width(.026); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke_preserve(); c.set_source_rgb(*q('34507A')); c.set_line_width(.012); c.stroke()
        if name: c.save(); c.scale(face, 1); text(c, name, face * .255, -.030, .036, q(PAPER), track=.001); c.restore()
        if marks: tallies(c, marks, -.405, -.049, 13, .019, 3, q(INK), .0040, 2)
        c.restore()
    c.push_group(); it(c); g = c.pop_group(); c.save(); c.rectangle(-700, -700, W + 1400, yw + 700 + 6); c.clip(); c.set_source(g); c.paint(); c.restore()
    if sub > .01: c.save(); c.rectangle(-700, yw + 6, W + 1400, H); c.clip(); c.set_source(g); c.paint_with_alpha(sub); c.restore()
    line(c, [(x - s * .47 + i * s * .0588, yw + 6 + 3 * math.sin(i * 1.4 + t * 3)) for i in range(17)], max(3, s * .009), FOAM, .75)
    if over: c.save(); c.translate(x, yw + b); c.rotate(r); c.scale(s * face, s); over(c); c.restore()
def rider(c, t, lit=1.0, r=.062, hands=None, front=(True, True), lean=0.0, **face):
    """Him in the cockpit of kayak_side, at that scale. hands: from the head, in r."""
    c.save(); c.translate(0, -.075); c.rotate(lean); bustv(c, 0, -r * 2.75, r, t, hands=hands, lit=lit, front=front, **face); c.restore()
def paddle(c, x, y, L_, rot=0.0, lit=1.0, w=1.0, lab=None, col=SUN):
    """Double paddle, middle at x, y; L_: whole length. lab: letters on the blades."""
    ink = mix((.02, .03, .08), INK, lit); q = lambda v: nt(v, lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(L_, L_); c.set_line_join(cairo.LINE_JOIN_ROUND); line(c, [(-.36, 0), (.36, 0)], .034 * w, ink); line(c, [(-.36, 0), (.36, 0)], .018 * w, q('53618C'))
    for k in (-1, 1):
        c.save(); c.scale(k, 1); c.new_path(); c.move_to(.30, -.012); c.curve_to(.33, -.060 * w, .40, -.068 * w, .47, -.058 * w); c.curve_to(.505, -.045 * w, .505, .030 * w, .485, .048 * w); c.curve_to(.43, .062 * w, .34, .050 * w, .30, .012); c.close_path(); fill_stroke(c, q(col), .013 * w, ink); line(c, [(.31, 0), (.455, 0)], .010 * w, mix(q(col), ink, .35)); c.restore()
        if lab: text(c, lab[0 if k < 0 else 1], k * .415, .024, .072, ink)
    c.restore()

def tallies(c, n, x, y, cols, s, seed=1, col=INK, w=None, rows=99, dx=1.55, dy=1.75):
    """n strokes in bundles of five. x, y: top left; s: height of a stroke; cols: bundles in a row."""
    R = random.Random(seed); w = w or s * .15; k = 0
    while k < n:
        g = k // 5; j = k % 5; r_, q = divmod(g, cols)
        if r_ >= rows: break
        bx, by = x + q * s * dx, y + r_ * s * dy; a, b, e, f = [R.uniform(-.06, .06) * s for _ in range(4)]
        line(c, [(bx + j * s * .26 + a, by + b), (bx + j * s * .26 + e, by + s + f)] if j < 4 else [(bx - s * .16 + a, by + s * .80 + b), (bx + s * .98 + e, by + s * .16 + f)], w, col); k += 1
def _deck_front(c):
    c.new_path(); c.move_to(540 - 262, 1190); c.curve_to(540 - 300, 1420, 540 - 250, 1700, 540 - 120, 2000); c.line_to(540 + 120, 2000); c.curve_to(540 + 250, 1700, 540 + 300, 1420, 540 + 262, 1190); c.curve_to(540 + 150, 1150, 540 - 150, 1150, 540 - 262, 1190); c.close_path()
def kayak_front(c, t, him, lit=1.0, marks=0, seed=2, y=0, over=None):
    """He sits facing us and we sit on the bow. him(c): his body, drawn before the deck. The deck is where he keeps count."""
    ink = mix((.02, .03, .08), INK, lit); q = lambda v: nt(v, lit); c.save(); c.translate(540, 1300); c.rotate(.012 * math.sin(t * 1.3)); c.translate(-540, -1300 + y + 6 * math.sin(t * 1.5)); soft(c, 540, 1520, 430, 480, (0, .05, .08), .55)
    him(c); _deck_front(c); lgrad(c, 0, 1150, 0, 1920, ((0, mix(q(PINK), (1, 1, 1), .10)), (1, mix(q(PINK), ink, .30)))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(20); c.stroke(); c.save(); _deck_front(c); c.clip()
    c.new_path(); c.move_to(540 - 236, 1180); c.curve_to(540 - 262, 1420, 540 - 214, 1700, 540 - 96, 2000); c.set_source_rgba(1, 1, 1, .30 * lit); c.set_line_width(16); c.stroke(); tallies(c, marks, 336, 1262, 7, 40, seed, q(INK), 6.5) if marks else None; c.restore()
    c.save(); c.translate(540, 1184); c.scale(1, .16); c.arc(0, 0, 232, math.pi * .02, math.pi * .98); c.restore(); c.set_source_rgb(*ink); c.set_line_width(52); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke_preserve(); c.set_source_rgb(*q('34507A')); c.set_line_width(26); c.stroke()
    if over: over(c)
    c.restore()
def _bow(c): c.new_path(); c.move_to(540, 1118); c.curve_to(585, 1240, 700, 1500, 800, 2000); c.line_to(280, 2000); c.curve_to(380, 1500, 495, 1240, 540, 1118); c.close_path()
def bow(c, t, lit=1.0, marks=0, y=0, seed=2, x=0):
    """The front of the kayak from where he sits."""
    ink = mix((.02, .03, .08), INK, lit); q = lambda v: nt(v, lit); c.save(); c.translate(540 + x, 1700); c.rotate(.014 * math.sin(t * 1.3)); c.translate(-540, -1700 + y + 7 * math.sin(t * 1.5)); c.set_line_join(cairo.LINE_JOIN_ROUND); soft(c, 540, 1560, 420, 520, (0, .05, .08), .50); _bow(c); lgrad(c, 0, 1118, 0, 1920, ((0, mix(q(PINK), (1, 1, 1), .12)), (1, mix(q(PINK), ink, .22)))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(20); c.stroke()
    c.save(); _bow(c); c.clip(); line(c, [(540, 1130), (540, 2000)], 9, mix(q(PINK), ink, .4)); c.new_path(); c.move_to(528, 1150); c.curve_to(490, 1260, 400, 1500, 318, 2000); c.set_source_rgba(1, 1, 1, .32 * lit); c.set_line_width(14); c.stroke(); tallies(c, marks, 356, 1470, 6, 42, seed, q(INK), 7) if marks else None; c.restore()
    [line(c, [(540 - k * w, yy), (540 + k * w, yy + 60)], 11, ink) for yy, w in ((1345, 70),) for k in (-1, 1)]; [line(c, [(540 - k * w, yy), (540 + k * w, yy + 60)], 5, q(SUN)) for yy, w in ((1345, 70),) for k in (-1, 1)]; c.restore()
def back_in(c, x, y, r, t=0, lit=1.0, hands=None, tilt=0.0, marks=0, pad_=None):
    """Him from behind in the cockpit, the stern coming towards us. x, y: his head. pad_: rotation of the paddle in his hands."""
    from assets_sea import backv
    ink = mix((.02, .03, .08), INK, lit); q = lambda v: nt(v, lit); by = y + r * 3.5; soft(c, x, by + r * 2.6, r * 3.0, r * 3.2, (0, .05, .08), .5)
    if pad_ is not None: paddle(c, x, y + r * 2.2, r * 9.6, pad_, lit)
    c.save(); c.rectangle(-300, -300, W + 600, by + 300 + r * .1); c.clip(); backv(c, x, y, r, t, hands=hands or ((-1.95, 2.25), (1.95, 2.25)), bends=(-1, 1), lit=lit, tilt=tilt); c.restore()
    def dk(): c.new_path(); c.move_to(x - r * 1.95, by); c.curve_to(x - r * 2.3, by + r * 2.0, x - r * 1.9, by + r * 4.2, x - r * .8, by + r * 6.6); c.line_to(x + r * .8, by + r * 6.6); c.curve_to(x + r * 1.9, by + r * 4.2, x + r * 2.3, by + r * 2.0, x + r * 1.95, by); c.curve_to(x + r * 1.1, by - r * .30, x - r * 1.1, by - r * .30, x - r * 1.95, by); c.close_path()
    dk(); fill_stroke(c, q(PINK), r * .14, ink); c.save(); dk(); c.clip(); tallies(c, marks, x - r * 1.45, by + r * .85, 6, r * .32, 5, q(INK), r * .05) if marks else None; c.restore(); c.save(); c.translate(x, by); c.scale(1, .17); c.arc(0, 0, r * 1.74, 0, math.pi); c.restore(); c.set_source_rgb(*ink); c.set_line_width(r * .40); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke_preserve(); c.set_source_rgb(*q('34507A')); c.set_line_width(r * .20); c.stroke()
def kayak_top(c, x, y, s, rot=0.0, lit=1.0, t=0.0, marks=0, him=True, stroke_=0.0):
    """From straight above, bow to the right. s: length."""
    ink = mix((.02, .03, .08), INK, lit); q = lambda v: nt(v, lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lw = .014; c.set_line_join(cairo.LINE_JOIN_ROUND)
    def hl(): c.new_path(); c.move_to(-.50, 0); c.curve_to(-.36, -.055, -.18, -.080, 0, -.080); c.curve_to(.18, -.080, .36, -.052, .51, 0); c.curve_to(.36, .052, .18, .080, 0, .080); c.curve_to(-.18, .080, -.36, .055, -.50, 0); c.close_path()
    hl(); fill_stroke(c, q(PINK), lw, ink); line(c, [(-.46, 0), (.47, 0)], .008, mix(q(PINK), ink, .4)); [tallies(c, marks // 2, x0, -.024, 5, .030, 4 + i, q(INK), .0055, 2, 1.5, 1.4) for i, x0 in enumerate((.14, -.36))] if marks else None; oval(c, 0, 0, .110, .064); fill_stroke(c, q('20304A'), lw, ink)
    if him:
        a = .55 * math.sin(stroke_); c.save(); c.rotate(math.pi / 2 + a); paddle(c, 0, -.085, .62, 0, lit, 1.25); c.restore()
        for k in (-1, 1): hx, hy = .085 * math.cos(a) - k * .105 * math.sin(a), .085 * math.sin(a) + k * .105 * math.cos(a); line(c, [(0, k * .048), (hx, hy)], .046, ink); line(c, [(0, k * .048), (hx, hy)], .030, q(TEAL)); c.arc(hx, hy, .021, 0, 2 * math.pi); fill_stroke(c, q(EMBER), .009, ink)
        oval(c, -.005, 0, .044, .070); fill_stroke(c, q(VEST), .011, ink); c.new_path(); c.move_to(.012, -.034); c.curve_to(.062, -.038, .086, -.024, .086, 0); c.curve_to(.086, .024, .062, .038, .012, .034); c.close_path(); fill_stroke(c, q(mix(EMBER, INK, .14)), .009, ink); c.arc(0, 0, .042, 0, 2 * math.pi); fill_stroke(c, q(EMBER), .010, ink); c.arc(0, 0, .007, 0, 2 * math.pi); fillc(c, q('B8401F'))
    c.restore()

# ---------- the shark ----------
SK, SK_D, SK_L = '6E879C', '465C72', 'EAF2F4'
def fin(c, x, y, s, t=0, lit=1.0, face=1, wake=1.0, lean=0.0, tail=True, a=1.0, col=SK):
    """A dorsal fin cutting the water, moving to the right. x, y: water line; s: height."""
    ink = mix((.02, .03, .08), INK, lit); q = lambda v: nt(v, lit); c.save(); c.translate(x, y); c.scale(face * s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); lw = .060
    if a < 1: c.push_group()
    if wake > .02:
        for i in range(3): L_ = 1.5 + .9 * i; yy = .05 + .055 * i; c.new_path(); c.move_to(-.25 - .15 * i, yy); c.curve_to(-.8 - .3 * i, yy + .02 + .05 * math.sin(t * 5 + i), -1.2 - .5 * i, yy + .07, -.4 - L_, yy + .10 + .04 * math.sin(t * 4 + i * 2)); c.set_source_rgba(*FOAM, wake * (.75 - .2 * i)); c.set_line_width(.055 - .010 * i); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    if tail: c.save(); c.translate(-1.55 + .04 * math.sin(t * 5), .02); c.scale(.42, .42); c.rotate(-.10 + .07 * math.sin(t * 5)); c.new_path(); c.move_to(-.30, .05); c.curve_to(-.26, -.45, -.42, -.8, -.62, -1.0); c.curve_to(-.20, -.92, .20, -.45, .28, .05); c.close_path(); fill_stroke(c, q(mix(rgb(col), rgb(SK_D), .4)), lw * 1.9, ink); c.restore()
    c.save(); c.rotate(lean); c.rectangle(-1.2, -1.5, 2.8, 1.5 + .05); c.clip(); c.new_path(); c.move_to(-.44, .12); c.curve_to(-.36, -.10, -.40, -.42, -.52, -.98); c.curve_to(-.50, -1.06, -.42, -1.05, -.34, -1.0); c.curve_to(.16, -.72, .46, -.34, .66, .12); c.close_path(); fill_stroke(c, q(col), lw, ink); c.new_path(); c.move_to(-.36, -.86); c.curve_to(.06, -.60, .32, -.30, .50, .06); c.set_source_rgba(1, 1, 1, .34 * lit); c.set_line_width(.055); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); [line(c, [(-.24 + .10 * i, -.30 - .10 * i), (-.22 + .10 * i, .02)], .026, q(SK_D), .7) for i in range(3)]; c.restore()
    if wake > .02: line(c, [(-.60 + .11 * i, .045 + .020 * math.sin(i * 1.7 + t * 7)) for i in range(13)], .070, FOAM, min(1, wake)); [(c.new_path(), c.arc(.70 + .10 * math.sin(t * 9 + i * 2), .02 - .10 * abs(math.sin(t * 6 + i)), .045, 0, 2 * math.pi), fillc(c, FOAM, .8 * min(1, wake))) for i in range(3)]
    if a < 1: g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
    c.restore()
def shark(c, x, y, s, t=0, face=1, lit=1.0, look=(0, 0), mouth=.25, worry=0.0, wag=1.0, speed=5.0, bib=False, sweat=0.0, brow=0.0, ear=0.0, blink=0.0, wide=0.0, tongue=0.0, grin=1.0, fork=False, col=SK, goggles=False):
    """The whole animal from the side, nose to the right. x, y: its middle; s: length. worry: how scared it looks; ear: a fin held up to listen."""
    ink = mix((.02, .03, .08), INK, lit); q = lambda v: nt(v, lit); w = math.sin(t * speed) * wag; c.save(); c.translate(x, y); c.scale(face * s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); lw = .0135; fs = lambda v, k=1.0: fill_stroke(c, q(v) if isinstance(v, str) else v, lw * k, ink)
    sx = 1 - .10 * abs(w); c.save(); c.translate(-.40, .005); c.scale(.55 + .45 * abs(math.cos(t * speed * .5 + .4)) if wag > .5 else 1, 1); c.new_path(); c.move_to(.04, -.030); c.curve_to(-.04, -.05, -.10, -.14, -.155, -.225); c.curve_to(-.165, -.12, -.130, -.05, -.098, .0); c.curve_to(-.11, .045, -.135, .09, -.140, .150); c.curve_to(-.08, .11, -.03, .06, .04, .030); c.close_path(); fs(mix(q(col), q(SK_D), .35)); c.restore()
    c.new_path(); c.move_to(-.06, -.105); c.curve_to(-.085, -.16, -.10, -.22, -.135, -.265); c.curve_to(-.03, -.245, .06, -.18, .095, -.112); c.close_path(); fs(col)
    def body(): c.new_path(); c.move_to(.500, -.012); c.curve_to(.44, -.085, .27, -.135, .08, -.128); c.curve_to(-.10, -.122, -.28, -.070, -.43, -.026); c.line_to(-.43, .024); c.curve_to(-.28, .070, -.12, .118, .06, .125); c.curve_to(.22, .130, .36, .100, .435, .058); c.curve_to(.48, .034, .505, .010, .500, -.012); c.close_path()
    body(); fs(col); c.save(); body(); c.clip(); c.new_path(); c.move_to(.52, .012); c.curve_to(.40, .010, .30, .030, .16, .030); c.curve_to(-.05, .030, -.25, .035, -.45, .010); c.line_to(-.45, .3); c.line_to(.55, .3); c.close_path(); fillc(c, q(SK_L)); c.new_path(); c.move_to(.36, -.095); c.curve_to(.15, -.128, -.10, -.105, -.30, -.055); c.set_source_rgba(1, 1, 1, .26 * lit); c.set_line_width(.016); c.stroke(); c.restore(); body(); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    for i in range(4): c.new_path(); c.move_to(.145 - .026 * i, -.048); c.curve_to(.130 - .026 * i, -.020, .132 - .026 * i, .018, .146 - .026 * i, .040); c.set_source_rgb(*ink); c.set_line_width(lw * .75); c.stroke()
    mx, my = .330, .036; m = mouth; dr = .035 * worry      # the mouth
    c.new_path(); c.move_to(mx + .115, my - .012); c.curve_to(mx + .06, my + .004 + dr * .2, mx - .02, my + .004, mx - .085, my - .022 + .050 * worry); c.curve_to(mx - .04, my + .030 + .130 * m, mx + .06, my + .024 + .115 * m, mx + .115, my - .012); c.close_path(); fs('5A1C2C', .9)
    c.save(); c.new_path(); c.move_to(mx + .115, my - .012); c.curve_to(mx + .06, my + .004 + dr * .2, mx - .02, my + .004, mx - .085, my - .022 + .050 * worry); c.curve_to(mx - .04, my + .030 + .130 * m, mx + .06, my + .024 + .115 * m, mx + .115, my - .012); c.close_path(); c.clip(); [(poly(c, [(mx - .085 + .026 * i, my - .024 + .010 * min(i, 3)), (mx - .058 + .026 * i, my - .024 + .010 * min(i, 3)), (mx - .071 + .026 * i, my + .022 + .012 * m)]), fillc(c, (1, 1, .97))) for i in range(8)] if grin > .3 else None; c.restore()
    if tongue > .05: c.new_path(); c.move_to(mx - .035, my + .030 + .06 * m); c.curve_to(mx - .070, my + .085 + .03 * tongue, mx - .095, my + .105 + .05 * tongue * (1 + .3 * math.sin(t * 11)), mx - .055, my + .135 + .03 * tongue); c.curve_to(mx - .010, my + .130, mx + .010, my + .08, mx + .015, my + .04 + .06 * m); c.close_path(); fs('F0788C', .8)
    ex, ey = .345, -.043; r = .030 * (1 + .35 * wide)
    if goggles: line(c, [(.24, -.085), (.30, -.052), (.42, -.045)], .020, ink); c.arc(ex, ey, .048, 0, 2 * math.pi); fill_stroke(c, q('FFE08A'), lw * 1.2, ink)
    if blink > .5: line(c, [(ex - r, ey), (ex + r, ey + .004)], lw, ink)
    else: c.new_path(); c.arc(ex, ey, r, 0, 2 * math.pi); fill_stroke(c, (1, 1, 1), lw * .75, ink); c.new_path(); c.arc(ex + .012 * look[0], ey + .012 * look[1], r * (.56 - .16 * wide), 0, 2 * math.pi); fillc(c, ink); c.new_path(); c.arc(ex + .012 * look[0] + .006, ey + .012 * look[1] - .007, r * .17, 0, 2 * math.pi); fillc(c, (1, 1, 1))
    b0, b1 = (ey - .052 + .020 * worry, ey - .034 - .034 * worry) if worry > .3 else (ey - .056, ey - .030 + .012 * brow); line(c, [(ex - .042, b0), (ex + .040, b1)], lw * 1.25, ink); c.new_path(); c.arc(.462, -.030, .006, 0, 2 * math.pi); fillc(c, ink)
    if ear > .05: c.new_path(); c.move_to(.075, .02); c.curve_to(.10, -.05, .16, -.13, .235, -.165); c.curve_to(.275, -.17, .285, -.13, .262, -.095); c.curve_to(.23, -.04, .19, .02, .150, .045); c.close_path(); fs(mix(q(col), q(SK_D), .35))
    elif fork:
        c.new_path(); c.move_to(.085, .055); c.curve_to(.10, .02, .15, -.02, .225, -.030); c.curve_to(.25, -.02, .245, .01, .215, .02); c.curve_to(.18, .035, .16, .07, .150, .085); c.close_path(); fs(mix(q(col), q(SK_D), .35)); line(c, [(.232, .05), (.232, -.13)], .020, ink); line(c, [(.232, .05), (.232, -.13)], .010, q('D9E2EC')); [line(c, [(.232 + d, -.13), (.232 + d, -.19)], .013, ink) or line(c, [(.232 + d, -.13), (.232 + d, -.19)], .006, q('D9E2EC')) for d in (-.018, 0, .018)]; line(c, [(.214, -.13), (.250, -.13)], .014, ink)
    else: c.new_path(); c.move_to(.13, .060); c.curve_to(.09, .13, .01, .20, -.085, .232); c.curve_to(-.065, .16, -.03, .10, .020, .062); c.close_path(); fs(mix(q(col), q(SK_D), .35))
    if bib:
        def bb(): c.new_path(); c.move_to(.235, .068); c.curve_to(.25, .11, .24, .20, .17, .235); c.curve_to(.10, .235, .05, .20, .055, .105); c.curve_to(.10, .135, .18, .115, .235, .068); c.close_path()
        bb(); fs('FFF6E9'); c.save(); bb(); c.clip(); [line(c, [(-.02 + .035 * i, .02), (-.02 + .035 * i, .28)], .011, rgb('E8475F'), .75) or line(c, [(0, .06 + .035 * i), (.3, .06 + .035 * i)], .011, rgb('E8475F'), .75) for i in range(8)]; c.restore(); bb(); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke(); c.new_path(); c.move_to(.045, .105); c.curve_to(.10, .135, .19, .115, .245, .062); c.set_source_rgb(*q('E8475F')); c.set_line_width(.016); c.stroke()
    for i in range(int(6 * sweat)): v = (t * 1.6 + i / 6) % 1; an = -2.5 + .33 * i; px, py = .34 + math.cos(an) * (.10 + .16 * v), -.09 + math.sin(an) * (.05 + .14 * v); c.save(); c.translate(px, py); c.rotate(an + math.pi / 2); c.new_path(); c.move_to(0, -.026); c.curve_to(.018, 0, .012, .018, 0, .018); c.curve_to(-.012, .018, -.018, 0, 0, -.026); c.close_path(); c.set_source_rgba(*rgb('9FE4FF'), 1 - v); c.fill_preserve(); c.set_source_rgba(*ink, 1 - v); c.set_line_width(.006); c.stroke(); c.restore()
    c.restore()
def shark_top(c, x, y, s, rot=0.0, t=0, lit=1.0, a=1.0, speed=6.0, dark=0.0, wake=0.0):
    """From above, nose to the right. dark: 1 is only a shadow under the water."""
    ink = mix((.02, .03, .08), INK, lit); q = lambda v: mix(nt(v, lit), (.01, .07, .12), dark); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lw = .022 * (1 - dark); B = lambda u: .055 * math.sin(t * speed - u * 3.2) * u ** 1.4; P = [(.50 - .95 * i / 12, B(i / 12)) for i in range(13)]; wd = (.012, .062, .098, .118, .122, .112, .096, .078, .060, .043, .030, .021, .016)
    if a < 1: c.push_group()
    if wake > .02: [line(c, [(.30 - .14 * j, k * (.13 + .055 * j) + .02 * math.sin(t * 8 + j)) for j in range(9)], .024, FOAM, .7 * wake) for k in (-1, 1)]
    for k in (-1, 1): c.new_path(); c.move_to(.20, k * .09); c.curve_to(.14, k * .22, .02, k * .31, -.09, k * .335); c.curve_to(-.05, k * .24, -.01, k * .15, .015, k * .09); c.close_path(); (fill_stroke(c, q(SK_D), lw, ink) if dark < .5 else fillc(c, q(SK_D)))
    tx, ty = P[-1]; c.save(); c.translate(tx, ty); c.rotate(-.9 * B(1) / .055 * .55 * math.cos(t * speed - 2.6)); [(poly(c, [(.03, 0), (-.11, k * .10), (-.05, 0)]), fill_stroke(c, q(SK_D), lw, ink) if dark < .5 else fillc(c, q(SK_D))) for k in (-1, 1)]; c.restore()
    poly(c, [(px, py - w) for (px, py), w in zip(P, wd)] + [(px, py + w) for (px, py), w in reversed(list(zip(P, wd)))]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, q(SK), lw, ink) if dark < .5 else fillc(c, q(SK)); line(c, [P[3], P[8]], .030, q(SK_D)) if dark < .8 else None
    if a < 1: g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
    c.restore()

# ---------- signs, numbers, jokes ----------
def lapboard(c, lap, sec, k=1.0, x=CX, y=470, s=1.0, hot=False):
    """The board they hold out to racing drivers: which lap, and how long the last one took."""
    if k <= .02: return
    with Cam(c, max(.02, k) * s, x, y): rr(c, x - 285, y - 140, 570, 280, 34); c.set_source_rgba(0, 0, 0, .35); c.save(); c.translate(0, 12); c.fill(); c.restore(); rr(c, x - 285, y - 140, 570, 280, 34); fill_stroke(c, rgb('10131F'), 18, INK); rr(c, x - 266, y - 121, 532, 242, 22); c.set_source_rgb(*SUN); c.set_line_width(9); c.stroke(); text(c, 'LAP', x - 236, y - 38, 62, rgb('AEB9DE'), align='l'); text(c, f'{lap:,}', x + 236, y - 34, 88, PAPER, align='r'); line(c, [(x - 236, y - 6), (x + 236, y - 6)], 5, SUN, .55); text(c, '1 LAP =', x - 236, y + 78, 50, rgb('AEB9DE'), align='l'); text(c, f'0:{int(round(sec)):02d}' if sec < 59.5 else '1:00', x + 236, y + 90, 108, EMBER if hot else SUN, align='r')
def lap_ring(c, x, y, r, u, n=3, t=0.0):
    """A countdown whose hand is a shark: one lap for every second."""
    k = max(1, n - int(u * n)); fr = (u * n) % 1; a = -math.pi / 2 + 2 * math.pi * fr; c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); fill_stroke(c, INK, 7, PAPER); c.new_path(); c.arc(x, y, r * .76, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, .22); c.set_line_width(7); c.set_dash([14, 13]); c.stroke(); c.set_dash([]); c.new_path(); c.arc(x, y, r * .76, -math.pi / 2, a); c.set_source_rgb(*SUN); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); shark_top(c, x + r * .76 * math.cos(a), y + r * .76 * math.sin(a), r * .62, a + math.pi / 2, t, 1.0, speed=14)
    with Cam(c, 1 + .18 * (1 - ease(fr * 2.5)), x, y): text(c, str(k), x, y + r * .29, r * .82, PAPER)
def radar(c, x, y, s, mph, t=0, lit=1.0, flash=0.0):
    """YOUR SPEED, on a buoy."""
    ink = mix((.02, .03, .08), INK, lit); q = lambda v: nt(v, lit); c.save(); c.translate(x, y); c.rotate(.045 * math.sin(t * 1.7)); c.scale(s, s); lw = .022; c.set_line_join(cairo.LINE_JOIN_ROUND); rr(c, -.045, -.52, .09, .42, .02); fill_stroke(c, q('8C97B8'), lw, ink); c.new_path(); c.move_to(-.40, -.12); c.curve_to(-.36, .10, .36, .10, .40, -.12); c.close_path(); fill_stroke(c, q(EMBER), lw, ink); rr(c, -.44, -.19, .88, .10, .05); fill_stroke(c, q(EMBER), lw, ink)
    rr(c, -.52, -1.52, 1.04, 1.02, .07); fill_stroke(c, q('F6F8FF'), lw * 1.3, ink); text(c, 'YOUR SPEED', 0, -1.335, .165, ink); rr(c, -.44, -1.26, .88, .52, .04); fill_stroke(c, rgb('0A0C12'), lw, ink); hot = mph > 46; col = rgb('FF4B3A') if hot else rgb('FFC23D'); glow(c, 0, -1.0, .75, col, .30 + .45 * flash); text(c, str(int(mph)), 0, -.845, .46, mix(col, (1, 1, 1), .5 * flash)); text(c, 'MPH', 0, -.575, .125, ink); c.restore()
def hotdog(c, x, y, s, rot=0.0, cap_=True, r=None):
    """What a kayak looks like to somebody who is hungry."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lw = .024; c.set_line_join(cairo.LINE_JOIN_ROUND); c.new_path(); c.move_to(-.50, -.04); c.curve_to(-.50, .16, -.30, .20, 0, .20); c.curve_to(.30, .20, .50, .16, .50, -.04); c.curve_to(.3, .02, -.3, .02, -.50, -.04); c.close_path(); fill_stroke(c, rgb('E9A85A'), lw); rr(c, -.56, -.135, 1.12, .15, .075); fill_stroke(c, rgb('C8443A'), lw); line(c, [(-.44 + .055 * i, -.062 + .036 * (-1) ** i) for i in range(17)], .030, SUN); c.new_path(); c.move_to(-.46, .0); c.curve_to(-.3, .055, .3, .055, .46, .0); c.set_source_rgba(1, 1, 1, .35); c.set_line_width(.022); c.stroke(); c.restore()
    if cap_: c.save(); c.translate(x, y - s * .08); c.rotate(rot); cap(c, s * .125, s * .020); c.restore()
def think(c, x, y, a, b, tail, k=1.0, col=PAPER):
    """A thought: soft cloud with small bubbles towards tail."""
    if k <= .02: return
    with Cam(c, max(.02, k), *tail):
        for i in range(3): u = .22 + .27 * i; c.new_path(); c.arc(lerp(tail[0], x, u * .72), lerp(tail[1], y + b * .4, u * .8), 11 + 11 * i, 0, 2 * math.pi); fill_stroke(c, col, 9)
        P = [(math.cos(i * math.pi / 6), math.sin(i * math.pi / 6)) for i in range(12)]; [(c.new_path(), c.arc(x + p * a * .78, y + q * b * .72, min(a, b) * .38, 0, 2 * math.pi), c.set_source_rgb(*INK), c.set_line_width(24), c.stroke()) for p, q in P]; oval(c, x, y, a * .92, b * .88); fillc(c, col); [(c.new_path(), c.arc(x + p * a * .78, y + q * b * .72, min(a, b) * .38, 0, 2 * math.pi), fillc(c, col)) for p, q in P]
def pig(c, x, y, r, t=0, mouth=0.0, lit=1.0, snorkel=True):
    """It should not be here either."""
    ink = INK; q = lambda v: nt(v, lit); c.save(); c.translate(x, y); c.rotate(.05 * math.sin(t * 5)); c.scale(r, r); lw = .085; c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in (-1, 1): c.new_path(); c.move_to(k * .30, -.80); c.curve_to(k * .55, -1.25, k * .98, -1.15, k * .92, -.92); c.curve_to(k * .98, -.70, k * .90, -.50, k * .78, -.42); c.close_path(); fill_stroke(c, q('F08FA8'), lw, ink)
    c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.save(); c.restore(); fill_stroke(c, q('FFB3C4'), lw, ink)
    if snorkel:
        line(c, [(.86, .50), (1.22, .30), (1.26, -1.25)], .22, ink); line(c, [(.86, .50), (1.22, .30), (1.26, -1.25)], .11, rgb('FFC23D')); line(c, [(1.26, -1.05), (1.26, -1.27)], .11, EMBER); rr(c, -.80, -.55, 1.60, .60, .24); fill_stroke(c, rgb('A8E6F2'), lw * 1.1, rgb('1B5E78')); line(c, [(-.98, -.30), (-.80, -.28)], .14, rgb('1B5E78')); line(c, [(.98, -.30), (.80, -.28)], .14, rgb('1B5E78'))
    for k in (-1, 1): c.new_path(); c.arc(k * .36, -.24, .125, 0, 2 * math.pi); fillc(c, ink); c.new_path(); c.arc(k * .36 + .04, -.29, .042, 0, 2 * math.pi); fillc(c, (1, 1, 1)); oval(c, k * .66, .32, .16, .10); fillc(c, 'F2708E', .55)
    oval(c, 0, .30, .38, .27); fill_stroke(c, q('F58CA6'), lw, ink); [(oval(c, k * .14, .30, .058, .100), fillc(c, '8E2F4C')) for k in (-1, 1)]
    if mouth > .05: oval(c, 0, .74, .18, .04 + .11 * mouth); fill_stroke(c, rgb('7A2038'), lw * .6, ink)
    else: c.new_path(); c.arc(0, .55, .24, .2 * math.pi, .8 * math.pi); c.set_source_rgb(*ink); c.set_line_width(lw * .7); c.stroke()
    c.restore()
def spiral_eyes(c, x, y, r, t, tilt=0.0):
    """Drawn over his face: he is dizzy. x, y, r: the head."""
    c.save(); c.translate(x, y); c.rotate(tilt)
    for k in (-1, 1): c.new_path(); c.arc(k * r * .36, r * .06, r * .25, 0, 2 * math.pi); fill_stroke(c, (1, 1, 1), r * .065); n = 40; line(c, [(k * r * .36 + r * .20 * i / n * math.cos(i * .42 * k + t * 6 * k), r * .06 + r * .20 * i / n * math.sin(i * .42 * k + t * 6 * k)) for i in range(n)], r * .050, INK)
    c.restore()
def dashring(c, x, y, r, flat=1.0, col=PAPER, w=8, a=.8, ph=0.0, k=1.0):
    c.save(); c.translate(x, y); c.scale(1, flat); c.new_path(); c.arc(0, 0, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * k); c.restore(); c.set_source_rgba(*col, a); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_dash([24, 26], -ph); c.stroke(); c.set_dash([])

# ---------- under water, and from above ----------
def below(c, t, yl=360, P=None, deep=1.0, sun=(620, 1.0)):
    """Under the kayak: the bright surface at yl and everything darker below."""
    P = P or day('dusk'); a, b = mix(P['sea'][1], P['sea'][0], .35), P['sea'][1]; lgrad(c, 0, yl - 30, 0, H, ((0, a), (.16, b), (.50, P['sea'][2]), (1, mix(P['sea'][3], (0, 0, 0), .3 * deep)))); c.rectangle(-400, -400, W + 800, H + 800); c.fill(); lgrad(c, 0, -60, 0, yl, ((0, P['sky'][2]), (1, P['sky'][3]))); c.rectangle(-400, -400, W + 800, yl + 400); c.fill()
    for i in range(8): an = -.50 + i * .145 + .03 * math.sin(t * .7 + i * 1.7); x0 = sun[0] + (i - 3.5) * 74; L_ = 1050 + 160 * math.sin(i * 1.3); wd = 62 + 26 * math.sin(i * 2.3); al = sun[1] * (.15 + .07 * math.sin(t * .9 + i * 2)); lgrad(c, 0, yl, 0, yl + L_, ((0, 'FFE9BC', al), (1, 'BFE9E4', 0))); poly(c, [(x0 - 26, yl), (x0 + 26, yl), (x0 + math.sin(an) * L_ + wd, yl + L_), (x0 + math.sin(an) * L_ - wd, yl + L_)]); c.fill()
    R = random.Random(4); [(c.new_path(), c.arc((R.uniform(0, W) + t * R.uniform(-16, 16)) % W, yl + 40 + (R.uniform(0, H - yl) - t * 12) % (H - yl), R.uniform(1.6, 4.6), 0, 2 * math.pi), fillc(c, FOAM, R.uniform(.10, .42))) for _ in range(44)]; line(c, [(-60 + 40 * i, yl + 7 * math.sin(i * 1.1 + t * 2.4)) for i in range(32)], 10, FOAM, .85)
_top = {}
def topwater(c, t, ph=0.0, P=None, z=1.0, cx=CX, cy=900, swirl=.22, seed=6):
    """The sea from straight above, in the frame of the kayak, so the water turns. swirl: how bent the wave lines are (a hint of what this is)."""
    P = P or day('dusk'); key = (round(P['sea'][1][0], 2), round(P['sea'][2][2], 2), round(swirl, 1))
    if key not in _top:
        S = 2600; s, q = surface(S, S); g = cairo.RadialGradient(S / 2, S / 2, 30, S / 2, S / 2, S * .60); a, b, d = mix(P['sea'][1], P['sea'][0], .12), P['sea'][2], P['sea'][3]
        for p_, col in ((0, mix(a, d, .25 * swirl * 3)), (.20, a), (.55, b), (1, d)): g.add_color_stop_rgb(p_, *col)
        q.set_source(g); q.paint(); R = random.Random(seed)
        for i in range(560):
            r = 60 + 1280 * R.random() ** .7; an = R.uniform(0, 6.28); L_ = R.uniform(.05, .22) * (1.4 - r / 1500); n = 9; line(q, [(S / 2 + (r - r * swirl * L_ * j / n * 1.6) * math.cos(an - L_ * 1.9 * j / n), S / 2 + (r - r * swirl * L_ * j / n * 1.6) * math.sin(an - L_ * 1.9 * j / n)) for j in range(n)], R.uniform(2, 7), mix(P['sea'][0], FOAM, .5), R.uniform(.06, .30))
        _top[key] = s
    c.save(); c.translate(cx, cy); c.rotate(ph); c.scale(z, z); c.set_source_surface(_top[key], -1300, -1300); c.get_source().set_extend(cairo.EXTEND_PAD); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint(); c.restore()

def _dep(q, p=2.1): return max(0.0, 1 - q) ** p      # 0 at the rim, 1 in the middle
class Whirl:
    """The whirlpool. flat 1: from straight above; .3: from the side. deep: how deep the hole is, in radii. at(q, a): where a point on its wall is on the screen (q: 1 rim, 0 middle)."""
    def __init__(s, cx, cy, R, flat=1.0, deep=.9, ph=0.0): s.cx, s.cy, s.R, s.flat, s.deep, s.ph = cx, cy, R, flat, deep, ph; s.h = math.sqrt(max(0, 1 - flat * flat))
    def at(s, q, a): return s.cx + s.R * q * math.cos(a), s.cy + s.R * q * math.sin(a) * s.flat + s.deep * s.R * _dep(q) * s.h
    def ell(s, c, q): c.new_path(); c.save(); c.translate(s.cx, s.cy + s.deep * s.R * _dep(q) * s.h); c.scale(s.R * q, max(.5, s.R * q * s.flat)); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    def draw(s, c, t, P=None, inside=None, sun=(-.7, -.7), n=34, foam=1.0, hole=.05, out=1.42, arms=7, rough=1.0):
        """inside(c): what is in the hole, drawn before the near wall closes over it. out: how far the turning water reaches past the rim."""
        P = P or day('dawn'); a, b, d = mix(P['sea'][1], P['sea'][2], .30), mix(P['sea'][2], P['sea'][3], .35), mix(P['sea'][3], (0, .02, .05), .72); c.save(); Q = [out - (out - hole) * (i / (n - 1)) ** .9 for i in range(n)]
        for i, q in enumerate(Q): s.ell(c, q); u = _dep(q, 1.5) if q < 1 else 0; al = clamp((out - q) / (out - 1.0)) * .8 if q > 1.0 else 1; col = mix(a, b, clamp(u * 1.8)) if u < .55 else mix(b, d, clamp((u - .55) * 2.7)); c.set_source_rgba(*col, max(.05, al)); (c.fill_preserve(), c.clip()) if s.flat < .99 else c.fill()
        c.restore(); c.save(); s.ell(c, out); c.clip(); R = random.Random(8)
        for i in range(230):      # streaks that run round and inwards, faster the deeper they are
            q0 = .08 + 1.28 * R.random() ** .8; a0 = R.uniform(0, 6.28); L_ = R.uniform(.25, 1.2) * (1.35 - q0 * .6); w = s.R * .0060 * R.uniform(.5, 2.0) * (.35 + q0); m = 12; sp = -1.0 / (q0 + .12) ** .9; P_ = [s.at(max(.02, q0 * (1 - .20 * L_ * j / m)), a0 + s.ph * sp - L_ * j / m) for j in range(m + 1)]; line(c, P_, max(1.2, w), mix(FOAM, a, .30 * (1 - min(1, q0))), foam * R.uniform(.10, .60) * (.40 + .60 * min(1, q0)) * (1 if q0 < 1 else clamp((out - q0) / (out - 1))))
        for i in range(arms):      # long arms of foam, wide outside and thin in the middle
            L1, L2 = [], []; k = (1, .7, .9, .6, 1, .75, .85)[i % 7]
            for j in range(170): th = .040 * j; q = 1.36 * math.exp(-.46 * th); ww = .030 * k * q ** .8 * math.sin(math.pi * min(1, j / 45 + .02) * .5) * (1 + .35 * rough * math.sin(j * .40 + i * 2)); an = i * 2 * math.pi / arms + .3 * math.sin(i * 5) + s.ph * -1.55 - th; L1.append(s.at(max(.01, q + ww), an)); L2.append(s.at(max(.01, q - ww), an))
            poly(c, L1 + L2[::-1]); fillc(c, FOAM, foam * .58 * k); R2 = random.Random(i)
            for j in range(26): th = R2.uniform(0, 3.4); q = 1.36 * math.exp(-.46 * th) + R2.gauss(0, .022); x, y = s.at(max(.02, q), i * 2 * math.pi / arms + .3 * math.sin(i * 5) + s.ph * -1.55 - th); puff(c, x, y, s.R * R2.uniform(.004, .015) * (.4 + min(1, q)), FOAM, foam * R2.uniform(.25, .8))
        gx, gy = sun; c.push_group(); lgrad(c, s.cx + gx * s.R, s.cy + gy * s.R, s.cx - gx * s.R, s.cy - gy * s.R, ((0, (0, .05, .10), .46), (.5, (0, .05, .10), .0), (1, 'FFF0C0', .40))); c.rectangle(s.cx - 3 * s.R, s.cy - 3 * s.R, 6 * s.R, 6 * s.R); c.fill(); g = c.pop_group(); c.save(); c.translate(s.cx, s.cy); c.scale(1, max(.05, s.flat)); c.translate(-s.cx, -s.cy); m = cairo.RadialGradient(s.cx, s.cy, s.R * .30, s.cx, s.cy, s.R * 1.25); m.add_color_stop_rgba(0, 0, 0, 0, 1); m.add_color_stop_rgba(1, 0, 0, 0, 0); c.restore(); c.set_source(g); c.mask(m); soft(c, s.cx, s.cy + s.deep * s.R * .82 * s.h, s.R * .26, s.R * .26 * max(.35, s.flat), (0, .02, .05), .80)
        if inside: inside(c)
        c.restore()
def piglet(c, x, y, r, t, P=None, ph=0.0):
    """One of the small ones that run along beside a big whirlpool."""
    w = Whirl(x, y, r, 1.0, .9, t * 2.2 + ph); w.draw(c, t, P, n=12, arms=4, foam=.8, out=1.5)
