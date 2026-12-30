"""Long 10, part 4: February 32. It gets cold, there is a piece of cake, something in the sky is not the moon, and then somebody writes."""
from L10_c import *
NOHUD = {'w_card', 'w_behind'}
LX, LY, LSZ = 960, 330, 168                  # the words in the sky, seen from below: middle, first row, size
def voidview(c, i): c.set_source_rgb(*rgb('04050E')); c.paint()
def w_card(c, t, u, d):
    def bg(c): dark10(c, t, a=.7); hole10(c, 1500, 260, 74, t, torn=0); train10(c, 900, 780, .62, t, 0, beam=.2); glow(c, 560, 700, 620, rgb('FFD98A'), .22)
    def pv(c): dark10(c, t, a=.7); train10(c, 1700, 780, .62, t, 0, beam=.2)
    boxcard10(c, t, u, 32, bg, prev=pv, white=True)
def cold10(t): return ramp(t, A('n4a', 9), A('n4a', 12) + .3)
def w_off(c, t, u, d):
    """One window after the other."""
    a = A('n4a', 5) - .1; order = lambda i, j: a + .11 * (4 - i) * 1.5 + .05 * j
    def lit(i, j): return 1 - ramp(t, order(min(i, 4), j), order(min(i, 4), j) + .08) if i < 9 else 1 - ramp(t, a - .2, a - .1)
    fr = ramp(t, A('n4a', 9), S1('n4a') + .3); g = max(0, 1 - ramp(t, a, a + 1.3)); 
    with Look(c, eas(u, d, 900, 960), 600, eas(u, d, 1.0, 1.05), box=(-400, -40, 2700, 1130)): voidset10(c, t, lambda c: (train10(c, 1560, 838, 1.0, t, 0, lit=lit, beam=.6 * (1 - ramp(t, a - .2, a)), frost=.9 * fr, cars=('obs', 'diner')), jimstand10(c, t, 1745, 868, 270, mood='worry' if fr > .3 else 'calm', look=(-.8, 0))), [(820, 640, 1150, .95, .30 + .60 * g), (1700, 740, 560, .95, .92)], 2250, .93, glows=[(1690, 740, 330, .25)]); wash(c, rgb('9CC4FF'), .05 * fr)
    if fr > .05: frost_edge(c, fr)
def frost_edge(c, k):
    g = cairo.RadialGradient(960, 540, 1150 - 420 * k, 960, 540, 1180); g.add_color_stop_rgba(0, .80, .90, 1, 0); g.add_color_stop_rgba(1, .85, .94, 1, .60 * k); c.set_source(g); c.paint(); R = random.Random(5)
    for i in range(46):
        a = R.uniform(0, 6.28); r = 1060 - 260 * k * R.random(); x, y = 960 + r * math.cos(a), 540 + r * .62 * math.sin(a); s = R.uniform(18, 46) * k; [line(c, [(x, y), (x + s * math.cos(q), y + s * math.sin(q))], 3, (1, 1, 1), .5) for q in (0, 1.05, 2.09, 3.14, 4.19, 5.24)]
BLK = ('C93A4E', '3E8FC4', 'F2C14E', '5DAF7A', '9A6FC0', 'E8874F')
def blankhead10(c, x, y, r, i, t, k=1.0):
    """Somebody else from the train under a Swedish blanket: a pair of eyes, a nose, and a cloud of breath."""
    sv(c, f'M{x - r * 1.5} {y + r * 4} C{x - r * 1.7} {y + r * 1.0} {x - r * 1.3} {y - r * 1.35} {x} {y - r * 1.4} C{x + r * 1.3} {y - r * 1.35} {x + r * 1.7} {y + r * 1.0} {x + r * 1.5} {y + r * 4} Z'); fs(c, BLK[i % 6], r * .11); [line(c, [(x + s * r * .62, y - r * 1.12), (x + s * r * .96, y + r * 3.6)], r * .12, Q('FFF6E9'), .7) for s in (-1, 1)]; oval(c, x, y - r * .02, r * .80, r * .78); fs(c, (SKB, SKW, SKF, 'F2C7A2', '8A5638')[i % 5], r * .09); b = bl(t, i * .77); [(oval(c, x + s * r * .30, y - r * .04, r * .10, r * (.15 if b < .5 else .03)), fillc(c, inkk())) for s in (-1, 1)]; c.new_path(); c.arc(x, y + r * .26, r * .16, .15 * math.pi, .85 * math.pi); c.set_source_rgb(*inkk()); c.set_line_width(r * .08); c.stroke()
