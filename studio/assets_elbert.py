"""Set pieces for Night 50 (lost on the highest mountain in Colorado, and a number he does not know keeps texting). The mountain in four kinds of light (`mount50`: night with a moon that is almost full, as it really was, nine in the morning, dusk, sunrise) with its trails (`trail50`) and people who are only lights on it (`dot50`, `ring50`: a phone that rings, seen from far away). A grove of aspens, whose bark is full of eyes, that is what aspens look like (`aspen50`: they look where one tells them to). His phone (`ph50`) with a missed call, a text, a call that comes in and a whole conversation of one side only (`text50`, `call50`, `thread50`), and two mittens that hold it (`grip50`). The search team in orange: five faces and whole people (`sar50`, `team50`, `sarw50`), the lot at the trailhead with his car (`lot50`), the way of the night on a map with contour lines (`map50`), a room in a lodge with a door (`room50`), nine people who do not pick up either (`grid50`), a card that says what is true (`card50`), him in a team jacket (`him50`)."""
import rig
from assets_walk import *
from assets_shell import car46, lamp46
from assets_poles import side26

C50 = rgb('8FE3FF')      # the light of a phone
ORG, ORGD = rgb('FF7A2A'), rgb('C9501A')
def lit50(c, x, y, r, a=.6, col=C50, up=-1):
    """The light of a phone on a round face, from below (up=-1) or from the side."""
    if a <= .01: return
    c.save(); c.new_path(); c.arc(x, y, r * .95, 0, 7); c.clip(); c.set_operator(cairo.OPERATOR_ADD); g = cairo.LinearGradient(x, y + r * 1.1, x, y - r * .55); g.add_color_stop_rgba(0, *col, .75 * a); g.add_color_stop_rgba(.5, *col, .28 * a); g.add_color_stop_rgba(1, *col, 0); c.set_source(g); c.paint(); c.restore()
# ---------------- the mountain ----------------
TOD50 = {
 'night': dict(sky=('060A24', '0E1746', '24398A', '5B7BC4'), snow=('E3EAFF', '8C9EE0'), shade='5468B8', rock='2E3C80', far='33489A', wood=('22357A', '16245A', '0B133A'), gold='3E4F92', ground=('16225A', '080D2C'), star=1, lit=.62),
 'nine':  dict(sky=('2F7FD6', '74B4EE', 'BFE0F6', 'EAF4EC'), snow=('FFFFFF', 'CFE0F8'), shade='9DB6E2', rock='8F8CA8', far='9FBCE0', wood=('5E9A74', '3C7C5C', '23543F'), gold='F6B93A', ground=('E7C070', '9A6A38'), star=0, lit=1.0),
 'dusk':  dict(sky=('1C1C58', '6A3F92', 'E8787C', 'FFC27A'), snow=('FFD3C4', 'A884C0'), shade='7A62B0', rock='54448C', far='7A5A9C', wood=('4C4284', '35306C', '1D1C48'), gold='8A5A7A', ground=('3A3270', '16163E'), star=.25, lit=.74),
 'sun':   dict(sky=('4C66C0', 'C98AB4', 'FFB98A', 'FFE9AE'), snow=('FFF0D2', 'F0AFA8'), shade='B98AB8', rock='8E6A98', far='B48AB0', wood=('8A6A8C', '644E7C', '3E3460'), gold='FFC45A', ground=('8A6A84', '3E3258'), star=0, lit=.95),
}
S50 = [(-190, 1010), (-60, 930), (70, 850), (180, 742), (290, 650), (390, 560), (470, 498), (540, 470), (620, 478), (700, 516), (780, 596), (850, 632), (930, 640), (1010, 700), (1110, 800), (1220, 890), (1290, 930)]      # the ridge of Mount Elbert: broad, round, not dramatic at all
def _ridge(P, n=9): return dense49(P, n)
def _mount(tod):
    T_ = TOD50[tod]
    def d(c):
        c.translate(200, 0); R = random.Random(11); g = cairo.LinearGradient(0, 0, 0, 1000); [g.add_color_stop_rgb(i / 3, *rgb(q)) for i, q in enumerate(T_['sky'])]; c.set_source(g); c.paint()
        if T_['star']:
            for _ in range(190): x, y, r = R.uniform(-200, 1280), 820 * R.random() ** 1.3, R.uniform(1.0, 3.0); c.new_path(); c.arc(x, y, r, 0, 7); c.set_source_rgba(1, 1, 1, T_['star'] * R.uniform(.25, .95) * (1 - y / 900)); c.fill()
        for base, amp, k, sd in ((800, 90, .30, 2), (860, 70, .62, 5)):
            ph = [random.Random(sd + i).uniform(0, 6) for i in range(3)]; poly(c, [(-210, 1300)] + [(x, base - amp * (.55 * math.sin(x / 170 + ph[0]) + .3 * math.sin(x / 71 + ph[1]) + .15 * math.sin(x / 33 + ph[2]))) for x in range(-210, 1300, 16)] + [(1300, 1300)]); fillc(c, mix(rgb(T_['sky'][3]), rgb(T_['far']), k))
        P = _ridge(S50); shape = lambda: poly(c, [(-210, 1400)] + P + [(1300, 1400)])
        shape(); lgrad(c, 0, 470, 0, 1010, ((0, T_['snow'][0], 1), (1, T_['snow'][1], 1))); c.fill(); c.save(); shape(); c.clip()
        for q in ([(540, 466), (566, 560), (530, 640), (600, 730), (560, 830), (660, 940), (640, 1100), (1300, 1100), (1300, 900), (1010, 690), (930, 632), (850, 626), (780, 590), (700, 510), (620, 470)], [(930, 632), (960, 720), (930, 800), (1010, 920), (1300, 1000), (1300, 900)]): poly(c, dense49(q + q[:1], 5)); fillc(c, T_['shade'], .55)      # the side that has no moon
        for q in ([(290, 650), (330, 720), (300, 800), (360, 900), (200, 1000), (-200, 1000), (-200, 1000)],): poly(c, dense49(q + q[:1], 5)); fillc(c, T_['shade'], .28)
        for i in range(64):      # rock that looks out of the snow
            x, y = R.uniform(60, 1180), R.uniform(520, 900); s = R.uniform(10, 34) * (.5 + (y - 470) / 500); a = .5 + (x > 560) * .15; poly(c, [(x, y), (x + s * .5, y - s * .35), (x + s * 1.2, y + s * .10), (x + s * .8, y + s * .30), (x + s * .2, y + s * .22)]); fillc(c, T_['rock'], a * ramp(y, 500, 760))
        c.restore(); c.set_line_join(cairo.LINE_JOIN_ROUND); poly(c, P, False); c.set_source_rgba(1, 1, 1, .55 if tod != 'nine' else .9); c.set_line_width(5); c.stroke()
        for row, (y, s0, s1, n, k) in enumerate(((800, 34, 58, 70, .0), (850, 44, 74, 64, .22), (905, 58, 92, 56, .42), (965, 74, 112, 48, .60), (1035, 92, 140, 40, .76), (1115, 116, 176, 32, .90))):
            for i in range(n):
                x = -200 + 1480 * (i + R.random() * .9) / n; d_ = abs(x - 540) / 740; yy = y + 26 * math.sin(x / 110 + row) + 44 * d_ - (30 if row == 0 else 0) * math.sin(x / 60); q = mix(rgb(T_['wood'][0]), rgb(T_['wood'][1]), min(1, k * 1.2)) if k < .8 else mix(rgb(T_['wood'][1]), rgb(T_['wood'][2]), .5)
                if row and R.random() < (.30 if tod in ('nine', 'sun') else .16): r = R.uniform(s0, s1) * .30; [(c.new_path(), c.arc(x + a_ * r, yy - r * (1.2 + b_), r * m_, 0, 7), fillc(c, mix(rgb(T_['gold']), q, .12 + .3 * k))) for a_, b_, m_ in ((0, .9, .9), (-.5, .2, .8), (.5, .3, .75))]
                else: pine(c, x, yy + 10, R.uniform(s0, s1), mix(q, rgb(T_['snow'][1]), .10 * R.random()), i + 100 * row)
        [pine(c, -200 + 1480 * (i + R.random()) / 74, 1188 + 26 * R.random(), R.uniform(96, 190), mix(rgb(T_['wood'][1]), rgb(T_['wood'][2]), .55 + .45 * R.random()), 700 + i) for i in range(74)]; c.rectangle(-200, 1172, 1480, 900); lgrad(c, 0, 1172, 0, 1700, ((0, T_['wood'][2], 1), (1, T_['ground'][1], 1))); c.fill(); [pine(c, -200 + 1480 * (i + R.random()) / 60, 1212 + 20 * R.random(), R.uniform(80, 150), rgb(T_['wood'][2]), 800 + i) for i in range(60)]
        for i in range(26): x = -200 + 1480 * (i + R.random()) / 26; pine(c, x, 1250 + 60 * R.random(), R.uniform(170, 250), mix(rgb(T_['wood'][2]), rgb(T_['wood'][1]), .25 * R.random()), 900 + i)
        for i in range(15): x = -200 + 1480 * (i + R.random()) / 15; pine(c, x, 1560 + 160 * R.random(), R.uniform(330, 460), mix(rgb(T_['wood'][2]), INK, .30 * R.random()), 950 + i)
    return tex49('mount' + tod, 1480, 1920, d)
