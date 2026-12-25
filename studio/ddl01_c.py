"""DL01, part c: chapter 4 (whose fault), 5 (the witness), 6 (the other one) and the letter."""
from ddl01_base import *
from ddl01_a import desk, workshop, bench, cannon, who_head, rail, deck
from ddl01_b import courtroom, bust, quoted, side, margareta_like
def s_cell(c, t, u, d):
    sheet(c, rgb('5B5F66')); r = random.Random(1); [box(c, 100 + 210 * i + 100 * (j % 2), 80 + 130 * j, 200, 120, shade(rgb('6E727A'), r.uniform(-.1, .14)), sh=.3, sd=i * 9 + j) for j in range(7) for i in range(10)]; box(c, 1430, 330, 300, 300, SKY2, sh=-.4); [strip(c, 1320 + 75 * i, 170, 1320 + 75 * i, 490, 22, INKY, sh=.6) for i in range(4)]; slab(c, -60, 850, W + 60, H + 60, rgb('3E4148'), sh=1, sd=2)
    who(c, 'hansson', 760, 1010, 860, hat=False, brow=-1, mouth='flat', blink=1.4 < t < 1.55, look=(.5, 0), armL=(10, 0), armR=(10, 0)); cut(c, [(560, 480), (690, 400), (830, 400), (960, 480), (1010, 800), (860, 830), (760, 560), (660, 830), (510, 800)], shade(BLUE, -.1), sh=1, sd=5)
    [cut(c, [(690 + 50 * i, 540 + ((t * 260 + i * 90) % 330)), (700 + 50 * i, 570 + ((t * 260 + i * 90) % 330)), (690 + 50 * i, 582 + ((t * 260 + i * 90) % 330)), (680 + 50 * i, 570 + ((t * 260 + i * 90) % 330))], W1, sh=.3) for i in range(4)]; chapter(c, t, 4, 'WHOSE FAULT IS IT?')
