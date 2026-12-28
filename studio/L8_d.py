"""Long 8, shots of July to November: good mornings into nothing, a hand on a plug, a flower that turns away, seventy-one days in one sentence, a sun that belongs to both of them for four days, and a night that is not his."""
from L8_c import *
ONE = (True, False)      # June's boots after the bear: one, and a striped sock

def card5(c, t, u, d): card8(c, t, u, d, lambda c: plain8(c, 'aur8', 640, t, turn=turn8(t), aur=.55), 'tired', 'JULY')
def e_anyway(c, t, u, d):
    """The same two words, every day at seven, into a radio that says nothing."""
    q0 = A('n5a', 2) - .15; n = max(0, min(3, int((t - q0) / ((S0('n5a') + d - .1 - q0) / 4)))) if t > q0 else 0; f = (t - q0) / ((S0('n5a') + d - .1 - q0) / 4) % 1 if t > q0 else .5
    with Look(c, 1130, 470, 1.62): himroom(c, t, 1, .46, out=False, showbed=False, mic=False, cal=None, clock_=420)
    X, Y, r = 1420, 470 + 12 * (1 - ease(f * 6)), 178
    if n == 1: rr(c, X - 330, Y + 150, 660, 900, 200); fill_stroke(c, rgb('2F6FD0'), 18); [(rr(c, X - 250 + 150 * i, Y + 300 + 120 * (i % 2), 74, 74, 12), fillc(c, 'FFF1DC', .9)) for i in range(4)]; rr(c, X - 116, Y + 150, 232, 74, 34); fill_stroke(c, mix(TEAL, INK, .22), 18); head(c, X, Y, r, mood='sleepy' if False else 'tired', look=(-1, 0), talk=.8 * abs(math.sin(t * 13)) * (f < .6), tilt=-.10); mic8(c, X - 200, Y + 190, 120, -.3, (980, 960), 1); disc(c, X - 188, Y + 228, 44); fill_stroke(c, EMBER, 16)
    else: bust(c, X, Y, r, t, hands=((-.62, 1.35), (1.1, 3.1) if n != 3 else (.75, .90)), bends=(1, -1), pack=False, mood=('happy', 'calm', 'smug', 'calm')[n], look=(-1, 0), tilt=(0, 0, -.08, .22)[n], talk=.8 * abs(math.sin(t * 13)) * (f < .6)); mic8(c, X - .62 * r, Y + 1.35 * r - 46, 120, -.2, (980, 960), 1); hat8(c, X, Y, r, .9) if n == 2 else None
def e_wait(c, t, u, d):
    """He waits, to be polite. She answers at once."""
    a = S0('j13'); tk = talk('j13', t); hop = 34 * math.sin(math.pi * clamp((t - a) / .45)); nod = t > S1('j13') + .30
    def top(c): himroom(c, t, 1, .48, him=HB(1300), clock_=421, mic=True, front=lambda c: hero(c, 1300, FL8 + 8, HS, pack=False, facing=-1, mood='calm' if not nod else 'sad', look=(-1, 0) if not nod else (0, .6), hands=((-.05, .11), (.03, .12)), lean=-.07 if not nod else 0, blink=bl(t)))
    def bot(c): juneroom(c, t, clock_=421, mic=True, mid=lambda c: june8(c, 1300, FL8 + 8 - hop, HS, t, facing=-1, boots=ONE, mood='calm' if t < a - .1 else 'laugh' if t < S1('j13') + .3 else 'happy', look=(-1, 0), talk=tk, hands=((-.18, .05), (.17, .17)) if t < a - .1 else ((-.24, -.22), (.24, -.22)) if t < S1('j13') + .3 else ((-.05, .11), (.03, .12)), blink=bl(t, 1)))
    twin8(c, t, top, bot, .68, x=1150, band=30)
    if tk > .05:      # where it stops
        for i in range(3): v = (t * 2.0 + i / 3) % 1; c.new_path(); c.arc(800, 770, 60 + 90 * v, -math.pi * .8, -math.pi * .2); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(1, .45, .55, (1 - v) * .9); c.stroke()
def e_light(c, t, u, d):
    """The one with the lighthouse that walks."""
    wallcircle8(c, t, 960, 430, 420); v = clamp((t - A('n5b', 7) + .3) / (A('n5b', 13) - A('n5b', 7) + .3)); x = lerp(560, 1290, v); line(c, [(520, 640), (1400, 640)], 26, rgb(PUP)); pup_light8(c, x, 486, 460, t, t * 7); hands8(c, 960, 862, 300, t)
def e_booth(c, t, u, d):
    wallcircle8(c, t, 960, 430, 420); pup_booth8(c, 940, 470, 410, t, 1.0 if (t * 1.6) % 1 < .62 else 0); hands8(c, 960, 862, 300, t + 2)
def e_iris(c, t, u, d):
    """And out."""
    a = A('n5b', 25) + .05; k = 1 - ease((t - a) / .45); wallcircle8(c, t, 960, 430, 420); poly(c, [(300, 627), (1012, 627), (1034, 700), (1016, 780), (1050, 1100), (300, 1100)]); fillc(c, PUP); st = min(1.0, u / .7); pup_light8(c, lerp(760, 965, ease(st)), 486, 460, t, 1.9 + 4 * st if st < 1 else 1.9 + 4 + .25 * math.sin(t * 9))
    if k < 1: c.push_group(); c.set_source_rgb(.02, .015, .05); c.paint(); c.set_operator(cairo.OPERATOR_CLEAR); disc(c, 1010, 500, 760 * k * k + .1); c.fill(); g = c.pop_group(); c.set_source(g); c.paint()
    if k < .1: q = pop(t, a + .55, .2); [(oval(c, 960 + s * 74, 500, 26, 40 * q), fillc(c, PAPER), curve(c, f'M{960 + s * 74 - 44 * s} {428 + 8 * s} L{960 + s * 74 + 44 * s} {414 + 14 * s}', 15, 'FFF1DC')) for s in (-1, 1)] if q > .02 else None
def e_no(c, t, u, d):
    """You can't stop there."""
    sh = 7 * math.sin(t * 43); R = random.Random(3); X, Y, r = 960 + sh, 470, 200
    with Look(c, 640, 560, 1.5): juneroom(c, t, out=False, curtain=1, leak=.5, dark=.62, tint=(.07, .07, .28), sunbeam=0, clock_=-1, cal=None, showbed=False, holes=[hole(640, 520, 520, .45)])
    jbust8(c, X, Y, r, t, hands=((-1.05, -.35), (1.05, -.35)), bends=(1, -1), mood='shock' if t < A('j14', 4) - .1 else 'cross', talk=talk('j14', t), look=(0, .1), phones=1)
    c.save(); rr(c, X - 520, 880, 1040, 400, 90); fill_stroke(c, rgb('FF9FB6'), 18); [(disc(c, X - 400 + 200 * i, 980, 30), fillc(c, 'FFF6E4', .9)) for i in range(5)]; c.restore()
    for i in range(22):      # popcorn
        a, v0, w = R.uniform(-2.6, -.55), R.uniform(620, 1150), R.uniform(-5, 5); q = u - .10
        if q > 0: x, y = 960 + math.cos(a) * v0 * q, 860 + math.sin(a) * v0 * q + 900 * q * q; [(disc(c, x + 13 * math.cos(w * q + j * 2.1), y + 13 * math.sin(w * q + j * 2.1), 15), fill_stroke(c, rgb('FFF3C9'), 6)) for j in range(3)] if y < H + 40 else None
def e_knock(c, t, u, d):
    """He knocks, and does not hear that she does it, too."""
    uj = knocku(t, 'june'); knockpair(c, t, u, lin(u, d, 1.0, 1.05), him_kw=dict(mood='calm' if knocku(t, 'him') > 9 else 'sad', look=(.4, .8) if t < S1('n5c') + 1.0 else (.6, .9)), june_kw=dict(mood='sad' if uj > 9 else 'happy', boots=ONE))
def gaugeface(c, x, y, r, v, t):
    """The fuel gauge. v: 0 empty, 1 full."""
    disc(c, x, y, r); fill_stroke(c, rgb('3C4468'), 18); disc(c, x, y, r * .86); fill_stroke(c, rgb('FFF6E4'), 12); a0, a1 = math.pi * 1.12, math.pi * 1.88
    c.new_path(); c.arc(x, y + r * .12, r * .62, a0, a0 + .16 * (a1 - a0)); c.set_line_cap(cairo.LINE_CAP_BUTT); c.set_line_width(r * .16); c.set_source_rgb(*rgb('E23B3B')); c.stroke(); [line(c, [(x + r * .72 * math.cos(q), y + r * .12 + r * .72 * math.sin(q)), (x + r * .54 * math.cos(q), y + r * .12 + r * .54 * math.sin(q))], r * .035, INK) for q in [a0 + (a1 - a0) * i / 8 for i in range(9)]]; text(c, 'E', x - r * .52, y + r * .36, r * .30, rgb('E23B3B')); text(c, 'F', x + r * .52, y + r * .36, r * .30, INK); text(c, 'FUEL', x, y + r * .58, r * .20, INK)
    a = a0 + (a1 - a0) * v; line(c, [(x, y + r * .12), (x + r * .60 * math.cos(a), y + r * .12 + r * .60 * math.sin(a))], r * .085, INK); line(c, [(x, y + r * .12), (x + r * .58 * math.cos(a), y + r * .12 + r * .58 * math.sin(a))], r * .040, EMBER); disc(c, x, y + r * .12, r * .10); fill_stroke(c, rgb('3C4468'), 9)
