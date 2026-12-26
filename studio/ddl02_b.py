"""DL02, part b: bet three (the shuttle will get there) and bet four (one in 152)."""
from ddl02_base import *
from ddl02_a import shop, sunface
def s_shuttle(c, t, u, d):
    space(c, t, NIGHT); k = out_cubic(clamp((t - .3) / 1.4)); globe(c, 880, t); [strip(c, 960 + 60 * math.cos(a), 1000 + 60 * math.sin(a), 960 + 1700 * math.cos(a), 1000 + 1700 * math.sin(a), 20, NIGHT2, 170, sh=0, edge=0) for a in [math.pi + math.pi * (i + .5) / 9 for i in range(9)]]; globe(c, 900, t); shuttle(c, lerp(-500, 960, k), 530 - 60 * k + 8 * math.sin(t * 2), 1.35, -.08); chapter(c, t, 3, 'THE SHUTTLE'); [cut(c, [(x, y - q), (x + q * .28, y - q * .28), (x + q, y), (x + q * .28, y + q * .28), (x, y + q), (x - q * .28, y + q * .28), (x - q, y), (x - q * .28, y - q * .28)], MUST, sh=.5) for x, y, q in ((330, 300, 30 + 12 * math.sin(t * 6)), (1420, 640, 26 + 10 * math.sin(t * 7)), (620, 200, 18 + 8 * math.sin(t * 5)))]
def s_tug(c, t, u, d):
    """The plan: the tug holds on and pushes."""
    space(c, t, NIGHT); globe(c, 880, t); g = since('thr1', 'grab'); p = max(0, since('thr1', 'push')); k = ease((g + .3) / .5) if g > -.3 else 0; x = lerp(1900, 1478, clamp(k * .999 if g > -.3 else ease(t / 2) * .35)) - 40 * p; dy = -70 * p - 20 * p * p; skylab(c, 960 - 40 * p, 540 + dy, .72, t, .06 * p); tug(c, x if k > .02 else lerp(1900, 1600, ease(t / 1.6)), 545 + dy * (k > .9), 1.15, .06 * p, clamp(p * 3), t, k); q = popin('thr1', 'up', .3, 2)
    if q: arrow(c, 340, 470, 330, 120 * min(1.05, q), GREEN, -math.pi / 2)
def s_paper(c, t, u, d):
    """The same plan as a drawing, on a desk; the stamps come later, and later."""
    sheet(c, WOOD, 'lines'); a, b = popin('thr2', 'late', .22), popin('thr2', 'later', .22)
    with At(c, 900, 470, 1, -.02):
        slab(c, -720, -370, 720, 370, rgb('2D5F9E'), sh=1.6, sd=3, tex='grid'); shuttle(c, -330, 60, .85, -.2, CREAM, True); line(c, [(-10, -40), (150, -120)], 6, CREAM, .9, [14, 14]); line(c, [(170, -190), (300, -190), (300, -90), (170, -90), (170, -190)], 6, CREAM, .9, [16, 12]); line(c, [(330, -140), (430, -170)], 6, CREAM, .9, [14, 14]); line(c, [(440, -240), (660, -240), (660, -130), (440, -130), (440, -240)], 6, CREAM, .9, [16, 12]); ink(c, 'TUG', 235, -122, 46, CREAM); ink(c, 'SKYLAB', 550, -166, 54, CREAM); ink(c, 'THE LOVELY PLAN', -340, -270, 82, CREAM); line(c, [(-690, 310), (690, 310)], 4, CREAM, .5)
        c.new_path(); c.arc(560, 210, 88, 0, 7); c.set_source_rgba(*rgb('6E4326'), .5); c.set_line_width(13); c.stroke()
    stampit(c, 660, 720, 'LATE', RED, a, 150, -.10) if a else None; stampit(c, 1230, 640, 'LATER', RED, b, 190, .06) if b else None; disc(c, 1770, 250, 105, WHITE, 22, sh=1.3); disc(c, 1770, 250, 80, rgb('5A3A24'), 22, sh=0)
