"""Episode 7: through the ice. One minute to breathe, ten minutes to move, no choice cards. The lake is a mirror: from the second dive on, the whole picture is flipped left to right."""
import sys
from assets_ice import *

PLAN = [('hook', 0, .22), ('gasp', .05, .80), ('title', .08, .36), ('ten', .10, .34), ('coat', .08, .30), ('turn', .10, .34), ('kick', .10, .16), ('under', .16, .50), ('out', .12, .20), ('warm', .12, .24), ('sun', .16, .46), ('sign', .10, .42), ('end', .10, 1.85)]
L, TOTAL = timeline('ep07', PLAN)
CH = caption_chunks(L)
hook, gasp, title, ten, coat_, turn, kick, under, out, warm, sun, sign, end = [L[k] for k, _, _ in PLAN]
for ch in CH:
    if ch['key'] == 'hook' and hook.at(9) - .10 < ch['t0'] < hook.at(13) - .10 or ch['key'] == 'coat' and ch['t0'] < coat_.at(6) - .10 or ch['key'] == 'out' and out.at(6) - .1 < ch['t0'] < out.at(11) - .1: ch['col'] = EMBER
M0, M1 = 1272, 1908      # 9:12 PM to sunrise at 7:48
minute = clock([(0, 1272), (gasp.t0, 1272), (gasp.t1, 1273), (ten.t0, 1273), (coat_.t0, 1274), (turn.t0, 1276), (kick.t0, 1279), (under.t0, 1281), (out.t0, 1282), (warm.t0 - .34, 1284), (warm.t0 + .04, 1302), (warm.at(9), 1310), (sun.t0 - .36, 1316), (sun.t0 + .04, 1908), (TOTAL, 1912)])
FLIP = out.t0 - .08      # from here on he is on the other side
LEFT = [(0, 600), (ten.at(1) - .04, 600), (ten.t1, 552), (coat_.t0, 540), (coat_.t1, 455), (turn.t0, 420), (turn.t1, 296), (kick.t0, 262), (kick.t1, 118), (under.t0, 98), (under.t1 + .2, 27), (out.t0, 14), (out.at(5), 9), (TOTAL, 9)]
def left(t):
    """Seconds his arms and legs have left."""
    for (a, x), (b, y) in zip(LEFT, LEFT[1:]):
        if t <= b: return lerp(x, y, ramp(t, a, b))
    return LEFT[-1][1]
def cold(t): return clamp((600 - left(t)) / 600) ** .75
def shake(t, t0, a=16, d=7, f=52): return a * math.exp(-(t - t0) * d) * math.cos((t - t0) * f) if t >= t0 else 0.0
def dim(c, a, col=(.01, .04, .09)): wash(c, col, a)
def floorshade(c, a=.55, y0=1130, y1=1420, col=(.03, .02, .07)): lgrad(c, 0, y0, 0, y1, ((0, col, 0), (1, col, a))); c.rectangle(0, y0, W, H - y0); c.fill()
def arrow(c, pts, w, col, k=1.0, head_=2.1):
    """Curved arrow along pts, drawn up to k."""
    n = len(pts) - 1; m = max(1, int(n * clamp(k))); P = pts[:m + 1]; a = math.atan2(P[-1][1] - P[-2][1], P[-1][0] - P[-2][0]); x, y = P[-1]; tri = [(x + math.cos(a) * w * 1.9, y + math.sin(a) * w * 1.9), (x + math.cos(a + 2.2) * w * head_, y + math.sin(a + 2.2) * w * head_), (x + math.cos(a - 2.2) * w * head_, y + math.sin(a - 2.2) * w * head_)]
    line(c, P, w + 16, INK); poly(c, tri); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, col, 16); line(c, P, w, col); poly(c, tri); fillc(c, col)

# ---------------- hook ----------------
TB = hook.at(2) - .06
def s_crack(c, t, u, d):
    """The first frame is already too late."""
    k = clamp(.42 + u * 1.3); br = ramp(t, TB, TB + .55); dn = 210 * br * br; gx, gy = 612, 1210
    with Cam(c, 1.02 + .07 * ease(u / d), 560, 980, shake(t, TB, 18) + 3 * noise(t * 11), shake(t, TB, 14, 7, 44)):
        blit(c, lake('night'), -210, 0); moon(c, 868, 452, 66); lake_sign(c, 206, 838, 330, t); cabin_out(c, 922, 812, 188, t)
        pose = dict(lean=-.10 + .10 * math.sin(u * 9), feet=((-.17, -.01), (.15, -.045 * (1 - br))), hands=((-.24, -.06 - .10 * br), (.25, -.03 - .12 * br)), pack=False)
        if br < .5: c.push_group(); c.save(); c.translate(0, 2 * gy + 6); c.scale(1, -1); hero(c, gx, gy, 620, mood='smug', look=(0, 0), **pose); c.restore(); g = c.pop_group(); m = cairo.LinearGradient(0, gy, 0, gy + 560); m.add_color_stop_rgba(0, 0, 0, 0, .50 * (1 - br * 2)); m.add_color_stop_rgba(1, 0, 0, 0, .03); c.set_source(g); c.mask(m)
        sled(c, 178, 1236, 270, t, .02 * noise(t * 9), rope=(gx - .24 * 620 * .9, gy - 260 + dn) if br < .7 else None); cracks(c, gx, gy + 14, 820, k, 2, 11, .33, 13)
        if br > 0:      # the plate under him goes
            q = ease(ramp(br, 0, .5)); R = random.Random(3); hole = [(gx + 280 * q * (1 + R.uniform(-.14, .14)) * math.cos(i * .5236), gy + 24 + 104 * q * (1 + R.uniform(-.12, .12)) * math.sin(i * .5236)) for i in range(12)]; poly(c, hole); fill_stroke(c, rgb('020C12'), 14)
        c.save()
        if br > 0: c.rectangle(-200, -200, 1500, gy + 40 + 200); c.clip()
        hero(c, gx, gy + dn, 620, mood='shock', look=(.1, 1.1 - br), **pose); c.restore()
        if br > 0:
            for i, (dx, dy, rot, w) in enumerate(((-196, 40, .55, 190), (190, 44, -.60, 200), (10, 92, .12, 230))):
                rr_ = rot * ease(br) * 1.2; ca, sa = math.cos(rr_), math.sin(rr_); shard(c, [(gx + dx + w * (a * ca - b * .30 * sa) * .5, gy + dy + 26 * br + w * (a * sa + b * .30 * ca) * .5) for a, b in ((-1, -.5), (.2, -1), (1, -.2), (.7, .9), (-.6, 1))], 26 + 20 * br, lw=11)
            splash(c, gx, gy + 66, (t - TB) * 1.1, .62, 6)
    vignette(c, .5)
