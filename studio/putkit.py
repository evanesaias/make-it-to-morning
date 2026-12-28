"""Widescreen set pieces for Long 7 (Stay Put): a night sea cut out of paper (flat bands, waves with one bright side) in sixteen kinds of light, a small red fishing boat with big white letters from the side,
the front, above, on deck and in her wheelhouse, a red buoy with a light, a number and a cormorant who lives on it, a lighthouse that may have legs, a harbor on a hill, a sea chart that comes alive in ink,
the lightship, eleven boats and their people, a row of rocks called the Molars, over and under water. Use after `import widescreen`."""
from raftkit import *
from runstory import bow, RIB
RED, RED_D, CREAM, NAVY = rgb('D8343C'), rgb('A8222E'), rgb('FFF3DC'), rgb('1B2450')
# ---------------- light: sky and sea are bands of flat colour ----------------
S7 = {
 'dock':   dict(sky=('2E3F84', '5E4C96', 'A8578E', 'E87A6E', 'FFB070', 'FFD996'), sea=('F0A67E', 'B96C80', '7A4E84', '463C76', '242A5A'), crest='FFE9BC', k=.97, tint='3A2A5E', st=0),
 'one':    dict(sky=('050C20', '08183A', '0D2750', '153A68', '205282', '35709A'), sea=('2C6A92', '1E4F7A', '143A62', '0C2749', '07162E'), crest='B8E4F0', k=.70, tint='0A1A3C', st=1),
 'grey':   dict(sky=('8FAEBE', 'A6C0CA', 'BCD0D4', 'D0DEDC', 'E4EAE0'), sea=('A9C6CC', '7FA6B2', '588694', '3A6878', '22485A'), crest='FFFFFF', k=1.0, tint='2A4C60', st=0),
 'eve':    dict(sky=('2A2C62', '4E3A7A', '8A4A82', 'CC6A74', 'F09A68', 'FFC884'), sea=('E09070', 'A06078', '64487A', '3A3466', '1E1F48'), crest='FFDDB0', k=.88, tint='2A2250', st=.2),
 'two':    dict(sky=('0B0924', '14113C', '1F1C56', '2E2B72', '45418E', '6A60A8'), sea=('565098', '3E3A7E', '2A2862', '1A1946', '0D0D2A'), crest='CFC8FF', k=.66, tint='141238', st=.7),
 'three':  dict(sky=('04110F', '08211E', '0E342F', '174B43', '24655A', '3A8474'), sea=('2F7264', '20564C', '143E38', '0B2A27', '051715'), crest='C6F2DE', k=.64, tint='0A211E', st=.35),
 'dawn':   dict(sky=('5E7E92', '86999A', 'B4B49C', 'DCCB9C', 'F6E0A8', 'FFF0C8'), sea=('D8CFA0', '98AC9C', '5F8884', '386468', '1C4048'), crest='FFFBE6', k=.96, tint='2A4A50', st=0),
 'storm':  dict(sky=('030409', '05080F', '080D18', '0C1422', '121D30'), sea=('111C2E', '0C1524', '080F1A', '050A12', '03060B'), crest='54708E', k=.26, tint='04060C', st=0),
 'flash':  dict(sky=('1A0308', '38060F', '640C18', '9A1622', 'D22A30'), sea=('D43036', '9C1824', '640E1A', '360812', '160408'), crest='FFC0AC', k=.72, tint='30050F', st=0),
 'pre':    dict(sky=('0B1426', '14233C', '213955', '335470', '4F768E', '7C9CAA'), sea=('6E90A0', '4A6E84', '2E5068', '1B364C', '0D1E2E'), crest='E0F0F2', k=.66, tint='12243A', st=0),
 'five':   dict(sky=('030A1E', '05163A', '09285A', '10427C', '1F629C', '3F8CB8'), sea=('3A86B0', '24648F', '15476E', '0B2E4E', '061A30'), crest='E8FBFF', k=.80, tint='0A2040', st=1),
 'sun':    dict(sky=('5476BC', '8E88C0', 'D08CA8', 'F8A488', 'FFC884', 'FFE8AC'), sea=('FFD898', 'E8A48A', 'A87A8C', '66608C', '34406E'), crest='FFFBEA', k=1.0, tint='4A3A6A', st=0),
 'six':    dict(sky=('0A0A2C', '15134A', '26206C', '3D3088', '5C449C', '8A60A6'), sea=('7A58A0', '523F8A', '352C6C', '1F1C4C', '0F0F2E'), crest='FFD9A8', k=.84, tint='1A1644', st=1),
 'bright': dict(sky=('3A94DC', '62B0E8', '8ECAF0', 'B8E0F4', 'DCF2F6'), sea=('9ADAE6', '4FB0D0', '2A86B4', '166294', '0B3F6C'), crest='FFFFFF', k=1.0, tint='1C4C7A', st=0),
 'harbor': dict(sky=('060E2A', '0B1C48', '143066', '224A82', '3A6A9A', '6090AE'), sea=('4A7A9C', '305A80', '1E4066', '122A4A', '0A182E'), crest='FFE2A8', k=.82, tint='0E1E44', st=.9),
}
OC.update(S7)
def noblack(c, col='080C1E'): c.set_source_rgb(*rgb(col)); c.paint()
def _band(seed, i, x): return 10 * math.sin(x / 310 + seed + i * 2.1) + 6 * math.sin(x / 127 + i * 4.7 + seed * 2)
def sky7(c, tod, hz=560, t=0.0, clouds=(), tw=1.0, a=1.0, dy=0, seed=1):
    """Bands of colour with soft wavy edges, like cut paper, and stars with four points. clouds: (x, y, width, height, seed, speed)."""
    P = OC[tod]; S = P['sky']; w = 2600
    def draw(cc):
        n = len(S); cc.set_source_rgb(*rgb(S[0])); cc.paint(); R = random.Random(seed + 5)
        def stars(lo, hi, m):
            for _ in range(m):
                x, y, r = R.uniform(0, w), 14 + (hz - 40) * R.uniform(lo, hi), R.choice((1.4, 1.4, 2.0, 2.0, 3.0, 5.2)); al = R.uniform(.35, .95) * P['st']
                if r < 5: cc.arc(x, y, r, 0, 2 * math.pi); fillc(cc, (1, 1, .94), al)
                else: cc.new_path(); [cc.line_to(x + math.sin(j * math.pi / 4) * (r * 1.7 if j % 2 == 0 else r * .42), y - math.cos(j * math.pi / 4) * (r * 1.7 if j % 2 == 0 else r * .42)) for j in range(8)]; cc.close_path(); fillc(cc, (1, 1, .94), al)
        if P['st'] > 0: stars(0, .22, int(90 * P['st']))
        for i in range(1, n):
            y0 = hz * (i / n) ** .92; q = rgb(S[i])
            for j, (off, m) in enumerate(((-16, .35), (0, 1.0))):
                cc.new_path(); cc.move_to(0, hz + 40); [cc.line_to(x, y0 + off + _band(seed, i, x) * (.6 + .5 * i / n)) for x in range(0, w + 20, 20)]; cc.line_to(w, hz + 40); cc.close_path(); fillc(cc, mix(rgb(S[i - 1]), q, m))
            if P['st'] > 0 and i < n - 1: stars(i / n, (i + 1) / n, int(70 * P['st'] * (1 - i / n)))
    c.save(); c.translate(0, dy); c.set_source_surface(once(('sky7', tod, hz, seed), w, hz + 40, draw, False), -340, 0); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint_with_alpha(a); c.restore()
    if P['st'] > .3 and tw: twinkle(c, t, hz, 14, seed + 3, tw * P['st'])
    for x, y, wd, h, sd, v in clouds: cloud7(c, x + v * t, y, wd, h, tod, sd)
