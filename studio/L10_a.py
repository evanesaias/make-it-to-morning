"""Long 10, part 1: the ticket, the empty boxes, and who is on the train. The answer is in the first picture: whoever wrote this ticket turns his S round."""
from L10_base import *
NOHUD = {'o_ticket', 'o_2027', 'o_march', 'o_boxes', 'o_light', 'o_title', 'a_every', 'a_wrong'}
def pagewall(c, col='D9C3A0'): c.rectangle(-900, -900, 4200, 3600); fl8(c, col); [line(c, [(x, -900), (x, 2700)], 5, Q('C4AC86'), .6) for x in range(-900, 3300, 150)]
def night28(c, w, h, t=0.0, lit=1.0):
    """The 28th as a small world in its box."""
    k = w / 700; g = cairo.LinearGradient(0, -h / 2, 0, h / 2); g.add_color_stop_rgb(0, *rgb('0A1038')); g.add_color_stop_rgb(1, *rgb('4A3E82')); c.set_source(g); c.paint(); R = random.Random(2); [(disc(c, R.uniform(-w / 2, w / 2), R.uniform(-h / 2, 0), 2.6 * k), fillc(c, (1, 1, 1), .8)) for _ in range(22)]; c.rectangle(-w, h * .28, 2 * w, h); fillc(c, '1A1F4C')
    for i, (x, q) in enumerate(((-.36, 80), (-.20, 58), (.02, 96), (.20, 66), (.38, 84))): c.rectangle(x * w - 34 * k, h * .28 - q * k, 68 * k, q * k); fillc(c, '232A62'); [(c.rectangle(x * w - 24 * k + 26 * k * a, h * .28 - q * k + 12 * k + 24 * k * b, 14 * k, 15 * k), fillc(c, 'FFD98A', .95 * lit if (a + b * 2 + i) % 3 else .2)) for a in (0, 1) for b in range(int(q / 26))]
def evtrain(t, x=2050, s=1.0, **k): return lambda c: train10(c, x, 838, s, t, **k)
# ---------------- the opening ----------------
def o_ticket(c, t, u, d):
    with light_('dep10', .92), Look(c, 960, 560, eas(u, d, 1.22, 1.34), box=(0, 0, W, H)): evening10(c, t, evtrain(t), front=True, sign=False)
    wash(c, (.03, .03, .12), .42); k = ease(u / .28); h1 = ramp(t, A('h1', 4) - .1, A('h1', 4) + .1) * (1 - ramp(t, S0('h1') + 2.6, S0('h1') + 2.8)); h2 = ramp(t, A('h1', 10) - .1, A('h1', 10) + .1); y = lerp(1500, 470, out_back(u / .42, 1.05)) if u < .42 else 470; z = eas(u, d, 1230, 1330)
    ticket10(c, 960, y + 6 * math.sin(t * 1.4), z, -.035 + .012 * math.sin(t * 1.1), h1=h1, h2=h2)
    for m in (-1, 1): mitt10(c, 960 + m * z * .47, y + z * .30, 150, m * -.62, thumb=-m)
    vignette(c, .35)
def o_2027(c, t, u, d):
    q = A('h2', 2) - .05; z = lerp(.86, 2.05, ease(ramp(t, q - .55, q + .25))) * (1 + .02 * u); bx, by = box10(29, 1, 1500); f = ease(ramp(t, q - .55, q + .25)); fx, fy = lerp(1060, 300 + bx - 170, f), lerp(560, 40 + by - 90, f)
    with light_('car10'), Look(c, fx, fy, z):
        pagewall(c); page10(c, 300, 40, 1500, t, xs=0)
        k = ramp(t, A('h2', 4), A('h2', 4) + .35)
        if k > 0: c.save(); c.translate(300 + bx, 40 + by); c.scale(1, .82); c.new_path(); c.arc(0, 0, 128, -1.9, -1.9 + 2 * math.pi * 1.06 * k); c.restore(); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*rgb('E8354A')); c.set_line_width(15); c.stroke()
        if t > A('h2', 5): text(c, '?', 300 + bx, 40 + by + 58 * popt(t, A('h2', 5)), 170 * popt(t, A('h2', 5)), rgb('E8354A'))
    with light_('car10'): x = 330; bust(c, x, 640, 170, t, hands=((-1.0, 3.2), (.95, 1.55)), look=(.8, -.2), mood='calm' if t < q else 'shock', blink=bl(t)); ticket10(c, x + 230, 890, 330, .10, small=False)
