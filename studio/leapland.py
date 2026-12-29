"""Set pieces for Long 10, part 2: the places. The station EVENING at night, a poster of MORNING, a cinnamon roll; February 29 under dust sheets (`shut10`); February 30 as an old engraving (`engrave10` turns any drawing into one, `sverige10`);
February 31 and what comes after, where there is nothing: `void10`, `rails10` from the cab, `track10` from the side, `edge10` where the page ends, `hole10` for the nail, writing in the sky, one drop; `lounge10` and `diner10`: two cars from the inside;
`peel10`: a whole picture that is turned like a page; `morning10`: the station at the other end, with the big page the trains come through."""
from leaptrain import *

# ---------------- the station EVENING, February 28 ----------------
def hills10(c, tod, y0, amp, seed, col, x0=-60, x1=1980, a=1.0):
    R = random.Random(seed); f = [(R.uniform(.0016, .0052), R.uniform(0, 6.3), R.uniform(.4, 1)) for _ in range(3)]; c.new_path(); c.move_to(x0, H + 60); [c.line_to(x, y0 - amp * sum(m * math.sin(x * w + p) for w, p, m in f) / 2) for x in range(int(x0), int(x1) + 20, 20)]; c.line_to(x1, H + 60); c.close_path(); fillc(c, col, a)
def bare10(c, x, y, s, seed=1, col='2A2450', w=.05):
    """A tree in February."""
    R = random.Random(seed)
    def br(x, y, a, L_, w_, n):
        x1, y1 = x + math.cos(a) * L_, y + math.sin(a) * L_; line(c, [(x, y), (x1, y1)], w_, Q(col))
        if n: [br(lerp(x, x1, q), lerp(y, y1, q), a + R.uniform(.35, .75) * k, L_ * R.uniform(.55, .74), w_ * .62, n - 1) for k, q in ((-1, 1.0), (1, 1.0), (R.choice((-1, 1)), .62))]
    br(x, y, -math.pi / 2, s * .34, s * w, 3)
def nightsky10(c, tod='dep10', st=True, hz=700):
    P = OC[tod]['sky']; vgrad(c, tuple(zip((0, .35, .7, 1), P)), 0, hz)
    if st and OC[tod]['st'] > .05: stars10(c, OC[tod]['st'])
def stars10(c, a, n=110, seed=5, h=560):
    R = random.Random(seed)
    for _ in range(n): x, y, r = R.uniform(0, W), R.uniform(16, h), R.choice((1.3, 1.6, 2.2, 3.0)); disc(c, x, y, r); fillc(c, (1, 1, 1), a * R.uniform(.35, 1) * (1 - y / h * .6))
def clockface10(c, x, y, r, minute, lit=1.0, lw=.10):
    disc(c, x, y, r); fs(c, '3A3558', r * lw); disc(c, x, y, r * .86); fs(c, 'FFF6DC' if lit > .5 else 'B8B4C8', r * lw * .5); [line(c, [(x + math.sin(q) * r * .68, y - math.cos(q) * r * .68), (x + math.sin(q) * r * .78, y - math.cos(q) * r * .78)], r * .06, inkk()) for q in [i * math.pi / 6 for i in range(12)]]
    h = (minute / 60) % 12 * math.pi / 6; m = (minute % 60) * math.pi / 30; line(c, [(x, y), (x + math.sin(h) * r * .42, y - math.cos(h) * r * .42)], r * .11, inkk()); line(c, [(x, y), (x + math.sin(m) * r * .66, y - math.cos(m) * r * .66)], r * .075, inkk()); disc(c, x, y, r * .08); fl8(c, 'E8503A')
def sign10(c, s, x, y, size=70, bg='2F3F86', col='FFF6E9', w=None, lw=9):
    w = w or tw(s, size) + size * 1.0; rr(c, x - w / 2, y - size * .80, w, size * 1.36, size * .22); fs(c, bg, lw); text(c, s, x, y + size * .22, size, Q(col))
