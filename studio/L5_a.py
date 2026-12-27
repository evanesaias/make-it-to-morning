"""Long 5, first part: the opening and night one."""
from L5_base import *

# ---------------- helpers for all three parts ----------------
MO = (1500, 190, 62, .8)
def wide5(c, t, tod, s=560, x=960, y=850, lamp=0.0, who=None, z=1.0, cx=960, cy=540, px=0.0, moon=MO, sun=None, trees=(), mesa=1, back=None, front=None, hz=640, wire=False, free=(620, 1300), wind=.4, shimmer_=0.0, clouds=(), k=None, seed=5, tw=1.0, rot=0.0, booth=True, **b):
    """The booth in the desert. back(c), front(c): things behind it and before it; b: everything booth5 understands."""
    with Look(c, cx, cy, z, rot):
        desert5(c, t, tod, hz=hz, px=px, moon=moon if OC[tod]['st'] > .3 else None, sun=sun, trees=trees, mesa=mesa, free=free, wind=wind, shimmer_=shimmer_, clouds=clouds, seed=seed, tw=tw)
        with light_(tod, k):
            if back: back(c)
            if booth: (wire5(c, x, y, s, t) if wire else None); booth5(c, x, y, s, t, lamp, who, **b)
            if front: front(c)
def inb(t, phone=None, s=.58, x=.03, **k): return lambda c: him5(c, x, -.03, s, t, phone=phone, **k)
def cordto(phone): return (-.09, -.40) if phone == 'l' else (.13, -.40)
def pack3(c, t, X=((300, 760, 90, 1), (400, 752, 84, 1), (350, 790, 74, 1)), howl=0.0, eyes=0.0, **k): [coysit5(c, x, y, s, i, t, howl, f, eyes=eyes, **k) for i, (x, y, s, f) in enumerate(X)]
def words5(c, s, x, y, size, k, col=PAPER, rot=0.0, stroke=.14, ink=INK):
    if k > .02: c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); text(c, s, 0, size * .35, size, col, stroke=size * stroke, stroke_col=ink); c.restore()
def bubble5(c, x, y, w, h, k=1.0, tail=None, col=PAPER):
    if k <= .02: return
    c.save(); c.translate(x, y); c.scale(k, k); c.set_line_join(cairo.LINE_JOIN_ROUND); rr(c, -w / 2, -h / 2, w, h, min(w, h) * .3); fill_stroke(c, col, 11)
    if tail: tx, ty = tail; poly(c, [(-26, h / 2 - 12), (tx, ty), (34, h / 2 - 12)]); fillc(c, INK); poly(c, [(-13, h / 2 - 14), (tx * .86, ty * .9 + h * .02), (21, h / 2 - 14)]); fillc(c, col)
    c.restore()

# ---------------- opening ----------------
def s_lost(c, t, u, d):
    """The first picture is the cover: very much night, a phone booth, and somebody who walks up to it. Three pairs of eyes far left; nobody mentions them before the end of the night."""
    z = cam(u, d, 1.0, 1.16); hx = lerp(560, 690, u / d)
    wide5(c, t, 'open5', 330, 1160, 800, z=z, cx=1000, cy=610, trees=((270, 760, 300, 3), (1660, 720, 210, 5)), free=(500, 1400), wire=True, front=lambda c: (him5(c, hx, 850, 150, t, feet=((-.10 * math.cos(t * 6), -.05 * max(0, math.sin(t * 6))), (.10 * math.cos(t * 6), -.05 * max(0, -math.sin(t * 6)))), mood='tired', look=(.6, 0), lean=.08), [eyes5(c, x, y, 5, t, i) for i, (x, y) in enumerate(((452, 676), (490, 682), (524, 690)))])); vignette(c, .5)
def s_booth(c, t, u, d):
    """Just a phone booth. He stops and looks up at it."""
    z = cam(u, d, 1.0, 1.06); wide5(c, t, 'open5', 760, 1140, 940, z=z, cx=1000, cy=560, wire=True, trees=((180, 780, 380, 3),), free=(300, 1600), front=lambda c: him5(c, 640, 960, 330, t, mood='shock', look=(1, -.5)), hz=690, eyes=1); vignette(c, .5)
def s_ring(c, t, u, d):
    """The phone, close. It shakes, and there is a hole where the 1 should be."""
    g = ringing(t); z = 1.0 + .10 * ease(u / d) + .012 * g * math.sin(t * 70)
    with Look(c, 960, 520, z):
        back5(c, t, 'open5', moon=(1560, 170, 60, .8))
        with light_('open5', .82): phone5(c, 960, 500, 860, t, 'hook', ring=g, detail=2, eyes=1.0)
    rings5(c, 960, 470, t, [(a, a + q) for a, q, w in RINGS[:2]], v=900, r0=300, w=12); [ringword5(c, x, y, 150, t - a, .98, rot=r) for (a, q, w), x, y, r in zip(RINGS[:2], (400, 1530), (250, 330), (-.10, .10))]; vignette(c, .5)
def s_pick(c, t, u, d):
    """He takes it with both hands."""
    k = ease((u - .5) / .4); booth_in(c, t, 'open5', 0, dict(mood='scared' if u < 1.5 else 'sad', look=(-.5, .1), far=1 - k, other=(-1.55, 1.05) if k > .5 else None, shiver=.5), z=cam(u, d, 1.02, 1.16), dx=60, dy=-30, moon=(1560, 170, 60, .8), hand='off' if u > .35 else 'hook', cord=u > .35); vignette(c, .5)