def o_march(c, t, u, d):
    """Everybody goes on to March, except this train."""
    M0 = A('h3', 3) - .10; tr = ease(ramp(t, A('h3', 8) - .25, S1('h3') + .2)); w = 1100; fx, fy, mx, my = 40, -85, 1215, 70; X0, Y0 = box10(28, 1, w); x1, y1 = box10(1, 1, w); q = w / 7
    with light_('car10'), Look(c, lerp(960, 420, tr), lerp(540, 600, tr), lerp(1.0, 1.72, tr)):
        pagewall(c, 'CBB892'); page10(c, mx, my, w, t, 'MARCH', first=1, n=31, fill={1: lambda c, a, b: (night28(c, a, b, t, ramp(t, M0 + .6, M0 + 1.6)), glow(c, 0, 0, a * .6, SUN, .35 * ramp(t, M0 + .6, M0 + 1.6)))})
        page10(c, fx, fy, w, t, fill={28: lambda c, a, b: night28(c, a, b, t, 1 - .85 * ramp(t, M0, M0 + 1.2)), 29: lambda c, a, b: (c.rectangle(-a, -b, 2 * a, 2 * b), fillc(c, '141A48', tr))}, xs=0)
        for i in range(9):
            v = clamp((t - M0 - .13 * i) / .95); a = (fx + X0 - 30 + 9 * i, fy + Y0 + 22); b = (mx + x1 - 34 + 9 * i, my + y1 + 24)
            if 0 < v < 1:
                x, y = lerp(a[0], b[0], v), lerp(a[1], b[1], v) - 4 * v * (1 - v) * 270
                with At(c, x, y, 2.1, .5 * math.sin(v * 9 + i)): [lambda: (rr(c, -24, -14, 48, 18, 6), fs(c, 'F2C14E', 4), rr(c, -13, -26, 28, 15, 5), fs(c, 'F2C14E', 4), disc(c, -13, 6, 7), fs(c, '3A3558', 3), disc(c, 13, 6, 7), fs(c, '3A3558', 3)), lambda: (rr(c, -34, -26, 68, 32, 6), fs(c, 'E8674F', 4), [(c.rectangle(-27 + 19 * q, -20, 13, 11), fl8(c, 'FFF3C4')) for q in range(3)], disc(c, -18, 8, 7), fs(c, '3A3558', 3), disc(c, 18, 8, 7), fs(c, '3A3558', 3)), lambda: folk9(c, 0, 16, 62, i * 5 + 2), lambda: (poly(c, [(-22, 14), (-22, -8), (0, -28), (22, -8), (22, 14)]), fs(c, '9AD0C0', 4), c.rectangle(-6, 0, 12, 14), fl8(c, 'FFD98A'))][i % 4]()
        mini10(c, fx + X0 + lerp(.42, 1.30, tr) * q, fy + Y0 + 46, 11, t)
