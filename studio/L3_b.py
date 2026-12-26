"""Long 3, second part: night two (the flare), day and night three (water, food, play, a window)."""
from L3_base import *
from L3_a import nightword, foot, out3, wheelnight, brim

# ---------------- chapter cards: every night the moon is fuller and the ship is bigger ----------------
def nightcard(c, t, u, d, n, tod, ship, moon, rx=1210, hz=430, col=(1, 1, .92), eye_=0.0, amp=1.0, sharp=0.0, foam=0.0, front=False, sx=1420, row=3, soft_=None, rs=270, ry=8, clouds=(), wob=1.0, rag=1.0):
    k = ease(u / d)
    with Look(c, CX, 540, 1.0 + .03 * k):
        insert = [bow_on(row, sx, ship, t, .03, own=.05, win=(eye_, 0))] if front else [ship_on(row, sx, ship, t, .03, own=.05, rag=rag, name=False, ring=False, win=eye_)]
        w = sea3(c, t, tod, hz, insert + [raft_on(ry, rx, rs, t, hero_=False, door=0, glowin=.4)], moon=moon, amp=amp, sharp=sharp, foam=foam, clouds=clouds); waternumber(c, n, 560, hz + 48, 590, t, u / .55, col, wob, soft_=rgb(soft_ or OC[tod]['crest']))
    nightword(c, u); vignette(c, .42); fade_in(c, u, .3)
def card2(c, t, u, d): nightcard(c, t, u, d, 2, 'two', 260, (560, 330, 60, .22), sx=1500, row=2)
def card3(c, t, u, d): nightcard(c, t, u, d, 3, 'glow', 430, (560, 330, 64, .40), sx=1470, row=3, col=(.80, 1, .98), eye_=swing(t, 2.2))

# ---------------- night two ----------------
def s_nobodycame(c, t, u, d):
    """Eight, ten, noon: the sun climbs, he waits."""
    T1, T2 = A('n2a', 6) - (t - u) - .04, A('n2a', 9) - (t - u) - .04; i = 0 if u < T1 else (1 if u < T2 else 2); since = u - (0, T1, T2)[i]; look = ((-1.2, -.2), (1.2, -.2), (0, .8))[i]
    with Look(c, CX, 540, 1.0 + .04 * (1 - out_cubic(since / .3))):
        sea3(c, t + i * 9, 'morn', 560, [raft_on(8, (1000, 960, 920)[i], 800, t + i * 9, look=(look[0] * math.cos(u * 1.6), look[1]), mood=('calm', 'calm', 'tired')[i])], sun=((420, 330, 62), (900, 200, 66), (1420, 150, 70))[i], clouds=[((200, 300, 420, 60, 3, 9), (1200, 260, 520, 60, 5, 9), (700, 330, 380, 50, 8, 9))[i]])
    if i: big_time(c, ('10:00', '12:00')[i - 1], ('AM', 'PM')[i - 1], 330, 300, pop(since, .02, .2, 1.4))
    wash(c, (1, 1, 1), .35 * (1 - ease(since / .15)) if i else 0); vignette(c, .28)
def s_onejob(c, t, u, d):
    T1 = A('n2a', 13) - (t - u); k = pop(u, .15, .28, 1.3)
    sky3(c, 'morn', 700, t); Water('morn', 700).draw(c, t); bustv(c, 560, 560, 200, t, mood='cross' if u > T1 else 'calm', look=(.9, -.5)); cloudbubble(c, 1300, 420, 760, 520, (800, 520), k, 14)
    if k > .5: beacon3(c, 1200, 420, 230 * min(1, k), 0, t); (tag3(c, '1 JOB', 1450, 430, 96, pop(u, T1 - .05, .2, 2), PAPER, 'E8445A', .06) if u > T1 - .05 else None)
    vignette(c, .28)
def shade3(c, x, y, s, a=.18): poly(c, [(x - s * .46, y), (x + s * .46, y), (x + s * .74, y + 800), (x - s * .74, y + 800)]); g = cairo.LinearGradient(0, y, 0, y + 700); g.add_color_stop_rgba(0, .02, .06, .2, a * 1.8); g.add_color_stop_rgba(1, .02, .06, .2, 0); c.set_source(g); c.fill()
def s_company(c, t, u, d):
    T1 = A('n2b', 4) - (t - u); T2 = A('n2b', 11) - (t - u); k = ease((u - T1 + .5) / 1.3); x = lerp(-200, 960, k)
    with light_('morn'):
        with Look(c, CX, lerp(420, 560, ease(u / 1.4)), 1.02):
            sky3(c, 'morn', 220, t, [(300, 150, 420, 50, 3, 9)]); w = Water('morn', 220, bottom=420, rows=7); w.draw(c, t); sy = deep(c, t, 'morn', 335, amp=12, rays=.95); shade3(c, 960, 345, 800); a = .02 * math.sin(t * 1.4); belly(c, 960, sy(960), 780, t, a); wh, fr = him_in(t, (lerp(0, -.2, k), 1.2 * k), 'calm' if u < T2 else 'happy'); raft3(c, 960, sy(960), 780, t, a, wh, front=fr, anchor=False); dinner(c, x + 14 * math.sin(t * 1.3), 760 + 16 * math.sin(t * 1.7), 330, t, 1, 'calm' if u < T2 else 'flat', (.3, -.9) if k > .9 else (.4, 0), swim=1 if k < .95 else .4)
    tag3(c, 'SHADE', 1420, 640, 76, pop(u, T1 + .55, .2), rot=.05); vignette(c, .3)
def s_dinner(c, t, u, d):
    """The name tag was meant to help."""
    f = lambda i: A('n2b', i) - (t - u); T1, T2 = f(17) - .05, f(23) - .05; k = pop(u, T1, .22, 2); love = ease((u - T2) / .4); y0 = 700
    with light_('morn'):
        with Look(c, 960, 540, 1.0 + .06 * ease(u / d)):
            sky3(c, 'morn', 330, t, [(1100, 240, 480, 60, 5, 8)]); Water('morn', 330, bottom=900, rows=8).draw(c, t)
            fx = 1330 - 90 * love; dinner(c, fx, 610 + 10 * math.sin(t * 2.2), 520, t, -1, 'flat' if u < T2 else 'happy', (.6, -.2), tilt=.62 - .10 * love, swim=.5); sy = deep(c, t, 'morn', y0, amp=13, rays=.8, y1=1180)
            [(oval(c, fx + 60 + i * 26, y0 + 40 + i * 30, 7 + 2 * (i % 3), 7 + 2 * (i % 3)), fillc(c, (1, 1, 1), .4)) for i in range(4)]
            bustv(c, 620 + 70 * love, 420 + 10 * math.sin(t * 1.5), 190, t, hands=((-1.2, 2.0), (1.0, 2.15)), mood='calm' if u < T2 else 'happy', look=(1.1, .7), tilt=.12 + .06 * love); rr(c, -300, 760, 1240, 170, 85); fsq(c, RUB, 16); line(c, [(-300, 800), (900, 800)], 16, Q('9FAAE6'), .75); rr(c, -300, 900, 1210, 260, 90); fsq(c, RUB_D, 16)
            for i in range(5): v = (u - T2 - i * .22); (c.save(), c.translate(985 + 70 * math.sin(i * 2.1 + t), 420 - 190 * v), heart_(c, 0, 0, 84 + 26 * (i % 3), rgb('FF5A7A'), .2 * math.sin(i)), c.restore()) if 0 < v < 1.8 else None
    if k > 0: c.save(); c.translate(1500, 300); c.rotate(.06 * math.sin(t * 3)); c.scale(k, k); line(c, [(-30, -10), (-90, 150)], 7, INK); rr(c, -190, -62, 380, 124, 26); fill_stroke(c, PAPER, 13); c.arc(-160, 0, 13, 0, 2 * math.pi); fillc(c, INK); text(c, 'DINNER', 16, 30, 84, EMBER); c.restore()
    vignette(c, .28)
