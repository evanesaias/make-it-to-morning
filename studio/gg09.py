"""GG09, Unexpected Item: he wants one banana, leans on the self-checkout, and it scans him. Told over the store loudspeaker. python3 gg09.py sheet"""
import gg_base as GB
from gg_freeze import *
import script_gg09 as SC
HOLD = dict(un=.10, att=.12, rem=.16, she=.55, scan=.40, check=.10, clear=.10, sale=1.05, down=.05, coup=.22, sold=1.75, back=.10, broke=.30, come=.25, bin=.50, want=.45, hard=.95, kyle=.55, oh=.40, end=1.15)
GAP = dict(un=.08, she=.15, scan=.30, back=.12, bin=.10, want=.35, help=.06, hard=.45, kyle=.12, oh=.10, end=.30)
PLAN = [(k, GAP.get(k, .03), HOLD.get(k, .04)) for k, _, _ in SC.LINES]; L, TOTAL = timeline('gg09', PLAN, .03); TOTAL = round(TOTAL * 30) / 30
def w(key, word, n=0): return [a for q, a, _ in L[key].words if word in q.lower()][n]
CH += caption_chunks(L); HOT |= {'SHOPPERS.', 'DUMBA**', 'FOUR.', 'YOU.', 'GREG?', 'SH*T.', 'FAMILY!', 'GLADYS.', 'BACK.', 'THAT.', 'BOX.', 'STUPID.', 'BANANA.', 'F*CKING', 'HIM.'}
VC = dict(machine='6FC8FF', gladys='FF9AC8', stock='FF8A3A', greg='8FF0C8', gregpa='8FF0C8')
class Voice(dict):
    def get(s, q, d=None): o = next((o for o in reversed(L.values()) if o.t0 - .04 <= TN[0]), None); c = VC.get(o.who) if o else None; return rgb(c) if c else d
GB.COL = Voice()
def talk(keys, t, r=17): return .9 * max(0, math.sin(t * r)) + .15 if any(a <= t <= b for k in keys.split() for _, a, b in L[k].words) else 0.0
def mo(key, t, shut='flat', big='open'): return big if talk(key, t) > .4 else shut
STO = dict(sun=(.25, .75, .85), sunc=(.46, .44, .42), ambs=(.68, .68, .70), ambg=(.50, .48, .50), fogd=0); OFFI = dict(sun=(.35, .65, .85), sunc=(.46, .42, .34), ambs=(.58, .56, .62), ambg=(.42, .38, .44), fogd=0); HOME = dict(sun=(-.35, .60, .85), sunc=(.48, .36, .28), ambs=(.56, .50, .54), ambg=(.42, .36, .38), fogd=0)
# ---------- places ----------
def store(z=-2.8, w=9, four=True):
    room(rgb('CFE6E2'), rgb('E4DFD2'), z, w=w); goods(-3.2, 3.2, z + .40, rows=4, seed=3); [put('box', T(x, 3.75, z + 1.6) @ S(1.3, .05, .30), WHITE, .9) for x in (-1.0, 1.0)]
    if four: sign4(T(.62, 2.62, z + 1.0))
def sign4(M): put('soft', M @ S(.52, .52, .06), rgb('D8362F')); K.pic('s4', lambda c: ctext(c, '4', 128, 200, 220, WHITE), M @ T(0, 0, .035) @ S(.44, .44, 1), 256, 256); [put('cyl', M @ T(s * .18, .55, 0) @ S(.008, .65, .008), METAL) for s in (1, -1)]
SC_ = T(0, 0, 0)
def tape(M, key, lines, w=.6, h=.34, bg='FFD23F', ink=INK, big=None):
    put('soft', M @ S(w + .04, h + .04, .02), WHITE)
    def d(c): c.set_source_rgb(*rgb(bg)); c.paint(); n = len(lines); hh = 512 * h / w; [ctext(c, s, 256, hh * (i + .5) / n + min(hh / n * .86, 740 / max(3, len(s))) * .35, min(hh / n * .86, 740 / max(3, len(s))), ink if i == 0 else RED) for i, s in enumerate(lines)]
    K.pic(('tape', key), d, M @ T(0, 0, .013) @ S(w, h, 1), 512, int(512 * h / w), .3)
def lean_(t, x=.10, z=-.70, **k):
    """Greg behind the checkout, his left elbow on the scale."""
    return you(T(x, 0, z), t, **{**dict(lean=.10, tilt=-.10, hands=((.34, 1.04, .52), (-.16, 1.10, .50)), mouth='flat'), **k})
def booth():
    """Kyle's office: a window to the store, a microphone, a coffee, a clipboard."""
    room(rgb('8A93B8'), rgb('4A4E62'), -2.2); put('box', T(.0, 2.15, -2.12) @ S(2.1, 1.25, .05), INK); put('box', T(0, 2.15, -2.09) @ S(1.98, 1.13, .04), rgb('CFE6E2'), .5); [put('soft', T(-.8 + .32 * i, 1.74 + .10 * (i % 2), -2.06) @ S(.26, .22 + .2 * (i % 2), .01), rgb(('EE3B3B', 'FFC533', '4F9BE8', '6BC84F')[i % 4]), .3) for i in range(6)]
    put('soft', T(0, .74, -.45) @ S(1.9, .07, .62), WOOD)
    tape(T(-.62, 2.98, -2.05), 'eom', ('EMPLOYEE OF', 'THE MONTH: NOBODY'), .95, .30, 'FBF7EE')
