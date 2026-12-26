"""Money tricks, sample Short: the cancel page with a nickname. python3 mts01.py info | sheet [where] | render out.mp4 [t0 t1]"""
import sys, re
from mt_kit import *
G = .06
PLAN = [('hook', 0, .12), ('war', G, .22), ('join', G, .30), ('leave', G, .30), ('p1', G, .22), ('p2', .04, .22), ('p3', .04, .45), ('who', G, .20), ('pay', G, .30), ('trick', G, .25), ('tip', G, .25), ('end', G, .75)]
L, TOTAL = timeline('mts01', PLAN, .05); TOTAL = round(TOTAL * 30) / 30
norm = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())
def A(key, w, n=1): return [a for q, a, _ in L[key].words if norm(q) == w][n - 1]
S0 = lambda k: L[k].t0
NOW = [0]
def pop(key, w=None, n=1, d=.28, lead=.06): s = NOW[0] - (A(key, w, n) if w else S0(key)) + lead; return 0 if s <= 0 else max(.02, out_back(s / d, 2.2))
def since(key, w=None, n=1): return NOW[0] - (A(key, w, n) if w else S0(key))
def ground(c, y, col): c.rectangle(0, y, W, H - y); c.set_source_rgb(*col); c.fill(); line(c, [(-20, y), (W + 20, y)], LW)
def door(c, x, y, s, label_='CANCEL', col=PINK, face_=None, t=0):
    c.save(); c.translate(x, y); c.scale(s, s); shape(c, [(-250, 0), (-250, -640), (250, -640), (250, 0)], mix(col, PLUM, .35), 60); shape(c, [(-205, 0), (-205, -590), (205, -590), (205, 0)], col, 44); rbox(c, 0, -470, 340, 110, WHITE, 30, 9); text(c, label_, 0, -470, 62, PLUM, None, maxw=300)
    if face_: eyes(c, 0, -300, 1.2, (math.sin(t * 2), .3), face_, t); mouth(c, 0, -200, 1.2, 'flat')
    circ(c, 155, -150, 26, YEL, 9); c.restore()
def horse(c, x, y, s, t):
    """A wooden horse on wheels."""
    c.save(); c.translate(x, y); c.scale(s, s); wood, w2 = rgb('D99A5B'), rgb('B4733A')
    for k in (-190, 170): tube(c, [(k, -330), (k, -70)], 52, w2)
    shape(c, [(-290, -110), (290, -110), (290, -60), (-290, -60)], w2, 16); path(c, [(-280, -300), (-260, -520), (110, -520), (210, -760), (300, -860), (330, -790), (450, -700), (440, -620), (330, -620), (290, -540), (260, -300)], 46); fill(c, wood)
    [line(c, [(a, -505), (a - 8, -315)], 7, w2) for a in (-170, -70, 40, 140)]; shape(c, [(222, -740), (312, -876), (262, -912), (120, -690), (70, -520), (140, -520)], RED, 20); eyes(c, 330, -735, .42, (.6, 0)); line(c, [(-280, -490), (-370, -420), (-350, -300)], 34, RED)
    for k in (-190, 190): circ(c, k, -46, 58, YEL); [line(c, [(k, -46), (k + 46 * math.cos(t * 4 + a), -46 + 46 * math.sin(t * 4 + a))], 9) for a in (0, 1.57, 3.14, 4.71)]
    c.restore()
def window(c, x, y, w, h, col, bar=PINK):
    rbox(c, x, y, w, h, col, 34, LW, 16); path(c, [(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y - h / 2 + 74), (x - w / 2, y - h / 2 + 74)], 30); fill(c, bar, LW); [circ(c, x - w / 2 + 46 + 46 * i, y - h / 2 + 38, 14, (RED, YEL, GRN)[i], 6) for i in range(3)]
def sign(c, x, y, w, h, s, z, k=1, col=YEL, rot=0): c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(.01, k), max(.01, k)); rbox(c, 0, 0, w, h, col, 34, LW, 14); text(c, s, 0, 0, z, PLUM, None, maxw=w - 60); c.restore()
# ---- shots ----
def a1(c, t, u, d):
    dots(c, SKY, mix(SKY, WHITE, .18), t); ground(c, 1330, rgb('2E8FE0')); door(c, 690, 1330, 1.25, face_='cross', t=t); penny(c, 260, 1345, 1.0, t, 'ok', 'smile', (.8, -.5), armR=80 + 10 * math.sin(t * 6)); text(c, 'THE EXIT', 540, 300, 150, YEL, k=out_back((t + .2) / .3, 2))
