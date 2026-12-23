"""Episode 1: Your car dies in a blizzard. Don't walk to the light."""
import sys
from assets import *

PLAN = [('hook', 0, .12), ('call', .03, .08), ('disp', .08, .12), ('title', .10, .32), ('q1', .08, 1.5), ('a1', 0, .1), ('dig', .05, .35), ('mid', .12, .25),
        ('q2', .12, 1.4), ('a2', 0, .2), ('ribbon', .08, 1.6), ('plow', .05, .15), ('ask', .12, .2), ('quiet', .1, .55), ('driver', 0, .55), ('end', .3, 1.9)]
L, TOTAL = timeline('ep01', PLAN)
CH = caption_chunks(L)
for ch in CH:
    if ch['key'] == 'hook' and ch['words'][0][0] == 'DO': ch['col'] = EMBER
h, call, disp, title, q1, a1, dig, mid, q2, a2, rib, plo, ask, qui, dri, end = [L[k] for k, _, _ in PLAN]

KEYS = [(0, 1307), (title.t0, 1311), (q1.t0 - .05, 1311), (q1.t0 + .4, 1365), (mid.t0 - .35, 1383), (mid.t0 + .05, 1440), (q2.t0 - .35, 1454), (q2.t0 + .1, 1620), (rib.at(22), 1633), (plo.t0 - .02, 1901), (TOTAL, 1906)]
def minute(t):
    for (a, x), (b, y) in zip(KEYS, KEYS[1:]):
        if t <= b: return lerp(x, y, ease(ramp(t, a, b)) if y - x > 40 else ramp(t, a, b))
    return KEYS[-1][1]

def punch(u, k=.05): return 1 + k * (1 - out_cubic(u / .35))
def talk_amt(o, t):
    for w, a, b in o.words:
        if a <= t < b: return abs(math.sin((t - a) * 19)) * .9 + .1
    return 0
def puff(c, x, y, r, col, a): c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill()

# ---------------- shots: f(c, t, u, d) ----------------
def s_dies(c, t, u, d):
    die = h.at(2); k = t - die; lights = 1.0 if k < .05 else (1.0 if (int(k * 22) % 3 == 0 and k < .55) else 0.0)
    sh = 7 * max(0, 1 - abs(k - .1) * 3)
    with Cam(c, 1.04 + .05 * u / d, 560, 1050, sh * noise(t * 9), sh * noise(t * 8, 2)):
        blit(c, land('night'), -100, 0)
        car(c, 500, 1240, 830, lights=lights, cabin=.25 * lights + .1, cover=.45, bury=.3, t=t, driver=dict(mood='scared', look=(.6, 0)), shade=.06, ground=mix(rgb('7683CC'), rgb('3B438E'), .32))
        if k > .05:
            for i in range(9):
                v = ((k - .05) * 1.0 - i * .07)
                if 0 < v < 1: puff(c, 830 - 150 * v + 14 * math.sin(i * 3), 960 - 260 * v, 22 + 70 * v, (.86, .88, .97), .75 * (1 - v))
        snow(c, t, 1.25)
    vignette(c, .5)

def s_light(c, t, u, d):
    on = out_back((t - h.at(8) + .12) / .3, 2.2) if t > h.at(8) - .12 else 0
    with Cam(c, 1.45 + .12 * ease(u / d), 700, HZ):
        blit(c, land('night'), -100, 0)
        if on > 0:
            for i in range(9): c.set_source_rgba(1, .83, .4, .13 * on * (1 - i / 9)); c.save(); c.translate(760, HZ + 22 + i * 17); c.scale(1, .14); c.arc(0, 0, 46 + i * 13, 0, 2 * math.pi); c.restore(); c.fill()
            far_light(c, 760, HZ - 4, .95 * on, t)
        snow(c, t, 1.0, layers=(0, 1))
    # inside the car, looking past the hero's shoulder
    c.set_source_rgb(*rgb('14123A')); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.rectangle(0, 0, W, H); rr(c, 46, 330, 988, 1210, 120); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    rr(c, 46, 330, 988, 1210, 120); c.set_source_rgb(*INK); c.set_line_width(26); c.stroke(); frost(c, 46, 330, 988, 1210, .55)
    y = 1500 + 8 * math.sin(t * 3); c.move_to(-60, H); c.curve_to(-40, 1760, 120, 1690, 310, 1690); c.curve_to(520, 1690, 660, 1770, 690, H); c.close_path(); fill_stroke(c, mix(TEAL, INK, .35), 26)
    head(c, 320, y, 235, face=False, tilt=.05, lw=26); vignette(c, .45)

def s_eyes(c, t, u, d):
    c.set_source_rgb(*rgb('120F36')); c.paint(); z = 1.0 + .13 * ease(u / d)
    with Cam(c, z, CX, 860, 4 * noise(t * 5), 3 * noise(t * 4, 1)):
        glow(c, 900, 700, 900, SUN, .28); bust(c, CX, 900, 400, t, shiver=.4, mood='scared', look=(.8, -.3), spark=1.0 + .15 * noise(t * 2), hands=((-3, 6), (3, 6)), front=(False, False))
    vignette(c, .75)

def phone(c, x, y, s, rot, screen, on=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rr(c, -310, -560, 620, 1120, 92); fill_stroke(c, rgb('2B2F5C'), 24)
    c.save(); rr(c, -276, -526, 552, 1052, 66); c.clip(); c.set_source_rgb(*mix(rgb('0B0C22'), rgb('F3F5FF'), on)); c.paint()
    if on > .02: screen(c)
    c.restore(); rr(c, -276, -526, 552, 1052, 66); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke(); c.restore()

def battery(c, x, y, pct, blink):
    rr(c, x, y, 84, 40, 10); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); rr(c, x + 88, y + 11, 9, 18, 4); c.fill()
    if blink: rr(c, x + 7, y + 7, 14, 26, 4); c.set_source_rgb(*rgb('F0283C')); c.fill()

def s_phone_face(c, t, u, d):
    with Cam(c, punch(u) * 1.02, CX, 900):
        cabin(c, t, 'night', 0, .4, light=(800, 820, .7)); bust(c, 455, 985, 185, t, hands=((.1, 1.95), (.75, 2.0)), shiver=.5, mood='scared', look=(.5, .9))
        c.save(); c.translate(535, 1330); c.rotate(-.12); rr(c, -78, -140, 156, 250, 26); fill_stroke(c, rgb('2B2F5C'), 14); c.arc(-44, -106, 13, 0, 2 * math.pi); c.set_source_rgb(*rgb('8E97C4')); c.fill(); c.restore()
        glow(c, 520, 1110, 330, rgb('9FD8FF'), .5 + .05 * noise(t * 3)); steering(c)
    vignette(c, .5)

