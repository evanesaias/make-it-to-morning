"""DL02, part a: the ticket, bet one (something will turn up) and bet two (until 1983)."""
from ddl02_base import *
def wreck(c, x, y, s, t=0):
    """What is left of the big end, stuck in the ground, still smoking."""
    for i in range(4): q = (t * .35 + i * .25) % 1; disc(c, x + (60 + 70 * q) * s + 20 * i, y - (330 + 420 * q) * s, (40 + 70 * q) * s, mix(rgb('C9B8AE'), rgb('F0A67C'), q), 10, sh=.2, edge=0)
    with At(c, x, y, s, -.34): slab(c, -170, -330, 150, 120, rgb('C99E5E'), sh=1.4, sd=4); slab(c, -170, -120, 150, -90, IRONY, sh=0, edge=0); cut(c, [(-170, -330), (-120, -390), (-60, -330), (-10, -410), (60, -336), (110, -380), (150, -330), (150, -270), (-170, -260)], rgb('5A4238'), sh=.3, sd=5); c.save(); c.translate(-10, 40); c.rotate(-math.pi / 2); ink(c, 'SKYLAB', 150, 40, 110, RUST); c.restore()
    cut(c, [(x - 330 * s, y + 90 * s), (x - 220 * s, y - 10 * s), (x - 60 * s, y + 30 * s), (x + 90 * s, y - 20 * s), (x + 250 * s, y + 20 * s), (x + 350 * s, y + 90 * s)], EARTH2, sh=.8, sd=6)
def redland(c, t=0): sheet(c, PEACH, 'dots'); disc(c, 1560, 250, 110, rgb('FFE3A0'), 24, sh=.4); ridge(c, 560, rgb('D98A5A'), 22, 900, 1, sd=3); ridge(c, 690, EARTH, 14, 600, 2, sd=4); [gumtree(c, a, 640, .7) for a in (180, 1720)]
def s_ticket(c, t, u, d):
    redland(c, t); wreck(c, 990, 800, 1.3, t); k = ease((t - .1) / .5); g = since('open1', 'hands') > -.1; hl, hr = who(c, 'ranger', 480, 1010, 780, armR=(lerp(40, 82, k), 8), look=(1, 0), brow=-.4, mouth='talk' if int(t * 6) % 2 and t < 3 else 'smile'); who(c, 'nasa', 1500, 1010, 790, armL=((66, 18) if g else (16, 20)), look=(-1, .1), mouth='o' if g else 'flat', brow=-.7)
    if g: ticket(c, lerp(hr[0] + 60, 1060, ease(since('open1', 'hands') / .5)), hr[1] - 30, 330, -.05)
    else: ticket(c, hr[0] + 70, hr[1] - 30, 330, -.08)
def s_offence(c, t, u, d): sheet(c, TEAL, 'lines'); a, b = since('open1', 'littering') + .1, since('open1', 'four') + .1; ticket(c, 960, 470, 1240, -.02, a / .45, b / .45); q = b if b > 0 else a; x = 960 + (-300 + 560 * clamp(q / .45)) * 1.33; y = 470 + (56 if b <= 0 else 178) * 1.33; [strip(c, x + 8, y - 20, x + 130, y - 260, 26, MUST, sh=.9), cut(c, [(x, y), (x - 6, y - 34), (x + 24, y - 26)], INKY, sh=0)] if 0 < a else None
def s_litter(c, t, u, d):
    space(c, t); globe(c, 800, t); skylab(c, 930, 490, .88, t, -.10 + .02 * math.sin(t)); k = popin('open2', 'space', .3)
    if k: label(c, 'THE LITTER', 1500, 190, 100 * min(1.05, k), MUST, NAVY, .05, sh=1.3)
def s_joke(c, t, u, d):
    """A pair of scales: a ticket on the left, a space station on the right."""
    sheet(c, rgb('E9C78F'), 'dots'); k = ease((since('open3', 'station') + .1) / .5); a = lerp(-.05, .20, k) + .02 * math.sin(t * 3) * (1 - k * .5); strip(c, 960, 900, 960, 210, 34, WOOD, sh=.8); slab(c, 740, 880, 1180, 930, WOOD2, sh=1)
    p = [(960 + s * 560 * math.cos(a), 250 + s * 560 * math.sin(a)) for s in (-1, 1)]; strip(c, *p[0], *p[1], 26, MUST, sh=1); pin(c, 960, 250, 18)
    for i, (x, y) in enumerate(p): [line(c, [(x, y), (x + q * 190, y + 330)], 4, BROWN) for q in (-1, 1)]; cut(c, [(x - 220, y + 326), (x + 220, y + 326), (x + 150, y + 380), (x - 150, y + 380)], RUST, sh=1, sd=i)
    ticket(c, p[0][0], p[0][1] + 240, 290, -.04); skylab(c, p[1][0] + 0, p[1][1] + 236, .40, t, 0, wing=.1); q = popin('open3', '77', .3)
    if q: label(c, '77 TONS', 1480, 190, 92 * min(1.05, q), CREAM, RED, .04, sh=1.2)
