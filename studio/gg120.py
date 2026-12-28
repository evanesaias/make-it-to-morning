"""GG120, "Forty Floors", total chaos as a whodunit in one elevator. python3 gg120.py sheet | shot out.jpg s_who .1,.5 | names"""
import gg_base as GB
from gg_folk import *
from gg_base import *
PLAN = [('one', .10, .30), ('who', .0, .22), ('fall', .0, .30), ('sick', .0, .22), ('dog', .0, .16), ('old', .0, .22), ('baby', .0, .18), ('meet', .0, .30), ('look', .0, .55), ('conf', .0, .0), ('butt', 1.35, .55), ('you', .0, .55), ('floor', .30, 1.0)]
L, TOTAL = timeline('gg120', PLAN, 0); TOTAL = round(TOTAL * 30) / 30; one, who, fall, sick, dog_, old, baby_, meet, look_at, conf, butt, you_, floor_ = [L[k] for k, _, _ in PLAN]
CH += caption_chunks(L); HOT |= {'FART,', 'ELEVATOR.', 'DETECTIVE', 'CEILING.', 'DOG.', 'FINGERS.', 'PLANT', 'BABY', 'LAWYER.', 'COOKED.', 'CRACK.', 'SH*T.'}
TN = [0.0]; TONE = dict(man=rgb('8CC4FF'), cop=rgb('FFB05A'), lady=rgb('FF9AC0'), greg=rgb('8FF0C8'), lift=rgb('D8B8FF'))
class Voice(dict):
    def get(s, w, d=None): o = next((o for o in reversed(L.values()) if o.t0 - .04 <= TN[0]), None); return TONE.get(o.who, d) if o else d
GB.COL = Voice()
WIDE.update(s_packed=1.2, s_fall=1.25, s_wide=1.25, s_all=1.25, s_corner=1.36, s_sniff=1.1, s_nobody=1.1, s_plant=1.1)
LIFT = dict(sun=(.25, .55, .95), sunc=(.44, .40, .34), ambs=(.70, .66, .62), ambg=(.52, .48, .46), low=rgb('3A3040'), high=rgb('2A2230'), fogd=0, lampp=(0, 2.4, .2), lampc=(.22, .20, .16), lampr=4.0); BURST = dict(sun=(.30, .70, .85), sunc=(.42, .36, .30), ambs=(.74, .68, .66), ambg=(.58, .50, .48), fogd=0); NOIR = dict(LIFT, sun=(-.7, .5, .55), sunc=(.55, .48, .36), ambs=(.48, .43, .50), ambg=(.34, .29, .36), lampc=(.08, .06, .05))
PANEL, BRASS = rgb('A8663C'), rgb('E8B84A')
def rays(z=-1.6, c1='FF5A3C', c2='FFC533', t=0.0, y=1.5): put('box', T(0, y, z - .1) @ S(14, 14, .05), rgb(c1), .8); [put('cone', T(0, y, z) @ RZ(a + t * .8) @ T(0, 3.1, 0) @ RX(math.pi) @ S(.85, 6.2, .02), rgb(c2), .8) for a in np.arange(12) * math.pi / 6]
def yell(t, r=15): return 'yell' if math.sin(t * r) > -.45 else 'open'
def shot(eye, to, fov, t, light, a=0.0, **k): x, y = a * math.sin(t * 71), a * math.sin(t * 93 + 1); return cam((eye[0] + x, eye[1] + y, eye[2]), (to[0] + x * .4, to[1] + y * .4, to[2]), fov, t, light, **k)
def talk(o, t): return any(a <= t <= b for _, a, b in o.words) and math.sin(t * 22) > -.25
def cabin(hole=False, sides=True):
    """Looking in through the open front: 2.6 wide, back wall at z = -1.2."""
    put('box', T(0, -.05, 0) @ S(2.8, .1, 3.4), rgb('6A3A3E')); [put('box', T(-1.1 + .44 * i, .004, -.0) @ S(.05, .006, 3.0), rgb('8A4A4A')) for i in range(6)]; put('box', T(0, 1.35, -1.26) @ S(2.8, 2.8, .1), PANEL); [put('soft', T(-.88 + .88 * i, 1.62, -1.20) @ S(.76, 1.66, .05), mix(PANEL, WHITE, .10)) for i in range(3)]; put('box', T(0, .55, -1.20) @ S(2.6, .05, .06), BRASS); put('cyl', T(0, .98, -1.10) @ RZ(math.pi / 2) @ S(.035, 2.4, .035), BRASS)
    if sides: [put('box', T(s * 1.36, 1.35, .1) @ S(.1, 2.8, 2.8), mix(PANEL, INK, .12)) for s in (1, -1)]
    c = rgb('F2E6D0')
    if hole: [put('box', T(x, 2.72, z) @ S(w, .08, d), c) for x, z, w, d in ((-.98, 0, .8, 2.8), (.98, 0, .8, 2.8), (0, -1.0, 1.2, .6), (0, 1.1, 1.2, .8))]; put('box', T(0, 3.8, -.1) @ S(1.4, .05, 1.4), INK)
    else: put('box', T(0, 2.72, 0) @ S(2.8, .08, 2.8), c); [put('box', T(x, 2.665, 0) @ S(.5, .03, 1.2), WHITE, .9) for x in (-.6, .6)]
