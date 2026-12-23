"""Reusable set pieces: skies, car, cabin, people, plow, ribbon."""
import random
from engine import *

TOD = {
 'night': dict(sky=['0A0C2B', '1A2060', '4650A6'], snow=['7683CC', '3B438E'], hill='262C6B', ink='12143A'),
 'mid':   dict(sky=['05061C', '10143F', '2C3580'], snow=['5663AE', '272E6E'], hill='181D50', ink='0C0E2C'),
 'three': dict(sky=['040A1C', '0B1E42', '23507F'], snow=['5C86B4', '23416F'], hill='132C52', ink='0A1430'),
 'dawn':  dict(sky=['2C2C74', 'B4508F', 'FF9660', 'FFD88A'], snow=['FFD9C0', 'B58BC4'], hill='7A4C94', ink='3A2A66'),
 'day':   dict(sky=['5C8FD6', 'A9CDF3', 'FFE6CF'], snow=['FFF8F2', 'BFD3F0'], hill='8FA8D8', ink='4A5C96'),
}
HZ = 900  # horizon

_land = {}
def land(tod, w=1300, h=H, trees=True, seed=5):
    key = (tod, w, h, trees, seed)
    if key in _land: return _land[key]
    P = TOD[tod]; s, c = surface(w, h); R = random.Random(seed)
    n = len(P['sky']); vgrad(c, [(i / (n - 1), q) for i, q in enumerate(P['sky'])], 0, HZ + 20, w, h)
    if tod in ('night', 'mid', 'three'):
        for _ in range(130):
            c.set_source_rgba(1, 1, 1, R.uniform(.2, .8)); c.arc(R.uniform(0, w), R.uniform(0, 640), R.uniform(1, 2.6), 0, 2 * math.pi); c.fill()
    for base, amp, sd, k in ((HZ - 40, 42, 3, .35), (HZ - 8, 26, 9, .8)):
        RR = random.Random(sd); ph = [RR.uniform(0, 6) for _ in range(3)]; c.move_to(-10, h)
        for x in range(-10, w + 31, 20):
            u = x / 1300; c.line_to(x, base - amp * (.6 * math.sin(u * 6 + ph[0]) + .4 * math.sin(u * 14 + ph[1])))
        c.line_to(w + 20, h); c.close_path(); c.set_source_rgb(*mix(rgb(P['sky'][-1]), rgb(P['hill']), k)); c.fill()
    g = cairo.LinearGradient(0, HZ, 0, h); g.add_color_stop_rgb(0, *rgb(P['snow'][0])); g.add_color_stop_rgb(1, *rgb(P['snow'][1]))
    c.set_source(g); c.move_to(-10, h + 10)
    for x in range(-10, w + 31, 20): c.line_to(x, HZ + 8 + 7 * math.sin(x / 170))
    c.line_to(w + 20, h + 10); c.close_path(); c.fill()
    for i in range(9):  # soft drifts
        y = HZ + 60 + i * i * 13; a = .10 + .012 * i; c.set_source_rgba(1, 1, 1, a); c.set_line_width(5 + i * 2.2); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for _ in range(3):
            x = R.uniform(-100, w); L = R.uniform(120, 300) * (1 + i * .25); c.move_to(x, y); c.curve_to(x + L * .3, y - 14 - i * 2, x + L * .7, y - 10, x + L, y + 5); c.stroke()
    if trees:
        for i in range(16):
            x = R.uniform(0, w * .34) if i % 2 else R.uniform(w * .86, w); q = R.uniform(60, 120); y = HZ + R.uniform(2, 12)
            c.set_source_rgb(*mix(rgb(P['hill']), rgb(P['ink']), .6))
            for j in range(3): c.move_to(x - q * (.24 - j * .06), y - q * j * .24); c.line_to(x, y - q * (.42 + j * .27)); c.line_to(x + q * (.24 - j * .06), y - q * j * .24); c.close_path(); c.fill()
    _land[key] = s; return s

def far_light(c, x, y, s=1.0, t=0.0, on=1.0, day=0.0):
    f = on * (0.86 + 0.14 * noise(t * 1.7))
    if f <= 0.01: return
    glow(c, x, y, 150 * s, SUN, .75 * f * (1 - .6 * day)); glow(c, x, y, 52 * s, SUN_L, f)
    c.arc(x, y, 9 * s, 0, 2 * math.pi); c.set_source_rgba(1, .97, .82, f); c.fill()

