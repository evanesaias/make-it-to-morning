"""Long 9, part 4: night four. The toad, the line that everybody sang wrong, and the longest hopscotch in the world."""
from L9_c import *
OC['grey9'] = dict(sky=('64708A', '8E9AB0', 'B6BECC', 'D8D8D4'), sea=('AAB6C0', '70869A', '465A72', '2C3C54'), crest='F2F6FA', k=.93, tint='3A4458', st=0, floor='8A9A80', corn='B0A070', corn2='948860', hill=('7E8E88', '62747A', '4C5C68'), road='6A6A78')
T9 = 'black9'

# ---------------- helpers ----------------
def holes9(c, a, holes): night(c, a, holes, (.030, .020, .085))
def shine9(c, x, y, r, a=1.0, col='C9D8FF'): screen(c, x, y, r, col, .46 * a); screen(c, x, y, r * .42, 'F4F6FF', .40 * a)
def moonhero9(c, x, y, s, on=1.0, **k):
    """He is the light."""
    q = hero(c, x, y, s, halo=on > .3, **k); shine9(c, q['head'][0], q['head'][1], s * 1.9, on); return q
def flash_(c, x, y, r, a, col='FFFFFF'): screen(c, x, y, r, col, a)
def lights9(c, t, P, r=70, col='FFC46A'): [(screen(c, x, y, r, col, .55 * flick(t + i)), screen(c, x, y, r * .3, 'FFF3C4', .7)) for i, (x, y) in enumerate(P)]

# ---------------- eight roofs ----------------
def card4(c, t, u, d):
    def lamp_(i): return lambda c, x, y, k: ([folk9(c, x + (3.4 * j - 8) * k, y + (j % 3) * 1.6 * k, 9 * k, i * 5 + j, t, T9) for j in range(5)], screen(c, x, y - 4 * k, 46 * k, 'FFB04A', .85 * flick(t + i * 1.7)), screen(c, x, y - 4 * k, 12 * k, 'FFF3C4', .95))
    card9(c, 4, t, u, d, T9, A('n4a', 2) - .1, extra=[(i, x + 23, y + 23, TOPB, lamp_(i)) for i, (x, y, n) in enumerate(SQ)])
def halftoad9(c, x, y, s, rot, t, wave=0.0, sub=.24, foam=.6):
    """The toad in the water: everything below his waist is under it. (x, y): where the waterline meets him."""
    c.save(); c.rectangle(x - s, y - 1.4 * s, 2 * s, 1.4 * s); c.clip(); toad9(c, x, y + sub * s, s, rot, t, base=False, wave=wave); c.restore(); [curve(c, f'M{x - s * (.36 + .10 * i):.1f} {y + s * .03 * i:.1f} C{x - s * .15:.1f} {y - s * .025 + s * .03 * i:.1f} {x + s * .15:.1f} {y - s * .025 + s * .03 * i:.1f} {x + s * (.38 + .10 * i):.1f} {y + s * .03 * i:.1f}', max(1.5, s * .016), 'FFD9B0', foam * (1 - .4 * i), k=1) for i in range(2)]
def e_foot(c, t, u, d):
    """One foot. That is all that is left."""
    z, w = 430, 690 + 7 * math.sin(t * 1.9)
    with light_(T9, .76), Look(c, eas(u, d, 940, 980), 560, eas(u, d, 1.02, 1.10), box=(0, 0, W, H)):
        farview9(c, t, T9, eye=(20, -24, 42), to=(-200, 260, 26), level=lev9(t), church=False, hz=250); c.save(); c.rectangle(-60, -60, W + 120, z + 64); c.clip(); hero(c, 520, z + 4, 1250, look=(0, 0)); birdie9(c, 1060, z + 4, 1080, t, feet=((-.09, 0), (.09, 0))); c.restore()
        c.save(); c.rectangle(-60, -60, W + 120, z + 64); c.clip(); [(rr(c, x, z - 700, 104, 720, 12), fs(c, 'FBF7EF', 14), rr(c, x - 8, z - 60, 120, 70, 12), fs(c, '4A3A44', 14)) for x in (1420, 1600, 1790)]; rr(c, 1350, -400, 760, 470, 120); fs(c, 'FBF7EF', 14); c.restore()
        rr(c, -60, z, W + 120, 74, 8); fs(c, 'DCCFB8', 12); c.rectangle(-60, z + 74, W + 120, 700); fs(c, 'B5614C', 12); [line(c, [(-60, z + 74 + 62 * r), (W + 60, z + 74 + 62 * r)], 5, inkk(), .3) for r in range(1, 8)]; [line(c, [(q * 150 + (75 if r % 2 else 0), z + 74 + 62 * r), (q * 150 + (75 if r % 2 else 0), z + 136 + 62 * r)], 5, inkk(), .24) for r in range(8) for q in range(14)]
        sea9(c, t, T9, w, 9); k = popt(t, A('n4a', 7) - .1, .22); x = 1250
        if k > .02: [(line(c, P, w_, q_)) for w_, q_ in ((26, INK), (11, SUN)) for P in ([(x, z + 26), (x, w - 12)], [(x - 34, z + 20), (x + 34, z + 20)], [(x - 34, w - 10), (x + 34, w - 10)])]; label9(c, '1 FOOT', x + 190, (z + w) / 2 + 4, 78, k, SUN)
    vignette(c, .42)
def greyroof9(c, t, **k): hallroof9(c, t, 'grey9', far=lambda c: farview9(c, t, 'grey9', eye=(20, -24, 42), to=(-200, 260, 26), level=33, church=False, hz=470), **k)
def e_ask(c, t, u, d):
    """The whole day. The same question. The wrong man."""
    q = A('n4b', 9) - .1; sh = ease((t - q) / .3)
    with light_('grey9'), Look(c, 960, 560, eas(u, d, 1.04, 1.14), box=(0, 0, W, H)):
        greyroof9(c, t); [zed(c, x, 800 + 9 * (i % 2), 330, PEOPLE9[(i * 6 + 1) % 48], t, 0.0, look=((960 - x) / 700, .1), mood='sorry' if i % 2 else None, seed=i, talk=.6 * abs(math.sin(t * 8 + i)) if t < q else 0, face=1 if x < 960 else -1) for i, x in enumerate((210, 380, 560, 1370, 1540, 1710))]
        todd9(c, 960, 930, 600, t, hat='mayor', mood='uhoh', look=(math.sin(t * 3.1) if t < q else 0, .1), hands=((-.26, .02 - .04 * sh), (.26, .02 - .04 * sh)) if t > q else ((-.10, .10), (.10, .10))); hero(c, 640, 940, 390, look=(.8, -.4), mood='calm'); birdie9(c, 1290, 940, 310, t, facing=-1, look=(-.8, -.4))
        for i, (x, y, s) in enumerate(((300, 330, 1), (560, 230, 1.2), (1390, 250, 1.15), (1650, 350, 1))):
            k = popt(t, t - u + .25 + .42 * i, .22, 2) * (1 - ease((t - q) / .2))
            if k > .02:
                with At(c, x, y, k * s, .06 * math.sin(t * 3 + i)): rr(c, -70, -62, 140, 118, 44); fill_stroke(c, PAPER, 11, INK); poly(c, [(-16, 50), (18 if x > 960 else -2, 96), (26, 50)]); fill_stroke(c, PAPER, 9, INK); rr(c, -62, -54, 124, 102, 38); fillc(c, PAPER); text(c, '?', 0, 34, 104, INK)
    vignette(c, .3)
def bowl9(c, x, y, r, col): sv_ = 'M-1.12 .02 C-1.20 -.90 -.62 -1.26 0 -1.24 C.62 -1.26 1.20 -.90 1.12 .02 C.74 -.22 -.74 -.22 -1.12 .02 Z'; c.save(); c.translate(x, y); c.scale(r, r); sv(c, sv_); fs(c, col, .105); [line(c, [(-.7 + .35 * i, -.9 + .1 * abs(i - 2)), (-.78 + .39 * i, -.20)], .03, inkk(), .3) for i in range(5)]; c.restore()
def e_barber(c, t, u, d):
    """Everybody got the same one."""
    with light_('grey9'), Look(c, 960, 560, eas(u, d, 1.10, 1.18), box=(0, 0, W, H)):
        greyroof9(c, t); sn = .3 * abs(math.sin(t * 14))
        for i, x in enumerate((230, 470, 710)): zed(c, x, 930, (430, 470, 440)[i], PEOPLE9[(7, 24, 38)[i]], t, 0.0, look=(0, 0), mood=(None, 'sorry', 'happy')[i], seed=i, blink=bl(t, i)); p = PEOPLE9[(7, 24, 38)[i]]; S = (430, 470, 440)[i] * p.h; r = (.185 if p.kid else .138) * S; hy = 930 - S * ((.60 + .185 * 1.02) if p.kid else (.70 + .138 * 1.12)); bowl9(c, x, hy, r * 1.06, ('7A4A2E', 'D9A05C', '3A2A30')[i])
        cow9(c, 1080, 940, 470, t, look=(.0, .1), blink=bl(t, 2)); hx, hy = 1080 + 470 * .56, 940 - 470 * .80; bowl9(c, hx, hy - 6, 470 * .185 * .84, 'D9A05C'); todd9(c, 1620, 940, 560, t, hat='barber', facing=-1, mood='happy', look=(-.8, .0), hands=((-.24, -.06), (.14, .14))); sx, sy = 1620 - 560 * .24, 940 - 560 * .62
        for s in (-1, 1):
            with At(c, sx - 12, sy, 1, s * sn - 1.3): line(c, [(0, 0), (0, -120)], 17, INK); line(c, [(0, 0), (0, -120)], 8, rgb('DDE6F2')); disc(c, s * 14, 26, 17); c.set_source_rgb(*rgb('D9434A')); c.set_line_width(9); c.stroke()
    vignette(c, .3)

# ---------------- the toad ----------------
def corner9(c, x, z=560, w=1100):
    """The corner of a brick house, up to its roof in water."""
    ink = inkk(); rr(c, x - 24, z - 40, w, 62, 6); fs(c, 'DCCFB8', 11); c.rectangle(x, z + 20, w, 700); fs(c, 'B5614C', 11); [line(c, [(x, z + 20 + 40 * r), (x + w, z + 20 + 40 * r)], 4, ink, .28) for r in range(1, 16)]; [line(c, [(x + q * 92 + (46 if r % 2 else 0), z + 20 + 40 * r), (x + q * 92 + (46 if r % 2 else 0), z + 60 + 40 * r)], 4, ink, .22) for r in range(16) for q in range(12)]
def e_corner(c, t, u, d):
    """Something big comes around the corner. It has eyes."""
    b = ease((u - 2.0) / .35); x = lerp(1560, 760, ease(u / (d * 1.02)) ** .9); y = 900 + 9 * math.sin(t * 1.8); r = .06 * math.sin(t * 1.3)
    with light_(T9, .60 + .16 * b), Look(c, eas(u, d, 1000, 930), 560, eas(u, d, 1.04, 1.12), box=(0, 0, W, H)):
        farview9(c, t, T9, eye=(-60, -90, 40), to=(60, 200, 30), level=lev9(t), church=False, hz=520); sea9(c, t, T9, 640, 7); toad9(c, x, y, 640, r, t, base=False, wave=.25 * math.sin(t * 1.8)); sea9(c, t + 2, T9, 800, 8); corner9(c, 1130); sea9(c, t + 4, T9, 940, 9)
        hx, hy = x - 640 * .5 * math.sin(r) * 0, y - 640 * .90
    holes9(c, .80 * (1 - .72 * b), [(960 + (x - lerp(1000, 930, ease(u / d))) * 1.08, 420, 260 + 900 * b, .9)] if b > .02 else [])
    if b < .9 and x < 1190:      # only the eyes
        Lx = eas(u, d, 1000, 930); z = eas(u, d, 1.04, 1.12); [(disc(c, 960 + (x + k * 640 * .19 * math.cos(r) - Lx) * z, 540 + (y - 640 * .91 - 560) * z, 25), fillc(c, 'FFF6D8', .95 * (1 - b)), disc(c, 960 + (x + k * 640 * .19 - Lx) * z + 5, 540 + (y - 640 * .905 - 560) * z, 11), fillc(c, INK, 1 - b)) for k in (-1, 1)]
    [beam9(c, bx, 1120, 960 + (x - 950) * 1.08, 460, .40 * popt(u, 2.0 + o, .12, 1), .10, 1200) for bx, o in ((120, 0), (560, .15))]; vignette(c, .5)
def e_waving(c, t, u, d):
    q = A('n4d', 1) - .05; w = A('n4d', 7) - .1; hol = popt(t, q, .2) * (1 - ease((t - A('n4d', 4)) / .2)); z = ease((t - w) / .5); x, y = 900 - 26 * u, 980 + 12 * math.sin(t * 1.8); r = .10 * math.sin(t * 1.5); wv = .42 * math.sin(t * 3.0)
    with light_(T9, .82), Look(c, lerp(960, 1080, z), lerp(560, 420, z), lerp(1.03, 1.42, z), box=(0, 0, W, H)):
        farview9(c, t, T9, eye=(-60, -90, 40), to=(60, 200, 30), level=lev9(t), church=False, hz=520); sea9(c, t, T9, 660, 7); toad9(c, x, y, 780, r, t, base=False, wave=wv)
        if hol > .02:      # nothing in there
            with At(c, x, y, 780, r): sv(c, 'M-.19 -.46 C-.27 -.34 -.27 -.17 -.15 -.14 C-.05 -.12 .05 -.12 .15 -.14 C.27 -.17 .27 -.34 .19 -.46 Z'); c.set_source_rgba(.05, .04, .12, .82 * min(1, hol)); c.fill_preserve(); c.set_source_rgb(*rgb('FFF6D8')); c.set_line_width(.012); c.set_dash([.03, .022]); c.stroke(); c.set_dash([]); trout9(c, .02 * math.sin(t * 2), -.29, .26, t) if False else None
            label9(c, 'HOLLOW', x - 470, y - 420, 80, hol, SUN)
        sea9(c, t + 3, T9, 800, 9); [curve(c, f'M{x + 780 * .62 + 40 * i:.1f} {y - 780 * (.98 - .02 * i):.1f} C{x + 780 * .66 + 46 * i:.1f} {y - 780 * .90:.1f} {x + 780 * .66 + 46 * i:.1f} {y - 780 * .82:.1f} {x + 780 * .62 + 40 * i:.1f} {y - 780 * .74:.1f}', 11, 'FFE79A', z * (.5 + .5 * math.sin(t * 6 - i)), k=1) for i in range(2)]
    [beam9(c, bx, 1120, 940, 480, .26, .13, 1200) for bx in (100, 620)]; vignette(c, .45)