def s_plunge(c, t, u, d):
    """Down into the black."""
    k = out_cubic(ramp(u, 0, .95)); y = lerp(420, 1010, k) - 46 * ease(ramp(u, .8, d)); cy = -190 * ease(ramp(u, .10, 1.2))
    with Cam(c, 1.0 + .06 * u / d, CX, 960, 0, cy + shake(t, L['hook'].at(3), 16)):
        def body(c):
            c.save(); c.rectangle(-300, 778, W + 600, 1600); c.clip(); soft(c, 590, y, 330, 420, rgb('5FD0D8'), .16); bubbles(c, 590, y + 120, t, 30, tall=640, size=30, spread=230, speed=.95, seed=5); c.restore(); floater(c, 590, y, 108, t, mood='shock', look=(.1, -1.1), hands=((-1.75, -.2 + .15 * math.sin(t * 9)), (1.75, -.1 + .15 * math.sin(t * 9 + 2))), kick=1.6, puff_=.75); c.save(); c.rectangle(-300, 778, W + 600, 1600); c.clip(); bubbles(c, 600, y + 20, t, 12, tall=460, size=20, spread=60, speed=1.1, seed=9); c.restore()
        cut(c, t, 770, 376, 812, 108, 48, body=body, sled_=None, amp=16, over=lambda c: (splash(c, 594, 764, u + .10, 1.10, 4, dur=1.25), [shard(c, [(x + a * w, 752 + 9 * math.sin(t * 6 + x) + b * 24 + a * w * sl) for a, b in ((-.5, -.5), (.3, -.9), (.5, .1), (-.2, .7))], 26, lw=10) for x, w, sl in ((424, 130, .28), (772, 120, -.34))]))
    dim(c, .30 * ease(ramp(u, .7, d))); vignette(c, .62)
NY = 1128
def mitts(c, x, y, r, dx=.0, ey=NY + 8, sp=300, cold_=0.0, up=0.0):
    """Both arms over the near edge, mittens flat on the ice."""
    for k in (-1, 1): arm(c, (x + k * r * .95, y + r * 1.62), (x + k * sp + dx, ey - up), r * .92, k, cold_, e=(x + k * (sp * .80), y + r * 1.30 - up * .4))
def s_notyet(c, t, u, d):
    """He wants out. Not yet."""
    a, b = hook.at(9), hook.at(13); pop_ = out_back(ramp(u, 0, .34), 1.3); hv = ease(ramp(t, a - .02, hook.at(11))) * (1 - ease(ramp(t, hook.at(12) - .05, hook.at(12) + .28))); y = lerp(1010, 830, pop_) - 118 * hv + 22 * ease(ramp(t, b, b + .3)); r = 172; ny_ = t > b - .04
    with Cam(c, punch(u, .05) + .05 * u / d, CX, 900, shake(t, hook.at(10), 12)):
        hole_view(c, t, body=lambda c: in_water(c, 540, y, r, t, 1010, mood='scared' if not ny_ else 'cold', look=(.0, .5) if not ny_ else (0, -.1), shiver=.8, blink=1 if b + .12 < t < b + .22 else 0, tilt=.03 * math.sin(t * 7)), near=lambda c: mitts(c, 540, y, r, up=10 * hv), near_y=NY)
        splash(c, 540, 1010, u + .06, .55, 8, dur=.7); cross_(c, 540, 1150, 128 * (1 - ease(ramp(t, b - .10, b + .10))), t - hook.at(10) + .03) if t < b + .09 else None
        if ny_: breath(c, 560, y + 60, r * .8, t, 1.1, .9)
    wash(c, (1, .2, .2), .26 * (1 - (t - hook.at(10) + .03) / .18)) if 0 < t - hook.at(10) + .03 < .18 else None; vignette(c, .55)

# ---------------- minute one ----------------
def s_gasp(c, t, u, d):
    """Cold shock."""
    cs = gasp.at(5); g = max(0, math.sin(t * 11.5)) ** 2; y = 850 - 26 * g; k = t - cs
    with Cam(c, 1.30 + .10 * ease(u / d), 540, 860, 5 * noise(t * 14)):
        hole_view(c, t, body=lambda c: in_water(c, 540, y, 178, t, 1010, mood='shock', talk=.25 + .75 * g, look=(.12 * noise(t * 3), -.2), shiver=1.0, tilt=.04 * math.sin(t * 6)), near_y=NY + 10, near=lambda c: mitts(c, 540, 850, 178, ey=NY + 20))
        for i in range(3): v = (t * 1.83 + i / 3) % 1; puff(c, 560 + 40 * i + 170 * v, 930 - 60 * v, 24 + 74 * v, (.88, .95, 1), .55 * (1 - v))
        if k > -.05:
            for i in range(3): v = clamp((k - i * .16) / .75); c.arc(540, 960, 150 + 620 * out_cubic(v), 0, 2 * math.pi); c.set_source_rgba(.52, .85, 1, .85 * (1 - v)); c.set_line_width(34 * (1 - v) + 3); c.stroke() if 0 < v < 1 else c.new_path()
    q = ease(ramp(t, cs - .05, cs + .5)); wash(c, (.20, .55, 1), .20 * q); frost(c, -50, -50, W + 100, H + 100, .75 * q); vignette(c, .5)
def s_minute(c, t, u, d):
    """A minute only for breathing. The viewer can do it too."""
    a, b, e = gasp.at(14) - .06, gasp.at(16) - .10, title.t0 - .16; p = clamp(ramp(t, gasp.at(8) - .10, e)); io = ease(ramp(t, a, b - .12)) * (1 - ease(ramp(t, b, e - .02))); br = t > a; y = 838 - 18 * io; r = 172; cal = ease(ramp(t, a, a + .3))
    with Cam(c, punch(u, .05) + .07 * ease(u / d), CX, 830):
        hole_view(c, t, body=lambda c: in_water(c, 540, y, r, t, 1012, mood='scared' if not br else ('shock' if t < b else 'calm'), look=(1.3 * math.sin(2 * math.pi * p) * (1 - cal), -1.3 * math.cos(2 * math.pi * p) * (1 - cal)), shiver=1 - .85 * cal, blink=1 if br and (a + .55 < t < b - .05 or t > b + .25) else 0, talk=.35 if a < t < a + .5 else 0), near_y=NY + 10); c.rectangle(-200, -200, W + 400, H + 400); c.new_sub_path(); c.arc(540, 806, 350, 0, 2 * math.pi); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); fillc(c, (.01, .04, .09), .46); c.set_fill_rule(cairo.FILL_RULE_WINDING)
        ringwatch(c, 540, 806, 372, p, t, mmss(60 * p))
        if br:
            rad = lerp(226, 322, io); c.arc(540, 806, rad, 0, 2 * math.pi); c.set_source_rgba(.70, .97, 1, .80); c.set_line_width(20); c.stroke()
            w_, t0 = ('IN', a) if t < b else ('OUT', b); z = max(.02, out_back((t - t0) / .22, 1.8)) * lerp(.9, 1.15, io)
            with Cam(c, z, 540, 540): text(c, w_, 540, 574, 112, ICE_L, stroke=15)
        if t > b: [puff(c, 575 + 330 * v, y + 95 - 90 * v * v, 20 + 86 * v, (.90, .97, 1), .75 * (1 - v)) for i in range(6) for v in (clamp((t - b) / .95 - i * .09),) if v > 0]
    vignette(c, .55)