def ribbon_wave(c, x, y, L, w, t, wind=1.0, col=rgb('F0283C'), droop=.25, ph=0.0, n=16, edge=True):
    top, bot = [], []
    for i in range(n + 1):
        u = i / n; a = math.sin(u * 7.5 - t * 15 * wind + ph) * u
        px = x - L * u * (.98 - .05 * math.cos(t * 9)); py = y + a * L * .13 + droop * L * u * u; ww = w * (1 - .12 * u) * (0.82 + .18 * math.cos(u * 7.5 - t * 15 * wind + ph))
        top.append((px, py - ww / 2)); bot.append((px, py + ww / 2))
    tail = ((top[-1][0] + bot[-1][0]) / 2 + w * .55, (top[-1][1] + bot[-1][1]) / 2)
    c.move_to(*top[0]); [c.line_to(*p) for p in top[1:]]; c.line_to(*tail); [c.line_to(*p) for p in reversed(bot)]; c.close_path()
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    if edge: fill_stroke(c, col, max(4, w * .16))
    else: c.set_source_rgb(*col); c.fill()

def car(c, x, y, s, lights=1.0, cabin=0.0, cover=0.5, bury=0.0, hazard=0.0, ribbon=None, t=0.0, driver=None, body=TEAL, beam=True, antenna=True, shade=0.0, ground=None):
    """Side view facing right. x,y: ground under the middle; s: length in px."""
    k = s / 1000; c.save(); c.translate(x - s / 2, y); c.scale(k, k); lw = 15
    if lights > 0.02 and beam:
        g = cairo.LinearGradient(960, 0, 1900, 0); g.add_color_stop_rgba(0, 1, .93, .62, .62 * lights); g.add_color_stop_rgba(1, 1, .9, .6, 0)
        c.set_source(g); c.move_to(958, -240); c.line_to(1900, -430); c.line_to(1900, 60); c.line_to(958, -190); c.close_path(); c.fill()
    if antenna:
        c.set_line_cap(cairo.LINE_CAP_ROUND); sw = 9 * math.sin(t * 11); c.set_source_rgb(*INK); c.set_line_width(11); c.move_to(196, -468); c.curve_to(186, -560, 176 - sw * .4, -640, 168 - sw, -716); c.stroke()
        if ribbon: ribbon_wave(c, 170 - sw, -690, ribbon, 62, t)
    rr(c, -22, -134, 80, 30, 12); fill_stroke(c, rgb('B9C0DC'), 9)
    for wx in (212, 790):
        c.arc(wx, -84, 100, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    c.move_to(38, -112); c.curve_to(26, -200, 32, -270, 60, -300); c.curve_to(74, -385, 105, -462, 190, -472); c.line_to(520, -480)
    c.curve_to(590, -480, 626, -440, 694, -330); c.curve_to(792, -318, 902, -300, 948, -262); c.curve_to(980, -232, 984, -180, 972, -112); c.close_path()
    fill_stroke(c, mix(body, INK, shade), lw)
    c.save(); c.rectangle(0, -205, 1000, 110); c.clip(); c.move_to(38, -112); c.curve_to(28, -170, 30, -200, 34, -205); c.line_to(976, -205); c.curve_to(982, -180, 980, -150, 972, -112); c.close_path()
    c.set_source_rgb(*mix(mix(body, INK, .3), INK, shade)); c.fill(); c.restore()
    glass = mix(rgb('1B2154'), SUN, .78 * cabin)
    for pts in (((138, -322), (166, -424), (350, -434), (350, -322)), ((380, -322), (380, -434), (516, -436), (566, -424), (632, -322))):
        c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, glass, lw * .9)
    if driver:
        c.save(); c.move_to(380, -322); [c.line_to(*p) for p in ((380, -434), (516, -436), (566, -424), (632, -322))]; c.close_path(); c.clip(); head(c, 492, -352, 37, lw=6.5, **driver); c.restore()
    for wx in (212, 790):
        c.arc(wx, -84, 80, 0, 2 * math.pi); fill_stroke(c, rgb('2A2C52'), 13); c.arc(wx, -84, 36, 0, 2 * math.pi); fill_stroke(c, rgb('C9D0EE'), 10)
    c.set_source_rgb(*INK); c.set_line_width(9); c.move_to(365, -300); c.line_to(365, -128); c.stroke(); rr(c, 392, -282, 56, 15, 7); c.fill()
    rr(c, 930, -262, 44, 62, 16); fill_stroke(c, mix(rgb('8E97C4'), rgb('FFF3B8'), lights), 10)
    if lights > .02: glow(c, 956, -230, 190, SUN_L, .8 * lights)
    rr(c, 30, -282, 34, 64, 12); fill_stroke(c, mix(rgb('7E2338'), rgb('FF4A4A'), max(lights * .8, hazard)), 10)
    if hazard > .02:
        glow(c, 46, -250, 260, rgb('FF7A2E'), .85 * hazard); glow(c, 956, -230, 260, rgb('FF9A2E'), .85 * hazard)
    if cover > 0.01:
        h = 62 * cover; c.set_source_rgb(1, 1, 1); snowc = mix(rgb('F4F7FF'), rgb('9FB0E6'), shade)
        def cap(x0, x1, yb0, yb1, hh, seed):
            R = random.Random(seed); n = 9; c.move_to(x0, yb0)
            c.curve_to(x0 - 10, yb0 - hh * .9, x0 + 26, yb0 - hh * 1.15, x0 + 50, yb0 - hh)
            c.curve_to(lerp(x0, x1, .4), lerp(yb0, yb1, .4) - hh * 1.35, lerp(x0, x1, .7), lerp(yb0, yb1, .7) - hh * 1.05, x1 - 26, yb1 - hh * .8); c.curve_to(x1 + 12, yb1 - hh * .6, x1 + 8, yb1, x1, yb1)
            for i in range(n - 1, 0, -1):
                u = i / n; xx = lerp(x0, x1, u); yy = lerp(yb0, yb1, u); d = R.uniform(4, 20) * (.4 + cover); c.curve_to(xx + 16, yy + d, xx + 4, yy + d, xx, yy + 2)
            c.close_path(); fill_stroke(c, snowc, 11)
        cap(128, 560, -468, -476, h, 2); cap(700, 958, -326, -262, h * .8, 4)
    if bury > 0.01:
        hh = 250 * bury; c.move_to(-150, 14); c.curve_to(-80, -hh * .3, -20, -hh * 1.05, 90, -hh); c.curve_to(300, -hh * .72, 420, -hh * .5, 560, -hh * .62); c.curve_to(760, -hh * .85, 930, -hh * .95, 1010, -hh * .5); c.curve_to(1070, -hh * .2, 1130, 0, 1180, 14); c.close_path()
        g = cairo.LinearGradient(0, -hh, 0, 20); q = ground or rgb('8E9FDC'); g.add_color_stop_rgb(0, *mix(q, (1, 1, 1), .5)); g.add_color_stop_rgb(1, *q); c.set_source(g); c.fill()
    c.restore()

