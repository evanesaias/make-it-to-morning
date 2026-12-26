"""Episode 28. A canoe flips on a cold river and a beaver tells it, to the one who is swimming. Every rule is right, he is never impressed, and he looks at the canoe a little too often. The last line says why, and a second canoe comes round the bend. Facts: facts_ep28.md
python3 ep28.py sheet 0.. | at out.jpg 1.2 3 | render out.mp4 a b | shots"""
import sys
from assets_river import *
from assets_search import bubble18

PLAN = [('hook', .10, .10), ('told', .42, .16), ('call', .05, .20), ('title', .06, .34), ('stand', .05, .20), ('back', .05, .24), ('boat', .05, .20), ('tree', .05, .95), ('fur', .05, .88), ('dry', .05, .20), ('lodge', .05, .20), ('tail', .05, .24), ('sun', .05, .24), ('come', .05, .22), ('how', .06, .40), ('end', .08, .50)]
L, TOTAL = timeline('ep28', PLAN); TOTAL = round(TOTAL * 30) / 30; CH = caption_chunks(L); hook, told, call, title, stand, back, boat, tree, fur, dry, lodge, tail, sun, come, how, end = [L[k] for k, _, _ in PLAN]
SAY['beaver'] = rgb('FFB45A'); CH = [ch for ch in CH if ch['key'] != 'title']; CH = recut(CH, {'stand': {14: None}, 'fur': {5: None, 8: 7}, 'dry': {5: None}, 'lodge': {12: None, 18: None, 24: None}, 'come': {4: 2, 8: None}, 'how': {4: 5}})
for ch in CH: ch['t1'] = min(ch['t1'], title.t0 - .10) if ch['key'] == 'call' else ch['t1']
FLIP = hook.at(3) + 3.0      # he says three seconds, and three seconds it is
M0, M1 = 1182, 1788      # 7:42 PM; 5:48 AM: the upper Connecticut River in New Hampshire on April 24
CLOCK = clock([(0, 1182), (call.t1, 1183), (title.t1, 1184), (back.t1, 1187), (boat.t1, 1189), (tree.t1, 1191), (fur.t1, 1194), (dry.t1, 1199), (lodge.t0 - .05, 1200), (lodge.t0 + .30, 1265), (lodge.t1, 1270), (tail.t0 - .05, 1271), (tail.t0 + .32, 1620), (tail.t1, 1622), (sun.t0 - .05, 1623), (sun.t0 + .30, 1788), (sun.t1, 1790), (come.t0 - .05, 1791), (come.t0 + .30, 1822), (TOTAL, 1826)])
_now = ['']
def on(l, i): return l.at(i) - START[_now[0]]
def here(x): return x - START[_now[0]]
def lm(t, a, b, k=1.0): return k * math.exp(-(t - a) * b) if t > a else 0
def talkb(t): return max(talk_amt(o, t) for o in L.values())
def paddler(t, k=1.0, **f):
    """Him in the canoe, seen from the front. In units of the canoe's width."""
    w = math.sin(t * 5.2) * k
    def him(c): paddle28(c, -.40 + .05 * w, -.40 - .06 * w, 1.05, .30 + .16 * w, .95); bustv(c, 0, -.66 + .012 * math.sin(t * 10), .185, t, hands=((-1.9 - .3 * w, 1.0 + .5 * w), (-1.3 + .3 * w, 2.3 - .4 * w)), front=(True, True), **f)
    return him
def ringfoam(c, x, y, a, P, t, n=9, s=1.0): [(oval(c, x + a * u, y + 9 * s * math.sin(u * 5 + t * 4), 40 * s, 14 * s), fillc(c, P['foam'], .9)) for u in [(-1 + 2 * i / (n - 1)) for i in range(n)]]
def inriver28(c, x, y, r, t, P, deep=1.45, hands=None, front=(True, True), bends=(1, -1), foam=1.0, tilt=0.0, **f):
    """Him upright in the river with his life vest. y: his head; deep: head sizes from there to the water."""
    b = r * .08 * math.sin(t * 3.1); wl = y + r * deep; c.push_group(); bustv(c, x, y + b, r, t, hands=hands, front=front, bends=bends, wet=1, tilt=tilt, lit=clamp(P['lit'] + .15), **f); g = c.pop_group(); c.save(); c.rectangle(x - 9 * r, y - 9 * r, 18 * r, 9 * r + r * deep); c.clip(); c.set_source(g); c.paint(); c.restore(); ringfoam(c, x, wl, r * 1.5, P, t, 9, r / 110); return wl
# ---------------- three seconds ----------------
def master(c, t, tod='sunset', boat=None, k=0.0, hop=0.0, sq=0.0, sun=None, **f):
    P = TOD28[tod]; river28(c, t, tod, sun=sun); boat(c, P) if boat else None; perch28(c, t, P, k); f.setdefault('brow', (0, .8)); beaver28(c, LOG28[0][0], LOG28[0][1], 168, t, lit=min(1, P['lit'] + .05), tside=-1, hop=hop, sq=sq, talk=talkb(t), **f)
def cpos(t): k = ease(clamp(t / FLIP)); return lerp(640, 706, k), lerp(842, 948, k), lerp(196, 300, k)
def counts(c, t, x, y, s=150):
    a = hook.at(3); n = 3 - int(t - a) if a <= t < FLIP else 0
    if n > 0: count28(c, n, (t - a) % 1, x, y, s, (PAPER, SUN, EMBER)[3 - n])
def s_nice(c, t, u, d):
    """The first picture has everything in it: the canoe, the one who looks at it, and the log he sits on."""
    x, y, s = cpos(t); lk = u < on(hook, 2) - .08; q = ease(ramp(u, on(hook, 2) - .16, on(hook, 2) + .02))
    def boat_(c, P): canoefront28(c, x, y, s, .05 * math.sin(t * 2.6), .95, him=paddler(t, mood='happy', look=(.1, .2))); ringfoam(c, x, y + s * .40, s * .50, P, t, 9, s / 300)
    with Cam(c, lerp(1.0, 1.045, u / d), 540, 1000): master(c, t, boat=boat_, look=(lerp(1, 0, q), lerp(-.5, 0, q)), turn=lerp(.55, 0, q), brow=(lerp(.8, 0, q), lerp(.8, .2, q)))
    counts(c, t, x + 6, y - s * 1.18); vignette(c, .24)
def s_ask(c, t, u, d):
    """He lifts one brow, and then himself."""
    x, y, s = cpos(t); w = ease(ramp(t, FLIP - .20, FLIP - .06))
    def boat_(c, P): canoefront28(c, x, y, s, .05 * math.sin(t * 2.6), .95, him=paddler(t, mood='happy', look=(.1, .2))); ringfoam(c, x, y + s * .40, s * .50, P, t, 9, s / 300)
    with Cam(c, lerp(1.34, 1.42, u / d), 330, 1080, dx=120, dy=-40): master(c, t, boat=boat_, look=(.1, 0), lid=.40, brow=(0, 1.0 * ease(ramp(u, .05, .25))), hop=34 * w, tilt=.05 * ease(ramp(u, .1, .4))); counts(c, t, x + 6, y - s * 1.14, 140)
    vignette(c, .30)
def flying(c, k, x, y, s, t):
    """Him and his paddle, in the air and back down. k: seconds."""
    if 0 < k < .62: X, Y = x + 190 * k, y - s * .9 - 900 * k + 1500 * k * k; c.save(); c.translate(X, Y); c.rotate(5.2 * k); herov(c, 0, 90, 230, feet=((-.14, -.06), (.12, -.12)), hands=((-.26, -.10), (.26, -.12)), mood='shock', lit=.95); c.restore(); paddle28(c, x - 260 * k, y - s * .9 - 1150 * k + 1500 * k * k, 270, -9 * k, .95)
