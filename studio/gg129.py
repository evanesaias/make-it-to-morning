"""GG129, The Shoes (Evan's script): five foot four, and every pair of boots is taller. python3 gg129.py sheet"""
from gg_money import *
import script_gg129 as SC
L, TOTAL, w = start('gg129', SC, dict(you2=.16, ex2=.25, seven=.10, tip=.75, hyd2=.30, door2=.45, rais2=.40, party=.28, guy=.60, stilt=.06, end=2.35), dict(you=.10, ex2=.02), {"5'4\"", '4-INCH', "6'2\"", '7-INCH', 'TIPPING', '9-FOOT', "5'9\"", '11-INCH', 'TITANIUM', 'SURGERY.'}); TOTAL = round(TOTAL * 30) / 30
G_ = .78
HOME = dict(sun=(.35, .70, .85), sunc=(.52, .46, .38), ambs=(.66, .62, .62), ambg=(.46, .40, .40), fogd=0); PARTY = lambda t: dict(sun=(.30, .70, .85), sunc=(.44, .40, .44), ambs=(.56 + .10 * math.sin(t * 5), .50, .62 + .10 * math.sin(t * 5 + 2)), ambg=(.40, .34, .46), fogd=0)
PUR = rgb('7A3AB0'); TI = rgb('B8C2D6')
def boots(M, h, kind='boot', feet=((0, 0), (0, 0)), t=0, piston=0.0):
    """Platform boots under Greg (scale G_): h is how much higher he stands."""
    for s, (dy, dz) in zip((1, -1), feet):
        B = M @ T(s * .11 * G_, dy, dz + .04)
        if kind == 'boot':
            put('soft', B @ T(0, h / 2, 0) @ S(.19, h, .33), INK); n = max(1, int(h / .11)); [put('box', B @ T(0, h * (i + .5) / n, 0) @ S(.195, .022, .335), rgb(('FF5AA0', 'FFD23F', '7FE0BE')[i % 3]), .3) for i in range(n)]
        elif kind == 'hyd':
            put('soft', B @ T(0, .05, 0) @ S(.26, .10, .42), rgb('E8B23A')); [put('cyl', B @ T(x, .10 + (h - .16) / 2, z) @ S(.026, h - .16, .026), TI) for x in (-.06, .06) for z in (-.10, .10)]; put('cyl', B @ T(0, .10 + h * .28, 0) @ S(.060, h * .56, .060), RED); put('cyl', B @ T(0, h * .7, 0) @ S(.034, h * .55, .034), TI); put('soft', B @ T(0, h - .05, 0) @ S(.22, .10, .36), INK); put('ball', B @ T(0, h - .05, .19) @ S(.028), rgb('FF4030') if math.sin(t * 12 + s) > 0 else rgb('6BE08A'), 1)
        else:
            put('cyl', B @ T(0, h / 2, 0) @ S(.040, h, .040), TI); put('cyl20', B @ T(0, .04, 0) @ S(.12, .08, .12), INK); put('soft', B @ T(0, h - .04, 0) @ S(.22, .08, .34), INK); [put('cyl', B @ T(0, h * k, 0) @ S(.052, .05, .052), rgb('8A93A8')) for k in (.25, .5, .75)]
        put('cyl', B @ T(0, h + .13, -.03) @ S(.082, .24, .092), PUR); put('soft', B @ T(0, h + .05, .01) @ S(.15, .12, .29), PUR)
def g(M, t, h=0.0, kind=None, fo=((0, 0), (0, 0)), **k):
    if kind: boots(M, h, kind, fo, t)
    f = tuple((s * .11, (.05 if kind else 0) + dy / G_, dz / G_) for s, (dy, dz) in zip((1, -1), fo)); return you(M @ T(0, h, 0) @ S(G_), t, **{**dict(feet=f), **k})