def lamp10(c, x, y, h=330, t=0.0, on=1.0):
    line(c, [(x, y), (x, y - h)], 17, inkk()); line(c, [(x, y), (x, y - h)], 8, Q('5A6088')); rr(c, x - 22, y - 16, 44, 18, 5); fs(c, '5A6088', 7); sv(c, f'M{x - 34} {y - h + 6} L{x + 34} {y - h + 6} L{x + 22} {y - h - 46} L{x - 22} {y - h - 46} Z'); fs(c, 'FFE9A8' if on > .4 else '6A6E90', 8); rr(c, x - 28, y - h - 60, 56, 18, 6); fs(c, '3A3F66', 7)
    if on > .02: screen(c, x, y - h - 18, 330, 'FFD890', .62 * on); glow(c, x, y - h - 18, 120, rgb('FFF0C0'), .8 * on)
def evening10(c, t, train=None, minute=21 * 60 + 40, dx=0.0, sign=True, front=True, tod='dep10'):
    """The station it leaves from. train: function(c) that draws it (rail at y 838)."""
    nightsky10(c, tod); hills10(c, tod, 610, 60, 3, mix(rgb('3E3A7E'), rgb('1B2458'), .35)); [(rr(c, x, 640 - h, w, h + 60, 4), fillc(c, '161C46'), [(c.rectangle(x + 14 + 26 * i, 654 - h + 30 * j, 12, 15), fillc(c, 'FFD98A', .8 if (i * 7 + j * 3 + x) % 3 else .12)) for i in range(int((w - 16) / 26)) for j in range(int(h / 34))]) for x, w, h in ((60, 150, 96), (230, 96, 60), (1420, 130, 74), (1570, 190, 120), (1780, 110, 60))]; hills10(c, tod, 706, 26, 8, '141A44'); c.rectangle(-60, 740, W + 120, 400); fillc(c, '1A1F4C'); [bare10(c, x, 760, s, i) for i, (x, s) in enumerate(((330, 260), (1360, 230), (1700, 300)))]
    track10(c, 838, t, 0, '4A4470', '7A78A0'); (train(c) if train else None)
    if front:
        c.rectangle(-60, 878, W + 120, 300); g = cairo.LinearGradient(0, 878, 0, H); g.add_color_stop_rgb(0, *Q('8C84A8')); g.add_color_stop_rgb(1, *Q('5A547C')); c.set_source(g); c.fill(); c.rectangle(-60, 878, W + 120, 14); fl8(c, 'FFD35A'); line(c, [(-60, 878), (W + 60, 878)], 8, inkk()); [line(c, [(x + 90, 900), (x, 1090)], 4, inkk(), .25) for x in range(-100, 2050, 170)]
        lamp10(c, 250, 960, 560, t); lamp10(c, 1690, 960, 560, t); [(line(c, [(960 + k * 150, 300), (960 + k * 150, 200)], 9, inkk())) for k in (-1, 1)] if sign else None
        if sign: line(c, [(780, 196), (1140, 196)], 16, inkk()); line(c, [(560, 196), (1360, 196)], 16, inkk()); [line(c, [(x, 196), (x, 960)], 22, inkk()) or line(c, [(x, 196), (x, 960)], 11, Q('5A6088')) for x in (560, 1360)]; sign10(c, 'EVENING', 960, 300, 92); clockface10(c, 1246, 300, 62, minute)
def track10(c, y, t=0.0, off=0.0, tie='5A4A5A', rail='9A98B8', x0=-40, x1=1960, step=58, w=9, ballast=None):
    """A track from the side. y: the top of the rail."""
    if ballast: c.rectangle(x0, y + 8, x1 - x0, 46); fl8(c, ballast)
    x = x0 - (off % step)
    while x < x1: rr(c, x, y + 10, 34, 18, 4); fs(c, tie, 4); x += step
    line(c, [(x0, y + 5), (x1, y + 5)], w + 6, inkk()); line(c, [(x0, y + 4), (x1, y + 4)], w, Q(rail))