def e_gauge(c, t, u, d):
    v = path8([(S0('n5d') - .2, .46), (A('n5d', 5), .22), (S1('n5d'), .05), (S1('n5d') + 5, .05)])(t) if False else lerp(.42, .055, ease(u / 2.2)) + .010 * math.sin(t * 13)
    with Look(c, 1700, 560, 1.7): himroom(c, t, 0, .66, out=False, showbed=False, mic=False, heat=.65 + .25 * math.sin(t * 17) * (math.sin(t * 5) > 0), cal=None, holes=[hole(1560, 560, 520, .55)])
    X, Y, r = 520, 500, 185; lantern(c, 850, 900, 250, 1); glow(c, 850, 800, 620, rgb('FFB45A'), .45); bust(c, X, Y, r, t, hands=((-1.1, 3.1), (1.35, 1.5)), bends=(1, 1), pack=False, mood='calm' if u < 1.2 else 'sad', look=(1, -.1), blink=bl(t)); gaugeface(c, 1290, 450, 330, v, t)
def toaster8(c, x, y, s, t=0.0, rot=0.0, toast=0.0):
    with At(c, x, y, s, rot): [(rr(c, dx - .16, -.62 - .28 * toast, .32, .50, .08), fs(c, 'D9984E', .035), rr(c, dx - .11, -.57 - .28 * toast, .22, .40, .05), fl8(c, 'F2C078')) for dx in (-.24, .24)] if toast > .02 else None; curve(c, 'M.55 .20 C.95 .30 .80 .62 1.15 .60', .07, INK); rr(c, -.62, -.36, 1.24, .80, .20); fs(c, 'C9D3EC', .055); rr(c, -.46, -.36, .92, .10, .03); fs(c, '3C4468', .035); rr(c, .44, -.10, .10, .22, .03); fs(c, 'E23B3B', .035); [(rr(c, k * .42 - .10, .42, .20, .10, .03), fs(c, '3C4468', .035)) for k in (-1, 1)]; line(c, [(-.44, -.12), (-.44, .20)], .06, (1, 1, 1), .8)
def e_off(c, t, u, d):
    """Everything goes that is not keeping him alive."""
    K = (A('n5d', 19) - .15, A('n5d', 21) - .15); dn = [ease((t - q - .42) / .20) for q in K]; lv = sum(dn)
    with Look(c, 1200, 470, 1.55): himroom(c, t, 1 - .30 * lv, .46 + .12 * lv, out=False, showbed=False, mic=False, cal=None, toaster=False, ball=0)
    if dn[1] < .5 and t > K[1]: dots8(c, t, .8 * (1 - dn[1]), 0, -40, W, 900)
    X, Y, r = 960, 350, 170; it = 0 if t < K[1] else 1; q = K[it]; kk = pop(t, q, .22); y = lerp(560, 930, dn[it]); hold = t > q and dn[it] < .4; bust(c, X, Y, r, t, hands=((-.95, 1.55), (.95, 1.55)) if hold else ((-1.3, 2.1), (1.3, 2.1)), pack=False, front=(False, False), mood='sad', look=(0, .7), blink=bl(t))
    c.rectangle(540, 800, 840, 60); fillc(c, '8A5636')
    if t > q and dn[it] < .99: toaster8(c, X, y, 250 * min(1, kk), t, .04 * math.sin(t * 6), 0) if it == 0 else (line(c, [(X, y - 230), (X, y - 120)], 9, INK), mirror8(c, X, y, 130 * min(1, kk), t))
    j = 10 * max(math.exp(-max(0, t - K[i] - .58) * 9) * (t > K[i] + .58) for i in (0, 1))
    with At(c, 960, 1000 + j, 1): sv(c, 'M-440 -200 L440 -200 L410 180 L-410 180 Z'); fill_stroke(c, rgb('D9A066'), 18); sv(c, 'M-440 -200 L-560 -120 L-530 -80 L-428 -150 Z'); fill_stroke(c, rgb('C98A4E'), 15); sv(c, 'M440 -200 L560 -120 L530 -80 L428 -150 Z'); fill_stroke(c, rgb('C98A4E'), 15); text(c, 'OFF', 0, -106, 88, rgb('6A3E22'))
def e_radio(c, t, u, d):
    """Last on the list."""
    with Look(c, 1060, 490, lin(u, d, 1.95, 2.10)): himroom(c, t, .4, .62, out=False, showbed=False, mic=False, cal=None, clock_=-1, web=1.0, toaster=False, wallextra=lambda c: tally8(c, 71, 930, 226, 22, 30, 'FFF1DC', .9), holes=[hole(1240, 640, 420, .4)])
    X, Y, r = 1590, 520, 178; bust(c, X, Y, r, t, hands=((-1.15, 2.7), (1.1, 3.1)), bends=(1, -1), pack=False, mood='sad', look=(-1, .1), blink=bl(t))
def e_bye(c, t, u, d):
    uh = knocku(t, 'him')
    with Look(c, 1160, 610, lin(u, d, 1.45, 1.55)): himroom(c, t, 0, .72, clock_=1290, cal=None, toaster=False, web=1.0, mic=True, holes=[hole(1330, 790, 420, .72), hole(1440, 850, 260, .5)], front=lambda c: (lantern(c, 1440, FL8 + 22, 130, 1), glow(c, 1440, FL8 - 40, 420, rgb('FFB45A'), .40), kneel(c, 'him', 1180, t, mood='sad', look=(.4, .8) if t < S0('n5f') + 1.5 or t > A('n5f', 4) - .4 else (0, 0), talk=0), knock8(c, 1242, 934, 90, uh)))
def e_plug(c, t, u, d):
    """The plug, and a mitten that does not want to."""
    g = at_(t, A('n5f', 15) - .1, .5); pl = 26 * at_(t, T_PLUG + .3, 1.2) + 2.5 * math.sin(t * 29) * g; c.set_source_rgb(*rgb('4A3048')); c.paint(); glow(c, 760, 900, 900, rgb('FFB45A'), .35); [line(c, [(q, 0), (q + 40, H)], 6, rgb('3A2538'), .8) for q in range(120, 1900, 330)]
    curve(c, f'M{930 - pl} 520 C700 520 560 620 470 460 C400 330 300 120 260 -40', 58, INK); curve(c, f'M{930 - pl} 520 C700 520 560 620 470 460 C400 330 300 120 260 -40', 30, '5B6688')
    rr(c, 1310, 270, 90, 500, 24); fill_stroke(c, rgb('FFF6E4'), 18); c.rectangle(1400, -20, 600, H + 40); fillc(c, '3A2538'); line(c, [(1400, -20), (1400, H + 20)], 18, INK); [(c.rectangle(1240 - pl, 470 + 60 * i, 100, 30), fill_stroke(c, rgb('E9EEF8'), 11)) for i in (0, 1)]; rr(c, 900 - pl, 400, 350, 240, 60); fill_stroke(c, rgb('5B6688'), 20); [line(c, [(1130 + 40 * i - pl, 440), (1130 + 40 * i - pl, 600)], 14, rgb('3C4468')) for i in range(3)]; rr(c, 1330, 290, 70, 460, 18); fill_stroke(c, rgb('FFF6E4'), 14)
    y = lerp(1180, 640, g); mitt8(c, 1010 - pl, y, 330, .08, thumb=1); 
    if g > .5:      # fingers in front of the plug
        with At(c, 1010 - pl, y, 330, .08): rr(c, -.36, -.56, .72, .40, .18); fs(c, EMBER, .070)
def e_turn(c, t, u, d):
    """And the flower turns away."""
    with Look(c, 1040, 356, lin(u, d, 1.88, 1.96)): himroom(c, t, 0, .56, out=False, showbed=False, mic=False, clock_=-1, cal=None, web=0, holes=[hole(CANX, 200, 330, .75), hole(1130, 520, 420, .45)])
    X, Y, r = 1560, 560, 190; bust(c, X, Y, r, t, hands=((-.9, 3.0), (1.1, 3.1)), pack=False, mood='sad', look=(-1, -.3), blink=bl(t, .8))
def e_knob(c, t, u, d):
    """The ribbon gets tight."""
    with Look(c, KNOB8[0] - 20, KNOB8[1] - 34, lin(u, d, 3.5, 3.9)): himroom(c, t, 0, .40, out=False, showbed=False, mic=False, clock_=-1, cal=None, holes=[hole(KNOB8[0], KNOB8[1], 260, .8)])
def dawnview(c, t, k=1.0):
    """The first light: a thin orange line."""
    hview(c, t, 'glow8'); glow(c, 0, 30, 130, rgb('FF8A3C'), .55 * k); line(c, [(-160, 9), (160, 9)], 5, rgb('FFC86A'), .9 * k)
def e_window(c, t, u, d):
    z = lin(u, d, 1.42, 1.54)
    with Look(c, 700, 390, z): himroom(c, t, 0, .66, out=False, view=lambda c: dawnview(c, t), frost=.18, showbed=False, clock_=-1, mic=False, holes=[hole(WINX, WINY, 420, .85), hole(870, 420, 300, .55), hole(1010, 590, 260, .5)], mid=lambda c: hero(c, 1010, FL8 + 8, HS, pack=False, facing=-1, mood='shock', look=(-1, -.3), hands=((-.17, .17), (.17, .17))))
    screen(c, 960 + (WINX - 700) * z, 540 + (WINY - 390) * z, 900, 'FF8A3C', .30, .2)
def e_voice(c, t, u, d):
    """And then the radio says something."""
    tk = talk('j15', t); v = t > S0('j15') - .05; hs = t > S1('n5h') + .75
    with Look(c, 1110, 396, 1.62): himroom(c, t, 0, .58, out=False, showbed=False, mic=False, clock_=-1, cal=None, talk=tk, radio_on=1, holes=[hole(1180, 560, 700, .42 + .3 * tk)])
    X, Y, r = 1500, 500 - 26 * math.exp(-max(0, t - S0('j15')) * 5) * v, 195; bust(c, X, Y, r, t, hands=((-1.45, 2.5), (1.1, 3.1)) if not v else ((-1.3, .85), (1.3, .85)), bends=(1, -1) if not v else (-1, 1), pack=False, mood='sad' if not v else 'shock', look=(0, .5) if not hs else (-1, .1), blink=0)
    if v: waves8(c, 960 + (RADX - 1110) * 1.62, 540 + (560 - 396) * 1.62, t, max(.25, tk), r=170)
