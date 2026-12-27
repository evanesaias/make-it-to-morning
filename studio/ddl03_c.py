"""DL03, part c: the seventh of November. Tubby is a real dog who died: no jokes about him."""
from ddl03_base import *
PH = lambda key, word=None, n=1, off=0: since(key, word, n) / 5 + off          # the twist takes five seconds there and back, as it really did
def s_break(c, t, u, d): sky(c, 'storm', t); shore(c, 800); sea(c, 800, t, 28, 3); bridge(c, 330, 1590, 620, t, amp=32, nodes=8, scale=1.1, tower=370, hz=.62); gust(c, t, 80, 760, 10, 1400); chapter(c, t, 42, 'NOVEMBER 7')
def s_brown(c, t, u, d):
    k = since('fiv2', 'walks') > -.1; sky(c, 'storm', t); q = 20 * sin(t * 3)
    if not k: grounds(c, 860); booth(c, 1280, 900, 1.35, t=t, mouth='flat', look=(-1, 0), armL=(80, 10)); hl, hr = who(c, 'brown', 620, 1010, 660, armR=(86, 6), look=(1, 0), mouth='smile'); disc(c, hr[0] + 24, hr[1] - 14, 24, STEEL, 14, sh=.6); label(c, '10 CENTS', 620, 220, 90, LEMON, NAVY, -.03)
    else: sea(c, 840, t, 24, 3); wall(c, -80, 2000, 640 + q, 130); slab(c, -80, 612 + q, 2000, 644 + q, ROAD, sh=.8); who(c, 'brown', lerp(300, 1300, u), 616 + q, 480, walk=sin(t * 7), armL=(30, 20), armR=(30, 20), lean=.10, mouth='grin', look=(1, -.2)); gust(c, t, 120, 580, 7, 1300)
def s_fun(c, t, u, d): sky(c, 'storm', t); gust(c, t, 100, 900, 8, 1500, .7); a = .10 * sin(t * 4); cut(c, [(520, 1140), (580, 850), (760, 740), (1160, 740), (1340, 850), (1400, 1140)], LEMON, sh=1.4, sd=1); face(c, 960, 460, 240, SKINS[1], hair='curls', haircol=rgb('8A4B24'), mouth=talkm(t, 'grin', t < S1('bro1') - S0('bro1')), brow=-.6, tilt=a)
def s_car(c, t, u, d): sky(c, 'storm', t); q = 18 * sin(t * 3); sea(c, 850, t, 24, 3); wall(c, -80, 2000, 690 + q, 130); slab(c, -80, 662 + q, 2000, 694 + q, ROAD, sh=.8); car(c, lerp(-200, 1250, out_cubic(u * 1.05)), 668 + q, 1.25, RED, .02 * sin(t * 3), t, 'coat', dog=True, load=True); gust(c, t, 100, 440, 6, 1300, .8)
def s_tubby(c, t, u, d):
    sheet(c, FOG2, 'dots'); [slab(c, 250 + 6 * i, 130 + 4 * i, 1670 - 6 * i, 880, q, sh=1.2 - i, sd=i + 1, edge=1 - i) for i, q in enumerate((RED, shade(RED, .10)))]; cut(c, [(430, 760), (520, 220), (1400, 220), (1490, 760)], FOG, sh=-.5, sd=3, edge=0); [cloud_ for cloud_ in ()]; spaniel(c, 960, 470 + 5 * sin(t * 3), 2.0, look=(.3 * sin(t * .9), 0), t=t, pant=since('fiv4', 'called') > 0); slab(c, 380, 740, 1540, 900, RED, sh=1, sd=4); (label(c, 'TUBBY', 960, 820, 110, CREAM, NAVY) if since('fiv4', 'tubby') > -.1 else None)