def s_beautiful(c, t, u, d):
    """For two seconds the whole night is gold."""
    c.set_source_rgb(*rgb('FFB84A')); c.paint(); g = cairo.RadialGradient(960, 470, 50, 960, 470, 1200); [g.add_color_stop_rgb(p, *rgb(q)) for p, q in ((0, 'FFF6CE'), (.4, 'FFD36A'), (1, 'F2813E'))]; c.set_source(g); c.paint(); c.save(); c.translate(960, 470); c.rotate(u * .12)
    for i in range(16): c.rotate(math.pi / 8); poly(c, [(0, 0), (1500, -110), (1500, 110)]); fillc(c, (1, 1, .9), .20)
    c.restore(); R = random.Random(3)
    for i in range(16): a, b = R.uniform(80, 1840), R.uniform(60, 860); q = max(0, math.sin(t * 2.2 + i * 1.7)); starflash(c, a, b, 34 * q + 1, .8 * q)
    r = 220 + 12 * ease(u / d); talker5(c, 960, 430, r, t, -1, other=(-1.55, 1.05), mood='sad', look=(0, -.7), cord=(330, 1100))
    for k in (-1, 1): v = (u * .55 + (k > 0) * .3) % 1; drop5(c, 960 + k * r * .42, 470 + 170 * v, 20, 1 - v * .5)
    vignette(c, .25, (.5, .2, .05))
