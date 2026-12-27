"""GL01, parts 1 and 2: a nickel; forty-five cents."""
from gl01_base import *
def dotat(t, **k): return kid(dotpos(), t, **{**dict(hands=((.20, .64, .24), (-.20, .64, .24)), hip=.40), **k})
def g_at_dot(t, x=0.0, z=DZ - 1.25, a=0.0, **k): return you(T(x, 0, z) @ RY(a), t, **k)
def palmcoins(M, n=1.0):
    bigpalm(M); [coin(M @ T(x, .062 + .004 * i, z) @ RY(i), q) for i, (x, z, q) in enumerate(((-.07, .02, 0), (.06, -.05, 1), (.08, .08, 1)))]
# ---- 1. a nickel ----
def s_palm(t, u, d):
    street(0, t=t); dotstand(['50¢'], t); dotat(t, look_=(0, .1)); palmcoins(T(.05 - .02 * math.sin(t * 1.4), 1.22 + .01 * math.sin(t * 2), .98) @ RX(-.75) @ RY(math.pi) @ S(.72)); return cam((0, 1.62, .15), (0, 1.14, 1.4), 38, t, SUNB, hh=.5)
def s_fifty(t, u, d): street(0, t=t); dotstand(['50¢'], t); dotat(t, look_=(0, .15), nod=.04, brow=-.1); k = ease(u / d); return cam((.25 - .1 * k, .86, 1.15 + .18 * k), (0, .66, DZ), 36, t, SUNB, hh=.4)
def twokids(M, t, i, **k): return kid(M, t + i, **{**(KIDA if i == 0 else KIDB), **k})
def s_couchwalk(t, u, d):
    street(.8, t=t, mess_=0); x = -1.6; z = lerp(-5.2, .6, u / d * .9 + .1); ph = t * 9; couch(T(x, .34, z) @ RY(math.pi / 2)); [twokids(T(x, 0, z + s * 1.25) @ RY(0 if s < 0 else 0), t, 0 if s > 0 else 1, feet=FEET(ph + s, .12, .06), hands=((.18, .60, -.16 if s > 0 else .20), (-.18, .60, -.16 if s > 0 else .20)), mouth='flat', brow=-.2) for s in (1, -1)]
    you(T(.8, 0, -4.2) @ RY(-.35), t, mouth='wobble', brow=.9, eye=1.1, look_=(-.6, 0), hands=((.30, .80, .1), (-.30, .80, .1))); return cam((4.4, 1.7, -1.4), (-.8, .75, -2.3), 38, t, SUNB, hh=.4)
def s_sungone(t, u, d):
    """The light goes away, and he looks up. What it is, nobody sees yet."""
    k = ease(ramp(u, .15, d * .75)); street(1, t=t, dothouse=False); gregstand(['LEMONADE', '45¢'], t, sizes=[120, 200], cups=0); you(GP, t, mouth='flat' if k < .6 else 'open', brow=.8 * k, eye=1 + .2 * k, look_=(0, -.9 * k), nod=-.34 * k, hands=((.28, .84, .22), (-.28, .84, .22))); return cam((.5, 1.55, -.3), (.05, 1.18, -3.6), 38, t, blend(SUNNY, SHADE, k), hh=.4)
def s_wide(t, u, d):
    street(0, t=t); dotstand(['50¢'], t); dotat(t); g_at_dot(t, 1.0, .6, -.2, hands=((.30, .78, .06), (-.30, .78, .06))); k = ease(u / d); return cam((-9 + 5.0 * k, 4.8 - 2.2 * k, -6.5 + 3.2 * k), (.4, .9, 2.4), 36, t, SUNB, hh=.5, reach=14)
def s_three(t, u, d):
    """Table, pitcher, girl: each one gets there on its word."""
    street(0, t=t); q = [back(ramp(t, A('o3', w) - .08, A('o3', w) + .22)) for w in ('card', 'pitcher', 'dot')]; M = T(0, 0, DZ) @ RY(math.pi)
    if q[0] > 0: Q = M @ T(0, 1.2 * (1 - min(1, q[0])), 0); ctable(Q, .60, 1.35, rgb('F2A8B8')); jar(Q @ T(.40, .60, .10), .4); [cup(Q @ T(-.10 + .11 * i, .60, .12)) for i in range(3)]; dsign(Q @ T(0, .33, .34), ['50¢'], .98, .46)
    if q[1] > 0: pitcher(M @ T(-.36, .60 + .9 * (1 - min(1, q[1])), .02) @ S(max(.01, q[1])))
    if q[2] > 0: kid(T(0, -1.3 * (1 - q[2]), DZ + .58) @ RY(math.pi), t, hands=((.20, .64, .24), (-.20, .64, .24)))
    return cam((-.5, 1.10, .55), (0, .72, DZ), 34, t, SUNB, hh=.4)