def s_hearing(c, t, u, d):
    sheet(c, rgb('7C5A48'), 'lines'); [slab(c, a, -60, a + 70, 900, CREAM, sh=.6, sd=i) for i, a in enumerate((150, 560, 1290, 1700))]; crowd(c, 60, 1860, 560, 62, 9, t, 2, look=(0, .2), mouth='flat'); who(c, 'boss', 960, 1130, 860, armL=(34, 50), armR=(34 + 20 * (int(t * 2) % 2), 60), look=(.2 * math.sin(t * 2), -.4), brow=-.8, mouth='talk' if int(t * 7) % 2 else 'flat'); slab(c, 240, 800, 1680, H + 60, WOOD, sh=1.4, sd=6); mic(c, 860, 830, 110); mic(c, 1060, 830, 110); box(c, 1360, 850, 240, 84, MUST, sh=.6); ink(c, 'NASA', 1360, 878, 72, BROWN)
def s_senate(c, t, u, d):
    sheet(c, rgb('7C5A48'), 'lines'); [slab(c, 130 + 460 * i, -60, 190 + 460 * i, 560, CREAM, sh=.6, sd=i) for i in range(5)]; [headshot(c, 230 + 365 * i, 330, 66, (3, 9, 8, 14, 6)[i], look=(.6 * (2 - i) / 2, .8), hair=('rim', 'side', 'short', 'rim', 'side')[i], haircol=rgb('B9B2A6') if i % 2 == 0 else BROWN, tash=False, glasses=i in (1, 4)) for i in range(5)]; slab(c, -60, 420, W + 60, 640, WOOD, sh=1.2, sd=6); slab(c, -60, 410, W + 60, 470, WOOD2, sh=.9, sd=7); [box(c, 230 + 365 * i, 540, 190, 62, MUST, sh=.5) for i in range(5)]; [ink(c, 'SENATE', 230 + 365 * i, 558, 46, BROWN) for i in range(5)]
    k = popin('thr3', 'fiftyfifty', .28); who(c, 'boss', 960, 1330, 760, **({} if k else dict(back=True, shirt=None, tie=None)), armR=(66, 80) if k else (20, 10), armL=(66, 80) if k else (20, 10), mouth='flat', brow=-.7)
    if k: label(c, '50 : 50', 960, 320, 290 * min(1.05, k), CREAM, RED, -.03, sh=1.6)
def s_coin(c, t, u, d):
    sheet(c, RUST, 'dots'); [strip(c, 960 + 80 * math.cos(a), 470 + 80 * math.sin(a), 960 + 1400 * math.cos(a), 470 + 1400 * math.sin(a), 30, rgb('E8703F'), 260, sh=0, edge=0) for a in [math.pi * 2 * i / 10 + t * .1 for i in range(10)]]; ph = t * 7.5; q = math.cos(ph); y = 470 - 60 * math.sin(clamp(t / d) * math.pi); sx = max(.05, abs(q))
    with At(c, 960, y, 1, 0, sx): disc(c, 0, 0, 290, GOLD, 34, sh=1.4); disc(c, 0, 0, 252, shade(GOLD, .12), 34, sh=0); (ink(c, 'SAVED', 0, 48, 150, CREAM) if q > 0 else ink(c, 'NOT', 0, 60, 200, BROWN))
def cosmos(c, x, y, s, rot): 
    with At(c, x, y, s, rot): slab(c, -150, -40, 110, 40, STEEL, sh=1, sd=1); disc(c, 116, 0, 42, SILV2, 14, sh=.5); [strip(c, -60, q * 40, -150, q * 130, 12, STEEL, 6, sh=.4) for q in (-1, 1)]; disc(c, -30, 0, 32, MUST, 14, sh=0); [cut(c, [(-30 + 6 * math.cos(a - .4), 6 * math.sin(a - .4)), (-30 + 28 * math.cos(a - .45), 28 * math.sin(a - .45)), (-30 + 28 * math.cos(a + .45), 28 * math.sin(a + .45))], INKY, sh=0, edge=0, jit=0) for a in (-1.57, .52, 2.62)]
def s_canada(c, t, u, d):
    M = Map(1500, 930, 9.6); M.draw(c, land=rgb('E7EEF0')); x, y = M(-110, 62); q = clamp((since('thr5', 'soviet') + .2) / 1.5); X, Y = lerp(1750, x, q), lerp(-120, y, q)
    if q >= 1: [disc(c, x + a * 80 + 20, y + b * 46, 17, (RUST, MUST)[i % 2], 8, sh=.4) for i, (a, b) in enumerate(((-2, .4), (-1, -.3), (0, .3), (1, -.5), (2, -.2), (3, .4)))]
    else: flame(c, X, Y, 1.7, math.atan2(y + 120, x - 1750), t); cosmos(c, X, Y, .7, math.atan2(y + 120, x - 1750))
    label(c, 'CANADA', x - 40, y + 190, 92, CREAM, NAVY, -.02, sh=1); k = popin('thr5', '1978', .3); (label(c, 'JANUARY 1978', 1500, 830, 80 * min(1.05, k), MUST, NAVY, .03) if k else None)
