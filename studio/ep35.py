"""Episode 35. A rattlesnake bites him six miles from the road, and he makes the wrong choice: he puts it in his backpack, to show it to the doctor. His phone is in there, too. Then the backpack starts to talk, and everything it says about snakebites is right. He thinks it is the snake. A long stick with a red ribbon leans on a rock, and he puts it right: stay back, open the bag, let it go. The snake leaves without a word, and the backpack goes on talking. Facts: facts_ep35.md
python3 ep35.py sheet 0.. | at out.jpg 1.2 3 | big out.jpg 1.2 | render out.mp4 a b | shots"""
import sys
from assets_rattle import *
from follow import night_tag, follow_button

NIGHT = 35
PLAN = [('hook', .10, .25), ('why', .05, .40), ('title', .38, .42), ('walk', .10, .25), ('v1', .20, .30), ('t1', .15, .30), ('v2', .10, .25), ('t2', .05, .35), ('v3', .10, .30), ('t3', .05, .40), ('v4', 1.45, .35), ('t4', .60, .35), ('go', .10, .45), ('bye', .35, .55), ('v5', .40, .35), ('how', .20, 1.30), ('sun', .15, .35), ('end', .20, 1.50)]
L, TOTAL = timeline('ep35', PLAN); TOTAL = round(TOTAL * 30) / 30; SAY['bag'] = SAY['phone'] = SAY['dispatcher']; SAY['soft'] = SAY['narrator']; CH = [ch for ch in caption_chunks(L) if ch['key'] != 'title']
hook, why, title, walk, v1, t1, v2, t2, v3, t3, v4, t4, go, bye, v5, how, sun, end = [L[k] for k, _, _ in PLAN]
def cut_(key, at): ch = [q for q in CH if q['key'] == key][-1]; ch['t1'] = min(ch['t1'], at)
M0, M1 = 1138, 1841      # 6:58 PM, 6:41 AM
CLOCK = clock([(0, 1138), (hook.t1, 1139), (why.t0, 1143), (why.t1, 1145), (walk.t0 - .2, 1161), (walk.t1, 1178.5), (v1.t0 - .1801, 1179.5), (v1.t0 - .18, 1180), (v1.t1 + .1, 1180.9), (t1.t0 - .02, 1181), (t1.t1, 1181.9), (v2.t0 - .06, 1182), (t2.at(1) + .1, 1183.5), (t2.at(2), 1184), (t2.at(5) - .1, 1242), (v3.t0, 1243), (v3.t1, 1244), (t3.t0, 1246), (t3.t1 + .3199, 1247), (t3.t1 + .32, 1271), (v4.t1, 1272), (t4.t0, 1273), (t4.t1, 1275), (go.t0, 1276), (go.t1, 1283), (bye.t1, 1284), (v5.t1, 1284.9), (how.t0, 1285), (how.at(6) - .0801, 1285.9), (how.at(6) - .08, 1180), (how.at(11) - .0801, 1180.9), (how.at(11) - .08, 1286), (how.t1 + .0999, 1287), (how.t1 + .10, 1300), (sun.t0 - .1001, 1301), (sun.t0 - .10, 1841), (end.t0, 1845), (TOTAL, 1847)])
START = {}; _now = ['']
def on(l, i): return l.at(i) - START[_now[0]]
def here(x): return x - START[_now[0]]
def lm(t, a, b, k=1.0): return k * math.exp(-(t - a) * b) if t > a else 0
def quake(u, a=9, f=61): return a * math.sin(u * f), a * .7 * math.sin(u * f * .83 + 1)
def cam(c, z, x, y, dx=0, dy=0, rot=0): return Cam(c, z, x, y, dx, dy, rot)
def blink_(u, *ts): return 1.0 if any(a < u < a + .11 for a in ts) else 0.0
def mouth_(o, t): return talk_amt(o, t)

# ---------------- him, with the bag and the hand ----------------
def him35(c, x, y, s, t, f=1, k=0.0, bite=None, other=None, pack=True, gap=.85, eyes=1.0, elook=(0, 0), elid=.40, eblink=0.0, glow_=0.0, rattle=0.0, lean=0.0, crouch=0.0, hop=0.0, feet=None, holes=1.0, wob=0.0, mr=.050, sh_=True, **face):
    """Him from the side. bite, other: where his right and his left hand are, from the shoulder, in heights. The right one is the one that was bitten; seen from his right side (f 1) it is the arm in front."""
    if sh_: oval(c, x, y + s * .012, s * .20, s * .024); fillc(c, (.04, .02, .08), .32)
    hip = (x - lean * s * .10, y - s * (.32 - crouch * .16)); sh = (hip[0] + math.sin(lean) * s * .24, hip[1] - math.cos(lean) * s * .24); bite = bite or (.16 * f, .18); other = other or (-.13 * f, .19); a = (sh[0], sh[1] + s * .045); h = (sh[0] + bite[0] * s, sh[1] + bite[1] * s); e = joint(*a, *h, s * .13, s * .13, f); d = math.atan2(h[1] - e[1], h[0] - e[0]) + math.pi / 2; ball = lambda: balloon35(c, h[0], h[1], s * mr * .82, k, d, t, 1.0, holes, thumb=-f, wob=wob); w = s * .050
    if pack: sidepack35(c, x, y, s, f, lean, t, gap, eyes, elook, elid, eblink, glow_, 1.0, crouch, hop, rattle)
    if f < 0: line(c, [a, e, h], w * 1.75, INK); line(c, [a, e, h], w * .98, TEAL); ball()
    r = heropack(c, x, y, s, t, 0, f, 1.0, pack=False, lean=lean, crouch=crouch, feet=feet, hands=((other, bite) if f > 0 else ((0.0, .14), other)), **face)
    if f > 0: ball()
    r['hand'] = h; return r
def step35(ph, st=.13, up=.07): return ((st * math.cos(ph), -up * max(0, math.sin(ph))), (-st * math.cos(ph), -up * max(0, -math.sin(ph))))
def dogs35(c, t, P, L_, dx=0.0, back=False, **k): [pdog35(c, x + dx, y, s, t + i, up, look, P['lit'], P, **k) for i, (x, y, s, up, look) in enumerate(L_)]

# ---------------- sunset ----------------
def s_bite(c, t, u, d):
    """The first picture: somebody did not look where he put his hand."""
    P = TD35['sunset']; q = on(hook, 4); off = ease(ramp(u, q - .10, q + .16)); j = (1 - off); sx, sy = quake(u, 7 * j + 3, 55); hx, hy, r = 742 + sx * .5, 716 + sy, 176; mx, my = lerp(520, 470, off), lerp(872, 640, out_cubic(off))
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 500, 860, *quake(u, 5 * lm(u, 0, 3), 47)):
        land35(c, 'sunset', -60, -150); glow(c, 260, 880, 620, rgb('FFE9A8'), .75); bust(c, hx, hy, r, t, hands=(None, None), mood='shock', look=(-1, .55 if off < .5 else -.3), halo=False, tilt=-.05 + .03 * math.sin(u * 31) * j)
        nk = (lerp(300, 262, off), lerp(890, 905, off)); hl = 250; rot = lerp(-.02, -.16, off); op = lerp(.52, 0, off)
        rim35(c, t, 1010, P); snake35(c, curve35((250, 1180), (360, 1120, 150, 1010, nk[0] + 6, nk[1] + 6)), 62, 1.0, taper=0, neck=.35, rings=0)
        if off < .5: shead35(c, *nk, hl, rot, 1, t, op, 0, .4, .30, 0, 1.0, 1.0, 'low')
        a = (hx - r * .80, hy + r * 1.70); w = (lerp(606, 566, off), lerp(902, 806, off)); arm35(c, a, w, r, 1, 1.0, .16, math.atan2(my - w[1], mx - w[0]) + math.pi / 2, t, holes=off > .3, e=(lerp(690, 640, off), lerp(1000, 1000, off)), thumb=1)
        shead35(c, *nk, hl, rot, 1, t, op, ramp(u, q + .30, q + .42) * (.5 + .5 * math.sin(u * 12)), .4 if off < .5 else .9, .30, blink_(u, q + .55), 1.0, 1.0, 'top' if off < .5 else 'all')
        coil35(c, 282, 1290, 420, t, 1.0, 1.0, 0, 1, None, tside=-1); oval(c, 954, 1012, 62, 46, .1); fill_stroke(c, EMBER, 19, INK); [line(c, [(920 + 30 * i, 1000), (916 + 31 * i, 1036)], 8, mix(EMBER, INK, .5)) for i in range(3)]
        if off > .02: [line(c, [(540 + math.cos(b) * 84, 742 + math.sin(b) * 84), (540 + math.cos(b) * (84 + 66 * off), 742 + math.sin(b) * (84 + 66 * off))], 10, SUN, clamp(1.6 - (u - q) * 2.8)) for b in (-2.95, -2.45, -1.95, -1.45)]
    vignette(c, .30, (.2, .05, .1))
