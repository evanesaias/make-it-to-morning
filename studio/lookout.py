"""Widescreen set pieces for the fire lookout film: light signals in Morse, a valley with four other towers and a lake at every hour, the tower from outside,
from its stairs and from inside, storm, fog that looks like dogs, fire on a hill, a sea of smoke. Use after `import widescreen`."""
from mountain import *
from mountain import flat_pine

# ---------------- light signals ----------------
CODE = {'O': '---', 'K': '-.-', 'G': '--.', 'Y': '-.--', 'U': '..-', 'F': '..-.', 'I': '..', 'R': '.-.', 'S': '...', 'T': '-', 'E': '.', 'N': '-.', 'A': '.-', 'H': '....', 'M': '--', 'L': '.-..', 'W': '.--'}
TC = {1: rgb('FFB14A'), 2: rgb('7CF2B8'), 3: rgb('FFE27A'), 4: rgb('FF8FD0'), 5: rgb('8FD0FF')}      # every tower has its own colour of light
def morse(word, unit, gap=5, bow=False, jit=0.0, seed=0):
    """[(on, off, '-' or '.', letter number)] in seconds from the start. gap: units between letters (3 is the rule, 5 is easier to see and falls on the beat). bow: two quick extra dots at the end."""
    R = random.Random(seed); out = []; t = 0.0
    for li, ch in enumerate(word):
        for e in CODE[ch]: n = (3 if e == '-' else 1) * (1 + jit * R.uniform(-1, 1)); out.append((t * unit, (t + n) * unit, e, li)); t += n + 1 + jit * R.uniform(-.6, 1)
        t += gap - 1
    if bow:
        t += 3 - gap
        for _ in range(2): out.append((t * unit, (t + 1) * unit, '.', len(word))); t += 2
    return out
def glyph_width(q, s): return sum((3 if e[2] == '-' else 1) * s for e in q) + sum(s * (1.0 if p[3] == n[3] else 2.8) for p, n in zip(q, q[1:]))
def glyphs(c, t, b, x, y, s, lab=False, a=1.0, done=False, col=None, dim=0.0, box=True, late=.12, word=None):
    """The signal b as bars and dots that grow exactly as long as the light is on. x, y: middle; s: width of a dot. lab: the letter appears under its group."""
    q = b['q']; col = col or TC[b['who']]; tt = t - b['t0']
    if tt < -.1 and not done: return
    w = glyph_width(q, s); xx = x - w / 2; word = word or b['word']; lets = {}; k0 = 1 if done else out_back((tt + .1) / .22, 1.3)
    if a < .999: c.push_group()
    if box:
        with Cam(c, max(.02, k0), x, y): h = s * (3.9 if lab else 2.5); rr(c, x - w / 2 - s * 1.0, y - s * 1.25, w + s * 2.0, h, s * 1.05); c.set_source_rgba(*INK, .74); c.fill()
    for i, (p, z, e, li) in enumerate(q):
        n = 3 if e == '-' else 1; ww = n * s; on = done or tt >= p; v = 1 if done else clamp((tt - p) / max(.001, z - p)); live = not done and p <= tt < z + .06
        if on:
            wv = max(s * .92, ww * v); g = 1.0 if live else 0
            if g: glow(c, xx + wv / 2, y, s * 2.6, col, .55)
            rr(c, xx, y - s * .46, wv, s * .92, s * .46); c.set_source_rgb(*mix(col, (1, 1, 1), .45 * g)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(s * .13); c.stroke()
        elif dim > 0: rr(c, xx, y - s * .46, ww, s * .92, s * .46); c.set_source_rgba(1, 1, 1, dim); c.fill()
        r = lets.setdefault(li, [xx, xx + ww, z]); r[1] = xx + ww; r[2] = z; xx += ww + s * (1.0 if i + 1 < len(q) and q[i + 1][3] == li else 2.8)
    if lab:
        for li, (x0, x1, z) in lets.items():
            if li < len(word) and (done or tt > z + late): k = 1 if done else out_back((tt - z - late) / .22, 2); text(c, word[li], (x0 + x1) / 2, y + s * 2.12, s * 1.62 * min(1.2, k), PAPER, stroke=s * .16)
    if a < .999: g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
def fake(who, word, bow=False): return dict(who=who, word=word, t0=0, t1=0, q=morse(word, 1, bow=bow), unit=1, tag=None)      # a signal only for drawing (done=True)

# ---------------- the valley: 2400 x 1350. Your tower looks north; One and Two stand to the left, Four and Five to the right, the lake lies in the middle ----------------
VW, VH = 2400, 1350
VBOX = (0, 0, VW, VH)
PK = {1: (300, 470), 2: (806, 396), 4: (1590, 376), 5: (2084, 452)}
FIRE1 = (238, 530)       # where the lightning hit: just under tower One
VT = {      # hour: sky, far range, mountains behind (lit, shaded), mountains in front (lit, shaded), pines far and near, floor, lake (top, bottom), stars
 'blue':  dict(sky=('040823', '0B1B52', '2C55A4', '6E92CE'), far='37599F', m2=('2B4A90', '203A78'), m1=('1D3570', '15285A'), pf='162C60', pn='0B1840', fl='0E1F4C', lake=('5B83C6', '12265E'), st=1.0),
 'dusk':  dict(sky=('1E2560', '64408F', 'E27A84', 'FFCB86'), far='B4709A', m2=('8E5C96', '6C4684'), m1=('5C3F7E', '452F68'), pf='43306A', pn='231C4A', fl='2E2456', lake=('FFC48A', '7A4A8C'), st=.35),
 'cloud': dict(sky=('46619A', '7B93BE', 'C3CFDF', 'F0E2C9'), far='93A6C4', m2=('6F8BA8', '587490'), m1=('4A7078', '3A5B66'), pf='34565E', pn='1D3A44', fl='2A4A50', lake=('D7DDE4', '5E7C96'), st=0),
 'storm': dict(sky=('070A18', '151C38', '2C3558', '4A5478'), far='333E63', m2=('28325A', '1E2747'), m1=('1C2445', '141A35'), pf='151C38', pn='090D20', fl='0D1229', lake=('46527A', '10152C'), st=0),
 'after': dict(sky=('050A22', '10214F', '2C4C88', '587AAE'), far='34528A', m2=('29447E', '1F3568'), m1=('1C3064', '15254F'), pf='162750', pn='0B1636', fl='0E1C40', lake=('4F72AC', '112350'), st=.75),
 'morn':  dict(sky=('6EA6DC', 'A9D2EE', 'E4F0EE', 'FFE6C2'), far='A5C6D8', m2=('74A8AC', '5C9096'), m1=('4C8C82', '3B756E'), pf='37706A', pn='1D4E50', fl='2C625E', lake=('EAF6F4', '7FB6C6'), st=0),
 'noon':  dict(sky=('2E7FD6', '74B8F0', 'BFE2FA', 'E9F6FF'), far='8FBBDD', m2=('63A5A0', '4C8C8C'), m1=('43946F', '33795E'), pf='2E7258', pn='17503F', fl='28694F', lake=('BDE6FA', '3F8CC4'), st=0),
 'red3':  dict(sky=('06081E', '141A44', '3A2C5C', '7A4460'), far='4A3C68', m2=('34305E', '28264E'), m1=('272450', '1C1B3E'), pf='1C1A3C', pn='0E0E26', fl='141330', lake=('6E4A68', '15142E'), st=.7),
 'smoke': dict(sky=('A8693E', 'CE8C4C', 'E9B469', 'F4CE8C'), far='D29A62', m2=('9C6B50', '835543'), m1=('7A5144', '633F38'), pf='6A443A', pn='4A2E2C', fl='7E5444', lake=('E9B469', '9C6B50'), st=0),
 'red4':  dict(sky=('0B0718', '241330', '55253A', '98452F'), far='5A2C3C', m2=('3C2136', '2E182C'), m1=('2D172B', '221122'), pf='230F20', pn='150A16', fl='1C0D1C', lake=('98452F', '221122'), st=.25),
 'red5':  dict(sky=('07061A', '1C1030', '5C2432', 'B8501F'), far='56283A', m2=('351D34', '29142A'), m1=('27142A', '1C0E20'), pf='1D0E20', pn='100814', fl='170B18', lake=('A8481F', '1C0E20'), st=.45),
 'dawn':  dict(sky=('3C4796', 'B8609C', 'FF9C6C', 'FFE6A6'), far='D98C9C', m2=('A86C9C', '8A5688'), m1=('7A4E88', '603C72'), pf='5C3A70', pn='38285A', fl='4A3066', lake=('FFD9A0', 'A8649A'), st=.1),
}
def tpine(c, x, y, h, col, a=1.0):
    """A small pine in one path."""
    c.new_path(); c.move_to(x, y - h)
    for dx, dy in ((.17, .62), (.09, .60), (.25, .30), (.13, .29), (.31, 0)): c.line_to(x + h * dx, y - h * dy)
    for dx, dy in ((.31, 0), (.13, .29), (.25, .30), (.09, .60), (.17, .62)): c.line_to(x - h * dx, y - h * dy)
    c.close_path(); c.set_source_rgba(*col, a); c.fill()
def crag(pts, seed=0, amp=.16, deep=4):
    """Midpoint displacement between the given points: a mountain edge."""
    R = random.Random(seed)
    for _ in range(deep):
        q = [pts[0]]
        for (ax, ay), (bx, by) in zip(pts, pts[1:]): d = math.hypot(bx - ax, by - ay) * amp; q += [((ax + bx) / 2 + R.uniform(-.25, .25) * d, (ay + by) / 2 + R.uniform(-1, 1) * d), (bx, by)]
        pts = q
    return pts
def mount(c, ax, ay, xl, xr, by, lit, sha, haze, seed=0, flat=26, rib=8):
    """One mountain with a small flat top for a tower: lit left side, shaded right side, haze at the foot."""
    R = random.Random(seed); l = crag([(xl, by), (lerp(xl, ax, .46), lerp(by, ay, .40)), (lerp(xl, ax, .78), lerp(by, ay, .74)), (ax - flat, ay)], seed, .13); r = crag([(ax + flat, ay), (lerp(xr, ax, .80), lerp(by, ay, .72)), (lerp(xr, ax, .44), lerp(by, ay, .36)), (xr, by)], seed + 1, .13); mid = crag([(ax + flat * .4, ay), (ax + (xr - ax) * .10, lerp(ay, by, .45)), (ax + (xr - ax) * .02, by)], seed + 2, .22, 5)
    poly(c, l + r); grad(c, 0, ay, 0, by, ((0, lit), (.55, mix(rgb(lit), rgb(haze), .25)), (1, mix(rgb(lit), rgb(haze), .75)))); c.fill()
    poly(c, mid + r[::-1]); grad(c, 0, ay, 0, by, ((0, sha), (.6, mix(rgb(sha), rgb(haze), .22)), (1, mix(rgb(sha), rgb(haze), .75)))); c.fill()
    for i in range(rib):      # rock that catches the light
        v = R.uniform(.10, .60); sg = R.choice((-1, 1)); w = (ax - xl) if sg < 0 else (xr - ax); x = ax + sg * w * v * R.uniform(.10, .62); y = lerp(ay, by, v); q = (by - ay) * R.uniform(.05, .12); poly(c, [(x, y - q), (x + sg * q * .5, y + q * .6), (x + sg * q * .1, y + q * .25), (x - sg * q * .2, y + q * .9)]); fillc(c, sha if sg < 0 else lit, .45)
    return l, r
def edge_y(l, r, x):
    if l[-1][0] <= x <= r[0][0]: return l[-1][1]
    for q in (l, r):
        for (x0, y0), (x1, y1) in zip(q, q[1:]):
            if min(x0, x1) <= x <= max(x0, x1): return lerp(y0, y1, (x - x0) / (x1 - x0) if x1 != x0 else 0)
    return None
def woodland(c, l, r, ay, by, col, seed, n, h0, h1, start=.42):
    """Pines on the slopes of a mountain, thicker and bigger further down."""
    R = random.Random(seed); P = []; x0, x1 = l[0][0], r[-1][0]
    while len(P) < n:
        x = R.uniform(x0, x1); e = edge_y(l, r, x)
        if e is None: continue
        y = R.uniform(max(e + 8, lerp(ay, by, start + .10 * math.sin(x / 41) + .06 * math.sin(x / 17))), by + 20)
        if y > by + 10 or R.random() > .35 + .9 * (y - ay) / (by - ay): continue
        P.append((y, x))
    for y, x in sorted(P): v = (y - ay) / (by - ay); tpine(c, x, y, lerp(h0, h1, v) * R.uniform(.8, 1.25), mix(rgb(col[0]), rgb(col[1]), clamp(.15 + .55 * v + R.uniform(-.18, .18))))
_mt = {}
def valley_base(tod):
    """The still part of the valley."""
    def draw(c):
        P = VT[tod]; R = random.Random(7); n = len(P['sky']); vgrad(c, [(i / (n - 1), q) for i, q in enumerate(P['sky'])], 0, 720, VW, VH)
        if P['st'] > 0:
            c.save(); c.translate(1500, 120); c.rotate(-.42)     # the milky way
            for i in range(130): x, y = R.gauss(0, 620), R.gauss(0, 58); q = R.uniform(26, 95); glow(c, x, y, q, mix(rgb('8FA6E8'), rgb('D8B6E8'), R.random()), .085 * P['st'])
            for i in range(420): c.arc(R.gauss(0, 700), R.gauss(0, 66), R.uniform(.6, 1.5), 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, R.uniform(.2, .8) * P['st']); c.fill()
            c.restore(); stars(c, VW, 560, 330, 5, P['st'])
        hz = P['sky'][-1]; far = rgb(P['far'])
        for base, h_, sd, k in ((612, 150, 3, .45), (640, 105, 9, .12)):
            pts = [(-20, VH), (-20, base)]; RR = random.Random(sd); x = -20
            while x < VW + 60: w = RR.uniform(120, 260); pts += [(x + w * .5, base - RR.uniform(.35, 1) * h_), (x + w, base - RR.uniform(0, .3) * h_)]; x += w
            poly(c, [pts[0]] + crag(pts[1:], sd, .12, 3) + [(VW + 60, VH)]); fillc(c, mix(far, rgb(hz), k))
        fl = P['fl']; hz2 = '%02X%02X%02X' % tuple(int(255 * v) for v in mix(far, rgb(P['pf']), .55))
        for i, (ax, ay), xl, xr, by, sd in ((2, PK[2], 470, 1130, 800, 21), (4, PK[4], 1260, 1960, 800, 34)): l, r = mount(c, ax, ay, xl, xr, by, *P['m2'], hz2, sd); woodland(c, l, r, ay, by, (P['m2'][1], P['pf']), sd, 520, 16, 34, .44)
        # the lake and its far shore
        RR = random.Random(12); shore = lambda x: 789 + 6 * math.sin(x / 90) + 4 * math.sin(x / 37); poly(c, [(500, 1010)] + [(x, shore(x)) for x in range(500, 1961, 20)] + [(1960, 1010)]); fillc(c, mix(rgb(P['pf']), rgb(hz2), .45)); x = 500
        while x < 1960: tpine(c, x, shore(x) + 9, RR.uniform(18, 38), mix(rgb(P['pf']), rgb(hz2), RR.uniform(.25, .55))); x += RR.uniform(6, 14)
        for _ in range(260): x = RR.uniform(500, 1960); y = shore(x) + RR.uniform(8, 60); tpine(c, x, y + 8, RR.uniform(20, 40), mix(rgb(P['pf']), rgb(hz2), RR.uniform(.05, .35)))
        c.new_path(); c.move_to(860, 846); c.curve_to(960, 806, 1180, 798, 1330, 808); c.curve_to(1500, 816, 1610, 838, 1580, 866); c.curve_to(1550, 912, 1330, 934, 1130, 930); c.curve_to(960, 926, 800, 884, 860, 846); c.close_path(); c.save(); c.clip_preserve(); grad(c, 0, 800, 0, 935, ((0, P['lake'][0]), (1, P['lake'][1]))); c.fill()
        for i in range(30): y = 812 + i * 4.1; x = R.uniform(860, 1500); line(c, [(x, y), (x + R.uniform(30, 150), y)], 1.6, (1, 1, 1), .13)
        c.restore()
        for i, (ax, ay), xl, xr, by, sd in ((1, PK[1], -260, 900, 960, 55), (5, PK[5], 1500, 2700, 960, 73)): l, r = mount(c, ax, ay, xl, xr, by, *P['m1'], hz2, sd, 34, 11); woodland(c, l, r, ay, by, (P['m1'][1], P['pn']), sd, 1050, 24, 58, .30)
        # the floor of the valley: three rows of forest
        for y0, amp, h_, k, sd, dip in ((948, 16, 52, .35, 1, 1.0), (1030, 24, 78, .68, 2, .8), (1150, 30, 122, 1, 3, .5)):
            RR = random.Random(sd); f = lambda x: y0 + amp * math.sin(x / 210 + sd) + amp * .6 * math.sin(x / 83 + 2 * sd) + 26 * dip * math.exp(-((x - 1210) / 330) ** 2); col = mix(rgb(P['pf']), rgb(P['pn']), k); poly(c, [(-20, VH)] + [(x, f(x)) for x in range(-20, VW + 41, 20)] + [(VW + 40, VH)]); fillc(c, mix(col, rgb(fl), .35)); x = -20
            while x < VW + 30: tpine(c, x, f(x) + 14, h_ * RR.uniform(.65, 1.25), mix(col, rgb(P['pf']), RR.uniform(0, .22))); x += h_ * RR.uniform(.16, .34)
            for _ in range(int(9000 / h_)): x = RR.uniform(0, VW); y = f(x) + RR.uniform(10, 120); tpine(c, x, y + 10, h_ * RR.uniform(.6, 1.05), mix(col, rgb(P['pf']), RR.uniform(0, .18)))
        c.rectangle(0, 1230, VW, 200); grad(c, 0, 1160, 0, VH, ((0, P['pn'], 0), (1, P['pn'], .9))); c.fill()
    return once(('valley', tod), VW, VH, draw, False)
def minitower(c, x, y, s, col, lit=0.0, lc=SUN, on=1.0):
    """A tower far away: a dark shape with one warm window. x, y: its foot; s: height."""
    lw = max(1.6, s * .040); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for a, b in (((-.17, 0), (-.11, -.70)), ((.17, 0), (.11, -.70)), ((-.155, -.10), (.125, -.52)), ((.155, -.10), (-.125, -.52)), ((-.13, -.52), (.13, -.52)), ((-.15, -.10), (.15, -.10))): line(c, [(x + a[0] * s, y + a[1] * s), (x + b[0] * s, y + b[1] * s)], lw, col)
    c.rectangle(x - s * .185, y - s * .73, s * .37, s * .05); fillc(c, col); c.rectangle(x - s * .135, y - s * .90, s * .27, s * .19); fillc(c, col); poly(c, [(x - s * .20, y - s * .885), (x, y - s * 1.0), (x + s * .20, y - s * .885)]); fillc(c, col)
    if lit > .01: c.rectangle(x - s * .115, y - s * .865, s * .23, s * .115); fillc(c, mix(col, mix(lc, (1, 1, 1), .35), lit * on)); [line(c, [(x + q * s, y - s * .865), (x + q * s, y - s * .75)], lw * .45, col) for q in (-.04, .04)]
def lampglow(c, x, y, n, v, s=1.0, lake=True, steady=0.0):
    """A signal lamp far away. v: flash 0..1; steady: the small light of a window behind it."""
    col = TC[n]
    if steady > .01: glow(c, x, y, 34 * s, SUN, .50 * steady); c.arc(x, y, 3.2 * s, 0, 2 * math.pi); fillc(c, mix(SUN, (1, 1, 1), .4), .85 * steady)
    if v > .01:
        glow(c, x, y, 190 * s, col, .42 * v); glow(c, x, y, 70 * s, col, .85 * v); c.arc(x, y, 9.5 * s, 0, 2 * math.pi); fillc(c, mix(col, (1, 1, 1), .75), v)
        for k in range(4): a = k * math.pi / 2 + .78; q = (46 if k % 2 else 30) * s * v; poly(c, [(x + math.cos(a) * q, y + math.sin(a) * q), (x + math.cos(a + 1.57) * 2.4 * s, y + math.sin(a + 1.57) * 2.4 * s), (x - math.cos(a) * 2 * s, y - math.sin(a) * 2 * s), (x - math.cos(a + 1.57) * 2.4 * s, y - math.sin(a + 1.57) * 2.4 * s)]); fillc(c, mix(col, (1, 1, 1), .5), .75 * v)
def inlake(c):
    c.new_path(); c.move_to(860, 846); c.curve_to(960, 806, 1180, 798, 1330, 808); c.curve_to(1500, 816, 1610, 838, 1580, 866); c.curve_to(1550, 912, 1330, 934, 1130, 930); c.curve_to(960, 926, 800, 884, 860, 846); c.close_path()
TH = {1: 108, 2: 84, 4: 84, 5: 108}       # how tall the other towers are in the valley picture
def lampspot(n): return PK[n][0], PK[n][1] - TH[n] * .80
FRONT = [(238, 530, .00, 1.0), (262, 552, .10, .7), (212, 566, .13, .8), (300, 572, .15, .9), (346, 580, .18, .9), (392, 588, .20, 1.0), (340, 616, .22, .8), (452, 628, .27, 1.1), (404, 652, .30, .9), (498, 664, .34, 1.1), (456, 704, .37, 1.0), (548, 700, .41, 1.2), (508, 748, .44, 1.0), (590, 742, .47, 1.2),
         (560, 796, .50, 1.1), (648, 790, .53, 1.3), (612, 846, .56, 1.2), (706, 838, .59, 1.3), (330, 660, .60, 1.0), (268, 700, .63, 1.1), (680, 902, .63, 1.4), (762, 890, .66, 1.4), (740, 950, .69, 1.5), (832, 938, .72, 1.4), (560, 930, .73, 1.4), (470, 860, .74, 1.3), (640, 1000, .76, 1.7), (900, 984, .78, 1.6),
         (780, 1036, .81, 1.9), (520, 1040, .83, 1.8), (960, 1050, .85, 1.9), (400, 980, .86, 1.6), (660, 1100, .88, 2.2), (880, 1120, .91, 2.3), (300, 1080, .93, 2.0), (1040, 1130, .95, 2.4), (480, 1160, .97, 2.5)]
def blaze(c, x, y, s, t, a=1.0, seed=0, n=3, g=1.0):
    """A burning patch of forest seen from far away."""
    f = .82 + .10 * math.sin(t * 7.1 + seed * 2.3) + .08 * math.sin(t * 13.3 + seed); glow(c, x, y - s * .5, s * 5.2 * g, rgb('FF5A1E'), .34 * a * f); glow(c, x, y - s * .4, s * 2.3 * g, rgb('FF9A3C'), .55 * a * f)
    for i in range(n): dx = (i - (n - 1) / 2) * s * .62; h = s * (1.35 - .35 * abs(i - (n - 1) / 2)) * (.85 + .25 * math.sin(t * (6 + i) + seed * 1.7 + i * 2)); flame(c, x + dx, y, h, t + seed, .95 * a, seed + i)
def column(c, x, y, s, t, a=1.0, lean=.5, w=.16, cols=('8E8A98', 'C9C4CE'), n=16, speed=.10, seed=0):
    """A pillar of smoke: soft two-tone balls that climb, grow and lean with the wind. s: how high."""
    R = random.Random(seed); P = []
    for i in range(n): v = (i / n + t * speed) % 1; P.append((v, R.uniform(-1, 1), R.uniform(.8, 1.2)))
    for k in (0, 1):
        for v, j, q in sorted(P, reverse=True):
            r = s * (w * .30 + w * 1.15 * v) * q; px = x + s * lean * v ** 1.6 + j * r * .45 + math.sin(t * .9 + j * 9) * r * .12; py = y - s * v; al = a * min(1, v * 9) * (1 - v) ** .7
            if al < .01: continue
            if k == 0: c.arc(px + r * .10, py + r * .10, r, 0, 2 * math.pi); fillc(c, cols[0], al * .75)
            else: c.arc(px - r * .16, py - r * .18, r * .74, 0, 2 * math.pi); fillc(c, cols[1], al * .45)
def fires(c, t, stage, a=1.0, scale=1.0, smoke_=1.0, tod='red3'):
    """The fire on its way through the valley: 0 is one tree under tower One, 1 is everything on the left."""
    dark = tod in ('red3', 'red4', 'red5', 'after', 'blue'); cols = ('3A2436', '6E4048') if dark else ('8C8893', 'C8C4CE')
    on = [(x, y, clamp((stage - b) / .05), s, i) for i, (x, y, b, s) in enumerate(FRONT) if stage > b]
    for x, y, k, s, i in on:
        if smoke_ > 0 and i % 4 == 0: column(c, x, y - 6, (150 + 240 * stage) * s * scale, t + i * 3.1, .55 * smoke_ * k * a, .55, .17, cols, 13, .09, i)
    for x, y, k, s, i in on: blaze(c, x, y + 8 * scale, 15 * s * k * scale + .1, t, a * k, i, 3)
def smokesea(c, t, y=690, day=True, under=0.0, a=1.0, x0=0, x1=VW, seed=0, hot=(), z=1.0, rows=5):
    """The valley filled with smoke: banks of round puffs that drift against each other. under: glow of the fire from below, at the places in hot (x, strength)."""
    top, bot = (('DDC4AC', '8E7164') if day else ('5A3440', '22111E'))
    for j in range(rows):
        R = random.Random(seed * 31 + j); r = (46 + 21 * j) * z; yy = y + (j * 62 + j * j * 13) * z; gap = r * .92; v = (7 + 5 * j) * (1 if j % 2 else -1) * z; n = int((x1 - x0) / gap) + 6; off = (t * v) % (n * gap); k = j / (rows - 1)
        c.new_path()
        for i in range(n):
            x = x0 - 2 * gap + (i * gap + off) % (n * gap); q = r * R.uniform(.72, 1.22); yb = yy + 13 * z * math.sin(x / (170 * z) + j * 2.1 + seed) + r * .34 * math.sin(t * .35 + i * 1.7); c.new_sub_path(); c.arc(x, yb, q, 0, 2 * math.pi)
        c.rectangle(x0 - 60, yy, x1 - x0 + 120, 1400); tc, bc = mix(rgb(top), rgb(bot), k * .62), mix(rgb(bot), INK, .10 * k if day else 0); grad(c, 0, yy - r * 1.1, 0, yy + r * 2.1, ((0, mix(tc, (1, 1, 1), .16 if day else .05), a), (.45, tc, a), (1, bc, a))); c.fill()
        if under > 0:
            for hx, hs in hot: glow(c, hx + 40 * math.sin(t * .4 + j), yy + 34 * z, (250 + 60 * j) * hs * z, rgb('FF5A1E'), .26 * under * (.85 + .15 * math.sin(t * 5 + hx)))
def valley(c, t, tod='blue', here=(1, 2, 4, 5), fl=None, fire=0.0, sea=None, steady=.8, reflect=True, fire_a=1.0, towers=True, seaday=None, under=1.0, extra=None, extra0=None):
    """The whole valley. here: who is still in his tower; fl(n): flash of tower n (0..1); fire: how far the fire is; sea: height of the smoke in the valley (y), or None."""
    blit(c, valley_base(tod)); P = VT[tod]; night_ = tod in ('blue', 'storm', 'after', 'red3', 'red4', 'red5', 'dusk'); ink = mix(rgb(P['pn']), INK, .5)
    v = {n: (fl(n) if fl else 0) for n in PK}
    if fire > 0: fires(c, t, fire, fire_a, tod=tod)
    if extra0: extra0(c)
    if towers:
        for n, (x, y) in PK.items(): minitower(c, x, y + 3, TH[n], ink, (.75 if n in here else 0) * (1 if night_ else .0))
    if sea is not None:
        dy = (tod in ('smoke', 'dawn')) if seaday is None else seaday; smokesea(c, t, sea, dy, 0 if dy else under, hot=((360, 1.3), (640, 1.2), (930, .9)) if fire > .3 else ())
    for n in PK:
        x, y = lampspot(n)
        if n in here or v[n] > 0: lampglow(c, x, y, n, v[n], 1.0 if n in (1, 5) else .85, steady=steady * (n in here) * night_)
    if reflect and sea is None and night_:      # the lamps in the lake
        c.save(); inlake(c); c.clip()
        for n, (x, y) in PK.items():
            q = v[n] + .25 * (n in here) * steady; xx = 1210 + (x - 1200) * .30
            if q > .02: [line(c, [(xx - 16 + 9 * math.sin(i * 1.7 + t * 2.2), 838 + i * 11), (xx + 16 + 9 * math.sin(i * 1.7 + t * 2.2), 838 + i * 11)], 5, TC[n], .55 * q * (1 - i / 9)) for i in range(8)]
        if fire > .3: glow(c, 960, 850, 330, rgb('FF6A2A'), .5 * min(1, fire * 1.3))
        c.restore()
    if extra: extra(c)

# ---------------- your tower from outside ----------------
WOODY = dict(day=('B97B4C', '8C5636', 'E0A873'), night=('6E5A7E', '4A3E66', '8F7AA6'), red=('7A4A4A', '553038', 'C06A48'), dusk=('9C6464', '70445C', 'E0967A'))
def woodset(tod): return WOODY['day' if tod in ('noon', 'morn', 'cloud') else 'red' if tod in ('red4', 'red5') else 'dusk' if tod in ('dusk', 'smoke', 'dawn') else 'night']
def beamline(c, a, b, w, col, lw): line(c, [a, b], w + 2 * lw, INK); line(c, [a, b], w, col)
def tower(c, x, y, s, t=0.0, tod='blue', lit=1.0, lc='FFC860', fl=0.0, n=3, who=None, zap=0.0, rod=True, stairs=True, back=None):
    """Your fire tower. x, y: ground under the middle; s: height up to the roof. lit: lamplight in the windows; fl: signal lamp flashing towards us; zap: lightning on the cables."""
    W0, W1, W2 = (rgb(q) for q in woodset(tod)); lw = s * .0055; P = lambda a, b: (x + a * s, y + b * s); lx = lambda v: lerp(.165, .098, v)      # half width of the legs at height v (0 ground, 1 deck)
    dk = -.655
    # far legs and braces
    for sg in (-1, 1): beamline(c, P(sg * .105, -.01), P(sg * .070, dk), s * .011, mix(W1, INK, .35), lw * .7)
    for i in range(3):
        a, b = i / 3, (i + 1) / 3
        for sg in (-1, 1): beamline(c, P(sg * lx(a), dk * a), P(-sg * lx(b), dk * b), s * .008, W1, lw * .75)
    if stairs:      # five flights, turning at small landings
        for i in range(5):
            a, b = i / 5, (i + 1) / 5; sg = 1 if i % 2 == 0 else -1; p, q = (sg * -.062, dk * a - .004), (sg * .062, dk * b); beamline(c, P(*p), P(*q), s * .013, mix(W0, INK, .12), lw * .7)
            for j in range(1, 10): v = j / 10; xx, yy = lerp(p[0], q[0], v), lerp(p[1], q[1], v); line(c, [P(xx - .009, yy - .004), P(xx + .009, yy - .004)], lw * .8, W2)
            line(c, [P(p[0], p[1] - .034), P(q[0], q[1] - .034)], lw * 1.0, INK); c.rectangle(*P(sg * .062 - .022, dk * b - .004), .044 * s, .011 * s); fill_stroke(c, W0, lw * .7)
    for i in (1, 2): beamline(c, P(-lx(i / 3), dk * i / 3), P(lx(i / 3), dk * i / 3), s * .010, W0, lw * .8)
    for sg in (-1, 1): beamline(c, P(sg * .165, .004), P(sg * .098, dk), s * .019, W0, lw); line(c, [P(sg * .165 - .004, 0), P(sg * .098 - .004, dk)], s * .004, W2, .7)
    if rod:
        for sg in (-1, 1):
            pts = [P(0, -1.04), P(sg * .02, -.965), P(sg * .205, -.862), P(sg * .186, -.665), P(sg * .118, -.63), P(sg * .183, .0), P(sg * .215, .02)]; line(c, pts, s * .0062, INK); line(c, pts, s * .0036, mix(rgb('E08A4A'), (.75, .95, 1), zap))
            if zap > .02: line(c, pts, s * .016, rgb('8FE4FF'), .45 * zap); line(c, pts, s * .005, (1, 1, 1), zap)
    # deck, cab, windows
    c.rectangle(*P(-.200, dk - .004), .400 * s, .021 * s); fill_stroke(c, W0, lw)
    for sg in (-1, 1): beamline(c, P(sg * .185, dk + .012), P(sg * .110, dk + .075), s * .008, W1, lw * .7)
    c.rectangle(*P(-.125, -.860), .250 * s, .206 * s); fill_stroke(c, W0, lw)
    for i in range(1, 5): line(c, [P(-.125, -.69 + .012 * (i - 2)), P(.125, -.69 + .012 * (i - 2))], lw * .5, W1)
    glass = mix(rgb('22305E') if tod not in ('noon', 'morn', 'cloud', 'smoke') else rgb('9FC6DE'), rgb(lc), lit); gx = [-.112 + i * .0565 for i in range(4)]
    for i, g in enumerate(gx): c.rectangle(*P(g, -.838), .0525 * s, .118 * s); fill_stroke(c, glass, lw * .8)
    if who: c.save(); c.rectangle(*P(-.112, -.838), .222 * s, .118 * s); c.clip(); who(c, x, y - .745 * s, s); c.restore(); [line(c, [P(g - .002, -.838), P(g - .002, -.72)], lw * 1.1, INK) for g in gx[1:]]
    for g in gx: line(c, [P(g + .012, -.828), P(g + .003, -.80)], lw * .8, (1, 1, 1), .35)
    if lit > .05: glow(c, x, y - .775 * s, s * .30, rgb(lc), .34 * lit)
    if fl > .01:
        gx_, gy_ = P(.0, -.765); glow(c, gx_, gy_, s * .62, TC[n], .50 * fl); glow(c, gx_, gy_, s * .20, mix(TC[n], (1, 1, 1), .5), .95 * fl); c.arc(gx_, gy_, s * .026, 0, 2 * math.pi); fillc(c, (1, 1, 1), fl)
    for sg in (-1, 1): poly(c, [P(sg * .125, -.858), P(sg * .214, -.836), P(sg * .214, -.822), P(sg * .125, -.842)]); fill_stroke(c, mix(W0, INK, .10), lw * .8); beamline(c, P(sg * .200, -.826), P(sg * .128, -.745), s * .004, W1, lw * .5)      # the shutters, propped open
    c.rectangle(*P(-.112, -.852), .224 * s, .013 * s); fillc(c, INK, .55)
    poly(c, [P(-.178, -.858), P(-.024, -.968), P(.024, -.968), P(.178, -.858)]); rc = {'day': '3E7F6C', 'night': '2C4A78', 'red': '6A3440', 'dusk': '6A4A78'}[[k for k in WOODY if WOODY[k] == woodset(tod)][0]]; fill_stroke(c, rgb(rc), lw * 1.1); line(c, [P(-.15, -.872), P(-.03, -.958)], lw * .8, (1, 1, 1), .22)
    if rod: beamline(c, P(0, -.965), P(0, -1.045), s * .005, rgb('E08A4A'), lw * .7); c.arc(*P(0, -1.05), s * .009, 0, 2 * math.pi); fill_stroke(c, rgb('E08A4A'), lw * .7)
    for i in range(9): xx = -.194 + i * .0485; line(c, [P(xx, dk), P(xx, dk - .062)], lw * 1.5, INK)
    for q in (.062, .032): line(c, [P(-.197, dk - q), P(.197, dk - q)], lw * 2.4, INK); line(c, [P(-.197, dk - q), P(.197, dk - q)], lw * 1.0, W2)
def crescent(c, x, y, r, col): c.new_path(); c.arc(x, y, r, -1.9, 1.9); c.arc_negative(x + r * .42, y, r * .92, 1.55, -1.55); c.close_path(); fillc(c, col)
def outhouse(c, x, y, s, tod='noon', open_=0.0):
    W0, W1, W2 = (rgb(q) for q in woodset(tod)); lw = s * .030; c.rectangle(x - s * .28, y - s * .78, s * .56, s * .78); fill_stroke(c, W0, lw); [line(c, [(x - s * .28 + i * s * .14, y - s * .76), (x - s * .28 + i * s * .14, y - s * .02)], lw * .4, W1) for i in (1, 2, 3)]
    rr(c, x - s * .18, y - s * .66, s * .36, s * .66, s * .02); fill_stroke(c, mix(W0, W2, .45), lw * .8); crescent(c, x - s * .03, y - s * .50, s * .075, INK); c.arc(x + s * .12, y - s * .30, s * .022, 0, 2 * math.pi); fillc(c, INK); poly(c, [(x - s * .38, y - s * .74), (x - s * .30, y - s * .90), (x + s * .38, y - s * 1.0), (x + s * .38, y - s * .84)]); fill_stroke(c, mix(W1, INK, .1), lw)
def boulder(c, x, y, w, h, col, sha, seed=0, lw=6):
    R = random.Random(seed); pts = [(x + math.cos(a) * w * .5 * R.uniform(.82, 1.1), y - h * .45 + math.sin(a) * h * .5 * R.uniform(.82, 1.1)) for a in [i * 2 * math.pi / 9 + R.uniform(-.2, .2) for i in range(9)]]; poly(c, pts); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb(col), lw)
    c.save(); poly(c, pts); c.clip(); poly(c, [(x - w * .1, y - h * .2), (x + w * .7, y - h * .7), (x + w * .7, y + h), (x - w * .4, y + h)]); fillc(c, sha, .55); c.restore()