def s_nine(t, u, d): street(0, t=t); dotstand(['50¢'], t); dotat(t, eye=.82, brow=-.25, look_=(0, .15)); k = ease(u / d); return cam((0, 1.10, 1.55 + .28 * k), (0, .98, DZ + .5), 32, t, SUNB, hh=.25)
def s_nickel(t, u, d):
    street(0, t=t); dotstand(['50¢'], t); dotat(t, look_=(-.2, .5), nod=-.18); h = .035 * math.sin(t * 9); you(T(-.05, 0, DZ - 1.05) @ RY(.05), t, lean=.14, mouth='open' if math.sin(t * 15) > -.2 else 'smile', brow=.5, hands=((.22, 1.02 + h, .52), (-.24, 1.10 - h, .42)), nod=.15)
    return cam((-3.1, 1.45, 1.55), (-.1, .98, DZ - .45), 36, t, SUNB, hh=.4)
def s_dotsays(key, look_=(0, .35), **k):
    def f(t, u, d): street(0, t=t); dotstand(['50¢'], t); dotat(t, mouth=talk(key, t), nod=-.14, look_=look_, eye=.9, brow=-.1, **k); H = T(.42, 1.15, DZ - 1.0); put('bell', T(.60, 1.02, DZ - 1.02) @ S(.25, .62, .20), ROBE); put('ball2', T(.60, 1.60, DZ - 1.02) @ S(.23), HAIR); return cam((.10, 1.38, .98), (-.10, .93, DZ + .4), 32, t, SUNB, hh=.25)
    f.__name__ = 's_say_' + key; return f
def s_neigh(t, u, d):
    street(0, t=t); dotstand(['50¢'], t); dotat(t, look_=(0, .3)); k = back(ramp(u, .15, .40)); you(T(-.35, 0, DZ - 1.05) @ RY(-.65), t, mouth='grin', brow=.6, by=6, look_=(-.4, 0), hands=((.28, .9, .28), (lerp(-.3, -.62, k), lerp(.8, 1.34, k), .05)), yaw=.5); return cam((1.9, 1.55, .3), (-.35, 1.10, DZ - .6), 38, t, SUNB, hh=.4)
def s_lawnshot(t, u, d):
    """The lawn, as seen from her table. The dog next door is back."""
    street(0, t=t, mess_=16); dog(T(-.2, 0, -4.1) @ RY(.35), t, squat=1.0, eye=.9, brow=.2, look_=(0, .2)); k = ease(u / d); return cam((.4, 1.35, -.3 - .5 * k), (-.35, .55, -4.6), 36, t, SUNNY, hh=.3)
def s_bluff(t, u, d):
    street(0, t=t); dotstand(['50¢'], t); w = A('o6', "she's", 2); q = t > w - .1; dotat(t, eye=.8, look_=(0, .3), nod=-.1); you(T(0, 0, DZ - 1.35), t, mouth='flat', brow=-.3 if t < A('o6', 'bluffing') + .1 else .4, eye=.7 if t < A('o6', 'bluffing') + .1 else 1.0, look_=(0, .5), nod=.16, hands=((.25, .92, .16), (-.25, .92, .16))); return cam((-4.4, 1.2, DZ - .5), (0, .92, DZ - .45), 32, t, SUNB, hh=.3)
def mailman(M, t, **k): H_ = person(M, t, **{**MAIL, **k}); q = M @ T(.30, .72, -.06) if 0 else M @ T(-.30, .74, -.10); put('soft', q @ S(.16, .34, .42), rgb('8A5A34')); put('soft', q @ T(0, .06, .0) @ S(.17, .20, .43), rgb('A06A42')); put('box', M @ along((-.28, .90, -.04), (.17, 1.28, .10), .022), rgb('8A5A34')); return H_
def s_mail(t, u, d):
    """He pays: two coins fall into the jar."""
    street(0, t=t); dotstand(['50¢'], t, coins=.5); w = A('o6', 'fifty'); dotat(t, look_=(.3, .3), nod=-.1, mouth='smile'); k = ease(ramp(u, .0, .7)); ph = u * 9; mailman(T(lerp(2.2, -.10, k), 0, DZ - 1.0) @ RY(lerp(-1.2, .0, ease(ramp(u, .4, .8)))), t, mouth='smile', nod=.12, hands=((.27, .82, .1), (-.10, 1.02, .50) if u > .8 else (-.27, .82, .1)), feet=FEET(ph, .2 * (1 - k)) if k < 1 else ((.11, 0, 0), (-.11, 0, 0)))
    j = (-.40, .60, DZ - .10); [coin(T(j[0], lerp(1.05, .72, clamp((t - w - .12 * i) / .22)), j[2]) @ RX(t * 14 + i)) for i in (0, 1) if w + .12 * i < t < w + .12 * i + .22]; you(T(1.25, 0, DZ - 1.5) @ RY(-.5), t, mouth='flat', brow=.5, look_=(-.7, .2), eye=.9); return cam((-2.5, 1.5, .1), (.15, 1.02, DZ - .4), 36, t, SUNB, hh=.4)