def s_1003(c, t, u, d): sky(c, 'storm', t); gust(c, t, 100, 900, 9, 1300, .6); k = out_back(ramp(t, 0, .35), 1.4); clock(c, 620, 480, 280, 10, 3, k); gauge(c, 1300, 480, 270, 42, shake=.8, t=t, k=k)
def s_side(c, t, u, d): sky(c, 'storm', t); shore(c, 800); sea(c, 800, t, 28, 3); k = ease(ramp(t, 0, .7)); bridge(c, 330, 1590, 600, t, amp=32 * (1 - k), nodes=8, tw=240 * k, ph=.02 + t / 5, scale=1.15, tower=370, hz=.62); gust(c, t, 80, 740, 10, 1400)
def s_seesaw(c, t, u, d): sky(c, 'storm', t); sea(c, 560, t, 30, 3); r = Road(t, tw=.62, ph=.05 + t / 5); r.draw(c, .08); x, y, h, a = r.put(5.0, -.40); carback(c, x, y, h / 540, RED, a, dog=True); gust(c, t, 80, 600, 7, 1500, .6)
def s_28(c, t, u, d):
    sky(c, 'storm', t); sea(c, 850, t, 28, 3); a = -.70 * sin(clamp(t / 1.25) * pi / 2) if t < 1.6 else -.70 * cos((t - 1.6) * 2 * pi / 5); section(c, 900, 500, 1.0, a); gust(c, t, 160, 780, 6, 1400, .6)
    if since('fiv5', 'twenty') > -.1: y0, y1 = 500 - 396 * sin(.70) , 500 + 396 * sin(.70); line(c, [(1480, y0), (1480, y1)], 9, LEMON); [line(c, [(1450, y), (1510, y)], 9, LEMON) for y in (y0, y1)]; label(c, '28 FEET', 1660, 500, 92, LEMON, NAVY)
def s_five(c, t, u, d):
    sky(c, 'storm', t); sea(c, 560, t, 30, 3); r = Road(t, tw=.70, ph=.30 + t / 5, vx=960); r.draw(c, .08); x, y, h, a = r.put(5.0, -.40); carback(c, x, y, h / 540, RED, a, dog=True); gust(c, t, 80, 600, 7, 1500, .6)
    label(c, '5 SECONDS', 1480, 300, 96, CREAM, RED, .03) if since('fiv5', 'five') > -.1 else None
def crawler(c, x, y, s, t, rot=0, look=(0, 0)):
    """Leonard Coatsworth on his hands and knees."""
    w = WHO['coat']; q = sin(t * 5) * 26
    with At(c, x, y, s, rot): strip(c, -150, -150, -190 + q, -10, 70, IRON, 60, sh=.6); strip(c, -190 + q, -14, -300 + q, -20, 58, IRON, 50, sh=.6); strip(c, -110, -150, -110 - q, -10, 70, shade(IRON, .2), 60, sh=.6); strip(c, -110 - q, -14, -220 - q, -20, 58, shade(IRON, .2), 50, sh=.6); cut(c, [(-200, -200), (-140, -262), (110, -280), (150, -220), (120, -150), (-170, -130)], w['coat'], sh=1, sd=1); strip(c, 100, -220, 130 + q, -16, 56, shade(w['coat'], .1), 46, sh=.6); disc(c, 140 + q, -14, 32, w['skin'], 9, sh=.5); strip(c, 60, -210, 60 - q, -16, 56, w['coat'], 46, sh=.6); disc(c, 70 - q, -14, 32, w['skin'], 9, sh=.5); face(c, 196, -270, 84, w['skin'], hair='rim', haircol=BROWN, glasses=True, mouth='gasp', look=look, tilt=.12); cut(c, [(104, -276), (176, -206), (236, -196), (226, -132), (110, -140)], w['coat'], sh=.4, sd=7)
