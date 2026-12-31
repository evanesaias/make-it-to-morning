"""Long 13, shots of night two: nobody gets in, and somebody has been in the flour."""
from L13_set import *
from L13_a import _cut, _bedhead, SCARED
FACTS = [(S0('n2b') + 11.95, wd('n2b', 'jail') - .15, 'Town of Alta, Utah')]
def n2_card(c, t, u, d): card13(c, u, t, 2)
def b_white(c, t, u, d):
    k = ease((u - .5) / (d - .7)); lob(c, t, 'pale13', (2170, lerp(690, 470, k), 1.22), k=.86, lamp=.3, ft=9.2, light=.7, actors=lambda c: (him13(c, 1990, 960, 400, facing=1, mood='calm', look=(.7, lerp(-.1, -1, k)), hands=((-.15, .19), (.17, .03)), tilt=-.10 * k, blink=bl(t)), rr(c, 2046, 742, 50, 50, 8), fs(c, 'E8503E', 9), breath(c, 2070, 720, 26, t, .7, .6)))
def b_great(c, t, u, d):
    with light13('pale13', k=.92): c.set_source_rgb(*Q('EFDDB9')); c.paint(); [line(c, [(x, 0), (x, H)], 10, Q('D6BD8E'), .7) for x in range(40, 1960, 120)]
    n = popk(u - .75, .25, 2.0); z = lerp(1.0, 1.05, u / d)
    with Cam(c, z, 960, 480): c.save(); c.translate(14, 20); rr(c, 960 - 744, 478 - 471, 1488, 942, 36); fillc(c, (0, 0, .1), .22); c.restore(); job13(c, 960, 478, 1240, 1, clamp(u - .55) * (1 if u < 9 else 0), -.02); 
    q = clamp((u - .35) / .22) * (1 - clamp((u - .95) / .3)); sx, sy = 960 - .44 * 1240, 478 + .075 * 1240
    if q > .02: arm3(c, (lerp(-200, 60, q), 1300), (lerp(-200, 120, q), 900), (lerp(-160, sx - 10, q), lerp(1100, sy + 60, q)), 170)
def b_out(c, t, u, d):
    k = ease(u / d); wx, wy = HX - HW / 2 + 86 + 138 * 4, GY - 300 + 34
    def me(c):
        c.save(); rr(c, wx - 27, wy, 54, 78, 6); c.clip(); c.set_source_rgb(*mix(Q('26315E'), rgb('FFD98A'), .8)); c.paint(); head(c, wx, wy + 45, 23, 'tired' if u > 1.7 else 'calm', look=(.8 * math.sin(t * 1.1), -.5), halo=False, blink=bl(t)); a = .75 * (.5 + .5 * math.sin(t * 1.9)); disc(c, wx + 6, wy + 60, 13); fillc(c, (1, 1, 1), .35 * a); c.restore(); line(c, [(wx, wy + 4), (wx, wy + 74)], 3, inkk(), .6); line(c, [(wx - 24, wy + 28), (wx + 24, wy + 28)], 3, inkk(), .6); rr(c, wx - 27, wy, 54, 78, 6); c.set_source_rgb(*inkk()); c.set_line_width(9); c.stroke()
    front13(c, t, 'grey13', (lerp(1010, wx, k), lerp(640, wy + 60, k), lerp(1.35, 3.2, k)), ft=8.0, lit=lambda f, q: 1.0 if (f, q) == (1, 4) else 0.0, snowfall=1.0, wind=1.3, over=me)
def b_aval(c, t, u, d):
    a0, a1 = wd('n2b', 'avalanche') - .2, wd('n2b', 'houses', end=True) - .1; k = ramp(t, a0, a1); slope13(c, t, 'grey13', (lerp(1180, 720, k), lerp(330, 760, k), lerp(1.75, 1.45, k)), arrow=k, houses=True, sign=1.0, snowfall=.7)