def cloud7(c, x, y, w, h, tod, seed=0, a=1.0):
    """A flat long cloud: three rounded bars, lit from below by the sky at the horizon."""
    P = OC[tod]; R = random.Random(seed); q = rgb(P['sky'][len(P['sky']) // 2]); up = mix(q, rgb(P['sky'][0]), .30); lo = mix(q, rgb(P['crest']), .34); B = [(R.uniform(-.10, .10), .52, 0), (R.uniform(-.04, .04), 1.0, .34), (R.uniform(-.12, .12), .66, .66)]
    c.push_group()
    for col, d, k in ((lo, h * .10, 1.0), (up, 0, .985)):
        for dx, ww, yy in B: rr(c, x + dx * w - w * ww * k / 2, y - h * .5 + yy * h + d, w * ww * k, h * .40, h * .20); fillc(c, col)
    g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
class Sea7:
    """Water in flat bands. Every wave has a bright edge on one side, as if a lamp stood low on the left. at(i, x, t), tilt(i, x, t): height and slope of row i, for things that float.
    amp: height; sharp 0 (long swell) to 1 (pointed); foam: white caps; edge: how bright the bright side is."""
    def __init__(s, tod, hz=560, amp=1.0, sharp=.35, speed=1.0, rows=8, bottom=H, foam=0.0, seed=0, edge=1.0, curve=1.7, long_=1.0, x0=-240, x1=W + 240):
        s.tod, s.hz, s.amp, s.sharp, s.speed, s.n, s.bottom, s.foam, s.seed, s.edge, s.P, s.x0, s.x1 = tod, hz, amp, sharp, speed, rows, bottom, foam, seed, edge, OC[tod], x0, x1; s.R = []
        for i in range(rows): v = i / (rows - 1); s.R.append(dict(v=v, y=hz + 6 + (bottom + 60 - hz) * v ** curve, a=amp * (2.2 + 34 * v ** 1.05), k=2 * math.pi / ((210 + 980 * v) * long_), w=(1.30 - .55 * v) * speed * (1 if i % 2 else -.75), ph=i * 2.713 + seed * 1.9))
    def rise(s, i, x, t):
        r = s.R[i]; q = r['k'] * x + r['w'] * t + r['ph']; soft_ = math.sin(q); hard = 1.1 - 2.15 * abs(math.sin(q / 2 + .785)) ** 1.05; return r['a'] * (lerp(soft_, hard, s.sharp) + .26 * math.sin(2.31 * r['k'] * x - 1.1 * r['w'] * t + r['ph'] * 1.3))
    def at(s, i, x, t): return s.R[i]['y'] - s.rise(i, x, t)
    def tilt(s, i, x, t, d=70): return math.atan2(s.at(i, x + d, t) - s.at(i, x - d, t), 2 * d)
    def colour(s, v): q = s.P['sea']; v = clamp(v) * (len(q) - 1); j = min(len(q) - 2, int(v)); return mix(rgb(q[j]), rgb(q[j + 1]), v - j)
    def path(s, c, i, t, dx=0.0, dy=0.0):
        step = 22 + 16 * s.R[i]['v']; n = int((s.x1 - s.x0) / step) + 2; c.new_path(); c.move_to(s.x0 + dx - 40, s.bottom + 90); [c.line_to(s.x0 + j * step + dx, s.at(i, s.x0 + j * step, t) + dy) for j in range(n)]; c.line_to(s.x1 + step + dx, s.bottom + 90); c.close_path()
    def row(s, c, i, t):
        r = s.R[i]; v = r['v']; col = s.colour(v); cr = rgb(s.P['crest']); s.path(c, i, t); fillc(c, mix(col, cr, .52 * s.edge)); c.rectangle(s.x0, r['y'] - 90, 40, 1000); fillc(c, col)
        s.path(c, i, t, 7 + 20 * v, 3.0 + 6.5 * v); fillc(c, mix(col, cr, .10 * s.edge)); s.path(c, i, t, 16 + 42 * v, 9 + 21 * v); fillc(c, col)
        if s.foam > .02 and i > 0:
            step = 30 + 20 * v
            for j in range(int((s.x1 - s.x0) / step)):
                x = s.x0 + j * step; h = s.rise(i, x, t) / max(1e-3, r['a'])
                if h > .62: q = (h - .62) / .5; oval(c, x, s.at(i, x, t) + 2 + 5 * v, (12 + 30 * v) * (.6 + .5 * q), (3 + 10 * v) * q); fillc(c, mix(cr, (1, 1, 1), .5), min(1, .9 * s.foam))
    def dashes(s, c, i, t, a=.55):
        r = s.R[i]; R = random.Random(i * 11 + s.seed); v = r['v']; span = s.x1 - s.x0
        for j in range(6):
            x = (R.uniform(0, 1) * span - r['w'] / r['k'] * t * .55) % span + s.x0; L_ = (16 + 120 * v) * R.uniform(.4, 1.1); y = s.at(i, x, t) + (12 + 52 * v) * R.uniform(.7, 1.5); q = .5 + .5 * math.sin(t * R.uniform(.6, 1.3) + j * 2); line(c, [(x - L_ / 2, y), (x + L_ / 2, y)], 2 + 5 * v, rgb(s.P['crest']), a * q * s.edge * .55)
    def draw(s, c, t, ins=(), upto=99, start=0, over=None):
        for i in range(start, min(s.n, upto)):
            s.row(c, i, t); s.dashes(c, i, t)
            if over: over(c, i)
            for j, fn in ins:
                if j == i: fn(c, s)
def shine7(c, w, x, t, col, a=1.0, spread=.35, n=40, seed=3, y1=None, y0=None):
    """The reflection of a light on the water: flat dashes under it, wider toward us."""
    if a < .01: return
    R = random.Random(seed); y1 = y1 or w.bottom; y0 = y0 or w.hz + 6
    for i in range(n): v = (i + R.random()) / n; y = lerp(y0, y1, v ** 1.35); q = (16 + 300 * v) * spread; L_ = (22 + 150 * v) * R.uniform(.35, 1.0) * (.6 + spread); k = (.45 + .55 * math.sin(t * R.uniform(1.6, 3.2) + i * 1.7)) * a * (1 - .35 * v); line(c, [(x + R.uniform(-1, 1) * q - L_ / 2, y), (x + R.uniform(-1, 1) * q * .6 + L_ / 2, y)], 2.5 + 7 * v, col, max(0, k)) if k > .03 else None
def moon7(c, x, y, r, phase=.22, a=1.0):
    """A thin moon, lying on its back."""
    glow(c, x, y, r * 4.5, rgb('CFE6FF'), .30 * a); c.save(); c.translate(x, y); c.rotate(-.5); c.new_path(); c.arc(0, 0, r, .0, math.pi); c.save(); c.scale(1, 1 - 2 * phase); c.arc_negative(0, 0, r, math.pi, 0); c.restore(); c.close_path(); fillc(c, 'FFF9E4', a); c.restore()

# ---------------- the boat ----------------
def bp7(x, y, s, tilt=0.0, face=1, px=0.0, py=0.0):
    """A point on the boat (in boat units) as a point of the picture."""
    px *= face; q = math.cos(tilt), math.sin(tilt); return x + s * (px * q[0] - py * q[1]), y + s * (px * q[1] + py * q[0])
CLEAT_A, CLEAT_B, LAMP7 = (-.475, -.205), (.485, -.335), (.262, -.585)      # stern, bow, the middle of the searchlight
def hull7(c):
    c.new_path(); c.move_to(-.50, -.195); c.curve_to(-.22, -.150, .16, -.170, .545, -.345); c.curve_to(.535, -.20, .47, -.02, .40, .10); c.line_to(-.455, .10); c.curve_to(-.48, .02, -.495, -.10, -.50, -.195); c.close_path()
def stay7(c, x, y, s, t=0.0, tilt=0.0, face=1, who=None, front=None, inside=None, win=0.0, winc='FFD27A', name='STAY PUT', col=RED, smoke_=0.0, rod=False, lamp=0.0, lampc=None, traps=True, wake=0.0, bird=None, ring=True, dead=0.0, lw=.0095, mast=0.0, wear=0.0):
    """Stay Put from the side, bow to the right (face=-1: to the left; the letters stay readable). x, y: middle of her water line; s: length. who(c): somebody on the aft deck, front(c): in front of the hull, inside(c): behind the windows, all in boat units.
    win: light in the wheelhouse, lamp: the searchlight, mast: the small light on the mast."""
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s * face, s); ink = inkk(); f7 = lambda q, k=1.0: fsq(c, q, lw * k); sw = .006 * math.sin(t * 1.9)
    # mast, wires, pipe
    line(c, [(.045, -.48), (.045, -.86)], .021, ink); line(c, [(.045, -.48), (.045, -.855)], .009, Q('C9B28A')); line(c, [(.045, -.84), (.52, -.35)], .0035, ink); line(c, [(.045, -.84), (-.47, -.20)], .0035, ink); line(c, [(-.005, -.74), (.095, -.74)], .012, ink)
    c.arc(.045, -.872, .015, 0, 2 * math.pi); fill_stroke(c, mix(Q('E8E4D8'), rgb('FFF6D0'), mast), lw * .7, ink); (glow(c, .045, -.872, .13, rgb('FFF0C0'), .8 * mast) if mast > .02 else None)
    rr(c, -.002, -.60, .030, .16, .008); f7('5B6688', .8); rr(c, -.009, -.615, .044, .022, .008); f7('3C4668', .8)
    if smoke_ > .01: [puff(c, .012 - .10 * v - .02 * math.sin(i * 3 + t * 2), -.63 - .26 * v, .018 + .055 * v, mix(Q('8E94A8'), (1, 1, 1), .15), .75 * smoke_ * (1 - v)) for i in range(7) for v in (((t * .55 + i / 7) % 1),)]
    # inside of the deck, then whoever stands there
    c.new_path(); c.move_to(-.47, -.24); c.line_to(.07, -.215); c.line_to(.07, -.12); c.line_to(-.47, -.12); c.close_path(); f7('7A4A3A', .8)
    if traps:
        for i, (px, py) in enumerate(((-.425, -.215), (-.425, -.285))): rr(c, px - .052, py - .034, .104, .068, .012); f7('D6A75C', .8); [line(c, [(px - .052 + .026 * j, py - .034), (px - .052 + .026 * j, py + .034)], .0045, Q('8A5E34')) for j in (1, 2, 3)]
    if rod: line(c, [(-.36, -.20), (-.56, -.62)], .010, ink); line(c, [(-.36, -.20), (-.56, -.62)], .0045, Q('E2B04A')); line(c, [(-.56, -.62), (-.585 + sw, -.02)], .0025, Q(PAPER), .9)
    if who: who(c)
    # wheelhouse
    H = lambda: (c.new_path(), c.move_to(.055, -.17), c.line_to(.060, -.505), c.line_to(.318, -.505), c.line_to(.345, -.20), c.close_path())
    H(); f7(CREAM); c.save(); H(); c.clip(); c.rectangle(.05, -.53, .045, .4); c.set_source_rgba(*Q('E2C9A2'), .8); c.fill(); [line(c, [(.05, yy), (.36, yy)], .0035, Q('E0CBA6')) for yy in (-.285, -.235)]; c.restore()
    for a, b, d in ((.085, .165, 0), (.190, .305, .012)):
        W_ = lambda: (c.new_path(), c.move_to(a, -.462), c.line_to(b - d * .2, -.462), c.line_to(b + d, -.335), c.line_to(a, -.335), c.close_path())
        W_(); c.set_source_rgb(*mix(Q('2C3A62'), rgb(winc), win)); c.fill_preserve(); c.save(); c.clip(); (inside(c) if inside else None); line(c, [(a + .012, -.352), (a + .045, -.45)], .010, Q('9FB4E8'), .28); c.restore(); W_(); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    if win > .05: glow(c, .20, -.40, .26, rgb(winc), .30 * win)
    rr(c, .020, -.535, .335, .038, .015); f7(NAVY)
    # searchlight
    lx, ly = LAMP7; line(c, [(lx - .010, -.535), (lx - .010, ly + .01)], .024, ink); c.new_path(); c.move_to(lx - .050, ly - .024); c.line_to(lx + .030, ly - .042); c.line_to(lx + .030, ly + .042); c.line_to(lx - .050, ly + .024); c.close_path(); f7('8D99BE'); oval(c, lx + .031, ly, .013, .043); fill_stroke(c, mix(Q('CFE0EE'), lampc or RIB, lamp), lw * .8, ink)
    if ring: lifering7(c, .118, -.262, .043)
    # hull
    hull7(c); f7(col); c.save(); hull7(c); c.clip(); c.new_path(); c.move_to(-.55, -.02); c.line_to(.6, -.02); c.line_to(.6, .2); c.line_to(-.55, .2); c.close_path(); fillc(c, Q(NAVY)); line(c, [(-.55, -.026), (.6, -.026)], .012, Q(CREAM))
    c.new_path(); c.move_to(.30, .12); c.curve_to(.42, .02, .50, -.16, .53, -.36); c.line_to(.62, -.36); c.line_to(.6, .12); c.close_path(); c.set_source_rgba(*Q(RED_D), .55); c.fill()
    if wear > 0:
        R = random.Random(3)
        for _ in range(14): xx, yy = R.uniform(-.46, .44), R.uniform(-.14, -.05); line(c, [(xx, yy), (xx + R.uniform(-.004, .004), yy + R.uniform(.015, .05))], .006, Q('8E3A2A'), .5 * wear)
    c.restore()
    c.new_path(); c.move_to(-.505, -.200); c.curve_to(-.22, -.155, .16, -.175, .552, -.352); c.set_source_rgb(*ink); c.set_line_width(.036); c.stroke_preserve(); c.set_source_rgb(*Q(CREAM)); c.set_line_width(.018); c.stroke()
    for px, py in (CLEAT_A, CLEAT_B): rr(c, px - .016, py - .012, .032, .016, .006); f7('8D99BE', .6)
    if name: c.save(); c.translate(-.075, -.048); c.scale(face, 1); text(c, name, 0, 0, .122 if len(name) < 10 else .092, Q(CREAM, max(.55, AMB[0])), stroke=.0075, stroke_col=ink, track=.004); c.restore()
    if front: front(c)
    if wake > .01: [oval(c, .50 + .05 * i * wake, .012 + .006 * i, .07 + .03 * i, .012) or fillc(c, Q('F4FCFF'), .7 * wake * (1 - i / 4)) for i in range(4)]
    c.restore()
def lifering7(c, x, y, r):
    c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgb(*inkk()); c.set_line_width(r * .74); c.stroke()
    for i in range(8): c.new_path(); c.arc(x, y, r, i * math.pi / 4 + .39, (i + 1) * math.pi / 4 + .39); c.set_source_rgb(*Q(CREAM if i % 2 else RED)); c.set_line_width(r * .46); c.stroke()

# ---------------- buoy six ----------------
def buoy7(c, x, y, s, t=0.0, tilt=0.0, fl=0.0, num='6', bird=None, sub=0.0, rust=1.0, lw=.0125, dark=0.0, who=None, col=RED, chainlen=.20, broken=True):
    """The buoy. x, y: middle of its water line; s: its height above the water. fl: its light, 0..1; bird(c): who sits on top (0, -.965 in buoy units); sub: how much of what is under water one sees (the cone and what is left of the chain)."""
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s); ink = inkk(); f7 = lambda q, k=1.0: fsq(c, q, lw * k)
    if sub > .01:
        c.save(); c.push_group(); c.new_path(); c.move_to(-.16, .08); c.line_to(-.055, .34); c.line_to(.055, .34); c.line_to(.16, .08); c.close_path(); f7(RED_D); [line(c, [(-.13 + .02 * j, .12 + .07 * j), (.13 - .02 * j, .12 + .07 * j)], .008, Q('7A1A26')) for j in range(3)]; rr(c, -.075, .33, .15, .075, .02); f7('4A5272'); c.arc(0, .425, .026, 0, 2 * math.pi); c.set_source_rgb(*ink); c.set_line_width(.030); c.stroke_preserve(); c.set_source_rgb(*Q('8D99BE')); c.set_line_width(.013); c.stroke()
        chain7(c, [(0, .445), (.012 * math.sin(t * 1.9), .445 + chainlen * .5), (.035 * math.sin(t * 1.9 - .5), .445 + chainlen)], .021, broken); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(sub); c.restore()
    # back legs
    for k in (-1, 1): line(c, [(k * .105, -.17), (k * .040, -.74)], .024, ink); line(c, [(k * .105, -.17), (k * .040, -.74)], .011, Q(RED_D))
    # drum
    D = lambda: (c.new_path(), c.move_to(-.245, -.13), c.curve_to(-.245, -.175, .245, -.175, .245, -.13), c.line_to(.235, .10), c.curve_to(.20, .15, -.20, .15, -.235, .10), c.close_path())
    D(); f7(col); c.save(); D(); c.clip(); c.rectangle(.09, -.2, .2, .4); c.set_source_rgba(*Q(RED_D), .55); c.fill(); c.rectangle(-.215, -.2, .035, .4); c.set_source_rgba(*Q('F4756A'), .55); c.fill(); (c.rectangle(-.3, .015, .6, .2), c.set_source_rgba(*Q('5E1826'), .85 if rust else .30), c.fill()); [oval(c, q, .02 + .012 * math.sin(i * 2.2), .028, .012 + .008 * (i % 3)) or fillc(c, Q('3E7A5A'), .8) for i, q in enumerate([-.22 + .036 * j for j in range(13 if rust else 0)])]
    if rust: R = random.Random(8); [line(c, [(xx, -.14 + .01 * R.random()), (xx, -.14 + R.uniform(.03, .11))], .009, Q('8E3A2A'), .55 * rust) for xx in [R.uniform(-.22, .22) for _ in range(9)]]
    c.restore(); oval(c, 0, -.142, .232, .030); f7('E85A54', .8)
    # front legs, braces
    for k in (-1, 1): line(c, [(k * .195, -.145), (k * .072, -.745)], .036, ink); line(c, [(k * .195, -.145), (k * .072, -.745)], .018, Q(col))
    for a, b in ((-.30, .163), (-.685, .084)): line(c, [(-b, a), (b, a)], .026, ink); line(c, [(-b, a), (b, a)], .011, Q(col))
    # number
    rr(c, -.155, -.615, .31, .275, .02); f7(col, 1.1); rr(c, -.133, -.593, .266, .231, .014); c.set_source_rgb(*Q(CREAM)); c.set_line_width(.013); c.stroke(); text(c, num, 0, -.395, .235, Q(CREAM, max(.6, AMB[0])))
    # solar panels
    for k in (-1, 1): c.new_path(); c.move_to(k * .10, -.715); c.line_to(k * .175, -.66); c.line_to(k * .20, -.70); c.line_to(k * .125, -.755); c.close_path(); f7('2E4A8C', .7)
    # platform and lamp
    rr(c, -.115, -.770, .23, .032, .012); f7('4A5272'); rr(c, -.058, -.805, .116, .040, .01); f7('2C3454'); L_ = lambda: rr(c, -.052, -.905, .104, .104, .03)
    if fl > .01: glow(c, 0, -.855, .55, RIB, .75 * fl); glow(c, 0, -.855, .24, rgb('FF7A70'), .9 * fl)
    L_(); fill_stroke(c, mix(Q('9A2230'), rgb('FFD8CC'), fl), lw, ink); line(c, [(-.024, -.885), (-.024, -.825)], .013, mix(Q('E07A80'), (1, 1, 1), fl), .8); rr(c, -.064, -.930, .128, .032, .012); f7('2C3454')
    if bird: bird(c)
    if who: who(c)
    c.restore()
def chain7(c, P, w, broken=False, col='8D99BE'):
    """Links along a line. broken: the last one is open."""
    D = [0]; [D.append(D[-1] + math.dist(p, q)) for p, q in zip(P, P[1:])]; L_ = D[-1]; n = max(1, int(L_ / (w * 2.1)))
    for i in range(n):
        d = (i + .5) / n * L_; j = max(1, next((j for j in range(1, len(D)) if D[j] >= d), len(D) - 1)); v = (d - D[j - 1]) / max(1e-6, D[j] - D[j - 1]); a, b = P[j - 1], P[j]; an = math.atan2(b[1] - a[1], b[0] - a[0]); c.save(); c.translate(lerp(a[0], b[0], v), lerp(a[1], b[1], v)); c.rotate(an); last = broken and i == n - 1
        if i % 2 == 0 or last:
            for ww, q in ((w * 1.05, inkk()), (w * .52, Q(col))):
                c.new_path(); c.save(); c.scale(1.5, 1); c.arc(0, 0, w * .82, .75 if last else 0, 2 * math.pi - (.2 if last else 0)); c.restore(); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*q); c.set_line_width(ww); c.stroke()
        else: line(c, [(-w * 1.25, 0), (w * 1.25, 0)], w * 1.05, inkk()); line(c, [(-w * 1.2, 0), (w * 1.2, 0)], w * .52, Q(col))
        c.restore()

# ---------------- the bird: a cormorant, and buoy six is his house ----------------
CB, CB2, CB3, CBILL, CTHR, CEYE = '2B3352', '3D4A74', '55689C', 'E9C27A', 'FF9A3C', '3FE0C0'
def corm7(c, x, y, s, t=0.0, face=1, pose='sit', mood='calm', look=0.0, blink=0.0, talk=0.0, wet=0.0, spread_=0.0, tilt=0.0, lw=.030, prop=None, bag=False):
    """The bird. x, y: his feet; s: his height. pose: sit, fly (x, y is the middle of him, flap with t), flop (tired, lies on his belly). mood: calm, rent (one brow down, he looks at you), cross, tired, happy, shock.
    spread_: wings held out to dry; look: -1 behind him, 0 ahead, 1 at us (head turned to the front); prop(c): something in his bill, drawn at the tip."""
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s * face, s); ink = inkk(); f7 = lambda q, k=1.0: fsq(c, q, lw * k); br = .010 * math.sin(t * 2.3)
    if pose == 'fly':
        fl = math.sin(t * 13); c.rotate(-.06 + .05 * fl)
        for k, col in ((1, CB), (0, CB2)):
            yy = -.62 * fl + .10 * k; c.new_path(); c.move_to(-.16, .00); c.curve_to(-.22, yy * .6, -.30 + .16 * k, yy * .9, -.34 + .20 * k, yy); c.curve_to(-.10, yy * .82, .10, yy * .5, .16, -.02); c.close_path(); f7(col)
            if k: c.new_path(); c.move_to(-.36, .05); c.line_to(-.66, .10); c.line_to(-.62, -.02); c.line_to(-.34, -.06); c.close_path(); f7(CB); c.new_path(); c.move_to(-.40, .02); c.curve_to(-.20, .20, .16, .16, .30, -.02); c.curve_to(.14, -.14, -.20, -.14, -.40, .02); c.close_path(); f7(CB2); P = bez([(.24, .00), ((.42, .0), (.52, -.10), (.66, -.10))], 10); line(c, P, .125, ink); line(c, P, .075, Q(CB2)); _chead7(c, .70, -.11, .11, mood, look, blink, talk, prop, t)
        c.restore(); return
    if pose == 'flop':
        for k in (-1, 1): c.new_path(); c.move_to(-.05, -.12); c.curve_to(k * .2 - .1, -.20, k * .62 - .06, -.10, k * .74 - .06, .02); c.curve_to(k * .4, .04, k * .2, .03, -.02, .0); c.close_path(); f7(CB)
        c.new_path(); c.move_to(-.36, -.02); c.curve_to(-.30, -.30 - br, .20, -.32 - br, .30, -.08); c.curve_to(.26, .04, -.26, .06, -.36, -.02); c.close_path(); f7(CB2); P = bez([(.20, -.14), ((.34, -.22), (.42, -.16), (.50, -.07))], 10); line(c, P, .125, ink); line(c, P, .075, Q(CB2)); _chead7(c, .54, -.055, .11, 'tired', look, blink, talk, prop, t); c.restore(); return
    # tail, legs
    c.new_path(); c.move_to(-.10, -.16); c.line_to(-.26, .10); c.line_to(-.14, .13); c.line_to(.00, -.10); c.close_path(); f7(CB)
    for k in (-.05, .075): line(c, [(k, -.12), (k + .01, -.01)], .050, ink); line(c, [(k, -.12), (k + .01, -.01)], .022, Q('6B5A4A')); c.new_path(); c.move_to(k - .035, .0); c.line_to(k + .105, .0); c.line_to(k + .065, -.035); c.line_to(k + .0, -.035); c.close_path(); f7('6B5A4A', .7)
    if spread_ > .02:
        for k in (-1, 1): e = (k * .46 * spread_, -.62 - .05 * math.sin(t * 1.4 + k)); h = (k * .74 * spread_, -.34); c.new_path(); c.move_to(k * .08, -.50); c.curve_to(k * .20, -.62, e[0] - k * .08, e[1] - .06, *e); c.line_to(*h); [c.line_to(lerp(h[0], k * .10, j / 5) + k * .03 * (j % 2), lerp(h[1], -.10, j / 5) + (.045 if j % 2 else -.02)) for j in range(1, 6)]; c.close_path(); f7(CB); [line(c, [(lerp(e[0], h[0], .1 + .16 * j) - k * .05 * j, lerp(e[1], h[1], .1)), (lerp(h[0], k * .10, (j + .5) / 5), lerp(h[1], -.12, (j + .5) / 5))], .010, Q(CB3), .8) for j in range(4)]
    # body, neck
    B = lambda: (c.new_path(), c.move_to(-.02, -.60), c.curve_to(-.22, -.52, -.24, -.18, -.10, -.08 + br), c.curve_to(.02, -.02, .15, -.08, .18, -.24), c.curve_to(.21, -.42, .16, -.55, .10, -.60), c.close_path())
    B(); f7(CB2); c.save(); B(); c.clip(); c.new_path(); c.move_to(.06, -.62); c.curve_to(.10, -.46, .10, -.26, .02, -.05); c.line_to(.3, -.05); c.line_to(.3, -.62); c.close_path(); c.set_source_rgba(*Q(CB3), .7); c.fill(); c.restore()
    if spread_ < .5: c.new_path(); c.move_to(-.13, -.52); c.curve_to(-.26, -.36, -.24, -.12, -.17, .02); c.curve_to(-.08, -.08, .02, -.22, .02, -.38); c.curve_to(.0, -.50, -.06, -.56, -.13, -.52); c.close_path(); f7(CB); [line(c, [(-.15 + .035 * j, -.42 + .03 * j), (-.17 + .04 * j, -.20 + .02 * j)], .012, Q(CB3), .8) for j in range(3)]
    P = bez([(.03, -.52), ((.10, -.66), (-.06, -.72), (.01, -.86))], 12); line(c, P, .150, ink); line(c, P, .094, Q(CB2))
    if wet > .01: [oval(c, .16 - .06 * i, -.10 + .16 * v, .011, .022) or fillc(c, Q('BFE4F4'), .9 * wet * (1 - v)) for i in range(5) for v in (((t * .9 + i * .23) % 1),)]
    _chead7(c, .035, -.885, .125, mood, look, blink, talk, prop, t); c.restore()
