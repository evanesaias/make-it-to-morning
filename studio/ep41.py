"""Episode 41. He makes the wrong choice: a whiteout on a summit, no storm, just white. The sign at the bottom said what to do (can't see? stop, and wait), but he sees a cabin with a light on, so he walks, and it does not get any bigger. An orange tent far away is his own mitten, two steps away: in a whiteout nobody can tell how big or how far a thing is. So he stops, digs in and waits. At 2:14 AM the light leaves the cabin and gets bigger and bigger, somebody ties a ribbon to his pole and walks back. In the first sun the field in front of him sinks: it was the top of a cloud, the edge was eleven steps away, and the cabin is on the next mountain.
For people who watch twice: the title shows him from above, walking toward the place where the edge is (0:47 seconds later it is the same picture). A crow dives into the snow field and comes out again. The light has no ground under its feet, only rings. The cabin is at the same place and has the same size in every picture he is in.
python3 ep41.py sheet 0.. | at out.jpg 1.2 3 | big out.jpg 1.2 | render out.mp4 a b | shots"""
import sys
from assets_white import *
from assets_bin import crow27
from assets_sink import stands37
from follow import night_tag, follow_button

NIGHT = 41
PLAN = [('hook', .10, .30), ('white', .12, .35), ('title', .30, .42), ('sign', .12, .30), ('mitt', .12, .40), ('tent', .12, .20), ('small', .15, .42), ('think', .14, .45), ('stop', .14, .70), ('dark', .20, .25), ('close', .25, .95), ('sun', .30, .50), ('cloud', .15, .65), ('end', .20, 1.95)]
L, TOTAL = timeline('ep41', PLAN); TOTAL = round(TOTAL * 30) / 30; SAY['soft'] = SAY['slow'] = SAY['narrator']; CH = caption_chunks(L); CH = [ch for ch in CH if ch['key'] != 'title']
hook, white, title, sign, mitt, tent, small, think, stop, dark, close, sun, cloud, end = [L[k] for k, _, _ in PLAN]
M0, M1 = 831, 1881      # 1:51 PM, 7:21 AM: the middle of January
CLOCK = clock([(0, 831), (.30, 831), (hook.words[8][2], 891), (white.t0, 892), (title.t0, 893), (title.t1 + .4, 895), (sign.at(8) - .1, 895), (sign.t1, 897), (mitt.at(5) - .10, 898), (mitt.at(8) - .06, 958), (mitt.t1, 959), (tent.t0, 961), (small.t1, 964), (think.t1, 966), (stop.t0, 967), (stop.at(9), 969), (stop.at(10) - .12, 971), (stop.at(17) - .06, 1000), (stop.t1 + .55, 1573), (dark.t0 - .101, 1573.4), (dark.t0 - .10, 1574), (dark.t1, 1576), (close.t0 - .10, 1581), (close.at(4) - .1, 1590), (close.t1, 1598), (close.t1 + .85, 1602), (sun.t0 - .201, 1603), (sun.t0 - .20, 1881), (sun.t1, 1885), (cloud.t1, 1888), (end.t0, 1890), (TOTAL, 1893)])
START = {}; _now = ['']
def on(l, i): return l.at(i) - START[_now[0]]
def here(x): return x - START[_now[0]]
def cam(c, z, x, y, dx=0, dy=0, rot=0): return Cam(c, z, x, y, dx, dy, rot)
def blink_(u, *ts): return 1.0 if any(a < u < a + .11 for a in ts) else 0.0
FY, FS = 1240, 520      # where he stands in the first and in the last picture
def snowkick41(c, x, y, u, s=1.0, n=9, seed=1, col=(1, 1, 1), ink=None):
    if not 0 < u < .6: return
    R = random.Random(seed)
    for i in range(n): a = -math.pi * R.uniform(.08, .92); v = R.uniform(180, 520) * s; X, Y = x + math.cos(a) * v * u, y + math.sin(a) * v * u + 900 * s * u * u; r = R.uniform(7, 20) * s * (1 - u / .62); c.new_path(); c.arc(X, Y, max(.5, r), 0, 7); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgba(*(ink or rgb('8FA6CC')), .8); c.set_line_width(3.5 * s); c.stroke()

# ---------------- it does not get any bigger ----------------
def s_walk(c, t, u, d):
    """An hour in two seconds."""
    k = .30 * ease(ramp(u, .3, d)); ph = t * 9.4
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 620, 860):
        P = white41(c, t, 'flat', 'late', k, mist=1.2, wind=.06); cabin41(c, t=t * 2.2, P=P); tracks41(c, 540, FY, FS, P, ph / math.pi, 9); back41(c, 540, FY, FS, ph, t)
def s_same(c, t, u, d):
    """The same cabin, an hour apart. Measured."""
    c.set_source_rgb(*rgb('27376E')); c.paint(); [line(c, [(x, -50), (x - 900, 1970)], 60, rgb('2C3E7A')) for x in range(-100, 2200, 190)]
    def pic(c, m, k, ph, tag, cold):
        P = white41(c, t, m[0], m[1], k, mist=1.2); cabin41(c, t=t, P=P); back41(c, 300, 1010, 430, ph, t); snowcap41(c, 300, 1010 - 430 * .745, 430 * .185) if cold else None
    q1, q2, q3, q4 = on(hook, 9) - .06, on(hook, 10) - .02, on(hook, 11) + .02, on(hook, 13) - .04
    panel41(c, 90, 372, 900, 390, lambda c: (c.translate(0, -118), pic(c, ('flat', 'late'), 0, .6, '', 0)), '1:51', -.006, ramp(u, q1, q1 + .22)); panel41(c, 90, 826, 900, 390, lambda c: (c.translate(0, 336), pic(c, ('flat', 'late'), .55, 2.4, '', 1)), '2:51', .006, ramp(u, q2, q2 + .22))
    k = ease(ramp(u, q3, q3 + .34)); xs = (CABX - 66, CABX + 66)
    if k > .01: [(c.set_dash([24, 16]), line(c, [(x, 420), (x, 420 + 776 * k)], 9, rgb('E8323C')), c.set_dash([])) for x in xs]
    e = u - q4
    if e > 0: q = out_back(min(1, e / .2), 2.2); c.save(); c.translate(CABX, 796); c.scale(q, q); c.new_path(); c.arc(0, 0, 62, 0, 7); fill_stroke(c, SUN, 13); [line(c, [(-28, y), (28, y)], 15, INK) for y in (-13, 13)]; c.restore()
    vignette(c, .30)
