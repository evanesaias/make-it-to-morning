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

def bust(c, x, y, r, t=0, hands=None, shiver=0.0, bends=(1, -1), front=(True, True), blue=0.0, pack=True, **face):
    """Waist-up hero. hands: offsets from the head centre in units of r. pack: the yellow straps of his backpack (without it a zip)."""
    sx = shiver * r * .022 * math.sin(t * 58); sy = shiver * r * .012 * math.sin(t * 47 + 1); x += sx; y += sy
    lw = r * .115; jac = mix(TEAL, rgb('3E6FD0'), blue * .7); a = ((x - r * .82, y + r * 1.75), (x + r * .82, y + r * 1.75)); hands = hands or ((-1.0, 3.2), (1.0, 3.2)); H_ = [(x + h[0] * r, y + h[1] * r) if h else None for h in hands]      # None: no arm on that side (the scene draws its own)
    for i in (0, 1):
        if H_[i] and not front[i]: sleeve(c, a[i], H_[i], r, bends[i], jac)
    c.move_to(x - r * 1.18, y + r * 9); c.curve_to(x - r * 1.22, y + r * 1.9, x - r * 1.02, y + r * 1.16, x, y + r * 1.02); c.curve_to(x + r * 1.02, y + r * 1.16, x + r * 1.22, y + r * 1.9, x + r * 1.18, y + r * 9); c.close_path(); fill_stroke(c, jac, lw)
    for s in (-1, 1) if pack else ():
        for w, q in ((r * .30, INK), (r * .15, SUN)):
            c.set_source_rgb(*q); c.set_line_width(w); c.move_to(x + s * r * .50, y + r * 1.2); c.line_to(x + s * r * .58, y + r * 9); c.stroke()
    if not pack: line(c, [(x, y + r * 1.2), (x, y + r * 9)], r * .075, mix(jac, INK, .62)); rr(c, x - r * .07, y + r * 1.50, r * .14, r * .30, r * .06); fill_stroke(c, SUN, r * .055)
    rr(c, x - r * .62, y + r * .86, r * 1.24, r * .42, r * .2); fill_stroke(c, mix(jac, INK, .22), lw * .9)
    head(c, x, y, r, **face)
    if blue > .01:
        c.save(); c.arc(x, y, r * .95, 0, 2 * math.pi); c.clip(); c.rectangle(x - r, y - r * .06, 2 * r, r * 1.1); c.set_source_rgba(.35, .6, 1, .42 * blue); c.fill(); c.restore()
    for i in (0, 1):
        if H_[i] and front[i]: sleeve(c, a[i], H_[i], r, bends[i], jac)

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

# ---------- helpers every episode uses ----------
def punch(u, k=.05): return 1 + k * (1 - out_cubic(u / .35))
def talk_amt(o, t):
    for w, a, b in o.words:
        if a <= t < b: return abs(math.sin((t - a) * 19)) * .9 + .1
    return 0
def puff(c, x, y, r, col, a): c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill()
def poly(c, pts, close=True):
    c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]
    if close: c.close_path()
def oval(c, x, y, a, b, rot=0): c.new_path(); c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(.01, a), max(.01, b)); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
def line(c, pts, w, col, a=1.0): poly(c, pts, False); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_width(w); c.set_source_rgba(*col, a); c.stroke()
def fillc(c, col, a=1.0): c.set_source_rgba(*(rgb(col) if isinstance(col, str) else col), a); c.fill()
def clock(keys):
    """keys: (video second, minute of the night). Returns minute(t) with a soft jump on big leaps."""
    def minute(t):
        for (a, x), (b, y) in zip(keys, keys[1:]):
            if t <= b: return lerp(x, y, ease(ramp(t, a, b)) if y - x > 40 else ramp(t, a, b))
        return keys[-1][1]
    return minute
def moon(c, x, y, r):
    glow(c, x, y, r * 3.6, rgb('BFC7FF'), .4); c.arc(x, y, r, 0, 2 * math.pi); fillc(c, 'EEF0FF')
    for dx, dy, q in ((-.32, -.2, .2), (.27, .24, .27), (.2, -.46, .12), (-.3, .43, .13)): c.arc(x + dx * r, y + dy * r, q * r, 0, 2 * math.pi); fillc(c, 'CDD2F4')
