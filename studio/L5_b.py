"""Long 5, second part: night two (he leaves the phone) and night three (he learns how a button works)."""
from L5_a import *
from runstory import carrier
RB = .52        # where on the cord the red ribbon is, from the end of night two on
SUNB = (300, 150, 74)

# ---------------- day two ----------------
def s_noon(c, t, u, d):
    """The sun climbs, and the only shade there is gets smaller."""
    k = ease(u / d); wide5(c, t, 'heat5', 470, 1080, 900, sun=(lerp(250, 760, k), lerp(520, 130, k), 92), hz=640, free=(500, 1600), shimmer_=.8, trees=((250, 760, 250, 8),), shadow=(lerp(.95, .34, k), .10, .40), z=cam(u, d, 1.0, 1.05), front=lambda c: him5(c, 640, 930, 270, t, mood='tired', look=(.3, -.9), hands=((-.15, .19), (.09, -.16)))); vignette(c, .3, (.4, .15, .05))
def s_shadow1(c, t, u, d):
    """A hundred degrees. He hops over the hot sand, to the one dark spot in the picture."""
    t0 = t - u; a = A('n2a', 17) - t0; x = lerp(-60, 1080, ease(u / (a + .25))); hop = abs(math.sin(u * 9)) * 60 * (1 - ease((u - a - .1) / .3)); v = u < a + .2
    wide5(c, t, 'noon5', 620, 820, 900, sun=(300, 120, 96), hz=620, free=(300, 1700), shimmer_=1.0, shadow=(.62, .10, .52), z=cam(u, d, 1.0, 1.08), cx=1000, cy=640, front=lambda c: him5(c, x + 60, 950 - hop, 290, t, mood='shock' if v else 'calm', look=(.8, .2) if v else (-.2, -.3), hands=((-.24, -.10), (.24, -.10)) if v else None, lean=.12 * v, feet=((-.10, -.08), (.11, -.02)) if v and hop > 25 else None))
    k = pop(t, A('n2a', 18) - .05, .22); tag3(c, 'SHADOW: 1', 1500, 300, 84, k, INK, PAPER, .05); vignette(c, .3, (.4, .15, .05))
def s_oven(c, t, u, d):
    """The sign changes its mind."""
    t0 = t - u; a = A('n2b', 5) - t0; k = ease((u - a) / .18); hot = ease((u - .3) / 1.2)
    def inside(c):
        g = cairo.LinearGradient(0, -.03, 0, -.87); g.add_color_stop_rgba(0, 1, .30, .08, .75 * hot); g.add_color_stop_rgba(1, 1, .72, .25, .30 * hot); c.rectangle(-.24, -.87, .48, .84); c.set_source(g); c.fill()
        for i in range(3): x = -.10 + .11 * i; line(c, [(x + .014 * math.sin(q * .42 + t * 5 + i), -.22 - q * .018) for q in range(28)], .014, rgb('FFE7A8'), .75 * hot)
    def front(c):
        if k < .02: return
        c.save(); c.translate(0, -.932); c.scale(1, max(.02, abs(2 * k - 1))); 
        if k > .5: rr(c, -.290, -.068, .580, .135, .022); fill_stroke(c, rgb('E8502E'), .016, INK); text(c, 'OVEN', 0, .037, .104, PAPER, track=.012)
        c.restore()
        [(c.new_path(), c.arc(-.16 + .16 * i, -.145, .036 * pop(u, a + .10 * i, .16), 0, 2 * math.pi), fill_stroke(c, PAPER, .012, INK), line(c, [(-.16 + .16 * i, -.145), (-.16 + .16 * i + .026 * math.cos(-2 + i + 3 * ease((u - a) / .8)), -.145 + .026 * math.sin(-2 + i + 3 * ease((u - a) / .8)))], .012, INK)) for i in range(3) if pop(u, a + .10 * i, .16) > .05]
    with Look(c, 1000, 560, cam(u, d, 1.0, 1.05)):
        desert5(c, t, 'noon5', hz=640, sun=(260, 130, 90), free=(300, 1700), shimmer_=1.0)
        with light_('noon5'): booth5(c, 1120, 985, 800, t, 0, None, shadow=(.45, .08, .45), extra=inside, front=front); him5(c, 560, 985, 330, t, mood='shock' if u < 1.6 else 'tired', look=(1, -.1), hands=((-.15, .19), (.19, -.05 + .02 * math.sin(t * 9))))
    vignette(c, .3, (.4, .15, .05))
def s_behind(c, t, u, d):
    """Behind it, in the shade. The shade moves on, and his foot is in the sun."""
    a = Z('n2b', 19) - (t - u); wide5(c, t, 'noon5', 760, 760, 960, sun=(230, 130, 90), hz=640, free=(300, 1800), shimmer_=.7, shadow=(lerp(.95, .62, ease((u - .6) / 1.5)), lerp(.06, .15, ease((u - .6) / 1.5)), .55), z=cam(u, d, 1.02, 1.08), cx=1050, cy=640, front=lambda c: sit(c, 1160, 985, 330, t, hug=.7, mood='calm' if u < a - .6 else 'cross', look=(-.2, -.6) if u < a - .6 else (.7, .9))); vignette(c, .3, (.4, .15, .05))
def s_clock(c, t, u, d):
    """From above: a roof, a shadow that goes round, and he goes with it. Then somebody draws the numbers."""
    t0 = t - u; a = A('n2b', 29) - t0; z = cam(u, d, 1.25, 1.10); ang = lerp(2.9, -.35 + 2 * math.pi - 2.2, ease(u / (a + .2))) - 1.2; sandtop5(c, t, 'noon5', 0, 50, z, plants=.25)
    with light_('noon5'), Top(c, 0, 50, z):
        L_ = 318; q = 74; ca, sa = math.cos(ang), math.sin(ang); poly(c, [(-sa * q, ca * q), (ca * L_ - sa * q, sa * L_ + ca * q), (ca * L_ + sa * q, sa * L_ - ca * q), (sa * q, -ca * q)]); fillc(c, rgb('5A2E3A'), .55)
        for i in range(12):
            k = pop(u, a - .05 + .04 * i, .2)
            if k > .02: w = -math.pi / 2 + (i + 1) * math.pi / 6; words5(c, str(i + 1), 372 * math.cos(w), 372 * math.sin(w), 80, k, rgb('8A4A3A'), stroke=.0)
        boothtop5(c, 0, 0, 142); st = int(u * 2.2) * .45; himtop5(c, ca * 226, sa * 226, 86, ang + math.pi / 2, t * 1.4 if u < a else 0, t)
    vignette(c, .3, (.4, .15, .05))
def s_heat(c, t, u, d):
    """One mitten on the sand. Not for long."""
    t0 = t - u; a = A('n2c', 3) - t0; b = A('n2c', 9) - t0; ow = .55 < u < b; sitk = ease((u - b) / .35)
    with Look(c, 960, 640, cam(u, d, 1.0, 1.05)):
        desert5(c, t, 'noon5', hz=470, free=(300, 1800), shimmer_=1.0, mesa=1, trees=((1720, 560, 200, 5),), sun=(230, 120, 70))
        with light_('noon5'):
            poly(c, [(640, 800), (1960, 800), (1960, 1120), (560, 1120)]); fillc(c, rgb('5A2E3A'), .50)
            if u < b: x = 1050; y = 960 - (abs(math.sin(u * 11)) * 70 if ow else 0); him5(c, x, y, 470, t, mood='shock' if ow else 'calm', look=(0, 1), hands=((-.20, .04), (.20, .04)) if ow else ((-.15, .19), (.16, .27)), crouch=.0 if ow else .5)
            else: q = lerp(-90, 0, sitk); book5(c, 1050, 1000, 420, t); sit(c, 1050, 920 + q, 430, t, hug=.6, mood='happy' if u > b + .5 else 'calm', look=(.2, .3))
    k = pop(u, .15, .2) * (1 - ease((u - b) / .2)); tag3(c, 'AIR 100°', 560, 330, 80, k, INK, PAPER, -.03); tag3(c, 'GROUND 130°', 560, 760, 96, pop(u, a, .2) * (1 - ease((u - b) / .2)), PAPER, 'E8502E', .03); fact_tag(c, t, S0('n2c') + .5, A('n2c', 9), 'U.S. ARMY', y=880); vignette(c, .3, (.4, .15, .05))
def s_read(c, t, u, d):
    """A lot of characters."""
    t0 = t - u; a = A('n2c', 24) - t0; nod = ease((u - a) / .3); c.set_source_rgb(*rgb('C98E56')); c.paint(); glow(c, 960, 480, 1000, rgb('FFE0A0'), .5)
    with light_('day5'), Look(c, 960, 520, cam(u, d, 1.0, 1.10), .01 * math.sin(u)):
        rr(c, 290, 90, 1340, 960, 26); fill_stroke(c, rgb('FFC93A'), 18); page5(c, 630, 540, 640, 860, 1, 0, True, 'A'); page5(c, 1290, 540, 640, 860, 2, 0, True, 'B'); line(c, [(960, 112), (960, 970)], 12, INK, .7)
        F = (('E0A67E', '5A3A2A', 'short', 'smile'), ('8A5A3C', '2A2030', 'bald', 'smile'), ('F0C8A4', 'E8A03A', 'messy', 'stern'), ('C98A60', '3A2A4A', 'bald', 'stern'), ('E3AE86', '8A2E2E', 'messy', 'smile'), ('A8684A', 'D8D8E4', 'short', 'smile'))
        for i, (sk, hc, st, mo) in enumerate(F):
            k = pop(u, a + .10 * i, .18, 1.9); x, y = ((470, 280), (800, 470), (520, 700), (1120, 300), (1450, 480), (1190, 720))[i]
            if k > .02:
                with Cam(c, k, x, y): c.new_path(); c.arc(x, y, 92, 0, 2 * math.pi); fill_stroke(c, rgb(('8FD0E8', 'F7A98A', 'B9E08A', 'D8B0F0', 'FFD36A', '9AC0F8')[i]), 11); c.save(); c.arc(x, y, 86, 0, 2 * math.pi); c.clip(); torso(c, x, y - 6, 44, ('2F7A7A', 'C93A46', '5A6AA0', 'E07A3A', '4E9A6A', '7A5AA8')[i], 1.3, skin=sk); folk(c, x, y - 6, 44, sk, hc, st, mood=mo, brow=.45, lit=None); c.restore()
        for k in (-1, 1): line(c, [(960 + k * 1000, 1200), (960 + k * 690, 830)], 150, INK); line(c, [(960 + k * 1000, 1200), (960 + k * 690, 830)], 116, TEAL); c.new_path(); c.arc(960 + k * 680, 810, 92, 0, 2 * math.pi); fill_stroke(c, EMBER, 18)
    vignette(c, .35)