# ---------------- no storm ----------------
def s_storm(c, t, u, d):
    """One flake."""
    k = ease(ramp(u, .02, .62)); hit = u > .62; r = 205; x, y = 540, 930
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 900):
        P = white41(c, t, 'flat', 'late', .2, dust=0); bust(c, x, y, r, t, hands=((-1.52, 1.12), (1.52, 1.12)), bends=(-1, 1), look=(0, -.9) if not hit else (0, 1.0), blink=blink_(u, .74)); fx, fy = lerp(470, x, k) + 34 * math.sin(k * 7) * (1 - k), lerp(330, y + r * .20, k); flake41(c, fx, fy, 40, t * 1.2 if not hit else .72, 1 - .55 * ramp(u, .8, 1.1))
def s_line(c, t, u, d):
    """The line goes, and with it everything he was standing on."""
    a, b, q = on(white, 3), on(white, 5), on(white, 8); k1, k2, k3 = ease(ramp(u, a, a + .30)), ease(ramp(u, b, b + .30)), ease(ramp(u, q - .04, q + .42)); HL = 1000; P = P41('flat', 'late', .2)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 900):
        white41(c, t, 'flat', 'late', .2, dust=0); s_ = [mix(rgb(v), P[0], k2) for v in ('7DB2EA', 'BCDCF6')]; c.rectangle(-300, -300, W + 600, HL + 300); lgrad(c, 0, 0, 0, HL, ((0, s_[0]), (1, s_[1]))); c.paint_with_alpha(0) if False else None; g = cairo.LinearGradient(0, 0, 0, HL); [g.add_color_stop_rgba(p_, *v, 1 - k2) for p_, v in ((0, rgb('6FA9E6')), (1, rgb('BCDCF6')))]; c.set_source(g); c.fill(); c.rectangle(-300, HL, W + 600, 1400); g = cairo.LinearGradient(0, HL, 0, 1900); [g.add_color_stop_rgba(p_, *v, 1 - k1) for p_, v in ((0, rgb('A9C4E6')), (1, rgb('8FB0DA')))]; c.set_source(g); c.fill()
        w = lerp(760, 46, k3); (line(c, [(540 - w, HL), (540 + w, HL)], 12, INK, 1) if u < q + .62 else None); e = max(0, u - q - .62); dy = 0 if e <= 0 else 7 * math.sin(e * 9); hands = ((-.16, .19), (.16, .19)) if e <= 0 else ((-.26, .02 + .03 * math.sin(e * 24)), (.26, .02 - .03 * math.sin(e * 24))); heropack(c, 540, HL - 4 + dy, 430, t, hands=hands, mood='calm' if e <= 0 else 'shock', look=(0, .9) if u > q else (.3, 0), blink=blink_(u, .5))
def s_flip(c, t, u, d):
    """Up from down."""
    q = on(white, 15) - .02; k = out_back(ramp(u, q, q + .40), 1.2); ph = t * 8; f, h = walk41(ph)
    white41(c, t, 'flat', 'late', .2); c.save(); c.translate(540, 850); c.rotate(math.pi * k); c.translate(-540, -850)
    P = P41('flat', 'late', .2); [(oval(c, 540 - 70 - 84 * (i + (ph / math.pi) % 1), 1066, 26, 8), fillc(c, P[3], .8 * (1 - i / 7))) for i in range(7)]; heropack(c, 540, 1060, 470, t, feet=f, hands=h, mood='calm', look=(.7, 0), blink=blink_(u, 1.1)); c.restore()
def s_palm(c, t, u, d):
    """Near or far? He holds it in his hand. Then he takes the hand away."""
    q = on(white, 21) - .02; k = ease(ramp(u, q, q + .16)); r = 190; x, y = 318, 960; hx, hy = lerp((CABX - x) / r, 1.25, k), lerp((772 - y) / r, 1.75, k) + .02 * math.sin(t * 6) * (1 - k)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 560, 860):
        P = white41(c, t, 'flat', 'late', .2); bust(c, x, y, r, t, hands=((-.95, 2.8), None), mood='happy' if u < q else 'shock', look=(1, -.6), tilt=.05); cabin41(c, t=t, P=P, melt=0 if u < q + .05 else 1); sh = (x + r * .82, y + r * 1.75); h = (x + hx * r, y + hy * r); arm3(c, sh, joint(*sh, *h, r * 1.30, r * 1.25, 1), h, r)
def s_title(c, t, u, d):
    """From above one would see it. If there were something to see."""
    ph = t * 8
    with cam(c, lerp(1.10, 1.0, ease(u / d)), 540, 1190): above41(c, t, 0, 0, hole=0, pole=0, sw=.8 * math.sin(ph), far=-((ph / math.pi) % 2) * 0 + ((t * 148) % 116) - 58)
    title_words(c, u, 780)
# ---------------- the sign ----------------
def s_sign(c, t, u, d):
    """This morning, at the bottom, in the sun."""
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 880):
        trail41(c, t); sign41(c, 580, 1500, 860, u - on(sign, 3) + .02, u - on(sign, 5) + .02, u - on(sign, 7) + .02, t); n = max(0, math.sin((u - on(sign, 7)) * 9)) * (on(sign, 7) + .1 < u < on(sign, 7) + .9); back41(c, 190, 1640, 560, 0, t, pole=True)
    pill(c, 'THIS MORNING', 540, 236, 64, out_back(min(1, (u + .05) / .22), 1.6), INK, SUN)
