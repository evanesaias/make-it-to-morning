"""DL02, part c: bet five (it lands in the sea), and the night in Australia."""
from ddl02_base import *
from ddl02_a import shop, wreck
WLD = Map(905, 500, 5.1); SOUTH = Map(330, 40, 9.6)
def s_bet5(c, t, u, d): shop(c, t); w = since('fiv1', 'itll') + .1; board(c, 1200, 460, .98, (1, 1, 1, 1, w / .8), ('LOST', 'LOST', 'LOST', None, None), hot=4 if w > 0 else None); bookie(c, 330, 1020, 800, armR=(70, 0), look=(1, .2), mouth='smile'); chapter(c, t, 5, 'THE SEA')
def s_control(c, t, u, d):
    control(c, t); slab(c, 420, 70, 1500, 520, INKY, sh=1.2, sd=4); M = Map(925, 300, 2.9); c.save(); c.rectangle(440, 90, 1040, 410); c.clip(); [flat(c, [M(*p) for p in P], rgb('3E7F74')) for P in WORLD.values()]; path(c, M, -120, 150, MUST, 5, None); x, y = M(-150 + 60 * u, track(-150 + 60 * u)); dot(c, x, y, 13 + 3 * math.sin(t * 8), RED); c.restore(); [console(c, 230 + 365 * i, 900, 1.05, t, i) for i in range(5) if i != 2]
    who(c, 'director', 960, 1150, 860, look=(.6 * math.sin(t * 1.4), -.2), brow=-1, mouth='talk' if False else 'flat', armR=(60, 100), armL=(60, 100)); k = popin('fiv2', 'wednesday', .3); (label(c, 'JULY 11, 1979', 320, 200, 76 * min(1.05, k), CREAM, NAVY, -.03, sh=1.2) if k else None)
def strewn(c, M, a, b, k, t, n=26, col=RED):
    """The strip of the Earth where pieces may land."""
    P = [M(lerp(a, b, i / 24), track(lerp(a, b, i / 24))) for i in range(int(24 * clamp(k)) + 1)]
    if len(P) > 1: line(c, P, 44, col, .55); r = random.Random(3); [dot(c, *(lambda p: (p[0] + r.uniform(-14, 14), p[1] + r.uniform(-14, 14)))(P[int(r.random() * (len(P) - 1))]), 5, CREAM) for _ in range(n)]
def s_footmap(c, t, u, d):
    WLD.draw(c); path(c, WLD, -140, 130); strewn(c, WLD, -76, 12, t / .9, t); k = popin('fiv2', 'north', .3); (label(c, 'OH.', *[a + b for a, b in zip(WLD(-84, 46), (-90, -60))], 120 * min(1.05, k), CREAM, RED, -.05, sh=1.3) if k else None)
def s_tumbleidea(c, t, u, d):
    """On the flight director's desk: a paper model on a stick."""
    control(c, t, rgb('B9C4A8')); a = since('fiv3', 'tumble'); rot = 0 if a < -.1 else (a + .1) * 2.6; k = a > -.1; hl, hr = who(c, 'director', 470, 1100, 860, armR=(96, 10), look=(1, -.1), brow=-.5, mouth='smile' if k else 'flat'); strip(c, hr[0], hr[1] + 60, hr[0] + 40, hr[1] - 90, 14, WOOD, sh=.6); skylab(c, hr[0] + 40, hr[1] - 130, .40, t, rot); q = since('fiv3', 'later')
    if q > -1.0: P0 = (1000, 330); [line(c, [(P0[0] + 640 * s * w, P0[1] + 430 * w ** 2.4) for w in [i / 20 * clamp((q + 1.0 - e) / .8) for i in range(21)]], 9, col, 1, dsh) for s, e, col, dsh in ((.72, 0, CREAM, [18, 16]), (1.25, .5, MUST, None)) if q + 1.0 - e > .05]; disc(c, 1450, 770, 22, CREAM, 10, sh=.5) if q > -.2 else None; disc(c, 1790, 770, 26, MUST, 10, sh=.6) if q > .25 else None
def split(c, left, right, a='', b=''):
    left(); c.save(); c.new_path(); c.move_to(1000, -20); c.line_to(W + 20, -20); c.line_to(W + 20, H + 20); c.line_to(900, H + 20); c.close_path(); c.clip(); right(); c.restore(); cut(c, [(990, -40), (1012, -40), (912, H + 40), (890, H + 40)], CREAM, sh=1.2, sd=1); (label(c, a, 260, 170, 84, CREAM, NAVY, -.02) if a else None); (label(c, b, 1660, 170, 84, CREAM, NAVY, .02) if b else None)
