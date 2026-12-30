"""Long 12, shots of night seven: her name, the switch, the dark, one of the stars is waving, a telephone rings."""
from L12_set import *
from L12_a import writing12, bridge12, _lhsay
from L12_c import onsheet12, sitting12
from pagekit import _hand, hw
FACTS = []; NOHUD = {'k_boat', 'k_never', 'k_nq', 'k_phone', 'k_radio', 'k_ships', 'k_call', 'k_ring', 'k_gone', 'k_leave', 'k_note', 'k_days', 'k_noticed', 'k_hello'}
def n7_card(c, t, u, d): card12(c, u, t, 7)
def k_run(c, t, u, d):
    a = A('k1', 6) - .10; g = t > a; v = clamp((t - a) / 1.25); x = lerp(-420, 940, v) if g else -500; s = 580
    def front(c, e):
        oval(c, 1330, 900, 200, 22); fillc(c, (.4, .3, .2), .22)
        if v < 1: bottle12(c, 1330, 846 - 8 * abs(math.sin(t * 3)), 290, 1.42, fat=1, cork=.8)
        if g and v < 1: him12(c, x, 1000, s, t, mood='shock', look=(1, .2), **runk(t, 1.1)); [soft(c, x - 150 - 90 * i, 985 - 10 * i, 60 - 9 * i, 26, rgb('FFF3D8'), .7) for i in range(4)]
        elif g: q = ease((t - a - 1.25) / .25); him12(c, 1040 + 70 * q, 1000, s, t, mood='shock', look=(.7, .5), crouch=1.2 * q, lean=.2 * q, hands=((.10, .14), (.26, .10))); bottle12(c, 1330, 760, 300, .35, fat=1, cork=0)
        if not g: [crab12(c, 640 + 170 * i, 960, 170, t, i + 1, 1, (.8, -.2), blink=bl(t, i)) for i in range(2)]
    sea_side(c, t, 'morn12', (980, 580, lerp(1.04, 1.12, u / d)), front=front, y0=750, seed=11, palm=False)
# ================ the way of the thumb ================
W5 = [w[1] for w in L['i5'].words]; W6 = [w[1] for w in L['i6'].words]; PH_ = [0, 4, 8, 11, 16, 23, 27, 32, 35, 37, 40, 44]
def way12(t):
    """(how far the thumb has come, number of the word that is being read)."""
    T_ = W5 + W6; j = max([i for i, a in enumerate(T_) if t >= a - .05] or [-1])
    if j < 0: return 0.0, None
    e = ([w[2] for w in L['i5'].words] + [w[2] for w in L['i6'].words])[j]; nx = T_[j + 1] if j + 1 < len(T_) else e + 9; return j + (ease((t - max(e - .05, nx - .32)) / .30) if j + 1 < len(T_) and t > max(e - .05, nx - .32) else 0), j
def _way(c, t, z=1.22, end=None, rubz=True):
    w, j = way12(t); p = max([i for i, a in enumerate(PH_) if (j or 0) >= a]); nx = PH_[p + 1] if p + 1 < len(PH_) else 99; T_ = W5 + W6; cx, cy = CLUST[min(p, 10)]
    if nx < len(T_): k = ease((t - T_[nx] + .42) / .40); qx, qy = CLUST[p + 1]; cx, cy = lerp(cx, qx, k), lerp(cy, qy, k); z = z * (1 - .16 * math.sin(math.pi * k))
    if end: k = ease(end); cx, cy, z = lerp(cx, WW / 2, k), lerp(cy, WH / 2, k), lerp(z, .345, k)
    words12(c, cx, cy + (30 if not end else 0), z, True, way=w, lit=j); vignette(c, .28)
def k_w1(c, t, u, d): _way(c, t)
def k_w2(c, t, u, d): _way(c, t, 1.06)
def k_w3(c, t, u, d): _way(c, t, 1.22, clamp((t - S1('i5') - .02) / .55))
def k_w4(c, t, u, d): _way(c, t, 1.30)
def k_boat(c, t, u, d):
    q = A('i5', 11) - .10; k = t > q
    if not k:      # her boat, and the rock that was in its way
        v = clamp(u / .75); sh = 13 * math.exp(-(u - .75) * 7) * math.sin(u * 80) if u > .75 else 0; sky12(c, 'dusk12', 520, t, 4, 7); w = Sea12('dusk12', 520, amp=.8)
        def f(c):
            with light12('dusk12'): workboat12(c, lerp(420, 860, v ** .8) + sh, 760 - (60 if u > .75 else 0) * min(1, (u - .75) / .1 if u > .75 else 0), 760, t, broken=1 if u > .75 else 0, tilt=-.17 * clamp((u - .75) / .12) + .02 * math.sin(t * 2), lamp=1); rockshape12(c, 1420, 900, 330)
        w.draw(c, t, ins=((6, f),)); boom12(c, 'CRUNCH!', 1290, 330, 170, u - .75, PAPER, -.06, 1.3)
    else:
        e = t - q; rock12(c, t, 'dusk12', (lerp(1000, 1040, e / 1.5), 600, 1.30), who=lambda c: sida12(c, 1060, 752, 300, t, mood='flat', look=(0, .1), blink=bl(t, .2), hands=((-1.75, 1.0), (1.75, 1.0)) if .5 < e < 1.35 else ((-1.0, 2.35), (1.0, 2.35))), th=th12(t, 3), bottles=0)