def s_but(c, t, u, d):
    """The sign knows nothing about soup."""
    q = on(sign, 14) - .06; k = out_back(ramp(u, q, q + .24), 1.5); r = 185; x, y = 300, 990
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 860):
        P = white41(c, t, 'flat', 'late', .35); cabin41(c, t=t, P=P); bust(c, x, y, r, t, hands=((-.95, 2.8), (1.55, .10 + .06 * math.sin(t * 13)) if u < q else (.95, 1.35)), mood='smug' if u < q else 'happy', look=(-.2, .1) if u < q else (1, -.5), talk=.6 * abs(math.sin(t * 13)) if u < q else 0)
        if k > .02: c.save(); c.translate(330, 560); c.scale(k, k); think41(c, 0, -14, 540, 344, (-20, 196), think=True); soup41(c, 14, 92, 210, t); c.restore()
def s_go(c, t, u, d):
    """Wrong."""
    ph = t * 8; q = on(sign, 17) + .10
    with cam(c, lerp(1.0, 1.04, ease(u / d)), 620, 860):
        P = white41(c, t, 'flat', 'late', .4); cabin41(c, t=t, P=P); v = ramp(u, .0, 1.05); X, Y = lerp(80, 1120, v), 800 + 90 * math.sin(v * math.pi * 1.25 + .5) - 40
        c.save(); c.rectangle(-300, -300, W + 600, 1130); c.clip(); crow27(c, X, Y + 46, 34, t, 1.0, 1) if False else birdy41(c, X, Y, 46, t); c.restore(); tracks41(c, 540, FY, FS, P, ph / math.pi, 9); back41(c, 540, FY, FS, ph, t)
    cross_(c, 540, 985, 168, u - q)
def birdy41(c, x, y, s, t):
    """A crow, a long way off. It has air under it."""
    f = math.sin(t * 15); [(path(c, ('M', x, y), ('C', x + m * s * .4, y - s * (.55 * f + .15), x + m * s * .8, y - s * (.65 * f + .05), x + m * s * 1.15, y - s * .45 * f + s * .08), ('C', x + m * s * .8, y - s * (.35 * f - .16), x + m * s * .4, y - s * (.20 * f - .20), x, y + s * .22), 'Z'), fillc(c, '2B2F5C')) for m in (-1, 1)]; oval(c, x + s * .06, y + s * .06, s * .36, s * .17, .06); fillc(c, '1F2350'); poly(c, [(x + s * .38, y), (x + s * .62, y + s * .08), (x + s * .38, y + s * .12)]); fillc(c, 'E0A23C')
# ---------------- an hour more ----------------
SKIN = rgb('D3DBFB')
def s_wind(c, t, u, d):
    """The wind goes the same way as he does."""
    q = on(mitt, 2) - .02; v = ramp(u, q, q + .85); k = ease(ramp(u, q - .30, q)); r = 188; x, y = 300, 980; hx, hy = lerp(.55, 1.85, k), lerp(.95, -.35, k); sh = (x + r * .82, y + r * 1.75); h = (x + hx * r, y + hy * r)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 560, 860, dx=6 * math.sin(t * 31) * (1 - v)):
        P = white41(c, t, 'flat', 'late', .5, wind=1.0); wind41(c, t, clamp(.4 + 1.2 * k), 10, '9FB6D6', 3, 520, 1240, -230); cabin41(c, t=t, P=P); bust(c, x, y, r, t, hands=((-.95, 2.7), None), mood='shock' if u > q else 'cold', look=(1, -.7), tilt=-.04); arm3(c, sh, joint(*sh, *h, r * 1.25, r * 1.2, 1), h, r, TEAL, SKIN if u > q - .02 else EMBER)
        if u > q: w = v ** .75; mitten41(c, lerp(h[0] + 60, CABX - 40, w), lerp(h[1] - 30, CABY + 4, w) - 150 * math.sin(w * math.pi), lerp(190, 15, w ** .7), .6 + v * 15, t=t)
def s_hour(c, t, u, d):
    """One mitten."""
    ph = t * 10.5; k = lerp(.5, 1.0, ease(u / d))
    with cam(c, lerp(1.0, 1.04, ease(u / d)), 620, 860): P = white41(c, t, 'flat', 'late', k, wind=.4); wind41(c, t, .55, 6, 'A9BBD8', 9, 560, 1300, -190); cabin41(c, t=t * 2.2, P=P); tracks41(c, 540, FY, FS, P, ph / math.pi, 9); back41(c, 540, FY, FS, ph, t, bare=1)
def s_hand(c, t, u, d):
    """Knock, knock."""
    q1, q2 = on(mitt, 10) - .02, on(mitt, 12) - .04; kn = max(math.exp(-((u - q) / .055) ** 2) for q in (q1, q1 + .24, q2, q2 + .22)); r = 180; x, y = 330, 900; hx, hy = 690, 960
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 560, 900):
        P = white41(c, t, 'late', wind=.4); bust(c, x, y, r, t, hands=(None, None), mood='cold', look=(1, .25), blue=.45, shiver=.6, blink=blink_(u, .30)); sh = (x + r * .80, y + r * 1.75); jac = mix(TEAL, rgb('3E6FD0'), .32); line(c, [sh, (hx - 40, hy + 330)], r * .60, INK); line(c, [sh, (hx - 40, hy + 330)], r * .40, jac)
        c.save(); c.translate(hx, hy); c.rotate(.06 * kn); c.translate(-hx, -hy); bare_hand(c, hx, hy, 172, .85, t, .06); c.restore(); rr(c, hx - 74, hy + 236, 150, 78, 34); fill_stroke(c, PAPER, 14)
        s2 = (x - r * .80, y + r * 1.75); K = (lerp(486, 566, kn), lerp(1060, 1004, kn)); arm3(c, s2, (x + r * .10, y + r * 2.0), K, r, jac)
        [soundword(c, 'TOK', X, Y, 88, rgb('8FB4E8'), u - q, .7, 0, -36, a_) for q, X, Y, a_ in ((q1, 916, 740, .12), (q1 + .24, 960, 620, -.10), (q2, 916, 740, .12), (q2 + .22, 960, 620, -.10))]