def o_boxes(c, t, u, d):
    """The empty boxes at the end of the page; and then we are in one."""
    q = A('h4', 11) - .20
    if t < q:
        z = eas(u, q - (t - u), 1.0, 2.05); f = ease(u / (q - (t - u)))
        with light_('car10'), Look(c, lerp(980, 1010, f), lerp(560, 905, f), z):
            pagewall(c); w = 1300; page10(c, 330, 40, w, t, fill={28: lambda c, a, b: night28(c, a, b, t, .3), 29: lambda c, a, b: (c.rectangle(-a, -b, 2 * a, 2 * b), fillc(c, '141A48'))})
            for i in range(6):
                bx, by = box10(29 + i, 1, w); k = popt(t, A('h4', 3) + .10 * i, .2)
                if k > .02: rr(c, 330 + bx - 84 * k, 40 + by - 66 * k, 168 * k, 132 * k, 12); c.set_source_rgb(*rgb('E8354A')); c.set_line_width(9); c.stroke()
            bx, by = box10(29, 1, w); mini10(c, 330 + bx + lin(u, d, 6, 74), 40 + by + 34, 12, t)
    else:
        v = t - q
        with light_('lamp10', .98), Look(c, 960, 540, 1.0 + .03 * v):
            c.rectangle(-60, -60, W + 120, H + 120); fillc(c, 'F4EAD4'); [(line(c, [(x, -60), (x, H + 60)], 9, rgb('C9BBA6'))) for x in (90, 1830)]; line(c, [(-60, 96), (W + 60, 96)], 9, rgb('C9BBA6')); text(c, '?', 210, 300, 190, rgb('E8354A')); line(c, [(-60, 850), (W + 60, 850)], 11, rgb('9A8C78'))
            train10(c, 1250 + 190 * v, 846, 1.12, t, 6, who={'bag': {1: lambda c, x, y, h: head(c, x, y - h * .42, h * .44, mood='shock', look=(0, 0), halo=False)}, 'diner': {4: lambda c, x, y, h: head(c, x, y - h * .36, h * .42, mood='shock', halo=False)}}); glow(c, 1250 + 190 * v, 700, 420, rgb('FFE9A8'), .35)
        wash(c, (1, 1, .95), .8 * (1 - ease(v / .18)))
def farlamp(c, x, y, s, t, a=1.0): dx = swing10(t); X, Y = x + 1.5 * s * dx, y - .35 * s * dx * dx; glow(c, X, Y, s * 8, SUN, .45 * a); glow(c, X, Y, s * 3, SUN_L, .9 * a); disc(c, X, Y, s * .8); fillc(c, (1, .98, .86), a)
def o_light(c, t, u, d):
    s = 5 + 9 * (u / d) ** 1.7; cabrails10(c, t, t * 4.4, far=12.5); farlamp(c, 965 if False else 1060, 452, s, t, ramp(u, .7, 1.0)); cab10(c, t, .5); backs10(c, t, .72, 1010); fade_in(c, u, .22)
def o_title(c, t, u, d):
    c.set_source_rgb(*rgb('04050E')); c.paint(); z = eas(u, d, 1.0, 1.10)
    with light_('lamp10', .9), Look(c, 960, 760, z): cabrails10(c, t, -t * 2.2, 560, far=9, bright=.8); nose10(c, 960, 1130, 1.10, t, beam=.8)
    wash(c, (.02, .03, .08), .28); title10(c, u, 330)
# ---------------- why, and with whom ----------------
def a_town(c, t, u, d):
    k = popt(u, .05, .3, 1.2)
    with light_('dep10', .94), Look(c, eas(u, d, 940, 1010), 560, eas(u, d, 1.04, 1.12), box=(0, 0, W, H)):
        evening10(c, t, evtrain(t, 900), sign=False); [(line(c, [(x, 960), (x, 180)], 22, inkk()), line(c, [(x, 960), (x, 180)], 11, Q('5A6088'))) for x in (1010, 1470)]
        with light_('dep10', 1.0): poster10(c, 1240, 520, 520 * (.9 + .1 * k), t); screen(c, 1240, 420, 560, 'FFE0A0', .30)
        himlan10(c, 690, 1000, 460, t, look=(.9, -.5), mood='calm', blink=bl(t, 1))