def s_lookup(c, t, u, d):
    sheet(c, SKY, 'dots'); cloud(c, 420, 210, 1.0); cloud(c, 1530, 300, .9); x = lerp(300, 1650, u); skylab(c, x, 200, .17, t, .2); k = since('thr5', 'everybody') > -.1; crowd(c, -40, 1960, 640, 96, 9, t, look=((x - 960) / 1400, -1.2 if k else .2), mouth='o' if k else 'flat', brow=-1 if k else 0, tilt=-.04); crowd(c, 60, 1860, 830, 112, 8, t + 1, 4, look=((x - 960) / 1400, -1.2 if k else .1), mouth='o' if k else 'flat', brow=-1 if k else 0)
def s_call(c, t, u, d):
    sheet(c, DUSK, 'dots'); stars(c, t, 50, 9, 600); sea_ = [ridge(c, 760 + 50 * i, (SEA2, SEA)[i % 2], 10, 260, t * (1.2 if i % 2 else -1.2), sd=i + 2, sh=.6) for i in range(2)]; ridge(c, 850, SANDY, 26, 1300, 1.2, sd=8, sh=.9); dish(c, 780, 880, 1.45, -1.0)
    for i in range(6): a = -1.57 + (i - 2.5) * .5 + .05 * math.sin(t * 2 + i); strip(c, 1560, 560, 1560 + 190 * math.cos(a), 560 + 150 * math.sin(a) + 60, 40, GUM, 8, sh=.6)
    strip(c, 1500, 900, 1560, 560, 40, WOOD, 26, sh=.7); [who(c, n, x, 1010, 420, look=(-.2, -1), mouth='flat', walk=.2, armR=(150, 20) if n == 'houston' else (20, 10), brow=-.6) for n, x in (('houston', 1130), ('chile', 1300))]; label(c, 'BERMUDA', 300, 250, 100 * min(1.05, max(.02, popin('thr6', 'bermuda', .3))), CREAM, NAVY, -.03, sh=1.1) if since('thr6', 'bermuda') > -.07 else None
    if since('thr6', 'called') > -.3: waves(c, 850, 500, -1.0, t)
def s_answer(c, t, u, d):
    space(c, t, SPACE, 130); a = since('thr6', 'answered') + .1; f = since('thr6', 'silent') + .05; on_ = 0 < a and f < 0; dk = .95 if not on_ else .95 - .85 * ease(a / .4); skylab(c, 1000, 500, .82, t, .16 + .02 * math.sin(t), dark=dk, lamp=1.0 if on_ and int(t * 5) % 2 else .15 * on_)
    if on_: waves(c, 740, 560, 2.6, t, v=150); k = min(1.05, out_back(a / .3, 2)); m = since('thr6', 'two'); label(c, 'HELLO.', 420, 260, 120 * k, CREAM, NAVY, -.04, sh=1.3); (label(c, '2 MINUTES', 1540, 830, 84 * min(1.05, out_back((m + .05) / .3, 2)), MUST, NAVY, .02) if m > -.04 else None)
def s_arrow(c, t, u, d):
    space(c, t, rgb('2A3A6E')); globe(c, 900, t * 2); k = ease((since('thr7', 'turned') + .1) / .8); r = random.Random(4); wing = lerp(1, .22, k); skylab(c, 1040, 470 , lerp(.86, .80, k), t, lerp(.95, 0, k), wing=wing, mill=lerp(1, .55, k)); [(dot(c, 2100 - (p + t * v) % 2400, y, 9, rgb('BFE6EE'), .8), line(c, [(2116 - (p + t * v) % 2400, y), (2170 - (p + t * v) % 2400, y)], 3, rgb('BFE6EE'), .4)) for y, v, p in [(r.uniform(120, 780), r.uniform(320, 520), r.uniform(0, 2400)) for _ in range(20)]]
    b = since('thr7', 'batteries')
    if k < .1 and b > -.3: 
        for i in range(2): slab(c, 180 + 190 * i, 300, 330 + 190 * i, 560, IRONY, sh=1.2, sd=i); box(c, 255 + 190 * i, 288, 50, 26, STEEL, sh=.4); g = clamp((b + .3) / 1.0); slab(c, 196 + 190 * i, lerp(544, 318, g), 314 + 190 * i, 546, GREEN, sh=0)
    q = popin('thr7', 'bought', .3)
    if k > .8: arrow(c, 380, 470, 360, 120, MUST, math.pi)
    if q: label(c, '+ 3½ MONTHS', 1470, 210, 110 * min(1.05, q), CREAM, GREEN, -.02, sh=1.2)