# ---------------- a tent ----------------
TX, TY, TS = 650, 1050, 262
def far41(c, t, wind=.3): P = white41(c, t, 'late', 'dusk', .06, wind=wind); cabin41(c, t=t, P=P); return P
def s_orange(c, t, u, d):
    """Up ahead."""
    with cam(c, lerp(1.0, 1.045, ease(u / d)), 600, 940): P = far41(c, t); wind41(c, t, .5, 5, 'A3B6D4', 9, 760, 1300, -150); tent41(c, TX, TY, TS, t, P=P, flap=.6)
def s_people(c, t, u, d):
    """People!"""
    r = 235; y = 930 - 26 * abs(math.sin(u * 13))
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 900): P = white41(c, t, 'late', wind=.3); bust(c, 540, y, r, t, hands=((-1.45, -.35), (1.45, -.35)), mood='laugh', talk=.7, look=(0, 0)); [line(c, [(540 + math.cos(a) * r * 1.65, y - 20 + math.sin(a) * r * 1.65), (540 + math.cos(a) * r * 2.05, y - 20 + math.sin(a) * r * 2.05)], 15, rgb('FF8A3C')) for a in [-math.pi * v for v in (.12, .26, .40, .60, .74, .88)]]
def s_run(c, t, u, d):
    """As fast as he can."""
    ph = t * 19; f, h = run41(ph); y = 1150 - 34 * abs(math.sin(ph))
    with cam(c, 1.0, 540, 900):
        P = white41(c, t, 'late', wind=1.6); R = random.Random(4); [line(c, [(X, Y), (X + L_, Y)], 9, P[3], .8) for X, Y, L_ in [((R.uniform(0, 1600) - t * 3300 * R.uniform(.7, 1)) % 1700 - 360, R.uniform(520, 1230), R.uniform(150, 330)) for _ in range(12)]]; heropack(c, 540, y, 620, t, feet=f, hands=h, lean=.30, mood='laugh', talk=.6, look=(.9, 0)); [snowkick41(c, 470, 1160, (t * 3.0 + i / 3) % 1 * .55, 1.0, 5, int(t * 3 + i / 3) + 7 * i) for i in range(3)]
def s_two(c, t, u, d):
    """The same picture. Then he is there."""
    q1, q2 = on(tent, 10) + .06, on(tent, 12) + .10; k1, k2 = ramp(u, q1 - .16, q1), ramp(u, q2 - .18, q2); hit = shake(u, q2, 16, 9, 52) + shake(u, q1, 7, 9, 52)
    with cam(c, 1.045, 600, 940, dy=hit):
        P = far41(c, t); hop = 26 * math.sin(clamp((u - q2) / .22) * math.pi); tent41(c, TX, TY, TS, t, P=P, flap=.6, hop=hop)
        if k1 > .01: boot41(c, -420, lerp(400, TY + 40, k1 ** 2.2), 560, leg=2.9, snow=float(k1 >= 1))
        if k2 > .01: boot41(c, TX - 172 - 566, lerp(TY - 760, TY + 14, k2 ** 2.2), 560, leg=2.9, snow=float(k2 >= 1))
        snowkick41(c, 60, TY + 30, u - q1, 1.1, 9, 3); snowkick41(c, TX - 230, TY + 8, u - q2, 1.2, 12, 5)
def s_small(c, t, u, d):
    """Oh."""
    q = on(small, 2); k = ease(ramp(u, 0, .22)); w = ramp(u, q + .10, q + .34); r = 196; x, y = 452, 950; mx, my = 800, lerp(1000, 742, k)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 560, 880):
        P = white41(c, t, 'late', 'dusk', .06); cabin41(c, t=t, P=P) if False else None; bust(c, x, y, r, t, hands=(None, None), mood='calm' if u < q + .30 else 'tired', look=(1, -.35) if u < q + .34 else (-.1, .2), blink=blink_(u, q + .30)); sh = (x + r * .82, y + r * 1.75); h = (mx - 16, my + 34); mitten41(c, mx, my, 250, .10 + .10 * math.sin(t * 3) * (1 - w), 1.0, ease(w) * 2.4, 1.0, t); arm3(c, sh, joint(*sh, *h, r * 1.25, r * 1.2, 1), h, r); s2 = (x - r * .82, y + r * 1.75); h2 = (x - r * 1.05, y + r * 1.05); arm3(c, s2, (x - r * 1.55, y + r * 1.95), h2, r, TEAL, SKIN)
def s_sight(c, t, u, d):
    """Why nobody can tell."""
    a, b = on(think, 2) - .06, on(think, 8) - .06; q0, q1 = on(think, 5) + .04, on(think, 10) + .06; k = ramp(u, a, a + .22); n = ramp(u, b, b + .22); gone = ease(ramp(u, b - .20, b))
    with cam(c, lerp(1.0, 1.04, ease(u / d)), 540, 860):
        P = white41(c, t, 'late', 'dusk', .08, dust=0); eyeline41(c, t, k * (1 - gone), n, P=P); head(c, 132, 860, 98, look=(1, 0), halo=False, mood='calm', blink=0); cross_(c, 884, 890, 100, u - q0) if u < b - .06 else None; tick_(c, 404, 700, 66, u - q1)
def s_what(c, t, u, d):
    """The smoke asks the same thing."""
    k = ramp(u, on(think, 11) - .05, on(think, 15) + .10)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 620, 860): P = white41(c, t, 'late', 'dusk', lerp(.10, .30, u / d)); cabin41(c, t=t, P=P, ask=max(.05, k), k=.97); tracks41(c, 540, FY, FS, P, 0, 9); back41(c, 540, FY, FS, 0, t)