def mic(M, h=.40): put('cyl20', M @ T(0, .02, 0) @ S(.10, .04, .10), INK); put('cyl', M @ T(0, h / 2, 0) @ S(.013, h, .013), METAL); put('ball2', M @ T(0, h + .04, 0) @ S(.062, .075, .062), rgb('5A6072')); put('cyl20', M @ T(0, h - .02, 0) @ S(.045, .04, .045), RED)
def kyle(M, t, **k): H_ = person(M, t, **{**KYLE, **dict(brow=-.1, eye=.55, mouth='flat'), **k}); vestcap(H_); nametag(M, 'KYLE', y=1.12 + (k.get('hip', .8) - .8)); return H_
def kbooth(t, key, **k): booth(); H_ = kyle(T(0, 0, -1.0), t, **{**dict(hands=((.34, .82, .34), (-.10, 1.16, .30)), mouth=mo(key, t)), **k}); mic(T(-.13, .78, -.50), .42); mug(T(.52, .83, -.42) @ S(1.2)); return H_
def shoppers(t, n=6, seed=0, **k): return [(CROWD[(i + seed) % len(CROWD)]) for i in range(n)]
def laser(p, t, w=.42): y = .5 + .5 * math.sin(t * 13); put('box', T(p[0], p[1] + (y - .5) * .42, p[2]) @ S(w, .014, .010), rgb('FF2A2A'), 1.0)
# ---------- shots ----------
def s_un(t, u, d): store(); checkout(SC_, 'flat', ('HELLO',), '1F5FBF', talk('un', t)); lean_(t, brow=.3, mouth='smile', look_=(-.6, .1), eye=.95, yaw=-.15); banana(T(-.10, 1.14, -.08) @ RZ(.1), 1.35); return shot((-.10, 1.72, 3.05 - .12 * u), (-.10, 1.22, -.3), 36, t, STO, hh=.3)
def s_un2(t, u, d): store(four=False); checkout(SC_, 'wide' if u < .25 else 'angry', ('UNEXPECTED', 'ITEM'), 'C8283A', talk('un', t)); lean_(t, brow=.8, eye=1.15, look_=(-.8, 0), yaw=-.3); banana(T(-.10, 1.14, -.08), 1.35); return shot((-.42, 1.66, punch(u, 2.0, 1.55)), (-.42, 1.36, -.1), 36, t, dict(STO, ambs=(.80, .56, .56)), .008, hh=.1)
def s_kyle1(t, u, d): kbooth(t, 'att', hands=((.34, .82, .34), (-.10, 1.12, .32))); return shot((0, 1.66, 1.75 - .12 * u), (0, 1.32, -.9), 34, t, OFFI, hh=.2)
def cctv(t, lines):
    q = .5 + .5 * math.sin(t * 6); return lines
def s_dumb(t, u, d):
    """The security camera, with an arrow."""
    store(four=False); checkout(SC_, 'angry', ('UNEXPECTED', 'ITEM'), 'C8283A'); lean_(t, mouth='smile', brow=.4, look_=(0, -.4), eye=.8); banana(T(-.10, 1.14, -.08), 1.35)
    k = .05 * abs(math.sin(t * 8)); A_ = T(.10, 2.05 + k, -.35) @ RX(-.55); put('cone', A_ @ T(0, .02, 0) @ RX(math.pi) @ S(.16, .22, .05), RED, .7); put('box', A_ @ T(0, .24, 0) @ S(.11, .24, .05), RED, .7); tape(A_ @ T(0, .52, 0), 'da', ('DUMBA**',), .86, .26, 'EE3B3B', WHITE); return shot((.45, 3.0, 2.6), (.0, 1.55, -.3), 42, t, dict(STO, sunc=(.25, .30, .30), ambs=(.52, .66, .62), ambg=(.38, .48, .46)), hh=0)
def s_rem(t, u, d): rays('8A1A2A', 'EE3B3B', t, y=1.4); checkout(T(.47, 0, -.3), 'angry', ('REMOVE THE', 'F*CKING ITEM'), 'C8283A', talk('rem', t, 21)); return shot((0, 1.52, punch(u, 2.2, 1.35)), (0, 1.32, -.3), 34, t, RAY, .02, hh=0)
def s_off(t, u, d): store(); checkout(SC_, 'angry', ('REMOVE', 'ITEM'), 'C8283A', look_=.6); k = ease(ramp(u, .02, .30)); lean_(t, brow=.8, mouth='grin' if k > .8 else 'flat', eye=1.05, look_=(-.7, 0), yaw=-.25, hands=((.34, 1.04, .52), (-.18, 1.10 + .42 * k, .50 - .1 * k))); banana(T(-.10, 1.14 + .44 * k, -.10) @ RZ(.4 * k), 1.35); return shot((-.12, 1.70, 2.6), (-.12, 1.32, -.4), 38, t, STO, hh=.2)
def s_sir(t, u, d): kbooth(t, 'she', eye=.42, brow=-.25, nod=.05); return shot((0, 1.64, punch(u, 1.3, .98) - .05 * u), (0, 1.40, -.95), 34, t, OFFI, hh=.08)
def s_real(t, u, d):
    """He looks at the banana. At his elbow. At us."""
    store(); a = u / d; checkout(SC_, 'smug', ('YES.', 'YOU.'), '1F5FBF', look_=.8); lean_(1.0, x=.02, brow=.2 if a < .33 else .6 if a < .62 else 1.1, eye=1.0 if a < .62 else 1.27, look_=(-.7, .8) if a < .33 else (.8, .8) if a < .62 else (0, 0), mouth='flat', breath=False, tilt=-.10 if a < .62 else 0); banana(T(-.18, 1.14, -.10), 1.35); return shot((.02, 1.66, 1.65 - .1 * u), (.0, 1.38, -.6), 36, t, STO, hh=.05)
