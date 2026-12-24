"""Set pieces for Night 16: a rocket called TO THE MOON whose two O's are moons (they can look, blink like phases of the moon and talk), what the world looks like through those two O's,
Kyle, who has a lighter, four guests in party hats, a back yard on New Year's Eve in four kinds of light, other people's fireworks, a bucket the rocket can sit in, shovel, sparkler, blowtorch, egg timer, onion dip, the way to the moon."""
from assets import *
from assets_moose import path, flip_x, rrect_, mt, mink, burst14, snowpuff
from assets_ice import lgrad, soft, sun_, rays
from assets_ski import cross_, tick_, shake

RED16, GOLD16, BLUE16, NAVY16, MOONY, MOONY_D, CARD16 = 'E8384F', 'FFC23D', '3F62D8', '1B2160', 'FFE7A0', 'E2B95E', 'B98A5E'

# ---------------- the rocket ----------------
def moon_eye(c, x, y, r, live=0.0, look=(0, 0), lid=0.0, crater=(.30, -.25), bg=NAVY16, tilt=0.0, wide=0.0, side=1, lit=1.0):
    """One O. live 0: a full moon with a crater in it. live 1: the crater is a pupil. lid: 0 full moon, 1 new moon; tilt: the lid comes down at an angle (a glare)."""
    q = lambda v: mt(v, lit); r *= 1 + .16 * wide; c.save(); c.translate(x, y); c.new_path(); c.arc(0, 0, r, 0, 2 * math.pi); fillc(c, q(MOONY)); c.save(); c.new_path(); c.arc(0, 0, r, 0, 2 * math.pi); c.clip()
    for dx, dy, w in ((-.46, .34, .17), (.10, .62, .11), (-.30, -.52, .12)): c.new_path(); c.arc(dx * r, dy * r, w * r, 0, 2 * math.pi); fillc(c, q(MOONY_D), .85 * (1 - .65 * live))
    lx, ly = lerp(crater[0], look[0] * .42, live), lerp(crater[1], look[1] * .42, live); w = lerp(.27, .36 - .08 * wide, live); c.new_path(); c.arc(lx * r, ly * r, w * r, 0, 2 * math.pi); fillc(c, mix(q(MOONY_D), rgb('14163A'), clamp(live * 1.25)))
    if live > .3: c.new_path(); c.arc((lx + .13) * r, (ly - .13) * r, .105 * r, 0, 2 * math.pi); fillc(c, (1, 1, 1), clamp(live * 1.4 - .4))
    if lid > .01:
        if tilt: c.rotate(side * tilt); c.rectangle(-2 * r, -2 * r, 4 * r, r + 2 * r * lid); fillc(c, q(bg)); c.rotate(-side * tilt)
        else: c.new_path(); c.arc(0, -2.05 * r * (1 - lid) - .20 * r * lid, r * 1.02, 0, 2 * math.pi); fillc(c, q(bg))
    c.restore(); c.restore()
def rocket16(c, x, y, s, t=0.0, rot=0.0, lit=1.0, live=0.0, look=(0, 0), lid=0.0, talk=0.0, glare=0.0, wide=0.0, wet=0.0, fuse=1.0, spark=None, frost=0.0, droop=0.0, sweat=0.0, sh=0.0, small=True, blush=0.0, board=False, dizzy=0.0, flat=0.0):
    """x, y: the ground under it; s: width of the body, it is 3.4 times as high. live: 0 it is only a label, 1 the two O's of MOON are eyes. fuse: how much of the cord is left; spark: how much it burns (0..1) or None; droop: its nose is soggy; flat: the smile goes flat."""
    q = lambda v: mt(v, lit); ink = mink(lit); lw = .062; fs = lambda col, k=1.0: fill_stroke(c, q(col), lw * k, ink); c.save(); c.translate(x + sh * s * .02 * math.sin(t * 61), y); c.rotate(rot); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if board: rrect_(c, -1.32, -.05, 2.64, .17, .04, q('B8794A'), lw, ink); line(c, [(-1.1, .035), (-.2, .03)], .02, q('8A5530')); line(c, [(.1, .04), (1.05, .035)], .02, q('8A5530'))
    # fins, body, and a label that goes all the way round
    for k in (-1, 1): path(c, ('M', k * .46, -1.02), ('C', k * .74, -.90, k * .98, -.60, k * 1.0, 0), ('L', k * .80, 0), ('C', k * .74, -.16, k * .62, -.26, k * .46, -.30), 'Z'); fs(BLUE16)
    body = [('M', -.5, -2.44), ('L', .5, -2.44), ('L', .5, -.26), ('C', .3, -.20, -.3, -.20, -.5, -.26), 'Z']; path(c, *body); fs(RED16); c.save(); path(c, *body); c.clip(); c.rectangle(-.6, -2.27, 1.2, 1.70); fillc(c, q(NAVY16)); [(c.rectangle(-.6, v, 1.2, .035), fillc(c, q(GOLD16))) for v in (-2.29, -.59)]; R = random.Random(16)
    for _ in range(26): u, v = R.uniform(-.46, .46), R.uniform(-2.20, -.66); (c.new_path(), c.arc(u, v, R.uniform(.006, .014), 0, 2 * math.pi), fillc(c, q('CFD6FF'), .75)) if not (-2.10 < v < -.72 and abs(u) < .40) else None
    text(c, 'TO THE', 0, -1.95, .250, q(PAPER)); my = -1.60; text(c, 'M', -.362, my + .092, .262, q(PAPER)); text(c, 'N', .368, my + .092, .262, q(PAPER))
    for k in (-1, 1):
        lk = look if not dizzy else (math.cos(t * 13 + (k > 0) * 2.4), math.sin(t * 13 + (k > 0) * 2.4)); moon_eye(c, k * .137, my, .131, live, lk, lid, ((.34, -.24), (-.22, .30))[k > 0], tilt=glare, wide=wide, side=k, lit=lit)
    if blush > .02: [(oval(c, k * .300, -1.330, .075, .045), fillc(c, rgb('FF7FA8'), .65 * blush)) for k in (-1, 1)]
    if talk > .06:
        m = min(1, talk); mouth = [('M', -.155, -1.355), ('C', -.08, -1.32, .08, -1.32, .155, -1.355), ('C', .140, -1.26 + .20 * m, -.140, -1.26 + .20 * m, -.155, -1.355), 'Z']; path(c, *mouth); fillc(c, '5A1C2C'); path(c, *mouth); c.set_source_rgb(*q(MOONY)); c.set_line_width(.042); c.stroke()
    else: b = lerp(-1.262, -1.385, flat); path(c, ('M', -.28, -1.375), ('C', -.13, b, .13, b, .28, -1.375)); c.set_source_rgb(*q(MOONY)); c.set_line_width(.046); c.stroke()
    if small: text(c, 'LIGHT FUSE', 0, -1.010, .138, q('FF9FB0')); text(c, 'GET AWAY', 0, -.862, .138, q('FF9FB0')); text(c, 'CONTENTS: 1', 0, -.700, .088, q('AEB8F2'))
    lgrad(c, -.5, 0, .5, 0, ((0, (1, 1, 1), .0), (.15, (1, 1, 1), .24), (.27, (1, 1, 1), .0), (.66, INK, .0), (1, INK, .38))); c.paint()
    if wet > .02: lgrad(c, 0, -1.62, 0, -1.36, ((0, rgb('2A4FB0'), 0), (1, rgb('2A4FB0'), .26 * wet))); c.paint()
    c.restore(); path(c, *body); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke(); rrect_(c, -.545, -.40, 1.09, .17, .05, q(GOLD16), lw * .8, ink); rrect_(c, -.545, -2.50, 1.09, .15, .05, q(GOLD16), lw * .8, ink)
    # the nose, which can get soggy
    d = droop; tx, ty = .62 * d, -3.46 + .42 * d; nose = [('M', -.50, -2.46), ('C', -.50, -2.88, -.26 + .22 * d, -3.18 - .06 * d, tx, ty), ('C', .26 + .42 * d, -3.18 + .22 * d, .50 + .04 * d, -2.88 + .06 * d, .50, -2.46), 'Z']; path(c, *nose); fs(GOLD16); c.save(); path(c, *nose); c.clip(); [line(c, [(-.7, -2.50 - .30 * i), (.8, -2.74 - .30 * i + .16 * d)], .075, q(RED16)) for i in range(4)]; oval(c, -.20 + .06 * d, -2.84, .06, .20, .35 + .2 * d); fillc(c, (1, 1, 1), .5); c.restore(); path(c, *nose); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    # the cord
    if fuse > .02:
        P = [(.34, -.33), (.58, -.16), (.80, -.33), (1.00, -.10), (1.24, -.16), (1.46, -.36)]; B = []
        for i in range(25): u = i / 24 * (len(P) - 1); k = min(len(P) - 2, int(u)); B.append((lerp(P[k][0], P[k + 1][0], u - k), lerp(P[k][1], P[k + 1][1], ease(u - k))))
        n = max(2, int(len(B) * fuse)); line(c, B[:n], .115, ink); line(c, B[:n], .060, q('8FD36B')); [line(c, [(B[i][0] - .016, B[i][1] - .024), (B[i][0] + .016, B[i][1] + .024)], .017, q('4E8F43')) for i in range(1, n - 1, 2)]; bx, by = B[n - 1]
        if fuse < .98 and not spark: c.new_path(); c.arc(bx, by, .055, 0, 2 * math.pi); fillc(c, q('3A2A2E'))
        if spark: R = random.Random(int(t * 30)); glow(c, bx, by, .85, rgb('FFB347'), .8 * spark); glow(c, bx, by, .28, (1, 1, .85), spark); [line(c, [(bx, by), (bx + math.cos(a) * L_, by + math.sin(a) * L_)], .026, rgb(('FFF3B0', 'FFC23D', 'FF8A3D')[i % 3]), spark) for i in range(13) for a, L_ in [(R.uniform(0, 6.28), R.uniform(.16, .55))]]
    if wet > .02:
        for i, (dx, sp) in enumerate(((-.42, .9), (-.16, 1.3), (.22, 1.1), (.44, .8))): v = (t * sp * .55 + i * .37) % 1; oval(c, dx, lerp(-2.2, -.1, v), .028, .045); fillc(c, 'BFE4FF', .9 * wet)
    if frost > .02:
        c.set_source_rgba(.94, .97, 1, .95 * frost); [(c.new_path(), c.move_to(-.545 + .121 * i, -2.36), c.line_to(-.545 + .121 * i + .085, -2.36), c.line_to(-.545 + .121 * i + .042, -2.36 + .10 + .10 * ((i * 7) % 4) / 3), c.close_path(), c.fill()) for i in range(9)]; c.save(); c.translate(tx, ty); c.rotate(.9 * d); path(c, ('M', -.21, .40), ('C', -.14, .10, -.06, -.05, .0, -.06), ('C', .06, -.05, .14, .10, .21, .40), ('C', .10, .30, .02, .48, -.05, .38), ('C', -.10, .34, -.15, .46, -.21, .40), 'Z'); fill_stroke(c, rgb('F4F8FF'), lw * .8, ink); c.restore()
    if sweat > .02: v = (t * .8) % 1; yy = lerp(-2.05, -1.0, v); path(c, ('M', .405, yy - .10), ('C', .46, yy - .02, .47, yy + .05, .405, yy + .05), ('C', .34, yy + .05, .35, yy - .02, .405, yy - .10), 'Z'); fillc(c, 'A8DDFF', sweat * (1 - ramp(v, .8, 1)))
    c.restore()