def shelf5(c, t, tod, items, z=1.0, cx=960, cy=560, y=800, lamp=0.0, px=0.0):
    with Look(c, cx, cy, z):
        with Look(c, 960, 540, 1.06): back5(c, t, tod, lamp, px, rail=560, posts=(90, 1840), crack=True)
        with light_(tod):
            AMB[0] = max(AMB[0], .92 * lamp); rr(c, -60, y, W + 120, 60, 10); fill_stroke(c, Q(STEEL), 18, inkk()); line(c, [(-60, y + 14), (W + 60, y + 14)], 6, (1, 1, 1), .5); items(c)
def s_left(c, t, u, d):
    """What people have left on the shelf of a phone."""
    t0 = t - u
    def items(c):
        for a, f in ((A('n2d', 9) - .1, lambda c: duck5(c, 420, 800, 330, t, 1, squeeze=.5 * math.exp(-max(0, t - A('n2d', 9)) * 8) * abs(math.cos((t - A('n2d', 9)) * 20)))), (A('n2d', 12) - .1, lambda c: peach5(c, 960, 800, 330)), (A('n2d', 16) - .1, lambda c: water5(c, 1480, 800, 520))):
            k = ease((t - a) / .16)
            if k > .02: c.save(); c.translate(0, -(1 - k) * 700); f(c); c.restore()
        [words5(c, w, x, 220, 44, pop(u, .15 + .16 * i, .2), rgb('FFF6E9'), rt) for i, (w, x, rt) in enumerate(()) ]
        for i, (w, x, y, rt, sz) in enumerate((('AL + BO 1987', 330, 250, -.06, 58), ('HELLO??', 860, 190, .05, 74), ('CALL MOM', 1300, 300, -.04, 62), ('I PICKED UP', 660, 400, .03, 52))): k = ease((u - .12 * i) / .25); text(c, w, x, y, sz, mix(rgb('2B3A8C'), rgb('E8354A'), i % 2), 'Schoolbell', a=k) if False else (c.save(), c.translate(x, y), c.rotate(rt), text(c, w, 0, 0, sz * max(.05, k), rgb('2B3A8C' if i % 2 else 'C22E48'), 'Schoolbell', stroke=1.5, stroke_col=rgb('2B3A8C' if i % 2 else 'C22E48')), c.restore())
    shelf5(c, t, 'late5', items, z=cam(u, d, 1.0, 1.05)); vignette(c, .3)
def s_forwho(c, t, u, d):
    """The note on the bottle."""
    k = ease((u - .1) / .8); shelf5(c, t, 'late5', lambda c: (water5(c, 700, 800, 900, note=False, lab=''), note_(c, 1120, 470, 700, ['FOR WHOEVER', 'NEEDS THIS'], .04, size=.128)), z=cam(u, d, 1.0, 1.10), cx=1040, cy=480); vignette(c, .35)
def s_drink(c, t, u, d):
    """That's you. All of it goes where it can help."""
    t0 = t - u; a, b = A('n2d', 28) - t0 - .1, A('n2d', 34) - t0; g = clamp((u - a) / (b - a + .3)); dr = a < u < b + .3
    with Look(c, 960, 520, cam(u, d, 1.0, 1.06)):
        back5(c, t, 'late5', rail=760, posts=(120, 1800))
        with light_('late5'):
            x, y, r = 800, 460, 215
            if u < a: talk_ = 0; bust(c, x, y, r, t, bends=(1, 1), hands=((-1.1, 3.0), (1.55, 1.3)), mood='shock' if u < .8 else 'happy', look=(.8, .2)); c.save(); c.translate(x + r * 1.62, y + r * 2.3); water5(c, 0, 0, 470, 1.0, lab='FOR YOU'); c.restore()
            elif dr:
                bust(c, x, y, r, t, hands=((-1.1, 3.0), None), mood='calm', blink=1, tilt=-.20); gl = .5 + .5 * math.sin(u * 14); c.save(); c.translate(x + r * 1.75, y - r * .75); c.rotate(-2.05 - .1 * g); water5(c, 0, 0, 440, 1 - g * .95, lab=''); c.restore(); sleeve(c, (x + r * .82, y + r * 1.75), (x + r * 1.18, y - r * .20), r, -1)
            else: bust(c, x, y, r, t, bends=(1, 1), hands=((-1.1, 3.0), (1.55, 1.3)), mood='happy'); c.save(); c.translate(x + r * 1.62, y + r * 2.3); water5(c, 0, 0, 470, .0, lab='EMPTY'); c.restore()
            # where the water is now
            X, Y, w, h = 1500, 760, 170, 560; rr(c, X - w / 2, Y - h, w, h, 60); fillc(c, INK, .55); c.save(); rr(c, X - w / 2, Y - h, w, h, 60); c.clip(); c.rectangle(X - w, Y - h * (.10 + .82 * g) + 6 * math.sin(t * 6), 2 * w, h * 2); fillc(c, '6CC4F4'); c.restore(); rr(c, X - w / 2, Y - h, w, h, 60); c.set_source_rgb(*INK); c.set_line_width(18); c.stroke(); text(c, 'YOU', X, Y - h - 36, 74, PAPER, stroke=12)
    fact_tag(c, t, A('n2d', 30) - .1, S1('n2d') + .1, 'NATIONAL PARK SERVICE', y=880); vignette(c, .35)
def booth_photo(c, t, tod='day5', cut=False, s=300, who=None, **k):
    desert5(c, t, tod, hz=600, plants=.7, z=.62, zx=0, zy=0) if False else None
    c.save(); c.scale(.5, .5); c.translate(-960, -640); desert5(c, t, tod, hz=640, free=(500, 1400), plants=.8, trees=((420, 760, 240, 3), (1500, 730, 200, 5))); 
    with light_(tod): (booth5(c, 960, 900, 600, t, 0, who, **k) if not cut else (rr(c, 760, 876, 400, 34, 8), fill_stroke(c, Q('A9A6B0'), 9, inkk())))
    c.restore()
def s_real(c, t, u, d):
    """This was once true."""
    paperbg5(c); k = out_back(u / .3, 1.4)
    with Look(c, 960, 540, cam(u, d, 1.0, 1.08)):
        photo5(c, 700, 470, 900, 560, lambda c: booth_photo(c, t), -.035, 'MOJAVE DESERT', max(.02, k)); photo5(c, 1430, 520, 520, 420, lambda c: (c.save(), c.scale(.62, .62), c.translate(-960, -560), desert5(c, t, 'day5', hz=560, plants=1.0), road5(c, 0, 0, 'day5', 1, 700, 200), booth5(c, 1180, 640, 110, t, 0), c.restore()), .06, 'MILES AWAY', pop(t, A('n2e', 11) - .1, .25))
    stamp(c, 'TRUE STORY', 1420, 230, 92, u - .7, rgb('C22E48'), .08, PAPER); vignette(c, .35)
def s_world(c, t, u, d):
    """People from everywhere, and one phone in the sand."""
    paperbg5(c); F = (('E0A67E', '5A3A2A', 'short', 'C93A46', 'TEXAS'), ('F0C8A4', 'F0C03A', 'messy', '3A7AC0', 'SWEDEN'), ('8A5A3C', '2A2030', 'short', 'F0B03A', 'KENYA'), ('E8B894', '2A2030', 'short', '4E9A6A', 'JAPAN'), ('F0C8A4', 'B0502E', 'messy', '2F7A7A', 'SCOTLAND'), ('C98A60', '3A2A2A', 'messy', '7A5AA8', 'BRAZIL')); P = ((330, 270, -.05), (300, 700, .04), (740, 180, .03), (1590, 270, .05), (1620, 700, -.04), (1190, 180, -.03))
    b = A('n2e', 24) - (t - u); g = ease((u - b) / .5)
    with Look(c, 960, 560, cam(u, d, 1.0, 1.07)):
        for i, (x, y, r) in enumerate(P):
            q = ease((u - .5 - .22 * i) / .45)
            if q > .02: X = [(lerp(x, 960, v / 14 * q), lerp(y, 620, v / 14 * q) - 90 * math.sin(math.pi * v / 14 * q)) for v in range(15)]; c.save(); c.set_dash([22, 20], -t * 160); line(c, X, 16, INK, .8); line(c, X, 8, rgb('FFE28A')); c.restore(); c.set_dash([])
        photo5(c, 960, 600, 460, 420, lambda c: booth_photo(c, t, 'day5', ring=1.0 if u > 1.2 else 0), 0, None, 1.0)
        for i, ((x, y, r), (sk, hc, st, col, w)) in enumerate(zip(P, F)): photo5(c, x, y, 300, 230, lambda c, i=i, sk=sk, hc=hc, st=st, col=col: (c.set_source_rgb(*rgb(('F7B05E', '8FC8E8', 'F7D36A', 'F2A0B0', '9AD0A8', 'C8A8F0')[i])), c.paint(), torso(c, 0, -6, 66, col, 1.3, skin=sk), folk(c, 0, -6, 66, sk, hc, st, mood='happy' if i % 3 == 2 else 'smile', brow=.45, talk=.6 * abs(math.sin(t * 9 + i)), look=(.5 if x < 960 else -.5, .5), lit=None), handset5(c, 74, 6, 106, .16, 1), None)[-1], r, w, pop(u, .05 + .20 * i, .22))
        if g > .02: words5(c, 'HELLO?', 960, 420, 90, pop(u, b, .2), PAPER, -.05)
    vignette(c, .35)