def s_oath(c, t, u, d): bust(c, 'hansson', t, rgb('8C93A0'), way=1, x=860, key='c1', hat=False, armR=(100, 78), armL=(16, 90), brow=-1, look=(0, -.5)); quoted(c, 'THE CAPTAIN, AUGUST 11, 1628', 130, 1430, .02)
def s_loose(c, t, u, d):
    sheet(c, SKY2, 'dots'); slab(c, -60, 800, W + 60, H + 60, OAK2, sh=1, sd=2); cannon(c, 700, 640, 2.6); [strip(c, 420 + 300 * i, 380, 480 + 300 * i, 850, 26, CREAM, sh=.8, sd=i) for i in range(3)]; strip(c, 330, 590, 1130, 560, 26, CREAM, sh=.8); disc(c, 700, 560, 46, CREAM, 10, sh=.8)
    k = popin('crt3', 'thousand')
    if k: n = int(1000 * clamp(since('crt3', 'thousand') / .8)); r = random.Random(3); [cut(c, [(x, y), (x + 34, y + 6), (x + 26, y + 34), (x - 6, y + 26)], (WAX, SKINS[0], WHITE, IRON)[i % 4], sh=.4, sd=i) for i in range(n // 14) for x, y in ((r.uniform(1240, 1780), r.uniform(330, 760)),)]; label(c, '1,000 PIECES', 1500, 200, 92 * min(1.04, k), CREAM, WAX, .02)
def s_wrote(c, t, u, d):
    """Somebody writes to the king at last: another letter, and too late."""
    courtroom(c, rgb('4E6A60')); sailor(c, 980, 930, 780, 4, coat=INKY, legless=True, hair='rim', haircol=WHITE, beard=True, hat=None, armL=(26, 60), armR=(40, 50 + 10 * math.sin(t * 9)), look=(.2, 1), stripe=None); collar(c, 980, 930, 780); slab(c, 420, 700, 1560, H + 60, OAK2, sh=1.2, sd=3); slab(c, 380, 680, 1600, 740, OAK, sh=1, sd=4); record(c, 1080, 670, 420, 110, .01, 5, sd=2); quill(c, 1160 + 50 * math.sin(t * 9), 650, .8, .6); k = popin('crt4', 'two')
    label(c, 'AUGUST 12', 470, 210, 84, CREAM, NAVY, -.02); 
    if k: label(c, 'TWO DAYS AFTER', 1500, 210, 84 * min(1.04, k), CREAM, WAX, .02)
def s_reads(c, t, u, d):
    sheet(c, rgb('B9A77C'), 'dots'); cut(c, [(-60, 1120), (-60, 260), (960, -160), (1980, 260), (1980, 1120)], CREAM, sh=1.4, sd=1); [cut(c, [(960, -160), (960 + a, 1120), (960 + a + 160, 1120)], shade(WAX, -.06), sh=0, edge=0) for a in (-1100, -560, 420, 960)]; q = since('crt5', 'blamed') > -.1; who(c, 'king', 960, 1230, 1100, armL=(26, 116), armR=(26, 116), brow=1.2 if q else 0, mouth='talk' if q and int(t * 7) % 2 else 'frown', look=(0, .4 if not q else 0), tilt=.04 * math.sin(t * 9) * q); record(c, 960, 790, 440, 270, .02 * math.sin(t * 14) * q, 6, sd=4)
    if since('crt5', 'guilty') > -.3: label(c, 'WHO DID THIS?', 1500, 190, 92, CREAM, WAX, .03, sh=1.2)
def judge(c, x, y, s, i, **k): o = dict(coat=(INKY, PLUM, rgb('4A2A2A'), NAVY)[i % 4], hair=('long', 'rim', 'side', 'curls')[i % 4], haircol=(WHITE, rgb('8F8A84'), rgb('5A4332'), rgb('B9B2A6'))[(i * 3) % 4], beard=i % 3 == 0, tash=i % 2 == 0, skin=SKINS[(0, 4, 1, 0, 4)[i % 5]], stripe=None, hat=None, legless=True); o.update(k); sailor(c, x, y, s, i * 4 + 2, **o); collar(c, x, y, s); (i % 4 == 2) and broad(c, x, y, s, INKY)
def s_seventeen(c, t, u, d):
    courtroom(c, rgb('4E2A34')); n = clamp((t + .1) / 1.4) * 17
    for i in range(17):
        if i < n: a = i if i < 9 else i - 9; x = 200 + 190 * a if i < 9 else 295 + 190 * a; y = 640 if i < 9 else 860; judge(c, x, y + 30 * (1 - out_back(clamp(n - i), 1.6)), 430, i, look=(math.sin(t * 1.5 + i), 0), mouth='flat' if i % 3 else 'frown', brow=.7)
    slab(c, -60, 740, W + 60, H + 60, OAK2, sh=1.3, sd=3); slab(c, -60, 716, W + 60, 760, OAK, sh=1, sd=4); label(c, '17', 960, 860, 90, CREAM, WAX, .02)
def dock(c, t, col=rgb('4E2A34')):
    courtroom(c, col); [judge(c, 1130 + 170 * i, 560, 330, i, look=(-1, .2), mouth='flat', brow=.8) for i in range(4)]; slab(c, 1000, 480, 1990, 700, OAK2, sh=1.2, sd=6); slab(c, 980, 460, 1990, 500, OAK, sh=1, sd=7)
def rail_(c, x): slab(c, x - 260, 700, x + 260, 740, OAK, sh=1, sd=8); [strip(c, x - 220 + 110 * i, 730, x - 220 + 110 * i, 960, 26, OAK3, sh=.7) for i in range(5)]
def s_boatswain(c, t, u, d):
    dock(c, t); q = since('crt7', 'communion') > -1.2; q and light(c, 500, 240, 420, rgb('FFF0B8'), .6); sailor(c, 500, 1010, 860, 5, armL=(26, 130 if q else 20), armR=(26, 130 if q else 20), mouth='smile' if q else 'gasp', look=(0, -.8 if q else 0), brow=-1); rail_(c, 500); k = out_back(ramp(t, .4, .7), 2)
    if t > .4 and not q: 
        with At(c, 940, 300, min(1.02, k)): box(c, 0, 20, 130, 170, OCH, sh=1); strip(c, 65, -20, 110, 0, 20, OCH); strip(c, 110, 0, 65, 60, 20, OCH); disc(c, 0, -70, 74, WHITE, 11, ry=34, sh=.5)
    if q: c.new_path(); c.save(); c.translate(500, 190); c.scale(1, .3); c.arc(0, 0, 110, 0, 7); c.restore(); c.set_source_rgb(*GOLD); c.set_line_width(14); c.stroke()
def s_master(c, t, u, d):
    dock(c, t); q = since('crt8', 'then') > -.1; who(c, 'matsson', 500, 1010, 860, armL=(40, 60), armR=(60, 50), mouth='talk' if int(t * 7) % 2 else 'flat', look=(1, -.1), brow=-.6); rail_(c, 500)
    if not q: [disc(c, 860 + 74 * (i % 3) - 30 * (i // 3 % 2), 890 - 60 * (i // 3), 44, shade(STONE_, .06 * (i % 4)), 9, sh=.7, rot=i) for i in range(int(clamp(t / 1.6) * 8) + 1)]
def s_gasp(c, t, u, d):
    """The judges hear about the thirty men."""
    sheet(c, rgb('4E2A34'), 'lines'); q = since('crt8', 'thirty') > -.05; [judge(c, 230 + 365 * i, 1080 + 12 * (i % 2) - 16 * q, 900, i, look=(-.6 if not q else 0, 0), mouth='gasp' if q else 'flat', brow=-1 if q else .8) for i in range(5)]
def s_followed(c, t, u, d):
    dock(c, t); who(c, 'arendt', 330, 1010, 820, armR=(50, 90), mouth='talk' if int(t * 6) % 2 else 'flat', look=(1, 0)); who(c, 'hein', 700, 1010, 800, armR=(20, 20), mouth='flat', look=(1, 0), brow=-1); record(c, 520, 640, 260, 200, .03, 5, sd=5); rail_(c, 520)
def s_portrait(c, t, u, d):
    """Everybody looks up at the picture on the wall."""
    sheet(c, rgb('4E2A34'), 'lines'); k = popin('crt9', 'king', .3); slab(c, 690, 40, 1230, 640, GOLD, sh=1.5, sd=2); slab(c, 730, 80, 1190, 600, PLUM, sh=-.3, sd=3); c.save(); c.rectangle(730, 80, 460, 520); c.clip(); who(c, 'king', 960, 1000, 900, look=(0, .6), mouth='flat', brow=1); c.restore()
    for i in range(8): head(c, 130 + 238 * i, 800 + 14 * (i % 2), 84, i * 3 + 1, back=True, hat=None)
    if k: [strip(c, 960 + 330 * math.cos(a), 330 + 330 * math.sin(a), 960 + (330 + 80 * min(1, k)) * math.cos(a), 330 + (330 + 80 * min(1, k)) * math.sin(a), 14, MUST, sh=.5) for a in [math.pi * (.75 + .125 * i) * 1.0 for i in range(13)] if math.sin(a) < .5]
def s_words(c, t, u, d):
    desk(c, WALL2); q = since('crt10', 'record') + .1; slab(c, 260, 110, 1660, 880, rgb('F0DEB4'), sh=1.4, sd=3); r = random.Random(8)
    for y in (220, 300, 720, 800): line(c, [(380 + 10 * k, y + r.uniform(-8, 6)) for k in range(116)], 4, BROWN, .6)
    for i, w in enumerate(('Gudh', 'må', 'det', 'wetta')):
        if q > .12 * i: x = (500, 800, 1050, 1380)[i]; k = min(1, out_back((q - .12 * i) / .25, 1.6)); slab(c, x - width(w, 130) / 2 - 16, 430, x + width(w, 130) / 2 + 16, 600, MUST, sh=.2, sd=i) ; ink(c, w, x, 570, 130 * k, BROWN)
def s_god(c, t, u, d):
    sheet(c, SKY); light(c, 960, 160, 900, rgb('FFF3C4'), .95); [strip(c, 960 + 120 * math.cos(a), 120 + 120 * math.sin(a), 960 + 1500 * math.cos(a), 120 + 1500 * math.sin(a), 30, rgb('FBEFC4'), 190, sh=.2) for a in [math.pi * (i + .5 + .1 * math.sin(t)) / 9 for i in range(9)]]; cloud(c, 420, 330, 1.7); cloud(c, 1520, 300, 1.8); cloud(c, 960, 210, 2.0); [judge(c, 160 + 200 * i, 1180, 560, i, back=True) for i in range(9)]
def frame_(c, x, y, k, draw, name, col=GOLD, cross=0):
    if k <= .01: return
    with At(c, x, y, min(1.03, k)):
        slab(c, -240, -300, 240, 250, col, sh=1.3, sd=2); slab(c, -205, -265, 205, 215, SKY2, sh=-.3, sd=3); c.save(); c.rectangle(-205, -265, 410, 480); c.clip(); draw(); c.restore(); label(c, name, 0, 300, 64, CREAM, NAVY)
def slots(c):
    """Three empty places on the wall."""
    for x in (420, 960, 1500): line(c, [(x - 225, 150), (x + 225, 150), (x + 225, 680), (x - 225, 680), (x - 225, 150)], 6, CREAM, .45, [22, 18]); ink(c, '?', x, 500, 230, shade(PINE, -.18))
def s_suspects(c, t, u, d):
    sheet(c, PINE, 'dots'); k = [popin('crt11', w, .3, lead=q) for w, q in (('shipbuilder', .1), ('king', .1), ('god', .45))]; slots(c)
    def builder(): slab(c, -205, 130, 205, 215, OAK3, sh=.4); cut(c, [(-60, -110), (60, -110), (100, -20), (105, 180), (-105, 180), (-100, -20)], SAND, sh=.8); disc(c, 0, -150, 12, IRON); line(c, [(-60, -110), (0, -150), (60, -110)], 7, SAND)
    def king(): who_head(c, 'king', 0, 10, 120, look=(0, 0), brow=1, mouth='flat')
    def god(): light(c, 0, -30, 230, rgb('FFF0B8'), 1); cloud(c, 0, 30, 1.15)
    frame_(c, 420, 440, k[0], builder, 'DEAD'); frame_(c, 960, 440, k[1], king, 'THE KING'); frame_(c, 1500, 440, k[2], god, 'GOD')
def s_nobodyp(c, t, u, d):
    """An empty dock and an open door."""
    courtroom(c, rgb('4E2A34')); box(c, 960, 520, 460, 720, OAK3, sh=.6); box(c, 960, 530, 380, 660, SKY2, sh=-.5); cut(c, [(1150, 200), (1420, 130), (1420, 930), (1150, 860)], OAK2, sh=1.4, sd=3); disc(c, 1370, 560, 22, GOLD, 10); light(c, 960, 560, 520, a=.5); rail_(c, 960)
def s_leaves(c, t, u, d):
    sheet(c, SKY, 'dots'); city(c, 640, -500, .9); quay(c, 780); who(c, 'fleming', lerp(700, 1560, ease(u * 1.05)), 960, 800, back=False, look=(1, 0), walk=math.sin(t * 7), mouth='smile', armL=(20 + 14 * math.sin(t * 7), 10), armR=(20 - 14 * math.sin(t * 7), 10)); label(c, 'NEVER ASKED', 480, 260, 104, CREAM, WAX, -.03, sh=1.2) if t > .9 else None
def s_medals(c, t, u, d):
    sheet(c, GOLD, 'lines'); slab(c, -60, 860, W + 60, H + 60, WAX, sh=1, sd=2)
    for i, (n, x) in enumerate((('hansson', 360), ('matsson', 960), ('hein', 1560))):
        k = out_back(ramp(t, .5 + .35 * i, .8 + .35 * i), 2); who(c, n, x, 1010 - 20 * math.sin(math.pi * clamp(k)), 860, mouth='smile', look=(0, .2), armL=(14, 0), armR=(14, 0))
        if k > .02: y = 1010 - .56 * 860; strip(c, x + 60, y - 50, x + 84, y + 10, 26, WAX, sh=.4); strip(c, x + 106, y - 50, x + 84, y + 10, 26, BLUE, sh=.4); disc(c, x + 84, y + 44, 50 * min(1, k), CREAM, 14, sh=.8); disc(c, x + 84, y + 44, 32 * min(1, k), MUST, 12, sh=0)
def s_page(c, t, u, d):
    desk(c); k = out_cubic(ramp(t, 0, .5)); [record(c, 700 + 26 * i, 500 + 10 * i, 680, 800, -.03 + .02 * i, 12, sd=i) for i in range(3)]; record(c, lerp(2300, 1130, k), 480, 700, 800, .05, 12, sd=9); q = popin('crt13', 'love')
    if q: s = 1.0 * min(1.05, q); cut(c, [(1130 + s * 6.2 * 16 * math.sin(a) ** 3, 460 - s * 6.2 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))) for a in [2 * math.pi * i / 22 for i in range(22)]], WAX, sh=1)
def s_experts(c, t, u, d):
    sheet(c, rgb('A9C3B4'), 'dots'); slab(c, -60, 850, W + 60, H + 60, OAK3, sh=1, sd=2); [judge(c, 170 + 226 * i, 1000 + 8 * (i % 2), 700, i + 3, legless=False, armL=(20, 130) if i % 3 == 0 else (14, 10), armR=(14, 10), look=(.4 * (1 if i < 4 else -1), -.3), mouth='flat') for i in range(8)]
    for w, s, x in (('computers', 'COMPUTERS', 560), ('calculus', 'CALCULUS', 1360)):
        k = popin('crt13', w)
        if k: label(c, s, x, 180, 92 * min(1.03, k), CREAM, NAVY, -.02); strip(c, x - 250, 200, x + 250, 160, 20 * min(1, k), WAX, sh=.6)
def s_belly(c, t, u, d):
    k = ease(ramp(since('crt13', 'belly') + .35, 0, .7)); sheet(c, SKY2, 'grid'); sea(c, t, 560, (W1,)); end_on(c, 560, 560, 1.34, .10 * math.sin(t * 2.2), t, mast=False, belly=.92); end_on(c, 1380, 560, 1.34, .02 * math.sin(t * 2.2), t, mast=False, belly=lerp(.92, 1.42, k), wide=1 + .06 * k, stones=1 + .9 * k); glass_sea(c, t, 560, .4)
    if k > .1: [arrow(c, 1380 + s * (330 + 10 * math.sin(t * 7)), 690, 150, 70, WAX, 0 if s > 0 else math.pi) for s in (-1, 1)]; label(c, 'BELLY', 1380, 860, 84, MUST, BROWN, .02)
    label(c, 'THE VASA', 560, 860, 70, CREAM, NAVY, -.02)
# ---------- 5: the witness ----------
D1, D2, D3, D4 = rgb('2F6470'), rgb('24505E'), rgb('1B3D4C'), rgb('122C39'); MUD = rgb('5C5747')
def deep(c, t, mud=850, lit=.25):
    sheet(c, D2); cut(c, [(-60, -60), (W + 60, -60), (W + 60, 210), (1300, 250), (700, 200), (-60, 260)], D1, sh=.4, sd=1); ridge(c, 560, D3, 40, 900, 1, sd=3, sh=.4); light(c, 960, -60, 900, rgb('A6D6CC'), lit); ridge(c, mud, MUD, 18, 700, 2, sd=4, sh=1); r = random.Random(5)
    for i in range(14): x, y = r.uniform(0, W), (r.uniform(0, 900) - t * 26 * r.uniform(.5, 1.2)) % 900; dot(c, x + 8 * math.sin(t + i), y, r.uniform(2, 5), WHITE, .35)
def wreck(c, x, y, s, t=0, rot=-.05, masts=True): ship(c, x, y, s, t, rot, sails=(0, 0, 0), flags=False, hull=rgb('4B3A30'), trim=rgb('7A6646'), wreck=True, masts=masts)
def s_look5(c, t, u, d):
    """From the quay down through the water."""
    k = ease(ramp(t, 1.4, d)); c.save(); c.translate(0, -640 * k); sheet(c, SKY); city(c, 470, -60, .8); c.rectangle(0, 480, W, 2200); c.set_source_rgb(*D2); c.fill(); sea(c, t, 500, (W1, W2, D1), bottom=1800); light(c, 960, 700, 800, rgb('A6D6CC'), .25); ridge(c, 1520, MUD, 18, 700, 2, H * 2, sd=4, sh=1); wreck(c, 960, 1430, .62, t); c.restore(); chapter(c, t, 5, 'THE WITNESS')
def s_wreck(c, t, u, d):
    deep(c, t, 830); wreck(c, 940, 740 , 1.0 + .06 * u, t); ridge(c, 850, shade(MUD, .15), 14, 500, 1, sd=7, sh=1); fish(c, 300 + 90 * t, 330, .8, t); fish(c, 1650 - 70 * t, 470, .6, t + 1, -1); k = popin('wit1', 'hundred')
    if k: label(c, '100 FEET DOWN', 420, 190, 80 * min(1.03, k), CREAM, NAVY, -.02)
def fish(c, x, y, s, t, way=1, col=OCH):
    with At(c, x, y, s, .05 * math.sin(t * 4), s * way): w = 12 * math.sin(t * 10); cut(c, [(-60, 0), (-120, -34 + w), (-108, 0), (-120, 34 + w)], shade(col, .15), sh=.5); disc(c, 0, 0, 74, col, 12, ry=36, sh=.6); disc(c, 40, -8, 8, INKY, 8, sh=0)
def s_bell(c, t, u, d):
    deep(c, t, 880); wreck(c, 1220, 830, .95, t); y = 470 + 14 * math.sin(t * 1.4); line(c, [(520, -20), (520, y - 190)], 10, SAND); cut(c, [(440, y - 190), (600, y - 190), (690, y + 130), (350, y + 130)], GOLD, sh=1.3, sd=3); cut(c, [(380, y + 20), (660, y + 20), (690, y + 130), (350, y + 130)], shade(GOLD, .3), sh=0, edge=0); light(c, 520, y + 60, 150, a=.6); head(c, 520, y + 20, 46, 1, hat=None, look=(1, .3), mouth='o'); strip(c, 380, y + 230, 660, y + 230, 22, IRON, sh=.7); [strip(c, a, y + 130, a, y + 230, 6, SAND, sh=0) for a in (390, 650)]
    k = ease(ramp(since('wit2', 'brought') + .1, 0, 1.6)); gx, gy = lerp(1050, 960, k), lerp(740, 160, k); line(c, [(gx, -20), (gx, gy - 60)], 8, SAND); cannon(c, gx, gy, .9, -.9)
def s_forget(c, t, u, d):
    """Years run through an hourglass on the bottom of the harbour."""
    k = ease(ramp(t, .1, d)); deep(c, t, 860, .12); wreck(c, 1250, 800, .66, t, masts=False); ridge(c, 900 - 60 * k, shade(MUD, .1), 14, 600, 1, sd=7, sh=1); hourglass(c, 560, 640, 1.7, .1 + .85 * k, SAND, OAK3, -.08); y = int(lerp(1665, 1956, k)); label(c, str(y), 560, 230, 120, CREAM, NAVY)
def franzen(c, x, y, s, **k): o = dict(coat=rgb('7A8A5A'), legs=IRON, hair='side', haircol=rgb('8A5A30'), skin=SKINS[0], shirt=WHITE, tie=WAX); o.update(k); return doll(c, x, y, s, **o)
def s_franzen(c, t, u, d):
    sheet(c, SKY, 'dots'); cloud(c, 350, 200, .9); ridge(c, 520, PINE, 30, 700, 1, sd=6); k = ease(ramp(t, 1.0, d - .3)); c.save(); c.rectangle(0, 600, W, 600); c.set_source_rgb(*D2); c.fill(); c.restore()
    franzen(c, 900, 720 + 5 * math.sin(t * 2), 620, armR=(66, 20), look=(1, .8), mouth='flat'); cut(c, [(560, 560), (1240, 560), (1160, 690), (640, 690)], CREAM, sh=1.2, sd=2); slab(c, 560, 556, 1240, 584, WAX, sh=.3); sea(c, t, 640, (W1, W2, D2), gap=36); y = lerp(620, 860, k); line(c, [(1210, 330), (1210, y)], 6, INKY); cut(c, [(1190, y), (1230, y), (1222, y + 90), (1210, y + 120), (1198, y + 90)], IRON, sh=1); label(c, '1956', 1590, 300, 120, CREAM, NAVY, .02, sh=1.2)
def s_oak(c, t, u, d):
    sheet(c, OCH, 'dots'); disc(c, 960, 480, 420, shade(OCH, -.2), 24, sh=.6); hand_(c, 1060, 520, 1.5, SKINS[0], rgb('7A8A5A')); 
    with At(c, 930, 440, 1 + .1 * out_back(ramp(t, 0, .3), 2), -.35 + .05 * math.sin(t * 2)): slab(c, -210, -66, 210, 66, INKY, sh=1.4, sd=3); [line(c, [(-190, a), (190, a + 6)], 4, rgb('4A4038')) for a in (-36, -10, 20, 44)]; disc(c, 212, 0, 66, rgb('3B332C'), 14, sh=.4); [disc(c, 212, 0, r_, (INKY, rgb('3B332C'))[i % 2], 12, sh=0) for i, r_ in enumerate((50, 36, 22, 10))]
    label(c, 'BLACK OAK', 480, 180, 92, CREAM, NAVY, -.03, sh=1.1)
def s_pingpong(c, t, u, d):
    q = since('wit4', 'fill'); sheet(c, D1); sea(c, t, 210, (W1, D1), gap=40); k = ease(ramp(q, .2, 2.0)); y = 760 - 330 * ease(ramp(q, .8, 2.3)); n = int(70 * k); r = random.Random(2); wreck(c, 960, y, 1.0, t, 0, masts=False); c.save(); c.translate(960, y)
    [disc(c, r.uniform(-380, 380), r.uniform(-300, -200), 26, WHITE, 11, sh=.5) for i in range(n)]; c.restore(); [disc(c, 960 + 90 * math.sin(i * 2.2), lerp(-60, y - 220, (t * 1.5 + i * .23) % 1), 24, WHITE, 11, sh=.6) for i in range(5) if 0 < q < 2.0]; k = popin('wit4', 'people')
    if q < 0: letters(c, '?', 960, 560, 420, MUST, sh=1.4)
def s_ice(c, t, u, d):
    sheet(c, D1); y = lerp(700, 520, ease(ramp(t, .6, d))) + 10 * math.sin(t * 2); sea(c, t, 330, (W1, D1), gap=50); wreck(c, 960, y + 60, .70, t, .03, masts=False)
    with Fade(c, .5): cut(c, [(440, y - 240), (1500, y - 260), (1540, y + 210), (420, y + 230)], rgb('CFEAF2'), sh=0, sd=3)
    [line(c, [(520 + 330 * i, y - 200), (600 + 330 * i, y - 120)], 9, WHITE, .8) for i in range(3)]; [strip(c, 480 + 140 * i, y - 246, 480 + 140 * i, y - 190 + 24 * (i % 3), 24, WHITE, 4, sh=0) for i in range(8)]
def diver(c, x, y, s, t, way=1):
    with At(c, x, y, s, 0, s * way): strip(c, -40, 60, -60, 180, 54, OCH, sh=.6); strip(c, 40, 60, 60, 180, 54, OCH, sh=.6); box(c, 0, 0, 150, 170, OCH, sh=.8); strip(c, 50, -40, 170, 10 + 20 * math.sin(t * 6), 44, OCH, sh=.6); disc(c, 0, -120, 74, GOLD, 14, sh=.9); disc(c, 26, -120, 38, D4, 12, sh=0); strip(c, -30, -190, -60, -700, 10, INKY, sh=0); [disc(c, 10 + 14 * math.sin(t * 4 + i), -220 - ((t * 200 + i * 90) % 400), 10 + 3 * i, WHITE, 8, sh=.2) for i in range(4)]
def s_tunnels(c, t, u, d):
    """Six tunnels under the hull, then the cables."""
    sheet(c, D2); light(c, 960, -60, 900, rgb('A6D6CC'), .25); slab(c, -60, 560, W + 60, H + 60, MUD, sh=1, sd=2); wreck(c, 960, 520, .98, t, 0, masts=False); q = ramp(t, .3, 1.9); q2 = ease(ramp(since('wit5', 'pulled') + .1, 0, 1.0))
    for i in range(6):
        k = clamp(q * 6 - i); x = 600 + 144 * i
        if k > 0: disc(c, x, 705, 46 * k, INKY, 13, sh=0)
        if q2 > 0: line(c, [(x, 705), (x, lerp(705, -20, q2))], 12, STONE_); 
        ink(c, str(i + 1), x, 820, 60, CREAM) if k > .5 else None
    diver(c, 230, 480, .9, t); diver(c, 1720, 500, .85, t + 1, -1)
def s_lifts(c, t, u, d):
    n = 18; k = clamp((t + .05) / (d - .5)); st = min(n, int(k * n)); f = ease(clamp(k * n - st)); p = min(1, (st + f) / n); sheet(c, D2); sea(c, t, 210, (W1, D1), gap=36); cut(c, [(-60, 900), (500, 880), (1900, 560), (W + 60, 540), (W + 60, H + 60), (-60, H + 60)], MUD, sh=1, sd=4)
    x, y = lerp(480, 1380, p), lerp(800, 500, p); [line(c, [(x - 200 + 80 * i, 220), (x - 200 + 80 * i, y)], 7, STONE_) for i in range(6)]; wreck(c, x, y, .56, t, 0, masts=False); [slab(c, x + a - 130, 160, x + a + 130, 240, WAX, sh=1, sd=a) for a in (-170, 170)]; label(c, f'LIFT {max(1, st)}', 330, 420, 100, CREAM, NAVY, -.02)
def s_up(c, t, u, d):
    """She comes up."""
    q = since('wit6', 'came') + .5; k = ease(ramp(q, 0, 1.7)); sheet(c, SKY, 'dots'); disc(c, 960, 640, 560, shade(SKY, -.35), 26, sh=.3, sd=1); city(c, 640, -60, .75); sea(c, t, 640, (W1, W2)); ship(c, 960, lerp(1130, 800, k), 1.0, t, .0, sails=(0, 0, 0), masts=False, hull=rgb('4B3A30'), trim=rgb('8A7550'), wreck=True, flags=False)
    if k > .05: [strip(c, 560 + 90 * i, lerp(1130, 800, k) - 30, 560 + 90 * i + 4, 860, 14, W1, 22, sh=.2) for i in range(10)]
    sea(c, t + 2, 800, (W2, W3, W4), gap=60); [slab(c, a - 170, 770, a + 170, 880, WAX, sh=1, sd=int(a)) for a in (190, 1730)]; label(c, 'APRIL 24, 1961', 960, 150, 100, CREAM, NAVY, -.01, sh=1.2); k2 = popin('wit6', 'three')
    if k2: label(c, '333 YEARS', 960, 310, 110 * min(1.03, k2), MUST, BROWN, .015, sh=1.2)
def hall(c, col=rgb('3A3F4C')):
    sheet(c, col); [strip(c, 120 + 420 * i, -60, 120 + 420 * i, 900, 26, shade(col, .3), sh=.5) for i in range(5)]; slab(c, -60, 860, W + 60, H + 60, shade(col, .35), sh=1, sd=2); [light(c, 330 + 420 * i, 60, 460, rgb('FFE7B0'), .22) for i in range(4)]
def s_witness(c, t, u, d):
    """The ship takes the stand; a medal is not for her."""
    dock(c, t); ship(c, 480, 640, .46, t, .02 * math.sin(t * 2), sails=(0, 0, 0), flags=False, hull=rgb('5E4534'), trim=rgb('9A835A')); rail_(c, 490); label(c, 'WITNESS', 490, 840, 78, CREAM, WAX, -.02)
def s_measure(c, t, u, d):
    hall(c); ship(c, 900, 760, .86, t, sails=(0, 0, 0), masts=False, flags=False, hull=rgb('5E4534'), trim=rgb('9A835A'), wreck=True)
    r = random.Random(4); n = int(clamp((since('wit7', 'measured') + .1) / 1.6) * 26)
    for i in range(n): x, y = r.uniform(480, 1290), r.uniform(560, 800); box(c, x, y, 58, 26, CREAM, r.uniform(-.2, .2), sh=.5); ink(c, str(100 + i * 37), x, y + 9, 22, NAVY)
    [doll(c, x, 1000, 380, coat=co, legs=IRON, hair=h, haircol=hc, skin=SKINS[i % 4], armR=(110 + 14 * math.sin(t * 4 + i), 10), look=(.4, -.6), hat='hard', hatcol=WHITE) for i, (x, co, h, hc) in enumerate(((330, MUST, 'short', BROWN), (760, WAX, 'long', INKY), (1240, BLUE, 'short', OAK), (1640, MUST, 'bun', BROWN)))]
def ruler(c, x, y, n, inch, col, k=1.0):
    w = n * inch; slab(c, x, y, x + w, y + 120, col, sh=1.2, sd=n, jit=1)
    for i in range(n + 1): line(c, [(x + i * inch, y + 4), (x + i * inch, y + (52 if i % 3 == 0 else 34))], 4, BROWN)
    for i in range(n): 
        if i < k * n: ink(c, str(i + 1), x + (i + .5) * inch, y + 100, 44, BROWN)
def s_rulers(c, t, u, d):
    """12 inches or 11: the two feet are not the same length."""
    desk(c, PINE); k = out_cubic(ramp(t, 0, .4)); a = since('wit8', 'twelve') + .1; b = since('wit8', 'eleven') + .5; ruler(c, lerp(-1500, 260, k), 170, 12, 112, MUST, clamp(a / .7)); ruler(c, lerp(-1500, 260, k), 310, 12, 112, OCH, clamp(a / .7)); ruler(c, lerp(2200, 260, k), 560, 11, 116, rgb('D9B98A'), clamp(b / .7)); ruler(c, lerp(2200, 260, k), 700, 11, 116, SAND, clamp(b / .7))
    if a > 0: label(c, '12', 1740, 300, 120, CREAM, NAVY, .03)
    if b > 0: label(c, '11', 1740, 690, 120, CREAM, WAX, -.03)
def s_leftright(c, t, u, d):
    q = since('wit9', 'left') + .1; k = ease(q / .7); sheet(c, SKY2, 'grid'); sea(c, t, 580, (W1,)); end_on(c, 960, 580, 1.3, -.10 * k, t, mast=False, guns=False, stones=.0); glass_sea(c, t, 580, .4)
    n = int(clamp(q / 1.0) * 9); [box(c, 330 + 30 * (i % 2), 760 - 56 * i, 300, 44, (OAK, OAK2, HULL)[i % 3], .02 * (-1) ** i, sh=.8) for i in range(n)]; [box(c, 1600, 760 - 56 * i, 260, 44, (OAK, OAK2, HULL)[i % 3], .02 * (-1) ** i, sh=.8) for i in range(min(5, n))]; label(c, 'LEFT', 330, 170, 70, CREAM, NAVY); label(c, 'RIGHT', 1600, 170, 70, CREAM, NAVY)
def s_heavy(c, t, u, d):
    k = ease(ramp(t, .4, 1.3)); sheet(c, ROSE, 'dots'); end_on(c, 960, 560, 1.36, .05 * math.sin(t * 3) * k, t, mast=False, heavy=1.6 * k, stones=1); [arrow(c, x, 170 + 14 * math.sin(t * 6), 170, 80, WAX, math.pi / 2) for x in (430, 1490)]; label(c, 'TOO HEAVY', 440, 420, 84, CREAM, WAX, -.03) if t > 1.0 else None
def s_rumor(c, t, u, d):
    """The famous version: the king with a pair of scissors."""
    sheet(c, PLUM, 'dots'); k = ease(ramp(since('wit10', 'changing') + .1, 0, .8)); [slab(c, x0, 560, x1, 760, HULL, sh=1, sd=int(x0)) for x0, x1 in ((640 - 60 * k, 1000 - 60 * k), (1000 + 90 * k, 1400 + 90 * k))]; [box(c, 690 + 90 * i + (90 if i > 3 else -60) * k, 650, 40, 40, WAX, sh=.4) for i in range(8)]; slab(c, 560, 770, 1700, 810, OAK3, sh=.8); who(c, 'king', 330, 1010, 880, armR=(86, 14), look=(1, .3), mouth='grin', brow=1)
    a = .45 * abs(math.sin(t * 5)); [(strip(c, 1010 - 170 * math.cos(s * a + 1.57 - 1.57), 470 - 170 * math.sin(s * a), 1010 + 200 * math.cos(s * a), 470 + 200 * math.sin(s * a), 26, STONE_, 8, sh=.9), disc(c, 1010 - 200 * math.cos(s * a), 470 - 200 * math.sin(s * a), 44, WAX, 12, sh=.7), disc(c, 1010 - 200 * math.cos(s * a), 470 - 200 * math.sin(s * a), 24, PLUM, 10, sh=0)) for s in (-1, 1)]; label(c, 'THE FAMOUS VERSION', 1130, 170, 76, CREAM, NAVY, .02)
def s_lens(c, t, u, d):
    sheet(c, rgb('5E4534')); [line(c, [(-20, 90 + 120 * i), (W + 20, 80 + 120 * i)], 6, rgb('43301F')) for i in range(8)]; [disc(c, 170 + 260 * (i % 7) + 100 * (i // 7 % 2), 150 + 240 * (i // 7), 13, rgb('8A7550'), 9, sh=.3) for i in range(28)]; x, y = 960 + 420 * math.sin(t * 1.3), 430 + 120 * math.sin(t * 2.1); light(c, x, y, 300, a=.5); strip(c, x + 150, y + 150, x + 330, y + 330, 54, OAK3, sh=1.2); c.new_path(); c.arc(x, y, 200, 0, 7); c.set_source_rgb(*GOLD); c.set_line_width(34); c.stroke(); dot(c, x, y, 183, WHITE, .16); k = popin('wit10', 'no')
    if k: label(c, 'NOTHING', 960, 800, 120 * min(1.03, k), CREAM, WAX, -.02, sh=1.3)
def s_hug(c, t, u, d):
    sheet(c, WAX, 'dots'); slab(c, -60, 860, W + 60, H + 60, OAK3, sh=1, sd=2); who(c, 'king', 860, 1000, 860, armR=(84, 40), armL=(30, 60), mouth='smile', blink=True, tilt=.08); cannon(c, 1130, 690, 2.5); [cut(c, [(x + s * 3 * 16 * math.sin(a) ** 3, y - s * 3 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))) for a in [2 * math.pi * i / 18 for i in range(18)]], ROSE, sh=.8) for x, y, s in ((1160, 380 - 30 * t, .9), (1330, 300 - 24 * t, .6), (640, 220 - 20 * t, .7))]
def s_flawed(c, t, u, d):
    sheet(c, NAVY, 'grid'); q = 1 - ease(ramp(since('wit11', 'design') + .3, 0, .4)); q > .02 and ship(c, 930, 640 + 900 * (1 - q), .82, t, 0, sails=(0, 0, 0), flags=False, hull=rgb('5E4534'), trim=rgb('9A835A')); rows = (('“THE DESIGN', 260, 'design'), ('WAS SIMPLY FLAWED', 450, 'simply'), ('FROM THE BEGINNING.”', 640, 'beginning'))
    for s, y, w in rows:
        k = popin('wit11', w, .25, lead=.2)
        if k: letters(c, s, 960, y + 20, 170 * min(1.02, k), CREAM if w != 'simply' else MUST, sh=1.1)
    label(c, 'FRED HOCKER, VASA MUSEUM', 960, 800, 54, CREAM, NAVY)
# ---------- 6: the other one ----------
GREENH = rgb('4F6B43')
def apple(c, x, y, s): disc(c, x - 26 * s, y, 60 * s, WAX, 13, sh=.7); disc(c, x + 26 * s, y, 60 * s, WAX, 13, sh=.4); strip(c, x, y - 40 * s, x + 14 * s, y - 100 * s, 12 * s, OAK3, sh=.4); cut(c, [(x + 14 * s, y - 84 * s), (x + 64 * s, y - 120 * s), (x + 96 * s, y - 92 * s), (x + 50 * s, y - 66 * s)], GREEN, sh=.5); disc(c, x - 50 * s, y - 24 * s, 12 * s, shade(WAX, -.4), 8, sh=0)
def s_fourback(c, t, u, d):
    k = ease(ramp(since('app1', 'two') + .2, 0, .8)); sheet(c, W1, 'lines'); [(slab(c, x - 300 * s, y + 60 * s, x + 340 * s, y + 90 * s, W3, sh=.4, sd=i), ship(c, x, y + 700 * k * (i == 0) * 0, s, t, sails=(0, (1, 0), (1, 0)) if i < 2 else (0, 0, 0), ports=1 if i < 2 else 0, hull=HULL if i % 2 == 0 else OAK2)) for i, (x, y, s) in enumerate(((450, 540, .62), (1390, 540, .62), (780, 870, .24), (1120, 870, .24)))]; dim(c, .0); 
    if k > .3: label(c, 'VASA', 400, 700, 88, CREAM, WAX, -.03); label(c, '?', 1500, 700, 100, MUST, BROWN, .03)
    chapter(c, t, 6, 'THE OTHER ONE')
def s_apple(c, t, u, d):
    k = out_back(ramp(t, 0, .4), 1.7); sheet(c, OCH, 'dots'); disc(c, 960, 470, 400, shade(OCH, -.25), 26, sh=.6); apple(c, 960, 480, 3.4 * max(.02, min(1.03, k)))
    if since('app1', 'Äpplet') > 0: label(c, 'ÄPPLET', 960, 820, 130, CREAM, NAVY, -.02, sh=1.2)
def s_wider2(c, t, u, d):
    k = ease(ramp(since('app2', 'wider') + .5, 0, .8)); sheet(c, SKY2, 'grid'); slab(c, -60, 880, W + 60, H + 60, OAK3, sh=1, sd=2); end_on(c, 1060, 630, 1.22, 0, t, mast=False, wide=1 + .22 * k, belly=1 + .20 * k, stones=1 + .6 * k); who(c, 'hein', 330, 1000, 820, armR=(80, 10), mouth='smile' if k > .2 else 'flat', look=(1, 0), brow=0 if k > .2 else -1)
    if k > .1: [arrow(c, 1060 + s * (420 + 10 * math.sin(t * 7)), 500, 150, 70, WAX, 0 if s > 0 else math.pi) for s in (1,)]; label(c, 'WIDER', 1610, 250, 100, MUST, BROWN, .03)
def s_carried(c, t, u, d):
    sheet(c, SKY); cloud(c, 1500, 220, 1.1); cloud(c, 400, 180, .8); ridge(c, 620, PINE, 16, 900, 1, sd=6); sea(c, t, 640, (W1, W2)); ship(c, 800 + 40 * t, 780, .86, t, .015 * math.sin(t * 2), sails=((0, 0), (1, 1), (1, 1)), hull=OAK2, crew=8); sea(c, t + 2, 800, (W2, W3, W4)); k = popin('app3', 'thousand'); label(c, '1,000 MEN', 1560, 420, 86 * min(1.03, k), CREAM, NAVY, .02) if k else None
def s_thirty(c, t, u, d):
    """Thirty marks, and she still stands."""
    sheet(c, SKY2, 'dots'); sea(c, t, 660, (W1, W2)); end_on(c, 960, 660, .62, .03 * math.sin(t * 2), t, sail=1, wide=1.16, belly=1.1, cutaway=False); sea(c, t + 1, 740, (W2, W3)); n = int(clamp((t + .1) / 1.3) * 30)
    for i in range(n): x = 170 + 56 * (i % 10 if i < 10 else (i - 10) % 10 + 0) if i < 20 else 1240 + 56 * (i - 20); y = 230 + 150 * (i // 10) if i < 20 else 230; strip(c, x, y - 50, x + 6, y + 50, 16, WAX, sh=.5, sd=i)
    label(c, '30 YEARS', 1520, 420, 100, CREAM, WAX, .02) if n >= 30 else None
def s_barrier(c, t, u, d):
    k = ease(ramp(since('app4', 'purpose') + .3, 0, 2.4)); sheet(c, D2); sheet(c, SKY); ridge(c, 330, PINE, 26, 600, 1, sd=6); c.rectangle(0, 380, W, 800); c.set_source_rgb(*D2); c.fill(); y = lerp(360, 790, k); ship(c, 960, y, .60, t, -.03 * k, sails=(0, 0, 0), hull=OAK2, flags=k < .1, masts=True); sea(c, t, 380, (W1, D1), gap=30, bottom=430); ridge(c, 880, MUD, 16, 600, 1, sd=4); [ship(c, x, 850, .34, 0, r, sails=(0, 0, 0), masts=False, flags=False, hull=rgb('4B3A30'), trim=rgb('7A6646'), wreck=True) for x, r in ((250, .04), (1660, -.05))] if since('app4', 'they') > -.2 else None
    label(c, '1659', 330, 190, 110, CREAM, NAVY, -.02); 
    if since('app4', 'purpose') > -.1: label(c, 'ON PURPOSE', 1500, 190, 92 * min(1.03, popin('app4', 'purpose')), MUST, BROWN, .02)
def s_museum(c, t, u, d):
    hall(c); ship(c, 960, 740, .92, t, sails=(0, 0, 0), flags=False, hull=rgb('6B4A34'), trim=GOLD); [strip(c, 640 + 130 * i, 800, 640 + 130 * i, 880, 30, STONE_, sh=.6) for i in range(6)]; [head(c, (x + 14 * t * (-1) ** i) , 900 + 10 * (i % 3), 50, i * 2 + 1, back=True, hat=None) for i, x in enumerate(range(90, 1900, 150))]
def s_fell(c, t, u, d):
    """The famous one in its hall, the forgotten one in the dark."""
    c.save(); c.rectangle(0, 0, 960, H); c.clip(); hall(c); ship(c, 470, 720, .66, t, sails=(0, 0, 0), flags=False, hull=rgb('6B4A34'), trim=GOLD); [head(c, 120 + 170 * i, 900, 50, i * 2 + 1, back=True, hat=None) for i in range(5)]; c.restore()
    c.save(); c.rectangle(960, 0, 960, H); c.clip(); deep(c, t, 800, .2); wreck(c, 1430, 760, .60, t, .03, masts=False); ridge(c, 830, shade(MUD, .15), 14, 500, 1, sd=7); fish(c, 1750 - 60 * t, 420, .6, t, -1); c.restore(); slab(c, 948, -40, 972, H + 40, OAK3, sh=1)
    k = popin('app5', 'fell'); label(c, 'STAYED UP 30 YEARS', 1440, 220, 72, CREAM, NAVY, .02)
    if k: label(c, 'FELL OVER', 480, 220, 84 * min(1.04, k), MUST, BROWN, -.02)
# ---------- the letter ----------
def s_sank(c, t, u, d):
    sheet(c, PINE, 'dots'); slots(c); k = [popin('end1', 'did', .3, n, q) for n, q in ((1, .5), (2, .6), (3, 1.35))]
    def wind(): c.set_source_rgb(*SKY); c.paint(); [line(c, [(-150 + 16 * j + 30 * i, -120 + 100 * i + 10 * math.sin(j * .5 + t * 5)) for j in range(15)], 13, WHITE) for i in range(3)]
    def weight(): end_on(c, 0, 40, .62, .25, t, mast=False)
    def paper(): record(c, 0, -20, 330, 420, .03, 9, sd=3); strip(c, -150, 150, 150, 120, 30, MUST, sh=.8)
    frame_(c, 420, 440, k[0], wind, 'THE WIND'); frame_(c, 960, 440, k[1], weight, 'THE WEIGHT'); frame_(c, 1500, 440, k[2], paper, 'THE MEASUREMENTS')
def s_again(c, t, u, d):
    """Back at the quay: she says it three times, and everybody looks."""
    q = [since('end2', w) + .15 for w in ('ran', 'told', 'three')]; h = sum(a * (ease(b / .5) - ease((b - .9) / .5) * (i < 2)) for i, (a, b) in enumerate(zip((.13, -.22, .34), q))); sheet(c, SKY); city(c, 560, -500, .7); sea(c, t, 600, (W1,)); m = 0 if q[0] < 0 else (1, -1, 1)[sum(a > 0 for a in q) - 1] * ease(q[sum(a > 0 for a in q) - 1] / .4); end_on(c, 760, 600, 1.0, h, t, men=m, mast=False); glass_sea(c, t, 600); quay(c, 780); who(c, 'hansson', 1380, 960, 560, look=(-1, 0), mouth='gasp'); who(c, 'fleming', 1600, 960, 580, look=(-1, 0), mouth='flat' if q[2] < 0 else 'gasp'); who(c, 'matsson', 1800, 960, 560, look=(-1, 0), mouth='gasp', brow=-1)
def s_worked(c, t, u, d):
    sheet(c, PINE, 'lines'); end_on(c, 560, 620, 1.05, .32 + .02 * math.sin(t * 2), t, mast=False, men=.95); k = popin('end3', 'worked', .3); x, y = 1350, 470
    if k: disc(c, x, y, 290 * min(1.03, k), CREAM, 24, sh=1.4); line(c, [(x - 130, y + 6), (x - 34, y + 110), (x + 150, y - 120)], 62, GREEN)
def s_silence(c, t, u, d):
    """What came after: three backs and a blank sheet on the ground."""
    sheet(c, DUSK); ridge(c, 560, shade(DUSK, .2), 16, 900, 1, sd=4, sh=.4); sea(c, t, 590, (rgb('A89A8C'), rgb('7E8784')), gap=70, amp=8); quay(c, 760, shade(STONE_, .2)); k = t * 26; [who(c, n, x + s * k, 890, 560, back=True, armL=(10 + 6 * math.sin(t * 6), 0), armR=(10 - 6 * math.sin(t * 6), 0), walk=math.sin(t * 6) * .6) for n, x, s in (('hansson', 420, -1), ('fleming', 1240, 1), ('matsson', 1600, 1))]; letter(c, 860, 890, 330, .08)
def s_here(c, t, u, d):
    """The drawer opens again."""
    k = ease(ramp(t, .2, 1.3)); sheet(c, OAK2); [line(c, [(-20, a), (W + 20, a)], 6, OAK3) for a in (150, 860)]; slab(c, 240, 230, 1680, 800, OAK3, sh=-.5, edge=0, sd=3); slab(c, 280, 260, 1640, 700, INKY, sh=0, sd=4); letter(c, 960, lerp(600, 400, k), 660, -.03 * (1 - k)); fy = lerp(480, 640, k); slab(c, 250, fy, 1670, fy + 230, OAK, sh=1.6, sd=5); disc(c, 960, fy + 115, 44, GOLD, 14, sh=1); disc(c, 960, fy + 115, 20, shade(GOLD, .3), 10, sh=0)
def s_write(c, t, u, d):
    desk(c); a = since('end5', 'your') + .05; b = since('end5', 'ship') + .15; c.save(); c.translate(960, 470); c.rotate(-.015); slab(c, -640, -390, 640, 390, WHITE, sh=1.5, sd=7); line(c, [(0, -380), (0, 380)], 2, BROWN, .15); line(c, [(-630, 0), (630, 0)], 2, BROWN, .15); s1, s2 = 'YOUR MAJESTY,', 'THE SHIP FALLS OVER.'; w1, w2 = width(s1, 110), width(s2, 136)
    c.save(); c.rectangle(-540, -300, w1 * clamp(a / .75), 200); c.clip(); ink(c, s1, -540, -150, 110, NAVY, 'l'); c.restore(); c.save(); c.rectangle(-540, -60, w2 * clamp(b / 1.1), 240); c.clip(); ink(c, s2, -540, 90, 136, NAVY, 'l'); c.restore()
    if b > 1.3: seal(c, 470, 260, 74 * min(1, out_back((b - 1.3) / .25, 2)))
    x, y = (-540 + w1 * clamp(a / .75), -160) if b < 0 else (-540 + w2 * clamp(b / 1.1), 70); quill(c, x, y + 8 * math.sin(t * 34) * (0 < a < .75 or 0 < b < 1.1), 1.25, .5) if b < 1.35 else None; c.restore()
def s_last(c, t, u, d):
    """An empty sheet, a quill, and room for one more name."""
    q = since('end6', 'somebody') + .1; k = ease(q / 1.0); sheet(c, NAVY, 'dots'); disc(c, 960, 470, 520, shade(NAVY, -.10), 26, sh=.5); letter(c, 760, 470, 760, -.03); 
    for i, (x, y, w, col, sl) in enumerate(((1190, 560, 1, SKINS[0], WAX), (420, 720, -1, SKINS[2], PINE), (1420, 330, 1, SKINS[3], OCH))):
        kk = ease((q - .22 * i) / .7)
        if kk > 0: hand_(c, x + w * 700 * (1 - kk), y + 500 * (1 - kk), 1.0, col, sl, w)
    quill(c, lerp(1250, 1130, k), lerp(330, 520, k) + 5 * math.sin(t * 2), 1.2, .5)
SHOTS_c = [(S0('crt1') - .40, s_cell), (S0('c1') - .10, s_oath), (S0('crt3') - .06, s_loose), (S0('crt4') - .06, s_wrote), (S0('crt5') - .06, s_reads), (S0('crt6') - .06, s_seventeen), (S0('crt7') - .06, s_boatswain), (S0('crt8') - .06, s_master), (A('crt8', 'and') - .1, s_gasp), (S0('crt9') - .06, s_followed), (A('crt9', 'and') - .1, s_portrait), (S0('crt10') - .06, s_words), (A('crt10', 'it', 2) - .1, s_god),
 (S0('crt11') - .06, s_suspects), (A('crt11', 'nobody') - .2, s_nobodyp), (S0('crt12') - .06, s_leaves), (A('crt12', 'and') - .1, s_medals), (S0('crt13') - .06, s_page), (A('crt13', 'they') - .1, s_experts), (A('crt13', 'and') - .1, s_belly),
 (S0('wit1') - .40, s_look5), (A('wit1', 'it') - .1, s_wreck), (S0('wit2') - .06, s_bell), (A('wit2', 'after') - .1, s_forget), (S0('wit3') - .06, s_franzen), (A('wit3', 'and') - .1, s_oak), (S0('wit4') - .06, s_pingpong), (A('wit4', 'or') - .1, s_ice), (S0('wit5') - .06, s_tunnels), (A('wit5', 'moved') - .1, s_lifts), (S0('wit6') - .06, s_up), (S0('wit7') - .06, s_witness), (A('wit7', 'so') - .1, s_measure), (S0('wit8') - .06, s_rulers), (S0('wit9') - .06, s_leftright), (A('wit9', 'and') - .1, s_heavy), (S0('wit10') - .06, s_rumor), (A('wit10', 'they') - .1, s_lens), (S0('wit11') - .06, s_hug), (A('wit11', 'but') - .1, s_flawed),
 (S0('app1') - .40, s_fourback), (A('app1', 'second') - .25, s_apple), (S0('app2') - .06, s_wider2), (S0('app3') - .06, s_carried), (A('app3', 'stayed') - .4, s_thirty), (S0('app4') - .06, s_barrier), (S0('app5') - .06, s_museum), (A('app5', 'its') - .15, s_fell),
 (S0('end1') - .35, s_sank), (S0('end2') - .06, s_again), (S0('end3') - .06, s_worked), (A('end3', 'its') - .15, s_silence), (S0('end4') - .06, s_here), (S0('end5') - .12, s_write), (S0('end6') - .06, s_last)]
SLIDES_c = dict(s_cell=(1, 0), s_wrote=(-1, 0), s_seventeen=(0, 1), s_suspects=(1, 0), s_page=(1, 0), s_look5=(0, 1), s_franzen=(0, -1), s_tunnels=(1, 0), s_rulers=(-1, 0), s_rumor=(1, 0), s_fourback=(1, 0), s_barrier=(-1, 0), s_sank=(1, 0), s_here=(0, 1))
