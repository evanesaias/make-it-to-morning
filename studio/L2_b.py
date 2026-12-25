"""Long 2, second part: nights two, three and four."""
from L2_base import *
from L2_a import cardbase, nightword, digit, counter

# ---------------- cards ----------------
def swarm(n, m=190, seed=3, spread_=11):
    """Points on the strokes of a digit, each with a place it comes from."""
    R = random.Random(seed); return [(*along(digit(n)[0], (i + R.random()) / m), R.uniform(-1, 1) * spread_, R.uniform(-1, 1) * spread_, R.uniform(-700, 700), R.uniform(-500, 500), R.random()) for i in range(m)]
def card2(c, t, u, d):
    k = math.exp(-abs(u - .32) / .05) + .6 * math.exp(-abs(u - .47) / .04) + .35 * math.exp(-max(0, u - .5) / .3) * (u > .5); cardbase(c, t, u, 'storm', lit=.9); rain3(c, t, .5)
    nightword(c, u)
    if u > .30:
        R = random.Random(int(t * 13)); pts = digit(2)[0]; P = [along(pts, i / 34) for i in range(35)]; P = [(x + R.uniform(-9, 9), y + R.uniform(-9, 9)) for x, y in P]
        for lw, col, al in ((96, '7FB8FF', .18), (50, '9FD0FF', .40), (30, 'C8E8FF', .85), (16, 'FFFFFF', 1)): line(c, P, lw, rgb(col), al)
        [bolt(c, *P[i], P[i][0] + R.uniform(-170, 170), P[i][1] + R.uniform(40, 190), R.randrange(99), 6, .8, 0) for i in (6, 17, 29)]; bolt(c, 640, -40, *P[0], 3, 15, k)
    wash(c, (.8, .9, 1), min(.75, .55 * k)); vignette(c, .45); fade_in(c, u, .22)
def card3(c, t, u, d):
    cardbase(c, t, u, 'morn', lit=0); nightword(c, u); P = swarm(3, 58, 5, 14)
    for ink in (1, 0):
        for i, (x, y, a, b, fx, fy, r) in enumerate(P):
            k = ease((u - .12 - .35 * r) / .55); xx = lerp(x + fx * .5, x + a + 5 * math.sin(t * 1.3 + i), k); yy = lerp(y + abs(fy) * .8, y + b + 4 * math.cos(t * 1.1 + i), k); q = (38 + 12 * r) * (.4 + .6 * k); c.arc(xx + (6 if ink else 0), yy + (8 if ink else 0), q, 0, 2 * math.pi); fillc(c, '8FB6C6' if ink else 'FFFFFF', (.75 if ink else .92) * k)
    vignette(c, .35); fade_in(c, u, .22)
def card4(c, t, u, d):
    cardbase(c, t, u, 'smoke', lit=0, sea=760); nightword(c, u); ash3(c, t, 1.0, n=70); P = swarm(4, 330, 8, 26)
    for i, (x, y, a, b, fx, fy, r) in enumerate(P):
        k = ease((u - .05 - .45 * r) / .5); xx = lerp(x + fx, x + a, k) + 4 * math.sin(t * 1.4 + i); yy = lerp(y - 500 + fy * .3, y + b, k) + 3 * math.cos(t * 1.2 + i * 2); q = 9 + 11 * r; c.save(); c.translate(xx, yy); c.rotate(i + t * .4 * (1 - k)); poly(c, [(-q, -q * .3), (-q * .2, -q * .7), (q, -q * .2), (q * .5, q * .6), (-q * .6, q * .5)]); c.restore(); fillc(c, ('2E2226', '4A3A3C', '1E1620')[i % 3], ease(u / .3))
    vignette(c, .42); fade_in(c, u, .22)

