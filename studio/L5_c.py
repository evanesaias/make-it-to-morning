"""Long 5, last part: night four (two notes, two throats), on hold, Linda, the morning, and what the coyotes do afterwards."""
from L5_b import *
SKL, PUR = rgb('E8B48C'), rgb('7A5AA8')

# ---------------- day four ----------------
def s_day4(c, t, u, d):
    """No plane. No water."""
    t0 = t - u; a = A('n4a', 4) - t0 - .1; desert5(c, t, 'burn5', hz=690, sun=(1300, 230, 130), shimmer_=1.0, free=(300, 1700), trees=((1720, 800, 280, 8),), z=cam(u, d, 1.0, 1.05), zx=700, zy=640)
    with light_('burn5'):
        him5(c, 620, 970, 380, t, mood='tired', look=(.4, -.9) if u < a else (.9, .5), hands=((-.15, .19), (.10, -.20)) if u < a else ((-.15, .19), (.27, -.03)), lean=.05)
        if u > a: c.save(); c.translate(768, 800); c.rotate(2.75); water5(c, 0, 70, 150, 0, lab='EMPTY'); c.restore(); q = (u - a) % 1.3; drop5(c, 765, 860 + 260 * q * q, 13, 1 - q) if q < 1 and u - a < 1.2 else None
    tag3(c, 'PLANES: 0', 1400, 470, 74, pop(t, A('n4a', 2) - .05, .2), INK, PAPER, -.04); tag3(c, 'WATER: 0', 1440, 620, 74, pop(t, A('n4a', 4) - .05, .2), INK, 'BFE6F6', .04); vignette(c, .35, (.4, .1, .05))
def s_dizzy(c, t, u, d):
    """The desert swims, and he with it."""
    q = math.sin(u * 1.7)
    with Look(c, 960, 540, 1.16 + .03 * math.sin(u * 1.1), .05 * q): desert5(c, t, 'burn5', hz=640, sun=(1400, 190, 150), shimmer_=1.0)
    for j in (1, -1): c.push_group(); c.save(); c.translate(j * (26 + 22 * q), 0); draw_him(c, t, q); c.restore(); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(.26)
    draw_him(c, t, q); [(c.save(), c.translate(880 + 330 * math.cos(t * 2.4 + i * 2.1), 215 + 60 * math.sin(t * 2.4 + i * 2.1)), starflash(c, 0, 0, 44, .9, rgb('FFF1A8'), t), c.restore()) for i in range(3)]; g = cairo.LinearGradient(0, 0, 0, H); wash(c, (1, .35, .08), .10 + .05 * math.sin(t * 3)); fact_tag(c, t, A('n4a', 8), A('n4a', 18), 'CDC', y=880); vignette(c, .5, (.5, .12, .04))
def draw_him(c, t, q):
    with light_('burn5'): bust(c, 880 + 14 * q, 470, 220, t, hands=((-1.02, -.35), (1.0, 3.1)), bends=(-1, -1), mood='woozy', look=(q, .3), tilt=.10 * q)
def lie5(c, x, y, r, t, mood='tired', look=(0, 0), blink=0.0, talk=0.0):
    """He lies on his back in the shade, the phone book under his head; his head on the left."""
    lw = r * .115; book5(c, x - r * .1, y, r * 2.1, t); by = y - r * .52
    line(c, [(x + r * 3.4, by + r * .28), (x + r * 5.4, by + r * .30)], r * .62, INK); line(c, [(x + r * 3.4, by + r * .28), (x + r * 5.4, by + r * .30)], r * .42, rgb('3A3F70')); rr(c, x + r * 5.2, by - r * .42, r * .42, r * .92, r * .18); fill_stroke(c, EMBER, lw)
    br = .06 * math.sin(t * 1.8); rr(c, x + r * .7, by - r * (.42 + br), r * 3.0, r * (1.02 + br), r * .42); fill_stroke(c, TEAL, lw); line(c, [(x + r * 1.2, by - r * .34), (x + r * 1.2, by + r * .50)], r * .24, INK); line(c, [(x + r * 1.2, by - r * .34), (x + r * 1.2, by + r * .50)], r * .12, SUN)
    P = [(x + r * 1.5, by - r * .10), (x + r * 2.3, by - r * .66), (x + r * 3.0, by - r * .30)]; line(c, P, r * .52, INK); line(c, P, r * .34, TEAL); c.new_path(); c.arc(x + r * 3.05, by - r * .28, r * .27, 0, 2 * math.pi); fill_stroke(c, EMBER, lw); c.save(); c.translate(x, y - r * 1.32); c.rotate(-.42); head(c, 0, 0, r, mood=mood, look=look, blink=blink, talk=talk, halo=False); c.restore()
def s_shade(c, t, u, d):
    """He lies there. Nothing else."""
    wide5(c, t, 'heat5', 1500, 190, 900, sun=None, hz=520, free=(100, 1900), shimmer_=.8, shadow=(1.30, -.075, .55), z=cam(u, d, 1.0, 1.05), front=lambda c: lie5(c, 800, 850, 124, t, look=(.2, -.6), blink=1 if (u % 2.4) > 1.5 else 0)); vignette(c, .35, (.4, .15, .05))
def s_toduck(c, t, u, d):
    """The duck waits for him to say something."""
    shelf5(c, t, 'late5', lambda c: (duck5(c, 1080, 800, 500, t, -1, tilt=.05 * math.sin(u * 2)), book5(c, 1640, 800, 460, t) if False else None, bust(c, 480, 540, 180, t, hands=((-1.0, 3.1), (1.0, 3.1)), mood='tired', look=(1, .1))), z=cam(u, d, 1.0, 1.10)); words5(c, '...', 1450, 240, 170, pop(u, .5, .2), PAPER); vignette(c, .35)

# ---------------- night four: three tries ----------------
def coys4(c, t, X=((250, 905, 170, 1), (420, 880, 160, 1), (120, 860, 150, 1)), howl=0.0, **k): pack3(c, t, X, howl, **k)
def s_ring4(c, t, u, d):
    """It rings. Three listeners sit much closer than on the first night."""
    g = ringing(t); a, q, _ = RINGS[8]; e = ease((t - a - .25) / .4)
    with Look(c, 1000, 600, cam(u, d, 1.0, 1.08)):
        desert5(c, t, 'last5', hz=640, moon=(420, 180, 74, .97), free=(300, 1700), trees=((1700, 740, 260, 5),))
        with light_('last5'): booth5(c, 1120, 950, 720, t, 1, None, ring=g, ribbon=RB); coys4(c, t, ((330, 880, 170, 1), (500, 860, 160, 1), (200, 850, 150, 1)), ear=0); him5(c, lerp(1560, 1420, e), 965, 300, t, facing=-1, mood='tired' if u < a - (t - u) else 'shock', look=(1, 0), feet=WALK(t, 12, .15) if 0 < e < 1 else None)
    rings5(c, 1000, 480, t, [(a, a + q)], v=900, r0=60); ringword5(c, 960, 170, 150, t - a, q, rot=-.04); vignette(c, .45)
def s_final(c, t, u, d):
    """Her friendliest voice, for the last time."""
    booth_in(c, t, 'last5', 1, dict(mood='calm' if t < A('m4a', 10) else 'shock', look=(-.6, .1) if t < A('m4a', 10) else (0, 0)), z=cam(u, d, 1.0, 1.14), ribbon=RB); stamp(c, 'FINAL CALL', 1500, 250, 118, t - A('m4a', 10), rgb('FF6A5A'), .06); vignette(c, .45)
def s_final2(c, t, u, d):
    """After tonight: the same picture, years later."""
    t0 = t - u; a = A('n4c', 1) - t0 - .1
    if u < a: c.set_source_rgb(.02, .04, .09); c.paint(); booth_in(c, t, 'last5', 1, dict(mood='scared', look=(0, 0)), z=1.30 + .06 * u, dx=110, dy=-60, ribbon=RB); vignette(c, .6); return
    v = u - a; k = ease(v / 2.6); wide5(c, t, 'cold5', 700, 960, 950, lamp=1 if v < .5 else (0 if v > .75 or int(v * 22) % 2 else 1), ribbon=RB, moon=(1480, 190, 60, .4), hz=650, free=(300, 1600), wind=1.4, tilt=.05 * k, z=cam(v, d - a, 1.0, 1.10), front=lambda c: [(c.new_path(), c.move_to(560, 975), c.curve_to(760, 975 - 170 * k, 1160, 975 - 150 * k, 1420, 975), c.close_path(), fillc(c, Q('5478A6')))])
    wash(c, (.55, .70, .9), .10 * k); vignette(c, .6)
def s_press4(c, t, u, d):
    """One line on the menu, and no button for it."""
    a = S0('m4b') + .30; c.set_source_rgb(*rgb('0D2C4A')); c.paint(); [(c.new_path(), c.arc(960, 1250, 300 + 190 * i + 120 * ((t * .5) % 1), math.pi, 2 * math.pi), c.set_source_rgba(*SAY['robot'], .10), c.set_line_width(16), c.stroke()) for i in range(7)]
    with light_('day5'), Look(c, 960, 460, cam(u, d, 1.0, 1.05)):
        rr(c, 250, 240, 1420, 440, 70); fill_stroke(c, rgb('26456E'), 18); rr(c, 320, 290, 380, 340, 44); fill_stroke(c, rgb('9AA7C6'), 14); hole5(c, 510, 460, 320, t, 1, (.7, 0), 3, 1 if 1.0 < u < 1.1 else 0); k = pop(t, a, .2); words5(c, 'A REAL', 1180, 385, 120, k, SUN); words5(c, 'PERSON', 1180, 540, 120, pop(t, a + .15, .2), SUN)
    vignette(c, .45)
def tryshot(c, t, u, d, T, kind):
    """He whistles the low note, and something else has to be the high one."""
    on = wsine(t, T, 1.05 if kind == 'hum' else .95, .10)
    with Look(c, 960, 540, cam(u, d, 1.0, 1.05)):
        back5(c, t, 'last5', 1, posts=(150, 1800), rail=770)
        with light_('last5', .95):
            phone5(c, 1560, 440, 760, t, 'off', detail=2, eyes=1, look=(-1, .1)); h = (1000, 560)
            if kind == 'hum': bust(c, 520, 460, 205, t, hands=((-1.05, 3.1), None), mood='shock' if on > .1 else 'calm', look=(.9, .1), shiver=.8 * on)
            else: bust(c, 520, 460, 205, t, hands=(None, None), mood='shock' if on > .1 else 'calm', look=(.9, .1))
            cord5(c, bezl([(1440, 596), (1300, 800), (1130, 800), (1010, 700)]), 17, RB, t); handset5(c, 960, 560, 330, .12, -1); sleeve(c, (520 + 205 * .82, 460 + 205 * 1.75), (965, 590), 205, 1)
            if kind == 'duck': sq = on * (.6 + .4 * abs(math.sin((t - T) * 9))); duck5(c, 800, 950, 330, t, 1, squeeze=sq * .8); sleeve(c, (520 - 205 * .82, 460 + 205 * 1.75), (640, 860), 205, 1)
        if on > .02:
            k = ease((t - T) / .15); note5(c, [(735, 470), (935, 520)], t, 3, YEL, on, 24, 13, k=k)
            if kind == 'hum': note5(c, [(735, 570), (935, 575)], t, 1.5, rgb('C8A0E4'), on, 34, 17, k=k)
            else: note5(c, [(1015, 840), (985, 700)], t, 4, rgb('FF9AB8'), on, 26, 10, k=k)
    if kind == 'hum': words5(c, 'HMMMMM', 800, 210, 110, pop(t, T, .15) * (on > .05), rgb('D8B8F4'), -.04)
    else: words5(c, 'SQUEEEAK', 1000, 220, 120, pop(t, T, .12, 2) * (on > .05), rgb('FFB0C8'), .05)
    vignette(c, .45)