def sleeve(c, a, h, r, bend=1, col=TEAL, mit=EMBER):
    e = joint(*a, *h, r * 1.15, r * 1.1, bend); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for w, q in ((r * .60, INK), (r * .40, col)):
        c.set_source_rgb(*q); c.set_line_width(w); c.move_to(*a); c.line_to(*e); c.line_to(*h); c.stroke()
    d = math.atan2(h[1] - e[1], h[0] - e[0]); c.save(); c.translate(*h); c.rotate(d)
    rr(c, -r * .30, -r * .29, r * .2, r * .58, r * .08); fill_stroke(c, PAPER, r * .09)
    c.arc(r * .16, -r * .20, r * .13, 0, 2 * math.pi); fill_stroke(c, mit, r * .09)
    c.save(); c.scale(1.12, 1); c.arc(r * .12, 0, r * .27, 0, 2 * math.pi); c.restore(); fill_stroke(c, mit, r * .10); c.restore()

def bust(c, x, y, r, t=0, hands=None, shiver=0.0, bends=(1, -1), front=(True, True), blue=0.0, **face):
    """Waist-up hero. hands: offsets from the head centre in units of r."""
    sx = shiver * r * .022 * math.sin(t * 58); sy = shiver * r * .012 * math.sin(t * 47 + 1); x += sx; y += sy
    lw = r * .115; jac = mix(TEAL, rgb('3E6FD0'), blue * .7); a = ((x - r * .82, y + r * 1.75), (x + r * .82, y + r * 1.75)); hands = hands or ((-1.0, 3.2), (1.0, 3.2)); H_ = [(x + hx * r, y + hy * r) for hx, hy in hands]
    for i in (0, 1):
        if not front[i]: sleeve(c, a[i], H_[i], r, bends[i], jac)
    c.move_to(x - r * 1.18, y + r * 9); c.curve_to(x - r * 1.22, y + r * 1.9, x - r * 1.02, y + r * 1.16, x, y + r * 1.02); c.curve_to(x + r * 1.02, y + r * 1.16, x + r * 1.22, y + r * 1.9, x + r * 1.18, y + r * 9); c.close_path(); fill_stroke(c, jac, lw)
    for s in (-1, 1):
        for w, q in ((r * .30, INK), (r * .15, SUN)):
            c.set_source_rgb(*q); c.set_line_width(w); c.move_to(x + s * r * .50, y + r * 1.2); c.line_to(x + s * r * .58, y + r * 9); c.stroke()
    rr(c, x - r * .62, y + r * .86, r * 1.24, r * .42, r * .2); fill_stroke(c, mix(jac, INK, .22), lw * .9)
    head(c, x, y, r, **face)
    if blue > .01:
        c.save(); c.arc(x, y, r * .95, 0, 2 * math.pi); c.clip(); c.rectangle(x - r, y - r * .06, 2 * r, r * 1.1); c.set_source_rgba(.35, .6, 1, .42 * blue); c.fill(); c.restore()
    for i in (0, 1):
        if front[i]: sleeve(c, a[i], H_[i], r, bends[i], jac)