def k_never(c, t, u, d):
    """From his balcony: his own light, and nothing behind it."""
    th = math.pi / 2 + (u - .45) * 2.2; q = max(0, math.cos(min(math.pi / 2, abs(th - math.pi / 2)))) ** 2
    gallery12(c, t, 'night12', (1080, 480, 1.15), 1, th, lambda c: him12(c, 1010, 742, 470, t, mood='calm', look=(.9, -.1), hands=((-.15, .15), (.24, -.30))), far=lambda c: (glow(c, 1610 + 16 * math.sin(t * 7), 512, 34, rgb('FFE08A'), .9), disc(c, 1610 + 16 * math.sin(t * 7), 512, 4), fillc(c, (1, 1, .85)))); screen(c, 700, 300, 1700, rgb('FFF3C8'), .62 * q); vignette(c, .25)
def k_flash(c, t, u, d):
    k = popt(t, A('k2', 5) - .12, .3); inkpaper12(c, 7); s = 210; x = 560; w = hw('little sun', s); smear12(c, 80, 80 + 60, 470, 1, 3, 1, 200) if False else None; _hand(c, 'little sun', x - w / 2, 470, INKW, 1, s); [ink12(c, [(x + 300 * math.cos(a), 660 + 100 + 0 * 1 + 96 * math.sin(a) * 1), (x + 0 + 372 * math.cos(a) * 1, 760 + 130 * math.sin(a))], 9, t, .0, seed=i) for i, a in enumerate(())]
    disc(c, x, 700, 74); c.set_source_rgba(*INKP, .5); c.fill_preserve(); c.set_source_rgb(*INKW); c.set_line_width(10); c.stroke(); [ink12(c, [(x + 100 * math.cos(a), 700 + 100 * math.sin(a)), (x + (136 + 10 * math.sin(t * 6 + i)) * math.cos(a), 700 + (136 + 10 * math.sin(t * 6 + i)) * math.sin(a))], 10, t, seed=20 + i) for i, a in enumerate(j * math.pi / 5 for j in range(10))]; line(c, [(x + 8, 776), (x + 22, 880)], 22, INKW)
    if k > .02: text(c, '=', 1085, 640, 250 * min(1, k), INK); torch12(c, 1500, 560, 330 * k, -.22 + .10 * math.sin(t * 5)); label12(c, 'FLASHLIGHT', 1450, 830, 92, k, PAPER, INK, .02)
def k_idea(c, t, u, d):
    """idea, without the e."""
    a, b = A('k2', 18) - .10, A('k2', 22) - .10; q = clamp((t - a) / (b - a)); m = ease((t - b - .10) / .28); s = 520; desk12(c, 'rock'); rr(c, 150, 120, 1620, 760, 20); c.set_source_rgb(*PAPR); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke(); y = 660; w = hw('idea', s); x0 = 960 - w / 2; xe, xa = x0 + hw('id', s), x0 + hw('ide', s); g = popt(t, A('k2', 16) - .1, .25); sh = (xa - xe) * m
    glow(c, 960, 520, 520, SUN_L, .5 * min(1, g) * (1 - .4 * q)); I_ = ease((t - b - .36) / .14); xi = x0 + sh * .5; (_hand(c, 'i', xi, y, INKW, 1 - I_, s) if I_ < .99 else None); (_hand(c, 'I', xi + hw('i', s) / 2 - hw('I', s) / 2 - 6, y, INKW, I_, s) if I_ > .01 else None); _hand(c, 'd', xi + hw('id', s) - hw('d', s), y, INKW, 1, s); _hand(c, 'a', xa - sh * .5, y, INKW, 1, s)
    if m < .98: c.push_group(); _hand(c, 'e', xe, y, INKW, 1 - .92 * q, s); smear12(c, xe + 26, xa - 30, y, q, 5, 1, 330); gg = c.pop_group(); c.set_source(gg); c.paint_with_alpha(1 - m)
    dn = ease((t - b) / .3); up = 1 - ease((t - a + .4) / .35); thumb12(c, lerp(xe + 40, xa - 20, q) + 14, y - 130 + 16 * math.sin(t * 34) * (0 < q < 1) + 760 * max(dn, up), 210, -.25)
    vignette(c, .4)