def s_refresh(t, u, d):
    street(0, t=t); q = ramp(u, .1, .45); r = ramp(t, A('m1') - .15, A('m1') + .05); h = lerp3((-.12, 1.10, .34), (-.05, 1.42, .30), ease(q) * (1 - r)); M = T(-.2, 0, DZ - 1.2) @ RY(math.pi + .15); H_ = mailman(M, t, mouth=talk('m1', t, 'wobble' if u > .5 else 'flat', 'open'), brow=.1 + .9 * r, eye=1.0 + .28 * r, sweat=r > .9, nod=-.12 * q * (1 - r), hands=((.27, .82, .08), h), look_=(0, 0)); cup(M @ T(h[0], h[1] + .01, h[2] + .05) @ RX(-.5 * q * (1 - r)), 1, 1.25); return cam((-.35, 1.55, -.35), (-.2, 1.42, DZ - 1.2), 32, t, SUNB, hh=.25)
def s_pour(t, u, d):
    """Behind her back, into the bush. Nobody mentions it."""
    k = ease(ramp(u, .55, .95)); street(.10 * ramp(u, .9, 1.4), t=t); dotstand(['50¢'], t); kid(dotpos() @ RY(1.1), t, hands=((.12, .62, .26), (-.12, .62, .26)), nod=.25, look_=(0, .6)); x = lerp(.2, 1.35, ease(ramp(u, 0, .5))); M = T(x, 0, DZ - .75) @ RY(.05); mailman(M, t, yaw=-.75 * (u > .35), look_=(-.5, 0), mouth='smile', eye=1.05, brow=.6, hands=((.27, .82, .08), (-.12, .92, .42)), feet=FEET(u * 11, .2 * (u < .5), .08 * (u < .5))); cup(M @ T(-.12, .95, .46) @ RX(2.0 * k), 1 - k, 1.3)
    if k > .3: put('cyl', T(x - .12, .68, DZ - .16) @ S(.018, .48, .018), rgb('FFE060'), .3)
    return cam((-1.5, 1.35, .4), (.75, .72, DZ), 34, t, SUNB, hh=.3)
def s_think(t, u, d): street(0, t=t); w = A('o8', 'principle'); q = t > w - .05; you(T(.6, 0, DZ - 2.2) @ RY(math.pi - .1), t, mouth='flat' if not q else 'grit', brow=.4 if not q else -.6, eye=.9 if not q else 1.05, look_=(.5 * math.sin(u * 2.2), -.2) if not q else (0, 0), hands=((.27, .82, .08), (-.27, .82, .08))); k = ease(u / d); return cam((.55, 1.62, -1.15 + .25 * k), (.6, 1.40, DZ - 2.2), 32, t, SUNB, hh=.3)
def s_couchnickel(t, u, d):
    """At home. There are three of them in the couch."""
    room(rgb('F4C98B'), rgb('B9794A'), -1.6); couch(T(0, 0, -.6)); [coin(T(x, .565, z) @ RX(.1), 2) for x, z in ((-.30, -.30), (-.05, -.38), (.42, -.26))]; k = ease(u / d); return cam((.2 - .3 * k, 1.35 - .12 * k, 1.35 - .25 * k), (0, .52, -.5), 34, t, IN, hh=.3)
def s_home(t, u, d):
    """Over the street and into the house; out of the house and over the lawn, with a table."""
    w = A('o8', 'back') - .15; street(.1, t=t); g = t < w; k = ramp(u, 0, w - (t - u)); dotstand(['50¢'], t); dotat(t, look_=(0, .1), nod=-.05)
    if g: you(T(-1.6 * k, 0, lerp(1.0, -6.6, k)) @ RY(math.pi + .2), t, lean=.10, brow=-.5, mouth='grit', **{**fwalk(u * 11)})
    else: q = ramp(t, w, w + 1.5); z = lerp(-6.6, -2.4, q); M = T(-1.6 + .9 * q, 0, z) @ RY(.15); you(M, t, brow=-.6, mouth='grit', hands=((.34, 1.62, .06), (-.34, 1.62, .06)), feet=FEET(u * 13, .2, .1)); put('soft', M @ T(0, 1.72, .06) @ S(1.7, .05, .62), rgb('8FA8C8')); [put('cyl', M @ along((x * .7, 1.74, .06 + a), (x * .7, 2.2, .06 + a * .5), .018), METAL) for x in (1, -1) for a in (.2, -.2)]
    return cam((1.0, 2.2, 5.6), (-.6, 1.0, -3.6), 34, t, SUNB if 0 else SUNNY, hh=.4)
# ---- 2. forty-five cents ----
def gsmile(t, **k): return you(GP, t, **{**dict(mouth='grin', brow=.4, by=6, hands=((.30, .86, .26), (-.30, .86, .26))), **k})
def s_open(t, u, d):
    street(.1, t=t); gregstand(['45¢'], t, sizes=[250]); q = back(ramp(u, .1, .4)); gsmile(t, hands=((.30, .86, .26), (-.36, 1.28, .20))); thumb(GP, (-.36, 1.28, .20), side=-1); k = ease(u / d); return cam((.9 - .5 * k, 1.45, .7 - .5 * k), (0, .95, GZ), 34, t, SUNNY, hh=.4)