def e_still(c, t, u, d):
    """June, on day seventy-one of explaining a knob."""
    X, Y, r = 880, 560, 200
    with Look(c, 1010, 460, 1.5): juneroom(c, t, out=False, showbed=False, mic=False, clock_=-1, cal=None, view=lambda c: jview(c, t, bear='sit', boot=True), wallextra=lambda c: [poster8(c, *q) for q in ((742, 262, 200, -.08), (1180, 262, 200, .05), (1452, 330, 210, -.05), (1690, 420, 200, .08))])
    f = t > A('j15', 11) - .05; jbust8(c, X, Y, r, t, hands=((-.80, .92), (1.25, 1.75) if not f else (1.75, .70 + .06 * math.sin(t * 9))), bends=(-1, 1), mood='flat', talk=talk('j15', t) * .8, look=(0, 0) if not f else (.7, -.2), tilt=-.16, blink=1 if (u % 2.3) < .16 else 0); c.rectangle(-20, 900, W + 40, 240); fill_stroke(c, rgb('E9A978'), 14); mic8(c, 1330, 860, 130, 1.2, (1700, 1100), 1)
def e_june(c, t, u, d):
    a, b = A('n5i', 2), S0('j16'); tk = talk('j16', t)
    def top(c): himroom(c, t, 0, .56, clock_=-1, cal=None, mic=False, showbed=False, holes=[hole(1330, 620, 520, .70)], mid=lambda c: hero(c, 1330, FL8 + 8, HS, pack=False, facing=-1, lean=-.16, mood='shock' if t < S0('j16') + .3 else 'happy', look=(-1, 0), hands=((-.20, -.02), (-.14, .05)), talk=.7 if a < t < a + .32 else 0))
    def bot(c): juneroom(c, t, clock_=-1, cal=None, mic=False, showbed=False, mid=lambda c: june8(c, 1330, FL8 + 8 - (30 * math.sin(math.pi * clamp((t - a - .45) / .35))), HS, t, facing=-1, boots=ONE, mood='flat' if t < a + .4 else 'shock' if t < b + .75 else 'happy', look=(-1, 0), talk=tk, hands=((-.20, .02), (-.02, .14)) if t < a + .4 else ((-.24, -.20), (.24, -.20)) if t < b - .1 else ((-.20, -.02), (-.14, .05)), tilt=.16 if t < a + .4 else 0))
    twin8(c, t, top, bot, .98, x=1190, band=30, z=lin(u, d, 1.0, 1.05))
def e_hi(c, t, u, d):
    """Oh. Hi."""
    b = S0('j16'); X, Y, r = 960, 520 - 60 * math.sin(math.pi * clamp(u / .5)) * (u < .5), 205; soft = t > A('j16', 1) - .25; tk = talk('j16', t); q = clamp((t - b - .5) / .6)
    with Look(c, 1040, 470, 1.6): juneroom(c, t, out=False, showbed=False, mic=False, clock_=-1, cal=None, wallextra=lambda c: [poster8(c, *p) for p in ((742, 262, 200, -.08), (1452, 330, 210, -.05))])
    jbust8(c, X, Y, r, t, hands=((-1.25, 2.2), (1.25, 2.2)) if not soft else ((-.46, 1.62), (.46, 1.62)), bends=(1, -1), mood='shock' if not soft else 'happy' if t > S1('j16') + .15 else 'calm', talk=tk, look=(.5, 0) if t < b - .1 else (0, 0), tilt=.05 * q)
    if soft: v = ((u - 1.9) * .55) % 1; tx, ty = X - r * .52, Y + r * .30 + 52 * v; k = pop(t, A('j16', 1) + .35, .3) * (1 - .6 * v); (sv(c, f'M{tx} {ty} C{tx + 13} {ty + 20} {tx + 11} {ty + 32} {tx} {ty + 33} C{tx - 11} {ty + 32} {tx - 13} {ty + 20} {tx} {ty} Z'), fill_stroke(c, rgb('BFE8FF'), 5)) if k > .3 else None
def mega8(c, x, y, s, rot=0.0):
    with At(c, x, y, s, rot): sv(c, 'M-.30 -.14 L.62 -.46 L.62 .46 L-.30 .14 Z'); fs(c, 'FF6F96', .07); oval(c, .62, 0, .12, .46); fs(c, 'FFF6E4', .06); rr(c, -.48, -.16, .22, .32, .06); fs(c, '3C4468', .06)
def e_there(c, t, u, d):
    """She was there. Every day."""
    i = min(3, int(u / d * 4)); f = (u / d * 4) % 1; X, Y, r = 760, 490 + 14 * (1 - ease(f * 6)), 178
    with Look(c, 1040, 470, 1.55): juneroom(c, t, out=False, showbed=False, mic=False, clock_=-1, cal=None, wallextra=lambda c: (tally8(c, (12, 29, 44, 63)[i], 1190, 70, 12, 32), poster8(c, 742, 262, 200, -.08)))
    if i == 0: jbust8(c, X, Y, r, t, hands=((-1.1, 3.0), (1.15, .75)), bends=(1, 1), mood='laugh', talk=.9, look=(.6, 0)); mega8(c, X + 1.45 * r, Y + .55 * r, 210, .02)
    elif i == 1: jbust8(c, X, Y, r, t, hands=((-1.35, -.9), (1.35, -.9)), bends=(-1, 1), mood='happy', talk=.6, look=(0, 0), front=(True, True)); rr(c, X - 330, Y - 480, 660, 190, 20); fill_stroke(c, PAPER, 15); text(c, 'VOLUME!', X, Y - 344, 122, rgb('E23B3B'))
    elif i == 2: b = abs(math.sin(t * 13)); jbust8(c, X, Y, r, t, hands=((-.16, 2.55 + .3 * b), (.10, 2.0 + .3 * b)), bends=(1, -1), mood='cross', look=(0, .8)); line(c, [(X - 14, Y + 40 + 60 * b), (X - 14, H + 40)], 34, INK); line(c, [(X - 14, Y + 40 + 60 * b), (X - 14, H + 40)], 17, rgb('D9A066')); [(disc(c, X + (-.16 if s < 0 else .10) * r, Y + (2.55 if s < 0 else 2.0) * r + .3 * b * r, r * .30), fill_stroke(c, rgb(SKINJ), 14)) for s in (-1, 1)]
    else: c.save(); c.translate(0, 190); jbust8(c, X, Y, r, t, hands=((-.85, 1.0), (1.0, 1.5)), bends=(-1, 1), mood='asleep', talk=.25 * max(0, math.sin(t * 3)), tilt=.30, look=(0, 0)); c.restore(); c.rectangle(-20, 900, W + 40, 240); fill_stroke(c, rgb('E9A978'), 14); zzz8(c, X + 230, Y + 60, t, 1.2)
    label8(c, f'DAY {(12, 29, 44, 63)[i]}', 1500, 190, 70, 1, SUN)
def e_antenna(c, t, u, d):
    """You climbed an antenna."""
    k = pop(t, A('j17', 3) - .15, .28)
    with Look(c, 1010, 460, 1.5): juneroom(c, t, out=False, showbed=False, mic=False, clock_=-1, cal=None)
    X, Y, r = 620, 480, 190; jbust8(c, X, Y, r, t, hands=((-1.15, 2.9), (2.15, 1.55) if k > .1 else (1.1, 3.0)), bends=(1, 1), mood='flat', talk=talk('j17', t), look=(0, 0), blink=1 if (u % 2.6) < .15 else 0)
    if k > .02:
        with At(c, 1370, 500, k, .04 + .01 * math.sin(t * 2)):      # her drawing of it
            rr(c, -330, -390, 660, 780, 14); fill_stroke(c, rgb('FFFBF0'), 14); ln8 = lambda P, col='3A4A86', w=11: line(c, P, w, rgb(col)); ln8([(-290, 300), (290, 300)]); ln8([(-60, 300), (0, -170), (60, 300)]); [ln8([(-60 + 60 * v, 300 - 470 * v), (60 - 60 * (v + .18), 300 - 470 * (v + .18))]) for v in (0, .2, .4, .6)]; ln8([(-150, -200), (150, -200)]); disc(c, 70, -110, 44); c.set_source_rgb(*rgb('3A4A86')); c.set_line_width(11); c.stroke(); sv(c, 'M26 -128 C30 -180 110 -180 114 -130 L150 -122'); c.set_source_rgb(*rgb('FF6438')); c.set_line_width(16); c.stroke(); ln8([(70, -66), (60, 30)]); ln8([(66, -30), (10, -10)]); ln8([(60, 30), (20, 90)]); ln8([(60, 30), (90, 96)]); [ln8([(-230 + 40 * i, -300 + 130 * (i % 3)), (-250 + 40 * i, -270 + 130 * (i % 3))], '8FC4E8', 9) for i in range(13) if abs(-230 + 40 * i) > 90]; text(c, 'YOU', 175, -70, 62, rgb('E23B3B'), font='Patrick Hand', bold=True); text(c, '-100°', -190, 210, 74, rgb('3A4A86'), font='Patrick Hand', bold=True)
        jarm8(c, (X + r * .86, Y + r * 1.78), (X + 2.35 * r, Y + 1.55 * r), r, 1)
def e_volume(c, t, u, d):
    """The knob. The ribbon. The flower."""
    K = (A('j17', 15) - .1, S1('j17') + .25); i = sum(t > q for q in K); p = path8([(K[0] - .3, 0), (K[0] + .3, 1), (K[1], 1), (K[1] + .5, 2), (K[1] + 9, 2)])(t); P = [(1130, 500), KNOB8, (CANX, 200)]; j = min(1, int(p)); q = ease(p - j); fx, fy = lerp(P[j][0], P[j + 1][0], q), lerp(P[j][1], P[j + 1][1], q)
    with Look(c, 1090, 396, 1.6): himroom(c, t, 0, .44, out=False, showbed=False, mic=False, clock_=-1, cal=None, holes=[hole(1000, 520, 700, .5)])
    X, Y, r = 1530, 500, 190; sx, sy = 960 + (fx - 1090) * 1.6, 540 + (fy - 396) * 1.6; bust(c, X, Y, r, t, hands=((-1.1, 3.0), (1.1, 3.0)), pack=False, mood='calm' if i == 0 else 'shock' if i == 1 else 'cross', look=(clamp((sx - X) / 520, -1, 1) if i else (-.7), clamp((sy - Y) / 260, -1, 1) if i else 0)); g = 1 if i else 0
    if i == 1: c.new_path(); c.arc(sx, sy, 128, 0, 2 * math.pi); c.set_line_width(13); c.set_source_rgba(*SUN, .95); c.stroke()