def s_phone(c, t, u, d):
    loc = disp.at(3); conn = disp.t0 - .05
    c.set_source_rgb(*rgb('1A1746')); c.paint(); glow(c, CX, 880, 900, rgb('7EA8FF'), .5)
    def screen(c):
        text(c, '9:47', -196, -452, 46, INK); battery(c, 150, -488, 4, int(t * 4) % 2 == 0); text(c, '4%', 108, -452, 42, rgb('F0283C'))
        p = 1 + .03 * math.sin(t * 9)
        text(c, 'CALLING' if t < conn else 'EMERGENCY', 0, -300, 58, rgb('6A72A8')); text(c, '911', 0, -110, 230 * p, rgb('F0283C'), stroke=0)
        if t >= conn:
            for i in range(13): hh = 14 + 62 * abs(math.sin(t * 13 + i * 1.3)) * (.4 + .6 * talk_amt(disp, t)); rr(c, -168 + i * 27, -hh / 2 - 10, 15, hh, 7); c.set_source_rgb(*TEAL); c.fill()
        if t > loc - .06:
            k = out_back((t - loc + .06) / .28, 2); rr(c, -226, 96, 452, 330, 40); c.set_source_rgb(*rgb('CFE9DF')); c.fill()
            c.set_source_rgb(1, 1, 1); c.set_line_width(26); c.move_to(-226, 330); c.curve_to(-90, 250, 40, 320, 226, 170); c.stroke()
            for r in (0, .5): v = ((t - loc) * 1.2 + r) % 1; c.arc(0, 282, 30 + 120 * v, 0, 2 * math.pi); c.set_source_rgba(.94, .16, .24, .5 * (1 - v)); c.set_line_width(9); c.stroke()
            yy = 282 - 190 * (1 - min(1, k)); c.move_to(0, yy); c.curve_to(-26, yy - 50, -58, yy - 72, -58, yy - 112); c.arc(0, yy - 112, 58, math.pi, 2 * math.pi); c.curve_to(58, yy - 72, 26, yy - 50, 0, yy); c.close_path(); fill_stroke(c, rgb('F0283C'), 11); c.arc(0, yy - 112, 22, 0, 2 * math.pi); c.set_source_rgb(*PAPER); c.fill()
    phone(c, CX, 860 + 14 * math.sin(t * 2.2), 1.0 * punch(u, .1), -.05 + .012 * noise(t * 2), screen)
    for s, x in ((-1, 196), (1, 880)):
        c.save(); c.translate(x, 1390); c.rotate(s * .25); c.save(); c.scale(.8, 1); c.arc(0, 0, 150, 0, 2 * math.pi); c.restore(); fill_stroke(c, EMBER, 22); rr(c, -110, 120, 220, 90, 40); fill_stroke(c, PAPER, 20); rr(c, -130, 180, 260, 500, 60); fill_stroke(c, TEAL, 22); c.restore()
    vignette(c, .4)

def s_map(c, t, u, d):
    c.set_source_rgb(*rgb('1A2058')); c.paint(); z = punch(u, .06) + .04 * u / d; end_ = title.t0 - .16
    with Cam(c, z, CX, 860):
        for i in range(9): c.set_source_rgba(1, 1, 1, .055); c.set_line_width(5); c.save(); c.translate(250 + i * 25, 700 + i * 40); c.scale(1.7, 1); c.arc(0, 0, 90 + i * 95, 0, 2 * math.pi); c.restore(); c.stroke()
        def road(): c.move_to(170, 1130); c.curve_to(470, 1190, 330, 850, 590, 850); c.curve_to(830, 850, 700, 610, 900, 560)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for w, q in ((86, INK), (62, rgb('54609F'))): road(); c.set_source_rgb(*q); c.set_line_width(w); c.stroke()
        road(); c.set_source_rgb(*SUN_L); c.set_line_width(8); c.set_dash([30, 34], 0); c.stroke(); c.set_dash([])
        for i, (x, y) in enumerate(((430, 960), (560, 852), (690, 830))):
            k = out_back((t - disp.at(5) - i * .09) / .25, 2)
            if t > disp.at(5) + i * .09: c.save(); c.translate(x, y); c.scale(max(.01, k), max(.01, k)); c.move_to(-95, 34); c.curve_to(-80, -30, -40, -46, -10, -26); c.curve_to(10, -76, 66, -60, 70, -10); c.curve_to(96, -8, 104, 20, 95, 34); c.close_path(); fill_stroke(c, rgb('F2F5FF'), 12); c.restore()
        v = (t * 1.1) % 1; c.arc(196, 1070, 40 + 100 * v, 0, 2 * math.pi); c.set_source_rgba(1, .39, .22, .6 * (1 - v)); c.set_line_width(10); c.stroke()
        sticker(c, (40, 900, 420, 1190), lambda c: car(c, 225, 1130, 270, lights=0, cover=.7, t=t, antenna=False), w=6)
        k = out_back((t - disp.at(11) + .06) / .28, 1.8)
        if t > disp.at(11) - .06: sticker(c, (640, 320, 1080, 660), lambda c: plow_front(c, 880, 590, 260 * max(.02, k), t, .0, False), w=6)
        k = out_back((t - disp.at(15) + .05) / .3, 2)
        if t > disp.at(15) - .05:
            glow(c, 560, 520, 330 * k, SUN, .7); c.save(); c.translate(560, 520); c.scale(k, k); c.rotate(t * .6)
            for i in range(10): c.rotate(math.pi / 5); rr(c, -11, -150, 22, 48, 11); fill_stroke(c, SUN, 9)
            c.arc(0, 0, 84, 0, 2 * math.pi); fill_stroke(c, SUN, 13); c.restore()
    vignette(c, .4)
    if t > end_:  # the phone dies
        q = ease((t - end_) / .09); c.set_source_rgba(0.02, .02, .06, q); c.paint()

def s_title(c, t, u, d):
    with Cam(c, 1.0 + .05 * u / d, CX, 900):
        blit(c, land('mid'), -100, 0); snow(c, t, .5, .7, .8, (0, 1)); glow(c, CX, 1010, 700, SUN, .30 * ease(u / .4))
    k = out_back(u / .24, 1.7); g = cairo.LinearGradient(0, 760, 0, 960)
    for q, col in ((0, 'FFE79A'), (.45, 'FFC23D'), (1, 'FF6438')): g.add_color_stop_rgb(q, *rgb(col))
    with Cam(c, max(.02, k), CX, 780, rot=-.03 * (1 - ease(u / .3))):
        text(c, 'CAN YOU', CX, 560, 96, PAPER, stroke=14); text(c, 'MAKE IT TO', CX, 720, 158, PAPER, stroke=20, track=2); text(c, 'MORNING?', CX, 905, 188, source=g, stroke=21, track=1)
    gy = 1500; wk = t * 7
    def fig(c):
        f = [(-.13 * math.cos(wk), -.05 * max(0, math.sin(wk))), (.13 * math.cos(wk), -.05 * max(0, -math.sin(wk)))]
        p = hero(c, CX - 30 + 40 * u, gy, 400, feet=f, hands=((-.16, .18), (.26, .10)), lean=.06, mood='tired', look=(.8, 0)); lantern(c, p['shoulder'][0] + .26 * 400, p['shoulder'][1] + .10 * 400 + 40, 74)
    glow(c, CX + 95, gy - 150, 330, SUN, .75); sticker(c, (300, 1040, 820, 1560), fig, w=6); vignette(c, .5)

def temp_tag(c, t, a, v0, v1, t0, t1, y=372):
    v = lerp(v0, v1, ease(ramp(t, t0, t1))); k = out_back((t - a) / .25, 1.6)
    if t < a: return
    with Cam(c, max(.02, k), CX, y):
        rr(c, CX - 190, y - 62, 380, 124, 40); fill_stroke(c, rgb('CDEBFF'), 12); text(c, f'{v:.0f}°F'.replace('-', '−'), CX + 32, y + 34, 98, rgb('2A55C8'))
        c.arc(CX - 128, y + 26, 21, 0, 2 * math.pi); fill_stroke(c, rgb('3D7BFF'), 8); rr(c, CX - 137, y - 46, 18, 66, 9); fill_stroke(c, rgb('3D7BFF'), 6)