def s_hum(c, t, u, d): tryshot(c, t, u, d, T_THUM, 'hum')
def s_sorry4(c, t, u, d): s_sorry(c, t, u, d, 1)
def s_duck(c, t, u, d): tryshot(c, t, u, d, T_TDUCK, 'duck')
def s_sorry5(c, t, u, d):
    s_sorry(c, t, u, d, 2) if t < A('m4d', 6) - .1 else None
    if t >= A('m4d', 6) - .1: k = t - A('m4d', 6) + .1; c.set_source_rgb(*rgb('5A1626')); c.paint(); glow(c, 960, 440, 1000, rgb('E8503A'), .7); words5(c, '1', 960, 370, 520 * (1 + .04 * math.sin(t * 7)), pop(k, 0, .2, 2), PAPER, .0, .09); words5(c, 'MORE TRY', 960, 740, 130, pop(k, .2, .2), SUN, -.02); vignette(c, .5)
def s_mouth(c, t, u, d):
    """One mouth. He counts it again."""
    t0 = t - u; a = A('n4f', 2) - t0; z = cam(u, d, 1.0, 1.35); booth_in(c, t, 'last5', 1, dict(mood='scared' if u < a else 'sad', look=(0, 0), other=(.42, .98) if u > a + .5 else None, bends=(1, 1), side=-1), z=z, dx=110, dy=-50, ribbon=RB); vignette(c, .55)

# ---------------- the answer ----------------
def doorway(c, t, on=0.0, lamp=1, z=1.0, cx=960, cy=540, X=None, howl=0.0, mood='calm', look=(1, 0), hold=True, tod='last5', **k):
    """He stands in front of the booth with the receiver at the end of its cord; they sit on the right. One picture for the whole ending of the night."""
    X = X or ((1330, 870, 250, -1), (1590, 850, 235, -1), (1770, 895, 240, -1))
    with Look(c, cx, cy, z):
        desert5(c, t, tod, hz=640, moon=(1130, 170, 80, .97), free=(200, 1800))
        with light_(tod):
            booth5(c, 380, 990, 830, t, lamp, None, hand='off', ribbon=None); glow(c, 760, 960, 420, rgb('FFD98A'), .16 * lamp); r = him5(c, 780, 985, 330, t, mood='shock' if on > .1 else mood, look=look, hands=((-.15, .19), (.21, -.10)), **k); hx, hy = r['shoulder'][0] + .21 * 330, r['shoulder'][1] - .10 * 330; cord5(c, hang5((248, 560), (hx - 8, hy + 44), 230), 9, RB, t); handset5(c, hx + 6, hy - 12, 104, .10, -1); c.new_path(); c.arc(hx, hy - 4, 15, 0, 2 * math.pi); fill_stroke(c, EMBER, 7)
            pack3(c, t, X, howl)
    return r
def s_everynight(c, t, u, d):
    """What he does every night: he turns to the hills, and whistles three times."""
    t0 = t - u; a = A('n4g', 9) - t0; on = max(wsine(t, q, .5) for q in W3[1]); s = 1 if u > a else -1
    desert5(c, t, 'last5', hz=640, moon=(1500, 190, 90, .97), trees=((1700, 760, 260, 5),), z=1.12, zx=700, zy=640, free=(300, 1400))
    with light_('last5'): booth5(c, 220, 1030, 860, t, 1, None, hand='off'); glow(c, 520, 700, 700, rgb('FFD98A'), .22)
    k = {} if u > a else dict()
    if u > a: whistler(c, t, [(q, .5) for q in W3[1]], x=720)
    else:
        c.save(); c.translate(1440, 0); c.scale(-1, 1); bust(c, 720, 430, 190, t, hands=((-1.1, 3.1), (1.0, 3.1)), mood='sad', look=(.6, .3)); c.restore()
    vignette(c, .5)
def s_answer4(c, t, u, d):
    """And they answer. On the high note, as always one note too late. They sit so close now that one can count them."""
    a, q = HOWLS[3]; h = wsine(t, a, q, .25); doorway(c, t, 0, z=cam(u, d, 1.0, 1.05), cx=1150, cy=640, howl=h, mood='sad' if u < 1.0 else 'calm', look=(1, 0))
    if h > .03: [note5(c, [(x, y), (x - 560, y - 60)], t, 14, BLU, h, 24, 11) for x, y in ((1260, 520), (1520, 470))]
    vignette(c, .5)
def s_hills(c, t, u, d):
    """The hills. The phone. The hills."""
    t0 = t - u; a = A('n4h', 6) - t0; lk = (1, -.1) if u < a else (-1, .1); booth_side = ease((u - a) / .2); desert5(c, t, 'last5', hz=700, moon=(1500, 190, 90, .97), z=1.1, zx=960, zy=640)
    with light_('last5', .95):
        booth5(c, 120, 1200, 1250, t, 1, None, hand='off'); pack3(c, t, ((1560, 850, 210, -1), (1720, 835, 196, -1), (1830, 860, 190, -1))); bust(c, 960, 480, 215 + 14 * ease(u / d), t, hands=((-1.0, 3.1), (1.0, 3.1)), mood='calm', look=lk, tilt=.05 * lk[0])
    vignette(c, .5)
def s_bars(c, t, u, d):
    """What he has not seen for four nights: two notes, one after the other. Never together."""
    t0 = t - u; a, b = A('n4h', 13) - t0 - .15, A('n4h', 17) - t0 - .2; c.set_source_rgb(*rgb('10203E')); c.paint(); glow(c, 960, 480, 1100, rgb('2A5A8A'), .5); [line(c, [(520 + 160 * i, 170), (520 + 160 * i, 830)], 3, rgb('5C86D0'), .35) for i in range(9)]
    for i, n in enumerate((1, 3, 4)):
        y = 280 + 215 * i; text(c, f'NIGHT {n}', 300, y + 24, 72, PAPER, stroke=9); k = ease((u - .10 * i) / .5); g = ease((u - b - .1 * i) / .35); rr(c, 520, y - 58, max(1, 560 * k), 116, 30); fill_stroke(c, YEL, 14); (rr(c, 1130, y - 58, max(1, 640 * g), 116, 30), fill_stroke(c, BLU, 14)) if g > .03 else None
        if k > .6: note5(c, [(560, y), (560 + 480 * k, y)], t, 6, INK, .75, 20, 9, ink=False)
        if g > .6: note5(c, [(1170, y), (1170 + 560 * g, y)], t, 13, INK, .75, 18, 9, ink=False)
    words5(c, 'YOU', 800, 160, 70, pop(u, .3, .2), YEL); words5(c, 'THEM', 1450, 160, 70, pop(u, b, .2), BLU); s = pop(u, a, .2)
    if s > .02: c.save(); c.set_dash([24, 18]); line(c, [(1105, 190), (1105, 830)], 9, rgb('FF6A5A')); c.restore(); c.set_dash([])
    vignette(c, .4)
def s_dontstop(c, t, u, d):
    """He takes a very deep breath."""
    k = ease((t - S1('n4i') + .1) / .8); desert5(c, t, 'last5', hz=720, moon=(1500, 200, 96, .97), z=1.15, zx=960, zy=640); glow(c, 100, 500, 900, rgb('FFD98A'), .35)
    with light_('last5', .98): bust(c, 880, 480 - 14 * k, 235 + 22 * k, t, hands=((-1.0, 3.1), None), mood='cross' if u < 1.2 else 'calm', look=(.9, -.1), blink=1 if k > .3 else 0); handset5(c, 1420, 560, 380, .12, -1); sleeve(c, (880 + 235 * .82, 480 + 235 * 1.75), (1425, 600), 235, 1); cord5(c, bezl([(1390, 730), (1330, 900), (1100, 1010), (700, 1110)]), 20, None, t)
    vignette(c, .5)
def longline(t): return ease((t - T_LONG) / .12) * (1 - ease((t - T_WEND) / .15))
def s_long(c, t, u, d):
    """The low note. It does not stop."""
    k = longline(t); v = t - T_LONG
    with Look(c, 960, 500, cam(u, d, 1.0, 1.10)):
        desert5(c, t, 'last5', hz=720, moon=(1500, 200, 96, .97), z=1.15, zx=960, zy=640); glow(c, 100, 500, 900, rgb('FFD98A'), .35)
        with light_('last5', .98): bust(c, 640, 470, 225, t, hands=((-1.0, 3.1), None), mood='shock', look=(.9, -.1), shiver=.3 + .5 * v); handset5(c, 1250, 560, 360, .12, -1); sleeve(c, (640 + 225 * .82, 470 + 225 * 1.75), (1255, 600), 225, 1)
        note5(c, [(870, 560), (1960, 500)], t, 9, YEL, k, 40, 17, k=ease(v / .4))
    vignette(c, .5)
def s_ears4(c, t, u, d):
    """Three heads go up. This is new."""
    desert5(c, t, 'last5', hz=560, moon=(1560, 170, 80, .97), free=(200, 1750), plants=.6)
    with light_('last5'): [coyfront5(c, x, 950 + dy, s, i, t, look=(-.6 if u > .2 + .1 * i else .1, -.1), tilt=(.16, -.14, .26)[i] * ease((u - .2 - .12 * i) / .15), wide=.5) for i, x, s, dy in ((0, 620, 620, 0), (1, 1330, 590, 0), (2, 985, 620, 20))]
    note5(c, [(-40, 190), (1980, 150)], t, 15, YEL, longline(t), 34, 15); vignette(c, .5)
def s_face4(c, t, u, d):
    """He has no more air. He goes on."""
    p = 1 + .012 * math.sin(t * 50); c.set_source_rgb(*rgb('12355A')); c.paint(); glow(c, 960, 500, 1100, rgb('FFC23D'), .35); h = 300 * p
    with light_('day5'): bust(c, 860, 500, h, t, hands=((-1.0, 3.1), (1.0, 3.1)), mood='shock', look=(.9, -.4), shiver=1.6)
    c.save(); c.new_path(); c.arc(860, 500, h * .95, 0, 2 * math.pi); c.clip(); wash(c, (.9, .2, .2), .22 * ease(u / d)); c.restore()
    for i in range(3): v = (u * 1.6 + i / 3) % 1; drop5(c, 860 + (-1) ** i * h * (.9 + .5 * v), 330 + 60 * i + 60 * v * v, 17, 1 - v)
    note5(c, [(1130, 610), (2000, 560)], t, 7, YEL, longline(t), 46, 20); vignette(c, .45)
