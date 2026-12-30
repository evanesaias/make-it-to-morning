"""Episode 49. No twist, a real ending. "The walk home takes twelve minutes. Frostbite takes ten." At a wind chill of forty below, bare skin can freeze in ten minutes, and one doesn't feel it when it turns white: somebody else has to say it. So he does not walk home, he walks to the next door, in a street where he has lived for six years and never knocked. Everybody looks at his nose ("Still red."), everybody puts something on him, and everybody calls the next house, whose light goes on. The last two streetlights are broken, and there somebody stands with a light. Nobody has called him. In the morning he brings it all back, and a walk of twelve minutes takes him all day.
For people who watch twice: the last two streetlights are dark because he still has the ladder (on the old man's shelf stands a box: BULBS 11 + 12). In the last picture there are twelve lights. BEWARE is only half of what the sign says. The man in the pink robe has waved at him for six years. On the girl's wall hang all the notes that he has written to her. The three golden pillars are porch lights, and there is a fourth one, where no house is. His nose is the only red thing in the film, and the ribbon.
python3 ep49.py sheet 0.. | at out.jpg 1.2 3 | big out.jpg 1.2 | render out.mp4 a b | shots | words"""
import sys
from assets_walk import *
from follow import night_tag, follow_button

NIGHT = 49
PLAN = [('hook', .10, .24), ('bus', .12, .18), ('lamps', .14, .34), ('nose', .14, .24), ('knock', .14, .82), ('one', .62, .22), ('scarf', .14, .40), ('two', .46, .36), ('head', .12, .34), ('three', .74, .36), ('mitts', .12, .52), ('light', .20, .46), ('home', .18, .36), ('morn', .20, .24), ('end', .18, 2.10)]
L, TOTAL = timeline('ep49', PLAN); TOTAL = round(TOTAL * 30) / 30; CH = caption_chunks(L); CH = [ch for ch in recut(CH, {'head': {4: 2}, 'light': {20: None}}) if not (ch['key'] == 'lamps' and ch['words'][0][1] > L['lamps'].at(7) - .05)]
hook, bus, lamps, nose, knock, one, scarf, two, head_, three, mitts, light, home, morn, end = [L[k] for k, _, _ in PLAN]
SAY['soft'] = SAY['narrator']; SAY['bear'] = rgb('FFA8CC'); SAY['drums'] = rgb('C9F06A'); SAY['ladder'] = rgb('9CC8FF')
M0, M1 = 1291, 1932      # 9:31 PM to 8:12 AM: North Dakota in January
CLOCK = clock([(0, 1291), (bus.t0, 1291), (lamps.t0, 1292), (nose.t0 - .121, 1292.9), (nose.t0 - .12, 1294), (nose.at(6) - .11, 1294.9), (nose.at(6) - .10, 1295), (knock.t0, 1296), (one.t0, 1297), (one.t1, 1298), (scarf.at(9) - .101, 1299), (scarf.at(9) - .10, 1325), (scarf.at(16) - .101, 1326), (scarf.at(16) - .10, 1328), (two.t0 - .461, 1329), (two.t0 - .46, 1331), (head_.at(5), 1333), (three.t0 - .741, 1334), (three.t0 - .74, 1364), (mitts.t0 - .10, 1366), (light.t0 - .141, 1367), (light.t0 - .14, 1406.4), (light.t1, 1409), (home.t0 - .141, 1409.6), (home.t0 - .14, 1411), (morn.t0 - .161, 1411.9), (morn.t0 - .16, 1932), (morn.at(8), 1933), (end.t0, 1961), (end.at(4) - .121, 1962), (end.at(4) - .12, 1990), (TOTAL, 1990)])
DAY = lambda t: None
START = {}; _now = ['']
def on(l, i): return l.at(i) - START[_now[0]]
def off(l, i): return l.words[i][2] - START[_now[0]]
def blinks(u, *ts, d=.11): return 1.0 if any(q < u < q + d for q in ts) else 0.0
def hit(u, a, k=14, f=46): return math.exp(-(u - a) * k) * math.cos((u - a) * f) if u >= a else 0.0
def pop(u, a, d=.20, k=1.8): return max(0.0, out_back(ramp(u, a, a + d), k)) if u > a else 0.0
def push(c, u, d, z0, z1, x=540, y=800, sx=540, sy=800, rot=0): return view(c, lerp(z0, z1, ease(u / max(.01, d))), x, y, sx, sy, rot)
def st49(v, X, Z): x, y = v.P(X, 0, Z); return x, y, v.k(Z)
# ---------------- twelve and ten ----------------
C0, C1 = .22, .092      # when he counts the lights
def s_first49(c, t, u, d):
    """The first picture, and the last one. He has not started yet."""
    v = Street49(z=lerp(-1.0, 1.6, ease(u / d))); street49(c, t, v); drift49(c, t, 860, 1240, .35, 14, 3, 1000)
    K_ = [clamp((u - C0 - C1 * i) / .16) for i in range(12)]
    x, y, k = st49(v, 0, 12.5); back49(c, x, y, 1.9 * k * 1.32, t, sway=0, tilt=.02 * math.sin(t * 21)); puffs49(c, x + 74, y - 2.0 * k, 34, t, 4, 34, .45)
    for n, m, Z in LAMPS:
        kk = out_back(K_[n - 1], 2.0) if K_[n - 1] > 0 else 0
        if kk > .02: a, b = v.P(m * 5.4, 6.0, Z); q = v.k(Z); s_ = (26 + 1.15 * q) * kk; text(c, str(n), a, b + s_ * .36, s_, SUN_L if n < 11 else rgb('FF9A6A'), stroke=max(4, s_ * .13))
def s_ten49(c, t, u, d):
    """Two lights short."""
    q = on(hook, 8) + .02; n = lerp(3.2, 10, clamp(u / q) ** .92); fr = ramp(u, q, q + .10); j = 9 * hit(u, q, 9, 60)
    with view(c, lerp(1.0, 1.10, ease(ramp(u, q, d))), 540, 860, 540 + j, 860): map49(c, t, cam=(n - 1.05) * 172, me=n, ice=ramp(u, q, q + .16), walk=0 if u > q else 1.25, frost_to=n - (.9 if u < q else .55), size=150)
    if u > q: k = pop(u, q + .04, .18); rr(c, 600, 700, 330 * k, 128 * k, 30); fs48(c, 'E9F9FF', 10); text(c, '10 MIN', 600 + 165 * k, 700 + 92 * k, 84 * k, rgb('2A5AA8')); soundword(c, 'CLINK!', 330, 730, 84, rgb('BFE8FF'), u - q, .7, -10, -50, -.12)
def s_lastbus49(c, t, u, d):
    """It does not come back."""
    v = Street49(z=6); street49(c, t, v); Z = lerp(21, 52, clamp(u / d) ** 1.25); x, y, k = st49(v, -.6, Z); puffs49(c, x - 1.0 * k, y, 1.0 * k, t, 8, -20, .55); bus49(c, x, y, 2.9 * k, t); [glow(c, x + m * 1.2 * k, y + .4 * k, 1.8 * k, rgb('FF8A3A'), .4) for m in (-1, 1)]
    x, y, k = st49(v, .4, 18.0); w = (.20 + .03 * math.sin(t * 13), -.25) if u < .85 else (lerp(.20, .17, ease(ramp(u, .85, 1.15))), lerp(-.25, .20, ease(ramp(u, .85, 1.15)))); back49(c, x, y, 2.5 * k, t, wave=w, tilt=.10 * ease(ramp(u, .9, 1.2))); drift49(c, t, 860, 1240, .4, 14, 3, 1100)
def s_sign49(c, t, u, d):
    """It is what it feels like that counts."""
    a, b = on(bus, 7), on(bus, 11); wob = .012 * math.sin(t * 9) + .03 * hit(u, a, 5, 20)
    with push(c, u, d, 1.0, 1.06, 560, 760):
        street49(c, t, Street49(x=-2.2, z=4)); x, y = 640, 1500; s_ = 1210
        stop49(c, x, y + 70, s_, t, 0.0 if u < .16 else .10 if u < a - .06 else .30 if u < b - .30 else .34 if u < b - .02 else .50 + (u - b), 1.0, wob); (glow(c, 640, 830, 420, rgb('7AD4FF'), .35 * ramp(u, b, b + .1)) if u > b else None)
        cold49(c, 196, 1050, 118, t, nose=.35 * ramp(u, b, d), mood='shock' if u > b else 'cold', look=(.9, -.9), shiver=1, hands=((-.72, -.95) if u > a else (-1.0, 2.9), (1.0, 2.9)), bends=(1, -1)); drift49(c, t, 420, 1240, .8 if u > a else .45, 26, 6, 1700)