def eyes_at(x, y, s, rot=0.0):
    """Middle of the word MOON, for effects."""
    return x + math.sin(rot) * 1.6 * s, y - math.cos(rot) * 1.6 * s

# ---------------- seen through two O's ----------------
_peep = {}
def peep16(c, fn, lid=0.0, r=318, y=800, gap=462, rim=True, plastic=False, sway=(0, 0)):
    """The world through two round holes. fn(c) draws it. lid: the holes close like two moons going dark. plastic: his binoculars instead of cardboard."""
    x1, x2 = CX - gap / 2 + sway[0], CX + gap / 2 + sway[0]; y = y + sway[1]; c.set_source_rgb(.018, .015, .045); c.paint(); c.save(); c.new_path(); c.arc(x1, y, r, 0, 2 * math.pi); c.new_sub_path(); c.arc(x2, y, r, 0, 2 * math.pi); c.clip(); fn(c)
    for x in (x1, x2): g = cairo.RadialGradient(x, y, r * .72, x, y, r); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, .02, .0); c.set_source(g); c.paint()
    c.restore(); d = math.acos(min(1, (gap / 2) / r)); c.set_line_cap(cairo.LINE_CAP_BUTT)
    for w, col in (((44, rgb('0A0A18')), (26, rgb('2C3048')), (8, rgb('6C7392'))) if plastic else ((50, rgb('4A3222')), (34, rgb(CARD16)), (12, rgb('E6BE8E')))) if rim else ():      # torn cardboard round the edge
        c.set_source_rgb(*col); c.set_line_width(w); off = r + (22 if w > 40 else 18 if w > 20 else 4); dd = math.acos(min(1, (gap / 2) / off)); c.new_path(); c.arc(x1, y, off, dd, 2 * math.pi - dd); c.stroke(); c.new_path(); c.arc(x2, y, off, math.pi + dd, math.pi - dd); c.stroke()
    if lid > .01:
        for x in (x1, x2): c.save(); c.new_path(); c.arc(x, y, r + 46, 0, 2 * math.pi); c.clip(); c.new_path(); c.arc(x, y - 2.1 * (r + 46) * (1 - lid), (r + 46) * 1.04, 0, 2 * math.pi); c.set_source_rgb(.018, .015, .045); c.fill(); c.restore()

# ---------------- other people's fireworks ----------------
SPARKS16 = ('FF5A7A', 'FFC23D', '5CE0C0', '8FA0FF', 'FF9AD5', 'FFF0B8')
def burst16(c, x, y, r, u, col='FF5A7A', col2=None, n=16, seed=0, a=1.0):
    """One firework in the sky. u: 0 it opens, 1 it is gone."""
    if u <= 0 or u >= 1: return
    k = out_cubic(u * 1.25); f = (1 - ramp(u, .45, 1)) * a; fall = 60 * u * u * r / 240; R = random.Random(seed); glow(c, x, y, r * 1.5, rgb(col), .42 * f * (1 - u)); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n):
        b = 2 * math.pi * i / n + R.uniform(-.07, .07); L_ = r * R.uniform(.84, 1.06); x1, y1 = x + math.cos(b) * L_ * k, y + math.sin(b) * L_ * k + fall; x0, y0 = x + math.cos(b) * L_ * max(0, k - .42), y + math.sin(b) * L_ * max(0, k - .42) + fall * .5; q = rgb(col2 if col2 and i % 2 else col); g = cairo.LinearGradient(x0, y0, x1, y1); g.add_color_stop_rgba(0, *q, 0); g.add_color_stop_rgba(1, *q, f); c.set_source(g); c.set_line_width(max(3, r * .030)); c.new_path(); c.move_to(x0, y0); c.line_to(x1, y1); c.stroke(); c.new_path(); c.arc(x1, y1, max(3, r * .034), 0, 2 * math.pi); fillc(c, mix(q, (1, 1, 1), .5), f)
    for i in range(n): b = 2 * math.pi * (i + .5) / n; c.new_path(); c.arc(x + math.cos(b) * r * .52 * k, y + math.sin(b) * r * .52 * k + fall * .6, max(2, r * .018), 0, 2 * math.pi); fillc(c, rgb('FFF7DA'), f * (.4 + .6 * (math.sin(u * 60 + i * 2) > 0)))
SHOW16 = [(-.75, 210, 520, 230, 0, 1), (-.35, 860, 430, 260, 1, 5), (.55, 560, 380, 180, 2, 3), (1.05, 190, 640, 170, 4, 1), (1.55, 900, 600, 220, 5, 0), (2.2, 330, 420, 240, 3, 4), (2.9, 800, 380, 210, 0, 1), (3.6, 160, 480, 200, 2, 5), (4.2, 620, 560, 190, 1, 0), (4.9, 930, 450, 240, 4, 3), (5.6, 300, 360, 220, 5, 1), (6.5, 760, 520, 230, 3, 2), (7.4, 180, 430, 210, 1, 4), (8.3, 880, 380, 230, 0, 5), (9.4, 420, 500, 200, 2, 1), (10.5, 820, 520, 180, 4, 0), (11.8, 240, 420, 200, 5, 3), (13.2, 700, 400, 210, 1, 2), (14.8, 300, 520, 170, 3, 4)]
def show16(c, t, dy=0.0, a=1.0, life=1.7, dx=0.0):
    """The sky over the neighbours at midnight. The same sky in every shot."""
    [burst16(c, x + dx, y + dy, r, (t - q) / life, SPARKS16[i], SPARKS16[j], 14 + (i * 3) % 5, k, a) for k, (q, x, y, r, i, j) in enumerate(SHOW16) if 0 < t - q < life]
def flash16(t, life=.7):
    """How much of their light falls on the snow right now, and its colour."""
    v, col = 0, (1, 1, 1)
    for q, x, y, r, i, j in SHOW16:
        u = (t - q - .04) / life
        if 0 < u < 1 and (1 - u) ** 2 > v: v = (1 - u) ** 2; col = rgb(SPARKS16[i])
    return v, col