def a_roll(c, t, u, d):
    with light_('dep10', .96):
        c.rectangle(0, 0, W, H); fl8(c, 'F2B26A'); [(poly(c, [(1220, 560), (1220 + 1900 * math.cos(a), 560 + 1900 * math.sin(a)), (1220 + 1900 * math.cos(a + .19), 560 + 1900 * math.sin(a + .19))]), fillc(c, Q('FFD98A'), .75)) for a in [i * math.pi / 8 + .12 * t for i in range(16)]]; roll10(c, 1220, 830, 820 * eas(u, d, .94, 1.04), t); bust(c, 370, 560, 190, t, hands=((-1.02, .50), (1.02, .50)), bends=(-1, 1), mood='happy', look=(.7, 0)); oval(c, 455, 672 + 26 * (u % 1.4), 9, 14 + 8 * (u % 1.4)); fillc(c, 'BFE4FF', .95)
YEARS = list(range(2012, 2030))
def yeartile(c, x, y, n, k=1.0, wrong=0.0, count=None):
    leap = n % 4 == 0
    with At(c, x, y, k):
        rr(c, -128, -330, 256, 330, 16); fs(c, 'FFF6E0' if leap else 'D9D3C8', 11); rr(c, -128, -330, 256, 92, 16); fs(c, 'E8503A' if leap else '9A94A8', 11); text(c, str(n), 0, -262, 74, Q('FFF6E9')); rr(c, -106, -206, 98, 104, 10); fs(c, 'FFFFFF', 7); text(c, '28', -57, -130, 64, Q(PNUM)); rr(c, 8, -206, 98, 104, 10)
        if leap: fs(c, 'FFC23D', 7); text(c, '29', 57, -130, 64, Q('B8344A'))
        else: c.set_source_rgb(*Q('8E88A0')); c.set_line_width(6); c.set_dash([13, 11]); c.stroke(); c.set_dash([])
        if wrong > .02: c.save(); c.translate(57, -154); c.scale(wrong, wrong); c.new_path(); c.arc(0, 0, 78, 0, 2 * math.pi); c.set_source_rgb(*rgb('E8354A')); c.set_line_width(14); c.stroke(); text(c, '?', 0, 38, 110, rgb('E8354A')); c.restore()
        if count: text(c, count, 0, -372, 120, SUN, stroke=12)
def yearland(c, t, cam, x, counts=(), wrong=0.0, y=0):
    vgrad(c, ((0, '141A48'), (1, '4A3E82'))); stars10(c, .7)
    with light_('dep10', .97), Look(c, cam, 560, 1.0):
        for i, n in enumerate(YEARS): X = 300 * i; (yeartile(c, X, 640, n, 1.0, wrong if n == 2027 else 0, counts[n - 2025] if 2025 <= n < 2025 + len(counts) else None) if abs(X - cam) < 1300 else None); (line(c, [(X, 640), (X, 838)], 20, inkk()), line(c, [(X, 640), (X, 838)], 9, Q('7A76A0')))
        c.rectangle(-900, 838, 8000, 500); fl8(c, '262C5C'); track10(c, 838, t, 0, '4A4470', '9A98C0', cam - 1200, cam + 1200); train10(c, x, 838, .52, t, 5)
def a_every(c, t, u, d):
    K = [(0, 300), (.9, 1200 + 130), (1.5, 1200 + 130), (2.5, 2400 + 130), (3.0, 2400 + 130), (4.0, 3600 + 130), (d, 3600 + 130)]
    x = next((lerp(a[1], b[1], ease(ramp(u, a[0], b[0]))) for a, b in zip(K, K[1:]) if u <= b[0]), K[-1][1]); yearland(c, t, x - 130, x); fade_in(c, u, .15)
def a_wrong(c, t, u, d):
    s = 3600 + 130; T = [A('a2', 23), A('a2', 24), A('a2', 25) + .1]; k = [ease(ramp(t, a - .22, a + .12)) for a in T]; x = s + 300 * sum(k); n = sum(q > .7 for q in k); yearland(c, t, x + 30, x, [str(i + 1) for i in range(n)], wrong=popt(t, A('a2', 27), .22, 2.2)); 