def wire(c, t): line(c, [(560 + 60 * i, 700 + 26 * math.sin(i * .9 + t * 3)) for i in range(14)], 7, RED)
def ctlroom(c, t): control(c, t); [console(c, 130 + 330 * i, 880, .95, t, i) for i in range(3)]
def andes(c, t): sheet(c, PEACH, 'dots'); ridge(c, 520, rgb('B98A9A'), 110, 420, 1, sd=3, sharp=True); ridge(c, 720, EARTH, 14, 500, 1, sd=4); dish(c, 1740, 860, .9, -1.2)
def s_phone(c, t, u, d):
    def L(): ctlroom(c, t); hl, hr = who(c, 'houston', 480, 1120, 860, armR=(38, 150), armL=(30, 60), look=(.8, 0), mouth='talk' if int(t * 7) % 2 and since('fiv4', 'reads') > 0 else 'flat', brow=-.4); phone(c, 604, 440, 1.2, .1)
    ch = since('fiv4', 'chile') > -.6
    def R(): andes(c, t); who(c, 'chile', 1400, 1120, 860, armL=(38, 150) if ch else (24, 20), armR=(30, 30), look=(-.8, 0), brow=-.4); phone(c, 1278, 440, 1.2, -.1) if ch else phone(c, 1120, 850 + 6 * math.sin(t * 40), 1.2, 1.57)
    split(c, L, R, 'HOUSTON', 'CHILE' if ch else '')
def s_code(c, t, u, d):
    sheet(c, NAVY, 'grid'); w = [since('ctl1', q) + .06 for q in ('one', 'zero', 'six', 'two')]; [(slab(c, 330 + 330 * i, 320, 600 + 330 * i, 730, CREAM, sh=1.3, sd=i), slab(c, 330 + 330 * i, 522, 600 + 330 * i, 528, INKY, sh=0, edge=0)) for i in range(4)]; [ink(c, '1062'[i], 465 + 330 * i, 660, 350 * min(1, max(.1, out_back(w[i] / .18, 1.4))), RUST) for i in range(4) if w[i] > 0]; label(c, 'LOAD MARK', 960, 200, 90, MUST, NAVY, -.01)
def s_tumbling(c, t, u, d): space(c, t, NIGHT); globe(c, 860, t * 1.5); a = max(0, t - .5); skylab(c, 960, 460, .78, t, a * 1.7 + .3 * a * a * (a < 2) + 1.2 * (a >= 2)); [(c.new_path(), c.arc(960, 460, 430, s + t, s + t + .9), c.set_source_rgba(*MUST, .8), c.set_line_width(12), c.stroke()) for s in (0, 2.09, 4.19)]
def s_target(c, t, u, d):
    M = Map(420, 120, 9.0); M.draw(c); k = popin('fiv5', 'target', .35); target(c, *M(26, -49), 150, k); label(c, 'AFRICA', *M(22, -8), 84, CREAM, NAVY, -.02); q = since('fiv5', 'miss')
    if q > -.3: hl = who(c, 'director', 1560, 1130, 760, armL=(70, 40), armR=(60, 90), look=(-1, .1), mouth='smile', brow=-.4)
def s_lastlap(c, t, u, d):
    WLD.draw(c); a = lerp(-150, -30, u); path(c, WLD, -165, 130, CREAM, 5); path(c, WLD, -165, a, RUST, 10, None); x, y = WLD(a, track(a)); skylab(c, x, y, .17, t, t * 1.4); label(c, 'LAST LAP: No. 34,981', 960, 850, 72, CREAM, NAVY, -.01, sh=1); k = popin('fiv6', 'breaking', .3); X, Y = WLD(-38, track(-38)); (cut(c, [(X + r * math.cos(i * math.pi / 8), Y + r * math.sin(i * math.pi / 8)) for i in range(16) for r in ((92 if i % 2 else 48) * min(1.05, k),)], MUST, sh=1), ink(c, '?', X, Y + 26, 74, RED)) if k else None