def _chead7(c, x, y, r, mood, look, blink, talk, prop, t):
    """His head. look 1: he has turned it and looks straight at us."""
    c.save(); c.translate(x, y); c.scale(r, r); lw = .22; ink = inkk(); f7 = lambda q, k=1.0: fsq(c, q, lw * k)
    if look > .5:      # from the front: two green eyes and a bill that comes toward us
        c.arc(0, 0, 1.0, 0, 2 * math.pi); f7(CB2); c.new_path(); c.move_to(-.42, .20); c.curve_to(-.36, .95, .36, .95, .42, .20); c.close_path(); f7(CTHR, .8)
        for k in (-1, 1):
            c.arc(k * .50, -.12, .34, 0, 2 * math.pi); fill_stroke(c, mix(Q(CEYE), rgb(CEYE), .5), lw * .6, ink)
            if blink < .5: c.arc(k * .50 - .03 * k, -.10, .15, 0, 2 * math.pi); fillc(c, INK); c.arc(k * .50 + .05, -.18, .05, 0, 2 * math.pi); fillc(c, (1, 1, 1))
            else: c.arc(k * .50, -.12, .33, 0, 2 * math.pi); fillc(c, Q(CB)); line(c, [(k * .2, -.10), (k * .82, -.10)], .10, ink)
            d = {'rent': (.10, -.22) if k > 0 else (.10, .10), 'cross': (.16, .16), 'tired': (.06, .06), 'shock': (-.22, -.22)}.get(mood)
            if d and blink < .5:
                q = d[0] if mood != 'rent' else (.20 if k < 0 else -.16); c.save(); c.arc(k * .50, -.12, .35, 0, 2 * math.pi); c.clip(); c.new_path(); c.move_to(k * .1, -.6); c.line_to(k * .1, -.30 + q + (.12 if mood in ('cross',) else 0)); c.line_to(k * .95, -.30 + q * .6 - (.10 if mood == 'cross' else 0)); c.line_to(k * .95, -.6); c.close_path(); fillc(c, Q(CB)); c.restore(); line(c, [(k * .12, -.30 + q + (.12 if mood == 'cross' else 0)), (k * .90, -.30 + q * .6 - (.10 if mood == 'cross' else 0))], .13, ink)
        c.new_path(); c.move_to(-.20, .10); c.curve_to(-.17, .62, -.10, 1.05 + .2 * talk, .0, 1.18 + .25 * talk); c.curve_to(.10, 1.05 + .2 * talk, .17, .62, .20, .10); c.curve_to(.08, -.04, -.08, -.04, -.20, .10); c.close_path(); f7(CBILL, .8); line(c, [(0, .2), (0, .95)], .06, Q('A87F3C'), .8)
    else:
        op = .42 * talk + (.30 if mood in ('shock',) else 0) + (.16 if mood == 'tired' else 0); c.new_path(); c.move_to(.50, .30); c.curve_to(1.1, .34 + op, 1.8, .34 + op * 1.4, 2.35, .30 + op * 1.6); c.curve_to(1.7, .62 + op, .9, .80 + op * .6, .30, .72); c.close_path(); f7(CTHR, .8)
        c.arc(0, 0, 1.0, 0, 2 * math.pi); f7(CB2); c.new_path(); c.move_to(.62, -.30); c.curve_to(1.2, -.18, 1.9, -.02, 2.45, .02); c.curve_to(2.75, .06, 2.72, .42, 2.52, .52); c.curve_to(2.50, .30, 2.3, .26, 2.0, .28); c.curve_to(1.4, .30, .95, .30, .55, .34); c.close_path(); f7(CBILL, .85); c.new_path(); c.move_to(.30, .10); c.curve_to(.55, -.05, .70, .10, .74, .30); c.curve_to(.6, .52, .4, .60, .22, .55); c.close_path(); fillc(c, Q(CTHR))
        ex, ey = .28, -.22
        if blink > .5 or mood == 'happy': c.new_path(); c.arc(ex, ey + .10, .24, math.pi * 1.1, math.pi * 1.9); c.set_source_rgb(*rgb(CBILL)); c.set_line_width(.14); c.stroke()
        else:
            c.arc(ex, ey, .30, 0, 2 * math.pi); fill_stroke(c, mix(Q(CEYE), rgb(CEYE), .5), lw * .55, ink); c.arc(ex + .06, ey, .13, 0, 2 * math.pi); fillc(c, INK); c.arc(ex + .11, ey - .07, .045, 0, 2 * math.pi); fillc(c, (1, 1, 1))
            if mood in ('tired', 'cross', 'rent'): c.save(); c.arc(ex, ey, .31, 0, 2 * math.pi); c.clip(); c.rectangle(ex - .4, ey - .5, .8, .42 if mood == 'tired' else .34); fillc(c, Q(CB)); c.restore(); line(c, [(ex - .36, ey - (.10 if mood == 'tired' else .26)), (ex + .36, ey - (.10 if mood == 'tired' else .04))], .12, ink)
        c.new_path(); c.move_to(-.55, -.75); c.line_to(-1.05, -1.0); c.line_to(-.80, -.48); c.close_path(); f7(CB, .7)
        if prop: c.save(); c.translate(2.5, .4); prop(c); c.restore()
    c.restore()

# ---------------- the lighthouse ----------------
def light7(c, x, y, s, t=0.0, lit=0.0, legs=0.0, step=0.0, lean=0.0, house=True, rock=True, door=True, look=0.0, lw=.010, tod=None):
    """Button Point light. x, y: the ground under it; s: its height. lit: the lamp, 0..1; legs: 0 it stands like any lighthouse, 1 it has lifted its skirts; step: where in the step they are (radians)."""
    c.save(); c.translate(x, y); c.scale(s, s); ink = inkk(); f7 = lambda q, k=1.0: fsq(c, q, lw * k)
    if rock: c.new_path(); c.move_to(-.95, .30); c.curve_to(-.80, .10, -.62, .10, -.46, .02); c.curve_to(-.30, -.03, .26, -.03, .40, .03); c.curve_to(.52, .10, .60, .16, .72, .30); c.close_path(); f7('5A5F78', 1.2); c.new_path(); c.move_to(-.60, .055); c.curve_to(-.44, -.02, -.2, -.022, .0, -.022); c.curve_to(.26, -.022, .36, .0, .44, .055); c.curve_to(.2, .06, -.4, .07, -.60, .055); c.close_path(); fillc(c, Q('5C8A5A'))
    if house:
        c.rectangle(-.50, -.155, .27, .165); f7('EFE6D6'); c.new_path(); c.move_to(-.54, -.150); c.line_to(-.365, -.275); c.line_to(-.19, -.150); c.close_path(); f7('B4483C')
        for px in (-.45, -.335): c.rectangle(px, -.115, .060, .065); fill_stroke(c, mix(Q('3A4468'), rgb('FFD27A'), min(1, lit * 1.4)), lw * .7, ink)
        c.rectangle(-.300, -.30, .035, .08); f7('B4483C', .8)
    up = .150 * legs; c.save()
    if legs > .02:
        for k, ph in ((-1, 0.0), (1, math.pi)):
            q = step + ph; hx, hy = k * .055, -up - .01; fx, fy = k * .060 + .085 * math.cos(q) * legs, -.018 - .055 * max(0, math.sin(q)) * legs; kn = joint(hx, hy, fx, fy, .095, .095, -1); line(c, [(hx, hy), kn, (fx, fy)], .050, ink); line(c, [(hx, hy), kn, (fx, fy)], .030, Q('F2B79A')); c.save(); c.translate(fx, fy); c.rotate(-.35 * max(0, math.sin(q)) * legs); c.new_path(); c.move_to(-.035, -.030); c.curve_to(.0, -.040, .02, -.02, .070, -.012); c.curve_to(.092, .0, .085, .022, .060, .022); c.line_to(-.035, .022); c.close_path(); f7('6A3E2E', .9); c.restore()
    c.translate(0, -up); c.rotate(lean + .03 * math.sin(step * 2) * legs)
    T_ = lambda: (c.new_path(), c.move_to(-.130, .010), c.curve_to(-.105, -.30, -.090, -.55, -.082, -.760), c.line_to(.082, -.760), c.curve_to(.090, -.55, .105, -.30, .130, .010), c.close_path())
    T_(); f7('F6F0E4'); c.save(); T_(); c.clip()
    for a, b in ((-.70, -.52), (-.34, -.16)): c.new_path(); c.move_to(-.2, a + .03); c.line_to(.2, a - .03); c.line_to(.2, b - .03); c.line_to(-.2, b + .03); c.close_path(); fillc(c, Q('2F4A8C'))
    c.rectangle(.030, -.8, .2, .9); c.set_source_rgba(*Q('8A94B8'), .45); c.fill(); c.restore(); T_(); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    if door: rr(c, -.032, -.085, .064, .095, .030); f7('B4483C', .8)
    for yy in (-.43, -.61): rr(c, -.018, yy - .025, .036, .05, .012); f7('3A4468', .7)
    rr(c, -.118, -.790, .236, .034, .010); f7('2A3458'); [line(c, [(q, -.790), (q, -.835)], .008, ink) for q in (-.110, -.055, 0, .055, .110)]; line(c, [(-.112, -.835), (.112, -.835)], .009, ink)
    if lit > .01: glow(c, 0, -.865, .62, rgb('FFF0C0'), .70 * lit)
    rr(c, -.062, -.925, .124, .135, .010); fill_stroke(c, mix(Q('6E86B8'), rgb('FFFBE0'), lit), lw, ink); [line(c, [(q, -.92), (q, -.795)], .006, ink, .7) for q in (-.022, .022)]
    c.new_path(); c.move_to(-.080, -.922); c.curve_to(-.06, -1.00, .06, -1.00, .080, -.922); c.close_path(); f7('2A3458'); line(c, [(0, -.98), (0, -1.03)], .012, ink); c.arc(0, -.985, .014, 0, 2 * math.pi); f7('2A3458', .7); c.restore(); c.restore()
def lamp_of(x, y, s, legs=0.0): return x, y - s * (.865 + .150 * legs)
def beam7(c, x, y, ang, L_=2400, w=.10, a=.5, col='FFF4CC', flat=.42):
    """The beam of a lighthouse that turns. ang: where it points (0 to the right, pi/2 toward us); toward us it gets wide and bright, away from us it is thin."""
    dx, dz = math.cos(ang), math.sin(ang); near = (dz + 1) / 2; L2 = L_ * (.35 + .65 * abs(dx)); ex, ey = x + dx * L2, y + dz * L_ * .10 * flat; hw = L2 * w * (.35 + 1.3 * near); q = rgb(col); g = cairo.LinearGradient(x, y, ex, ey); g.add_color_stop_rgba(0, *q, a * (.55 + .45 * near)); g.add_color_stop_rgba(.5, *q, a * .32); g.add_color_stop_rgba(1, *q, 0)
    c.new_path(); c.move_to(x, y - 2); c.line_to(ex, ey - hw * .5); c.line_to(ex, ey + hw * .5); c.line_to(x, y + 2); c.close_path(); c.set_source(g); c.fill(); f = max(0, dz) ** 8; glow(c, x, y, 40 + 300 * f, q, min(1, a + .38 * f))
def land7(c, tod, hz, x0, x1, h, seed=1, col=None, a=1.0, trees=True):
    """A low coast on the horizon, higher toward x0."""
    q = col or mix(rgb(OC[tod]['sky'][1]), rgb(OC[tod]['tint']), .55); R = random.Random(seed); n = 26; P = []
    for i in range(n + 1): v = i / n; P.append((lerp(x0, x1, v), hz + 8 - h * (1 - v) ** .8 * (.72 + .28 * math.sin(v * 9 + seed)) - 4 * R.random()))
    c.new_path(); c.move_to(x0, hz + 12); [c.line_to(*p) for p in P]; c.line_to(x1, hz + 12); c.close_path(); fillc(c, q, a)
    if trees:
        for i in range(int(abs(x1 - x0) / 22)):
            v = R.random() ** 1.3 * .92; j = min(n - 1, int(v * n)); y = lerp(P[j][1], P[j + 1][1], v * n - j); hh = R.uniform(.16, .34) * h * (1 - v * .6); xx = lerp(x0, x1, v); c.new_path(); c.move_to(xx - hh * .24, y + 3); c.line_to(xx, y - hh); c.line_to(xx + hh * .24, y + 3); c.close_path(); fillc(c, q, a)

# ---------------- people of Button Harbor ----------------
def souwester(c, col='FFC93A'):
    """A yellow rain hat, in head units."""
    fs = lambda q, k=1.0: fill_stroke(c, rgb(q) if isinstance(q, str) else q, .10 * k)
    c.new_path(); c.move_to(-1.0, -.34); c.curve_to(-1.02, -1.30, 1.02, -1.30, 1.0, -.34); c.curve_to(.5, -.52, -.5, -.52, -1.0, -.34); c.close_path(); fs(col); line(c, [(0, -1.02), (0, -.50)], .05, mix(rgb(col), INK, .35)); c.new_path(); c.move_to(-1.0, -.36); c.curve_to(-1.35, -.30, -1.62, -.02, -1.70, .22); c.curve_to(-1.2, -.02, -.95, -.16, -.6, -.30); c.curve_to(-.2, -.42, .2, -.42, .6, -.30); c.curve_to(.95, -.16, 1.2, -.02, 1.70, .22); c.curve_to(1.62, -.02, 1.35, -.30, 1.0, -.36); c.curve_to(.5, -.56, -.5, -.56, -1.0, -.36); c.close_path(); fs(mix(rgb(col), INK, .10))
def hatfn(kind, col='3E6FC4'):
    fs = lambda q, k=1.0: fill_stroke(__c[0], rgb(q) if isinstance(q, str) else q, .10 * k); __c = [None]
    def f(c):
        __c[0] = c
        if kind == 'sou': souwester(c, col)
        elif kind == 'cap': c.new_path(); c.move_to(-1.0, -.40); c.curve_to(-1.0, -1.28, 1.0, -1.28, 1.0, -.40); c.curve_to(.4, -.60, -.4, -.60, -1.0, -.40); c.close_path(); fs(col); c.new_path(); c.move_to(-.72, -.46); c.curve_to(-.4, -.20, .4, -.20, .72, -.46); c.curve_to(.4, -.62, -.4, -.62, -.72, -.46); c.close_path(); fs(mix(rgb(col), INK, .3)); rr(c, -.20, -.95, .40, .26, .06); fs(PAPER, .7)
        elif kind == 'captain': c.new_path(); c.move_to(-1.12, -.80); c.curve_to(-.9, -1.36, .9, -1.36, 1.12, -.80); c.curve_to(.6, -.66, -.6, -.66, -1.12, -.80); c.close_path(); fs(PAPER); rr(c, -.94, -.80, 1.88, .30, .08); fs(NAVY); c.new_path(); c.move_to(-.72, -.50); c.curve_to(-.4, -.24, .4, -.24, .72, -.50); c.close_path(); fs('2B2F4A'); c.arc(0, -.66, .11, 0, 2 * math.pi); fs(SUN, .6)
        elif kind == 'scarf': c.new_path(); c.move_to(-1.04, .30); c.curve_to(-1.22, -1.30, 1.22, -1.30, 1.04, .30); c.curve_to(.86, -.56, -.86, -.56, -1.04, .30); c.close_path(); fs(col); [(c.arc(q, w, .06, 0, 2 * math.pi), fillc(c, PAPER)) for q, w in ((-.6, -.62), (-.2, -.84), (.24, -.82), (.62, -.58))]
    return f
