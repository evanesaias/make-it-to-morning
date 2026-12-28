"""Long 7, shots of the nights two, three and four."""
from L7_base import *
from L7_a import three_, bed7, pearlnight, seabuoy, office7, lawsign7, quilt7

# ---------------- night two: a coffee stain that is a ship ----------------
def s_bored(c, t, u, d):
    """Half past two in the afternoon. His chin is on the rail."""
    sky7(c, 'grey', 560, t, ((500, 200, 700, 80, 3, 7), (1500, 320, 560, 66, 6, 5))); w = Sea7('grey', 560, 1.2, .25); w.draw(c, t, [buoy_on(4, 1450, 520, t, 0, bird=None, refl=False)]); fall = ease((u - .2) / .5); lk = math.sin(u * 1.5)
    with light_('grey'):
        rail7(c, t, 800, coil=True); y = 660 + 24 * fall + 5 * math.sin(t * 1.1); head(c, 700, y, 190, mood='tired', look=(lk, .2), halo=False, tilt=-.16 + .06 * lk, blink=1.0 if 1.7 < u < 1.95 else 0); [(c.arc(q, 800 + 5 * math.sin(t * 1.1), 46, 0, 2 * math.pi), fill_stroke(c, EMBER, 13)) for q in (486, 950)]
    if u > 1.0: [text(c, '.', 900 + 70 * i, 420, 150, PAPER, stroke=14) for i in range(3) if u > 1.0 + .35 * i]
def s_oldchart(c, t, u, d):
    k = ease(u / .55); z = lerp(.70, 1.55, ease((u - .7) / 1.1)); x, y = lerp(1440, 2330, ease((u - .6) / 1.1)), lerp(810, 190, ease((u - .6) / 1.1)); c.set_source_rgb(*rgb('8E6238')); c.paint(); [line(c, [(0, q), (W, q + 5)], 7, rgb('74502C')) for q in range(50, H, 140)]
    c.save(); w_ = W * .5 * k + 30; c.rectangle(960 - w_, 0, 2 * w_, H); c.clip(); chart7(c, t, x, y, z); c.restore()
    if k < .995:
        for s_ in (-1, 1): xx = 960 + s_ * w_; g = cairo.LinearGradient(xx - 46, 0, xx + 46, 0); [g.add_color_stop_rgb(q, *rgb(v)) for q, v in ((0, 'B8945A'), (.4, 'FFF4DC'), (1, 'A07C48'))]; c.rectangle(xx - 46, -10, 92, H + 20); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
        [(soft(c, 300 + 330 * i, 960 - 260 * u, 120, 50, rgb('E8D4A8'), .5 * (1 - k))) for i in range(5)]
def s_tiny(c, t, u, d):
    e = ease((u - .1) / 2.4); x, y, z = lerp(1500, SHIPP[0] + 14, e), lerp(700, SHIPP[1] - 4, e), .8 * (5.2 / .8) ** ease((u - .2) / (d - 1.2)); chart7(c, t, x, y, z)
def inkbase(c, t, a=1.0, y0=620, amp=1.0, storm=0.0, rows=7, seed=1):
    c.set_source_surface(once(('paper7', seed), W, H, lambda c: paper7(c, W, H, seed), False), 0, 0); c.paint()
def s_ink1(c, t, u, d):
    """The tiny ship on the chart grows, and the paper turns into a sea."""
    inkbase(c, t); k = ease((u - .2) / 1.6); a = ease((u - .5) / 1.0); s = lerp(260, 760, k); y = lerp(560, 706, k)
    if a > .01: c.push_group(); inksea7(c, t, 640, rows=2); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
    lightship7(c, 960, y + 8 * math.sin(t * 1.4) * k, s, t, .02 * math.sin(t * 1.1) * k, wash_=0.0, light=0)
    if a > .01: c.push_group(); inksea7(c, t, 740, rows=5); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
    stain7(c, 960, 520, 330 + 700 * k, 1 - k)
def ship_(c, t, wash_=1.0, light=1.0, crew=0, wave=1.0, s=760, x=960, y=706, chain=0.0, y0=640, amp=1.0, tilt=None, storm=0.0):
    inksea7(c, t, y0, amp, rows=2, storm=storm); lightship7(c, x, y + 9 * math.sin(t * 1.4) * amp, s, t, .02 * math.sin(t * 1.1) if tilt is None else tilt, wash_=wash_, light=light, crew=crew, wave=wave, chain=chain); inksea7(c, t, y0 + 100, amp, rows=5, storm=storm)
def s_ink2(c, t, u, d):
    inkbase(c, t); q = clamp((t - A('n2b', 13) + .05) / .45); n = clamp((t - A('n2b', 21)) / .85) * 10
    with Cam(c, lin(u, d, 1.0, 1.06), 960, 560): ship_(c, t, wash_=q, light=ease((t - A('n2b', 16)) / .2), crew=int(n + .001))
def s_ink3(c, t, u, d):
    """Everybody goes somewhere. She does not."""
    inkbase(c, t); v = u * 1.0; day = (u * .62) % 1; sx = -200 + 2300 * day; sy = 330 - 230 * math.sin(math.pi * day); nd = int(u * .62) % 2
    if nd == 0: c.arc(sx, sy, 56, 0, 2 * math.pi); fillc(c, mix(CPAP, SUN, .7)); c.arc(sx, sy, 56, 0, 2 * math.pi); c.set_source_rgb(*INKB); c.set_line_width(7); c.stroke(); [ink7(c, [(sx + math.cos(q) * 76, sy + math.sin(q) * 76), (sx + math.cos(q) * 104, sy + math.sin(q) * 104)], 7, INKB, t, seed=j) for j, q in enumerate([math.pi * z / 5 for z in range(10)])]
    else: c.new_path(); c.arc(sx, sy, 56, -1.9, 1.9); c.arc_negative(sx + 24, sy, 50, 1.55, -1.55); c.close_path(); fillc(c, 'FFF6E0'); c.new_path(); c.arc(sx, sy, 56, -1.9, 1.9); c.arc_negative(sx + 24, sy, 50, 1.55, -1.55); c.close_path(); c.set_source_rgb(*INKB); c.set_line_width(7); c.stroke()
    for i, (k, f, v_, x0, s_) in enumerate(((0, 1, 620, -300, 330), (1, -1, 520, 2250, 380), (2, 1, 760, -1250, 230), (0, -1, 640, 3300, 330), (1, 1, 560, -1900, 360))): inkship7(c, x0 + f * v_ * u, 636, s_, t, k, f)
    inksea7(c, t, 640, rows=2); lightship7(c, 960, 706 + 9 * math.sin(t * 1.4), 740, t, .015 * math.sin(t * 1.1), light=.9, crew=0, chain=.8); inksea7(c, t, 740, rows=5)
    n = int(u * 1.24) + 1; [(rr(c, 1500, 92, 260, 230, 16), fill_stroke(c, PAPER, 11), rr(c, 1500, 92, 260, 66, 16), fill_stroke(c, INKR, 11), text(c, 'DAY', 1630, 140, 44, PAPER), text(c, str((1, 40, 365, 1200, 5000, 9999, 9999, 9999)[min(7, int(u * 1.5))]), 1630, 268, 88, INK))]
def s_ink4(c, t, u, d):
    """A storm, and everybody runs for the harbor."""
    inkbase(c, t); wash(c, INKB, .34); R = random.Random(2)
    for i in range(5): x = (300 + 420 * i - 90 * u) % 2300 - 200; soft(c, x, 130 + 40 * (i % 2), 330, 90, INKB, .55)
    if .9 < u < 1.05 or 1.12 < u < 1.2: ink7(c, [(1500, 120), (1450, 260), (1520, 280), (1440, 470)], 13, rgb('FFF6D8'), t)
    [line(c, [(q, w), (q - 26, w + 70)], 4, INKB, .5) for _ in range(70) for q in (R.uniform(0, W + 100),) for w in ((R.uniform(0, H) + t * 1700) % (H + 100) - 80,)]
    inksea7(c, t, 600, 1.5, rows=2, storm=1.0)
    for i, (k, x0, s_, v_) in enumerate(((0, 1500, 330, 470), (1, 2050, 380, 520), (2, 2500, 240, 640), (0, 2950, 320, 560))): x = x0 - v_ * u; inkship7(c, x, 640 + 26 * math.sin(t * 3 + i * 2), s_, t, k, -1, .16 * math.sin(t * 3 + i * 2))
    inksea7(c, t, 690, 1.6, rows=5, storm=1.0)