def s_pack(c, t, u, d):
    """As if it were a sandwich."""
    P = TD35['sunset']; q = on(hook, 11); up = out_back(ramp(u, 0, .16), 1.2) * (1 - ease(ramp(u, q - .28, q - .06))); push = ease(ramp(u, q - .40, q - .22)) * (1 - ease(ramp(u, q + .02, q + .22))); zp = ease(ramp(u, q - .04, q + .34)); s = 700; py = 1440; zy = py - .63 * s; sq = .7 * push
    with cam(c, lerp(1.04, 1.10, ease(u / d)), 540, 900, *quake(u, 6 * push + 7 * lm(u, q + .30, 9), 57)):
        land35(c, 'sunset', 90, -190); glow(c, 900, 820, 620, rgb('FFE9A8'), .6); bust(c, 540, 590, 168, t, hands=(None, None), mood='cross' if push > .3 else 'calm', look=(0, 1), halo=False, tilt=.05 * push)
        rim35(c, t, 1400, P); ow = lerp(1.0, .80, zp); gp = lerp(1.35, .72, zp); hy = lerp(120, -78, up) + 60 * push
        pk = lambda pop=None, eyes=0.0, bl=0.0: pack35(c, 540, py, s, t, gp, eyes, (0, .2), .30, bl, .3, 0, 1.0, 0, sq, 1, 1, None, True, ow, pop)
        g = max(push, zp); h2 = (lerp(lerp(842, 560, push), 540 + ow * .355 * s + 34, zp), lerp(lerp(1010, zy + hy - 120, push), zy + 66, zp)); e1, e2 = (176, 1150), (lerp(930, 900, g), lerp(1150, 1010, g)); a1, a2 = (540 - 150, 590 + 168 * 1.75), (540 + 150, 590 + 168 * 1.75)
        for A_, E2 in ((a1, e1), (a2, e2)): line(c, [A_, E2], 168 * .60, INK); line(c, [A_, E2], 168 * .40, TEAL)
        if up > .03: pk(lambda c_: sface35(c_, 0, hy, 280, t, (0, .1) if u < q - .40 else (0, -1), .46 if u < q - .4 else .1, 0, 1.0, .5 if u < q - .4 else -.6, .8 * (.12 < u < q - .45), sq=1.2 * push))
        else: pk(None, 1.0, blink_(u, q + .52))
        arm35(c, e1, (296, 1112), 168, -1, 1.0, .16, 1.0, t, thumb=-1, e=(236, 1132)); sleeve(c, e2, h2, 168, 1)
        if zp > .02 and u < q + .6: soundword(c, 'ZZZIP', 806, 540, 112, PAPER, u - q + .02, .72, -10, -50, -.12)
    vignette(c, .30, (.2, .05, .1))
def clinic35(c, t, k=1.0):
    """How he thinks it will go."""
    c.rectangle(-200, 0, 1500, 1400); lgrad(c, 0, 330, 0, 900, ((0, 'D6F1F5'), (1, 'A4D6E2'))); c.fill(); c.rectangle(-200, 800, 1500, 600); fillc(c, 'E9E2EA'); line(c, [(-200, 800), (1300, 800)], 7, INK, .5); rr(c, 300, 420, 150, 118, 16); fill_stroke(c, PAPER, 9, INK); path(c, ('M', 375, 516), ('C', 316, 474, 330, 436, 356, 440), ('C', 368, 442, 374, 452, 375, 458), ('C', 376, 452, 382, 442, 394, 440), ('C', 420, 436, 434, 474, 375, 516), 'Z'); fillc(c, EMBER)
    w = .5 + .5 * math.sin(t * 9); coat35(c, 850, 1050, 620, 11, hands=((-.13 - .05 * w, -.02), (-.03 + .05 * w, -.02)), mood='happy', look=(-1, .2), facing=-1); heropack(c, 600, 905, 360, t, 1, 1, hands=((.06, -.02), (.20, -.02)), mood='happy', look=(1, 0)); coil35(c, 672, 716, 190, t, 1.0, 0, .8, 1, lambda c_, a, b: sface35(c_, a, b - 26, 118, t, (0, 0), .52, 0, 1.0, .6, mouth=-1), tail=True)
def s_doctor(c, t, u, d):
    """How he thinks it will go, and how it goes."""
    q = on(why, 6); no = ramp(u, q, q + .12); P = TD35['sunset']; o = ease(ramp(u, q + .10, q + .34)); ph = t * 5.2
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 900, *quake(u, 14 * lm(u, q, 8), 53)):
        land35(c, 'sunset', -120 - 40 * u, 60); him35(c, 290, 1530, 740, t, 1, .20, (.17, .12), (-.10, .17), gap=lerp(.30, 1.0, o), elook=(1, -.3), elid=lerp(.7, .25, o), rattle=.8 * (u > q), feet=step35(ph, .10, .05), mood='happy' if u < q + .06 else 'scared', look=(.8, -.6) if u < q + .06 else (-1, .1))
        bubble35(c, 640, 610, 720, 470, (330, 850), out_back(ramp(u, .02, .24), 1.3), lambda c_: clinic35(c_, t), bad=no); cross_(c, 640, 610, 164, u - q)
        tufts35(c, t, 1640, P, n=26, s=90, seed=4)
    vignette(c, .28, (.2, .05, .1))
def s_inside(c, t, u, d):
    """She has found a place to lie."""
    q = on(why, 11); on_ = .16 + .84 * ease(ramp(u, q - .10, q + .06)); k = ease(ramp(u, .1, d)); lk = (0, 0) if u < q + .28 else (0, 1) if u < q + 1.05 else (0, 0)
    with cam(c, lerp(1.02, 1.20, k), 540, lerp(900, 1040, k), *quake(u, 3 + 6 * lm(u, 0, 6), 40)):
        land35(c, 'sunset', 0, -100); c.rectangle(-300, -300, W + 600, H + 600); fillc(c, (.12, .04, .16), .45); inside35(c, t, 540, 1282, 970, on_, '', lk, .42 if lk[1] < .5 else .22, .6, blink_(u, .30), .5 * (u < .5), .25 * (u < .5), .9 * (q + 1.10 < u), 0)
        if u > q - .05: [line(c, [(540 + g * 330, 1070 + j * 34), (540 + g * (330 + 64), 1070 + j * 58)], 11, SUN, clamp(1.6 - (u - q) * 1.3)) for g in (-1, 1) for j in (-1, 0, 1)]
    vignette(c, .36)
def s_title(c, t, u, d):
    """Six miles look like this."""
    k = ease(u / d)
    with cam(c, lerp(1.0, 1.06, k), 540, 1100):
        land35(c, 'sunset', 0, 80, tod2='dusk', k=.75 * k); glow(c, 520, 1090, 520, rgb('FFE9A8'), .7 * (1 - .6 * k)); P = TD35['sunset']; dogs35(c, t, P, ((150, 1330, 92, 1, (1, 0)), (890, 1316, 84, 1, (-1, 0)), (980, 1420, 126, 1, (-1, -.2)), (90, 1470, 140, ramp(u, .5, .7), (1, -.3)))); x = lerp(440, 640, u / d); him35(c, x, 1366, 250, t, 1, .2, (.17, .14), gap=1.0, elook=(-1, 0), feet=step35(t * 7), mr=.06)
        tufts35(c, t, 1620, P, n=30, s=100, seed=2)
    kd = ease(ramp(u, .02, .20)); c.rectangle(0, 0, W, 980); lgrad(c, 0, 0, 0, 980, ((0, (.10, .03, .16), .82 * kd), (.7, (.10, .03, .16), .60 * kd), (1, (.10, .03, .16), 0))); c.fill(); (title_words(c, u - .10, 640) if u > .10 else None); vignette(c, .34, (.12, .03, .12))
def s_miles(c, t, u, d):
    """Somebody has measured it."""
    q = on(walk, 1); k = out_back(ramp(u, q - .16, q + .08), 1.5); P = TD35['dusk']
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 560, 900):
        land35(c, 'dusk', -60, 0); dogs35(c, t, P, ((470, 1290, 96, 1, (1, 0)), (950, 1360, 120, 1, (-1, 0)))); pdog35(c, 690, 664, 170, t, 1.0, (-1, .5), 1.0, P, hole=False, talk=.8 * (u > q + .1) * abs(math.sin(u * 15))); post35(c, 690, 1500, 850, 1.0, k=lerp(.86, 1, k)); him35(c, 268, 1470, 660, t, 1, .24, (.12, .20), gap=.95, elook=(1, 0) if u < 1.0 else (-1, 0), eblink=blink_(u, .8), mood='sad', look=(1, -.6)); tufts35(c, t, 1610, P, n=24, s=90, seed=6)
    vignette(c, .36)