MOON50 = (846, 432)
def mount50(c, tod='night', dx=0.0, moon_=1.0, t=0.0):
    """The mountain, the sky and the woods below it. The top stands at 540, 470; the trees begin at 800; from 1150 down everything is dark forest."""
    c.set_source_surface(_mount(tod), -200 + dx, 0); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint()
    if tod in ('night', 'dusk') and moon_: moon(c, MOON50[0] + dx * .3, MOON50[1], 52)
    if tod == 'sun': sun_(c, 936 + dx * .3, 560, 46, t, 1.0)
TEAM_WAY = [(958, 1206), (884, 1150), (938, 1080), (846, 1030), (884, 960), (776, 916), (722, 868), (664, 830), (640, 770), (590, 716), (604, 650), (560, 590)]      # the right trail, from the lot to the top
HIS_WAY = [(560, 590), (520, 660), (470, 720), (404, 790), (330, 850), (262, 930), (316, 990), (404, 958), (470, 902), (430, 985), (330, 1050), (220, 1010), (150, 1075), (250, 1130)]
_way = {}
def way50(P, n=8):
    """The bent line through the points of a way, and how long it is up to each point."""
    k = tuple(P)
    if k not in _way: Q = dense49(P, n); L_ = [0.0]; [L_.append(L_[-1] + math.dist(a, b)) for a, b in zip(Q, Q[1:])]; _way[k] = (Q, L_)
    return _way[k]
def along50(P, u):
    """The point after the part u (0 to 1) of a way."""
    Q, L_ = way50(P); s = clamp(u) * L_[-1]; i = min(max(j for j in range(len(Q)) if L_[j] <= s + 1e-9), len(Q) - 2); k = (s - L_[i]) / max(1e-6, L_[i + 1] - L_[i]); return lerp(Q[i][0], Q[i + 1][0], k), lerp(Q[i][1], Q[i + 1][1], k)
def part50(P, i, n=8):
    """How far along the way its i-th point lies."""
    Q, L_ = way50(P); return L_[min(len(L_) - 1, i * n)] / L_[-1]
def trail50(c, P, u0=0.0, u1=1.0, col=PAPER, w=7, dash=(4, 17), a=.9):
    Q, L_ = way50(P); A = [along50(P, u0)] + [q for q, l in zip(Q, L_) if u0 * L_[-1] < l < u1 * L_[-1]] + [along50(P, u1)]; poly(c, A, False); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); (c.set_dash(list(dash)) if dash else None); c.set_source_rgba(*col, a); c.set_line_width(w); c.stroke(); c.set_dash([])
def dot50(c, x, y, s, t, col=SUN_L, k=1.0, face=False):
    """Somebody on the mountain, from so far away that he is only a light."""
    f = k * (.92 + .08 * math.sin(t * 9 + x)); spot49(c, x, y, s * 5.4, s * 5.4, col, .75 * f); c.new_path(); c.arc(x, y, s, 0, 7); c.set_source_rgba(1, 1, .94, min(1, f)); c.fill()
def himdot50(c, x, y, s, t, blue=0.0, sun=0.0):
    """Him, just as far away: a cap, a round head, a yellow pack."""
    spot49(c, x, y - s * .9, s * 4.2, s * 4.2, mix(rgb('AEBBFF'), C50, blue), .55 + .45 * blue); hero(c, x, y, s * 2.9, facing=-1, look=(-.5, .3), mood='cold', sun=sun)
def ring50(c, x, y, u, col=C50, n=3, r1=330, gap=.17, d=.9, a=1.0, w=8):
    """A phone rings: rings that go out from it. u: seconds since."""
    for i in range(n):
        v = (u - i * gap) / d
        if 0 < v < 1: c.new_path(); c.arc(x, y, 14 + r1 * out_cubic(v), 0, 7); c.set_source_rgba(*col, a * (1 - v) ** 1.3); c.set_line_width(w * (1 - .5 * v)); c.stroke()
# ---------------- the aspens ----------------
ASP = {'night': dict(bg=('0A1140', '1B2A6E', '2C4490'), tr=('8FA0E0', 'C3CFFF', 'E6ECFF'), sh='5265B4', mark='0D1238', gr=('2A3A84', '0C1238'), leaf='46589E', far='41549E'),
       'deep':  dict(bg=('050920', '0D1640', '1A2A62'), tr=('56689F', '8494D2', 'B4C1F2'), sh='34457E', mark='080C26', gr=('18235A', '070B24'), leaf='2F3F78', far='28376E'),
       'day':   dict(bg=('8CCBF0', 'FFE9A0', 'FFD270'), tr=('F4E6C0', 'FFF6E2', 'FFFFFF'), sh='D9BF94', mark='3A2A2E', gr=('F6C04C', 'B87A30'), leaf='FFC83A', far='F0CF86'),
       'sun':   dict(bg=('F0A68E', 'FFCE94', 'FFEBB4'), tr=('E8B8A8', 'FFE0C4', 'FFF4E0'), sh='B4849A', mark='3A2440', gr=('E09A5E', '6A4668'), leaf='FFB84A', far='E8A890')}
def _trunks(seed, n, w0, w1, x0=-260, x1=1340):
    R = random.Random(seed); return [(x0 + (x1 - x0) * (i + R.uniform(.15, .85)) / n, R.uniform(w0, w1), R.uniform(-26, 26), R.randrange(9999)) for i in range(n)]
