"""Long 3, third part: night four (a voice), night five (the wave), night six (step three), the morning, and the way home."""
from L3_base import *
from L3_a import nightword, foot, out3, wheelnight, brim, memory, s_jump, s_cut, floorflat, tentcard
from L3_b import nightcard, cardroom, steprow, porthole, cyanlit, burning, comet, twoflares

# ---------------- night four: fog ----------------
def card4(c, t, u, d):
    nightcard(c, t, u, d, 4, 'fog', 760, None, rx=1350, sx=1430, row=3, col=(.95, 1, 1), soft_='DDF0EE'); 
def fogfront(c, t, a=.5, y0=560): fogs(c, t, a, y0, 1040, 5, 'C4D4D4', 9, 34)
def dottedfish(c, x, y, s, a=1.0):
    c.save(); c.translate(x, y); c.scale(-s, s); c.new_path(); c.move_to(-.355, -.04); c.curve_to(-.2, -.145, -.02, -.235, .16, -.248); c.curve_to(.33, -.255, .425, -.155, .432, -.01); c.curve_to(.436, .06, .415, .115, .355, .15); c.curve_to(.2, .215, -.1, .15, -.355, .05); c.curve_to(-.45, .10, -.52, .2, -.58, .235); c.curve_to(-.5, .1, -.5, -.1, -.58, -.235); c.curve_to(-.52, -.2, -.45, -.1, -.355, -.04); c.close_path(); c.set_source_rgba(1, 1, 1, .85 * a); c.set_line_width(.022); c.set_dash([.05, .045]); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.set_dash([]); c.restore()
def s_fog(c, t, u, d):
    T1 = A('n4a', 8) - (t - u); T2 = A('n4a', 12) - (t - u) - .05
    with Look(c, CX, 540, 1.0 + .05 * u / d):
        sea3(c, t, 'fog', 500, [raft_on(8, 760, 900, t, look=(1.1, .5) if u < T1 else (1.2, .9), mood='scared' if u > T1 else 'calm', tk=.6)], tw=0); g = cairo.LinearGradient(0, 420, 0, 1080); fc = rgb('A9BDBF'); [g.add_color_stop_rgba(q, *fc, a) for q, a in ((0, 0), (.34, .34), (.62, .90), (1, .97))]; c.set_source(g); c.rectangle(-300, 380, 2600, 900); c.fill(); fogs(c, t, .95, 360, 1050, 12, 'DCE8E8', 4, 40); k = pop(u, T2 - .1, .3, 1.4)
        if k > .02: dottedfish(c, 1500, 690 + 8 * math.sin(t * 2), 420 * k)
    if k > .02: tag3(c, 'DINNER?', 1500, 520, 70, k, rot=.05)
    vignette(c, .45, (.05, .08, .11))
def s_noise(c, t, u, d):
    """From above: boats that cannot see each other, but can hear."""
    f = lambda i: A('n4b', i) - (t - u); T1, T2 = f(6) - .1, f(9) - .05
    with light_('fog', .85):
        seatop(c, t, 'fog', 1.0); B = ((430, 380, .25, 0), (1420, 300, 2.7, .9), (960, 800, -.5, 1.7))
        for x, y, a, ph in B: soft(c, x, y, 260, 210, rgb('DCEAE8'), .55); c.save(); c.translate(x + 34 * math.cos(a) * u, y + 34 * math.sin(a) * u); c.rotate(a); cuttertop3(c, 150); c.restore()
        fogs(c, t, .42, -50, 1100, 8, 'B9CBCC', 3)
        for x, y, a, ph in B: soundrings(c, x + 34 * math.cos(a) * u, y + 34 * math.sin(a) * u, u, [(T1 + ph * .5 + j * 1.9, .8) for j in range(3)], 90, 330, 1.7, rgb('FFFFFF'), 10, .85)
    k = pop(u, T2, .28, 1.5)
    if k > .02:
        c.save(); c.translate(960, 470); c.scale(k, k); c.arc(0, 0, 190, 0, 2 * math.pi); fill_stroke(c, PAPER, 18); [line(c, [(150 * math.sin(i * math.pi / 6), -150 * math.cos(i * math.pi / 6)), (172 * math.sin(i * math.pi / 6), -172 * math.cos(i * math.pi / 6))], 9, INK) for i in range(12)]; v = ease((u - T2 - .1) / 1.5); c.new_path(); c.move_to(0, 0); c.arc(0, 0, 146, -math.pi / 2, -math.pi / 2 + 2 * math.pi * max(.001, v)); c.close_path(); fillc(c, SUN); text(c, '2', 0, 34, 170, INK); text(c, 'MINUTES', 0, 92, 48, INK); c.restore()
    vignette(c, .45, (.05, .08, .11))
def cuttertop3(c, s): c.save(); c.scale(s, s); curved(c, [(-.5, -.17), ((-.1, -.21), (.25, -.19), (.55, 0)), ((.25, .19), (-.1, .21), (-.5, .17)), ((-.52, .08), (-.52, -.08), (-.5, -.17))]); fsq(c, 'F2F4FF', .035); rr(c, -.28, -.11, .38, .22, .04); fsq(c, 'E8445A', .03); c.restore()
def s_whistle(c, t, u, d):
    """He has it at his mouth."""
    T1 = A('n4b', 23) - (t - u); k = ease((u - .15) / .5) * (1 - ease((u - T1 - .35) / .6)); hx, hy, r = 960, 520, 220
    with light_('fog', .74):
        with Look(c, CX, 540, 1.04 + .06 * u / d): sky3(c, 'fog', 620, t); Water('fog', 620).draw(c, t); fogs(c, t, .6, 300, 1000, 6); bustv(c, hx, hy, r, t, hands=((-1.0, 3.0), (lerp(1.0, .62, k), lerp(3.0, .92, k))), mood='calm' if u < T1 else 'scared', look=(.2, .8) if u < T1 else (-1.1, -.2), lit=.82); whistle3(c, hx + lerp(1.0, .40, k) * r, hy + lerp(2.8, .60, k) * r, 105, math.pi * .02)
    fogfront(c, t, .5, 760); vignette(c, .45, (.05, .08, .11))
def s_scared(c, t, u, d):
    """Something very large goes by behind him."""
    k = u / d; T1 = A('n4b', 38) - (t - u)
    with Look(c, CX, 540, 1.0 + .06 * k):
        sea3(c, t, 'fog', 520, [ship_on(4, lerp(-500, 640, ease(k * 1.02)), 1350, t, 0, own=.10, rag=1, name=False, ring=False, tk=.3), raft_on(8, 1330, 470, t, look=(1.2, 0) if u < T1 + .2 else (-1.2, -.3), mood='scared')], tw=0); fogs(c, t, .85, 60, 1000, 10); soundrings(c, 380, 330, t, [b for b in BELL if b[2] == 'n4'], 40, 760, 1.6, rgb('FFF4D0'), 9, .8)
    vignette(c, .5, (.05, .08, .11))
def nameinfog(c, t, t0, y, size, a=1.0, x=960):
    """Her name, in letters of fog."""
    u = t - t0
    if not 0 <= u < 1.7: return
    q = ease(u / .25) * (1 - ease((u - .9) / .8)); s = 'PENELOPE'; g = size * .78
    for i, ch in enumerate(s): v = clamp((u - i * .045) / .25); text_a(c, ch, x + (i - 3.5) * g * (1 + .22 * u), y - 26 * u + 10 * math.sin(t * 2 + i), size * (1 + .16 * u), (.93, 1, .98), a * q * v * .9)
def text_a(c, s, x, y, size, col, a):
    if a < .02: return
    c.push_group(); text(c, s, x, y, size, col, stroke=size * .05, stroke_col=(.10, .16, .20)); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(clamp(a))
def s_voice(c, t, u, d):
    """The ship says something."""
    T0 = S0('g1') - (t - u); k = ease(u / d); w3 = [A('g1', i) for i in range(3)]; loud = max([max(0, 1 - abs(t - a - .32) / .42) for a in w3] + [0]); e = .55 + .45 * swing(t, 2.6)
    with Look(c, lerp(960, 900, k), lerp(540, 470, k), lerp(1.0, 1.30, k), box=(-240, 0, W + 240, H)):
        sea3(c, t, 'fog', 540, [bow_on(4, 860, 1050, t, .05, own=.07, win=(min(1, e + .3 * loud), 0)), raft_on(9, 1560, 420, t, look=(-1.2, -.5), mood='shock')], tw=0); fogs(c, t, .75, 120, 1000, 9); soundrings(c, 795, 300, t, [(a + j * .22, .9) for a in w3 for j in range(3)], 50, 800, 1.3, rgb('9FF0D8'), 8, .85)
    [nameinfog(c, t, a, 560 - i * 20, 120 + 34 * i) for i, a in enumerate(w3)]; vignette(c, .52, (.04, .07, .10))
def s_roof(c, t, u, d):
    """He knows that name."""
    T1 = A('n4d', 4) - (t - u); k = ease((u - T1 + .5) / 1.1); e = .35 + .65 * swing(t, 2.6, .6)
    with light_('fog', .60):
        tent3(c, t, 'fog', out3(t, 'fog', 560, tw=0, extra=lambda c, w: fogs(c, t, .8, 100, 800, 6)), 960, lerp(700, 425, k), lerp(1.5, 1.10, k), letters=lerp(.3, 1, k), eye=e * k, actors=lambda c: sitv(c, 960, 1010, 540, t, mood='scared' if k < .5 else 'shock', look=(0, lerp(0, -1.4, ease((u - T1 + .7) / .5))), tilt=-.04 * k), cardon=k > .2, card=(1, 1, 0, 1, 1, 1, 1), dark=.32, holes=((960, 330, 900, .8),), chute_=False)
        if k > .3: [glow(c, 960 + 560 * math.sin(a), 640 - 470 * math.cos(a), 170, rgb('FFD66A'), .20 * e * k) for a in (-.7, -.35, 0, .35, .7)]
    vignette(c, .52)
def cardback(c, x, y, w, sx=1.0):
    c.save(); c.translate(x, y); c.scale(w * max(.01, sx), w); h = 1.36; rr(c, -.5, -h / 2, 1, h, .06); fill_stroke(c, Q('FFFBF0', max(.62, AMB[0])), .020, INK); text(c, 'GOOD LUCK', 0, .04, .150, INK); c.save(); rr(c, -.5, -h / 2, 1, h, .06); c.clip(); c.rotate(-.5); c.rectangle(-.9, -.36, 1.8, .10); fillc(c, (1, 1, 1), .5); c.restore(); c.restore()
def s_nostep(c, t, u, d):
    """Six done. He looks on the back."""
    f = lambda i: A('n4e', i) - (t - u); T1 = f(5) + .1; k = clamp((u - T1) / .55); sx = math.cos(math.pi * k)
    with light_('fog', .80):
        cardroom(c); bustv(c, 420, 600, 185, t, hands=((-1.0, 3.0), (2.75, 1.75)), mood='scared' if u < T1 + .7 else 'cross', look=(1.1, .1), lit=.86)
        x, y, w = 1240, 510, 560
        if sx > 0: c.save(); c.translate(x, y); c.scale(max(.02, sx), 1); card7(c, 0, 0, w, t, (1, 1, 0, 1, 1, 1, 1), 0); c.restore()
        else: cardback(c, x, y, w, -sx)
        c.arc(420 + 2.9 * 185, 600 + 1.55 * 185, 46, 0, 2 * math.pi); fsq(c, EMBER, 16)
    foot(c, .5); vignette(c, .45)
def s_lost(c, t, u, d):
    """What he sees when he shuts his eyes: her, getting smaller."""
    k = ease(u / d)
    with Look(c, CX, 540, lerp(1.22, 1.0, k)): sea3(c, t, 'black', 520, [ship_on(4, 960, lerp(820, 520, k), t, .30, own=.16, rag=1, name=True, ring=False)], amp=1.8, sharp=.5, speed=1.5, foam=.5, tw=0)
    rainy(c, t, .55, .5, 170, speed=3000); night(c, .30, ((960, 560, 760, .9),)); vignette(c, .7)
def s_coming4(c, t, u, d):
    """Straight at us."""
    k = (u / d) ** 1.7; fl = swing(t, 1.3, .6)
    with Look(c, CX, 540, 1.0, .012 * math.sin(t * 1.3)): sea3(c, t, 'fog', 560, [bow_on(5, 960, lerp(560, 2100, k), t, .05, own=.07, win=(.5 + .5 * fl, 0), foam=.6)], tw=0); fogs(c, t, .75 * (1 - .5 * k), 200, 1000, 8)
    vignette(c, .55, (.04, .07, .10))
def s_outswim(c, t, u, d):
    """Two ways to get away from a ship."""
    f = lambda i: A('n4g', i) - (t - u); T2 = f(5) - .1; vgrad(c, [(0, '51707C'), (1, '2C434E')])
    for i, (y, a) in enumerate(((330, .05), (700, T2))):
        k = pop(u, a, .28, 1.2)
        if k < .02: continue
        with Cam(c, k, 960, y):
            rr(c, 200, y - 155, 1520, 310, 46); fill_stroke(c, PAPER, 17); c.save(); rr(c, 209, y - 146, 1502, 292, 38); c.clip(); c.rectangle(200, y + 30, 1520, 200); fillc(c, '7FB8C8'); line(c, [(x_, y + 30 + 6 * math.sin(x_ / 60 + t * 3)) for x_ in range(190, 1740, 20)], 9, INK)
            if i == 0: v = clamp((u - .3) / 1.6); hx = 900 + 60 * v; miniship(c, lerp(380, 780, v), y + 14, 170, INK); p = t * 9; head(c, hx + 210, y + 8, 52, mood='scared', look=(-1.2, 0), halo=False); [line(c, [(hx + 150, y + 40), (hx + 150 + 90 * math.cos(p + q), y + 30 + 60 * math.sin(p + q))], 24, TEAL) for q in (0, math.pi)]
            else: v = clamp((u - T2) / 1.7); hx = lerp(620, 1080, v); miniraft(c, hx, y + 10, 220); [line(c, [(300 + (t * 460 + j * 190) % 460, y - 90 + j * 34), (400 + (t * 460 + j * 190) % 460, y - 90 + j * 34)], 9, INK, .5) for j in range(4)]
            c.restore(); c.save(); c.translate(1600, y - 10); (crossmark(c, 0, 0, 58) if i == 0 else (c.arc(0, 0, 74, 0, 2 * math.pi), fillc(c, '39C46D'), tick(c, 0, 0, 84, 1, 'FFF6E9'))); c.restore()
    vignette(c, .36)
def s_pullin(c, t, u, d):
    k = ease((u - .15) / 1.7); o = 1 - ease((u - .1) / .6); tug = .5 + .5 * math.sin(u * 11)
    with light_('fog', .82):
        with Look(c, CX, 560, 1.02):
            sky3(c, 'fog', 180, t); w = Water('fog', 180, bottom=360, rows=7); w.draw(c, t); sy = deep(c, t, 'fog', 330, amp=11, rays=.25); x = 960; a = .03 * math.sin(t * 1.5); belly(c, x, sy(x), 620, t, a); wh, fr = him_in(t, (-1.2, .8), 'cross', dx=-.03 * tug); raft3(c, x, sy(x), 560, t, a, wh, front=fr, anchor=False); fogs(c, t, .6, 0, 300, 4)
            chute(c, lerp(560, 640, k), lerp(840, 410, k), 420, t, max(.18, o), (x - 250, sy(x) - 20))
    vignette(c, .45, (.04, .07, .10))