# ---------------- night two: the storm ----------------
def s_clouds(c, t, u, d):
    k = ease(u / d); g = lerp(.28, 1.12, k)
    with Look(c, CX, 540, 1.0 + .05 * k):
        blit(c, valley_base('cloud'), -240, -60)
        if k > .02: blit(c, valley_base('storm'), -240, -60, .80 * k)
        cumulo(c, 1430, 700, 760, u * 2.2, g, (mixh('FFF4E2', '7C86AE', k * .8), mixh('B9C4DE', '3C466E', k), mixh('6B7AA6', '1E2547', k)), 2, clamp((k - .55) * 2)); cumulo(c, 330, 660, 620, u * 2.0 + 3, g * .92, (mixh('FFF4E2', '6A749C', k * .8), mixh('B9C4DE', '343D64', k), mixh('6B7AA6', '1A2040', k)), 5, clamp((k - .6) * 2))
        summit(c, 900, 925, 380, 'cloud', 3); tower(c, 900, 931, 640, t, 'cloud', lit=.3); wash(c, (.03, .04, .14), .34 * k)
        a = A('n2a', 14) - .1
        if t > a: q = out_back((t - a) / .25, 1.6); c.save(); c.translate(620, 250); c.scale(q, q); c.rotate(-.05); rr(c, -205, -52, 410, 104, 36); fill_stroke(c, PAPER, 11); text(c, 'TALLEST THING', 0, 20, 54, INK); c.restore(); line(c, [(812, 262), (872, 262)], 24, INK); line(c, [(812, 262), (868, 262)], 11, EMBER); poly(c, [(890, 262), (856, 240), (856, 284)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, EMBER, 7)
    vignette(c, .45)
def mixh(a, b, k): return '%02X%02X%02X' % tuple(int(255 * v) for v in mix(rgb(a), rgb(b), k))
def s_switch(c, t, u, d):
    off = t > A('n2b', 2) + .12; k = ease(ramp(t, A('n2b', 5) - .1, A('n2b', 8) + .2)); f = storm(t)
    def cord(c):
        c.new_path(); c.move_to(1196, 548); c.curve_to(1260, 552, 1330, 520, 1352, 600); c.curve_to(1360, 640, 1352, 660, 1352, 680); c.set_source_rgb(*INK); c.set_line_width(15); c.stroke_preserve(); c.set_source_rgb(*rgb('3A3F70')); c.set_line_width(6); c.stroke(); plugpic(c, 1352, 690, 74, t, .9 * f)
        if t < A('n2b', 5): hx = lerp(1500, 1172, ease(u / .35)) + (70 * ease((t - A('n2b', 4)) / .3) if t > A('n2b', 4) else 0); hy = lerp(760, 530, ease(u / .35)); line(c, [(hx + 260, hy + 330), (hx + 16, hy + 26)], 74, INK); line(c, [(hx + 260, hy + 330), (hx + 16, hy + 26)], 52, TEAL); c.arc(hx, hy, 34, 0, 2 * math.pi); fill_stroke(c, EMBER, 9)
    incab(c, t, lerp(1120, 1330, k), lerp(505, 668, k), lerp(3.0, 3.6, k), 'storm', dark=.30, holes=((1110, 480, 420, .9, .6), (1352, 690, 330, .9, .8 * k)), lan=.7, radio='off' if off else 'ok', coat=True, st=None, tbl=False, flash_=f * .5, view=dict(steady=.3), front=cord)
    if off and t < A('n2b', 5): stamp(c, 'CLICK', 1420, 300, 90, t - A('n2b', 2) - .12, SUN, .06)
    if t > A('n2b', 10) - .06: stamp(c, '1 HOUR AGO', 560, 330, 104, t - A('n2b', 10) + .06, PAPER, -.05)
    vignette(c, .45)
def s_plug(c, t, u, d):
    f = max(storm(t), .15 + .15 * math.sin(t * 11)); vgrad(c, [(0, '2A2348'), (1, '161232')]); [line(c, [(i * 150, 0), (i * 150, H)], 7, INK, .4) for i in range(14)]; glow(c, 980, 520, 700, rgb('7FB8FF'), .55 * f)
    with Cam(c, 1.0 + .04 * u / d, 960, 520):
        plugpic(c, 980, 440, 440, t, .5 + .5 * f); hx = lerp(330, 560, ease(ramp(t, A('n2b', 15), A('n2b', 17))) - .5 * ease(ramp(t, A('n2b', 18), A('n2b', 19)))); line(c, [(hx - 520, 900), (hx - 60, 610)], 150, INK); line(c, [(hx - 520, 900), (hx - 60, 610)], 112, TEAL); c.save(); c.translate(hx, 575); c.rotate(-.5); rr(c, -112, -62, 44, 128, 16); fill_stroke(c, PAPER, 15); c.save(); c.scale(1.1, 1); c.arc(0, 0, 76, 0, 2 * math.pi); c.restore(); fill_stroke(c, EMBER, 18); rr(c, 34, -96, 120, 54, 26); fill_stroke(c, EMBER, 16); c.restore()
        k = (t - A('n2b', 18) + .05) / .2
        if k > 0: q = 250 * out_back(k, 2); [line(c, [(980 - s_ * q, 470 - q), (980 + s_ * q, 470 + q)], w, col) for w, col in ((78, INK), (46, EMBER)) for s_ in (-1, 1)]
    fact_tag(c, t, A('n2b', 18), S1('n2b') + .4, 'NATIONAL WEATHER SERVICE'); vignette(c, .45)
def s_windows(c, t, u, d):
    f = storm(t); L_ = A('n2c', 6) - .15; pt = [(0, 1080), (.9, 1080), (1.35, 1880), (2.0, 1880), (2.45, 1060), (3.1, 1060), (3.5, 1500), (9, 1500)]; hx = 1500
    for (a, x), (b, y) in zip(pt, pt[1:]):
        if a <= u < b: hx = lerp(x, y, ease((u - a) / (b - a))); break
    mv = any(a < u < b for a, b in ((.9, 1.35), (2.0, 2.45), (3.1, 3.5))); left = 2.0 < u < 2.45
    incab(c, t, 1470, 540, 1.04, 'storm', dark=.38, holes=((1500, 100, 900, .95, .6),), lan=.8, radio='off', flash_=f, view=dict(steady=.3), actors=lambda c: he(c, hx, 985, 500, left, mood='shock' if f > .2 or mv else 'scared', look=(.9, -.3), feet=walk(t, .20, .10, 20) if mv else None, hands=((-.24, -.10), (.26, -.14)) if mv or f > .2 else ((-.12, .02), (.12, .02)), lean=.18 if mv else 0))
    if t > A('n2c', 7) - .08: q = out_back((t - A('n2c', 7) + .08) / .22, 1.8); [(c.save(), c.translate(x, 300), c.scale(q, q), poly(c, [(0, 46), (-34, 0), (-13, 0), (-13, -60), (13, -60), (13, 0), (34, 0)]), c.set_line_join(cairo.LINE_JOIN_ROUND), fill_stroke(c, EMBER, 10), c.restore()) for x in (420, 690, 960, 1230, 1500, 1770)]
    rain3(c, t, .30); vignette(c, .45)
METAL = ((1110, 506, 'radio'), (2572, 520, 'lamp'), (1500, 650, 'ring'), (1500, 92, 'lantern'))
def s_metal(c, t, u, d):
    f = storm(t); hx = lerp(1660, 1330, ease(u / .8))
    def marks(c):
        for i, (x, y, _) in enumerate(METAL[:1] + METAL[2:]):
            k = clamp((u - .12 - i * .16) / .2)
            if k > 0: q = 92 * out_back(k, 1.7) * (1 + .05 * math.sin(t * 9)); glow(c, x, y, q * 1.7, EMBER, .4); c.arc(x, y, q, 0, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(20); c.stroke_preserve(); c.set_source_rgb(*EMBER); c.set_line_width(10); c.stroke()
    incab(c, t, 1360, 520, 1.32, 'storm', dark=.38, holes=((1500, 100, 900, .95, .6),), lan=.8, radio='off', flash_=f, view=dict(steady=.3), st=None, actors=lambda c: he(c, hx, 990, 480, True, mood='scared', look=(-.9, .2), feet=walk(t, .10, .04, 13) if u < .8 else None, hands=((-.20, -.06), (.22, -.02))), front=marks); rain3(c, t, .25); vignette(c, .45)
def s_leaves(c, t, u, d):
    k = ease(ramp(t, A('n2c', 17), A('n2c', 19) + .1)); f = storm(t); ohh = t > A('n2c', 24) - .12
    incab(c, t, lerp(1330, 1560, k), lerp(560, 780, k), lerp(1.4, 2.5, k), 'storm', dark=.55, holes=((1560, 860, 260, .85, 1.0 * k), (1500, 100, 900, .95, .5)), lan=.8, radio='off', st=(1560, 905), tbl=False, bedon=False, flash_=f * .6, view=dict(steady=.3), actors=lambda c: he(c, 1330, 1000, 420, mood='calm', look=(.95, .5), hands=((-.12, .16), (.12, .12))))
    if k > .5: glow(c, 960, 700, 420, rgb('7FD8D0'), .35 * k)
    if ohh:
        q = out_cubic((t - A('n2c', 24) + .12) / .18); c.save(); c.rectangle(0, 0, W, H); c.clip(); vgrad(c, [(0, '2A2348'), (1, '4A3A6E')]); glow(c, 1500, 900, 800, rgb('7FD8D0'), .45); bust(c, 960, 520, 300 * (1.05 - .05 * q), t, mood='shock', look=(.8, .7), halo=False, hands=((-1.0, 3.2), (1.0, 3.2))); c.restore()
    vignette(c, .45)
def s_glass(c, t, u, d):
    """Blue sparks crawl over the floor and stop at the glass."""
    vgrad(c, [(0, '1C1838'), (.62, '2E2650'), (.63, '4A3040'), (1, '3A2632')]); line(c, [(0, 690), (W, 690)], 10, INK); [line(c, [(0, 770 + i * 80), (W, 770 + i * 80)], 7, INK, .4) for i in range(4)]
    with Cam(c, 1.0 + .05 * u / d, 960, 700):
        glow(c, 960, 800, 560, rgb('7FB8FF'), .5 + .1 * math.sin(t * 17)); stool(c, 960, 900, 900, 1.0); R = int(t * 16)
        for sg in (-1, 1):
            for j in range(3): x1 = 960 + sg * (385 + 26 * j); bolt(c, 960 + sg * 1050, 860 + 46 * j, x1, 880 + 8 * j, R * 5 + j + (0 if sg > 0 else 50), 7, .9, 2, .10); glow(c, x1, 885, 70, rgb('9FD0FF'), .9)
        for sg in (-1, 1): bolt(c, 960 + sg * 70, 940, 960 + sg * 84, 896, R * 3 + sg, 4, .7, 0, .2)
    if t > A('n2d', 1) - .05: stamp(c, 'NOPE', 1560, 330, 150, t - A('n2d', 1) + .05, rgb('7FD8D0'), .07)
    vignette(c, .45)
def s_onstool(c, t, u, d):
    f = storm(t); a = A('n2d', 17) - .12; ow = t > a
    if not ow:
        incab(c, t, 1360, 640, 1.75 + .08 * u, 'storm', dark=.50, holes=((1360, 760, 460, .9, .9),), lan=.6, radio='off', tbl=False, st=None, flash_=f * .7, view=dict(steady=.3), actors=lambda c: onestool(c, 1360, 985, 250, t, look=(.8 * math.sin(t * 1.7), -.4), blink=1 if (t % 2.3) < .1 else 0)); rain3(c, t, .3)
    else:      # side by side: a very nervous owl, and an owl
        v = t - a; w = W / 2; k = out_cubic(v / .22)
        for i in (0, 1):
            c.save(); c.rectangle(i * w + (1 - k) * (w if i else -w), 0, w, H); c.clip(); c.translate(i * w + (1 - k) * (w if i else -w), 0); vgrad(c, [(0, '10142E'), (1, '2C3558')] if i else [(0, '3A2A3E'), (1, '5B3836')]); lk = (.9 * math.sin(v * 2.6), -.1); bl = 1 if .9 < v < 1.02 or (1.5 < v < 1.6) else 0
            if i == 0: onestool(c, w / 2, 1010, 300, t, look=lk, blink=bl, tilt=.10 * math.sin(v * 2.6))
            else: rain3(c, t, .8, W_=w); line(c, [(-20, 820), (w + 20, 820)], 60, INK); line(c, [(-20, 820), (w + 20, 820)], 36, rgb('6E5A7E')); [line(c, [(q, 830), (q, 1100)], 34, INK) for q in (150, w - 150)]; owl3(c, w / 2, 800, 520, t, bl, lk, 1, .10 * math.sin(v * 2.6))
            c.restore()
        line(c, [(CX, 0), (CX, H)], 16, INK)
    vignette(c, .42)
def s_flash1(c, t, u, d):
    f = storm(t); a = FLASH[7][0]; v = t - a
    with Look(c, 1250, 640, .98 + .05 * u / d): valley(c, t, 'storm', here=(1, 2, 4, 5), steady=.45); bolt(c, 1500, -40, 1760, 640, 12, 15, clamp(1.5 - v / .28) if v > 0 else 0, 4); glow(c, 1760, 640, 420, rgb('C8E8FF'), .9 * clamp(1.2 - v / .5)) if v > 0 else None
    rain3(c, t, .7); wash(c, (.8, .9, 1), .50 * f)
    if t > A('n2e', 7) - .06: ruler(c, t, 0, out_back((t - A('n2e', 7) + .06) / .3, 1.2))
    vignette(c, .45)
def ruler(c, t, n, k=1.0, boom=0.0, done=False):
    """Five seconds are one mile."""
    y = 800 + (1 - min(1, k)) * 400; x0, x1 = 420, 1500; rr(c, 190, y - 150, 1540, 250, 60); c.set_source_rgba(*INK, .84); c.fill(); minitower(c, x0 - 110, y + 62, 170, PAPER, 1, SUN); c.save(); c.translate(x1 + 110, y - 20); poly(c, [(18, -80), (-34, 12), (-4, 12), (-22, 84), (40, -14), (8, -14), (34, -80)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('9FD0FF'), 7); c.restore()
    for i in range(5):
        a, b = lerp(x0, x1, i / 5), lerp(x0, x1, (i + 1) / 5); on = 4 - i < n; rr(c, a + 8, y - 24, b - a - 16, 48, 24); c.set_source_rgba(*(SUN if on else (1, 1, 1)), 1 if on else .16); c.fill()
        lab = str(5 - i); text(c, lab, (a + b) / 2, y - 52, 56, SUN if on else mix(INK, PAPER, .5))
    text(c, '1 MILE' if done or n < 1 else 'SECONDS', 960, y + 82, 50, PAPER, track=3)
def s_count1(c, t, u, d):
    n = sum(t > A('n2e', i) - .03 for i in range(12, 17)); w = [A('n2e', i) for i in range(12, 17)]; T_ = S1('n2e') + .06; v = t - T_; sh = 13 * math.exp(-v / .35) if v > 0 else 0
    with Look(c, 960, 540, 1.0, dx=sh * noise(t * 9), dy=sh * noise(t * 8, 2)):
        with Look(c, 1300, 640, .98): valley(c, t, 'storm', here=(1, 2, 4, 5), steady=.45)
        rain3(c, t, .7); ruler(c, t, n, 1, done=t > S0('n2e2') - .1)
        if n and t < S0('n2e2') - .1: q = t - w[n - 1]; text(c, str(n), CX, 520, 420 * (1 + .35 * math.exp(-q / .07)), PAPER, stroke=36)
        if t > S0('n2e2') - .1: stamp(c, '1 MILE', CX, 420, 260, t - S0('n2e2') + .1, SUN, -.03)
    if v > 0:
        for i in range(3): q = clamp((v - i * .10) / .6); (c.new_path(), c.arc(1650, 780, 200 + 1500 * q, math.pi * .8, math.pi * 1.4), c.set_source_rgba(1, 1, 1, .35 * (1 - q)), c.set_line_width(16), c.stroke()) if 0 < q < 1 else None
    vignette(c, .45)
def s_next(c, t, u, d):
    f = storm(t); vgrad(c, [(0, '2A2348'), (1, '1A1534')]); [line(c, [(0, 130 + i * 150), (W, 130 + i * 150)], 7, INK, .35) for i in range(7)]; one = t > A('n2f', 2) - .04
    bust(c, 960, 520, 290 + 22 * ease(u / d), t, mood='scared', look=(0, -.9 if not one else 0), halo=False, shiver=.6, hands=((-.62, 1.62), (.62, 1.62)), bends=(-1, 1), pack=False)
    if one: text(c, '1', 1590, 480, 330 * (1 + .3 * math.exp(-(t - A('n2f', 2)) / .06)), SUN, stroke=30)
    wash(c, (.8, .9, 1), .65 * f); vignette(c, .5)
def s_strike(c, t, u, d):
    f = clamp(1 - u / .5); inv = u < .16 or .22 < u < .30; sh = 26 * math.exp(-u / .4)
    with Look(c, CX, 520, 1.10 - .06 * ease(u / d), dx=sh * noise(t * 11), dy=sh * noise(t * 10, 2)):
        if inv: c.set_source_rgb(*rgb('E9F4FF')); c.paint(); c.rectangle(-100, -100, W + 200, H + 200); fillc(c, 'E9F4FF'); tower(c, CX, 1010, 800, t, 'storm', lit=0, zap=1); summit(c, CX, 1005, 480, 'storm', 3); minitower(c, CX, 1008, 800, INK); bolt(c, 760, -160, CX, 172, 5, 34, 1, 5)
        else: yourtower(c, t, 'storm', CX, 1005, 800, w=480, lit=.25 + .75 * (math.sin(t * 60) > 0) * f, zap=1.0 if u < 1.0 else 1 - (u - 1) / .4); bolt(c, 760, -160, CX, 172, 5 + int(u * 14), 30, clamp(1.3 - u / .55), 5); glow(c, CX, 190, 560, rgb('9FD0FF'), clamp(1.2 - u / .8)); R = random.Random(4); [(lambda a, q, r: (c.arc(CX + math.cos(a) * q * u * 2.2, 190 + math.sin(a) * q * u * 2.2 + 620 * u * u, r, 0, 2 * math.pi), fillc(c, 'FFE9A8', clamp(1.2 - u))))(R.uniform(-math.pi, .2), R.uniform(120, 520), R.uniform(3, 9)) for _ in range(46)]
    rain3(c, t, .6); wash(c, (1, 1, 1), 1.0 if u < .05 else .5 * math.exp(-(u - .05) / .10)); vignette(c, .4)
def s_capfloat(c, t, u, d):
    """Inside, everything hums. His cap has left him."""
    k = ease(u / .25) * (1 - ease((u - .82) / .12)); b = clamp(1.1 - u / 1.1); vgrad(c, [(0, '16305E'), (1, '0E1A3C')]); glow(c, 960, 540, 1000, rgb('6FC3F2'), .5 * b); [bolt(c, R.uniform(0, W), R.choice((0, H)), R.uniform(200, 1700), R.uniform(200, 900), int(t * 15) * 9 + i, 5, .5 * b, 1) for i in range(5) for R in [random.Random(int(t * 15) * 31 + i)]]
    r = 210; x, y = 960, 560 + 5 * math.sin(t * 50) * b; cy = y - 170 * k; stool(c, x, 1330, 460); bust(c, x, y, r, t, mood='shock', look=(0, -.8 * k), halo=False, shiver=.9 * b, hands=((-1.35, 1.0), (1.35, 1.0)), pack=False)
    c.save(); c.arc(x, y, r * 1.03, 0, 2 * math.pi); c.rectangle(x - r * 1.9, y - r * 1.6, r * 3.8, r * 1.60); c.clip() if 0 else c.new_path(); c.restore()
    if k > .03:      # bald as a moon under it
        c.save(); c.rectangle(x - r * 2.2, y - r * 1.75, r * 4.4, r * 1.62); c.clip(); g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *rgb('16305E')); g.add_color_stop_rgb(1, *rgb('0E1A3C')); c.set_source(g); c.paint(); glow(c, 960, 540, 1000, rgb('6FC3F2'), .5 * b); c.arc(x, y, r, 0, 2 * math.pi); fillc(c, MOON); c.save(); c.arc(x, y, r, 0, 2 * math.pi); c.clip(); [(c.arc(x + q * r, y + w * r, s_ * r, 0, 2 * math.pi), fillc(c, CRATER)) for q, w, s_ in ((-.45, -.62, .15), (.30, -.72, .19), (.62, -.32, .11), (-.12, -.40, .09))]; c.restore(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(r * .115); c.stroke(); c.restore()
        for s_ in (-1, 1): oval(c, x + s_ * r * .36, y + r * .06 - r * .08 * k, r * .215, r * .255); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(r * .07); c.stroke(); oval(c, x + s_ * r * .36, y - r * .06 - r * .08 * k, r * .09, r * .10); fillc(c, INK)
        c.save(); c.translate(x + 14 * math.sin(u * 9), cy); c.rotate(.10 * math.sin(u * 7)); cap(c, r, r * .115); c.restore()
    wash(c, (.8, .92, 1), .35 * math.exp(-u / .12)); vignette(c, .45)
def s_cables(c, t, u, d):
    v = ramp(t, A('n2g', 6) - .1, A('n2g', 17)); p = (u * 1.6) % 1
    with Look(c, lerp(CX, 1010, ease(u / d)), lerp(420, 700, ease(ramp(u, .8, d))), lerp(1.25, 1.55, ease(u / d))):
        yourtower(c, t, 'storm', CX, 1005, 800, w=480, lit=.75, zap=.35 + .2 * math.sin(t * 21)); s, x, y = 800, CX, 1011
        for sg in (-1, 1):
            pts = [(x + a * s, y + b * s) for a, b in ((0, -1.04), (sg * .02, -.965), (sg * .205, -.862), (sg * .186, -.665), (sg * .118, -.63), (sg * .183, 0), (sg * .25, .05))]
            for k in range(4): q = ((u * .85 + k / 4) % 1); a, b = along(pts, q); glow(c, a, b, 66, rgb('8FE4FF'), .95); c.arc(a, b, 9, 0, 2 * math.pi); fillc(c, (1, 1, 1))
            if t > A('n2g', 14): q = (t * 1.3) % 1; [line(c, [(pts[-1][0], pts[-1][1]), (pts[-1][0] + sg * 130 * q * math.cos(a), pts[-1][1] + 130 * q * math.sin(a))], 6, rgb('8FE4FF'), .8 * (1 - q)) for a in (.2, .7, 1.2)]
    rain3(c, t, .6)
    if t > A('n2g', 7) - .06: q = out_back((t - A('n2g', 7) + .06) / .25, 1.6) * (1 - ease(ramp(t, A('n2g', 17), A('n2g', 17) + .2))); (c.save(), c.translate(420, 330), c.scale(max(.02, q), max(.02, q)), c.rotate(-.04), rr(c, -270, -58, 540, 116, 40), fill_stroke(c, rgb('E08A4A'), 11), text(c, 'THICK CABLES', 0, 24, 70, PAPER, stroke=7), c.restore())
    fact_tag(c, t, A('n2g', 6), A('n2g', 17) + .2, 'U.S. FOREST SERVICE'); vignette(c, .45)
def s_dead(c, t, u, d):
    incab(c, t, 1110, 470, 3.1 + .15 * u / d, 'storm', dark=.34, holes=((1110, 480, 420, .9, .8),), lan=.7, radio='dead', st=None, tbl=False, coat=True, flash_=.3 * storm(t), view=dict(steady=.3))
    for i in range(9): v = (t * .5 + i / 9) % 1; c.arc(960 + 60 * math.sin(i * 2.1 + t) + 70 * v, 400 - 380 * v, 26 + 74 * v, 0, 2 * math.pi); fillc(c, '6A6472', .55 * (1 - v) * min(1, v * 6))
    if t > A('n2g', 21) - .05: stamp(c, 'NOT', 1500, 300, 190, t - A('n2g', 21) + .05, EMBER, .06)
    vignette(c, .45)
def s_thirty(c, t, u, d):
    k = ramp(u, .3, d - .5); incab(c, t, 1360, 640, 1.70, 'storm', dark=.46, holes=((1360, 760, 480, .9, .9),), lan=.6, radio='dead', tbl=False, st=None, view=dict(steady=.3), actors=lambda c: onestool(c, 1240, 985, 250, t, mood='tired' if k > .45 else 'calm', look=(.6, -.4), blink=1 if k > .75 and math.sin(t * 3) > 0 else 0, tilt=.16 * math.sin(t * 1.5) * k)); rain3(c, t, .5 * (1 - k))
    x, y, r = 1420, 400, 215; c.arc(x, y, r, 0, 2 * math.pi); fill_stroke(c, PAPER, 22); c.new_path(); c.move_to(x, y); c.arc(x, y, r * .82, -math.pi / 2, -math.pi / 2 + math.pi * max(.001, k)); c.close_path(); fillc(c, 'F2B32B'); [line(c, [(x + math.cos(a) * r * .84, y + math.sin(a) * r * .84), (x + math.cos(a) * r * .72, y + math.sin(a) * r * .72)], 8, INK) for a in [i * math.pi / 6 for i in range(12)]]; a = -math.pi / 2 + math.pi * k; line(c, [(x, y), (x + math.cos(a) * r * .74, y + math.sin(a) * r * .74)], 15, INK); c.arc(x, y, 15, 0, 2 * math.pi); fillc(c, INK)
    text(c, f'{int(30 * k)} MIN', x, y + r + 86, 88, SUN, stroke=12); fact_tag(c, t, A('n2h', 5), A('n2h', 11) + .2, 'NATIONAL WEATHER SERVICE'); vignette(c, .42)
HITS = [(560, 420), (1080, 330), (1380, 620), (690, 700), (1660, 560), (284, 372), (450, 640), (980, 760), (1250, 420), (1590, 760), (180, 540), (760, 380), (1480, 860), (1130, 690), (330, 820), (1690, 250), (620, 890), (900, 140), (1320, 130)]
def s_strikes(c, t, u, d):
    n = int(19 * ease(ramp(t, A('n2h', 11) + .1, A('n2h', 19) + .05)) + .001); c.set_source_rgb(*rgb('3A2632')); c.paint(); glow(c, 960, 260, 1100, SUN, .32)
    with Look(c, 960, 540, 1.04 + .04 * u / d):
        c.save(); c.translate(60, 30); mapsheet(c, t, (1, 1))
        for i, (x, y) in enumerate(HITS[:n]): k = out_back((n + (19 * ease(ramp(t, A('n2h', 11) + .1, A('n2h', 19) + .05)) % 1) - i) / 1.5, 2) if i > n - 3 else 1; q = 24 * max(.1, k); [line(c, [(x - q, y - s_ * q), (x + q, y + s_ * q)], w, col) for w, col in ((19, INK), (10, rgb('E8354A'))) for s_ in (-1, 1)]
        if n and n < 19: x, y = HITS[n - 1]; pencil(c, x + 14, y + 10, 1.0, -.8)
        c.restore()
    if t > A('n2h', 19) - .05: counter(c, 19, 1 + .25 * math.exp(-(t - A('n2h', 19) + .05) / .08), 1500, 330, 'STRIKES')
    vignette(c, .42)
def s_smolder(c, t, u, d):
    cy = ramp(t, A('n2h', 28), S1('n2h') + .3) * 6.0; day = .5 + .5 * math.sin(cy * 2 * math.pi / 1.0 - 1.57) if t > A('n2h', 28) else 0; k = ease(ramp(t, A('n2h', 25), A('n2h', 28) + .1))
    vgrad(c, [(0, mix(rgb('0A1238'), rgb('74B8F0'), day)), (1, mix(rgb('2C4C88'), rgb('E9F6FF'), day))]); stars(c, W, 700, 120, 5, 1 - day); R = random.Random(8)
    a = cy * 2 * math.pi - 1.57; [(glow(c, x, y, 170, col, .6), c.arc(x, y, 58, 0, 2 * math.pi), fillc(c, f_)) for x, y, col, f_ in ((960 + 900 * math.cos(-a + math.pi), 700 - 560 * math.sin(a), SUN, 'FFE08A'), (960 - 900 * math.cos(-a + math.pi), 700 + 560 * math.sin(a), rgb('BFC7FF'), 'EEF0FF')) if y < 720]
    [tpine(c, i * 130 + R.uniform(-30, 30), 900, R.uniform(230, 360), mix(rgb('10203E'), rgb('2E7258'), .25 + .5 * day)) for i in range(16)]; c.rectangle(0, 880, W, 300); fillc(c, mix(rgb('0B1636'), rgb('28694F'), .25 + .5 * day))
    with Cam(c, 1.0 + .16 * ease(u / d), 960, 640): snag(c, 960, 975, 860, t, 1, k, .45 + .55 * day)
    if t > A('n2h', 30) - .05: stamp(c, 'DAYS', 420, 330, 150, t - A('n2h', 30) + .05, SUN, -.05)
    if t > A('n2h', 32) - .05: stamp(c, 'WEEKS', 1500, 330, 150, t - A('n2h', 32) + .05, EMBER, .05)
    fact_tag(c, t, A('n2h', 26), S1('n2h') + .4, 'N.C. FOREST SERVICE'); vignette(c, .42)
def s_roll2(c, t, u, d):
    fl = lambda n: flash(n, t, 'n2')
    fv = lambda c: (blaze(c, FIRE1[0], FIRE1[1] + 6, 9, t, .9, 0, 1, .8))
    with Look(c, 1200, 640, .84 + .02 * u / d): valley(c, t, 'after', here=(2, 4, 5), fl=fl, extra0=fv); lampglow(c, *FIRE1, 1, 0, 1.0, steady=1.0)
    for n, w in ((2, 6), (4, 9), (5, 12)):
        a = A('n2i', w) - .08
        if t > a: x, y = lampspot(n); x = (x - 1200) * .85 + 960; y = (y - 640) * .85 + 540; k = out_back((t - a) / .22, 2); c.save(); c.translate(x, y - 100); c.scale(k, k); rr(c, -62, -42, 124, 80, 30); fill_stroke(c, TC[n], 10); text(c, 'OK', 0, 20, 58, INK); c.restore()
    vignette(c, .45)
def onepeak(c, t, tod='after', a=1.0, z=1.0, cx=960, cy=540, home=0.0, light=1.0, sm=0.0):
    """Tower One on its mountain and the light in the trees below it, always from the same place."""
    def draw_(c):
        otherpeak(c, t, 1, tod, 0, home, 1130, 560, 430, z, cx, cy)
        with Look(c, cx, cy, z):
            P = VT[tod]; x, y = 690, 800; R = random.Random(12)
            if sm > 0: column(c, x, y - 30, 760, t, sm, .22, .15, ('8C8893', 'C8C4CE'), 18, .08, 3)
            dk = mix(rgb(P['pn']), rgb(P['pf']), .35); [tpine(c, x + q, y + 130 + abs(q) * .2, 250 + 40 * math.sin(q), mix(dk, INK, .1)) for q in (-190, -90, 95, 205)]
            if light > 0: f = .94 + .04 * math.sin(t * 2.3) + .02 * math.sin(t * 5.1); glow(c, x, y, 330, TC[1], .62 * light * f); glow(c, x, y, 110, mix(TC[1], (1, 1, 1), .4), .95 * light * f); c.arc(x, y, 17, 0, 2 * math.pi); fillc(c, mix(TC[1], (1, 1, 1), .75), light)
            [tpine(c, x + q, y + 210 + w, s_, mix(dk, INK, .25)) for q, w, s_ in ((-300, 40, 330), (-130, 60, 250), (22, 70, 215), (150, 60, 270), (330, 40, 340), (520, 60, 320), (-480, 50, 360), (720, 80, 300), (930, 90, 340), (-690, 90, 330))]
    if a >= .999: draw_(c)
    else: c.push_group(); draw_(c); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
def s_glow(c, t, u, d):
    z = 1.0 + .10 * ease(u / d); onepeak(c, t, 'after', 1, z, 900, 640); night(c, .50, ((960 + (690 - 900) * z, 540 + (800 - 640) * z, 420, .95, .95),), (.02, .03, .10)); c.arc(960 + (690 - 900) * z, 540 + (800 - 640) * z, 14, 0, 2 * math.pi) if 0 else None
    q = out_back((t - A('n2i', 14) + .05) / .25, 1.8) if t > A('n2i', 14) - .05 else 0
    if q > .02: c.arc(1420, 330, 84 * q, 0, 2 * math.pi); fill_stroke(c, TC[1], 15); text(c, '1', 1420, 368, 110 * q, INK); text(c, 'NO BLINK', 1420, 500, 74 * clamp(q), PAPER, stroke=11) if t > A('n2i', 21) - .1 else None
    vignette(c, .5)
def s_again(c, t, u, d):
    v = flash(3, t, 'n2b'); outlook(c, t, v, mood='calm' if t < A('n2j', 3) else 'sad', look=(-.8, -.05), tod='after', room=.34, z=1.06, hand=v); vignette(c, .42)
def s_goodnight(c, t, u, d):
    gone = ease(ramp(t, S1('n2j') + .15, S1('n2j') + .9)); by = t > A('n2j', 15) - .1; hx = 1430 + 520 * gone
    incab(c, t, 1370, 470, 1.62 - .10 * ease(u / d), 'after', dark=.66, holes=((1040, 420, 420, .95, .45),), lan=0, radio='dead', tbl=False, st=None, vx=790, view=dict(here=(2, 4, 5), extra0=lambda c: blaze(c, FIRE1[0], FIRE1[1] + 6, 9, t, .9, 0, 1, .8), extra=lambda c: lampglow(c, *FIRE1, 1, 0, 1.6, steady=1.0)), actors=lambda c: hero(c, hx, 985, 520, face=False, pack=False, tilt=-.10 if by else .04, hands=((-.17, .18), (.17, .18)) if not by or gone > .1 else ((-.24 + .03 * math.sin(t * 9), -.26), (.17, .18)), feet=walk(t, .12, .05, 9) if gone > .02 else None))
    if by: k = out_back((t - A('n2j', 15) + .1) / .25, 1.5) * (1 - gone); (bubble3(c, 520, 280, 560, 190, (300, 90), 'Good night, One!', k) if k > .02 else None)
    vignette(c, .5); fade_out(c, u, d, .35)
def bubble3(c, x, y, w, h, tail, s, k=1.0, size=72, col=PAPER):
    c.save(); c.translate(x, y); c.scale(max(.02, k), max(.02, k)); r = h * .42; c.new_path(); c.arc(w / 2 - r, -h / 2 + r, r, -math.pi / 2, 0); c.arc(w / 2 - r, h / 2 - r, r, 0, math.pi / 2); c.line_to(tail[0] * .5 + 34, h / 2); c.line_to(tail[0], h / 2 + tail[1]); c.line_to(tail[0] * .5 - 34, h / 2); c.arc(-w / 2 + r, h / 2 - r, r, math.pi / 2, math.pi); c.arc(-w / 2 + r, -h / 2 + r, r, math.pi, 1.5 * math.pi); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, col, 13); text(c, s, 0, size * .34, size, INK); c.restore()

# ---------------- night three: water dogs ----------------
def dogs(c, t, k=1.0, nums=None, gone=None, dark=0.0, s=150, plain=0.0):
    """The eleven scraps of fog. k: 0 plain columns, 1 dogs; nums(i): the tag pops in; gone(i): 0..1 it dissolves."""
    for i, (x, y, f) in enumerate(DOGS):
        g = gone(i) if gone else 0; last = i == 10; s_ = s * (.80 if last else 1.0)
        if plain > 0: column(c, x, y - 10, 250 if not last else 210, t + i * 2.7, .95 * plain, .10, .14, ('BFD3DC', 'FFFFFF'), 14, .10, i)
        if k > 0 and g < 1: waterdog(c, x, y - 60 * g, s_ * (1 + .3 * g), t, k * (1 - g), i, 1 if not last else 1 - dark, dark if last else 0, i + 1 if nums else None, nums(i) * (1 - g) if nums else 0, f)
def s_smokeval(c, t, u, d):
    k = out_back((u - .35) / .3, 1.3); up = lerp(1500, 700, clamp(k))
    incab(c, t, 1500, 470, 1.36, 'morn', lan=0, radio='dead', tbl=False, st=None, bedon=False, mirror=False, vx=1000, vy=600, view=dict(here=(), extra=lambda c: dogs(c, t, 0, plain=1)), actors=lambda c: bust(c, 1500, up, 168, t, mood='shock' if u > .5 else 'tired', look=(.6 * math.sin(u * 3), -.3), halo=False, hands=((-1.25, 1.5), (1.25, 1.5)), pack=False)); vignette(c, .35)
def s_notsmoke(c, t, u, d):
    """Close to the trees: what looked like smoke shakes itself and wags its tail."""
    P = VT['morn']; vgrad(c, [(0, 'A9D2EE'), (1, 'FFE6C2')]); k = ease(ramp(t, A('n3a', 14) + .1, A('n3a', 17) + .3)); R = random.Random(5)
    with Look(c, CX, 540, 1.0 + .05 * u / d):
        for d_, (y, h_, q) in enumerate(((700, 260, .65), (800, 340, .35))): [tpine(c, i * 120 + R.uniform(-30, 30) - 60, y + 60, h_ * R.uniform(.8, 1.2), mix(rgb(P['pf']), rgb(P['sky'][3]), q)) for i in range(18)]; c.rectangle(-60, y + 40, W + 120, 500); fillc(c, mix(rgb(P['pf']), rgb(P['sky'][3]), q))
        for i, (x, y, s_, f) in enumerate(((620, 800, 520, 1), (1360, 840, 430, -1), (1800, 760, 250, -1))):
            q = clamp(k * 1.4 - .2 * i); (column(c, x, y - 10, s_ * 1.25, t + i, .95 * (1 - q), .08, .15, ('BFD3DC', 'FFFFFF'), 16, .12, i) if q < 1 else None); (waterdog(c, x, y, s_, t, q, i, 1, 0, None, 0, f) if q > 0 else None)
        [tpine(c, i * 150 + R.uniform(-30, 30) - 80, 1100, 330 * R.uniform(.8, 1.25), mix(rgb(P['pn']), rgb(P['pf']), .3)) for i in range(15)]
    vignette(c, .32)
def s_count11(c, t, u, d):
    a = A('n3a', 36) - .75
    with Look(c, 1200, 680, .80 + .02 * u / d): valley(c, t, 'morn', here=(), extra=lambda c: dogs(c, t, 1, nums=lambda i: out_back((t - a - i * .085) / .2, 2) if t > a + i * .085 else 0))
    if t > A('n3a', 33) - .06 and t < a + .1: stamp(c, 'WATER DOGS', CX, 250, 170, t - A('n3a', 33) + .06, PAPER, -.03)
    vignette(c, .35)
def s_ten(c, t, u, d):
    k = ease(ramp(t, A('n3b', 6), A('n3b', 11))); gone = lambda i: 0 if i == 10 else ease(ramp(t, A('n3b', 7) + i * .17, A('n3b', 7) + i * .17 + .8)); dk = ease(ramp(t, A('n3b', 9), A('n3b', 13)))
    with Look(c, lerp(1200, 1020, ease(ramp(t, A('n3b', 12), S1('n3b') + .3))), 670, lerp(.82, .98, ease(ramp(t, A('n3b', 12), S1('n3b') + .3)))):
        valley(c, t, 'morn', here=(), extra=lambda c: (blit(c, valley_base('noon'), 0, 0, k) if k > .01 else None, [minitower(c, x, y + 3, TH[n], mix(rgb(VT['noon']['pn']), INK, .5)) for n, (x, y) in PK.items()] if k > .01 else None, column(c, 238, 530, 330 * dk + 40, t, .95 * dk, .45, .15, seed=3) if dk > 0 else None, dogs(c, t, 1, gone=gone, dark=dk)))
        sx = lerp(300, 1500, k); glow(c, sx, 160, 300, SUN, .5); c.arc(sx, 160, 52, 0, 2 * math.pi); fillc(c, 'FFF3C8')
    vignette(c, .32)
def s_aim(c, t, u, d):
    k = ease(ramp(t, A('n3c', 10), A('n3c', 14))); deg = 41 + 3 * k + .35 * (1 - ease(u / 1.3)) * math.sin(u * 5) * 6; z = 2.55; x = 238 + (deg - 41) / 3 * 62
    with Look(c, x + (0), 520, z): valley(c, t, 'noon', here=(), extra0=lambda c: column(c, 238, 526, 300, t, .95, .40, .13, seed=3))
    [line(c, [(960, 40), (960, 860)], w, col) for w, col in ((9, INK), (4, EMBER))]; cutout(c, 960, 450, 388); degrees_(c, 960, 900, 860, deg)
    for a, e, s_, col in ((A('n3c', 8) - .05, A('n3c', 10), '41°', PAPER), (A('n3c', 15) - .05, 1e9, '44°', TC[1])):
        if a < t < e: stamp(c, s_, 1620, 420, 210, t - a, col, .04)
    if t > A('n3c', 8) and t < A('n3c', 10): text(c, 'SMOKE', 1620, 580, 78, PAPER, stroke=11)
    if t > A('n3c', 15): text(c, 'TOWER ONE', 1620, 580, 70, PAPER, stroke=11)
    vignette(c, .3)
def s_below(c, t, u, d):
    k = ease(ramp(t, A('n3d', 5) - .1, A('n3d', 9))); z = 1.05; onepeak(c, t, 'after', 1, z, 900, 600); night(c, .42, ((960 + (690 - 900) * z, 540 + (800 - 600) * z, 420, .95, .9),), (.02, .03, .10))
    if k > .01: onepeak(c, t, 'noon', k, z, 900, 600, sm=.95, light=0)
    S_ = lambda x, y: (960 + (x - 900) * z, 540 + (y - 600) * z); a = A('n3d', 8) - .1; b = A('n3d', 13) - .1
    if t > a: q = out_back((t - a) / .25, 1.5); x, y = S_(1130, 220); c.save(); c.translate(x, y); c.scale(q, q); c.arc(0, 0, 150, 0, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgb(*PAPER); c.set_line_width(13); c.stroke(); text(c, 'EMPTY', 330, 24, 76, PAPER, stroke=12); c.restore()
    if t > b: q = out_back((t - b) / .25, 1.5); x, y = S_(690, 800); c.save(); c.translate(x, y); c.scale(q, q); c.arc(0, 0, 130, 0, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgb(*EMBER); c.set_line_width(13); c.stroke(); text(c, 'THE LIGHT', -390, 24, 76, EMBER, stroke=12); c.restore()
    vignette(c, .38)
def candle(c, t, u, z=1.0):
    """The tree that was hit, burning like a candle in the dark."""
    vgrad(c, [(0, '05071A'), (1, '1C1030')]); stars(c, W, 700, 90, 5, .6); R = random.Random(3)
    with Look(c, CX, 540, z):
        glow(c, 960, 430, 900, rgb('FF6A2A'), .55 * flick(t)); [tpine(c, i * 150 - 60 + R.uniform(-30, 30), 1010, R.uniform(380, 620), mix(rgb('0B1030'), rgb('7A2F2A'), .30 * math.exp(-abs(i * 150 - 1020) / 420))) for i in range(15)]
        snag(c, 960, 1010, 760, t, 1, 0, .35, crown=False); [flame(c, 960 + 34 * math.sin(i * 2.2), 560 - i * 62, 330 - i * 26, t + i, .96, i) for i in range(4)]; [flame(c, 960 + sg * (42 - 6 * j), 760 - j * 74, 120, t + j, .9, j + 7) for sg in (-1, 1) for j in range(3)]; glow(c, 960, 420, 300, rgb('FFD98A'), .6 * flick(t, 1)); c.rectangle(-200, 1000, W + 400, 300); fillc(c, '0A0A22')
    ash3(c, t, .8, True, 26)
def s_notlamp(c, t, u, d): candle(c, t, u, 1.16 + .12 * ease(u / d)); vignette(c, .5)
def s_goodfire(c, t, u, d):
    candle(c, t, u, 1.30); k = out_back((u - .02) / .22, 1.6); b = ease(ramp(t, A('n3d', 28) - .1, A('n3d', 28) + .8))
    if b < .98: c.save(); c.translate(-30 * b, -90 * b); c.push_group(); bubble3(c, 520, 330, 640, 220, (180, 120), 'Good night, One!', k, 82, mix(PAPER, rgb('3A1A14'), b)); [flame(c, 260 + i * 74, 450, 210 * b, t + i, .96, i) for i in range(8)] if b > .03 else None; g = c.pop_group(); c.set_source(g); c.paint_with_alpha(1 - ease((b - .5) / .48)); c.restore()
    q = ease(ramp(t, A('n3d', 28) + .35, A('n3d', 28) + .6))
    if q > .01: c.save(); c.translate((1 - q) * 900, 0); bust(c, 1490, 560, 250, t, mood='shock', look=(-.9, -.1), halo=False, hands=((-.70, 1.12), (.70, 1.12)), pack=False); glow(c, 1290, 540, 420, rgb('FF7A2E'), .28 * flick(t)); c.restore()
    vignette(c, .5)
def s_cross(c, t, u, d):
    c.set_source_rgb(*rgb('3A2632')); c.paint(); glow(c, 960, 260, 1100, SUN, .3); F = (284, 372); a, b = MAPT[3], MAPT[5]; k1 = ease(ramp(t, A('n3e', 1), A('n3e', 6))); k2 = ease(ramp(t, A('n3e', 10), A('n3e', 13))); ext_ = 1.30
    with Look(c, 960, 520, 1.05 + .03 * u / d):
        c.save(); c.translate(60, 20); mapsheet(c, t, (0, 0)); e = (lerp(a[0], F[0], ext_ * k1), lerp(a[1], F[1], ext_ * k1)); [line(c, [a, e], w, col) for w, col in ((24, INK), (13, rgb('F2B32B')))]
        if t > A('n3e', 7) and k2 < .6: [text(c, '?', lerp(a[0], F[0], q), lerp(a[1], F[1], q) + 26, 100, EMBER, stroke=14) for i, q in enumerate((.35, .68, 1.0)) if t > A('n3e', 7) + i * .12]
        if k2 > 0: e = (lerp(b[0], F[0], 1.12 * k2), lerp(b[1], F[1], 1.12 * k2)); [line(c, [b, e], w, col) for w, col in ((24, INK), (13, TC[5]))]
        if t > A('n3e', 14) - .05: q = out_back((t - A('n3e', 14) + .05) / .25, 2.2); glow(c, *F, 170, EMBER, .7); flame(c, F[0], F[1] + 40, 130 * q, t, 1, 2)
        c.restore()
    if t > A('n3e', 14) + .05: stamp(c, 'HERE', 600, 330, 120, t - A('n3e', 14) - .05, EMBER, -.05)
    fact_tag(c, t, A('n3e', 10), S1('n3e') - 1.6, 'U.S. FOREST SERVICE'); vignette(c, .42)
def s_right(c, t, u, d):
    r1 = A('n3e', 21) - .1; bl = 1 if r1 + .30 < t < r1 + .55 else 0; up = ease(ramp(t, S0('n3e') + 5.4, A('n3e', 20) + .1))
    def body(c):
        bust(c, 1390, 560, 120, t, mood='happy' if t < r1 else ('tired' if t < A('n3e', 22) else 'sad'), look=(-.9, 0), halo=False, blink=bl, hands=((-1.25 + .1 * up, .35 if up > .5 else 1.6), (1.0, 3.2)), pack=False)
        if up > .3: hx, hy = 1390 - 150, 560 + 42; c.save(); c.translate(hx + 8, hy - 34); c.rotate(-.35); rr(c, -15, -52, 30, 104, 14); fill_stroke(c, rgb('2B2F5C'), 7); rr(c, -21, -60, 42, 30, 12); fill_stroke(c, rgb('3A3F70'), 7); rr(c, -21, 30, 42, 30, 12); fill_stroke(c, rgb('3A3F70'), 7); c.restore(); c.new_path(); c.move_to(hx + 20, hy + 26); [c.line_to(hx + 20 + 9 * (1 if i % 2 else -1), hy + 34 + i * 9) for i in range(9)]; c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); (glow(c, hx + 22, hy + 118, 26, SUN, .9 * (math.sin(t * 23) > .4)))
    incab(c, t, 1240, 540, 2.0, 'noon', radio='dead', tbl=False, st=None, bedon=False, view=dict(here=()), actors=body)
    if t > A('n3e', 22): v = (t - A('n3e', 22)) / 1.2; [(c.arc(700 + 30 * math.sin(i), 420 - 260 * ((v + i * .2) % 1), 24 + 40 * ((v + i * .2) % 1), 0, 2 * math.pi), fillc(c, '5A5460', .5 * (1 - (v + i * .2) % 1))) for i in range(5)]
    vignette(c, .38)
def s_nine3(c, t, u, d):
    v = flash(3, t, 'n3'); outlook(c, t, v, mood='calm' if u < 1.2 else 'scared', look=(-.5, -.05), tod='red3', room=.28, z=1.06 + .05 * u / d, hand=v, grime=.35, over=lambda c: glow(c, 0, 700, 620, rgb('FF6A2A'), .30 * flick(t))); vignette(c, .45)
def s_twodark(c, t, u, d): otherpeak(c, t, 2, 'red3', 0, 0, 860, 880, 700, 1.0 + .05 * ease(u / d)); night(c, .28); vignette(c, .5)
def halfpeak(c, t, n, x0, w, tod, v, home=1.0, s=620):
    c.save(); c.rectangle(x0, 0, w, H); c.clip(); c.translate(x0 + w / 2 - 960, 0); otherpeak(c, t, n, tod, v, home, 960, 800, s); c.restore()
def s_fourfive(c, t, u, d):
    k = out_cubic((t - A('n3g', 3) + .1) / .25) if t > A('n3g', 3) - .1 else 0; w = lerp(W, W / 2, k); halfpeak(c, t, 4, 0, w, 'red3', flash(4, t, 'n3'))
    if k > 0: halfpeak(c, t, 5, W - W / 2 * k, W / 2 + 2, 'red3', flash(5, t, 'n3')); line(c, [(W - W / 2 * k, 0), (W - W / 2 * k, H)], 14, INK)
    glyphs(c, t, sig('n3', 4), w / 2, 850, 27); glyphs(c, t, sig('n3', 5), W * .75, 850, 27) if k > .9 else None; vignette(c, .4)
def s_threelong(c, t, u, d):
    """He only looks for three long ones. They are there. They are in the wrong place, and nobody says so."""
    vgrad(c, [(0, '141A44'), (1, '3A2C5C')]); stars(c, W, 700, 120, 3, .6); ok = t > A('n3g', 17) - .08; b = sig('n3', 5); glow(c, 0, 900, 700, rgb('FF6A2A'), .25 * flick(t))
    bust(c, 960, 640, 215, t, mood='happy' if ok else 'calm', look=(.9 * ease(ramp(t, A('n3g', 6), A('n3g', 8))) - .3, -.8), halo=False, tilt=.07 * math.sin((t - A('n3g', 17)) * 9) * math.exp(-(t - A('n3g', 17)) * 1.5) if ok else 0, hands=((-1.0, 3.2), (1.0, 3.2)), pack=False)
    s = 58; glyphs(c, t, b, CX, 235, s, done=True); w = glyph_width(b['q'], s); x0 = CX - w / 2; xx = x0; X = []
    for i, e in enumerate(b['q']): ww = (3 if e[2] == '-' else 1) * s; X.append((xx, xx + ww)); xx += ww + s * (1.0 if i + 1 < len(b['q']) and b['q'][i + 1][3] == e[3] else 2.8)
    k = ease(ramp(t, A('n3g', 8) - .1, A('n3g', 10) + .1))
    if k > .01: a, z = X[3][0] - 34, X[5][1] + 34; c.new_path(); m = 40; pts = [((a + z) / 2 + math.cos(q) * (z - a) / 2 * 1.06, 235 + math.sin(q) * 92) for q in [-1.9 + i / m * 2 * math.pi * 1.04 * k for i in range(m + 1)]]; line(c, pts, 22, INK); line(c, pts, 11, SUN)
    for i in range(3):
        if t > A('n3g', 8) - .05 + i * .16: x = (X[3 + i][0] + X[3 + i][1]) / 2; q = out_back((t - A('n3g', 8) + .05 - i * .16) / .2, 2); text(c, str(i + 1), x, 395, 74 * q, SUN, stroke=11)
    if ok: stamp(c, 'OK!', 1500, 560, 170, t - A('n3g', 17) + .08, SUN, .06)
    vignette(c, .4)
def s_calm(c, t, u, d):
    k = ease(ramp(t, A('n3h', 7), A('n3h', 16)))
    with Look(c, lerp(980, 860, ease(u / d)), 700, 1.12 + .06 * u / d): valley(c, t, 'red3', here=(4, 5), fire=.46, fire_a=1 - .35 * k)
    for i in range(6):      # cool air runs down into the valley
        v = (t * .22 + i / 6) % 1; x = lerp(-200, 1500, v); y = 250 + 90 * i + 260 * v; q = math.sin(math.pi * v) * k; line(c, [(x + j * 34, y + 22 * math.sin(j * .5 + t * 1.6 + i)) for j in range(12)], 10, rgb('9FD0FF'), .42 * q)
    for i, (w, x, a, col) in enumerate((('COOLER', 1430, A('n3h', 14), '9FD0FF'), ('DAMPER', 1430, A('n3h', 16), '7FD8D0'))):
        if t > a - .06: stamp(c, w, x, 330 + i * 170, 116, t - a + .06, rgb(col), -.03)
    fact_tag(c, t, A('n3h', 6), A('n3h', 17), 'NOAA'); vignette(c, .45)
def s_tomorrow(c, t, u, d):
    op = t > A('n3h', 20) + .55
    incab(c, t, 1930, 640, 2.05, 'red3', dark=.62, holes=((1790, 720, 420, .95, .55),), radio='dead', tbl=False, st=None, view=dict(here=(4, 5), fire=.45), bed=lambda c, x, y, r: head(c, x, y, r * 1.1, mood='calm' if op else 'tired', look=(-.9, -.4), blink=0 if op or t < A('n3h', 20) else 1, halo=False)); wash(c, rgb('FF6A2A'), .08 + .05 * math.sin(t * 6) + .03 * math.sin(t * 13)); vignette(c, .5); fade_out(c, u, d, .35)

# ---------------- night four: the island ----------------
def s_sea(c, t, u, d):
    k = ease(ramp(t, A('n4a', 9) - .2, A('n4a', 15))); y = lerp(1180, 700, k); a = A('n4a', 13)
    with Look(c, 1200, 660, .84 + .03 * u / d):
        c.push_group() if 0 else None; blit(c, valley_base('smoke')); [minitower(c, x, yy + 3, TH[n], mix(rgb(VT['smoke']['pn']), INK, .5)) for n, (x, yy) in PK.items()]; glow(c, 1500, 210, 420, rgb('FF8A4A'), .5); c.arc(1500, 210, 62, 0, 2 * math.pi); fillc(c, 'F2603A'); smokesea(c, t, y, True)
        if t > a: q = ease((t - a) / .4); x = lerp(500, 1010, (t - a) / 4.2); duck(c, x, y + 74 + 150 * (1 - q), 210, t)
        smokesea(c, t + 9, y + 150, True, rows=3, seed=4)
    ash3(c, t, .8, n=34); vignette(c, .35)
def s_island(c, t, u, d):
    k = out_back((u - .55) / .3, 2)
    with Look(c, CX, 520, 1.04 + .04 * u / d): yourtower(c, t, 'smoke', 900, 850, 700, w=420, lit=0, bg=lambda: (blit(c, valley_base('smoke'), -240, -160), smokesea(c, t, 690, True, x1=2300, rows=2)), who=lambda c, x, y, s: head(c, x, y + .010 * s, s * .040, mood='tired', look=(.4, .3), halo=False)); (palm(c, 1330, 880, 330, t, k) if u > .55 else None); smokesea(c, t + 5, 930, True, x1=2300, rows=3, seed=2)
    ash3(c, t, .8, n=30); vignette(c, .35)
def smokebg(c, t): vgrad(c, [(0, 'A8693E'), (.6, 'D9A060'), (1, '9C6B50')]); [(oval(c, (i * 420 + t * 34) % 2500 - 300, 220 + 150 * i % 700, 420, 110), fillc(c, 'E9C48E', .20)) for i in range(7)]
def s_bandana(c, t, u, d):
    k = ease(ramp(t, A('n4b', 1), A('n4b', 5) + .1)); amz = t > A('n4b', 8) - .15; smokebg(c, t)
    bust(c, 960, 480, 245, t, mood='smug' if amz else 'calm', look=(.4 if amz else 0, 0), tilt=-.06 if amz else 0, halo=False, hands=((-1.25, 2.6), (1.25, 2.6)), pack=False, blink=1 if A('n4b', 8) + .15 < t < A('n4b', 8) + .4 else 0); c.save(); c.translate(0, lerp(700, 0, out_back(k, 1.1))); bandana(c, 960, 480, 245, t); c.restore()
    if amz: [(lambda x, y, r, q: (c.new_path(), [c.line_to(x + math.sin(j * math.pi / 4) * (r if j % 2 == 0 else r * .3), y - math.cos(j * math.pi / 4) * (r if j % 2 == 0 else r * .3)) for j in range(8)], c.close_path(), fillc(c, 'FFF6D8', q)))(x, y, 64 * abs(math.sin((t - A('n4b', 8)) * 4 + i)), .95) for i, (x, y) in enumerate(((560, 260), (1400, 330), (1330, 700), (600, 640)))]
    ash3(c, t, .7, n=26); vignette(c, .38)
def s_cloth(c, t, u, d):
    smokebg(c, t); with_ = 1.0 + .04 * u / d
    with Cam(c, with_, 1240, 500): weave(c, t, 'cloth', 1240, 500, 370, wet=1 if (t < A('n4b', 14) - .1) else 0)
    bust(c, 420, 560, 175, t, mood='woozy', look=(.4, 0), halo=False, hands=((-1.0, 3.2), (1.0, 3.2)), pack=False); bandana(c, 420, 560, 175, t, 1 if t < A('n4b', 14) - .1 else 0)
    if t > A('n4b', 12) - .05: stamp(c, 'WET' if t < A('n4b', 14) - .06 else 'DRY', 700, 210, 130, t - (A('n4b', 12) - .05 if t < A('n4b', 14) - .06 else A('n4b', 14) - .06), rgb('6FC3F2') if t < A('n4b', 14) - .06 else SUN, -.05)
    if t > A('n4b', 18) - .05: cross_3(c, 1590, 790, 74, out_back((t - A('n4b', 18) + .05) / .2, 2))
    fact_tag(c, t, A('n4b', 15), A('n4b', 21), 'EPA, AIRNOW'); vignette(c, .38)
def cross_3(c, x, y, r, k=1.0):
    q = r * max(0, k); [line(c, [(x - q, y - s_ * q), (x + q, y + s_ * q)], w, col) for w, col in ((r * .62, INK), (r * .36, EMBER)) for s_ in (-1, 1)]
def tick_3(c, x, y, r, k=1.0): c.save(); c.translate(x, y); c.scale(max(.02, k), max(.02, k)); c.arc(0, 0, r, 0, 2 * math.pi); fill_stroke(c, rgb('39C46D'), r * .18); line(c, [(-r * .48, r * .02), (-r * .12, r * .38), (r * .5, -r * .38)], r * .28, PAPER); c.restore()
def s_n95(c, t, u, d):
    smokebg(c, t); k = out_back((t - A('n4b', 25) + .15) / .3, 1.4) if t > A('n4b', 25) - .15 else 0
    bust(c, 560, 500, 235, t, mood='calm', look=(.5, 0), halo=False, hands=((-1.2, 2.8), (1.45, 1.55) if t > A('n4b', 29) - .1 else (1.0, 3.2)), pack=False); c.save(); c.translate(0, lerp(600, 0, clamp(k))); n95(c, 560, 500, 235) if k > 0 else None; c.restore()
    with Cam(c, 1.0 + .03 * u / d, 1330, 480): weave(c, t, 'n95', 1330, 480, 340)
    if t > A('n4b', 28): tick_3(c, 1600, 760, 78, out_back((t - A('n4b', 28)) / .22, 2.2))
    fact_tag(c, t, A('n4b', 21), S1('n4b') + .35, 'EPA, AIRNOW'); vignette(c, .38)
def s_poster4(c, t, u, d):
    with Look(c, 960, 520, 1.0 + .05 * u / d):
        c.set_source_rgb(*rgb('7A4E3E')); c.paint(); [(c.rectangle(-40 + i * 190, -40, 190, 1200), fillc(c, ('7A4E3E', '6B4338', '73483B')[i % 3]), line(c, [(-40 + i * 190, -40), (-40 + i * 190, 1200)], 9, INK, .5)) for i in range(12)]; glow(c, 1500, 200, 1000, rgb('FFB45A'), .30)
        poster(c, 960, 500, 590, 1, (out_back((t - A('n4c', 7) + .05) / .25, 1) if t > A('n4c', 7) - .05 else 0, out_back((t - A('n4c', 8) + .05) / .25, 1) if t > A('n4c', 8) - .05 else 0)); raincoat(c, 975, 520, 760, t); c.arc(975, 535, 17, 0, 2 * math.pi); fill_stroke(c, rgb('9AA6CF'), 9)
        bust(c, 1630, 640, 165, t, mood='calm', look=(-.9, -.2), halo=False, hands=((-1.0, 3.2), (1.0, 3.2)), pack=False); n95(c, 1630, 640, 165)
    vignette(c, .4)
def openpack(c, x, y, s, k=0.0):
    """His yellow backpack, open at the top. x, y: floor."""
    c.save(); c.translate(x, y); c.scale(s / 100, s / 100); rr(c, -44, -96, 88, 96, 18); fill_stroke(c, SUN, 6); oval(c, 0, -92, 38, 9); fill_stroke(c, rgb('5A3A1E'), 5); rr(c, -30, -46, 60, 36, 9); fill_stroke(c, mix(SUN, INK, .14), 5); line(c, [(-30, -34), (30, -34)], 4, INK); c.arc(0, -34, 4, 0, 2 * math.pi); fill_stroke(c, EMBER, 3); c.restore()
def packfront(c, x, y, s): c.save(); c.translate(x, y); c.scale(s / 100, s / 100); c.new_path(); c.move_to(-38, -92); c.curve_to(-30, -80, 30, -80, 38, -92); c.line_to(44, -84); c.line_to(44, -60); c.line_to(-44, -60); c.line_to(-44, -84); c.close_path(); fillc(c, SUN); c.new_path(); c.move_to(-38, -92); c.curve_to(-30, -80, 30, -80, 38, -92); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke(); c.restore()
def item(c, k, x, y, s, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s / 100, s / 100)
    if k == 0: rr(c, -20, -34, 40, 78, 10); fill_stroke(c, rgb('6FC3F2'), 6); rr(c, -12, -50, 24, 18, 5); fill_stroke(c, PAPER, 5); c.rectangle(-17, 4, 34, 20); fillc(c, PAPER, .8)
    elif k == 1: [(poly(c, [(-44 + i * 22, -30 + (6 if i % 2 else 0)), (-22 + i * 22, -30 + (0 if i % 2 else 6)), (-22 + i * 22, 32 + (0 if i % 2 else 6)), (-44 + i * 22, 32 + (6 if i % 2 else 0))]), c.set_line_join(cairo.LINE_JOIN_ROUND), fill_stroke(c, rgb('F0DDB4' if i % 2 else 'E3CC9C'), 5)) for i in range(4)]; oval(c, 0, 2, 14, 7); fillc(c, '6FB6DE'); line(c, [(-30, 20), (-10, 8), (12, -14)], 4, rgb('D9372C'))
    elif k == 2: torch3(c, 0, 0, 100, .5, 0)
    elif k == 3: c.new_path(); c.move_to(-18, -40); c.line_to(-52, 26); c.line_to(-36, 36); c.line_to(-24, 12); c.line_to(-24, 44); c.line_to(24, 44); c.line_to(24, 12); c.line_to(36, 36); c.line_to(52, 26); c.line_to(18, -40); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('4B6FB8'), 6); line(c, [(0, -38), (0, 44)], 4, INK)
    else: [(c.save(), c.translate(q, 0), c.scale(46, 46), c.new_path(), c.move_to(-.42, -.7), c.line_to(.10, -.7), c.line_to(.12, .02), c.curve_to(.4, .1, .72, .18, .72, .52), c.line_to(-.42, .52), c.close_path(), c.restore(), c.set_line_join(cairo.LINE_JOIN_ROUND), fill_stroke(c, rgb('C9723E'), 6)) for q in (-22, 24)]
    c.restore()
def s_items(c, t, u, d):
    vgrad(c, [(0, '6B4338'), (1, '8A5A4A')]); [line(c, [(i * 190, 0), (i * 190, 830)], 8, INK, .35) for i in range(11)]; c.rectangle(0, 830, W, 300); fillc(c, '5B3836'); line(c, [(0, 830), (W, 830)], 10, INK); fin = ease(ramp(t, A('n4c', 16) - .1, A('n4c', 18) + .2)); px = lerp(960, 420, fin); ps = lerp(560, 330, fin); py = lerp(925, 905, fin); W_ = ((9, 'WATER'), (10, 'MAP'), (11, 'FLASHLIGHT'), (13, 'LONG SLEEVES'), (15, 'TOUGH BOOTS'))
    if fin > .02: c.save(); c.translate((1 - fin) * -500, 0); rr(c, 90, 140, 330, 700, 10); fill_stroke(c, rgb('5E3A38'), 13); rr(c, 118, 166, 274, 664, 8); fill_stroke(c, rgb('3F7F78'), 11); c.arc(352, 520, 17, 0, 2 * math.pi); fill_stroke(c, SUN, 8); c.restore()
    hop = max([math.exp(-max(0, t - A('n4c', w) - .28) / .09) * (t > A('n4c', w) + .28) for w, _ in W_] + [0]); openpack(c, px, py, ps * (1 + .04 * hop))
    for i, (w, lab) in enumerate(W_):
        a = A('n4c', w) - .10
        if t > a:
            v = clamp((t - a) / .42); x = lerp((300, 1620, 380, 1560, 460)[i], 960, v); y = lerp(330, 470, v) - 330 * math.sin(math.pi * v) * .5
            if v < 1: item(c, i, x, y, 250 * (1 - .35 * v), 3 * v * (1 if i % 2 else -1))
            if fin < .5: q = out_back((t - a) / .25, 1.6); lx, ly = ((330, 250), (1590, 250), (330, 430), (1590, 430), (330, 610))[i]; c.save(); c.translate(lx, ly); c.scale(max(.02, q), max(.02, q)); ww = tw(lab, 56) + 80; rr(c, -ww / 2, -48, ww, 92, 34); fill_stroke(c, PAPER, 10); text(c, lab, 0, 18, 56, INK); c.restore()
    packfront(c, px, py, ps * (1 + .04 * hop)); he(c, lerp(2200, 1180, fin), 930, 560, True, mood='calm', look=(.8, .2), feet=walk(t, .12, .05, 10) if .02 < fin < .95 else None, pack=False) if fin > .02 else None
    if fin > .4: r = 560 * .185; hx, hy = lerp(2200, 1180, fin), 930 - 560 * (.32 + .24) - r * 1.0; c.save(); c.translate(hx, 0); c.scale(-1, 1); c.translate(-hx, 0); n95(c, hx, hy, r); c.restore()
    vignette(c, .4)
def s_nine4(c, t, u, d):
    v = flash(3, t, 'n4')
    with Look(c, CX, lerp(470, 440, u / d), 1.18 + .06 * u / d): yourtower(c, t, 'red4', 960, 900, 720, w=430, lit=.7, fl=v, bg=lambda: (blit(c, valley_base('red4'), -240, -120), smokesea(c, t, 700, False, 1, x1=2300, rows=3, hot=((150, 1.2), (480, 1.0)))), who=lambda c, x, y, s: head(c, x + s * .03, y + .008 * s, s * .040, mood='scared', look=(.4, 0), halo=False)); smokesea(c, t + 5, 960, False, .8, x1=2300, rows=2, seed=2, hot=((150, 1.2),))
    ash3(c, t, .6, n=30); vignette(c, .45)
def s_fourdark(c, t, u, d): otherpeak(c, t, 4, 'red4', 0, 0, 860, 830, 640, 1.0 + .05 * ease(u / d)); smokesea(c, t, 880, False, .8, rows=3, hot=((200, 1.0),)); night(c, .22); ash3(c, t, .6, n=26); vignette(c, .5)
def s_leaves5(c, t, u, d):
    k = ease(u / d); b = [q for q in BL if q['tag'] == 'n4' and q['who'] == 5]
    with Look(c, lerp(1300, 1700, k), lerp(640, 560, k), lerp(.95, 1.30, k)): valley(c, t, 'red4', here=(5,), fl=lambda n: flash(5, t, 'n4') if n == 5 else 0, fire=.72, sea=720)
    for q in b:
        if q['t0'] - .05 < t < q['t1'] + .85: glyphs(c, t, q, CX, 845, 34)
    ash3(c, t, .5, n=24); vignette(c, .48)
def s_hours(c, t, u, d):
    v = flash(5, t, 'n4'); a0 = A('n4e', 12); n = int(clamp((t - a0) / (S1('n4e') + .15 - a0)) * 9.001); my = (t > a0 and int((t - a0) * 9) % 2 == 0); slow = t > A('n4e', 11)
    outlook(c, t, .85 if my else 0, mood='tired' if slow else 'calm', look=(.8, -.05), tod='red4', room=.10, z=1.02, dim_=.50, ref=(TC[5], v), grime=.6, hand=1 if my else 0, blink=1 if slow and (t % 1.1) < .14 else 0); glow(c, 1860, 300, 760, TC[5], .30 * v)
    lab = '10' if t < A('n4e', 10) - .05 else ('11' if t < A('n4e', 11) - .05 else '12'); q = min([abs(t - A('n4e', i)) for i in (8, 10, 11)])
    if t > A('n4e', 8) - .08: z = 1 + .25 * math.exp(-q / .08); c.save(); c.translate(1560, 250); c.scale(z, z); rr(c, -205, -78, 410, 156, 78); c.set_source_rgba(*INK, .88); c.fill(); text(c, f'{lab}:00', -30, 42, 118, PAPER); text(c, 'PM' if lab != '12' else 'AM', 140, 40, 48, SUN); c.restore()
    for i in range(n): x, y = 330 + (i % 5) * 235 + (118 if i > 4 else 0), 800 + (i // 5) * 100; stamp(c, 'OK', x, y, 88, t - a0 - (i + 1) / 9 * (S1('n4e') + .15 - a0) + .2, SUN, (-.06, .05, -.03)[i % 3])
    vignette(c, .48)
def s_ceilblink(c, t, u, d):
    """No curtains. The light walks over the ceiling all night."""
    v = flash(5, t, 'n4'); dawn = ease(ramp(t, A('n4f', 14), S1('n4f') + .9)); col = TC[5]
    vgrad(c, [(0, mix(rgb('1A1430'), rgb('C98A5A'), .55 * dawn)), (.56, mix(rgb('221A3A'), rgb('E0A86C'), .5 * dawn)), (1, mix(rgb('150F26'), rgb('8A5A4A'), .5 * dawn))])
    for i in range(13): line(c, [(960 + (i - 6) * 360, -20), (960 + (i - 6) * 190, 560)], 10, INK, .5)
    poly(c, [(500, -10), (1500, -10), (1260, 560), (700, 560)]); fillc(c, mix(col, (1, 1, 1), .3), .62 * v * (1 - .6 * dawn)); [line(c, [(x0, -10), (x1, 560)], 20, mix(rgb('1A1430'), INK, .2), .85) for x0, x1 in ((750, 840), (1000, 980), (1250, 1120))]; line(c, [(590, 240), (1405, 240)], 18, mix(rgb('1A1430'), INK, .2), .85); line(c, [(0, 560), (W, 560)], 14, INK)
    c.rectangle(0, 566, W, 600); fillc(c, mix(rgb('2A2038'), rgb('8A5A4A'), .5 * dawn))
    def who(c, x, y, r): head(c, x + 24, y, r * 1.05, mood='tired' if u > 2.2 else 'calm', look=(.4, -1.2), tilt=-.30, halo=False, blink=1 if (t % 2.1) < .10 else 0)
    cot(c, 330, 1130, 1260, t, who, frame='8A5A4A'); c.rectangle(0, 566, W, 600); fillc(c, (.03, .03, .10), .42 * (1 - dawn) * (1 - .55 * v)); glow(c, 560, 760, 520, col, .30 * v)
    for q in BL:
        if q['tag'] == 'n4' and q['who'] == 5 and q['t0'] - .05 < t < q['t1'] + .80 and t < S0('n5a') - CARD - .5: glyphs(c, t, q, 1440, 640, 24, a=.92)
    vignette(c, .48); fade_out(c, u, d, .35)
SHOTS_B = [(CS[2], card2), (A('n2a', 2) - .10, s_clouds), (S0('n2b') - .15, s_switch), (A('n2b', 13) - .12, s_plug), (S0('n2c') - .15, s_windows), (A('n2c', 9) - .12, s_metal), (A('n2c', 15) - .12, s_leaves), (S0('n2d') - .12, s_glass), (A('n2d', 4) - .12, s_onstool), (S0('n2e') - .15, s_flash1), (A('n2e', 12) - .12, s_count1), (S0('n2f') - .05, s_next), (T_BOOM, s_strike), (T_BOOM + 1.12, s_capfloat),
           (S0('n2g') - .12, s_cables), (A('n2g', 18) - .12, s_dead), (S0('n2h') - .15, s_thirty), (A('n2h', 11) - .12, s_strikes), (A('n2h', 20) - .12, s_smolder), (S0('n2i') - .15, s_roll2), (A('n2i', 13) - .12, s_glow), (S0('n2j') - .15, s_again), (A('n2j', 5) - .20, s_goodnight),
           (CS[3], card3), (A('n3a', 2) - .10, s_smokeval), (A('n3a', 14) - .15, s_notsmoke), (A('n3a', 30) - .12, s_count11), (S0('n3b') - .15, s_ten), (S0('n3c') - .20, s_aim), (S0('n3d') - .15, s_below), (A('n3d', 17) - .12, s_notlamp), (A('n3d', 22) - .12, s_goodfire), (S0('n3e') - .15, s_cross), (A('n3e', 16) - .12, s_right),
           (S0('n3f') - .15, s_nine3), (A('n3f', 4) - .15, s_twodark), (S0('n3g') - .12, s_fourfive), (A('n3g', 6) - .02, s_threelong), (S0('n3h') - .15, s_calm), (A('n3h', 17) - .12, s_tomorrow),
           (CS[4], card4), (A('n4a', 2) - .10, s_sea), (A('n4a', 22) - .12, s_island), (S0('n4b') - .20, s_bandana), (A('n4b', 9) - .12, s_cloth), (A('n4b', 21) - .12, s_n95), (S0('n4c') - .15, s_poster4), (A('n4c', 9) - .14, s_items), (S0('n4d') - .15, s_nine4), (A('n4d', 4) - .15, s_fourdark), (A('n4d', 7) - .15, s_leaves5), (A('n4e', 4) - .12, s_hours), (S0('n4f') - .15, s_ceilblink)]
