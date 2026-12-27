"""DL04, part c: the doctor who said it was not the smell, and the engineer."""
from ddl04_base import *
from ddl04_a import C, riverview, shelf, under_
from ddl04_b import heads, courtroom
def s_fright(c, t, u, d):
    sky(c, 'dusk', t); roofs(c, 760, rgb('7A4B4A'), 7, h=(80, 200)); slab(c, -60, 756, W + 60, H + 60, rgb('8F5C55'), sh=1, sd=1); wisp(c, 1240, 900, 4.6, t * .7, 190, 1, w=80); [(dot(c, 1240 + 4.6 * 40 * sin(12 * .62 - t * 1.8 + 2.1) + e * 60, 330, 30, WHITE), dot(c, 1240 + 4.6 * 40 * sin(12 * .62 - t * 1.8 + 2.1) + e * 60 - 8, 340, 14, INKY)) for e in (-1, 1)]
    [who(c, n, x, 930, 380, top=b, hanky=i % 2 == 0, look=(.9, -.8), mouth='gasp', lean=-.12, armL=(30, 40), armR=(40, 90)) for i, (n, x, b) in enumerate((('mp1', 380, POST), ('mp3', 560, TEAL), ('lady', 740, None), ('mp4', 900, MUST)))]; chapter(c, t, 3, 'THE WRONG NAME', '1858')
def s_doctors(c, t, u, d):
    wallpaper(c, rgb('4F6B7A'), y=900); shelf(c, 60, 60, 420, 4, 3); shelf(c, 1440, 60, 420, 4, 9); k = since('fou1', 'kill') > -.1; [who(c, n, 560 + 400 * i, 1120, 860 + 30 * (i == 1), mouth=talkm(t + .2 * i, 'frown'), tilt=.07 * sin(t * 5 + i), armR=(150, 8) if i == 1 else (24, 20), look=(0, .1)) for i, n in enumerate(('doc1', 'doc2', 'doc3'))]; (label(c, 'SMELL = DISEASE', 960, 150, 110, STINK, NAVY, -.02) if k else None)
def s_badair(c, t, u, d): sheet(c, rgb('3A4A3A'), 'dots'); [wisp(c, 140 + 230 * i, 1060, 2.9, t, 380, i, w=36) for i in range(9)]; label(c, 'BAD AIR', 960, 470, 230, CREAM, POST, -.03)
def s_dark(c, t, u, d):
    """More than ten thousand: the windows of a street go dark, one after the other. No joke here."""
    sky(c, 'night', t); r = random.Random(6); slab(c, -60, 900, W + 60, H + 60, rgb('232B42'), sh=0, sd=1); n = 0; N_ = 7 * 9
    for i in range(7):
        x = 40 + 266 * i; h = 520 + 70 * (i * 3 % 4); slab(c, x, 900 - h, x + 250, 900, rgb('46506E') if i % 2 else rgb('3C4562'), sh=.8, sd=i); cut(c, [(x - 8, 904 - h), (x + 125, 820 - h), (x + 258, 904 - h)], rgb('2C3550'), sh=.6, sd=i + 4)
        for a in range(3):
            for b in range(3): o = r.random(); q = clamp((u - .12 - .72 * o) / .06); slab(c, x + 28 + 70 * a, 940 - h + 40 + 140 * b, x + 78 + 70 * a, 940 - h + 130 + 140 * b, mix(LAMP, rgb('222A40'), q), sh=0, edge=0, sd=5)
    (label(c, 'MORE THAN 10,000', 960, 190, 96, CREAM, NAVY) if since('fou2', 'ten') > -.1 else None)
def s_snow(c, t, u, d): wallpaper(c, rgb('C6A56B'), y=900); hl, hr = who(c, 'snow', 960, 1160, 960, look=(.1, 0), brow=.2, armR=(34, 70), armL=(24, 20)); glass(c, hr[0] + 4, hr[1] + 36, .5, rgb('B9DDE0')); label(c, 'JOHN SNOW', 430, 240, 110, CREAM, NAVY, -.03) if t > .25 else None
def s_doors(c, t, u, d):
    sky(c, 'grey', t); slab(c, -60, 900, W + 60, H + 60, STONE3, sh=1, sd=1); X = lambda i: 240 + 480 * i - 60 * t
    for i in range(6):
        x = X(i); slab(c, x - 230, 130, x + 230, 900, (BRICK, STONE2, rgb('A46A5A'))[i % 3], sh=.6, sd=i); slab(c, x - 100, 400, x + 100, 900, IRON, sh=-.3, edge=0, sd=i + 2); o = i < (t * 1.0 + .6); (slab(c, x - 100, 400, x - 30, 900, (TEAL, PLUM, POST, LEAF)[i % 4], sh=.8, sd=3) if o else slab(c, x - 100, 400, x + 100, 900, (TEAL, PLUM, POST, LEAF)[i % 4], sh=.6, sd=3)); (who(c, ('lady2', 'night2', 'lady3', 'nav2', 'lady', 'gent')[i], x + 26, 1010, 620, legless=True, mouth='frown') if o else None); ink(c, str(38 + i), x, 370, 60, CREAM)
    slab(c, -60, 896, W + 60, H + 60, STONE3, sh=.8, sd=1); hl, hr = who(c, 'snow', 420 + 330 * t, 1010, 700, walk=.6 * sin(t * 8), top=NAVY, armR=(50, 60), look=(.4, -.1)); sheetp(c, hr[0] + 10, hr[1] - 20, 110, 140, .1, lines=4)
