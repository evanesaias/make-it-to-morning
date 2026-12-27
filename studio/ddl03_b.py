"""DL03, part b: fifty miles an hour, and a wind that comes out of a machine."""
from ddl03_base import *
from ddl03_a import flags, heads
def s_autumn(c, t, u, d): sky(c, 'storm', t); shore(c, 800, mix(PINE, CORAL, .25)); sea(c, 800, t, 30, 3); bridge(c, 330, 1590, 620, t, amp=30, nodes=6, scale=1.1, tower=370, hz=.5); gust(c, t, 80, 760, 11, 1700); leaves(c, t, 18, 1300); chapter(c, t, 50, 'THE STORM')
def s_stands(c, t, u, d): sky(c, 'storm', t); sea(c, 560, t, 24, 3); r = Road(t, gal=260, hz=.5); r.draw(c, .12); gust(c, t, 80, 560, 8, 1700); leaves(c, t, 10, 1300); (label(c, 'STILL STANDING', 960, 330, 110, CREAM, PINE, -.02) if since('thr1', 'stands') > -.1 else None)
def s_jacks(c, t, u, d):
    sky(c, 'fog', t); q = 46 * sin(t * 2.6); slab(c, 1180, -60, 1420, 1140, BR, sh=1.5, sd=1); [slab(c, 1150, y, 1450, y + 40, shade(BR, .12), sh=.7, sd=i) for i, y in enumerate((120, 760))]
    with At(c, 0, q): wall(c, -80, 1010, 430, 190); slab(c, -80, 396, 1040, 432, ROAD, sh=.8)
    strip(c, 1000, 520 + q, 1110, 530 + q * .5, 46, STEEL, sh=.8); strip(c, 1090, 530 + q * .5, 1210, 540, 84, LEMON, sh=1); disc(c, 1204, 540, 40, IRON, 14, sh=.7); disc(c, 1000, 520 + q, 34, IRON, 14, sh=.7)
    if since('thr2', 'no') > -.1: label(c, 'NO DIFFERENCE', 640, 250, 100, CORAL, CREAM, -.03)
def s_ties(c, t, u, d):
    k = clamp((since('thr2', 'snapped') + .06) / .5); sky(c, 'storm' if since('thr2', 'on') > -.1 else 'fog', t); grounds(c, 800); q = (16 if k <= 0 else 46) * sin(t * 2.8)
    with At(c, 0, q): wall(c, -80, 2000, 250, 130); slab(c, -80, 220, 2000, 254, ROAD, sh=.8)
    for i, x in enumerate((480, 1330)):
        slab(c, x - 130, 760, x + 130, 900, FOG2, sh=1.2, sd=i); ink(c, '50 TONS', x, 852, 56, NAVY); disc(c, x, 762, 26, IRON, 12, sh=.6)
        if i == 0 or k <= 0: line(c, [(x + 5, 386 + q + 6), (x + 5, 764)], 15, INKY, .25); line(c, [(x, 380 + q), (x, 756)], 13, IRON)
        else: r = lerp(0, 1, out_cubic(k)); P = [(x + (240 * r) * sin(j / 9 * 3 + t * 6 * (1 - r)), 756 - 150 * j / 9 * (1 - .5 * r)) for j in range(10)]; line(c, P, 13, IRON); line(c, [(x, 380 + q), (x + 60 * r * sin(t * 5), 520 + q)], 13, IRON); (letters(c, 'SNAP', x + 200, 560, 150, CORAL, 1, -.1) if k < 2 else None)
    if since('thr2', 'on') > -.1: gust(c, t, 420, 740, 5, 1500, .8); label(c, 'NOVEMBER 1', 900, 610, 80, CREAM, NAVY, -.02)
def s_updown(c, t, u, d): sky(c, 'fog', t); sea(c, 560, t); r = Road(t, gal=420, hz=.42); r.draw(c); [(lambda x, y, h, a: carback(c, x, y, h / 560, q, a, face_=True))(*r.put(z, l)) for z, l, q in ((8.5, -.45, PINE), (4.2, .45, LEMON))]; [arrow(c, 250, 480 - e * 130 + 26 * sin(t * 2.6), 190, 90, CORAL, -e * pi / 2) for e in (1, -1)]
def s_bank(c, t, u, d): sky(c, 'sun', t); grounds(c, 860); ridge(c, 930, ROAD, 4, 900, 0, sd=6); billboard(c, 960, 490, 1.08); car(c, -300 + 420 * t, 1010, .8, RED, 0, t, 'gent')
def policy(c, x, y, s, rot=0): 
    with At(c, x, y, s, rot): slab(c, -260, -330, 260, 330, CREAM, sh=1.2, sd=3); slab(c, -260, -330, 260, -230, PINE, sh=0, edge=0, sd=4); ink(c, 'INSURANCE', 0, -252, 72, CREAM); ink(c, 'ONE BRIDGE', 0, -120, 78, NAVY); ink(c, '$800,000', 0, 40, 104, RED); [line(c, [(-200, 100 + 40 * i), (200 - 90 * (i == 3), 100 + 40 * i)], 5, BROWN, .4) for i in range(4)]; disc(c, 150, 240, 50, CORAL, 14, sh=.5)
