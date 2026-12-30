"""The rooms of Knocking Cave (Long 11), painted once on four sheets each (see cavelight.py): 'hall' the room so big that no light gets to the other side, with a hole in its roof; 'door' the low part; 'stream'; 'knock' where it knocks;
'ledge' where they sit on the first two nights, with a pool; 'throat' something that seems to breathe; 'climb' the way up, with a low one and a step; 'crystal' the pretty one; 'echo' a wall and a hole; 'low2' the way back; 'falls' the loud part;
'popcorn', 'bacon', 'straws', 'milk': stone that is called after something to eat. INFO11[room] says where things are in it."""
from cavelight import *
INFO11 = {}
def folds(p, x0, x1, y0, y1, n, cols, z=.97, seed=1, k=1.0, ink='4A2C4E', bend=40, lw=4, gl=.5):
    """A far wall like a heavy curtain."""
    R = random.Random(seed); w = (x1 - x0) / n
    for i in list(range(0, n, 2)) + list(range(1, n, 2)):
        x = x0 + w * (i + .5) + R.uniform(-.12, .12) * w; ww = w * R.uniform(1.15, 1.5); a, b, d = [R.uniform(-bend, bend) for _ in range(3)]
        def path(c, x=x, ww=ww, a=a, b=b, d=d): c.new_path(); c.move_to(x - ww / 2, y0 - 20); c.curve_to(x - ww * .44 + a, lerp(y0, y1, .33), x - ww * .54 + b, lerp(y0, y1, .66), x - ww * .46 + d, y1); c.line_to(x + ww * .48 + d, y1); c.curve_to(x + ww * .52 + b, lerp(y0, y1, .66), x + ww * .42 + a, lerp(y0, y1, .33), x + ww / 2, y0 - 20); c.close_path()
        p.shape(path, [(j / (len(cols) - 1), q) for j, q in enumerate(cols)], z - .0025 * i, ('x', x - ww / 2, x + ww / 2, min(1, ww / 2 / HB) * k), lw, .35, gl, ink=ink)
def ground(p, P, cols, z, up=1.0, lw=7, amp=12, seed=1, rough=.25, step=46):
    y = min(q[1] for q in P); Q_ = P + [(p.w + 80, p.h + 80), (-80, p.h + 80)]; return p.rock(Q_, [(j / (len(cols) - 1), q) for j, q in enumerate(cols)], z, ('up', y - 30, p.h, up), lw, amp, seed, rough, step=step)
def roof(p, P, cols, z, k=1.0, lw=7, amp=12, seed=1, rough=.3):
    y = max(q[1] for q in P); Q_ = [(-80, -80), (p.w + 80, -80)] + P[::-1]; return p.rock(Q_, [(j / (len(cols) - 1), q) for j, q in enumerate(cols)], z, ('down', -80, y + 30, k), lw, amp, seed, rough)
def back(p, cols): p.rock([(-60, -60), (p.w + 60, -60), (p.w + 60, p.h + 60), (-60, p.h + 60)], [(j / (len(cols) - 1), q) for j, q in enumerate(cols)], 1.0, None, 0, 0, 1, .4)
def cracks(p, L_, col='4A2C40', w=5, gl=.7): [p.mark(q, w, col, .75, gl) for q in L_]
def boulder(p, x, y, w, h, z, cols=('E9B98E', 'B87A66'), seed=1, lw=6):
    """A round stone that lies on the ground at (x, y)."""
    R = random.Random(seed); j = [R.uniform(.88, 1.1) for _ in range(6)]
    def path(c): c.new_path(); c.move_to(x - w * .5, y + 4); c.curve_to(x - w * .62 * j[0], y - h * .5, x - w * .42 * j[1], y - h * 1.0, x - w * .06, y - h * j[2]); c.curve_to(x + w * .34 * j[3], y - h * 1.04, x + w * .62 * j[4], y - h * .52, x + w * .5, y + 4); c.close_path()
    p.shape(path, [(0, cols[0]), (1, cols[1])], z, ('o', x - w * .08, y - h * .55, max(w, h) * .62, min(1, w * .45 / HB)), lw, .2); p.mark([(x - w * .2, y - h * .72), (x + w * .02, y - h * .80), (x + w * .18, y - h * .70)], 4, 'FFE6C4', .5)
