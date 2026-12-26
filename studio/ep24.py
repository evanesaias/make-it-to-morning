"""Episode 24: the other lifeguard. He is pulled out to sea at sunset, waves for help, and somebody waves back, but not from the beach. He gets out by the book and then helps by the book: he calls, he does not go in, he throws things that float.
Whatever comes back is full of water. At sunrise he sees who has been waving all night: an octopus with a whistle. Waving means help, and he waved first. For somebody who lives in the sea he has been in trouble for thirteen hours, so it saves him: it pulls him out to sea. That is the first picture again.
It can be seen from the start: the arm behind him copies him, the lifeguards on the beach are OFF DUTY, and everything that lands on the sand is full to the brim."""
import sys
from assets_beach import *
from assets_cave import soundword
from assets_hotel import crawl23

PLAN = [('hook', .10, .16), ('do', .05, .22), ('call', .05, .16), ('title', .05, .34), ('rip', .05, .16), ('side', .05, .16), ('safe', .05, .20), ('rule', .05, .20), ('t1', .05, .22), ('t2', .05, .24), ('t3', .05, .42), ('sun', .05, .22), ('who', .05, .34), ('first', .05, .62), ('end', .05, 1.45)]
L, TOTAL = timeline('ep24', PLAN); CH = caption_chunks(L); hook, do, call, title, rip, side, safe, rule, t1, t2, t3, sun, who, first, end = [L[k] for k, _, _ in PLAN]
for ch in CH:
    if ch['key'] == 'do': ch['col'] = EMBER
CH = [ch for ch in CH if ch['key'] != 'title']
M0, M1 = 1083, 1870      # 6:03 PM; 7:10 AM, sunset and sunrise in Honolulu on Jan 4 and 5
CLOCK = clock([(0, 1083), (call.t1, 1083.9), (rip.t1, 1086), (side.at(11), 1088.6), (side.t1, 1090), (safe.t1, 1094), (rule.t1, 1108), (t1.at(3) + .30, 1112), (t1.at(4) + .10, 1215), (t1.t1, 1222), (t2.at(4), 1290), (t2.at(5), 1384), (t2.t1, 1390), (t3.t0 + .30, 1619), (t3.t1 + .2, 1622), (sun.t0 - .06, 1868), (sun.t0 + .10, 1870), (TOTAL, 1871)])
SAME = 7.8      # both of them wave to the same beat
_now = ['']
def on(l, i): return l.at(i) - START[_now[0]]
def fly24(u, a, b, h):
    """A throw from a to b, h high. u: 0..1."""
    return lerp(a[0], b[0], u), lerp(a[1], b[1], u) - h * 4 * u * (1 - u)
def shine(c, x, y, s, a=1.0): poly(c, [(x + math.cos(i * math.pi / 4) * s * (1 if i % 2 == 0 else .20), y + math.sin(i * math.pi / 4) * s * (1 if i % 2 == 0 else .20)) for i in range(8)]); fillc(c, 'FFFBE6', a)
def step24(t, v=9.0, k=.13, up=.06): p = t * v; return ((-k * math.cos(p), -up * max(0, math.sin(p))), (k * math.cos(p), -up * max(0, -math.sin(p))))
SIL = (.10, .05, .16)

# ---------------- 6:03 PM ----------------
def openwater(c, t, u, tod='sunset', z=1.0, arm=True, still=0.0, happy=0.0, mood='scared', look=(0, .15)):
    """The first picture, and the last one."""
    P = pal24(tod); hz = 690
    with Cam(c, z, 700, 690):
        sky24(c, tod, hz)
        if tod == 'sunset': c.save(); c.rectangle(-300, -300, W + 600, hz + 301); c.clip(); sun_(c, 700, hz - 20, 150, t, 1); c.restore()
        sea24(c, t, P, hz, glint=700 if tod == 'sunset' else None, drift=1.1); river24(c, t, 330, 2350, 1950, 700, hz + 22, 64, P)
        if arm: wavearm24(c, 700, hz + 18, 134, t, sil=SIL if tod == 'sunset' else None, lit=1, suck=0, foam=P['foam'], rate=SAME * (1 - still), lean=.0)
    return P
def s_hook(c, t, u, d):
    """He waves. Behind him it stands quite still, and then it waves too."""
    k = u / d; z = lerp(1.05, .97, ease(k)); P = pal24('sunset'); hz = 690; go = ramp(u, 1.55, 1.75)
    with Cam(c, z, 700, 690):
        sky24(c, 'sunset', hz); c.save(); c.rectangle(-300, -300, W + 600, hz + 301); c.clip(); sun_(c, 700, hz - 20, 150, t, 1); c.restore(); sea24(c, t, P, hz, glint=700, drift=1.1); river24(c, t, 330, 2350, 1950, 700, hz + 22, 64, P)
        ripples(c, 700, hz + 18, t, 80, 3, .20, .7, 1.7, P['foam']); wavearm24(c, 700, hz + 18, 134, t if go > 0 else 0, sil=SIL, foam=P['foam'], ring=0, rate=SAME, lean=0 if go else -.0)
        s = lerp(1, .90, ease(k)); a = SAME * t; inwater24(c, lerp(372, 396, k), lerp(905, 868, k), 158 * s, t, P, hands=((-1.30 + .34 * math.sin(a), -1.30), (1.42 + .34 * math.sin(a), -1.30)), mood='scared', look=(0, .2), talk=.9 * abs(math.sin(t * 7)) if u > 1.2 else .5)
    vignette(c, .30)
def s_sunarm(c, t, u, d):
    """Somebody waves back."""
    P = pal24('sunset'); hz = 860
    with Cam(c, lerp(1.0, 1.08, ease(u / d)), 540, 700):
        sky24(c, 'sunset', hz); glow(c, 540, hz - 90, 900, rgb('FFD27A'), .85); c.save(); c.rectangle(-300, -300, W + 600, hz + 300); c.clip(); c.new_path(); c.arc(540, hz - 90, 330, 0, 2 * math.pi); lgrad(c, 0, hz - 420, 0, hz, ((0, 'FFF9E2', 1), (.6, 'FFE9A6', 1), (1, 'FFB85E', 1))); c.fill(); [(c.rectangle(-100, hz - 88 + 26 * i + 4 * math.sin(t + i), W + 200, 3 + 3.2 * i), fillc(c, 'F98A55', .55)) for i in range(4)]; c.restore()
        [line(c, [(x - 26, y - 9 - 4 * math.sin(t * 9 + x)), (x, y), (x + 26, y - 9 - 4 * math.sin(t * 9 + x))], 6, rgb('5A2450')) for x, y in ((250 + 30 * u, 470), (320 + 34 * u, 440), (196 + 30 * u, 424))]
        sea24(c, t, P, hz, glint=540, chop=1.6, n=15); wavearm24(c, 540, hz + 34, 330, t, sil=SIL, foam=P['foam'], rate=SAME)
    vignette(c, .34)
def s_notbeach(c, t, u, d):
    """The beach is down there. Whoever it is, is up here."""
    k = ease(ramp(u, .16, .74)); dy = lerp(-470, 250, k); P, y0 = top24(c, t, 'sunset', dy=dy); umbrella24(c, 250, y0 + 220, 100, .2); towel24(c, 432, y0 + 236, 84, 176, .2); cooler24(c, 560, y0 + 214, 78, .1); ball24(c, 660, y0 + 270, 36, .5)
    topswim24(c, 540, y0 - 330, 60, math.pi, t, mode='wave', foam=P['foam']); wavearm24(c, 540, y0 - 650, 150, t, sil=SIL, foam=P['foam'], rate=SAME)
    if u < .5: cross_(c, 760, y0 + 230, 62, u - .02)
    if k > .9: z = out_back(ramp(u, .74, .92), 2); text(c, '?', 700, y0 - 690, 170 * max(.05, z), SUN_L, stroke=16)
    vignette(c, .36)