# ---------------- title ----------------
def aerial(c, t, z=1.0, rot=0.0, cx=CX, cy=1180):
    """The frozen lake from high above; the hole at cx, cy."""
    if 'air' not in ICEC:
        S = 2600; s, q = surface(S, S); g = cairo.RadialGradient(S / 2, S / 2, 60, S / 2, S / 2, S * .60)
        for p_, col in ((0, '7DB6CF'), (.25, '9CCADC'), (.6, '6BA3C2'), (1, '2D5F85')): g.add_color_stop_rgb(p_, *rgb(col))
        q.set_source(g); q.paint(); R = random.Random(12)
        for i in range(60): soft(q, R.uniform(0, S), R.uniform(0, S), R.uniform(120, 420), R.uniform(30, 110), (1, 1, 1), R.uniform(.05, .20), .35)
        for i in range(30): soft(q, R.uniform(0, S), R.uniform(0, S), R.uniform(90, 300), R.uniform(40, 120), rgb('1F5876'), R.uniform(.05, .16), R.uniform(0, 3))
        for i in range(8): cracks(q, R.uniform(0, S), R.uniform(0, S), R.uniform(300, 700), 1, 40 + i, 5, 1.0, 4, (1, 1, 1), .40, ink=False)
        for i in range(500): q.arc(R.uniform(0, S), R.uniform(0, S), R.uniform(1.5, 5), 0, 2 * math.pi); fillc(q, (1, 1, 1), R.uniform(.15, .5))
        cracks(q, S / 2, S / 2, 1250, 1, 21, 15, 1.0, 13, hub=96); cracks(q, S / 2, S / 2, 520, 1, 33, 11, 1.0, 9, hub=96); m = 34
        for ring in (230, 430, 700):      # the rings of the web
            for i in range(m): a0, a1 = 2 * math.pi * i / m, 2 * math.pi * (i + 1) / m; line(q, [(S / 2 + ring * R.uniform(.94, 1.05) * math.cos(a0), S / 2 + ring * R.uniform(.94, 1.05) * math.sin(a0)), (S / 2 + ring * R.uniform(.94, 1.05) * math.cos(a1), S / 2 + ring * R.uniform(.94, 1.05) * math.sin(a1))], 5, (1, 1, 1), .75) if R.random() < .62 else None
        for dy in (-13, 13): line(q, [(0, S / 2 + 250 + dy), (S * .22, S / 2 + 150 + dy), (S / 2 - 150, S / 2 + 6 + dy)], 6, rgb('2F6C8A'), .7)
        P = [(S / 2 + 104 * R.uniform(.84, 1.16) * math.cos(i * .4488), S / 2 + 104 * R.uniform(.84, 1.16) * math.sin(i * .4488)) for i in range(14)]; poly(q, P); q.set_line_join(cairo.LINE_JOIN_ROUND); q.set_source_rgb(*INK); q.set_line_width(26); q.stroke_preserve(); q.set_source_rgb(*ICE_L); q.set_line_width(13); q.stroke_preserve(); fillc(q, '03121A'); ICEC['air'] = s
    c.save(); c.translate(cx, cy); c.rotate(rot); c.scale(z, z); blit(c, ICEC['air'], -1300, -1300); ripples(c, 0, 0, t, 82, 3, 1.0, .5, 1.4); c.rotate(-rot); topdown(c, 0, 0, 76, -.35 + .1 * math.sin(t * 2), t, .75, 1); c.restore()
ICEC = {}
def s_title(c, t, u, d):
    """One small cap in a very big lake."""
    aerial(c, t, 1.55 - .42 * ease(u / d * 1.05), -.10 + .16 * u / d); lgrad(c, 0, 380, 0, 1000, ((0, '071B33', .0), (.2, '071B33', .46), (.8, '071B33', .46), (1, '071B33', 0))); c.rectangle(0, 380, W, 620); c.fill(); dim(c, .12)
    with Cam(c, .97, CX, 700): title_words(c, u, 700)
    vignette(c, .6)

# ---------------- ten minutes ----------------
def s_ten(c, t, u, d):
    """The number starts to run."""
    x, y, r = 540, 712, 98
    with Cam(c, punch(u, .05) + .04 * u / d, CX, 860):
        cut(c, t, 800, 330, 770, 104, 50, body=lambda c: floater(c, x, y + 6 * math.sin(t * 4), r, t, mood='scared', look=(.1, -1.0), kick=1.3, cold=cold(t) * .7, hands=((-1.95, 1.55 + .3 * math.sin(t * 7)), (1.95, 1.55 + .3 * math.sin(t * 7 + 2.5)))), sign_=False, moon_=False, cab=False, amp=9)
        z = out_back(ramp(u, .02, .30), 1.7); run = t > ten.at(1) - .04; p = max(0, math.sin(t * 21)) if run else 0
        with Cam(c, max(.02, z) * (1 + .018 * p), CX, 440):
            glow(c, CX, 440, 560, rgb('7FE3F5'), .40); rr(c, 176, 322, 728, 236, 92); fill_stroke(c, rgb('0B2742'), 18, INK); rr(c, 190, 336, 700, 208, 80); c.set_source_rgb(*ICE); c.set_line_width(9); c.stroke(); g = cairo.LinearGradient(0, 360, 0, 520); g.add_color_stop_rgb(0, 1, 1, 1); g.add_color_stop_rgb(1, *rgb('8FE0F5')); text(c, mmss(left(t)), CX, 510, 196, stroke=10, source=g)
    vignette(c, .5)
def s_limbs(c, t, u, d):
    """From the fingers in, from the toes up."""
    a, l = ramp(t, ten.at(7) - .05, ten.at(7) + .75), ramp(t, ten.at(9) - .05, ten.at(9) + .75); q = ramp(t, ten.at(11) - .05, ten.at(11) + .3); lp = 1 - q; x, y, r = 540, 640, 122
    with Cam(c, punch(u, .05) + .05 * u / d, CX, 900, 4 * noise(t * 13) * q):
        water(c, t, -40, 540, .95); dim(c, .06); glow(c, x, y + 260, 640, COLD, .22 * max(a, l))
        hd = lambda k: (k * lerp(2.05, 1.75, q), lerp(1.35 + .30 * math.sin(t * 8 + k), 2.75, q)); floater(c, x, y, r, t, mood='cold' if q < .5 else 'sad', look=(0, .9), hands=(hd(-1), hd(1)), kick=1.4 * lp, cold=.06 + .72 * ease(a), coldl=.06 + .72 * ease(l), puff_=.5)
        for sd, (x_, y_), k in ((-1, hd(-1), a), (1, hd(1), a)): [line(c, [(x + x_ * r + 78 * math.cos(an), y + y_ * r + 78 * math.sin(an)), (x + x_ * r + (78 + 40 * k) * math.cos(an), y + y_ * r + (78 + 40 * k) * math.sin(an))], 11, rgb('BFE4FF'), math.sin(math.pi * clamp(k))) for an in (-2.6, -1.9, -1.2, -.5) if 0 < k < 1]
        specks(c, t, (0, 300, W, 1500), 20, .5, 11)
    vignette(c, .6)

# ---------------- the coat ----------------
def s_zip(c, t, u, d):
    """Take it off? No."""
    no = coat_.at(1) - .03; k = ease(ramp(u, .04, .40)); off = ease(ramp(t, no, no + .22)); x, y, r = 520, 660, 150; zy = lerp(1.42, 2.55, k) - .75 * off
    with Cam(c, punch(u, .04) + .05 * u / d, CX, 840, shake(t, no, 14)):
        water(c, t, -40, 640, 1.0)
        def open_(c):      # the zipper comes down, the stripes come out
            v = clamp((zy - 1.36) / 1.2); top, bot = y + r * 1.22, y + r * zy
            if v > .04: P = [(x, bot), (x - r * .46 * v, top), (x + r * .46 * v, top)]; poly(c, P); c.save(); c.clip(); c.set_source_rgb(*rgb('F6EFE4')); c.paint(); [line(c, [(x - r, y + r * (1.22 + .25 * i)), (x + r, y + r * (1.22 + .25 * i))], r * .11, RED) for i in range(7)]; c.restore(); [line(c, [(x, bot), (x + q * r * .46 * v, top)], w, col) for q in (-1, 1) for w, col in ((r * .15, INK), (r * .06, SUN))]
        floater(c, x, y, r, t, mood='cold' if t < no else 'shock', look=(.25, 1.3) if t < no else (0, 0), hands=((-1.95, 1.8 + .2 * math.sin(t * 6)), (.30 + 1.5 * off, zy + .10 - .2 * off)), es=(None, (x + r * (1.62 + .2 * off), y + r * (2.95 - .2 * off))), front=(False, True), kick=1.0, cold=cold(t) * .8, puff_=.45, inside=open_); bubbles(c, x, y + 60, t, 8, tall=420, size=16, spread=300, seed=4); specks(c, t, (0, 340, W, 1500), 24, .5, 12)
        cross_(c, x, y + r * 2.0, 190, t - no)
    wash(c, (1, .2, .2), .26 * (1 - (t - no) / .18)) if 0 < t - no < .18 else None; vignette(c, .55)