def s_cancel(c, t, u, d):
    sheet(c, WOOD, 'lines'); k = since('thr8', 'cancelled') + .1; q = ease(k / .5) if k > 0 else 0
    for s in (-1, 1):
        with At(c, 960 + s * 130 * q, 460 + 40 * q, 1, s * .09 * q): c.save(); c.rectangle(-820 if s < 0 else -20, -420, 840, 840); c.clip(); slab(c, -640, -340, 640, 340, rgb('2D5F9E'), sh=0, sd=3, tex='grid'); shuttle(c, -330, 60, .8, -.2, CREAM, True); ink(c, 'THE LOVELY PLAN', -290, -230, 74, CREAM); line(c, [(170, -190), (560, -190), (560, -60), (170, -60), (170, -190)], 6, CREAM, .9, [16, 12]); ink(c, 'SKYLAB', 365, -100, 70, CREAM); c.restore()
    if k > .1: stampit(c, 960, 480, 'CANCELLED', RED, out_back((k - .1) / .25, 2), 190, -.08)
    a = popin('thr8', 'december', .3); (label(c, 'DECEMBER 1978', 1500, 840, 70 * min(1.05, a), CREAM, NAVY, .02) if a else None)
def s_toolate(c, t, u, d):
    space(c, t, NIGHT); globe(c, 880, t); shuttle(c, lerp(-300, 520, out_cubic(clamp(t / 1.6))), 560, .95, -.05); k = since('thr8', 'nothing') + .3
    if k > 0:
        with Fade(c, clamp(k / .4)): 
            with At(c, 1390, 450, .72): line(c, [(-372, -50), (-250, -52), (-150, -52), (-62, -112), (372, -112), (430, -58), (430, 58), (372, 112), (-62, 112), (-150, 52), (-372, 50), (-372, -50)], 9, CREAM, .9, [26, 20]); [line(c, [(-190 + 60 * math.cos(a), -196 + 60 * math.sin(a)), (-190 + 280 * math.cos(a), -196 + 280 * math.sin(a))], 9, CREAM, .9, [26, 20]) for a in (.785, 2.356, 3.927, 5.498)]; line(c, [(-30, 150), (330, 150), (330, 450), (-30, 450), (-30, 150)], 9, CREAM, .9, [26, 20])
    q = popin('thr8', '1981', .3); (label(c, '1981', 420, 230, 120 * min(1.05, q), MUST, NAVY, -.03, sh=1.2) if q else None)
def s_lost3(c, t, u, d): shop(c, t); a, b = since('thr9', 'lost') + .06, since('thr9', 'one') + .06; z = lambda k: out_back(k / .22, 2) if k > 0 else 0; board(c, 1200, 460, .98, (1, 1, 1, 0, 0), ('LOST', 'LOST', 'LOST', None, None), (z(b), 1, z(a), 0, 0), hot=2 if b < 0 else 0); bookie(c, 330, 1020, 800, armR=(120, 20) if min(abs(a), abs(b)) < .25 else (40, 30), look=(.8, -.1), mouth='frown', brow=-.8)
# ---------- bet four ----------
def s_whom(c, t, u, d):
    sheet(c, rgb('E9C78F'), 'dots'); crowd(c, -30, 1950, 420, 92, 9, t, look=(0, -1.2), mouth='o', brow=-1); crowd(c, 60, 1860, 640, 106, 8, t + 1, 3, look=(0, -1.2), mouth='o', brow=-1); crowd(c, -30, 1950, 860, 120, 8, t + 2, 6, look=(0, -1.2), mouth='o', brow=-1); c.push_group(); x = lerp(-400, 2100, u)
    with At(c, x, 520, 1.5, .1): [flat(c, P, INKY) for P in ([(-372, -50), (-62, -112), (430, -60), (430, 60), (-62, 112), (-372, 50)], [(-30, 100), (330, 100), (330, 440), (-30, 440)], [(-400, -400), (-340, -440), (20, 0), (-40, 40)], [(20, -400), (-40, -440), (-400, 0), (-340, 40)])]
    c.pop_group_to_source(); c.paint_with_alpha(.42); chapter(c, t, 4, 'ONE IN 152')