def _cup(c, x, y, s, col='FFF6E6'): rr(c, x - s * .5, y - s * .5, s, s, s * .14); fs(c, col, s * .12); c.new_path(); c.arc(x + s * .55, y, s * .26, -1.4, 1.4); c.set_source_rgb(*inkk()); c.set_line_width(s * .13); c.stroke()
def b_next(c, t, u, d):
    k = ease(u / d); a = wd('n2b', 'not') - .1; q = popk(t - a, .25, 1.8)
    with light13('grey13'):
        with Look(c, 960, 540, lerp(1.0, 1.08, k), box=(-60, -40, 1980, 1120)):
            sky13(c, 'grey13', 640, t, 4); drift13(c, 560, 'grey13', 60, -200, 2120, 2, 2, 0, 40, 900, .7); [pine13(c, x, 700, h, 'grey13', i) for i, (x, h) in enumerate(((120, 420), (960, 330), (1800, 440), (1020, 250)))]; drift13(c, 760, 'grey13', 26, -200, 2120, 4, 1, 0, 40)
            mug = lambda c: (head_n(c, -.26, -.38, .105, 'F0C2A0', '9A6FD0', t), _cup(c, -.10, -.30, .085))
            sugar = lambda c: (head_n(c, -.27, -.38, .105, 'A8714C', '2E8C7E', t + 1), rr(c, -.17, -.43, .13, .19, .015), fs(c, 'FFFFFF', .014), text(c, 'SUGAR', -.105, -.32, .036, INK))
            cottage13(c, 470, 880, 600, 'grey13', '3E7A6A', mug, 1.0, .10); cottage13(c, 1450, 880, 600, 'grey13', '9A4A3E', sugar, 1.0, .14); drift13(c, 850, 'grey13', 12, -200, 2120, 9, 0, 0, 40)
            P_ = [(690, 800), (830, 730), (960, 712), (1090, 730), (1230, 800)]; m = ease((u - .15) / .8); c.set_dash([34, 26]); line(c, [(lerp(690, 1230, m * i / 20), 800 - 90 * math.sin(math.pi * m * i / 20)) for i in range(21)], 30, INK) if m > .05 else None; line(c, [(lerp(690, 1230, m * i / 20), 800 - 90 * math.sin(math.pi * m * i / 20)) for i in range(21)], 15, PAPER) if m > .05 else None; c.set_dash([])
            if q > .02:
                with At(c, 960, 700, 150 * q, -.06): [(line(c, [(-.8, -.8 * s), (.8, .8 * s)], .52, INK), ) for s in (-1, 1)]; [line(c, [(-.8, -.8 * s), (.8, .8 * s)], .32, rgb('E8503E')) for s in (-1, 1)]
    fall13(c, t, .9, 1.1)
def head_n(c, x, y, r, sk, hat, t):
    """A neighbour at the window."""
    disc(c, x, y, r); fs(c, sk, .02); sv(c, f'M{x - r * 1.1} {y - r * .1} C{x - r} {y - r * 1.5} {x + r} {y - r * 1.5} {x + r * 1.1} {y - r * .1} Z'); fs(c, hat, .02); [(disc(c, x + e * r * .34, y + r * .14, r * .11), fillc(c, inkk())) for e in (-1, 1)]; c.new_path(); c.arc(x, y + r * .70, r * .22, math.pi * 1.1, math.pi * 1.9); c.set_source_rgb(*inkk()); c.set_line_width(r * .12); c.stroke()
def b_law(c, t, u, d):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *rgb('4A6AB0')); g.add_color_stop_rgb(1, *rgb('A9C2EE')); c.set_source(g); c.paint(); R = random.Random(4); [(disc(c, R.uniform(0, W), (R.uniform(0, H) + t * 70 * R.uniform(.6, 1.3)) % H, R.uniform(4, 11)), fillc(c, (1, 1, 1), .55)) for _ in range(70)]
    k = popk(u + .06, .3, 1.3); utah13(c, 960, 470, 620 * max(.02, k) * lerp(1, 1.05, u / d)); p = popk(u - .75, .22, 2.2); pin13(c, 1040, 330, 150, p)
    if u > .9: [(c.new_path(), c.arc(1040, 330, 40 + 260 * (u - .9 - .3 * i), 0, 7), c.set_source_rgba(1, .85, .5, clamp(1 - (u - .9 - .3 * i) * 1.2)), c.set_line_width(9), c.stroke()) for i in range(3) if 0 < u - .9 - .3 * i < .85]
def b_jail(c, t, u, d):
    """A picture for the police: height lines, a flash, and what he did."""
    c.set_source_rgb(*rgb('B9C3D8')); c.paint(); [line(c, [(0, y), (W, y)], 7 if i % 2 else 13, rgb('7A88AA'), .8) for i, y in enumerate(range(80, 1080, 120))]; [text(c, q, 120, y - 16, 54, rgb('5A6890')) for q, y in (("6'", 320), ("5'", 560), ("4'", 800))]; k = ease(u / d)
    with Cam(c, lerp(1.0, 1.06, k), 960, 500):
        c.translate(0, -92); bust(c, 960, 430, 200, t, hands=((-1.75, 2.25), (1.75, 2.25)), mood='tired', look=(.1, .1), pack=False, blink=bl(t)); rr(c, 560, 700, 800, 260, 18); fill_stroke(c, INK, 16); rr(c, 584, 722, 752, 216, 8); c.set_source_rgba(1, 1, 1, .5); c.set_line_width(5); c.stroke(); text(c, 'WENT NEXT DOOR', 960, 812, 84, PAPER); text(c, 'FOR SUGAR', 960, 904, 84, SUN); [(disc(c, x, 830, 48), fill_stroke(c, EMBER, 15, INK)) for x in (560, 1360)]
    q = u - .55; wash(c, (1, 1, 1), clamp(1 - q / .22) * .9) if 0 <= q < .22 else None