def s_pump4(c, t, u, d):
    p = .5 + .5 * math.sin(u * 17)
    with light_('fog', .74):
        def act(c): pump3(c, 1120, 1010, 290, p); herov(c, 900, 1010, 580, feet=((-.08, 0), (.26, -.21 + .14 * p)), hands=((-.18, .08), (.18, .06)), lean=.10, mood='scared', look=(-1.0, -.2), facing=1)
        tent3(c, t, 'fog', out3(t, 'fog', 560, tw=0, extra=lambda c, w: fogs(c, t, .8, 100, 800, 6)), 1010, 620, 1.22, actors=act, card=(1, 1, 0, 1, 1, 1, 1), letters=.6, pocket=False, chute_=True)
    vignette(c, .5)
def s_hat(c, t, u, d):
    """He sits up as tall as he can and lets the wind push."""
    f = lambda i: A('n4g', i) - (t - u); T1, T2 = f(34) + .05, f(37) + .05; w = Water('fog', 540, speed=1.6); x = lerp(760, 960, ease(u / d)); y, a = float_(w, 8, x, t); s = 800
    with Look(c, CX, 540, 1.0 + .04 * u / d):
        with light_('fog', .84):
            sky3(c, 'fog', 540, t)
            def obj(c):
                raft3(c, x, y + 40, s, t, a * .6 + .05, None, anchor=False); r = 92; hx, hy = x + 10, y - 300 + 8 * math.sin(t * 7)
                [line(c, [(hx - 200 - i * 70, y + 20 + 26 * (i % 2)), (hx - 420 - i * 90, y + 30 + 26 * (i % 2))], 9, rgb('E6F2F0'), .6) for i in range(3)]
                c.save(); c.rectangle(-400, -400, 2800, y + 40 - .13 * s + 400); c.clip(); bustv(c, hx, hy - 60, r, t, hands=((-2.15, 1.0 + .12 * math.sin(t * 13)), (2.15, 1.0 - .12 * math.sin(t * 13))), bends=(1, -1), mood='scared' if u < T1 else 'smug', look=(-1.0, 0) if u < T1 else (.6, 0), lit=.9, tilt=.08); c.restore(); c.save(); c.translate(x, y + 40); c.rotate(a * .6 + .05); c.scale(s, s); rr(c, -.478, -.193, .956, .125, .0625); fsq(c, RUB, .0125); line(c, [(-.44, -.163), (.44, -.163)], .016, Q('9FAAE6'), .75); c.restore()
            w.draw(c, t, [(8, obj)])
            for i in range(9): xx = -400 + (t * 1500 + i * 610) % 2900; yy = 150 + i * 74; line(c, [(xx, yy), (xx + 330, yy + 6 * math.sin(i))], 9, (1, 1, 1), .42)
    fogs(c, t, .45, 500, 1050, 6, speed=240); tag3(c, 'SAIL', x + 470, 640, 76, pop(u, T1, .2, 2), rot=.05); tag3(c, 'HAT', x + 270, 470, 76, pop(u, T2, .2, 2), PAPER, 'E8445A', -.05); vignette(c, .45, (.04, .07, .10))
def s_away(c, t, u, d):
    f = lambda i: A('n4h', i) - (t - u); T3 = f(10) - .05; k = ease((u - T3) / .4)
    with Look(c, CX, 540, 1.05 - .05 * ease(u / d)):
        sea3(c, t, 'pink', 520, [raft_on(8, 960, 620, t, look=(-1.2 * math.cos(u * 2), -.2) if u < T3 else (0, 0), mood='calm' if u < T3 else 'happy', dy=-10 * abs(math.sin(u * 7)) * k)], sun=(1450, 480, 78), glit=(1450, .7, .8), clouds=[(150, 330, 620, 62, 3, 7), (1050, 240, 520, 50, 5, 6)]); fogs(c, t, .30 * (1 - ease(u / 2.2)), 400, 900, 5, 'FFE9DC')
    for i, (w_, a) in enumerate((('BELL', f(5)), ('VOICE', f(7)), ('SHIP', f(9)))):
        q = pop(u, a - .05, .2) * (1 - ease((u - T3 - .5) / .3))
        if q > .02: x = 520 + i * 440; tag3(c, w_, x, 260, 74, q); (line(c, [(x - 130, 292), (x - 130 + 260 * clamp((u - a - .10) / .15), 226)], 20, INK), line(c, [(x - 130, 292), (x - 130 + 260 * clamp((u - a - .10) / .15), 226)], 10, EMBER)) if u > a + .12 else None
    vignette(c, .32)
def s_floor(c, t, u, d):
    """Something that should be in the water is lying on the floor."""
    k = ease(u / d)
    with light_('pink', .92): tent3(c, t, 'pink', out3(t, 'pink', 560, sun=(1200, 500, 60)), lerp(1100, 1290, k), lerp(640, 850, k), lerp(1.12, 1.75, k), actors=lambda c: sitv(c, 760, 1010, 500, t, mood='happy', look=(0, 0)), chute_=True, card=(1, 1, 0, 1, 1, 1, 1), letters=.3, pocket=False)
    vignette(c, .36 + .2 * k)

# ---------------- night five: water ----------------
def card5(c, t, u, d): nightcard(c, t, u, d, 5, 'rain', 1000, None, rx=1360, sx=1470, row=4, col=(.93, 1, 1), amp=1.5, sharp=.3, foam=.3, soft_='CFE2E2', wob=1.8, clouds=((-200, 250, 900, 110, 2, 20), (700, 180, 1100, 130, 4, 14))); rainy(c, t, .28 * ease((u - .8) / 1.2), .2, 90)
def sock(c, x, y, s, t=0.0, wet=0.0):
    """A sock where a tongue should be."""
    def P(): c.new_path(); c.move_to(-.22, 0); c.line_to(.22, 0); c.line_to(.20, .72); c.curve_to(.24, .92, .56, .92, .60, 1.12); c.curve_to(.60, 1.34, .24, 1.36, .02, 1.28); c.curve_to(-.20, 1.20, -.24, 1.0, -.22, .72); c.close_path()
    c.save(); c.translate(x, y); c.rotate(.06 * math.sin(t * 2)); c.scale(s, s); P(); fsq(c, 'F2607E', .06); c.save(); P(); c.clip(); [(c.rectangle(-.5, .10 + i * .24, 1.4, .11), fillc(c, Q(PAPER))) for i in range(3)]; c.arc(.52, 1.18, .24, 0, 2 * math.pi); fillc(c, Q(PAPER)); c.arc(-.16, 1.16, .20, 0, 2 * math.pi); fillc(c, Q(PAPER)); c.restore(); P(); c.set_source_rgb(*inkk()); c.set_line_width(.06); c.stroke(); c.restore()
def s_sock(c, t, u, d):
    f = lambda i: A('n5a', i) - (t - u); T1, T2 = f(12) - .1, f(15) - .30; k = pop(u, T1, .25, 1.6) * (1 - ease((u - T2 - .3) / .2)); hx, hy, r = 960, 470, 235; rain_ = ease((u - T2 - .35) / .5)
    with light_('rain', .86):
        with Look(c, CX, 540, 1.0 + .06 * u / d): sky3(c, 'rain', 640, t, [(-200, 240, 900, 110, 2, 20), (700, 180, 1100, 130, 4, 14)]); Water('rain', 640).draw(c, t); bustv(c, hx, hy, r, t, mood='tired' if u < T2 + .1 else ('shock' if u < T2 + .8 else 'happy'), look=(0, 0) if u < T2 else (0, -1.3), lit=.9, talk=0); (sock(c, hx - .02 * r, hy + .47 * r, 1.12 * r * k, t) if k > .02 else None)
        v = (u - T2 + .35) / .45
        if 0 < v < 1: yy = lerp(-60, hy + .20 * r, v * v); oval(c, hx + 6, yy, 13, 24); fsq(c, 'BFE9FF', 7)
        if 1 <= v < 2.4: gush(c, hx + 6, hy + .2 * r, 150, (v - 1) * .45, 10)
    rainy(c, t, .7 * rain_, .10, 150); vignette(c, .42)
def saltroof(c, x, y, s, a, tilt=0.0):
    """White crust on the roof of raft3. a: how much is left; it goes from the left to the right."""
    if a < .01: return
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s); R = random.Random(3)
    for i in range(120):
        an = R.uniform(-1.25, 1.25); q = R.uniform(.44, .485); px, py = .0 + q * math.sin(an), -.17 - q * .98 * math.cos(an)
        if (px + .5) < 1 - a: continue
        r = R.uniform(.010, .030); c.new_path(); [c.line_to(px + r * math.cos(j * math.pi / 3 + i), py + r * math.sin(j * math.pi / 3 + i)) for j in range(6)]; c.close_path(); fillc(c, Q('FFFFFF', .95), .92)
    c.restore()
