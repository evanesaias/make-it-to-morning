"""DL06, part e: motion 6 (whose fault), motion 7 (what was learned), and the other half of the question."""
from ddl06_base import *
from ddl06_a import experts, mcard
def office(c, wall=rgb('C9A87A')): sheet(c, wall, 'lines'); slab(c, -60, 830, W + 60, H + 60, WOOD2, sh=1, sd=1); slab(c, 1120, 190, 1520, 834, WOOD3, sh=1.1, sd=2); slab(c, 1150, 220, 1490, 834, WOOD, sh=.3, sd=3); label(c, 'THE KATY', 1320, 330, 60, CREAM, NAVY, sh=.4, pad=16)
def s_sack(c, t, u, d):
    """Out of the door, with a box."""
    office(c); q = ease(ramp(t, .2, 1.8)); x = lerp(1320, 560, q); man(c, 'crush', x, 960, 660, look=(-.7, .2), mouth='frown', brow=-1, armL=(34, -72), armR=(34, -72), walk=.6 * sin(t * 7) * (q < .98)); box(c, x, 720, 210, 140, KRAFT, sh=1, sd=2); stetson(c, x, 720, 70, WHITE); disc(c, 1452, 560, 14, MUST, 10, sh=.4); tag(c, 'OUT', 1320, 500, 130, CREAM, RED2, -.05, popin('six1', 'sacked'))
def s_papers(c, t, u, d):
    sheet(c, rgb('7B5A3C'), 'lines'); [paperpage(c, x, y, 560, 660, ttl, r, popin('six2', None, .3, lead=-.18 * i), 9, i + 2, pic=(lambda c: [loco(c, -e * 40, 40, .10, k, 0, 0, left=e < 0, smoke=0, tender=False, num=False) for k, e in (('g', 1), ('r', -1))]) if i % 2 else None) for i, (x, y, ttl, r) in enumerate(((360, 420, 'THE KATY', -.08), (960, 500, 'THE KATY!', .03), (1560, 430, 'THE KATY!!', .07), (660, 560, 'KATY', .06), (1290, 560, 'K A T Y', -.05)))]
def s_back(c, t, u, d):
    office(c); q = ease(ramp(t, .1, 1.5)); x = lerp(300, 1320, q); man(c, 'crush', x, 960, 660, hat=WHITE, look=(.7, 0), mouth='grin', armL=(34, -72), armR=(34, -72), walk=.6 * sin(t * 7) * (q < .98)); box(c, x, 720, 210, 140, KRAFT, sh=1, sd=2); disc(c, 1452, 560, 14, MUST, 10, sh=.4); tag(c, 'THE NEXT DAY', 520, 210, 110, CREAM, NAVY, -.02, popin('six2', 'next')); tag(c, 'IN', 1690, 420, 150, CREAM, GREEN2, .05, popin('six2', 'job'))
def s_years(c, t, u, d):
    sheet(c, SAGE2, 'lines'); slab(c, -60, 760, W + 60, H + 60, WOOD, sh=1.2, sd=1); a = clamp((since('six3', 'he')) / max(.1, A('six3', '1940') - S0('six3') + .2)); y = int(lerp(1896, 1940, a)); hc = mix(rgb('5A3A22'), rgb('EDEAE2'), a); man(c, 'crush', 640, 1130, 900, haircol=hc, glasses=a > .55, mouth='smile', armL=(30, 60), armR=(40, 50), coat=mix(MUST, rgb('A98A5C'), a)); slab(c, -60, 800, W + 60, H + 60, WOOD, sh=1.2, sd=4); box(c, 1360, 420, 520, 480, CREAM, .02, sh=1.4, sd=2); box(c, 1360, 220, 520, 110, RED, .02, sh=.4, sd=3); ink(c, str(y), 1360, 530, 210, NAVY); [box(c, 330 + 8 * sin(i * 3), 790 - 16 * i, 190, 14, (CREAM, LEMON, ROSE)[i % 3], .02 * sin(i * 5), sh=.4, sd=i) for i in range(int(2 + a * 13))]; tag(c, '44 YEARS', 1360, 730, 100, LEMON, RED2, -.02, popin('six3', 'forty'))
