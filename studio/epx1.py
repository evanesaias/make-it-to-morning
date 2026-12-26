"""Extra 1: the ice fishing hut. A shadow goes round and round on the canvas, and the lantern that makes it hangs inside. Everything is in the first picture.
python3 epx1.py sheet 0.. | at out.jpg 1.2 3 | render out.mp4 a b | shots"""
import sys
from assets_ice import *

PLAN = [('hook', 0, .20), ('setup', .06, .20), ('title', .08, .34), ('q1', .10, .98), ('a1', .06, .28), ('mid', .12, .62), ('q2', .12, .98), ('a2', .06, .34), ('boom', .14, .46), ('dawn', .16, .24), ('ask', .10, .34), ('end', .12, 1.30)]
L, TOTAL = timeline('epx1', PLAN); TOTAL = round(TOTAL * 30) / 30
CH = caption_chunks(L)
hook, setup, title, q1, a1, mid, q2, a2, boom_, dawn, ask, end = [L[k] for k, _, _ in PLAN]
for ch in CH:
    if ch['key'] == 'hook' and ch['t0'] > hook.at(8) - .10: ch['col'] = EMBER
M0, M1 = 1332, 1910      # 10:12 PM to 7:50 AM, sunrise in Minnesota at the end of December
minute = clock([(0, 1332), (title.t0, 1334), (q1.t0, 1338), (a1.t1, 1350), (mid.t0 - .30, 1352), (mid.t0 + .06, 1440), (mid.t1 + .5, 1446), (q2.t0 - .32, 1448), (q2.t0 + .06, 1530), (a2.t1, 1536), (boom_.t0 - .32, 1540), (boom_.t0 + .06, 1620), (boom_.t1, 1628), (dawn.t0 - .36, 1640), (dawn.t0 + .04, 1910), (TOTAL, 1912)])
CAN_L, CAN, CAN_D, SHD = rgb('FFC56B'), rgb('E8553A'), rgb('5B1A33'), (.13, .035, .09)
def shake(t, t0, a=16, d=7, f=52): return a * math.exp(-(t - t0) * d) * math.cos((t - t0) * f) if t >= t0 else 0.0
def dim(c, a, col=(.02, .02, .07)): wash(c, col, a)
def flick(t): return 1 - .05 * (.5 + .5 * noise(t * 2.2)) - .10 * max(0, math.sin(t * 1.3) - .93) * 10
# ---------------- the hut from the inside ----------------
def wall(c, t, k=1.0, lx=760, ly=470, sway=1.0):
    """Canvas with the lantern light on it. k: how bright."""
    g = cairo.RadialGradient(lx, ly + 60, 60, lx - 60, ly + 260, 1180); q = lambda a, b: mix(rgb('0B0818'), a, clamp(k * b))
    g.add_color_stop_rgb(0, *q(rgb('FFE7AE'), 1)); g.add_color_stop_rgb(.20, *q(CAN_L, 1)); g.add_color_stop_rgb(.55, *q(CAN, 1)); g.add_color_stop_rgb(1, *q(CAN_D, .9)); c.set_source(g); c.paint()
def poles(c, t, k=1.0):
    """The cross of poles that holds the canvas, and the seams. They lie in front of the shadow, because they are on the inside too."""
    b = 6 * math.sin(t * 1.7) + 4 * math.sin(t * 2.9)
    for x in (120, 960): c.new_path(); c.move_to(x, -40); c.curve_to(x + b, 400, x - b, 800, x + (-46 if x < 500 else 46), 1290); c.set_source_rgba(*INK, .30); c.set_line_width(8); c.stroke()
    for (x0, y0), (x1, y1) in (((-60, -60), (540, 640)), ((1140, -60), (540, 640)), ((540, 640), (-60, 1300)), ((540, 640), (1140, 1300))): line(c, [(x0, y0), (x1 + b * .5, y1)], 26, INK); line(c, [(x0, y0), (x1 + b * .5, y1)], 11, mix(rgb('4A3558'), rgb('FFD9A0'), .55 * k))
    c.arc(540 + b * .5, 640, 46, 0, 2 * math.pi); fill_stroke(c, mix(rgb('4A3558'), rgb('FFD9A0'), .35 * k), 14); c.arc(540 + b * .5, 640, 15, 0, 2 * math.pi); fillc(c, INK)
def floor_(c, t, y=1262, k=1.0, hole=True, hx=250):
    """The ice he sits on, with his fishing hole."""
    lgrad(c, 0, y, 0, H, ((0, mix(rgb('0A1C2E'), rgb('7FB4C6'), k * .75)), (.35, mix(rgb('081624'), rgb('2F6E86'), k * .8)), (1, '06131F'))); c.rectangle(-300, y, W + 600, H); c.fill(); line(c, [(-300, y), (W + 300, y)], 15, INK); soft(c, 700, y + 150, 420, 90, SUN_L, .30 * k)
    if hole: oval(c, hx, y + 190, 150, 50); fill_stroke(c, rgb('031019'), 16); oval(c, hx, y + 190, 150, 50); c.set_source_rgb(*mix(ICE_L, INK, .1)); c.set_line_width(7); c.stroke(); ripples(c, hx, y + 194, t, 92, 2, .33, .5, 2.0)
def lamp(c, x, y, s, t, lit=1.0):
    """The lantern on its hook."""
    a = .035 * math.sin(t * 1.5); c.save(); c.translate(x, y - s * 1.5); c.rotate(a); line(c, [(0, -900), (0, s * .72)], 11, INK); glow(c, 0, s * 1.5, s * 2.9, rgb('FFE9A8'), .85 * lit); lantern(c, 0, s * 1.5, s, lit); c.restore()