def s_join(c, t, u, d):
    """They don't wait until he is done. Yellow from the left, blue from the right, and both go into the phone."""
    a, q = HOWLS[4]; h = ease((t - a) / .15); r = doorway(c, t, 1.0, z=cam(u, d, 1.05, 1.20), cx=1060, cy=640, howl=h, look=(1, 0)); k = longline(t)
    with Look(c, 1060, 640, cam(u, d, 1.05, 1.20)):
        note5(c, [(832, 735), (1900, 610)], t, 9, YEL, k, 26, 11)
        [note5(c, [(x, y), (870, 700)], t, 15, BLU, h, 22, 10, k=ease((t - a) / .35)) for x, y in ((1255, 610), (1520, 585), (1705, 690))]
    vignette(c, .45)
def s_one1(c, t, u, d):
    """Where the 1 used to be, two notes cross. For one second there is a 1."""
    a = t - T_ONE; k = ease((a + .12) / .15) * (1 - .6 * ease((t - T_WEND) / .4)); g = ease(a / .12); f = 1 - ease((t - T_WEND - .1) / .6); c.set_source_rgb(*mix(rgb('0D2440'), rgb('1E6A4A'), .7 * g * f)); c.paint(); glow(c, 760, 330, 1200, mix(rgb('2A5A8A'), GRN, g), .55)
    with Look(c, lerp(880, 800, ease(u / d)), lerp(470, 380, ease(u / d)), cam(u, d, 1.15, 1.75)), light_('day5', .95):
        ln_ = longline(t); pad5(c, 960, 530, 640, t, lines=(0, ln_, 0, ln_ * ease((t - T_JOIN) / .15)) if ln_ > .02 else None, one=g * f, eyes=1 if g < .5 else 0, look=(0, 0)); x, y = 960 - 640 * .285, 530 - 1.5 * 640 * .285 * .98
        if g > .02: q = out_back(a / .22, 2.2) if a > 0 else 0; glow(c, x, y, 330, GRN, .8 * f * g); c.save(); c.translate(x, y); c.scale(q, q); text(c, '1', 0, 46, 132, mix(GRN, (1, 1, 1), .55), stroke=14, stroke_col=rgb('0E3A2A'), a=1) if False else text(c, '1', 0, 46, 132, mix(GRN, (1, 1, 1), .55), stroke=14, stroke_col=rgb('0E3A2A')); c.restore()
    [(c.new_path(), c.arc(*((760, 330) if u < 9 else (0, 0)), 120 + 900 * (a - .12 * j), 0, 2 * math.pi), c.set_source_rgba(*GRN, .5 * max(0, 1 - (a - .12 * j) / .9)), c.set_line_width(14), c.stroke()) for j in range(3) if a - .12 * j > 0]; vignette(c, .4)
def s_hush(c, t, u, d):
    """Four of them look at a phone, and nobody breathes."""
    desert5(c, t, 'last5', hz=560, moon=None, plants=.5)
    with light_('last5', .95):
        glow(c, 960, 560, 900, rgb('FFD98A'), .22); [coyfront5(c, x, y, s_, i, t, look=(lx, -.1), wide=.6, tilt=tl) for i, x, y, s_, lx, tl in ((0, 1390, 1000, 780, -1, -.08), (1, 1740, 1040, 750, -1, -.05), (2, 1130, 1080, 800, -.9, .14))]; bust(c, 430, 440, 190, t, hands=((-1.0, 3.1), None), mood='shock', look=(1, .4)); handset5(c, 860, 520 + 3 * math.sin(t * 3), 360, .12, -1); sleeve(c, (430 + 190 * .82, 440 + 190 * 1.75), (862, 560), 190, 1); cord5(c, bezl([(830, 700), (780, 880), (560, 1000), (260, 1110)]), 19, None, t)
        m = talk('m4e', t)
        if m > .02: [(c.new_path(), c.arc(905, 400, 60 + 40 * j + 30 * ((t * 2) % 1), -1.0, .7), c.set_source_rgba(*SAY['robot'], .8 * m), c.set_line_width(11), c.stroke()) for j in range(3)]
    vignette(c, .5)
def notes5(c, t, x, y, n=5, w=420, col=SUN, a=1.0):
    """Little notes in the air: the music on hold."""
    for i in range(n):
        v = (t * .35 + i / n) % 1; X = x + w * v + 30 * math.sin(t * 2 + i); Y = y - 150 * v + 26 * math.sin(t * 3 + i * 2); q = a * min(1, v * 5, (1 - v) * 5); s = 26 + 8 * (i % 2)
        for lw, cc in ((13, INK), (0, None)):
            oval(c, X, Y, s * .62 + lw * .5, s * .46 + lw * .5, -.4); fillc(c, cc or (col if i % 2 else rgb('9FE8FF')), q); line(c, [(X + s * .55, Y - s * .1), (X + s * .55, Y - s * 2.0), (X + s * 1.15, Y - s * 1.55)], 8 + lw, cc or (col if i % 2 else rgb('9FE8FF')), q)
def s_joy(c, t, u, d):
    """The best music of his life, for two seconds."""
    j = abs(math.sin(u * 8)); 
    with Look(c, 960, 560, cam(u, d, 1.0, 1.06)):
        desert5(c, t, 'last5', hz=640, moon=(1130, 170, 80, .97), free=(200, 1800))
        with light_('last5'):
            booth5(c, 380, 990, 830, t, 1, None, hand='hang', ribbon=RB); glow(c, 760, 960, 420, rgb('FFD98A'), .16)
            him5(c, 860, 985 - 90 * j, 360, t, mood='happy', hands=((-.24, -.26), (.24, -.26)), feet=((-.13, -.06 * j), (.13, -.06 * j)), look=(0, -.3)); coysit5(c, 1270, 960, 280, 0, t, .0, -1, wag=1, mouth=.4); coysit5(c, 1560, 935, 270, 1, t, .0, -1, wag=1, mouth=.4); coytrot5(c, 1130 + 60 * math.sin(u * 5), 1000 - 40 * abs(math.sin(u * 9)), 300, 2, t * 13, 1 if math.cos(u * 5) > 0 else -1, tail=1)
    notes5(c, t, 300, 500); [starflash(c, x, y, 40 * abs(math.sin(t * 4 + x)), .8, SUN_L) for x, y in ((620, 380), (1100, 420), (1420, 340), (860, 250))]; vignette(c, .4)

# ---------------- on hold ----------------
def s_bignumber(c, t, u, d):
    c.set_source_rgb(*rgb('0D2C4A')); c.paint(); [(c.new_path(), c.arc(960, 480, 260 + 170 * i + 90 * ((u * .8) % 1), 0, 2 * math.pi), c.set_source_rgba(*SAY['robot'], .10 * (1 - i / 6)), c.set_line_width(16), c.stroke()) for i in range(6)]
    words5(c, 'YOU ARE NUMBER', 960, 190, 92, pop(u, .1, .2), PAPER)
    for i, (ch, a) in enumerate((('9', A('m4f', 3)), ('1', A('m4f', 6)), ('1', A('m4f', 6) + .18))):
        k = pop(t, a - .05, .2, 2); q = cairo.LinearGradient(0, -200, 0, 120); [q.add_color_stop_rgb(p, *rgb(w)) for p, w in ((0, 'FFE79A'), (.45, 'FFC23D'), (1, 'FF6438'))]
        if k > .02: c.save(); c.translate(640 + 330 * i, 640); c.scale(k, k); text(c, ch, 0, 0, 440, source=q, stroke=34); c.restore()
    words5(c, 'IN LINE', 960, 790, 110, pop(t, A('m4f', 7) - .05, .2), PAPER); vignette(c, .4)
def s_911line(c, t, u, d):
    """He knows what he has said for four nights that he needs."""
    a = A('n4j', 4) - (t - u); booth_in(c, t, 'last5', 1, dict(mood='tired', look=(0, 0), blink=1 if a + .3 < u < a + .45 else 0, other=(1.75, 1.2) if u > a - .2 else None, bends=(1, 1 if u > a - .2 else -1)), z=cam(u, d, 1.04, 1.16), dx=60, dy=-20, ribbon=RB); notes5(c, t, 120, 520, 3, 300, a=.8); vignette(c, .45)
def s_music(c, t, u, d):
    """Four people listen to a cheap keyboard. Three of them have never heard anything better."""
    t0 = t - u; a = A('n4k', 3) - t0; sw = math.sin(t * 3.1)
    with Look(c, 960, 600, cam(u, d, 1.0, 1.08)):
        desert5(c, t, 'last5', hz=600, moon=(1560, 180, 80, .97), free=(200, 1800))
        with light_('last5'):
            glow(c, 300, 900, 900, rgb('FFD98A'), .22); booth5(c, 190, 1050, 1000, t, 1, None, hand='off', ribbon=None); sit(c, 640, 960, 340, t, hug=.7, mood='tired' if u < a else 'calm', look=(.6, .2)); handset5(c, 855, 900, 130, 1.45, -1); cord5(c, hang5((60, 520), (790, 905), 260), 11, RB, t)
            for i, x, s, dy in ((0, 1130, 400, 0), (1, 1640, 380, -10), (2, 1390, 400, 30)): coyfront5(c, x, 960 + dy, s, i, t, tilt=(.16 * sw if u > a - .3 else .08 * sw), blink=1 if u > a - .3 else 0, smile=1.0, look=(-.5, .2))
    notes5(c, t, 860, 780, 6, 700); vignette(c, .45)
def s_cold(c, t, u, d):
    """The number on the thermometer goes down as fast as the one on the phone."""
    t0 = t - u; k = ease((t - A('n4l', 3)) / 1.4)
    with Look(c, 960, 540, cam(u, d, 1.0, 1.05)):
        desert5(c, t, 'cold5', hz=640, moon=(1140, 170, 70, .95), free=(200, 1800), wind=1.2)
        with light_('cold5'): booth5(c, 480, 990, 800, t, 1, lambda c: him5(c, .03, -.03, .58, t, phone='l', mood='cold', look=(.2, 0), shiver=1), hand='off', to=cordto('l'), ribbon=RB); [coysit5(c, x, y, s, i, t, 0, -1, blink=1) for i, x, y, s in ((0, 900, 960, 210), (1, 1080, 940, 200), (2, 990, 985, 210))]
        X, Y0, Y1 = 1540, 800, 220; rr(c, X - 48, Y1 - 60, 96, Y0 - Y1 + 60, 48); fill_stroke(c, PAPER, 18); c.new_path(); c.arc(X, Y0 + 30, 88, 0, 2 * math.pi); fill_stroke(c, PAPER, 18); col = mix(rgb('FF7A3C'), rgb('5AB4F4'), k); y = lerp(Y1 + 20, lerp(Y1, Y0, .62), k); c.new_path(); c.arc(X, Y0 + 30, 62, 0, 2 * math.pi); fillc(c, col); c.rectangle(X - 24, y, 48, Y0 - y + 10); fillc(c, col); [line(c, [(X + 60, Y1 + 20 + 92 * i), (X + 96, Y1 + 20 + 92 * i)], 9, PAPER) for i in range(6)]
    words5(c, '-50°', 1250, 380, 150, pop(t, A('n4l', 4) - .05, .2), rgb('9FE0FF'), -.05); fact_tag(c, t, A('n4l', 1), A('n4l', 9), 'NATIONAL PARK SERVICE', y=880); vignette(c, .5)