def barcode(c):
    c.set_source_rgb(1, 1, 1); c.paint(); c.set_source_rgb(*INK); x = 22; r = np.random.default_rng(2)
    while x < 230: q = int(r.integers(4, 15)); c.rectangle(x, 14, q, 96); c.fill(); x += q + int(r.integers(5, 13))
def s_scan(t, u, d): store(four=False); H_ = lean_(1.0, x=0, tilt=0, eye=1.27, brow=1.0, mouth='grit', breath=False, look_=(0, .7 * math.sin(t * 13))); laser((0, 1.62, -.36), t, .62); put('box', H_ @ T(0, .150, .235) @ RX(-.42) @ S(.18, .09, .006), WHITE); K.pic('bar', barcode, H_ @ T(0, .150, .240) @ RX(-.42) @ S(.17, .08, 1), 256, 124, .4); return shot((0, 1.62, punch(u, 1.4, .95)), (0, 1.42, -.6), 34, t, dict(STO, ambs=(.80, .54, .54)), .006, hh=.05)
def s_499(t, u, d): rays('1F4F9F', '4F9BE8', t, y=1.4); checkout(T(.47, 0, -.3), 'smug', ('GREG', '$4.99'), '1F5FBF', talk('scan', t)); return shot((0, 1.52, punch(u, 2.0, 1.4)), (0, 1.32, -.3), 34, t, RAY, hh=0)
def s_check(t, u, d): kbooth(t, 'check', eye=.6, brow=.1, tilt=.12, hands=((.22, .98, .36), (-.10, 1.12, .32)), look_=(.3, .6)); clipboard(T(.24, 1.04, -.50) @ RX(-.5) @ S(.9)); return shot((0, 1.66, 1.6), (0, 1.32, -.9), 34, t, OFFI, hh=.2)
def burst(t, u, n=16, z=.0, y=1.4, seed=1):
    r = np.random.default_rng(seed); P = ('EE3B3B', 'FFC533', '4F9BE8', '6BC84F', 'F08AC0', 'FF8A3A')
    for i in range(n): a, s, vy = (0 if i % 2 else math.pi) + r.uniform(-.8, .8), r.uniform(1.6, 3.2), r.uniform(.4, 2.4); put('soft', T(s * math.cos(a) * u * 1.6, y + vy * u - 2.6 * u * u + .3 * math.sin(a), z + 1.3 * u * r.uniform(.2, 1)) @ RX(u * 9 * s) @ RZ(a + u * 7) @ S(.18, .28, .12), rgb(P[i % 6]))
def s_clear(t, u, d): room(rgb('CFE6E2'), rgb('E4DFD2'), -3.0); goods(-3.2, -.45, -1.0, seed=5); goods(.45, 3.2, -1.0, seed=8); person(T(0, 0, lerp(-1.6, -.55, back(ramp(u, 0, .16)))), t, **{**CROWD[1], **dict(mouth=mo('clear', t, 'open', 'yell'), eye=1.2, brow=-.6, hands=((.40, 1.74, .16), (-.42, 1.70, .16)))}); burst(t, u * .55 + .08, n=30, z=-.7); return shot((0, 1.62, punch(u, 2.3, 1.75)), (0, 1.34, -.6), 36, t, STO, .02, hh=.1)
def s_sale(t, u, d):
    store(four=False); checkout(SC_, 'smug', ('GREG', '$4.99' if u < w('sale', 'two') - (t - u) else '$2.99')); q = u > w('sale', 'two') - (t - u); lean_(1.0, x=0, tilt=0, eye=1.1, brow=.9 if not q else -.6, mouth='flat' if not q else 'sad', look_=(0, -.8) if u > .8 and not q else (0, 0), breath=False)
    k = back(ramp(u, .75, .95)); M = T(.18, lerp(3.3, 2.24, k), -.62) @ RZ(.05 * math.sin(t * 7)); tape(M, 'sale4', ('GREG', '$4.99'), .80, .46); q and (put('box', M @ T(0, -.11, .03) @ RZ(.14) @ S(.72, .035, .01), INK), tape(M @ T(.12, -.36, .05) @ RZ(-.08) @ S(back(ramp(u, w('sale', 'two') - (t - u), w('sale', 'two') - (t - u) + .12))), 'sale2', ('$2.99',), .62, .25, 'EE3B3B', WHITE)); return shot((.05, 1.80, 2.7 - .1 * u), (.05, 1.52, -.5), 36, t, STO, hh=.2)