# ---------------- the big room ----------------
def r_hall(p):
    w, h = p.w, p.h; back(p, ('3E2A56', '74486C', 'A2686A')); folds(p, -80, w + 80, 0, 1130, 12, ('4A3060', '8A5872', 'C08872'), .98, 3)
    R = random.Random(8)
    for i in range(18): x = R.uniform(0, w); p.stal(x, R.uniform(70, 150), R.uniform(26, 66), R.uniform(130, 380), .90, [(0, '6E4A6C'), (1, 'CF9680')], i, 4)
    # a curtain of stone and an organ of pipes on the far side
    for i in range(9): x = 1840 + i * 58; p.stal(x, 250 + 18 * abs(i - 4), 62, 560 - 46 * abs(i - 4) + 30 * (i % 2), .86, [(0, '9A6474'), (.6, 'E0AE8C'), (1, 'FFE2BC')], i + 40, 4)
    ground(p, [(-60, 1060), (600, 1010), (1400, 1040), (2300, 1005), (w + 60, 1050)], ('D49A78', 'A66C5E'), .78, .8, 6, 10, 3)
    for i in range(12): x = R.uniform(60, w - 60); p.mite(x, R.uniform(1045, 1090), R.uniform(60, 120), R.uniform(90, 280), .74, None, i, 5)
    # the hole in the roof, and stone that hangs round it
    p.column(660, 70, 1130, 170, .56, 1); p.column(2440, 50, 1160, 215, .50, 4)
    for x, ww, hh, s in ((300, 120, 350, 2), (900, 100, 300, 5), (1130, 84, 210, 6), (1960, 92, 250, 7), (2190, 110, 340, 8), (2760, 130, 420, 9)): p.stal(x, 70, ww, hh, .50, None, s)
    ground(p, [(-60, 1190), (480, 1160), (1100, 1215), (1700, 1180), (2400, 1220), (w + 60, 1175)], ('F4CBA0', 'D2946E', '8A585C'), .36, 1, 7, 12, 8)
    roof(p, [(-60, 90), (330, 140), (860, 80), (1300, 120), (1420, 60), (1640, 60), (1760, 125), (2250, 70), (2600, 130), (w + 60, 80)], ('4A3060', '8A5C70'), .42, 1, 7, 12, 9)
    def hole(c): oval(c, 1530, 74, 128, 40, .03)
    p.shape(hole, '0C1236', .60, None, 8, 0, 1.0); p.info = dict(hole=(1530, 74), floor=1190); boulder(p, 1210, 1240, 190, 120, .30, seed=4); boulder(p, 2080, 1236, 150, 90, .30, seed=7)
# ---------------- the low part ----------------
def r_door(p):
    w, h = p.w, p.h; back(p, ('5A3C44', '7A5450')); folds(p, -80, w + 80, 100, 900, 9, ('6A4650', '9A6A5C', 'B88468'), .92, 5, .8)
    ground(p, [(-60, 720), (380, 735), (760, 800), (1100, 822), (1460, 800), (1820, 735), (w + 60, 715)], ('E8B98C', 'C08A66', '7A5250'), .42, 1, 8, 9, 2)
    roof(p, [(-60, 250), (300, 285), (620, 470), (900, 610), (1100, 632), (1330, 606), (1600, 460), (1900, 290), (w + 60, 240)], ('5A3A48', '8E6054', 'C08A66'), .40, 1, 8, 12, 6)
    for x, y, ww, hh, s in ((420, 372, 46, 90, 3), (520, 420, 34, 60, 4), (1700, 408, 44, 100, 5), (1790, 356, 36, 70, 8)): p.stal(x, y - 8, ww, hh, .39, None, s, 5)
    boulder(p, 210, 770, 210, 110, .36, seed=2); boulder(p, 1960, 765, 170, 90, .36, seed=5); p.info = dict(low=(1100, 632, 822))
# ---------------- the little stream ----------------
def r_stream(p):
    w, h = p.w, p.h; back(p, ('3A3454', '5E4C66')); folds(p, -80, w + 80, 0, 800, 10, ('463C60', '7A6272', 'A88676'), .95, 9)
    for i in range(12): x = random.Random(i).uniform(0, w); p.stal(x, 90, 30 + 6 * (i % 5), 120 + 40 * (i % 4), .84, [(0, '6A5468'), (1, 'C49C84')], i, 4)
    ground(p, [(-60, 700), (500, 672), (1100, 690), (1700, 668), (w + 60, 700)], ('C49878', '94706A'), .70, .8, 6, 10, 3)
    for x, hh, s in ((180, 180, 1), (760, 130, 2), (1380, 210, 3), (1980, 150, 4)): p.mite(x, 712, 90, hh, .66, None, s, 5)
    roof(p, [(-60, 110), (420, 150), (980, 100), (1500, 160), (w + 60, 105)], ('443858', '7E6470'), .48, 1, 7, 12, 6)
    ground(p, [(-60, 930), (460, 905), (1000, 940), (1600, 908), (w + 60, 935)], ('EBC09A', 'C08C6C', '7C5658'), .34, 1, 7, 12, 8); p.info = dict(bed=(712, 930))