# ---------------- the right thing ----------------
def s_trust(c, t, u, d):
    """Two cabins, one in each eye."""
    q = on(stop, 5) + .10; lid = max(blink_(u, .42) * .9, ease(ramp(u, q, q + .16)))
    with cam(c, lerp(1.0, 1.08, ease(u / d)), 540, 880): eyes41(c, t, lid, (.10 * math.sin(t * 2), 0), .97)
    vignette(c, .20, (.12, .16, .34))
def s_halt(c, t, u, d):
    """The right step."""
    q = on(stop, 9) + .02; k = ramp(u, q - .16, q); up = ease(ramp(u, .05, q - .20)); hit = shake(u, q, 13, 9, 50); py = lerp(lerp(1180, 1010, up), 1186, k ** 2) if u > .05 else 1180; s_ = 640; x, y = 340, 1190
    with cam(c, lerp(1.0, 1.03, ease(u / d)), 540, 900, dy=hit):
        P = white41(c, t, 'late', 'dusk', .42); cabin41(c, t=t, P=P, k=.95); hy = (py - 1186) / s_; heropack(c, x, y, s_, t, lit=.98, hands=((-.13, .20), (.300, .06 + hy)), mood='cross', look=(.5, .1), blink=blink_(u, .12)); pole41(c, x + .300 * s_ + 4, py, 545, .98); a = (x + .300 * s_, y - s_ * .56 + s_ * (.06 + hy)); c.new_path(); c.arc(a[0], a[1], s_ * .042, 0, 7); fill_stroke(c, EMBER, s_ * .021); snowkick41(c, x + .300 * s_ + 4, 1186, u - q, 1.1, 11, 4); oval(c, x + .300 * s_ + 4, 1192, 44, 13) if u > q else None; fillc(c, P[1]) if u > q else c.new_path()
    tick_(c, 800, 900, 96, u - q - .10)
def s_dig(c, t, u, d):
    """Out of the wind."""
    ph = t * 9; a = math.sin(ph); k = u / d; y = 1010
    with cam(c, lerp(1.0, 1.05, ease(k)), 540, 940):
        P = white41(c, t, 'late', 'dusk', lerp(.55, .75, k), wind=1.2); n = 1 + int(ramp(u, .10, .95) * 2.99); hole41(c, t, P, lit=.95, n=n); wind41(c, t, .9, 8, 'B9C8E4', 5, 520, 800, -60, 2600)
        sx, sy = 520 + 60 * a, 1130 + 46 * -a; f = ((-.13, 0), (.10, 0)); heropack(c, 620, 1196, 420, t, facing=-1, feet=f, lean=-.22 - .10 * a, hands=((-.20 - .03 * a, .13 - .05 * a), (-.05 - .03 * a, .20 - .03 * a)), mood='calm', look=(-.9, .5)); hx, hy_ = 620 - 420 * .24, 1196 - 420 * .37 - 16 * a; line(c, [(hx + 96, hy_ - 86), (hx - 60, hy_ + 74)], 17, INK); line(c, [(hx + 96, hy_ - 86), (hx - 60, hy_ + 74)], 8, rgb('E9A35A')); c.save(); c.translate(hx - 78, hy_ + 92); c.rotate(.80); rr(c, -34, -8, 68, 76, 16); fill_stroke(c, rgb('9FB0D6'), 11); c.restore()
        for i in range(8): v = (t * 1.45 + i / 8) % 1; X, Y = lerp(500, 250, v), 1120 - 420 * v + 330 * v * v - 60; r = 20 * (1 - v * .4); c.new_path(); c.arc(X, Y, r, 0, 7); fill_stroke(c, (1, 1, 1), 6, rgb('6E83B4'))
def s_wait(c, t, u, d):
    """Nine hours in two seconds."""
    k = ease(ramp(u, .10, d - .25)); y = 1010
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 560, 980):
        P = white41(c, t, 'dusk', 'night', k, wind=1.0); lit = lerp(.93, .74, k); hole41(c, t, P, lit=lit, n=3); wind41(c, t, .7, 7, '7E92C4', 5, 520, 800, -60, 2600); pole41(c, 880, 1016, 330, lit)
        rr(c, 466, 1122, 250, 78, 30); fill_stroke(c, mt(SUN, lit), 13, mink(lit)); sit(c, 590, 1142, 330, t, hug=1.0, mood='cold' if u > .8 else 'calm', look=(.6 * math.sin(u * 2.4), -.1), blink=blink_(u, .5, 1.3), rock=.4); [breath(c, 590, 900, 74, t + i * .75, 1.5, .5) for i in range(1)]
    tick_(c, 884, 560, 84, u - on(stop, 19) - .04)
# ---------------- 2:14 AM ----------------
NX, NY, NR = 486, 1226, 116
def night41(c, t, lamp=1.0, rib=0.0, lit=.72, dy=0.0, smoke=1.0, tilt=0.0, up=0.0, wind=.3):
    P = white41(c, t, 'night', wind=.1); cabin41(c, t=t, P=P, k=.60, lit=lamp, smoke=smoke); return P
def fore41(c, t, P, rib=0.0, lit=.72, tilt=0.0, up=0.0): pole41(c, 800, 1132, 390, lit, 0, rib, t, .4); nest41(c, NX, NY, NR, t, P, lit, tilt, up)
def s_late(c, t, u, d):
    """Still here."""
    r = 178; x, y = 540, 900
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 900):
        P = white41(c, t, 'night'); [block41(c, 64 + 150 * i + 60 * (j % 2), 1100 - 104 * j, 148, 104, P, .02 * (-1) ** i, .74) for j in range(3) for i in range(2 - (j > 1))]; bust(c, x, y, r, t, hands=((.42, 1.66), (-.42, 1.72)), mood='tired' if u < .75 else 'cold', look=(.35, -.2), blink=blink_(u, .30, 1.12), blue=.35, shiver=.5); [breath(c, x, y + 60, r * .8, t, 1.6, .5)]; snowcap41(c, x, y, r, .80)
        path(c, ('M', -200, 1270), ('C', 160, 1200, 380, 1250, 540, 1240), ('C', 760, 1230, 900, 1200, 1300, 1260), ('L', 1300, 2200), ('L', -200, 2200), 'Z'); lgrad(c, 0, 1200, 0, 1800, ((0, mix(P[2], (1, 1, 1), .10)), (1, P[0]))); c.fill_preserve(); c.set_source_rgb(*mink(.7)); c.set_line_width(14); c.stroke()
    vignette(c, .30)