def a_same(c, t, u, d):
    q = A('a2b', 7)
    with light_('dep10', .96):
        nightsky10(c); c.rectangle(-60, 760, W + 120, 400); fl8(c, '262C5C')
        with Look(c, eas(u, d, 900, 960), 560, eas(u, d, 1.05, 1.0)):
            nose10(c, 760, 1010, 1.50, t, beam=.35, halo=.7); s = .10 * math.sin(t * 2.6)
            with At(c, 1150, 330, 1, s): line(c, [(0, -60), (0, 60)], 9, inkk()); sv(c, 'M-150 60 L-40 0 L40 0 L150 60 L150 330 L-150 330 Z'); fs(c, 'FFF3D2', 12); disc(c, 0, 40, 16); fs(c, '9A98B8', 6); text(c, '1948', 0, 176, 118, Q('B8344A')); (text(c, 'LIKE NEW', 0, 266, 60, Q('2E8C6A')) if t > q else None)
            w = p10(c, 'cond', 1530, 1060, 560, t, hands=((-.34, -.02 + .05 * math.sin(t * 9)), (.15, .19)), facing=-1, mood='happy' if t > q else 'calm', look=(-.8, 0), blink=bl(t)); rr(c, 1318, 640 + 28 * math.sin(t * 9), 70, 50, 14); fs(c, 'FFFAF0', 8)
            for i, (x, y, p) in enumerate(((520, 330, 0), (980, 560, .5), (640, 760, .8))): starflash10(c, x, y, 60 * max(0, math.sin((t * 1.3 + p) * math.pi)) ** 3)
def starflash10(c, x, y, s): 
    if s > 1: poly(c, [(x, y - s), (x + s * .16, y - s * .16), (x + s, y), (x + s * .16, y + s * .16), (x, y + s), (x - s * .16, y + s * .16), (x - s, y), (x - s * .16, y - s * .16)]); fillc(c, (1, 1, .92))
def board10(c, x, y, s, t=0.0):
    """The note he found: whoever wrote it wanted somebody with a light."""
    with At(c, x, y, s): rr(c, -330, -260, 660, 520, 14); fs(c, 'A8744C', 16); rr(c, -300, -230, 600, 460, 8); fl8(c, 'D9B98A'); [(c.save(), c.translate(a, b), c.rotate(r), c.rectangle(-w / 2, -h / 2, w, h), fs(c, col, 6), c.restore()) for a, b, r, w, h, col in ((-216, -130, -.08, 130, 150, 'BFE0EA'), (222, 120, .1, 130, 160, 'F7C8D4'), (214, -150, -.05, 140, 110, 'FFF3A8'), (-220, 130, .06, 130, 120, 'C8E6C0'))]; c.save(); c.rotate(-.03); rr(c, -160, -196, 320, 392, 6); fs(c, 'FFFAF0', 10); gustext10(c, 'NIGHT TRAIN', 0, -120, 56, Q('3A3F6A'), 'c', 4, .75); gustext10(c, '$4', 0, 0, 120, Q('D9333F'), 'c', 6, .75); gustext10(c, 'PLEASE BRING', 0, 78, 46, Q('3A3F6A'), 'c', 9, .75); gustext10(c, 'A LIGHT', 0, 140, 60, Q('3A3F6A'), 'c', 12, .75); disc(c, 0, -178, 12); fs(c, 'E8354A', 5); c.restore()
def a_four(c, t, u, d):
    q = A('a3', 5)
    with light_('dep10', .95), Look(c, 960, 560, eas(u, d, 1.02, 1.10), box=(0, 0, W, H)):
        evening10(c, t, evtrain(t, 760), sign=False); [(line(c, [(x, 1000), (x, 330)], 24, inkk()), line(c, [(x, 1000), (x, 330)], 12, Q('8A5E40'))) for x in (1050, 1490)]; board10(c, 1270, 440, 1.05, t); screen(c, 1270, 380, 480, 'FFE0A0', .30)
        himlan10(c, 640, 1010, 540, t, hand=(.24, -.10 if t < q else .12), look=(.9, -.3) if t < q else (.2, .1), mood='calm' if t < q else 'happy', blink=bl(t), tilt=0 if t < q else .06)
