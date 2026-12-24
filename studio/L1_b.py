"""Long 1, second part: nights three, four and five."""
from L1_base import *
from L1_a import card, s_radio, zzz, frost_corner, lump, lantern_holes, page5, nightpage, scribbles, food, pg_two, s_gate

# ---------------- night three ----------------
def s_tap(c, t, u, d):
    turn = ease(ramp(t, A('n3a', 3) - .1, A('n3a', 5) + .1)); cg = max(0, 1 - abs(t - A('n3a', 8) - .28) * 2.6); ic = ease(ramp(t, A('n3a', 9) - .05, A('n3a', 12) + .3)); dr = ((t - A('n3a', 5)) % .8) / .8 if A('n3a', 5) + .1 < t < A('n3a', 7) else 0
    with Look(c, lerp(1290, 1330, u / d), lerp(400, 380, u / d), 2.3 + .15 * ease(u / d)):
        blit(c, peaks('deep'), -190, -300); c.save(); c.rectangle(1130, 130, 310, 270); c.clip(); snow(c, t, .5, .6, .9, (0, 1), .6); c.restore(); blit(c, once(('kitchen', 0), W, H, lambda q: __import__('mountain').kitchen_base(q, False))); frost_corner(c, 1130, 130, 310, 270, .85); tap(c, 1250, 506, .82, t, turn, dr, ic, cg); night(c, .46, lantern_holes(1330, 420, 360)); glow(c, 1190, 480, 260, SUN, .22 * flick(t))
        if cg > .1: [text(c, s, 1470 + 30 * math.sin(t * 20 + i), 330 - i * 44, 34, PAPER, stroke=6) for i, s in enumerate(('hck', 'HCK'))]
    vignette(c, .55); f = ic; frost(c, -40, -40, W + 80, H + 80, .55 * f, 8)
def s_surround(c, t, u, d):
    z = lerp(2.0, .86, ease(ramp(u, .25, d - .3)))
    with Look(c, lerp(1010, CX, 1 - (z - .86) / 1.14), lerp(770, 560, 1 - (z - .86) / 1.14), max(1.0, z) if z > 1 else 1.0):
        ext(c, t, 'grey', .50, .7, 0, .5, 960, 900, 520, trees=(0, 1, 2, 3, 4, 5)); flakes(c, t, .8)
    for i, (x, y, s, r, di) in enumerate(((330, 640, 78, -.08, 4.0), (1530, 610, 84, .07, 4.35), (290, 880, 96, .05, 4.6), (1650, 860, 90, -.06, 4.85), (520, 330, 70, .06, 5.1), (1400, 330, 74, -.05, 5.3))):
        t0 = A('n3b', 6) + (di - 4.0) * .8
        if t > t0: stamp(c, 'WATER', x, y, s * 1.15, t - t0, rgb('8FD0FF'), r)
    vignette(c, .38)
def dd_cold(c):
    col = PENCIL; c.save(); c.translate(230, 330); c.arc(0, -120, 62, 0, 2 * math.pi); c.set_source_rgb(*col); c.set_line_width(7); c.stroke(); lines(c, [[(0, -58), (0, 90)], [(0, 90), (-60, 200)], [(0, 90), (60, 200)], [(0, -20), (-84, 30)], [(0, -20), (96, -40)]], 7, col); [(c.arc(k * 22, -130, 6, 0, 2 * math.pi), fillc(c, col)) for k in (-1, 1)]; c.new_path(); c.move_to(-30, -92); [c.line_to(-30 + i * 10, -92 + (8 if i % 2 else -4)) for i in range(7)]; c.set_line_width(5); c.stroke()
    [line(c, [(s * 100 + s * 12 * i, -70 + 60 * i + 10), (s * 122 + s * 12 * i, -52 + 60 * i), (s * 100 + s * 12 * i, -34 + 60 * i)], 5, rgb('6F8AD0')) for s in (-1, 1) for i in range(3)]
    poly(c, [(70, -50), (124, -50), (97, 40)]); fill_stroke(c, SUN_L, 6, col); c.arc(97, -66, 34, 0, 2 * math.pi); fill_stroke(c, PAPER, 6, col); c.arc(97, -112, 26, 0, 2 * math.pi); fill_stroke(c, PAPER, 6, col); c.restore()
    note(c, 'snow cone #14', 396, 196, 56, -.05); note(c, 'bad idea', 420, 400, 74, .05); note(c, 'brrrrrrr', 120, 640, 92, -.04)
def s_page3(c, t, u, d):
    o = L['r3']; f = clamp(u / .42); spread(c, t, (nightpage(2) if f < .5 else dd_cold), (lambda c: written(c, o, t, 60, 200, 96, 610, 1.32, breaks=(2, 7))) if f > .5 else None, flip=f if f < 1 else None, z=1.0 + .06 * u / d, light=.85); vignette(c, .5)
def s_core(c, t, u, d):
    k = ease(ramp(t, A('n3c', 1), A('n3c', 6) + .1)); c.set_source_rgb(*mix(rgb('4A2B4E'), rgb('14245C'), k)); c.paint(); glow(c, 760, 560, 900, mix(SUN, rgb('6FA8FF'), k), .35)
    with Cam(c, punch(u) * (1 + .05 * u / d), 760, 560):
        e = .5 + .5 * math.sin(u * 7); bust(c, 760, 500, 230, t, hands=((-.42, 1.72 - .50 * e), (.55, 1.55 - .55 * e)), shiver=1.3 * k, mood='cold' if k > .3 else 'calm', look=(.3, .5), blue=k); lump(c, 760 + 230 * .55, 500 + 230 * (1.55 - .55 * e) - 46, 52)
        c.save(); c.new_path(); c.arc(760, 1010, 170, 0, 2 * math.pi); c.clip(); c.restore()
    thermo(c, 1400, 800, 560, lerp(.92, .22, k)); fact_tag(c, t, A('n3c', 2), S1('n3c'), 'CDC'); frost(c, -40, -40, W + 80, H + 80, .8 * k, 8); vignette(c, .45, (.02, .06, .20))
def stove_top(c, t, fire=1.0, y=720):
    """Close on the top of the stove, pipe behind."""
    c.set_source_rgb(*rgb('4B5180')); c.paint(); R = random.Random(8)
    for j in range(9):
        x = -60 - (j % 2) * 90
        while x < W + 60: w = R.uniform(150, 260); rr(c, x + 6, -40 + j * 118, w - 12, 106, 26); fillc(c, mix(rgb('6B73A2'), rgb('535A88'), R.random())); x += w
    rr(c, 1330, -60, 190, y + 60, 10); fill_stroke(c, rgb('3F4469'), 18); c.rectangle(1366, -40, 30, y); fillc(c, (1, 1, 1), .2); rr(c, 1300, 250, 250, 60, 16); fill_stroke(c, rgb('5A608C'), 16)
    rr(c, 140, y, 1640, 90, 30); fill_stroke(c, rgb('5A608C'), 20); rr(c, 220, y + 90, 1480, 600, 40); fill_stroke(c, rgb('474C74'), 20); rr(c, 560, y + 160, 800, 400, 50); c.set_source_rgb(*mix(INK, rgb('B4431E'), fire)); c.fill(); [flame(c, 660 + i * 120, y + 470, (260 + 60 * math.sin(t * 5 + i)) * fire, t + i * .4, 1, i) for i in range(6)]; rr(c, 560, y + 160, 800, 400, 50); c.set_source_rgb(*INK); c.set_line_width(34); c.stroke(); glow(c, CX, y + 330, 1000, rgb('FF8A3A'), .40 * fire * flick(t))
def s_melt(c, t, u, d):
    k = ease(ramp(t, A('n3c', 8), A('n3c', 13) + .3)); stove_top(c, t)
    with Cam(c, 1.0 + .03 * u / d, CX, 560): pot(c, 800, 724, 640, t, 1 - .97 * k, k, 0, .5 * k)
    vignette(c, .45)
def germ(c, x, y, r, t, col, k=1.0, pop_=0.0):
    if pop_ > 0:
        if pop_ < 1: [line(c, [(x + math.cos(a) * r * (.5 + pop_), y + math.sin(a) * r * (.5 + pop_)), (x + math.cos(a) * r * (.9 + 1.3 * pop_), y + math.sin(a) * r * (.9 + 1.3 * pop_))], r * .16, col, 1 - pop_) for a in (i * math.pi / 4 for i in range(8))]
        return
    c.save(); c.translate(x, y); c.rotate(.2 * math.sin(t * 3 + x)); c.scale(k, k)
    for i in range(9): a = i * 2 * math.pi / 9; line(c, [(0, 0), (math.cos(a) * r * 1.34, math.sin(a) * r * 1.34)], r * .20, INK); c.arc(math.cos(a) * r * 1.36, math.sin(a) * r * 1.36, r * .15, 0, 2 * math.pi); fill_stroke(c, col, r * .10)
    c.arc(0, 0, r, 0, 2 * math.pi); fill_stroke(c, col, r * .16); [(c.arc(s * r * .34, -r * .10, r * .15, 0, 2 * math.pi), fillc(c, INK)) for s in (-1, 1)]; line(c, [(-r * .56, -r * .42), (-r * .16, -r * .28)], r * .12, INK); line(c, [(r * .56, -r * .42), (r * .16, -r * .28)], r * .12, INK); c.new_path(); c.arc(0, r * .52, r * .26, 1.15 * math.pi, 1.85 * math.pi); c.set_source_rgb(*INK); c.set_line_width(r * .12); c.stroke(); c.restore()