def bucket3(c, x, y, s, rot=0.0, water=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lw = .05; c.new_path(); c.arc(0, -.86, .42, math.pi, 2 * math.pi); c.set_source_rgb(*inkk()); c.set_line_width(.06); c.stroke(); c.new_path(); c.move_to(-.46, -.86); c.line_to(.46, -.86); c.line_to(.36, 0); c.line_to(-.36, 0); c.close_path(); fsq(c, 'E8445A', lw); oval(c, 0, -.86, .46, .12); fsq(c, '7A2A48', lw)
    if water > .02: oval(c, 0, -.86 + .30 * (1 - water), .42 - .05 * (1 - water), .10); fillc(c, Q('5FC0F4'))
    line(c, [(-.26, -.70), (-.21, -.16)], .07, (1, 1, 1), .35 * AMB[0]); c.restore()
def s_salt5(c, t, u, d):
    """The first water is for the roof."""
    T1 = A('n5b', 9) - (t - u) - .3; k = ease((u - T1) / 1.5); w = Water('rain', 560, amp=1.1); x, s = 960, 1050; y, a = float_(w, 8, x, t); a *= .5; y += 40
    with Look(c, CX, 540, 1.0 + .04 * u / d):
        with light_('rain', .88):
            sky3(c, 'rain', 560, t, [(-200, 240, 900, 110, 2, 20), (700, 180, 1100, 130, 4, 14)])
            def obj(c):
                wh, fr = him_in(t, (.4, -1.2), 'happy'); raft3(c, x, y, s, t, a, wh, front=fr, wet=1); saltroof(c, x, y, s, 1 - k, a)
                if 0 < k < 1: xx = x + (k - .5) * s * .95; yy = y - s * (.17 + .47 * math.sqrt(max(0, 1 - ((k - .5) * 2.05) ** 2))); c.save(); c.translate(xx - 60, yy - 150); bucket3(c, 0, 60, 190, .9, .8); c.restore(); [(oval(c, xx + 40 + 90 * v, yy - 90 + 150 * v * v, 16, 24), fillc(c, Q('5FC0F4', .95), 1 - v)) for i in range(8) for v in [((t * 2.4 + i / 8) % 1)]]
            w.draw(c, t, [(8, obj)])
    rainy(c, t, .6, .10, 150); tag3(c, 'SALT', 470, 300, 70, pop(u, A('n5b', 2) - (t - u), .2) * (1 - ease((u - T1 - .8) / .2)), rot=-.05); vignette(c, .4)
def s_drink(c, t, u, d):
    """Straight from the edge of the roof."""
    g = .5 + .5 * math.sin(t * 9)
    with light_('rain', .90):
        with Look(c, CX, 540, 1.02 + .06 * u / d):
            sky3(c, 'rain', 700, t); Water('rain', 700).draw(c, t); hx, hy, r = 900, 600, 225; bustv(c, hx, hy, r, t, hands=((-1.5, 1.6), (1.5, 1.6)), bends=(1, 1), mood='laugh', talk=.9, tilt=-.30, lit=.94); mx, my = hx + 70, hy + 118
            poly(c, [(980, -40), (2100, -40), (2100, 120), (1180, 150)]); fsq(c, TENT, 16); P = [(1150, 140), (1080 + 6 * math.sin(t * 8), 330), (1010, 520), (mx, my)]; line(c, P, 40, inkk()); line(c, P, 28, Q('8FD8FA')); line(c, [(p[0] - 5, p[1]) for p in P], 7, (1, 1, 1), .7); [puff(c, mx + 40 * math.cos(i * 1.3 + t * 9), my + 26 * math.sin(i * 2.1 + t * 7), 11, Q('BFE9FF', .95), .9) for i in range(7)]
    rainy(c, t, .7, .10, 150); vignette(c, .4)
def s_fill(c, t, u, d):
    """The bucket. The left boot. The right boot."""
    f = lambda i: A('n5b', i) - (t - u); T_ = (f(28) - .1, f(30) - .1, f(33) - .1); fl = [ease((u - a) / .75) for a in T_]
    with light_('rain', .92):
        with Look(c, CX, 560, 1.0 + .04 * u / d):
            c.set_source_rgb(*Q('5C6FA8')); c.paint(); sky3(c, 'rain', 520, t); Water('rain', 520, bottom=760, rows=8).draw(c, t); rr(c, -200, 730, 2320, 150, 75); fsq(c, RUB, 18); line(c, [(-160, 768), (2080, 768)], 15, Q('9FAAE6'), .7); rr(c, -200, 868, 2320, 320, 60); fsq(c, RUB_D, 18)
            for i, x in enumerate((480, 960, 1430)):
                k = max(.02, pop(u, .05 + i * .08, .22, 1.5)); h = 8 * math.sin(t * 24) * (0 < u - T_[i] < .75)
                if i == 0: bucket3(c, x + h, 748, 330 * k, 0, fl[0])
                else: boot3(c, x + 30 + h, 748, 330 * k, 0, fl[i] if fl[i] > .05 else 0)
                if 0 < u - T_[i] < .8: line(c, [(x, -40), (x + (0 if i == 0 else 8), 430)], 34, Q('8FD8FA'), .9); [puff(c, x + 60 * math.cos(j * 1.3 + t * 9), 440 + 26 * math.sin(j * 2.1 + t * 7), 11, Q('BFE9FF', .95), .9) for j in range(7)]
    [tag3(c, w_, x, 842, 60, pop(u, a + .05, .2, 1.8), rot=.02 * (i - 1)) for i, (w_, x, a) in enumerate((('BUCKET', 480, T_[0]), ('LEFT BOOT', 1000, T_[1]), ('RIGHT BOOT', 1475, T_[2])))]; rainy(c, t, .7, .10, 150); vignette(c, .38)
def s_best(c, t, u, d):
    """He dances. Then the clock runs out."""
    f = lambda i: A('n5c', i) - (t - u); T1 = f(7) - .05; dark = ease((u - T1 - .55) / 1.0); w = Water('rain', 560, amp=1.0 + 1.0 * dark, sharp=.5 * dark, foam=.5 * dark); x, s = 800, 760; y, a = float_(w, 8, x, t); y += 30; beat = u * 7.2; hop = abs(math.sin(beat))
    with Look(c, CX, 540, 1.0 + .03 * u / d):
        with light_('rain', lerp(.90, .60, dark)):
            sky3(c, 'rain', 560, t, [(-200, 240, 900, 110, 2, 20), (700, 180, 1100, 130, 4, 14)])
            def obj(c): raft3(c, x, y, s, t, a * .6, None, wet=1); herov(c, x + 250, y - 108 - 26 * hop * (1 - dark), 300, feet=((-.10 - .05 * math.sin(beat), -.10 * max(0, math.sin(beat))), (.10 + .05 * math.sin(beat), -.10 * max(0, -math.sin(beat)))) if dark < .5 else None, hands=((-.26, -.10 - .10 * math.sin(beat)), (.26, -.10 + .10 * math.sin(beat))) if dark < .5 else ((-.18, .14), (.18, .14)), mood='happy' if dark < .4 else 'calm', look=(0, 0) if dark < .4 else (-1.2, -.8), lit=.92, tilt=.10 * math.sin(beat) * (1 - dark))
            v = (u * .62) % 1; fx = lerp(1330, 1730, v); fy = w.at(8, fx, t) - 330 * math.sin(math.pi * v)
            w.draw(c, t, [(8, obj), (8, lambda c: dinner(c, fx, fy + 30, 300, t, 1, 'happy', tilt=lerp(-.9, .9, v), swim=2) if dark < .5 else None)])
    rainy(c, t, .7, .10 + .4 * dark, 160); q = pop(u, T1, .25, 1.5)
    if q > .02: v = clamp((u - T1 - .1) / (d - T1 - .2)); m = 11 * (1 - v); c.save(); c.translate(1500, 330); c.scale(q, q); c.arc(0, 0, 150, 0, 2 * math.pi); fill_stroke(c, INK, 13, PAPER); c.set_line_width(26); c.set_source_rgb(*SUN); c.new_path(); c.arc(0, 0, 122, -math.pi / 2, -math.pi / 2 + 2 * math.pi * max(.001, 1 - v)); c.stroke(); text(c, f'{int(m)}:{int(m % 1 * 60):02d}', 0, 28, 84, PAPER); c.restore()
    wash(c, (.02, .05, .07), .35 * dark); vignette(c, .42)
def s_waves(c, t, u, d):
    """As high as houses."""
    f = lambda i: A('n5d', i) - (t - u); T1 = f(7) - .15; k = ease(u / d)
    with Look(c, CX, lerp(600, 520, k), 1.0 + .04 * k):
        with light_('storm'):
            sky3(c, 'storm', 620, t); w = Water('storm', 620, amp=2.0, sharp=.6, speed=1.7, foam=.7); w.draw(c, t, upto=4); billow(c, t, 'storm', lerp(1420, 1300, k), lerp(330, 170, k), 900, 800, .35)
            if u > T1: q = ease((u - T1) / .25); hx, hy, hs = 1310, 742, 560; c.save(); c.translate(hx, hy); c.set_source_rgba(1, 1, .92, .85 * q); c.set_line_width(9); c.set_dash([26, 20]); c.set_line_join(cairo.LINE_JOIN_ROUND); poly(c, [(-190, 0), (-190, -330), (-240, -330), (0, -hs), (240, -330), (190, -330), (190, 0)]); c.stroke(); [(c.rectangle(xx, yy, 84, 84), c.stroke()) for xx in (-130, 46) for yy in (-300, -160)]; c.rectangle(-40, -120, 80, 120); c.stroke(); c.set_dash([]); c.restore()
            def obj(c): y = 800 + 12 * math.sin(t * 2.2); wh, fr = him_in(t, (1.0, -1.2), 'shock', shiver=.7); raft3(c, 480, y, 380, t, -.16 + .05 * math.sin(t * 2.6), wh, front=fr, anchor=False)
            obj(c); w.draw(c, t, start=8)
    rainy(c, t, .6, .8, 180, speed=3200); vignette(c, .5)
def s_steady(c, t, u, d):
    """With and without."""
    f = lambda i: A('n5d', i) - (t - u); T2 = f(16) - .1
    with light_('storm', .82):
        for i in (0, 1):
            c.save(); c.rectangle(i * 960, 0, 960, H); c.clip(); sky3(c, 'storm', 380, t); sy = deep(c, t * 1.5, 'storm', 500, amp=52, rays=.2, motes=26); x = 540 + i * 920; a = (.05 if i == 0 else .42) * math.sin(t * 2.3 + i) + (0 if i == 0 else .12); y = sy(x); belly(c, x, y, 440, t, a); wh, fr = him_in(t, (0, 0), 'happy' if i == 0 else 'shock'); raft3(c, x, y, 440, t, a, wh, front=fr, anchor=False); (chute(c, 470, 830, 300, t, 1, (x - 200, y - 10)) if i == 0 else None); c.restore()
        line(c, [(960, 0), (960, H)], 16, INK)
    for i, (w_, x, yy) in enumerate((('WITH', 730, 800), ('WITHOUT', 1460, 800))): tag3(c, w_, x, yy, 78, pop(u, .15 + i * .25, .22, 1.6), PAPER, ('39C46D', 'E8445A')[i])
    rainy(c, t, .3, .5, 80, speed=3000); vignette(c, .45)
def s_floor5(c, t, u, d):
    with light_('storm', .72): tent3(c, t, 'storm', out3(t, 'storm', 480, amp=2.4, sharp=.6, foam=.6, speed=1.7), 1330, 880, 1.9, .06 * math.sin(t * 2.4), chute_=True, card=(1, 1, 0, 1, 1, 1, 1), letters=.3, pocket=False, flood=.55, sway=4, cardon=False)
    vignette(c, .55)
def s_flip(c, t, u, d):
    """Up the front of it. And over."""
    TF = T_FLIP - (t - u); v = clamp((u - TF + .55) / 1.15); k = ease(clamp(u / (TF - .3))); an = -.45 * k - (math.pi - .45) * ease(clamp((u - TF) / .75)); q = u - TF; x = lerp(620, 1130, k) + 60 * ease(clamp(q / .6)); y = lerp(820, 300, k ** 1.4) + 420 * clamp((u - TF - .25) / .7) ** 2
    with Look(c, lerp(900, 1000, k), lerp(560, 480, k), 1.0 + .10 * k, .02 * math.sin(t * 3)):
        with light_('storm'):
            sky3(c, 'storm', 620, t); w = Water('storm', 620, amp=2.2, sharp=.6, speed=1.9, foam=.7); w.draw(c, t, upto=4); billow(c, t * 1.6, 'storm', lerp(1420, 1180, k), lerp(230, 150, k), 980, 830, .35 + .7 * ease(clamp((u - TF + .3) / .9)))
            c.save(); c.translate(x, y); c.rotate(an); wh, fr = him_in(t, (0, -1.0), 'shock'); raft3(c, 0, 0, 470, t, 0, wh, front=fr, anchor=False); c.restore(); (breaker(c, x, y + 40, 520, u - TF - .45, 3) if u > TF + .45 else None); w.draw(c, t, start=8)
    rainy(c, t, .6, .9, 180, speed=3400); wash(c, (.02, .06, .08), ease((u - d + .35) / .35)); vignette(c, .5)
def s_ceiling(c, t, u, d):
    """Quiet, green, and the wrong way up."""
    k = ease(u / d)
    with light_('storm', .60):
        c.save(); c.translate(960, 540); c.rotate(math.pi + .05 * math.sin(t * .9)); c.scale(1.06, 1.06); c.translate(-960, -540); tent3(c, t, 'storm', lambda c: deep(c, t, 'storm', -200, rays=0), 960, 600, 1.0, chute_=False, card=(1, 1, 0, 1, 1, 1, 1), letters=.3, sway=0); c.restore(); c.set_source_rgba(*rgb('0E3A40'), .52); c.paint()
        for i, (x, y, s, fn) in enumerate(((430, 700, 1, lambda c: boot3(c, 0, 60, 210, 2.4)), (1500, 640, 1, lambda c: boot3(c, 0, 60, 210, -1.9)), (1330, 830, 1, lambda c: bucket3(c, 0, 60, 190, 2.8)), (690, 860, 1, lambda c: flare_stick(c, 0, 0, 190, 1.2)))): c.save(); c.translate(x + 26 * math.sin(t * .8 + i), y - 40 * u + 18 * math.sin(t * 1.1 + i * 2)); c.rotate(.3 * math.sin(t * .7 + i)); fn(c); c.restore()
        hx, hy = 960 + 24 * math.sin(t * 1.1), 540 + 16 * math.sin(t * 1.6); c.save(); c.translate(hx, hy); c.rotate(math.pi * .92 + .10 * math.sin(t * 1.2)); herov(c, 0, 260, 560, feet=((-.14, -.05 + .04 * math.sin(t * 3)), (.12, .02)), hands=((-.27, .02 + .05 * math.sin(t * 2)), (.27, -.02)), mood='shock', look=(.5 * math.sin(t * 2), -.8), lit=.78); c.restore()
        for i in range(22): R = random.Random(i); v = (t * R.uniform(.15, .4) + i / 22) % 1; x = R.uniform(100, 1820) + 30 * math.sin(t + i); r = R.uniform(8, 26); c.arc(x, 1100 - 1200 * v, r, 0, 2 * math.pi); c.set_source_rgba(.85, 1, 1, .55); c.set_line_width(5); c.stroke()
        g = cairo.LinearGradient(0, 1080, 0, 0); g.add_color_stop_rgba(0, 0, .02, .04, .55); g.add_color_stop_rgba(1, 0, .02, .04, 0); c.set_source(g); c.paint()
    fade_in(c, u, .3, (.02, .06, .08)); vignette(c, .6)
def s_swim(c, t, u, d):
    k = ease(u / d); x, y = lerp(860, 1380, k), lerp(620, 300, k); p = t * 9
    with light_('storm', .72):
        sky3(c, 'storm', 60, t); sy = deep(c, t * 1.4, 'storm', 170, amp=46, rays=.35, motes=40); raftback(c, 760, sy(760) + 10, 760, t, .06 * math.sin(t * 2)); c.save(); c.translate(760, sy(760) + 90); c.scale(760, -760); c.new_path(); c.move_to(-.45, .02); c.curve_to(-.44, -.34, -.22, -.48, 0, -.48); c.curve_to(.22, -.48, .44, -.34, .45, .02); c.close_path(); fsq(c, TENT, .0125); c.restore()
        c.save(); c.translate(x, y); c.rotate(.95); herov(c, 0, 170, 400, feet=((-.10, .06 * math.sin(p)), (.10, -.06 * math.sin(p))), hands=((-.12 + .10 * math.sin(p * .6), -.28), (.16 - .10 * math.sin(p * .6), -.26)), mood='scared', look=(.4, -1), lit=.82); c.restore()
        for i in range(12): v = (t * .9 + i / 12) % 1; c.arc(x - 60 - 260 * v * (1 - k * .4) + 24 * math.sin(i * 2), y + 60 - 200 * v, 6 + 12 * v, 0, 2 * math.pi); c.set_source_rgba(.85, 1, 1, .6 * (1 - v)); c.set_line_width(4); c.stroke()
    vignette(c, .55)
def s_pullstrap(c, t, u, d):
    """On the bottom of his own house, leaning back."""
    f = lambda i: A('n5f', i) - (t - u); T1, T2 = f(9) - .1, f(12) - .1; k = ease((u - T2) / .6); up = ease((u - .1) / .9); w = Water('storm', 520, amp=1.9, sharp=.5, speed=1.6, foam=.6); x, s = 900, 900; y, a = float_(w, 8, x, t); y += 24; a = a * .4 - .10 * k; heave = .03 * math.sin(t * 9) * k
    with Look(c, CX, 540, 1.02 + .05 * u / d):
        with light_('storm', .76):
            sky3(c, 'storm', 520, t)
            def obj(c):
                raftback(c, x, y, s, t, a); fx, fy = x + s * .40, y - s * .165 + math.sin(a) * s * .4; ln = .30 + .42 * k + heave
                H0 = (x - s * .30, y - s * .20 - math.sin(a) * s * .3); st = 420; hx = fx + math.sin(ln) * st * .56; hy = fy - math.cos(ln) * st * .56 + (1 - up) * 160; hd = (hx - st * .22, hy + st * .02)
                rope(c, [H0, (lerp(H0[0], hd[0], .5), lerp(H0[1], hd[1], .5) + 60 * (1 - k)), hd], 17, 'F2F4FF'); herov(c, fx, fy + (1 - up) * 160, st, lean=ln, crouch=.35, feet=((-.10, 0), (.06, 0)), hands=((-.26, .10), (-.24, .15)), facing=-1, mood='cross' if u > T1 else 'scared', look=(-1.0, -.2), lit=.86)
            w.draw(c, t, [(8, obj)])
    rainy(c, t, .6, .7, 170, speed=3200); [tag3(c, w_, x_, y_, 66, pop(u, a_, .2), rot=r_) for w_, x_, y_, a_, r_ in (('STRAP', 560, 420, T1, -.05), ('LEAN BACK', 1560, 300, T2, .05))]; vignette(c, .5)
def s_clear(c, t, u, d):
    """It comes over. He is not under it."""
    TR = T_RIGHT - (t - u); q = u - TR; w = Water('storm', 520, amp=1.7, sharp=.5, speed=1.5, foam=.6); x0, s = 860, 820; y, _ = float_(w, 6, x0, t); v = clamp((u - TR + .75) / .95); an = lerp(math.pi - .12, 0, ease(v)); lift = 230 * math.sin(math.pi * ease(v)); bob = 26 * math.exp(-max(0, q - .2) * 3) * math.sin(max(0, q - .2) * 14)
    with Look(c, CX, 540, 1.0 + .03 * u / d):
        with light_('storm', .78):
            sky3(c, 'storm', 520, t)
            def obj(c):
                c.save(); c.translate(x0 + 60 * math.sin(math.pi * v), y + 30 - lift + bob); c.rotate(an); raft3(c, 0, 0, s, t, 0, None, anchor=False, wet=1); c.restore(); j = clamp((u - TR + .45) / .70); hx = lerp(1240, 1610, ease(j)); hy = lerp(y - 210, y - 20, j) - 250 * math.sin(math.pi * j)
                if j < 1: c.save(); c.translate(hx, hy); c.rotate(.9 * j); herov(c, 0, 180, 380, feet=((-.12, .02), (.12, -.05)), hands=((-.24, -.12), (.26, -.10)), mood='shock', look=(-1, 0), lit=.88); c.restore()
                else: head(c, 1610, w.at(6, 1610, t) - 26 + 8 * math.sin(t * 3), 74, mood='happy' if q > 1.4 else 'shock', look=(-1.2, -.1), halo=False)
                gush(c, 1610, y, 360, u - TR - .25, 24); gush(c, x0, y + 20, 520, q - .18, 34, seed=5)
            w.draw(c, t, [(6, obj)])
    rainy(c, t, .6, .7, 170, speed=3200); vignette(c, .5)
def s_boots(c, t, u, d):
    """One boot is empty."""
    f = lambda i: A('n5g', i) - (t - u); T1, T2 = f(3) - .05, f(9) + .25; k1 = ease((u - T1) / .3); tip = ease((u - f(6) + .25) / .3); pk = out_back((u - T2) / .35, 1.8) if u > T2 else 0
    with light_('storm', .80):
        with Look(c, CX, 560, 1.0 + .05 * u / d): cardroom(c); c.rectangle(-200, 860, 2400, 500); c.set_source_rgb(*Q('4A5794')); c.fill(); line(c, [(-200, 860), (2200, 860)], 15, inkk()); bustv(c, 960, 430, 170, t, hands=((-1.9, 1.9), (1.9, 1.9)), bends=(1, -1), mood='sad' if u < T2 + .1 else 'shock', look=(-1.1, .7) if u < f(7) else (1.1, .7), lit=.9)
        # left boot upside down: one drop
        c.save(); c.translate(590, 560); c.rotate(math.pi * .86 * tip); boot3(c, 0, 230 - 190 * tip, 320, 0); c.restore(); v = (u - f(6) - .15) / .5
        if 0 < v < 1: oval(c, 640, lerp(700, 930, v * v), 12, 19); fillc(c, Q('8FD8FA', .95))
        def fish_in(c): 
            if pk > .02: c.save(); c.translate(-.07, -1.0 - .28 * pk); c.rotate(-math.pi / 2 + .25 * math.sin(t * 6) * (u > T2 + .5)); dinner(c, 0, 0, .78, t, 1, 'flat', (.2, 0), swim=.2); c.restore()
        boot3(c, 1370, 800 + 5 * math.sin(t * 20) * (T2 - .5 < u < T2), 340, .03 * math.sin(t * 5), .9, who=fish_in); (gush(c, 1350, 470, 200, u - T2, 12) if u > T2 else None)
    vignette(c, .46)
def s_hole(c, t, u, d):
    k = pop(u, A('n5g', 22) - (t - u) - .2, .25, 1.6)
    with light_('storm', .78):
        with Look(c, CX, 540, 1.05 + .06 * u / d, .02 * math.sin(t * 2)):
            sky3(c, 'storm', 300, t); Water('storm', 300, amp=1.4, sharp=.4, speed=1.5, foam=.5).draw(c, t); rr(c, -400, 330, 2720, 250, 125); fsq(c, RUB, 22); line(c, [(-300, 390), (2200, 390)], 22, Q('9FAAE6'), .7); rr(c, -440, 600 + 14 * math.sin(t * 2), 2800, 230, 115); fsq(c, RUB_D, 22); hx, hy = 1060, 700; poly(c, [(hx - 60, hy - 8), (hx - 20, hy - 34), (hx + 8, hy - 14), (hx + 58, hy - 22), (hx + 26, hy + 8), (hx + 40, hy + 34), (hx - 8, hy + 16), (hx - 40, hy + 30)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, INK, 10, inkk())
            for i in range(16): v = (t * 1.5 + i / 16) % 1; a = -.5 + .22 * math.sin(i * 2.3); r = 8 + 34 * v; c.arc(hx + 40 + 560 * v * math.cos(a), hy - 10 + 560 * v * math.sin(a), r, 0, 2 * math.pi); c.set_source_rgba(.9, 1, 1, .75 * (1 - v)); c.set_line_width(6); c.stroke()
    rainy(c, t, .5, .6, 140, speed=3200); tag3(c, 'PSSSSSH', 1480, 300, 84, k, rot=.07); vignette(c, .5)
def s_behind(c, t, u, d):
    """He faces us. It does not matter what is behind him, until the lightning."""
    T1 = T_LIGHTNING - (t - u); q = u - T1; fl = (math.exp(-q * 2.2) * (.75 + .25 * math.sin(q * 60)) if q > 0 else 0) + (.5 * math.exp(-((u - T1 + .55) / .05) ** 2)); lit = clamp(fl)
    with Look(c, CX, 540, 1.0 + .08 * u / d + (.03 * math.exp(-q * 5) if q > 0 else 0)):
        with light_('storm'):
            sky3(c, 'storm', 480, t); wash(c, (.80, .95, .95), .75 * lit); w = Water('storm', 480, amp=2.1, sharp=.55, speed=1.6, foam=.6)
            if q > -.1: w.draw(c, t, [(3, lambda c: (light_('storm', .02, .02).__enter__(), penfront(c, 700, w.at(3, 700, t) + 70, 1750, t, .05 * math.sin(t), foam=.8)))]); AMB[:] = [OC['storm']['k'], rgb(OC['storm']['tint']), .16]
            else: w.draw(c, t)
        with light_('storm', .52 + .3 * lit): bustv(c, 1330, 600, 215, t, mood='tired' if u < T1 - .3 else ('shock' if q < .8 else 'scared'), look=(0, .1) if q < .5 else (-1.2, -.6), shiver=.6, lit=.62 + .3 * lit)
    rainy(c, t, .6, .7, 170, speed=3200); wash(c, (.9, 1, 1), .5 * math.exp(-q * 14) if q > 0 else 0); vignette(c, .55)
def s_over(c, t, u, d):
    """Like a house with the lights off."""
    k = ease(u / d) ; x = lerp(1350, 1050, k); y = lerp(560, 640, k)
    with Look(c, CX, 540, 1.0 + .05 * k, .02 * math.sin(t * 2)):
        with light_('storm'):
            sky3(c, 'storm', 660, t); billow(c, t * 1.2, 'storm', 1300, 420, 1100, 900, .5)
            with light_('storm', .05, .05): c.save(); c.translate(x, y); c.rotate(-.26 + .20 * k); penfront(c, 0, 0, lerp(1100, 1600, k), t, 0, foam=.8); c.restore()
            w = Water('storm', 660, amp=2.1, sharp=.55, speed=1.7, foam=.7); billow(c, t * 1.4, 'storm', 1500, 650, 1300, 1000, .7, 4); wh, fr = him_in(t, (1.1, -1.2), 'shock', shiver=.8); raft3(c, 420, 880 + 10 * math.sin(t * 2), 420, t, -.18, wh, front=fr, flat=.5, sag=.25, anchor=False); w.draw(c, t, start=9)
    rainy(c, t, .65, .9, 190, speed=3400); vignette(c, .55)
def s_shut(c, t, u, d):
    """Eyes shut. Dark. Then one eye."""
    T0 = S1('n5i') - (t - u); T1 = S0('n5j') - (t - u); dk = ease((u - T0 - .1) / .5); op = ease((u - T1 - .55) / .30); hx, hy, r = 960, 540, 330; j = 5 * math.sin(t * 55) * (u < T1 - .2)
    with light_('storm', .50):
        c.set_source_rgb(*rgb('081820')); c.paint(); bustv(c, hx + j, hy, r, t, hands=((-.95, 1.35), (.95, 1.35)), mood='cold', blink=1, lit=.55); night(c, .92 * dk, col=(.01, .02, .03))
        if op > .02:
            ex, ey = hx + r * .36, hy + r * .06; look = math.sin(max(0, u - T1 - 1.0) * 3.2) * ease((u - T1 - 1.0) / .3); oval(c, ex, ey, r * .215, r * .255 * op); fillc(c, (1, 1, 1)); c.save(); oval(c, ex, ey, r * .215, r * .255 * op); c.clip(); c.arc(ex + look * r * .09, ey, r * .088, 0, 2 * math.pi); fillc(c, INK); c.restore(); line(c, [(hx - r * .36 - r * .13, ey + r * .03), (hx - r * .36 + r * .13, ey + r * .03)], r * .06, rgb('2A3A44'))
    rainy(c, t, .4 * (1 - dk), .7, 120, speed=3200); vignette(c, .5)
HIT = [S0('n5k') + .35 + i * 1.95 for i in range(5)]
def s_shelter(c, t, u, d):
    """She stands between him and the wind."""
    k = ease(u / d); w = Water('storm', 560, amp=.8, sharp=.2, speed=1.1, foam=.25); wx = 800; 
    with Look(c, lerp(1010, 960, k), 540, lerp(1.07, 1.0, k), box=SBOX):
        with light_('storm'):
            sky3(c, 'storm', 560, t); w.draw(c, t, upto=6); c.push_group(); w2 = Water('storm', 500, amp=2.6, sharp=.7, speed=2.0, foam=.9); w2.draw(c, t); billow(c, t * 1.3, 'storm', 120 + 90 * math.sin(t * 1.61), 330, 520, 860, .3); g = c.pop_group(); m = cairo.LinearGradient(420, 0, 900, 0); m.add_color_stop_rgba(0, 0, 0, 0, 1); m.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); c.mask(m)
            for i, h in enumerate(HIT): breaker(c, wx - 430, w.at(5, 400, t) + 20, 760, t - h, 5 + i)
            jolt = sum(math.exp(-(t - h) * 4) * math.sin((t - h) * 16) for h in HIT if t > h)
            with light_('storm', .10, .10): penelope(c, wx, w.at(6, wx, t) + 60, 1250, t, -.05 + .035 * jolt + .02 * math.sin(t), rag=1, name=False, ring=False, win=.0)
            [breaker(c, wx - 600, w.at(6, 260, t) + 60, 420, t - h - .06, 15 + i) for i, h in enumerate(HIT)]; w.draw(c, t, start=7, ins=[(8, lambda c: raftn(c, t, w, 1655, 430))])
    c.save(); c.rectangle(0, 0, 760, H); c.clip(); rainy(c, t, .7, 1.0, 190, speed=3400); c.restore(); rainy(c, t, .14, .2, 60); vignette(c, .52)
def raftn(c, t, w, x, s):
    y, a = float_(w, 8, x, t); y -= 40; wh, fr = him_in(t, (-1.2, -.7), 'shock', dy=0); 
    with light_('storm', .82): raft3(c, x, y + 26, s, t, a * .5 + .05, wh, front=fr, flat=.8, sag=.25, anchor=False)
def s_lee(c, t, u, d):
    """From above: the waves end at her side."""
    with light_('storm', .72):
        seatop(c, t, 'storm', 1.0, seed=6); cr = rgb(OC['storm']['crest']); X = 860
        c.save(); poly(c, [(X, 250), (X + 1300, 120), (X + 1300, 960), (X, 830)]); g = cairo.LinearGradient(X, 0, X + 1000, 0); g.add_color_stop_rgba(0, .10, .32, .34, .95); g.add_color_stop_rgba(1, .10, .32, .34, .0); c.set_source(g); c.fill(); c.restore()
        for i in range(7):
            v = ((t * .51 + i / 7) % 1); x = lerp(-250, X - 70, v); bend = 60 * v; c.new_path(); c.move_to(x - 90, -60); c.curve_to(x + bend, 220, x + bend, 860, x - 90, 1140); c.set_source_rgba(*mix(cr, (1, 1, 1), .5), .30 + .45 * v); c.set_line_width(16 + 24 * v); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
            for y0, sg in ((160, -1), (920, 1)): c.new_path(); q = lerp(X, X + 1300, v); c.move_to(q, y0 + sg * 60 * v); c.line_to(q + 60, y0 + sg * (260 + 60 * v)); c.set_source_rgba(*cr, .35 * (1 - v)); c.set_line_width(18); c.stroke()
        for i, h in enumerate(HIT):
            for j in range(5): q = t - h - .05 * j; (puff(c, X - 90 - 260 * q * (.5 + .2 * (j % 3)), 300 + j * 120, 40 * (1 - q / 1.1), (1, 1, 1), .75 * (1 - q / 1.1)) if 0 < q < 1.1 else None)
        with light_('storm', .34, .12): penelopetop(c, X, 540, 900, t, math.pi / 2 + .03 * math.sin(t))
        with light_('storm', .90): rafttop(c, 1330, 540 + 8 * math.sin(t), 270, t)
    vignette(c, .5)
def s_safe5(c, t, u, d):
    """He looks up at the black wall. It is dry here."""
    k = ease(u / d)
    with light_('storm'):
        with Look(c, CX, lerp(560, 500, k), 1.06): sky3(c, 'storm', 640, t); w = Water('storm', 640, amp=.5, speed=.8); w.draw(c, t, upto=5); (light_('storm', .10, .10).__enter__(), penelope(c, 420, 800, 2600, t, -.03 + .01 * math.sin(t * 1.2), rag=1, name=False, ring=False)); AMB[:] = [.80, rgb(OC['storm']['tint']), .16]; w.draw(c, t, start=6, upto=8); bustv(c, 1470, 640, 180, t, mood='shock' if u < 1.0 else 'calm', look=(-1.1, -1.1), lit=.85, tilt=-.10); w.draw(c, t, start=10)
    rainy(c, t, .10, .1, 40); vignette(c, .55)

# ---------------- night six: step three ----------------
def card6(c, t, u, d): nightcard(c, t, u, d, 6, 'six', 1750, (560, 346, 66, .92), rx=1400, sx=1500, row=5, rs=330, eye_=swing(t, 2.4), rag=1)
def s_feet(c, t, u, d):
    """A whole day goes by in three seconds. Then his feet are wet."""
    T1 = A('n6a', 8) - (t - u); T2 = A('n6a', 13) - (t - u) - .1; v = clamp(u / T1); tods = ('pink', 'blue', 'dusk', 'six'); q = v * 3; i = min(2, int(q)); fr_ = ease(clamp((q - i) * 1.6 - .3)); tod = tods[i] if fr_ < .5 else tods[i + 1]; wake = u > T2 + .1; fl = lerp(.05, .62, ease((u - .5) / (T2 - .3)))
    with light_(tod, lerp(.95, .62, v)):
        def act(c): c.save(); c.translate(960, 1010); sitv(c, 0, 0, 540, t, mood='tired' if not wake else 'shock', blink=0 if wake else 1, look=(0, 1.2), knees=.75, tilt_=0 if wake else .06); c.restore(); (None if wake else [text(c, 'Z', 1130 + 60 * k_, 560 - 90 * k_ - 20 * math.sin(t * 2), 60 + 24 * k_, PAPER, stroke=9) for k_ in range(3)])
        sunx = lerp(300, 1600, clamp(v * 1.3)); tent3(c, t, tod, out3(t, tod, 560, sun=(sunx, 420 - 160 * math.sin(math.pi * clamp(v * 1.3)), 60) if tod in ('pink', 'blue', 'dusk') else None), 960, lerp(620, 800, ease((u - T1) / .6)), lerp(1.10, 1.36, ease((u - T1) / .6)), actors=act, cardon=False, letters=.3, flood=fl, sag=.35, pocket=False, eye=swing(t, 2.4) * .8 if tod == 'six' else 0)
    vignette(c, .42)
def sixsea(c, t, ins, hz=540, **k): return sea3(c, t, 'six', hz, ins, **k)
def hullnear(t, x=150, s=2500, dx=0.0, row=6, e=None, **k):
    """Her side, very close: the bow end, with the rope. The name is on the other end."""
    def fn(c, w):
        y, a = float_(w, row, 900, t); e_ = swing(t, 2.4) if e is None else e
        with light_('six', .20, .14): penelope(c, x + dx, y + 150, s, t, .010 * math.sin(t * 1.1), rag=1, win=e_, rope_=k.get('rope_', True), name=k.get('name', False), ring=k.get('ring', False), bell=bellswing(t))
    return row, fn
def s_soft(c, t, u, d):
    f = lambda i: A('n6a', i) - (t - u); T1, T2 = f(18) - .05, f(23) - .05
    with Look(c, CX, 540, 1.0 + .05 * u / d): sixsea(c, t, [hullnear(t, -560, 2300, 0, 5), raft_on(7, 1130, 900, t, look=(0, .8), mood='sad', flat=1, sag=lerp(.5, .9, ease(u / d)), anchor=False, tk=.6)], moon=(1640, 230, 66, .92))
    tag3(c, 'FLAT', 540, 800, 72, pop(u, T1, .2, 1.8), PAPER, 'E8445A', -.04); tag3(c, 'GOING SOFT', 1640, 420, 72, pop(u, T2, .2, 1.8), rot=.05); vignette(c, .48)
def s_pumping(c, t, u, d):
    """Ten and ten. Five and five. Then only one of the two is left."""
    f = lambda i: A('n6a', i) - (t - u); T1, T2, T3 = f(30) - .1, f(35) - .1, f(37) - .1; st = 0 if u < T2 else (1 if u < T3 else 2); rate = (9, 13, 19)[st]; rest = (T1 < u < T2 - .25); p = .5 + .5 * math.sin(u * rate) if not rest else .1
    with light_('six', .66):
        def act(c): pump3(c, 900, 1010, 290, p); (herov(c, 690, 1010, 560, feet=((-.08, 0), (.25, -.21 + .14 * p)), hands=((-.18, .10), (.18, .08)), lean=.10 + .06 * st, mood=('tired', 'tired', 'woozy')[st], look=(.6, .6)) if not rest else sitv(c, 640, 1010, 480, t, mood='tired', look=(.4, .6)))
        tent3(c, t, 'six', out3(t, 'six', 560), 1000, 620, 1.12, actors=act, letters=.3, flood=.42, sag=.35, pocket=False, cardon=False, eye=.7 * swing(t, 2.4))
    for i, (lab, col, a) in enumerate((('PUMP', EMBER, .1), ('REST', TEAL, T1))):
        k = pop(u, a, .22, 1.6)
        if k < .02: continue
        v = (1, .5, (1 if i == 0 else 0))[st]; n = ('10', '5', ('...', '0')[i])[st]; x = 1430 + i * 290; c.save(); c.translate(x, 430); c.scale(k, k); c.arc(0, 0, 122, 0, 2 * math.pi); fill_stroke(c, PAPER, 14); c.new_path(); c.move_to(0, 0); c.arc(0, 0, 100, -math.pi / 2, -math.pi / 2 + 2 * math.pi * max(.001, v)); c.close_path(); fillc(c, col, .9); text(c, n, 0, 34, 96, INK); text(c, lab, 0, 200, 66, PAPER, stroke=11); c.restore()
    vignette(c, .46)
def s_bump(c, t, u, d):
    """It does not have to come any closer."""
    j = sum(math.exp(-(t - b) * 5) * math.cos((t - b) * 20) for b in BUMPS if t > b); near = ease((t - BUMPS[0] + .9) / .9); push = -26 * j
    with Look(c, lerp(1060, 1000, ease(u / d)), 540, 1.0 + .05 * u / d + .01 * abs(j), box=SBOX):
        sixsea(c, t, [hullnear(t, lerp(140, 240, near) - 14 * j, 2500, 0, 6), raft_on(8, 1560 - push * .6, 640, t, look=(-1.1, -1.0), mood='scared' if t < BUMPS[0] else 'shock', flat=1, sag=.7, anchor=False, him=dict(shiver=.5))], moon=(1500, 240, 62, .92))
    for i, b in enumerate(BUMPS): q = t - b; (stamp(c, 'BUMP', 1330 + 40 * i, 480 - 90 * i, 104 + 14 * i, q, PAPER, -.08 + .1 * i) if 0 < q < .75 else None)
    vignette(c, .5)
def ropeclose(c, t, e):
    with light_('six', .34 + .35 * e, .16): c.set_source_rgb(*Q(HULLC)); c.paint(); c.rectangle(0, 700, W, 500); fillc(c, Q(STRIPE)); line(c, [(-20, 700), (W + 20, 690)], 12, inkk(), .6); [line(c, [(-20, yy), (W + 20, yy)], 6, inkk(), .28) for yy in (330, 520)]; line(c, [(-40, 90), (W + 40, 90)], 74, inkk()); line(c, [(-40, 90), (W + 40, 90)], 44, Q(WOODC)); glow(c, 60, 260, 1200, rgb('FFD66A'), .42 * e)
def s_hisrope(c, t, u, d):
    """An orange rope, cut."""
    e = swing(t, 2.4); k = ease((u - .5) / 1.8); T1 = A('n6c', 8) - (t - u)
    with Look(c, CX, lerp(480, 640, k), lerp(1.0, 1.35, k), box=(-100, -60, W + 100, 1180)):
        ropeclose(c, t, e)
        with light_('six', .55 + .35 * e, .2): sw = 14 * math.sin(t * 1.3); line(c, [(930, 96), (990, 96)], 46, inkk()); rope(c, [(960, 60), (962, 260), (954 + sw, 480), (966 + sw * 1.6, 700)], 56, cut=True)
    if u > T1: q = pop(u, T1, .22, 1.8); c.save(); c.translate(1370, 560); c.rotate(-.05); c.scale(q, q); tag3(c, 'CUT', 0, 0, 96, 1, PAPER, 'E8445A'); c.restore()
    vignette(c, .52)
def s_yourrope(c, t, u, d):
    """The other half has been hanging on his raft for six nights."""
    f = lambda i: A('n6c', i) - (t - u); T1, T2 = f(18) - .1, f(23) - .12; q = u - T2; e = swing(t, 2.4)
    if 0 <= q < 1.05: s_cut(c, S0('n1f') + .36 + q * .9 , .46 + q * .9, 1.54); c.set_source_rgba(*rgb('8FB8FF'), .10); c.paint(); memory(c, .55); wash(c, (1, 1, 1), .8 * (1 - ease(q / .16))); return
    if q >= 1.05:
        with light_('six', .60 + .3 * e): c.set_source_rgb(*Q('8A3A1E')); c.paint(); [line(c, [(960, -300), (xx, 1300)], 9, inkk(), .6) for xx in (-300, 420, 1500, 2300)]; bustv(c, 960, 540, 240 + 8 * q, t, mood='shock', look=(0, .3), lit=.86); glow(c, 300, 300, 1000, rgb('FFD66A'), .30 * e)
        vignette(c, .55); return
    m = ease((u - T1) / 1.3); gap = lerp(560, 26, m)
    with light_('six', .60 + .3 * e, .2):
        vgrad(c, [(0, '1A1548'), (1, '0B0926')]); glow(c, 960, 500, 900, rgb('FFD66A'), .20 + .25 * e); wob = 7 * math.sin(t * 2.1)
        if m > .02: rope(c, [(-120, 330), (500 - gap * .6, 430), (960 - gap, 520 + wob)], 74, cut=True); sleeve(c, (-60, 1120), (620 - gap * .8, 560), 200, -1, Q(TEAL, .9), Q(EMBER, .95))
        rope(c, [(2040, 720), (1440 + gap * .4, 610), (960 + gap * (1 if m > .02 else .15), 524 - wob)], 74, cut=True); sleeve(c, (1990, 1180), (1310 + gap * .7, 660), 200, 1, Q(TEAL, .9), Q(EMBER, .95))
        if m > .97: glow(c, 960, 520, 300, (1, 1, .9), .5 * (1 - ease((u - T1 - 1.35) / .5)))
    vignette(c, .5)
def s_checks(c, t, u, d):
    """Everything is ticked. Almost."""
    f = lambda i: A('n6d', i) - (t - u); T_ = {1: f(5), 2: f(7), 4: f(9), 5: f(10), 6: f(11), 7: f(12)}; T3 = f(14) - .1; e = swing(t, 2.4, .62); hi = 0
    for n, a in T_.items():
        if a - .05 <= u < a + .45: hi = n
    if u > T3: hi = 3
    k = ease((u - T3 + .1) / .9)
    with light_('six', .80):
        cardroom(c); card7(c, 960, lerp(500, 740, k), lerp(590, 1180, k), t, (1, 1, 0, 1, 1, 1, 1), .012 * math.sin(t), hi, pulse=1 if u > T3 else 0); night(c, .42 * (1 - .8 * e), ((960, 520, 760, .9, .7),), (.05, .04, .16)); glow(c, 260, 300, 1300, rgb('FFD66A'), .26 * e)
        if u < T3 - .1: bustv(c, 330, 600, 165, t, mood='shock', look=(1.2, -.1), lit=.85)
    foot(c, .5); vignette(c, .46)
def s_best6(c, t, u, d):
    """The same sentence, slowly."""
    e = swing(t, 2.4, .62)
    with light_('six', .84):
        cardroom(c); card7(c, 960, 660, 1560, t, (1, 1, 0, 1, 1, 1, 1), .012, 3); z = 1 + .03 * ease(u / d)
        with Cam(c, z, 960, 560):
            rr(c, 200, 330, 1520, 520, 46); fill_stroke(c, PAPER, 18); c.arc(320, 452, 66, 0, 2 * math.pi); fillc(c, STEPC[2]); text(c, '3', 320, 488, 98, PAPER); text(c, 'SHELTER', 418, 490, 106, INK, align='l'); stepicon(c, 3, 1590, 452, 138, INK); o = L['n6e']; w1 = o.words[:6]; w2 = o.words[6:]
            for ws, yy, sz in ((w1, 640, 77), (w2, 770, 77)):
                x = 280
                for (w_, a, b) in ws: s_ = w_.upper(); on = t > a - .03; col = mix(INK, EMBER, 1 if (a - .03 <= t < b + .1) else 0) if on else mix(PAPER, INK, .16); text(c, s_, x, yy, sz, col, align='l'); x += tw(s_ + ' ', sz) + tw(' ', sz) * .2
        night(c, .34 * (1 - .8 * e), ((960, 560, 900, .9, .7),), (.05, .04, .16)); glow(c, 200, 300, 1300, rgb('FFD66A'), .24 * e)
    vignette(c, .46)
def s_floats(c, t, u, d):
    """He looks up. The light comes on. It has been her all the time."""
    T1 = S0('n6f') - (t - u); q = u - T1; e = ease((q + .15) / .5); k = ease((q - .25) / 2.4)
    if u < T1 - .55:
        with light_('six', .62): c.set_source_rgb(*Q('8A3A1E')); c.paint(); [line(c, [(960, -300), (xx, 1300)], 9, inkk(), .6) for xx in (-300, 420, 1500, 2300)]; v = ease((u - .2) / .8); bustv(c, 960, 560, 250, t, mood='calm' if v < .5 else 'shock', look=(-.6 * v, lerp(1.0, -1.3, v)), lit=.86, tilt=-.06 * v); vignette(c, .55)
        return
    s = 2500; px = lerp(.33, -.30, k); py = lerp(-.10, -.155, k); z = lerp(1.0, .92, k)
    with light_('six', lerp(.30, .78, e), .2):
        with Look(c, CX, 540, z):
            sky3(c, 'six', 700, t); c.save(); c.translate(960 - px * s, 540 - py * s); c.rotate(.008 * math.sin(t)); penelope(c, 0, 0, s, t, 0, rag=1, win=e, rope_=True, name=True, ring=True, bell=.2 * math.sin(t * 2)); c.restore()
            y0 = 540 - py * s + 12; w = Water('six', y0 - 330, amp=.6, rows=11); w.draw(c, t, start=6)
    glow(c, 960 + (-.095 - px) * s, 540 + (-.195 - py) * s, 900, rgb('FFD66A'), .35 * e); vignette(c, .5 - .1 * k)
def paperboat(c, x, y, s, sink=0.0, water=0.0, t=0.0):
    """Penelope as a clean cut-out for the rule. sink: how deep she lies."""
    c.save(); c.translate(x, y + s * .16 * sink); c.rotate(-.10 * sink); AMB[:] = [1.0, rgb('4A2A5E'), .16]; penelope(c, 0, 0, s, t, 0, sails=0, name=True, ring=False, beacon=False); c.restore()
def s_rule(c, t, u, d):
    """Down is wrong. Up is right."""
    f = lambda i: A('n6g', i) - (t - u); T1, T2 = f(5) - .1, f(12) - .1; T3 = f(17) - .1; k2 = ease((u - T2) / .4); AMB[:] = [1.0, rgb('4A2A5E'), .16]
    for i in (0, 1):
        if i and k2 < .01: continue
        x0 = 0 if i == 0 else lerp(1920, 960, k2); ox = lerp(480, 0, k2) if i == 0 else 0; col = ('E8445A', '39C46D')[i]
        c.save(); c.rectangle(x0, 0, W - x0 if i else lerp(1920, 960, k2), H); c.clip(); c.translate(x0 + ox, 0); c.set_source_rgb(*rgb(('CFE3F2', 'D9F0DC')[i])); c.paint(); wl = 700; w_ = lambda x: wl + 8 * math.sin(x / 80 + t * 2.4); snk = 0 if i == 0 else ease((u - T2 - .2) / 1.0) * 1.35; S = 700; bx = 345
        paperboat(c, bx, wl + 14, S, snk, 0, t); rx = 770; raft3(c, rx, wl + 10, 330, t, 0, None, painter=False, anchor=False, name=False)
        c.new_path(); c.move_to(-520, H + 20); [c.line_to(x, w_(x)) for x in range(-520, 1500, 20)]; c.line_to(1500, H + 20); c.close_path(); c.set_source_rgba(*rgb('4A9CD4'), .72); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
        q = clamp((u - (T1 if i == 0 else T3)) / .6); fy = wl + 14 + S * .16 * snk - .150 * S - math.sin(.10 * snk) * 200; herov(c, bx + 200, fy, 240, mood='scared' if i == 0 else 'calm', look=(1, .8) if i == 0 else (1, -.2))
        if q > .02:
            P = [(bx + 262, fy - 150), (720, fy - 190), (rx - 20, wl - 180)] if i == 0 else [(bx + 262, fy - 60), (bx + 300, fy - 190), (rx - 60, wl - 90)]; P = bez([P[0], (P[1], P[1], P[2])], 14); n = max(2, int(len(P) * q)); line(c, P[:n], 34, INK); line(c, P[:n], 18, rgb(col)); an = math.atan2(P[n - 1][1] - P[n - 2][1], P[n - 1][0] - P[n - 2][0]); c.save(); c.translate(*P[n - 1]); c.rotate(an); poly(c, [(44, 0), (-14, -34), (-14, 34)]); fill_stroke(c, rgb(col), 11); c.restore()
        z = pop(u, T1 + .2 if i == 0 else T3 + .2, .25, 1.8); (tag3(c, ('STEP DOWN', 'STEP UP')[i], 480, 215, 88, z, PAPER, col) if z > .02 else None); c.restore()
    if k2 > .01: x_ = lerp(1920, 960, k2); line(c, [(x_, 0), (x_, H)], 16, INK)
    vignette(c, .22)
def s_half(c, t, u, d):
    f = lambda i: A('n6g', i) - (t - u); T1, T2 = f(26) - .1, f(30) - .1; c.set_source_rgb(*rgb('FFE9C4')); c.paint(); wl = 690; k = ease((u - T1) / .9)
    c.save(); c.translate(640, wl + 40 + 40 * k); c.rotate(-.05 * k); AMB[:] = [1.0, rgb('4A2A5E'), .16]; penelope(c, 0, 0, 1050, t, 0, sails=0, name=True, ring=False, beacon=False); HP = [(-.478, -.145), ((-.30, -.125), (.18, -.125), (.515, -.205)), ((.500, -.13), (.43, -.02), (.330, .035)), ((.10, .062), (-.28, .062), (-.445, .035)), ((-.462, -.02), (-.474, -.08), (-.478, -.145))]; c.scale(1050, 1050); curved(c, HP); c.save(); c.clip(); c.rectangle(-.6, lerp(.07, -.050, k), 1.2, .3); c.set_source_rgba(*rgb('3E9CE0'), .80); c.fill(); line(c, [(x / 50, lerp(.07, -.050, k) + .004 * math.sin(x * 1.3 + t * 3)) for x in range(-30, 31)], .010, (1, 1, 1), .9); c.restore(); c.restore()
    raft3(c, 1500, wl + 14, 380, t, .02 * math.sin(t * 2), None, painter=False, anchor=False, name=False); c.new_path(); c.move_to(-20, H + 20); [c.line_to(x, wl + 8 * math.sin(x / 80 + t * 2.4)) for x in range(-20, 1960, 20)]; c.line_to(1960, H + 20); c.close_path(); c.set_source_rgba(*rgb('4A9CD4'), .55); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    z = pop(u, T2, .25, 1.8)
    if z > .02: c.save(); c.translate(330, 300); c.scale(z, z); c.rotate(-.04); rr(c, -250, -80, 500, 160, 40); fill_stroke(c, PAPER, 15); c.arc(-165, 0, 52, 0, 2 * math.pi); fill_stroke(c, rgb('39C46D'), 11); tick(c, -165, 0, 58, 1, 'FFF6E9'); text(c, 'SAFER', 60, 36, 100, INK); c.restore()
    fact_tag(c, t, A('n6g', 21), S1('n6g') + .3, 'RNLI, U.S. COAST GUARD', y=880); vignette(c, .22, (.4, .25, .1))
def s_jumped(c, t, u, d):
    """Six nights ago."""
    s_jump(c, A('n1e', 14) - .05 + u * .80, u * .80, 2.45); c.set_source_rgba(*rgb('6FA0E8'), .16); c.paint(); memory(c, .75); wash(c, (1, 1, 1), .7 * (1 - ease(u / .22)))
def s_stepup(c, t, u, d):
    """The same way, in the other direction."""
    TU = T_UP - (t - u); v = ease(clamp((u - .35) / (TU + .25 - .35))); q = u - TU; ty = lerp(720, 262, v); cam = lerp(620, 420, ease((u - .3) / (TU + .6))); e = .35 + .65 * swing(t, 2.4, .7)
    with light_('six', .74):
        with Look(c, CX, cam, 1.0, box=(-250, -400, W + 250, 1500)):
            c.save(); c.translate(0, -300); sky3(c, 'six', 880, t); c.restore(); c.set_source_rgb(*rgb(OC['six']['sky'][0])); c.rectangle(-300, -900, 2600, 620); c.fill(); stars(c, W, 100, 40, 9, .8); w = Water('six', 580, bottom=1400, amp=.7)
            w.draw(c, t, upto=4); c.save(); c.translate(840, 800); c.rotate(.008 * math.sin(t * 1.1)); penelope(c, 0, 0, 2300, t, 0, rag=1, win=e, rope_=False, name=True, ring=True, bell=bellswing(t)); c.restore()
            w.draw(c, t, start=5, upto=6); rx = 1130; ry = w.at(6, rx, t) + 120; raft3(c, rx, ry, 640, t, .04 * math.sin(t * 1.4) - .06 * (1 - v), None, anchor=False, flat=1, sag=.85); fx, fy = lerp(1130, 1010, v), lerp(ry - 130, 800 - .150 * 2300, v) - 60 * math.sin(math.pi * v); st = 440
            herov(c, fx, fy, st, feet=((-.08, 0), (.16 * math.sin(math.pi * v) + .06, -.24 * math.sin(math.pi * v))), hands=((-.10, -.24 + .30 * v), (.18, -.20 + .30 * v)), lean=-.10 * math.sin(math.pi * v), facing=-1, mood='calm' if q < .3 else 'happy', look=(-.4, -.8) if q < .2 else (0, 0), lit=.9); w.draw(c, t, start=7)
        glow(c, 620, 380, 900, rgb('FFD66A'), .22 * e)
    if q > .1: soundrings(c, 376, 268 - (cam - 420), t, [b for b in BELL if b[2] == 'up'], 40, 760, 1.6, rgb('FFE9B0'), 9, .8)
    vignette(c, .42)

# ---------------- on board: everything has a reason ----------------
def wetcabin(c, t, x, y, z, fr, actors=None, front=None, lamp_=.0, dark=.42, holes=None, talk=0.0, **k):
    with light_('six', .70): cabin3(c, t, x, y, z, lamp_=lamp_, flood=.55, melon='floor', fr=fr, broken=1, sky='six', melonpos=(1505, 880, .3), dark=dark, holes=holes or ((935, 720, 900, .9),), actors=actors, front=front, talk=talk, **k)
def s_fridge6(c, t, u, d):
    """The eye. He shuts it. It opens."""
    f = lambda i: A('n6i', i) - (t - u); T1, T2 = f(8) - .35, f(12) + .05; o = 1 if u < T1 else (1 - ease((u - T1 - .08) / .14) if u < T2 else ease((u - T2) / .35)); kick = math.exp(-((u - T1 - .10) / .12) ** 2); far_ = 1 - ease((u - .2) / 1.1)
    wetcabin(c, t, lerp(1010, 900, far_), lerp(690, 640, far_), lerp(1.62, 1.12, far_), o, actors=lambda c: herov(c, 1330, 1010, 540, feet=((-.08, 0), (.08 - .40 * kick, -.12 * kick)), hands=((-.14, .19), (.16, .19)), facing=-1, mood='shock' if u < f(6) else ('smug' if u < T2 + .15 else 'happy'), look=(-1.0, .6), lit=.9), dark=.50 - .1 * o)
    tag3(c, 'FRIDGE', 470, 640, 82, pop(u, f(7) - .05, .22, 1.8) * (1 - ease((u - T1 + .1) / .2)), rot=.05); vignette(c, .46)
def s_replay(c, t, u, d):
    """Night one again, this time from the inside."""
    f = lambda i: A('n6j', i) - (t - u); T1, T2 = f(6) - .1, f(14) - .15; v = clamp((u - T1) / (T2 - T1)); roll = ease(clamp((u - .9) / (T1 - .9))); X = lerp(1130, 1262, roll); fall = clamp((u - T1) / (T2 - T1 + .02)); y = 262 if u < T1 else lerp(262, 470, fall ** 2); q = u - T2; mx = X + 0; hit = q > 0; my = y if not hit else lerp(470, 880, clamp(q / .35) ** 1.6); mx = X - (110 * fall if u > T1 else 0) + (150 * ease(clamp(q / .45)) if hit else 0)
    with light_('black', .74): cabin3(c, t, lerp(1130, 1120, v), lerp(330, 540, ease(clamp((u - T1 + .2) / (T2 - T1 + .4)))), lerp(2.0, 1.36, ease(clamp((u - T1 + .2) / (T2 - T1 + .4)))), .05 * math.sin(t * 2.3) + (.02 * math.sin(q * 40) * math.exp(-q * 5) if hit else 0), lamp_=.8 if not hit else .25 + .2 * math.sin(t * 30) * math.exp(-q * 3), melon=None, front=lambda c: melon3(c, mx, my, 82, .08 * math.sin(t * 5) * (1 - roll) + 5 * roll + 7 * fall + (3 * clamp(q / .45) if hit else 0)), broken=1 if hit else 0, spray=1 if hit else 0, sky='black', sway=3)
    if hit and q < .7: k = 1 + .9 * (1 - out_cubic(q / .12)); c.save(); c.translate(1250, 330); c.rotate(-.10); c.scale(k * .72, k * .72); c.new_path(); [c.line_to(math.cos(i * math.pi / 11) * (380 if i % 2 == 0 else 245), math.sin(i * math.pi / 11) * (230 if i % 2 == 0 else 145)) for i in range(22)]; c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, SUN, 18); text(c, 'BANG!', 0, 62, 178, EMBER, stroke=18, stroke_col=PAPER); c.restore()
    memory(c, .5); big = pop(u, .15, .2); (tag3(c, 'NIGHT 1', 330, 180, 72, big, SUN, INK) if big > .02 else None); vignette(c, .3)