def s_bare49(c, t, u, d):
    """Covered, covered, covered."""
    q = on(bus, 16) - .04
    with push(c, u, d, 1.0, 1.07, 540, 760):
        side49(c, t, x0=0, n0=2, post=False); cold49(c, 540, 680, 216, t, nose=.45 * ramp(u, q, d), mood='calm' if u < q else 'scared', look=(0, .1), hands=((-1.62, 1.72), (1.62, 1.72)), shiver=.6, frost=.4)
        tick_(c, 410, 462, 60, u - .10); tick_(c, 540, 1100, 60, u - .32); tick_(c, 150, 1000, 56, u - .54); tick_(c, 930, 1000, 56, u - .62)
        if u > q: k = ramp(u, q, q + .16); c.new_path(); c.arc(540, 706, 196, -1.2, -1.2 + 6.28 * k); c.set_dash([34, 24]); st48(c, NOSE, 14); c.set_dash([]); cross_(c, 786, 560, 80, u - q - .10)
def s_fly49(c, t, u, d):
    """Down the whole street."""
    z = lerp(-6, 121, ease(ramp(u, .05, d - .22))); v = Street49(z=z, y=4.2, f=1500, hy=700); street49(c, t, v); drift49(c, t, 900, 1300, .3, 10, 4, 900)
    if u > d - .55: cl = [q for q in LAMPS if q[0] > 10]; [text(c, '?', v.P(m * 5.4, 7.9, Z)[0], v.P(m * 5.4, 7.9, Z)[1], 2.1 * v.k(Z) * pop(u, d - .52 + .14 * i), rgb('AEBDF4'), stroke=9) for i, (n, m, Z) in enumerate(cl)]
def s_minute49(c, t, u, d):
    """One, and one, and one."""
    w = u * 1050; side49(c, t, x0=w - 420, n0=1, gap=620); p = u * 13; f = lambda a: (.13 * math.cos(p + a), -.055 * max(0, math.sin(p + a))); ball49(c, 540, 1180, 470, t, nose=.35, mood='cold', look=(.6, 0), feet=(f(0), f(math.pi)), hands=((-.10 - .08 * math.cos(p), .17), (.12 + .08 * math.cos(p), .17)), lean=.10)
    for n in (1, 2, 3):
        x = 540 + (n - 1) * 620 - (w - 420); e = (n - 1) * .59 + .40 - .05
        if u > e: k = pop(u, e, .16); rr(c, x - 105 * k, 560 - 44 * k, 210 * k, 88 * k, 30); fs48(c, SUN, 8); text(c, '1 MIN', x, 560 + 22 * k, 62 * k, INK)
def s_title49(c, t, u, d):
    v = Street49(z=lerp(30, 38, u / d), y=1.6, f=1500, hy=930); street49(c, t, v); x, y, k = st49(v, 0, 52); back49(c, x, y, 2.3 * k, t, walk=.8); glitter49(c, t, 50); c.rectangle(0, 0, W, H); lgrad(c, 0, 300, 0, 1350, ((0, '0A0E2E', 0), (.4, '0A0E2E', .55), (1, '0A0E2E', .55))); c.fill(); title_words(c, u - .04, 760)
# ---------------- a nose ----------------
def s_three49(c, t, u, d):
    """Minute three."""
    q = on(nose, 4) - .06; go = ramp(u, 0, q - .10); x = lerp(120, 610, ease(go)); p = u * 13; mv = go < 1; f = lambda a: (.13 * math.cos(p + a), -.055 * max(0, math.sin(p + a))) if mv else ((-.08, 0) if a == 0 else (.08, 0)); h = ease(ramp(u, q, q + .14)); r_ = .185
    with push(c, u, d, 1.0, 1.07, 540, 900, 540, 900):
        side49(c, t, x0=130, n0=3, gap=1500); ball49(c, x, 1190, 520, t, nose=.35 + .35 * h, mood='cold' if u < q else 'scared', look=(.6 * (1 - h), .4 * h), feet=(f(0), f(math.pi)), hands=((-.14, .17), (lerp(.14, .062, h), lerp(.17, -.10, h))), lean=.08 * mv); drift49(c, t, 1100, 1235, .5, 12, 6, 1300)
        if u > q: [line(c, [(x + 4 + a * 74, 812 - 40 + b * 74), (x + 4 + a * 116, 812 - 40 + b * 116)], 13, NOSE) for a, b in ((-1, -.35), (-1, .3), (1.05, -.75))] if (u - q) % .30 < .20 else None
def face49(c, t, u, x, y, r, **k): return cold49(c, x, y, r, t, **k)
def s_four49(c, t, u, d):
    """Minute four."""
    q = on(nose, 10) - .06; k = out_back(ramp(u, q, q + .22), 2.6); r = 262
    with push(c, u, d, 1.0, 1.14, 540, 800):
        side49(c, t, x0=0, n0=4, post=False); bigpost49(c, 905, 1500, 4, 1.0, t, s=1.25, top=170); cold49(c, 430, 800, r, t, nose=.55 + .75 * k, mood='cold' if u < q else 'shock', look=(0, .3), shiver=1, frost=.9, hands=((-1.0, 2.9), (1.0, 2.9))); drift49(c, t, 420, 1240, .5, 16, 6, 1700)
def s_warn49(c, t, u, d):
    """The dot of an exclamation mark."""
    q = on(nose, 13) - .08; r = 330; x, y = 540, 760; k = pop(u, q, .22, 1.6); bl = .5 + .5 * math.sin(t * 16)
    with push(c, u, d, 1.0, 1.06, x, y):
        side49(c, t, x0=0, n0=4, post=False); wash(c, (.30, .04, .10), .22 * bl); nx = cold49(c, x, y, r, t, nose=1.35, mood='cold', look=(0, .5), frost=1, hands=((-1.0, 2.9), (1.0, 2.9)))
        if k > .02:
            X, Y = nx; h = 300 * k; T_ = [(X, Y - h * 1.02), (X + h * .98, Y + h * .52), (X - h * .98, Y + h * .52)]
            for w, col in ((58, INK), (34, SUN)): poly(c, T_); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_width(w * k); c.set_source_rgb(*q48(col)); c.stroke()
            path(c, ('M', X - 40 * k, Y - 232 * k), ('L', X + 40 * k, Y - 232 * k), ('L', X + 22 * k, Y - 84 * k), ('L', X - 22 * k, Y - 84 * k), 'Z'); fs48(c, SUN, 12); nose49(c, X, Y, r * 1.12, 1.35, 0, t)
def cloud49(c, t, draw, x=540, y=760, w=470, h=440):
    """Something that has not happened: a picture inside a cloud."""
    P = [(x + w * math.cos(a) * (.94 + .05 * math.sin(a * 5 + t * 1.6)), y + h * math.sin(a) * (.94 + .05 * math.cos(a * 4 + t * 1.3))) for a in [i * math.pi / 13 for i in range(26)]]; [(c.new_path(), c.arc(a, b, 84, 0, 7), fillc(c, INK)) for a, b in P]; [(c.new_path(), c.arc(a, b, 71, 0, 7), fillc(c, 'F6FAFF')) for a, b in P]; poly(c, P); c.save(); c.clip(); draw(); c.restore(); [(c.new_path(), c.arc(a, b, 34, 0, 7), fillc(c, 'F6FAFF')) for a, b in P]
def s_white49(c, t, u, d):
    """What could happen. He is quite happy about it."""
    q = on(nose, 17) - .10; b = on(nose, 20) - .16; w = ramp(u, q, q + .3); land = ease(ramp(u, b, b + .30)); side49(c, t, x0=0, n0=4, post=False); wash(c, (.02, .03, .12), .45)
    def pic():
        vgrad(c, ((0, 'CFE6FA'), (1, 'F2F8FF')), 300, 1300); r = 290; nx = cold49(c, 540, 830, r, t, nose=1.25, white=w, mood='calm' if u < b + .3 else 'happy', look=(0, 0) if u < b + .3 else (0, 0), halo=False, hands=(None, None), blink=blinks(u, .5)); bx, by = lerp(1050, nx[0] + 6, land), lerp(330, nx[1] - 44, land) - 90 * math.sin(math.pi * land)
        if u > b: bird49(c, bx, by, 118, t if land < 1 else t * .3); (line(c, [(bx - 10, by - 90), (bx - 60 + 30 * math.sin(t * 40), by - 190)], 20, rgb('6A74A0')) if land < 1 else None)
        if u > b + .42: soundword(c, 'PECK', nx[0] - 210, nx[1] - 120, 62, rgb('4A5078'), u - b - .42, .5, -10, -30, -.1)
    with push(c, u, d, 1.0, 1.04, 540, 780): cloud49(c, t, pic)
def s_tell49(c, t, u, d):
    """Nobody."""
    v = Street49(z=lerp(38, 42, ease(u / d)), y=3.0); street49(c, t, v, plates=True); x, y, k = st49(v, 0, 58); s_ = -1 if u < d * .42 else 1; ball49(c, x, y, 3.0 * k, t, nose=1.1, mood='cold', look=(s_ * 1.0, -.1), tilt=.06 * s_, hands=((-.13, .17), (.13, .17))); drift49(c, t, 880, 1240, .5, 16, 6, 1300); q = .20
    for m, a in ((-1, q), (1, d * .42 + q)):
        if u > a: kk = pop(u, a, .16); text(c, 'NOBODY', 540 + m * 285, 690 + 0 * m, 74 * kk, rgb('AEBDF4'), stroke=11)