def e_cheer(c, t, u, d):
    """The town knows this one."""
    b = (t - S0('k4') - SINGLEAD) / BEAT; h = hopk(b % 1 * .999); m = .8 * abs(math.sin(t * 8)) if t < S1('k4') else .2
    with light_(T9, .80), Look(c, 960, 560, eas(u, d, 1.04, 1.12), box=(0, 0, W, H)):
        nightroof9(c, t, church=False, tod=T9); crowdline9(c, t, [70 + 128 * i for i in range(15)], 800, 330, 4, T9, mood='happy', arms='up', up=lambda i: .07 * hopk((b + .15 * (i % 3)) % 1 * .999))
        lights9(c, t, ((330, 560), (1000, 540), (1640, 570)), 260); mabel9(c, 470, 940, 300, t, up=.10 * h, mood='laugh', hands=((-.2, -.26), (.2, -.26))); mabel9(c, 1330, 940, 280, t, kid=2, up=.10 * h, mood='laugh', hands=((-.2, -.26), (.2, -.26))); hero(c, 720, 940 - 34 * h, 410, mood='laugh', talk=m, hands=((-.22, -.24), (.22, -.24))); todd9(c, 1040, 940, 600, t, up=.05 * h, hat='mayor', hatup=.9 * h, mood='laugh', talk=m, hands=((-.26, -.20), (.24, -.34))); birdie9(c, 1600, 940, 330, t, mood='worry', look=(-.8, 0)); cow9(c, 170, 960, 370, t, look=(.6, 0))
    vignette(c, .4)
def e_follow(c, t, u, d):
    k = popt(t, S0('t4') - .02, .2, 1.8)
    with light_(T9, .82), Look(c, 960, 560, eas(u, d, 1.0, 1.06), box=(0, 0, W, H)):
        farview9(c, t, T9, eye=(20, -80, 40), to=(-200, 60, 26), level=lev9(t), church=False, hz=470); sea9(c, t, T9, 660, 7); y = 830 + 9 * math.sin(t * 1.8); tank9(c, 1160, y, 900, t, .02 * math.sin(t * 1.5), lambda c: (cow9(c, .20, .34, .56, t, face=-1, look=(-.6, 0)), birdie9(c, .34, .24, .34, t, vest=True, mood='worry', look=(-.6, 0)), mabel9(c, -.36, .24, .30, t, vest=True, mood='laugh', look=(-.7, 0)), todd9(c, -.14, .22, .80, t, hat='fire', facing=-1, lean=-.12, mood='happy', talk=talk('t4', t), look=(-.8, -.1), hands=((-.26, -.10), (.16, .12)))), label=True); sea9(c, t + 3, T9, 1000, 9)
        bubble9(c, 520, 300, 700, 132, 'FOLLOW THAT TOAD!', 66, k=k, tail=(330, 70), rot=-.03)
    vignette(c, .4)
def convoy9(c, t, xs, y, s, first=0):
    """Tanks full of people, one behind the other."""
    for i, x in enumerate(xs):
        yy = y + 9 * math.sin(t * 1.7 + i * 1.3); tank9(c, x, yy, s, t, .016 * math.sin(t * 1.4 + i), lambda c, i=i: [folk9(c, -.36 + .145 * j, .20 + .02 * (j % 2), .50, first + i * 6 + j, t, T9, vest=j % 2 == 0, mood='happy' if j % 3 else None) for j in range(6)]); a = .3 * math.sin(t * 3.4 + i); paddle9(c, x + .50 * s, yy, s * .6, -.3 - a); screen(c, x - .30 * s, yy - .30 * s, s * .5, 'FFC46A', .45 * flick(t + i))
def e_tanks(c, t, u, d):
    """The whole town, behind a toad."""
    x = lerp(-120, 220, ease(u / d))
    with light_(T9, .80), Look(c, 960 - 0 * x, 560, eas(u, d, 1.10, 1.02), box=(0, 0, W, H)):
        farview9(c, t, T9, eye=(60 - 8 * u, -100, 42), to=(-160, 100, 26), level=lev9(t), church=False, hz=430); sea9(c, t, T9, 560, 6); convoy9(c, t, (1240 - x * .6, 1700 - x * .6), 610, 380, 20); sea9(c, t + 1, T9, 690, 7); convoy9(c, t, (980 - x, 1590 - x), 800, 540, 2); toad9(c, 330 - x * .5, 1050 + 10 * math.sin(t * 1.8), 600, .08 * math.sin(t * 1.5), t, base=False, wave=.35 * math.sin(t * 3)); sea9(c, t + 3, T9, 920, 9)
    vignette(c, .45)
def e_knows(c, t, u, d):
    """From above: a string of lights that follows something in the dark."""
    with light_(T9, .74):
        cam = mixcam(((-20, -400, 215), (-128, -112, 34), 44), ((-120, -400, 190), (-214, -130, 34), 44), ease(u / d)); s0 = -200 - 20 * u; path = lambda q: (s0 + 26 * q, -118 - 46 * math.sin((s0 + 26 * q) / 105)); ex = [(None, path(0)[0], path(0)[1], lev9(t), lambda c, x, y, k: (shine9(c, x, y - 4 * k, 26 * k, .5, 'FFE9A8'), halftoad9(c, x, y, 13 * k, .1 * math.sin(t * 1.5), t, .35 * math.sin(t * 3))))] + [(None, path(1.3 + .92 * i)[0], path(1.3 + .92 * i)[1], lev9(t), lambda c, x, y, k, i=i: (tank9(c, x, y - 2 * k, 13 * k, t, 0, lambda c: [folk9(c, -.32 + .2 * j, .18, .5, i * 4 + j, t, T9) for j in range(4)]), screen(c, x, y - 7 * k, 20 * k, 'FFB84A', .75 * flick(t + i)), screen(c, x, y - 7 * k, 6 * k, 'FFF3C4', .9))) for i in range(8)]
        town9(c, cam, lev9(t), T9, t, church=False, extras=ex, ripple=.4)
    vignette(c, .5)
def e_edge(c, t, u, d):
    """Where it is going."""
    q = A('n4e', 26) - .15; k = ease(u / d)
    def on(c):
        x = lerp(800, 905, k); y = lerp(905, 760, k); convoy9(c, t, (lerp(560, 760, k),), lerp(1040, 880, k), lerp(330, 210, k), 5); halftoad9(c, x + 60, y - 20, lerp(260, 175, k), .1 * math.sin(t * 1.5), t, .35 * math.sin(t * 3))
    with light_(T9, .82), Look(c, 950, lerp(640, 610, k), lerp(1.0, 1.32, k), box=(0, 0, W, H)): gap9(c, t, T9, 1, 1, 1, extra=on)
    r = popt(t, q, .25)
    if r > .02: label9(c, 'THE EDGE', 960, 236, 90, r, EMBER)
    vignette(c, .5)

# ---------------- the line ----------------
def boat9(c, t, him=None, bird=None, mab=None, cam=(960, 560, 1.0), warm=.5, level=True, roar=0.0, hand=None):
    """The three of them side by side in the tank, from the front, with a lantern."""
    with light_(T9, .80), Look(c, *cam, box=(0, 0, W, H)):
        farview9(c, t, T9, eye=(-40, -100, 40), to=(120, 120, 28), level=lev9(t), church=False, hz=420); sea9(c, t, T9, 520, 6); convoy9(c, t, (260, 1700), 560, 330, 9); sea9(c, t + 2, T9, 640, 7)
        if roar > .01: screen(c, 40, 470, 420, 'DCE6FF', .35 * roar)
        bust9(c, 1560, 560, 92, 'mabel', t, vest=True, **{'look': (-.5, -.1), 'mood': 'calm', **(mab or {})}); bust(c, 640, 520, 150, t, **{'mood': 'calm', 'look': (.4, 0), **(him or {})}); bust9(c, 1130, 560, 138, 'birdie', t, vest=True, **{'mood': 'calm', 'look': (-.2, 0), **(bird or {})})
        c.rectangle(-80, 900, W + 160, 300); g = cairo.LinearGradient(0, 0, W, 0); [g.add_color_stop_rgb(p, *Q(q)) for p, q in ((0, '6A778E'), (.3, 'C6D0DE'), (.55, '98A4B8'), (1, '5E6A80'))]; c.set_source(g); c.fill(); line(c, [(-80, 900), (W + 80, 900)], 44, inkk()); line(c, [(-80, 900), (W + 80, 900)], 28, Q('DDE5EF')); (hand(c) if hand else None); lamp9(c, 895, 836, 128, t, .7 + .3 * warm)
def e_nobody(c, t, u, d):
    q = A('n4f', 7); k = ease((t - q) / .9); s = (.35 + .65 * clamp(u / 3))
    boat9(c, t, him=dict(mood='happy' if t < q + .4 else 'calm', look=(lerp(-.6, .9, ease((t - q - .2) / .3)), 0)), bird=dict(mood='sing' if t > q else 'calm', talk=.35 * abs(math.sin(t * 5)) if t > q + .5 else 0, look=(-.1, -.1)), mab=dict(mood='laugh', look=(-.7, -.2)), cam=(lerp(820, 1010, k), 560, lerp(1.04, 1.28, k)), roar=s)
    a = clamp((u - .5) / .8) * (1 - k); (c.push_group(), text(c, 's s s h h h h', 300, 330, 64, rgb('DCE6FF'), track=8), c.set_source(c.pop_group()), c.paint_with_alpha(.55 * a * (.75 + .25 * math.sin(t * 7)))) if a > .02 else None; vignette(c, .5)
def e_road(c, t, u, d):
    """He knows better. He always knows better."""
    q = S0('n4g'); k = ease((t - q) / .3); op = ease((t - A('n4g', 3) + .1) / .3)
    boat9(c, t, him=dict(mood='smug', look=(.9, 0), talk=.45 * op, hands=((-1.0, 3.2), (lerp(1.0, 1.15, k), lerp(3.2, .55, k)))), bird=dict(mood='sing' if t < S1('b4') - .1 else 'calm', talk=talk('b4', t), look=(-.1, -.1) if t < S1('b4') else (-.7, 0)), cam=(eas(u, d, 930, 900), 555, eas(u, d, 1.16, 1.3)), roar=1); vignette(c, .5)
def e_face(c, t, u, d):
    boat9(c, t, him=dict(mood='calm', look=(.9, 0), hands=((-1.0, 3.2), (1.15, lerp(.55, 1.5, ease(u / 1.2))))), bird=dict(mood='calm', talk=talk('b5', t), look=(-.35, -.05), blink=bl(t)), cam=(1120, 560, eas(u, d, 1.42, 1.56)), roar=1, warm=1); vignette(c, .55)
def smalltoad9(c, x, y, s, t, hop=0.0):
    with At(c, x, y - hop * s, s): oval(c, 0, -.26, .42, .28); fs(c, '78B454', .05); oval(c, 0, -.14, .30, .15); fl8(c, 'CFE39A'); [(oval(c, k * .34, -.06, .17, .08, k * .2), fs(c, '78B454', .045)) for k in (-1, 1)]; [(disc(c, k * .19, -.52, .12), fs(c, '78B454', .045), disc(c, k * .19, -.53, .075), fill_stroke(c, Q('FFF6D8'), .03, inkk()), disc(c, k * .19, -.525, .036), fillc(c, inkk())) for k in (-1, 1)]; curve(c, 'M-.20 -.30 C-.10 -.22 .10 -.22 .20 -.30', .04, '161832')
def e_mama(c, t, u, d):
    """Ninety-seven years ago. Her mama, and one line."""
    q = A('b5', len(L['b5'].words) - 1) - .55; hp = clamp((t - q) / .5); w = math.sin(t * 9) if t < A('b5', 14) else 0
    c.set_source_rgb(*rgb('E8D6B0')); c.paint()
    with light_('day9', .96), Look(c, 960, 560, eas(u, d, 1.04, 1.14), box=(0, 0, W, H)):
        c.save(); street9(c, 0, first=1, n=3, x0=-300, clouds=False); c.restore(); flatcourt9(c, 130, 965, 165, ky=.24); m = PEOPLE9[21]
        S = 640; zed(c, 720, 930, S, m, t, 0.0, look=(.7, .5) if t < q + .4 else (.55, .9), mood='grim' if False else None, hands=((-.16, .24), (.31, -.03 + .05 * w)), talk=.5 * abs(math.sin(t * 8)) if t < A('b5', 12) + .3 else 0, seed=1); mabel9(c, 1180, 940, 360, t, kid=3, facing=-1, look=(-.8, -.6) if t < q + .3 else (-.5, .5), mood='calm')
        with At(c, 1180, 940 - 360 * .80, 1): sv(c, 'M44 -84 C70 -128 116 -104 92 -78 C126 -70 112 -26 78 -52 C58 -24 30 -48 50 -70 Z'); fs(c, '4FA8E0', 8)
        if t > q: smalltoad9(c, lerp(1500, 965, ease(hp)), 884, 150, t, .9 * 4 * hp * (1 - hp) + .08 * abs(math.sin(t * 3)) * (hp >= 1))
        bubble9(c, 900, 200, 420, 120, 'ROAD.', 86, k=popt(t, A('b5', 9) - .1, .22, 1.8) * (1 - ease((t - A('b5', 14)) / .2)), tail=(-90, 80), rot=-.02)
    sepia9(c, .80); g = cairo.RadialGradient(960, 540, 420, 960, 540, 1150); g.add_color_stop_rgba(0, .94, .86, .70, 0); g.add_color_stop_rgba(1, .30, .20, .10, .85); c.set_source(g); c.paint(); fade_in(c, u, .22, (.94, .86, .70)); fade_out(c, u, d, .25, (.94, .86, .70))