def s_finger(c, t, u, d):
    """One finger."""
    T1 = A('n6k', 7) - (t - u); k = ease((u - T1 + .1) / .5) * (1 - ease((u - T1 - 1.0) / .4)); e = swing(t, 2.4, .7)
    with light_('six', .74 + .15 * e):
        c.set_source_rgb(*Q('9A5E3E')); c.paint(); [line(c, [(xx, 0), (960 + (xx - 960) * 1.5, 1100)], 8, inkk(), .4) for xx in range(100, 1900, 200)]; c.rectangle(0, 0, W, H); c.set_source_rgba(*Q('4FA8E0'), .74); c.fill()
        for i in range(12): yy = 120 + i * 84; xx = 960 + 620 * math.sin(i * 2.1 + t * .3); w_ = 130 + 70 * math.sin(i); c.new_path(); c.move_to(xx - w_, yy); c.curve_to(xx - w_ * .3, yy - 16, xx + w_ * .3, yy + 14, xx + w_, yy); c.set_source_rgba(1, 1, 1, .40); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        soundrings(c, 960, 640, u, [(T1 + .15 + i * .32, .8) for i in range(4)], 20, 330, 1.4, (1, 1, 1), 9, .8, .36); hy = lerp(-330, 420, k); c.save(); c.translate(960, hy); line(c, [(130, -700), (10, 40)], 190, inkk()); line(c, [(130, -700), (10, 40)], 150, Q(TEAL)); rr(c, -92, 10, 190, 70, 26); fsq(c, PAPER, 16); oval(c, 0, 130, 96, 84); fsq(c, EMBER, 20); line(c, [(-14, 170), (-14, 250)], 70, inkk()); line(c, [(-14, 170), (-14, 248)], 44, Q(EMBER)); c.restore(); glow(c, 260, 260, 1100, rgb('FFD66A'), .26 * e)
    vignette(c, .46)