# ---------------- the shadow ----------------
def shade_(c, x, y, h, t, walk=0.0, face=0.0, arms=(.0, .0), stoop=.06, a=.93, reach=None, blur=1.0, elbow=-1):
    """Somebody very tall and thin. x, y: the ground under him; h: height. walk: phase of his legs; arms: how far each arm is lifted (0..1). reach: a point one hand goes to."""
    def body(c):
        w = h * .046; hip, sh, hd = (x, y - h * .47), (x + stoop * h * .6 * (1 if face >= 0 else -1), y - h * .79), (x + stoop * h * 1.15 * (1 if face >= 0 else -1), y - h * .925); s = math.sin(walk)
        for k in (-1, 1): f = (x + k * s * h * .15, y - max(0, k * math.cos(walk)) * h * .02); kn = ((hip[0] + f[0]) / 2 + (.03 * h if face >= 0 else -.03 * h), (hip[1] + f[1]) / 2 - h * .01); c.move_to(*hip); c.line_to(*kn); c.line_to(*f); c.line_to(f[0] + (.05 * h if face >= 0 else -.05 * h), f[1]); c.set_line_width(w * 1.05); c.stroke()
        c.move_to(*hip); c.line_to(*sh); c.set_line_width(h * .105); c.stroke()
        for k, up in ((-1, arms[0]), (1, arms[1])):
            S = (sh[0] + k * h * .055, sh[1] + h * .01); an = math.radians(8 + 150 * up) * k + (.22 * s * k * (1 - up)); e = (S[0] + math.sin(an) * h * .22, S[1] + math.cos(an) * h * .22); b = an * (1.0 if up > .02 else .6); hn = (e[0] + math.sin(b) * h * .25, e[1] + math.cos(b) * h * .25)
            if reach and k == 1: hn = reach; e = joint(*S, *hn, h * .25, h * .27, elbow)
            c.move_to(*S); c.line_to(*e); c.line_to(*hn); c.set_line_width(w * .62); c.stroke(); d = math.atan2(hn[1] - e[1], hn[0] - e[0])
            for i in range(4): q = d + (i - 1.5) * .24; c.move_to(*hn); c.line_to(hn[0] + math.cos(q) * h * .085, hn[1] + math.sin(q) * h * .085); c.set_line_width(w * .26); c.stroke()
        c.move_to(*sh); c.line_to(*hd); c.set_line_width(w * .7); c.stroke(); c.save(); c.translate(*hd); c.rotate(.10 * (1 if face >= 0 else -1)); c.scale(.72, 1); c.arc(0, 0, h * .062, 0, 2 * math.pi); c.restore(); c.fill()
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for dx, dy, q in ((14, 0, .16), (-14, 0, .16), (0, 12, .16), (0, 0, a)):
        if q < .5 and blur < .1: continue
        c.save(); c.translate(dx * blur, dy * blur); c.push_group(); c.set_source_rgb(*SHD); body(c); c.pop_group_to_source(); c.paint_with_alpha(q); c.restore()
def inside(c, t, k=None, fig=None, him=True, look=0.0, ly=470, lx=760, hole=True, z=1.0, lampk=1.0):
    """The room: canvas, the shadow on it, poles, floor, lantern."""
    k = flick(t) if k is None else k; wall(c, t, k, lx, ly); (fig(c) if fig else None); poles(c, t, k); floor_(c, t, k=k, hole=hole); lamp(c, lx, ly, 190, t, lampk)
def back_head(c, t, x=470, y=1700, r=205, tilt=0.0): head(c, x, y, r, face=False, halo=False, tilt=tilt)
# ---------------- outside ----------------
def hut_out(c, x, y, s, t, lit=1.0, dawn=0.0, fig=False):
    """The shelter from outside, glowing. x, y: the ice under its middle; s: width."""
    if lit > .02: glow(c, x, y - s * .4, s * 1.5, rgb('FF9A4A'), .50 * lit)
    P = [(x - s * .50, y), (x - s * .57, y - s * .46), (x - s * .36, y - s * .90), (x + s * .36, y - s * .90), (x + s * .57, y - s * .46), (x + s * .50, y)]; poly(c, P); c.set_line_join(cairo.LINE_JOIN_ROUND); g = cairo.RadialGradient(x + s * .1, y - s * .5, s * .05, x, y - s * .45, s * .72); q = lambda a: mix(mix(rgb('2A1230'), rgb('B5434A'), dawn), a, lit)
    g.add_color_stop_rgb(0, *q(rgb('FFE2A0'))); g.add_color_stop_rgb(.45, *q(CAN)); g.add_color_stop_rgb(1, *q(CAN_D)); fill_stroke(c, CAN, s * .045); poly(c, P); c.set_source(g); c.fill()
    for a, b in (((-.50, 0), (.36, -.90)), ((.50, 0), (-.36, -.90))): line(c, [(x + a[0] * s, y + a[1] * s), (x + b[0] * s, y + b[1] * s)], s * .022, INK, .6)
    rr(c, x - s * .13, y - s * .62, s * .26, s * .62, s * .05); c.set_source_rgba(*INK, .75); c.set_line_width(s * .022); c.stroke(); soft(c, x, y - s * .91, s * .34, s * .05, ICE_L, .9)
