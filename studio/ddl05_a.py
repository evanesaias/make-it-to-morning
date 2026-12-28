"""DL05, part a: the opening, and thirty two men on a line."""
from ddl05_base import *
def s_in(c, t, u, d):
    stadium(c, t, .3 + .7 * ramp(t, .6, 2)); label(c, 'ST. LOUIS, AUGUST 30, 1904', 960, 116, 60, CREAM, NAVY, -.01) if t > .4 else None; tape(c, 1420, 1760, 560, t, h=360); x = lerp(-60, 1240, u ** .9); puffs(c, x - 60, 905, .5, t, 5, col=CLAY); runner(c, 'lorz', x, 905, 560, t * 10.5, mouth='smile')
def s_break(c, t, u, d):
    sheet(c, rgb('BFD9D3')); slab(c, -60, 240, W + 60, 700, WOOD, sh=1, sd=1, tex='lines'); [crowd(c, 330 + 130 * j, 46, 13, t + j, 40 + j, jump=1, arms=True) for j in range(3)]; slab(c, -60, 740, W + 60, H + 60, CLAY, sh=1, sd=2); [line(c, [(-20, a), (W + 20, a)], 8, CREAM, .85) for a in (800, 900)]
    b = since('open1', 'tape') + .05; x = lerp(620, 1130, ease(ramp(t, 0, d))); tape(c, 380, 1560, 480, t, cut_=max(0, b), bow=max(0, x - 830) if b <= 0 else 0, w=34, at=1010); runner(c, 'lorz', x, 1000, 860, t * 9, lean=.05, mouth='grin', armsL=(2.5, .5), armsR=(-2.6, -.3)); confetti(c, max(0, b) * 1.6 + .6, 50) if b > 0 else None
def s_25(c, t, u, d):
    country(c, t, 260); puffs(c, 1100, 850, 1.3, t, 9, seed=3); k = popin('open2', 'twentyfive') if False else popin('open2', 'miles'); tag(c, '25 MILES', 470, 200, 110, CREAM, NAVY, -.04, k); tag(c, '90°', 1130, 200, 120, RED, CREAM, .04, popin('open2', 'ninety')); [runner(c, n, x + 20 * sin(t + i), 905, 520, t * 5.4 + i * 2, lean=.2, stride=.6, mouth='o', brow=-1, sweat=1, look=(.3, .5)) for i, (n, x) in enumerate((('r1', 480), ('newton', 830), ('r2', 1180)))]; puffs(c, 1500, 960, 1.5, t, 8, seed=6)
def s_wonder(c, t, u, d):
    sheet(c, TEAL); [strip(c, 960, 560, 960 + 1500 * cos(a), 560 + 1500 * sin(a), 20, shade(TEAL, -.14), 230, sh=0, edge=0) for a in [2 * pi * i / 12 + t * .15 for i in range(12)]]; man(c, 'lorz', 960, 1180, 1020, num=True, mouth='smile', armL=(40, 70), armR=(40, 70), coat=rgb('F0B53F'), look=(.3 * sin(t * 2), 0))
    for i, (x, y) in enumerate(((620, 300), (1320, 260), (1400, 620), (520, 620), (1180, 130))): r = 34 * abs(sin(t * 3 + i * 1.3)); cut(c, [(x, y - r * 1.8), (x + r * .4, y - r * .4), (x + r * 1.8, y), (x + r * .4, y + r * .4), (x, y + r * 1.8), (x - r * .4, y + r * .4), (x - r * 1.8, y), (x - r * .4, y - r * .4)], CREAM, sh=.4, sd=i) if r > 3 else None
def s_bycar(c, t, u, d): country(c, t, 700, 700); puffs(c, 520, 890, 1.6, t, 10, seed=2); auto(c, 1010, 890, 1.42, t, RED, ('lorz',), driver='gent', wave_='lorz', mouths=dict(lorz='grin'))
def s_carry(c, t, u, d): stadium(c, t, .15, sd=2); tape(c, 1330, 1680, 560, t, knots=1, h=360); carried(c, lerp(480, 880, u), 930, 640, t)
def s_fullof(c, t, u, d):
    sheet(c, rgb('D8B7A0'), 'dots'); table(c, 760); k = popin('open3', 'brandy'); q = popin('open3', 'poison'); 
    with At(c, 640, 860, 2.0 * min(1.06, max(.01, k))): bottle(c, 0, 0, 1)
    if q > .02:
        with At(c, 1260, 860, 2.0 * min(1.06, q)): bottle(c, 0, 0, 1, 'POISON', rgb('3E6B5E'))