def s_ink5(c, t, u, d):
    """She stays, with her light on. The others see it and come home."""
    inkbase(c, t); wash(c, INKB, .30); k = ease((t - A('n2c', 15) + .1) / 1.3); R = random.Random(2); dx = lerp(0, 330, k); z = lerp(1.0, .84, k); [line(c, [(q, w), (q - 26, w + 70)], 4, INKB, .5) for _ in range(60) for q in (R.uniform(0, W + 100),) for w in ((R.uniform(0, H) + t * 1700) % (H + 100) - 80,)]; X, Y = 960 + dx, 690
    if k > .01:
        c.push_group(); poly(c, [(-60, 690), (-60, 330), (180, 300), (380, 420), (470, 690)]); fillc(c, 'E3C68C'); ink7(c, [(-60, 330), (180, 300), (380, 420), (470, 690)], 9, INKB, t)
        for i, (hx, hy, q) in enumerate(((60, 460, 1.0), (180, 430, .9), (290, 510, 1.0), (120, 580, 1.1), (250, 610, .9), (370, 630, .8))): c.rectangle(hx - 38 * q, hy - 30 * q, 76 * q, 56 * q); fillc(c, 'FFF6E0'); ink7(c, [(hx - 38 * q, hy + 26 * q), (hx - 38 * q, hy - 30 * q), (hx, hy - 74 * q), (hx + 38 * q, hy - 30 * q), (hx + 38 * q, hy + 26 * q)], 7, INKB, t, seed=i); on = clamp((t - A('n2c', 16) - .18 * i) / .2); c.rectangle(hx - 11, hy - 16, 22, 24); fillc(c, mix(rgb('8A7A66'), SUN, on)); (glow(c, hx, hy - 4, 70, SUN, .7 * on) if on > .05 else None)
        g = c.pop_group(); c.set_source(g); c.paint_with_alpha(k)
    inksea7(c, t, 600, 1.5, rows=2, storm=1.0); gx, gy = X - .24 * 740 * z, Y - .67 * 740 * z; g = cairo.LinearGradient(gx, 0, 200, 0); g.add_color_stop_rgba(0, *SUN, .55); g.add_color_stop_rgba(1, *SUN, 0); poly(c, [(gx, gy - 8), (120, gy - 150), (120, gy + 250), (gx, gy + 8)]); c.set_source(g); c.fill()
    lightship7(c, X, Y + 22 * math.sin(t * 2.6), 740 * z, t, .09 * math.sin(t * 2.6 + .8), light=1.0, chain=0)
    if k > .01: [inkship7(c, 700 - 130 * i - 90 * (u - 1.6), 652 + 20 * math.sin(t * 2.4 + i), 190 - 20 * i, t, (0, 1, 2)[i], -1, .08 * math.sin(t * 2.4 + i), k) for i in range(3)]
    inksea7(c, t, 690, 1.6, rows=5, storm=1.0)
def case7(c):
    """What he brings home from work."""
    c.save(); c.translate(.1, 1.1); rr(c, -1.0, -.55, 2.0, 1.35, .2); fill_stroke(c, rgb('8A5230'), .22); c.new_path(); c.arc(0, -.55, .35, math.pi, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(.24); c.stroke(); rr(c, -.18, -.08, .36, .3, .06); fill_stroke(c, SUN, .12); c.restore()
def s_sundown(c, t, u, d):
    a = A('n2d', 8) + .35; v = (t - a + 1.7) / 1.7; hz = 600; sky7(c, 'eve', hz, t, ((1200, 200, 700, 74, 4, -5),)); sun3(c, 1560, hz - 40 + 60 * clamp(u / 4), 74); w = Sea7('eve', hz, 1.2, .25); bx, s = 1010, 700
    land_ = v >= 1; bob = .0 if not land_ else .16 * math.exp(-(t - a) * 4) * math.sin((t - a) * 18)
    w.draw(c, t, [buoy_on(4, bx, s, t, fl(t) * .8, bird=(lambda c: corm7(c, 0, -.935, .40, t, mood='tired', face=1, wet=1, prop=case7, look=0)) if land_ else None, lean=bob * .5), boat_on(5, 330, 760, t, him=dict(x=-.10, s=.38, mood='calm' if t < A('n2d', 10) else 'cross', look=(1, -.6), hands=((-.15, .19), (.13, -.02 if t > A('n2d', 10) else .19))), face=1, dy=20)])
    if 0 < v < 1: q = ease(v); y = w.at(4, bx, t) + s * .02 - s * .935; x0, y0 = lerp(2150, bx + 24, q), lerp(90, y - 50, q) - 60 * math.sin(math.pi * v) + 26 * math.sin(t * 5); light_('eve').__enter__(); corm7(c, x0, y0, 280, t, face=-1, pose='fly', prop=case7); AMB[:] = [1.0, rgb('4A2A5E'), .16]
    k = pop(t, A('n2d', 12)); label7(c, '1 HOUR LATE', 1400, 330, 66, k, INK, PAPER, .04) if k > .02 else None
def s_comeson(c, t, u, d):
    """He looks to the front. It is on his left."""
    on = ease((t - A('n2d', 18) + .05) / .25); turn = ease((t - A('n2d', 19) + .15) / .35); hz = 566; sky7(c, 'two', hz, t, ((420, 200, 560, 64, 3, 6),)); w = Sea7('two', hz, .9, .2); lx = 1290; an = beam(t, A('n2d', 21) + .2)
    if on > .01:
        with light_('two'): light7(c, lx, hz + 6, 230, t, on)
        beam7(c, *lamp_of(lx, hz + 6, 230), an, 1900, .12, .5 * on)
    def who(c): c.save(); c.translate(-.20, -.10); c.scale(.0026, .0026); quilt7(c, t, 'calm' if turn < .4 else 'shock', (lerp(1, .15, turn), -.1), bl(t)); c.restore()
    def rop(c, w): a = bp7(760, w.at(5, 760, t) + 45, 900, w.tilt(5, 760, t) * .5, 1, *CLEAT_A); tie(c, (300 + 118, w.at(5, 300, t) - 50), a, 26, 11)
    w.draw(c, t, [buoy_on(5, 300, 560, t, bird=on_top(t, mood='tired')), boat_on(5, 760, 900, t, who=who, win=.4), (5, rop)])
    if turn < .5 and u > .2: k = pop(u, .3) * (1 - 2 * turn); label7(c, '?', 1690, 470, 90, max(0, k))
def s_topturn(c, t, u, d):
    """From above: the boat goes round and round on its rope. The compass does not care."""
    seatop7(c, t, 'two', drift=(4, 2)); bx, by = 640, 640; an = -2.75 + .46 * u; L_ = 400
    with light_('two', .85): x, y = bx + math.cos(an) * L_, by + math.sin(an) * L_; nx, ny = bx + math.cos(an) * 212, by + math.sin(an) * 212; rope(c, sagline((bx + math.cos(an) * 80, by + math.sin(an) * 80), (nx, ny), 0), 13, 'F2C27A'); top7(c, x, y, 380, an - math.pi / 2, t); buoytop7(c, bx, by, 176, fl(t))
    k = pop(t, A('n2e', 11) - .5, .3); compass7(c, 1480, 480, 240 * max(.02, k), 270, t, 0, far=.93) if k > .02 else None; redlight(c, bx, by, fl(t), 900, .03)
def s_west(c, t, u, d):
    c.set_source_rgb(*rgb('8E6238')); c.paint(); [line(c, [(0, q), (W, q + 5)], 7, rgb('74502C')) for q in range(50, H, 140)]; glow(c, 1500, 200, 900, SUN, .35); g = ease((t - A('n2e', 20) + .1) / .3)
    with Cam(c, lin(u, d, 1.0, 1.05), 960, 510): compass7(c, 960, 520, 325, 270, t, .20 * math.exp(-u * 1.8) * math.sin(u * 8), far=.93, ghost=(0, g))
    label7(c, 'TONIGHT', 340, 300, 60, pop(t, A('n2e', 19) - .05), INK, SUN); label7(c, 'LAST NIGHT', 1330, 130, 60, pop(t, A('n2e', 21)), PAPER)
    redlight(c, 300, 0, fl(t), 1500, .06)
def suspect(c, i, x, y, s, t, k=1.0, out=0.0, rot=0.0):
    """One of the three on the wall: YOU, THE BUOY, THE LIGHTHOUSE."""
    if k < .02: return
    with Cam(c, k, x, y, rot=rot):
        rr(c, x - 215 * s, y - 270 * s, 430 * s, 540 * s, 14); fill_stroke(c, PAPER, 11); c.save(); c.rectangle(x - 185 * s, y - 240 * s, 370 * s, 380 * s); c.clip(); c.set_source_rgb(*rgb(('5AA88C', '4F7FC0', '3A3A78')[i])); c.paint()
        if i == 0: bustv(c, x, y - 60 * s, 105 * s, t, mood='calm')
        elif i == 1: buoy7(c, x, y + 110 * s, 300 * s, 0)
        else: light7(c, x + 6 * s, y + 130 * s, 320 * s, 0, .6, house=False)
        c.restore(); c.rectangle(x - 185 * s, y - 240 * s, 370 * s, 380 * s); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); text(c, ('YOU', 'THE BUOY', 'LIGHTHOUSE')[i], x, y + 222 * s, 66 * s, INK); c.arc(x, y - 268 * s, 17 * s, 0, 2 * math.pi); fill_stroke(c, RED, 7)
        if out > .01: q = 170 * s * out_back(out, 2); [line(c, [(x - q, y - 50 * s - q * z), (x + q, y - 50 * s + q * z)], w, col) for w, col in ((44 * s, INK), (26 * s, RED)) for z in (1, -1)]