def breath(c, x, y, r, t, period=1.5, a=.5):
    u = (t % period) / period
    for i in range(5):
        v = clamp(u * 1.35 - i * .07)
        if v > 0: c.arc(x + r * (.3 + 1.7 * v + i * .06), y - r * (.10 + .55 * v * v) + math.sin(i * 2 + t) * r * .06, r * (.09 + .30 * v), 0, 2 * math.pi); c.set_source_rgba(.88, .94, 1, a * (1 - v) * .8); c.fill()

def frost(c, x0, y0, w, h, amt, seed=3):
    if amt <= .01: return
    R = random.Random(seed); c.save(); rr(c, x0, y0, w, h, 90); c.clip()
    for cx, cy in ((x0, y0), (x0 + w, y0), (x0, y0 + h), (x0 + w, y0 + h)):
        g = cairo.RadialGradient(cx, cy, 0, cx, cy, 380 * amt + 60); g.add_color_stop_rgba(0, .92, .97, 1, .92 * amt); g.add_color_stop_rgba(.6, .85, .94, 1, .45 * amt); g.add_color_stop_rgba(1, .8, .9, 1, 0); c.set_source(g); c.paint()
        dx, dy = (1 if cx == x0 else -1), (1 if cy == y0 else -1); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for _ in range(9):
            a = R.uniform(.1, 1.45); L = R.uniform(120, 330) * amt; ex, ey = cx + dx * math.cos(a) * L, cy + dy * math.sin(a) * L; c.set_source_rgba(1, 1, 1, .75 * amt); c.set_line_width(4); c.move_to(cx, cy); c.line_to(ex, ey); c.stroke()
            for q in (.35, .55, .75):
                px, py = lerp(cx, ex, q), lerp(cy, ey, q)
                for sg in (-1, 1): b = math.atan2(ey - cy, ex - cx) + sg * .8; c.set_line_width(3); c.move_to(px, py); c.line_to(px + math.cos(b) * L * .16, py + math.sin(b) * L * .16); c.stroke()
    c.restore()