def s_isnt(c, t, u, d):
    space(c, t, rgb('4A2A4E')); globe(c, 820, t * 5, air=.5); h = .35 + .1 * math.sin(t * 9) + .25 * u; [flat(c, [(560, 460 + 60 * i), (700, 420 + 60 * i), (1900 + 80 * math.sin(t * 12 + i), 300 + 76 * i)], (RUST, MUST, PINK)[i % 3], .30) for i in range(4)]; skylab(c, 900, 480, .82, t, .06 * math.sin(t * 11), hot=h); k = popin('fiv6', 'data', .3) if since('fiv6', 'data') > -.6 else 0; waves(c, 640, 500, math.pi, t, v=160)
    if k: label(c, 'STILL HERE', 1450, 220, 96 * min(1.05, k), CREAM, NAVY, .03, sh=1.2)
def s_isnt2(c, t, u, d): s_isnt(c, t + 2, u, d)
def s_passes(c, t, u, d):
    M = Map(1180, 420, 9.0); M.draw(c); a = lerp(-62, 14, u); path(c, M, -120, 60, CREAM, 6); path(c, M, -120, a, RUST, 13, None); X, Y = M(-38, track(-38)); cut(c, [(X + r * math.cos(i * math.pi / 8), Y + r * math.sin(i * math.pi / 8)) for i in range(16) for r in (130 if i % 2 else 74,)], MUST, sh=1); ink(c, 'BREAK', X, Y - 6, 50, RED); ink(c, 'UP HERE', X, Y + 44, 42, RED); x, y = M(a, track(a)); skylab(c, x, y, .30, t, t * 2.2, hot=.3)
def s_dir1(c, t, u, d): control(c, t, rgb('B9C4A8')); [console(c, a, 900, 1.1, t, i) for i, a in enumerate((230, 1690))]; who(c, 'director', 960, 1240, 1000, armR=(58, 96), armL=(58, 96), look=(.2 * math.sin(t * 2), -.3), brow=-1, mouth='talk' if since('dir1') > -.05 and int(t * 8) % 2 else 'flat')
def s_signal(c, t, u, d):
    sheet(c, rgb('2C3B3A'), 'grid'); slab(c, 240, 170, 1680, 780, STEEL, sh=1.5, sd=2); slab(c, 280, 210, 1640, 740, rgb('12322A'), sh=0, edge=0); a = since('fiv7', 'stops'); n = 90; pts = [(300 + 1320 * i / n, 480 + (110 * math.sin(i * .8 + t * 14) * math.sin(i * .21) if a < 0 or i < n * (1 - clamp(a / .5)) else 0)) for i in range(n + 1)]; line(c, pts, 9, rgb('8DF5B0')); (label(c, 'NO SIGNAL', 960, 330, 100, CREAM, RED, 0, sh=1) if a > .5 else None)
def s_press(c, t, u, d):
    sheet(c, rgb('8E6A55'), 'lines'); slab(c, 380, 60, 1540, 620, TEAL2, sh=.6, sd=5, tex='dots'); who(c, 'boss', 960, 1130, 900, armR=(100, 14), armL=(24, 50), mouth='smile' if int(t * 6) % 2 else 'talk', look=(.2, 0)); slab(c, 560, 800, 1360, H + 60, WOOD, sh=1.4, sd=6); [mic(c, 780 + 90 * i, 830, 70 + 20 * (i % 2)) for i in range(5)]; k = popin('fiv7', 'indian', .3)
    if k:
        with At(c, 1500, 330, min(1.05, k), .05): slab(c, -230, -140, 230, 140, SEA, sh=1.3, sd=3, tex='lines'); ink(c, 'INDIAN OCEAN', 0, -40, 66, CREAM); [line(c, [(-150 + 100 * i, 40 + 14 * (i % 2)), (-80 + 100 * i, 40 + 14 * (i % 2))], 6, WHITE) for i in range(4)]; ink(c, '✓' if False else 'DONE.', 0, 112, 56, MUST)
def s_four(c, t, u, d):
    sheet(c, rgb('F0CF95'), 'grid'); k = ease(since('fiv8', 'four') / .4 + .3); x0, x1 = 200, 1720; slab(c, x0, 420, x1, 540, CREAM, sh=1, sd=2); slab(c, x0, 420, lerp(x0 + 20, x1, ease(t / 2.3)), 540, SEA, sh=0, sd=2); w = (x1 - x0) * .04; slab(c, x1 - w * k, 420, x1, 540, RED, sh=0, edge=0); [line(c, [(x0 + (x1 - x0) * i / 25, 540), (x0 + (x1 - x0) * i / 25, 566 + 14 * (i % 5 == 0))], 4, NAVY) for i in range(26)]; q = popin('fiv8', 'four', .3)
    if q: letters(c, '4%', 1560, 380, 260 * min(1.05, q), RED, sh=1.3); arrow(c, x1 - w / 2, 640, 110, 70, RED, -math.pi / 2)