# ---------------- what he is going for ----------------
def roll10(c, x, y, s, t=0.0, candle=0.0, steam=1.0, bite=0, ice=1.0, flamek=1.0):
    """A cinnamon roll. (x, y): its foot; s: its width. candle: 0..1."""
    with At(c, x, y, s):
        if candle > .02: rr(c, -.030, -.80, .06, .34, .014); fs(c, 'F29AB4', .022); [line(c, [(-.028, -.74 + .09 * i), (.028, -.77 + .09 * i)], .018, Q('FFF6E9')) for i in range(4)]
        sv(c, 'M-.50 -.20 C-.52 -.02 -.36 0 0 0 C.36 0 .52 -.02 .50 -.20 C.50 -.40 .30 -.50 0 -.50 C-.30 -.50 -.50 -.40 -.50 -.20 Z'); fs(c, 'D9914A', .034); oval(c, 0, -.33, .44, .17); fl8(c, 'EDB468'); P = [((.42 - .40 * i / 60) * math.cos(i * .33) , -.33 + (.155 - .145 * i / 60) * math.sin(i * .33)) for i in range(61)]; line(c, P, .040, Q('8E4A26')); 
        if ice > .02: sv(c, 'M-.40 -.36 C-.30 -.52 -.06 -.54 .10 -.50 C.30 -.50 .44 -.38 .38 -.28 C.36 -.14 .30 -.12 .28 -.24 C.20 -.20 .16 -.06 .10 -.18 C.02 -.22 -.04 -.12 -.10 -.20 C-.20 -.24 -.22 -.10 -.28 -.18 C-.36 -.20 -.44 -.26 -.40 -.36 Z'); fillc(c, Q('FFFAEE'), .90 * ice); c.set_source_rgba(*inkk(), .35); c.set_line_width(.012); c.stroke(); P = [((.30 - .28 * i / 40) * math.cos(i * .42 + 1), -.355 + (.105 - .10 * i / 40) * math.sin(i * .42 + 1)) for i in range(41)]; line(c, P, .016, Q('C98A4E'), .75)
        if candle > .02 and flamek > .02: glow(c, 0, -.88, .55, SUN, .55 * candle * flamek * flick(t)); flame(c, 0, -.79, .20 * candle * (.9 + .1 * math.sin(t * 13)), t)
        if steam > .02:
            for i in range(3): P = [(-.22 + .22 * i + .05 * math.sin(q * 5 + t * 2.4 + i), -.58 - q * .42) for q in [j / 9 for j in range(10)]]; line(c, P, .030, (1, 1, 1), .42 * steam * (1 if candle < .02 else .4))
def poster10(c, x, y, w, t=0.0, rot=0.0, night_=True):
    """COME TO MORNING. As an old travel poster."""
    h = w * 1.34
    with At(c, x, y, w / 600, rot):
        rr(c, -300, -402, 600, 804, 10); fs(c, 'FFF3D2', 14); c.save(); c.rectangle(-272, -374, 544, 610); c.clip(); vgrad(c, ((0, '4FA8D8'), (.45, 'FFD98A'), (.7, 'FF9A5E'), (1, 'FF9A5E')), -374, 60, 700, 1400) if False else None; g = cairo.LinearGradient(0, -374, 0, 120); [g.add_color_stop_rgb(a, *Q(b)) for a, b in ((0, '3E8FC4'), (.5, 'FFD98A'), (1, 'FF9A5E'))]; c.set_source(g); c.paint()
        for i in range(18):
            a = i * math.pi / 9 + .05 * t; poly(c, [(0, 20), (900 * math.cos(a), 20 + 900 * math.sin(a)), (900 * math.cos(a + .17), 20 + 900 * math.sin(a + .17))]); fillc(c, Q('FFF3C4'), .30)
        disc(c, 0, 20, 118); fl8(c, 'FFF0B0'); sv(c, 'M-280 110 C-160 40 -60 60 40 100 C140 50 220 60 280 90 L280 260 L-280 260 Z'); fl8(c, '6AA86A'); rr(c, -250, 40, 210, 150, 6); fs(c, 'E8DCC4', 9); poly(c, [(-276, 48), (-145, -40), (-14, 48)]); fs(c, 'B8344A', 9); clockface10(c, -145, 14, 24, 372); rr(c, -180, 110, 66, 80, 6); fs(c, '3E5A86', 7); rr(c, 40, 60, 200, 130, 6); fs(c, 'F2C9B0', 9); [sv(c, f'M{30 + 44 * i} 60 L{74 + 44 * i} 60 L{74 + 44 * i} 96 C{66 + 44 * i} 112 {38 + 44 * i} 112 {30 + 44 * i} 96 Z') or fs(c, ('E8503A', 'FFF6E9')[i % 2], 6) for i in range(5)]
        c.rectangle(-280, 190, 560, 60); fl8(c, '8A6A5A'); roll10(c, 120, 58, 150, t, steam=1); c.restore(); c.rectangle(-272, -374, 544, 610); c.set_source_rgb(*inkk()); c.set_line_width(9); c.stroke(); text(c, 'MORNING', 0, 330, 122, Q('E8503A')); text(c, 'COME HUNGRY', 0, 376, 38, Q('3A3558'))