WALK = lambda ph, a=.16, up=.08: tuple((max(0, math.cos(ph + q)) * up, math.sin(ph + q) * a) for q in (0, math.pi))
def fair(z=-3.0):
    lawn(); put('box', T(0, .01, 0) @ S(60, .02, 4.5), rgb('E8D2A0')); cloud(-5, 9, -34); cloud(6, 12, -38, 1.3); ferriswheel(T(-1.9, 0, -9) @ S(1.1), 0, .4); [put('cone20', T(x, 2.6, -6.5) @ S(1.3, 1.4, 1.3), rgb(c)) for x, c in ((3.2, 'EE3B3B'), (5.8, '4F9BE8'))]; [put('cyl20', T(x, 1.0, -6.5) @ S(1.05, 2.0, 1.05), WHITE) for x in (3.2, 5.8)]
def tallsign(x, y, txt, z=-.35):
    put('cyl', T(x, 1.3, z) @ S(.035, 2.6, .035), WOOD_D); put('soft', T(x, 2.42, z + .04) @ S(1.02, .66, .05), GOLD); K.pic(('ts', txt), lambda c: [ctext(c, s, 300, 105 + 100 * i, 84 if len(s) < 12 else 72, INK if i < 2 else RED) for i, s in enumerate(txt)], T(x, 2.42, z + .07) @ S(.96, .60, 1), 600, 375); put('soft', T(x - .02, y, z + .10) @ S(1.0, .055, .05), RED); put('cone', T(x + .50, y, z + .12) @ RZ(-math.pi / 2) @ S(.07, .16, .07), RED)
KID = dict(skin='F4C6A0', hair='D98A3A', top='EE3B3B', legs='4F6FD0', style='curl')
def lolly(M): put('cyl', M @ T(0, -.10, 0) @ S(.010, .22, .010), WHITE); put('cyl20', M @ T(0, .05, 0) @ RX(math.pi / 2) @ S(.085, .03, .085), rgb('FF5AA0'))
# ---------- shots ----------
def s_sign(t, u, d):
    """Frame 1: the sign says this tall. A child is. He is not."""
    fair(); tallsign(0, 1.60, ('YOU MUST BE', 'THIS TALL', 'TO RIDE')); hop = .05 * abs(math.sin(t * 13)); g(T(-.36, hop, .10), t, mouth='grit', eye=1.2, brow=-.8, by=2, look_=(.5, -.9), nod=-.18, hands=((.30, 1.86, .05), (-.30, .72, .05)), feet=((.11, .05, -.02), (-.11, .05, -.02))); H_ = person(T(.42, 0, .10) @ S(.93), t, **{**KID, **dict(mouth='smile', eye=.55, brow=.1, look_=(-.9, .4), yaw=-.35, hands=((.10, 1.42, .30), (-.30, .76, .06)))}); lolly(T(.40, 1.40, .42)); return shot((0, 1.50, 3.1 - .35 * ease(u / d)), (0, 1.36, 0), 36, t, FRONT, hh=.2)