def s_australia(c, t, u, d):
    """The target slides across the ocean, and stops on a country."""
    M = Map(-560, -60, 12.5); k = ease((since('fiv8', 'per', 2) + .2) / .9); M.draw(c, hot=('au',) if k > .95 else ()); a = lerp(60, 123.5, k); path(c, M, 18, a, CREAM, 8); x, y = M(a, lerp(track(60), -32.5, k)); x0, y0 = M(60, track(60)); target(c, x, y, 150 + 24 * math.sin(clamp((k - .9) * 10) * math.pi)); z = since('fiv8', 'australia')
    if z > -.05: label(c, 'AUSTRALIA', 1130, 800, 130 * min(1.05, out_back((z + .05) / .3, 2)), CREAM, RED, -.03, sh=1.2)
# ---------- just after midnight ----------
def s_station(c, t, u, d):
    outback(c, t, 700); [gumtree(c, a, 760, .8, mix(GUM, NIGHT, .6)) for a in (120, 1820)]; windmill(c, 1440, 780, .95, t * .6, mix(STEEL, NIGHT, .4)); homestead(c, 760, 800, 1.05, 0, .5); [cut(c, [(x - 34, y - 26), (x + 30, y - 30), (x + 38, y), (x + 24, y + 12), (x - 34, y + 10)], mix(CREAM, NIGHT, .35), sh=.6, sd=i) or disc(c, x + 40, y - 14, 13, mix(IRONY, NIGHT, .3), 8, sh=.3) for i, (x, y) in enumerate(((240, 880), (340, 900), (1200, 890), (1620, 880), (1740, 905)))]; k = popin('six1', 'half', .3); (label(c, '12:35 AM', 300, 220, 110 * min(1.05, k), CREAM, NAVY, -.03, sh=1.2) if k else None); [ink(c, 'Z', 800 + 40 * i + 8 * math.sin(t * 2 + i), 470 - 50 * i, 50 + 14 * i, CREAM) for i in range(3)] if t < 3.4 else None
def s_runout(c, t, u, d): outback(c, t, 760); light(c, 1500, 100, 900, RUST, .35 + .1 * math.sin(t * 12)); homestead(c, 560, 930, 1.75, 1, .35); k = ease(t / 1.0); q = t * 12; who(c, 'rancher', lerp(600, 1230, k), 1000, 560, walk=math.sin(q) * (k < .98), look=(.6, -1), mouth='gasp', brow=-1, armR=(100, 40), armL=(60, 40)); who(c, 'wife', lerp(520, 1000, k), 1000, 520, walk=math.sin(q + 1) * (k < .98), look=(.6, -1), mouth='gasp', brow=-1, armR=(60, 60), armL=(80, 40)); shower(c, t, 9, .5, 420, -140, 420)
def s_lights(c, t, u, d): outback(c, t, 800, n=40); light(c, 960, 260, 1200, RUST, .28 + .06 * math.sin(t * 13)); shower(c, t + 1, 44, .46, 300, 0, 860, 1.25); homestead(c, 1420, 850, .5, 1, .35); [who(c, n, x, 960, 250, back=True, look=(0, 0), armR=(150, 0) if i else (30, 10), armL=(30, 10)) for i, (n, x) in enumerate((('rancher', 960), ('wife', 1050)))]
def s_horses(c, t, u, d):
    outback(c, t, 560, n=40); shower(c, t + 3, 14, .46, 300, -60, 480); [slab(c, -60, y, W + 60, y + 16, mix(WOOD, NIGHT, .3), sh=.5, sd=i) for i, y in enumerate((620, 680))]; [strip(c, x, 740, x, 590, 22, mix(WOOD, NIGHT, .3), sh=.5) for x in range(60, 1960, 300)]
    for i in range(4): a = t * 1.5 + i * math.pi / 2; x, y = 960 + 640 * math.cos(a), 800 + 80 * math.sin(a); horse(c, x, y + 40, .74 + .10 * math.sin(a), t * 13 + i, math.sin(a) > 0, (rgb('7A4A2C'), rgb('C98A5A'), rgb('4A2F24'), rgb('E2D2B8'))[i])
    if since('six2', 'dogs') > -.2: [dog(c, 300 + 1240 * i, 950 - 20 * abs(math.sin(t * 9 + i)), 1.15, t, i == 1, .5 + .5 * math.sin(t * 16 + i), (rgb('C98A4B'), rgb('55555E'))[i]) for i in range(2)]