def breath10(c, x, y, r, t, p=0.0): u = ((t + p) % 2.6) / 2.6; oval(c, x + r * .5 * u, y + r * .7 - r * 1.0 * u, r * (.3 + .6 * u), r * (.2 + .4 * u)); fillc(c, (.86, .93, 1), .34 * (1 - u) * (u > .05))
def coldcar10(c, t, lit=.35): lounge10(c, t, voidview, lit, 4, x0=-320, frost=.75)
def w_car(c, t, u, d):
    pop_ = lambda i: out_back(clamp((u - .10 - .07 * i) / .35), 1.1)
    with light_('cold10', .74), Look(c, 960, 570, eas(u, d, 1.0, 1.10)):
        coldcar10(c, t); L_ = [(170, 600), (400, 560), (1500, 555), (1730, 600), (600, 620), (1330, 625)]
        for i, (x, y) in enumerate(L_): k = pop_(i); blankhead10(c, lerp(x + (-900 if x < 960 else 900), x, k), y, 108, i, t)
        k = pop_(6); b10(c, 'dad', 820, lerp(1400, 590, k), 118, t, tilt=.22, talk=.5, blanket='E8874F', pillow=0, hands=(None, None)); b10(c, 'wren', 1080, lerp(1400, 660, k), 108, t, mood='happy', blanket='9A6FC0', crown=0, pencil=0, hands=(None, None)); crown10(c, 1080, 660 - 108 * 1.62 + 700 * (1 - k), 72)
        [breath10(c, x + 40, y, 100, t, i * .5) for i, (x, y) in enumerate(L_)]; cheese10(c, 960, 1090, 150, .3)
    with light_('cold10', .74): himlan = None
    screen(c, 960, 880, 900, 'FFD890', .20)