def s_night(c, t, u, d): outback(c, t, 760); shower(c, t + 2, 24, .40, 300, 0, 800); homestead(c, 420, 800, .55, .9, .5); [gumtree(c, a, 830, .6, mix(GUM, NIGHT, .6)) for a in (90, 1500)]
def s_nobody(c, t, u, d):
    sheet(c, rgb('9DBFC0'), 'grid'); skylab(c, 1060, 470, .86, t); k = popin('open4', 'steer', .3); who(c, 'boss', 250, 1010, 640, look=(1, -.3), armR=(100, 30) if k else (20, 10), mouth='flat', brow=-.6)
    if k:
        with At(c, 1530, 470, min(1.05, k)): line(c, [(-90, -60), (-30, -60), (30, -150), (190, -170), (190, 170), (30, 150), (-30, 60), (-90, 60), (-90, -60)], 9, RED, 1, [26, 18]); ink(c, 'NO', 76, -10, 92, RED); ink(c, 'ENGINE', 80, 62, 60, RED)
def s_shop0(c, t, u, d): shop(c, t); board(c, 1200, 460, .98); bookie(c, 330, 1020, 800, armR=(96 + 8 * math.sin(t * 5), 12), look=(.2, 0), mouth='talk' if int(t * 6) % 2 and t < 2 else 'smile', brow=.2)
def s_slips(c, t, u, d):
    """Five betting slips on a string. Four fall. One stays."""
    sheet(c, DUSK, 'lines'); line(c, [(-20, 210), (480, 232), (960, 238), (1440, 232), (1940, 210)], 6, CREAM); f = A('open5', 'lost') - .1; five = A('open5', 'five') - .1; o = (0, 1, 2, 4)
    for i in range(5):
        k = out_back((NOW[0] - five - .13 * i + .25) / .3, 1.6); x = 260 + 350 * i; y = 400 - 420 * (1 - k); r = .05 * math.sin(t * 2.2 + i); fall = 0
        if i in o: q = NOW[0] - f - .14 * o.index(i); fall = max(0, q); y += 1500 * fall ** 2; r += 1.1 * fall * (1 if i % 2 else -1)
        if i == 3: m = ease(since('open5', 'other') / .5); x, y, r = lerp(x, 960, m), lerp(y, 480, m), r * (1 - m)
        if y < 1400 and k > .02: z_ = 1 + .55 * (ease(since('open5', 'other') / .5) if i == 3 else 0); slip(c, x, y, 280 * z_, 330 * z_, r, CREAM if i != 3 else rgb('FFE08A'), i + 1); [ink(c, w, x + dx, y + yy * z_, z * z_, q) for w, dx, yy, z, q in (('BET', 0, -70, 56, BROWN), (str(i + 1), 0, 90, 170, RUST if i != 3 else TEAL)) ] if abs(r) < .2 else None; (box(c, x, y - 166, 26, 60, WOOD, r, sh=.5) if fall < .05 and z_ < 1.02 else None)
    k = popin('open5', 'mattered', .3)
    if k: [arrow(c, 960 + q * 420, 480, 230, 100 * min(1.05, k), MUST, 0 if q < 0 else math.pi) for q in (-1, 1)]
def s_title(c, t, u, d):
    space(c, t, NIGHT); k = out_back(ramp(t, .02, .35), 1.5); globe(c, 880, t); skylab(c, 960, 720 + 6 * math.sin(t * 2), .46, t, -.06); letters(c, 'FIVE BETS', 960, 390 - 300 * (1 - k), 300, MUST, sh=1.4); q = out_back(ramp(t, .4, .7), 2)
    if t > .42: label(c, 'ON ONE SPACE STATION', 960, 500, 84 * min(1.04, q), CREAM, NAVY, -.012, sh=1.2)