def night_lake(c, t, a=1.0): blit(c, lake('night'), -210, 0); dim(c, .22)
def blow(c, t, a=1.0, wind=1.5): snow(c, t, wind=wind, fall=.7, a=a, scale=1.25)
# ---------------- the shots ----------------
def s_pass(c, t, u, d):
    """The first picture has the whole answer in it."""
    k = u / d; x = lerp(300, 800, k)
    with Cam(c, 1.0 + .05 * k, 540, 800, 3 * noise(t * 2)): inside(c, t, fig=lambda c: shade_(c, x, 1268, 1010, t, walk=t * 5.2, face=1))
    back_head(c, t, 430, 1720 - 10 * k, 215, .05 * (k - .5)); vignette(c, .5)
def s_lamp(c, t, u, d):
    """His mitten goes for the switch. Better not."""
    no = hook.at(9) - .04; k = ease(ramp(u, .0, .34)); q = ease(ramp(t, no + .10, no + .55)); wall(c, t, flick(t), 640, 640); poles(c, t)
    with Cam(c, punch(u, .05) + .05 * u / d, 600, 760, shake(t, no, 12)):
        lamp(c, 660, 640, 430, t); bust(c, 300, 1130, 205, t, hands=((-1.0, 3.2), (lerp(1.9, 1.35, k) - .5 * q * 0, lerp(.9, -.95, k) + .9 * q)), bends=(1, 1), pack=False, mood='scared' if t > no else 'calm', look=(1.0, -1.0), shiver=.5 * q)
        cross_(c, 690, 700, 170, t - no) if t > no else None
    wash(c, (1, .2, .2), .24 * (1 - (t - no) / .18)) if 0 < t - no < .18 else None; vignette(c, .5)
def s_far(c, t, u, d):
    with Cam(c, 1.30 - .22 * ease(u / d), 560, 1060): night_lake(c, t); hut_out(c, 560, 1150, 230, t); soft(c, 560, 1190, 330, 40, rgb('FF9A4A'), .5)
    blow(c, t, .8); vignette(c, .6)
def s_signal(c, t, u, d):
    """No bars."""
    wall(c, t, .55); poles(c, t, .5); floor_(c, t, k=.5, hole=False); dim(c, .30)
    def scr(c):
        text(c, '10:12', 0, -300, 150, INK); [(rr(c, -190 + 104 * i, 110 - 70 * (i + 1), 76, 70 * (i + 1), 16), fillc(c, rgb('C9CEE6'))) for i in range(4)]; q = max(.02, out_back((t - setup.at(6) + .05) / .2, 2))
        if t > setup.at(6) - .05: [line(c, [(-170 * q, 0 - 150 * q * m), (170 * q, 0 + 150 * q * m)], w, col) for w, col in ((74, INK), (44, rgb('F0283C'))) for m in (1, -1)]
        text(c, 'NO SIGNAL', 0, 290, 96, rgb('F0283C'))
    phone(c, 540, 780 + 8 * math.sin(t * 3), 1.0 * punch(u, .06), -.04, scr); two_hands(c, 1370); vignette(c, .45)
def s_mile(c, t, u, d):
    """From above: a dot of light, a lot of ice, and the shore a mile away."""
    k = ease(ramp(t, setup.at(8) - .02, setup.at(10) + .3)); lgrad(c, 0, 0, 0, H, ((0, '16304A'), (.5, '1F4A66'), (1, '0B2234'))); c.paint(); R = random.Random(4); [soft(c, R.uniform(0, W), R.uniform(0, H), R.uniform(120, 380), R.uniform(24, 80), ICE_L, R.uniform(.05, .16), .2) for _ in range(26)]; [cracks(c, x, y, 420, 1, 60 + i, 7, .9, 4, (1, 1, 1), .22, ink=False) for i, (x, y) in enumerate(((260, 900), (820, 1300), (700, 560)))]
    c.new_path(); c.move_to(-20, -20); c.line_to(W + 20, -20); c.line_to(W + 20, 430); [c.line_to(x, 440 + 34 * math.sin(x / 90) + 16 * math.sin(x / 37)) for x in range(W + 20, -21, -24)]; c.close_path(); fill_stroke(c, rgb('DCEBF5'), 14); [pine(c, 30 + 74 * i + 20 * (i % 3), 372 - 40 * (i % 2), 150, rgb('12333F'), i) for i in range(15)]
    y0, y1 = 1230, 500; line(c, [(540, y0 - 90), (540, lerp(y0 - 90, y1, k))], 26, INK); c.set_dash([34, 26]); line(c, [(540, y0 - 90), (540, lerp(y0 - 90, y1, k))], 12, SUN); c.set_dash([]); glow(c, 540, y0, 330, rgb('FF9A4A'), .8); poly(c, [(540 + 74 * math.cos(math.pi / 4 + i * math.pi / 2), y0 + 74 * math.sin(math.pi / 4 + i * math.pi / 2)) for i in range(4)]); fill_stroke(c, CAN_L, 14); line(c, [(490, y0 - 50), (590, y0 + 50)], 8, INK); line(c, [(590, y0 - 50), (490, y0 + 50)], 8, INK)
    z = out_back((t - setup.at(9) + .05) / .26, 1.8)
    if z > .02:
        with Cam(c, max(.02, z), 770, 830, rot=.05): rr(c, 610, 740, 330, 170, 40); fill_stroke(c, PAPER, 16); text(c, '1 MILE', 775, 858, 100, INK)
    blow(c, t, .55); vignette(c, .55)