def s_beckon(c, t, u, d):
    """Now it wants him to come."""
    P = pal24('sunset'); hz = 640
    with Cam(c, lerp(1.0, 1.05, ease(u / d)), 560, 860):
        sky24(c, 'sunset', hz); c.save(); c.rectangle(-300, -300, W + 600, hz + 301); c.clip(); sun_(c, 780, hz - 6, 150, t, 1); c.restore(); sea24(c, t, P, hz, glint=780, drift=1.1); wavearm24(c, 780, hz + 120, 330, t, mode='beckon', sil=SIL, foam=P['foam']); inwater24(c, 330, 930, 176, t, P, hands=((-1.25, .72), (1.2, .78)), bends=(1, -1), mood='shock', look=(1, -.35), tilt=.05)
    vignette(c, .34)
def props24(c, t, lit, cooler=1, ball=1, extra=1):
    if extra: flamingo24(c, 128, 1172, 170, 0, lit)
    if cooler: cooler24(c, 262, 1186, 104, 0, lit)
    if ball: ball24(c, 352, 1200, 38, .5, lit)
def s_dusk(c, t, u, d):
    """Nobody is on duty."""
    with Cam(c, lerp(1.0, 1.06, ease(u / d)), 420, 860):
        P = shore24(c, t, 'sunset', sunspot=(790, HS24 - 16, 74, 1), glint=790); inwater24(c, 770, 872, 27, t, P, hands=((-1.3 + .34 * math.sin(SAME * t), -1.3), (1.4 + .34 * math.sin(SAME * t), -1.3)), mood='scared', wet=0); wavearm24(c, 860, HS24 + 34, 46, t, sil=SIL, foam=P['foam'], rate=SAME); props24(c, t, P['lit'])
    vignette(c, .30)
def heaven(c, x, y, t, a): [(poly(c, [(x, y), (x + math.cos(q) * 900, y + math.sin(q) * 900), (x + math.cos(q + .12) * 900, y + math.sin(q + .12) * 900)]), fillc(c, 'FFF3C0', .16 * a)) for q in [i * math.pi / 9 + t * .12 for i in range(18)]]
def s_spot(c, t, u, d):
    """The nicest place in the whole sea."""
    with Cam(c, lerp(1.0, 1.10, ease(u / d)), 540, 940):
        P = surf24(c, t, 'sunset', (540, -36, 92), speed=.22); [shine(c, 540 + dx, y, 34 * abs(math.sin(t * 3 + i * 1.7)), .95) for i, (dx, y) in enumerate(((-70, 800), (64, 742), (-20, 900), (96, 960), (-120, 1010)))]
        hero(c, 540, 1236, 380, face=False, pack=False, hands=((-.27, -.13 + .02 * math.sin(t * 9)), (.27, -.13 - .02 * math.sin(t * 9))), feet=((-.09, 0), (.09, 0)))
    vignette(c, .22)
def s_notsafe(c, t, u, d):
    """The water in the gap runs the wrong way."""
    k = ease(ramp(u, .0, .5))
    with Cam(c, lerp(1.10, 1.30, ease(u / d)), 540, 900):
        P = surf24(c, t, 'sunset', (540, -36, 92), speed=.22, calm=1 - .4 * k); current24(c, t, 540, YS24 + 30, 540, 660, 360, 40, P, .95 * k, 46, .75); inwater24(c, 540, lerp(985, 955, u / d), 96, t, P, hands=((-1.5, .5), (1.5, .5)), face=False, deep=1.3, wet=0)
    vignette(c, .22 + .22 * k)
def s_rip(c, t, u, d):
    """That is where all that water goes back out."""
    k = out_cubic(ramp(u, .02, .42)); j = shake(u, .02, 10); v = ease(ramp(u, .16, d * .98)); y = lerp(955, 655, v); r = lerp(96, 10, v ** .8)
    with Cam(c, 1.0, 540, 900, j):
        P = surf24(c, t, 'sunset', (540, -36, 92), speed=.22, calm=.4); wash(c, (.10, .02, .16), .28 * k); current24(c, t, 540, YS24 + 30, 540, 660, 360, 40, P, .95, 46, 1.1)
        flow24(c, [(40, 1094), (300, 1092), (440, 1040), (482, 920), (500, 800)], 62, EMBER, k, t); flow24(c, [(1040, 1094), (780, 1092), (640, 1040), (598, 920), (580, 800)], 62, EMBER, k, t)
        inwater24(c, 540 + 10 * math.sin(t * 12) * (1 - v), y, r, t, P, hands=((-1.2, -1.2 + .3 * math.sin(t * 20)), (1.2, -1.2 - .3 * math.sin(t * 20))), mood='shock', deep=1.3, wet=0, ring=.6)
    vignette(c, .34)
def s_title(c, t, u, d):
    openwater(c, t, u, z=1.12, arm=True); wash(c, (.05, .02, .14), .45); title_words(c, u - .05, 800) if u > .05 else None; vignette(c, .44)

# ---------------- how to get out ----------------
def s_race(c, t, u, d):
    """Lane one: a champion. Lane two: he is not even trying."""
    lgrad(c, 0, 300, 0, 1200, ((0, '2FA9D0', 1), (1, '1C86B8', 1))); c.paint(); R = random.Random(2); c.rectangle(-10, 776, W + 20, 380); lgrad(c, 0, 776, 0, 1156, ((0, '1E6FA8', 1), (1, '144E8A', 1))); c.fill()
    for i in range(34): y = R.uniform(330, 1150); lane = y > 776; v = 1500 if lane else 420; x = (R.uniform(0, 1400) - t * v * R.uniform(.8, 1.1)) % 1400 - 160; line(c, [(x, y), (x + R.uniform(60, 170) * (1.8 if lane else 1), y)], R.uniform(4, 9), (1, 1, 1), .30 if not lane else .42)
    rope24(c, 352, t, 420); rope24(c, 776, t, 420); rope24(c, 1160, t, 420); champ24(c, lerp(560, 420, u / d), 660, 170, t); P = dict(pal24('dawn'), foam=(1, 1, 1)); x = lerp(-260, 860, ease(ramp(u, .1, d)) ** 1.0); [line(c, [(x - 150 - 90 * i, 1010 + 26 * i), (x - 420 - 60 * i, 1010 + 26 * i)], 12, (1, 1, 1), .8) for i in (-2, -1, 0, 1)]
    inwater24(c, x, 950, 118, t, P, hands=((-1.35, -.3), (1.35, -.3 + .2 * math.sin(t * 14))), mood='shock', look=(-.8, -.9), deep=1.25, tilt=-.16, bob=2, wet=0)
    pill(c, 'OLYMPIC SWIMMER', 330, 420, 52, out_back(ramp(u, .02, .2))); pill(c, 'YOU', 150, 842, 52, out_back(ramp(u, .22, .4)), EMBER); vignette(c, .22)
def s_fight(c, t, u, d):
    """The harder he swims, the further away it gets."""
    k = u / d
    with Cam(c, lerp(1.22, .92, k), 540, 700): coast24(c, t, 'sunset', 700, drift=1.6)
    P = pal24('sunset'); a = t * 17; inwater24(c, 540, 930, 150, t, P, hands=((-1.35, .6 - 1.7 * max(-.2, math.sin(a))), (1.35, .6 - 1.7 * max(-.2, -math.sin(a)))), face=False, deep=1.3, bob=2.5); [splash(c, 540 + m * 230, 1128, (t * 2.4 + (m > 0) * .5) % 1 * .7, .32, 3 + m) for m in (-1, 1)]
    cross_(c, 822, 800, 100, u - (on(rip, 10) - .05)); vignette(c, .30)
def diver24(c, x, y, r, t, **k):
    """All of him in the water, seen from the side of the tank: the head is over the line, the rest hangs."""
    s = r / .185; w = s * .05
    for m in (-1, 1): sw = .035 * math.sin(t * 4 + m); hip = (x + m * s * .035, y + s * .40); kn = (x + m * s * .07 + sw * s, y + s * .58); ft = (x + m * s * .06 - sw * s * 1.6, y + s * .76); limb(c, [hip, kn, ft], w * 1.5); c.save(); c.translate(*ft); rr(c, -s * .045, -s * .03, s * .10, s * .055, s * .024); fill_stroke(c, EMBER, w * .42); c.restore()
    limb(c, [(x, y + s * .39), (x, y + s * .235)], s * .185); limb(c, [(x, y + s * .39), (x, y + s * .235)], s * .142, TEAL)
    for m in (-1, 1): h = (x + m * s * (.30 + .02 * math.sin(t * 5)), y + s * (.22 + .03 * math.sin(t * 5 + m))); e = joint(x + m * s * .03, y + s * .235, *h, s * .15, s * .15, m); limb(c, [(x + m * s * .03, y + s * .235), e, h], w * 1.75); limb(c, [(x + m * s * .03, y + s * .235), e, h], w * .98, TEAL); c.new_path(); c.arc(*h, w * .8, 0, 2 * math.pi); fill_stroke(c, EMBER, w * .42)
    head(c, x, y, r, halo=False, **k)