def doorway(c, t, x=1010, s=2.7, y=1190, warm=1.0, kind='coach'):
    """The door of a car from near, open, with warm light inside. Its middle is at x + 816 s."""
    car10(c, kind, x, y, s, t, open_=1.0)
def a_in(c, t, u, d):
    with light_('dep10', .95):
        nightsky10(c); [hills10(c, 'dep10', 640, 50, 3, '1E2458')]; car10(c, 'coach', -1330, 1130, 2.9, t, open_=1.0); X = -1330 + 816 * 2.9; glow(c, X, 640, 420, rgb('FFE0A0'), .55); c.rectangle(-60, 1000, W + 120, 200); fl8(c, '7A749A'); k = ease(u / .3)
        b10(c, 'cond', X + 10, 560, 120, t, hands=((-1.0, .62), (1.38, 1.25)), bends=(-1, 1), mood='calm', talk=talk('c1', t), look=(.6, 0), blink=bl(t)); line(c, [(X + 176, 400), (X + 176, 760)], 26, inkk()); line(c, [(X + 176, 400), (X + 176, 760)], 14, Q('D9A441'))
        v = clamp((t - S1('c1') + .1) / .55); hx, hy = lerp(1620, X + 190, v), lerp(1050, 1010, v) - 190 * 4 * v * (1 - v) * .5; himlan10(c, hx, hy, 470, t, face=-1, hand=(.20, -.08), mood='happy', look=(-.8, -.3))
        clockface10(c, 1700, 250, 110, 21 * 60 + 40)
OUT = lambda t, k='night': viewland10(t=t, kind=k)
def a_man(c, t, u, d):
    with light_('car10'), Look(c, eas(u, d, 900, 960), 560, eas(u, d, 1.0, 1.06)): lounge10(c, t, OUT(0), n=4, x0=-320); b10(c, 'man', 960, 440, 165, t, hands=((-.7, 1.55), (1.25, 2.9)), look=(-.7, .6), mood='flat', blink=bl(t)); k = At(c, 822, 670, 1, -.25); k.__enter__(); rr(c, -58, -16, 116, 32, 8); fs(c, '6B4A3A', 7); clockface10(c, 0, -2, 46, 21 * 60 + 41); k.__exit__(); rr(c, 1040, 850, 300, 220, 20); fs(c, '8A5A3C', 13); rr(c, 1130, 818, 120, 44, 14); c.set_source_rgb(*inkk()); c.set_line_width(15); c.stroke(); rr(c, 1160, 900, 60, 40, 8); fs(c, 'FFC23D', 8); label10(c, 'MEETING, 9:00 AM', 960, 178, 54, popt(t, A('a4', 6)))
def zzz(c, x, y, t, k=1.0): [text(c, 'Z', x + 40 * i + 12 * math.sin(t * 2 + i), y - 56 * i - (t * 30) % 20, 54 + 16 * i, rgb('9FD0FF'), stroke=7) for i in range(int(3 * k) if k < 1 else 3)]
def a_dad(c, t, u, d):
    q = A('a4', 13)
    with light_('car10'), Look(c, 960, 560, eas(u, d, 1.0, 1.05)): lounge10(c, t, OUT(0), n=4, x0=-320); s = ease(ramp(t, q - .15, q + .15)); b10(c, 'dad', 960, 460 + 34 * s, 175, t, mood='calm' if s < .5 else 'sleep', tilt=.16 * s, talk=.5 + .5 * math.sin(t * 3) if s > .5 else 0, look=(0, 0)); (zzz(c, 1180, 330, t, clamp((t - q) / .8)) if s > .5 else None)