def title_words(c, u, y=780):
    """CAN YOU / MAKE IT TO / MORNING? in the channel lettering, popping in. y is the middle of the block."""
    k = out_back(u / .24, 1.7); g = cairo.LinearGradient(0, y - 20, 0, y + 180)
    for q, col in ((0, 'FFE79A'), (.45, 'FFC23D'), (1, 'FF6438')): g.add_color_stop_rgb(q, *rgb(col))
    with Cam(c, max(.02, k), CX, y, rot=-.03 * (1 - ease(u / .3))):
        text(c, 'CAN YOU', CX, y - 220, 96, PAPER, stroke=14); text(c, 'MAKE IT TO', CX, y - 60, 158, PAPER, stroke=20, track=2); text(c, 'MORNING?', CX, y + 125, 188, source=g, stroke=21, track=1)

def arm3(c, a, e, h, r, col=TEAL, mit=EMBER):
    """Sleeve through a chosen elbow: shoulder a, elbow e, mitten h."""
    for w, q in ((r * .60, INK), (r * .40, col)): line(c, [a, e, h], w, q)
    d = math.atan2(h[1] - e[1], h[0] - e[0]); c.save(); c.translate(*h); c.rotate(d); rr(c, -r * .30, -r * .29, r * .2, r * .58, r * .08); fill_stroke(c, PAPER, r * .09)
    c.save(); c.scale(1.12, 1); c.arc(r * .12, 0, r * .27, 0, 2 * math.pi); c.restore(); fill_stroke(c, mit, r * .10); c.restore()

def sit(c, x, y, s, t=0, hug=1.0, rock=0.0, cross=False, lift=0.0, **face):
    """Hero sitting on the floor facing us. x,y: floor under him; s: sitting height. hug: arms round the knees; cross: legs crossed, mittens on knees."""
    r = s * .27; x += rock * s * .02 * math.sin(t * 2.1); lw = r * .115; hy = y - s + r * 1.34 - lift; br = .5 + .5 * math.sin(t * 2.2)
    top = hy + r * 1.0; c.new_path(); c.move_to(x - s * .23, y - s * .02); c.curve_to(x - s * .30, y - s * .22, x - s * .27, top + r * .1, x, top - r * .02); c.curve_to(x + s * .27, top + r * .1, x + s * .30, y - s * .22, x + s * .23, y - s * .02); c.close_path(); fill_stroke(c, TEAL, lw)
    for k in (-1, 1): line(c, [(x + k * r * .50, top + r * .22), (x + k * r * .56, y - s * .16)], r * .28, INK); line(c, [(x + k * r * .50, top + r * .22), (x + k * r * .56, y - s * .16)], r * .14, SUN)
    if cross:
        for k in (1, -1):
            a, b, d = (x + k * s * .10, y - s * .08), (x + k * s * .43, y - s * .10), (x - k * s * .10, y - s * .015)
            line(c, [a, b, d], s * .145, INK); line(c, [a, b, d], s * .10, rgb('3A3F70')); c.save(); c.translate(d[0] - k * s * .03, d[1]); rr(c, -s * .10, -s * .045, s * .20, s * .09, s * .04); fill_stroke(c, EMBER, lw * .8); c.restore()
        for k in (-1, 1): arm3(c, (x + k * s * .21, top + r * .62), (x + k * s * .36, y - s * .34), (x + k * s * .37, y - s * .17), r * .86)
    else:
        for k in (-1, 1):
            a, b, d = (x + k * s * .13, y - s * .06), (x + k * s * .20, y - s * .33), (x + k * s * .25, y - s * .02)
            line(c, [a, b, d], s * .15, INK); line(c, [a, b, d], s * .105, rgb('3A3F70')); c.save(); c.translate(d[0] + k * s * .02, d[1]); rr(c, -s * .095, -s * .05, s * .19, s * .10, s * .04); fill_stroke(c, EMBER, lw * .8); c.restore()
        for k in (-1, 1): arm3(c, (x + k * s * .225, top + r * .60), (x + k * s * lerp(.38, .335, hug), y - s * lerp(.22, .235, hug)), (x + k * s * lerp(.38, .10, hug), y - s * lerp(.05, .215, hug)), r * .80)
    rr(c, x - r * .62, hy + r * .84, r * 1.24, r * .40, r * .2); fill_stroke(c, mix(TEAL, INK, .22), lw * .9); face.setdefault('halo', False); head(c, x, hy, r, lw=lw, **face)
    return dict(head=(x, hy), r=r)