def dots152(c, k, one=0.0, t=0, x0=300, y0=150, col=TEAL):
    """152 little people in rows of nineteen. The one is number 98."""
    for i in range(152):
        a, b = i % 19, i // 19; q = clamp(k * 152 - i)
        if q <= 0: continue
        x, y = x0 + 73 * a, y0 + 88 * b; h = i == 98 and one > 0; C = RED if h else col; z = (1 + .5 * one * (1 + .1 * math.sin(t * 9))) if h else 1; dot(c, x, y - 18 * z, 13 * z, C); flat(c, [(x - 18 * z, y + 34 * z), (x - 13 * z, y), (x + 13 * z, y), (x + 18 * z, y + 34 * z)], C)
def s_sums(c, t, u, d):
    sheet(c, BOARD); slab(c, -60, 880, W + 60, H + 60, WOOD, sh=1, sd=2); r = random.Random(2); [ink(c, s, x, y, 66, mix(CHALK, BOARD, .45)) for s, x, y in (('77 T × 500', 380, 250), ('÷ 510 000 000 km²', 480, 370), ('4 400 000 000 PEOPLE', 520, 490), ('+ LUCK ?', 300, 610))]; hl, hr = who(c, 'sunman', 1500, 1040, 800, coat=SILV, tie=NAVY, hair='bun', haircol=rgb('B5762B'), tash=False, glasses=True, armL=(118 + 6 * math.sin(t * 8), 16), look=(-1, -.2)); k = popin('fou2', 'one', .28)
    if k: label(c, '1 IN 152', 760, 480, 270 * min(1.05, k), CREAM, RED, -.03, sh=1.6)
def s_bet4(c, t, u, d): shop(c, t); board(c, 1200, 460, .98, (1, 1, 1, t / .8, 0), ('LOST', 'LOST', 'LOST', None, None), hot=3); bookie(c, 330, 1020, 800, armR=(80, 6), look=(1, .1), mouth='smile')
def s_grid(c, t, u, d): sheet(c, rgb('F0CF95'), 'dots'); k = since('fou3', 'play') + .2; w = since('fou3', '151'); dots152(c, clamp(k / 1.4), clamp((w + .4) / .3), t, col=TEAL if w < -.1 else GREEN)
def s_theone(c, t, u, d):
    sheet(c, NIGHT, 'dots'); k = popin('fou4', 'one', .25); crowd(c, 0, 1920, 760, 118, 8, t, look=(0, -.8), mouth='gasp' if k else 'flat', brow=-1 if k else 0); (letters(c, '151', 960, 420, 230, shade(DUSK, -.12), sh=.4) if not k else letters(c, '1', 960, 545, 520 * min(1.06, k), RED, sh=1.8, rot=.04 * math.sin(t * 14) * math.exp(-t)))
def s_mad(c, t, u, d):
    sheet(c, rgb('E9C78F'), 'dots'); ridge(c, 720, rgb('C98B55'), 8, 900, 1, sd=3); disc(c, 1500, 250, 100, rgb('FFE3A0'), 22, sh=.4); skylab(c, 520 + 60 * t, 230, .34, t, .15)
    for i in range(7): w = 1 if i % 2 else -1; x = (260 + 330 * i + w * t * (330 + 30 * i)) % 2300 - 190; q = t * 13 + i; doll(c, x, 930 - 14 * abs(math.sin(q)) + 14 * (i % 3), 520 + 20 * (i % 3), skin=SKINS[i % 5], coat=(RUST, TEAL, PINK, MUST, DUSK, CREAM, GUM)[i], legs=IRONY, walk=1.2 * math.sin(q), lean=.10 * w, armL=(150 + 14 * math.sin(q), 10), armR=(150 - 14 * math.sin(q), 10), hair=('short', 'long', 'curls', 'side', 'bun', None, 'long')[i], haircol=(BROWN, rgb('C99A4B'), INKY)[i % 3], mouth='gasp', look=(.6 * w, -.8), brow=-1)