# ---------- bet one ----------
def s_meet(c, t, u, d): space(c, t, NIGHT); disc(c, 1500, 1500, 900, SEA, 60, sh=1, jit=1); skylab(c, 1000, 520, .98, t, -.05 + .02 * math.sin(t * 1.1)); chapter(c, t, 1, 'SOMETHING WILL TURN UP')
def rocket(c, x, y, s, fire=1.0, t=0, cap=True):
    with At(c, x, y, s):
        if fire: f = 1 + .13 * math.sin(t * 31); cut(c, [(-88, 380), (88, 380), (50, 380 + 330 * fire * f), (0, 380 + 480 * fire * f), (-50, 380 + 330 * fire * f)], RUST, sh=0, edge=0); cut(c, [(-52, 380), (52, 380), (0, 380 + 300 * fire * f)], CREAM, sh=0, edge=0)
        cut(c, [(-80, 300), (-150, 392), (-80, 380), (80, 380), (150, 392), (80, 300)], IRONY, sh=.7); slab(c, -84, -60, 84, 384, WHITE, sh=1, sd=1); [slab(c, a, b, a + 84, b + 90, INKY, sh=0, edge=0) for a, b in ((-84, 260), (0, 170), (-84, 40))]; slab(c, -84, -300, 84, -50, SILV, sh=.8, sd=2); slab(c, -84, -76, 84, -56, INKY, sh=0, edge=0); cut(c, [(-84, -300), (-60, -420), (-26, -500), (26, -500), (60, -420), (84, -300)], WHITE, sh=.7, sd=3); c.save(); c.rotate(-math.pi / 2); ink(c, 'USA', -230, 28, 84, RED); c.restore()
def s_launch(c, t, u, d):
    sheet(c, SKY, 'dots'); cloud(c, 300, 240, 1.0); cloud(c, 1600, 330, 1.2); ridge(c, 850, GUM, 14, 500, 1, sd=3); y = 640 - 22 * t - 34 * t * t; strip(c, 1220, 900, 1220, 200, 60, RUST, sh=.8); [strip(c, 1220, 260 + 130 * i, 1090 + 40 * min(1, t), 260 + 130 * i, 16, RUST, sh=.5) for i in range(4)]; rocket(c, 960, y, .92, min(1, t / .4), t); [disc(c, 960 + (i - 5) * 125 + 30 * math.sin(t * 3 + i), 930 - 40 * (i % 3) * min(1, t), 130 * min(1.2, .4 + t), shade(WHITE, .04 * (i % 4)), 12, sh=.6) for i in range(11)]; k = popin('one1', '1973', .3)
    if k: label(c, 'MAY 1973', 400, 520, 110 * min(1.05, k), CREAM, NAVY, -.03, sh=1.2)
def s_63(c, t, u, d):
    sheet(c, rgb('7FB6C4'), 'dots'); [line(c, [(x, (y + t * 1500) % 1400 - 200), (x, (y + t * 1500) % 1400 - 20)], 7, WHITE, .6) for x, y in ((200, 0), (520, 700), (1330, 300), (1720, 900), (1500, 1200))]; sh = 7 * math.sin(t * 40); rocket(c, 900 + sh, 760, 1.35, 1, t); a = since('one2', 'piece'); q = max(0, a)
    with At(c, 1010 + 620 * q, 420 + 260 * q * q, 1, .1 + 3.2 * q): cut(c, [(-60, -130), (50, -110), (70, 40), (20, 150), (-70, 110)], SILV, sh=1.2, sd=3); [line(c, [(-50, -80 + 45 * i), (50, -76 + 45 * i)], 3, SILV2) for i in range(5)]
    n = min(63, int(lerp(40, 63, clamp(t / 1.0)))); disc(c, 330, 330, 200, WHITE, 24, sh=1.3); disc(c, 330, 330, 172, CREAM, 24, sh=0); box(c, 330, 118, 50, 40, STEEL, sh=.6); ink(c, str(n), 330, 400, 190, RED if n == 63 else NAVY); ink(c, 'SECONDS', 330, 456, 40, BROWN)