def shopbg(): room(rgb('E8B8D0'), rgb('B9794A'), -2.2); [(put('soft', T(x, y, -2.0) @ S(1.0, .05, .4), WHITE), [put('soft', T(x - .28 + .28 * i, y + .12, -1.95) @ S(.16, .18, .30), rgb(c)) for i, c in enumerate(('EE3B3B', '4F9BE8', 'FFC533'))]) for x in (-1.0, 1.0) for y in (1.0, 1.7, 2.4)]
def s_boots(t, u, d): shopbg(); y = lerp(-.0, .24, back(ramp(u, .12, .34))); g(T(-.02, 0, -.3), t, y, 'boot', mouth='grin', eye=1.0, brow=.2, hands=((.34, 1.02, .02), (-.34, 1.02, .02)), nod=-.08); pricetag(T(.27, 1.60, .15) @ S(.75), '$420', u - .15); return shot((0, .92, 3.0 - .2 * u), (0, .90, -.3), 36, t, HOME, hh=.2)
def s_lift(t, u, d): shopbg(); boots(T(-.05, .0, -.2), .24, 'boot'); [put('cyl', T(s * .088 - .05, .60, -.19) @ S(.055, .5, .055), SKIN) for s in (1, -1)]; [put('box', T(.30, yy, -.05) @ S(.22, .014, .02), INK) for yy in (.02, .24)]; put('box', T(.30, .13, -.05) @ S(.016, .22, .02), INK); K.pic('4in', lambda c: ctext(c, '4"', 128, 180, 190, RED, stroke=20, sc=WHITE), T(.52, .14, -.03) @ S(.26), 256, 256); return shot((.05, .55, 1.55 - .2 * u), (.08, .36, -.2), 36, t, HOME, hh=.2)
def street_(): put('box', T(0, -.05, 0) @ S(60, .1, 60), rgb('C8CCD8')); [building(T(x, 0, -8), 4.2, h, rgb(c), i) for i, (x, h, c) in enumerate(((-4.4, 9, 'E0A07A'), (0, 12, '8FA8D8'), (4.4, 8, 'E8C07A')))]; tree(T(-2.6, 0, -4.5), .9); tree(T(2.9, 0, -4.8), 1.0, kind=1)
def s_ex(t, u, d):
    """Her ex, from the point of view of his belt."""
    street_(); girl(T(.52, 0, -.35), t, mouth='smile', look_=(-.6, -.7), yaw=-.35, nod=-.12, eye=1.0, brow=.3); ex(T(-.10, 0, -.45) @ S(1.24), t, mouth='smile', eye=.6, brow=.1, hands=((.44, 1.10, .16), (-.34, .98, .02)), nod=.10, look_=(-.3, .6)); g(T(-.62, 0, .05) @ RY(.6), t, .24, 'boot', mouth='flat', eye=1.25, brow=.8, look_=(.3, -1), nod=-.42); return shot((0, .95, 3.6 - .3 * u), (0, 1.32, -.3), 38, t, FRONT, hh=.3)
def s_sneak(t, u, d): put('box', T(0, -.05, 0) @ S(60, .1, 60), rgb('C8CCD8')); [(put('soft', T(s * .16, .09, .0) @ RY(s * .15) @ S(.17, .15, .42), WHITE), put('soft', T(s * .16, .03, .0) @ RY(s * .15) @ S(.185, .06, .44), rgb('D8D2C4')), put('cyl', T(s * .16, .55, -.10) @ S(.10, .9, .10), rgb('3A4160')), [put('box', T(s * .16, .168 - .02 * i, .02 + .06 * i) @ S(.12, .012, .02), rgb('8A93A8')) for i in range(3)]) for s in (1, -1)]; bush(T(-1.0, 0, -1.8)); H_ = you(T(.62, -1.02, .10) @ RY(-.8), t, eye=1.2, brow=.9, mouth='wobble', look_=(-.6, .8)); return shot((0, .55, 1.7 - .15 * u), (.06, .34, 0), 38, t, FRONT, hh=.2)
def s_seven(t, u, d):
    """The camera has to look for him."""
    shopbg(); k = ease(ramp(u, .3, d * .72)); y = lerp(.24, .62, back(ramp(u, .15, .45))); g(T(0, 0, -.35), t, y, 'boot', mouth='grin', eye=1.05, brow=-.2, hands=((.34, 1.02, .02), (-.34, 1.02, .02))); pricetag(T(.32, 1.96, .15) @ S(.72), '$1,150', u - w('seven', '$') + L['seven'].t0); return shot((0, lerp(.55, 1.45, k), 2.9), (0, lerp(.35, 1.42, k), -.35), 38, t, HOME, hh=.2)
def s_tip(t, u, d):
    """Three steps, a wobble, and down like a tree."""
    street_(); f = L['tip'].t1 - (t - u) - .10; k = ramp(u, f, f + .42) ** 2.2; ph = t * 7; a = .16 * math.sin(u * 7) * (k == 0); M = T(-.10 - .85 * k, 0, -.4) @ RZ(a * 1.2 - 1.50 * k); g(M, t, .62, 'boot', WALK(ph) if k == 0 else ((0, 0), (0, 0)), mouth='yell' if k > 0 or abs(a) > .1 else 'grit', eye=1.28, brow=1.0, by=8, hands=((.52, 1.36 + .2 * math.sin(t * 15), .1), (-.52, 1.36 - .2 * math.sin(t * 15), .1))); [put('box', T(.95 + .1 * i, .14, -.9) @ S(.36, .28, .3), WOOD) for i in range(1)]; return shot((.10, 1.35, 3.7), (.10, 1.08, -.4), 40, t, FRONT, .03 * (.98 < k) * math.exp(-max(0, u - f - .42) * 6), hh=.3)