def b_nobody(c, t, u, d):
    k = ease(u / d); front13(c, t, 'grey13', (960, lerp(610, 560, k), lerp(1.15, .92, k)), ft=8.4, lit=lambda f, q: 1.0 if (f, q) == (1, 4) else 0.0, snowfall=1.4, wind=1.6)
def b_forty(c, t, u, d):
    a = wd('n2c', 'now') - .12; late = t >= a; k = ease(u / d)
    if not late: room(c, t, 'dark13', (800, 500, lerp(1.15, 1.2, k)), k=.60, lamp=.25, n=40, who=_bedhead(t, 'happy', (0, 0), blink=1.0), at=33, cold=.3)
    else:
        z = t - a; room(c, t, 'pale13', (800, 500, 1.2), k=.84, lamp=0, n=31, cold=.3, who=lambda c: head(c, 716, 486, 84, 'shock' if z > .5 else 'calm', look=(1.0 * math.sin(max(0, z - .3) * 5), .1), halo=False, tilt=.06), at=27)
    n = '31' if late else '40'; q = popk(t - (a if late else wd('n2c', 'forty') - .1), .22, 1.7)
    if q > .02:
        with At(c, 1560, 330, q, .06): rr(c, -190, -140, 380, 250, 32); fill_stroke(c, PAPER, 15); text(c, n, 0, 52, 200, EMBER if late else INK)
    if late: wash(c, (1, 1, 1), clamp(1 - (t - a) / .16) * .75)
def b_flour(c, t, u, d):
    say = t > wd('n2d', 'that') - .1; k = ease(u / d); kitchen13(c, t, 'pale13', (lerp(960, 1040, k), lerp(620, 600, k), lerp(1.06, 1.22, k)), k=.90, stack=40, flour=1.0, actors=lambda c: (him13(c, 1120, 900, 520, facing=1, mood='smug' if say else 'calm', look=(-.5, .5) if not say else (0, 0), hands=((-.13, .19), (.15, .19)) if not say else ((-.15, .16), (.05, .02)), blink=bl(t)), [(oval(c, 1120 + a, 512 + b, 20, 14), fillc(c, (1, 1, 1), .85)) for a, b in ((-46, 40), (38, 52), (-10, -60))]))
def _floor(c, t, x0=0.0):
    """The kitchen floor from right above, a sea of flour."""
    c.set_source_rgb(*rgb('4C5876')); c.paint(); [line(c, [(x - x0 % 190, -20), (x - x0 % 190, H + 20)], 6, rgb('36405E')) for x in range(-190, 2300, 190)]; [line(c, [(-20, y), (W + 20, y)], 6, rgb('36405E')) for y in range(60, 1100, 190)]
    c.save(); c.translate(-x0, 0); R = random.Random(8); c.new_path(); n = 90; P_ = [(-300 + 3600 * i / n, 150 + 60 * math.sin(i * .5) + 30 * math.sin(i * 1.7)) for i in range(n + 1)] + [(3300 - 3600 * i / n, 930 + 54 * math.sin(i * .6 + 1) + 28 * math.sin(i * 1.9)) for i in range(n + 1)]; c.move_to(*P_[0]); [c.line_to(*p) for p in P_[1:]]; c.close_path(); fillc(c, 'F6F0E2'); [(disc(c, R.uniform(-200, 3200), R.choice((R.uniform(30, 160), R.uniform(920, 1040))), R.uniform(4, 22)), fillc(c, 'F6F0E2')) for _ in range(120)]; [(oval(c, R.uniform(-200, 3200), R.uniform(200, 900), R.uniform(40, 160), R.uniform(12, 40), R.uniform(-.4, .4)), fillc(c, 'E6DCC8', .55)) for _ in range(60)]; c.restore()
PRN = [(330, 640, 1.42, 1), (700, 380, 1.50, -1), (1080, 640, 1.60, 1), (1450, 372, 1.52, -1), (1830, 630, 1.60, 1), (2210, 380, 1.50, -1), (2590, 640, 1.55, 1)]
def boot13(c, x, y, s, rot=0.0):
    """One of his boots, from right above."""
    with At(c, x, y, s, rot): sv(c, 'M-.24 -.26 C-.26 -.58 .26 -.58 .24 -.26 C.22 -.02 .18 .10 .19 .28 C.19 .50 -.19 .50 -.19 .28 C-.18 .10 -.22 -.02 -.24 -.26 Z'); fs(c, 'FF7A3C', .05); curve(c, 'M-.20 -.30 C-.14 -.46 .14 -.46 .20 -.30', .03, 'FFB07A', .9); rr(c, -.19, .02, .38, .90, .16); fs(c, '35406E', .05); [(line(c, [(-.10, -.22 + .10 * i), (.10, -.18 + .10 * i)], .04, Q('FFF6E6'))) for i in range(2)]