def k_nq(c, t, u, d):
    v = clamp((t - S0('k3') - .1) / (A('k3', 13) - S0('k3') + .0)) ** .9; h = t > A('k3', 13) - .05; map12(c, t, (lerp(860, 1130, ease(u / d)), lerp(640, 520, ease(u / d)), lerp(1.12, 1.42, ease(u / d))), boat=max(.03, v), nqhot=1 if h else 0); boom12(c, 'CRUNCH!', 1230, 240, 140, t - A('k3', 13) + .02, PAPER, -.06, 1.3); vignette(c, .25)
def k_pen(c, t, u, d):
    sky12(c, 'morn12', 640, t, 4, 12); Sea12('morn12', 640).draw(c, t); q = ease((t - S1('i6') - .12) / .35); x, y, r = 900, 560, 240; bust(c, x, y, r, t, mood='shock' if q < .5 else 'happy' if False else 'worry' if False else 'sad', look=(1, .0) if q < .5 else (-.4, .2), pack=False, hands=((-1.0, 3.0), (1.95, .75) if q < .5 else (1.2, 2.6)), bends=(1, 1) if q < .5 else (1, -1), blink=1 if .45 < q < .6 else 0)
    if q < .5: hx, hy = x + 1.95 * r, y + .70 * r; pen12(c, hx - 60, hy + 90, 560, -.62); mitten12(c, hx + 34, hy + 22, 118, .55, cuff=False, fist=True)
# ================ the switch ================
def k_only(c, t, u, d):
    k = ease(u / d); lamp12(c, t, 'morn12', (lerp(1340, 1430, k), lerp(600, 520, k), lerp(1.12, 1.32, k)), on=0, actors=lambda c: him12(c, 1290, 1090, 620, t, mood='shock' if u < .8 else 'calm', look=(.9, -.8), hands=((-.15, .19), (.12, .10)), blink=bl(t, 1.2)))
def k_sign(c, t, u, d):
    k = ease(u / .8); c.set_source_rgb(*rgb('35406E')); c.paint(); [line(c, [(0, y), (W, y)], 6, rgb('28325A')) for y in range(60, H, 190)]; z = lerp(980, 1750, k); cx, cy = lerp(960, 960 - .40 * 1750 * .90, k), lerp(600, 540 - .22 * 1750 * .55, k); sign36(c, cx, cy, z, .02); q = clamp((t - A('k4', 12) - .1) / .5)
    if q > .02: x, y = cx + z * .385, cy + z * .245; line(c, circ12(x, y, z * .20, 40, -2.4, -2.4 + 2 * math.pi * 1.06 * q, z * .125), 17, EMBER)
def k_send(c, t, u, d):
    def act(c): him12(c, 1240, 900, 420, t, mood='calm', look=(.1, .5), hands=((-.15, .10), (.10, .06)), crouch=.35); table12(c, 1020, 700, 430); pad12(c, 1230, 668, 200, pen=False); bottle12(c, 1090, 600, 170, 0, letter=0, cork=0); pen12(c, 1256 + 4 * math.sin(t * 20) * (u > 1.4), 640, 130, -.9); [crab12(c, x, y, 165, t, i, f, (.6, -.6), blink=bl(t, i * .8)) for i, (x, y, f) in enumerate(((800, 930, 1), (960, 990, 1), (1580, 940, -1), (1720, 1000, -1)))]
    home12(c, t, 'eve12', (1230, 640, lerp(1.36, 1.46, u / d)), lamp_=1, dark=.25, table_=False, actors=act); vignette(c, .35)
def k_write(c, t, u, d): writing12(c, t, 'w7', 'w7', 'eve', z=lerp(1.06, 1.12, u / d), y=515); vignette(c, .4)
def k_up(c, t, u, d):
    k = ease(u / d); lamp12(c, t, 'night12', (lerp(1290, 1360, k), lerp(610, 590, k), lerp(1.10, 1.22, k)), actors=lambda c: him12(c, lerp(1010, 1290, ease(u / 1.3)), 1096, 620, t, mood='sad', look=(.9, -.3), **(walkk(t, .9) if u < 1.25 else dict(hands=((-.14, .18), (.16, .14)))), blink=bl(t, .4))); vignette(c, .3)
def k_know(c, t, u, d):
    sky12(c, 'night12', 700, t, 0); glow(c, 300, 460, 900, rgb('FFF0C0'), .55 + .12 * math.sin(th12(t) * 4)); bust(c, 1000, 540, 260, t, mood='sad', look=(-.9, .0), pack=False, hands=((-1.0, 3.0), (1.0, 3.0)), blink=bl(t)); screen(c, 60, 460, 900, rgb('FFF0C0'), .35); vignette(c, .35)