def xtree(c, x, y, s, on=1.0, t=0.0, seed=4, dark=0.0):
    """Christmas tree, base at x,y, height s. on: 0..1 brightness of the bulbs."""
    BUL = [rgb(q) for q in ('FF4D5E', 'FFC23D', '4DB8FF', '5CF08A', 'FF7AD0')]; R = random.Random(seed)
    if on > .02:
        for i, (dx, dy) in enumerate(((-.2, -.35), (.2, -.3), (0, -.62), (-.1, -.12), (.14, -.55))): glow(c, x + dx * s, y + dy * s, s * .62, BUL[i], .30 * on)
    rr(c, x - s * .07, y - s * .12, s * .14, s * .13, s * .02); fill_stroke(c, mix(rgb('8A4B3A'), INK, dark), s * .02); G = mix(mix(rgb('1C5A4C'), rgb('2F8F63'), on), INK, dark)
    for i in range(4):
        w = s * (.37 - i * .075); yy = y - s * (.10 + i * .185); h = s * .32; c.new_path(); c.move_to(x, yy - h); c.line_to(x + w, yy)
        for j in range(5): a = x + w - (j + 1) * 2 * w / 5; c.curve_to(a + 2 * w / 5 * .7, yy + s * .035, a + 2 * w / 5 * .3, yy + s * .035, a, yy)
        c.close_path(); fill_stroke(c, G, s * .022)
    for i in range(26):
        v = R.random(); w = s * .33 * (1 - v) * .92; bx = x + R.uniform(-w, w); by = y - s * (.14 + .74 * v); col = BUL[i % 5]; c.arc(bx, by, s * .017, 0, 2 * math.pi); fillc(c, mix(mix(col, INK, .72), col, on))
        if on > .02: glow(c, bx, by, s * .07, col, .8 * on)
    c.save(); c.translate(x, y - s * .99); c.new_path()
    for i in range(10): a = -math.pi / 2 + i * math.pi / 5; q = s * (.065 if i % 2 == 0 else .028); c.line_to(math.cos(a) * q, math.sin(a) * q)
    c.close_path(); fill_stroke(c, mix(rgb('6A5A3A'), SUN, on), s * .016); c.restore()
    if on > .02: glow(c, x, y - s * .99, s * .22, SUN, .8 * on)