def s_never(c, t, u, d):
    sheet(c, TEAL); slab(c, -60, 720, W + 60, H + 60, WOOD, sh=1.2, sd=1); man(c, 'crush', 960, 1130, 940, haircol=rgb('EDEAE2'), glasses=True, coat=rgb('A98A5C'), mouth='flat', look=(.8 * sin(t * 2.4), .6), armL=(64, 24), armR=(64, 24)); slab(c, -60, 760, W + 60, H + 60, WOOD, sh=1.2, sd=4); rail(c, 860, 200, 1720, .8); [loco(c, 960 - e * 530, 860, .5, k, 0, t, left=e < 0, smoke=0) for k, e in (('g', 1), ('r', -1))]
def s_pay(c, t, u, d):
    room(c, SAND); man(c, 'deane', 600, 1160, 860, look=(.5, 0), mouth='smile', armR=(70, 30)); patch(c, 600, 1160 - .79 * 860, 101); k = popin('six4', 'ten', lead=.1); tag(c, '$10,000', 1300, 330, 170, CREAM, GREEN2, -.03, k); k = popin('six4', 'free', lead=.1)
    if k > .02:
        with At(c, 1300, 650, min(1.1, k), .03): cut(c, [(-340, -110), (340, -110), (340, -30), (316, 0), (340, 30), (340, 110), (-340, 110), (-340, 30), (-316, 0), (-340, -30)], LEMON, sh=1.2, sd=3); ink(c, 'FREE PASS', 0, 10, 110, RED2); ink(c, 'FOR LIFE', 0, 82, 60, NAVY)
def patch(c, x, y, r): line(c, [(x - r * 1.0, y - r * .55), (x + r * .95, y - r * .25)], r * .10, INKY); disc(c, x - r * .36, y - r * .04, r * .30, INKY, 10, sh=.3)
def s_season(c, t, u, d):
    """A quiet garden, and a boiler that comes over the fence."""
    sky(c, 'day', t); ridge(c, 640, SAGE, 14, 900, 1, sd=2); [slab(c, 60 * i - 26, 560, 60 * i + 26, 850, WHITE, sh=.5, sd=i % 6) for i in range(33) if not (17 <= i <= 21 and since('six4', 'thrown') + .25 > .45)]; slab(c, -60, 840, W + 60, H + 60, rgb('8FB07A'), sh=.8, sd=1); a = since('six4', 'thrown') + .25; q = clamp(a / .55); x, y = lerp(2100, 1150, q), lerp(200, 800, q ** 2)
    if a > 0:
        with At(c, x, y, .72, -1.9 * (1 - q) + .35): boiler(c, 0, 0, 1, t, .9)
        [disc(c, 1150 + e * (120 + 160 * min(1, (a - .55) * 2)), 850, 60, SAND, 12, sh=.4, sd=i) for i, e in enumerate((-1, 1))] if .55 < a < 1.2 else None
    man(c, 'eng2', 520, 980, 660, look=(.8, -.1), mouth='flat', armL=(20, 20), armR=(70, 60), brow=.2); k = 1; tag(c, 'SEASON TICKET?', 520, 200, 96, CREAM, NAVY, -.02, popin('six4', 'season', lead=.1))