def a2(c, t, u, d):
    burst(c, PINK, mix(PINK, WHITE, .16), t); z = 1 + .05 * u; door(c, 540, 1330, 1.35 * z, face_='happy', t=t); k = pop('hook', 'iliad')
    if since('hook', 'secret') > -.1 and not k: sign(c, 540, 330, 560, 170, 'psst...', 110, pop('hook', 'secret'), WHITE, -.04)
    if k: sign(c, 540, 330, 860, 230, 'THE ILIAD', 170, k, YEL, .04 * math.sin(t * 9))
def a3(c, t, u, d):
    burst(c, YEL, mix(YEL, WHITE, .35), t); ground(c, 1330, rgb('E9A92B')); [ (line(c, [(x, 1330), (x, 760 + 40 * (i % 2))], 14), shape(c, [(x - 28, 770 + 40 * (i % 2)), (x, 690 + 40 * (i % 2)), (x + 28, 770 + 40 * (i % 2))], WHITE, 6)) for i, x in enumerate(range(60, 1080, 120))]
    horse(c, lerp(980, 640, ease(u * 1.2)), 1330, .92, -t); penny(c, 210, 1350, .82, t, 'worry', 'o', (.8, -.4), helmet=True, armL=30, armR=100)
    if since('war', 'ten') > -.1: text(c, '10 YEARS', 540, 320, 210, RED, WHITE, k=pop('war', 'ten'), rot=-.03)
def a4(c, t, u, d):
    """In: a slide."""
    dots(c, MINT, mix(MINT, WHITE, .25), t); ground(c, 1330, rgb('21A98A')); shape(c, [(90, 640), (250, 640), (760, 1240), (1010, 1270), (1010, 1330), (640, 1330), (90, 760)], PINK, 40); [line(c, [(x, 760), (x, 1330)], 24) for x in (130, 210)]; [line(c, [(130, 840 + 90 * i), (210, 840 + 90 * i)], 16) for i in range(6)]; k = ease(ramp(t, .35, 1.15)); x, y = lerp(180, 860, k), lerp(640, 1255, k ** .92); penny(c, x, y, .72, t, 'happy', 'open', armL=150, armR=150, rot=.35 * math.sin(math.pi * k)); text(c, 'JOIN', 540, 300, 210, YEL, k=1)
    n = (since('join', 'two') > -.1) + (since('join', 'clicks') > -.05)
    for i in range(n): kk = pop('join', ('two', 'clicks')[i]); cursor(c, 640 + 210 * i, 600, 1.25 * kk)
def cursor(c, x, y, s): c.save(); c.translate(x, y); c.scale(max(.01, s), max(.01, s)); shape(c, [(0, 0), (0, 120), (30, 92), (54, 146), (82, 134), (58, 82), (98, 80)], WHITE, 6); [line(c, [(-14 - 26 * math.cos(a), -14 - 26 * math.sin(a)), (-14 - 56 * math.cos(a), -14 - 56 * math.sin(a))], 11, RED) for a in (.1, .8, 1.5)]; c.restore()
def a5(c, t, u, d):
    """Out: a mountain of windows."""
    dots(c, LILAC, mix(LILAC, WHITE, .2), t); ks = ('pages', 'clicks', 'options'); r = random.Random(3)
    for i in range(11):
        if since('leave') > .1 + .24 * i: x, y = 540 + (-260, 240, -90, 280, -290, 60, 250, -210, 120, -60, 20)[i], 1270 - 66 * i; kk = out_back((since('leave') - .1 - .24 * i) / .2, 2); c.save(); c.translate(x, y); c.rotate(r.uniform(-.12, .12)); c.scale(kk, kk); window(c, 0, 0, 430, 260, WHITE, (PINK, SKY, MINT, YEL)[i % 4]); line(c, [(-150, 10), (120, 10)], 15, mix(PLUM, WHITE, .65)); line(c, [(-150, 60), (40, 60)], 15, mix(PLUM, WHITE, .65)); c.restore()
        else: r.uniform(-.12, .12)
    k = clamp(since('leave') / d); penny(c, 540 + 70 * math.sin(t * 2), lerp(1330, 640, ease(k * 1.05)), .62, t, 'worry', 'sad', (0, -.9), walk=1, armL=150 + 20 * math.sin(t * 9), armR=150 - 20 * math.sin(t * 9))
    for w, s, y in (('pages', '4 PAGES', 180), ('clicks', '6 CLICKS', 180), ('options', '15 OPTIONS', 180)):
        i = ks.index(w)
        if since('leave', ('four', 'six', 'fifteen')[i]) > -.06 and (i == 2 or since('leave', ('six', 'fifteen')[i]) < -.06): text(c, s, 540, 230, 210, YEL, k=pop('leave', ('four', 'six', 'fifteen')[i]), rot=(-.04, .04, -.03)[i])