def s_plan(t, u, d): put('box', T(0, -.05, 0) @ S(20, .1, 20), WOOD); paper(T(0, .02, 0) @ RX(-math.pi / 2) @ RZ(.04), 'plan', card(['BUSINESS PLAN', '45¢'], CREAM, INK, [70, 260], 600, 460, [INK, RED]), 1.35, 1.03, 600); put('ball2', T(.75, .05, .32) @ S(.10, .08, .12), SKIN); put('cyl', T(.98, .10, .55) @ RY(-.8) @ RX(math.pi / 2) @ S(.085, .6, .085), ROBE); return cam((0, 1.75 - .15 * u, .62), (0, 0, .03), 36, t, IN, hh=.4)
def crowd_g(t, n=14, face=math.pi, seed=0, x0=-3.3, **k): [folk(i + seed, T(x0 + .52 * i, 0, GZ + 1.35 + .55 * (i % 3)) @ RY(face + .3 * math.sin(i * 2.1)), t, **{**dict(mouth='smile' if i % 2 else 'open'), **k}) for i in range(n)]
def choir(t, x, z, a=0.0, sing=True): 
    for i in range(7): o = sing and math.sin(t * 7 + i * .4) > -.2; person(T(x + .46 * (i - 3), 0, z + .10 * abs(i - 3)) @ RY(a), t + i, **{**CROWD[(i * 2 + 1) % 9], 'top': '8A2F6A', 'legs': '8A2F6A', 'coat': True, 'skirt': False}, mouth='yell' if o else 'flat', by=8, brow=.5, hands=((.15, 1.05, .28), (-.15, 1.05, .28)), nod=-.1); put('soft', T(x + .46 * (i - 3), 1.06, z + .10 * abs(i - 3)) @ RY(a) @ T(0, 0, .32) @ RX(-.5) @ S(.26, .02, .20), INK)
def s_works(t, u, d):
    street(.15, t=t); gregstand(['45¢'], t, sizes=[250]); gsmile(t, mouth='grin', eye=1.1); crowd_g(t); k = ease(u / d); return cam((-3.6 + 1.2 * k, 3.6, 2.9), (0, .8, GZ + .2), 36, t, SUNNY, hh=.4, reach=12)
HEND = [dict(skin='F2C6A0', hair='C98A3A', top='4FA8D8', legs='E8DCC0', style='short', stache=True), dict(skin='F2C6A0', hair='C98A3A', top='4FA8D8', legs='E8DCC0', style='long')]
def s_hend(t, u, d):
    street(.15, t=t); [person(T(x, 0, GZ + 1.8) @ RY(.05), t + i, **HEND[i], mouth='smile', brow=.4, hands=((.25, .8, .1), (-.10, 1.12, .30))) for i, x in enumerate((-.62, .62))]; [cup(T(x - .10, 1.14, GZ + 2.13)) for x in (-.62, .62)]; twokids(T(0, 0, GZ + 1.95), t, 0, top='4FA8D8', over='E8DCC0', hair='C98A3A', mouth='smile', hands=((.2, .46, .06), (-.08, .66, .24))); cup(T(-.08, .68, GZ + 2.22)); return cam((.2, 1.35, 2.3), (0, 1.02, GZ + 1.8), 34, t, SUNNY, hh=.3)
def s_choir(t, u, d): street(.15, t=t); choir(t, 0, GZ + 1.6); return cam((.6, 1.5, 3.0), (0, 1.12, GZ + 1.6), 36, t, SUNNY, hh=.3)
DEAL = dict(skin='EBC09A', hair='5A4030', top='B8D05A', legs='6A5A48', style='bald', stache=True, wide=1.1)
def s_deal(t, u, d):
    street(.15, t=t); w = A('a2', 'loves'); q = t > w; gregstand(None, t); gsmile(t); M = T(.15, 0, GZ + 1.35) @ RY(-.05); H_ = person(M, t, **DEAL, mouth='sad' if not q else 'grin', brow=-.5 if not q else .5, eye=.8 if not q else 1.1, hands=((.27, .82, .08), (-.16, 1.18, .30)), look_=(0, .5) if not q else (0, 0)); cup(M @ T(-.16, 1.20, .34)); return cam((.35, 1.55, .95), (.1, 1.36, GZ + 1.3), 32, t, SUNNY, hh=.3)