def s_shook(c, t, u, d):
    q = 0; [q := q + 26 * math.sin((NOW[0] - s) * 60) * math.exp(-(NOW[0] - s) * 9) for s in (A('six2', 'shook'), A('six2', 'three') + .02, A('six2', 'times') + .12) if NOW[0] >= s]; outback(c, t, 760); shower(c, t, 10, .46, 380, 0, 500)
    with At(c, 960 + q, 880 + abs(q) * .4, 1.75, q * .0016): homestead(c, 0, 0, 1, 1, .3)
    n = sum(NOW[0] >= s for s in (A('six2', 'shook'), A('six2', 'three') + .02, A('six2', 'times') + .12)); [letters(c, 'BOOM', (330, 1560, 420)[i], (300, 420, 560)[i], (150, 190, 170)[i], (MUST, CREAM, RUST)[i], rot=(-.1, .08, -.05)[i]) for i in range(n)]
def s_smell(c, t, u, d): outback(c, t, 760); [disc(c, 300 + 330 * i + 40 * math.sin(t + i), 640 - 150 * ((t * .25 + i * .3) % 1), 60 + 60 * ((t * .25 + i * .3) % 1), mix(rgb('A79AA0'), NIGHT, .55), 10, sh=.2, edge=0) for i in range(6)]; [lump(c, x, y, 26, i) for i, (x, y) in enumerate(((300, 880), (620, 920), (1500, 890), (1720, 930)))]; who(c, 'rancher', 960, 1130, 860, blink=int(t * 2) % 3 == 0, armR=(40, 128), look=(.2, 0), brow=-.8, mouth='frown')
def s_radio(c, t, u, d):
    """The town in the evening, and the radio."""
    outback(c, t, 520, DUSK, TEAL2, rgb('4A3A2E'), 30); town(c, 760, t, [1, 1, 0, 1, 1, 1, 0, 1, 1], .25); label(c, 'ESPERANCE', 960, 170, 110 * min(1.05, out_back(t / .3, 2)), CREAM, NAVY, -.01, sh=1.2); k = popin('six3', 'radio', .3)
    if k:
        with At(c, 960, 740, min(1.04, k)): slab(c, -330, -170, 330, 170, WOOD, sh=1.5, sd=2); slab(c, -300, -140, 40, 140, rgb('D9C49A'), sh=0, sd=3, tex='lines'); slab(c, 70, -120, 300, -20, CREAM, sh=0); ink(c, '10:30?', 185, -42, 74, RED); [disc(c, a, 60, 42, IRONY, 14, sh=.5) for a in (128, 244)]
def s_bed(c, t, u, d):
    outback(c, t, 520, NIGHT, TEAL2, rgb('3A2E3A'), 60); k = since('six3', 'given') + .3; town(c, 800, t, [1 if k < .22 * ((i * 5) % 9) else 0 for i in range(9)], .5, s=1.25); label(c, 'MIDNIGHT', 960, 190, 92, CREAM, NAVY, .01, sh=1); disc(c, 1620, 220, 62, CREAM, 18, sh=.5)
def s_rattle(c, t, u, d):
    j = lambda s: 7 * math.sin(t * 61 + s); sheet(c, mix(PEACH, NIGHT, .55), 'lines'); f = .5 + .5 * math.sin(t * 9); slab(c, 1080 + j(0), 120, 1700 + j(0), 640, WHITE, sh=1.2, sd=2); slab(c, 1110 + j(0), 150, 1670 + j(0), 610, mix(NIGHT, RUST, .35 * f), sh=0, edge=0); c.save(); c.rectangle(1112 + j(0), 152, 556, 456); c.clip(); shower(c, t * 1.4 + 2, 26, .46, 320, -60, 620, .8); c.restore(); strip(c, 1390 + j(0), 150, 1390 + j(0), 610, 18, WHITE, sh=.3); strip(c, 1110 + j(0), 380, 1670 + j(0), 380, 18, WHITE, sh=.3); slab(c, 140, 700, 1000, 900, WOOD2, sh=1.2, sd=3); slab(c, 120, 420 + j(2) * .5, 180, 900, WOOD2, sh=1, sd=4); headshot(c, 400, 590 + j(3) * .4, 100, 6, mouth='gasp', brow=-1, look=(1, -.4), hair='curls'); headshot(c, 690, 590 + j(4) * .4, 100, 3, mouth='gasp', brow=-1, look=(1, -.4)); slab(c, 150, 720, 1010, 910, RUST, sh=1, sd=5, tex='grid')