def e_finish(c, t, u, d):
    """Then he shuts his mouth. That is all he has to do."""
    q = A('n4h', 8); k = ease((u - .5) / .8)
    boat9(c, t, him=dict(mood='smug' if u < .5 else 'calm', look=(.9, 0), talk=.45 * (1 - ease(u / .5)), hands=((-1.0, 3.2), (lerp(1.15, 1.0, k), lerp(.55, 3.2, k))), blink=bl(t)), bird=dict(mood='calm', look=(-.8, 0) if t < q else (-.1, -.25), blink=bl(t, 1)), mab=dict(look=(-.8, 0), mood='calm'), cam=(eas(u, d, 900, 960), 555, eas(u, d, 1.30, 1.18)), roar=1, warm=1); vignette(c, .5)
def e_sing(c, t, u, d):
    """She sings it to the end."""
    m = talk('b6', t); grad(c, 0, 0, 0, H, [(0, '0C0820'), (.6, '221638'), (1, '3A2440')]); c.paint(); z = eas(u, d, 1.0, 1.16)
    with light_(T9, .60), Look(c, 960, 560, 1 + (z - 1) * .4):
        for i, (x, y, r, w) in enumerate(((180, 330, 84, 4), (430, 210, 78, 11), (1490, 220, 78, 18), (1740, 340, 84, 25), (330, 560, 92, 32), (1600, 570, 92, 39))): v = ease((t - S0('b6') - .5 - .45 * i) / .4); head4(c, x, y, r, PEOPLE9[w], 0.0, look=(lerp(-.9 if x > 960 else .9, .9 if x < 960 else -.9, 1) * v - .6 * (1 - v) * (1 if x < 960 else -1), .2), mood='shock' if v > .5 else None, t=t, seed=i)
    holes9(c, .50, [(960, 560, 760, .9)]); screen(c, 960, 900, 900, 'FFB45A', .42 * flick(t))
    with light_(T9, .94), Look(c, 960, 560, z): bust9(c, 960, 500, 215, 'birdie', t, vest=True, mood='sing', talk=.9 * m, look=(0, -.1), tilt=.03 * math.sin(t * 1.2), hands=((-1.0, 3.2), (1.0, 3.2)))
    screen(c, 960, 1000, 620, 'FFC46A', .22 * flick(t)); vignette(c, .6)
def e_better(c, t, u, d):
    grad(c, 0, 0, 0, H, [(0, '0C0820'), (.6, '221638'), (1, '3A2440')]); c.paint(); screen(c, 960, 900, 900, 'FFB45A', .40 * flick(t))
    with light_(T9, .94), Look(c, 960, 560, eas(u, d, 1.0, 1.08)): bust(c, 330, 720, 130, t, mood='shock' if u > .3 else 'calm', look=(.8, -.2)); cowhead9(c, 1600, 720, 170, t, look=(-.7, 0), blink=bl(t)); bust9(c, 960, 470, 220, 'mabel', t, vest=True, mood='calm', talk=talk('m3', t), look=(.0 if t < S1('m3') else -.5, -.05), blink=1.0 if .25 < u < .36 else 0)
    vignette(c, .55)
def e_words(c, t, u, d):
    """The chalk changes: TOAD, ROAD. IN THE OVERALLS, TO NOWHERE AT ALL."""
    q1, q2 = A('n4i', 8) - .12, A('n4i', 9) - .10; s1, s2 = clamp((t - q1) / .35), clamp((t - q2) / 1.35); a = ease((t - q2 + .1) / .35); nx = clamp((A('n4i', 1) - t) / .1)
    with light_(T9, .92), Look(c, 960, 540, eas(u, d, 1.0, 1.07)):
        asphalt9(c, tar=True); x1 = clamp((t - A('n4i', 3) + .1) / .3)
        dusty(c, lambda c: (c.save(), c.translate(1480, 330), c.scale(170, 170), ctoad(c, t, 1, .056) if s1 <= 0 else None, c.restore()), 1 - s1, 4); dusty(c, lambda c: (c.translate(1480, 330), c.scale(210, 210), cpier(c, t, s2, .056)), 1, 5) if s2 > 0 else None
        dusty(c, lambda c: (c.select_font_face('Schoolbell'), chsign(c, 'OAD', 860, 430, 330, CYEL if s1 >= 1 else CHALK)), 1, 4); (dusty(c, lambda c: chsign(c, 'T', 505, 430, 330, CHALK), 1 - s1, 4) if s1 < 1 else None); (dusty(c, lambda c: chsign(c, 'R', 505, 430, 330, CYEL), ease((t - q1 - .18) / .25), 6) if t > q1 + .18 else None)
        (dusty(c, lambda c: chsign(c, 'IN THE OVERALLS', 960, 760, 210, CHALK), 1 - a, 4) if a < 1 else None); (dusty(c, lambda c: chsign(c, 'TO NOWHERE AT ALL', 960, 760, 196, CYEL, show=int(20 * s2)), 1, 6) if s2 > 0 else None)
        for v, x, y in ((clamp((t - q1) / .4), 505, 330), (clamp((t - q2 + .1) / .5), 960, 700)):      # a hand that wipes
            if 0 < v < 1: xx = x + (0 if x < 600 else lerp(-700, 700, v)) + 40 * math.sin(v * 30); yy = y + 40 * math.cos(v * 24); disc(c, xx, yy, 92); fs(c, EMBER, 16); line(c, [(xx + 60, yy + 70), (xx + 420, yy + 640)], 190, INK); line(c, [(xx + 60, yy + 70), (xx + 420, yy + 640)], 150, Q(TEAL))
    vignette(c, .45)
def e_turn(c, t, u, d):
    """There is only one thing here that goes nowhere. It is behind them."""
    k = ease((u - 1.0) / 2.2); r = ease((u - .9) / .5); to = (lerp(-210, 420, k), lerp(30, 6, k), 40)
    with light_(T9, .74): cam = Cam3((-30, -118, 47), to, 52); town9(c, cam, lev9(t), T9, t, church=False, ripple=.5); P = [cam.pt(PIER1 - 60 * i, 0, PIERZ) for i in range(6)]
    holes9(c, .34 * k, [(P[3][0], P[3][1], 620, .95)])
    with light_(T9, .80): c.save(); (c.translate(1230, 0), c.scale(-1, 1), c.translate(-1230, 0)) if r > .5 else None; sq = 1 - .5 * math.sin(math.pi * r); c.translate(430 if r <= .5 else 2030, 0); c.scale(sq, 1); bust(c, 0, 640, 170, t, facing=1, mood='calm' if r < .9 else 'shock', look=(-.8 + 1.4 * r, 0)); c.restore()
    vignette(c, .5)
def e_pier(c, t, u, d):
    """A porch. A pier."""
    q = A('n4k', 6) - .1; s = clamp((t - (q - .35)) / .25); k = popt(t, q, .24, 1.8)
    with light_(T9, .98): cam = mixcam(((272, -112, 50), (452, 4, 38), 46), ((300, -78, 47), (452, 3, 39), 46), ease(u / d)); town9(c, cam, lev9(t), T9, t, church=False, ripple=.8)
    p = cam.pt(430, 0, 40); screen(c, p[0], p[1], 900, 'C9D4FF', .34 + .22 * min(1, k)); a = popt(u, .25, .22) * (1 - ease((t - q) / .12)); label9(c, 'PORCH', 960, 250, 120, a, PAPER); (line(c, [(770, 262), (lerp(770, 1150, s), 238)], 24, INK), line(c, [(770, 262), (lerp(770, 1150, s), 238)], 13, rgb('FF6B5A'))) if s > .02 and t < q + .08 else None; label9(c, 'PIER', 960, 250, 170, k, SUN); vignette(c, .5)

# ---------------- the edge ----------------
def brink9(c, t, xe=420, y=640, extra=None):
    """The end of the valley from the side: the water simply stops."""
    P = OC[T9]; sky3(c, T9, 700, t); c.new_path(); c.move_to(-40, 760); c.curve_to(200, 700, 420, 800, 700, 760); c.line_to(700, 1100); c.line_to(-40, 1100); c.close_path(); fillc(c, mix(rgb(P['hill'][1]), rgb(P['sky'][3]), .25)); c.new_path(); c.move_to(1980, 420); c.curve_to(1700, 400, 1400, 520, 1000, 640); c.line_to(1980, 660); c.close_path(); fillc(c, P['hill'][1]); [flat_tree9(c, 1500 + 120 * i, 512 - 24 * i, 90, 0, Q(P['hill'][2])) for i in range(4)]
    if extra: extra(c)
    g = cairo.LinearGradient(0, y, 0, H); q = P['sea']; [g.add_color_stop_rgb(p, *(rgb(v) if isinstance(v, str) else v)) for p, v in ((0, mix(rgb(q[0]), rgb(P['crest']), .2)), (.3, q[1]), (1, q[3]))]; c.new_path(); c.move_to(1980, y); c.line_to(xe + 160, y + 2); c.curve_to(xe + 40, y + 4, xe - 40, y + 60, xe - 70, 1100); c.line_to(1980, 1100); c.close_path(); c.set_source(g); c.fill()
    R = random.Random(4)
    for i in range(34): v = R.random(); sp = 260 + 420 * v; xx = 1980 - ((t * sp + R.uniform(0, 1700)) % 1700); yy = y + 14 + 420 * v ** 1.6; L_ = 60 + 150 * v; (line(c, [(max(xe + 20, xx), yy), (xx + L_, yy)], 3 + 4 * v, rgb(P['crest']), .40 * (.4 + .6 * R.random())) if xx > xe - 20 else None)
    for i in range(16): v = (t * R.uniform(1.0, 1.7) + R.random()) % 1; xx = xe + 90 - 150 * min(1, v * 1.6) + R.uniform(-14, 14); yy = lerp(y + 6, 1100, v ** 1.7); line(c, [(xx, yy), (xx - 8, yy + 90 + 120 * v)], 8, (1, 1, 1), .5 * (1 - v * .6))
    curve(c, f'M1980 {y} L{xe + 160} {y + 2} C{xe + 40} {y + 4} {xe - 40} {y + 60} {xe - 70} 1100', 7, P['crest'], .85, k=1)
    [(soft(c, xe - 120 + R.uniform(-200, 130) + 20 * math.sin(t + i), 1040 - 330 * ((t * R.uniform(.12, .3) + R.random()) % 1), R.uniform(90, 200), R.uniform(60, 120), rgb('E8E0FF'), .07)) for i in range(34)]
def e_yell(c, t, u, d):
    k = popt(t, A('n4l', 1) - .02, .16, 2.2)
    with light_(T9, .90), Look(c, 960, 560, 1.0 + .10 * out_cubic(u / .4) + .01 * noise(t * 9), box=(0, 0, W, H)):
        farview9(c, t, T9, eye=(-40, -100, 40), to=(120, 120, 28), level=lev9(t), church=False, hz=470, dim=.2); bust(c, 640, 600, 215, t, mood='laugh' if False else 'shock', talk=1.0 if k > .2 else 0, look=(-.4, 0), hands=((-1.8, .3), (1.5, .3)))
    if k > .02:
        with At(c, 1390, 470, k, -.07): text(c, 'STOP!', 0, 70, 330, EMBER, stroke=40)
    vignette(c, .45)
def e_hear(c, t, u, d):
    """The tanks stop. Now they hear it, too."""
    q = A('n4l', 5) - .1; r = ease((t - q) / .5); a = clamp((t - q) / 1.6)
    def on(c):
        x = 830 - 60 * (1 - math.exp(-u / .5)); [None for _ in ()]
        for i in range(3):
            xx = x + 400 * i; yy = 640 + 5 * math.sin(t * 2 + i); tank9(c, xx, yy - 40, 350, t, .05 * math.exp(-u / .4), lambda c, i=i: [zed(c, -.36 + .18 * j, .28, .60, PEOPLE9[(i * 5 + j + 2) % 48], t, 0.0, look=(lerp(.5, -.9, r), 0), face=1 if r < .5 else -1, mood='shock' if r > .5 else None, seed=j) for j in range(5)] if i else (todd9(c, -.26, .24, .62, t, hat='fire', facing=-1, mood='uhoh' if r > .4 else 'calm', look=(-.8, 0)), hero(c, .0, .26, .46, mood='shock', look=(-.8, 0), facing=-1), birdie9(c, .20, .26, .40, t, vest=True, facing=-1, look=(-.8, 0)), mabel9(c, .38, .26, .32, t, vest=True, facing=-1, look=(-.8, 0), mood='wide' if r > .5 else 'calm')))
        toad9(c, 540 - 12 * u, 700, 230, -.08 + .1 * math.sin(t * 2), t, base=False, wave=.4 * math.sin(t * 3))
    with light_(T9, .84), Look(c, eas(u, d, 1010, 900), 560, eas(u, d, 1.12, 1.03), box=(0, 0, W, H)): brink9(c, t, 420, 640, on)
    for i in range(int(9 * a)): text(c, 'H', 120 + 74 * i, 330 - 22 * i, 60 + 9 * i, rgb('E8E0FF'), stroke=8 + i) if i else text(c, 'S', 118, 330, 60, rgb('E8E0FF'), stroke=8)
    vignette(c, .45)
def e_bye(c, t, u, d):
    """It goes over the edge, still waving."""
    k = clamp((u - .35) / 1.75); x = lerp(560, 330, ease(k * 1.15)); rot = -1.25 * ease((k - .30) / .7); dy = 460 * clamp((k - .52) / .48) ** 1.9
    with light_(T9, .86), Look(c, eas(u, d, 640, 600), 560, 1.42, box=(0, 0, W, H)): brink9(c, t, 420, 640, lambda c: toad9(c, x, 720 + dy, 330, rot, t, base=False, wave=.5 * math.sin(t * 6.5)))
    vignette(c, .5)