def s_title(c, t, u, d):
    with Cam(c, 1.0 + .05 * u / d, 540, 1200): night_lake(c, t); hut_out(c, 540, 1560, 620, t); c.save(); poly(c, [(540 - 280, 1540), (540 - 320, 1290), (540 - 200, 1020), (740, 1020), (860, 1290), (820, 1540)]); c.clip(); shade_(c, lerp(380, 700, u / d), 1552, 500, t, walk=t * 5.2, a=.75); c.restore()
    blow(c, t, .7)
    with Cam(c, .97, CX, 700): title_words(c, u, 700)
    vignette(c, .55)
def s_flap(c, t, u, d):
    """He opens the door. There is nothing out there, not even a shore."""
    k = ease(ramp(u, .05, .55)); wall(c, t, .9, 860, 470); poles(c, t, .9); floor_(c, t, k=.8, hole=False); w = 60 + 250 * k; P = [(540 - w, 1290), (540 - w * .96, 520), (540 - w * .5, 400), (540 + w * .5, 400), (540 + w * .96, 520), (540 + w, 1290)]; c.save(); poly(c, P); c.clip(); vgrad(c, [(0, '1B3350'), (.6, '5E86A6'), (1, 'A9C8DA')], 380, 1300); snow(c, t * 1.7, wind=1.8, fall=.5, a=1, scale=1.5); snow(c, t * 1.3 + 3, wind=2.2, fall=.4, a=.9, scale=2.2); c.restore(); poly(c, P); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*INK); c.set_line_width(30); c.stroke(); poly(c, P); c.set_source_rgb(*CAN_L); c.set_line_width(11); c.stroke()
    see = t > q1.at(4) - .1; z = out_back((t - q1.at(5) + .05) / .24, 1.8)
    if see and z > .02:
        with Cam(c, max(.02, z), 540, 660): text(c, 'SHORE?', 540, 700, 150, PAPER, stroke=20)
    head(c, 540, 1690, 230, face=False, halo=False, tilt=.05 * math.sin(t * 3)); vignette(c, .5)
def ic_walk(c, x, y, s): hero(c, x - 6, y + 120 * s, 250 * s, feet=((-.12, 0), (.12, -.02)), hands=((-.16, .10), (.17, .08)), lean=.14, mood='scared', pack=False, sun=0)
def ic_stay(c, x, y, s): hut_out(c, x, y + 100 * s, 230 * s, 0, 1)
def ic_sock(c, x, y, s, wet=True, t=0):
    c.save(); c.translate(x, y); c.scale(s, s); c.new_path(); c.move_to(-48, -110); c.line_to(48, -110); c.line_to(48, 20); c.curve_to(60, 60, 120, 60, 124, 96); c.curve_to(120, 128, 20, 128, -20, 116); c.curve_to(-56, 100, -48, 40, -48, -110); c.close_path(); fill_stroke(c, rgb('7C93C9') if wet else rgb('F2705A'), 16); rr(c, -62, -130, 124, 44, 18); fill_stroke(c, PAPER, 14)
    if wet:
        for i, (a, b) in enumerate(((-20, 140), (50, 150), (100, 138))): v = (t * 1.4 + i / 3) % 1; oval(c, a, b + 60 * v, 9, 13); fill_stroke(c, rgb('8FD8F5'), 6)
    c.restore()
def ic_keep(c, x, y, s): ic_sock(c, x - 74, y, .72 * s); ic_sock(c, x + 50, y + 14, .72 * s)
def ic_off(c, x, y, s): [line(c, [(x - 110 + 66 * i, y + 96), (x - 110 + 66 * i, y + 30)], 1, INK, 0) for i in (0,)]; ic_sock(c, x + 40, y - 40, .62 * s); ic_bare(c, x - 60, y + 60, .8 * s)
def ic_bare(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); rr(c, -80, -44, 190, 84, 40); fill_stroke(c, MOONC, 15); [(oval(c, 118 + 2 * i, -34 + 22 * i, 17 - 2 * i, 15 - 2 * i), fill_stroke(c, MOONC, 9)) for i in range(4)]; c.restore()
MOONC = rgb('E6E8FF')
def s_choice1(c, t, u, d):
    with Cam(c, 1.0 + .04 * u / d, 540, 800): inside(c, t, fig=lambda c: None)
    a = q1.at(9) - .06; choice(c, t - a, .34, a1.t0 - .02 - a, 1, ((('WALK', 'FOR IT'), ic_walk), (('STAY', 'PUT'), ic_stay)), (q1.t1 - a - .30, a1.t0 - .04 - a)); vignette(c, .35)
def s_lost(c, t, u, d):
    """From above. He is sure that he is walking straight."""
    k = clamp(u / d * 1.05); lgrad(c, 0, 0, 0, H, ((0, '6F97B2'), (1, 'B9D3E2'))); c.paint(); R = random.Random(9); [soft(c, R.uniform(0, W), R.uniform(0, H), R.uniform(160, 420), R.uniform(40, 120), (1, 1, 1), .30, .3) for _ in range(16)]; P = [(300 + 520 * v + 210 * math.sin(v * 9.5), 1230 - 640 * v + 220 * math.cos(v * 9.5) * v) for v in [i / 60 for i in range(61)]]; n = max(2, int(60 * k)); c.set_dash([30, 26]); line(c, P[:n], 24, INK, .9); line(c, P[:n], 12, EMBER); c.set_dash([]); x, y = P[n - 1]
    glow(c, 215, 1290, 190, rgb('FF9A4A'), .8); poly(c, [(215 + 62 * math.cos(math.pi / 4 + i * math.pi / 2), 1290 + 62 * math.sin(math.pi / 4 + i * math.pi / 2)) for i in range(4)]); fill_stroke(c, CAN_L, 13); topdown(c, x, y, 150, math.atan2(P[n - 1][1] - P[n - 2][1], P[n - 1][0] - P[n - 2][0]) + math.pi / 2, t, .55, 0); snow(c, t * 1.6, wind=1.9, fall=.4, a=1, scale=1.6); snow(c, t * 1.2 + 5, wind=2.3, fall=.4, a=.9, scale=2.4); z = out_back((t - a1.at(7) + .05) / .24, 1.8)
    if z > .02:
        with Cam(c, max(.02, z), 760, 520, rot=.06): text(c, 'LOST', 760, 560, 180, PAPER, stroke=22)
    vignette(c, .45)