def s_flip(c, t, u, d):
    k = t - FLIP; x, y, s = cpos(FLIP); r = math.pi * ease(clamp(k / .42)); sh = lm(k, 0, 8, 16)
    def boat_(c, P):
        yy = y - 70 * math.sin(math.pi * clamp(k / .42)) + 10 * ease(ramp(k, .42, .7)); wl = y + s * .42
        if k < .5: canoefront28(c, x, yy, s, r, .95)
        else: canoe_belly(c, x, y + s * .20 + 6 * math.sin(t * 3), s, P, .95)
        splash(c, x + 10, wl, k - .10, 1.15, 5, 7, dur=1.15); flying(c, k, x, y, s, t); splash(c, x + 150, wl + 30, k - .52, .75, 9, 6, dur=.9); ringfoam(c, x, wl, s * .56, P, t, 9, 1)
    with Cam(c, lerp(1.06, 1.0, ease(u / d)), 540, 1000, dx=sh * math.sin(t * 90), dy=sh * math.cos(t * 80)): master(c, t, boat=boat_, k=out_back(clamp(k / .12), 1.5), sq=lm(k, -.001, 7), hop=0, look=(0, 0), brow=(0, 0), lid=.50)
    if 0 < k < .7: soundword(c, 'SPLOOSH', 660, 560, 150, rgb('E3FAFF'), k, .75, 20, -40, -.06)
    vignette(c, .24)
def canoe_belly(c, x, y, s, P, lit):
    """Upside down, seen from the front: only a red hump."""
    ink = mink(lit); path(c, ('M', x - s * .52, y + s * .20), ('C', x - s * .50, y - s * .16, x - s * .20, y - s * .36, x, y - s * .38), ('C', x + s * .20, y - s * .36, x + s * .50, y - s * .16, x + s * .52, y + s * .20), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mt(RED28, lit), s * .036, ink); path(c, ('M', x, y - s * .38), ('C', x + s * .20, y - s * .36, x + s * .50, y - s * .16, x + s * .52, y + s * .20), ('L', x, y + s * .20), 'Z'); fillc(c, ink, .16); line(c, [(x, y - s * .37), (x, y + s * .19)], s * .030, ink, .75); line(c, [(x - s * .51, y + s * .06), (x, y - s * .02), (x + s * .51, y + s * .06)], s * .03, mt('FFF0DC', lit), .9)
# ---------------- his river ----------------
def s_river(c, t, u, d):
    with Cam(c, lerp(1.16, 1.0, ease(u / d)), 560, 1060): dam28(c, t, 'sunset', him=lambda c: beaver28(c, 842, 1168, 86, t, lit=.95, look=(-.2, 0), brow=(.7, 0), talk=talkb(t), tilt=.03 * math.sin(t * 2)))
    vignette(c, .22)
def s_snow(c, t, u, d):
    P = TOD28['sunset']; k = ease(clamp((u - .10) / (d - .25)))
    with Cam(c, lerp(1.0, 1.07, u / d), 520, 1000): river28(c, t, 'sunset'); ground28(c, P, 1160, t); [line(c, [(430 + 40 * i, 1230 - 6 * i), (560 + 60 * i, 1150 - 14 * i), (640 + 40 * i, 1080 - 10 * i)], 34 - 6 * i, rgb('9CC0F2'), .75 * k) for i in range(3)]; snowman28(c, 470, 1250, 640, .06 + .92 * k, t * (1 + k), P)
    vignette(c, .20)
def s_title(c, t, u, d):
    P = TOD28['dusk']
    with Cam(c, lerp(1.0, 1.06, u / d), 540, 1100): river28(c, t, 'dusk', 1.5); inriver28(c, 540 + 26 * math.sin(t * 2.2), 1180, 108, t, P, hands=((-2.2, .7 + .3 * math.sin(t * 9)), (2.2, .7 - .3 * math.sin(t * 9))), mood='shock', look=(.2 * math.sin(t * 3), -.6), tilt=.10 * math.sin(t * 3))
    wash(c, (.03, .02, .12), .22); (title_words(c, u - .04, 640) if u > .04 else None); vignette(c, .42)
# ---------------- do not stand up ----------------
def watertint(c, wl, P, a=.34): c.rectangle(-80, wl, W + 160, H); c.set_source_rgba(*rgb(P['water'][3]), a); c.fill()
def s_stand(c, t, u, d):
    """He can reach the bottom, so he stands up. Everybody does."""
    P = TOD28['dusk']; b = on(stand, 3); k = ease(ramp(u, .10, b + .25)); n = on(stand, 5) - .03; bad = ramp(u, n, n + .16); wl = 1000; f = 1580
    with Cam(c, lerp(1.0, 1.05, u / d), 540, 1000, dx=lm(u, n, 9, 10) * math.sin(u * 80)):
        side28(c, t, 'dusk', wl, f, v=1.4, dx=-60 * t); herov(c, 500 + 60 * bad, f + 8, 1040 - 210 * (1 - k), t and ((-.10, 0), (.09, 0)), hands=((-.16 - .10 * k, .16 - .34 * k * (1 - bad)), (.16 + .10 * k, .16 - .34 * k * (1 - bad))), lean=.20 * bad, crouch=.55 * (1 - k), mood='smug' if u < n else 'scared', look=(.2, .2) if u < n else (1, 0), lit=.88); watertint(c, wl, P)
        [line(c, [(x + 700 * ((t * 1.1 + i * .23) % 1) - 200, wl + 90 + 74 * i), (x + 700 * ((t * 1.1 + i * .23) % 1) - 60, wl + 90 + 74 * i)], 12, P['foam'], .55 * math.sin(math.pi * ((t * 1.1 + i * .23) % 1))) for i, x in enumerate((60, 120, 40, 160, 90, 50))]
    cross_(c, 540, 640, 150, u - n) if u > n else None; vignette(c, .30)
def stoneface(c, x, y, a, b, lit, grr, k=1):
    ink = mink(lit); oval(c, x, y, a, b); fill_stroke(c, mt('6E7196', lit), 20, ink); c.save(); oval(c, x, y, a - 6, b - 6); c.clip(); oval(c, x + k * a * .4, y + b * .4, a * .8, b * .8); fillc(c, mt('4C4F78', lit), .7); oval(c, x - a * .3, y - b * .62, a * .5, b * .16, -.15); fillc(c, (1, 1, 1), .16); c.restore()
    for s_ in (-1, 1): ex, ey = x + s_ * a * .30, y - b * .10; oval(c, ex, ey, a * .10, b * .12); fillc(c, ink); line(c, [(ex - s_ * a * .15, ey - b * (.22 - .12 * grr)), (ex + s_ * a * .15, ey - b * (.22 + .14 * grr))], 16, ink)
    line(c, [(x - a * .24, y + b * .34), (x, y + b * (.34 - .08 * grr)), (x + a * .24, y + b * .34)], 14, ink)