CREW = [      # the ten who follow Pearl: everybody in the harbor with a boat, and the names of the boats
 dict(boat='GOOD ENOUGH', skin='E0A67E', hair='8A4B2A', style='short', beard='big', hat=('cap', '2F8F6B'), coat='3E6FC4', hull='3E7FC0'),
 dict(boat='SORRY MOM', skin='8A5636', hair='2A1E1C', style='curls', hat=None, coat='E8743C', hull='F2B84A'),
 dict(boat='NOT A YACHT', skin='F0C09A', hair='D8DCE8', style='bald', tache='curl', old=.8, hat=('captain', ''), coat='2B3A66', hull='F4EEDC'),
 dict(boat='PLAN B', skin='C98A5E', hair='2A2430', style='bob', hat=('scarf', 'E8506A'), coat='5AA88C', hull='5AA88C'),
 dict(boat='TWO TWINS', skin='F2C6A4', hair='E07A2E', style='messy', freckles=True, hat=None, coat='FFC93A', hull='E07A2E'),
 dict(boat='COD ALMIGHTY', skin='6E4630', hair='201A1E', style='short', beard='big', hat=('sou', 'FFC93A'), coat='FFC93A', hull='6A5AA8'),
 dict(boat='BRB', skin='E8B48C', hair='4A2F2A', style='neat', glasses=1.0, hat=None, coat='8A5AA8', hull='38405E'),
 dict(boat='LITTLE BIT', skin='D99C74', hair='F0D27A', style='tuft', wide=.9, hat=('sou', 'E8506A'), coat='E8506A', hull='E8506A'),
 dict(boat="I'M COMING", skin='B87650', hair='B9BECC', style='curls', old=.7, hat=None, coat='3C8FA8', hull='3C8FA8'),
 dict(boat='UPS AND DOWNS', skin='F0BE96', hair='5A3A2E', style='messy', tache='curl', hat=('cap', 'E8743C'), coat='4C5C8E', hull='B8C4D8'),
]
def crew7(c, i, x, y, r, t=0.0, lit=None, body=True, **k):
    """Skipper number i, from the chest up."""
    q = dict(CREW[i % 10]); [q.pop(z) for z in ('boat', 'hull')]; h = q.pop('hat'); coat = q.pop('coat'); (torso(c, x, y, r, coat, skin=q['skin'], deco=lambda c: (line(c, [(x, y + r), (x, y + r * 9)], r * .10, mix(rgb(coat), INK, .35)), [(c.arc(x + r * .22, y + r * (1.9 + .8 * j), r * .10, 0, 2 * math.pi), fill_stroke(c, PAPER, r * .05)) for j in range(4)])) if body else None); folk(c, x, y, r, extra=hatfn(*h) if h else None, **{**q, **k})
def pencil7(c):
    c.save(); c.translate(1.20, -.36); c.rotate(-.80); c.scale(.92, .92); c.rectangle(-.62, -.07, 1.0, .14); fill_stroke(c, SUN, .06); c.new_path(); c.move_to(.38, -.07); c.line_to(.60, 0); c.line_to(.38, .07); c.close_path(); fill_stroke(c, rgb('F4D7B0'), .05); c.rectangle(-.76, -.07, .14, .14); fill_stroke(c, rgb('F08A9A'), .05); c.restore()
def palm7(c, x, y, r, sk):
    """An open hand that says stop."""
    F = [((-.21, -.12), (-.26, -.62)), ((-.07, -.16), (-.08, -.74)), ((.08, -.16), (.10, -.72)), ((.22, -.12), (.27, -.58)), ((-.24, .04), (-.50, -.20))]
    for w, q in ((.235, INK), (.125, sk)): [line(c, [(x + a[0] * r, y + a[1] * r), (x + b[0] * r, y + b[1] * r)], r * w, q) for a, b in F]
    rr(c, x - r * .32, y - r * .28, r * .64, r * .60, r * .2); fillc(c, INK); rr(c, x - r * .265, y - r * .24, r * .53, r * .50, r * .16); fillc(c, sk)
def pearl7(c, x, y, r, t=0.0, rain=False, mood='stern', look=(0, 0), talk=0.0, blink=0.0, tilt=0.0, body=True, arms=None, front=(True, True), lit=1.0, point=None):
    """Pearl, the harbor master: silver hair, glasses, a pencil behind her ear; rain: yellow coat and hat. arms: two points from her head in units of r (or None)."""
    sk = rgb('D99C78'); coat = rgb('FFC93A') if rain else rgb('2F4A86'); lw = r * .11; A_ = [(x - r * .98, y + r * 1.9), (x + r * .98, y + r * 1.9)]; H_ = [(x + a[0] * r, y + a[1] * r) if a else None for a in (arms or (None, None))]
    def arm(i):
        a, h = A_[i], H_[i]; e = joint(*a, *h, r * 1.25, r * 1.2, (1, -1)[i]); palm7(c, h[0], h[1], r, sk) if point and i == 1 else None; line(c, [a, e, h], r * .66, INK); line(c, [a, e, h], r * .45, coat); (c.arc(*h, r * .30, 0, 2 * math.pi), fill_stroke(c, sk, lw * .9)) if not (point and i == 1) else palm7(c, h[0], h[1], r, sk); q = math.atan2(h[1] - e[1], h[0] - e[0]); line(c, [(h[0] - math.cos(q) * r * .34 - math.sin(q) * r * .26, h[1] - math.sin(q) * r * .34 + math.cos(q) * r * .26), (h[0] - math.cos(q) * r * .34 + math.sin(q) * r * .26, h[1] - math.sin(q) * r * .34 - math.cos(q) * r * .26)], r * .16, INK)
    for i in (0, 1): arm(i) if H_[i] and not front[i] else None
    def deco(c):
        if rain: line(c, [(x, y + r), (x, y + r * 9)], r * .10, rgb('C98F1E')); [(c.arc(x + r * .24, y + r * (1.9 + .85 * j), r * .11, 0, 2 * math.pi), fill_stroke(c, PAPER, r * .05)) for j in range(4)]
        else:
            for j in range(9): line(c, [(x - r * 1.5, y + r * (1.55 + .42 * j)), (x + r * 1.5, y + r * (1.55 + .42 * j))], r * .05, rgb('26396C'), .8)
            c.save(); c.translate(x + r * .55, y + r * 2.2); c.scale(r * .34, r * .34); line(c, [(0, -.7), (0, .7)], .20, PAPER); line(c, [(-.35, -.36), (.35, -.36)], .18, PAPER); c.new_path(); c.arc(0, .1, .6, .15, math.pi - .15); c.set_source_rgb(*PAPER); c.set_line_width(.2); c.stroke(); c.arc(0, -.82, .16, 0, 2 * math.pi); c.set_line_width(.14); c.stroke(); c.restore()
    if body: torso(c, x, y, r, '%02X%02X%02X' % tuple(int(v * 255) for v in coat), skin='D99C78', deco=deco); rr(c, x - r * .72, y + r * .98, r * 1.44, r * .40, r * .18); fill_stroke(c, mix(coat, INK, .18), lw)
    folk(c, x, y, r, skin='D99C78', hair='DDE2EE', style='bob', glasses=1.0, old=.75, mood=mood, look=look, talk=talk, blink=blink, tilt=tilt, extra=(lambda c: souwester(c)) if rain else pencil7, brow=1.0)
    for i in (0, 1): arm(i) if H_[i] and front[i] else None

# ---------------- more boats ----------------
def fish7(c, x, y, s, t=0.0, i=0, face=1, tilt=0.0, win=0.0, lamps=1.0, who=True, name=True, mood='smile', look=(0, 0), talk=0.0, smoke_=1.0, pearl=False, blink=0.0, lw=.012, bob=0.0, lamp=0.0):
    """One of the eleven boats from the side, bow to the right. i: which one (0..9), pearl: hers, the yellow one in front. lamps: the red, white and green lights they carry; lamp: a flashlight held up."""
    q = CREW[i % 10]; col = 'FFC93A' if pearl else q['hull']; nm = 'HARBOR MASTER' if pearl else q['boat']; v = 1 if pearl else i % 3; c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s * face, s); ink = inkk(); f7 = lambda q_, k=1.0: fsq(c, q_, lw * k)
    x0, x1, h0, hh = ((.02, .30, -.18, .33), (-.16, .20, -.17, .30), (-.38, -.08, -.18, .30))[v]; line(c, [(x0 + .04, h0 - hh), (x0 + .04, h0 - hh - .26)], .018, ink); line(c, [(x0 + .04, h0 - hh), (x0 + .04, h0 - hh - .255)], .008, Q('C9B28A'))
    if v == 2: line(c, [(.10, -.20), (.10, -.60)], .024, ink); line(c, [(.10, -.20), (.10, -.595)], .011, Q('C9B28A')); line(c, [(.10, -.58), (.36, -.28)], .016, ink)
    if smoke_ > .01: [puff(c, x0 + .02 - .10 * u, h0 - hh - .02 - .20 * u, .014 + .04 * u, mix(Q('A8AEC4'), (1, 1, 1), .1), .6 * smoke_ * (1 - u)) for j in range(5) for u in (((t * .6 + j / 5 + i * .13) % 1),)]
    c.rectangle(x0, h0 - hh, x1 - x0, hh + .05); f7(CREAM if pearl else 'F2EADA'); rr(c, x0 - .03, h0 - hh - .03, x1 - x0 + .06, .045, .015); f7(NAVY if v != 1 else 'B4483C')
    wx, wy, ww, wh = x0 + .03, h0 - hh + .045, x1 - x0 - .06, hh * .62; c.rectangle(wx, wy, ww, wh); c.set_source_rgb(*mix(Q('33426E'), rgb('FFD27A'), win)); c.fill_preserve(); c.save(); c.clip()
    if who:
        mx, my, r = wx + ww / 2, wy + wh * .60, wh * .40; c.save(); c.scale(face, 1); mx *= face
        if pearl: pearl7(c, mx, my, r, t, True, mood, look, talk, blink)
        elif i % 10 == 4: [crew7(c, 4, mx + k * wh * .34, my + wh * .10, r * .74, t, mood=mood, look=look, talk=talk, blink=blink) for k in (-1, 1)]
        else: crew7(c, i, mx, my, r, t, mood=mood, look=look, talk=talk, blink=blink)
        c.restore()
    c.restore(); c.rectangle(wx, wy, ww, wh); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    if win > .05: glow(c, wx + ww / 2, wy + wh / 2, .30, rgb('FFD27A'), .35 * win)
    HU = lambda: (c.new_path(), c.move_to(-.50, -.175), c.curve_to(-.2, -.14, .2, -.15, .53, -.30), c.curve_to(.52, -.16, .46, -.02, .40, .09), c.line_to(-.45, .09), c.curve_to(-.48, .02, -.495, -.08, -.50, -.175), c.close_path())
    HU(); f7(col); c.save(); HU(); c.clip(); c.rectangle(-.6, -.012, 1.3, .2); fillc(c, Q('7A2A34' if v == 0 else NAVY)); c.new_path(); c.move_to(.30, .12); c.curve_to(.42, .02, .48, -.14, .50, -.32); c.line_to(.62, -.32); c.line_to(.6, .12); c.close_path(); c.set_source_rgba(*mix(Q(col), INK, .4), .5); c.fill(); c.restore()
    c.new_path(); c.move_to(-.505, -.180); c.curve_to(-.2, -.145, .2, -.155, .537, -.308); c.set_source_rgb(*ink); c.set_line_width(.034); c.stroke_preserve(); c.set_source_rgb(*Q(CREAM)); c.set_line_width(.016); c.stroke()
    if name: c.save(); c.translate(-.06, -.045); c.scale(face, 1); text(c, nm, 0, 0, min(.088, .66 / max(4, len(nm)) * 1.45), Q(NAVY if col in ('FFC93A', 'F2B84A', 'F4EEDC', 'B8C4D8') else CREAM, max(.6, AMB[0]))); c.restore()
    if lamps > .01:
        for px, py, q_ in ((x0 + .04, h0 - hh - .265, rgb('FFFBE4')), (.44, -.30, rgb('FF4A4A') if face < 0 else rgb('4AE88A'))): c.arc(px, py, .013, 0, 2 * math.pi); fillc(c, q_, lamps); glow(c, px, py, .10, q_, .75 * lamps)
    if lamp > .01: glow(c, x0 + .30, h0 - hh + .02, .5, rgb('FFF4CC'), .9 * lamp); c.arc(x0 + .30, h0 - hh + .02, .04, 0, 2 * math.pi); fillc(c, 'FFFDF0', lamp)
    c.restore()
def dot7(c, x, y, s, t=0.0, i=0, a=1.0, w=None, port=1, flash=0.0):
    """A boat far away at night: a warm window, a white light on top, a red or green one at the side, and their reflections."""
    q = .92 + .08 * math.sin(t * 2 + i); y += s * .10 * math.sin(t * 1.3 + i * 2); glow(c, x, y - s * .5, s * (2.0 + 3 * flash), rgb('FFE2A0'), .7 * a * q); rr(c, x - s * .5, y - s * .1, s, s * .24, s * .1); fillc(c, '0A1022', a); rr(c, x - s * .22, y - s * .48, s * .44, s * .40, s * .05); fillc(c, '0A1022', a); rr(c, x - s * .15, y - s * .40, s * .30, s * .20, s * .04); fillc(c, 'FFD27A', a * q); c.arc(x, y - s * .72, s * (.10 + .14 * flash), 0, 2 * math.pi); fillc(c, 'FFFBE8', a); c.arc(x + port * s * .42, y - s * .14, s * .075, 0, 2 * math.pi); fillc(c, 'FF5050' if port > 0 else '50F090', a)
    for j in range(4): line(c, [(x - s * .20 + s * .1 * math.sin(t * 3 + j * 2 + i), y + s * (.34 + .26 * j)), (x + s * .20 + s * .1 * math.sin(t * 3 + j * 2 + i), y + s * (.34 + .26 * j))], s * .07, rgb('FFD98A'), .55 * a * (1 - j / 5))

# ---------------- on board: the wheelhouse from inside, the rail, the boat from the front and from above ----------------
def compass7(c, x, y, r, brg=0.0, t=0.0, heading=0.0, far=.72, lost=0.0, ring=True, lit=1.0, ghost=None, lw=None, big=1.0, letters=True, shine=1.0, needle=1.0):
    """A compass with a small lighthouse on its rim: the direction in which the light stands. brg: degrees (0 north, 270 west); heading: how far the card has turned; lost: 1 nobody knows (a question mark); ghost: (bearing, how strong) where it was before."""
    c.save(); c.translate(x, y); lw = lw or r * .07
    if ring: c.arc(0, 0, r * 1.13, 0, 2 * math.pi); fill_stroke(c, rgb('C98A3A'), lw * .8); c.arc(0, 0, r * 1.06, 3.6, 5.2); c.set_source_rgba(1, .95, .7, .7 * shine); c.set_line_width(r * .05); c.stroke()
    c.arc(0, 0, r, 0, 2 * math.pi); fill_stroke(c, mix(rgb('0E1A3A'), rgb('F6EBD0'), lit), lw * .7); ic = mix(rgb('B8C4E8'), INK, lit); c.save(); c.rotate(heading)
    for i in range(36): a = i * math.pi / 18; q = .90 if i % 9 == 0 else .94 if i % 3 == 0 else .965; line(c, [(math.sin(a) * r * q, -math.cos(a) * r * q), (math.sin(a) * r * .985, -math.cos(a) * r * .985)], r * (.030 if i % 9 == 0 else .014), ic)
    if letters:
        for i, L_ in enumerate('NESW'): a = i * math.pi / 2; c.save(); c.translate(math.sin(a) * r * .70, -math.cos(a) * r * .70); c.rotate(-heading); text(c, L_, 0, r * .085, r * .25, rgb('D8343C') if L_ == 'N' else ic); c.restore()
    for k, col in ((1, rgb('D8343C')), (-1, ic)) if needle else (): c.new_path(); c.move_to(0, -k * r * .52); c.line_to(r * .095, 0); c.line_to(-r * .095, 0); c.close_path(); fillc(c, col, .95 if k > 0 else .75)
    (c.arc(0, 0, r * .07, 0, 2 * math.pi), fill_stroke(c, rgb('C98A3A'), lw * .4)) if needle else None
    if ghost and ghost[1] > .01: a = math.radians(ghost[0]); _lightpin(c, math.sin(a) * r * far * 1.30, -math.cos(a) * r * far * 1.30, r * .34, -heading, .35 * ghost[1], False)
    if lost < .98:
        a = math.radians(brg); px, py = math.sin(a) * r * far * 1.30, -math.cos(a) * r * far * 1.30; g = cairo.LinearGradient(px, py, 0, 0); g.add_color_stop_rgba(0, 1, .93, .62, .85 * (1 - lost)); g.add_color_stop_rgba(1, 1, .93, .62, 0); n = (math.cos(a) * r * .22, math.sin(a) * r * .22); c.new_path(); c.move_to(px, py); c.line_to(n[0], n[1]); c.line_to(-n[0], -n[1]); c.close_path(); c.set_source(g); c.fill(); _lightpin(c, px, py, r * .42, -heading, 1 - lost, True)
    c.restore()
    if lost > .02: text(c, '?', 0, r * .30, r * .95, EMBER, stroke=r * .08)
    c.restore()
def _lightpin(c, x, y, s, rot, a, on):
    if a < .02: return
    c.push_group(); c.save(); c.translate(x, y); c.rotate(rot); glow(c, 0, -s * .42, s * 1.0, rgb('FFE9A0'), .9) if on else None
    c.new_path(); c.move_to(-s * .20, s * .50); c.line_to(-s * .12, -s * .30); c.line_to(s * .12, -s * .30); c.line_to(s * .20, s * .50); c.close_path(); fill_stroke(c, rgb('F6F0E4'), s * .09); c.rectangle(-s * .165, s * .02, s * .33, s * .20); fillc(c, '2F4A8C'); rr(c, -s * .14, -s * .56, s * .28, s * .26, s * .04); fill_stroke(c, rgb('FFF3B8') if on else rgb('8A94B8'), s * .08); c.new_path(); c.move_to(-s * .18, -s * .55); c.line_to(0, -s * .78); c.line_to(s * .18, -s * .55); c.close_path(); fill_stroke(c, NAVY, s * .07); c.restore(); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
