"""Long 6, the whiteout: he walks through nights that we know (29, L5, L4, 31, 33 and more), this time on the other side, with his face. Widescreen. Everything takes its set pieces from the kits of those nights."""
from lakekit import *
from pickleprops import river4, ribbon4, zed
from picklefolk import FAM, BAND, townie
ALL = [FAM[k] for k in ('dad', 'mom', 'ben', 'lily', 'tim', 'bowl0', 'bowl1', 'bowl2', 'bowl3', 'bowl4', 'twin1', 'twin2', 'pike', 'gary')] + BAND + [townie(i) for i in range(67)]      # the hundred of Lower Pickle, in the order of L4
import assets_tide as TI, assets_ridge as RG, assets_rollbed as RB, assets_poles as PL
from assets_moose import mt, mink

# ---------------- Night 29: the tidal flats at sunset ----------------
POLES6 = [(1690, 1010, 1.0), (1500, 852, .72), (1372, 760, .54), (1282, 698, .41), (1216, 654, .32), (1166, 622, .25), (1126, 598, .20), (1094, 580, .16), (1068, 566, .13), (1048, 556, .105)]
def pole6(c, x, y, k, tilt=0.0, sign_=None, t=0.0):
    ink = inkk(); w = 58 * k; h = 560 * k; c.save(); c.translate(x, y); c.rotate(tilt); line(c, [(0, 6 * k), (0, -h)], w + 18 * k, ink); line(c, [(0, 4 * k), (0, -h)], w, Q('7C5A50')); line(c, [(-w * .24, 0), (-w * .24, -h)], w * .18, Q('A67E6C'), .8); line(c, [(0, -h * .80), (0, -h * .98)], w, Q('F4EBDD')); c.restore()
    if sign_: TI.outsign29(c, x - 4 * k, y - h * .70, 330 * k, sign_, .03 * math.sin(t * 1.3), .55 + .45 * AMB[0])
def flats6(c, t, tod='mud6', poles=True, houses=1.0, hz=470, px=0.0, sign_=None, back=None, z=1.0, zx=960, zy=700):
    """The sea has gone home. Poles in a long curve, a few windows on the beach far away. back(c): somebody between the poles."""
    with Look(c, zx, zy, z):
        lake6(c, t, tod, hz=hz, seed=7, trees=.12, px=px); P = OC[tod]; R = random.Random(5)
        for i in range(30): v = ((i + .5) / 30) ** 1.5; y = hz + 14 + (H - hz) * v; x = R.uniform(-300, W + 200); L_ = (60 + 420 * v) * R.uniform(.5, 1.2); oval(c, x + L_ / 2, y, L_ / 2, 3 + 13 * v); fillc(c, mix(rgb(P['sky'][2]), rgb(P['sky'][3]), R.random()), .55)
        for i in range(60): v = R.random() ** 1.3; y = hz + 16 + (H - hz) * v; x = R.uniform(-100, W); L_ = (24 + 90 * v); c.new_path(); c.move_to(x, y); c.curve_to(x + L_ * .3, y - 3 - 6 * v, x + L_ * .6, y + 3 + 6 * v, x + L_, y); c.set_source_rgba(*rgb(P['ice'][2]), .45); c.set_line_width(2 + 4 * v); c.stroke()
        with light_(tod):
            for i in range(4): x = 760 + i * 74 + 10 * math.sin(i * 3); y = hz + 2; s = 34; c.rectangle(x - s * .5, y - s * .62, s, s * .62); fill_stroke(c, Q(('8A5A6E', '5A6AA0', 'A8606A', '6A7A6E')[i]), 3.5, inkk()); poly(c, [(x - s * .66, y - s * .60), (x, y - s * 1.12), (x + s * .66, y - s * .60)]); fill_stroke(c, Q('4A3A5E'), 3.5, inkk()); c.rectangle(x - s * .14, y - s * .44, s * .28, s * .24); fillc(c, SUN_L, houses); glow(c, x, y - s * .3, s * 1.4, SUN, .45 * houses)
            pp = POLES6[::-1]
            for i, (x, y, k) in enumerate(pp if poles else ()):
                if back and i == len(pp) - 3: back(c)
                pole6(c, x, y, k, .015 * math.sin(i * 2.2), sign_ if i == len(pp) - 1 else None, t)
            if back and not poles: back(c)
def coatman(c, x, y, s, t, **k): return keep6(c, x, y, s, t, **k)

# ---------------- L5: the phone booth ----------------
def inbooth6(c, t):
    r = keep6(c, .055, -.035, .70, t, -1, hands=((.13, -.02), (-.13, .20)), lan=1, mood='calm', look=(.4, .1), glow_=.9); h = r['head']; c.save(); handset5(c, h[0] - .125, h[1] + .02, .21, .12, 1); c.restore()
def phonenight6(c, t, k=1.0, z=1.0, ring=0.0, lamp=1.0, pick=1.0):
    """He is the one who picked up."""
    with Look(c, 960, 560, z):
        desert5(c, t, 'found5' if lamp > .5 else 'cloud5', hz=640, free=(500, 1400), wind=.5)
        with light_('found5' if lamp > .5 else 'cloud5', .80 if lamp > .5 else .5):
            booth5(c, 1010, 930, 720, t, lamp, (lambda c: inbooth6(c, t)) if pick > .5 else None, ring=ring, hand='off' if pick > .5 else 'hook', to=(-.085, -.545) if pick > .5 else None, ribbon=.45 if pick > .5 else None, things='d')