def s_xray(c, t, u, d):
    """Full of air."""
    up = ease(ramp(t, coat_.at(10) - .10, coat_.t1 + .1)); x, y, r = 470, 700 - 62 * up + 8 * math.sin(t * 5), 146; R = random.Random(8); cells = []
    for i in range(400):      # pack round air pockets into the coat
        q = R.uniform(.12, .34); dx, dy = R.uniform(-1.42, 1.42), R.uniform(1.30, 3.45)
        if abs(dx) + q < 1.50 - .20 * abs(dy - 2.4) and dy + q < 3.66 and dy - q > 1.24 and all(math.hypot(dx - a, dy - b) > q + e + .02 for a, b, e in cells): cells.append((dx, dy, q))
    with Cam(c, punch(u, .05) + .04 * u / d, CX, 840):
        water(c, t, -40, 480, 1.0); glow(c, x, y + r * 2.3, 560, rgb('BFF7F2'), .30 + .12 * up)
        def air(c):
            for i, (dx, dy, q) in enumerate(cells): z = out_back((u - .10 - .030 * i) / .25, 2.2) if u > .10 + .030 * i else 0; bubble_(c, x + dx * r, y + dy * r, q * r * (1 + .05 * math.sin(t * 5 + i)) * z) if z > .02 else None
        floater(c, x, y, r, t, mood='shock' if u < .6 else 'happy', look=(0, 1.1), hands=((-2.15, 1.2 + .1 * math.sin(t * 5)), (2.15, 1.2 + .1 * math.sin(t * 5 + 1))), kick=.7, cold=cold(t) * .8, puff_=1.0, xray=1.0, zip_=0, inside=air)
        for i in range(8): v = (t * .8 + (i // 2) / 4) % 1; sd = (-1, 1)[i % 2]; ax, ay = x + sd * r * 2.02, y + r * (4.0 - 1.75 * v); al = min(1, 3.4 * math.sin(math.pi * v)) * up; [line(c, [(ax - 38, ay + 36), (ax, ay), (ax + 38, ay + 36)], w, col, al) for w, col in ((36, INK), (20, SUN))] if al > .02 else None
        f = ease(ramp(u, .2, 1.0)); fish(c, lerp(1250, 915, f), 1010 + 12 * math.sin(t * 3), 235, t, face=-1, look=-.6, mouth=1 if 1.2 < u < 1.5 else 0); specks(c, t, (0, 340, W, 1500), 24, .5, 12)
    vignette(c, .5)

# ---------------- turn round ----------------
def s_turn(c, t, u, d):
    """From above: he points at the thin ice, then back the way he came."""
    k = ease(ramp(t, turn.at(1) - .10, turn.at(1) + .50)); hx, hy = 620, 800
    if 'top' not in ICEC:
        s, q = surface(W + 200, H + 200); q.translate(100, 100); lgrad(q, 0, 0, W, 0, ((0, '9BCBDD'), (.45, '6FA9C4'), (1, '2F6B8C'))); q.paint(); R = random.Random(31); [soft(q, R.uniform(0, W * .7), R.uniform(0, H), R.uniform(90, 260), R.uniform(30, 80), (1, 1, 1), R.uniform(.12, .32), .2) for _ in range(26)]; [(q.arc(R.uniform(0, W), R.uniform(0, H), R.uniform(2, 7), 0, 2 * math.pi), fillc(q, (1, 1, 1), R.uniform(.2, .6))) for _ in range(160)]
        for dy in (-34, 34): line(q, [(-100, 1130 + dy), (130, 1010 + dy), (hx - 300, 868 + dy)], 13, rgb('3F7F9E'), .8)
        cracks(q, hx, hy, 900, 1, 51, 9, 1.0, 14, hub=300); cracks(q, 960, 760, 380, 1, 57, 9, 1.0, 9); P = [(hx + 318 * R.uniform(.90, 1.10) * math.cos(i * .3927), hy + 318 * R.uniform(.90, 1.10) * math.sin(i * .3927)) for i in range(16)]; poly(q, P); q.set_line_join(cairo.LINE_JOIN_ROUND); q.set_source_rgb(*INK); q.set_line_width(56); q.stroke_preserve(); q.set_source_rgb(*ICE_L); q.set_line_width(30); q.stroke_preserve(); g = cairo.RadialGradient(hx, hy, 20, hx, hy, 330); g.add_color_stop_rgb(0, *rgb('0C3B4A')); g.add_color_stop_rgb(1, *rgb('03141C')); q.set_source(g); q.fill(); ICEC['top'] = s
    with Cam(c, punch(u, .05) + .04 * u / d, CX, 840):
        blit(c, ICEC['top'], -100, -100); ripples(c, hx, hy, t, 300, 3, 1.0, .5, 1.2); topdown(c, hx, hy, 330, -math.pi * k + .06 * math.sin(t * 5), t, .55, 1); topsled(c, 128, 1016, 1.0, -.42)
        P = [(hx + 400 * math.cos(a), hy + 400 * math.sin(a)) for a in [-.35 - 2.35 * i / 24 for i in range(25)]]; arrow(c, P, 38, SUN, ramp(t, turn.at(1) - .06, turn.at(1) + .34)) if t > turn.at(1) - .04 else None
    vignette(c, .5)
def topsled(c, x, y, s, rot=-.10):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); rr(c, -190, -78, 330, 156, 50); fill_stroke(c, RED, 17); rr(c, -165, -54, 250, 108, 34); c.set_source_rgb(*mix(RED, INK, .25)); c.set_line_width(9); c.stroke(); c.arc(-40, 0, 62, 0, 2 * math.pi); fill_stroke(c, rgb('EDE6D6'), 15); text(c, 'BAIT', -40, 17, 46, rgb('2B6F8A')); line(c, [(-150, -46), (110, -58)], 24, INK); line(c, [(-150, -46), (110, -58)], 10, rgb('F6C23A')); c.restore()
def s_thick(c, t, u, d):
    """Thin ahead, thick behind. It held him, and the sled."""
    a = turn.at(4); k = ease(ramp(u, 0, .7)); m1, m2 = out_back(ramp(u, .16, .46), 1.6), out_back(ramp(t, a - .1, a + .2), 1.6)
    zm = ease(ramp(t, turn.at(5) - .1, turn.t1 + .2))
    with Cam(c, 1.0 + .03 * u / d + .17 * zm, 330, 830, lerp(-26, 34, ease(u / d))):
        cut(c, t, 760, 440, 790, 172, 30, body=lambda c: floater(c, 616, 676, 96, t, mood='scared' if t < a else 'calm', look=(lerp(.9, -1.5, k), .1), hands=((-1.55, .72), (1.75, 1.75 + .2 * math.sin(t * 6))), kick=1.1, cold=cold(t) * .8), sled_=196, ss=300, growl=.22, crackr=ease(ramp(u, .1, .8)), sign_=False, moon_=True)
        def ruler(x, y0, y1, z, col):      # how thick it is
            if z > .02: ym = (y0 + y1) / 2; h = (y1 - y0) / 2 * z; [line(c, P, w, cc) for w, cc in ((30, INK), (14, col)) for P in ([(x, ym - h), (x, ym + h)], [(x - 26, ym - h), (x + 26, ym - h)], [(x - 26, ym + h), (x + 26, ym + h)])]
        ruler(300, 736, 892, m2, rgb('39C46D')); tick_(c, 176, 966, 62, t - a); ruler(846, 730, 756, m1, rgb('FF5A4A')); cross_(c, 926, 850, 66, u - .34, .9)
        q = max(0, 1 - abs(t - turn.at(7)) / .4); soft(c, 200, 800, 420, 130, rgb('BFFFE0'), .5 * q)
    vignette(c, .5)
# ---------------- kick ----------------
def s_kick(c, t, u, d):
    """Arms flat, legs behind him, out he comes."""
    kk = ramp(t, kick.at(2) - .05, kick.at(6) - .02); lv = ease(kk); on = kk > 0; x = lerp(500, 408, lv) + 12 * math.sin(t * 15) * on; y = lerp(690, 640, lv); r = 104; dn = ease(ramp(t, kick.at(1) - .18, kick.at(1) + .02)); tl = lerp(.72, .10, lv)
    with Cam(c, punch(u, .04) + .06 * u / d, 480, 800, 50, shake(t, kick.at(1), 10)):
        hx = min(338, x - 150); pose = dict(tilt=tl, kick=.30 + 1.0 * on, flat=((hx - 40, 706 - 110 * (1 - dn)), (hx + 66, 714 - 70 * (1 - dn))), cold=cold(t) * .85, spread=.40, mood='scared' if not on else 'cold', look=(-1.2, .1))
        def body(c):
            fx, fy = x + math.cos(tl) * r * 5.1, y + math.sin(tl) * r * 5.1 + r * .6
            prone(c, x, y, r, t, **pose)
            if on: [puff(c, fx + 20 + 190 * v, fy + math.sin(i * 2.4) * 70 - 40 * v, 16 + 40 * v, rgb('CFF6F8'), .55 * (1 - v)) for i in range(10) for v in ((t * 2.2 + i / 10) % 1,)]
        cut(c, t, 760, 400, 1010, 124, 34, body=body, sled_=44, growl=.3, on_ice=lambda c: prone(c, x, y, r, t, part='front', **pose), amp=8 + 6 * on, cab=False, moon_=True, over=lambda c: [splash(c, 905, 762, ((t * 2.3 + i / 2) % 1) * .8, .42, 5 + i, n=4, dur=.8, wide=.8) for i in (0, 1)] if kk > .18 else None)
    vignette(c, .5)
def s_edge(c, t, u, d):
    """The edge lets go."""
    a, b = kick.at(8), kick.at(10) - .04; k = ease(ramp(t, a - .30, b)); f = ramp(t, b, b + .60); y = 800 + 520 * f * f; r = 186
    with Cam(c, 1.10 + .14 * ease(ramp(u, 0, .9)), 540, 940, shake(t, b, 26) + 6 * noise(t * 17) * k, shake(t, b, 20, 7, 40)):
        hole_view(c, t, body=lambda c: in_water(c, 540, y, r, t, 1014, mood='scared' if t < b - .3 else 'shock', look=(0, 1.2 - f), shiver=.6, tilt=.05 * math.sin(t * 9)), near_y=NY, crack=k, crackx=560, near=None if f > 0 else lambda c: mitts(c, 540, y, r, sp=260, cold_=cold(t)))
        if f > 0:
            for i, (dx, rot, w) in enumerate(((-250, -.35, 330), (60, .22, 300), (330, .5, 300))): an = rot * ease(f) * 1.3; ca, sa = math.cos(an), math.sin(an); shard(c, [(540 + dx + w * .5 * (p * ca - q * .34 * sa), NY + 36 - 60 * f + 150 * f * f + w * .5 * (p * sa + q * .34 * ca)) for p, q in ((-1, -.6), (.1, -1), (1, -.5), (.8, .8), (-.5, 1))], 40, lw=13)
            c.save(); c.rectangle(-200, 0, W + 400, NY - 6 + 10 * math.sin(t * 6)); c.clip(); mitts(c, 540, y - 60, r, ey=NY - 40 + 420 * f * f, sp=260 - 60 * f, up=170 * math.sin(math.pi * min(1, f * 1.2)), cold_=cold(t)); c.restore(); [(oval(c, 540 + dx * (.55 + f), 1060 - vy * f + 900 * f * f, 13, 18, .3), fill_stroke(c, ICE_L, 9)) for dx, vy in ((-420, 700), (-300, 980), (-240, 620), (250, 1010), (300, 700), (430, 900), (-360, 400), (370, 420))]
    wash(c, (.8, .95, 1), .5 * (1 - (t - b) / .12)) if 0 < t - b < .12 else None; vignette(c, .58)

# ---------------- the crossing ----------------
def s_sink(c, t, u, d):
    """Under. The light that was above slides round until it is below."""
    ang = math.pi * ease(ramp(u, .10, d + .02)); x, y = 540, 860; k = ramp(u, 0, d)
    c.save(); c.translate(x, y); c.rotate(ang); g = cairo.RadialGradient(0, -760, 40, 0, -500, 1900)
    for p_, col in ((0, 'BFF7F2'), (.10, '2F97A6'), (.28, '10485A'), (.55, '062430'), (1, '020B11')): g.add_color_stop_rgb(p_, *rgb(col))
    c.set_source(g); c.paint(); hy = lerp(-430, -820, k); soft(c, 0, hy, 520, 240, rgb('D6FFFB'), .75); R = random.Random(9); poly(c, [(150 * R.uniform(.8, 1.2) * math.cos(i * .4488), hy + 62 * R.uniform(.8, 1.2) * math.sin(i * .4488)) for i in range(14)]); fillc(c, 'EFFFFE', .95)
    for i in range(9): a = -.7 + i * .175; lgrad(c, 0, hy, 0, hy + 1300, ((0, 'D6FFFB', .12), (1, 'D6FFFB', 0))); poly(c, [(-10, hy), (10, hy), (math.sin(a) * 1300 + 60, hy + 1300), (math.sin(a) * 1300 - 60, hy + 1300)]); c.fill()
    bubbles(c, 0, 160, t, 46, way=-1, tall=1000, size=34, spread=420, speed=1.0, seed=6, fan=.30); c.restore()
    c.save(); c.translate(x, y); c.rotate(.5 * math.sin(ang * 1.0) - .10); c.translate(-x, -y); floater(c, x, y - 130, 98, t, mood='shock', look=(.5 * math.sin(ang), -1 + 1.2 * k), hands=((-1.8, .1 + .3 * math.sin(t * 7)), (1.8, .2 + .3 * math.sin(t * 7 + 2))), kick=1.5, cold=cold(t) * .9, puff_=.7); c.restore()
    bubbles(c, x, y, t * 1.2, 16, way=-1 if ang < 1.5 else 1, tall=520, size=40, spread=520, speed=1.2, seed=13, fan=.5); dim(c, .12 * k, (0, .03, .05)); vignette(c, .62)
LX, LY = 590, 505
def s_quiet(c, t, u, d):
    """So quiet. (Look at the bubbles, and at the fish.)"""
    k = ease(u / d); y = 985 + 14 * math.sin(t * 1.4); see = ease(ramp(t, under.at(9) - .1, under.at(9) + .3))
    with Cam(c, 1.0 + .07 * k, LX, 800, 8 * math.sin(t * .9), 6 * math.sin(t * .7)):
        deep(c, t, LX, LY, .75 + .25 * see); fish(c, lerp(1130, 690, ease(ramp(u, .15, d + .4))), 800 + 20 * math.sin(t * 2), 176, t, face=-1, flip=-1, look=-.4, mouth=1 if 1.3 < u < 1.6 else 0); bubbles(c, 486, y + 30, t, 30, way=1, tall=860, size=27, spread=46, speed=.30, drift=150, fan=.10)
        sticker(c, (120, 640, 800, 1500), lambda c: floater(c, 452, y, 66, t * .35, mood='calm', look=(lerp(1.3, .7, see), lerp(-.5, -1.5, see)), blink=1 if .55 < u < .85 else 0, hands=((-1.9, .75 + .2 * math.sin(t * 1.5)), (1.95, .55 + .2 * math.sin(t * 1.5 + 1))), kick=.7, cold=cold(t) * .9, puff_=.7), rim=(.62, .96, .96), w=3, a=.55)
    vignette(c, .55)
def s_swim(c, t, u, d):
    """He kicks for the light."""
    k = ease(u / d); z = lerp(1.12, 1.75, k * k); y = lerp(1010, 700, k); wt = ease(ramp(u, d - .34, d - .02))
    with Cam(c, z, LX, LY + 160, 0, 60 * k):
        deep(c, t, LX, LY, 1.0, low=.25); bubbles(c, 600, y + 60, t, 34, way=1, tall=900, size=24, spread=60, speed=.70, seed=5, drift=130, fan=.10)
        sticker(c, (180, 300, 980, 1500), lambda c: floater(c, lerp(500, 575, k), y, 74, t, mood='scared', look=(.2, -1.4), hands=((-1.0 - .5 * math.sin(t * 8), -1.25 + .8 * max(0, math.sin(t * 8))), (1.0 + .5 * math.sin(t * 8), -1.25 + .8 * max(0, math.sin(t * 8)))), bends=(1, -1), kick=1.7, cold=cold(t) * .95, puff_=.6), rim=(.75, 1, 1), w=3, a=.6)
    wash(c, (.92, 1, 1), wt); vignette(c, .45 * (1 - wt))

# ---------------- the other side (everything from here is flipped) ----------------
def s_belly(c, t, u, d):
    """Out, on his belly, like a seal."""
    k = out_cubic(ramp(u, .02, d * .95)); x = lerp(560, 190, k); y = lerp(700, 640, ease(ramp(u, 0, .35))); r = 104; tl = lerp(.55, .0, ease(ramp(u, .0, .42)))
    with Cam(c, 1.03 + .04 * u / d, 480, 820, lerp(-60, 130, k)):
        def me(c):
            for i in range(7): v = clamp(k * 1.3 - i * .05); line(c, [(x + r * 4.5, 716 + 3 * (i % 3)), (560, 716 + 3 * (i % 3))], 6, rgb('CFF6F8'), .5 * v) if x + r * 4.5 < 560 else None
            prone(c, x, y, r, t * .8, tilt=tl, kick=.5 * (1 - k), arms=((-2.0, .72), (-1.3, .84)), cold=.80, mood='cold', look=(-.6, .1), spread=.25); drops(c, x + r * 1.6, y + r * .1, r * .9, t, 6); drops(c, x, y + r * .2, r * .8, t, 4, 8)
        cut(c, t, 760, 430, 900, 130, 34, on_ice=me, sled_=-40, ss=250, growl=.3, amp=12, over=lambda c: splash(c, 600, 758, u + .12, .80, 7, dur=.72))
        [puff(c, x - 40 - 90 * v, 700 - 40 * v, 12 + 30 * v, (1, 1, 1), .55 * (1 - v)) for i in range(5) for v in ((t * 2.4 + i / 5) % 1,)] if k < .96 else None
    wash(c, (.92, 1, 1), 1 - ease(u / .26)) if u < .26 else None; vignette(c, .5)
def ghost_man(c, x, y, s, a, t):
    """White outline of him on his feet."""
    c.push_group(); sticker(c, (x - s, y - s * 1.4, x + s, y + 40), lambda c: hero(c, x, y, s, pack=False, mood='shock', look=(0, 1.0), hands=((-.24, .02), (.24, .02))), rim=(1, 1, 1), w=9, a=1); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
def blit(c, s, x=0, y=0, a=1.0):
    """Like the kit's, but the edge rows go on past the picture, so a background that was moved never leaves a gap."""
    c.set_source_surface(s, x, y); q = c.get_source(); q.set_filter(cairo.FILTER_BILINEAR); q.set_extend(cairo.EXTEND_PAD); c.paint() if a >= .999 else c.paint_with_alpha(a)
def s_stand(c, t, u, d):
    """Do not stand up."""
    a = out.at(10) - .10; k = out_back(ramp(t, out.at(7) - .10, out.at(9) + .05), 1.2); x0 = t - a; gx, gy = 640, 1130
    with Cam(c, 1.0 + .05 * u / d, 560, 900, shake(t, a, 15)):
        blit(c, lake('night'), -210, -60); moon(c, 868, 402, 62); lake_sign(c, 190, 782, 280, t); cabin_out(c, 926, 754, 176, t); soft(c, 1010, 1210, 330, 100, (.0, .05, .08), .95); oval(c, 1060, 1206, 250, 70); fill_stroke(c, rgb('03121A'), 13)
        cracks(c, gx, gy + 6, 520, ramp(t, out.at(8) - .05, a + .35), 14, 9, .33, 12)
        if k > .02: ghost_man(c, gx, gy + 12 * math.sin(t * 30) * (x0 > -.3), lerp(150, 590, k), .92 - .30 * ease(ramp(x0, 0, .2)), t)
        prone(c, 270, 1092, 118, t, kick=0, flat=((40, 1180), (140, 1196)), cold=.75, mood='scared', look=(1.1, -.9), spread=.05); drops(c, 450, 1110, 110, t, 5); cross_(c, gx, 900, 150, x0)
    wash(c, (1, .2, .2), .26 * (1 - x0 / .18)) if 0 < x0 < .18 else None; vignette(c, .52)
def s_roll(c, t, u, d):
    """Seen from above: he lies flat and rolls away from the hole, over and over, until it goes quiet."""
    if 'rol' not in ICEC:       # drawn on its side: the hole is at the large x, he rolls towards the small x; the camera turns it so he lies across the frame
        s, q = surface(2300, 1600); q.translate(820, -80); lgrad(q, -300, 0, W, 0, ((0, '5E9CB9'), (.5, '8CC3D8'), (1, 'B9E0EA'))); q.paint(); R = random.Random(77); [soft(q, R.uniform(-700, W), R.uniform(150, 1500), R.uniform(30, 90), R.uniform(90, 280), (1, 1, 1), R.uniform(.10, .30), .2) for _ in range(44)]; [(q.arc(R.uniform(-800, W), R.uniform(100, 1500), R.uniform(2, 7), 0, 2 * math.pi), fillc(q, (1, 1, 1), R.uniform(.2, .6))) for _ in range(230)]; P = [(1130 + 280 * R.uniform(.88, 1.12) * math.cos(i * .3927), 850 + 400 * R.uniform(.88, 1.12) * math.sin(i * .3927)) for i in range(16)]; poly(q, P); q.set_line_join(cairo.LINE_JOIN_ROUND); q.set_source_rgb(*INK); q.set_line_width(56); q.stroke_preserve(); q.set_source_rgb(*ICE_L); q.set_line_width(30); q.stroke_preserve(); fillc(q, '03141C'); ICEC['rol'] = s; ICEC['rolP'] = P
    st = out.at(16) - .06; v = 1 - (1 - ramp(t, out.at(11) - .06, st + .10)) ** 1.5; x = lerp(790, 246, v); phi = 2 * math.pi * 3.0 * v; ck = clamp(ramp(t, out.at(11) - .6, st)) ** .8
    with Cam(c, 1.0 + .04 * u / d, CX, 840, 3 * noise(t * 14) * (1 - v)):
        c.save(); c.translate(CX, 566); c.rotate(-math.pi / 2); c.scale(.92, .92); c.translate(-790, -880)
        blit(c, ICEC['rol'], -820, 80); c.save(); c.rectangle(x + 40, 0, W, H); c.clip(); smear(c, 250, 812, 700, 1160, t, a=.62); c.restore()
        c.save(); c.rectangle(-1200, -400, W + 2400, H + 800); q_ = ICEC['rolP']; c.move_to(*q_[0]); [c.line_to(*p) for p in q_[1:]]; c.close_path(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip(); c.set_fill_rule(cairo.FILL_RULE_WINDING); cracks(c, 872, 850, 640, ck, 63, 10, 1.0, 14); c.restore(); bob = 1 + .035 * abs(math.sin(phi)); soft(c, x - 26, 900, 190, 400, (.02, .12, .2), .55); roller(c, x, 640, 116 * bob, phi, mood='scared' if v < .97 else 'calm')
        if t > st + .16: [line(c, [(x + sd * (190 + 14 * i), 560 + 60 * i), (x + sd * (240 + 20 * i), 540 + 70 * i)], 13, PAPER, 1 - ramp(t, st + .16, st + .7)) for sd in (-1, 1) for i in (0, 1, 2)]
        c.restore()
    vignette(c, .48)

# ---------------- warm ----------------
def s_hut(c, t, u, d):
    """Wet things on the line, him in a quilt."""
    a, b = warm.at(6) - .10, warm.at(7) - .02; fly = ease(ramp(t, a, a + .34)); wr = out_back(ramp(t, b, b + .36), 1.25); x, y, r = 372, 812, 138; sh = 1 - .6 * min(1, wr); wet = t < a
    with Cam(c, punch(u, .05) + .05 * u / d, 520, 860):
        hut(c, t, coat_=fly if t > a else 0); soft(c, 372, 1560, 420, 110, (0, 0, 0), .5); face = dict(mood='cold' if wr < .6 else 'calm', look=(.8, .1)); sx = sh * r * .022 * math.sin(t * 58)
        sitter(c, x + sx, y, r, 1.0 if wet else 0.0)
        if wr < .4: [arm(c, (x + sx + k * r, y + r * 1.62), (x + sx - k * r * .38, y + r * 2.30), r, k, .5, col=COAT if wet else rgb('F6EFE4')) for k in (-1, 1)]
        if wet: drops(c, x, y + r * 1.3, r * 1.3, t, 9); soft(c, 372, 1590, 330, 46, rgb('9FE3F2'), .5)
        if 0 < fly < 1: c.save(); c.translate(lerp(x, 700, fly), lerp(980, 420, fly) - 190 * math.sin(math.pi * fly)); c.rotate(-2.2 * (1 - fly)); drying(c, 0, 0, 260, t, 'coat', 0); c.restore()
        if t > b: quilt(c, x, y, r * lerp(.8, 1, wr), t, 0, wr, floor=y + r * 5.15)
        head(c, x + sx, y, r, halo=False, **face); breath(c, x + 30, y + 80, r * .7, t, 1.2, .5 * (1 - wr)) if wr < .9 else None
    floorshade(c, .40, 1200, 1500); vignette(c, .46)
def s_chest(c, t, u, d):
    """Chest first. Hands can wait."""
    a, b = warm.at(12) - .10, warm.at(14) - .06; z = out_back(ramp(t, a, a + .30), 1.5); h = ease(ramp(t, a, a + .6)); q = out_back(ramp(t, b - .10, b + .16), 1.3); x, y, r = 540, 690, 190
    with Cam(c, punch(u, .05) + .05 * u / d, CX, 860):
        c.save(); c.translate(CX, 860); c.scale(1.22, 1.22); c.translate(-600, -900); hut(c, t); c.restore(); wash(c, (.06, .02, .08), .30); longjohns(c, x, y, r); quilt(c, x, y, r, t, open_=.92, floor=H + 80); glow(c, x, y + r * 2.0, 560, EMBER, .42 * h)
        hotbottle(c, x, y + r * 2.05 - 240 * (1 - z), 300 * max(.05, z), t, h) if t > a else None; head(c, x, y, r, mood='happy' if h > .5 else 'cold', halo=False, tilt=.04 * math.sin(t * 3)); [heat(c, x + dx, y + r * 1.72 - 8 * abs(dx) / 60, t + i * .4, .85 * h, .8) for i, dx in enumerate((-150, 150))]; tick_(c, x + 108, y + r * 2.72, 50, t - a - .24)
        if t > b - .12:
            for k in (-1, 1): hx, hy = x + k * lerp(560, 392, q), lerp(1400, 985, q); arm(c, (x + k * 330, 1440), (hx, hy), 236, -k, .20, col=rgb('F6EFE4'), e=(x + k * 456, 1235)); cross_(c, hx, hy - 24, 52, t - b - .02, .95)
    floorshade(c, .5); vignette(c, .46)
# ---------------- morning ----------------
def dawn(c, t, sunk, z=1.0, night=0.0):
    blit(c, lake('dawn'), -210, 0); sun_(c, 806, 600, 84, t, sunk); rays(c, 806, 600, t, .11 * sunk); lake_sign(c, 196, 830, 300, t); cabin_out(c, 948, 812, 176, t, lit=.35, dark=.04); dim(c, .62 * night, (.04, .07, .22))
def wrapped(c, x, y, r, t, mug=True, **face):
    quilt(c, x, y, r, t, 0, floor=H + 100); head(c, x, y, r, **face)
    if mug: mx, my = x + r * .66, y + r * 1.50; [puff(c, mx + 14 * math.sin(v * 7 + i), my - r * .5 - 190 * v, 12 + 34 * v, (1, 1, 1), .5 * (1 - v)) for i in range(4) for v in ((t * .5 + i / 4) % 1,)]; rr(c, mx - r * .34, my - r * .42, r * .68, r * .78, r * .10); fill_stroke(c, PAPER, r * .10); c.new_path(); c.arc(mx + r * .38, my - r * .04, r * .20, -1.5, 1.5); c.set_source_rgb(*INK); c.set_line_width(r * .22); c.stroke_preserve(); c.set_source_rgb(*PAPER); c.set_line_width(r * .08); c.stroke(); [(c.arc(mx + k * r * .32, my + r * .06, r * .24, 0, 2 * math.pi), fill_stroke(c, EMBER, r * .10)) for k in (-1, 1)]
def s_wait(c, t, u, d):
    """He looks to where the sun always comes up."""
    g = ease(ramp(t, sun.at(1) - .15, sun.at(4) + .3)); ok = t > sun.at(5) - .05
    with Cam(c, 1.30, 250, 900, lerp(80, 40, u / d)):
        dawn(c, t, .0, night=1 - g); glow(c, 980, 720, 900, rgb('FFE0A0'), .75 * g); x, y, r = 330, 900, 142; soft(c, x + 90, y, 260, 300, SUN_L, .5 * g); wrapped(c, x, y, r, t, mood='calm' if not ok else 'happy', look=(-1.9, -.35), halo=False, tilt=-.05, blink=1 if .8 < u < .95 else 0)
    floorshade(c, .42, col=(.10, .04, .12)); vignette(c, .42)
def s_wrong(c, t, u, d):
    """Behind him."""
    a = sun.at(11) - .10; k = ease(ramp(t, a - .25, a + .15)); pan = ease(ramp(u, .15, 1.1))
    with Cam(c, lerp(1.24, 1.02, pan), lerp(330, 540, pan), 880, lerp(60, 0, pan)):
        dawn(c, t, 1.0); x, y, r = 330, 935, 150; [line(c, [(x - r * (1.22 + .16 * i), y - r * (1.0 - .5 * i)), (x - r * (1.50 + .22 * i), y - r * (1.16 - .6 * i))], 13, PAPER, math.sin(math.pi * clamp((t - a) / .7))) for i in (0, 1, 2)]
        wrapped(c, x, y, r, t, mood='happy' if t < a - .1 else 'shock', look=(lerp(-1.3, 1.5, k), lerp(-.1, -.7, k)), halo=False, tilt=.05 * k)
    floorshade(c, .42, col=(.10, .04, .12)); vignette(c, .36)
def s_sign(c, t, u, d):
    """He turns his head to read it."""
    a = sign.at(6) - .05; k = ease(ramp(t, a - .5, a + .15))
    with Cam(c, 1.0 + .16 * ease(u / d), 600, 700, shake(t, a, 9)):
        blit(c, lake('dawn'), -210, 0); sun_(c, 806, 600, 84, t, 1); rays(c, 806, 600, t, .08); wash(c, (.35, .12, .30), .16); lake_sign(c, 620, 1290, 660, t); wrapped(c, 190, 1010, 128, t, mug=False, mood='calm' if t < a else 'shock', look=(1.1, -1.0), tilt=.52 * k, halo=False)
        if t > a: z = out_back((t - a) / .24, 2); text(c, '?', 190, 800, 200 * max(.02, z), SUN, stroke=20) if False else None
    floorshade(c, .42, col=(.10, .04, .12)); vignette(c, .40)
def s_memory(c, t, u, d):
    """The bubbles again."""
    a = sign.at(13) - .04; z = out_back(ramp(u, .02, .34), 1.2); blit(c, lake('dawn'), -210, 0); dim(c, .55, (.10, .05, .18)); x0, y0, w, h = 84, 316, 912, 866
    with Cam(c, max(.02, z), CX, 760):
        def frame(): rr(c, x0, y0, w, h, 130)
        frame(); c.save(); c.clip(); tt_ = under.at(5) + u; zz = .96 + .05 * ease(u / d); sg = SUNNY[0]; SUNNY[0] = 0.0
        with Cam(c, zz, 540, 1000, 0, -196):
            deep(c, tt_, LX, LY, 1.0); fish(c, lerp(960, 830, u / d), 880, 168, tt_, face=-1, flip=-1); bubbles(c, 486, 1000, tt_, 34, way=1, tall=520, size=34, spread=50, speed=.34, drift=130, fan=.12); floater(c, 452, 950, 74, tt_ * .35, mood='calm', look=(.8, -1.2), hands=((-1.9, .75), (1.95, .55)), kick=.7, cold=.6, puff_=.7)
        SUNNY[0] = sg
        if t > a:
            for i, xx in enumerate((222, 760)): q = ramp(t, a + .07 * i, a + .28 + .07 * i); dy = 18 * math.sin(t * 9 - i); arrow(c, [(xx, (760, 790)[i] + dy + (250, 230)[i] * j / 10) for j in range(11)], 38, SUN, q) if q > .05 else None
        c.restore(); frame(); c.set_source_rgb(*INK); c.set_line_width(44); c.stroke(); frame(); c.set_source_rgb(*PAPER); c.set_line_width(20); c.stroke()
    c.save(); c.translate(W, 0); c.scale(-1, 1); head(c, 540, 1716, 176, mood='shock' if t > a else 'calm', look=(0, -1.5), halo=False); c.restore(); vignette(c, .40)
def turned(t): return math.pi * (1 - ease(ramp(t, end.at(1) - .05, end.at(9) + .05)))
def s_end(c, t, u, d):
    """Which side?"""
    ang = turned(t); bk = max(0, t - (TOTAL - .34)); sees = ease(ramp(t, end.at(9) + .62, end.at(9) + .80))
    with Cam(c, 1.0 + .012 * u / d, CX, 960, shake(t, TOTAL - .34, 14)):
        two_worlds(c, t, ang, lambda c: hero(c, 214, 6, 480, pack=False, mood='calm' if ang > 2.9 else 'shock', look=(1.0 * (1 - sees), 1.4 * (1 - sees)), feet=((-.07, 0), (.08, 0)), hands=((-.17, .16), (.17, .13)), blink=1 if .25 < u < .34 or end.at(9) + .52 < t < end.at(9) + .64 else 0))
        if bk > 0: cracks(c, 540, 960, 620, bk / .28, 2, 11, .33, 13)
    vignette(c, .26)

SHOTS = [(0, s_crack), (hook.at(3) - .06, s_plunge), (hook.at(9) - .10, s_notyet), (gasp.t0 - .06, s_gasp), (gasp.at(7) - .06, s_minute), (title.t0 - .06, s_title), (ten.t0 - .06, s_ten), (ten.at(6) - .06, s_limbs), (coat_.t0 - .30, s_zip), (coat_.at(7) - .08, s_xray),
         (turn.t0 - .08, s_turn), (turn.at(2) - .06, s_thick), (kick.t0 - .08, s_kick), (kick.at(6) - .04, s_edge), (under.t0 - .08, s_sink), (under.at(3) - .14, s_quiet), (under.at(12) - .06, s_swim),
         (FLIP, s_belly), (out.at(6) - .06, s_stand), (out.at(11) - .10, s_roll), (warm.t0 - .08, s_hut), (warm.at(9) - .06, s_chest), (sun.t0 - .08, s_wait), (sun.at(8) - .08, s_wrong), (sign.t0 - .06, s_sign), (sign.at(7) - .08, s_memory), (end.t0 - .06, s_end)]
STARTS = [a for a, _ in SHOTS] + [TOTAL]

def draw(c, t):
    c.set_source_rgb(*rgb('030F17')); c.paint(); SUNNY[0] = ease(ramp(t, sun.at(1), sun.at(4) + .2))
    i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; mir = t >= FLIP - 1e-6; own = f in (s_memory, s_end)
    def hud(c):
        night_clock(c, minute(t), M0, M1, 1.0, math.exp(-((t - sun.t0 - .2) * 2.2) ** 2) * 1.4 + (math.exp(-((t - sun.at(14)) * 2.2) ** 2) * 1.6 if t > sun.t1 - 2 else 0))
        if ten.at(6) - .06 <= t < out.at(6) - .06: chip(c, left(t), t, done=t > out.at(5))
    c.save()
    if mir and not own: c.translate(W, 0); c.scale(-1, 1)
    f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i]); c.restore()
    if f is not s_title:
        c.save(); sx = 1.0 if not mir else (-1.0 if f is not s_end else math.cos(turned(t)))
        if abs(sx) > .03: c.translate(CX, 0); c.scale(sx, 1); c.translate(-CX, 0); hud(c)
        c.restore()
    draw_caption(c, CH, t, CAP_Y if f is not s_end else 1128, hide=('title',))
    if sun.t0 - .08 <= t < sun.t0 + .06: wash(c, (1, .97, .86), .55 * (1 - (t - sun.t0 + .08) / .14))

if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2))
    m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet':
        P = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P * 10:P * 10 + 10], f'out/ep07_s{P}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