def tale8(c, i, s=1.0):
    """What June drew when he told his stories. In a box from -1 to 1."""
    L_ = lambda P, col='3A4A86', w=.045: line(c, P, w, rgb(col)); F = lambda col: (fillc(c, rgb(col)))
    if i == 0: L_([(-.8, .55), (.8, .55)]); sv(c, 'M-.16 .22 L-.10 -.48 L.10 -.48 L.16 .22 Z'); fill_stroke(c, rgb('FFFFFF'), .045, rgb('3A4A86')); L_([(-.13, -.12), (.13, -.22)], 'E23B3B', .09); disc(c, 0, -.60, .11); fill_stroke(c, rgb('FFC83A'), .04, rgb('3A4A86')); L_([(-.06, .22), (-.26, .38), (-.18, .55)]); L_([(.06, .22), (.28, .34), (.36, .52)]); [L_([(k * .16, -.60), (k * .55, -.74)], 'FFC83A', .06) for k in (-1, 1)]
    elif i == 1: L_([(-.8, .55), (.8, .55)], 'D9A066'); rr(c, .06, -.45, .46, 1.0, .04); fill_stroke(c, rgb('FF8A7A'), .045, rgb('3A4A86')); L_([(-.42, .55), (-.42, -.25)], '6FC48A', .13); L_([(-.42, .16), (-.64, .16), (-.64, -.06)], '6FC48A', .10); disc(c, .29, -.05, .12); fill_stroke(c, rgb('FFFFFF'), .04, rgb('3A4A86')); text(c, 'RING', .30, -.56, .20, rgb('E23B3B'), font='Patrick Hand', bold=True)
    elif i == 2: rr(c, -.52, .05, 1.0, .36, .10); fill_stroke(c, rgb('FFC83A'), .045, rgb('3A4A86')); rr(c, -.26, -.20, .52, .30, .08); fill_stroke(c, rgb('BFE4F6'), .045, rgb('3A4A86')); [(disc(c, dx, .44, .13), fill_stroke(c, rgb('3A4A86'), .02)) for dx in (-.28, .26)]; [L_([(-.8 + .2 * j, -.7 + .13 * (j * 3 % 5)), (-.88 + .2 * j, -.58 + .13 * (j * 3 % 5))], '8FC4E8') for j in range(9)]
    elif i == 3: L_([(.05, .6), (.05, -.6)], 'B0774F', .06); sv(c, 'M.05 -.6 L.62 -.44 L.05 -.24 Z'); fill_stroke(c, rgb('FF6438'), .04, rgb('3A4A86')); disc(c, -.28, -.12, .16); fill_stroke(c, rgb('FFFFFF'), .045, rgb('3A4A86')); L_([(-.28, .04), (-.26, .34)]); L_([(-.27, .12), (.04, .04)]); L_([(-.26, .34), (-.38, .58)]); L_([(-.26, .34), (-.12, .58)]); [L_([(-.8, -.5 + .3 * j), (-.5, -.56 + .3 * j)], '8FC4E8') for j in range(4)]
    elif i == 4: sv(c, 'M-.6 .18 L.6 .18 L.40 .48 L-.44 .48 Z'); fill_stroke(c, rgb('E23B3B'), .045, rgb('3A4A86')); L_([(0, .18), (0, -.5)]); disc(c, 0, -.56, .10); fill_stroke(c, rgb('FFC83A'), .035, rgb('3A4A86')); curve(c, 'M-.85 .56 C-.6 .44 -.5 .68 -.25 .56 C0 .44 .1 .68 .35 .56 C.55 .46 .7 .66 .85 .56', .05, '4FA6E0')
    elif i == 5: disc(c, 0, -.08, .50); c.set_source_rgb(*rgb('3A4A86')); c.set_line_width(.045); c.stroke(); [(L_([(0, -.08), (.5 * math.cos(a), -.08 + .5 * math.sin(a))], w=.03), disc(c, .5 * math.cos(a), -.08 + .5 * math.sin(a), .09), fill_stroke(c, rgb(('FF6F96', 'FFC83A', '6FC48A')[j % 3]), .03, rgb('3A4A86'))) for j, a in enumerate([k * math.pi / 4 for k in range(8)])]; L_([(0, -.08), (-.3, .6)]); L_([(0, -.08), (.3, .6)])
    elif i == 6: poly(c, [(-.6, .5), (0, -.35), (.6, .5)]); fill_stroke(c, rgb('6FC48A'), .045, rgb('3A4A86')); poly(c, [(-.12, .5), (0, .05), (.12, .5)]); F('3A4A86'); disc(c, .55, -.5, .16); fill_stroke(c, rgb('FFE9A0'), .035, rgb('3A4A86'))
    else: [(rr(c, -.55, .28 - .30 * j, 1.1, .22, .04), fill_stroke(c, rgb(('FF8A7A', 'FFC83A', '8FC4E8')[j]), .04, rgb('3A4A86'))) for j in range(3)]; text(c, '?', 0, -.42, .46, rgb('E23B3B'), font='Patrick Hand', bold=True)
TALES = [(420, 250, -.06, 0), (690, 215, .05, 1), (965, 262, -.03, 2), (1240, 210, .06, 4), (1515, 262, -.05, 5), (1790, 218, .04, 6), (560, 520, .04, 7), (1650, 540, -.04, 3)]
def talewall(c, t, x0=0.0, new=0.0):
    c.set_source_rgb(*rgb('FFE7A6')); c.paint(); [line(c, [(q - x0, -20), (q - x0 + 30, H + 20)], 7, rgb('F2CF82')) for q in range(-100, 2600, 260)]
    for j, (x, y, ro, i) in enumerate(TALES):
        k = 1.0 if j < 7 else min(1.0, new); k = max(k, .001)
        if k > .02:
            with At(c, x - x0, y, k * 1.0, ro): rr(c, -122, -128, 260, 276, 8); fillc(c, INK, .22); rr(c, -130, -138, 260, 276, 8); fill_stroke(c, rgb('FFFBF0'), 9); c.save(); c.scale(116, 128); tale8(c, i); c.restore(); disc(c, 0, -124, 12); fill_stroke(c, EMBER, 5)
def e_wall(c, t, u, d):
    """Every single one."""
    x0 = lerp(-60, 210, ease(u / d)); talewall(c, t, x0, 0); X = 1180 - x0 * .3; jbust8(c, X, 640, 190, t, hands=((-1.0, 3.0), (1.1, 3.0)), bends=(1, -1), mood='happy', look=(-.6, -.8) if u < d * .5 else (.6, -.8), hat=0, blink=bl(t))
def e_sub(c, t, u, d):
    """A new one every Sunday."""
    k = pop(t, A('n5k', 9) + .15, .25); talewall(c, t, 210, k); X, Y, r = 1040, 610, 195; up = t > A('n5k', 9) - .1; jbust8(c, X, Y, r, t, hands=((-1.05, 3.0), (1.95, .15)) if up else ((-1.0, 3.0), (1.1, 3.0)), bends=(1, -1), mood='happy' if t < A('n5k', 14) else 'smug', look=(.8, -.4) if t < A('n5k', 13) else (0, 0), blink=bl(t))

# ---------------- morning ----------------
def roof8(c, x, y, s, t, mood='calm', look=(0, 0), wave=0.0, tod='pre8', **k):
    """The hut with him on the roof, in the parka, the flower next to him. x, y, s: as hut_out."""
    hut_out(c, x, y, s, 'him', t, win=.8, snow_=.5); ry = y - s * .905; ry2 = y - s * .955; flower8(c, x - s * .16, ry + s * .015, s * .50, 1, -clamp(k.pop('fd', 0)), t, ribbon=1.0) if False else flower8(c, x - s * .17, ry + s * .012, s * .50, 1, k.pop('fd', 0), t, ribbon=1.0)
    red8(c, x + s * .13, ry2 + s * .06, s * .52, hands=((-.20, .18), (.20, .18)) if wave < .02 else ((-.27, lerp(.18, -.24, wave)), (.27, lerp(.18, -.24, wave))), bends=(-1, 1) if wave > .02 else None, mood=mood, look=look, **k)
def f_light(c, t, u, d):
    """It goes round, and every time it is a tiny bit higher."""
    lap = u / d * 3.0; i = int(lap); f = lap - i; x = lerp(-700, 2620, f); up = -2.6 + .75 * lap; k = clamp(lap / 3); fd = clamp((x - 700) / 700, -1, 1)
    blend8(c, k, lambda c: plain8(c, 'glow8', 700, t, (x, up, 150), turn=turn8(t)), lambda c: plain8(c, 'pre8', 700, t, (x, up, 150)))
    with light_('pre8' if k > .5 else 'glow8'): [flag8(c, 1280 + 120 * j, 770 + 26 * j, 90 + 28 * j, t, .5, seed=j) for j in range(5)]; mast8(c, 1160, 760, 340, t, .5); roof8(c, 640, 960, 540, t, look=(fd, 0), fd=fd)
def f_wait(c, t, u, d):
    """Any second now."""
    k = ease(u / d); plain8(c, 'pre8', 820, t, (lerp(1650, 1420, k), lerp(-1.5, -1.05, k), 150))
    with light_('pre8', lerp(.92, 1.0, k)): flower8(c, 520, 1560, 1200, 1, .75, t); rbust8(c, 1010, 500, 205, t, hands=((-1.3, 3.2), (1.3, 3.2)), hood=0, mood='calm', look=(1, -.1), blink=bl(t, 2.2))
    screen(c, 1700, 760, 1300, 'FF9A52', .28 * k, .3)