def s_legs(c, t, u, d):
    sheet(c, rgb('BFD9D3')); slab(c, -60, 860, W + 60, H + 60, CLAY, sh=1, sd=2); line(c, [(-20, 930), (W + 20, 930)], 8, CREAM, .85); c.save(); c.translate(0, 330); runner(c, 'hicks', 960, 470, 1500, t * 10, lean=0, stride=.9, num=True); c.restore(); [strip(c, 960 + e * 330, -60, 960 + e * 420, 860, 170, (rgb('5A412C'), IRON)[e > 0], 130, sh=1) for e in (-1, 1)]; [cut(c, [(960 + e * 420 - 80, 900), (960 + e * 420 - 70, 830), (960 + e * 420 + 60, 830), (960 + e * 420 + 110, 900)], INKY, sh=.8) for e in (-1, 1)]
def s_third(c, t, u, d): stadium(c, t, 0, sd=3); tape(c, 1330, 1680, 560, t, knots=2, h=360); x = lerp(120, 1120, u); puffs(c, x - 60, 905, .4, t, 4, col=CLAY); runner(c, 'corey', x, 905, 580, t * 9.5, mouth='flat')
def s_hedrun(c, t, u, d): sheet(c, rgb('EBD9B4')); slab(c, -60, 880, W + 60, H + 60, DUST2, sh=1, sd=1); runner(c, 'corey', 960, 930, 800, t * 9, mouth='flat')
def s_title(c, t, u, d):
    sheet(c, CLAY, 'lines'); [line(c, [(-20, a), (W + 20, a)], 9, CREAM, .5) for a in (170, 830)]; k = out_back(ramp(t, .25, .65), 1.4)
    man(c, 'offi', 210, 1010, 640, hat=TEAL, armR=(96, 10), look=(.7, 0)); man(c, 'press', 1710, 1010, 640, hat=RED, armL=(96, 10), look=(-.7, 0), mouth='smile'); y = 610; tape(c, 380, 1540, y, t, knots=1 if since('open5', 'tie') < 0 else 2, posts=False, w=40)
    with At(c, 960, 380, max(.02, k), -.02): label(c, 'TOO MANY WINNERS', 0, 0, 165, CREAM, NAVY)
    tag(c, 'THE OLYMPIC MARATHON OF 1904', 960, 180, 64, MUST, NAVY, 0, popin('open5', 'finish'))
# ---- thirty two ----
def s_line(c, t, u, d):
    stadium(c, t, .1, sd=4); q = lerp(60, -260, u); [runner(c, n, q + 210 * i + (90 if j else 0), 800 + 120 * j, 470 + 40 * j, .5 + .06 * sin(t * 4 + i), lean=.24, stride=.5, look=(.8, 0)) for j in (0, 1) for i, n in enumerate(('r1', 'newton', 'r3', 'hicks', 'r2', 'garcia', 'corey', 'lorz', 'r4', 'r1', 'r3')[::1 if j else -1])]; bib(c, '32', 250, 220, 280, -.05, out_back(ramp(t, .5, .85), 2), t=t)
def s_postman(c, t, u, d): sheet(c, rgb('9CC4BE'), 'dots'); slab(c, -60, 900, W + 60, H + 60, STONE3, sh=1, sd=1); man(c, 'carv', 960, 1130, 940, mouth='smile', armR=(150, 20 + 16 * sin(t * 8)), armL=(20, 40)); strip(c, 850, 560, 1090, 800, 24, WOOD2, sh=.5); slab(c, 1040, 760, 1270, 940, WOOD, sh=1, sd=2); [slab(c, 1070 + 42 * i, 700 - 14 * (i % 2), 1150 + 42 * i, 790, CREAM, sh=.5, sd=i + 4) for i in range(3)]; slab(c, 1030, 770, 1280, 850, WOOD2, sh=.6, sd=3)
def s_actors(c, t, u, d):
    sheet(c, PLUM); slab(c, -60, 820, W + 60, H + 60, WOOD, sh=1, sd=1, tex='lines'); [cut(c, [(960 + e * 960, -40), (960 + e * 470, -40), (960 + e * 560, 400), (960 + e * 700, 840), (960 + e * 1000, 840)], RED, sh=1.4, sd=2 + e) for e in (-1, 1)]; cut(c, [(-40, -40), (W + 40, -40), (W + 40, 130), (1500, 190), (960, 140), (420, 190), (-40, 130)], shade(RED, .15), sh=1.2, sd=5); man(c, 'tau', 780, 900, 660, look=(.2, 0), armL=(30, 20), armR=(12, 6)); man(c, 'mash', 1140, 900, 630, look=(-.2, 0), armL=(12, 6), armR=(30, 20)); label(c, 'THE BOER WAR SHOW, TWICE DAILY', 960, 122, 62, MUST, NAVY)