WINS7 = ((95, 640), (705, 1215), (1280, 1825))
def wheelroom7(c, t, view, tod='one', x=960, y=540, z=1.0, rot=0.0, dark=.35, lamp_=1.0, fl=0.0, actors=None, front=None, brg=0.0, lost=0.0, radio_on=1.0, talk=0.0, mic=True, wheel=True, wrot=0.0, things=True, sway=1.0, lanterncol=None, bird=None, tin=True, drop=0.0, cloth=0.0, ghost=None):
    """Inside the wheelhouse, looking forward: three windows with view(c) behind them, radio, compass, wheel, a lantern on a hook. drop: water that runs down the glass."""
    sw = sway * .05 * math.sin(t * 1.35); wood, dk = rgb('E9D6AE'), rgb('B98E5C')
    with Look(c, x, y, z, rot, box=(-60, -30, 1980, 1110)):
        def base(c):
            c.set_source_rgb(*wood); c.paint(); [line(c, [(q, 0), (q, 1160)], 4, mix(wood, dk, .5)) for q in range(20, 2060, 118)]; c.rectangle(0, 0, 2060, 92); fill_stroke(c, rgb('C9A06A'), 9); c.rectangle(0, 92, 2060, 16); fillc(c, rgb('8E6238'), .5)
            c.rectangle(0, 640, 2060, 520); fill_stroke(c, rgb('A9713F'), 10); c.rectangle(0, 612, 2060, 60); fill_stroke(c, rgb('D39A5C'), 10); [line(c, [(q, 720), (q + 6, 1160)], 5, rgb('8A5830'), .7) for q in range(80, 2060, 210)]; c.rectangle(0, 672, 2060, 22); fillc(c, (.2, .1, .05), .22)
        c.set_source_surface(once('wheelroom7', 2060, 1160, base, False), -70, -40); c.paint()
        for i, (a, b) in enumerate(WINS7):
            c.save(); rr(c, a, 118, b - a, 440, 34); c.clip(); view(c)
            if drop > .01: R = random.Random(i + 4); [line(c, [(xx, yy), (xx - 5, yy + 26 + 20 * R.random())], 6, (.85, .93, 1), .45 * drop) for _ in range(16) for xx in (R.uniform(a, b),) for yy in ((R.uniform(100, 560) + t * R.uniform(40, 190)) % 460 + 100,)]
            line(c, [(a + 40, 470), (a + 120, 190)], 26, (1, 1, 1), .07); line(c, [(a + 96, 490), (a + 170, 250)], 12, (1, 1, 1), .07); c.restore(); rr(c, a, 118, b - a, 440, 34); c.set_source_rgb(*INK); c.set_line_width(34); c.stroke_preserve(); c.set_source_rgb(*rgb('33508E')); c.set_line_width(17); c.stroke()
            for q in (a + 26, b - 26): c.arc(q, 132, 5, 0, 2 * math.pi); fillc(c, 'BFD0F4')
        if things:
            radio3(c, 330, 548, 150, t, on=radio_on, talk=talk, mic=mic)
            if tin: rr(c, 1560, 520, 170, 94, 16); fill_stroke(c, rgb('4F8FD0'), 10); rr(c, 1550, 500, 190, 34, 12); fill_stroke(c, rgb('3A70AC'), 9); text(c, 'COOKIES', 1645, 583, 34, PAPER)
            c.save(); c.translate(1400, 612); c.rectangle(-34, -66, 62, 66); fill_stroke(c, rgb('E8743C'), 9); c.new_path(); c.arc(32, -34, 18, -math.pi / 2, math.pi / 2); c.set_source_rgb(*INK); c.set_line_width(16); c.stroke_preserve(); c.set_source_rgb(*rgb('E8743C')); c.set_line_width(7); c.stroke(); c.restore()
            c.new_path(); c.move_to(700, 612); c.curve_to(705, 575, 745, 560, 790, 560); c.curve_to(835, 560, 875, 575, 880, 612); c.close_path(); fill_stroke(c, rgb('8E6238'), 9); compass7(c, 790, 520, 84, brg, t, .06 * math.sin(t * .9) * sway, lost=lost, ghost=ghost)
        if bird: bird(c)
        c.save(); c.translate(1770, 96); c.rotate(sw); line(c, [(0, -10), (0, 26)], 9, INK); lcol = lanterncol or SUN; lantern(c, 0, 132, 190, lit=lamp_); bow(c, 0, 26, 40, t, .25); (glow(c, 0, 140, 330, lcol, .50 * lamp_), glow(c, 0, 140, 120, SUN_L, .7 * lamp_)) if lamp_ > .02 else None; c.restore()
        if actors: actors(c)
        if wheel: wheel3(c, 1010, 1010, 250, wrot + .04 * math.sin(t * .8) * sway, 1.0, 'B9784A')
        if dark > .01: night(c, dark, ((1770, 230, 620, .85),) if lamp_ > .3 else (), (.03, .04, .13))
        if fl > .01: c.set_source_rgba(.95, .14, .20, .26 * fl); c.paint()
        if front: front(c)
def rail7(c, t, y=880, tilt=0.0, coil=True, col=RED, amp=5.0):
    """The side of the boat close to us, in front of somebody who stands on deck: hides where a bust ends."""
    y += amp * math.sin(t * 1.1); c.save(); c.translate(W / 2, y); c.rotate(tilt); ink = inkk(); c.rectangle(-W, 34, 2 * W, 700); fsq(c, col, 14); c.rectangle(-W, -26, 2 * W, 64); fsq(c, CREAM, 14); c.rectangle(-W, 14, 2 * W, 14); c.set_source_rgba(*Q('D8BE92'), .8); c.fill(); [line(c, [(q, 60), (q, 400)], 6, mix(Q(col), ink, .35), .5) for q in range(-1100, 1200, 260)]
    if coil:
        for j in range(4): c.new_path(); c.save(); c.translate(610, 10 - 15 * j); c.scale(1, .26); c.arc(0, 0, 118 - 6 * j, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*ink); c.set_line_width(27); c.stroke_preserve(); c.set_source_rgb(*Q('F2C27A')); c.set_line_width(15); c.stroke()
    c.restore()
def front7(c, x, y, s, t=0.0, tilt=0.0, lamp=0.0, lampc=None, who=None, win=0.0, lw=.014, name=True, ribbon=0.0, col=RED, rope_=None, nose=0.0):
    """Stay Put from the front, coming at us. x, y: her water line; s: how wide she is. who(c): somebody behind the lamp on the roof."""
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s); ink = inkk(); f7 = lambda q, k=1.0: fsq(c, q, lw * k)
    line(c, [(.0, -.95), (.0, -1.42)], .026, ink); line(c, [(.0, -.95), (.0, -1.415)], .011, Q('C9B28A')); line(c, [(-.09, -1.26), (.09, -1.26)], .014, ink)
    for k in (-1, 1): line(c, [(0, -1.40), (k * .46, -.56)], .0045, ink)
    if who: who(c)
    c.new_path(); c.move_to(-.33, -.40); c.line_to(-.30, -.93); c.line_to(.30, -.93); c.line_to(.33, -.40); c.close_path(); f7(CREAM)
    for a, b in ((-.262, -.105), (-.080, .080), (.105, .262)): c.rectangle(a, -.865, b - a, .21); c.set_source_rgb(*mix(Q('2C3A62'), rgb('FFD27A'), win)); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    rr(c, -.36, -.965, .72, .052, .02); f7(NAVY)
    lifering7(c, -.21, -.555, .058); lifering7(c, .21, -.555, .058)
    # hull: two bows that meet in the stem
    HL = lambda: (c.new_path(), c.move_to(0, -.66 + nose), c.curve_to(-.22, -.60, -.44, -.52, -.50, -.40), c.curve_to(-.49, -.20, -.40, .02, -.24, .12), c.line_to(.24, .12), c.curve_to(.40, .02, .49, -.20, .50, -.40), c.curve_to(.44, -.52, .22, -.60, 0, -.66 + nose), c.close_path())
    HL(); f7(col); c.save(); HL(); c.clip(); c.new_path(); c.move_to(0, -.7); c.curve_to(.02, -.4, .02, -.1, 0, .2); c.line_to(.6, .2); c.line_to(.6, -.7); c.close_path(); c.set_source_rgba(*Q(RED_D), .75); c.fill(); c.rectangle(-.6, -.030, 1.2, .3); fillc(c, Q(NAVY)); line(c, [(-.6, -.036), (.6, -.036)], .016, Q(CREAM)); c.restore()
    if name:
        for k, w in ((-1, 'STAY'), (1, 'PUT')): c.save(); c.translate(k * .245, -.205); c.transform(cairo.Matrix(1, k * -.22 * -1, k * -.10, 1, 0, 0)); text(c, w, 0, 0, .155, Q(CREAM, max(.6, AMB[0])), stroke=.009, stroke_col=ink); c.restore()
    c.new_path(); c.move_to(-.505, -.405); c.curve_to(-.44, -.53, -.22, -.615, 0, -.675 + nose); c.curve_to(.22, -.615, .44, -.53, .505, -.405); c.set_source_rgb(*ink); c.set_line_width(.052); c.stroke_preserve(); c.set_source_rgb(*Q(CREAM)); c.set_line_width(.026); c.stroke(); line(c, [(0, -.65 + nose), (0, .10)], .022, ink)
    if rope_: rope(c, rope_, .020, 'F2C27A')
    # the searchlight on the roof
    line(c, [(0, -.95), (0, -1.02)], .040, ink); c.arc(0, -1.075, .098, 0, 2 * math.pi); f7('8D99BE'); L7 = lampc or RIB; c.arc(0, -1.075, .076, 0, 2 * math.pi); fill_stroke(c, mix(Q('CFE0EE'), mix(L7, (1, 1, 1), .72), lamp), lw * .8, ink)
    if lamp > .01: glow(c, 0, -1.075, 1.15, L7, .75 * lamp); glow(c, 0, -1.075, .42, mix(L7, (1, 1, 1), .45), .95 * lamp); [line(c, [(math.cos(a) * .12, -1.075 + math.sin(a) * .12), (math.cos(a) * (.30 + .16 * (j % 2)), -1.075 + math.sin(a) * (.30 + .16 * (j % 2)))], .012, mix(L7, (1, 1, 1), .6), .75 * lamp) for j in range(12) for a in (j * math.pi / 6 + .1,)]
    c.restore()
def seatop7(c, t, tod='one', z=1.0, seed=2, drift=(0, 0), a=.55):
    """The sea from straight above: one flat colour and small white curves."""
    P = OC[tod]; col = mix(rgb(P['sea'][2]), rgb(P['sea'][3]), .35); c.set_source_rgb(*col); c.paint(); R = random.Random(seed); cr = rgb(P['crest'])
    for i in range(7): x, y = R.uniform(0, W), R.uniform(0, H); oval(c, x, y, R.uniform(260, 620), R.uniform(70, 170), -.2); fillc(c, mix(col, rgb(P['sea'][1 if i % 2 else 4]), .45), .45)
    n = 88
    for i in range(n):
        x = (R.uniform(0, W + 300) + drift[0] * t) % (W + 300) - 150; y = (R.uniform(0, H + 200) + drift[1] * t) % (H + 200) - 100; q = (30 + 46 * R.random()) * z; k = .5 + .5 * math.sin(t * R.uniform(.5, 1.2) + i); c.new_path(); c.arc(x, y + q, q, -math.pi * .72, -math.pi * .28); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*mix(col, cr, .7), a * k); c.set_line_width(5 * z); c.stroke()