def b_prints(c, t, u, d):
    x0 = lerp(-60, 860, ease(u / (d - .5))); a = wd('n2d', 'that', 1) - .12; _floor(c, t, x0); c.save(); c.translate(-x0, 0); [print13(c, x, y, 330, r, sd, col=rgb('8C8296'), claws=.85) for x, y, r, sd in PRN]; q = ease((t - a) / .25)
    st = lerp(1480, 1390, q); boot13(c, st, 900, 330, .06 - .10 * q); boot13(c, st + 200, 890 + 60 * q, 330, .10); c.restore(); vignette(c, .35)
def b_long(c, t, u, d):
    """What he remembers: a blizzard on a lake, bare footprints, and the one at the end of them turns round (Long 6)."""
    a = wd('n2e', 'turned') - .05; k = ease(u / d); q = ease((t - a) / .28)
    with light13('storm13', k=.86):
        with Look(c, lerp(860, 1130, k), lerp(560, 580, k), lerp(1.04, 1.5, k), box=(-60, -40, 1980, 1120)):
            sky13(c, 'storm13', 500, t, 2); drift13(c, 470, 'storm13', 14, -200, 2120, 3, 1, 0, 40); drift13(c, 610, 'storm13', 10, -200, 2120, 5, 0, 0, 40)
            for i in range(9): x = lerp(300, 1230, (i / 8) ** .9); y = lerp(880, 706, (i / 8) ** .8); s = lerp(130, 46, i / 8); c.save(); c.translate(x, y + (s * .30 if i % 2 else 0)); c.scale(1, .5); print13(c, 0, 0, s, 1.2, 1 if i % 2 else -1, col=sn('storm13', 3), claws=0); c.restore()
            X, Y, S_ = 1330, 712, 300; f = 1 if q < .5 else -1; sq = max(.08, abs(1 - 2 * q)); glow(c, X + 60, Y - 60, 420, SUN, .55); c.save(); c.translate(X, 0); c.scale(sq, 1); c.translate(-X, 0)
            if q < .5: him13(c, X, Y, S_, bare=True, facing=1, hands=((-.13, .17), (.22, .03)), look=(1, 0), mood='calm')
            else: him13(c, X, Y, S_, bare=True, facing=-1, hands=((.13, .17), (-.24, .03 - .10 * abs(math.sin(t * 6)))), look=(-.3, 0), mood='smug')
            sv(c, f'M{X - S_ * .11} {Y - S_ * .56} C{X - S_ * .18} {Y - S_ * .3} {X - S_ * .21} {Y - S_ * .2} {X - S_ * .22} {Y - S_ * .10} L{X + S_ * .22} {Y - S_ * .10} C{X + S_ * .21} {Y - S_ * .2} {X + S_ * .18} {Y - S_ * .3} {X + S_ * .11} {Y - S_ * .56} Z'); fs(c, '3A4E94', 9); line(c, [(X, Y - S_ * .5), (X, Y - S_ * .12)], 4, inkk(), .6); rr(c, X - S_ * .14, Y - S_ * .59, S_ * .28, S_ * .08, 9); fs(c, 'EADFC2', 7); c.restore(); lantern13(c, X + (70 if q < .5 else -76), Y - 92, 44, t); curve(c, f'M{X - 20} {Y - 90} C{X - 300} {Y - 30} {X - 700} {Y - 110} {X - 1500} {Y + 20}', 9, 'E8354A')
        fall13(c, t, 1.0, 1.4)
    g = cairo.RadialGradient(960, 540, 520, 960, 540, 1150); g.add_color_stop_rgba(0, 1, .98, .92, 0); g.add_color_stop_rgba(.62, 1, .98, .92, .16); g.add_color_stop_rgba(1, 1, .98, .92, 1); c.set_source(g); c.paint(); fade_in(c, u, .18, (1, .98, .92))
def b_story(c, t, u, d):
    kitchen13(c, t, 'pale13', (1040, 420, 1.5), k=.86, stack=40, flour=1.0); wash(c, (.06, .06, .16), .18); bust(c, 960, 480, 215, t, hands=((-1.15, 3.0), (1.15, 3.0)), mood='tired', look=(0, 0) if u > .5 else (.8, -.7), pack=False, blink=1.0 if .62 < u < .78 else 0.0); fade_in(c, u, .14, (1, .98, .92))
def b_check(c, t, u, d):
    k = ease(u / d); x = lerp(1720, 1300, clamp(u / 1.25)); run = u < 1.2; lob(c, t, 'pale13', (lerp(1560, 1320, k), lerp(600, 560, k), lerp(1.05, 1.2, k)), k=.88, lamp=.3, ft=9.6, light=.7, actors=lambda c: him13(c, x, 985, 400, mood='scared' if run else 'calm', look=(-.6, -.9 if not run else -.2), **(runk(t, 1.0, -1) if run else dict(facing=-1, hands=((-.15, .19), (.15, .19)), tilt=.06))))