def s_sundown(c, t, u, d):
    T1 = A('n2c', 4) - (t - u); k = ease(u / d)
    with Look(c, CX, 540, 1.04 - .03 * k):
        sea3(c, t, 'dusk', 540, [raft_on(8, 1220, 620, t, look=(-1.2, -.2) if u > T1 + .4 else (0, 0), mood='calm' if u < T1 + .4 else 'shock')], sun=(620, lerp(470, 640, k), 96), glit=(620, .8, .8), clouds=[(100, 400, 620, 60, 3, 6), (1150, 300, 520, 50, 6, 5)])
    soundrings(c, 120, 532, t, [b for b in BELL if b[2] == 'n2'], 20, 620, 1.9, rgb('FFF0C0'), 8, .85, .34, (math.pi, 2 * math.pi)); vignette(c, .42)
def s_ship(c, t, u, d):
    T1 = A('n2c', 12) - (t - u); k = ease((u - .1) / 1.5)
    with Look(c, lerp(960, 820, ease(u / d)), 540, 1.0 + .16 * ease(u / d), box=SBOX):
        sea3(c, t, 'two', 540, [ship_on(1, lerp(120, 480, k), 330, t, .02, sink=.02, own=.03, rag=1, name=False, ring=False), raft_on(8, 1450, 640, t, look=(-1.2, -.3), mood='shock' if u < T1 + .3 else 'happy')], moon=(1000, 210, 56, .2))
    vignette(c, .48)
def s_step4(c, t, u, d):
    """Step four, in two pictures."""
    f = lambda i: A('n2d', i) - (t - u); T1, T2 = f(3) - .05, f(9) - .1
    with light_('star', .86):
        c.set_source_rgb(*Q('E9742E')); c.paint(); glow(c, 960, 400, 1100, Q('FFC37A'), .4); rr(c, 330, 120, 1260, 150, 40); fill_stroke(c, PAPER, 15); c.arc(430, 195, 54, 0, 2 * math.pi); fillc(c, STEPC[3]); text(c, '4', 430, 226, 84, PAPER); text(c, 'SIGNALS', 520, 234, 104, INK, align='l'); stepicon(c, 4, 1480, 195, 104, INK)
    for i, (x, a) in enumerate(((560, T1), (1360, T2))):
        k = pop(u, a, .28, 1.2)
        if k < .02: continue
        c.save(); c.translate(x, 590); c.scale(k, k); rr(c, -340, -250, 680, 500, 40); fill_stroke(c, rgb('10164A'), 16, PAPER); c.save(); rr(c, -332, -242, 664, 484, 34); c.clip(); vgrad_box(c, OC['two']['sky'], -242, 60, -340, 340); c.rectangle(-340, 60, 680, 200); fillc(c, '1C2260'); s_ = (46, 220)[i]; miniship(c, (150, 120)[i], (52, 20)[i], s_, rgb('8E9CE0'), 1); miniraft(c, -190, 120, 150)
        if i == 0: miniflare(c, -110, 70, 90, 0, t)
        else: miniflare(c, -110, 70, 90, 1, t); glow(c, -110, 10, 420, rgb('FF4A4A'), .55)
        c.restore(); rr(c, -340, -250, 680, 500, 40); c.set_source_rgb(*PAPER); c.set_line_width(14); c.stroke(); c.save(); c.translate(270, -190); (crossmark(c, 0, 0, 46) if i == 0 else (c.arc(0, 0, 62, 0, 2 * math.pi), fillc(c, '39C46D'), tick(c, 0, 0, 70, 1, 'FFF6E9'))); c.restore(); text(c, ('TOO FAR', 'CLOSE ENOUGH')[i], 0, 330 - 100, 58, PAPER, stroke=9); c.restore()
    vignette(c, .36)
def vgrad_box(c, stops, y0, y1, x0, x1): g = cairo.LinearGradient(0, y0, 0, y1); [g.add_color_stop_rgb(i / (len(stops) - 1), *rgb(q)) for i, q in enumerate(stops)]; c.set_source(g); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()
def miniflare(c, x, y, s, on, t): line(c, [(x, y), (x, y - s * .5)], s * .16, rgb('E8283C')); (glow(c, x, y - s * .55, s * 1.4, rgb('FF4A4A'), .9), glow(c, x, y - s * .55, s * .5, (1, 1, 1), 1)) if on else None
def s_thats(c, t, u, d):
    T1 = .85; k = ease((u - T1) / .3)
    with light_('two', .62): sky3(c, 'two', 640, t); Water('two', 640).draw(c, t); bustv(c, 960, 540, 225, t, hands=((-1.0, 3.0), (lerp(1.2, 1.15, k), lerp(3.4, .75, k))), bends=(1, 1 if k > .5 else -1), mood='shock' if u < .5 else 'happy', look=(-1.1, -.2), lit=.78); (flare_stick(c, 960 + 1.24 * 225, 540 + lerp(3.4, .40, k) * 225, 330, .10 * math.sin(t * 4)), c.arc(960 + 1.16 * 225, 540 + lerp(3.4, .75, k) * 225, 62, 0, 2 * math.pi), fsq(c, EMBER, 20)) if k > .02 else None
    vignette(c, .45)