def s_gone(c, t, u, d):
    """Somebody cuts it out of the picture."""
    t0 = t - u; a = A('n2e', 31) - t0 - .15; k = clamp((u - a) / 1.15); out = ease((u - a - 1.2) / .5); paperbg5(c); X0, X1, Y0, Y1 = 795, 1125, 205, 690
    with Look(c, 960, 520, cam(u, d, 1.0, 1.08)):
        photo5(c, 960, 460, 1060, 640, lambda c: booth_photo(c, t), .0, None)
        P = [(X0, Y1), (X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)]; T_ = [math.dist(p, q) for p, q in zip(P, P[1:])]; L_ = sum(T_) * k; pts = [P[0]]
        for p, q, w in zip(P, P[1:], T_):
            if L_ >= w: pts.append(q); L_ -= w
            else: pts.append((lerp(p[0], q[0], L_ / w), lerp(p[1], q[1], L_ / w))); break
        if k >= 1:
            c.rectangle(X0, Y0, X1 - X0, Y1 - Y0); fill_stroke(c, rgb('7A5A3A'), 6)
            c.save(); c.translate(960 + 700 * out, 450 + 300 * out * out - 60 * math.sin(out * 3)); c.rotate(.9 * out); c.rectangle(-165, -245, 330, 490); c.clip(); c.translate(0, 10); booth_photo(c, t); c.restore()
        elif k > 0:
            line(c, pts, 9, PAPER); line(c, pts, 4, INK); x, y = pts[-1]; p = pts[-2]; an = math.atan2(y - p[1], x - p[0]); o = .30 * abs(math.sin(u * 14)); c.save(); c.translate(x, y); c.rotate(an)
            for s in (-1, 1): c.save(); c.rotate(s * o); poly(c, [(110, 0), (-20, -s * 14), (-20, s * 14)]); fill_stroke(c, rgb('D7DEEE'), 9); line(c, [(-20, 0), (-110, s * 50)], 24, INK); line(c, [(-20, 0), (-110, s * 50)], 12, rgb('E8354A')); c.new_path(); c.arc(-140, s * 62, 38, 0, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(30); c.stroke_preserve(); c.set_source_rgb(*rgb('E8354A')); c.set_line_width(15); c.stroke(); c.restore()
            c.restore()
    stamp(c, '2000', 1540, 260, 170, t - A('n2e', 37) + .05, rgb('C22E48'), .10, PAPER); vignette(c, .35)
def s_still(c, t, u, d):
    """An empty slab in the desert, and it rings."""
    a, q, _ = RINGS[3]; wide5(c, t, 'night5', booth=False, z=cam(u, d, 1.0, 1.20), cx=960, cy=780, trees=((330, 770, 280, 3), (1600, 740, 240, 5)), free=(600, 1320), moon=None, front=lambda c: (oval(c, 960, 880, 250, 30), fillc(c, (.01, .01, .05), .4), rr(c, 740, 842, 440, 34, 8), fill_stroke(c, Q('A9A6B0'), 9, inkk()), [line(c, [(960 + k * 160, 842), (960 + k * 160, 818 - 8 * (k > 0))], 12, inkk()) for k in (-1, -.33, .4, 1)]))
    rings5(c, 960, 700, t, [(a, a + q)], v=800, r0=30, col=rgb('BFE6FF'), w=9); ringword5(c, 960, 430, 170, t - a, 1.05, col=rgb('BFE6FF'), a=.85); vignette(c, .5)
def s_dont(c, t, u, d):
    """He looks at the phone. The phone does nothing. That is the worst part."""
    slow = ease((u - .5) / 1.4); him = lambda c: bust(c, 1130, 430, 205, t, mood='scared' if u < 1.7 else 'calm', look=(-1, .15) if u < 1.7 else (.9, -.3), hands=((-1.0, 3.1), (1.0, 3.1))); booth_in(c, t, 'late5', 0, him, hand='hook', cord=False, z=cam(u, d, 1.0, 1.10), shelf='bd'); vignette(c, .35)
def think5(c, x, y, r, k, draw):
    if k <= .02: return
    for i, (dx, dy, q) in enumerate(((-.95, 1.35, .10), (-.70, 1.02, .17))): c.new_path(); c.arc(x + dx * r, y + dy * r, q * r * min(1, k * 1.5), 0, 2 * math.pi); fill_stroke(c, PAPER, 10)
    with Cam(c, k, x, y):
        for w, col in ((20, INK), (0, PAPER)): [(oval(c, x + a * r, y + b * r, q * r + w / 2, q * r * .80 + w / 2), fillc(c, col)) for a, b, q in ((-.8, .12, .62), (.8, .10, .64), (0, -.30, .80), (-.35, .42, .66), (.42, .42, .66), (0, .1, 1.0))]
        draw(c)
def s_sunset(c, t, u, d):
    """More water, right over there. The same finger, the same face as on day one."""
    t0 = t - u; k = pop(t, A('n2g', 9) - .1, .28); pt = t > A('n2g', 19) - .15; wide5(c, t, 'dusk5', 640, 560, 930, hz=640, free=(200, 1700), sun=(1560, 560, 96), shadow=(-.8, .12, .35), z=cam(u, d, 1.0, 1.05), front=lambda c: him5(c, 1000, 945, 330, t, mood='calm' if not pt else 'smug', look=(.8, -.3), hands=((-.15, .19), (.31, -.12) if pt else (.15, .19))))
    def dr(c):
        with light_('day5'): car5(c, 1430, 350, 330, t, hood=1); water5(c, 1300, 240, 130) if False else None; jug5(c, 1600, 300, 110)
    think5(c, 1450, 280, 240, k, dr); vignette(c, .4)
def s_leave(c, t, u, d):
    """The receiver in front, big. He, small, and smaller."""
    k = u / d; 
    with Look(c, 960, 540, cam(u, d, 1.0, 1.04)):
        desert5(c, t, 'burn5' if False else 'dusk5', hz=600, sun=(1300, 540, 80), free=(200, 1700), trees=((1700, 700, 220, 5),))
        with light_('dusk5'): him5(c, lerp(960, 1190, k), lerp(900, 730, k), lerp(260, 92, k), t, facing=1, feet=((-.10 * math.cos(t * 8), -.05 * max(0, math.sin(t * 8))), (.10 * math.cos(t * 8), -.05 * max(0, -math.sin(t * 8)))), mood='calm', look=(1, 0)); booth5(c, 330, 1300, 1500, t, 0, None)
    vignette(c, .45)

# ---------------- night two ----------------
def s_straight(c, t, u, d):
    """How people walk with something in the sky to look at."""
    t0 = t - u; z = cam(u, d, .98, 1.06); m = ease((t - A('n2h', 4) + .1) / .3); sandtop5(c, t, 'plan5', 0, 0, z, plants=.0)
    with light_('day5'), Top(c, 0, 0, z):
        [line(c, [(x, -700), (x, 700)], 3, rgb('5C86D0'), .4) for x in range(-1200, 1201, 120)]; [line(c, [(-1200, y), (1200, y)], 3, rgb('5C86D0'), .4) for y in range(-720, 721, 120)]
        P = [(-900 + 1750 * i / 60, 90 + 14 * math.sin(i * .5)) for i in range(61)]; q = track5(c, P, ease(u / (d * .92)), 12, rgb('FFE28A')); himtop5(c, q[0][0], q[0][1], 110, 0, t, t)
    sun3(c, 960, 190, 78) if m < .98 else None
    if m > .02: c.push_group(); glow(c, 960, 190, 200, rgb('BFD0FF'), .5); moon3(c, 960, 190, 80, .95); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(m)
    tag3(c, 'SAHARA', 330, 210, 80, pop(t, A('n2h', 21) - .1, .22), INK, 'FFE28A', -.05); fact_tag(c, t, A('n2h', 16), S0('n2h') + 30, 'MAX PLANCK INSTITUTE', y=880); vignette(c, .35)
CIRC = circles5(420, 3, 300, 4.2)
def s_circles(c, t, u, d):
    """The clouds come. His way, from above: he does not notice anything."""
    k = clamp((u - .3) / (d - .5)); z = lerp(1.15, .62, ease(u / d)); xs = [p[0] for p in CIRC]; ys = [p[1] for p in CIRC]; mx, my = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2; n = max(2, int(len(CIRC) * k)); hx, hy = CIRC[n - 1]; f = ease(u / d); X, Y = lerp(hx, mx, f), lerp(hy, my, f); sandtop5(c, t, 'cloud5', X, Y, z)
    with light_('cloud5', .75), Top(c, X, Y, z):
        boothtop5(c, 0, 0, 120); p, q = track5(c, CIRC, k, 11, rgb('FFE28A')); himtop5(c, p[0], p[1], 92, math.atan2(p[1] - q[1], p[0] - q[0]), t, t, glow_=.35)
    for i in range(5): x = ((i * 520 + u * 150) % 2900) - 500; cloudbank(c, x, 130 + 190 * i, 900, 300, rgb('2A3850'), .50 * ease(u / 1.0), i)
    vignette(c, .6)
def s_moon(c, t, u, d):
    """The only moon tonight is on his shoulders, and he can't see it."""
    a = A('n2h', 39) - (t - u); k = ease((u - a) / .6); desert5(c, t, 'cloud5', hz=690, free=(300, 1600), clouds=((-200, 120, 1300, 300, 3, 16), (900, 60, 1400, 330, 7, 12), (300, 330, 1100, 210, 5, 20)), z=cam(u, d, 1.0, 1.05), zx=960, zy=430); glow(c, 960, 450, 620, rgb('BFD0FF'), .22 + .33 * k)
    with light_('cloud5', .95): bust(c, 960, 450, 200, t, mood='sad', look=(.5 * math.sin(u * 1.6), -1) if u < a else (0, -.9 + 1.3 * k), hands=((-1.0, 3.1), (1.0, 3.1)))
    for i in range(3): cloudbank(c, -420 + 760 * i + 26 * u, 1130 + 30 * (i % 2), 1000, 260, rgb('1B2536'), 1, i + 3)
    words5(c, '?', 1250, 220, 150, pop(u, a - 1.7, .2) * (1 - k), PAPER, .1); vignette(c, .55)
def pool5(c, x, y, s, a=.42):
    """His head is a small moon: without another one, it lights the sand he stands on."""
    c.save(); c.translate(x, y); c.scale(1, .30); glow(c, 0, 0, s * 1.5, rgb('A9BEFF'), a); c.restore(); glow(c, x, y - s * .30, s * .75, rgb('8FA6F0'), a * .55)
def dark5(c, t, s=0, z=1.0, cx=960, cy=540, front=None, hz=690, seed=8, moonless=True, lamp=0.0, booth=None):
    """The night without a moon. booth: (x, y, size)."""
    with Look(c, cx, cy, z):
        desert5(c, t, 'cloud5', hz=hz, clouds=((-300, 90, 1500, 300, 3, 14), (900, 40, 1500, 340, 7, 11)), seed=seed, free=(500, 1450), wind=.3); wash(c, (.0, .0, .03), .18)
        with light_('cloud5', .72):
            if booth: booth5(c, *booth, t, lamp, ribbon=RB if lamp > .5 else None)
            if front: front(c)
WALK = lambda t, f=7, a=.12: ((-a * math.cos(t * f), -.05 * max(0, math.sin(t * f))), (a * math.cos(t * f), -.05 * max(0, -math.sin(t * f))))
def s_far859(c, t, u, d):
    """8:59 in the middle of nowhere. The ring is as small as the phone is far."""
    a = RINGS[4][0]; dark5(c, t, z=cam(u, d, 1.0, 1.05), front=lambda c: (pool5(c, 700, 960, 330), him5(c, 700, 960, 330, t, mood='scared' if t < a else 'shock', look=(1, -.05) if t > a else (.4 * math.sin(u * 2), 0), facing=1))); big_time5(c, '8:59', 'PM', 700, 230, max(.02, pop(u, .02, .2)) * (1 if t < A('n2i', 1) + 1.2 else 1 - ease((t - A('n2i', 1) - 1.2) / .2)) + .001)
    ringword5(c, 1560, 640, 62, t - a, 1.0, rot=-.02, col=rgb('FFE7A8')); rings5(c, 1560, 690, t, [(a, a + 1.0)], v=420, r0=6, w=5, col=rgb('FFE7A8')); vignette(c, .6)
def s_run(c, t, u, d):
    """He runs after a sound."""
    a = RINGS[5][0]; go = t > A('n2j', 9) - .15; x = 720 + (min(260, (t - A('n2j', 9) + .15) * 90) if go else 0); px = max(0, t - A('n2j', 9) + .15) * 620
    with Look(c, 960, 540, cam(u, d, 1.0, 1.08)):
        desert5(c, t, 'cloud5', hz=690, px=px, clouds=((-300, 90, 1500, 300, 3, 14), (900, 40, 1500, 340, 7, 11)), seed=8, wind=.6)
        with light_('cloud5', .74): pool5(c, x, 960, 350); him5(c, x, 960 - (abs(math.sin(t * 13)) * 26 if go else 0), 350, t, mood='shock' if go else 'scared', look=(1, 0), feet=WALK(t, 13, .19) if go else None, lean=.22 * go, hands=((-.18 - .08 * math.sin(t * 13), .06), (.20 - .08 * math.sin(t * 13), .02)) if go else ((-.15, .19), (.13, -.12)))
    k = 62 + 26 * ease((t - a) / 3); ringword5(c, 1600, 620, k * 1.25, t - a, 1.0, rot=-.02, col=rgb('FFE7A8')); rings5(c, 1600, 690, t, [(a, a + 1.0)], v=460, r0=8, w=6, col=rgb('FFE7A8')); vignette(c, .55)
def s_stop(c, t, u, d):
    """RIII. And then nothing."""
    a = RINGS[6][0]; run = t < T_CUT + .12; slow = 1 - ease((t - T_CUT - .05) / .3); wash(c, (.01, .01, .04), 1); v = 1 + .03 * u
    with Look(c, 960, 540, v):
        desert5(c, t, 'cloud5', hz=690, px=900 + min(u, T_CUT + .15 - (t - u)) * 620, clouds=((-300, 90, 1500, 300, 3, 14), (900, 40, 1500, 340, 7, 11)), seed=8)
        with light_('cloud5', .74): pool5(c, 960, 960, 350); him5(c, 960, 960 - abs(math.sin(t * 13)) * 26 * slow, 350, t, mood='shock', look=(1, 0), feet=WALK(t, 13, .19) if slow > .3 else ((-.13, 0), (.13, 0)), lean=.22 * slow, hands=((-.18, .06), (.20, .02)) if slow > .3 else ((-.22, .10), (.22, .10)))
    ringword5(c, 1500, 560, 120, t - a, 3.0 if d > 1 else 1, cut=4, n=4, rot=-.02, col=rgb('FFE7A8'), a=1 - ease((t - T_CUT - .55) / .4)); vignette(c, .55)
def s_silent(c, t, u, d):
    """The whole night, and him, very small. Nothing moves."""
    dark5(c, t, z=cam(u, d, 1.10, 1.0), front=lambda c: (pool5(c, 960, 880, 130, .5), him5(c, 960, 880, 120, t, mood='shock', look=(1, 0)))); vignette(c, .7)
def s_picked(c, t, u, d):
    """Somebody picked up."""
    desert5(c, t, 'cloud5', hz=720, clouds=((-300, 90, 1500, 300, 3, 14),), seed=8, z=cam(u, d, 1.1, 1.18), zx=960, zy=430)
    with light_('cloud5', .84): bust(c, 960, 460, lerp(225, 262, ease(u / d)), t, mood='scared' if u > .3 else 'shock', look=(.9, -.02), hands=((-1.0, 3.1), (1.0, 3.1)), shiver=.4 * ease((u - .8) / .5))
    vignette(c, .7)
def s_light(c, t, u, d):
    """A light at the height of somebody's head. It walks, and then it stands still. Never closer than this."""
    t0 = t - u; a = Z('n2l', 11) - t0 - .15; x = lerp(1240, 1560, clamp(u / a)); go = u < a; dark5(c, t, z=cam(u, d, 1.0, 1.10), cx=1180, cy=640, front=lambda c: (pool5(c, 480, 1010, 430), carrier(c, x, 742, 74, t, 1.0 if go else 0.0, 1), him5(c, 480, 1010, 430, t, mood='shock', look=(1, -.1)))); vignette(c, .62)
def s_lights(c, t, u, d):
    """The booth lights up, and it stands exactly where the light has stopped."""
    k = lampat(t) * (1 if t > T_LAMP + .16 or int((t - T_LAMP) * 25) % 2 == 0 else .3); e = ease((t - T_LAMP) / .3)
    with Look(c, 1180, 640, cam(u, d, 1.10, 1.30)):
        desert5(c, t, 'cloud5', hz=690, clouds=((-300, 90, 1500, 300, 3, 14), (900, 40, 1500, 340, 7, 11)), seed=8, free=(500, 1450)); wash(c, (.0, .0, .03), .18 * (1 - e))
        with light_('cloud5', .72):
            if k > .02: glow(c, 1600, 700, 720, rgb('FFD98A'), .34 * k); booth5(c, 1600, 752, 170, t, k, ribbon=RB)
            else: carrier(c, 1560, 742, 74, t, 0.0, 1); booth5(c, 1600, 752, 170, t, 0) if False else None
            pool5(c, 480, 1010, 430); him5(c, 480, 1010, 430, t, mood='shock', look=(1, -.1))
            if k > .5: glow(c, 620, 700, 330, rgb('FFD98A'), .10)
    vignette(c, .60 - .1 * e)
def s_hang(c, t, u, d):
    """The receiver hangs there and talks to nobody."""
    q = talk('m2a', t); wide5(c, t, 'cloud5', 1500, 1060, 1340, lamp=1, z=cam(u, d, 1.0, 1.10), cx=880, cy=620, moon=None, hz=720, hand='hang', ribbon=RB, k=.75, free=(200, 1800), mesa=1); 
    for i in range(3): v = (u * 1.3 + i / 3) % 1; c.new_path(); c.arc(835, 690, 60 + 170 * v, math.pi * .15, math.pi * .85); c.set_source_rgba(*SAY['robot'], (1 - v) * (.25 + .75 * q)); c.set_line_width(11); c.stroke()
    vignette(c, .5)
def print5(c, x, y, s, a, flip=1, col=(.20, .10, .16), al=.75):
    """A bare foot in the sand."""
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s * flip, s); c.new_path(); c.move_to(-.16, .46); c.curve_to(-.26, .20, -.10, .10, -.20, -.14); c.curve_to(-.26, -.36, .18, -.42, .22, -.18); c.curve_to(.26, .02, .12, .18, .16, .40); c.curve_to(.16, .56, -.10, .58, -.16, .46); c.close_path(); fillc(c, col, al); [(oval(c, -.17 + .095 * i, -.42 - .06 * math.sin(i * .8 + .5) + .035 * i, .062 - .007 * i, .075 - .008 * i), fillc(c, col, al)) for i in range(5)]; c.restore()
def s_empty(c, t, u, d):
    """He gets there, out of breath. Light, a phone, and nobody."""
    k = ease(u / .55); wide5(c, t, 'found5', 700, 1160, 960, lamp=1, ribbon=RB, hand='hang', moon=None, hz=680, k=.75, z=cam(u, d, 1.0, 1.06), free=(200, 1700), front=lambda c: him5(c, lerp(200, 700, k), 975, 320, t, mood='shock', look=(.9 * math.sin(max(0, u - .5) * 5), 0) if u > .5 else (1, 0), feet=WALK(t, 13, .17) if u < .5 else None, lean=.18 * (1 - k))); vignette(c, .5)