def s_notbet(c, t, u, d): shop(c, t); board(c, 1230, 460, .92); s = math.sin(t * 5) * 5; bookie(c, 380, 1020, 800, armL=(62 + s, 74), armR=(62 + s, 74), look=(.6, 0), brow=-.6, mouth='talk' if int(t * 6) % 2 and t < 2.4 else 'flat')
def s_shield(c, t, u, d):
    space(c, t, NIGHT); g = since('one3', 'one') + .1; j = since('one3', 'other') + .1; sk = since('one3', 'shield'); f = max(0, g); fly = max(0, sk + .1)
    skylab(c, 960, 520, .92, t, .02, wing=.0, other=g < 0, para=0, shield=sk < 0)
    if 0 <= sk < 2: 
        with At(c, 1100 + 400 * fly, 440 - 260 * fly, 1, 2 * fly): slab(c, -140, -70, 140, 70, WHITE, sh=1); [line(c, [(-136, -40 + 28 * i), (136, -40 + 28 * i)], 2, SILV2) for i in range(4)]
    if 0 < g < 2:
        with At(c, 1110 + 300 * f, 380 - 500 * f, 1, 1.4 * f): strip(c, 0, 0, 0, -360, 26, SILV2, sh=.5); [panel(c, -180, -150 - 103 * i, 180, -58 - 103 * i, 6, sd=i) for i in range(3)]
    if g > .1: label(c, 'GONE', 1450, 250, 90 * min(1.05, out_back(g / .3, 2)), CREAM, RED, .05, sh=1.1)
    if j > 0: label(c, 'JAMMED', 1430, 760, 90 * min(1.05, out_back(j / .3, 2)), CREAM, RED, -.04, sh=1.1); arrow(c, 1235, 690, 150, 60, RED, math.pi + .5)
def s_hot(c, t, u, d):
    sheet(c, rgb('E8803A'), 'lines'); [strip(c, -40, 100 + 210 * i, W + 40, 60 + 210 * i, 26, rgb('EE9A4E'), sh=0, edge=0) for i in range(5)]; k = ease(since('one3', 'inside') / 1.4 + .1); slab(c, 340, 110, 470, 760, WHITE, sh=1.2, sd=3); disc(c, 405, 790, 105, WHITE, 18, sh=1); slab(c, 380, lerp(640, 200, k), 430, 800, RED, sh=0); disc(c, 405, 790, 76, RED, 16, sh=0); [line(c, [(436, 180 + 90 * i), (466, 180 + 90 * i)], 5, BROWN) for i in range(6)]; letters(c, f'{int(lerp(70, 130, k))}°F', 780, 420, 240, CREAM, sh=1.3); [headshot(c, 1300 + 250 * i, 640, 88, i + 1, mouth='o', brow=-1, hair=('short', 'side')[i], glasses=i == 0) for i in range(2)]; [cut(c, [(1220 + 170 * i, 520 + 70 * ((t * .9 + i * .3) % 1) * 2), (1232 + 170 * i, 560 + 140 * ((t * .9 + i * .3) % 1)), (1208 + 170 * i, 560 + 140 * ((t * .9 + i * .3) % 1))], SKY, sh=.3) for i in range(4)]
def s_parasol(c, t, u, d):
    """The hull, close; a little hatch, a pole, and then a very large umbrella."""
    space(c, t, NIGHT); slab(c, -60, 720, W + 60, H + 60, rgb('E8C67A'), sh=1.4, sd=4); [line(c, [(120 + 240 * i, 726), (120 + 240 * i, H)], 5, rgb('C79A48')) for i in range(8)]; p = ease((since('one4', 'pushed') + .1) / 1.4); o = out_back((since('one4', 'opened') + .15) / .5, 1.2) if since('one4', 'opened') > -.15 else .06; slab(c, 860, 690, 1060, 726, IRONY, sh=.7); top = 700 - 470 * p
    if p > .01:
        strip(c, 960, 740, 960, top, 22, STEEL, sh=.7); w = max(26, 640 * o); h = 120 + 60 * (1 - o); n = 6; pts = [(960 - w, top + h)] + [(960 + w * math.sin(-math.pi / 2 + math.pi * i / 8), top + h - (h + 70) * math.cos(-math.pi / 2 + math.pi * i / 8)) for i in range(1, 8)] + [(960 + w, top + h)] + [(960 + w * (1 - 2 * (i + .5) / n) , top + h - (26 if o > .5 else 0)) if i % 1 == 0 else None for i in range(n)]; cut(c, pts, rgb('F08A2C'), sh=1.3, sd=5); [line(c, [(960, top - 66), (960 + w * q, top + h - 14)], 4, EARTH, .7) for q in (-.62, -.22, .22, .62)]; disc(c, 960, top - 74, 13, STEEL, 8, sh=.4)
    slab(c, -60, 726, W + 60, 760, shade(rgb('E8C67A'), .10), sh=0, edge=0)
