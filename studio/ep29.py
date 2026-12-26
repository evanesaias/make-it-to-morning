"""Episode 29. The sea goes out at sunset and he walks out after it. Two ways lead home: A is short, B follows the poles, and somebody with a light is taking B. He takes A. It costs him his boots and the way home; then he does everything right. The tide is the clock of the night: twelve steps of a ladder. Facts: facts_ep29.md
python3 ep29.py sheet 0.. | at out.jpg 1.2 3 | render out.mp4 a b | shots"""
import sys
from assets_tide import *
from assets_moose import from_behind
from assets_sea import crab

PLAN = [('hook', .10, .16), ('call', .05, .12), ('ways', .05, .55), ('light', .05, .55), ('pick', .05, .30), ('title', .06, .30), ('mud', .05, .16), ('sit', .05, .45), ('low', .05, .26), ('wade', .05, .22), ('back', .05, .30), ('sig', .05, .28), ('up', .05, .95), ('down', .05, .55), ('sun', .05, .28), ('boots', .05, .40), ('end', .05, .95)]
L, TOTAL = timeline('ep29', PLAN); TOTAL = round(TOTAL * 30) / 30; CH = caption_chunks(L); hook, call, ways, light, pick, title, mud, sit, low, wade, back, sig, up, down, sun, boots, end = [L[k] for k, _, _ in PLAN]
SAY['soft'] = SUN; CH = [ch for ch in CH if ch['key'] != 'title']; CH = recut(CH, {'light': {3: 1}, 'boots': {4: [4, 6]}})
M0, M1 = 1084, 1856      # 6:04 PM, 6:56 AM: Cape Cod Bay on October 18; low water 6:05 PM, high water 12:19 AM
CLOCK = clock([(0, 1060), (hook.at(5), 1061), (hook.t1, 1083), (call.t0 - .02, 1084), (ways.t0, 1085), (light.t1, 1088), (pick.t0, 1089), (pick.t1, 1097), (title.t1, 1098), (mud.t1, 1100), (sit.t1, 1112), (low.t0, 1113), (low.t1, 1119), (wade.t1, 1121), (back.t0, 1122), (back.at(6), 1138), (back.t1, 1142), (sig.t1, 1146), (up.t0, 1150), (up.at(6), 1242), (up.at(8), 1328), (up.at(9), 1436), (up.at(11), 1459), (down.t0 - .02, 1460), (down.t1 + .45, 1836), (sun.t0 - .05, 1856), (sun.t1, 1863), (boots.t0 - .05, 1901), (TOTAL, 1906)])
_now = ['']
def on(l, i): return l.at(i) - START[_now[0]]
def here(x): return x - START[_now[0]]
def lm(t, a, b, k=1.0): return k * math.exp(-(t - a) * b) if t > a else 0
def flats(c, t, tod, tod2=None, k=0.0, on_=1.0, s=1.0, low_=None, poles=1.0): P = TOD29[tod]; putsky29(c, tod, tod2=tod2, k=k); putsand29(c, tod, tod2=tod2, k=k); (low29(c, t, P, low_) if low_ is not None else None); beach29(c, t, P, on=on_, s=s); poles29(c, t, P) if poles > .5 else None; return P
def bootprints(c, P, pts, s=50, boot=True, a=1.0): [(c.save(), c.translate(x, y), c.scale(1, .42), print29(c, 0, 0, s * clamp((y - 600) / 1000, .12, 1) * 1.6, r_, (-1) ** i, P, a, boot), c.restore()) for i, (x, y, r_) in enumerate(pts)]
# ---------------- the ocean left ----------------
SUNP = (330, 585, 62)
GY = 1552
def firstpole(c, t, P, words=('GONE OUT', 'BACK AT', '12:19 AM'), sw=1.0): bigpole29(c, 868, GY + 14, 116, P, 330); outsign29(c, 868, 596, 400, words, .045 * math.sin(t * 2.1) * sw + .02, min(1, P['lit'] + .05))
def s_left(c, t, u, d):
    """The first second: the sea goes out, all of it, and has left a note."""
    k = clamp((u - .02) / 1.30) ** .85; P = TOD29['sunset']; g = clamp((edge29(k) - 1090) / 60)
    with Cam(c, lerp(1.05, 1.0, ease(u / d)), 540, 1000):
        seaview29(c, t, 'sunset', k, SUNP); q = 1 - g; dinghy29(c, 604, 1096 - 12 * g + 5 * math.sin(t * 5) * g + lm(u, .60, 9, 10) * math.sin(u * 50), 200, .06 * math.sin(t * 4) * g - .17 * out_back(clamp(q * 1.2), 2.5)); firstpole(c, t, P, sw=1.6)
        him29(c, 262, GY, 640, t, feet=((-.09, 0), (.09, 0)), mood='shock' if u < 1.0 else 'calm', look=(.7, -.35), hands=((-.15, .19), (.15 + .05 * ease(ramp(u, 1.1, 1.4)), .19 - .20 * ease(ramp(u, 1.1, 1.4)))))
    vignette(c, .20)
def s_walkout(c, t, u, d):
    """And he goes after it, to see where it went."""
    k = ease(clamp(u / d)); P = TOD29['sunset']; q = lerp(0, 1, k) ** .8; x, y, s = lerp(300, 474, q), lerp(1470, 800, q), lerp(560, 96, q)
    with Cam(c, lerp(1.0, 1.06, k), 540, 900):
        seaview29(c, t, 'sunset', 1.0, (330, lerp(585, 655, k), 62)); dinghy29(c, 640, 1096, 200, -.17); N_ = 17; bootprints(c, P, [(lerp(300, 474, v) + 26 * (-1) ** i * (1 - v), lerp(1560, 806, v), 0) for i, v in enumerate([j / N_ for j in range(N_)]) if v < q - .02], 66); firstpole(c, t, P); away29(c, x, y, s, t * 9, t)
    vignette(c, .20)
# ---------------- 6:04 PM ----------------
def wetsand(c, t, tod='dusk', dx=0.0, seed=4):
    """Wet sand close up, with pools that hold the sky."""
    P = TOD29[tod]; Q = P['sand']; c.rectangle(-300, -300, W + 600, H + 900); lgrad(c, 0, -100, 0, H, ((0, Q[1]), (.35, Q[2]), (1, Q[3]))); c.fill(); R = random.Random(seed)
    for i in range(64): X, y = (R.uniform(0, 1500) - dx) % 1500 - 200, R.uniform(280, 1900); c.new_path(); c.move_to(X - 90, y); c.curve_to(X - 30, y - 22, X + 30, y - 16, X + 90, y + 6); c.set_line_width(15); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*(fd(Q[0], (1, 1, 1), .2) if i % 2 else rgb(P['dark'])), .30); c.stroke()
    return P
