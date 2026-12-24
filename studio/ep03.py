"""Episode 3: A mountain lion is staring right at you. Do not turn around."""
import sys
from assets import *

PLAN = [('hook', 0, .12), ('call', .05, .14), ('title', .08, .34), ('q1', .08, 1.5), ('a1', 0, .30), ('back', .08, .35), ('mid', .12, .35), ('q2', .10, 1.45), ('a2', 0, .35), ('four', .20, .30), ('news', .10, .60),
        ('sun', .10, 1.70), ('look', .05, .55), ('end', .20, 1.05)]
L, TOTAL = timeline('ep03', PLAN)
CH = caption_chunks(L)
hook, call, title, q1, a1, back, mid, q2, a2, four, news, sun, look, end = [L[k] for k, _, _ in PLAN]
for ch in CH:
    if (ch['key'] == 'hook' and ch['words'][0][0] == 'DO') or ch['key'] == 'end': ch['col'] = EMBER
M0, M1 = 1276, 1847   # 9:16 PM to sunrise at 6:47 AM
minute = clock([(0, 1276), (title.t0, 1280), (q1.t0 - .05, 1280), (q1.t0 + .4, 1297), (mid.t0 - .35, 1318), (mid.t0 + .05, 1440), (q2.t0 - .35, 1447), (q2.t0 + .1, 1560), (four.t0 - .35, 1571), (four.t0 + .05, 1710), (sun.t0 - .35, 1722), (sun.t0 - .02, 1847), (TOTAL, 1850)])

# ---------------- set pieces ----------------
def tall(c, x, y, h, col, t=0.0, up=0.0, lean=0.0, a=1.0, eyes=0.0, sway=1.0):
    """Too tall, too thin, and the same colour as the trees. x,y: ground; up: arms raised 0..1."""
    u = h / 100; dx = lean * h * .20 + sway * u * .5 * math.sin(t * .8); hip, sh, hd = (x + dx * .3, y - 50 * u), (x + dx * .8, y - 80 * u), (x + dx + lean * 3 * u, y - 91 * u)
    c.push_group(); lw = lambda w: w * u
    for k in (-1, 1): line(c, [(hip[0] + k * 1.2 * u, hip[1]), (x + k * 2.5 * u + dx * .1, y - 25 * u), (x + k * 2.2 * u, y)], lw(1.9), col); line(c, [(x + k * 2.2 * u, y), (x + k * 4.6 * u, y + .3 * u)], lw(1.3), col)
    poly(c, [(hip[0] - 2.1 * u, hip[1] + u), (hip[0] + 2.1 * u, hip[1] + u), (sh[0] + 3.7 * u, sh[1]), (sh[0], sh[1] - 1.6 * u), (sh[0] - 3.7 * u, sh[1])]); fillc(c, col); line(c, [(sh[0], sh[1]), (hd[0], hd[1] + 3 * u)], lw(1.6), col)
    for k in (-1, 1):
        s = (sh[0] + k * 3.2 * u, sh[1] + .6 * u); e = (s[0] + k * lerp(2.2, 7.5, up) * u, s[1] + lerp(19, -6, up) * u); w = (e[0] + k * lerp(-.4, 1.0, up) * u, e[1] + lerp(20, -19, up) * u); line(c, [s, e, w], lw(1.35), col)
        for i in range(4): an = (math.pi / 2 if up < .5 else -math.pi / 2) + (i - 1.5) * .20; line(c, [w, (w[0] + math.cos(an) * 6.4 * u, w[1] + math.sin(an) * 6.4 * u)], lw(.62), col)
    oval(c, hd[0], hd[1], 2.7 * u, 4.3 * u, .10 + lean * .3); fillc(c, col)
    if eyes > .01: [(c.arc(hd[0] + k * 1.05 * u, hd[1] - .3 * u, .36 * u, 0, 2 * math.pi), fillc(c, PAPER, eyes)) for k in (-1, 1)]
    g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)

def forest(c, tod, x=-110, y=0, seed=3): blit(c, woods(tod, seed), x, y)
def torch_glow(c, t, k=1.0): c.save(); c.translate(CX, H + 60); c.scale(1.2, .8); glow(c, 0, 0, 760, (1, .93, .72), .30 * k); c.restore()