def b_c8(c, t, u, d): k = ease(u / d); lob(c, t, 'pale13', (BOARDX + 60, BOARDY + 104, lerp(3.2, 3.6, k)), lamp=.3, k=.86, ft=9.6, light=.7)
def b_relief(c, t, u, d):      # behind him forty keys tremble, and he does not see it
    k = ease(u / d); a = wd('n2g', "that's") - .05; lob(c, t, 'pale13', (lerp(960, 930, k), 400, 1.62), lamp=.3, k=.86, ft=9.6, light=.7, minute=int(minute13(t))); w = clamp(1 - abs(u - .75) / .5); bust(c, 1330, 520, 190, t, hands=((-1.15, 3.0), (lerp(1.15, .35, w), lerp(3.0, -.62, w))), mood='smug' if t > a else 'happy', look=(-.2, 0), pack=False, blink=bl(t, .4)); vignette(c, .2)
def _hallwall(c, t, k=.62):
    """A piece of the hallway: the door with a twelve on it and the carpet before it."""
    c.rectangle(-20, -20, 1960, 800); fl8(c, 'EFDDB9'); [line(c, [(x, 0), (x, 560)], 10, Q('D6BD8E'), .7) for x in range(20, 1960, 110)]; c.rectangle(-20, 540, 1960, 250); fl8(c, 'B87848'); [line(c, [(x, 560), (x, 770)], 5, inkk(), .2) for x in range(10, 1960, 74)]; c.rectangle(-20, 530, 1960, 28); fs(c, '8A5534', 8); c.rectangle(-20, 776, 1960, 28); fs(c, '8A5534', 8); c.rectangle(-20, 804, 1960, 400); fl8(c, 'C8423E'); [line(c, [(-20, y), (1960, y)], 6, Q('FFD98A'), .5) for y in (842, 1040)]
def b_slip(c, t, u, d):
    a = wd('n2h', 'slippers') - .75; q = ease((t - a) / .35); op = lerp(1.0, .16, ease((u - 2.0) / .45)) if u > 2.0 else 1.0; crouch = q * (1 - ease((u - a + S0('n2h') - 1.0) / .3))
    with light13('dark13', k=.62):
        with Look(c, 960, lerp(640, 700, ease(u / d)), lerp(1.0, 1.10, ease(u / d)), box=(-20, -20, 1960, 1240)):
            _hallwall(c, t); rr(c, 700, 60, 520, 750, 12); fs(c, '8A5534', 14); c.rectangle(736, 96, 448, 712); fillc(c, mix(Q('2A2038'), INK, .4)); c.save(); c.rectangle(736, 96, 448, 712); c.clip(); glow(c, 900, 500, 560, rgb('FFD07A'), .30 * op)
            x = lerp(960, 900, ease((u - 1.5) / .4)); him13(c, x, 830 + 10, 560, mood='scared', look=(.5 * math.sin(t * 2.2), .4 if u < 1.6 else 0), hands=((-.12, .20), (.12, .20)) if u < a - S0('n2h') + .3 else ((-.15, .05), (.13, .19)), crouch=.0, blink=bl(t)); c.restore()
            w = 448 * (1 - .80 * op); poly(c, [(1184 - w, 96 - 30 * op), (1184, 96), (1184, 808), (1184 - w, 808 + 46 * op)]); fs(c, '9A4A3E', 12); c.save(); c.translate(1184 - w, 0); c.scale(w / 448, 1); rr(c, 60, 150, 328, 260, 10); c.set_source_rgba(*inkk(), .4); c.set_line_width(8); c.stroke(); rr(c, 60, 460, 328, 290, 10); c.set_source_rgba(*inkk(), .4); c.stroke(); text(c, '12', 224, 330, 130, Q('F2C14E')); c.restore()
            if q > .02: slippers13(c, 960, lerp(700, 930, q), 210); 
            p = popk(t - a - .30, .25, 1.6)
            if p > .02:
                with At(c, 1330, 900, p, .07): rr(c, -170, -86, 340, 160, 10); fill_stroke(c, rgb('FFFDF6'), 11, inkk()); text(c, 'BE MY', 0, -14, 66, rgb('2A2F55'), font='Patrick Hand', bold=True); text(c, 'GUEST', 0, 52, 66, rgb('C8423E'), font='Patrick Hand', bold=True)
    vignette(c, .35)
def b_frisbee(c, t, u, d):
    b = [.95, 1.35, 1.75]; hit = max([math.exp(-(u - q) * 9) for q in b if u >= q] or [0]); lift_ = min([abs(u - q) for q in b] + [.3]) / .3 if u > .6 else 1.0
    room(c, t, 'pale13', (1150, 560, lerp(1.45, 1.55, ease(u / d))), k=.62, lamp=.5, n=0, cold=1.0, pancakes=4, actors=lambda c: (him13(c, 1040, 905, 440, facing=1, mood='cold', shiver=1, look=(.7, .2), hands=((-.05, .12), (.27, lerp(.10, -.12, clamp(lift_)))), blink=bl(t)), c.save(), c.translate(1040 + .27 * 440 + 40, 905 - 440 * .56 + 440 * lerp(.10, -.12, clamp(lift_)) - 6), c.rotate(-.18), oval(c, 34, 0, 62, 14), fs(c, 'D7E6F5', 8), oval(c, 34, -3, 48, 7), fl8(c, 'FFFFFF', .7), c.restore(), breath(c, 1080, 560, 70, t, 1.3, .8)))
    [boom13(c, 'TOK', 1330 + 90 * i, 300 + 40 * (i % 2), 110, u - q, 'BFE6FF', (-.12, .06, -.05)[i], .55) for i, q in enumerate(b)]