def s_find(c, t, u, d):
    """His boots are new, and he finds a shell."""
    a, b, e = .16, .62, 1.02; k = [clamp((u - q) / .16) for q in (a, b)]; h = ease(ramp(u, e - .24, e)); up_ = ease(ramp(u, e + .06, e + .40)); sh = lm(u, a + .12, 12, 7) + lm(u, b + .12, 12, 7)
    with Cam(c, lerp(1.0, 1.06, ease(u / d)), 560, 960, dy=sh * math.sin(u * 70)):
        P = wetsand(c, t); oval(c, 330, 1236, 400, 76); lgrad(c, 0, 1160, 0, 1312, ((0, P['sky'][-1]), (1, P['sky'][-2]))); c.fill(); [(oval(c, x, 1240, 60 + 420 * v, 12 + 74 * v), c.set_source_rgba(1, 1, 1, .5 * (1 - v)), c.set_line_width(7), c.stroke()) for x, q in ((190, a + .12), (470, b + .12)) for v in [clamp((u - q) / .8)] if 0 < v < 1]
        cx, cy = 846, 1206 - 1500 * up_; oval(c, 846, 1246, 130, 22); fillc(c, P['dark'], .4 * (1 - up_)); conch29(c, cx, cy, 210, .15)
        for i, (x, q, k0) in enumerate(((150, a, k[0]), (430, b, k[1]))): z = out_cubic(k0); X, Y = lerp(x - 330, x, z), 1236 - 230 * math.sin(math.pi * lerp(.35, 1, z)) * (1 if k0 < 1 else 0); line(c, [(X - 60, -300), (X - 44, Y - 400)], 178, INK); line(c, [(X - 60, -300), (X - 44, Y - 400)], 128, rgb('3A3F70')); boot29(c, X, Y, 410, .97, 0, 1, -.25 * (1 - z), 'yellow', 0, t); splash(c, X + 40, 1240, u - q - .13, .62, 5 + i, 7, dur=.7)
        hx, hy = lerp(900, cx + 6, h), lerp(-120, cy - 92, h) if up_ <= 0 else cy - 92
        line(c, [(1010, -300), (hx + 30, hy - 20)], 118, INK); line(c, [(1010, -300), (hx + 30, hy - 20)], 78, TEAL); c.new_path(); c.arc(hx, hy, 62, 0, 7); fill_stroke(c, EMBER, 20); (c.new_path(), c.arc(hx - 40, hy + 40, 26, 0, 7), fill_stroke(c, EMBER, 16)) if h > .9 else None
    vignette(c, .28)
def s_mile(c, t, u, d):
    """How far it is."""
    P = TOD29['dusk']
    with Cam(c, lerp(1.10, 1.0, ease(u / d)), 540, 960):
        flats(c, t, 'dusk'); x, y = 540, 1240; a = on(call, 4) - .12; e = ease(ramp(u, a, a + .55)); (x0, y0), (x1, y1) = (538, 1080), (522, 696)
        if e > .01: way29(c, [(x0, y0), (lerp(x0, x1, .5), lerp(y0, y1, .5)), (x1, y1)], e, PAPER, 20, 6, .085, y1=1100); z = out_back(ramp(u, a + .22, a + .40), 1.8); (c.save(), c.translate(262, 900), c.rotate(-.05), c.scale(z, z), rr(c, -178, -76, 356, 152, 26), fill_stroke(c, INK, 6), text(c, '1 MILE', 0, 36, 104, SUN), c.restore()) if z > .03 else None
        him29(c, x, y, 330, t, facing=-1, mood='happy' if u < a else 'calm', look=(-.6, -.4))
    vignette(c, .24)
def s_shell(c, t, u, d):
    """He can hear the sea in the shell. That is not the shell."""
    P = TOD29['dusk']; k = clamp(u / d); a = on(call, 12) - .06; g = ease(ramp(u, a, a + .30)); ye = lerp(HZ29 + 10, HZ29 + 78, k ** 1.2)
    with Cam(c, lerp(1.0, 1.10, ease(k)), 540, 860):
        putsky29(c, 'sunset', tod2='dusk', k=.5); glow(c, 760, 660, 420, SUN_L, .5); putsand29(c, 'dusk'); E = [(x, ye + scal(x, t, 9, .5)) for x in range(-320, W + 341, 20)]; poly(c, [(-320, HZ29)] + E + [(W + 340, HZ29)]); lgrad(c, 0, HZ29, 0, ye + 10, [(p, q) for p, q in zip((0, .3, 1), P['sea'])]); c.fill(); line(c, [(x, y + 9) for x, y in E], 9, rgb(P['dark']), .3); line(c, E, 15 + 8 * k, P['foam'])
        bust(c, 500, 960, 172, t, mood='happy' if u < a else 'calm', look=(0, -.2) if u < a else (.9 * g, -.15 * g), blink=0, tilt=.10 * (1 - g), hands=((-1.0, 3.0), (1.02, .42))); conch29(c, 500 + 172 * 1.14, 960 - 8, 150, .5 + .04 * math.sin(t * 9) * (1 - g))
        [(c.new_path(), c.arc(700, 950, 90 + 44 * i + 30 * ((t * 1.3) % 1), -.7, .7), c.set_source_rgba(*PAPER, .75 * (1 - i / 3) * (1 - g)), c.set_line_width(9), c.stroke()) for i in range(3)]
    vignette(c, .28)
# ---------------- two ways ----------------
WAYA = [(520, 1236), (520, 1040), (520, 880), (521, 780), (522, 720), (522, 676)]
WAYC = [(600, 1242), (770, 1240), (905, 1196), (912, 1100), (862, 986), (790, 900), (718, 836), (658, 788), (610, 750), (576, 722), (552, 700), (537, 683), (529, 671)]      # along the poles, on the side of the houses
def fork(c, t, ka, kb, da=1.0, db=1.0, tod='dusk'):
    P = flats(c, t, tod); (way29(c, WAYA, ka, EMBER, 26, 5, .085, y1=1240) if ka > .01 else None); (way29(c, WAYC, kb, SUN, 26, 5, .055, y1=1240) if kb > .01 else None); disc29(c, 'A', 226, 1210, 104, EMBER, da); disc29(c, 'B', 730, 1180, 104, 'F2A81D', db); return P
def s_ways(c, t, u, d):
    """Two ways home."""
    a, b = on(ways, 5) - .12, on(ways, 8) - .10; ka, kb = ease(ramp(u, a + .05, a + .75)), ease(ramp(u, b + .05, b + 1.0))
    with Cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 960): fork(c, t, ka, kb, da=out_back(ramp(u, a, a + .16), 1.8), db=out_back(ramp(u, b, b + .16), 1.8)); tn = int(u / .42) % 2 if u < a else (1 if u < b else 0); hp = 10 * math.sin(math.pi * clamp((u % .42) / .16)) if u < a else 0; him29(c, 520, 1262 - hp, 300, t, facing=-1 if tn else 1, mood='calm', look=(.8, -.4), hands=((-.16, .16), (.13, -.06)) if u > b else ((-.16, .16), (.15, .19)))
    vignette(c, .22)
def s_light(c, t, u, d):
    """Somebody else does not have to think about it."""
    P = TOD29['dusk']; k = clamp(u / d)
    with Cam(c, lerp(1.55, 1.72, ease(k)), 760, 900, dx=-150, dy=60):
        flats(c, t, 'dusk', 'night', .35); wash(c, (.03, .03, .14), .20); x, y = lerp(842, 772, k), lerp(1000, 892, k); s = lerp(196, 146, k); glow(c, x, y + 30, s * 1.4, SUN, .28); [line(c, [(x - s * w_, y + s * (.12 + .13 * i)), (x + s * w_, y + s * (.12 + .13 * i))], 7, SUN_L, .55 - .08 * i) for i, w_ in enumerate((.30, .38, .22, .32, .16))]; carrier(c, x, y, s, t, 1.0, -1); i_ = [(X, Y) for X, Y in WAYB if Y > y]; [pole29(c, X, Y, hpole(Y), P, 1, 0) for X, Y in i_[::-1]]
    c.save(); r = 150; from_behind(c, 226, 1530 + 6 * math.sin(t * 2), r, t, lit=.80, tilt=.10); bow(c, 226, 1530 + r * 1.5, r * .5, t, .5, .9); c.restore(); vignette(c, .36)
def s_pick(c, t, u, d):
    """It is shorter. He has thought about it for almost a second."""
    ph = t * 9.5; k = clamp(u / d); P = TOD29['dusk']; a = on(pick, 4) - .10; g = 1246
    with Cam(c, lerp(1.0, 1.06, k), 540, 960):
        flats(c, t, 'dusk'); way29(c, [(-60, g + 14), (300, g + 8), (700, g + 2), (1150, g - 6)], 1, EMBER, 30, 30, .062, y1=g); disc29(c, 'A', 820, g - 30, 124, EMBER, 1); x = lerp(230, 430, k); him29(c, x, g - 10 * abs(math.sin(ph)), 620, t, feet=walk29(ph, .15, .08), hands=((-.17 - .05 * math.sin(ph), .13), (.17 + .05 * math.sin(ph), .11)), lean=.06, mood='smug', look=(.9, 0))
        z = out_back(ramp(u, a, a + .18), 2); (c.save(), c.translate(812, 716), c.rotate(.05), c.scale(z, z), rr(c, -205, -62, 410, 124, 26), fill_stroke(c, INK, 6), text(c, 'SHORTER', 0, 32, 88, PAPER), c.restore()) if z > .03 else None
    vignette(c, .20)