# ---------------- the next door ----------------
def dash49(c, P, k, col, w=17, t=0.0):
    """A dashed line that grows along P."""
    Q = dense49(P, 14); n = max(2, int(len(Q) * k)); c.new_path(); c.move_to(*Q[0]); [c.line_to(*a) for a in Q[1:n]]; c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_dash([30, 32]); st48(c, INK, w + 14); c.new_path(); c.move_to(*Q[0]); [c.line_to(*a) for a in Q[1:n]]; c.set_dash([30, 32]); st48(c, col, w); c.set_dash([])
def s_next49(c, t, u, d):
    """Eight minutes, or ten steps."""
    q1, q2 = on(knock, 4) + .06, on(knock, 10) - .02; g0 = on(knock, 6) - .04; cam = lerp(560, 330, ease(ramp(u, .1, .5))); go = ease(ramp(u, g0 + .25, d)); Y = map49(c, t, cam=cam, porch={4: 0}); y0 = Y(4) + 60; k1 = ramp(u, .12, q1)
    if u < g0 + .1: dash49(c, [(540, y0 - 70), (540, y0 - 380), (540, y0 - 760)], k1, rgb('9CE4FF'), t=t); cross_(c, 540, y0 - 370, 88, u - q1)
    if u > g0: dash49(c, [(560, y0 - 20), (660, y0 - 10), (770, y0 - 40)], ramp(u, g0, g0 + .3), SUN, t=t); tick_(c, 905, y0 - 210, 84, u - q2)
    top49(c, lerp(540, 712, go), y0 - 34 * go, 150, t, 1.0 if go > 0 and go < 1 else 0, 0, 1.40 * ease(ramp(u, g0, g0 + .22)))
def s_years49(c, t, u, d):
    """He is always on his phone."""
    i = min(5, int(u / d * 6)); w = (u / d * 6) % 1; years49(c, t, i); X = 150 + 150 * i + 60 * w; p = u * 15; f = lambda a: (.13 * math.cos(p + a), -.05 * max(0, math.sin(p + a))); hero(c, X, 1212, 420, feet=(f(0), f(math.pi)), hands=((.02, .10), (.16, .03)), mood='calm', look=(.5, 1), blink=0, lean=.08); rr(c, X + 62, 900 - 0, 34, 58, 6); fs48(c, '9CE4FF', 7); rr(c, 380, 390 - 0, 320, 118, 26); fs48(c, PAPER, 11); text(c, str(2021 + i), 540, 482, 96, INK)
KN = [.10, .34, .58]
def s_never49(c, t, u, d):
    """It is only a door."""
    q = knock.t1 - START['s_never49'] + .12; Kk = [q + a for a in KN]; z = ease(ramp(u, .12, q - .1)); v = max([math.exp(-(u - a) * 16) if u > a else 0 for a in Kk]); near = [1 - abs(u - a) / .10 for a in Kk]; sw = max([0] + near)
    with view(c, lerp(1.0, 1.55, z), 540, lerp(800, 760, z), 540, 790 + 6 * v):
        porch49(c, t, 4, 0, 1.0, bang=v * math.sin(t * 60)); hz = lerp(0, 1, ease(ramp(u, .25, .6))); tr = 3 * math.sin(t * 43) * (hz > .9) * (u < q); X = 420; back49(c, X, 1262, 500, t, tilt=.05 * hz, wave=(lerp(.16, .215, hz) + tr * .002, lerp(.20, -.30, hz) - .05 * sw), sway=0); drift49(c, t, 1180, 1300, .4, 10, 5, 900)
        [soundword(c, 'KNOCK', 640 + 34 * i, 690 - 60 * i, 54, PAPER, u - a, .55, 14, -26, .08 * (i - 1)) for i, a in enumerate(Kk)]
def s_opens49(c, t, u, d):
    """Somebody very large."""
    o = ease(ramp(u, .05, .34)); k = ease(ramp(u, .16, .5))
    def ins(g): vgrad(g, ((0, 'FFD27A'), (1, 'FF9A4A')), 400, 1260); bear49(g, 560, lerp(560, 640, k), 160, t, body=True, lit=.12)
    with view(c, lerp(1.16, 1.28, ease(u / d)), 540, 850, 540, 800): porch49(c, t, 4, o, 1.0, inside=ins); back49(c, 420, 1300, 470, t, sway=0, wave=(.12, -.10 + .30 * o))
    soundword(c, 'CREEEAK', 800, 1130, 74, PAPER, u - .04, .6, 16, -20, -.08)
def doorway49(c, t, side=1, wall='3A4066', warm=('FFD98A', 'FF9A4A'), n=None):
    """Half outside in the cold, half a warm open door. side: 1 the door is on the right."""
    street49_blue(c, t); X = 430 if side > 0 else 650; c.save(); c.rectangle(X if side > 0 else -10, -10, 1100 if side > 0 else X + 10, 1940); c.clip(); vgrad(c, ((0, warm[0]), (1, warm[1])), 200, 1500); c.restore(); rr(c, X - 24, -40, 48, 2100, 6); fs48(c, 'F4EFE6', 11); q = X - side * 24
    c.save(); c.rectangle(-10 if side > 0 else q, -10, q + 10 if side > 0 else 1100, 1940); c.clip(); spot49(c, X, 900, 620, 760, rgb('FF9A2E'), .55); c.restore()
def street49_blue(c, t): vgrad(c, ((0, '0C1440'), (.6, '2A3A86'), (1, '4658A8')), 0, H); snow(c, t, 1.6, .5, .55, (0, 1)); drift49(c, t, 300, 1500, .4, 16, 5, 1300)
def s_red149(c, t, u, d):
    """He takes his time."""
    a = on(one, 0); b = on(one, 2); lean = ease(ramp(u, 0, .30)); k = ease(ramp(u, b - .05, b + .30)); rel = u > a + .30; doorway49(c, t)
    with push(c, u, a, 1.0, 1.08, 480, 800, 500, 800):
        bx, by, br = lerp(900, 800, lean) + 20 * k, lerp(430, 610, lean), 204; bear49(c, bx, by, br, t, look=(-.95, .75) if not rel else (-.8, .6), brow=.9 if u < a else lerp(.9, -.5, ease(ramp(u, a, a + .3))), lid=.42 if u < a else .12, talk=(.5 + .5 * math.sin(t * 25)) * (a < u < off(one, 1) or b < u < off(one, 3)), smile=float(rel), tilt=-.16 * lean)
        cold49(c, 236 + 30 * k, 930, 134, t, nose=1.2, mood='scared' if not rel else 'calm' if u < b + .2 else 'happy', look=(.9, -.8), shiver=1 - rel, frost=.8, hands=((-1.0, 2.9), (1.0, 2.9)))
        wv = .16 * math.sin((u - b) * 13) * (u > b + .2); hx, hy = lerp(bx + br * .1, 528 + 10 * math.sin(t * 9) * (u < a), lean), lerp(by + br * 2.4, 1008, lean); hx, hy = lerp(hx, 520, k) + 190 * wv, lerp(hy, 985, k); robearm49(c, (bx - br * lerp(.70, 1.50, k), by + br * lerp(1.72, 1.62, k)), (bx - br * lerp(.10, .95, k), by + br * lerp(2.50, 2.95, k)), (hx, hy), br * .95, tattoo=True, point=k < .05)
def s_wrap49(c, t, u, d):
    """Around, and around, and around."""
    q = on(scarf, 4); k = ramp(u, .08, d - .06); sp = u * 16 * (k < 1); knit49(c, t, cat=False)
    with push(c, u, d, 1.0, 1.05, 540, 860):
        bear49(c, 800, 560, 176, t, look=(-.9, .7), smile=1, brow=-.5, lid=.05, hands=(dict(h=(-1.55 + .22 * math.cos(sp), 1.75 + .30 * math.sin(sp)), e=(-1.9, 2.5)), None)); x = 370 + 14 * math.sin(sp); back = math.cos(sp) < -.2 and k < 1; band49(c, dense49([(x + 90, 960 + 20 * math.sin(sp)), (x + 170, 930 + 26 * math.sin(sp)), (560 + 38 * math.cos(sp), 868 + 52 * math.sin(sp))]), 64, 8, t * 3 % 4, (False, True)) if k < 1 else None
        cold49(c, x, 860, 142, t, nose=1.1, mood='woozy' if k < 1 else 'calm', look=(math.sin(sp), .2), scarf=k, up=ramp(k, .8, 1), tilt=.05 * math.sin(sp), hands=((-1.0, 2.9), (1.0, 2.9)))