def s_under(c, t, u, d):
    """Nobody pulls at his feet. The whole sea goes sideways."""
    a, b = on(rip, 13), on(rip, 17) - .04; go = ease(ramp(u, b, d + .25)); wl = 610; P = under24(c, t, wl=wl, flow=260 + 900 * go); x = lerp(360, 900, go); y = 500 + 7 * math.sin(t * 2.4)
    c.push_group(); diver24(c, x, y, 118, t, mood='scared' if u < b else 'shock', look=(-.2, .9) if u < b else (-1, -.1), tilt=.0 if u < b else -.14); g = c.pop_group(); c.set_source(g); c.paint(); c.save(); c.rectangle(-300, wl + 4, W + 600, 900); c.clip(); c.set_source_rgba(*rgb('2FA5B8'), .36); c.mask(g); c.restore(); fish(c, 760 - 300 * go, 1010, 120, t, -1, look=-1)
    if u < b + .08: flow24(c, [(620, 720), (620, 860), (620, 1080)], 58, rgb('F0484F'), out_cubic(ramp(u, a - .1, a + .25)), t); cross_(c, 620, 900, 118, u - (on(rip, 15) - .02))
    else: flow24(c, [(120, 1000), (460, 990), (950, 1000)], 74, SUN, out_cubic(ramp(u, b + .06, b + .4)), t)
    vignette(c, .28)
def s_float(c, t, u, d):
    """Like a starfish."""
    P = pal24('dusk'); k = ease(u / d); mixc = mix(P['sea'][2], rgb('2E7FA0'), .5); c.set_source_rgb(*mixc); c.paint(); glow(c, 540, 800, 900, rgb('6FC9D0'), .5); R = random.Random(3); [(c.new_path(), c.move_to(x, y), c.curve_to(x + 40, y - 14, x + 90, y + 12, x + 140, y - 2), c.set_line_cap(cairo.LINE_CAP_ROUND), c.set_line_width(6), c.set_source_rgba(*P['foam'], .25 + .2 * math.sin(t * 2 + i)), c.stroke()) for i in range(26) for x, y in [(R.uniform(-60, 1040), R.uniform(300, 1300))]]
    with Cam(c, lerp(1.0, 1.06, k), 540, 820, rot=.05 * math.sin(t * .9)): ripples(c, 540, 830, t, 380, 4, .95, .7, 2.6, P['foam']); c.push_group(); hero(c, 540, 1150, 640, pack=False, hands=((-.34, -.02), (.34, -.02)), feet=((-.20, -.01), (.20, -.01))); g = c.pop_group(); c.save(); c.translate(54, 84); c.set_source_rgba(.02, .10, .24, .34); c.mask(g); c.restore(); c.set_source_rgba(*P['foam'], .55); [(c.save(), c.translate(11 * math.cos(i * .785), 11 * math.sin(i * .785)), c.mask(g), c.restore()) for i in range(8)]; hero(c, 540, 1150, 640, pack=False, mood='calm', look=(0, -.2), blink=1 if u > .5 else 0, hands=((-.34, -.02 + .012 * math.sin(t * 2)), (.34, -.02 - .012 * math.sin(t * 2))), feet=((-.20, -.01), (.20, -.01))); starfish(c, 196, 640, 62, .3 + .1 * math.sin(t), 'FF8A5C')
    vignette(c, .30)
def s_along(c, t, u, d):
    """Sideways first."""
    P, y0 = top24(c, t, 'sunset', dy=20, tod2='dusk', k=.45); k = ease(ramp(u, .05, on(side, 10))); X = [(540, y0 - 440), (700, y0 - 462), (850, y0 - 440), (925, y0 - 330), (900, y0 - 170), (860, y0 - 40)]; flow24(c, X, 50, rgb('39C46D'), .02 + .98 * k, t); Q = curve24(X, 12); i = min(len(Q) - 2, int(k * .92 * (len(Q) - 1))); a = math.atan2(Q[i + 1][1] - Q[i][1], Q[i + 1][0] - Q[i][0]); umbrella24(c, 190, y0 + 100, 74, .2, .9); towel24(c, 318, y0 + 106, 58, 118, .2, .9); topswim24(c, *Q[i], 62, a + math.pi / 2, t, foam=P['foam']); wavearm24(c, 330, y0 - 690, 100, t, sil=SIL, foam=P['foam'], rate=SAME)
    if u > on(side, 9) - .06: tick_(c, 700, y0 - 560, 64, u - on(side, 9) + .06)
    vignette(c, .30)
def flop24(c, x, y, s, t, u, mood='happy'):
    """Flat on his front on the sand, arms round as much of it as he can get."""
    c.save(); c.translate(x, y); c.rotate(-1.42); hero(c, 0, 0, s, pack=False, mood=mood, look=(0, 0), hands=((-.20, -.20), (.24, -.16)), feet=((-.06, .02), (.10, .03)), blink=0); c.restore()
def s_sand(c, t, u, d):
    """Land."""
    with Cam(c, lerp(1.30, 1.40, ease(u / d)), 470, 1120, 60, -90):
        P = shore24(c, t, 'sunset', 'dusk', .75, glint=820); wavearm24(c, 850, HS24 + 60, 50, t, sil=SIL, foam=P['foam'], rate=SAME); x = lerp(640, 420, ease(ramp(u, 0, .75))); c.save(); c.translate(2 * x, 0); c.scale(-1, 1); (crawl23(c, x, 1190, 330, t, 11, key=0, mood='tired', look=(1, .3)) if u < .78 else None); c.restore(); [drops(c, x + 20, 1080, 70, t, 5) if u < .78 else None]
        if u >= .78: b = 10 * math.exp(-(u - .78) * 9) * math.cos((u - .78) * 40); flop24(c, x + 160, 1196 - abs(b), 330, t, u)
    vignette(c, .30)

# ---------------- by the book ----------------
def s_made(c, t, u, d):
    """He has never liked a beach so much."""
    P = pal24('dusk'); k = ease(u / d)
    with Cam(c, lerp(1.08, 1.0, k), 540, 900):
        shore24(c, t, 'dusk', tower=False); head(c, 540, 872, 222, mood='happy', tilt=.42, halo=False); R = random.Random(4); [(oval(c, 540 + dx * 220, 872 + dy * 220, R.uniform(5, 12), R.uniform(4, 8)), fillc(c, mix(P['sand'][0], (1, 1, 1), .25), .95)) for dx, dy in ((-.72, .44), (-.55, .60), (-.64, .30), (-.40, .66), (.62, .44))]; S = dict(P, sand=[mix(q, (1, 1, 1), .10) for q in P['sand']]); sand24(c, S, 1020, 1200, 10); lump24(c, [(x, 1030 + 10 * math.sin(x / 210 + .6), 20) for x in range(-60, 1160, 60)], S['sand'][0], 3, 0, 1)
        for m in (-1, 1): sq = 5 * math.sin(t * 9 + m); arm3(c, (540 + m * 640, 1230), (540 + m * 500, 1100), (540 + m * (262 - sq), 1046), 250)
    vignette(c, .30)
def s_still(c, t, u, d):
    """Still there."""
    with Cam(c, lerp(1.0, 1.10, ease(u / d)), 640, 860):
        P = shore24(c, t, 'dusk', glint=820); wavearm24(c, 820, 838, 118, t, sil=SIL, foam=P['foam'], rate=SAME); props24(c, t, P['lit']); hero(c, 420, 1170, 400, pack=False, mood='shock' if u > .25 else 'happy', look=(1, -.2), lean=.04, hands=((-.13, .17), (.17, .06))); drops(c, 430, 950, 70, t, 5)
    vignette(c, .34)