def s_mudstep(c, t, u, d):
    """Shorter, and softer."""
    P = TOD29['dusk']; k = clamp((u - .04) / .16); dn = out_back(k, 1.3); sh = lm(u, .10, 9, 14); g = ease(ramp(u, .55, d))
    with Cam(c, lerp(1.10, 1.04, ease(u / d)), 540, 1000, dy=sh * math.sin(u * 60)):
        flats(c, t, 'dusk'); y = 1180; mud29(c, t, P, y, 1, -200, W + 200); c.save(); c.rectangle(-200, -200, W + 400, y + 203); c.clip(); him29(c, 400, lerp(y, y + 150, dn) + 30 * g, 660, t, feet=((-.12, 0), (.12, 0)), hands=((-.27, .02 - .06 * dn), (.27, .02 - .06 * dn)), mood='shock' if u < .8 else 'calm', look=(0, .9)); disc29(c, 'A', 810, y + 3, 124, EMBER, 1, sink=.06 * k + .62 * ramp(u, .20, d + .3), tilt=.12 * ramp(u, .3, d)); c.restore(); oval(c, 400, y + 2, 150, 20); fillc(c, fd('94707A', P['dark'], .25)); [(oval(c, 400 + v * 170, y - 6 + 4 * math.sin(v * 9), 38, 17), fillc(c, fd('B58E8E', P['dark'], .10))) for v in (-1, -.5, .5, 1)]; splash_mud(c, 400, y, u - .06, P)
    if u > .06: soundword(c, 'SQUELCH', 560, 500, 156, rgb('F0CDB6'), u - .06, .95, 0, -40, -.06)
    vignette(c, .24)
def splash_mud(c, x, y, u, P, n=11, z=1.0):
    if 0 < u < .9:
        R = random.Random(3); [(oval(c, x + z * R.uniform(-1, 1) * 430 * u, y - z * R.uniform(420, 900) * u + z * 1700 * u * u, z * (20 - 10 * u), z * (20 - 10 * u)), fill_stroke(c, fd('94707A', P['dark'], .15), 6 * z)) for _ in range(n) if True]
def s_title(c, t, u, d):
    P = TOD29['dusk']; k = u / d
    with Cam(c, lerp(1.0, 1.07, k), 540, 1200):
        flats(c, t, 'dusk', 'night', .55); y = 1500; mud29(c, t, P, y); c.save(); c.rectangle(-200, -200, W + 400, y + 203); c.clip(); him29(c, 540 + 8 * math.sin(t * 11), y + 178, 560, t, feet=((-.12, 0), (.12, 0)), hands=((-.27, -.04 + .05 * math.sin(t * 11)), (.27, -.04 - .05 * math.sin(t * 11))), lean=.05 * math.sin(t * 5.5), mood='scared', look=(0, -.6)); c.restore(); oval(c, 540, y + 2, 140, 18); fillc(c, fd('94707A', P['dark'], .25))
    wash(c, (.03, .02, .12), .26); (title_words(c, u - .04, 640) if u > .04 else None); vignette(c, .42)
# ---------------- how to get out of mud ----------------
MY = 980
def cutmud(c, t, tod='dusk', a=1.0, tod2=None, k=0.0): P = flats(c, t, tod, tod2, k); mud29(c, t, P, MY, 1, -200, W + 200); return P
def glaze(c, t, P, a=.30): mud29(c, t, P, MY, 1, -200, W + 200, alpha=a, tex=0)
def arrow29(c, x, y, l, col, rot=0.0, w=26, a=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); line(c, [(0, 0), (0, l)], w + 14, INK, a); poly(c, [(-w * 1.6, l), (w * 1.6, l), (0, l + w * 1.9)]); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(*INK, a); c.set_line_width(14); c.stroke_preserve(); c.fill(); line(c, [(0, 0), (0, l)], w, col, a); poly(c, [(-w * 1.6, l), (w * 1.6, l), (0, l + w * 1.9)]); c.set_source_rgba(*(rgb(col) if isinstance(col, str) else col), a); c.fill(); c.restore()
def s_pull(c, t, u, d):
    """The seesaw."""
    a, b = on(mud, 2) - .05, on(mud, 8) - .10; k = ease(ramp(u, a, a + .5)); q = ease(ramp(u, b, b + .55)); st = 1 + .05 * math.sin(t * 40) * (a < u < b)
    with Cam(c, lerp(1.04, 1.10, ease(u / d)), 540, 960):
        P = cutmud(c, t); s = 760; g = MY + s * (.20 + .10 * q); upk = .55 * k * st; L_, R_ = -.13 * upk, .06 * q
        him29(c, 500, g, s, t, feet=((-.13, L_), (.12, R_)), hands=((-.24, .12), (-.10, .30)) if k > .2 else ((-.24, .04), (.24, .04)), lean=-.04 - .10 * k, mood='cross' if u < b else 'scared', look=(0, .9)); glaze(c, t, P)
        arrow29(c, 262, MY + 220, 88, rgb('6BE08A'), math.pi, a=clamp(k * 3)); arrow29(c, 752, MY + 90, 60 + 40 * q, EMBER, 0, a=clamp(q * 3)); [bubble_(c, 640 + 30 * i, MY + 150 - 60 * ((t * 1.1 + i * .3) % 1), 9, t) for i in range(3)] if q > .1 else None
    vignette(c, .24)
def chair29(c, x, y, s, a=1.0):
    """A chair that is not there."""
    c.save(); c.set_dash([34, 26]); [(c.new_path(), c.move_to(x + p[0] * s, y + p[1] * s), c.line_to(x + q[0] * s, y + q[1] * s), c.set_source_rgba(*q_, a_ * a), c.set_line_width(w_), c.set_line_cap(cairo.LINE_CAP_ROUND), c.stroke()) for q_, a_, w_ in ((INK, .5, 26), (PAPER, 1, 14)) for p, q in (((-.20, -.98), (-.06, .02)), ((-.06, .02), (.40, .02)), ((.40, .02), (.44, .44)), ((-.06, .02), (-.12, .44)))]; c.set_dash([]); c.restore()
def s_sit(c, t, u, d):
    """Sit back, as on a chair that is not there."""
    a, b, e = on(sit, 5) - .22, on(sit, 3) - .06, on(sit, 9) - .02; k = ease(ramp(u, a, a + .62)); w = ease(ramp(u, e, e + .5))
    with Cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 960):
        P = cutmud(c, t); z = clamp(ramp(u, b, b + .2)) * (1 - ramp(u, e + .1, e + .4)); (chair29(c, 392, MY - 6, 560, z) if z > .02 else None); sitback29(c, 500, MY + 6 + 120 * (1 - k), 820, t, k, 0, .95, mood='scared' if u < a + .4 else 'calm', look=(.5, .7) if k < .6 else (.3, -.2), spread=lerp(.70, 1.0, w)); glaze(c, t, P, .34)
        [arrow29(c, x, MY + 70, 34 + 26 * w, SUN, 0, 22, a=w) for x in (200, 330, 460)] if w > .02 else None
    vignette(c, .22)