def s_himself49(c, t, u, d):
    """Every single stitch."""
    knit49(c, t, moto=False, cat=True); p = t * 15; ph = math.sin(p)
    with push(c, u, d, 1.02, 1.10, 560, 820):
        moto49(c, 690, 1330, 760, t); bear49(c, 590, 560, 186, t, look=(0, .9), smile=1, brow=-.6, lid=.30, tilt=.03 * ph, hands=(dict(h=(-.55, 2.72 + .08 * ph), e=(-1.75, 2.7), tattoo=True), dict(h=(.55, 2.72 - .08 * ph), e=(1.75, 2.7), tattoo=True)))
        cx, cy = 590, 1040; P = dense49([(cx, cy + 40), (cx - 40, cy + 130), (cx - 190, cy + 190), (cx - 330, cy + 120), (cx - 420, cy + 20)]); band49(c, P, 88, 9, (t * 2) % 4, (False, False))
        for m in (-1, 1): a = m * (.55 + .10 * ph); line(c, [(cx + m * 60, cy + 30), (cx - m * 95 * math.cos(a), cy - 150 + 14 * m * ph)], 24, INK); line(c, [(cx + m * 60, cy + 30), (cx - m * 95 * math.cos(a), cy - 150 + 14 * m * ph)], 12, rgb('FFD166')); c.new_path(); c.arc(cx - m * 95 * math.cos(a), cy - 150 + 14 * m * ph, 17, 0, 7); fs48(c, 'F48FB4', 8)
        cold49(c, 130, 900, 104, t, nose=1.0, mood='calm', look=(.9, -.4), scarf=1, up=0, hands=(None, None))
def s_phone49(c, t, u, d):
    """Who is he calling, at ten at night?"""
    q = on(scarf, 12) - .05; k = ease(ramp(u, q, q + .22)); vgrad(c, ((0, '3A1E3A'), (1, '7A3A44')), 0, 1240); [(c.new_path(), c.arc(60 + 120 * (i % 9) + 60 * (j % 2), 90 + 110 * j, 11, 0, 7), fillc(c, 'FFE0B8', .10)) for i in range(9) for j in range(11)]; soft(c, 720, 1000, 640, 640, rgb('FF9A4A'), .55)
    with push(c, u, d, 1.0, 1.10, 640, 780):
        rr(c, 860, 520, 150, 230, 16); fs48(c, 'E8D8B0', 11); c.new_path(); c.arc(935, 640, 54, 0, 7); fs48(c, 'FFF6E9', 9); [(c.new_path(), c.arc(935 + 36 * math.cos(b), 640 + 36 * math.sin(b), 7, 0, 7), fillc(c, INK)) for b in [i * .628 for i in range(10)]]; band49(c, [(862, 536), (1008, 536)], 26, 4)
        bear49(c, 640, 620, 196, t, look=(-.95, .35), brow=.75, lid=.38, talk=(.35 + .35 * math.sin(t * 21)) * (u > q + .35), tilt=.05, lit=.80, hands=(dict(h=(-.50, .98), e=(-1.7, 2.5)) if u > q + .3 else None, None)); hx, hy = 640 + 196 * lerp(1.6, 1.12, k), 620 + 196 * lerp(2.0, .22, k); P = dense49([(hx + 6, hy + 60), (960, 1010 + 20 * math.sin(t * 4)), (940, 750)]); line(c, P, 15, INK); line(c, P, 7, rgb('E8D8B0')); robearm49(c, (640 + 196 * 1.55, 620 + 196 * 1.45), (640 + 196 * 2.1, 620 + 196 * 2.6), (hx + 26, hy + 30), 186, .80, tattoo=True)
        c.save(); c.translate(hx, hy); c.rotate(.12); [(line(c, [(0, -78), (0, 78)], w, col), oval(c, -14, -84, 34 + o, 30 + o), fillc(c, col), oval(c, -14, 84, 34 + o, 30 + o), fillc(c, col)) for w, col, o in ((60, INK, 9), (42, rgb('F48FB4'), 0))]; c.restore()
        cold49(c, 190, 1040, 118, t, nose=1.0, mood='scared', look=(1, -.7), scarf=1, up=0, hands=(None, None))
def s_on749(c, t, u, d):
    """Number seven."""
    q = on(scarf, 21); o = 0 if u < q else 1 + .35 * math.exp(-(u - q) * 7) * math.cos((u - q) * 34); z = ease(ramp(u, q - .10, q + .75)); v = Street49(z=lerp(51, 54, ease(u / d)), x=-.7); X, Y, K_ = st49(v, -7.5, 96)
    with view(c, lerp(1.0, 1.42, z), lerp(540, X + 40, z), lerp(800, 700, z), lerp(540, 440, z), lerp(800, 760, z)):
        street49(c, t, v, porch={7: o}, awake={7: ramp(u, q, q + .1)}); (spot49(c, X, Y - 90, 330 * (1 + .6 * ramp(u, q, q + .5)), 330 * (1 + .6 * ramp(u, q, q + .5)), rgb('FF9A2E'), .75 * (1 - ramp(u, q, q + .8))) if u > q else None); x, y, k = st49(v, .9, 66.5); st = .75 if u < q - .1 else 0; back49(c, x, y, 2.25 * k, t, walk=st, scarf=1, tilt=-.10 * ease(ramp(u, q, q + .25))); drift49(c, t, 860, 1240, .4, 14, 3, 1000); glitter49(c, t, 34)
    if q < u < q + .7: soundword(c, 'CLICK', 560, 560, 74, SUN_L, u - q, .6, 0, -22, -.06)
def s_red249(c, t, u, d):
    """With a drumstick."""
    a = on(two, 0); k = ease(ramp(u, a - .34, a - .06)); doorway49(c, t, -1, warm=('B48AE0', 'F2A0A8')); rel = u > a + .36; g = 0 if u < a + .34 else ease(ramp(u, a + .34, a + .62))
    with push(c, u, d, 1.0, 1.09, 580, 800, 560, 800):
        nx = cold49(c, 740, 860, 150, t, nose=1.25 * (.5 + .5 * k), mood='scared' if not rel else 'calm', look=(-.9, -.1), scarf=1, up=1 - k, shiver=1 - k, hands=(None, None), frost=.8); hy = lerp(940, 1000, k); drum49(c, 340, 700, 176, t, look=(.9, .45), brow=.3, talk=(.5 + .5 * math.sin(t * 26)) * (a < u < off(two, 1)), mouth='grin' if g < .05 else '', gum=g, tilt=.10, hands=(None, ((1.42, lerp(2.2, 1.98, k)), lerp(-.25, -.32, k))))
def s_notes49(c, t, u, d):
    """All six of them."""
    q = on(head_, 4); h = [math.exp(-(u - q) * 6) if u > q else 0] * 3; s_ = ease(ramp(u, .5, 1.0)); drumroom49(c, t, h, kit=False)
    with push(c, u, d, 1.26, 1.10, 640, 700, 560, 760):
        drumroom49(c, t, h); drum49(c, 330, 930, 126, t, look=(.9, -.2), mouth='grin', brow=.4, phones=1.0, hands=(((-1.0, 1.7 - .8 * (u < q) - .2 * h[0]), -1.9 if u < q else -2.6), ((1.15, 1.5 - .9 * (u < q)), -1.2 if u < q else -.5))); cold49(c, 880, 1020 + 46 * s_, 128, t, nose=1.0, mood='shock', look=(-.6, -1), scarf=1, up=s_, hands=(None, None), tail=1); (soundword(c, 'KSSSH', 250, 700, 74, rgb('FFD166'), u - q, .6, -14, -30, -.14) if u > q else None)
def s_gives49(c, t, u, d):
    """Still warm."""
    q = on(head_, 9) - .02; k = ease(ramp(u, q - .30, q)); b = .5 + .5 * math.sin((u - q) * 15) if u > q else 0; ph = q + .62; o = 0 if u < ph + .28 else min(1.1, 1 + .2 * math.exp(-(u - ph - .28) * 9))
    vgrad(c, ((0, '6A4A9A'), (1, '8A5A9A')), 0, 1300); X, Y, w_, h_ = 700, 420, 300, 330; c.save(); c.rectangle(X, Y, w_, h_); c.clip(); vgrad(c, ((0, '0C1440'), (1, '3A4A9A')), Y, Y + h_); c.rectangle(X, Y + 250, w_, 90); fillc(c, '8496D8'); quad49(c, [(X + 90, Y + 260), (X + 90, Y + 190), (X + 150, Y + 150), (X + 210, Y + 190), (X + 210, Y + 260)], rgb('26305E'), 7); (pillar49(c, X + 74, Y + 222, 70, 230 * min(1, o), rgb('FF9A2E'), .95, t), spot49(c, X + 74, Y + 226, 90, 90, PORCH, .95 * o), c.new_path(), c.arc(X + 74, Y + 226, 8, 0, 7), fillc(c, 'FFF0C0')) if o > 0 else None; c.restore(); rr(c, X, Y, w_, h_, 6); c.set_source_rgb(*INK); c.set_line_width(13); c.stroke(); line(c, [(X + w_ / 2, Y), (X + w_ / 2, Y + h_)], 9, INK); text(c, '10', X + 236, Y + 304, 44, INK)
    with push(c, u, d, 1.0, 1.07, 600, 860, 560, 850):
        ph_ = u > ph - .1; drum49(c, 300, 720, 168, t, look=(.8, .5) if not ph_ else (.2, 1), mouth='grin', brow=-.2, phones=1 if k < .02 else 0, hands=(((.95, 2.0), None) if ph_ else None, ((lerp(1.5, 2.0, k), lerp(1.4, .55, k)), None) if u < q + .2 else (((.35, 2.35), None) if ph_ else None))); (rr(c, 300 + 168 * .42, 720 + 168 * 1.62, 92, 150, 14), fs48(c, '9CE4FF', 11)) if ph_ else None
        cold49(c, 720, 930, 152, t, nose=1.0, mood='shock' if q - .05 < u < q + .4 else 'calm' if u < q else 'happy', look=(-.6, 0), scarf=1, up=0, phones=0 if k <= .01 else k, beat=b, hands=(None, None), tilt=.06 * math.sin((u - q) * 15) * (u > q + .3)); (soundword(c, 'BUM TSS', 520, 480, 64, rgb('C9F06A'), u - q, .8, 0, -30, -.08) if u > q else None)