ROCKC = dict(day=('B9B4AC', '8C8790', 'DDD8CC'), night=('4C5A92', '323E74', '6C7CB8'), red=('5E3C46', '3C2430', '98584C'), dusk=('9A7090', '6C4C74', 'D49A94'))
def rockset(tod): return ROCKC[[k for k in WOODY if WOODY[k] == woodset(tod)][0]]
def summit(c, x, y, w, tod='blue', seed=3, trees=True, H_=520):
    """The bare rock your tower stands on. x, y: middle of its top; w: width of the top."""
    a, b, hi = rockset(tod); R = random.Random(seed); P = VT[tod]; pn = mix(rgb(P['pn']), rgb(P['pf']), .35)
    if trees:
        for i in range(16):
            sg = -1 if i % 2 else 1; xx = x + sg * (w * .60 + R.uniform(20, w * .75)); tpine(c, xx, y + 150 + abs(xx - x) * .22 + R.uniform(-10, 60), R.uniform(190, 330), mix(pn, rgb(P['pf']), R.uniform(0, .5)))
    l = crag([(x - w * 1.75, y + H_), (x - w * 1.05, y + H_ * .46), (x - w * .72, y + H_ * .16), (x - w * .50, y)], seed, .10, 4); r = crag([(x + w * .50, y), (x + w * .70, y + H_ * .14), (x + w * 1.10, y + H_ * .50), (x + w * 1.75, y + H_)], seed + 1, .10, 4)
    poly(c, l + r); c.set_line_join(cairo.LINE_JOIN_ROUND); grad(c, 0, y, 0, y + H_, ((0, a), (1, mix(rgb(b), pn, .5)))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); c.save(); poly(c, l + r); c.clip()
    for i in range(26):
        xx = x + R.uniform(-1.3, 1.3) * w; yy = y + R.uniform(.06, .9) * H_; q = R.uniform(30, 105); poly(c, [(xx - q, yy), (xx - q * .2, yy - q * .34), (xx + q, yy - q * .1), (xx + q * .5, yy + q * .32), (xx - q * .4, yy + q * .26)]); fillc(c, hi if R.random() < .4 else b, .42)
    line(c, [(p[0], p[1] + 9) for p in l[-14:]] + [(p[0], p[1] + 9) for p in r[:14]], 7, rgb(hi), .75); c.restore()
def yourtower(c, t, tod='blue', x=960, y=905, s=760, bg=None, w=470, seed=3, **k):
    """Valley behind, your summit and tower in front."""
    (bg or (lambda: blit(c, valley_base(tod), -240, -60)))(); summit(c, x, y, w, tod, seed); tower(c, x, y + 6, s, t, tod, **k)

# ---------------- the room at the top: 3000 x 1080, floor at y = 800 ----------------
CABW, FLOOR = 3000, 800
WX0, WX1, WY0, WY1 = 830, 2960, 190, 556      # the band of windows
RULE = ('NOBODY SLEEPS UNTIL', 'EVERY LIGHT HAS ANSWERED')
CW = dict(wall=('8A5A4A', '7B4D40', '9C6A54'), trim='5E3A38', head='2E6B66', floor=('6B4440', '5B3836'))
def cab_base(rule=True):
    def draw(c):
        R = random.Random(4); a, b, hi = (rgb(q) for q in CW['wall']); tr = rgb(CW['trim'])
        # ceiling
        c.rectangle(0, 0, CABW, 124); fillc(c, '4A2E36')
        for i in range(24): line(c, [(i * 130 + 30, 0), (i * 130 - 10, 120)], 4, INK, .45)
        # wall with door and poster
        c.rectangle(0, 120, WX0, FLOOR - 120); fillc(c, a)
        for i in range(12): c.rectangle(i * 72, 120, 72, FLOOR - 120); fillc(c, [a, b, mix(a, b, .5)][i % 3]); line(c, [(i * 72, 122), (i * 72, FLOOR)], 5, INK, .55)
        for _ in range(26): x, y = R.uniform(10, WX0 - 10), R.uniform(150, 780); line(c, [(x, y), (x + R.uniform(-3, 3), y + R.uniform(30, 90))], 3, hi, .45)
        # below the windows
        c.rectangle(WX0, WY1, CABW - WX0, FLOOR - WY1); fillc(c, b)
        for i in range(32): x = WX0 + i * 70; c.rectangle(x, WY1, 70, FLOOR - WY1); fillc(c, [b, mix(a, b, .5), mix(b, INK, .10)][i % 3]); line(c, [(x, WY1 + 30), (x, FLOOR)], 5, INK, .5)
        # window frames
        c.rectangle(WX0 - 14, 118, CABW, 78); fill_stroke(c, tr, 9)
        x = WX0; i = 0
        while x < CABW:
            wd = 30 if i % 3 == 0 else 13; c.rectangle(x - wd / 2, WY0, wd, WY1 - WY0); fill_stroke(c, tr if i % 3 == 0 else mix(tr, hi, .25), 6 if i % 3 == 0 else 4); x += 213; i += 1
        c.rectangle(WX0 - 14, WY1 - 6, CABW, 34); fill_stroke(c, mix(tr, hi, .55), 9); line(c, [(WX0, WY1 + 2), (CABW, WY1 + 2)], 4, hi, .8)
        # the painted rule over the lamp
        rr(c, 2292, 96, 560, 118, 12); fill_stroke(c, rgb(CW['head']), 9)
        for q, z in ((2320, 124), (2824, 124), (2320, 186), (2824, 186)): c.arc(q - 14 if q < 2500 else q + 14, z, 5, 0, 2 * math.pi); fillc(c, INK, .7)
        if rule: text(c, RULE[0], 2572, 147, 40, rgb('FFF3D6'), track=1); text(c, RULE[1], 2572, 194, 38, rgb('FFF3D6'), track=0)
        # door
        rr(c, 96, 236, 300, FLOOR - 232, 8); fill_stroke(c, tr, 10); rr(c, 118, 256, 256, FLOOR - 256, 6); fill_stroke(c, rgb('3F7F78'), 9); rr(c, 160, 290, 172, 170, 8); c.set_operator(cairo.OPERATOR_CLEAR); c.fill(); c.set_operator(cairo.OPERATOR_OVER); rr(c, 160, 290, 172, 170, 8); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); line(c, [(246, 290), (246, 460)], 7, INK); c.arc(346, 552, 13, 0, 2 * math.pi); fill_stroke(c, SUN, 6)
        for y in (520, 650): rr(c, 146, y, 200, 104, 6); c.set_source_rgba(*INK, .35); c.set_line_width(6); c.stroke()
        # floor
        c.rectangle(0, FLOOR, CABW, 300); grad(c, 0, FLOOR, 0, 1080, ((0, CW['floor'][0]), (1, CW['floor'][1]))); c.fill(); line(c, [(0, FLOOR), (CABW, FLOOR)], 9, INK)
        for i in range(4): y = FLOOR + 30 + i * i * 17 + i * 26; line(c, [(0, y), (CABW, y)], 5, INK, .42); [line(c, [(q, y), (q, y + 40 + i * 30)], 4, INK, .32) for q in [R.uniform(0, CABW) for _ in range(11)]]
        # a braided rug
        for k, col in ((1, 'B8434C'), (.80, 'E7B86A'), (.60, '3F7F78'), (.40, 'E7B86A'), (.20, 'B8434C')): oval(c, 1500, 940, 420 * k, 78 * k); (fill_stroke(c, rgb(col), 7) if k == 1 else fillc(c, col))
    return once(('cab', rule), CABW, 1080, draw)