def s_three3(c, t, u, d):
    c.set_source_rgb(*rgb('D9C08E')); c.paint(); [line(c, [(q, 0), (q, H)], 5, rgb('C4A468')) for q in range(20, W, 118)]; P = ((400, 470, -.04), (960, 440, .03), (1520, 470, -.02)); [line(c, [P[i][:2], P[i + 1][:2]], 7, RED) for i in (0, 1)] if False else None
    for i, (x, y, r) in enumerate(P): suspect(c, i, x, y, 1.18, t, pop(u, .05 + .12 * i, .25), clamp((t - (Z('n2f', 6) - .28, Z('n2f', 16) - .30, 1e9)[i]) / .16), r)
    glow(c, 1700, 60, 900, SUN, .30); redlight(c, 100, 0, fl(t), 1500, .05)
STEPS7 = []      # (when, x): every step of the lighthouse, for picture and sound
def _steps():
    t0 = A('n2f', 17) + .22; x = 1640
    while x > 470: STEPS7.append((t0, x)); t0 += .34 if len(STEPS7) != 7 else 1.05; x -= 118
_steps()
def walk7(t, T=STEPS7, w=.30):
    """Position, how far the legs are out, and the phase of the step."""
    x, legs, ph = T[0][1], 0.0, 0.0
    for i, (a, q) in enumerate(T):
        if t >= a: v = ease((t - a) / w); x = lerp(q, q - 118, v); ph = math.pi * (i + v); legs = 1.0 if v < 1 or (i + 1 < len(T) and T[i + 1][0] - a < .6) else 1 - ease((t - a - w) / .12)
    legs = max(legs, ease((t - T[0][0] + .35) / .3) if t < T[0][0] else 0); 
    if t > T[6][0] + .5 and t < T[7][0]: legs = max(legs * 0, ease((t - T[7][0] + .28) / .25))
    return x, legs, ph
def s_tiptoe(c, t, u, d):
    """The only suspect that is left."""
    hz = 700; sky7(c, 'two', hz, t, ((300, 180, 560, 66, 3, 5), (1500, 260, 480, 56, 5, 4))); w = Sea7('two', hz, .7, .2); x, legs, ph = walk7(t); fz = STEPS7[6][0] + .42 < t < STEPS7[7][0] - .1
    with light_('two', .85): light7(c, x, hz + 40, 540, t, .25 if fz else .55, legs=legs, step=ph, house=False, rock=False, lean=-.035 * legs)
    def him(c, w):
        with light_('two'):
            y, a = float7(w, 4, 1530, t); stay7(c, 1530, y + 30, 520, t, a, who=lambda c: herov(c, -.17, -.105, .40, lit=.75, facing=1, mood='calm' if not fz else 'cross', look=(1, 0) if not fz else (-1, -.5)), win=.3)
    w.draw(c, t, [(4, him)]); [ripples(c, q, hz + 44, t - a, 90, 2, .22, .8 * max(0, 1 - (t - a) / 1.0), 1.2, rgb('CFC8FF')) for a, q in STEPS7 if 0 < t - a < 1.0]
    redlight(c, 1900, 900, fl(t), 900, .04)

# ---------------- night three: you are going to catch it ----------------
def s_catch(c, t, u, d):
    """Two matches keep his eyes open."""
    sky7(c, 'three', 600, t, ((1500, 220, 620, 70, 4, 9),)); Sea7('three', 600, 1.6, .5, foam=.3).draw(c, t); k = 1 + .02 * math.sin(t * 9)
    with light_('three'):
        bustv(c, 960, 430, 235 * k, t, mood='scared', look=(1, 0), shiver=.5); rail7(c, t, 900)
        for q in (-1, 1): x = 960 + q * 235 * .36 + 24; line(c, [(x, 360), (x, 520)], 13, INK); line(c, [(x, 364), (x, 516)], 6, rgb('E8C890')); c.arc(x, 356, 10, 0, 2 * math.pi); fill_stroke(c, RED, 5)
    redlight(c, 1900, 300, fl(t), 1500, .05)
def s_stare(c, t, u, d):
    """An hour in two seconds."""
    hz = 560; T_ = t + 26 * u; sky7(c, 'three', hz, t, tuple((x - 380 * u, y, w_, h, s_, 0) for x, y, w_, h, s_ in ((500, 190, 620, 70, 3), (1300, 280, 520, 60, 5), (2000, 170, 700, 76, 7), (2700, 260, 560, 60, 8)))); w = Sea7('three', hz, 1.5, .5, foam=.3)
    with light_('three'): light7(c, 1270, hz + 6, 330, t, 1)
    beam7(c, *lamp_of(1270, hz + 6, 330), beam(T_ * 2), 1900, .12, .45); w.draw(c, t)
    with light_('three'): backv(c, 560, 500, 190, t); rail7(c, t, 930)
AWAY, BACK = A('n3b', 8) + .25, A('n3b', 11) + .30
def sneak(t):
    """While he looks away it takes three steps."""
    v = clamp((t - AWAY - .15) / (BACK - AWAY - .35)); return 1240 + 330 * v, (1.0 if 0 < v < 1 else 0.0) * min(1, v * 8, (1 - v) * 8), v * 3 * math.pi
def s_away(c, t, u, d):
    hz = 600; sky7(c, 'three', hz, t, ((500, 190, 620, 70, 3, 8),)); w = Sea7('three', hz, 1.4, .5, foam=.3); x, legs, ph = sneak(t); lk = lerp(1, -1, ease((t - AWAY) / .16)); lk = lerp(lk, 1, ease((t - BACK) / .10))
    with light_('three'): light7(c, x, hz + 26, 430, t, .8 if legs < .1 else .3, legs=legs, step=ph, house=False, rock=False)
    w.draw(c, t)
    with light_('three'): bustv(c, 520, 470, 200, t, mood='cross', look=(lk, -.1), tilt=.10 * lk); rail7(c, t, 900)
    if t > BACK: v = (t - BACK) / .25; text(c, '!', 800, 330, 190 * max(.02, out_back(v, 2)) * (1 if v < 3 else 1), EMBER, stroke=18)
def s_still(c, t, u, d):
    """Close: a lighthouse that has never done anything in its life. One shoe is still out."""
    hz = 830; sky7(c, 'three', hz, t, ((400, 220, 620, 74, 3, 8), (1650, 330, 520, 60, 6, 6))); w = Sea7('three', hz, 1.0, .4, foam=.2); z = lin(u, d, 1.0, 1.10); sh = 1 - ease((u - 1.5) / .35)
    with Cam(c, z, 960, 620):
        w.draw(c, t, upto=2); q = .004 * math.sin(t * 31) * (u > 2.0)
        with light_('three', .8):
            if sh > .02: c.save(); c.translate(960 + 82 + 46 * sh, 880); c.new_path(); c.move_to(-42, -30); c.curve_to(0, -44, 30, -26, 78, -16); c.curve_to(98, 0, 92, 22, 66, 22); c.line_to(-42, 22); c.close_path(); fsq(c, '6A3E2E', 10); c.restore()
            light7(c, 960, 900, 760, t, .8, legs=0, house=False, rock=False, lean=q)
        w.draw(c, t, start=2, upto=3) if False else None
        with light_('three', .8): c.new_path(); c.move_to(240, 1120); c.curve_to(420, 980, 640, 900, 800, 896); c.curve_to(920, 884, 1040, 888, 1130, 898); c.curve_to(1330, 920, 1560, 1000, 1720, 1120); c.close_path(); fsq(c, '4A5068', 11); c.new_path(); c.move_to(700, 912); c.curve_to(840, 884, 1080, 884, 1230, 914); c.curve_to(1080, 934, 840, 934, 700, 912); c.close_path(); fillc(c, Q('4E7A5A')); light7(c, 960, 900, 760, t, .8, legs=0, house=False, rock=False, lean=q)
    beam7(c, 960, 900 - 760 * .865 * z + 20, beam(t, t - u + 3.2), 1900, .10, .35)
def s_eyes(c, t, u, d):
    k = ease((u - .55) / .7); sky7(c, 'three', 600, t); Sea7('three', 600, 1.3, .5).draw(c, t)
    with light_('three'): bustv(c, 960, 480, 330, t, mood='tired', look=(1, 0), blink=1.0 if k > .75 else 0); rail7(c, t, 960)
    y = lerp(-20, 560, k); c.rectangle(0, 0, W, y); c.rectangle(0, H - y, W, y + 40); fillc(c, (.01, .02, .03), 1.0)