def puff(p, u, s=1.0): [put('ball', T(p[0] + s * (.10 + .30 * u) * math.cos(i * 2.4) * (.4 + .6 * ((i * 5) % 7) / 7), p[1] + s * (.05 + .38 * u * ((i * 3) % 5) / 5), p[2] + s * .10 * math.sin(i * 2.4)) @ S(s * (.05 + .05 * ((i * 7) % 4) / 4) * min(1, u * 5) * max(.05, 1 - u * .55)), mix(rgb('9BE82A'), WHITE, .14 * (i % 3)), .65) for i in range(14)]
GP = (0, 0, .15)
def G(t, P=GP, **k): return you(T(*P), t, **{**dict(hands=((.20, .92, .24), (-.20, .92, .24))), **k})
def folks(t, skip=(), look=None, mood='flat', eye=.9, brow=0.0, still=False, dx=0.0, **over):
    """Everybody else. look: a point they all turn to."""
    tt = 1.0 if still else t
    for key, q, x, z in (('boss', BOSSY, -.62, -.30), ('lady', OLDLADY, .62, -.20), ('bald', CROWD[3], -.92, -.85), ('gal', CROWD[6], .30, -.90), ('kid', CROWD[1], -.28, -.92), ('curl', CROWD[4], .95, -.85)):
        if key in skip: continue
        a = 0 if look is None else math.atan2(look[0] - x - dx, look[1] - z); m = dict(mouth=mood, eye=eye, brow=brow, yaw=clamp(a, -1.0, 1.0)); H_ = person(T(x + dx, 0, z) @ (S(.90) if key == 'lady' else S(1)) @ RY(a * .35), tt, **{**q, **m, **over.get(key, {})}); key == 'lady' and specs(H_)
def cop(M, t, **k): H_ = person(M, t, **{**COPLOOK, **k}); fedora(H_); return H_
HOUND = dict(fur=rgb('8A5A3A'), ear=rgb('4A2E20'), white=rgb('C99A70'), collar=rgb('2F6FC0'))
def hound(M, t, hat=True, **k): dog(M, t, **{**HOUND, **k}); hat and fedora(M @ T(0, .72, .33) @ RY(k.get('yaw', 0)), rgb('4A4A5A'), .52)
# ---------- shots ----------
def s_fart(t, u, d):
    cabin(); a = one.at(5) - .05 - (t - u); k = u - a; folks(t, eye=.62); G(t, mouth='flat' if k < 0 else 'wobble', brow=0 if k < 0 else .9, by=0 if k < 0 else 10, eye=.8 if k < 0 else 1.25, look_=(0, 0) if k < .15 else (math.sin(k * 14), 0)); k > 0 and puff((.36, .86 + .25 * k, .42), k * 1.0, 1.7); return shot((0, 1.45, 3.5 - .2 * u), (0, 1.25, 0), 34, t, LIFT, hh=.2)