def s_salty(c, t, u, d):
    f = lambda i: A('n6k', i) - (t - u); T1, T2 = f(13) - .05, f(14) - .1; k = ease((u - T2) / .4); e = swing(t, 2.4, .7)
    with light_('six', .84):
        c.save(); c.rectangle(0, 0, W, H); c.clip(); c.set_source_rgb(*Q('F2DDBE')); c.paint(); [line(c, [(xx, 0), (xx, H)], 7, Q('CFA98A'), .8) for xx in range(-40, 2000, 170)]; glow(c, 200, 500, 1300, rgb('FFD98A'), .20 + .2 * e); hx = lerp(960, 430, k); bustv(c, hx, 520, 215, t, hands=((-1.0, 3.0), (.34, .95 + .9 * ease((u - .55) / .3))), mood='calm' if u < .9 else 'shock', look=(0, 0) if u < .5 else (.3, -.6), blink=1 if .30 < u < .62 else 0, lit=.94, talk=.35 if u < .5 else 0); c.restore()
        tag3(c, 'NOT SALTY', hx, 150 + 20, 84, pop(u, T1, .22, 1.8) * (1 - ease((u - T2 - .1) / .2)), PAPER, '39C46D', -.03)
        if k > .02:
            x0 = lerp(2100, 1290, k); rr(c, x0 - 480, 150, 960, 700, 46); fill_stroke(c, PAPER, 18); tx, ty = x0 - 250, 330; rr(c, tx - 150, ty - 110, 300, 250, 34); fill_stroke(c, rgb('BFE9FF'), 13); c.rectangle(tx - 142, ty - 30, 284, 162); fillc(c, '4DB4F0'); text(c, 'TANK', tx, ty + 74, 70, INK); P1 = [(tx + 150, ty + 60), (x0 + 120, ty + 60)]; P2 = [(x0 + 190, ty + 60), (x0 + 400, ty + 60)]
            for P in (P1, P2): line(c, P, 44, INK); line(c, P, 26, rgb('D98A4A'))
            for i in range(9): v = (t * 1.6 + i / 9) % 1; oval(c, x0 + 150 + 20 * math.sin(i * 2), ty + 80 + 300 * v * v, 12, 18); fillc(c, '4DB4F0', 1 - .3 * v)
            c.rectangle(x0 - 420, 740, 840, 60); fillc(c, '4DB4F0'); line(c, [(x0 - 420, 742 + 0), (x0 + 420, 742)], 9, INK); text(c, 'FLOOR', x0 - 250, 790, 52, INK); q = pop(u, f(20) - .1, .22, 1.8); (tag3(c, 'DRINKING WATER', x0 - 20, 610, 66, q, PAPER, '2F9ED8', -.03) if q > .02 else None)
    vignette(c, .36)