def flashlight(c, x, y, s, rot, on=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if on > .02:
        g = cairo.LinearGradient(80, 0, 900, 0); g.add_color_stop_rgba(0, 1, .95, .75, .75 * on); g.add_color_stop_rgba(1, 1, .95, .75, 0); poly(c, [(84, -44), (900, -330), (900, 330), (84, 44)]); c.set_source(g); c.fill()
    rr(c, -150, -32, 190, 64, 16); fill_stroke(c, rgb('E8354A'), 13); [line(c, [(-118 + i * 26, -20), (-118 + i * 26, 20)], 7, INK, .55) for i in range(4)]
    poly(c, [(36, -36), (88, -58), (104, -58), (104, 58), (88, 58), (36, 36)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('C9D0EE'), 13); rr(c, 96, -56, 20, 112, 8); fill_stroke(c, mix(rgb('6A6F9A'), rgb('FFF6D0'), on), 9)
    if on > .02: glow(c, 116, 0, 170, (1, .97, .8), .8 * on)
    c.restore()

def bigpose(c, x, y, s, k, t=0, **face):
    """Hero from the front, arms going up and jacket opening like wings. k: 0..1."""
    r = s * .165; w = s * .046; hy, sy = y - s * .33, y - s * .62; hd = (x, sy - r * .92); j = .012 * s * math.sin(t * 30) * k
    for q in (-1, 1):
        f = (x + q * s * .135, y - s * .02); line(c, [(x + q * s * .055, hy), f], w * 2.1, INK); line(c, [(x + q * s * .055, hy), f], w * 1.25, rgb('3A3F70')); rr(c, f[0] - s * .062 + q * s * .015, f[1] - s * .035, s * .124, s * .062, s * .026); fill_stroke(c, EMBER, w * .45)
    H_ = [(x + q * lerp(.20, .43, k) * s, lerp(y - s * .34, sy - s * .27, k) + q * j) for q in (-1, 1)]
    for q, h in zip((-1, 1), H_):
        c.new_path(); c.move_to(x + q * s * .04, sy + s * .01); c.line_to(*h); c.curve_to(h[0] + q * s * .02, h[1] + s * .20 * k, x + q * lerp(.17, .44, k) * s, y - s * .42, x + q * lerp(.15, .37, k) * s, y - s * lerp(.30, .27, k)); c.curve_to(x + q * s * .22, y - s * .31, x + q * s * .12, y - s * .27, x + q * s * .05, y - s * .30); c.close_path(); fill_stroke(c, TEAL, w * .55)
        c.save(); c.new_path(); c.move_to(x + q * s * .05, sy + s * .05); c.line_to(lerp(x, h[0], .86), lerp(sy, h[1], .80) + s * .03); c.curve_to(x + q * lerp(.14, .36, k) * s, sy + s * .10, x + q * lerp(.14, .36, k) * s, y - s * .40, x + q * lerp(.12, .31, k) * s, y - s * .32); c.line_to(x + q * s * .06, y - s * .34); c.close_path(); fillc(c, mix(TEAL, (1, 1, 1), .30)); c.restore()
    rr(c, x - s * .088, sy - s * .01, s * .176, s * .33, s * .05); fill_stroke(c, PAPER, w * .55); c.save(); c.translate(x, sy + s * .16); c.arc(0, 0, s * .036, math.pi, 2 * math.pi); c.close_path(); fillc(c, EMBER); [line(c, [(math.cos(a) * s * .050, math.sin(a) * s * .050), (math.cos(a) * s * .066, math.sin(a) * s * .066)], s * .011, EMBER) for a in (-2.7, -2.1, -1.57, -1.04, -.44)]; c.restore()
    for q, h in zip((-1, 1), H_): arm3(c, (x + q * s * .10, sy + s * .035), (x + q * lerp(.19, .27, k) * s, lerp(sy + s * .16, sy - s * .03, k)), h, s * .125)
    rr(c, x - r * .62, hd[1] + r * .84, r * 1.24, r * .36, r * .18); fill_stroke(c, mix(TEAL, INK, .22), w * .5); face.setdefault('halo', False); head(c, hd[0], hd[1], r, lw=r * .115, **face); return hd, r

# ---------------- shots: f(c, t, u, d) ----------------
def s_stare(c, t, u, d):
    with Cam(c, 1.0 + .34 * ease(u / d) ** 1.5, CX, 1010, 5 * noise(t * 2), 4 * noise(t * 1.8, 2)):
        forest(c, 'night'); lion_front(c, CX, 1235, 440, t, low=.45, lit=1.0, eyes=.95, pupil=.12); spot(c, CX + 10 * noise(t * 3), 1010 + 8 * noise(t * 2.7, 1), 470, .74, .45)
    vignette(c, .5)
def s_face(c, t, u, d):
    c.set_source_rgb(*rgb('061322')); c.paint(); k = u / d
    with Cam(c, 1.0 + .16 * ease(k), CX, 860, 3 * noise(t * 3)):
        forest(c, 'night'); wash(c, (.01, .03, .07), .55); glow(c, CX, 900, 900, (1, .95, .78), .22); lion_head(c, CX, 900, 440, eyes=.9, pupil=lerp(.10, .55, ease(k * 1.4)), ear=.12, look=(0, .05), tilt=.015 * math.sin(t * 1.4))
    vignette(c, .72)

def s_still(c, t, u, d):
    """His face, lit from below. Far behind him, between the trees, something stands."""
    with Cam(c, 1.0 + .12 * ease(u / d), CX, 880, 3 * noise(t * 4)):
        forest(c, 'deep', -110, -60); tall(c, 118, 1090, 600, rgb('040E18'), t, lean=.06, a=.80); wash(c, (.01, .02, .06), .12); lx = 1.0 * ease(ramp(u, .22, .42)) * (1 - ease(ramp(u, .68, .84)))
        bust(c, CX - 40, 960, 360, t, shiver=.45, mood='scared', look=(lx, .1), spark=.9, hands=((-3, 6), (3, 6)), front=(False, False)); torch_glow(c, t, 1.2)
    vignette(c, .66)

def s_watch(c, t, u, d):
    q = 1 - out_cubic(u / .28)
    with Cam(c, 1.04 + .05 * u / d, CX, 860, 3 * noise(t * 5), 3 * noise(t * 4, 2)):
        forest(c, 'night'); wash(c, (.01, .03, .08), .42); glow(c, CX, 860, 620, rgb('9FE8D8'), .30); c.save(); c.translate(CX - 20, 860 + 700 * q); c.rotate(-.20)
        c.save(); c.translate(420, 0); c.scale(1.18, 1); c.arc(0, 0, 216, 0, 2 * math.pi); c.restore(); fill_stroke(c, EMBER, 24); c.save(); c.translate(350, -196); c.rotate(.5); rr(c, -60, -110, 128, 230, 60); c.restore(); fill_stroke(c, EMBER, 24)
        rr(c, -220, -168, 500, 336, 50); fill_stroke(c, mix(EMBER, INK, .10), 24); rr(c, -1100, -210, 900, 420, 60); fill_stroke(c, TEAL, 26); rr(c, -286, -226, 116, 452, 46); fill_stroke(c, PAPER, 24)
        rr(c, -96, -206, 300, 412, 40); fill_stroke(c, rgb('2B2F5C'), 22); rr(c, -150, -160, 408, 320, 62); fill_stroke(c, rgb('55608F'), 22); rr(c, -118, -128, 344, 256, 40); fill_stroke(c, rgb('BFF3E2'), 14)
        hm = '9:16' if (u * 2.4) % 1 < .72 else '9 16'; text(c, '9', -44, 40, 150, INK); text(c, ':', 14, 34, 150, INK) if hm[1] == ':' else None; text(c, '16', 108, 40, 150, INK); text(c, 'PM', 168, 104, 52, INK); [line(c, [(-88 + i * 34, 92), (-72 + i * 34, 92)], 13, INK, 1 if i < 3 else .25) for i in range(5)]; c.restore()
    vignette(c, .5)

def s_alone(c, t, u, d):
    """Seen from behind him, low, past a tree. Somebody's fingers are on that tree."""
    k = ease(u / d)
    with Cam(c, 1.10 - .08 * k, CX, 980):
        forest(c, 'night'); moon(c, 800, 470, 66); lion_front(c, 566, 1010, 104, t, low=.3, lit=.85, eyes=1.0, pupil=.1); glow(c, 566, 980, 230, (1, .95, .75), .5)
        c.save(); c.translate(430, 1270); c.scale(1, .2); glow(c, 0, 0, 190, (0, 0, .02), .6); c.restore(); hero(c, 430, 1275, 290, face=False, pack=True, mood='calm', hands=((-.15, .19), (.16, .02))); poly(c, [(480, 1130), (520, 960), (612, 975)]); fillc(c, (1, .95, .75), .30)
        x = -40 + 26 * (1 - k); T = rgb('050F1B'); c.new_path(); c.move_to(x - 60, -20); c.curve_to(x + 210, 500, x + 150, 1200, x + 260, H + 40); c.line_to(-90, H + 40); c.line_to(-90, -20); c.close_path(); fillc(c, T); [line(c, [(x + 40 + 34 * i, 200 + 260 * i), (x + 30 + 40 * i, 520 + 240 * i)], 9, rgb('0B1F33')) for i in range(5)]
        q = ease(ramp(u, d * .30, d * .62))
        for i in range(4): yy = 720 + i * 46; line(c, [(x + 60, yy + 40), (x + 60 + 118 * q, yy), (x + 60 + (182 + 14 * math.sin(i * 2)) * q, yy + 44)], 21, rgb('1A3D5A')) if q > .02 else None
    vignette(c, .55)

def s_map(c, t, u, d):
    c.set_source_rgb(*rgb('17364A')); c.paint(); k = ease(u / (d * .62))
    with Cam(c, punch(u, .06) + .03 * u / d, CX, 860):
        rr(c, 96, 330, 888, 1010, 34); fill_stroke(c, rgb('F1E4C6'), 18)
        c.save(); rr(c, 105, 339, 870, 992, 28); c.clip()
        for i in range(3): line(c, [(96 + 222 * (i + 1), 340), (96 + 222 * (i + 1), 1330)], 5, rgb('C9B48C'), .55)
        for i in range(9): oval(c, 330 + 40 * i, 520 + 60 * i, 60 + 74 * i, 40 + 56 * i, .3); c.save(); c.set_source_rgba(.62, .54, .36, .28); c.set_line_width(4); c.stroke(); c.restore()
        R = random.Random(7)
        for _ in range(24): x, y = R.uniform(140, 940), R.uniform(380, 1300); pine(c, x, y, R.uniform(50, 86), rgb('7FA287'), int(x))
        c.restore(); P = [(300, 1130), (430, 1070), (350, 990), (520, 900), (640, 960), (760, 820), (660, 690), (800, 560)]
        def path(n):
            c.new_path(); c.move_to(*P[0])
            for i in range(1, len(P)): x0, y0 = P[i - 1]; x1, y1 = P[i]; c.curve_to(lerp(x0, x1, .5), y0, lerp(x0, x1, .5), y1, x1, y1)
        path(0); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*rgb('B3402E')); c.set_line_width(15); c.set_dash([34, 30], -t * 60); c.stroke(); c.set_dash([])
        sticker(c, (110, 900, 500, 1260), lambda c: car(c, 268, 1210, 260, lights=0, cover=0, t=t, antenna=False), rim=(1, 1, 1), w=6)
        x, y = 800, 500; v = (t * 1.2) % 1; c.arc(x, y + 60, 26 + 90 * v, 0, 2 * math.pi); c.set_source_rgba(1, .39, .22, .7 * (1 - v)); c.set_line_width(10); c.stroke(); head(c, x, y, 62, mood='scared', look=(-.8, .6), sun=0, halo=False)
        q = out_back((t - call.at(12) + .08) / .28, 1.8)
        if t > call.at(12) - .08:
            with Cam(c, max(.02, q), 600, 1100, rot=-.05): rr(c, 470, 1014, 380, 140, 40); fill_stroke(c, rgb('B3402E'), 14); text(c, '4 MILES', 660, 1112, 92, PAPER)
    vignette(c, .45)

def s_phone(c, t, u, d):
    k = t - call.at(17) + .05
    c.set_source_rgb(*rgb('0A1C30')); c.paint(); forest(c, 'deep'); wash(c, (.01, .03, .07), .45); glow(c, CX, 880, 820, rgb('A8D8FF'), .42)
    def screen(c):
        text(c, '9:17', -196, -452, 46, INK); on = k > 0
        for i in range(4): rr(c, 96 + i * 30, -456 - i * 13, 20, 16 + i * 13, 5); c.set_source_rgba(*INK, .22 if on else 1); c.fill()
        if on: q = out_cubic(k / .16); line(c, [(84, -506), (84 + 138 * q, -506 + 74 * q)], 15, rgb('F0283C'))
        c.save(); c.translate(0, -90); z = 1 + .10 * math.sin(t * 8) * on
        for i in range(3): r = (72 + i * 62) * z; c.new_path(); c.arc(0, 90, r, math.pi * 1.25, math.pi * 1.75); c.set_line_width(34); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*mix(rgb('9AA2C8'), INK, .2), 1 if not on else .30); c.stroke()
        c.arc(0, 88, 25, 0, 2 * math.pi); c.fill()
        if on: q = out_back(k / .22, 2); [line(c, [(-120 * q * s, -90 * q - 10), (120 * q * s, 90 * q + 40)], 40, rgb('F0283C')) for s in (1, -1)]
        c.restore(); text(c, 'NO SIGNAL' if on else 'SEARCHING', 0, 200, 86 if on else 74, rgb('F0283C') if on else rgb('6A72A8'))
    phone(c, CX, 820 + 12 * math.sin(t * 2.2), 1.0 * punch(u, .1), .04 + .012 * noise(t * 2), screen); two_hands(c, 1370); vignette(c, .45)