def s_means(c, t, u, d):
    """It says so on the sign."""
    k = out_back(ramp(u, .0, .24), 1.5); h = on(safe, 14) - .04
    with Cam(c, lerp(1.04, 1.10, ease(u / d)), 540, 860): P = shore24(c, t, 'dusk', glint=820, tower=False, palms=False); wavearm24(c, 905, 800, 90, t, sil=SIL, foam=P['foam'], rate=SAME); helpsign24(c, 370, 800, 330, t, 1.0, k * (1 + .06 * math.exp(-(u - h) * 6) if u > h else k)); bust(c, 800, 1010, 132, t, hands=((-.95, 1.0), (.95, 1.0)) if u > h else ((-1.0, 3.2), (1.0, 3.2)), pack=False, mood='shock' if u > h else 'calm', look=(-.9, -.4) if u < h else (.7, -.6), halo=False)
    vignette(c, .32)
def s_911(c, t, u, d):
    """First: call."""
    c.save(); shore24(c, t, 'dusk', glint=820); c.restore(); wash(c, (.04, .03, .14), .35)
    def scr(c):
        c.set_source_rgb(*rgb('F3F5FF')); c.paint(); text(c, 'EMERGENCY', 0, -330, 74, rgb('E23A44')); a = on(rule, 3); ds = (a, a + .26, a + .46)
        for i, q in enumerate('911'): z = out_back(ramp(u, ds[i] - .05, ds[i] + .10), 1.6); text(c, q, -150 + 150 * i, 20, 260 * max(.02, z), INK) if z > .05 else None
        c.new_path(); c.arc(0, 290, 104, 0, 2 * math.pi); fillc(c, rgb('39C46D')); c.save(); c.translate(0, 290); c.rotate(-.7); rr(c, -58, -16, 116, 32, 16); fillc(c, PAPER); [(rr(c, m * 44 - 20, -8, 40, 46, 12), fillc(c, PAPER)) for m in (-1, 1)]; c.restore()
    phone(c, 540, 790, .70, .02 * math.sin(t * 3), scr); two_hands(c, 1250); vignette(c, .30)
def ghost24(c, fn, a=.75, col=PAPER, w=9):
    """What he does NOT do: a pale outline of it."""
    c.push_group(); fn(c); g = c.pop_group(); c.set_source_rgba(*col, a); [(c.save(), c.translate(math.cos(i * math.pi / 5) * w, math.sin(i * math.pi / 5) * w), c.mask(g), c.restore()) for i in range(10)]; c.set_source(g); c.paint_with_alpha(.42)
def s_noin(c, t, u, d):
    """Second: do not go in."""
    st = .34; run = ramp(u, 0, st); x = lerp(120, 440, out_cubic(run)); br = u > st
    with Cam(c, lerp(1.10, 1.18, ease(u / d)), 600, 960):
        P = shore24(c, t, 'dusk', glint=820, tower=False); wavearm24(c, 860, 800, 100, t, sil=SIL, foam=P['foam'], rate=SAME); gx = 760
        if u > .38: ghost24(c, lambda c: (inwater24(c, gx, 930, 62, t, P, hands=((-1.3, .3 - 1.3 * max(0, math.sin(t * 9))), (1.3, .3 - 1.3 * max(0, -math.sin(t * 9)))), face=False, ring=0, wet=0, under=0)), .8 * ramp(u, .38, .52), w=5)
        cross_(c, gx, 930, 96, u - .74); hero(c, x, 1150, 400, pack=False, lean=.30 if not br else -.16, mood='cross' if not br else 'shock', look=(1, .2), feet=step24(t, 17, .16, .09) if not br else ((-.12, 0), (.18, -.05 - .02 * math.sin(t * 20))), hands=((-.20, .02), (.20, .02)) if not br else ((-.24, -.06 + .06 * math.sin(t * 22)), (.24, -.06 - .06 * math.sin(t * 22)))); [puff(c, x + 60 + 26 * i, 1156 - 16 * i * math.exp(-(u - st) * 4), 18 - 3 * i, P['sand'][0], .8 * math.exp(-(u - st) * 5)) for i in range(4) if br]
    vignette(c, .32)
def s_floats(c, t, u, d):
    """Third: something that floats."""
    P = pal24('dusk'); wl = 800; c.set_source_rgb(*rgb('F6EBD6')); c.paint(); rrect_(c, 70, 330, 940, 860, 40, rgb('FFFDF6'), 14); c.save(); rr(c, 77, 337, 926, 846, 34); c.clip(); a = on(rule, 13) - .10
    c.rectangle(0, wl, W, 500); lgrad(c, 0, wl, 0, 1190, ((0, '7FE0E6', 1), (1, '2F9CC4', 1))); c.fill(); b = lambda i: 9 * math.sin(t * 3 + i * 1.4); L_ = ((236, lambda y: cooler24(c, 236, y, 210)), (470, lambda y: ball24(c, 470, y, 92, .4 + .1 * math.sin(t * 2))), (706, lambda y: flamingo24(c, 690, y + 10, 220)))
    for i, (x, fn) in enumerate(L_): z = ramp(u, .04 + .09 * i, .22 + .09 * i); fn(lerp(430, wl - 26, ease(z) ** 2) + b(i) * z)
    s_ = ramp(u, .32, .52); y = lerp(420, wl, s_ ** 2) if u < .52 else wl + 300 * ease(ramp(u, .52, .95)); bowling24(c, 890, y, 62, u * 2)
    [(c.new_path(), c.arc(890 + 14 * math.sin(i * 2), wl + 260 - 230 * ((t * .9 + i / 5) % 1), 7, 0, 2 * math.pi), c.set_source_rgba(1, 1, 1, .8), c.set_line_width(4), c.stroke()) for i in range(5) if u > .6]
    Q = [(x, wl + 5 * math.sin(x * .02 + t * 3)) for x in range(60, 1030, 14)]; poly(c, Q + [(1030, 1190), (60, 1190)]); c.set_source_rgba(*rgb('6FD3E0'), .42); c.fill(); line(c, Q, 9, (1, 1, 1), .95); c.restore()
    [tick_(c, x, 560, 44, u - a - .10 * i) for i, x in enumerate((236, 470, 706))]; cross_(c, 890, 560, 40, u - a - .34); vignette(c, .16)

# ---------------- the match ----------------
def thrower(c, x, y, s, u, rel, item, t, tilt=0.0, **k):
    """He throws at the second rel. item(c, x, y, rot) is in his hands until then."""
    w = ease(ramp(u, rel - .34, rel - .10)); f = out_cubic(ramp(u, rel - .06, rel + .08)); lean = -.16 * w * (1 - f) + .30 * f; hx, hy = lerp(.06, -.17, w) * (1 - f) + .30 * f, lerp(.06, -.34, w) * (1 - f) + .02 * f; P = hero(c, x, y, s, pack=False, lean=lean, hands=((hx - .07, hy), (hx + .07, hy + .01)), feet=((-.13, 0), (.13, 0)), **k)
    if u < rel: sx, sy = P['shoulder']; item(c, sx + hx * s, sy + (hy - .10) * s, -.4 * w)
def s_t1a(c, t, u, d):
    """One cooler, over arm."""
    rel = on(t1, 1) + .16; A = (828, 800); v = ramp(u, rel, rel + .52)
    with Cam(c, lerp(1.0, 1.05, ease(u / d)), 560, 880):
        P = shore24(c, t, 'dusk', 'night', .30, glint=820); got = u > rel + .52; props24(c, t, P['lit'], cooler=0)
        wavearm24(c, *A, 118, t, sil=SIL, foam=P['foam'], rate=SAME, k=1 if u < rel + .62 else 1 - ease(ramp(u, rel + .62, rel + .84)))
        thrower(c, 330, 1180, 420, u, rel, lambda c, x, y, r: cooler24(c, x, y, 130, r, P['lit']), t, mood='cross' if u < rel else 'calm', look=(1, -.3))
        if 0 < v < 1: x, y = fly24(v, (440, 860), (A[0] + 6, A[1] - 120), 250); cooler24(c, x, y, lerp(130, 56, v), 7 * v, P['lit'])
        if got: yk = A[1] - 128 + 150 * ease(ramp(u, rel + .62, rel + .84)); c.save(); c.rectangle(0, 0, W, A[1]); c.clip(); cooler24(c, A[0] + 4, yk, 56, .15 * math.sin(t * 9), P['lit']); c.restore()
    vignette(c, .34)