def redness(t): return flarelight(t)
def burning(c, x, y, s, rot, t, on):
    """The flare in his hand: smoke, sparks, a white heart."""
    c.save(); c.translate(x, y); c.rotate(rot); flare_stick(c, 0, 0, s, 0); yy = -s * .60; f = .9 + .1 * noise(t * 3)
    if on > .02:
        glow(c, 0, yy, s * 4.6 * f, rgb('FF3A3A'), .62 * on); glow(c, 0, yy, s * 1.6 * f, rgb('FF8A6A'), .9 * on); glow(c, 0, yy, s * .58 * f, (1, 1, 1), on); R = random.Random(int(t * 30))
        for i in range(15): an = R.uniform(-2.9, -.25); q = s * R.uniform(.3, 1.0); line(c, [(math.cos(an) * q * .35, yy + math.sin(an) * q * .35), (math.cos(an) * q, yy + math.sin(an) * q)], s * .026, rgb('FFE3B0'), .9 * on)
        oval(c, 0, yy - s * .05, s * .10, s * .19 * f); fillc(c, (1, 1, 1), on)
    c.restore()
    if on > .02:
        for i in range(8): v = (t * .6 + i / 8) % 1; puff(c, x + s * (.3 + 2.2 * v) + 20 * math.sin(i * 2 + v * 4), y - s * (.7 + 1.5 * v), s * (.10 + .42 * v), rgb('FF9A8A'), .26 * (1 - v) * on)
def flareclock(c, t, x=1700, y=250):
    """Sixty seconds that run out in fifteen."""
    a, b = S0('n2e'), FLARE[1]; k = pop(t, a + .55, .25, 1.6)
    if k < .02 or t > b + .5: return
    v = clamp((b - t) / (b - a - .55)); n = int(math.ceil(60 * v)); c.save(); c.translate(x, y); c.scale(k, k); c.arc(0, 0, 92, 0, 2 * math.pi); fill_stroke(c, INK, 9, PAPER); c.set_line_width(18); c.set_source_rgb(*rgb('FF5A4A')); c.new_path(); c.arc(0, 0, 74, -math.pi / 2, -math.pi / 2 + 2 * math.pi * max(.001, v)); c.stroke(); text(c, str(n), 0, 30, 84, PAPER); c.restore()
def s_light(c, t, u, d):
    """It burns. Everything he can see is red."""
    on = flarelight(t); T1 = A('n2d', 24) - (t - u) - .1; T2 = A('n2d', 29) - (t - u); tod = 'red' if on > .3 else 'two'; w = Water(tod, 470); x, s = 820, 1010; y, a = float_(w, 8, x, t); a *= .5
    with Look(c, 960, 540, 1.0 + .03 * u / d):
        with light_(tod, .78 if on > .3 else .5):
            sky3(c, tod, 470, t)
            def obj(c):
                wh, fr = him_in(t, (1.1, -.3), 'scared' if u < 1.4 else 'calm', dx=.05, arms=False); raft3(c, x, y + 50, s, t, a, wh)
                c.save(); c.translate(x, y + 50); c.rotate(a); sleeve(c, (.12 * s, -.235 * s), (.52 * s, -.33 * s), .080 * s, 1, Q(TEAL, .85), Q(EMBER, .9)); c.restore(); c.save(); c.translate(x, y + 50); c.rotate(a); burning(c, .545 * s, -.40 * s, 190, .42, t, on); c.restore()
            w.draw(c, t, [(8, obj)])
            if on > .3: [(line(c, [(1400 + 60 * math.sin(i * 1.9) + 120 * ((t * .9 + i * .23) % 1), 560 + 330 * ((t * .9 + i * .23) % 1)), (1404 + 60 * math.sin(i * 1.9) + 120 * ((t * .9 + i * .23) % 1), 580 + 330 * ((t * .9 + i * .23) % 1))], 9, rgb('FFD27A'), 1 - ((t * .9 + i * .23) % 1))) for i in range(5)]
    q = ease((u - T1) / .3) * (1 - ease((u - T2 - 1.0) / .3))
    if q > .02: [(line(c, [(60 + (t * 520 + i * 370) % 900, 240 + i * 90), (260 + (t * 520 + i * 370) % 900, 240 + i * 90)], 10, PAPER, .55 * q), poly(c, [(300 + (t * 520 + i * 370) % 900, 240 + i * 90), (256 + (t * 520 + i * 370) % 900, 216 + i * 90), (256 + (t * 520 + i * 370) % 900, 264 + i * 90)]), fillc(c, PAPER, .55 * q)) for i in range(4)]; tag3(c, 'WIND', 300, 170, 66, q, rot=-.04)
    wash(c, (1, .85, .8), .8 * math.exp(-max(0, t - FLARE[0]) * 7) if t > FLARE[0] else 0); vignette(c, .5)
def s_minute(c, t, u, d):
    with Look(c, lerp(960, 900, ease(u / d)), 540, 1.0 + .05 * u / d, box=SBOX):
        sea3(c, t, 'red', 540, [bow_on(3, 560, 640, t, .34, own=.12), raft_on(8, 1400, 560, t, look=(-1.2, -.3), mood='shock', him=dict(arms=True))])
        x, y = 1590, 640; burning(c, x, y + 8 * math.sin(t * 1.6), 110, .35, t, flarelight(t))
    flareclock(c, t); vignette(c, .5)
def redshot(c, t, u, d, cx, cy, s, z0=1.0, z1=1.06, **k):
    """A close look at one part of her, in red light. cx, cy: the point of the boat (in boat units) in the middle."""
    a = .03 * math.sin(t * .9)
    with Look(c, CX, 540, lerp(z0, z1, u / d)): sky3(c, 'red', 760, t); (Water('red', 760).draw(c, t) if cy * s > -700 else None); c.save(); c.translate(960, 540); c.rotate(a); c.translate(-cx * s, -cy * s); (light_('red', .46, .14).__enter__(), penelope(c, 0, 0, s, t, 0, rag=1, wind=1.0, **k)); AMB[:] = [1.0, rgb('4A2A5E'), .16]; c.restore()
    glow(c, 1500, 900, 1200, rgb('FF5A4A'), .22 * flarelight(t)); flareclock(c, t); vignette(c, .55)
def s_sail(c, t, u, d): redshot(c, t, u, d, -.13, -.62, 1650, 1.0, 1.08, name=False, ring=False)
def s_lamps(c, t, u, d): redshot(c, t, u, d, .045, -1.10, 2100, 1.0, 1.10, name=False, ring=False)
def s_deck(c, t, u, d): redshot(c, t, u, d, -.27, -.255, 3600, 1.0, 1.05, name=False, ring=False, wrot=.5 * math.sin(t * .8), bell=.35 * math.sin(t * 2.6))
def s_wheel(c, t, u, d):
    T1 = A('n2f', 16) - (t - u); wheelnight(c, t, 'red', .10 * math.sin(u * 3) + (1.5 * (u - T1 + .55) if u > T1 - .55 else 0), 1.0 + .06 * u / d, .46, .14); glow(c, 1700, 900, 1200, rgb('FF5A4A'), .25 * flarelight(t)); flareclock(c, t); vignette(c, .55)