def receipt(c): c.set_source_rgb(1, 1, 1); c.paint(); ctext(c, '1 CUP', 256, 90, 76, INK); [(c.select_font_face(FONT), c.set_font_size(50), c.set_source_rgb(*INK), c.move_to(40, y), c.show_text(a), c.move_to(340, y), c.show_text(b)) for y, a, b in ((180, 'LEMONS', '$0.92'), (250, 'SUGAR', '$0.11'), (320, 'CUP', '$0.07'))]; c.set_line_width(6); c.move_to(40, 350); c.line_to(472, 350); c.stroke()
def s_receipt(t, u, d):
    put('box', T(0, -.05, 0) @ S(20, .1, 20), rgb('8FA8C8')); q = T(-.15, .02, 0) @ RX(-math.pi / 2) @ RZ(.05); paper(q, 'rec', receipt, .80, 1.10, 512); a, b = A('a3', 'dollar') - .05, A('a3', 'forty') if 0 else A('a3', 'sell') - .05
    if t > a: K.pic('r110', lambda c: ctext(c, 'COSTS  $1.10', 256, 60, 72, RED), q @ T(0, -.34, .004) @ S(.76 * back(ramp(t, a, a + .2)), .14, 1), 512, 96)
    if t > b: K.pic('r45', lambda c: ctext(c, 'SELLS  $0.45', 256, 60, 72, rgb('2E8B57')), q @ T(0, -.47, .004) @ S(.76 * back(ramp(t, b, b + .2)), .14, 1), 512, 96)
    [lemon(T(x, .09, z) @ RY(x * 9), 1.5) for x, z in ((.62, -.35), (.85, .05), (.66, .42), (-.98, -.3))]; cup(T(-.95, 0, .35), 1, 1.8); return cam((.0, 1.72, .72), (0, 0, .02), 36, t, IN, hh=.4)
def s_calc(t, u, d):
    """A pocket calculator has feelings."""
    put('box', T(0, -.05, 0) @ S(20, .1, 20), rgb('8FA8C8')); M = T(0, .52, 0) @ RX(-.32) @ RZ(.03 * math.sin(t * 26)); put('soft', M @ S(.72, 1.0, .12), rgb('4A4E62')); put('soft', M @ T(0, .27, .055) @ S(.60, .30, .03), rgb('BFE0A8'))
    def f(c): c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*INK); [(c.set_line_width(20), c.move_to(256 + s * 120 - 40, 100), c.curve_to(256 + s * 120 - 20, 140, 256 + s * 120 + 20, 140, 256 + s * 120 + 40, 100), c.stroke()) for s in (1, -1)]; c.move_to(190, 215); c.curve_to(220, 170, 292, 170, 322, 215); c.stroke()
    K.pic('calcf', f, M @ T(0, .27, .074) @ S(.56, .28, 1), 512, 256); [put('soft', M @ T(-.21 + .14 * i, .02 - .14 * j, .062) @ S(.11, .10, .04), RED if (i, j) == (3, 3) else rgb('E6E8F0')) for i in range(4) for j in range(4)]
    for s in (1, -1): [put('ball', M @ T(s * (.14 + .02 * i), .20 - .55 * ((u * 1.3 + i * .33 + (s > 0) * .15) % 1), .10) @ S(.024, .034, .02), rgb('7FD6FF'), .3) for i in range(3)]
    [put('cyl20', T(s * .3, .004, .25) @ S(.22, .006, .12), rgb('9FD6F6')) for s in (1, -1)]; return cam((.0, 1.05, 2.0 - .12 * u), (0, .52, 0), 34, t, IN, hh=.3)
def s_afford(t, u, d):
    street(.2, t=t); gregstand(None, t); w = A('a4', 'dollar') - .1; q = ease(ramp(t, w, w + .4)); M = T(-.1, 0, GZ - .62); H_ = you(M, t, mouth='smile' if q < .5 else 'sad', brow=.8, eye=1.05, look_=(0, .6), nod=.2, hands=((.16, lerp(1.12, .92, q), .34), (-.22, .98, .30))); cup(M @ T(.16, lerp(1.14, .94, q) , .40), 1, 1.3); shine(H_) if q < .5 else None
    if q > .1: [coin(M @ T(-.22 + dx, 1.045, .30 + dz) @ RY(i), i) for i, (dx, dz) in enumerate(((-.03, .02), (.03, .03), (.01, -.03)))]
    return cam((.1, 1.62, -1.55), (-.08, 1.18, GZ - .5), 34, t, SUNNY, hh=.3)