def s_boil(c, t, u, d):
    """Inside the pot: bubbles, and the germs pop one by one."""
    vgrad(c, [(0, '8FD4FF'), (.10, '5FB4F2'), (1, '2F6FC4')]); b0 = A('n3c', 17) - .1; kill = A('n3c', 20) - .15
    for i in range(40): v = (t * (.35 + .5 * ease((t - b0) / .6)) * (1 + .3 * (i % 3)) + i * .137) % 1; q = (10 + 26 * ((i * 37) % 10) / 10) * (.5 + .8 * ease((t - b0 + .4) / .8)); c.arc((i * 211) % W + 20 * math.sin(t * 5 + i), H + 60 - (H + 80) * v, q, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, .75); c.set_line_width(6); c.stroke(); c.arc((i * 211) % W + 20 * math.sin(t * 5 + i) - q * .3, H + 60 - (H + 80) * v - q * .3, q * .2, 0, 2 * math.pi); fillc(c, (1, 1, 1), .9)
    for i, (x, y, r, col) in enumerate(((420, 360, 92, 'B7E45A'), (900, 520, 118, '9CDB62'), (1420, 380, 100, 'D9E85A'), (640, 730, 80, 'C8F07A'), (1210, 760, 88, 'A8D94E'), (1660, 690, 78, 'C6E85A'), (210, 640, 70, 'B7E45A'))):
        germ(c, x + 14 * math.sin(t * 9 + i * 2), y + 12 * math.sin(t * 8 + i), r, t, rgb(col), 1, (t - kill - i * .10) / .35 if t > kill + i * .10 else 0)
    c.rectangle(-20, -20, W + 40, 60); fillc(c, 'E8553F'); line(c, [(-20, 44), (W + 20, 44)], 14, INK); fact_tag(c, t, S0('n3c'), S1('n3c') + .3, 'CDC'); vignette(c, .45, (.02, .10, .28))
def s_q3(c, t, u, d):
    ta = S0('a3'); stove_top(c, t, 1, 800); a1_, a3_ = A('q3', 1), A('q3', 4); v = 0
    if t < a1_: v = 0
    elif t < a3_: v = out_back((t - a1_) / .3, 2)
    elif t < S1('q3') + .1: v = lerp(1, 3, out_back((t - a3_) / .3, 1.6))
    elif t < ta: v = 2 + math.cos((t - S1('q3') - .1) * 5.2) * (1 if t > S1('q3') + .1 else 1)
    else: v = lerp(2 + math.cos((ta - S1('q3') - .1) * 5.2), 3, out_back((t - ta) / .22, 2.4))
    with Cam(c, punch(u) * (1 + .03 * u), CX, 470): dial(c, CX, 480, 330, v, t, ring=1 if ta < t < ta + .45 else 0)
    if t > ta: tick_(c, CX + 340, 230, 84, out_back((t - ta - .04) / .24, 2.2))
    vignette(c, .5)
def s_alt(c, t, u, d):
    """The mountain as a chart: one minute below the line, three above it."""
    P = TOP['clear']; ln = A('a3', 13) - .15; up = A('a3', 17) - .1; blit(c, peaks('clear', 1500, 4), -190, -80)
    with Look(c, lerp(760, 1010, ease(ramp(t, A('a3', 9) - .2, ln + .4))), lerp(690, 470, ease(ramp(t, A('a3', 9) - .2, ln + .4))), lerp(1.30, 1.04, ease(ramp(t, A('a3', 9) - .2, ln + .4)))):
        c.rectangle(-300, 860, 2600, 700); fillc(c, P['hill']); peak(c, 1180, -20, 1250, 1150, 1010, P, 12); [flat_pine(c, -240 + i * 46, 900 + 14 * (i % 3), 90 + 26 * (i % 4), mix(rgb(P['hill']), rgb(P['pine']), .5), i) for i in range(32)]
        [ (glow(c, 330 + (i * 83) % 330, 930 - (i * 37) % 44, 30, SUN, .6), c.rectangle(322 + (i * 83) % 330, 922 - (i * 37) % 44, 16, 16), fillc(c, SUN_L)) for i in range(16)]
        cabin_out(c, 1330, 330, 250, t, 0, .4, .5, 1, 'clear', .5, 1)
        if t > ln: q = ease((t - ln) / .5); c.set_dash([34, 20]); line(c, [(-200, 560), (-200 + 2400 * q, 560)], 10, SUN); c.set_dash([]); k = out_back((t - ln - .15) / .3, 1.6); (rr(c, 124, 468, 420, 78, 30), fill_stroke(c, INK, 6, SUN), text(c, '6,500 FEET', 334, 526, 60, SUN)) if t > ln + .15 else None
        t1 = A('a3', 5) - .1
        for t0, x, y, n in ((t1, 640, 760, 1), (up, 1330 + 330, 210, 3)):
            if t > t0: k = out_back((t - t0) / .28, 1.7); c.save(); c.translate(x, y); c.scale(max(.02, k), max(.02, k)); rr(c, -190, -66, 380, 132, 50); fill_stroke(c, PAPER, 12); text(c, f'{n} MINUTE' + ('S' if n > 1 else ''), 0, 24, 66, INK if n == 1 else EMBER); c.restore()
    fact_tag(c, t, A('a3', 5), S1('a3') + .3, 'CDC'); vignette(c, .42)
def flat_pine(*a): return __import__('assets').pine(*a)
def s_sadcup(c, t, u, d):
    k = ease(ramp(t, A('n3d', 5) - .1, A('n3d', 8))); s2 = A('n3d', 8) - .1; vgrad(c, [(0, '2A2350'), (1, '46306A')]); rr(c, -60, 800, 2100, 400, 20); fill_stroke(c, rgb('4C8BE8'), 18); line(c, [(-60, 846), (2000, 846)], 9, rgb('8DB8F5'), .8); glow(c, 1300, 500, 800, SUN, .25)
    with Cam(c, 1.0 + .06 * ease(u / d), 960, 600):
        pot(c, 640, 812, 520, t, 1.25 * (1 - k), .1 * k, 0, .3 * k)
        if t > s2: q = out_back((t - s2) / .3, 1.8); cup(c, 1290, 812, 190 * max(.05, q), .40, 0, 'FFF6E9', 0, t, sad=t > A('n3d', 9) - .05)
        if t > A('n3d', 11) + .1: v = clamp((t - A('n3d', 11) - .1) / .7); oval(c, 1322, 712 + 70 * v * v, 8, 13); fill_stroke(c, rgb('6FC3F2'), 5)
    vignette(c, .42)
def s_car(c, t, u, d):
    """Days of snow in five seconds: the car goes under."""
    k = ease(ramp(t, S0('n3e'), A('n3e', 12) + .5)); P = TOP['grey']
    with Look(c, 900, 600, 1.12 + .05 * u / d):
        blit(c, peaks('grey'), -190, -80); [snow_pine(c, x, y, s, P, i) for i, (x, y, s) in enumerate(((210, 790, 430), (60, 860, 560), (1660, 780, 420)))]; cabin_out(c, 1420, 850, 620, t, 0, lerp(.30, .62, k), lerp(.4, .8, k), 1, 'grey', .6, .6)
        car(c, 640, 890, 620, lights=0, cabin=.05, cover=lerp(.5, 1.5, k), bury=lerp(.35, 1.9, k), t=t, antenna=False, shade=.05, ground=rgb('DCE6FA'))
        flakes(c, t + 3 * k, 1.2, 1.5)
    vignette(c, .35)
def s_nowin(c, t, u, d):
    k = ease(ramp(u, .1, 1.3))
    with Look(c, 962, 440, 2.0 + .12 * u / d):
        room(c, t, 'grey', 0, .6, 2, False, True, dark=.14 + .14 * k, burying=lerp(.45, 1.02, k), tbl=False)
        c.save(); c.rectangle(812, 268, 300, 300); c.clip(); [line(c, [(812 + i * 60, 590 - 300 * k + 40 * (i % 3)), (860 + i * 60, 575 - 300 * k + 40 * (i % 3)), (905 + i * 60, 592 - 300 * k + 40 * (i % 3))], 7, rgb('8FA8DC'), .55) for i in range(6) if k > .2]; [line(c, [(830 + i * 74, 470 + 34 * (i % 2)), (872 + i * 74, 458 + 34 * (i % 2)), (900 + i * 74, 474 + 34 * (i % 2))], 6, rgb('8FA8DC'), .5 * k) for i in range(4)]; c.restore(); lines(c, [[(962, 268), (962, 568)], [(812, 418), (1112, 418)]], 20, INK); lines(c, [[(962, 268), (962, 568)], [(812, 418), (1112, 418)]], 8, rgb('5A342C'))
    vignette(c, .5)