# ---------------- the back yard ----------------
Y16 = {
 'party': dict(sky=('0C0A30', '2C1B66', '6B3A92', 'C4618F'), g=('D6D0F6', '8E86D2', '443F8C'), fence='5A4180', fd='3C2A60', house='2E2259', win='FFC76A', tree='1E1640', star=.7),
 'late':  dict(sky=('050A26', '0F1D52', '27458A', '3D66A8'), g=('B4C4F0', '6276BE', '27367A'), fence='34406E', fd='222A54', house='18204C', win='5B6496', tree='0E1536', star=1.0),
 'three': dict(sky=('030A1C', '08233C', '145060', '1F6E74'), g=('9CC8D2', '4A8296', '183E56'), fence='23465A', fd='163142', house='0D2636', win='1F4656', tree='071A28', star=1.0),
 'dawn':  dict(sky=('5560B8', 'C671AA', 'FF9C72', 'FFE3A6'), g=('FFF7EA', 'F6CFD2', 'BC92C8'), fence='B9798A', fd='8E5876', house='8A5A94', win='FFE9B0', tree='6A4482', star=0.0),
}
_y16 = {}
def yard16(tod='party', w=1400, h=2300, hz=1190, seed=16):
    """Three layers: the sky, the roofs of the neighbours, and a wooden fence with the snow in front of it. hz: foot of the fence. Cached."""
    key = (tod, w, h, hz)
    if key in _y16: return _y16[key]
    P = Y16[tod]; sky, c = surface(w, h); R = random.Random(seed); n = len(P['sky']); vgrad(c, [(i / (n - 1), q) for i, q in enumerate(P['sky'])], 0, hz - 60, w, h)
    if P['star']: [(c.new_path(), c.arc(R.uniform(0, w), R.uniform(0, hz - 420), R.uniform(1.2, 3.2), 0, 2 * math.pi), fillc(c, (1, 1, 1), R.uniform(.25, .9) * P['star'])) for _ in range(120)]
    s, c = surface(w, h, True)
    for x, bw, bh, rh, k in ((60, 330, 250, 130, 0), (470, 300, 190, 150, 1), (820, 360, 270, 120, 2), (1230, 330, 210, 150, 3)):      # houses
        yb = hz - 90; col = rgb(P['house']); c.rectangle(x - bw / 2, yb - bh, bw, bh + 40); fillc(c, col); poly(c, [(x - bw / 2 - 34, yb - bh), (x, yb - bh - rh), (x + bw / 2 + 34, yb - bh)]); fillc(c, mix(col, INK, .22)); sn = mix(rgb(P['g'][0]), col, .12); poly(c, [(x - bw / 2 - 40, yb - bh + 4), (x, yb - bh - rh - 4), (x + bw / 2 + 40, yb - bh + 4), (x + bw / 2 + 20, yb - bh - 24), (x, yb - bh - rh - 34), (x - bw / 2 - 20, yb - bh - 24)]); fillc(c, sn)
        c.rectangle(x + bw * .22, yb - bh - rh * .92, 40, rh * .8); fillc(c, mix(col, INK, .3)); c.rectangle(x + bw * .22 - 6, yb - bh - rh * .92 - 14, 52, 20); fillc(c, sn)
        for j in range(2): wx = x - bw * .26 + j * bw * .36; c.rectangle(wx, yb - bh + 50, 58, 74); fillc(c, P['win'], .95 if (j + k) % 3 else .35); line(c, [(wx + 29, yb - bh + 50), (wx + 29, yb - bh + 124)], 6, col); line(c, [(wx, yb - bh + 87), (wx + 58, yb - bh + 87)], 6, col)
    for x, q, sd in ((250, 430, 1), (1090, 520, 2), (650, 330, 3)):      # bare trees
        def br(x0, y0, a, L_, w_, d):
            x1, y1 = x0 + math.cos(a) * L_, y0 + math.sin(a) * L_; line(c, [(x0, y0), (x1, y1)], w_, rgb(P['tree']))
            if d: [br(x1, y1, a + b + R.uniform(-.12, .12), L_ * R.uniform(.66, .80), w_ * .64, d - 1) for b in (-.48, .42)]
        br(x, hz, -math.pi / 2 + .05 * sd - .1, q * .30, q * .050, 5)
    g = cairo.LinearGradient(0, hz - 30, 0, h); g.add_color_stop_rgb(0, *rgb(P['g'][0])); g.add_color_stop_rgb(.30, *rgb(P['g'][1])); g.add_color_stop_rgb(1, *rgb(P['g'][2]))
    s2, c = surface(w, h, True); pw = 62      # the fence
    for i in range(-1, int(w / pw) + 2):
        x = i * pw + R.uniform(-3, 3); top = hz - 205 + R.uniform(-7, 7); poly(c, [(x, hz + 14), (x, top), (x + pw / 2 - 3, top - 30), (x + pw - 7, top), (x + pw - 7, hz + 14)]); fill_stroke(c, mix(rgb(P['fence']), rgb(P['fd']), R.uniform(0, .5)), 7, mix(rgb(P['fd']), INK, .55)); poly(c, [(x - 3, top + 7), (x + pw / 2 - 3, top - 40), (x + pw - 4, top + 7), (x + pw / 2 - 3, top - 14)]); fillc(c, P['g'][0])
    for yy in (hz - 150, hz - 60): c.rectangle(-10, yy, w + 20, 20); fillc(c, mix(rgb(P['fd']), rgb(P['fence']), .35)); c.rectangle(-10, yy - 7, w + 20, 9); fillc(c, P['g'][0], .9)
    c.new_path(); c.move_to(-10, h + 10); [c.line_to(x, hz - 6 + 13 * math.sin(x / 170 + 1) + 6 * math.sin(x / 61)) for x in range(-10, w + 31, 16)]; c.line_to(w + 20, h + 10); c.close_path(); c.set_source(g); c.fill()
    for i in range(10):
        yy = hz + 46 + i * i * 9
        for _ in range(3): x = R.uniform(-100, w); L_ = R.uniform(110, 300) * (1 + i * .2); c.new_path(); c.move_to(x, yy); c.curve_to(x + L_ * .3, yy - 13, x + L_ * .7, yy - 9, x + L_, yy + 5); c.set_source_rgba(1, 1, 1, .20); c.set_line_width(5 + i * 1.8); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    _y16[key] = (sky, s, s2); return _y16[key]
def bg16(c, tod='party', t=0.0, tod2=None, k=0.0, dx=-160, dy=-190, show=0.0, lights=1.0, flash=1.0, sun=None, behind=None):
    """The yard, painted past its own edges. show: how strong the other fireworks are. sun: (x, y, r, k), it comes up behind the roofs. behind(c): who stands on the other side of the fence."""
    def layer(i):
        for q, a in ((tod, 1.0), (tod2, k)):
            if q and a > .002: c.set_source_surface(yard16(q)[i], dx, dy); p = c.get_source(); p.set_extend(cairo.EXTEND_PAD); c.paint() if a > .998 else c.paint_with_alpha(a)
    layer(0)
    if show > .01: show16(c, t, dy + 190, show)
    if sun: x, y, r, sk = sun; rays(c, x, y, t * .5, .30 * sk, 16); sun_(c, x, y, r, t, sk)
    layer(1); behind(c) if behind else None; layer(2)
    if show > .01: v, col = flash16(t); wash(c, col, .13 * v * show * flash)
    if lights > .02: y = dy + 190; P = [(lerp(-60, W + 60, i / 24), 560 + y + 70 * math.sin(math.pi * ((i / 24 * 2) % 1)) - 40 * (i / 24)) for i in range(25)]; glowbulbs(c, P, t, lights)
def glowbulbs(c, P, t, on=1.0, r=10):
    line(c, P, 5, mix(INK, (.1, .1, .2), .4))
    for i, (x, y) in enumerate(P):
        col = rgb(SPARKS16[(i * 2) % 6]); b = on * (.60 + .40 * (math.sin(t * 3.1 + i * 1.7) > -.3)); glow(c, x, y + 12, r * 4.4, col, .55 * b); c.new_path(); c.save(); c.translate(x, y + 12); c.scale(.8, 1.1); c.arc(0, 0, r, 0, 2 * math.pi); c.restore(); fill_stroke(c, mix(mix(col, INK, .6), mix(col, (1, 1, 1), .2), b), 4)
def drift16(c, y, tod='party', seed=1, h=700, amp=1.0):
    """A heap of snow near the camera, for hiding behind."""
    P = Y16[tod]; Q = [(x, y + amp * (24 * math.sin(x / 190 + seed) + 11 * math.sin(x / 73 + seed * 2))) for x in range(-80, W + 100, 14)]; poly(c, Q + [(W + 100, y + h), (-80, y + h)]); lgrad(c, 0, y - 30, 0, y + h, ((0, mix(rgb(P['g'][0]), (1, 1, 1), .25), 1), (.35, P['g'][0], 1), (1, P['g'][1], 1))); c.fill_preserve(); c.set_source_rgba(*INK, .9); c.set_line_width(10); c.stroke()

# ---------------- people ----------------
SKK, HAIRK, VEST, HOOD = 'F4C49C', 'F2D56E', '8656D6', 'C4E84E'
def hat16(c, x, y, s, rot=0.0, c1='FF9AD5', c2='FFF6E9', lit=1.0):
    """A paper party hat. x, y: middle of its rim; s: width."""
    q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); P = [('M', -.5, 0), ('L', 0, -1.18), ('L', .5, 0), ('C', .3, .13, -.3, .13, -.5, 0), 'Z']; path(c, *P); fill_stroke(c, q(c1), .085, mink(lit)); c.save(); path(c, *P); c.clip(); [line(c, [(-.7, -.06 - .36 * i), (.7, -.30 - .36 * i)], .13, q(c2)) for i in range(4)]; c.restore(); path(c, *P); c.set_source_rgb(*mink(lit)); c.set_line_width(.085); c.stroke()
    for i in range(9): a = i * 2 * math.pi / 9; line(c, [(0, -1.18), (.17 * math.cos(a), -1.18 + .17 * math.sin(a))], .055, q('FFC23D'))
    c.restore()