def s_shelter(c, t, u, d):
    with Cam(c, 1.0 + .08 * ease(u / d), 540, 1000): night_lake(c, t); hut_out(c, 540, 1270, 700, t); soft(c, 540, 1310, 640, 60, rgb('FF9A4A'), .6)
    blow(c, t, 1.0, 1.9); vignette(c, .55)
def circling(t, t0, per=2.3):
    """Where the shadow is while it walks round the hut: x, size, which way it faces."""
    v = ((t - t0) / per) % 1; return (lerp(-160, 1240, v * 2), 1010, 1) if v < .5 else (lerp(1240, -160, (v - .5) * 2), 760, -1)
def s_mid(c, t, u, d):
    x = lerp(1180, 700, ease(ramp(t, mid.at(1), mid.at(4) + .2)))
    with Cam(c, 1.0 + .04 * u / d, 540, 800): inside(c, t, fig=lambda c: shade_(c, x, 1268, 1010, t, walk=t * 5.2, face=-1))
    bust(c, 330, 1545, 170, t, hands=((-.6, 2.1), (.6, 2.1)), pack=False, mood='scared', look=(1.2, -.8), shiver=.6, halo=False, blink=1 if .3 < u < .42 else 0); vignette(c, .5)
def s_round(c, t, u, d):
    x, h, f = circling(t, mid.at(5) - .55); gx = clamp((x - 540) / 540, -1, 1)
    with Cam(c, 1.02, 540, 800, 3 * noise(t * 3)):
        inside(c, t, fig=lambda c: shade_(c, x, 1268, h, t, walk=t * 5.2, face=f)); q = out_back((t - mid.at(6) + .05) / .24, 1.6)
        if q > .02 and t < mid.at(8): [line(c, [(170, 690 - 310 * q), (170, 690 + 540 * q)], w, col) for w, col in ((26, INK), (12, SUN))]; [line(c, [(170 - 30, 690 + s * (310 if s < 0 else 540) * q - s * 34), (170, 690 + s * (310 if s < 0 else 540) * q), (170 + 30, 690 + s * (310 if s < 0 else 540) * q - s * 34)], w, col) for s in (-1, 1) for w, col in ((26, INK), (12, SUN))]
    bust(c, 540, 1535, 160, t, hands=((-.7, 2.0), (.7, 2.0)), pack=False, mood='scared', look=(1.5 * gx, -.6), shiver=.6, tilt=.10 * gx); vignette(c, .5)
def s_hello(c, t, u, d):
    k = ramp(u, .0, .2); wall(c, t, flick(t), 860, 380); poles(c, t)
    with Cam(c, 1.0 + .10 * ease(u / d), 540, 900):
        lamp(c, 880, 420, 190, t); bust(c, 500, 960, 260, t, hands=((-.98, .72), (.98, .72)), bends=(-1, 1), pack=False, mood='shock', talk=.6 + .4 * abs(math.sin(t * 16)), look=(-.4, -.4)); q = out_back((t - mid.at(14) + .06) / .22, 1.8)
        if q > .02:
            with Cam(c, max(.02, q), 540, 480, 5 * noise(t * 14), rot=-.05): text(c, 'HELLO?', 540, 560, 230, PAPER, stroke=26)
    vignette(c, .5)
def s_stops(c, t, u, d):
    """It has heard him."""
    k = ease(u / d); st = mid.at(16) - .02; w = min(t, st) * 5.2
    with Cam(c, 1.06 + .16 * k, 560, 720): inside(c, t, fig=lambda c: shade_(c, 560 - 60 * (1 - ramp(t, mid.at(15) - .4, st)), 1268, 1040, t, walk=w if t < st else 0, face=0 if t > st else 1, stoop=.06 * (1 - ramp(t, st, st + .4)), arms=(.0, .0)))
    head(c, 540, 1660, 190, face=False, halo=False, tilt=0); vignette(c, .6)