# ---------------- where it knocks ----------------
def r_knock(p):
    w, h = p.w, p.h; back(p, ('5C3440', '8A5048')); folds(p, -80, w + 80, 0, 900, 9, ('6E3E4A', 'A8604E', 'D28A5E'), .95, 12)
    for i in range(12): x = random.Random(i + 30).uniform(0, w); p.stal(x, 100, 34 + 7 * (i % 4), 110 + 46 * (i % 4), .84, [(0, '8A5450'), (1, 'E0A070')], i, 4)
    ground(p, [(-60, 830), (600, 800), (1300, 815), (1900, 790), (w + 60, 820)], ('DE9E70', 'A86A56'), .62, .8, 6, 10, 3)
    # the rock he does not see: it hangs in the way at the height of his head
    p.rock([(620, -60), (1250, -60), (1230, 180), (1160, 330), (1060, 452), (930, 470), (820, 400), (740, 250), (650, 120)], [(0, '7E4A4C'), (1, 'D8965F')], .44, ('x', 620, 1250, 1), 8, 10, 5, .3)
    roof(p, [(-60, 150), (400, 120), (700, 90), (1240, 90), (1700, 140), (w + 60, 110)], ('5C3440', '9A5A4E'), .46, 1, 7, 12, 6)
    ground(p, [(-60, 960), (700, 935), (1400, 965), (w + 60, 940)], ('F2C08E', 'CE8E62', '84534E'), .34, 1, 7, 12, 8)
    # the drum of stone, and the thing that drips on it
    p.stal(1690, 118, 120, 300, .32, None, 21, 7); p.mite(1690, 962, 330, 300, .30, [(0, 'FFEBCB'), (.4, 'F0C396'), (1, 'B87A5E')], 5, 8, top=.62); p.mark([(1590, 700), (1640, 676), (1740, 676), (1792, 700)], 6, 'B87A5E', .8, .6); p.info = dict(low=(985, 470), tip=(1690, 418), drum=(1690, 668))
# ---------------- their ledge ----------------
def r_ledge(p):
    w, h = p.w, p.h; back(p, ('46304E', '74484E')); folds(p, -80, w + 80, 0, 930, 9, ('563A58', '94605E', 'C08466'), .92, 17)
    for i in range(14): x = random.Random(i + 60).uniform(0, w); p.stal(x, 90, 30 + 8 * (i % 4), 100 + 50 * (i % 4), .82, [(0, '74505C'), (1, 'D69E7C')], i, 4)
    p.column(230, 60, 900, 170, .56, 7); p.mite(1980, 900, 170, 330, .56, None, 3); p.mite(1840, 905, 100, 190, .54, None, 6)
    roof(p, [(-60, 120), (500, 90), (1100, 140), (1700, 85), (w + 60, 125)], ('46304E', '86586A'), .46, 1, 7, 12, 6)
    ground(p, [(-60, 830), (420, 812), (1000, 822), (1430, 818), (1500, 860), (1560, 940), (1680, 966), (w + 60, 975)], ('F0C094', 'CC9068', '7E504E'), .34, 1, 8, 9, 8); p.info = dict(floor=836, pool=(1870, 992))