def s_400(t, u, d):
    """Cups on their heads, piles of them, and a board that counts."""
    street(.25, t=t); gregstand(['45¢'], t, sizes=[250], cups=0); gsmile(t, mouth='grin' if t > A('a5', 'winning') - .1 else 'flat', eye=1.15, sweat=True, brow=.5, hands=((.38, 1.70, .05), (-.38, 1.70, .05)) if t > A('a5', 'winning') - .1 else ((.30, .86, .26), (-.30, .86, .26)))
    r = np.random.default_rng(3); [cup(T(x, .0, z) @ (RX(math.pi / 2) if i % 3 else T()) @ RZ(i), 0) for i, (x, z) in enumerate(zip(r.uniform(-3, 3, 60), r.uniform(GZ + .7, -1.9, 60)))]; a, b = A('a5', 'four') - .05, A('a5', 'lost') - .05; B = T(1.62, 1.35, GZ - .3) @ RY(-.25); put('box', B @ T(0, -.7, -.06) @ S(.08, 1.4, .06), WOOD_D); txt = ['SOLD: 0', 'LOST: $0'] if t < a else ['SOLD: 400', 'LOST: $0'] if t < b else ['SOLD: 400', 'LOST: $260']; plate(B, 'brd', txt, 1.35, .95, INK, col=rgb('2E6B4A'), ink=WHITE, sizes=[150, 150], inks=[WHITE, WHITE if t < b else rgb('FFB0A0')])
    folk(4, T(-1.7, 0, GZ + 1.3) @ RY(2.6), t, mouth='smile', hands=((.27, .82, .08), (-.1, 1.2, .3))); folk(7, T(-2.4, 0, GZ + .7) @ RY(1.9), t, mouth='smile'); return cam((.75, 1.75, 1.6 - .2 * u), (.55, 1.05, GZ - .1), 36, t, SUNNY, hh=.4)
def s_across(t, u, d):
    """Over his shoulder: nobody there but her."""
    street(.15, t=t); dotstand(['50¢'], t); dotat(t, look_=(0, .0), eye=.8, tilt=.10); M = T(.55, 0, -1.6); you(M, 1.0, look_=(0, 0)); k = ease(u / d); return cam((-.35, 1.62, -3.3 + .5 * k), (.0, 1.0, DZ), 32, t, SUNB, hh=.3)
def s_watch(t, u, d): street(.15, t=t); dotstand(['50¢'], t); a = .22 * ease(ramp(t, A('a6', 'dog') - .3, A('a6', 'dog') + .2)); dotat(t, look_=(0, .0), eye=.75, tilt=a, hands=((.10, .80, .22), (-.18, .64, .24))); k = ease(u / d); return cam((0, 1.12, .55 + .35 * k), (0, .92, DZ + .5), 30, t, SUNB, hh=.2)
def marker(M, col=PURP): put('cyl', M @ T(0, .0, 0) @ S(.022, .20, .022), col); put('cyl', M @ T(0, .125, 0) @ S(.018, .05, .018), mix(col, INK, .4)); put('cone', M @ T(0, .165, 0) @ S(.013, .04, .013), INK)
def s_marker(t, u, d): street(.15, t=t); dotstand(['50¢'], t); k = back(ramp(t, A('a7', 'takes') - .05, A('a7', 'takes') + .25)); y = lerp(.62, 1.02, k); dotat(t, eye=.7, brow=-.35, look_=(0, .0), hands=((.20, .64, .24), (-.17, y, .22))); marker(dotpos() @ T(-.17, y + .07, .24) @ RZ(.15)); return cam((0, 1.05, 1.35), (0, .95, DZ + .5), 30, t, SUNB, hh=.2)
def s_forty_(t, u, d): street(.15, t=t); gregstand(None, t); gsmile(t, mouth='smile', brow=-.3, eye=.62, look_=(0, 0), hands=((.20, .98, .24), (-.20, .98, .24)), nod=.05); return cam((.2, 1.6, -1.5), (0, 1.36, GZ - .6), 32, t, SUNNY, hh=.3)
def flipsign(t, t0, a, b, M, dot=True, **k):
    q = ramp(t, t0, t0 + .34); s = a if q < .5 else b; an = math.pi * q if q < .5 else math.pi * (q - 1); f = dsign if dot else gsign; f(M @ RX(an), s, **k)
def s_dollar(t, u, d):
    street(.15, t=t); w = A('a8', 'up') + .05; w2 = A('a8', 'dollar') - .12; M = dotstand(None, t); H = M @ T(0, .33, .34); flipsign(t, w2, ['50¢'], ['$1.00'], H, w=.98, h=.46); dotat(t, eye=.75, look_=(0, .1), brow=-.2, hands=((.20, .64, .24), (-.17, .84, .22))); marker(dotpos() @ T(-.17, .91, .24)); k = ease(u / d); return cam((.3, .95, .95 + .25 * k), (0, .64, DZ), 34, t, SUNB, hh=.3)
def s_turn(t, u, d):
    """The whole line turns round, one after the other, and goes."""
    street(.2, t=t); gregstand(['45¢'], t, sizes=[250]); gsmile(t, mouth='wobble' if u > 1.2 else 'smile', brow=.7, eye=1.1); w = A('a9', 'around') - .35
    for i in range(9): q = ease(ramp(t, w + .07 * i, w + .07 * i + .3)); go = max(0, t - w - .07 * i - .35); folk(i, T(-1.9 + .48 * i, 0, GZ + 1.45 + .5 * (i % 2) + 1.7 * go) @ RY(math.pi * (1 - q)), t, mouth='flat', brow=.3, **(fwalk(go * 10 + i) if go > 0 else {}))
    return cam((2.6, 1.9, 1.5), (-.1, .95, GZ + .5), 38, t, SUNNY, hh=.4, reach=12)