def s_sign(c, t, u, d): sky(c, 'sun', t); z = 1 + .05 * u; c.translate(960 * (1 - z), 480 * (1 - z)); c.scale(z, z); billboard(c, 960, 500, 1.52)
def s_agent(c, t, u, d): sheet(c, rgb('B8A7C0'), 'lines'); desk(c, 850); hl, hr = who(c, 'agent', 560, 1100, 860, armR=(84, 12), mouth='grin', look=(.6, .1)); policy(c, 1260, 470 + 900 * (1 - out_cubic(ramp(t, .5, .9))), 1.15, .04)
def s_idea(c, t, u, d):
    sheet(c, rgb('B8A7C0'), 'lines'); slab(c, 860, 110, 1800, 720, CREAM, sh=1, sd=1); c.save(); c.rectangle(884, 134, 892, 562); c.clip(); c.translate(884, 80); c.scale(.465, .60); sky(c, 'sun', t); shore(c, 860); sea(c, 860, t); bridge(c, 330, 1590, 640, 0, scale=1.6, tower=420); c.restore(); desk(c, 850); k = since('thr5', 'idea') > -.1; who(c, 'agent', 470, 1100, 860, back=False, armL=(44, 118) if k else (12, 0), look=((.9, -.1) if not k else (0, -.7)), mouth='smile' if k else 'flat', brow=.6 if k else 0)
    if k: light(c, 470, 210, 170, LAMP, .8); disc(c, 470, 200, 48, LAMP, 16, sh=.7); slab(c, 446, 240, 494, 276, STEEL, sh=.5)
def s_pocket(c, t, u, d):
    sheet(c, rgb('B8A7C0'), 'lines'); desk(c, 760); k = ease(ramp(t, .2, 1.1)); slab(c, 640, 380, 1280, 800, PINE, sh=1.5, sd=1); slab(c, 620, 340, 1300, 420, shade(PINE, .15), sh=1, sd=2); slab(c, 800, 370, 1120, 388, INKY, sh=0, edge=0); label(c, 'MY ACCOUNT', 960, 600, 96, LEMON, NAVY)
    c.save(); c.rectangle(0, 0, W, 380); c.clip(); y = lerp(60, 520, k); slab(c, 820, y - 130, 1100, y + 130, rgb('CFE3C4'), sh=.9, sd=5); ink(c, 'PREMIUM', 960, y + 18, 60, PINE); c.restore()
    if t < 1.2: fist(c, 1130, lerp(60, 420, k) - 60, 1.1, sleeve=PINE, rot=2.6)
    if since('thr5', 'told') > -.1: hx = 1590; face(c, hx, 420, 130, SKINS[0], hair='side', haircol=INKY, tash=True, look=(-.6, 0), blink=False, brow=.6); strip(c, hx, 640, hx, 500, 40, SKINS[0], sh=.8); fist(c, hx + 6, 660, .9, sleeve=PINE)
def s_when(c, t, u, d):
    sheet(c, rgb('D9C3A5'), 'lines'); slab(c, -60, 900, W + 60, H + 60, WOOD2, sh=1, sd=1); slab(c, 640, 560, 1500, 610, WOOD, sh=1.2, sd=2); [slab(c, x, 610, x + 40, 930, shade(WOOD, .15), sh=.7, sd=i) for i, x in enumerate((690, 1410))]
    strip(c, 560, 700, 780, 520, 96, IRON, 80, sh=1); strip(c, 780, 520, 1010, 548, 80, IRON, 70, sh=1); cut(c, [(990, 560), (990, 440), (1060, 430), (1070, 560)], INKY, sh=.9); slab(c, 330, 460, 420, 900, CORAL, sh=1, sd=5); slab(c, 330, 760, 660, 850, CORAL, sh=1, sd=6); who(c, 'agent', 540, 960, 700, legless=True, armL=(140, 60), armR=(140, 60), mouth='smile', blink=True, lean=-.10); [box(c, 1250 + 14 * i, 545 - 20 * i, 200, 16, (LEMON, PINE, CORAL)[i], .02 * i, sh=.6) for i in range(3)]