def s_out(c, t, u, d):
    """One foot, and the other one. And that was all."""
    f1, f2 = on(sit, 15) + .02, on(sit, 15) + .34; b = on(sit, 17) - .10; o1, o2 = out_back(ramp(u, f1, f1 + .16), 2), out_back(ramp(u, f2, f2 + .16), 2); o = (o1 + o2) / 2; P = TOD29['dusk']; g = ease(ramp(u, b, b + .35))
    with Cam(c, lerp(1.02, 1.12, g), lerp(560, 640, g), 960):
        P = cutmud(c, t); sitback29(c, 400, MY + 6, 820, t, 1, o, .95, wig=1 if o2 > .6 else 0, mood='happy' if .3 < o and g < .3 else 'calm' if g < .3 else 'sad', look=(1, .1) if g < .3 else (1, .7)); [boot29(c, x, MY + 96 + 62 * g * i_, 210, .95, 0, 1, (.12, -.09)[i], 'yellow', 1, t) for i, (x, i_) in enumerate(((736, .5), (900, 1.0)))]; glaze(c, t, P, .26); [(splash_mud(c, 750 + 120 * i, MY, u - f, P, 6, .6)) for i, f in enumerate((f1, f2))]
        for i, x in enumerate((716, 880)): v = (u - b - .1 - .25 * i); (bubble_(c, x, MY - 120 + 60 * g - 70 * v, 12 + 10 * v, t) if 0 < v < .7 else None)
    vignette(c, .22)
# ---------------- what nobody tells you ----------------
def s_watch(c, t, u, d):
    """The sea is still far away. He keeps an eye on it."""
    P = TOD29['dusk']; k = u / d; ye = lerp(HZ29 + 40, HZ29 + 74, k)
    with Cam(c, lerp(1.0, 1.07, ease(k)), 540, 800):
        putsky29(c, 'sunset', tod2='dusk', k=.75); glow(c, 700, 660, 420, SUN_L, .34); putsand29(c, 'dusk'); E = [(x, ye + scal(x, t, 11, .5)) for x in range(-320, W + 341, 20)]; poly(c, [(-320, HZ29)] + E + [(W + 340, HZ29)]); lgrad(c, 0, HZ29, 0, ye + 10, [(p, q) for p, q in zip((0, .3, 1), P['sea'])]); c.fill(); line(c, [(x, y + 11) for x, y in E], 9, rgb(P['dark']), .3); line(c, E, 20, P['foam']); r = 160; x, y = 500, 1080; from_behind(c, x, y, r, t, lit=.95, tilt=.03 * math.sin(t * 2), hands=None); bow(c, x, y + r * 1.5, r * .5, t, .6); P_ = [(x + r * 1.02, y + r * 1.75), (x + r * 1.75, y + r * .72), (x + r * .96, y - r * .30)]; line(c, P_, r * .60, INK); line(c, P_, r * .40, mt(TEAL, .95)); c.new_path(); c.arc(P_[2][0], P_[2][1], r * .28, 0, 7); fill_stroke(c, EMBER, r * .10)
    vignette(c, .26)
def s_face(c, t, u, d):
    """He is watching the sea. The sea knows."""
    k = clamp(u / d); P = TOD29['dusk']; a = .05
    with Cam(c, lerp(1.0, 1.05, k), 540, 900):
        flats(c, t, 'dusk', 'night', .25, low_=lerp(0, .30, ease(ramp(u, a, d)))); bust(c, 540, 1060, 165, t, mood='calm', look=(0, .05), hands=((-1.0, 3.0), (1.02, -.30)), bends=(1, 1), tilt=0)
    vignette(c, .26)
def s_map(c, t, u, d):
    """From above one can see it coming."""
    a = on(low, 14) - .05; k = .02 + .80 * ease(ramp(u, a - .35, d + .35)); P = TOD29['dusk']
    with Cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 1000): map29(c, t, k, 'dusk', look=1.0, sea=clamp(u / d) * .4)
    vignette(c, .22)
def s_behind(c, t, u, d):
    """And now he knows it too."""
    P = TOD29['dusk']; a = on(low, 23) - .06; g = ease(ramp(u, a, a + .22)); k = lerp(.45, 1.0, ease(clamp(u / (d * .8))))
    with Cam(c, lerp(1.0, 1.08, ease(u / d)), 540, 900):
        flats(c, t, 'dusk', 'night', .35, low_=k); bust(c, 540, 1060, 165, t, mood='calm' if g < .5 else 'shock', look=(-.95 * g, -.35 * g), tilt=-.10 * g, hands=((-1.0, 3.0), (1.02, lerp(-.30, 3.0, g))), bends=(1, 1 if g < .5 else -1))
    vignette(c, .28)
def river29(c, t, P, y0=830, y1=1240, v=1.0):
    E0 = [(x, y0 + scal(x, t, 10, .8)) for x in range(-320, W + 341, 20)]; E1 = [(x, y1 + scal(x, t + 3, 26, 1)) for x in range(-320, W + 341, 20)]; poly(c, E0 + E1[::-1]); lgrad(c, 0, y0, 0, y1, [(p, q) for p, q in zip((0, .3, .7, 1), P['sea'])]); c.fill(); R = random.Random(15)
    for i in range(54): z = R.random() ** 1.2; y = y0 + 16 + (y1 - y0 - 34) * z; L_ = R.uniform(70, 190) * (.3 + .8 * z); x = (R.uniform(0, 1700) + t * 620 * v * (.35 + .75 * z)) % 1700 - 300; c.new_path(); c.move_to(x, y); c.curve_to(x + L_ * .3, y - 10 * z, x + L_ * .7, y + 10 * z, x + L_, y); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(3 + 7 * z); c.set_source_rgba(*P['foam'], .22 + .40 * R.random()); c.stroke()
    line(c, E0, 9, P['foam'], .9); line(c, E1, 24, P['foam'], .97); line(c, [(x, y - 26) for x, y in E1], 8, P['foam'], .5)
def s_river(c, t, u, d):
    """Between him and his supper there is a river now."""
    P = TOD29['dusk']; k = u / d; q = on(wade, 5); v = u - q + .15
    with Cam(c, lerp(1.0, 1.06, ease(k)), 540, 1000):
        flats(c, t, 'dusk', 'night', .5, s=1.7, poles=0); river29(c, t, P); X, Y = 420 + 900 * max(0, v), 1010 + 14 * math.sin(t * 6)
        if v > 0: c.save(); c.translate(X, Y); c.rotate(.2 * math.sin(t * 5)); line(c, [(-70, 0), (70, 0)], 30, INK); line(c, [(-70, 0), (70, 0)], 14, rgb('B9774F')); line(c, [(20, 0), (50, -34)], 22, INK); line(c, [(20, 0), (50, -34)], 9, rgb('B9774F')); c.restore(); splash(c, 420, 1010, v, .55, 5, 6, dur=.7)
        him29(c, 262, 1552, 640, t, 'bare', mood='scared', look=(1, -.3), hands=((-.17, .17), (.22, .02) if v > -.2 else (.02, -.05)))
    vignette(c, .30)