def pump(c, x, y, s, t, on_=True):
    with At(c, x, y, s): slab(c, -60, -560, 60, 0, rgb('3F5A4A'), sh=1.2, sd=1); cut(c, [(-80, -556), (0, -650), (80, -556)], rgb('2F463A'), sh=.8, sd=2); slab(c, -90, -40, 90, 0, STONE3, sh=.8, sd=3); strip(c, 50, -400, 170, -400, 40, rgb('3F5A4A'), sh=.8); strip(c, 160, -412, 160, -340, 40, rgb('3F5A4A'), sh=.6); a = .5 * sin(t * 4); strip(c, -50, -480, -50 - 220 * cos(a), -480 + 220 * sin(a) + 60, 24, IRON, sh=.8); (strip(c, 160, -340, 160, -96, 24, rgb('A9D3DA'), sh=.3) if on_ else None)
def s_pump(c, t, u, d): sheet(c, rgb('CDB98F'), 'dots'); roofs(c, 700, STONE3, 22, h=(200, 360)); slab(c, -60, 696, W + 60, H + 60, STONE, sh=1, sd=1); pump(c, 800, 930, 1.15, t); bucket(c, 985, 940, 1.15, WOOD, rgb('A9D3DA')); q = since('fou3', 'water') > -.1; who(c, 'snow', 1420, 960, 760, armL=(92, 6), look=(-.8, .3), top=NAVY); (label(c, 'IT\'S THE WATER', 480, 210, 96, CREAM, POST, -.03) if q else None)
def s_commit(c, t, u, d): wallpaper(c, rgb('6E5A74'), y=880); who(c, 'snow', 960, 1010, 780, mouth=talkm(t), armR=(60, 60), look=(.1, .1)); [wisp(c, 230, 800, 1.6, t, 300, 0)]; label(c, 'ONLY A SMELL', 420, 210, 90, STINK, NAVY, -.03) if since('fou3', 'only') > -.1 else None; heads(c, 850, 96, 9, t, 8, hats=0)
def s_snoq(c, t, u, d):
    sheet(c, rgb('C6A56B'), 'lines'); slab(c, -60, 900, W + 60, H + 60, WOOD2, sh=1, sd=1); cut(c, [(1080, 520), (1760, 520), (1700, 880), (1600, 930), (1240, 930), (1140, 880)], IRON, sh=1.3, sd=2); slab(c, 1050, 490, 1790, 540, SLATE, sh=.8, sd=3); [wisp(c, 1190 + 160 * i, 500, 1.7, t, 260, i) for i in range(4)]; [strip(c, 1250 + 130 * i, 520, 1230 + 150 * i, 400 + 10 * sin(t * 3 + i), 28, CREAM, sh=.6) or [disc(c, 1230 + 150 * i + e * 14, 394 + 10 * sin(t * 3 + i), 18, CREAM, 9, sh=.4) for e in (-1, 1)] for i in range(3)]
    who(c, 'snow', 560, 1260, 1080, mouth=saying('sno1'), look=(.6, 0), armR=(70, 20)); label(c, '1855', 180 + 60, 200, 100, CREAM, POST, -.04)
def journal(c, x, y, s, rot=0, fn=None):
    with At(c, x, y, s, rot): slab(c, -330, -430, 330, 430, rgb('F4EFE2'), sh=1.4, sd=1); ink(c, 'THE LANCET', 0, -330, 104, INKY); line(c, [(-290, -306), (290, -306)], 6, INKY); (fn() if fn else [line(c, [(a, b), (a + 270, b)], 6, INKY, .4) for a in (-290, 20) for b in range(-260, 410, 34)])