def s_heads(t, u, d):
    """Every head in the aisle turns at once."""
    room(rgb('CFE6E2'), rgb('E4DFD2'), -4.6); goods(-3.2, 3.2, -4.2, seed=6); k = ease(ramp(u, .12, .24))
    for i, (x, z) in enumerate(((-.42, -.6), (.42, -.8), (-.50, -1.6), (.48, -1.9), (0, -2.5), (-.55, -2.9), (.55, -3.1))): person(T(x, 0, z) @ RY((1.6 if i % 2 else -1.6) * (1 - .3 * k)), 1.0, **{**CROWD[i % 9], **dict(yaw=(-1.1 if i % 2 else 1.1) * k, eye=1.0 + .25 * k, brow=-.7 * k, breath=False, mouth='flat', hands=((.2, 1.1, .3), (-.2, 1.1, .3)))})
    return shot((0, 1.75, 1.5 - .2 * k), (0, 1.42, -1.2), 38, t, STO, hh=.05)
def s_rush(t, u, d):
    room(rgb('CFE6E2'), rgb('E4DFD2'), -7.0); [goods(-9, 0, 0, seed=4 + j) if 0 else None for j in (0,)]; [(K, put('box', T(s * 1.75, 1.4, -3) @ S(.5, 2.8, 9), rgb('E8E2D4')), [put('soft', T(s * 1.49, .45 + .62 * j, -6.4 + .32 * i) @ S(.10, .40, .24), rgb(('EE3B3B', 'FFC533', '4F9BE8', '6BC84F', 'F08AC0')[(i // 2 + j) % 5])) for i in range(22) for j in range(4)]) for s in (1, -1)]
    for i, (x, z) in enumerate(((0, .1), (-.62, -.4), (.62, -.5), (-.2, -1.2), (.45, -1.6), (-.75, -1.7), (.05, -2.4), (.75, -2.6), (-.5, -3.0), (.3, -3.4))): ph = t * 13 + i; M = T(x, .06 * abs(math.sin(ph)), z + 1.0 * u - .6); i % 3 == 0 and cart(T(x, 0, z + 1.0 * u + .05)); person(M, t, **{**CROWD[(i + 2) % 9], **dict(feet=FEET(ph, .26, .14), lean=.18, mouth='yell' if math.sin(ph * .7) > -.4 else 'grit', eye=1.2, brow=-.9, hands=((.32, 1.06, .38), (-.32, 1.06, .38)) if i % 3 == 0 else ((.34, 1.5 + .1 * math.sin(ph), .25), (-.34, 1.4 - .1 * math.sin(ph), .25)))})
    return shot((0, 1.55, 2.75), (0, 1.18, -.8), 40, t, STO, .03, hh=0)
def s_tug(t, u, d):
    store(four=False); q = .10 * math.sin(t * 15); you(T(q, .55 + .05 * math.sin(t * 19), -.95), t, eye=1.27, brow=1.1, mouth='yell', hands=((.62, 1.14, .10), (-.62, 1.14, .10)), feet=((.16, .12 + .1 * math.sin(t * 17), .1), (-.16, .12 - .1 * math.sin(t * 17), .1)), tilt=q * 1.5); tape(T(q, 1.52, -.72) @ RZ(.1), 'sm', ('$2.99',), .26, .12, 'EE3B3B', WHITE)
    for i, (x, s) in enumerate(((.92, -1), (-.92, 1))): person(T(x + q, 0, -.95) @ RY(s * 1.2), t, **{**CROWD[(3, 0)[i]], **dict(lean=-.22, mouth='grit' if i else 'yell', eye=1.1, brow=-1.0, hands=((.16, 1.55, .32), (-.16, 1.60, .32)))})
    [person(T(x, 0, -1.7), t, **{**CROWD[i + 4], **dict(mouth='yell', eye=1.2, brow=-.7, hands=((.36, 1.75 + .1 * math.sin(t * 16 + i), .1), (-.36, 1.7 - .1 * math.sin(t * 16 + i), .1)))}) for i, x in enumerate((-.6, .05, .65))]; return shot((0, 1.75, 2.6), (0, 1.35, -.95), 40, t, STO, .02, hh=0)
def s_kyell(t, u, d): kbooth(t, 'down', eye=1.25, brow=.9, mouth=mo('down', t, 'open', 'yell'), lean=.18, hands=((.44, 1.45 + .08 * math.sin(t * 20), .2), (-.12, 1.12, .32))); return shot((0, 1.66, punch(u, 1.7, 1.25)), (0, 1.34, -.9), 34, t, OFFI, .012, hh=.1)
def s_limit(t, u, d): rays('EE3B3B', 'FF8A3A', t); M = T(0, 1.68, 0) @ RZ(-.05); tape(M @ S(back(ramp(u, 0, .14))), 'lim', ('LIMIT: 1 GREG', 'PER FAMILY'), 1.12, .72); return shot((0, 1.5, 3.55), (0, 1.42, 0), 34, t, RAY, .008, hh=0)
def gladys(M, t, **k): H_ = person(M, t, **{**OLDLADY, **dict(brow=-.7), **k}); specs(H_); return H_
def coupon(c):
    c.set_source_rgb(*rgb('FFF1C8')); c.paint(); c.set_source_rgb(*RED); c.set_line_width(12); c.set_dash([34, 20]); c.rectangle(16, 16, 736, 428); c.stroke(); c.set_dash([]); ctext(c, 'GOOD FOR', 384, 120, 84, INK); ctext(c, '1 MAN', 384, 280, 180, RED); ctext(c, 'EXPIRES: 1974', 384, 400, 76, INK)
def s_coup(t, u, d): rays('8A2A6A', 'FF7AC0', t); gladys(T(0, 0, -.45), t, mouth=mo('coup', t, 'open', 'yell'), eye=1.2, brow=-1.0, hands=((.22, 1.86, .24), (-.40, 1.05, .2))); M = T(.20, 1.98 + .02 * math.sin(t * 30), -.12) @ RZ(-.12); put('box', M @ S(.42, .26, .008), WHITE); K.pic('cou', coupon, M @ T(0, 0, .006) @ S(.41, .25, 1), 768, 460); return shot((0, 1.72, punch(u, 2.6, 1.95)), (0, 1.54, -.4), 36, t, RAY, .018, hh=0)
def s_coup2(t, u, d): rays('8A2A6A', 'FF7AC0', t); M = T(0, 1.72, 0) @ RZ(.05); put('box', M @ T(0, 0, -.01) @ S(1.18, .74, .01), WHITE); K.pic('cou', coupon, M @ S(1.14, .70, 1), 768, 460); return shot((0, 1.5, punch(u, 3.7, 3.35)), (0, 1.42, 0), 34, t, RAY, hh=0)
def incart(t, M, **k):
    """Greg folded into a shopping cart, feet up."""
    cart(M); return you(M @ T(0, .18, -.16), t, **{**dict(hip=.42, lean=-.10, feet=((.15, .86, .62), (-.15, .80, .60)), hands=((.36, .86, .05), (-.36, .86, .05)), eye=1.2, brow=1.0, mouth='wobble', breath=False), **k})
def lot(): lawn(rgb('6A7080')); [put('box', T(x, .01, -3) @ S(.10, .02, 5), WHITE) for x in (-2.4, 2.4)]; put('box', T(0, 1.9, -6) @ S(9, 3.8, .3), rgb('E8E2D4')); put('box', T(0, 1.15, -5.8) @ S(1.9, 2.3, .1), rgb('CDEBFA'), .4); put('box', T(0, 2.95, -5.78) @ S(4.2, .85, .08), rgb('D8362F')); K.pic('sto', lambda c: ctext(c, 'FOOD & STUFF', 512, 145, 150, WHITE), T(0, 2.95, -5.72) @ S(4.0, .78, 1), 1024, 200); [tree(T(x, 0, -8), 1.4) for x in (-6, 6)]; cloud(-3, 8, -30, 1.0); cloud(5, 11, -34, 1.3)
def s_sold(t, u, d): lot(); z = lerp(-3.4, -.5, u / d); incart(t, T(0, .02 * math.sin(t * 30), z), look_=(0, 0)); gladys(T(0, 0, z - .80), t, feet=FEET(t * 9), hands=((.28, 1.06, .32), (-.28, 1.06, .32)), mouth='grin', eye=.8, brow=-.6, hip=.80); return shot((.1, 1.75, 2.0), (0, 1.12, -1.2), 38, t, FRONT, hh=.3)
def s_god(t, u, d): booth(); H_ = person(T(0, 0, -1.0), t, **{**KYLE, **dict(style='curl', eye=.12 if u > .35 else .6, brow=.9, nod=.18, mouth=mo('sold', t), hands=((.12, 1.18, .27), (-.12, 1.02, .28)))}); nametag(T(0, 0, -1.0), 'KYLE', y=1.0, x=-.12); vestcap(T(.10, .98, -.68) @ RX(.6) @ S(.9)); mic(T(-.36, .78, -.50), .42); return shot((0, 1.64, 1.35 - .1 * u), (0, 1.32, -.95), 34, t, dict(OFFI, ambs=(.46, .44, .56)), hh=.1)
def s_home(t, u, d):
    """Her living room. He is under plastic, like the sofa. She is very close."""
    room(rgb('E8B8C0'), rgb('9A6A58'), -2.0); [put('soft', T(-1.5 + .5 * i, 2.4, -1.94) @ S(.05, 2.6, .01), rgb('F4D0D4')) for i in range(8)]; put('soft', T(0, .30, -1.0) @ S(2.2, .38, .85), rgb('8AB87A')); put('soft', T(0, .80, -1.36) @ S(2.2, 1.0, .26), rgb('7AA86A'))
    frame_('cat9', lambda c: (c.set_source_rgb(*rgb('BFE3F0')), c.paint(), ctext(c, 'NICE', 256, 200, 170, INK)), -.52, 2.35, -1.9, .56, .44); you(T(.17, .08, -.95), 1.0, hip=.50, feet=((.12, 0, .42), (-.12, 0, .42)), hands=((.12, .76, .34), (-.12, .76, .34)), lean=0, eye=1.2 + .05 * math.sin(t * 3), brow=1.0, mouth='flat', breath=False, look_=(-.9 if .7 < u < 1.25 else 0, 0)); H2 = gladys(T(-.33, .08, -.95) @ RY(.75), t, hip=.50, feet=((.12, 0, .42), (-.12, 0, .42)), hands=((.18, .80 + .03 * math.sin(t * 14), .32), (-.18, .80 - .03 * math.sin(t * 14), .32)), mouth='smile', eye=.8, yaw=.15, look_=(.3, 0))
    [put('cyl', T(-.18, .90 + .03 * math.sin(t * 14 + s), -.60) @ RZ(s * .7) @ S(.010, .34, .010), METAL) for s in (1, -1)]; put('soft', T(-.18, .72, -.60) @ S(.20, .22, .03), rgb('F08AC0'))
    def pl(c): c.set_source_rgba(1, 1, 1, .16); c.rectangle(0, 0, 512, 512); c.fill(); c.set_line_cap(cairo.LINE_CAP_ROUND); [(c.set_source_rgba(1, 1, 1, a), c.set_line_width(q), c.move_to(x, y), c.line_to(x + 60, y + 150), c.stroke()) for x, y, q, a in ((60, 60, 22, .7), (110, 50, 10, .6), (380, 260, 18, .6), (300, 90, 8, .5), (60, 330, 10, .5))]; c.set_source_rgba(1, 1, 1, .8); c.set_line_width(8); c.rectangle(6, 6, 500, 500); c.stroke()
    K.pic('plastic', pl, T(.17, 1.08, -.42) @ S(.70, 1.02, 1), 512, 512, .9); tape(T(.30, .82, -.40) @ RZ(.1), 'sm', ('$2.99',), .22, .10, 'EE3B3B', WHITE); return shot((.02, 1.46, 1.95 - .12 * u), (.0, .98, -.95), 43, t, HOME, hh=.1)
def s_back(t, u, d): kbooth(t, 'back', eye=.35, brow=-.1, nod=.30, tilt=.20, look_=(0, .4), hands=((.20, 1.16, .30), (-.10, 1.12, .32))); return shot((0, 1.62, 1.6), (0, 1.28, -.9), 34, t, OFFI, hh=.1)
def desk(): room(rgb('CFE6E2'), rgb('E4DFD2'), -2.6); put('soft', T(0, .46, .15) @ S(2.6, .92, .5), rgb('D8362F')); put('soft', T(0, .94, .15) @ S(2.7, .06, .6), WHITE); put('soft', T(0, 2.52, -2.3) @ S(1.65, .52, .05), rgb('2F7FD8')); K.pic('ret', lambda c: ctext(c, 'RETURNS', 384, 160, 170, WHITE), T(0, 2.52, -2.27) @ S(1.55, .46, 1), 768, 228)
def s_broke(t, u, d): desk(); incart(t, T(.42, .20, -.75) @ RY(-.35), mouth='open' if math.sin(t * 9) > 0 else 'flat', eye=.8, brow=.6, look_=(0, -.4), hands=((.36, .86, .05), (-.36, .86, .05))); gladys(T(-.38, 0, -.55), t, mouth=mo('broke', t, 'open', 'yell'), eye=1.15, brow=-1.0, hands=((.44, 1.42, .30), (-.24, 1.02 + .10 * abs(math.sin(t * 12)), .55)), lean=.08); return shot((0, 1.72, 2.65 - .1 * u), (0, 1.30, -.6), 42, t, STO, .01, hh=.2)
def s_ban(t, u, d): desk(); a = w('broke', 'banana') - (t - u); you(T(0, 0, -.8), 1.0, eye=.9, brow=1.0, mouth='open' if u > a - .05 and math.sin(t * 13) > -.3 else 'smile', look_=(0, 0), hands=((.13, 1.02, .30), (-.13, 1.02, .30)), breath=False); shine_(t); return shot((0, 1.62, lerp(1.4, 1.0, ease(u / d))), (0, 1.51, -.8), 34, t, STO, hh=.05)
def shine_(t): k = .5 + .5 * math.sin(t * 5); M = T(0, 2.00 + .015 * math.sin(t * 6), -.85); [put('rock', M @ RZ(a) @ T(0, .20 + .03 * k, 0) @ S(.018), GOLD, 1) for a in np.arange(8) * .785]; banana(M, .9)
def s_come(t, u, d): room(rgb('CFE6E2'), rgb('E4DFD2'), -2.6); kbooth(t, 'come', eye=.40, brow=-.3); return shot((0, 1.64, 1.05 - .10 * u), (0, 1.40, -.95), 34, t, OFFI, hh=.06)
def s_bin(t, u, d):
    store(four=False); put('soft', T(0, .30, -.45) @ S(1.35, .60, .9), rgb('E8B06A')); put('box', T(0, .605, -.45) @ S(1.2, .02, .76), WOOD_D); sign(T(-.44, .95, -.95), 'asis', ['AS IS'], w=.62, h=.34, post=1.05); [put('soft', T(x, .66, z) @ RY(r) @ S(.24, .18, .18), rgb(c)) for x, z, r, c in ((-.45, -.2, .4, '4F9BE8'), (.48, -.25, -.5, '6BC84F'), (.42, -.65, .2, 'FFC533'))]
    you(T(.08, .36, -.50), 1.0, hip=.44, feet=((.15, .26, .46), (-.15, .26, .46)), hands=((.20, .66, .30), (-.20, .66, .30)), lean=0, eye=.9, brow=1.0, mouth='sad', breath=False); k = u > w('bin', 'open') - (t - u) - .05; k and tape(T(.22, 1.10, -.17) @ RZ(-.2) @ S(back(ramp(u, w('bin', 'open') - (t - u) - .05, w('bin', 'open') - (t - u) + .08))), 'ob', ('OPEN BOX',), .40, .14, 'FF8A3A', WHITE); return shot((0, 1.62, 2.7 - .1 * u), (0, 1.16, -.5), 42, t, STO, hh=.15)
def s_stup(t, u, d): store(four=False); H_ = you(T(0, .36, -.50), 1.0, hip=.44, lean=0, eye=1.0 if u < .1 else .85, brow=.6, mouth='sad', look_=(0, 0) if u < .1 else (0, -.9), breath=False, feet=((.15, .26, .46), (-.15, .26, .46))); a = w('bin', 'stupid') - (t - u) - .25; k = ramp(u, .02, .12); k > 0 and tape(H_ @ T(0, .165, lerp(.9, .245, k)) @ RX(-.36) @ RZ(-.06), 'stu', ('SLIGHTLY', 'STUPID'), .40, .19, 'FFD23F'); return shot((0, 1.60, 1.25 - .10 * u), (0, 1.43, -.5), 34, t, STO, .01 * (.08 < u < .2), hh=.05)
def s_want(t, u, d): store(four=False); H_ = you(T(0, .36, -.50), t, hip=.44, lean=0, eye=1.05, brow=1.1, mouth=mo('want', t, 'wobble'), tear=True, look_=(0, -.3), feet=((.15, .26, .46), (-.15, .26, .46)), hands=((.10, .82, .30), (-.10, .82, .30))); tape(H_ @ T(0, .165, .245) @ RX(-.36) @ RZ(-.06), 'stu', ('SLIGHTLY', 'STUPID'), .40, .19, 'FFD23F'); return shot((0, 1.58, 1.15 - .18 * ease(u / d)), (0, 1.42, -.5), 34, t, dict(STO, ambs=(.52, .54, .66)), hh=.05)
def s_omg(t, u, d): k = ease(ramp(u, .45, .8)); booth(); H_ = kyle(T(0, .0, lerp(-1.0, -.85, k)), t, eye=.12 if u < .5 else .9, brow=-.9, nod=-.25 * (u < .5), mouth=mo('help', t, 'grit'), lean=.12 * k, hands=((.30, .84, .36), (-.30, .84, .36))); mic(T(-.13, .78, -.50) @ RZ(1.3 * k), .42); return shot((0, 1.66, 1.65), (0, 1.32, -.9), 34, t, OFFI, .014 * (.6 < u < .9), hh=.1)
def s_stomp(t, u, d): store(); f = ramp(u, 0, d * .8); checkout(SC_, 'flat', ('OH GOOD', 'KYLE'), '1F5FBF', look_=.6); z = lerp(-2.0, -.72, f); kyle(T(.12, .04 * abs(math.sin(t * 9)), z), t, feet=FEET(t * 9, .2, .1), eye=.85, brow=-.9, mouth='grit', hands=((.34, .9, .2 * math.sin(t * 9)), (-.34, .9, -.2 * math.sin(t * 9)))); return shot((-.12, 1.72, 2.8), (-.12, 1.26, -.5), 40, t, STO, hh=.3)
def duo_(t, k=0.0, face='flat', lines=('BANANA', '$0.29'), col='1F5FBF', look_=0, kb={}, talk_=0):
    """Kyle at the checkout, Greg behind him. k: how far his elbow is on the scale."""
    store(); checkout(SC_, face, lines, col, talk_, look_); you(T(-.32, 0, -1.55), t, **{**dict(eye=1.05, brow=.6, mouth='flat', look_=(.4, .3), hands=((.12, 1.05, .3), (-.12, 1.05, .3)))}); kyle(T(.20, 0, -.70), t, **{**dict(lean=.10, eye=.7, brow=-.6, tilt=-.08 * k, hands=((lerp(.34, .28, k), lerp(1.35, 1.03, k), .52), (-.24, 1.18, .50))), **kb}); banana(T(-.06, 1.22, -.08) @ RZ(.15 * math.sin(t * 9)), 1.35)
def s_easy(t, u, d): a = w('hard', 'hard') - (t - u); k = ease(ramp(u, a - .1, a + .15)); duo_(t, k, kb=dict(mouth=mo('hard', t), look_=(-.3, .5), tilt=.10 * math.sin(t * 5) * (1 - k) - .08 * k)); return shot((-.10, 1.72, 2.6 - .1 * u), (-.10, 1.30, -.5), 40, t, STO, hh=.2)
def s_elbow(t, u, d): store(four=False); checkout(SC_, 'flat', ('...',)); q = lerp(.16, 0, back(ramp(u, 0, .10))); S_ = T(.46, .93 + q, .02); put('cyl', along((.64, 1.36 + q, -.55), (.46, .985 + q, .02), .070), rgb('D8362F')); put('ball', S_ @ T(0, .055, 0) @ S(.075), rgb('D8362F')); put('cyl', along((.46, .985 + q, .02), (.26, 1.40 + q, .06), .060), rgb('F0C09A')); return shot((.50, 1.42, punch(u, 1.7, 1.35)), (.46, .92, 0), 34, t, STO, hh=.05)
def s_eye(t, u, d):
    """The machine turns its eyes. Slowly."""
    rays('1F2F4F', '27406A', 0, y=1.4); checkout(T(.47, 0, -.3), 'wide', ('...',), '1F5FBF', look_=lerp(-.9, 1.0, ease(u / d * 1.1))); return shot((0, 1.52, 1.45 - .2 * ease(u / d)), (0, 1.32, -.3), 34, t, RAY, hh=0)
def s_kscan(t, u, d): store(four=False); kyle(T(0, 0, -.7), 1.0, eye=1.27, brow=1.0, mouth='flat', breath=False, look_=(0, 0)); laser((0, 1.62, -.36), t, .62); return shot((0, 1.62, punch(u, 1.4, 1.0)), (0, 1.42, -.6), 34, t, dict(STO, ambs=(.80, .54, .54)), .006, hh=.05)
def s_99(t, u, d): rays('1F4F9F', '4F9BE8', t, y=1.4); checkout(T(.47, 0, -.3), 'smug', ('KYLE', '$0.99'), '1F5FBF', talk('kyle', t)); return shot((0, 1.52, punch(u, 2.0, 1.35)), (0, 1.32, -.3), 34, t, RAY, hh=0)
def s_oh(t, u, d):
    room(rgb('CFE6E2'), rgb('E4DFD2'), -3.6); goods(-3.2, 3.2, -3.2, seed=6); k = ease(ramp(u, .25, .38)); kyle(T(0, 0, -.65), 1.0, eye=1.27, brow=1.1, mouth=mo('oh', t), breath=False, look_=(.8 * k, 0))
    [person(T(x, 0, z), 1.0, **{**(CROWD[i] if i != 2 else CROWD[8]), **dict(yaw=(1.4 if i % 2 else -1.4) * (1 - k), eye=1.25, brow=-.9, mouth='grin' if k > .5 else 'flat', breath=False, hands=((.2, 1.1, .3), (-.2, 1.1, .3)))}) for i, (x, z) in enumerate(((-.62, -1.9), (.60, -2.0), (-1.0, -2.6), (.98, -2.6), (-.30, -2.7), (.32, -2.7)))]; H_ = gladys(T(-.02, .22, -2.0) @ T(.0, .15, 0), 1.0, eye=1.1, brow=-.8, mouth='grin', breath=False) if 0 else None
    return shot((0, 1.66, 1.5 - .15 * u), (0, 1.38, -.8), 36, t, STO, hh=.05)
def s_end(t, u, d):
    """Greg has the microphone, the cap and a banana."""
    booth(); H_ = you(T(0, 0, -1.0), t, eye=.62, brow=-.5, mouth='open' if talk('end', t) > .4 else 'smile' if u < L['end'].t1 - (t - u) + .25 else 'grin', hands=((.34, 1.24, .30), (-.10, 1.12, .32)), tilt=.06); vestcap(H_ @ T(0, .05, 0)); mic(T(-.13, .78, -.50), .42); mug(T(.52, .83, -.42) @ S(1.2)); banana(T(.34, 1.40, -.66) @ RZ(1.3), 1.2); return shot((0, 1.70, 1.75 - .22 * ease(u / d)), (0, 1.36, -.9), 34, t, OFFI, hh=.1)
WIDE.update(s_real=1.05)
o = lambda k: L[k].t0 - .04
SHOTS_ = [(0, s_un), (w('un', 'bagging') - .45, s_un2), (o('att'), s_kyle1), (w('att', 'dumb') - .10, s_dumb), (o('rem'), s_rem), (w('rem', 'item') - .12, s_off), (o('she'), s_sir), (L['she'].t1 + .06, s_real), (o('scan') - .12, s_scan), (w('scan', 'four') - .06, s_499), (o('check'), s_check), (o('clear'), s_clear), (o('sale'), s_sale), (L['sale'].t1 + .06, s_heads), (L['sale'].t1 + .50, s_rush), (o('down'), s_tug), (w('down', 'holy') - .06, s_kyell), (w('down', 'one') - .08, s_limit), (o('coup'), s_coup), (w('coup', 'coupon') + .10, s_coup2), (o('sold'), s_sold), (w('sold', 'god') - .08, s_god), (L['sold'].t1 + .12, s_home), (o('back'), s_back), (o('broke'), s_broke), (w('broke', 'about') - .05, s_ban), (o('come'), s_come), (o('bin'), s_bin), (w('bin', 'slightly') - .08, s_stup), (o('want') - .12, s_want), (o('help'), s_omg), (L['help'].t1 + .04, s_stomp), (o('hard'), s_easy), (L['hard'].t1 + .10, s_elbow), (L['hard'].t1 + .55, s_eye), (o('kyle') - .08, s_kscan), (w('kyle', 'ninety') - .06, s_99), (o('oh') - .08, s_oh), (o('end') - .20, s_end)]
def clock(f):
    def g(t, u, d): TN[0] = t; return f(t, u, d)
    g.__name__ = f.__name__; return g
play([(a, clock(f)) for a, f in SHOTS_], TOTAL)
if __name__ == '__main__': main('gg09')