def s_wrong(t, u, d): street(.2, t=t); gregstand(None, t); w = A('a9', 'wrong') - .1; k = ease(ramp(t, w, w + .3)); you(GP, t, mouth='flat', brow=.6 - .9 * k, eye=.95, look_=(0, .7), nod=.22, tilt=.10 * k, hands=((.10, 1.12, .34), (-.24, .9, .28))); cup(GP @ T(.10, 1.14, .40), 1, 1.3); return cam((.1, 1.58, -1.45), (0, 1.26, GZ - .5), 32, t, SUNNY, hh=.3)
P_UP = lambda: [(A('a10', 'five', 1), 'YOU', '95¢') if 0 else (A('a10', 'ninety'), 'YOU', '95¢'), (A('a10', 'five', 2), 'DOT', '$5'), (A('a10', 'four'), 'YOU', '$4.95')]
def s_up_g(t, u, d):
    street(.25, t=t); w = A('a10', 'ninety'); M = gregstand(None, t); flipsign(t, w - .1, ['45¢'], ['95¢'], M @ T(0, .44, .36), False, w=1.15, h=.52); gsmile(t, mouth='grit', brow=-.4); return cam((-.6, 1.25, .2), (0, .82, GZ), 34, t, SUNNY, hh=.3)
def s_up_d(t, u, d):
    street(.25, t=t); w = A('a10', 'five', 2); M = dotstand(None, t); flipsign(t, w - .1, ['$1.00'], ['$5.00'], M @ T(0, .33, .34), w=.98, h=.46); dotat(t, eye=.7, look_=(0, 0)); [folk(i + 2, T((-1.3, 1.2, 1.8)[i], 0, DZ - 1.0 - .3 * i) @ RY((.6, -.6, -.7)[i]), t, mouth='smile') for i in range(3)]; return cam((.4, 1.1, .3), (0, .74, DZ), 34, t, SUNB, hh=.3)
def s_up_g2(t, u, d):
    street(.25, t=t); w = A('a10', 'four'); M = gregstand(None, t); flipsign(t, w - .1, ['95¢'], ['$4.95'], M @ T(0, .44, .36), False, w=1.15, h=.52); gsmile(t, mouth='grin', brow=-.5, sweat=True, eye=1.1); return cam((.6, 1.25, .1), (0, .82, GZ), 34, t, SUNNY, hh=.3)
def s_rope(t, u, d): street(.25, t=t); dotstand(['$5.00'], t); k = back(ramp(u, .1, .45)); rope(T(0, 1.4 * (1 - min(1, k)), DZ - .95) @ S(1, 1, 1), 1.5); dotat(t, eye=.6, look_=(0, .0), brow=-.2); turtle(T(-1.35, 0, DZ - 1.3) @ RY(.8), t, mouth='open', brow=.5, hands=((.12, 1.2, .24), (-.12, 1.2, .24))); return cam((.6, 1.15, .1), (-.1, .80, DZ), 36, t, SUNB, hh=.3)
def s_belt(t, u, d):
    w = A('a11', 'belt') - .1; street(.25, t=t); gregstand(['$4.95'], t, ropes=t > w); q = t > A('a11', "it's") - .1; you(GP, t, mouth='smile' if not q else 'flat', brow=.6, eye=1.0, look_=(0, .5) if q else (0, 0), hands=((.13, .92, .24), (-.13, .92, .24)), nod=.12 * q); return cam((-.5, 1.35, .75 - .1 * u), (0, .85, GZ), 34, t, SUNNY, hh=.3)
def s_gallery(t, u, d):
    """They hold it, they take pictures of it. On plinths."""
    street(.45, t=t); dotstand(['$40'], t, ropes=True); dotat(t, eye=.6, look_=(.2, 0)); k = ease(u / d)
    for i, x in enumerate((-2.5, 2.4, -3.6)): put('soft', T(x, .5, DZ - .6 - .5 * (i == 2)) @ S(.42, 1.0, .42), WHITE); cup(T(x, 1.0, DZ - .6 - .5 * (i == 2)), 1, 1.5)
    [folk(i, T(x, 0, z) @ RY(a), t, mouth='flat' if i % 2 else 'open', brow=.6, by=6, look_=(0, .5), hands=((.12, 1.18, .30), (-.12, 1.18, .30))) for i, (x, z, a) in enumerate(((-1.7, DZ - 1.7, -.7), (3.1, DZ - 1.5, .1 - .6), (1.5, DZ - 1.9, .7), (-3.0, DZ - 2.2, -.3), (.4, DZ - 2.2, 0)))]; [cup(T(x, 1.20, z + .32), 1) for x, z in ((1.68, DZ - 1.85), (.4, DZ - 2.2))]; return cam((-3.4 + 1.6 * k, 1.9, -1.9), (.1, .95, DZ - .6), 38, t, SUNB, hh=.3, reach=12)