def s_coming(c, t, u, d):
    """He waves. Then he stops waving."""
    f = lambda i: A('n2g', i) - (t - u); T1, T2 = f(2), f(4); k = ease((u - .2) / d); arm = 1 - ease((u - T2 + .1) / .7); wave = .35 * math.sin(u * 9) * (1 - ease((u - T1) / .5)) if u < T2 else 0
    with Look(c, lerp(900, 840, k), 520, 1.0 + .10 * k, box=SBOX):
        sea3(c, t, 'red', 520, [bow_on(4, 600, lerp(760, 1240, k), t, .38, own=.12)])
    with light_('red', .70): x, y, r = 1500, 720, 175; sleeve(c, (x - r * 1.25, y + r * 1.9), (x - r * lerp(1.6, 2.0 + wave, arm), y + r * lerp(3.6, -.6, arm)), r, 1, Q(TEAL, .8), Q(EMBER, .85)); backv(c, x, y + 6 * math.sin(t * 1.7), r, t, .72, .25 + .5 * k); burning(c, x + r * 1.95, y + r * .5, 210, .22, t, flarelight(t))
    flareclock(c, t, 1010, 250); vignette(c, .5)
def s_out(c, t, u, d):
    """The light goes. She does not."""
    on = flarelight(t); tod = 'red' if on > .25 else 'two'; dark = on < .25
    with Look(c, CX, 540, 1.0 + .08 * u / d):
        if dark: sea3(c, t, 'two', 560, [bow_on(4, 560, 1500, t, .02, own=.03)], tw=.3); night(c, .45)
        else: sea3(c, t, 'red', 560, [bow_on(4, 560, 1420, t, .40, own=.12)])
        with light_(tod, .74 if on > .25 else .22, .08):
            if dark:      # only his eyes are left
                bustv(c, 1300, 560, 230, t, mood='shock', look=(-.9, -.1), shiver=.6, lit=.20); night(c, .62, col=(.03, .035, .14)); j = .6 * 230 * .022 * math.sin(t * 58)
                for s in (-1, 1): px = 1300 + j + s * 230 * .36 - .9 * 230 * .13; oval(c, px, 560 + 230 * .05, 230 * .205, 230 * .245); fillc(c, (1, 1, 1)); oval(c, px - 13, 560 + 230 * .05, 21, 25); fillc(c, INK)
            else: bustv(c, 1300, 560, 230, t, hands=((-1.0, 3.0), (1.25, 1.1)), mood='scared', look=(1.0, -.3) if u > .7 else (-1, 0), shiver=.6, lit=.8); burning(c, 1300 + 1.34 * 230, 560 + .55 * 230, 280, .16, t, on)
    vignette(c, .55)
def s_two(c, t, u, d):
    T1 = A('n2h', 5) - (t - u); g = pop(u, .55, .25, 1.6)
    with light_('two', .50, .13):
        tent3(c, t, 'two', None, lerp(760, 620, ease(u / d)), 610, 1.22, door=0, actors=lambda c: sitv(c, 800, 1010, 540, t, mood='scared', look=(-1.2, -.2) if u < T1 else (1.2, -.4)), dark=.40, holes=((560, 620, 700, .9, .85),), letters=.2, cardon=False, pocket=False, front=lambda c: twoflares(c, t, g))
    vignette(c, .58)
def twoflares(c, t, g):
    rr(c, 180, 420, 330, 250, 26); fsq(c, 'D9581F', 13); [flare_stick(c, 280 + i * 110, 460, 190, .07 * (2 * i - 1)) for i in range(2)]; rr(c, 180, 540, 330, 140, 22); fsq(c, 'F08A3E', 13); (tag3(c, '2', 470, 400, 74, g, PAPER, 'E8445A') if g > .02 else None)
def s_gone(c, t, u, d):
    s = math.sin(u * 2.6)
    with Look(c, CX, 540, 1.06 - .05 * ease(u / d)): sea3(c, t, 'pink', 530, [raft_on(8, 960, 560, t, look=(-1.3 * s, -.2), mood='calm')], sun=(1420, 500, 70), glit=(1420, .6, .7), clouds=[(200, 330, 600, 60, 3, 7), (1200, 250, 460, 50, 5, 6)])
    vignette(c, .34)

# ---------------- day three ----------------
def heat(c, t, a=.5):
    """Air that shakes above the water."""
    for i in range(10): y = 470 + i * 13; line(c, [(x, y + 6 * math.sin(x / 70 + t * 5 + i)) for x in range(-20, 1960, 34)], 5, (1, 1, .92), a * .30)
def s_day3(c, t, u, d):
    f = lambda i: A('n3a', i) - (t - u); w = Water('noon', 470, amp=.45); y = w.at(7, 960, t) - 20; s = 900
    with Look(c, CX, 540, 1.0 + .05 * u / d):
        with light_('noon'):
            sky3(c, 'noon', 470, t); sun3(c, 1500, 250, 110, 'FFFFF0', 'FFF0B0', 1)
            for i in range(12): a = i * math.pi / 6 + t * .12; line(c, [(1500 + 155 * math.cos(a), 250 + 155 * math.sin(a)), (1500 + (205 + 12 * math.sin(t * 3 + i)) * math.cos(a), 250 + (205 + 12 * math.sin(t * 3 + i)) * math.sin(a))], 18, rgb('FFFFF0'), .9)
            def obj(c):
                raft3(c, 960, y + 48, s, t, 0, None, front=None)
                # he hangs over the edge like a towel
                hx, hy, r = 1000, y - 88, 92; [sleeve(c, (hx + k * 80, hy + 20), (hx + k * 128, hy + 165 + 8 * math.sin(t * 1.4 + k)), 84, k) for k in (-1, 1)]; head(c, hx, hy + 42, r, mood='tired', look=(0, .6), tilt=.12, halo=False)
            w.draw(c, t, [(7, obj)])
    heat(c, t); [tag3(c, s_, x, y_, 70, pop(u, a, .2), rot=r_) for s_, x, y_, a, r_ in (('NO WIND', 330, 330, f(11), -.05), ('NO CLOUDS', 1500, 560, f(13), .05))]; vignette(c, .3, (.35, .12, .02))