def s_dont(c, t, u, d):
    """What it does with somebody who tries."""
    P = TOD29['dusk']; wl = 830; k = clamp(u / d); q = ease(ramp(u, .10, d)); x = lerp(250, 640, q)
    with Cam(c, 1.0, 540, 1000):
        flats(c, t, 'dusk', 'night', .5, s=1.4, poles=0); c.rectangle(-200, wl, W + 400, H); lgrad(c, 0, wl, 0, 1700, [(p, q_) for p, q_ in zip((0, .25, .6, 1), P['sea'])]); c.fill(); R = random.Random(6); [line(c, [(X, y), (X + L_, y - 4)], 8, P['foam'], .24 + .24 * R.random()) for y, X, L_ in [(R.uniform(wl + 40, 1400), (R.uniform(0, 1700) + t * 860) % 1700 - 300, R.uniform(80, 220)) for _ in range(44)]]
        path(c, ('M', -200, 1230), ('C', 200, 1330, 500, 1500, 800, 1470), ('C', 1000, 1450, 1150, 1400, 1300, 1370), ('L', 1300, H + 300), ('L', -200, H + 300), 'Z'); lgrad(c, 0, 1230, 0, H, ((0, fd('94707A', P['sand'][2], .3)), (1, P['dark']))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke()
        c.push_group(); c.save(); c.translate(x, 1010); c.rotate(.12 + .62 * q); him29(c, 0, 250, 600, t, 'bare', feet=((-.20 * q - .06, -.10 * q + .03 * math.sin(t * 12)), (.10, -.14 * q + .03 * math.cos(t * 12))), hands=((-.26, -.06), (.26, -.08)), mood='shock', look=(.6, -.5)); c.restore(); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(.80); c.rectangle(-200, wl, W + 400, H); c.set_source_rgba(*rgb(P['sea'][2]), .20); c.fill(); line(c, [(X, wl + 9 * math.sin(X * .02 - t * 6)) for X in range(-80, W + 101, 16)], 15, P['foam'], .95)
    if u > .30: cross_(c, 846, 560, 128, u - .30)
    vignette(c, .28)
# ---------------- B ----------------
def s_run(c, t, u, d):
    """So: the long way."""
    P = TOD29['dusk']; ph = t * 15; k = clamp(u / d); a = on(back, 4) - .1; g = 1250
    with Cam(c, 1.0, 540, 1000):
        putsky29(c, 'dusk', tod2='night', k=.7); putsand29(c, 'dusk', tod2='night', k=.7); ye = 800; E = [(x, ye + scal(x, t * 2, 12, .6)) for x in range(-320, W + 341, 20)]; poly(c, [(-320, HZ29)] + E + [(W + 340, HZ29)]); lgrad(c, 0, HZ29, 0, ye, [(p, q) for p, q in zip((0, .3, .7, 1), P['sea'])]); c.fill(); line(c, E, 18, P['foam'], .95); box29(c, lerp(650, 640, k), 790, lerp(150, 210, k), TOD29['night'], t, ring=False, sign_=False); sx = (t * 760) % 520; [pole29(c, 1500 - sx - 520 * i, g - 70, 500, TOD29['night'], 1, .02 * (-1) ** i) for i in range(4)]; z = out_back(ramp(u, a, a + .16), 1.8); disc29(c, 'B', 850, g - 20, 120, 'F2A81D', z)
        him29(c, 400, g - 16 * abs(math.sin(ph)), 620, t, 'bare', feet=walk29(ph, .20, .13), hands=((-.20 - .07 * math.sin(ph), .08), (.20 + .07 * math.sin(ph), .06)), lean=.20, mood='scared', look=(.9, -.1), fr=(.25 * math.sin(ph), -.25 * math.sin(ph))); [splash(c, 340 + 90 * i, g + 2, (t * 2.4 + .5 * i) % 1 * .5, .30, 5 + i, 5, dur=.5) for i in range(2)]
    vignette(c, .28)
BX, BY, BS = 540, 1720, 1230
def s_ladder(c, t, u, d):
    """Up the ladder. Into the box."""
    P = TOD29['night']; a = on(back, 8) - .05; k = ease(clamp(u / max(.3, a + .2))); wl = 1640; u_ = BS / 10
    with Cam(c, lerp(1.0, 1.08, ease(u / d)), 540, lerp(1200, 860, ease(u / d))):
        putsky29(c, 'night'); putsand29(c, 'night'); box29(c, BX, BY, BS, P, t); y = lerp(1610, 1080, k); ins = ease(ramp(u, a, a + .40)); c.save(); yp = BY - 6 * u_
        if ins > .01: c.rectangle(BX - u_ * .98, yp - u_ * 3.05, u_ * 1.96, H); c.clip()
        yy = lerp(y, 960, ins); ph = u * 15; X = BX + 5 * math.sin(ph); sc = lerp(1.0, .82, ins)
        away29(c, X, yy, 520 * sc, ph if ins < .9 else 0, t, 'bare', lerp(.95, .55, ins), climb=ins < .5); c.restore()
        under29(c, t, P, wl - 26 * u, -200, W + 200)
    vignette(c, .32)
def s_wall(c, t, u, d):
    """He is not the first one."""
    a = on(back, 15) - .05; k = ramp(u, a, a + .28)
    with Cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 860):
        wall29(c, t, k, .80); glow(c, 540, 800, 900, SUN_L, .20); X, Y = 166 + 2 * 122 * 1.42 + 2 * 122 * .24, 1010; hx, hy = X + 30, lerp(950, 1070, k) if u > a - .1 else 1090; r = 170; x, y = 806, 1392; from_behind(c, x, y, r, t, lit=.92, tilt=-.10 + .10 * ease(ramp(u, a + .3, a + .5))); bow(c, x, y + r * 1.5, r * .5, t, .4); P_ = [(x - r * 1.0, y + r * 1.7), (x - r * 1.75, y + r * .75), (hx + 18, hy + 26)]; line(c, P_, r * .60, INK); line(c, P_, r * .40, TEAL); c.new_path(); c.arc(hx + 18, hy + 26, r * .29, 0, 7); fill_stroke(c, EMBER, r * .10); line(c, [(hx + 6, hy + 10), (hx - 26, hy - 26)], 30, INK); line(c, [(hx + 6, hy + 10), (hx - 26, hy - 26)], 14, PAPER)
    vignette(c, .34)
# ---------------- waiting ----------------
def inbox(c, t, tod='night', on_=1.0, n=4, wl=1.0, dx=0.0):
    """Out of the door: the sea all round, and the beach with its lights. n: how many of them are still on."""
    P = TOD29[tod]; putsky29(c, tod); seawater29(c, t, P, HZ29 + 16); base = HZ29 + 14; c.new_path(); c.move_to(-420, base + 8); [c.line_to(q, base - (16 + 24 * math.exp(-((q - 520) / 700) ** 2) + 9 * math.sin(q * .016) + 5 * math.sin(q * .037))) for q in range(-420, W + 440, 12)]; c.line_to(W + 440, base + 8); c.close_path(); fillc(c, P['dune'])
    for i, (x_, h) in enumerate(((330, 58), (456, 66), (600, 60), (730, 54))): cottage29(c, x_, base - 34, h, P, i, float(i < n)); (glow(c, x_, base + 40, 60, SUN, .25), [line(c, [(x_ - 20 + 6 * j, base + 26 + 20 * j), (x_ + 20 - 6 * j, base + 26 + 20 * j)], 5, SUN, .5 - .1 * j) for j in range(3)]) if i < n else None
    return P
def doorframe(c, lit=.45):
    ink = mink(lit); c.save(); c.rectangle(-300, -300, W + 600, H + 600); c.rectangle(150, 330, 780, 1130); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip(); c.set_source_rgb(*mt('6E6480', lit)); c.paint(); [line(c, [(-300, 60 + 170 * i), (W + 300, 60 + 170 * i)], 10, ink, .8) for i in range(13)]; c.set_fill_rule(cairo.FILL_RULE_WINDING); c.restore(); rr(c, 150, 330, 780, 1130, 10); c.set_source_rgb(*ink); c.set_line_width(46); c.stroke_preserve(); c.set_source_rgb(*mt('A87C62', lit)); c.set_line_width(22); c.stroke()
def s_phone(c, t, u, d):
    """No bars out here either."""
    a = on(sig, 3) - .08; k = out_back(clamp(u / .18), 1.3); bad = u > a
    def scr(c):
        c.set_source_rgb(*(rgb('0D1236') if not bad else rgb('2A0E24'))); c.paint(); text(c, '911', 0, -150, 250, PAPER); [(rr(c, -150 + 78 * i, 130 - 36 * (i + 1), 54, 36 * (i + 1) + 10, 10), fillc(c, PAPER, .22)) for i in range(4)]
        if not bad: dots = 1 + int(u * 6) % 3; text(c, '.' * dots, 0, 300, 150, SUN)
        else: line(c, [(-170, 160), (170, -40)], 30, EMBER); text(c, 'NO SIGNAL', 0, 320, 100, EMBER)
    with Cam(c, lerp(1.0, 1.05, u / d), 540, 960):
        inbox(c, t); doorframe(c); glow(c, 640, 860, 700, rgb('9CC8FF'), .22); bust(c, 318, 900, 150, t, mood='calm' if not bad else 'sad', look=(1, 0), hands=((-1.0, 3.0), (1.50, 1.75))); phone(c, 716, 860 + 900 * (1 - k), .58, .05, scr, 1)
    vignette(c, .34)