def s_behind(c, t, u, d):
    """The light comes over his shoulder."""
    hz = 640; k = ease(u / .16); sky7(c, 'three', hz, t); w = Sea7('three', hz, 1.3, .5, foam=.2)
    with light_('three', .7): light7(c, 1330, hz + 60, 640, t, 1.0, house=False, rock=True)
    lx, ly = lamp_of(1330, hz + 60, 640); w.draw(c, t); glow(c, lx, ly, 900, rgb('FFF0C0'), .55 * k); beam7(c, lx, ly, math.pi / 2 + .9, 1900, .22, .65)
    with light_('three', .45): bustv(c, 640, 480, 260, t, mood='shock', look=(-.1 if u < 1.0 else 1, -.05), blink=0 if u > .22 else 1); rail7(c, t, 930)
    c.save(); c.set_operator(cairo.OPERATOR_SCREEN); g = cairo.RadialGradient(lx, ly, 60, lx, ly, 1250); g.add_color_stop_rgba(0, 1, .92, .65, .55 * k); g.add_color_stop_rgba(1, .8, .7, .4, 0); c.set_source(g); c.paint(); c.restore()
def s_midnight(c, t, u, d):
    """He lands, he is wet, and he checks the number of the house."""
    a = t - u + .95; hz = 690; sky7(c, 'three', hz, t, ((420, 200, 620, 70, 3, 9),)); w = Sea7('three', hz, 1.6, .55, foam=.45); bx, s = 1150, 600; v = t - a; ck = ease((v - .7) / .3) * (1 - ease((v - 2.3) / .3)); wob = .22 * math.exp(-max(0, v) * 3) * math.sin(max(0, v) * 14)
    def bird(c):
        if v < 0: return
        c.save(); c.translate(0, -.935); c.rotate(wob + .62 * ck); corm7(c, 0, 0, .46, t, mood='tired', wet=1, face=1, blink=1.0 if 1.4 < v < 1.55 else 0, look=1 if v > 2.7 else 0); c.restore()
    w.draw(c, t, [buoy_on(4, bx, s, t, bird=bird, lean=wob * .3)])
    if v < 0: q = 1 + v / .95; y = w.at(4, bx, t) - s * .93; light_('three').__enter__(); corm7(c, lerp(420, bx - 20, q), lerp(330, y - 40, q) + 70 * math.sin(q * 11), 300, t, pose='fly', tilt=.35 * math.sin(q * 13), mood='tired'); AMB[:] = [1.0, rgb('4A2A5E'), .16]
    with light_('three'): bustv(c, 330, 560, 170, t, mood='calm' if v < 1 else 'sad', look=(1, -.7), blink=bl(t)); rail7(c, t, 940, coil=False)
    redlight(c, bx, 200, fl(t), 1300, .06)
def tipped(t, a): v = t - a; return 1.72 * ease(v / 1.15) + .10 * math.sin(max(0, v - 1.1) * 2.4) * (v > 1.1)
TIP = A('n3e', 10) - .35
def s_tip(c, t, u, d):
    hz = 520; k = ease((t - TIP + .9) / 1.6); sky7(c, 'dawn', hz, t, ((520, 190, 760, 84, 3, 10), (1500, 300, 620, 70, 5, 12))); w = Sea7('dawn', hz, 2.5, .75, foam=.7); bx, s = 1240, 640; lean = tipped(t, TIP); lift = 130 * k
    def bird(c):
        v = t - TIP
        if v < .25: corm7(c, 0, -.935, .42, t, mood='shock' if v > -.2 else 'cross', wet=1, look=1 if v > -.2 else 0)
    def ch(c, w):
        y, a = float7(w, 4, bx, t, .9)
        with light_('dawn'): buoy7(c, bx, y - lift + 20, s, t, a + lean, fl(t) * .7, bird=bird, sub=ease((lean - .3) / .4), chainlen=.24)
    w.draw(c, t, [(4, ch), boat_on(5, 420, 760, t, him=dict(x=-.10, s=.40, mood='scared' if t < TIP + .6 else 'shock', look=(1, -.2)), dy=-20)])
    if t - TIP > .1: v = t - TIP - .1; light_('dawn').__enter__(); corm7(c, bx - 120 + 210 * v, 260 - 160 * v + 20 * math.sin(v * 8), 300, t, pose='fly', mood='shock') if v < 4 else None; AMB[:] = [1.0, rgb('4A2A5E'), .16]
def s_chain(c, t, u, d):
    """The bottom of the buoy, the ring, three links and the one that broke."""
    sky7(c, 'dawn', 900, t, ((1500, 260, 760, 84, 3, 10),)); sw = .16 * math.sin(t * 1.9)
    with light_('dawn'):
        c.save(); c.translate(560, 450); c.rotate(-.42); c.scale(1450, 1450); f7 = lambda q, k=1.0: fsq(c, q, .0125 * k); c.new_path(); c.move_to(-.6, -.42); c.line_to(.02, -.30); c.curve_to(.05, -.12, .05, .12, .02, .30); c.line_to(-.6, .42); c.close_path(); f7(RED); [oval(c, -.03 + .005 * math.sin(i * 3), -.26 + .05 * i, .016, .030) or fillc(c, Q('3E7A5A')) for i in range(11)]; c.new_path(); c.move_to(.03, -.17); c.line_to(.30, -.065); c.line_to(.30, .065); c.line_to(.03, .17); c.close_path(); f7(RED_D); [line(c, [(.09 + .07 * j, -.13 + .027 * j), (.09 + .07 * j, .13 - .027 * j)], .008, Q('7A1A26')) for j in range(3)]; rr(c, .29, -.085, .08, .17, .02); f7('4A5272'); c.arc(.40, 0, .030, 0, 2 * math.pi); c.set_source_rgb(*inkk()); c.set_line_width(.034); c.stroke_preserve(); c.set_source_rgb(*Q('8D99BE')); c.set_line_width(.015); c.stroke(); c.restore()
        ax, ay = 560 + 1450 * .415 * math.cos(-.42), 450 + 1450 * .415 * math.sin(-.42); L_ = 330; chain7(c, [(ax, ay), (ax + L_ * .5 * math.sin(sw * .7), ay + L_ * .5), (ax + L_ * math.sin(sw), ay + L_)], 34, True)
        [(oval(c, ax + L_ * math.sin(sw), ay + L_ + 40 + 380 * v * v, 7, 13), fillc(c, Q('DFF4FF'), 1 - v)) for i in range(3) for v in (((t * .9 + i / 3) % 1),)]
        head(c, 330, 880 + 6 * math.sin(t * 1.4), 170, mood='shock', look=(1, -.9), halo=False)
    k = pop(t, A('n3e', 24) - .1); q = ax + 150
    if k > .02: [line(c, [(q, ay - 10), (q, ay + L_ * k + 24)], w_, col) for w_, col in ((22, INK), (10, SUN))]; [line(c, [(q - 28, yy), (q + 28, yy)], w_, col) for yy in (ay - 10, ay + L_ * k + 24) for w_, col in ((22, INK), (10, SUN))]; label7(c, '3 FEET', q + 230, ay + 170, 92, k, SUN)
def s_abyss(c, t, u, d):
    """What is under them: nothing, and more nothing. The camera backs away."""
    k = ease((u - .3) / (d - .9)); z = 3.0 * (1 / 3.0) ** k; top = lerp(330, 190, k); under7(c, t, 'day', top, .8, 60, h=lerp(2600, H, k)); P = surf7(c, t, top, 'dawn', hz=top - 6, amp=lerp(20, 8, k))
    c.save(); c.translate(960, top); c.scale(z, z)
    with light_('dawn'): stay7(c, -150, 12 + 4 * math.sin(t * 1.3), 230, t, .05 * math.sin(t * 1.2)); buoy7(c, 70, 8 + 5 * math.sin(t * 1.3 + 1), 150, t, .14 * math.sin(t * 1.1), 0, sub=1.0, chainlen=.24, bird=lambda c: corm7(c, 0, -.935, .42, t, mood='cross')); rope(c, sagline((-38, -62), (40, -4), 8), 3.4, 'F2C27A')
    c.restore(); line(c, P, lerp(11, 6, k), rgb('FFFBE6'), .85)
def s_never2(c, t, u, d):
    """It stands where it has always stood."""
    hz = 640; sky7(c, 'dawn', hz, t, ((420, 200, 700, 80, 3, 5), (1560, 320, 560, 64, 5, 4))); w = Sea7('dawn', hz, .9, .3, foam=.2)
    with Cam(c, lin(u, d, 1.0, 1.05), 960, 560):
        sky7(c, 'dawn', hz, t, ((420, 200, 700, 80, 3, 5), (1560, 320, 560, 64, 5, 4)))
        w.draw(c, t, upto=2)
        with light_('dawn'): light7(c, 1000, hz + 62, 520, t, 0.0)
        w.draw(c, t, start=3)
def s_youdid(c, t, u, d):
    """All three of them look at us."""
    hz = 600; z = lin(u, d, 1.0, 1.05)
    with Cam(c, z, 960, 520):
        sky7(c, 'dawn', hz, t, ((1500, 220, 760, 84, 3, 8),)); w = Sea7('dawn', hz, 1.9, .6, foam=.5); w.draw(c, t, upto=6)
        with light_('dawn'):
            y = 900 + 14 * math.sin(t * 1.2); buoy7(c, 1230, y + 60, 700, t, .05 * math.sin(t * 1.1), 0, bird=lambda c: corm7(c, 0, -.935, .34, t, mood='shock', look=1, blink=bl(t, 2)))
            bustv(c, 640, 470 + 10 * math.sin(t * 1.2 + .6), 190, t, mood='shock', look=(0, 0), blink=bl(t, .7), tilt=.05 * math.sin(t * 1.2)); rail7(c, t, 900, tilt=.02 * math.sin(t * 1.2))