def s_dry(c, t, u, d):
    """It has been telling the truth by saying nothing."""
    f = lambda i: A('n6l', i) - (t - u); T1 = f(8) - .1; k = ease(u / d)
    with light_('six', .84):
        with Look(c, lerp(960, 1010, k), 540, 1.0 + .10 * k):
            w = Water('six', 560); sky3(c, 'six', 560, t); moon3(c, 1560, 230, 74, .92); w.draw(c, t, upto=8, over=lambda c, i: path_of_light(c, w, 1560, t, .5, .5) if i == 6 else None); a = .012 * math.sin(t * 1.1); c.save(); c.translate(960, 900); c.rotate(a); c.translate(-960, -900); [(line(c, [(xx, 560), (xx, 1150)], 40, inkk()), line(c, [(xx, 560), (xx, 1150)], 20, Q('E6ECF8'))) for xx in (160, 1300)]; line(c, [(-300, 560), (2300, 560)], 40, inkk()); line(c, [(-300, 560), (2300, 560)], 20, Q('E6ECF8')); line(c, [(-300, 840), (2300, 840)], 24, inkk()); line(c, [(-300, 840), (2300, 840)], 10, Q('E6ECF8')); beacon3(c, 760, 560, 430); c.restore(); bustv(c, 1500, 600, 165, t, mood='calm' if u < f(15) else 'sad', look=(-1.2, .1), lit=.9)
    tag3(c, 'DRY', 410, 330, 80, pop(u, f(4), .22, 1.8), PAPER, '39C46D', -.05); vignette(c, .44)