FAR50, MID50, NEAR50 = _trunks(4, 34, 9, 18), _trunks(7, 13, 30, 46), [(-6, 118, 20, 3), (232, 74, -14, 8), (846, 82, 16, 5), (1072, 132, -24, 12)]
def knot50(c, x, y, r, col, open_=1.0, look=(0, 0), white=None, rot=0.0):
    """The scar of a branch on an aspen: it looks like an eye, with a lid and everything."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(r, r); o = max(.06, open_)
    path(c, ('M', -1.15, .10), ('C', -.6, -.95 * o, .6, -.95 * o, 1.15, .10), ('C', .55, .75 * o, -.55, .75 * o, -1.15, .10), 'Z')
    if white is not None and o > .12: c.set_source_rgb(*white); c.fill_preserve(); c.save(); c.clip(); c.new_path(); c.arc(look[0] * .42, .02 + look[1] * .26, .46, 0, 7); c.set_source_rgb(*col); c.fill(); c.new_path(); c.arc(look[0] * .42 + .15, -.14 + look[1] * .26, .13, 0, 7); c.set_source_rgb(1, 1, 1); c.fill(); c.restore(); path(c, ('M', -1.15, .10), ('C', -.6, -.95 * o, .6, -.95 * o, 1.15, .10), ('C', .55, .75 * o, -.55, .75 * o, -1.15, .10), 'Z'); c.set_source_rgb(*col); c.set_line_width(.22); c.stroke()
    else: c.set_source_rgb(*col); c.fill()
    path(c, ('M', -1.5, -.10), ('C', -.8, -1.45 * max(.4, o), .8, -1.45 * max(.4, o), 1.5, -.10)); c.set_source_rgb(*col); c.set_line_width(.20); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore()
def trunk50(c, x, w, b, sd, P, col, y1, marks=1.0, eye=None, lw=0.0):
    """One aspen, from the ground at y1 to far above the picture. eye(i, x, y, r): how the i-th knot looks (open, look, white)."""
    R = random.Random(sd); L_ = [(x - w / 2 + b * 0, y1), (x - w * .46 + b * .4, y1 * .55), (x - w * .40 + b, -20)]; Q = [(x + w * .40 + b, -20), (x + w * .46 + b * .4, y1 * .55), (x + w / 2, y1)]; col = rgb(col) if isinstance(col, str) else col; mk = rgb(P['mark'])
    shape = lambda: path(c, ('M', x - w * .74, y1 + w * .10), ('C', x - w * .52, y1 - w * .4, *L_[1], *L_[2]), ('L', *Q[0]), ('C', *Q[1], x + w * .52, y1 - w * .4, x + w * .74, y1 + w * .10), 'Z')
    shape(); g = cairo.LinearGradient(x - w / 2, 0, x + w / 2, 0); [g.add_color_stop_rgb(p, *q) for p, q in ((0, mix(col, rgb(P['sh']), .55)), (.30, col), (.62, col), (1, rgb(P['sh'])))]; c.set_source(g); c.fill_preserve()
    if lw: c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    if marks > 0:
        c.save(); shape(); c.clip(); n = int(5 + y1 / (w * 2.2))
        for i in range(n):
            y = R.uniform(0, y1 - w * .3); m = R.choice((-1, 1)); q = R.uniform(.18, .55) * w; cx = x + b * (1 - y / y1) * .8; e = cx + m * w * .52; path(c, ('M', e, y - w * .035), ('C', e - m * q * .5, y - w * .07, e - m * q * .8, y - w * .03, e - m * q, y), ('C', e - m * q * .7, y + w * .04, e - m * q * .4, y + w * .05, e, y + w * .05), 'Z'); fillc(c, mk, .80 * marks)
        c.restore()
    if eye:
        for i in range(eye[0]): y = eye[2][i]; cx = x + b * (1 - y / y1) * .8 + (R.uniform(-.10, .10)) * w; o, lk, wh = eye[1](i, cx, y); knot50(c, cx, y, w * .25, mk, o, lk, wh, R.uniform(-.12, .12))
def aspen50(c, t=0.0, tod='night', at=(540, 800), awake=0.0, dx=0.0, near=True, glow_=0.0, gy=1130, blink_=True, wide=1.0):
    """A grove of aspens. at: the point they all look at; awake: 0 their eyes are only knots, 1 they are eyes. dx: the camera walks sideways."""
    P = ASP[tod]
    def back(g):
        lgrad(g, 0, 0, 0, gy, ((0, P['bg'][0], 1), (.6, P['bg'][1], 1), (1, P['bg'][2], 1))); g.paint(); R = random.Random(3)
        for i in range(60 if tod in ('day', 'sun') else 26): x, y, r = R.uniform(0, 1600), R.uniform(-40, 620), R.uniform(50, 130); g.new_path(); g.arc(x, y, r, 0, 7); fillc(g, mix(rgb(P['leaf']), rgb(P['bg'][1]), R.uniform(.35, .75)), .55 if tod in ('day', 'sun') else .30)
        g.rectangle(0, gy - 30, 1600, 1920 - gy + 40); lgrad(g, 0, gy - 30, 0, 1800, ((0, P['gr'][0], 1), (1, P['gr'][1], 1))); g.fill()
        for i in range(210): v = R.random() ** 1.5; x, y = R.uniform(0, 1600), gy - 20 + (1900 - gy) * v; oval(g, x, y, 5 + 17 * v, 3 + 7 * v, R.uniform(-.6, .6)); fillc(g, mix(rgb(P['leaf']), rgb(P['gr'][1]), R.uniform(0, .6)), .9)
        for x, w, b, sd in FAR50: trunk50(g, x + 260, w, b * .4, sd, P, P['far'], gy - 18 + sd % 14, 0)
    c.set_source_surface(tex49(f'asp{tod}{gy}', 1600, 1920, back), -260 - dx * .25, 0); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint()
    if glow_ > .01: spot49(c, at[0], at[1], 620, 620, C50, .50 * glow_)
    W_ = mix(rgb('EAF2FF'), C50, .35) if tod in ('night', 'deep') else rgb('FFFFFF')
    def eye_(sd, k):
        def f(i, x, y):
            R = random.Random(sd * 7 + i); th = R.uniform(.05, .8); o = clamp((awake - th) / .18); bl = 1.0 if not blink_ or math.sin(t * R.uniform(.7, 1.3) + R.uniform(0, 6)) < .985 else .12; d = math.hypot(at[0] - x, at[1] - y) + 1; return lerp(.62, 1.0, o) * (bl if o > .5 else 1), ((at[0] - x) / d, (at[1] - y) / d), W_ if o > .4 else None
        return f
    for x, w, b, sd in MID50:
        X = x - dx * .55; q = mix(rgb(P['tr'][0]), rgb(P['tr'][1]), .55); h = math.exp(-((X - at[0]) / 330) ** 2) * glow_; trunk50(c, X, w, b, sd, P, mix(q, C50, .45 * h), gy + 30 + sd % 40, .8, (2, eye_(sd, 1), (560 + sd % 240, 900 + sd % 110)))
    if near:
        for x, w, b, sd in NEAR50:
            X = x - dx * 1.15 + (x - 540) * (wide - 1); h = math.exp(-((X - at[0]) / 420) ** 2) * glow_; trunk50(c, X, w, b, sd, P, mix(rgb(P['tr'][2]), C50, .40 * h), gy + 190 + sd * 9, 1, (3, eye_(sd + 40, 1), (460 + sd * 9, 790 - sd * 7, 1080 + sd * 3)), 9)
# ---------------- the phone ----------------
def hours50(m): h, ap = fmt(m); return h
def bg50(c, dark=1.0): lgrad(c, 0, -530, 0, 530, ((0, mix(rgb('E8EEFF'), rgb('141A46'), dark), 1), (1, mix(rgb('BFD0F6'), rgb('2B2262'), dark), 1))); c.paint()
def bubbles50(c, words, y, k=1.0, col='F4F7FF', ink=INK, size=104, x=-246, side=-1, small=None):
    """A message. words: its rows. y: its upper edge. Returns the lower edge."""
    h = len(words) * size * 1.02 + size * .62; w = max(tw(q, size) for q in words) + size * .70
    if k > .02:
        X = x if side < 0 else -x - w; ax = X + (30 if side < 0 else w - 30); c.save(); c.translate(ax, y + h); c.scale(k, k); c.translate(-ax, -y - h); path(c, ('M', ax + side * 34, y + h + 24), ('C', ax + side * 6, y + h + 10, ax, y + h - 20, ax + side * 6, y + h - 60), ('L', ax - side * 50, y + h - 34), ('C', ax - side * 30, y + h + 6, ax - side * 10, y + h + 18, ax + side * 34, y + h + 24), 'Z'); c.set_source_rgb(*q48(col)); c.fill(); rr(c, X, y, w, h, 46); c.fill()
        [text(c, q, X + size * .35, y + size * (1.05 + 1.02 * i), size, ink, align='l') for i, q in enumerate(words)]; c.restore()
        if small: text(c, small, X + 12 if side < 0 else X + w - 12, y + h + 62, 34, rgb('A9B6EA'), align='l' if side < 0 else 'r')
    return y + h
def miss50(c, y, when='8:04 PM', k=1.0):
    """One missed call."""
    if k <= .02: return
    rr(c, -250, y, 500, 128, 40); c.set_source_rgba(1, 1, 1, .15 * k); c.fill(); c.new_path(); c.arc(-186, y + 64, 40, 0, 7); fillc(c, 'F0384C'); horn50(c, -186, y + 64, 26, 2.36); text(c, 'MISSED CALL', -126, y + 56, 46, PAPER, align='l'); text(c, f'UNKNOWN NUMBER', -126, y + 100, 34, rgb('B9C4F4'), align='l')
def horn50(c, x, y, r, rot=0.0, col=PAPER):
    """The receiver on a button."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(r, r); path(c, ('M', -1.0, -.30), ('C', -.6, -.72, .6, -.72, 1.0, -.30), ('L', .98, .18), ('C', .9, .34, .62, .32, .54, .20), ('L', .48, -.12), ('C', .2, -.22, -.2, -.22, -.48, -.12), ('L', -.54, .20), ('C', -.62, .32, -.9, .34, -.98, .18), 'Z'); c.set_source_rgb(*col); c.fill(); c.restore()
