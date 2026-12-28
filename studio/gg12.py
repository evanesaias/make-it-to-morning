"""GG12, The Sick Day: he calls in sick, says "two weeks" to the wrong question, and walks into his own funeral in the break room. python3 gg12.py sheet"""
import gg_base as GB
from gg_freeze import *
import script_gg12 as SC
DEEP = {k for k, q, _ in SC.LINES if q == 'deep'}
HOLD = dict(cough2=.2, bad2=.30, soup2=.34, card2=.34, long2=.42, staple=.42, walk2=.50, room2=.45, sit2=.22, sand=.12, boss2=.42, words2=.40, speech2=.40, cry=.16, job=.10, job2=1.25, cough=.30)
GAP = dict(cough=.16, staple=.20, walk2=.10, words2=.30, long2=.12, boss2=.10, job2=.14)
PLAN = [(k, GAP.get(k, .03), HOLD.get(k, .04)) for k, _, _ in SC.LINES]; L, TOTAL = timeline('gg12', PLAN, .03); TOTAL = round(TOTAL * 30) / 30
def w(key, word, n=0): return [a for q, a, _ in L[key].words if word in q.lower()][n]
CH += caption_chunks(L); HOT |= {'SICK.', 'SOUP', 'CARD.', 'LINDA', 'STAPLER', 'COFFEE,', 'F*CKING', 'G*DDAMN', 'BREAK', 'FLOWERS,', 'PHOTO,', 'BADGE.', 'SANDWICHES.', 'CRYING,', 'P*SSED,', 'FORTY', 'SANDWICH.', 'JOB', 'OPEN', 'QUIET,', 'WORDS?', 'BEST'}
class Voice(dict):
    def get(s, q, d=None): o = next((o for o in reversed(L.values()) if o.t0 - .04 <= TN[0]), None); return rgb('FF4A3A') if o and o.who == 'deep' else d
GB.COL = Voice()
def says(key, t, r=18): return any(a <= t <= b for _, a, b in L[key].words) and math.sin(t * r) > -.3
BED = dict(ROOM, sun=(.35, .70, .85)); OFF = dict(sun=(.25, .70, .90), sunc=(.44, .44, .42), ambs=(.62, .64, .68), ambg=(.46, .46, .50), fogd=0); SAD = dict(sun=(-.2, .70, .90), sunc=(.34, .36, .44), ambs=(.50, .52, .64), ambg=(.36, .36, .46), fogd=0); FUN = dict(sun=(.20, .70, .90), sunc=(.44, .40, .36), ambs=(.62, .60, .64), ambg=(.46, .42, .46), fogd=0)
BOSS = dict(BOSSY, style='bald', stache=True, wide=1.18, tie='EE3B3B'); LINDA = dict(skin='F4C6A0', hair='B8432E', top='8A5AC0', legs='4A3A6A', style='bun', skirt=True); SAND = dict(skin='EBC09A', hair='5A3A28', top='F0A030', legs='4A4E62', style='curl', wide=1.22)
MATES = [CROWD[1], CROWD[2], CROWD[4], CROWD[6], CROWD[7], CROWD[0]]
SIT = dict(hip=.60, feet=((.12, 0, .40), (-.12, 0, .40)))
# ---------- places ----------
def bedroom():
    room(rgb('F2C48A'), rgb('B9794A'), -2.2); put('box', T(-1.15, 2.05, -2.12) @ S(1.1, 1.2, .06), WHITE); put('box', T(-1.15, 2.05, -2.08) @ S(.96, 1.06, .04), rgb('8FD0F0'), .5); put('box', T(-1.15, 2.05, -2.05) @ S(.04, 1.06, .03), WHITE); bed(T(0, 0, -1.75), rgb('4F8FE8'), 1.7)
def inbed(t, **k): return you(T(0, .10, -.70), t, **{**SIT, **dict(lean=0, hands=((.30, 1.42 - .10, .13), (-.24, .78, .26))), **k})
def phone_(M=T(.262, 1.52, -.60)): handset(M @ RZ(-.12) @ RY(1.25) @ S(1.15))
def office(z=-2.4, desks=True):
    room(rgb('C9D6E0'), rgb('7A8494'), z); [put('box', T(x, 1.0, z + .07) @ S(1.5, 1.5, .05), rgb('A9B8C6')) for x in (-1.7, 0, 1.7)]; [put('box', T(x, 3.2, z + .9) @ S(1.0, .05, .4), WHITE, .9) for x in (-1.1, 1.1)]
def desk_(x, z, w=1.1): put('soft', T(x, .72, z) @ S(w, .06, .55), WOOD); [put('box', T(x + s * w * .42, .36, z) @ S(.06, .70, .46), WOOD_D) for s in (1, -1)]
def pc(x, z, ry=math.pi): laptop(T(x, .75, z) @ RY(ry) @ S(.62))
def flowers(M, s=1.0, n=9, seed=1):
    M = M @ S(s); put('taper', M @ T(0, .14, 0) @ RX(math.pi) @ S(.22, .28, .22), rgb('F4F1EA')); r = np.random.default_rng(seed); C_ = [rgb(c) for c in ('F08AC0', 'FBF7EE', 'FFC533', 'C98AE8')]
    for i in range(n): a = i * 2.4; q = .05 + .045 * math.sqrt(i); p = (q * math.cos(a) * 1.3, .42 + .12 * (1 - i / n) + .05 * r.random(), q * math.sin(a)); put('cyl', M @ along((0, .22, 0), p, .010), rgb('3FA34D')); [put('ball', M @ T(p[0] + .035 * math.cos(b), p[1] + .035 * math.sin(b), p[2] + .02) @ S(.032), C_[i % 4]) for b in np.arange(5) * 1.2566]; put('ball', M @ T(p[0], p[1], p[2] + .045) @ S(.024), rgb('F2A02E'))