def top7(c, x, y, s, rot=0.0, t=0.0, him=True, lamp=0.0, lit=1.0, name=False, col=RED, letter=None):
    """Stay Put from above, bow up at rot 0. s: her length."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); ink = inkk(); f7 = lambda q, k=1.0: fsq(c, q, .018 * k)
    H_ = lambda: (c.new_path(), c.move_to(0, -.52), c.curve_to(.13, -.38, .175, -.18, .17, .05), c.line_to(.145, .46), c.line_to(-.145, .46), c.line_to(-.17, .05), c.curve_to(-.175, -.18, -.13, -.38, 0, -.52), c.close_path())
    H_(); f7(col, 1.4); c.save(); c.scale(.80, .88); H_(); c.restore(); f7('B9784A', .8); [line(c, [(q, .02), (q, .40)], .008, Q('8A5830'), .8) for q in (-.08, 0, .08)]
    rr(c, -.115, -.215, .23, .24, .03); f7(NAVY); rr(c, -.088, -.190, .176, .19, .02); f7('2F4A86', .6); oval(c, 0, -.185, .034, .044); f7(CREAM, .7)
    if him: c.arc(.0, .17, .070, 0, 2 * math.pi); f7('E4E9FF', .8); c.arc(.0, .17, .060, 0, 2 * math.pi); fillc(c, Q(EMBER)); c.new_path(); c.arc(0, .115, .045, math.pi, 2 * math.pi); c.close_path(); f7(EMBER_D, .6)
    for q in (.30, .38): rr(c, -.115, q, .08, .065, .01); f7('D6A75C', .6)
    if lamp > .01: glow(c, 0, -.20, 1.3, RIB, .8 * lamp); glow(c, 0, -.20, .4, rgb('FFC8BC'), .95 * lamp)
    c.restore()
def buoytop7(c, x, y, s, fl=0.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); f7 = lambda q, k=1.0: fsq(c, q, .035 * k); c.arc(0, 0, .5, 0, 2 * math.pi); f7(RED); c.arc(0, 0, .40, 0, 2 * math.pi); f7('E85A54', .6); [line(c, [(math.cos(a) * .36, math.sin(a) * .36), (math.cos(a) * .12, math.sin(a) * .12)], .05, inkk()) for a in (.78, 2.35, 3.92, 5.5)]; rr(c, -.17, -.17, .34, .34, .05); f7('4A5272', .8); c.arc(0, 0, .11, 0, 2 * math.pi); fill_stroke(c, mix(Q('9A2230'), rgb('FFD8CC'), fl), .03, inkk())
    if fl > .01: glow(c, 0, 0, 2.6, RIB, .8 * fl); glow(c, 0, 0, .8, rgb('FF9A90'), .9 * fl)
    c.restore()

# ---------------- the chart: old paper, blue ink ----------------
CW, CHH = 2880, 1620
HARB, MOL, LHP, N1P, N2P, N3P, N4P, FISHP, SHIPP = (505, 775), (1130, 560), (1500, 950), (1500, 1395), (2130, 950), (1505, 285), (2390, 150), (1360, 1370), (948, 440)      # places on the chart
INKB, INKR, CPAP = rgb('2B3A66'), rgb('C23A3E'), rgb('F2E2BE')
COAST7 = [(650, -20), (560, 180), (600, 330), (690, 470), (640, 600), (520, 640), (420, 700), (400, 790), (450, 870), (560, 900), (680, 960), (720, 1100), (610, 1260), (640, 1420), (730, 1640)]
def smooth7(P, n=8):
    """A soft line through points."""
    out = []
    for i in range(len(P) - 1):
        a, b, d, e = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        for j in range(n): v = j / n; out.append(tuple(.5 * (2 * b[k] + (d[k] - a[k]) * v + (2 * a[k] - 5 * b[k] + 4 * d[k] - e[k]) * v * v + (3 * b[k] - a[k] - 3 * d[k] + e[k]) * v ** 3) for k in (0, 1)))
    return out + [P[-1]]
def paper7(c, w, h, seed=1, col=CPAP):
    c.set_source_rgb(*col); c.rectangle(0, 0, w, h); c.fill(); R = random.Random(seed)
    for _ in range(26): soft(c, R.uniform(0, w), R.uniform(0, h), R.uniform(120, 420), R.uniform(80, 260), rgb(R.choice(('D9BE8C', 'E6CFA0', 'FFF4DC'))), R.uniform(.10, .30))
    for _ in range(500): c.arc(R.uniform(0, w), R.uniform(0, h), R.uniform(.8, 2.2), 0, 2 * math.pi); fillc(c, 'B08A54', R.uniform(.10, .35))
def molarmark(c, x, y, s, col=INKB):
    """The rocks on the chart: five small teeth inside a dotted line."""
    c.new_path(); c.save(); c.translate(x, y); c.scale(1.5, 1); c.arc(0, 0, s * 1.05, 0, 2 * math.pi); c.restore(); c.set_dash([s * .10, s * .12]); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*col); c.set_line_width(s * .06); c.stroke(); c.set_dash([])
    for i, (dx, dy) in enumerate(((-.95, .1), (-.42, -.28), (.08, .22), (.52, -.22), (1.0, .14))): c.save(); c.translate(x + dx * s, y + dy * s); c.scale(s * .44, s * .44); c.new_path(); c.move_to(-.42, .42); c.curve_to(-.55, -.2, -.45, -.55, -.24, -.55); c.curve_to(-.08, -.55, -.08, -.30, 0, -.30); c.curve_to(.08, -.30, .08, -.55, .24, -.55); c.curve_to(.45, -.55, .55, -.2, .42, .42); c.curve_to(.30, .60, .16, .30, 0, .30); c.curve_to(-.16, .30, -.30, .60, -.42, .42); c.close_path(); fillc(c, mix(CPAP, col, .30)); c.set_source_rgb(*col); c.set_line_width(.13); c.stroke_preserve() if False else None; c.new_path(); c.move_to(-.42, .42); c.curve_to(-.55, -.2, -.45, -.55, -.24, -.55); c.curve_to(-.08, -.55, -.08, -.30, 0, -.30); c.curve_to(.08, -.30, .08, -.55, .24, -.55); c.curve_to(.45, -.55, .55, -.2, .42, .42); c.curve_to(.30, .60, .16, .30, 0, .30); c.curve_to(-.16, .30, -.30, .60, -.42, .42); c.close_path(); c.stroke(); c.restore()
def buoymark(c, x, y, s, k=1.0, label=True):
    """Buoy six on the chart: a small red diamond on a dot."""
    if k <= .02: return
    c.save(); c.translate(x, y); c.scale(k, k); c.arc(0, 0, s * .16, 0, 2 * math.pi); c.set_source_rgb(*INKB); c.set_line_width(s * .07); c.stroke(); c.new_path(); c.move_to(0, -s * .16); c.line_to(-s * .30, -s * .62); c.line_to(0, -s * 1.10); c.line_to(s * .30, -s * .62); c.close_path(); fill_stroke(c, INKR, s * .07, INKB)
    if label: text(c, '6', s * .62, -s * .42, s * .66, INKR, align='l'); text(c, 'Fl R 4s', s * 1.14, -s * .46, s * .40, INKR, font='Patrick Hand', align='l')
    c.restore()
def miniship7(c, x, y, s, a=1.0, col=INKB, red=0.0, light=0.0):
    """The tiny ship next to the Molars."""
    c.save(); c.translate(x, y); c.scale(s, s); c.new_path(); c.move_to(-.55, -.10); c.line_to(.58, -.16); c.line_to(.42, .20); c.line_to(-.42, .20); c.close_path(); c.set_source_rgba(*mix(mix(CPAP, col, .55), INKR, red), a); c.fill_preserve(); c.set_source_rgba(*col, a); c.set_line_width(.07); c.stroke(); line(c, [(0, -.12), (0, -.78)], .07, col, a); line(c, [(0, -.72), (.54, -.18)], .03, col, a); line(c, [(0, -.72), (-.5, -.12)], .03, col, a); c.arc(0, -.84, .12, 0, 2 * math.pi); fillc(c, mix(col, SUN, light), a); c.rectangle(-.22, -.30, .30, .17); fillc(c, col, a)
    if light > .01: glow(c, 0, -.84, .9, SUN, .8 * light * a)
    c.restore()
def chart_base(c):
    paper7(c, CW, CHH); K = smooth7(COAST7); lab = lambda s, x, y, z, rot=0.0, col=INKB, f='Patrick Hand', al='c': (c.save(), c.translate(x, y), c.rotate(rot), text(c, s, 0, 0, z, col, font=f, align=al), c.restore())
    for i in range(1, 9): line(c, [(i * 340, 0), (i * 340, CHH)], 2, INKB, .16)
    for i in range(1, 5): line(c, [(0, i * 340 - 60), (CW, i * 340 - 60)], 2, INKB, .16)
    for w, a in ((150, .10), (95, .14), (46, .20)): line(c, K, w, rgb('6FA6B8'), a)
    c.new_path(); c.move_to(-20, -20); [c.line_to(*p) for p in K]; c.line_to(-20, CHH + 20); c.close_path(); fillc(c, 'E3C68C'); c.set_source_rgb(*INKB); c.set_line_width(6); c.stroke()
    R = random.Random(4)
    for _ in range(46):
        x, y = R.uniform(20, 560), R.uniform(20, CHH - 20); e = min(p[0] for p in K if abs(p[1] - y) < 60)
        if x < e - 70 and not (320 < x < 620 and 620 < y < 960): line(c, [(x - 11, y), (x, y - 26), (x + 11, y)], 4, INKB, .7); line(c, [(x, y), (x, y + 9)], 4, INKB, .7)
    seen = [(MOL[0], MOL[1]), SHIPP, (1230, 500), (1330, 490)]
    for i in range(420):      # how deep it is
        x, y = R.uniform(700, CW - 60), R.uniform(50, CHH - 50)
        if min(math.dist((x, y), q) for q in seen) < 118: continue
        if min(math.dist((x, y), p) for p in K) < 110 or math.dist((x, y), MOL) < 250 or math.dist((x, y), LHP) < 190 or (x > 2150 and y > 1010) or (x > 1960 and y < 240): continue
        seen.append((x, y))
        d = int(60 + .09 * (x - 700) + R.uniform(-25, 40)) if x < 1200 else int(120 + .11 * (x - 900) + R.uniform(-30, 60)); near = abs(x - LHP[0]) < 330 and 40 < y - LHP[1] < 140; None if near else lab(str(d), x, y, 34, 0, mix(CPAP, INKB, .72))      # none that touches the lighthouse's name
    for i, (dx, dy) in enumerate(((-190, 40), (-118, 112), (128, 104), (206, 30), (-96, -104))): lab('20', MOL[0] + dx, MOL[1] + dy + 10, 36, 0, INKR)
    for i, (dx, dy) in enumerate(((-262, -40), (-190, 160), (40, 206), (246, 124), (300, -50), (30, -186))): lab(str((60, 74, 88, 96, 90, 82)[i]), MOL[0] + dx, MOL[1] + dy + 10, 34, 0, mix(CPAP, INKB, .72))
    molarmark(c, *MOL, 74); lab('THE MOLARS', MOL[0], MOL[1] + 172, 54, 0, INKB, 'Lilita One')
    # houses of the harbor
    for i, (dx, dy, q) in enumerate(((-130, -20, 1.0), (-96, 34, .9), (-150, 58, .8), (-60, -58, .8), (-110, -82, .7))): x, y = HARB[0] + dx, HARB[1] + dy; c.rectangle(x - 17 * q, y - 14 * q, 34 * q, 24 * q); fillc(c, CPAP); c.rectangle(x - 17 * q, y - 14 * q, 34 * q, 24 * q); c.set_source_rgb(*INKB); c.set_line_width(4); c.stroke(); line(c, [(x - 22 * q, y - 13 * q), (x, y - 36 * q), (x + 22 * q, y - 13 * q)], 5, INKR)
    lab('BUTTON', 250, 640, 54, 0, INKB, 'Lilita One'); lab('HARBOR', 250, 694, 54, 0, INKB, 'Lilita One')
    # lighthouse
    x, y = LHP; c.save(); c.translate(x, y); c.new_path(); c.move_to(-70, 34); c.curve_to(-50, 0, -30, 6, 0, 0); c.curve_to(30, 4, 60, 6, 74, 34); c.curve_to(40, 50, -40, 50, -70, 34); c.close_path(); fillc(c, 'E3C68C'); c.set_source_rgb(*INKB); c.set_line_width(5); c.stroke(); c.new_path(); c.move_to(-15, 16); c.line_to(-9, -50); c.line_to(9, -50); c.line_to(15, 16); c.close_path(); fillc(c, 'FFFDF2'); c.new_path(); c.move_to(-15, 16); c.line_to(-9, -50); c.line_to(9, -50); c.line_to(15, 16); c.close_path(); c.set_source_rgb(*INKB); c.set_line_width(5); c.stroke(); c.rectangle(-13, -16, 26, 14); fillc(c, INKB); c.arc(0, -62, 11, 0, 2 * math.pi); fillc(c, SUN); [line(c, [(math.cos(a) * 20, -62 + math.sin(a) * 20), (math.cos(a) * 32, -62 + math.sin(a) * 32)], 5, rgb('E0982A')) for a in [math.pi * k / 4 for k in range(8)]]; c.restore(); lab('BUTTON ROCK LIGHT', x, y + 92, 44, 0, INKB, 'Lilita One')
    # rose, title
    x, y = 2480, 1290; [(c.arc(x, y, q, 0, 2 * math.pi), c.set_source_rgba(*INKB, .8), c.set_line_width(4), c.stroke()) for q in (200, 176)]; [line(c, [(x + math.sin(a) * q, y - math.cos(a) * q), (x + math.sin(a) * 198, y - math.cos(a) * 198)], 4, INKB, .8) for i in range(72) for a in (i * math.pi / 36,) for q in ((178 if i % 6 else 160),)]
    for i in range(8): a = i * math.pi / 4; q = 150 if i % 2 == 0 else 86; [(c.new_path(), c.move_to(x, y), c.line_to(x + math.sin(a + k * .32) * 34, y - math.cos(a + k * .32) * 34), c.line_to(x + math.sin(a) * q, y - math.cos(a) * q), c.close_path(), fillc(c, INKB if k > 0 else CPAP), c.new_path(), c.move_to(x, y), c.line_to(x + math.sin(a + k * .32) * 34, y - math.cos(a + k * .32) * 34), c.line_to(x + math.sin(a) * q, y - math.cos(a) * q), c.close_path(), c.set_source_rgb(*INKB), c.set_line_width(3), c.stroke()) for k in (-1, 1)]
    [lab(s, x + math.sin(i * math.pi / 2) * 232, y - math.cos(i * math.pi / 2) * 232 + 18, 56, 0, INKR if s == 'N' else INKB, 'Lilita One') for i, s in enumerate('NESW')]
    rr(c, 2010, 60, 720, 150, 10); c.set_source_rgba(*INKB, .85); c.set_line_width(5); c.stroke(); lab('BUTTON HARBOR AND', 2370, 122, 52, 0, INKB, 'Lilita One'); lab('WHAT IS AROUND IT, 1958', 2370, 180, 46, 0, INKB, 'Lilita One')
    c.set_source_rgba(*INKB, .9); c.rectangle(14, 14, CW - 28, CHH - 28); c.set_line_width(5); c.stroke(); c.rectangle(28, 28, CW - 56, CHH - 56); c.set_line_width(2); c.stroke()
def stain7(c, x, y, r, a=1.0):
    """What a mug leaves behind."""
    R = random.Random(5); c.save(); c.translate(x, y); [(c.new_path(), c.arc(R.uniform(-3, 3), R.uniform(-3, 3), r * q, R.uniform(0, 2), R.uniform(4.4, 7.4)), c.set_source_rgba(.52, .32, .14, .30 * a), c.set_line_width(r * w), c.stroke()) for q, w in ((1.0, .10), (.97, .05), (1.03, .04))]; soft(c, 0, 0, r * .9, r * .8, rgb('9A6A34'), .10 * a); c.restore()
def chart7(c, t=0.0, x=1440, y=810, z=.667, rot=0.0, buoy=1.0, ship=1.0, shipred=0.0, over=None, dim_=0.0, stain=True):
    """The chart, seen by a camera at (x, y) with zoom z (.667 shows all of it)."""
    with Look(c, x, y, z, rot, box=(-60, -60, CW + 60, CHH + 60)):
        c.set_source_surface(once('chart7', CW + 120, CHH + 120, lambda c: (c.set_source_rgb(*rgb('5A3A2A')), c.paint(), c.translate(60, 60), chart_base(c)), False), -60, -60); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint()
        if stain: stain7(c, 958, 430, 92)
        miniship7(c, SHIPP[0], SHIPP[1], 46, ship, red=shipred); buoymark(c, MOL[0] + 22, MOL[1] - 60, 62, buoy)
        if over: over(c)
        if dim_ > .01: c.rectangle(-100, -100, CW + 200, CHH + 200); fillc(c, (.10, .06, .10), dim_)
def path7(P, k):
    """The first part k (0..1) of a line."""
    D = [0]; [D.append(D[-1] + math.dist(a, b)) for a, b in zip(P, P[1:])]; L_ = D[-1] * clamp(k); out = [P[0]]
    for i in range(1, len(P)):
        if D[i] <= L_: out.append(P[i])
        else: v = (L_ - D[i - 1]) / max(1e-6, D[i] - D[i - 1]); out.append((lerp(P[i - 1][0], P[i][0], v), lerp(P[i - 1][1], P[i][1], v))); break
    return out
def drawn7(c, P, k, w=9, col=INKR, dash=None):
    """A pencil line that is being drawn."""
    if k <= .005: return
    Q_ = path7(P, k); c.save(); c.set_dash(dash) if dash else None; line(c, Q_, w, col, .92) if len(Q_) > 1 else None; c.restore(); return Q_[-1]
TRACK7 = smooth7([N1P, (1720, 1330), (1960, 1190), N2P, (2160, 700), (1960, 460), N3P], 10); STORM7 = smooth7([N3P, (1640, 120), (1980, 90), N4P], 10); BACK7 = smooth7([N4P, (2150, 330), (1780, 430), (1440, 560), (1210, 700), (900, 775), HARB], 10)
def pin7(c, x, y, s, k=1.0, col='E8354A', word=None, up=True, size=.62):
    if k <= .02: return
    c.save(); c.translate(x, y); c.scale(k, k); oval(c, 4, 4, s * .30, s * .10); fillc(c, (0, 0, 0), .25); line(c, [(0, 0), (0, -s * .8)], s * .09, INK); c.arc(0, -s * .95, s * .30, 0, 2 * math.pi); fill_stroke(c, rgb(col), s * .09); c.arc(-s * .09, -s * 1.05, s * .08, 0, 2 * math.pi); fillc(c, (1, 1, 1), .7)
    if word: w = tw(word, s * size) + s * .5; yy = -s * 1.9 if up else s * .62; rr(c, -w / 2, yy - s * .46, w, s * .92, s * .22); fill_stroke(c, PAPER, s * .09); text(c, word, 0, yy + s * size * .35, s * size, INK)
    c.restore()

# ---------------- the chart comes alive: the lightship in ink ----------------
def _j(P, a, seed): R = random.Random(seed); return [(x + R.uniform(-a, a), y + R.uniform(-a, a)) for x, y in P]
def ink7(c, P, w=6, col=INKB, t=0.0, a=1.0, j=1.6, seed=0): line(c, _j(P, j, seed * 31 + int(t * 7) % 3), w, col, a)
def inksea7(c, t, y0=600, amp=1.0, a=1.0, rows=7, storm=0.0, wash_=True):
    """A sea drawn with a pen: rows of small arcs that move. Every row covers what is behind it."""
    pc = mix(CPAP, rgb('7FB0BE'), .42 + .12 * storm)
    for i in range(rows):
        v = i / max(1, rows - 1); y = y0 + (H + 40 - y0) * v ** 1.25; L_ = 74 + 150 * v; h = (9 + 26 * v) * amp * (1 + 1.6 * storm); off = (t * (28 + 30 * v) * (1 if i % 2 else -1) * (1 + storm)) % L_; P = []
        for j in range(-2, int(W / L_) + 3):
            x = j * L_ + off; P += [(x + L_ * q, y - h * lerp(math.sin(math.pi * q), 1.25 * (1 - math.sin(math.pi * q)), storm) + 5 * math.sin(t * 1.3 + (x + L_ * q) / 260 + i)) for q in (0, .08, .2, .35, .5, .65, .8, .92)]
        P = _j(P, 1.4, i * 31 + int(t * 7) % 3)
        if wash_: c.new_path(); c.move_to(P[0][0], H + 60); [c.line_to(*p) for p in P]; c.line_to(P[-1][0], H + 60); c.close_path(); fillc(c, mix(pc, rgb('5F97A8'), .20 * v), a)
        line(c, P, 3.5 + 3.5 * v, INKB, a * (.60 + .35 * v))
def lightship7(c, x, y, s, t=0.0, tilt=0.0, wash_=1.0, light=0.0, crew=0, word='MOLARS', a=1.0, chain=0.0, ink=1.0, wave=0.0):
    """The lightship in ink with a red wash. x, y: middle of her water line; s: her length."""
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s); iw = .0095; I_ = lambda P, w=1.0: line(c, _j(P, .0022, int(t * 7) % 3 + len(P)), iw * w, INKB, a)
    HP = [(-.52, -.17), (-.30, -.135), (0, -.128), (.28, -.150), (.55, -.225), (.50, -.05), (.44, .06), (-.44, .06), (-.49, -.05)]
    if chain > .01: c.save(); c.rectangle(-2, -.4, 4, .4 + 1.6 * chain); c.clip(); ink7(c, [(.47, -.05), (.52, .30), (.50, .62), (.56, .95)], iw * 1.6, INKB, t, a, .002); c.restore()
    poly(c, HP); fillc(c, mix(CPAP, INKR, .86 * wash_), a); I_(HP + HP[:1], 1.3)
    for k, h_ in ((-.24, .72), (.22, .78)):
        I_([(k - .012, -.14), (k - .008, -h_ + .07)], 1.0); I_([(k + .012, -.14), (k + .008, -h_ + .07)], 1.0); I_([(k - .05, -h_ + .10), (k + .05, -h_ + .10)]); c.rectangle(k - .032, -h_, .064, .10); fillc(c, mix(CPAP, SUN, .30 + .7 * light), a); I_([(k - .032, -h_), (k + .032, -h_), (k + .032, -h_ + .10), (k - .032, -h_ + .10), (k - .032, -h_)]); I_([(k - .04, -h_), (k, -h_ - .04), (k + .04, -h_)])
        if light > .01: glow(c, k, -h_ + .05, .34, SUN, .80 * light * a); [I_([(k + math.cos(q) * .075, -h_ + .05 + math.sin(q) * .075), (k + math.cos(q) * .125, -h_ + .05 + math.sin(q) * .125)], .9) for q in [math.pi * z / 4 for z in range(8)]]
        I_([(k, -h_ + .12), (k + .27 * (1 if k > 0 else -1), -.19)], .5)
    for x0, x1, y0 in ((-.14, .10, -.26), (.30, .40, -.255)): c.rectangle(x0, y0, x1 - x0, .125); fillc(c, 'FFF6E0', a); I_([(x0, y0 + .12), (x0, y0), (x1, y0), (x1, y0 + .12)]); [I_([(q, y0 + .035), (q + .03, y0 + .035), (q + .03, y0 + .07), (q, y0 + .07), (q, y0 + .035)], .6) for q in [x0 + .02 + .055 * z for z in range(int((x1 - x0) / .06))]]
    c.rectangle(-.045, -.40, .055, .14); fillc(c, mix(CPAP, INKB, .35), a); I_([(-.045, -.26), (-.045, -.40), (.01, -.40), (.01, -.26)])
    text(c, word, -.01, .012, .155 if len(word) < 8 else .12, mix(INKB, mix(CPAP, (1, 1, 1), .75), clamp(wash_ * 1.2)), track=.012)
    for i in range(int(crew)):
        px = -.44 + .092 * i; h_ = .075; b = .006 * math.sin(t * 5 + i); I_([(px, -.15), (px, -.15 - h_)], 1.4); c.arc(px, -.15 - h_ - .022 + b, .020, 0, 2 * math.pi); fillc(c, 'F6D9B4', a); c.arc(px, -.15 - h_ - .022 + b, .020, 0, 2 * math.pi); c.set_source_rgba(*INKB, a); c.set_line_width(iw * .8); c.stroke(); q = .5 + .5 * math.sin(t * 6 + i * 1.3); I_([(px, -.15 - h_ * .8), (px + .03, -.15 - h_ * (.8 + .5 * q * wave))], .9)
    c.restore()
def inkship7(c, x, y, s, t=0.0, kind=0, face=1, tilt=0.0, a=1.0, col=None, scared=0.0):
    """Other ships in ink: 0 a steamer, 1 a sailing ship, 2 a small one."""
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s * face, s); w = .013; I_ = lambda P, k=1.0: line(c, _j(P, .003, int(t * 7) % 3 + len(P)), w * k, INKB, a); HP = [(-.5, -.12), (.52, -.18), (.42, .06), (-.42, .06)]; poly(c, HP); fillc(c, col or mix(CPAP, INKB, .28), a); I_(HP + HP[:1], 1.2)
    if kind == 0: [(c.rectangle(x0, y0, wd, h_), fillc(c, 'FFF6E0', a), I_([(x0, y0 + h_), (x0, y0), (x0 + wd, y0), (x0 + wd, y0 + h_)])) for x0, y0, wd, h_ in ((-.30, -.26, .50, .13), (-.20, -.35, .30, .09))]; [(c.rectangle(q, -.56, .07, .21), fillc(c, mix(CPAP, INKB, .5), a), I_([(q, -.35), (q, -.56), (q + .07, -.56), (q + .07, -.35)])) for q in (-.12, .02)]; [puff(c, .0 - .16 * v - .06, -.62 - .16 * v, .03 + .08 * v, INKB, .20 * a * (1 - v)) for z in range(5) for v in (((t * .5 + z / 5) % 1),)]
    elif kind == 1:
        for k, h_ in ((-.22, .72), (.12, .82)): I_([(k, -.14), (k, -h_)]); [(poly(c, [(k - .13 + .02 * z, -h_ + .06 + .19 * z), (k + .13 - .0 * z, -h_ + .06 + .19 * z), (k + .16, -h_ + .22 + .19 * z), (k - .15, -h_ + .22 + .19 * z)]), fillc(c, 'FFF6E0', a), I_([(k - .13, -h_ + .06 + .19 * z), (k + .13, -h_ + .06 + .19 * z), (k + .16, -h_ + .22 + .19 * z), (k - .15, -h_ + .22 + .19 * z), (k - .13, -h_ + .06 + .19 * z)])) for z in range(3)]
    else: c.rectangle(-.10, -.30, .24, .16); fillc(c, 'FFF6E0', a); I_([(-.10, -.14), (-.10, -.30), (.14, -.30), (.14, -.14)]); I_([(-.02, -.30), (-.02, -.52)])
    c.restore()

# ---------------- under water, and the Molars ----------------
UW = {'night': ('1E5C78', '15486A', '0F365A', '0A2746', '071A33', '041022'), 'day': ('6CC8CC', '46A8BC', '2A84A6', '1A628C', '10446E', '0A2C50'), 'red': ('8E1826', '641020', '430A1A', '2C0714', '1A040E', '0C0208'), 'ledge': ('2A7088', '1E5A78', '164866', '103852', '0B2A40', '071C2E'), 'black': ('0C2036', '091A2E', '071424', '050F1C', '030A14', '02060C')}
def under7(c, t, kind='night', top=None, rays_=1.0, motes=50, dy=0.0, fl=0.0, h=H):
    """Water from the side in flat bands, darker below. top: where the surface is (None: we are deeper); dy: how far down the picture has moved."""
    S = UW[kind]; n = len(S); c.set_source_rgb(*rgb(S[0 if dy < 40 else -1])); c.paint(); y0 = top if top is not None else 0; span = h - y0
    for i in range(n + 3):
        yy = y0 + span * (i / n) - dy
        if yy > H + 60: break
        c.new_path(); c.move_to(-20, H + 40); [c.line_to(x, yy + 12 * math.sin(x / 260 + i * 1.7 + t * .25) + 7 * math.sin(x / 97 + i * 3 - t * .3)) for x in range(-20, W + 40, 30)]; c.line_to(W + 40, H + 40); c.close_path(); fillc(c, S[min(n - 1, i)])
    if rays_ > .01:
        for i in range(6): x = 180 + 330 * i + 40 * math.sin(t * .4 + i); wd = 70 + 40 * (i % 3); g = cairo.LinearGradient(0, y0 - dy, 0, y0 - dy + span * .8); g.add_color_stop_rgba(0, 1, 1, .9, .16 * rays_); g.add_color_stop_rgba(1, 1, 1, .9, 0); c.new_path(); c.move_to(x, y0 - dy); c.line_to(x + wd, y0 - dy); c.line_to(x + wd * 2.0 - 200, y0 - dy + span * .8); c.line_to(x - 260, y0 - dy + span * .8); c.close_path(); c.set_source(g); c.fill()
    R = random.Random(3)
    for i in range(motes): x, y = (R.uniform(0, W) + 14 * t * R.uniform(-1, 1)) % W, (R.uniform(0, H) - dy * R.uniform(.7, 1.2) + 9 * t) % H; c.arc(x, y, R.uniform(1.5, 4), 0, 2 * math.pi); fillc(c, 'BFE8F0', R.uniform(.12, .42)) if y > y0 - dy + 10 else c.new_path()
def surf7(c, t, top, tod='one', hz=None, amp=8.0, edge=None, sky=True, clouds=()):
    """What is above the surface in a picture that is cut in half by it."""
    c.save(); P = [(x, top + amp * math.sin(x / 210 + t * 1.1) + amp * .5 * math.sin(x / 83 - t * 1.6)) for x in range(-20, W + 40, 20)]; c.new_path(); c.move_to(-20, -20); [c.line_to(*p) for p in P]; c.line_to(W + 40, -20); c.close_path(); c.clip()
    if sky: sky7(c, tod, hz or top + 10, t, clouds)
    c.restore(); return P
def tooth7(c, x, y, w, h, wet=0.0, kelp=0.0, t=0.0, seed=0, col='4A4658', tip=None, barn=1.0, lw=None, sway=1.0):
    """One of the Molars: a black rock that looks like a back tooth. x, y: the middle of its foot; h: up to its two cusps."""
    R = random.Random(seed); c.save(); c.translate(x, y); lw = lw or 9; ink = inkk(); j = lambda a: R.uniform(-a, a); a_, b_ = .92 + j(.08), 1.0 + j(.05)
    T_ = lambda: (c.new_path(), c.move_to(-w * .62, 20), c.curve_to(-w * .50, -h * .35, -w * .58, -h * .55, -w * .50, -h * .80), c.curve_to(-w * .44, -h * 1.02 * a_, -w * .22, -h * 1.04 * a_, -w * .12, -h * .90), c.curve_to(-w * .05, -h * .80, w * .05, -h * .80, w * .12, -h * .90), c.curve_to(w * .24, -h * 1.05 * b_, w * .46, -h * 1.0 * b_, w * .50, -h * .78), c.curve_to(w * .58, -h * .5, w * .50, -h * .3, w * .64, 20), c.close_path())
    T_(); fsq(c, col, lw); c.save(); T_(); c.clip(); c.new_path(); c.move_to(w * .16, 30); c.curve_to(w * .10, -h * .4, w * .22, -h * .7, w * .16, -h * 1.1); c.line_to(w, -h * 1.1); c.line_to(w, 30); c.close_path(); c.set_source_rgba(*Q('2A2838'), .55); c.fill(); line(c, [(-w * .40, -h * .74), (-w * .43, -h * .40), (-w * .40, -h * .12)], w * .055, Q('8A86A0'), .55 + .3 * wet); [line(c, [(w * q, -h * .62), (w * (q + .04), -h * .42), (w * (q - .02), -h * .20)], 6, ink, .6) for q in (-.12, .20)]
    if barn: [(c.arc(R.uniform(-.44, .46) * w, -h * R.uniform(.08, .62), R.uniform(3, 7), 0, 2 * math.pi), fillc(c, Q('D8D4E0'), .75)) for _ in range(int(16 * barn))]
    if wet > .01: [line(c, [(w * q, -h * .82 + h * .75 * v), (w * q, -h * .82 + h * .75 * v + 34)], 8, Q('DFF4FF'), .8 * wet * (1 - v)) for i, q in enumerate((-.34, -.18, .02, .26, .40)) for v in (((t * .8 + i * .37) % 1),)]
    c.restore()
    if kelp > .01:
        for i in range(5):
            kx = -w * .45 + w * .23 * i; q = h * .42 * kelp * (.7 + .5 * R.random()); y0_ = -h * .60 * (.5 + .3 * R.random()); P = [(kx + sway * (6 + 15 * z / 11) * math.sin(t * 1.4 + i * 1.7 + z * .62), y0_ - q * z / 11) for z in range(12)]; line(c, P, 19, ink); line(c, P, 10, Q('4E7A3E'))
    c.restore()
TEETH = ((250, 210, 330), (520, 260, 420), (830, 240, 380), (1130, 290, 450), (1450, 240, 390), (1720, 220, 330))      # x, width, height of the six in a row
def anchor7(c, x, y, s, rot=0.0, lw=.07):
    """His anchor. x, y: the ring on top."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); ink = inkk()
    for w, q in ((.19, ink), (.10, Q('9AA6CC'))): line(c, [(0, .10), (0, .92)], w, q); line(c, [(-.27, .24), (.27, .24)], w, q); c.new_path(); c.arc(0, .52, .43, .25, math.pi - .25); c.set_source_rgb(*q); c.set_line_width(w); c.stroke()
    for k in (-1, 1): c.new_path(); c.move_to(k * .28, .70); c.line_to(k * .52, .46); c.line_to(k * .50, .80); c.close_path(); fsq(c, '9AA6CC', lw)
    c.arc(0, 0, .11, 0, 2 * math.pi); c.set_source_rgb(*ink); c.set_line_width(.13); c.stroke_preserve(); c.set_source_rgb(*Q('9AA6CC')); c.set_line_width(.055); c.stroke(); c.restore()