# ---------------- something is breathing ----------------
def r_throat(p):
    w, h = p.w, p.h; cx = w / 2; back(p, ('0A0614', '0A0614')); R = random.Random(4)
    for i, (rx, ry, z, a, b) in enumerate(((250, 180, .97, '2E1C38', '3A2440'), (380, 280, .86, '4A2C46', '5C364A'), (540, 390, .72, '6E4050', '84504E'), (740, 520, .56, '98604E', 'B4785C'), (980, 690, .40, 'C08864', 'D8A274'))):
        def path(c, rx=rx, ry=ry, i=i):
            c.new_path(); c.rectangle(-60, -60, w + 120, h + 120); n = 22; pts = [(cx + rx * (1 + .05 * math.sin(k * 3.1 + i)) * math.cos(2 * math.pi * k / n), h * .50 + ry * (1 + .06 * math.cos(k * 2.3 + i * 2)) * math.sin(2 * math.pi * k / n)) for k in range(n)][::-1]
            m = [((pts[k][0] + pts[(k + 1) % n][0]) / 2, (pts[k][1] + pts[(k + 1) % n][1]) / 2) for k in range(n)]; c.move_to(*m[-1])
            for k in range(n): c.curve_to(lerp(m[k - 1][0], pts[k][0], .6), lerp(m[k - 1][1], pts[k][1], .6), lerp(m[k][0], pts[k][0], .6), lerp(m[k][1], pts[k][1], .6), *m[k])
            c.close_path()
        p.A.set_fill_rule(cairo.FILL_RULE_WINDING); p.shape(path, [(0, a), (1, b)], z, ('y', h * .5 - ry * 1.3, h * .5 + ry * 1.3, 1), 7, .3)
        if i >= 2:
            for k in range(3 + i): u = (k + .5) / (3 + i) * 2 - 1; x = cx + u * rx * .74; yy = ry * math.sqrt(max(.02, 1 - (u * .76) ** 2)); p.stal(x, h * .5 - yy - 6, 34 + 14 * i, 60 + 26 * i + 20 * (k % 2), z - .01, None, k + i * 7, 5); p.mite(x + 20, h * .5 + yy + 8, 40 + 14 * i, 44 + 20 * i + 16 * (k % 2), z - .01, None, k + i * 5, 5)
# ---------------- the way up ----------------
def r_climb(p):
    w, h = p.w, p.h; back(p, ('3C3450', '6A5058')); folds(p, -80, w + 80, 0, 1100, 11, ('4A4060', '80646A', 'B08C72'), .94, 21)
    for i in range(12): x = random.Random(i + 90).uniform(0, w); p.stal(x, 60, 30 + 8 * (i % 4), 90 + 40 * (i % 4), .84, [(0, '6E5866'), (1, 'CFA486')], i, 4)
    ground(p, [(-60, 1090), (380, 1070), (700, 1000), (980, 980), (1300, 900), (1650, 870), (2000, 760), (w + 60, 700)], ('E6BA90', 'BE8C6C', '745054'), .44, 1, 8, 10, 8)
    p.rock([(1080, -60), (1620, -60), (1600, 160), (1530, 330), (1430, 402), (1300, 392), (1210, 280), (1120, 120)], [(0, '6A5060'), (1, 'CC9A74')], .42, ('x', 1080, 1620, 1), 8, 10, 5, .3)
    roof(p, [(-60, 170), (500, 130), (1080, 90), (1640, 80), (2050, 130), (w + 60, 100)], ('463C58', '86686E'), .46, 1, 7, 12, 6); boulder(p, 420, 1096, 200, 120, .38, seed=3); boulder(p, 1830, 846, 160, 90, .38, seed=6); p.info = dict(low=(1365, 402))
# ---------------- the pretty one ----------------
CRY = (('FFFFFF', 'CFE6FF', '8FB6F0'), ('FFF4FB', 'FFC8E6', 'E08ACB'), ('F4FFFF', 'B8F0F4', '6CC6DC'), ('FFFDF0', 'FFE9B8', 'E8BC78'))
def crystal11(p, x, y, L_, w, a, z, kind=0, lw=4):
    """One crystal: a prism with a point, from (x, y) in direction a."""
    ca, sa = math.cos(a), math.sin(a); nx, ny = -sa, ca; P = lambda u, v: (x + ca * L_ * u + nx * w * v, y + sa * L_ * u + ny * w * v); hi, mid, lo = CRY[kind]
    def out(c): poly(c, [P(0, -.42), P(.80, -.5), P(1.0, .02), P(.80, .5), P(0, .42)])
    p.shape(out, mid, z, ('x', x + ca * L_ * .5 - w, x + ca * L_ * .5 + w, .25), lw, .02, 1.0, ink='5A5C98')
    for v0, v1, col, al in ((-.5, -.12, hi, .95), (.18, .5, lo, .80)): poly(p.A, [P(.0, v0 * .84), P(.80, v0), P(1.0, .02), P(.80, v1), P(0, v1 * .84)]); fillc(p.A, col, al)
    p.mark([P(0, -.10), P(.80, -.12), P(1.0, .02)], max(1.5, w * .06), '5A5C98', .5, .5); return P(.62, -.05)