def rulebook(c, t, u, rows, hi=None):
    """A page of the law with three lines."""
    c.set_source_rgb(*rgb('5B6BA8')); c.paint(); glow(c, 960, 480, 1100, rgb('8FA0D8'), .6)
    with Cam(c, 1.0, 960, 480, rot=-.012):
        rr(c, 270, 60, 1400, 830, 14); fill_stroke(c, rgb('C9B78E'), 12); rr(c, 250, 44, 1400, 830, 14); fill_stroke(c, PAPER, 12); text(c, 'RULES FOR BUOYS', 950, 146, 76, INK); text(c, '33 CFR 62.23', 1510, 146, 40, rgb('8A7A66')) if False else None; line(c, [(330, 184), (1570, 184)], 7, INK)
        for i, (k, ok, words) in enumerate(rows):
            if k < .02: continue
            y = 306 + 215 * i; c.save(); c.translate(500, y); c.scale(k, k); rr(c, -150, -92, 300, 184, 24); fill_stroke(c, rgb(('4F7FC0', '3A3A78', '2A7088')[i]), 9); c.save(); rr(c, -146, -88, 292, 176, 22); c.clip()
            if i == 0: buoy7(c, 0, 86, 172, 0)
            elif i == 1: light7(c, -56, 84, 156, 0, 1.0, house=False, rock=False); compass7(c, 70, 0, 54, 45, 0, 0, lost=.985, lw=4)
            else: line(c, [(0, -90), (0, 0)], 6, rgb('F2C27A')); anchor7(c, 0, -4, 70); [line(c, [(80, -70 + 36 * j), (104, -70 + 36 * j)], 5, PAPER) for j in range(5)]
            c.restore(); c.restore(); [text(c, w, 700, y + (18 if len(words) == 1 else -18 + 62 * j), 54, INK, align='l') for j, w in enumerate(words)]
            (cross7 if not ok else check7)(c, 1510, y, 62 * k)
def cross7(c, x, y, s): [line(c, [(x - s * .7, y - s * .7 * z), (x + s * .7, y + s * .7 * z)], w, col) for w, col in ((s * .62, INK), (s * .36, RED)) for z in (1, -1)] if s > 1 else None
def check7(c, x, y, s): [line(c, [(x - s * .75, y), (x - s * .15, y + s * .6), (x + s * .85, y - s * .7)], w, col) for w, col in ((s * .62, INK), (s * .36, rgb('39C46D')))] if s > 1 else None
def s_rule(c, t, u, d):
    k = pop(t, A('n3h', 9) - .1); rulebook(c, t, u, [(k, False, ('NEVER TRUST A BUOY ALONE', 'TO TELL YOU WHERE YOU ARE')), (pop(t, A('n3h', 20) - .1), True, ('LOOK WHERE THE', 'LIGHTHOUSE IS')), (pop(t, A('n3h', 26) - .05), True, ('MEASURE HOW DEEP', 'THE WATER IS'))])
def s_rule2(c, t, u, d):
    k1, k2 = pop(t, A('n3h', 20) - .1), pop(t, A('n3h', 26) - .05)
    with Cam(c, lin(u, d, 1.22, 1.30), 960, 760): rulebook(c, t, u, [(1, False, ('NEVER TRUST A BUOY ALONE', 'TO TELL YOU WHERE YOU ARE')), (k1, True, ('LOOK WHERE THE', 'LIGHTHOUSE IS')), (k2, True, ('MEASURE HOW DEEP', 'THE WATER IS'))])
def s_both(c, t, u, d):
    """The same water, drawn to the same scale: 20 feet there, more than 150 here."""
    y0, ft = 170, 5.15; under7(c, t, 'night', y0, .5, 50); P = surf7(c, t, y0, 'one', hz=y0 - 6, amp=6); line(c, P, 7, rgb('B8E4F0'), .85); k1, k2 = pop(t, A('n3h', 37) - .1, .3), clamp((t - A('n3h', 46)) / 1.3)
    with light_('one', .9):
        yb = y0 + 20 * ft; c.new_path(); c.move_to(-20, yb); [c.line_to(q, yb + 5 * math.sin(q / 40)) for q in range(-20, 860, 20)]; c.curve_to(900, yb + 40, 900, 700, 930, H + 20); c.line_to(-20, H + 20); c.close_path(); fsq(c, '4A4658', 10); [tooth7(c, 150 + 118 * i, yb + 12, 92, 76 + 14 * (i % 3), t=t, seed=i, barn=.3, lw=6) for i in range(6)]
        buoy7(c, 470, y0 + 4, 116, t, .04 * math.sin(t), 0); line(c, [(960, 0), (960, H)], 12, INK); line(c, [(960, 0), (960, H)], 4, PAPER)
        stay7(c, 1330, y0 + 8, 300, t, .03 * math.sin(t * 1.1)); dep = 150 * ease(k2); ay = y0 + dep * ft; rope(c, [(1478, y0 - 92), (1482, ay)], 6, 'F2C27A') if dep > 1 else None; anchor7(c, 1482, ay, 84, .04 * math.sin(t * 1.3)) if dep > 1 else None
    if k1 > .02: label7(c, 'BUOY SIX: 20 FEET', 470, 440, 62, k1, SUN)
    if k2 > .05: label7(c, f'YOU: {int(round(150 * ease(k2) / 5)) * 5} FEET' + ('...' if k2 >= 1 else ''), 1230, 610, 62, min(1, k2 * 5), rgb('FF9A8A'))
def s_never3(c, t, u, d):
    """The place he told her, and the way he really went."""
    k = ease((t - S0('n3i') - .2) / 2.0); off = ease((t - Z('n3i', 6) + .3) / .2)
    def over(c):
        drawn7(c, TRACK7, k, 13, INKR); pin7(c, *MOL, 110, 1 - .0 * off, '8A94B8' if off > .5 else 'E8354A', word='YOU ARE HERE', size=.60); (cross7(c, MOL[0], MOL[1] - 206, 96 * off) if off > .02 else None); q = path7(TRACK7, k)[-1]; c.save(); c.translate(*q); c.rotate(.0); top7(c, 0, 0, 120, math.atan2(TRACK7[min(len(TRACK7) - 1, int(k * (len(TRACK7) - 1)) + 1)][0] - q[0], -(TRACK7[min(len(TRACK7) - 1, int(k * (len(TRACK7) - 1)) + 1)][1] - q[1]) + 1e-6) if k < .98 else -.5, t); buoytop7(c, 70, -40, 56, 0); c.restore()
        [pin7(c, *p, 74, pop(t, S0('n3i') + .2 + 2.0 * z, .2), 'FFC23D', word=w_, up=True, size=.6) for i, (p, z, w_) in enumerate(((N1P, .0, 'NIGHT 1'), (N2P, .52, 'NIGHT 2'), (N3P, .97, 'NIGHT 3')))]
    chart7(c, t, 1440, 810, lin(u, d, .667, .70), over=over, buoy=1 - off)
FLEET7 = smooth7([HARB, (640, 760), (820, 700), (985, 610), (1110, 545)], 14)
def s_all(c, t, u, d):
    k = ease(u / (d - .3)); dk = .30 + .28 * ease((t - A('n3i', 25)) / .5)
    def over(c):
        for i in range(11):
            v = clamp(k * 1.5 - .055 * i)
            if v <= 0: continue
            p = path7(FLEET7, v * .93)[-1]; glow(c, p[0], p[1] - 26, 46, SUN, .55); miniship7(c, p[0], p[1], 38, 1, PAPER)
    chart7(c, t, lerp(1000, 900, u / d), 660, lin(u, d, 1.15, 1.32), over=lambda c: (c.rectangle(-100, -100, CW + 200, CHH + 200), fillc(c, (.05, .05, .16), dk), over(c)), buoy=0)
def s_notthere(c, t, u, d):
    k = pop(t, A('n3i', 36) - .1, .3)
    def over(c):
        c.rectangle(-100, -100, CW + 200, CHH + 200); fillc(c, (.05, .05, .16), .56); x, y, s = MOL[0] + 22, MOL[1] - 60, 74; c.new_path(); c.move_to(x, y - s * .16); c.line_to(x - s * .30, y - s * .62); c.line_to(x, y - s * 1.10); c.line_to(x + s * .30, y - s * .62); c.close_path(); c.set_dash([9, 9]); c.set_source_rgba(*rgb('FF8A7A'), .9 * min(1, k)); c.set_line_width(6); c.stroke(); c.set_dash([])
        [(glow(c, 960 - 92 * i, 614 + 40 * i, 56, SUN, .55), miniship7(c, 960 - 92 * i, 640 + 40 * i, 40, 1, PAPER)) for i in range(4)]
    chart7(c, t, 1110, 610, lin(u, d, 2.2, 2.5), over=over, buoy=0)