def s_shirts(c, t, u, d):
    sheet(c, PINK, 'dots'); line(c, [(-20, 190), (960, 230), (1940, 190)], 6, BROWN)
    for i in range(3):
        k = popin('fou5', 'targets' if i else 'tshirts', .3); x = 400 + 560 * i; r = .03 * math.sin(t * 2.4 + i)
        with At(c, x, 215 + (20 if i == 1 else 6), 1, r): cut(c, [(-130, 0), (-50, 0), (0, 34), (50, 0), (130, 0), (250, 120), (180, 200), (134, 160), (140, 540), (-140, 540), (-134, 160), (-180, 200), (-250, 120)], (CREAM, MUST, SKY)[i], sh=1.3, sd=i); [disc(c, 0, 300, q, (RED, WHITE)[j % 2], 22, sh=0) for j, q in enumerate((112, 84, 56, 28))]; [box(c, a, -4, 18, 54, WOOD, sh=.5) for a in (-90, 90)]
def s_helmets(c, t, u, d):
    sheet(c, TEAL, 'lines'); k = min(1.05, out_back(t / .3, 1.6)); [headshot(c, 380 + 385 * i, 620 + 10 * math.sin(t * 5 + i) + 500 * (1 - min(1, k)), 135, (0, 3, 1, 8)[i], hat='hard', hatcol=(MUST, RUST, CREAM, GOLD)[i], look=(0, -1), mouth=('smile', 'o', 'grin', 'flat')[i], hair=(None, 'long', 'short', 'long')[i], tash=False) for i in range(4)]
def s_can(c, t, u, d):
    sheet(c, MUST, 'dots'); x, y = 1180, 520; s = since('fou5', 'can') > -.3
    with At(c, x, y, 1.15, .04 + .03 * math.sin(t * 20) * s): slab(c, -130, -210, 130, 300, RUST, sh=1.5, sd=2); cut(c, [(-130, -210), (-80, -262), (80, -262), (130, -210)], SILV, sh=.4); box(c, 0, -290, 70, 60, CREAM, sh=.7); slab(c, -130, -110, 130, 190, CREAM, sh=0, jit=1); ink(c, 'SKYLAB', 0, -30, 84, NAVY); ink(c, 'REPELLENT', 0, 50, 62, RED); [disc(c, 0, 125, q, (RED, CREAM)[j % 2], 16, sh=0) for j, q in enumerate((52, 36, 20))]
    if s:
        for i in range(12): q = (t * 1.5 + i / 12) % 1; disc(c, x - 110 - 760 * q, y - 340 - 60 * math.sin(i * 2.2) * q * 2, 16 + 74 * q, mix(WHITE, MUST, .2 + .6 * q), 10, sh=.15, edge=0)
def s_hotel(c, t, u, d):
    """Bullseye on the roof, mirror ball over the pool."""
    sheet(c, NIGHT2, 'dots'); stars(c, t, 40, 4, 500); slab(c, 1080, 220, 1800, 820, PEACH, sh=1.2, sd=3); [box(c, 1180 + 130 * i, 340 + 120 * j, 78, 74, LAMP if (i * 3 + j + int(t * 2)) % 4 else rgb('5A6A88'), sh=.2) for i in range(5) for j in range(4)]; label(c, 'HOTEL', 1440, 190, 100, RUST, CREAM, 0, sh=1); k = popin('fou6', 'official', .3); (label(c, 'OFFICIAL CRASH ZONE', 640, 190, 104 * min(1.05, k), MUST, NAVY, -.03, sh=1.3) if k else None)
    slab(c, -60, 800, W + 60, H + 60, rgb('D9C6A0'), sh=1, sd=5); cut(c, [(180, 860), (1150, 850), (1260, 1000), (90, 1010)], SEA, sh=-.4, sd=6); [line(c, [(260 + 200 * i + 20 * math.sin(t * 3 + i), 900 + 30 * (i % 2)), (350 + 200 * i + 20 * math.sin(t * 3 + i), 900 + 30 * (i % 2))], 6, WHITE, .7) for i in range(4)]; line(c, [(620, -20), (620, 330)], 4, CREAM)
    [flat(c, [(620, 420), (620 + 1300 * math.cos(a), 420 + 1300 * math.sin(a)), (620 + 1300 * math.cos(a + .09), 420 + 1300 * math.sin(a + .09))], (PINK, MUST, SKY)[i % 3], .22) for i, a in enumerate([t * .5 + i * .7 for i in range(9)])]; disc(c, 620, 410, 84, SILV, 20, sh=1); [box(c, 620 + a * 34, 410 + b * 34, 26, 26, (WHITE, SKY, SILV2, PINK)[(a * 2 + b * 3 + int(t * 6)) % 4], sh=0, edge=0) for a in (-2, -1, 0, 1, 2) for b in (-2, -1, 0, 1, 2) if a * a + b * b < 5]
    for i in range(5): q = t * 7 + i * 1.3; doll(c, 170 + 215 * i, 850 - 12 * abs(math.sin(q)), 390, skin=SKINS[i % 4], coat=(RUST, TEAL, MUST, PINK, CREAM)[i], legs=(CREAM, RUST, CREAM, TEAL, RUST)[i], hair=('curls', 'long', 'short', 'curls', 'bun')[i], haircol=(BROWN, INKY, rgb('B5762B'), BROWN, INKY)[i], armR=((160, 0) if math.sin(q) > 0 else (50, 40)), armL=((40, 60) if math.sin(q) > 0 else (150, 0)), lean=.06 * math.sin(q), walk=.4 * math.sin(q), mouth='grin')