def f_sun(c, t, u, d):
    """The twenty-first of September."""
    up = lerp(-1.25, .10, ease(u / 3.4)); k = ease((u - .5) / 2.6); X = 1420
    with Cam(c, lin(u, d, 1.10, 1.0), 1200, 660):
        blend8(c, k, lambda c: plain8(c, 'pre8', 660, t, (X, up, 120)), lambda c: plain8(c, 'sun8', 660, t, (X, up, 120)))
        with light_('sun8' if k > .5 else 'pre8'):
            [shadow8(c, x_, y_, L_, w, math.pi * .93, .30 * k, tod='sun8') for x_, y_, L_, w in ((560, 960, 900, 190), (1130, 760, 500, 12), (1310, 800, 420, 12))]; mast8(c, 1010, 706, 300, t, .5); [flag8(c, 1130 + 170 * j, 760 + 40 * j, 110 + 34 * j, t, .4, seed=j) for j in range(5)]; roof8(c, 560, 960, 560, t, mood='shock' if u < 1.4 else 'happy', look=(1, 0), fd=1, wave=ease((u - 1.5) / .5) * (1 - ease((u - 3.4) / .6)))
    glow(c, X, 640, 900 * k + 10, rgb('FFE9A0'), .50 * k)
def f_yours(c, t, u, d):
    plain8(c, 'sun8', 830, t, (1690, .15, 130)); lean = at_(t, A('m2', 4), .5)
    with light_('sun8'): flower8(c, 560, 1600, 1230, 1, .9, t, glow_=.3); rbust8(c, 1010, 500, 210, t, hands=((-1.3, 3.2), (1.3, 3.2)), hood=0, mood='happy', look=(1, -.1) if u < 1.7 else (0, 0), tilt=-.05 * lean, blink=bl(t, 1))
    glow(c, 1690, 800, 1000, rgb('FFE9A0'), .5)
def bothsky(c, t, xs, r=130, k=1.0, top='sun8', bot='neve8'):
    """The one sun on the edge: half of it on his side of the world, half on hers."""
    for ang, tod, xx, kind in ((0, top, xs, 's'), (math.pi, bot, W - xs, 'n')):
        c.save(); c.translate(960, 540); c.rotate(ang); c.rectangle(-1100, -700, 2200, 700); c.clip(); c.translate(-960, -540); sky8(c, tod, 540, t, (xx, 540, r)) ; c.restore()
def edge8(c, band=26):
    c.rectangle(0, 540 - band / 2, W, band); g = cairo.LinearGradient(0, 540 - band / 2, 0, 540 + band / 2); [g.add_color_stop_rgb(p, *rgb(q)) for p, q in ((0, 'FFF6E4'), (.24, 'F2C9B4'), (.30, '3A2A5E'), (.5, 'FF8A3C'), (.70, '3A2A5E'), (.76, 'E6A2B4'), (1, 'FFF0D0'))]; c.set_source(g); c.fill(); [line(c, [(0, 540 + s * band / 2), (W, 540 + s * band / 2)], 8, INK) for s in (-1, 1)]
def f_four(c, t, u, d):
    x = lin(u, d, 1230, 1500); bothsky(c, t, x); sun8(c, x, 540, 130); glow(c, x, 540, 700, rgb('FFE9A0'), .4); edge8(c); fd = 1
    for ang, who in ((0, 'him'), (math.pi, 'june')):
        c.save(); c.translate(960, 540); c.rotate(ang); c.translate(-960, -540 - 13); s_ = 1 if who == 'him' else -1; X = lambda q: 960 + s_ * (q - 960)
        with light_('sun8' if who == 'him' else 'neve8'): hut_out(c, X(300), 540, 330, who, t, win=.4, face=-s_); (flower8(c, X(700), 540, 250, 1, 1, t, ribbon=1), red8(c, X(560), 544, 270, hands=((-.18, .18), (.18, .18)), mood='happy', look=(1, 0))) if who == 'him' else june8(c, X(560), 544, 270, t, facing=-1, boots=ONE, mood='happy', look=(-1, 0), hands=((-.17, .18), (.17, .18)))
        c.restore()
def f_both(c, t, u, d):
    """You're looking at it. She's looking at it."""
    two = at_(t, A('m3', 23) - .15, .35); m = 960
    c.save(); c.rectangle(0, 0, m, H); c.clip(); plain8(c, 'sun8', 780, t, (m, .0, 150)); 
    with light_('sun8'): flower8(c, 170, 1420, 960, 1, .95, t, glow_=.3); rbust8(c, 520, 510, 190, t, hands=((-1.3, 3.2), (1.3, 3.2)), hood=0, mood='happy' if u > .5 else 'calm', look=(1, .1), blink=bl(t))
    c.restore(); c.save(); c.rectangle(m, 0, m, H); c.clip(); plain8(c, 'neve8', 780, t, (m, .0, 150), kind='n')
    with light_('neve8'): jbust8(c, 1400, 510, 190, t, hands=((-1.0, 3.1), (1.0, 3.1)), mood='happy' if two > .3 else 'calm', look=(-1, .1), blink=bl(t, 1.7), gold=.8)
    c.restore(); glow(c, m, 780, 700, rgb('FFE9A0'), .55); sun8(c, m, 780, 0.1); line(c, [(m, -20), (m, 600)], 12, PAPER); line(c, [(m, 960), (m, H + 20)], 12, PAPER)
def f_night(c, t, u, d):
    """It slides over the edge: his side gets the day, hers the night."""
    k = ease((u - .3) / (d - .9)); space8(c, t, turn8(t) * 2); sun8(c, 300, lerp(540, 700, k), 130); globe8(c, 1010, 500, 300, t, spin=80 + t * 9, sun=math.pi - .30 * k, lat=lerp(.0, -.46, k), huts=1.5, lit=(0, 1) if k > .35 else (0, 0)); a = pop(t, A('m4', 7), .3); label8(c, 'NIGHT', 1440, 150, 74, a, rgb('B9C6F2')); label8(c, 'DAY', 1440, 850, 74, pop(t, A('m4', 3), .3), SUN)
def f_fine(c, t, u, d):
    """I'm fine."""
    X, Y, r = 1000, 480, 195; e = t > S1('j19') + .10; dk = lerp(.40, .62, ease(u / d))
    with Look(c, 560, 470, 1.62): juneroom(c, t, out=False, tod='nlast8', dark=dk, tint=(.07, .045, .21), lamp=0, heat=1, clock_=-1, cal=None, radio_on=1, showbed=False, mic=False, view=lambda c: jview(c, t, 'nlast8', bear='sleep', boot=True), holes=[hole(WINX, WINY, 330, .6), hole(600, 480, 520, .55)])
    jbust8(c, X, Y, r, t, hands=((-.72, 1.5), (1.1, 3.0)), bends=(1, -1), mood='happy' if t < A('j19', 2) - .1 else 'calm' if t < S1('j19') - .05 else 'sad', talk=talk('j19', t), look=(0, 0) if t < A('j19', 6) - .1 or e else (-.8, -.1), blink=bl(t, .4)); mic8(c, X - .72 * r, Y + 1.5 * r - 52, 124, -.2, (640, 1000), 1)
def daywall(c): c.rectangle(-100, -200, 2700, 1100); fillc(c, 'FFD9A0', .34)
def f_floor(c, t, u, d):
    """All the light there is, and he looks at the floor."""
    dn = at_(t, A('m5', 10) - .1, .5); z = lerp(1.06, 1.36, dn); sx = lerp(-820, 420, (t * .21) % 1)
    with Look(c, 1150, lerp(488, 590, dn), z): himroom(c, t, 0, 0, sunbeam=.95, sunx=sx, view=lambda c: hview(c, t, 'day8'), clock_=(t * 260) % 720, cal=('OCT', None, 20), radio_on=1, vol=.85, grow=1, fd=.75, tie=False, canr=1.0, web=0, toaster=True, bed=1452, front=lambda c: sit(c, 1180, FL8 + 26, 350, t, hug=1.0 - dn * .9, mood='calm' if dn < .4 else 'sad', look=(0, .2) if dn < .4 else (0, 1), tilt=.05 * dn, blink=bl(t)), wallextra=daywall)
def f_plane(c, t, u, d):
    """Where to?"""
    plain8(c, 'day8', 700, t, (1700, 3.6, 80)); ask = A('m6', 9) - .05 < t < S1('m6'); tk = .8 * abs(math.sin(t * 12)) if A('m6', 9) < t < Z('m6', 10) else 0
    with light_('day8'):
        flag8(c, 1330, 760, 150, t, .8); c.new_path(); c.move_to(-40, 90); c.curve_to(500, 40, 940, 60, 1120, 150); c.curve_to(1180, 330, 1180, 760, 1120, 930); c.curve_to(900, 1010, 400, 1020, -40, 1000); c.close_path(); fill_stroke(c, rgb('F7F4EC'), 18); c.save(); c.new_path(); c.move_to(-40, 90); c.curve_to(500, 40, 940, 60, 1120, 150); c.curve_to(1180, 330, 1180, 760, 1120, 930); c.curve_to(900, 1010, 400, 1020, -40, 1000); c.close_path(); c.clip(); c.rectangle(-40, 760, 1300, 74); fillc(c, 'F0483C'); c.rectangle(-40, 850, 1300, 200); fillc(c, 'C9D0E0', .7); [(disc(c, 60 + 66 * i, 700, 6), fillc(c, '9AA6BE')) for i in range(17)]; c.restore()
        rr(c, 300, 150, 560, 800, 110); fill_stroke(c, rgb('2A3568'), 20); c.save(); rr(c, 300, 150, 560, 800, 110); c.clip(); glow(c, 580, 300, 500, rgb('6E7CC4'), .5); pilot8(c, 580, 470, 165, t, shades=1.0 if not ask else .0, hands=((-1.1, 2.9), (1.45, 1.6)), bends=(1, 1), mood='calm' if not ask else 'happy', look=(1, 0), talk=tk); c.restore(); rr(c, 300, 150, 560, 800, 110); c.set_source_rgb(*INK); c.set_line_width(20); c.stroke()
        X, Y, r = 1500, 500, 185; flower8(c, X - 1.55 * r, Y + 3.0 * r, 620, 1, .5, t, ribbon=1.0); rbust8(c, X, Y, r, t, hands=((-1.45, 2.45), (1.2, 3.2)), bends=(1, -1), hood=0, mood='happy' if not ask else 'calm', look=(-1, 0) if not ask or t < Z('m6', 10) + .15 else (0, -.7), blink=bl(t))