def lens49(c, x, y, r, draw, rot=.7):
    a, b = (x + math.cos(rot) * r * 1.05, y + math.sin(rot) * r * 1.05), (x + math.cos(rot) * r * 2.1, y + math.sin(rot) * r * 2.1); line(c, [a, b], r * .34, INK); line(c, [a, b], r * .20, rgb('A8683A')); c.save(); c.new_path(); c.arc(x, y, r, 0, 7); c.clip(); draw(); c.set_source_rgba(1, 1, 1, .14); c.new_path(); c.arc(x - r * .4, y - r * .45, r * .55, 0, 7); c.fill(); c.restore(); c.new_path(); c.arc(x, y, r, 0, 7); st48(c, INK, r * .22); c.new_path(); c.arc(x, y, r, 0, 7); st48(c, 'E8C05A', r * .12)
def s_red349(c, t, u, d):
    """The third time takes the longest."""
    a = on(three, 0); doorway49(c, t, 1, warm=('FFE9B0', 'F2B878')); q = a + .34; k = ease(ramp(u, .02, .26)); rel = u > q
    with push(c, u, a, 1.0, 1.10, 520, 820, 530, 810):
        cold49(c, 290, 880, 142, t, nose=1.2, mood='scared' if not rel else 'calm', look=(.9, -.2), scarf=1, up=0, phones=1, shiver=1 - rel, hands=(None, None)); baker49(c, 760, 690, 190, t, look=(-.9, .5), brow=.8 if not rel else -.6, wide=.7, talk=(.5 + .5 * math.sin(t * 24)) * (a < u < off(three, 1)), tilt=-.10 * k, stache=.0 if not rel else ease(ramp(u, q, q + .2)), smile=float(rel), hands=(None, (1.2, 3.0)))
        nx, ny = 290 + 142 * .135, 880 + 142 * .25; X, Y = lerp(560, nx, k), lerp(1200, ny, k)
        def big(): c.set_source_rgb(*MOON); c.paint(); [(oval(c, X + a_ * 100, Y + b_ * 100, 26, 24), fillc(c, CRATER)) for a_, b_ in ((-1.05, -.7), (1.0, .9))]; nose49(c, X, Y + 6, 520, 1.25, 0, t)
        arm3(c, (650, 1100), (590, 1330), (X + 190, Y + 170), 150, rgb('8FB4E8'), rgb('7A4E36')); lens49(c, X, Y, 124, big, .72)
def s_ladder49(c, t, u, d):
    """Since March."""
    q = on(three, 4) - .12; k = ease(ramp(u, q, q + .42)); s_ = ease(ramp(u, on(three, 7) - .1, on(three, 7) + .25)); pt = ease(ramp(u, .06, .30))
    with view(c, 1.12, lerp(484, 596, k), 800, 540, 800):
        bakery49(c, t); baker49(c, 480, 720, 158, t, look=(lerp(0, .9, pt), .1), brow=.7, wide=.3, talk=(.5 + .5 * math.sin(t * 24)) * (u < off(three, 7)), hands=((-1.35, 2.7), (lerp(1.2, 1.52, pt), lerp(2.7, .85, pt))), mitts=True); cold49(c, 962, 1030 + 60 * s_, 104, t, nose=1.0, mood='shock' if u > q + .2 else 'calm', look=(-.9, -.6), scarf=1, up=s_, phones=1, hands=(None, None))
def s_mitts49(c, t, u, d):
    """Left, right."""
    a, b = on(mitts, 3) - .06, on(mitts, 4) - .02; e = off(mitts, 4); sn = [0, 0]; g = u - e
    ka, kb = pop(u, a, .18, 2.0), pop(u, b, .18, 2.0); op = lambda s_: .12 + .75 * max([math.exp(-(g - z) * 13) if g > z else 0 for z in (.02, .22, .42)]) if g > 0 else s_; vgrad(c, ((0, 'FFE2A8'), (1, 'F2B878')), 0, 1300); [line(c, [(x, 0), (x, 1300)], 26, rgb('FFD694'), .6) for x in range(20, 1100, 90)]
    with push(c, u, d, 1.0, 1.08, 540, 860):
        x, y, r = 540, 740, 196; cold49(c, x, y, r, t, nose=1.05, mood='calm' if u < a else 'shock' if u < e + .02 else 'happy', look=(-1, .7) if a < u < b else (1, .7) if b < u < e else (0, .2), scarf=1, up=.0, phones=1, hands=(None, None), beat=.3 + .3 * math.sin(t * 15))
        for m, k in ((-1, ka), (1, kb)):
            A = (x + m * r * .82, y + r * 1.75); hx, hy = x + m * r * 1.72, y + r * 1.18; e_ = (x + m * r * 1.62, y + r * 2.35); arm3(c, A, e_, (hx, hy), r * .96)
            if k > .02: croc49(c, hx - m * 6, hy - r * .34, r * .74 * k, -math.pi / 2 + m * (.95 if g > 0 else .5), op(.5), m, (-.4 if g > 0 else .4, .4), blink=blinks(u, e + .34))
        if g > .02: [soundword(c, 'SNAP', 540 + m * 330, 560 - 20 * i, 66, rgb('B6F07A'), g - z, .4, m * 14, -30, m * .12) for i, (m, z) in enumerate(((-1, .02), (1, .22)))]
# ---------------- where no lights are ----------------
def s_dark49(c, t, u, d):
    """Ten is behind him."""
    v = Street49(z=lerp(112.5, 115.5, ease(u / d)), y=3.4, f=1500); fl = .55 if (.18 < u < .24 or .34 < u < .37) else 0; street49(c, t, v, lamps=(1,) * 10 + (fl * .7, fl * .5)); x, y, k = st49(v, .5, 126.5); spot49(c, x + 40, y, 560, 130, COLD, .55); back49(c, x, y, 2.35 * k, t, walk=.55, scarf=1, phones=1, mitts=1); drift49(c, t, 820, 1240, .5, 18, 3, 1300)
def s_nobody49(c, t, u, d):
    """Only him."""
    n = lerp(10.1, 10.75, ease(u / d)); w = ramp(u, d - .24, d - .10); Y = map49(c, t, cam=(n - 1.0) * 172 - 60, me=None, porch={10: 1, 7: 1}); g = cairo.LinearGradient(0, Y(10.4), 0, Y(11.2)); g.add_color_stop_rgba(0, .02, .03, .12, .0); g.add_color_stop_rgba(1, .02, .03, .12, .72); c.set_source(g); c.paint(); (spot49(c, 344, Y(11), 330, 290, rgb('FF9A2E'), .85 * w), spot49(c, 344, Y(11), 110, 110, PORCH, w)) if w > 0 else None; top49(c, 540, Y(n), 150, t, .8); [(c.save(), c.translate(540 + m * 92, Y(n) - 16 * math.sin(t * 10) * m), croc49(c, 0, 0, 40, -math.pi / 2, .3, m), c.restore()) for m in (-1, 1)]; band49(c, dense49([(560, Y(n) + 16), (590, Y(n) + 60), (584 + 8 * math.sin(t * 6), Y(n) + 120)]), 34, 5, 0, (False, True))