def s_stuff(c, t, u, d):
    """A to K. L to Z. In order."""
    t0 = t - u; a, b, e = A('n4l', 11) - t0, A('n4l', 16) - t0, A('n4l', 22) - t0; k = clamp((u - b) / 1.0) * .5 + clamp((u - e) / 1.0) * .5; x, y, r = 1000, 430, 215
    with Look(c, 960, 540, cam(u, d, 1.0, 1.06)):
        with Look(c, 960, 540, 1.06): back5(c, t, 'cold5', 1, posts=(150, 1800))
        with light_('cold5', .95):
            j = math.sin(u * 13) * (u > b); talker5(c, x, y, r, t, -1, other=(lerp(1.1, .45, .5 + .5 * j), 1.9), bends=(1, 1), mood='cold' if u < e else 'calm', look=(.3, .8) if u > b - .2 else (0, 0), stuffed=max(.001, k), cord=(200, 760), shiver=.8 if u < e else .2)
            if u > a - .1: R = random.Random(3); [page5(c, lerp(300 + 120 * i, x + (-1) ** i * r * .5, ease((u - a - .28 * i) / .5)), lerp(980, y + r * 2.0, ease((u - a - .28 * i) / .5)) - 330 * math.sin(math.pi * ease((u - a - .28 * i) / .5)), 170, 210, i, u * 3 + i) for i in range(10) if 0 < u - a - .28 * i < .5]
    tag3(c, 'A TO K', 560, 330, 84, pop(u, b, .2), INK, 'FFE08A', -.05); tag3(c, 'L TO Z', 1530, 330, 84, pop(u, e, .2), INK, 'FFE08A', .05); fact_tag(c, t, A('n4l', 11), S1('n4l') + .2, 'BE READY UTAH', y=900); vignette(c, .45)
QF = (('E0A67E', '5A3A2A', 'short', 'C93A46'), ('F0C8A4', 'F0C03A', 'messy', '3A7AC0'), ('8A5A3C', '2A2030', 'bald', 'F0B03A'), ('E3AE86', '2A2030', 'short', '4E9A6A'), ('D79A72', 'B0502E', 'messy', '2F7A7A'), ('C98A60', '3A2A2A', 'curls', '7A5AA8'), ('F0C8A4', 'D8D8E4', 'neat', 'E07A3A'))
def s_queue(c, t, u, d):
    """The queue. One click, and another place is free."""
    v = line5(t); grad(c, 0, 0, 0, H, ((0, '0D2440'), (1, '1E5A7E'))); c.rectangle(0, 0, W, H); c.fill(); rr(c, -60, 850, W + 120, 300, 10); fill_stroke(c, rgb('12304E'), 14)
    left = clamp((v - 12) / 899) ** .55; n = 8
    for i in range(n):
        x = 1710 - 205 * i; g = 1 - ease((u - .25 - (d - 1.6) * (n - 1 - i) / n * .95) / .18) if i < n - 1 else 1
        if i == n - 1: him5(c, x + 40, 850, 330, t, phone='l', mood='calm', look=(1, 0)); continue
        sk, hc, st, col = QF[i % 7]
        if g > .02:
            c.save(); c.translate(x, 850); c.scale(1, g); rr(c, -52, -170, 104, 170, 30); fill_stroke(c, rgb(col), 12); folk(c, 0, -225, 62, sk, hc, st, mood='stern', look=(.6, 0), brow=.5, lit=None); handset5(c, -70, -215, 105, -.16, -1); c.restore()
        elif u - (.43 + (d - 1.6) * (n - 1 - i) / n * .95) < .45: words5(c, 'CLICK', x, 640, 62, 1, SUN, -.1 + .05 * (i % 4))
    s = f'{int(v)}'; text(c, s, 960, 390, 330, SUN, stroke=36); text(c, 'IN LINE', 960, 500, 84, PAPER, stroke=12); vignette(c, .4)
def s_dontline(c, t, u, d):
    """Everybody hangs up. He doesn't. Even the coyotes have gone to sleep."""
    k = ease(u / d); wide5(c, t, 'cold5', 620, 960, 930, lamp=1, ribbon=RB, z=cam(u, d, 1.35, 1.12), cx=960, cy=660, moon=(300, 260, 60, .9), hz=650, trees=((1700, 760, 260, 5),), free=(300, 1600), hand='off', to=(-.10, -.28), who=lambda c: (c.save(), c.scale(.001, .001), sitphone(c, t, 30, -36, 400, (0, .2), 'tired', 1 if (u % 2.2) > 1.8 else 0), c.restore()), front=lambda c: [coysit5(c, x, y, s, i, t, 0, f, blink=1) for i, x, y, s, f in ((0, 640, 950, 190, 1), (1, 1290, 945, 180, -1), (2, 1390, 965, 180, -1))]); vignette(c, .55)
def s_number1(c, t, u, d):
    """The one. There it is."""
    a = A('m4g', 3) - (t - u); g = ease((u - a + .05) / .12); c.set_source_rgb(*mix(rgb('0D2C4A'), rgb('2B1E5A'), .5)); c.paint(); glow(c, 960, 450, 1100, mix(rgb('2A5A8A'), rgb('FFC23D'), g), .75); c.save(); c.translate(960, 470); c.rotate(u * .10); [(c.rotate(math.pi / 8), poly(c, [(0, 0), (1500, -100), (1500, 100)]), fillc(c, SUN_L, .13 * g)) for _ in range(16)]; c.restore(); words5(c, 'YOU ARE NUMBER', 960, 170, 86, pop(u, .02, .2), PAPER)
    k = pop(u, a - .05, .22, 2.2)
    if k > .02: q = cairo.LinearGradient(0, -330, 0, 60); [q.add_color_stop_rgb(p, *rgb(w)) for p, w in ((0, 'FFF3B8'), (.45, 'FFC23D'), (1, 'FF6438'))]; c.save(); c.translate(960, 740); c.scale(k * (1 + .02 * math.sin(t * 4)), k * (1 + .02 * math.sin(t * 4))); text(c, '1', 0, 0, 640, source=q, stroke=44); c.restore()
    vignette(c, .4)
def s_theone(c, t, u, d):
    """He looked for it for four nights."""
    booth_in(c, t, 'pre5', 1, dict(mood='shock' if u < .5 else 'happy' if u > 1.5 else 'calm', look=(-.6, -.1)), z=cam(u, d, 1.08, 1.22), dx=70, dy=-30, ribbon=RB); vignette(c, .4)

# ---------------- Linda ----------------
def limb5(c, P, w, col, skin=SKL, lw=11):
    """An arm of Linda's with a hand at the end."""
    line(c, P, w + 2 * lw, INK); line(c, P, w, col); c.new_path(); c.arc(*P[-1], w * .56, 0, 2 * math.pi); fill_stroke(c, skin, lw)
def tapewheel(c): pass
def linda_at(t, mood='tired', x=960, y=470, r=175, look=(0, 0), key=None, tilt=0.0, tear=0.0, blink=None, hand=None, **k):
    def f(c):
        linda5(c, x, y, r, t, look=look, talk=talk(key, t) if key else 0, blink=(1 if (t % 3.3) < .12 else 0) if blink is None else blink, tilt=tilt, mood=mood, tear=tear, **k)
    return f
LISTS = lambda t, hi=0.0, heart=0.0, sc=0.0: (lambda c: list5(c, t, hi, heart, sc))
def s_linda(c, t, u, d):
    """An office at night. All desks are empty but one. The camera goes to it."""
    a = A('l1', 3) - (t - u); office5(c, t, linda_at(t, 'tired', look=(-.4 if u > a else 0, .3), key='l1', tilt=.03 * math.sin(u)), z=cam(u, d, 1.0, 1.34), x=960, y=520, screen=LISTS(t, .8)); vignette(c, .45)
def s_voice(c, t, u, d):
    """That voice."""
    t0 = t - u; booth_in(c, t, 'pre5', 1, dict(mood='shock', look=(-.5, .1), blink=1 if 2.2 < u < 2.32 else 0), z=cam(u, d, 1.12, 1.26), dx=70, dy=-30, ribbon=RB); k = pop(t, A('n5a', 7) - .1, .22)
    if k > .02:
        with Cam(c, k, 1530, 330): rr(c, 1330, 190, 400, 280, 30); fill_stroke(c, rgb('2B1B4A'), 13); robot5(c, 1530, 310, 260, t, 0); text(c, '9 YEARS AGO', 1530, 452, 44, PAPER)
    vignette(c, .45)
def s_hundred(c, t, u, d):
    """A hundred things. He takes the right one."""
    t0 = t - u; a = A('n5a', 19) - t0; b = A('n5a', 21) - t0; go = ease((u - a) / .25); booth_in(c, t, 'pre5', 1, dict(mood='scared' if u < a else 'sad', look=(0, 0) if u < a else (-.7, .1), talk=.45 * abs(math.sin(t * 9)) * (b < u < d - .5)), z=1.05 + .10 * go, x=960, dx=0, dy=0, ribbon=RB)
    for i, (w, x, y, col, r) in enumerate((('HELP!', 330, 200, 'FF6A5A', -.08), ('I\'M LOST!', 1560, 180, 'FFC93A', .06), ('WATER!', 1650, 420, '6CC4F4', -.05), ('COYOTES!', 300, 420, 'E8A86A', .05), ('CALL 911!', 1530, 650, 'FF9AB8', .04), ('I HAVE A DUCK!', 400, 640, 'FFCB2E', -.04))): k = pop(u, .08 + .17 * i, .16, 2) * (1 - go); words5(c, w, x, y, 82, k, rgb(col), r)
    vignette(c, .45)
def s_stunned(c, t, u, d):
    """She has her finger on the button that ends the call. It does not go down."""
    t0 = t - u; k = ease((u - 1.0) / 1.4); office5(c, t, linda_at(t, 'stunned', look=(0, .1), blink=1 if 2.2 < u < 2.33 else 0), z=cam(u, d, 1.30, 1.52), x=960, y=500, screen=LISTS(t, .8)); vignette(c, .5)
def s_finger(c, t, u, d):
    """The red button. The hand goes away again."""
    k = ease((u - 1.1) / .8); c.set_source_rgb(*rgb('4A3A56')); c.paint(); glow(c, 960, 380, 1000, rgb('FFC46A'), .4)
    with light_('day5'), Look(c, 960, 480, cam(u, d, 1.0, 1.06)):
        rr(c, 460, 250, 1000, 560, 60); fill_stroke(c, rgb('5A6484'), 20); c.new_path(); c.arc(960, 520, 170, 0, 2 * math.pi); fill_stroke(c, rgb('3A4262'), 16); c.new_path(); c.arc(960, 510, 135, 0, 2 * math.pi); fill_stroke(c, rgb('E8354A'), 16); c.save(); c.translate(960, 505); c.rotate(1.57); handset5(c, 0, -20, 150, 0, 1, 'FFF6E9'); c.restore(); rr(c, 700, 300, 520, 74, 16); fillc(c, INK, .5); text(c, 'NEXT CALL', 960, 355, 54, PAPER); hand5(c, 985 + 330 * k, 560 + 260 * k + 5 * math.sin(u * 4), 215, SKL, PUR)
    vignette(c, .45)