# ---- a fan ----
def s_fan(c, t, u, d): lab(c, t); fan(c, 1100, 470, 1.35, t); slab(c, 1040, 780, 1160, 900, IRON, sh=1); slab(c, 860, 880, 1340, 930, IRON, sh=1.2); gust(c, t, 260, 700, 6, 1100, .8); chapter(c, t, None, 'THE MODEL')
def s_model(c, t, u, d):
    lab(c, t); model(c, 520, 1460, 500, 0); who(c, 'prof', 210, 1030, 700, armR=(60, 60), look=(1, 0), mouth='smile'); k = on('fou1', 'fifty', .5)
    if k > 0: x1 = lerp(150, 1840, k); slab(c, 150, 760, x1, 826, LEMON, sh=1, sd=2); [line(c, [(150 + 62.6 * i, 760), (150 + 62.6 * i, 784 if i % 5 else 800)], 4, BROWN) for i in range(28) if 150 + 62.6 * i < x1]; (label(c, '54 FEET', 1000, 260, 110, CREAM, NAVY, -.02) if k > .9 else None)
def s_onn(c, t, u, d): lab(c, t); k = ease(ramp(t, .3, 1.4)); fan(c, 250, 480, .95, t * k); slab(c, 210, 690, 290, 850, IRON, sh=1); model(c, 760, 1520, 500, t, amp=26 * ease(ramp(t, 1.0, 1.9))); gust(c, t, 330, 640, 5, 900, .8 * k)
def s_twist(c, t, u, d): lab(c, t); fan(c, 250, 480, .95, t); slab(c, 210, 690, 290, 850, IRON, sh=1); k = ease(ramp(since('fou2', 'twists'), -.7, .2)); model(c, 760, 1520, 500, t, amp=26 * (1 - k), tw=150 * k, per=2.4); gust(c, t, 330, 640, 5, 900, .8)
def s_watch(c, t, u, d):
    sheet(c, rgb('D9D2BC'), 'grid'); q = 26 * sin(t * 2.6); sk = WHO['prof']; face(c, 1230, 470, 270, sk['skin'], hair='side', haircol=sk['haircol'], mouth=talkm(t, 'flat', t < S1('far1') - S0('far1')), brow=-1, look=(-.9, .3), glasses=True); cut(c, [(760, 1140), (840, 860), (1060, 760), (1400, 760), (1640, 860), (1720, 1140)], TWEED, sh=1.4, sd=1, tex='grid'); cut(c, [(1130, 760), (1230, 860), (1330, 760)], WHITE, sh=.3)
    cut(c, [(x, 760 + 80 * sin(x / 230 + .5) * sin(t * 2.6)) for x in range(-60, 1000, 40)] + [(x, 800 + 80 * sin(x / 230 + .5) * sin(t * 2.6)) for x in range(980, -61, -40)], BR, sh=1.3, jit=0, sd=4); cut(c, [(x, 760 + 80 * sin(x / 230 + .5) * sin(t * 2.6)) for x in range(-60, 1000, 40)] + [(x + 20, 720 - 80 * sin(x / 230 + .5) * sin(t * 2.6)) for x in range(980, -61, -40)], ROAD, sh=.3, jit=0, sd=5)
def s_date(c, t, u, d):
    lab(c, t); k = out_back(ramp(t, .05, .35), 1.5); [box(c, 560, 470 + 6 * i, 560, 640, shade(CREAM, .06 * (3 - i)), .01 * i, sh=.8, sd=i) for i in range(3)]; slab(c, 280, 150, 840, 290, CORAL, sh=.6, sd=4); ink(c, 'NOVEMBER', 560, 254, 100, CREAM); ink(c, '2', 560, 700, 400 * max(.1, k), NAVY); who(c, 'prof', 1380, 1040, 860, armR=(120, 20), armL=(40, 40), mouth='smile', look=(-.4, 0)); 