def garage(): room(rgb('8A93A8'), rgb('5A6072'), -2.2); [put('box', T(0, .3 + .5 * i, -2.12) @ S(8, .02, .02), rgb('6A7284')) for i in range(8)]; put('soft', T(-1.1, .55, -1.7) @ S(.9, 1.1, .6), RED); [put('box', T(-1.1, .28 + .27 * i, -1.39) @ S(.8, .02, .02), INK) for i in range(4)]
MECH = dict(skin='8A5638', hair='1D1512', top='F0A030', legs='F0A030', hat='F0A030', stache=True, wide=1.12)
def s_hyd(t, u, d): garage(); g(T(-.14, 0, -.45), t, .70, 'hyd', mouth='smile', eye=1.0, brow=.3, look_=(.3, .9), nod=.18, hands=((.34, 1.02, .02), (-.34, 1.02, .02))); person(T(.56, -.10, -.05) @ RY(-1.1), t, **{**MECH, **dict(hip=.55, lean=.35, feet=((.12, .10, .22), (-.12, .10, -.18)), hands=((.12, .72 + .04 * math.sin(t * 20), .48), (-.14, .66, .44)), brow=-.4, eye=.8, nod=.2)}); [put('ball', T(.10 + .3 * math.sin(i * 7 + t * 9), .55 + .35 * ((t * 3 + i / 9) % 1), .1) @ S(.016), GOLD, 1) for i in range(9)]; pricetag(T(.42, 1.86, .1) @ S(.75), '$2,800', u - .2); return shot((0, 1.35, 3.4 - .2 * u), (0, 1.12, -.35), 38, t, HOME, hh=.2)
def s_heels(t, u, d): garage(); p = .55 + .30 * ease(ramp(u, .15, .75)); boots(T(0, 0, -.2), p, 'hyd', t=t); [put('cyl', T(s * .088, p + .50, -.19) @ S(.055, .6, .055), SKIN) for s in (1, -1)]; [put('ball', T(s * (.25 + .5 * ((t * 2 + i / 5) % 1)), .12 + .10 * i, 0) @ S(.07 * (1 - ((t * 2 + i / 5) % 1)) + .02), WHITE, .7) for s in (1, -1) for i in range(5)]; return shot((.15, .75, 1.9), (0, .52, -.2), 38, t, HOME, .012, hh=.1)
def flat(hole=2.05, z=-.8, tall=False):
    """His flat, seen through a doorway. hole: how high the opening is."""
    put('box', T(0, -.05, 0) @ S(30, .1, 30), rgb('B9794A')); put('box', T(0, 2.4, -3.2) @ S(9, 7, .1), rgb('F2D9A8')); wl = rgb('6FB0A8')
    for s in (1, -1): put('box', T(s * 1.52, 2.4, z) @ S(2.0, 7, .16), wl); put('box', T(s * .55, hole / 2, z + .04) @ S(.09, hole, .20), WHITE)
    put('box', T(0, hole + 2.5, z) @ S(1.1, 5, .16), wl); put('box', T(0, hole + .03, z + .04) @ S(1.2, .10, .20), WHITE)
def s_door(t, u, d):
    """What one sees of him in his own flat."""
    flat(2.05); hit = d * .55; k = ramp(u, 0, hit); b = math.exp(-max(0, u - hit) * 7) * (u >= hit); g(T(0, 0, lerp(-2.6, -1.16, k)) @ RX(-.10 * b), t, .85, 'hyd', WALK(t * 7) if u < hit else ((0, 0), (0, 0)), mouth='smile', hands=((.32, .78, .08), (-.32, .78, .08))); return shot((0, 1.40, 3.0), (0, 1.36, -.8), 40, t, HOME, .05 * b, hh=.2)