def s_laugh(c, t, u, d): wallpaper(c, rgb('4F6B7A'), y=900); j = 16 * abs(sin(t * 8)); [who(c, n, x, 1130 - j * (1 if i % 2 else .5), 840, mouth='grin', blink=int(t * 4 + i) % 2 == 0, armL=(30, 90), armR=(34, 96), tilt=.08 * sin(t * 8 + i)) for i, (n, x) in enumerate((('doc2', 420), ('doc1', 960), ('doc3', 1500)))]; journal(c, 960, 700, .46)
def s_lanq(c, t, u, d):
    sheet(c, rgb('4F6B7A'), 'lines'); table(c, 860, WOOD2)
    def art():
        slab(c, -290, -270, 290, 250, SKYB, sh=0, sd=5); slab(c, -290, 60, 290, 250, STONE3, sh=0, sd=6); disc(c, 60, 120, 130, IRON, 18, ry=44, sh=.4); q = .5 + .5 * sin(t * 2.4); who(c, 'snow', -140, 200, 330, armR=(96, 8), look=(.8, .6), top=NAVY); line(c, [(60, -20), (60, 60 + 50 * q)], 5, BROWN); (bucket(c, 60, 140 - 60 * q, .6, WOOD, MUD2)); wisp(c, 150, 120, .9, t, 260, 1); [line(c, [(-270, b), (270 - 160 * (b > 330), b)], 6, INKY, .45) for b in (290, 324, 358)]
    journal(c, 960, 500, .92, -.02, art)
def s_chair(c, t, u, d):
    """The room of a man who is not there any more."""
    wallpaper(c, rgb('8C7A62'), y=880); c.save(); c.translate(-60, 0); window(c, 1360, 360, 460, 520, lambda q: (sky(q, 'hot', t), roofs(q, 1000, STONE3, 3, h=(200, 400))), curtain=CREAM); c.restore(); flat(c, [(1080, 640), (1540, 640), (1180, 1080), (520, 1080)], LAMP, .22)
    slab(c, 520, 430, 800, 900, PLUM, sh=1, sd=1); slab(c, 500, 700, 830, 770, shade(PLUM, -.12), sh=.8, sd=2); [strip(c, a, 760, a, 960, 26, WOOD2, sh=.5) for a in (520, 810)]; slab(c, 900, 700, 1300, 740, WOOD, sh=1, sd=3); [strip(c, a, 740, a, 960, 26, WOOD2, sh=.5) for a in (930, 1270)]; glass(c, 1190, 700, .62, rgb('B9DDE0')); tophat(c, 660, 736, 62, .0, band=NAVY); sheetp(c, 1030, 694, 170, 14, 0, sh=.3)
def s_hottest(c, t, u, d): sky(c, 'hot', t); roofs(c, 700, STONE3, 31, h=(90, 260)); dome(c, 560, 560, 1.1); roofs(c, 900, shade(STONE3, .25), 32, h=(80, 220), sh=1); slab(c, -60, 896, W + 60, H + 60, shade(STONE3, .4), sh=0, sd=1); [wisp(c, 300 + 420 * i, 760, 1.2, t, 260, i, a=.6) for i in range(4)]
def s_lines(c, t, u, d):
    sheet(c, rgb('5E6E78'), 'dots'); k = lerp(1.0, 1.12, u)
    with At(c, 960, 470, k): slab(c, -640, -360, 640, 360, rgb('F4EFE2'), sh=1.4, sd=1); ink(c, 'THE LANCET, 26 JUNE 1858', 0, -262, 60, INKY); line(c, [(-560, -230), (560, -230)], 5, INKY); [line(c, [(-420, -120 + 50 * i), (lerp(-420, (420, 420, 420, 120)[i], ease(ramp(t, .2 + .3 * i, .5 + .3 * i))), -120 + 50 * i)], 12, INKY, .55) for i in range(4)]
    (label(c, 'CHOLERA: NOT MENTIONED', 960, 670, 84, CREAM, POST, -.01) if since('fou5', 'cholera') > -.1 else None)
def s_wrongway(c, t, u, d):
    wallpaper(c, rgb('7C3B3E'), y=900); window(c, 330, 380, 420, 520, lambda q: riverview(q, t, 6), curtain=rgb('4E7A54')); [wisp(c, 200 + 120 * i, 760, 2.0, t, 300, i) for i in range(3)]; [who(c, n, x, 1010, 700, top=b, lean=.10, look=(-.9, -.1), mouth='gasp', armL=(104, 10), armR=(20, 20)) for n, x, b in (('mp1', 860, POST), ('mp4', 1090, MUST))]
    postmark(c, 330, 420, 190, 'NOT THIS', '1858', -.2, k=clamp((since('fou6', 'isnt') + .05) / .14)); k = since('fou6', 'glass') > -.3; slab(c, 1420, 720, 1840, 764, WOOD, sh=1, sd=3); [strip(c, a, 764, a, 960, 28, WOOD2, sh=.5) for a in (1450, 1810)]; light(c, 1630, 600, 300, rgb('FFF3C0'), .5 if k else 0); glass(c, 1630, 720, 1.0, mix(rgb('B9DDE0'), MUD, .55)); (arrow(c, 1630, 340 + 16 * sin(t * 6), 170, 100, POST, pi / 2) if k else None)