def s_wait(c, t, u, d):
    """On the beach they are going to bed."""
    k = u / d; n = 4 - int(clamp(ramp(u, .45, d - .12)) * 3.99)
    with Cam(c, lerp(1.0, 1.05, ease(k)), 540, 800): inbox(c, t, 'night', n=n); from_behind(c, 540, 1080, 140, t, lit=.66, tilt=.04 * math.sin(t * .9)); bow(c, 540, 1080 + 210, 72, t, .4, .7); doorframe(c, .40)
    vignette(c, .40)
def STEPY(n): u_ = BS / 10; return BY - 6 * u_ + 6 * u_ * (n + .22) / 12      # the water when n steps are dry
def dryhim(c, t, X, Y, u, lift=0.0, **f):
    """He sits in the door, and his feet hang out."""
    r = u * .66; k = lift
    for j in (-1, 1): kn = (X + j * r * .62, Y - r * .10 - r * .75 * k); an = (X + j * r * (.60 - .1 * k), Y + r * lerp(1.55, -.02, k)); a = .10 * math.sin(t * 1.7 + j) * (1 - k); an = (an[0] + r * a, an[1]); hp = (X + j * r * .40, Y - r * .22); line(c, [hp, kn, an], r * .56, INK); line(c, [hp, kn, an], r * .34, rgb('3A3F70')); foot29(c, an[0], an[1] + r * .24, r * .40, 0, .95, j, front=True)
    c.save(); c.rectangle(X - 6 * r, Y - 9 * r, 12 * r, 9 * r - r * .10 * (1 - k)); c.clip(); bust(c, X, Y - r * 2.45, r, t, hands=((-1.05, 2.45), (1.05, 2.45)) if k < .5 else ((-1.22, 2.32), (1.22, 2.32)), **f); c.restore()
    if k > .5: [(line(c, [(X + j * r * .62, Y - r * .85), (X + j * r * .56, Y - r * .05)], r * .56, INK), line(c, [(X + j * r * .62, Y - r * .85), (X + j * r * .56, Y - r * .05)], r * .34, rgb('3A3F70')), foot29(c, X + j * r * .54, Y + r * .12, r * .40, 0, .95, j, front=True)) for j in (-1, 1)]
def boxset(c, t, n, tod='night', tod2=None, k=0.0, lift=0.0, wob=1.0, stars=0.0, **f):
    P = TOD29[tod]; putsky29(c, tod, tod2=tod2, k=k, dx=-stars); seawater29(c, t, TOD29[tod2] if tod2 and k > .5 else P, HZ29 + 16); wl = STEPY(n); u_ = BS / 10; c.save(); c.rectangle(-300, -300, W + 600, wl + 300); c.clip(); box29(c, BX, BY, BS, P, t, who=lambda c, X, Y, u: dryhim(c, t, X, Y, u, lift, **f)); c.restore()
    c.save(); c.rectangle(-300, wl, W + 600, H); c.clip(); c.push_group(); box29(c, BX, BY, BS, P, t); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(.20); c.restore(); c.rectangle(-300, wl, W + 600, H); lgrad(c, 0, wl, 0, wl + 700, ((0, P['sea'][1], .55), (1, P['sea'][3], .75))); c.fill(); E = [(x, wl + wob * (5 * math.sin(x * .021 + t * 2.4) + 3 * math.sin(x * .05 - t * 3.1))) for x in range(-300, W + 301, 14)]; line(c, E, 9, P['foam'], .85)
    for j in range(5): v = (t * .5 + j / 5) % 1; [oval(c, BX + q * u_ * 2.45, wl + 8, 40 + 90 * v, 9 + 16 * v) or c.set_source_rgba(*P['foam'], .4 * (1 - v)) or c.set_line_width(5) or c.stroke() for q in (-1, 1)]
    return P, wl
def level(t): return kf(t, [(up.t0 - .1, 12), (up.at(6) - .05, 9), (up.at(6) + .30, 9), (up.at(8) - .05, 5), (up.at(8) + .22, 5), (up.at(9) - .05, 2), (up.at(11) + 9, 2)])
def kf(t, K):
    if t <= K[0][0]: return K[0][1]
    for (a, x), (b, y) in zip(K, K[1:]):
        if t <= b: return lerp(x, y, ease(ramp(t, a, b)))
    return K[-1][1]
def s_up(c, t, u, d):
    """Twelve steps, and the sea takes them one by one."""
    n = level(t); hit = [(up.at(6), 9), (up.at(8), 5), (up.at(9), 2)]; now = [(a, m) for a, m in hit if t >= a - .04]; lift = ease(ramp(t, up.at(9) - .28, up.at(9) + .02)); q = ramp(t, up.t0, up.at(9)); lk = (.05, .9) if t < up.at(8) else (0, 1.0)
    with Cam(c, lerp(1.0, 1.10, ease(u / d)), 540, lerp(1000, 940, u / d)):
        P, wl = boxset(c, t, n, 'night', 'deep', q, lift, stars=lerp(0, 150, q), mood='calm' if t < up.at(6) else 'scared' if t < up.at(9) - .2 else 'shock', look=lk); u_ = BS / 10
        for i in range(12):
            v = (i + .7) / 12; y = BY - 6 * u_ + 6 * u_ * v
            if y < wl - 4 and now: e = lm(t, now[-1][0] - .02 + .02 * i, 3.2); w_ = lerp(.62, .78, v); line(c, [(BX - u_ * w_, y), (BX + u_ * w_, y)], u_ * .11, SUN, clamp(.25 + e)); (glow(c, BX, y, 90, SUN, .4 * e) if e > .05 else None)
        if now: a, m = now[-1]; count28_(c, m, t - a + .04, 176, 1120, 330)
    vignette(c, .34)
def count28_(c, n, u, x, y, s): z = 1 + .5 * math.exp(-u * 11); c.save(); c.translate(x, y); c.scale(z, z); text(c, str(n), 0, s * .36, s, EMBER if n == 2 else SUN, stroke=s * .10); c.restore()
def s_stop(c, t, u, d):
    """12:19. It is as quiet as a glass of water."""
    P = TOD29['deep']; k = ease(u / d); wl = 1080; q = on(up, 12) - .02; bob = 5 * math.sin(t * 1.4) * (1 - ease(ramp(u, q - .6, q)))
    with Cam(c, lerp(1.0, 1.05, k), 540, 900):
        putsky29(c, 'deep', 300); c.rectangle(-300, wl + bob, W + 600, H); lgrad(c, 0, wl, 0, 1900, [(p, v) for p, v in zip((0, .3, .7, 1), P['sea'])]); c.fill(); ink = mink(.7)
        def bits(c):
            for j in (-1, 1): line(c, [(540 + j * 330, 200), (540 + j * 352, wl + 40)], 74, ink); line(c, [(540 + j * 330, 200), (540 + j * 352, wl + 40)], 40, mt('E8DCC8', .72))
            for y in (560, 860): line(c, [(210, y), (870, y)], 78, ink); line(c, [(206, y), (874, y)], 44, mt('E8DCC8', .72))
            for j in (-1, 1): a = .05 * math.sin(t * 1.3 + j); x = 540 + j * 118; line(c, [(x, 180), (x + 60 * a, 620)], 142, ink); line(c, [(x, 180), (x + 60 * a, 620)], 100, mt('3A3F70', .85)); foot29(c, x + 90 * a, 790, 128, a, .95, j, front=True, wig=t * .4 if u < q else 0)
        bits(c); c.save(); c.rectangle(-300, wl + bob, W + 600, H); c.clip(); c.push_group(); c.translate(0, 2 * (wl + bob)); c.scale(1, -1); bits(c); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(.34); c.restore(); line(c, [(x, wl + bob + 2 * math.sin(x * .02 + t)) for x in range(-300, W + 301, 20)], 9, P['foam'], .8)
        v = u - .10; dy = 905 + 900 * v * v
        if v > 0 and dy < wl: oval(c, 432, dy, 9, 14); fillc(c, P['foam'])
        w = v - math.sqrt((wl - 905) / 900)
        if w > 0: [(oval(c, 432, wl + 26, 40 + 330 * (w - .16 * i), 9 + 46 * (w - .16 * i)), c.set_source_rgba(*P['foam'], .75 * clamp(1 - (w - .16 * i) / 1.3)), c.set_line_width(7), c.stroke()) for i in range(3) if w > .16 * i]
    vignette(c, .40)