def k_clack(c, t, u, d):
    e = t - T_GO; off = ease((e + .05) / .09); lit = 1 if e < .02 else max(0, 1 - (e - .02) / .10); j = 10 * math.exp(-e * 12) * math.sin(e * 90) if e > 0 else 0
    if lit > .01:
        c.set_source_rgb(*rgb('4A5684')); c.paint(); glow(c, 200, 420, 1300, rgb('FFF0C0'), .55)
        with light12('night12', k=.86):
            switch12(c, 960, 470 + j, 860, off, sign=False); k = ease((u - .02) / .42); yy = 470 + lerp(-.21, .21, off) * 1.5 * 860; x = lerp(1500, 1010, k); mitten12(c, x, yy + 30, 300, -.62, thumb=-1, fist=True)
    if e > 0: wash(c, (.006, .008, .025), 1 - lit)
    if e > -.02: boom12(c, 'CLACK', 960, 430, 190, e + .02, PAPER, -.05, .75)
def eyes12(c, x, y, r, t, look=(0, 0), blink=0.0, a=1.0):
    """All that one can see of him when it is really dark: two eyes, and the little that a moon shines by himself."""
    glow(c, x, y, r * 2.1, rgb('8FA0E8'), .13 * a)
    for s in (-1, 1):
        px, py = x + s * r * .36, y
        if blink > .6: line(c, [(px - r * .16, py), (px + r * .16, py)], r * .07, rgb('AEB8E8'), a)
        else: oval(c, px, py, r * .215, r * .255); fillc(c, rgb('E6EAFF'), a); disc(c, px + look[0] * r * .07, py + look[1] * r * .07, r * .10); fillc(c, (.02, .02, .08), a)
def k_dark(c, t, u, d):
    c.set_source_rgb(*rgb('02030A')); c.paint(); eyes12(c, 960, 470, 260, t, (math.sin(t * 2.2), 0), 1 if .75 < u < .88 or 1.25 < u < 1.36 else 0); [eyes12(c, x, y, 90, t, (math.sin(t * 1.7 + i), 0), bl(t, i * .4), .8) for i, (x, y) in enumerate(((430, 800), (1420, 820), (1580, 790))) if u > .5 + .25 * i]
def k_eye(c, t, u, d):
    k = ease((t - A('k7', 6)) / (A('k7', 13) - A('k7', 6))); c.set_source_rgb(*rgb('0B1030')); c.paint()
    with At(c, 960, 470, 1.0): E_ = lambda: sv(c, 'M-640 0 C-360 -380 360 -380 640 0 C360 380 -360 380 -640 0 Z'); E_(); c.set_source_rgb(*mix(rgb('E6EAFF'), rgb('8E9AD0'), .45)); c.fill(); c.save(); E_(); c.clip(); disc(c, 0, 0, 262); fs(c, 'B85A38', 16); [line(c, [(90 * math.cos(a), 90 * math.sin(a)), (246 * math.cos(a), 246 * math.sin(a))], 7, rgb('8A3E26'), .7) for a in (i * math.pi / 16 for i in range(32))]; disc(c, 0, 0, lerp(70, 205, k)); fillc(c, (.015, .015, .06)); disc(c, -70, -80, 34); fillc(c, (1, 1, 1), .85); disc(c, 60, 70, 14); fillc(c, (1, 1, 1), .5); [disc(c, x, y, 5) or fillc(c, (1, 1, 1), k * .9) for x, y in ((-40, 60), (20, -100), (90, -20), (-110, 20), (10, 130))]; c.restore(); E_(); c.set_source_rgb(*rgb('02030A')); c.set_line_width(20); c.stroke()
    m = int(30 * k); label12(c, f'{m} MIN', 1500, 200, 104, popt(t, A('k7', 6) - .1, .25), INK, SUN, .03, rim=False); fact_tag(c, t, A('k7', 7), S0('k8') + 2, 'NATIONAL PARK SERVICE', y=850)
def ledge12(c, t, wave=0.0, hat=1.0, look=(0, -.8), mood='calm', glow_=.5, x=960, crabs=True, handup=0.0):
    """He on the rail of the balcony, from behind, and a crab next to him: dark shapes in front of the sky."""
    with light12('dark12', k=.34):
        c.rectangle(-50, 968, W + 100, 200); fs(c, '4A5276', 10); [line(c, [(q, 968), (q, 820)], 16, inkk()) for q in range(60, W, 180) if abs(q - x) > 170]; line(c, [(-50, 818), (x - 210, 818)], 18, inkk()); line(c, [(x + 210, 818), (W + 50, 818)], 18, inkk())
        if glow_ > .01: glow(c, x, 700, 420, rgb('9FB0F0'), .30 * glow_)
        r = 118; y = 726; H_ = ((-1.0, 2.5), (1.0, 2.5)) if handup < .05 else ((-1.0, 2.5), (1.35 + .28 * math.sin(t * 9) * handup, lerp(2.5, -.75, handup)))
        if hat > .5: bust(c, x, y, r, t, face=False, pack=False, hands=H_)
        else:
            with nohat12(): bust(c, x, y, r, t, face=False, pack=False, hands=H_)
        if crabs: crab12(c, x + 330, 968, 150, t, 2, -1, (-.4, -.9), blink=bl(t, .8)); crab12(c, x - 330, 968, 140, t, 6, 1, (.4, -.9), blink=bl(t, 1.9))