def s_prints(c, t, u, d):
    """Nobody. Only the feet that were here."""
    t0 = t - u; a = .0; z = cam(u, d, 1.0, 1.12); sandtop5(c, t, 'found5', 0, 0, z * 1.5, plants=.2); c.save(); g = cairo.RadialGradient(300, 60, 60, 300, 60, 1650); [g.add_color_stop_rgba(p, 1, .84, .52, q) for p, q in ((0, .95), (.45, .50), (1, 0))]; c.set_source(g); c.paint(); c.restore()
    with light_('found5', .92):
        for i in range(7): k = ease((u - a - .10 * i) / .15); x = 470 + 210 * i; y = 460 + 105 * i * .72 + (75 if i % 2 else -75); print5(c, x, y, 150, 1.95, -1 if i % 2 else 1, al=.8 * k) if k > .02 else None
        c.save(); c.translate(960, 540); c.scale(z, z); c.translate(-960, -540); rr(c, -200, -260, 520, 560, 20); fill_stroke(c, Q('B8B2B0'), 18, inkk()); c.restore()
    vignette(c, .55)
def s_ribbon(c, t, u, d):
    """The red ribbon, tied to the cord of the phone."""
    with Look(c, 960, 520, cam(u, d, 1.0, 1.14)):
        back5(c, t, 'found5', 1, rail=820)
        with light_('found5', .95): phone5(c, 560, 380, 1500, t, 'hang' if False else 'hook', detail=2) if False else None; P = bezl([(200, -60), (420, 300), (860, 560), (1300, 500), (1560, 860), (1500, 1200)], 14); cord5(c, P, 44, None, t); bow5(c, 900, 566, 430, t, .35, 1.0)
    vignette(c, .45)
