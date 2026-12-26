"""Long 4, third part: night five (the parade) and the morning."""
from L4_b import *

# ---------------- the parade itself ----------------
PCOL = 2      # who walks where: him, the band two by two, then the families hand in hand, and at the very end somebody who eats the flowers
def paradeband(c, t, x, y, s, n=19, gap=150, z=1.0, face=1, u=None, mood=None, look=(.8, 0), rows=2, ph=None):
    """The band in two rows behind (x, y), marching to the right. Every player is a little late."""
    p = walk4(t) if ph is None else ph; order = [18, 0, 3, 2, 4, 7, 9, 1, 6, 5, 14, 8, 11, 17, 10, 12, 16, 13, 15][:n]
    for row in (1, 0):
        for j, i in enumerate(order):
            if j % 2 != row: continue
            xx = x - (j // 2) * gap * 1.0 - (gap * .5 if row else 0); yy = y - (34 if row else 0); a = p + (j % 5) * .16; musician(c, xx, yy, s * (.95 if row else 1), i, t, (.5 + .5 * math.sin(a)) if u is None else u, z, walk=a, face=face, look=look, mood=mood)
def paradefam(c, t, x, y, s, who, z=1.0, gap=.42, mood=None, look=(.8, 0), ph=None, ends=(None, None)):
    """A family, hand in hand, marching to the right. who: from the last one to the first one."""
    p = walk4(t) if ph is None else ph; xs = [x]
    for a, b in zip(who, who[1:]): pa, pb = [FAM[q] if isinstance(q, str) else q for q in (a, b)]; xs.append(xs[-1] + s * gap * (.62 + .19 * (pa.h + pb.h)))
    return chain4(c, [(w, xx, y, s) for w, xx in zip(who, xs)], t, z, walk=p, look=look, mood=mood, ends=ends), xs
def garlands(c, t, cx, z=1.0): pass
def dawnness(t): return ease(ramp(t, S0('n5m'), S0('n6a')))

# ---------------- night five: before it starts ----------------
def s_ways(c, t, u, d):
    """Two lines on the map: a short one and a long one."""
    o = lambda i: A('n5a', i) - (t - u); k1, k2 = ease((u - o(18)) / 1.0), ease((u - o(24)) / 1.2); map4(c, t, x=1000, y=520, z=1.12, labels=0, k1=k1, k2=k2, only=(('PARK', 760, 560), ('FOOTBALL FIELD', 1650, 470))); tag3(c, '1', 1180, 850, 110, pop(u, o(17), .2, 2), PAPER, 'E8354A'); tag3(c, '2', 1210, 170, 110, pop(u, o(23), .2, 2), PAPER, '2F6BD8'); tag3(c, 'OLD BRIDGE', 1500, 850, 58, pop(u, o(20), .2, 2)); tag3(c, 'ALL THE WAY AROUND', 1560, 170, 54, pop(u, o(25), .2, 2)); fact_tag(c, t, S0('n5a') + 1.0, A('n5a', 23), 'CDC, 2011', y=898); vignette(c, .3)
def s_note5(c, t, u, d):
    """On his own door."""
    c.set_source_rgb(*rgb('E9BE62')); c.paint(); [line(c, [(0, i * 74 + 30), (W, i * 74 + 30)], 4, INK, .22) for i in range(15)]; rr(c, 420, -80, 1080, 1300, 20); fill_stroke(c, rgb('E2572E'), 22); rr(c, 520, 20, 880, 300, 16); c.set_source_rgba(*INK, .28); c.set_line_width(12); c.stroke(); c.new_path(); c.arc(1400, 640, 52, 0, 2 * math.pi); fill_stroke(c, rgb('F6C445'), 14); k = out_back((u - .1) / .28, 1.5); note4(c, 940, 470, 860, -.03, k); wash(c, (.25, .06, .2), .12); fact_tag(c, t, S0('n5a') + 8.0, S1('n5a') + .3, 'READY.GOV', y=898); vignette(c, .35)
def garyclose(c, t, k=0.0, mood=None, look=(-1, .5), chew=0, talk=0, hand=(700, 600), carrot=1.0, tod='dusk4', gx=1180, cb=0.0, h2=None, tilt=0.0):
    """Him and Gary over what is left of the hedge, close."""
    back4(c, t, tod, 900, 1300, (), None, (330, 700, 90)); sh = light_(tod, .98); sh.__enter__(); c.rectangle(-10, 890, W + 20, 300); fillc(c, Q('6FAA50')); tree4(c, 1560, 1050, 1000, 'F2A83C', 5, t); r = zed(c, gx, 1330, 1250, FAM['gary'], t, 1, look=look, chew=chew, talk=talk, hands=h2 or ((-.16, .20), (.16, .20)), mood=mood, tilt=tilt); hedge4(c, 860, 2100, 1130, 200, .72, t, 5); sh.__exit__(); x, y = hand
    line(c, [(x - 620, y + 400), (x - 40, y + 30)], 128, INK); line(c, [(x - 620, y + 400), (x - 40, y + 30)], 92, TEAL); (carrot4(c, x + 120 - 60 * (1 - carrot), y - 20, 210 * max(.05, carrot), 1.35) if carrot > .05 else None); c.new_path(); c.arc(x, y + 10, 78, 0, 2 * math.pi); fill_stroke(c, EMBER, 16); return r
def s_last(c, t, u, d):
    k = ease((u - .5) / .9); garyclose(c, t, look=(-1, .4), talk=.7 if u > 1.4 else 0, hand=(lerp(180, 690, k), lerp(920, 620, k))); tag3(c, 'LAST CARROT', 560, 250, 74, pop(u, A('n5b', 6) - (t - u), .2, 2), INK, PAPER, -.04); vignette(c, .42)
def s_takes(c, t, u, d):
    """He takes the carrot. He keeps going. Everybody notices at the same time."""
    T1, T2 = A('n5b', 9) - (t - u), T_BITE - (t - u); v = u - T2; lean = ease((u - T1) / .5); k = ease((u - A('n5b', 14) + (t - u)) / .6)
    hx, hy = lerp(690, 800, lean * .4), lerp(620, 560, lean * .5); car = 1 - .95 * ease((u - T1 - .1) / .9); mood = None if v < 0 else ('shock' if v < 1.6 else 'sorry'); z = 1.0 + .22 * k
    with Cam(c, z, 960, 420, dx=(14 * math.sin(u * 70) * math.exp(-max(0, v) * 6) if v > 0 else 0)): garyclose(c, t, look=(-1, .7) if v < .1 else (-.8, .5), chew=1 if T1 < u < T2 else 0, mood=mood, hand=(hx + (0 if v < .5 else -120 * ease((v - .5) / .3)), hy + (0 if v < .5 else 40 * ease((v - .5) / .3))), carrot=car, gx=lerp(1180, 1085, lean))
    if v > .5:      # the mark in the mitten
        x, y = hx - 120 * ease((v - .5) / .3), hy + 40 * ease((v - .5) / .3) + 10; x, y = 960 + (x - 960) * z, 420 + (y - 420) * z; [(c.new_path(), c.arc(x + 58 * z * math.cos(a), y + 58 * z * math.sin(a) * .9, 9, 0, 2 * math.pi), fillc(c, INK)) for a in (-.7, -.35, 0, .35, .7)]
    biteburst(c, 560, 260, 230, 'CRUNCH', pop(v, 0, .14, 2.4) * (1 - ease((v - 1.0) / .2))) if v > 0 else None; vignette(c, .42)
def s_upset(c, t, u, d):
    """Gary. He could cry."""
    with Cam(c, 1.0 + .05 * u / d, 1100, 420): garyclose(c, t, look=(-.5, .5), mood='sorry', hand=(120, 760), carrot=0, gx=1080, h2=((.02, -.02), (.10, -.03)), tilt=.08 * math.sin(u * 2.4))
    x, y = 1010, 330; [(c.new_path(), c.arc(x - 90 + 190 * i, 380 + 190 * ((u * .8 + i * .5) % 1), 13, 0, 2 * math.pi), fill_stroke(c, rgb('8FD0F0'), 6)) for i in range(2)]; vignette(c, .45)
def s_goner(c, t, u, d):
    o = lambda i: A('n5d', i) - (t - u); c.set_source_rgb(*rgb('4A2A5E')); c.paint(); glow(c, 960, 480, 1100, rgb('FFB27A'), .35); goner4(c, 960, 500 + 700 * (1 - out_back(u / .35, 1.2)), 1560, t, 0, (u - o(12) + .05) / .35); q = pop(u, o(14) - .05, .2, 2.2); [None]; fact_tag(c, t, S0('n5d') + .6, S1('n5d') + .7, 'CDC, 2011. A REAL LINE.', y=898); vignette(c, .4)
def s_wash5(c, t, u, d):
    """Soap, warm running water, three to five minutes."""
    o = lambda i: A('n5e', i) - (t - u); c.set_source_rgb(*rgb('BFD8E0')); c.paint(); [(c.rectangle(i * 150 + 75 * (j % 2), j * 110, 144, 104), fillc(c, 'D4E8EC' if (i + j) % 3 else 'C8E0E6')) for i in range(-1, 14) for j in range(6)]; c.rectangle(-10, 640, W + 20, 460); fill_stroke(c, rgb('8FA0BC'), 14); oval(c, 760, 900, 720, 240); fill_stroke(c, rgb('6E80A0'), 12); line(c, [(760, 60), (760, 330)], 120, INK); line(c, [(760, 60), (760, 330)], 90, rgb('D8DDEE')); c.rectangle(730, 330, 60, 400); fillc(c, 'A8DCF4', .85); [line(c, [(740 + 18 * i, 340 + (t * 900 + i * 90) % 340), (740 + 18 * i, 380 + (t * 900 + i * 90) % 340)], 6, (1, 1, 1), .8) for i in range(3)]; handswash(c, t, 760, 720, 170, ease((u - o(4)) / .3)); [soft(c, 640 + 130 * i + 30 * math.sin(t + i), 480 - 170 * ((t * .25 + i * .3) % 1), 90, 60, (1, 1, 1), .30 * (1 - ((t * .25 + i * .3) % 1))) for i in range(4)]
    q = pop(u, o(10) - .05, .22, 1.8)
    if q > .02: c.save(); c.translate(1480, 330); c.scale(q, q); ring20(c, 0, 0, 170, (u - o(10)) / 2.2, '3-5'); tag3(c, 'MINUTES', 0, 235, 62, 1); c.restore()
    fact_tag(c, t, S0('n5e') + .4, A('n5e', 14), 'NATIONAL LIBRARY OF MEDICINE', y=898); vignette(c, .35)
def s_bandage(c, t, u, d):
    o = lambda i: A('n5e', i) - (t - u); T2 = o(19) - .1; room4(c, t, 'dusk4', shapes=False); k = ease((u - .1) / .9); bust(c, 620, 440, 200, t, hands=((-1.1, 2.6), (1.55, 1.0)), mood='sad', look=(.9, .3)); hx, hy = 620 + 1.55 * 200, 440 + 200; c.save(); c.translate(hx, hy); [(line(c, [(-62, -34 + 24 * i), (62 * min(1, max(.02, k * 3 - i)), -26 + 24 * i)], 34, INK), line(c, [(-62, -34 + 24 * i), (62 * min(1, max(.02, k * 3 - i)), -26 + 24 * i)], 23, rgb('FFFDF6'))) for i in range(3) if k * 3 > i]; c.restore()
    q = pop(u, T2, .25, 1.7)
    if q > .02:
        c.save(); c.translate(1430, 560); c.scale(q, q); rr(c, -250, -300, 500, 520, 26); fill_stroke(c, rgb('CFE8F0'), 15); c.save(); rr(c, -242, -292, 484, 504, 22); c.clip()
        with light_('dayz'): doctor4(c, 20, -90, 104, t, board=False)
        c.restore(); c.restore(); tag3(c, 'SEE A DOCTOR', 1430, 850, 66, q)
    fact_tag(c, t, A('n5e', 14), S1('n5e') - 6.6, 'NATIONAL LIBRARY OF MEDICINE', y=898); vignette(c, .42)
def s_close(c, t, u, d):
    """Two lines, one sun. They arrive at the same time."""
    o = lambda i: A('n5e', i) - (t - u); T1, T2 = o(28), o(36); k1, k2 = ease((u - .1) / (T1 + 1.1)) * .86, ease((u - o(33)) / 1.5) * .86; grad(c, 0, 0, W, 0, ((0, '12164A'), (.55, '4A3A80'), (.85, 'E88A7A'), (1, 'FFD98A'))); c.paint(); R = random.Random(6); [(c.new_path(), c.arc(R.uniform(0, 1100), R.uniform(0, H), R.uniform(1.5, 3.5), 0, 2 * math.pi), fillc(c, (1, 1, 1), .6)) for _ in range(70)]; sun3(c, 1690, 520, 120); text(c, 'SUNRISE', 1690, 730, 60, INK)
    for y, k, col in ((330, k1, '9BD8F8'), (720, k2, '9CC48A')):
        c.set_dash([4, 26]); line(c, [(180, y), (1500, lerp(y, 520, .7))], 9, PAPER, .5); c.set_dash([]); x = lerp(180, 1500, k / .86 * .92); yy = lerp(y, lerp(y, 520, .7), k / .86 * .92)
        if k > .005: line(c, [(180, y), (x, yy)], 14, rgb(col))
        if y < 500: heli4(c, x, yy, 170, t)
        else: zombify(clamp(k / .86) * .9); hero(c, x, yy + 120, 300, feet=stepfeet(t * 7), mood='calm' if k < .5 else 'tired', look=(1, 0)) if u > o(33) - .2 else None; zombify(turned(t))
    tag3(c, 'THE DOCTOR', 380, 180, 66, pop(u, T1 - .1, .2, 2), INK, '9BD8F8', -.03); tag3(c, 'THE ZOMBIE', 380, 900 - 20, 66, pop(u, T2 - .1, .2, 2), INK, '9BE8A0', .03) if False else tag3(c, 'THE ZOMBIE', 430, 560, 66, pop(u, T2 - .1, .2, 2), INK, '9BE8A0', .03); vignette(c, .3)

# ---------------- night five: the parade ----------------
def s_drumup(c, t, u, d):
    """He puts it on. The first strokes are for the band alone."""
    b = beat(t); k = ease((u - .15) / .5); lawn4(c, t, 'march', 740, mo=(1660, 170, 80, 1.0), leaves=8, trees=((40, 820, 0, 3), (1900, 860, 2, 4)))
    with Look(c, lerp(900, 960, ease(u / d)), 680, lerp(1.45, 1.20, ease(u / d)), box=(-100, -160, 2020, 1180)):
        with light_('march', .88):
            bandstand(c, t, 1180, 925, 1100, 270, look=lambda i: (-.9 if t > T_DRUM else .2, .1), u_=lambda t, i: slowu(t, i) if t < T_DRUM else .5)
            if k < 1: him4(c, 420, 985, 400, t, 1, mood='calm', look=(1, 0), hands=((-.12, .16), (.20, .12))); drum4(c, lerp(560, 520, k), lerp(900, 830, k), 82)
            else: drummer(c, 420, 985, 400, t, b, mood='cross' if t < T_DRUM + 2 else 'calm', look=(1, -.1), sw=strike(t))
    [shockring(c, 640, 640, t - a, 2, rgb('FFE79A'), 900) for a, g in HITS[:4] if 0 < t - a < 1]; glow(c, 1200, 600, 700, rgb('FFD27A'), .16); vignette(c, .48)
def s_step(c, t, u, d):
    """Boots. One pair, then all of them."""
    T1 = A('n5g', 5) - (t - u); T2 = A('n5g', 10) - (t - u); p = walk4(t); i = 0 if u < T1 else 1; lawn4(c, t, 'march', 560, mo=None, leaves=5, trees=())
    with light_('march', .92):
        if i == 0: musician(c, 960 + 20 * u, 1010, 1080, 0, t, .5, 1, walk=p, look=(1, .1)) if False else musician(c, 900 + 60 * u, 1000, 900, 0, t, .5 + .3 * beat(t), 1, walk=p * .5 if t < S0('n5g') + 1 else p, look=(.8, .1))
        else: [musician(c, 480 + j * 420 + 60 * (u - T1), 1000, 860, (3, 4, 14)[j], t, .5 + .5 * math.sin(p + j), 1, walk=p + .2 * j, look=(.8, 0)) for j in range(3)]
    b = beat(t); tag3(c, 'THE TUBA' if i == 0 else 'THE TROMBONES', 1500, 250, 80, pop(u, .15 if i == 0 else T1 + .05, .2, 2), INK, 'FFE79A', .04); vignette(c, .48)
def paradestreet(c, t, tod, cx, z, y=700, main=(), him=760, bandx=560, n=13, fams=(), zs=1.0, sz=330, leaves=14, mood='calm', look=(1, 0), mo=(1540, 190, 84, 1.0), sun=None, extra=None, gary=None, wind=1.0, arm=1.0, fog=.2, fogc='A8B8E8', ph=None, lean=0.0, gap=150, hz=True, solar=2, rot=0.0, back=None):
    """Everybody on the move to the right. him, bandx: where, counted from the camera; fams: [(offset, (names...))]; gary: his offset."""
    p = walk4(t) if ph is None else ph
    def fr(c):
        if back: back(c)
        for off, who in fams:
            if abs(off) < 1100 / z + 900: paradefam(c, t, cx + off, YG + 150, sz, who, ph=p)
        if n: paradeband(c, t, cx + bandx, YG + 168, sz, n, gap, ph=p)
        if gary is not None: zed(c, cx + gary, YG + 156, sz, FAM['gary'], t, 1, walk=p, chew=1, look=(.4, .4), hands=((.06, .02), (.12, .0)), front=lambda c: [plantbunch(c)])
        if him is not None: drummer(c, cx + him, YG + 184, sz * 1.02, t, beat(t), walk=p, mood=mood, look=look, arm=arm, lean=lean, sw=strike(t))
        if extra: extra(c)
    street4(c, t, tod, cx, z, y, rot, main=main, mo=mo, sun=sun, front=fr, leaves=leaves, wind=wind, fog=fog, fogc=fogc, solar=solar)
def plantbunch(c): [(line(c, [(.10, .02), (.10 + q * .05, -.12)], .018, inkk()), line(c, [(.10, .02), (.10 + q * .05, -.12)], .008, Q('4E9A5A')), c.new_path(), c.arc(.10 + q * .06, -.14, .030, 0, 2 * math.pi), fill_stroke(c, Q(col), .010, inkk())) for q, col in ((-1, 'E86A9A'), (0, 'F2C445'), (1, 'E86A9A'))]
def camx(t, t0, x0, v=150):
    """The camera walks with them: as fast as the steps are."""
    return x0 + (walk4(t) - walk4(t0)) / (2 * math.pi) * v
def s_faster(c, t, u, d):
    """Out of the park, and the notes dance."""
    t0 = t - u; paradestreet(c, t, 'march', camx(t, t0, 1500, 170), 1.02, 660, him=560, bandx=330, n=15, sz=360, mood='happy' if u > 1.2 else 'calm', look=(.7, 0)); [hnote(c, 300 + 330 * i + 30 * math.sin(t * 2 + i), 300 - 46 * abs(math.sin(walk4(t) * .5 + i * .8)), 84, ('FFC23D', 'F07AA8', '9BE8C0', '7AC4E8')[i % 4], .95 * ease(u / .5)) for i in range(5)]; vignette(c, .45)
def s_maplest(c, t, u, d):
    """The Millers step off the grass and fall in behind the band."""
    o = lambda i: A('n5h', i) - (t - u); k = ease((u - o(4) + .4) / 1.1); t0 = t - u; cx = camx(t, t0, 2600, 130); wx = 2620
    def ex(c):
        w = ('tim', 'lily', 'ben', 'mom', 'dad'); y = lerp(YG + 70, YG + 178, k); paradefam(c, t, lerp(wx - 260, cx - 900, ease((u - o(4)) / 2.6)) if u > o(4) else wx - 260, y, 340, w, ph=walk4(t) if u > o(3) else .0)
    paradestreet(c, t, 'march', cx, 1.10, 690, him=900, bandx=700, n=12, sz=350, extra=ex); vignette(c, .45)
def s_fall(c, t, u, d):
    """The bowling team. The twins. Mrs. Pike, and Walter, on her arm."""
    o = lambda i: A('n5h', i) - (t - u); T = (o(7), o(10), o(12)); i = 2 if u > T[2] - .1 else (1 if u > T[1] - .1 else 0); t0 = t - u; cx = camx(t, t0, (4200, 5400, 6600)[i], 130); who = (('bowl4', 'bowl1', 'bowl3', 'bowl2', 'bowl0'), ('twin2', 'twin1'), ('pike',))[i]; v = u - max(0, T[i] - .1)
    def ex(c):
        if i == 2: zed(c, cx - 40, YG + 176, 470, FAM['pike'], t, 1, walk=walk4(t), look=(.8, 0), hands=((-.02, .16), (.16, .14)), front=lambda c: (c.save(), c.translate(.07, .22), cat4(c, 0, 0, .28, t, (.4, .2)), c.restore()))
        else: paradefam(c, t, cx - (560 if i == 0 else 170), YG + 176, 400 if i == 0 else 560, who)
    paradestreet(c, t, 'march', cx, 1.25, 720, him=None, bandx=1300 if i == 0 else 0, n=5 if i == 0 else 0, extra=ex, sz=360, main=(range(6, 12) if i == 0 else ())); [None]; vignette(c, .45)
def s_mainst(c, t, u, d):
    """Main Street, from a little farther away: the whole long line of it."""
    t0 = t - u; cx = camx(t, t0, 5400, 150); T1 = A('n5h', 23) - (t - u)
    fams = ((-760, ('tim', 'lily', 'ben', 'mom', 'dad')), (-1420, ('bowl4', 'bowl1', 'bowl3', 'bowl2', 'bowl0')), (-1700, ('twin2', 'twin1')), (-1980, (townie(5), townie(9))), (-2460, (townie(31), townie(14), townie(27), townie(40))), (-2900, ('pike',)))
    k = ease((u - .3) / (d - .6)); paradestreet(c, t, 'march', cx - lerp(0, 900, k), .70, 560, main=range(-4, 40), him=lerp(900, 1800, k), bandx=lerp(720, 1620, k), n=19, fams=[(o_f + lerp(0, 900, k), w) for o_f, w in fams], gary=lerp(-3100, -2200, k) if True else None, sz=330, gap=140, leaves=18); [hnote(c, 200 + 300 * i + 30 * math.sin(t * 2 + i), 220 - 40 * abs(math.sin(walk4(t) * .5 + i * .8)), 70, ('FFC23D', 'F07AA8', '9BE8C0', '7AC4E8')[i % 4], .9) for i in range(6)]; vignette(c, .42)
def frontmarch(c, t, tod, k=0.0, mood='calm', look=(0, 0), n=7, z=1.0, blink=0.0, talk=0.0, arm=1.0, mo=(1560, 180, 80, 1.0), green=None, dawn=0.0, gary=True, bright=.9):
    """Straight at us: him with the drum, behind him the whole town in rows, left foot, right foot."""
    p = walk4(t); back4(c, t, tod, 560, 0, (), mo); b = beat(t); sb = strike(t); R = random.Random(5)
    with light_(tod, bright):
        [house4(c, x, 600, w, kd, col, rf, dr, seed=i) for i, (x, w, kd, col, rf, dr) in enumerate(((120, 420, 'gable', 'E9A08A', '6A4A5A', '2F6B8A'), (1800, 420, 'wide', 'E8E0D0', '4A5A7A', 'C93A46'), (480, 300, 'tall', 'C9B0E0', '5A4A7A', 'E2872E'), (1470, 300, 'bung', 'F0D9A0', '8A4A3C', '3F8A4C')))]; [tree4(c, x, 640, s, LEAF[i], 30 + i, t) for i, (x, s) in enumerate(((300, 420), (1640, 440)))]; poly(c, [(760, 596), (1160, 596), (2700, 1200), (-780, 1200)]); fillc(c, Q('5A5C78')); poly(c, [(-100, 596), (760, 596), (-780, 1200), (-900, 1200)]); fillc(c, Q('5E9A48')); poly(c, [(2020, 596), (1160, 596), (2700, 1200), (2900, 1200)]); fillc(c, Q('5E9A48')); [line(c, [a, b_], 8, inkk()) for a, b_ in (((760, 596), (-780, 1200)), ((1160, 596), (2700, 1200)))]
        rows = ((650, 190, 9, 98), (716, 250, 8, 146), (800, 330, 7, 214), (912, 430, 5, 330))
        for r_, (y, s, m, g) in enumerate(rows):
            for j in range(m):
                x = 960 + (j - (m - 1) / 2) * g + 10 * math.sin(p * .5 + j); i = r_ * 9 + j; bob = 5 * s / 300 * abs(math.sin(p * .5 + (j % 3) * .15)); lift = .045 * max(0, math.sin(p + (0 if j % 1 else 0))); fe = ((-.075, -.05 * max(0, math.sin(p))), (.075, -.05 * max(0, -math.sin(p))))
                if r_ == 3 and j == 2: continue
                if r_ in (1, 2): musician(c, x, y - bob, s, (i * 5 + 2) % 19, t, .5 + .5 * math.sin(p + j), 1, look=(0, 0)) if (j + r_) % 2 == 0 else zed(c, x, y - bob, s, ALL[(i * 7) % 14 if r_ == 2 else 33 + i], t, 1, feet=fe, seed=i)
                else: zed(c, x, y - bob, s, ALL[33 + i * 2] if r_ == 0 else FAM[('dad', 'mom', 0, 'bowl0', 'bowl1')[j] or 'dad'], t, 1, feet=fe, seed=i)
        # him
        bx, by, r = 960, lerp(560, 520, k), lerp(150, 200, k); shade = 0
    bb = 10 * abs(math.sin(p * .5)); by -= bb; up = (1 - b) * arm; bust(c, bx, by, r, t, hands=(None, None), mood=mood, look=look, blink=blink, talk=talk, tilt=.05 * math.sin(p * .5) + .10 * (1 - arm)); dy = by + r * 2.55
    with light_(tod, max(.86, bright)): drum4(c, bx, dy, r * 1.22, b, side=True, shake=b)
    for q in (-1, 1):
        a = (bx + q * r * .92, by + r * 1.65); hit = sb if (q > 0) == (int(round(p / (2 * math.pi))) % 2 == 0) else sb * .3; h = (bx + q * lerp(r * 1.75, r * 1.30, hit) if arm > .1 else bx + q * r * 1.5, by + lerp(r * 1.55, r * 2.35, hit) * (1 if arm > .1 else 1) + (1 - arm) * r * 1.6); e = joint(*a, *h, r * 1.05, r * 1.0, -q); line(c, [a, e, h], r * .60, INK); line(c, [a, e, h], r * .40, TEAL); mallet4(c, h[0], h[1], r * 1.15, q * lerp(.35, -1.0, hit) if arm > .1 else q * 2.7); c.new_path(); c.arc(*h, r * .27, 0, 2 * math.pi); fill_stroke(c, EMBER, r * .10); (bandage(c, h[0], h[1], r * .27, 0) if q > 0 and HURT[0] > .5 else None)
def s_keep(c, t, u, d): frontmarch(c, t, 'march', ease(u / d), mood='calm' if u < d * .55 else 'tired', look=(.4 * math.sin(u * 1.4), 0)); vignette(c, .42)
def s_forget(c, t, u, d):
    """Three looks at him, each a little greener: midnight, two, three."""
    o = lambda i: A('n5j', i) - (t - u); i = 0 if u < o(6) - .1 else (1 if u < o(13) - .1 else 2); p = walk4(t); T_ = (0, o(6) - .1, o(13) - .1)[i]; v = u - T_; tod = 'march'
    back4(c, t, tod, 900, 900 + 60 * u, (), ((1560, 180, 80, 1.0), (1100, 150, 80, 1.0), (520, 200, 80, 1.0))[i])
    with light_(tod, .72): c.rectangle(-10, 890, W + 20, 300); fillc(c, Q('5A5C78')); [zed(c, 120 + j * 330 + (0 if i % 2 else 90), 1120 - 10 * abs(math.sin(p * .5 + j)), 760, ALL[(0, 5, 14, 1, 17, 7, 9)[(j + i * 2) % 7]], t, 1, seed=j, look=(.7, 0)) for j in range(7) if abs(120 + j * 330 - 960) > 330]
    bob = 12 * abs(math.sin(p * .5)); z = 1 + .04 * v
    with Cam(c, z, 960, 520): bust(c, 960, 500 - bob, 235, t, hands=((-1.0, 2.9), None) if i else ((-1.0, 2.9), (1.0, 1.25)), mood=('cold', 'woozy', 'tired')[i], look=((.8, .7), (0, -.6), (0, .1))[i], tilt=(.0, .10 * math.sin(t * 1.2), .08)[i], shiver=.5 if i == 0 else 0, blink=1 if i == 2 and (v * .7) % 1 > .86 else 0); (bandage(c, 960 + 235, 500 - bob + 235 * 1.25, 62) if i == 0 else None)
    if i == 1: k = ease((u - o(10)) / 1.0); [(lambda x, y, a: (c.save(), c.translate(x, y), c.rotate(a), text(c, s, 0, 0, 120, PAPER, stroke=16), c.restore()))(1330 + 78 * j + 30 * j * k, 330 + 500 * k * k * (1 + .15 * j) - 60 * k, k * (1.2 - .3 * j)) for j, s in enumerate('555-0') if k < 1]
    if i == 2:
        q = pop(u, o(15), .3, 1.4); w = o(21); cloudbubble(c, 1480, 330, 520, 380, (1180, 480), q)
        if q > .3: (c.save(), c.translate(1480, 330), c.scale(q, q), can4(c, 0, 105, 190, name='????' if u < w else '???'), c.restore())
    tag3(c, ('MIDNIGHT', '2 AM', '3 AM')[i], 380, 230, 84, pop(v, .05, .2, 2), INK, 'FFE79A', -.04); vignette(c, .52)
def s_light(c, t, u, d):
    """The river. All of them look at him and his drum. Behind their backs something bright walks right through the middle of them, up to the bridge, and stands there. Nobody turns round."""
    o = lambda i: A('n5k', i) - (t - u); T1 = o(15); k = clamp((u + .3) / (T1 + .3)); x = lerp(330, 1050, k * (1.12 - .12 * k))
    def md(c):
        R = random.Random(8); far = [(380 + i * 92 + R.uniform(-14, 14), R.uniform(716, 742)) for i in range(7)]; near = sorted([(410 + i * 74 + R.uniform(-20, 20), R.uniform(838, 930) - .12 * i * 14) for i in range(8)], key=lambda q: q[1]); [zed(c, a, b, 215, ALL[(i * 11 + 4) % 100], t, 1, look=(-1.0, .4), seed=i) for i, (a, b) in enumerate(far)]
        glow(c, x, 640, 460, rgb('FFE6A8'), .26); carrier(c, x, 786, 262, t, 1.0 if k < 1 else 0, 1, lift=1.0); [zed(c, a, b, 262 + (b - 830) * .8, ALL[(i * 5 + 3) % 100], t, 1, look=(-1.0, .3), seed=20 + i) for i, (a, b) in enumerate(near)]
    def fr(c): drummer(c, 262, 1012, 400, t, beat(t), mood='tired', look=(1, -.25), sw=strike(t))
    river4(c, t, 'mist', lerp(870, 910, ease(u / d)), 640, 1.18, ribbon=0, mid=md, front=fr, haze=.8); vignette(c, .52)
def s_ribbon(c, t, u, d):
    """Nobody. Only a ribbon, and bare feet in the mud."""
    k = ease(u / d); river4(c, t, 'mist', lerp(1010, 1080, k), lerp(650, 640, k), lerp(1.55, 2.15, k), ribbon=1, haze=.6, wind=1.1, front=lambda c: [footprint4(c, 700 + i * 62, 770 - i * 13 + (12 if i % 2 else 0), 15) for i in range(6)]); vignette(c, .52)
def footprint4(c, x, y, s): c.save(); c.translate(x, y); c.rotate(1.25); oval(c, 0, 0, s * .42, s); fillc(c, inkk(), .55); [(c.new_path(), c.arc(-s * .36 + q * s * .18, -s * 1.22 + abs(q - 1) * s * .06, s * (.17 - .02 * q), 0, 2 * math.pi), fillc(c, inkk(), .55)) for q in range(5)]; c.restore()
def s_same5(c, t, u, d):
    """His own pack, from behind."""
    k = ease(u / d); back4(c, t, 'mist', 900, 300, (), (380, 200, 70, .9))
    with light_('mist', .80): c.rectangle(-10, 890, W + 20, 300); fillc(c, Q('4E8A48'))
    with Cam(c, 1.0 + .10 * k, 960, 560):
        r = 210; x, y = 960, 330; c.new_path(); c.move_to(x - r * 1.25, y + r * 9); c.curve_to(x - r * 1.3, y + r * 1.9, x - r * 1.04, y + r * 1.16, x, y + r * 1.02); c.curve_to(x + r * 1.04, y + r * 1.16, x + r * 1.3, y + r * 1.9, x + r * 1.25, y + r * 9); c.close_path(); fill_stroke(c, TEAL, r * .115); head(c, x, y, r, face=False, halo=False); rr(c, x - 215, y + 240, 430, 560, 90); fill_stroke(c, SUN, 24); rr(c, x - 150, y + 500, 300, 220, 40); fill_stroke(c, mix(SUN, INK, .15), 18); line(c, [(x - 215, y + 420), (x + 215, y + 420)], 14, INK, .4); bow(c, x + 118, y + 322, 250, t, .9, 1.0)
    glow(c, 960 + 118, 650, 420, rgb('FF6A6A'), .20 + .10 * math.sin(t * 3)); vignette(c, .5)
def s_nobridge(c, t, u, d):
    """The camera goes past the ribbon. The planks stop in the air."""
    k = ease((u - .1) / 1.1); river4(c, t, 'mist', lerp(1100, 1420, k), lerp(640, 700, k), lerp(1.9, 1.15, k), ribbon=1, haze=.55, wind=1.1); vignette(c, .52)
def s_hour(c, t, u, d):
    o = lambda i: A('n5m', i) - (t - u); k = ease((u - o(8)) / 1.3); map4(c, t, x=1060, y=470, z=1.22, labels=0, k1=1 if u < o(7) else 0, k2=k, cross=pop(u, .1, .25, 1.6)); wash(c, (.02, .06, .14), .18); big_time4(c, '5:20', 'AM', 470, 200, pop(u, .2, .2, 1.8)); tag3(c, '+ 1 HOUR', 470, 365, 84, pop(u, o(12) - .1, .2, 2), PAPER, 'E8354A', -.03); tag3(c, 'SUNRISE: 6:58', 480, 850 - 20, 70, pop(u, o(15), .2, 2), INK, 'FFE79A', .02); vignette(c, .35)
def s_heavy(c, t, u, d):
    """The street before dawn. Every step is a decision."""
    t0 = t - u; k = ease(u / d); fams = ((-640, ('tim', 'lily', 'ben', 'mom', 'dad')), (-1230, ('bowl4', 'bowl1', 'bowl3', 'bowl2', 'bowl0')))
    paradestreet(c, t, 'pre', camx(t, t0, 8200, 120), lerp(1.12, 1.42, k), lerp(690, 720, k), him=lerp(320, 150, k), bandx=lerp(80, -90, k), n=9, sz=370, fams=[(a, w) for a, w in fams], mood='tired', look=(.4, .7), lean=.06 + .14 * k, mo=(1500, 210, 70, .9), leaves=6, wind=.5, fogc='F0B8B0', fog=.35); wash(c, (.05, .04, .16), .10 + .16 * k); vignette(c, .5 + .15 * k)
def s_beat(c, t, u, d):
    """Keep: his eye. The: the stick. Beat: a slipper."""
    o = lambda i: A('n5o', i) - (t - u); i = 0 if u < o(1) - .25 else (1 if u < o(2) - .25 else 2); b = beat(t); c.set_source_rgb(.05, .05, .14); c.paint(); back4(c, t, 'pre', 1000, 400, (), None)
    if i == 0: bust(c, 760, 560, 520, t, hands=(None, None), mood='tired', look=(.4, .3), tilt=.06, blink=1 if .55 < u % 1.3 < .68 else 0); wash(c, (.05, .04, .16), .22)
    elif i == 1:
        with light_('pre', .92): drum4(c, 1240, 560, 430, b)
        a = 1 - strike(t); hx, hy = lerp(760, 640, a), lerp(640, 480, a); line(c, [(120, 1200), (300, 900), (hx, hy)], 170, INK); line(c, [(120, 1200), (300, 900), (hx, hy)], 116, TEAL); mallet4(c, hx, hy, 540, lerp(1.55, .55, a)); c.new_path(); c.arc(hx, hy, 82, 0, 2 * math.pi); fill_stroke(c, EMBER, 18); bandage(c, hx, hy, 82, .3)
    else:
        with light_('pre', .92): c.rectangle(-10, 760, W + 20, 500); fillc(c, Q('5A5C78')); line(c, [(-10, 760), (W + 10, 760)], 12, inkk()); [(line(c, [(x, -40), (x + 20, 690 - 60 * l)], 150, inkk()), line(c, [(x, -40), (x + 20, 690 - 60 * l)], 112, Q(col)), slipper4(c, x + 70, 800 - 60 * l, 290, 0, sc)) for x, l, col, sc in ((420, 0, 'C93A46', '8A5A3C'), (800, max(0, 1 - b * 1.4) * .5, 'C93A46', '8A5A3C'), (1240, 0, 'B79AE0', 'F2A0B8'), (1560, 0, 'B79AE0', 'F2A0B8'))]; leafpile(c, 1750, 960, 260, 4)
    vignette(c, .62)
def s_down(c, t, u, d):
    """The arm comes down. The whole long line stands still, and the leaves go on falling."""
    v = u - (Z('n5p', 5) - (t - u)); k = ease((u - .15) / 1.0); arm = 1 - ease((u - .2) / .9); z = lerp(1.7, .78, ease((u - 1.2) / 2.2)); cx = 9000
    fams = ((-820, ('tim', 'lily', 'ben', 'mom', 'dad')), (-1480, ('bowl4', 'bowl1', 'bowl3', 'bowl2', 'bowl0')), (-1720, ('twin2', 'twin1')), (-2000, (townie(5), townie(9))))
    paradestreet(c, t, 'pre', cx + lerp(150, -260, ease((u - 1.2) / 2.2)), z, lerp(740, 600, ease((u - 1.2) / 2.2)), him=150 - lerp(150, -260, ease((u - 1.2) / 2.2)) + 0, bandx=-90 - lerp(150, -260, ease((u - 1.2) / 2.2)), n=19, sz=370, fams=[(a - lerp(150, -260, ease((u - 1.2) / 2.2)), w) for a, w in fams], mood='tired', look=(0, .9), lean=.20 + .10 * k, arm=arm, mo=(1500, 210, 70, .9), leaves=9, wind=.35, fogc='F0B8B0', fog=.4, ph=walk4(T_STOP) + .0); wash(c, (.05, .04, .16), .16); vignette(c, .62)
def s_silence(c, t, u, d):
    k = ease(u / d); back4(c, t, 'pre', 950, 700, (), None)
    with light_('pre', .62): c.rectangle(-10, 940, W + 20, 300); fillc(c, Q('5A5C78')); [zed(c, 120 + j * 330 + 60, 1160, 800, ALL[(0, 15, 1, 5, 17, 9)[j]], t, 1, seed=j, look=(.5, .3)) for j in range(6) if abs(180 + j * 330 - 960) > 300]
    with Cam(c, 1.0 + .10 * k, 960, 560): bust(c, 960, 560, 255, t, hands=((-1.0, 2.9), (1.0, 2.9)), mood='tired', look=(0, .9 - .9 * ease((t - T_FEET - .3) / .5)), tilt=.14 - .06 * k, blink=0 if t > T_FEET + .3 else (1 if (u * .5) % 1 > .5 else 0))
    wash(c, (.05, .04, .16), .20 * (1 - k)); vignette(c, .62)
SHOES = (('slip', '8A5A3C', 'C93A46'), ('bowl', 'E8E4EC', '2B3052'), ('foot', 'F07AA8', 'F07AA8'), ('boot', '2A2F42', 'F4F1E6'), ('clog', '4E9A5A', '7A6248'), ('slip', 'F2A0B8', 'B79AE0'), ('slip', '5CA8D8', 'C93A46'))
def stepnow(t):
    """The last foot that came down: (which one, how long ago, how loud)."""
    q = [(a, s, g) for a, s, g in FEET if a <= t]; return (q[-1][1], t - q[-1][0], q[-1][2]) if q else ('L', 9, 0)
def lifts(t):
    """How high the left and the right feet are, 0..1."""
    nx = {s: next((a for a, q, _ in FEET if q == s and a > t), None) for s in 'LR'}; f = lambda s: 0 if nx[s] is None or nx[s] - t > .42 else math.sin(math.pi * clamp(1 - (nx[s] - t) / .42)); return f('L'), f('R')
def s_feet(c, t, u, d):
    """Left. Left. Left, right, left. Slippers, bowling shoes, boots."""
    l, r = lifts(t); side, ago, g = stepnow(t); sh = 7 * g * math.exp(-ago * 14); k = ease(u / d); n = 3 if t < FEET[5][0] else 7
    grad(c, 0, 0, 0, 760, ((0, '3A3476'), (1, 'F69A7E'))); c.rectangle(0, 0, W, 760); c.fill(); W_ = lerp(1.25, 1.0, k)
    with Cam(c, W_, 960, 860, dy=sh):
        with light_('pre', .96):
            c.rectangle(-300, 740, W + 600, 600); fillc(c, Q('6A6C88')); line(c, [(-300, 740), (W + 300, 740)], 12, inkk()); R = random.Random(2); [leaf4(c, R.uniform(-100, W + 100), R.uniform(770, 1050), R.uniform(16, 30), R.uniform(0, 6), R.choice(LEAF), .13) for _ in range(20)]
            for j in range(7):
                if n == 3 and j not in (2, 3, 4): continue
                kd, sc, pc = SHOES[j]; x0 = 120 + j * 280; tiny = kd == 'foot'
                for q, h in ((-1, l), (1, r)): x = x0 + q * 54; y = 850 - 92 * h - (0 if q < 0 else 6); (line(c, [(x - 16, -40), (x - 16, y - 50)], 96, inkk()), line(c, [(x - 16, -40), (x - 16, y - 50)], 66, Q(pc)), [line(c, [(x - 48, yy), (x + 16, yy)], 9, mix(Q(pc), inkk(), .45), .7) for yy in range(80, int(y - 60), 90)] if pc == 'C93A46' else None); bigshoe(c, x, y, 120, kd, sc)
            if ago < .35 and g > .1: [puff(c, 120 + j * 280 + (-54 if side == 'L' else 54) + q * 70 * (1 + ago * 3), 850, 16 + 40 * ago, Q('E8D8C8'), .55 * g * (1 - ago / .35)) for j in range(7) if n == 7 or j in (2, 3, 4) for q in (-1, 1)]
    q = [a for a, s, g_ in FEET[:5]]; w = [i for i, a in enumerate(q) if t >= a]
    if w and t < FEET[5][0] + .3: i = w[-1]; tag3(c, FEET[i][1] == 'L' and 'LEFT' or 'RIGHT', 520 if FEET[i][1] == 'L' else 1400, 250, 120, pop(t, q[i], .12, 2) * (1 - ease((t - q[i] - .5) / .2)), INK, 'FFE79A', -.04 if FEET[i][1] == 'L' else .04)
    vignette(c, .45)
def bigshoe(c, x, y, s, kd, sc):
    ink = inkk()
    if kd == 'boot': rr(c, x - s * .36, y - s * .95, s * .52, s * .95, 14); fill_stroke(c, Q(sc), 13, ink)
    rr(c, x - s * .46, y - s * .42, s * 1.10, s * .44, s * .20); fill_stroke(c, Q(sc), 13, ink); line(c, [(x - s * .40, y), (x + s * .58, y)], 12, ink)
    if kd == 'slip': c.new_path(); c.arc(x + s * .34, y - s * .42, s * .17, 0, 2 * math.pi); fill_stroke(c, Q('FFFDF6'), 10, ink)
    if kd == 'bowl': c.rectangle(x - s * .06, y - s * .40, s * .34, s * .24); fillc(c, Q('E8354A')); [line(c, [(x - s * .04 + i * s * .12, y - s * .40), (x + s * .04 + i * s * .12, y - s * .20)], 6, ink) for i in range(3)]
    if kd == 'clog': [(c.new_path(), c.arc(x + q * s * .2, y - s * .26, 8, 0, 2 * math.pi), fillc(c, ink)) for q in (0, 1, 2)]
def s_forthem(c, t, u, d):
    """All of them in step around him, and the sky begins."""
    l, r = lifts(t); k = ease(u / d); side, ago, g = stepnow(t); hop = 9 * math.exp(-ago * 9); p = walk4(t); back4(c, t, 'pre', 560, 0, (), None, None); glow(c, 960, 620, 1100, rgb('FFB07A'), .30 + .35 * k); T1 = A('n5r', 9) - (t - u)
    with light_('pre', .96):
        poly(c, [(560, 596), (1360, 596), (2900, 1200), (-980, 1200)]); fillc(c, Q('6A6C88')); poly(c, [(-100, 596), (560, 596), (-980, 1200)]); fillc(c, Q('5E9A48')); poly(c, [(2020, 596), (1360, 596), (2900, 1200)]); fillc(c, Q('5E9A48')); fe = ((-.075, -.07 * l), (.075, -.07 * r))
        for y, s, m, gp in ((650, 190, 11, 98), (716, 250, 9, 150), (806, 340, 7, 226)):
            for j in range(m): i = int(y) % 13 + j * 3; x = 960 + (j - (m - 1) / 2) * gp; (musician(c, x, y - hop * .5 * (s / 300), s, (i * 5) % 19, t, .5 + .4 * math.sin(p + j), 1, look=(0, 0)) if (j + int(s)) % 3 == 0 else zed(c, x, y - hop * .5 * (s / 300), s, ALL[(i * 7 + int(s)) % 100], t, 1, feet=fe, seed=i))
    bust(c, 960, 520 - hop * .6, 190, t, hands=(None, None), mood='tired', look=(lerp(-.6, .6, ease((u - 1.2) / 1.0)), -.1), tilt=.08 * math.sin(p * .5)); dy = 520 + 190 * 2.55
    with light_('pre', .98): drum4(c, 960, dy - hop * .6, 232, 0, side=True)
    [line(c, [(960 + q * 175, 834), (960 + q * 262, 980)], 114, INK) or line(c, [(960 + q * 175, 834), (960 + q * 262, 980)], 76, TEAL) for q in (-1, 1)]; [(c.new_path(), c.arc(960 + q * 266, 1000, 52, 0, 2 * math.pi), fill_stroke(c, EMBER, 13)) for q in (-1, 1)]
    if u > T1 - .1: [hnote(c, 330 + 250 * i + 26 * math.sin(t * 1.6 + i), 300 - 50 * abs(math.sin(p * .5 + i * .8)) - 20 * (i % 2), 84, ('FFC23D', 'F07AA8', '9BE8C0')[i % 3], .9 * ease((u - T1) / .6)) for i in range(6)]
    vignette(c, .45)
def s_takehand(c, t, u, d):
    """A very small hand takes his. And then, on the other side, a long one with a leaf in it."""
    v1, v2 = t - T_TIM, t - T_GARY; k1, k2 = ease((v1 + .45) / .45), ease((v2 + .5) / .5); w = ease((u - d + 2.2) / 1.4); grad(c, 0, 0, 0, H, ((0, '3A3476'), (.5, 'B06A90'), (1, 'FFC592'))); c.paint(); glow(c, 960, 900, 1200, rgb('FFC592'), .6); side, ago, g = stepnow(t); hop = 10 * math.exp(-ago * 9)
    with light_('pre', .98):
        x0, y0 = 960, 470 + hop
        with Look(c, 960, 540, lerp(1.0, .92, w)):
            # his sleeves from above, mittens in the middle of each half
            for q in (-1, 1): line(c, [(x0 + q * 170, -200), (x0 + q * 330, y0 + 60)], 190, INK); line(c, [(x0 + q * 170, -200), (x0 + q * 330, y0 + 60)], 138, TEAL); rr(c, x0 + q * 330 - 92, y0 + 34, 184, 54, 18); fill_stroke(c, PAPER, 15)
            for q in (-1, 1): c.new_path(); c.arc(x0 + q * 338, y0 + 150, 100, 0, 2 * math.pi); fill_stroke(c, EMBER, 20)
            bandage(c, x0 + 338, y0 + 150, 100, .1)
            tim = Q(skinof(FAM['tim'], 1)); bighand(c, lerp(-60, 575, k1), lerp(1500, y0 + 262, k1), 92, .55 * (1 - k1) + .12, tim, 'C93A46'); gar = Q(skinof(FAM['gary'], 1)); bighand(c, lerp(2060, 1345, k2), lerp(1500, y0 + 268, k2), 150, -.55 * (1 - k2) - .12, gar, 'D9B98A', plaid=False); (leaf4(c, lerp(2060, 1345, k2) + 96, lerp(1500, y0 + 268, k2) + 60, 44, .6 + .1 * math.sin(t * 2), '4E9A5A') if k2 > .02 else None)
    for v, x in ((v1, 600), (v2, 1330)):
        if 0 < v < 1.3: [line(c, [(x + math.cos(a) * 230, 640 + math.sin(a) * 210), (x + math.cos(a) * (230 + 110 * ease(v / .4)), 640 + math.sin(a) * (210 + 100 * ease(v / .4)))], 14, rgb('FFF2C8'), 1 - ease((v - .5) / .7)) for a in [i * math.pi / 6 + .2 for i in range(12)]]
    vignette(c, .42)
def s_overhill(c, t, u, d):
    """Against the first light: a hundred and one people, hand in hand, and a goal post."""
    p = walk4(t); k = u / max(.1, d); back4(c, t, 'rise' if False else 'pre', 760, 1200 + 30 * u, (), None, (1230, 748 - 26 * k, 96)); glow(c, 1230, 760, 1000, rgb('FFE08A'), .55); ink = (.07, .05, .16); c.new_path(); c.move_to(-20, 1100); [c.line_to(x, 800 + 24 * math.sin(x * .0026 + 1) - 14 * math.sin(x * .006)) for x in range(-20, W + 41, 30)]; c.line_to(W + 20, 1100); c.close_path(); fillc(c, ink); gy = lambda x: 800 + 24 * math.sin(x * .0026 + 1) - 14 * math.sin(x * .006)
    with light_('pre', 0, .0):
        old = AMB[1]; AMB[1] = ink; [line(c, q, 15, ink) for q in ([(1660, gy(1660)), (1660, 560)], [(1540, 560), (1780, 560)], [(1540, 560), (1540, 330)], [(1780, 560), (1780, 330)])]; W0 = ['tim', 'dad', 'lily', 'mom', 'ben', 'bowl0', 'bowl2', 'bowl3', 'bowl1', 'bowl4', 'twin1', 'twin2', 'pike'] + [townie(i) for i in range(12)]; x = -330 + 60 * u; P = []
        for i, w in enumerate(W0): P.append((w, x + i * 74, gy(x + i * 74) + 4, 150)) if i != 13 else None
        P = [q for q in P if q[1] < 1500]; chain4(c, P, t, 1, walk=p, look=(1, 0)); AMB[1] = old
    i13 = 13; hx = x + i13 * 74; c.push_group(); him4(c, hx, gy(hx) + 4, 150, t, 1, hands=((-.24, .20), (.24, .20)), feet=((.10 * math.cos(p), -.05 * max(0, math.sin(p))), (-.10 * math.cos(p), -.05 * max(0, -math.sin(p)))), mood='calm'); g = c.pop_group(); c.set_source(g); c.paint(); c.set_source_rgba(*ink, .26); c.mask(g); vignette(c, .4)

# ---------------- morning ----------------
LINE6 = ('ben', 'lily', 'mom', 'dad', 'tim')
def s_sunup(c, t, u, d):
    """Gold on a green face. He looks quite content."""
    o = lambda i: A('n6a', i) - (t - u); k = ease(u / 2.6); field4(c, t, 'rise', 1.5, 960, 560, sun=(1450, lerp(560, 470, k), 96), goal=False, leaves=4); glow(c, 1450, 480, 900, rgb('FFE08A'), .35)
    with light_('rise'): zed(c, 285, 1235 + 6 * math.sin(t), 1080, FAM['tim'], t, 1, look=(.7, -.4), hands=((-.16, .20), (.31, .20)), seed=4, arms='hold'); zed(c, 1590, 1560 + 5 * math.sin(t + 1), 1330, FAM['gary'], t, 1, look=(-.7, .25), hands=((-.115, .31), (.16, .24)), seed=6, arms='hold')
    bust(c, 960, 470, 220, t, hands=(None, None), mood='tired' if u < o(9) else 'woozy', look=(.5 * math.sin(u * .5), -.1), tilt=.05 * math.sin(t * .8)); [(line(c, [(960 + q * 190, 860), (960 + q * 470, 1130)], 132, INK), line(c, [(960 + q * 190, 860), (960 + q * 470, 1130)], 88, TEAL)) for q in (-1, 1)]; vignette(c, .28)
def s_bothfull(c, t, u, d):
    """The whole field: one long row, hand in hand, all the way across. The board says 101 to 0."""
    k = ease(u / d); z = lerp(1.25, .84, k)
    def md(c):
        R = random.Random(4); back = [(ALL[(i * 3 + 40) % 100], -330 + i * 138, 742, 235) for i in range(20)]; chain4(c, back, t, 1, look=(.1, 0)); mid = [(ALL[(i * 5 + 19) % 100], -300 + i * 186, 806, 290) for i in range(15)]; chain4(c, mid, t, 1, look=(.1, 0))
        row = [('ben', 250), ('lily', 385), ('mom', 520), ('dad', 665), ('tim', 800)]; g = [('gary', 1130), ('pike', 1290), ('twin1', 1420), ('twin2', 1530), ('bowl0', 1680)]; S = 350; hx, hy = 960, 905; hs = 340; lh, rh = (hx - .20 * hs, hy - .32 * hs), (hx + .20 * hs, hy - .40 * hs); chain4(c, [(n, x, 905, S) for n, x in row], t, 1, ends=(None, lh)); chain4(c, [(n, x, 905, S) for n, x in g], t, 1, ends=(rh, None)); shy = hy - .56 * hs; him4(c, hx, hy, hs, t, 1, hands=((-.20, .24), (.20, .16)), mood='tired', look=(0, 0))
    field4(c, t, 'rise', z, 960, lerp(640, 560, k), mid=md, sun=(1500, 470, 90), leaves=8); vignette(c, .25)
def s_next6(c, t, u, d):
    tk = talk_amt(L['d1'], t); field4(c, t, 'rise', 1.35, 900, 560, sun=(260, 430, 90), goal=False, leaves=3, back=lambda c: None)
    heli4(c, 560, 560, 330, t * .1, 1)
    with light_('rise'): doctor4(c, 1240, 440, 190, t, talk=tk, look=(-.7, .1), blink=1 if (t * .4) % 1 < .05 else 0)
    vignette(c, .25)
def confetti(c, t, n=70, seed=3, a=1.0):
    R = random.Random(seed)
    for i in range(n): x = (R.uniform(0, W) + 40 * math.sin(t * 1.4 + i)) % W; y = (R.uniform(0, H + 200) + t * R.uniform(160, 330)) % (H + 80) - 40; c.save(); c.translate(x, y); c.rotate(t * R.uniform(-4, 4) + i); c.scale(1, abs(math.cos(t * 5 + i))); (leaf4(c, 0, 0, 17, 0, R.choice(LEAF), 0) if i % 2 else (c.rectangle(-9, -6, 18, 12), fillc(c, R.choice(('1F8A52', 'F6C445', 'FFFDF6', 'E8354A')), a))); c.restore()
BB = lambda i: T_BAND + i * .5      # beats of the band at the right speed
def bandbeat(t): v = (t - T_BAND) / .5; return max(0, 1 - (v % 1) * 1.8) if v >= 0 else 0
def bandstrike(t): v = (t - T_BAND) % 1.0; return max(1 - ease((v - .05) / .30), ease(1 - (1.0 - v) / .16))      # one stroke every two beats
def s_wake(c, t, u, d):
    """The colour comes back into their faces, from left to right. Somebody counts to two."""
    v = t - (T_CURE - .15); field4(c, t, 'rise', 1.15, 960, 600, sun=(330, 400, 90), goal=False, leaves=4)
    with light_('rise'):
        for j, i in enumerate((3, 18, 0, 2, 7)): z = 1 - ease((v - .15 - j * .16) / .35); musician(c, 230 + j * 365, 1120, 880, i, t, .5, z, look=(0, 0) if z > .5 else (.5 * math.sin(t * 3 + j), 0), mood=None if z > .5 else 'smile')
    vignette(c, .25)
def s_song6(c, t, u, d):
    """At last the right speed. Four pictures, cut on the bar."""
    b = (t - T_BAND) / .5; bar = int(b // 4) if b >= 0 else 0; p = max(0, b) * math.pi; bb = bandbeat(t); h = 14 * bb
    if bar == 0:
        field4(c, t, 'rise', 1.0, 960, 560, sun=(330, 400, 90), leaves=0)
        with light_('rise'):
            for row in (1, 0):
                for j in range(9): i = (j * 2 + row) % 19; musician(c, 170 + j * 200 + row * 90, 905 - row * 74 - h * (.6 if (j + row) % 2 else 1), 390 * (.92 if row else 1), i, t, .5 + .5 * math.sin(p + j), 0, walk=p + j * .2, look=(.2, 0), mood='smile')
    elif bar == 1:
        field4(c, t, 'rise', 1.3, 960, 640, sun=(330, 400, 90), leaves=0, goal=False)
        with light_('rise'): chain4(c, [(n, 560 + x, 1010 - h * (1 + .3 * (i % 2)), 640) for i, (n, x) in enumerate((('mom', 0), ('ben', 210), ('dad', 440), ('tim', 660), ('lily', 850)))], t, 0, mood='happy', swing=3)
    elif bar == 2:
        field4(c, t, 'rise', 1.3, 960, 640, sun=(330, 400, 90), leaves=0, goal=False)
        with light_('rise'): [zed(c, 330 + i * 250, 1010 - h * (1 + .4 * (i % 2)), 600, FAM[n], t, 0, mood='happy', hands=((-.16, -.16 + .04 * bb), (.16, -.16 + .04 * bb)) if i % 2 else ((-.20, .10), (.20, .10)), seed=i) for i, n in enumerate(('bowl0', 'bowl2', 'bowl3'))]; zed(c, 1180, 1010 - h, 620, FAM['pike'], t, 0, mood='happy', hands=((-.02, .16), (.16, .14)), front=lambda c: (c.save(), c.translate(.07, .22), cat4(c, 0, 0, .30, t, (0, 0)), c.restore())); chain4(c, [('twin1', 1500, 1010 - h, 620), ('twin2', 1720, 1010 - h * .5, 620)], t, 0, mood='happy')
    else:
        field4(c, t, 'rise', 1.0, 960, 560, sun=(330, 400, 90), leaves=0)
        with light_('rise'):
            [musician(c, 120 + j * 215, 815 - h, 330, (0, 2, 3, 9, 1, 6, 4, 16, 14)[j], t, .5 + .5 * math.sin(p + j), 0, look=(0, 0), mood='smile') for j in range(9)]; zed(c, 1420, 930 - h, 440, FAM['gary'], t, 0, mood='happy', hands=((-.18, -.10 - .05 * bb), (.18, -.10 - .05 * bb))); drummer(c, 900, 950, 470, t, bb if int(b) % 2 == 0 else 0, walk=p, mood='happy', look=(.3, 0), sw=bandstrike(t))
    confetti(c, t, 80); [hnote(c, 160 + 270 * i + 24 * math.sin(t * 3 + i), 250 - 60 * abs(math.sin(p * .5 + i * .9)), 90, ('FFC23D', 'F07AA8', '9BE8C0', '7AC4E8')[i % 4], .95) for i in range(7)] if bar % 2 == 0 else None; vignette(c, .22)
def s_reading(c, t, u, d):
    """The same page. Further down there is another word."""
    o = lambda i: A('n6c', i) - (t - u); k = ease((u - o(9)) / 1.5); c.set_source_rgb(*rgb('F2C98A')); c.paint(); glow(c, 960, 460, 1200, rgb('FFF6D8'), .8); goner4(c, 960, 490, 1560, t, 0 if k < .5 else 1, 1 if k < .5 else (u - o(16) + .05) / .35, scroll=1180 * k); fact_tag(c, t, S0('n6c') + .4, S0('n6c') + 6.5, 'CDC, 2011', y=898); vignette(c, .28)
def s_zero(c, t, u, d):
    """He looks for the word. The page has none."""
    o = lambda i: A('n6c', i) - (t - u); c.set_source_rgb(*rgb('F2C98A')); c.paint(); glow(c, 960, 460, 1200, rgb('FFF6D8'), .8); R = random.Random(3); rr(c, 330, 330, 1260, 900, 22); fill_stroke(c, rgb('FFFBEF'), 15); [(rr(c, 400, 420 + i * 62 - (u * 60) % 62, 1120 * (R.uniform(.8, 1) if i % 5 else .5), 22, 11), fillc(c, 'B8C0D4', .8)) for i in range(12)]; rr(c, 400, 110, 1120, 170, 85); fill_stroke(c, PAPER, 16); c.new_path(); c.arc(500, 190, 34, 0, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke(); line(c, [(526, 216), (552, 244)], 16, INK); s = 'fighting'; n = int(clamp((u - .25) / .8) * len(s)); text(c, s[:n], 600, 226, 100, INK, align='l'); (line(c, [(610 + tw(s[:n], 100), 150), (610 + tw(s[:n], 100), 240)], 8, INK) if int(t * 3) % 2 else None); q = pop(u, o(23) - .10, .25, 2); tag3(c, '0 RESULTS', 960, 600, 150, q, PAPER, 'E8354A', -.03); vignette(c, .28)
def s_twice(c, t, u, d):
    """She looks up from her list. He is himself again, only gold."""
    tk = talk_amt(L['d2'], t); field4(c, t, 'rise', 1.3, 960, 560, sun=(960, 420, 80), goal=False, leaves=3); bust(c, 560, 540, 190, t, hands=((-1.0, 2.8), (1.0, 2.8)), mood='calm', look=(.9, -.1), blink=1 if 2.2 < u < 2.32 else 0)
    with light_('rise'): doctor4(c, 1330, 420, 185, t, talk=tk, look=(-.8, .1), blink=1 if (t * .37) % 1 < .05 else 0)
    vignette(c, .25)
def s_river6(c, t, u, d):
    """The river in the sun. The ribbon. Nobody."""
    k = ease(u / d); T1 = .95
    if u < T1: field4(c, t, 'rise', 1.35, 960, 560, sun=(960, 420, 80), goal=False, leaves=3); bust(c, 960, 520, 230, t, hands=((-1.0, 2.8), (1.0, 2.8)), mood='calm' if u < .3 else 'scared', look=(lerp(.5, -1.1, ease((u - .2) / .3)), -.1)); vignette(c, .25); return
    river4(c, t, 'rise', lerp(960, 1010, k), 620, lerp(1.0, 1.12, k), ribbon=1, haze=.25, wind=1.0, sun=(520, 420, 80), mo=None, front=lambda c: [footprint4(c, 620 + i * 66, 800 - i * 16 + (13 if i % 2 else 0), 15) for i in range(7)]); vignette(c, .3)
def garden(c, t, x=1900, y=560, z=1.2, front=None, garyin=None, tod='late4', eaten=.95, sun=(330, 560, 80), **k): yard(c, t, tod, x, y, z, lit=0, eaten=eaten, front=front, garyin=garyin, mo=None, sun=sun, leaves=k.pop('leaves', 9), solar=False, **k)
def s_week(c, t, u, d):
    """Everybody is back. He carries a pot over to number nine."""
    x = lerp(1480, 1990, ease(u / (d + .3)))
    def fr(c): him4(c, x, YG + 104, 330, t, 1, feet=stepfeet(t * 9), hands=((.14, .10), (.20, .10)), mood='happy', look=(1, 0)); c.save(); c.translate(x + 74, YG - 78); pot4(c, 0, 0, 92, t); c.restore(); chain4(c, [('mom', 1080, YG + 150, 330), ('tim', 1210, YG + 150, 330)], t, 0, walk=t * 5, mood='happy')
    garden(c, t, lerp(1600, 1900, ease(u / d)), 590, 1.12, front=fr); vignette(c, .25)
def pot4(c, x, y, s, t=0.0): ink = inkk(); rr(c, x - s * .5, y - s * .1, s, s * .62, s * .14); fill_stroke(c, Q('E2572E'), s * .09, ink); [(rr(c, x + q * s * .56 - s * .10, y + s * .04, s * .20, s * .14, s * .06), fill_stroke(c, Q('2A2F42'), s * .06, ink)) for q in (-1, 1)]; rr(c, x - s * .56, y - s * .20, s * 1.12, s * .16, s * .07); fill_stroke(c, Q('F2A83C'), s * .08, ink); c.new_path(); c.arc(x, y - s * .25, s * .07, 0, 2 * math.pi); fill_stroke(c, ink, s * .03, ink); [soft(c, x - s * .2 + i * s * .2, y - s * (.5 + .5 * ((t * .5 + i * .3) % 1)), s * .14, s * .20, (1, 1, 1), .5 * (1 - ((t * .5 + i * .3) % 1))) for i in range(3)]
def s_sorry(c, t, u, d):
    """At the door of number nine."""
    tk = talk_amt(L['g1'], t); T2 = A('g1', 4) - (t - u)
    c.set_source_rgb(*rgb('A8C98A')); c.paint(); [line(c, [(0, i * 70 + 20), (W, i * 70 + 20)], 4, INK, .2) for i in range(16)]; rr(c, 820, 60, 760, 1200, 12); fill_stroke(c, rgb('3A2A4A'), 22); glow(c, 1200, 500, 600, rgb('FFD98A'), .4); poly(c, [(820, 60), (980, 110), (980, 1200), (820, 1200)]); fill_stroke(c, rgb('7A4A8A'), 14); rr(c, 1650, 240, 150, 150, 14); fill_stroke(c, PAPER, 13); text(c, '9', 1725, 358, 120, INK)
    with light_('rise'):
        c.save(); c.rectangle(980, 60, 600, 1200); c.clip(); zed(c, 1290, 1490, 1290, FAM['gary'], t, 0, look=(-.9, .2 if u < T2 else .7), talk=tk, mood='sorry', hands=((-.10, .10), (.10, .10)), tilt=.05 * math.sin(t * 1.4)); c.restore(); plant4(c, 1720, 1060, 330, 'E86A9A', 3)
    bust(c, 420, 560, 200, t, hands=((-.6, 2.0), (.8, 2.0)), mood='calm', look=(.9, -.3)); 
    with light_('rise'): pot4(c, 440, 990, 330, t)
    bandage(c, 420 + 160, 560 + 400, 52, .2) if False else None; vignette(c, .28)
def s_fridge6(c, t, u, d):
    """A kitchen full of flowers. And then the paper on the fridge: where, and who."""
    o = lambda i: A('n6f', i) - (t - u); k = ease((u - .5) / .9); k2 = ease((u - o(6) + .35) / .5); k3 = ease((u - o(9) + .72) / .6)
    if k2 < .5:
        with light_('rise', .98): kitchen4(c, t, 'gary', lerp(1000, 1560, k), lerp(540, 590, k), lerp(1.05, 1.75, k), sheet='gary', tod='late4', outside=lambda c: garden(c, t, 1500, 560, 1.0), actors=lambda c: (him4(c, 1180, 1020, 520, t, 1, mood='happy' if u < 1.0 else 'calm', look=(1, 0), hands=((-.12, .16), (.16, .16)))))
    else:
        c.set_source_rgb(*rgb('CFE8E0')); c.paint(); glow(c, 960, 500, 1200, rgb('FFF6D8'), .75)
        with Look(c, 960, lerp(500, 985, k3), 1.0, box=(-200, -200, 2120, 1700)): sheet4(c, 960, 760, 1180, 'gary', -.008, 1)
    vignette(c, .28)
NIGHTS5 = (('one', .0), ('twoz', .26), ('three', .45), ('four', .62), ('dusk4', .80))
def s_five6(c, t, u, d):
    """Night after night: the hedge gets smaller, and he stands in it and looks at the window. In the window somebody looks the other way."""
    o = lambda i: A('n6g', i) - (t - u); T1 = o(9) - .15; i = min(4, int(max(0, u - .05) / max(.1, (T1 - .1)) * 5)); tod, e = NIGHTS5[i]; v = (max(0, u - .05) / max(.1, (T1 - .1)) * 5) % 1; k = ease((u - T1) / 1.6)
    gold = SUNNY[0]; SUNNY[0] = 0.0      # those were nights: his head is a moon there
    yard(c, t, tod, lerp(1370, 1420, k), lerp(610, 600, k), lerp(1.55, 1.75, k), lit=1 if tod != 'dusk4' else .6, him=peek(t, 'calm', (-1.0, .2)), eaten=e, garyin=lambda c: zed(c, 1610, YG + 46, 360, FAM['gary'], t, 1, look=(-1.1, .15), seed=2, hands=((-.13, .20), (.13, .20))), mo=(1500, 180, 74, .8) if tod != 'dusk4' else None, sun=None, leaves=5, fog=.25, fogc=dict(one='B8A8E0', twoz='A8D8C0', three='A8C0F0', four='F0B8C8', dusk4='FFD0A8')[tod], solar=False)
    SUNNY[0] = gold
    if u < T1: tag3(c, f'NIGHT {i + 1}', 960, 210, 92, 1 + .10 * (1 - ease(v / .25)), INK, PAPER, .02 * (-1) ** i)
    glow(c, 1290, 640, 520, rgb('FFE6A8'), .16 * k); vignette(c, .5)
def s_never(c, t, u, d):
    """Two neighbours at a kitchen table. One of them has just understood something."""
    with light_('rise', .98): kitchen4(c, t, 'gary', 940, 560, 1.12, tod='late4', outside=lambda c: garden(c, t, 1500, 560, 1.0))
    c.rectangle(-20, 850, W + 40, 400); fill_stroke(c, rgb('A8704A'), 15); bust(c, 610, 470, 185, t, hands=((-1.0, 2.1), (1.0, 2.1)), mood='sad' if u < 1.3 else 'happy', look=(1, 0), blink=0)
    with light_('rise'): zed(c, 1330, 1370, 1080, FAM['gary'], t, 0, look=(-.8, .1), mood='sorry' if u < .9 else 'smile', hands=((-.078, .225), (.078, .225))); c.rectangle(-20, 850, W + 40, 400); fill_stroke(c, rgb('A8704A'), 15); pot4(c, 960, 830, 190, t); [(rr(c, x - 60, 800, 120, 74, 24), fill_stroke(c, PAPER, 11)) for x in (610, 1330)]
    vignette(c, .28)
def bighat(c): pass
def s_prac6(c, t, u, d):
    """Eight minutes to six. What is left of the hedge. Both of them."""
    o = lambda i: A('n6i', i) - (t - u); T2 = o(13); k = ease(u / d); hop = lambda q: 5 * abs(math.sin(t * 5 + q)) * (u > T2)
    def gi(c): zed(c, 1720, YG + 46 - hop(1), 360, FAM['gary'], t, 0, look=(-1, 0), mood='happy' if u > T2 else 'smile', hands=((-.18, -.12 + .04 * math.sin(t * 9)), (.13, .26)) if u > T2 else None); him4(c, 1500, YG + 52 - hop(0), 330, t, 1, look=(1, 0), mood='happy' if u > T2 else 'calm', hands=((-.13, .18), (.18, -.10 + .04 * math.sin(t * 9 + 1))) if u > T2 else None)
    garden(c, t, lerp(1560, 1610, k), 620, lerp(1.35, 1.75, k), garyin=gi, eaten=1.0, sun=(300, 600, 90)); big_time4(c, '5:52', 'PM', 400, 220, pop(u, o(5), .2, 1.8)); tag3(c, 'EARLY', 1480, 230, 84, pop(u, o(15) - .05, .2, 2), INK, '9BE8A0', .04); vignette(c, .28)
def endsheet(c, t, k=1.0):
    """The new plan on his fridge: one word is crossed out, and there is no room left for more names."""
    def ex(c):
        waxed(c, lambda c: (cr(c, [(300, 1010), (470, 1060), (640, 1000), (810, 1050)], 26 * min(1, k * 2), 'E8354A', 4, 3) if k > .02 else None, [crtext(c, s, x, y, z, col, seed=i) for i, (s, x, y, z, col) in enumerate((('GARY', 640, 930, 118, '2A7A3A'), ('+ ME', 640, 1150, 100, 'E8582E'))) if k > .25 + .2 * i]))
    sheet4(c, 2260, 1500, 900, 'him', .0, 3, extra=None)
    if k > .02:
        c.save(); c.translate(2260, 1500); z = .9; c.scale(z, z); c.translate(-500, -640); rr(c, 78, 338, 844, 324, 14); fillc(c, 'FFFBEF'); rr(c, 78, 848, 844, 324, 14); fillc(c, 'FFFBEF'); waxed(c, lambda c: (pic4(c, 'hedge', 232, 602, 190, 7), crtext(c, 'THE HEDGE', 660, 535, 92, '2A7A3A', seed=8), stick4(c, 170, 1150, 270, '2BB5A8', seed=11, round_=True), stick4(c, 330, 1150, 300, '4E9A5A', 'B4632E', seed=12), crtext(c, 'GARY', 680, 990, 140, '2A7A3A', seed=14), crtext(c, '+ ME', 680, 1130, 118, 'E8582E', seed=15), cr(c, [(250, 1068), (262, 1062)], 9, '6A7088', 3, 1))); c.restore()
def s_end(c, t, u, d):
    """His own fridge. The plan, and round it everything the smallest Miller has drawn. Then the camera stands still."""
    k = ease((u - .9) / 2.6); fridgewall(c, t, 2260, lerp(1590, 1548, k), lerp(.86, .330, k), shown=range(1, 7), plan=lambda c: endsheet(c, t)); vignette(c, .22, (.2, .1, .05))

SHOTS_C = [(CS[5], cardshot(5)), (o_('n5a', 2), s_ways), (o_('n5a', 29), s_note5), (S0('n5b') - .10, s_last), (o_('n5b', 8, .12), s_takes), (S0('n5c') - .10, s_upset), (S0('n5d') - .12, s_goner), (S0('n5e') - .10, s_wash5), (o_('n5e', 14, .10), s_bandage), (o_('n5e', 27, .12), s_close), (S0('n5f') - .12, s_drumup), (S0('n5g') - .10, s_step), (o_('n5g', 10, .12), s_faster), (S0('n5h') - .10, s_maplest), (o_('n5h', 7, .12), s_fall), (o_('n5h', 16, .10), s_mainst), (S0('n5i') - .12, s_keep), (S0('n5j') - .12, s_forget), (S0('n5k') - .14, s_light), (S0('n5l') - .12, s_ribbon), (o_('n5l', 15, .10), s_same5), (o_('n5l', 25, .12), s_nobridge), (S0('n5m') - .12, s_hour), (S0('n5n') - .12, s_heavy), (S0('n5o') - .15, s_beat), (S0('n5p') - .12, s_down), (S0('n5q') - .12, s_silence), (A('n5q', 2) - .30, s_feet), (S0('n5r') - .14, s_forthem), (S0('n5s') - .14, s_takehand), (T_GARY + 1.25, s_overhill),
    (S0('n6a') - .14, s_sunup), (o_('n6a', 14, .12), s_bothfull), (S0('d1') - .14, s_next6), (S0('n6b') - .10, s_wake), (T_BAND, s_song6), (S0('n6c') - .12, s_reading), (o_('n6c', 17, .12), s_zero), (S0('d2') - .14, s_twice), (S0('n6d') - .12, s_river6), (S0('n6e') - .14, s_week), (S0('g1') - .16, s_sorry), (S0('n6f') - .12, s_fridge6), (S0('n6g') - .12, s_five6), (S0('n6h') - .10, s_never), (S0('n6i') - .14, s_prac6), (S0('n6j') - .14, s_end)]
