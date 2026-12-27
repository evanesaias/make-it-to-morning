"""DL03, part e: what the holes are for, and a dime."""
from ddl03_base import *
def s_new(c, t, u, d): sky(c, 'sun', t); shore(c, 800); sea(c, 800, t); bridge(c, 330, 1590, 610, 0, scale=1.3, tower=380, truss=True, col=rgb('A9C6A8')); [car(c, (200 + 420 * i + t * 120) % 2100 - 100, 608, .24, (RED, LEMON, NAVY, CORAL, WHITE)[i], t=t) for i in range(5)]; (label(c, '1950', 960, 250, 130, CREAM, NAVY, -.02) if t < 3.0 and t > .3 else None)
def s_frame(c, t, u, d):
    sky(c, 'sun', t, False); sea(c, 860, t); slab(c, 60, 214, 1860, 256, ROAD, sh=1, sd=1); trussel(c, 160, 1840, 256, 480, rgb('A9C6A8'), ease(ramp(t, .1, 1.0))); k = since('end1', 'thirty') > -.1
    if k: line(c, [(100, 256), (100, 736)], 8, CORAL); [line(c, [(76, y), (124, y)], 8, CORAL) for y in (256, 736)]; label(c, '33 FEET', 330, 500, 90, LEMON, NAVY)
    if since('end1', 'does') > -.1: who(c, 'eld', 1610, 1010, 560, mouth='smile', brow=.2, look=(-.6, -.3), armL=(30, 110), armR=(30, 110))
def s_grate(c, t, u, d):
    sky(c, 'fog', t); sea(c, 560, t); r = Road(t, half=1500, lamx=.6); r.draw(c, col=rgb('A9C6A8'), paint_=False)
    for x0, x1 in ((-.62, -.44), (-.09, .09), (.44, .62)):
        Z = [1.05 * 1.12 ** i for i in range(27)]
        for a, b in zip(Z, Z[1:]): p, q, s, v = r(a, x0), r(a, x1), r(b, x1), r(b, x0); flat(c, [(p[0], p[1]), (q[0], q[1]), (s[0], s[1]), (v[0], v[1])], SEA2); line(c, [(p[0], p[1]), (q[0], q[1])], max(1.5, 15 / a), IRON); 
        for j in range(4): x = lerp(x0, x1, j / 3); p, q = r(1.05, x), r(20, x); flat(c, [(p[0] - 6, p[1]), (p[0] + 6, p[1]), (q[0] + 1, q[1]), (q[0] - 1, q[1])], IRON)
def s_wind2(c, t, u, d):
    sky(c, 'fog', t); sea(c, 870, t); [slab(c, a, 420, b, 470, ROAD, sh=1, sd=i) for i, (a, b) in enumerate(((160, 560), (700, 900), (1020, 1220), (1360, 1760)))]; slab(c, 160, 780, 1760, 808, rgb('A9C6A8'), sh=.8, sd=9); [strip(c, a, 470, b, 790, 22, rgb('8FB08F'), sh=.5) for a, b in ((180, 560), (900, 560), (1020, 1360), (1740, 1360))]
    for g, x in enumerate((630, 960, 1290)):
        for i in range(3): q = (t * .7 + i / 3 + g * .17) % 1; y = lerp(860, 60, q); X = x + 20 * sin(q * 9 + i); line(c, [(X + 14 * sin(k * .8 + t * 5), y + 26 * k) for k in range(8)], 11, WHITE, .95 * sin(pi * q)); line(c, [(X - 22, y + 26), (X, y), (X + 22, y + 26)], 11, WHITE, .95 * sin(pi * q))