def s_glass(c, t, u, d):
    sheet(c, rgb('3E5A6A'), 'dots'); light(c, 960, 480, 620, rgb('CDE8E4'), .35); table(c, 850, WOOD2); glass(c, 960, 880, 2.9, mix(rgb('B9DDE0'), MUD, .35 + .2 * sin(t)), .8); r = random.Random(4); [germ2(c, 960 + 150 * cos(i * 2.1 + t * .8), 620 + 170 * sin(i * 1.7 + t * .6), .5, t, i) for i in range(6)]
def germ2(c, x, y, s, t, i): 
    with At(c, x, y, s, t * .6 + i): line(c, [(-34, 0), (-16, -14), (8, -12), (34, 6)], 24, POST); line(c, [(34, 6), (62, 0 + 10 * sin(t * 9 + i)), (90, 8)], 6, POST)
def s_backwards(c, t, u, d):
    wallpaper(c, rgb('5E7B6A'), y=900); slab(c, 1300, 200, 1700, 900, WOOD2, sh=1, sd=1); slab(c, 1340, 240, 1660, 900, rgb('FBE7A8'), sh=-.4, edge=0, sd=2); light(c, 1500, 560, 420, a=.6); label(c, 'RIGHT ANSWER', 1500, 150, 76, CREAM, NAVY); wisp(c, 240, 1000, 3.0, t, 280, 1, w=54); x = lerp(700, 1500, ease(ramp(t, .1, d - .2))); who(c, 'mp1', x, 950, 720, top=POST, lean=.09, look=(-.9, -.1), mouth='gasp', armL=(104, 10), armR=(40, 60), walk=.7 * sin(t * 8))
# ---- further away ----
def s_dizzy(c, t, u, d): benches(c, t, y=520, hanky=True, seed=5); who(c, 'dizzy', 960, 1220, 940, mouth='flat', armR=(50, 60), armL=(50, 60)); docbox(c, 960, 1010, 1.5); chapter(c, t, 4, 'FURTHER AWAY', '1858')
def s_dizq(c, t, u, d):
    sheet(c, rgb('3B2B3E'), 'dots'); [ridge(c, 520 + 110 * i, (rgb('4C5230'), rgb('3A4027'), rgb('2A2F1F'))[i], 18, 320, t * .8 + i, sd=i) for i in range(3)]; [disc(c, 1500 + 90 * i, 170 + 40 * (i % 2), 90, rgb('55405A'), 12, sh=.5) for i in range(4)]
    x = 1380 + 40 * sin(t * .8); cut(c, [(x - 330, 560), (x + 330, 560), (x + 230, 670), (x - 230, 670)], WOOD2, sh=1.2, sd=1); parcel(c, x + 90, 575, .8, t, .03 * sin(t * 2), stink=3); cut(c, [(x - 260, 570), (x - 230, 330), (x - 170, 280), (x - 110, 330), (x - 80, 570)], INKY, sh=.8, sd=2); [dot(c, x - 170 + e * 20, 340, 7, LAMP) for e in (-1, 1)]; strip(c, x - 60, 260, x - 130, 740, 14, WOOD, sh=.5)
    who(c, 'dizzy', 420, 1300, 1080, mouth=saying('dis1'), armR=(96 + 8 * sin(t * 3), 14), look=(.8, 0)); label(c, 'BENJAMIN DISRAELI', 480, 130, 60, CREAM, NAVY, -.02)