def incoming(c, t, u, land, A, B, h, item, dur=1.0, s0=26, s1=150, spin=9.0):
    """Something comes out of the dark, to B at the second land."""
    v = ramp(u, land - dur, land)
    if 0 < v < 1: x, y = fly24(v, A, B, h); s = lerp(s0, s1, v ** 1.4); item(c, x, y, s, (1 - v) * spin); [line(c, [fly24(max(0, v - .03 - .02 * i), A, B, h), fly24(max(0, v - .06 - .02 * i), A, B, h)], 8 - i, (1, 1, 1), .5 - .12 * i) for i in range(3)]
def s_t1b(c, t, u, d):
    """An hour and a half later."""
    B = (690, 1150)
    with Cam(c, lerp(1.0, 1.06, ease(u / d)), 520, 900):
        P = shore24(c, t, 'night', glint=820); props24(c, t, P['lit'], cooler=0); near = u > d * .55; hero(c, 400, 1180, 420, pack=False, mood='calm' if not near else 'scared', look=(1, -.6) if near else (1, -.1), hands=((-.10, .13), (.12, .12)) if not near else ((-.20, -.05), (.20, -.05)), feet=((-.08, 0), (.08, -.02 * max(0, math.sin(t * 14)))) if not near else None, lean=0 if not near else -.10); incoming(c, t, u, d, (850, 760), B, 520, lambda c, x, y, s, r: bucket24(c, x, y, s, t, r, P['lit'], wet=1), d * .92)
    vignette(c, .36)
def landed(c, t, u, tod, item, x=600, y=1180, z=(1.16, 1.10), mood='shock', hx=250, s=520, force=1.0, look=(1, .5), sp=.75, **k):
    """THUD. It is here, and it slops over."""
    j = 16 * force * math.exp(-u * 9) * math.cos(u * 60)
    with Cam(c, lerp(*z, ease(ramp(u, 0, .4))), 540, 900, 0, j):
        P = shore24(c, t, tod, glint=820); hop = 60 * force * math.sin(math.pi * clamp(u / .28)); hero(c, hx, 1190 - hop, s, pack=False, mood=mood, look=look, hands=((-.22, -.10), (.22, -.10)) if u < .4 else ((-.14, .15), (.15, .10)), lean=-.10, **k); q = 1 + .10 * math.exp(-u * 8) * math.cos(u * 34)
        c.save(); c.translate(x, y); c.scale(1 / q ** .5, q); c.translate(-x, -y); item(c, x, y, P['lit']); c.restore(); splash(c, x, y - 190, u + .05, sp, 6, col=rgb('9FF0F0')); [puff(c, x + m * (120 + 260 * out_cubic(u / .5)), y - 8 - 20 * u, 34 * (1 - ramp(u, 0, .5)), P['sand'][0], .8 * (1 - ramp(u, 0, .5))) for m in (-1, 1)]
    vignette(c, .34)
def s_t1c(c, t, u, d): landed(c, t, u, 'night', lambda c, x, y, l: bucket24(c, x, y, 330, t, .03 * math.sin(t * 4), l, peek=0), x=650)
def s_t1d(c, t, u, d):
    """Seen by the fish at the bottom."""
    c.set_source_rgb(*rgb('0E2E58')); c.paint(); lgrad(c, 0, 300, 0, 1300, ((0, '1C5F96', 1), (1, '0E3A70', 1))); c.paint(); c.new_path(); c.arc(540, 800, 470, 0, 2 * math.pi); fill_stroke(c, rgb('2F8FE0'), 20); c.save(); c.new_path(); c.arc(540, 800, 408, 0, 2 * math.pi); c.clip(); c.save(); c.translate(-60, -40); sky24(c, 'night', 1500); c.restore(); w = lambda q: 1 + .035 * math.sin(t * 4 + q); k = out_cubic(ramp(u, .0, .22)); c.save(); c.translate(540, lerp(1150, 850, k)); c.scale(w(0), w(1.6)); head(c, 0, 0, 205, mood='calm' if u < .5 else 'shock', look=(0, .7), halo=False, tilt=.06 * math.sin(t * 3)); c.restore(); wash(c, rgb('3FD0DC'), .26)
    for i in range(4): v = (t * .5 + i / 4) % 1; c.new_path(); c.arc(540 + 40 * math.sin(i), 800, 60 + 370 * v, 0, 2 * math.pi); c.set_source_rgba(.8, 1, 1, .5 * (1 - v)); c.set_line_width(10); c.stroke()
    fish(c, lerp(130, 700, ease(u / d)), 1040 + 10 * math.sin(t * 5), 190, t, 1, look=1); c.restore(); c.new_path(); c.arc(540, 800, 408, 0, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(16); c.stroke(); vignette(c, .36)
def s_t2a(c, t, u, d):
    """One beach ball, a real serve."""
    rel = on(t2, 1) + .22; A = (828, 800); v = ramp(u, rel, rel + .60); up = ramp(u, .02, rel)
    with Cam(c, lerp(1.0, 1.05, ease(u / d)), 560, 880):
        P = shore24(c, t, 'night', glint=820); l = P['lit']; props24(c, t, l, cooler=0, ball=0); bucket24(c, 590, 1290, 150, t, 0, l); down = ease(ramp(u, rel + .74, rel + .96)); wavearm24(c, *A, 118, t, sil=SIL, foam=P['foam'], rate=SAME, k=1 - down); hit = u > rel - .05
        hero(c, 330, 1180 - 40 * math.sin(math.pi * ramp(u, rel - .2, rel + .2)), 420, pack=False, lean=.22 if hit else -.14, mood='cross' if not hit else 'happy', look=(1, -.5), hands=((-.20, .06), (.27, -.08)) if hit else ((.05, -.30), (-.16, -.30)), feet=((-.13, 0), (.13, 0)))
        if v <= 0: ball24(c, 380, lerp(900, 770, math.sin(math.pi * .5 * up)), 62, t * 3, l)
        elif v < 1: x, y = fly24(v, (420, 800), (A[0] + 4, A[1] - 140), 210); ball24(c, x, y, lerp(62, 26, v), t * 12, l)
        else: c.save(); c.rectangle(0, 0, W, A[1]); c.clip(); ball24(c, A[0] + 16 * math.sin(t * SAME), A[1] - 146 + 170 * down, 26, t * 5, l); c.restore()
    vignette(c, .36)
def s_t2b(c, t, u, d):
    """The answer."""
    with Cam(c, lerp(1.0, 1.06, ease(u / d)), 520, 900):
        P = shore24(c, t, 'night', glint=820); l = P['lit']; bucket24(c, 180, 1240, 160, t, 0, l); lx = d - .30; hero(c, 420, 1180, 420, pack=False, mood='scared', look=(1, -.7), hands=((-.10, -.30), (.24, -.28)) if u > .3 else ((-.13, .15), (.14, .13)), feet=step24(t, 12, .06, .05)); incoming(c, t, u, d, (850, 760), (700, 1120), 500, lambda c, x, y, s, r: bowl24(c, x, y, s, t, r, l), d * .95, 26, 165, 7)
    vignette(c, .36)
def s_t2c(c, t, u, d):
    """They look at each other."""
    P = pal24('night'); k = ease(ramp(u, 0, .3)); b = 1 if d * .52 < u < d * .52 + .11 else 0; j = 14 * math.exp(-u * 10) * math.cos(u * 55)
    with Cam(c, lerp(1.10, 1.0, k), 540, 860, 0, j):
        shore24(c, t, 'night', glint=820); sand24(c, dict(P, sand=[mix(q, (1, 1, 1), .05) for q in P['sand']]), 1120, 1000); head(c, 720, 740, 165, mood='shock', look=(-.6, .3), halo=False, blink=b, tilt=-.06); c.save(); c.translate(470, 1170); c.scale(760, 760); ink = mink(.9)
        def glass_(): path(c, ('M', -.30, -.93), ('C', -.62, -.78, -.66, -.20, -.32, 0), ('L', .32, 0), ('C', .66, -.20, .62, -.78, .30, -.93), 'Z')
        glass_(); fillc(c, 'BFEAF5', .9); c.save(); glass_(); c.clip(); c.save(); c.scale(1 / 760, 1 / 760); head(c, 190, -400, 250, mood='shock', look=(-.6, .3), halo=False, blink=b, tilt=-.06); c.restore(); slosh24(c, -.7, .7, -.86 + .02 * math.exp(-u * 4), .9, t, .012, .9) if False else None; c.new_path(); c.move_to(-.7, .1); [c.line_to(-.7 + 1.4 * i / 14, -.855 + .012 * math.sin(i * .9 + t * 5)) for i in range(15)]; c.line_to(.7, .1); c.close_path(); c.set_source_rgba(*rgb('45C3D6'), .42); c.fill(); [oval(c, -.36 + .12 * i, -.02, .10, .06) or fillc(c, ('FFB3C7', 'FFE08A', 'B7A6F5')[i % 3]) for i in range(7)]; fish(c, -.20 + .02 * math.sin(t * 2), -.42 + .02 * math.sin(t * 3), .46, t, 1, look=1) if not b else fish(c, -.20 + .02 * math.sin(t * 2), -.42, .46, t, 1, look=1); c.restore()
        c.new_path(); c.arc(-.12, -.46, .36, math.pi * .85, math.pi * 1.22); c.set_source_rgba(1, 1, 1, .8); c.set_line_width(.04); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); glass_(); c.set_source_rgb(*ink); c.set_line_width(.026); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); rr(c, -.34, -.98, .68, .075, .035); fill_stroke(c, rgb('DDF6FF'), .026, ink); dribble24(c, 0, -.93, .7, t, 5, 6, .9); c.restore()
    vignette(c, .30)