def k_sit(c, t, u, d): sky_all12(c, t, 800, .035 + .02 * u / d, amp=0); ledge12(c, t, glow_=.8)
STAR1 = (1330, 250)
def k_stars(c, t, u, d):
    a = clamp((t - T_STARS) / 1.15) ** 1.25; q = popt(t, T_STAR1, .5, 1.6) * (1 - .0 * a); z = lerp(1.0, 1.05, u / d)
    with Cam(c, z, 960, 700): sky_all12(c, t, 800, max(.02, a), only=(*STAR1, q) if q > .01 else None); ledge12(c, t, glow_=.8)
def torchfar12(t, x=1490, y=796):
    """Her little sun on the horizon."""
    if t < T_WAVE - .4: return x, y, clamp((t - T_WAVE + 1.0) / .6)
    e = t - T_WAVE; return x + 34 * math.sin(e * 5.6) * min(1, max(0, e) / .3), y - 6 * abs(math.cos(e * 5.6)), 1.0
def farlight12(c, t, x, y, q, k=1.0): glow(c, x, y, 58 * k, rgb('FFD98A'), .95 * q); glow(c, x, y + 26 * k, 40 * k, rgb('FFD98A'), .30 * q); disc(c, x, y, 7.0 * k); fillc(c, (1, 1, .88), q); line(c, [(x, y + 10), (x + 6 * math.sin(t * 5), y + 60 * k)], 5 * k, rgb('FFE0A0'), .35 * q)
def k_wave(c, t, u, d):
    k = ease(clamp((t - T_WAVE - .2) / 2.2)); x, y, q = torchfar12(t); z = lerp(1.05, 1.75, k); cx, cy = lerp(960, 1330, k), lerp(700, 700, k)
    with Look(c, lerp(960, 1300, k), lerp(540 + 160 * (1 - 1 / 1.05), 640, k), z, box=(0, 0, W, H)): sky_all12(c, t, 800, 1.0, only=(*STAR1, 1)); farlight12(c, t, x, y, q); ledge12(c, t, glow_=.8, handup=0)
def k_big(c, t, u, d):
    """The same view twice: with his big light, and without it."""
    a = A('k10', 8) - .10; on = t < a or (A('k10', 9) + .35 < t < A('k10', 9) + .8 and False); x, y, q = torchfar12(t); e = t - a
    if on:
        sky12(c, 'night12', 800, t, 0); Sea12('night12', 800).draw(c, t); farlight12(c, t, x, y, .25); ledge12(c, t, glow_=0); [beam12(c, 960, -140, th_, 2600, .9, .30, flash=0) for th_ in ()]; g = cairo.RadialGradient(960, 60, 40, 960, 300, 1300); [g.add_color_stop_rgba(p, 1, .97, .82, v) for p, v in ((0, 1), (.35, .92), (.7, .66), (1, .34))]; c.set_source(g); c.paint(); label12(c, 'LIGHT ON', 960, 250, 96, popk(u, .25), INK, SUN, -.02, rim=False)
    else:
        with Cam(c, 1 + .05 * ease(e / 3), x, y): sky_all12(c, t, 800, clamp(.25 + e / .7), only=(*STAR1, 1)); farlight12(c, t, x, y, 1.0, 1.35); ledge12(c, t, glow_=.8)
        label12(c, 'LIGHT OFF', 960, 250, 96, popt(t, a, .25), PAPER, INK, -.02); k = popt(t, A('k10', 11) - .1, .3); (disc(c, x, y, 78 * k), c.set_source_rgb(*rgb('FFD34E')), c.set_line_width(9), c.stroke()) if k > .02 else None
def k_says(c, t, u, d):
    vgrad(c, [(0, '0A1030'), (.8, '1E2C66'), (1, '141C48')]); c.rectangle(0, 900, W, 200); fillc(c, '0C1230'); _lhsay(c, 960, 'STAY', 'AWAY!', t, popk(u + .05, .28, 1.3), 'E8404A')