def b_dream(c, t, u, d):
    k = popk(u - .35, .3, 1.3); a = wd('n2i', 'nice') - .1; room(c, t, 'dark13', (820, 540, 1.3), k=.52, lamp=.2, n=31, who=lambda c: head(c, 716, 486, 84, 'cold', look=(.7, -.6), halo=False, shiver=1), at=27, cold=.9)
    cloudbubble13(c, 1440, 380, 700, 540, (940, 500), k, lambda c: (boilerface13(c, 1550, 630, 410, t), him13(c, 1320, 630, 330, facing=1, mood='happy', look=(.5, -.2), hands=((-.10, .06), (.32, .02)), lean=.10 * ease((t - a) / .4)), [text(c, '♥', 1390 + 50 * i, 260 - ((t * 60 + 50 * i) % 120), 60, EMBER) for i in range(2)] if t > a else None), t)
def b_down(c, t, u, d):
    v = clamp(u / (d - .1)); P_ = [(0, (1, 3.4)), (.22, (1, 2.55)), (.30, (0, 2.9)), (.50, (0, 2.1)), (.58, (-1, 2.9)), (1.0, (-1, 1.5))]; i = max(j for j in range(len(P_) - 1) if P_[j][0] <= v); (a, p), (b, q) = P_[i], P_[i + 1]; w = (v - a) / (b - a); f, r = (p[0], lerp(p[1], q[1], w)) if p[0] == q[0] else (lerp(p[0], q[0], w), lerp(p[1], q[1], w)); x, y = HX - HW / 2 + 10 + 140 * r, GY - 150 * (f + 1) + 8 + 114
    cut13(c, t, 'storm13', (lerp(960, 760, ease(v)), lerp(640, 930, ease(v)), lerp(1.25, 1.75, ease(v))), ft=10.5, inside=lambda c: (glow(c, x, y - 40, 190, SUN, .60), hero(c, x, y, 78, halo=False, pack=False, mood='scared', **{q: w_ for q, w_ in walkk(t, 1.6, -1).items() if q != 'lean'}), disc(c, x - 26, y - 34, 9), fillc(c, 'FFE9A8')))
def _lookdoor(c, t, x, mood='scared', s=430, reach=0.0, lan=True, look=(.8, -.1), **k): h = (lerp(.24, .40, reach), lerp(.02, .06, reach)); him13(c, x, 905, s, facing=1, mood=mood, look=look, hands=((-.20, .02) if lan else (-.15, .19), h if reach > .02 else (.15, .17)), **k); lantern13(c, x - .20 * s, 905 - s * .56 + .02 * s + 52, 46, t) if lan else None
def b_door(c, t, u, d):
    k = ease(u / d); r = ease((t - wd('n2j', 'handle') + .12) / .3); x = lerp(860, 1130, ease(u / 1.1)); go = u < 1.05; cell(c, t, (lerp(1000, 1290, k), lerp(560, 560, k), lerp(1.05, 1.42, k)), k=.52, light=1, actors=lambda c: (glow(c, x - 80, 720, 520, SUN, .35), _lookdoor(c, t, x, 'scared' if r < .6 else 'shock', reach=r, blink=bl(t), **(dict(feet=walkk(t)['feet']) if go else {}))))
def b_note1(c, t, u, d):
    k = ease(u / d); cell(c, t, (lerp(1400, 1466, k), lerp(560, 560, k), lerp(1.7, 2.5, k)), k=.46, light=1, actors=lambda c: (glow(c, 1340, 560, 420, SUN, .30 + .16 * k), _lookdoor(c, t, 1190, 'scared', look=(.9, -.5))))
def b_noboiler(c, t, u, d):
    h = beat13(t) if t > B2 - .05 else 0.0; k = ease(u / d); f = .5 + .5 * flick(t)
    with light13('cell13', k=.62): c.set_source_rgb(*Q('3E7A6A')); c.paint(); rr(c, 130, -200, 1660, 1500, 60); c.set_source_rgba(*inkk(), .45); c.set_line_width(26); c.stroke()
    glow(c, 820, 420, 1000, SUN, .30 * f + .10); c.save(); c.translate(6 * h * math.sin(t * 70), 5 * h * math.sin(t * 57))
    with light13('warm13'): note13(c, 960, 480, 760 * lerp(1.0, 1.06, k), -.035 + .012 * h * math.sin(t * 60))
    c.restore(); g = cairo.LinearGradient(0, 860, 0, 1080); g.add_color_stop_rgba(0, 1, .6, .25, 0); g.add_color_stop_rgba(1, 1, .6, .25, .55 + .3 * h); c.set_source(g); c.paint(); boom13(c, 'THUMP', 470, 850, 170, t - B2, 'FFE08A', -.05, 1.1); vignette(c, .5)