def text50(c, minute, words, k=1.0, miss=0.0, size=104, small=None, y=None):
    """The locked screen with a text from a number that he does not know."""
    bg50(c); text(c, hours50(minute), 0, -372, 130, PAPER); text(c, 'MONDAY, OCTOBER 18' if minute % 1440 > 600 else 'TUESDAY, OCTOBER 19', 0, -316, 36, rgb('B9C4F4')); y0 = -276
    if miss > .02: miss50(c, y0, k=miss)
    y = y if y is not None else (-116 if miss > .02 else -210); text(c, 'UNKNOWN NUMBER', -240, y - 14 + 34, 42, rgb('FFD98A'), align='l') if k > .02 else None; bubbles50(c, words, y + 46, k, size=size, small=small)
NO50, YES50 = (-138, 262), (138, 262)      # where the two buttons are
def call50(c, t, ring=1.0, press=None, u=0.0, ok=0.0):
    """Somebody calls. press: 'no' or 'yes', which button goes down. ring: 1 it rings, 0 it has stopped."""
    lgrad(c, 0, -530, 0, 530, ((0, '241C62', 1), (1, '0E1238', 1))); c.paint(); b = (t * 1.5) % 1
    for i in range(3): v = (b + i / 3) % 1; c.new_path(); c.arc(0, -262, 96 + 190 * v, 0, 7); c.set_source_rgba(*C50, .34 * (1 - v) * ring); c.fill()
    c.new_path(); c.arc(0, -262, 100, 0, 7); fill_stroke(c, rgb('5B63B8'), 10, PAPER); text(c, '?', 0, -210, 148, PAPER); text(c, 'UNKNOWN', 0, -26, 94, PAPER); text(c, 'NUMBER', 0, 62, 94, PAPER); text(c, 'IS CALLING' if ring > .5 else 'MISSED CALL', 0, 116, 42, rgb('B9C4F4') if ring > .5 else rgb('FF8A94'))
    for (x, y), col, nm in ((NO50, 'F0384C', 'no'), (YES50, '2FC46A', 'yes')): z = 1.0 + (.06 * math.sin(t * 12) if nm == 'yes' and ring > .5 else 0) - (.16 if press == nm else 0); c.new_path(); c.arc(x, y, 88 * z, 0, 7); fill_stroke(c, rgb(col), 9, PAPER); horn50(c, x, y, 50 * z, 2.36 if nm == 'no' else 0)
def thread50(c, rows, y=-300, size=62, head_='UNKNOWN NUMBER', dark=1.0, gap=46):
    """The whole conversation. rows: (words, how far it is there, time)."""
    bg50(c, dark); text(c, head_, 0, -440, 48, rgb('FFD98A') if dark > .5 else rgb('8A4A1A')); c.rectangle(-276, -414, 552, 5); fillc(c, (1, 1, 1) if dark > .5 else INK, .25)
    for words, k, when in rows: text(c, when, -238, y - 10, 28, rgb('A9B6EA') if dark > .5 else rgb('5A6AA8'), align='l') if k > .02 else None; y = bubbles50(c, words, y, k, size=size, col='F4F7FF' if dark > .5 else 'FFFFFF') + gap
def ph50(c, x, y, s, rot, scr, on=1.0, glow_=1.0, buzz=0.0, t=0.0):
    """The phone itself, x, y: its middle. buzz: it shakes in his hands."""
    x += buzz * 7 * math.sin(t * 96); rot += buzz * .010 * math.sin(t * 83)
    if glow_ > .01: spot49(c, x, y, 860 * s, 1000 * s, C50, .42 * glow_ * on)
    phone(c, x, y, s, rot, scr, on)
def grip50(c, x, y, s, t=0.0, side=(1, 1), thumb=(None, None), sleeve_=TEAL, mit=EMBER, lit=.85, low=372):
    """Two mittens that hold a phone at its lower third. thumb: where each thumb points, in the phone's own numbers (the red button is -140, 372, the green one 140, 372); None: it rests on the edge."""
    ink = mink(lit); M_, J = mt(mit, lit), mt(sleeve_, lit)
    for m, on, th in ((-1, side[0], thumb[0]), (1, side[1], thumb[1])):
        if not on: continue
        hx, hy = x + m * 336 * s, y + low * s; line(c, [(hx + m * 40 * s, hy + 110 * s), (hx + m * 170 * s, hy + 1000 * s)], 250 * s, ink); line(c, [(hx + m * 40 * s, hy + 110 * s), (hx + m * 170 * s, hy + 1000 * s)], 206 * s, J); c.save(); c.translate(hx + m * 52 * s, hy + 196 * s); c.rotate(-m * .14); rr(c, -130 * s, -36 * s, 260 * s, 84 * s, 34 * s); fill_stroke(c, mt(PAPER, lit), 17 * s, ink); c.restore()
        c.save(); c.translate(hx + m * 12 * s, hy + 6 * s); c.rotate(m * .08); c.save(); c.scale(.76, 1.08); c.new_path(); c.arc(0, 0, 146 * s, 0, 7); c.restore(); fill_stroke(c, M_, 19 * s, ink); c.restore()
        a = (hx - m * 22 * s, hy + 6 * s); b = (x + th[0] * s, y + th[1] * s) if th else (hx - m * 62 * s, hy - 116 * s); q = (lerp(a[0], b[0], .55), lerp(a[1], b[1], .55) - (34 * s if th else 0)); line(c, [a, q, b], 106 * s, ink); line(c, [a, q, b], 70 * s, M_); line(c, [a, (hx + m * 30 * s, hy + 30 * s)], 74 * s, M_)
# ---------------- the team ----------------
SAR = {      # who: skin, hair, helmet
 'ruth': ('C98A5E', '3A2430', 'F4F6FA'), 'gus': ('F2C29E', 'C8622E', 'FFC63A'), 'ana': ('8C5A3C', '1E1A2A', '3FC0B4'), 'hal': ('F0C9AE', 'DDE2EC', 'F0F2F6'), 'kid': ('E8B48C', '6A4028', '4E8EE0')}
def helmet50(c, r, col, ink, lamp=1.0, q=lambda v: v):
    lw = r * .115; path(c, ('M', -r * 1.12, -r * .30), ('C', -r * 1.16, -r * 1.12, -r * .62, -r * 1.42, 0, -r * 1.42), ('C', r * .62, -r * 1.42, r * 1.16, -r * 1.12, r * 1.12, -r * .30), ('C', r * .60, -r * .56, -r * .60, -r * .56, -r * 1.12, -r * .30), 'Z'); fill_stroke(c, q(col), lw, ink)
    for m in (-1, 0, 1): rr(c, m * r * .40 - r * .07, -r * 1.24, r * .14, r * .34, r * .07); fillc(c, mix(rgb(col) if isinstance(col, str) else col, INK, .42), .85)
    line(c, [(-r * 1.08, -r * .42), (-r * .5, -r * .66), (r * .5, -r * .66), (r * 1.08, -r * .42)], r * .13, mix(INK, (1, 1, 1), .16)); rr(c, -r * .25, -r * .90, r * .50, r * .36, r * .10); fill_stroke(c, rgb('3A4060'), lw * .8, ink); c.new_path(); c.arc(0, -r * .72, r * .13, 0, 7); fill_stroke(c, mix(rgb('7C84A8'), rgb('FFF7D0'), lamp), lw * .5, ink)