def s_packed(t, u, d): cabin(); k = u > .30; folks(t, eye=1.2 if k else .62, brow=.6 if k else 0, mood='wobble' if k else 'flat', still=True); G(t, mouth='smile', brow=1.0, by=10, eye=1.2, look_=(.9 * math.sin(t * 5), -.1), sweat=True); puff((.10, 1.15 + .3 * u, .45), .55 + u * .5, 2.6); return shot((0, 1.5, 5.4), (0, 1.36, -.2), 34, t, LIFT, .008 * k, hh=.3)
def s_who(t, u, d): rays(t=t); person(T(0, 0, -.25), t, **{**BOSSY, **dict(hands=((.42, 1.30, .2), (-.42, 1.30, .2)), mouth=yell(t), brow=-.9, eye=1.2)}); return shot((0, 1.62, 2.0 - .4 * back(ramp(u, 0, .15))), (0, 1.50, -.25), 34, t, BURST, .022, hh=0)
def s_shake(t, u, d): cabin(); folks(t, look=(0, 3), mood='open', eye=1.2, brow=.8, skip=('kid',)); G(t, mouth='open', brow=1.0, by=10, eye=1.25, look_=(0, -1), nod=-.15); [put('rock', T(math.sin(i * 7) * .8, 2.6 - 3.2 * ((u * 1.2 + i / 12) % 1), .5 * math.cos(i * 3)) @ S(.035), rgb('F2E6D0')) for i in range(12)]; return shot((0, 1.45, 3.3), (0, 1.40, 0), 34, t, LIFT, .030, hh=0)
def s_fall(t, u, d):
    a = fall.at(4) - .05 - (t - u); k = ramp(u, a, a + .22); hit = u - a - .22; cabin(hole=u > a - .02); folks(t, skip=('kid', 'gal'), mood='yell' if u > a else 'open', eye=1.25, brow=1.0, look=(0, .5)); G(t, P=(-.42, 0, .10), mouth='yell' if u > a else 'open', brow=1.0, by=10, eye=1.28, yaw=.5)
    if u > a: y = 3.2 * (1 - k * k); c = max(0, 1 - hit * 3) if hit > 0 else 0; cop(T(.12, y, .55), t, hip=.80 - .30 * c, hands=((.44, 1.25, .1), (-.44, 1.25, .1)) if hit < .5 else ((.30, .9, .1), (-.30, .9, .1)), mouth='flat', brow=-.7, eye=.75); [put('rock', T(.12 + math.sin(i * 5) * (.3 + .7 * min(1, max(0, u - a))), max(.03, (2.7 - 6 * max(0, u - a) ** 1.4 * (.6 + (i % 5) / 8))), .3 + .5 * math.cos(i * 4)) @ RY(i + u * 8) @ S(.10, .03, .08), rgb('F2E6D0')) for i in range(16)]
    if hit > 0: [put('ball', T(.12 + (.3 + 1.1 * out(hit / .6)) * math.cos(b), .10 + .10 * hit, .55 + .5 * math.sin(b)) @ S(.14 * max(.02, 1 - hit * 1.2)), rgb('E8DCC8'), .3) for b in np.arange(12) * .52]
    return shot((0, 1.5, 5.6), (0, 1.45, 0), 34, t, LIFT, .05 * math.exp(-max(0, hit) * 5) if hit > 0 else .012, hh=.2)