def s_title(c, t, u, d):
    with Cam(c, 1.0 + .05 * u / d, CX, 900): forest(c, 'deep'); wash(c, (.01, .02, .06), .25); glow(c, CX, 1010, 700, SUN, .26 * ease(u / .4))
    for x, y, s, a in ((250, 1330, 46, .05), (880, 1210, 32, .25)):
        q = ease(ramp(u, a, a + .2)); [(glow(c, x + k * s * .6, y, s * 1.3, CATEYE, .7 * q), oval(c, x + k * s * .6, y, s * .30, s * .19 * q, k * -.25), fillc(c, CATEYE)) for k in (-1, 1)]
    title_words(c, u, 800); gy = 1640; wk = t * 7
    def fig(c):
        f = [(-.13 * math.cos(wk), -.05 * max(0, math.sin(wk))), (.13 * math.cos(wk), -.05 * max(0, -math.sin(wk)))]; p = hero(c, CX - 30 + 40 * u, gy, 400, feet=f, hands=((-.16, .18), (.26, .10)), lean=.06, mood='tired', look=(.8, 0)); lantern(c, p['shoulder'][0] + .26 * 400, p['shoulder'][1] + .10 * 400 + 40, 74)
    glow(c, CX + 95, gy - 150, 330, SUN, .75); sticker(c, (300, 1180, 820, 1700), fig, w=6); vignette(c, .5)

def dirt(c, tod='night', y=1130):
    P = WOOD[tod]; g = cairo.LinearGradient(0, y, 0, H); g.add_color_stop_rgb(0, *rgb(P['tr'][0])); g.add_color_stop_rgb(1, *rgb(P['tr'][1])); c.rectangle(-80, y, W + 160, H); c.set_source(g); c.fill(); line(c, [(-80, y), (W + 80, y)], 14, INK); R = random.Random(5)
    for _ in range(38): x, yy = R.uniform(-40, W + 40), R.uniform(y + 30, H); oval(c, x, yy, R.uniform(8, 26), R.uniform(4, 10)); fillc(c, INK, .20)
def boot(c, x, y, s, lift=0.0, back=False, bend=0.0):
    """One big boot and shin from the side, toe to the right."""
    col = mix(EMBER, INK, .28) if back else EMBER; c.save(); c.translate(x, y - lift); c.rotate(-bend); c.scale(s, s); line(c, [(0, -120), (-60 * (1 + bend), -1700)], 168, INK); line(c, [(0, -120), (-60 * (1 + bend), -1700)], 124, mix(rgb('3A3F70'), INK, .3 if back else 0))
    c.new_path(); c.move_to(-86, -190); c.line_to(84, -190); c.curve_to(90, -110, 150, -104, 214, -84); c.curve_to(262, -66, 262, -10, 240, 0); c.line_to(-92, 0); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, col, 22); rr(c, -98, -34, 352, 36, 12); fill_stroke(c, mix(col, INK, .45), 14); rr(c, -96, -218, 192, 52, 24); fill_stroke(c, PAPER, 18)
    for i in range(3): line(c, [(20 + i * 34, -150 + i * 22), (70 + i * 34, -166 + i * 22)], 12, PAPER)
    c.restore()