def sar50(c, x, y, r, who='ruth', t=0.0, lit=1.0, look=(0, 0), mood='calm', talk=0.0, blink=0.0, lamp=0.0, hands=(None, None), body=True, tilt=0.0, mud=0.0, phone_=0.0, helmet=True, jacket=ORG, bends=(1, -1), tear=0.0):
    """Somebody of the search team, waist up. mood: calm, worried, tired, blank, laugh, call. hands: offsets from the middle of the head in units of r."""
    sk, hr, hc = SAR[who]; ink = mink(lit); q = lambda v: mt(v, lit) if lit < .99 else q48(v); lw = r * .115; S_, H_ = q(sk), q(hr); J = q(jacket)
    if body:
        path(c, ('M', x - r * 1.42, y + r * 9), ('C', x - r * 1.44, y + r * 1.9, x - r * 1.14, y + r * 1.24, x - r * .44, y + r * 1.10), ('L', x + r * .44, y + r * 1.10), ('C', x + r * 1.14, y + r * 1.24, x + r * 1.44, y + r * 1.9, x + r * 1.42, y + r * 9), 'Z'); fill_stroke(c, J, lw, ink)
        for m in (-1, 1): line(c, [(x + m * r * .60, y + r * 1.26), (x + m * r * .66, y + r * 9)], r * .34, ink); line(c, [(x + m * r * .60, y + r * 1.26), (x + m * r * .66, y + r * 9)], r * .20, q('E9F24A'))
        c.rectangle(x - r * 1.34, y + r * 3.0, r * 2.68, r * .30); fillc(c, q('F4F7FF')); line(c, [(x, y + r * 1.6), (x, y + r * 9)], r * .07, mix(J, ink, .6)); px, py = x - r * .94, y + r * 2.27; c.new_path(); c.arc(px, py, r * .27, 0, 7); fill_stroke(c, q('2E4A9E'), lw * .6, ink); poly(c, [(px - r * .20, py + r * .11), (px - r * .03, py - r * .17), (px + r * .06, py - r * .04), (px + r * .10, py - r * .09), (px + r * .20, py + r * .11)]); fillc(c, q('F4F7FF'))      # their patch: a mountain
    c.save(); c.translate(x, y); c.rotate(tilt)
    if who == 'ruth': path(c, ('M', r * .70, -r * .3), ('C', r * 1.5, -r * .2, r * 1.55, r * .9, r * 1.24, r * 1.5), ('C', r * 1.0, r * 1.2, r * .95, r * .6, r * .60, r * .5), 'Z'); fill_stroke(c, H_, lw, ink)
    if who in ('ruth', 'ana', 'kid'): path(c, ('M', -r * 1.0, -r * .30), ('C', -r * 1.16, r * .1, -r * 1.06, r * .42, -r * .88, r * .55), ('L', r * .88, r * .55), ('C', r * 1.06, r * .42, r * 1.16, r * .1, r * 1.0, -r * .30), 'Z'); fill_stroke(c, H_, lw, ink)
    for m in (-1, 1): c.new_path(); c.arc(m * r * .97, r * .10, r * .17, 0, 7); fill_stroke(c, S_, lw * .8, ink)
    rr(c, -r * .30, r * .70, r * .60, r * .62, r * .2); fill_stroke(c, mix(S_, ink, .14), lw * .8, ink); c.new_path(); c.arc(0, 0, r, 0, 7); fill_stroke(c, S_, lw, ink); lx, ly = look[0] * r * .15, look[1] * r * .12
    [(oval(c, m * r * .56 + lx * .6, r * .36 + ly * .5, r * .18, r * .11), fillc(c, 'F0566A', .38)) for m in (-1, 1)]
    if who == 'gus': path(c, ('M', -r * .97, r * .08), ('C', -r * 1.06, r * .95, -r * .55, r * 1.46, 0, r * 1.46), ('C', r * .55, r * 1.46, r * 1.06, r * .95, r * .97, r * .08), ('C', r * .66, r * .46, r * .4, r * .30, 0, r * .34), ('C', -r * .4, r * .30, -r * .66, r * .46, -r * .97, r * .08), 'Z'); fill_stroke(c, H_, lw, ink)
    my = r * .54 + ly; w = r * .26; c.set_line_cap(cairo.LINE_CAP_ROUND)
    if talk > .08: oval(c, lx, my, r * .17, r * (.05 + .15 * talk)); fill_stroke(c, rgb('5A1C2C'), lw * .5, ink)
    elif mood == 'laugh': path(c, ('M', lx - w, my - r * .08), ('C', lx - w * .8, my + r * .34, lx + w * .8, my + r * .34, lx + w, my - r * .08), 'Z'); fill_stroke(c, rgb('5A1C2C'), lw * .6, ink); path(c, ('M', lx - w * .8, my - r * .05), ('L', lx + w * .8, my - r * .05), ('L', lx + w * .6, my + r * .03), ('L', lx - w * .6, my + r * .03), 'Z'); fillc(c, (1, 1, 1))
    elif mood in ('worried', 'call'): c.new_path(); c.arc(lx, my + r * .20, r * .20, math.pi * 1.2, math.pi * 1.8); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke()
    elif mood in ('blank', 'tired'): line(c, [(lx - r * .17, my), (lx + r * .17, my)], lw * .8, ink)
    else: c.new_path(); c.arc(lx, my - r * .14, r * .20, math.pi * .2, math.pi * .8); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke()
    if who == 'hal': path(c, ('M', lx - r * .50, r * .50 + ly), ('C', lx - r * .36, r * .20, lx - r * .1, r * .28, lx, r * .36 + ly), ('C', lx + r * .1, r * .28, lx + r * .36, r * .20, lx + r * .50, r * .50 + ly), ('C', lx + r * .3, r * .56 + ly, lx + r * .1, r * .52 + ly, lx, r * .48 + ly), ('C', lx - r * .1, r * .52 + ly, lx - r * .3, r * .56 + ly, lx - r * .50, r * .50 + ly), 'Z'); fill_stroke(c, H_, lw * .7, ink)
    oval(c, lx * 1.3, r * .26 + ly, r * .11, r * .09); fill_stroke(c, mix(S_, rgb('E8705A'), .35), lw * .55, ink)
    for m in (-1, 1):
        px, py = m * r * .37 + lx, r * .02 + ly
        if blink > .5 or mood == 'laugh': c.new_path(); c.arc(px, py + r * .05, r * .13, math.pi * 1.1, math.pi * 1.9); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke()
        else:
            if mood == 'blank': oval(c, px, py, r * .19, r * .22); fill_stroke(c, rgb('FFFFFF'), lw * .55, ink); oval(c, px + lx * .3, py, r * .075, r * .09); fillc(c, ink)
            else: oval(c, px, py, r * .105, r * .15); fillc(c, ink); c.new_path(); c.arc(px + r * .035, py - r * .055, r * .038, 0, 7); fillc(c, (1, 1, 1))
            if mood in ('tired', 'worried', 'call'): c.new_path(); c.arc(px, py + r * .10, r * .16, math.pi * .22, math.pi * .78); c.set_source_rgba(*mix(S_, rgb('6A3A6A'), .6), .9); c.set_line_width(lw * .5); c.stroke()
            if mood == 'tired': c.save(); c.rectangle(px - r * .16, py - r * .20, r * .32, r * .17); fillc(c, S_); c.restore(); line(c, [(px - r * .15, py - r * .03), (px + r * .15, py - r * .03)], lw * .6, ink)
        d = {'worried': -.10, 'call': -.10, 'tired': -.05, 'laugh': .02}.get(mood, .02); line(c, [(px - m * r * .16, py - r * (.27 - d * 1.0)), (px + m * r * .16, py - r * (.27 + d * .6))] if mood not in ('worried', 'call', 'tired') else [(px - m * r * .16, py - r * .36), (px + m * r * .17, py - r * .24)], lw * .85, H_ if who != 'hal' else q('AEB6C8'))
    if tear > .02: oval(c, -r * .46 + lx, r * (.22 + .4 * tear), r * .06, r * .09); fillc(c, 'BFEFFF')
    if who == 'ana':
        for m in (-1, 1): c.new_path(); c.arc(m * r * .37 + lx, r * .02 + ly, r * .27, 0, 7); c.set_source_rgba(.75, .92, 1, .20); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(lw * .7); c.stroke()
        line(c, [(-r * .10 + lx, r * .0 + ly), (r * .10 + lx, r * .0 + ly)], lw * .7, ink)
    if who == 'kid': path(c, ('M', -r * .80, r * .72), ('C', -r * .5, r * 1.02, r * .5, r * 1.02, r * .80, r * .72), ('L', r * .74, r * 1.26), ('C', r * .4, r * 1.44, -r * .4, r * 1.44, -r * .74, r * 1.26), 'Z'); fill_stroke(c, q('8A5AC8'), lw * .8, ink)
    if mud > .02: R = random.Random(hash(who) % 97 if False else len(who) * 7); [(oval(c, r * R.uniform(-.8, .8), r * R.uniform(-.1, .85), r * R.uniform(.05, .10), r * R.uniform(.03, .06), R.uniform(-1, 1)), fillc(c, '6A4630', .85 * mud)) for _ in range(6)]
    if helmet: helmet50(c, r, hc, ink, lamp, q)
    c.restore()
    if lamp > .02 and helmet: X, Y = x + math.sin(tilt) * r * .72, y - math.cos(tilt) * r * .72; spot49(c, X, Y - r * .10, r * 1.05, r * 1.05, rgb('FFF1C0'), .80 * lamp)
    for i, m in ((0, -1), (1, 1)):
        if hands[i]: sleeve(c, (x + m * r * 1.04, y + r * 1.9), (x + hands[i][0] * r, y + hands[i][1] * r), r, bends[i], J, q('3A4060'))