# ---------------- February 29: closed ----------------
def sheet10(c, x, y, w, h, kind='tree', seed=0, t=0.0, col='EDEFF6', lw=9):
    """Something under a dust sheet. (x, y): the middle of its foot."""
    R = random.Random(seed + 11); shade = 'BCC2D6'; hw = w / 2; sway = 3 * math.sin(t * .9 + seed)
    T = {'tree': f'C{x - hw * .98} {y - h * .55} {x - hw * .96} {y - h} {x} {y - h} C{x + hw * .96} {y - h} {x + hw * .98} {y - h * .55} ', 'house': f'L{x - hw * .92} {y - h * .58} C{x - hw * .5} {y - h * .74} {x - hw * .1} {y - h * .98} {x} {y - h} C{x + hw * .1} {y - h * .98} {x + hw * .5} {y - h * .74} {x + hw * .92} {y - h * .58} L', 'tower': f'C{x - hw * .7} {y - h * .5} {x - hw * .8} {y - h * .7} {x - hw * .84} {y - h * .92} C{x - hw * .5} {y - h * 1.02} {x + hw * .5} {y - h * 1.02} {x + hw * .84} {y - h * .92} C{x + hw * .8} {y - h * .7} {x + hw * .7} {y - h * .5} ', 'post': f'C{x - hw * .5} {y - h * .3} {x - hw * .4} {y - h * .8} {x - hw * .34} {y - h * .94} C{x - hw * .2} {y - h * 1.01} {x + hw * .2} {y - h * 1.01} {x + hw * .34} {y - h * .94} C{x + hw * .4} {y - h * .8} {x + hw * .5} {y - h * .3} ', 'cow': f'C{x - hw * 1.0} {y - h * .4} {x - hw * .98} {y - h * .80} {x - hw * .70} {y - h * .82} C{x - hw * .2} {y - h * .86} {x + hw * .1} {y - h * .84} {x + hw * .42} {y - h * .86} C{x + hw * .52} {y - h * 1.04} {x + hw * .80} {y - h * 1.04} {x + hw * .90} {y - h * .86} C{x + hw * 1.0} {y - h * .6} {x + hw * 1.0} {y - h * .4} '}[kind]
    if kind == 'cow': [(line(c, [(x + q * w, y - h * .26), (x + q * w, y)], w * .075 + 10, inkk()), line(c, [(x + q * w, y - h * .26), (x + q * w, y)], w * .075, Q('FBF7EF')), rr(c, x + q * w - w * .045, y - h * .05, w * .09, h * .06, 3), fs(c, '4A3A44', 6)) for q in (-.34, -.22, .20, .32)]
    if kind == 'tree': line(c, [(x, y - h * .2), (x, y + 2)], w * .10 + 9, inkk()); line(c, [(x, y - h * .2), (x, y + 2)], w * .10, Q('7A5A48'))
    foot = y - (h * .22 if kind in ('cow', 'tree') else 0); d = f'M{x - hw} {foot} ' + T + (f'{x + hw} {foot} ' if kind != 'house' else f'{x + hw} {foot} '); n = max(4, int(w / 60)); xs = [x + hw - 2 * hw * i / n for i in range(n + 1)]; d += ''.join(f'C{(xs[i] * .7 + xs[i + 1] * .3):.1f} {foot + 15 + R.uniform(-4, 6) + sway * .5:.1f} {(xs[i] * .3 + xs[i + 1] * .7):.1f} {foot + 15 + sway * .5:.1f} {xs[i + 1]:.1f} {foot - 3:.1f} ' for i in range(n)) + 'Z'
    sv(c, d); fs(c, col, lw); c.save(); sv(c, d); c.clip(); sv(c, f'M{x + hw * .30} {y - h * 1.1} C{x + hw * .20} {y - h * .5} {x + hw * .42} {y - h * .2} {x + hw * .30} {y + 30} L{x + hw * 1.3} {y + 30} L{x + hw * 1.3} {y - h * 1.1} Z'); fl8(c, shade, .55)
    for i in range(1, n): q = -hw + 2 * hw * i / n; line(c, [(x + q * .50, y - h * R.uniform(.60, .76)), (x + q * .86, y - h * .34), (x + q, foot)], 5, Q('8E96B4'), .75)
    c.restore(); sv(c, d); c.set_source_rgb(*inkk()); c.set_line_width(lw); c.stroke()