def s_legs(c, t, u, d, still=False):
    run = 0 if still else ease(ramp(t, q1.at(5), q1.at(6) + .12)); sh = 7 * (1 - run) * math.sin(t * 52); p = t * 17
    with Cam(c, (1.0 if still else punch(u)) * 1.02, CX, 1000):
        forest(c, 'night', -110, 40); wash(c, (.01, .02, .06), .30); dirt(c)
        glow(c, 900, 1010, 560, (1, .95, .75), .22)
        for i, (x, b) in enumerate(((330, True), (560, False))): ph = p + i * math.pi; boot(c, x + sh * (1 if i else -1) + 70 * run * math.cos(ph), 1180 + i * 60, 1.0, 110 * run * max(0, math.sin(ph)), b, .22 * run * max(0, math.sin(ph)))
        if run > .2:
            for i in range(7): v = (t * 3 + i / 7) % 1; puff(c, 330 - 260 * v + i * 40, 1210 - 80 * v, 16 + 40 * v, rgb('B9CBD6'), .5 * (1 - v) * run)
        elif not still: [line(c, [(150 + s * 700, 800 + i * 90), (110 + s * 780, 800 + i * 90)], 12, PAPER, .5 + .5 * math.sin(t * 30 + i)) for s in (0, 1) for i in range(3)]
    vignette(c, .55)

def ic_run(c, x, y, s):
    c.save(); c.translate(x + 20, y + 58); c.rotate(-.16); c.scale(.62, .62); c.translate(-70, 0); c.new_path(); c.move_to(-96, -170); c.line_to(70, -170); c.curve_to(80, -100, 150, -100, 214, -80); c.curve_to(262, -62, 262, -10, 240, 0); c.line_to(-92, 0); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, EMBER, 22); rr(c, -98, -34, 352, 36, 12); fill_stroke(c, PAPER, 16)
    for i in range(3): line(c, [(16 + i * 34, -136 + i * 20), (66 + i * 34, -152 + i * 20)], 13, PAPER)
    c.restore(); [line(c, [(x - 118, y - 26 + i * 38), (x - 118 + (44, 62, 34)[i], y - 26 + i * 38)], 13, INK) for i in range(3)]
def ic_tall(c, x, y, s): bigpose(c, x, y + 124, 238, 1.0, 0, mood='calm', sun=0)
def s_choice1(c, t, u, d):
    s_legs(c, t, 5, 5, True); t0 = q1.at(7) - .06
    choice(c, t - t0, q1.at(9) - q1.at(7), a1.t0 - t0, 1, ((('RUN',), ic_run), (('STAND', 'TALL'), ic_tall)), timer=(q1.t1 + .02 - t0, a1.t0 - t0))

def s_chase(c, t, u, d):
    """What running does, in a red what-if."""
    z = t * 900; p = t * 13; fr = t > a1.at(8) + .32
    if fr: p = (a1.at(8) + .32) * 13; z = (a1.at(8) + .32) * 900
    vgrad(c, [(0, '3A0D22'), (.5, '8C2434'), (.72, 'D8553F'), (1, '5A1628')]); 
    for lay, (sp, hh, col) in enumerate(((.25, 560, '6E1C30'), (.55, 800, '4A1226'))):
        for i in range(8): x = (i * 190 - z * sp) % 1520 - 220; pine(c, x, 1190 + lay * 20, hh * (.8 + .06 * (i % 4)), rgb(col), i + lay * 9)
    c.rectangle(0, 1180, W, 800); fillc(c, 'A8402F'); [line(c, [((i * 260 - z * 1.4) % 1500 - 200, 1300 + (i % 3) * 120), ((i * 260 - z * 1.4) % 1500 - 60, 1300 + (i % 3) * 120)], 10, rgb('6E1C30'), .8) for i in range(6)]
    with Cam(c, 1.0 + .10 * ease(u / d), CX, 1050, 7 * noise(p) * (not fr)):
        sticker(c, (-200, 600, 760, 1330), lambda c: lion_side(c, 270 + 60 * ease(u / d), 1225, 600, ph=p * .75, gallop=1.0, col=rgb('14070F'), tail=.4), rim=rgb('FF9A5E'), w=5)
        rn = [(.17 * math.cos(p), -.10 * max(0, math.sin(p)) - .01), (-.17 * math.cos(p), -.10 * max(0, -math.sin(p)) - .01)]; sticker(c, (560, 600, 1200, 1330), lambda c: hero(c, 840, 1225, 420, feet=rn, hands=((.18 * math.cos(p + 1), .04), (-.18 * math.cos(p + 1), .04)), lean=.26, mood='shock', look=(-.8, 0)), rim=rgb('FFD9A0'), w=6)
    if fr:
        q = out_back((t - a1.at(8) - .32) / .2, 2); [line(c, [(CX - 250 * q, 940 - 250 * q * s), (CX + 250 * q, 940 + 250 * q * s)], w, col) for w, col in ((130, INK), (84, rgb('F0283C'))) for s in (1, -1)]
    vignette(c, .55, (.10, .01, .04))

def s_big(c, t, u, d):
    """Arms up, jacket open. Far behind him something puts its arms up too."""
    k = out_back((t - a1.at(9) - .02) / .4, 1.5); kj = ease((t - a1.at(12) + .08) / .35); z = ease((t - a1.at(14)) / .9)
    with Cam(c, punch(u) * (1.0 + .12 * z), CX, 1240, 3 * noise(t * 12) * kj):
        forest(c, 'night', -110, 40); tall(c, 925, 1120, 700, rgb('061A2B'), t, up=ease(ramp(t, a1.at(12) + .15, a1.at(14) + .7)), a=.72); glow(c, CX, 1050, 760, (1, .95, .76), .30); c.save(); c.translate(CX, 1500); c.scale(1, .16); glow(c, 0, 0, 420, (0, 0, .02), .7); c.restore()
        bigpose(c, CX, 1490, 760, max(0, min(1.12, k * .35 + kj * .72)), t, mood='scared' if z < .25 else 'smug', look=(0, .1), talk=0)
        if z > .15: [line(c, [(CX + s * (390 + 34 * i), 800 + 110 * i), (CX + s * (450 + 40 * i), 770 + 118 * i)], 15, SUN, z) for s in (-1, 1) for i in range(3)]
    vignette(c, .55)

def s_step(c, t, u, d):
    """Boots stepping back, to the left."""
    a, b = back.at(6), back.at(7) + .30; k = ease(ramp(t, a - .30, b)); s0 = ease(ramp(t, back.at(1), back.at(3)))
    with Cam(c, punch(u) * 1.03, 460, 1000):
        forest(c, 'night', -110, 40); wash(c, (.01, .02, .06), .32); dirt(c); x = 640 - 70 * s0
        for i in range(2): v = .55 * (1 if i == 0 else s0); oval(c, 800 + 0 * i, 1210 + i * 60, 120, 18); fillc(c, INK, .30 * v)
        boot(c, x - 60 - 230 * k, 1180, 1.0, 120 * math.sin(math.pi * k), True, -.10 * math.sin(math.pi * k)); boot(c, x + 110, 1240, 1.0, 0, False)
        for i in range(5): v = clamp((t - b + .04) * 2.4 - i * .06); puff(c, x - 100 - 230 + i * 50, 1200 - 60 * v, 20 + 46 * v, rgb('B9CBD6'), .55 * (1 - v)) if 0 < v < 1 else None
        for i in range(3): c.save(); c.translate(250 - i * 74, 780 + 6 * math.sin(t * 6)); poly(c, [(36, -44), (-24, 0), (36, 44), (12, 0)]); fillc(c, SUN, (.9 - .25 * i) * (1 if int(t * 5 + i) % 3 else .4)); c.restore()
    vignette(c, .55)