def s_raddies(c, t, u, d):
    di = ease(ramp(t, A('n3f', 7) - .1, A('n3f', 9) + .4)); on = 1 - di if di < .9 else (.35 if int(t * 13) % 5 == 0 and t < A('n3f', 9) + .9 else 0)
    c.set_source_rgb(*rgb('1C1330')); c.paint(); glow(c, 760, 560, 1200, SUN, .30 * on + .05)
    with Cam(c, 1.03 + .06 * u / d, 900, 560): rr(c, -60, 830, 2100, 400, 20); fill_stroke(c, mix(rgb('8D5A42'), INK, .35), 18); radio(c, 960, 836, 880, on, t if di < .5 else 3)
    if A('n3f', 3) < t < A('n3f', 7): [text(c, '~', 1560 + 50 * i, 300 + 20 * math.sin(t * 6 + i), 110, PAPER, stroke=10) for i in range(3)]
    night(c, .55 * di, [(960, 600, 900, .8, .4)]); vignette(c, .6)
def s_alone(c, t, u, d):
    g = ease(ramp(t, A('n3g', 9) - .1, A('n3g', 11) + .3))
    with Look(c, 1330, lerp(560, 640, ease(u / d)), lerp(1.0, 1.42, ease(u / d)), box=ROOM_BOX):
        def act(c): sit(c, 1160, 965, 350, t, mood='sad', look=(.3, .8), hug=1); c.save(); c.translate(1330, 930); c.rotate(-1.45); book(c, 0, 0, 120); c.restore(); glow(c, 1330, 925, 190, rgb('CDB8FF'), .75 * g)
        room(c, t, 'deep', 0, .62, 2, True, True, bk=False, dark=.74, actors=act)
        if g > .3: scr = clamp((g - .3) / .7); c.save(); c.translate(1330, 800); c.scale(scr, scr); scrawl(c, 'R.', -34, 20, 84, rgb('CDB8FF'), 2, wild=.35); c.restore()
    vignette(c, .55); wash(c, (1, .86, .60), .26 * ease(ramp(u, d - .6, d)))