def s_down(c, t, u, d):
    """And it goes, as it came, without a word."""
    P = TOD29['deep']; k = clamp((u - .10) / (d - .35)) ** .9; q = ease(ramp(u, .35, d)); w_ = clamp(q * 2); a_, b_, z = ('deep', 'night', w_) if q < .5 else ('night', 'dawn', clamp(q * 2 - 1))
    with Cam(c, lerp(1.08, 1.0, ease(u / d)), 540, 900):
        seaview29(c, t, a_, lerp(.0, 1.0, k), None, b_, z, box=0, skip=(0, 1)); P2 = {'lit': lerp(TOD29[a_]['lit'], TOD29[b_]['lit'], z)}; PP = dict(TOD29[b_ if z > .5 else a_]); PP['lit'] = P2['lit']; ye = edge29(k); wl = 1090; yb = 1150; s = 440
        c.save(); (c.rectangle(-300, -300, W + 600, max(0, yb - 78) + 300), c.clip()) if ye > yb else None; box29(c, 560, yb, s, PP, t, who=lambda c, X, Y, u: dryhim(c, t, X, Y, u, 0 if ye < yb else 1, mood='tired', look=(0, .3), blink=1 if (t * .6) % 1 < .2 else 0), sign_=True); c.restore(); glow(c, 560, yb - s * .75, 260, rgb('DDE6FF'), .35 * (1 - z * (b_ == 'dawn'))); (line(c, [(x, yb - 76 + 4 * math.sin(x * .04 + t * 4)) for x in range(410, 711, 12)], 9, PP['foam'], .9) if ye > yb else None)
    vignette(c, lerp(.36, .16, q))
# ---------------- 6:56 ----------------
def s_sun(c, t, u, d):
    """The sun comes up over the houses, and he has it in his face."""
    g = ease(ramp(u, .15, on(sun, 6))); SUNNY[0] = g; P = TOD29['dawn']; ph = t * 6.5; k = clamp(u / d)
    with Cam(c, lerp(1.0, 1.06, ease(k)), 540, 1000):
        seaview29(c, t, 'dawn', 1.0, None, box=0, skip=(0,)); box29(c, 556, 712, 110, P, t, ring=False, sign_=False); wash(c, (1, .86, .60), .10 * g); x, y, s = lerp(500, 440, k), lerp(1290, 1500, k), lerp(430, 620, k); N_ = 9; bootprints(c, P, [(lerp(556, x, v) + 12 * (-1) ** i, lerp(790, y - 60, v ** 1.4), 0) for i, v in enumerate([j / N_ for j in range(N_)])], 52, False)
        b_ = 8 * abs(math.sin(ph)); r = s * .185; [(line(c, [(x + j * r * .5, y - s * .28 - b_), (x + j * r * .6, y - s * .07 - max(0, j * math.sin(ph)) * s * .07)], s * .115, INK), line(c, [(x + j * r * .5, y - s * .28 - b_), (x + j * r * .6, y - s * .07 - max(0, j * math.sin(ph)) * s * .07)], s * .066, rgb('3A3F70')), foot29(c, x + j * r * .62, y - s * .025 - max(0, j * math.sin(ph)) * s * .07, s * .068, 0, 1, j, front=True)) for j in (-1, 1)]
        c.save(); c.rectangle(x - s, y - 2 * s, 2 * s, 2 * s - s * .26 - b_); c.clip(); bust(c, x, y - s * .74 - b_, r, t, mood='tired' if u < on(sun, 3) else 'happy', look=(0, -.1), blink=1 if on(sun, 2) < u < on(sun, 2) + .14 else 0, hands=((-1.12, 3.0 + .25 * math.sin(ph)), (1.12, 3.0 - .25 * math.sin(ph)))); c.restore(); line(c, [(x - r * 1.16, y - s * .262 - b_), (x + r * 1.16, y - s * .262 - b_)], r * .12, INK); rays(c, x, y - s * .74, t, .16 * g, 14, SUN_L, 900) if g > .05 else None
    vignette(c, .14)
def s_long(c, t, u, d):
    """Along the poles, all of them."""
    SUNNY[0] = 1.0; k = ease(clamp(u / d))
    with Cam(c, lerp(1.04, 1.0, k), 540, 960): long29(c, t, lerp(.35, .80, k))
    vignette(c, .14)
def s_feet(c, t, u, d):
    """Barefoot."""
    SUNNY[0] = 1.0; P = TOD29['dawn']; ph = u * 5.6 + .2; k = u / d
    with Cam(c, lerp(1.0, 1.05, k), 540, 1000):
        sx = 420 * u; c.rectangle(-300, -300, W + 600, H + 800); lgrad(c, 0, 0, 0, H, ((0, 'FFE0BE'), (.5, 'F2BDB0'), (1, 'C39ABF'))); c.fill(); R = random.Random(4); [(c.new_path(), c.move_to(X - 90, y), c.curve_to(X - 30, y - 22, X + 30, y - 16, X + 90, y + 6), c.set_line_width(15), c.set_line_cap(cairo.LINE_CAP_ROUND), c.set_source_rgba(*(rgb('FFF4DC') if i % 2 else rgb('A87CA8')), .42), c.stroke()) for i, (X, y) in enumerate([((R.uniform(0, 1500) - sx) % 1500 - 200, R.uniform(280, 1900)) for _ in range(60)])]
        oval(c, 1250 - sx * .9, 1420, 330, 74); lgrad(c, 0, 1346, 0, 1494, ((0, 'FFF1CC'), (1, 'FFC49A'))); c.fill(); [(c.save(), c.translate(X - sx, y), c.scale(1, .5), print29(c, 0, 0, 330, math.pi / 2, j, P), c.restore()) for X, y, j in ((60, 1190, 1), (330, 1260, -1))]
        for j in (-1, 1):
            q = math.sin(ph + (0 if j > 0 else math.pi)); h = max(0, math.cos(ph + (0 if j > 0 else math.pi))); X, Y = 540 - 250 * q, 1160 - 190 * h - (34 if j < 0 else 0); kn = (560 + 40 * h - 60 * q, 330 - 60 * h); an = (X - 6, Y - 170); m = lambda v: (lerp(kn[0], an[0], v), lerp(kn[1], an[1], v)); sk = mix(MOON, GOLD, 1.0)
            an_ = (an, m(.4), sk if j > 0 else mix(sk, INK, .10)); line(c, [m(.4), an], 168, INK); line(c, [(kn[0] - 30, -260), kn, m(.52)], 262, INK); line(c, [(kn[0] - 30, -260), kn, m(.52)], 204, rgb('3A3F70') if j > 0 else rgb('2E3260')); a_ = math.atan2(an[1] - kn[1], an[0] - kn[0]) - math.pi / 2; c.save(); c.translate(*m(.60)); c.rotate(a_); rr(c, -138, -44, 276, 88, 34); fill_stroke(c, rgb('5A62A6') if j > 0 else rgb('4A5290'), 26); c.restore(); fr_ = .35 * h * (1 if q > 0 else -.6); foot29(c, X, Y, 205, fr_, 1, 1, wig=t if h > .2 else 0, col=an_[2]); line(c, [m(.78), (X - 6 + 100 * fr_, Y - 96)], 118, an_[2])
    vignette(c, .12)