def kyle_head(c, x, y, r, look=(0, 0), talk=0.0, blink=0.0, tilt=0.0, mood='grin', t=0.0, lit=1.0, hat=True, soot=0.0, snowy=0.0, mask=0.0, glint=None):
    """Kyle. One eyebrow, because of last year. mood: grin, sad, oh, sneaky."""
    q = lambda v: mt(v, lit); ink = mink(lit); lw = .115; fs = lambda col, k=1.0: fill_stroke(c, q(col), lw * k, ink); c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); lx, ly = look[0] * .12, look[1] * .09
    path(c, ('M', -.78, -.62), ('C', -1.12, -.2, -1.16, .60, -1.02, 1.26), ('L', -.86, 1.10), ('L', -.76, 1.38), ('L', -.60, 1.12), ('L', -.46, 1.30), ('L', -.40, .9), ('L', .40, .9), ('L', .46, 1.30), ('L', .60, 1.12), ('L', .76, 1.38), ('L', .86, 1.10), ('L', 1.02, 1.26), ('C', 1.16, .60, 1.12, -.2, .78, -.62), 'Z'); fs(HAIRK); [(poly(c, [(k * 1.02, 1.26), (k * .86, 1.10), (k * .76, 1.38), (k * .70, 1.24), (k * .94, .96)]), fillc(c, q('5A3A2E'))) for k in (-1, 1)]      # burnt at the ends
    for k in (-1, 1): oval(c, k * .90, .12, .17, .24); fs(SKK); oval(c, k * .91, .13, .07, .12); fillc(c, q('E09A76'), .8)
    face_ = [('M', 0, -.98), ('C', .60, -.98, .90, -.60, .88, -.06), ('C', .87, .40, .84, .70, .62, .92), ('C', .40, 1.12, .20, 1.14, 0, 1.14), ('C', -.20, 1.14, -.40, 1.12, -.62, .92), ('C', -.84, .70, -.87, .40, -.88, -.06), ('C', -.90, -.60, -.60, -.98, 0, -.98), 'Z']; path(c, *face_); fs(SKK); c.save(); path(c, *face_); c.clip()
    if soot > .02: [soft(c, sx, sy, a, a * .8, (.12, .10, .14), .75 * soot) for sx, sy, a in ((-.55, .50, .50), (.30, -.42, .42), (.62, .72, .40))]
    [(oval(c, k * .54 + lx * .5, .42, .17, .11), fillc(c, q('F58A6E'), .5)) for k in (-1, 1)]; c.restore()
    my = .62 + ly
    if mood == 'sad': c.new_path(); c.arc(lx, my + .24, .22, 1.2 * math.pi, 1.8 * math.pi); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke()
    elif mood == 'oh': oval(c, lx, my + .06, .13, .20); fs('5A1C2C', .7)
    else:
        m = .26 + .30 * min(1, talk); path(c, ('M', lx - .44, my - .13), ('C', lx - .20, my - .02, lx + .20, my - .02, lx + .44, my - .13), ('C', lx + .40, my + m, lx - .40, my + m, lx - .44, my - .13), 'Z'); fs('5A1C2C', .75); c.save(); path(c, ('M', lx - .44, my - .13), ('C', lx - .20, my - .02, lx + .20, my - .02, lx + .44, my - .13), ('C', lx + .40, my + m, lx - .40, my + m, lx - .44, my - .13), 'Z'); c.clip(); c.rectangle(lx - .5, my - .2, 1.0, .235); fillc(c, q('FFFFFF')); c.rectangle(lx - .005, my - .2, .10, .235); fillc(c, '5A1C2C'); c.restore()      # a gap in his teeth
    oval(c, lx * 1.4, .24 + ly, .17, .145); fs('EEA47E', .75)
    for k in (-1, 1):
        ex, ey = k * .36 + lx, -.14 + ly
        if blink > .5: line(c, [(ex - .14, ey), (ex + .14, ey)], lw * .75, ink)
        else:
            oval(c, ex, ey, .19, .225); fill_stroke(c, q('FFFFFF'), lw * .6, ink); c.new_path(); c.arc(ex + lx * .75, ey + ly * .9, .085, 0, 2 * math.pi); fillc(c, INK)
            if glint: glow(c, ex + lx * .75, ey + ly * .9, .16, rgb(glint), .9); c.new_path(); c.arc(ex + lx * .75, ey + ly * .9, .034, 0, 2 * math.pi); fillc(c, 'FFF3C0')
            if mood == 'sneaky': c.save(); oval(c, ex, ey, .21, .245); c.clip(); c.rectangle(ex - .3, ey - .3, .6, .24); fillc(c, q(SKK)); c.restore(); line(c, [(ex - .18, ey - .05), (ex + .18, ey - .05)], lw * .6, ink)
    dy = .06 if mood == 'sad' else 0; line(c, [(-.56 + lx, -.47 - dy + ly * .4), (-.36 + lx, -.55 + ly * .4), (-.18 + lx, -.49 + dy + ly * .4)], .125, q('C99A3A'))      # the one he has left
    c.save(); c.translate(.38 + lx, -.52); c.rotate(-.18); rrect_(c, -.21, -.075, .42, .15, .07, q('FFB98A'), .05, ink); c.rectangle(-.075, -.05, .15, .10); fillc(c, q('FFDCC2')); c.restore()
    path(c, ('M', -.86, -.34), ('C', -.96, -.90, -.56, -1.20, 0, -1.20), ('C', .56, -1.20, .96, -.90, .86, -.34), ('L', .66, -.62), ('L', .50, -.52), ('L', .30, -.72), ('L', .08, -.60), ('L', -.14, -.74), ('L', -.34, -.60), ('L', -.54, -.70), 'Z'); fs(HAIRK)
    if hat: hat16(c, .16, -1.02, .82, .16, 'FF9AD5', 'FFF6E9', lit)
    if mask > .02:      # a welding mask, up or down
        c.save(); c.translate(0, -1.06 + .98 * mask); rrect_(c, -.98, -.62, 1.96, 1.52, .30, q('4A5274'), lw, ink); rrect_(c, -.62, -.24, 1.24, .46, .08, q('16303A'), lw * .7, ink); line(c, [(-.50, -.14), (-.30, .10)], .06, (1, 1, 1), .35); c.restore()
    if snowy > .02: [(oval(c, sx, sy, a * snowy, a * .8 * snowy), fill_stroke(c, rgb('F6F9FF'), .07, ink)) for sx, sy, a in ((-.32, -.30, .36), (.30, -.10, .42), (-.08, .34, .40), (.42, .52, .28), (-.50, .30, .26))]
    c.restore()
def arm16(c, a, h, r, bend=1, col=HOOD, skin=SKK, lit=1.0, open_=1.0, cuff=None):
    """A sleeve and a bare hand."""
    q = lambda v: mt(v, lit); ink = mink(lit); e = joint(*a, *h, r * 1.25, r * 1.2, bend); line(c, [a, e, h], r * .60, ink); line(c, [a, e, h], r * .40, q(col)); d = math.atan2(h[1] - e[1], h[0] - e[0]); c.save(); c.translate(*h); c.rotate(d); rrect_(c, -r * .30, -r * .27, r * .18, r * .54, r * .06, q(cuff or col), r * .08, ink)
    for b in ((-.50, -.16, .18, .52) if open_ > .5 else ()): line(c, [(r * .20, 0), (r * .20 + math.cos(b) * r * .38, math.sin(b) * r * .40)], r * .21, ink); line(c, [(r * .20, 0), (r * .20 + math.cos(b) * r * .38, math.sin(b) * r * .40)], r * .10, q(skin))
    c.new_path(); c.arc(r * .14, 0, r * .25, 0, 2 * math.pi); fill_stroke(c, q(skin), r * .09, ink); c.restore()
def kyle16(c, x, y, r, t=0.0, hands=None, bends=(1, -1), front=(True, True), lit=1.0, open_=(1, 1), **f):
    """Waist up. hands: from the head, in r."""
    q = lambda v: mt(v, lit); ink = mink(lit); lw = r * .115; H_ = [(x + h[0] * r, y + h[1] * r) if h else None for h in (hands or ((-1.2, 3.5), (1.2, 3.5)))]; a = ((x - r * .98, y + r * 1.86), (x + r * .98, y + r * 1.86))
    for i in (0, 1):
        if H_[i] and not front[i]: arm16(c, a[i], H_[i], r, bends[i], lit=lit, open_=open_[i])
    path(c, ('M', x - r * 1.26, y + r * 9), ('C', x - r * 1.34, y + r * 2.1, x - r * 1.10, y + r * 1.26, x, y + r * 1.12), ('C', x + r * 1.10, y + r * 1.26, x + r * 1.34, y + r * 2.1, x + r * 1.26, y + r * 9), 'Z'); fill_stroke(c, q(HOOD), lw, ink)
    for k in (-1, 1): path(c, ('M', x + k * r * .26, y + r * 1.24), ('C', x + k * r * .60, y + r * 1.20, x + k * r * .96, y + r * 1.42, x + k * r * 1.12, y + r * 1.80), ('L', x + k * r * 1.18, y + r * 9), ('L', x + k * r * .16, y + r * 9), 'Z'); fill_stroke(c, q(VEST), lw * .9, ink); [line(c, [(x + k * r * .22, y + r * v), (x + k * r * 1.12, y + r * (v + .02))], lw * .55, ink, .6) for v in (2.15, 2.8, 3.45, 4.1, 4.75)]
    path(c, ('M', x - r * .72, y + r * 1.22), ('C', x - r * .60, y + r * .80, x + r * .60, y + r * .80, x + r * .72, y + r * 1.22), ('C', x + r * .40, y + r * 1.56, x - r * .40, y + r * 1.56, x - r * .72, y + r * 1.22), 'Z'); fill_stroke(c, q(mix(rgb(HOOD), INK, .14)), lw * .9, ink); [line(c, [(x + k * r * .20, y + r * 1.46), (x + k * r * .24, y + r * 2.0 + r * .05 * math.sin(t * 3 + k))], lw * .6, q(PAPER)) for k in (-1, 1)]
    kyle_head(c, x, y, r, t=t, lit=lit, **f)
    for i in (0, 1):
        if H_[i] and front[i]: arm16(c, a[i], H_[i], r, bends[i], lit=lit, open_=open_[i])