def s_hot(c, t, u, d):
    """Hot air wants more room."""
    f = lambda i: A('n3a', i) - (t - u); T1, T2 = f(21) - .3, f(27) - .05; k = ease(u / T2) * (1 - ease((u - T2) / .55)); w = Water('noon', 520, amp=.45); y = w.at(8, 960, t) + 40; jig = 5 * math.sin(t * 46) * k
    with Look(c, CX, 540, 1.0):
        with light_('noon'):
            sky3(c, 'noon', 520, t); sun3(c, 1560, 210, 100, 'FFFFF0', 'FFF0B0', 1)
            def obj(c): c.save(); c.translate(960 + jig, y); c.scale(1 + .24 * k, 1 + .30 * k); wh, fr = him_in(t, (0, -.8) if u < T2 else (1.2, .6), 'scared' if u < T2 else 'calm'); raft3(c, 0, 0, 760, t, 0, wh, front=fr); c.restore()
            w.draw(c, t, [(8, obj)])
            if u > T2: [puff(c, 1390 + 420 * v, y - 100 - 60 * v + 20 * math.sin(i * 2), 20 + 80 * v, (1, 1, 1), .55 * (1 - v)) for i in range(7) for v in [((t * 1.8 + i / 7) % 1)]]
    heat(c, t); (stamp(c, 'PFFFT', 1560, 520, 130, u - T2 - .02, PAPER, .10) if u > T2 else None); [line(c, [(960 + a_ * (560 + 40 * k), y - 230 + b_), (960 + a_ * (620 + 60 * k), y - 230 + b_ * 1.2)], 12, PAPER, .8 * k) for a_ in (-1, 1) for b_ in (-110, 0, 110)] if u < T2 else None; vignette(c, .3, (.35, .12, .02))
def s_nightpump(c, t, u, d):
    p = .5 + .5 * math.sin(u * 9)
    with light_('glow', .62):
        def act(c): pump3(c, 1120, 1010, 270, p); herov(c, 920, 1010, 560, feet=((-.08, 0), (.24, -.20 + .13 * p)), hands=((-.18, .12), (.18, .10)), lean=.05, mood='tired', look=(.6, .8), facing=1)
        tent3(c, t, 'glow', out3(t, 'glow', 560), 960, 600, 1.12, actors=act, card=(1, 1, 0, 1, 0, 0, 0), letters=.25, bags=3)
    vignette(c, .45)
def bagsrow(c, t, squash=0.0, y=905, x=960):
    for i in range(3): waterbag(c, x + (i - 1) * 150, y + 34 * squash, 190, .05 * (i - 1), 1 - .75 * squash)
def s_safe(c, t, u, d):
    """Somewhere safe."""
    f = lambda i: A('n3b', i) - (t - u); T1 = f(8) - .1; pat = .12 * math.exp(-((u - f(12) - .12) / .10) ** 2); k = ease((u - T1) / .8)
    with light_('noon', .98):
        def act(c): bagsrow(c, t, 0, 905, 1000); bustv(c, 560, 640, 170, t, hands=((-1.0, 3.0), (lerp(1.0, 1.75, k), lerp(3.0, .98 + pat * 2, k))), bends=(1, 1 if k > .5 else -1), mood='happy' if u > T1 else 'calm', look=(1.0, .6), lit=1)
        tent3(c, t, 'noon', out3(t, 'noon', 560, amp=.5), lerp(1040, 1090, ease(u / d)), 640, 1.20, actors=act, card=(1, 1, 0, 1, 0, 0, 0), hi=5, letters=.3, hot=.6, pocket=False)
    tag3(c, '3 LEFT', 880, 430, 76, pop(u, f(5), .2) * (1 - ease((u - f(11)) / .2)), PAPER, 'E8445A', -.04); tag3(c, 'SAFE', 880, 430, 84, pop(u, f(12), .2, 2), PAPER, '39C46D', .05); vignette(c, .3)
def s_splat(c, t, u, d):
    """Then he sits down."""
    T1 = T_SPLAT - (t - u); q = u - T1; down = ease((u - .45) / (T1 - .45)) ** 2.2 if u < T1 else 1; sh = shake(t, T_SPLAT, 16, 6, 44)
    with light_('noon', .98):
        def act(c):
            if q < 0: bagsrow(c, t, 0); herov(c, 960, lerp(1010, 1010, down), 640, crouch=.95 * down, feet=((-.12, 0), (.12, 0)), hands=((-.30, -.26 + .30 * down), (.30, -.26 + .30 * down)), mood='happy' if down < .6 else 'calm', look=(0, -.6))
            else: [waterbag(c, 960 + (i - 1) * 190, 992, 200, .10 * (i - 1), .02) for i in range(3)]; sitv(c, 960, 990, 560, t, mood='shock' if q < 1.4 else 'sad', look=(0, .3) if q < .8 else (-.9 if q < 1.6 else .9, .8), blink=1 if .95 < q < 1.08 else 0); gush(c, 960, 940, 620, q, 40, 'BFE9FF', 4, 1.15)
        tent3(c, t, 'noon', out3(t, 'noon', 560, amp=.5), CX + sh, 620, 1.16 + .10 * ease(q / .5) * (q > 0), actors=act, card=(1, 1, 0, 1, 0, 0, 0), letters=.3, hot=.6, pocket=False, flood=.22 * ease(q / .6) if q > 0 else 0)
    if 0 < q < .8: stamp(c, 'SPLAT', 1420, 330, 170, q, rgb('4DB4F0'), .12)
    vignette(c, .3)
def s_puddle(c, t, u, d):
    T1 = A('n3c', 6) - (t - u); z = lerp(3.4, .34, ease((u - .2) / 2.9)); 
    with light_('blue', 1): seatop(c, t, 'blue', 1.0); [seatop_layer(c, t, z)]; rafttop(c, 960, 540, 560 * z ** .9, t)
    vignette(c, .4)
def seatop_layer(c, t, z):
    """Crests that shrink as we rise."""
    R = random.Random(7); cr = rgb('EAF7FF')
    for i in range(160):
        a = R.uniform(0, 6.28); r = R.uniform(.12, 4.2) * 640; x, y = 960 + math.cos(a) * r * z, 540 + math.sin(a) * r * z * .62
        if not (-100 < x < W + 100 and -60 < y < H + 60): continue
        L_ = max(16, R.uniform(70, 190) * z ** .8); k = .5 + .5 * math.sin(t * R.uniform(.6, 1.4) + i); c.new_path(); c.move_to(x - L_ / 2, y); c.curve_to(x - L_ * .2, y - L_ * .10, x + L_ * .1, y + L_ * .08, x + L_ / 2, y - L_ * .02); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*cr, .16 + .38 * k); c.set_line_width(max(2, L_ * .04)); c.stroke()
def kidney(c, x, y, s, t=0.0, face=1, mood=0.0):
    """One of the two who do the work."""
    c.save(); c.translate(x, y); c.rotate(.05 * math.sin(t * 6 + x)); c.scale(s * face, s); c.new_path(); c.move_to(.10, -.48); c.curve_to(.52, -.52, .58, .0, .50, .26); c.curve_to(.40, .54, .02, .56, -.06, .34); c.curve_to(-.12, .18, .06, .12, .04, -.02); c.curve_to(.02, -.14, -.16, -.20, -.12, -.34); c.curve_to(-.08, -.44, .02, -.48, .10, -.48); c.close_path(); fill_stroke(c, rgb('D9566A'), .045); rr(c, .0, -.36, .52, .12, .05); fill_stroke(c, PAPER, .03)
    for k in (0, 1): xx = .16 + k * .22; (oval(c, xx, -.13, .052, .070), fillc(c, (1, 1, 1)), oval(c, xx, -.13, .052, .070), c.set_source_rgb(*INK), c.set_line_width(.022), c.stroke(), c.arc(xx + .01, -.115, .025, 0, 2 * math.pi), fillc(c, INK))
    c.new_path(); c.arc(.27, .16, .07, math.pi * 1.15, math.pi * 1.85); c.set_source_rgb(*INK); c.set_line_width(.035); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); [(oval(c, .58 + .05 * i, -.30 - .25 * ((t * 1.7 + i * .5) % 1), .022, .038), fillc(c, '7FD0F8', 1 - ((t * 1.7 + i * .5) % 1))) for i in range(2)]; c.restore()