def s_bulb(c, t, u, d):
    """Loose. A quarter turn. Light."""
    t0 = t - u; a = A('n2m', 23) - t0; turn = ease((u - a) / 1.0); on = 1.0 if u > a + .55 else 0; loose = u > A('n2m', 18) - t0 - .1 and u < a; wob = .10 * math.sin(u * 11) * loose; on = 1.0 if u < A('n2m', 18) - t0 - .1 else (on if not loose else (.0 if int(u * 7) % 3 else .5))
    c.set_source_rgb(*mix(rgb('0C1022'), rgb('7A4E2A'), on)); c.paint(); [(poly(c, [(k, H), (k + 180, H), (k + 640, 0), (k + 460, 0)]), fillc(c, (1, 1, 1), .04)) for k in (-200, 500, 1250)]
    with light_('found5', lerp(.70, 1, on)), Look(c, 960, 480, cam(u, d, 1.0, 1.08)):
        c.rectangle(-60, -80, W + 120, 150); fill_stroke(c, Q(STEEL_D), 18, inkk()); c.new_path(); c.arc(960, 300, 330, math.pi, 2 * math.pi); c.close_path(); fill_stroke(c, Q(STEEL_D), 20, inkk()); rr(c, 880, 270, 160, 130, 16); fill_stroke(c, Q('C9A65A'), 16, inkk()); gap = 34 * (1 - turn) * (1 if u > A('n2m', 18) - t0 - .1 else 0)
        c.save(); c.translate(960, 410 + gap); c.rotate(wob)
        if on > .02: glow(c, 0, 190, 760, (1, .92, .66), .9 * on)
        rr(c, -62, -30, 124, 110, 10); fill_stroke(c, Q('B8C0D4'), 14, inkk()); [line(c, [(-60, -8 + 28 * i + 8 * math.sin(turn * 6)), (60, -20 + 28 * i + 8 * math.sin(turn * 6))], 8, inkk(), .6) for i in range(4)]; c.new_path(); c.move_to(-58, 80); c.curve_to(-60, 130, -150, 170, -150, 270); c.curve_to(-150, 380, 150, 380, 150, 270); c.curve_to(150, 170, 60, 130, 58, 80); c.close_path(); fill_stroke(c, mix(rgb('8C94AC'), rgb('FFF6D0'), on), 16, inkk()); line(c, [(-40, 90), (-50, 220), (-24, 190), (0, 230), (24, 190), (50, 220), (40, 90)], 8, mix(INK, rgb('FF9A3A'), on)); c.new_path(); c.arc(-60, 250, 60, 2.6, 4.0); c.set_source_rgba(1, 1, 1, .7); c.set_line_width(14); c.stroke(); c.restore()
        if 0 < turn < 1.0 and u > a: q = turn * 2.2; c.new_path(); c.save(); c.translate(960, 600); c.scale(1, .34); c.arc_negative(0, 0, 330, math.pi * .95, math.pi * .95 - 2.7 * min(1, q)); c.restore(); c.set_source_rgb(*INK); c.set_line_width(40); c.stroke_preserve(); c.set_source_rgb(*PAPER); c.set_line_width(20); c.stroke(); e = math.pi * .95 - 2.7 * min(1, q); ex, ey = 960 + 330 * math.cos(e), 600 + 330 * .34 * math.sin(e); poly(c, [(ex - 50, ey - 46), (ex + 62, ey - 6), (ex - 36, ey + 56)]) if False else None
    vignette(c, .45)
def s_lefton(c, t, u, d):
    """One lit window in the whole desert, and he is in it. Three pairs of eyes, closer than yesterday."""
    wide5(c, t, 'found5', lerp(520, 420, 0), 960, 880, lamp=1, ribbon=RB, z=cam(u, d, 1.55, .98), cx=960, cy=700, moon=None, trees=((300, 770, 240, 8), (1610, 750, 260, 3)), k=.75, who=lambda c: (c.save(), c.scale(.001, .001), sit(c, 30, -36, 400, t, hug=.9, mood='calm', look=(.2, .4), blink=1 if (u % 3.1) < .12 or u > 3.9 else 0), c.restore()), front=lambda c: [eyes5(c, x, y, 7, t, i) for i, (x, y) in enumerate(((560, 806), (606, 814), (648, 828)))]); vignette(c, .55)

# ---------------- day three ----------------
def s_plane(c, t, u, d):
    """Tiny. There, and back again, and there."""
    T0 = t - u; turns = [A('n3a', 9) - T0 - .3, A('n3a', 12) - T0 - .1, A('n3a', 15) - T0 - .1, A('n3a', 17) - T0 + .1]; X = [260, 1650, 420, 1560, 380]; T_ = [0] + turns + [d + .1]; i = max(j for j in range(len(T_) - 1) if T_[j] <= u); i = min(i, 4); k = (u - T_[i]) / (T_[i + 1] - T_[i]); x0, x1 = X[i], X[min(i + 1, 4)] if i < 4 else 900; x = lerp(x0, x1, ease(k)); f = 1 if x1 > x0 else -1
    with Look(c, 960, 540, cam(u, d, 1.0, 1.05)):
        desert5(c, t, 'plane5', hz=700, free=(700, 1200), clouds=((200, 330, 520, 100, 3, 6), (1250, 210, 460, 90, 6, 5)), trees=((280, 800, 240, 3), (1700, 790, 260, 5)))
        with light_('plane5'): plane5(c, x, 260 + 60 * (i % 2) + 10 * math.sin(u * 3), 150, t, f, .05 * math.sin(u * 2)); him5(c, 960, 960, 230, t, mood='happy', look=((x - 960) / 800, -.9), hands=((-.22, -.24 + .05 * math.sin(t * 12)), (.22, -.24 - .05 * math.sin(t * 12))), feet=((-.1, -.03 * abs(math.sin(t * 6))), (.1, -.03 * abs(math.sin(t * 6)))))
    vignette(c, .3)
def grid5(c, x0, y0, x1, y1, n, k, w=10, col='FFE28A'):
    """The search pattern: there and back, line by line."""
    P = []; 
    for i in range(n): y = lerp(y0, y1, i / (n - 1)); P += [(x0, y), (x1, y)] if i % 2 == 0 else [(x1, y), (x0, y)]
    out = []
    for p, q in zip(P, P[1:]): m = max(2, int(math.dist(p, q) / 14)); out += [(lerp(p[0], q[0], j / m), lerp(p[1], q[1], j / m)) for j in range(m)]
    n = max(3, int(len(out) * clamp(k))); track5(c, out, k, w, rgb(col)); return out[n - 1], out[n - 3]
def planetop(c, x, y, s, a): c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); oval(c, -.08, .16, .5, .12); fillc(c, INK, .25); rr(c, -.50, -.055, 1.0, .11, .05); fill_stroke(c, PAPER, .04); rr(c, .02, -.55, .20, 1.10, .06); fill_stroke(c, rgb('FF7A33'), .04); rr(c, -.50, -.20, .11, .40, .04); fill_stroke(c, rgb('FF7A33'), .04); c.restore()
def s_looking(c, t, u, d):
    """From above one sees what it does: line by line, like somebody who has lost his keys."""
    z = cam(u, d, 1.0, .92); sandtop5(c, t, 'plane5', 0, 0, z * .8)
    with light_('plane5'), Top(c, 0, 0, z): p, q = grid5(c, -760, -380, 760, 330, 5, ease(u / (d + .4)) * .96 + .04); planetop(c, *p, 170, math.atan2(p[1] - q[1], p[0] - q[0]))
    vignette(c, .3)
def s_help(c, t, u, d):
    z = cam(u, d, .98, 1.05); sandtop5(c, t, 'plane5', 0, 0, z, plants=.3); k = clamp(u / (d - .35))
    with light_('plane5'), Top(c, 0, 0, z): helpsand5(c, 0, -40, 430, k); x = lerp(-640, 780, k); himtop5(c, x, 300 + 40 * math.sin(k * 9), 120, -1.4 + .5 * math.sin(u * 5), t, t)
    vignette(c, .3)
def s_flash(c, t, u, d):
    """The sun goes from the lid of a can to a plane."""
    a = A('n3b', 7) - (t - u); on = [abs(math.sin((u - a) * math.pi / 1.05 )) ** 6 if u > a else 0][0]; px, py = 1560 - 60 * u, 230
    with Look(c, 960, 540, cam(u, d, 1.0, 1.06)):
        desert5(c, t, 'plane5', hz=720, sun=(330, 150, 84), clouds=((900, 380, 520, 90, 3, 6),), free=(100, 1500))
        with light_('plane5'):
            plane5(c, px, py, 190, t, -1); lx, ly = 905, 420
            if on > .05: poly(c, [(lx, ly - 14), (px, py - 16), (px, py + 16), (lx, ly + 14)]); fillc(c, (1, 1, .8), .55 * on)
            bust(c, 620, 560, 190, t, hands=((-1.05, 3.1), (1.45, -.62)), mood='happy' if u > 1 else 'calm', look=(.9, -.6), bends=(1, -1)); lid5(c, lx, ly, 74, -.4, on)
    words5(c, '100%', 0, 0, 1, 0); fact_tag(c, t, A('n3b', 18) - .1, S0('n3b') + 7.6, 'BE READY UTAH', y=880); vignette(c, .3)
def s_around(c, t, u, d):
    """But it circles over something small and yellow, far away from here."""
    with Look(c, 1330, 600, cam(u, d, 1.0, 1.18)):
        desert5(c, t, 'plane5', hz=650, free=(200, 1000), trees=((1720, 720, 200, 5),))
        with light_('plane5'): car5(c, 1360, 735, 150, t, hood=1); a = u * 2.0 + 2.4; f = -1 if math.sin(a) > 0 else 1; plane5(c, 1370 + 240 * math.cos(a), 420 + 50 * math.sin(a), 120 + 20 * math.sin(a), t, f, .1 * f); him5(c, 700, 1000, 400, t, mood='sad', look=(1, -.15), hands=((-.15, .19), (.20, -.02)))
    vignette(c, .35)