def s_holes(c, t, u, d): sky(c, 'fog', t, False); sea(c, 830, t); wall(c, 120, 1800, 380, 280, holes=ramp(since('fou4', 'cut'), 0, 1.3)); slab(c, 60, 344, 1860, 384, ROAD, sh=1); gust(c, t, 430, 610, 3, 700, .85)
def s_shield(c, t, u, d): sky(c, 'fog', t, False); sea(c, 830, t); section(c, 960, 480, 1.35, 0, 'shield', ease(ramp(since('fou4', 'curved'), -.2, .4))); q = ramp(since('fou4', 'wind'), -.3, .3); r = random.Random(3); [line(c, [(x, 480 + e * (lerp(56, 200 + 46 * j, clamp(1 - abs(x - 960) / 900) ** .45))) for x in range(-60, 1990, 60)], 11, WHITE, .85 * q, [90, 50]) for e in (-1, 1) for j in (0, 1)] if q > 0 else None
def s_contract(c, t, u, d): desk(c, -60, WOOD2); sheetp(c, 960, 500, 860, 900, -.03, WHITE, 1.5, sd=3, lines=0); ink(c, 'CONTRACT', 960, 260, 130, NAVY); k = ramp(t, .4, d + .4); [line(c, [(620, 360 + 70 * i), (620 + 680 * clamp(k * 6 - i), 360 + 70 * i)], 8, BROWN, .5) for i in range(6) if k * 6 > i]; i = min(5, int(k * 6)); x, y = 620 + 680 * clamp(k * 6 - i), 360 + 70 * i; strip(c, x, y, x + 170, y - 230, 30, CORAL, sh=1); cut(c, [(x, y), (x + 12, y - 44), (x + 40, y - 30)], INKY, sh=0)
def s_eld(c, t, u, d):
    sheet(c, rgb('BFD0C4'), 'grid'); desk(c, 800); hl, hr = who(c, 'eld', 460, 1090, 860, armR=(52, 40), look=(.8, .7)); blueprint(c, 1230, 800, 900, 300, -.02); [c.new_path() or c.arc(-250 + 250 * i, 0, 80, -pi / 2, pi / 2) or c.set_source_rgb(*LEMON) or c.set_line_width(10) or c.stroke() for i in range(3)]; c.restore(); k = since('fou5', 'ten')
    if k > -.1:
        for i in range(10): q = out_back((k + .1 - .07 * i) / .2, 1.5) if k + .1 > .07 * i else 0; (box(c, 800 + 230 * (i % 5), 230 + 200 * (i // 5), 180 * q, 160 * q, CREAM, .03 * (-1) ** i, sh=1, sd=i), ink(c, str(i + 1), 800 + 230 * (i % 5), 265 + 200 * (i // 5), 100 * q, NAVY)) if q > .05 else None
def s_seventh(c, t, u, d):
    sky(c, 'storm', t); gust(c, t, 100, 880, 9, 1400, .7); k = out_back(ramp(t, .02, .32), 1.5); [box(c, 960, 480 + 6 * i, 700, 720, shade(CREAM, .06 * (3 - i)), .015 * sin(t * 7 + i), sh=1, sd=i) for i in range(3)]; slab(c, 610, 120, 1310, 270, CORAL, sh=.6, sd=4); ink(c, 'NOVEMBER', 960, 236, 116, CREAM); ink(c, '7', 960, 760, 480 * max(.1, k), RED)
def s_eleven(c, t, u, d): sheet(c, INDIGO, 'dots'); light(c, 700, 440, 600, LAMP, .35); desk(c, 830, WOOD2); clock(c, 640, 430, 290, 8, 32 + t * 2.2); hourglass(c, 1330, 560, 1.75, .25 + .10 * t); (label(c, '11:00', 640, 780, 120, CORAL, CREAM, -.02) if since('fou6', 'eleven') > -.1 else None)
SHOTS_b = [(S0('thr1') - .4, s_autumn), (A('thr1', 'bridge') - .25, s_stands), (S0('thr2') - .1, s_jacks), (A('thr2', 'they', 3) - .1, s_ties), (S0('thr3') - .1, s_updown), (S0('thr4') - .1, s_bank), (A('thr4', 'as') - .15, s_sign), (S0('thr5') - .1, s_agent), (A('thr5', 'he') - .1, s_idea), (A('thr5', 'he', 3) - .1, s_pocket), (S0('thr6') - .1, s_when),
 (S0('fou1') - .4, s_fan), (A('fou1', 'in') - .1, s_model), (S0('fou2') - .1, s_onn), (A('fou2', 'but') - .1, s_twist), (S0('far1') - .1, s_watch), (S0('fou4') - .1, s_date), (A('fou4', 'cut') - .15, s_holes), (A('fou4', 'or') - .1, s_shield), (S0('fou5') - .1, s_contract), (A('fou5', 'clark') - .1, s_eld), (S0('fou6') - .1, s_seventh), (A('fou6', 'they') - .1, s_eleven)]
SLIDES_b = dict(s_autumn=(-1, 0), s_fan=(-1, 0), s_bank=(1, 0), s_date=(0, -1))