def paw(c, x, y, s, lift=0.0, far=False):
    c.save(); c.translate(x, y - lift); c.scale(s, s); q = mix(FUR, FUR_D, .6 if far else .10); line(c, [(70, -150), (210, -1700)], 250, INK); line(c, [(70, -150), (210, -1700)], 206, q); c.new_path(); c.move_to(180, -190); c.curve_to(60, -260, -110, -190, -170, -110); c.curve_to(-220, -40, -190, 0, -150, 0); c.line_to(150, 0); c.curve_to(210, -10, 220, -120, 180, -190); c.close_path(); fill_stroke(c, mix(q, FUR_L, .25), 22)
    for i in range(3): line(c, [(-128 + i * 74, -16), (-120 + i * 74, -78)], 14, INK)
    for i in range(4): xx = -178 + i * 74; poly(c, [(xx, -22), (xx - 26, 8), (xx + 14, 0)]); fill_stroke(c, PAPER, 8)
    c.restore()
def s_paw(c, t, u, d):
    """It takes one too."""
    k = ease(ramp(t, back.at(9) - .12, back.at(10) + .10)); th = 5 * math.exp(-max(0, t - back.at(10) - .10) * 9) * (t > back.at(10) + .10)
    with Cam(c, 1.04 + .05 * u / d, 560, 1000, 0, th * 3 * noise(t * 30)):
        forest(c, 'night', -110, 40); wash(c, (.01, .02, .06), .32); dirt(c); paw(c, 860, 1180, .92, 0, True); paw(c, 860 - 330 * k, 1250, 1.0, 150 * math.sin(math.pi * k)); 
        for i in range(6): v = clamp((t - back.at(10) - .08) * 2.4 - i * .05); puff(c, 380 + i * 56, 1250 - 70 * v, 22 + 52 * v, rgb('B9CBD6'), .55 * (1 - v)) if 0 < v < 1 else None
        glow(c, 60, 900, 620, (1, .95, .75), .20)
    vignette(c, .55)

def crown(c, x, y, r, col, seed):
    R = random.Random(seed); c.new_path(); n = 18
    for i in range(n * 2): a = i * math.pi / n + R.uniform(-.05, .05); q = r * (1 if i % 2 == 0 else .74) * R.uniform(.9, 1.08); c.line_to(x + math.cos(a) * q, y + math.sin(a) * q)
    c.close_path(); fillc(c, col); c.arc(x, y, r * .5, 0, 2 * math.pi); fillc(c, mix(col, (1, 1, 1), .05)); c.arc(x, y, r * .2, 0, 2 * math.pi); fillc(c, mix(col, (1, 1, 1), .10))
def s_above(c, t, u, d):
    """Straight down at midnight: him, the cat, and a very long shadow on the trail behind him."""
    k = u / d; c.set_source_rgb(*rgb('123047')); c.paint(); R = random.Random(21)
    with Cam(c, 1.10 - .10 * ease(k), CX, 900):
        c.new_path(); c.move_to(360, -40); c.curve_to(520, 500, 300, 900, 390, H + 40); c.line_to(720, H + 40); c.curve_to(650, 900, 840, 500, 690, -40); c.close_path(); fillc(c, '4C6B80'); [(oval(c, R.uniform(400, 690), R.uniform(0, H), R.uniform(5, 14), R.uniform(4, 9)), fillc(c, INK, .18)) for _ in range(40)]
        q = ease(ramp(k, .10, .95)); c.save(); c.translate(560, 1990 - 330 * q); c.rotate(-.03); tall(c, 0, 0, 760, rgb('0A1B2B'), t, a=.80, up=0); c.restore()
        g = cairo.RadialGradient(540, 930, 20, 540, 930, 560); g.add_color_stop_rgba(0, 1, .95, .72, .65); g.add_color_stop_rgba(1, 1, .95, .72, 0); poly(c, [(528, 930), (370, 380), (710, 380), (556, 930)]); c.set_source(g); c.fill()
        c.save(); c.translate(540, 470); c.rotate(.06 * math.sin(t)); line(c, [(0, -90), (26, -190), (-14 + 20 * math.sin(t * 2), -270)], 30, INK); line(c, [(0, -90), (26, -190), (-14 + 20 * math.sin(t * 2), -270)], 16, FUR_D); oval(c, 0, -40, 54, 112); fill_stroke(c, FUR, 11); oval(c, 0, 72, 46, 48); fill_stroke(c, FUR, 11); [(c.arc(s * 36, 42, 16, 0, 2 * math.pi), fill_stroke(c, rgb('8A5640'), 8)) for s in (-1, 1)]; oval(c, 0, 108, 26, 20); fill_stroke(c, FUR_L, 8); c.restore()
        c.save(); c.translate(542, 960); glow(c, 0, 0, 110, rgb('A9B6FF'), .4); oval(c, 0, 14, 62, 40); fill_stroke(c, mix(TEAL, INK, .1), 10); rr(c, -30, 22, 60, 44, 16); fill_stroke(c, SUN, 9); c.arc(0, 0, 38, 0, 2 * math.pi); fill_stroke(c, MOON, 10); c.save(); c.scale(1, 1.15); c.arc(0, -4, 32, 0, 2 * math.pi); c.restore(); fill_stroke(c, EMBER, 9); oval(c, 0, -46, 24, 14); fill_stroke(c, mix(EMBER, INK, .14), 8); c.restore()
        for i in range(26):
            s = 1 if i % 2 else -1; y = -40 + i * 78 + R.uniform(-30, 30); x = 540 + s * R.uniform(330, 560); crown(c, x, y, R.uniform(120, 190), mix(rgb('0B2638'), rgb('174660'), R.random() * .8), i)
    wash(c, (.02, .05, .16), .10); vignette(c, .6)

def s_past(c, t, u, d):
    """Closer than before. Its eyes follow something above and behind the camera."""
    k = u / d; c.set_source_rgb(*rgb('04101C')); c.paint()
    with Cam(c, 1.0 + .10 * ease(k), CX, 860, 2 * noise(t * 3)): forest(c, 'deep'); wash(c, (.01, .02, .05), .46); glow(c, CX, 900, 900, (1, .95, .78), .20); lion_head(c, CX, 910, 500, eyes=.95, pupil=.30, ear=.05 + .10 * k, look=(lerp(-.55, .60, ease(k)), -1.25), lit=.92)
    vignette(c, .78)

