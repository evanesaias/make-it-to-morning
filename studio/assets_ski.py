"""Set pieces for nights on a ski hill: the hill seen from the lift, the lift line from the side, a two-seat chair from the front, a nervous man in a trapper hat,
the view straight down, trail sign, lift hut inside and out, Liberty on a chairlift, a huddle of penguins, a frozen hand."""
from assets import *

RED, RED_D, STEEL, STEEL_D = rgb('E5484F'), rgb('A92C42'), rgb('CBD5EE'), rgb('8794C2')
PARKA, PARKA_D, YOKE = rgb('EDAE3C'), rgb('B9781F'), rgb('3B4784')
PLAID, PLAID_D, WOOL = rgb('D63E48'), rgb('741B30'), rgb('F6E7CD')
SKING, NOSEG, GINGER = rgb('F5C09B'), rgb('E98F79'), rgb('CB642F')
SNOW1, SNOW2 = rgb('F6F9FF'), rgb('B4C3F0')
PANT = rgb('3A3F70')
_ski = {}
def lgrad(c, x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(x0, y0, x1, y1); [g.add_color_stop_rgb(p, *(rgb(q) if isinstance(q, str) else q)) for p, q in stops]; c.set_source(g)
def soft(c, x, y, rx, ry, col, a=1.0):
    """A soft round patch of light or shadow."""
    c.save(); c.translate(x, y); c.scale(rx, ry); g = cairo.RadialGradient(0, 0, 0, 0, 0, 1); [g.add_color_stop_rgba(p, *col, a * q) for p, q in ((0, 1), (.4, .62), (1, 0))]; c.set_source(g); c.arc(0, 0, 1, 0, 2 * math.pi); c.fill(); c.restore()
def box(c, x, y, w, h, r, col, lw=14, ink=INK): rr(c, x, y, w, h, r); fill_stroke(c, col, lw, ink)
def cross_(c, x, y, s, k, a=1.0):
    """Big red cross. k: seconds since it landed."""
    if k > 0: q = max(.02, out_back(k / .2, 2)); [line(c, [(x - s * q, y - s * q * m), (x + s * q, y + s * q * m)], w * s, col, a) for w, col in ((.62, INK), (.36, rgb('F0283C'))) for m in (1, -1)]
def tick_(c, x, y, s, k):
    if k > 0: q = max(.02, out_back(k / .22, 2.2)); c.arc(x, y, s * q, 0, 2 * math.pi); fill_stroke(c, rgb('39C46D'), s * .19); line(c, [(x - s * .45 * q, y + s * .04), (x - s * .12 * q, y + s * .38 * q), (x + s * .48 * q, y - s * .36 * q)], s * .27 * q, PAPER)
def shake(t, t0, a=14, d=7, f=48): return a * math.exp(-(t - t0) * d) * math.cos((t - t0) * f) if t >= t0 else 0.0

# ---------- the hill ----------
TODS = {
 'night': dict(sky=['040820', '0F1D50', '3350A4'], pk='33479A', sn='A9BCF2', far='1D2C6C', near='0C1539', tsnow='7F95DA', g=('A7BBF2', '6379CB', '273A86'), town=1.0),
 'dawn':  dict(sky=['4457B4', 'B26BB4', 'FF9168', 'FFDF9E'], pk='8E66AC', sn='FFE4D2', far='8B5F9C', near='4B3672', tsnow='F6CFCB', g=('FFF1DF', 'F0C6CE', 'A985BF'), town=.25),
}
def snowpine(c, x, y, s, col, sn, seed=0):
    """Pine with snow lying on its branches. x,y: ground; s: height."""
    pine(c, x, y, s, col, seed); R = random.Random(seed + 50)
    for i in range(6):
        v = (i + .7) / 6.4; w = s * (.03 + .185 * v ** .9) * R.uniform(.9, 1.08); yy = y - s + s * .84 * v
        for sd in (-1, 1):
            c.new_path(); c.move_to(x + sd * w * .06, yy - s * .070); c.curve_to(x + sd * w * .5, yy - s * .060, x + sd * w * .95, yy - s * .010, x + sd * w * 1.02, yy + s * .022); c.curve_to(x + sd * w * .72, yy + s * .016, x + sd * w * .55, yy - s * .012, x + sd * w * .34, yy - s * .010); c.curve_to(x + sd * w * .22, yy - s * .018, x + sd * w * .12, yy - s * .036, x + sd * w * .06, yy - s * .070); c.close_path(); fillc(c, sn, .92)
    c.new_path(); c.move_to(x, y - s * 1.02); c.line_to(x + s * .030, y - s * .90); c.line_to(x - s * .030, y - s * .90); c.close_path(); fillc(c, sn)
HZS, VX = 600, 650        # horizon and vanishing point of the hill
LAMPS = [(v, sd) for v in (.035, .085, .17, .32, .58, .95) for sd in (-1, 1)]
def lamp_at(v, sd): return VX + sd * (34 + 575 * v), HZS + 14 + 860 * v ** 1.15, HZS - 8 - 96 * v, .06 + .62 * v      # x, foot, head, size
def hill(tod='night', w=1300, h=H):
    """Looking down the hill from the lift: base at the vanishing point, pines, lamp posts (dark), towers of the lift. Cached; blit at -110."""
    key = ('hill', tod)
    if key in _ski: return _ski[key]
    P = TODS[tod]; s, c = surface(w, h); R = random.Random(8); n = len(P['sky']); vgrad(c, [(i / (n - 1), q) for i, q in enumerate(P['sky'])], 0, HZS + 10, w, h)
    if tod == 'night':
        for _ in range(210): c.arc(R.uniform(0, w), R.uniform(0, HZS - 90), R.uniform(1, 2.9), 0, 2 * math.pi); fillc(c, (1, 1, 1), R.uniform(.25, .95))
    for px, py, pw in ((120, 400, 420), (520, 340, 470), (930, 380, 430), (1250, 330, 400)):
        P1 = [(px - pw, HZS + 20), (px - pw * .55, py + 150), (px - pw * .34, py + 96), (px, py), (px + pw * .20, py + 74), (px + pw * .36, py + 60), (px + pw * .62, py + 150), (px + pw, HZS + 20)]; poly(c, P1); fillc(c, mix(rgb(P['pk']), rgb(P['sky'][-1]), .22))
        poly(c, [(px - pw * .34, py + 96), (px, py), (px + pw * .20, py + 74), (px + pw * .36, py + 60), (px + pw * .30, py + 110), (px + pw * .16, py + 100), (px + pw * .05, py + 150), (px - pw * .07, py + 92), (px - pw * .20, py + 140)]); fillc(c, P['sn'], .85); poly(c, [(px, py), (px + pw * .20, py + 74), (px + pw * .62, py + 150), (px + pw, HZS + 20), (px + pw * .10, HZS + 20), (px + pw * .08, py + 120)]); fillc(c, INK, .13)
    # valley with a town far away
    c.rectangle(0, HZS - 46, w, 80); lgrad(c, 0, HZS - 46, 0, HZS + 30, ((0, mix(rgb(P['far']), rgb(P['pk']), .55)), (1, P['far']))); c.fill()
    for _ in range(150):
        x = R.gauss(330, 170) if R.random() < .55 else R.uniform(0, w); y = HZS - 34 + 44 * R.random(); b = P['town'] * R.uniform(.3, 1); q = R.uniform(1.2, 2.6)
        if b > .3: glow(c, x, y, q * 5, SUN, .30 * b)
        c.arc(x, y, q, 0, 2 * math.pi); fillc(c, (1, .88, .58), b)
    # the piste
    c.new_path(); c.move_to(VX - 34, HZS + 6); c.curve_to(VX - 150, HZS + 210, VX - 500, HZS + 560, VX - 1050, h + 40); c.line_to(VX + 1050, h + 40); c.curve_to(VX + 500, HZS + 560, VX + 150, HZS + 210, VX + 34, HZS + 6); c.close_path(); c.save(); c.rectangle(0, HZS + 6, w, h); lgrad(c, 0, HZS, 0, h, ((0, P['g'][1]), (1, P['g'][2]))); c.fill(); c.restore()
    c.new_path(); c.move_to(VX - 34, HZS + 6); c.curve_to(VX - 150, HZS + 210, VX - 500, HZS + 560, VX - 1050, h + 40); c.line_to(VX + 1050, h + 40); c.curve_to(VX + 500, HZS + 560, VX + 150, HZS + 210, VX + 34, HZS + 6); c.close_path(); lgrad(c, 0, HZS, 0, h, ((0, P['g'][0]), (.45, P['g'][1]), (1, P['g'][2]))); c.fill()
    for i in range(-9, 10): c.new_path(); c.move_to(VX + i * 3.2, HZS + 8); c.curve_to(VX + i * 16, HZS + 220, VX + i * 58, HZS + 600, VX + i * 122, h + 30); c.set_source_rgba(1, 1, 1, .13 if i % 2 else .05); c.set_line_width(5); c.stroke()
    for k, ph in ((1, .3), (-1, 1.4)):        # two sets of ski tracks winding down
        for off in (-9, 9): c.new_path(); [c.line_to(VX + k * 60 * v + (26 + 210 * v) * math.sin(7.5 / (v + .16) + ph) * v ** .4 + off * (.2 + 1.6 * v), HZS + 10 + (h - HZS) * v ** 1.15) for v in (j / 60 for j in range(61))]; c.set_source_rgba(*mix(rgb(P['g'][2]), INK, .2), .34); c.set_line_width(5); c.stroke()
    for i in range(34):        # forest on both sides, far to near
        v = (i / 33) ** 1.25
        for sd in (-1, 1): x = VX + sd * (56 + 660 * v + R.uniform(0, 60 + 120 * v)); y = HZS + 18 + 900 * v ** 1.15 + R.uniform(-6, 6); snowpine(c, x, y, 44 + 640 * v * R.uniform(.75, 1.05), mix(rgb(P['far']), rgb(P['near']), clamp(v * 1.5)), mix(rgb(P['tsnow']), rgb(P['near']), .12 + .22 * v), i * 2 + (sd > 0))
    for v, sd in LAMPS: x, yf, yh, z = lamp_at(v, sd); lamp_post(c, x, yf, yh, z, sd, tod)
    for v in (.05, .13, .30): tower(c, VX + 20 + 150 * v, HZS + 12 + 800 * v ** 1.15, HZS - 60 - 560 * v, .10 + .95 * v, mix(STEEL_D, rgb(P['far']), .55 - .9 * v))
    _ski[key] = s; return s
def lamp_post(c, x, yf, yh, z, sd, tod):
    """Floodlight on a pole. The light itself is drawn live."""
    line(c, [(x, yf), (x, yh)], 26 * z + 3, INK); line(c, [(x, yf), (x, yh)], 11 * z + 1, STEEL_D)
    for i in (0, 1): c.save(); c.translate(x - sd * (18 + 46 * i) * z, yh + 6 * z); c.rotate(sd * .35); rr(c, -26 * z, -18 * z, 52 * z, 36 * z, 9 * z); fill_stroke(c, mix(STEEL_D, INK, .2), 9 * z + 1); c.restore()
    line(c, [(x + sd * 8 * z, yh), (x - sd * 78 * z, yh)], 15 * z + 1, INK)
def lamp_light(c, v, sd, on=1.0):
    """What one lamp adds to the hill: its heads, a halo and a warm pool on the snow."""
    if on <= .02: return
    x, yf, yh, z = lamp_at(v, sd); xx = x - sd * 40 * z; soft(c, x - sd * 210 * (v + .05), yf + 20 * v, 80 + 520 * v, 14 + 170 * v, (1, .88, .60), .50 * on)
    c.new_path(); c.move_to(xx, yh); c.line_to(x - sd * (380 * v + 40), yf + 60 * v); c.line_to(x + sd * 60 * v, yf + 30 * v); c.close_path(); g = cairo.LinearGradient(0, yh, 0, yf); g.add_color_stop_rgba(0, 1, .92, .70, .34 * on); g.add_color_stop_rgba(1, 1, .92, .70, 0); c.set_source(g); c.fill(); glow(c, xx, yh + 8 * z, 40 + 330 * z, rgb('FFDFA0'), .85 * on)
    for i in (0, 1): oval(c, x - sd * (18 + 46 * i) * z, yh + 14 * z, 22 * z + 1.5, 13 * z + 1.2, sd * .35); fillc(c, (1, 1, .94), on)
def tower(c, x, yf, yt, z, col=STEEL_D):
    """Lift tower with a cross-arm and wheels."""
    line(c, [(x, yf), (x, yt)], 60 * z, INK); line(c, [(x, yf), (x, yt)], 36 * z, col); line(c, [(x - 190 * z, yt), (x + 190 * z, yt)], 50 * z, INK); line(c, [(x - 184 * z, yt), (x + 184 * z, yt)], 28 * z, col)
    for sd in (-1, 1): [(c.arc(x + sd * (190 + dx) * z, yt + 30 * z, 24 * z, 0, 2 * math.pi), fill_stroke(c, mix(col, (1, 1, 1), .3), 10 * z)) for dx in (-34, 34)]
def base(c, x, y, s, lit=1.0, tod='night'):
    """Lodge and lift hut at the bottom, small. x,y: ground; s: width."""
    k = s / 1000; c.save(); c.translate(x, y); c.scale(k, k); lw = 26; q = lambda v: mix(v, rgb('141A46'), .42 if tod == 'night' else .06)
    if lit > .02: glow(c, -160, -170, 760, SUN, .62 * lit)
    box(c, -480, -250, 560, 250, 10, q(rgb('8A4B3E')), lw); poly(c, [(-540, -240), (-200, -470), (140, -240)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, q(SNOW1), lw)
    for i in range(4): box(c, -440 + i * 130, -190, 88, 90, 8, mix(q(rgb('39406E')), rgb('FFD98A'), lit), 16)
    box(c, 220, -240, 230, 240, 10, q(rgb('C23B45')), lw); poly(c, [(190, -230), (335, -330), (480, -230)]); fill_stroke(c, q(SNOW1), lw); box(c, 262, -196, 146, 100, 8, mix(q(rgb('39406E')), rgb('FFE7A8'), lit), 16); c.restore()

# ---------- the chair from the front ----------
GRIP = -1080
def chair_behind(c, num='13', moon_=0.0):
    """Everything behind the riders. Origin: middle of the seat; the grip on the cable is at y = GRIP."""
    def bail(): c.new_path(); c.move_to(-452, -20); c.line_to(-452, -700); c.curve_to(-452, -880, -300, -950, 0, -950); c.curve_to(300, -950, 452, -880, 452, -700); c.line_to(452, -20)
    line(c, [(0, -950), (0, GRIP)], 62, INK); line(c, [(0, -950), (0, GRIP)], 34, STEEL); box(c, -74, GRIP - 34, 148, 74, 24, STEEL_D, 15)
    c.set_line_cap(cairo.LINE_CAP_ROUND); bail(); c.set_source_rgb(*INK); c.set_line_width(64); c.stroke(); bail(); c.set_source_rgb(*STEEL); c.set_line_width(36); c.stroke(); bail(); c.set_source_rgba(1, 1, 1, .5); c.set_line_width(8); c.stroke()
    box(c, -432, -420, 864, 330, 58, RED, 19); [line(c, [(-396, -340 + 74 * i), (396, -340 + 74 * i)], 11, RED_D) for i in range(4)]
    if num: c.arc(0, -905, 66, 0, 2 * math.pi); fill_stroke(c, PAPER, 15); text(c, num, 0, -880, 72, INK)
def chair_seat(c): box(c, -452, -108, 904, 112, 50, mix(RED, INK, .10), 19); line(c, [(-410, -70), (410, -70)], 12, mix(RED, (1, 1, 1), .35))
def chair_bar(c, up=0.0):
    """Safety bar over their laps, with a foot rest."""
    y = -196
    for w, q in ((50, INK), (25, STEEL)): line(c, [(-452, -330), (-430, y), (430, y), (452, -330)], w, q)
    for w, q in ((46, INK), (22, STEEL)): line(c, [(0, y + 10), (0, 300)], w, q); line(c, [(-300, 312), (300, 312)], w, q)
    box(c, -118, y - 40, 236, 82, 40, rgb('2F3668'), 13); text(c, 'LIFT 13', 0, y + 15, 44, SUN)
def fist(c, x, y, r, col=EMBER):
    """Mitten closed round the bar."""
    rr(c, x - r * .34, y - r * .30, r * .68, r * .60, r * .26); fill_stroke(c, col, r * .10); c.new_path(); c.move_to(x - r * .16, y - r * .06); c.curve_to(x - r * .05, y + r * .06, x + r * .10, y + r * .04, x + r * .18, y - r * .06); c.set_source_rgb(*mix(col, INK, .4)); c.set_line_width(r * .06); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
def ski_front(c, x, y, L_, w, col, rot=0.0):
    """A ski pointing at us: heel at x,y, tip below."""
    c.save(); c.translate(x, y); c.rotate(rot); c.new_path(); c.move_to(-w * .42, -20); c.curve_to(-w * .5, L_ * .5, -w * .62, L_ * .74, -w * .5, L_ * .86); c.curve_to(-w * .3, L_ * 1.02, w * .3, L_ * 1.02, w * .5, L_ * .86); c.curve_to(w * .62, L_ * .74, w * .5, L_ * .5, w * .42, -20); c.close_path(); fill_stroke(c, col, 14); line(c, [(0, L_ * .16), (0, L_ * .80)], w * .20, mix(col, (1, 1, 1), .55)); c.restore()
def leg_front(c, x, k=0.0, pants=PANT, boot=EMBER, ski=None, seed=0):
    """Knee over the edge of the seat, shin and boot hanging down. k: 0 hanging, 1 kicked up towards us."""
    L_ = lerp(300, 150, k); z = 1 + .28 * k; w = 116; c.save(); c.translate(x, 0)
    if ski: ski_front(c, 0, L_ - 20, lerp(330, 170, k), 74 * z, ski)
    for wd, q in ((w + 34, INK), (w, pants)): line(c, [(0, -96), (0, L_ - 60)], wd, q)
    c.new_path(); c.arc(0, -96, w * .44, math.pi * 1.1, math.pi * 1.9); c.set_source_rgba(1, 1, 1, .20); c.set_line_width(13); c.stroke()
    box(c, -76 * z, L_ - 96, 152 * z, 132 * z, 42, boot, 17); line(c, [(-56 * z, L_ - 96 + 92 * z), (56 * z, L_ - 96 + 92 * z)], 13, mix(boot, INK, .35)); [line(c, [(-34 * z, L_ - 66 + i * 26), (34 * z, L_ - 66 + i * 26)], 9, mix(boot, INK, .35)) for i in (0, 1)]; c.restore()
def heap(c, x, y, w, h, seed=1, col=SNOW1, lw=13):
    """Snow that has piled up on something. x,y: middle of the line it lies on."""
    if h < 6: return
    R = random.Random(seed); c.new_path(); c.move_to(x - w / 2, y); c.curve_to(x - w * .56, y - h * .7, x - w * .34, y - h * 1.02, x - w * .12, y - h * .92); c.curve_to(x + w * .06, y - h * 1.12, x + w * .34, y - h * 1.0, x + w * .42, y - h * .62); c.curve_to(x + w * .54, y - h * .5, x + w * .54, y - h * .1, x + w / 2, y); n = 5
    for i in range(n): a = x + w / 2 - w * i / n; b = a - w / n; d = min(h * .45, 26) * R.uniform(.4, 1); c.curve_to(a - w / n * .2, y + d, b + w / n * .2, y + d, b, y + (0 if i == n - 1 else 4))
    c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, col, lw); c.new_path(); c.move_to(x - w * .30, y - h * .66); c.curve_to(x - w * .1, y - h * .84, x + w * .1, y - h * .84, x + w * .24, y - h * .66); c.set_source_rgb(*SNOW2); c.set_line_width(max(5, h * .08)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()

# ---------- the man next to him ----------
def fluff(c, pts, q, lw, col=WOOL):
    """Fur trim: a row of soft bumps along pts."""
    for r_, cc in ((q + lw, INK), (q, col)): [(c.arc(x, y, r_, 0, 2 * math.pi), fillc(c, cc)) for x, y in pts]
def along(P, n):
    d = [0]
    for a, b in zip(P, P[1:]): d.append(d[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    out, k = [], 0
    for i in range(n):
        q = d[-1] * i / (n - 1)
        while k < len(d) - 2 and d[k + 1] < q: k += 1
        u = (q - d[k]) / max(1e-6, d[k + 1] - d[k]); out.append((lerp(P[k][0], P[k + 1][0], u), lerp(P[k][1], P[k + 1][1], u)))
    return out
def gus_head(c, x, y, r, look=(0, 0), talk=0.0, blink=0.0, tilt=0.0, brow=.5, wide=0.0, ice=0.0, sweat=0.0, snow_=0.0, t=0.0, smile=0.0, sun=0.0, lid=0.0):
    """A long nervous face with a droopy ginger moustache and a trapper hat. brow: 1 worried, -1 cross; lid: half-closed eyes; wide: startled; sweat: phase of a drop; sun: morning light."""
    lw = r * .115; c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); u = .115; skin = mix(SKING, rgb('FFD9A0'), .35 * sun); lx, ly = look[0] * .10, look[1] * .07
    # ear flaps behind the face
    for k in (-1, 1): c.new_path(); c.move_to(k * .60, -.62); c.curve_to(k * 1.10, -.60, k * 1.20, .10, k * 1.06, .56); c.curve_to(k * .98, .80, k * .72, .78, k * .66, .52); c.close_path(); fill_stroke(c, PLAID, u)
    c.new_path(); c.move_to(0, -.98); c.curve_to(.56, -.98, .86, -.62, .86, -.10); c.curve_to(.86, .30, .78, .64, .60, .86); c.curve_to(.40, 1.08, .20, 1.14, 0, 1.14); c.curve_to(-.20, 1.14, -.40, 1.08, -.60, .86); c.curve_to(-.78, .64, -.86, .30, -.86, -.10); c.curve_to(-.86, -.62, -.56, -.98, 0, -.98); c.close_path(); fill_stroke(c, skin, u)
    for k in (-1, 1): oval(c, k * .52 + lx * .5, .30 + ly, .17, .11); fillc(c, rgb('F0826E'), .55); [(c.arc(k * (.40 + dx) + lx * .5, .20 + dy, .020, 0, 2 * math.pi), fillc(c, rgb('B5683F'), .8)) for dx, dy in ((0, 0), (.10, .05), (.17, -.02))]
    for k in (-1, 1):       # eyes
        px, py = k * .335 + lx * .6, -.12 + ly * .5; h = 1 + .30 * wide
        if blink > .5: c.new_path(); c.arc(px, py - .02, .15, math.pi * .12, math.pi * .88); c.set_source_rgb(*INK); c.set_line_width(.075); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        else:
            oval(c, px, py, .175 * h, .215 * h); fill_stroke(c, (1, 1, 1), .070); q = .088 * (1 - .28 * wide); oval(c, px + look[0] * .085, py + look[1] * .085, q, q * 1.2); fillc(c, INK); c.arc(px + look[0] * .085 + .03, py + look[1] * .085 - .045, .030, 0, 2 * math.pi); fillc(c, (1, 1, 1))
            if lid > .02: c.save(); oval(c, px, py, .175 * h, .215 * h); c.clip(); c.rectangle(px - .3, py - .4, .6, .4 - .215 * h + .43 * h * lid); fillc(c, mix(skin, NOSEG, .25)); c.restore(); line(c, [(px - .17 * h, py - .215 * h + .43 * h * lid), (px + .17 * h, py - .215 * h + .43 * h * lid)], .07, INK)
        b = brow; line(c, [(px - k * .17, py - .33 - .10 * b - .07 * wide), (px + k * .17, py - .33 + .09 * b - .07 * wide)], .115, INK); line(c, [(px - k * .17, py - .33 - .10 * b - .07 * wide), (px + k * .17, py - .33 + .09 * b - .07 * wide)], .068, GINGER)
    my = .80 + ly
    if talk > .08: oval(c, lx, my, .17, .06 + .13 * min(1, talk)); fill_stroke(c, rgb('7A2436'), .06)
    elif smile > .5: c.new_path(); c.arc(lx, my - .08, .20, math.pi * .16, math.pi * .84); c.set_source_rgb(*INK); c.set_line_width(.075); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    else: line(c, [(lx - .11, my + .02), (lx + .11, my + .02)], .070, INK)
    for k in (-1, 1):       # moustache
        c.new_path(); c.move_to(lx, .42 + ly); c.curve_to(lx + k * .20, .36 + ly, lx + k * .50, .46 + ly, lx + k * .60, .70 + ly); c.curve_to(lx + k * .64, .86 + ly, lx + k * .60, 1.02 + ly, lx + k * .50, 1.04 + ly); c.curve_to(lx + k * .50, .86 + ly, lx + k * .34, .68 + ly, lx, .64 + ly); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, GINGER, .075); line(c, [(lx + k * .14, .48 + ly), (lx + k * .40, .58 + ly)], .035, mix(GINGER, (1, 1, 1), .35))
    if ice > .02: [(poly(c, [(lx + dx - .035, yy + ly), (lx + dx + .035, yy + ly), (lx + dx + .004, yy + ly + L_ * ice)]), fill_stroke(c, rgb('DDF1FF'), .035)) for dx, yy, L_ in ((-.50, 1.02, .30), (-.36, .74, .20), (-.20, .67, .15), (.22, .67, .17), (.37, .75, .24), (.51, 1.02, .34))]
    oval(c, lx * 1.5, .22 + ly * 1.3, .205, .245); fill_stroke(c, mix(NOSEG, rgb('E8505A'), .35 * ice), .085); oval(c, lx * 1.5 - .06, .13 + ly * 1.3, .055, .045); fillc(c, (1, 1, 1), .75)
    if sweat > 0: v = sweat % 1; sx, sy = .72, -.42 + .75 * v; c.new_path(); c.move_to(sx, sy - .15); c.curve_to(sx + .02, sy - .04, sx + .09, sy, sx + .09, sy + .06); c.curve_to(sx + .09, sy + .15, sx - .09, sy + .15, sx - .09, sy + .06); c.curve_to(sx - .09, sy, sx - .02, sy - .04, sx, sy - .15); c.close_path(); fill_stroke(c, rgb('8FD8FF'), .05)
    # hat
    def dome(): c.new_path(); c.move_to(-.94, -.46); c.curve_to(-1.02, -1.06, -.62, -1.46, 0, -1.46); c.curve_to(.62, -1.46, 1.02, -1.06, .94, -.46); c.close_path()
    dome(); fillc(c, PLAID); c.save(); dome(); c.clip(); [line(c, [(i * .30, -1.6), (i * .33, -.3)], .10, PLAID_D, .75) for i in range(-3, 4)]; [line(c, [(-1.1, -1.30 + i * .28), (1.1, -1.30 + i * .28)], .09, PLAID_D, .75) for i in range(4)]; [line(c, [(i * .30 + .15, -1.6), (i * .33 + .165, -.3)], .022, WOOL, .75) for i in range(-4, 4)]; c.restore(); dome(); c.set_source_rgb(*INK); c.set_line_width(u); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    for k in (-1, 1): fluff(c, along([(k * .90, -.60), (k * 1.02, -.20), (k * 1.00, .26), (k * .86, .58)], 7), .150, u * .62)
    fluff(c, along([(-.72, -.70), (-.36, -.80), (0, -.83), (.36, -.80), (.72, -.70)], 8), .205, u * .62); [(c.new_path(), c.arc(qx, qy, .11, .3, 2.2), c.set_source_rgba(*mix(WOOL, INK, .35), .5), c.set_line_width(.030), c.stroke()) for qx, qy in along([(-.66, -.72), (0, -.84), (.66, -.72)], 6)]
    c.restore()
    if snow_ > .02: c.save(); c.translate(x, y); c.rotate(tilt); heap(c, 0, -r * 1.16, r * 1.42, r * (.16 + .72 * snow_), 4, lw=lw * .9); c.restore()
def patch(c, x, y, s, name=True):
    """What it says on his jacket. s: width."""
    c.save(); c.translate(x, y); c.scale(s, s); rr(c, -.5, -.29, 1.0, .58, .07); fill_stroke(c, PAPER, .045); rr(c, -.455, -.245, .91, .49, .045); c.set_source_rgb(*RED); c.set_line_width(.022); c.stroke(); text(c, 'LIFT', 0, -.035, .235, RED_D); text(c, 'OPERATOR', 0, .162, .172, INK); c.restore()
def keys(c, x, y, s, a=0.0):
    """Ring with too many keys."""
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); c.arc(0, 0, .30, 0, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(.17); c.stroke(); c.arc(0, 0, .30, 0, 2 * math.pi); c.set_source_rgb(*STEEL); c.set_line_width(.075); c.stroke()
    for i, (rot, L_, col) in enumerate(((-.55, .82, SUN), (.50, .78, STEEL), (-.02, .95, rgb('F28C5A')))):
        c.save(); c.rotate(rot); c.translate(0, .28); c.arc(0, .16, .17, 0, 2 * math.pi); fill_stroke(c, col, .07); c.arc(0, .14, .055, 0, 2 * math.pi); fillc(c, INK); rr(c, -.055, .30, .11, L_ - .30, .03); fill_stroke(c, col, .06); [(rr(c, .03, L_ - .18 - .14 * j, .13, .07, .01), fill_stroke(c, col, .05)) for j in (0, 1)]; c.restore()
    c.restore()
def gus(c, x, y, r, t=0, hands=None, bends=(1, -1), front=(True, True), plaster=1.0, slid=0.0, floor=9.0, scarf=1.0, keys_=True, mitt=rgb('7A4A32'), **face):
    """The man, waist up, long neck, mustard parka. hands: offsets from his head centre in r. plaster: how much snow hides the patch; slid: how far that snow has slipped down (in r)."""
    lw = r * .115; a = ((x - r * .92, y + r * 1.95), (x + r * .92, y + r * 1.95)); H_ = [(x + hx * r, y + hy * r) for hx, hy in (hands or ((-1.0, 3.3), (1.0, 3.3)))]
    for i in (0, 1): (sleeve(c, a[i], H_[i], r, bends[i], PARKA, mitt) if not front[i] else None)
    def body(): c.new_path(); c.move_to(x - r * 1.24, y + r * floor); c.curve_to(x - r * 1.30, y + r * 2.3, x - r * 1.08, y + r * 1.56, x, y + r * 1.34); c.curve_to(x + r * 1.08, y + r * 1.56, x + r * 1.30, y + r * 2.3, x + r * 1.24, y + r * floor); c.close_path()
    body(); fill_stroke(c, PARKA, lw); c.save(); body(); c.clip(); c.new_path(); c.move_to(x - r * 1.5, y + r * 1.2); c.line_to(x + r * 1.5, y + r * 1.2); c.line_to(x + r * 1.5, y + r * 2.02); c.curve_to(x + r * .6, y + r * 2.34, x - r * .6, y + r * 2.34, x - r * 1.5, y + r * 2.02); c.close_path(); fill_stroke(c, YOKE, lw * .8); [line(c, [(x - r * 1.4, y + r * (3.3 + 1.0 * i)), (x + r * 1.4, y + r * (3.3 + 1.0 * i))], lw * .55, PARKA_D, .8) for i in range(6)]; c.restore()
    line(c, [(x, y + r * 1.7), (x, y + r * floor)], r * .17, INK); line(c, [(x, y + r * 1.7), (x, y + r * floor)], r * .07, STEEL)
    px, py = x + r * .62, y + r * 2.78; patch(c, px, py, r * 1.04)
    if plaster > .02:       # wet snow stuck to his chest
        c.save(); body(); c.clip(); R = random.Random(9); dy = r * slid; c.push_group()
        for q, col in ((lw * .8, INK), (0, SNOW1)): [(oval(c, px + dx * r, py + dyy * r + dy, rx * r + q, ry * r + q, rot), fillc(c, col)) for dx, dyy, rx, ry, rot in ((-.10, -.06, .62, .40, .1), (.24, .16, .46, .36, -.3), (-.40, .20, .34, .28, .2), (.10, -.34, .42, .20, .1), (-.02, .42, .40, .20, 0))]
        [(oval(c, px + R.uniform(-.55, .5) * r, py + R.uniform(-.3, .45) * r + dy, r * .07, r * .05), fillc(c, SNOW2)) for _ in range(9)]; g = c.pop_group(); c.set_source(g); c.paint_with_alpha(min(1, plaster)); c.restore()
    if keys_: keys(c, x - r * .96, y + r * 3.62, r * .42, .12 * math.sin(t * 5.3))
    if scarf > .02:         # long striped scarf round a long neck
        PU = rgb('7C5FD3'); rr(c, x - r * .52, y + r * .92, r * 1.04, r * .60, r * .26); fill_stroke(c, PU, lw); c.save(); rr(c, x - r * .52, y + r * .92, r * 1.04, r * .60, r * .26); c.clip(); [line(c, [(x + (i * .26 - .10) * r, y + r * .8), (x + (i * .26 + .02) * r, y + r * 1.7)], r * .11, WOOL) for i in range(-2, 3)]; c.restore(); rr(c, x - r * .52, y + r * .92, r * 1.04, r * .60, r * .26); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
        def tail(): c.new_path(); c.move_to(x - r * .52, y + r * 1.34); c.curve_to(x - r * .70, y + r * 1.8, x - r * .72, y + r * 2.4, x - r * (.70 + .04 * math.sin(t * 2.1)), y + r * 2.9); c.line_to(x - r * (.32 + .04 * math.sin(t * 2.1)), y + r * 2.94); c.curve_to(x - r * .30, y + r * 2.3, x - r * .24, y + r * 1.8, x - r * .14, y + r * 1.44); c.close_path()
        tail(); fill_stroke(c, PU, lw); c.save(); tail(); c.clip(); [line(c, [(x - r * .9, y + r * (1.66 + .32 * i)), (x, y + r * (1.72 + .32 * i))], r * .12, WOOL) for i in range(5)]; c.restore(); tail(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    gus_head(c, x, y, r, t=t, **face)
    for i in (0, 1): (sleeve(c, a[i], H_[i], r, bends[i], PARKA, mitt) if front[i] else None)

# ---------- both of them on the chair ----------
HX0, HY0, HR, GX0, GY0, GR = -196, -548, 126, 200, -640, 122
def ride(c, x, y, s, t, sw=0.0, him=None, man=None, snow_=0.0, kick=(0, 0, 0, 0), plaster=1.0, slid=0.0, skis=True, bar=True, num='13', hands=None, mhands=None, extra=None, legs=True, fore=0.0, bends=(1, -1), mbends=(1, -1), over=None, hx=0.0, gx=0.0, hy=0.0, gy=0.0, back=None):
    """The chair from the front with both of them on it. x,y: middle of the seat; sw: swing about the grip; fore: swinging towards us (1) or away (-1). him, man: face options; hands, mhands: mitten positions in head radii; extra(c): drawn between them and the bar; back(c): behind them; over(c): drawn last. hx, hy, gx, gy move them on the seat. Without hands they hold the bar."""
    HX, HY, GX, GY = HX0 + hx, HY0 + hy, GX0 + gx, GY0 + gy
    c.save(); c.translate(x, y); c.scale(s, s); c.translate(0, GRIP); c.rotate(sw); c.scale(1 + .05 * fore, 1 - .035 * abs(fore)); c.translate(0, -GRIP); chair_behind(c, num); back(c) if back else None; c.save(); c.rectangle(-900, -1600, 1800, 1560); c.clip()
    mk = dict(snow_=snow_); mk.update(man or {}); mk.pop('t', None); gus(c, GX, GY, GR, t, hands=mhands or ((-.24, 3.60), (1.02, 3.60)), bends=mbends, plaster=plaster, slid=slid, **mk)
    him = dict(him or {}); sh = him.pop('shiver', 0.0); bl = him.pop('blue', 0.0); him.setdefault('halo', False); bust(c, HX, HY, HR, t, hands=hands or ((-1.02, 2.76), (.24, 2.76)), bends=bends, shiver=sh, blue=bl, **him)
    if snow_ > .02: heap(c, HX, HY - HR * 1.10, HR * 1.30, HR * (.10 + .66 * snow_), 2, lw=12); [heap(c, qx, qy, 120, 40 + 60 * snow_, i + 5, lw=11) for i, (qx, qy) in enumerate(((HX - 118, HY + HR * 1.62), (GX + 122, GY + GR * 2.05)))] if snow_ > .25 else None
    c.restore(); chair_seat(c)
    if legs:
        for i, (qx, kd) in enumerate(((HX - 74, 0), (HX + 74, 0), (GX - 70, 1), (GX + 78, 1))): leg_front(c, qx, kick[i], PANT if kd == 0 else rgb('6B4B3A'), EMBER if kd == 0 else rgb('4A3A34'), (rgb('FF7A3C') if skis else None) if kd == 0 else None)
    if extra: extra(c)
    if bar: chair_bar(c)
    if bar and not hands: [fist(c, HX + k * HR, -198, HR) for k in (-1.02, .24)]
    if bar and not mhands: [fist(c, GX + k * GR, -198, GR, rgb('7A4A32')) for k in (-.24, 1.02)]
    if snow_ > .3 and bar: heap(c, -330, -214, 170, 60 * snow_, 11, lw=11); heap(c, 300, -214, 210, 70 * snow_, 12, lw=11)
    if over: over(c)
    c.restore()

# ---------- straight down ----------
def toptree(c, x, y, s, col, sn, seed=0):
    """A pine seen from above."""
    R = random.Random(seed); soft(c, x + s * .5, y + s * .42, s * 1.15, s * .95, (.03, .05, .20), .55)
    for j, (q, k) in enumerate(((1.0, 0), (.74, .35), (.49, .7), (.25, 1))):
        n = 11 - j; a0 = R.uniform(0, 6); poly(c, [(x + math.cos(a0 + i * math.pi / n) * s * q * (1 if i % 2 == 0 else .66) * R.uniform(.92, 1.06), y + math.sin(a0 + i * math.pi / n) * s * q * (1 if i % 2 == 0 else .66) * R.uniform(.92, 1.06)) for i in range(2 * n)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mix(col, sn, .10 + .75 * k * k), max(3, s * .045), mix(INK, col, .2))
def ground(tod='night', w=1500, h=2400):
    """The piste from straight above: tracks and tree tops. Cached; blit centred."""
    key = ('ground', tod)
    if key in _ski: return _ski[key]
    P = TODS[tod]; s, c = surface(w, h); R = random.Random(21); lgrad(c, 0, 0, w, h, ((0, P['g'][0]), (.5, P['g'][1]), (1, mix(rgb(P['g'][1]), rgb(P['g'][2]), .6)))); c.paint()
    for i in range(-10, 40): line(c, [(i * 62, -40), (i * 62 - 340, h + 40)], 7, (1, 1, 1), .07)
    for _ in range(26): soft(c, R.uniform(0, w), R.uniform(0, h), R.uniform(120, 340), R.uniform(60, 150), (1, 1, 1) if R.random() < .6 else rgb(P['g'][2]), R.uniform(.12, .30))
    for x0, amp, ph, f in ((620, 170, 0, 210), (900, 120, 2.1, 260), (760, 230, 4.0, 320)):
        for off in (-8, 8): c.new_path(); [c.line_to(x0 + off + amp * math.sin(yy / f + ph), yy) for yy in range(-20, h + 40, 24)]; c.set_source_rgba(*mix(rgb(P['g'][2]), INK, .25), .36); c.set_line_width(5); c.stroke()
    for i in range(74): sd = i % 2; x = R.uniform(-30, 400) if sd else R.uniform(w - 400, w + 30); toptree(c, x, R.uniform(0, h), R.uniform(34, 72), mix(rgb(P['near']), rgb('1F5A66'), .5), rgb(P['tsnow']), i)
    _ski[key] = s; return s
def lap(c, t, sway=0.0, him=True, grab=0.0):
    """Looking down past his own knees: skis hanging in the air, and next to them two boots without skis."""
    dx = 26 * math.sin(t * 1.7) * sway; BR = rgb('6B4B3A')
    for w, q in ((54, INK), (28, STEEL)): line(c, [(196, 1168), (980, 1168)], w, q)
    for i, x in enumerate((402, 572)):
        a = .045 * math.sin(t * 1.9 + i) * (1 + sway); c.save(); c.translate(x + dx, 1180); c.rotate(a + (-.05, .05)[i]); w = 78; c.new_path(); c.move_to(-w * .5, 130); c.line_to(-w * .5, -470); c.curve_to(-w * .5, -610, -w * .1, -650, 0, -660); c.curve_to(w * .1, -650, w * .5, -610, w * .5, -470); c.line_to(w * .5, 130); c.close_path(); fill_stroke(c, rgb('FF7A3C'), 17); line(c, [(0, -540), (0, -130)], 17, rgb('FFD2A8')); line(c, [(-w * .34, -486), (w * .34, -486)], 10, mix(EMBER, INK, .3))
        box(c, -64, -120, 128, 196, 48, EMBER, 18); [line(c, [(-40, -66 + 44 * j), (40, -66 + 44 * j)], 12, mix(EMBER, INK, .4)) for j in range(3)]; c.restore()
    for i, x in enumerate((790, 946)): c.save(); c.translate(x + dx * .7, 1190); c.rotate((-.05, .07)[i] + .03 * math.sin(t * 1.6 + 2 * i)); box(c, -68, -148, 136, 214, 54, rgb('4A3A34'), 18); box(c, -58, -142, 116, 66, 30, rgb('6E564B'), 13); [line(c, [(-26, -50 + 36 * j), (26, -34 + 36 * j)], 9, WOOL) for j in range(3)]; c.restore()
    for (x0, x1), q in (((400, 330), PANT), ((574, 640), PANT), ((800, 838), BR), ((950, 1060), BR)): line(c, [(x0 + dx * .5, 1300), (x1, 2000)], 176, INK); line(c, [(x0 + dx * .5, 1300), (x1, 2000)], 142, q); c.new_path(); c.arc(x0 + dx * .5, 1300, 56, math.pi * 1.1, math.pi * 1.9); c.set_source_rgba(1, 1, 1, .18); c.set_line_width(15); c.stroke()
    for w, q in ((66, INK), (36, STEEL)): line(c, [(-30, 1660), (W + 30, 1640)], w, q)
    if him:
        for k, x in ((-1, 186), (1, 566)): c.save(); c.translate(x, 1652); rr(c, -86, 40, 172, 460, 60); fill_stroke(c, TEAL, 20); rr(c, -92, 22, 184, 62, 28); fill_stroke(c, PAPER, 17); c.restore(); fist(c, x, 1650 + 4 * noise(t * 9 + k) * grab, 250)

# ---------- from the side ----------
def slope_y(x): return 1500 - .55 * x + 26 * math.sin(x / 150) + 10 * math.sin(x / 47 + 1)
TWX = (20, 440, 860, 1280)
def cable_y(x):
    """Height of the haul rope over the side view."""
    for a, b in zip(TWX, TWX[1:]):
        if a <= x <= b: u = (x - a) / (b - a); return lerp(1500 - .55 * a - 232, 1500 - .55 * b - 232, u) + 4 * 26 * u * (1 - u)
    return 1500 - .55 * x - 232
def mountain(tod='night', w=1300, h=H):
    """The ski hill from the side, lift line climbing to the right. Cached; blit at -110."""
    key = ('mtn', tod)
    if key in _ski: return _ski[key]
    P = TODS[tod]; s, c = surface(w, h); R = random.Random(14); n = len(P['sky']); vgrad(c, [(i / (n - 1), q) for i, q in enumerate(P['sky'])], 0, 1250, w, h)
    if tod == 'night': [(c.arc(R.uniform(0, w), R.uniform(0, 1000), R.uniform(1, 3), 0, 2 * math.pi), fillc(c, (1, 1, 1), R.uniform(.25, .95))) for _ in range(230)]
    for px, py, pw in ((90, 940, 420), (430, 800, 400), (800, 690, 430)): poly(c, [(px - pw, 1500), (px - pw * .4, py + 170), (px, py), (px + pw * .28, py + 110), (px + pw * .5, py + 90), (px + pw * 1.1, 1500)]); fillc(c, mix(rgb(P['pk']), rgb(P['sky'][-1]), .30)); poly(c, [(px - pw * .22, py + 94), (px, py), (px + pw * .20, py + 79), (px + pw * .08, py + 74), (px, py + 130), (px - pw * .10, py + 78)]); fillc(c, P['sn'], .75)
    for i in range(26): x = i * 54 - 20 + R.uniform(-14, 14); snowpine(c, x, slope_y(x) + 8, R.uniform(110, 210), mix(rgb(P['far']), rgb(P['near']), .35), mix(rgb(P['tsnow']), rgb(P['far']), .25), i)
    c.new_path(); c.move_to(-10, h + 10); [c.line_to(x, slope_y(x)) for x in range(-10, w + 31, 12)]; c.line_to(w + 20, h + 10); c.close_path(); lgrad(c, 0, 700, 0, h, ((0, P['g'][0]), (.5, P['g'][1]), (1, P['g'][2]))); c.fill()
    for i in range(7): c.new_path(); [c.line_to(x, slope_y(x) + 46 + 58 * i + 12 * math.sin(x / 90 + i)) for x in range(-10, w + 31, 20)]; c.set_source_rgba(1, 1, 1, .10); c.set_line_width(9); c.stroke()
    for i in range(30): x = R.uniform(-30, w + 30); y = slope_y(x) + R.uniform(230, 760); snowpine(c, x, y, R.uniform(190, 330), mix(rgb(P['near']), rgb(P['far']), R.uniform(0, .35)), mix(rgb(P['tsnow']), rgb(P['near']), .22), 60 + i) if y < h + 120 else None
    for x in TWX: yt = cable_y(x); y0 = slope_y(x) + 10; line(c, [(x, y0), (x, yt)], 30, INK); line(c, [(x, y0), (x, yt)], 15, mix(STEEL_D, rgb(P['far']), .25)); line(c, [(x - 40, yt + 20), (x + 40, yt - 24)], 26, INK); line(c, [(x - 36, yt + 18), (x + 36, yt - 22)], 12, STEEL_D)
    _ski[key] = s; return s
def mini_chair(c, x, t, s=1.0, riders=False, sw=0.0, col=INK, lit=0.0):
    """One chair on the rope of the side view. riders: the two of them, tiny."""
    y = cable_y(x); a = .05 * math.sin(t * 1.3 + x) + sw; c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); line(c, [(0, 0), (6, 40), (-16, 72)], 7, col); q = RED_D if riders else mix(col, RED_D, .35)
    line(c, [(-18, 44), (-18, 74), (24, 76)], 15, INK); line(c, [(-18, 44), (-18, 74), (24, 76)], 8, q)
    if riders:
        for dx, hy, cap_, jac, sk in ((-2, 26, EMBER, TEAL, True), (17, 21, PLAID, PARKA, False)):
            line(c, [(dx, hy + 16), (dx + 1, 66)], 21, INK); line(c, [(dx, hy + 16), (dx + 1, 66)], 14, jac); line(c, [(dx + 6, 70), (dx + 14, 92)], 9, INK); c.arc(dx, hy, 11.5, 0, 2 * math.pi); fill_stroke(c, mix(MOON, GOLD, SUNNY[0]) if sk else SKING, 4); c.new_path(); c.arc(dx, hy - 2, 12, math.pi, 2 * math.pi); c.close_path(); fill_stroke(c, cap_, 4)
            if sk: line(c, [(dx + 4, 96), (dx + 40, 90)], 7, EMBER); line(c, [(dx + 9, hy - 1), (dx + 20, hy)], 6, mix(EMBER, INK, .2))
    line(c, [(24, 76), (32, 52)], 5, STEEL_D); c.restore()
def rope(c, x0=-10, x1=1310, w=7, col=INK): c.new_path(); [c.line_to(x, cable_y(x)) for x in range(int(x0), int(x1) + 1, 10)]; c.set_source_rgb(*col); c.set_line_width(w); c.stroke()

# ---------- trail sign ----------
def diamond(c, x, y, s, col=INK): poly(c, [(x, y - s), (x + s * .78, y), (x, y + s), (x - s * .78, y)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, col, s * .16, PAPER)
def board(c, x, y, w, h, lab, icon, k=1.0, dir_=1, col=rgb('2C3A78'), fall=0.0, bad=0.0, good=0.0, size=92):
    """One arrow of a trail sign. k: how far it has swung in; fall: broken off and dropping; bad, good: the verdict."""
    if k <= .02: return
    c.save(); c.translate(x - dir_ * w * .40, y); c.rotate((1 - k) * -1.5 * dir_ + dir_ * 1.15 * fall); c.translate(dir_ * w * .40, 900 * fall * fall)
    q = mix(mix(col, rgb('1F9D5A'), good), rgb('6A6480'), bad * .8); P = [(-w / 2, -h / 2), (w / 2 - h * .36, -h / 2), (w / 2 + h * .12, 0), (w / 2 - h * .36, h / 2), (-w / 2, h / 2)]; P = [(px * dir_, py) for px, py in P]
    poly(c, [(px + 6, py + 16) for px, py in P]); fillc(c, (0, 0, 0), .35); poly(c, P); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, q, 20); poly(c, [(px * .955, py * .84) for px, py in P]); c.set_source_rgb(*PAPER); c.set_line_width(8); c.stroke()
    ix = -w * .355; c.arc(ix, 0, h * .37, 0, 2 * math.pi); fill_stroke(c, mix(rgb('BFE0FF'), rgb('8B87A0'), bad), 12); c.save(); c.arc(ix, 0, h * .37, 0, 2 * math.pi); c.clip(); icon(c, ix, 0, h * .37); c.restore(); c.arc(ix, 0, h * .37, 0, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke()
    for i, q_ in enumerate(lab): text(c, q_, w * .055, size * .36 + (i - (len(lab) - 1) / 2) * size * 1.02, size, PAPER)
    [(c.arc(bx, by, 8, 0, 2 * math.pi), fillc(c, STEEL)) for bx, by in ((0, -h * .40), (0, h * .40))]
    c.restore()
def post(c, x, y0, y1, w=64):
    line(c, [(x, y0), (x, y1)], w, INK); line(c, [(x, y0 + 4), (x, y1)], w - 30, rgb('9A6448')); [line(c, [(x - 8 + 12 * (i % 2), y0 + 60 + i * 130), (x - 6 + 12 * (i % 2), y0 + 130 + i * 130)], 6, INK, .35) for i in range(int((y1 - y0) / 130))]

# ---------- Lady Liberty takes the lift ----------
PAT, PAT_D, PAT_L = rgb('86D0B2'), rgb('4C9A86'), rgb('C2EFDA')
def skyline(c, t, hz=1180):
    """A city at night, no real building in it."""
    vgrad(c, [(0, '070B2C'), (.55, '20307E'), (1, '6C63B8')], 0, hz); R = random.Random(4); [(c.arc(R.uniform(0, W), R.uniform(0, 700), R.uniform(1, 2.8), 0, 2 * math.pi), fillc(c, (1, 1, 1), R.uniform(.3, .9))) for _ in range(90)]
    for lay, (n, hmin, hmax, col, a) in enumerate(((13, 260, 560, '2A3A88', .35), (10, 150, 420, '141D54', .95))):
        for i in range(n):
            bw = W / n * R.uniform(.82, 1.15); x = i * W / n - 10 + R.uniform(-8, 8); hh = R.uniform(hmin, hmax); c.rectangle(x, hz - hh, bw, hh + 40); fillc(c, col); (line(c, [(x + bw / 2, hz - hh), (x + bw / 2, hz - hh - R.uniform(30, 90))], 6, rgb(col)) if R.random() < .35 else None)
            for wx in range(int(bw // 26) - 1):
                for wy in range(int(hh // 34)):
                    if R.random() < (.30 if lay == 0 else .46): c.rectangle(x + 16 + wx * 26, hz - hh + 18 + wy * 34, 11, 16); fillc(c, 'FFD98A', a)
    c.rectangle(0, hz, W, H - hz); lgrad(c, 0, hz, 0, H, ((0, '2B3A8C'), (1, '0A1038'))); c.fill(); [line(c, [(R.uniform(0, W), hz + 30 + 40 * i), (R.uniform(0, W), hz + 30 + 40 * i)], 5, rgb('FFD98A'), .16) for i in range(9)]
def liberty(c, x, y, s, t, rule=1.0):
    """The lady of the harbour, sitting still on a chairlift. x,y: middle of the seat."""
    c.save(); c.translate(x, y); c.scale(s, s); c.translate(0, GRIP); c.rotate(.012 * math.sin(t * 1.4)); c.translate(0, -GRIP); chair_behind(c, None); lw = 17; fl = lambda col, k=1.0: fill_stroke(c, col, lw * k)
    # raised arm with the torch
    for w, q in ((118, INK), (84, PAT)): line(c, [(-150, -470), (-268, -600), (-256, -800)], w, q)
    line(c, [(-256, -846), (-256, -980)], 62, INK); line(c, [(-256, -846), (-256, -980)], 32, PAT_D); c.new_path(); c.move_to(-330, -1030); c.line_to(-182, -1030); c.line_to(-222, -960); c.line_to(-290, -960); c.close_path(); fl(PAT); glow(c, -256, -1100, 330, SUN, .9); f = 1 + .08 * math.sin(t * 17)
    c.new_path(); c.move_to(-318, -1040); c.curve_to(-340, -1120 * f, -270, -1130, -262, -1222 * f); c.curve_to(-214, -1160, -178, -1120 * f, -196, -1040); c.close_path(); fl(SUN); c.new_path(); c.move_to(-290, -1044); c.curve_to(-296, -1090, -258, -1100, -252, -1150 * f); c.curve_to(-226, -1110, -214, -1080, -222, -1044); c.close_path(); fillc(c, 'FFF3C0'); c.arc(-256, -812, 50, 0, 2 * math.pi); fl(PAT)
    # robe
    c.new_path(); c.move_to(-196, -40); c.curve_to(-214, -260, -206, -470, -96, -498); c.line_to(96, -498); c.curve_to(206, -470, 214, -260, 196, -40); c.close_path(); fl(PAT); [(c.new_path(), c.move_to(-150 + i * 60, -470 + 6 * i), c.curve_to(-120 + i * 52, -340, -90 + i * 40, -220, -150 + i * 62, -60), c.set_source_rgba(*PAT_D, .9), c.set_line_width(12), c.stroke()) for i in range(6)]
    c.new_path(); c.move_to(-176, -470); c.curve_to(-70, -380, 90, -300, 190, -130); c.line_to(200, -240); c.curve_to(120, -380, 0, -450, -90, -500); c.close_path(); fl(PAT_L, .8)
    chair_seat(c); c.new_path(); c.move_to(-226, -130); c.curve_to(-250, 60, -240, 220, -262, 380); c.curve_to(-120, 420, 120, 420, 262, 380); c.curve_to(240, 220, 250, 60, 226, -130); c.close_path(); fl(PAT); [(c.new_path(), c.move_to(-170 + i * 68, -120), c.curve_to(-180 + i * 70, 60, -176 + i * 74, 200, -200 + i * 80, 372), c.set_source_rgba(*PAT_D, .9), c.set_line_width(13), c.stroke()) for i in range(6)]
    for k in (-1, 1): ski_front(c, k * 92, 392, 300, 74, PAT_L)
    chair_bar(c); c.save(); rr(c, -118, -236, 236, 82, 40); fill_stroke(c, rgb('2F3668'), 13); text(c, 'NEW YORK', 0, -181, 40, SUN); c.restore()
    # head
    c.save(); c.translate(0, -640); r = 124
    for i in range(7): a = -math.pi / 2 + (i - 3) * .40; poly(c, [(math.cos(a - .085) * r * 1.0, math.sin(a - .085) * r * 1.0 - 20), (math.cos(a) * r * 2.02, math.sin(a) * r * 2.02 - 20), (math.cos(a + .085) * r * 1.0, math.sin(a + .085) * r * 1.0 - 20)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fl(PAT_L, .85)
    for k in (-1, 1): oval(c, k * r * .82, r * .20, r * .32, r * .74, k * .1); fl(PAT_D)
    c.new_path(); c.move_to(0, -r * .98); c.curve_to(r * .62, -r * .98, r * .86, -r * .5, r * .84, 0); c.curve_to(r * .80, r * .56, r * .40, r * 1.08, 0, r * 1.08); c.curve_to(-r * .40, r * 1.08, -r * .80, r * .56, -r * .84, 0); c.curve_to(-r * .86, -r * .5, -r * .62, -r * .98, 0, -r * .98); c.close_path(); fl(PAT); oval(c, r * .34, r * .5, r * .36, r * .46, .3); fillc(c, PAT_D, .28)
    c.new_path(); c.move_to(-r * .88, -r * .20); c.curve_to(-r * .5, -r * .62, r * .5, -r * .62, r * .88, -r * .20); c.line_to(r * .92, -r * .66); c.curve_to(r * .5, -r * 1.12, -r * .5, -r * 1.12, -r * .92, -r * .66); c.close_path(); fl(PAT_L); [(rr(c, i * r * .30 - r * .085, -r * .72 + abs(i) * r * .07, r * .17, r * .20, 5), fillc(c, PAT_D)) for i in range(-2, 3)]
    bl = 1 if (t * .7) % 1 < .08 else 0
    for k in (-1, 1): line(c, [(k * r * .54, -r * .16), (k * r * .20, -r * .13)], 13, PAT_D); oval(c, k * r * .36, r * .10, r * .17, r * (.12 if not bl else .02)); fill_stroke(c, PAT_L, 9); (oval(c, k * r * .36 + r * .02, r * .11, r * .070, r * .085), fillc(c, INK)) if not bl else None; line(c, [(k * r * .20, r * .02), (k * r * .54, r * .03)], 11, INK)
    line(c, [(0, r * .06), (-r * .07, r * .40), (r * .06, r * .42)], 10, PAT_D); c.new_path(); c.arc(0, r * .52, r * .20, math.pi * .22, math.pi * .78); c.set_source_rgb(*INK); c.set_line_width(11); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore()
    # the tablet, held from behind
    for w, q in ((104, INK), (72, PAT)): line(c, [(150, -470), (352, -330), (300, -232)], w, q)
    z = max(.02, rule); c.save(); c.translate(282, -404); c.rotate(.09); c.scale(z, z); box(c, -150, -182, 300, 364, 24, PAT_L, 18); box(c, -128, -160, 256, 320, 14, mix(PAT_L, (1, 1, 1), .35), 7, PAT_D); text(c, 'THE LAW', 0, -92, 58, PAT_D); line(c, [(-100, -66), (100, -66)], 7, PAT_D); [text(c, q, 0, 2 + 68 * i, 70, INK) for i, q in enumerate(('STAY', 'ON THE', 'LIFT'))]; c.restore()
    if z > .5: [(oval(c, 262 + 27 * i, -212, 17, 30, .1), fl(PAT, .7)) for i in range(4)]
    c.restore()

# ---------- cold hand, penguins ----------
def bare_hand(c, x, y, s, white=1.0, t=0, rot=0.0, flip=1):
    """His hand without the mitten: four fingers and a thumb. white: how far the cold has got from the tips."""
    SK, WH = rgb('C9D0F6'), rgb('FFFFFF'); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * flip, s); F = [((-.30, -.10), (-.46, -.62), (-.50, -1.00)), ((-.08, -.18), (-.13, -.80), (-.14, -1.24)), ((.15, -.16), (.20, -.76), (.23, -1.16)), ((.36, -.04), (.50, -.50), (.58, -.84))]
    line(c, [(0, .2), (.02, 1.5)], .62, INK); line(c, [(0, .2), (.02, 1.5)], .50, SK); TH = ((-.30, .28), (-.70, .08), (-.86, -.28)); line(c, TH, .335, INK)
    for f in F: line(c, f, .30, INK)
    rr(c, -.50, -.22, 1.0, .92, .34); fill_stroke(c, SK, .06); line(c, TH, .225, SK)
    for f in F: line(c, f, .19, SK)
    rr(c, -.44, -.14, .88, .74, .28); fillc(c, SK)
    if white > .02:
        for i, f in enumerate(F + [TH]):
            a, b, d = f; w = clamp(white * 1.25 - .06 * i); m = (lerp(d[0], b[0], .95 * w), lerp(d[1], b[1], .95 * w)); line(c, [d, m], .19 if i < 4 else .225, WH); glow(c, d[0], d[1], .34, rgb('9FD8FF'), .65 * w); R = random.Random(i)
            for _ in range(5): q = R.random(); px, py = lerp(d[0], m[0], q) + R.uniform(-.06, .06), lerp(d[1], m[1], q) + R.uniform(-.05, .05); [line(c, [(px - math.cos(an) * .045 * w, py - math.sin(an) * .045 * w), (px + math.cos(an) * .045 * w, py + math.sin(an) * .045 * w)], .016, rgb('6FB8F0')) for an in (0, 1.05, 2.1)]
            line(c, [(d[0] - .035, d[1] + .02), (d[0] + .035, d[1] + .02)], .045, mix(SK, rgb('8FB6F0'), w))
    [(c.new_path(), c.arc(qx, qy, .10, .3, 2.4), c.set_source_rgba(*INK, .30), c.set_line_width(.028), c.stroke()) for qx, qy in ((-.14, .18), (.14, .22))]; c.restore()
def penguin(c, x, y, s, t=0, look=0.0, seed=0, snow_=.4):
    """A plain, round penguin. x,y: feet; s: height."""
    R = random.Random(seed); a = .05 * math.sin(t * 5.2 + seed * 1.7); c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); lw = .034; BK = rgb('222A55')
    for k in (-1, 1): oval(c, k * .13, -.02, .11, .045); fill_stroke(c, rgb('FF9A3C'), lw)
    c.new_path(); c.move_to(0, -1.0); c.curve_to(.20, -1.0, .24, -.84, .24, -.74); c.curve_to(.40, -.56, .42, -.04, .22, 0); c.line_to(-.22, 0); c.curve_to(-.42, -.04, -.40, -.56, -.24, -.74); c.curve_to(-.24, -.84, -.20, -1.0, 0, -1.0); c.close_path(); fill_stroke(c, BK, lw); oval(c, look * .03, -.32, .235, .30); fillc(c, PAPER); oval(c, look * .03, -.62, .16, .07); fillc(c, rgb('FFD65A'), .9)
    for k in (-1, 1): c.new_path(); c.move_to(k * .29, -.60); c.curve_to(k * .44, -.44, k * .42, -.26, k * .36, -.16); c.curve_to(k * .32, -.28, k * .28, -.44, k * .29, -.60); c.close_path(); fill_stroke(c, mix(BK, (1, 1, 1), .10), lw * .8); oval(c, k * .165 + look * .02, -.78, .045, .075, k * .2); fillc(c, rgb('FFC23D'))
    sl = R.random() < .4
    for k in (-1, 1):
        if sl: c.new_path(); c.arc(k * .075 + look * .05, -.86, .032, .2, 2.9); c.set_source_rgb(1, 1, 1); c.set_line_width(.022); c.stroke()
        else: c.arc(k * .075 + look * .05, -.86, .034, 0, 2 * math.pi); fillc(c, (1, 1, 1)); c.arc(k * .075 + look * .065, -.855, .018, 0, 2 * math.pi); fillc(c, INK)
    poly(c, [(look * .05 - .045, -.80), (look * .05 + .045, -.80), (look * .10, -.72)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('FF9A3C'), .022); c.restore()
    if snow_ > .02: c.save(); c.translate(x, y); c.rotate(a); heap(c, 0, -s * .955, s * .30, s * .10 * snow_ * 2, seed, lw=max(6, s * .028)); c.restore()

# ---------- the lift hut ----------
def lever(c, x, y, s, k=0.0, t=0):
    """Big handle in a slot. k: 0 STOP (down), 1 RUN (up)."""
    c.save(); c.translate(x, y); c.scale(s, s); box(c, -.86, -1.20, 1.72, 2.40, .16, rgb('39427A'), .055); box(c, -.72, -1.06, 1.44, 2.12, .10, rgb('2B3364'), .02); box(c, -.15, -.66, .30, 1.32, .14, INK, .03)
    text(c, 'RUN', 0, -.77, .30, mix(PAPER, rgb('7CFFB8'), k)); text(c, 'STOP', 0, .985, .30, mix(rgb('FF9A8E'), PAPER, k))
    for sd in (-1, 1): [line(c, [(sd * .26, yy), (sd * (.40 if i % 2 else .34), yy)], .028, PAPER, .5) for i, yy in enumerate((-.5, -.25, 0, .25, .5))]
    for yy, on, col in ((-.46, k, rgb('39E08A')), (.46, 1 - k, rgb('FF4A4A'))): glow(c, .57, yy, .52, col, .85 * on); c.arc(.57, yy, .115, 0, 2 * math.pi); fill_stroke(c, mix(mix(col, INK, .65), col, on), .045)
    hy = lerp(.44, -.44, k); line(c, [(0, hy * .30), (0, hy)], .20, INK); line(c, [(0, hy * .30), (0, hy)], .11, STEEL); c.arc(0, hy, .245, 0, 2 * math.pi); fill_stroke(c, RED, .065); c.arc(-.08, hy - .09, .06, 0, 2 * math.pi); fillc(c, (1, 1, 1), .6); c.restore()
def stool(c, x, y, s, a=0.0):
    """Swivel stool, seat at x,y. a: how far it has turned."""
    c.save(); c.translate(x, y); c.scale(s, s); line(c, [(0, .1), (0, .95)], .19, INK); line(c, [(0, .1), (0, .95)], .10, STEEL)
    for i in range(5): q = a + i * 2 * math.pi / 5; line(c, [(0, .98), (.62 * math.cos(q), 1.10 + .17 * math.sin(q))], .15, INK); line(c, [(0, .98), (.62 * math.cos(q), 1.10 + .17 * math.sin(q))], .075, STEEL_D)
    oval(c, 0, .10, .60, .21); fill_stroke(c, mix(RED, INK, .3), .065); oval(c, 0, 0, .60, .20); fill_stroke(c, RED, .065); q = a * 1.0; oval(c, .32 * math.cos(q), .105 * math.sin(q), .15, .050, 0); fillc(c, (1, 1, 1), .55); c.restore()
def mug(c, x, y, s, t=0, steam=1.0, lab='13'):
    c.save(); c.translate(x, y); c.scale(s, s); c.new_path(); c.arc(.50, -.42, .22, -1.5, 1.5); c.set_source_rgb(*INK); c.set_line_width(.24); c.stroke(); c.new_path(); c.arc(.50, -.42, .22, -1.5, 1.5); c.set_source_rgb(*PAPER); c.set_line_width(.11); c.stroke(); box(c, -.42, -.84, .90, .84, .10, PAPER, .075); oval(c, .03, -.82, .40, .10); fill_stroke(c, rgb('6B3B2C'), .06); text(c, lab, .03, -.24, .44, EMBER); c.restore()
    for i in range(3):
        v = (t * .42 + i / 3) % 1; c.new_path(); [c.line_to(x + s * (.03 + (i - 1) * .20 + .10 * math.sin(j * .9 + t * 3 + i)), y - s * (.95 + 1.15 * v + j * .085)) for j in range(9)]; c.set_source_rgba(1, 1, 1, .55 * steam * math.sin(math.pi * v)); c.set_line_width(s * .10); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
def hut_out(c, x, y, s, t=0, lit=1.0, note=1.0, tod='night', inside=None, door=0.0, load=1.0):
    """The little lift hut from the front. x,y: ground at the middle; s: width. note: the paper on the door; inside(c): seen through the window."""
    k = s / 1000; c.save(); c.translate(x, y); c.scale(k, k); lw = 17; q = lambda v: mix(v, rgb('141A46'), .26 if tod == 'night' else .02)
    if lit > .02: glow(c, -150, -520, 800, SUN, .5 * lit)
    box(c, -480, -900, 960, 900, 16, q(rgb('B93A45')), lw); [line(c, [(-470, -820 + i * 82), (470, -820 + i * 82)], 7, INK, .22) for i in range(10)]
    c.save(); rr(c, -400, -740, 460, 380, 20); c.clip(); c.set_source_rgb(*mix(q(rgb('232C5E')), rgb('FFDFA0'), lit)); c.paint(); inside(c) if inside else None; c.restore(); rr(c, -400, -740, 460, 380, 20); c.set_source_rgb(*INK); c.set_line_width(38); c.stroke_preserve(); c.set_source_rgb(*q(PAPER)); c.set_line_width(16); c.stroke()
    box(c, -430, -352, 520, 46, 14, q(PAPER), 14); box(c, 150, -760, 260, 760, 14, q(rgb('2F6F74')), lw); c.arc(372, -360, 20, 0, 2 * math.pi); fill_stroke(c, SUN, 9)
    if note > .02: c.save(); c.translate(280, -520); c.rotate(-.05 + .03 * math.sin(t * 2.4)); c.scale(note, note); box(c, -104, -110, 208, 220, 10, PAPER, 12); [text(c, w_, 0, -44 + 62 * i, z, cc) for i, (w_, z, cc) in enumerate((('BACK', 62, INK), ('IN 5', 74, RED), ('MINUTES', 42, INK)))]; c.arc(0, -100, 12, 0, 2 * math.pi); fill_stroke(c, RED, 6); c.restore()
    poly(c, [(-590, -880), (-440, -1120), (440, -1120), (590, -880)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, q(rgb('4A3A5E')), lw); heap(c, 0, -1010, 1130, 210 * load, 3, mix(SNOW1, rgb('141A46'), .10 if tod == 'night' else 0), 17) if load > .02 else None
    box(c, -150, -960, 300, 104, 22, rgb('2F3668'), 15); text(c, 'LIFT 13', 0, -886, 72, SUN); c.restore()

# ---------- from behind, looking up the hill ----------
def uphill(tod='night', w=1300, h=H):
    """The way up: a white run between dark pines, closing in on a dark station under the stars. Cached; blit at -110."""
    key = ('up', tod)
    if key in _ski: return _ski[key]
    P = TODS[tod]; s, c = surface(w, h); R = random.Random(31); n = len(P['sky']); vgrad(c, [(i / (n - 1), q) for i, q in enumerate(P['sky'])], 0, 860, w, h); vy = 560
    if tod == 'night':
        for i in range(70): soft(c, lerp(-80, w + 80, i / 69) + R.uniform(-60, 60), lerp(120, 470, i / 69) + R.uniform(-60, 60), R.uniform(60, 150), R.uniform(40, 90), rgb('8FA6FF'), .07)
        for _ in range(420): c.arc(R.uniform(0, w), R.uniform(0, 640), R.uniform(1, 3.2), 0, 2 * math.pi); fillc(c, (1, 1, 1), R.uniform(.25, 1))
    c.new_path(); c.move_to(-20, 900); c.curve_to(180, 800, 420, 640, VX, vy); c.curve_to(880, 640, 1120, 800, w + 20, 900); c.line_to(w + 20, h + 20); c.line_to(-20, h + 20); c.close_path(); lgrad(c, 0, vy, 0, h, ((0, P['far']), (.5, mix(rgb(P['far']), rgb(P['near']), .6)), (1, P['near']))); c.fill()
    c.new_path(); c.move_to(VX - 16, vy + 4); c.curve_to(VX - 90, vy + 170, VX - 330, vy + 620, VX - 760, h + 40); c.line_to(VX + 760, h + 40); c.curve_to(VX + 330, vy + 620, VX + 90, vy + 170, VX + 16, vy + 4); c.close_path(); lgrad(c, 0, vy, 0, h, ((0, P['g'][1]), (.4, P['g'][0]), (1, P['g'][2]))); c.fill()
    for i in range(-6, 7): c.new_path(); c.move_to(VX + i * 2, vy + 8); c.curve_to(VX + i * 14, vy + 200, VX + i * 52, vy + 640, VX + i * 120, h + 30); c.set_source_rgba(1, 1, 1, .10); c.set_line_width(5); c.stroke()
    for i in range(36):
        v = (i / 35) ** 1.3
        for sd in (-1, 1): snowpine(c, VX + sd * (34 + 610 * v + R.uniform(0, 50 + 130 * v)), vy + 26 + 960 * v ** 1.1 + R.uniform(-6, 6), 40 + 680 * v * R.uniform(.75, 1.05), mix(rgb(P['far']), rgb(P['near']), clamp(v * 1.6)), mix(rgb(P['tsnow']), rgb(P['near']), .10 + .22 * v), i * 2 + (sd > 0) + 300)
    c.rectangle(VX - 34, vy - 34, 68, 40); fill_stroke(c, mix(rgb(P['near']), RED_D, .3), 7); poly(c, [(VX - 44, vy - 32), (VX, vy - 58), (VX + 44, vy - 32)]); fill_stroke(c, SNOW1, 6)
    _ski[key] = s; return s
def ahead(c, t, n=5):
    """The rope going up from their chair, with the empty chairs on it, seen from behind. Draw after blit(uphill)."""
    line(c, [(540, -40), (540, 520)], 9, INK)
    for i in range(n - 1, -1, -1):
        v = 1 - i / n; k = .035 + .15 * v ** 2; y = lerp(520, 392, v ** 1.6); a = .05 * math.sin(t * 1.2 + i); c.save(); c.translate(540, y); c.rotate(a); c.scale(k, k); line(c, [(0, -60), (0, 180)], 44, INK); c.new_path(); c.move_to(-420, 900); c.line_to(-420, 330); c.curve_to(-420, 200, 420, 200, 420, 330); c.line_to(420, 900); c.set_source_rgb(*INK); c.set_line_width(70); c.stroke(); box(c, -430, 560, 860, 320, 60, mix(RED_D, rgb('1D2C6C'), .35), 40); c.restore()
def ride_back(c, x, y, s, t, sw=0.0, snow_=.6, tilt=0.0, gtilt=0.0, lean=0.0):
    """Both of them from behind. tilt, gtilt: his head and the other man's; lean: how far he leans over to him."""
    c.save(); c.translate(x, y); c.scale(s, s); c.translate(0, GRIP); c.rotate(sw); c.translate(0, -GRIP); hx, hy, gx, gy = GX0 + 0 - lean, HY0, HX0, GY0 + 8; hx, gx = 196 - lean, -198
    for qx, q, bt, sk in ((hx - 70, PANT, EMBER, True), (hx + 70, PANT, EMBER, True), (gx - 70, rgb('6B4B3A'), rgb('4A3A34'), False), (gx + 70, rgb('6B4B3A'), rgb('4A3A34'), False)): leg_front(c, qx, .30, mix(q, INK, .25), mix(bt, INK, .25))
    def bail(): c.new_path(); c.move_to(-452, 10); c.line_to(-452, -700); c.curve_to(-452, -880, -300, -950, 0, -950); c.curve_to(300, -950, 452, -880, 452, -700); c.line_to(452, 10)
    line(c, [(0, -950), (0, GRIP)], 62, INK); line(c, [(0, -950), (0, GRIP)], 34, STEEL); box(c, -74, GRIP - 34, 148, 74, 24, STEEL_D, 15)
    # the two of them
    for bx, by, r, col, wd in ((hx, hy, HR, TEAL, 1.18), (gx, gy, GR, PARKA, 1.26)): c.new_path(); c.move_to(bx - r * wd, by + r * 4.2); c.curve_to(bx - r * wd, by + r * 1.9, bx - r * .95, by + r * 1.18, bx, by + r * 1.02); c.curve_to(bx + r * .95, by + r * 1.18, bx + r * wd, by + r * 1.9, bx + r * wd, by + r * 4.2); c.close_path(); fill_stroke(c, col, r * .115)
    rr(c, hx - HR * .62, hy + HR * .84, HR * 1.24, HR * .44, HR * .2); fill_stroke(c, mix(TEAL, INK, .22), HR * .10)
    PU = rgb('7C5FD3'); rr(c, gx - GR * .56, gy + GR * .84, GR * 1.12, GR * .60, GR * .24); fill_stroke(c, PU, GR * .115); [line(c, [(gx + (i * .26 - .10) * GR, gy + GR * .92), (gx + (i * .26 + .02) * GR, gy + GR * 1.36)], GR * .11, WOOL) for i in range(-1, 3)]
    head(c, hx, hy, HR, face=False, halo=False, tilt=tilt); heap(c, hx + math.sin(tilt) * HR, hy - HR * 1.08, HR * 1.34, HR * (.12 + .66 * snow_), 2, lw=12)
    c.save(); c.translate(gx, gy); c.rotate(gtilt); c.scale(GR, GR); u = .115
    c.new_path(); c.move_to(-.62, .20); c.curve_to(-.60, .9, -.4, 1.04, 0, 1.04); c.curve_to(.4, 1.04, .60, .9, .62, .20); c.close_path(); fill_stroke(c, GINGER, u)
    def dome(): c.new_path(); c.move_to(-.98, .30); c.curve_to(-1.06, -.96, -.62, -1.46, 0, -1.46); c.curve_to(.62, -1.46, 1.06, -.96, .98, .30); c.close_path()
    dome(); fillc(c, PLAID); c.save(); dome(); c.clip(); [line(c, [(i * .30, -1.6), (i * .34, .5)], .10, PLAID_D, .75) for i in range(-3, 4)]; [line(c, [(-1.1, -1.30 + i * .28), (1.1, -1.30 + i * .28)], .09, PLAID_D, .75) for i in range(7)]; [line(c, [(i * .30 + .15, -1.6), (i * .34 + .17, .5)], .022, WOOL, .75) for i in range(-4, 4)]; c.restore(); dome(); c.set_source_rgb(*INK); c.set_line_width(u); c.stroke()
    for k in (-1, 1): fluff(c, along([(k * .96, -.20), (k * 1.04, .20), (k * .94, .62)], 5), .150, u * .62)
    fluff(c, along([(-.80, .26), (-.36, .40), (0, .44), (.36, .40), (.80, .26)], 8), .205, u * .62); c.restore(); heap(c, gx + math.sin(gtilt) * GR, gy - GR * 1.16, GR * 1.42, GR * (.16 + .72 * snow_), 4, lw=12)
    c.set_line_cap(cairo.LINE_CAP_ROUND); bail(); c.set_source_rgb(*INK); c.set_line_width(64); c.stroke(); bail(); c.set_source_rgb(*STEEL); c.set_line_width(36); c.stroke(); bail(); c.set_source_rgba(1, 1, 1, .5); c.set_line_width(8); c.stroke()
    box(c, -440, -350, 880, 330, 58, mix(RED, INK, .12), 19); [line(c, [(-400, -272 + 74 * i), (400, -272 + 74 * i)], 11, RED_D) for i in range(3)]; box(c, -150, -236, 300, 120, 26, PAPER, 14); text(c, 'LIFT 13', 0, -152, 78, INK); [heap(c, qx, -346, w_, 40 + 60 * snow_, i + 7, lw=12) for i, (qx, w_) in enumerate(((-250, 330), (160, 420)))]
    box(c, -450, -30, 900, 70, 34, mix(RED, INK, .3), 17); c.restore()