def s_porch(c, t, u, d): outback(c, t, 700, n=50); light(c, 1300, 200, 900, RUST, .3); shower(c, t + 1.5, 30, .44, 240, -40, 700, 1.1); slab(c, -60, 840, 900, H + 60, mix(WOOD, NIGHT, .25), sh=1, sd=2); strip(c, 780, 860, 780, -40, 40, mix(CREAM, NIGHT, .3), sh=.8); cut(c, [(-60, -60), (960, -60), (900, 60), (-60, 150)], mix(EARTH, NIGHT, .3), sh=1.2, sd=3); strip(c, 330, 860, 330, 560, 26, WOOD2, sh=.6); who(c, 'farmer', 450, 1000, 700, armR=(26, 130), look=(1, -.8), mouth='grin', brow=-.4); box(c, 596, 640, 60, 70, CREAM, sh=.7)
def s_scatter(c, t, u, d):
    sheet(c, SKY, 'dots'); disc(c, 1640, 210, 90, rgb('FFE3A0'), 22, sh=.4); ridge(c, 470, rgb('D98A5A'), 16, 900, 1, sd=3); ridge(c, 560, EARTH, 14, 700, 2, sd=4); x = -260 * u
    with At(c, x, 0): [gumtree(c, a, b, q) for a, b, q in ((180, 640, .7), (900, 620, .55), (2020, 650, .7))]; [lump(c, 120 + 210 * i, 700 + 150 * ((i * 7) % 5) / 5, 20 + 13 * (i % 3), i) for i in range(11)]; oxtank(c, 560, 760, .55, -.2); oxtank(c, 1660, 800, .7, .3); cut(c, [(1080, 800), (1130, 660), (1290, 640), (1330, 790), (1230, 830)], SILV2, sh=1.1, sd=7); disc(c, 1200, 740, 34, INKY, 12, sh=0)
def s_plane(c, t, u, d):
    sheet(c, SANDY, 'lines'); [cut(c, [(a, b), (a + 560, b - 30), (a + 590, b + 330), (a + 20, b + 350)], q, sh=.6, sd=i, tex='lines') for i, (a, b, q) in enumerate(((-120, -40, GUM), (520, -80, rgb('D9B45A')), (1160, -30, LAND), (1770, 0, SANDY), (-80, 400, rgb('D9B45A')), (560, 380, LAND), (1220, 400, EARTH), (-60, 830, LAND), (620, 800, EARTH), (1280, 840, GUM)))]; k = popin('six5', '1993', .3); oxtank(c, 1270, 560, .52, .2); x = lerp(-150, 1010, ease(t / 2.6)); y = 330 + 20 * math.sin(t * 2)
    with At(c, x + 30, y + 90, 1, .12): flat(c, [(-130, -12), (120, -14), (150, 0), (120, 14), (-130, 12)], INKY, .25); flat(c, [(-10, -170), (50, -170), (50, 170), (-10, 170)], INKY, .25)
    with At(c, x, y, 1, .12): cut(c, [(-10, -180), (46, -180), (54, 180), (-6, 180)], RED, sh=1, sd=1); cut(c, [(-150, -10), (100, -26), (150, 0), (100, 26), (-150, 10)], WHITE, sh=1, sd=2); cut(c, [(-150, -60), (-112, -60), (-106, 60), (-146, 60)], RED, sh=.6, sd=3); slab(c, 30, -17, 74, 17, INKY, sh=0); strip(c, 156, -52 * math.cos(t * 50), 156, 52 * math.cos(t * 50) + .1, 10, IRONY, sh=0)
    if k: label(c, '1993', 1560, 200, 130 * min(1.05, k), MUST, NAVY, .04, sh=1.3)
    if since('six5', 'spotted') > 0: c.new_path(); c.arc(1270, 560, 160 + 8 * math.sin(t * 6), 0, 7); c.set_source_rgb(*RED); c.set_line_width(12); c.stroke()