def b_back(c, t, u, d):
    k = clamp((u - .25) / (d - .2)); x = lerp(1120, 700, k); cell(c, t, (lerp(1180, 1020, ease(k)), 560, lerp(1.18, 1.05, k)), k=.50, light=1, actors=lambda c: (glow(c, x - 80, 720, 480, SUN, .35), _lookdoor(c, t, x, 'smug' if u > .9 else 'shock', look=(.9, 0), feet=walkk(-t, .8)['feet'], wet=1.0)))
def b_bed(c, t, u, d): k = ease(u / d); room(c, t, 'dark13', (lerp(860, 900, k), 520, lerp(1.2, 1.28, k)), k=.42, lamp=0, n=31, who=lambda c: head(c, 716, 486, 84, 'scared', look=(1, -.05), halo=True, blink=1.0 if .5 < u < .63 else 0.0), at=27, cold=.6)
# ---------------- the hallway, out of the eyes of somebody who is warm ----------------
STEP, N_ = 1.22, 7; ENDZ = STEP * 6 + 1.35 + .75
def go13(t): return keyed([(LAMPS[0] - 1.2, -3.2), (LAMPS[0], -1.95), (LAMPS[6], -1.95 + STEP * 6), (LAMPS[6] + 1.15, ENDZ - 1.70), (LAMPS[6] + 3, ENDZ - 1.6)])(t)
def pov13(c, t, go, lampf, amb=.10, eye=.86):
    F = 1000.0; bob = .035 * abs(math.sin(go * 3.6)); sway = .05 * math.sin(go * 1.8); NEAR = .30
    def P(X, Y, Z): z = max(NEAR, Z - go); return 960 + F * (X - sway) / z, 560 - F * (Y - eye - bob) / z, F / z
    Zs = [STEP * i for i in range(-4, 8)] + [ENDZ]; Lz = [STEP * i + 1.35 for i in range(N_)]
    def b(z): return clamp(amb + sum(lampf(i) * .98 * math.exp(-((z - lz) / 1.12) ** 2) for i, lz in enumerate(Lz)))
    c.set_source_rgb(.02, .02, .07); c.paint(); cold = rgb('1B2458')
    def shade(col, v): return mix(mix(rgb('080A20'), mix(rgb(col), cold, .62), min(1, amb * 3.2)), rgb(col), clamp((v - amb) / (1 - amb)))
    v = b(ENDZ); a, e = P(-1.35, 0, ENDZ)[:2], P(1.35, 2.62, ENDZ)[:2]; c.rectangle(a[0], e[1], e[0] - a[0], a[1] - e[1]); fillc(c, shade('E9D3A8', v)); a, e = P(-1.35, 0, ENDZ)[:2], P(1.35, .92, ENDZ)[:2]; c.rectangle(a[0], e[1], e[0] - a[0], a[1] - e[1]); fillc(c, shade('B87848', v)); a, e, s = P(-.55, 0, ENDZ)[:2], P(.55, 2.12, ENDZ)[:2], P(0, 0, ENDZ)[2]; c.rectangle(a[0], e[1], e[0] - a[0], a[1] - e[1]); fill_stroke(c, shade('8A5534', v), .03 * s, shade('161832', v)); a, e = P(-.46, 0, ENDZ)[:2], P(.46, 2.02, ENDZ)[:2]; c.rectangle(a[0], e[1], e[0] - a[0], a[1] - e[1]); fill_stroke(c, shade('9A4A3E', v), .03 * s, shade('161832', v)); x, y, _ = P(0, 1.50, ENDZ); text(c, '12', x, y, .34 * s, shade('F2C14E', v)); x, y, _ = P(-.36, 1.0, ENDZ); disc(c, x, y, .035 * s); fillc(c, shade('F2C14E', v)); rr(c, x - .02 * s, y - .02 * s, .17 * s, .04 * s, .02 * s); fill_stroke(c, shade('F2C14E', v), .012 * s, shade('161832', v))
    [(rr(c, P(q, 1.14 - .30 * j, ENDZ)[0], P(q, 1.14 - .72 * j if j else 1.92, ENDZ)[1], .62 * s, .62 * s, .02 * s), c.set_source_rgba(*INK, .0), c.set_line_width(2), c.stroke()) for q in (-.31,) for j in (0,)]
    for i in range(len(Zs) - 2, -1, -1):
        z0, z1 = Zs[i], Zs[i + 1]
        if z1 - go < NEAR + .02: continue
        vm = b((z0 + z1) / 2)
        for (Xa, Ya), (Xb, Yb), col in (((-1.35, 0), (1.35, 0), 'B9764A'), ((-1.35, 2.62), (1.35, 2.62), 'F2E4C6'), ((-1.35, 0), (-1.35, 2.62), 'E9D3A8'), ((1.35, 0), (1.35, 2.62), 'E9D3A8'), ((-.62, .004), (.62, .004), 'C8423E'), ((-1.35, .0), (-1.35, .92), WAIN), ((1.35, .0), (1.35, .92), WAIN)):
            p = [P(Xa, Ya, z0)[:2], P(Xb, Yb, z0)[:2], P(Xb, Yb, z1)[:2], P(Xa, Ya, z1)[:2]]; poly(c, p); g = cairo.LinearGradient((p[0][0] + p[1][0]) / 2, (p[0][1] + p[1][1]) / 2, (p[2][0] + p[3][0]) / 2, (p[2][1] + p[3][1]) / 2); g.add_color_stop_rgb(0, *shade(col, b(max(z0, go + NEAR)))); g.add_color_stop_rgb(.5, *shade(col, vm)); g.add_color_stop_rgb(1, *shade(col, b(z1))); c.set_source(g); c.fill_preserve(); c.set_line_width(1.2); c.stroke()
        for sx in (-1, 1):
            line(c, [P(sx * 1.35, .92, z0)[:2], P(sx * 1.35, .92, z1)[:2]], max(2, 9 / max(.6, z0 - go)), shade(WAIND, vm)); d0, d1 = z0 + .22, z0 + 1.0
            if i > len(Zs) - 3 or d1 - go < NEAR + .1: continue
            p = [P(sx * 1.33, 0, d0)[:2], P(sx * 1.33, 2.02, d0)[:2], P(sx * 1.33, 2.02, d1)[:2], P(sx * 1.33, 0, d1)[:2]]; poly(c, p); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, shade('9A4A3E', vm), 13 / max(.8, z0 - go), shade('161832', vm)); hx, hy, hs = P(sx * 1.30, 1.0, d1 - .12); disc(c, hx, hy, .035 * hs); fillc(c, shade('F2C14E', vm))
            if d0 - go > .55: nx, ny, ns = P(sx * 1.33, 1.55, (d0 + d1) / 2); c.save(); c.translate(nx, ny); c.scale(.5, 1); text(c, str((34 if sx < 0 else 33) - 2 * i), 0, .06 * ns, .20 * ns, shade('F2C14E', vm)); c.restore()
    for i in range(N_ - 1, -1, -1):
        if Lz[i] - go < .5: continue
        x, y, s_ = P(0, 2.58, Lz[i]); q = lampf(i); line(c, [(x, y - .04 * s_), (x, y + .08 * s_)], .02 * s_, shade('161832', .5)); oval(c, x, y + .13 * s_, .17 * s_, .075 * s_); fill_stroke(c, mix(shade('8A8E9E', amb), rgb('FFF3C4'), q), .022 * s_, shade('161832', .5 + q)); (glow(c, x, y + .14 * s_, 1.15 * s_, rgb('FFD07A'), .55 * q) if q > .03 else None)