def s_where(c, t, u, d):
    """Okay. She sits up, and pushes the list away."""
    t0 = t - u; a = A('l2', 1) - t0; office5(c, t, linda_at(t, 'soft' if u > a - .2 else 'stunned', look=(-.2, 0) if u < a else (0, 0), key='l2', y=lerp(490, 455, ease((u - a + .4) / .4))), z=cam(u, d, 1.42, 1.56), x=960, y=480, screen=LISTS(t, .8)); vignette(c, .45)
def s_tell(c, t, u, d):
    """Everything, on the back of a warranty."""
    paperbg5(c, 'B98A6A', 3); t0 = t - u
    with Look(c, 960, 520, cam(u, d, 1.0, 1.06)), light_('day5'):
        c.translate(0, -70); c.save(); c.translate(960, 480); c.rotate(-.02); c.rectangle(-740, -380, 1480, 830); fill_stroke(c, PAPER, 15); ik = rgb('2B3A8C')
        P = bezl([(-560, 260), (-420, 60), (-120, 40), (60, -180), (380, -170), (520, 60)], 12); k = clamp((u - .3) / (d - .7)); n = max(2, int(len(P) * k)); c.set_dash([26, 20]); line(c, P[:n], 11, ik); c.set_dash([]); c.restore()
        for w, x, y, a in (('SHORTCUT', 500, 830, A('n5c', 5)), ('CAR', 860, 670, A('n5c', 7)), ('PHONE', 1480, 700, A('n5c', 9))):
            q = pop(t, a - .1, .2, 2)
            if q > .02: words5(c, w, x, y, 66, q, rgb('C22E48'), -.03, 0.0)
        q = pop(t, A('n5c', 7) - .1, .2); (c.save(), c.translate(880, 560), c.scale(q, q), car5(c, 0, 0, 330, t, hood=1, shadow=False), c.restore()) if q > .02 else None; q = pop(t, A('n5c', 9) - .1, .2); (c.save(), c.translate(1480, 610), c.scale(q, q), booth5(c, 0, 0, 370, t, 1, spill=0), c.restore()) if q > .02 else None; q = pop(t, A('n5c', 5) - .1, .2); words5(c, '?!', 420, 640, 170, q, rgb('C22E48'), .05, 0)
        x, y = 960 + P[n - 1][0], 480 + P[n - 1][1]; hand5(c, x + 40, y + 20, 130, SKL, PUR); c.save(); c.translate(x, y); c.rotate(-.7); line(c, [(0, 0), (120, 0)], 30, INK); line(c, [(14, 0), (120, 0)], 14, SUN); c.restore()
    vignette(c, .35)
def s_years(c, t, u, d):
    """That's you? One line on her list."""
    t0 = t - u; k = ease((u - .5) / .8); c.set_source_rgb(*rgb('0A1428')); c.paint(); z = lerp(1.0, 1.16, k)
    with Look(c, 960, 500, z): c.save(); c.translate(240, 50); c.scale(1.44, 1.44); rr(c, -16, -16, 1032, 672, 26); fill_stroke(c, rgb('2B3150'), 20); c.save(); rr(c, 0, 0, 1000, 640, 12); c.clip(); list5(c, t, 1, ease((u - (A('l3', 7) - t0)) / .3) * (1 + .06 * math.sin(t * 6))); c.restore(); c.restore()
    glow(c, 960, 480, 1000, rgb('7FC8E8'), .14); vignette(c, .45)
def s_favorite(c, t, u, d):
    """Her favorite."""
    office5(c, t, linda_at(t, 'happy' if u < A('l3', 12) - (t - u) - .15 else 'soft', key='l3', look=(-.5, .2), tilt=.05), z=cam(u, d, 1.42, 1.56), x=960, y=480, screen=LISTS(t, 1, 1), dawn=.05); vignette(c, .42)
def s_never2(c, t, u, d):
    """Nine years of a phone that rings, and nobody within thirty miles."""
    n = 4; i = min(n - 1, int(u / d * n)); v = u - i * d / n; tod = ('day5', 'dusk5', 'cold5', 'burn5')[i]; wide5(c, t, tod, 470, 960, 880, moon=(1500, 200, 60, .6) if tod == 'cold5' else None, sun=(420, 200, 80) if i in (0, 3) else None, z=1.05 + .03 * u, hz=660, free=(400, 1500), ring=1.0 if (u % .42) < .30 else 0, wind=.8, trees=((330, 780, 280, 3), (1620, 750, 240, 5))); text(c, f'YEAR {(1, 4, 7, 9)[i]}', 960, 190, 120, PAPER, stroke=16); [ringword5(c, 1370, 420, 70, v, .4, rot=.08)]; vignette(c, .35)
def s_sheriff(c, t, u, d):
    """A phone has an address."""
    t0 = t - u; a = A('n5e', 5) - t0; b = A('n5e', 10) - t0; e = ease((u - b) / .3); sandtop5(c, t, 'plan5', 0, 0, cam(u, d, 1.0, 1.12), plants=0); 
    with light_('day5'), Top(c, 0, 0, cam(u, d, 1.0, 1.12)):
        [line(c, [(x, -700), (x, 700)], 3, rgb('5C86D0'), .4) for x in range(-1200, 1201, 120)]; [line(c, [(-1200, y), (1200, y)], 3, rgb('5C86D0'), .4) for y in range(-720, 721, 120)]; P = bezl([(-1100, 330), (-700, 260), (-300, 330), (100, 240), (500, 300), (1100, 180)]); line(c, P, 42, rgb('8FB4EC'), .7); k = pop(u, a - .1, .25, 2)
        if k > .02: x, y = 330, -90; c.save(); c.translate(x, y); c.scale(k, k); c.new_path(); c.arc(0, -120, 78, math.pi * .85, math.pi * 2.15); c.line_to(0, 0); c.close_path(); fill_stroke(c, EMBER, 16); c.new_path(); c.arc(0, -120, 32, 0, 2 * math.pi); fillc(c, PAPER); c.restore(); [(oval(c, x, y + 6, 60 + 150 * ((t * .8 + q) % 1), 22 + 55 * ((t * .8 + q) % 1)), c.set_source_rgba(*PAPER, .7 * (1 - (t * .8 + q) % 1)), c.set_line_width(8), c.stroke()) for q in (0, .5)]
        if e > .02: X = [(lerp(-620, 330, v / 20 * e), lerp(120, -120, v / 20 * e) - 230 * math.sin(math.pi * v / 20 * e)) for v in range(21)]; c.set_dash([24, 20], -t * 140); line(c, X, 14, rgb('FFE28A')); c.set_dash([]); c.save(); c.translate(-640, 160); c.scale(e, e); rr(c, -120, -40, 240, 150, 16); fill_stroke(c, PAPER, 14); poly(c, [(-150, -40), (0, -130), (150, -40)]); fill_stroke(c, rgb('B5794E'), 14); starflash(c, 0, 30, 52, 0) if False else None; c.new_path(); [c.line_to(46 * (1 if j % 2 == 0 else .45) * math.sin(j * math.pi / 5), 38 - 46 * (1 if j % 2 == 0 else .45) * math.cos(j * math.pi / 5)) for j in range(10)]; c.close_path(); fill_stroke(c, SUN, 9); c.restore()
    tag3(c, '555 0142', 1290, 640, 72, pop(u, a + .1, .2), INK, 'FFE28A', -.03); tag3(c, 'SHERIFF', 330, 820, 64, pop(u, b + .1, .2), INK, PAPER, .03); vignette(c, .35)
def s_stay(c, t, u, d):
    """Two hours. She asks him something that nobody has ever asked her."""
    t0 = t - u; a = A('l4', 9) - t0 - .3; office5(c, t, linda_at(t, 'happy' if u < 1.6 else 'soft', key='l4', look=(-.3, 0) if u < a else (0, 0)), z=cam(u, d, 1.34, 1.52), x=960, y=485, screen=LISTS(t, 1, 1), dawn=.15); tag3(c, '2 HOURS', 1500, 260, 78, pop(t, A('l4', 7) - .05, .2) * (1 - ease((u - a) / .2)), INK, 'FFE28A', .05); vignette(c, .42)
def s_reads(c, t, u, d):
    """Left: page 1 of 46. Right: the best book of the week. Everybody listens."""
    t0 = t - u; b = A('n5f', 17) - t0; k = pop(u, b - .1, .22); dw = .15 + .35 * ease(u / d)
    c.save(); c.rectangle(0, 0, 948, H); c.clip(); c.translate(-250, 0); office5(c, t, linda_at(t, 'soft', x=740, y=450, r=165, look=(.25, .8)), z=1.10, x=740, y=520, dawn=dw, plant=False)
    c.save(); c.translate(740, 850); c.rotate(.02 * math.sin(u * 2)); c.rectangle(-190, -150, 380, 330); fill_stroke(c, PAPER, 13); text(c, 'WARRANTY', 0, -90, 50, INK); [line(c, [(-150, -45 + 34 * i), (150 - 60 * (i % 3 == 2), -45 + 34 * i)], 9, rgb('8E98B8')) for i in range(6)]; [(c.new_path(), c.arc(q * 192, 60, 34, 0, 2 * math.pi), fill_stroke(c, SKL, 11)) for q in (-1, 1)]; c.restore(); c.restore()
    c.save(); c.rectangle(972, 0, 948, H); c.clip(); desert5(c, t, 'pre5', hz=600, px=500, free=(800, 1900))
    with light_('pre5'):
        glow(c, 1450, 700, 800, rgb('FFD98A'), .3); booth5(c, 1450, 1010, 1080, t, 1, lambda c: (c.save(), c.scale(.001, .001), sitphone(c, t, 30, -36, 400, (-.4, .1), 'happy' if (u % 3) < 1.6 else 'calm', 0), c.restore()), hand='off', to=(-.10, -.28), ribbon=RB, things='d'); [coysit5(c, x, y, s, i, t, 0, f, blink=1 if i != 2 else 0, wag=.6 * (i == 2)) for i, x, y, s, f in ((0, 1130, 1010, 250, 1), (1, 1790, 1000, 240, -1), (2, 1240, 1035, 230, 1))]
    c.restore(); c.rectangle(948, -10, 24, H + 20); fillc(c, INK); notes5(c, t, 0, 0, 0)
    tag3(c, 'DESERTS: NOT COVERED', 500, 220, 62, k, PAPER, 'E8354A', -.03); vignette(c, .35)