def s_count(c, t, u, d):
    WLD.draw(c); r = random.Random(12); pts = [(lerp(min(p[0] for p in P), max(p[0] for p in P), r.random()), lerp(min(p[1] for p in P), max(p[1] for p in P), r.random())) for P in (WORLD[k] for k in ('na', 'sa', 'af', 'eu', 'eu', 'eu', 'ind', 'au')) for _ in range(9)]; k = since('six6', 'the', 2) if False else since('six6', 'people'); a = since('six6', 'pieces')
    if a > -1.4 and k < -.1: [lump(c, *WLD(116 + 3.4 * (i % 6), -20 - 3.2 * (i // 6) - (i % 2)), 11, i) for i in range(18)]
    if k > -.1: [headshot(c, *WLD(*p), 17 * min(1.1, max(.05, out_back((k + .1 - .006 * i) / .25, 2))), i) for i, p in enumerate(pts) if k + .1 > .006 * i]
def s_nobody6(c, t, u, d): sheet(c, rgb('F0CF95'), 'dots'); dots152(c, 1, 0, t, col=GREEN); k = popin('six7', 'nobody', .35); letters(c, '0', 960, 700, 620 * min(1.05, max(.05, k)), GREEN, sh=1.8)
from ddl02_b import dots152
def s_board6(c, t, u, d):
    shop(c, t); a, b = since('six8', 'lost') + .06, since('six8', 'won') + .06; z = lambda k: out_back(k / .22, 2) if k > 0 else 0; f = since('six8', 'bet', 2); board(c, 1200, 460, .98, (1, 1, 1, 1, 1), ('LOST', 'LOST', 'LOST', 'WON', 'LOST'), (1, 1, 1, z(b), z(a)), hot=4 if f < -.1 else 3); hop = 40 * abs(math.sin(t * 9)) if b > 0 else 0; bookie(c, 330, 1020 - hop, 800, armR=(160, 0) if b > 0 else (40, 30), armL=(160, 0) if b > 0 else (12, 0), look=(.8, 0), mouth='grin' if b > 0 else 'flat', brow=-.7)
    if b > 0: [box(c, (i * 137) % 1900, ((i * 211) % 900 + b * 420) % 1000 - 40, 22, 14, (MUST, RUST, TEAL, PINK)[i % 4], i + b * 5, sh=.4) for i in range(40)]
SHOTS_c = [(S0('fiv1') - .4, s_bet5), (S0('fiv2') - .1, s_control), (A('fiv2', 'if') - .1, s_footmap), (S0('fiv3') - .1, s_tumbleidea), (S0('fiv4') - .1, s_phone), (S0('ctl1') - .1, s_code), (S0('fiv5') - .1, s_tumbling), (A('fiv5', 'the') - .1, s_target), (S0('fiv6') - .1, s_lastlap), (A('fiv6', 'isnt') - .3, s_isnt), (A('fiv6', 'it', 4) - .1, s_passes), (A('fiv6', 'still') - .1, s_isnt2), (A('fiv6', 'flight') - .35, s_dir1), (S0('fiv7') - .1, s_signal), (A('fiv7', 'nasa') - .1, s_press), (S0('fiv8') - .1, s_four), (A('fiv8', 'on') - .1, s_australia),
 (S0('six1') - .4, s_station), (A('six1', 'they') - .1, s_runout), (S0('ran1') - .1, s_lights), (S0('six2') - .1, s_horses), (A('six2', 'the', 3) - .1, s_shook), (A('six2', 'and') - .1, s_smell), (S0('six3') - .1, s_radio), (A('six3', 'so') - .1, s_bed), (A('six3', 'then') - .1, s_rattle), (S0('six4') - .1, s_porch), (S0('six5') - .1, s_scatter), (A('six5', 'one') - .1, s_plane), (S0('six6') - .1, s_count), (S0('six7') - .15, s_nobody6), (S0('six8') - .1, s_board6)]
SLIDES_c = dict(s_bet5=(-1, 0), s_station=(0, -1), s_target=(1, 0), s_radio=(1, 0), s_scatter=(0, 1))