def s_course(c, t, u, d):
    sheet(c, rgb('8FA58F'), 'dots'); p = course(c, 960, 490, 1.02, ramp(t, .4, d - .3), t); tag(c, '5 LAPS', 330, 800, 62, CREAM, NAVY, -.04, popin('sta2', 'laps')); tag(c, '7 HILLS', 1130, 175, 74, MUST, NAVY, .03, popin('sta2', 'hills')); disc(c, *p[0], 22, RED, 12, sh=.8)
def s_inches(c, t, u, d):
    sheet(c, SKY2, 'dots'); slab(c, -60, 560, W + 60, H + 60, DUST2, sh=1, sd=1)
    for i, x in enumerate((420, 960, 1500)): p = t * 5 + i * 2; y = 740 - 150 * max(0, sin(p)); strip(c, x - 30, -60, x, y, 120, (SKINS[0], SKINS[3], SKINS[1])[i], 90, sh=.8); cut(c, [(x - 90, y + 80), (x - 80, y - 20), (x + 70, y - 20), (x + 190, y + 40), (x + 196, y + 80)], (INKY, BRICK, WOOD2)[i], sh=.9, sd=i); puffs(c, x + 60, 850, .7, t + i, 4, seed=i + 2, drift=.5)
    ridge(c, 812, DUST, 14, 420, t * 1.5, sd=6)
def s_front(c, t, u, d):
    country(c, t, 380); [auto(c, x - 60 * u, 830 + 20 * (i % 2), .78, t + i, q, r, driver='gent') for i, (x, q, r) in enumerate(((1680, TEAL, ('press', 'press')), (1180, RED, ('offi', 'doc')), (690, PLUM, ('press', 'offi'))))]; [puffs(c, x - 60 * u, 860, 1.0, t, 7, seed=i) for i, x in enumerate((1430, 940, 420))]; [runner(c, n, x, 930, 440, t * 8 + i, mouth='o', brow=-1) for i, (n, x) in enumerate((('newton', 330), ('hicks', 130)))]; [tag(c, s, x, y, 60, CREAM, NAVY, r, popin('sta3', w)) for s, x, y, r, w in (('OFFICIALS', 460, 150, -.04, 'officials'), ('DOCTORS', 960, 210, .03, 'doctors'), ('NEWSPAPERS', 1490, 150, -.02, 'newspapers'))]
def s_incars(c, t, u, d): sheet(c, DUST); [puffs(c, 200 + 300 * i, 700 - 120 * (i % 2), 2.6, t * .8 + i, 8, seed=i, drift=0) for i in range(6)]; auto(c, 960 + 10 * sin(t * 3), 930, 1.7, t, RED, ('press', 'offi'), driver='gent'); puffs(c, 420, 980, 2.0, t, 9, seed=9)
def s_breathe(c, t, u, d):
    sheet(c, DUST2); ridge(c, 900, DUST3, 10, 600, 0, sd=1); [runner(c, n, x + 30 * t, 930, 560, t * 6 + i * 1.7, mouth='o', blink=True, brow=-1, armsR=((1.6, 1.4) if i == 1 else None)) for i, (n, x) in enumerate((('r3', 300), ('r1', 760), ('r4', 1240), ('r2', 1650)))]
    c.push_group(); [puffs(c, 130 + 290 * i, 900 - 170 * (i % 3), 2.3, t * .7 + i * .3, 7, seed=i + 1, drift=-.4) for i in range(7)]; c.pop_group_to_source(); c.paint_with_alpha(.72)