WIN = (118, 395, 846, 700)
def cabin(c, t, tod='night', warm=0.0, fr=0.3, light=None, sn=1.0, gifts=True, wheel=True, gap=0.0, wind=1.0):
    """Inside the car, looking across the driver's seat. Hero sits at about (455, 1010), r 185."""
    c.set_source_rgb(*mix(rgb('1C1946'), rgb('4A2B4E'), warm)); c.paint()
    x, y, w, h = WIN; c.save(); rr(c, x, y, w, h, 96); c.clip()
    blit(c, land(tod), -110, -70 + 0 * t)
    if light: far_light(c, light[0], light[1], light[2], t)
    snow(c, t, wind, 1.0, sn, (0, 1), .8)
    g = cairo.LinearGradient(x, y, x + w, y + h); g.add_color_stop_rgba(0, 1, 1, 1, .13); g.add_color_stop_rgba(.35, 1, 1, 1, .02); g.add_color_stop_rgba(.5, 1, 1, 1, .09); g.add_color_stop_rgba(.7, 1, 1, 1, 0); c.set_source(g); c.paint()
    c.restore(); frost(c, x, y, w, h, fr)
    if gap > 0: c.save(); rr(c, x, y, w, h, 96); c.clip(); c.rectangle(x, y, w, gap); c.set_source_rgb(*mix(rgb(TOD[tod]['sky'][0]), (1, 1, 1), .1)); c.fill(); c.rectangle(x, y + gap - 7, w, 9); c.set_source_rgba(.9, .97, 1, .9); c.fill(); c.restore()
    rr(c, x, y, w, h, 96); c.set_source_rgb(*INK); c.set_line_width(40); c.stroke_preserve(); c.set_source_rgb(*mix(rgb('3A3478'), rgb('7A4660'), warm)); c.set_line_width(16); c.stroke()
    # door
    c.rectangle(0, y + h + 34, W, H); c.set_source_rgb(*mix(rgb('2C2766'), rgb('5E3654'), warm)); c.fill(); c.rectangle(0, y + h + 34, W, 16); c.set_source_rgb(*INK); c.fill()
    if gifts:
        for gx, gy, gs, col, rb in ((70, 1250, 190, rgb('39A96B'), SUN), (-40, 1400, 230, rgb('E9E2F5'), rgb('F0283C'))): gift(c, gx, gy, gs, col, rb)
    # seat
    rr(c, 205, 905, 470, 1100, 130); fill_stroke(c, mix(rgb('4A4396'), rgb('8E4F68'), warm), 22); rr(c, 300, 780, 280, 190, 70); fill_stroke(c, mix(rgb('544CA6'), rgb('9A5870'), warm), 22)
    if wheel: steering(c, warm)

def steering(c, warm=0.0):
    c.save(); c.translate(1000, 1500); c.scale(.62, 1)
    for w, q in ((74, INK), (44, mix(rgb('5A53B0'), rgb('A8607A'), warm))): c.set_source_rgb(*q); c.set_line_width(w); c.arc(0, 0, 285, 0, 2 * math.pi); c.stroke()
    c.restore(); c.move_to(980, 1460); c.line_to(1080, 1440); c.line_to(1080, 1560); c.line_to(980, 1540); c.close_path(); fill_stroke(c, mix(rgb('453E90'), rgb('8E4F68'), warm), 18)

def gift(c, x, y, s, col, rb, bow=1.0, wob=0.0):
    c.save(); c.translate(x + s / 2, y + s); c.rotate(wob); c.translate(-s / 2, -s); lw = s * .065
    rr(c, 0, s * .22, s, s * .78, s * .05); fill_stroke(c, col, lw); rr(c, -s * .05, 0, s * 1.1, s * .28, s * .05); fill_stroke(c, mix(col, (1, 1, 1), .18), lw)
    if bow > 0.02:
        c.rectangle(s * .40, s * .02, s * .20, s * .96); c.set_source_rgb(*rb); c.fill(); c.set_source_rgb(*INK); c.set_line_width(lw * .55); c.move_to(s * .4, s * .02); c.line_to(s * .4, s * .98); c.move_to(s * .6, s * .02); c.line_to(s * .6, s * .98); c.stroke()
        for d in (-1, 1): c.move_to(s * .5, 0); c.curve_to(s * .5 + d * s * .12, -s * .36 * bow, s * .5 + d * s * .52 * bow, -s * .30 * bow, s * .5 + d * s * .40 * bow, -s * .05); c.curve_to(s * .5 + d * s * .3, s * .03, s * .5 + d * s * .1, s * .02, s * .5, 0); c.close_path(); fill_stroke(c, rb, lw * .8)
        c.arc(s * .5, -s * .01, s * .075, 0, 2 * math.pi); fill_stroke(c, rb, lw * .8)
    c.restore()