def s_socks(c, t, u, d):
    """Two wet feet."""
    wall(c, t, .8, 860, 300); poles(c, t, .8); floor_(c, t, 1120, .8, hole=False); lamp(c, 900, 420, 150, t); sq = max(0, math.sin(t * 9))
    with Cam(c, punch(u, .05) + .04 * u / d, 540, 900):
        for k in (-1, 1):
            x = 540 + k * 170; c.save(); c.translate(x, 1240); c.scale(k, 1); w = 8 * math.sin(t * 6 + k); line(c, [(-10, -760), (-6, -300)], 190, INK); line(c, [(-10, -760), (-6, -300)], 150, rgb('3A3F70')); c.new_path(); c.move_to(-92, -330); c.line_to(82, -330); c.curve_to(84, -170, 100, -130, 190, -96); c.curve_to(262, -66, 262, 16, 200, 24); c.line_to(-40, 24); c.curve_to(-110, 20, -100, -80, -92, -330); c.close_path(); fill_stroke(c, rgb('7C93C9'), 24); rr(c, -112, -372, 214, 74, 30); fill_stroke(c, PAPER, 20); [(oval(c, a, b, 22, 14, .3), fillc(c, rgb('4C63A0'), .8)) for a, b in ((-30, -190), (40, -110), (150, -40), (20, -10))]; c.restore()
            for i in range(4): v = (t * 1.5 + i / 4 + (.1 if k > 0 else 0)) % 1; oval(c, x + k * (-60 + 74 * i), 1262 + 90 * v * v, 11, 17); fill_stroke(c, rgb('8FD8F5'), 8)
        oval(c, 540, 1350, 430, 46); fillc(c, rgb('8FD8F5'), .45); z = out_back((t - q2.at(4) + .06) / .22, 1.8)
        if z > .02:
            with Cam(c, max(.02, z), 540, 520, rot=-.05): text(c, 'SQUISH', 540, 560, 170, PAPER, stroke=22)
    vignette(c, .45)
def s_choice2(c, t, u, d):
    x, h, f = circling(t, q2.at(5), 3.4)
    with Cam(c, 1.0 + .04 * u / d, 540, 800): inside(c, t, fig=lambda c: shade_(c, x, 1268, h, t, walk=t * 5.2, face=f))
    a = q2.at(5) - .06; choice(c, t - a, .34, a2.t0 - .02 - a, 1, ((('KEEP', 'THEM ON'), ic_keep), (('TAKE', 'THEM OFF'), ic_off)), (q2.t1 - a - .30, a2.t0 - .04 - a)); vignette(c, .35)
def s_heat(c, t, u, d):
    """The heat goes out through the wet cloth."""
    vgrad(c, [(0, '0E2B4A'), (.6, '1F5A7A'), (1, '0A1F33')]); k = ease(ramp(t, a2.at(3) - .1, a2.t1)); sw = ramp(t, a2.t1 - .02, a2.t1 + .22)
    with Cam(c, punch(u, .06) + .04 * u / d, 540, 800):
        glow(c, 540, 800, 620, EMBER, .5 * (1 - .8 * k) + .4 * sw); ic_sock(c, 480, 790, 3.1, sw < .5, t)
        if sw < .5:
            for i in range(7): a = -2.7 + i * .42; v = (t * 1.5 + i * .23) % 1; r0 = 330 + 260 * v; x, y = 540 + math.cos(a) * r0, 800 + math.sin(a) * r0; [line(c, [(x - 34 * math.cos(a) * 2, y - 34 * math.sin(a) * 2), (x, y)], w, col, 1 - v) or line(c, [(x + 40 * math.cos(a + 2.5), y + 40 * math.sin(a + 2.5)), (x, y), (x + 40 * math.cos(a - 2.5), y + 40 * math.sin(a - 2.5))], w, col, 1 - v) for w, col in ((34, INK), (18, EMBER))]
        else: tick_(c, 800, 520, 110, t - a2.t1)
    vignette(c, .5)
def s_boom(c, t, u, d):
    """The whole lake says one word."""
    b = boom_.words[0][2] + .10; s = shake(t, b, 34, 4.5, 60)
    with Cam(c, 1.02 + (.05 * math.exp(-(t - b) * 5) if t > b else 0), 540, 900, s, .7 * s):
        inside(c, t, k=flick(t) * (1 - .5 * math.exp(-(t - b) * 6) if t > b else 1), fig=lambda c: None); (cracks(c, 540, 1420, 760, ramp(t, b, b + .22), 5, 11, .30, 14) if t > b else None); sit(c, 540, 1810, 500, t, mood='shock' if t > b else 'tired', look=(0, 1) if t > b else (0, .4), blink=0 if t > b - .15 else 1, lift=60 * math.sin(math.pi * ramp(t, b, b + .28)))
    z = out_back((t - b) / .16, 2.2)
    if t > b:
        with Cam(c, max(.02, z), 540, 620, s * 1.4, rot=-.06): text(c, 'BOOOM', 540, 690, 270, PAPER, stroke=34)
    vignette(c, .55)