def lampon(t):
    def f(i):
        q = t - LAMPS[i]
        return 0.0 if q < 0 else 1.0 if q > .16 else (.75 if q < .05 else .25 if q < .09 else .9)
    return f
def b_hall(c, t, u, d): pov13(c, t, go13(t), lampon(t)); vignette(c, .45)
def b_room(c, t, u, d):
    q = clamp((t - T_HANDLE) / .35); room(c, t, 'dark13', (lerp(1560, 1600, ease(u / d)), 560, lerp(1.45, 1.6, ease(u / d))), k=.40, lamp=0, n=31, cold=.12, doorlight=1.0, shadow=ease((u - .10) / .3), handle=ease(q)); vignette(c, .45)
SHOTS_B = [(CS[2], n2_card), (S0('n2a') - .12, b_white), (_cut(A('n2a', 8), -.14), b_great), (S0('n2b') - .12, b_out), (_cut(A('n2b', 11)), b_aval), (_cut(A('n2b', 27)), b_next), (_cut(A('n2b', 37)), b_law), (_cut(A('n2b', 46)), b_jail), (S0('n2c') - .12, b_nobody), (_cut(A('n2c', 8)), b_forty), (S0('n2d') - .12, b_flour), (_cut(A('n2d', 12)), b_prints), (S0('n2e') - .12, b_long), (_cut(A('n2e', 13)), b_story), (S0('n2f') - .12, b_check), (S0('c8') - .60, b_c8), (S0('n2g') - .10, b_relief), (S0('n2h') - .14, b_slip), (S0('n2i') - .14, b_frisbee), (_cut(A('n2i', 11)), b_dream),
           (S0('n2j') - .12, b_down), (_cut(A('n2j', 7)), b_door), (_cut(A('n2j', 13)), b_note1), (S0('n2k') - .12, b_noboiler), (S0('n2l') - .10, b_back), (S0('n2m') - .14, b_bed), (LAMPS[0] - .45, b_hall), (T_HANDLE - .42, b_room)]