def kyle_small(c, x, y, s, t=0.0, feet=None, hands=None, lean=0.0, face=1, lit=1.0, slippers=False, **f):
    """All of him. x, y: ground between his feet; s: height without the hat. hands and feet: from the shoulder and the ground, in s."""
    q = lambda v: mt(v, lit); ink = mink(lit); r = s * .155; w = s * .055; hip = (x - lean * s * .10, y - s * .34); sh = (hip[0] + math.sin(lean) * s * .27, hip[1] - math.cos(lean) * s * .27); hd = (sh[0] + math.sin(lean) * r * 1.0, sh[1] - r * 1.02); feet = feet or ((-.08, 0), (.08, 0)); hands = hands or ((-.16, .22), (.16, .22))
    def arm(h):
        h = (sh[0] + h[0] * s, sh[1] + h[1] * s); a = (sh[0], sh[1] + s * .05); e = joint(*a, *h, s * .15, s * .15, face); line(c, [a, e, h], w * 1.75, ink); line(c, [a, e, h], w * .98, q(HOOD)); c.new_path(); c.arc(*h, w * .74, 0, 2 * math.pi); fill_stroke(c, q(SKK), w * .40, ink)
    arm(hands[0])
    for fx, fy in feet: p = (x + fx * s, y + fy * s - s * .02); k = joint(*hip, *p, s * .175, s * .175, -face); line(c, [hip, k, p], w * 1.7, ink); line(c, [hip, k, p], w * .95, q('4B5FA8')); c.save(); c.translate(p[0] + face * s * .018, p[1]); rr(c, -s * .05, -s * .034, s * .112, s * .060, s * .026); fill_stroke(c, q('FF9AD5' if slippers else 'F4F1FF'), w * .42, ink); c.restore()
    line(c, [(hip[0], hip[1] - s * .01), (sh[0], sh[1] + s * .06)], s * .20, ink); line(c, [(hip[0], hip[1] - s * .01), (sh[0], sh[1] + s * .06)], s * .155, q(VEST)); [line(c, [(lerp(hip[0], sh[0], v) - s * .07, lerp(hip[1], sh[1], v)), (lerp(hip[0], sh[0], v) + s * .07, lerp(hip[1], sh[1], v))], w * .22, ink, .55) for v in (.2, .55, .9)]
    kyle_head(c, hd[0], hd[1], r, t=t, lit=lit, **f); arm(hands[1]); return dict(head=hd, r=r, hand=(sh[0] + hands[1][0] * s, sh[1] + hands[1][1] * s))
def guest16(c, x, y, r, i=0, look=(0, 0), t=0.0, blink=0.0, blow=0.0, lit=1.0, mouth='o', hatc=None, body=True):
    """Four friends. They have nothing to say, they only stare. blow: how far the paper tongue is rolled out."""
    SK, HA, TO, HT = (('A9694A', '3A2430', 'FF6F91', '5CE0C0'), ('F0C6A5', '7A4C35', '3F8F7A', 'FFC23D'), ('F6D3B8', 'DADDEB', 'B58BE0', 'FF9AD5'), ('F8CDAE', 'D9622E', '4B8FE0', 'FF5A7A'))[i % 4]
    q = lambda v: mt(v, lit); ink = mink(lit); lw = .115; fs = lambda col, k=1.0: fill_stroke(c, q(col), lw * k, ink); c.save(); c.translate(x, y); c.scale(r, r); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); lx, ly = look[0] * .12, look[1] * .09
    if body: path(c, ('M', -1.22, 7), ('C', -1.30, 2.0, -1.05, 1.24, 0, 1.08), ('C', 1.05, 1.24, 1.30, 2.0, 1.22, 7), 'Z'); fs(TO); rrect_(c, -.62, .92, 1.24, .42, .20, q(mix(rgb(TO), INK, .2)), lw * .9, ink)
    if i % 4 == 0: [(c.new_path(), c.arc(math.cos(a) * .92, -.18 + math.sin(a) * .95, .36, 0, 2 * math.pi), fs(HA)) for a in [math.pi * (.90 + .24 * j) for j in range(6)] + [.25, math.pi - .25]]
    if i % 4 == 2: c.new_path(); c.arc(0, -1.16, .42, 0, 2 * math.pi); fs(HA)
    if i % 4 == 3: path(c, ('M', -.90, -.2), ('C', -1.10, .6, -1.05, 1.0, -.92, 1.3), ('L', .92, 1.3), ('C', 1.05, 1.0, 1.10, .6, .90, -.2), 'Z'); fs(HA)
    c.new_path(); c.arc(0, 0, .92, 0, 2 * math.pi); fs(SK); [(oval(c, k * .52 + lx * .4, .34, .15, .10), fillc(c, q('F0785A'), .40)) for k in (-1, 1)]
    if i % 4 == 1: path(c, ('M', -.90, .06), ('C', -.92, .92, -.45, 1.26, 0, 1.26), ('C', .45, 1.26, .92, .92, .90, .06), ('C', .62, .40, .36, .34, 0, .34), ('C', -.36, .34, -.62, .40, -.90, .06), 'Z'); fs(HA)
    path(c, ('M', -.90, -.18), ('C', -.94, -.80, -.50, -1.06, 0, -1.06), ('C', .50, -1.06, .94, -.80, .90, -.18), ('C', .60, -.62, .20, -.66, -.10, -.62), ('C', -.40, -.58, -.70, -.46, -.90, -.18), 'Z'); fs(HA)
    for k in (-1, 1):
        ex, ey = k * .34 + lx, -.06 + ly
        if blink > .5: line(c, [(ex - .13, ey), (ex + .13, ey)], lw * .75, ink)
        else: oval(c, ex, ey, .16, .20); fill_stroke(c, q('FFFFFF'), lw * .55, ink); c.new_path(); c.arc(ex + lx * .6, ey + ly * .8, .078, 0, 2 * math.pi); fillc(c, INK)
        if i % 4 == 2: c.new_path(); c.arc(ex, ey, .27, 0, 2 * math.pi); c.set_source_rgb(*q('5A4A8A')); c.set_line_width(.06); c.stroke()
    if i % 4 == 2: line(c, [(-.07 + lx, -.08 + ly), (.07 + lx, -.08 + ly)], .06, q('5A4A8A'))
    oval(c, lx * 1.4, .20 + ly, .10, .085); fillc(c, q(mix(rgb(SK), rgb('C0603A'), .4)))
    if blow > .02:
        L_ = 1.5 * blow; rrect_(c, lx - .07, .46, .14 + L_, .20, .08, q('FFC23D'), lw * .6, ink); [line(c, [(lx + .1 + v * L_, .48), (lx + .1 + v * L_, .64)], .05, q('FF5A7A')) for v in (.2, .45, .7, .95)]; c.new_path(); c.arc(lx + .10 + L_, .60, .13 * (1.3 - blow) + .05, 0, 2 * math.pi); fill_stroke(c, q('FFC23D'), lw * .6, ink)
    elif mouth == 'o': oval(c, lx, .52 + ly, .10, .13); fs('5A1C2C', .6)
    else: c.new_path(); c.arc(lx, .40 + ly, .18, .2 * math.pi, .8 * math.pi); c.set_source_rgb(*ink); c.set_line_width(lw * .75); c.stroke()
    hat16(c, -.10 + .2 * (i % 2), -.92, .80, (-.14, .12, -.06, .2)[i % 4], hatc or HT, 'FFF6E9', lit); c.restore()

def back16(c, x, y, r, i=0, lit=1.0, t=0.0):
    """The same people from behind: hair and a hat. 4 is Kyle."""
    HA, TO, HT = (('3A2430', 'FF6F91', '5CE0C0'), ('7A4C35', '3F8F7A', 'FFC23D'), ('DADDEB', 'B58BE0', 'FF9AD5'), ('D9622E', '4B8FE0', 'FF5A7A'), (HAIRK, VEST, 'FF9AD5'))[i]; q = lambda v: mt(v, lit); ink = mink(lit); path(c, ('M', x - r * 1.24, y + r * 7), ('C', x - r * 1.3, y + r * 2, x - r * 1.05, y + r * 1.2, x, y + r * 1.05), ('C', x + r * 1.05, y + r * 1.2, x + r * 1.3, y + r * 2, x + r * 1.24, y + r * 7), 'Z'); fill_stroke(c, q(TO), r * .115, ink)
    if i == 0: [(c.new_path(), c.arc(x + math.cos(a) * r * .72, y - r * .1 + math.sin(a) * r * .72, r * .46, 0, 2 * math.pi), fill_stroke(c, q(HA), r * .10, ink)) for a in [2 * math.pi * j / 8 for j in range(8)]]
    if i in (3, 4): path(c, ('M', x - r * .98, y - r * .1), ('C', x - r * 1.1, y + r * .7, x - r * 1.06, y + r * 1.1, x - r * .94, y + r * 1.36), ('L', x + r * .94, y + r * 1.36), ('C', x + r * 1.06, y + r * 1.1, x + r * 1.1, y + r * .7, x + r * .98, y - r * .1), 'Z'); fill_stroke(c, q(HA), r * .115, ink)
    c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); fillc(c, q(HA)) if i in (0, 3, 4) else fill_stroke(c, q(HA), r * .115, ink)
    if i in (3, 4): c.new_path(); c.arc(x, y, r, .92 * math.pi, 2.08 * math.pi); c.set_source_rgb(*ink); c.set_line_width(r * .115); c.stroke()
    if i == 2: c.new_path(); c.arc(x, y - r * .30, r * .44, 0, 2 * math.pi); fill_stroke(c, q(mix(rgb(HA), INK, .08)), r * .10, ink)
    hat16(c, x + r * .08 * (-1) ** i, y - r * .90, r * .86, .14 * (-1) ** i, HT, 'FFF6E9', lit)