def cluster11(p, x, y, r, a0, spread, n, z, seed=0, kinds=(0, 0, 1, 2)):
    R = random.Random(seed); out = []
    for i in sorted(range(n), key=lambda i: abs(i - n / 2), reverse=True):
        a = a0 + spread * ((i + .5) / n - .5) + R.uniform(-.06, .06); L_ = r * R.uniform(.62, 1.05) * (1 - .35 * abs((i + .5) / n - .5)); out.append(crystal11(p, x + R.uniform(-.14, .14) * r, y + R.uniform(-.06, .06) * r, L_, L_ * R.uniform(.17, .25), a, z - .002 * i, R.choice(kinds), 3.5 if r < 120 else 5))
    return out
def r_crystal(p):
    w, h = p.w, p.h; back(p, ('3A2E58', '6A4C74')); folds(p, -80, w + 80, 0, 1100, 11, ('4A3C6C', '7C5E84', 'A8848C'), .95, 23, gl=.35); R = random.Random(77); S = []
    for i in range(34):      # far, small
        x, y = R.uniform(40, w - 40), R.uniform(150, 940); S += cluster11(p, x, y, R.uniform(40, 86), R.uniform(0, 2 * math.pi), 2.4, R.randint(4, 6), .86, i)
    ground(p, [(-60, 1010), (600, 985), (1200, 1000), (1900, 975), (w + 60, 1005)], ('CFA6A0', '9A7484'), .66, .8, 6, 10, 3)
    for x, y, r, a, sp, n, s in ((150, 1010, 240, -1.35, 1.9, 8, 1), (520, 1005, 170, -1.7, 1.8, 7, 2), (1960, 995, 250, -1.8, 1.9, 9, 3), (2290, 1010, 200, -1.5, 1.9, 7, 4), (1640, 1000, 120, -1.5, 1.6, 6, 5), (880, 1002, 110, -1.6, 1.8, 6, 6)): S += cluster11(p, x, y, r, a, sp, n, .54, s + 50)
    for x, y, r, a, sp, n, s in ((330, 70, 230, 1.7, 1.9, 9, 7), (800, 60, 300, 1.55, 1.8, 11, 8), (1300, 50, 340, 1.6, 2.0, 12, 9), (1800, 60, 280, 1.5, 1.8, 10, 10), (2200, 70, 240, 1.4, 1.9, 9, 11)): S += cluster11(p, x, y, r, a, sp, n, .50, s + 70)
    roof(p, [(-60, 90), (500, 60), (1100, 90), (1700, 55), (w + 60, 90)], ('3A2E58', '74587C'), .46, 1, 7, 12, 6)
    ground(p, [(-60, 1110), (640, 1085), (1300, 1105), (w + 60, 1080)], ('EFC8AC', 'C4947E', '745264'), .32, 1, 8, 10, 8); p.info = dict(sparks=S, floor=1110)
# ---------------- a wall, and a hole ----------------
def r_echo(p):
    w, h = p.w, p.h; back(p, ('1A1230', '1A1230'))
    for i, (rx, ry, z) in enumerate(((90, 130, 1.0), (150, 200, .92), (220, 270, .80), (300, 350, .68))): p.rock([(2140 - rx, 640), (2140 - rx * .7, 640 - ry * .8), (2140, 640 - ry), (2140 + rx * .7, 640 - ry * .8), (2140 + rx, 640), (2140 + rx * .9, 900), (2140 - rx * .9, 900)][::1], '6A4A70', z, None, 6, 8, i, .3) if False else None
    folds(p, -80, 1500, 0, 1000, 5, ('5A3A62', '925F74', 'B27A64'), .46, 5, 1, gl=.8); cracks(p, [[(210, 240), (260, 330), (235, 430), (300, 520)], [(620, 160), (590, 260), (650, 350)], [(980, 420), (1030, 520), (1000, 640)], [(400, 640), (470, 700), (450, 800)], [(800, 640), (760, 730), (820, 800)]])
    # the tunnel on the right: rings that get smaller
    for i in range(7): u = i / 6; rx, ry = lerp(560, 120, u ** .7), lerp(470, 110, u ** .7); cx, cy = 2230 + 60 * u, 560 + 40 * u; (lambda rx=rx, ry=ry, cx=cx, cy=cy, i=i: p.shape(lambda c: oval(c, cx, cy, rx, ry), [(0, ('6E4A72', '5E3E66', '4E325A', '40284E', '321E42', '241536', '140A22')[i]), (1, ('A87068', '8E5C60', '744A58', '5A384E', '422842', '2C1A34', '140A22')[i])], .44 + .09 * i, None, 7, .3, .9))()
    p.rock([(1470, -60), (1760, -60), (1720, 140), (1660, 420), (1680, 760), (1760, 1000), (1470, 1000)], [(0, '6A4668'), (1, 'B27A64')], .40, ('x', 1470, 1760, 1), 7, 10, 3, .3)
    roof(p, [(-60, 110), (600, 80), (1300, 120), (1900, 70), (2500, 110), (w + 60, 90)], ('4A3060', '8A5C70'), .36, 1, 7, 12, 9); ground(p, [(-60, 960), (700, 935), (1500, 965), (2200, 940), (w + 60, 965)], ('F0C49C', 'C88E6C', '80545A'), .32, 1, 8, 10, 8); p.info = dict(hole=(2230, 560))