def bulb10(c, x, y, s, on=1.0, t=0.0):
    """Somebody as an old light bulb."""
    glow(c, x, y - s * .15, s * 1.5, rgb('FFD070'), .75 * on); sv(c, f'M{x - s * .16} {y + s * .34} C{x - s * .18} {y + s * .16} {x - s * .42} {y + s * .04} {x - s * .42} {y - s * .22} C{x - s * .42} {y - s * .50} {x - s * .20} {y - s * .64} {x} {y - s * .64} C{x + s * .20} {y - s * .64} {x + s * .42} {y - s * .50} {x + s * .42} {y - s * .22} C{x + s * .42} {y + s * .04} {x + s * .18} {y + s * .16} {x + s * .16} {y + s * .34} Z'); c.set_source_rgb(*mix(rgb('4A5078'), rgb('FFE39A'), on)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(s * .055); c.stroke(); rr(c, x - s * .15, y + s * .34, s * .30, s * .20, s * .05); c.set_source_rgb(*rgb('9A98B8')); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke(); b = bl(t, x * .01); [(oval(c, x + k * s * .14, y - s * .20, s * .045, s * (.07 if b < .5 else .012)), fillc(c, INK)) for k in (-1, 1)]; c.new_path(); c.arc(x, y - s * .10, s * .10, .15 * math.pi, .85 * math.pi); c.set_source_rgb(*INK); c.set_line_width(s * .035); c.stroke()
def w_bulb(c, t, u, d):
    a = A('n4b', 21); b = A('n4b', 27); dark10(c, t, 960, 600, 1.0, '1B2350'); n = 1 + int(29 * ease(ramp(t, b - .25, S1('n4b') + .25))) if t > b - .25 else 1
    if t < b - .30:
        k = ease(ramp(t, a - .1, a + .3))
        with light_('cold10', .8): x = 700; blankhead10(c, x, 520, 170, 0, t); text(c, '=', 1000, 580, 150 * popt(t, a - .05), PAPER) if t > a - .05 else None; (bulb10(c, 1310, 520, 330 * popt(t, a), k, t) if t > a else None)
    else:
        for i in range(30): r, q = divmod(i, 10); on = 1.0 if i < n else 0.0; bulb10(c, 285 + 150 * q, 340 + 190 * r, 150 * (1 + .25 * (on and max(0, 1 - (n - 1 - i) / 2))), on, t)
        screen(c, 960, 560, 1100, 'FFC860', .30 * n / 30); label10(c, f'{n}', 960, 180, 84, 1.0, SUN)
def door12(c, t, warm=.8):
    """The open door of the car in the dark, with the steps down to the paper. Floor of the car: y 640; ground: y 930."""
    X = 620; dark10(c, t, 900, 640, .9); c.rectangle(-60, 60, X + 210, 660); fs(c, CRIM, 16); c.rectangle(-60, 60, X + 200, 90); fl8(c, ROOF); c.rectangle(-60, 230, X + 200, 240); fl8(c, CREM); [(c.rectangle(-60, y, X + 200, 14), fl8(c, GOLDL)) for y in (214, 470, 560)]; c.rectangle(-60, 60, X + 210, 660); c.set_source_rgb(*inkk()); c.set_line_width(16); c.stroke(); rr(c, 60, 250, 210, 190, 22); fs(c, '2A3364', 14); rr(c, 350, 110, 400, 560, 26); fs(c, mix(rgb('3A3058'), rgb('FFD98A'), .55 * warm), 16); [(rr(c, 330 + 50 * i, 690 + 80 * i, 470, 34, 8), fs(c, '9A98B8', 12)) for i in range(3)]; c.rectangle(-60, 930, W + 120, 300); fl8(c, 'B9AE98'); line(c, [(-60, 930), (W + 60, 930)], 10, inkk()); line(c, [(790, 330), (850, 900)], 26, inkk()); line(c, [(790, 330), (850, 900)], 14, Q('D9A441'))
def plate10(c, x, y, s): oval(c, x, y, s * .62, s * .13); fs(c, 'E8ECF6', s * .035); sv(c, f'M{x - s * .34} {y - s * .02} L{x + s * .30} {y - s * .02} L{x + s * .30} {y - s * .40} L{x - s * .34} {y - s * .30} Z'); fs(c, 'F7B8CC', s * .035); sv(c, f'M{x - s * .34} {y - s * .30} L{x + s * .30} {y - s * .40} L{x + s * .30} {y - s * .52} L{x - s * .34} {y - s * .40} Z'); fs(c, 'FFFAF0', s * .035); disc(c, x + s * .04, y - s * .53, s * .06); fs(c, 'E8354A', s * .025)
def w_cake(c, t, u, d):
    q = A('n4c', 6) - .1; k = ease(ramp(t, q, q + .7))
    with light_('lamp10', .84), Look(c, eas(u, d, 900, 940), 590, eas(u, d, 1.0, 1.06), box=(0, 0, W, 1130)):
        door12(c, t); backglow10(c, 1180, 700, 90, t); r = p10(c, 'jim', 1290, 960, 600, t, facing=-1, hands=((.15, .19), (-.22, .10)), mood='calm', look=(.8, 0) if t < q else (-.8, -.3), blink=bl(t)); lanternhand10(c, (r['sh'][0] - .22 * 600, r['sh'][1] + .10 * 600), 92, t)
        x = lerp(420, 560, k); c.save(); rr(c, 350, 110, 700, 580, 26); c.clip(); p10(c, 'wren', x, 690, 400, t, hands=((-.10, .10), (.30, .06)), mood='happy' if k > .5 else 'calm', look=(.8, .2), blink=bl(t, 1), pencil=0); c.restore(); (plate10(c, x + 145, 690 - 400 * .43, 130) if k > .05 or True else None)
def w_old(c, t, u, d):
    """How old are you?"""
    dark10(c, t, 960, 500, 1.0, '3A3050'); q = S0('j4') - .05
    with light_('lamp10', .97), Look(c, lerp(900, 1010, ease(ramp(t, q - .1, q + .4))), 540, eas(u, d, 1.0, 1.05)): b10(c, 'wren', 560, 440, 170, t, hands=((-1.0, 3.2), (1.1, 2.6)), mood='calm', talk=talk('w2', t), look=(.8, .1), blink=bl(t, 1), pencil=0); plate10(c, 800, 880, 230); b10(c, 'jim', 1390, 520, 185, t, hands=((-1.0, 3.2), (1.0, 3.2)), mood='calm' if t < A('j4', 2) else 'happy', talk=talk('j4', t), look=(-.8, -.1), blink=bl(t)); label10(c, 'BIRTHDAYS: 6', 1390, 210, 60, popt(t, A('j4', 3)), SUN)
def w_tall(c, t, u, d):
    q = S1('w3') + .05; dark10(c, t, 960, 500, 1.0, '3A3050'); k = ease(ramp(t, S0('w3') - .1, S0('w3') + .5)) * (1 - ramp(t, q, q + .3))
    with light_('lamp10', .97), Look(c, 960, 540, eas(u, d, 1.0, 1.05)): b10(c, 'wren', 560, 460, 180, t, hands=((-1.0, 3.2), (1.3, 1.6)), bends=(1, 1), mood='smug' if t < q else 'laugh', talk=talk('w3', t), look=(.6, -1.2 * k), tilt=-.05, blink=0, pencil=0); b10(c, 'jim', 1390, 430 + 12 * abs(math.sin((t - q) * 14)) * (t > q), 190, t, hands=((-1.45, 1.35), (1.0, 3.2)), bends=(-1, -1), mood='calm' if t < q else 'laugh', look=(-.8, .3), blink=bl(t)); plate10(c, 1105, 700, 220)
HX, HY = 1330, 250                          # where the hole is in the sky of the wide pictures
def nightsite10(c, t, him=None, look=(0, 0), hole=True, torn=0.0, trainlit=.55, jim=True, jx=1150, extra=(), warm=0.0, words=None):
    """February 32 and 33 from far away: the dark train, two people with lanterns, and something round and bright above."""
    def bf(c): dark10(c, t, HX, HY + 200, .85); (hole10(c, HX, HY, 88, t, warm, 0, torn=torn) if hole else None); (words(c) if words else None)
    def th(c): train10(c, 900, 838, .86, t, 0, lit=lambda i, j: trainlit if i == 4 else 0, beam=0, cars=('obs', 'sleep', 'diner', 'bag', 'coach'), frost=.6); (jimstand10(c, t, jx, 868, 250, mood='calm', look=look, blink=bl(t)) if jim else None); (him(c) if him else None)
    voidset10(c, t, th, [(560, 700, 640, .95, .75), (jx - 40, 760, 470, .95, .95 if jim else 0), (HX, 1000, 900, .95, .35)] + list(extra), 1560, .93, before=None); 
def w_moon(c, t, u, d):
    """Well, at least there is a moon."""
    with Look(c, eas(u, d, 1000, 1080), eas(u, d, 560, 500), eas(u, d, 1.05, 1.16), box=(-200, -40, 2300, 1130)):
        c.set_source_rgb(*rgb('04050E')); c.paint(); dark10(c, t, HX, HY + 200, .9)
        def th(c): train10(c, 900, 838, 1.30, t, 0, lit=lambda i, j: .6 if i == 4 else 0, beam=0, cars=('diner', 'coach'), frost=.6); himlan10(c, 1180, 868, 330, t, look=(.3, -1.0), mood='calm', blink=bl(t)); r = p10(c, 'cond', 1420, 868, 360, t, facing=-1, hands=((.15, .19), (-.10, -.22)), mood='soft', look=(-.4, -1.2), tilt=-.08, blink=bl(t, 1))
        voidmix10(c, t, th, [(600, 700, 760, .95, .80), (1300, 720, 640, .95, .97)], 1800); hole10(c, HX - 20, HY, 96, t, torn=0)
def voidmix10(c, t, things, holes, edge=None, dark=.93):
    """The ground with things on it, laid over a sky that is already there."""
    c.push_group(); voidset10(c, t, things, holes, edge, dark); g = c.pop_group(); c.save(); m = cairo.LinearGradient(0, 330, 0, 560); m.add_color_stop_rgba(0, 0, 0, 0, 0); m.add_color_stop_rgba(1, 0, 0, 0, 1); c.push_group(); c.set_source(g); c.mask(m); h = c.pop_group(); c.set_source(h); c.paint(); c.restore()
def w_while(c, t, u, d):
    """He knows moons."""
    q = A('n4d', 20) - .12; dark10(c, t, 1300, 420, .9)
    with Look(c, 960, 540, eas(u, d, 1.0, 1.08)):
        hole10(c, 1390, 400, 190, t, torn=.55 * ease(ramp(t, q, q + .8))); 
        with light_('lamp10', .95): bust(c, 560, 620, 200, t, hands=((-1.0, 3.2), (1.0, 3.2)), mood='calm' if u < .8 else 'smug' if t > q else 'flat' if False else 'calm', look=(1.0, -.7), tilt=.05 + .05 * math.sin(t * 1.4), blink=1.0 if .9 < (u % 2.1) < 1.02 else 0)
def w_know(c, t, u, d):
    dark10(c, t, 960, 480, .9)
    with Look(c, 960, 500, eas(u, d, 1.0, 1.05)): hole10(c, 1330, 470, 235, t, torn=1); head(c, 590, 470, 235, mood='smug', look=(0, 0), blink=1.0 if .55 < u < .68 else 0); line(c, [(960, 250), (960, 700)], 7, rgb('8A92C4'), .5)
def w_hole(c, t, u, d):
    q = A('n4e', 3) - .1; b = A('n4e', 7) - .05
    if t < q: dark10(c, t, 960, 480, .9); hole10(c, 960, 470, lerp(150, 330, ease(u / (q - t + u + .001))), t, torn=1, see=.15); return
    k = ease(ramp(t, b, b + .28))
    with light_('car10', .98), Look(c, 960, lerp(440, 400, ease(ramp(t, b - .1, b + .5))), lerp(1.0 + .02 * (t - q), 1.5, ease(ramp(t, b - .1, b + .5)))):
        pagewall(c); line(c, [(960, 200), (300, 330)], 9, inkk(), .0); page10(c, 330, 250, 1260, t, hole=False); rr(c, 330, 90, 1260, 170, 10); fs(c, 'F2B26A', 11); disc(c, 960, 140, 34); c.set_source_rgb(*rgb('FFF4D6')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); glow(c, 960, 140, 120, rgb('FFE9A8'), .7 * (1 - k)); y = lerp(-420, 128, out_back(k, 1.0)); line(c, [(960, y), (960, y - 150)], 32, inkk()); line(c, [(960, y), (960, y - 150)], 18, Q('B9B8D4')); oval(c, 960, y - 150, 44, 17); fs(c, 'B9B8D4', 9)
    if t - q < .2: wash(c, (1, .95, .8), 1 - (t - q) / .2)
def w_hear(c, t, u, d):
    """A lamp, a clock, and somebody who is making coffee."""
    dark10(c, t, 1230, 470, .9)
    with Look(c, 960, 540, eas(u, d, 1.0, 1.08)):
        hole10(c, 1250, 440, 350, t, see=.95); 
        with light_('lamp10', .97): e = ease(ramp(t, A('n4e', 17) - .2, A('n4e', 19))); bust(c, 430, 640, 185, t, hands=((-1.0, 3.2), (lerp(1.0, 1.42, e), lerp(3.2, .10, e))), bends=(1, -1), mood='calm', look=(.9, -.6), blink=bl(t), tilt=.10 * e)
        for i, (w, s, y) in enumerate((('n4e', 'TICK', 21), ('n4e', 'TOCK', 21))): z = A('n4e', 21) + .0 + .5 * i; k = popt(t, z, .15) * (1 - ramp(t, z + .8, z + 1.1)); (text(c, s, 800 + 30 * i, 330 + 110 * i, 66 * k, SUN, stroke=7) if k > .05 else None)
def w_behind(c, t, u, d):
    """The page from the side: here the night, there the morning, and between them a sheet of paper."""
    q = A('n4f', 11) - .1; k = ease(ramp(t, q, q + 1.1)); X = 960
    c.save(); c.rectangle(0, 0, X, H); c.clip(); c.set_source_rgb(*rgb('070A1C')); c.paint(); glow(c, 380, 700, 620, rgb('FFD98A'), .25)
    with light_('lamp10', .95): c.rectangle(-20, 800, X + 40, 400); fl8(c, '9A8E7A'); track10(c, 780, t, 0, 'A88A6E', 'C9CDE0'); train10(c, 700, 780, .62, t, 0, lit=.7, beam=0, cars=('coach', 'diner')); himlan10(c, 840, 806, 230, t, look=(.8, 0))
    text(c, 'FEBRUARY', 440, 210, 96, rgb('8A92C4')); c.restore()
    c.save(); c.rectangle(X, 0, W - X, H); c.clip()
    with light_('dawn10'): sunrise10(c, t, 1500, 640, 130); hills10(c, 'dawn10', 720, 40, 5, '9AB06E'); depot10(c, 1180, 806, .72); c.rectangle(X, 800, 1200, 400); fl8(c, 'D9C6A8'); [flower10(c, x, 860 + (i % 3) * 34, 46, i) for i, x in enumerate(range(1030, 1900, 74))]
    text(c, 'MARCH', 1480, 210, 96, rgb('E8503A'), stroke=0); c.restore()
    b = 170 * math.sin(math.pi * k * .5); sv(c, f'M{X - 9} -40 L{X + 9} -40 C{X + 9} 400 {X + 9 + b * .2} 700 {X + 9 + b} {1000 - b * .5} L{X - 9 + b} {1006 - b * .5} C{X - 9 + b * .2} 700 {X - 9} 400 {X - 9} -40 Z'); c.set_source_rgb(*rgb('FFFAF0')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke(); (glow(c, X + b * .6, 980, 220 * k, rgb('FFE08A'), .8 * k) if k > .02 else None); vignette(c, .25)
def flower10(c, x, y, s, i=0): line(c, [(x, y), (x + 3, y - s)], 6, Q('5DA85A')); [(oval(c, x + 3 + s * .26 * math.cos(q), y - s + s * .26 * math.sin(q), s * .20, s * .14, q), fs(c, ('F2A0C0', 'FFD34E', 'FFFFFF', 'C9A0F0')[i % 4], 4)) for q in [j * math.pi / 2.5 for j in range(5)]]; disc(c, x + 3, y - s, s * .14); fs(c, 'F2B63C', 4)
def bigsky10(c, t, show, rows, pencil=True, y=LY, size=LSZ, hl=0.0, shake=1.0, a=1.0, trem=1.0, lift=0.0): return pencilsky10(c, None, show, t, LX, y, size, shake, pencil, a, rows=rows, hl=hl, trem=trem, lift=lift)
def under10(c, t, things=None, z=1.0, cy=540, holes=(), edge=None, trainx=640, lit=.5, jim=True, dark=.93):
    """The lower edge of the picture under the big sky: the train, very small, and who stands next to it."""
    def th(c): (train10(c, trainx, 838, .60, t, 0, lit=lambda i, j: lit if i == 4 else 0, beam=0, cars=('obs', 'sleep', 'diner', 'bag', 'coach'), frost=.6) if trainx is not None else None); (things(c) if things else None)
    voidmix10(c, t, th, list(holes), edge, dark)
def crumbs10(c, t, x, y, a=1.0, n=14):
    """Bits of lead, as big as stones from down here."""
    R = random.Random(9); [(lambda v, q, w: (c.save(), c.translate(x + q * v * 1.4, y + 30 + 620 * v * v), c.rotate(v * 6 + q), poly(c, [(-w, -w * .6), (w * .8, -w * .8), (w, w * .5), (-w * .6, w * .8)]), fillc(c, rgb('6A7096'), a * (1 - ramp(v, .85, 1))), c.restore()))(((t * R.uniform(.7, 1.0) + i * .137) % 1.0), R.uniform(-120, 120), R.uniform(4, 11)) for i in range(n)]
def w_write(c, t, u, d):
    q = WRITE1[0]; n = written(t, WRITE1); k = ease(ramp(u, 0, 1.2)); dark10(c, t, 960, 420, 1.0, '1E2750')
    with Look(c, 960, 540, eas(u, d, 1.03, 1.0)):
        tip = bigsky10(c, t, n, WRITE1[2], pencil=False, y=250, size=158)
        under10(c, t, lambda c: (jimstand10(c, t, 1130, 868, 200, look=(.2, -1.0), mood='soft' if u < 2 else 'wide'), himlan10(c, 960, 868, 185, t, look=(.2, -1.0), mood='shock' if t > q else 'calm')), holes=[(1050, 800, 420, .95, .97), (360, 760, 420, .95, .7)])
        if t < q: y = lerp(-520, -120, ease(ramp(t, q - .9, q))); tip = (LX - 210 + 30 * math.sin(t * 3), 125 + y * (1 - ease(ramp(t, q - .5, q))))
        elif n >= 16: v = ramp(t, q + WRITE1[1] + .15, q + WRITE1[1] + .7); tip = (LX + 500 + 500 * v, 420 - 600 * v)
        if t >= q and n < 16 and tip: crumbs10(c, t, tip[0], tip[1])
        pencil10(c, tip[0] + 5 * math.sin(t * 31), tip[1] + 4 * math.sin(t * 37), 1080, .52 + .012 * math.sin(t * 29))
def w_gus(c, t, u, d):
    """That is Gus!"""
    q = A('j5', 7) - .1; s = A('j5', 12) - .1; hl = popt(t, s, .2) if t > s else 0; dark10(c, t, 960, 420, 1.0, '2A2F5C')
    with Look(c, 960, 540, eas(u, d, 1.0, 1.05)):
        bigsky10(c, t, 99, WRITE1[2], pencil=False, y=230, size=190, hl=min(1, hl)); 
        if t > s: c.save(); c.translate(484, 385); c.new_path(); c.scale(1, 1.1); c.arc(0, 0, 118 * min(1.1, hl), 0, 2 * math.pi); c.restore(); c.set_source_rgb(*SUN); c.set_line_width(11); c.stroke()
        with light_('lamp10', .97): b10(c, 'jim', 960, 690, 170, t, hands=((-1.75, -.10), (1.0, 3.2)) if t < q else ((-1.0, 3.2), (1.0, 3.2)), bends=(-1, -1) if t < q else (1, -1), mood='laugh' if t < q else 'happy', talk=talk('j5', t), look=(-.2, -.4), blink=0)
        if q < t < s + 9:
            k = popt(t, q); bubble10(c, 1560, 560, 330, 330, (1190, 640), k, rgb('FFF3DC'))
            if k > .5:
                with light_('dusk52', 1.0), At(c, 1560, 560, 1): hkidgus(c, 0, 14, 96, 'calm', (0, 0), t=t); 
def w_shake(c, t, u, d):
    """The letters from near."""
    q = A('j6', 3) - .1; dark10(c, t, 960, 480, 1.0, '2A2F5C')
    if t < q + .0:
        with Look(c, eas(u, d, 900, 960), 520, eas(u, d, 1.0, 1.08)): pencilsky10(c, 'IS THAT', 99, t, 960, 700, 520, 1.25, False, seed=8)
    else:
        with Look(c, 960, 540, 1.0 + .03 * (t - q)), light_('lamp10', .97): pencilsky10(c, None, 99, t, 960, 200, 170, 1.0, False, rows=WRITE1[2], a=.8); b10(c, 'jim', 960, 620, 200, t, hands=((-1.0, 3.2), (1.0, 3.2)), mood='worry', talk=talk('j6', t), look=(0, -.9), blink=bl(t))
def w_eighty(c, t, u, d):
    """That is how one writes when one is eighty-three."""
    q = A('n4h', 14) - .05; dark10(c, t, 960, 480, 1.0, '2A2F5C'); k = ease(u / d)
    with Look(c, lerp(900, 1010, k), 540, lerp(1.0, 1.16, k)):
        pencilsky10(c, 'YOU?', 99, t, 900, 640, 560, 1.35, False, seed=8); kk = ease(ramp(t, A('n4h', 8) - .2, q + .2)); c.push_group(); oldhand10(c, 1370 + 5 * math.sin(t * 23), 560 + 5 * math.sin(t * 29), 330); g = c.pop_group(); c.set_source_rgba(.95, .80, .55, .34 * kk); c.mask(g)
        with At(c, 1340, 640, 1): pencil10(c, 6 * math.sin(t * 31), 5 * math.sin(t * 37), 1200, .62)
    if t > q: label10(c, '83', 260, 820, 116, popt(t, q), SUN, rot=-.05)
def oldhand10(c, x, y, s):
    """The shadow of an old hand behind the paper."""
    with At(c, x, y, s, -.35): sv(c, 'M-.30 .10 C-.50 -.10 -.42 -.42 -.20 -.44 L.10 -.62 C.20 -.66 .30 -.56 .24 -.46 L.02 -.24 C.20 -.40 .44 -.44 .56 -.30 C.80 -.10 1.0 .10 1.6 .20 L1.6 .90 C1.0 .80 .5 .70 .10 .50 C-.10 .40 -.24 .26 -.30 .10 Z'); c.set_source_rgb(1, 1, 1); c.fill(); [line(c, [(-.24 + .10 * i, .16 + .10 * i), (-.42 + .09 * i, .02 + .12 * i)], .13, (1, 1, 1)) for i in range(4)]
def w_prob(c, t, u, d):
    """The second one: yeah, probably."""
    q = A('n4i', 2) - .05
    if t < q - .15: 
        dark10(c, t, 960, 420, 1.0, '1E2750')
        with Look(c, 960, eas(u, d, 560, 590), eas(u, d, 1.10, 1.18)): bigsky10(c, t, 99, WRITE1[2], pencil=False, y=250, size=150); under10(c, t, lambda c: (jimstand10(c, t, 1080, 868, 250, look=(0, -1.0), mood='worry'), himlan10(c, 860, 868, 230, t, look=(.9, 0), mood='sad')), holes=[(980, 780, 480, .95, .97)], trainx=430)
    else:
        dark10(c, t, 960, 480, 1.0, '2A3468'); y = A('n4i', 3); n = .5 * max(0, math.sin((t - q) * 5)) * (t < q + .7)
        with light_('lamp10', .97), Look(c, 960, 540, 1.0 + .03 * (t - q)): b10(c, 'jim', 1400, 500, 175, t, hands=((-1.0, 3.2), (1.0, 3.2)), mood='worry' if t < y + .3 else 'soft', look=(-.9, 0) if t < y + .5 else (0, -.9), blink=bl(t, 1)); bust(c, 640, 510 + 14 * n, 195, t, hands=((-1.0, 3.2), (1.75, 1.55)), bends=(1, 1), mood='calm', look=(.9, 0) if t < y + .5 else (0, -.9), blink=bl(t))
FACTS = [(A('n4b', 7), A('n4b', 17), 'CDC'), (A('n4b', 19), A('n4b', 27) + .3, 'Georgia State University')]
SHOTS_D = [(CS[4], w_card), (A('n4a', 2) - .10, w_off), (S0('n4b') - .14, w_car), (A('n4b', 17) - .14, w_bulb), (S0('n4c') - .14, w_cake), (S0('w2') - .12, w_old), (S0('w3') - .14, w_tall), (S0('n4d') - .16, w_moon), (A('n4d', 13) - .14, w_while), (A('n4d', 24) - .14, w_know), (S0('n4e') - .14, w_hole), (A('n4e', 11) - .14, w_hear), (S0('n4f') - .14, w_behind), (S0('n4g') - .14, w_write), (S0('j5') - .12, w_gus), (S0('j6') - .12, w_shake), (S0('n4h') - .16, w_eighty), (S0('n4i') - .16, w_prob)]