def dim(c, a, holes=(), col=(.02, .025, .10)):
    """Darkness only on what is already painted in this group (the walls), so the windows stay bright. holes: (x, y, radius, softness[, strength])."""
    if a < .01: return
    c.push_group(); c.set_source_rgba(*col, a); c.paint(); c.set_operator(cairo.OPERATOR_DEST_OUT)
    for x, y, r, soft, *k in holes: g = cairo.RadialGradient(x, y, r * (1 - soft), x, y, r); q = k[0] if k else 1; g.add_color_stop_rgba(0, 0, 0, 0, q); g.add_color_stop_rgba(.5, 0, 0, 0, .55 * q); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); c.arc(x, y, r, 0, 2 * math.pi); c.fill()
    m = c.pop_group(); c.save(); c.set_operator(cairo.OPERATOR_ATOP); c.set_source(m); c.paint(); c.restore()
def tint(c, col, a):
    if a > .003: c.save(); c.set_operator(cairo.OPERATOR_ATOP); c.set_source_rgba(*(rgb(col) if isinstance(col, str) else col), a); c.paint(); c.restore()
def warm(c, x, y, r, col=SUN, a=.5):
    c.save(); c.set_operator(cairo.OPERATOR_ATOP); g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(.45, *col, a * .38); g.add_color_stop_rgba(1, *col, 0); c.set_source(g); c.paint(); c.restore()
# ---- things in the room ----
def radioset(c, x, y, s, t=0.0, on=1.0, dead=0.0, hook=True, wave=0.0, cord=True):
    """Two-way radio. x, y: middle of its foot; s: width. dead: 0 fine, 1 burnt."""
    c.save(); c.translate(x, y); c.scale(s / 100, s / 100); body = mix(rgb('6F7FA8'), rgb('3A3438'), dead)
    if cord: c.new_path(); c.move_to(46, -10); c.curve_to(66, -6, 62, 24, 84, 26); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    line(c, [(30, -56), (44, -104)], 4.6, INK); c.arc(44, -104, 4, 0, 2 * math.pi); fillc(c, EMBER if dead < .5 else INK)
    rr(c, -50, -56, 100, 56, 7); fill_stroke(c, body, 5); rr(c, -44, -50, 40, 34, 4); fill_stroke(c, mix(rgb('2B2F5C'), INK, dead * .5), 3); [line(c, [(-39, -44 + i * 6), (-9, -44 + i * 6)], 2.2, mix(rgb('8FA0D0'), INK, dead * .6)) for i in range(5)]
    rr(c, 2, -50, 42, 17, 4); fill_stroke(c, mix(rgb('2A2438'), rgb('FFC860'), on * (1 - dead)), 3); line(c, [(12 + 22 * on, -48), (12 + 22 * on, -35)], 2, rgb('E8354A') if on > .1 else INK)
    for i, q in enumerate((9, 24, 39)): c.arc(q, -22, 5.2, 0, 2 * math.pi); fill_stroke(c, (EMBER, PAPER, PAPER)[i] if dead < .5 else rgb('5A4A48'), 2.6); a = (-1.2 if on > .5 else .9) + i; line(c, [(q, -22), (q + 4 * math.sin(a), -22 - 4 * math.cos(a))], 1.8, INK)
    c.arc(-24, -8, 2.6, 0, 2 * math.pi); fillc(c, mix(rgb('43D17A'), rgb('2A2438'), 1 - on * (1 - dead)))
    if hook:      # the handset on its hook at the side
        c.save(); c.translate(-58, -30); c.rotate(.08); rr(c, -8, -24, 16, 48, 7); fill_stroke(c, mix(rgb('2B2F5C'), INK, dead), 4); rr(c, -11, -28, 22, 14, 6); fill_stroke(c, mix(rgb('3A3F70'), INK, dead), 4); rr(c, -11, 14, 22, 14, 6); fill_stroke(c, mix(rgb('3A3F70'), INK, dead), 4); c.restore()
        c.new_path(); c.move_to(-56, 0); [c.line_to(-56 + 5 * (1 if i % 2 else -1), 3 + i * 3.4) for i in range(6)]; c.line_to(-38, 14); c.line_to(-30, 0); c.set_source_rgb(*INK); c.set_line_width(2.6); c.stroke()
    if dead > .5: [oval(c, *q) or fillc(c, INK, .55) for q in ((-20, -34, 15, 11, .4), (22, -40, 14, 9, -.3), (32, -14, 12, 9, .2))]; c.new_path(); c.move_to(8, -56); [c.line_to(8 + (7 if i % 2 else -7) + math.sin(t * 9) * i * .8, -60 - i * 5) for i in range(7)]; c.set_source_rgb(*rgb('B9C2E6')); c.set_line_width(3); c.stroke()
    for i in range(3):
        if wave > .02: v = (t * 1.6 + i / 3) % 1; c.new_path(); c.arc(-50, -30, 26 + 46 * v, math.pi * .75, math.pi * 1.25); c.set_source_rgba(1, .95, .8, wave * (1 - v)); c.set_line_width(5); c.stroke()
    c.restore()
def finder(c, x, y, s, t=0.0, ang=0.0, top=True):
    """The map table: a round map in a brass ring with two sights, on a cabinet. x, y: floor under it; s: width of the ring."""
    c.save(); c.translate(x, y); c.scale(s / 100, s / 100); W0 = rgb('A06A48')
    rr(c, -30, -62, 60, 62, 4); fill_stroke(c, W0, 4.4); rr(c, -23, -50, 46, 44, 3); c.set_source_rgba(*INK, .25); c.fill(); c.arc(16, -28, 2.6, 0, 2 * math.pi); fillc(c, SUN); poly(c, [(-44, -72), (44, -72), (40, -58), (-40, -58)]); fill_stroke(c, mix(W0, PAPER, .2), 4.4)
    if top:
        oval(c, 0, -78, 54, 17); fill_stroke(c, rgb('C98F3A'), 4.4); oval(c, 0, -80, 50, 15); fillc(c, 'F3C55E'); oval(c, 0, -80, 43, 12.4); fill_stroke(c, rgb('F4E6C4'), 2.6)
        for i in range(48): a = i * math.pi / 24; q = 1.0 if i % 4 else .93; line(c, [(math.cos(a) * 49, -80 + math.sin(a) * 14.6), (math.cos(a) * 49 * .925 * q, -80 + math.sin(a) * 14.6 * .925 * q)], .9, INK, .7)
        c.save(); oval(c, 0, -80, 42, 12); c.clip(); [line(c, [(-40, -86 + i * 5), (-10, -84 + i * 5 + 3 * math.sin(i)), (14, -87 + i * 5), (40, -84 + i * 5)], 1.0, rgb('6FA38C'), .7) for i in range(5)]; oval(c, 6, -78, 11, 2.6); fillc(c, '8FC4E8'); c.restore()
        ca, sa = math.cos(ang), math.sin(ang); p, q = (ca * 47, -80 + sa * 14), (-ca * 47, -80 - sa * 14); line(c, [p, q], 1.4, EMBER)
        for (px, py), h in ((p, 20), (q, 24)): line(c, [(px, py), (px, py - h)], 5.4, INK); line(c, [(px, py), (px, py - h)], 2.6, rgb('F3C55E')); c.arc(px, py - h, 3.0, 0, 2 * math.pi); fill_stroke(c, rgb('C98F3A'), 1.8)
    c.restore()
def stool(c, x, y, s, shine=0.0, lit=1.0):
    """A wooden stool whose feet stand in glass insulators. x, y: floor; s: height."""
    c.save(); c.translate(x, y); c.scale(s / 100, s / 100); W0, G = rgb('C98B58'), rgb('7FD8D0')
    for a, b in (((-20, -88), (-33, -12)), ((20, -88), (33, -12)), ((-9, -88), (-14, -16)), ((9, -88), (14, -16))): line(c, [a, b], 10.5, INK); line(c, [a, b], 6, W0 if abs(a[0]) > 10 else mix(W0, INK, .25))
    line(c, [(-28, -40), (28, -40)], 9, INK); line(c, [(-28, -40), (28, -40)], 4.6, W0); rr(c, -34, -100, 68, 15, 7); fill_stroke(c, mix(W0, PAPER, .18), 4.6)
    for fx, fy, k in ((-14, -2, .85), (14, -2, .85), (-34, 0, 1), (34, 0, 1)):
        c.save(); c.translate(fx, fy); c.scale(k, k); glow(c, 0, -8, 24, G, .28 + .6 * shine); poly(c, [(-6, -19), (6, -19), (9, -9), (7.5, -7), (10.5, 0), (-10.5, 0), (-7.5, -7), (-9, -9)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, G, 3.4); line(c, [(-4, -15), (-6, -4)], 2.4, (1, 1, 1), .9); c.restore()
    c.restore()
def siglamp(c, x, y, s, t=0.0, on=0.0, col=None, hand=0.0):
    """The signal lamp from behind, on its stand in front of the window. x, y: floor; s: height."""
    col = col or TC[3]; c.save(); c.translate(x, y); c.scale(s / 100, s / 100); B = rgb('D9A441')
    if on > .01: glow(c, 0, -74, 95, col, .75 * on); glow(c, 0, -74, 48, mix(col, (1, 1, 1), .5), .9 * on)
    line(c, [(0, -50), (0, -6)], 9, INK); line(c, [(0, -50), (0, -6)], 4.5, rgb('6F7FA8')); [(line(c, [(0, -22), (sg * 20, -1)], 7.5, INK), line(c, [(0, -22), (sg * 20, -1)], 3.6, rgb('6F7FA8'))) for sg in (-1, 1)]
    c.new_path(); c.arc(0, -74, 27, .35, math.pi - .35); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke_preserve(); c.set_source_rgb(*rgb('6F7FA8')); c.set_line_width(4); c.stroke()
    c.arc(0, -74, 24, 0, 2 * math.pi); fill_stroke(c, B, 4.2); c.arc(0, -74, 17, 0, 2 * math.pi); fill_stroke(c, mix(B, INK, .18), 2.8); [(c.arc(math.cos(a) * 20.5, -74 + math.sin(a) * 20.5, 1.5, 0, 2 * math.pi), fillc(c, INK)) for a in [i * math.pi / 4 for i in range(8)]]
    for i in range(3): rr(c, -9, -83 + i * 7, 18, 3.4, 1.7); fillc(c, mix(INK, mix(col, (1, 1, 1), .5), on))      # slits in the back
    line(c, [(-30, -88), (-24, -80)], 5.6, INK); c.save(); c.translate(24, -74); c.rotate(-.9 + .75 * hand); line(c, [(0, 0), (17, 0)], 7, INK); line(c, [(0, 0), (17, 0)], 3.2, B); c.arc(19, 0, 5, 0, 2 * math.pi); fill_stroke(c, EMBER, 2.8); c.restore(); c.new_path(); c.arc(0, -98, 6, math.pi, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke(); c.restore()
def raincoat(c, x, y, s, t=0.0, sway=1.0, col='F2C230'):
    """A yellow raincoat on a hook. x, y: the hook; s: length."""
    c.save(); c.translate(x, y); c.rotate(.018 * sway * math.sin(t * 1.3)); c.scale(s / 100, s / 100); K = rgb(col); D = mix(K, INK, .20)
    for sg in (-1, 1): c.new_path(); c.move_to(sg * 14, 18); c.curve_to(sg * 34, 24, sg * 36, 52, sg * 33, 74); c.line_to(sg * 20, 75); c.curve_to(sg * 20, 56, sg * 19, 44, sg * 14, 36); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, D, 2.6)
    c.new_path(); c.move_to(0, 6); c.curve_to(15, 8, 20, 18, 22, 30); c.curve_to(23, 55, 28, 80, 29, 98); c.curve_to(15, 103, -15, 103, -29, 98); c.curve_to(-28, 80, -23, 55, -22, 30); c.curve_to(-20, 18, -15, 8, 0, 6); c.close_path(); fill_stroke(c, K, 2.8)
    c.new_path(); c.move_to(-13, 14); c.curve_to(-13, -2, 13, -2, 13, 14); c.curve_to(10, 26, -10, 26, -13, 14); c.close_path(); fill_stroke(c, D, 2.6); oval(c, 0, 13, 7, 6); fillc(c, mix(K, INK, .55)); line(c, [(0, 24), (0, 98)], 1.6, INK, .8); [(c.arc(4, 36 + i * 14, 1.8, 0, 2 * math.pi), fillc(c, INK)) for i in range(4)]; rr(c, -20, 62, 13, 12, 2); c.set_source_rgba(*INK, .7); c.set_line_width(1.6); c.stroke(); rr(c, 9, 62, 13, 12, 2); c.stroke(); line(c, [(-16, 30), (-19, 90)], 1.8, (1, 1, 1), .4); c.restore()
STEPS = (('1', 'READY', '3FBF7F'), ('2', 'SET', 'F2B32B'), ('3', 'GO', 'E8354A'))
def bootpic(c, x, y, s, col=INK): c.save(); c.translate(x, y); c.scale(s, s); c.new_path(); c.move_to(-.42, -.6); c.line_to(.02, -.6); c.line_to(.05, .05); c.curve_to(.3, .1, .62, .18, .62, .52); c.line_to(-.42, .52); c.close_path(); fillc(c, col); c.restore()
def packpic(c, x, y, s, col=INK): c.save(); c.translate(x, y); c.scale(s, s); rr(c, -.42, -.42, .84, 1.0, .2); fillc(c, col); c.new_path(); c.arc(0, -.42, .2, math.pi, 2 * math.pi); c.set_source_rgb(*col); c.set_line_width(.12); c.stroke(); rr(c, -.28, .06, .56, .36, .08); fillc(c, (1, 1, 1), .5); c.restore()
def runpic(c, x, y, s, col=INK, p=0.0):
    c.save(); c.translate(x, y); c.scale(s, s); c.arc(.14, -.58, .17, 0, 2 * math.pi); fillc(c, col); w = .17; line(c, [(.04, -.32), (-.10, .10)], .24, col); line(c, [(.04, -.28), (.34, -.12), (.52, -.30)], w * .8, col); line(c, [(.0, -.28), (-.32, -.22), (-.40, .02)], w * .8, col); line(c, [(-.10, .10), (.26, .22), (.20, .60)], w, col); line(c, [(-.10, .10), (-.30, .38), (-.62, .34)], w, col); c.restore()
def poster(c, x, y, w, go=1.0, done=(0, 0), k=1.0, bump=0.0):
    """The evacuation poster. x, y: middle; w: width. go: 0 hides step three (blank paper), done: ticks on steps one and two."""
    h = w * 1.42; c.save(); c.translate(x, y); c.scale(w / 100 * k, w / 100 * k); rr(c, -50, -71, 100, 142, 3); c.set_source_rgba(0, 0, 0, .3); c.save(); c.translate(2, 3); c.fill(); c.restore(); rr(c, -50, -71, 100, 142, 3); fill_stroke(c, PAPER, 2.6); rr(c, -46, -67, 92, 21, 2); fillc(c, INK); text(c, 'FIRE NEARBY?', 0, -51.5, 13.4, PAPER)
    for i, (n, lab, col) in enumerate(STEPS):
        yy = -41 + i * 36.5; z = 1 + (.10 * bump if i == 2 else 0)
        if i == 2 and go < .02: continue
        with Cam(c, z, 0, yy + 16): rr(c, -46, yy, 92, 33, 4); fill_stroke(c, rgb(col), 1.8); c.arc(-34, yy + 16.5, 8.5, 0, 2 * math.pi); fillc(c, PAPER); text(c, n, -34, yy + 21.6, 14.5, INK); (bootpic, packpic, runpic)[i](c, -13, yy + 16.5, 11.5, INK); text(c, lab, 21, yy + (23.2 if i < 2 else 26.5), (15.2, 19, 28)[i], PAPER, stroke=1.6)
        if i < 2 and done[i] > 0: q = out_back(done[i], 2); line(c, [(33, yy + 6), (38, yy + 12), (48, yy - 4)], 5.4 * q, INK); line(c, [(33, yy + 6), (38, yy + 12), (48, yy - 4)], 2.8 * q, rgb('43D17A'))
    for px in (-44, 44): c.arc(px, -65, 2.4, 0, 2 * math.pi); fill_stroke(c, EMBER, 1.2)
    c.restore()
def handmirror(c, x, y, s, rot=0.0, shine=0.0, inside=None, hang=False):
    """A square signal mirror in a wooden frame with a small hole in the middle."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s / 100, s / 100)
    if hang: line(c, [(-22, -50), (0, -78), (22, -50)], 3, INK); c.arc(0, -78, 4.4, 0, 2 * math.pi); fill_stroke(c, rgb('9AA6CF'), 2)
    rr(c, -52, -52, 104, 104, 9); fill_stroke(c, rgb('9C6A54'), 5); rr(c, -42, -42, 84, 84, 4); c.save(); c.clip_preserve(); grad(c, -42, -42, 42, 42, ((0, 'DFF2FF'), (.5, '9CC4E6'), (1, 'C9E4F8'))); c.fill()
    if inside: inside(c)
    poly(c, [(-42, 12), (12, -42), (28, -42), (-42, 28)]); fillc(c, (1, 1, 1), .34); poly(c, [(-20, 42), (42, -20), (42, -10), (-10, 42)]); fillc(c, (1, 1, 1), .22); c.restore(); rr(c, -42, -42, 84, 84, 4); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke(); c.arc(0, 0, 5.4, 0, 2 * math.pi); fill_stroke(c, rgb('3A2E4A'), 2.6)
    if shine > .01: glow(c, 0, 0, 150, (1, 1, .92), .9 * shine); [line(c, [(0, 0), (math.cos(a) * 190 * shine, math.sin(a) * 190 * shine)], 5, (1, 1, .9), .6 * shine) for a in (.3, 1.87, 3.44, 5.01)]
    c.restore()
def cot(c, x, y, w, t=0.0, who=None, col='B8434C', bl='E7B86A', frame='6F7FA8', pillow=1.0, flip=False):
    """A narrow bed seen from the side. x, y: floor at its left end; w: length. who(c, hx, hy, r): draws a head on the pillow."""
    c.save(); c.translate(x, y); (c.translate(w, 0), c.scale(-1, 1)) if flip else None; h = w * .20; lw = w * .012; F = rgb(frame)
    for q in (.05, .95): line(c, [(w * q, -h * 1.05), (w * q, 0)], w * .030, INK); line(c, [(w * q, -h * 1.05), (w * q, 0)], w * .014, F)
    rr(c, 0, -h * 1.35, w, h * .55, w * .02); fill_stroke(c, PAPER, lw)
    if pillow: rr(c, w * .02, -h * 1.85, w * .22, h * .66, w * .05); fill_stroke(c, rgb('E9ECFF'), lw)
    if who: who(c, w * .155, -h * 2.15, w * .085)
    c.new_path(); c.move_to(w * .22, -h * 1.30); c.curve_to(w * .24, -h * (2.35 if who else 1.7), w * .52, -h * (2.45 if who else 1.62), w * .70, -h * (2.05 if who else 1.6)); c.curve_to(w * .86, -h * (2.1 if who else 1.6), w * .99, -h * 1.9, w * 1.0, -h * 1.45); c.line_to(w * 1.0, -h * .55); c.line_to(w * .24, -h * .55); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb(col), lw * 1.1); c.save(); c.new_path(); c.move_to(w * .22, -h * 1.30); c.curve_to(w * .24, -h * (2.35 if who else 1.7), w * .52, -h * (2.45 if who else 1.62), w * .70, -h * (2.05 if who else 1.6)); c.curve_to(w * .86, -h * (2.1 if who else 1.6), w * .99, -h * 1.9, w * 1.0, -h * 1.45); c.line_to(w * 1.0, -h * .55); c.line_to(w * .24, -h * .55); c.close_path(); c.clip()
    [line(c, [(w * q, -h * 3), (w * (q + .02), 0)], w * .028, rgb(bl), .75) for q in (.36, .56, .76, .94)]; [line(c, [(0, -h * q), (w, -h * q)], w * .016, rgb(bl), .55) for q in (1.72, 1.08)]; c.restore(); c.restore()
def lantern_(c, x, y, s, on=1.0, t=0.0):
    """An oil lantern hanging from the ceiling at (x, y)."""
    a = .03 * math.sin(t * 1.1); c.save(); c.translate(x, y); c.rotate(a); line(c, [(0, 0), (0, s * .5)], s * .05, INK); c.translate(0, s * 1.0)
    if on > .02: glow(c, 0, 0, s * 2.6, SUN, .42 * on * flick(t))
    lantern(c, 0, 0, s, on); c.restore()
def incab(c, t, x=1500, y=540, z=1.0, tod='blue', dark=.0, holes=(), view=None, lamp=0.0, hand=0.0, radio='ok', coat=True, tbl=True, st=(1240, 868), bed=None, lan=0.0, actors=None, front=None, warm_=0.0, washcol=None, mirror=True, dx=0, dy=0, rot=0.0, go=True, ticks=(0, 0), vz=.80, vy=545, vx=None, flash_=0.0, sm=0.0, bedon=True, ang=.35, rule=True):
    """Inside the cab. x, y, z: camera. view: dict for valley() outside. dark: how dark the room is; holes: light in it (room coordinates)."""
    hw, hh = W / 2 / z + abs(dx) / z + 2, H / 2 / z + abs(dy) / z + 2; x = min(max(x, hw), CABW - hw); y = min(max(y, hh), 1080 - hh)
    with Look(c, x, y, z, rot, dx, dy):
        half = hw / vz + 4; vx = min(max(1200 + (x - 1500) * .30 if vx is None else vx, half), VW - half) if half < VW / 2 else VW / 2; vz_ = vz if half < VW / 2 else hw / (VW / 2 - 4); top = (y - hh) ; oy = min(vy, 10000)
        c.save(); c.translate(x, 420); c.scale(vz_, vz_); c.translate(-vx, -oy); valley(c, t, tod, **(view or {})); c.restore()
        if flash_ > .01: c.set_source_rgba(.82, .90, 1, .75 * flash_); c.paint()
        c.push_group(); blit(c, cab_base(rule)); [line(c, [(q, WY0 + 26), (q - 60, WY1 - 120)], 9, (1, 1, 1), .10) for q in (980, 1410, 1850, 2480, 2700)]
        poster(c, 636, 420, 222, 1.0 if go else 0, ticks)
        if coat: raincoat(c, 640, 452, 312, t)
        c.arc(640, 458, 9, 0, 2 * math.pi); fill_stroke(c, rgb('9AA6CF'), 5)
        c.rectangle(965, 588, 330, FLOOR - 588); fill_stroke(c, rgb('A06A48'), 9); [(rr(c, 985 + i * 150, 612, 138, 164, 6), c.set_source_rgba(*INK, .28), c.fill(), c.arc(1052 + i * 150 + (52 if i == 0 else -52), 690, 7, 0, 2 * math.pi), fillc(c, SUN)) for i in (0, 1)]
        if radio: radioset(c, 1110, 562, 176, t, 1.0 if radio == 'ok' else 0.0, 1.0 if radio == 'dead' else 0.0)
        if mirror: handmirror(c, 2108, 372, 84, 0, hang=True)
        if bedon: cot(c, 1700, 838, 520, t, bed, frame='8A5A4A')
        if st: stool(c, st[0], st[1], 150)
        siglamp(c, 2572, 842, 430, t, lamp, hand=hand)
        if tbl: finder(c, 1500, 900, 300, t, ang)
        lantern_(c, 1500, 0, 92, lan, t)
        if actors: actors(c)
        if washcol: tint(c, *washcol)
        dim(c, dark, holes)
        if warm_ > .01: warm(c, 1500, 120, 1300, SUN, .55 * warm_ * flick(t))
        if lamp > .01: warm(c, 2572, 520, 620, TC[3], .55 * lamp)
        if flash_ > .01: tint(c, (.75, .86, 1), .30 * flash_)
        if front: front(c)
        g = c.pop_group(); c.set_source(g); c.paint()

# ---------------- the other four, close enough to know them ----------------
def bunting(c, x0, y0, x1, y1, t, n=9, sag=40, s=26):
    f = lambda v: (lerp(x0, x1, v), lerp(y0, y1, v) + sag * 4 * v * (1 - v)); line(c, [f(i / 24) for i in range(25)], 3, INK)
    for i in range(n): v = (i + .5) / n; x, y = f(v); w = 3 * math.sin(t * 3 + i); poly(c, [(x - s * .45, y), (x + s * .45, y), (x + w, y + s)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb(('F0562F', 'FFC23D', '2BB5A8', 'F2578A')[i % 4]), 3)
def laundry(c, x0, y0, x1, y1, t):
    f = lambda v: (lerp(x0, x1, v), lerp(y0, y1, v) + 46 * 4 * v * (1 - v) * .5); line(c, [f(i / 20) for i in range(21)], 3, INK)
    for i, (v, k) in enumerate(((.14, 0), (.34, 1), (.55, 2), (.78, 1))):
        x, y = f(v); c.save(); c.translate(x, y); c.rotate(.10 * math.sin(t * 2 + i * 1.4))
        if k == 0: c.new_path(); c.move_to(-14, 0); c.line_to(-26, 12); c.line_to(-18, 20); c.line_to(-13, 15); c.line_to(-13, 40); c.line_to(13, 40); c.line_to(13, 15); c.line_to(18, 20); c.line_to(26, 12); c.line_to(14, 0); c.close_path(); fill_stroke(c, rgb('E8354A'), 3.4)
        elif k == 1: rr(c, -6, 0, 12, 30, 4); fill_stroke(c, rgb(('FFF6E9', '7CF2B8')[i % 2]), 3.4); rr(c, -6, 22, 20, 11, 5); fill_stroke(c, rgb(('FFF6E9', '7CF2B8')[i % 2]), 3.4)
        else: rr(c, -20, 0, 40, 34, 4); fill_stroke(c, rgb('6FC3F2'), 3.4); [line(c, [(-20, q), (20, q)], 2.4, (1, 1, 1), .8) for q in (10, 20)]
        c.restore()
def flowerbox(c, x, y, w):
    rr(c, x - w / 2, y, w, 15, 3); fill_stroke(c, rgb('9C6A54'), 3.4)
    for i in range(7): xx = x - w / 2 + w * (i + .5) / 7; line(c, [(xx, y), (xx, y - 14)], 3, rgb('3FA06A')); c.arc(xx, y - 17, 5.5, 0, 2 * math.pi); fill_stroke(c, rgb(('FFC23D', 'F2578A')[i % 2]), 2.4)
def otherpeak(c, t, n, tod='blue', fl=0.0, home=1.0, x=960, y=900, s=640, zoom=1.0, cx=960, cy=480, bgx=None, glowing=None, after=None, props=True):
    """Tower n on its mountain, seen through good binoculars. fl: its lamp flashes towards us; home: light in the window. after(c): drawn behind the tower (the fire under tower One)."""
    P = VT[tod]
    with Look(c, cx, cy, zoom):
        c.rectangle(-400, -600, W + 800, 2400); grad(c, 0, 0, 0, 900, [(i / (len(P['sky']) - 1), q) for i, q in enumerate(P['sky'])]); c.fill()
        if P['st'] > 0: c.save(); c.translate(0, -160); stars(c, W, 860, 210, 11 + n, P['st']); c.restore()
        R = random.Random(n * 7); hz = rgb(P['sky'][-1])
        for base, h_, k, sd in ((820, 170, .45, n), (900, 130, .15, n + 5)):
            RR = random.Random(sd); xx = -40; pts = [(-40, 1200), (-40, base)]
            while xx < W + 80: w = RR.uniform(170, 330); pts += [(xx + w * .5, base - RR.uniform(.3, 1) * h_), (xx + w, base - RR.uniform(0, .3) * h_)]; xx += w
            poly(c, pts + [(W + 90, 1200)]); fillc(c, mix(rgb(P['far']), hz, k))
        w = {1: 330, 2: 230, 4: 220, 5: 560}[n]
        if after: after(c)
        summit(c, x, y, w, tod, n * 3 + 1, True, 480); ts = s * {1: 1.0, 2: .96, 4: 1.0, 5: 1.10}[n]
        if n == 2: c.save(); c.translate(x, y); c.rotate(.030); c.translate(-x, -y)
        tower(c, x, y + 5, ts, t, tod, lit=home * .85, fl=fl, n=n, rod=n != 2)
        if props:
            if n == 1: flowerbox(c, x, y - ts * .714, ts * .26)
            if n == 2: laundry(c, x + ts * .20, y - ts * .70, x + ts * .72, y - ts * .20, t); line(c, [(x + ts * .72, y - ts * .20), (x + ts * .72, y + 10)], 12, INK); line(c, [(x + ts * .72, y - ts * .20), (x + ts * .72, y + 10)], 6, rgb(woodset(tod)[0]))
            if n == 4: bunting(c, x - ts * .20, y - ts * .725, x + ts * .20, y - ts * .725, t, 8, 26, 24); bunting(c, x - ts * .18, y - ts * .86, x + ts * .18, y - ts * .86, t + 1, 7, 14, 20)
        if n == 2: c.restore()
def cloudbubble(c, x, y, w, h, tail=None, k=1.0, lw=11, col=PAPER):
    """A thought: a puffy cloud with two smaller puffs on the way to the thinker (tail: his place)."""
    with Cam(c, max(.02, k), x, y):
        for ink in (1, 0):
            c.new_path()
            for i in range(11): a = i * 2 * math.pi / 11 + .2; c.new_sub_path(); c.arc(x + math.cos(a) * w * .40, y + math.sin(a) * h * .37, min(w, h) * (.205 if i % 2 else .235) + (lw if ink else 0), 0, 2 * math.pi)
            c.new_sub_path(); c.save(); c.translate(x, y); c.scale(w * .44, h * .42); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*(INK if ink else col)); c.fill()
        if tail:
            ve = min(.92, 1.08 / max(.1, math.hypot((tail[0] - x) / (w * .5), (tail[1] - y) / (h * .5))))
            for v, r in ((ve + .32 * (1 - ve) + .03, .052), (ve + .95 * (1 - ve), .030)): c.arc(lerp(x, tail[0], v), lerp(y, tail[1], v), h * r, 0, 2 * math.pi); fill_stroke(c, col, lw)
# ---- faces ----
def folk(c, x, y, r, skin='E0A67E', hair=None, style='short', beard=None, tache=None, glasses=None, brow=None, mood='smile', look=(0, 0), talk=0.0, blink=0.0, tilt=0.0, old=0.0, wide=1.0, nose=1.0, ears=True, extra=None, cheeks=.5, lit=None, tattoo=False, freckles=False):
    """Somebody's head in the style of the channel. hair: colour; style: short, neat, messy, curls, bob, bald, tuft."""
    S = rgb(skin); D = mix(S, rgb('7A3A2E'), .38); HC = rgb(hair or '4A2F2A'); lw = .10; fs = lambda col, k=1.0: fill_stroke(c, col, lw * k)
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r * wide, r); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if style == 'curls': [(c.arc(math.cos(a) * .98, -.10 + math.sin(a) * .98, .36, 0, 2 * math.pi), fs(HC)) for a in [math.pi * (.98 + i * .173) for i in range(7)]]
    if style == 'bob': c.new_path(); c.move_to(-1.04, .72); c.curve_to(-1.34, -.3, -1.0, -1.24, 0, -1.24); c.curve_to(1.0, -1.24, 1.34, -.3, 1.04, .72); c.curve_to(.7, .86, -.7, .86, -1.04, .72); c.close_path(); fs(HC)
    if ears: [(c.arc(k * .97, .12, .19, 0, 2 * math.pi), fs(S, .85)) for k in (-1, 1)]
    c.new_path(); c.move_to(-.94, -.22); c.curve_to(-1.0, .55, -.58, 1.02, 0, 1.02); c.curve_to(.58, 1.02, 1.0, .55, .94, -.22); c.curve_to(.86, -1.02, -.86, -1.02, -.94, -.22); c.close_path(); fs(S)
    if beard == 'big': c.new_path(); c.move_to(-.96, .02); c.curve_to(-1.22, .95, -.7, 1.72, 0, 1.76); c.curve_to(.7, 1.72, 1.22, .95, .96, .02); c.curve_to(.80, .30, .56, .40, .32, .44); c.curve_to(.16, .32, -.16, .32, -.32, .44); c.curve_to(-.56, .40, -.80, .30, -.96, .02); c.close_path(); fs(HC); [line(c, [(q, 1.0), (q * .9, 1.42)], .045, INK, .35) for q in (-.42, -.16, .12, .40)]
    if style in ('short', 'neat', 'messy'):
        c.new_path(); c.move_to(-1.0, -.10); c.curve_to(-1.12, -.9, -.6, -1.24, 0, -1.22); c.curve_to(.6, -1.24, 1.12, -.9, 1.0, -.10)
        if style == 'neat': c.curve_to(.92, -.52, .5, -.62, -.30, -.66); c.curve_to(-.62, -.62, -.92, -.46, -1.0, -.10)
        elif style == 'messy': [c.line_to(q, w) for q, w in ((.80, -.52), (.62, -.30), (.42, -.62), (.16, -.34), (-.06, -.66), (-.34, -.36), (-.52, -.66), (-.80, -.36))]
        else: c.curve_to(.80, -.60, .4, -.72, 0, -.70); c.curve_to(-.4, -.72, -.80, -.60, -1.0, -.10)
        c.close_path(); fs(HC)
        if style == 'messy': [(poly(c, [(q - .15, -1.06), (q + .04 * k, -1.50 + abs(q) * .2), (q + .17, -1.04)]), fs(HC, .9)) for q, k in ((-.55, -3), (-.15, 2), (.28, 4), (.62, 6))]; c.rectangle(-.72, -1.12, 1.44, .2); fillc(c, HC)
        if style == 'neat': line(c, [(-.30, -.68), (-.42, -1.14)], .05, INK, .6)
    if style == 'curls': [(c.arc(math.cos(a) * .72, -.36 + math.sin(a) * .62, .30, 0, 2 * math.pi), fs(HC, .9)) for a in [math.pi * (1.04 + i * .184) for i in range(6)]]
    if style == 'bob': c.new_path(); c.move_to(-.98, -.02); c.curve_to(-1.02, -.95, -.5, -1.12, .1, -1.12); c.curve_to(.7, -1.10, 1.04, -.8, .98, -.02); c.curve_to(.88, -.45, .55, -.72, .30, -.76); c.curve_to(-.1, -.45, -.65, -.40, -.98, -.02); c.close_path(); fs(HC)
    if tattoo: c.new_path(); c.move_to(.52, -.62); c.curve_to(.72, -.82, .88, -.60, .70, -.44); c.curve_to(.58, -.36, .50, -.48, .62, -.54); c.set_source_rgb(*rgb('3E5AA0')); c.set_line_width(.06); c.stroke(); poly(c, [(-.70, -.62), (-.56, -.80), (-.50, -.58), (-.66, -.44)]); c.set_source_rgb(*rgb('3E5AA0')); c.set_line_width(.055); c.stroke()
    lx, ly = look[0] * .11, look[1] * .09
    for k in (-1, 1):
        if cheeks: oval(c, k * .60 + lx * .5, .38, .15, .10); fillc(c, 'F08A72', cheeks)
        px, py = k * .37 + lx, .02 + ly; c.set_source_rgb(*INK)
        if blink > .5 or mood == 'happy': c.new_path(); c.arc(px, py + .07, .13, math.pi * 1.12, math.pi * 1.88); c.set_line_width(lw * .85); c.stroke()
        else: oval(c, px, py, .09, .12); fillc(c, INK); c.arc(px + .03, py - .045, .033, 0, 2 * math.pi); fillc(c, (1, 1, 1))
        b = {'smile': .02, 'happy': .05, 'stern': -.09, 'shy': .09}.get(mood, 0); line(c, [(px - k * .16, py - .25 + b), (px + k * .16, py - .25 - b)], lw * (.85 if brow is None else brow), mix(HC, INK, .35))
        if old: [line(c, [(k * .64 + lx, .04 + j * .08), (k * .80 + lx, .00 + j * .12)], .032, D, old) for j in (0, 1, 2)]; line(c, [(k * .24 + lx, .14), (k * .46 + lx, .19)], .03, D, old)
        if glasses:
            g = glasses; c.new_path(); (rr(c, px - .25 * g, py - .21 * g, .50 * g, .42 * g, .18 * g)); c.set_source_rgba(1, 1, 1, .26); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(.075); c.stroke(); line(c, [(px + k * .25 * g, py - .03), (k * .95, .02)], .06, INK)
    if glasses: line(c, [(-.12 + lx, .0 + ly), (.12 + lx, .0 + ly)], .07, INK)
    c.new_path(); c.move_to(lx * 1.3 - .03, .08 + ly); c.curve_to(lx * 1.3 + .17 * nose, .27, lx * 1.3 + .13 * nose, .40, lx * 1.3 - .07, .36); c.set_source_rgb(*D); c.set_line_width(lw * .85); c.stroke(); my = .62 + ly
    if freckles: [(c.arc(q, w, .028, 0, 2 * math.pi), fillc(c, D)) for q, w in ((-.62, .22), (-.50, .30), (-.70, .33), (.62, .22), (.50, .30), (.70, .33))]
    if talk > .08: oval(c, lx, my, .17, .04 + .13 * min(1, talk)); fillc(c, mix(INK, EMBER, .3)); c.set_source_rgb(*INK); c.set_line_width(lw * .5); c.stroke()
    elif mood == 'stern': line(c, [(lx - .20, my), (lx + .20, my)], lw * .85, INK)
    elif mood == 'chew': oval(c, lx + .26, my - .04, .20, .17); fillc(c, S); oval(c, lx + .02, my + .02, .13, .07); fillc(c, INK)
    else: c.new_path(); w = .28 if mood == 'happy' else .20; c.arc(lx, my - .15, w, math.pi * .18, math.pi * .82); c.set_source_rgb(*INK); c.set_line_width(lw * .85); c.stroke()
    if old: [(c.new_path(), c.arc(k * .30 + lx, my - .06, .13, *((-.5, .7) if k > 0 else (math.pi - .7, math.pi + .5))), c.set_source_rgba(*D, old), c.set_line_width(.034), c.stroke()) for k in (-1, 1)]
    if tache == 'curl': [(c.new_path(), c.move_to(lx, .46), c.curve_to(k * .22 + lx, .40, k * .44, .60, k * .62, .42), c.curve_to(k * .72, .30, k * .58, .24, k * .54, .33), c.set_source_rgb(*mix(HC, INK, .3)), c.set_line_width(.10), c.stroke()) for k in (-1, 1)]
    if extra: extra(c)
    c.restore()