# ---------------- the way back, by ear ----------------
def r_low2(p):
    w, h = p.w, p.h; back(p, ('2E2444', '5A4458')); folds(p, -80, w + 80, 0, 1000, 12, ('46365E', '7C5C70', 'AC8070'), .90, 31, gl=.7)
    for i in range(16): x = random.Random(i + 130).uniform(0, w); p.stal(x, 80, 30 + 8 * (i % 4), 90 + 50 * (i % 4), .80, [(0, '6E5064'), (1, 'D0A084')], i, 5)
    p.column(420, 60, 900, 130, .56, 11); p.column(2520, 60, 900, 150, .56, 14); p.mite(900, 905, 110, 210, .56, None, 4); p.mite(2160, 905, 120, 250, .56, None, 9)
    p.rock([(1400, -60), (1960, -60), (1940, 160), (1860, 360), (1760, 436), (1620, 430), (1520, 320), (1440, 140)], [(0, '6A4A60'), (1, 'CC9A74')], .42, ('x', 1400, 1960, 1), 8, 10, 5, .3); cracks(p, [[(1560, 80), (1600, 180), (1580, 270)], [(1760, 120), (1740, 230), (1800, 320)]])
    roof(p, [(-60, 110), (600, 80), (1380, 90), (1980, 90), (2600, 120), (w + 60, 90)], ('3E3056', '7E5E6E'), .46, 1, 7, 12, 6); ground(p, [(-60, 930), (800, 905), (1700, 930), (w + 60, 905)], ('EEC298', 'C48E6C', '785056'), .32, 1, 8, 10, 8); p.info = dict(low=(1690, 436))
# ---------------- the loud part ----------------
def r_falls(p):
    w, h = p.w, p.h; back(p, ('1C2446', '3A4468')); folds(p, -80, w + 80, 0, h, 12, ('2C3560', '4E5A84', '6E7696'), .96, 41, ink='1E2446')
    p.rock([(-80, -80), (900, -80), (860, 300), (820, 560), (780, 760), (-80, 780)], [(0, '3E4470'), (1, '8088A6')], .70, ('x', -80, 900, 1), 7, 14, 3, .4); p.rock([(1500, -80), (w + 80, -80), (w + 80, 780), (1640, 760), (1590, 540), (1540, 300)], [(0, '3E4470'), (1, '8088A6')], .70, ('x', 1500, w + 80, 1), 7, 14, 5, .4)
    cracks(p, [[(200, 180), (260, 300), (230, 420)], [(520, 120), (490, 250), (560, 380)], [(1800, 160), (1850, 290), (1810, 420)], [(2140, 220), (2090, 340), (2160, 460)]], '232A50')
    p.rock([(-80, 770), (700, 752), (1200, 772), (1700, 750), (w + 80, 772), (w + 80, 870), (1900, 900), (1250, 880), (600, 905), (-80, 880)], [(0, 'C4C4D2'), (.3, '8C90AE'), (1, '444C78')], .42, ('y', 740, 900, 1), 8, 10, 8, .25); p.info = dict(path=772)
    roof(p, [(-60, 60), (600, 90), (1200, 40), (1800, 90), (w + 60, 60)], ('1C2446', '4A527E'), .46, 1, 7, 12, 6)