def track35(c, t, u, X, tod='dusk'):
    P = TD35[tod]; land35(c, tod, -(X * .10) % 240 - 120, 0); return P
def s_run(c, t, u, d):
    """Fast."""
    X = 1150 * u; ph = t * 17; P = track35(c, t, u, 380 + X); b = abs(math.sin(ph))
    with cam(c, lerp(1.04, 1.10, ease(u / d)), 540, 1000, 0, 8 * b):
        for i, (x0, y) in enumerate(((260, 1290), (700, 1270), (1180, 1300), (1660, 1280), (2050, 1290))): x = x0 - X; pdog35(c, x, y, 118, t, clamp((x - 640) / 160 + .0), (-1, 0), P['lit'], P, alarm=1, talk=.8)
        tufts35(c, t, 1330, P, -200, 1300, 30, 60, 3); him35(c, 520, 1430, 700, t, 1, .24, (.18, .04 + .04 * math.sin(ph)), (.10, .02 - .04 * math.sin(ph)), gap=1.0, elook=(0, 0), elid=0, rattle=1, hop=.02 * b, lean=.20, feet=((.19 * math.cos(ph), -.13 * max(0, math.sin(ph))), (-.19 * math.cos(ph), -.13 * max(0, -math.sin(ph)))), mood='scared', look=(1, 0))
        R = random.Random(int(t * 12)); [line(c, [(x, y), (x + 210, y)], 7, PAPER, .35) for x, y in [(R.uniform(-100, 900), R.uniform(700, 1500)) for _ in range(9)]]; [(c.new_path(), c.arc(360 - 90 * v - 20 * i, 1436 - 30 * v, 18 + 40 * v, 0, 7), fillc(c, P['ground'][0], .6 * (1 - v))) for i in range(3) for v in [(u * 3 + i * .33) % 1]]
    q = on(walk, 9); [soundword(c, 'TSSSS', x, y, 118, SUN, u - a, .9, -150, -60, r_) for a, x, y, r_ in ((.04, 330, 800, -.10), (q - .10, 420, 560, -.05), (q + .26, 300, 700, -.14))]; vignette(c, .36)
def s_slow(c, t, u, d):
    """Slowly, on tiptoe. Not a sound."""
    X = 90 * u; ph = t * 4.2; P = track35(c, t, u, 1700 + X); q = on(walk, 13)
    with cam(c, lerp(1.04, 1.09, ease(u / d)), 540, 1000):
        for i, (x0, y) in enumerate(((190, 1290), (840, 1270), (1010, 1330))): pdog35(c, x0 - X, y, 118, t + i, ease(ramp(u, .35 + .16 * i, .65 + .16 * i)), (-1 if x0 > 500 else 1, 0), P['lit'], P)
        tufts35(c, t, 1330, P, -200, 1300, 30, 60, 3); f = step35(ph, .10, .10); him35(c, 520, 1430, 700, t, 1, .24, (.15, .06), (-.02, .06), gap=.95, elook=(-.8, 0) if u < q else (1, 0), elid=.44, eblink=blink_(u, q + .15), feet=f, crouch=.10, mood='scared', look=(-1, .1))
    vignette(c, .36)
# ---------------- 7:40 ----------------
def s_sir(c, t, u, d):
    """Nobody else is here."""
    a = mouth_(v1, t); q = here(v1.t0); fr = u > q + .12; P = TD35['dusk']
    with cam(c, lerp(1.0, 1.09, ease(u / d)), 560, 860):
        land35(c, 'dusk', 100, -120, tod2='night', k=.25); hx, hy, r = 330, 800, 176; bust(c, hx, hy, r, t, hands=(None, None), mood='calm' if not fr else 'shock', look=(0, 0) if u < q + .30 else (1, .55), halo=False, blink=blink_(u, q + .55) if fr else 0); arm35(c, (hx - r * .82, hy + r * 1.75), (120, 1330), r, 1, 1.0, .3, 2.9, t, thumb=-1)
        pack35(c, 752, 1540, 740, t, .34 + .62 * a, 1.0, (-1, -.35), .34, blink_(u, .16), .2, .45 + .55 * a, 1.0, .05 + .012 * math.sin(u * 30) * a, ow=.80); path(c, ('M', 592, 900), ('C', 510, 980, 470, 1130, 470, 1450)); c.set_source_rgb(*INK); c.set_line_width(62); c.stroke_preserve(); c.set_source_rgb(*rgb(PKD)); c.set_line_width(38); c.stroke()
        fore35(c, t, 1560, P, 3)
    vignette(c, .40)
def stage35(c, t, tod='dusk', tod2=None, k=0.0, dy=0): P = TD35[tod2 if k > .5 else tod]; land35(c, tod, 60, dy, tod2=tod2, k=k); return P
def s_talks(c, t, u, d):
    """He has put it on a stone, to be able to look it in the eye."""
    q = on(t1, 1); k = out_back(ramp(u, q - .06, q + .16), 1.5)
    with cam(c, lerp(1.02, 1.10, ease(u / d)), 560, 960):
        P = stage35(c, t, 'dusk', 'night', .35); slab35(c, 790, 1440, 560, 170, P, 2); pack35(c, 790, 1455, 560, t, .74, 1.0, (-1, -.15), .42, blink_(u, .9), .6, .45, 1.0); him35(c, 262, 1540, 780, t, 1, .32, (.20, .02), (-.10, .17), pack=False, lean=.16 * k, mood='shock', look=(1, .15)); tufts35(c, t, 1680, P, n=24, s=100, seed=3)
    vignette(c, .40)
def s_know(c, t, u, d):
    """It does."""
    q = on(t1, 5); aw = ease(ramp(u, q + .16, q + .34)); lk = (-.9, .75) if aw < .5 else (.9, -.7); up = out_back(ramp(u, .02, .24), 1.2)
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 860):
        c.rectangle(-200, -200, W + 400, H + 400); fillc(c, PK); pack35(c, 540, 2270, 2350, t, .92, 1.0, lk, .16 if aw < .5 else .34, blink_(u, .18, q + .30), -.3 if aw < .5 else -.7, .30, 1.0, straps=False, ribbon=0, ow=1.0); y_ = lerp(1640, 1236, up); line(c, [(250, y_ + 80), (190, 2400)], 190, INK); line(c, [(250, y_ + 80), (190, 2400)], 142, TEAL); balloon35(c, 250, y_, 112, .22, .10 + .02 * math.sin(u * 5), t, 1.0, 1, thumb=-1)
    vignette(c, .34, (.2, .1, .02))
def s_watch(c, t, u, d):
    """Before it gets too tight. And the only ring he has."""
    P = TD35['dusk']; q1, q2 = on(v2, 3), on(v2, 6); m = ease(ramp(u, q1 - .16, q1 + .34)); k2 = ease(ramp(u, q2 - .42, q2 + .06)); away = ease(ramp(u, q1 + .42, q1 + .70)); wx, wy = lerp(300, 742, m), lerp(1032, 690, m)
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 860):
        table35(c, P); c.rectangle(-300, -300, W + 600, H + 600); fillc(c, (.12, .06, .26), .18); a, h = (-160, 1290), (440, 960); line(c, [a, h], 190, INK); line(c, [a, h], 146, TEAL); balloon35(c, h[0], h[1], 108, .20 + .02 * math.sin(u * 5), 1.07, t, 1.0, 1, thumb=-1)
        if u > q1 + .30: oval(c, wx + 10, wy + 16, 110, 130, .2); fillc(c, (.05, .02, .1), .30)
        watch14(c, wx, wy, 178, lerp(1.07, .20, m), '7:42'); hx, hy = lerp(lerp(1180, 372, ease(ramp(u, 0, q1 - .16))), 0, 0), 0
        g = ease(ramp(u, .02, q1 - .14)); gx, gy = (lerp(1200, 420, g), lerp(1240, 1120, g)) if m < .01 else (lerp(wx + 116, 1300, away), lerp(wy + 84, 980, away)); (sleeve(c, (gx + 480, gy + 330), (gx, gy), 250, 1)) if away < .99 else None
        if k2 > .01: kx, ky = lerp(1230, 742, k2), lerp(1300, 1090, k2); ab = ease(ramp(u, q2 + .30, q2 + .58)); keys35(c, kx, ky - 60, 300, .25 + .5 * (1 - k2) + .10 * math.sin(u * 18) * (1 - ease(ramp(u, q2 + .1, q2 + .4)))); (sleeve(c, (lerp(kx, 1400, ab) + 560, ky + 330), (lerp(kx + 120, 1400, ab), ky - 100 + 60 * ab), 250, 1)) if ab < .99 else None
        tick_(c, 930, 560, 58, u - q1 - .52); tick_(c, 930, 960, 58, u - q2 - .22)
    vignette(c, .36)