def s_again(c, t, u, d): sheet(c, rgb('3F6B4A'), 'lines'); table(c, 830, WOOD2); parcel(c, 960, 900, 2.0, t, stink=4, fl=4, eyes=True)
def s_law(c, t, u, d):
    sheet(c, rgb('D8B27A'), 'dots'); q = since('fiv2', 'eighteen'); n = int(clamp((q + .1) / 1.3) * 18); label(c, '£3,000,000', 960, 190, 150, CREAM, NAVY, -.02)
    for i in range(n): x, y = 320 + 160 * (i % 9), 440 + 170 * (i // 9); disc(c, x, y, 62, rgb('F08A2E'), 14, sh=.7); ink(c, str(i + 1), x, y + 24, 62, CREAM)
    postmark(c, 960, 520, 230, 'LAW', '2 AUG 1858', -.12, k=popin('fiv2', 'law', .15) if since('fiv2', 'law') > -.08 else 0)
def s_argue(c, t, u, d):
    benches(c, t, y=470, seed=9); g = 1.2 * ease(ramp(t, .3, d - .2))
    for n, x, e in (('mp3', 560, 1), ('mp4', 1360, -1)): who(c, n, x, 1180, 900, mouth=talkm(t + (e > 0) * .35, 'frown'), look=(.8 * e, 0), brow=1, armR=(90 + 10 * sin(t * 6), 20) if e > 0 else (20, 20), armL=(90 + 10 * sin(t * 6), 20) if e < 0 else (20, 20)); hc = WHO[n]['haircol']; (cut(c, [(x - 74, 500), (x + 74, 500), (x + 60, 540 + 170 * g), (x, 560 + 240 * g), (x - 60, 540 + 170 * g)], hc, sh=.6, sd=2) if g > .05 else None); (line(c, [(x - 22, 536), (x + 22, 536)], 9, rgb('5A1F1A')) if g > .05 else None)
    label(c, f'{1848 + int(10 * clamp(t / (d - .3)))}', 960, 170, 120, CREAM, POST)
def s_137(c, t, u, d):
    wallpaper(c, rgb('6C5B4B'), y=900); who(c, 'gurn', 960, 1080, 780, mouth='gasp', armL=(120, 20), armR=(120, 20), look=(0, .4)); r = random.Random(3); k = u * 1.5; n = int(56 * clamp(k)); [strip(c, *(lambda x, y, a: (x - 190 * cos(a), y - 190 * sin(a), x + 190 * cos(a), y + 190 * sin(a)))(r.uniform(100, 1820), 1000 - 9.5 * i * .9 + 30 * r.random(), r.uniform(-.3, .3)), 50, (CREAM, rgb('8FB3C9'), STONE, WHITE)[i % 4], sh=.8) for i in range(n)]; label(c, '137 PLANS', 960, 200, 140, CREAM, POST, -.03)
def s_openwin(c, t, u, d):
    wallpaper(c, rgb('7C3B3E'), y=900); k = ease(ramp(since('fiv3', 'open'), -.2, .1)); window(c, 1480, 380, 480, 540, lambda q: riverview(q, t, 0), curtain=rgb('4E7A54'), open_=k); [wisp(c, 1330 + 90 * i, 640, .8 + 1.6 * k, t, 250 + 60 * k, i) for i in range(4)] if k > .05 else None; [who(c, n, x, 1160, 780, legless=True, hanky=k > .4 and i != 1, armR=(34, 60) if i == 1 else (20, 20), look=(.8 if k > .3 else 0, .3), mouth='flat' if k < .3 else 'gasp') for i, (n, x) in enumerate((('mp3', 280), ('dizzy', 620), ('mp2', 960)))]; table(c, 830, WOOD2); sheetp(c, 700, 880, 420, 110, .0, lines=3)
    if k > .3: x = 640 + 130 * ((t * 5) % 1); strip(c, x, 890, x + 50, 770, 10, WHITE, 24, sh=.5)
def s_baz(c, t, u, d): wallpaper(c, rgb('7E9AA8'), y=900); [slab(c, 1200, 130 + 230 * i, 1800, 330 + 230 * i, rgb('2F5FA8'), sh=.8, sd=i, tex='grid') for i in range(3)]; [c.new_path() or c.arc(1500, 235 + 230 * i, 70, 0, 7) or c.set_source_rgb(*CREAM) or c.set_line_width(8) or c.stroke() for i in range(3)]; who(c, 'baz', 700, 1170, 960, armR=(92, 12), look=(.3, 0), mouth=talkm(t, 'smile'), top=None); label(c, 'JOSEPH BAZALGETTE', 520, 150, 70, CREAM, NAVY, -.02)
def s_catch(c, t, u, d):
    """The bank cut open: the old drain runs to the river; the big tunnel under the bank catches it."""
    sky(c, 'pale', t); roofs(c, 330, BRICK, 5, x1=1240, h=(90, 190), sh=1); cut(c, [(-60, 326), (1240, 326), (1330, 760), (1330, H + 60), (-60, H + 60)], rgb('A07A4E'), sh=1, sd=1); water(c, 700, t) if False else None; c.save(); c.rectangle(1300, 0, 700, H); c.clip(); water(c, 640, t); c.restore(); cut(c, [(1240, 326), (1330, 326), (1360, H + 60), (1270, H + 60)], STONE2, sh=.8, sd=2)
    k = ease(ramp(since('fiv4', 'catch'), -.2, .4)); strip(c, 200, 400, 1310, 640, 90, BRICK2, sh=.8); strip(c, 200, 400, 1310, 640, 60, rgb('3A2A26'), sh=0)
    if k > 0: disc(c, 960, 640, 190 * k, BRICK, 26, sh=1.2); disc(c, 960, 640, 150 * k, rgb('3A2A26'), 24, sh=-.3, edge=0)
    for i in range(5):
        q = (t * .42 + i / 5) % 1; x = lerp(220, 1420, q); y = 400 + (x - 200) * .216 + 26
        if k > .5 and x > 930: f = (x - 930) / 490; x, y = 940 + 30 * sin(i * 3), min(740, 590 + 700 * f * f) - 0; (parcel(c, 896 + 32 * i, 764, .26, t, .05, stink=0))
        elif x < 1400: parcel(c, x, y, .30, t, .2, stink=0)
    if k > .5: arrow(c, 960, 560, 110, 70, MUST, 0)
def s_mapsew(c, t, u, d):
    k = ease(ramp(t, .2, d - .5)); londonmap(c, t, sew=k); [parcel(c, lerp(430, 1330, (t * .22 + i / 5) % 1 * k), lerp(480 + 150 * (i % 2), 500 + 120 * (i % 2), ((t * .22 + i / 5) % 1)), .22, t, stink=0) for i in range(5)] if k > .4 else None; pinflag(c, 'OUT HERE', 1350, 440, 56, MUST, k=popin('fiv4', 'other')); label(c, 'WEST', 170, 880, 60, CREAM, NAVY); label(c, 'EAST', 1560, 880, 60, CREAM, NAVY)
def s_82(c, t, u, d):
    tunnel(c, 0, 960, 420, 340, 0, BRICK, (rgb('A07A4E'), rgb('8B6840')), level=.5, dark=.7); who(c, 'nav', 520, 960, 560, armR=(70 + 40 * abs(sin(t * 6)), 20), look=(-.5, 0)); who(c, 'nav2', 1400, 960, 580, armL=(70 + 40 * abs(cos(t * 6)), 20), look=(.5, 0)); bricks(c, 230, 780, 470, 900, BRICK, clamp(t / 1.2), sd=4); lamp2(c, 960, 150); label(c, '82 MILES', 960, 250, 140, CREAM, NAVY, -.02)
def lamp2(c, x, y): light(c, x, y + 60, 360, a=.5)
def s_bricks(c, t, u, d): sky(c, 'pale', t); k = ease(ramp(t, .1, d - .6)); bricks(c, -60, 100, W + 60, H, BRICK, k); label(c, f'{int(318 * k):,} MILLION' if k < 1 else '318 MILLION', 960, 470, 190, CREAM, POST, -.01)
def s_lid(c, t, u, d):
    sky(c, 'blue', t); parliament(c, 1500, 470, .42); slab(c, -60, 466, 1300, 1140, STONE2, sh=1, sd=1); c.save(); c.rectangle(1290, 0, 700, H); c.clip(); water(c, 640, t, cols=(CLEAN, CLEAN2, CLEAN3)); c.restore(); slab(c, -60, 440, 1330, 486, STONE, sh=.8, sd=2); slab(c, 1250, 380, 1330, 1140, STONE3, sh=1, sd=3); [tree(c, 180 + 420 * i, 444, 1.6, LEAF, WOOD2) for i in range(3)]; [lamp_(c, 390 + 420 * i, 444, .62, False) for i in range(3)]
    for i, (n, b) in enumerate((('mp1', POST), ('lady2', None), ('gent', MUST))): who(c, n, (120 + 420 * i + 60 * t) % 1240, 446, 260, top=b, walk=.6 * sin(t * 6 + i), mouth='smile')
    disc(c, 620, 740, 220, BRICK, 26, sh=1); disc(c, 620, 740, 176, rgb('3A2A26'), 24, sh=-.3, edge=0); [parcel(c, 620 + 80 * (i - 1), 860 + 5 * sin(t * 4 + i), .36, t, .08 * sin(t * 3 + i), stink=0) for i in range(3)]; (arrow(c, 620, 500 + 10 * sin(t * 6), 1, 1, POST) if False else None); (label(c, 'THE LID', 1030, 560, 80, MUST, NAVY, .02) if since('fiv5', 'lid') > -.1 else None)
def s_twice(c, t, u, d):
    sheet(c, rgb('C7BFA2'), 'grid'); k = out_back(ramp(since('fiv6', 'twice'), -.1, .3), 1.4) if since('fiv6', 'twice') > -.1 else 0; 
    for x, r, s in ((560, 150, .5), (1270, 300 * k, .5)):
        if r > 5: disc(c, x, 500, r + 44, BRICK, 28, sh=1.2); disc(c, x, 500, r, rgb('3A2A26'), 26, sh=-.4, edge=0); parcel(c, x, 500 + r * .82, s, t, stink=0)
    label(c, 'NEEDED', 560, 800, 74, CREAM, NAVY); (label(c, 'BUILT?', 1270, 160 + 720, 74, MUST, NAVY) if k else None)
def s_quote(c, t, u, d): sheet(c, rgb('35506E'), 'lines'); slab(c, 640, 180, 1800, 700, CREAM, sh=1.5, sd=1); ink(c, "“WE'RE ONLY GOING", 1220, 370, 128, NAVY); ink(c, "TO DO THIS ONCE.”", 1220, 540, 128, NAVY); ink(c, 'FAMOUS', 1220, 650, 60, POST); who(c, 'baz', 330, 1190, 900, look=(.8, -.2), mouth='flat', brow=0, armR=(30, 90)); (letters(c, '?', 330, 330, 220, MUST, 1, .1) if since('fiv6', 'wonderful') > -.1 else None)
def s_search(c, t, u, d):
    table(c, -60, WOOD2); nf = since('fiv6', "couldnt") > -.1; o = (t * 260) % 1000 if not nf else 120
    slab(c, 460, -60, 1460, H + 60, rgb('F4EFE2'), sh=1.3, sd=1); r = random.Random(2); [line(c, [(540, y), (r.uniform(1240, 1390), y)], 9, INKY, .4) for y in [(60 * i - o) % 1200 - 60 for i in range(20)]]
    x, y = 960 + 240 * sin(t * 1.7), 440 + 120 * sin(t * 2.6); strip(c, x + 130, y + 130, x + 330, y + 330, 60, BROWN, 76, sh=1.2); disc(c, x, y, 200, MUST, 30, sh=1.3); disc(c, x, y, 170, rgb('F7FBFA'), 28, sh=0, edge=0); 
    if nf: ink(c, 'NOPE', x, y + 48, 130, POST)
    else:
        c.save(); c.new_path(); c.arc(x, y, 168, 0, 7); c.clip(); [line(c, [(x - 150, yy), (x + 150, yy)], 22, INKY, .45) for yy in [y - 200 + (110 * i - o * 1.8) % 440 for i in range(4)]]; c.restore()
def s_growth(c, t, u, d):
    londonmap(c, t, sew=1, river=(CLEAN, CLEAN2)); r = random.Random(12); k = ease(ramp(t, .2, d - .3))
    for i in range(70):
        a = r.uniform(0, 6.28); R = r.uniform(300, 560); X, Y = 700 + R * cos(a) * 1.0, 560 + R * sin(a) * .62; q = clamp(k * 70 - i)
        if q > 0 and 60 < X < 1500 and 120 < Y < 900: c.save(); c.translate(X, Y); c.set_dash([9, 7]); c.new_path(); c.rectangle(-21 * q, -18 * q, 42 * q, 36 * q); c.set_source_rgb(*NAVY); c.set_line_width(4); c.stroke(); c.set_dash([]); c.restore()
    label(c, 'NOT YET', 1240, 270, 76, CREAM, NAVY, .03) if t > .6 else None
def engine(c, x, y, s, t):
    """A beam engine: a great beam that rocks on a column."""
    with At(c, x, y, s):
        a = .20 * sin(t * 1.8); [strip(c, e * 60, 0, e * 40, -520, 46, rgb('8E3F2B'), 34, sh=1) for e in (-1, 1)]; slab(c, -120, -40, 120, 0, IRON, sh=.8, sd=1); [strip(c, e * 380, -540 + e * 380 * sin(a), e * 380, -200 + e * 380 * sin(a) * .9, 24, STONE, sh=.6) for e in (-1, 1)]; slab(c, 310, -220, 450, 0, TEAL, sh=1, sd=2); slab(c, 290, -240, 470, -210, MUST, sh=.6, sd=3); disc(c, -380, -110, 150, POST, 24, sh=1); disc(c, -380, -110, 116, rgb('E9D9A8'), 22, sh=0, edge=0); [line(c, [(-380, -110), (-380 + 120 * cos(t * 1.8 + q), -110 + 120 * sin(t * 1.8 + q))], 14, POST) for q in (0, 1.05, 2.1, 3.14, 4.19, 5.24)]
        with At(c, 0, -540, 1, a): cut(c, [(-430, -20), (-120, -66), (120, -66), (430, -20), (430, 24), (120, 60), (-120, 60), (-430, 24)], TEAL, sh=1.2, sd=4); disc(c, 0, 0, 40, MUST, 14, sh=.6)
def hall(c): sheet(c, rgb('E3C9A2')); [strip(c, 130 + 330 * i, 0, 130 + 330 * i, 900, 50, POST, sh=.8) for i in range(6)]; [cut(c, [(150 + 330 * i, 0), (440 + 330 * i, 0), (440 + 330 * i, 120), (400 + 330 * i, 50), (190 + 330 * i, 50), (150 + 330 * i, 120)], rgb('4E7A54'), sh=.6, sd=i) for i in range(6)]; slab(c, -60, 890, W + 60, H + 60, IRON, sh=1, sd=1, tex='grid')
def s_prince(c, t, u, d): hall(c); engine(c, 1300, 900, 1.15, t); k = ease(ramp(since('fiv7', 'open'), -.2, .2)); strip(c, 700, 900, 700 + 90 * k, 640, 26, IRON, sh=.8); disc(c, 700 + 92 * k, 630, 32, MUST, 12, sh=.6); who(c, 'prin', 460, 980, 760, armR=(lerp(78, 86, k), 6), mouth='smile', look=(.7, .1)); label(c, 'CROSSNESS, APRIL 1865', 560, 160, 74, CREAM, NAVY, -.02)
def s_lunch(c, t, u, d):
    hall(c); engine(c, 960, 640, 1.0, t); low = since('fiv7', 'sewage') > -.6
    for i, (n, x) in enumerate((('mp2', 250), ('baz', 610), ('prin', 960), ('lady2', 1310), ('mp1', 1670))): who(c, n, x, 1030, 640, legless=True, armL=(30, 100), armR=((130, 14) if int(t * 1.6 + i * .7) % 3 == 0 else (30, 100)), mouth='smile' if i != 1 else 'talk', look=(.3 * (-1) ** i, .2))
    slab(c, -60, 760, W + 60, 830, WHITE, sh=1, sd=5); [disc(c, 250 + 355 * i, 772, 92, rgb('F3E9D2'), 16, ry=22, sh=.5) or disc(c, 250 + 355 * i, 756, 48, (BRICK, LEAF, MUST, ROSE, BRICK)[i], 11, ry=24, sh=.4) for i in range(5)]; slab(c, -60, 828, W + 60, 880, IRON, sh=.6, sd=6); slab(c, -60, 880, W + 60, H + 60, rgb('3A2A26'), sh=0, sd=7); [parcel(c, (i * 330 + t * 180) % 2150 - 90, 1010, .40, t, .1 * sin(t * 4 + i), stink=0) for i in range(7)]
def s_east(c, t, u, d): londonmap(c, t, sew=1, river=(CLEAN, CLEAN2), names=False); k = ease(ramp(t, .2, d - .7)); pinflag(c, 'LONDON BRIDGE', *river_at(.44), 46, side=0, k=1, up=250); p = (lerp(840, 1345, k), lerp(480, 500, k)); line(c, [(840, 440), (p[0], 440)], 8, POST, dash=[22, 16]); parcel(c, p[0], p[1] + 34, .42, t, stink=1, legs=9); label(c, f'{int(14 * k)} MILES', (840 + p[0]) / 2, 380, 70, CREAM, POST) if k > .3 else None
def s_gone(c, t, u, d): sky(c, 'blue', t); parliament(c, 960, 690, .78); wall_(c, 686, STONE2, 60); water(c, 750, t, cols=(CLEAN, CLEAN2, CLEAN3)); (label(c, 'AWAY', 960, 180, 170, MUST, NAVY, -.03) if since('fiv8', 'away') > -.1 else None); steamer(c, 300 + 60 * t, 900, .5, t)
SHOTS_c = [(S0('fou1') - .4, s_fright), (C('fou1', 'most'), s_doctors), (S0('fou2') - .3, s_badair), (C('fou2', 'and'), s_dark), (S0('fou3') - .3, s_snow), (C('fou3', 'followed'), s_doors), (C('fou3', 'and'), s_pump), (C('fou3', 'he'), s_commit), (S0('sno1') - .1, s_snoq), (S0('fou4') - .2, s_laugh), (S0('lan1') - .15, s_lanq), (S0('fou5') - .4, s_chair), (C('fou5', 'it'), s_hottest), (C('fou5', 'the', 4), s_lines), (S0('fou6') - .4, s_wrongway), (C('fou6', 'its', 1), s_glass), (C('fou6', 'and'), s_backwards),
 (S0('fiv1') - .4, s_dizzy), (S0('dis1') - .1, s_dizq), (S0('fiv2') - .3, s_again), (C('fiv2', 'he'), s_law), (S0('fiv3') - .3, s_argue), (C('fiv3', 'theyd'), s_137), (C('fiv3', 'its'), s_openwin), (S0('fiv4') - .3, s_baz), (C('fiv4', 'dont'), s_catch), (C('fiv4', 'with'), s_mapsew), (S0('fiv5') - .3, s_82), (C('fiv5', 'three'), s_bricks), (C('fiv5', 'and', 2), s_lid), (S0('fiv6') - .3, s_twice), (C('fiv6', 'and'), s_quote), (C('fiv6', 'i'), s_search), (S0('fiv7') - .3, s_growth), (C('fiv7', 'in'), s_prince), (C('fiv7', 'there', 2), s_lunch), (S0('fiv8') - .3, s_east), (C('fiv8', 'away') - .25, s_gone)]
SLIDES_c = dict(s_fright=(-1, 0), s_snow=(1, 0), s_dizzy=(1, 0), s_argue=(0, 1), s_baz=(1, 0), s_twice=(0, -1), s_growth=(1, 0))