# ---------------- the last pole ----------------
def lastpole(c, t, P, him=None, pair=True): seaview29(c, t, 'dawn', 1.0, None, box=1); dinghy29(c, 604, 1096, 200, -.17); firstpole(c, t, P, ('GONE OUT', 'BACK AT', '12:44 PM')); (pair29(c, 612, GY + 34, 176, 1, 1, t) if pair else None)
def s_pair(c, t, u, d):
    """The same pole. He was here fourteen hours ago, and there were no boots."""
    SUNNY[0] = 1.0; P = TOD29['dawn']; a = on(boots, 4) - .15; k = ease(clamp(u / (a + .15))); ph = t * 7 * (k < .99)
    with Cam(c, lerp(1.0, 1.05, ease(u / d)), 560, 1200): lastpole(c, t, P); him29(c, lerp(40, 236, k), GY, 640, t, 'bare', feet=walk29(ph, .13 * (1 - k * .5), .06) if k < .99 else ((-.09, 0), (.09, 0)), mood='tired' if k < .9 else 'calm', look=(.8, .1) if u < a else (.9, .9), blink=0)
    vignette(c, .14)
def s_notyours(c, t, u, d):
    """The same kind, and older. One of the laces is a red ribbon."""
    SUNNY[0] = 1.0; P = TOD29['dawn']; k = u / d
    with Cam(c, lerp(1.0, 1.08, ease(k)), 540, 960): putsky29(c, 'dawn', 200); putsand29(c, 'dawn', 200); bigpole29(c, 990, 1250, 210, P, -200); pair29(c, 440, 1240, 440, 1, 1, t); him29_head(c, 300, lerp(200, 470, ease(clamp(u / .35))), 178, t, look=(.5, .9), mood='calm', blink=1 if .55 < u < .66 else 0)
    vignette(c, .14)
def him29_head(c, x, y, r, t, **f): c.save(); c.translate(x, y); c.rotate(.42); line(c, [(-r * 1.4, -r * 1.9), (-r * .2, -r * .3)], r * 1.9, INK); line(c, [(-r * 1.4, -r * 1.9), (-r * .2, -r * .3)], r * 1.66, TEAL); head(c, 0, 0, r, halo=False, **f); c.restore()
def s_far(c, t, u, d):
    """His own. Somebody has moved in."""
    SUNNY[0] = 1.0; P = TOD29['dawn']; k = u / d; q = out_back(ramp(u, .28, .46), 1.6)
    with Cam(c, lerp(1.0, 1.10, ease(k)), 540, 960):
        putsky29(c, 'dawn'); putsand29(c, 'dawn'); beach29(c, t, P, on=0); y = 1170; mud29(c, t, P, y, 1, -200, W + 200)
        c.save(); c.rectangle(-300, -300, W + 600, y + 306); c.clip(); X, Y, S_ = 420, y + 100, 350; crabin29(c, X - S_ * .02, Y - S_ * 1.02, 150, t, q) if q > .02 else None; boot29(c, X, Y, S_, 1, 0, 1, -.10, 'yellow', 1, t); boot29(c, 780, y + 160, S_, 1, 0, 1, .22, 'yellow', 1, t); c.restore(); [(oval(c, x_, y + 3, 160, 18), fillc(c, fd('94707A', P['dark'], .2))) for x_ in (440, 812)]
    vignette(c, .14)
def s_try(c, t, u, d):
    """One, two."""
    SUNNY[0] = 1.0; P = TOD29['dawn']; a, b = on(end, 1) - .02, on(end, 3) + .16; q = [ease(ramp(u, a - .10, a + .20)), ease(ramp(u, b - .06, b + .20))]
    with Cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 960, dy=lm(u, a + .2, 14, 10) + lm(u, b + .2, 14, 10)):
        putsky29(c, 'dawn', 200); putsand29(c, 'dawn', 200); bigpole29(c, 1030, 1250, 190, P, -200)
        for i, (x, y) in enumerate(((290, 1236), (680, 1250))):
            S_ = 440; e = q[i]; fy = lerp(y - S_ * 1.55, y - S_ * .62, e); X = x - S_ * .11; line(c, [(X, -260), (X, fy - 90)], 170, INK); line(c, [(X, -260), (X, fy - 90)], 122, rgb('3A3F70')); foot29(c, X + 4, fy, 128, lerp(.75, .5, e), 1, 1, wig=t if e < .3 else 0); boot29(c, x, y, S_, 1, 1, 1, .02 * math.sin(u * 40) * (0 < e < 1), 'ribbon' if i == 0 else 'yellow', 1, t)
            if e > .98: line(c, [(X, -260), (X, y - S_ * 1.02)], 170, INK); line(c, [(X, -260), (X, y - S_ * 1.02)], 122, rgb('3A3F70'))
    vignette(c, .14)
def s_fit(c, t, u, d):
    """They fit. And somebody has walked on without them."""
    SUNNY[0] = 1.0; P = TOD29['dawn']; a = on(end, 4); g = ease(ramp(u, a + .34, a + .60))
    with Cam(c, lerp(1.05, 1.0, ease(u / d)), 540, 1000):
        lastpole(c, t, P, pair=False); [(c.save(), c.translate(x, y), c.scale(1, .5), print29(c, 0, 0, z, r_, (-1) ** i, dict(P, dark='3A2A6E'), 1.7), c.restore()) for i, (x, y, z, r_) in enumerate(((470, 1592, 150, 1.10), (606, 1662, 156, 1.20), (748, 1620, 158, 1.30), (892, 1690, 162, 1.38), (1040, 1646, 164, 1.45)))]
        h = 14 * math.sin(math.pi * ramp(u, a - .06, a + .14)); him29(c, 236, GY - h, 640, t, 'old', feet=((-.09, 0), (.09, 0)), mood='calm', look=(lerp(.2, .9, g), lerp(.95, .60, g)), hands=((-.15, .19), (.15, .19)), blink=1 if a + .16 < u < a + .26 else 0)
    vignette(c, .14)

SHOTS = [(0, s_left), (hook.at(5) - .10, s_walkout), (call.t0 - .06, s_find), (call.at(2) - .08, s_mile), (call.at(9) - .10, s_shell), (ways.t0 - .05, s_ways), (light.t0 - .08, s_light), (pick.t0 - .05, s_pick), (pick.words[4][2] + .05, s_mudstep), (title.t0 - .10, s_title), (mud.t0 - .05, s_pull), (sit.t0 - .05, s_sit), (sit.at(13) - .08, s_out),
         (low.t0 - .05, s_watch), (low.at(6) - .10, s_face), (low.at(13) - .10, s_map), (low.at(19) - .12, s_behind), (wade.t0 - .05, s_river), (wade.at(10) - .08, s_dont), (back.t0 - .05, s_run), (back.at(5) - .08, s_ladder), (back.at(11) - .08, s_wall), (sig.t0 - .05, s_phone), (sig.at(5) - .08, s_wait),
         (up.t0 - .05, s_up), (up.at(10) - .14, s_stop), (down.t0 - .05, s_down), (sun.t0 - .05, s_sun), (sun.at(9) - .08, s_long), (sun.at(12) - .14, s_feet), (boots.t0 - .05, s_pair), (boots.at(9) - .10, s_notyours), (boots.at(12) - .08, s_far), (end.t0 - .06, s_try), (end.at(4) - .22, s_fit)]
START = {f.__name__: a for a, f in SHOTS}; STARTS = [a for a, _ in SHOTS] + [TOTAL]
DAY = {'s_sun', 's_long', 's_feet', 's_pair', 's_notyours', 's_far', 's_try', 's_fit'}; NOCLOCK = {'s_title'}
def draw(c, t):
    c.set_source_rgb(*rgb('0B0E2A')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; nm = f.__name__; _now[0] = nm; SUNNY[0] = 0.0
    c.save(); f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i]); c.restore(); SUNNY[0] = 0.0
    if nm not in NOCLOCK: night_clock(c, CLOCK(t), M0, M1, pulse=.5 + .5 * math.sin(t * 5) if nm in DAY else 0)
    draw_caption(c, CH, t, CAP_Y)
if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2)); m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet': P_ = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P_ * 10:P_ * 10 + 10], f'out/ep29_s{P_}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'words': [print(k, [(i, w[0]) for i, w in enumerate(L[k].words)]) for k, _, _ in PLAN]
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