def s_balloon(c, t, u, d):
    """An hour later."""
    q0, q1, q2 = on(t2, 2), on(t2, 6), on(t2, 9); nk = ease(ramp(u, q0, q0 + .75)); k = .20 + .16 * ease(ramp(u, q0 + .15, q0 + .45)) + .18 * ease(ramp(u, q0 + .62, q0 + .90)) + .46 * out_back(ramp(u, q2 - .10, q2 + .30), 2.2); fl = ease(ramp(u, q2 + .02, q2 + .45)); up = 70 * fl + 8 * math.sin(u * 5) * fl; ar = ease(ramp(u, q0 + .1, q1 + .2)); nod = .10 * math.sin(clamp(u / .5) * math.pi * 2)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 920):
        P = stage35(c, t, 'dusk', 'night', nk); slab35(c, 852, 1500, 420, 130, P, 2); pack35(c, 850, 1512, 430, t, .72, 1.0, (-1, lerp(0, -1, ar)), lerp(.44, .05, fl), blink_(u, .35, 1.7), lerp(.5, -1, fl), .45, lerp(1, .9, nk)); watch14(c, 700, 1490, 58, .5, '8:42' if u > q0 + .7 else '7:42')
        f = ((-.05, .02 * math.sin(u * 9) * fl), (.07, .03 * math.cos(u * 8) * fl)) if fl > .05 else None; him35(c, 330, 1560 - up, 760, t, 1, k, (lerp(.17, .235, ar), lerp(.10, -.30, ar)), (-.12, .18), pack=False, feet=f, mood='calm' if u < q1 - .2 else 'scared' if u < q2 else 'shock', look=(1, -.8 * ar), tilt=nod * (u < .5), wob=1.0, sh_=False, mr=.078); oval(c, 330, 1570, 150 - 40 * fl, 18); fillc(c, (.03, .02, .08), .34)
    vignette(c, .40)
# ---------------- four times no ----------------
def ask35(c, t, u, d, item, cross, mood='calm', q=0.1, ka=.95, words=None, arm=True, look=(1, -.2)):
    """He holds something up. The bag says no."""
    a = mouth_(v3, t); P = TD35['night']
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 900, *quake(u, 10 * lm(u, q, 9), 55)):
        land35(c, 'night', -80, 60); slab35(c, 830, 1520, 480, 150, P, 2); pack35(c, 830, 1532, 520, t, .30 + .66 * a, 1.0, (-1, -.8), .30, blink_(u, .5), .7, .45 + .5 * a, .92); hx, hy, r = 330, 930, 150; bust(c, hx, hy, r, t, hands=(None, None), mood=mood if u < q + .10 else 'sad', look=look if u < q + .1 else (.8, .6), halo=False, tilt=-.04); wob = 10 * math.sin(u * 4); arm35(c, (hx - r * .82, hy + r * 1.75), (128, 1010 + wob), r, 1, 1.0, ka, -.10 + .05 * math.sin(u * 4), t, wob=1, thumb=-1, e=(118, 1240)); item(c, hx, hy, r); fore35(c, t, 1600, P, 5)
    (cross_(c, *cross, u - q) if cross else None); vignette(c, .42)
def s_cut(c, t, u, d):
    q = on(v3, 1) + .10; dn = 260 * ease(ramp(u, q + .30, d + .1)); ask35(c, t, u, d, lambda c_, x, y, r: (knife35(c_, 640, 720 + dn, 330, .20), sleeve(c_, (x + r * .82, y + r * 1.75), (622, 850 + dn), r, 1)), (660, 640, 104), 'calm', q)
def s_ice(c, t, u, d):
    q = on(v3, 4) + .06; dn = 260 * ease(ramp(u, q + .34, d + .1)); ask35(c, t, u, d, lambda c_, x, y, r: (ice35(c_, 652, 690 + dn, 270, .05, 1, t), sleeve(c_, (x + r * .82, y + r * 1.75), (640, 850 + dn), r, 1)), (652, 690, 118), 'happy', q)
def s_tie(c, t, u, d):
    """It is a good ribbon. Not for this."""
    q = on(v3, 8); w = 9 * math.sin(u * 14)
    def it(c_, x, y, r):
        for ww, col in ((40, INK), (24, RIB)): line(c_, [(118 - 36, 1062), (128 + 4, 1080), (118 + 52, 1062)], ww, col); path(c_, ('M', 170, 1064), ('C', 330, 1290 + w, 540, 1190 - w, 640, 800)); c_.set_line_cap(cairo.LINE_CAP_ROUND); c_.set_source_rgb(*(INK if ww == 40 else RIB)); c_.set_line_width(ww); c_.stroke(); path(c_, ('M', 640, 800), ('C', 740, 780, 730, 960 + w, 800, 940)); c_.set_source_rgb(*(INK if ww == 40 else RIB)); c_.set_line_width(ww); c_.stroke()
        sleeve(c_, (x + r * .82, y + r * 1.75), (640, 810), r, 1)
    ask35(c, t, u, d, it, (146, 1078, 100), 'cross', q, look=(-1, .4))
def s_norun(c, t, u, d):
    """The bag has the last word."""
    q = on(v3, 13); a = mouth_(v3, t); P = TD35['night']; go_ = ramp(u, .1, q - .05); st = 1 - ease(ramp(u, q, q + .14)); ph = 17 * min(u, q + .05); lean = lerp(.34, -.14, 1 - st) if u > q else .34; x = lerp(430, 560, go_)
    with cam(c, lerp(1.02, 1.07, ease(u / d)), 540, 960, *quake(u, 12 * lm(u, q, 9), 55)):
        land35(c, 'night', -140, -10); tufts35(c, t, 1330, P, n=26, s=60, seed=5); him35(c, x, 1250, 720, t, 1, .95, (.20, -.22), (.10, .04) if st > .5 else (-.10, .16), gap=.35 + .65 * a, elook=(1, 0), elid=.2, glow_=.45 + .5 * a, rattle=.7 * st, lean=lean, feet=((.19 * math.cos(ph), -.12 * max(0, math.sin(ph))), (-.19 * math.cos(ph), -.12 * max(0, -math.sin(ph)))) if st > .5 else ((-.10, 0), (.10, 0)), mood='cross' if st > .5 else 'shock', look=(1, 0) if st > .5 else (-1, .2), mr=.066, wob=1); [line(c, [(x - 330 - 40 * i, 900 + 110 * i), (x - 190 - 40 * i, 900 + 110 * i)], 9, PAPER, .5 * st) for i in range(3)]
        if u > q: [(c.new_path(), c.arc(x + 60 + 70 * v + 30 * i, 1256 - 24 * v, 16 + 34 * v, 0, 7), fillc(c, P['ground'][0], .8 * (1 - v))) for i in range(3) for v in [clamp((u - q) * 2.2 - .1 * i)]]
    cross_(c, 565, 1212, 92, u - q - .04); vignette(c, .42)
def s_lot(c, t, u, d):
    """One of the two is as surprised as he is."""
    q, q2 = on(t3, 3), on(t3, 8); lk = (0, 1) if u < q + .55 else (-1, -.2) if u < q2 - .1 else (0, .9) if u < q2 + .5 else (0, 0); pl = .30 + .20 * abs(math.sin(t * 5.2)); P = TD35['night']; nod = .06 * math.sin(max(0, u - q) * 7) * (q < u < q + 1.2)
    with cam(c, lerp(1.0, 1.08, ease(u / d)), 600, 920):
        land35(c, 'night', -40, 30); slab35(c, 740, 1500, 700, 190, P, 2); pack35(c, 742, 1518, 740, t, .84, 1.0, lk, .06 if lk[1] > .5 else .30, blink_(u, q + .52, q2 + .52), -.9 if lk[1] > .5 else -.4, pl + .25, .95); hx, hy, r = 236, 1010, 136; bust(c, hx, hy, r, t, hands=(None, None), mood='smug' if u > q else 'calm', look=(1, -.35), halo=False, tilt=nod); arm35(c, (hx - r * .82, hy + r * 1.75), (96, 1000 + 10 * math.sin(u * 3)), r, 1, 1.0, .95, .02 + .05 * math.sin(u * 3), t, wob=1, thumb=-1, e=(70, 1240)); sleeve(c, (hx + r * .82, hy + r * 1.75), (300, 1168), r, -1); fore35(c, t, 1620, P, 7)
    vignette(c, .42)