def sarw50(c, x, y, s, who='ruth', t=0.0, walk=1.0, lit=.8, facing=-1, lamp=1.0, pole=True, beam=0.0, hands=None, lean=.20, look=(.4, 0), mood='calm', up=0.0):
    """The same from head to foot, on the way up. x, y: ground; s: how tall."""
    sk, hr, hc = SAR[who]; ink = mink(lit); q = lambda v: mt(v, lit) if lit < .99 else q48(v); w = s * .052; p = t * 5.2 * walk; hip = (x - facing * lean * s * .05, y - s * .42); sh = (hip[0] + facing * math.sin(lean) * s * .27, hip[1] - math.cos(lean) * s * .27); r = s * .115; hd = (sh[0] + facing * math.sin(lean) * r * 1.2, sh[1] - r * 1.25); F = [(x + facing * s * .13 * math.cos(p) * (walk > 0) + (0 if walk else -s * .07), y - s * .06 * max(0, math.sin(p)) * (walk > 0) - up * s * .5 * (.13 * math.cos(p) + .1)), (x - facing * s * .13 * math.cos(p) * (walk > 0) + (0 if walk else s * .07), y - s * .06 * max(0, -math.sin(p)) * (walk > 0) + up * s * .5 * (.13 * math.cos(p) + .1) * .6)]
    H_ = hands or ((facing * .10 + facing * .05 * math.cos(p), .20), (facing * .20 - facing * .05 * math.cos(p), .12))
    def arm(h): h = (sh[0] + h[0] * s, sh[1] + h[1] * s); a = (sh[0], sh[1] + s * .04); e = joint(*a, *h, s * .14, s * .14, facing); line(c, [a, e, h], w * 1.8, ink); line(c, [a, e, h], w * 1.02, q(ORG)); c.new_path(); c.arc(*h, w * .74, 0, 7); fill_stroke(c, q('3A4060'), w * .4, ink); return h
    arm(H_[0]); rr(c, sh[0] - facing * s * .17 - s * .07, sh[1] - s * .02, s * .14, s * .25, s * .04); fill_stroke(c, q('B83A30'), w * .5, ink)
    for f in F: k = joint(*hip, *f, s * .215, s * .215, -facing); line(c, [hip, k, f], w * 1.95, ink); line(c, [hip, k, f], w * 1.15, q('3E4470')); rr(c, f[0] - s * .045 + facing * s * .015, f[1] - s * .042, s * .10, s * .055, s * .022); fill_stroke(c, q('4A3226'), w * .4, ink)
    A, B = (hip[0], hip[1] - s * .01), (sh[0], sh[1] + s * .05); line(c, [A, B], s * .195, ink); line(c, [A, B], s * .152, q(ORG)); M_ = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2); line(c, [(M_[0] - s * .062, M_[1] + s * .02), (M_[0] + s * .062, M_[1] + s * .02)], s * .034, q('F4F7FF')); h = arm(H_[1])
    if pole: line(c, [(h[0] + facing * s * .01, h[1] - s * .06), (h[0] + facing * s * .10, y + s * .01)], w * .55, ink)
    sar50(c, *hd, r, who, t, lit, (facing * look[0], look[1]), mood, lamp=lamp, body=False, tilt=facing * lean * .5)
    if beam > .01: L_ = (hd[0] + facing * r * .2, hd[1] - r * .72); g = cairo.LinearGradient(L_[0], 0, L_[0] + facing * s * 2.2, 0); g.add_color_stop_rgba(0, 1, .95, .75, .50 * beam); g.add_color_stop_rgba(1, 1, .95, .75, 0); poly(c, [L_, (L_[0] + facing * s * 2.2, L_[1] - s * .10), (L_[0] + facing * s * 2.2, L_[1] + s * .95)]); c.set_source(g); c.fill()
    return hd
def sil50(c, x, y, s, lamp=1.0, face=0, a=1.0, arm=0.0, beam=0.0, t=0.0):
    """One of them as one sees them if one is afraid: only a dark shape with a light where the head is."""
    K = (.015, .025, .085); w = s * .012 * math.sin(t * 1.3 + x)
    if beam > .01: L_ = (x + face * s * .06 + w, y - s * .885); X1 = L_[0] + face * s * 1.5; g = cairo.LinearGradient(L_[0], 0, X1, 0); g.add_color_stop_rgba(0, .93, .97, 1, .62 * beam); g.add_color_stop_rgba(1, .93, .97, 1, 0); poly(c, [L_, (X1, L_[1] + s * .02), (X1, L_[1] + s * .72)]); c.set_source(g); c.fill()
    path(c, ('M', x - s * .155, y), ('C', x - s * .16, y - s * .30, x - s * .215 + w, y - s * .60, x - s * .165 + w, y - s * .70), ('C', x - s * .13 + w, y - s * .755, x - s * .07 + w, y - s * .765, x - s * .045 + w, y - s * .775), ('L', x + s * .045 + w, y - s * .775), ('C', x + s * .07 + w, y - s * .765, x + s * .13 + w, y - s * .755, x + s * .165 + w, y - s * .70), ('C', x + s * .215 + w, y - s * .60, x + s * .16, y - s * .30, x + s * .155, y), ('L', x + s * .035, y), ('L', x + s * .008, y - s * .36), ('L', x - s * .008, y - s * .36), ('L', x - s * .035, y), 'Z'); fillc(c, K, a); c.new_path(); c.arc(x + w, y - s * .85, s * .092, 0, 7); fillc(c, K, a); path(c, ('M', x - s * .125 + w, y - s * .865), ('C', x - s * .12 + w, y - s * .995, x + s * .12 + w, y - s * .995, x + s * .125 + w, y - s * .865), 'Z'); fillc(c, K, a)
    if arm: line(c, [(x + face * s * .13, y - s * .66), (x + face * s * .27, y - s * .54), (x + face * s * .44, y - s * .60)], s * .075, K, a)
    if lamp > .01: X, Y = x + face * s * .045 + w, y - s * .905; spot49(c, X, Y, s * .34, s * .34, rgb('EAF4FF'), .95 * lamp); c.new_path(); c.arc(X, Y, s * .030, 0, 7); fillc(c, (1, 1, 1), lamp)