def floor7(c, t, y=930, col='3A5A6A', seed=2, bumps=1.0):
    R = random.Random(seed); c.new_path(); c.move_to(-20, H + 40); [c.line_to(q, y + bumps * (22 * math.sin(q / 170 + seed) + 11 * math.sin(q / 61))) for q in range(-20, W + 40, 24)]; c.line_to(W + 40, H + 40); c.close_path(); fsq(c, col, 9); [(oval(c, R.uniform(0, W), y + R.uniform(40, 170), R.uniform(12, 40), R.uniform(8, 18)), fillc(c, mix(Q(col), Q('16283A'), .4))) for _ in range(26)]
def foam7(c, x, y, w, t, a=1.0, seed=0, up=1.0):
    """White water around a rock."""
    R = random.Random(seed)
    for i in range(9): v = (t * .7 + i * .29) % 1; q = R.uniform(-1, 1); oval(c, x + q * w * .62, y - up * 30 * math.sin(math.pi * v) * R.random(), w * (.10 + .10 * R.random()), 9 + 9 * R.random()); fillc(c, Q('F4FCFF'), a * (.55 + .4 * math.sin(math.pi * v)))
    for i in range(5): v = (t * .9 + i * .23) % 1; q = R.uniform(-1, 1); c.arc(x + q * w * .6, y - up * 90 * v * (1 - .4 * v), 7 * (1 - v) + 2, 0, 2 * math.pi); fillc(c, Q('F4FCFF'), a * (1 - v))

# ---------------- Button Harbor, Pearl's office, the board with the hooks ----------------
HOUSES = [(120, 300, 150, 'E8743C'), (290, 260, 130, '4F8FD0'), (430, 330, 140, 'F2EADA'), (590, 250, 150, 'E8506A'), (760, 310, 130, '5AA88C'), (900, 240, 150, 'F2B84A'), (1070, 300, 140, '8A5AA8'), (1230, 330, 120, 'F2EADA'), (200, 410, 140, '5AA88C'), (370, 440, 130, 'F2B84A'), (520, 420, 150, '6A7AB8'), (690, 440, 140, 'F2EADA'), (850, 420, 130, 'E8743C'), (1000, 440, 150, '4F8FD0'), (1170, 450, 130, 'E8506A')]
def harbor7(c, x, y, s, t=0.0, lit=0.0, mine=0.0, boats=0, office=True, tod='dock'):
    """The harbor on its hill, seen from the sea. x, y: left end of the water line; s: scale (1: 1500 wide). lit: windows; mine: his own window (the small house at the top right) shines more than the others."""
    c.save(); c.translate(x, y); c.scale(s, s); ink = inkk(); R = random.Random(4); hill = [(-200, 10), (-160, -250), (60, -430), (420, -520), (820, -505), (1150, -420), (1400, -260), (1560, -60), (1620, 10)]
    poly(c, hill); fsq(c, '4E7A5A', 8)
    for i in range(34): px = R.uniform(-120, 1480); top = 10 + -500 * math.sin(math.pi * clamp((px + 200) / 1800)) ** .8; h_ = R.uniform(46, 90); poly(c, [(px - h_ * .3, top + 60), (px, top + 60 - h_), (px + h_ * .3, top + 60)]); fsq(c, '2F5A4A', 5)
    for i, (hx, hy, w, col) in enumerate(sorted(HOUSES, key=lambda q: -q[1])):
        yy = -hy + 40; h_ = w * .62; c.rectangle(hx - w / 2, yy - h_, w, h_ + 10); fsq(c, col, 7); poly(c, [(hx - w * .60, yy - h_), (hx, yy - h_ - w * .42), (hx + w * .60, yy - h_)]); fsq(c, 'A8424A' if i % 3 else '5B4A6E', 7); own = (hx, hy) == (1230, 330)
        for q in (-.22, .22): on = lit * (1 if (i * 7 + int(q * 10)) % 4 else .15); on = mine if own and mine > .01 else on; c.rectangle(hx + w * q - 13, yy - h_ * .68, 26, 32); fill_stroke(c, mix(Q('2C3A62'), rgb('FFD27A'), on), 5, ink); (glow(c, hx + w * q, yy - h_ * .5, 60 + (90 if own else 0), rgb('FFD27A'), .55 * on) if on > .3 else None)
        if own and mine > .5: [puff(c, hx + 34 + 14 * math.sin(v * 5 + z), yy - h_ - w * .42 - 70 * v, 8 + 14 * v, (1, .97, .9), .55 * (1 - v)) for z in range(4) for v in (((t * .5 + z / 4) % 1),)]
    # quay
    c.rectangle(-220, -60, 1760, 76); fsq(c, '8A7A6E', 8); [c.rectangle(q, -60, 8, 76) or fillc(c, ink, .35) for q in range(-200, 1540, 90)]; [(line(c, [(q, -60), (q, 40)], 20, ink), line(c, [(q, -60), (q, 40)], 10, Q('6B4A3A'))) for q in range(-160, 1540, 170)]
    if office: officehouse7(c, 1390, -58, 250, t, lit)
    for i in range(boats): fish7(c, 120 + 130 * i, 26, 190, t, i, lamps=0, who=False, smoke_=0, name=False, win=.0, face=1 if i % 2 else -1)
    c.restore()