def trucker(c, x, y, r, mood='calm', look=(0, 0), talk=0.0, blink=0.0, point=None, pointl=None, t=0.0):
    """The plow driver, waist up."""
    lw = r * .115; vest = rgb('D8F03C')
    a = ((x - r * 1.0, y + r * 1.8), (x + r * 1.0, y + r * 1.8))
    c.move_to(x - r * 1.42, y + r * 9); c.curve_to(x - r * 1.46, y + r * 1.9, x - r * 1.15, y + r * 1.16, x, y + r * 1.02); c.curve_to(x + r * 1.15, y + r * 1.16, x + r * 1.46, y + r * 1.9, x + r * 1.42, y + r * 9); c.close_path(); fill_stroke(c, rgb('35427E'), lw)
    for s in (-1, 1):
        c.move_to(x + s * r * .30, y + r * 1.12); c.line_to(x + s * r * .98, y + r * 1.30); c.line_to(x + s * r * 1.1, y + r * 9); c.line_to(x + s * r * .10, y + r * 9); c.line_to(x + s * r * .10, y + r * 1.9); c.close_path(); fill_stroke(c, vest, lw * .8)
        c.rectangle(x + (r * .14 if s > 0 else -r * 1.05), y + r * 2.5, r * .91, r * .26); c.set_source_rgb(*rgb('E8ECF5')); c.fill()
    c.arc(x, y, r, 0, 2 * math.pi); fill_stroke(c, rgb('F3C6A5'), lw)
    lx, ly = look[0] * r * .13, look[1] * r * .1
    # beard and moustache
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.move_to(x - r * .97, y + r * .12); c.curve_to(x - r * .98, y + r * .98, x - r * .5, y + r * 1.42, x, y + r * 1.42); c.curve_to(x + r * .5, y + r * 1.42, x + r * .98, y + r * .98, x + r * .97, y + r * .12); c.curve_to(x + r * .7, y + r * .52, x + r * .4, y + r * .38, x, y + r * .40); c.curve_to(x - r * .4, y + r * .38, x - r * .7, y + r * .52, x - r * .97, y + r * .12); c.close_path(); fill_stroke(c, rgb('D9DCE8'), lw)
    c.set_source_rgb(*INK); c.set_line_width(lw * .8); c.set_line_cap(cairo.LINE_CAP_ROUND); my = y + r * .74
    if talk > .08: c.save(); c.translate(x + lx, my); c.scale(1.1, .3 + .8 * talk); c.arc(0, 0, r * .16, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*mix(INK, EMBER, .25)); c.fill()
    elif mood == 'grim': c.move_to(x - r * .18, my + r * .03); c.line_to(x + r * .18, my + r * .03); c.stroke()
    else: c.arc(x, my - r * .10, r * .22, math.pi * .2, math.pi * .8); c.stroke()
    c.arc(x + lx * 1.4, y + r * .28 + ly, r * .15, 0, 2 * math.pi); fill_stroke(c, rgb('F0A98C'), lw * .7)
    for s in (-1, 1):
        px, py = x + s * r * .38 + lx, y + r * .02 + ly; c.set_source_rgb(*INK)
        if blink > .6: c.set_line_width(lw * .8); c.move_to(px - r * .1, py); c.line_to(px + r * .1, py); c.stroke()
        else: c.arc(px, py, r * .115, 0, 2 * math.pi); c.fill()
        c.set_source_rgb(*rgb('D9DCE8')); c.set_line_width(lw * 1.35); dy = (.10 if mood == 'grim' else -.02) * r; c.move_to(px - s * r * .18, py - r * .27 + dy); c.line_to(px + s * r * .2, py - r * .27 - dy * .3); c.stroke()
    # cap
    c.move_to(x - r * 1.02, y - r * .24); c.curve_to(x - r * 1.05, y - r * 1.02, x - r * .55, y - r * 1.26, x, y - r * 1.26); c.curve_to(x + r * .55, y - r * 1.26, x + r * 1.05, y - r * 1.02, x + r * 1.02, y - r * .24); c.close_path(); fill_stroke(c, rgb('3F62D8'), lw)
    c.move_to(x - r * 1.10, y - r * .22); c.curve_to(x - r * .6, y - r * .46, x + r * .6, y - r * .46, x + r * 1.10, y - r * .22); c.curve_to(x + r * .7, y - r * .02, x - r * .7, y - r * .02, x - r * 1.10, y - r * .22); c.close_path(); fill_stroke(c, rgb('2D48A8'), lw)
    rr(c, x - r * .34, y - r * .98, r * .68, r * .42, r * .1); fill_stroke(c, PAPER, lw * .7); text(c, 'PLOW', x, y - r * .68, r * .27, INK)
    if point: sleeve(c, a[1], (x + point[0] * r, y + point[1] * r), r, -1, rgb('35427E'), rgb('6B4A3A'))
    if pointl: sleeve(c, a[0], (x + pointl[0] * r, y + pointl[1] * r), r, 1, rgb('35427E'), rgb('6B4A3A'))