def torso(c, x, y, r, col, w=1.36, lw=None, neck=True, skin='E0A67E', deco=None):
    """Shoulders and chest under a head at (x, y)."""
    lw = lw or r * .11; path = lambda: (c.new_path(), c.move_to(x - r * w, y + r * 9), c.curve_to(x - r * (w + .06), y + r * 1.9, x - r * (w - .26), y + r * 1.22, x, y + r * 1.06), c.curve_to(x + r * (w - .26), y + r * 1.22, x + r * (w + .06), y + r * 1.9, x + r * w, y + r * 9), c.close_path())
    if neck: c.rectangle(x - r * .34, y + r * .7, r * .68, r * .7); fill_stroke(c, mix(rgb(skin), rgb('7A3A2E'), .16), lw * .8)
    path(); fill_stroke(c, rgb(col), lw); c.save(); path(); c.clip()
    if deco: deco(c)
    c.restore()
def torch3(c, x, y, s, rot=0.0, on=0.0, col=None):
    """A flashlight in a mitten or a hand; rot 0 points up."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s / 100, s / 100); col = col or TC[3]
    if on > .01: glow(c, 0, -52, 85, mix(col, (1, 1, 1), .3), .9 * on)
    rr(c, -13, -20, 26, 78, 8); fill_stroke(c, rgb('E8354A'), 6); poly(c, [(-13, -18), (13, -18), (24, -46), (-24, -46)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('9AA6CF'), 6); oval(c, 0, -48, 24, 7); fill_stroke(c, mix(rgb('55608F'), mix(col, (1, 1, 1), .6), max(on, .15)), 5); rr(c, -5, 0, 10, 16, 4); fillc(c, PAPER); c.restore()
IMAG = {}      # how he pictures them, and how they are: {who: draw(c, x, y, r, t, real, **k)}
def person_(c, who, real, x, y, r, t=0.0, **k):
    """One, Two, Four or Five, from the chest up. real False: the way he pictures them from their blinking."""
    if who == 1 and not real:
        torso(c, x, y, r, '5B6FA8', 1.12, skin='F0C8A4', deco=lambda c: (poly(c, [(x - r * .5, y + r * 1.0), (x, y + r * 2.2), (x + r * .5, y + r * 1.0)]), fillc(c, PAPER))); [(poly(c, [(x, y + r * 1.32), (x + s * r * .34, y + r * 1.14), (x + s * r * .34, y + r * 1.52)]), fill_stroke(c, rgb('E8354A'), r * .08)) for s in (-1, 1)]
        folk(c, x, y, r, 'F0C8A4', 'B9BFD4', 'neat', glasses=1.0, mood=k.pop('mood', 'stern'), old=.6, wide=.90, **k); c.save(); c.translate(x + r * 1.35, y + r * .9); c.rotate(.10); rr(c, -r * .16, -r * 1.9, r * .32, r * 3.2, r * .04); fill_stroke(c, SUN, r * .09); [line(c, [(-r * .16, -r * 1.7 + i * r * .22), (-r * .02 if i % 2 else r * .06, -r * 1.7 + i * r * .22)], r * .05, INK) for i in range(14)]; c.arc(-r * .02, r * .75, r * .30, 0, 2 * math.pi); fill_stroke(c, rgb('F0C8A4'), r * .10); c.restore()
    elif who == 1:
        torso(c, x, y, r, '2A2A3A', 1.95, skin='D79A72', deco=lambda c: (poly(c, [(x - r * .62, y + r), (x, y + r * 3.4), (x + r * .62, y + r)]), fillc(c, PAPER))); folk(c, x, y, r, 'D79A72', '4A3230', 'bald', beard='big', mood=k.pop('mood', 'smile'), brow=1.6, tattoo=True, wide=1.10, **k); c.new_path(); c.move_to(x - r * 1.12, y - r * .42); c.curve_to(x - r * 1.05, y - r * 1.28, x + r * 1.05, y - r * 1.28, x + r * 1.12, y - r * .42); c.curve_to(x + r * .5, y - r * .66, x - r * .5, y - r * .66, x - r * 1.12, y - r * .42); c.close_path(); fill_stroke(c, rgb('E8354A'), r * .10); [(c.arc(x + r * q, y - r * w, r * .06, 0, 2 * math.pi), fillc(c, PAPER)) for q, w in ((-.6, .80), (-.2, .95), (.2, .82), (.6, .90), (0, .66))]
    elif who == 2 and not real:
        torso(c, x, y, r, '3FA06A', 1.22, skin='E8B890'); folk(c, x, y, r, 'E8B890', 'C9722E', 'messy', mood=k.pop('mood', 'chew'), **k); c.save(); c.translate(x + r * 1.0, y + r * 1.05); c.rotate(-.35 + .06 * math.sin(t * 6)); [(rr(c, -r * .85, q * r, r * 1.7, h * r, r * .16), fill_stroke(c, rgb(col), r * .09)) for q, h, col in ((-.50, .34, 'E7B86A'), (-.20, .15, '5CC46A'), (-.07, .16, 'E8354A'), (.07, .13, 'FFD85A'), (.19, .32, 'E7B86A'))]; [(c.arc(-r * .85, q * r, r * .20, 0, 2 * math.pi), fillc(c, '3E5A3A', 0)) for q in ()]; c.restore()
    elif who == 2:
        torso(c, x, y, r, '4B5FA8', 1.16, skin='C98A66', deco=lambda c: (poly(c, [(x - r * .46, y + r), (x, y + r * 2.0), (x + r * .46, y + r)]), fillc(c, PAPER))); folk(c, x, y, r, 'C98A66', 'DDE1EE', 'bob', mood=k.pop('mood', 'smile'), old=.7, cheeks=.4, **k); [(c.arc(x + math.sin(a) * r * .62, y + r * .98 + math.cos(a) * r * .34, r * .085, 0, 2 * math.pi), fill_stroke(c, PAPER, r * .045)) for a in [-1.35 + i * .27 for i in range(11)]]; [(c.arc(x + s * r * .98, y + r * .42, r * .09, 0, 2 * math.pi), fill_stroke(c, PAPER, r * .045)) for s in (-1, 1)]
    elif who == 4 and not real:
        c.new_path(); c.move_to(x - r * .7, y + r * .95); c.curve_to(x - r * 2.6, y + r * 1.4, x - r * 2.5 + 8 * math.sin(t * 3), y + r * 3, x - r * 2.3, y + r * 6); c.line_to(x + r * 2.3, y + r * 6); c.curve_to(x + r * 2.5, y + r * 3, x + r * 2.6 + 8 * math.sin(t * 3), y + r * 1.4, x + r * .7, y + r * .95); c.close_path(); fill_stroke(c, rgb('C9305E'), r * .11); torso(c, x, y, r, '2A2A4A', 1.0, skin='E8B890', deco=lambda c: (poly(c, [(x - r * .4, y + r), (x, y + r * 2.4), (x + r * .4, y + r)]), fillc(c, PAPER)))
        folk(c, x, y, r, 'E8B890', '2A2030', 'neat', tache='curl', mood=k.pop('mood', 'smile'), wide=.92, **k); c.save(); c.translate(x, y - r * .72); c.rotate(-.12); rr(c, -r * .66, -r * 1.5, r * 1.32, r * 1.42, r * .08); fill_stroke(c, rgb('2A2A4A'), r * .10); c.rectangle(-r * .64, -r * .42, r * 1.28, r * .24); fillc(c, 'C9305E'); oval(c, 0, -r * .10, r * 1.12, r * .17); fill_stroke(c, rgb('2A2A4A'), r * .10); c.restore()
    elif who == 4:
        torso(c, x, y, r, '8A6FC0', 1.14, skin='8A5A44'); c.new_path(); c.move_to(x - r * 1.12, y + r * .2); c.curve_to(x - r * 1.35, y + r * 1.5, x + r * 1.35, y + r * 1.5, x + r * 1.12, y + r * .2); c.curve_to(x + r * .9, y + r * 1.12, x - r * .9, y + r * 1.12, x - r * 1.12, y + r * .2); c.close_path(); fill_stroke(c, mix(rgb('8A6FC0'), INK, .2), r * .10); folk(c, x, y, r, '8A5A44', '221A22', 'curls', glasses=1.16, mood=k.pop('mood', 'shy'), wide=.94, **k); [(line(c, [(x + s * r * .26, y + r * 1.16), (x + s * r * .30, y + r * 2.1)], r * .10, PAPER)) for s in (-1, 1)]
    elif who == 5 and not real:
        torso(c, x, y, r, 'C9302C', 2.55, skin='D79A72', deco=lambda c: ([(c.rectangle(x - r * 3 + i * r * .85, y, r * .30, r * 10), fillc(c, INK, .34)) for i in range(8)], [(c.rectangle(x - r * 3, y + r * (1.3 + i * .85), r * 6, r * .30), fillc(c, INK, .34)) for i in range(8)])); folk(c, x, y, r, 'D79A72', '6B3A22', 'short', beard='big', mood=k.pop('mood', 'stern'), brow=2.0, wide=1.16, nose=1.3, **k)
    else:
        torso(c, x, y, r, '4E7A55', 1.30, skin='EFC2A0', deco=lambda c: line(c, [(x, y + r * 1.2), (x, y + r * 9)], r * .07, INK)); poly(c, [(x - r * .72, y + r * .98), (x - r * .08, y + r * 1.22), (x - r * .52, y + r * 1.86), (x - r * 1.0, y + r * 1.34)]); fill_stroke(c, rgb('6E9A70'), r * .09); poly(c, [(x + r * .72, y + r * .98), (x + r * .08, y + r * 1.22), (x + r * .52, y + r * 1.86), (x + r * 1.0, y + r * 1.34)]); fill_stroke(c, rgb('6E9A70'), r * .09)
        c.arc(x + r * .72, y + r * 2.25, r * .27, 0, 2 * math.pi); fill_stroke(c, SUN, r * .08); text(c, '5', x + r * .72, y + r * 2.38, r * .40, INK); k.setdefault('mood', 'smile'); folk(c, x, y, r, 'EFC2A0', 'F4F4FF', 'curls', glasses=1.22, old=1.0, wide=.96, nose=1.1, **k)


# ---------------- him behind the lamp, seen from outside through the window ----------------
def outlook(c, t, on=0.0, col=None, mood='calm', look=(.3, 0), tod='blue', room=.55, z=1.0, cx=960, cy=540, grime=0.0, rain_=0.0, lampx=1240, hx=640, hy=470, r=205, talk=0.0, blink=0.0, tilt=0.0, spark=None, hand=0.0, lampon=True, over=None, mask=None, ref=None, dim_=.0, pack=False, wet=0.0, extra=None):
    """The camera hangs in the night in front of his window. on: his own lamp shines into our face; ref: (colour, strength) of somebody else's light on his face."""
    col = col or TC[3]; w0, w1, w2 = (rgb(q) for q in woodset(tod))
    with Look(c, cx, cy, z):
        wl = mix(rgb('2A1B3E'), rgb('A85A32'), room); c.rectangle(-300, -300, W + 600, H + 600); c.set_source_rgb(*wl); c.fill(); glow(c, 420, 120, 1000, SUN, .55 * room)
        for i in range(8): line(c, [(-300, 40 + i * 140), (W + 300, 40 + i * 140)], 6, INK, .30)
        rr(c, 130, 80, 250, 300, 8); fill_stroke(c, mix(wl, INK, .25), 8)       # the far window of the room
        rr(c, 146, 96, 218, 268, 4); fillc(c, VT[tod]['sky'][2], .8); line(c, [(255, 96), (255, 364)], 8, mix(wl, INK, .5))
        hands = ((-1.25, 3.0), (2.0 - .10 * hand, 1.60 + .22 * hand))
        bust(c, hx, hy, r, t, hands=hands, bends=(1, -1), pack=pack, mood=mood, look=look, talk=talk, blink=blink, tilt=tilt, halo=False, spark=spark)
        if mask: mask(c, hx, hy, r)
        if ref and ref[1] > .01: c.save(); c.rectangle(hx - r * 2, hy - r * .30, r * 4, r * 2); c.clip(); c.arc(hx, hy, r * 1.0, 0, 2 * math.pi); c.clip(); g = cairo.RadialGradient(hx + r * .9, hy - r * .2, 0, hx + r * .9, hy - r * .2, r * 2.0); g.add_color_stop_rgba(0, *ref[0], .75 * ref[1]); g.add_color_stop_rgba(1, *ref[0], 0); c.set_source(g); c.paint(); c.restore()
        if lampon:
            if on > .01: glow(c, lampx, 640, 900, col, .50 * on); glow(c, lampx, 640, 460, mix(col, (1, 1, 1), .4), .75 * on)
            line(c, [(lampx, 880), (lampx, 1300)], 60, INK); line(c, [(lampx, 880), (lampx, 1300)], 36, rgb('6F7FA8')); c.new_path(); c.arc(lampx, 640, 246, .3, math.pi - .3); c.set_source_rgb(*INK); c.set_line_width(48); c.stroke_preserve(); c.set_source_rgb(*rgb('6F7FA8')); c.set_line_width(26); c.stroke()
            c.arc(lampx, 640, 222, 0, 2 * math.pi); fill_stroke(c, rgb('D9A441'), 20); c.arc(lampx, 640, 178, 0, 2 * math.pi); fill_stroke(c, mix(rgb('3A4478'), mix(col, (1, 1, 1), .72), on), 14); c.save(); c.arc(lampx, 640, 172, 0, 2 * math.pi); c.clip()
            for i in range(7): yy = 640 - 150 + i * 50; h = lerp(40, 7, on); c.rectangle(lampx - 200, yy - h / 2, 400, h); fillc(c, mix(rgb('8A6A3A'), rgb('C98F3A'), on * .6)); line(c, [(lampx - 200, yy + h / 2), (lampx + 200, yy + h / 2)], 4, INK, .7)
            c.restore(); c.arc(lampx - 70, 570, 34, 0, 2 * math.pi); fillc(c, (1, 1, 1), .30); [(c.arc(lampx + math.cos(a) * 200, 640 + math.sin(a) * 200, 8, 0, 2 * math.pi), fillc(c, INK)) for a in [i * math.pi / 6 + .2 for i in range(12)]]
            hh = (hx + hands[1][0] * r, hy + hands[1][1] * r); line(c, [(lampx - 214, 610), hh], 26, INK); line(c, [(lampx - 214, 610), hh], 13, rgb('9AA6CF')); c.arc(*hh, r * .29, 0, 2 * math.pi); fill_stroke(c, EMBER, r * .10)
        if extra: extra(c)
        if dim_ > .01: night(c, dim_, ((lampx, 640, 700, .9, on),) if on > .05 else ((hx, hy, 520, .9, .55 * (ref[1] if ref else 0)),))
        # the glass and the frame
        for q in (300, 860, 1480): poly(c, [(q, -100), (q + 90, -100), (q - 330, H + 100), (q - 420, H + 100)]); fillc(c, (1, 1, 1), .055)
        if grime > .01: g = cairo.LinearGradient(0, 1080, 0, 300); g.add_color_stop_rgba(0, .55, .38, .30, .60 * grime); g.add_color_stop_rgba(1, .55, .38, .30, .05 * grime); c.set_source(g); c.paint()
        for x0, y0, x1, y1 in ((-300, -300, 74, H + 300), (W - 74, -300, W + 300, H + 300), (-300, -300, W + 300, 62), (-300, 1006, W + 300, H + 300)): c.rectangle(x0, y0, x1 - x0, y1 - y0); fillc(c, w0)
        rr(c, 74, 62, W - 148, 944, 6); c.set_source_rgb(*INK); c.set_line_width(15); c.stroke(); line(c, [(74, 1020), (W - 74, 1020)], 8, w2, .8); [line(c, [(q, -300), (q, 1400)], 6, INK, .35) for q in (18, W - 18)]
        if over: over(c)