# ---------------- somebody hums ----------------
OWL = ((150, 1300, 150, .2), (356, 1236, 110, -.9), (756, 1240, 112, .7), (930, 1310, 156, -.3), (1010, 1210, 90, .9))
def s_hum(c, t, u, d):
    """Five owls, one direction."""
    P = TD35['night']
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 1060):
        land35(c, 'night', 0, 30); [owl35(c, x, y, s, t, lerp(a, -1, ease(ramp(u, .34 + .13 * i, .46 + .13 * i))), .92, blink_(u, .2 + .3 * i), P) for i, (x, y, s, a) in enumerate(OWL)]; slab35(c, 640, 1370, 200, 60, P, 2); pack35(c, 640, 1376, 230, t, .72, 1.0, (-1, 0) if u > .7 else (0, .5), .2, 0, 0, .55, .92); him35(c, 440, 1396, 300, t, 1, .95, (-.16, -.22), (.12, .14), pack=False, mood='calm', look=(1, 0) if u < .95 else (-1, 0), mr=.07, wob=1, feet=((-.06, 0), (.08, 0))); tufts35(c, t, 1640, P, n=30, s=100, seed=2)
    vignette(c, .48)
def s_who(c, t, u, d):
    """The bag hears it, too."""
    a = mouth_(v4, t); q = here(v4.t0); P = TD35['night']; bl = blink_(u, q + .52)
    with cam(c, lerp(1.0, 1.08, ease(u / d)), 560, 860):
        land35(c, 'night', 160, -60); slab35(c, 600, 1500, 760, 200, P, 2); pack35(c, 600, 1518, 780, t, .34 + .60 * a, 1.0, (-1, -.2), .05, bl, -1.0, .45 + .55 * a, .95, .0 + .01 * math.sin(u * 30) * a); ho = here(v4.t1) + .12; hb_ = max(0, math.sin(clamp((u - ho) / .20) * math.pi)) + 1.3 * max(0, math.sin(clamp((u - ho - .30) / .50) * math.pi)); owl35(c, 520, 748, 230, t, lerp(lerp(.6, -1, ease(ramp(u, .02, .16))), .15, ease(ramp(u, ho - .16, ho - .02))), .95, blink_(u, .9), P, hole=False, wide=1, bob=1.2 * hb_)
        hx, hy, r = 120, 1010, 130; bust(c, hx, hy, r, t, hands=(None, None), mood='scared', look=(-1, -.1), halo=False); fore35(c, t, 1640, P, 9)
    vignette(c, .46)
def s_nobody(c, t, u, d):
    """He looks, the owls look. (Nobody. But that stick was not there before.)"""
    P = TD35['night']; q = .52; lk = (-1, 0) if u < q else (1, 0)
    with cam(c, lerp(1.04, 1.10, ease(u / d)), 540, 820):
        land35(c, 'night', -130, -40); owl35(c, 130, 1216, 120, t, -1, .9, 0, P); owl35(c, 960, 1250, 140, t, -1 if u < .8 else 1, .9, 0, P); slab35(c, 866, 1062, 150, 60, P, 5); stick35(c, 806, 1100, 330, .16, .85, t, 1, 9); hx, hy, r = 500, 800, 178; bust(c, hx, hy, r, t, hands=(None, None), mood='scared', look=lk, halo=False, tilt=.05 * lk[0], blink=blink_(u, q - .06)); arm35(c, (hx - r * .82, hy + r * 1.75), (210, 940 + 10 * math.sin(u * 4)), r, 1, 1.0, .95, -.12, t, wob=1, thumb=-1, e=(236, 1220)); sleeve(c, (hx + r * .82, hy + r * 1.75), (hx + r * lerp(1.18, 1.34, ramp(u, q - .1, q)), hy - r * .40), r, 1); fore35(c, t, 1560, P, 11)
    vignette(c, .46)
def prints35(c, P, pts, s=60, a=.9): [print29(c, x, y, s * z, r_, 1 if i % 2 else -1, dict(dark='0E123A'), a) for i, (x, y, z, r_) in enumerate(pts)]
def s_stick(c, t, u, d):
    """It leans there as if somebody had just put it down."""
    P = TD35['night']; q = on(t4, 4)
    with cam(c, lerp(1.0, 1.10, ease(u / d)), 600, 960):
        land35(c, 'night', 40, -40); glow(c, 640, 1000, 560, rgb('9AA6F6'), .22); soft(c, 540, 1520, 900, 150, rgb('B4BDEC'), .42); prints35(c, P, [(-10, 1610, 1.15, 1.25), (92, 1530, 1.1, 1.2), (206, 1560, 1.05, 1.25), (312, 1476, 1.0, 1.2), (420, 1500, .95, 1.1), (500, 1430, .9, .7), (640, 1440, .9, 1.9), (744, 1500, .95, 1.95), (850, 1476, 1.0, 1.9), (956, 1546, 1.05, 1.95), (1064, 1530, 1.1, 1.9)], 92, 1.5); slab35(c, 690, 1130, 420, 190, P, 3); stick35(c, 470, 1318, 860, .235, .95, t, 1, 26, .9); owl35(c, 190, 1200, 130, t, .8, .9, blink_(u, .9), P); tufts35(c, t, 1760, P, n=30, s=110, seed=8)
    vignette(c, .46)
def s_long(c, t, u, d):
    """How long? He has to look up, and up."""
    P = TD35['night']; q = on(t4, 14); k = ease(ramp(u, .12, q + .02)); Y = lerp(0, 1180, k)
    c.save(); c.translate(0, Y); land35(c, 'night', 90, 60); c.rectangle(-200, -1700, W + 400, 1705 + 60); lgrad(c, 0, -1700, 0, 60, ((0, '02030E'), (1, '050818'))); c.fill(); R = random.Random(12); [(c.new_path(), c.arc(R.uniform(0, W), R.uniform(-1500, 40), 1.3 + 3 * R.random() ** 3, 0, 7), fillc(c, (1, 1, .96), R.uniform(.3, .95))) for _ in range(120)]
    him35(c, 330, 1440, 640, t, 1, .95, (-.20, .02), (.27, -.02), pack=False, mood='calm', look=(1, lerp(-.1, -1, k)), tilt=-.22 * k, mr=.066); stick35(c, 620, 1470, 2040, .03, .97, t, 1, 40, 1.0); r_ = (330 + 640 * .27, 1440 - 640 * .56 - 13); c.restore(); vignette(c, .44)
def ledge35(c, t, x, y, P, s=1.0): poly(c, [(x, y), (x + 420 * s, y - 10), (x + 460 * s, y + 420 * s), (x - 40 * s, y + 420 * s), (x - 16 * s, y + 150 * s), (x - 44 * s, y + 60 * s)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb(P['band'][1]), 9, INK); [line(c, [(x - 20 * s, y + v * s), (x + 440 * s, y + (v - 8) * s)], 13 * s, rgb(P['band'][j]), .9) for v, j in ((56, 2), (112, 4), (176, 6), (240, 3))]; line(c, [(x, y), (x + 420 * s, y - 10)], 12, rgb(P['band'][5]))
def right35(c, t, u, q):
    """How it should have gone."""
    P = TD35['sunset']; c.save(); c.translate(630, 600); c.scale(.60, .60); c.translate(-540, -960); land35(c, 'sunset', 60, -60); ledge35(c, t, 800, 1000, P, .9); coil35(c, 962, 1000, 260, t, 1.0, .0, .8, -1, lambda c_, a, b: sface35(c_, a, b - 40, 170, t, (-1, .1), .5, 0, 1.0, .5, mouth=.5), tside=1); r = heropack(c, 190, 1230, 460, t, 1, 1, hands=((-.14, .19), (.125, -.115)), mood='calm', look=(1, 0), talk=.7 * abs(math.sin(t * 11))); hd = r['head']; c.save(); c.translate(hd[0] + r['r'] * .98, hd[1] + r['r'] * .28); c.rotate(-.2); rr(c, -20, -56, 40, 112, 10); fill_stroke(c, rgb('CFF4FF'), 10, INK); c.restore(); pill(c, '911', 420, 780, 84, out_back(ramp(u, .40, .60), 1.7), INK, SUN); k = ease(ramp(u, .75, 1.1)); feet35(c, 250, 775, 1290, k, '6 FEET', 88); c.restore()
def s_should(c, t, u, d):
    """The same thought once more, without the mistake."""
    P = TD35['night']; q = on(go, 9)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 900):
        land35(c, 'night', -100, 60); stick35(c, 398, 1560, 1150, .03, .95, t, 1, 28, .8); him35(c, 235, 1520, 720, t, 1, .95, (-.18, -.02), (.21, .02), pack=False, mood='sad' if u < q else 'calm', look=(.8, -.6), mr=.066); bubble35(c, 630, 610, 740, 490, (330, 880), out_back(ramp(u, .02, .24), 1.3), lambda c_: right35(c_, t, u, q)); tick_(c, 916, 800, 80, u - q - .05); tufts35(c, t, 1680, P, n=26, s=100, seed=4)
    vignette(c, .42)