# ---------------- things ----------------
def lighter16(c, x, y, s, on=1.0, t=0.0, rot=0.0, col='FF6438', lit=1.0):
    """x, y: its middle; s: height."""
    q = lambda v: mt(v, lit); ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); rrect_(c, -.19, -.22, .38, .72, .07, q(col), .05, ink); c.rectangle(-.13, -.10, .09, .50); fillc(c, (1, 1, 1), .30); rrect_(c, -.17, -.40, .34, .20, .04, q('C9D0EE'), .05, ink); c.new_path(); c.arc(.10, -.43, .075, 0, 2 * math.pi); fill_stroke(c, q('6C7392'), .04, ink)
    if on > .02: flame16(c, -.06, -.42, .50 * on, t)
    c.restore()
def flame16(c, x, y, s, t=0.0, blue=0.0, a=1.0):
    """x, y: where it starts; s: height."""
    f = 1 + .07 * math.sin(t * 31) + .05 * math.sin(t * 47 + 1); w = .30 * s * (1 + .06 * math.sin(t * 39)); bx = .05 * s * math.sin(t * 17); glow(c, x, y - s * .45, s * 1.9, rgb('FFB347'), .55 * a)
    for k, col in ((1.0, 'FF8A2E'), (.72, 'FFC23D'), (.42, 'FFF6D0')): path(c, ('M', x, y), ('C', x - w * k * 1.1, y - s * .16 * k, x - w * k * .8, y - s * .50 * k, x + bx * k, y - s * f * k), ('C', x + w * k * .8, y - s * .50 * k, x + w * k * 1.1, y - s * .16 * k, x, y), 'Z'); fillc(c, col, a)
def sparkler16(c, x, y, s, t=0.0, rot=0.0, on=1.0, left=1.0):
    """x, y: the end he holds; s: length. on: how much it sparks."""
    c.save(); c.translate(x, y); c.rotate(rot); line(c, [(0, 0), (0, -s)], s * .030, INK); line(c, [(0, 0), (0, -s)], s * .014, rgb('B9C0DC')); line(c, [(0, -s * .42), (0, -s)], s * .050, rgb('3A3A52')); hy = -s * lerp(.45, 1.0, left)
    if on > .02:
        R = random.Random(int(t * 24)); glow(c, 0, hy, s * 1.15, rgb('FFD27A'), .75 * on); glow(c, 0, hy, s * .30, (1, 1, .95), on)
        for i in range(30):
            a, L_ = R.uniform(0, 6.283), s * R.uniform(.12, .52) * on; x1, y1 = math.cos(a) * L_, hy + math.sin(a) * L_; line(c, [(math.cos(a) * L_ * .35, hy + math.sin(a) * L_ * .35), (x1, y1)], s * .014, rgb(('FFF7DA', 'FFD25A', 'FF9A3D')[i % 3]), .95)
            if i % 3 == 0: [line(c, [(x1, y1), (x1 + math.cos(a + b) * s * .06, y1 + math.sin(a + b) * s * .06)], s * .010, rgb('FFF7DA'), .9) for b in (-.9, 0, .9)]
    c.restore()
def blowtorch16(c, x, y, s, t=0.0, rot=0.0, on=1.0, lit=1.0):
    """x, y: his grip; s: length of the can. The flame points along rot (0 = right)."""
    q = lambda v: mt(v, lit); ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); rrect_(c, -.20, -.14, .40, 1.0, .14, q('3F62D8'), .06, ink); rrect_(c, -.20, .20, .40, .26, .02, q('FFC23D'), .045, ink); rrect_(c, -.12, -.32, .24, .20, .05, q('C9D0EE'), .05, ink); line(c, [(0, -.30), (.10, -.46), (.52, -.46)], .15, ink); line(c, [(0, -.30), (.10, -.46), (.52, -.46)], .075, q('E0B25A'))
    if on > .02:
        f = 1 + .05 * math.sin(t * 53); glow(c, .95, -.46, 1.0, rgb('6FB4FF'), .7 * on)
        for L_, w, col in ((1.15, .17, '4C8DFF'), (.80, .12, '9CD0FF'), (.46, .075, 'FFFFFF')): path(c, ('M', .52, -.46 - w), ('C', .52 + L_ * .4, -.46 - w * 1.2, .52 + L_ * .8 * f, -.46 - w * .3, .52 + L_ * f * on, -.46), ('C', .52 + L_ * .8 * f, -.46 + w * .3, .52 + L_ * .4, -.46 + w * 1.2, .52, -.46 + w), 'Z'); fillc(c, col, .92 * on)
    c.restore()
def eggtimer16(c, x, y, s, left=20.0, t=0.0, ringing=0.0, lit=1.0):
    """x, y: ground; s: height. left: minutes to go."""
    q = lambda v: mt(v, lit); ink = mink(lit); c.save(); c.translate(x + ringing * s * .022 * math.sin(t * 90), y); c.rotate(ringing * .05 * math.sin(t * 71)); c.scale(s, s); path(c, ('M', 0, -1.0), ('C', .30, -1.0, .46, -.62, .46, -.38), ('C', .46, -.14, .28, 0, 0, 0), ('C', -.28, 0, -.46, -.14, -.46, -.38), ('C', -.46, -.62, -.30, -1.0, 0, -1.0), 'Z'); fill_stroke(c, q('FFF6E9'), .045, ink); c.save(); path(c, ('M', 0, -1.0), ('C', .30, -1.0, .46, -.62, .46, -.38), ('C', .46, -.14, .28, 0, 0, 0), ('C', -.28, 0, -.46, -.14, -.46, -.38), ('C', -.46, -.62, -.30, -1.0, 0, -1.0), 'Z'); c.clip(); c.rectangle(-1, -.17, 2, 1); fillc(c, q('E8384F')); oval(c, -.22, -.74, .06, .13, .5); fillc(c, (1, 1, 1), .9); c.restore(); line(c, [(-.44, -.17), (.44, -.17)], .035, ink)
    c.new_path(); c.arc(0, -.46, .29, 0, 2 * math.pi); fill_stroke(c, q('FFFFFF'), .035, ink)
    for m in (0, 5, 10, 15): a = -math.pi / 2 + 2 * math.pi * m / 20; text(c, str(m or 20), .205 * math.cos(a), -.46 + .205 * math.sin(a) + .032, .092, ink)
    a = -math.pi / 2 + 2 * math.pi * left / 20; c.new_path(); c.move_to(0, -.46); c.arc(0, -.46, .125, -math.pi / 2, a) if left > .02 else None; c.close_path(); fillc(c, q('E8384F'), .85); line(c, [(0, -.46), (.15 * math.cos(a), -.46 + .15 * math.sin(a))], .030, ink); c.new_path(); c.arc(0, -.46, .035, 0, 2 * math.pi); fillc(c, ink)
    if ringing > .1: [line(c, [(k * (.54 + .07 * i), -.86 + .10 * i), (k * (.64 + .07 * i), -.95 + .06 * i)], .035, rgb('FFC23D')) for k in (-1, 1) for i in range(3)]
    c.restore()