def s_meditate(c, t, u, d):
    space(c, t, DUSK, 60, 5); skylab(c, 960, 250, .46, t, .02); [line(c, [(300 + 330 * i, 560), (lerp(300 + 330 * i, 960, .7), 420)], 5, LAMP, .5 + .3 * math.sin(t * 4 + i), [12, 14]) for i in range(5)]; slab(c, -60, 850, W + 60, H + 60, GUM, sh=1, sd=2)
    for i in range(5):
        x, y = 300 + 330 * i, 905; cut(c, [(x - 150, y), (x - 130, y - 56), (x + 130, y - 56), (x + 150, y)], (RUST, TEAL, MUST, PINK, CREAM)[i], sh=.8, sd=i); doll(c, x, y + 88, 460, skin=SKINS[(0, 4, 2, 1, 0)[i]], coat=shade((RUST, TEAL, MUST, PINK, CREAM)[i], .08), legless=True, hair=('long', 'curls', 'bun', 'short', 'long')[i], haircol=(BROWN, rgb('B5762B'), INKY, INKY, rgb('C99A4B'))[i], beard=i == 0, blink=True, armL=(48, 40), armR=(48, 40), mouth='flat')
def s_radar(c, t, u, d):
    sheet(c, rgb('2C3B3A'), 'grid'); disc(c, 960, 470, 380, STEEL, 40, sh=1.5); disc(c, 960, 470, 350, rgb('12322A'), 40, sh=0); [(c.new_path(), c.arc(960, 470, r, 0, 7), c.set_source_rgb(*rgb('2F7A5E')), c.set_line_width(4), c.stroke()) for r in (110, 220, 330)]; a = t * 2.2; [flat(c, [(960, 470), (960 + 345 * math.cos(a - .09 * i), 470 + 345 * math.sin(a - .09 * i)), (960 + 345 * math.cos(a - .09 * (i + 1)), 470 + 345 * math.sin(a - .09 * (i + 1)))], rgb('6BE3AE'), .5 - .06 * i) for i in range(8)]; dot(c, 1100 + 14 * t, 330 + 12 * t, 15, rgb('B9FFD9'), .6 + .4 * math.sin(t * 6)); k = popin('fou7', 'no', .3); (label(c, 'NO DIFFERENCE', 960, 800, 92 * min(1.05, k), CREAM, NAVY, -.02, sh=1.2) if k else None)
def hen(c, x, y, s, t=0):
    with At(c, x, y, s): cut(c, [(-110, -30), (-150, -110), (-90, -90), (-20, -70), (40, -150), (90, -150), (100, -80), (80, 10), (20, 50), (-60, 46)], CREAM, sh=1, sd=1); cut(c, [(-60, -40), (10, -46), (20, 6), (-50, 14)], shade(CREAM, .12), sh=.4, sd=2); cut(c, [(44, -150), (50, -186), (64, -164), (76, -190), (88, -160), (92, -150)], RED, sh=.4); cut(c, [(98, -128), (136, -114 + 5 * math.sin(t * 9)), (98, -100)], MUST, sh=.3); dot(c, 76, -122, 8, INKY); c.new_path(); c.arc(76, -122, 21, 0, 7); c.set_source_rgb(*INKY); c.set_line_width(5); c.stroke(); cut(c, [(96, -98), (112, -72), (92, -76)], RED, sh=.2)