def s_nobody(t, u, d): cabin(); folks(t, skip=('kid', 'gal'), mood='wobble', eye=1.2, brow=.8); cop(T(0, 0, .55), t, hands=((.46, 1.28, .22), (-.46, 1.28, .22)), mouth=yell(t) if talk(sick, t) else 'grit', brow=-.8, eye=.85, yaw=.35 * math.sin(t * 5)); return shot((0, 1.0, 3.5 - .3 * u), (0, 1.45, .4), 36, t, NOIR, .012, hh=.2)
def s_point(t, u, d): put('box', T(0, 1.4, -2) @ S(9, 7, .1), rgb('5A3028')); cop(T(0, 0, -.25), t, hands=((.22, 1.32, .52), (-.30, 1.1, .12)), mouth=yell(t) if talk(sick, t) else 'grit', brow=-.9, eye=1.0, yaw=.5 * math.sin(u * 6)); p = (.22, 1.32, .28); put('soft', T(p[0], p[1] + .02, p[2] + .13) @ S(.045, .045, .22), rgb('EBB58E')); return shot((0, 1.50, 2.25 - .25 * u), (0, 1.48, -.2), 36, t, NOIR, .012, hh=0)
def s_dogin(t, u, d): cabin(); hound(T(0, 0, .9 - .3 * (1 - out(u / .3))) @ S(1.35), t, eye=.55, brow=-.5, yaw=.1 * math.sin(t * 3)); [put('cyl', T(x, .4, z) @ S(.085, .9, .085), rgb(c)) for x, z, c in ((-.62, -.3, '4A4E62'), (-.42, -.3, '4A4E62'), (.92, -.6, '2F4A6A'), (.66, -.6, '2F4A6A'))]; return shot((0, .95, 3.4 - .25 * u), (0, .66, .9), 34, t, LIFT, hh=.2)
def s_sniff(t, u, d):
    """A row of hands, and a nose that goes along it."""
    cabin(); k = (u / d) * 3; i = min(2, int(k)); X = lerp((-.75, -.75, 0)[i], (-.75, 0, .75)[i], ease((k - i) / .30)); B = [('5A6480', 'F0B48A'), ('7FE0BE', 'F2B98C'), ('D0609A', 'F4C6A0')]
    for j, (c, s) in enumerate(B): y = 1.24 + .012 * math.sin(t * 6 + j); x = -.75 + .75 * j; put('cyl', along((x + .05, 2.2, .75), (x, y + .10, 1.0), .085), rgb(c)); put('ball', T(x, y, 1.0) @ S(.095), rgb(s)); [put('soft', T(x - .066 + .044 * f, y - .115, 1.02) @ S(.036, .16, .04), rgb(s)) for f in range(4)]
    n = .02 * math.sin(t * 38); hound(T(X, n, .30) @ S(1.30), t, hat=False, nod=-.32, eye=.8, look_=(0, .9), brow=.4); [put('ball', T(X + .12 * math.sin(i * 2), .98 + .12 * ((t * 3 + i / 4) % 1), 1.0) @ S(.014), WHITE, .7) for i in range(4)]; return shot((X * .75, 1.1, 4.2), (X * .75, .92, .7), 34, t, LIFT, hh=.2)
def s_old(t, u, d): rays(c1='A03070', c2='FF8AB8', t=t); H_ = person(T(0, .06, -.25), t, **{**OLDLADY, **dict(hands=((.44, 1.62 + .06 * math.sin(t * 20), .10), (-.40, 1.15, .18)), mouth=yell(t), brow=-.9, eye=1.1, nod=.03)}); specs(H_); q = (.44, 1.62 + .06 * math.sin(t * 20), -.12); put('cyl', T(*q) @ RZ(.35) @ T(0, .05, 0) @ S(.022, .95, .022), WOOD_D); return shot((0, 1.70, 2.15 - .35 * ease(u / d)), (0, 1.58, -.25), 36, t, BURST, .016, hh=0)
def s_plant(t, u, d):
    cabin(); a = baby_.at(2) - .10 - (t - u); k = ease(ramp(u, a, a + .32)); b = .06 * math.exp(-max(0, u - a - .32) * 8) * math.sin(max(0, u - a - .32) * 40); [put('cyl', T(x, .4, -.7) @ S(.09, .9, .09), rgb(c)) for x, c in ((-.75, '4A4E62'), (-.50, '4A4E62'), (.60, 'F2B98C'), (.42, 'F2B98C'))]; pottedplant(T(-.42, 0, .55) @ RZ(-1.45 * k + b) @ S(1.25), t, droop=.1 + .8 * ramp(u, a - .3, a + .1)); return shot((.02, 1.0, 4.3), (.02, .62, .5), 34, t, LIFT, .02 * (0 < u - a - .3 < .3), hh=.2)