def s_gotit(c, t, u, d):
    v = fl(t); hz = 620; sky7(c, 'dawn', hz, t, ((420, 200, 760, 84, 3, 8),)); w = Sea7('dawn', hz, 1.9, .6, foam=.5); w.draw(c, t, upto=6)
    with light_('dawn', .82): buoy7(c, 1290, 1080 + 12 * math.sin(t * 1.2), 940, t, .05 * math.sin(t * 1.1), v); bustv(c, 640, 480 + 9 * math.sin(t * 1.2), 200, t, mood='shock', look=(1, -.7) if u > .25 else (0, 0)); rail7(c, t, 920)
    redlight(c, 1290, 270, v, 1700, .16)

# ---------------- night four: a storm in red pictures, one every four seconds ----------------
def pulse4(t): u = t % G; return min(1.0, u / .05) if u < .05 else 1.0 if u < 1.0 else math.exp(-(u - 1.0) * 6)      # here one sees it a little longer
def storm_(c, t, v, hz=560, amp=3.4, seed=0, over=None, ins=(), rain=.45, foam=.8):
    """The storm: nearly black, and red while the light is on (v)."""
    w = Sea7('storm', hz, amp, .92, 1.5, foam=.35 + .4 * v, seed=seed)
    for tod, a in (('storm', 1.0), ('flash', v)):
        if a < .01: continue
        c.push_group(); sky7(c, tod, hz, t, ((400, 150, 900, 110, 3, 40), (1300, 270, 760, 90, 5, 34), (1900, 130, 700, 90, 7, 44)), dy=0, seed=2); q = Sea7(tod, hz, amp, .92, 1.5, foam=(.35 if tod == 'storm' else .9), seed=seed); q.draw(c, t, [(i, (lambda c, w, fn=fn: fn(c, w, tod))) for i, fn in ins]); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
    rainy(c, t, rain * (.35 + .65 * v), .36, 120, mix((.55, .65, .8), (1, .75, .7), v), 2900); return w
def in_(tod): return light_(tod, .30 if tod == 'storm' else .80)
def s_storm(c, t, u, d):
    """Six tons, right beside him."""
    v = pulse4(t); hit = [S1('n4b') + .15, S0('n4b') + 1.4]; k = sum(shake(t, q, 26, 5, 30) for q in hit)
    c.save(); c.translate(k, -k * .5)
    def bo(c, w, tod):
        y, a = float7(w, 4, 820, t, .9)
        with in_(tod): stay7(c, 820, y + 40, 760, t, a + .10 * math.sin(t * 1.7), win=.9)
    def bu(c, w, tod):
        sw = math.sin(t * 1.25); x = 1330 - 110 * max(0, math.sin((t - hit[1]) * math.pi / 1.35 + math.pi / 2)) if t < hit[0] + .5 else 1240; y, a = float7(w, 5, x, t, 1.0)
        with in_(tod): buoy7(c, x, y + 26, 760, t, a - .24 + .16 * sw, v)
    storm_(c, t, v, 560, 3.2, ins=[(4, bo), (5, bu)]); c.restore(); redlight(c, 1300, 250, v, 1500, .06)
def stormroom(c, t, u, where, look, mood, bmood='cross', z=1.0, x=960, y=540, kick=0.0, hx=1090):
    """Inside, by the lantern. The windows are black until the light goes on; where: 'left', 'right', 'none' or 'up'."""
    v = pulse4(t) if where != 'wait' else 0.0; hz = 420 + 60 * math.sin(t * 1.1); tl = .07 * math.sin(t * 1.15)
    def view(c):
        def bu(c, w, tod):
            if where in ('left', 'right'):
                if tod == 'storm': return      # in the dark one does not see it
                X = 380 if where == 'left' else 1560
                with in_(tod): buoy7(c, X, 620 + 20 * math.sin(t), 620, t, (.30 if where == 'left' else -.30), v)
        c.save(); c.translate(0, -60); storm_(c, t, v, hz, 3.0, ins=[(5, bu)], rain=.6); c.restore()
        if where == 'up':
            with light_('flash', .30 + .6 * v): c.save(); c.translate(960, 96 + 12 * math.sin(t * 2)); buoy7(c, 0, 0, 1000, t, .07 * math.sin(t * 2), 0, sub=1.0, chainlen=.12); c.restore(); [line(c, [(q, 200 + 60 * z), (q, 240 + 60 * z)], 7, rgb('FFD0C8'), .7) for i, q in enumerate((770, 850, 1070, 1150)) for z in ((t * 5 + i * 1.7) % 7,)]
    def bird(c): corm7(c, 560, 612, 250, t, mood=bmood, look=1 if bmood == 'shock' else 0, face=1 if look[0] > 0 else -1, wet=1)
    def act(c): bustv(c, hx, 560, 140, t, mood=mood, look=look, hands=((-1.1, 2.6), (1.3, 2.5)), tilt=-tl * 1.5, shiver=.5)
    j = kick; c.save(); c.translate(960 + j, 540 + j * .6); c.rotate(tl); c.scale(1.07, 1.07); c.translate(-960, -540)
    wheelroom7(c, t, view, 'storm', x, y, z, dark=.40, lamp_=1.0, fl=v * .55, actors=act, wheel=True, radio_on=0, sway=4.0, bird=bird, drop=1.0, lost=1.0, wrot=.6 * math.sin(t * 1.3)); c.restore()
def s_f0(c, t, u, d): v = t % G; stormroom(c, t, u, 'wait', (math.sin(u * 2.4), -.2), 'scared', kick=shake(t, t - u + 1.7, 16, 6, 40))
def s_f1(c, t, u, d): stormroom(c, t, u, 'left', (-1, -.1) if u > .16 else (0, 0), 'shock' if u < 2.2 else 'scared', 'cross', kick=shake(t, t - u + 2.55, 22, 6, 40))
def s_f2(c, t, u, d): stormroom(c, t, u, 'right', (1, -.1) if u > .16 else (-1, 0), 'shock' if u < 2.2 else 'scared', 'shock', kick=shake(t, t - u + 2.35, 22, 6, 40))
def s_f3(c, t, u, d): stormroom(c, t, u, 'none', (math.sin(u * 5.2), -.1), 'calm' if .3 < u < 2.0 else 'scared', 'shock')
def s_f4(c, t, u, d): stormroom(c, t, u, 'up', (-.2, 0) if u < .30 else (-.7, -1), 'shock', 'shock', z=lin(u, d, 1.12, 1.22), y=430, x=1000, hx=1400)
def bigwave(c, t, tod, x0, top, base, w_, face=1):
    """One large wave from the side."""
    P = OC[tod]; col = mix(rgb(P['sea'][2]), rgb(P['sea'][1]), .5); pts = bez([(x0 - w_, base), ((x0 - w_ * .5, base - 10), (x0 - w_ * .34, top), (x0, top)), ((x0 + w_ * .30, top + 6), (x0 + w_ * .40, base - 20), (x0 + w_, base))], 20); c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.line_to(x0 + w_, H + 60); c.line_to(x0 - w_, H + 60); c.close_path(); fillc(c, col); line(c, pts, 13, rgb(P['crest']), .75); return pts
def how7(c, t, ok, words, k):
    """The sign under a small lesson: a tick or a cross."""
    if k < .02: return
    label7(c, words, 960, 830, 62, k, INK, rgb('39C46D') if ok else rgb('FF6A5A'))
def on_wave(pts, x, w=150):
    X, Y = [p[0] for p in pts], [p[1] for p in pts]; return float(np.interp(x, X, Y)), math.atan2(float(np.interp(x + w, X, Y)) - float(np.interp(x - w, X, Y)), 2 * w)
def wavepts(x0, top, base, w_): return bez([(x0 - w_ - 900, base), ((x0 - w_ - 500, base), (x0 - w_ - 200, base), (x0 - w_, base)), ((x0 - w_ * .5, base - 10), (x0 - w_ * .34, top), (x0, top)), ((x0 + w_ * .34, top), (x0 + w_ * .5, base - 10), (x0 + w_, base)), ((x0 + w_ + 200, base), (x0 + w_ + 700, base), (x0 + w_ + 1300, base))], 24)
def wavebody(c, pts, tod, t):
    P = OC[tod]; col = mix(rgb(P['sea'][2]), rgb(P['sea'][1]), .35); c.new_path(); c.move_to(pts[0][0], H + 60); [c.line_to(*p) for p in pts]; c.line_to(pts[-1][0], H + 60); c.close_path(); fillc(c, col); line(c, pts, 15, rgb(P['crest']), .8); c.save(); c.translate(26, 34); line(c, pts, 9, rgb(P['crest']), .22); c.restore()