def s_wing(c, t, u, d):
    space(c, t, NIGHT); a = since('one4', 'snapped'); w = .06 if a < -.05 else out_back((a + .05) / .35, 2.2); skylab(c, 1160, 420, .86, t, .01 * math.sin(t * 9) * (a < 0), wing=min(1.06, w)); q = .5 * math.sin(t * 7) * (a < 0); back = 0 if a < 0 else min(1, a / .6); P = [(620 - 120 * back, 890 - 60 * back), (390 - 170 * back, 930 + 30 * back)]
    tip = (1310, 520) if a < 0 else (1290, 770); 
    if a < .1: line(c, [tip, (P[0][0] + 80, P[0][1] - 170), (P[1][0] + 60, P[1][1] - 190)], 7, CREAM)
    [astro(c, x, y, 420, (-.25 + .06 * q) if a < 0 else -.9 * back, armL=(-60, 10) if a < 0 else (120, 10), armR=(80, 20) if a < 0 else (120, 10), i=i, look=(1, -.4), mouth='gasp' if a > 0 else 'flat', brow=-1) for i, (x, y) in enumerate(P)]
    if a > 0: label(c, 'SNAP!', 760, 250, 130 * min(1.05, out_back(a / .25, 2)), MUST, RED, -.06, sh=1.3)
def s_lived(c, t, u, d):
    """Cut open like a doll's house: a table, a bicycle, a window for the sun."""
    space(c, t, NIGHT); slab(c, 120, 120, 1800, 900, SILV, sh=1.6, sd=3); slab(c, 160, 160, 1760, 860, rgb('D9C49A'), sh=-.4, sd=4, edge=0, tex='grid'); slab(c, 160, 560, 1760, 584, STEEL, sh=.6); f = lambda i: 12 * math.sin(t * 1.7 + i * 2)
    box(c, 420, 760, 320, 26, WOOD, sh=.7); strip(c, 420, 770, 420, 860, 26, STEEL, sh=.4); [box(c, 330 + 90 * i, 690 + f(i) - 20, 56, 40, (RED, TEAL, MUST)[i], .3 * math.sin(t + i), sh=.8) for i in range(3)]; astro(c, 640, 850 + f(1), 330, .22, helmet=False, i=1, mouth='grin', armL=(70, 50))
    q = t * 6; c.save(); c.translate(1210, 780); [disc(c, a, 10, 58, IRONY, 16, sh=.5) for a in (-90, 90)]; [disc(c, a, 10, 42, rgb('D9C49A'), 16, sh=0) for a in (-90, 90)]; line(c, [(-90, 10), (-30, -70), (60, -70), (90, 10)], 12, RUST); line(c, [(60, -70), (54, -120)], 12, RUST); c.restore(); astro(c, 1190, 800, 330, .1, helmet=False, i=0, walk=math.sin(q), armR=(60, 40), armL=(20, 60), mouth='smile')
    disc(c, 1500, 350, 120, INKY, 22, sh=1); disc(c, 1500, 350, 98, MUST, 22, sh=0); light(c, 1500, 350, 260); astro(c, 1220, 520 + f(3), 330, -.4, helmet=False, i=2, armR=(100, 10), look=(1, -.3), mouth='o'); box(c, 1360, 330 + f(3), 90, 60, IRONY, .1, sh=.8); k = popin('one5', '171', .3)
    if k: label(c, '171 DAYS', 560, 330, 150 * min(1.05, k), CREAM, NAVY, -.03, sh=1.3)
def s_hatch(c, t, u, d):
    k = ease((since('one5', 'closed') + .1) / .5); sheet(c, STEEL, 'grid'); disc(c, 960, 470, 400, SILV2, 32, sh=1.4); disc(c, 960, 470, 320, INKY, 32, sh=0); c.save(); c.new_path(); c.arc(960, 470, 316, 0, 7); c.clip(); (disc(c, 960, 470, 316, rgb('E9CF9A'), 32, sh=0), astro(c, 960, 860, 560, helmet=False, i=0, armR=(150 + 14 * math.sin(t * 8), 14), mouth='smile', look=(0, 0))) if k < .98 else None; c.restore(); x = lerp(1720, 960, k); disc(c, x, 470, 330, SILV, 32, sh=1.6); [strip(c, x, 470, x + 240 * math.cos(a + 2.4 * k), 470 + 240 * math.sin(a + 2.4 * k), 26, RED, sh=.6) for a in (0, 2.09, 4.19)]; disc(c, x, 470, 60, RED, 14, sh=.8)
    q = popin('one5', '1974', .3)
    if q and k < .9: label(c, 'FEBRUARY 1974', 430, 180, 84 * min(1.05, q), CREAM, NAVY, -.03, sh=1.2)