def cup3(c, x, y, s, fill=1.0, col='4DB4F0', salt=0):
    """A measuring cup."""
    c.save(); c.translate(x, y); c.scale(s, s); c.new_path(); c.move_to(-.42, -.50); c.line_to(.42, -.50); c.line_to(.34, .48); c.line_to(-.34, .48); c.close_path(); c.set_source_rgba(1, 1, 1, .35); c.fill(); q = lerp(.48, -.40, fill); w0 = .34 + .08 * (.48 - q) / .98; c.new_path(); c.move_to(-w0, q); c.line_to(w0, q); c.line_to(.34, .48); c.line_to(-.34, .48); c.close_path(); fillc(c, col); R = random.Random(2); [(c.save(), c.translate(R.uniform(-.26, .26), R.uniform(q + .12, .40)), c.rotate(R.uniform(0, 1.5)), rr(c, -.05, -.05, .10, .10, .015), fill_stroke(c, (1, 1, 1), .018), c.restore()) for _ in range(salt)] if fill > .3 else None
    c.new_path(); c.move_to(-.42, -.50); c.line_to(.42, -.50); c.line_to(.34, .48); c.line_to(-.34, .48); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*INK); c.set_line_width(.05); c.stroke(); c.new_path(); c.arc(.385, -.04, .20, -1.42, 1.35); c.set_line_width(.07); c.stroke(); c.restore()
def s_salt(c, t, u, d):
    """What the sea does to somebody who drinks it."""
    f = lambda i: A('n3c', i) - (t - u); T1, T2 = f(21) - .3, f(24) - .1; k = ease((u - T2) / .5); vgrad(c, [(0, 'FFE3B8'), (1, 'FFB98A')]); x0 = lerp(0, -230, k)
    cup3(c, 520 + x0, 470, 360, 1, salt=11); text(c, 'SEAWATER', 520 + x0, 740, 74, INK)
    if u > T1 or True: q = pop(u, T1, .25, 1.4) * (1 - ease((u - T2 - 1.0) / .3)); (c.save(), c.translate(1180, 430), c.scale(max(.02, q), max(.02, q)), kidney(c, -190, 20, 340, t), kidney(c, 200, 20, 340, t + .4, 1), text(c, 'KIDNEYS', 20, 310, 74, INK), c.restore()) if q > .02 else None
    if k > .02:
        text(c, '1 IN', 290, 230, 96, INK); n = u - f(29)
        for i in range(2): q = pop(u, f(30) + i * .55, .25, 1.6); (c.save(), c.translate(1180 + i * 360, 470), c.scale(q, q), cup3(c, 0, 0, 330, (1, .55)[i], 'FFD84D'), c.restore()) if q > .02 else None
        q = pop(u, f(30), .25); (c.save(), c.translate(1360, 230), c.scale(q, q), text(c, 'MORE OUT', 0, 0, 96, EMBER), c.restore()) if q > .02 else None
        a = ease((u - f(27)) / .4); (line(c, [(560, 480), (lerp(560, 880, a), 480)], 26, INK), poly(c, [(lerp(560, 930, a), 480), (lerp(560, 930, a) - 70, 430), (lerp(560, 930, a) - 70, 530)]), fillc(c, INK)) if a > .05 else None
    fact_tag(c, t, S0('n3c') + 4.3, S1('n3c') + .2, 'NOAA', y=880); vignette(c, .22, (.5, .2, .1))
def steprow(c, n, title, y=195, size=104):
    rr(c, 330, y - 75, 1260, 150, 40); fill_stroke(c, PAPER, 15); c.arc(430, y, 54, 0, 2 * math.pi); fillc(c, STEPC[n - 1]); text(c, str(n), 430, y + 31, 84, PAPER); text(c, title, 520, y + 38, size, INK, align='l'); stepicon(c, n, 1480, y, 104, INK)
def cardroom(c, tod='noon', k=.98):
    c.set_source_rgb(*Q('E9742E')); c.paint(); glow(c, 960, 400, 1100, Q('FFC37A'), .45); [line(c, [(960, -300), (xx, 1300)], 9, inkk(), .32) for xx in (-300, 420, 1500, 2300)]
def s_food(c, t, u, d):
    f = lambda i: A('n3d', i) - (t - u); T1, T2 = f(3) - .05, f(8) - .05
    with light_('noon', .98): cardroom(c); steprow(c, 6, 'FOOD'); bustv(c, 420, 620, 175, t, mood='sad', look=(1.1, -.2)); (waterbag(c, 1010, 580, 330 * max(.02, pop(u, T1, .25, 1.4)), .05, .06) if u > T1 else None); 
    q = pop(u, T1 + .15, .2, 1.6); crossmark(c, 1010, 580, 110, q); a = ease((u - T2 + .3) / .3); (line(c, [(1190, 580), (lerp(1190, 1330, a), 580)], 24, INK), poly(c, [(1390, 580), (1326, 532), (1326, 628)]), fillc(c, INK, a)) if a > .1 else None; q = pop(u, T2, .25, 1.6); (c.save(), c.translate(1580, 580), c.scale(q, q), c.arc(0, 0, 130, 0, 2 * math.pi), fill_stroke(c, (1, 1, 1), 14), c.arc(0, 0, 86, 0, 2 * math.pi), c.set_source_rgba(*INK, .2), c.set_line_width(7), c.stroke(), c.restore(), crossmark(c, 1580, 580, 104 * q)) if q > .02 else None; vignette(c, .28)