def s_side(c, t, u, d):
    """Nose first: up, and over."""
    hz = 640; sky7(c, 'pre', hz, t, ((400, 150, 900, 110, 3, 40), (1500, 270, 760, 90, 5, 34)), seed=2); q = Sea7('pre', hz, 1.6, .7, 1.3, foam=.4); q.draw(c, t, upto=4); X = 800; pts = wavepts(1560 - 330 * u, 430, 850, 820); y, sl = on_wave(pts, X)
    with light_('pre', .85): stay7(c, X, y + 46, 620, t, sl * .95, win=.9)
    wavebody(c, pts, 'pre', t); rainy(c, t, .4, .36, 100); how7(c, t, True, 'NOSE FIRST', pop(t, A('n4d', 14) - .1))
def s_roll(c, t, u, d):
    """From the side: over."""
    hz = 600; sky7(c, 'pre', hz, t, ((400, 150, 900, 110, 3, 40), (1500, 270, 760, 90, 5, 34)), seed=2); q = Sea7('pre', hz, 1.6, .7, 1.3, foam=.4); q.draw(c, t, upto=4); k = ease((u - .7) / 1.2); pts = wavepts(lerp(-260, 700, ease(u / 1.7)), 400, 850, 700); x = 1010 + 210 * k; y, sl = on_wave(pts, x)
    with light_('pre', .85): front7(c, x, y + 30 - 150 * math.sin(math.pi * min(1, k * 1.05)), 480, t, sl * .8 + 2.8 * k, win=.9 * (1 - k))
    wavebody(c, pts, 'pre', t); rainy(c, t, .4, .36, 100); [(c.arc(x + 330 * math.cos(i * 2.1) * k, y - 300 * abs(math.sin(i * 1.3)) * math.sin(math.pi * min(1, k)), 8 + 7 * (i % 3), 0, 2 * math.pi), fillc(c, 'E8FBFF', .85 * (k > .15))) for i in range(18)]; how7(c, t, False, 'FROM THE SIDE', pop(t, A('n4d', 24) - .1))