def s_waits49(c, t, u, d):
    """Where a streetlight should be."""
    q = on(light, 12); up = ease(ramp(u, .15, .55)); v = Street49(z=lerp(113, 117, ease(u / d)), y=3.0, f=1500, hx=600, x=0); w = clamp(.35 + .65 * up)
    def mid(g, v_, Z):
        if abs(Z - 136) < .1: x, y, k = st49(v_, -3.7, 135); hx, hy = x + .15 * k, y - 2.55 * k; G = rgb('FF9A2E'); spot49(g, x + .5 * k, y, 6.5 * k, 1.5 * k, G, .8 * w); pillar49(g, hx, hy, 3.6 * k, 24 * k * w, G, .95 * w, t, 5); pillar49(g, hx, hy, 1.6 * k, 20 * k * w, PORCH, .85 * w, t, 6); barefigure49(g, x, y, 2.45 * k, t, w)
    street49(c, t, v, porch=(), between=mid); x, y, k = st49(v, 1.7, 128.5); back49(c, x, y, 2.2 * k, t, walk=.45 if u < .8 else 0, scarf=1, phones=1, mitts=1, tilt=-.08); drift49(c, t, 860, 1240, .4, 16, 3, 1200); glitter49(c, t, 40, 1, 200, 1200, (1, .92, .7))
def barefigure49(c, x, y, s, t, on=1.0, nod=0.0, face=1):
    """Somebody in a long coat, barefoot in the snow, with a lantern in front of his face."""
    K, G = (.05, .07, .19), rgb('FFE2A0'); [(oval(c, x + m * s * .075, y - s * .012, s * .058, s * .026), fs48(c, mix(rgb('FFD9A8'), K, .25), s * .008, K)) for m in (-1, 1)]; path(c, ('M', x - s * .09, y - s * .78), ('C', x - s * .18, y - s * .74, x - s * .17, y - s * .5, x - s * .21, y - s * .06), ('L', x + s * .21, y - s * .06), ('C', x + s * .17, y - s * .5, x + s * .18, y - s * .74, x + s * .09, y - s * .78), 'Z'); fs48(c, K, s * .013, G); line(c, [(x, y - s * .74), (x, y - s * .07)], s * .010, G, .5); hx, hy = x + face * s * .06, y - s * (.90 - .05 * nod); A = [(x + face * s * .10, y - s * .70), (x + face * s * .26, y - s * .74), (hx + face * s * .02, hy + s * .02)]; line(c, A, s * .085, G); line(c, A, s * .068, K); f = on * (.92 + .08 * noise(t * 1.7)); spot49(c, hx, hy, s * .62, s * .62, rgb('FF9A2E'), .75 * f); spot49(c, hx, hy, s * .30, s * .30, PORCH, f); lamp46(c, hx, hy + s * .11, s * .20, t, on * .55); return hx, hy
def s_nod49(c, t, u, d):
    """So that is the other one who looks at noses."""
    a, b = on(light, 18), on(light, 23) - .04; k = ease(ramp(u, .02, .42)); pull = ease(ramp(u, a - .10, a + .22)); nd = sum(math.sin(math.pi * clamp((u - z) / .26)) for z in (b, b + .30)); street49_blue(c, t); c.rectangle(-10, 1130, 1100, 800); fillc(c, '4A5CA8'); soft(c, 700, 800, 900, 900, rgb('FFB24A'), .55 * k + .1)
    with push(c, u, d, 1.0, 1.10, 520, 800, 520, 800):
        ln = ease(ramp(u, a - .15, a + .25)) - .7 * ease(ramp(u, b - .25, b - .02)); x, y, r = 350, 900, 172; X, Y = lerp(1200, 850, k) - 70 * ln, 690 + 34 * ln + 34 * nd; coat49(c, X, Y + 110, 350, t, -.05 * k - .10 * ln - .05 * nd); cold49(c, x, y, r, t, nose=1.25, mood='scared' if u < a + .3 else 'calm' if u < b + .2 else 'happy', look=(.95, -.55), scarf=1, up=1 - pull, phones=1, hands=(None, None))
        rch = ease(ramp(u, .15, a - .05)) * (1 - ease(ramp(u, b - .35, b - .05))); H_ = (lerp(X - 150, x + r * .84, rch), lerp(1230, y + r * lerp(.62, 1.02, pull), rch)); armdark48(c, [(X - 130, Y + 270), (X - 170, 1240), H_], 84, -1, .2); armdark48(c, [(X + 150, Y + 270), (X + 215, Y + 330), (X + 70, Y + 96)], 84, 1); lx, ly = X + 4, Y - 14; spot49(c, lx, ly, 620, 620, rgb('FF9A2E'), .62); lamp46(c, lx, ly + 150, 330, t); spot49(c, lx, ly + 6, 240, 240, rgb('FFE9B0'), .85); glitter49(c, t, 30, .8, 300, 1200, (1, .92, .7))
def s_nobodycalled49(c, t, u, d):
    """Nobody at all."""
    v = Street49(z=lerp(18.6, 17.4, ease(u / d)), y=3.4, f=1500, hy=620, x=.9); street49(c, t, v, back=True, porch={4: 1, 7: 1, 10: 1}, awake={4: 1, 7: 1, 10: 1}, ribbon=1.15); R = [(3.2, 36.2), (2.5, 34.6), (1.9, 33.0), (1.2, 31.6), (.5, 30.4), (-.3, 29.4), (-1.0, 28.5), (-1.7, 27.7)]
    for i, (X, Z) in enumerate(R): x, y, k = st49(v, X + (.22 if i % 2 else -.22), Z); c.save(); c.translate(x, y); c.scale(1, .52); print29(c, 0, 0, .74 * k, 3.6, 1 if i % 2 else -1, dict(dark='0E1540'), 1.9); c.restore(); line(c, [(x - .16 * k, y + .17 * k), (x + .16 * k, y + .17 * k)], .035 * k, rgb('C9D6FF'), .55)
    x, y, k = st49(v, 2.3, 32.6); ball49(c, x + 150, y, 2.35 * k, t, nose=1.1, scarf=1, up=0, phones=1, mitts=1, mood='shock' if u < .95 else 'calm', look=(-1, .9) if u < .95 else (-1, .3), hands=((-.20, .14), (.20, .14)), blink=blinks(u, .98)); glitter49(c, t, 40)
# ---------------- home, and back ----------------
def s_home49(c, t, u, d):
    """He does not quite fit any more."""
    q = .34; k = out_back(ramp(u, q, q + .22), 1.5); hall49(c, t)
    with view(c, 1.0, 540, 800, 540, 800 + 10 * hit(u, q)): cold49(c, 540, lerp(900, 830, k) if u > q else 900, lerp(150, 206, k), t, nose=1.15, mood='tired' if u < q else 'happy', scarf=1, up=0, phones=1, mitts=1, hands=((-1.55, 1.75), (1.55, 1.75)), crocs=((.2, .3), (.2, .3)), look=(0, .2)); (soundword(c, 'POP', 840, 560, 100, SUN_L, u - q, .5, 20, -40, .15) if u > q else None)
def s_hours49(c, t, u, d):
    """The long way home."""
    z = .47; k = ramp(u, .05, d - .45)
    with view(c, z, 540, -60, 540, 720): Y = map49(c, t, cam=0, base=1040, porch={4: 1, 7: 1, 10: 1}, wide=True); P = [(540, Y(0) + 60), (540, Y(3.6)), (690, Y(4)), (540, Y(4.6)), (540, Y(6.5)), (390, Y(7)), (540, Y(7.6)), (540, Y(9.5)), (690, Y(10)), (540, Y(10.7)), (540, Y(12.4))]; dash49(c, P, k, SUN, 26, t); [heart49(c, 540 + m * 400, Y(n) - 6, 52 * pop(u, .05 + (d - .5) * f, .16), 'FF7AA8') for n, m, f in ((4, 1, .24), (7, -1, .52), (10, 1, .80))]; i = min(len(P) * 14 - 15, int(k * (len(P) - 1) * 14)); Q = dense49(P, 14); top49(c, *Q[min(i, len(Q) - 1)], 210, t, .9 if k < 1 else 0)
    kk = pop(u, d - .62, .2); rr(c, 540 - 235 * kk, 1050 - 74 * kk, 470 * kk, 148 * kk, 40); (fs48(c, PAPER, 12), text(c, '2 HOURS', 540, 1050 + 36 * kk, 104 * kk, INK)) if kk > .02 else c.new_path()
def s_mirror49(c, t, u, d):
    """He says it himself."""
    q = on(home, 12) - .10; k = ease(ramp(u, .22, .55)); warmwall49(c, 'B9C8EE', '8FA0D8', 1330, '6A5A8E')
    with push(c, u, d, 1.0, 1.10, 540, 780):
        rr(c, 170, 380, 740, 850, 370); fs48(c, 'F2B63C', 14); c.save(); rr(c, 206, 416, 668, 778, 334); c.clip(); vgrad(c, ((0, 'DCEBFF'), (1, '9FB4EA')), 400, 1200); [line(c, [(220 + a, 1200), (520 + a, 400)], 46, (1, 1, 1), .22) for a in (0, 90)]; cold49(c, 540, 800, 208, t, nose=lerp(1.0, 1.4, pop(u, q, .2)), mood='calm' if u < q else 'happy', look=(0, .2), scarf=1, up=1 - k, phones=1, hands=((lerp(-1.2, -.80, ramp(u, .05, .25)), lerp(2.2, 1.05, ramp(u, .05, .25)) + .35 * k), (1.2, 2.6)), mitts=1, crocs=((.3, .15), (0, .3)), blink=blinks(u, .34)); c.restore(); rr(c, 206, 416, 668, 778, 334); c.set_source_rgb(*INK); c.set_line_width(11); c.stroke()