def s_baby(t, u, d): cabin(); put('soft', T(0, .10, .55) @ S(.62, .20, .50), rgb('4F6FD0')); h = (.225, .60, .16); baby(T(0, .20, .55) @ S(1.25), t, mouth='open' if math.sin(t * 17) > .1 else 'flat', eye=.75, brow=-.5, hands=((.235, .56, .14), (-.16, .32, .18)), yaw=.12); handset(T(.300, .96, .66) @ RZ(-.15) @ RY(1.3) @ S(1.25)); return shot((.03, 1.05, 3.3 - .3 * ease(u / d)), (.03, .78, .5), 34, t, LIFT, hh=.1)
def chart(c): c.set_source_rgb(1, 1, 1); c.paint(); ctext(c, 'FLOOR 9', 256, 120, 122, RED); [(c.set_source_rgb(*q), c.move_to(256, 340), c.arc(256, 340, 120, a, b), c.fill()) for q, a, b in ((RED, 0, 2.2), (GOLD, 2.2, 4.4), (rgb('4F9BE8'), 4.4, 6.2832))]
def s_meet(t, u, d): rays(c1='234C9A', c2='4F8FE0', t=t * .5); person(T(0, 0, -.25), t, **{**BOSSY, **dict(hands=((.27, 1.18, .30), (-.27, 1.18, .30)), mouth='yell' if talk(meet, t) else 'wobble', brow=1.1, by=8, eye=.95, tear=True, nod=-.05)}); paper(T(0, 1.05, .16) @ RX(-.1), 'chart', chart, .50, .50, 512); return shot((0, 1.55, 2.5 - .2 * u), (0, 1.36, -.2), 34, t, BURST, .008, hh=0)
def beam(): K.pic('beam', lambda c: (lambda g: ([g.add_color_stop_rgba(k, 1, .95, .7, a) for k, a in ((0, .75), (.7, .45), (1, 0))], c.set_source(g), c.paint()))(cairo.RadialGradient(256, 256, 10, 256, 256, 250)), T(0, 1.55, -1.14) @ S(1.5), 512, 512, 1.0)
def s_copeyes(t, u, d): put('box', T(0, 1.4, -2) @ S(9, 7, .1), rgb('2A1A20')); cop(T(0, 0, -.25), 1.0, mouth='flat', brow=-.8, eye=.55, nod=.04); return cam((0, 1.56, 1.75 - .55 * ease(u / d)), (0, 1.56, -.2), 32, t, NOIR, hh=0)
def s_cooked(t, u, d): cabin(sides=False); beam(); G(t, P=(0, 0, -.45), mouth='wobble', brow=1.1, by=8, eye=1.25, sweat=True, look_=(math.sin(t * 13) * .9, 0), hands=((.13, 1.12, .28), (-.13, 1.12, .28))); return shot((0, 1.52, 2.0 - .25 * u), (0, 1.42, -.45), 34, t, dict(NOIR, sun=(.0, .4, 1), sunc=(.70, .62, .44)), .006, hh=.1)
def s_crack(t, u, d): cabin(sides=False); beam(); G(1.0, P=(0, 0, -.45), mouth='grit', brow=1.2, by=10, eye=1.30, sweat=True, tilt=.03 * math.sin(t * 60), hands=((.13, 1.12, .28), (-.13, 1.12, .28))); return cam((0, 1.56, 1.15 - .62 * ease(u / d) + .006 * math.sin(t * 80)), (0, 1.56, -.45), 34, t, dict(NOIR, sun=(.0, .4, 1), sunc=(.70, .62, .44)), hh=0)
def s_conf(t, u, d): rays(c1='C8362F', c2='FF9A3C', t=t); G(t, P=(0, 0, -.25), mouth=yell(t), brow=1.2, by=10, eye=1.2, tear=True, hands=((.44, 1.55, .15), (-.44, 1.55, .15)), nod=-.05); return shot((0, 1.62, 2.4 - .45 * ease(u / d)), (0, 1.52, -.25), 36, t, BURST, .022, hh=0)
def s_ifart(t, u, d): rays(c1='C8362F', c2='FF9A3C', t=t); G(t, P=(0, 0, -.25), mouth='yell', brow=1.2, by=10, eye=1.2, tear=True, hands=((.50, 1.62, .12), (-.50, 1.62, .12)), nod=-.10); return shot((0, 1.62, 1.65), (0, 1.54, -.25), 36, t, BURST, .035, hh=0)
CREW = dict(mood='flat', brow=0.0, still=True)
def crew(t, eye=1.0, look=None, **k): folks(t, eye=eye, look=look, skip=('kid', 'gal'), mood=k.get('mood', 'flat'), brow=k.get('brow', 0), still=True); cop(T(.42, 0, .62) @ RY(-.35), 1.0, **{**dict(mouth='flat', brow=.2, eye=1.0, yaw=-.35), **k.get('cop', {})}); hound(T(-.62, 0, .78) @ RY(.5) @ S(.95), 1.0, eye=1.0, brow=.3, wag=0)
def s_all(t, u, d):
    """Nobody says a word."""
    cabin(hole=True); crew(t, 1.1, (0, .5)); G(1.0, P=(-.10, 0, .30), mouth='smile', brow=1.2, by=8, eye=1.15, hands=((.40, 1.28, .15), (-.40, 1.28, .15))); return cam((0, 1.5, 5.4 - .1 * u), (0, 1.40, 0), 34, t, LIFT, hh=0)