def gg(c, t, mood, amp=0, tw=0, br=False, ph=None): sky(c, mood, t); cut(c, [(-60, 860), (-60, 560), (160, 540), (420, 700), (520, 860)], rgb('8C7A5A'), sh=1, sd=1); cut(c, [(1980, 860), (1980, 600), (1800, 590), (1560, 720), (1440, 860)], rgb('7F8A5C'), sh=1, sd=2); sea(c, 810, t, 24, 2); bridge(c, 300, 1620, 610, t, amp=amp, nodes=2, tw=tw, ph=ph, col=ORANGE, scale=1.35, tower=430, truss=True, hz=.35)
def s_gg(c, t, u, d): gg(c, t, 'storm', tw=70, ph=.05 + t / 5); gust(c, t, 80, 740, 10, 1700); leaves(c, t, 6, 1300); (label(c, '1951', 960, 250, 120, CREAM, NAVY, -.02) if t < 2.4 and t > .2 else None)
def s_brace(c, t, u, d):
    sheet(c, rgb('F0CDB0'), 'dots'); k = ease(ramp(since('end3', 'braced'), -.9, .1)); [slab(c, 200, y, 1720, y + 44, ORANGE, sh=1.1, sd=i) for i, y in enumerate((250, 690))]; [strip(c, x, 270, x, 714, 24, shade(ORANGE, .14), sh=.6) for x in range(220, 1721, 250)]
    for i in range(6):
        if k * 6 > i: q = min(1, k * 6 - i); a, b = 220 + 250 * i, 470 + 250 * i; strip(c, a, 290, lerp(a, b, q), lerp(290, 690, q), 24, LEMON, sh=.8); strip(c, a, 690, lerp(a, b, q), lerp(690, 290, q), 24, LEMON, sh=.8)
    ink(c, 'FROM BELOW', 960, 840, 60, BROWN)
def s_tunnel(c, t, u, d): lab(c, t, rgb('C9D6DA')); fan(c, 260, 460, 1.0, t); slab(c, 216, 680, 304, 850, IRON, sh=1); model(c, 780, 1420, 480, t, amp=5); [line(c, [((x + t * 800) % 1500 + 420, y), ((x + t * 800) % 1500 + 560, y)], 8, WHITE, .8) for x, y in [(300 * i + 150 * (j % 2), 330 + 75 * j) for i in range(5) for j in range(4)]]; (who(c, 'prof', 1720, 1030, 660, coat=WHITE, stripe=None, tie=CORAL, skin=SKINS[2], haircol=INKY, look=(-1, .1), armL=(50, 60), mouth='flat') if since('end4', 'somebody') > -.3 else None)
def s_gates(c, t, u, d): sky(c, 'sun', t); shore(c, 800); sea(c, 800, t, 8); bridge(c, 330, 1590, 610, 0, scale=1.3, tower=380, truss=True, col=rgb('A9C6A8')); gauge(c, 960, 320, 150, 30 + 14 * sin(t * 2), k=out_back(ramp(t, .1, .4), 1.5))
def s_strong(c, t, u, d):
    sheet(c, rgb('E9DDBF'), 'lines'); sheetp(c, 960, 470, 1240, 680, .01, WHITE, 1.5); ink(c, 'HOW STRONG IS IT?', 960, 380, 130, NAVY); (ink(c, 'VERY.', 960, 620, 200, PINE) if since('end5', 'right') > -.1 else None)
def s_question(c, t, u, d):
    k = since('end5', 'question', 2); sky(c, 'storm', t); shore(c, 800); sea(c, 800, t, 26, 3); bridge(c, 330, 1590, 640, t, tw=210, ph=.1 + t / 5, scale=1.1, tower=330); gust(c, t, 80, 700, 8, 1300, .6); q = out_back(ramp(since('end5', 'what'), -.1, .3), 1.4)
    if q > .02:
        with At(c, 960, 300, q, -.015): label(c, 'WHAT DO YOU DO,', 0, -70, 120, CREAM, NAVY); (label(c, 'WHEN IT’S WINDY?', 0, 100, 120, LEMON, NAVY) if since('end5', 'when') > -.1 else None)