def drop5(c, x, y, r, a=1.0): c.new_path(); c.move_to(x, y - r * 1.6); c.curve_to(x + r * 1.0, y - r * .2, x + r, y + r * .6, x, y + r * .8); c.curve_to(x - r, y + r * .6, x - r * 1.0, y - r * .2, x, y - r * 1.6); c.close_path(); c.set_source_rgba(*rgb('8FDCFF'), a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(r * .22); c.stroke()
def s_warranty(c, t, u, d):
    """The gold goes out like a lamp."""
    booth_in(c, t, 'open5', 0, dict(mood='tired', look=(0, 0), blink=1 if 1.5 < u < 1.62 else 0), z=1.16 - .02 * u, dx=60, dy=-30, moon=(1560, 170, 60, .8)); a = 1 - ease(u / .16); wash(c, (1, .78, .35), a); k = pop(u, .35, .22); tag3(c, 'EXTENDED WARRANTY', 1500, 250, 62, k, INK, PAPER, .05); vignette(c, .5)
def titlewords5(c, t, y=250):
    k = pop(t, S0('title') - .06, .26)
    if k <= 0: return
    g = cairo.LinearGradient(0, y + 10, 0, y + 175)
    for q, col in ((0, 'FFE79A'), (.45, 'FFC23D'), (1, 'FF6438')): g.add_color_stop_rgb(q, *rgb(col))
    with Cam(c, k, 960, y): text(c, 'CAN YOU MAKE IT TO', 960, y - 40, 104, PAPER, stroke=16, track=2); text(c, 'MORNING?', 960, y + 150, 210, source=g, stroke=24, track=2)
def s_title(c, t, u, d): wide5(c, t, 'open5', 430, 960, 900, z=cam(u, d, 1.04, 1.0), wire=True, who=inb(t, 'l', mood='sad', look=(-.3, .3)), hand='off', to=cordto('l'), trees=((270, 780, 320, 3), (1650, 730, 230, 5)), moon=None, eyes=1); titlewords5(c, t); vignette(c, .5)

# ---------------- night one ----------------
def cardshot(n):
    def f(c, t, u, d): card5(c, t, u, n, fingt(n))
    f.__name__ = f'card{n}'; return f
def s_drive(c, t, u, d):
    """A real road, a sign that says where the road goes, and he takes the other way."""
    x = u * 620; desert5(c, t, 'three5', hz=600, px=x * .7, plants=.8, trees=(((1500 - x * .7) % 2600 - 200, 720, 300, 5),)); road5(c, t, x, 'three5', 0, 780, 170); sx = 2050 - x * 1.0
    line(c, [(sx - 150, 800), (sx - 150, 330)], 26, INK); line(c, [(sx + 150, 800), (sx + 150, 330)], 26, INK); rr(c, sx - 270, 250, 540, 270, 22); fill_stroke(c, rgb('2C8A5A'), 16); text(c, 'HIGHWAY', sx, 345, 74, PAPER); text(c, 'STRAIGHT ON', sx, 445, 66, PAPER)
    with light_('three5'): car5(c, 780 + 20 * math.sin(u), 905, 620, t, roll=x * .02, who=face_in(t, (.5, 0))); dust5(c, 470, 900, 90, t, .35)
    vignette(c, .3)
def face_in(t, look=(0, 0), mood='calm', **k): return lambda c: (c.save(), c.translate(.030, -.262), c.scale(.001, .001), head(c, 0, 0, 62, mood=mood, look=look, halo=False, **k), c.restore())
def s_eleven(c, t, u, d):
    """Look at the other gauge. Nobody says a word about it."""
    dash5(c, t, 'three5', 0, lambda c: map_screen(c, t, pop(u, A('n1a', 9) - (t - u), .25), ease(u / 1.2)), gas=.10, warn=1 if int(t * 2) % 2 else .2, z=cam(u, d, 1.0, 1.07), x=1000, y=520); vignette(c, .3)
def s_dirt(c, t, u, d):
    """The road gets worse with every word."""
    t0 = t - u; k = ease((t - A('n1a', 16)) / .8) + ease((t - A('n1a', 21)) / .9); x = u * 640; desert5(c, t, 'three5', hz=600, px=x * .7, plants=.8, trees=tuple(((q - x * .7) % 2800 - 300, y, s, i) for q, y, s, i in ((700, 710, 260, 3), (1700, 730, 330, 5), (2500, 716, 280, 8)))); road5(c, t, x, 'three5', k, 780, 170)
    with light_('three5'): dust5(c, 700, 905, 150, t, .25 + .35 * k); car5(c, 960, 905 + 5 * k * noise(t * 2.4), 620, t, roll=x * .02, who=face_in(t, (.5, 0), 'calm' if k < 1.2 else 'scared'))
    for w, a, xx in (('ROAD', A('n1a', 14), 420), ('DIRT', Z('n1a', 17) - .25, 960), ('SAND', Z('n1a', 22) - .25, 1500)): tag3(c, w, xx, 250, 76, pop(t, a, .2), INK, (PAPER, 'E8B98A', 'FFE0A0')[('ROAD', 'DIRT', 'SAND').index(w)], .04 * math.sin(xx))
    vignette(c, .3)
def s_phoneoff(c, t, u, d):
    k = u > .75; dash5(c, t, 'three5', 2, lambda c: map_screen(c, t, 0, 1, pop(u, .15, .2)), gas=.04, warn=1 if int(t * 3) % 2 else .2, shake_=1, off=ease((u - 1.15) / .12), z=cam(u, d, 1.35, 1.5), x=1230, y=430); vignette(c, .35)
def s_carstop(c, t, u, d):
    v = ease(u / 1.3); x = 300 * v; desert5(c, t, 'three5', hz=600, px=x, trees=((1500 - x, 740, 330, 5),)); road5(c, t, x / .7, 'three5', 2, 780, 170)
    with light_('three5'): car5(c, 860 + 90 * v, 905 + 8 * math.sin(u * 38) * (1 - v), 640, t, roll=x * .03, who=face_in(t, (.3, .1), 'shock'), smoke_=ease((u - 1.0) / .3))
    [words5(c, 'PFFT', 1330 + 60 * i, 640 - 70 * i, 84 + 10 * i, pop(u, .25 + .38 * i, .14, 2.2) * (1 - ease((u - .62 - .38 * i) / .2)), rot=-.1 + .1 * i) for i in range(3)]; vignette(c, .3)
def s_engine(c, t, u, d):
    """He has no idea, and he knows it."""
    y = A('n1b', 17) - (t - u); nod = max(0, math.sin((u - y) * 9)) if y < u < y + .75 else 0; engine5(c, t, (.9 * math.sin(u * 2.2), .8) if u < y - .3 else (0, 0), 'calm' if u < y else 'smug', blink=1 if (u % 2.1) < .1 else 0, tod='three5', nod=nod); vignette(c, .35)
def s_rule(c, t, u, d):
    """Seen from a plane: one of them is a car."""
    z = cam(u, d, .95, 1.10); t0 = t - u; sandtop5(c, t, 'three5', 0, 0, z)
    with light_('three5'), Top(c, 0, 0, z): poly(c, [(-1200, -190), (1200, 90), (1200, 230), (-1200, -50)]); fillc(c, rgb('E8C08A'), .8); cartop5(c, -210, -30, 430, .115); himtop5(c, 380, 230, 62, 2.4, 0, t)
    a, b = A('n1c', 10), A('n1c', 16); tag3(c, 'CAR', 700, 240, 76, pop(t, a, .2), INK, 'FFE28A', -.04); tag3(c, 'YOU', 1390, 900 - 250, 44, pop(t, b - .1, .2), INK, PAPER, .05); r = 270 + 20 * math.sin(t * 5); c.new_path(); c.arc(746, 508, r, 0, 2 * math.pi); c.set_source_rgba(*GRN, .9 * ease((t - a) / .3)); c.set_line_width(12); c.stroke()
    fact_tag(c, t, S0('n1c') + 1.0, S1('n1c') - .3, 'NATIONAL PARK SERVICE'); vignette(c, .3)
def s_known(c, t, u, d):
    """The road goes left. He points right."""
    desert5(c, t, 'late5', hz=610, trees=((1660, 740, 330, 5),), free=(300, 1500));
    with light_('late5'): car5(c, 640, 900, 640, t, hood=1, face=-1); him5(c, 1230, 930, 380, t, mood='smug' if u < 1.0 else 'calm', look=(.8, -.1), hands=((-.15, .19), (.30, -.10) if u > .7 else (.15, .19)))
    tag3(c, 'HIGHWAY  3 MILES', 1440, 250, 60, pop(t, A('n1d', 2), .22), INK, 'BFE8C8', .03); vignette(c, .3)
def jug5(c, x, y, s): c.save(); c.translate(x, y); rr(c, -s * .34, -s * .78, s * .68, s * .78, s * .10); fill_stroke(c, Q('A9DCF6'), s * .05, inkk()); rr(c, -s * .34, -s * .50, s * .68, s * .28, s * .02); fillc(c, Q('F6FBFF')); text(c, 'WATER', 0, -s * .30, s * .16, Q(BELL)); rr(c, -s * .13, -s * .96, s * .26, s * .20, s * .04); fill_stroke(c, Q(BELL), s * .045, inkk()); c.restore()
def s_trunk(c, t, u, d):
    """The trunk: water, a blanket. The lid comes down on both."""
    k = ease((u - 1.15) / .28); desert5(c, t, 'late5', hz=470, plants=.6);
    with light_('late5'):
        rr(c, 330, 420, 1260, 620, 60); fill_stroke(c, Q(CARY), 20, inkk()); rr(c, 430, 470, 1060, 330, 30); fill_stroke(c, mix(Q('3A3040'), inkk(), .3), 15, inkk()); jug5(c, 660, 790, 270); jug5(c, 870, 790, 270); rr(c, 1010, 640, 420, 150, 50); fill_stroke(c, Q('E8506A'), 14, inkk()); [line(c, [(1040 + 90 * i, 650), (1040 + 90 * i, 780)], 12, Q('FFC0CC')) for i in range(5)]; [(rr(c, x, 822, 190, 90, 24), fill_stroke(c, Q('E8354A'), 13, inkk())) for x in (370, 1360)]; rr(c, 800, 818, 320, 90, 10); fill_stroke(c, Q(PAPER), 12, inkk()); text(c, 'OOPS 11', 960, 886, 66, Q(INK))
        y = lerp(-260, 440, k); rr(c, 370, y, 1180, lerp(330, 380, k), 44); fill_stroke(c, mix(Q(CARY), (1, 1, 1), .10), 18, inkk()); rr(c, 900, y + 300, 120, 36, 12); fill_stroke(c, Q(STEEL), 9, inkk())
    if 0 < u - 1.42 < .3: words5(c, 'CLUNK', 1300, 280, 120, pop(u, 1.42, .1, 2), rot=.08)
    vignette(c, .3)
def s_note(c, t, u, d):
    """The note. It does not say when, and it does not say where to."""
    c.set_source_rgb(*rgb('8FC0D8')); c.paint(); g = cairo.LinearGradient(0, 0, W, H); g.add_color_stop_rgb(0, *rgb('BFE0EA')); g.add_color_stop_rgb(1, *rgb('5E90B4')); c.set_source(g); c.paint(); [(poly(c, [(q, 0), (q + 160, 0), (q - 360, H), (q - 520, H)]), fillc(c, (1, 1, 1), .16)) for q in (500, 820, 1700)]; k = out_back(u / .22, 1.6)
    with light_('day5'), Cam(c, max(.02, k), 960, 480, rot=-.03): note_(c, 960, 470, 860, ['BACK IN', 'AN HOUR'], 0, 'FFF6D8', .20, False); line(c, [(960 + 330, 640), (960 + 390, 600)], 1, INK, 0)
    line(c, [(-40, 1010), (1240, 700)], 44, INK); line(c, [(-40, 1010), (1240, 700)], 20, rgb('4A5270')); rr(c, 300, 830, 520, 60, 10) if False else None; vignette(c, .3)
def s_shortcut2(c, t, u, d):
    """The dirt road bends left. His way does not."""
    z = cam(u, d, 1.0, 1.10); sandtop5(c, t, 'late5', 0, 0, z)
    with light_('late5'), Top(c, 0, 0, z):
        P = bezl([(-1100, 420), (-500, 330), (-240, 60), (-420, -260), (-300, -700)]); line(c, P, 150, rgb('F6D8A0'), .75); cartop5(c, -345, 235, 270, -.55); q = track5(c, bezl([(-250, 200), (100, 90), (500, 60), (1100, -60)]), u / d * .75, 10); himtop5(c, q[0][0], q[0][1], 84, -.10, t, t)
    tag3(c, 'SHORTCUT', 1330, 330, 66, pop(t, Z('n1d', 29) - .45, .2), PAPER, 'E8354A', -.05); vignette(c, .35)
def s_sixhours(c, t, u, d):
    """Night. No road, no car, no highway."""
    wide5(c, t, 'night5', booth=False, z=cam(u, d, 1.12, 1.0), trees=((300, 760, 260, 8), (1560, 740, 330, 3)), free=(700, 1200), front=lambda c: him5(c, 960, 900, 230, t, mood='tired', look=(.4 * math.sin(u * 1.5), .1), lean=.10, crouch=.2)); vignette(c, .5)
def s_this(c, t, u, d):
    """There is this. Then the camera goes down the wire, and the wire goes down, too."""
    k = ease((t - A('n1f', 4)) / 1.6); wide5(c, t, 'night5', 700, 960, 900, z=lerp(1.0, 2.0, k), cx=lerp(960, 1190, k), cy=lerp(540, 790, k), wire=True, trees=((230, 780, 330, 3),), free=(300, 1600), hz=680, front=lambda c: him5(c, 520, 930, 280, t, mood='shock', look=(1, -.2)) if k < .9 else None); vignette(c, .5)
def s_859(c, t, u, d):
    """8:58. 8:59."""
    a = A('n1f', 17) - (t - u); g = ringing(t); wide5(c, t, 'night5', 640, 960, 940, ring=g, z=1.0 + .05 * ease(u / d), hz=660, free=(400, 1500), who=None, front=lambda c: him5(c, 520, 950, 260, t, mood='shock', look=(1, 0))); big_time5(c, '8:59' if u > a - .05 else '8:58', 'PM', 960, 190, 1 + .16 * math.exp(-max(0, u - a) * 9) * (u > a - .05)); rings5(c, 860, 520, t, [(RINGS[2][0], RINGS[2][0] + 1.0)], v=900, r0=60); ringword5(c, 1430, 480, 140, t - RINGS[2][0], 1.0, rot=.08); vignette(c, .5)
def big_time5(c, hm, ap, x, y, z=1.0):
    w1, w2 = tw(hm, 110), tw(ap, 46); w = w1 + 14 + w2; c.save(); c.translate(x, y); c.scale(z, z); rr(c, -w / 2 - 44, -74, w + 88, 148, 74); c.set_source_rgba(*INK, .88); c.fill(); text(c, hm, -w / 2, 39, 110, PAPER, align='l'); text(c, ap, -w / 2 + w1 + 14, 37, 46, SUN, align='l'); c.restore()
def s_yes(c, t, u, d):
    """The happiest customer she ever had."""
    v = t >= S0('n1g'); j = abs(math.sin((t - S0('n1g')) * 7)) * 26 if v else 0; booth_in(c, t, 'night5', 0, dict(mood='happy' if v else 'shock', talk=0, other=(1.9, .2 + .5 * math.sin(t * 9)) if v else None, look=(-.3, 0)), y=430 - j, z=1.04, moon=(1560, 170, 60, .8), ring=0)
    for i, (w, a) in enumerate((('YES!', A('n1g', 0)), ('BROKEN!', A('n1g', 4) - .1), ('ALL OF THEM!', A('n1g', 7)))): words5(c, w, (1560, 1600, 1500)[i], (190, 330, 480)[i], (130, 100, 86)[i], pop(t, a, .18, 2), (SUN, PAPER, SUN)[i], (.08, -.05, .04)[i])
    vignette(c, .45)
def s_talks(c, t, u, d):
    """She does not stop, because she can't."""
    booth_in(c, t, 'night5', 0, dict(mood='calm' if u < .5 else 'tired', look=(-.6, .2)), z=1.10, dx=30, moon=(1560, 170, 60, .8)); c.save(); c.rectangle(0, 0, 900, 260); c.restore(); R = random.Random(2)
    for i in range(7): v = (u * .9 + i / 7) % 1; line(c, [(820 - 700 * v, 480 - 330 * v + 30 * math.sin(i)), (820 - 700 * v - 90, 480 - 330 * v + 30 * math.sin(i))], 20, INK, 1 - v); line(c, [(820 - 700 * v, 480 - 330 * v + 30 * math.sin(i)), (820 - 700 * v - 90, 480 - 330 * v + 30 * math.sin(i))], 9, SAY['robot'], 1 - v)
    vignette(c, .45)
def s_menu(c, t, u, d):
    """What one can press."""
    c.set_source_rgb(*rgb('17244E')); c.paint(); [(c.new_path(), c.arc(960, 1250, 300 + 190 * i + 120 * ((t * .5) % 1), math.pi, 2 * math.pi), c.set_source_rgba(*SAY['robot'], .10), c.set_line_width(16), c.stroke()) for i in range(7)]
    for i, (n, w, a, col) in enumerate((('1', 'A REAL PERSON', A('m1b', 0), 'FFC93A'), ('2', 'OFF THE LIST, FOREVER', A('m1b', 8), 'FF8A7A'), ('9', 'THIS AGAIN', A('m1b', 17), '9FE8FF'))):
        k = pop(t, a, .24); y = 210 + 235 * i
        if k > .02:
            with light_('day5'), Cam(c, k, 960, y): rr(c, 400, y - 92, 1120, 184, 40); fill_stroke(c, rgb('26356E'), 13); key5(c, 520, y, 150, n, 0, .5 * (t < a + 1.0), rgb(col)); text(c, w, 640, y + 28, 78 if len(w) < 16 else 70, rgb(col), align='l')
    vignette(c, .4)
def robot5(c, x, y, s, t, talk_=0.0):
    """What really talks: a tape machine."""
    c.save(); c.translate(x, y); c.scale(s, s); rr(c, -.6, -.38, 1.2, .76, .07); fill_stroke(c, rgb('4A5A8A'), .030); rr(c, -.52, -.30, 1.04, .46, .05); fill_stroke(c, rgb('1D2648'), .020)
    for k in (-1, 1): c.save(); c.translate(k * .27, -.07); c.rotate(t * 2.6); c.new_path(); c.arc(0, 0, .17, 0, 2 * math.pi); fill_stroke(c, rgb('D9B28A'), .018); [(c.save(), c.rotate(a), rr(c, .05, -.022, .09, .044, .02), fillc(c, '1D2648'), c.restore()) for a in (0, 2.09, 4.19)]; c.new_path(); c.arc(0, 0, .035, 0, 2 * math.pi); fillc(c, PAPER); c.restore()
    line(c, [(-.27, .10), (-.05, .14), (.05, .14), (.27, .10)], .012, rgb('B07A50')); [(rr(c, -.50 + .10 * i, .215, .08, .10, .02), fill_stroke(c, rgb('E8354A') if i == 4 else PAPER, .014)) for i in range(5)]; [(rr(c, .14 + .055 * i, .30 - .10 * (.25 + talk_ * abs(math.sin(t * 13 + i))), .035, .10 * (.25 + talk_ * abs(math.sin(t * 13 + i))), .01), fillc(c, '6BE58A')) for i in range(7)]; c.restore()
def s_recording(c, t, u, d):
    """Not a person. A machine with two wheels."""
    c.set_source_rgb(*rgb('2B1B4A')); c.paint(); glow(c, 960, 420, 900, rgb('6A4AB0'), .6); robot5(c, 960, 420, 760, t, .8); k = pop(t, A('n1h', 10) - .05, .2, 2); a = A('n1h', 12)
    if k > .02: tag3(c, 'HANG UP', 560, 780, 92, k, PAPER, 'E8354A', -.05)
    tag3(c, "DON'T PRESS ANYTHING", 1270, 790, 66, pop(t, a, .2), INK, PAPER, .03); fact_tag(c, t, A('n1h', 3), S1('n1h'), 'FEDERAL TRADE COMMISSION', y=900); vignette(c, .45)
def s_history(c, t, u, d):
    """The history of hanging up, and him."""
    F = (('CAVE', 'B5794E', 'messy', '5A3A2A'), ('KNIGHT', 'E3AE86', None, None), ('PIRATE', 'D79A72', 'short', '2A2030'), ('MOON', 'F0C8A4', None, None)); [(c.rectangle(384 * i, 0, 386, H), fillc(c, q)) for i, q in enumerate(('8A6A4A', '5A6A8A', '2F7A7A', '20264F', 'E07A3A'))]; [line(c, [(384 * i, -10), (384 * i, H + 10)], 14, INK) for i in range(1, 5)]
    for i, (w, sk, st, hc) in enumerate(F):
        x, y = 192 + 384 * i, 460; b = pop(u, .08 + .20 * i, .2);
        if b < .02: continue
        with Cam(c, b, x, y):
            torso(c, x, y, 105, ('A8703A', '9AA6C4', 'C93A46', 'F0F4FF')[i], 1.3, skin=sk); folk(c, x, y, 105, sk, hc, st or 'bald', beard='big' if i == 0 else None, mood='stern', lit=None)
            if i == 1: c.new_path(); c.arc(x, y, 124, math.pi * .96, math.pi * 2.04); c.line_to(x + 124, y + 20); c.line_to(x + 60, y + 6); c.line_to(x + 60, y - 28); c.line_to(x - 60, y - 28); c.line_to(x - 60, y + 6); c.line_to(x - 124, y + 20); c.close_path(); fill_stroke(c, rgb('C6D0E4'), 11); line(c, [(x, y - 124), (x + 30, y - 200), (x - 40, y - 190)], 18, rgb('E8354A'))
            if i == 2: c.new_path(); c.move_to(x - 150, y - 62); c.curve_to(x - 90, y - 210, x + 90, y - 210, x + 150, y - 62); c.curve_to(x + 60, y - 100, x - 60, y - 100, x - 150, y - 62); c.close_path(); fill_stroke(c, rgb('23263F'), 11); line(c, [(x - 100, y - 60), (x + 100, y + 14)], 12, INK); oval(c, x + 36, y + 2, 32, 28); fillc(c, INK)
            if i == 3: c.new_path(); c.arc(x, y, 150, 0, 2 * math.pi); c.set_source_rgba(.8, .93, 1, .25); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgb(*PAPER); c.set_line_width(12); c.stroke()
        s = ease((u - .55 - .20 * i) / .10);
        with light_('day5'): handset5(c, x + 6, lerp(690, 800, s), 210, 1.57); rr(c, x - 120, 830, 240, 60, 16); fill_stroke(c, rgb('2A2D4C'), 11)
        words5(c, 'CLICK', x, 700, 56, pop(u, .60 + .20 * i, .12, 2.2) * (1 - ease((u - 1.1 - .2 * i) / .2)), SUN)
    k = pop(u, .9, .22)
    if k > .02:
        with Cam(c, k, 1728, 460): bust(c, 1728, 440, 125, t, hands=(None, (.95, -.6)), mood='happy')
        with Cam(c, k, 1728, 460): line(c, [(1728 + 119, 365), (1728 + 119, 318)], 30, INK); line(c, [(1728 + 119, 365), (1728 + 119, 318)], 14, EMBER)
    vignette(c, .25)
def s_look(c, t, u, d):
    """His finger comes, and has nowhere to go."""
    z = cam(u, d, 1.0, 1.55); k = ease(u / .9)
    with Look(c, 960 - 150 * ease(u / d), 540 - 220 * ease(u / d), z):
        c.set_source_rgb(*rgb('1A2350')); c.paint(); glow(c, 960, 540, 1000, rgb('4A5CA8'), .5)
        with light_('night5', .86): pad5(c, 960, 560, 880, t, eyes=0 if u < 1.5 else 1, look=(.4, .6), blink=1 if 1.9 < u < 2.0 else 0)
        q = lerp(1300, 430, k); fingr5(c, lerp(1100, 735, k), q + 26 * math.sin(u * 5), 190, -.12)
    vignette(c, .55)
def s_noone(c, t, u, d):
    """There is no one."""
    wide5(c, t, 'night5', 250, 960, 740, z=cam(u, d, 1.35, .98), cy=560, trees=((200, 730, 190, 8), (1690, 720, 230, 3)), free=(800, 1100), who=inb(t, 'l', mood='sad', look=(1, 0)), hand='off', to=cordto('l'), wind=.7); vignette(c, .55)
def s_two(c, t, u, d):
    a, b = A('n1j', 8) - (t - u), A('n1j', 10) - (t - u); c.set_source_rgb(*rgb('1A2350')); c.paint(); glow(c, 960, 540, 1000, rgb('4A5CA8'), .5); z = cam(u, d, 1.06, 1.0)
    with Look(c, 960, 540, z), light_('night5', .86): pad5(c, 960, 530, 720, t, lit={'2': ease((u - a) / .15), '9': ease((u - b) / .15)}, eyes=1 if u > 2.3 else 0)
    vignette(c, .5)
def s_911(c, t, u, d):
    """Nine. Hole. Hole."""
    t0 = t - u; c.set_source_rgb(*rgb('5A1626')); c.paint(); glow(c, 960, 460, 1000, rgb('C23A46'), .6)
    with light_('day5'):
        for i, (ch, a) in enumerate((('9', A('n1j', 21)), ('1', A('n1j', 26)), ('1', A('n1j', 30) - .05))):
            x = 460 + 500 * i; k = pop(t, A('n1j', 13) + .12 * i, .22); hit = ease((t - a) / .12) if t > a else 0
            if k <= .02: continue
            with Cam(c, k * (1 + .06 * math.exp(-max(0, t - a) * 7) * (t > a)), x, 460):
                rr(c, x - 215, 250, 430, 420, 50); fill_stroke(c, rgb('9AA7C6'), 16)
                if i == 0: key5(c, x, 460, 330, '9', 0, hit)
                else: hole5(c, x, 460, 330, t, 1 if hit > .5 and i == 1 else 0, (0, .3), 3 + i)
            if t > a: words5(c, 'OK' if i == 0 else 'NO', x, 760, 96, pop(t, a, .16, 2), rgb('6BE58A') if i == 0 else rgb('FFB0A0'), (-.05, .04, -.04)[i])
    fact_tag(c, t, A('n1j', 13), S1('n1j'), 'FCC: 911 IS FREE', y=880); vignette(c, .4)
def sitphone(c, t, x, y, s, look=(0, 0), mood='calm', blink=0.0, side=-1, **k): r = sit(c, x, y, s, t, hug=.6, mood=mood, look=look, blink=blink, **k); hx, hy = r['head']; q = r['r']; handset5(c, hx + side * q * 1.10, hy + q * .25, q * 1.5, side * -.16, -side); c.new_path(); c.arc(hx + side * q * 1.16, hy + q * .35, q * .27, 0, 2 * math.pi); fill_stroke(c, EMBER, q * .11)
def s_nine(c, t, u, d):
    """He sits on the floor of the booth with the only voice there is."""
    wide5(c, t, 'night5', 1180, 960, 1130, z=cam(u, d, .92, 1.0), cy=600, hz=640, free=(200, 1700), hand='off', to=(-.10, -.28), who=lambda c: (c.save(), c.scale(.001, .001), sitphone(c, t, 30, -36, 400, (0, 0), 'calm', 1 if u > 1.2 else 0), c.restore()), eyes=0); vignette(c, .55)
def flat5(c, t, x0, x1, y, amp, col, w=9): note5(c, [(x0, y), (x1, y)], t, 9, col, 1, amp, w)
def s_after(c, t, u, d):
    """The line gets quiet. He does not hang up."""
    q = 1 - ease((t - A('n1k', 18)) / 1.6); m = max(0, talk('m1c', t)); z = cam(u, d, 1.0, 1.22); booth_in(c, t, 'night5', 0, dict(mood='calm', blink=0 if (u % 2.6) > .12 else 1, look=(-.7, .1)), z=z, dx=40, dy=-30, moon=(1560, 170, 60, .8), dim=.12)
    amp = 46 * q * (.6 + .4 * math.sin(t * 5)) + 52 * m
    rr(c, 90, 800, 720, 110, 55); c.set_source_rgba(*INK, .8); c.fill(); note5(c, [(130, 855), (770, 855)], t, 9, SAY['robot'], 1, amp + 1.5, 7, ink=False)
    b = t - T_BEEP1
    if 0 <= b < .6: a = 1 - ease((b - .24) / .3); [(c.new_path(), c.arc(450, 855, 70 + 420 * b + 26 * j, 0, 2 * math.pi), c.set_source_rgba(*(YEL, BLU)[j], .9 * a), c.set_line_width(12), c.stroke()) for j in (0, 1)]; words5(c, 'BEEP', 450, 720, 90, pop(b, 0, .1, 2) * (a > .05))
    vignette(c, .55)
def s_feels(c, t, u, d): wide5(c, t, 'night5', 520, 960, 860, z=cam(u, d, 1.7, 1.45), cy=680, who=inb(t, 'l', mood='sad', look=(.1, -.7)), hand='off', to=cordto('l'), trees=((300, 760, 260, 8),)); vignette(c, .55)
def whistler(c, t, W_, x=620, y=430, r=190, tod='night5', lamp=0.0, long_=False, **k):
    """Him outside, from the waist up. He whistles, and the note goes out over the desert."""
    on = max([wsine(t, a, q) for a, q in W_] + [0.0]); bust(c, x, y, r, t, hands=((-1.4, 1.5), (-.15 + .1, 1.0)) if False else ((-1.1, 3.1), (.62, .92)), mood='shock' if on > .1 else 'calm', look=(.9, -.1), **k)
    for a, q in W_:
        v = t - a
        if 0 <= v < q + 1.1: x0 = x + r * .9 + max(0, v - q) * 1500; x1 = x + r * .9 + v * 1500; (note5(c, [(x0, y + r * .45), (min(x1, 2100), y + r * .45 - (min(x1, 2100) - x0) * .12)], t, max(2, (min(x1, 2100) - x0) / 130), YEL, 1, 26, 13) if min(x1, 2100) - x0 > 60 else None)
def s_whistle(c, t, u, d):
    """Three times. That means help."""
    desert5(c, t, 'night5', hz=640, moon=MO, trees=((1560, 760, 330, 3),), z=1.15, zx=700, zy=640)
    with light_('night5'): booth5(c, 210, 1010, 800, t, 0)
    whistler(c, t, [(a, .5) for a in W3[0]]); [words5(c, str(i + 1), 1180 + 190 * i, 220, 150, pop(t, a, .15, 2), SUN) for i, a in enumerate(W3[0])]; fact_tag(c, t, S0('n1m') + .3, S1('n1m') + .4, '3 OF ANYTHING = HELP. BE READY UTAH'); vignette(c, .5)
def ridge5(c, t, tod, howl, X=None, y=700, z=1.0, col=None, n=3):
    """A black hill against the sky with coyotes on it. X: [(x, size, which, face)]."""
    P = OC[tod]; desert5(c, t, tod, hz=900, plants=.4, moon=(1420, 250, 120, .95), z=z, zx=960, zy=640); c.new_path(); c.move_to(-60, H + 40); [c.line_to(x, y + 60 * math.sin(x * .0021 + .6) + 14 * math.sin(x * .011)) for x in range(-60, W + 90, 30)]; c.line_to(W + 60, H + 40); c.close_path(); fillc(c, mix(rgb(P['g'][2]), rgb(P['tint']), .55)); X = X or ((760, 330, 0, 1), (1080, 310, 1, 1), (1310, 300, 2, 1))
    with light_(tod): [coysit5(c, x, y + 60 * math.sin(x * .0021 + .6) + 14 * math.sin(x * .011) + 14, s, i, t, howl, f) for x, s, i, f in X]
def s_answer(c, t, u, d):
    a, q = HOWLS[0]; h = wsine(t, a, q, .25); ridge5(c, t, 'night5', h, z=1 + .03 * u)
    for i, x in enumerate((880, 1200, 1390)): v = t - a - .12 * i; (note5(c, [(x, 360 + 60 * (i == 2)), (x - 60 - min(900, v * 700), 250 - 40 * i)], t, 4 + v * 3, BLU, 1 - ease((v - q) / .4), 24, 11) if 0 < v < q + .4 else None)
    vignette(c, .5)
def s_three(c, t, u, d):
    """Twenty pairs of eyes. Then three coyotes."""
    k = A('n1o', 7) - (t - u); desert5(c, t, 'night5', hz=600, moon=MO, free=(300, 1650), plants=.6); R = random.Random(9)
    for i in range(20): x, y = 90 + 92 * i + R.uniform(-20, 20), 690 + 110 * R.random(); a = 1 - ease((u - k) / .15); (eyes5(c, x, y, 11, t, i, a) if a > .02 else None); (words5(c, 'POOF', x, y, 30, .8 * (1 - ease((u - k - .1) / .3)), rgb('C8D0F0')) if k < u < k + .4 and i % 4 == 0 else None)
    e = ease((u - k) / .2); q = lerp(.25, 1, e)
    with light_('night5'): [coyfront5(c, x, 930, s, i, t, lit=.10 + .70 * e, look=(.2 * math.sin(t + i), .1), tilt=(.0, 0, .22)[i] * ease((t - A('n1o', 9)) / .4), eyes=1 - e) for i, x, s in ((0, 640, 500), (1, 1290, 480), (2, 965, 500)) if e > .02]
    tag3(c, '20', 960, 190, 110, pop(t, A('n1o', 4), .2) * (u < k), INK, PAPER); tag3(c, '3', 960, 190, 130, pop(u, k, .18, 2), INK, 'FFE28A'); fact_tag(c, t, S0('n1o') + .5, S1('n1o') + .3, 'NATIONAL PARK SERVICE', y=1010 - 100); vignette(c, .5)

SHOTS_A = [(0, s_lost), (A('h1', 13) - .10, s_booth), (RINGS[0][0] - .02, s_ring), (S0('h3') - .10, s_pick), (S0('m0a') - .05, s_beautiful), (S0('m0b') - .06, s_warranty), (S0('title') - .22, s_title),
           (CS[1], cardshot(1)), (S0('n1a') - .08, s_drive), (A('n1a', 5) - .08, s_eleven), (A('n1a', 13) - .10, s_dirt), (A('n1a', 23) - .06, s_phoneoff), (S0('n1b') - .10, s_carstop), (A('n1b', 6) - .20, s_engine), (S0('n1c') - .10, s_rule), (A('n1c', 19) - .10, s_known), (A('n1d', 7) - .10, s_trunk), (A('n1d', 15) - .05, s_note), (A('n1d', 25) - .12, s_shortcut2), (S0('n1e') - .12, s_sixhours),
           (S0('n1f') - .10, s_this), (A('n1f', 15) - .10, s_859), (S0('m1a') - .20, s_yes), (A('n1g', 11) - .20, s_talks), (S0('m1b') - .08, s_menu), (S0('n1h') - .08, s_recording), (A('n1h', 15) - .10, s_history), (S0('n1i') - .10, s_look), (A('n1i', 6) - .10, s_noone), (S0('n1j') - .12, s_two), (A('n1j', 13) - .10, s_911), (S0('n1k') - .12, s_nine), (A('n1k', 15) - .10, s_after), (S0('n1l') - .15, s_feels), (S0('n1m') - .12, s_whistle), (S0('n1n') - .10, s_answer), (S0('n1o') - .10, s_three)]