def s_bonk(t, u, d): flat(2.05); q = .02 * math.sin(t * 40) * math.exp(-u * 3); H_ = g(T(q, -.60, -.56) @ RX(-.06), 1.0, .85, 'hyd', mouth='grit', eye=.9, brow=1.0, look_=(.5 * math.sin(t * 9), -.6)); a = t * 5; [put('rock', at_(H_ @ T(.34 * math.cos(a + i * 1.57), .40, .30 * math.sin(a + i * 1.57)), .055), GOLD, 1) for i in range(4)]; return shot((0, 1.70, 1.9), (0, 1.52, -.5), 38, t, HOME, hh=.1)
def at_(M, s): p = at(M, (0, 0, 0)); return T(*p) @ S(s)
def s_raise(t, u, d):
    """Every doorway, up to the ceiling and a little further."""
    k = ease(ramp(u, .25, d * .85)); h = lerp(2.05, 3.55, round(k * 8) / 8); flat(h); ladder(T(-.70, 0, -.45), 2.4); person(T(-.70, .95, -.35) @ RY(.9), t, **{**MECH, **dict(hands=((.16, 1.55 + .28 * math.sin(t * 13), .40), (-.10, 1.45 + .28 * math.sin(t * 13), .42)), eye=.7, brow=-.6, mouth='grit')}); hy = 2.62 + .28 * math.sin(t * 13); sledge(T(-.32, hy, -.22) @ RZ(-1.1) @ S(.7)); [put('rock', T(.7 * math.sin(i * 5), h - 1.8 * ((t * 1.3 + i / 14) % 1) ** 2, -.55 + .3 * math.cos(i * 3)) @ RZ(t * 5 + i) @ S(.05 + .03 * (i % 3)), rgb('6FB0A8') if i % 2 else WHITE) for i in range(14)]; pricetag(T(.30, 1.80, .1) @ S(.95), '$6,200', u - .2); return shot((0, 1.75, 4.6), (0, 1.75, -.8), 40, t, HOME, .010, hh=.3)
def s_apart(t, u, d):
    """The neighbor upstairs has a doorway now, too."""
    flat(3.55); g(T(0, 0, lerp(-1.9, -.65, ease(u / d))), t, .85, 'hyd', WALK(t * 7), mouth='grin', eye=1.0, brow=-.2, hands=((.34, 1.02, .02), (-.34, 1.02, .02))); person(T(.0, 2.49, -1.35) @ S(.68), t, **{**OLDLADY, **dict(hip=.55, lean=.5, nod=.35, eye=1.2, brow=.7, mouth='open', hands=((.24, .78, .42), (-.24, .78, .42)), look_=(0, .9))}); put('box', T(0, 2.46, -1.6) @ S(1.5, .06, 1.3), WOOD_D); return shot((0, 1.75, 4.6), (0, 1.90, -.8), 40, t, HOME, hh=.3)
def club(t): room(rgb('4A2A7A'), rgb('3A2A5A'), -2.6); [put('box', T(-2 + .5 * i, .003, -1.2 + .5 * j) @ S(.47, .02, .47), rgb(('FF5AA0', '4F9BE8', 'FFC533', '7FE0BE')[(i * 3 + j * 5 + int(t * 4)) % 4]), .5) for i in range(9) for j in range(6)]; put('ball2', T(0, 3.15, -1.4) @ S(.28), rgb('DDE4F6'), .6); put('cyl', T(0, 3.6, -1.4) @ S(.012, .7, .012), INK); [person(T(x, .05 * abs(math.sin(t * 8 + i)), z), t + i, **{**CROWD[i], **dict(hands=((.3, 1.5 + .1 * math.sin(t * 8 + i), .1), (-.3, 1.5 - .1 * math.sin(t * 8 + i), .1)), mouth='smile')}) for i, (x, z) in enumerate(((-1.05, -1.9), (1.1, -2.0), (-.45, -2.2), (.55, -2.3)))]
def s_party(t, u, d):
    """Finally: eye to eye. Even a little above."""
    club(t); k = ease(ramp(u, d - .55, d - .25)); g(T(-.34, 0, -.4), t, .70, 'hyd', mouth='grin', eye=.7, brow=.1, yaw=.40, look_=(.7, .1), hands=((.34, 1.02, .02), (-.30, 1.0, .06))); girl(T(.36, 0, -.4), t, mouth='smile', eye=1.0, yaw=lerp(-.25, .7, k), look_=(lerp(-.5, .8, k), 0)); return shot((0, 1.62, 3.1 - .25 * u), (0, 1.34, -.4), 37, t, PARTY(t), hh=.2)