# ---------------- things to eat that are stone ----------------
def r_popcorn(p):
    w, h = p.w, p.h; back(p, ('8A5C4C', 'A8745A')); R = random.Random(3)
    for i in range(330):
        u = i / 330; x, y = R.uniform(-30, w + 30), R.uniform(-30, h + 30); r = R.uniform(26, 58); k = R.randint(3, 5); z = .8 - .5 * u; cols = R.choice((('FFF3D8', 'E8BE8A'), ('FFEBC4', 'DDA874'), ('FFF8E6', 'F0CC9C')))
        for j in range(k): a = 2 * math.pi * j / k + R.uniform(-.3, .3); qx, qy, q = x + math.cos(a) * r * .55, y + math.sin(a) * r * .55, r * R.uniform(.55, .78); p.shape(lambda c, qx=qx, qy=qy, q=q: disc(c, qx, qy, q), [(0, cols[0]), (1, cols[1])], z, ('o', qx, qy, q, min(1, q / HB * 1.4)), 4, .1, ink='6A4030')
def r_bacon(p):
    w, h = p.w, p.h; back(p, ('6A3C44', '8A5048')); folds(p, -80, w + 80, 0, h, 9, ('5C3440', '7E4A4C', '9A6052'), .95, 3)
    for n, (x, y, L_, s) in enumerate(((300, -30, 900, 1), (820, -40, 1010, 2), (1350, -30, 860, 3), (1780, -40, 960, 4))):
        def wave(v, x=x, s=s): return x + 60 * math.sin(v * 7 + s) + 26 * math.sin(v * 15 + s * 2)
        N_ = 30; W_ = [0, .16, .30, .48, .60, .78, 1.0]; C_ = ['FFD9C0', 'C8483E', 'F6A888', 'A8322E', 'FFE4CC', 'D65A48']; wd = 250
        def path(c, L_=L_, y=y, wave=wave, wd=wd): c.new_path(); [c.line_to(wave(i / N_) + wd * .5 + 16 * math.sin(i * 1.3), y + L_ * i / N_) for i in range(N_ + 1)]; [c.line_to(wave(i / N_) - wd * .5 + 16 * math.sin(i * 1.7), y + L_ * i / N_) for i in range(N_, -1, -1)]; c.close_path()
        p.shape(path, 'E88A6A', .5 - .04 * n, ('x', x - 160, x + 160, .8), 8, .1, ink='5A2028'); p.A.save(); path(p.A); p.A.clip()
        for a, b, col in zip(W_, W_[1:], C_): p.A.new_path(); [p.A.line_to(wave(i / N_) + wd * (a - .5) * 1.12 + 9 * math.sin(i * .9 + a * 9), y + L_ * i / N_) for i in range(N_ + 1)]; [p.A.line_to(wave(i / N_) + wd * (b - .5) * 1.12 + 9 * math.sin(i * .9 + b * 9), y + L_ * i / N_) for i in range(N_, -1, -1)]; p.A.close_path(); fillc(p.A, col)
        p.A.restore(); path(p.A); p.A.set_source_rgb(*rgb('5A2028')); p.A.set_line_width(8); p.A.stroke()
    roof(p, [(-60, 90), (500, 60), (1100, 100), (w + 60, 60)], ('4A2C40', '8A5450'), .3, 1, 8, 10, 4)
def r_straws(p):
    w, h = p.w, p.h; back(p, ('4A3A66', '7A5E80')); folds(p, -80, w + 80, 0, h, 9, ('4A3A66', '6E5480', '8E7090'), .95, 6); R = random.Random(9)
    for i in range(120):
        u = i / 120; x = R.uniform(20, w - 20); L_ = R.uniform(180, 760) * lerp(.7, 1, u); ww = lerp(12, 24, u); z = .85 - .5 * u; p.shape(lambda c, x=x, L_=L_, ww=ww: rr(c, x - ww / 2, 40, ww, L_, ww * .2), [(0, 'E8D8E8'), (1, 'FFFDF6')], z, ('x', x - ww / 2, x + ww / 2, .16), 4, .02, ink='5A4474'); p.mark([(x - ww * .16, 60), (x - ww * .16, 30 + L_ * .96)], ww * .16, 'FFFFFF', .8)
    roof(p, [(-60, 120), (500, 90), (1100, 130), (w + 60, 95)], ('3A2C52', '7A5C78'), .3, 1, 8, 10, 4)