def ask(i):
    s_ = ('Are you sure?', 'Are you REALLY sure?', 'Are you really, REALLY sure?')[i]
    def f(c, t, u, d):
        burst(c, (SKY, YEL, RED)[i], mix((SKY, YEL, RED)[i], WHITE, .22), t * (1 + 2 * i)); z = (.86, 1.05, 1.25)[i] * out_back((t + .08) / .2, 2); sh = i * 5 * math.sin(t * 60)
        c.save(); c.translate(540 + sh, (800, 900, 920)[i]); c.scale(z, z); window(c, 0, 0, 820, 820, WHITE, PINK); eyes(c, 0, -110, 2.5, (0, .9), ('ok', 'worry', 'shock')[i], 1); mouth(c, 0, 70, 2.2, 'open'); rbox(c, -190, 290, 300, 120, GRN, 50, 10); text(c, 'STAY', -190, 290, 66); q = (1, .55, .26)[i]; rbox(c, 200, 290, 260 * q, 104 * q, mix(PLUM, WHITE, .75), 44 * q, 8 * q + 2); text(c, 'leave', 200, 290, 54 * q, PLUM, None); c.restore(); penny(c, 540, 1690, .62 - .07 * i, t, ('ok', 'worry', 'shock')[i], ('flat', 'sad', 'o')[i], (0, -1)); sz = (100, 92, 88)[i]
        w1, w2 = (s_, '') if i == 0 else (('Are you', 'REALLY sure?') if i == 1 else ('Are you really,', 'REALLY sure?')); text(c, w1, 540, 190 if w2 else 250, sz * (1 if w2 else 1.3)); text(c, w2, 540, 320, sz * 1.15, YEL) if w2 else None
    f.__name__ = f'ask{i}'; return f
def parcel(c, x, y, s, t, mood='ok', m='flat', shrug=0):
    """A cardboard box with a face. Nobody's logo."""
    c.save(); c.translate(x, y); c.scale(s, s); card = rgb('E0AE74')
    for k in (-1, 1): tube(c, [(k * 220, -190), (k * 300, -150 - 60 * shrug), (k * (330 + 20 * shrug), -120 - 190 * shrug)], 18, card); circ(c, k * (330 + 20 * shrug), -120 - 190 * shrug, 28, WHITE, 9); tube(c, [(k * 90, -20), (k * 90, 60)], 20, card)
    rbox(c, 0, -210, 470, 400, card, 26); shape(c, [(-50, -410), (50, -410), (50, -300), (-50, -300)], mix(card, WHITE, .5), 6, 8); eyes(c, 0, -230, 1.5, (math.sin(t * 1.7), 0), mood, t); mouth(c, 0, -120, 1.5, m); c.restore()
def b1(c, t, u, d):
    dots(c, SKY, mix(SKY, WHITE, .18), t); ground(c, 1330, rgb('2E8FE0')); parcel(c, 540, 1290, 1.25, t, 'ok', 'smile'); text(c, 'AMAZON', 540, 270, 210, YEL, k=pop('who', 'amazon'))
    if since('who', 'prime') > -.1: sign(c, 540, 520, 560, 190, 'PRIME', 150, pop('who', 'prime'), WHITE, -.04)
    penny(c, 160, 1350, .55, t, 'worry', 'sad', (.8, -.4)); shape(c, [(200, 1230), (330, 1190), (330, 1210), (210, 1252)], PLUM, 4, 0) if 0 else None