def s_empty(c, t, u, d):
    space(c, t, SPACE, 120); disc(c, 960, 500, 230, SEA, 34, sh=1.4); c.save(); c.new_path(); c.arc(960, 500, 228, 0, 7); c.clip(); [cut(c, [((a - t * 40) % 620 + 650 + x, 500 + y) for x, y in P], q, sh=.3, sd=i) for i, (a, P, q) in enumerate(((100, [(-70, -120), (60, -140), (90, -40), (10, 30), (-50, -20)], LAND), (330, [(-60, -20), (50, -60), (80, 60), (20, 150), (-40, 80)], SANDY), (560, [(-80, -90), (40, -110), (60, 20), (-30, 60)], LAND)))]; c.restore()
    line(c, [(960 + 620 * math.cos(i * .1), 500 + 300 * math.sin(i * .1)) for i in range(64)], 3, CREAM, .4, [10, 14]); a = t * .9 + 2.6; x, y = 960 + 620 * math.cos(a), 500 + 300 * math.sin(a); skylab(c, x, y, .30 * (1 + .25 * math.sin(a)), t, a * .5, dark=.35)
def s_asked(c, t, u, d):
    sheet(c, rgb('8E6A55'), 'lines'); slab(c, 380, 60, 1540, 620, TEAL2, sh=.6, sd=5, tex='dots'); who(c, 'boss', 960, 1130, 900, armL=(24, 50), armR=(24, 50) if since('one6', 'seemed') < 0 else (76, 70), look=(.3 * math.sin(t * 2), .1), brow=-.6, mouth='talk' if since('one6', 'seemed') > 0 and int(t * 7) % 2 else 'flat'); slab(c, 560, 800, 1360, H + 60, WOOD, sh=1.4, sd=6); [mic(c, 780 + 90 * i, 830, 70 + 20 * (i % 2)) for i in range(5)]; k = popin('one6', 'expensive', .3)
    if k:
        with At(c, 1480, 330, min(1.05, k), .08): cut(c, [(-250, 0), (-190, -100), (250, -100), (250, 100), (-190, 100)], CREAM, sh=1.3); disc(c, -190, 0, 17, TEAL2, 9, sh=0); ink(c, 'TOO', 40, -16, 76, RED); ink(c, 'EXPENSIVE', 40, 66, 76, RED)
def s_bet1(c, t, u, d): shop(c, t); w = since('one7', 'something') + .1; board(c, 1200, 460, .98, (w / 1.1, 0, 0, 0, 0), hot=0); bookie(c, 330, 1020, 800, armR=(112 if w < 1.2 else 60, 10), look=(1, -.3), mouth='talk' if int(t * 6) % 2 and w < 1.2 else 'smile')
# ---------- bet two ----------
def s_nine(c, t, u, d):
    space(c, t, NIGHT); n = since('two1', 'nine') + .1; y0 = 640; line(c, [(-20, y0), (W + 20, y0)], 10, MUST); m = clamp((n + .2) / 1.6) * 9; [(disc(c, 170 + 175 * i, y0, 24, CREAM if i <= m else DUSK, 11, sh=.5), ink(c, str(1974 + i), 170 + 175 * i, y0 + 90, 54, CREAM if i <= m else shade(DUSK, -.3))) for i in range(10)]; skylab(c, 170 + 175 * m, y0 - 210 - 30 * math.sin(m * .7), .34, t, .02 * math.sin(t * 2)); k = popin('two1', '1983', .3)
    if k: label(c, '1983', 1690, 260, 130 * min(1.05, k), MUST, NAVY, .04, sh=1.2)
    hourglass(c, 960, 200, .75, clamp(m / 9 * .5)); chapter(c, t, 2, 'UNTIL 1983')
def s_bet2(c, t, u, d): shop(c, t); board(c, 1200, 460, .98, (1, t / .8, 0, 0, 0), hot=1); bookie(c, 330, 1020, 800, armR=(100, 10), look=(1, -.2), mouth='smile')
def s_air(c, t, u, d):
    space(c, t, rgb('2A3A6E')); globe(c, 860, t * 2.4); k = since('two2', 'little') > -.1; skylab(c, 1040, 460, .86, t, -.03); r = random.Random(4)
    for i in range(26):
        y, v, p = r.uniform(120, 760), r.uniform(320, 520), r.uniform(0, 2400); x = 2100 - (p + t * v) % 2400; q = .85 if k else .15; dot(c, x, y, 9, rgb('BFE6EE'), q); line(c, [(x + 16, y), (x + 70, y)], 3, rgb('BFE6EE'), q * .5)
    a = since('two2', 'slows'); (arrow(c, 420, 420, 210 + 10 * math.sin(t * 9), 90, RUST, math.pi) if a > -.05 else None); (label(c, 'ALMOST NOTHING', 420, 260, 60 * min(1.05, popin('two2', 'almost', .3)), CREAM, NAVY, -.03) if since('two2', 'almost') > -.05 else None)