def s_coa(c, t, u, d):
    sky(c, 'storm', t); a = .24 * sin(2 * pi * (.08 + t / 5)); 
    with At(c, 960, 760, 1, a):
        slab(c, -1500, 0, 1500, 700, ROAD, sh=1, sd=1); slab(c, -1500, -40, 1500, 40, FOG2, sh=1, sd=2)
        for i in range(5):
            k = clamp((t - .25 * i) / .3); r = random.Random(i + 4); x0 = -700 + 330 * i; P = [(x0 + 34 * j * (1 if i % 2 else -1) + r.uniform(-20, 20), 30 + 60 * j) for j in range(7)]; (line(c, P[:max(2, int(7 * k))], 10, INKY, .85) if k > 0 else None)
        crawler(c, 0, 10, 1.25, t, look=(.6, .5))
    gust(c, t, 80, 600, 7, 1500, .6)
def s_reach(c, t, u, d): sky(c, 'storm', t); sea(c, 560, t, 30, 3); r = Road(t, tw=.60, ph=.12 + t / 5); r.draw(c, .08, cracks=.4); x, y, h, a = r.put(6.4, -.35); carback(c, x, y, h / 540, RED, a, dog=True); x, y, h, a = r.put(2.9, .30); 
def s_reach2(c, t, u, d):
    s_reach(c, t, u, d); r = Road(t, tw=.60, ph=.12 + t / 5); x, y, h, a = r.put(3.0, .28)
    with At(c, x, y, 1, a): who(c, 'coat', 0, 0, 430, back=True, hat=None, tie=None, shirt=None, armL=(150, -30), armR=(100, 30), lean=-.2 + .1 * sin(t * 6))
def s_crawl(c, t, u, d):
    sky(c, 'storm', t); a = .20 * sin(2 * pi * (.55 + t / 5)); sea(c, 900, t, 28, 3)
    with At(c, 960, 700, 1, a): wall(c, -1500, 1500, 20, 150); slab(c, -1500, -14, 1500, 22, ROAD, sh=.8); [strip(c, x - (t * 90) % 420, -10, x - (t * 90) % 420, -330, 18, BR3, sh=.5) for x in range(-1260, 1700, 420)]; crawler(c, -150 + 130 * u, -14, .95, t, look=(.6, 0))
    gust(c, t, 80, 600, 7, 1500, .6)
def vanback(c, x, y, s, k):
    """The delivery van from behind. k: how far it has gone over on its side."""
    with At(c, x + 150 * s, y, s, 0):
        with At(c, 0, 0, 1, pi / 2 * k): 
            [slab(c, a - 32, -70, a + 32, 0, IRON, sh=.5, sd=1) for a in (-262, -38)]; slab(c, -300, -400, 0, -36, PINE, sh=1.2, sd=2); slab(c, -276, -370, -154, -90, shade(PINE, .12), sh=.4, sd=3); slab(c, -146, -370, -24, -90, shade(PINE, .12), sh=.4, sd=4); [slab(c, a, -340, a + 72, -250, FOG, sh=0, edge=0, sd=5) for a in (-252, -122)]; box(c, -150, -46, 320, 22, STEEL, sh=.5); label(c, 'DELIVERY', -150, -180, 50, CREAM, PINE, sh=.3)
def s_van(c, t, u, d):
    sky(c, 'storm', t); a = .16 * sin(2 * pi * (.05 + t / 5)); k = ease(ramp(t, .1, .7)); sea(c, 900, t, 28, 3)
    with At(c, 960, 700, 1, a): wall(c, -1500, 1500, 20, 150); slab(c, -1500, -14, 1500, 22, ROAD, sh=.8); vanback(c, -560, -14, 1.0, k); [who(c, n, 250 + 230 * i, -14, 430, armL=(130, 20), armR=(130, 20), mouth='gasp', hat=None, lean=-.05) for i, n in enumerate(('work', 'lady')) if since('fiv7', 'two') > -.2]; g = ease(ramp(since('fiv7', 'fetched'), -.5, .4)); (car(c, 1350 - 520 * g, -14, .95, LEMON, t=t, flip=True) if g > 0 else None)