def shutsky10(c, t, sun=(1330, 250), sr=110, paper=0.0): P = OC['shut10']['sky']; vgrad(c, tuple(zip((0, .35, .7, 1), P)), 0, 760); sunsheet10(c, sun[0], sun[1], sr, t) if sun else None
def sunsheet10(c, x, y, r, t=0.0):
    """The sun is not needed before 2028."""
    glow(c, x, y, r * 2.6, rgb('FFE7A0'), .55); line(c, [(x, y), (x, y + r * 5.4)], r * .15 + 10, inkk()); line(c, [(x, y), (x, y + r * 5.4)], r * .15, Q('6A6E8C')); [(c.save(), c.translate(x, y), c.rotate(i * math.pi / 5 + math.pi), rr(c, -r * .09, -r * 1.42, r * .18, r * .34, r * .08), fs(c, 'F2C14E', 6), c.restore()) for i in range(3, 8)]
    d = f'M{x - r * 1.22} {y + r * 1.02} C{x - r * 1.16} {y - r * .2} {x - r * 1.05} {y - r * 1.12} {x} {y - r * 1.14} C{x + r * 1.05} {y - r * 1.12} {x + r * 1.16} {y - r * .2} {x + r * 1.22} {y + r * 1.02} C{x + r * .9} {y + r * 1.22 + 4 * math.sin(t)} {x + r * .6} {y + r * 1.0} {x + r * .3} {y + r * 1.20} C{x} {y + r * 1.32 + 4 * math.sin(t + 1)} {x - r * .3} {y + r * 1.02} {x - r * .6} {y + r * 1.20} C{x - r * .8} {y + r * 1.28} {x - r * 1.0} {y + r * 1.1} {x - r * 1.22} {y + r * 1.02} Z'; sv(c, d); fs(c, 'FFF6D0', 10); c.save(); sv(c, d); c.clip(); glow(c, x, y, r * 1.15, rgb('FFD35A'), .85); [line(c, [(x + k * r * .3, y - r * .5), (x + k * r * .62, y + r * .3), (x + k * r * .74, y + r * 1.3)], 6, Q('C9A860'), .8) for k in (-1, -.35, .35, 1)]; c.restore(); sv(c, d); c.set_source_rgb(*inkk()); c.set_line_width(10); c.stroke()