# ---------------- night four ----------------
def s_read(c, t, u, d):
    with Look(c, 960, 610, 1.40 + .06 * u / d):
        def act(c):
            bust(c, 990, 520, 118, t, hands=((-.9, 2.35), (.9, 2.35)), mood='calm', look=(.1, .9), bends=(1, -1)); table(c, 990, 930, 430)
            c.save(); c.translate(990, 716); c.scale(1, .55); rr(c, -150, -54, 300, 108, 10); fill_stroke(c, rgb('2F7F78'), 10); [(rr(c, k * 72 - 68, -46, 136, 90, 8), fill_stroke(c, PAPER, 7)) for k in (-1, 1)]; [line(c, [(-128 + i % 2 * 146, -26 + i // 2 * 16), (-24 + i % 2 * 146, -26 + i // 2 * 16)], 4, PENCIL, .6) for i in range(8)]; c.restore(); [(c.arc(990 + k * 156, 722, 24, 0, 2 * math.pi), fill_stroke(c, EMBER, 9)) for k in (-1, 1)]
        room(c, t, 'grey', 0, .35, 1, False, True, dark=.08, burying=.35, tbl=False, bk=False, actors=act)
    vignette(c, .35)
def s_ahead(c, t, u, d):
    """The book is always one night further along than he is."""
    vgrad(c, [(0, '222B66'), (1, '3A2A66')]); X = lambda i: CX + (i - 3) * 230; hops = [A('n4b', 12) - .1 + i * .42 for i in range(4)]
    line(c, [(X(0) - 70, 640), (X(6) + 70, 640)], 14, INK); line(c, [(X(0) - 70, 640), (X(6) + 70, 640)], 5, rgb('7C8BFF'))
    for i in range(7): moon_icon(c, X(i), 640, 44, gold=1 if i < 3 else 0, future=i > 3, t=t + i); text(c, str(i + 1), X(i), 752, 52, PAPER if i <= 3 else rgb('8E97C4'))
    n = sum(t > h for h in hops)
    p0, p1 = max(0, n - 1), n; tt = hops[n - 1] if n else t - 1; v = clamp((t - tt) / .30); hx = lerp(X(max(0, p0 - 0)), X(min(3, p1 - 0)) if n else X(0), ease(v)) if n else X(0); hx = X(0) if n == 0 else lerp(X(min(3, n - 1)), X(min(3, n)), ease(v)); hy = 566 - 70 * math.sin(math.pi * v)
    bx = X(1) if n == 0 else lerp(X(min(4, n)), X(min(4, n + 1)), ease(v)); by = 440 - 70 * math.sin(math.pi * v); head(c, min(hx, X(3)), hy - 20, 62, mood='shock' if n >= 3 else 'calm', look=(.9, -.4), halo=False, lw=9); c.save(); c.translate(min(bx, X(4)), by + 50); c.rotate(.06 * math.sin(t * 5)); book(c, 0, 0, 170); c.restore(); glow(c, min(bx, X(4)), by + 50, 200, rgb('CDB8FF'), .30)
    if n >= 3 and t > hops[3] + .2: stamp(c, '+1', X(4) + 130, 380, 120, t - hops[3] - .2, SUN, .06)
    vignette(c, .42)
def dd_roof(c):
    c.set_source_rgb(*PENCIL); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.new_path(); c.move_to(110, 520); c.line_to(350, 330); c.line_to(590, 520); c.stroke(); c.new_path(); c.move_to(160, 480); c.line_to(160, 720); c.line_to(540, 720); c.line_to(540, 480); c.stroke(); [(c.arc(350 + k * 50, 440, 11, 0, 2 * math.pi), fillc(c, PENCIL)) for k in (-1, 1)]; oval(c, 350, 492, 34, 20); c.set_source_rgb(*PENCIL); c.set_line_width(7); c.stroke()
    bubble(c, 420, 170, 480, 150, (-60, 60), PAPER, 7); note(c, 'creeeeak', 220, 196, 92, -.02); note(c, 'me: ...', 210, 640, 64, 0)
def s_page4(c, t, u, d):
    o = L['r4']; f = clamp(u / .42); spread(c, t, (nightpage(3) if f < .5 else dd_roof), (lambda c: written(c, o, t, 60, 200, 96, 610, 1.32, breaks=(2, 5, 8))) if f > .5 else None, flip=f if f < 1 else None, z=1.0 + .06 * u / d, light=.6, bg=('4A4470', '2A2350')); vignette(c, .45)
def s_creaks(c, t, u, d):
    """What R heard: the beams, the dust, the door that would not open."""
    t2 = A('n4c', 2) - .06; p = A('n4c', 1)
    if t < t2:
        sh = 10 * max(0, 1 - abs(t - p - .05) * 6)
        with Look(c, 1000, 250, 1.7, dx=sh * noise(t * 12), dy=sh * noise(t * 11, 1)):
            room(c, t, 'deep', 0, .5, 1, False, False, dark=.30, burying=1); b = 26 * ease(u / .7); c.new_path(); c.move_to(300, 40); c.curve_to(700, 60 + b * 2.4, 1300, 60 + b * 2.4, 1760, 40); c.line_to(1760, 150); c.curve_to(1300, 176 + b * 2.4, 700, 176 + b * 2.4, 300, 150); c.close_path(); fill_stroke(c, rgb('8D5A42'), 14)
            if t > p: line(c, [(980, 96 + b * 1.6), (1010, 130 + b * 1.7), (990, 150 + b * 1.7), (1030, 190 + b * 1.7)], 11, INK)
            for i in range(14): v = (t * .9 + i / 14) % 1; puff(c, 760 + (i * 97) % 560, 190 + b + 330 * v, 7 + 9 * v, (.80, .72, .66), .6 * (1 - v))
        stamp(c, 'CREAK', 520, 420, 150, t - A('n4c', 0), rgb('9CD2FF'), -.08); stamp(c, 'POP', 1420, 520, 170, t - p, EMBER, .07) if t > p else None
    else:
        k = math.sin(t * 13)
        with Look(c, 2270, 560, 1.5, dx=5 * k):
            def act(c):
                poly(c, [(2190, 280), (2420, 296), (2412, 800), (2196, 792)]); fill_stroke(c, rgb('8E6A9E'), 12); [line(c, [(2266 + 76 * i, 288), (2266 + 74 * i, 794)], 6, rgb('4E3560')) for i in (0, 1)]; c.arc(2222, 548, 15, 0, 2 * math.pi); fill_stroke(c, rgb('F0C05A'), 8); he(c, 2080 - 8 * k, 950, 540, hands=((.20, .06), (.25, .03)), lean=-.34 - .03 * k, mood='scared', look=(.8, -.1), feet=((-.16, 0), (.02, 0)))
            room(c, t, 'deep', 0, .5, 1, False, False, dark=.34, actors=act)
        stamp(c, 'STUCK', 420, 330, 150, t - A('n4c', 5), SUN, -.07)
    c.set_source_rgba(.35, .42, .85, .16); c.paint(); vignette(c, .55)
def s_bend(c, t, u, d):
    k = ease(ramp(u, .1, 1.4)); out = A('n4c', 17) - .1; blit(c, peaks('grey'), -190, -80); v = clamp((t - out) / .9); x_ = lerp(-60, -760, v)
    with Cam(c, 1.0 + .04 * u / d, CX, 620):
        cutaway(c, 960, 930, 940, t, (.8, .3, .3, .25), .5, .7, 'grey', None if v > 0 else (lambda c: hero(c, -60, -6, 236, mood='scared', pack=False, look=(0, -1))), 0, k, .55 + .45 * k)
        for i in range(5): x = 960 + (i - 2) * 170; y = 250 + abs(i - 2) * 74 - 40 * (1 - abs(math.sin(t * 4))); poly(c, [(x - 16, y - 90), (x + 16, y - 90), (x + 16, y - 34), (x + 42, y - 34), (x, y + 14), (x - 42, y - 34), (x - 16, y - 34)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, EMBER, 10)
        if v > 0: he(c, 960 + x_ * .94, 926, 236, True, mood='scared', look=(.9, 0), lean=.25, feet=walk(t, .17, .07, 13))
        flakes(c, t, .8)
    if t > out: stamp(c, 'GET OUT', 1560, 420, 130, t - out, EMBER, .05)
    fact_tag(c, t, A('n4c', 9), A('n4c', 20), 'FEMA'); vignette(c, .45)
def s_lookroof(c, t, u, d):
    with Look(c, lerp(900, 960, ease(u / d)), lerp(700, 520, ease(u / d)), lerp(1.35, 1.12, ease(u / d))):
        ext(c, t, 'grey', .55, 1.15, 0, .5, 1130, 890, 960, trees=(0, 1, 2, 3)); he(c, 420, 1000, 330, mood='scared', look=(.8, -1), tilt=-.18, hands=((-.13, .18), (.13, .16))); flakes(c, t, .55)
    vignette(c, .32)
def p_climb(c, t):
    blit(c, peaks('grey'), -900, -560); P = TOP['grey']; snow_pine(c, -340, 250, 380, P, 2); snow_pine(c, 350, 240, 330, P, 3); cabin_out(c, 30, 268, 620, t, 0, .4, .62, 0, 'grey', .8, 0, pipe=False); lad = [(-232, 290), (-96, -64)]
    for dx in (0, 46): line(c, [(lad[0][0] + dx, lad[0][1]), (lad[1][0] + dx, lad[1][1])], 17, INK); line(c, [(lad[0][0] + dx, lad[0][1]), (lad[1][0] + dx, lad[1][1])], 8, rgb('E0A86A'))
    for i in range(7): v = (i + .5) / 7; x, y = lerp(*(q[0] for q in lad), v), lerp(*(q[1] for q in lad), v); line(c, [(x, y), (x + 46, y)], 13, INK); line(c, [(x, y), (x + 46, y)], 6, rgb('E0A86A'))
    j = 4 * math.sin(t * 5); he(c, -64 + j, -98, 170, hands=((.16, .06), (.24, .12)), lean=.12 + .05 * math.sin(t * 5), mood='happy', look=(.8, .4)); line(c, [(-40 + j, -166), (44 + j, -98)], 14, INK); line(c, [(-40 + j, -166), (44 + j, -98)], 6, rgb('C98A4B')); rr(c, 34 + j, -112, 44, 34, 8); fill_stroke(c, rgb('8E97C4'), 7); snow(c, t, .4, .6, .5, (0,), .7)
def p_ground(c, t):
    blit(c, peaks('grey'), -1300, -560); cabin_out(c, 190, 250, 760, t, 0, .5, .8, 0, 'grey', .8, 0, pipe=False); c.rectangle(-420, 206, 860, 200); grad(c, 0, 200, 0, 320, ((0, 'E9F0FD'), (1, 'B9C8E8'))); c.fill(); a = .05 * math.sin(t * 3); p = he(c, -270, 262, 250, mood='smug', look=(.8, -.8), hands=((.12, .02), (.22, -.06)), lean=-.10); raker(c, -270 + 30, 262 - 150, 330, -.72 + a, .62); snow(c, t, .4, .6, .5, (0,), .7)
def s_q4(c, t, u, d):
    vgrad(c, [(0, '5B6CA6'), (1, '3C4A86')]); snow(c, t, .4, .6, .5, (0,), 1.1); duel(c, t, S0('q4') - .05, A('q4', 5) - .1, S1('q4') + .05, S0('a4'), 1, (p_climb, p_ground), ('CLIMB UP', 'STAY DOWN HERE')); vignette(c, .35)
def s_tape(c, t, u, d):
    k = ease(ramp(t, A('a4', 5), A('a4', 9))); c.set_source_rgb(*rgb('8D5A42')); c.paint(); planks(c, W, -20, H + 40, 'A06A50', 960, 7); glow(c, 960, 500, 1000, (1, 1, .9), .20); g = lerp(210, 0, k)
    with Cam(c, punch(u) * (1 + .04 * u / d), CX, 520, rot=-.05):
        for x0, x1, col, sg in ((-300 - g, 1010 - g, 'F0C98A', -1), (900 + g, 2200 + g, '6FA8E8', 1)): rr(c, x0, 488 + sg * 16 * (1 - k * .9), x1 - x0, 58, 18); fill_stroke(c, rgb(col), 18)
        c.save(); c.translate(1700 + g, 517); rr(c, -40, -210, 100, 420, 22); fill_stroke(c, rgb('C9463C'), 18); [line(c, [(60, -186 + i * 41), (240, -210 + i * 46.5)], 30, INK) for i in range(10)]; [line(c, [(60, -186 + i * 41), (232, -210 + i * 46.5)], 14, rgb('F0D9A0')) for i in range(10)]; c.restore()
        if k > .1: n = int(k * 7); [(rr(c, 850 + i * 36, 470 - 3 * (i % 2), 44, 96, 10), fill_stroke(c, rgb('C9D0EE'), 9)) for i in range(n)]
        hx = 850 + 250 * k
        for x, y, r in ((hx + 60, 640 + 14 * math.sin(t * 15), .5), (720 - g * .6, 420, 2.6)): c.save(); c.translate(x, y); c.rotate(r); rr(c, 60, -60, 700, 120, 50); fill_stroke(c, TEAL, 20); rr(c, 44, -74, 66, 148, 28); fill_stroke(c, PAPER, 17); c.arc(0, 0, 82, 0, 2 * math.pi); fill_stroke(c, EMBER, 19); c.restore()
    vignette(c, .42)
def s_rake(c, t, u, d):
    a = .10 * math.sin(t * 3.0); pull = max(0, math.sin(t * 3.0))
    with Look(c, 980, 560, 1.04 + .04 * u / d):
        ext(c, t, 'grey', .55, 1.1, 0, .4, 1130, 890, 960, trees=(0, 1, 3)); x, y = 300, 1000; he(c, x, y, 400, mood='calm', look=(.8, -.8), hands=((.14, .02 + .03 * pull), (.24, -.05 + .04 * pull)), lean=-.12 - .05 * pull, feet=((-.12, 0), (.10, 0))); raker(c, x + 60, y - 230 + 14 * pull, 640 - 30 * pull, -.70 + a * .35, 1.0)
        R = random.Random(int(t * 3.0 / (2 * math.pi)) + 4); v0 = ((t * 3.0) % (2 * math.pi)) / math.pi - .55
        for i in range(16): v = clamp(v0 - i * .02) / .9; x0 = 700 + R.uniform(-70, 60); (lump(c, x0 - 70 * v * R.uniform(.2, 1.4), lerp(560, 950, v * v), R.uniform(9, 26), i + v * 5)) if 0 < v < 1 else None
        dst = A('a4', 13); q = ease((t - S0('a4') - 2.2) / .4)
        if t > dst - .2:
            q = ease((t - dst + .2) / .4); y = 880; x0, x1 = 410, 410 + 330 * q
            for w, col in ((20, INK), (9, SUN)): line(c, [(x0, y), (x1, y)], w, col); line(c, [(x0 + 24, y - 18), (x0, y), (x0 + 24, y + 18)], w, col); line(c, [(x1 - 24, y - 18), (x1, y), (x1 - 24, y + 18)], w, col)
            if q > .8: text(c, 'WELL BACK', 575, y - 32, 54, SUN, stroke=9)
        flakes(c, t, .5)
    fact_tag(c, t, S0('a4') + .6, S1('a4') + .3, 'MAINE EMERGENCY MANAGEMENT', 1300, 872); vignette(c, .32)
def s_whump(c, t, u, d):
    h = A('n4d', 4) - .1; k = clamp((t - h) / .75); hit = t - h - .75; sh = 26 * max(0, 1 - hit * 1.6) if hit > 0 else 0
    with Look(c, 1050, 560, 1.06, dx=sh * noise(t * 12), dy=sh * noise(t * 11, 2)):
        blit(c, peaks('grey'), -190, -80); P = TOP['grey']; [snow_pine(c, x, y, s, P, i) for i, (x, y, s) in enumerate(((250, 760, 420), (90, 840, 560), (1850, 880, 640)))]; cabin_out(c, 1130, 890, 960, t, 0, .55, 1.1, .8, 'grey', .8, .4, slab=max(.02, min(1, k * 1.02)) if t > h else 0)
        x, y = 300, 1000; he(c, x, y, 400, mood='shock' if t > h else 'calm', look=(.9, -.6), hands=((-.14, -.02), (.16, -.04)) if k > .3 else ((.14, .02), (.24, -.05)), lean=-.12 if t < h else -.22, feet=((-.14, 0), (.10, 0))); raker(c, x + 60, y - 230, 640, -.70 + .5 * k * k, 1.0) if k < .9 else raker(c, x + 40, y + 6, 600, .02, 1.0)
        if hit > 0:
            R = random.Random(6)
            for i in range(60): a = R.uniform(math.pi, 2 * math.pi); sp = R.uniform(200, 900); v = hit * 1.3; r = R.uniform(40, 130) * (1 + 1.2 * v); xx = 1620 + math.cos(a) * sp * out_cubic(v / 1.4) * .9; yy = 960 + math.sin(a) * sp * .42 * out_cubic(v / 1.4); puff(c, xx, yy, r, mix((.82, .88, 1), (1, 1, 1), R.random()), .95 * max(0, 1 - v * .75))
    if hit > 0: stamp(c, 'WHUMP', 820, 300, 230, hit, PAPER, -.06); wash(c, (1, 1, 1), .75 * max(0, 1 - hit * 3.2))
    vignette(c, .32)
def s_genius(c, t, u, d):
    k = A('n4e', 5) - .1; z = ease(ramp(t, k - .1, k + .5))
    with Look(c, lerp(1080, 1330, z), lerp(580, 660, z), lerp(1.06, 1.34, z)):
        blit(c, peaks('grey'), -190, -80); P = TOP['grey']; [snow_pine(c, x, y, s, P, i) for i, (x, y, s) in enumerate(((250, 760, 420), (90, 840, 560), (1960, 860, 560)))]; cabin_out(c, 960, 890, 960, t, 0, .55, .3, .8, 'grey', .8, .4, slab=1); he(c, 560, 1010, 380, mood='tired' if t < k else 'smug', look=(.9, -.1), hands=((-.13, .19), (.13, .18)))
        c.new_path(); c.move_to(1080, 1040); c.curve_to(1180, 860, 1290, 640, 1480, 640); c.curve_to(1660, 640, 1790, 880, 1900, 1040); c.close_path(); grad(c, 0, 640, 0, 1040, ((0, 'FFFFFF'), (1, 'B9C8E8'))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke(); [lump(c, 1130 + i * 97, 1030 - 60 * math.sin(i * 1.1) ** 2, 34 + 8 * (i % 3), i) for i in range(8)]
        c.push_group(); gx, gy, gs = 1480, 1020, 330; c.arc(gx, gy - gs * .73, gs * .20, 0, 2 * math.pi); c.new_sub_path(); rr(c, gx - gs * .11, gy - gs * .56, gs * .22, gs * .32, 30); c.new_sub_path(); rr(c, gx - gs * .10, gy - gs * .22, gs * .06, gs * .22, 12); c.new_sub_path(); rr(c, gx + gs * .04, gy - gs * .22, gs * .06, gs * .22, 12); c.set_source_rgb(*EMBER); c.set_line_width(11); c.set_dash([22, 16], -t * 40); c.stroke(); c.set_dash([]); c.pop_group_to_source(); c.paint_with_alpha(ease(u / .3))
        if t > k: q = out_back((t - k - .25) / .3, 1.7); (rr(c, gx - 150 * q, gy - gs - 104, 300 * q, 84, 30), fill_stroke(c, PAPER, 10), text(c, 'GENIUS', gx, gy - gs - 42, 60 * max(.05, q), EMBER)) if t > k + .25 else None
        fx = out_back((t - S1('n4e') + .3) / .4, 1.3) if t > S1('n4e') - .3 else 0; fox(c, 1690, 830 + 160 * (1 - fx), 200, t, face=-1, look=(1, 0), smug=1) if fx > 0 else None; flakes(c, t, .5)
    vignette(c, .32)
def s_ash(c, t, u, d):
    k = ease(ramp(t, A('n4f', 3), A('n4f', 6) + .1))
    with Look(c, 1440, 640, 3.0 + .3 * u / d): room(c, t, 'deep', 0, lerp(.42, 0, k), 0, True, True, dark=.72, logs=1 if k < .8 else 0, ember=lerp(.7, .55, k))
    if k > .2: [puff(c, 960 + (i * 131) % 420 - 210 + 20 * math.sin(t * 2 + i), 720 - 420 * ((t * .35 + i / 12) % 1), 4 + (i % 3) * 2, mix(EMBER, SUN, (i % 5) / 5), .8 * (1 - (t * .35 + i / 12) % 1)) for i in range(12)]
    vignette(c, .65)
def s_zero(c, t, u, d):
    ts = (A('n4f', 7) - .1, A('n4f', 10) - .1, A('n4f', 13) - .1)
    with Look(c, 560, 610, 1.35 + .04 * u / d): room(c, t, 'deep', 0, 0, 0, True, True, dark=.70, ember=.2, actors=lambda c: sit(c, 830, 965, 360, t, mood='sad', look=(-.8, .3), hug=1))
    night(c, .28); rr(c, CX - 610, 150, 1220, 250, 70); c.set_source_rgba(*INK, .84); c.fill()
    for i in range(7): g = clamp((t - ts[0] - i * .12) / .15) if i < 4 else 0; pp = max(0, 1 - (t - ts[0] - i * .12) * 4) if i < 4 and t > ts[0] + i * .12 else (max(0, 1 - (t - ts[1] - (i - 4) * .12) * 4) if i >= 4 and t > ts[1] + (i - 4) * .12 else 0); moon_icon(c, CX + (i - 3) * 158, 275, 52, gold=g, future=i >= 4, now=i < 4, t=t + i, pop=.35 * pp)
    if t > ts[2]: stamp(c, 'WOOD: 0', CX, 540, 170, t - ts[2], EMBER, -.03)
    vignette(c, .5); wash(c, (1, .86, .60), .22 * ease(ramp(u, d - .6, d)))

# ---------------- night five ----------------
def s_left(c, t, u, d):
    c.set_source_rgb(*rgb('241A3C')); c.paint(); glow(c, 960, 420, 1000, rgb('9FB4E8'), .28); rr(c, -60, 760, 2100, 500, 20); fill_stroke(c, rgb('4C8BE8'), 18); line(c, [(-60, 806), (2000, 806)], 9, rgb('8DB8F5'), .8); a, b = A('n5z', 6) - .1, A('n5z', 10) - .1
    with Cam(c, 1.02 + .05 * u / d, CX, 560):
        if t > a:
            k = min(1, clamp((t - a) / .16)); y = lerp(-200, 772, k * k); c.save(); c.translate(620, y); rr(c, -130, -330, 260, 330, 26); fill_stroke(c, rgb('C9D0EE'), 17); c.rectangle(-122, -262, 244, 200); fillc(c, 'E8354A'); text(c, 'BEANS', 0, -140, 84, PAPER); [line(c, [(-122, yy), (122, yy)], 7, INK, .4) for yy in (-300, -40, -20)]; rr(c, -138, -346, 276, 34, 12); fill_stroke(c, rgb('DCE2F5'), 13); c.restore()
        if t > b:
            k = min(1, clamp((t - b) / .16)); y = lerp(-200, 772, k * k); c.save(); c.translate(1260, y); rr(c, -120, -300, 240, 300, 46); fill_stroke(c, rgb('BFE1FA'), 17); c.save(); rr(c, -112, -292, 224, 284, 40); c.clip(); c.new_path(); c.move_to(-130, -128); c.curve_to(-60, -170, 40, -100, 130, -146); c.line_to(130, 20); c.line_to(-130, 20); c.close_path(); fillc(c, 'C98A4B'); c.restore(); rr(c, -128, -346, 256, 62, 16); fill_stroke(c, rgb('E8354A'), 15); rr(c, -96, -138, 192, 104, 12); fill_stroke(c, PAPER, 9); text(c, 'PEANUT', 0, -92, 44, INK); text(c, 'BUTTER', 0, -50, 44, EMBER); c.restore()
    vignette(c, .5)
def s_bob(c, t, u, d):
    k = A('n5z', 17) - .06; j = ease(ramp(u, .55, .75))
    with Look(c, 1905, 240, 2.4 + .22 * ease(u / d)):
        room(c, t, 'storm', 0, .2, 0, True, True, dark=.42); glow(c, 1905, 210, 260, SUN_L, .28); c.arc(1837 - 0 + 3 * j, 202, 17, 0, 2 * math.pi); fill_stroke(c, PAPER, 5); c.arc(1837 + 5 * (2 * j - 1), 203 + 6 * j, 7, 0, 2 * math.pi); fillc(c, INK)
    head(c, 470, 830 - 40 * ease(u / .3), 250, mood='smug' if u > d * .55 else 'calm', look=(1, -.9), halo=False, tilt=.10, blink=1 if .9 < u < 1.02 else 0); vignette(c, .5)
def s_wind(c, t, u, d):
    st = A('n5a', 3) + .15; k = ease(ramp(t, st - .5, st + .35)); w = u - max(0, t - st + .1) * .9 * k
    with Look(c, CX, 540, 1.08 + .04 * u / d): ext(c, t, 'deep', .74, .2, 0, 0, 1000, 880, 860, smk=0, slab=1); snow(c, u * .9 if t < st - .4 else (st - .4 - S0('n5a') + .3) * .9 + (t - st + .4) * .12, 1.6 * (1 - .8 * k), 1.2, .9 * (1 - .75 * k), (0, 1, 2))
    vignette(c, .5)
def s_sky(c, t, u, d):
    k = ease(ramp(u, .1, 1.8)); pan = ease(ramp(t, A('n5a', 8) - .1, A('n5a', 13) + .4)); li = ease(ramp(t, A('n5a', 14) - .3, A('n5a', 16) + .2))
    with Look(c, lerp(1500, 1010, pan), lerp(560, 640, pan), lerp(1.02, 1.22, pan), box=PASS_BOX):
        blit(c, once(('pass', 'clear', False, False), 2400, 1240, lambda q: __import__('mountain').pass_base(q, 'clear', 0, 0), False)); blit(c, once(('pass', 'clear', True, False), 2400, 1240, lambda q: __import__('mountain').pass_base(q, 'clear', 1, 0), False), 0, 0, li) if li > .01 else None; cabin_out(c, 1960, 760, 300, t, 0, .8, .15, 0, 'clear', .6, 0, slab=1); moon(c, 1650, 210, 58)
        for i in range(12): x = 200 + i * 200; y = 120 + 90 * (i % 3); s = 1 if i % 2 else -1; oval(c, x + s * 1500 * k, y, 330, 120); fillc(c, '1A2350', .92 * (1 - k * .9)); oval(c, x + s * 1500 * k + 120, y + 46, 250, 90); fillc(c, '222D62', .92 * (1 - k * .9))
    vignette(c, .42)
def s_town(c, t, u, d):
    with Look(c, 372, 800, lerp(2.65, 3.7, ease(u / 2.8))): blit(c, once(('pass', 'clear', True, False), 2400, 1240, lambda q: __import__('mountain').pass_base(q, 'clear', 1, 0), False))
    if A('n5b', 3) - .05 < t < A('n5b', 5) + .1: stamp(c, '4 MILES', 1380, 300, 150, t - A('n5b', 3), SUN, -.04)
    dreams(c, t); vignette(c, .5)
def dreams(c, t):
    """People, heat, pizza: three wishes over the lights of the town."""
    T_ = [A('n5b', i) - .08 for i in (5, 6, 7)]; k0 = ease((t - T_[0] + .1) / .3)
    if t < T_[0] - .1: return
    c.set_source_rgba(*rgb('0A1440'), .62 * k0); c.paint()
    for i, x in enumerate((400, 960, 1520)):
        if t < T_[i]: continue
        k = out_back((t - T_[i]) / .3, 1.6)
        with Cam(c, max(.02, k), x, 440 + 8 * math.sin(t * 2 + i)):
            y = 440 + 8 * math.sin(t * 2 + i); c.arc(x, y, 238, 0, 2 * math.pi); c.save(); c.clip_preserve(); fillc(c, ('6A4B9E', 'A83F4A', '2F8F83')[i])
            if i == 0: [head(c, x + dx, y + dy, 74, mood='happy', sun=1, halo=False, tilt=.08 * math.sin(t * 5 + dx)) for dx, dy in ((-96, 40), (96, 40), (0, 0))]
            elif i == 1: stove_body(c, x, y + 168, 290, 1, t)
            else:
                c.save(); c.translate(x, y + 10); c.rotate(.12 * math.sin(t * 2.4)); poly(c, [(-130, -110), (130, -110), (0, 150)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, SUN, 15); rr(c, -150, -146, 300, 56, 28); fill_stroke(c, rgb('D98A4A'), 15); [(c.arc(a, b, 27, 0, 2 * math.pi), fill_stroke(c, rgb('D4303A'), 10)) for a, b in ((-56, -46), (42, -40), (-6, 34))]; c.restore()
            c.restore(); c.arc(x, y, 238, 0, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgb(*PAPER); c.set_line_width(12); c.stroke()
    head(c, 250, lerp(1400, 1120, k0), 210, face=False, halo=False)
def s_moonroad(c, t, u, d):
    k = ease(ramp(t, A('n5b', 12), A('n5b', 13) + .3))
    with Look(c, lerp(1420, 1270, u / d), 720, 1.42):
        pass_view(c, t, 'clear', 0, 1, True, 0, 0, .8); he(c, 1730, 812, 128, True, mood='calm', look=(.9, 0)); moon(c, 1660, 420, 40)
        c.set_dash([26, 20], -t * 60); c.new_path(); c.move_to(1660, 806); c.curve_to(1260, 822, 1000, 826, 760, 846); c.set_source_rgba(*SUN_L, .9 * k); c.set_line_width(10); c.stroke(); c.set_dash([])
    vignette(c, .40)
def s_open5(c, t, u, d):
    with Look(c, 1330, 660, 1.5 + .08 * u / d):
        def act(c): sit(c, 1170, 965, 350, t, mood='calm', look=(.5, .9), hug=.2); c.save(); c.translate(1180, 905); c.scale(1, .5); rr(c, -96, -60, 192, 120, 10); fill_stroke(c, rgb('2F7F78'), 9); [(rr(c, kk * 46 - 43, -52, 86, 104, 8), fill_stroke(c, PAPER, 6)) for kk in (-1, 1)]; c.restore(); lantern(c, 1330, 930, 96); glow(c, 1330, 905, 420, SUN, .34 * flick(t))
        room(c, t, 'clear', 0, 0, 0, False, True, bk=False, dark=.66, ember=.12, snowing=0, actors=act, holes=lantern_holes(1300, 860, 460), front=lambda c: glow(c, 1330, 900, 460, SUN, .30 * flick(t)))
    vignette(c, .55)
def s_face5(c, t, u, d):
    c.set_source_rgb(*rgb('14103A')); c.paint(); glow(c, 960, 1120, 1100, SUN, .42 * flick(t)); w = A('n5d', 4)
    with Cam(c, 1.0 + .14 * ease(u / d), CX, 480): bust(c, CX, 450, 250, t, hands=((-3, 6), (3, 6)), front=(False, False), mood='happy' if u < .3 else ('calm' if t < w else 'scared'), look=((.7 * math.sin(u * 3.4)) if t < w else .1 * math.sin(t * 2), .75), spark=1 if t > w else None)
    rr(c, 380, 905, 1160, 300, 30); fill_stroke(c, rgb('2F7F78'), 20); c.rectangle(410, 922, 1100, 200); fillc(c, PAPER, .95); line(c, [(960, 910), (960, 1100)], 10, INK); vignette(c, .55)
def s_dont(c, t, u, d):
    n = sum(t > A('n5e', i) - .05 for i in range(3)); hit = t - (A('n5e', max(0, n - 1)) - .05); sh = 14 * max(0, 1 - hit * 5) if n else 0
    with Look(c, CX, 540, 1.0, dx=sh * noise(t * 11), dy=sh * noise(t * 10, 2)): spread(c, t, nightpage(4, 1), lambda c: (text(c, 'NIGHT 5', 60, 82, 62, PENCIL, font='Patrick Hand', align='l', bold=True), page5(c, n)), lerp(CX, CX - 250, ease(u / .5)), 520, 1.18 + .03 * n + .03 * max(0, 1 - hit * 5), -.02, light=.62)
    night(c, .34, [(1180, 480, 900, .7)]); vignette(c, .6)
def s_two(c, t, u, d):
    k = A('n5f', 2) - .1; f = ease(ramp(t, k - .05, k + .3))
    with Look(c, CX, 540, 1.02 + .03 * u / d):
        vgrad(c, [(0, '1D1636'), (1, '0F0B22')]); glow(c, CX, 520, 1100, rgb('FF9A4A'), .30 * flick(t))
        for i, x in enumerate((500, 1420)):
            a = 1 if i == 0 else f
            if a <= .01: continue
            c.save(); c.translate(x, 470 + 60 * (1 - a)); c.rotate((-.035, .035)[i]); rr(c, -400, -330, 800, 660, 20); fill_stroke(c, PAPER, 14); [line(c, [(-360, -190 + j * 84), (360, -190 + j * 84)], 3, rgb('9DB4DC'), .5) for j in range(6)]
            if i == 0: written(c, L['r4'], 0, -340, -170, 92, 690, 1.30, breaks=(2, 5, 8), done=True)
            else: scrawl(c, "DON'T", -300, -110, 190, seed=3); scrawl(c, 'WALK', -280, 100, 195, seed=5); scrawl(c, 'OUT', -200, 296, 200, seed=9)
            c.restore()
    vignette(c, .5)
def s_blank(c, t, u, d):
    v = u / d * 5.2; i = int(v); fr = clamp((v - i) * 1.3); spread(c, t, None, None, z=1.04 + .06 * u / d, light=.6, flip=fr if 0 < fr < 1 and v < 5 else None); night(c, .30 + .22 * u / d, [(CX, 500, 900, .7)]); vignette(c, .6)
def s_q5(c, t, u, d):
    """No cards this time: the road on one side, the dark cabin on the other."""
    tb = A('q5', 3) - .1; tm = S1('q5') + .10; te = S0('n5g') - .05
    c.set_source_rgb(*rgb('0B0F2C')); c.paint(); c.save(); c.rectangle(0, 0, CX, H); c.clip()
    with Look(c, 1210, 640, .98 + .05 * u / d, dx=-480): pass_view(c, t, 'clear', 0, 1, False); c.set_dash([26, 20], -t * 60); c.new_path(); c.move_to(1660, 806); c.curve_to(1260, 822, 1000, 826, 760, 846); c.set_source_rgba(*SUN_L, .8); c.set_line_width(10); c.stroke(); c.set_dash([])
    c.restore()
    if t > tb - .1:
        k = ease((t - tb + .1) / .3); c.save(); c.rectangle(lerp(W, CX, k), 0, CX, H); c.clip()
        with Look(c, 1290, 584, 1.10 + .04 * u / d, dx=480): room(c, t, 'clear', 0, 0, 0, False, True, dark=.62, ember=.25, snowing=0, actors=lambda c: sit(c, 1180, 965, 340, t, mood='sad', look=(0, .3)))
        c.restore(); c.rectangle(lerp(W, CX, k) - 9, 0, 18, H); fillc(c, PAPER); c.rectangle(lerp(W, CX, k) - 14, 0, 5, H); fillc(c, INK); c.rectangle(lerp(W, CX, k) + 9, 0, 5, H); fillc(c, INK)
    for i, (x, s, t0) in enumerate(((480, 'WALK OUT', A('q5', 0) - .05), (1440, 'STAY', tb))):
        if t > t0: k = out_back((t - t0) / .3, 1.6); w = tw(s, 76) + 180; c.save(); c.translate(x, 230); c.scale(max(.02, k), max(.02, k)); rr(c, -w / 2, -62, w, 124, 56); fill_stroke(c, PAPER, 14); c.arc(-w / 2 + 62, 0, 46, 0, 2 * math.pi); fill_stroke(c, (EMBER, TEAL)[i], 11); text(c, 'AB'[i], -w / 2 + 62, 21, 58, PAPER); text(c, s, 52, 27, 76, INK); c.restore()
    if tm <= t < te:
        q = (t - tm) / (te - tm); n = max(1, 3 - int(q * 3)); fr = (q * 3) % 1
        with Cam(c, 1.25 + .2 * (1 - ease(fr * 2.5)), CX, 540): c.arc(CX, 540, 76, 0, 2 * math.pi); fill_stroke(c, INK, 7, PAPER); c.new_path(); c.arc(CX, 540, 63, -math.pi / 2, -math.pi / 2 + 2 * math.pi * max(.001, 1 - q)); c.set_line_width(14); c.set_source_rgb(*SUN); c.stroke(); text(c, str(n), CX, 571, 90, PAPER)
    vignette(c, .45)
def s_boots(c, t, u, d):
    k = ease(ramp(u, .1, d - .3)); c.set_source_rgb(*rgb('3A2A44')); c.paint(); planks(c, W, 640, H + 40, '5E3B4C', 960, 5); logwall(c, W, -80, 640, 88, ('5E3B4C', '66414F', '573648')); glow(c, 1300, 300, 1000, rgb('9FC4FF'), .30)
    with Cam(c, 1.0 + .05 * u / d, CX, 640):
        for x, l in ((470, 1.0), (930, k)): c.save(); c.translate(x, 900); c.scale(1.5, 1.5); line(c, [(90, -330), (90, -700)], 150, INK); line(c, [(90, -330), (90, -700)], 116, rgb('3A3F70')); c.restore(); boot(c, x, 900, 600, t, l)
        for s in (-1, 1): x, y = 1200 + s * (60 + 40 * abs(math.sin(t * 9))), 520 + 30 * k + 20 * s * math.sin(t * 9); line(c, [(x + s * 330, -80), (x + s * 40, y - 60)], 130, INK); line(c, [(x + s * 330, -80), (x + s * 40, y - 60)], 92, TEAL); c.arc(x, y, 66, 0, 2 * math.pi); fill_stroke(c, EMBER, 18)
    vignette(c, .5)
def s_doorout(c, t, u, d):
    k = ease(ramp(u, .1, .75))
    with Look(c, lerp(905, 850, u / d), 760, 2.1 + .12 * u / d):
        blit(c, peaks('clear'), -190, -80); cabin_out(c, 1000, 850, 900, t, 0, .70, .2, 0, 'clear', 1, .25, k, slab=1, drift=False)
        if k > .25: c.save(); c.rectangle(776, 560, 134, 300); c.clip(); he(c, 846, 826, 215, mood='calm', look=(-.5, 0), hands=((-.13, .19), (.13, .19))); c.restore()
        c.save(); c.translate(1000, 850); c.scale(.9, .9); P = TOP['clear']; wh = mix((1, 1, 1), rgb(P['g'][0]), .55); __import__('mountain').drifts(c, .62, wh, mix(rgb(P['g'][1]), wh, .35)); c.restore()
    vignette(c, .48)
def s_up(c, t, u, d):
    k = ease(ramp(t, A('n5g', 12) - .1, A('n5g', 13) + .3)); c.set_source_rgb(*rgb('0B1746')); c.paint(); glow(c, 1500, 100, 1200, rgb('BCD6F7'), .40)
    with Cam(c, 1.02 + .10 * ease(u / d), CX, 560, 3 * noise(t * 4), 2 * noise(t * 4, 1)): bust(c, CX, 590, 330, t, hands=((-3, 6), (3, 6)), front=(False, False), mood='scared' if k > .5 else 'calm', look=(lerp(.2, .75, k), lerp(.1, -1.5, k)), tilt=-.10 * k, spark=.8 * k if k > .5 else None, shiver=.5 * k); breath(c, CX + 120, 760, 300, t, 1.9, .35)
    vignette(c, .6)
def s_load(c, t, u, d):
    k = ease(ramp(u, .1, d - .5))
    with Look(c, lerp(1180, 1190, k), lerp(840, 400, k), lerp(1.62, 1.28, k), box=PASS_BOX):
        pass_view(c, t, 'clear', 0, 1, True, 0, 0)
        if t > A('a5', 9) - .1: q = ease((t - A('a5', 9) + .1) / .5); c.set_dash([24, 18]); c.new_path(); c.move_to(1560, 806); c.curve_to(1260, 820, 1000, 824, 1560 - 800 * q, 846 - 0); c.set_source_rgba(*EMBER, .95); c.set_line_width(12); c.stroke(); c.set_dash([])
        for i in range(5): v = (t * .5 + i / 5) % 1; x = 1070 + i * 70; y = 300 + 60 * (i % 2) + 130 * v; poly(c, [(x - 12, y - 60), (x + 12, y - 60), (x + 12, y), (x + 34, y), (x, y + 42), (x - 34, y), (x - 12, y)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, EMBER, 8) if t > A('a5', 5) - .1 and k > .6 else c.new_path()
    vignette(c, .45)
def s_when(c, t, u, d):
    """Storm on a line, danger on top of it."""
    vgrad(c, [(0, '0C1A50'), (1, '1E3A80')]); x0, x1 = 240, 1680; pk = lambda x: math.exp(-((x - 1090) / (330 if x < 1090 else 210)) ** 2); g = clamp((t - A('a5', 11)) / 2.2); y0 = 760
    c.rectangle(560, 180, 560, 580); fillc(c, '7FA8E8', .16 * ease((t - A('a5', 16) + .3) / .3)); 
    for i in range(46): q = i / 46; xx = 575 + (i * 97) % 530; yy = 190 + ((t * 190 + i * 71) % 560); (c.arc(xx, yy, 3.5 + i % 3, 0, 2 * math.pi), fillc(c, (1, 1, 1), .75 * ease((t - A('a5', 16) + .3) / .3)))
    c.new_path(); c.move_to(x0, y0); n = 80
    for i in range(n + 1): x = lerp(x0, lerp(x0, x1, g), i / n); c.line_to(x, y0 - 40 - 430 * pk(x))
    c.line_to(lerp(x0, x1, g), y0); c.close_path(); grad(c, 0, 280, 0, y0, ((0, 'FF6438'), (.6, 'FFC23D'), (1, '6FC3A0'))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke(); line(c, [(x0 - 30, y0), (x1 + 30, y0)], 16, INK); line(c, [(x0 - 30, y0), (x1 + 30, y0)], 6, PAPER)
    text(c, 'BIG STORM', 840, 838, 64, PAPER, stroke=10) if t > A('a5', 16) - .2 else None; k = out_back((t - A('a5', 19)) / .3, 1.7)
    if t > A('a5', 19): x = 1190; c.save(); c.translate(x, 300); c.scale(k, k); head(c, 0, -20, 86, mood='scared', halo=False, look=(0, .4)); poly(c, [(-26, 82), (26, 82), (0, 128)]); fill_stroke(c, PAPER, 9); c.restore(); text(c, 'YOU', x + 170, 306, 84, SUN, stroke=12)
    text(c, 'AVALANCHES', 460, 300, 70, rgb('FFB98A'), stroke=11) if t > A('a5', 12) - .1 else None; fact_tag(c, t, A('a5', 12), S1('a5') + .3, 'NATIONAL WEATHER SERVICE'); vignette(c, .42)
def s_shut(c, t, u, d):
    k = ease(ramp(u, .25, .55))
    with Look(c, 560, 575, 1.62):
        def act(c):
            if k < 1: c.rectangle(140, 260, 262, 540); fillc(c, '2B55A0'); w = 262 * lerp(.25, 1, k); poly(c, [(140, 260), (140 + w, 260 - 22 * (1 - k)), (140 + w, 800 + 30 * (1 - k)), (140, 800)]); fill_stroke(c, rgb('B5573C'), 12)
            he(c, lerp(560, 480, k), 950, 540, k < .7, hands=((-.20, -.06), (.20, -.06)) if k > .8 else ((.16, .02), (.28, .04)), lean=-.10 * k, mood='scared', look=(.5, .1), feet=((-.10, 0), (.10, 0)))
        room(c, t, 'clear', 0, 0, 0, False, True, dark=.52, snowing=0, actors=act)
    vignette(c, .5)
def s_train(c, t, u, d):
    k = ease(ramp(t, S0('n5i') + .9, S1('n5i') + .1)); sh = 7 * k
    with Look(c, lerp(1900, 1850, u / d), lerp(640, 600, u / d), 1.75, dx=sh * noise(t * 13), dy=sh * noise(t * 12, 2)):
        room(c, t, 'clear', 0, 0, 0, False, True, dark=.70, ember=.10, snowing=0, front=None)
        for i, col in enumerate(('E8354A', 'FFF6E9', '4C8BE8')): mx = 1800 + i * 62 + 5 * k * math.sin(t * 60 + i); my = 768 - abs(6 * k * math.sin(t * 47 + i * 2)); rr(c, mx - 20, my - 46, 40, 44, 8); fill_stroke(c, mix(rgb(col), INK, .45), 7)
        head(c, 1500, 735, 128, mood='scared' if k > .2 else 'tired', look=(.4 + .3 * math.sin(t * 2), -.6), halo=True, blink=1 if u < .35 else 0)
        [puff(c, 1700 + (i * 71) % 420, 110 + 500 * ((t * .7 + i / 9) % 1), 5, (.8, .8, .9), .5 * k) for i in range(9)]
    vignette(c, .62)
def s_slide(c, t, u, d):
    k = clamp(u / (d - .5)) * .74 if u < d - .5 else .74 + .26 * (u - d + .5) / .5; a = min(1, u * 1.2); sh = 16 * clamp(u - .5) * (1 - .4 * u / d)
    with Look(c, lerp(1200, 1090, ease(u / 2.4)), lerp(360, 700, ease(ramp(u, .4, 3.2))), lerp(1.5, 1.0, ease(ramp(u, .3, 2.6))), dx=sh * noise(t * 12), dy=sh * noise(t * 11, 2), box=PASS_BOX): pass_view(c, t, 'clear', clamp(k + .02), 1, True, 0, 0)
    vignette(c, .42)
def s_walk(c, t, u, d):
    k = A('n5j', 6) - .1
    with Look(c, 1080, 760, lerp(1.10, 1.22, ease(u / d)), box=PASS_BOX):
        pass_view(c, t, 'clear', 1, 1, True, 0, 0)
        for i in range(26): v = u * .4 + i * .29; puff(c, 700 + (i * 173) % 760, 900 - 60 * (v % 2), 60 + 60 * (v % 2), (.92, .95, 1), .20 * (1 - (v % 2) / 2) * max(0, 1 - u / d))
        if t > k:
            q = ease((t - k) / 1.3); c.set_dash([24, 18]); c.new_path(); c.move_to(1690, 800); c.curve_to(1430, 812, 1200, 822, 1690 - 960 * q, 850); c.set_source_rgba(*SUN, .95); c.set_line_width(12); c.stroke(); c.set_dash([])
            for i in range(4):
                v = clamp((q - .12 - i * .24) / .1); x, y = 1560 - i * 228, 806 + i * 13
                if v > 0: g = clamp((t - k - .55 - i * .30) / .45); c.push_group(); he(c, x, y + 8, 120, True, mood='calm' if g < .2 else 'shock', halo=False, look=(.6, 0)); c.pop_group_to_source(); c.paint_with_alpha(.95 * v * (1 - g)); (cross_(c, x, y - 56, 26, out_back(g / .5, 2)) if g > .1 else None)
    vignette(c, .42)
def s_heap(c, t, u, d):
    k = ease(u / d)
    with Look(c, lerp(1050, 1010, k), lerp(880, 800, k), lerp(1.95, 1.45, k)):
        pass_view(c, t, 'clear', 1, 1, True, 0, 0); c.save(); c.translate(1210, 850); c.rotate(.34); rr(c, -9, -10, 18, 120, 4); fill_stroke(c, SUN, 6); rr(c, -112, -92, 224, 92, 12); fill_stroke(c, PAPER, 8); rr(c, -104, -84, 208, 46, 8); fillc(c, 'E8354A'); text(c, 'ROAD CLOSED', 0, -51, 30, PAPER); text(c, '7 NIGHTS', 0, -10, 32, INK); (cross_(c, 0, -22, 30, out_back((t - A('n5k', 13)) / .25, 2)) if t > A('n5k', 13) else None); c.restore(); [lump(c, 1130 + i * 34, 880 + 9 * (i % 2), 26, i) for i in range(6)]
    vignette(c, .45)
def s_floor(c, t, u, d):
    k = ease(ramp(t, A('n5l', 5) - .2, S1('n5l') + 1.0))
    with Look(c, 640, 696, 1.42 + .06 * u / d, box=ROOM_BOX):
        room(c, t, 'clear' if k < .5 else 'dawn', 0, 0, 0, False, True, dark=lerp(.62, .22, k), snowing=0, actors=lambda c: sit(c, 520, 888, 360, t, mood='tired', look=(.4, .4), hug=1)); (c.set_source_rgba(1, .62, .42, .16 * k), c.paint())
        if t > A('n5l', 7) - .1: q = out_back((t - A('n5l', 7) + .1) / .3, 1.6); [(c.new_path(), c.move_to(520 + s * 128, 906), c.line_to(520 + s * (166 + 34 * q), 890), c.set_source_rgb(*SUN), c.set_line_width(9), c.set_line_cap(cairo.LINE_CAP_ROUND), c.stroke()) for s in (-1, 1)]
    vignette(c, .5)
SHOTS_2 = [(CS[3], card(3)), (A('n3a', 2) - .06, s_tap), (S0('n3b') - .10, s_surround), (S0('r3') - .42, s_page3), (S0('n3c') - .06, s_core), (A('n3c', 7) - .06, s_melt), (A('n3c', 14) - .06, s_boil), (S0('q3') - .06, s_q3), (A('a3', 1) - .25, s_alt), (S0('n3d') - .06, s_sadcup), (S0('n3e') - .08, s_car), (A('n3e', 13) - .10, s_nowin),
           (S0('n3f') - .10, s_raddies), (S0('n3g') - .06, s_alone), (CS[4], card(4)), (S0('n4b') - .06, s_read), (A('n4b', 8) - .08, s_ahead), (S0('r4') - .42, s_page4), (S0('n4c') - .06, s_creaks), (A('n4c', 6) - .06, s_bend), (A('n4c', 20) - .06, s_lookroof), (S0('q4') - .08, s_q4), (A('a4', 4) - .06, s_tape), (A('a4', 11) - .06, s_rake),
           (S0('n4d') - .06, s_whump), (S0('n4e') - .06, s_genius), (S0('n4f') - .30, s_ash), (A('n4f', 7) - .30, s_zero), (CS[5], card(5)), (A('n5z', 2) - .06, s_left), (A('n5z', 16) - .08, s_bob), (S0('n5a') - .10, s_wind), (A('n5a', 4) - .25, s_sky), (S0('n5b') - .06, s_town), (A('n5b', 8) - .06, s_moonroad),
           (S0('n5c') - .06, s_open5), (S0('n5d') - .10, s_face5), (S0('n5e') - .25, s_dont), (S0('n5f') - .08, s_two), (A('n5f', 4) - .08, s_blank), (S0('q5') - .08, s_q5), (S0('n5g') - .05, s_boots), (A('n5g', 5) - .05, s_doorout), (A('n5g', 9) - .12, s_up), (S0('a5') - .06, s_load), (A('a5', 10) - .06, s_when), (S0('n5h') - .08, s_shut),
           (S0('n5i') - .45, s_train), (S1('n5i') + .20, s_slide), (S0('n5j') - .06, s_walk), (S0('n5k') - .06, s_heap), (S0('n5l') - .15, s_floor)]