def s_except(c, t, u, d): sky(c, 'storm', t); sea(c, 560, t, 30, 3); r = Road(t, tw=.55, ph=.02 + t / 5); r.draw(c, .15, cracks=.5); x, y, h, a = r.put(5.4, -.34); carback(c, x, y, h / 540, RED, a, dog=True)
def s_photo(c, t, u, d):
    sky(c, 'storm', t); a = .20 * sin(2 * pi * (.10 + t / 5)); k = since('fiv9', 'turn') > -.5; sea(c, 900, t, 28, 3)
    with At(c, 960, 700, 1, a): wall(c, -1500, 1500, 20, 150); slab(c, -1500, -14, 1500, 22, ROAD, sh=.8); x = lerp(560, 120, clamp(t / 2)) if not k else lerp(120, 700, ramp(since('fiv9', 'turn'), -.5, 1.6)); hl, hr = who(c, 'photo', x, -14, 480, flip=not k, walk=sin(t * 8), armL=(70, 10), armR=(100, 10), lean=(-.16 if not k else .14), mouth='gasp'); box(c, hl[0], hl[1] - 10, 74, 54, IRON, sh=.7); disc(c, hl[0], hl[1] - 8, 20, STEEL, 12, sh=.3); car(c, -520, -14, .85, RED, t=0, dog=True)
    gust(c, t, 80, 560, 7, 1500, .6)
def s_prof(c, t, u, d):
    sky(c, 'storm', t); sea(c, 560, t, 30, 3); r = Road(t, tw=.55, ph=.05 + t / 5, vx=960); r.draw(c, .08, cracks=.5); x, y, h, a = r.put(7.4, -.55); carback(c, x, y, h / 540, RED, a, dog=True); z = lerp(2.4, 5.2, ease(u)); x, y, h, a = r.put(z, 0)
    if since('fiv9', 'line') > -.1: p, q = r(1.3, 0), r(14, 0); line(c, [(p[0], p[1]), (q[0], q[1])], 12, LEMON, .9)
    with At(c, x, y, 1, a * .25): who(c, 'prof', 0, 0, 1500 / z, back=True, tie=None, shirt=None, walk=sin(t * 7), armL=(70, 10), armR=(70, 10))
def s_hand(c, t, u, d):
    sheet(c, FOG2, 'dots'); a = .10 * sin(2 * pi * t / 5); k = ease(ramp(t, 0, .8)); b = since('fiv9', 'bit') > -.12
    with At(c, 960, 520, 1.05, a): cut(c, [(-640, 420), (-560, -330), (560, -330), (640, 420)], RED, sh=1.4, sd=1); cut(c, [(-460, 260), (-380, -270), (380, -270), (460, 260)], DEEP, sh=-.5, sd=3, edge=0); spaniel(c, -90, 10 + 4 * sin(t * 30) * (not b), 1.7, look=(.7, .1), t=t, sad=1.0); slab(c, -560, 230, 560, 460, RED, sh=1, sd=4); q = 0 if not b else 130 * out_cubic((since('fiv9', 'bit') + .12) / .25); strip(c, 900 + q, -40, lerp(820, 330, k) + q, 40, 130, TWEED, 105, sh=1.1, tex='grid'); [strip(c, lerp(800, 290, k) + q, 40 + 26 * (i - 1.5), lerp(690, 190, k) + q, 44 + 32 * (i - 1.5), 25, SKINS[0], 21, sh=.5) for i in range(4)]; disc(c, lerp(810, 300, k) + q, 42, 60, SKINS[0], 13, sh=.7)
def s_notime(c, t, u, d): sky(c, 'storm', t); gust(c, t, 100, 900, 9, 1500, .6); clock(c, 960, 480, 330, 11, 1 + clamp(u)); 
def s_fallroad(c, t, u, d):
    sky(c, 'storm', t); shore(c, 800); k = ramp(t, .9, 2.3); q = k * k; bridge(c, 330, 1590, 560, t, tw=250 * (1 - .7 * min(1, k * 3)), ph=.2 + t / 5 if k <= 0 else .38, scale=1.15, tower=340, gone=.24 if t > .9 else 0)
    if 0 < t - .9 and k < 1: 
        with At(c, 960, 575 + 420 * q, 1, .25 * q): slab(c, -150, -16, 150, 8, ROAD, sh=1, sd=1); wall(c, -150, 150, 8, 26)
    splash(c, 960, 840, 250, 440, ramp(t, 2.0, 2.9), 3); sea(c, 800, t, 28, 3)
    gust(c, t, 80, 500, 6, 1400, .6)