def sunface(c, x, y, r, t=0, open_=0.0, look=(0, 0), spots=0, mood='flat', col=MUST):
    for i in range(18): a = math.pi * 2 * i / 18 + t * .12; q = r * (1.28 + .10 * math.sin(t * 4 + i * 2)); cut(c, [(x + math.cos(a - .10) * r * 1.02, y + math.sin(a - .10) * r * 1.02), (x + math.cos(a) * q, y + math.sin(a) * q), (x + math.cos(a + .10) * r * 1.02, y + math.sin(a + .10) * r * 1.02)], RUST if i % 2 else rgb('F08A2C'), sh=.6, sd=i)
    disc(c, x, y, r, col, 40, sh=1.2); R = random.Random(8)
    for i in range(int(spots)): a, d = R.uniform(0, 6.3), R.uniform(.62, .84) if i % 2 else R.uniform(.60, .86); disc(c, x + math.cos(a) * d * r, y + math.sin(a) * d * r, r * R.uniform(.05, .10), EARTH2, 9, sh=0, ry=r * .06)
    if open_ is not None:
        for s in (-1, 1):
            ex, ey = x + s * r * .30, y - r * .10
            if open_ > .05: disc(c, ex, ey, r * .17, WHITE, 18, sh=.3, ry=r * .17 * min(1, open_)); dot(c, ex + look[0] * r * .08, ey + look[1] * r * .08, r * .08 * min(1, open_), INKY); line(c, [(ex - r * .16, ey - r * (.26 - .05 * s)), (ex + r * .16, ey - r * (.26 + .05 * s))], r * .05, EARTH2)
            else: c.new_path(); c.arc(ex, ey - r * .06, r * .15, .4, math.pi - .4); c.set_source_rgb(*EARTH2); c.set_line_width(r * .04); c.stroke()
        line(c, [(x - r * .16, y + r * .34), (x + r * .16, y + r * .34)] if mood == 'flat' else [(x - r * .2, y + r * .30), (x, y + r * .38), (x + r * .2, y + r * .30)], r * .05, EARTH2)
def s_swell(c, t, u, d):
    space(c, t, rgb('2A3A6E')); k = ease((since('two3', 'swells') + .3) / 1.3); sunface(c, 280, 220, 130, t, None, spots=5); globe(c, 880, t * 2, air=.05 + 1.9 * k); y = 330; skylab(c, 1130, y + 26 * k + 6 * k * math.sin(t * 17), .72, t, -.03 + .02 * k * math.sin(t * 13)); a = since('two3', 'through')
    if a > -.1: [line(c, [(1600 - (t * 900 + i * 260) % 1500, 200 + 47 * i), (1700 - (t * 900 + i * 260) % 1500, 200 + 47 * i)], 6, CREAM, .7) for i in range(8)]
def s_spots(c, t, u, d):
    sheet(c, rgb('C9DAD0'), 'grid'); slab(c, 760, 90, 1800, 830, CREAM, sh=1.3, sd=3); w = t * .55; n = 20; h = lambda i: 120 + 210 * (.5 - .5 * math.cos(i / 9 * 2 * math.pi)); line(c, [(820, 760), (1750, 760)], 6, NAVY); [box(c, 850 + 44 * i, 760 - (h(i) if i < 14 else h(i) * 1.0) * .5 * min(1, max(.02, w * 2 - i * .05)), 30, max(2, (h(i)) * min(1, max(.02, w * 2 - i * .05))), rgb('E9B23C'), sh=.3) for i in range(14)]; g = since('two4', 'big')
    [box(c, 1466 + 44 * i, 760 - .5 * max(3, min(1, max(0, (g + .5) / .5 - .1 * i)) * (180 + 120 * i)), 34, max(3, min(1, max(0, (g + .5) / .5 - .1 * i)) * (180 + 120 * i)), RED, sh=.6) for i in range(4)]; ink(c, 'SUNSPOTS', 1000, 210, 92, NAVY); hl, hr = who(c, 'sunman', 400, 1030, 830, armR=(104, 14), look=(1, -.2), brow=-.8, mouth='talk' if int(t * 7) % 2 else 'flat'); strip(c, hr[0], hr[1], hr[0] + 230, hr[1] - 90, 12, WOOD, 6, sh=.6)
    q = popin('two4', '1977', .3); (label(c, '1977', 1220, 330, 84 * min(1.05, q), MUST, NAVY, -.03) if q and g < -.4 else None)