def bucket16(c, x, y, s, t=0.0, fn=None, lit=1.0, ice=0.0, water=1.0, quilt=0.0, rot=0.0, hy=.74, slosh=0.0, col='4DA3E8', handle=1.0):
    """A bucket of water. x, y: ground under its middle; s: width at the top, hy: its height in s. fn(c) draws who stands in it. quilt: his blanket round it."""
    q = lambda v: mt(v, lit); ink = mink(lit); lw = s * .040; c.save(); c.translate(x, y); c.rotate(rot); yt = -s * hy; ry = s * .115; wl = yt + s * .055 + slosh * s * .015 * math.sin(t * 9)
    if handle > .5: c.new_path(); c.save(); c.translate(0, yt); c.scale(1, .60); c.arc(0, 0, s * .52, math.pi, 2 * math.pi); c.restore(); c.set_source_rgb(*ink); c.set_line_width(lw * 1.5); c.stroke_preserve(); c.set_source_rgb(*q('C9D0EE')); c.set_line_width(lw * .7); c.stroke()
    oval(c, 0, yt, s * .5, ry); fill_stroke(c, q(mix(rgb(col), INK, .45)), lw, ink); c.save(); oval(c, 0, yt, s * .5 - lw / 2, ry - lw / 2); c.clip(); oval(c, 0, wl, s * .485, ry * .92); lgrad(c, 0, wl - ry, 0, wl + ry, ((0, q(mix(rgb('2C63B8'), rgb('CFE6FF'), ice)), 1), (1, q(mix(rgb('5FA9F0'), rgb('F2F9FF'), ice)), 1))); c.fill(); c.restore()
    if fn:      # everything below the water is seen through it, dim and blue
        c.save(); c.new_path(); c.move_to(-s * 3, -s * 8); c.line_to(s * 3, -s * 8); c.line_to(s * 3, wl); c.line_to(s * .49, wl); c.save(); c.translate(0, wl); c.scale(s * .49, ry * .55); c.arc(0, 0, 1, 0, math.pi); c.restore(); c.line_to(-s * 3, wl); c.close_path(); c.clip(); fn(c); c.restore(); c.new_path(); c.save(); c.translate(0, wl); c.scale(s * .30, ry * .50); c.arc(0, 0, 1, .12, math.pi - .12); c.restore(); c.set_source_rgba(1, 1, 1, .65); c.set_line_width(lw * .5); c.stroke()
    P = [('M', -s * .5, yt), ('C', -s * .5, yt + ry * 1.36, s * .5, yt + ry * 1.36, s * .5, yt), ('L', s * .385, -s * .02), ('C', s * .3, s * .055, -s * .3, s * .055, -s * .385, -s * .02), 'Z']; path(c, *P); fill_stroke(c, q(col), lw, ink); c.save(); path(c, *P); c.clip(); lgrad(c, -s * .5, 0, s * .5, 0, ((0, (1, 1, 1), 0), (.18, (1, 1, 1), .36), (.32, (1, 1, 1), 0), (.7, INK, 0), (1, INK, .30))); c.paint()
    for v in (.30, .80): c.new_path(); c.move_to(-s * .6, yt + s * hy * v); c.curve_to(-s * .3, yt + s * hy * v + ry * .9, s * .3, yt + s * hy * v + ry * .9, s * .6, yt + s * hy * v); c.set_source_rgba(*ink, .5); c.set_line_width(lw * .55); c.stroke()
    c.restore()
    if ice > .05: [(poly(c, [(s * v - s * .028, yt + ry * 1.02 * math.sqrt(max(0, 1 - (2 * v) ** 2)) - 2), (s * v + s * .028, yt + ry * 1.02 * math.sqrt(max(0, 1 - (2 * v) ** 2)) - 2), (s * v, yt + ry * math.sqrt(max(0, 1 - (2 * v) ** 2)) + s * (.09 + .10 * ((i * 7) % 5) / 4) * ice)]), fillc(c, 'EAF5FF', .95)) for i, v in enumerate((-.42, -.31, -.20, -.07, .06, .17, .29, .41))]
    if quilt > .02:      # patches in every colour he owns
        k = quilt; Q = [('M', -s * .56, yt + s * .10), ('C', -s * .30, yt + s * .26, s * .30, yt + s * .26, s * .56, yt + s * .10), ('C', s * .60, yt + s * .34, s * .58, -s * .10, s * .66, s * .03), ('C', s * .30, s * .10, -s * .30, s * .10, -s * .66, s * .03), ('C', -s * .58, -s * .10, -s * .60, yt + s * .34, -s * .56, yt + s * .10), 'Z']; path(c, *Q); c.save(); c.clip(); cols = ('FF6438', 'FFC23D', '2BB5A8', 'F2578A', '8FA0FF', 'FFF6E9')
        for i in range(7):
            for j in range(5): c.rectangle(-s * .70 + i * s * .20, yt + s * .02 + j * s * .19 + 8 * math.sin(i), s * .20, s * .19); fillc(c, q(cols[(i * 2 + j * 3) % 6])); c.rectangle(-s * .70 + i * s * .20, yt + s * .02 + j * s * .19 + 8 * math.sin(i), s * .20, s * .19); c.set_source_rgba(*ink, .55); c.set_line_width(lw * .4); c.set_dash([s * .028, s * .022]); c.stroke(); c.set_dash([])
        c.restore(); path(c, *Q); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
        c.save(); c.translate(s * .02, yt + s * .22); [(c.save(), c.rotate(b), path(c, ('M', 0, 0), ('C', s * .06, s * .05, s * .20, s * .06, s * .22, -s * .02), ('C', s * .20, -s * .09, s * .06, -s * .06, 0, 0), 'Z'), fill_stroke(c, q('F2578A'), lw * .8, ink), c.restore()) for b in (.35, math.pi - .35)]; c.new_path(); c.arc(0, 0, s * .055, 0, 2 * math.pi); fill_stroke(c, q('F2578A'), lw * .8, ink); c.restore()
    c.restore()
def shovel16(c, x, y, L_, rot=0.0, lit=1.0, w=.17, load=None):
    """A long snow shovel. x, y: the blade; it runs L_ to the left at rot = 0. load(c): who lies on it."""
    q = lambda v: mt(v, lit); ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); line(c, [(-L_, 0), (-L_ * w, 0)], L_ * .034, ink); line(c, [(-L_, 0), (-L_ * w, 0)], L_ * .018, q('C98B52')); rrect_(c, -L_ - L_ * .05, -L_ * .05, L_ * .055, L_ * .10, L_ * .02, q('FF6438'), L_ * .012, ink)
    if load: load(c)
    path(c, ('M', -L_ * w * 1.05, -L_ * .005), ('C', -L_ * w * .7, L_ * .055, L_ * w * .7, L_ * .065, L_ * w * 1.15, -L_ * .012), ('L', L_ * w * 1.10, L_ * .020), ('C', L_ * w * .7, L_ * .10, -L_ * w * .7, L_ * .09, -L_ * w * 1.05, L_ * .025), 'Z'); fill_stroke(c, q('B9C6E8'), L_ * .012, ink); c.restore()
def shovel_up16(c, x, y, s, rot=0.0, lit=1.0):
    """The same shovel from the front, held like a spear. x, y: his grip; s: its whole length."""
    q = lambda v: mt(v, lit); ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); line(c, [(0, .46), (0, -.24)], .050, ink); line(c, [(0, .46), (0, -.24)], .026, q('C98B52')); path(c, ('M', -.085, .52), ('L', -.045, .44), ('L', .045, .44), ('L', .085, .52), 'Z'); fill_stroke(c, q('FF6438'), .022, ink); P = [('M', -.05, -.20), ('C', -.12, -.20, -.19, -.24, -.20, -.30), ('L', -.215, -.56), ('C', -.10, -.60, .10, -.60, .215, -.56), ('L', .20, -.30), ('C', .19, -.24, .12, -.20, .05, -.20), 'Z']; path(c, *P); fill_stroke(c, q('B9C6E8'), .024, ink); [line(c, [(dx, -.29), (dx * 1.08, -.52)], .014, q('7F8DB8')) for dx in (-.11, 0, .11)]; path(c, ('M', -.215, -.56), ('C', -.10, -.60, .10, -.60, .215, -.56), ('L', .212, -.525), ('C', .10, -.565, -.10, -.565, -.212, -.525), 'Z'); fillc(c, q('EEF3FF')); c.restore()
def dip16(c, x, y, s, lit=1.0, t=0.0):
    """Onion dip. x, y: table; s: width of the bowl."""
    q = lambda v: mt(v, lit); ink = mink(lit); c.save(); c.translate(x, y); c.scale(s, s)
    for i, (dx, a) in enumerate(((-.30, -.5), (-.10, -.2), (.12, .15), (.33, .5))): c.save(); c.translate(dx, -.50); c.rotate(a); path(c, ('M', -.15, 0), ('C', -.17, -.24, .17, -.24, .15, 0), ('C', .06, .06, -.06, .06, -.15, 0), 'Z'); fill_stroke(c, q('F4C45A'), .035, ink); c.restore()
    oval(c, 0, -.42, .5, .13); fill_stroke(c, q('F7F2DC'), .04, ink); [(oval(c, dx, -.43 + dy, .035, .016, a), fillc(c, q('5FAE4E'))) for dx, dy, a in ((-.25, .02, .3), (.05, -.03, -.4), (.26, .03, .6), (-.05, .05, 0))]; path(c, ('M', -.5, -.42), ('C', -.46, -.10, -.26, 0, 0, 0), ('C', .26, 0, .46, -.10, .5, -.42), ('C', .3, -.26, -.3, -.26, -.5, -.42), 'Z'); fill_stroke(c, q('F2578A'), .04, ink); c.restore()
def stink16(c, x, y, r, t, a=1.0, n=7):
    """What comes with it."""
    for i in range(n): v = (t * .55 + i / n) % 1; b = i * 2.4; puff(c, x + math.cos(b) * r * (.2 + .9 * v), y + math.sin(b) * r * (.2 + .7 * v), r * (.24 + .34 * v), rgb('9BD85A'), .34 * a * math.sin(math.pi * v))
    for i in range(3): X = x + (i - 1) * r * .55; line(c, [(X + r * .10 * math.sin(j * 1.1 + t * 5 + i), y - r * .2 + j * r * .11) for j in range(9)], r * .055, rgb('B8EE6A'), .75 * a)