def s_guy(t, u, d):
    """Five foot nine, a T-shirt, and shoes with a hole."""
    club(t); k = ease(ramp(u, .55, 1.10)); normal(T(.34, 0, -.4), t, mouth='smile', eye=.95, brow=.2, yaw=-.15, hands=((.30, .78, .06), (-.44, 1.10, .02))); girl(T(-.30, 0, -.42), t, mouth='grin', eye=.8, brow=.3, yaw=.5, look_=(.8, 0), tilt=-.14, hands=((.38, 1.12, .16), (-.3, .76, .06))); hearts(.02, 1.95, -.2, t, 4); [(put('soft', T(.34 + s * .11, .07, -.33) @ S(.15, .13, .33), rgb('C9C2B0')), put('soft', T(.34 + s * .11, .025, -.33) @ S(.165, .05, .35), rgb('9A9486')), put('box', T(.34 + s * .11 + .02, .11, -.18) @ RZ(.4) @ S(.05, .04, .06), rgb('E3A67A'))) for s in (1, -1)]; return shot((0, lerp(1.62, .75, k), lerp(2.7, 2.3, k)), (lerp(0, .20, k), lerp(1.36, .02, k), -.4), 38, t, PARTY(t), hh=.2)
def s_sad(t, u, d): club(t); g(T(0, 0, -.4), 1.0, .70, 'hyd', mouth='flat' if u < .35 else 'wobble', eye=1.15, brow=.9, by=4, look_=(.7, .2)); return cam((0, 1.98, lerp(1.7, 1.15, ease(u / d))), (0, 1.82, -.4), 36, t, dict(PARTY(0), sunc=(.40, .40, .56)), hh=.03)
def s_stilt(t, u, d):
    """Titanium. Above the roofs."""
    yard(); y = lerp(.8, 3.6, back(ramp(u, .05, .55), .9)); a = .035 * math.sin(t * 3); g(T(-.10, 0, -1.6) @ RZ(a), t, y, 'stilt', mouth='grit', eye=1.25, brow=-.6, hands=((.54, 1.30 + .1 * math.sin(t * 9), .05), (-.54, 1.30 - .1 * math.sin(t * 9), .05))); pricetag(T(.62, 2.75, -.2) @ S(1.15), '$4,700', u - w('stilt', '$') + L['stilt'].t0 + .3); x = lerp(1.7, -.10 - a * 5, ease(ramp(u, .8, 1.7))); pigeon(T(x, y + 1.52 + .3 * (1 - ramp(u, .8, 1.7)), -1.6) @ S(.9), t); return shot((0, 1.5, 7.6), (0, 2.75, -1.6), 40, t, FRONT, hh=.4)