def s_schedule(c, t, u, d):
    sheet(c, SKY, 'dots'); sunface(c, 1560, 230, 250, t, None, spots=9, col=rgb('FFC23A')); light(c, 1560, 230, 900, RUST, .35); q = ease(t / d * 1.1 - .1); cut(c, [(330, 160), (1240, 140), (1240, 860), (340, 850)], CREAM, sh=1.5, sd=4); ink(c, 'NASA’S SCHEDULE', 760, 280, 90, NAVY); line(c, [(420, 320), (1080, 320)], 5, NAVY)
    for i, (a, b) in enumerate((('SHUTTLE', '1979'), ('SKYLAB', '1983'))): ink(c, a, 430, 490 + 150 * i, 92, BROWN, 'l'); ink(c, b, 1000, 490 + 150 * i, 92, TEAL, 'r')
    [cut(c, [(1236 - 30 * q * (.6 + .4 * math.sin(k_ * 2)), 170 + 76 * k_), (1262, 160 + 76 * k_), (1262, 252 + 76 * k_), (1230 - 60 * q * (.6 + .4 * math.cos(k_ * 3)), 214 + 76 * k_)], rgb('5A3A24'), sh=0, sd=k_) for k_ in range(9)]; [flame(c, 1226, 260 + 110 * k_, .30 * q + .02, 1.7, t + k_, .5) for k_ in range(5)] if q > .1 else None
def s_pile(c, t, u, d):
    sheet(c, rgb('C9DAD0'), 'grid'); slab(c, -60, 880, W + 60, H + 60, WOOD, sh=1, sd=2); [paperpile(c, 1000 + 250 * i, 880, (22, 40, 27)[i], 260, i) for i in range(3)]; k = out_back(ramp(t, .15, .45), 2); who(c, 'sunman', 470, 1080, 860, armR=(92, 20), look=(.8, .1), mouth='talk' if int(t * 8) % 2 else 'flat', brow=-1)
    if t > .16: label(c, 'TROUBLE', 1250, 260 - 60, 130 * min(1.06, k), RED, CREAM, -.05, sh=1.3)
def s_look(c, t, u, d):
    space(c, t, NIGHT); o = ease((since('two6', 'looked') + .05) / .35); sunface(c, 1400, 440, 330, t, o, (-1, .1), 7); skylab(c, 500, 560, .72, t, -.05); r = since('two6', 'look') ; [line(c, [(395 + 20 * math.cos(a), 420), (1060, 380 + 60 * q)], 4, LAMP, .5, [16, 16]) for a, q in ((0, -1), (1, 1))] if r > -.2 and o < .1 else None
def s_lost2(c, t, u, d): shop(c, t); k = since('two7', 'lost') + .06; board(c, 1200, 460, .98, (1, 1, 0, 0, 0), (None, 'LOST', None, None, None), (0, out_back(k / .22, 2) if k > 0 else 0, 0, 0, 0), hot=1); bookie(c, 330, 1020, 800, armR=((110, 20) if 0 < k < .3 else (40, 30)), look=(.6, .2), mouth='frown', brow=-.7)
SHOTS_a = [(0, s_ticket), (A('open1', 'offence') - .15, s_offence), (S0('open2') - .1, s_litter), (S0('open3') - .1, s_joke), (A('open3', 'come') - .15, s_night), (S0('open4') - .1, s_nobody), (S0('open5') - .1, s_shop0), (A('open5', 'as') - .1, s_slips), (S1('open5') + .35, s_title),
 (S0('one1') - .4, s_meet), (A('one1', 'went') - .15, s_launch), (S0('one2') - .1, s_63), (A('one2', 'isnt') - .3, s_notbet), (S0('one3') - .1, s_shield), (A('one3', 'inside') - .15, s_hot), (S0('one4') - .1, s_parasol), (A('one4', 'then') - .3, s_wing), (S0('one5') - .1, s_lived), (A('one5', 'february') - .15, s_hatch), (S0('one6') - .1, s_empty), (A('one6', 'years') - .15, s_asked), (S0('one7') - .1, s_bet1),
 (S0('two1') - .4, s_nine), (A('two1', 'thats') - .1, s_bet2), (S0('two2') - .1, s_air), (S0('two3') - .1, s_swell), (S0('two4') - .1, s_spots), (A('two4', 'if') - .1, s_schedule), (S0('sun1') - .1, s_pile), (S0('two6') - .1, s_look), (S0('two7') - .1, s_lost2)]
SLIDES_a = dict(s_meet=(-1, 0), s_nine=(-1, 0), s_bet1=(0, 1), s_lived=(1, 0), s_joke=(0, -1))