def scaffold10(c, x, y, w, h, t=0.0):
    """The last quarter is not there yet: pencil lines on paper, and a scaffold."""
    c.rectangle(x, 0, W * 2, H + 60); fillc(c, 'F4EBD6'); [line(c, [(x + 70 * i, 0), (x + 70 * i, H)], 2, rgb('B9C4DA'), .6) for i in range(int(w / 70) + 1)]; [line(c, [(x, 70 * i), (x + w, 70 * i)], 2, rgb('B9C4DA'), .6) for i in range(16)]; g = rgb('8A93B4')
    [line(c, P, 5, g, .9) for P in ([(x, 640), (x + w * .3, 600), (x + w * .6, 650), (x + w, 620)], [(x + w * .22, 640), (x + w * .22, 480), (x + w * .36, 400), (x + w * .50, 480), (x + w * .50, 640)], [(x + w * .72, 640), (x + w * .72, 520)])]; oval(c, x + w * .72, 460, 74, 84); c.set_source_rgba(*g, .9); c.set_line_width(5); c.set_dash([16, 12]); c.stroke(); c.set_dash([])
    for i in range(3): line(c, [(x + 30 + i * w * .24, 860), (x + 30 + i * w * .24, 230)], 17, inkk()); line(c, [(x + 30 + i * w * .24, 860), (x + 30 + i * w * .24, 230)], 9, Q('F2B63C'))
    for j in range(4): line(c, [(x + 6, 300 + 160 * j), (x + 60 + w * .48, 300 + 160 * j)], 19, inkk()); line(c, [(x + 6, 300 + 160 * j), (x + 60 + w * .48, 300 + 160 * j)], 10, Q('C98A4E'))
    sv(c, f'M{x} 0 ' + ''.join(f'L{x + (18 if i % 2 else -14)} {i * 48} ' for i in range(1, 24)) + f'L{x + 26} {H + 60} L{x + 40} 0 Z'); fillc(c, 'F4EBD6'); line(c, [(x + (18 if i % 2 else -14), i * 48) for i in range(24)], 7, inkk())
def shutland10(c, t, dx=0.0, train=None, sun=True, quarter=None, items=True):
    """February 29 when it is not in use. dx: how far the camera has gone to the right."""
    shutsky10(c, t, (1330 - dx * .25, 250) if sun else None); hills10(c, 'shut10', 600, 44, 5, Q('A9B1C6')); hills10(c, 'shut10', 668, 30, 12, Q('8F98B2'))
    c.rectangle(-60, 720, W + 120, 500); fl8(c, 'C9CEDD'); [sheet10(c, x - dx * .6, 742, w, h, k, i, t, lw=7) for i, (x, w, h, k) in enumerate(((180, 190, 220, 'tree'), (520, 250, 200, 'house'), (880, 120, 300, 'tower'), (1180, 180, 230, 'tree'), (1560, 280, 230, 'house'), (1960, 200, 240, 'tree'), (2320, 260, 210, 'house'))) if -200 < x - dx * .6 < W + 200] if items else None
    track10(c, 838, t, dx, '8A8FA8', '5C627E'); (train(c) if train else None); c.rectangle(-60, 878, W + 120, 300); fl8(c, 'D9DDE8'); line(c, [(-60, 878), (W + 60, 878)], 6, inkk(), .4)
    if quarter is not None: scaffold10(c, quarter, 860, W - quarter + 40, 600, t)