def s_back(c, t, u, d):
    """Six feet are a long way when one holds a stick."""
    P = TD35['night']; q0, q1 = on(go, 12), on(go, 14); op = ease(ramp(u, q1 - .02, q1 + .42)); k = ease(ramp(u, .02, q0 + .12)); x = lerp(330, 205, ease(ramp(u, 0, q0 + .1))); bx = 850; tip = (bx + lerp(-86, 86, op), 1192 + 6 * math.sin(u * 13))
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 1000):
        land35(c, 'night', 20, 20); [owl35(c, a, b, s_, t, e, .9, 0, P) for a, b, s_, e in ((560, 1196, 96, 1), (330, 1180, 84, .8))]; pack35(c, bx, 1400, 330, t, lerp(.72, 1.5, op), 1.0, (-1, -.1), .24, 0, .2, .5, .94, ow=lerp(.80, 1, op)); r = him35(c, x, 1410, 520, t, 1, .95, (-.06, -.24), (.235, .00), pack=False, lean=.10, mood='scared', look=(1, .1), mr=.07); hx, hy = x + 520 * (.235 + .02), 1410 - 520 * .56; dx, dy = tip[0] - hx, tip[1] - hy; n = math.hypot(dx, dy); an = math.atan2(dx, -dy); bk = 150; stick35(c, hx - dx / n * bk, hy - dy / n * bk, (n + bk) / .985, an, .97, t, 1, 17, .8); c.new_path(); c.arc(hx, hy, 520 * .044, 0, 7); fill_stroke(c, EMBER, 11, INK); feet35(c, x, bx - 130, 872, k, '6 FEET', 74); tufts35(c, t, 1640, P, n=30, s=100, seed=2)
    vignette(c, .42)
def s_letgo(c, t, u, d):
    """Out."""
    P = TD35['night']; q = on(go, 21); k = ease(ramp(u, .02, d - .1)); tl = ease(ramp(u, 0, .22)); hx, hy = lerp(520, 250, k), lerp(1010, 1092, ease(ramp(u, 0, .5)))
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 500, 1050):
        land35(c, 'night', 120, -10); c.save(); pack35(c, 820, 1262, 620, t, 1.5, 0, lit=.94, tilt=-1.25 * tl, glow_=.7, ow=1.0); c.restore(); wv = [(lerp(486, hx, v), lerp(1150, hy + 22, min(1, v * 1.5)) + 26 * math.sin(v * 9 - u * 7) * v) for v in [i / 40 for i in range(41)]]; snake35(c, wv, 82, .96, taper=0, neck=.25, rings=0); sface35(c, hx - 40, hy - 26, 230, t, (-1, -.35) if u > .55 else (0, .4), .40, blink_(u, .7), .98, .6, ramp(u, .8, .92) * (u < 1.25), .05); tufts35(c, t, 1610, P, n=30, s=100, seed=9)
    vignette(c, .42)
def trail35(u, v0, n=90, x0=-200, L_=760, sp=430, y=1200, amp=34):
    """Where she is while she leaves."""
    s0 = sp * u + v0; return [(x0 + s0 - L_ * (1 - i / n), y + amp * math.sin((s0 - L_ * (1 - i / n)) * .017) + 24 * (i / n)) for i in range(n + 1)]
def s_leaves(c, t, u, d):
    """She stops once. He waits for it. No."""
    P = TD35['night']; q = on(bye, 2); stop = ramp(u, q - .16, q + .06) * (1 - ramp(u, d - .52, d - .3)); mv = min(u, q - .05) + max(0, u - (d - .45)) * 1.5; T_ = trail35(mv, 560, x0=-60, sp=330, y=1196, L_=820, amp=26); hd = T_[-1]; ear = ease(ramp(u, q, q + .3))
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 560, 980):
        land35(c, 'night', -60, -150); [owl35(c, a, b, s_, t, clamp((hd[0] - a) / 300, -1, 1), .9, blink_(u, .7 + i * .4), P) for i, (a, b, s_) in enumerate(((440, 1010, 104), (660, 992, 88), (950, 1020, 118)))]; stick35(c, 356, 1170, 690, -.04, .95, t, 1, 22, .8); him35(c, 222, 1158, 560, t, 1, .95, (-.10, -.26), (.21, -.04) if ear < .5 else (.135, -.13), pack=False, lean=.05 + .13 * ear, mood='calm', look=(1, .2), mr=.07); soft(c, 420, 1262, 640, 30, (.03, .03, .10), .35); snake35(c, T_, 72, .98, taper=.35, neck=.10); rattle35(c, T_[0][0], T_[0][1], 90, -1.45, t, 0, .97)
        if stop > .5: sface35(c, hd[0] + 30, hd[1] - 44, 214, t, (-1, -.35), .44, blink_(u, q + .62), .98, .6, clamp(math.sin((u - q - .2) * 7)) if u < q + .75 else 0, .04)
        else: shead35(c, hd[0] - 10, hd[1], 186, .06, 1, t, 0, .6 * abs(math.sin(u * 9)), 0, .36, 0, .5, .97)
        fore35(c, t, 1560, P, 6, 130, .30)
    vignette(c, .42)
# ---------------- it goes on ----------------
def s_still(c, t, u, d):
    """There is nobody in it."""
    a = mouth_(v5, t); q = here(v5.t0); P = TD35['night']; tr = ease(ramp(u, q + .10, q + .30))
    with cam(c, lerp(1.0, 1.12, ease(u / d)), 640, 960):
        land35(c, 'night', 90, -20); owl35(c, 520, 1172, 120, t, lerp(-1, .9, ease(ramp(u, q + .04, q + .16))), .92, 0, P, wide=1); him35(c, 262, 1420, 560, t, 1 if tr > .5 else -1, .95, (.12, -.24) if tr > .5 else (-.10, -.25), (-.10, .17) if tr > .5 else (.0, .17), pack=False, mood='happy' if u < q + .08 else 'shock', look=(1, .1) if tr > .5 else (-1, 0), mr=.07, wob=1); soft(c, 770, 1250, 420, 300, rgb('8FE8FF'), .30 + .35 * a); pack35(c, 770, 1520, 700, t, .62 + .62 * a, 0, glow_=.75 + .25 * a, lit=.96, tilt=.015 * math.sin(u * 30) * a, ow=1.0)
    vignette(c, .44)
def s_phone(c, t, u, d):
    """Down there."""
    q = on(how, 5); k = ease(ramp(u, .02, q)); secs = 6300 + u; P = TD35['night']; R = random.Random(5)
    with cam(c, lerp(1.0, 1.10, ease(u / d)), 540, 860):
        c.rectangle(-300, -300, W + 600, H + 600); lgrad(c, 0, 0, 0, H, ((0, '3E478A'), (1, '262C60'))); c.fill()
        for _ in range(150): x, y, a_ = R.uniform(-150, W + 150), R.uniform(-150, H + 150), R.uniform(0, 6.3); line(c, [(x, y), (x + 60 * math.cos(a_), y + 60 * math.sin(a_))], 6, fd(P['grass'][0], P['grass'][1], R.random()), .8)
        c.save(); c.translate(540, 920); path(c, ('M', -130, -560), ('C', -120, -760, 120, -760, 130, -560)); c.set_source_rgb(*INK); c.set_line_width(76); c.stroke_preserve(); c.set_source_rgb(*rgb('E8674F')); c.set_line_width(44); c.stroke(); [(oval(c, 0, 0, w_, h_), fillc(c, col)) for w_, h_, col in ((590, 640, INK), (570, 620, mt(PK, .95)), (505, 552, mt(PKD, .95)), (488, 535, INK), (474, 520, '2A2048'))]; [line(c, [(math.cos(b) * 497, math.sin(b) * 543), (math.cos(b) * 516, math.sin(b) * 564)], 10, PAPER) for b in [i * math.pi / 36 for i in range(72)]]; oval(c, 0, 0, 474, 520); c.clip(); glow(c, 0, 0, 640, rgb('8FE8FF'), .85); bottle35(c, -366, 330, 330, .7); headlamp35(c, 356, -230, 200, .7, .4); phone(c, 0, lerp(-70, -40, k), .70, -.07, call35(secs, .35 + .3 * math.sin(t * 9) ** 2, t), 1.0); c.restore(); bow(c, 912, 470, 190, t, .3, .97)
        sleeve(c, (1330, 1180), (1052, 960), 230, 1); g = lerp(-140, 34, k); line(c, [(g - 170, 1260), (g - 20, 1040)], 138, INK); line(c, [(g - 170, 1260), (g - 20, 1040)], 92, TEAL); balloon35(c, g, 1020, 76, .72, .55, t, 1.0, 1, thumb=-1)
    vignette(c, .40)