# ---------------- how ----------------
def e_where(c, t, u, d):
    q = A('n4n', 5) - .1
    with light_(T9, .78): cam = mixcam(((-92, -86, 92), (170, 6, 30), 50), ((-74, -74, 82), (180, 6, 32), 50), ease(u / d)); town9(c, cam, lev9(t), T9, t, church=False, extras=[(0, 6 + 7 * (i % 5), -20 + 8 * (i // 5), TOPB, lambda c, x, y, k, i=i: folk9(c, x, y, 6.4 * k, i, t, T9)) for i in range(25)])
    a, b = cam.pt(30, 0, 46), cam.pt(470, 0, 43); screen(c, b[0], b[1], 330, 'FFE79A', .45 * popt(t, A('n4n', 4) - .1, .3)); label9(c, 'HERE', a[0] - 10, a[1] - 130, 62, popt(u, .2, .22), PAPER); label9(c, 'THERE', b[0], b[1] - 90, 62, popt(t, A('n4n', 4) - .1, .22), SUN)
    if t > q: v = ease((t - q) / .6); P = [(lerp(a[0] + 40, b[0], i / 24), lerp(a[1] - 40, b[1], i / 24) - 190 * math.sin(math.pi * i / 24)) for i in range(int(25 * v))]; [(disc(c, x, y, 11), fill_stroke(c, SUN, 5, INK)) for x, y in P[1:]]; text(c, '?', (a[0] + b[0]) / 2 - 10, 400, 230 * popt(t, q + .4, .25, 2) + .01, EMBER, stroke=26)
    vignette(c, .45)
def e_flow(c, t, u, d):
    """Everything on this water goes the same way."""
    q = A('n4n', len(L['n4n'].words) - 5) - .1
    with light_(T9, .80):
        cam = Cam3((130 - 6 * u, -300, 330), (120, 10, 30), 46); F = [(300 - 95 * ((u + o) % 5.4), y, k) for o, y, k in ((0, -84, 'door'), (1.7, 84, 'barrel'), (3.4, -96, 'cone'), (4.3, 70, 'door'))]
        def junk(kind): return lambda c, x, y, k: (c.save(), c.translate(x, y), c.rotate(.2 * math.sin(t * 1.4 + x * .01)), (rr(c, -7 * k, -3 * k, 14 * k, 6 * k, 1), fs(c, 'B9835A', 1.0 * k), disc(c, 5 * k, 0, .8 * k), fs(c, 'F2C14E', .4 * k)) if kind == 'door' else (rr(c, -4 * k, -5 * k, 8 * k, 9 * k, 2 * k), fs(c, 'D9434A', 1.0 * k)) if kind == 'barrel' else (poly(c, [(-4 * k, 3 * k), (0, -7 * k), (4 * k, 3 * k)]), fs(c, 'FF7A2E', 1.0 * k)), c.restore())
        town9(c, cam, lev9(t), T9, t, church=False, extras=[(None, x, y, lev9(t), junk(k)) for x, y, k in F])
        for r, y in enumerate((-150, -100, 78, 128)):
            for i in range(9):
                v = ((u * .8 + i / 9 + r * .17) % 1); x = lerp(420, -260, v); p, p2 = cam.pt(x, y, lev9(t)), cam.pt(x - 12, y, lev9(t)); a = math.sin(math.pi * v); w = 11 * p[2] / 2.4
                if p[2] > 0: [(line(c, [(p[0] + 46, p[1] - 34), (p[0], p[1]), (p[0] + 46, p[1] + 34)], w_, q_, a), line(c, [(p[0] + 6, p[1]), (p[0] + 84, p[1])], w_, q_, a)) for w_, q_ in ((30, INK), (15, rgb('8FD0FF')))]
    k = popt(t, q, .24, 1.8)
    if k > .02:
        with At(c, 960, 420, k * 1.15): disc(c, 0, 0, 190); fill_stroke(c, PAPER, 12, INK); wy = 26; disc(c, -52, wy - 40, 36); fillc(c, INK); line(c, [(-20, wy - 8), (60, wy + 14)], 40, INK); line(c, [(-10, wy - 10), (50, wy - 76), (108, wy - 30)], 26, INK); [line(c, [(-130 + 20 * i, wy + 54 + 34 * j + 9 * math.sin(i * 1.2 + t * 5)) for i in range(14)], 15, rgb('2E6FC4')) for j in range(2)]; noentry9(c, 0, 0, 180, 1)
    vignette(c, .42)
def e_drawn(c, t, u, d):
    """Mabel has drawn something on the roof."""
    q = A('n4o', 10) - .1; k = clamp((t - t + u) / 3.4); p = u / .56
    with light_(T9, .82), Look(c, eas(u, d, 960, 900), 560, eas(u, d, 1.06, 1.18), box=(0, 0, W, H)):
        nightroof9(c, t, z=650, tod=T9, church=False); crowdline9(c, t, (120, 250, 1590, 1720, 1840), 650, 290, 22, T9, mood='sorry'); lights9(c, t, ((420, 560), (1500, 560)), 330); flatcourt9(c, 330, 752, 168, ky=.52, show=lerp(.55, 1.0, clamp((t - q) / 1.0)) if t > q else .55)
        [kidhop9(c, 330, 768, 168, (p + o) % 8 if t > q + .9 else min(3.99, (p + o) % 4.0), 300, kk, t) for kk, o in ((1, 0), (3, 2.4))]; mx = lerp(1060, 1400, clamp((t - q) / 1.0)); mabel9(c, mx, 850, 290, t, lean=.55, crouch=.5, look=(.3, .8), hands=((-.06, .16), (.20, .24)), mood='calm'); line(c, [(mx + 66, 806), (mx + 84, 816)], 13, CHALK)
        hero(c, 210, 880, 380, look=(.7, .3), mood='calm', blink=bl(t)); cow9(c, 1690, 900, 360, t, face=-1, look=(-.6, .5))
    vignette(c, .42)
Q0, XC0 = 236, 173.0                       # the chalk: pixels per square, and which foot of the town is in the middle
COLT = [S0(k) for k in ('c1', 'c2', 'c3', 'c4', 'c5', 'c6')] + [A('c7', 1)]; ROOFT = [S0(k) for k in ('r1', 'r2', 'r3', 'r4', 'r5', 'r6')] + [A('r7', 1)]
def e_count(c, t, u, d):
    """One, one, two, one, two, one. And home."""
    lit = {i: math.exp(-max(0, t - q) / .9) if t >= q - .02 else 0 for i, q in enumerate(COLT[:6])}; hm = ease((t - COLT[6]) / .1); x0 = 960 + (-3 - XC0) * Q0 / 52
    with light_(T9, .96):
        asphalt9(c, tar=True); court9(c, x0, 540, Q0, lit, hm * (.7 + .3 * math.sin(t * 8))); col = lambda i: x0 + (i + .5) * Q0 if i < 6 else x0 + 6.36 * Q0; K = [COLT[0] - .56] + COLT; i = max(-1, sum(t >= q for q in K) - 1)
        if i < 0: x, up, nx = x0 - Q0 * .6, 0, 0
        else:
            a, b = K[i], K[min(7, i + 1)]; f = clamp((t - a - .10) / max(.1, min(b - a, .62) - .12)) if i < 7 else 0; f = f if b - a < .7 else clamp((t - (b - .56) - .10) / .44); x = lerp(x0 - Q0 * .6 if i == 0 else col(i - 1), col(i) if i < 7 else col(6), ease(f)); up = 4 * f * (1 - f); nx = (i if f > .5 else i - 1)
        two = nx in (2, 4, 6); [shoes9(c, x, 540 + s_ * (Q0 * .5 if two and nx != 6 else 52 if two else 0), 150, s_, 'F2B63C', up) for s_ in ((-1, 1) if two else (1,))]
        [chsign(c, s, 960, 160, 120, CYEL) for s in ()]
    vignette(c, .35)
def topview9(p, xc): return Cam3((xc, -.01, 36 + W / 2 / math.tan(math.radians(23)) / p), (xc, 0, 0), 46)
def e_zoom(c, t, u, d):
    """The chalk becomes the town."""
    k = ease((t - ZOOM + .1) / (ROOFT[6] - ZOOM + .5)); p = math.exp(lerp(math.log(Q0 / 52), math.log(2.86), k)); xc = lerp(XC0, 306, k) - 3 * clamp((t - ROOFT[6]) / 2); q = 52 * p; x0 = 960 + (-3 - xc) * p; tar = 1 - ease((t - ZOOM + .15) / 1.15)
    with light_(T9, .92): cam = topview9(p, xc); town9(c, cam, lev9(t), T9, t, church=False, ripple=.7)
    for i, (x, y, n) in enumerate(SQ):
        j = (0, 1, 2, 2, 3, 4, 4, 5)[i]; v = ease((t - ROOFT[j] + .02) / .10) if t > ROOFT[j] - .05 else 0; sx, sy = 960 + (x - xc) * p, 540 - (y + BR) * p
        if v > .01: b = .55 + .45 * math.exp(-max(0, t - ROOFT[j]) / .5); c.rectangle(sx, sy, BR * p, BR * p); fillc(c, SUN, .62 * v * b); screen(c, sx + BR * p / 2, sy + BR * p / 2, BR * p * 1.25, 'FFC44A', .55 * v * b); [folk9(c, sx + (6 + 11 * (m % 4)) * p, sy + (16 + 13 * (m // 4)) * p, 11 * p, i * 5 + m, t, T9, mood='happy') for m in range(0)]
    v = ease((t - ROOFT[6] + .02) / .18)
    if v > .01: a = 960 + (PIER0 - xc) * p; bx = 960 + (PIER1 - xc) * p; g = .6 + .4 * math.exp(-max(0, t - ROOFT[6]) / .8) + .06 * math.sin(t * 7); c.rectangle(a, 540 - PIERW * p, (bx - a) * ease((t - ROOFT[6]) / .35), 2 * PIERW * p); fillc(c, SUN, .85 * v); [screen(c, lerp(a, bx, m / 6), 540, 230, 'FFC44A', .5 * v * g) for m in range(7)]
    if tar > .01:
        c.push_group()
        with light_(T9, .96): asphalt9(c, tar=True)
        gr = c.pop_group(); c.set_source(gr); c.paint_with_alpha(tar)
    lit = {i: .5 * math.exp(-max(0, t - q_) / .4) if t >= q_ else 0 for i, q_ in enumerate(ROOFT[:6])}; court9(c, x0, 540, q, {}, 0, a=lerp(1, .80, k)); vignette(c, .35)
def e_ladder(c, t, u, d):
    """The builder's own drawing. All the same height: that was the whole idea."""
    q = A('n4r', 2) - .1; r = A('n4r', 7) - .1; cr_ = clamp((t - A('n4r', len(L['n4r'].words) - 1) + .05) / .3); WH = rgb('EAF4FF'); p = 208; X = lambda i: 190 + p * i; yt, yb = 440, 770; hop = clamp((t - r) / 1.9)
    c.set_source_rgb(*rgb('1C4A8E')); c.paint()
    with Look(c, 960, 540, eas(u, d, 1.0, 1.07)):
        [line(c, [(x, -60), (x, H + 60)], 2, (1, 1, 1), .10 if i % 5 else .22) for i, x in enumerate(range(-48, 1980, 48))]; [line(c, [(-60, y), (W + 60, y)], 2, (1, 1, 1), .10 if i % 5 else .22) for i, y in enumerate(range(-48, 1140, 48))]; rr(c, 60, 50, W - 120, H - 100, 6); c.set_source_rgba(*WH, .8); c.set_line_width(6); c.stroke()
        def house(x, y0, dash=False):
            c.rectangle(x, y0, p - 24, yb - y0); c.set_source_rgb(*WH); c.set_line_width(7); c.set_dash([16, 11] if dash else []); c.stroke(); c.set_dash([])
            if not dash: [(c.rectangle(x + 16 + 42 * a, y0 + 34 + 92 * b, 26, 52), c.set_line_width(4.5), c.stroke()) for a in range(4) for b in range(3)]
        for i in range(6):
            k = clamp((u - .10 - .09 * i) / .25)
            if k <= 0: continue
            c.save(); c.rectangle(0, yb - (yb - yt + 40) * k, W, 700); c.clip(); (house(X(i) + 26, yt - 0, True) if i in (2, 4) else None); house(X(i), yt); c.restore(); chsign(c, ('1', '2', '3  4', '5', '6  7', '8')[i], X(i) + (p - 24) / 2, yb + 66, 58, WH)
        line(c, [(110, yb), (W - 110, yb)], 6, WH); px = X(6) + 24; line(c, [(px, yt - 44), (W - 60, yt - 44)], 16, WH); [line(c, [(px + 20 + 92 * i, yt - 40), (px + 20 + 92 * i, yb)], 7, WH) for i in range(5)]; v = ease((t - q) / .7)
        if v > .01: line(c, [(120, yt), (lerp(120, X(6) - 4, v), yt)], 13, SUN); [line(c, [(x, yt - 26), (x, yt + 26)], 11, SUN) for x in (120, lerp(120, X(6) - 4, v))]; k = popt(t, q + .5, .22); (c.save(), c.translate(760, 250), c.scale(max(.02, k), max(.02, k)), chsign(c, 'ALL THE SAME HEIGHT', 0, 30, 120, SUN), c.restore()) if k > .02 and t < r + .05 else None
        if hop > .01:      # what it is good for
            wy = lerp(yb, yt + 26, ease(hop * 1.6)); pts = [(x, wy + 6 * math.sin(x / 40 + t * 3)) for x in range(60, W - 40, 20)]; c.new_path(); c.move_to(60, yb); [c.line_to(*q_) for q_ in pts]; c.line_to(W - 60, yb); c.close_path(); fillc(c, '7CC4F0', .34); line(c, pts, 6, rgb('BFE6FF'), .9); n = hop * 6.4
            for i in range(6):
                f = clamp(n - i)
                if f > 0: xa, xb = X(i) + (p - 24) / 2, X(i + 1) + (p - 24) / 2 if i < 5 else px + 60; [(disc(c, lerp(xa, xb, j / 9), yt - 12 - (44 if i == 5 else 0) * j / 9 - 74 * math.sin(math.pi * j / 9), 7), fillc(c, SUN)) for j in range(int(10 * f))]
            (chsign(c, 'HOME', px + 160, yt - 80, 92, SUN) if n > 5.9 else None)
        k = popt(t, r + .05, .24)
        if k > .02:
            with At(c, 760, 230, k): ladder9(c, -400, -62, 62, 56, 0, 4); chsign(c, 'only one ladder', 60, 30, 104, WH); (line(c, [(-280, 30), (lerp(-280, 380, cr_), lerp(30, -26, cr_))], 15, rgb('FF7A6B')) if cr_ > .02 else None)
    vignette(c, .35)
def e_sign(c, t, u, d):
    """Nobody reads a sign for a hundred years."""
    q = A('n4s', 6) - .2; k = clamp(u / d); n = int(k * 5.99); tod = ('day9', 'gold9', 'day9', 'gold9', 'day9', 'gold9')[n]
    with light_(tod, 1.0), Look(c, 960, 560, eas(u, d, 1.04, 1.12), box=(0, 0, W, H)):
        sky3(c, tod, 640, t, ((200, 230, 480, 100, 2, 60), (1300, 160, 560, 100, 5, 44))); c.rectangle(-40, 640, W + 80, 500); fillc(c, OC[tod]['corn']); cornfield9(c, 760, t, tod, 3, 190); c.rectangle(-40, 800, W + 80, 400); fillc(c, 'BBA97E'); fd = 1 - .16 * n; g = Q('F6F0DC'); g = mix(g, Q('B09A72'), .13 * n)
        [(line(c, [(x, 420), (x, 860)], 34, inkk()), line(c, [(x, 420), (x, 860)], 18, Q('8A5E40'))) for x in (760, 1160)]
        with At(c, 960, 380, 1, -.012 * n): rr(c, -330, -190, 660, 340, 14); fs(c, g, 13); [text(c, s, 0, y, z, mix(rgb('C03A34'), g, .15 * n)) for s, y, z in (('WHEN IT FLOODS', -86, 74), ('GO TO THE PIER', 14, 74), ('PLEASE REMEMBER', 98, 50))]; [curve(c, f'M{x} 150 C{x - 30} 60 {x + 40} 20 {x + 6} {-20 - 24 * (n - 1)}', 13, '5F9A4A') for x in (-290, -240, 280)] if n > 1 else None
        if n > 2: 
            with At(c, 1180, 360, 1, .10): rr(c, -130, -90, 260, 180, 8); fs(c, 'FFE07A', 10); text(c, 'YARD', 0, -14, 74, INK); text(c, 'SALE', 0, 58, 74, INK)
        for i in range(6): x = 2200 - 900 * (u - .15 - .46 * i); (zed(c, x, 960, 400, PEOPLE9[(i * 9 + 5) % 48], t, 0.0, walk=t * 10 + i, face=-1, look=(-.9, .1)) if -200 < x < 2150 else None)
    vignette(c, .3)
def e_gen(c, t, u, d):
    """The same place, four times, and always somebody on it."""
    b = (t - G(0)) / BEAT; i = int(u / .62) % 4; q = 1 - .0; p = (u / .50) + 1
    with light_('day9'), Look(c, 960, 600, 1.10 + .02 * u, box=(0, 0, W, H)): street9(c, t, first=0, n=3, x0=-300, clouds=False); flatcourt9(c, 250, 884, 200); [kidhop9(c, 250, 896, 200, (p + o) % 7.4, 400, kk, t) for kk, o in (((3, 0), (4, 3.4)), ((2, 0), (6, 3.4)), ((1, 0), (5, 3.4)), ((0, 0), (1, 3.4)))[i]]
    if i == 0: sepia9(c, .95)
    elif i == 1: c.save(); c.set_operator(cairo.OPERATOR_HSL_SATURATION); c.set_source_rgba(.5, .5, .5, .82); c.paint(); c.restore()
    elif i == 2: wash(c, (1.0, .62, .30), .20)
    v = u % .62; wash(c, (1, 1, 1), .5 * math.exp(-v / .05)); label9(c, ('100 YEARS AGO', '60 YEARS AGO', '30 YEARS AGO', 'LAST WEEK')[i], 960, 190, 72, popt(v, 0, .14), PAPER); vignette(c, .3)

# ---------------- the crossing ----------------
PIT, RW, RZ = 1060, 650, 700                 # from roof to roof, how wide a roof is, where its middle lies in the picture
def deck9(c, x0, x1, za, zb, tod=T9):
    """One flat roof from the side."""
    ink = inkk(); poly(c, [(x0 + 16, za), (x1 - 16, za), (x1, zb), (x0, zb)]); g = cairo.LinearGradient(0, za, 0, zb); g.add_color_stop_rgb(0, *mix(Q('5E5664'), Q('2A2A44'), .15)); g.add_color_stop_rgb(1, *Q('6E6674')); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(10); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); line(c, [(x0 + 16, za), (x1 - 16, za)], 7, Q('DCCFB8')); rr(c, x0 - 8, zb - 10, x1 - x0 + 16, 24, 5); fs(c, 'DCCFB8', 8); c.rectangle(x0, zb + 14, x1 - x0, 150); fs(c, 'B5614C', 9); [line(c, [(x0, zb + 40 + 26 * i), (x1, zb + 40 + 26 * i)], 3, ink, .3) for i in range(3)]
def isl9(col): return [(RZ - 78, RZ - 14), (RZ + 26, RZ + 96)] if col in (2, 4) else [(RZ - 40, RZ + 64)]
def roofrow9(c, t, camx, glow_=None, over=0.0, wl=RZ + 128, tod=T9, home=True):
    """All eight roofs in one row, as somebody sees them who runs over them. glow_: {column: 0..1} the chalk number shines."""
    for col in range(-1, 8):
        X = col * PIT
        if abs(X - camx) > 1700 or col < 0 or col > 5: continue
        for j, (za, zb) in enumerate(isl9(col)):
            deck9(c, X - RW / 2, X + RW / 2, za, zb, tod); g = (glow_ or {}).get(col, 0); n = {0: '1', 1: '2', 2: ('4', '3')[j], 3: '5', 4: ('7', '6')[j], 5: '8'}[col]
            c.save(); c.translate(X - RW * .34, (za + zb) / 2 + 22); c.scale(1, .52); chsign(c, n, 0, 0, 130, mix(CHALK, SUN, g)); c.restore(); (screen(c, X - RW * .34, (za + zb) / 2, 190, 'FFC44A', .8 * g) if g > .02 else None)
    if home and 6 * PIT - camx < 2300: xs = 6 * PIT - 60; [(line(c, [(xs + 40 + 170 * i, RZ - 60), (xs + 40 + 170 * i, 1100)], 34, inkk()), line(c, [(xs + 40 + 170 * i, RZ - 60), (xs + 40 + 170 * i, 1100)], 19, Q('6E4A3A'))) for i in range(25)]; rr(c, xs, RZ - 110, 4400, 44, 6); fs(c, 'B98A5C', 9); [line(c, [(xs + 46 * i, RZ - 106), (xs + 46 * i, RZ - 70)], 4, inkk(), .4) for i in range(1, 92)]
def hopx9(b):
    """Where somebody is who lands on column n at beat n: (x, height 0..1, the column of the last landing)."""
    i = math.floor(b); f = clamp((b - i - .14) / .80); return lerp(i, i + 1, ease(f)) * PIT, 4 * f * (1 - f), i, f
def feet9(h, two): return ((-.13, .0), (.13, .0)) if two else ((-.02 - .10 * h, 0), (.02 + .12 * h, -.16 + .06 * h))
def runner9(c, t, camx, figs, dark=.60, lit=None, z=1.0, cy=560, glow_=None, over=0.0, extra=None, tod=T9, ripple=True, k_=.80):
    """The crossing seen from the side: figs: (y, fn(c)) in the row; lit: (x, y) of the light, in the row."""
    with light_(tod, k_), Look(c, camx, cy, z):
        c.save(); c.translate(camx - 960, 0); farview9(c, t, tod, eye=(60 + camx * .03, -240, 60), to=(80 + camx * .03, 200, 30), level=lev9(t), church=False, hz=470, pier=False, hide_=0) if False else (sky3(c, tod, 520, t), c.rectangle(-300, 500, W + 600, 700), c.set_source_rgb(*rgb(OC[tod]['sea'][1])), c.fill(), hillrow9(c, tod, camx)); sea9(c, t, tod, 560, 5, x0=-400, x1=W + 400); c.restore()
        roofrow9(c, t, camx, glow_, over, tod=tod); [f(c) for y, f in sorted(figs, key=lambda q: q[0])]; c.save(); c.translate(camx - 960, 0); sea9(c, t + 3, tod, RZ + 128 - 46 * over, 8, x0=-400, x1=W + 400, a=1 if over < .5 else .82); c.restore(); (extra(c) if extra else None)
        if lit: m = c.get_matrix(); pts = [m.transform_point(*q[:2]) for q in lit]
    if lit: [(screen(c, x, 540 + (RZ + 210 - cy) * z, 300 * z, 'C9D8FF', .30), [line(c, [(x - w * z, 540 + (RZ + yy - cy) * z), (x + w * z, 540 + (RZ + yy - cy) * z)], 5 * z, rgb('EAF0FF'), .5 * (1 - (yy - 160) / 320)) for yy, w in ((168, 120), (196, 70), (228, 96), (262, 50), (300, 66), (344, 34))]) for (x, y), q in zip(pts, lit)]; holes9(c, dark, [(x, y, 780 * z * (q[2] if len(q) > 2 else 1), .92) for (x, y), q in zip(pts, lit)]); [shine9(c, x, y, 620 * z * (q[2] if len(q) > 2 else 1), .8) for (x, y), q in zip(pts, lit)]
def hillrow9(c, tod, camx):
    P = OC[tod]
    for k, h, q in ((.05, 90, .35), (.10, 46, .0)): c.new_path(); c.move_to(-400, 530); [c.line_to(x, 520 - h * (.6 + .4 * math.sin((x + camx * k) / 260 + h) + .2 * math.sin((x + camx * k) / 97))) for x in range(-400, W + 440, 40)]; c.line_to(W + 400, 530); c.close_path(); fillc(c, mix(rgb(P['hill'][1]), rgb(P['sky'][3]), q))
def e_first(c, t, u, d):
    """No moon. So."""
    q = A('n4t', 4) - .1; on = ease((t - q) / .25) * (1 if t > q + .5 else .6 + .4 * math.sin(t * 60)); st = ease((t - q - .5) / .9); x = lerp(1010, 1230, st); ph = st * 9
    with light_(T9, .62 + .2 * on), Look(c, eas(u, d, 940, 1010), 560, eas(u, d, 1.06, 1.18), box=(0, 0, W, H)):
        nightroof9(c, t, church=False, tod=T9, x1=1420, curb=True); crowdline9(c, t, (90, 220, 350, 620), 800, 330, 14, T9, mood='shock'); todd9(c, 480, 940, 560, t, hat='fire', look=(.7, -.6 * (1 - on)), mood='uhoh'); birdie9(c, 720, 930, 330, t, look=(.8, -.6 * (1 - on)), mood='calm'); mabel9(c, 850, 940, 280, t, look=(.8, -.5 * (1 - on)), mood='wide' if on > .5 else 'calm'); cow9(c, 170, 960, 360, t, look=(.8, 0))
        o = hero(c, x, 930, 430, halo=on > .3, look=(.8 if st > .1 else .2, -.7 * (1 - on)), mood='calm' if on < .5 else ('scared' if st > .9 else 'happy'), feet=((.13 * math.cos(ph), -.05 * max(0, math.sin(ph))), (-.13 * math.cos(ph), -.05 * max(0, -math.sin(ph)))) if 0 < st < 1 else None); m = c.get_matrix(); hx, hy = m.transform_point(*o['head'])
    holes9(c, .84 - .10 * on, [(hx, hy, 900, .95, on)] if on > .02 else []); shine9(c, hx, hy, 760, on); vignette(c, .5)
def e_cross(c, t, u, d):
    """Eight beats: he runs up, and hops over the whole town."""
    b = (t - CROSS) / BEAT - 1.0; x, h, i, f = hopx9(max(0.0, b)); x = x if b > 0 else -250 + 250 * ease(b + 1); st = b < 0; ph = b * 14; two = (i if f < .5 else i + 1) in (2, 4); y = RZ + (24 if not two else 66) if i < 6 else RZ - 104; y = lerp(RZ + (66 if i in (2, 4) else 24), (RZ + (66 if i + 1 in (2, 4) else 24)) if i + 1 < 6 else RZ - 104, ease(f)) if i < 6 else RZ - 104; hh = h * 185; g = {k: math.exp(-max(0, b - k) / 1.6) if b >= k else 0 for k in range(6)}
    runner9(c, t, x + 130, [(y, lambda c: hero(c, x, y - hh, 330, halo=True, feet=feet9(h, two and h < .4) if not st else ((.15 * math.cos(ph), -.07 * max(0, math.sin(ph))), (-.15 * math.cos(ph), -.07 * max(0, -math.sin(ph)))), hands=((-.24, -.06 - .16 * h), (.24, -.06 - .16 * h)), lean=.10 + .10 * h, mood='happy' if b > 1.0 else 'scared', look=(.8, .1)))], lit=[(x, y - hh - 250, 1.5)], glow_=g, z=lerp(1.02, .90, ease(u / d)), dark=.44, k_=.92); vignette(c, .45)
def chain9(c, t, b, n, draw, gap=1.0, first=0, light=True, mood=None):
    """People one behind the other, each one column behind. draw(c, j, x, y, h, two, f)."""
    figs = []
    for j in range(n):
        q = b - j * gap; x, h, i, f = hopx9(max(-.999, q)); i = max(-1, i); ya = RZ + (66 if (i in (2, 4)) else 24) if i < 6 else RZ - 104; yb = RZ + (66 if (i + 1) in (2, 4) else 24) if i + 1 < 6 else RZ - 104; y = lerp(ya, yb, ease(f)); figs.append((y + j * .1, lambda c, j=j, x=x, y=y, h=h, i=i, f=f: draw(c, j, x, y, h, (i if f < .5 else i + 1) in (2, 4), f)))
    return figs
def e_kids(c, t, u, d):
    """Trained for this their whole lives."""
    b2 = (t - CROSS) / BEAT - 6.95 + .5
    def kid(c, j, x, y, h, two, f):
        k = (0, 1, 3, 4)[j]; mabel9(c, x, y - 150 * h, 262, t, kid=k, vest=j > 0, feet=((-.12, 0), (.12, 0)) if two and h < .5 else ((-.02, 0), (.05, -.17)), hands=((-.24, -.08 - .16 * h), (.24, -.08 - .16 * h)), mood='laugh')
    x, h, i, f = hopx9(b2 + .5); y = lerp(RZ + (66 if i in (2, 4) else 24) if i < 6 else RZ - 104, RZ + (66 if (i + 1) in (2, 4) else 24) if i + 1 < 6 else RZ - 104, ease(f)); figs = chain9(c, t, b2, 4, kid, .5) + [(y - 1, lambda c: hero(c, x, y - 150 * h, 330, halo=True, look=(.8, .1), mood='happy', hands=((-.24, -.06 - .14 * h), (.24, -.06 - .14 * h)), feet=feet9(h, False)))]
    runner9(c, t, x - 560, figs, lit=[(x, y - 260 - 150 * h, 2.1)], glow_={k: math.exp(-max(0, b2 + .5 - k) / 2.2) if b2 + .5 >= k else 0 for k in range(6)}, z=.86, cy=600, dark=.34, k_=.92); vignette(c, .4)
def e_grown(c, t, u, d):
    """The grown-ups."""
    b = (t - CROSS) / BEAT - 13.0
    def man(c, j, x, y, h, two, f):
        hh = 95 * h; w = math.sin(t * 17 + j)
        if j == 0: todd9(c, x, y - hh, 430, t, vest=True, hat='fire', hatup=.7 * h, mood='gasp', lean=-.25 * h, hands=((-.30, -.12 + .12 * w), (.30, -.12 - .12 * w)), feet=((-.20 * h - .06, -.06 * h), (.22 * h + .06, -.10 * h)))
        elif j == 1: zed(c, x + 30, y - hh * .8, 420, PEOPLE9[13], t, 0.0, mood='shock', lean=.75 if h > .2 else 1.15, hands=((.30, .06), (.34, .14)), feet=((-.30, -.02), (-.18, -.10 * h)), seed=2)
        else: zed(c, x - 40, y - hh * .6, 420, PEOPLE9[29], t, 0.0, mood='shock', lean=-.5 - .3 * h, hands=((-.26, -.10 + .14 * w), (.28, -.10 - .14 * w)), feet=((.16, -.16), (.02, 0)), seed=3)
    hx, hh, hi, hf = hopx9(b + .60); hx += 40; runner9(c, t, hx - 560, chain9(c, t, b, 3, man, .55) + [(RZ + 20, lambda c: hero(c, hx, RZ + 24 - 120 * hh, 330, halo=True, facing=-1, look=(-.8, .2), mood='scared', hands=((-.24, .02 - .10 * hh), (.18, .10 - .16 * hh)), feet=feet9(hh, False)))], lit=[(hx, RZ - 230 - 120 * hh, 2.1)], z=.90, cy=590, dark=.34, k_=.92); vignette(c, .4)
def e_cow(c, t, u, d):
    """The cow just does it."""
    q = A('n4v', 2) - .1; k = clamp((t - q) / 1.05); x0, x1 = 2.0 * PIT, 3.0 * PIT; x = lerp(x0 + 60, x1 - 40, ease(k)); h = 4 * k * (1 - k); y = lerp(RZ + 66, RZ + 26, k); l = math.sin(math.pi * k); b_ = max(0, u - 0); dip = 14 * math.exp(-max(0, t - q - 1.05) / .12) if k >= 1 else 0
    figs = [(y, lambda c: cow9(c, x, y - 190 * h + dip, 400, t, legs=(.5 * l, .9 * l, .9 * l, .5 * l), tilt=-.14 * math.cos(math.pi * k) * l, look=(.1, .1), vests=4)), (RZ + 20, lambda c: hero(c, x1 + 250, RZ + 26, 330, halo=True, facing=-1, look=(-.8, -.2 - .3 * h), mood='shock', hands=((-.10, -.02), (.10, -.02))))] + [(RZ + 60, lambda c, j=j: zed(c, x0 - 260 + 90 * j, RZ + 62, 360, PEOPLE9[(j * 11 + 6) % 48], t, 0.0, look=(.9, -.3 * h), mood='shock', seed=j)) for j in range(2)]
    runner9(c, t, lerp(x0 + 480, x1 - 160, ease(u / d)), figs, lit=[(x1 + 200, RZ - 230, 2.0)], z=1.02, dark=.36, k_=.92); vignette(c, .42)
def e_believe(c, t, u, d):
    """He would like to have a picture of that."""
    q = A('n4v', 9) - .1
    with light_(T9, .86), Look(c, 960, 560, eas(u, d, 1.0, 1.07), box=(0, 0, W, H)):
        nightroof9(c, t, church=False, tod=T9); cowhead9(c, 1330, 470, 250, t, look=(-.4, .1), blink=bl(t, 1)); line(c, [(1330, 760), (1330, 1200)], 330, inkk()); line(c, [(1330, 760), (1330, 1200)], 306, Q('FBF7EF')); rr(c, 1140, 830, 380, 400, 40); fs(c, 'FF7A2E', 14); rr(c, 1140, 900, 380, 40, 4); fl8(c, 'FFF3B8'); cowhead9(c, 1330, 470, 250, t, look=(-.4, .1), blink=bl(t, 1))
        bust(c, 560, 560, 170, t, halo=True, mood='shock' if t < q else 'sad', look=(.9, -.1), hands=((-1.0, 3.2), (1.75, .75))); phone9(c, 905, 640, 118, .08, t, lambda c: (c.set_source_rgb(.06, .06, .12), c.paint(), rr(c, -.26, -.18, .52, .30, .04), c.set_source_rgb(*rgb('FF6B5A')), c.set_line_width(.05), c.stroke(), c.rectangle(.27, -.09, .06, .12), fillc(c, 'FF6B5A'), c.rectangle(-.22, -.14, .07, .22), fillc(c, 'FF6B5A') if int(t * 3) % 2 else c.new_path(), text(c, '0%', 0, .50, .28, rgb('FF6B5A'))))
    shine9(c, 560, 540, 700, .8); vignette(c, .5)
def e_walk(c, t, u, d):
    """All night long: one light goes over and back, over and back."""
    k = u / d; n = 5; tr = (k * n) % 1; ph = int(k * n); go = tr < .56; v = ease(tr / .52) if go else 1 - ease((tr - .56) / .40); X = lerp(24, 332, v); done = ph + (1 if not go else 0); hp = lambda x: 6 * abs(math.sin(x / 52 * math.pi + .5))
    on_ = lambda x: None if x >= PIER0 - 8 else [i for i, q in enumerate(SQ) if q[0] - 6 <= x <= q[0] + BR + 6 and q[1] < 0][0]; y_ = lambda x: -26 if on_(x) in (2, 5) else 0
    with light_(T9, .84):
        cam = mixcam(((172, -430, 200), (182, 6, 30), 46), ((188, -390, 176), (190, 6, 32), 46), ease(k)); P = [X - 10 * j for j in range(7 if go else 1)]
        ex = [(on_(x), x, y_(x), PIERZ if on_(x) is None else TOPB, lambda c, sx, sy, q, j=j, x=x: (hero(c, sx, sy - hp(x) * q, 11 * q, halo=True, facing=1 if go else -1), shine9(c, sx, sy - 9 * q - hp(x) * q, 74 * q, 1.0)) if j == 0 else folk9(c, sx, sy - hp(x) * q, 10 * q, ph * 7 + j, t, T9)) for j, x in enumerate(P) if x > 0]
        ex += [(0, 5 + 6 * (i % 7), -19 + 9 * (i // 7), TOPB, lambda c, sx, sy, q, i=i: folk9(c, sx, sy, 9 * q, i, t, T9)) for i in range(max(0, 33 - 7 * (ph + 1)))] + [(None, PIER0 + 12 + 9 * (i // 2), -3 + 6 * (i % 2), PIERZ, lambda c, sx, sy, q, i=i: folk9(c, sx, sy, 9 * q, 40 - i, t, T9, mood='happy')) for i in range(min(44, 9 * done))]; town9(c, cam, lev9(t), T9, t, church=False, extras=ex, ripple=.6)
        T_ = [cam.pt(x, y_(x), (PIERZ if x > PIER0 - 8 else TOPB) + 5 + hp(x)) for x in range(24, 334, 4)]; m = int(len(T_) * v) if ph == 0 else len(T_); a = .16 + .10 * ph
        if m > 2: pts = [q[:2] for q in T_[:m]]; line(c, pts, 26, rgb('AFC4FF'), .16 + .05 * ph); line(c, pts, 7, rgb('F0F4FF'), .30 + .10 * ph)
    vignette(c, .45)
# ---------------- Birdie ----------------
def e_birdie(c, t, u, d):
    """She is the last one. The first gap is six feet wide."""
    q = A('n4x', 4) - .1; X = 0
    figs = [(RZ + 24, lambda c: birdie9(c, 60, RZ + 30, 320, t, look=(.8, .3), mood='calm', blink=bl(t))), (RZ + 10, lambda c: rocker9(c, -170, RZ + 10, 330, t, .03 * math.sin(t * 1.5), empty=True)), (RZ + 22, lambda c: hero(c, PIT - 250, RZ + 26, 350, halo=True, facing=-1, look=(-.8, 0), mood='calm' if t < q else 'scared', hands=((-.30, -.02), (.15, .16))))]
    runner9(c, t, eas(u, d, 330, 390), figs, lit=[(PIT - 260, RZ - 240, 1.9)], z=eas(u, d, 1.10, 1.22), cy=590, dark=.36, k_=.92); vignette(c, .45)
def e_chair(c, t, u, d):
    q = S1('b7') + .25; k = ease((t - q) / .3)
    with light_(T9, .90), Look(c, 960, 560, eas(u, d, 1.0, 1.08), box=(0, 0, W, H)):
        nightroof9(c, t, church=False, tod=T9); bust(c, 560, 600, 160, t, halo=True, mood='shock', look=(.8, 0), hands=((-1.4, 1.5), (1.6, 1.5))); rocker9(c, 610, 1330, 560, t, .08, empty=True) if t > q - .45 else rocker9(c, 1010, 1230, 560, t, 0, empty=True); sleeve_ = None
        bust9(c, 1330, 560, 170, 'birdie', t, mood='calm' if t < q else 'strict', talk=talk('b7', t), look=(-.7, 0) if t < q else (.7, .1), hands=((-1.6 if t < q - .45 else -1.0, 2.0 if t < q - .45 else 1.9), (1.0, 1.9)) if t < q else ((-1.05, 1.75), (1.05, 1.75)), tilt=0)
        if t > q: [line(c, [(1330 + 250 * math.cos(a), 520 + 250 * math.sin(a)), (1330 + 310 * math.cos(a), 520 + 310 * math.sin(a))], 12, SUN, 1 - clamp((t - q) / .5)) for a in [-2.6 + .52 * i for i in range(7)]]
    shine9(c, 560, 580, 700, .75); vignette(c, .5)
def e_solo(c, t, u, d):
    """Ten beats. She is ten."""
    b = (t - SOLO) / BEAT - 1.0
    if b < 1.96:      # her boots, from above
        p = 4.2; x = hopx9(max(0.0, b)); v = ease(x[3]); i = x[2]; cx = lerp(23 + 52 * i, 23 + 52 * (i + 1), v) if b >= 0 else 17 + 6 * ease(b + 1); x = x if b >= 0 else (0, .5 * abs(math.sin(math.pi * 2 * b)), 0, 0)
        with light_(T9, .92):
            c.save(); c.translate(-(((cx + 40) * 9.2) % W), 0); asphalt9(c, tar=True); c.translate(W, 0); asphalt9(c, tar=True); c.restore()
            q = 9.2 * 52; sx = lambda f_: 960 + (f_ - cx - 14) * 9.2
            for k in range(0, 4): xl, xr = sx(52 * k), sx(52 * k + 46); g = clamp(1 - (b - k) / 2.5) if b >= k else 0; c.rectangle(xr, -20, 6 * 9.2, H + 40); fillc(c, OC[T9]['sea'][2]); [line(c, [(xr + 10, yy + 20 * math.sin(t * 2 + yy)), (xr + 46, yy + 20 * math.sin(t * 2 + yy))], 5, rgb(OC[T9]['crest']), .4) for yy in range(40, 1080, 120)]; [line(c, [(xx, -20), (xx, H + 20)], 20, Q('DCCFB8')) or line(c, [(xx + s_ * 11, -20), (xx + s_ * 11, H + 20)], 5, INK) for xx, s_ in ((xr, 1), (xl, -1))]; (dusty(c, lambda c: (cl(c, [(xl + 34, 260), (xr - 34, 260), (xr - 34, 830), (xl + 34, 830), (xl + 34, 260)], 13, mix(CHALK, SUN, g)), chsign(c, str(k + 1), (xl + xr) / 2 - 120, 660, 330, mix(CHALK, SUN, g))), 1, 4) if 0 <= k < 3 else None)
            two = False; shoes9(c, sx(cx) + 40, 560, 230, 1, 'D9434A', x[1]); (shoes9(c, sx(cx) - 130, 400, 190, -1, 'D9434A', .9 + .3 * x[1]))
        holes9(c, .45, [(1000, 540, 900, .9)]); vignette(c, .45); return
    x, h, i, f = hopx9(min(6.0, b)); n = (i if f < .5 else i + 1); two = n in (2, 4); ya = RZ + (66 if i in (2, 4) else 24) if i < 6 else RZ - 104; yb = RZ + (66 if (i + 1) in (2, 4) else 24) if i + 1 < 6 else RZ + 24; stop = b >= 5
    if stop: x, h, two, ya, yb, f = 5 * PIT, 0, True, RZ + 24, RZ + 24, 0
    y = lerp(ya, yb, ease(f)); td = popt(b, 5.25, .5) if stop else 0
    figs = [(y, lambda c: birdie9(c, x, y - 175 * h, 330, t, lean=.04, mood='laugh' if not stop else 'calm', look=(.2, 0) if not stop else (-.7, 0), feet=((-.12, 0), (.12, 0)) if two and h < .5 else ((-.02, 0), (.05, -.17)), hands=((-.26, -.10 - .16 * h), (.26, -.10 - .16 * h)) if not stop else ((-.26, -.20 * td), (.26, -.20 * td))))]
    hx = min(hopx9(b - .55)[0], 4.42 * PIT); hh = hopx9(b - .55)[1] if b < 4.9 else 0; hx, hh = (hx, hh) if b < 4.9 else (lerp(4.35 * PIT, 5 * PIT - 250, ease((b - 4.9) / .7)), 4 * clamp((b - 4.9) / .7) * (1 - clamp((b - 4.9) / .7))); figs.append((RZ + 23, lambda c: (hero(c, hx, RZ + 24 - 130 * hh, 330, halo=True, mood='shock', look=(.8, 0), hands=((-.10, -.12), (.16, -.12))), rocker9(c, hx + 40, RZ + 24 - 130 * hh - 160, 230, t, .3 * math.sin(t * 6), empty=True))))
    runner9(c, t, lerp(x - 120, 5 * PIT - 100, ease((b - 4.2) / 1.2)), figs, lit=[(hx, RZ - 260 - 130 * hh, 2.0)], glow_={k: math.exp(-max(0, b - k) / 1.6) if b >= k else 0 for k in range(6)}, z=.96, dark=.36, k_=.92); vignette(c, .42)

# ---------------- twelve feet ----------------
GX, PX, GZ, PZ = 540, 1290, 800, 556         # where the last roof ends, where the pier begins, and how high both are (62 pixels are one foot)
def lastgap9(c, t, tod=T9, over=None, left=(), right=(), ladder=None, extra=None, far=True, wall=True, gate=True):
    """The last roof, twelve feet of water, and the pier, four feet higher."""
    lv = lev9(t) if over is None else over; wl = GZ + 40 - (lv - 36.0) * 62; ink = inkk()
    if far: town9(c, Cam3((285, -90, 48), (300, 160, 34), 52, dy=-110), min(lv, 36.6), tod, t, church=False, pier=False, hide=('brick', 'home', 'house'))
    else: sky3(c, tod, 560, t)
    sea9(c, t, tod, 560, 5); [(line(c, [(PX + 34 + 160 * i, PZ + 20), (PX + 34 + 160 * i, 1100)], 38, ink), line(c, [(PX + 34 + 160 * i, PZ + 20), (PX + 34 + 160 * i, 1100)], 21, Q('6E4A3A'))) for i in range(6)]; [(line(c, [(PX + 44 + 160 * i, PZ + 60), (PX + 184 + 160 * i, PZ + 250)], 17, ink), line(c, [(PX + 44 + 160 * i, PZ + 60), (PX + 184 + 160 * i, PZ + 250)], 8, Q('6E4A3A'))) for i in range(5)]
    poly(c, [(-60, GZ - 44), (GX - 14, GZ - 44), (GX, GZ + 60), (-60, GZ + 60)]); fs(c, '665E6E', 10); line(c, [(-60, GZ - 44), (GX - 14, GZ - 44)], 8, Q('DCCFB8')); rr(c, -60, GZ + 50, GX + 68, 28, 6); fs(c, 'DCCFB8', 9); c.rectangle(-60, GZ + 78, GX + 60, 300); fs(c, 'B5614C', 10); [line(c, [(-60, GZ + 104 + 28 * i), (GX, GZ + 104 + 28 * i)], 4, ink, .3) for i in range(7)]
    if ladder: ladder(c)
    [f(c) for f in left]; sea9(c, t + 2, tod, wl + 60 if lv < 36 else wl + 44, 8, a=1 if lv < 36 else .84); rr(c, PX - 16, PZ - 4, 900, 46, 6); fs(c, 'B98A5C', 10); [line(c, [(PX + 34 + 48 * i, PZ), (PX + 34 + 48 * i, PZ + 38)], 4, ink, .45) for i in range(14)]; [f(c) for f in right]; (extra(c) if extra else None)
def bridge9(c, k=1.0, x0=440, y0=GZ - 8, x1=1370, y1=PZ - 10, rot=0.0, a=1.0):
    """The old ladder, lying over the gap."""
    n = 13; xa, ya = x0, y0; xb, yb = lerp(x0, x1, k), lerp(y0, y1, k); dx, dy = -14, -34
    for i in range(n): p = (i + .5) / n; P = [(lerp(xa, xb, p), lerp(ya, yb, p)), (lerp(xa, xb, p) + dx, lerp(ya, yb, p) + dy)]; line(c, P, 18, inkk()); line(c, P, 9, Q('D9A85A'))
    for ox, oy in ((dx, dy), (0, 0)): line(c, [(xa + ox, ya + oy), (xb + ox, yb + oy)], 24, inkk()); line(c, [(xa + ox, ya + oy), (xb + ox, yb + oy)], 12, Q('E8BC6E'))
def pierfolk9(t, tod=T9, n=5, mood='happy', first=30, s=300, look=None, hop=None): return [lambda c, i=i: (zed(c, PX + 120 + 128 * i, PZ - 2 - (hop(i) if hop else 0), s, PEOPLE9[(first + i * 5) % 48], t, 0.0, look=look or (-.8, .3), face=-1, mood=mood, seed=i)) for i in range(n)]
def e_big(c, t, u, d):
    q = A('n4y', 6) - .1; k = popt(t, q, .24, 1.8)
    with light_(T9, .82), Look(c, eas(u, d, 880, 950), 600, eas(u, d, 1.12, 1.03), box=(0, 0, W, H)):
        lastgap9(c, t, left=[lambda c: folk9(c, 40, GZ + 20, 330, 11, t, T9, mood='shock'), lambda c: folk9(c, 150, GZ + 26, 330, 19, t, T9, mood='shock'), lambda c: todd9(c, 270, GZ + 34, 440, t, hat='fire', mood='uhoh', look=(.8, .2)), lambda c: birdie9(c, 380, GZ + 38, 280, t, look=(.8, .1), mood='worry'), lambda c: hero(c, 478, GZ + 40, 330, halo=True, look=(.8, .4), mood='shock')])
        if k > .02: ya = 470; [line(c, P, w_, q_) for w_, q_ in ((30, INK), (13, SUN)) for P in ([(GX, ya), (lerp(GX, PX, min(1, k)), ya)], [(GX, ya - 40), (GX, ya + 40)], [(PX, ya - 40), (PX, ya + 40)])]; label9(c, '12 FEET', (GX + PX) / 2, ya - 110, 100, k, SUN)
    holes9(c, .42, [(520, 560, 1000, .95)]); shine9(c, 470, 560, 760, .7); vignette(c, .45)
def e_twelve(c, t, u, d):
    """The one thing in town that is exactly twelve feet and a bit."""
    q = S0('n4y') + (A('n4y', 21) - S0('n4y')) - .28; k = ease((t - q + .5) / .75); land = t > q + .25; v = t - q - .25; sh = 9 * math.exp(-v / .10) * math.sin(v * 70) if land else 0; w1 = A('n4y', 17) - .1
    with light_(T9, .82), Look(c, 940, 600 + sh, eas(u, d, 1.04, 1.12), box=(0, 0, W, H)):
        if t < q - .6:      # they bring it
            x = lerp(-420, 60, ease(u / 2.0)); 
            def carry(c): [zed(c, x + 130 * i, GZ + 34, 340, PEOPLE9[(i * 13 + 3) % 48], t, 0.0, walk=u * 9 + i if u < 2.0 else None, hands=((-.10, -.10), (.12, -.10)), look=(.8, 0), seed=i) for i in range(3)]; bridge9(c, 1, x - 260, GZ - 190, x + 560, GZ - 196)
            lastgap9(c, t, left=[lambda c: todd9(c, 440, GZ + 38, 430, t, hat='fire', mood='calm', facing=-1, look=(-.8, 0)), carry]); a = popt(t, w1, .22) * (1 - ease((t - q + .75) / .15)); label9(c, 'NEVER FIT ANY HOUSE', 700, 330, 64, a, PAPER)
        else:
            rot = lerp(1.35, 0, k); L_ = math.hypot(1370 - 440, PZ - GZ - 2); a0 = math.atan2(PZ - 10 - GZ + 8, 1370 - 440) - rot; lastgap9(c, t, ladder=lambda c: bridge9(c, 1, 440, GZ - 8, 440 + L_ * math.cos(a0), GZ - 8 + L_ * math.sin(a0)), left=[lambda c: hero(c, 300, GZ + 40, 340, halo=True, look=(.8, -.4 * (1 - k)), mood='shock' if not land else 'happy', hands=((.10, .02), (.22, .02))), lambda c: todd9(c, 170, GZ + 44, 440, t, hat='fire', mood='gasp' if not land else 'laugh', look=(.8, -.3 * (1 - k)), hands=((.12, .02), (.26, .0)))])
            if land: label9(c, 'IT FITS', 930, 330, 120, popt(v, .02, .2, 2.2), SUN); [line(c, [(1370 + 60 * math.cos(b_), PZ - 20 + 60 * math.sin(b_)), (1370 + 150 * math.cos(b_), PZ - 20 + 150 * math.sin(b_))], 12, SUN, 1 - clamp(v / .4)) for b_ in [-2.8 + .5 * i for i in range(6)]] if v < .4 else None
    holes9(c, .40, [(440, 560, 1050, .95)]); shine9(c, 330, 560, 760, .65); vignette(c, .45)
def e_over(c, t, u, d):
    """Everybody is over. Except him."""
    k = clamp(u / 2.0); q = A('n4z', 7) - .1; tod = 'pre9'; f = (t * 1.6)
    with light_(tod, .66), Look(c, lerp(1000, 900, ease(u / d)), 600, lerp(1.10, 1.02, ease(u / d)), box=(0, 0, W, H)):
        x = lerp(760, 1480, k); y = lerp(GZ - 8 - 80 * (760 - 440) / 930, PZ, min(1, (x - 440) / 930)) - 8
        lastgap9(c, t, tod, over=35.7, ladder=lambda c: bridge9(c), right=pierfolk9(t, tod, 5) + [lambda c: todd9(c, x, y if x < 1330 else PZ, 420, t, hat='fire', mood='happy', look=(.6, 0), facing=1, feet=((.12 * math.cos(u * 9), -.05 * max(0, math.sin(u * 9))), (-.12 * math.cos(u * 9), -.05 * max(0, -math.sin(u * 9)))) if k < 1 else None)], left=[lambda c: hero(c, 330, GZ + 40, 340, halo=True, look=(.8, -.2), mood='calm' if t < q else 'happy', hands=((-.15, .19), (.20, -.22 + .05 * math.sin(t * 9))) if t < q else None)])
        k2 = popt(t, q, .22); label9(c, 'YOU', 330, 400, 76, k2, SUN); (poly(c, [(300, 442), (360, 442), (330, 482)]), fill_stroke(c, SUN, 8, INK)) if k2 > .5 else None
    shine9(c, 330, 560, 520, .4); vignette(c, .42)
def e_takes(c, t, u, d):
    """The water comes over the edge, and takes the ladder."""
    q = A('n4z', 16) - .15; k = clamp((t - q) / 1.7); tod = 'pre9'; lv = lerp(35.75, 36.35, ease(u / 1.6)); fl = ease(k)
    with light_(tod, .70), Look(c, eas(u, d, 820, 900), 610, eas(u, d, 1.16, 1.06), box=(0, 0, W, H)):
        def lad(c): bridge9(c, 1, 440 + 130 * fl, GZ - 8 + 150 * fl ** 1.5, 1370 - 90 * fl, PZ - 10 + 420 * fl ** 1.5) if k < .98 else None
        lastgap9(c, t, tod, over=lv, ladder=lad, right=pierfolk9(t, tod, 5, 'shock'), left=[lambda c: hero(c, 330, GZ + 40, 340, halo=True, look=(.6, .5) if k < .2 else (.8, .3), mood='shock', hands=((-.22, -.10), (.24, -.08)) if k > .02 else None)]); y = GZ + 110
        if k > .5: v = ease((k - .5) / .5); xl = 900 - 500 * max(0, t - q - .85); [line(c, [(xl - 300, y + 14 * dy), (xl + 300, y + 14 * dy + 6)], w_, q_) for dy in (0, 3) for w_, q_ in ((20, inkk()), (10, Q('E8BC6E')))]; [line(c, [(xl - 270 + 60 * i, y), (xl - 270 + 60 * i, y + 42)], 10, Q('D9A85A')) for i in range(10)]
        for i in range(10): xx = -40 + 70 * i; (curve(c, f'M{xx} {GZ + 40 + 6 * math.sin(t * 3 + i):.1f} C{xx + 20} {GZ + 30} {xx + 40} {GZ + 30} {xx + 60} {GZ + 40 + 6 * math.sin(t * 3 + i + 1):.1f}', 5, 'FFDDB8', .6) if lv > 36 else None)
    vignette(c, .42)
def e_gap(c, t, u, d):
    """Twelve feet. His legs."""
    q = A('n4q', 2) - .1; tod = 'pre9'
    with light_(tod, .72), Look(c, *((900, 600, eas(u, d, 1.02, 1.08)) if t < q else (430, 700, 1.62 + .03 * (t - q))), box=(0, 0, W, H)):
        lastgap9(c, t, tod, right=pierfolk9(t, tod, 5, 'shock'), left=[lambda c: hero(c, 440, GZ + 40, 340, halo=True, look=(.7, .7) if t < q else ((.0, .95) if t < q + 1.1 else (.8, .1)), mood='scared', hands=None if t < q else ((-.13, .16), (.13, .16)))])
        if t < q: ya = 470; k = popt(u, .1, .22); [line(c, P, w_, q_) for w_, q_ in ((30, INK), (13, EMBER)) for P in ([(GX, ya), (PX, ya)], [(GX, ya - 40), (GX, ya + 40)], [(PX, ya - 40), (PX, ya + 40)])]; label9(c, '12 FEET', (GX + PX) / 2, ya - 110, 100, k, EMBER)
        else: k = popt(t, q + .15, .22); label9(c, '2 FEET', 640, 806, 50, k, SUN); [line(c, P, w_, q_) for w_, q_ in ((16, INK), (7, SUN)) for P in ([(530, 734), (530, 838)], [(512, 734), (548, 734)], [(512, 838), (548, 838)])] if k > .2 else None
    vignette(c, .42)

# ---------------- five ----------------
def beat9(t): return (t - SINGT) / BEAT
def e_town(c, t, u, d):
    """The town starts to sing. Only the town."""
    b = beat9(t); h = hopk(b % 1 * .999) if b > 0 else 0; m = lambda i: .75 * abs(math.sin(t * 7 + i)) if t > SINGT else 0; tod = 'pre9'; cl_ = clamp(1 - (b % 1) / .3) if b > 0 else 0
    with light_(tod, .84), Look(c, eas(u, d, 1000, 930), 560, eas(u, d, 1.12, 1.02), box=(0, 0, W, H)):
        farview9(c, t, tod, eye=(470, -40, 48), to=(500, 200, 40), level=lev9(t), church=False, hz=440, pier=False); sea9(c, t, tod, 600, 5); c.rectangle(-60, 790, W + 120, 400); fs(c, 'B98A5C', 12); [line(c, [(x, 796), (960 + (x - 960) * 1.5, 1100)], 6, inkk(), .45) for x in range(-300, 2300, 120)]
        crowdline9(c, t, [60 + 122 * i for i in range(16)], 800, 330, 2, tod, mood='happy', up=lambda i: .02 * h, arms='clap')
        cow9(c, 1235, 915, 380, t, face=-1, look=(-.7, 0)); who = ((220, 'k', 1), (430, 'k', 3), (1500, 'k', 4), (1700, 'k', 2)); [mabel9(c, x, 950, 300, t, kid=k, mood='laugh' if t > SINGT else 'calm', talk=m(i), look=(-.8, 0), up=.05 * h, hands=((-.05 - .10 * (1 - cl_), -.02), (.05 + .10 * (1 - cl_), -.02))) for i, (x, _, k) in enumerate(who)]
        birdie9(c, 650, 950, 350, t, mood='sing' if t > SINGT else 'worry', talk=m(5), look=(-.7, 0), hands=((-.05 - .12 * (1 - cl_), -.02), (.05 + .12 * (1 - cl_), -.02))); mabel9(c, 860, 960, 310, t, mood='laugh' if t > SINGT else 'worry', talk=m(6), look=(-.8, 0), up=.06 * h)
    vignette(c, .35)
def e_back(c, t, u, d):
    """He walks all the way back to the first roof."""
    b = beat9(t); k = ease(u / (d * .86)); X = lerp(290, 14, k); tn = u > d * .88
    with light_('pre9', .78): cam = mixcam(((285, -205, 86), (258, 0, 36), 46), ((36, -200, 80), (78, 0, 34), 46), ease(u / d)); i = [j for j, q in enumerate(SQ) if q[0] - 5 <= X <= q[0] + BR + 5 and q[1] < 0][0]; town9(c, cam, 35.9, 'pre9', t, church=False, extras=[(i, X, (-26 if i in (2, 5) else -6), TOPB, lambda c, sx, sy, q: (hero(c, sx, sy, 9.4 * q, halo=True, facing=1 if tn else -1, look=(.8 if tn else -.6, 0), mood='cross' if tn else 'calm', feet=((.13 * math.cos(u * 14), -.05 * max(0, math.sin(u * 14))), (-.13 * math.cos(u * 14), -.05 * max(0, -math.sin(u * 14)))) if not tn else None), shine9(c, sx, sy - 7 * q, 34 * q, .7)))] + [(None, PIER0 + 8 + 9 * (j // 2), -4 + 8 * (j % 2), PIERZ, lambda c, sx, sy, q, j=j: folk9(c, sx, sy - 1.0 * q * hopk((b + j * .1) % 1 * .999), 8 * q, j, t, 'pre9', mood='happy')) for j in range(30)], ripple=.6)
    vignette(c, .4)
def e_run(c, t, u, d):
    """One, one, two, one, two, one, through the water."""
    b = beat9(t) - 9.0; x, h, i, f = hopx9(max(0.0, min(5.0, b))); n = i if f < .5 else i + 1; two = n in (2, 4)
    if b >= 5: x = 5 * PIT + 285 * ease((b - 5) / 1.95); h = 0; ya = yb = RZ + 24; f = 0; two = False
    else: ya = RZ + (66 if i in (2, 4) else 24); yb = RZ + (66 if (i + 1) in (2, 4) else 24)
    y = lerp(ya, yb, ease(f)); hh = 180 * h; ph = b * 11; run_ = b >= 5 or b < 0; x = x if b >= 0 else -260 + 260 * ease(b + 1)
    def sp(c):
        k0 = max(0, i if b < 5 else 5)
        if b < 0: return
        v = (b - k0) * BEAT if b < 5 else 9; R = random.Random(k0); yl = RZ + (66 if k0 in (2, 4) else 24)
        if v < .42: [(disc(c, k0 * PIT + a_ * (40 + 520 * v) * (.4 + .6 * R.random()), yl + 26 - (620 * v - 1450 * v * v) * (.4 + .6 * R.random()), R.uniform(3, 9)), fillc(c, 'E6F0FF', .85)) for a_ in [R.uniform(-1, 1) for _ in range(30)]]; oval(c, k0 * PIT, yl + 24, 60 + 420 * v, 9 + 46 * v); c.set_source_rgba(1, .95, .9, .7 * (1 - v / .42)); c.set_line_width(5); c.stroke()
        if run_: [(disc(c, x - 30 - 46 * R.random() * j_, yl + 20 - 60 * abs(math.sin(ph + j_)) * R.random(), R.uniform(3, 8)), fillc(c, 'E6F0FF', .8)) for j_ in range(1, 9)]
    tod = 'pre9'; runner9(c, t, x + 150 + 160 * ease((b - 4.4) / 2.0), [(y, lambda c: hero(c, x, y - hh, 330, halo=True, feet=feet9(h, two and h < .4) if not run_ else ((.16 * math.cos(ph), -.08 * max(0, math.sin(ph))), (-.16 * math.cos(ph), -.08 * max(0, -math.sin(ph)))), hands=((-.24, -.06 - .16 * h), (.24, -.06 - .16 * h)) if not run_ else ((.16 * math.cos(ph), .02), (-.16 * math.cos(ph), .02)), lean=.14 + .12 * run_, mood='cross', look=(.8, .1)))], lit=[(x, y - hh - 250)], dark=.16, glow_={k: math.exp(-max(0, b - k) / 1.0) if b >= k else 0 for k in range(6)}, over=1.0, tod=tod, k_=.84, extra=sp, z=.98); vignette(c, .4)
def e_five(c, t, u, d):
    """Slowly, over twelve feet of water. Nobody breathes."""
    D = HOMET - FIVET; k = clamp((t - FIVET) / D); x = lerp(430, PX - 154, k ** .92); yb = lerp(GZ + 36, PZ + 341, k); y = yb - 330 * 4 * k * (1 - k) * .92; tod = 'pre9'; r = ease((k - .55) / .45)
    with light_(tod, .88), Look(c, lerp(760, 1010, ease(k)), lerp(590, 560, k), lerp(1.12, 1.26, ease(k)), box=(0, -80, W, H)):
        lastgap9(c, t * .35, tod, over=36.5, right=[lambda c: chain_todd9(c, t * .3, PX, PZ, 6, tod, hand=(-70 - 20 * (1 - r), 40 - 60 * (1 - r)))], extra=lambda c: hero(c, x, y, 350, halo=True, lean=.30 * (1 - r), feet=((-.22 + .10 * r, -.06), (.20 - .10 * r, -.10 + .06 * r)), hands=((-.26, -.18 + .20 * r), (lerp(.30, .24, r), lerp(-.14, -.30, r))), mood='shock', look=(.9, -.1 - .5 * r))); R = random.Random(3); [(disc(c, 430 + 900 * R.random() * k + R.uniform(-90, 30), GZ + 20 - 300 * R.random() * math.sin(math.pi * min(1, k * 1.25)), R.uniform(4, 10)), fillc(c, 'F2F4FF', .85 * clamp(1 - k / .62))) for _ in range(24)]
    vignette(c, .55)
def chain_todd9(c, t, x, y, n=7, tod='pre9', happy=0.0, hand=(-70, 40), pull=0.0):
    """Todd lies over the edge, and behind him the whole town holds on to his overalls. hand: where his hand is, from the corner of the pier."""
    s = 470; w = 5 * math.sin(t * 13) * (1 - happy); X = x + 110 + 26 * pull; hip = (X + 1.45 * s * .10, y + 6 - s * .16); sh = (hip[0] - math.sin(1.45) * s * .24, hip[1] - math.cos(1.45) * s * .24); H_ = ((x + hand[0] - sh[0]) / s, (y + hand[1] - sh[1]) / s)
    [zed(c, x + 330 + 118 * i + w + 26 * pull, y - 2 + 6 * (i % 2), 330, PEOPLE9[(31 + 5 * i) % 48], t, 0.0, look=(-.8, .3), face=-1, lean=.42 + .05 * math.sin(t * 9 + i), hands=((-.27, .16), (-.22, .20)), feet=((-.16, 0), (.06, 0)), mood=('happy' if happy > .5 else 'shock') if i % 2 == 0 else ('happy' if happy > .5 else None), seed=i) for i in range(n - 1, -1, -1)]
    todd9(c, X, y + 6, s, t, hat='fire', facing=-1, lean=-1.45, crouch=1.0, mood='happy' if happy > .5 else 'gasp', look=(-.7, .5), hands=((-.10, .20), H_), feet=((.40, -.04), (.34, -.02)))
    p, q = (hip[0] - 24, hip[1] - s * .10), (x + 330 + w + 26 * pull - 330 * .16, y - 330 * .50); [line(c, [p, ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 + 4), q], w_, q_) for w_, q_ in ((34, inkk()), (18, Q('4A78B8')))]; disc(c, *q, 17); fs(c, 'FFD35A', 7)
def e_home(c, t, u, d):
    """Somebody has him."""
    v = max(0.0, t - HOMET); sw = .24 * math.exp(-v / .8) * math.sin(v * 7) if v > 0 else -.04; up = ease((v - 1.15) / 1.3); tod = 'pre9'; px, py = PX - 70, PZ + 40 + 16 * math.exp(-v / .25) * math.sin(v * 16) - 150 * up; s = 350
    with light_(tod, .92), Look(c, lerp(1010, 1140, ease(v / 1.2)), 560 + 7 * math.sin(v * 50) * math.exp(-v / .12) - 40 * up, lerp(1.26, 1.14, ease(v / 1.4)), box=(0, -80, W, H)):
        lastgap9(c, t, tod, over=36.6, right=[lambda c: chain_todd9(c, t, PX, PZ, 6, tod, happy=1.0 if v > .45 else 0.0, hand=(px - PX, py - PZ), pull=min(1, .3 * v) + .5 * up)])
        with At(c, px, py, 1, sw): hero(c, -84, 301, s, halo=True, hands=((-.20, .06), (.24, -.30)), feet=((-.13 - .05 * math.sin(v * 8), -.05), (.09 + .05 * math.sin(v * 8), -.02)), mood='shock' if v < .35 else 'laugh', talk=.4 if v > .35 else 0, look=(.5, -.7)); disc(c, 0, 0, 24); fs(c, SKT, 9); [line(c, [(-14 + 9 * i, -14), (-16 + 9 * i, 6)], 5, inkk(), .55) for i in range(4)]
        if v < .5: [line(c, [(px + 60 * math.cos(b_), py + 60 * math.sin(b_)), (px + (110 + 160 * v) * math.cos(b_), py + (110 + 160 * v) * math.sin(b_))], 12, SUN, 1 - v / .5) for b_ in [i * math.pi / 5 for i in range(10)]]
    vignette(c, .4)
NOHUD = {'card4', 'e_ladder', 'e_ask', 'e_barber', 'e_mama', 'e_sign', 'e_gen'}
FACTS = [(A('n4n', 19) - .1, S1('n4n') + .35, 'CDC')]
SHOTS_D = [(CS[4], card4), (A('n4a', 4) - .10, e_foot), (S0('n4b') - .12, e_ask), (A('n4b', 12) - .10, e_barber), (S0('n4c') - .12, e_corner), (S0('n4d') - .10, e_waving), (S0('k4') + .06, e_cheer), (S0('t4') - .08, e_follow), (S0('n4e') - .08, e_tanks), (A('n4e', 8) - .12, e_knows), (A('n4e', 17) - .12, e_edge), (S0('n4f') - .10, e_nobody), (S0('b4') - .05, e_road), (S0('b5') - .12, e_face), (A('b5', 7) - .14, e_mama), (S0('n4h') - .12, e_finish), (S0('b6') - .16, e_sing), (S0('m3') - .14, e_better), (S0('n4i') - .14, e_words), (S0('n4j') - .12, e_turn), (S0('n4k') - .12, e_pier), (S0('n4l') - .12, e_yell), (A('n4l', 2) - .10, e_hear), (S0('n4m') - .12, e_bye), (S0('n4n') - .12, e_where), (A('n4n', 10) - .12, e_flow), (S0('n4o') - .12, e_drawn),
           (G(0) - .16, e_count), (S0('n4p') - .10, None), (S1('n4p') + .06, e_zoom), (S0('n4r') - .12, e_ladder), (S0('n4s') - .12, e_sign), (A('n4s', 10) - .14, e_gen), (S0('n4t') - .12, e_first), (CROSS - .02, e_cross), (S0('n4u') - .12, e_kids), (A('n4u', 11) - .14, e_grown), (S0('n4v') - .12, e_cow), (A('n4v', 5) - .14, e_believe), (S0('n4w') - .12, e_walk), (S0('n4x') - .12, e_birdie), (S0('b7') - .14, e_chair), (SOLO - .04, e_solo), (S0('n4y') - .12, e_big), (A('n4y', 8) - .14, e_twelve), (S0('n4z') - .12, e_over), (A('n4z', 9) - .14, e_takes), (S0('n4q') - .12, e_gap), (S0('k5a') + .02, e_town), (SINGT + 5 * BEAT, e_back), (SINGT + 8 * BEAT - .02, e_run), (FIVET - .10, e_five), (HOMET - .05, e_home)]
def e_look(c, t, u, d):
    """The chalk. The town. The chalk."""
    q = A('n4p', 5) - .1; r = ease((t - q) / .3); z = 1.0 + .10 * ease(u / d)
    with light_(T9, .86):
        cam = farview9(c, t, T9, eye=(-70, -64, 60), to=(200, 10, 30), fov=54, level=lev9(t), church=False, hz=None, dim=.10)
        with Look(c, 960, 560, z): bust(c, lerp(960, 760, r), 640, 230, t, mood='calm' if t < q + .5 else 'shock', look=(0, 1.0) if t < q - .0 else (.8, -.15), blink=1.0 if 0 < t - q - .30 < .10 else 0, spark=.9 * ease((t - q - .5) / .3) if t > q + .5 else None, hands=((-1.0, 3.2), (1.0, 3.2)))
    screen(c, 960, 1100, 760, 'FFF0C0', .30 * (1 - r)); vignette(c, .45)
SHOTS_D = [(a, f or e_look) for a, f in SHOTS_D]