def s_them(c, t, u, d):
    """A sound over the hills. Both of them hear it."""
    t0 = t - u; a = A('l5', 3) - t0; k = ease(u / (a + .3)); wide5(c, t, 'rise5', 620, 520, 930, lamp=1, ribbon=RB, sun=(1500, 610, 120), z=cam(u, d, 1.0, 1.08), hz=650, free=(200, 1700), hand='off', to=cordto('l'), who=inb(t, 'l', mood='happy' if u > 1 else 'shock', look=(1, -.7), hands=(None, (.24, -.24 + .04 * math.sin(t * 11)))), front=lambda c: ([coysit5(c, x, y, s, i, t, 0, 1, look=1) for i, x, y, s in ((0, 850, 950, 180), (1, 1000, 930, 170), (2, 930, 975, 170))], heli5(c, lerp(1800, 1360, k), lerp(330, 300, k) + 10 * math.sin(t * 2), lerp(110, 330, k), t, -1, .05))); vignette(c, .28)
def s_good(c, t, u, d):
    """Good. She looks at the light in the blinds. Then the oldest question in the film."""
    t0 = t - u; a = A('l5', 4) - t0; office5(c, t, linda_at(t, 'happy' if u < .9 else 'soft', key='l5', look=(.3, -.5) if u < a - .1 else (0, 0), tear=ease((u - .7) / 1.2) * .8), z=cam(u, d, 1.38, 1.60), x=960, y=480, screen=LISTS(t, 1, 1), dawn=lerp(.55, .85, ease(u / d))); vignette(c, .35)
def s_hangsup(c, t, u, d):
    """She takes the headset off, puts it down, and turns the lamp off. It is morning anyway."""
    t0 = t - u; a = A('n5g', 12) - t0; k = ease((u - a + .55) / .5); off = u > a + .35; gone = ease((u - a - .9) / .8); office5(c, t, (linda_at(t, 'happy', x=960 + 800 * gone, y=460 - 20 * math.sin(gone * 9) ** 2, look=(-.2, .3), headset=k < .1)), z=cam(u, d, 1.15, 1.02), x=960, y=540, screen=(LISTS(t, 1, 1) if not off else (lambda c: (c.rectangle(0, 0, 1000, 640), fillc(c, '0A1220')))), dawn=1, lamp=0 if off else 1, front=lambda c: (hs5(c, lerp(960, 1160, k), lerp(430, 880, k), 150, 1 - .75 * k) if k > .1 else None)); words5(c, 'CLICK', 1160, 690, 110, pop(u, a + .05, .14, 2.2) * (1 - ease((u - a - .7) / .2)), PAPER, .06); vignette(c, .28)
def hs5(c, x, y, r, sq=1.0):
    """The headset without a head."""
    c.save(); c.translate(x, y); c.scale(1, sq * .9 + .1); c.new_path(); c.arc(0, 0, r, math.pi * 1.0, math.pi * 2.0); c.set_source_rgb(*INK); c.set_line_width(r * .24); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke_preserve(); c.set_source_rgb(*rgb('4A5270')); c.set_line_width(r * .11); c.stroke(); [(rr(c, k * r - r * .16, -r * .15, r * .32, r * .55, r * .12), fill_stroke(c, rgb('4A5270'), r * .08)) for k in (-1, 1)]; c.restore()

# ---------------- morning ----------------
def s_sir(c, t, u, d):
    """The third time somebody says it, and the first time that it is true."""
    t0 = t - u; b = S1('p1') - t0 + .25
    if u < b:
        with Look(c, 960, 520, cam(u, b, 1.0, 1.10)):
            desert5(c, t, 'day5', hz=640, sun=(260, 200, 90), free=(200, 1700))
            with light_('day5'): heli5(c, 1560, 870, 620, t * .2, -1); pilot5(c, 880, 470, 195, t, look=(.0, .1), talk=talk('p1', t), blink=1 if (u % 2.7) < .1 else 0)
    else:
        v = u - b
        with Look(c, 960, 520, cam(v, d - b, 1.06, 1.24)):
            with Look(c, 960, 540, 1.06): back5(c, t, 'day5', 0, sun=(1500, 200, 100))
            with light_('day5'): phone5(c, 450, 420, 700, t, 'hang', ribbon=RB, detail=2); bust(c, 1080, 440, 205, t, hands=((-1.0, 3.1), (1.0, 3.1)) if v < .9 else ((-.75, .95), (.75, .95)), bends=(1, -1) if v < .9 else (-1, 1), mood='shock' if v < .7 else 'happy', look=(0, 0)); drop5(c, 1010, 480 + 60 * ((v * .8) % 1), 17, .9) if v > 1.0 else None
    vignette(c, .25)
def s_sawcar(c, t, u, d):
    """What one sees from up there: a flag of yellow metal."""
    t0 = t - u; a = A('n6a', 3) - t0; k = ease((u - a) / 2.0); z = lerp(.42, 1.15, k); X, Y = lerp(420, 0, k), lerp(160, 0, k); sandtop5(c, t, 'day5', X, Y, z, plants=.8)
    with light_('day5'), Top(c, X, Y, z): poly(c, [(-1900, -330), (1900, 120), (1900, 290), (-1900, -160)]); fillc(c, rgb('F0CC98'), .8); cartop5(c, -40, 10, 470, .115); r = 360 + 16 * math.sin(t * 5); c.new_path(); c.arc(-20, 10, r, 0, 2 * math.pi); c.set_source_rgba(*GRN, .9 * ease((u - a - .3) / .3)); c.set_line_width(13); c.stroke()
    c.save(); c.translate(1500 - 60 * u, 200 + 50 * u); c.scale(1, .5); oval(c, 0, 0, 200, 60); fillc(c, INK, .16); c.restore(); tag3(c, '3 DAYS', 330, 260, 90, pop(t, A('n6a', 1) - .05, .2) * (1 - ease((u - a - .2) / .2)), INK, PAPER, -.04); vignette(c, .3)
def s_hoodup(c, t, u, d):
    """The hood. It is the only thing he has done right, and he only wanted to look at the engine."""
    t0 = t - u; a = A('n6a', 26) - t0 - .1; desert5(c, t, 'day5', hz=640, sun=(300, 190, 84), free=(200, 1700), z=cam(u, d, 1.0, 1.05), trees=((1700, 760, 280, 5),))
    with light_('day5'): car5(c, 760, 940, 900, t, hood=1, note=True); him5(c, 1460, 960, 380, t, facing=-1, mood='smug' if u < a else 'shock', look=(.5, -.2) if u < a else (0, 0), hands=((-.19, -.02), (.19, -.02)) if u < a else None)
    x, y = 990, 560; q = pop(t, A('n6a', 18) - .1, .2); tag3(c, 'HOOD UP = HELP', 1130, 260, 78, q, INK, '9BE8A0', -.03)
    if q > .02: c.save(); c.translate(1120, 400); c.scale(q, q); poly(c, [(-14, -50), (14, -50), (14, 20), (44, 20), (0, 78), (-44, 20), (-14, 20)]); fill_stroke(c, rgb('9BE8A0'), 13); c.restore()
    tag3(c, 'BY ACCIDENT', 1480, 480, 60, pop(u, a, .2), PAPER, 'E8354A', .05); fact_tag(c, t, A('n6a', 15), A('n6a', 25), 'NATIONAL PARK SERVICE', y=1010); vignette(c, .28)
def s_stillwater(c, t, u, d):
    """The trunk, just as he left it. And the note."""
    t0 = t - u; a = A('n6b', 6) - t0; desert5(c, t, 'day5', hz=470, plants=.6)
    with light_('day5'), Look(c, 960, 560, cam(u, d, 1.0, 1.06)):
        if u < a - .08: rr(c, 330, 340, 1260, 700, 60); fill_stroke(c, Q(CARY), 20, inkk()); rr(c, 430, 390, 1060, 420, 30); fill_stroke(c, mix(Q('3A3040'), inkk(), .3), 15, inkk()); jug5(c, 660, 800, 340); jug5(c, 930, 800, 340); rr(c, 1130, 640, 330, 160, 50); fill_stroke(c, Q('E8506A'), 14, inkk())
        else: c.set_source_rgb(*rgb('8FC0D8')); c.paint(); [(poly(c, [(q, 0), (q + 160, 0), (q - 360, H), (q - 520, H)]), fillc(c, (1, 1, 1), .16)) for q in (500, 820, 1700)]; note_(c, 960, 470, 860, ['BACK IN', 'AN HOUR'], .02, 'FFF6D8', .20, False); line(c, [(-40, 1010), (1240, 700)], 44, INK); line(c, [(-40, 1010), (1240, 700)], 20, rgb('4A5270'))
    vignette(c, .28)
def s_waited(c, t, u, d):
    """So they waited. Politely."""
    k = u / d; h = lerp(0, 1, ease(k * 1.15)); desert5(c, t, 'day5', hz=640, sun=(lerp(300, 620, k), 200, 80), free=(200, 1700), z=cam(u, d, 1.0, 1.05))
    with light_('day5'):
        car5(c, 760, 940, 900, t, hood=1, note=True)
        for x, i in ((1310, 0), (1560, 1)): sk, col = (('A8684A', 'FF7A33'), ('E3AE86', 'FF7A33'))[i]; rr(c, x - 74, 745, 148, 215, 44); fill_stroke(c, rgb(col), 14); [line(c, [(x + q * 40, 950), (x + q * 40, 985)], 40, INK) for q in (-1, 1)]; c.save(); c.translate(x, 660); folk(c, 0, 0, 74, sk, ('D8D8E4', '5A3A2A')[i], 'short', mood='stern', look=(-.7 if i == 0 else -.9, .3), blink=1 if (t + i) % 2.2 < .12 else 0, brow=.5, tilt=.08 * math.sin(u * 1.4 + i), lit=None); c.restore()
        line(c, [(1250, 830), (1200, 890), (1290, 880)], 44, INK); line(c, [(1250, 830), (1200, 890), (1290, 880)], 26, rgb('FF7A33'))
    x, y, r = 1435, 300, 170; c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); fill_stroke(c, PAPER, 18); c.new_path(); c.move_to(x, y); c.arc(x, y, r - 12, -math.pi / 2, -math.pi / 2 + 2 * math.pi * h); c.close_path(); fillc(c, SUN, .45); [line(c, [(x + (r - 28) * math.cos(q * math.pi / 6), y + (r - 28) * math.sin(q * math.pi / 6)), (x + (r - 46) * math.cos(q * math.pi / 6), y + (r - 46) * math.sin(q * math.pi / 6))], 9, INK) for q in range(12)]; an = -math.pi / 2 + 2 * math.pi * h; line(c, [(x, y), (x + 120 * math.cos(an), y + 120 * math.sin(an))], 16, EMBER); c.new_path(); c.arc(x, y, 15, 0, 2 * math.pi); fillc(c, INK); vignette(c, .28)