# ---------- phone, forest, wild cat, deer ----------
def phone(c, x, y, s, rot, screen, on=1.0):
    """Phone held upright. screen(c) draws inside a 552 x 1052 space centred on 0,0."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); rr(c, -310, -560, 620, 1120, 92); fill_stroke(c, rgb('2B2F5C'), 24)
    c.save(); rr(c, -276, -526, 552, 1052, 66); c.clip(); c.set_source_rgb(*mix(rgb('0B0C22'), rgb('F3F5FF'), on)); c.paint()
    if on > .02: screen(c)
    c.restore(); rr(c, -276, -526, 552, 1052, 66); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke(); c.restore()
def two_hands(c, y=1390):
    for s, x in ((-1, 196), (1, 880)):
        c.save(); c.translate(x, y); c.rotate(s * .25); c.save(); c.scale(.8, 1); c.arc(0, 0, 150, 0, 2 * math.pi); c.restore(); fill_stroke(c, EMBER, 22); rr(c, -110, 120, 220, 90, 40); fill_stroke(c, PAPER, 20); rr(c, -130, 180, 260, 700, 60); fill_stroke(c, TEAL, 22); c.restore()

WOOD = {
 'night': dict(sky=['06101F', '10294F', '2C6590'], far='1D4A68', mid='123450', near='081B2D', g=('235070', '0B2136'), tr=('8FAAB8', '3D5A6E')),
 'deep':  dict(sky=['030913', '081D35', '17445A'], far='11364B', mid='0B2638', near='051421', g=('163A50', '07182A'), tr=('5C7686', '26404F')),
 'dawn':  dict(sky=['34347E', 'B8518E', 'FF8F5E', 'FFDC94'], far='C2687F', mid='7C3F6B', near='38234E', g=('D88C70', '6A3F60'), tr=('FFE6BC', 'DD9C7C')),
}
def pine(c, x, y, s, col, seed=0):
    R = random.Random(seed); n = 7; tw = s * .024; c.set_source_rgb(*col); c.new_path(); c.move_to(x, y - s); side = []
    for sd in (1, -1):
        P = []
        for i in range(1, n + 1): w = s * (.035 + .205 * (i / n) ** .9) * R.uniform(.88, 1.12); yy = y - s + s * .86 * i / n; P += [(x + sd * w, yy + s * .030), (x + sd * w * (.50 if i < n else .30), yy - s * .010)]
        side.append(P)
    [c.line_to(*p) for p in side[0]]; c.line_to(x + tw, y - s * .10); c.line_to(x + tw * 1.5, y + s * .02); c.line_to(x - tw * 1.5, y + s * .02); c.line_to(x - tw, y - s * .10); [c.line_to(*p) for p in side[1][::-1]]; c.close_path(); c.fill()
_wood = {}
def woods(tod='night', seed=3, hz=940, trail=True, gap=1.0, w=1300, h=H, sky=True):
    """Forest with a trail running away from us, centre x = 650 (blit at -110). gap: how open the middle is. sky=False leaves the sky clear, to put a sun behind the trees."""
    key = (tod, seed, hz, trail, gap, sky)
    if key in _wood: return _wood[key]
    P = WOOD[tod]; s, c = surface(w, h, not sky); R = random.Random(seed); n = len(P['sky'])
    if sky: vgrad(c, [(i / (n - 1), q) for i, q in enumerate(P['sky'])], 0, hz + 20, w, h)
    if tod != 'dawn':
        for _ in range(150): c.arc(R.uniform(0, w), R.uniform(0, hz - 200), R.uniform(1, 2.7), 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, R.uniform(.2, .85)); c.fill()
    c.move_to(-10, hz + 40); ph = [R.uniform(0, 6) for _ in range(3)]
    for x in range(-10, w + 31, 20): u = x / w; c.line_to(x, hz - 150 - 70 * math.sin(u * 5 + ph[0]) - 34 * math.sin(u * 13 + ph[1]))
    c.line_to(w + 20, hz + 40); c.close_path(); fillc(c, mix(rgb(P['sky'][-1]), rgb(P['far']), .45))
    for i in range(52): x = i * w / 50 + R.uniform(-14, 14); pine(c, x, hz + 14, R.uniform(110, 210), mix(rgb(P['far']), rgb(P['sky'][-1]), R.uniform(0, .22)), i)
    g = cairo.LinearGradient(0, hz, 0, h); g.add_color_stop_rgb(0, *rgb(P['g'][0])); g.add_color_stop_rgb(1, *rgb(P['g'][1])); c.rectangle(0, hz, w, h - hz); c.set_source(g); c.fill()
    if trail:
        c.new_path(); c.move_to(650 - 14, hz + 4); c.curve_to(650 - 90, hz + 120, 650 + 40, hz + 200, 650 - 150, hz + 420); c.curve_to(650 - 260, hz + 600, 650 - 330, hz + 800, 650 - 380, h + 40); c.line_to(650 + 400, h + 40); c.curve_to(650 + 340, hz + 760, 650 + 260, hz + 560, 650 + 190, hz + 420); c.curve_to(650 + 130, hz + 230, 650 + 20, hz + 130, 650 + 14, hz + 4); c.close_path()
        g = cairo.LinearGradient(0, hz, 0, h); g.add_color_stop_rgb(0, *rgb(P['tr'][0])); g.add_color_stop_rgb(1, *rgb(P['tr'][1])); c.set_source(g); c.fill()
        for _ in range(46): v = R.random() ** 1.4; y = hz + 30 + (h - hz) * v; q = 20 + 330 * v; oval(c, 650 + R.uniform(-q, q) * .8, y, 3 + 16 * v * R.uniform(.5, 1), 2 + 5 * v); fillc(c, INK, .16)
    for i in range(30):
        x = R.uniform(-30, w + 30); d = abs(x - 650) / 650
        if d < .30 * gap: continue
        pine(c, x, hz + 20 + 60 * R.random() + 70 * d, R.uniform(330, 560) * (.7 + .5 * d), mix(rgb(P['mid']), rgb(P['far']), R.uniform(0, .35)), 100 + i)
    for i in range(130):
        v = R.random() ** 1.3; y = hz + 40 + (h - hz) * v; x = R.uniform(0, w); q = 60 + 400 * v
        if abs(x - 650) < q: continue
        k = 10 + 30 * v; line(c, [(x - k * .4, y - k), (x, y), (x + k * .35, y - k * 1.1)], 2 + 4 * v, mix(rgb(P['g'][0]), rgb(P['g'][1]), v * .8 + .3 if v < .9 else 1), .9)
    for sd in (0, 1):
        for i in range(4): x = (R.uniform(-60, 150) if sd == 0 else R.uniform(w - 150, w + 60)); pine(c, x, hz + 210 + 130 * i, R.uniform(760, 980), mix(rgb(P['near']), rgb(P['mid']), .22 - .06 * i), 200 + sd * 10 + i)
    _wood[key] = s; return s
def spot(c, x, y, r, dark=.72, soft=.35, col=(.01, .02, .06), warm=.20):
    """Night everywhere except a soft round pool of torch light."""
    c.push_group(); c.set_source_rgba(*col, dark); c.paint(); c.set_operator(cairo.OPERATOR_DEST_OUT); g = cairo.RadialGradient(x, y, r * (1 - soft), x, y, r); g.add_color_stop_rgba(0, 0, 0, 0, 1); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); c.arc(x, y, r, 0, 2 * math.pi); c.fill(); c.set_operator(cairo.OPERATOR_OVER); m = c.pop_group(); c.set_source(m); c.paint(); glow(c, x, y, r, (1, .95, .78), warm)

FUR, FUR_D, FUR_L, CATEYE = rgb('D89B5E'), rgb('A96C3F'), rgb('F8E6CB'), rgb('DDF56E')
def lion_head(c, x, y, r, look=(0, 0), ear=0.0, mouth=0.0, wide=0.0, lit=1.0, eyes=.7, pupil=.5, tilt=0.0, blink=0.0):
    """Mountain lion face to face. ear: 0 up, 1 flat; mouth: 0 shut, 1 snarl; wide: startled eyes; lit: how much light is on the fur."""
    q = lambda col: mix((.03, .06, .12), rgb(col) if isinstance(col, str) else col, .16 + .84 * lit); lw = .085; ink = mix((.01, .02, .05), INK, lit)
    fs = lambda col, k=1.0: fill_stroke(c, col, lw * k, ink)
    if eyes > .02: glow(c, x, y - r * .1, r * 1.9, CATEYE, .16 * eyes)
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r)
    for k in (-1, 1):
        c.save(); c.translate(k * lerp(.64, .92, ear), lerp(-.72, -.36, ear)); c.rotate(k * lerp(.22, 1.30, ear)); c.scale(1, lerp(1, .82, ear))
        c.new_path(); c.move_to(-.31, .26); c.curve_to(-.36, -.26, -.17, -.48, 0, -.48); c.curve_to(.17, -.48, .36, -.26, .31, .26); c.close_path(); fs(q('8A5640')); c.new_path(); c.move_to(-.17, .22); c.curve_to(-.20, -.12, -.09, -.29, 0, -.29); c.curve_to(.09, -.29, .20, -.12, .17, .22); c.close_path(); fillc(c, q('F0BFA0')); c.restore()
    def skull():
        c.new_path(); c.move_to(0, -.93); c.curve_to(.44, -.95, .82, -.66, .90, -.22); c.curve_to(.98, .02, 1.12, .20, 1.00, .36); c.curve_to(.92, .62, .74, .70, .58, .84); c.curve_to(.40, 1.0, .20, 1.06, 0, 1.06); c.curve_to(-.20, 1.06, -.40, 1.0, -.58, .84); c.curve_to(-.74, .70, -.92, .62, -1.00, .36); c.curve_to(-1.12, .20, -.98, .02, -.90, -.22); c.curve_to(-.82, -.66, -.44, -.95, 0, -.93); c.close_path()
    skull(); fs(q(FUR)); c.save(); skull(); c.clip()
    for k in (-1, 1): oval(c, k * .98, .30, .34, .80); fillc(c, q(FUR_D), .55)
    oval(c, 0, -.98, .52, .36); fillc(c, q(FUR_D), .45); poly(c, [(-.13, -.40), (.13, -.40), (.19, .30), (-.19, .30)]); fillc(c, q(mix(FUR, FUR_L, .30)))
    for k in (-1, 1): oval(c, k * .36, -.37, .20, .105, k * .22); fillc(c, q(FUR_L), .95); oval(c, k * .43, .10, .25, .13, k * .5); fillc(c, q(FUR_L), .75)
    c.restore()
    # jaw, then the two muzzle pads with their dark corners
    m = mouth; oval(c, 0, .80 + .16 * m, .33, .21 + .06 * m); fs(q(FUR_L), .8)
    if m > .05:
        c.new_path(); c.move_to(-.36, .58); c.curve_to(-.30, .60 + .62 * m, .30, .60 + .62 * m, .36, .58); c.close_path(); fs(q('5A1C2C'), .7); oval(c, 0, .66 + .34 * m, .16, .10 * m); fillc(c, q('E98C8C'))
        for k in (-1, 1): poly(c, [(k * .29, .58), (k * .17, .58), (k * .225, .58 + .30 * m)]); fs((1, 1, .94), .45); poly(c, [(k * .20, .60 + .44 * m), (k * .12, .60 + .47 * m), (k * .16, .60 + .27 * m)]); fs((1, 1, .94), .4)
    for k in (-1, 1): oval(c, k * .47, .38, .17, .22, k * .35); fillc(c, q('4A2F33'), .92); oval(c, k * .235, .50, .295, .225, k * .10); fs(q(FUR_L), .85)
    for k in (-1, 1): [(c.arc(k * (.20 + .11 * i), .50 + .05 * (i % 2), .021, 0, 2 * math.pi), fillc(c, ink)) for i in range(3)]
    c.new_path(); c.move_to(-.19, .19); c.curve_to(-.10, .12, .10, .12, .19, .19); c.curve_to(.17, .33, .06, .40, 0, .42); c.curve_to(-.06, .40, -.17, .33, -.19, .19); c.close_path(); fs(q('E08484'), .75); oval(c, -.05, .20, .07, .03); fillc(c, (1, 1, 1), .5 * lit)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*ink); c.set_line_width(lw * .62); c.move_to(0, .42); c.line_to(0, .55); c.stroke()
    for k in (-1, 1):
        for i in range(3): c.new_path(); c.move_to(k * .40, .48 + .05 * i); c.curve_to(k * .8, .40 + .10 * i, k * 1.1, .38 + .15 * i, k * 1.36, .34 + .21 * i); c.set_source_rgba(1, 1, 1, .20 + .60 * lit); c.set_line_width(.020); c.stroke()
    h = 1 + .55 * wide
    for k in (-1, 1):
        c.save(); c.translate(k * .435, -.11); c.scale(k, 1)
        def lid(): c.new_path(); c.move_to(-.27, .12); c.curve_to(-.14, -.17 * h, .13, -.25 * h, .29, -.10); c.curve_to(.21, .13 * h, -.04, .20 * h, -.27, .12); c.close_path()
        if blink > .5: c.new_path(); c.move_to(-.27, .10); c.curve_to(-.1, .16, .14, .10, .29, -.06); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
        else:
            lid(); c.set_source_rgb(*ink); c.set_line_width(lw * 2.1); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); c.save(); lid(); c.clip(); lid(); fillc(c, mix(mix(CATEYE, INK, .40 * (1 - lit)), CATEYE, eyes)); oval(c, .02, .16, .30, .12); fillc(c, (1, 1, .85), .35)
            px, py = .015 + k * look[0] * .10, -.035 + look[1] * .075; p = lerp(.045, .125, pupil) * (1 - .25 * wide); oval(c, px, py, p, p * 1.12 + .03); fillc(c, ink); c.arc(px + .05 * k, py - .055, .030, 0, 2 * math.pi); fillc(c, (1, 1, 1)); c.restore()
        c.new_path(); c.move_to(-.29, .10); c.line_to(-.36, .22); c.set_source_rgb(*ink); c.set_line_width(lw * .9); c.stroke(); c.restore()
        if eyes > .02: glow(c, k * .435, -.11, .42, CATEYE, .75 * eyes)
    c.restore()

def lion_front(c, x, y, s, t=0, low=0.0, step=0.0, tuck=0.0, lit=1.0, **hd):
    """The whole cat facing us. x,y: ground between the front paws; s: height at the shoulders; low: how far it crouches."""
    q = lambda col: mix((.03, .06, .12), rgb(col) if isinstance(col, str) else col, .16 + .84 * lit); lw = .042; ink = mix((.01, .02, .05), INK, lit); fs = lambda col, k=1.0: fill_stroke(c, col, lw * k, ink); d = .20 * low; br = .012 * math.sin(t * 2.2)
    c.save(); c.translate(x, y); c.scale(1, .20); glow(c, 0, 0, s * .72, (0, 0, .02), .75); c.restore(); c.save(); c.translate(x, y); c.scale(s, s); sw = .10 * math.sin(t * 1.9)
    if tuck < .5:
        for w, col in ((.135, ink), (.075, q(FUR_D))): c.new_path(); c.move_to(.28, -.40); c.curve_to(.72, -.34, .86 + sw * .4, -.74, .70 + sw, -1.06); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(w); c.set_source_rgb(*col); c.stroke()
        line(c, [(.725 + sw * .9, -1.00), (.70 + sw, -1.07)], .085, q('4A2F33'))
    oval(c, 0, -.50 + d * .5, .41, .40 - d * .4); fs(q(mix(FUR, FUR_D, .55)))
    for k in (-1, 1): oval(c, k * .37, -.06, .13, .075); fs(q(mix(FUR, FUR_D, .45)))
    for k in (-1, 1):
        lift = .10 * max(0, k * math.sin(step)); a, b = (k * .245, -.60 + d), (k * .215, -.07 - lift); line(c, [a, b], .285, ink); line(c, [a, b], .205, q(mix(FUR, FUR_D, .12)))
    for k in (-1, 1): oval(c, k * .265, -.80 + d * .8 + br, .165, .165); fs(q(mix(FUR, FUR_D, .25)))
    oval(c, 0, -.62 + d + br, .385, .345 - .3 * d); fs(q(FUR)); oval(c, 0, -.44 + d, .19, .22); fillc(c, q(FUR_L), .85)
    for k in (-1, 1):
        lift = .10 * max(0, k * math.sin(step)); oval(c, k * .215, -.055 - lift, .165, .092); fs(q(mix(FUR, FUR_L, .35)))
        for i in (-1, 0, 1): line(c, [(k * .215 + i * .062, -.035 - lift), (k * .215 + i * .066, .012 - lift)], lw * .55, ink)
    c.restore(); lion_head(c, x, y - s * (.80 - .30 * low) + s * br, s * .335, lit=lit, **hd)

def lion_side(c, x, y, s, ph=0.0, stride=.17, lit=1.0, gallop=0.0, low=0.0, col=None, tail=0.0, eyes=1.0):
    """Walking or running cat, facing right. x,y: ground under its middle; s: nose to rump."""
    q = lambda v: mix((.03, .06, .12), rgb(v) if isinstance(v, str) else v, .16 + .84 * lit); ink = col or mix((.01, .02, .05), INK, lit); fur = lambda v: col or q(v); c.save(); c.translate(x, y); c.scale(s, s); lw = .022; bob = .02 * math.sin(ph * 2) * (1 + 2 * gallop); st = gallop * .07 * math.sin(ph); c.translate(0, bob + .06 * low)
    for w, v in ((.062, ink), (.036, fur(FUR_D))): c.new_path(); c.move_to(-.42, -.46); c.curve_to(-.62, -.44, -.74, -.24 + tail * .1, -.86, -.34 - .10 * gallop); c.curve_to(-.94, -.40, -.95, -.50, -.90 , -.55); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*v); c.stroke()
    def leg(hx, hy, p, far, bend):
        a = ph + p; fx = hx + stride * (1 + .9 * gallop) * math.cos(a); fy = -bob - .06 * low - (.07 + .10 * gallop) * max(0, math.sin(a)); k = joint(hx, hy, fx, fy, .23, .21, bend); v = fur(mix(FUR, FUR_D, .75 if far else .12)); line(c, [(hx, hy), k, (fx, fy)], .105, ink); line(c, [(hx, hy), k, (fx, fy)], .068, v); rr(c, fx - .045, fy - .045, .115, .062, .030); fill_stroke(c, v, lw, ink)
    leg(.27, -.33, math.pi * (1 - .8 * gallop), True, 1); leg(-.35, -.34, 0 + math.pi * .1 * gallop, True, -1)
    c.new_path(); c.move_to(.40, -.60); c.curve_to(.26, -.58, .14, -.50 - st, -.04, -.50 - st); c.curve_to(-.20, -.50 - st, -.32, -.56, -.44, -.48); c.curve_to(-.54, -.40, -.50, -.26, -.38, -.22); c.curve_to(-.22, -.26, -.02, -.20, .12, -.19); c.curve_to(.28, -.18, .40, -.28, .45, -.40); c.close_path(); fill_stroke(c, fur(FUR), lw, ink)
    leg(-.33, -.33, math.pi * (1 - .85 * gallop), False, -1); leg(.29, -.32, 0, False, 1)
    c.save(); c.translate(.50, -.60); c.rotate(.08); oval(c, -.045, -.10, .045, .060, -.3); fill_stroke(c, fur('8A5640'), lw, ink); c.arc(0, 0, .115, 0, 2 * math.pi); fill_stroke(c, fur(FUR), lw, ink); oval(c, .100, .035, .070, .052); fill_stroke(c, fur(FUR_L), lw, ink); oval(c, .155, .012, .022, .018); fillc(c, fur('E08484')); oval(c, .02, -.105, .042, .055, .15); fill_stroke(c, fur('8A5640'), lw, ink)
    c.restore(); c.restore()
    if eyes > .02: ex, ey = x + s * .545, y + s * (-.625 + bob + .06 * low); glow(c, ex, ey, s * .13, CATEYE, .9 * eyes); oval(c, ex, ey, s * .024, s * .018); fillc(c, mix(CATEYE, (1, 1, 1), .3))

def deer(c, x, y, s, col, antlers=True):
    """Side silhouette facing right. x,y: ground; s: height at the shoulder."""
    c.save(); c.translate(x, y); c.scale(s, s)
    for a, b, d in ((-.44, -.50, -.40), (-.36, -.50, -.30), (.24, -.50, .22), (.32, -.50, .33)): line(c, [(a, b), (a - .035 if a < 0 else a + .01, -.26), (d, 0)], .062, col)
    c.new_path(); c.move_to(-.52, -.74); c.curve_to(-.40, -.92, .10, -.84, .28, -.92); c.curve_to(.36, -1.04, .40, -1.18, .46, -1.28); c.line_to(.60, -1.16); c.curve_to(.52, -1.0, .50, -.74, .40, -.58); c.curve_to(.30, -.44, -.10, -.50, -.30, -.46); c.curve_to(-.46, -.44, -.58, -.56, -.52, -.74); c.close_path(); fillc(c, col)
    oval(c, .60, -1.27, .155, .078, .32); fillc(c, col); poly(c, [(.44, -1.32), (.30, -1.44), (.48, -1.40)]); fillc(c, col); oval(c, -.54, -.76, .05, .09, .5); fillc(c, col)
    if antlers:
        for dx in (0, .055): line(c, [(.50 + dx, -1.33), (.46 + dx, -1.52), (.52 + dx, -1.72)], .030, col); line(c, [(.47 + dx, -1.50), (.36 + dx, -1.64)], .026, col); line(c, [(.49 + dx, -1.60), (.61 + dx, -1.70)], .026, col)
    c.restore()