def s_morning49(c, t, u, d):
    """Three suns."""
    v = Street49(z=lerp(98, 104, ease(u / d)), y=2.6, f=1500, hy=690); street49(c, t, v, 'day', ribbon=1); x, y, k = st49(v, .2, 117.5); p = u * 11; f = lambda a: (.10 * math.cos(p + a), -.06 * max(0, math.sin(p + a))); b = 6 * abs(math.sin(p)); s_ = 3.6 * k; ladder49(c, (x - s_ * .60, y - s_ * .20 - b), (x + s_ * .62, y - s_ * .52 - b), s_ * .17, 7, 8); ball49(c, x, y - b, s_, t, nose=0, scarf=1, up=0, phones=1, mitts=1, mood='happy', feet=(f(0), f(math.pi)), hands=((-.20, .12), (.24, -.02)), sun=1); glitter49(c, t, 60, 1, 200, 1220, (1, .95, .8))
def give49(c, t, u, d, n, who, item):
    """Back it goes, and then he is inside."""
    q = d * .62; k = ease(ramp(u, q, d + .08))
    def ins(g): vgrad(g, ((0, 'FFE2A0'), (1, 'FFB46A')), 400, 1260)
    porch49(c, t, n, 1.0, 0, 'day', inside=ins, snow_=0 if n == 4 else 1); who(k); item(k)
def s_bring149(c, t, u, d):
    q = d * .50; k = ease(ramp(u, q, d + .06))
    with push(c, u, d, 1.10, 1.16, 502, 860, 540, 800): give49(c, t, u, d, 4, lambda k_: None, lambda k_: None); bear49(c, 640, 640, 170, t, look=(-.8, .6), smile=1, brow=-.7, lid=.0, hands=(dict(h=(lerp(-1.0, -1.6, k), lerp(2.3, 1.75, k)), e=(-1.8, 2.6)), None)); cold49(c, 260 + 90 * k, 930, 126, t, nose=0, mood='happy', look=(.8, -.4), phones=1, scarf=0, sun=1, hands=((-1.0, 2.9), (1.55, 1.7))); band49(c, dense49([(470 + 60 * k, 1130), (450 + 60 * k, 1020), (520 + 60 * k, 965), (600 + 60 * k, 1010), (590 + 60 * k, 1140)]), 66, 8, 0, (True, True))
def s_bring249(c, t, u, d):
    k = ease(ramp(u, d * .5, d + .06))
    with push(c, u, d, 1.10, 1.18, 540, 860, 540, 800): porch49(c, t, 7, 1.0, 0, 'day', inside=lambda g: vgrad(g, ((0, 'C9A2F0'), (1, 'F2A0A8')), 400, 1260)); drum49(c, 640, 740, 140, t, look=(-.8, .2), phones=0, mouth='grin', hands=(((lerp(-1.1, -1.5, k), 1.9), None), ((1.4, .4 + .2 * math.sin(t * 20)), -1.3))); cold49(c, 270 + 80 * k, 900, 130, t, nose=0, mood='happy', look=(.8, -.2), sun=1, hands=((-1.0, 2.9), (1.45, 1.55))); c.save(); c.translate(478 + 70 * k, 1080); c.scale(.62, .62); phones49(c, 0, 0, 120, t); c.restore()
def s_bring349(c, t, u, d):
    k = ease(ramp(u, d * .5, d + .06))
    with push(c, u, d, 1.10, 1.18, 540, 860, 540, 800): porch49(c, t, 10, 1.0, 0, 'day', inside=lambda g: vgrad(g, ((0, 'FFF0C8'), (1, 'F2B878')), 400, 1260)); baker49(c, 650, 700, 146, t, look=(-.8, .4), smile=1, brow=-.5, stache=.8, hands=((lerp(-1.1, -1.5, k), 2.3), None)); cold49(c, 270 + 80 * k, 910, 130, t, nose=0, mood='happy', look=(.8, -.2), sun=1, hands=((-1.0, 2.9), (1.35, 1.5))); [croc49(c, 470 + 60 * k + 18 * m, 1010 + 62 * m, 74, -.5 + .3 * m, .35 + .3 * math.sin(t * 18 + m), 1) for m in (-1, 1)]
def s_bring449(c, t, u, d):
    """It fits."""
    q = on(morn, 16) + .12; k = ease(ramp(u, 0, q))
    with view(c, lerp(1.15, 1.26, ease(u / d)), 606, 800, 540, 790 + 10 * hit(u, q)): bakery49(c, t, 1, 0); ladder49(c, (790 - 160 * (1 - k), 1130 + 30 * (1 - k)), (790 + 60 * (1 - k), 440 - 40 * (1 - k)), 200, 7, 9); cold49(c, 545, 1010, 120, t, nose=0, mood='happy', look=(.9, -.6), sun=1, hands=(None, None)); arm3(c, (640, 1210), (720, 1300), (720 - 60 * (1 - k), 1090), 110); (soundword(c, 'CLACK', 900, 520, 78, PAPER, u - q, .6, 16, -30, .1) if u > q else None)
def s_twelve49(c, t, u, d):
    """Off he goes, with empty hands."""
    q = d - .42; g = ramp(u, q, q + .10); pull = ease(ramp(u, q + .10, d)); v = Street49(z=2); street49(c, t, v, 'day', suns=.8, ribbon=1); x, y, k = st49(v, 0, lerp(13, 19, clamp(u / q))); X = x + 900 * pull; back49(c, X, y, 1.9 * k * 1.32, t, walk=.9 if u < q else 0, sun=1, tilt=.25 * g, ribbon=1)
    if u > q: h = (X + 70 + 700 * (1 - g), y - 250); robearm49(c, (h[0] + 700, h[1] + 60), (h[0] + 270, h[1] + 70), h, 230); soundword(c, 'YOINK', 330, 760, 104, rgb('FF9CC4'), u - q - .06, .5, -20, -30, -.12)
def s_knits49(c, t, u, d):
    knit49(c, t, moto=False, cat=False); p = math.sin(t * 17); bear49(c, 760, 600, 172, t, look=(-.8, .8), smile=1, brow=-.6, lid=.1, hands=(dict(h=(-.9, 2.7 + .1 * p), e=(-1.8, 2.7)), None)); x, y, r = 350, 800, 150; cold49(c, x, y, r, t, nose=0, mood='woozy', look=(0, .8), sun=1, hands=((-.7, 2.5 + .1 * p), (.7, 2.5 - .1 * p))); R = random.Random(4); P = dense49([(x + r * 1.5 * math.cos(i * 1.9) * (.7 + .3 * math.sin(i)), y + r * (.3 + .28 * i) + 24 * math.sin(i * 2.3)) for i in range(11)]); line(c, P, 26, INK); line(c, P, 14, q48(SC49[0])); yarn49(c, 560, 1160, 74, SC49[0]); catknit49(c, 940, 1190, 120, t)
def s_drums49(c, t, u, d):
    h = [max(0, math.sin(t * 21 + i)) for i in range(3)]; j = 5 * math.sin(t * 60)
    with view(c, 1.06, 540, 860, 540 + j, 840): drumroom49(c, t, h); cold49(c, 540, 700, 140, t, nose=0, mood='laugh', talk=.8, look=(0, 0), sun=1, hands=((-1.6, .9 + .8 * math.sin(t * 21)), (1.6, .9 - .8 * math.sin(t * 21))), tilt=.1 * math.sin(t * 21)); [line(c, [(540 + m * 224, 826 + m * 112 * math.sin(t * 21) * -1), (540 + m * 330, 720 + m * 150 * math.sin(t * 21) * -1)], w, col) for m in (-1, 1) for w, col in ((24, INK), (12, rgb('F2C88A')))]; drumkit49(c, 540, 1400, 760, t, h); drum49(c, 930, 860, 104, t, mouth='wince', brow=-.6, blink=1, phones=0, hands=(((-1.02, .15), None), ((1.02, .15), None)))
def s_bakes49(c, t, u, d):
    bakery49(c, t, 0, 1); k = abs(math.sin(t * 12)); baker49(c, 760, 620, 150, t, look=(-.8, .6), smile=1, brow=-.4, stache=.9, hands=((-1.5, 2.6), (1.2, 2.8))); x, y = 350, 790; cold49(c, x, y, 146, t, nose=0, mood='laugh', talk=.4, look=(.6, .3), sun=1, hands=((-.7, 2.3 - .3 * k), (.9, 2.3 - .3 * k))); R = random.Random(5); [(oval(c, x + 146 * a, y + 146 * b, 146 * s_, 146 * s_ * .7), fillc(c, 'FFFFFF', .92)) for a, b, s_ in ((-.55, .35, .22), (.62, .30, .18), (.05, -.95, .30), (.1, .32, .12))]; rr(c, 60, 1150, 960, 60, 12); fs48(c, 'A8683A', 11); path(c, ('M', 210, 1152), ('C', 230, 1152 - 110 - 40 * (1 - k), 500, 1152 - 110 - 40 * (1 - k), 520, 1152), 'Z'); fs48(c, 'F6E2BC', 11); [puff(c, x + 146 * R.uniform(-1.4, 1.6), 1130 - 200 * ((u * 1.6 + R.random()) % 1), 26, (1, 1, 1), .55) for _ in range(9)]