def s_joplin(c, t, u, d):
    sheet(c, rgb('7E4A3E'), 'dots'); slab(c, -60, 860, W + 60, H + 60, WOOD3, sh=1, sd=1); slab(c, 1010, 330, 1560, 900, rgb('4A2A1C'), sh=1.4, sd=2); slab(c, 1040, 370, 1530, 560, rgb('5E3726'), sh=-.3, sd=3); slab(c, 900, 600, 1090, 650, WHITE, sh=.8, sd=4); [slab(c, 900, 604 + 11 * i, 960, 610 + 11 * i, INKY, sh=0, edge=0, sd=5) for i in range(4)]; slab(c, 880, 650, 1110, 690, rgb('4A2A1C'), sh=.8, sd=6); box(c, 940, 480, 160, 210, CREAM, -.06, sh=.8); [line(c, [(880, 410 + 40 * i), (1000, 402 + 40 * i)], 4, NAVY) for i in range(4)]; slab(c, 520, 800, 760, 830, RED2, sh=.8, sd=7); [strip(c, a, 830, a, 960, 20, WOOD, sh=.4) for a in (550, 730)]
    j = 14 * sin(t * 9); man(c, 'jop', 640, 1060, 780, look=(.8, .3), mouth='smile', armR=(70 + j * .4, 14), armL=(-56 + j * .3, -10)); tag(c, 'SCOTT JOPLIN', 640, 180, 110, CREAM, NAVY, -.02, popin('six5', 'joplin'))
    [note(c, 1180 + 130 * i, 250 - 40 * ((t * .7 + i * .3) % 1) * 2 - 20 * (i % 2), .9, MUST) for i in range(4)]
def note(c, x, y, s, col): disc(c, x, y, 22 * s, col, 10, ry=17 * s, sh=.5); strip(c, x + 18 * s, y, x + 18 * s, y - 96 * s, 8 * s, col, sh=.4); cut(c, [(x + 16 * s, y - 98 * s), (x + 56 * s, y - 66 * s), (x + 50 * s, y - 40 * s), (x + 16 * s, y - 70 * s)], col, sh=.3, sd=1)
def s_notes(c, t, u, d):
    """The printed music tells you what you hear."""
    sheet(c, rgb('5B3A33')); box(c, 960, 480, 1560, 830, rgb('F6ECD2'), 0, sh=1.5, sd=2); W3 = [('WHISTLING FOR THE CROSSING', 'whistling', 240), ('NOISE OF THE TRAINS', 'noise', 490), ('THE COLLISION', 'collision', 740)]
    for i, (s, w, y) in enumerate(W3):
        [line(c, [(250, y - 60 + 18 * j), (1670, y - 60 + 18 * j)], 3, INKY, .7) for j in range(5)]; g = random.Random(i + 3); on_ = since('six5', w) > -.12
        if i < 2: [(disc(c, 330 + 86 * j, y - 24 + 9 * g.randrange(-3, 4), 13, INKY, 9, ry=10, sh=.2), line(c, [(342 + 86 * j, y - 24), (342 + 86 * j, y - 92)], 5, INKY)) for j in range(16)]
        elif on_: [disc(c, 960 + 20 * (j % 2), y - 78 + 13 * j, 20, RED2, 9, ry=14, sh=.3) for j in range(9)]
        tag(c, s, 960, y + 66, 62, RED if on_ else CREAM, CREAM if on_ else NAVY, 0, 1)