def s_copsays(t, u, d): put('box', T(0, 1.4, -2) @ S(9, 7, .1), PANEL); [put('soft', T(-1.6 + 1.1 * i, 1.6, -1.93) @ S(.95, 2.6, .05), mix(PANEL, WHITE, .10)) for i in range(4)]; cop(T(0, 0, -.25), 1.0, mouth='open' if talk(butt, t) else 'flat', brow=.3, eye=.95, hands=((.30, .8, .1), (-.30, .8, .1))); return cam((0, 1.58, 1.9), (0, 1.50, -.2), 34, t, LIFT, hh=0)
def buttons(lit):
    def d(c):
        c.set_source_rgb(*rgb('D8DCE6')); c.paint()
        for n in range(40):
            x, y = 76 + 120 * (n % 4), 60 + 106 * (9 - n // 4); on = n < lit; c.arc(x, y, 44, 0, 7); c.set_source_rgb(*(rgb('FF9A1F') if on else rgb('8A90A0'))); c.fill(); c.arc(x, y, 35, 0, 7); c.set_source_rgb(*(rgb('FFF2B0') if on else WHITE)); c.fill(); ctext(c, str(n + 1), x, y + 14, 40, INK)
    return d
def panel(M, lit=40, w=1.0): h = w * 1080 / 512; put('soft', M @ S(w * 1.12, h * 1.06, .06), BRASS); K.pic(('btn', lit), buttons(lit), M @ T(0, 0, .035) @ S(w, h, 1), 512, 1080, .8)
def s_panel(t, u, d): put('box', T(0, 1.4, -.2) @ S(9, 7, .1), PANEL); panel(T(0, 1.55, 0), 40, .92); k = u / d; return shot((0, 1.18 + .45 * k, 3.4 - .5 * k), (0, 1.18 + .45 * k, 0), 34, t, LIFT, .008, hh=.1)
def s_you(t, u, d): k = back(ramp(u, 0, .12)); put('box', T(0, 1.4, -2) @ S(9, 7, .1), rgb('8A2A3A')); [person(T(x, y, z), t, **{**q, **dict(mouth=yell(t + i * .1), brow=-.5, by=10, eye=1.25)}) for i, (q, x, y, z) in enumerate(((BOSSY, -.33, .0, -.3), (CROWD[4], .36, .02, -.42), (CROWD[3], 0, .30, -1.0)))]; H_ = person(T(.02, -.28, .05), t, **{**OLDLADY, **dict(mouth=yell(t + .3), brow=-.6, by=10, eye=1.2)}); specs(H_); return shot((0, 1.52, 3.1 - .45 * k), (0, 1.42, -.2), 36, t, BURST, .025, hh=0)
def s_corner(t, u, d):
    """All of them against one wall, and he alone against the other."""
    cabin(hole=True)
    for i, (q, x, z) in enumerate(((BOSSY, -.62, -.10), (OLDLADY, -.98, .35), (CROWD[3], -1.0, -.75), (CROWD[4], -.62, -.80), (COPLOOK, -.38, .42))): fn = cop if q is COPLOOK else person; H_ = fn(T(x, 0, z) @ RY(.35) @ RZ(.07), 1.0, **{**q, **dict(mouth='sad', brow=.5, eye=.85, yaw=.6, hands=((.12, 1.42, .26), (-.26, .8, .1)))}); q is OLDLADY and specs(H_)
    hound(T(-.60, 0, .95) @ RY(1.0) @ S(.9), 1.0, eye=.7, wag=0); G(1.0, P=(.78, 0, .20), mouth='flat', brow=1.0, by=6, eye=1.1, look_=(.0, 0), hands=((.12, .92, .24), (-.12, .92, .24))); return cam((-.10, 1.5, 5.4), (-.10, 1.38, 0), 34, t, LIFT, hh=0)
def s_doors(t, u, d):
    """The doors open. A wall with a 2 on it, and nobody."""
    k = ease(ramp(t, floor_.t0 - .10, floor_.t0 + .55)); put('box', T(0, 1.4, -3) @ S(9, 7, .1), rgb('BFD8C8')); put('box', T(0, -.05, -1.5) @ S(9, .1, 4), rgb('8A8F9E')); K.pic('two', lambda c: ctext(c, '2', 256, 400, 420, rgb('2F6FC0')), T(0, 1.45, -2.93) @ S(1.4), 512, 512, .3); [put('soft', T(s * (.36 + .70 * k), 1.12, 0) @ S(.72, 2.24, .06), METAL) for s in (1, -1)]; [put('box', T(s * 1.35, 1.4, .06) @ S(1.3, 3.2, .1), PANEL) for s in (1, -1)]; put('box', T(0, 2.75, .06) @ S(4, 1.0, .1), PANEL); put('soft', T(0, 2.52, .13) @ S(.62, .34, .06), INK); v = max(0, t - floor_.t0 - .62); w = v > .28; person(T(1.5 * ease(ramp(v, .55, 1.0)), 0, -1.3), t, **{**CROWD[7], **dict(mouth='smile' if not w else 'wobble', brow=0 if not w else .9, by=0 if not w else 10, eye=1.0 if not w else 1.28, feet=FEET(t * 14, .1, .06) if v > .55 else ((.11, 0, 0), (-.11, 0, 0)))}); K.pic('ind2', lambda c: ctext(c, '2', 256, 200, 210, rgb('FF6A2A')), T(0, 2.52, .165) @ S(.58, .30, 1), 512, 264, 1.0); return cam((0, 1.62, 5.4), (0, 1.52, 0), 34, t, LIFT, hh=.1)
def s_grin(t, u, d):
    """It was him the whole time."""
    cabin(); put('soft', T(0, .10, .55) @ S(.62, .20, .50), rgb('4F6FD0')); q = abs(math.sin(u * 9)); h = (-.255 - .035 * q, .50, .17); put('box', T(-.56, .70, .60) @ S(.10, 1.5, .10), BRASS); panel(T(-.47, .92, .56) @ RY(.25), 40, .27); baby(T(.03, .20, .55) @ S(1.25), 1.0, mouth='grin' if u > .20 else 'flat', eye=.8, brow=-.6, hands=((.17, .30, .14), h), look_=(0, 0) if u > .2 else (-.8, -.1)); return cam((-.10, 1.05, 3.45 - .30 * ease(u / d)), (-.10, .80, .5), 34, t, LIFT, hh=.05)
SHOTS_ = [(0, s_fart), (one.at(6) - .06, s_packed), (who.t0 - .06, s_who), (fall.t0 - .05, s_shake), (fall.at(3) - .06, s_fall), (sick.t0 - .06, s_nobody), (sick.at(2) - .06, s_point), (dog_.t0 - .06, s_dogin), (dog_.at(4) - .06, s_sniff), (old.t0 - .06, s_old), (baby_.t0 - .06, s_plant), (baby_.at(4) - .06, s_baby), (meet.t0 - .06, s_meet), (look_at.t0 - .06, s_copeyes), (look_at.at(6) - .06, s_cooked), (look_at.at(8) - .04, s_crack), (conf.t0 - .06, s_conf), (conf.at(4) - .04, s_ifart), (conf.t1 + .10, s_all), (butt.t0 - .10, s_copsays), (butt.at(2) - .06, s_panel), (you_.t0 - .08, s_you), (you_.t1 + .22, s_doors), (floor_.at(2) - .20, s_corner), (floor_.at(6) - .06, s_grin)]
def clock(f):
    def g(t, u, d): TN[0] = t; return f(t, u, d)
    g.__name__ = f.__name__; return g
play([(a, clock(f)) for a, f in SHOTS_], TOTAL)
if __name__ == '__main__': main('gg120')