def s_out(c, t, u, d):
    """Then it is dark over there."""
    q = on(dark, 7) + .08; k = 1.0 if u < q else 0.0
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 620, 860): P = night41(c, t, k, smoke=1.0 if u < q else .3); fore41(c, t, P, tilt=0 if u < q + .2 else .10)
    vignette(c, .30)
def walker41(c, t, x, y, s, a=1.0, face=-1, walk=1.0): [ring41(c, x, y + s * .01, ((t * 1.4 + i / 2) % 1) * .9, s * .34, a=.8 * a) for i in range(2)]; return carrier(c, x, y, s, t, walk=walk, face=face, a=a)
def s_comes(c, t, u, d):
    """A smaller light. And then not smaller."""
    q = on(dark, 8) - .02; k = ease(ramp(u, q, q + .30)); v = ramp(u, q + .1, d); s_ = lerp(26, 74, v ** 1.3); x, y = lerp(CABX - 22, 640, v), lerp(702, 752, v)
    with cam(c, lerp(1.05, 1.08, ease(u / d)), 620, 860): P = night41(c, t, 0, smoke=.3); (walker41(c, t, x, y, s_, k) if k > .02 else None); fore41(c, t, P, tilt=.10, up=-.10 * ramp(u, q + .4, d))
    vignette(c, .30)
def s_big1(c, t, u, d):
    """And bigger."""
    v = ease(u / d); s_ = lerp(150, 190, v); x, y = lerp(628, 618, v), lerp(838, 872, v)
    with cam(c, lerp(1.08, 1.10, v), 620, 860): P = night41(c, t, 0, smoke=.3); walker41(c, t, x, y, s_); fore41(c, t, P, tilt=.10, up=-.35)
    vignette(c, .30)
def s_big2(c, t, u, d):
    """And bigger."""
    v = ease(u / d); r = 186; x, y = 540, lerp(930, 1010, ease(ramp(u, .35, .8))); lit = lerp(.80, 1.0, v)
    with cam(c, lerp(1.0, 1.05, v), 540, 900):
        P = white41(c, t, 'night'); glow(c, 760, 330, lerp(500, 1300, v), SUN, .75 * v); glow(c, 760, 330, lerp(260, 640, v), SUN_L, .95 * v); [block41(c, 64 + 150 * i + 60 * (j % 2), 1100 - 104 * j, 148, 104, P, .02 * (-1) ** i, .80) for j in range(3) for i in range(2 - (j > 1))]; bust(c, x, y, r, t, hands=((-.80, 1.55), (.80, 1.55)), mood='shock', look=(.55, -1.0), spark=lerp(.4, 1.5, v)); snowcap41(c, x, y, r)
        path(c, ('M', -200, 1270), ('C', 160, 1200, 380, 1250, 540, 1240), ('C', 760, 1230, 900, 1200, 1300, 1260), ('L', 1300, 2200), ('L', -200, 2200), 'Z'); lgrad(c, 0, 1200, 0, 1800, ((0, mix(P[2], (1, 1, 1), .10)), (1, P[0]))); c.fill_preserve(); c.save(); c.clip(); c.set_operator(cairo.OPERATOR_ADD); glow(c, 760, 1180, lerp(420, 980, v), rgb('FFC24A'), .62 * v); c.restore(); path(c, ('M', -200, 1270), ('C', 160, 1200, 380, 1250, 540, 1240), ('C', 760, 1230, 900, 1200, 1300, 1260), ('L', 1300, 2200), ('L', -200, 2200), 'Z'); c.set_source_rgb(*mink(.7)); c.set_line_width(14); c.stroke()
    vignette(c, .22)
def s_tie(c, t, u, d):
    """On the side of the pole where nobody has walked."""
    q = on(close, 7) - .10; k = ramp(u, .10, q); b = out_back(ramp(u, q, q + .30), 1.6); w = math.sin(t * 11) * (1 - ramp(u, q + .2, q + .5)); off = ease(ramp(u, q + .62, q + 1.1))
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 600, 860):
        P = white41(c, t, 'night'); glow(c, 800, 520, 900, SUN, .50); [ring41(c, 800, 1168, ((t * .8 + i / 3) % 1) * .9, 190, a=.7) for i in range(3)]; stands37(c, 800, 1166, 118, t); lamp37(c, 800, 470, .82, t, 70); pole41(c, 560, 1250, 820, .95)
        kx, ky = 560, 676; H1, H2 = (lerp(kx + 74 + 14 * w, 760, off), lerp(ky - 8 + 10 * w, 860, off)), (lerp(kx + 66 - 14 * w, 850, off), lerp(ky + 44 - 10 * w, 880, off)); (bow(c, kx, ky, 190 * max(.04, b), t, .5) if u > q - .02 else (line(c, [(kx - 60 * k, ky + 90 * k), (kx, ky), (H1[0], H1[1])], 24, INK), line(c, [(kx - 60 * k, ky + 90 * k), (kx, ky), (H1[0], H1[1])], 14, RIB))); darkarm39(c, (736, 700), (770, 860), H2, 1, 44); darkarm39(c, (872, 700), (900, 850), H1, -1, 44)
        x, y, r = 190, 1300, 150; path(c, ('M', x - r * 1.35, y + r * 4), ('C', x - r * 1.35, y + r * 1.4, x - r * .9, y + r * .95, x, y + r * .9), ('C', x + r * .9, y + r * .95, x + r * 1.35, y + r * 1.4, x + r * 1.35, y + r * 4), 'Z'); fill_stroke(c, mt(TEAL, .85), 17, mink(.8)); head(c, x, y, r, face=False, halo=False, tilt=.16)
    vignette(c, .22)