def heap(c, t, l, n=9):
    """What he has by now. Everything is full."""
    T_ = ((lambda: dhelm24(c, 74, 1128, 142, t, 0, l)), (lambda: bucket24(c, 196, 1212, 128, t, 0, l)), (lambda: boot24(c, 468, 1222, 104, t, 0, l)), (lambda: bowl24(c, 66, 1226, 112, t, 0, l)), (lambda: boot24(c, 880, 1246, 108, t, 0, l, 'FF7AB0')), (lambda: bowl24(c, 1000, 1262, 120, t, 0, l)), (lambda: bucket24(c, 338, 1230, 112, t, 0, l)))
    [f() for f in T_[:n]]
def s_t3a(c, t, u, d):
    """A long rally."""
    with Cam(c, 1.0, 540, 900):
        P = shore24(c, t, 'night', glint=820); l = P['lit']; A = (840, 800); wavearm24(c, *A, 118, t, sil=SIL, foam=P['foam'], rate=SAME * 1.4); heap(c, t, l, 1 + int(clamp(u / d) * 6)); q = (u * 2.6) % 1; hero(c, 360, 1180, 420, pack=False, lean=.22 if q < .4 else -.12, mood='cross', look=(1, -.4 + .8 * (q > .5)), hands=((.22, -.02), (.28, .02)) if q < .4 else ((-.12, -.30), (.02, -.32)), feet=((-.13, 0), (.13, 0)))
        OUT = (lambda x, y, s, r: ring24(c, x, y, s * .45, r, l), lambda x, y, s, r: flamingo24(c, x, y, s * 1.2, r * .4, l), lambda x, y, s, r: noodle24(c, x, y, s * 1.5, r, l), lambda x, y, s, r: ball24(c, x, y, s * .4, r, l)); IN_ = (lambda x, y, s, r: dhelm24(c, x, y, s, t, r, l), lambda x, y, s, r: boot24(c, x, y, s, t, r, l), lambda x, y, s, r: bucket24(c, x, y, s, t, r, l), lambda x, y, s, r: bowl24(c, x, y, s, t, r, l))
        for i in range(8):
            v = (u - .30 * i + .55) / .78
            if 0 < v < 1: x, y = fly24(v, (440, 860), (A[0], A[1] - 90), 330 + 60 * (i % 3)); OUT[i % 4](x, y, lerp(130, 46, v), 6 * v)
            v = (u - .30 * i + .36) / .78
            if 0 < v < 1: x, y = fly24(v, (A[0], A[1] - 80), ((640, 200, 90, 780, 430)[i % 5], 1180), 430 + 70 * (i % 2)); IN_[i % 4](x, y, lerp(40, 140, v), 7 * (1 - v))
    vignette(c, .36)
def s_t3b(c, t, u, d):
    """And now this."""
    land = on(t3, 12) - .06; v = ramp(u, land - .55, land); after = u - land; j = 24 * math.exp(-after * 8) * math.cos(after * 58) if after > 0 else 0
    with Cam(c, lerp(1.0, 1.04, ease(u / d)), 540, 960, 0, j):
        P = shore24(c, t, 'night', glint=820); l = P['lit']; hero(c, 200, 1150, 400, pack=False, mood='cross' if after < 0 else 'shock', look=(.6, -.9) if after < 0 else (1, .2), lean=-.05 if after < 0 else -.14, hands=((-.13, .16), (.14, .15)) if after < 0 else ((-.22, -.06), (.22, -.06))); heap(c, t, l)
        soft(c, 640, 1176, 330 * max(.12, v), 46 * max(.12, v), (.02, .02, .10), .8); y = lerp(-420, 1184, v ** 2); q = 1 + .12 * math.exp(-max(0, after) * 8) * math.cos(after * 30) if after > 0 else 1; c.save(); c.translate(640, y); c.scale(1 / q ** .5, q); tub24(c, 0, 0, 520, t, 0 if after > 0 else .10 * math.sin(u * 9), l); c.restore()
        if after > 0: splash(c, 640, 990, after + .04, .80, 9, 8, rgb('9FF0F0'), 1.1, 1.15); soundword(c, 'THUD', 660, 640, 150, SUN_L, after, 1.0, 30, -30, -.08)
    vignette(c, .36)

# ---------------- 7:10 AM ----------------
def s_sun(c, t, u, d):
    """Thirteen hours on the sand."""
    SUNNY[0] = 1.0
    with Cam(c, lerp(1.0, 1.05, ease(u / d)), 460, 960):
        P = shore24(c, t, 'dawn'); l = 1.0; wavearm24(c, 832, 818, 118, t, lit=1, suck=0, sil=mix(rgb('B8546E'), P['sea'][1], .15), foam=P['foam'], rate=SAME * .8); tub24(c, 690, 1160, 480, t, 0, l); heap(c, t, l, 2); boot24(c, 884, 1246, 108, t, 0, l, 'FF7AB0'); bowl24(c, 1000, 1262, 120, t, 0, l); boot24(c, 492, 1222, 104, t, 0, l); bowl24(c, 66, 1226, 112, t, 0, l); sit(c, 330, 1214, 320, t, mood='tired', look=(.9, 0))
    rays(c, -160, 420, t, .10, 18); vignette(c, .12)
def s_squint(c, t, u, d):
    """Wait."""
    SUNNY[0] = 1.0; w = u > d - .46
    with Cam(c, lerp(1.0, 1.08, ease(u / d)), 480, 860): shore24(c, t, 'dawn', tower=False); tub24(c, 950, 1160, 420, t); bust(c, 440, 880, 205, t, hands=((-1.0, 3.2), (.62, -.10)) if not w else ((-1.0, 3.2), (1.05, .35)), bends=(1, -1), pack=False, mood='calm' if not w else 'shock', look=(1, 0), halo=True, blink=0)
    vignette(c, .14)