def s_slip(c, t, u, d, still=False):
    """The torch falls and rolls. For a moment its beam runs over the trees behind him."""
    ts = q2.at(3) - .02; k = 9 if still else max(0, t - ts); fall = clamp(k / .42); land_ = max(0, k - .42); x = 760 + 40 * fall + (170 * (1 - math.exp(-land_ * 1.6)) if land_ else 0); y = lerp(1090, 1560, fall ** 2) - (46 * abs(math.sin(land_ * 9)) * math.exp(-land_ * 5) if land_ else 0)
    ang = -1.20 - .70 * fall - .55 * ease(land_ / .50) - 3.35 * ease((land_ - .50) / .85) if k > 0 else -1.20   # slow while it points at the thing in the trees
    with Cam(c, (1.0 if still else punch(u)) * 1.02, CX, 950):
        forest(c, 'deep'); wash(c, (.005, .015, .04), .38)
        if land_ > 0 or fall > .3:      # the beam opens a window in the dark
            c.save(); a0, a1_ = ang - .36, ang + .36; c.new_path(); c.move_to(x, y); c.line_to(x + 2200 * math.cos(a0), y + 2200 * math.sin(a0)); c.line_to(x + 2200 * math.cos(ang), y + 2200 * math.sin(ang)); c.line_to(x + 2200 * math.cos(a1_), y + 2200 * math.sin(a1_)); c.close_path(); c.clip(); forest(c, 'night'); glow(c, x, y, 1500, (1, .95, .75), .40); tall(c, 300, 1190, 830, rgb('04101C'), t, up=0, lean=.10, eyes=.9); c.restore()
        bust(c, 470, 1010, 190, t, shiver=.4, mood='shock' if 0 < k < 1.1 else 'scared', look=(.8, .6 if k > 0 else .1), bends=(1, 1), hands=((-1.0, 3.2), (1.34, lerp(.62, 1.05, ease(k / .3)))) if not still else ((-1.0, 3.2), (1.0, 3.2)))
        flashlight(c, x if k > 0 else 742, y if k > 0 else 1108, .92, ang if k > 0 else -1.20); 
        if k <= 0: c.arc(728, 1132, 50, 0, 2 * math.pi); fill_stroke(c, EMBER, 18)
    vignette(c, .60)

def ic_pick(c, x, y, s):
    flashlight(c, x - 6, y + 62, .84, -.06, .9); c.save(); c.translate(x + 2, y - 44); c.rotate(math.pi + .0); c.scale(.42, .42); rr(c, -84, 60, 168, 200, 40); fill_stroke(c, TEAL, 22); rr(c, -100, 40, 200, 70, 30); fill_stroke(c, PAPER, 18); c.arc(0, -10, 96, 0, 2 * math.pi); fill_stroke(c, EMBER, 22); c.save(); c.translate(-88, -40); c.rotate(-.5); rr(c, -30, -70, 60, 120, 30); c.restore(); fill_stroke(c, EMBER, 20); c.restore()
def ic_leave(c, x, y, s):
    c.save(); c.rectangle(x - 200, y - 172, 400, 316); c.clip(); [boot(c, x - 74 + i * 62, y + 64 + i * 12, .40, 0, i == 0) for i in (0, 1)]; flashlight(c, x + 74, y + 100, .50, .05, .7); c.restore()
def s_choice2(c, t, u, d):
    s_slip(c, t, 5, 5, True); t0 = q2.at(7) - .06
    choice(c, t - t0, max(.3, q2.at(11) - q2.at(7)), a2.t0 - t0, 1, ((('PICK', 'IT UP'), ic_pick), (('LEAVE', 'IT'), ic_leave)), timer=(q2.t1 + .02 - t0, a2.t0 - t0))

def catvision(c, t):
    vgrad(c, [(0, '0F2A14'), (.45, '3E7A34'), (.60, '7FB54A'), (1, '2C5A28')]); 
    for i in range(12): pine(c, -40 + i * 108, 1180, 420 + 130 * ((i * 7) % 4) / 3, mix(rgb('2A5A2A'), rgb('3E7A34'), (i % 3) / 3), i)
    c.rectangle(0, 1170, W, 800); g = cairo.LinearGradient(0, 1170, 0, H); g.add_color_stop_rgb(0, *rgb('8FC24E')); g.add_color_stop_rgb(1, *rgb('2C5A28')); c.set_source(g); c.fill()
def catmask(c, k=1.0):
    """The dark edge of a cat's eye around the picture."""
    c.push_group(); c.set_source_rgb(*rgb('040A06')); c.paint(); c.set_operator(cairo.OPERATOR_CLEAR); c.new_path(); c.move_to(-160, 860); c.curve_to(180, 330 - 60 * k, 900, 330 - 60 * k, W + 160, 860); c.curve_to(900, 1690, 180, 1690, -160, 860); c.close_path(); c.fill(); m = c.pop_group(); c.set_source(m); c.paint()
def s_bend(c, t, u, d):
    """Through the cat's eyes: a person bends down and turns into a deer."""
    k = ease(ramp(t, a2.at(3), a2.at(5) + .15)); m = ease(ramp(t, a2.at(12) - .06, a2.at(12) + .24)); D = rgb('0B1F10')
    with Cam(c, 1.0 + .06 * u / d + .05 * out_back((t - a2.at(16)) / .25, 2) * (t > a2.at(16)), CX, 1000):
        catvision(c, t)
        if m < 1:
            ln = 1.42 * k; c.push_group(); hero(c, lerp(500, 440, k), 1230, 640, lean=ln, crouch=.06 * k, feet=((-.09 - .02 * k, 0), (.05, 0)), hands=((lerp(-.13, .10, k), lerp(.20, .36, k)), (lerp(.15, .20, k), lerp(.20, .37, k))), mood='calm', look=(.6, .3), tilt=.42 * k, pack=True); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(1 - m)
        if m > 0:
            z = out_back((t - a2.at(12) + .06) / .32, 1.5); c.push_group()
            with Cam(c, .92 + .08 * z, 500, 1230): deer(c, 470, 1230, 400, D); cx, cy = 716, 706; c.save(); c.translate(cx, cy + 6); c.rotate(.10); cap(c, 66, 9); c.restore(); oval(c, 730, 728, 9, 9); fillc(c, CATEYE)
            g = c.pop_group(); c.set_source(g); c.paint_with_alpha(m)
    catmask(c, .4 + .2 * math.sin(t * 2)); vignette(c, .5, (.0, .05, .0))
    if t > a2.at(16) + .02:
        q = out_back((t - a2.at(16) - .02) / .24, 2.2); text(c, '!', 860, 720, 230 * max(.05, q), SUN, stroke=18)

def s_dark(c, t, u, d):
    gr = ease(ramp(t, four.at(2) + .05, four.at(2) + .30)) * (1 - ease(ramp(t, four.at(3) - .22, four.at(3) - .05))); c.set_source_rgb(*rgb('02060C')); c.paint(); sh = 9 * gr
    with Cam(c, 1.0 + .10 * u / d, CX, 860, sh * noise(t * 22), sh * noise(t * 20, 3)):
        forest(c, 'deep'); wash(c, (.004, .01, .025), .86); lion_head(c, CX, 880, 430, lit=.10 + .16 * gr, eyes=1.0, ear=.75 * gr, mouth=.95 * gr, pupil=.45, look=(0, -.1), blink=1 if .30 < u < .40 else 0)
    vignette(c, .7)