def ward(): room(rgb('CFE6E2'), rgb('9AB0B4'), -2.4); put('soft', T(-.95, 2.2, -2.3) @ S(.9, .9, .04), WHITE)
def s_end(t, u, d):
    """The doctor has one rolling pin and a plan."""
    ward(); put('soft', T(0, .62, -.55) @ S(2.5, .16, .85), WHITE); [put('box', T(x, .30, -.55) @ S(.06, .6, .6), METAL) for x in (-1.0, 1.0)]; k = ease(ramp(u, .3, d)); Mg = T(.02, .82, -.50) @ RZ(math.pi / 2) @ RY(0); you(Mg @ T(0, -.70, 0) @ S(.78), t, mouth='grin', eye=1.2, brow=.8, look_=(.4, -.6), feet=((.11, -.05, 0), (-.11, -.05, 0)), tilt=-.5)
    person(T(.92, 0, -.05) @ RY(-1.1), t, **{**SURGEON, **dict(hands=((.12, 1.05, .46), (-.16, 1.08, .42)), eye=.9, brow=-.3, nod=.15, mouth='smile')}); 
    M = T(-.18, 1.72, -.10); put('soft', M @ S(.62, .70, .03), WHITE); K.pic('cal', lambda c: (c.set_source_rgb(*RED), c.rectangle(0, 0, 512, 130), c.fill(), ctext(c, 'TUESDAY', 256, 96, 92, WHITE), ctext(c, 'LEGS', 256, 300, 170, INK), ctext(c, '+ 6 FT', 256, 460, 130, RED)), M @ T(0, 0, .018) @ S(.58, .60, 1), 512, 530); return shot((.14, 1.55, 3.4 - .2 * u), (.14, 1.12, -.3), 38, t, HOME, hh=.2)
def s_last(t, u, d):
    """Silent: the first picture again. Now the sign has a second line."""
    fair(); tallsign(.30, 1.74, ('NOBODY', 'OVER THIS', 'SORRY')); 
    M = T(-.42, 0, .0); [put('cyl', M @ T(s * .085, .72, 0) @ S(.055, 1.36, .055), SKIN) for s in (1, -1)]; [put('ball', M @ T(s * .085, y, 0) @ S(.068), SKIN) for s in (1, -1) for y in (.52, .98)]; [(put('soft', M @ T(s * .085, .05, .05) @ S(.11, .08, .24), SLIDE), put('cyl', M @ T(s * .085, .14, 0) @ S(.062, .12, .062), SOCK)) for s in (1, -1)]
    you(M @ T(0, .78, 0) @ S(.78), t, feet=((.10, .60, -.02), (-.10, .60, -.02)), breath=False, mouth='smile' if u < .75 else 'sad', eye=1.0 if u < .75 else 1.2, brow=.2 if u < .75 else 1.0, look_=(.4, .4) if u < .75 else (.9, -.1), yaw=0 if u < .55 else .45, hands=((.34, 1.02, .02), (-.34, 1.02, .02)))
    H_ = person(T(.62, 0, .25) @ S(.80), t, **{**KID, **dict(mouth='grin', eye=.7, look_=(-.8, -.8), yaw=-.5, nod=-.35, hands=((.10, 1.42, .30), (-.30, .76, .06)))}); lolly(T(.62, 1.22, .52)); return shot((0, 1.55, 3.9 - .2 * u), (0, 1.36, 0), 38, t, FRONT, hh=.2)
WIDE.update(s_sign=1.42, s_tip=1.12, s_boots=1.2, s_lift=1.35, s_ex=1.18, s_sneak=1.3, s_seven=1.18, s_hyd=1.22, s_raise=1.1, s_party=1.2, s_guy=1.15, s_end=1.42, s_last=1.35, s_apart=1.05)
o = lambda k: L[k].t0 - .04
run('gg129', [(0, s_sign), (w('you', 'so') - .05, s_boots), (o('you2'), s_lift), (o('ex') - .02, s_ex), (o('ex2'), s_sneak), (o('seven'), s_seven), (o('tip'), s_tip), (o('hyd'), s_hyd), (o('hyd2'), s_heels), (o('door'), s_door), (o('door2'), s_bonk), (o('raise'), s_raise), (o('rais2'), s_apart), (o('party'), s_party), (o('guy'), s_guy), (L['guy'].t1 + .02, s_sad), (o('stilt'), s_stilt), (o('end'), s_end), (L['end'].t1 + .35, s_last)], TOTAL)
if __name__ == '__main__': main('gg129')