def s_photo(t, u, d):
    street(.45, t=t); put('soft', T(0, .5, DZ - 1.0) @ S(.42, 1.0, .42), WHITE); cup(T(0, 1.0, DZ - 1.0), 1, 1.6); fl = max(0, math.sin(u * 7.5)) ** 14
    for i, (x, a) in enumerate(((-.85, .75), (.85, -.75), (-.35, .3), (.45, -.3))): M = T(x, 0, DZ - 1.75 - .25 * (i > 1)) @ RY(a); folk(i + 4, M, t, mouth='smile', eye=.8, look_=(0, .3), hands=((.10, 1.36, .34), (-.10, 1.36, .34))); put('soft', M @ T(0, 1.42, .40) @ S(.24, .14, .03), INK); put('ball', M @ T(.08, 1.45, .36) @ S(.03 + .10 * fl * (i == int(u * 1.2) % 4)), WHITE, 1)
    return cam((.5, 1.5, DZ + 1.4), (0, 1.12, DZ - 1.6), 36, t, SUNB, hh=.3)
def s_brave(t, u, d):
    street(.45, t=t); M = T(0, 0, DZ - 1.6) @ RY(math.pi); w = A('a12', 'brave'); turtle(M, t, mouth='open' if A('a12', 'says') - .1 < t < w + .5 and math.sin(t * 14) > -.2 else 'flat', brow=.6, by=8, eye=.62 if t < w else .3, nod=-.12, hands=((.30, 1.12, .24), (-.14, 1.20, .30))); cup(M @ T(-.14, 1.22, .35), 1, 1.2); palm(M, (.30, 1.12, .24)); return cam((.3, 1.6, -.45), (0, 1.38, DZ - 1.6), 32, t, SUNB, hh=.2)
def s_wet(t, u, d):
    """He turns to the other cup. He looks at it. He looks at Greg."""
    street(.45, t=t); gregstand(['$39.95'], t, ropes=True); w = A('a13', 'wet'); you(GP, t, mouth='smile' if t < w + .1 else 'sad', brow=.8, eye=1.1, look_=(.5, 0), yaw=.3, hands=((.20, 1.0, .24), (-.20, 1.0, .24))); M = T(.95, 0, GZ + .75) @ RY(math.pi + .75); turtle(M, t, mouth='open' if A('a13', 'says') - .05 < t < A('a13', 'yours', end=True) and math.sin(t * 14) > 0 or w - .02 < t < w + .3 else 'flat', brow=.0, eye=.6, look_=(0, .6) if t < w - .2 else (0, 0), nod=.2 if t < w - .2 else 0, hands=((.24, .85, .1), (-.10, 1.12, .32))); cup(M @ T(-.10, 1.14, .37), 1, 1.2); return cam((-1.3, 1.65, .0), (.40, 1.22, GZ + .1), 34, t, SUNNY, hh=.25)
SA = [(0, s_palm), (A('o1', 'the') - .10, s_fifty), (A('o2') - .10, s_couchwalk), (A('o2', 'and') - .08, s_sungone), (A('o3') - .12, s_wide), (A('o3', "there's") - .15, s_three), (A('o3', 'dot', 2) - .10, s_nine), (A('o4') - .08, s_nickel), (A('d1') - .10, s_dotsays('d1')), (A('o5') - .08, s_neigh), (A('d2') - .10, s_dotsays('d2')), (A('d2', "i've") - .06, s_lawnshot), (A('o6') - .10, s_bluff), (A('o6', "she's", 3) - .10, s_mail), (A('m1') - .62, s_refresh), (A('o7') - .15, s_pour), (A('o8') - .25, s_couchnickel), (A('o8', 'but') - .10, s_think), (A('o8', 'so') - .20, s_home),
      (A('a1') - .30, s_open), (A('a1', "that's") - .06, s_plan), (A('a2') - .10, s_works), (A('a2', 'hendersons') - .15, s_hend), (A('a2', 'whole') - .15, s_choir), (A('a2', 'man') - .15, s_deal), (A('a3') - .10, s_receipt), (A('a3', 'you', 2) - .10, s_calc), (A('a4') - .10, s_afford), (A('a5') - .10, s_400), (A('a6') - .18, s_across), (A('a6', "she's") - .08, s_watch), (A('a7') - .08, s_marker), (A('a8') - .10, s_forty_), (A('a8', "she's", 2) - .12, s_dollar), (A('a9') - .06, s_turn), (A('a9', 'because') - .08, s_wrong),
      (A('a10') - .10, s_up_g), (A('a10', 'she') - .10, s_up_d), (A('a10', 'you', 2) - .10, s_up_g2), (A('a10', 'she', 2) - .12, s_rope), (A('a11') - .08, s_belt), (A('a12') - .12, s_gallery), (A('a12', 'take') - .30, s_photo), (A('a12', 'man') - .15, s_brave), (A('a13') - .12, s_wet)]