def s_trous(c, t, u, d):
    sky(c, 'storm', t); grounds(c, 850); shore(c, 850, gap=(1700, 1900)); who(c, 'brown', 900, 1000, 780, mouth='o', brow=-1, armL=(26, 20), armR=(26, 20), look=(0, .4), lean=.03 * sin(t * 5)); 
    q = 780 / 1000
    for e in (-1, 1): X, Y = 900 + e * 53 * q, 1000 - 185 * q; cut(c, [(X - 34 * q, Y - 40 * q), (X + 6 * q, Y - 54 * q), (X + 36 * q, Y - 26 * q), (X + 28 * q, Y + 34 * q), (X - 8 * q, Y + 48 * q), (X - 38 * q, Y + 20 * q)], WHO['brown']['skin'], sh=-.3, sd=2)
def s_dime(c, t, u, d):
    sheet(c, CORAL, 'dots'); [(disc(c, x, 470, 210 * min(1.05, k), STEEL, 28, sh=1.5, sd=i), disc(c, x, 470, 176 * min(1.05, k), shade(STEEL, -.2), 28, sh=-.3, edge=0), ink(c, '10¢', x, 530, 170 * min(1, k), NAVY)) for i, (x, k) in enumerate(((620, out_back(ramp(t, .1, .4), 1.6)), (1300, popin('end6', 'owed')))) if k > .05]; (label(c, 'THERE', 620, 780, 80, CREAM, NAVY) if t > .5 else None); (label(c, 'AND BACK', 1300, 780, 80, LEMON, NAVY) if since('end6', 'back') > -.2 else None)
def s_booth(c, t, u, d):
    sky(c, 'fog', t); shore(c, 800, trees=False); sea(c, 800, t, 8); bridge(c, -260, 820, 560, 0, scale=1.0, tower=330, gone=.97); grounds(c, 880); q = since('end6', 'looked') > -.1; booth(c, 1360, 930, 1.45, t=t, look=(-1, -.1) if q else (0, .5), mouth='flat', brow=-.4 if q else 0, armL=(20, 30)); who(c, 'brown', 960, 1020, 560, look=(1, -.1), mouth='o', brow=-1, armR=(70, 20))
def s_skip(c, t, u, d):
    k = S0('tol1') - NOW[0]; sky(c, 'fog', t); sheet(c, DEEP, 'dots'); slab(c, 330, 90, 1590, 1140, CREAM, sh=1.6, sd=1); slab(c, 450, 180, 1470, 800, DEEP, sh=-.5, sd=2, edge=0); c.save(); c.rectangle(450, 180, 1020, 620); c.clip(); s = S0('tol1'); n = NOW[0]; w = WHO['toll']; cut(c, [(560, 860), (640, 700), (840, 640), (1080, 640), (1280, 700), (1360, 860)], w['coat'], sh=1, sd=3); face(c, 960, 460, 180, w['skin'], hair='short', haircol=w['haircol'], hat='cap', hatcol=NAVY, tash=True, look=(-.9, 0) if n < s - .45 else (0, .1), mouth='talk' if s <= n < S1('tol1') else 'flat', brow=-.3, blink=S1('tol1') + .9 < n < S1('tol1') + 1.05); c.restore(); slab(c, 360, 790, 1560, 860, WOOD, sh=1.2, sd=4)
    if n > S1('tol1') + .35: q = out_cubic(ramp(n, S1('tol1') + .35, S1('tol1') + .8)); disc(c, lerp(960, 690, q), 776, 40, STEEL, 16, sh=.8, ry=17)
SHOTS_e = [(S0('end1') - .4, s_new), (A('end1', 'steel') - .3, s_frame), (S0('end2') - .1, s_grate), (A('end2', 'theyre') - .1, s_wind2), (S0('end3') - .1, s_gg), (A('end3', 'and') - .1, s_brace), (S0('end4') - .1, s_gates), (A('end4', 'as') - .1, s_tunnel), (S0('end5') - .1, s_strong), (A('end5', 'the', 3) - .1, s_question), (S0('end6') - .1, s_trous), (A('end6', 'then') - .1, s_dime), (A('end6', 'the', 2) - .1, s_booth), (S0('tol1') - .5, s_skip)]
SLIDES_e = dict(s_new=(-1, 0), s_trous=(1, 0))