def s_ice(c, t, u, d):
    """The lake cut open: ice that grows, and shrinks."""
    q = .5 - .5 * math.cos(ramp(t, boom_.at(5) - .1, boom_.at(10) + .2) * 2 * math.pi); vgrad(c, [(0, '0A1A40'), (.45, '1B4470'), (1, '0A2236')], 0, 900); c.paint() if 0 else None
    with Cam(c, 1.0 + .03 * u / d, 540, 860):
        hut_out(c, 540, 742, 250, t); vgrad(c, [(0, '12566A'), (.4, '0A2E3C'), (1, '04141C')], 850, H + 100, W + 200, H + 200) if 0 else None; lgrad(c, 0, 850, 0, H, ((0, '1D7A8C'), (.35, '0C3F50'), (1, '04141C'))); c.rectangle(-200, 850, W + 400, 1300); c.fill(); w = lerp(330, 470, q); rr(c, 540 - w, 740, 2 * w, 190, 30); lgrad(c, 0, 740, 0, 930, ((0, 'E3FAFF'), (.5, 'A9DCEA'), (1, '5E9FBC'))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(17); c.stroke(); cracks(c, 540, 830, 300 * (.4 + q), 1, 9, 7, .5, 6, (1, 1, 1), .8, ink=False)
        out = t < boom_.at(7) - .05
        for k in (-1, 1): x0, x1 = (540 + k * 120, 540 + k * 300) if out else (540 + k * 330, 540 + k * 150); s = 1 if x1 > x0 else -1; [line(c, [(x0, 835), (x1, 835)], w_, col) or line(c, [(x1 - s * 46, 789), (x1, 835), (x1 - s * 46, 881)], w_, col) for w_, col in ((40, INK), (22, EMBER if out else TEAL))]
        fish(c, lerp(-100, 900, u / d), 1210 + 14 * math.sin(t * 3), 210, t, face=1, look=.5); text(c, 'STRETCH' if out else 'SHRINK', 540, 520, 170, PAPER, stroke=22) if t > boom_.at(5) - .08 else text(c, 'JUST ICE', 540, 520, 170, PAPER, stroke=22)
    vignette(c, .45)
def s_next(c, t, u, d):
    """Right next to him, and a hand that comes down slowly."""
    k = ease(ramp(t, boom_.at(14) - .1, boom_.t1 + .4)); gx, gy = 430, 1010
    with Cam(c, 1.0 + .14 * ease(u / d), 520, 860, 2 * noise(t * 4)):
        wall(c, t, flick(t), 900, 330); shade_(c, 800, 1470, 1290, t, face=-1, stoop=.10, reach=(lerp(700, 470, k), lerp(420, 640, k)), arms=(0, 0), elbow=1); poles(c, t); lamp(c, 940, 420, 170, t); bust(c, gx, gy, 215, t, hands=((-.6, 2.1), (.6, 2.1)), pack=False, mood='scared' if t < boom_.at(17) else 'shock', look=(lerp(-.6, 1.4, ease(ramp(t, boom_.at(17) - .1, boom_.at(17) + .15))), -.2), shiver=1.0)
    vignette(c, .6)
def dawnlake(c, t): blit(c, lake('dawn'), -210, 0); glow(c, 800, 760, 520, SUN_L, .8); c.save(); c.rectangle(-200, 0, 1600, 782); c.clip(); sun_(c, 800, 770, 62, t, .8); c.restore()
def snowmobile(c, x, y, s, t, man=True):
    c.save(); c.translate(x, y); c.scale(s, s); b = 3 * math.sin(t * 40); [line(c, [(-300, -10), (150, -10), (220, -50)], w, col) for w, col in ((44, INK), (22, rgb('3A3F70')))]; [line(c, [(120, 6), (330, 6), (380, -40)], w, col) for w, col in ((30, INK), (14, PAPER))]; c.translate(0, b)
    if man:      # the same man who drives the snow plow
        c.save(); c.rectangle(-600, -900, 1200, 800); c.clip(); trucker(c, -110, -370, 92, mood='calm', look=(.8, 0), t=t); c.restore(); arm3(c, (-40, -210), (20, -190), (112, -318), 62, rgb('35427E'), rgb('6B4A3A'))
    c.new_path(); c.move_to(-330, -60); c.line_to(-320, -150); c.line_to(-60, -160); c.line_to(40, -230); c.line_to(190, -200); c.line_to(300, -90); c.line_to(290, -40); c.line_to(-300, -34); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, TEAL, 20); line(c, [(60, -240), (110, -330)], 20, INK); oval(c, 262, -108, 32, 26); fill_stroke(c, SUN_L, 11); glow(c, 300, -108, 170, SUN_L, .6); c.restore()
def s_ride(c, t, u, d):
    k = out_cubic(ramp(u, 0, d * .8)); 
    with Cam(c, 1.0 + .04 * u / d, 540, 1000): dawnlake(c, t); hut_out(c, 800, 1230, 420, t, .30, 1); x = lerp(-420, 300, k); snowmobile(c, x, 1340, .92, t); [puff(c, x - 320 - 200 * v, 1330 - 70 * v + 14 * math.sin(i * 3), 30 + 80 * v, (1, .95, .92), .7 * (1 - v)) for i in range(7) for v in ((t * 1.8 + i / 7) % 1,)]
    vignette(c, .3)
def s_tell(c, t, u, d):
    """Round and round, he says."""
    k = ramp(t, dawn.at(9) - .1, dawn.at(12) + .3); P = [(560 + 300 * math.cos(a), 880 + 74 * math.sin(a)) for a in [math.pi * .9 - 2 * math.pi * i / 40 for i in range(41)]]
    with Cam(c, 1.0 + .04 * u / d, 540, 1000):
        dawnlake(c, t); hut_out(c, 560, 915, 330, t, .30, 1); n = max(2, int(40 * k)); c.set_dash([36, 26]); [line(c, P[:n], w, col) for w, col in ((30, INK), (15, EMBER)) if k > .03]; c.set_dash([])
        trucker(c, 860, 1120, 142, look=(-1.0, -.2), t=t, blink=1 if .8 < u < .9 else 0); a = 2.5 * t; bust(c, 225, 1120, 150, t, hands=((-.8, 2.0), (1.75 + .35 * math.cos(a), .75 + .35 * math.sin(a))), bends=(1, 1), pack=False, mood='scared', talk=.3 + .6 * abs(math.sin(t * 13)), look=(1.1, 0))
    vignette(c, .3)
def s_ask(c, t, u, d):
    q = ask.at(2) - .06
    with Cam(c, 1.0 + .12 * ease(ramp(t, q, ask.t1 + .3)), 560, 860): dawnlake(c, t); hut_out(c, 200, 1010, 330, t, .30, 1); trucker(c, 600, 900, 280, mood='calm', look=(-.6, 0) if t < q else (0, .1), talk=talk_amt(ask, t), t=t, blink=1 if ask.t0 + .75 < t < ask.t0 + .85 else 0)
    vignette(c, .4)