def s_called(c, t, u, d):
    """7:40. She only wanted to lie down."""
    ks = [on(how, 8) + .02, on(how, 8) + .34, on(how, 8) + .62]; n = sum(u > a for a in ks); hit = sum(lm(u, a, 14) for a in ks); lab = '911'[:n]; done = u > ks[2] + .22; lk = (0, 1) if u > ks[0] - .1 else (0, 0)
    with cam(c, lerp(1.0, 1.10, ease(u / d)), 540, 1000, 0, 7 * hit):
        land35(c, 'dusk', 0, -100); c.rectangle(-300, -300, W + 600, H + 600); fillc(c, (.06, .03, .16), .45); inside35(c, t, 540, 1282, 970, 1.0, '', lk if not done else (0, 0), .40 if n == 0 else 0, .5 if n == 0 else -1.0, blink_(u, ks[2] + .50), 0, 0, 0, -.4 if n else 0, 1.0 - .10 * hit)
        for i, a in enumerate(ks):
            v = u - a
            if v > 0: z = out_back(ramp(v, 0, .16), 2); x, y = 300 + 240 * i, 560 - 30 * (i == 1) - 14 * ease(v); c.save(); c.translate(x, y); c.scale(z, z); c.new_path(); c.arc(0, 0, 92, 0, 7); fill_stroke(c, PAPER if not done else rgb('39C46D'), 13, INK); text(c, '911'[i], 0, 46, 128, INK if not done else PAPER); c.restore()
    vignette(c, .40)
def s_heard(c, t, u, d):
    """They forgot their coffee."""
    q = on(how, 13)
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 540, 900):
        c.rectangle(-300, -300, W + 600, H + 600); lgrad(c, 0, 0, 0, H, ((0, '1B2A66'), (1, '101A44'))); c.fill(); rrect_(c, 90, 400, 900, 420, 26, rgb('0E1640'), 16, INK); c.save(); rr(c, 104, 414, 872, 392, 18); c.clip(); R = random.Random(3); [line(c, [(104, 440 + 52 * i + 20 * math.sin(i)), (380, 470 + 50 * i), (700, 430 + 54 * i), (980, 470 + 50 * i)], 5, rgb('3F5CB4'), .8) for i in range(8)]; line(c, [(150, 800), (330, 640), (520, 610), (700, 480), (980, 440)], 13, rgb('F2D9A0'), .9); p_ = .5 + .5 * math.sin(t * 6); glow(c, 520, 560, 150 + 40 * p_, rgb('FF4A4A'), .8); c.new_path(); c.arc(520, 560, 22, 0, 7); fill_stroke(c, rgb('F0283C'), 7, PAPER); c.restore(); pill(c, '6 MILES', 716, 610, 50, 1, INK, SUN)
        coat = dict(lit=.98); [folk26(c, x, y, s, sd, shirt=sh_, hands=h_, mood='shock', look=lk, lit=.98, blink=blink_(u, .5 + .3 * i)) for i, (x, y, s, sd, sh_, h_, lk) in enumerate(((236, 1680, 1010, 22, 'E8674F', ((-.14, .20), (.02, -.05)), (1, .4)), (850, 1690, 1010, 33, '39A96B', ((-.02, -.05), (.14, .20)), (-1, .4))))]; r = folk26(c, 540, 1790, 1120, 5, shirt='3E6FD0', hands=((-.15, .20), (.17, .16)), mood='worry' if u < q else 'calm', look=(0, .5), lit=1.0, blink=blink_(u, .7)); headset35(c, *r['head'], r['r']); [headset35(c, x, y - 0, 119, .96, sd_) for x, y, sd_ in ()]
        c.rectangle(-300, 1420, W + 600, 900); fillc(c, '3A2F6A'); line(c, [(-300, 1420), (W + 300, 1420)], 16, INK); [((oval(c, x, 1448, 60, 16), fillc(c, (0, 0, 0), .3)), rr(c, x - 44, 1360, 88, 92, 14), fill_stroke(c, rgb(col), 11, INK), c.new_path(), c.arc(x + 52, 1404, 24, -1.4, 1.4), c.set_source_rgb(*INK), c.set_line_width(12), c.stroke()) for x, col in ((130, 'FFC23D'), (952, 'F4F6FF'))]
    vignette(c, .40)
def s_lights(c, t, u, d):
    """Six lights on the hill. Five of them are coming."""
    P = TD35['night']; hz = 1000
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 1000):
        land35(c, 'night', 0, 40); base = lambda x: 1120 + 12 * math.sin(x * .02)
        carrier(c, 276, 856, 74, t, 0, 1, .95, light=1.0)
        for i, (x, s_) in enumerate(((560, 118), (660, 104), (752, 128), (850, 110), (948, 122))): x -= 46 * u; y = 1160 + 10 * (i % 2) + 22 * u; ph = t * 7 + i * 1.7; hd = (x, y - s_ * .92); [line(c, [(x, y - s_ * .42), (x + s_ * .16 * math.cos(ph + a_), y)], s_ * .11, rgb('0B0E2E')) for a_ in (0, math.pi)]; line(c, [(x, y - s_ * .42), (x, y - s_ * .74)], s_ * .24, rgb('E4663C' if i % 2 else 'D8F03C')); c.new_path(); c.arc(*hd, s_ * .13, 0, 7); fillc(c, '0B0E2E'); a = .5 + .16 * math.sin(t * 3 + i); lx2, ly2 = x - s_ * .12, y - s_ * .66; poly(c, [(lx2, ly2), (lx2 - 460, ly2 + 300 * a), (lx2 - 380, ly2 + 520 * a)]); g = cairo.LinearGradient(lx2, ly2, lx2 - 420, ly2 + 380 * a); g.add_color_stop_rgba(0, .95, .98, 1, .55); g.add_color_stop_rgba(1, .95, .98, 1, 0); c.set_source(g); c.fill(); glow(c, lx2, ly2, 60, (1, 1, 1), .95)
        him35(c, 330, 1510, 560, t, 1, .95, (-.14, -.20), (.24, -.20 + .05 * math.sin(u * 12)), pack=False, mood='happy', look=(1, -.1), mr=.07, wob=1); pack35(c, 560, 1522, 230, t, .7, 0, glow_=.8, lit=.95, ow=1.0); owl35(c, 890, 1400, 170, t, -1, .92, blink_(u, .5), P); tufts35(c, t, 1690, P, n=30, s=100, seed=2)
    vignette(c, .40)
# ---------------- morning ----------------
def bed35(c, t, x=330, y=1500, k=.80, mood='calm', look=(1, 0), hand=(130, 1010), e=None, rot=-.12, r=150, hy=860, blink=0.0, talk=0.0, arm=True, tilt=0.0):
    """In bed, gold."""
    rr(c, x - 330, hy - 210, 640, 900, 60); fill_stroke(c, rgb('8FB6C8'), 18, INK); rr(c, x - 260, hy - 150, 520, 420, 90); fill_stroke(c, rgb('FFFFFF'), 16, INK); bust(c, x, hy, r, t, hands=(None, None), pack=False, mood=mood, look=look, blink=blink, talk=talk, tilt=tilt); a = (x - r * .82, hy + r * 1.75)
    if arm: arm35(c, a, hand, r, 1, 1.0, k, rot, t, wob=.4, thumb=-1, e=e)
    return a
def blanket35(c, y=1330): path(c, ('M', -200, y + 40), ('C', 200, y - 40, 500, y - 30, 760, y + 30), ('L', 820, H + 200), ('L', -200, H + 200), 'Z'); fill_stroke(c, rgb('F4F7FC'), 16, INK); [line(c, [(-100 + 190 * i, y + 90), (-60 + 200 * i, H)], 7, rgb('A9C3D6'), .7) for i in range(5)]
def s_dawn(c, t, u, d):
    """He made it."""
    k = ease(u / d)
    with cam(c, lerp(1.0, 1.08, k), 560, 800): room35(c, t); win35(c, t, 400, 392, 560, 610, lerp(.1, .95, k)); rays(c, 740, 640, t, .07 * k, 14, SUN_L, 1500); bed35(c, t, 330, k=.86, mood='happy', look=(1, -.3), hand=(122, 1040), hy=950, e=(130, 1290)); blanket35(c, 1390)
    vignette(c, .16, (.3, .15, .1))