def badge(c, name='GREG', w=512, h=640):
    """His staff photo: caught in the middle of a sneeze that never came."""
    c.set_source_rgb(*rgb('9FB6C8')); c.paint(); c.set_source_rgb(*ROBE); c.move_to(70, h); c.curve_to(90, h - 170, 420, h - 170, 442, h); c.fill(); c.save(); c.translate(72, 92); c.scale(.72, .72); c.rotate(.06); c.arc(256, 256, 238, 0, 7); c.set_source_rgb(*SKIN); c.fill()
    [(c.arc(x, y, r, 0, 7), c.set_source_rgb(*HAIR), c.fill()) for x, y, r in ((60, 110, 62), (120, 40, 66), (205, 6, 70), (300, 0, 66), (385, 36, 70), (452, 110, 58), (330, -60, 44), (150, -50, 38))]; c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for s, e in ((-1, .20), (1, .62)):
        x, y = 256 + s * 84, 226; c.save(); c.translate(x, y); c.scale(1, e); c.arc(0, 0, 50, 0, 7); c.restore(); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke(); c.arc(x + 22, y - 8 * (s > 0), 9 if s < 0 else 15, 0, 7); c.fill()
    [(c.move_to(256 + s * 40, 150 - 22 * s), c.line_to(256 + s * 140, 140 - 34 * s), c.set_source_rgb(*HAIR), c.set_line_width(26), c.stroke()) for s in (-1, 1)]; c.save(); c.translate(256, 392); c.rotate(-.16); c.scale(74, 40); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(*rgb('7A1F2B')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(11); c.stroke(); c.save(); c.translate(292, 424); c.scale(30, 40); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(*rgb('FF7C93')); c.fill(); c.arc(256, 308, 40, 0, 7); c.set_source_rgb(*mix(SKIN, RED, .22)); c.fill(); c.restore()
def photo(M, s=1.0): put('soft', M @ S(.68 * s, .84 * s, .05), INK); K.pic('badge', badge, M @ T(0, 0, .03) @ S(.58 * s, .725 * s, 1), 512, 640, .35); put('soft', M @ T(.27 * s, .36 * s, .035) @ RZ(-.75) @ S(.36 * s, .07 * s, .01), INK)
def banner(c): c.set_source_rgb(*rgb('FFF1C8')); c.paint(); ctext(c, 'HAPPY BIRTHDAY', 512, 92, 92, rgb('F08AC0')); c.set_source_rgb(*INK); c.set_line_width(12); c.move_to(150, 62); c.line_to(880, 58); c.stroke(); ctext(c, 'BYE, GREG', 512, 222, 138, INK)
def breakroom(z=-2.6):
    room(rgb('BFCBB4'), rgb('8A8F9A'), z); put('soft', T(-1.75, .95, z + .45) @ S(.85, 1.9, .7), rgb('EE4A4A')); put('box', T(-1.75, 1.15, z + .82) @ S(.62, 1.1, .02), rgb('CDEBFA'), .5); [put('soft', T(-1.98 + .15 * i, .75 + .26 * j, z + .85) @ S(.09, .16, .03), [GOLD, rgb('4F9BE8'), rgb('6BC84F')][(i + j) % 3]) for i in range(4) for j in range(4)]
    put('soft', T(1.75, .45, z + .45) @ S(1.2, .9, .7), rgb('D9C8A8')); put('soft', T(1.6, 1.08, z + .45) @ S(.58, .34, .42), rgb('3A3F4E')); put('box', T(1.52, 1.08, z + .67) @ S(.36, .22, .01), rgb('8FE0A0'), .5)
    put('soft', T(0, 2.75, z + .10) @ RZ(.02) @ S(2.25, .62, .02), rgb('FFF1C8')); K.pic('ban', banner, T(0, 2.75, z + .125) @ RZ(.02) @ S(2.2, .58, 1), 1024, 270)
def altar(z=-2.0): put('soft', T(0, .50, z) @ S(1.25, 1.0, .5), rgb('F6F2EA')); photo(T(0, 1.46, z)); flowers(T(-.52, .99, z + .05), .9); flowers(T(.52, .99, z + .05), .9, 9, 4); put('soft', T(0, .72, z + .26) @ S(.9, .24, .02), WHITE); K.pic('had', lambda c: ctext(c, 'HE HAD SOUP', 300, 104, 88, INK), T(0, .72, z + .275) @ S(.86, .22, 1), 600, 150)
def lectern(x, z): put('soft', T(x, .55, z) @ S(.62, 1.1, .36), WOOD_D); put('soft', T(x, 1.12, z) @ RX(.25) @ S(.70, .05, .42), WOOD); put('cyl', T(x + .16, 1.24, z + .08) @ S(.010, .24, .010), INK); put('ball', T(x + .16, 1.38, z + .10) @ S(.035), INK)
def folding(x, z, ry=0): chair(T(x, 0, z) @ RY(ry), rgb('6A7080'))
def sandwich(M, s=1.0): M = M @ S(s); put('soft', M @ T(0, -.045, 0) @ S(.26, .05, .15), rgb('F2D09A')); put('soft', M @ T(0, -.012, 0) @ S(.27, .022, .16), rgb('6BC84F')); put('soft', M @ T(0, .008, 0) @ S(.25, .022, .15), rgb('F08A7A')); put('soft', M @ T(0, .045, 0) @ S(.26, .055, .15), rgb('E0B070'))
def seated(fn, x, z, t, **k): folding(x, z); return fn(T(x, -.08, z + .02), t, **{**dict(hip=.60, feet=((.12, .08, .40), (-.12, .08, .40)), hands=((.16, .72, .34), (-.16, .72, .34))), **k})
def P(q): return lambda M, t, **k: person(M, t, **{**q, **k})
def stapler(M): put('soft', M @ T(0, .02, 0) @ S(.34, .035, .09), INK); put('soft', M @ T(-.01, .085, 0) @ RZ(.16) @ S(.34, .06, .085), RED); put('ball', M @ T(-.15, .055, 0) @ S(.045), INK)
# ---------- shots ----------
def s_call(t, u, d): bedroom(); k = u > w('call', 'call') - .08; phone_() if k else None; inbed(t, eye=.45 if not k else .85, brow=.1, mouth='smile' if k else 'flat', nod=0 if k else .10, hands=((.30, 1.32, .13) if k else (.24, .78, .26), (-.24, .78, .26))); put('soft', T(-.10, .72, -.05) @ S(.24, .05, .10), INK); return shot((0, 1.65, 3.0 - .30 * u), (0, 1.32, -.6), 34, t, BED, hh=.4)
def s_cough(t, u, d): bedroom(); k = max(0, 1 - abs(u - .35) / .16); inbed(t, eye=.10 if k > .2 else .8, mouth='open' if k > .2 else 'flat', brow=.7, nod=.16 * k, hands=((.30, 1.32, .13), (-.05, 1.30 + .02 * k, .30))); phone_(); return shot((0, 1.66, punch(u, 1.9, 1.35)), (0, 1.58, -.6), 34, t, BED, .010 * k, hh=.1)
def bosscall(t, key, light, **k): office(); desk_(0, -.35, 1.5); flowers(T(-.52, .75, -.35), .5, 6); pc(.48, -.35, math.pi + .3); H_ = person(T(0, .0, -.95), t, **{**BOSS, **dict(hip=.72, hands=((.28, 1.42, .14), (-.24, .80, .42)), mouth='open' if says(key, t) else 'flat'), **k}); handset(at_(H_, .235, -.06, .02) @ RZ(-.12) @ RY(1.25) @ S(1.15)); return H_
def at_(H_, x, y, z): return H_ @ T(x, y, z)
def s_boss1(t, u, d): bosscall(t, 'bad', OFF, brow=.7, eye=1.15); return shot((0, 1.62, 2.1 - .15 * u), (0, 1.42, -.9), 34, t, OFF, hh=.3)
def s_goes(t, u, d): bedroom(); inbed(t, eye=1.0, look_=(math.sin(t * 9), 0), brow=.4, mouth='flat'); phone_(); return shot((0, 1.62, 1.9), (0, 1.52, -.6), 34, t, BED, hh=.2)
def s_yeah(t, u, d): bedroom(); inbed(t, eye=.62, brow=1.0, mouth='sad', nod=.05 * math.sin(t * 6)); phone_(); return shot((0, 1.66, punch(u, 1.35, .90)), (0, 1.37, -.6), 34, t, dict(BED, ambs=(.52, .50, .58)), hh=.05)
def porch(): yard()
def steam(x, y, z, t, i=0): [put('ball', T(x + .03 * math.sin(t * 3 + i + q * 5), y + .30 * ((t * .6 + q + i * .37) % 1), z) @ S(.028 * (1 - ((t * .6 + q + i * .37) % 1) * .6)), WHITE, .7) for q in (0, .5)]
HX, HZ_ = -3.6, -4.55
def door_(): put('box', T(HX, 1.22, -5.36) @ S(.94, 2.0, .16), INK); put('box', T(HX - .60, 1.22, -5.02) @ RY(.25) @ S(.06, 1.98, .85), rgb('3F6FD8'))
def s_soup(t, u, d): porch(); door_(); you(T(HX, .13, -5.02), t, eye=1.1, brow=.6, nod=.24, look_=(0, -1), mouth='flat', hands=((.26, .8, .06), (-.26, .8, .06))); soup(T(HX, .13, -4.25) @ S(1.5)); steam(HX, .32, -4.25, t); return shot((HX, 1.95, -.15 - .25 * u), (HX, .98, -4.8), 34, t, FRONT, hh=.3)
def s_soups(t, u, d):
    porch(); door_(); you(T(HX, .13, -5.02), t, eye=1.25, brow=1.0, by=8, mouth='open', hands=((.36, 1.15, .16), (-.36, 1.15, .16)))
    n = 0
    for z, m in ((-4.45, 3), (-3.95, 4), (-3.40, 4)):
        for i in range(m): k = back(ramp(u, .02 * n, .02 * n + .12)); k > .02 and soup(T(HX + (i - (m - 1) / 2) * .46, .14 if z < -3.7 else .03, z) @ S(1.35 * max(.05, k)), spoon=False); steam(HX + (i - (m - 1) / 2) * .46, .30, z, t, n); n += 1
    return shot((HX, 2.25, punch(u, -.5, -.9)), (HX, .98, -4.5), 34, t, FRONT, .006, hh=.2)
def cardpic(zoom):
    def d(c):
        c.set_source_rgb(*rgb('FFFDF4')); c.paint(); c.set_source_rgb(*rgb('F08AC0')); c.set_line_width(14); c.rectangle(16, 16, 992, 1008); c.stroke()
        if zoom: [ctext(c, s, 512, y, z, q) for s, y, z, q in (('I NEVER LIKED', 230, 130, INK), ("YOUR A**.", 380, 150, RED), ('BUT DAMN.', 560, 160, INK), ('- LINDA', 740, 96, rgb('8A5AC0')))]
        else:
            ctext(c, 'GET WELL', 512, 190, 170, RED); ctext(c, 'GREG', 512, 340, 150, RED)
            for s, x, y, a, q in (('who is this?  dave', 360, 465, -.04, '2F6AB8'), ('eat the soup. - bob', 650, 575, .03, '2FA35A'), ('can i have your chair?', 440, 690, -.02, 'E0762E'), ('ok. steve', 790, 800, -.06, '8A5AC0'), ('HAPPY BIRTHDAY', 370, 905, .03, 'B8323F')): c.save(); c.translate(x, y); c.rotate(a); ctext(c, s, 0, 0, 74, rgb(q)); c.restore()
    return d
def s_card(t, u, d): put('box', T(0, 1.4, -.4) @ S(9, 9, .1), rgb('F2C48A')); paper(T(0, 1.82, 0) @ RZ(-.04), 'gw', cardpic(0), 1.02, 1.02, 1024); return shot((0, 1.55, punch(u, 3.8, 3.35) - .1 * u), (0, 1.46, 0), 34, t, RAY, hh=.15)
def s_linda(t, u, d): office(); desk_(0, -.30, 1.3); q = .03 * math.sin(t * 23); person(T(0, 0, -.90), t, **{**LINDA, **dict(hip=.72, lean=.12, hands=((.24, .80, .42), (-.10 + q, .84, .46)), nod=.20, look_=(0, -.7), brow=-.9, eye=.8, mouth='flat')}); put('box', T(-.05, .76, -.30) @ S(.42, .01, .30), WHITE); put('cyl', along((-.10 + q, .78, -.40), (-.16 + q, 1.02, -.46), .012), RED); return shot((0, 1.66, 2.0 - .2 * u), (0, 1.36, -.8), 34, t, OFF, hh=.2)
def s_wrote(t, u, d): put('box', T(0, 1.4, -.4) @ S(9, 9, .1), rgb('8A5AC0')); paper(T(0, 1.86, 0) @ RZ(.04), 'gwz', cardpic(1), 1.0, 1.0, 1024); return shot((0, 1.55, punch(u, 3.8, 3.15)), (0, 1.46, 0), 34, t, RAY, hh=.1)
def s_quiet(t, u, d): bosscall(t, 'long', SAD, brow=1.0, eye=.75, nod=.14, look_=(0, -.5), sweat=False); return shot((0, 1.62, 2.2 - .15 * u), (0, 1.42, -.9), 34, t, SAD, hh=.3)
def s_howlong(t, u, d): bosscall(t, 'long', SAD, brow=1.1, eye=1.05, tear=True); return shot((0, 1.60, punch(u, 1.25, .95)), (0, 1.52, -.95), 34, t, SAD, hh=.08)
def beach(c):
    c.set_source_rgb(*rgb('8FE0FF')); c.paint(); c.set_source_rgb(*rgb('3FA0E0')); c.rectangle(0, 300, 640, 120); c.fill(); c.set_source_rgb(*rgb('F6DC9A')); c.rectangle(0, 400, 640, 200); c.fill(); c.set_source_rgb(*GOLD); c.arc(500, 120, 66, 0, 7); c.fill(); c.set_source_rgb(*RED); c.arc(230, 300, 170, math.pi, 0); c.fill(); c.set_source_rgb(1, 1, 1); c.move_to(230, 130); c.curve_to(170, 170, 160, 250, 172, 300); c.line_to(288, 300); c.curve_to(300, 250, 290, 170, 230, 130); c.fill(); c.set_source_rgb(*WOOD_D); c.rectangle(224, 300, 12, 200); c.fill(); ctext(c, 'PTO', 470, 270, 120, INK)
def s_think(t, u, d): bedroom(); inbed(t, eye=1.0, brow=.3, look_=(-.7, .8), mouth='smile'); phone_(); k = back(ramp(u, .02, .2)); M = T(-.06, 2.16, -.55) @ S(max(.05, k)); put('ball2', M @ S(.50, .40, .05), WHITE, .9); K.pic('beach', beach, M @ T(0, 0, .06) @ S(.62, .52, 1), 640, 540, .5); [put('ball2', T(-.30 + .06 * i, 1.86 - .08 * i, -.46) @ S(.045 - .012 * i), WHITE, .9) for i in range(2)]; return shot((0, 1.76, 2.9), (0, 1.62, -.6), 34, t, BED, hh=.2)
def s_two(t, u, d): bedroom(); q = says('long2', t); inbed(t, eye=.95, brow=.2, mouth='grin' if not q else 'open', hands=((.30, 1.32, .13), (-.22, 1.10, .36))); phone_(); soup(T(-.22, 1.13, -.32), spoon=True); return shot((0, 1.66, punch(u, 1.95, 1.45)), (0, 1.52, -.6), 34, t, BED, hh=.06)
def s_staple(t, u, d):
    office(); a = L['staple'].t1 - .28 - (t - u); k = ramp(u, a - .32, a)
    for i, (x, z, q) in enumerate(((-.78, -1.5, 0), (.02, -1.9, 1), (.80, -1.5, 2))): person(T(x, 0, z), 1.0, **{**MATES[q], **dict(eye=1.25, brow=1.0, by=8, mouth='open', breath=False, hands=((.26, .9, .16), (-.26, .9, .16) if q != 1 else (-.18, 1.25, .30)))})
    y = lerp(1.30, .01, k * k); b = .10 * math.exp(-max(0, u - a) * 9) * abs(math.cos((u - a) * 22)) if u > a else 0; stapler(T(-.02, y + b, -.70) @ RY(.5) @ RZ(2.2 * k if k < 1 else 0) @ S(1.5)); return shot((0, 1.45, 2.4), (0, 1.02, -1.2), 34, t, OFF, .02 * (0 < u - a < .15), hh=.2)
def s_walk(t, u, d): office(-3.4); [person(T(x, 0, -2.6), 1.0, **{**MATES[i], **dict(yaw=.5 if x < 0 else -.5, eye=1.2, brow=.9, mouth='flat')}) for i, x in ((0, -.95), (3, .95))]; f = u / d; you(T(0, .03 * abs(math.sin(t * 8)), lerp(-2.4, -.7, f)), t, feet=FEET(t * 8, .18, .09), hands=((.28, 1.12, .30), (-.34, .85, .18 * math.sin(t * 8))), lean=-.06, mouth='grin', eye=.85, brow=-.1, tilt=.09 * math.sin(t * 4)); z = lerp(-2.4, -.7, f); mug(T(.28, 1.20, z + .32) @ S(1.3)); return shot((0, 1.45, 2.5), (0, 1.30, -1.2), 34, t, OFF, hh=.4)
def s_great(t, u, d): rays('F2A02E', 'FFD96A', t); H_ = you(T(0, 0, -.25), t, mouth='grin', eye=.8, brow=-.2, hands=((.34, 1.38, .2), (-.30, .9, .1)), tilt=.08 * math.sin(t * 7)); mug(T(.34, 1.47, -.03) @ S(1.4)); return shot((0, 1.58, punch(u, 2.3, 1.75)), (0, 1.48, -.25), 34, t, RAY, hh=0)
def rows(t, n0=0, **k): [seated(P(MATES[(i + 3 * j + n0) % 6]), x, z, t, **{**dict(nod=.16, eye=.6, brow=.8, mouth='sad', look_=(0, -.6)), **k}) for j, z in enumerate((-.7,)) for i, x in enumerate((-.72, 0, .72))]
def s_funeral(t, u, d):
    breakroom(); altar(); q = back(ramp(u, 0, .14))
    for i, x in enumerate((-.78, .78)): folding(x, -.55, math.pi); person(T(x, -.08, -.57) @ RY(math.pi), t, **{**MATES[i * 2], **dict(hip=.60, feet=((.12, .08, .40), (-.12, .08, .40)), nod=.15)})
    return shot((0, 1.75, lerp(3.6, 2.5, q) - .10 * u), (0, 1.62, -2.0), 34, t, FUN, .010 * (u < .3), hh=.1)
def s_face(t, u, d): breakroom(); H_ = you(T(0, 0, -.7), 1.0, eye=1.28, brow=1.1, by=12, mouth='flat', hands=((.28, 1.12, .30), (-.26, .8, .06)), breath=False); mug(T(.28, 1.20, -.38) @ RZ(-.5) @ S(1.3)); [put('ball', T(.42 + .02 * i, 1.12 - ((u * 2.2 + i * .22) % 1) * .9, -.36) @ S(.022, .05, .022), rgb('5A3520')) for i in range(5)]; return shot((0, 1.6, punch(u, 1.6, 1.15)), (0, 1.52, -.7), 34, t, FUN, hh=.05)
def s_room(t, u, d): breakroom(); altar(); x = lerp(-1.25, -.35, ease(u / d)); return shot((x * .6, 1.6, 1.5), (x, 1.45, -2.2), 34, t, FUN, hh=.3)
def s_flow(t, u, d): breakroom(); altar(); return shot((-.35, 1.50, -.25 - .2 * u), (-.42, 1.25, -2.0), 34, t, FUN, hh=.2)
def s_photo(t, u, d): breakroom(); altar(); return shot((0, 1.55, .15 - .5 * ease(u / d)), (0, 1.34, -2.0), 34, t, FUN, hh=.1)
def s_shit(t, u, d): put('box', T(0, 1.4, -.4) @ S(9, 9, .1), rgb('5A6A7A')); photo(T(0, 1.68, 0) @ RZ(.03), 1.55); return shot((0, 1.5, punch(u, 3.5, 2.75)), (0, 1.42, 0), 34, t, RAY, .006, hh=.05)
def s_sneak(t, u, d): breakroom(); f = ramp(u, 0, d * .85); x = lerp(-1.0, .30, f); [folding(q, -1.15) for q in (-.42, .34)]; you(T(x, -.10, -.75) @ RY(1.35), t, hip=.72, lean=.30, feet=FEET(t * 7, .16, .12), hands=((.14, 1.15, .36), (-.14, 1.15, .36)), eye=1.25, brow=1.0, by=8, mouth='grit', yaw=-1.0, nod=-.1, sweat=True); return shot((0, 1.45, 2.6), (-.02, 1.10, -.8), 34, t, FUN, hh=.3)
def pair_(t, g={}, s={}, stuff=1): breakroom(); [seated(P(MATES[i]), x, -1.9, 1.0, nod=.1, eye=.7, mouth='sad', brow=.8) for i, x in ((2, -.95), (3, .95))]; seated(you, -.36, -.85, t, **{**dict(eye=1.1, brow=.7, mouth='flat', lean=0), **g}); H_ = seated(P(SAND), .38, -.85, t, **{**dict(eye=.8, mouth='flat', hands=((.17, 1.02, .34), (-.17, 1.02, .34))), **s}); stuff and sandwich(T(.38, 1.08, -.44), 1.15); return H_
def s_know(t, u, d): q = says('sit', t) and t > w('sit', 'did') - .05; pair_(t, dict(look_=(.8, 0)), dict(look_=(-.9, 0), yaw=-.45, mouth='open' if q else 'flat')); return shot((0, 1.50, 2.45 - .1 * u), (0, 1.24, -.85), 34, t, FUN, hh=.2)
def s_notreally(t, u, d): breakroom(); seated(you, 0, -.85, 1.0, lean=0, eye=1.0, brow=.1, mouth='open' if says('sit2', t) else 'flat', look_=(.8, 0) if u < d * .55 else (0, 0)); return cam((0, 1.42, punch(u, 1.05, .65)), (0, 1.18, -.83), 34, t, FUN, hh=.05)
def s_sand(t, u, d): q = says('sand', t); breakroom(); H_ = seated(P(SAND), 0, -.85, t, eye=.75, brow=.1, mouth='open' if q else 'flat', look_=(-.4, 0), hands=((.17, .94, .36), (-.17, .94, .36))); sandwich(T(0, 1.0, -.44), 1.2); [sandwich(T(.02 * (-1) ** i, .68 + .11 * i, -.40), 1.0) for i in range(2)]; return shot((0, 1.42, 1.25 - .2 * u), (0, 1.22, -.85), 34, t, FUN, hh=.15)
def s_eulogy(t, u, d): breakroom(); altar(-2.25); person(T(.10, .12, -1.25), t, **{**BOSS, **dict(hands=((.22, 1.10, .24), (-.22, 1.10, .24)), mouth='open' if says('boss', t) else 'wobble', tear=True, brow=1.1, eye=.8, nod=.06 * math.sin(t * 9))}); lectern(.10, -.86); return shot((.05, 1.60, 2.6 - .2 * u), (.08, 1.40, -1.2), 34, t, FUN, hh=.3)
def s_once(t, u, d): rays('27335C', '4F6FD0', t * .4); person(T(0, 0, -.25), t, **{**BOSS, **dict(hands=((.30, .95, .1), (-.06, 1.24, .28)), mouth='open' if says('boss2', t) else 'sad', tear=True, brow=1.1, eye=.85)}); return shot((0, 1.60, punch(u, 2.1, 1.45)), (0, 1.52, -.25), 34, t, RAY, hh=0)
def s_who(t, u, d): breakroom(); altar(-2.25); person(T(.10, .12, -1.25), t, **{**BOSS, **dict(hands=((.52, 1.20, .24), (-.52, 1.20, .24)), mouth='open' if says('words', t) else 'flat', tear=True, brow=.9, eye=1.1, yaw=.4 * math.sin(t * 4))}); lectern(.10, -.86); return shot((.05, 1.62, 2.1), (.08, 1.46, -1.2), 34, t, FUN, hh=.3)
def s_nobody(t, u, d):
    """Nobody has anything to say. Everybody looks somewhere else."""
    breakroom(); Q = [dict(look_=(0, 1), nod=-.25, mouth='flat'), dict(look_=(-1, 0), yaw=-.8, mouth='flat'), dict(look_=(1, 0), yaw=.7, mouth='smile'), dict(look_=(0, -1), nod=.30, mouth='flat'), dict(look_=(0, .9), nod=-.2, mouth='open')]
    for i, (x, z, m) in enumerate(((-.62, -.7, 1), (0, -.7, 2), (.62, -.7, 4), (-.34, -1.6, 3), (.36, -1.6, 5))): seated(P(MATES[m]), x, z, 1.0, breath=False, **{**dict(eye=1.0), **Q[i]})
    return shot((0, 1.75, 2.75 - .12 * u), (0, 1.08, -.9), 34, t, FUN, hh=.1)
def s_twitch(t, u, d): breakroom(); seated(you, 0, -.85, 1.0, lean=0, eye=.75 + .12 * math.sin(t * 40), brow=-1.0, by=-4, mouth='flat'); return cam((0, 1.42, .70 - .35 * ease(u / d)), (0, 1.24, -.83), 34, t, dict(FUN, ambs=(.62, .48, .50)), hh=.03)
def greglect(t, **k): breakroom(); altar(-2.25); H_ = you(T(.10, .12, -1.25), t, **{**dict(hands=((.30, 1.30, .26), (-.30, 1.30, .26)), brow=-.8, eye=1.0, mouth='yell' if math.sin(t * 17) > -.2 else 'open'), **k}); lectern(.10, -.86); return H_
def s_getup(t, u, d): breakroom(); f = ramp(u, .1, d); [seated(P(MATES[i]), x, -.5, t, eye=1.15, brow=.7, mouth='flat', look_=(.0, .3)) for i, x in ((1, -.66), (4, .66))]; you(T(0, .04 * abs(math.sin(t * 9)), lerp(-1.6, -.75, f)), t, feet=FEET(t * 9, .2, .1), hands=((.30, .84, .2 * math.sin(t * 9)), (-.30, .84, -.2 * math.sin(t * 9))), brow=-1.0, eye=.9, mouth='grit', lean=.10); return shot((0, 1.5, 2.3), (0, 1.32, -1.0), 34, t, FUN, hh=.3)
def s_talk(t, u, d): greglect(t, hands=((.30 + .12 * math.sin(t * 11), 1.35 + .10 * math.sin(t * 7), .26), (-.34, 1.30 + .12 * math.sin(t * 9 + 1), .26))); return shot((.05, 1.62, 2.2 - .2 * u), (.10, 1.46, -1.2), 34, t, FUN, hh=.4)
def s_clock(t, u, d): put('box', T(0, 1.4, -.3) @ S(9, 9, .1), rgb('BFCBB4')); clockf(T(0, 1.70, 0) @ S(.72), 10 + .6667 * ease(u / .7)); return shot((0, 1.5, punch(u, 3.6, 3.1)), (0, 1.42, 0), 34, t, RAY, .006, hh=.05)
def chart(n):
    def d(c): c.set_source_rgb(1, 1, 1); c.paint(); ctext(c, 'HANDSOME', 300, 110, 98, INK); c.set_source_rgb(*RED); c.set_line_width(24); c.set_line_cap(cairo.LINE_CAP_ROUND); [(c.move_to(150 + 100 * i, 180), c.line_to(140 + 100 * i, 380), c.stroke()) for i in range(n)]
    return d
def s_handsome(t, u, d): b = w('speech2', 'four') - (t - u); n = 1 if u < b else min(4, 2 + int((u - b) / .16)); breakroom(); you(T(-.36, 0, -1.0), t, mouth='smile', eye=.75, brow=-.3, hands=((.54, 1.46, .22), (-.28, .85, .08)), yaw=.15); [put('cyl', along((.40 + s * .02, 1.0, -1.15), (.40 + s * .30, 0, -1.05), .02), WOOD) for s in (1, -1)]; paper(T(.40, 1.55, -1.10) @ RY(-.12), ('chart', n), chart(n), .74, .56, 600); return shot((.05, 1.60, 2.5 - .15 * u), (.05, 1.38, -1.0), 34, t, FUN, hh=.15)
def s_floor(t, u, d):
    """Linda, flat on her back, two fountains."""
    breakroom(-4.5); H_ = person(T(0, .20, -.30) @ RX(-math.pi / 2), t, **{**LINDA, **dict(mouth='yell', eye=.10, brow=1.1, hands=((.52, 1.05 + .12 * math.sin(t * 14), .06), (-.52, 1.05 - .12 * math.sin(t * 14), .06)), feet=((.11, .02, .10 * abs(math.sin(t * 15))), (-.11, .02, .10 * abs(math.cos(t * 15)))), breath=False)}); p = at(H_, (0, .05, .20))
    for s in (1, -1): [put('ball', T(p[0] + s * (.07 + .42 * v), p[1] + .9 * v - 1.05 * v * v, p[2] - .05 * v) @ S(.030), rgb('7FD6FF'), .5) for i in range(9) for v in [((t * 1.4 + i / 9) % 1)]]
    [put('cyl20', T(x, .008, -1.75) @ S(r, .01, r * .8), rgb('9FE0FF'), .3) for x, r in ((-.46, .30), (.46, .30))]; return shot((0, 3.0, .35), (0, .2, -1.12), 34, t, FUN, .004, hh=.2)
def s_weep(t, u, d): breakroom(); q = .02 * math.sin(t * 20); H_ = seated(P(SAND), 0, -.85, t, eye=.35, brow=1.1, mouth='wobble', tear=True, nod=.18, hands=((.15, 1.16 + q, .32), (-.15, 1.16 + q, .32))); sandwich(T(0, 1.21 + q, -.47) @ RX(.3), 1.2); [put('ball', T(s * .10, 1.20 - ((t * 1.7 + i / 3) % 1) * .5, -.38) @ S(.018, .03, .018), rgb('7FD6FF'), .4) for s in (1, -1) for i in range(3)]; return shot((0, 1.48, .95 - .15 * u), (0, 1.26, -.85), 34, t, FUN, hh=.1)
def duo_(t, g={}, b={}): breakroom(); you(T(-.36, 0, -1.0) @ RY(.75), t, **{**dict(hands=((.10, 1.08, .40), (-.26, .8, .06)), eye=1.05, brow=.5, mouth='flat', yaw=.1), **g}); return person(T(.38, 0, -1.0) @ RY(-.75), t, **{**BOSS, **dict(hands=((.24, 1.0, .20), (-.10, 1.08, .40)), eye=1.0, brow=.5, mouth='flat'), **b})
def s_shake(t, u, d): q = .03 * math.sin(t * 16); duo_(t, dict(hands=((.10, 1.08 + q, .40), (-.26, .8, .06))), dict(hands=((.24, 1.0, .20), (-.10, 1.08 + q, .40)), tear=True)); return shot((0, 1.60, 2.5 - .15 * u), (0, 1.36, -1.0), 34, t, FUN, hh=.2)
def s_eyes(t, u, d): breakroom(); person(T(0, 0, -.9), 1.0, **{**BOSS, **dict(eye=1.05, brow=-.3, mouth='flat', breath=False, tear=u < .4)}); return cam((0, 1.62, .75 - .55 * ease(u / d)), (0, 1.60, -.9), 34, t, FUN, hh=.05)
def s_listen(t, u, d): duo_(t, dict(eye=1.1, brow=.6), dict(mouth='open' if says('job', t) else 'flat', lean=.10, look_=(-.4, 0), brow=.2)); return shot((-.04, 1.62, 1.9 - .12 * u), (.02, 1.50, -1.0), 34, t, FUN, hh=.2)
def offer(c): c.set_source_rgb(1, 1, 1); c.paint(); [ctext(c, s, 300, y, z, q) for s, y, z, q in (('JOB OFFER', 100, 104, INK), ("GREG'S OLD JOB", 215, 62, rgb('6A7080')), ('PAY', 320, 70, INK), ('x 2', 500, 200, rgb('2FA35A')))]
def s_offer(t, u, d): rays('1F6A3A', '6BC84F', t * .6); person(T(0, 0, -.35), t, **{**BOSS, **dict(mouth='open' if says('job2', t) else 'flat', brow=.1, eye=.85, hands=((.30, 1.02, .30), (-.30, 1.02, .30)))}); paper(T(0, 1.06, .04) @ RX(-.1), 'offer', offer, .58, .58, 600); return shot((0, 1.35, punch(u, 3.1, 2.65)), (0, 1.06, -.2), 34, t, RAY, hh=0)
def s_slow(t, u, d): breakroom(); k = u / d; you(T(0, 0, -.9), 1.0, eye=lerp(1.1, .62, ease(k * 1.6)), brow=lerp(.6, -.5, ease(k * 1.6)), mouth='flat' if k < .40 else 'smile' if k < .72 else 'grin', breath=False); return cam((0, 1.63, 1.05 - .40 * ease(k)), (0, 1.44, -.9), 34, t, FUN, hh=.04)
def idcard(c): c.set_source_rgb(1, 1, 1); c.paint(); c.set_source_rgb(*rgb('2F6AB8')); c.rectangle(0, 0, 512, 90); c.fill(); ctext(c, 'STAFF', 256, 70, 74, WHITE); c.save(); c.translate(100, 108); c.scale(.61, .61); c.rectangle(0, 0, 512, 640); c.clip(); badge(c); c.restore(); ctext(c, 'NOT GREG', 256, 598, 104, INK)
def s_newbadge(t, u, d):
    """His new staff card: the same photo."""
    put('box', T(0, 1.4, -.5) @ S(9, 9, .1), ROBE_D); a = .10 * math.exp(-u * 2.0) * math.sin(u * 13); M = T(0, 2.72, 0) @ RZ(a) @ T(0, -1.0, 0); [put('box', M @ T(s * .10, .82, -.02) @ RZ(s * .10) @ S(.06, .95, .01), RED) for s in (1, -1)]; put('soft', M @ T(0, 0, -.02) @ S(.80, .98, .03), WHITE); K.pic('idc', idcard, M @ S(.75, .92, 1), 512, 628); return shot((0, 1.5, punch(u, 3.6, 3.0)), (0, 1.44, 0), 34, t, RAY, hh=.05)
WIDE.update(s_staple=1.35, s_funeral=1.2, s_know=1.25, s_nobody=1.3, s_getup=1.15, s_floor=1.15, s_shake=1.15, s_listen=1.28, s_soups=1.15, s_walk=1.05, s_handsome=1.38, s_great=1.15, s_card=1.05, s_think=1.1, s_sneak=1.15)
o = lambda k: L[k].t0 - .04
SHOTS_ = [(0, s_call), (o('cough'), s_cough), (o('bad'), s_boss1), (w('bad', 'and', 1) - .05, s_goes), (o('bad2'), s_yeah), (o('soup'), s_soup), (o('soup2'), s_soups), (o('card'), s_card), (w('card', 'linda') - .10, s_linda), (o('card2'), s_wrote), (o('long'), s_quiet), (w('long', 'how') - .05, s_howlong), (w('long', 'think') - .20, s_think), (o('long2'), s_two), (o('staple') - .08, s_staple), (o('walk'), s_walk), (w('walk', 'feeling') - .05, s_great), (o('walk2'), s_funeral), (o('room'), s_face), (w('room', 'flowers') - .22, s_flow), (w('room', 'photo') - .18, s_photo), (o('room2'), s_shit), (o('sit'), s_sneak), (w('sit', 'and', 1) - .05, s_know), (o('sit2'), s_notreally), (o('sand'), s_sand), (o('boss'), s_eulogy), (o('boss2'), s_once), (o('words'), s_who), (o('words2') - .18, s_nobody), (w('words2', 'not') - .08, s_twitch), (o('speech'), s_getup), (w('speech', 'talk') - .22, s_talk), (w('speech', 'forty') - .06, s_clock), (o('speech2'), s_handsome), (o('cry'), s_floor), (w('cry', 'sandwich') - .10, s_weep), (o('job'), s_shake), (w('job', 'looks') - .05, s_eyes), (w('job', 'goes') - .10, s_listen), (o('job2'), s_offer), (w('job2', 'dumb') - .12, s_slow), (L['job2'].t1 + .10, s_newbadge)]
def clock(f):
    def g(t, u, d): TN[0] = t; return f(t, u, d)
    g.__name__ = f.__name__; return g
play([(a, clock(f)) for a, f in SHOTS_], TOTAL)
if __name__ == '__main__': main('gg12')