def s_sorry6(c, t, u, d):
    """He has said it every night. This time she is listening."""
    with light_('six', .80):
        wheelpat(c, t, u, d)
    vignette(c, .46)
def wheelpat(c, t, u, d):
    with Look(c, CX, 540, 1.0 + .05 * u / d):
        sky3(c, 'six', 560, t); moon3(c, 1500, 220, 70, .92); Water('six', 560).draw(c, t); rr(c, -200, 860, 2320, 400, 30); fsq(c, WOODC, 16); [line(c, [(-200, yy), (2120, yy)], 6, inkk(), .6) for yy in (930, 1000)]; rr(c, 1150, 560, 120, 330, 26); fsq(c, WOODC, 14); wheel3(c, 1210, 510, 240, .06 * math.sin(t)); bustv(c, 700, 500, 190, t, hands=((-1.0, 3.0), (1.72, .85 + .05 * math.sin(t * 3))), bends=(1, 1), mood='sad' if u < 1.5 else 'calm', look=(1.1, .1), blink=1 if .5 < u < .9 else 0, lit=.92, tilt=.10)
def s_radio6(c, t, u, d):
    """Behind him, the ship says her own name."""
    w3 = [A('g2', i) for i in range(3)]; loud = max([max(0, 1 - abs(t - a - .32) / .5) for a in w3] + [talk_amt(L['r1'], t) if L['r1'].t0 < t < L['r1'].t1 else 0]); T2 = S0('r1') - (t - u) - .1; k = ease((u - .2) / 1.0)
    act = lambda c: bustv(c, 1330, 560, 150, t, mood='shock', look=(1.2, -.3) if u > .55 else (-.8, .2), lit=.9)
    wetcabin(c, t, lerp(1420, 1640, k), lerp(480, 420, k), lerp(1.15, 1.62, k), swing(t, 2.4), actors=act, talk=loud, radio_=1.0, dark=.46, holes=((1760, 300, 760, .9), (935, 720, 600, .9)))
    for i, a in enumerate(w3): nameline(c, t, a, i)
    vignette(c, .46)
def nameline(c, t, a, i):
    u = t - a
    if 0 <= u < 4.6 - i * 1.1: k = pop(u, 0, .2, 1.4); text(c, 'PENELOPE', 1560, 520 + i * 112, 96 * max(.02, k), rgb('9FF0D8'), stroke=14)
def s_threetimes(c, t, u, d):
    """The same voice, in the fog and on the wall."""
    f = lambda i: A('n6n', i) - (t - u); T1 = f(3) - .1; T2 = f(11) - .05
    c.save(); c.rectangle(0, 0, 960, H); c.clip(); c.translate(-330, 0); sea3(c, t, 'fog', 540, [bow_on(4, 820, 1050, t, .05, own=.07, win=(.8, 0))], tw=0); fogs(c, t, .7, 120, 1000, 8); soundrings(c, 755, 300, t, [(t - u + .3 + i * .5, .8) for i in range(9)], 50, 620, 1.2, rgb('9FF0D8'), 8, .8); c.restore()
    c.save(); c.rectangle(960, 0, 960, H); c.clip()
    with light_('six', .92): c.set_source_rgb(*Q('F2DDBE')); c.paint(); [line(c, [(xx, 0), (xx, H)], 7, Q('CFA98A'), .8) for xx in range(960, 2000, 150)]; radio3(c, 1480, 440, 380, t, 1, .8)
    c.restore(); line(c, [(960, 0), (960, H)], 16, INK); [tag3(c, w_, x, 210, 70, pop(u, a, .2, 1.6), PAPER, '27356F', r_) for w_, x, a, r_ in (('NIGHT 4', 480, .1, -.03), ('CHANNEL 16', 1440, .35, .03))]
    for i in range(3): q = pop(u, T2 + i * .32, .2, 2); (text(c, 'PENELOPE', 960, 640 + i * 105, 96 * q, rgb('9FF0D8'), stroke=15) if q > .02 else None)
    vignette(c, .34)
def s_harbor(c, t, u, d):
    """Somebody on land had written it down."""
    f = lambda i: A('n6n', i) - (t - u); T1, T2 = f(17) - .05, f(22) - .1; T3 = f(24) - .1; c.set_source_rgb(*rgb('7FB8AE')); c.paint(); c.rectangle(0, 820, W, 400); fillc(c, 'B9784A'); line(c, [(0, 820), (W, 820)], 14, INK)
    c.save(); rr(c, 110, 150, 430, 380, 20); c.clip(); vgrad(c, [(0, '6CB8F4'), (.5, 'DCF1FC')]); c.rectangle(0, 400, 700, 200); fillc(c, '3E97DE'); miniship(c, 300, 400, 120, PAPER, 1, 0, False); c.restore(); rr(c, 110, 150, 430, 380, 20); c.set_source_rgb(*INK); c.set_line_width(16); c.stroke(); line(c, [(325, 150), (325, 530)], 12, INK)
    rr(c, 1010, 130, 820, 560, 26); fill_stroke(c, PAPER, 18); text(c, 'WHO IS OUT?', 1420, 226, 78, INK); [line(c, [(1040, yy), (1800, yy)], 6, INK, .35) for yy in (262, 402, 542)]; text(c, 'BACK', 1640, 304, 40, INK)
    for i, (n_, b_) in enumerate((('SEAGULL', 'DAY 1'), ('OLD BOB', 'DAY 2'), ('PENELOPE', 'DAY 3'))): yy = 366 + i * 118; hot = i == 2 and u > T1; (rr(c, 1030, yy - 66, 780, 96, 16), fillc(c, SUN_L, .9)) if hot else None; text(c, n_, 1060, yy, 62, INK, align='l'); text(c, b_, 1640, yy, 62, EMBER if hot else INK); (tick(c, 1475, yy - 22, 56, 1) if i < 2 else None)
    q = pop(u, T2, .25, 2); (text(c, '?', 1475, 606 + 6, 96 * q, EMBER, stroke=0) if q > .02 else None); tk = abs(math.sin(u * 13)) if u > T3 else 0; harborman(c, 730, 520, 165, t, talk=tk, look=(1.0, -.1) if u < T3 else (0, 0), mood='stern' if u > T2 else 'smile')
    if u > T3 - .2: k = ease((u - T3 + .2) / .3); sleeve(c, (900, 830), (lerp(960, 850, k), lerp(900, 690, k)), 150, 1, rgb('2E6B62'), rgb('E9B08E')); mic3(c, lerp(960, 838, k), lerp(860, 640, k), 120, -.3); [(c.new_path(), c.arc(760, 640, 170 + 190 * ((t * 1.1 + i / 3) % 1), math.pi * .72, math.pi * 1.28), c.set_source_rgba(*rgb('9FF0D8'), .9 * (1 - ((t * 1.1 + i / 3) % 1))), c.set_line_width(11), c.stroke()) for i in range(3)]
    vignette(c, .3)
def s_this(c, t, u, d):
    """What do you say to a radio that has called you for three nights?"""
    f = lambda i: A('n6o', i) - (t - u); T1, T2, T3 = f(1), f(6), f(15); k = ease((u - .15) / .5); tk = talk_amt(L['n6o'], t) if u > T3 - .05 else (.25 if T2 < u < T2 + .3 or T2 + .8 < u < T2 + 1.05 else 0); z = 1.0 + .10 * ease(u / d); e = swing(t, 2.4, .7)
    with light_('six', .88):
        with Look(c, CX, 540, z): c.set_source_rgb(*Q('F2DDBE')); c.rectangle(-200, -200, 2400, 1500); c.fill(); [line(c, [(xx, -100), (xx, 1300)], 7, Q('CFA98A'), .8) for xx in range(-120, 2100, 150)]; glow(c, 160, 700, 1200, rgb('FFD98A'), .22 + .25 * e); radio3(c, 1540, 330, 270, t, 1, 0, mic=False); hx, hy, r = 820, 540, 215; mx, my = hx + 1.02 * r, hy + lerp(3.0, .86, k) * r; P = [(1400, 420), (1330, 640 + 10 * math.sin(t)), (1240, 700), (mx + 30, my + 90)]; line(c, bez([P[0], (P[1], P[2], P[3])], 14), 20, inkk()); line(c, bez([P[0], (P[1], P[2], P[3])], 14), 9, Q('5B66A8')); bustv(c, hx, hy, r, t, hands=((-1.0, 3.0), (1.06, lerp(3.2, 1.0, k))), bends=(1, 1), front=(True, False), mood='calm' if u < T2 else ('sad' if u < T3 else 'happy'), look=(.9, .3) if u < T2 else ((-.8, -.5) if u < T2 + .8 else (.2, 0)), talk=tk, lit=.95); mic3(c, mx, my, 170, .12); c.arc(mx + 20, my + 34, 52, 0, 2 * math.pi); fsq(c, EMBER, 18)
    vignette(c, .40); fade_out(c, u, d, .35)

# ---------------- morning ----------------
def aboard(t, mood='happy', look=(0, 0), h=.27, x=-.05, hands=None, thing=None):
    """Him on the cabin roof or by the rail, in boat units."""
    def who(c): herov(c, x, -.258, h, hands=hands or ((-.15, .19), (.15, .19)), lit=1, mood=mood, look=look); (thing(c, x) if thing else None)
    return who
def s_sun(c, t, u, d):
    """That makes six."""
    k = ease(u / d); T1 = A('n7a', 6) - (t - u)
    with Look(c, lerp(1060, 960, k), 540, lerp(1.12, 1.0, k), box=SBOX):
        w = sea3(c, t, 'sun', 590, [(4, lambda c, w: rope(c, sagline((620, w.at(4, 620, t) - 100), (330, w.at(7, 330, t) - 20), 30), 7)), ship_on(5, 1010, 860, t, rag=1, who=helm(t, 'happy', (.6, -.2)), rope_=False, tk=.4), raft_on(7, 300, 300, t, hero_=False, anchor=False, flat=1, sag=.6, painter=False)], sun=(1500, lerp(640, 470, k), 110), glit=(1500, .9, .9), clouds=[(-50, 380, 620, 66, 3, 8), (620, 250, 520, 54, 5, 6), (1250, 330, 420, 46, 7, 7)])
    for i in range(6):
        q = pop(u, T1 - .35 + i * .09, .2, 2); 
        sunicon(c, 150 + i * 92, 212, 25, q, t + i)
    vignette(c, .28); fade_in(c, u, .4, (1, .9, .75))
def s_breakfast(c, t, u, d):
    """Breakfast."""
    f = lambda i: A('n7a', i) - (t - u); T1, T2 = f(18) - .1, f(25) - .1; open_ = ease((u - T2 + .35) / .25); w = Water('sun', 520)
    with light_('sun'):
        with Look(c, CX, 540, 1.0 + .05 * u / d):
            sky3(c, 'sun', 520, t, [(200, 250, 520, 56, 3, 8)]); sun3(c, 1560, 380, 90); w.draw(c, t, upto=9); rr(c, -200, 830, 2320, 400, 30); fsq(c, WOODC, 18); [line(c, [(-200, yy), (2120, yy)], 6, inkk(), .5) for yy in (900, 980)]
            if open_ < .5: bustv(c, 960, 430, 175, t, hands=((-1.75, 2.35), (1.75, 2.35)), bends=(1, -1), mood='happy' if u > .6 else 'calm', look=(0, 1.0)); melon3(c, 960, 760, 250 * (1 - .9 * open_), .04 * math.sin(t * 1.4)); [sleeve(c, (960 + k * 150, 740), (960 + k * 236, 770), 150, k) for k in ()]
            else: bite = ease((u - T2 - .5) / .3); bustv(c, 960, 460, 185, t, hands=((-.9, 1.55), (.9, 1.55)), bends=(1, -1), mood='happy', look=(0, 0), front=(True, True)); slice3(c, 960, 640 - 20 * bite + 5 * math.sin(t * 9) * bite, 430, .02 * math.sin(t * 3), bite); [(slice3(c, 330, 800, 230, .1), slice3(c, 1600, 800, 230, -.1))]
            if .5 < open_ < .98: wash(c, (1, .6, .6), .3)
    tag3(c, 'NOT A SCRATCH', 1500, 640, 66, pop(u, T1, .22, 1.8) * (1 - ease((u - T2 + .3) / .2)), rot=.05); q = pop(u, T2 + .05, .25, 1.8); (text(c, '92%', 1480, 330, 190 * q, rgb('FF4F63'), stroke=22, stroke_col=PAPER), text(c, 'WATER', 1480, 430, 90 * q, INK, stroke=10, stroke_col=PAPER)) if q > .02 else None; vignette(c, .26)
def s_captain(c, t, u, d):
    """She has a face, and it is the voice from the fog."""
    tk = talk_amt(L['r2'], t) if L['r2'].t0 < t < L['r2'].t1 else 0; w = Water('blue', 520)
    with light_('blue'):
        with Look(c, CX, 540, 1.0 + .04 * u / d): sky3(c, 'blue', 520, t, [(100, 280, 520, 60, 3, 9), (1100, 220, 620, 66, 6, 7)]); w.draw(c, t, upto=8); y = 900 + 8 * math.sin(t * 1.5); c.save(); c.translate(0, y - 900); officer3(c, 1080, 430, 175, t, tk, (-.9, .1), 'smile' if not L['r2'].t0 < t < L['r2'].t1 else 'stern', 1 if (t % 2.7) < .1 else 0); P = [(300, 830), (1000, 800), (2100, 760)]; line(c, P, 190, inkk()); line(c, P, 152, Q('FF6A2E')); line(c, [(p[0], p[1] - 40) for p in P], 20, Q('FFB07A'), .8); c.rectangle(200, 890, 2000, 400); fsq(c, 'E6ECF8', 18); c.restore()
    vignette(c, .28)
def s_nothanks(c, t, u, d):
    """He thinks about it for as long as it takes to chew."""
    f = lambda i: A('n7b', i) - (t - u); T1, T2 = f(0), f(2); w = Water('blue', 520); sh = .16 * math.sin((u - T1) * 13) * (T1 - .05 < u < T1 + .7)
    with light_('blue'):
        with Look(c, CX, 540, 1.0 + .06 * u / d): sky3(c, 'blue', 520, t, [(300, 260, 520, 60, 5, 9)]); w.draw(c, t, upto=8); c.save(); c.translate(0, 6 * math.sin(t * 1.2)); rr(c, 1180, 470, 900, 700, 60); fsq(c, HULLC, 18); c.rectangle(1190, 486, 880, 56); fillc(c, Q(MINT)); [(c.arc(xx, 740, 112, 0, 2 * math.pi), fsq(c, 'F2B63C', 15), c.arc(xx, 740, 78, 0, 2 * math.pi), fsq(c, '8FC4E8', 11)) for xx in (1400, 1760)]; bustv(c, 760, 500, 205, t, hands=((-.95, 1.7), (.95, 1.7)), bends=(1, -1), mood='calm' if u < T1 else ('smug' if u > T2 else 'happy'), look=(-1.0 + sh * 5, 0) if u < T2 else (0, 0), blink=1 if T2 + .5 < u < T2 + .64 else 0, tilt=sh * .4); slice3(c, 760, 700, 420, .02 * math.sin(t * 3), 1); rr(c, -200, 900, 1420, 400, 30); fsq(c, WOODC, 18); c.restore()
    vignette(c, .28)