# ---------------- the lot at the trailhead ----------------
def sign50(c, x, y, s, lit=1.0, rows=('MT. ELBERT', '14,433 FT'), small='HIGHEST IN COLORADO'):
    """The board at the trailhead. x, y: the ground."""
    ink = mink(lit); q = lambda v: mt(v, lit) if lit < .99 else q48(v)
    for m in (-1, 1): line(c, [(x + m * s * .38, y), (x + m * s * .38, y - s * .95)], s * .10, ink); line(c, [(x + m * s * .38, y), (x + m * s * .38, y - s * .95)], s * .055, q('8A5A3A'))
    rr(c, x - s * .56, y - s * 1.12, s * 1.12, s * .62, s * .05); fill_stroke(c, q('6E4428'), s * .035, ink); rr(c, x - s * .52, y - s * 1.08, s * 1.04, s * .54, s * .035); c.set_source_rgb(*q('E9C98A')); c.set_line_width(s * .012); c.stroke(); text(c, rows[0], x, y - s * .87, s * .19, q('FFF0C8')); text(c, rows[1], x, y - s * .70, s * .155, q('FFD27A')); text(c, small, x, y - s * .585, s * .078, q('FFF0C8'))
def frost50(c, x, y, s, a=1.0):
    """Frost on his car (over car46, same x, y, s)."""
    c.save(); c.translate(x - s / 2, y); c.scale(s, s); [(poly(c, W_), fillc(c, 'EAF6FF', .72 * a)) for W_ in (((.155, -.335), (.185, -.44), (.345, -.45), (.345, -.335)), ((.395, -.335), (.395, -.45), (.52, -.445), (.625, -.335)))]; path(c, ('M', .13, -.455), ('C', .2, -.52, .5, -.52, .57, -.45), ('C', .45, -.475, .25, -.475, .13, -.455), 'Z'); fillc(c, 'F6FBFF', .95 * a); path(c, ('M', .68, -.325), ('C', .8, -.345, .92, -.32, .965, -.265), ('C', .9, -.30, .78, -.315, .68, -.325), 'Z'); fillc(c, 'F6FBFF', .95 * a); c.restore()
def lot50(c, t, tod='night', beam=0.0, car=True, frost_=1.0, scale_=1.0, note=False, cx=560):
    """Where his car stands all night: a gravel lot between the trees, with the board."""
    P = TOD50[tod]; L_ = P['lit']; mount50(c, tod, 120, 1, t); c.rectangle(-20, 1080, 1120, 900); lgrad(c, 0, 1080, 0, 1560, ((0, {'night': '46589E', 'nine': 'E8C98E', 'sun': 'D8A490', 'dusk': '5A4A8A'}[tod], 1), (1, {'night': '141C4E', 'nine': 'A87A4A', 'sun': '6A4A6E', 'dusk': '241E50'}[tod], 1))); c.fill(); R = random.Random(5)
    for i in range(70): v = R.random() ** 1.4; x, y = R.uniform(-20, 1100), 1096 + 700 * v; oval(c, x, y, 5 + 14 * v, 3 + 6 * v); fillc(c, (0, 0, .05), .16)
    for i in range(16): x = -40 + 76 * i + R.uniform(-20, 20); pine(c, x, 1100, R.uniform(210, 330), mix(rgb(P['wood'][2]), rgb(P['wood'][1]), R.random() * .5), 60 + i)
    if beam > .01: spot49(c, cx, 1150, 560, 150, rgb('FFF3C8'), .85 * beam)
    if car: oval(c, cx, 1196, 330, 26); fillc(c, (0, 0, .05), .35); car46(c, cx, 1190, 560 * scale_, t, lit=min(1, L_ + .35 * beam), inside=0); (frost50(c, cx, 1190, 560 * scale_, frost_ * (.75 + .25 * beam)) if frost_ > .02 else None)
    if note: c.save(); c.translate(cx + 96 * scale_, 1190 - 214 * scale_); c.rotate(-.32); rr(c, -34, -26, 68, 52, 5); fill_stroke(c, rgb('FFF6D8'), 6); c.restore()
# ---------------- the map of the night ----------------
def map50(c, t, k, xs=(), night=1.0, car=True):
    """Contour lines, and his way over them. k: 0 to 1 how far he is; xs: (u, seconds since) red crosses at places of the way."""
    A, B = (rgb('1C2C70'), rgb('4A62B4')) if night > .5 else (rgb('F3E6C4'), rgb('C9A872')); c.set_source_rgb(*A); c.paint(); lgrad(c, 0, 0, 0, H, ((0, (1, 1, 1), .05), (1, (0, 0, 0), .22))); c.paint()
    for i in range(15):
        r = 46 + 62 * i; Q = []
        for j in range(73): a = j * math.pi / 36; q = r * (1 + .13 * math.sin(a * 2 + .4 + i * .05) + .07 * math.sin(a * 3 + 1.3 + i * .11) + .035 * math.sin(a * 5 + i * .3)); Q.append((520 + q * .96 * math.cos(a), 560 + q * 1.02 * math.sin(a)))
        poly(c, Q); c.set_source_rgba(*B, .95 if i % 4 == 0 else .55); c.set_line_width(6.5 if i % 4 == 0 else 3.2); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    text(c, '14,433', 520, 540, 40, mix(B, (1, 1, 1), .5)); poly(c, [(520, 552), (538, 584), (502, 584)]); fillc(c, mix(B, (1, 1, 1), .5))