def s_dedic(c, t, u, d): sheet(c, rgb('5B3A33')); box(c, 960, 480, 900, 810, rgb('E9B44C'), -.02, sh=1.6, sd=3); [box(c, 960, 480, a, b, col, -.02, sh=0, edge=0) for a, b, col in ((850, 760, RED2), (830, 740, rgb('F6ECD2')))]; c.save(); c.translate(960, 480); c.rotate(-.02); ink(c, 'GREAT CRUSH', 0, -170, 130, RED2); ink(c, 'COLLISION MARCH', 0, -40, 100, NAVY); [loco(c, -e * 172, 160, .36, k, 0, t, left=e < 0, smoke=0, tender=False, num=False) for k, e in (('g', 1), ('r', -1))]; ink(c, 'DEDICATED TO THE RAILWAY', 0, 270, 58, NAVY) if since('six5', 'dedicated') > -.1 else None; c.restore()
# ---- motion 7 ----
def s_73(c, t, u, d):
    valley(c, t, 'day', 800, .5, clouds=False, front=True); a = since('sev2', 'one'); 
    if a < -.1: q = (t * .8) % 1.5; f = q - .7; [loco(c, 960 - e * (240 + max(0, -f) * 1100), 800, .55, k, f * 9, t, left=e < 0, cars=2, smoke=.7, v=.5, num=False, plain=((BLUE, CREAM), (PLUM, LEMON))[e < 0]) for k, e in (('g', 1), ('r', -1))]; steam(c, 960, 700, 170 * out_cubic(f / .3), t, 14) if f > 0 else None; tag(c, 'UNTIL THE 1930s', 960, 180, 110, CREAM, NAVY, -.02, popin('sev2', 'until'))
    else:
        dim(c, .35, CREAM); n = int(clamp((a + .1) / 1.9) * 73); [((lambda x, y: (slab(c, x - 52, y - 20, x - 6, y + 20, (GREEN, BLUE, TEAL)[i % 3], sh=.5, sd=i % 5), slab(c, x + 6, y - 20, x + 52, y + 20, (RED, PLUM, RUST)[i % 3], sh=.5, sd=i % 4), disc(c, x, y, 17, WHITE, 8, sh=.3)))(140 + 126 * (i % 14), 330 + 88 * (i // 14))) for i in range(n)]; tag(c, str(max(1, n)), 960, 170, 190, CREAM, RED2, .02, 1)
def s_wrong(c, t, u, d): room(c, SAGE); a = since('sev3', 'but'); experts(c, t, mouth='frown'); table(c, 700); tag(c, 'THE EXPERTS WERE WRONG', 960, 180, 110, CREAM, NAVY, -.01, popin('sev3', 'experts') * (1 if a < 0 else 1)); tag(c, '?', 1650, 175, 150, RED, CREAM, .1, popin('sev3', 'quite'))
def s_one(c, t, u, d):
    room(c, SAGE); [man(c, n, x, 1230, 900, look=(e * .8, 0), legless=True) for n, x, e in (('boss', 330, 1), ('eng', 600, 1), ('eng3', 1330, -1), ('eng2', 1600, -1))]; dim(c, .45); light(c, 960, 520, 560, LEMON, .55); man(c, 'hanr', 960, 1250, 1050, brow=.4, **FOLD)
def s_shed(c, t, u, d):
    sheet(c, rgb('6E6054')); [slab(c, 60 + 230 * i, 0, 80 + 230 * i, 800, rgb('584C42'), sh=.5, sd=i) for i in range(9)]; slab(c, -60, 820, W + 60, H + 60, rgb('8D7A60'), sh=1, sd=4); loco(c, 1150, 830, 1.5, 'g', 0, t, smoke=0, num=False); a = 14 * sin(t * 7); man(c, 'hanr', 560, 1000, 740, look=(.7, 0), armR=(86 + a, 10), mouth='flat'); box(c, 560 + 290, 520 - 3 * a, 100, 70, CREAM, .1 * sin(t * 7), sh=.6)
def s_asked(c, t, u, d):
    room(c, SAGE2); a = since('sev4', 'tell'); man(c, 'crush', 560, 1130, 860, hat=WHITE, look=(.8, 0), mouth=talkm(t, 'flat', a < -.4), armR=(60, 60)); man(c, 'hanr', 1360, 1130, 860, look=(-.8, 0), mouth=talkm(t, 'flat', a > -.3), brow=.3, armL=(56, 60)); tag(c, 'WILL THEY BURST?', 560, 190, 76, CREAM, NAVY, -.02, popin('sev4', 'ask')); tag(c, 'YES.', 1360, 190, 120, CREAM, RED2, .02, popin('sev4', 'tell'))
def s_counted(c, t, u, d):
    sheet(c, rgb('27392F')); slab(c, 70, 70, 1850, 880, WOOD2, sh=1, sd=1); slab(c, 110, 110, 1810, 840, rgb('2B3F34'), sh=-.4, sd=2); ink(c, 'FINE', 560, 270, 130, CREAM); ink(c, 'BURST', 1420, 270, 130, CREAM); line(c, [(960, 160), (960, 790)], 8, CREAM); a = since('sev4', 'counted') + .5; n = int(clamp(a / .7) * 15)
    for i in range(n): g, k = i // 5, i % 5; x = 250 + 230 * g; line(c, [(x + 36 * k, 400), (x + 36 * k, 620)], 12, CREAM) if k < 4 else line(c, [(x - 24, 580), (x + 134, 440)], 12, CREAM)
    line(c, [(1420, 400), (1420, 620)], 12, LEMON) if a > .75 else None
def s_mist(c, t, u, d): vote_mist(c, t)
def vote_mist(c, t):
    room(c, SAGE); [arm(c, 130 + 166 * i, 560 + 60 * sin(i * 2.1) + 6 * sin(t * 3 + i), .92, 1, i, rot=.05 * sin(i * 1.7 + t)) for i in range(11)]; tag(c, 'THEY ASKED EVERYBODY', 960, 190, 110, CREAM, NAVY, -.01, popin('sev5', 'everybody'))
def s_outvote(c, t, u, d):
    room(c, PLUM); boiler(c, 960, 716, 1.0, t, .9, .7); [man(c, n, x, 1040, 720, legless=True, look=(e * .8, 0), mouth='flat', **(dict(armR=(160, 6)) if e > 0 else dict(armL=(160, 6)))) for n, x, e in (('eng', 330, 1), ('boss', 610, 1), ('eng2', 1310, -1), ('eng3', 1590, -1))]; table(c, 700, RED2); tag(c, 'BOILER', 960, 806, 74, CREAM, NAVY); 
def s_nomeet(c, t, u, d): valley(c, t, 'late', 860, 0, track=False); boiler(c, 960, 880, 1.35, t, .95, .5); 
# ---- the other half ----
def s_search(c, t, u, d):
    sheet(c, rgb('3F4F5C')); [(slab(c, 90 + 300 * i, 90 + 190 * j, 360 + 300 * i, 260 + 190 * j, rgb('8A6A48'), sh=.7, sd=i + j), slab(c, 150 + 300 * i, 120 + 190 * j, 300 + 300 * i, 170 + 190 * j, CREAM, sh=.3, sd=i), disc(c, 225 + 300 * i, 212 + 190 * j, 13, MUST, 9, sh=.4)) for i in range(6) for j in range(4)]; q = ease(ramp(t, .4, 1.0)); slab(c, 690, 280, 960, 450 + 60 * q, rgb('A98458'), sh=1.6, sd=3); [box(c, 740 + 34 * i, 300 - 40 * q + 8 * (i % 2), 150, 190 * q + 10, (CREAM, LEMON, ROSE)[i % 3], .05 * sin(i * 3), sh=.5, sd=i) for i in range(5)] if q > .05 else None; slab(c, 684, 330, 966, 520, rgb('A98458'), sh=.8, sd=4); tag(c, 'H', 825, 420, 90, CREAM, NAVY, 0, 1); k = popin('end1', 'hanrahan'); tag(c, 'HANRAHAN?', 1330, 560, 130, CREAM, RED2, -.03, k)
def s_trim(c, t, u, d):
    sheet(c, rgb('E8D9B4'), 'grid'); loco(c, 860, 640, 1.25, 'g', 0, t, smoke=0, num=True); Z = [('GREEN', (820, 420), (430, 200), GREEN, .1), ('RED TRIM', (1050, 410), (1130, 170), RED, .45), ('RED WHEELS', (900, 560), (1500, 760), RED, .8)]
    for s, a, b, col, w in Z:
        k = ease((t - w) / .3); (line(c, [b, (lerp(b[0], a[0], k), lerp(b[1], a[1], k))], 7, NAVY), tag(c, s, *b, 90, CREAM, shade(col, .25), 0, k)) if k > .05 else None
def s_foot(c, t, u, d):
    sky(c, 'day', t); slab(c, -60, 560, W + 60, 700, WOOD, sh=1.3, sd=3, tex='lines'); [strip(c, a, 690, a, 900, 26, WOOD3, sh=.5) for a in range(120, 1900, 240)]; q = ease(ramp(t, .2, 1.6)); slab(c, 80, 470, lerp(100, 1840, q), 530, LEMON, sh=.8, sd=4); [line(c, [(80 + 44 * i, 474), (80 + 44 * i, 500 + 14 * (i % 5 == 0))], 4, BROWN) for i in range(41) if 80 + 44 * i < lerp(100, 1840, q)]; tag(c, '2,100 FEET', 960, 250, 160, CREAM, NAVY, -.01, popin('end1', 'foot')); ridge(c, 880, GRASS, 8, 800, 1, sd=5)
def s_surname(c, t, u, d):
    sheet(c, rgb('3B3F55')); light(c, 960, 460, 760, LEMON, .30); q = popin('end1', 'one', lead=.1); box(c, 960, 470, 860, 420, CREAM, -.02, sh=1.5, sd=2); c.save(); c.translate(960, 470); c.rotate(-.02); line(c, [(-350, 110), (350, 110)], 5, shade(CREAM, .3)); ink(c, 'FIRST NAME:  ?', -350, -90, 64, shade(CREAM, .45), 'l'); ink(c, 'HANRAHAN', 0, 90, 170 * min(1, max(.02, q)), RED2) if q > .05 else None; c.restore(); tag(c, '1983', 1500, 740, 90, LEMON, NAVY, .04, popin('end1', '1983'))
def shape(c, x, y, s, col): q = s / 1000; cut(c, [(x - 138 * q, y), (x - 138 * q, y - 600 * q), (x - 104 * q, y - 662 * q), (x + 104 * q, y - 662 * q), (x + 138 * q, y - 600 * q), (x + 138 * q, y)], col, sh=.8, sd=1); disc(c, x, y - 790 * q, 112 * q, col, 14, sh=.8); cut(c, [(x - 118 * q, y - 850 * q), (x - 100 * q, y - 900 * q), (x + 80 * q, y - 916 * q), (x + 146 * q, y - 850 * q)], col, sh=.4, sd=2)
def s_who(c, t, u, d):
    sheet(c, SAGE2); [shape(c, 230 + 292 * i, 1000, 760 + 24 * sin(i * 2.7), shade(SAGE2, .30)) for i in range(6) if i != 3]; shape(c, 230 + 292 * 3, 1010, 800, IRON); k = popin('end2', 'who', lead=.1); letters_(c, '?', 230 + 292 * 3, 378, 200, LEMON, k)
def s_usually(c, t, u, d):
    """There usually is one: other rooms, other years."""
    Z = [(TEAL, ('press', 'lady', 'eng4'), 'fit'), (RUST, ('boss', 'eng2', 'lady2'), 'man2'), (SAGE, ('cop', 'eng3', 'bro2'), 'old')]; k = min(2, int(t / max(.01, d / 3))); 
    for i, (col, yes, no) in enumerate(Z):
        x = 40 + 615 * i
        with Clip(c, x, 0, x + 612, H): slab(c, x - 10, -20, x + 640, H + 60, col, sh=0, sd=i); [man(c, n, x + 110 + 130 * j, 1010 + 10 * j, 560, mouth='smile', armL=(168, 4)) for j, n in enumerate(yes)]; o = dict(**FOLD); man(c, no, x + 505, 1050, 600, brow=.4, **o)
        slab(c, x + 604, -20, x + 624, H + 60, IRON, sh=.8, sd=i)
def s_room(c, t, u, d):
    room(c, SKY2); a = since('end3', 'hand') + .3
    for i in range(11): g = random.Random(i + 40); k = out_back((a - g.uniform(0, .5)) / .34, 1.2) if a - g.uniform(0, .5) > 0 else 0; arm(c, 130 + 166 * i, 560 + 60 * sin(i * 2.1) + 6 * sin(t * 3 + i), .92, max(0, k), i + 2, sleeve=(TEAL, WHITE, ROSE, NAVY, LEMON, RUST, SAGE2, PLUM, CREAM, BLUE, RED)[i], rot=.05 * sin(i * 1.7 + t))
    tag(c, 'ALL THOSE IN FAVOUR', 960, 190, 110, CREAM, NAVY, -.01, popin('end3', 'all'))
def s_half(c, t, u, d):
    sheet(c, NAVY, 'grid'); box(c, 960, 480, 1360, 480, CREAM, -.01, sh=1.5, sd=2); q = ease((since('end3', 'other') + .15) / .5); ink(c, 'IN FAVOUR', 610, 520, 150, NAVY); line(c, [(960, 270), (960, 690)], 6, NAVY, 1, [20, 18]); ink(c, 'AGAINST', 1320, 520, 150, RED2)
    if q < 1:
        with At(c, 1300, 480 - 0, 1, .35 * q): c.translate(500 * q, -900 * q); box(c, 0, 0, 660, 470, shade(CREAM, .12), sh=1.2, sd=3)
def s_against(c, t, u, d):
    """The other half of the question. First nobody. Then one."""
    room(c, SAGE); a = NOW[0] - S1('end4')
    for x, t0, i, sl, sk in ((960, 1.7, 0, rgb('4F6272'), SKINS[4]), (430, 3.0, 3, BLUE, SKINS[0]), (1480, 3.45, 5, RED, SKINS[2]), (1200, 3.8, 1, LEMON, SKINS[1]), (690, 4.05, 2, WHITE, SKINS[3])): k = max(0, out_back((a - t0) / .55, .9)) if a > t0 else 0; arm(c, x, 610 + 40 * sin(x) + 5 * sin(t * 3 + i), .98, k, i, sleeve=sl, skin=sk, rot=.03 * sin(t * 1.7 + i))
    tag(c, 'ALL THOSE AGAINST?', 960, 200, 140, CREAM, RED2, -.01, popin('end4', 'all'))
SHOTS_e = [(S0('six1') - .3, mcard(6, 'six1', 'fault')), (A('six1', 'the') - .1, s_sack), (S0('six2') - .06, s_papers), (A('six2', 'and', 2) - .1, s_back), (S0('six3') - .06, s_years), (A('six3', 'and') - .06, s_never), (S0('six4') - .06, s_pay), (A('six4', 'if') - .1, s_season), (S0('six5') - .06, s_joplin), (A('six5', 'its') - .06, s_notes), (A('six5', 'he') - .1, s_dedic),
 (S0('sev1') - .3, mcard(7, 'sev1', 'learned')), (S0('sev2') - .06, s_73), (S0('sev3') - .06, s_wrong), (A('sev3', 'one') - .15, s_one), (S0('sev4') - .06, s_shed), (A('sev4', 'and') - .06, s_asked), (A('sev4', 'and', 3) - .15, s_counted), (S0('sev5') - .06, s_mist), (A('sev5', 'but') - .06, s_outvote), (A('sev5', 'it') - .15, s_nomeet),
 (S0('end1') - .3, s_search), (A('end1', 'we') - .06, s_trim), (A('end1', 'we', 2) - .06, s_foot), (A('end1', 'but') - .06, s_surname), (S0('end2') - .06, s_who), (A('end2', 'there', 2) - .06, s_usually), (S0('end3') - .06, s_room), (A('end3', 'do') - .06, s_half), (S0('end4') - .2, s_against)]
SLIDES_e = {'s_m6': (0, -1), 's_m7': (0, -1), 's_joplin': (1, 0), 's_search': (0, 1), 's_against': (0, -1)}