def s_backs(c, t, u, d):
    """It backs up. Ears flat, eyes wide, looking over the camera."""
    kb = ease(ramp(t, four.at(8) - .10, four.at(10) + .50)); z = lerp(1.0, .56, kb)
    with Cam(c, 1.0 + .04 * u / d, CX, 1050, 3 * noise(t * 7)):
        forest(c, 'deep'); wash(c, (.005, .015, .04), .16); y = lerp(1300, 1120, kb); lion_front(c, CX + 8 * math.sin(t * 16) * kb * (1 - kb) * 4, y, 560 * z, t, low=.60 + .25 * kb, step=t * 16 * (0 < kb < 1), tuck=1, lit=.80, eyes=.8, ear=lerp(.35, 1.0, ease(ramp(t, four.at(3), four.at(6)))), wide=lerp(.2, 1.0, ease(ramp(t, four.at(4), four.at(7)))), pupil=.05, look=(.05, -1.35))
        spot(c, CX, y - 190 * z, 700, .36, .6, warm=.14)
    vignette(c, .62)

def s_relief(c, t, u, d):
    """Two thin trunks stand right behind him. They were not there before."""
    k = ease(u / d)
    with Cam(c, 1.0 + .10 * k, 480, 960, 0, 0):
        forest(c, 'night', -110, -40); wash(c, (.005, .015, .05), .30); F = rgb('030B14'); sw = 5 * math.sin(t * .9)
        for x0, x1 in ((742, 770), (872, 850)): line(c, [(x0 + sw, -60), (lerp(x0, x1, .5) + (26 if x0 > 800 else -20), 760), (x1, 1560)], 66, F)
        for i in range(4): x = 640 + i * 30 + sw; q = 420 + 330 * ease(ramp(k, .1, 1)); line(c, [(700, -60), (x - 10, q - 190), (x - 22 + 6 * i, q)], 17, F)
        c.save(); c.translate(810, 1560); c.scale(1, .2); glow(c, 0, 0, 330, (0, 0, 0), .8); c.restore(); bust(c, 400, 1000, 230, t, mood='happy' if u > .55 * d else 'tired', look=(.1, 0), hands=((-1.0, 3.2), (1.0, 3.2)), tilt=-.05)
    vignette(c, .6)

def rays(c, x, y, t, a, n=16, col=SUN_L, r1=1900):
    for i in range(n): q = i * 2 * math.pi / n + t * .05; poly(c, [(x, y), (x + r1 * math.cos(q), y + r1 * math.sin(q)), (x + r1 * math.cos(q + .17), y + r1 * math.sin(q + .17))]); fillc(c, col, a)
def s_rise(c, t, u, d):
    k = out_cubic(u / d * .9); P = WOOD['dawn']['sky']; N = WOOD['deep']['sky']; q = ease((u + .10) / .5); sy = lerp(1080, 790, k)
    with Cam(c, 1.0 + .06 * k, CX, 950):
        vgrad(c, [(i / 3, mix(rgb(N[min(2, i)]), rgb(P[i]), q)) for i in range(4)], -40, 960, W, H); glow(c, CX, sy, 820, SUN, .95 * k); rays(c, CX, sy, t, .15 * k); c.arc(CX, sy, 132, 0, 2 * math.pi); fillc(c, 'FFF3CC', q)
        blit(c, woods('deep', sky=False), -110, 0, 1 - q) if q < 1 else None; blit(c, woods('dawn', sky=False), -110, 0, q); c.save(); c.translate(CX, 1010); c.scale(.5, 1); glow(c, 0, 0, 900, SUN_L, .42 * k); c.restore()
    vignette(c, .28)
def s_gold(c, t, u, d):
    k = ease(u / .5)
    with Cam(c, 1.0 + .06 * u / d, CX, 900):
        vgrad(c, [(0, 'B8518E'), (.45, 'FF9A62'), (1, 'FFE0A0')]); glow(c, CX, 860, 1000, SUN_L, .85 * k); rays(c, CX, 860, t, .22 * k); bust(c, CX, 940, 400, t, mood='happy' if u > .22 else 'tired', blink=0, hands=((-3, 6), (3, 6)), front=(False, False))
    vignette(c, .22)

def man_shadow(c, x, y0, y1, w, a, col=(.16, .07, .22)):
    """Long shadow of the hero running away from the viewer: feet at y0 (near), cap at y1 (far)."""
    P = lambda v: lerp(y0, y1, v); c.push_group(); c.set_source_rgb(*col)
    for k in (-1, 1): poly(c, [(x + k * w * .20, P(0)), (x + k * w * .74, P(0)), (x + k * w * .40, P(.40)), (x + k * w * .02, P(.40))]); c.fill(); poly(c, [(x + k * w * .40, P(.70)), (x + k * w * .58, P(.68)), (x + k * w * .80, P(.40)), (x + k * w * .62, P(.38))]); c.fill()
    poly(c, [(x - w * .42, P(.36)), (x + w * .42, P(.36)), (x + w * .44, P(.70)), (x + w * .16, P(.76)), (x - w * .16, P(.76)), (x - w * .44, P(.70))]); c.fill(); r = w * .36; poly(c, [(x - w * .13, P(.74)), (x + w * .13, P(.74)), (x + w * .13, P(.82)), (x - w * .13, P(.82))]); c.fill(); oval(c, x, P(.865), r, r * .98); c.fill(); poly(c, [(x + r * .2, P(.90)), (x + r * 1.55, P(.885)), (x + r * 1.5, P(.865)), (x + r * .3, P(.862))]); c.fill(); oval(c, x, P(.93), r * .92, r * .62); c.fill()
    g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
def s_shadow(c, t, u, d):
    """Down the trail: the cat, his shadow, and then a second one."""
    g_ = ease(ramp(t, sun.at(8), sun.at(10) + .35)); q = ease(ramp(t, sun.t1 + .05, sun.t1 + 1.05)); r = ease(ramp(t, sun.t1 + .75, sun.t1 + 1.6))
    with Cam(c, 1.0 + .05 * ease(u / d), CX, 1000, 3 * q * noise(t * 5)):
        blit(c, woods('dawn', 3, 640), -110, 0); glow(c, CX, 1900, 1500, SUN_L, .34); lion_front(c, CX + 8, 800, 150, t, low=.7, lit=1, eyes=.5, ear=.9, wide=.8, pupil=.06, look=(0, -1.3), tuck=1)
        man_shadow(c, 610, 2010, lerp(1500, 905, g_), 250, .72)
        if q > 0:
            c.save(); x = lerp(-60, 392, q); c.translate(x, 2040); c.scale(1.35, 1); tall(c, 0, 0, 1290, (.12, .04, .18), t, up=0, lean=.12 * q, a=.80); c.restore()
            if r > 0:       # one arm goes round his shoulders
                for i in range(4): line(c, [(470, 1010), (560 + 60 * r, 1050 + i * 8), (560 + 150 * r, 1078 + i * 34 * r)], 13, (.12, .04, .18), .80 * r)
    vignette(c, .30 + .25 * q)