def s_cold(c, t, u, d, tag=True):
    with Cam(c, punch(u) * (1 + .03 * u / d), CX, 950):
        cabin(c, t, 'mid', 0, .55, light=(800, 820, .7)); bust(c, 455, 1000, 185, t, hands=((-.35, 2.15), (.5, 2.1)), shiver=1, mood='cold', look=(.2, .1), blue=.25); breath(c, 540, 1110, 185, t); steering(c)
    vignette(c, .5)
    if tag: temp_tag(c, t, q1.at(2) - .1, 9, -11, q1.at(2), q1.at(4) + .5)

def ic_flame(c, x, y, s):
    f = 1 + .05 * noise(ic_flame.t * 3)
    for k, col in ((1, EMBER), (.62, SUN), (.3, PAPER)):
        c.save(); c.translate(x, y + 88); c.scale(k * f, k * (2 - f)); c.move_to(0, -190); c.curve_to(26, -130, 84, -110, 84, -46); c.curve_to(84, 4, 44, 26, 0, 26); c.curve_to(-44, 26, -84, 4, -84, -46); c.curve_to(-84, -84, -52, -92, -46, -128); c.curve_to(-30, -118, -20, -110, -14, -96); c.curve_to(-6, -126, -10, -160, 0, -190); c.close_path(); c.restore()
        if k == 1: fill_stroke(c, col, 13)
        else: c.set_source_rgb(*col); c.fill()
def ic_clock(c, x, y, s):
    c.arc(x, y, 104, 0, 2 * math.pi); fill_stroke(c, PAPER, 15); c.move_to(x, y); c.arc(x, y, 88, -math.pi / 2, -math.pi / 2 + math.pi / 3); c.close_path(); c.set_source_rgb(*EMBER); c.fill()
    c.set_source_rgb(*INK)
    for i in range(12): a = i * math.pi / 6; c.arc(x + math.cos(a) * 80, y + math.sin(a) * 80, 6 if i % 3 else 9, 0, 2 * math.pi); c.fill()
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(13); c.move_to(x, y - 74); c.line_to(x, y); c.line_to(x + math.sin(math.pi / 3) * 62, y - math.cos(math.pi / 3) * 62); c.stroke()
def snowheap(c, x, y, s, col=(1, 1, 1)):
    c.move_to(x - s, y); c.curve_to(x - s * .95, y - s * .55, x - s * .45, y - s * .75, x - s * .2, y - s * .62); c.curve_to(x, y - s * 1.05, x + s * .5, y - s * .85, x + s * .5, y - s * .48); c.curve_to(x + s * .9, y - s * .5, x + s, y - s * .2, x + s, y); c.curve_to(x + s * .5, y + s * .16, x - s * .5, y + s * .16, x - s, y); c.close_path(); fill_stroke(c, col, s * .13)
def ic_eat(c, x, y, s):
    head(c, x, y, 100, mood='shock', look=(.1, .6), lw=14, halo=False, sun=0); snowheap(c, x + 6, y + 74, 52, rgb('F4F8FF'))
def ic_melt(c, x, y, s):
    rr(c, x - 58, y - 72, 116, 176, 28); fill_stroke(c, rgb('E4F4FF'), 13); c.save(); rr(c, x - 51, y - 65, 102, 162, 22); c.clip(); c.rectangle(x - 60, y + 24, 120, 100); c.set_source_rgb(*rgb('58B4FF')); c.fill(); c.restore(); rr(c, x - 38, y - 112, 76, 40, 12); fill_stroke(c, TEAL, 12)
    snowheap(c, x, y + 26, 40)
    for i in range(3): c.set_source_rgb(*EMBER); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND); X = x - 104 + (i % 2) * 208 if i < 2 else None
    for sx in (-104, 104):
        c.set_source_rgb(*EMBER); c.set_line_width(12); c.move_to(x + sx, y + 80); c.curve_to(x + sx - 24, y + 45, x + sx + 24, y + 15, x + sx, y - 20); c.stroke()

def s_choice1(c, t, u, d):
    s_cold(c, t, 5, 5, False); ic_flame.t = t; t0 = q1.at(4) - .06
    choice(c, t - t0, q1.at(10) - q1.at(4), a1.t0 - t0, 1, ((('ENGINE ON', 'ALL NIGHT'), ic_flame), (('10 MINUTES', 'EVERY HOUR'), ic_clock)), timer=(q1.t1 + .02 - t0, a1.t0 - t0))