def s_who1(c, t, u, d):
    """TWEEET."""
    b = ramp(u, .10, .16); j = 5 * math.sin(t * 90) * b
    with Cam(c, lerp(1.0, 1.10, ease(u / d)), 540, 800, j): P = pal24('dawn'); sky24(c, 'dawn', 1100); sea24(c, t, P, 1100, n=10); octohead24(c, 540, 330, 900, t, mood='worried', look=(0, 1), whistle_=1, blow=max(.03, b), zinc=True)
    soundword(c, 'TWEEEET!', 540, 480, 150, SUN_L, u - .10, 1.4, 0, -30, -.06, .22, 1, .03); vignette(c, .20)
def wv(t, a=0.0): w = .46 * math.sin(t * SAME); return [(.70, .55), (1.40, .50), (1.78 + .2 * w, -.42), (1.86 + 1.1 * w, -1.55)]
def full24(c, x, y, r, t, P, water, tip=0.0, **f):
    """Eight arms, and all of them are busy."""
    ob = lambda i, a=.05: a * math.sin(t * 2 + i); A = {7: wv(t), 0: [(-.70, .55), (-1.42, .58), (-1.95, -.10), (-1.72, -1.02 + ob(0))], 1: [(-.62, .66), (-1.30, 1.10), (-2.10, .70), (-2.30, -.05 + ob(1))], 6: [(.62, .66), (1.30, 1.10), (2.05, .78), (2.28, .12 + ob(6))], 2: [(-.45, .78), (-.95, 1.35), (-1.52, 1.20), (-1.55, .72 + ob(2))], 5: [(.45, .78), (.95, 1.35), (1.50, 1.20), (1.52, .74 + ob(5))]}
    H_ = {0: lambda c, X, Y, a: cooler24(c, X, Y - r * .34, r * .92, .06 * math.sin(t * 3)), 1: lambda c, X, Y, a: ball24(c, X + r * .02, Y - r * .40, r * .36, .4 + .2 * math.sin(t * 2)), 6: lambda c, X, Y, a: flamingo24(c, X - r * .05, Y - r * .16, r * 1.0, .05 * math.sin(t * 3)), 2: lambda c, X, Y, a: binoc24(c, X, Y - r * .14, r * .50, .15), 5: lambda c, X, Y, a: ring24(c, X, Y - r * .18, r * .42, .3)}
    return octo24(c, x, y, r, t, arms=A, hold=H_, water=water, foam=P['foam'], order=[1, 6, 0, 2, 5, 7], **f)
def s_who2(c, t, u, d):
    """The other lifeguard."""
    P = pal24('dawn'); hz = 640; k = ease(ramp(u, 0, d)); up = 70 * (1 - out_back(ramp(u, 0, .3), 1.4))
    with Cam(c, lerp(1.10, 1.0, k), 540, 800): sky24(c, 'dawn', hz); sea24(c, t, P, hz, n=18); full24(c, 540, 770 + up + 6 * math.sin(t * 2), 176, t, P, 1100, mood='worried', look=(0, .4), sweat=.8)
    vignette(c, .10)
def s_who3(c, t, u, d):
    """It has not slept either."""
    with Cam(c, lerp(1.0, 1.10, ease(u / d)), 540, 820): P = pal24('dawn'); sky24(c, 'dawn', 760); sea24(c, t, P, 760, n=14); octo24(c, 540 + 5 * math.sin(t * 26), 905, 336, t, arms={3: [(-.42, .80), (-.95, 1.05), (-.80, .72), (-.26, .74)], 4: [(.42, .80), (.95, 1.05), (.80, .72), (.26, .74)]}, skip=(0, 1, 2, 5, 6, 7), neck=0, w0=.30, w1=.18, mood='worried', look=(0, .55), sweat=1, blink=1 if .55 < u < .64 else 0)
    vignette(c, .14)
def s_first1(c, t, u, d):
    """It has the same sign."""
    P = pal24('dawn'); hz = 640
    with Cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 820):
        sky24(c, 'dawn', hz); sea24(c, t, P, hz, n=18); p = .10 * abs(math.sin(t * 7)); octo24(c, 760, 830, 165, t, arms={0: [(-.70, .55), (-1.20, .95), (-1.62, .72), (-1.72 - p, .22)], 7: wv(t), 2: [(-.45, .75), (-1.20, 1.55), (-2.0, 1.60), (-2.42, 1.35)]}, water=1130, foam=P['foam'], mood='worried', look=(-1, -.1), talk=abs(math.sin(t * 9)), skip=(1, 6), order=[2, 7]); helpsign24(c, 330, 800, 290, t, 1, out_back(ramp(u, 0, .22), 1.4), post=0); tentacle24(c, [(760 - .6 * 165, 830 + .6 * 165), (600, 1000), (520 - 20 * math.sin(t * 7), 930), (505 - 24 * math.sin(t * 7), 850)], 70, 34, 1, 1, -1, 1.15); line(c, [(330, 1000), (330, 1110)], 46, INK); line(c, [(330, 1000), (330, 1110)], 24, rgb('B98A5E'))
    vignette(c, .10)
def s_first2(c, t, u, d):
    """What it saw at 6:03."""
    with Cam(c, lerp(1.35, 1.45, ease(u / d)), 540, 830, 0, -20): P = coast24(c, t, 'sunset', 720, drift=.8); inwater24(c, 540, 850, 74, t, P, hands=((-1.30 + .34 * math.sin(SAME * t), -1.30), (1.42 + .34 * math.sin(SAME * t), -1.30)), face=False, wet=0, deep=1.3)
    binomask24(c, out_cubic(ramp(u, -.05, .16)), 318, 800); vignette(c, .20)
def s_first3(c, t, u, d):
    """Somebody needs help!"""
    P = pal24('sunset'); hz = 640; k = ramp(u, .16, .30); g = out_back(ramp(u, .22, .46), 1.4)
    with Cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 820):
        sky24(c, 'sunset', hz); c.save(); c.rectangle(-300, -300, W + 600, hz + 301); c.clip(); sun_(c, 250, hz - 10, 130, t, 1); c.restore(); sea24(c, t, P, hz, n=18, glint=250); A = {2: [(-.45, .75), (-1.25, 1.05), (-1.15, .55), (-.62, lerp(.16, .95, k))]}
        if g > .02: A[7] = [(.70, .55), (1.40, .55 - .05 * g), (1.78, lerp(.8, -.42, g)), (1.86 + .5 * math.sin(t * SAME) * g, lerp(1.0, -1.55, g))]
        octo24(c, 540, 850, 200, t, arms=A, hold={2: lambda c, X, Y, a: binoc24(c, lerp(540, X, k), lerp(842, Y, k), 200, 0)}, water=1160, foam=P['foam'], mood='worried' if k < .5 else 'gasp', look=(0, .2), talk=1 if k > .5 else 0, order=[7, 2] if g > .02 else [2])
    if u > .16: soundword(c, '!', 262, 560, 230, SUN_L, u - .16, 1.4, 0, -20, -.08)
    vignette(c, .24)
def sheet24(c):
    """Its notes."""
    ink = rgb('2B2F5C'); red = rgb('E23A44'); text(c, 'PATIENT', 50, 17, 14, ink); line(c, [(8, 22), (92, 22)], 1.6, ink)
    c.save(); c.translate(0, 0); lgrad(c, 0, 48, 0, 62, ((0, 'FFE2A8', 1), (1, 'F2C27E', 1))); c.rectangle(6, 50, 88, 12); c.fill(); line(c, [(6, 50), (94, 50)], 1.4, ink); fish(c, 25, 43, 24, 0, 1, 'FF8A3D', 1, sad=1, flat=1); text(c, '=', 50, 47, 20, ink); hero(c, 74, 51, 26, pack=False, mood='sad', limb_w=1.5); c.restore()