def s_rest(c, t, u, d):
    k = ramp(t, .3, 2.0); sky(c, 'storm', t); shore(c, 800); bridge(c, 330, 1590, 560, 0, scale=1.15, tower=340, gone=lerp(.24, .97, ease(k)))
    for i in range(6):
        q = clamp((t - .4 - .22 * (i // 2)) / 1.1); e = -1 if i % 2 else 1; X = 960 + e * (210 + 150 * (i // 2))
        if 0 < q < 1:
            with At(c, X, 575 + 460 * q * q, 1, e * .5 * q): slab(c, -70, -16, 70, 8, ROAD, sh=1, sd=i); wall(c, -70, 70, 8, 26)
    for i in range(6): splash(c, 960 + (-1 if i % 2 else 1) * (210 + 150 * (i // 2)), 840, 120, 270, ramp(t, 1.25 + .22 * (i // 2), 2.2 + .22 * (i // 2)), i + 5)
    sea(c, 800, t, 28, 3)
def s_after(c, t, u, d): sky(c, 'fog', t); shore(c, 800); bridge(c, 330, 1590, 560, 0, scale=1.15, tower=340, gone=.97); sea(c, 800, t, 10, .5)
def s_written(c, t, u, d):
    sheet(c, rgb('8FA3AE'), 'dots'); k = ease(ramp(since('fiv12', 'one'), -.1, .6)); strip(c, -60, 236, 1980, 236, 110, CORAL, sh=1.2); [disc(c, a, 236, 15, INKY, 10, sh=0, edge=0) for a in (240, 360, 480, 1440, 1560, 1680)]; disc(c, 960, 316, 58, STEEL, 18, sh=.8); disc(c, 960, 316, 36, CORAL, 14, sh=0, edge=0); disc(c, 960, 590, 250, LEMON, 30, sh=1.6, sd=3); disc(c, 960, 590, 214, shade(LEMON, .08), 30, sh=-.3, edge=0)
    c.save(); c.rectangle(700, 380, 520 * k, 420); c.clip(); ink(c, 'TUBBY', 960, 640, 150, BROWN); c.restore(); (ink(c, 'NOVEMBER 7, 1940', 960, 716, 42, BROWN) if since('fiv12', 'written') > -.1 else None)
SHOTS_c = [(S0('fiv1') - .4, s_break), (S0('fiv2') - .1, s_brown), (S0('bro1') - .1, s_fun), (S0('fiv4') - .1, s_car), (A('fiv4', 'in') - .1, s_tubby), (S0('fiv5') - .1, s_1003), (A('fiv5', 'the', 2) - .15, s_side), (A('fiv5', 'road') - .3, s_seesaw), (A('fiv5', 'one') - .1, s_28), (A('fiv5', 'and') - .1, s_five),
 (S0('coa1') - .1, s_coa), (S0('fiv7') - .1, s_reach2), (A('fiv7', 'so') - .1, s_crawl), (A('fiv7', 'delivery') - .3, s_van), (S0('fiv8') - .1, s_except), (S0('fiv9') - .1, s_photo), (A('fiv9', 'then') - .1, s_prof), (A('fiv9', 'he', 2) - .1, s_hand), (S0('fiv10') - .1, s_notime), (S0('fiv11') - .1, s_fallroad), (A('fiv11', 'minutes', 2) - .1, s_rest), (S0('fiv12') - .3, s_after), (A('fiv12', 'one') - .15, s_written)]
SLIDES_c = dict(s_break=(-1, 0), s_car=(1, 0))