def r_milk(p):
    w, h = p.w, p.h; back(p, ('5E4668', '84647A')); folds(p, -80, w + 80, 0, h, 8, ('5E4668', '84647A', 'A8848C'), .95, 8); R = random.Random(4)
    for n, (y0, z, cols, amp) in enumerate(((560, .62, ('F2EEFA', 'D9D3EA'), 90), (430, .48, ('FFFFFF', 'E4DEF2'), 110), (270, .34, ('FFFFFF', 'EFEAF8'), 100))):      # three thick coats, each with drops at its edge
        N_ = 9; xs = [-90 + (w + 180) * i / N_ for i in range(N_ + 1)]; ys = [y0 + R.uniform(-60, 60) for _ in xs]; dr = [R.uniform(.5, 1.0) * amp * (2.1 if R.random() < .35 else 1) for _ in xs]
        def path(c, xs=xs, ys=ys, dr=dr):
            c.new_path(); c.move_to(xs[0], -90); c.line_to(xs[-1], -90); c.line_to(xs[-1], ys[-1])
            for i in range(N_, 0, -1): x1, x0 = xs[i], xs[i - 1]; m = (x0 + x1) / 2; d = dr[i]; c.curve_to(x1 - 8, ys[i] + d * 1.3, m + 34, ys[i] + d * 1.5, m, ys[i] + d * .30); c.curve_to(m - 26, ys[i - 1] - 20, x0 + 30, ys[i - 1] - 26, x0, ys[i - 1])
            c.close_path()
        p.shape(path, [(0, cols[0]), (1, cols[1])], z, ('down', -90, y0 + amp * 1.6, .8), 7, .5, ink='8A7EA4')
        for i in range(1, N_ + 1): m = (xs[i] + xs[i - 1]) / 2 + 60; p.mark([(m + 40, ys[i] + dr[i] * .2), (m + 52, ys[i] + dr[i] * .62)], 12, 'FFFFFF', .9)
        for _ in range(14): x, y, r = R.uniform(40, w - 40), R.uniform(30, y0 - 40), R.uniform(40, 90); p.relief(x, y, r, .30)
    ground(p, [(-60, 990), (700, 970), (w + 60, 995)], ('F0C8AC', 'B88A7C'), .22, 1, 8, 10, 4); p.info = {}
ROOMS11.update(hall=(3000, 1500, r_hall, 1), door=(2200, 1100, r_door, 2), stream=(2200, 1100, r_stream, 3), knock=(2200, 1100, r_knock, 4), ledge=(2200, 1100, r_ledge, 5), throat=(1920, 1080, r_throat, 6), climb=(2400, 1200, r_climb, 7), crystal=(2400, 1250, r_crystal, 8), echo=(2900, 1100, r_echo, 9), low2=(3000, 1100, r_low2, 10), falls=(2400, 1200, r_falls, 11),
    popcorn=(1920, 1080, r_popcorn, 12), bacon=(1920, 1080, r_bacon, 13), straws=(1920, 1080, r_straws, 14), milk=(1920, 1080, r_milk, 15))
if __name__ == '__main__':      # python3 -c "import widescreen, runpy, sys; sys.argv = ['x', 'out.jpg', 'hall']; runpy.run_path('caverooms.py', run_name='__main__')"
    import sys, time
    names = sys.argv[2:] or list(ROOMS11); out = []
    for n in names:
        t0 = time.time(); w, h = ROOMS11[n][:2]; z = min(1.0, W / w * 1.0, 1.0); z = max(W / w, H / h); cam = (w / 2, h / 2, z)
        def draw(c, t, n=n, cam=cam, w=w, h=h):
            if t < 1: show11(c, n, cam, [lamp11(w * .45, h * .60, .30, power=1.2, r=900)], amb=(.20, .15, .30))
            else: show11(c, n, cam, [], [pulse11(w * .40, h * .72, 0, (1.0, .36, .62), 1.2, reach=2400)], .95, amb=(.03, .03, .07), lines=1.4)
        s, c = surface()
        for t in (0, 1): draw(c, t); s.flush(); out.append(cv2.resize(np.frombuffer(s.get_data(), np.uint8).reshape(H, -1, 4)[:, :W, :3], None, fx=.42, fy=.42, interpolation=cv2.INTER_AREA))
        print(n, round(time.time() - t0, 2), 's')
    k = 4; out += [np.zeros_like(out[0])] * (-len(out) % k); cv2.imwrite(sys.argv[1], np.vstack([np.hstack(out[i:i + k]) for i in range(0, len(out), k)]), [1, 88])