def s_wrongplace(c, t, u, d):
    """The right place. Then the camera goes up, until one sees him, too."""
    t0 = t - u; a = A('n3b', 35) - t0 - .32; k = ease((u - a) / .7); z = lerp(1.35, .52, k); X, Y = lerp(-900, 60, k), lerp(-100, 60, k); sandtop5(c, t, 'plane5', X, Y, z, plants=.7)
    with light_('plane5'), Top(c, X, Y, z):
        cartop5(c, -900, -100, 260, .1); w = u * 1.4; p = (-900 + 330 * math.cos(w), -100 + 250 * math.sin(w)); c.save(); c.set_dash([30, 26]); [(oval(c, -900, -100, 330 * q, 250 * q), c.set_source_rgba(*rgb('FFE28A'), .9), c.set_line_width(11), c.stroke()) for q in (1.0, .62)]; c.restore(); c.set_dash([]); planetop(c, *p, 170, w + math.pi / 2)
        boothtop5(c, 1080, 130, 110); helpsand5(c, 1100, 450, 190); himtop5(c, 1330, 160, 100, 2.9, 0, t, arms=((-.5, -.6 + .15 * math.sin(t * 12)), (-.5, .6 - .15 * math.sin(t * 12))))
        if k > .3: c.save(); c.set_dash([46, 40]); line(c, [(-540, -60), (960, 110)], 14, PAPER, .9 * k); c.restore(); c.set_dash([])
    tag3(c, 'RIGHT PLACE', lerp(960, 470, k), lerp(215, 200, k), 70, pop(t, A('n3b', 33) - .1, .22), INK, 'BFE8C8', -.03); tag3(c, 'YOU', 1480, 330, 74, pop(u, a + .35, .2), PAPER, 'E8354A', .05); vignette(c, .35)

# ---------------- night three ----------------
def s_859b(c, t, u, d):
    """On time. And a clock that says why."""
    a = RINGS[7][0]; T0 = t - u; wide5(c, t, 'glow5', 640, 1220, 940, lamp=1, ring=ringing(t), ribbon=RB, z=cam(u, d, 1.0, 1.05), hz=660, free=(300, 1600), hand='hook' if t < a + .5 else 'off', to=cordto('l'), who=inb(t, 'l', mood='tired', look=(-.4, 0)) if t > a + .46 else inb(t, None, mood='calm', look=(-.6, 0)), moon=(1660, 170, 60, .9)); k = pop(t, A('n3c', 1) - .1, .24)
    if t < A('n3c', 1) - .1: big_time5(c, '8:59', 'PM', 560, 330, max(.02, pop(u, .02, .2)))
    elif k > .02:
        with Cam(c, k, 540, 400):
            x, y, r = 540, 400, 220; c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); fill_stroke(c, PAPER, 22)
            c.new_path(); c.move_to(x, y); c.arc(x, y, r - 14, math.pi, math.pi * 1.5); c.close_path(); fillc(c, 'E8354A', .30); [line(c, [(x + (r - 34) * math.cos(q * math.pi / 6), y + (r - 34) * math.sin(q * math.pi / 6)), (x + (r - 56) * math.cos(q * math.pi / 6), y + (r - 56) * math.sin(q * math.pi / 6))], 11, INK) for q in range(12)]; line(c, [(x, y), (x - 118, y - 4)], 24, INK); line(c, [(x, y), (x - 14, y - 160)], 17, INK); c.new_path(); c.arc(x, y, 17, 0, 2 * math.pi); fillc(c, EMBER)
        tag3(c, 'NO CALLS AFTER 9 PM', 540, 700, 62, pop(t, A('n3c', 5), .2), PAPER, 'E8354A', -.03)
    ringword5(c, 1430, 380, 110, t - a, .5, rot=.06); fact_tag(c, t, A('n3c', 1) + .3, S1('n3c') + .3, 'FEDERAL TRADE COMMISSION', y=900); vignette(c, .45)
def s_one(c, t, u, d):
    """Three ways to say it."""
    a, b, e = A('n3d', 2), A('n3d', 5), A('n3d', 6); m = 'calm' if t < b - .1 else 'cross' if t < e - .05 else 'laugh'; tk = max(0, 1 - abs(t - a - .12) / .22) * .5 if t < b - .2 else (1.0 if b - .05 < t < e - .1 else (.75 if t > e else 0)); booth_in(c, t, 'glow5', 1, dict(mood=m if m != 'laugh' else 'happy', talk=tk, look=(-.8, 0) if t < e else (0, -.6), shiver=1.5 if b < t < e else 0, tilt=.10 * math.sin(t * 6) if t > e else 0, other=(1.75, 1.1) if t > e else None, bends=(1, 1 if t > e else -1)), z=1.0 + .18 * (b - .05 < t < e - .1), ribbon=RB)
    words5(c, 'one', 1560, 300, 90, pop(t, a - .05, .15) * (t < b - .1)); words5(c, 'ONE!', 1540, 300, 230, pop(t, b - .02, .10, 2.4) * (t < e - .1), rgb('FF7A4E'), .08)
    if t > e: [words5(c, w, 1450 + 120 * i, 260 + 46 * math.sin(t * 5 + i), 120, pop(t, e + .07 * i, .15), (SUN, rgb('9FE8FF'), rgb('FF9AB8'), GRN)[i], .1 * math.sin(t * 5 + i)) for i, w in enumerate(('o', 'o', 'n', 'e'))]
    vignette(c, .4)
def s_sorry(c, t, u, d, n=0):
    """She is very polite."""
    c.set_source_rgb(*rgb('2B1B4A')); c.paint(); glow(c, 960, 380, 900, rgb('6A4AB0'), .6); q = 1 if t < S1(('m3b', 'm4c', 'm4d')[n]) else 0; robot5(c, 960, 380, 700 * (1 + .03 * ease(u / d)), t, .9 * q); stamp(c, 'NOT VALID', 960, 745, 120, t - A(('m3b', 'm4c', 'm4d')[n], 2) + .1, rgb('FF6A5A'), -.05); vignette(c, .45)
def bighole(c, t, z=1.0, eyes=0.0, look=(0, 0), blink=0.0, w=560, x=960, y=470, tod='glow5', lamp=1, front=None, inside=None, glowk=0.0):
    """The place of the 1, as large as a door. The 2 is next to it."""
    with Look(c, x, y, z):
        c.set_source_rgb(*rgb('9AA7C6')); c.paint(); g = cairo.LinearGradient(0, 0, W, H); [g.add_color_stop_rgb(p, *q) for p, q in ((0, mix(rgb('9AA7C6'), (1, 1, 1), .3)), (.5, rgb('9AA7C6')), (1, mix(rgb('9AA7C6'), INK, .35)))]; c.set_source(g); c.paint(); R = random.Random(5); [line(c, [(a, b), (a + R.uniform(-90, 130), b + R.uniform(-50, 50))], 3, (1, 1, 1), .4) for a, b in [(R.uniform(-200, 2100), R.uniform(-200, 1200)) for _ in range(40)]]
        with light_('day5'):
            key5(c, x + w * 1.26, y, w, '2'); hole5(c, x, y + w * 1.22, w, t, 0, seed=6); hole5(c, x + w * 1.26, y + w * 1.22, w, t, 0, seed=7); hole5(c, x, y, w, t, eyes, look, 3, blink, glowk); (inside(c) if inside else None); (front(c) if front else None)
    wash(c, (1, .82, .5), .10 * lamp)
def s_hole(c, t, u, d):
    """The finger comes. A small sign says why not. Then somebody opens his eyes."""
    t0 = t - u; a = A('n3e', 11) - t0; b = A('n3e', 23) - t0; k = ease(u / 1.9); back = ease((u - a) / .3); y = lerp(lerp(1400, 640, k), 800, back) + 8 * math.sin(u * 20) * (back > .5); e = pop(u, b - .05, .16); bighole(c, t, cam(u, d, 1.0, 1.10), e, (.1, .9 if u < b + 1 else 0), 1 if b + .8 < u < b + .92 else 0, front=lambda c: fingr5(c, 990, y + 700 * ease((u - b - .15) / .2), 270, -.10)); fact_tag(c, t, A('n3e', 11) + .2, A('n3e', 23) - .05, 'NATIONAL PARK SERVICE', y=880); vignette(c, .45)
def s_pen(c, t, u, d):
    """A pen goes in. A pen does not come out."""
    t0 = t - u; a = A('n3e', 31) - t0 - .35; k = ease(u / .8); g = ease((u - a) / .16)
    def front(c):
        x, y = 990, lerp(1200, 560, k) - 14 * abs(math.sin(u * 11)) * (k > .9) * (g < .1)
        if g < .99:
            c.save(); c.translate(x - 30 * g, y - 60 * g); c.rotate(-1.42 - .2 * g); c.scale(1 - .7 * g, 1 - .7 * g); rr(c, -520, -34, 520, 68, 26); fill_stroke(c, Q(BELL), 18, INK); poly(c, [(0, -30), (76, 0), (0, 30)]); fill_stroke(c, PAPER, 16, INK); rr(c, -540, -38, 130, 76, 24); fill_stroke(c, PAPER, 16, INK); c.restore()
        hy = y + 420 + 300 * g; c.new_path(); c.arc(x + 70, hy + 60, 118, 0, 2 * math.pi) if g < .5 else None; (fill_stroke(c, EMBER, 22) if g < .5 else None); (line(c, [(x + 90, hy + 180), (x + 200, hy + 700)], 220, INK), line(c, [(x + 90, hy + 180), (x + 200, hy + 700)], 180, TEAL), c.new_path(), c.arc(x + 70, hy + 60, 118, 0, 2 * math.pi), fill_stroke(c, EMBER, 22)) if g < .5 else None
    bighole(c, t, cam(u, d, 1.06, 1.12), 1.0, (.1, .8) if g < .5 else (.3 * math.sin(u * 3), 0), 1 if g > .5 and 1.2 < (u - a) < 1.32 else 0, front=front); words5(c, 'YOINK', 1400, 250, 150, pop(u, a, .12, 2.2) * (1 - ease((u - a - 1.0) / .2)), SUN, .08); vignette(c, .45)
def s_goesout(c, t, u, d):
    """He goes for a walk, with his pen. He shines, and only he knows why."""
    t0 = t - u; k = ease(u / d); desert5(c, t, 'open5', hz=430, moon=(1480, 190, 110, .97), plants=.8, z=1.2, zx=960, zy=430, free=(300, 1600)); x = lerp(420, 1100, u / d)
    with light_('open5'):
        glow(c, x, 800, 620, rgb('38F0D0'), .22); scorp5(c, x, 830, 620, t, 1, 1.0, pen=True, walk=t * .55, look=(.5, -.2), blink=1 if 3 < u < 3.1 else 0)
    words5(c, 'WHY?', 1500, 420, 110, pop(t, A('n3f', 10) - .05, .2), PAPER, .06); fact_tag(c, t, A('n3f', 5), S0('n3f') + 5.4, 'NATIONAL PARK SERVICE', y=900); vignette(c, .55)