def plow_front(c, x, y, s, t, light=1.0, beacon=True):
    """Snowplow seen head on; s is blade width."""
    k = s / 1000; c.save(); c.translate(x, y); c.scale(k, k); lw = 18
    b = .5 + .5 * math.sin(t * 13)
    if beacon: glow(c, 0, -905, 420, rgb('FFB02E'), .35 + .55 * b)
    rr(c, -300, -800, 600, 660, 60); fill_stroke(c, rgb('FF7A2E'), lw); rr(c, -250, -745, 500, 265, 40); fill_stroke(c, rgb('27356F'), lw * .9)
    c.move_to(-210, -500); c.line_to(-90, -725); c.line_to(-20, -725); c.line_to(-140, -500); c.close_path(); c.set_source_rgba(1, 1, 1, .16); c.fill()
    rr(c, -62, -892, 124, 92, 30); fill_stroke(c, mix(rgb('C96A00'), rgb('FFD45A'), b), lw * .8)
    for i in range(4): rr(c, -150, -440 + i * 46, 300, 22, 11); c.set_source_rgb(*INK); c.fill()
    for d in (-1, 1): c.arc(d * 228, -370, 58, 0, 2 * math.pi); fill_stroke(c, rgb('FFF7D0'), lw * .8)
    c.move_to(-500, -262); c.curve_to(-300, -318, 300, -318, 500, -262); c.curve_to(470, -160, 474, -60, 512, 20); c.curve_to(300, -14, -300, -14, -512, 20); c.curve_to(-474, -60, -470, -160, -500, -262); c.close_path(); fill_stroke(c, SUN, lw)
    c.save(); c.move_to(-504, -70); c.curve_to(-300, -104, 300, -104, 504, -70); c.line_to(512, 14); c.curve_to(300, -20, -300, -20, -512, 14); c.close_path(); c.clip()
    for i in range(-9, 10): c.move_to(i * 74, 60); c.line_to(i * 74 + 40, 60); c.line_to(i * 74 + 130, -140); c.line_to(i * 74 + 90, -140); c.close_path(); c.set_source_rgb(*INK); c.fill()
    c.restore()
    R = random.Random(3)
    for d in (-1, 1):
        for i in range(16):
            u = ((t * 1.5 + i / 16 + (d > 0) * .03) % 1); px = d * (470 + 420 * u + 60 * math.sin(i)); py = -60 - 420 * u * (1 - u) * (1 + .5 * math.sin(i * 1.7)) - 40 * math.cos(i); c.arc(px, py, 78 * (1 - u * .55), 0, 2 * math.pi); c.set_source_rgba(.97, .98, 1, .95 * (1 - u)); c.fill()
    for d in (-1, 1) if light > .01 else ():
        glow(c, d * 228, -370, 520, rgb('FFF1B0'), .95 * light); glow(c, d * 228, -370, 150, (1, 1, 1), light)
    c.restore()