def k_hat(c, t, u, d):
    """He takes off his hat. Without it he is what he has always been: a small moon."""
    q = ease((t - T_HAT + .42) / .42); a = 1.0; x, y, r = 960, 520, 235; sky_all12(c, t, 800, a, only=(*STAR1, 1)); glow(c, x, y, 700, rgb('DDE4FF'), .15 + .55 * q); hx, hy = lerp(x + 40, x + 470, q), lerp(y - 60, y + 40, q); H_ = ((-1.0, 3.0), ((hx - x) / r + .35 * (1 - q), (hy - y) / r - .55 * (1 - q)))
    with light12('night12', k=lerp(.72, 1.0, q)):
        if q < .06: bust(c, x, y, r, t, mood='calm', look=(.6, .1), pack=False, hands=((-1.0, 3.0), (1.2, -.35 + 1.4 * (1 - ease((t - T_HAT + 1.1) / .6)))), blink=bl(t))
        else:
            with nohat12(): bust(c, x, y, r, t, mood='calm', look=(.6, .1), pack=False, hands=(None, None), blink=bl(t))
            cap12(c, hx, hy + r * .30, r * .92, .75 * q); sleeve(c, (x + r * .85, y + r * 1.75), (hx + r * .20, hy + r * .10), r, -1); sleeve(c, (x - r * .85, y + r * 1.75), (x - r * 1.0, y + r * 3.0), r, 1)
def k_hello(c, t, u, d):
    """From her rock: the big light is out, and over there somebody shines a little."""
    e = t - T_HELLO; w = .55 * math.sin(t * 5.2); far = clamp((e + .55) / .4); x = 520 + 0; k = ease(u / d)
    def who(c): sida12(c, 1060, 752, 300, t, back=True, hands=((-1.0, 2.35), (1.2 + .5 * w, -.35)), torch=math.pi + .50 + .5 * w)
    with Look(c, lerp(900, 830, k), lerp(600, 560, k), lerp(1.22, 1.36, k), box=(-160, -60, 2080, 1140)):
        sky_all12(c, t, 560, 1.0, dx=-120); far12(c, x, 562, 1.0, t, 0, None, 'dark12'); fx, fy = x + 14 + 8 * math.sin(t * 6), 508
        if far > .01: glow(c, fx, fy, 120, rgb('C9D6FF'), .9 * far); glow(c, fx, fy, 40, (1, 1, 1), .8 * far); disc(c, fx, fy, 11); fillc(c, rgb('F3F6FF'), far); line(c, [(x + 14, 575), (x + 14 + 5 * math.sin(t * 4), 650)], 9, rgb('C9D6FF'), .4 * far)
        with light12('dark12', k=.50): workboat12(c, 1500, 846, 560, t, broken=1, tilt=.20); rockshape12(c, 1040, 900, 430); rr(c, 1236, 724, 120, 84, 12); fs(c, '3FA7E8', 8); rr(c, 1230, 706, 132, 30, 10); fs(c, 'FDFDFF', 8); [bottle12(c, 700 + 44 * i, 846 + 10 * (i % 2), 96, .1 * i - .1, letter=0) for i in range(6)]; who(c)
        c.rectangle(-200, 930, 2400, 300); c.set_source_rgba(.01, .03, .09, .85); c.fill(); line(c, [(-200 + 30 * i, 930 + 7 * math.sin(i * .7 + t * 1.4)) for i in range(80)], 7, rgb('5A78C8'), .5)
# ================ on the coast ================
def k_phone(c, t, u, d): k = ease(u / d); kitchen12(c, t, 'dark12', (lerp(960, 760, k), lerp(540, 440, k), lerp(1.0, 1.22, k)), ring=ringing(t), days=9)
def radio12(c, x, y, s, t, on=1.0):
    """A radio on a desk, with a microphone."""
    with At(c, x, y, s): rr(c, -.80, -.50, 1.60, .92, .08); fs(c, '35406E', .035); rr(c, -.70, -.40, .62, .44, .04); fill_stroke(c, mix(Q('1E2A48'), rgb('5AF0A0'), .55 * on), .028, inkk()); text(c, '16', -.39, -.08, .34, Q('0E2A22')); [(disc(c, .10 + .20 * i, -.20, .075), fs(c, 'B9C2DA', .025)) for i in range(3)]; [line(c, [(.06, .06 + .07 * k), (.66, .06 + .07 * k)], .022, inkk(), .6) for k in range(4)]; line(c, [(.62, -.50), (.80, -1.10)], .035, inkk())
def k_radio(c, t, u, d):
    c.set_source_rgb(*rgb('DCE6F2')); c.paint(); c.rectangle(0, 830, W, 300); fs(c, 'B98A5A', 11); map12(c, t, (430, 300, .34), frame=True); q = popt(t, A('k11', 12) - .1, .25); bguard12(c, 1080, 470, 190, 1, t, mood='strict' if u > .5 else 'calm', look=(-.3, .3), talk=.4 + .4 * math.sin(t * 17) if u > .6 else 0, hands=((-1.0, 1.25), (1.2, 2.4))); mx, my = 1080 - 190, 470 + 1.15 * 190; rr(c, mx - 36, my - 88, 60, 110, 20); fs(c, '22263E', 9); radio12(c, 1610, 730, 330, t)
    if q > .02: x, y = 510, 640; label12(c, 'LIGHT 36', x, y, 88, q, PAPER, INK, -.02); label12(c, 'OUT', x + 30, y + 128, 104, q, PAPER, rgb('E8404A'), .03)
    fact_tag(c, t, S0('k11') + 2.6, S1('k11') + .1, 'U.S. COAST GUARD', y=850)