def s_menu(c, t, u, d):
    """The menu has one line."""
    f = lambda i: A('n3d', i) - (t - u); T1, T2 = f(13) + .1, f(16) - .05; flip = ease((u - T2) / .75) if u > T2 else 0
    with light_('morn'):
        deep(c, t, 'morn', 0, rays=.9); c.save(); c.translate(1330, 470); c.rotate(.03 * math.sin(t * 1.4)); rr(c, -300, -330, 600, 660, 30); fsq(c, 'B9784A', 18); rr(c, -262, -292, 524, 584, 16); fsq(c, '2A4A44', 12); text(c, 'MENU', 0, -180, 110, PAPER); line(c, [(-170, -140), (170, -140)], 7, PAPER, .7); text(c, 'DINNER', 0, 10, 120, SUN); k = ease((u - T1) / .25); line(c, [(-215, 6), (lerp(-215, 215, k), lerp(6, -60, k))], 34, INK) if k > .02 else None; line(c, [(-215, 6), (lerp(-215, 215, k), lerp(6, -60, k))], 20, rgb('E8445A')) if k > .02 else None; text(c, 'NOTHING', 0, 180, 96, PAPER) if k > .9 else None; c.restore()
        y = 560 - 210 * math.sin(math.pi * flip); dinner(c, 560, y + 12 * math.sin(t * 2), 520, t, 1, 'worried' if u < T1 + .3 else 'happy', (1, -.1), tilt=-2 * math.pi * flip, swim=1.4 if flip else .6)
    vignette(c, .3)
def s_play(c, t, u, d):
    """He reads it twice."""
    f = lambda i: A('n3e', i) - (t - u); T1, T2 = f(2) - .05, f(3) - .05
    with light_('noon', .98):
        cardroom(c); k = ease((u - T2) / .3) * (1 - ease((u - f(7)) / .4)); x = lerp(440, 590, k); bustv(c, x, 600, 205, t, mood='calm' if u < T1 else ('shock' if u < f(7) else 'happy'), look=(1.2, -.2 + .1 * math.sin(u * 14) * k), tilt=.10 * k); z = pop(u, T1, .3, 1.8)
        c.save(); c.translate(1360, 470); c.rotate(.03 * math.sin(t * 3)); rr(c, -370, -270, 740, 540, 50); fill_stroke(c, PAPER, 18); c.arc(-250, -140, 62, 0, 2 * math.pi); fillc(c, STEPC[6]); text(c, '7', -250, -106, 94, PAPER); (c.save(), c.scale(z, z), text(c, 'PLAY', 0, 110, 230, EMBER, stroke=16), c.restore()) if z > .02 else None; stepicon(c, 7, 240, -140, 120, INK); c.restore()
    fact_tag(c, t, A('n3e', 3), A('n3e', 13) + .1, 'U.S. COAST GUARD', x=1000, y=850); vignette(c, .28)
def s_spy(c, t, u, d):
    """Something blue."""
    f = lambda i: A('n3e', i) - (t - u); T1, T2, T3 = f(15), f(22) - .05, f(23) - .1; w = Water('blue', 500); s = 940; y, a = float_(w, 8, 800, t)
    with Look(c, lerp(960, 1010, ease(u / d)), 540, 1.0 + .06 * ease(u / d), box=SBOX):
        with light_('blue'):
            sky3(c, 'blue', 500, t); q = math.sin(u * 2.2)
            def obj(c): wh, fr = him_in(t, (q * 1.2, -.4) if u < T2 else (1.2, .5), 'happy' if T1 < u < T1 + .7 else ('smug' if u < T3 else 'calm')); raft3(c, 760, y + 46, s, t, a * .6, wh, front=fr)
            w.draw(c, t, [(8, obj), (8, lambda c: dinner(c, 1500, w.at(8, 1500, t) - 74, 430, t, -1, 'flat' if u < T3 + .2 or True else 'calm', (.5, -.3), tilt=.50, swim=.3, blink=1 if (u % 2.1) < .12 else 0))])
    if u > T2: [tag3(c, 'BLUE', x_, y_, 66, pop(u, T2 + .15 + i * .10, .2, 1.8) * (1 - ease((u - T3 + .1) / .2)), INK, rgb('8FD0FF'), r_) for i, (x_, y_, r_) in enumerate(((420, 230, -.08), (1330, 200, .06), (1680, 470, -.05), (300, 640, .07)))]
    if u > T3 - .35: k = pop(u, T3 - .35, .25, 1.6); c.save(); c.translate(1660, 400); c.scale(k, k); rr(c, -120, -90, 240, 170, 60); fill_stroke(c, PAPER, 13); poly(c, [(-70, 70), (-10, 74), (-100, 140)]); fillc(c, PAPER); text(c, 'RED?', 0, 24, 84, INK); c.restore()
    vignette(c, .26)

# ---------------- night three ----------------
def comet(t): a = t * 1.15; return 960 + 640 * math.cos(a), 700 + 150 * math.sin(a * 1.0 + .5), a
def s_glow(c, t, u, d):
    """Whatever moves in it, glows."""
    f = lambda i: A('n3f', i) - (t - u); T2 = f(12) - .3; k = ease((u - T2) / 1.2)
    with light_('glow', .70):
        with Look(c, lerp(960, 1000, k), lerp(520, 600, k), lerp(1.0, 1.10, k), box=SBOX):
            sky3(c, 'glow', 250, t); w = Water('glow', 250, bottom=470, rows=7, crest=1.3); w.draw(c, t); sy = deep(c, t, 'glow', 385, amp=13, rays=.12, motes=20); x0 = 960; a = .02 * math.sin(t * 1.4); glow(c, x0, sy(x0) + 30, 520, rgb('4CF0F0'), .35); belly(c, x0, sy(x0), 740, t, a)
            for i in range(60): R = random.Random(i); x = R.uniform(-100, 2020); y = 400 + 700 * R.random(); q = max(0, math.sin(t * R.uniform(1.5, 4) + i)) ** 2; c.arc(x, y, R.uniform(2, 5), 0, 2 * math.pi); fillc(c, '9CFFF6', .7 * q)
            wh, fr = him_in(t, (.9 * math.cos(t * 1.15), 1.2), 'happy'); raft3(c, x0, sy(x0), 740, t, a, wh, front=fr, anchor=False)
            for i in range(34):      # his long tail of light
                v = i / 33; x, y, _ = comet(t - 1.25 * v); R = random.Random(i); puff(c, x + 10 * math.sin(i * 3.1), y + 10 * math.cos(i * 2.3), 62 * (1 - v) ** .8 + 6, rgb('5FF6F0'), .30 * (1 - v)); (c.arc(x + R.uniform(-46, 46) * (1 - v * .4), y + R.uniform(-46, 46), R.uniform(2, 6), 0, 2 * math.pi), fillc(c, 'E0FFFC', .9 * (1 - v))) if i > 3 else None
            x, y, a_ = comet(t); vx, vy = -math.sin(a_) * 640, math.cos(a_ + .5) * 150; dinner(c, x, y, 330, t, 1 if vx > 0 else -1, 'happy', tilt=math.atan2(vy, abs(vx)) * (1 if vx > 0 else -1), glow_=.55, swim=1.6)
    vignette(c, .45)