def s_foot(c, t, u, d):
    """Two stones that have waited for this."""
    P = TOD28['dusk']; a = on(stand, 8) + .02; g = ramp(u, a, a + .10); T2 = (on(stand, 13), on(stand, 14) + .10); pull = sum(math.sin(math.pi * ramp(u, q, q + .30)) for q in T2); y = lerp(860, 1130, ease(ramp(u, .0, a - .04))) - 44 * pull; sh = lm(u, a, 10, 12)
    with Cam(c, lerp(1.0, 1.08, u / d), 540, 1080, dx=sh * math.sin(u * 90), dy=-120):
        side28(c, t, 'dusk', -200, 1500, v=1.6, bank=False, dx=-40 * t, deep=1.6); kx = 560 + 26 * math.sin(u * 30) * pull * .4
        P_ = [(470 - 60 * g, -80), (kx + 40, y - 420), (kx, y - 40)]; line(c, P_, 214, INK); line(c, P_, 170, mt('3A3F70', .95)); c.save(); c.translate(kx + 26, y + 30); c.rotate(.10 - .06 * pull); rr(c, -120, -80, 300, 160, 62); fill_stroke(c, mt(EMBER, .95), 24, INK); rr(c, -124, -116, 200, 70, 26); fill_stroke(c, mt(PAPER, .92), 20, INK); line(c, [(-20, 72), (160, 72)], 26, mix(EMBER, INK, .5)); c.restore()
        q = 74 * (1 - g); stoneface(c, 268 - q, 1262, 224, 178, .82, g); stoneface(c, 868 + q, 1270, 218, 172, .80, g, -1); bubbles(c, 620, 1000, t, 12, -1, 700, 70, 20, 3, .6); watertint(c, -200, P, .16)
        if g > 0: soundword(c, 'CHOMP', 540, 640, 150, EMBER, u - a, .9, 0, -30, -.05)
    vignette(c, .34)
def tag(c, s, x, y, k, size=76, col=PAPER, rot=0.0, bgc=INK):
    if k > .03: c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); w = tw(s, size) + 52; rr(c, -w / 2, -size * .74, w, size * 1.30, size * .34); c.set_source_rgba(*bgc, .88); c.fill(); text(c, s, 0, size * .27, size, col); c.restore()
def arrow28(c, x0, x1, y, k, col=rgb('8DF59A'), w=34):
    if k > .03: X = lerp(x0, x1, k); line(c, [(x0, y), (X - 50, y)], w + 20, INK); poly(c, [(X + 26, y), (X - 74, y - 76), (X - 74, y + 76)]); fill_stroke(c, col, 20, INK); line(c, [(x0, y), (X - 60, y)], w, col)
def s_float(c, t, u, d):
    """The right way: three short orders, and each one shows."""
    P = TOD28['dusk']; pop = lambda i: out_back(ramp(u, on(back, i) - .04, on(back, i) + .14), 1.7); up = ease(ramp(u, on(back, 3) - .1, on(back, 3) + .2)); wl = 1010; b = 8 * math.sin(t * 3)
    with Cam(c, lerp(1.0, 1.05, u / d), 540, 980):
        side28(c, t, 'dusk', wl, 1640, v=1.5, dx=-150 * t); onwater28(c, wl + b, lambda c: onback28(c, 236, wl - 46 + b, 122, t, .92, toes=.25 + .75 * up, mood='calm', look=(.4, -.6)), t, P, sub=.42)
        tag(c, 'TOES UP', 838, 720, pop(3), 78, SUN, .03); (line(c, [(870, 770), (900, 850)], 10, SUN) if pop(3) > .6 else None); arrow28(c, 430, 900, 1190, ease(ramp(u, on(back, 5) - .04, on(back, 5) + .28))); tick_(c, 236, 700, 82, u - on(back, 2) + .02)
    vignette(c, .28)
def s_log(c, t, u, d):
    """Two things that float the same way. One of them is him."""
    P = TOD28['dusk']; wl = 1010; k = out_cubic(ramp(u, on(back, 10) - .30, on(back, 10) + .05)); b = 7 * math.sin(t * 3); nod = .10 * math.sin(u * 14) * ramp(u, on(back, 12) - .05, on(back, 12) + .1)
    with Cam(c, lerp(1.0, 1.06, u / d), 540, 980):
        side28(c, t, 'dusk', wl, 1640, v=1.1, dx=-90 * t); onwater28(c, wl, lambda c: (logg28(c, (690, wl - 26 - b), (1050, wl - 16 + b), 86, .85), onback28(c, 96, wl - 34 + b, 78, t, .92, mood='calm', look=(.5, -.7))), t, P, sub=.42)
        bird28(c, 262, wl - 66 + b, 104, t, .95, 1, '4E8FD0', look=.8, blink=1 if 1.0 < u < 1.1 else 0); bird28(c, 880, wl - 74 - b, 104, t, .95, -1, 'E0675A', look=.8)
        bswim28(c, 604, wl + 6, 78, t, P, 1, lit=.92, wake=0, back=0, turn=lerp(-.6, 0, ramp(u, on(back, 10) - .05, on(back, 10) + .10)), dip=1.9 * (1 - k), look=(-.8 if u < on(back, 10) else 0, -.1), brow=(.9, .9) if u < on(back, 10) else (.3, .3), talk=talkb(t), tilt=nod) if k > .02 else None
    vignette(c, .28)
# ---------------- the canoe ----------------
def tipsy(c, x, wl, s, t, P, rot=0.0, lit=.92): onwater28(c, wl, lambda c: canoe28(c, x, wl - s * .045 + 5 * math.sin(t * 2.4), s, rot + .012 * math.sin(t * 2), lit, flip=-1), t, P, sub=.30)
def s_letgo(c, t, u, d):
    P = TOD28['dusk']; wl = 1030; k = out_cubic(ramp(u, .35, .75))
    with Cam(c, lerp(1.0, 1.06, u / d), 520, 960):
        side28(c, t, 'dusk', wl, 1660, v=.9, dx=-60 * t); tipsy(c, 600, wl, 860, t, P); inriver28(c, 226, 868, 112, t, P, hands=((-.2, 1.5), (1.65, .35)), front=(True, True), mood='scared' if u < .5 else 'cold', look=(1, 0), tilt=.14)
        bswim28(c, lerp(1240, 960, k), wl + 6, 92, t, P, -1, lit=.92, wake=k, look=(-1, 0), talk=talkb(t), turn=-.7, lid=.42)
    vignette(c, .28)
def s_no(c, t, u, d):
    """Nobody lets go."""
    P = TOD28['dusk']; wl = 1050; a, b = on(boat, 6), on(boat, 8); q = 26 * math.sin(math.pi * ramp(u, a - .05, a + .24)) + 40 * math.sin(math.pi * ramp(u, b - .08, b + .50)); lg = u > on(boat, 10) + .20
    with Cam(c, lerp(1.10, 1.18, u / d), 540, 960):
        side28(c, t, 'dusk', wl, 1680, v=.9, dx=-60 * t); tipsy(c, 540 + q, wl, 700, t, P, .02 * math.sin(u * 20)); x = 190 + q * .9
        inriver28(c, x, 880, 112, t, P, hands=((-.2, 1.5), (1.55, .40)), mood='cross' if not lg else 'sad', look=(1, 0), tilt=.10 - .003 * q); bswim28(c, 900 + q * 1.05, wl + 6, 118, t, P, -1, lit=.94, wake=0, back=.8, look=(-1, .1), talk=talkb(t), turn=-.75, brow=(-.7, -.2), lid=.36, tilt=-.05)
    vignette(c, .28)
def s_save(c, t, u, d):
    P = TOD28['dusk']; wl = 1030; g = ease(ramp(u, on(boat, 15) - .12, on(boat, 15) + .45))
    with Cam(c, lerp(1.0, 1.05, u / d), 500, 960):
        side28(c, t, 'dusk', wl, 1660, v=1.1, dx=-80 * t); tipsy(c, 690 + 60 * g, wl, 760, t, P)
        if g < .12: inriver28(c, 300, 868, 124, t, P, hands=((-1.0, 1.0), (1.0, 1.0)), mood='cold', look=(.5, 0), tilt=.05 * math.sin(t * 40), blue=.7); breath(c, 330, 900, 124, t)
        else: onwater28(c, wl, lambda c: onback28(c, 300 - 330 * g, wl - 40, 100, t * 1.6, .92, mood='cross', look=(-.6, -.4)), t, P, sub=.42)
        for i in range(3):
            if u < on(boat, 15): c.save(); c.translate(140 + 120 * i, 610 + 40 * (i % 2)); c.rotate(t * .5 + i); [line(c, [(0, 0), (34 * math.cos(q_), 34 * math.sin(q_))], 8, rgb('CFF3FF')) for q_ in [j * math.pi / 3 for j in range(6)]]; c.restore()
    vignette(c, .28)