def s_13(c, t, u, d):
    """A fish on the sand."""
    P = pal24('dawn'); sky24(c, 'dawn', 700); sea24(c, t, P, 700, n=16); b = on(end, 7) - .06
    with Cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 780, rot=.012 * math.sin(t * 2)):
        def fn(c):
            sheet24(c); k = ramp(u, b, b + .24); text(c, 'OUT OF WATER', 50, 80, 12.5, rgb('2B2F5C')); z = out_back(k, 1.8)
            if z > .03: text(c, '13 HOURS', 50, 104, 21 * z, rgb('E23A44')); [line(c, [(14 + 72 * clamp((k - .5) * 2), 110 + q), (14, 109 + q)], 1.8, rgb('E23A44')) for q in (0, 4) if k > .5]
        clip24(c, 540, 800, 590, -.03, 1, fn)
        tentacle24(c, [(-80, 1330), (60, 1190), (150, 1080), (232, 1010)], 120, 62, 1, 1, -1, 1.1); tentacle24(c, [(1180, 1240), (1040, 1130), (930, 1060), (848, 985)], 120, 62, 1, 1, 1, 1.1)
    vignette(c, .12)
def s_good(c, t, u, d):
    """A tap on the shoulder."""
    SUNNY[0] = 1.0; k = out_cubic(ramp(u, .02, .30)); tap = 16 * abs(math.sin(u * 15)) * (u > .28); turn = u > .42; rg = ease(ramp(u, .62, .92))
    with Cam(c, lerp(1.0, 1.06, ease(u / d)), 480, 880):
        shore24(c, t, 'dawn', tower=False); tub24(c, 900, 1190, 380, t); bust(c, 440, 900, 190, t, pack=False, mood='calm' if not turn else 'shock', look=(-.6, .1) if not turn else (1, -.2), halo=False)
        tentacle24(c, [(1240, 700), (lerp(1240, 1000, k), 640), (lerp(1240, 800, k), 860), (lerp(1240, 652, k), 1150 - tap)], 130, 64, 1, 1, 1, 1.15)
        if rg > .01: ring24(c, 520, lerp(360, 640, rg), 150, .3); tentacle24(c, [(1240, 420), (1000, lerp(200, 420, rg)), (760, lerp(180, 440, rg)), (624, lerp(330, 600, rg))], 110, 58, 1, 1, 1, 1.15)
    vignette(c, .12)
def s_rescue(c, t, u, d):
    """Off we go."""
    SUNNY[0] = 1.0; k = ease(ramp(u, .0, d + .1)); x, y = lerp(470, 900, k), lerp(1176, 1120, k)
    with Cam(c, 1.0, 540, 920):
        P = shore24(c, t, 'dawn'); tub24(c, 640, 1010, 330, t); dhelm24(c, 420, 990, 110, t); furrow24(c, 60, 1160, x - 60, y - 6, P, 18, 60)
        tentacle24(c, [(1300, 640), (1180, 760), (lerp(1010, 1120, k), 960), (x + 190, y - 120), (x + 60, y - 118)], 104, 74, 1, .8, 1, 1.0)
        c.save(); c.translate(x, y); c.rotate(-1.40 + .03 * math.sin(t * 17)); hero(c, 0, 0, 520, pack=False, mood='shock', look=(.3, .7), hands=((-.16, -.33 + .03 * math.sin(t * 20)), (.15, -.34 - .03 * math.sin(t * 20))), feet=((-.05, .02), (.10, .02)), talk=.9); c.restore()
        tentacle24(c, [(x + 66, y - 112), (x - 30, y - 132), (x - 118, y - 84), (x - 122, y + 22), (x - 40, y + 52)], 78, 56, 1, .8, -1, 1.1); [puff(c, x - 330 - 70 * i, y + 34 - 30 * abs(math.sin(i + t * 9)), 30 - 5 * i, P['sand'][0], .8) for i in range(4)]
    vignette(c, .12)
def s_last(c, t, u, d):
    """The first picture, by daylight."""
    SUNNY[0] = 1.0; k = u / d; P = pal24('dawn'); hz = 690; a = SAME * t
    with Cam(c, lerp(1.0, 1.05, k), 700, 690):
        sky24(c, 'dawn', hz); sea24(c, t, P, hz, drift=1.1); river24(c, t, 330, 2350, 1950, 700, hz + 22, 64, P); w = .46 * math.sin(a); octo24(c, 762, 796, 118, t, arms={7: [(.70, .55), (1.25, .30), (1.40, -.7), (1.45 + 1.1 * w, -1.75)], 0: [(-.70, .55), (-1.15, .95), (-1.55, 1.10), (-1.75, 1.35)]}, water=925, foam=P['foam'], mood='happy', look=(0, .3), sweat=0)
        s = lerp(1.0, .93, ease(k)); X, Y = lerp(366, 380, k), lerp(905, 880, k); inwater24(c, X, Y, 158 * s, t, P, hands=((-1.30 + .34 * math.sin(a), -1.30), (1.42 + .34 * math.sin(a), -1.30)), mood='scared', look=(0, .2), talk=.9 * abs(math.sin(t * 7)))
    g = ramp(u, d - .16, d)
    if g > .01: lump24(c, [(x, lerp(2300, 700, ease(g)) + 60 * math.sin(x * .01 + 2), 190) for x in range(-200, 1400, 120)], (1, .99, .95), 4, t, 1); c.rectangle(-10, lerp(2300, 700, ease(g)), W + 20, 2600); fillc(c, (1, .99, .95))
    vignette(c, .12)

SHOTS = [(0, s_hook), (hook.at(11) - .08, s_sunarm), (hook.at(15) - .06, s_notbeach), (do.t0 - .08, s_beckon), (call.t0 - .06, s_dusk), (call.at(3) - .06, s_spot), (call.at(11) - .08, s_notsafe), (call.at(16) - .08, s_rip), (title.t0 - .10, s_title),
         (rip.t0 - .06, s_race), (rip.at(8) - .08, s_fight), (rip.at(12) - .08, s_under), (side.t0 - .06, s_float), (side.at(2) - .08, s_along), (side.at(11) - .08, s_sand), (safe.t0 - .06, s_made), (safe.at(3) - .08, s_still), (safe.at(9) - .08, s_means),
         (rule.t0 - .06, s_911), (rule.at(4) - .08, s_noin), (rule.at(10) - .08, s_floats), (t1.t0 - .06, s_t1a), (t1.at(4) - .30, s_t1b), (t1.at(8) - .06, s_t1c), (t1.at(10) - .08, s_t1d), (t2.t0 - .06, s_t2a), (t2.at(5) - .22, s_t2b), (t2.at(9) - .08, s_t2c),
         (t3.t0 - .06, s_t3a), (t3.at(8) - .20, s_t3b), (sun.t0 - .06, s_sun), (sun.at(5) - .08, s_squint), (who.t0 - .10, s_who1), (who.at(4) - .10, s_who2), (who.at(8) - .08, s_who3), (first.t0 - .06, s_first1), (first.at(4) - .36, s_first2), (first.at(7) - .06, s_first3), (end.t0 - .06, s_13), (end.at(9) - .22, s_good), (end.at(11) - .08, s_rescue), (end.t1 - .04, s_last)]
START = {f.__name__: a for a, f in SHOTS}
STARTS = [a for a, _ in SHOTS] + [TOTAL]
DAY = {'s_sun', 's_squint', 's_who1', 's_who2', 's_who3', 's_first1', 's_13', 's_good', 's_rescue', 's_last'}
LABEL = {'s_spot': 'EARLIER', 's_notsafe': 'EARLIER', 's_rip': 'EARLIER', 's_first2': 'YESTERDAY', 's_first3': 'YESTERDAY'}

def draw(c, t):
    c.set_source_rgb(*rgb('0B0E2A')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; nm = f.__name__; _now[0] = nm; SUNNY[0] = 0.0
    c.save(); f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i]); c.restore(); SUNNY[0] = 0.0
    if nm in LABEL: a = START['s_spot' if LABEL[nm] == 'EARLIER' else 's_first2']; k = out_back(clamp((t - a) / .22), 1.5); w = 250; rrect_(c, 540 - w, 154, 2 * w, 120, 40, INK, 0); text(c, LABEL[nm], 540, 242, 76 * max(.05, k), SUN_L)
    elif nm != 's_title': night_clock(c, CLOCK(t), M0, M1, pulse=.5 + .5 * math.sin(t * 5) if nm in DAY else 0)
    draw_caption(c, CH, t, CAP_Y)

if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2))
    m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet':
        P_ = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P_ * 10:P_ * 10 + 10], f'out/ep24_s{P_}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