def cyanlit(c, x, y, r, a): c.save(); c.arc(x, y, r * .97, 0, 2 * math.pi); c.clip(); g = cairo.LinearGradient(0, y + r, 0, y - r * .4); g.add_color_stop_rgba(0, .30, .95, .95, .62 * a); g.add_color_stop_rgba(1, .3, .95, .95, 0); c.set_source(g); c.paint(); c.restore()
def s_lookup(c, t, u, d):
    """Light from below, and then a light from somewhere else."""
    T1 = A('n3g', 2) - (t - u); k = ease((u - T1) / .5)
    with light_('glow', .66):
        with Look(c, CX, 540, 1.04 + .08 * u / d): sky3(c, 'glow', 660, t); w = Water('glow', 660, crest=1.3); w.draw(c, t, upto=7); bustv(c, 1000, 520, 220, t, mood='happy' if u < T1 else ('calm' if u < T1 + .7 else 'scared'), look=(lerp(.2, -1.2, k), lerp(1.2, -.1, k)), lit=.75); cyanlit(c, 1000, 520, 220, 1 - .6 * k); w.draw(c, t, start=9)
    vignette(c, .5)
def s_window3(c, t, u, d):
    """One window. On. Off. On."""
    e = eye(t); k = ease((u - 1.4) / (d - 1.6)); z = lerp(1.0, 2.5, k); wx, wy = 700 - .095 * 760, 0
    with Look(c, lerp(960, 632, k), lerp(540, 430, k), z, box=(-250, -40, W + 250, H)):
        w = sea3(c, t, 'glow', 540, [ship_on(3, 700, 760, t, .015, own=.03, rag=1, name=False, ring=False, win=e)], moon=(1500, 220, 60, .4))
        if e > .02: path_of_light(c, w, 632, t, .28, .8 * e, 'FFD66A', 46, 5)
    if u < 1.3: pass
    vignette(c, .52)
def s_whisper(c, t, u, d):
    """A strip of light over one eye."""
    e = eye(t); T1 = A('n3h', 5) - (t - u)
    with light_('glow', .40, .12):
        c.set_source_rgb(*Q('8A3A1E')); c.paint(); [line(c, [(960, -300), (xx, 1300)], 9, inkk(), .6) for xx in (-300, 420, 1500, 2300)]
        with Look(c, CX, 540, 1.04 + .10 * ease(u / d)): bustv(c, 960, 550, 260, t, hands=((-.80, 1.10), (.80, 1.10)), mood='scared' if u < T1 + .9 else 'shock', look=(-.6, -.1), lit=.42, shiver=.35); night(c, .50); c.save(); poly(c, [(770, -100), (930, -100), (1010, 1200), (830, 1200)]); c.clip(); c.set_source_rgba(*rgb('FFD66A'), .16 * e); c.paint(); AMB[0] = .95; bustv(c, 960, 550, 260, t, hands=((-.80, 1.10), (.80, 1.10)), mood='scared' if u < T1 + .9 else 'shock', look=(-.6, -.1), lit=.95, shiver=.35); c.set_source_rgba(*rgb('FFC94A'), .34 * e); c.paint(); c.restore()
        for k, q in ((-1, 770), (1, 1010)): pass
    vignette(c, .6)
def porthole(c, x, y, r, e, t, rot=0.0):
    """The window as an eye: something tall in front of the lamp is its pupil."""
    c.save(); c.translate(x, y); c.rotate(rot); c.arc(0, 0, r * 1.32, 0, 2 * math.pi); fsq(c, 'F2B63C', r * .10); [(c.arc(r * 1.16 * math.cos(i * math.pi / 4 + .4), r * 1.16 * math.sin(i * math.pi / 4 + .4), r * .055, 0, 2 * math.pi), fsq(c, 'C98A2E', r * .03)) for i in range(8)]; c.arc(0, 0, r, 0, 2 * math.pi); fill_stroke(c, mix(Q('101838'), rgb('FFD24A'), e), r * .10, inkk())
    if e > .02: c.save(); c.arc(0, 0, r * .96, 0, 2 * math.pi); c.clip(); glow(c, 0, 0, r * 1.2, rgb('FFF6C0'), .9 * e); c.new_path(); c.move_to(0, -r * .80); c.curve_to(r * .24, -r * .40, r * .24, r * .40, 0, r * .80); c.curve_to(-r * .24, r * .40, -r * .24, -r * .40, 0, -r * .80); c.close_path(); fillc(c, INK, .92 * e); oval(c, -r * .42, -r * .46, r * .16, r * .10, -.6); fillc(c, (1, 1, 1), .8 * e); c.restore(); glow(c, 0, 0, r * 3.4, rgb('FFD24A'), .40 * e)
    c.restore()
def s_eyeopen(c, t, u, d):
    k = ease(u / d); e = eye(t) if t < CS[4] - .36 else 0
    with light_('glow', .10, .10):
        c.set_source_rgb(*Q(HULLC)); c.paint(); c.rectangle(0, 0, W, 170); fillc(c, Q(MINT)); line(c, [(-20, 170), (1940, 170)], 16, inkk()); [line(c, [(-20, yy), (1940, yy)], 5, inkk(), .35) for yy in (860, 1010)]
        with Look(c, CX, 540, lerp(1.0, 1.22, k), .02 * math.sin(t * 1.1)): porthole(c, 960, 500, 260, e, t)
    vignette(c, .62)
f = lambda k, i, o=0.0: A(k, i) + o
SHOTS_B = [(CS[2], card2), (f('n2a', 2, -.06), s_nobodycame), (f('n2a', 10, -.10), s_onejob), (S0('n2b') - .10, s_company), (f('n2b', 14, -.10), s_dinner), (S0('n2c') - .12, s_sundown), (f('n2c', 9, -.12), s_ship), (S0('n2d') - .10, s_step4), (f('n2d', 14, -.10), s_thats), (f('n2d', 17, -.10), s_light), (S0('n2e') - .10, s_minute), (S0('n2f') - .12, s_sail), (f('n2f', 5, -.08), s_lamps), (f('n2f', 9, -.08), s_deck), (f('n2f', 13, -.08), s_wheel), (S0('n2g') - .12, s_coming), (f('n2g', 8, -.10), s_out), (S0('n2h') - .12, s_two), (S0('n2i') - .30, s_gone),
    (CS[3], card3), (f('n3a', 2, -.08), s_day3), (f('n3a', 15, -.10), s_hot), (f('n3a', 31, -.12), s_nightpump), (S0('n3b') - .12, s_safe), (f('n3b', 13, -.12), s_splat), (S0('n3c') - .15, s_puddle), (f('n3c', 16, -.12), s_salt), (S0('n3d') - .12, s_food), (f('n3d', 10, -.10), s_menu), (S0('n3e') - .12, s_play), (f('n3e', 14, -.12), s_spy), (S0('n3f') - .25, s_glow), (S0('n3g') - .12, s_lookup), (f('n3g', 8, -.10), s_window3), (S0('n3h') - .15, s_whisper), (S0('n3i') - .12, s_eyeopen)]