def s_doc(c, t, u, d):
    """What she looks at, and what she does not look at."""
    q1, q2 = on(sun, 4), on(sun, 6); sh = out_back(ramp(u, .10, .34), 1.4); pnt = ease(ramp(u, q1 - .1, q1 + .25)); a, e, h = (185, 1215), (322, 1158), (556, 1036)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 900):
        room35(c, t); win35(c, t, 70, 390, 300, 420, .95, .5); drip35(c, 560, 1560, 1080, t); r = coat35(c, 850, 1810, 1230, 11, hands=((-.15, .020), (-.11, .065 - .02 * pnt)), mood='calm', look=(-1, .9), facing=-1, blink=blink_(u, q2 + .3)); sx, sy = r['shoulder']
        bed35(c, t, 300, k=.80, mood='happy' if u < q2 else 'calm', look=(1, -.2) if u < q2 + .5 else (.8, .5), hy=970, r=140, arm=False); arm35(c, a, h, 150, -1, 1.0, .66, 1.12, t, wob=.3, thumb=1, e=e); an = math.atan2(h[1] - e[1], h[0] - e[0])
        for i, lab in enumerate(('7:45', '8:15', '8:45')): v = .16 + .29 * i; x, y = lerp(e[0], h[0], v), lerp(e[1], h[1], v); c.save(); c.translate(x, y); c.rotate(an); line(c, [(0, -28), (0, 28)], 9, INK); text(c, lab, 0, 68, 38, INK); c.restore()
        if sh > .03: c.save(); c.translate(150, 960 + 260 * (1 - sh)); c.rotate(-.14 + .03 * math.sin(u * 9)); rrect_(c, -112, -140, 224, 280, 8, PAPER, 11, INK); c.save(); c.scale(.85, .85); coil35(c, 0, 110, 200, 1.0, 1.0, 0, .8, 1, lambda c_, x_, y_: sface35(c_, x_, y_ - 26, 120, 1.0, (0, 0), .3, 0, 1.0, .8)); c.restore(); text(c, 'THIS ONE!', 0, -92, 40, INK); c.restore(); c.new_path(); c.arc(96, 1108 + 260 * (1 - sh), 38, 0, 7); fill_stroke(c, EMBER, 15, INK)
        blanket35(c, 1400)
    vignette(c, .16, (.3, .15, .1))
PLACES = ((-120.5, 45.4, 0), (-117.5, 36.6, 5), (-111.2, 33.6, 2), (-104.2, 44.6, 3), (-98.8, 29.2, 1), (-83.0, 30.6, 6), (-78.6, 38.6, 7), (-90.6, 44.2, 4))
def s_same(c, t, u, d):
    """All of them, and one bottle."""
    q0, q1, q2 = on(sun, 11), on(sun, 14), on(sun, 18); w = 950; cx, cy = 540, 760; T = 1.42; vb = out_back(ramp(u, q0 + .15, q0 + .42), 1.7)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 800):
        c.rectangle(-300, -300, W + 600, H + 600); lgrad(c, 0, 0, 0, H, ((0, '4C8FC8'), (1, '2F6AA6'))); c.fill(); rays(c, 540, 760, t, .05, 18, (1, 1, 1), 1700); country35(c, cx, cy, w, 'F2D9A0', INK, T)
        for i, (lo, la, kd) in enumerate(PLACES):
            x, y = at35(cx, cy, w, lo, la); y = cy + (y - cy) * T; g = out_back(ramp(u, .02 + .07 * i, .20 + .07 * i), 1.8); m = ease(ramp(u, q1 + .06 * i, q1 + .22 + .06 * i))
            if m > .02 and vb > .5: mx, my = 540, 770; line(c, [(mx, my), (lerp(mx, x, m), lerp(my, y, m))], 20, INK, .85); line(c, [(mx, my), (lerp(mx, x, m), lerp(my, y, m))], 9, SUN)
            if g > .03: kind35(kd, lambda: sface35(c, x, y, 176 * g, t + i, (clamp((540 - x) / 200, -1, 1), clamp((790 - y) / 200, -1, 1)), .30, blink_(u, .5 + .33 * i), 1.0, .4 if m < .9 else -.2, .8 * (abs(u - 1.2 - .3 * i) < .12), mouth=.8 * m - .3))
        vial35(c, 540, 768 + 190, 380 * vb, 1.0, glow_=.9) if vb > .03 else None
    vignette(c, .20, (.05, .1, .2))
def s_never(c, t, u, d):
    """She has kept the watch."""
    P = TD35['dawn']; q = on(end, 4)
    with cam(c, lerp(1.0, 1.08, ease(u / d)), 540, 900):
        land35(c, 'dawn', 60, -80); glow(c, 860, 760, 640, rgb('FFF1C0'), .8); rim35(c, t, 1150, P); nx, ny = coil35(c, 540, 1300, 600, t, 1.0, 0, 1.55, 1, None); watch14(c, nx - 34, ny + 168, 128, .10, '6:45'); sface35(c, nx - 20, ny - 50, 330, t, (0, 0), .46 if u < q else .30, blink_(u, .5, q + .30), 1.0, .5, 0, mouth=.9)
    vignette(c, .16, (.3, .15, .1))
def s_needed(c, t, u, d):
    """The phone, and a stick that was exactly long enough."""
    q = on(end, 8); k = ease(ramp(u, .02, .30)); lk = (.9, .3) if u < q + .62 else (1, -.55); st = ease(ramp(u, q + .5, q + 1.0))
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 880):
        room35(c, t); win35(c, t, 60, 400, 300, 430, .97, .5); stick35(c, 930, 1600, 1130, -.035, 1.0, t, 1, 30, .25); drip35(c, 700, 1560, 990, t); bed35(c, t, 330, k=.66, mood='calm', look=lk, hy=930, r=150, arm=False, blink=blink_(u, q + .60)); arm35(c, (330 - 150 * .82, 930 + 150 * 1.75), (110, 1130), 150, 1, 1.0, .66, -.10, t, thumb=-1, e=(110, 1340)); blanket35(c, 1420); px, py = lerp(640, 600, k), lerp(1300, 1030, k); phone(c, px, py, .285, .10, record35(.0 if u < q + .55 else .35 + .6 * abs(math.sin(u * 5)), t), 1.0); sleeve(c, (330 + 150 * .82, 930 + 150 * 1.75), (px - 62, py + 110), 150, 1)
        [text(c, '\u266a', 716 + 40 * i + 14 * math.sin(u * 4 + i), 930 - 90 * v, 80, SUN, 'DejaVu Sans', 9) for i, v in enumerate([clamp((u - q - .62 - .26 * i) * 1.1) for i in range(3)]) if 0 < v < 1]
    vignette(c, .16, (.3, .15, .1))

SHOTS = [(0, s_bite), (hook.at(5) - .06, s_pack), (why.t0 - .08, s_doctor), (why.at(10) - .07, s_inside), (title.t0 - .36, s_title), (walk.t0 - .10, s_miles), (walk.at(6) - .07, s_run), (walk.at(10) - .07, s_slow), (v1.t0 - .18, s_sir), (t1.t0 - .06, s_talks), (t1.at(2) - .07, s_know), (v2.t0 - .08, s_watch), (t2.t0 - .06, s_balloon), (v3.t0 - .08, s_cut), (v3.at(3) - .06, s_ice), (v3.at(5) - .07, s_tie), (v3.at(10) - .07, s_norun), (t3.t0 - .08, s_lot), (t3.t1 + .32, s_hum), (v4.t0 - .12, s_who), (t4.t0 - .10, s_nobody), (t4.at(1) - .08, s_stick), (t4.at(9) - .08, s_long), (go.t0 - .08, s_should), (go.at(10) - .07, s_back), (go.at(17) - .06, s_letgo), (bye.t0 - .12, s_leaves), (v5.t0 - .30, s_still), (how.t0 - .08, s_phone), (how.at(6) - .08, s_called), (how.at(11) - .08, s_heard), (how.t1 + .10, s_lights), (sun.t0 - .10, s_dawn), (sun.at(1) - .08, s_doc), (sun.at(9) - .08, s_same), (end.t0 - .08, s_never), (end.at(5) - .08, s_needed)]
START.update({f.__name__: a for a, f in SHOTS}); STARTS = [a for a, _ in SHOTS] + [TOTAL]; cut_('end', TOTAL - .98); [ch.__setitem__('t1', q) for ch in CH for q in STARTS if ch['words'][-1][2] - .02 < q < ch['t1']]
NOCLOCK = {'s_title'}; GOLDFACE = {'s_doc', 's_same', 's_never', 's_needed', 's_dawn'}
def draw(c, t):
    c.set_source_rgb(*rgb('0B0E2A')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; nm = f.__name__; _now[0] = nm; u = t - STARTS[i]; SUNNY[0] = 1.0 if nm in GOLDFACE else 0.0
    c.save(); f(c, t, u, STARTS[i + 1] - STARTS[i]); c.restore(); SUNNY[0] = 0.0
    if nm not in NOCLOCK: night_clock(c, CLOCK(t), M0, M1, pulse=.5 + .5 * math.sin(t * 5) if nm in ('s_dawn',) else 0)
    night_tag(c, NIGHT); draw_caption(c, CH, t, CAP_Y); (follow_button(c, t - TOTAL + 1.0) if t > TOTAL - 1.0 else None)
if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2)); m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet': P_ = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P_ * 10:P_ * 10 + 10], f'out/ep35_s{P_}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'words': [print(k, [(i, w[0]) for i, w in enumerate(L[k].words)]) for k, _, _ in PLAN]
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