def s_inside(c, t, u, d):
    """What is behind the 1. A home."""
    t0 = t - u; a = A('n3f', 20) - t0; k = ease((u - .5) / .9)
    def room(c):
        grad(c, 0, 0, 0, H, ((0, '2A1E33'), (1, '6A4636'))); c.rectangle(-60, -60, W + 120, H + 120); c.fill(); glow(c, 1300, 330, 760, rgb('FFC46A'), .55)
        R = random.Random(4); [(oval(c, R.uniform(0, W), R.uniform(0, 760), R.uniform(20, 70), R.uniform(8, 20), R.uniform(-.4, .4)), fillc(c, rgb('3A2A3C'), .5)) for _ in range(30)]; c.new_path(); c.move_to(-60, 820); c.curve_to(500, 770, 1300, 860, 1990, 800); c.line_to(1990, 1200); c.line_to(-60, 1200); c.close_path(); fill_stroke(c, rgb('C89A62'), 14)
        with light_('day5'):
            # a bed out of a bottle cap and a leaf, a coin on the wall, a lamp that is a firefly, pens in a thimble, a picture of his mother
            line(c, [(300, 560), (700, 560)], 1, INK, 0); c.new_path(); c.move_to(230, 560); c.curve_to(330, 800, 700, 800, 800, 560); fill_stroke(c, rgb('E8506A'), 14); [line(c, [(x, y), (x + 6, 400)], 8, INK) for x, y in ((230, 560), (800, 560))]; oval(c, 330, 590, 90, 46, .3); fill_stroke(c, PAPER, 12)
            c.new_path(); c.arc(1000, 330, 86, 0, 2 * math.pi); fill_stroke(c, rgb('C9A65A'), 14); text(c, '25c', 1000, 352, 62, rgb('6A4A1A'))
            c.rectangle(1240, 220, 200, 230); fill_stroke(c, rgb('8A5634'), 14); c.rectangle(1262, 242, 156, 186); fillc(c, 'BFE6F6'); scorp5(c, 1340, 415, 120, 0, -1, 0)
            line(c, [(1620, -60), (1620, 250)], 8, INK); c.new_path(); c.arc(1620, 290, 52, 0, 2 * math.pi); fill_stroke(c, rgb('FFE28A'), 13)
            rr(c, 1500, 640, 200, 210, 26); fill_stroke(c, rgb('9AA7C6'), 14); [(line(c, [(1540 + 44 * i, 660), (1526 + 52 * i, 470 - 20 * (i % 2))], 34, INK), line(c, [(1540 + 44 * i, 660), (1526 + 52 * i, 470 - 20 * (i % 2))], 18, rgb(('E8354A', '3C79D8', '5CC46A')[i]))) for i in range(3)]; rr(c, 1500, 640, 200, 210, 26); fill_stroke(c, rgb('9AA7C6'), 14)
            line(c, [(560, 170), (960, 170)], 1, INK, 0); rr(c, 430, 90, 420, 110, 12); fill_stroke(c, rgb('E8C08A'), 13); text(c, 'HOME, SWEET HOLE', 640, 162, 46, rgb('5A3420'))
            rr(c, 930, 740, 250, 34, 8); fill_stroke(c, rgb('8A5634'), 12); [line(c, [(x, 774), (x, 850)], 16, INK) for x in (960, 1150)]; rr(c, 1010, 690, 80, 52, 10); fill_stroke(c, PAPER, 11)
    if k < .98: bighole(c, t, lerp(1.0, 4.6, k ** 1.6), 0, y=470)
    if k > .55:
        c.push_group()
        with Look(c, 960, 500, lerp(.9, 1.0, ease((u - 1.0) / .5)) + .02 * u): room(c)
        g = c.pop_group(); c.set_source(g); c.paint_with_alpha(ease((k - .55) / .4))
    tag3(c, 'NO WIRES', 960, 610, 90, pop(u, a, .2), PAPER, 'E8354A', -.04); vignette(c, .55)
def s_ninex(c, t, u, d):
    """Nine. Nine. Nine."""
    H_ = [Z('n3g', i) + .02 for i in (3, 5, 7)]; pr = max([math.exp(-((t - h) / .07) ** 2) for h in H_]); y = 610 - 0 + 170 * (1 - max([math.exp(-((t - h) / .16) ** 2) for h in H_])); c.set_source_rgb(*rgb('4A3420')); c.paint(); glow(c, 960, 300, 1100, rgb('FFD98A'), .5)
    with Look(c, 1080, 620, 1.25), light_('glow5', .95): pad5(c, 860, 460, 900, t, press={'9': pr}, lit={'9': pr}); fingr5(c, 860 + 262, y + 40, 210, -.12)
    n = sum(t > h for h in H_); [words5(c, '9', 320 + 40 * i, 250 + 200 * i, 170, pop(t, h, .12, 2), SUN, -.1 + .1 * i) for i, h in enumerate(H_)]; vignette(c, .45)
def s_byheart(c, t, u, d):
    """He speaks along with her. Without a sound."""
    e = t > A('n3g', 16) - .1; booth_in(c, t, 'glow5', 1, dict(mood='tired', talk=.55 * abs(math.sin(t * 8)) if not e else 0, look=(-.3, -.2), blink=1 if not e and int(u * 1.2) % 2 else 0, tilt=.06 * math.sin(u * 2), other=(1.75, 1.35 + .25 * math.sin(t * 8)) if not e else None, bends=(1, 1)), z=cam(u, d, 1.0, 1.08), ribbon=RB)
    k = 1 - ease((t - A('n3g', 16)) / .2); [words5(c, w, 1540, 230 + 110 * i, 54, k * pop(u, .1 + .45 * i, .2), SAY['robot'], (.04, -.03, .03)[i]) for i, w in enumerate(('PRESS ONE...', 'PRESS TWO...', 'PRESS NINE...'))]; vignette(c, .45)
def s_home2(c, t, u, d):
    """The same quiet, the same question, and then the beep. This time he hears it."""
    b = t - T_BEEP2; m = talk('m3c', t); booth_in(c, t, 'glow5', 1, dict(mood='calm' if b < .05 else 'shock', blink=1 if .4 < u < 1.0 else 0, look=(-.7, .1) if b < .05 else (0, 0)), z=cam(u, d, 1.12, 1.26) + (.05 if b > .05 else 0), dx=60, dy=-30, ribbon=RB); rr(c, 90, 800, 720, 110, 55); c.set_source_rgba(*INK, .8); c.fill(); note5(c, [(130, 855), (770, 855)], t, 9, SAY['robot'], 1, 52 * m + 1.5, 7, ink=False)
    if 0 <= b < .8: a = 1 - ease((b - .4) / .3); [(c.new_path(), c.arc(450, 855, 70 + 520 * b + 26 * j, 0, 2 * math.pi), c.set_source_rgba(*(YEL, BLU)[j], .9 * a), c.set_line_width(14), c.stroke()) for j in (0, 1)]; words5(c, 'BEEP', 450, 700, 130, pop(b, 0, .1, 2) * (a > .05), PAPER)
    vignette(c, .5)
def s_wait(c, t, u, d):
    """Wait."""
    c.set_source_rgb(*rgb('FFC46A')); c.paint(); glow(c, 960, 430, 1000, (1, .96, .8), .8); talker5(c, 960, 470, lerp(235, 285, ease(u / d)), t, -1, mood='shock', look=(0, 0) if u > .9 else (-.4, .2), other=(1.75, .55) if u > .35 else None, bends=(1, 1 if u > .35 else -1), cord=(200, 1100)); vignette(c, .4, (.4, .2, .05))
def s_listen(c, t, u, d):
    """What he sees with his eyes shut: a hand, a tape machine, a button."""
    t0 = t - u; a = A('n3h', 5) - t0 - .1; b = A('n3h', 13) - t0; press = ease((u - a) / .2) * (1 - ease((u - a - .7) / .2)); two = ease((u - b) / .25); c.set_source_rgb(*rgb('2B1B4A')); c.paint(); glow(c, 960, 480, 1000, rgb('8A5AD0'), .6); mach = 760 * (1 - .25 * two)
    c.save(); c.translate(-330 * two, 0); robot5(c, 960, 430, 760, t if u < a + .15 else t0 + a + .15, .0); c.restore()
    if two < .98: hx, hy = lerp(1500, 762 + 0 * 1, ease((u - .1) / (a - .1))), lerp(1300, 640, ease((u - .1) / (a - .1))) - 0; c.push_group(); hand5(c, hx - 330 * two, hy + 24 * (1 - press), 150, rgb('E8B48C'), rgb('7A5AA8')); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(1 - two)
    if two > .02:
        with light_('day5'), Cam(c, max(.02, out_back((u - b) / .28, 1.6)), 1330, 460): key5(c, 1330, 460, 430, '1', ease((u - (A('n3h', 14) - t0)) / .12), ease((u - (Z('n3h', 16) - t0 - .25)) / .15), rgb('6BE58A'))
        hand5(c, 1360, lerp(1350, 560, ease((u - b - .05) / .4)), 200, rgb('E8B48C'), rgb('7A5AA8'))
    vignette(c, .45)
def hand5(c, x, y, s, skin, sleeve_):
    """Linda's hand: a finger that presses, a purple sleeve."""
    c.save(); c.translate(x, y); c.rotate(-.18); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); rr(c, -.42, 1.42, .98, 2.6, .20); fill_stroke(c, sleeve_, .075); c.new_path(); c.move_to(-.17, .15); c.curve_to(-.17, -.06, .17, -.06, .17, .15); c.line_to(.19, .50); c.curve_to(.52, .46, .66, .66, .60, .92); c.curve_to(.58, 1.20, .48, 1.3, .44, 1.5); c.line_to(-.30, 1.5); c.curve_to(-.36, 1.3, -.46, 1.14, -.44, .88); c.curve_to(-.62, .74, -.58, .50, -.38, .56); c.line_to(-.18, .66); c.close_path(); fill_stroke(c, skin, .075); [line(c, [(.24 + .16 * i, .60), (.24 + .16 * i, .84)], .035, mix(skin, INK, .5)) for i in (0, 1)]; rr(c, -.10, -.0, .20, .17, .08); fill_stroke(c, rgb('F0506E'), .04); c.restore()