def k_ships(c, t, u, d):
    bridge12(c, t, .25 * math.sin(t), 'shock' if u > .45 else 'calm', (.6, -.1), 520, 0, on=0); r = popk(u - .1, .25)
    if r > .02: bubble12(c, 1530, 300, 470, 210, (1700, 640), r); (text(c, 'LIGHT 36', 1530, 284, 78, INK), text(c, 'IS OUT', 1530, 366, 78, rgb('E8404A'))) if r > .7 else None
    fact_tag(c, t, S0('k11') + 2.6, S1('k11') + .1, 'U.S. COAST GUARD', y=850); vignette(c, .4)
def note12(c, x, y, s, rows, rot=.03, col='FFE36A'):
    with At(c, x, y, s, rot): c.save(); c.translate(.03, .05); c.rectangle(-.5, -.5, 1, 1); c.set_source_rgba(0, 0, .1, .22); c.fill(); c.restore(); c.rectangle(-.5, -.5, 1, 1); fs(c, col, .02); [text(c, q, 0, -.22 + .27 * i, .20, INK) for i, q in enumerate(rows)]
def k_call(c, t, u, d):
    c.set_source_rgb(*rgb('DCE6F2')); c.paint(); c.rectangle(0, 830, W, 300); fs(c, 'B98A5A', 11); note12(c, 480, 380, 430, ('LIGHT 36', 'FIXED BY:', 'IDA')); k = popt(t, wd('k11', 'person') - .1, .25); (_hand(c, '', 0, 0, INKW), disc(c, 494, 492, 118 * min(1.05, k)), c.set_source_rgb(*rgb('E8404A')), c.set_line_width(13), c.stroke()) if k > .02 else None
    bguard12(c, 1240, 480, 205, 0, t, mood='calm', look=(-.8, -.1), hands=((-1.0, 3.0), (1.12, .30)), blink=bl(t, .4)); x, y = 1240 + 1.12 * 205, 480 + .22 * 205; line(c, [(x - 6, y - 96), (x + 16, y + 84)], 74, INK); line(c, [(x - 6, y - 96), (x + 16, y + 84)], 50, rgb('E8404A')); [(disc(c, x + d, y + e, 46), fill_stroke(c, rgb('E8404A'), 11)) for d, e in ((-26, -96), (-8, 92))]; curve(c, f'M{x + 16} {y + 130} C{x + 90} {y + 260} {x + 20} {y + 330} {x + 120} {y + 470}', 13, INK)
def k_ring(c, t, u, d): q = ease(u / d); kitchen12(c, t, 'dark12', (lerp(520, 480, q), lerp(400, 380, q), lerp(1.7, 2.1, q)), ring=ringing(t), days=9)
def k_gone(c, t, u, d):
    k = ease(u / .9); q = t > A('k12', 11) - .1
    if not q: kitchen12(c, t, 'dark12', (lerp(520, 640, k), lerp(560, 680, k), lerp(1.5, 1.35, k)), ring=ringing(t), days=9)
    else:
        e = t - A('k12', 11) + .1; c.set_source_rgb(*rgb('DCE6F2')); c.paint(); note12(c, 420, 420, 430, ('LIGHT 36', 'FIXED BY:', 'IDA')); bguard12(c, 1080, 500, 235, 0, t, mood='shock', look=(0, .1), hands=((-1.0, 3.0), (1.25, 1.6))); x, y = 1080 + 1.25 * 235, 500 + 1.6 * 235; line(c, [(x - 60, y - 60), (x + 80, y - 20)], 70, INK); line(c, [(x - 60, y - 60), (x + 80, y - 20)], 48, rgb('E8404A'))
def k_leave(c, t, u, d):
    k = ease(u / d); sky12(c, 'dawn12', 520, t, 4, 6); w = Sea12('dawn12', 520); 
    def f(c):
        with light12('dawn12'): x = lerp(980, 1330, k); y = w.at(5, x, t); s = lerp(680, 540, k); c.save(); c.rectangle(0, 0, W, y - 20 - .06 * s); c.clip(); bida12(c, x + .17 * s, y - 20 - .44 * s, .082 * s, t, back=True, hands=((-1.0, 2.7), (1.0, 2.7))); c.restore(); workboat12(c, x, y - 20, s, t, tilt=w.tilt(5, x, t) * .5, lamp=1)
    w.draw(c, t, ins=((5, f),))
    with light12('dawn12'): c.rectangle(-40, 800, 760, 60); fs(c, 'B4743E', 11); [(rr(c, x, 760, 44, 400, 8), fs(c, '8A5A34', 10)) for x in (40, 330, 620)]; rr(c, 120, 640, 300, 26, 8); fs(c, WOODF, 9); [(rr(c, x, 660, 22, 140, 6), fs(c, WOODD, 8)) for x in (150, 370)]
    label12(c, 'NOBODY', 270, 560, 60, popt(t, A('k13', 3) - .1, .25), PAPER, INK, -.03); line(c, [(270, 600), (270, 632)], 8, INK) if t > A('k13', 3) else None