def f_sign(c, t, u, d, close=0):
    """Every direction there is."""
    k = path8([(A('m6', 11), 0), (A('m6', 13) + .1, 1), (A('m6', 18), 3.2), (A('m6', 21) + .2, 9), (S1('m6') + 9, 9)])(t); z = lin(u, d, 1.0, 1.06) if not close else lin(u, d, 1.62, 1.74)
    with Cam(c, z, 1180, 560 if not close else 380):
        plain8(c, 'day8', 760, t, (300, 4.2, 82))
        with light_('day8'):
            hut_out(c, 1720, 800, 250, 'him', t, win=0, smoke_=0); [flag8(c, 1500 - 90 * i, 806 + 10 * i, 66 + 10 * i, t, .8, seed=i) for i in range(4)]; plane8(c, 220, 830, 420, t, spin=1); shadow8(c, 1180, 940, 320, 26, .35, .22, tod='day8'); sign8(c, 1180, 950, 780, t, k=k); s_ = 400; x, y = 760, 960; look = (.6, -1); red8(c, x, y, s_, hands=((-.18, .16), (.23, .06)), mood='calm' if t < A('m6', 26) - .1 else 'happy', look=look, feet=((-.10, 0), (.10, 0))); flower8(c, x + s_ * .27, y - s_ * .30, s_ * .56, 1, .6, t, ribbon=1.0)
def f_north(c, t, u, d): f_sign(c, t, u, d, 1)

# ---------------- night two ----------------
def card6(c, t, u, d): card8(c, t, u, d, lambda c: plain8(c, 'nnight8', 640, t, turn=turn8(t), kind='n'), 'turn', 'NOVEMBER')
def northplain(c, t, hz=700, aur=.35, hut=(1200, 860, 330), win=1.0, bear=None, **k):
    plain8(c, 'nnight8', hz, t, turn=-turn8(t), aur=aur, kind='n')
    with light_('nnight8', .74): pole8(c, hut[0] - hut[2] * 1.15, hut[1] + 20, hut[2] * .42, t, broom=True); hut_out(c, *hut, 'june', t, win=win, **k); bear(c) if bear else None
def g_dark(c, t, u, d):
    with Cam(c, lin(u, d, 1.0, 1.22), 1130, 660): northplain(c, t, 620, .45, (1200, 770, 320), 1.0, lambda c: bear8(c, 790, 806, 250, t, 'sleep', prop='boot')); glow(c, 1130, 610, 260, rgb('FFC25A'), .35)
def g_call(c, t, u, d):
    """Good morning! Anybody?"""
    e = t > S1('j20') + .25; lo = at_(t, S1('j20') + .35, .6); X, Y, r = 760, 480 + 14 * lo, 180
    with Look(c, 1040, 470, lin(u, d, 1.55, 1.62)): juneroom(c, t, out=False, tod='nnight8', lamp=1, dark=.60, tint=(.07, .045, .21), clock_=420, cal=('NOV', None, 22), radio_on=1, showbed=False, mic=False, wallextra=lambda c: tally8(c, 59, 640, 60, 18), view=lambda c: jview(c, t, 'nnight8', bear=None))
    jbust8(c, X, Y, r, t, hands=((-1.1, 3.0), (.85, 1.55 + .5 * lo)), bends=(1, 1), mood='happy' if not e else 'sad', talk=talk('j20', t), look=(.5, 0) if not e else (.8, .3), blink=bl(t, .2)); mic8(c, X + .85 * r, Y + (1.55 + .5 * lo) * r - 52, 116, .25, (1090, 900), 1)
def canmark(c):
    """Where the can stood: a ring on the desk."""
    oval(c, CANX, DESK8 + 12, 52, 9); c.set_source_rgba(*rgb('7A4A26'), .75); c.set_line_width(6); c.stroke()
def emptyroom(c, t, **k):
    q = dict(sunbeam=.95, sunx=lerp(-820, 420, (t * .10 + .35) % 1), view=lambda c: hview(c, t, 'day8', flags=True), clock_=420, cal=('NOV', None, 9), radio_on=1, vol=.85, flower=False, tie=False, web=0, toaster=True, bed=BEDL, mic=True, mid=canmark, heat=0, wallextra=daywall); q.update(k); himroom(c, t, 0, 0, **q)
def g_nobody(c, t, u, d):
    """Sun all over the place, and nobody in it."""
    q = clamp(u / d)
    with Look(c, lerp(1130, 1000, ease(q)), lerp(486, 520, ease(q)), lerp(1.04, 1.42, ease(q))): emptyroom(c, t)
    R = random.Random(7); [(disc(c, (R.uniform(0, W) + 26 * math.sin(t * .6 + i)) % W, (R.uniform(120, 800) + 14 * t * R.uniform(-1, 1)) % 860, R.uniform(2, 5)), fillc(c, (1, 1, .9), .55)) for i in range(26)]
def g_knock(c, t, u, d):
    """Two knocks, and an empty room at the other end."""
    uj = knocku(t, 'june')
    def top(c): juneroom(c, t, tod='nnight8', lamp=0, dark=.62, tint=(.07, .045, .21), clock_=-1, radio_on=.6, mic=False, showbed=False, holes=[hole(1290, 640, 520, .72)], front=lambda c: (kneel(c, 'june', 1200, t, boots=ONE, mood='calm' if uj > 9 else 'sad', look=(.4, .8)), knock8(c, KX + 30, 934, 90, uj)))
    def bot(c): emptyroom(c, t, showbed=False, mic=False)
    twin8(c, t, top, bot, 1.02, x=1262, band=30, z=lin(u, d, 1.0, 1.05))
def goldline(c, k, t):
    """Light round a door that is shut."""
    f = 1 + .06 * math.sin(t * 5); glow(c, DOOR8, 700, 520, rgb('FFC23D'), .45 * k * f); c.save(); c.translate(DOOR8, 884); c.set_operator(cairo.OPERATOR_SCREEN)
    for w, a in ((34, .25), (18, .5), (8, 1.0)): c.new_path(); c.move_to(-104, 0); c.line_to(-104, -330); c.curve_to(-104, -470, 104, -470, 104, -330); c.line_to(104, 0); c.close_path(); c.set_line_width(w); c.set_source_rgba(1, .84, .40, a * k * f); c.stroke()
    c.restore(); poly(c, [(DOOR8 - 110, 888), (DOOR8 + 110, 888), (DOOR8 + 60, 960), (DOOR8 - 420, 960)]); c.set_source_rgba(1, .84, .40, .40 * k * f); c.fill()
def g_back(c, t, u, d):
    """It's not the floor."""
    ud = knocku(t, 'door'); a = A('m10', 5) - .15; k = clamp((t - T_DOOR) / 1.6); tr = t > a; hx = 1540
    with Look(c, 1770, 600, lin(u, d, 1.36, 1.46)):
        juneroom(c, t, tod='nnight8', lamp=0, dark=.66, tint=(.07, .045, .21), clock_=-1, cal=('NOV', None, 22), radio_on=.6, mic=False, bed=BEDL, holes=[hole(hx + 60, 660, 420, .70), hole(DOOR8, 660, 420, .5 * k)], front=lambda c: june8(c, hx, FL8 + 26, HS, t, **(dict(feet=((-.20, 0), (.10, 0)), crouch=1.0, lean=.5, hands=((.02, .24), (.24, .30)), facing=1, boots=ONE, mood='sad' if ud > 9 else 'shock', look=(.4, .9) if not tr else (1, -.5), blink=0))))
        goldline(c, k, t); knock8(c, DOOR8 - 150, 660, 130, ud)
def g_march(c, t, u, d):
    """No sun is due before March."""
    nv = t > A('m11', 10) - .1; k = lerp(.9, 1.25, clamp(u / d)); z = lin(u, d, 1.52, 1.66)
    with Look(c, 1800, 520, z):
        juneroom(c, t, tod='nnight8', lamp=0, dark=.66, tint=(.07, .045, .21), clock_=-1, cal=('NOV', None, 22), radio_on=.6, mic=False, bed=BEDL, holes=[hole(DOOR8, 660, 620, .55), hole(1530, 360, 200, .75)]); goldline(c, k, t)
    X, Y, r = 850, 700, 158; jbust8(c, X, Y, r, t, hands=((-1.1, 3.0), (1.1, 3.0)), back=True); q = pop(t, A('m11', 9) - .05, .25); label8(c, 'SUNRISE: MARCH', 960 + (1530 - 1800) * z, 508, 46, q, SUN) if q > .02 else None
def rays8(c, x, y, t, a=1.0, n=14, r=1900, col=(1, .82, .36)):
    c.save(); c.set_operator(cairo.OPERATOR_SCREEN); [(c.new_path(), c.move_to(x, y), c.line_to(x + r * math.cos(q - .09), y + r * math.sin(q - .09)), c.line_to(x + r * math.cos(q + .09), y + r * math.sin(q + .09)), c.close_path(), c.set_source_rgba(*col, .20 * a), c.fill()) for q in [t * .10 + i * 2 * math.pi / n for i in range(n)]]; c.restore()