# ---------------- weather ----------------
def bolt(c, x0, y0, x1, y1, seed=1, w=13, a=1.0, br=3, wob=.16):
    """Lightning: a white core in a blue glow, with side branches."""
    if a < .01: return
    R = random.Random(seed); pts = [(x0, y0), (x1, y1)]
    for d in range(5): pts = sum(([p, ((p[0] + q[0]) / 2 + R.uniform(-1, 1) * math.hypot(q[0] - p[0], q[1] - p[1]) * wob, (p[1] + q[1]) / 2 + R.uniform(-.3, .3) * math.hypot(q[0] - p[0], q[1] - p[1]) * wob)] for p, q in zip(pts, pts[1:])), []) + [pts[-1]]
    for lw, col, al in ((w * 7, '7FB8FF', .16), (w * 3.4, '9FD0FF', .34), (w * 1.7, 'C8E8FF', .8), (w, 'FFFFFF', 1)): line(c, pts, lw, rgb(col), al * a)
    for i in range(br): k = R.randrange(5, len(pts) - 6); p = pts[k]; L_ = math.hypot(x1 - x0, y1 - y0) * R.uniform(.12, .26); an = math.atan2(y1 - y0, x1 - x0) + R.choice((-1, 1)) * R.uniform(.45, .9); bolt(c, p[0], p[1], p[0] + math.cos(an) * L_, p[1] + math.sin(an) * L_, seed * 7 + i, w * .5, a, 0, wob)
def rain3(c, t, a=1.0, slant=.16, n=150, speed=2600, L_=70, w=3.2, W_=W, H_=H):
    R = random.Random(5); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n): x = R.uniform(-200, W_ + 200); y0 = R.uniform(0, H_ + 200); k = R.uniform(.6, 1.2); y = (y0 + t * speed * k) % (H_ + 260) - 130; xx = x - (y * slant); line(c, [(xx, y), (xx - L_ * slant * k, y + L_ * k)], w * k, (.80, .89, 1), .34 * a * k)
def cumulo(c, x, y, s, t=0.0, grow=1.0, cols=('FFF4E2', 'B9C4DE', '6B7AA6'), seed=1, anvil=0.0):
    """A thundercloud that boils upward. x, y: middle of its flat base; s: width; grow: 0..1.3, how tall; anvil: how far its top spreads."""
    R = random.Random(seed); B = []; top = s * 1.05 * grow
    for i in range(15): v = i / 14; w = (.46 - .22 * v ** 1.4) * s; [B.append((x + sg * w * R.uniform(.80, 1.05), y - v * top, s * R.uniform(.10, .165) * (1.1 - .3 * v), v, R.uniform(0, 6))) for sg in (-1, 1)]
    for i in range(9): v = R.uniform(.45, .95); B.append((x + R.uniform(-.3, .3) * s * (1 - .5 * v), y - v * top, s * R.uniform(.13, .18), v * .55, R.uniform(0, 6)))
    if anvil > 0: B += [(x + q * s * .92 * anvil, y - top * (1.0 + .05 * math.sin(q * 9)), s * (.115 - .045 * abs(q)) * min(1, anvil * 2), 1.0, q * 9) for q in [i / 9 - 1 for i in range(19)]]
    def union(q, dx=0.0, dy=0.0, lo=0.0):
        c.new_path()
        for bx, by, r, v, p in B:
            if v >= lo: c.new_sub_path(); c.arc(bx + dx * r, by + dy * r, r * q * (1 + .07 * math.sin(t * 1.3 + p)), 0, 2 * math.pi)
        c.new_sub_path(); poly_ = [(x - s * .40, y), (x - s * .22, y - top * .95), (x + s * .22, y - top * .95), (x + s * .40, y)]; c.move_to(*poly_[0]); [c.line_to(*q_) for q_ in poly_[1:]]; c.close_path()
    c.save(); c.rectangle(x - s * 1.6, y - s * 3, s * 3.2, s * 3); c.clip(); union(1.0); grad(c, 0, y - top, 0, y, ((0, cols[1]), (.55, mix(rgb(cols[1]), rgb(cols[2]), .5)), (1, cols[2]))); c.fill_preserve(); c.save(); c.clip()
    for bx, by, r, v, p in sorted(B, key=lambda b: -b[1]):      # every puff gets its lit shoulder
        q = r * .80 * (1 + .07 * math.sin(t * 1.3 + p)); g = cairo.RadialGradient(bx - r * .28, by - r * .34, 0, bx - r * .28, by - r * .34, q); k = .35 + .65 * v; hi = rgb(cols[0]); g.add_color_stop_rgba(0, *hi, .95 * k); g.add_color_stop_rgba(.72, *hi, .80 * k); g.add_color_stop_rgba(1, *hi, 0); c.set_source(g); c.arc(bx - r * .28, by - r * .34, q, 0, 2 * math.pi); c.fill()
    c.restore(); c.restore()
def waterdog(c, x, y, s, t=0.0, a=1.0, i=0, wag=1.0, dark=0.0, num=None, pop_=0.0, face=1):
    """A scrap of fog over the trees that looks a lot like a dog. x, y: where it leaves the forest; s: height. dark: this one is smoke."""
    if a < .01: return
    c.push_group(); c.save(); c.translate(x, y); c.scale(face * s / 100, s / 100); b = 2.2 * math.sin(t * 1.5 + i); w = .45 * math.sin(t * 7 + i) * wag; hi = mix(rgb('FFFFFF'), rgb('8A8490'), dark); lo = mix(rgb('D5E6EE'), rgb('5E5866'), dark)
    def blobs(q, col, ox=0, oy=0):
        c.new_path()
        for bx, by, r in ((-18, -14, 17), (4, -10, 18), (22, -14, 16), (-22, -30, 15), (-4, -30, 17), (18, -32, 15), (24, -50, 13), (26, -64, 14), (36, -60, 11), (46, -57, 7)): c.new_sub_path(); c.arc(bx + b * (-by / 60) + ox, by + oy, r * q, 0, 2 * math.pi)
        fillc(c, col)
    tail = [(-32 + b * .4, -36), (-44, -50), (-50 + 16 * w, -68), (-44 + 26 * w, -84)]; c.new_path(); c.move_to(*tail[0]); c.curve_to(*tail[1], *tail[2], *tail[3]); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*lo); c.set_line_width(14); c.stroke(); c.new_path(); c.move_to(*tail[0]); c.curve_to(*tail[1], *tail[2], *tail[3]); c.set_source_rgb(*hi); c.set_line_width(9); c.stroke()
    for ex, r0 in ((17, -.25), (33, .30)): c.save(); c.translate(ex + b, -74); c.rotate(r0 + .12 * math.sin(t * 5 + i)); c.scale(.62, 1); c.arc(0, -7, 11, 0, 2 * math.pi); c.restore(); fillc(c, lo)
    blobs(1.0, lo); blobs(.80, hi, -2, -3)
    if dark < .5: c.arc(29 + b, -66, 2.6, 0, 2 * math.pi); fillc(c, INK, .75); c.arc(52 + b, -58, 3.2, 0, 2 * math.pi); fillc(c, INK, .75); c.new_path(); c.arc(42 + b, -54, 6, .3, 1.7); c.set_source_rgba(*INK, .6); c.set_line_width(1.8); c.stroke()
    g = cairo.LinearGradient(0, -34, 0, 8); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 1); c.set_operator(cairo.OPERATOR_DEST_OUT); c.set_source(g); c.rectangle(-90, -34, 180, 70); c.fill(); c.set_operator(cairo.OPERATOR_OVER); c.restore(); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a * (.92 - .1 * dark))
    if num is not None and pop_ > 0: c.arc(x - face * s * .42, y - s * 1.02, s * .20 * min(1.2, pop_), 0, 2 * math.pi); fill_stroke(c, SUN, s * .035); text(c, str(num), x - face * s * .42, y - s * .94, s * .24 * min(1.2, pop_), INK)
def numeral(n):
    """The digits of the chapter cards as strokes in a box of 1 x 1.6."""
    return {1: [[(.18, .32), (.52, 0), (.52, 1.6)]], 2: [[(.05, .42), (.14, .14), (.42, 0), (.72, .10), (.90, .38), (.78, .72), (.42, 1.10), (.04, 1.60), (.95, 1.60)]], 3: [[(.08, .22), (.36, 0), (.72, .06), (.88, .36), (.72, .66), (.40, .76), (.76, .86), (.95, 1.18), (.78, 1.50), (.40, 1.62), (.05, 1.40)]],
            4: [[(.68, 1.60), (.68, 0), (.02, 1.10), (.98, 1.10)]], 5: [[(.88, 0), (.18, 0), (.10, .68), (.46, .58), (.84, .74), (.94, 1.12), (.76, 1.48), (.38, 1.62), (.04, 1.42)]]}[n]
def along(path, v):
    """The point at share v (0..1) of the length of a polyline."""
    L_ = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(path, path[1:])]; d = clamp(v) * sum(L_)
    for (a, b), l in zip(zip(path, path[1:]), L_):
        if d <= l: k = d / max(1e-6, l); return lerp(a[0], b[0], k), lerp(a[1], b[1], k)
        d -= l
    return path[-1]


# ---------------- paper, map, sight ----------------
MAPT = {1: (330, 300), 2: (700, 205), 3: (840, 850), 4: (1190, 215), 5: (1530, 330)}      # the towers on the hand-drawn map (1800 x 1000)
MLAKE = (930, 560)
MAPC = rgb('5A4636')
def mapsheet(c, t=0.0, ways=(1, 1), k1=1.0, k2=1.0, names=1.0, fold=True, dead=()):
    """The map on the table: 1800 x 1000 with towers, lake, the trail (red, dashed) and the old way (blue, dotted). k1, k2: how much of each way is drawn."""
    def base(c):
        R = random.Random(8); rr(c, 0, 0, 1800, 1000, 10); fillc(c, 'F0DDB4'); [(oval(c, R.uniform(0, 1800), R.uniform(0, 1000), R.uniform(40, 170), R.uniform(30, 120)), fillc(c, 'D9BE8A', .10)) for _ in range(26)]
        for n, (x, y) in MAPT.items():
            for i in range(5): q = [(x + math.cos(a) * (46 + i * 36) * (1.25 + .12 * math.sin(a * 3 + n)), y + math.sin(a) * (34 + i * 27) * (1 + .12 * math.cos(a * 2 + n))) for a in [j * math.pi / 18 for j in range(37)]]; line(c, q, 3, rgb('B08E5C'), .55 - i * .07)
        for _ in range(150): x, y = R.uniform(30, 1770), R.uniform(60, 960); (tpine(c, x, y, R.uniform(18, 30), rgb('8FA86A'), .8) if math.hypot((x - MLAKE[0]) / 1.9, y - MLAKE[1]) > 120 and all(math.hypot(x - a, y - b) > 74 for a, b in MAPT.values()) else None)
        x, y = MLAKE; c.new_path(); c.move_to(x - 210, y - 10); c.curve_to(x - 190, y - 100, x - 20, y - 78, x + 60, y - 92); c.curve_to(x + 190, y - 108, x + 250, y - 30, x + 205, y + 40); c.curve_to(x + 150, y + 112, x - 20, y + 74, x - 90, y + 92); c.curve_to(x - 190, y + 104, x - 236, y + 60, x - 210, y - 10); c.close_path(); fill_stroke(c, rgb('9CCBE6'), 7, MAPC); [line(c, [(x - 70 + i * 34, y - 24 + (i % 3) * 26), (x - 20 + i * 34, y - 24 + (i % 3) * 26)], 4, (1, 1, 1), .8) for i in range(4)]
        if fold: [(c.rectangle(q - 26, 0, 52, 1000), grad(c, q - 26, 0, q + 26, 0, ((0, INK, 0), (.5, INK, .10), (.52, (1, 1, 1), .16), (1, (1, 1, 1), 0))), c.fill()) for q in (450, 900, 1350)]
        rr(c, 0, 0, 1800, 1000, 10); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke()
    blit(c, once(('map', fold), 1800, 1000, base))
    if ways[0] and k1 > 0: p = [(840, 870), (770, 905), (690, 880), (600, 915), (500, 890), (380, 930), (230, 905), (60, 945)]; n = 40; pts = [along(p, i / n * k1) for i in range(n + 1)]; c.set_dash([24, 17]); line(c, pts, 10, rgb('D9372C')); c.set_dash([])
    if ways[1] and k2 > 0: p = [(850, 830), (880, 780), (858, 735), (905, 700), (900, 650)]; n = 24; [(c.arc(*along(p, i / n * k2), 6.5, 0, 2 * math.pi), fillc(c, '2F6FD0')) for i in range(n + 1)]
    for n, (x, y) in MAPT.items():
        minitower(c, x, y + 34, 78, MAPC if n not in dead else rgb('B9A27C')); c.arc(x + 44, y - 26, 24, 0, 2 * math.pi); fill_stroke(c, TC[n] if n not in dead else rgb('D9C49A'), 6, MAPC); text(c, str(n), x + 44, y - 14, 34, INK)