def s_back(c, t, u, d):
    """Home, over nothing."""
    v = ease(ramp(u, 0, 1.25)); s_ = lerp(210, 22, v ** .7); x, y = lerp(660, CABX - 16, v), lerp(900, 703, v ** .8); on_ = 1.0 if u > 1.34 else 0.0
    with cam(c, lerp(1.06, 1.0, ease(u / d)), 620, 860): P = night41(c, t, on_, smoke=.3 + .7 * on_); (walker41(c, t, x, y, s_, 1 - ramp(u, 1.16, 1.32), face=1) if u < 1.32 else None); fore41(c, t, P, rib=1.0, tilt=.10, lit=lerp(.86, .72, v))
    vignette(c, .30)
# ---------------- the first sun ----------------
def shadow41(c, x, y, fn, k=1.0, len_=1.5, a=.55, flat=.20):
    """The same figure once more, lying on the snow, away from the sun."""
    c.push_group(); c.save(); c.translate(x, y); c.transform(cairo.Matrix(1, 0, -len_ * k, -flat, 0, 0)); c.translate(-x, -y); fn(c); c.restore(); p = c.pop_group(); c.set_source_rgba(*rgb('8F86CC'), a); c.mask(p)
def s_shadow(c, t, u, d):
    """His old friend is back."""
    SUNNY[0] = ease(ramp(u, .1, .7)); q = on(sun, 4); k = ease(ramp(u, .15, q + .25)); w = math.sin(t * 9) * ramp(u, q, q + .1); hands = ((-.13, .19), (.24, -.12 + .03 * w) if u > q - .05 else (.13, .19)); X, Y = 300, 1096; f = lambda c: hero(c, X, Y, 520, hands=hands, facing=1, mood='calm')
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 900):
        vista41(c, t, 0.0, near=False); nearsnow41(c, t, 960, 0.0, ripples=k); shadow41(c, X, Y, f, k, 1.20, .80 * k, .28); shadow41(c, 700, 1030, lambda c: pole41(c, 700, 1030, 360, 1, 0, 1, t), k, 1.20, .80 * k, .28); pole41(c, 700, 1030, 360, 1, 0, 1, t, .3); heropack(c, X, Y, 520, t, hands=hands, mood='happy' if u > q else 'calm', look=(.9, .4), blink=blink_(u, .45))
    vignette(c, .16, (.2, .1, .3)); SUNNY[0] = 0
def s_sink(c, t, u, d):
    """It goes down very quietly."""
    SUNNY[0] = 1.0; q = on(sun, 10) - .05; k = ramp(u, q, d) ** 1.35 * .80
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 620, 860): vista41(c, t, k); shadow41(c, 540, FY, lambda c: away29(c, 540, FY, FS, 0, t), 1, 1.25, .5); shadow41(c, 800, 1090, lambda c: pole41(c, 800, 1090, 330), 1, 1.25, .5); pole41(c, 800, 1090, 330, 1, 0, 1, t, .3); back41(c, 540, FY, FS, 0, t, pole=False)
    SUNNY[0] = 0
def s_poke(c, t, u, d):
    """No, it isn't."""
    SUNNY[0] = 1.0; q = on(cloud, 1) + .04; k = ramp(u, q - .16, q + .02); w = ramp(u, q + .02, q + .25); s_ = 330; x, y = 300, 902; hx, hy = lerp(.10, .26, k), lerp(.06, .13, k); H_ = (x + s_ * (hx + .02), y - s_ * .56 + s_ * hy); T_ = (lerp(560, 640, k), lerp(840, 1060, k))
    with cam(c, lerp(1.42, 1.50, ease(u / d)), 420, 880, dx=90, dy=40):
        gap41(c, t, 0.0); D = math.hypot(T_[0] - H_[0], T_[1] - H_[1]); P0 = (H_[0] - (T_[0] - H_[0]) * .22, H_[1] - (T_[1] - H_[1]) * .22); lean = .20 * k + .16 * w * math.sin(u * 30) * math.exp(-w)
        cut = clamp((897 - H_[1]) / (T_[1] - H_[1] + 1e-6)); T2 = (lerp(H_[0], T_[0], min(1, cut)), lerp(H_[1], T_[1], min(1, cut))); line(c, [P0, T2], 17, INK); line(c, [P0, T2], 8, rgb('E9EEF8')); bow(c, lerp(H_[0], T_[0], .22), lerp(H_[1], T_[1], .22), 44, t, .4); heropack(c, x, y, s_, t, lean=lean, hands=((-.20, -.02) if w > .02 else (-.13, .19), (hx, hy)), mood='shock' if w > .3 else 'calm', look=(.9, .9))
        [(c.new_path(), c.arc(T2[0] + math.cos(a_) * 90 * v, 897 - abs(math.sin(a_)) * 60 * v, 26 * (1 - v) + 4, 0, 7), fillc(c, 'FFFFFF', .9 * (1 - v))) for v in [ramp(u, q - .02, q + .45)] if 0 < v < 1 for a_ in (.2, .8, 1.5, 2.3, 2.9)]
    SUNNY[0] = 0
def s_cloud(c, t, u, d):
    """Down it goes."""
    SUNNY[0] = 1.0; k = ease(ramp(u, .02, d - .15)) * .80; b = ease(ramp(u, .10, .45)); x = lerp(300, 226, b); r = .5 + .5 * math.sin(t * 40)
    with cam(c, lerp(1.10, 1.0, ease(u / d)), 500, 900): gap41(c, t, k); pole41(c, 372, 908, 150, 1, 0, 1, t); heropack(c, x, 902, 172, t, hands=((-.24, -.08 + .03 * r), (.24, -.08 - .03 * r)) if u < 1.0 else ((-.05, -.14), (.05, -.14)), mood='shock', look=(1, .8), lean=-.12 * b)
    SUNNY[0] = 0