def thermo16(c, x, y, s, f=11, t=0.0, lit=1.0):
    """A round window thermometer. s: width."""
    c.save(); c.translate(x, y); c.scale(s, s); c.new_path(); c.arc(0, 0, .5, 0, 2 * math.pi); fill_stroke(c, PAPER, .05); [line(c, [(math.cos(a) * .40, math.sin(a) * .40), (math.cos(a) * .45, math.sin(a) * .45)], .018, INK) for a in [math.pi * (.75 + 1.5 * i / 12) for i in range(13)]]; c.new_path(); c.arc(0, 0, .36, math.pi * .75, math.pi * 1.2); c.set_source_rgb(*rgb('4C8DFF')); c.set_line_width(.05); c.stroke(); c.new_path(); c.arc(0, 0, .36, math.pi * 1.2, math.pi * 2.25); c.set_source_rgb(*rgb('FF6438')); c.set_line_width(.05); c.stroke(); a = math.pi * (.75 + 1.5 * clamp((f + 20) / 140)); line(c, [(0, 0), (math.cos(a) * .32, math.sin(a) * .32)], .035, rgb('E8384F')); c.new_path(); c.arc(0, 0, .045, 0, 2 * math.pi); fillc(c, INK); text(c, f'{int(round(f))}\u00b0F', 0, .30, .19, INK); c.restore()
def splat16(c, x, y, u, s=1.0, seed=3):
    """A snowball that has just arrived. u: seconds since."""
    if u < 0 or u > .8: return
    k = out_cubic(u / .22); R = random.Random(seed)
    for i in range(16): a = R.uniform(0, 6.283); d = R.uniform(60, 250) * s * k; r = R.uniform(12, 40) * s * (1 - ramp(u, .3, .8)); c.new_path(); c.arc(x + math.cos(a) * d, y + math.sin(a) * d + 260 * u * u * s, max(.1, r), 0, 2 * math.pi); fillc(c, 'F6F9FF')
def splash16(c, x, y, u, s=1.0, n=11, seed=5):
    """Water that gets out of the way. u: seconds since."""
    if u < 0 or u > .95: return
    k = u / .95; R = random.Random(seed)
    for i in range(n * 2): a = -math.pi / 2 + R.uniform(-1.05, 1.05); v = R.uniform(420, 980) * s; px, py = x + math.cos(a) * v * u, y + math.sin(a) * v * u + 1300 * s * u * u; r = R.uniform(9, 26) * s * (1 - .5 * k); oval(c, px, py, r * .8, r * 1.2, a + math.pi / 2); fillc(c, ('BFE4FF', '6FB4FF', 'FFFFFF')[i % 3], .95 * (1 - ramp(k, .7, 1)))
    if u < .4: h = 210 * s * math.sin(math.pi * u / .4); path(c, ('M', x - 150 * s, y), ('C', x - 130 * s, y - h * .5, x - 170 * s, y - h, x - 120 * s, y - h * 1.1), ('C', x - 60 * s, y - h * .4, x - 40 * s, y - h * .5, x, y - h * .8), ('C', x + 40 * s, y - h * .5, x + 60 * s, y - h * .4, x + 120 * s, y - h * 1.1), ('C', x + 170 * s, y - h, x + 130 * s, y - h * .5, x + 150 * s, y), 'Z'); fillc(c, '9CD0FF', .85)
def tally_sign(c, s, x, y, k=1.0, col=EMBER, size=66, rot=0.0, down=True):
    """A word in a pill with a small arrow, for names. k: how far it has popped in."""
    if k <= .05: return
    with Cam(c, max(.02, k), x, y, rot=rot):
        w = tw(s, size) + 84; rrect_(c, x - w / 2, y - 54, w, 104, 50, col, 11)
        if down: poly(c, [(x - 28, y + 45), (x + 28, y + 45), (x, y + 92)]); fill_stroke(c, col, 9); c.rectangle(x - 24, y + 30, 48, 18); fillc(c, col)
        text(c, s, x, y + size * .33, size, PAPER)

def goggles16(c, x, y, r, look=(0, 0), tilt=0.0):
    """Safety goggles, over his eyes. x, y, r: his head."""
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); lx, ly = look[0] * .13, look[1] * .10; path(c, ('M', -.98, -.10), ('L', -.60 + lx, -.14 + ly), ('L', -.60 + lx, .24 + ly), ('L', -.98, .18), 'Z'); fill_stroke(c, rgb('3A3F70'), .07); path(c, ('M', .98, -.10), ('L', .60 + lx, -.14 + ly), ('L', .60 + lx, .24 + ly), ('L', .98, .18), 'Z'); fill_stroke(c, rgb('3A3F70'), .07); rr(c, -.66 + lx, -.20 + ly, 1.32, .52, .22); c.set_source_rgba(.62, .92, 1, .42); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(.155); c.stroke_preserve(); c.set_source_rgb(*SUN); c.set_line_width(.070); c.stroke(); line(c, [(-.44 + lx, .02 + ly), (-.28 + lx, -.10 + ly)], .06, (1, 1, 1), .9); line(c, [(.20 + lx, .06 + ly), (.38 + lx, -.08 + ly)], .06, (1, 1, 1), .9); c.restore()
def title16(c, u, y=780):
    """The words of the channel, and one of them is different tonight."""
    k = out_back(u / .24, 1.7); g = cairo.LinearGradient(0, y - 20, 0, y + 180)
    for q, col in ((0, 'FFE79A'), (.45, 'FFC23D'), (1, 'FF6438')): g.add_color_stop_rgb(q, *rgb(col))
    with Cam(c, max(.02, k), CX, y, rot=-.03 * (1 - ease(u / .3))): text(c, 'CAN WE', CX, y - 220, 96, PAPER, stroke=14); text(c, 'MAKE IT TO', CX, y - 60, 158, PAPER, stroke=20, track=2); text(c, 'MORNING?', CX, y + 125, 188, source=g, stroke=21, track=1)

# ---------------- up ----------------
def upward16(c, v, t=0.0):
    """From the yard to the moon in one long picture. v: 0 the ground, 1 the moon."""
    H_ = 9200; yy = v * (H_ - 1500); c.set_source_rgb(*rgb('070820')); c.paint(); c.save(); c.translate(0, yy)
    g = cairo.LinearGradient(0, H, 0, H - H_); [g.add_color_stop_rgb(p, *rgb(col)) for p, col in ((0, 'C4618F'), (.10, '6B3A92'), (.28, '2C1B66'), (.55, '0E1138'), (1, '05061A'))]; c.set_source(g); c.rectangle(-50, H - H_ - 400, W + 100, H_ + 500); c.fill(); R = random.Random(7)
    for _ in range(420): x, q = R.uniform(0, W), R.uniform(.12, 1.04); yq = H - q * H_; (c.new_path(), c.arc(x, yq, R.uniform(1.4, 4.2), 0, 2 * math.pi), fillc(c, (1, 1, 1), R.uniform(.3, .95))) if -60 < yq + yy < H + 60 else None
    for i, (x, q, s) in enumerate(((180, .115, 1.0), (860, .150, 1.2), (400, .200, 1.4), (980, .245, .9), (90, .270, 1.1))):      # clouds
        yq = H - q * H_
        if -300 < yq + yy < H + 300: c.push_group(); [(oval(c, x + dx * s, yq + dy * s, a * s, b * s), fillc(c, 'E8D6F4')) for dx, dy, a, b in ((-120, 10, 110, 50), (0, -20, 140, 74), (130, 8, 120, 52))]; c.pop_group_to_source(); c.paint_with_alpha(.5)
    yq = H - .315 * H_; c.save(); c.translate(520 + 60 * math.sin(t), yq); c.rotate(-.08); path(c, ('M', -190, 0), ('C', -170, -34, 130, -40, 190, -4), ('C', 160, 30, -150, 34, -190, 0), 'Z'); fill_stroke(c, PAPER, 9); poly(c, [(-20, 0), (-110, 96), (-60, 96), (60, 4)]); fill_stroke(c, rgb('C9D0EE'), 9); poly(c, [(-170, -10), (-210, -90), (-160, -90), (-110, -20)]); fill_stroke(c, EMBER, 9); [(c.new_path(), c.arc(-90 + 40 * i, -10, 9, 0, 2 * math.pi), fillc(c, INK)) for i in range(6)]; c.restore()
    yq = H - .56 * H_; c.save(); c.translate(700, yq); c.rotate(.5 + .2 * math.sin(t)); rrect_(c, -60, -44, 120, 88, 14, rgb('C9D0EE'), 9); [(rrect_(c, k * 160 - 80, -34, 160, 68, 6, rgb('3F62D8'), 8), [line(c, [(k * 160 - 80 + 40 * j, -34), (k * 160 - 80 + 40 * j, 34)], 5, INK) for j in (1, 2, 3)]) for k in (-1, 1)]; line(c, [(0, -44), (0, -96)], 9, INK); c.new_path(); c.arc(0, -104, 14, 0, 2 * math.pi); fill_stroke(c, EMBER, 7); c.restore()
    line(c, [(CX, H), (CX, H - H_ + 1150)], 10, SUN, .0); c.set_dash([46, 38], -t * 260); c.new_path(); c.move_to(CX, H); c.line_to(CX, H - H_ + 1290); c.set_source_rgba(*SUN, .85); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.set_dash([])
    my = H - H_ + 860; glow(c, CX, my, 900, rgb('BFC7FF'), .55); c.new_path(); c.arc(CX, my, 330, 0, 2 * math.pi); fillc(c, 'EEF0FF'); [(c.new_path(), c.arc(CX + dx * 330, my + dy * 330, w * 330, 0, 2 * math.pi), fillc(c, 'CDD2F4')) for dx, dy, w in ((-.36, -.24, .22), (.30, .26, .28), (.24, -.50, .13), (-.32, .46, .14), (.66, -.10, .10), (-.70, .16, .09))]; c.restore()