def bucket7(c, x, y, s, rot=0.0, lit=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.new_path(); c.arc(0, -.42, .40, math.pi * 1.08, math.pi * 1.92); c.set_source_rgb(*inkk()); c.set_line_width(.075); c.stroke(); c.new_path(); c.move_to(-.42, -.42); c.line_to(.42, -.42); c.line_to(.32, .45); c.line_to(-.32, .45); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fsq(c, '4F8FD0', .065); oval(c, 0, -.42, .42, .10); fsq(c, '2F5E9A', .06); line(c, [(-.24, -.18), (-.19, .30)], .06, Q('9FC8F0'), .8); c.restore()
def s_need(c, t, u, d):
    """Something in the water, on a long rope, off the front."""
    hz = 400; sky7(c, 'pre', hz, t, ((400, 130, 900, 100, 3, 40),), seed=2); top = 470; k = ease((t - A('n4d', 36) + .2) / 1.1); q = Sea7('pre', hz, 1.3, .6, 1.3, foam=.3, bottom=700); q.draw(c, t, upto=3); under_c = [(x, top + 26 * math.sin(x / 190 - t * 2.1)) for x in range(-20, W + 40, 24)]; c.new_path(); c.move_to(-20, H + 20); [c.line_to(*p) for p in under_c]; c.line_to(W + 40, H + 20); c.close_path(); c.save(); c.clip(); under7(c, t, 'ledge', top - 40, .3); c.restore()
    y = top + 26 * math.sin(560 / 190 - t * 2.1); a = .12 * math.sin(t * 2.1 - 2.6)
    with light_('pre', .85): stay7(c, 520, y + 26, 620, t, a, win=.9); b = bp7(520, y + 26, 620, a, 1, *CLEAT_B); e = (lerp(b[0], 1560, k), lerp(b[1], 760, k)); rope(c, sagline(b, e, 60 * k), 10, 'F2C27A'); bucket7(c, e[0] + 50, e[1] + 10, 150, 1.35 + .1 * math.sin(t * 2)) if k > .05 else None
    line(c, under_c, 9, rgb(OC['pre']['crest']), .85); k2 = pop(t, A('n4d', 42)); [arrow7(c, 1180 + 0 * i, 260, 1420, 260, k2)] if k2 > .02 else None
def arrow7(c, x0, y0, x1, y1, k=1.0, col=SUN, w=26):
    a = math.atan2(y1 - y0, x1 - x0); x1, y1 = lerp(x0, x1, k), lerp(y0, y1, k); h = w * 1.9
    for ww, q in ((w + 18, INK), (w, col)): line(c, [(x0, y0), (x1, y1)], ww, q); line(c, [(x1 - math.cos(a - .6) * h, y1 - math.sin(a - .6) * h), (x1, y1), (x1 - math.cos(a + .6) * h, y1 - math.sin(a + .6) * h)], ww, q)
def s_bucket(c, t, u, d):
    """A bucket works. He has something bigger."""
    a = A('n4d', 48) - .08
    if t < a:
        c.set_source_rgb(*rgb('2A4A66')); c.paint(); glow(c, 960, 460, 900, rgb('5A86A8'), .6); k = pop(u, .0, .25); bucket7(c, 960, 500, 460 * max(.02, k), .06 * math.sin(t * 4)); check7(c, 1330, 330, 90 * pop(u, .35))
    else:
        v = t - a; storm_(c, t, max(pulse4(t), .35), 620, 2.4); k = out_back(v / .28, 1.1); j = shake(t, a + .24, 26, 6, 36)
        with light_('flash', .85): buoy7(c, 960 + j, lerp(-500, 930, k), 860, t, .04 * math.sin(t * 2), pulse4(t)); 
        redlight(c, 960, 120, pulse4(t), 1500, .06)
def s_letout(c, t, u, d):
    v = pulse4(t); X = 520
    def bo(c, w, tod):
        y, a = float7(w, 5, X, t, .8)
        with in_(tod): stay7(c, X, y + 20, 900, t, a, win=.8, who=None); herov(c, X + 368, y - 268 + 20 * math.sin(t * 2), 320, hands=((.22, .02 + .05 * math.sin(t * 8)), (.27, .06 - .05 * math.sin(t * 8))), lean=-.16, mood='scared', look=(1, 0), lit=.5 + .4 * v)
        b = (X + 368 + 86, y - 268 - 320 * .54); e = (lerp(1200, 1640, ease(u / d)), w.at(3, 1500, t) - 40)
        with in_(tod): rope(c, sagline(b, e, 120 - 50 * u / d), 12, 'F2C27A')
    def bu(c, w, tod):
        x = lerp(1250, 1680, ease(u / d)); y, a = float7(w, 3, x, t, .9)
        with in_(tod): buoy7(c, x, y + 8, lerp(620, 420, ease(u / d)), t, a + .1 * math.sin(t * 1.6), v)
    storm_(c, t, v, 540, 2.8, ins=[(3, bu), (5, bo)]); redlight(c, 1500, 260, v, 1500, .06)
def s_holds4(c, t, u, d):
    """All night, nose first."""
    v = pulse4(t); z = lin(u, d, 1.12, 1.0)
    with Cam(c, z, 960, 560):
        def bo(c, w, tod):
            y, a = float7(w, 4, 560, t, 1.0)
            with in_(tod): stay7(c, 560, y + 26, 520, t, a, win=1.0); b = bp7(560, y + 26, 520, a, 1, *CLEAT_B); rope(c, sagline(b, (1420, w.at(3, 1420, t) - 20), 50), 8, 'F2C27A')
        def bu(c, w, tod):
            y, a = float7(w, 3, 1500, t, .9)
            with in_(tod): buoy7(c, 1500, y + 8, 400, t, a, v)
        storm_(c, t, v, 520, 3.0, ins=[(3, bu), (4, bo)])
    redlight(c, 1500, 260, v, 1500, .06)
def s_lied(c, t, u, d):
    """He looks at it through the wet window, and it looks back every four seconds."""
    v = pulse4(t); tl = .035 * math.sin(t * 1.1); soft_ = t > A('n4e', 27); c.save(); c.translate(960, 540); c.rotate(tl); c.scale(1.05, 1.05); c.translate(-960, -540)
    def view(c):
        def bu(c, w, tod):
            with in_(tod): buoy7(c, 985, 560 + 24 * math.sin(t * 1.4), 400, t, .14 * math.sin(t * 1.3), v)
        c.save(); c.translate(0, -50); storm_(c, t, v, 420, 2.4, ins=[(3, bu)], rain=.6); c.restore()
    def act(c): bustv(c, 1400, 560, 160, t, mood='tired' if not soft_ else 'calm', look=(-1, -.2), tilt=-.05, blink=bl(t)); corm7(c, 560, 614, 250, t, face=1, mood='calm', blink=1.0 if t % 2.9 > 2.6 else 0)
    wheelroom7(c, t, view, 'storm', 1000, 470, lin(u, d, 1.10, 1.18), dark=.42, fl=v * .5, actors=act, wheel=False, radio_on=0, sway=2.4, drop=1.0, lost=1.0, things=False); c.restore()
def s_straight(c, t, u, d):
    """The bow, and a rope that hangs straight down."""
    hz = 470; k = ease((u - .5) / 1.3); sky7(c, 'pre', hz, t, ((500, 170, 800, 90, 3, 14), (1500, 280, 640, 74, 5, 11))); w = Sea7('pre', hz, 1.3, .4, foam=.2); X = 480; w.draw(c, t, upto=5)
    y = 800 + 12 * math.sin(t * 1.2) + 26 * k
    with light_('pre'):
        stay7(c, X, y, 1150, t, .035 * k + .02 * math.sin(t * 1.2), win=.4); b = bp7(X, y, 1150, .035 * k + .02 * math.sin(t * 1.2), 1, *CLEAT_B); e = (lerp(1900, b[0] + 26, k), lerp(560, 1130, k)); rope(c, sagline(b, e, 30 * (1 - k)), 17, 'F2C27A'); herov(c, X + 470, b[1] + 8, 360, mood='shock' if k > .6 else 'calm', look=(1, .9), lean=.14, hands=((.12, .16), (.20, .12)))
    w.draw(c, t, start=6); k > .8 and ripples(c, b[0] + 26, 1000, t, 130, 3, .22, .8, 1.8, rgb('E0F0F2'))
def s_full(c, t, u, d):
    """It lies on its side and drinks."""
    v = fl(t); hz = 520; sky7(c, 'pre', hz, t, ((900, 170, 800, 90, 3, 14),)); w = Sea7('pre', hz, 1.2, .4, foam=.2); sk = ease(u / d)
    def bu(c, w): y = w.at(4, 1130, t); light_('pre', .85).__enter__(); buoy7(c, 1130, y + 180 + 130 * sk, 700, t, .62 + .10 * sk, v); AMB[:] = [1.0, rgb('4A2A5E'), .16]
    w.draw(c, t, [(4, bu)]); [bubble_(c, 1010 + 40 * math.sin(i * 2.3) + 26 * (i % 5), 730 - 150 * q + 30, 9 + 13 * (i % 3), 1 - q) for i in range(14) for q in (((t * .9 + i / 14) % 1),)]
    with light_('pre'): jit_ = 8 * math.sin(t * 31); bustv(c, 420, 480, 180, t, hands=((1.35, 1.75), (1.95, 1.55)), bends=(-1, -1), mood='cross', look=(1, .3), shiver=1.0); rope(c, [(420 + 1.2 * 180, 480 + 1.75 * 180), (700, 740), (930, 860 + 60 * sk)], 18, 'F2C27A'); rail7(c, t, 930, coil=False)
    redlight(c, 1450, 330, v, 1300, .08)
def s_letgo4(c, t, u, d):
    a = A('n4g', 12) + .1; v = max(0, t - a); hz = 520; sky7(c, 'pre', hz, t, ((900, 170, 800, 90, 3, 14),)); w = Sea7('pre', hz, 1.1, .35, foam=.1); w.draw(c, t)
    with light_('pre'):
        if v < .5: rope(c, [(520 + 900 * v * 2, 730 + 200 * v), (900 + 500 * v * 2, 800 + 200 * v), (1500, 900 + 200 * v)], 20, 'F2C27A')
        bustv(c, 520, 470, 200, t, hands=((.95, 2.30 - .10 * min(1, v * 4)), (1.75, 2.12 - .10 * min(1, v * 4))), bends=(1, 1), mood='sad' if v > .15 else 'cross', look=(1, .5)); rail7(c, t, 930, coil=False)
    ripples(c, 1450, 900, t, 210, 3, .24, .9, 1.6, rgb('E0F0F2'))
def sink_(c, t, x, y, s, rot, v, kind='black', dy=0.0, dim=1.0, bub=1.0):
    under7(c, t, kind, None, .12, 50, dy, h=2400); glow(c, x, y - s * .8, 1100, RIB, .55 * v * dim); glow(c, x, y - s * .8, 460, RIB, .5 * v * dim)
    with light_('storm', .22 + .5 * v * dim): buoy7(c, x, y, s, t, rot, v * dim, sub=1.0)
    if bub: [bubble_(c, x + s * .3 * math.sin(i * 2.1) + 20 * math.sin(t * 2 + i), y - s * .9 - 700 * q, (6 + 10 * (i % 3)) * s / 500, (.35 + .6 * v) * (1 - q) * bub) for i in range(16) for q in (((t * .33 + i / 16) % 1),)]
def s_sink1(c, t, u, d):
    """It goes under, and the light goes on under water."""
    v = pulse4(t); k = ease(u / d); top = 330; under7(c, t, 'ledge', top, .3); P = surf7(c, t, top, 'pre', hz=top - 6, amp=9); y = lerp(560, 960, k); glow(c, 960, y - 560, 1000, RIB, .55 * v)
    with light_('pre', .35 + .5 * v): buoy7(c, 960, y, 640, t, .16 + .06 * math.sin(t), v, sub=1.0); stay7(c, 420, top + 14, 420, t, .02 * math.sin(t * 1.3), win=.3)
    line(c, P, 8, rgb('E0F0F2'), .85); [bubble_(c, 960 + 150 * math.sin(i * 2.1), y - 560 - 300 * q, 8 + 9 * (i % 3), 1 - q) for i in range(12) for q in (((t * .5 + i / 12) % 1),) if y - 560 - 300 * q > top + 8]
def s_sink2(c, t, u, d): v = pulse4(t); sink_(c, t, 960 + 20 * math.sin(t * .6), 760, 420, .22 + .05 * math.sin(t * .7), v, 'black', 260 * u, 1.0)
def s_sink3(c, t, u, d):
    """From the boat: a red spot, deeper and deeper."""
    v = pulse4(t); n = max(0, (t - S0('n4j') + 1.2)); under7(c, t, 'black', None, 0, 40, 0); dim = .85 if t < 347 else .34; s = lerp(170, 70, clamp(u / d)); glow(c, 960, 520, s * 5, RIB, .75 * v * dim); glow(c, 960, 520, s * 1.3, rgb('FF8A80'), .85 * v * dim); c.arc(960, 520, s * .10, 0, 2 * math.pi); fillc(c, 'FFD8CC', v * dim)
    k = pop(u, .0, .01); light_('pre', .7).__enter__(); c.save(); c.translate(0, 0); c.rectangle(-20, 960, W + 40, 200); fsq(c, RED, 14); c.rectangle(-20, 930, W + 40, 50); fsq(c, CREAM, 14); c.restore(); head(c, 360, 960, 150, face=False, halo=False, tilt=.12); corm7(c, 1560, 938, 300, t, face=-1, mood='tired', tilt=-.10); AMB[:] = [1.0, rgb('4A2A5E'), .16]
a_ = lambda k, i, d=.10: A(k, i) - d
from L7_a import card2, card3, card4
SHOTS_B = [(CS[2], card2), (a_('n2a', 2), s_bored), (a_('n2a', 13), s_oldchart), (a_('n2a', 23), s_tiny), (S0('n2b') - .12, s_ink1), (a_('n2b', 12), s_ink2), (a_('n2b', 24), s_ink3), (S0('n2c') - .15, s_ink4), (a_('n2c', 12), s_ink5), (S0('n2d') - .15, s_sundown), (a_('n2d', 14), s_comeson),
           (S0('n2e') - .12, s_topturn), (a_('n2e', 15), s_west), (S0('n2f') - .12, s_three3), (a_('n2f', 17), s_tiptoe),
           (CS[3], card3), (a_('n3a', 2), s_catch), (S0('n3b') - .10, s_stare), (a_('n3b', 8), s_away), (a_('n3b', 14, .25), s_still), (S0('n3c') - .12, s_eyes), (a_('n3c', 7, .12), s_behind), (S0('n3d') - .3, s_midnight), (S0('n3e') - .15, s_tip), (a_('n3e', 20, .15), s_chain), (S0('n3f') - .5, s_abyss), (S0('n3g') - .2, s_never2), (a_('n3g', 4, .15), s_youdid),
           (S0('n3h') - .15, s_rule), (a_('n3h', 20, .12), s_rule2), (a_('n3h', 33), s_both), (S0('n3i') - .15, s_never3), (a_('n3i', 13), s_all), (a_('n3i', 33, .2), s_notthere), (a_('n3i', 38, .25), s_gotit),
           (CS[4], card4), (S0('n4b') - .35, s_storm), (S0('n4c') - .4, s_f0), (284.0, s_f1), (288.0, s_f2), (292.0, s_f3), (296.0, s_f4), (S0('n4d') - .2, s_side), (a_('n4d', 17), s_roll), (a_('n4d', 27), s_need), (a_('n4d', 45), s_bucket), (S0('n4e') - .15, s_letout), (a_('n4e', 13), s_holds4), (a_('n4e', 20, .2), s_lied), (S0('n4f') - .3, s_straight), (S0('n4g') - .15, s_full), (a_('n4g', 9, .15), s_letgo4), (S0('n4h') - 1.6, s_sink1), (337.9, s_sink2), (S0('n4j') - .95, s_sink3)]