def s_short(c, t, u, d):
    """The film that this could have been."""
    t0 = t - u; a = A('n6c', 11) - t0; k = ease((u - a) / .5); c.set_source_rgb(*rgb('14182E')); c.paint(); x, y, w, h = 330, 70, 1260, 709
    c.save(); rr(c, x, y, w, h, 26); c.clip(); c.save(); c.translate(x, y); c.scale(w / W, w / W)
    wide5(c, t, 'night5', booth=False, moon=MO, free=(300, 1600), trees=((1650, 760, 280, 5),), front=lambda c: (car5(c, 900, 900, 900, t, hood=1, who=face_in(t, (0, .2), 'happy')), jug5(c, 1440, 930, 190))); c.restore(); c.restore(); rr(c, x, y, w, h, 26); c.set_source_rgb(*INK); c.set_line_width(16); c.stroke()
    L_ = lerp(594.7, 48, k); by = y + h - 60; rr(c, x + 40, by, w - 80, 16, 8); fillc(c, PAPER, .4); q = clamp(ease(u / 1.2) * .30 if u < a else lerp(.30, 1, k)); rr(c, x + 40, by, max(16, (w - 80) * q), 16, 8); fillc(c, 'E8354A'); c.new_path(); c.arc(x + 40 + (w - 80) * q, by + 8, 20, 0, 2 * math.pi); fillc(c, 'E8354A'); s = f'{int(L_ // 60)}:{int(L_ % 60):02d}'; rr(c, x + w - 270, by - 110, 220, 84, 16); c.set_source_rgba(*INK, .85); c.fill(); text(c, s, x + w - 160, by - 46, 62, PAPER if k < .5 else SUN); vignette(c, .3)
def s_gas(c, t, u, d):
    """The gauge has said so since the first minute."""
    t0 = t - u; a = A('p2', 9) - t0 - .2
    if u < a:
        with Look(c, 960, 520, cam(u, a, 1.0, 1.06)):
            desert5(c, t, 'day5', hz=640, sun=(300, 190, 84), free=(200, 1700))
            with light_('day5'): car5(c, 420, 930, 800, t, hood=1); pilot5(c, 1240, 460, 190, t, look=(-.4, .1), talk=talk('p2', t), blink=1 if (u % 2.7) < .1 else 0)
    else:
        v = u - a; c.set_source_rgb(*rgb('3A2430')); c.paint(); glow(c, 960, 460, 1000, rgb('8A5A4A'), .5); z = cam(v, d - a, 1.0, 1.12)
        with Look(c, 960, 480, z): gauge5(c, 960, 470, 350, .0, 1.0, True)
    vignette(c, .3)
def s_quit(c, t, u, d):
    """She walks out of the old office with a box. In the box: the cup and the plant."""
    k = u / d; grad(c, 0, 0, 0, H, ((0, '8ECAF2'), (.75, 'FFE3B8'), (1, 'F4C48A'))); c.rectangle(0, 0, W, H); c.fill(); rr(c, 1010, 90, 1000, 900, 20); fill_stroke(c, rgb('7A8AB0'), 18); [(rr(c, 1080 + 230 * i, 160 + 220 * j, 170, 150, 10), fill_stroke(c, rgb('BFE6F6'), 11)) for i in range(4) for j in range(2)]; rr(c, 1180, 560, 260, 420, 10); fill_stroke(c, rgb('3A4262'), 14); rr(c, 1500, 640, 420, 120, 14); fill_stroke(c, PAPER, 12); text(c, 'WARRANTIES', 1710, 722, 60, rgb('8E98B8')); c.rectangle(-20, 960, W + 40, 160); fill_stroke(c, rgb('B8B2B0'), 16)
    x, b = lerp(1050, 560, k), 12 * abs(math.sin(u * 6)); 
    with light_('day5'):
        linda5(c, x, 440 - b, 165, t, look=(-.5, 0), mood='happy', headset=False, tilt=-.03); [line(c, [(x + q * 60, 930), (x + q * (60 + 30 * math.sin(u * 6)), 985)], 62, INK) for q in (-1, 1)]
        bx, by = x, 800 - b; [(line(c, [(bx + q * 210, by - 90), (bx + q * 190, by + 60)], 90, INK), line(c, [(bx + q * 210, by - 90), (bx + q * 190, by + 60)], 66, PUR)) for q in (-1, 1)]; rr(c, bx - 190, by - 30, 380, 220, 12); [(c.new_path(), c.move_to(bx + 70, by - 20), c.curve_to(bx + 70 + 30 * math.cos(q), by - 90, bx + 70 + 80 * math.cos(q), by - 120, bx + 70 + 90 * math.cos(q), by - 70 - 40 * math.sin(q)), c.set_source_rgb(*INK), c.set_line_width(24), c.stroke_preserve(), c.set_source_rgb(*rgb('4E9A6A')), c.set_line_width(11), c.stroke()) for q in (.4, 1.2, 2.0, 2.8)]; rr(c, bx - 130, by - 90, 90, 90, 12); fill_stroke(c, PAPER, 11); rr(c, bx - 190, by - 30, 380, 220, 12); fill_stroke(c, rgb('D9A86A'), 15); [(c.new_path(), c.arc(bx + q * 192, by + 70, 36, 0, 2 * math.pi), fill_stroke(c, SKL, 11)) for q in (-1, 1)]
    vignette(c, .2)
def s_center(c, t, u, d):
    """The new job. She sits very straight."""
    k = 'l6' if t >= S0('l6') - .1 else None; center5(c, t, lambda c: linda5(c, 960, 480, 180, t, look=(0, 0), talk=talk('l6', t), blink=1 if (t % 3.1) < .12 else 0, mood='soft', job='new'), z=cam(u, d, 1.0, 1.24), x=960, y=520); vignette(c, .3)
def s_cards(c, t, u, d):
    """The wall behind her desk. Everybody she has talked to has stayed on the line."""
    c.set_source_rgb(*rgb('B98A5E')); c.paint(); R = random.Random(3); [line(c, [(a, b), (a + 8, b + 3)], 4, rgb('9A6E46'), .6) for a, b in [(R.uniform(0, W), R.uniform(0, H)) for _ in range(500)]]
    with Look(c, 960, 500, cam(u, d, 1.08, 1.0)), light_('day5'):
        C_ = ((330, 270, -.06, 'THANK YOU', 'FFF6E9'), (770, 220, .04, 'DEAR LINDA', 'FFE28A'), (1230, 270, -.03, 'IT\'S A GIRL!', 'FFC0CC'), (1620, 330, .06, 'THANKS!!', 'BFE6F6'), (430, 620, .05, 'YOU STAYED', 'BFE8C8'), (1500, 700, -.05, 'I\'M OK NOW', 'FFF6E9'))
        for i, (x, y, r, w, col) in enumerate(C_):
            k = pop(u, .05 + .12 * i, .18)
            if k > .02: c.save(); c.translate(x, y); c.rotate(r); c.scale(k, k); c.rectangle(-190, -120, 380, 240); fillc(c, INK, .2); c.rectangle(-196, -130, 380, 240); fill_stroke(c, rgb(col), 12); text(c, w, -6, 10, 66, rgb('2B3A8C'), 'Schoolbell', stroke=2, stroke_col=rgb('2B3A8C')); c.new_path(); c.arc(-6, -118, 17, 0, 2 * math.pi); fill_stroke(c, rgb('E8354A'), 8); c.restore()
        photo5(c, 960, 600, 400, 300, lambda c: (c.save(), c.scale(.42, .42), c.translate(-960, -620), wide5(c, t, 'rise5', 560, 760, 900, lamp=1, free=(200, 1700), front=lambda c: (him5(c, 1080, 920, 330, 0, mood='happy', hands=((-.22, -.2), (.22, -.2))), [coysit5(c, x, 920, s, i, 0, 0, -1) for i, x, s in ((0, 1300, 220), (1, 1450, 210), (2, 1560, 210))])), c.restore()), -.02, 'NUMBER ONE', pop(u, .45, .22), .08)
    vignette(c, .35)
def s_package(c, t, u, d):
    """A small box with a very old button."""
    t0 = t - u; op = ease((u - 1.0) / .3); b = A('n6f', 9) - t0; k = ease((u - 1.2) / .6); c.set_source_rgb(*rgb('E8A95E')); c.paint(); glow(c, 960, 420, 1100, rgb('FFE9B0'), .7)
    with light_('day5'), Look(c, 960, 520, cam(u, d, 1.0, 1.08)):
        rr(c, 560, 560, 800, 460, 20); fill_stroke(c, rgb('C98A52'), 20); c.rectangle(900, 570, 120, 440); fillc(c, 'E8C08A'); note_(c, 1180, 860, 300, ['FROM LINDA'], .05, 'FFF6D8', .15, True)
        if op > .02: poly(c, [(560, 565), (400, 565 - 150 * op), (880, 565 - 190 * op), (960, 565)]); fill_stroke(c, rgb('D9A06A'), 16); poly(c, [(1360, 565), (1520, 565 - 150 * op), (1040, 565 - 190 * op), (960, 565)]); fill_stroke(c, rgb('D9A06A'), 16)
        else: line(c, [(560, 565), (1360, 565)], 18, INK)
        if k > .02:
            y = lerp(640, 330, out_back(k, 1.3)); glow(c, 960, y, 560, (1, .98, .8), .9 * k); c.save(); c.translate(960, y); c.rotate(.12 * math.sin(u * 2.2)); key5(c, 0, 0, 330 * lerp(.6, 1, k), '1', 0, .35 + .4 * ease((u - b) / .3)); c.restore(); [starflash(c, 960 + 290 * math.cos(q), y + 210 * math.sin(q), 44 * abs(math.sin(t * 3 + q)), .9) for q in (.3, 1.7, 3.0, 4.4, 5.4)]
            if u < 1.9: rr(c, 575, 575, 770, 120, 6); fillc(c, 'C98A52')
    vignette(c, .3, (.4, .2, .05))
def s_call(c, t, u, d):
    """Before every trip. More water than seats, a map on paper, and the 1 on a string at the mirror."""
    desert5(c, t, 'day5', hz=600, plants=.5, sun=(300, 180, 80), free=(100, 1800)); road5(c, t, 0, 'day5', 0, 790, 170)
    with light_('day5'), Look(c, 960, 620, cam(u, d, 1.0, 1.06)):
        car5(c, 1230, 930, 900, t); [jug5(c, x, y, 130) for x, y in ((1130, 588), (1230, 588), (1330, 590))]; line(c, [(1080, 590), (1390, 590)], 14, INK); him5(c, 560, 955, 420, t, mood='happy', look=(.2, 0), hands=((-.16, -.14), (.24, .02)), talk=.4 * abs(math.sin(t * 8)) * (u < d - .3)); hx, hy = 560 - 78, 955 - 330; rr(c, hx - 20, hy - 70, 44, 90, 10); fill_stroke(c, rgb('2B3150'), 9); c.save(); c.translate(690, 700); c.rotate(-.06); c.rectangle(-90, -70, 190, 140); fill_stroke(c, PAPER, 11); line(c, [(-70, 40), (-20, -20), (30, 10), (80, -45)], 9, rgb('2B6CE8')); [line(c, [(q, -68), (q, 68)], 4, rgb('B8C0D4')) for q in (-30, 35)]; c.new_path(); c.arc(80, -45, 12, 0, 2 * math.pi); fillc(c, EMBER); c.restore()
    vignette(c, .25)