def s_tome(c, t, u, d):
    """He takes it away, and he is not in a hurry."""
    P = TOD28['dusk']; wl = 1040; x = lerp(690, 850, ease(u / d)); lk = ease(ramp(u, on(boat, 20) - .12, on(boat, 20) + .05))
    with Cam(c, lerp(1.04, 1.12, u / d), 620, 960):
        side28(c, t, 'dusk', wl, 1660, v=.8, dx=-60 * t); tipsy(c, x - 560, wl, 800, t, P); line(c, [(x - 166, wl - 36), (x - 60, wl + 8), (x - 20, wl - 18)], 14, INK); line(c, [(x - 166, wl - 36), (x - 60, wl + 8), (x - 20, wl - 18)], 7, rgb('E8D2A0'))
        bswim28(c, x, wl + 6, 126, t, P, 1, lit=.95, look=(lerp(.8, -.1, lk), 0), talk=talkb(t), turn=lerp(.8, .12, lk), brow=(1.0 * lk, 1.0 * lk), lid=.40)
    vignette(c, .28)
# ---------------- the tree ----------------
def floater28(c, x, y, r, t, P, **f):
    """Him on his back, coming at us feet first, far away."""
    ringfoam(c, x, y + r * .5, r * 1.6, P, t, 7, r / 90); head(c, x, y - r * .5, r, halo=False, **f); rr(c, x - r * 1.05, y - r * .1, r * 2.1, r * .95, r * .4); fill_stroke(c, mt(VEST, .9), r * .11, INK); [(rr(c, x + k * r * .62 - r * .34, y + r * .22, r * .68, r * .92, r * .28), fill_stroke(c, mt(EMBER, .95), r * .11, INK), oval(c, x + k * r * .62, y + r * .72, r * .22, r * .30), fillc(c, mix(EMBER, INK, .45))) for k in (-1, 1)]
def s_tree(c, t, u, d):
    P = TOD28['dusk']; k = ease(clamp(u / d))
    with Cam(c, lerp(1.0, 1.07, k), 560, 980): river28(c, t, 'dusk', 1.7); floater28(c, 610 + 10 * math.sin(t * 3), lerp(700, 800, k), lerp(26, 50, k), t, P, mood='scared', look=(0, .6)); strainer28(c, t, P, 1050, v=1.6)
    vignette(c, .28)
def s_wont(c, t, u, d):
    """The same thing as a drawing: water goes through, he does not."""
    P = TOD28['dusk']; river28(c, t, 'dusk'); wash(c, (.04, .04, .16), .36); n = here(tree.words[9][2]) + .02
    with Cam(c, lerp(.98, 1.03, u / d), 540, 860):
        c.save(); c.translate(540, 830); c.rotate(-.02); R = random.Random(2); E = [(-430 + R.uniform(-9, 9), -330 + 660 * i / 7) for i in range(8)] + [(430 + R.uniform(-9, 9), 330 - 660 * i / 7) for i in range(8)]; poly(c, E); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mt('F3E9DC', .96), 16, INK); [line(c, [(a, q), (a + L_, q)], 6, mt('5C4A48', 1), .35) for a, q, L_ in [(R.uniform(-400, 320), R.uniform(-300, 300), R.uniform(20, 70)) for _ in range(18)]]
        W_ = rgb('3E8FD8')
        for i in range(5):
            y = -220 + 110 * i; ph = (t * .9 + i * .17) % 1; P_ = [(-390 + 770 * j / 24, y + 13 * math.sin(j * .9 - t * 8 + i)) for j in range(25)]; m = int(4 + 20 * clamp((u + .5) / .5)); line(c, P_[:m + 1], 15, W_, .95); (poly(c, [(P_[m][0] + 40, y), (P_[m][0] - 6, y - 32), (P_[m][0] - 6, y + 32)]), fillc(c, W_)) if m > 22 else None
        line(c, [(60, -310), (60, 310)], 44, rgb('7A4A34')); [line(c, [(60, q), (60 + sg * 74, q - 44)], 17, rgb('7A4A34')) for q in range(-250, 300, 78) for sg in (-1, 1)]
        x = lerp(-330, -92, ease(ramp(u, 0, n + .02))) - 34 * math.sin(math.pi * ramp(u, n + .02, n + .22)); line(c, [(x - 46, -4), (x - 170, 10)], 60, INK); line(c, [(x - 46, -4), (x - 170, 10)], 42, TEAL); head(c, x, -10, 74, mood='scared' if u < n else 'shock', look=(1, 0), halo=False); c.restore()
        cross_(c, 600, 820, 130, u - n - .02)
    if u > on(tree, 10): k = out_back(ramp(u, on(tree, 10) - .02, on(tree, 10) + .14), 1.6); tag(c, 'TOO LATE', 540, 1180, k, 84, EMBER, -.03) if False else None
    vignette(c, .26)
def trunkend(c, x, y, r, t, P, lit=.9):
    """The same tree from its end, for the view from the side."""
    ink = mink(lit); R = random.Random(3); [(line(c, [(x, y), (x + math.cos(a) * L_, y + math.sin(a) * L_)], 26, ink), line(c, [(x, y), (x + math.cos(a) * L_, y + math.sin(a) * L_)], 14, mt('7A5546', lit))) for a, L_ in [(i * math.pi / 5.5 + R.uniform(-.2, .2), r * R.uniform(2.0, 3.3)) for i in range(11)]]; c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); fill_stroke(c, mt('6E4A3C', lit), 17, ink); c.new_path(); c.arc(x, y, r * .80, 0, 2 * math.pi); fillc(c, mt('EFC98E', lit)); [(c.new_path(), c.arc(x - 3 * i, y, r * (.64 - .18 * i), 0, 2 * math.pi), c.set_source_rgba(*mt('B07E4C', lit), .9), c.set_line_width(7), c.stroke()) for i in range(4)]
def s_roll(c, t, u, d):
    """From his back onto his belly, and then as hard as he can, at the thing he is afraid of."""
    P = TOD28['dusk']; wl = 1010; a = on(tree, 16); g = ramp(u, a + .02, a + .34); x = lerp(330, 640, ease(ramp(u, a + .3, d)))
    with Cam(c, lerp(1.0, 1.07, u / d), 600, 980):
        side28(c, t, 'dusk', wl, 1640, v=1.7, dx=-170 * t); trunkend(c, 960, wl - 26, 104, t, P)
        if g < .5: c.save(); c.translate(0, 0); onwater28(c, wl, lambda c: onback28(c, 150, wl - 40 + 40 * g, 104 * (1 - .15 * g), t, .92, toes=1 - g, mood='scared', look=(1, -.2), tilt=-.42 + 1.2 * g), t, P, sub=.42); c.restore()
        else: onwater28(c, wl, lambda c: (c.save(), c.translate(2 * x, 0), c.scale(-1, 1), crawl28(c, x, wl - 52 + 60 * (1 - ramp(g, .5, 1)), 104, t, .92, mood='cross'), c.restore()), t, P, sub=.42)
        if .15 < g < 1: splash(c, 420, wl + 6, (g - .15) * .7, .6, 4, 6, dur=.8)
        if g >= 1: [(oval(c, x - 520 + 40 * math.sin(i * 2 + t * 20), wl - 20 - 46 * abs(math.sin(t * 14 + i)), 24, 18), fillc(c, P['foam'], .9)) for i in range(6)]
    vignette(c, .28)