# ---------------- the way home ----------------
def parade(c, t, x=960, z=1.0, wink=None, glowk=1.0, w=None, moonk=True, wave=False):
    """Their boat, a rope, her, a rope, the raft, and a comet."""
    w = w or Water('home', 590); sky3(c, 'home', 590, t); (moon3(c, 330, 210, 74, 1.0) if moonk else None); e = swing(t, 2.4, .62) if wink is None else wink
    def far_(c): rescue3(c, 1600, w.at(5, 1600, t) + 18, 400, t, 1, .7 + .3 * math.sin(t * 5), tilt=w.tilt(5, 1600, t) * .4)
    def her(c): y = w.at(6, 900, t); rope(c, sagline((1150, y - 96), (1412, w.at(5, 1412, t) - 34), 26), 6); (light_('home', .90).__enter__(), penelope(c, 860, y + 28, 640, t, w.tilt(6, 860, t) * .4, rag=1, win=e, bulbs=1, bell=bellswing(t), who=helm(t, 'happy', (.3, 0), hands=((.10, .10), (.16, -.17 + .05 * math.sin(t * 5))) if wave else None), rope_=False)); AMB[:] = [1.0, rgb('4A2A5E'), .16]
    def raft_(c): y = w.at(7, 330, t); rope(c, sagline((556, w.at(6, 556, t) - 60), (410, y - 20), 24), 6); (light_('home', .92).__enter__(), raft3(c, 320, y + 12, 200, t, w.tilt(7, 320, t) * .5, None, door=0, glowin=.5, flat=1, sag=.45, anchor=False, painter=False, lamp=1)); AMB[:] = [1.0, rgb('4A2A5E'), .16]
    def fish_(c): x_, y_ = 120 + 10 * math.sin(t * .9), w.at(8, 120, t) + 26; [puff(c, x_ - 20 - 170 * i / 14, y_ + 8 * math.sin(t * 5 - i * .6), 26 * (1 - i / 15), rgb('5FF6F0'), .30 * glowk * (1 - i / 15)) for i in range(14)]; dinner(c, x_ + 30, y_, 120, t, 1, 'happy', glow_=.5 * glowk, swim=1.3)
    def wakes(c, i):
        if i == 8:
            for x0, s_ in ((1470, 1.0), (640, 1.0), (240, .5)): [line(c, [(x0 - 30 - 80 * j * s_, w.at(8, x0, t) - 46 + 16 * j), (x0 - 130 - 120 * j * s_, w.at(8, x0, t) - 36 + 20 * j)], 6, rgb('8FF6F0'), .55 * glowk * (1 - j / 4)) for j in range(3)]
        if i == 7 and moonk: path_of_light(c, w, 330, t, .5, .6)
    w.draw(c, t, [(5, far_), (6, her), (7, raft_), (8, fish_)], over=wakes)
def s_tow(c, t, u, d):
    k = ease(u / d)
    T1 = A('n7c', 8) - (t - u)
    with Look(c, lerp(1250, 960, k), lerp(600, 540, k), lerp(1.45, 1.0, k), box=(0, 0, W, H)):
        parade(c, t, wave=u > 2.2)
        for i, (x, y) in enumerate(((520, 560), (900, 850), (165, 905))): q = pop(u, T1 + (0, .22, .46)[i], .2, 2); (tag3(c, str(i + 1), x, y, 62, q, INK, SUN) if q > .02 else None)
    vignette(c, .4)
def tinyparade(c, w):
    """All of them, a long way off, with their lights on."""
    t = 3.0 + .001 * w.at(1, 960, 0); y = w.at(1, 960, 0) + 4
    with light_('home', .70): rescue3(c, 1085, y, 74, t, 1, 1); penelope(c, 960, y + 2, 118, t, 0, rag=1, win=1, bulbs=1, bell=0, rope_=False); raft3(c, 868, y, 34, t, 0, None, door=0, glowin=1, anchor=False, painter=False, lamp=1, name=False)
    for x, r, col in ((950, 120, 'FFD66A'), (1085, 60, '8FD0FF'), (868, 40, 'FFB070')): glow(c, x, y - 14, r, rgb(col), .5)
def s_bell7(c, t, u, d):
    """The same dark, the same water, the same bell."""
    f = lambda i: A('n7c', i) - (t - u); T1 = f(20) - .1
    if u < T1:
        with Look(c, CX, 540, 1.0 + .05 * u / d): sea3(c, t, 'home', 520, [(1, tinyparade)], crest=1.2)
        [puff(c, (i * 173 + t * 20) % 1960, 560 + (i * 97) % 460, 3 + (i % 3), rgb('8FF6F0'), .7 * max(0, math.sin(t * 2 + i))) for i in range(50)]; vignette(c, .46); return
    b = bellswing(t)
    with light_('home', .86):
        with Look(c, CX, 540, 1.0 + .04 * (u - T1)): sky3(c, 'home', 760, t); Water('home', 760).draw(c, t); rr(c, 900, -60, 120, 250, 20); fsq(c, WOODC, 16); bell3(c, 960, 170, 460, .22 * b, -.9 * b, False); soundrings(c, 960, 500, t, [q for q in BELL if q[2] == 'tow'], 240, 700, 1.2, rgb('FFE9B0'), 11, .8)
    vignette(c, .42)
def s_light7(c, t, u, d):
    """On, and off."""
    f = lambda i: A('n7c', i) - (t - u); a, b = f(26) - .05, f(28) - .05; o = ease((u - a) / .2) * (1 - ease((u - b) / .25)) + ease((u - b - .85) / .25)
    with light_('home', .84):
        with Look(c, CX, 540, 1.0 + .05 * u / d): c.set_source_rgb(*Q(HULLC)); c.paint(); c.rectangle(0, 0, W, 170); fillc(c, Q(MINT)); line(c, [(-20, 170), (1940, 170)], 16, inkk()); [line(c, [(-20, yy), (1940, yy)], 5, inkk(), .35) for yy in (860, 1010)]; porthole(c, 700, 500, 240, o, t); bustv(c, 1430, 560, 190, t, mood='happy' if u > b else 'calm', look=(-1.1, -.1), lit=.92); glow(c, 1430, 560, 420, rgb('FFD66A'), .18 * o)
    vignette(c, .40)
def s_month(c, t, u, d):
    """Where an empty boat goes."""
    f = lambda i: A('n7d', i) - (t - u); T1 = f(11) - .2; R = random.Random(8); P = [(420, 560)]
    for i in range(9): P.append((P[-1][0] + R.uniform(20, 210), min(760, max(190, P[-1][1] + R.uniform(-240, 240)))))
    PP = []
    for a, b, c_, d_ in zip([P[0]] + P[:-2], P[:-1], P[1:], P[2:] + [P[-1]]): PP += bez([b, ((b[0] + (c_[0] - a[0]) / 6, b[1] + (c_[1] - a[1]) / 6), (c_[0] - (d_[0] - b[0]) / 6, c_[1] - (d_[1] - b[1]) / 6), c_)], 10)
    k = ease((u - T1) / 3.2); day = int(1 + 30 * k); k0 = ease((u - f(7) + .35) / 1.0); w_ = pop(u, f(2) - .05, .28, 1.9) * (1 - ease((u - f(7) + .25) / .25))
    with Chart(c, t, lerp(520, 960, k0), lerp(500, 540, k0), lerp(2.25 + .05 * u, 1.0 + .03 * u / d, k0)):
        q = dotted(c, PP, 10, 'E8445A', max(.001, k)); (crossmark(c, 420, 560, 30) if u > T1 - .1 else None); miniship(c, q[0], q[1] - 6 + 2.5 * math.sin(t * 2.4) * (1 - k0), 130, INK, 1, 0, True)
        if w_ > .02: c.save(); c.translate(622, 520); c.rotate(.07 * math.sin(t * 3)); c.scale(w_, w_); text(c, '?', 0, 60, 190, EMBER, stroke=26, stroke_col=PAPER); c.restore()
    tag3(c, f'DAY {day}', 1500, 230, 90, pop(u, T1 - .1, .22, 1.6), PAPER, 'E8445A'); fact_tag(c, t, A('n7d', 12), A('n7d', 19) - .1, 'IT HAPPENED: U.S. COAST GUARD, 2018', x=60, y=880); vignette(c, .28)
def s_sixnights(c, t, u, d):
    """And where this one went."""
    f = lambda i: A('n7d', i) - (t - u); T1 = f(26) - .30; X, Y = 960, 500
    with Chart(c, t, 960, 540, 1.0 + .04 * u / d):
        for i in range(6):
            k = ease((u - T1 - i * .20) / .55); a = -2.6 + i * .95; x0, y0 = X + 780 * math.cos(a), Y + 330 * math.sin(a); m = ((x0 + X) / 2 + 160 * math.sin(a), (y0 + Y) / 2 - 160 * math.cos(a)); PP = bez([(x0, y0), (m, m, (X + 95 * math.cos(a), Y + 70 * math.sin(a)))], 18)
            if k > .01: q = dotted(c, PP, 9, '27356F', k); miniship(c, q[0], q[1], 84, rgb('27356F'), 1); c.arc(x0, y0, 34, 0, 2 * math.pi); fillc(c, '27356F'); text(c, str(i + 1), x0, y0 + 16, 46, PAPER)
        miniraft(c, X, Y, 150)
    vignette(c, .28)
def s_unless(c, t, u, d):
    """The same ship, the same way, straight at us."""
    k = ease(u / d); e = ease((u - .2) / .5)
    w = Water('home', 560); sky3(c, 'home', 560, t); moon3(c, 1560, 210, 74, 1.0)
    with light_('home', .88): w.draw(c, t, [(5, lambda c: penfront(c, 960, w.at(5, 960, t) + 60, lerp(760, 1180, k), t, .03 * math.sin(t * .9), (e, e), 1.0, smile=ease((u - 1.0) / .8), foam=.5))], over=lambda c, i: path_of_light(c, w, 960, t, .5, .7, 'FFD66A') if i == 7 else None)
    vignette(c, .42)
def s_left7(c, t, u, d):
    """Two cut ends, one knot."""
    k = ease((u - .2) / .9)
    with light_('home', .92):
        with Look(c, CX, 540, 1.0 + .06 * u / d): sky3(c, 'home', 700, t); Water('home', 700).draw(c, t); knot3(c, 960, 470, 300, k)
    glow(c, 960, 470, 700, rgb('FFE9B0'), .20 * k); vignette(c, .46)
T_WINK = S1('n7f') + 2.45
def s_end(c, t, u, d):
    """She never left him. She winks."""
    k = ease(u / 5.0); e = 1 - ease((t - T_WINK) / .16) * (1 - ease((t - T_WINK - .42) / .18)); z = lerp(1.42, 1.0, k)
    with Look(c, lerp(860, 960, k), lerp(560, 540, k), z, box=(0, 0, W, H)): parade(c, t, wink=e, wave=t > S1('n7f') + 1.0)
    soundrings(c, lerp(782, 735, k), lerp(725, 690, k), t, [b for b in BELL if b[2] == 'end'], 20, 420, 1.6, rgb('FFE9B0'), 6, .7); vignette(c, .40); fade_out(c, u, d, .9)

f = lambda k, i, o=0.0: A(k, i) + o
SHOTS_C = [(CS[4], card4), (f('n4a', 3, -.10), s_fog), (S0('n4b') - .12, s_noise), (f('n4b', 19, -.12), s_whistle), (f('n4b', 27, -.14), s_scared), (S0('n4c') - .12, s_voice), (S0('n4d') - .15, s_roof), (S0('n4e') - .12, s_nostep), (S0('n4f') - .12, s_lost), (f('n4f', 14, -.14), s_coming4), (S0('n4g') - .12, s_outswim), (f('n4g', 10, -.12), s_pullin), (f('n4g', 16, -.12), s_pump4), (f('n4g', 22, -.12), s_hat), (S0('n4h') - .14, s_away), (f('n4h', 13, -.30), s_floor),
    (CS[5], card5), (f('n5a', 2, -.10), s_sock), (S0('n5b') - .12, s_salt5), (f('n5b', 13, -.12), s_drink), (f('n5b', 20, -.12), s_fill), (S0('n5c') - .12, s_best), (S0('n5d') - .12, s_waves), (f('n5d', 8, -.12), s_steady), (f('n5d', 19, -.12), s_floor5), (S1('n5d') + .25, s_flip), (S0('n5e') - .45, s_ceiling), (S0('n5f') - .12, s_swim), (f('n5f', 3, -.12), s_pullstrap), (f('n5f', 16, -.12), s_clear), (S0('n5g') - .15, s_boots), (f('n5g', 14, -.12), s_hole), (S0('n5h') - .12, s_behind), (S0('n5i') - .12, s_over), (f('n5i', 12, -.10), s_shut), (S0('n5k') - .15, s_shelter), (f('n5k', 8, -.12), s_lee), (f('n5k', 16, -.12), s_safe5),
    (CS[6], card6), (f('n6a', 2, -.10), s_feet), (f('n6a', 15, -.12), s_soft), (f('n6a', 25, -.12), s_pumping), (S0('n6b') - .12, s_bump), (S0('n6c') - .12, s_hisrope), (f('n6c', 11, -.12), s_yourrope), (S0('n6d') - .15, s_checks), (S0('n6e') - .15, s_best6), (S0('n6f') - 1.35, s_floats), (S0('n6g') - .12, s_rule), (f('n6g', 20, -.12), s_half), (S0('n6h') - .12, s_jumped), (f('n6h', 6, -.14), s_stepup), (S0('n6i') - .18, s_fridge6), (S0('n6j') - .12, s_replay), (S0('n6k') - .12, s_finger), (f('n6k', 11, -.55), s_salty), (S0('n6l') - .12, s_dry), (S0('n6m') - .25, s_sorry6), (S0('g2') - .12, s_radio6), (S0('n6n') - .12, s_threetimes), (f('n6n', 14, -.12), s_harbor), (S0('n6o') - .15, s_this),
    (S0('n7a') - .12, s_sun), (f('n7a', 9, -.14), s_breakfast), (S0('r2') - .30, s_captain), (S0('n7b') - .22, s_nothanks), (S0('n7c') - .45, s_tow), (f('n7c', 12, -.12), s_bell7), (f('n7c', 23, -.12), s_light7), (S0('n7d') - .15, s_month), (f('n7d', 19, -.14), s_sixnights), (S0('n7d2') - .15, s_unless), (S0('n7e') - .30, s_left7), (S0('n7f') - .25, s_end)]