def s_eleven(c, t, u, d):
    """The title picture, with the rest of it."""
    n = 10 * ramp(u, .06, .92) + ramp(u, 1.06, 1.22)
    with cam(c, lerp(1.04, 1.0, ease(u / d)), 540, 900): above41(c, t, 1.0, n)
def s_next(c, t, u, d):
    """The first picture, with the rest of it."""
    SUNNY[0] = 1.0
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 620, 860): vista41(c, t, 1.0); shadow41(c, 540, FY, lambda c: away29(c, 540, FY, FS, 0, t), 1, 1.25, .5); tracks41(c, 540, FY, FS, P41('dawn'), 0, 9); back41(c, 540, FY, FS, 0, t, rib=1)
    SUNNY[0] = 0
def s_over(c, t, u, d):
    """All the way across."""
    k = ease(u / d)
    with cam(c, lerp(1.12, 1.0, k), 560, 900): over41(c, t, 1.0, .75 * ramp(u, .7, d) ** 1.3); top29(c, 330, 1530, math.pi, t, 1.55, .1 * math.sin(t * 3)); pole = (800, 1540); line(c, [pole, (960, 1576)], 12, rgb('9C93D2'), .7); c.new_path(); c.arc(*pole, 13, 0, 7); fill_stroke(c, rgb('2B2F5C'), 6); bow(c, *pole, 66, t, .4)
def s_foot(c, t, u, d):
    """Next to it, his own boot looks very big and very careful."""
    q = on(end, 14) - .02; k = ease(ramp(u, q + .16, q + .46)); b = ease(ramp(u, q + 1.02, q + 1.22)); y = lerp(lerp(2150, 1230, k), 1330, b); cr = u - q - .80; e = u - (d - .95); fog = ease(ramp(u, d - .85, d - .02))
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 560, 920, dy=shake(u, q + .46, 5, 9, 40)):
        edge41(c, t); barefoot41(c, 650, 936, 330, .10, .95); bootup41(c, 392, y, 420, -.03)
        if cr > 0: [(lambda X, Y, r, a: (poly(c, [(X + r * math.cos(a + j * 1.26) * (.8 + .3 * (j % 2)), Y + r * math.sin(a + j * 1.26)) for j in range(5)]), fill_stroke(c, (1, 1, 1), 6, rgb('8F86C4'))))(520 + 46 * i + 20 * cr * (i - 2), 778 - 26 * cr - 240 * cr * cr * .3 * (1 + i % 2), 26 * max(.05, 1 - .62 * cr) * (1 - .1 * i), i + cr * 3) for i in range(5) if cr < 1.5]
    if fog > .005: g = cairo.LinearGradient(0, lerp(2100, -700, fog), 0, lerp(2700, 300, fog)); g.add_color_stop_rgba(0, .955, .968, .985, 0); g.add_color_stop_rgba(1, .955, .968, .985, 1); c.set_source(g); c.rectangle(-10, -10, W + 20, H + 20); c.fill()

SHOTS = [(0, s_walk), (hook.at(9) - .10, s_same), (white.t0 - .10, s_storm), (white.at(3) - .14, s_line), (white.at(12) - .08, s_flip), (white.at(18) - .08, s_palm), (title.t0 - .32, s_title), (sign.t0 - .10, s_sign), (sign.at(8) - .08, s_but), (sign.at(15) - .08, s_go), (mitt.t0 - .10, s_wind), (mitt.at(5) - .10, s_hour), (mitt.at(8) - .06, s_hand),
         (tent.t0 - .10, s_orange), (tent.at(6) - .06, s_people), (tent.at(7) - .05, s_run), (tent.at(9) - .12, s_two), (small.t0 - .13, s_small), (think.t0 - .10, s_sight), (think.at(11) - .10, s_what), (stop.t0 - .10, s_trust), (stop.at(6) - .06, s_halt), (stop.at(10) - .12, s_dig), (stop.at(17) - .06, s_wait),
         (dark.t0 - .10, s_late), (dark.at(1) - .06, s_out), (dark.at(8) - .12, s_comes), (close.t0 - .10, s_big1), (close.at(2) - .08, s_big2), (close.at(4) - .10, s_tie), (close.at(11) - .06, s_back), (sun.t0 - .20, s_shadow), (sun.at(6) - .12, s_sink), (cloud.t0 - .10, s_poke), (cloud.at(3) - .10, s_cloud), (cloud.at(9) - .10, s_eleven), (end.t0 - .12, s_next), (end.at(7) - .14, s_over), (end.at(14) - .14, s_foot)]
START.update({f.__name__: a for a, f in SHOTS}); STARTS = [a for a, _ in SHOTS] + [TOTAL]; [ch.__setitem__('t1', q) for ch in CH for q in STARTS if ch['words'][-1][2] - .02 < q < ch['t1']]
NOCLOCK = {'s_title', 's_sign'}
def draw(c, t):
    c.set_source_rgb(*rgb('E8EFF7')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; nm = f.__name__; _now[0] = nm; u = t - STARTS[i]; SUNNY[0] = 0.0
    c.save(); f(c, t, u, STARTS[i + 1] - STARTS[i]); c.restore(); SUNNY[0] = 0.0
    if nm not in NOCLOCK: night_clock(c, CLOCK(t), M0, M1, pulse=.5 + .5 * math.sin(t * 5) if nm == 's_shadow' else 0)
    night_tag(c, NIGHT); draw_caption(c, CH, t, CAP_Y); (follow_button(c, t - TOTAL + 1.0) if t > TOTAL - 1.0 else None)
if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2)); m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet': P_ = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P_ * 10:P_ * 10 + 10], f'out/ep41_s{P_}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'words': [print(k, [(i, w[0]) for i, w in enumerate(L[k].words)]) for k, _, _ in PLAN]
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