def s_top(c, t, u, d):
    """Up, over, and legs out of the water. Somebody has tied a ribbon to this tree, and he has one just like it."""
    P = TOD28['dusk']; a = on(tree, 25) + .04; g = out_back(ramp(u, a - .10, a + .14), 1.3); q = ease(ramp(u, a + .42, a + .72)); z = lerp(1.0, 1.42, q)
    with Cam(c, z, 540, 900, dx=lerp(0, 60, q), dy=lerp(0, 30, q)):
        river28(c, t, 'dusk', 1.4)
        if g < .5: y = lerp(1010, 880, ramp(u, 0, a - .1)); c.save(); c.rectangle(-100, -100, W + 200, 1110); c.clip(); bustv(c, 500, y, 96, t, hands=((-1.5, (985 - y) / 96), (1.5, (985 - y) / 96)), mood='cross', look=(0, -.4), lit=.92, wet=1); c.restore()
        strainer28(c, t, P, 1020, s=1.45, x0=-260, x1=1130, bag=0, v=1.6, shake_=lm(u, a - .1, 5), rib=.40)
        if g < .5: [(c.new_path(), c.arc(500 + k * 144, 988, 32, 0, 2 * math.pi), fill_stroke(c, mt(EMBER, .92), 11, INK)) for k in (-1, 1)]
        if g >= .5: sitv(c, 540, 1008, 420, t, hands=((-1.75, 1.9 - .5 * q), (1.0, 2.5)), front=(True, True), lit=.94, mood='tired' if u < a + .5 else 'calm', look=(0, 0) if u < a + .42 else (-1, .5), wet=1); bag28(c, 668, 912, 176, .06, .94, t); drops(c, 540, 860, 90, t, 7)
        if g >= .5: xr, yr = lerp(-260, 1130, .40), 1020 - 26 * 1.45 + 44 * 1.45 * .40 - 34 * 1.45; glow(c, xr, yr, 150, rgb('FF5A6E'), .55 * q); bow(c, xr, yr, 96, t, .9, 1.0, INK)
    tick_(c, 880, 560, 80, u - a - .12) if q < .5 else None; vignette(c, lerp(.28, .40, q))
# ---------------- on land ----------------
def shore(c, t, tod, y=1180): river28(c, t, tod); ground28(c, TOD28[tod], y, t)
def heads(c, t, P, wide=False, r=150, y=1640, lit=None):
    """The family, from behind, watching."""
    lit = lit or P['lit'] + .10; [(bhead28(c, x, y0 + 5 * math.sin(t * 2 + i), rr_, t + i, lit=lit, kid=k_, back=True, tilt=.05 * math.sin(t * 1.4 + i))) for i, (x, y0, rr_, k_) in enumerate(((210, y + 40, 86, True), (540, y, r, False), (820, y + 50, 82, True), (990, y + 20, 88, True)))]
def s_out(c, t, u, d):
    P = TOD28['dusk']; k = ramp(u, on(fur, 7), on(fur, 11))
    with Cam(c, lerp(1.0, 1.10, ease(u / d)), 540, 1000):
        shore(c, t, 'dusk'); soft(c, 540, 1262, 170, 24, INK, .4); bag28(c, 760, 1200, 130, .05, .92, t); jig = 5 * math.sin(t * 46); herov(c, 540 + jig, 1262, 500, hands=((-.19, .10 + .01 * jig), (.19, .10 - .01 * jig)), mood='cold', look=(.2, .6), lit=.92); drops(c, 540, 960, 92, t, 8)
        water28x(c, t, P, 1500); heads(c, t, P)
    vignette(c, .30)
def water28x(c, t, P, y):
    """The river again, close to us, at the bottom of the picture."""
    c.new_path(); c.move_to(-80, H + 80); [c.line_to(x, y + 9 * math.sin(x * .016 + t * 2.4)) for x in range(-80, W + 101, 20)]; c.line_to(W + 100, H + 80); c.close_path(); lgrad(c, 0, y, 0, H, ((0, P['water'][2]), (1, P['water'][3]))); c.fill_preserve(); line(c, [(x, y + 9 * math.sin(x * .016 + t * 2.4)) for x in range(-80, W + 101, 20)], 11, P['foam'], .85)
def s_watch(c, t, u, d):
    """They come a little closer."""
    P = TOD28['dusk']; k = ease(u / d)
    with Cam(c, lerp(1.0, 1.12, k), 540, 1050):
        river28(c, t, 'dusk', .6); bswim28(c, 540, 950, 150, t, P, 1, lit=.92, wake=0, back=0, turn=0, lid=.46, brow=(.2, .7 * k), look=(0, -.1), talk=talkb(t)); [bswim28(c, x, y, 86, t + i, P, 1, lit=.92, wake=0, back=0, turn=(.3, -.3, 0)[i], kid=True, lid=.12, look=((.4, -.4, 0)[i], -.3), tilt=.10 * math.sin(t * 2 + i)) for i, (x, y) in enumerate(((230, 1120), (850, 1120), (548, 1180)))]
    vignette(c, .30)
def s_fur(c, t, u, d):
    """Off it comes."""
    k = out_back(ramp(u, on(fur, 15) - .10, on(fur, 15) + .16), 1.3); P = TOD28['dusk']
    with Cam(c, lerp(1.0, 1.05, u / d), 540, 900):
        shore(c, t, 'dusk', 1240)
        if k < .25: bustv(c, 520, 880, 150, t, hands=((-.45, 1.9), (.45, 1.9)), mood='cold', lit=.94, look=(0, .4), wet=1)
        else: undies28(c, 480, 880, 150, t, .95, hands=((-1.1, 2.7), (2.05, .15)), mood='smug', look=(.6, 0)); jacket28(c, 800, 860 + 20 * (1 - k), 330, t, .95)
    vignette(c, .26)
def s_gasp(c, t, u, d):
    """Three of them have never seen anything like it."""
    P = TOD28['dusk']; j = 14 * math.exp(-u * 9) * math.sin(u * 60)
    with Cam(c, lerp(1.0, 1.06, u / d), 540, 1000):
        river28(c, t, 'dusk', .6); bswim28(c, 540, 950 + j, 150, t, P, 1, lit=.92, wake=0, back=0, turn=0, mood='wide', brow=(1, 1), look=(0, -.1)); [bswim28(c, x, y + j, 86, t + i, P, 1, lit=.92, wake=0, back=0, turn=0, kid=True, mood='wide', look=(0, -.2)) for i, (x, y) in enumerate(((230, 1120), (850, 1120), (548, 1180)))]
    vignette(c, .30)
def s_wet(c, t, u, d):
    P = TOD28['night']; b = on(dry, 1); q = .5 - .5 * math.cos(u * 6.5) if u > b else 0
    with Cam(c, lerp(1.0, 1.06, u / d), 520, 900):
        shore(c, t, 'night', 1250); undies28(c, 420, 830, 132, t, .92, hands=((.62, 2.25), (1.75, 2.10)), mood='cold', look=(.8, .7), tilt=.02 * math.sin(t * 40)); jacket28(c, 608, 1060, 380, t, .95, squeeze=q, drip=2.4 + 2 * q)
        if u > .2: [line(c, [(590 + 14 * i, 1400), (590 + 14 * i + 5 * math.sin(t * 9 + i), 1400 + 170 * q)], 13, rgb('BFE9FA'), .8) for i in range(4)] if q > .15 else None; soft(c, 610, 1600, 180, 30, rgb('8FC8F0'), .6)
    vignette(c, .32)