def g_open(c, t, u, d):
    """Somebody has brought the light."""
    o = ease(u / .45); X, Y = 1180, 1000; w = lerp(20, 330, o)
    with Look(c, 1960, 560, 1.7): juneroom(c, t, tod='nnight8', out=False, lamp=0, dark=lerp(.62, .18, o), tint=(.10, .06, .14), clock_=-1, cal=None, radio_on=.6, mic=False, showbed=False)
    c.save(); c.new_path(); c.move_to(X - w, Y); c.line_to(X - w, 330); c.curve_to(X - w, 10, X + w, 10, X + w, 330); c.line_to(X + w, Y); c.close_path(); c.clip_preserve(); c.set_source_rgb(*INK); c.paint(); plain8(c, 'nnight8', 760, t, turn=-turn8(t), kind='n', aur=.3); glow(c, X, 430, 900, rgb('FFC23D'), .85); rays8(c, X, 440, t, o * .8)
    with light_('sun8'): flower8(c, X + 190, 900, 520, 1, -.7, t, ribbon=1.0, glow_=.4); red8(c, X - 20, 1010, 760, hands=((-.20, .18), (.25, .10)), mood='happy', look=(-.7, 0), frost=.5)
    c.restore(); c.new_path(); c.move_to(X - w, Y + 20); c.line_to(X - w, 330); c.curve_to(X - w, 10, X + w, 10, X + w, 330); c.line_to(X + w, Y + 20); c.set_line_width(44); c.set_source_rgb(*INK); c.stroke_preserve(); c.set_line_width(24); c.set_source_rgb(*rgb('FFE39A')); c.stroke(); c.save(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.rectangle(-20, -20, W + 40, H + 40); c.move_to(X - w, Y); c.line_to(X - w, 330); c.curve_to(X - w, 10, X + w, 10, X + w, 330); c.line_to(X + w, Y); c.close_path(); c.clip(); rays8(c, X, 440, t, o); glow(c, X, 460, 1500, rgb('FFCF5A'), .50 * o); c.restore(); glow(c, X, 460, 700, rgb('FFCF5A'), .16 * o)
    jbust8(c, 430, 700, 210, t, hands=((-1.0, 3.0), (1.15, 2.6)), back=True, gold=1); wash(c, rgb('FFE9A0'), .85 * (1 - ease((u - .10) / .7))) if .10 < u < .8 else None
def g_morning(c, t, u, d):
    plain8(c, 'nnight8', 800, t, turn=-turn8(t), kind='n', aur=.35); glow(c, 900, 480, 1100, rgb('FFC23D'), .70); rays8(c, 900, 480, t, .6); tk = .75 if A('m12', 2) < t < S1('m12') - .05 and math.sin(t * 15) > -.3 else 0
    with light_('sun8'): flower8(c, 1500, 1560, 1180, 1, -.75, t, glow_=.4); rbust8(c, 900, 490, 215, t, hands=((-1.4, 3.1), (1.9, 2.3)), bends=(1, 1), hood=1, frost=.45, mood='happy', look=(-.7, 0) if u < 1.6 else (-.4, 0), talk=tk)
def g_early(c, t, u, d):
    """You're early."""
    X, Y, r = 960, 490, 205
    with Look(c, 1040, 470, 1.55): juneroom(c, t, out=False, tod='nnight8', dark=.10, tint=(.10, .06, .14), lamp=0, clock_=420, cal=('NOV', None, 22), radio_on=1, showbed=False, mic=False)
    screen(c, 1900, 400, 1900, 'FFC23D', .55, .3); la = t > S1('j22') - .02; jbust8(c, X, Y, r, t, hands=((-1.0, 3.1), (.62, .42) if la else (1.0, 3.1)), bends=(1, 1), mood='happy' if not la else 'laugh', look=(1, -.1), talk=talk('j22', t), gold=1.0); tx, ty = X + r * .52, Y + r * .25 + 40 * ((u * .7) % 1)
    if u < 2.0: sv(c, f'M{tx} {ty} C{tx + 13} {ty + 20} {tx + 11} {ty + 32} {tx} {ty + 33} C{tx - 11} {ty + 32} {tx - 13} {ty + 20} {tx} {ty} Z'); fill_stroke(c, rgb('BFE8FF'), 5)
def floes8(c, t, y0=640):
    """Broken ice in dark water, seen from above and far away."""
    c.rectangle(0, y0, W, H - y0); g = cairo.LinearGradient(0, y0, 0, H); [g.add_color_stop_rgb(p, *rgb(q)) for p, q in ((0, '3A2F72'), (1, '0E0A2A'))]; c.set_source(g); c.fill(); R = random.Random(12)
    for i in range(46):
        q = (i + .5) / 46; y = lerp(y0 + 8, H + 60, q ** 1.7); s = lerp(26, 260, q ** 1.4); x = R.uniform(-100, W + 100) - t * lerp(3, 26, q); x = (x + 300) % (W + 600) - 300; P = [(x + s * R.uniform(.75, 1.15) * math.cos(a), y + s * .22 * R.uniform(.75, 1.15) * math.sin(a)) for a in [j * math.pi / 4 for j in range(8)]]; poly(c, P); fill_stroke(c, mix(rgb('5A4C9C'), rgb('B3A6E4'), q), lerp(3, 9, q))
def g_land(c, t, u, d):
    """Nobody can land up here."""
    sky8(c, 'nnight8', 640, t, turn=-turn8(t), aur=.25); floes8(c, t, 640); x = lin(u, d, -260, 1480); y = 440 + 14 * math.sin(t * 2)
    with light_('nnight8', .86): plane8(c, x, y, 560, t, rot=.03 * math.sin(t * 1.5), spin=1)
    disc(c, x + 166, y - 166, 27); fillc(c, 'FFD25A'); glow(c, x + 166, y - 166, 190, rgb('FFC23D'), .8); k = pop(t, A('m13', 2) - .05); label8(c, 'NO RUNWAY', 960, 830, 84, k, PAPER, rgb('E23B3B'), rot=-.03)
def g_jump(c, t, u, d):
    """Nobody said anything about jumping."""
    y = lin(u, d, 470, 690); sw = .10 * math.sin(t * 1.9); sky8(c, 'nnight8', 800, t, turn=-turn8(t), aur=.45); ground8(c, 'nnight8', 800, 0, 'n')
    with light_('nnight8', .80): plane8(c, lin(u, d, 1500, 2300), 190, 260, t, spin=1); hut_out(c, 1580, 890, 300, 'june', t, win=1); bear8(c, 400, 900, 310, t, 'sit', shades=.0, prop='boot', look=(.8, -1), mood='shock')
    glow(c, 960, y - 150, 760, rgb('FFC23D'), .75)
    with light_('sun8'):
        chute8(c, 960, y - 170, 350, t, 1.0, sw)
        with At(c, 960, y - 170, 1, sw): red8(c, 0, 270, 320, hands=((-.12, -.24), (.25, .08)), feet=((-.12, -.05 + .03 * math.sin(t * 5)), (.12, -.02 - .03 * math.sin(t * 5))), mood='laugh' if u > .7 else 'shock', look=(0, .7), frost=.2); flower8(c, 100, 204, 200, 1, -.4, t, ribbon=1.0, wind=.4)
def g_weeks(c, t, u, d):
    """Seven weeks of sun, no nights in between."""
    n = min(7, 1 + int(u / (d - .5) * 7)); ph = u * 5.2; x = 960 + 1150 * math.sin(ph); fr = math.cos(ph); up = 3.6
    plain8(c, 'day8', 700, t, (x, up, 86) if fr > -.2 else None)
    with light_('day8'):
        ang = math.atan2(1, -(x - 960) / 500) if fr > 0 else math.pi / 2; [shadow8(c, q, 900, 300, 60, ang, .20, tod='day8') for q in (1010,)]; hut_out(c, 300, 820, 380, 'him', t, win=0, smoke_=0, face=-1); [flag8(c, 1500 + 120 * i, 780 + 20 * i, 110 + 14 * i, t, .8, seed=i) for i in range(4)]
        with At(c, 960, 930, 520):      # the deck chair, like the bear's
            ink = inkk(); ln(c, [(-.52, 0), (.34, -.40)], .030, ink, 1, 1); ln(c, [(-.52, 0), (.34, -.40)], .014, 'D9A066'); ln(c, [(.46, 0), (-.12, -.24)], .030, ink, 1, 1); ln(c, [(.46, 0), (-.12, -.24)], .014, 'D9A066'); sv(c, 'M-.70 -.18 C-.40 -.12 -.10 -.16 .06 -.28 L.40 -.74 L.47 -.70 L.14 -.22 C0 -.04 -.40 -.04 -.70 -.10 Z'); fs(c, '5CCBDD', .02)
            ln(c, [(.10, -.36), (-.28, -.24), (-.66, -.24)], .145, ink, 1, 1); ln(c, [(.10, -.36), (-.28, -.24), (-.66, -.24)], .105, '3A3F70'); rr(c, -.80, -.36, .14, .20, .05); fs(c, 'FF7A2E', .02); ln(c, [(.26, -.52), (.08, -.32)], .25, ink, 1, 1); ln(c, [(.26, -.52), (.08, -.32)], .205, '2BB5A8')
        hx, hy = 960 + .36 * 520, 930 - .74 * 520; head(c, hx, hy, 82, mood='smug', tilt=.22, look=(0, 0)); glow(c, hx, hy, 320, rgb('FFD25A'), .15 + .06 * n); [(rr(c, hx + s * 31 - 26, hy - 16, 52, 34, 13), fill_stroke(c, rgb('27305E'), 7)) for s in (-1, 1)]; line(c, [(hx - 50, hy - 4), (hx + 50, hy + 4)], 7, INK)
        with At(c, 960, 930, 520): sv(c, 'M.06 -.52 L.34 -.44 L.38 -.57 L.13 -.68 Z'); fs(c, 'E9F1FF', .02); ln(c, [(.26, -.40), (.08, -.44), (.12, -.52)], .095, inkk(), 1, 1); ln(c, [(.26, -.40), (.08, -.44), (.12, -.52)], .066, '2BB5A8')
        flower8(c, 1330, 940, 330, 1, clamp((x - 1330) / 600, -1, 1), t, ribbon=1.0)
    label8(c, f'WEEK {n}', 1480, 260, 92, 1 + .10 * math.exp(-((u / (d - .5) * 7) % 1) * 6) if n < 7 else 1, SUN)
def goldroom(c, t, a=1.0, src=(1200, 600), **k):
    """June's hut in the middle of the night, lit by his head."""
    q = dict(tod='nnight8', lamp=0, dark=.34, tint=(.12, .06, .16), clock_=430, cal=('NOV', None, 22), radio_on=1, heat=1, holes=[hole(src[0], src[1], 1500, .92)]); q.update(k); juneroom(c, t, **q)
def g_brought(c, t, u, d):
    X = 1230; k = ease(u / .5)
    with Look(c, 1000, 500, lin(u, d, 1.10, 1.16)):
        goldroom(c, t, src=(X, 520), sunbeam=0, view=lambda c: (jview(c, t, 'nnight8', bear='tan', bx=960, k=.26, y0=700), glow(c, 60, 30, 170, rgb('FFC23D'), .75)), sill=None, showbed=True, front=lambda c: (chair8(c, X, FL8 + 20, 190) if False else None, hero(c, X, FL8 + 10, HS, pack=False, mood='smug', look=(-.6, 0), hands=((-.24, .02), (.24, .02))), june8(c, 860, FL8 + 10, HS, t, boots=ONE, mood='laugh', look=(1, 0), hands=((.16, -.02), (.25, -.05)), gold=1), flower8(c, 1480, 700, 300, 1, -.8, t, ribbon=1.0) if False else None), grow=0)
        flower8(c, CANX + 640, DESK8 + 2, 440, 1, -.6, t, ribbon=1.0) if False else None
    zx, zy = 960 + (X - 1000) * 1.12, 540 + (570 - 500) * 1.12; glow(c, zx, zy, 1250, rgb('FFC23D'), .30 * k); rays8(c, zx, zy, t, .26 * k)
def g_long(c, t, u, d):
    X, Y, r = 900, 500, 210
    with Look(c, 560, 470, 1.55): goldroom(c, t, out=False, src=(1000, 480), showbed=False, mic=False, clock_=-1, cal=None)
    screen(c, 1800, 380, 1800, 'FFC23D', .50, .3); jbust8(c, X, Y, r, t, hands=((-.9, 3.1), (.9, 3.1)), mood='calm', look=(1, -.25), talk=talk('j21', t), gold=1.0, blink=bl(t, .3))
def g_outside(c, t, u, d):
    """It's dark outside."""
    z = lin(u, d, 1.26, 1.36)
    with Look(c, 700, 500, z): goldroom(c, t, src=(900, 560), view=lambda c: jview(c, t, 'nnight8', bear='sleep', boot=True), clock_=-1, showbed=False, mic=False, grow=0, front=lambda c: (june8(c, 660, FL8 + 10, HS, t, facing=-1, boots=ONE, mood='calm', look=(-1, -.2), hands=((-.17, .17), (.17, .17)), gold=.9), hero(c, 960, FL8 + 10, HS, pack=False, facing=-1, mood='calm', look=(-1, -.2), hands=((-.17, .17), (.17, .17)))))
    glow(c, 960 + (960 - 700) * z, 540 + (580 - 500) * z, 1000, rgb('FFC23D'), .24)
def g_only(c, t, u, d):
    """It's only one night."""
    with Look(c, 1100, 470, 1.55): goldroom(c, t, out=False, src=(1050, 500), showbed=False, mic=False, clock_=435, grow=1, fd=.2, canr=1.0)
    glow(c, 700, 480, 1300, rgb('FFC23D'), .50); a = A('m15', 13); bust(c, 640, 500, 205, t, hands=((-1.0, 3.1), (1.0, 3.1)), pack=False, mood='calm' if t < a else 'happy', look=(1, 0) if t < S1('m15') + .5 else (.9, 0), talk=.7 * abs(math.sin(t * 13)) if a < t < S1('m15') else 0); jbust8(c, 1320, 520, 200, t, hands=((-1.0, 3.1), (1.0, 3.1)), mood='calm' if t < S1('m15') - .1 else 'happy', look=(-1, 0), gold=1.0, blink=bl(t, 1.2))
def pair8(c, t, x, y, s=HS, amp=130):
    """The same waltz, at last in one room: hand in hand."""
    w = waltz(t, 1); dx = amp * w['x']; ya = y - 16 * w['up']; hero(c, x - s * .27 + dx, ya, s, pack=False, feet=w['feet'], hands=((-.16, .06), (.25, -.02)), lean=w['lean'] * .7, mood='happy', look=(1, 0)); june8(c, x + s * .27 + dx, ya, s, t, facing=-1, boots=ONE, feet=w['feet'], hands=((-.25, -.02), (.16, .06)), lean=w['lean'] * .7, mood='happy', look=(-1, 0), gold=1)
def g_dance(c, t, u, d):
    with Look(c, 1090, 500, lin(u, d, 1.10, 1.02)): goldroom(c, t, src=(1080, 560), ball=1.0, view=lambda c: jview(c, t, 'nnight8', bear='wave', boot=True), grow=1, fd=.25 * math.sin(t * 1.8), canr=1.0, bed=BEDL, showbed=True, mic=True, talk=0, clock_=440, front=lambda c: pair8(c, t, 1130, FL8 + 10))
    glow(c, 960, 560, 1200, rgb('FFC23D'), .22)
def g_end(c, t, u, d):
    """One golden dot on top of the dark half of the world."""
    a = ease((u - 2.7) / .8); z = lerp(1.0, .42, ease(u / 3.6))
    if a < .999:
        with Cam(c, z * 1.35, 1010, 700):
            plain8(c, 'nnight8', 700, t, turn=-turn8(t), aur=.4, kind='n'); glow(c, 980, 820, 700, rgb('FFC23D'), .70); oval(c, 940, 930, 560, 70); c.set_source_rgba(1, .80, .36, .35); c.fill()
            with light_('nnight8', .80): w = waltz(t); hut_out(c, 1010, 900, 460, 'june', t, win=1, wincol='FFDF8A', inwin=lambda c: (c.set_source_rgb(*rgb('FFDF8A')), c.paint(), [(disc(c, sx * .34 + .16 * w['x'], .10 - .06 * w['up'], .27), fillc(c, rgb('5A2E1E')), rr(c, sx * .34 - .22 + .16 * w['x'], .34 - .06 * w['up'], .44, 1, .15), fillc(c, rgb('5A2E1E'))) for sx in (-1, 1)])); pole8(c, 640, 920, 150, t, broom=True); bear8(c, 1420, 950, 230, t, 'tan', shades=1)
    if a > .001:
        c.push_group(); space8(c, t, turn8(t)); q = clamp((u - 2.7) / (d - 2.7)); R_ = lerp(420, 330, ease(q)); yy = lerp(720, 600, ease(q)); globe8(c, 960, yy, R_, t, spin=60 + u * 6, sun=math.pi * .86, lat=-.46, huts=.55, lit=(0, 1)); f = 1 + .10 * math.sin(t * 2.4); hy = yy - R_ * 1.03; glow(c, 960, hy - 14, 300 * f, rgb('FFC23D'), .95); glow(c, 960, hy - 14, 90 * f, rgb('FFF3C0'), 1.0); disc(c, 960, hy - 14, 13); fillc(c, 'FFF6D0'); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
SHOTS_D = [(CS[5], card5), (S0('n5a') - .05, e_anyway), (A('n5a', 11) - .12, e_wait), (S0('n5b') - .15, e_light), (A('n5b', 13) - .10, e_booth), (A('n5b', 21) - .10, e_iris), (S0('j14') - .15, e_no), (S0('n5c') - .12, e_knock), (S0('n5d') - .15, e_gauge), (A('n5d', 10) - .12, e_off), (A('n5d', 23) - .12, e_radio), (S0('n5f') - .15, e_bye), (A('n5f', 13) - .12, e_plug), (S0('n5g') - .15, e_turn), (S1('n5g') + .10, e_knob), (A('n5h', 8) - .12, e_window), (S1('n5h') + .10, e_voice), (A('j15', 4) - .12, e_still), (S0('n5i') - .15, e_june), (S1('n5i') + .55, e_hi), (S0('n5j') - .15, e_there), (S0('j17') - .15, e_antenna), (A('j17', 11) - .10, e_volume), (S0('n5k') - .15, e_wall), (A('n5k', 8) - .12, e_sub),
           (S0('m1') - .15, f_light), (A('m1', 13) - .10, f_wait), (T_SUNUP - .60, f_sun), (S0('m2') - .15, f_yours), (S0('m3') - .15, f_four), (A('m3', 20) - .12, f_both), (S0('m4') - .15, f_night), (S0('j19') - .15, f_fine), (S0('m5') - .15, f_floor), (S0('m6') - .15, f_plane), (A('m6', 11) - .12, f_sign), (A('m6', 23) - .12, f_north),
           (CS[6], card6), (S0('m7') - .10, g_dark), (S0('j20') - .15, g_call), (S0('m8') - .15, g_nobody), (S0('m9') - .15, g_knock), (T_DOOR - .18, g_back), (S0('m11') - .15, g_march), (T_OPEN, g_open), (S0('m12') - .15, g_morning), (S0('j22') - .15, g_early), (S0('m13') - .15, g_land), (A('m13', 7) - .10, g_jump), (S0('m14') - .15, g_weeks), (A('m14', 11) - .10, g_brought), (S0('j21') - .15, g_long), (S0('m15') - .15, g_outside), (A('m15', 10) - .12, g_only), (S1('m15') + .55, g_dance), (S1('m15') + 4.9, g_end)]
NOHUD = {'e_wait', 'e_light', 'e_booth', 'e_iris', 'e_knock', 'e_knob', 'e_june', 'e_sub', 'e_wall', 'e_antenna', 'f_sign', 'f_north', 'g_weeks', 'f_four', 'f_both', 'f_night', 'g_knock', 'g_end', 'g_dance', 'g_only', 'g_open', 'f_sun', 'e_plug'}
FACTS = [(A('m3', 0) + .1, A('m3', 18) + .4, 'NASA'), (A('m11', 1), A('m11', 9) + .5, 'NOAA'), (A('n5h', 8), S1('n5h') + .2, 'NOAA')]