def s_pipe(c, t, u, d):
    cov = ease(ramp(t, a1.at(3), a1.at(7))); G = (.66, .80, .42)
    c.set_source_rgb(*rgb('0F1340')); c.paint()
    with Cam(c, 1.0 + .10 * u / d, 470, 1130):
        blit(c, land('mid'), -100, -240); snow(c, t, .8, layers=(0,))
        rr(c, 150, 250, 1200, 960, 130); fill_stroke(c, mix(TEAL, INK, .18), 26); rr(c, 330, 330, 900, 330, 80); fill_stroke(c, rgb('1B2154'), 24); snowheap(c, 760, 262, 520, rgb('E8EEFF'))
        rr(c, 196, 730, 150, 250, 40); fill_stroke(c, rgb('E8354A'), 22); glow(c, 270, 850, 300, rgb('FF4A4A'), .55); rr(c, 520, 800, 420, 170, 26); fill_stroke(c, PAPER, 18); text(c, 'BRRR 47', 730, 920, 92, INK)
        rr(c, 90, 1020, 1200, 170, 60); fill_stroke(c, mix(TEAL, INK, .5), 24)
        for i in range(14):  # exhaust, first out, then trapped and rising
            v = (t * .8 + i / 14) % 1; x0, y0 = 330, 1245
            ox, oy = x0 - 420 * v, y0 + 60 * math.sin(v * 3 + i) - 60 * v; tx, ty = x0 + 420 * v * (1 if i % 2 else .35), y0 - 330 * v * v - 40 * v
            puff(c, lerp(ox, tx, cov), lerp(oy, ty, cov), 26 + 92 * v, mix((.86, .88, .95), G, .35 + .65 * cov), .55 * (1 - v))
        c.arc(330, 1240, 74, 0, 2 * math.pi); fill_stroke(c, rgb('C4CBE6'), 20); c.arc(330, 1240, 46, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
        yy = lerp(1420, 1120, cov); c.move_to(-60, H); c.line_to(-60, yy + 60); c.curve_to(120, yy - 40, 260, yy - 50, 420, yy); c.curve_to(640, yy + 60, 860, yy + 10, 1200, yy + 90); c.line_to(1200, H); c.close_path()
        g = cairo.LinearGradient(0, yy, 0, H); g.add_color_stop_rgb(0, *rgb('E9EEFF')); g.add_color_stop_rgb(1, *rgb('7D8CD0')); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(20); c.stroke()
        if cov > .3:
            for i in range(10): v = (t * .5 + i / 10) % 1; puff(c, 250 + 60 * i * math.cos(i), 1130 - 420 * v, 40 + 70 * v, G, .30 * (1 - v) * cov)
        snow(c, t, 1.1, layers=(1, 2))
    vignette(c, .55)

def co(c, x, y, s, a):
    for dx, r, col, ch in ((-.62, .74, rgb('3B4066'), 'C'), (.66, .86, rgb('E8354A'), 'O')):
        c.arc(x + dx * s, y, r * s, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill(); c.arc(x + dx * s, y, r * s - s * .16, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill()
        c.select_font_face('Lilita One'); c.set_font_size(s * .95); c.set_source_rgba(1, 1, 1, a); c.move_to(x + dx * s - s * .27, y + s * .33); c.show_text(ch)
def s_co(c, t, u, d):
    k = ease(u / d * 1.1)
    with Cam(c, 1.02 + .10 * u / d, 460, 1000, rot=.025 * math.sin(t * 1.6) * k):
        cabin(c, t, 'mid', 0, .55); bl = 1 if (u > d * .72) else 0; bust(c, 455, 1000 + 26 * k, 185, t, hands=((-.7, 2.9), (.7, 2.9)), mood='woozy', look=(0, .6), tilt=.20 * k, blink=bl); steering(c)
        R = random.Random(9)
        for i in range(26):
            x = R.uniform(-60, W + 60); sp = R.uniform(.5, 1); y = lerp(1950, 760, k * sp) + 50 * math.sin(t * 1.3 + i) + (i % 5) * 60; puff(c, x + 40 * math.sin(t + i), y, R.uniform(130, 250), (.60, .80, .30), .17)
        g = cairo.LinearGradient(0, lerp(1900, 500, k), 0, H); g.add_color_stop_rgba(0, .6, .8, .3, 0); g.add_color_stop_rgba(1, .55, .78, .28, .42); c.set_source(g); c.paint()
        for i in range(9): v = (t * .22 + i / 9) % 1; co(c, 110 + (i * 397) % 900 + 30 * math.sin(t * 1.4 + i), 1750 - 1250 * v, 44, .95 * min(1, 5 * v, 5 * (1 - v)) * k)
    vignette(c, .7, (.02, .05, .03))

def s_dig(c, t, u, d):
    gr = mix(rgb('5663AE'), rgb('272E6E'), .3)
    with Cam(c, punch(u) * 1.03, 400, 1100, 5 * noise(t * 8)):
        blit(c, land('mid'), -100, 0); far_light(c, 860, HZ - 4, .5, t); q = ease(u / d)
        car(c, 960, 1290, 1200, lights=0, cabin=.1, cover=.8, bury=0, t=t, shade=.12)
        yy = lerp(1120, 1260, q); c.move_to(180, 1330); c.curve_to(260, yy - 10, 380, yy - 30, 480, yy + 20); c.curve_to(700, yy + 60, 900, 1250, 1300, 1240); c.line_to(1300, 1340); c.close_path(); c.set_source_rgb(*mix(gr, (1, 1, 1), .45)); c.fill()
        ph = t * 11
        def fig(c): return hero(c, 215, 1330, 560, feet=((-.12, 0), (.12, 0)), hands=((.20 + .06 * math.sin(ph), .16 - .16 * max(0, math.sin(ph))), (.24 + .06 * math.sin(ph + 2.4), .20 - .16 * max(0, math.sin(ph + 2.4)))), lean=.55, crouch=.5, mood='cold', look=(.9, .6))
        sticker(c, (0, 800, 560, 1390), fig, w=6)
        R = random.Random(int(t * 6));
        for i in range(16):
            v = (t * 1.7 + i / 16) % 1; x = 350 - 420 * v * (.5 + (i * .37) % .6); y = 1240 - 560 * v * (1 - v) * (1.1 + (i * .53) % .8); c.arc(x, y, 10 + (i * 7) % 17, 0, 2 * math.pi); fill_stroke(c, rgb('F2F6FF'), 5)
        snow(c, t, 1.3)
    vignette(c, .5)

def s_crack(c, t, u, d):
    gap = 96 * out_cubic((t - dig.at(6)) / .4)
    with Cam(c, 1.42 * punch(u), 560, 560):
        cabin(c, t, 'mid', 0, .45, gap=gap, gifts=False); bust(c, 455, 1010, 185, t, hands=((-.8, 3), (1.7, .4)), mood='calm', look=(.6, -1), bends=(1, 1)); steering(c)
        if gap > 5:
            c.set_line_cap(cairo.LINE_CAP_ROUND)
            for i in range(12):
                v = (t * 1.5 + i / 12) % 1; x = 190 + (i * 211) % 700; c.set_source_rgba(.62, .82, .34, .75 * (1 - v)); puff(c, x, 640 - 250 * v, 16 + 26 * (1 - v), (.62, .82, .34), .5 * v * (1 - v) * 4)
                y = 420 + 260 * v; c.set_source_rgba(.95, .98, 1, .9 * (1 - v)); c.set_line_width(7); c.move_to(x + 60, y); c.line_to(x + 30, y + 46); c.stroke()
    vignette(c, .45)

def s_key(c, t, u, d):
    tk = dig.at(11); a = ease((t - tk) / .22); on = ease((t - tk - .16) / .25); fl = 1 if on > .5 else on; w = on
    c.set_source_rgb(*mix(rgb('221E55'), rgb('5B2F4E'), w)); c.paint()
    with Cam(c, punch(u) * 1.0, CX, 900, 5 * w * noise(t * 14), 4 * w * noise(t * 13, 2)):
        rr(c, -80, 430, 1240, 1150, 160); fill_stroke(c, mix(rgb('332D78'), rgb('7E4660'), w), 26)
        for i in range(2):
            x = 90 + i * 490; rr(c, x, 520, 410, 190, 40); fill_stroke(c, mix(rgb('1D1A48'), EMBER, .75 * w), 20)
            for j in range(4): rr(c, x + 34, 552 + j * 36, 342, 14, 7); c.set_source_rgb(*mix(INK, SUN_L, w)); c.fill()
            if w > .05:
                for j in range(4):
                    v = (t * .9 + j / 4) % 1; c.set_line_width(16); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(1, .62, .26, .8 * w * (1 - v)); X = x + 70 + j * 90; Y = 500 - 190 * v; c.move_to(X, Y); c.curve_to(X - 30, Y - 30, X + 30, Y - 60, X, Y - 92); c.stroke()
        glow(c, CX, 1060, 620, SUN, .45 * w)
        c.arc(CX, 1060, 178, 0, 2 * math.pi); fill_stroke(c, rgb('A9B2D8'), 26); c.arc(CX, 1060, 128, 0, 2 * math.pi); fill_stroke(c, rgb('D5DBF2'), 16)
        c.save(); c.translate(CX, 1060); c.rotate(-.9 + 1.35 * a); rr(c, -24, -90, 48, 180, 20); fill_stroke(c, rgb('8E97C4'), 14); rr(c, -92, 60, 184, 210, 62); fill_stroke(c, INK, 10); c.arc(0, 208, 26, 0, 2 * math.pi); c.set_source_rgb(*rgb('D5DBF2')); c.fill()
        c.save(); c.translate(26, 250); c.rotate(-.35); c.arc(-104, -24, 62, 0, 2 * math.pi); fill_stroke(c, EMBER, 22); c.save(); c.scale(1, 1.1); c.arc(0, 60, 138, 0, 2 * math.pi); c.restore(); fill_stroke(c, EMBER, 24); rr(c, -120, 176, 240, 90, 40); fill_stroke(c, PAPER, 20); rr(c, -140, 236, 280, 700, 70); fill_stroke(c, TEAL, 24); c.restore(); c.restore()
    if w > .02:
        k = out_back((t - tk - .16) / .25, 1.8); s = max(0, 600 - (t - tk - .16) * 95)
        with Cam(c, max(.02, k), CX, 372): rr(c, CX - 178, 310, 356, 124, 40); fill_stroke(c, INK, 8, SUN); text(c, f'{int(s) // 60}:{int(s) % 60:02d}', CX, 408, 100, SUN)
    vignette(c, .45)

def moon(c, x, y, r):
    glow(c, x, y, r * 3.6, rgb('BFC7FF'), .4); c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgb(*rgb('EEF0FF')); c.fill(); c.set_source_rgb(*rgb('CDD2F4'))
    for dx, dy, q in ((-.32, -.2, .2), (.27, .24, .27), (.2, -.46, .12), (-.3, .43, .13)): c.arc(x + dx * r, y + dy * r, q * r, 0, 2 * math.pi); c.fill()
def s_midnight(c, t, u, d):
    with Cam(c, 1.10 - .05 * u / d, 540, 960):
        blit(c, land('mid'), -100 - 14 * u, 0); moon(c, 250, 500, 72); far_light(c, 800 - 14 * u, HZ + 2, .78, t)
        car(c, 330, 1180, 400, lights=0, cabin=.35, cover=.95, bury=.55, hazard=.8 * (math.sin(t * 6) > 0), t=t, shade=.18, ground=mix(rgb('5663AE'), rgb('272E6E'), .27)); snow(c, t, .8, layers=(0, 1))
    vignette(c, .6)

def s_closer(c, t, u, d):
    k = ease(u / d); lx, ly = 760 + 9 * math.sin(t * 5.2), HZ + 26 + 16 * k + 7 * abs(math.sin(t * 5.2))
    with Cam(c, 1.7 + .9 * k, 760, HZ + 10):
        blit(c, land('mid'), -100, 0)
        for i in range(9): c.set_source_rgba(1, .83, .4, .15 * (1 - i / 9)); c.save(); c.translate(lx, ly + 24 + i * 10); c.scale(1, .16); c.arc(0, 0, 26 + i * 8, 0, 2 * math.pi); c.restore(); c.fill()
        far_light(c, lx, ly, .62 + .35 * k, t); snow(c, t, .7, layers=(0, 1), a=.8)
    vignette(c, .85)

def s_white(c, t, u, d):
    vgrad(c, [(0, '8C9BD0'), (.5, 'C3CDEE'), (1, '9AA8DA')]); fl = -1 if u > d * .52 else 1; wk = t * 7
    with Cam(c, 1.02 + .05 * u / d, CX, 1000, 8 * noise(t * 3), 6 * noise(t * 2.6, 1), .03 * math.sin(t * 2)):
        snow(c, t * .9, 1.7, layers=(0, 1)); x, y, S = 560, 1180, 520
        for i in range(9):
            a = max(0, .55 - i * .075); px = x - 70 - i * 62; py = y + 14 + 46 * math.sin(i * .8) + (i % 2) * 22; c.save(); c.translate(px, py); c.scale(1.5, .6); c.arc(0, 0, 17, 0, 2 * math.pi); c.restore(); c.set_source_rgba(.36, .43, .72, a); c.fill()
        def fig(c):
            c.save(); c.translate(x, 0); c.scale(fl, 1); c.translate(-x, 0); hero(c, x, y, S, feet=((-.11 * math.cos(wk), -.04 * max(0, math.sin(wk))), (.11 * math.cos(wk), -.04 * max(0, -math.sin(wk)))), hands=((.16, -.10), (.27, .02)), lean=.24, crouch=.12, mood='scared', look=(.9 * math.sin(t * 6), 0)); c.restore()
        sticker(c, (220, 560, 900, 1260), fig, rim=(1, 1, 1), w=7)
        q = ease(ramp(u, d * .55, d)); wash(c, (.86, .90, .99), .18 + .42 * q); snow(c, t * 1.1 + 3, 1.9); snow(c, t * 1.3 + 7, 2.1, layers=(1, 2))
    vignette(c, .35, (.18, .22, .5))

def s_top(c, t, u, d):
    vgrad(c, [(0, '2B3478'), (1, '1E2560')]); R = random.Random(2); hit = mid.at(23)
    with Cam(c, 1.05 + .04 * u / d, CX, 860):
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(26): x, y = R.uniform(-50, W), R.uniform(200, 1700); c.set_source_rgba(1, 1, 1, .06); c.set_line_width(R.uniform(8, 22)); c.move_to(x, y); c.curve_to(x + 70, y - 26, x + 150, y - 22, x + R.uniform(180, 320), y + 8); c.stroke()
        c.save(); c.translate(CX, 880); c.rotate(.42); c.rectangle(-150, -1500, 300, 3000); c.set_source_rgb(*rgb('4A57A6')); c.fill()
        for sx in (-140, 140): c.rectangle(sx - 7, -1500, 14, 3000); c.set_source_rgba(1, 1, 1, .35); c.fill()
        hz = 1 if math.sin(t * 13) > 0 else .1
        for dx in (-84, 84):
            for dy in (-180, 180): glow(c, dx, dy, 190, rgb('FF8A2E'), .8 * hz)
        rr(c, -104, -204, 208, 408, 74); fill_stroke(c, TEAL, 18); rr(c, -74, -96, 148, 66, 24); fill_stroke(c, rgb('1B2154'), 13); rr(c, -74, 106, 148, 48, 20); fill_stroke(c, rgb('1B2154'), 13); rr(c, -72, -22, 144, 120, 34); fill_stroke(c, rgb('F0F4FF'), 11); rr(c, -78, -190, 156, 66, 30); fill_stroke(c, rgb('F0F4FF'), 11)
        c.restore()
        k = ease(ramp(t, mid.at(18), hit)); bx, by = lerp(60, CX, k) + 90 * math.sin(k * 6) * (1 - k), lerp(330, 880, k); r = 330 + 40 * out_back((t - hit) / .25, 2) * (t > hit)
        c.push_group(); c.set_source_rgba(.02, .02, .10, .68); c.paint(); c.set_operator(cairo.OPERATOR_DEST_OUT)
        g = cairo.RadialGradient(bx, by, r * .82, bx, by, r); g.add_color_stop_rgba(0, 0, 0, 0, 1); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); c.arc(bx, by, r, 0, 2 * math.pi); c.fill(); c.set_operator(cairo.OPERATOR_OVER); m = c.pop_group(); c.set_source(m); c.paint(); glow(c, bx, by, r, rgb('FFF6CF'), .28)
        hx, hy = 868, 1090 - 26 * u
        for i in range(8): c.save(); c.translate(hx - 40 - i * 34, hy + 44 + i * 26); c.scale(1, .7); c.arc(0, 0, 8, 0, 2 * math.pi); c.restore(); c.set_source_rgba(.62, .68, .95, .6 - i * .07); c.fill()
        c.save(); c.translate(hx, hy); glow(c, 0, 0, 90, rgb('A9B6FF'), .4); c.save(); c.scale(1.25, .8); c.arc(0, 8, 40, 0, 2 * math.pi); c.restore(); fill_stroke(c, mix(TEAL, INK, .2), 9); c.arc(0, 0, 32, 0, 2 * math.pi); fill_stroke(c, MOON, 9); rr(c, -20, -56, 40, 40, 18); fill_stroke(c, mix(EMBER, INK, .2), 8); c.arc(0, -2, 26, 0, 2 * math.pi); fill_stroke(c, EMBER, 8); c.arc(0, -2, 5, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill(); c.restore()
        if t > mid.at(24):
            q = out_back((t - mid.at(24)) / .25, 2); text(c, '?', hx, hy - 62, 120 * max(.05, q), PAPER, stroke=12)
        snow(c, t, .7, 1.1, .8)
    vignette(c, .45)

def cupped(c, x, y, r, eat):
    bust(c, x, y, r, 0, hands=((-.18, 1.75 - .45 * eat), (.62, 1.70 - .45 * eat)), mood='sad', look=(.2, 1)); snowheap(c, x + r * .24, y + r * (1.50 - .45 * eat), r * .5, rgb('F4F8FF'))
def s_thirst(c, t, u, d):
    with Cam(c, punch(u) * (1.02 + .05 * u / d), 460, 1000):
        cabin(c, t, 'three', 0, .95, light=(770, 800, 1.0)); cupped(c, 455, 985, 190, .55 * ease(ramp(t, q2.at(4), q2.at(8)))); breath(c, 560, 1080, 190, t, 1.8, .4); steering(c)
    vignette(c, .55)
def s_choice2(c, t, u, d):
    s_thirst(c, t, 5, 5); t0 = q2.at(8) - .08
    choice(c, t - t0, max(.2, q2.at(11) - q2.at(8)), a2.t0 - t0, 1, ((('EAT', 'THE SNOW'), ic_eat), (('MELT IT', 'FIRST'), ic_melt)), timer=(q2.t1 + .02 - t0, a2.t0 - t0))

def s_colder(c, t, u, d):
    k = ease(u / d * 1.15)
    with Cam(c, punch(u) * (1.06 + .08 * u / d), 470, 980):
        cabin(c, t, 'three', 0, 1.0); bust(c, 455, 1000, 200, t, hands=((-.2, 2.1), (.62, 2.05)), shiver=1.2 * k + .3, mood='cold', look=(0, .1), blue=k); steering(c)
        x, y0, y1 = 905, 560, 1180; rr(c, x - 48, y0 - 60, 96, y1 - y0 + 60, 48); fill_stroke(c, PAPER, 16); c.arc(x, y1 + 40, 84, 0, 2 * math.pi); fill_stroke(c, PAPER, 16)
        col = mix(EMBER, rgb('2F7BFF'), k); lv = lerp(y0 + 20, y1 - 90, k); c.set_source_rgb(*col); c.arc(x, y1 + 40, 58, 0, 2 * math.pi); c.fill(); rr(c, x - 21, lv, 42, y1 + 40 - lv, 21); c.fill()
        for i in range(7): c.set_source_rgb(*INK); c.set_line_width(8); yy = y0 + 20 + i * 76; c.move_to(x + 22, yy); c.line_to(x + 42, yy); c.stroke()
    frost(c, -40, -40, W + 80, H + 80, .95 * k, 8); vignette(c, .5, (.02, .08, .25))

def s_gift(c, t, u, d):
    k = ease(ramp(t, rib.at(1), rib.at(5) + .1)); c.set_source_rgb(*rgb('251F58')); c.paint(); glow(c, CX, 900, 800, rgb('8E7BFF'), .35)
    with Cam(c, punch(u) * 1.02, CX, 950):
        rr(c, -40, 1330, 1160, 700, 90); fill_stroke(c, rgb('463E92'), 24)
        gift(c, 700, 1010, 330, rgb('39A96B'), SUN); gift(c, 236, 820, 520, rgb('EFE6FA'), rgb('F0283C'), bow=1 - k, wob=.02 * math.sin(t * 24) * (0 < k < 1))
        c.save(); c.translate(330, 1130); c.rotate(-.12); c.move_to(-20, 0); c.line_to(30, -46); c.line_to(200, -46); c.line_to(200, 46); c.line_to(30, 46); c.close_path(); fill_stroke(c, SUN_L, 11); c.arc(26, 0, 9, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill(); text(c, 'TO MOM', 118, 19, 45, INK); c.restore()
        hx, hy = lerp(620, 1000, k), lerp(770, 470, k)
        if k > .02:
            c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_BUTT)
            for w, q in ((66, INK), (44, rgb('F0283C'))):
                c.set_source_rgb(*q); c.set_line_width(w); c.move_to(496, 850); c.curve_to(520, 650 + 60 * math.sin(t * 9), lerp(560, 760, k), 900 - 120 * k, hx - 20, hy + 20); c.stroke()
        c.save(); c.translate(hx, hy); c.rotate(-.7); rr(c, 60, -70, 560, 140, 60); fill_stroke(c, TEAL, 20); rr(c, 44, -84, 70, 168, 30); fill_stroke(c, PAPER, 18); c.arc(-26, -62, 40, 0, 2 * math.pi); fill_stroke(c, EMBER, 18); c.arc(0, 0, 84, 0, 2 * math.pi); fill_stroke(c, EMBER, 20); c.restore()
    vignette(c, .5)

def s_antenna(c, t, u, d):
    k = ease(ramp(t, rib.at(10), rib.at(14)))
    with Cam(c, punch(u) * (1.05 - .03 * u / d), 600, 900, 6 * noise(t * 6), 4 * noise(t * 5, 3)):
        blit(c, land('three'), -100, 120); far_light(c, 850, HZ + 150, 1.05, t); sw = 16 * math.sin(t * 10)
        c.move_to(330, 1560); c.curve_to(420, 1330, 520, 1290, 760, 1285); c.line_to(1200, 1280); c.line_to(1200, H); c.line_to(300, H); c.close_path(); fill_stroke(c, mix(TEAL, INK, .15), 26); c.move_to(470, 1322); c.curve_to(500, 1210, 640, 1205, 800, 1200); c.line_to(1200, 1196); c.line_to(1200, 1300); c.curve_to(900, 1310, 620, 1320, 470, 1322); c.close_path(); fill_stroke(c, rgb('EFF3FF'), 20)
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*INK); c.set_line_width(24); c.move_to(720, 1240); c.curve_to(712, 1000, 700 - sw * .5, 800, 690 - sw, 560); c.stroke(); c.arc(690 - sw, 550, 20, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
        ribbon_wave(c, 694 - sw, 660, 520 * (.35 + .65 * k), 128, t, 1.1, droop=.12); rr(c, 660 - sw, 600, 68, 120, 22); fill_stroke(c, rgb('C81E32'), 16)
        if k < 1:
            q = ease(ramp(k, .75, 1));
            for s, a in ((-1, .9), (1, .35)):
                c.save(); c.translate(704 + s * 78 + 300 * q, 700 + 12 * math.sin(t * 20 + s) + 420 * q); c.rotate(a); rr(c, 40, -62, 700, 124, 54); fill_stroke(c, TEAL, 20); rr(c, 30, -76, 62, 152, 28); fill_stroke(c, PAPER, 17); c.arc(0, 0, 78, 0, 2 * math.pi); fill_stroke(c, EMBER, 20); c.restore()
        snow(c, t, 1.5)
    vignette(c, .5)

def s_move(c, t, u, d):
    p = t * 10.5; b = abs(math.sin(p)) * 20
    with Cam(c, punch(u) * 1.03, 460, 1000):
        cabin(c, t, 'three', 0, .85, light=(770, 800, 1.0)); bust(c, 455, 1010 - b, 185, t, hands=((-1.55, 1.35 - 1.25 * math.sin(p)), (1.55, 1.35 + 1.25 * math.sin(p))), bends=(1, -1), mood='smug', look=(0, 0), tilt=.05 * math.sin(p)); steering(c)
        for s in (-1, 1):
            for i in range(3): c.set_source_rgba(*SUN, .85); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); a = math.pi * (0 if s > 0 else 1) + (i - 1) * .35; c.move_to(455 + math.cos(a) * 275, 880 + math.sin(a) * 275); c.line_to(455 + math.cos(a) * 325, 880 + math.sin(a) * 325); c.stroke()
    vignette(c, .5)

def s_lapse(c, t, u, d):
    k = ease(ramp(u, .30, d - .05)); a = rgb('5C86B4'); b = rgb('FFD9C0')
    with Cam(c, 1.03 + .04 * k, 520, 1050):
        blit(c, land('three'), -100, 0); blit(c, land('dawn'), -100, 0, k)
        c.save(); c.rectangle(0, 0, W, HZ - 26); c.clip(); moon(c, 190 - 50 * k, 480 + 620 * k, 66); c.restore()
        if k > .25: q = ease(ramp(k, .25, 1)); glow(c, 850, HZ + 60 - 90 * q, 560, SUN, .9 * q); c.save(); c.rectangle(0, 0, W, HZ + 4); c.clip(); c.arc(850, HZ + 90 - 120 * q, 88, 0, 2 * math.pi); c.set_source_rgb(*rgb('FFF1C4')); c.fill(); c.restore()
        far_light(c, 640, HZ + 8, .9, t, day=.7 * k)
        car(c, 480, 1240, 780, lights=0, cabin=.1, cover=lerp(.6, 1.15, k), bury=lerp(.4, .82, k), ribbon=190, t=t, shade=.16 * (1 - k), ground=mix(mix(a, rgb('23416F'), .32), mix(b, rgb('B58BC4'), .32), k)); snow(c, u * lerp(1, 3.2, u / d) + t, 1.2, a=1 - .85 * k)
    vignette(c, .45 * (1 - .6 * k))

def s_plow(c, t, u, d):
    k = (u / d) ** 1.9; sh = 16 * k
    with Cam(c, 1.02, CX, 1000, sh * noise(t * 11), sh * noise(t * 10, 2)):
        blit(c, land('dawn'), -100, 0); glow(c, 850, HZ - 30, 560, SUN, .7); plow_front(c, lerp(640, 540, k), lerp(HZ + 40, 1480, k), lerp(150, 1180, k), t, 1.0); snow(c, t, .5, .8, .5, (0, 1))
    vignette(c, .3)

def s_talk(c, t, u, d):
    with Cam(c, punch(u) * (1.0 + .03 * u / d), CX, 950):
        blit(c, land('day'), -100, 0); sticker(c, (430, 300, 1080, 1260), lambda c: plow_front(c, 800, 1190, 660, t, .0, False), rim=(1, 1, 1), w=5)
        trucker(c, 700, 830, 168, mood='calm', look=(-.8, .3), talk=.75 * abs(math.sin(t * 14)) * (t > plo.at(5)), t=t, blink=1 if .9 < u < 1.0 else 0, pointl=(-1.62, -.30 + .06 * math.sin(t * 8)))
        bust(c, 265, 1010, 138, t, hands=((-1, 3.4), (1, 3.4)), mood='tired', look=(.9, -.6), tilt=-.05); snow(c, t, .3, .6, .5, (0,))
    vignette(c, .25)

def s_ribbon(c, t, u, d):
    vgrad(c, [(0, '6FA6E8'), (.55, 'FFD9B8'), (1, 'FFB98A')])
    with Cam(c, 1.0 + .06 * u / d, 640, 860):
        glow(c, 300, 1050, 800, SUN_L, .9); c.arc(300, 1050, 120, 0, 2 * math.pi); c.set_source_rgb(*rgb('FFF6DA')); c.fill(); sw = 7 * math.sin(t * 6)
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*INK); c.set_line_width(26); c.move_to(812, 1950); c.curve_to(806, 1400, 800 - sw * .5, 900, 792 - sw, 500); c.stroke(); c.arc(792 - sw, 492, 22, 0, 2 * math.pi); c.fill()
        ribbon_wave(c, 796 - sw, 720, 620, 170, t, .62, droop=.10); rr(c, 756 - sw, 640, 80, 160, 26); fill_stroke(c, rgb('C81E32'), 18); snow(c, t, .35, .7, .7, (0, 1))
    vignette(c, .2)

def s_point(c, t, u, d):
    k = out_back((t - ask.at(5)) / .3, 1.3) if t > ask.at(5) else 0
    with Cam(c, punch(u) * (1.0 + .05 * u / d), 600, 950):
        blit(c, land('day'), -100, 0); far_light(c, 860, HZ + 14, .85, t, day=.35)
        bust(c, 330, 1010, 185, t, hands=((-1, 3.2), (lerp(1.0, 2.95, k), lerp(3.2, .52, k))), bends=(1, 1), mood='tired', look=(1, -.1)); snow(c, t, .3, .6, .5, (0,))
    vignette(c, .25)

def s_quiet(c, t, u, d):
    k = ease(u / d); fall = t > qui.at(2)
    with Cam(c, 1.0 + .16 * k, CX, 900):
        blit(c, land('day'), -100, 0); wash(c, (.12, .16, .38), .10 + .40 * k)
        trucker(c, CX, 880, 290, mood='grim' if fall else 'calm', look=(.95, -.1) if t < dri.t0 - .12 else (0, 0), talk=talk_amt(dri, t) * .8, blink=1 if qui.t1 + .16 < t < qui.t1 + .27 else 0, t=t)
    vignette(c, .35 + .35 * k)

def lake(c, t, k, crack=1.0):
    """The 'field' with its snow blown away; k 0..1 is how much ice shows."""
    c.save(); ry = lerp(20, 560, k); rx = lerp(60, 1500, k); c.save(); c.translate(640, HZ + 14); c.scale(rx, ry); c.arc(0, 0, 1, 0, math.pi); c.close_path(); c.restore(); c.clip()
    g = cairo.LinearGradient(0, HZ, 0, HZ + 560); g.add_color_stop_rgb(0, *rgb('D4ECFA')); g.add_color_stop_rgb(.25, *rgb('7FB9DE')); g.add_color_stop_rgb(1, *rgb('2F6CA6')); c.set_source(g); c.paint(); R = random.Random(12); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(20):
        y = HZ + 14 + 540 * (i / 20) ** 1.7; x = R.uniform(-60, W); w = 1.5 + 9 * (y - HZ) / 560; pts = [(x, y)]
        for _ in range(6): x += R.uniform(20, 120) * (.3 + (y - HZ) / 400); y += R.uniform(-9, 13) * (.3 + (y - HZ) / 260); pts.append((x, y))
        for ww, col, a in ((w * 2.4, (1, 1, 1), .5), (w, rgb('123A66'), .8)): c.set_source_rgba(*col, a * crack); c.set_line_width(ww); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.stroke()
    for i in range(12): y = HZ + 30 + 500 * R.random() ** 1.6; x = R.uniform(-40, W); c.set_source_rgba(1, 1, 1, .20); c.save(); c.translate(x, y); c.scale(1, .12); c.arc(0, 0, 40 + 180 * (y - HZ) / 560, 0, 2 * math.pi); c.restore(); c.fill()
    c.restore()

def sign(c, x, y, s, k):
    c.save(); c.translate(x, y); c.rotate(-.07); c.scale(s * k, s * k); rr(c, -13, -60, 26, 210, 8); fill_stroke(c, rgb('9A6B46'), 11); rr(c, -170, -250, 340, 200, 24); fill_stroke(c, SUN, 15); text(c, 'DANGER', 0, -166, 78, INK); text(c, 'THIN ICE', 0, -88, 76, rgb('D4202F')); c.restore()

def s_lake(c, t, u, d):
    k = ease(ramp(t, dri.at(1) - .05, dri.at(3) + .35))
    with Cam(c, 1.28 - .22 * ease(u / d), 700, HZ + 60, 5 * k * (1 - k) * 4 * noise(t * 8)):
        blit(c, land('day'), -100, 0); lake(c, t, k)
        R = random.Random(5)
        if 0 < k < 1:
            for i in range(46): a = math.pi * i / 45; x = 640 + lerp(60, 1500, k) * math.cos(a); y = HZ + 14 + lerp(20, 560, k) * math.sin(a); puff(c, x + R.uniform(-30, 30), y + R.uniform(-26, 10), R.uniform(24, 84) * (.4 + k), (1, 1, 1), .8 * (1 - k * k))
        far_light(c, 800, HZ + 50, .95, t, day=.2); q = out_back((t - dri.at(3)) / .28, 1.8)
        if t > dri.at(3): sign(c, 345, 1240, 1.0, max(.02, q))
        snow(c, t, .4, .6, .5, (0,))
    vignette(c, .4)

def barefoot(c, x, y, s, left, a=1.0):
    c.save(); c.translate(x, y); c.scale(s if left else -s, s * .80); c.rotate(.10)
    def shape():
        c.new_path(); c.move_to(0, -1.05); c.curve_to(-.30, -1.05, -.36, -.62, -.27, -.36); c.curve_to(-.16, -.10, -.42, .10, -.42, .34); c.curve_to(-.42, .66, -.10, .72, .06, .68); c.curve_to(.34, .62, .46, .36, .40, .08); c.curve_to(.34, -.16, .33, -.30, .32, -.52); c.curve_to(.34, -.86, .24, -1.05, 0, -1.05); c.close_path()
        for tx, ty, r in ((-.36, .96, .185), (-.07, 1.05, .125), (.14, .99, .11), (.31, .87, .10), (.44, .71, .09)): c.new_sub_path(); c.arc(tx, ty, r, 0, 2 * math.pi)
    c.save(); c.translate(.05, .07); shape(); c.set_source_rgba(1, 1, 1, .9 * a); c.fill(); c.restore(); shape(); c.set_source_rgba(.40, .50, .80, a); c.fill()
    c.save(); c.translate(-.045, -.05); shape(); c.set_source_rgba(.26, .34, .66, .55 * a); c.fill(); c.restore(); c.restore()

def s_prints(c, t, u, d):
    k = ease(ramp(u, .75, d - 1.35)); off = TOTAL - .62; fl = 1.0 if t < off - .3 else (1.0 if int((t - off) * 26) % 2 == 0 and t < off else 0.0)
    z = lerp(1.75, 1.95, k) - .55 * math.sin(math.pi * k); x, y = lerp(560, 790, k), lerp(1560, HZ + 90, k)
    c.save(); c.translate(CX, lerp(900, 860, k)); c.scale(z, z); c.translate(-x, -y)
    blit(c, land('day'), -100, 0); lake(c, t, .62, 1.0)
    N_ = 17
    for i in range(N_ - 1, -1, -1):
        v = i / (N_ - 1); p = (1 - v) ** 2.1; py = lerp(HZ + 66, 1640, p); px = lerp(800, 560, p ** .8) + (24 + 66 * p) * (1 if i % 2 else -1) * (.18 + p) + 40 * math.sin(v * 5) * p; barefoot(c, px, py, 5 + 80 * p, i % 2 == 0, .55 + .45 * p)
    # the car door, right under the first print
    c.move_to(-200, 1790); c.curve_to(200, 1755, 800, 1755, 1300, 1790); c.line_to(1300, 2300); c.line_to(-200, 2300); c.close_path(); fill_stroke(c, TEAL, 20); rr(c, 60, 1836, 960, 420, 60); fill_stroke(c, rgb('1B2154'), 18); snowheap(c, 300, 1776, 210, rgb('F6F9FF')); snowheap(c, 860, 1778, 170, rgb('F6F9FF'))
    c.restore(); snow(c, t, .25, .5, .45, (0,)); wash(c, (.08, .10, .32), .16 + .20 * k + (.18 if t > off else 0)); vignette(c, .45 + .25 * k)
    c.save(); c.translate(CX, lerp(900, 860, k)); c.scale(z, z); c.translate(-x, -y); far_light(c, 800, HZ + 40, .95 + .25 * k, t, fl); c.restore()

SHOTS = [(0, s_dies), (h.at(6) - .05, s_light), (h.at(12) - .06, s_eyes), (call.t0 - .04, s_phone_face), (call.at(4) - .05, s_phone), (disp.at(4) - .05, s_map), (title.t0 - .06, s_title), (q1.t0 - .05, s_cold), (q1.at(4) - .06, s_choice1),
         (a1.at(2) - .04, s_pipe), (a1.at(9) - .04, s_co), (dig.t0 - .04, s_dig), (dig.at(6) - .05, s_crack), (dig.at(9) - .05, s_key), (mid.t0 - .06, s_midnight), (mid.at(6) - .05, s_closer), (mid.at(10) - .05, s_white), (mid.at(18) - .05, s_top),
         (q2.t0 - .05, s_thirst), (q2.at(8) - .08, s_choice2), (a2.at(2) - .05, s_colder), (rib.t0 - .05, s_gift), (rib.at(9) - .05, s_antenna), (rib.at(15) - .05, s_move), (rib.at(22) - .05, s_lapse), (plo.t0 - .03, s_plow), (plo.at(2) - .05, s_talk), (plo.at(10) - .05, s_ribbon),
         (ask.t0 - .06, s_point), (qui.t0 - .06, s_quiet), (dri.at(1) - .05, s_lake), (end.t0 - .08, s_prints)]
STARTS = [a for a, _ in SHOTS] + [TOTAL]

def draw(c, t):
    SUNNY[0] = ease(ramp(t, plo.at(2) - .05, plo.at(2) + .5))
    i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i])
    if f is not s_title:
        a = 1.0 if f is not s_prints else 1 - ease(ramp(t, end.t0 + .2, end.t0 + .8)); pl = math.exp(-((t - disp.at(15)) * 3) ** 2) + math.exp(-((t - plo.t0) * 2.4) ** 2); night_clock(c, minute(t), 1307, 1901, a, pl)
    draw_caption(c, CH, t, hide=('title',))
    if plo.t0 - .03 <= t < plo.t0 + .10: wash(c, (1, .97, .86), .75 * (1 - (t - plo.t0 + .03) / .13))

if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2))
    m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet':
        P = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P * 10:P * 10 + 10], f'out/_s{P}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