def s_dry(c, t, u, d):
    """Out of the bag comes a second one."""
    P = TOD28['night']; a = on(dry, 10) - .04; k = ease(ramp(u, a - .10, a + .24)); g = u > on(dry, 12) - .04
    with Cam(c, lerp(1.0, 1.05, u / d), 520, 960):
        shore(c, t, 'night', 1250)
        if not g:
            undies28(c, 420, 840, 132, t, .92, hands=((.9, 2.3), (1.9, 2.3 - 1.6 * k)), mood='happy', look=(.7, .5)); y0 = lerp(1190, 940, k); path(c, ('M', 590, 1210), ('C', 520, y0 + 120, 560, y0, 672, y0 - 20), ('C', 790, y0, 820, y0 + 120, 752, 1210), 'Z'); R = random.Random(3); fill_stroke(c, mt('B07A48', .92), 16, INK); [line(c, [(x - 17, y), (x, y + 20), (x + 17, y)], 8, mt('87582F', .92)) for x, y in [(R.uniform(600, 740), R.uniform(y0 + 40, 1190)) for _ in range(10)] if y0 < 1100]; bag28(c, 672, 1310, 290, 0, .94, t, 1.0)
        else: q = out_back(ramp(u, on(dry, 12) - .04, on(dry, 12) + .20), 1.4); fleece28(c, 500, 840, 134, t, .94, hands=((-1.65, 2.3), (1.65, 2.3)), k=.6 + .6 * q, mood='happy', look=(0, 0)); bag28(c, 830, 1330, 270, .05, .94, t)
    vignette(c, .30)
def s_quest(c, t, u, d):
    P = TOD28['night']; k = [.01 if u < .02 + .26 * i else ramp(u, .02 + .26 * i, .20 + .26 * i) for i in range(3)]
    with Cam(c, lerp(1.0, 1.05, u / d), 540, 900): river28(c, t, 'night', .7); beaver28(c, 318, 1580, 186, t, lit=.90, hands=((-.38, 1.62), (1.42, 1.18)), look=(.1, 0), brow=(0, 1), lid=.34, talk=talkb(t), tside=-1); bark28(c, 752, 850, 540, (('1. WHY', None, k[0]), ('2. HOW', None, k[1]), ('3. HOW MANY', None, k[2])), t, .96, .03, title='QUESTIONS', size=72)
    vignette(c, .30)
# ---------------- his lodge ----------------
def insider(c, t, lit=.92, x=540, y=1106, r=84, **f):
    """Him in his shelter, in the big coat, on the branches."""
    c.save(); c.rectangle(-100, -100, W + 200, 1325); c.clip(); fleece28(c, x, y, r, t, lit, hands=f.pop('hands', ((-.55, 2.1), (.55, 2.1))), **f); c.restore(); boughs28(c, x, 1262, 420, 74, lit, 7, 22)
def s_lodge(c, t, u, d):
    P = TOD28['night']; q = out_back(ramp(u, on(lodge, 2) - .05, on(lodge, 2) + .30), 1.2)
    with Cam(c, lerp(1.0, 1.08, ease(u / d)), 540, 1000):
        shore(c, t, 'night'); c.save(); c.translate(0, 1300 * (1 - q)); c.scale(1, max(.02, q)); leanto28(c, t, P, 540, 1290, .98, him=lambda c: insider(c, t, mood='smug', look=(0, .1)), wind=.3); c.restore()
    vignette(c, .30)
def s_list(c, t, u, d):
    """He takes notes. The last line on his list is the only one that gets a tick, and he looks at it for a while."""
    P = TOD28['night']; a, b = on(lodge, 6), on(lodge, 8); e = b + .30; k = lambda x: ramp(u, x - .26, x)
    with Cam(c, lerp(1.0, 1.05, u / d), 540, 900):
        river28(c, t, 'night', .7); beaver28(c, 300, 1560, 172, t, lit=.90, hands=((-.38, 1.62), (1.55, 1.15)), look=(1, .2), turn=.4, brow=(0, .3), talk=talkb(t), tside=-1); bark28(c, 730, 900, 520, (('MUD', 'x', k(a) if u > a - .26 else .01), ('MOAT', 'x', k(b) if u > b - .26 else .01), ('ROOF', 'v', k(e + .10))), t, .96, .03, title='HIS LODGE', size=84); hx, hy = (620, 1176)
    vignette(c, .30)
def s_kids(c, t, u, d):
    P = TOD28['night']
    with Cam(c, lerp(1.0, 1.06, u / d), 540, 1000):
        river28(c, t, 'night', .6); water28x(c, t, P, 1240)
        for i, (x, y, r, ro) in enumerate(((240, 1330, 100, -.20), (560, 1290, 108, .16), (870, 1345, 100, -.12))): c.save(); j = 14 * abs(math.sin(t * 9 + i * 1.3)); c.translate(x, y - j); c.rotate(ro + .10 * math.sin(t * 9 + i)); beaver28(c, 0, 0, r, t + i, lit=.92, kid=True, mood='laugh', talk=.5 + .5 * math.sin(t * 18 + i), hands=((-.45, 1.75), (.45, 1.75)), tside=(-1, 1, 1)[i]); c.restore()
        for i, (x, y, a) in enumerate(((190, 730, .05), (560, 640, .42), (880, 740, .80), (330, 600, 1.15), (720, 560, 1.45))): soundword(c, 'HA', x, y, 110, (SUN, PAPER, rgb('8DF59A'))[i % 3], u - a, .8, 20 * (-1) ** i, -70, .10 * (-1) ** i)
    vignette(c, .28)
def s_wind(c, t, u, d):
    """What the roof is for, and what the branches are for."""
    P = TOD28['night']; a, b = on(lodge, 19), on(lodge, 23)
    with Cam(c, lerp(1.10, 1.16, u / d), 540, 1090):
        shore(c, t, 'night'); leanto28(c, t, P, 540, 1290, .98, him=lambda c: insider(c, t, mood='calm' if u < b else 'happy', look=(-.4, -.3) if u < b else (0, .6), halo=True), wind=1.0)
        for i in range(7): q = (t * .9 + i / 7) % 1; y = 720 + 62 * i; X = lerp(-240, 250 + 12 * i, clamp(q * 1.25)); up = 210 * ramp(q, .60, 1) ** 1.5; P_ = [(X - 210, y), (X - 60, y - up * .4), (X, y - up)]; line(c, P_, 13, rgb('D6E8FF'), .8 * min(1, 5 * q, 4 * (1 - q)))
        if u > b - .10: k = out_back(ramp(u, b - .10, b + .12), 1.5); [(line(c, [(x, 1470 - 60 * k), (x, 1392 + 6 * math.sin(t * 8 + x))], 20, INK), line(c, [(x, 1470 - 60 * k), (x, 1392 + 6 * math.sin(t * 8 + x))], 9, rgb('8FC8F0')), poly(c, [(x - 28, 1396), (x + 28, 1396), (x, 1356)]), fill_stroke(c, rgb('8FC8F0'), 9, INK)) for x in (330, 470, 610, 750)] if False else None
        tick_(c, 214, 640, 72, u - a - .02); tick_(c, 866, 640, 72, u - b - .02)
    vignette(c, .28)
# ---------------- 3 AM ----------------
def s_slap(c, t, u, d):
    P = TOD28['late']; b = on(tail, 3) + .03; k = u - b; sh = lm(u, b, 7, 24)
    with Cam(c, lerp(1.0, 1.05, u / d), 540, 1000, dx=sh * math.sin(u * 88), dy=sh * math.cos(u * 73)): side28(c, t, 'late', 1080, 1720, v=.5, dx=0); slap28(c, t, k, P, 520, 1080, 700)
    if k > 0: soundword(c, 'SMACK', 540, 620, 210, PAPER, k, 1.2, 0, -30, -.05)
    vignette(c, .36)