def s_bulb49(c, t, u, d):
    """Number eleven. So that is what the ladder was for."""
    q = .34; o = 0 if u < q else 1 + .3 * math.exp(-(u - q) * 8) * math.cos((u - q) * 40)
    with push(c, u, d, 1.0, 1.05, 540, 800):
        sky49(c, 'eve', 1060); c.rectangle(-20, 1056, 1120, 900); lgrad(c, 0, 1056, 0, 1700, ((0, '7A6CB4', 1), (1, '3A3A86', 1))); c.fill(); [spot49(c, 160 + 190 * i, 1050, 60, 60, PORCH, .7) for i in range(5)]; [pillar49(c, 160 + 190 * i, 1046, 40, 330, rgb('FF9A2E'), .75, t, i) for i in range(5)]
        ladder49(c, (600, 1240), (520, 600), 150, 8, 8); bigpost49(c, 330, 1210, 11, min(1, o), t, s=1.25, top=470, broken=False, ribbon=1); [(line(c, P_, 46, INK), line(c, P_, 26, rgb('46526E'))) for P_ in ([(545, 960), (520, 1010), (512, 1062)], [(585, 960), (596, 1010), (580, 1062)])]; [(rr(c, a - 34, 1052, 62, 30, 13), fs48(c, '2A2F42', 8)) for a in (512, 584)]; c.save(); c.rectangle(0, 0, W, 985); c.clip(); baker49(c, 566, 640, 92, t, look=(-.9, -.4), smile=1, stache=1, hands=(None, None), lit=.82 + .18 * min(1, o)); c.restore(); line(c, [(456, 985), (676, 985)], 9, INK); arm3(c, (484, 824), (430, 770), (396, 590), 84, rgb('8FB4E8'), rgb('7A4E36')); hero(c, 760, 1225, 430, facing=-1, pack=False, hands=((-.36, -.06), (-.30, .10)), mood='happy', look=(-.6, -1)); mini49(c, 930, 1225, 330, 'drum', t, 1.2)
        if u > q: soundword(c, 'CLINK', 560, 420, 70, rgb('BFE8FF'), u - q, .5, 20, -20, .1)
FOLK49 = {4: 'bear', 7: 'drum', 10: 'baker'}
def s_last49(c, t, u, d):
    """The first picture again. Count the lights."""
    v = Street49(z=lerp(1.6, -1.0, ease(u / d))); A = {i: 1 for i in range(1, 11)}
    def folk(g, v_, n, m, z0): x, y, k = st49(v_, m * 6.9, z0 + 1.0); mini49(g, x, y, 2.5 * k, FOLK49.get(n, n), t + n)
    x0, y0 = v.P(-1.6, 0, 320); street49(c, t, v, 'eve', lamps=(1,) * 12, porch=A, awake=A, home=(1, 1), ribbon=1, people=folk); drift49(c, t, 860, 1240, .3, 10, 3, 700); x, y, k = st49(v, 0, 12.5); back49(c, x, y, 1.9 * k * 1.32, t, extra=1, sway=0, wave=(.24 + .03 * math.sin(t * 12), -.24 - .02 * math.cos(t * 12))); glitter49(c, t, 60)
    k = ease(ramp(u, .18, .62)); hx, hy = lerp(1130, 916, k), lerp(1330, 960, k) + 8 * math.sin(t * 3)
    if k > 0: spot49(c, hx, hy + 60, 560, 560, rgb('FF9A2E'), .45 * k); armdark48(c, [(1210, 1560), (1090, 1330), (hx + 24, hy + 14)], 92, -1); lamp46(c, hx, hy + 190, 210, t, .8)
SHOTS = [(0, s_first49), (hook.at(6) - .10, s_ten49), (bus.t0 - .12, s_lastbus49), (bus.at(5) - .10, s_sign49), (bus.at(13) - .10, s_bare49),
         (lamps.t0 - .12, s_fly49), (lamps.at(4) - .10, s_minute49), (lamps.at(7) - .18, s_title49),
         (nose.t0 - .12, s_three49), (nose.at(6) - .10, s_four49), (nose.at(11) - .08, s_warn49), (nose.at(14) - .10, s_white49), (nose.at(22) - .10, s_tell49),
         (knock.t0 - .12, s_next49), (knock.at(11) - .10, s_years49), (knock.at(17) - .10, s_never49), (one.t0 - .62, s_opens49), (one.t0 - .14, s_red149),
         (scarf.t0 - .12, s_wrap49), (scarf.at(5) - .10, s_himself49), (scarf.at(9) - .10, s_phone49), (scarf.at(16) - .10, s_on749), (two.t0 - .46, s_red249),
         (head_.t0 - .12, s_notes49), (head_.at(5) - .10, s_gives49), (three.t0 - .74, s_red349), (three.at(2) - .08, s_ladder49), (mitts.t0 - .10, s_mitts49),
         (light.t0 - .14, s_dark49), (light.at(5) - .10, s_nobody49), (light.at(9) - .08, s_waits49), (light.at(15) - .12, s_nod49), (light.at(24) - .20, s_nobodycalled49),
         (home.t0 - .14, s_home49), (home.at(2) - .10, s_hours49), (home.at(7) - .10, s_mirror49),
         (morn.t0 - .16, s_morning49), (morn.at(8) - .10, s_bring149), (morn.at(10) - .08, s_bring249), (morn.at(12) - .08, s_bring349), (morn.at(15) - .08, s_bring449),
         (end.t0 - .16, s_twelve49), (end.at(4) - .12, s_knits49), (end.at(6) - .02, s_drums49), (end.at(8) - .08, s_bakes49), (end.t1 + .10, s_bulb49), (TOTAL - 1.22, s_last49)]
START.update({f.__name__: a for a, f in SHOTS}); STARTS = [a for a, _ in SHOTS] + [TOTAL]; [ch.__setitem__('t1', q) for ch in CH for q in STARTS if ch['words'][-1][2] - .02 < q < ch['t1']]
NOCLOCK = {'s_title49', 's_white49', 's_years49', 's_hours49', 's_warn49'}; MORN = morn.t0 - .16; EVE = end.t1 + .10
HOURS = {'s_knits49': '10:14 AM', 's_drums49': '1:32 PM', 's_bakes49': '4:47 PM', 's_bulb49': '7:31 PM', 's_last49': '7:48 PM'}
def dayclock49(c, s_, t):
    """The night is over, so the bar is full. Only the hour goes on."""
    hm, ap = s_.split(); y = 214; rr(c, 84, y - 62, 912, 124, 62); c.set_source_rgba(*INK, .82); c.fill(); text(c, hm, 122, y + 25, 74, PAPER, align='l'); text(c, ap, 128 + tw(hm, 74), y + 25, 36, SUN, align='l'); x0, x1 = 396 + (30 if len(hm) > 4 else 0), 938; g = cairo.LinearGradient(x0, 0, x1, 0); [g.add_color_stop_rgb(q, *rgb(k)) for q, k in ((0, '7C8BFF'), (.6, 'C25BB4'), (1, 'FFC23D'))]; c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(16); c.set_source(g); c.move_to(x0, y); c.line_to(x1, y); c.stroke()
    c.save(); c.translate(x1, y); c.rotate(t * .6); c.set_source_rgb(*SUN); [(c.save(), c.rotate(i * math.pi / 4), rr(c, -4, -44, 8, 15, 4), c.fill(), c.restore()) for i in range(8)]; c.new_path(); c.arc(0, 0, 25, 0, 7); c.fill(); c.restore()
def draw(c, t):
    c.set_source_rgb(*rgb('10143A')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; nm = f.__name__; _now[0] = nm; u = t - STARTS[i]
    c.save(); f(c, t, u, STARTS[i + 1] - STARTS[i]); c.restore()
    if nm in HOURS: dayclock49(c, HOURS[nm], t)
    elif nm not in NOCLOCK: night_clock(c, CLOCK(t), M0, M1, pulse=.5 + .5 * math.sin(t * 5) if nm == 's_morning49' else 0)
    night_tag(c, NIGHT); draw_caption(c, CH, t, CAP_Y); follow_button(c, t - TOTAL + .95, y=1296) if t > TOTAL - .95 else None
if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2)); m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet': P_ = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P_ * 10:P_ * 10 + 10], f'out/ep49_s{P_}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'words': [print(k, [(i, w[0]) for i, w in enumerate(L[k].words)]) for k, _, _ in PLAN]; [print(round(ch['t0'], 2), ch['key'], [w[0] for w in ch['words']]) for ch in CH]
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