# ---------------- February 30: an old engraving ----------------
_ENG = {}
def engrave10(c, draw, a=1.0, paper='EADBB6', ink='3B2618', seed=2, contrast=1.05, lift=.02):
    """draw(c) is turned into lines of ink on old paper. The lines stay where they are, so the picture does not shimmer."""
    s, x = surface(); x.set_source_rgb(1, 1, 1); x.paint(); draw(x); s.flush(); A_ = np.frombuffer(s.get_data(), np.uint8).reshape(H, s.get_stride() // 4, 4)[:, :W, :3].astype(np.float32) / 255; L_ = A_[..., 2] * .30 + A_[..., 1] * .59 + A_[..., 0] * .11
    if 'p' not in _ENG:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); w1 = np.sin(xx * .011 + yy * .004) * 6 + np.sin(xx * .027) * 2.2; p1 = .5 + .5 * np.sin(2 * np.pi * (yy + w1) / 8.0); w2 = np.sin(yy * .013) * 6; p2 = .5 + .5 * np.sin(2 * np.pi * (xx * .72 - yy * .69 + w2) / 9.0)
        n = cv2.GaussianBlur(np.random.default_rng(seed).normal(0, 1, (H // 2, W // 2)).astype(np.float32), (0, 0), 9); n = cv2.resize(n / n.std(), (W, H)); f = np.random.default_rng(seed + 1).normal(0, 1, (H, W)).astype(np.float32); f = cv2.GaussianBlur(f, (0, 0), 1.1); _ENG.update(p=p1, q=p2, n=n, f=f / f.std())
    d = np.clip((1 - L_) * contrast - lift, 0, 1); t1 = np.clip((d * 1.18 - _ENG['p']) * 4.2 + .5, 0, 1); t2 = np.clip(((d - .46) * 1.9 - _ENG['q']) * 4.2 + .5, 0, 1); k = np.maximum(t1 * (d > .035), t2); k = np.where(d > .90, 1, k); P = np.array(rgb(paper), np.float32)[::-1] * (1 + .028 * _ENG['n'][..., None] + .010 * _ENG['f'][..., None]); I = np.array(rgb(ink), np.float32)[::-1]; o = P * (1 - k[..., None]) + I * k[..., None]
    if a >= 1: c.save(); c.identity_matrix(); c.set_source_rgb(*rgb(paper)); c.paint(); c.restore()
    out = surface()[0]; B_ = np.frombuffer(out.get_data(), np.uint8).reshape(H, out.get_stride() // 4, 4); B_[:, :W, :3] = (np.clip(o, 0, 1) * 255).astype(np.uint8); out.mark_dirty(); blit(c, out, 0, 0, a)
def g10(v): return (v, v, v)
def gfs(c, v, lw=5): c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, g10(v), lw, (.05, .05, .05))
def stuga10(c, x, y, w, h, door=True, v=.72, smoke=0.0, t=0.0):
    """A house of 1712."""
    c.rectangle(x - w / 2, y - h * .56, w, h * .56); gfs(c, v); [line(c, [(x - w / 2, y - h * .56 + h * .09 * i), (x + w / 2, y - h * .56 + h * .09 * i)], 2.5, (.2, .2, .2)) for i in range(1, 6)]; poly(c, [(x - w * .60, y - h * .52), (x - w * .30, y - h), (x + w * .30, y - h), (x + w * .60, y - h * .52)]); gfs(c, .97, 6); rr(c, x + w * .10, y - h * 1.16, w * .13, h * .22, 2); gfs(c, .45)
    if door: rr(c, x - w * .10, y - h * .36, w * .20, h * .36, 2); gfs(c, .25)
    for k in (-.32, .30): c.rectangle(x + w * k - w * .07, y - h * .38, w * .14, h * .16); gfs(c, .9, 4); line(c, [(x + w * k, y - h * .38), (x + w * k, y - h * .22)], 3, (.1, .1, .1))
    if smoke: [(disc(c, x + w * .17 + 14 * math.sin(i + t) + i * 9, y - h * 1.24 - i * 24, 9 + 5 * i), c.set_source_rgba(.6, .6, .6, .5), c.fill()) for i in range(4)]
def kyrka10(c, x, y, s, t=0.0, bell=0.0):
    """The church."""
    c.rectangle(x - s * .10, y - s * .42, s * .72, s * .42); gfs(c, .90, 6); poly(c, [(x - s * .14, y - s * .40), (x - s * .02, y - s * .66), (x + s * .56, y - s * .66), (x + s * .68, y - s * .40)]); gfs(c, .55, 6); c.rectangle(x - s * .36, y - s * .80, s * .30, s * .80); gfs(c, .84, 6); poly(c, [(x - s * .40, y - s * .78), (x - s * .21, y - s * 1.30), (x - s * .02, y - s * .78)]); gfs(c, .40, 6); line(c, [(x - s * .21, y - s * 1.42), (x - s * .21, y - s * 1.28)], s * .018, (.05, .05, .05)); line(c, [(x - s * .25, y - s * 1.37), (x - s * .17, y - s * 1.37)], s * .018, (.05, .05, .05))
    for k in (.08, .28, .48): sv(c, f'M{x + s * (k - .05)} {y - s * .10} L{x + s * (k - .05)} {y - s * .24} C{x + s * (k - .05)} {y - s * .32} {x + s * (k + .05)} {y - s * .32} {x + s * (k + .05)} {y - s * .24} L{x + s * (k + .05)} {y - s * .10} Z'); gfs(c, .25, 4)
    sv(c, f'M{x - s * .28} {y} L{x - s * .28} {y - s * .20} C{x - s * .28} {y - s * .32} {x - s * .14} {y - s * .32} {x - s * .14} {y - s * .20} L{x - s * .14} {y} Z'); gfs(c, .16, 5); sv(c, f'M{x - s * .26} {y - s * .60} C{x - s * .26} {y - s * .72} {x - s * .16} {y - s * .72} {x - s * .16} {y - s * .60} Z'); gfs(c, .2, 4)
def flakes10(c, t, n=80, seed=4, a=.95, r=(3, 7), col=(1, 1, 1), y1=H):
    R = random.Random(seed)
    for i in range(n): x0, v, q, p = R.uniform(0, W), R.uniform(60, 130), R.uniform(*r), R.uniform(0, 6.3); y = (R.uniform(0, H) + v * t) % (y1 + 20) - 10; x = (x0 + 26 * math.sin(t * 1.1 + p)) % W; disc(c, x, y, q); c.set_source_rgba(*col, a); c.fill()
def sverige10(c, t, dx=0.0, church=True, snow_=True, low=True, k=1.0, houses=True):
    """The village on February 30, 1712, in greys; engrave10 makes the lines. The ground starts at y 700, the track lies at 838."""
    vgrad(c, ((0, g10(.74)), (.45, g10(.90)), (1, g10(.985))), 0, 640); [cloudbank(c, x - dx * .1, y, w, h, g10(.93), 1.0, i) for i, (x, y, w, h) in enumerate(((120, 190, 520, 90), (820, 130, 460, 80), (1480, 220, 560, 90)))]; hills10(c, 'x', 590, 40, 9, g10(.74)); hills10(c, 'x', 650, 24, 4, g10(.88)); c.rectangle(-60, 690, W + 120, 460); fillc(c, g10(.985))
    [bare10_(c, x - dx * .5, 712, s, i) for i, (x, s) in enumerate(((90, 250), (760, 210), (1330, 260), (1850, 230)))]
    if houses: stuga10(c, 260 - dx * .6, 730, 240, 190, smoke=1, t=t); stuga10(c, 560 - dx * .6, 716, 190, 150, v=.6); stuga10(c, 1640 - dx * .6, 734, 260, 200, smoke=1, t=t + 2)
    if church: kyrka10(c, 1090 - dx * .6, 736, 430 * k, t)
    track10(c, 838, t, dx, 'FFFFFF', 'FFFFFF') if False else (line(c, [(-40, 842), (1960, 842)], 7, (.1, .1, .1)), [line(c, [(x, 852), (x + 30, 852)], 9, (.35, .35, .35)) for x in range(-40, 1960, 58)])
def bare10_(c, x, y, s, seed): R = random.Random(seed); q = [(x, y, -math.pi / 2, s * .34, s * .05, 3)]; [([line(c, [(a, b), (a + math.cos(g) * l, b + math.sin(g) * l)], w, (.12, .12, .12))], [q.append((a + math.cos(g) * l, b + math.sin(g) * l, g + R.uniform(.35, .75) * k, l * R.uniform(.55, .74), w * .62, n - 1)) for k in ((-1, 1, R.choice((-1, 1))) if n else ())]) for a, b, g, l, w, n in q]