def s_inlamp(c, t, u, d):
    """The door stands open, the sun comes in, and there it hangs."""
    with Cam(c, 1.0 + .30 * ease(u / d), 700, 560): wall(c, t, 1.0, 700, 520); poles(c, t); floor_(c, t, k=1.0, hole=True, hx=280); lamp(c, 700, 520, 300, t); soft(c, 200, 900, 300, 700, SUN_L, .35)
    vignette(c, .4)
def s_why(c, t, u, d):
    """The rule, drawn once: a light inside, and somebody on each side of the canvas."""
    a, b = end.at(6), end.at(12) - .06; vgrad(c, [(0, '141638'), (1, '241A4E')]); y0 = 1190
    with Cam(c, punch(u, .05), 540, 800):
        X = 620; glow(c, 330, 760, 430, rgb('FFE9A8'), .8); poly(c, [(330, 760), (X, 430), (X, y0), (330, y0)]); fillc(c, SUN_L, .22); line(c, [(X, 380), (X, y0)], 40, INK); line(c, [(X, 380), (X, y0)], 20, CAN); line(c, [(60, y0), (1020, y0)], 16, PAPER, .9); lantern(c, 330, 760, 210, 1); text(c, 'INSIDE', 330, 480, 92, PAPER, stroke=14); text(c, 'OUTSIDE', 850, 480, 92, PAPER, stroke=14)
        shade_(c, 860, y0 - 6, 470, t, face=-1, blur=0, a=.0) if 0 else None; hero(c, 860, y0 - 4, 330, mood='calm', look=(-1, 0), pack=False, sun=0); (cross_(c, 860, 960, 120, t - end.at(12)) if t > b else None); (text(c, 'NO SHADOW', 850, 740, 76, rgb('FF7A6A'), stroke=13) if t > b + .1 else None)
    vignette(c, .4)
def s_here(c, t, u, d):
    """The first picture again. This time look at what stands between the lantern and the canvas."""
    k = ease(ramp(u, .15, 1.5)); off = TOTAL - .36; dk = ramp(t, off, off + .04); lit = 1 - dk
    with Cam(c, 1.0 + .10 * k, 640, 700, 2 * noise(t * 3)):
        inside(c, t, k=flick(t) * lit, fig=lambda c: shade_(c, 520, 1268, 1010, t, face=1, reach=(680, 640)) if lit > .5 else None, lampk=lit)
    back_head(c, t, 300, 1730, 205, .04)
    hx, hy = lerp(1330, 850, k), lerp(1300, 560, k)      # his hand, in front of us
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for w, col in ((0, rgb('FFB45A')), (-14, SHD)):
        line(c, [(hx + 520, hy + 1000), (hx + 230, hy + 330), (hx, hy)], 104 + w, col, .9 if w == 0 else 1); 
        for i in range(4): a = math.pi + .10 + (i - 1.5) * .30 + .5 * (1 - k); b = .35 * math.sin(t * 2 + i) * .3; p = (hx + math.cos(a) * 120, hy + math.sin(a) * 120); line(c, [(hx, hy), p, (p[0] + math.cos(a - .35 + b) * 120, p[1] + math.sin(a - .35 + b) * 120)], 42 + w, col, .9 if w == 0 else 1)
    if dk > 0: wash(c, (.01, .01, .04), .97 * dk)
    vignette(c, .55)
SHOTS = [(0, s_pass), (hook.at(8) - .08, s_lamp), (setup.t0 - .06, s_far), (setup.at(6) - .22, s_signal), (setup.at(8) - .08, s_mile), (title.t0 - .06, s_title), (q1.t0 - .06, s_flap), (q1.at(9) - .06, s_choice1), (a1.at(2) - .08, s_lost), (a1.at(9) - .06, s_shelter),
         (mid.t0 - .10, s_mid), (mid.at(5) - .08, s_round), (mid.at(12) - .08, s_hello), (mid.at(15) - .22, s_stops), (q2.t0 - .08, s_socks), (q2.at(5) - .06, s_choice2), (a2.at(1) - .06, s_heat), (boom_.t0 - .10, s_boom), (boom_.at(1) - .06, s_ice), (boom_.at(11) - .08, s_next),
         (dawn.t0 - .08, s_ride), (dawn.at(5) - .08, s_tell), (ask.t0 - .08, s_ask), (end.t0 - .06, s_inlamp), (end.at(6) - .08, s_why), (end.at(15) - .10, s_here)]
STARTS = [a for a, _ in SHOTS] + [TOTAL]
def draw(c, t):
    c.set_source_rgb(*rgb('0B0818')); c.paint(); SUNNY[0] = ease(ramp(t, dawn.at(1), dawn.at(4) + .2))
    i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; c.save(); f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i]); c.restore()
    if f is not s_title: night_clock(c, minute(t), M0, M1, 1.0, math.exp(-((t - dawn.t0 - .2) * 2.2) ** 2) * 1.4)
    draw_caption(c, CH, t, hide=('title',))
    if dawn.t0 - .08 <= t < dawn.t0 + .06: wash(c, (1, .97, .86), .55 * (1 - (t - dawn.t0 + .08) / .14))
if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2)); m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet': ts = [a + (b - a) * q for a, b in zip(STARTS, STARTS[1:]) for q in (.62,)]; stills(draw, ts, '/tmp/s/ep.jpg', 7, .27)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 6, .32)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