def officehouse7(c, x, y, s, t=0.0, lit=0.0, pearl=False):
    """Pearl's office at the end of the quay: a small tower with windows all around and a flag."""
    c.save(); c.translate(x, y); c.scale(s, s); ink = inkk(); f7 = lambda q, k=1.0: fsq(c, q, .028 * k); c.rectangle(-.26, -.62, .52, .64); f7('F2EADA'); [line(c, [(-.26, q), (.26, q)], .012, Q('D0C2A6')) for q in (-.12, -.25, -.38, -.50)]; rr(c, -.08, -.26, .16, .27, .03); f7('B4483C'); c.rectangle(-.34, -1.0, .68, .38); fill_stroke(c, mix(Q('4A6AA0'), rgb('FFD27A'), lit), .030, ink); [line(c, [(q, -1.0), (q, -.62)], .022, ink) for q in (-.12, .12)]
    c.new_path(); c.move_to(-.44, -1.0); c.line_to(0, -1.30); c.line_to(.44, -1.0); c.close_path(); f7('A8424A'); line(c, [(0, -1.28), (0, -1.70)], .030, ink); k = .03 * math.sin(t * 4); c.new_path(); c.move_to(0, -1.68); c.curve_to(.12, -1.72 + k, .20, -1.62 - k, .34, -1.66 + k); c.line_to(.34, -1.48 + k); c.curve_to(.20, -1.44 - k, .12, -1.54 + k, 0, -1.50); c.close_path(); f7(EMBER, .8)
    if lit > .05: glow(c, 0, -.8, .7, rgb('FFD27A'), .5 * lit)
    c.restore()
def tag7(c, x, y, s, word, col='FFF3DC', swing=0.0, lit=1.0, k=1.0):
    """A wooden tag on a string. x, y: the hook."""
    if k < .02: return
    c.save(); c.translate(x, y); c.rotate(swing); c.scale(s * k, s * k); line(c, [(0, 0), (-.06, .22)], .045, INK); line(c, [(0, 0), (.06, .22)], .045, INK); w = 1.0; c.new_path(); c.move_to(-w * .5, .36); c.line_to(-.18, .18); c.line_to(.18, .18); c.line_to(w * .5, .36); c.line_to(w * .5, .68); c.line_to(-w * .5, .68); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb(col) if isinstance(col, str) else col, .055); c.arc(0, .28, .045, 0, 2 * math.pi); fillc(c, INK); q = min(.24, 1.30 / max(4, len(word))); dark = sum(rgb(col) if isinstance(col, str) else col) < 1.7; text(c, word, 0, .52 + q * .36, q, PAPER if dark else INK); c.restore()
def hook7(c, x, y, s): c.arc(x, y - s * .30, s * .15, 0, 2 * math.pi); fill_stroke(c, rgb('C98A3A'), s * .07); c.new_path(); c.arc(x, y - s * .02, s * .13, -.3, math.pi * .95); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*INK); c.set_line_width(s * .17); c.stroke_preserve(); c.set_source_rgb(*rgb('E8B45C')); c.set_line_width(s * .08); c.stroke(); line(c, [(x, y - s * .24), (x + s * .125, y - s * .03)], s * .10, INK)
def board7(c, x, y, s, t=0.0, mine='in', move=0.0, all_out=0.0, third=0.0, swing=0.0, hand=None):
    """The board in Pearl's office. IN on the left with eleven tags, OUT on the right. mine: where his tag hangs ('in', 'out', 'put', None); move: 0..1 on its way from IN to OUT; all_out: the others hang under OUT, too; third: 0..1 the small new board with a third hook."""
    c.save(); c.translate(x, y); c.scale(s, s); rr(c, -620, -330, 1240, 690, 26); fill_stroke(c, rgb('B9784A'), 14); [line(c, [(-600, q), (600, q + 4)], 5, rgb('9A5E38'), .6) for q in (-190, -60, 70, 200, 320)]; rr(c, -590, -300, 1180, 630, 16); c.set_source_rgba(*rgb('8A5230'), .8); c.set_line_width(5); c.stroke(); line(c, [(120, -290), (120, 320)], 8, rgb('8A5230'))
    text(c, 'IN', -240, -205, 104, PAPER, stroke=12); text(c, 'OUT', 360, -205, 104, PAPER, stroke=12); names = [q['boat'] for q in CREW]; P = [(-500 + 172 * (i % 4), -130 + 158 * (i // 4)) for i in range(12)]; O = [(205 + 150 * (i % 3) + 0, -130 + 118 * (i // 3)) for i in range(12)]
    for i, p in enumerate(P): hook7(c, *p, 50)
    for i, p in enumerate(O): hook7(c, *p, 50)
    for i in range(11):
        nm = 'PEARL' if i == 10 else names[i]; col = 'FFC93A' if i == 10 else CREW[i]['hull']; a = ease(all_out * 1.6 - .06 * i) if all_out > 0 else 0; p, o = P[i], O[i + 1]; tag7(c, lerp(p[0], o[0], a), lerp(p[1], o[1], a) - 60 * math.sin(math.pi * a), lerp(134, 118, a), nm, col, .05 * math.sin(t * 1.7 + i))
    a = {'in': 0.0, 'out': 1.0}.get(mine, 0); a = max(a, ease(move)) if mine == 'in' else a
    if mine in ('in', 'out'): p, o = P[11], O[0]; q = (lerp(p[0], o[0], a), lerp(p[1], o[1], a) - 90 * math.sin(math.pi * a)); tag7(c, *q, 150, 'STAY PUT', RED, swing); (hand(c, *q) if hand else None)
    if third > .01:
        with Cam(c, max(.02, out_back(third, 1.4)), 790, 60, rot=.05): rr(c, 652, -210, 270, 420, 16); fill_stroke(c, rgb('E2B878'), 13); [(c.arc(q, w, 9, 0, 2 * math.pi), fill_stroke(c, rgb('8D99BE'), 5)) for q, w in ((676, -186), (898, -186), (676, 186), (898, 186))]; text(c, 'PUT', 787, -100, 104, RED, stroke=11); hook7(c, 787, -8, 62)
        if mine == 'put': tag7(c, 790, -2, 188, 'STAY PUT', RED, swing)
    c.restore()

# ---------------- Pearl's office from inside, the engine, small things ----------------
def office7(c, t, view, x=960, y=540, z=1.0, night_=0.0, lamp_=1.0, board=None, actors=None, front=None, desk=True, radio_on=1.0, talk=0.0, storm=0.0, map_=None):
    """Pearl's office at the end of the quay: a wide window (view), a desk with a radio and a green lamp, a wall for the board (board(c)) or a small map (map_(c))."""
    with Look(c, x, y, z, 0, box=(-60, -40, 2280, 1120)):
        def base(c):
            c.set_source_rgb(*rgb('7FA8A2')); c.paint(); [line(c, [(q, 0), (q, 1200)], 5, rgb('6A938E')) for q in range(30, 2360, 104)]; c.rectangle(0, 0, 2360, 60); fill_stroke(c, rgb('4A6E70'), 9); c.rectangle(0, 800, 2360, 400); fill_stroke(c, rgb('5B8078'), 9)
        c.set_source_surface(once('office7', 2360, 1180, base, False), -70, -50); c.paint(); a, b, y0, y1 = 110, 1130, 120, 640
        c.save(); rr(c, a, y0, b - a, y1 - y0, 14); c.clip(); view(c); c.restore()
        if storm > .01: c.save(); rr(c, a, y0, b - a, y1 - y0, 14); c.clip(); R = random.Random(3); [line(c, [(q, w), (q - 6, w + 40)], 6, (.85, .93, 1), .5 * storm) for _ in range(40) for q in (R.uniform(a, b),) for w in ((R.uniform(0, 700) + t * R.uniform(80, 300)) % 600 + 90,)]; c.restore()
        rr(c, a, y0, b - a, y1 - y0, 14); c.set_source_rgb(*INK); c.set_line_width(40); c.stroke_preserve(); c.set_source_rgb(*rgb('F2EADA')); c.set_line_width(24); c.stroke()
        for q in (a + (b - a) / 3, a + 2 * (b - a) / 3): line(c, [(q, y0), (q, y1)], 28, INK); line(c, [(q, y0), (q, y1)], 14, rgb('F2EADA'))
        c.rectangle(a - 40, y1 + 8, b - a + 80, 30); fill_stroke(c, rgb('F2EADA'), 9)
        for i, (q, col, h_) in enumerate(((190, 'E8743C', 60), (262, '4F8FD0', 46), (330, 'FFC93A', 54))): rr(c, q, y1 + 8 - h_, 44, h_, 8); fill_stroke(c, rgb(col), 7)
        if map_: map_(c)
        if board: board(c)
        if actors: actors(c)
        if desk:
            c.rectangle(-60, 850, 2400, 400); fill_stroke(c, rgb('9A5E38'), 12); c.rectangle(-60, 826, 2400, 44); fill_stroke(c, rgb('C98A54'), 11); [line(c, [(q, 890), (q, 1200)], 6, rgb('7A4628'), .7) for q in range(100, 2300, 330)]
            radio3(c, 330, 796, 150, t, on=radio_on, talk=talk, mic=False); c.save(); c.translate(1690, 826); line(c, [(0, 0), (0, -150)], 22, INK); line(c, [(0, 0), (0, -150)], 10, rgb('C98A3A')); rr(c, -60, -14, 120, 20, 8); fill_stroke(c, rgb('C98A3A'), 8); c.new_path(); c.move_to(-105, -140); c.curve_to(-90, -205, 90, -205, 105, -140); c.close_path(); fill_stroke(c, mix(rgb('2F6E54'), rgb('58C48C'), lamp_), 9); c.restore()
            c.save(); c.translate(1010, 838); c.rotate(-.04); rr(c, -130, -14, 260, 22, 4); fill_stroke(c, PAPER, 7); [line(c, [(-110 + 26 * j, -9), (-110 + 26 * j, 3)], 9 if j % 3 else 3, INK) for j in range(9)]; c.restore()
        if front: front(c)
        if night_ > .01: night(c, night_, ((1690, 700, 640, .9), (960, 520, 460, .95)) if lamp_ > .3 else (), (.03, .05, .14))
        if lamp_ > .1 and night_ > .05: glow(c, 1690, 710, 380, rgb('FFE9A0'), .38 * lamp_)
def engine7(c, x, y, s, t=0.0, shake_=0.0, on=1.0, smoke_=0.0, sweat=0.0, needle=.8):
    """The engine of Stay Put, older than its owner. on: 0 stands still; shake_: how much it jumps; needle: 0..1 on its gauge."""
    jx, jy = shake_ * 14 * math.sin(t * 61), shake_ * 11 * math.sin(t * 53 + 1); c.save(); c.translate(x + jx, y + jy); c.rotate(shake_ * .02 * math.sin(t * 47)); c.scale(s, s); f7 = lambda q, k=1.0: fsq(c, q, .022 * k); an = t * 14 * on
    rr(c, -.62, .20, 1.24, .13, .03); f7('4A5272'); rr(c, -.50, -.22, .92, .44, .06); f7('3E7A6A'); rr(c, -.44, -.42, .78, .22, .04); f7('4F9A86')
    for i in range(4): rr(c, -.40 + .19 * i, -.56 - (.03 * math.sin(an * 2 + i * 1.6) * on), .13, .17, .03); f7('E8743C' if i % 2 else 'C98A3A')
    [line(c, [(-.45 + .1 * i, .16), (-.45 + .1 * i, -.16)], .018, Q('2F5E52'), .8) for i in range(9)]
    c.new_path(); c.move_to(.34, -.34); c.curve_to(.62, -.36, .58, -.70, .60, -.86); c.set_source_rgb(*inkk()); c.set_line_width(.13); c.stroke_preserve(); c.set_source_rgb(*Q('8D99BE')); c.set_line_width(.085); c.stroke(); rr(c, .53, -.92, .14, .08, .02); f7('5B6688')
    c.save(); c.translate(-.60, -.02); c.rotate(an); c.arc(0, 0, .27, 0, 2 * math.pi); f7('5B6688', 1.2); c.arc(0, 0, .20, 0, 2 * math.pi); f7('3C4668', .7); [line(c, [(0, 0), (math.cos(q) * .19, math.sin(q) * .19)], .045, Q('8D99BE')) for q in (0, 2.09, 4.19)]; c.arc(0, 0, .06, 0, 2 * math.pi); f7('C98A3A', .7); c.restore()
    c.new_path(); c.save(); c.translate(.12, .0); c.arc(0, 0, .15, 0, 2 * math.pi); fill_stroke(c, PAPER, .025); [line(c, [(math.cos(q) * .115, math.sin(q) * .115), (math.cos(q) * .14, math.sin(q) * .14)], .014, EMBER if j < 2 else INK) for j, q in enumerate([math.pi * (.80 + .20 * z) for z in range(8)])]; q = math.pi * (.80 + 1.4 * clamp(needle + shake_ * .1 * math.sin(t * 39))); line(c, [(0, 0), (math.cos(q) * .11, math.sin(q) * .11)], .022, EMBER); c.arc(0, 0, .022, 0, 2 * math.pi); fillc(c, INK); c.restore()
    if smoke_ > .01: [puff(c, .60 + .10 * math.sin(i * 2 + t), -.95 - .55 * v, .05 + .16 * v, mix(rgb('3C4058'), rgb('9AA0B8'), v), .85 * smoke_ * (1 - v)) for i in range(8) for v in (((t * .8 + i / 8) % 1),)]
    c.restore()
def lawsign7(c, x, y, s, rot=0.0):
    """DO NOT TIE UP: a boat, a rope and a buoy in a red ring."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); rr(c, -.50, -.62, 1.0, 1.24, .06); fill_stroke(c, PAPER, .035); rr(c, -.455, -.575, .91, 1.15, .04); c.set_source_rgb(*RED); c.set_line_width(.018); c.stroke(); cy = -.13; c.save(); c.translate(-.10, cy + .06); c.scale(.42, .42)
    c.new_path(); c.move_to(-.50, -.10); c.line_to(.42, -.18); c.line_to(.30, .16); c.line_to(-.42, .16); c.close_path(); fillc(c, INK); c.rectangle(-.12, -.42, .28, .28); fillc(c, INK); c.restore(); c.save(); c.translate(.22, cy + .11); c.scale(.36, .36); c.rectangle(-.16, -.12, .32, .20); fillc(c, INK); line(c, [(-.13, -.1), (-.04, -.6)], .06, INK); line(c, [(.13, -.1), (.04, -.6)], .06, INK); c.arc(0, -.66, .08, 0, 2 * math.pi); fillc(c, INK); c.restore(); line(c, sagline((.05, cy - .02), (.17, cy + .06), .03), .014, INK)
    c.new_path(); c.arc(0, cy, .36, 0, 2 * math.pi); c.set_source_rgb(*RED); c.set_line_width(.065); c.stroke(); line(c, [(-.25, cy - .25), (.25, cy + .25)], .065, RED); text(c, 'DO NOT', 0, .37, .165, INK); text(c, 'TIE UP', 0, .525, .165, INK); [(c.arc(q, w, .018, 0, 2 * math.pi), fillc(c, '8D99BE')) for q in (-.42, .42) for w in (-.545, .545)]; c.restore()
def stamp7(c, s, x, y, size, u, col=RED, rot=-.10):
    """A rubber stamp that hits."""
    if u < 0: return
    k = 1 + 1.4 * (1 - out_cubic(u / .13)); a = clamp(u / .05); w = tw(s, size) + size * .9; c.push_group()
    with Cam(c, k, x, y, rot=rot): rr(c, x - w / 2, y - size * .78, w, size * 1.56, size * .18); c.set_source_rgba(*PAPER, .92); c.fill_preserve(); c.set_source_rgb(*col); c.set_line_width(size * .13); c.stroke(); text(c, s, x, y + size * .35, size, col, track=size * .03)
    g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
def label7(c, s, x, y, size=46, k=1.0, col=PAPER, bg=None, rot=0.0):
    """A word on a dark pill (or on bg)."""
    if k <= .02: return
    w = tw(s, size) + size * 1.1
    with Cam(c, k, x, y, rot=rot): rr(c, x - w / 2, y - size * .78, w, size * 1.56, size * .78); c.set_source_rgba(*(bg or INK), .88 if bg is None else 1.0); c.fill(); text(c, s, x, y + size * .355, size, col)
def back7(c, x, y, r, t=0.0, tilt=0.0, hands=None, lit=None, **k): backv(c, x, y, r, t, lit=max(.55, AMB[0]) if lit is None else lit, tilt=tilt)