# ---------------- L4: the old bridge ----------------
def bridgenight6(c, t, x=960, y=640, z=1.25, tie=1.0, him=1.0):
    """A hundred zombies on the bank, and he ties a ribbon across the bridge. Nobody turns round."""
    def md(c):
        R = random.Random(8); far = [(330 + i * 84 + R.uniform(-14, 14), R.uniform(716, 742)) for i in range(7)]; near = sorted([(350 + i * 66 + R.uniform(-20, 20), R.uniform(838, 930) - .12 * i * 14) for i in range(7)], key=lambda q: q[1]); [zed(c, a, b, 215, ALL[(i * 11 + 4) % 100], t, 1, look=(-1.0, .4), seed=i) for i, (a, b) in enumerate(far)]; [zed(c, a, b, 262 + (b - 830) * .8, ALL[(i * 5 + 3) % 100], t, 1, look=(-1.0, .3), seed=20 + i) for i, (a, b) in enumerate(near)]
    def fr(c):
        if him: a = .02 * math.sin(t * 9); keep6(c, 960, 852, 330, t, 1, hands=((-.02, -.02), (.18, .05 + a)), mood='calm', look=(.8, .1), lean=.06); lantern6(c, 900, 762, 92, 1, t)
    river4(c, t, 'mist', x, y, z, ribbon=tie, mid=md, front=fr, haze=.6, wind=1.0)
# ---------------- Night 31: a truck in a thunderstorm ----------------
def trucknight6(c, t, flash=0.0, z=1.0):
    """The cab of Walt's old truck from the front, at two in the morning. The lamp sits between them."""
    grad(c, 0, 0, 0, H, ((0, '0C0F28'), (.6, '1E2450'), (1, '12142E'))); c.paint(); c.new_path(); c.move_to(-10, 560); [c.line_to(x, 430 - 210 * math.exp(-((x - 1500) / 330.0) ** 2) - 60 * math.sin(x * .004)) for x in range(-10, W + 21, 20)]; c.line_to(W + 20, H); c.line_to(-10, H); c.close_path(); fillc(c, '171A3E')
    if flash > .01: c.set_source_rgba(.80, .86, 1, .55 * flash); c.paint()
    with Look(c, 960, 540, z):
        with light_('mid6', .86):
            ink = inkk(); T_ = Q('3E8E92'); rr(c, 170, -60, 1580, 1400, 150); fill_stroke(c, T_, 20, ink); rr(c, 260, 60, 1400, 640, 110); c.set_source_rgb(*mix(rgb('16183C'), SUN, .10)); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(20); c.stroke(); c.save(); rr(c, 260, 60, 1400, 640, 110); c.clip()
            rr(c, 300, 330, 1320, 600, 90); fill_stroke(c, Q('6A4A3E'), 14, ink); glow(c, 1000, 560, 620, SUN, .40); RG.walt31(c, 690, 400, 150, t, lit=.92, look=(.55, .25), happy=0, tilt=.03 * math.sin(t * .8), blink=1 if (t * .4) % 1 > .93 else 0); kbust6(c, 1290, 410, 148, t, hands=((-1.92, 1.72), (1.05, 3.1)), bends=(-1, -1), mood='calm', look=(-.7, .1)); lantern6(c, 1000, 548, 150, 1, t)
            c.restore(); rr(c, 260, 60, 1400, 640, 110); c.set_source_rgb(*ink); c.set_line_width(20); c.stroke(); rr(c, 150, 700, 1620, 500, 60); fill_stroke(c, T_, 20, ink); [(c.new_path(), c.arc(x, 900, 86, 0, 2 * math.pi), fill_stroke(c, Q('E8ECF6'), 16, ink)) for x in (340, 1580)]; rr(c, 560, 800, 800, 190, 40); fill_stroke(c, Q('2A5E64'), 16, ink); [line(c, [(600, 840 + 38 * i), (1320, 840 + 38 * i)], 9, ink) for i in range(4)]; line(c, [(700, 690), (960, 420 + 60 * math.sin(t * 2.6)), (962, 418 + 60 * math.sin(t * 2.6))], 0.1, ink)
    rainy(c, t, .30, .18, 60)
# ---------------- Night 33: a bed on a hill ----------------
def bednight6(c, t, u, mood='calm'):
    """Up the whole long hill, from three twenty-two to six twenty-two. It has a head start, a quilt, and an owl."""
    c.save(); c.translate(330, -560); c.scale(1.16, 1.16); roll = -170 * u; P, Y = RB.slope33(c, t, 'night', -.17, 1130, roll=2000 + 150 * u, hz=700, moon_=(250, 640)); x = 700; an = math.atan(-.17); y = Y(x) + 176
    c.save(); c.translate(x, y); c.rotate(an); RB.bedside33(c, 0, 0, 720, t, ph=t * 2.0, lit=.86, face=1, look=(0, 0), lift=-1.25, ribbon=0, flut=.2); RB.owl33(c, 330, -262, 46, t, lit=.86, turn=-.6 * (math.sin(t * .8) > -.2)); c.restore(); p = t * 5.6
    with light_('four6', .84):
        c.save(); c.translate(x - 505, Y(x - 505) + 182); c.rotate(an * .5); r = keep6(c, 0, 0, 430, t, 1, feet=((-.13 * math.cos(p) - .06, -.05 * max(0, math.sin(p))), (.13 * math.cos(p) - .06, -.05 * max(0, -math.sin(p)))), hands=((.27, .02), (.29, .05)), lean=.34, crouch=.1, mood=mood, look=(.7, .1)); c.restore(); lantern6(c, x - 372, Y(x - 372) - 34, 92, 1, t)
    c.restore()