def s_found(c, t, u, d): country(c, 0, 0, 640, sun=False, mood='dust'); auto(c, 1450, 830, .95, t, TEAL, (), driver=None, v=0); man(c, 'doc', 1010, 880, 520, lean=-.10, look=(-.7, .5), armL=(50, 10)); man(c, 'gent', 1190, 860, 520, hat=NAVY, look=(-.7, .4)); bib(c, 23, 640, 790, 210, .10, t=0); puffs(c, 420, 900, .7, t * .5, 4, up=.5)
def s_bed(c, t, u, d):
    sheet(c, rgb('C9DCD2'), 'grid'); slab(c, 1330, 130, 1620, 470, WHITE, sh=1, sd=1); slab(c, 1355, 155, 1595, 445, rgb('BFE0E0'), sh=-.3, edge=0, sd=2); slab(c, -60, 880, W + 60, H + 60, STONE3, sh=1, sd=3); man(c, 'garcia', 640, 980, 760, legless=True, mouth='smile' if since('sta4', 'recover') > -.1 else 'flat', armL=(24, 30), armR=(24, 30), coat=WHITE); slab(c, 380, 660, 1190, 860, rgb('8FB4C6'), sh=1.2, sd=4); slab(c, 380, 640, 1190, 710, WHITE, sh=.8, sd=5); [strip(c, a, 420, a, 960, 24, IRON, sh=.6) for a in (360, 1210)]; man(c, 'doc', 1400, 960, 720, mouth='smile', look=(-.6, 0), armL=(50, 40))
def s_well(c, t, u, d): country(c, 0, 0, 700); well(c, 1080, 880, 1.35, t); [man(c, n, 660 - 190 * i, 900, 540, num=True, look=(.8, 0), mouth='o', armL=(10, 10), armR=(30, 40)) for i, n in enumerate(('r1', 'r2', 'newton'))]; tag(c, 'WATER. ONE.', 1080, 150, 80, CREAM, NAVY, -.02, popin('sta5', 'well'))
def s_sull(c, t, u, d):
    rug(c, OLIVE, 1100); man(c, 'sull', 960, 1190, 960, mouth=talkm(t, 'flat'), brow=.6, look=(-.4 if t > 1 else 0, .3), armL=(64, 86), armR=(30, 60)); table(c, 830); g = 560 + 0; cut(c, [(g - 70, 660), (g + 70, 660), (g + 54, 880), (g - 54, 880)], GLASS, sh=.9, sd=1); cut(c, [(g - 64, 710), (g + 64, 710), (g + 52, 872), (g - 52, 872)], BLUE, sh=0, edge=0, sd=2); label(c, 'JAMES SULLIVAN', 1480, 230, 70, CREAM, NAVY, .02); k = since('sta5', 'didnt'); cross(c, g, 770, 100, k / .4 if k > 0 else 0)
def s_32(c, t, u, d):
    sheet(c, TEAL, 'dots'); k = since('sta6', 'eighteen'); g = random.Random(5); o = list(range(32)); g.shuffle(o); N_ = [31, 3, 20, 7, 12, 35, 36, 26, 22, 17, 39, 6, 21, 30, 28, 9, 10, 11, 13, 45, 23, 19, 33, 18, 14, 1, 25, 32, 34, 37, 38, 29]; F = {31, 9, 10, 11, 13, 45, 23, 19, 33, 18, 14, 1, 25, 32, 34, 37, 38, 29}; m = 0
    [line(c, [(80, 158 + 205 * j), (1840, 162 + 205 * j)], 6, CREAM) for j in range(4)]
    for i, q in enumerate(o):
        n = N_[q]; x, y = 170 + 226 * (i % 8), 210 + 205 * (i // 8); fall = 0
        if n in F: fall = max(0, k - .07 * m); m += 1
        if y + 1500 * fall ** 2 < 1200: bib(c, n, x, y + 1500 * fall ** 2, 168, .03 * sin(t * 2 + i) + fall * (1.5 if i % 2 else -1.5), t=t + i)
SHOTS_a = [(0, s_in), (C('open1', 'broke'), s_break), (S0('open2') - .3, s_25), (C('open2', 'and'), s_wonder), (C('open2', 'hed'), s_bycar), (S0('open3') - .3, s_carry), (C('open3', 'full'), s_fullof), (C('open3', 'with'), s_legs), (S0('open4') - .3, s_third), (C('open4', 'hed'), s_hedrun), (S0('open5') - .2, s_title),
 (S0('sta1') - .4, s_line), (C('sta1', 'one'), s_postman), (C('sta1', 'and'), s_actors), (S0('sta2') - .3, s_course), (C('sta2', 'the', 3), s_inches), (S0('sta3') - .3, s_front), (C('sta3', 'in', 2), s_incars), (S0('sta4') - .3, s_breathe), (C('sta4', 'one'), s_found), (C('sta4', 'he'), s_bed), (S0('sta5') - .3, s_well), (C('sta5', 'james'), s_sull), (S0('sta6') - .3, s_32)]
SLIDES_a = dict(s_25=(1, 0), s_carry=(1, 0), s_third=(1, 0), s_title=(0, -1), s_line=(1, 0), s_course=(0, 1), s_front=(1, 0), s_well=(0, 1), s_32=(0, -1))