def s_ear(c, t, u, d):
    """The finger does not count. What counts goes down the wire."""
    t0 = t - u; a = A('n3i', 6) - t0; dn = ease((u - .5) / .12); k = ease((u - a) / .5); c.set_source_rgb(*rgb('1A2350')); c.paint(); glow(c, 700, 500, 900, rgb('4A5CA8'), .5)
    with light_('day5'), Look(c, 960, 520, cam(u, d, 1.0, 1.05)):
        key5(c, 560, 500, 380, '9', dn, .7 * dn); fingr5(c, 590, lerp(1300, 610, ease(u / .5)), 190, -.12)
        if u > .6:
            for y, f, col, am in ((440, 6, YEL, 34), (560, 10, BLU, 28)): note5(c, [(780, y), (1360, y)], t, f, col, min(1, k + .25), am, 15, k=ease((u - .6) / .6))
        x, y = 1500, 500; c.new_path(); c.move_to(x - 20, y + 200); c.curve_to(x - 60, y + 90, x - 150, y + 40, x - 130, y - 90); c.curve_to(x - 110, y - 250, x + 150, y - 250, x + 150, y - 60); c.curve_to(x + 150, y + 60, x + 60, y + 80, x + 60, y + 180); c.curve_to(x + 60, y + 260, x, y + 260, x - 20, y + 200); c.close_path(); s = max(.02, pop(u, a - .15, .22)); 
        c.save(); p = c.copy_path(); c.new_path(); c.translate(x, y); c.scale(s, s); c.translate(-x, -y); c.append_path(p); fill_stroke(c, rgb('9AA7C6'), 20); c.new_path(); c.arc(x + 10, y - 60, 90, math.pi * .9, math.pi * 1.95); c.set_source_rgb(*INK); c.set_line_width(20); c.stroke(); c.new_path(); c.arc(x + 5, y - 20, 46, -1.2, 1.9); c.stroke(); c.restore()
    vignette(c, .4)
def s_twonotes(c, t, u, d):
    """One line for the row, one for the column. Where they meet, there is a button."""
    t2, t9 = T_TWO, T_NINE; a = wsine(t, t2 - .05, .82, .12); b = wsine(t, t9 - .05, .95, .12); s = A('n3i', 13) - .1; intro = ease((t - s) / .3) * (1 - ease((t - s - 1.4) / .25)); r, cl = (0, 1) if t < t2 + .85 else (2, 2); q = max(a, b); v = q if q > .02 else 0; c.set_source_rgb(*rgb('1A2350')); c.paint(); glow(c, 960, 500, 1100, rgb('4A5CA8'), .5)
    with Look(c, 960, 520, cam(u, d, 1.0, 1.06)), light_('night5', .92): pad5(c, 960, 530, 600, t, lit={'2': a, '9': b}, lines=(r, v, cl, v) if v > .02 else ((0, .6 * intro, 1, .6 * intro) if intro > .02 else None))
    tag3(c, 'LOW', 250, 260, 70, pop(t, s, .2), INK, YEL, -.04); tag3(c, 'HIGH', 1660, 260, 70, pop(t, s + .25, .2), INK, BLU, .04); fact_tag(c, t, s + .2, A('n3i', 24), 'ETSI PHONE STANDARD', y=900); vignette(c, .4)
def s_need(c, t, u, d):
    """No button. Two notes, and the same place in the grid."""
    t0 = t - u; a, b = A('n3i', 35) - t0, A('n3i', 36) - t0 + .1; c.set_source_rgb(*rgb('1A2350')); c.paint(); glow(c, 760, 330, 1000, rgb('4A5CA8'), .6); k1 = ease((u - a) / .3); k2 = ease((u - b) / .3)
    with Look(c, 880, 430, cam(u, d, 1.12, 1.26)), light_('night5', .92): pad5(c, 960, 530, 600, t, lines=(0, k1, 0, k2) if k1 > .01 else None, one=.9 * min(k1, k2), eyes=1 if u > 1.2 else 0, look=(.3 * math.sin(u * 3), -.4))
    vignette(c, .4)
def s_lowhigh(c, t, u, d):
    """He can do this one. He can do that one."""
    a, b = T_WL, T_WH; lo, hi = wsine(t, a, WL, .1), wsine(t, b, WL, .1); wide = 0
    with Look(c, 960, 540, cam(u, d, 1.0, 1.05)):
        back5(c, t, 'glow5', 1, posts=(160, 1790), rail=760)
        with light_('glow5', .95): bust(c, 640, 460, 205, t, hands=((-1.1, 3.1), (1.0, 3.1)), mood='shock' if max(lo, hi) > .1 else 'calm', look=(.8, .6 if t < a + 1.0 else -.6) if max(lo, hi) > .1 else (.5, 0), tilt=.06 * lo - .08 * hi)
        if lo > .02: note5(c, [(860, 640), (1840, 640)], t, 7, YEL, lo, 46, 17, k=ease((t - a) / .25))
        if hi > .02: note5(c, [(860, 380), (1840, 380)], t, 14, BLU, hi, 38, 17, k=ease((t - b) / .25))
    tag3(c, 'LOW', 1560, 790, 74, pop(t, a, .15), INK, YEL, -.03); tag3(c, 'HIGH', 1560, 230, 74, pop(t, b, .15), INK, BLU, .03); vignette(c, .4)
def s_both(c, t, u, d):
    """Two notes, one mouth."""
    j = u * 9; back5(c, t, 'glow5', 1, posts=(160, 1790), rail=760, z=1.45)
    with light_('glow5', .95): bust(c, 960, 480, 250, t, hands=((-1.0, 3.1), (1.0, 3.1)), mood='woozy' if u > .35 else 'shock', look=(0, 0), shiver=1.2 * (u < 1.0), tilt=.05 * math.sin(j))
    [words5(c, 'PFF', 960 + k * 480, 420, 110, pop(u, .35 + .2 * (k > 0), .14, 2), (YEL, BLU)[k > 0], .1 * k) for k in (-1, 1)]; vignette(c, .45)
def s_again(c, t, u, d):
    """They start again, the moment he is quiet. On the very note he is looking for, but he is too annoyed to notice."""
    a, q = HOWLS[1]; h = max(wsine(t, a, q, .2), wsine(t, A('n3k', 3) - .1, 1.6, .25)); ridge5(c, t, 'glow5', h, y=690, z=1.02 + .02 * u)
    for i, x in enumerate((880, 1200, 1390)): (note5(c, [(x, 330 + 60 * (i == 2)), (x - 520, 190 - 40 * i + 50)], t, 13, BLU, h, 24, 12) if h > .03 else None)
    vignette(c, .5)
def s_ears(c, t, u, d):
    """Hands over the ears. The answer goes over his head, in blue."""
    a, q = HOWLS[2]; h = max(.8, wsine(t, a, q, .2)); b = A('n3k', 14) - (t - u); k = ease((u - b) / .3); booth_in(c, t, 'glow5', 1, lambda c: bust(c, 1080, 470, 205, t, hands=((-lerp(1.0, 1.02, k), lerp(3.1, .10, k)), (lerp(1.0, 1.02, k), lerp(3.1, .10, k))), bends=(1, -1) if k < .35 else (-1, 1), mood='cross', blink=1 if k > .9 else 0, look=(.7, -.5)), hand='hook', cord=False, z=cam(u, d, 1.0, 1.12), dx=60, ribbon=RB)
    note5(c, [(1990, 120), (560, 150)], t, 26, BLU, h, 30, 15); vignette(c, .45)

SHOTS_B = [(CS[2], cardshot(2)), (S0('n2a') - .08, s_noon), (A('n2a', 9) - .10, s_shadow1), (S0('n2b') - .10, s_oven), (A('n2b', 12) - .12, s_behind), (A('n2b', 20) - .10, s_clock), (S0('n2c') - .12, s_heat), (A('n2c', 16) - .12, s_read), (S0('n2d') - .12, s_left), (A('n2d', 17) + .25, s_forwho), (A('n2d', 24) - .12, s_drink), (S0('n2e') - .12, s_real), (A('n2e', 16) - .12, s_world), (A('n2e', 30) - .12, s_gone), (A('n2e', 39) - .12, s_still), (S0('n2f') - .10, s_dont), (S0('n2g') - .12, s_sunset), (A('n2g', 23) - .12, s_leave), (S0('n2h') - .10, s_straight), (A('n2h', 22) - .10, s_circles), (A('n2h', 35) - .15, s_moon), (S0('n2i') - .12, s_far859), (S0('n2j') - .15, s_run), (RINGS[6][0] - .04, s_stop), (S0('n2k') + 1.35, s_silent), (A('n2k', 10) - .20, s_picked), (S0('n2l') - .15, s_light), (A('n2l', 12) - .12, s_lights), (S0('m2a') - .12, s_hang), (S0('n2m') - .10, s_empty), (A('n2m', 6) - .12, s_prints), (A('n2m', 9) - .08, s_ribbon), (A('n2m', 13) - .10, s_bulb), (S0('n2n') - .15, s_lefton),
           (CS[3], cardshot(3)), (S0('n3a') - .08, s_plane), (A('n3a', 18) - .10, s_looking), (S0('n3b') - .10, s_help), (A('n3b', 6) - .10, s_flash), (A('n3b', 24) - .12, s_around), (A('n3b', 30) - .15, s_wrongplace), (S0('n3c') - .10, s_859b), (S0('n3d') - .10, s_one), (S0('m3b') - .08, s_sorry), (S0('n3e') - .10, s_hole), (A('n3e', 27) - .12, s_pen), (S0('n3f') - .10, s_goesout), (A('n3f', 13) - .12, s_inside), (S0('n3g') - .10, s_ninex), (A('n3g', 8) - .12, s_byheart), (S0('m3c') - .12, s_home2), (S0('n3h') - .10, s_wait), (A('n3h', 3) - .15, s_listen), (S0('n3i') - .10, s_ear), (A('n3i', 9) - .10, s_twonotes), (A('n3i', 27) - .12, s_need), (S0('n3j') - .10, s_lowhigh), (A('n3j', 12) - .10, s_both), (S1('n3j') + .02, s_again), (A('n3k', 6) - .12, s_ears)]