def cutout(c, x, y, r, ring=26):
    """The view through a round sight: everything outside is dark brass."""
    c.save(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.rectangle(-50, -50, W + 100, H + 100); c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgb(*rgb('120E22')); c.fill(); c.restore(); c.new_path(); c.arc(x, y, r + ring / 2, 0, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(ring + 14); c.stroke_preserve(); c.set_source_rgb(*rgb('D9A441')); c.set_line_width(ring - 2); c.stroke()
def degrees_(c, x, y, w, deg, k=1.0, col=PAPER, fov=14.0):
    """The brass scale under the sight; deg stands in the middle."""
    rr(c, x - w / 2, y - 46, w, 92, 20); fill_stroke(c, rgb('E9B84C'), 10); c.save(); rr(c, x - w / 2 + 8, y - 38, w - 16, 76, 14); c.clip(); a = int(deg - fov / 2) - 1
    while a < deg + fov / 2 + 1: xx = x + (a - deg) / fov * w; line(c, [(xx, y - 40), (xx, y - (12 if a % 5 == 0 else 24))], 5, INK); text(c, f'{a % 360}', xx, y + 30, 34, INK) if a % 5 == 0 else None; a += 1
    c.restore(); poly(c, [(x - 16, y - 66), (x + 16, y - 66), (x, y - 32)]); fill_stroke(c, EMBER, 6)
# ---------------- the tree that was hit ----------------
def snag(c, x, y, s, t=0.0, ember=0.0, cut=0.0, lit=1.0, crown=True, scar=1.0):
    """A big old pine with a lightning scar. ember: glow inside; cut: 0..1 the trunk opens like a drawing in a book."""
    B, D = mix(rgb('8A5A4A'), INK, .35 * (1 - lit)), mix(rgb('5E3A38'), INK, .35 * (1 - lit)); G = mix(rgb('2F7A58'), INK, .45 * (1 - lit)); w = s * .075
    def layers(which):
        for i, (yy, ww) in [(i, q) for i, q in enumerate(((.42, .30), (.58, .26), (.74, .20), (.88, .13))) if i in which]: c.new_path(); c.move_to(x - s * ww, y - s * yy); c.curve_to(x - s * ww * .4, y - s * (yy + .05), x - s * .02, y - s * (yy + .13), x, y - s * (yy + .20)); c.curve_to(x + s * .02, y - s * (yy + .13), x + s * ww * .4, y - s * (yy + .05), x + s * ww, y - s * yy); c.curve_to(x + s * ww * .5, y - s * (yy - .035), x - s * ww * .5, y - s * (yy - .035), x - s * ww, y - s * yy); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mix(G, INK, .06 * (i % 2)), s * .010)
    if crown: layers((0,))
    poly(c, [(x - w * 1.5, y), (x - w * .8, y - s * .10), (x - w * .62, y - s * .62), (x + w * .62, y - s * .62), (x + w * .8, y - s * .10), (x + w * 1.5, y)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, B, s * .011); [line(c, [(x + w * q, y - s * a), (x + w * q * .9, y - s * b)], s * .006, D, .8) for q, a, b in ((-.5, .06, .20), (.4, .12, .30), (-.3, .30, .46), (.45, .40, .54))]
    if scar > 0: pts = [(x + w * q, y - s * v) for q, v in ((.05, .60), (-.22, .52), (.24, .44), (-.10, .36), (.30, .27), (-.05, .18), (.22, .10), (.02, .03))]; line(c, pts, s * .020 * scar, mix(D, INK, .4)); line(c, pts, s * .010 * scar, mix(rgb('E9C9A0'), mix(SUN, EMBER, .5), ember))
    if crown: layers((1, 2, 3))
    if cut > .01:
        def hole(): RR = random.Random(4); P = [(x + math.cos(i * math.pi / 8) * w * .52 * cut * RR.uniform(.84, 1.10), y - s * .25 + math.sin(i * math.pi / 8) * s * .150 * cut * RR.uniform(.88, 1.08)) for i in range(16)]; poly(c, P); c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.save(); hole(); c.clip(); c.set_source_rgb(*rgb('2A1420')); c.paint(); f = flick(t); glow(c, x, y - s * .22, s * .20 * ember, rgb('FF6A2A'), .95 * f)
        for i in range(9): a = i * 2.4; q = w * .42 * math.sqrt(i / 9); r = s * .012 * (1 + .3 * math.sin(t * 3 + i)); c.arc(x + math.cos(a) * q, y - s * .215 + math.sin(a) * q * 1.9, r, 0, 2 * math.pi); fillc(c, mix(rgb('8A2A1A'), rgb('FFB14A'), ember * f * (.6 + .4 * math.sin(t * 2 + i))))
        c.restore(); hole(); c.set_source_rgb(*mix(rgb('E9C9A0'), INK, .10)); c.set_line_width(s * .013); c.stroke_preserve(); c.set_source_rgb(*INK); c.set_line_width(s * .004); c.stroke()
# ---------------- masks ----------------
def bandana(c, x, y, r, t=0.0, wet=1.0, col='E8354A'):
    c.save(); c.translate(x, y + r * .13); c.scale(r, r); c.new_path(); c.move_to(-1.0, .10); c.curve_to(-.5, .02, .5, .02, 1.0, .10); c.curve_to(1.02, .5, .7, .95, .10, 1.55 + .03 * math.sin(t * 2)); c.curve_to(-.4, 1.15, -.98, .8, -1.0, .10); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb(col), .105); [(c.arc(q, w, .055, 0, 2 * math.pi), fillc(c, PAPER)) for q, w in ((-.6, .34), (-.2, .30), (.24, .32), (.64, .36), (-.4, .62), (.02, .60), (.44, .64), (-.12, .90), (.26, .92), (.08, 1.20))]
    if wet: [(c.new_path(), c.move_to(q, w + ((t * .5 + i * .37) % 1) * .5 - .12), c.curve_to(q + .09, w + ((t * .5 + i * .37) % 1) * .5 + .02, q - .09, w + ((t * .5 + i * .37) % 1) * .5 + .02, q, w + ((t * .5 + i * .37) % 1) * .5 - .12), fillc(c, '8FD0FF')) for i, (q, w) in enumerate(((-.62, 1.05), (.12, 1.65), (.66, 1.1)))]
    c.restore()
def n95(c, x, y, r, straps=True, flip=False):
    c.save(); c.translate(x, y + r * .12); c.scale(r, r)
    if straps: [line(c, [(s * .55, .28), (s * .98, q)], .07, rgb('F2B32B')) for s in (-1, 1) for q in (-.02, .52)]
    c.new_path(); c.move_to(-.02, .06); c.curve_to(.40, .10, .70, .34, .66, .62); c.curve_to(.58, .92, .24, 1.02, 0, 1.02); c.curve_to(-.24, 1.02, -.58, .92, -.66, .62); c.curve_to(-.70, .34, -.40, .10, -.02, .06); c.close_path(); fill_stroke(c, rgb('F7F7FF'), .10); line(c, [(-.24, .17), (0, .09), (.24, .17)], .06, rgb('9AA6CF')); c.new_path(); c.arc(0, .30, .46, .4, math.pi - .4); c.set_source_rgba(*INK, .30); c.set_line_width(.045); c.stroke(); (c.scale(-1, 1) if flip else None); text(c, 'N95', 0, .74, .24, rgb('6F7FA8')); c.restore()


# ---------------- up the stairs, and the look down ----------------
def stairspot(v, x, y, s):
    """Where somebody stands on the tower's stairs: v 0 (ground) .. 1 (deck). Returns x, y, direction."""
    dk = -.655; i = min(4, int(v * 5)); k = v * 5 - i; sg = 1 if i % 2 == 0 else -1; return x + lerp(sg * -.062, sg * .062, k) * s, y + lerp(dk * i / 5 - .004, dk * (i + 1) / 5, k) * s, sg
def climb(c, t, v, tod='dusk', s=3300, z=1.0, who=None, sky_=None, lead=0.0, **k):
    """The camera follows somebody on the stairs. who(c, x, y, direction): draws him on his step."""
    x, y, sg = stairspot(v, 960, 0, s); P = VT[tod]
    vgrad(c, [(i / (len(P['sky']) - 1), q) for i, q in enumerate(P['sky'])], -1700 + 2100 * v, 900 + 1150 * v)
    if P['st'] > .3: stars(c, W, H, 160, 4, P['st'])
    off = 2100 * v * .42; c.save(); c.translate(0, off); blit(c, valley_base(tod), -240, -420); c.rectangle(-10, 928, W + 20, 1400); fillc(c, P['pn']); c.restore()
    with Look(c, 960, y - 200 + lead, z): tower(c, 960, 0, s, t, tod, **k); (who(c, x, y, sg) if who else None)
def lookdown(c, t, u=0.0, tod='dusk', z=1.0, label=1.0, hands=True, run=None):
    """Straight down from the deck: legs and stairs run together far below, next to the smallest house in the world."""
    P = VT[tod]; W0, W1, W2 = (rgb(q) for q in woodset(tod)); a, b, hi = rockset(tod); c.set_source_rgb(*mix(rgb(P['pn']), rgb(P['pf']), .5)); c.paint(); R = random.Random(2)
    for i in range(170): an = R.uniform(0, 2 * math.pi); d = R.uniform(430, 1250); x, y = 960 + math.cos(an) * d, 520 + math.sin(an) * d * .8; r = R.uniform(26, 56); [(c.arc(x, y, r * q, 0, 2 * math.pi), fillc(c, mix(rgb(P['pn']), rgb(P['pf']), k))) for q, k in ((1, .15), (.68, .55), (.34, .95))]
    oval(c, 960, 520, 430, 330); fillc(c, a); [(oval(c, 960 + R.uniform(-330, 330), 520 + R.uniform(-250, 250), R.uniform(20, 70), R.uniform(12, 40)), fillc(c, R.choice((b, hi)), .5)) for _ in range(26)]
    with Cam(c, 1 + .03 * math.sin(t * .8), 960, 520):
        hx, hy = 1200, 640; rr(c, hx - 30, hy - 26, 60, 52, 5); c.set_source_rgba(0, 0, 0, .3); c.save(); c.translate(10, 12); c.fill(); c.restore(); rr(c, hx - 30, hy - 26, 60, 52, 5); fill_stroke(c, rgb('E8354A'), 5); [line(c, [(hx - 26, hy + q), (hx + 26, hy + q)], 2.4, INK, .5) for q in (-12, 2, 14)]
        cx = lambda k: 960; Sz = lambda k: 118 * 1.52 ** k
        for k in range(0, 6):
            p, q = Sz(k), Sz(k + 1); w = 7 * 1.42 ** k; col = mix(W1, W0, k / 5)
            for i in range(4):
                sx, sy = ((-1, -1), (1, -1), (1, 1), (-1, 1))[i]; nx, ny = ((-1, -1), (1, -1), (1, 1), (-1, 1))[(i + 1) % 4]
                beamline(c, (960 + sx * p, 520 + sy * p * .74), (960 + nx * q, 520 + ny * q * .74), w * .55, mix(col, INK, .2), w * .14)
            for i in range(4): sx, sy = ((-1, -1), (1, -1), (1, 1), (-1, 1))[i]; nx, ny = ((-1, -1), (1, -1), (1, 1), (-1, 1))[(i + 1) % 4]; beamline(c, (960 + sx * p, 520 + sy * p * .74), (960 + sx * q, 520 + sy * q * .74), w * 1.0, col, w * .16); beamline(c, (960 + sx * p, 520 + sy * p * .74), (960 + nx * p, 520 + ny * p * .74), w * .7, col, w * .15)
    if label > 0:
        q = out_back(label, 1.6); c.save(); c.translate(1420, 330); c.scale(max(.02, q), max(.02, q)); c.rotate(.03); w = tw('BATHROOM', 64) + 80; rr(c, -w / 2, -58, w, 110, 34); fill_stroke(c, PAPER, 11); text(c, 'BATHROOM', 0, 22, 64, INK); c.restore(); v = ease(ramp(label, .3, 1)); p0, p1 = (1370, 392), (lerp(1370, 1246, v), lerp(392, 604, v)); line(c, [p0, p1], 24, INK); line(c, [p0, p1], 11, EMBER)
        if v > .9: poly(c, [(1230, 632), (1232, 578), (1276, 604)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, EMBER, 8)
    if hands:
        line(c, [(-40, 905), (1960, 905)], 74, INK); line(c, [(-40, 905), (1960, 905)], 48, W0); line(c, [(-40, 895), (1960, 895)], 8, W2, .8)
        for sg, x in ((-1, 420), (1, 760)): c.save(); c.translate(x, 900); c.rotate(sg * .1); rr(c, -52, 60, 104, 400, 40); fill_stroke(c, TEAL, 16); rr(c, -62, 48, 124, 54, 22); fill_stroke(c, PAPER, 13); rr(c, -60, -52, 120, 116, 50); fill_stroke(c, EMBER, 15); [line(c, [(q, -46), (q, 10)], 7, INK, .45) for q in (-20, 16)]; c.restore()

# ---------------- how fire behaves ----------------
def hillfire(c, t, up=0.0, down=0.0, tod='red5', labels=1.0):
    """One slope, one spark in the middle. up, down: how far the fire has come in each direction (0..1)."""
    P = VT[tod]; vgrad(c, [(i / (len(P['sky']) - 1), q) for i, q in enumerate(P['sky'])], 0, 1000); stars(c, W, 600, 120, 9, .5)
    f = lambda x: 900 - 640 * ease((x - 150) / 1500) - 10 * math.sin(x / 70); a, b, hi = rockset(tod); pts = [(x, f(x)) for x in range(-20, 1941, 20)]; poly(c, [(-20, 1100)] + pts + [(1940, 1100)]); grad(c, 0, 250, 0, 1080, ((0, mix(rgb(P['m1'][0]), rgb(b), .4)), (1, P['pn']))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke()
    x0 = 760; xu, xd = x0 + 780 * up, x0 - 780 * down; R = random.Random(6); T_ = [40 + i * 47 for i in range(40)]
    for i, x in enumerate(T_):
        q = R.uniform(120, 175); on = xd - 10 < x < xu + 10; k = 0 if not on else clamp(min((xu + 10 - x) / 50 if x > x0 else 1, (x - xd + 10) / 50 if x < x0 else 1)); burnt = on and min(xu - x, x - xd) > 260
        tpine(c, x, f(x) + 12, q, mix(mix(rgb(P['pf']), rgb('2F6B52'), .5), INK, .72 * k)); (blaze(c, x, f(x) - q * .1, 34 * k, t, .85, i, 3, .8) if on and k > .1 and not burnt else blaze(c, x, f(x) + 6, 13, t, .6, i, 2, .5) if burnt else None)
    # the front leans: uphill it licks at the next trees
    for x, sg, k in ((xu, 1, 1.0), (xd, -1, .40)):
        ang = math.atan2(f(x + 20) - f(x - 20), 40)
        for i in range(5): c.save(); c.translate(x - sg * i * 26, f(x - sg * i * 26) + 6); c.rotate(.75 if sg > 0 else -.02); flame(c, 0, 0, (250 - i * 26) * k * (.92 + .12 * math.sin(t * 8 + i)), t, .95, i); c.restore()
    if labels > 0:
        for s_, x, y, sz, col, ln, k in (('FAST', 1180, 262, 104, EMBER, 1, ease(ramp(labels, 0, .5))), ('SLOW', 330, 560, 62, PAPER, -1, ease(ramp(labels, .5, 1)))):
            if k > .02: c.save(); c.translate(x, y); c.rotate(-.40 if ln > 0 else -.12); c.scale(k, k); text(c, s_, 0, 0, sz, col, stroke=sz * .14); L_ = (360 if ln > 0 else 130); line(c, [(-L_ / 2 * ln, 46), (L_ / 2 * ln, 46)], 30 if ln > 0 else 20, INK); line(c, [(-L_ / 2 * ln, 46), (L_ / 2 * ln, 46)], 15 if ln > 0 else 9, col); q = 34 if ln > 0 else 22; poly(c, [(L_ / 2 * ln + ln * q * 1.3, 46), (L_ / 2 * ln, 46 - q), (L_ / 2 * ln, 46 + q)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, col, 9); c.restore()
def bigpine(c, x, y, s, col, lw=0, seed=0, burn=0.0, t=0.0):
    """A tree close to us, dark, with ragged edges."""
    R = random.Random(seed); c.rectangle(x - s * .025, y - s * .16, s * .05, s * .2); fillc(c, mix(col, INK, .4))
    for i in range(6):
        yb = y - s * (.10 + .135 * i); w = s * (.23 - .034 * i); h_ = s * .27; c.new_path(); c.move_to(x, yb - h_); m = 5
        for sg in (1, -1):
            for j in range(m) if sg > 0 else range(m - 1, -1, -1): v = (j + 1) / m; q = w * v; c.line_to(x + sg * q * (1.0 if sg > 0 else 1.0), yb - h_ * (1 - v) ** 1.25 + R.uniform(0, .014) * s); c.line_to(x + sg * q * .82, yb - h_ * (1 - v) ** 1.25 - s * .006)
        c.close_path(); fillc(c, mix(col, INK, .05 * (i % 2)))
    if burn > .02: [flame(c, x + s * (.13 if j % 2 else -.13) * (1 - j / 6) * R.uniform(.5, 1.1), y - s * (.02 + .15 * j), s * (.40 - .035 * j) * R.uniform(.85, 1.15) * burn, t + j, .92, j) for j in range(6)]; glow(c, x, y - s * .45, s * .85, rgb('FF6A2A'), .45 * burn * flick(t))
def forestpath(c, t, tod='smoke', fire=0.0, z=1.0, cx=960, bend=None, haze=.5, drift=0.0, who=None):
    """The trail through the trees, seen along it. fire: 0..1 the wall of flames at its end; bend: number on the post."""
    P = VT[tod]; vgrad(c, [(0, mix(rgb(P['sky'][0]), INK, .1)), (.55, P['sky'][2]), (1, P['sky'][3])], 0, 760)
    with Look(c, cx, 540, z):
        if fire > 0: glow(c, 1010, 560, 760, rgb('FF7A2E'), .95 * fire * flick(t)); glow(c, 1010, 560, 420, rgb('FFD06A'), .8 * fire)
        R = random.Random(9); pn, pf, sk = rgb(P['pn']), rgb(P['pf']), rgb(P['sky'][3])
        for d, (sz, k) in enumerate(((420, .62), (560, .38), (820, .18))):
            for i in range(9 - 2 * d): x = -60 + i * (2050 / (8 - 2 * d)) + R.uniform(-50, 50); (bigpine(c, x, 716 + d * 40, sz * R.uniform(.85, 1.2), mix(mix(pn, pf, .4), sk, k), 0, i + d * 11, burn=fire * (1.1 - .3 * d) if d < 2 and abs(x - 1010) < 560 else 0, t=t) if abs(x - 1010) > 130 + 90 * d or (d == 0) else None)
            if fire > 0 and d == 0:
                for i in range(13): x = 1010 + (i - 6) * 62; flame(c, x, 706, (190 + 110 * math.sin(i * 1.7 + t * 5)) * fire + 60, t + i, .96, i)
        poly(c, [(-300, 1200), (-300, 716), (700, 700), (1320, 700), (2220, 716), (2220, 1200)]); grad(c, 0, 690, 0, 1100, ((0, mix(mix(pf, sk, .35), rgb('FF9A4A'), .35 * fire)), (1, pn))); c.fill()
        c.new_path(); c.move_to(980, 702); c.curve_to(900, 740, 1130, 770, 900, 850); c.curve_to(760, 910, 640, 990, 560, 1200); c.line_to(1430, 1200); c.curve_to(1380, 1000, 1330, 900, 1300, 840); c.curve_to(1260, 770, 1050, 745, 1046, 702); c.close_path(); grad(c, 0, 700, 0, 1100, ((0, mix(rgb('E0A873'), rgb('FFB45A'), fire * .6)), (1, mix(rgb('8C5F4C'), pn, .25)))); c.fill()
        for i in range(12): x, y = R.uniform(640, 1330), R.uniform(850, 1060); oval(c, x, y, R.uniform(10, 26), R.uniform(5, 10)); fillc(c, INK, .16)
        if bend: line(c, [(1500, 900), (1500, 640)], 40, INK); line(c, [(1500, 900), (1500, 640)], 24, rgb('9C6A54')); rr(c, 1380, 560, 240, 120, 14); fill_stroke(c, rgb('C98B58'), 11); text(c, f'BEND {bend}', 1500, 640, 58, PAPER, stroke=6)
        for sg, x, sz in ((-1, 90, 1180), (1, 1850, 1240)): bigpine(c, x, 1130, sz, mix(pn, INK, .45), 0, int(x), burn=0)
        if who: who(c)
    for i in range(7): v = (i / 7 + t * .03 + drift) % 1; x = -400 + 2700 * v; oval(c, x, 520 + 130 * math.sin(i * 2.1), 480, 100 + 30 * math.sin(i)); fillc(c, mix(sk, (1, 1, 1), .1), .13 * haze)
    if fire > 0: ash3(c, t, 1.0, up=True)
def ash3(c, t, a=1.0, up=False, n=60, seed=3):
    """Ash that falls, or sparks that rise."""
    R = random.Random(seed)
    for i in range(n):
        x, y, k, p = R.uniform(-50, W + 50), R.uniform(0, H), R.uniform(.5, 1.3), R.uniform(0, 6); yy = (y - t * 190 * k) % (H + 60) - 30 if up else (y + t * 62 * k) % (H + 60) - 30; xx = (x + t * (70 if up else 22) * k + 26 * math.sin(t * 1.7 + p)) % (W + 100) - 50
        if up: r = 4.2 * k * (.7 + .3 * math.sin(t * 9 + p)); glow(c, xx, yy, r * 4, rgb('FF7A2E'), .5 * a); c.arc(xx, yy, r, 0, 2 * math.pi); fillc(c, 'FFD27A', a)
        else: c.save(); c.translate(xx, yy); c.rotate(t * k + p); c.scale(1, .55); c.arc(0, 0, 5.5 * k, 0, 2 * math.pi); c.restore(); fillc(c, 'E9E2E2', .75 * a)
def weave(c, t, kind='cloth', x=960, y=520, r=330, wet=0.0):
    """Under the microscope: cloth has holes, a mask is a thicket. Smoke comes from the left."""
    c.save(); c.arc(x, y, r, 0, 2 * math.pi); c.clip(); c.set_source_rgb(*rgb('2A2348')); c.paint(); R = random.Random(4)
    if kind == 'cloth':
        for i in range(-4, 5): line(c, [(x - 40 + 12 * math.sin(i), y + i * 86 - 30), (x + 46 - 12 * math.sin(i), y + i * 86 + 22)], 50, INK); line(c, [(x - 40 + 12 * math.sin(i), y + i * 86 - 30), (x + 46 - 12 * math.sin(i), y + i * 86 + 22)], 36, rgb('E8354A')); (c.arc(x + 4, y + i * 86 + 42, 13, 0, 2 * math.pi), fillc(c, '8FD0FF', .9)) if wet else None
    else:
        for i in range(95): yy = y + R.uniform(-r, r); xx = x + R.uniform(-70, 70); a = R.uniform(-1.3, 1.3) + math.pi / 2; q = R.uniform(60, 130); line(c, [(xx - math.cos(a) * q, yy - math.sin(a) * q), (xx + math.cos(a) * q, yy + math.sin(a) * q)], 12, INK); line(c, [(xx - math.cos(a) * q, yy - math.sin(a) * q), (xx + math.cos(a) * q, yy + math.sin(a) * q)], 6.5, mix(rgb('F7F7FF'), rgb('9AA6CF'), R.random() * .6))
    for i in range(34):
        k = R.uniform(.7, 1.2); p = R.uniform(0, 1); y0 = R.uniform(-.9, .9) * r; v = (p + t * .34 * k) % 1; xx = x - r * 1.1 + v * r * 2.3; yy = y + y0 + 16 * math.sin(t * 2 + i)
        if kind == 'cloth': g = round((yy - y - 43) / 86) * 86 + 43 + y; near = math.exp(-((xx - x) / 80) ** 2); yy = lerp(yy, g + 6, near); a = 1
        else: xx = min(xx, x - 92 + 34 * math.sin(i * 5)); a = 1 if v < .85 else (1 - v) / .15
        c.arc(xx, yy, 10 * k, 0, 2 * math.pi); fillc(c, 'B9A8A0', a); c.arc(xx - 3, yy - 3, 5 * k, 0, 2 * math.pi); fillc(c, 'E5DCD6', a)
    c.restore(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(28); c.stroke_preserve(); c.set_source_rgb(*PAPER); c.set_line_width(13); c.stroke()


# ---------------- the old way down, and the lake ----------------
def rocks3(tod='red5', seed=4):
    """A slope of boulders that falls from the upper left to the lower right: 2600 x 1700."""
    def draw(c):
        a, b, hi = rockset(tod); P = VT[tod]; R = random.Random(seed); f = lambda x: 300 + 1000 * ease((x + 200) / 2500); poly(c, [(-20, 1720)] + [(x, f(x) + 20) for x in range(-20, 2621, 20)] + [(2620, 1720)]); fillc(c, mix(rgb(b), rgb(P['pn']), .55)); B = []
        for _ in range(420): x = R.uniform(-60, 2660); y = f(x) + abs(R.gauss(0, 1)) * 330; B.append((y, x, R.uniform(46, 150) * (1 + (y - f(x)) / 1100)))
        for y, x, w in sorted(B): k = clamp((y - f(x)) / 700); boulder(c, x, y + w * .2, w, w * R.uniform(.5, .74), '%02X%02X%02X' % tuple(int(255 * v) for v in mix(mix(rgb(a), rgb(hi), R.uniform(0, .5) * (1 - k)), rgb(P['pn']), .55 * k)), '%02X%02X%02X' % tuple(int(255 * v) for v in mix(rgb(b), rgb(P['pn']), .4 + .4 * k)), R.randrange(999), 5)
    return once(('rocks3', tod, seed), 2600, 1720, draw)
def slope_y(x): return 300 + 1000 * ease((x + 200) / 2500)
def rockway(c, t, x=700, z=1.0, tod='red5', who=None, ridge=0, lake=1.0, sparks=1.0, dy=0, trees=None, first=0, per=2):
    """The rocks at night. x: where the camera looks (world); ridge: how many trees on the skyline behind burn."""
    P = VT[tod]; y = slope_y(x) - 60 + dy; vgrad(c, [(i / (len(P['sky']) - 1), q) for i, q in enumerate(P['sky'])], 0, 980); stars(c, W, 620, 130, 6, P['st'])
    with Look(c, x, y, z):
        rx = x - 1500; hz = y + 90        # the hill with the trail, behind us
        glow(c, x - 700, hz - 60, 900, rgb('FF6A2A'), .62 * flick(t)); pts = [(x - 1500 + i * 60, hz - 150 + 46 * math.sin(i * .5) + 5.2 * max(0, i - 14) ** 1.35) for i in range(52)]; poly(c, [(x - 1500, hz + 1200)] + pts + [(x + 1620, hz + 1200)]); fillc(c, mix(rgb(P['m1'][1]), INK, .25)); R = random.Random(3)
        for i, (px, py) in enumerate(pts[:34]): q = R.uniform(170, 250); on = i >= first and (i - first) // per < ridge; tpine(c, px, py + 16, q, mix(rgb(P['pn']), INK, .3)); (flame(c, px, py + 10, q * 1.15 * (.9 + .1 * math.sin(t * 7 + i)), t + i, .96, i), glow(c, px, py - q * .5, q * 1.8, rgb('FF7A2E'), .42)) if on else None
        blit(c, rocks3(tod), 0, 0); (who(c) if who else None)
    if sparks > 0: ash3(c, t, sparks, True, int(70 * sparks))
def shore(tod='red5'):
    """The lake from its stony beach: 2300 x 1240, waterline of the far side at y = 560."""
    def draw(c):
        P = VT[tod]; n = len(P['sky']); vgrad(c, [(i / (n - 1), q) for i, q in enumerate(P['sky'])], 0, 600, 2300, 1240); stars(c, 2300, 470, 240, 8, P['st']) if P['st'] > 0 else None; hz = '%02X%02X%02X' % tuple(int(255 * v) for v in mix(rgb(P['far']), rgb(P['pf']), .5)); R = random.Random(5)
        pts = [(-20, 700), (-20, 470)]; x = -20
        while x < 2360: w = R.uniform(130, 260); pts += [(x + w * .5, 470 - R.uniform(.3, 1) * 130), (x + w, 470 - R.uniform(0, .3) * 130)]; x += w
        poly(c, pts + [(2360, 700)]); fillc(c, mix(rgb(P['far']), rgb(P['sky'][-1]), .3)); l, r = mount(c, 1560, 236, 860, 2560, 600, *P['m1'], hz, 73, 40, 10); woodland(c, l, r, 236, 600, (P['m1'][1], P['pn']), 73, 800, 14, 40, .30); minitower(c, 1560, 240, 92, mix(rgb(P['pn']), INK, .5)); x = -20
        poly(c, [(-20, 640)] + [(q, 540 + 6 * math.sin(q / 61)) for q in range(-20, 2341, 20)] + [(2340, 640)]); fillc(c, mix(rgb(P['pn']), rgb(P['pf']), .3))
        while x < 2330: tpine(c, x, 562, R.uniform(26, 62), mix(rgb(P['pn']), rgb(P['pf']), R.uniform(0, .5))); x += R.uniform(8, 20)
        c.rectangle(0, 560, 2300, 700); grad(c, 0, 560, 0, 1000, ((0, P['lake'][0]), (.35, mix(rgb(P['lake'][0]), rgb(P['lake'][1]), .6)), (1, P['lake'][1]))); c.fill(); c.rectangle(0, 560, 2300, 34); grad(c, 0, 560, 0, 596, ((0, P['pn'], .75), (1, P['pn'], 0))); c.fill()
    return once(('shore', tod), 2300, 1240, draw, False)
def lakeside(c, t, tod='red5', x=1150, y=540, z=1.0, five=0.0, near=True, who=None, sun=None, firel=1.0, beam=0.0, foot=0.0):
    """The lake at our feet. five: a light on the far shore (0..1); firel: how much the fire on the left still shines on the water; sun: 0..1 the sun comes over the ridge."""
    P = VT[tod]; hw, hh = W / 2 / z + 2, H / 2 / z + 2; x = min(max(x, hw), 2300 - hw); y = min(max(y, hh), 1240 - hh)
    with Look(c, x, y, z):
        if sun is not None:
            blit(c, shore(tod)); sy = lerp(520, 285, sun)
            c.save(); c.rectangle(0, 0, 2300, 545); c.clip(); glow(c, 700, sy, 760, rgb('FFD98A'), .85 * min(1, sun * 1.6)); c.arc(700, sy, 74, 0, 2 * math.pi); fillc(c, 'FFF3C8'); c.restore(); blit(c, shoreline(tod))
            for i in range(24): yy = 574 + i * 13 + i * i * .5; w = (34 + 9 * i) * (.8 + .3 * math.sin(t * 2.3 + i * 1.7)) * min(1, sun * 1.4); line(c, [(700 - w + 12 * math.sin(t + i * 2), yy), (700 + w + 12 * math.sin(t + i * 2), yy)], 4 + i * .28, rgb('FFE9B0'), .62 * (1 - i / 30))
        else: blit(c, shore(tod))
        if firel > 0:
            glow(c, 120, 470, 620, rgb('FF6A2A'), .60 * firel * flick(t)); [blaze(c, 40 + i * 58, 470 + 24 * math.sin(i * 1.3) + i * 6, 17, t, .9 * firel, i, 3, .8) for i in range(9)]
            for i in range(20): yy = 580 + i * 17; w = 70 + 13 * i + 20 * math.sin(t * 2 + i * 1.3); line(c, [(230 - w + 30 * math.sin(i * 1.9 + t), yy), (230 + w + 30 * math.sin(i * 1.9 + t), yy)], 5, rgb('FF7A3A'), .34 * firel * (1 - i / 22))
        for i in range(34): R = random.Random(i); xx = (R.uniform(0, 2300) + t * R.uniform(-9, 9)) % 2300; yy = 590 + (i / 34) ** 1.4 * 400; q = R.uniform(40, 130) * (.6 + (yy - 560) / 400); line(c, [(xx, yy), (xx + q, yy)], 2.6, (1, 1, 1), .12)
        if five > .01:
            fx, fy = 1500, 548; col = TC[5]; glow(c, fx, fy, 330, col, .55 * five); glow(c, fx, fy, 95, mix(col, (1, 1, 1), .5), .95 * five); c.arc(fx, fy, 10, 0, 2 * math.pi); fillc(c, (1, 1, 1), five); [line(c, [(fx - 18 + 10 * math.sin(i * 1.8 + t * 2), 590 + i * 24), (fx + 18 + 10 * math.sin(i * 1.8 + t * 2), 590 + i * 24)], 6, mix(col, (1, 1, 1), .3), .55 * five * (1 - i / 14)) for i in range(13)]
            if sun is not None: [line(c, [(fx, fy), (fx + math.cos(a) * 210 * five, fy + math.sin(a) * 210 * five)], 6, (1, 1, .95), .8 * five) for a in (0, math.pi / 2, math.pi, -math.pi / 2)]
        if near:
            R = random.Random(11); a, b, hi = rockset(tod); pts = [(q, 985 + 34 * math.sin(q / 330 + 1) + 12 * math.sin(q / 90)) for q in range(-20, 2341, 20)]; line(c, [(p[0], p[1] - 8 - 5 * math.sin(t * 1.6 + p[0] / 200)) for p in pts], 13, (1, 1, 1), .34); poly(c, [(-20, 1300)] + pts + [(2340, 1300)]); grad(c, 0, 960, 0, 1240, ((0, mix(rgb(a), rgb(P['pn']), .25)), (1, mix(rgb(b), rgb(P['pn']), .6)))); c.fill()
            for i in range(130): q = R.uniform(0, 2300); yy = R.uniform(1010, 1230); r = R.uniform(8, 26); oval(c, q, yy, r, r * .55); fillc(c, R.choice((a, b, hi)), .55)
        if who: who(c)
def shoreline(tod):
    """The same picture without its sky: hills, water. For a sun that comes up behind them."""
    def draw(c): blit(c, shore(tod)); c.set_operator(cairo.OPERATOR_DEST_OUT); poly(c, [(-20, -20)] + [(-20, 470)] + [(x, y) for x, y in ridgeline(tod)] + [(2360, -20)]); c.set_source_rgba(0, 0, 0, 1); c.fill()
    return once(('shoreline', tod), 2300, 1240, draw)
def ridgeline(tod):
    """The upper edge of everything in shore(): read off the picture, left of the big mountain."""
    s, _ = surface(1, 1); a = shore(tod); buf = np.frombuffer(a.get_data(), np.uint8).reshape(1240, a.get_stride() // 4, 4)[:, :2300, :3].astype(int); out = []; P = VT[tod]
    f = mix(rgb(P['far']), rgb(P['sky'][-1]), .3); tgt = np.array([f[2] * 255, f[1] * 255, f[0] * 255])
    for x in range(0, 2300, 12):
        col = buf[:470, x]; hit = np.nonzero(np.abs(col - tgt).max(1) < 7)[0]; dark = np.nonzero(col.sum(1) < buf[:470, 8].sum(1) - 90)[0]; ys = [q[0] for q in (hit, dark) if len(q)]; out.append((x, float(min(ys)) if ys else 470.0))
    return out + [(2360, out[-1][1])]

# ---------------- across the lake: Five's tower ----------------
def across3(tod='red3'):
    """The valley from Five's window: your mountain, small and far away, with the lake in front. 2000 x 1000."""
    def draw(c):
        P = VT[tod]; n = len(P['sky']); vgrad(c, [(i / (n - 1), q) for i, q in enumerate(P['sky'])], 0, 640, 2000, 1000); stars(c, 2000, 520, 200, 15, P['st']); hz = '%02X%02X%02X' % tuple(int(255 * v) for v in mix(rgb(P['far']), rgb(P['pf']), .5)); R = random.Random(8); pts = [(-20, 1000), (-20, 560)]; x = -20
        while x < 2040: w = R.uniform(130, 260); pts += [(x + w * .5, 560 - R.uniform(.3, 1) * 130), (x + w, 560 - R.uniform(0, .3) * 130)]; x += w
        poly(c, pts + [(2060, 1000)]); fillc(c, mix(rgb(P['far']), rgb(P['sky'][-1]), .25)); l, r = mount(c, 1000, 330, 330, 1720, 760, *P['m1'], hz, 91, 36, 10); woodland(c, l, r, 330, 760, (P['m1'][1], P['pn']), 91, 900, 16, 42, .30)
        c.rectangle(0, 735, 2000, 300); grad(c, 0, 735, 0, 1000, ((0, P['lake'][0]), (1, P['lake'][1]))); c.fill(); x = -20
        while x < 2030: tpine(c, x, 752, R.uniform(24, 48), mix(rgb(P['pn']), rgb(P['pf']), R.uniform(0, .5))); x += R.uniform(8, 20)
    return once(('across', tod), 2000, 1000, draw, False)
def across(c, t, fl=0.0, fire=.5, tod='red3', home=1.0):
    blit(c, across3(tod)); [column(c, 400 + i * 130, 560 + i * 30, 330, t + i * 3, .6, .5, .17, ('3A2436', '6E4048'), 12, .09, i) for i in range(3)] if fire > .1 else None
    for i in range(int(14 * fire)): blaze(c, 380 + i * 44 + 12 * math.sin(i * 2), 590 + 30 * math.sin(i * 1.4) + i * 5, 15, t, 1, i)
    minitower(c, 1000, 334, 96, mix(rgb(VT[tod]['pn']), INK, .5), .7 * home); lampglow(c, 1000, 334 - 77, 3, fl, 1.05, steady=.9 * home)
    [line(c, [(1000 - 16 + 9 * math.sin(i * 1.7 + t * 2.2), 780 + i * 20), (1000 + 16 + 9 * math.sin(i * 1.7 + t * 2.2), 780 + i * 20)], 6, TC[3], .5 * max(fl, .2 * home) * (1 - i / 9)) for i in range(8)]
def cab5_base():
    """Five's room: the same tower, forty summers later. 2400 x 1080, windows in the middle."""
    def draw(c):
        R = random.Random(14); a, b, hi = rgb('4E6A8A'), rgb('3F5876'), rgb('6C8CAE'); c.rectangle(0, 0, 2400, 800); fillc(c, a)
        for i in range(34): c.rectangle(i * 72, 0, 72, 800); fillc(c, [a, b, mix(a, b, .5)][i % 3]); line(c, [(i * 72, 0), (i * 72, 800)], 5, INK, .5)
        c.rectangle(0, 0, 2400, 96); fillc(c, '2E3E5C'); c.set_operator(cairo.OPERATOR_CLEAR); c.rectangle(720, 200, 1000, 360); c.fill(); c.set_operator(cairo.OPERATOR_OVER); rr(c, 706, 186, 1028, 388, 6); c.set_source_rgb(*INK); c.set_line_width(34); c.stroke_preserve(); c.set_source_rgb(*rgb('8FA6C4')); c.set_line_width(18); c.stroke()
        for x in (1053, 1387): line(c, [(x, 200), (x, 560)], 22, INK); line(c, [(x, 200), (x, 560)], 9, rgb('8FA6C4'))
        for sg, x0 in ((1, 700), (-1, 1740)):      # curtains: Five has curtains
            c.new_path(); c.move_to(x0 - sg * 26, 168); c.line_to(x0 + sg * 190, 168); c.curve_to(x0 + sg * 180, 330, x0 + sg * 60, 420, x0 + sg * 44, 590); c.line_to(x0 - sg * 30, 590); c.close_path(); c.save(); c.clip_preserve(); c.set_source_rgb(*PAPER); c.fill(); [(c.rectangle(min(x0 - sg * 40, x0 + sg * 200), 160 + i * 44, 260, 22), fillc(c, 'E8354A', .55)) for i in range(11)]; [(c.rectangle(min(x0, x0 + sg * 200) - 40 + i * 44, 160, 22, 440), fillc(c, 'E8354A', .55)) for i in range(7)]; c.restore(); c.new_path(); c.move_to(x0 - sg * 26, 168); c.line_to(x0 + sg * 190, 168); c.curve_to(x0 + sg * 180, 330, x0 + sg * 60, 420, x0 + sg * 44, 590); c.line_to(x0 - sg * 30, 590); c.close_path(); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke()
        line(c, [(660, 166), (1780, 166)], 20, INK); line(c, [(660, 166), (1780, 166)], 9, rgb('C98F3A')); rr(c, 690, 576, 1060, 30, 6); fill_stroke(c, rgb('8FA6C4'), 9)
        rr(c, 980, 58, 480, 92, 10); fill_stroke(c, rgb('2E6B66'), 8); text(c, RULE[0], 1220, 98, 32, rgb('FFF3D6'), track=1); text(c, RULE[1], 1220, 136, 31, rgb('FFF3D6'))
        [(line(c, [(430 + (i % 5) * 20 + (i // 5 % 4) * 128, 250 + (i // 20) * 74), (430 + (i % 5) * 20 + (i // 5 % 4) * 128, 298 + (i // 20) * 74)], 7, PAPER, .75) if i % 5 < 4 else line(c, [(424 + (i // 5 % 4) * 128, 292 + (i // 20) * 74), (498 + (i // 5 % 4) * 128, 256 + (i // 20) * 74)], 7, PAPER, .75)) for i in range(0)]
        rr(c, 120, 220, 300, 584, 8); fill_stroke(c, rgb('2E3E5C'), 10); rr(c, 142, 240, 256, 560, 6); fill_stroke(c, rgb('B8434C'), 9); rr(c, 184, 280, 172, 170, 8); c.set_operator(cairo.OPERATOR_CLEAR); c.fill(); c.set_operator(cairo.OPERATOR_OVER); rr(c, 184, 280, 172, 170, 8); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); line(c, [(270, 280), (270, 450)], 7, INK); c.arc(366, 548, 17, 0, 2 * math.pi); fill_stroke(c, SUN, 7)
        for i, y in enumerate((300, 440)): rr(c, 1830, y, 460, 20, 5); fill_stroke(c, rgb('8FA6C4'), 8); [(rr(c, 1850 + j * 74, y - 56, 48, 56, 8), fill_stroke(c, rgb(('F2B32B', '2BB5A8', 'E8354A', 'FFF6E9', 'F2578A', '7CF2B8')[(j + i * 2) % 6]), 6)) for j in range(6)]
        c.rectangle(0, 800, 2400, 300); fillc(c, '35465F'); line(c, [(0, 800), (2400, 800)], 9, INK); [line(c, [(0, 836 + i * 58), (2400, 836 + i * 58)], 5, INK, .42) for i in range(5)]; [(oval(c, 1220, 930, 430 * k, 80 * k), fill_stroke(c, rgb(col), 7) if k == 1 else fillc(c, col)) for k, col in ((1, 'F2B32B'), (.78, 'FFF6E9'), (.56, '2BB5A8'), (.34, 'FFF6E9'))]
    return once(('cab5',), 2400, 1080, draw)
def mitten5(c, x, y, s, rot=0.0, grip=0.0, arm=190):
    """Five's hand: a knitted mitten with a star on it."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s / 100, s / 100); rr(c, -34, 40, 68, arm, 26); fill_stroke(c, rgb('4E7A55'), 9); rr(c, -38, 28, 76, 34, 12); fill_stroke(c, rgb('FFF6E9'), 8); c.save(); c.translate(-34, 2); c.rotate(-.7 - .5 * grip); rr(c, -14, -36, 28, 52, 14); fill_stroke(c, rgb('8FD0FF'), 8); c.restore(); rr(c, -36, -52, 72, 86, 34); fill_stroke(c, rgb('8FD0FF'), 9); c.new_path()
    for i in range(10): a = -math.pi / 2 + i * math.pi / 5; q = 18 if i % 2 == 0 else 7.5; c.line_to(math.cos(a) * q, -10 + math.sin(a) * q)
    c.close_path(); fillc(c, PAPER); [line(c, [(-28 + i * 9, 30), (-28 + i * 9, 56)], 2.6, rgb('8FA6C4')) for i in range(7)]; c.restore()
def incab5(c, t, x=1200, y=540, z=1.0, fl=0.0, fire=.5, tod='red3', dark=.45, holes=(), actors=None, front=None, radio=1.0, heli=0.0, lamp=0.0, shadow=None, dx=0, dy=0, home=1.0):
    hw, hh = W / 2 / z + abs(dx) / z + 2, H / 2 / z + abs(dy) / z + 2; x = min(max(x, hw), 2400 - hw); y = min(max(y, hh), 1080 - hh)
    with Look(c, x, y, z, 0, dx, dy):
        c.save(); c.translate(1220 - 1000 + (x - 1200) * .25, 380 - 330); across(c, t, fl, fire, tod, home); c.restore()
        if heli > .01: poly(c, [(150, 460), (1750, 460), (1250, 1080), (650, 1080)]); fillc(c, (1, 1, .9), 0)
        c.push_group(); blit(c, cab5_base()); (shadow(c) if shadow else None); radioset(c, 1560, 578, 170, t, 1, 0, wave=radio, cord=False); siglamp(c, 860, 846, 420, t, lamp, TC[5]); (actors(c) if actors else None); dim(c, dark, holes)
        if heli > .01: tint(c, (1, 1, .92), .25 * heli)
        if front: front(c)
        g = c.pop_group(); c.set_source(g); c.paint()
def helicopter(c, x, y, s, t=0.0, face=1, light=1.0, col='1A1530'):
    c.save(); c.translate(x, y); c.scale(face * s / 100, s / 100); K = rgb(col)
    if light > 0: poly(c, [(30, 8), (150, 190), (60, 210)]); grad(c, 30, 8, 110, 200, ((0, (1, 1, .85), .55 * light), (1, (1, 1, .85), 0))); c.fill()
    c.save(); c.scale(1.35, 1); c.arc(6, -6, 22, 0, 2 * math.pi); c.restore(); fillc(c, K); poly(c, [(-10, -18), (-92, -22), (-96, -14), (-10, 2)]); fillc(c, K); poly(c, [(-88, -18), (-104, -44), (-94, -44), (-80, -18)]); fillc(c, K); line(c, [(6, -26), (6, -38)], 5, K); w = 86 * abs(math.cos(t * 31)) + 12; line(c, [(6 - w, -39), (6 + w, -39)], 4, K, .9); line(c, [(6 - 90, -39), (6 + 90, -39)], 3, K, .3); line(c, [(-20, 24), (34, 24)], 4, K); [line(c, [(q, 14), (q, 24)], 4, K) for q in (-8, 22)]; a = t * 27; line(c, [(-98 - 14 * math.cos(a), -34 - 14 * math.sin(a)), (-98 + 14 * math.cos(a), -34 + 14 * math.sin(a))], 3, K, .8); c.save(); c.scale(1.35, 1); c.new_path(); c.arc(9, -9, 14, -1.4, .5); c.line_to(9, -9); c.close_path(); c.restore(); fillc(c, 'FFD98A', .85); on = int(t * 2.6) % 2; c.arc(-94, -46, 3.4, 0, 2 * math.pi); fillc(c, 'FF4A4A', .4 + .6 * on); glow(c, -94, -46, 26, rgb('FF4A4A'), .8 * on); c.restore()

# ---------------- the school gym ----------------
GR = ((566, .34), (640, .46), (742, .63), (886, .88))      # rows of cots: floor line, scale
GN = (11, 9, 7, 5)
SK_ = ('F0C8A4', 'C98A66', '8A5A44', 'E8B890', '6E4634', 'EFC2A0', 'D79A72'); HR_ = ('4A2F2A', '221A22', 'C9722E', 'B9BFD4', '6B3A22', 'E7C46A', 'F4F4FF'); BK_ = ('B8434C', '4B6FB8', '3FA06A', '8A6FC0', 'D98A3A', '2E8C8C', 'C9587E')
def cotpos(r, i): y, k = GR[r]; n = GN[r]; g = 470 * k; return 960 + (i - (n - 1) / 2) * g - 165 * k, y, 330 * k
def gym_base(on=True):
    def draw(c):
        R = random.Random(21); k = 1.0; vgrad(c, [(0, 'C9B48E'), (.55, 'EAD9B4'), (1, 'EAD9B4')], 0, 520)
        for i in range(7):       # steel roof
            x = 960 + (i - 3) * 420; line(c, [(x, -20), (960 + (i - 3) * 330, 96)], 16, rgb('8A7A66'))
        c.rectangle(0, 84, W, 26); fill_stroke(c, rgb('8A7A66'), 7)
        for i in range(6): x = 120 + i * 296; rr(c, x, 134, 200, 92, 6); fill_stroke(c, rgb('0E1F4C'), 9); [line(c, [(x + q, 134), (x + q, 226)], 6, rgb('8A7A66')) for q in (66, 133)]; [(c.arc(x + R.uniform(10, 190), R.uniform(142, 218), 1.8, 0, 2 * math.pi), fillc(c, (1, 1, 1), .8)) for _ in range(5)]
        c.rectangle(0, 330, W, 200); fill_stroke(c, rgb('2F5FA8'), 9); [line(c, [(i * 160, 332), (i * 160, 528)], 6, INK, .5) for i in range(1, 12)]
        # banner, scoreboard, hoop, restroom door
        poly(c, [(150, 262), (690, 262), (690, 372), (150, 372)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('F0562F'), 9); text(c, 'GO OWLS!', 420, 345, 82, PAPER, stroke=8)
        rr(c, 868, 36, 184, 92, 10); fill_stroke(c, INK, 8, rgb('8A7A66'))
        line(c, [(960, 250), (960, 170)], 20, INK); rr(c, 868, 236, 184, 122, 8); fill_stroke(c, PAPER, 9); rr(c, 922, 280, 76, 56, 3); c.set_source_rgb(*rgb('F0562F')); c.set_line_width(8); c.stroke(); oval(c, 960, 372, 40, 9); c.set_source_rgb(*rgb('F0562F')); c.set_line_width(9); c.stroke(); [line(c, [(960 + q * 38, 374), (960 + q * 24, 424)], 3.4, PAPER) for q in (-1, -.5, 0, .5, 1)]
        rr(c, 1560, 356, 122, 176, 6); fill_stroke(c, rgb('E9C46A'), 9); c.arc(1664, 450, 7, 0, 2 * math.pi); fillc(c, INK); c.arc(1621, 400, 10, 0, 2 * math.pi); fillc(c, INK); poly(c, [(1621, 412), (1638, 456), (1604, 456)]); fillc(c, INK)
        # wooden floor with lines
        c.rectangle(0, 526, W, 600); grad(c, 0, 526, 0, 1080, ((0, 'D99A5C'), (1, 'B06F3E'))); c.fill(); line(c, [(0, 526), (W, 526)], 9, INK)
        for i in range(-16, 17): line(c, [(960 + i * 74, 530), (960 + i * 250, 1090)], 3, INK, .14)
        c.save(); c.translate(960, 760); c.scale(1, .34); c.arc(0, 0, 300, 0, 2 * math.pi); c.restore(); c.set_source_rgba(*PAPER, .75); c.set_line_width(12); c.stroke(); line(c, [(0, 1010), (W, 1010)], 12, PAPER, .6)
    return once(('gym',), W, H, draw, False)
def headshot(c, x, y, r, seed=0, blink=1.0, look=(0, 0), mood='smile', up=False):
    R = random.Random(seed * 13 + 5); st = R.choice(('short', 'messy', 'curls', 'bob', 'neat', 'curls')); folk(c, x, y, r, R.choice(SK_), R.choice(HR_), st, blink=blink, look=look, mood=mood, glasses=1.0 if R.random() < .16 else None, beard='big' if st == 'short' and R.random() < .3 else None, old=1.0 if R.random() < .2 else 0)
def restsign(c, on=1.0, t=0.0, a=1.0):
    w = tw('RESTROOMS', 40) + 90; x, y = 1621, 316; glow(c, x, y, 230, rgb('5CF08A'), .5 * on * a); rr(c, x - w / 2, y - 34, w, 62, 12); fill_stroke(c, mix(rgb('1F4A3A'), rgb('2FAE6A'), on), 8); text(c, 'RESTROOMS', x, y + 11, 40, mix(rgb('4A7A64'), PAPER, on))
def gym(c, t, on=1.0, z=1.0, cx=960, cy=540, lights=None, clock_='9:00', people=1.0, dark=.80, skip=(), sign=1.0, awake=None, extra=None):
    """on: the big lamps (1..0). lights(r, i) -> (brightness, colour) for the flashlight in that cot. awake(r, i): has his eyes open. skip: cots drawn by somebody else."""
    z = max(z, 1.004); hw, hh = W / 2 / z + 1, H / 2 / z + 1; cx = min(max(cx, hw), W - hw); cy = min(max(cy, hh), H - hh)
    with Look(c, cx, cy, z):
        blit(c, gym_base()); L_ = []
        for r in range(4):
            for i in range(GN[r]):
                if (r, i) in skip: continue
                x, y, w = cotpos(r, i); v, col = lights(r, i) if lights else (0, None); aw = awake(r, i) if awake else 0
                cot(c, x, y, w, t, (lambda c, hx, hy, rr_, s=r * 20 + i, q=aw: headshot(c, hx, hy, rr_ * 1.25, s, 0 if q else 1)) if people > (i * 7 % 10) / 10 else None, BK_[(r * 3 + i) % 7], mixhex(BK_[(r * 3 + i) % 7]), '9AA6CF')
                if v > .01: L_.append((x + w * .30, y - w * .62, w, v, col))
        if extra: extra(c)
        if on < 1: night(c, dark * (1 - on), [(x, y + w * .1, w * 1.15, .95, .42 * v) for x, y, w, v, _ in L_] + [(1621, 330, 300, .95, .55 * sign)], (.02, .03, .12))
        text(c, clock_, 960, 108, 66, mix(rgb('FF5A3A'), (1, 1, 1), .1)); glow(c, 960, 84, 150, rgb('FF5A3A'), .28 * (1 - on)); restsign(c, sign * (1 - .5 * on) if on > .5 else sign, t)
        for x, y, w, v, col in L_:
            poly(c, [(x - w * .03, y), (x + w * .03, y), (x + w * .30, y - w * 1.8), (x - w * .30, y - w * 1.8)]); grad(c, 0, y, 0, y - w * 1.8, ((0, col, .50 * v), (1, col, 0))); c.fill(); glow(c, x, y, w * .75, col, .65 * v); glow(c, x, y, w * .20, (1, 1, 1), .9 * v); c.arc(x, y, w * .035, 0, 2 * math.pi); fillc(c, (1, 1, 1), v)
def mixhex(h, k=.45): return '%02X%02X%02X' % tuple(int(255 * v) for v in mix(rgb(h), PAPER, k))
def gymback(c, t=0.0, a=.72, z=1.7, x=960, y=470, tintc=(.03, .04, .14)):
    """The dark gym behind somebody close to us."""
    with Look(c, x, y, z): blit(c, gym_base()); [cot(c, *cotpos(r, i), t, (lambda c, hx, hy, rr_, s=r * 20 + i: headshot(c, hx, hy, rr_ * 1.25, s)), BK_[(r * 3 + i) % 7], mixhex(BK_[(r * 3 + i) % 7]), '9AA6CF') for r in (0, 1) for i in range(GN[r])]
    c.set_source_rgba(*tintc, a); c.paint()
def ceiling(c, t, v=0.0, col=None, x=960, y=470, r=250, wob=1.0):
    """The roof of the gym with a round spot of light on it."""
    col = col or TC[3]; vgrad(c, [(0, '1A2148'), (1, '252E5C')]); [line(c, [(960 + (i - 5) * 520, -20), (960 + (i - 5) * 210, 1100)], 34, rgb('323D72')) for i in range(11)]; [line(c, [(-20, 90 + i * 210), (W + 20, 90 + i * 210)], 46, rgb('2B3566')) for i in range(6)]
    for i in range(6): q = 160 + i * 320; rr(c, q - 60, 250 + (i % 2) * 420, 120, 60, 14); fill_stroke(c, rgb('3A4478'), 8)
    if v > .01: x += 7 * math.sin(t * 2.1) * wob; y += 5 * math.sin(t * 1.7) * wob; glow(c, x, y, r * 2.6, col, .40 * v); c.arc(x, y, r, 0, 2 * math.pi); fillc(c, mix(col, (1, 1, 1), .45), .80 * v); c.arc(x, y, r * .72, 0, 2 * math.pi); fillc(c, mix(col, (1, 1, 1), .75), .75 * v)


# ---------------- small guests ----------------
def owl3(c, x, y, s, t=0.0, blink=0.0, look=(0, 0), wet=1.0, tilt=0.0):
    """An owl that would rather be somewhere else. x, y: its feet."""
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s / 100, s / 100); B, D, L_ = rgb('8A6A5A'), rgb('5E463E'), rgb('E9D3B4'); br = 1 + .02 * math.sin(t * 3)
    for sg in (-1, 1): line(c, [(sg * 12, -4), (sg * 14, 4)], 7, INK); line(c, [(sg * 12, -4), (sg * 14, 4)], 3.4, SUN); poly(c, [(sg * 34, -98), (sg * 14, -92), (sg * 38, -76)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, D, 4.4)
    c.new_path(); c.move_to(0, -98); c.curve_to(46 * br, -98, 44 * br, -40, 38 * br, -20); c.curve_to(32, 2, -32, 2, -38 * br, -20); c.curve_to(-44 * br, -40, -46 * br, -98, 0, -98); c.close_path(); fill_stroke(c, B, 5); oval(c, 0, -28, 23, 25); fillc(c, L_); [(c.new_path(), c.arc(q, w, 5, .3, 2.8), c.set_source_rgb(*D), c.set_line_width(2.4), c.stroke()) for q, w in ((-9, -40), (9, -40), (0, -30), (-10, -20), (10, -20))]
    for sg in (-1, 1): c.new_path(); c.move_to(sg * 40, -62); c.curve_to(sg * 50, -40, sg * 42, -18, sg * 28, -10); c.curve_to(sg * 32, -30, sg * 30, -46, sg * 40, -62); c.close_path(); fill_stroke(c, D, 4); c.arc(sg * 18, -70, 17, 0, 2 * math.pi); fill_stroke(c, L_, 4.4); (c.arc(sg * 18, -70, 11.5, 0, 2 * math.pi), fillc(c, SUN), c.arc(sg * 18 + look[0] * 4, -70 + look[1] * 4, 6.4, 0, 2 * math.pi), fillc(c, INK), c.arc(sg * 18 + look[0] * 4 + 2, -72.5 + look[1] * 4, 2, 0, 2 * math.pi), fillc(c, (1, 1, 1))) if blink < .5 else line(c, [(sg * 18 - 10, -69), (sg * 18 + 10, -69)], 4, INK)
    poly(c, [(-6, -62), (6, -62), (0, -50)]); fill_stroke(c, SUN, 3.6)
    if wet: [(c.new_path(), c.arc(q, w + ((t * .9 + i * .3) % 1) * 26, 2.6, 0, 2 * math.pi), fillc(c, '8FD0FF', 1 - (t * .9 + i * .3) % 1)) for i, (q, w) in enumerate(((-44, -40), (45, -46), (34, -18)))]
    c.restore()
def duck(c, x, y, s, t=0.0, face=1):
    c.save(); c.translate(x, y + s * .04 * math.sin(t * 1.8)); c.rotate(.06 * math.sin(t * 1.4)); c.scale(face * s / 100, s / 100); K = rgb('FFD23D')
    c.new_path(); c.move_to(-50, -26); c.curve_to(-44, -10, -46, 16, -14, 18); c.curve_to(24, 20, 48, 12, 46, -14); c.curve_to(42, -30, 16, -28, 4, -24); c.curve_to(-14, -20, -34, -14, -50, -26); c.close_path(); fill_stroke(c, K, 5); c.arc(20, -46, 24, 0, 2 * math.pi); fill_stroke(c, K, 5); c.rectangle(4, -34, 28, 18); fillc(c, K); c.arc(27, -52, 4.4, 0, 2 * math.pi); fillc(c, INK); c.new_path(); c.move_to(41, -50); c.curve_to(58, -54, 64, -46, 62, -42); c.curve_to(56, -36, 46, -38, 41, -40); c.close_path(); fill_stroke(c, EMBER, 4.4); c.new_path(); c.arc(-6, -4, 15, .1, 2.4); c.set_source_rgb(*mix(K, INK, .4)); c.set_line_width(4); c.stroke(); c.restore()
def palm(c, x, y, s, t=0.0, k=1.0):
    c.save(); c.translate(x, y); c.rotate(.03 * math.sin(t * 1.6)); c.scale(s / 100 * k, s / 100 * k); c.new_path(); c.move_to(-7, 0); c.curve_to(-4, -40, 4, -70, 16, -98); c.line_to(23, -96); c.curve_to(13, -66, 8, -38, 9, 0); c.close_path(); fill_stroke(c, rgb('C98B58'), 4); [line(c, [(-5 + i * 3.0, -16 - i * 17), (8 + i * 2.6, -17 - i * 17)], 2.4, INK, .5) for i in range(5)]
    for i, a in enumerate((-2.9, -2.35, -1.75, -1.15, -.55, -.10)): q = 48 + 4 * math.sin(t * 2 + i); ex, ey = 20 + math.cos(a) * q, -97 + math.sin(a) * q * .75 + 16; c.new_path(); c.move_to(20, -98); c.curve_to(20 + math.cos(a) * q * .5, -97 + math.sin(a) * q * .9 - 12, ex, ey - 16, ex, ey); c.curve_to(ex - 6 * math.cos(a), ey - 8, 20 + math.cos(a) * q * .5, -97 + math.sin(a) * q * .5, 20, -98); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('3FAF6A' if i % 2 else '2E8F5A'), 3.6)
    [(c.arc(17 + q, -92, 5, 0, 2 * math.pi), fill_stroke(c, rgb('7A4A3A'), 3)) for q in (-5, 6)]; c.restore()
def plugpic(c, x, y, s, t=0.0, spark_=0.0, out=0.0):
    """A plug in its socket, big."""
    c.save(); c.translate(x, y); c.scale(s / 100, s / 100); rr(c, -46, -60, 92, 120, 14); fill_stroke(c, rgb('F2E6CE'), 6); [(c.rectangle(q - 3, -34 + w, 6, 16), fillc(c, INK)) for q in (-13, 13) for w in (0, 60)]; [(c.arc(0, w, 3.4, 0, 2 * math.pi), fillc(c, '9AA6CF')) for w in (0,)]
    c.save(); c.translate(0, 30 + 40 * out); (c.rectangle(-16, -30, 7, 24), fillc(c, '9AA6CF'), c.rectangle(9, -30, 7, 24), fillc(c, '9AA6CF')) if out > .05 else None; rr(c, -27, -18, 54, 44, 13); fill_stroke(c, rgb('3A3F70'), 6); rr(c, -13, 24, 26, 18, 6); fill_stroke(c, rgb('2B2F5C'), 5); c.new_path(); c.move_to(0, 42); c.curve_to(2, 80, -40, 90, -60, 130); c.set_source_rgb(*INK); c.set_line_width(15); c.stroke_preserve(); c.set_source_rgb(*rgb('3A3F70')); c.set_line_width(6); c.stroke(); c.restore()
    if spark_ > .02: [bolt(c, 0, 10, math.cos(a) * 96, 10 + math.sin(a) * 84, int(t * 14) * 7 + i, 2.6, spark_, 0, .2) for i, a in enumerate((-2.6, -1.9, -1.1, -.4, .3, 2.9))]
    c.restore()
def onestool(c, x, y, s, t=0.0, mood='scared', look=(0, 0), blink=0.0, lift=0.0, shine=.5, hug=1.0, tilt=0.0, **k):
    """Him on the stool with the glass feet, knees up. x, y: floor; s: height of the stool; lift: how far the cap floats over his head."""
    stool(c, x, y, s, shine); r = sit(c, x, y - s * .97, s * 1.18, t, hug=hug, mood=mood, look=look, blink=blink, tilt=tilt, **k); return r


# ---------------- the school from outside, at night ----------------
def school(c, t, win, all_=0.0, z=1.0, dy=0.0):
    """A small-town school at night. win(i) -> 0..1: how bright gym window i (0..5) is; all_: how much light falls on the lawn."""
    P = VT['blue']; vgrad(c, [(0, '050924'), (.55, '14214F'), (1, '2A356E')]); stars(c, W, 620, 170, 12, 1.0)
    with Look(c, CX, 540 + dy, z):
        R = random.Random(3); pts = [(-200, 760)] + [(-200 + i * 95, 610 - 70 * R.random() - 90 * math.exp(-((i - 4) / 3.5) ** 2) - 60 * math.exp(-((i - 19) / 3.0) ** 2)) for i in range(26)] + [(2200, 760)]; poly(c, pts); fillc(c, '101A44'); [tpine(c, x, 806 + 8 * math.sin(x), R.uniform(90, 190), rgb('0C1538')) for x in range(-160, 2100, 62) if not 330 < x < 1590]
        c.rectangle(-200, 800, W + 400, 700); grad(c, 0, 800, 0, 1080, ((0, '16224E'), (1, '0A1030'))); c.fill(); BR, BD, TR = rgb('5C3A56'), rgb('4A2E4C'), rgb('8A86B4')
        for x0, w in ((214, 260), (1446, 330)):      # two low wings
            rr(c, x0, 690, w, 176, 4); fill_stroke(c, BD, 10); rr(c, x0 - 12, 674, w + 24, 26, 6); fill_stroke(c, TR, 9)
            for j in range(3 if w > 300 else 2): xx = x0 + 32 + j * 98; rr(c, xx, 734, 66, 66, 4); fill_stroke(c, rgb('1B2656'), 7); line(c, [(xx + 33, 734), (xx + 33, 800)], 4, INK)
        rr(c, 460, 548, 1000, 318, 4); fill_stroke(c, BR, 12); [line(c, [(470, y), (1450, y)], 3, BD) for y in range(776, 866, 18)]; rr(c, 440, 524, 1040, 34, 8); fill_stroke(c, TR, 10)
        for i in range(6):      # the row of high windows of the gym, with two hundred flashlights behind it
            x = 496 + i * 157; v = win(i); g = mix(rgb('22306A'), rgb('FFF1B8'), v)
            if v > .02: poly(c, [(x + 6, 600), (x + 137, 600), (x + 215 + (i - 2.5) * 40, 60), (x - 70 + (i - 2.5) * 40, 60)]); grad(c, 0, 600, 0, 120, ((0, (1, .95, .72), .16 * v), (1, (1, .95, .72), 0))); c.fill(); glow(c, x + 71, 660, 210, rgb('FFE9A0'), .62 * v)
            rr(c, x, 596, 143, 128, 5); fill_stroke(c, g, 10); [line(c, [(x + q, 596), (x + q, 724)], 5, INK) for q in (48, 95)]; line(c, [(x, 660), (x + 143, 660)], 5, INK)
        rr(c, 868, 752, 184, 114, 4); fill_stroke(c, rgb('B8434C'), 10); line(c, [(960, 752), (960, 866)], 7, INK); [(rr(c, q, 772, 34, 44, 3), fill_stroke(c, mix(rgb('22306A'), rgb('FFF1B8'), .5 * all_), 5)) for q in (898, 988)]; rr(c, 820, 868, 280, 16, 4); fill_stroke(c, TR, 7)
        glow(c, 960, 905, 700, rgb('FFE9A0'), .26 * all_); poly(c, [(860, 886), (1060, 886), (1250, 1200), (670, 1200)]); fillc(c, '2A3566', .8)
        line(c, [(350, 870), (350, 380)], 15, INK); line(c, [(350, 870), (350, 380)], 7, TR); c.arc(350, 372, 11, 0, 2 * math.pi); fill_stroke(c, SUN, 5); w_ = [(350 + i * 17, 392 + 7 * math.sin(t * 3 - i * .7) * min(1, i / 3)) for i in range(9)]; poly(c, w_ + [(x, y + 84) for x, y in w_[::-1]]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, EMBER, 8); owl3(c, 418, 474, 62, t)
        c.save(); c.translate(1600, 900); rr(c, -190, -150, 380, 130, 18); fill_stroke(c, mix(SUN, INK, .22), 10); [(rr(c, -170 + i * 62, -132, 48, 44, 5), fill_stroke(c, mix(rgb('22306A'), rgb('FFF1B8'), .25 * all_), 6)) for i in range(5)]; line(c, [(-186, -62), (186, -62)], 6, INK); text(c, 'SCHOOL BUS', -6, -42, 22, INK); rr(c, 150, -96, 62, 76, 10); fill_stroke(c, mix(SUN, INK, .22), 9); [(c.arc(q, -14, 30, 0, 2 * math.pi), fill_stroke(c, rgb('22284E'), 10), c.arc(q, -14, 9, 0, 2 * math.pi), fillc(c, TR)) for q in (-110, 110)]; c.restore()