def s_chicken(c, t, u, d):
    sheet(c, rgb('A9BFA0'), 'lines'); label(c, 'CHICKEN LITTLE ASSOCIATES', 960, 180, 108, CREAM, RUST, 0, sh=1.2, pins=True); slab(c, 330, 640, 1590, 700, WOOD, sh=1.2, sd=1); slab(c, 380, 700, 1540, H + 60, WOOD2, sh=.6, sd=2); hen(c, 960, 590, 1.15, t); [who(c, n, x, 1140, 800, look=(q, 0), mouth='grin' if int(t * 5 + q) % 2 else 'smile', armR=(60, 60), armL=(60, 60)) for n, x, q in (('host', 520, 1), ('premier', 1400, -1))]; slab(c, 330, 720, 1590, H + 60, WOOD2, sh=1, sd=2); k = popin('fou8', 'fee', .3)
    if k: ticket_ = slip(c, 960, 800, 760, 130, -.02); ink(c, 'YOUR ODDS: $', 960, 834, 92, NAVY)
def s_news(c, t, u, d):
    sheet(c, rgb('8E6A55'), 'dots'); k = min(1, .05 + t / .5); newspaper(c, 960, 470, 1180, '$10,000 REWARD', 'FOR THE FIRST PIECE OF SKYLAB AT OUR OFFICE', -.03 + .3 * (1 - ease(k)), 'A SAN FRANCISCO NEWSPAPER', max(.05, ease(k))); q = popin('fou9', 'three', .3); (label(c, '3 DAYS', 1560, 800, 110 * min(1.05, q), MUST, RED, .06, sh=1.3) if q else None)
def s_safe(c, t, u, d): sheet(c, SKY, 'dots'); cloud(c, 1500, 220, 1); o = since('fou9', 'ocean') > -.15; [ridge(c, 560 + 90 * i, (SEA, SEA2, TEAL, TEAL2)[i], 18, 330, t * (1.3 if i % 2 else -1.3) + i, sd=i + 2) for i in range(4)]; hl, hr = who(c, 'host', 480, 965, 640, sit=False, legless=True, armR=(100, 20), look=(1, .1), mouth='smile'); cut(c, [(190, 760), (780, 760), (700, 880), (270, 880)], RED, sh=1.2, sd=3); [ridge(c, 850 + 70 * i, (TEAL, TEAL2)[i], 16, 300, t * (1.3 if i % 2 else -1.3), sd=i + 7) for i in range(2)]; label(c, '$10,000', hr[0] + 130, hr[1] - 50, 74, CREAM, GREEN, -.05); (target(c, 1330, 720, 260, popin('fou9', 'ocean', .3)) if o else None)
SHOTS_b = [(S0('thr1') - .4, s_shuttle), (A('thr1', 'it') - .1, s_tug), (S0('thr2') - .1, s_paper), (S0('thr3') - .1, s_hearing), (A('thr3', 'that') - .1, s_senate), (S0('thr4') - .1, s_coin), (S0('thr5') - .1, s_canada), (A('thr5', 'skylab') - .1, s_lookup), (S0('thr6') - .1, s_call), (A('thr6', 'skylab') - .1, s_answer), (S0('thr7') - .1, s_arrow), (S0('thr8') - .1, s_cancel), (A('thr8', 'when') - .1, s_toolate), (S0('thr9') - .1, s_lost3),
 (S0('fou1') - .4, s_whom), (S0('fou2') - .1, s_sums), (S0('fou3') - .1, s_bet4), (A('fou3', 'play') - .15, s_grid), (S0('fou4') - .1, s_theone), (S0('fou5') - .1, s_mad), (A('fou5', 'there') - .1, s_shirts), (A('fou5', 'there', 2) - .1, s_helmets), (A('fou5', 'there', 3) - .1, s_can), (S0('fou6') - .1, s_hotel), (S0('fou7') - .1, s_meditate), (A('fou7', 'radar') - .25, s_radar), (S0('fou8') - .1, s_chicken), (S0('fou9') - .1, s_news), (A('fou9', 'it') - .1, s_safe)]
SLIDES_b = dict(s_shuttle=(-1, 0), s_whom=(-1, 0), s_paper=(0, 1), s_hotel=(1, 0), s_chicken=(0, -1))