def a_wren(c, t, u, d):
    with light_('car10'), Look(c, eas(u, d, 900, 850), 560, eas(u, d, 1.0, 1.06)): lounge10(c, t, OUT(t), n=4, x0=-320); b10(c, 'dad', 1230, 470, 170, t, tilt=.20, talk=.5 + .5 * math.sin(t * 3)); b10(c, 'wren', 700, 540, 170, t, pencil=0, hands=((-1.2, 2.6), (1.42, .62)), bends=(1, 1), mood='calm' if u < 1.2 else 'happy', blink=bl(t), look=(.3, 0)); pencil10(c, 958, 380, 330, math.pi - .10); label10(c, 'WREN', 700, 200, 74, popt(t, A('a4', 23)), SUN)
def a_bday(c, t, u, d):
    """Six years, one birthday."""
    vgrad(c, ((0, '3A2A6A'), (1, '6A4A9A')))
    with light_('car10'):
        q = A('a4', 30)
        for i in range(7):
            x, n = 330 + 210 * i, 2020 + i; k = popt(t, t - u + .05 + .10 * i, .22)
            if k < .02: continue
            with At(c, x, 520, k):
                rr(c, -92, -170, 184, 300, 16); fs(c, 'FFF6E0' if n % 4 == 0 else 'C9C2D4', 10); text(c, str(n), 0, -104, 62, Q('E8503A' if n % 4 == 0 else '8E88A0'))
                if n == 2020: star(c, 0, 34, 62)
                elif n == 2024: cake10(c, 0, 110, 150, t, candles=1)
                else: line(c, [(-34, 30), (34, 30)], 11, Q('A8A0B4'))
        b10(c, 'wren', 960, 830, 120, t, mood='calm', look=(0, -.8), hands=((-1.7, .3), (1.7, .3)), bends=(-1, 1))
        if t > A('a4', 35): label10(c, '6 YEARS', 400, 900, 60, popt(t, A('a4', 32))); label10(c, '1 BIRTHDAY', 1510, 900, 60, popt(t, A('a4', 36)), SUN)
def star(c, x, y, r): poly(c, [(x + r * (1 if i % 2 == 0 else .45) * math.sin(i * math.pi / 5), y - r * (1 if i % 2 == 0 else .45) * math.cos(i * math.pi / 5)) for i in range(10)]); fs(c, 'FFC23D', 9)
def a_read(c, t, u, d):
    with light_('car10'), Look(c, 960, 560, eas(u, d, 1.0, 1.08)): lounge10(c, t, OUT(t), n=4, x0=-320); b10(c, 'wren', 620, 520, 185, t, hands=((-1.1, 3.0), (1.75, 1.35)), bends=(1, 1), mood='smug' if t < A('a5', 7) else 'laugh', look=(.5, .1), blink=bl(t)); ticket10(c, 1300, 520, 860, .05 + .015 * math.sin(t * 2), h2=ramp(t, A('a5', 7) - .2, A('a5', 7) + .1)); 
def a_leave(c, t, u, d):
    with light_('dep10', .94), Look(c, 960, 540, eas(u, d, 1.06, 1.0), box=(0, 0, W, H)): evening10(c, t, lambda c: train10(c, 1500 + 420 * u + 340 * u * u, 838, .84, t, 9), minute=21 * 60 + 41); [(disc(c, 1150 + 420 * u + 340 * u * u - i * 90, 540 - i * 26, 24 + 12 * i), fillc(c, (1, 1, 1), .34 * (1 - i / 6))) for i in range(6)]
    fade_out(c, u, d, .25)
SHOTS_A = [(0, o_ticket), (S0('h2') - .16, o_2027), (S0('h3') - .16, o_march), (S0('h4') - .16, o_boxes), (S0('h5') - .20, o_light), (S0('title') - .12, o_title),
           (S0('a1') - .12, a_town), (A('a1', 10) - .12, a_roll), (S0('a2') - .14, a_every), (A('a2', 22) - .14, a_wrong), (S0('a2b') - .14, a_same), (S0('a3') - .14, a_four), (S0('c1') - .14, a_in), (S0('a4') - .14, a_man), (A('a4', 9) - .14, a_dad), (A('a4', 18) - .14, a_wren), (A('a4', 24) - .14, a_bday), (S0('a5') - .12, a_read), (S1('a5') + .10, a_leave)]