def s_plan(c, t, u, d):
    """Where, and when he is back. On paper, in her kitchen."""
    t0 = t - u; paperbg5(c, 'B98A6A', 3)
    with light_('day5'), Look(c, 960, 500, cam(u, d, 1.0, 1.06)):
        c.save(); c.translate(960, 470); c.rotate(-.02); c.rectangle(-560, -380, 1120, 800); fill_stroke(c, PAPER, 16); c.restore(); text(c, 'TRIP', 960, 215, 110, rgb('C22E48'), 'Schoolbell', stroke=3, stroke_col=rgb('C22E48')); ik = rgb('2B3A8C')
        for w, v, y, a in (('WHERE:', 'BIG ROCK', 400, A('n6g', 10)), ('BACK:', 'SUNDAY, 6 PM', 580, A('n6g', 14))):
            k = clamp((t - a) / .7); text(c, w, 480, y, 84, INK, 'Schoolbell', align='l', stroke=2.5, stroke_col=INK); n = int(len(v) * k + .5); (text(c, v[:n], 760, y, 92, ik, 'Schoolbell', align='l', stroke=3, stroke_col=ik) if n else None); line(c, [(750, y + 24), (1420, y + 20)], 5, rgb('B8C0D4'))
        k = ease((t - A('n6g', 16)) / .3); (heart5(c, 1390, 740, 44 * k) if k > .1 else None)
    vignette(c, .35)
def s_last(c, t, u, d):
    """Sunday. 5:59. 6:00. 6:01. She takes the phone."""
    t0 = t - u; a, b = A('n6g', 21) - t0, A('n6g', 25) - t0 - .15; k = ease((u - b) / .35); hm = '5:59' if u < a else ('6:00' if u < b - .3 else '6:01'); grad(c, 0, 0, 0, H, ((0, '46387E'), (.7, 'F08A72'), (1, 'FFC890'))); c.rectangle(0, 0, W, H); c.fill(); glow(c, 960, 500, 1000, rgb('FFD98A'), .4)
    with Look(c, 960, 520, cam(u, d, 1.0, 1.16)), light_('day5'):
        c.rectangle(1180, 130, 560, 460); g = cairo.LinearGradient(0, 130, 0, 590); [g.add_color_stop_rgb(p, *rgb(q)) for p, q in ((0, '6E4AA0'), (1, 'FFB07A'))]; c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(20); c.stroke(); line(c, [(1460, 130), (1460, 590)], 14, INK); sun3(c, 1330, 560, 60) if False else None
        rr(c, 230, 190, 480, 220, 30); fill_stroke(c, rgb('23263F'), 18); text(c, hm, 470, 345, 160, SUN if u < b - .3 else rgb('FF6A5A'))
        linda5(c, 960, 480, 180, t, look=(-.9, -.4) if u < b else (0, 0), mood='soft', headset=False, blink=1 if 1.2 < u < 1.33 else 0); 
        if k > .02: handset5(c, lerp(1290, 1165, k), lerp(900, 510, k), 280, .16, 1, 'C22E48'); limb5(c, [(1100, 780), (1330, 760), (lerp(1290, 1185, k), lerp(900, 530, k))], 74, PUR)
        c.rectangle(-60, 900, W + 120, 300); fill_stroke(c, rgb('8A5A5E'), 16); note_(c, 560, 850, 300, ['BACK: SUNDAY', '6 PM'], -.05, 'FFF6D8', .12, False)
    vignette(c, .35)

# ---------------- after the end ----------------
TAGX = ((640, 960, 330, 1), (1420, 960, 310, -1), (1010, 985, 320, -1))
def boothtag(c, t, u, d, z=1.0, ring=0.0, hand='hook', X=TAGX, howl=(0, 0, 0), front=None, cx=960, cy=640):
    with Look(c, cx, cy, z):
        desert5(c, t, 'open5', hz=620, moon=(1530, 190, 86, .97), free=(200, 1800), trees=((250, 770, 300, 3), (1720, 750, 260, 5)))
        with light_('open5'):
            booth5(c, 1010, 960, 800, t, 1, None, ring=ring, hand=hand, ribbon=RB); [coysit5(c, x, y, s, i, t, howl[i], f, wag=.5) for i, (x, y, s, f) in enumerate(X)]; (front(c) if front else None)
def s_tagring(c, t, u, d):
    """Night. The phone rings. He is not there. They are."""
    g = ringing(t); a, q, _ = RINGS[9]; boothtag(c, t, u, d, cam(u, d, 1.0, 1.06), g); rings5(c, 900, 470, t, [(a, a + q)], v=900, r0=60); ringword5(c, 960, 170, 150, t - a, q, rot=-.04); vignette(c, .45)
def s_tagtalk(c, t, u, d):
    """The smallest one has picked up."""
    m = talk('t1', t); k = ease(u / .3)
    with Look(c, 960, 520, cam(u, d, 1.0, 1.08)):
        back5(c, t, 'open5', 1, posts=(150, 1800), rail=790, moon=(1560, 170, 60, .97))
        with light_('open5', .95):
            phone5(c, 430, 380, 700, t, 'off', detail=2, ribbon=None); shy = 800; coyfront5(c, 1430, 1010, 830, 0, t, look=(-.9, .2), tilt=-.08); coyfront5(c, 1760, 1080, 800, 1, t, look=(-1, .1), tilt=-.05); coyfront5(c, 1080, 1120, 860, 2, t, look=(-.4, .3), tilt=.20 + .03 * math.sin(t * 3), smile=.6); cord5(c, bezl([(320, 524), (420, 800), (640, 890), (900, 800)]), 16, RB, t); handset5(c, 905, 640 - 8 * m, 330, -.34, 1)
        if m > .02: [(c.new_path(), c.arc(880, 430, 60 + 40 * j + 30 * ((t * 2) % 1), -1.0, .7), c.set_source_rgba(*SAY['robot'], .8 * m), c.set_line_width(11), c.stroke()) for j in range(2)]
    vignette(c, .45)
def s_taghowl(c, t, u, d):
    """One howls low, one howls high. They have listened for four nights."""
    lo = max(wsine(t, T_TA, .50, .08), wsine(t, T_T1 - .35, .9, .08) if False else 0, ease((t - T_TA) / .1) * (1 - ease((t - T_T1 - .55) / .1))); hi = ease((t - T_TB) / .1) * (1 - ease((t - T_T1 - .55) / .1)); g = ease((t - T_T1) / .1); boothtag(c, t, u, d, cam(u, d, 1.12, 1.18), 0, 'hang', howl=(lo, hi, 0), cy=700); x, y = 890, 505
    with Look(c, 960, 700, cam(u, d, 1.12, 1.18)):
        if lo > .02: note5(c, [(730, 690), (x, y)], t, 4, YEL, lo, 24, 12)
        if hi > .02: note5(c, [(1330, 690), (x, y)], t, 11, BLU, hi, 22, 11)
        if g > .02: glow(c, x, y, 260, GRN, .8 * g); words5(c, '1', x, y - 10, 170 * (1 + .05 * math.sin(t * 9)), pop(t, T_T1, .16, 2.4), mix(GRN, (1, 1, 1), .5))
    vignette(c, .45)
def s_end(c, t, u, d):
    """Please hold. They hold. Then the camera stands still."""
    k = ease(u / 1.6); sw = math.sin(t * 3.1) * (1 - .6 * k); h = S0('t3') - (t - u)
    with Look(c, 960, 620, lerp(1.10, 1.0, k)):
        desert5(c, t, 'open5', hz=620, moon=(960, 170, 86, .97), free=(200, 1800), tw=1.0)
        with light_('open5'):
            booth5(c, 960, 930, 620, t, 1, None, hand='hang', ribbon=RB); glow(c, 960, 900, 700, rgb('FFD98A'), .14)
            for i, x, s, dy in ((0, 560, 330, 10), (1, 1370, 310, 10), (2, 1190, 320, 40)): coyfront5(c, x, 945 + dy, s, i, t, tilt=.14 * sw, blink=1 if u < h or (u - h) > .4 and i != 2 else 0, smile=1.0, look=(0, 0))
    notes5(c, t, 830, 560, 5, 420, a=.9); vignette(c, .45)

SHOTS_C = [(CS[4], cardshot(4)), (S0('n4a') - .08, s_day4), (A('n4a', 7) - .10, s_dizzy), (A('n4a', 19) - .12, s_shade), (A('n4a', 33) - .15, s_toduck), (S0('n4b') - .10, s_ring4), (S0('m4a') - .15, s_final), (S0('n4c') - .06, s_final2), (S0('m4b') - .10, s_press4), (S0('n4d') - .08, s_hum), (S0('m4c') - .08, s_sorry4), (S0('n4e') - .08, s_duck), (S0('m4d') - .10, s_sorry5), (S0('n4f') - .10, s_mouth), (S0('n4g') - .12, s_everynight), (HOWLS[3][0] - .15, s_answer4), (S0('n4h') - .12, s_hills), (A('n4h', 10) - .12, s_bars), (S0('n4i') - .12, s_dontstop),
           (T_LONG - .05, s_long), (T_LONG + 1.0, s_ears4), (T_LONG + 1.75, s_face4), (T_JOIN - .06, s_join), (T_ONE - .18, s_one1), (T_WEND + .75, s_hush), (HOLD[0] - .02, s_joy), (S0('m4f') - .08, s_bignumber), (S0('n4j') - .12, s_911line), (S0('n4k') - .12, s_music), (S0('n4l') - .15, s_cold), (A('n4l', 9) - .10, s_stuff), (S0('n4m') - .12, s_queue), (A('n4m', 13) - .12, s_dontline), (S0('m4g') - .15, s_number1), (S0('n4n') - .10, s_theone),
           (S0('l1') - .35, s_linda), (S0('n5a') - .10, s_voice), (A('n5a', 10) - .12, s_hundred), (S0('n5b') - .30, s_stunned), (A('n5b', 8) - .25, s_finger), (S0('l2') - .15, s_where), (S0('n5c') - .10, s_tell), (S0('l3') - .12, s_years), (A('l3', 9) - .15, s_favorite), (S0('n5d') - .10, s_never2), (S0('n5e') - .12, s_sheriff), (S0('l4') - .12, s_stay), (S0('n5f') - .12, s_reads), (S0('l5') - .45, s_them), (A('l5', 3) - .15, s_good), (S0('n5g') - .12, s_hangsup),
           (S0('p1') - .30, s_sir), (S0('n6a') - .12, s_sawcar), (A('n6a', 10) - .12, s_hoodup), (S0('n6b') - .10, s_stillwater), (A('n6b', 13) - .15, s_waited), (S0('n6c') - .12, s_short), (S0('p2') - .12, s_gas), (S0('n6d') - .15, s_quit), (A('n6d', 7) - .10, s_center), (S0('n6e') - .10, s_cards), (S0('n6f') - .12, s_package), (S0('n6g') - .12, s_call), (A('n6g', 7) - .10, s_plan), (A('n6g', 18) - .20, s_last),
           (RINGS[9][0] - .15, s_tagring), (S0('t1') - .35, s_tagtalk), (T_TA - .06, s_taghowl), (S0('t2') - .12, s_end)]