def s_all(c, t, u, d):
    """Everybody who lives here knows what that means."""
    P = TOD28['late']; T_ = (on(tail, 8) - .05, on(tail, 9), on(tail, 10) + .10, on(tail, 12)); wl = 1240
    with Cam(c, lerp(1.0, 1.06, u / d), 560, 1000):
        river28(c, t, 'late', .6); P_ = TOD28['late']; path(c, ('M', -60, 1010), ('C', 80, 985, 280, 990, 420, 1040), ('C', 500, 1080, 520, 1160, 530, 1300), ('L', 530, H + 40), ('L', -60, H + 40), 'Z'); lgrad(c, 0, 1000, 0, H, ((0, fd(P['bank'], '6A5A50', .35)), (1, P['near']))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(13); c.stroke(); oval(c, 150, 1100, 150, 26); fillc(c, P['snow'][0]); water28x(c, t, P, wl)
        for i, a in enumerate(T_[:3]):
            x0 = (110, 240, 370)[i]; k = u - a
            if k < 0: beaver28(c, x0, 1040 + 10 * i, 60, t + i, lit=.86, kid=True, mood='wide', look=(.6, .2), tside=-1)
            elif k < .42: v = k / .42; X, Y = lerp(x0, 640 + 130 * i, v), lerp(1000, wl, v) - 330 * math.sin(math.pi * v) * (1 - .3 * v); c.save(); c.translate(X, Y); c.rotate(.4 + 2.2 * v); beaver28(c, 0, 100, 60, t, lit=.86, kid=True, mood='wide', hands=((-1.6, .2), (1.6, .2))); c.restore(); c.save(); c.restore()
        water28x(c, t, P, wl + 8)
        for i, a in enumerate(T_[:3]): X = 640 + 130 * i; splash(c, X, wl + 10, u - a - .40, .62, 3 + i, 5, dur=.8); (soundword(c, 'PLOP', X, 930 - 60 * i, 82, rgb('BCECF6'), u - a - .40, .7, 0, -40, .06 * (-1) ** i) if u > a + .4 else None)
    vignette(c, .32)
def s_stay(c, t, u, d):
    """He looks at the water. He looks at his dry socks."""
    P = TOD28['late']; a = on(tail, 14); w = ramp(u, a, a + .2); no = .16 * math.sin(u * 16) * w * (1 - ramp(u, a + .75, a + .95))
    with Cam(c, lerp(1.10, 1.16, u / d), 540, 1060): shore(c, t, 'late'); leanto28(c, t, P, 540, 1290, .98, him=lambda c: insider(c, t, .90, mood='tired' if u > .1 else 'shock', look=(-.6 + 2 * no, .2), tilt=no, halo=True, hands=((-.55, 2.1), (lerp(.55, 1.55, w), lerp(2.1, .9, w)))), wind=.3)
    vignette(c, .32)
def s_learn(c, t, u, d):
    P = TOD28['late']; nod = .09 * math.sin(u * 11)
    with Cam(c, lerp(1.0, 1.08, u / d), 540, 1000): river28(c, t, 'late', .6); bswim28(c, 540, 1080, 196, t, P, 1, lit=.88, wake=0, back=0, turn=0, talk=talkb(t), tilt=nod, brow=(.5, .5), look=(0, 0), wet=1); ripples(c, 540, 1092, t, 420, 3, .16, .6, 1.6, P['foam'])
    vignette(c, .34)
# ---------------- 5:48 AM ----------------
def s_sun(c, t, u, d):
    """Nobody had told him about this part."""
    a = on(sun, 2) - .1; g = ease(ramp(u, on(sun, 8) - .30, on(sun, 9) + .12)); k = ease(ramp(u, a, on(sun, 6))); SUNNY[0] = g
    with Cam(c, lerp(1.0, 1.09, ease(u / d)), 540, 900):
        river28(c, t, 'late', .7, tod2='dawn', k=clamp(.35 + .65 * k), sun=(760, lerp(700, 500, k), 62, k)); ground28(c, TOD28['dawn'], 1240, t); fleece28(c, 470, 830, 150, t, lerp(.88, 1, k), hands=((-.75, 2.6), (.75, 2.6)), mood='tired' if u < on(sun, 4) else 'happy' if g > .5 else 'calm', look=(.6, -.3), blink=1 if on(sun, 4) - .1 < u < on(sun, 4) else 0, halo=True); rays(c, 470, 830, t, .16 * g, 14, SUN_L, 900) if g > .05 else None
        if g > .05: head(c, 470, 830, 150, mood='happy' if g > .5 else 'calm', look=(.6, -.3), halo=False)
    vignette(c, lerp(.26, .10, k))
def s_noask(c, t, u, d):
    with Cam(c, lerp(1.0, 1.07, u / d), 540, 900): river28(c, t, 'dawn', .7, sun=(250, 520, 62, 1)); beaver28(c, 540, 1560, 230, t, look=(0, 0), brow=(-.2, -.2), lid=.52, talk=talkb(t), blink=1 if on(sun, 12) + .28 < u < on(sun, 12) + .42 else 0)
    vignette(c, .16)
def s_come(c, t, u, d):
    SUNNY[0] = 1.0; k = ease(clamp(u / d)); P = TOD28['dawn']
    with Cam(c, lerp(1.0, 1.05, k), 560, 960): river28(c, t, 'dawn', .8, sun=(760, 500, 62, 1)); aluminum28(c, lerp(640, 660, k), lerp(840, 900, k), lerp(210, 260, k), t, wave=1.0); ringfoam(c, lerp(640, 660, k), lerp(840, 900, k) + 105, 130, P, t); ground28(c, P, 1330, t); fleece28(c, 270, 1090, 112, t, 1, hands=((-1.0, 2.6), (1.5, -.9 + .25 * math.sin(t * 12))), mood='happy', look=(1, -.5))
    vignette(c, .12)
def s_note(c, t, u, d):
    """The smartest thing he did, he did before he left."""
    k = out_back(ramp(u, 0, .20), 1.2); SUNNY[0] = 0.0; P = TOD28['dawn']
    with Cam(c, lerp(1.0, 1.06, u / d), 540, 880):
        river28(c, t, 'dawn', .8, sun=(760, 500, 62, 1)); wash(c, (1, .93, .80), .22); c.save(); c.translate(540, 860 + 500 * (1 - k)); c.rotate(-.035); rr(c, -345, -372, 690, 744, 22); c.set_source_rgba(0, 0, 0, .25); c.fill(); rr(c, -360, -390, 720, 760, 22); fill_stroke(c, rgb('FFF8E4'), 17); [line(c, [(-320, -210 + 92 * i), (320, -210 + 92 * i)], 4, rgb('A9C4E8'), .8) for i in range(6)]
        text(c, 'MOM, I TOOK', 0, -272, 86, INK); text(c, 'THE CANOE.', 0, -178, 86, INK); text(c, 'RIVER ROAD', 0, -62, 80, rgb('2B7FD0')); text(c, 'TO MILL BRIDGE.', 0, 28, 80, rgb('2B7FD0')); text(c, 'HOME BY 9 PM.', 0, 140, 88, rgb('D8343C')); head(c, -10, 268, 62, mood='happy', halo=False); c.restore(); [c.save() or c.translate(x, 1330 + 500 * (1 - k)) or c.rotate(a) or rr(c, -44, -120, 88, 220, 44) or fill_stroke(c, rgb('B9774F'), 15) or c.restore() for x, a in ((330, .12), (770, -.16))]
        tick_(c, 850, 560, 92, u - on(come, 11))
    vignette(c, .12)
# ---------------- how he knew ----------------
def s_how(c, t, u, d):
    """The same second again, from the side. Nobody has to say it."""
    P = TOD28['sunset']; f = on(how, 7) + .04; k = u - f; wl = 1010; up = out_back(clamp(k / .14), 1.4) if k > 0 else 0; hop = 46 * math.sin(math.pi * ramp(u, f - .30, f)); fx, fy = 470, 1180
    with Cam(c, lerp(1.0, 1.06, ease(u / d)), 560, 1000, dx=lm(u, f, 9, 12) * math.sin(u * 80)):
        side28(c, t, 'sunset', wl, 1620, v=.9, dx=0)
        cx, cyb = 764, wl - 62; ang = lerp(.17, -.13, up); A = (fx - 330 * math.cos(ang), fy - 60 - 330 * math.sin(ang)); B = (fx + 400 * math.cos(ang), fy - 60 + 400 * math.sin(ang))
        r = math.pi * ease(clamp(k / .5)) if k > 0 else 0; yy = cyb - 150 * math.sin(math.pi * clamp(k / .55)) if k > 0 else cyb + 5 * math.sin(t * 3)
        if k < .02: canoe28(c, cx, yy, 520, .02 * math.sin(t * 2), .95, him=lambda c: bustv(c, 0, -.30, .10, t, hands=((-1.8, 2.0), (1.6, 2.3)), mood='happy', look=(.4, 0)))
        else: canoe28(c, cx, yy, 520, .12 * math.sin(math.pi * clamp(k / .5)), .95, flip=math.cos(r) if abs(math.cos(r)) > .08 else .08); X, Y = cx + 60 * k, wl - 260 - 760 * k + 1500 * k * k; (c.save(), c.translate(X, Y), c.rotate(4.2 * k), herov(c, 0, 100, 250, feet=((-.14, -.06), (.12, -.12)), hands=((-.26, -.10), (.26, -.12)), mood='shock', lit=.95), c.restore()) if k < .72 else None
        logg28(c, A, B, 66, .95); stone_ = lambda: (oval(c, fx, fy + 60, 128, 100), fill_stroke(c, mt('6E7196', .9), 14, INK), oval(c, fx - 30, fy + 10, 50, 16), fillc(c, (1, 1, 1), .16)); stone_()
        watertint(c, wl, P, .30); line(c, [(x, wl + 7 * math.sin(x * .017 - t * 5) + 4 * math.sin(x * .041 - t * 8)) for x in range(-80, W + 101, 16)], 12, P['foam'], .95)
        path(c, ('M', -80, 1130), ('C', 40, 1105, 170, 1120, 236, 1190), ('C', 290, 1260, 300, 1420, 330, 1700), ('L', 330, H + 40), ('L', -80, H + 40), 'Z'); lgrad(c, 0, 1100, 0, H, ((0, fd(P['bank'], '6A5A50', .4)), (1, P['near']))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke(); oval(c, 70, 1240, 120, 24); fillc(c, P['snow'][0])
        beaver28(c, A[0] + 18, A[1] - 26, 104, t, lit=.95, hop=hop, sq=lm(u, f, 7), look=(1, 0) if u < f + .3 else (0, 0), turn=.4 if u < f + .3 else 0, brow=(0, .8), talk=talkb(t), tside=-1)
        if k > .1: splash(c, cx, wl + 4, k - .16, 1.0, 5, 7, dur=1.0)
    vignette(c, .22)
def s_roof(c, t, u, d):
    def fam(c): beaver28(c, 340, 1476, 92, t, brow=(0, .9), tside=-1, look=(0, 0), talk=talkb(t)); beaver28(c, 560, 1476, 52, t, kid=True, mood='wide', look=(0, -.9)); beaver28(c, 690, 1476, 50, t + 1, kid=True, mood='laugh', talk=.5 + .5 * math.sin(t * 12)); beaver28(c, 812, 1476, 52, t + 2, kid=True, lid=.1, look=(-.4, -.8))
    with Cam(c, lerp(1.30, 1.0, out_cubic(clamp(u / .55))), 540, lerp(700, 960, ease(u / d))): lodge28(c, t, him=fam)
    vignette(c, .16)
def s_door(c, t, u, d):
    """And round the bend comes the next one."""
    SUNNY[0] = 1.0; k = clamp(u / d); x, y, s = lerp(640, 672, k), lerp(842, 900, k), lerp(196, 250, k); q = ease(ramp(u, on(end, 3) - .20, on(end, 3) + .02)); e = d - .42
    def crew(c): head_ = None; bustv(c, .30, -.52, .15, t, mood='happy', look=(-.2, 0), hands=((-1.0, 3.0), (1.6, -.4 + .3 * math.sin(t * 11))))
    def boat_(c, P): aluminum28(c, x, y, s, t, him=crew, rot=.04 * math.sin(t * 2.6)); ringfoam(c, x, y + s * .40, s * .50, P, t, 9, s / 300)
    with Cam(c, lerp(1.0, 1.03, k), 540, 1000): master(c, t, 'dawn', boat=boat_, sun=(300, 500, 58, 1), look=(lerp(1, 0, q), lerp(-.5, 0, q)), turn=lerp(.55, 0, q), brow=(lerp(.9, 0, q), lerp(.9, .8, q)))
    if u > e: count28(c, 3, u - e, x + 6, y - s * 1.30, 150, PAPER)
    vignette(c, .12)

SHOTS = [(0, s_nice), (hook.at(7) - .08, s_ask), (FLIP - .03, s_flip), (call.t0 - .06, s_river), (call.at(7) - .08, s_snow), (title.t0 - .10, s_title), (stand.t0 - .05, s_stand), (stand.at(6) - .08, s_foot), (back.t0 - .05, s_float), (back.at(7) - .08, s_log),
         (boat.t0 - .05, s_letgo), (boat.at(6) - .12, s_no), (boat.at(11) - .08, s_save), (boat.at(17) - .08, s_tome), (tree.t0 - .05, s_tree), (tree.at(8) - .08, s_wont), (tree.at(15) - .08, s_roll), (tree.at(22) - .06, s_top),
         (fur.t0 - .05, s_out), (fur.at(7) - .08, s_watch), (fur.at(13) - .10, s_fur), (fur.t1 + .02, s_gasp), (dry.t0 - .05, s_wet), (dry.at(8) - .08, s_dry), (dry.at(15) - .08, s_quest), (lodge.t0 - .05, s_lodge), (lodge.at(5) - .08, s_list), (lodge.at(9) - .06, s_kids), (lodge.at(15) - .08, s_wind),
         (tail.t0 - .05, s_slap), (tail.at(6) - .08, s_all), (tail.at(13) - .14, s_stay), (tail.at(16) - .08, s_learn), (sun.t0 - .05, s_sun), (sun.at(10) - .08, s_noask), (come.t0 - .05, s_come), (come.at(5) - .08, s_note), (how.t0 - .05, s_how), (how.at(8) - .10, s_roof), (end.t0 - .06, s_door)]
START = {f.__name__: a for a, f in SHOTS}; STARTS = [a for a, _ in SHOTS] + [TOTAL]
DAY = {'s_sun', 's_noask', 's_come', 's_note', 's_door'}; NOCLOCK = {'s_title', 's_how', 's_roof'}
def draw(c, t):
    c.set_source_rgb(*rgb('0B0E2A')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; nm = f.__name__; _now[0] = nm; SUNNY[0] = 0.0
    c.save(); f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i]); c.restore(); SUNNY[0] = 0.0
    if nm not in NOCLOCK: night_clock(c, CLOCK(t), M0, M1, pulse=.5 + .5 * math.sin(t * 5) if nm in DAY else 0)
    draw_caption(c, CH, t, CAP_Y)
if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2)); m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet': P_ = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P_ * 10:P_ * 10 + 10], f'out/ep28_s{P_}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