def s_eye(c, t, u, d):
    """What the cat sees."""
    k = ease(u / d); c.set_source_rgb(*FUR); c.paint()
    with Cam(c, 1.0 + .42 * k, CX, 880):
        for i in range(60): R = random.Random(i); x, y = R.uniform(-60, W + 60), R.uniform(0, H); line(c, [(x, y), (x + R.uniform(-20, 20), y + R.uniform(40, 90))], 7, FUR_D, .45)
        def lid(): c.new_path(); c.move_to(-40, 1010); c.curve_to(190, 470, 780, 360, W + 60, 740); c.curve_to(960, 1290, 330, 1420, -40, 1010); c.close_path()
        lid(); c.set_source_rgb(*INK); c.set_line_width(120); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); c.save(); lid(); c.clip(); c.set_source_rgb(*CATEYE); c.paint(); g = cairo.RadialGradient(CX, 880, 150, CX, 880, 560); g.add_color_stop_rgba(0, .30, .42, .08, .9); g.add_color_stop_rgba(.55, .86, .96, .43, 0); g.add_color_stop_rgba(1, .30, .30, .05, .8); c.set_source(g); c.paint()
        for i in range(48): a = i * math.pi / 24; line(c, [(CX + 290 * math.cos(a), 880 + 290 * math.sin(a)), (CX + 420 * math.cos(a), 880 + 420 * math.sin(a))], 7, rgb('7A8A2A'), .5)
        c.arc(CX, 880, 282, 0, 2 * math.pi); fillc(c, INK); c.save(); c.arc(CX, 880, 268, 0, 2 * math.pi); c.clip(); g = cairo.LinearGradient(0, 620, 0, 1150)
        for p, col in ((0, '5A2A6E'), (.40, 'D8607A'), (.62, 'FFB26E'), (.64, 'B06A5E'), (1, '3E2250')): g.add_color_stop_rgb(p, *rgb(col))
        c.set_source(g); c.paint(); glow(c, CX, 940, 230, SUN_L, .9)
        for i in range(9): pine(c, 290 + i * 62, 965, 150 + 40 * (i % 3), rgb('4E2A58'), i)
        tall(c, 592, 1096, 440, rgb('12061A'), t, up=0, lean=-.10); hero(c, 520, 1100, 176, mood='calm', look=(0, 0), hands=((-.16, .18), (.16, .18)), sun=1); c.restore()
        c.save(); c.translate(CX - 130, 740); c.rotate(-.5); c.scale(1, .55); c.arc(0, 0, 56, 0, 2 * math.pi); c.restore(); fillc(c, (1, 1, 1), .85); c.arc(CX + 150, 1010, 20, 0, 2 * math.pi); fillc(c, (1, 1, 1), .6)
        g = cairo.LinearGradient(0, 480, 0, 760); g.add_color_stop_rgba(0, .05, .04, .10, .75); g.add_color_stop_rgba(1, .05, .04, .10, 0); c.set_source(g); c.paint(); c.restore()
    vignette(c, .5)

def fingers(c, x, y, s, rot, k):
    """A hand with fingers that are far too long, as a shadow. x,y: the palm; k: how far the fingers have spread."""
    B = (0, 0, 0); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); line(c, [(0, 40), (90, 1100)], 104, B); oval(c, 0, 0, 104, 128); c.fill()
    for i in range(4):
        a = -math.pi / 2 + (i - 1.5) * lerp(.10, .30, k); L = (400, 500, 490, 390)[i]; bx, by = (i - 1.5) * 54, -70; m = (bx + math.cos(a) * L * .52, by + math.sin(a) * L * .52); e = (m[0] + math.cos(a - .12 + .10 * i) * L * .52, m[1] + math.sin(a - .12 + .10 * i) * L * .52); line(c, [(bx, by), m], 50, B); line(c, [m, e], 36, B); c.arc(*m, 29, 0, 2 * math.pi); c.fill()
    line(c, [(-80, 30), (-230, -70), (-270, -250)], 44, B); c.restore()
def s_end(c, t, u, d):
    """The light goes off his face: first the shape of a hand, then all of it."""
    k = ease(ramp(u, .0, .95)); z = ease(ramp(u, .95, 1.75)); q = .45 * k + .55 * z
    with Cam(c, 1.0 + .13 * ease(u / d), CX, 900, 3 * noise(t * 6) * k):
        vgrad(c, [(0, mix(rgb('B8518E'), rgb('1C0C2A'), q)), (.5, mix(rgb('FF9A62'), rgb('4A1C38'), q)), (1, mix(rgb('FFE0A0'), rgb('200C26'), q))]); glow(c, CX, 860, 1000, SUN_L, .8 * (1 - q)); rays(c, CX, 860, t, .20 * (1 - q))
        c.push_group(); fingers(c, lerp(1500, 905, k), lerp(1010, 985, k), 1.10, -1.02, k); m = c.pop_group()
        c.push_group(); bust(c, CX, 940, 400, t, shiver=.5 * k, mood='scared' if u > .20 else 'happy', look=(0, 0), spark=.9 if u > .20 else None, hands=((-3, 6), (3, 6)), front=(False, False)); c.set_operator(cairo.OPERATOR_ATOP)
        c.set_source_rgba(.16, .05, .26, .60); c.mask(m); c.set_source_rgba(.07, .02, .16, .58 * z); c.paint(); c.set_operator(cairo.OPERATOR_OVER); g = c.pop_group(); c.set_source(g); c.paint()
    vignette(c, .3 + .5 * q)
    if t > TOTAL - .10: c.set_source_rgb(.01, .01, .02); c.paint()

SHOTS = [(0, s_stare), (hook.at(4) - .04, s_face), (hook.at(8) - .06, s_still), (call.t0 - .05, s_watch), (call.at(4) - .06, s_alone), (call.at(9) - .06, s_map), (call.at(15) - .06, s_phone), (title.t0 - .06, s_title), (q1.t0 - .05, s_legs), (q1.at(7) - .06, s_choice1), (a1.at(2) - .06, s_chase), (a1.at(8) + .62, s_big),
         (back.t0 - .06, s_step), (back.at(8) - .06, s_paw), (mid.t0 - .06, s_above), (mid.at(7) - .06, s_past), (q2.t0 - .06, s_slip), (q2.at(7) - .06, s_choice2), (a2.at(2) - .10, s_bend), (four.t0 - .08, s_dark), (four.at(3) - .06, s_backs), (news.t0 - .08, s_relief),
         (sun.t0 - .04, s_rise), (sun.at(5) - .06, s_gold), (sun.at(7) - .06, s_shadow), (look.t0 - .06, s_eye), (end.t0 - .22, s_end)]
STARTS = [a for a, _ in SHOTS] + [TOTAL]

def draw(c, t):
    SUNNY[0] = ease(ramp(t, sun.at(5) - .06, sun.at(5) + .50)) * (1 - ease(ramp(t, end.t0 + .70, end.t0 + 1.55)))      # gold at sunrise, and then something stands in the light
    i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i])
    if f is not s_title and t < TOTAL - .10: night_clock(c, minute(t), M0, M1, 1 - ease(ramp(t, look.t0 - .1, look.t0 + .3)), math.exp(-((t - sun.t0 - .1) * 2.2) ** 2) * 1.4)
    if t < TOTAL - .10: draw_caption(c, CH, t, hide=('title',))
    if sun.t0 - .04 <= t < sun.t0 + .10: wash(c, (1, .97, .86), .70 * (1 - (t - sun.t0 + .04) / .14))

if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2))
    m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet':
        P = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P * 10:P * 10 + 10], f'out/_s{P}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