def k_note(c, t, u, d):
    c.set_source_rgb(*rgb('EAF2F4')); c.paint(); rr(c, 420, -80, 1080, 1300, 40); fs(c, 'F9FBFF', 14); line(c, [(420, 260), (1500, 260)], 10, INK); rr(c, 1390, 330, 44, 330, 18); fs(c, 'B9C2DA', 10); rr(c, 1390, 90, 44, 130, 18); fs(c, 'B9C2DA', 10)
    with At(c, 860, 590, 1, -.03):
        rr(c, -330, -250, 660, 500, 10); fs(c, PAPR, 11); text(c, 'FLOAT PLAN', 0, -160, 76, rgb('3F6FC0'))
        for i, (q, tm) in enumerate((('GOING TO:', 4), ('BACK BY:', 8))): y = -40 + 140 * i; text(c, q, -290, y, 54, INK, align='l'); line(c, [(10, y + 4), (290, y + 4)], 7, INK, .6); k = popt(t, A('k13', 5 + 3 * i) - .1, .2, 2); (text(c, '?', 150, y, 100 * k, rgb('E8404A')) if k > .03 else None)
        disc(c, 0, -252, 26); fs(c, 'E8404A', 8)
    fact_tag(c, t, A('k13', 5), S1('k13'), 'U.S. COAST GUARD', y=850)
def k_days(c, t, u, d): n = 9 * clamp((u + .02) / (A('k13', 15) - A('k13', 12) + .25)); c.set_source_rgb(*rgb('BFE0D8')); c.paint(); [line(c, [(x, 0), (x, H)], 5, INK, .10) for x in range(60, W, 150)]; calendar12(c, 960, 520, 520, n); k = popt(t, A('k13', 14) - .05, .25, 2.0); (text(c, '9 DAYS', 1560, 560, 150 * k, SUN, stroke=22 * k) if k > .03 else None); vignette(c, .25)
def k_noticed(c, t, u, d):
    """The same street as before. The light is gone, and now they all look out."""
    a = A('k13', 19) - .1; order = (4, 7, 0, 9, 2, 11, 5, 1, 10, 3, 8, 6); f = lambda i: 1 - ease((t - a - .10 * order.index(i)) / .22); curtains12(c, t, f); k = 1 if t < a else 0; vignette(c, .35); q = popt(t, A('k13', 21) - .1, .25)
    if q > .02: bubble12(c, 700, 190, 330, 120, (560, 330), q); (text(c, 'HUH?', 700, 214, 70, INK) if q > .7 else None)
SHOTS_E = [(CS[7], n7_card), (S0('k1') - .10, k_run), (S0('i5') - .14, k_w1), (A('i5', 8) - .08, k_boat), (A('i5', 16) - .10, k_w2), (A('i5', 23) - .08, k_never), (A('i5', 27) - .08, k_w3), (S0('k2') - .06, k_flash), (A('k2', 6) - .10, k_idea), (S0('k3') - .10, k_nq), (S0('i6') - .14, k_w4), (A('i6', 8) - .10, k_pen), (S0('k4') - .12, k_only), (A('k4', 12) - .10, k_sign), (S0('k5') - .12, k_send), (S0('w7') - .10, k_write), (S0('k6') - .12, k_up), (A('k6', 9) - .10, k_know), (T_GO - .62, k_clack), (S0('k7') - .10, k_dark), (A('k7', 4) - .10, k_eye), (A('k7', 17) - .10, k_sit), (S0('k8') - .10, k_stars), (S0('k9') - .12, k_wave), (S0('k10') - .12, k_big), (A('k10', 16) - .10, k_says), (A('k10', 22) - .10, k_hat), (A('k10', 28) - .12, k_hello), (S0('k11') - .12, k_phone), (A('k11', 8) - .10, k_radio), (A('k11', 16) - .10, k_ships), (A('k11', 22) - .10, k_call), (S0('k12') - .12, k_ring), (A('k12', 5) - .10, k_gone), (S0('k13') - .12, k_leave), (A('k13', 4) - .10, k_note), (A('k13', 12) - .10, k_days), (A('k13', 17) - .10, k_noticed)]