WAY50 = [(520, 640), (470, 716), (556, 790), (470, 850), (350, 820), (240, 760), (170, 690), (240, 760), (350, 830), (420, 930), (560, 960), (700, 910), (820, 820), (900, 740), (820, 830), (720, 950), (600, 1040), (470, 1030), (330, 1080), (200, 1040), (300, 1120), (470, 1130)]
# ---------------- nine people who do not pick up either ----------------
def grid50(c, t, u):
    """A whole wall of people, each with a phone, and one number that nobody knows."""
    from assets_poles import face26; col = ('E8577A', '3FB6A8', '6A7AE0', 'F0A23A', '8A5AC8', '4E9ADE', '58B46A', 'E07A4A', 'B84A8A')
    for i in range(18):
        X, Y = 360 * (i % 3), 330 * (i // 3) - 26; q = .02 + .012 * ((i * 7) % 18); k = out_back(ramp(u, q, q + .16), 1.3); c.save(); c.rectangle(X, Y, 360, 330); c.clip(); c.set_source_rgb(*mix(rgb(col[(i * 4 + i // 3) % 9]), INK, .12)); c.paint(); x, y = X + 180, Y + 150 + 220 * (1 - k)
        path(c, ('M', x - 104, y + 330), ('C', x - 108, y + 110, x - 60, y + 84, x, y + 80), ('C', x + 60, y + 84, x + 108, y + 110, x + 104, y + 330), 'Z'); fill_stroke(c, mix(rgb(col[(i * 4 + i // 3 + 4) % 9]), INK, .1), 10); face26(c, x, y, 74, 60 + i * 7, i in (2, 6, 13), 'bored' if i % 2 else 'calm', (.6 * (-1) ** i, 1.0), 1.0); m = 1 if i % 2 else -1; no = ramp(u, .30 + .018 * ((i * 5) % 18), .36 + .018 * ((i * 5) % 18)); c.save(); c.translate(x + m * 62, y + 128); c.rotate(m * .16); rr(c, -42, -66, 84, 134, 16); fill_stroke(c, mix(rgb('3FD07A'), rgb('F0384C'), no), 9); horn50(c, 0, 0, 25, 2.36 * no); c.restore(); c.restore(); c.rectangle(X, Y, 360, 330); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke()
# ---------------- the lodge ----------------
def room50(c, t, open_=0.0, shade=0.0, phone_=0.0):
    """A small room in a lodge, half past nine in the morning. open_: the door; shade: three shadows under it."""
    c.rectangle(-500, -300, 2100, 1500); lgrad(c, 0, 0, 0, 1180, ((0, 'E9B884', 1), (1, 'C98A5A', 1))); c.fill()
    for i in range(-3, 10): line(c, [(-500, 60 + 118 * i), (1600, 60 + 118 * i)], 6, rgb('A86A42'), .75)
    c.rectangle(-500, 1170, 2100, 1100); lgrad(c, 0, 1170, 0, 1800, ((0, 'A0623C', 1), (1, '5E3A3A', 1))); c.fill(); line(c, [(-500, 1170), (1600, 1170)], 12, INK)
    rr(c, 90, 430, 330, 330, 14); fill_stroke(c, rgb('6E4428'), 16); c.save(); c.rectangle(112, 452, 286, 286); c.clip(); c.save(); c.translate(-150, 260); c.scale(.62, .62); mount50(c, 'nine'); c.restore(); c.restore(); c.rectangle(112, 452, 286, 286); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); line(c, [(255, 452), (255, 738)], 11, rgb('6E4428')); line(c, [(112, 595), (398, 595)], 11, rgb('6E4428'))
    X0, X1, Y0 = 640, 980, 470; rr(c, X0 - 34, Y0 - 34, X1 - X0 + 68, 750, 10); fill_stroke(c, rgb('6E4428'), 14); c.rectangle(X0, Y0, X1 - X0, 702); lgrad(c, X0, 0, X1, 0, ((0, 'FFF6D8', 1), (1, 'FFE2A0', 1))); c.fill()
    return X0, X1, Y0
def door50(c, k, X0=640, X1=980, Y0=470, no='3'):
    """The door itself, over room50. k: 0 shut, 1 wide open (it turns on its right side)."""
    w = (X1 - X0) * (1 - k * .82); x = X1 - w; dy = 46 * k; path(c, ('M', x, Y0 - dy * .6), ('L', X1, Y0), ('L', X1, 1172), ('L', x, 1172 + dy), 'Z'); fill_stroke(c, rgb('3F8A7C'), 14)
    if k < .5: rr(c, x + 40, Y0 + 50, w - 80, 230, 12); fill_stroke(c, rgb('347468'), 8); rr(c, x + 40, Y0 + 330, w - 80, 320, 12); fill_stroke(c, rgb('347468'), 8); c.new_path(); c.arc(X0 + 48 + (x - X0), Y0 + 306, 24, 0, 7); fill_stroke(c, SUN, 9)
def quilt50(c, x, y, w, h, t=0.0):
    """A quilt: squares, as somebody's grandmother makes them."""
    rr(c, x, y, w, h, 44); fill_stroke(c, rgb('D8485A'), 14); c.save(); rr(c, x + 6, y + 6, w - 12, h - 12, 40); c.clip(); col = ('F4E3C0', '3FA89A', 'F0B23A', 'E8E0F4', '4A6AC0')
    for i in range(int(w / 92) + 1):
        for j in range(int(h / 92) + 1): a, b = x + 14 + 92 * i, y + 14 + 92 * j; rr(c, a, b, 78, 78, 9); fillc(c, col[(i * 2 + j * 3) % 5]); poly(c, [(a + 39, b + 12), (a + 66, b + 39), (a + 39, b + 66), (a + 12, b + 39)]); fillc(c, col[(i + j * 2 + 1) % 5])
    c.restore()
# ---------------- what is true ----------------
def card50(c, u, t, stamp=99.0, pencil=99.0, rows=9.0, under=0.0):
    """A card out of a file: where, when, and a stamp. In pencil: what we have added. stamp, pencil: seconds since each of them; rows: how many lines are there already; under: the date gets underlined. Returns where the pencil is."""
    c.save(); c.translate(540, 800); c.rotate(-.022); k = out_back(ramp(u, 0, .22), 1.2); c.scale(max(.02, k), max(.02, k)); rr(c, -456 + 14, -360 + 18, 912, 730, 26); fillc(c, (0, 0, .05), .35); rr(c, -456, -360, 912, 730, 26); fill_stroke(c, rgb('FFF6E0'), 13); [line(c, [(-410, -44 + 80 * i), (410, -44 + 80 * i)], 4, rgb('9CB8E0'), .8) for i in range(5)]; line(c, [(-410, -140), (410, -140)], 6, rgb('E8788A'), .9)
    text(c, 'MOUNT ELBERT,', -410, -266, 68, INK, align='l'); text(c, 'COLORADO', -410, -188, 68, INK, align='l'); text(c, 'OCTOBER 18 AND 19, 2021', -410, -66, 56, rgb('3A4A8A'), align='l')
    [(text(c, a, -410, 18 + 80 * i, 50, rgb('D8485A'), align='l'), text(c, b[:int(clamp((rows - i) * 1.6) * len(b) + .5)], -236, 18 + 80 * i, 50, INK, align='l')) for i, (a, b) in enumerate((('9 AM', 'A HIKER STARTS'), ('8 PM', 'NO ANSWER ON THE PHONE'), ('3 AM', 'FIVE PEOPLE STILL LOOK'), ('9:30', 'BACK AT THE LODGE, ALONE'))) if rows > i]
    if under > .01: line(c, [(-412 + (tw('OCTOBER 18 AND 19, 2021', 56) + 8) * q, -48 + 5 * math.sin(q * 9)) for q in [under * j / 14 for j in range(15)]], 11, rgb('E0263A'), .9)
    if 0 < stamp < 90: z = 1 + 1.6 * (1 - ease(stamp / .10)); c.save(); c.translate(262, -236); c.rotate(.13); c.scale(z, z); rr(c, -196, -92, 392, 184, 20); c.set_source_rgba(1, .90, .88, .85); c.fill_preserve(); c.set_source_rgba(.88, .15, .22, .97); c.set_line_width(14); c.stroke(); text(c, 'TRUE', 0, -4, 88, rgb('E0263A')); text(c, 'STORY', 0, 70, 80, rgb('E0263A')); c.restore()
    if 0 < pencil < 90: s_ = 'THE WORDS IN THE TEXTS ARE OURS'; n = int(clamp(pencil / .8) * len(s_)); c.save(); c.translate(-410, 352); c.rotate(-.012); text(c, s_[:n], 0, -10, 50, rgb('6A7488'), align='l'); c.restore()
    c.restore(); n = clamp(pencil / .8) if 0 < pencil < 90 else 0; return 540 - 410 + tw('THE WORDS IN THE TEXTS ARE OURS', 50) * n, 800 + 344 - 8 * n
# ---------------- him, on the other side of the phone ----------------
def him50(c, x, y, r, t, lamp=1.0, hands=(None, None), lit=1.0, bends=(1, -1), front=(True, True), **face):
    """Our hero in the orange jacket of the team, with a lamp on his cap."""
    J = mt(ORG, lit); ink = mink(lit); q = lambda v: mt(v, lit) if lit < .99 else q48(v); lw = r * .115; H_ = [(x + h[0] * r, y + h[1] * r) if h else None for h in hands]; a = ((x - r * .82, y + r * 1.75), (x + r * .82, y + r * 1.75))
    path(c, ('M', x - r * 1.18, y + r * 9), ('C', x - r * 1.22, y + r * 1.9, x - r * 1.02, y + r * 1.16, x, y + r * 1.02), ('C', x + r * 1.02, y + r * 1.16, x + r * 1.22, y + r * 1.9, x + r * 1.18, y + r * 9), 'Z'); fill_stroke(c, J, lw, ink)
    for m in (-1, 1): line(c, [(x + m * r * .50, y + r * 1.2), (x + m * r * .58, y + r * 9)], r * .30, ink); line(c, [(x + m * r * .50, y + r * 1.2), (x + m * r * .58, y + r * 9)], r * .15, q('E9F24A'))
    c.rectangle(x - r * 1.12, y + r * 2.7, r * 2.24, r * .26); fillc(c, q('F4F7FF')); rr(c, x - r * .62, y + r * .86, r * 1.24, r * .42, r * .2); fill_stroke(c, mt(TEAL, lit * .9), lw * .9, ink); head(c, x, y, r, **face); tl = face.get('tilt', 0.0); c.save(); c.translate(x, y); c.rotate(tl); line(c, [(-r * 1.0, -r * .56), (r * 1.0, -r * .56)], r * .13, mix(INK, (1, 1, 1), .14)); rr(c, -r * .27, -r * .98, r * .50, r * .36, r * .10); fill_stroke(c, rgb('3A4060'), lw * .7); c.new_path(); c.arc(-r * .02, -r * .80, r * .13, 0, 7); fill_stroke(c, mix(rgb('7C84A8'), rgb('FFF7D0'), lamp), lw * .5); c.restore()
    if lamp > .02: spot49(c, x + math.sin(tl) * r * .9, y - math.cos(tl) * r * .9, r * 1.0, r * 1.0, rgb('FFF1C0'), .75 * lamp)
    for i in (0, 1):
        if H_[i] and front[i]: sleeve(c, a[i], H_[i], r, bends[i], J)