def b2(c, t, u, d):
    burst(c, LILAC, mix(LILAC, WHITE, .2), t, y=600); ground(c, 1330, rgb('8A66D9')); wood, w2 = rgb('B4733A'), rgb('8E5528'); shape(c, [(250, 760), (830, 760), (870, 1080), (210, 1080)], wood, 24); shape(c, [(200, 700), (880, 700), (880, 780), (200, 780)], w2, 20)
    q = max(0, math.sin(clamp(t / .4) * math.pi), math.sin(clamp((t - .5) / .4) * math.pi)); c.save(); c.translate(800, 560); c.rotate(-.75 * q); tube(c, [(0, 60), (-240, 60)], 26, w2); shape(c, [(-330, -30), (-190, -30), (-190, 135), (-330, 135)], wood, 26); shape(c, [(-342, 24), (-178, 24), (-178, 84), (-342, 84)], YEL, 10); c.restore()
    parcel(c, 270, 1290, .72, t, 'worry', 'flat'); penny(c, 830, 1345, .9, t, 'cross', 'flat', (-.7, 0), armL=95); text(c, 'IN COURT', 540, 290, 190, YEL, k=pop('who', 'government'))
def b3(c, t, u, d):
    """The bill."""
    burst(c, GRN, mix(GRN, WHITE, .2), t); ground(c, 1330, rgb('3C9B45')); k = since('pay', 'two'); n = int(clamp((k + .3) / 1.5) * 46); r = random.Random(4)
    for i in range(46):
        x, y = 540 + r.uniform(-380, 380) * (1 - (i // 9) * .15), 1290 - (i // 9) * 74; a = r.uniform(-.15, .15)
        if i < n: f = clamp((k + .3) / 1.5 * 46 - i, 0, 3) / 3; c.save(); c.translate(x, lerp(y - 900, y, ease(f))); c.rotate(a); rbox(c, 0, 0, 210, 100, mix(GRN, WHITE, .35), 16, 8); circ(c, 0, 0, 30, GRN, 7); text(c, '$', 0, 0, 40, WHITE, None); c.restore()
    if k > -.1: text(c, '$2,500,000,000', 540, 300, 150, YEL, k=pop('pay', 'two'))
    else: text(c, '2025', 540, 300, 260, WHITE, k=out_back((t + .1) / .25, 2))
def b4(c, t, u, d):
    dots(c, YEL, mix(YEL, WHITE, .35), t); ground(c, 1330, rgb('E9A92B')); parcel(c, 540, 1290, 1.35, t, 'ok', 'flat', out_back(ramp(t, .2, .5), 2)); sign(c, 540, 330, 900, 260, '"NOTHING WRONG"', 130, pop('pay', 'nothing'), WHITE, -.03)
def c1(c, t, u, d):
    """The trick: a wide way in, a tiny way out."""
    dots(c, PINK, mix(PINK, WHITE, .16), t); ground(c, 1330, rgb('C93A6C')); shape(c, [(90, 1330), (90, 650), (990, 650), (990, 1330)], WHITE, 50); k = since('trick', 'easy'); h = since('trick', 'hard')
    shape(c, [(140, 1330), (140, 790), (560, 790), (560, 1330)], GRN, 60); text(c, 'IN', 350, 730, 80, GRN, PLUM); shape(c, [(820, 1330), (820, 1240), (890, 1240), (890, 1330)], RED, 24, 8); text(c, 'OUT', 855, 1170, 54, RED, PLUM)
    if h < -.1: x = lerp(-140, 350, ease(clamp((k + .5) / .9))); penny(c, x, 1345, .95, t, 'happy', 'open', walk=1 if x < 345 else 0, armL=70, armR=70); text(c, 'EASY IN.', 540, 300, 200, YEL, k=pop('trick', 'easy')) if k > -.06 else text(c, 'THE TRICK', 540, 300, 180, WHITE, k=1)
    else: q = .05 * math.sin(t * 22); penny(c, 735 + 14 * abs(math.sin(t * 11)), 1345, .80, t, 'worry', 'sad', (.9, .6), rot=q + .08, armR=70, squash=.06 * abs(math.sin(t * 11))); text(c, 'HARD OUT.', 540, 300, 200, RED, WHITE, k=pop('trick', 'hard'))
def c2(c, t, u, d):
    """Clicks, and a purse that leaks."""
    burst(c, SKY, mix(SKY, WHITE, .2), t); n = min(9, int(t / .26) + 1)
    for i in range(n): cursor(c, 170 + 270 * (i % 3) + 20, 330 + 200 * (i // 3), 1.15 * out_back((t - .26 * i) / .2, 2.2))
    g = since('trick', 'keep') > -.1; penny(c, 540, 1350, 1.15, t, 'worry' if not g else 'shock', 'sad' if not g else 'o', (0, -.6), armL=20, armR=20, squash=.10 * ease(ramp(t, 1.0, 2.4)))
    if g:
        for i in range(5): q = (t * 1.3 + i / 5) % 1; x = 540 + (-1) ** i * (130 + 330 * q); y = 1010 - 260 * math.sin(math.pi * q) + 250 * q; circ(c, x, y, 40, YEL, 8); text(c, '$', x, y, 42, PLUM, None)
        text(c, 'STILL PAYING', 540, 230 - 40, 150, RED, WHITE, k=pop('trick', 'keep'))
def d1(c, t, u, d):
    dots(c, MINT, mix(MINT, WHITE, .25), t); ground(c, 1330, rgb('21A98A')); shape(c, [(560, 1330), (560, 560), (960, 560), (960, 1330)], WHITE, 50); shape(c, [(610, 1330), (610, 700), (910, 700), (910, 1330)], GRN, 50); text(c, 'WAY IN', 760, 630, 70, GRN, PLUM); q = ease(ramp(t, .5, .9)); penny(c, 280, 1345, .95, t, 'ok', 'flat', (lerp(.8, -.2, q), lerp(0, -.8, q)), armR=lerp(20, 150, q), armL=20); k = pop('tip', 'way')
    if k: c.save(); c.translate(330, 420); c.scale(k, k); rbox(c, 0, 0, 460, 170, RED, 40, LW, 14); text(c, 'EXIT?', 0, 0, 130); c.restore()
def e1(c, t, u, d):
    burst(c, PINK, mix(PINK, WHITE, .16), t); door(c, 540, 1330, 1.35, face_='happy', t=t); sign(c, 540, 330, 860, 230, 'THE ILIAD', 170, 1, YEL, .04 * math.sin(t * 9)); penny(c, 150, 1500 - 150, .62, t, 'worry', 'flat', (.8, -.7))
def e2(c, t, u, d):
    """Run, and end where the film began."""
    dots(c, SKY, mix(SKY, WHITE, .18), t + 1); ground(c, 1330, rgb('2E8FE0')); door(c, 690, 1330, 1.25, face_='cross', t=t); k = ramp(t, .05, .75); penny(c, lerp(300, -260, k * k), 1345, 1.0, t * 1.9, 'shock', 'o', (-.8, 0), walk=1.1, rot=-.16, armL=100, armR=100); [line(c, [(lerp(420, 60, k) + 60 * i, 1040 + 90 * i), (lerp(560, 200, k) + 60 * i, 1040 + 90 * i)], 14, WHITE) for i in range(3)] if k < 1 else None; text(c, 'RUN!', 540, 300, 260, YEL, k=pop('end', 'run'), rot=-.05)
SHOTS = [(0, a1), (A('hook', 'secret') - .25, a2), (S0('war') - .05, a3), (S0('join') - .08, a4), (S0('leave') - .08, a5), (S0('p1') - .06, ask(0)), (S0('p2') - .06, ask(1)), (S0('p3') - .06, ask(2)), (S0('who') - .08, b1), (A('who', 'at') - .08, b2), (S0('pay') - .08, b3), (A('pay', 'and', 2) - .08, b4), (S0('trick') - .08, c1), (A('trick', 'every') - .08, c2), (S0('tip') - .08, d1), (S0('end') - .08, e1), (A('end', 'run') - .10, e2)]
SHOTS = [(round(a * 30) / 30, f) for a, f in SHOTS]; STARTS = [a for a, _ in SHOTS] + [TOTAL]; CH = captions(L)
def draw(c, t):
    NOW[0] = t; i = max(k for k, a in enumerate(STARTS[:-1]) if a <= t + 1e-4); a, b = STARTS[i], STARTS[i + 1]; q = t - a; c.save()
    if i and q < .13 and not SHOTS[i][1].__name__.startswith('ask'): z = lerp(1.10, 1, out_cubic((q + .033) / .16)); c.translate(CX, H / 2); c.scale(z, z); c.translate(-CX, -H / 2)
    SHOTS[i][1](c, q, clamp(q / (b - a)), b - a); c.restore(); draw_caps(c, CH, t)
if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'info': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]; print(TOTAL)
    if m == 'sheet': w = [float(x) for x in sys.argv[2].split(',')]; stills(draw, [a + (b - a) * q for a, b in zip(STARTS, STARTS[1:]) for q in w], 'out/_mt.jpg', 6, .30)
    if m == 'render': render(draw, TOTAL, sys.argv[2], *(float(x) for x in sys.argv[3:5]))
