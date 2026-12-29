"""GG13, The Yawn: one yawn on a bus, and the news cannot stay awake. python3 gg13.py sheet"""
import gg_base as GB
from gg_freeze import *
import script_gg13 as SC
HOLD = dict(look=.45, bus=.95, live=.08, carol=1.15, oh=.62, lost=.10, prof=1.15, damn=.55, cows=1.05, good=.12, you=.60, son=.55, sleep=.45); HOLD['not'] = 1.75
GAP = dict(look=.10, son=1.05, sleep=1.75)
YEND = 1.25
PLAN = [(k, GAP.get(k, .03), HOLD.get(k, .04)) for k, _, _ in SC.LINES]; L, TOTAL = timeline('gg13', PLAN, .03); TOTAL = round((TOTAL + YEND) * 30) / 30
def w(key, word, n=0): return [a for q, a, _ in L[key].words if word in q.lower()][n]
CH += caption_chunks(L); HOT |= {'NOT', 'MAN!', 'YAWNED,', 'BUS!', 'F*CKING', 'ASLEEP!', 'SH*T.', 'CAROL!', 'YAWN.', 'YAWN!', 'G*DDAMMIT.', 'VOLCANO!', 'G*DDAMN', 'NOW.', 'A**HOLE.', 'SLEEP.', 'GOOD.'}
VC = dict(carol='FF9AC8', prof='8FD8FF', greg='7FE0BE')
class Voice(dict):
    def get(s, q, d=None): o = next((o for o in reversed(L.values()) if o.t0 - .04 <= TN[0]), None); c = VC.get(o.who) if o else None; return rgb(c) if c else d
GB.COL = Voice()
def talk(keys, t, r=17): return .9 * max(0, math.sin(t * r)) + .15 if any(a <= t <= b for k in keys.split() for _, a, b in L[k].words) else 0.0
NEWS = dict(sun=(.25, .60, .90), sunc=(.46, .44, .42), ambs=(.64, .64, .70), ambg=(.44, .42, .50), fogd=0); BUSL = dict(sun=(.30, .70, .85), sunc=(.50, .46, .36), ambs=(.66, .64, .62), ambg=(.44, .42, .42), fogd=0); BUSN = dict(sun=(.30, .70, .85), sunc=(.30, .32, .48), ambs=(.44, .46, .66), ambg=(.30, .30, .46), fogd=0)
# ---------- the red bar of the news ----------
BARS = {}
def bar(a, s, t):
    if s not in BARS:
        h = 132; q = cairo.ImageSurface(cairo.FORMAT_RGB24, W, h); c = cairo.Context(q); c.set_source_rgb(*rgb('C8202A')); c.paint(); c.set_source_rgb(1, 1, 1); c.rectangle(0, 0, W, 8); c.fill(); c.rectangle(0, 8, 236, 124); c.fill(); ctext(c, 'LIVE', 118, 92, 84, rgb('C8202A')); c.select_font_face(FONT); c.set_font_size(84); z = c.text_extents(s)[2]; ctext(c, s, 236 + (W - 236) / 2, 94, min(84, 84 * 780 / z), WHITE); q.flush(); BARS[s] = np.frombuffer(q.get_data(), np.uint8).reshape(h, W, 4)[:, :, 2::-1].copy()
    a = a.copy(); a[1540:1672] = BARS[s]; return a
# ---------- places ----------
def studio_(pic_=None, t=0):
    put('box', T(0, -.05, 0) @ S(30, .1, 30), rgb('27335C')); put('box', T(0, 2.2, -1.9) @ S(12, 6, .1), rgb('1F3A7A')); [put('box', T(-1.8 + .6 * i, 2.2, -1.83) @ S(.03, 6, .02), rgb('3F6FD0'), .5) for i in range(7)]; [put('box', T(0, .4 + .6 * i, -1.83) @ S(12, .03, .02), rgb('3F6FD0'), .5) for i in range(7)]
    if pic_: put('soft', T(-.42, 2.18, -1.55) @ S(.86, .92, .06), GOLD); pic_()
def desk(): put('soft', T(0, .52, .10) @ S(2.6, 1.04, .60), rgb('C8202A')); put('soft', T(0, 1.05, .10) @ S(2.7, .06, .70), WHITE); [put('box', T(.55 + .02 * i, 1.09 + .008 * i, .10) @ RY(.2 * i) @ S(.24, .006, .32), WHITE) for i in range(3)]
def chuck(t, M=None, **k): return person(M if M is not None else T(0, .18, -.42), t, **{**CHUCK, **dict(hands=((.30, 1.0, .40), (-.30, 1.0, .40))), **k})
SITTERS = [dict(skin='8A5638', hair='1D1512', top='F2C14E'), dict(skin='F4C6A0', hair='E4E6EE', top='D0609A', style='bun'), dict(skin='E3A67A', hair='2A1E1A', top='4DB3A2', style='long'), dict(skin='EBB58E', hair='8A5A34', top='7A6AB8', stache=True), dict(skin='C98A5E', hair='241A1E', top='4F6FD0'), dict(skin='F0B48A', hair='D9B45A', top='E0563F', style='long')]
def businside(t, night_=False):
    put('box', T(0, -.05, 0) @ S(30, .1, 30), rgb('5A6480')); put('box', T(0, 1.5, -2.0) @ S(6, 4, .1), rgb('F2B21E')); put('box', T(0, 1.95, -1.94) @ S(1.9, .86, .03), WHITE); put('box', T(0, 1.95, -1.92) @ S(1.78, .74, .03), rgb('27335C' if night_ else '9BDCF6'), .5); [put('box', T(s * 1.55, 1.5, -.6) @ S(.1, 4, 3.4), rgb('E8A51A')) for s in (1, -1)]; put('soft', T(0, .30, -.85) @ S(3.0, .42, .62), rgb('3F6FD0')); put('soft', T(0, .78, -1.12) @ S(3.0, .80, .16), rgb('345CB0'))
    [put('cyl', T(0, y, -1.45) @ RZ(math.pi / 2) @ S(.022, 3.2, .022), METAL) for y in (2.52,)]; [put('cyl', T(x, 2.40, -1.45) @ S(.012, .24, .012), INK) for x in (-.72, -.30, .30, .72)]
    put('soft', T(0, 2.80, -1.5) @ S(.98, .26, .05), INK); K.pic(('bclk', night_), lambda c: ctext(c, '3:00 AM' if night_ else 'BUS 5', 256, 96, 92, rgb('FFB03A')), T(0, 2.80, -1.47) @ S(.94, .23, 1), 512, 125, 1.0)
def seat(fn, x, t, **k): return fn(T(x, .02, -.72), t, **{**dict(hip=.60, feet=((.11, 0, .44), (-.11, 0, .44)), hands=((.17, .74, .34), (-.17, .74, .34))), **k})
def riders(t, mode, u=0):
    """mode: shock, wave (the yawn runs through them), sleep."""
    for i, x in enumerate((-.56, .56, -1.12, 1.12)):
        s = 1 if x > 0 else -1; q = SITTERS[i]
        if mode == 'shock': seat(lambda M, t, **k: person(M, t, **{**q, **k}), x, t, eye=1.25, brow=1.0, by=8, mouth='open', yaw=-s * .7, look_=(-s * .4, 0), tilt=s * .10)
        elif mode == 'wave': y = u - .10 * i; seat(lambda M, t, **k: person(M, t, **{**q, **k}), x, t, eye=.1 if y > .1 else 1.1, brow=.9, by=10, mouth='yawn' if y > .16 else 'yawn1' if y > .06 else 'flat', nod=-.15)
        else: seat(lambda M, t, **k: person(M, t, **{**q, **k}), x * (.86 if i < 2 else .95), t, eye=0, brow=.3, mouth='flat' if math.sin(t * 2.4) > 0 else 'open', yaw=0, tilt=s * (.42 if i < 2 else .3), nod=.10 + .03 * math.sin(t * 2.4), lean=.02)
    for i, x in enumerate((-.34, .34)):
        q = SITTERS[4 + i]; s = 1 if x > 0 else -1; k = dict(eye=1.25, brow=1.0, mouth='open', yaw=-s * .3) if mode == 'shock' else dict(eye=.1, brow=.9, by=10, mouth='yawn') if mode == 'wave' and u > .35 + .1 * i else dict() if mode == 'wave' else dict(eye=0, brow=.3, mouth='flat', tilt=s * .3, nod=.25)
        person(T(x * 1.1, .36, -1.55), t, **{**q, **dict(hands=((s * .10 + .2, 1.92, .10), (-.30, .76, .06)) if s > 0 else ((.30, .76, .06), (-.3, 1.92, .10))), **k})
def gyawn(t, big=True, **k): return seat(you, 0, t, **{**dict(eye=.1, brow=1.0, by=16, mouth='yawn' if big else 'yawn1', nod=-.16, hands=((.46, 1.50, .05), (-.46, 1.50, .05)), breath=False), **k})
MOUTH = (0, 1.22, -.42)
def sucked(t):
    """Everything that is not nailed down flies into his mouth."""
    for i, (x, y, z, kind) in enumerate(((-.9, 2.3, .5, 'news'), (.95, 2.1, .3, 'hat'), (-1.0, 1.1, .7, 'bird'), (.9, .9, .8, 'news'), (.2, 2.7, .4, 'cup'), (1.0, 1.5, .6, 'bird'), (-.5, .7, .8, 'cup'))):
        k = ((t * 1.15 + i * .37 + .30) % 1) ** 1.4; p = lerp3((x, y, z), MOUTH, k); s = 1 - .78 * k; M = T(*p) @ RZ(t * 7 + i) @ S(s)
        if kind == 'news': put('box', M @ RX(.5) @ S(.34, .42, .01), rgb('F4F0E0')); K.pic('nws', lambda c: (ctext(c, 'NEWS', 200, 90, 100, INK), [(c.set_source_rgb(.5, .5, .5), c.rectangle(30, 130 + 34 * j, 340, 14), c.fill()) for j in range(9)]), M @ RX(.5) @ T(0, 0, .008) @ S(.32, .40, 1), 400, 500)
        elif kind == 'hat': put('cyl20', M @ S(.24, .03, .24), rgb('7A5A34')); put('taper', M @ T(0, .09, 0) @ S(.28, .18, .28), rgb('7A5A34'))
        elif kind == 'cup': mug(M @ S(1.8))
        else: pigeon(M @ T(0, -.12, 0) @ S(.8), t)
# ---------- shots ----------
def s_open(t, u, d):
    """Frame 1: a yawn so big that a pigeon, a hat and the news fly into it."""
    businside(t); riders(t, 'shock'); gyawn(t, yaw=.03 * math.sin(t * 40)); sucked(t); return shot((0, 1.50, 2.55 - .75 * ease(u / d)), (0, 1.32, -.6), 37, t, BUSL, .010, hh=.1)
def small(c, still=[None]): pass
def pic_greg(): M = T(-.42, 2.18, -1.51); K.pic('gcard', lambda c: (c.set_source_rgb(*rgb('F2B21E')), c.paint()), M @ S(.80, .86, 1), 64, 64); H_ = T(-.42, 2.14, -1.42) @ S(1.45, 1.45, .55); head_you(H_, 1.0, 16, .1, (0, 0), 'yawn')
def s_anch(t, u, d): studio_(pic_greg); chuck(t, T(.20, .18, -.42), mouth='yell' if talk('bus', t) > .4 else 'open', eye=1.2, brow=-.5, hands=((.30, 1.0, .40), (-.42, 1.72, -.05)), yaw=-.12); desk(); return shot((-.05, 1.72, 2.5 - .2 * u), (-.05, 1.52, -.6), 36, t, NEWS, .004, hh=.1)
def s_wave(t, u, d): businside(t); riders(t, 'wave', u); seat(you, 0, t, eye=1.0, brow=.3, mouth='smile'); return shot((0, 1.62, 2.8 - .15 * u), (0, 1.30, -.7), 38, t, BUSL, hh=.3)
def street(n=False): put('box', T(0, -.05, 0) @ S(60, .1, 60), rgb('5A6072')); put('box', T(0, .02, -14) @ S(60, .1, 6), rgb('C8CCD8')); [building(T(x, 0, -16), 4.2, h, rgb(c), i) for i, (x, h, c) in enumerate(((-6.5, 9, 'E0A07A'), (-2.1, 12, '8FA8D8'), (2.4, 8, 'E8C07A'), (6.8, 11, 'C88AA8')))]; cloud(-5, 13, -34); cloud(6, 15, -38, 1.3)
def s_busout(t, u, d):
    """The bus stands at the stop, tilted, everybody asleep on the glass."""
    street(); M = T(.1, .02 * math.sin(t * 2.4), -1.0) @ RY(-.42) @ RZ(-.05 + .012 * math.sin(t * 2.4)); citybus(M, t, eye=.55); [person(M @ T(x, 1.05, -.35), t, **{**SITTERS[i], **dict(eye=0, mouth='open', tilt=.35 * (-1) ** i)}) for i, x in enumerate((-.5, .5))]
    for i, x in enumerate((-.45, .45)): folkhead(M @ T(x, 1.96, .16) @ RZ(.35 * (-1) ** i) @ S(1.15, 1.15, .5), rgb(SITTERS[i]['skin']), rgb(SITTERS[i]['hair']), 'short', eye=0, mouth='open', brow=.4)
    zz(.75, 2.2, .6, u + .3); return shot((0, 1.9, 8.6 - .4 * u), (0, .95, -1.0), 36, t, FRONT, hh=.4)
def s_busyawn(t, u, d): street(); k = math.sin(math.pi * clamp(u / d)) ** .6; M = T(0, .04 * k, -1.0) @ RX(-.05 * k); citybus(M, t, eye=lerp(.7, .06, k), yawn=k, sign_='5 BED'); return shot((0, 1.5, 7.6 - 1.2 * ease(u / d)), (0, .95, -1.0), 36, t, FRONT, hh=.2)
def s_live(t, u, d): studio_(); chuck(t, mouth='yell' if talk('live', t) > .4 else 'open', eye=1.25, brow=.6, by=6, hands=((.42, 1.40, .30), (-.30, 1.0, .40))); desk(); return shot((0, 1.70, punch(u, 2.3, 1.75)), (0, 1.56, -.5), 34, t, NEWS, .008, hh=.1)
def sleepers(t):
    for i, (x, z, r) in enumerate(((-.95, -2.6, .3), (.9, -3.2, -.4), (-.25, -4.2, .2), (1.3, -5.2, .1), (-1.6, -5.4, 0))): person(T(x, .16, z) @ RY(r) @ RX(-math.pi / 2 + .0) @ T(0, -.8, 0), t, **{**SITTERS[i], **dict(eye=0, mouth='open', hands=((.36, .9, .1), (-.36, .9, .1)))})
    zz(-.75, .6, -2.3, t % 9); zz(.8, .7, -3.0, t % 9 + .4)
def carol(t, M=None, **k): m = k.pop('low', 0); H_ = person(M if M is not None else T(0, -m, -.1), t, **{**CAROL, **dict(hands=((.12, 1.18, .32), (-.30, .8, .06))), **k}); return H_
def s_carol(t, u, d):
    """Totally fine, for one and a half seconds."""
    street(); sleepers(t); y = t - L['carol'].t1; a = y > .30; b = y > .52; e = .1 if a else lerp(1.05, .5, ramp(y, -.5, .25)); carol(t, eye=e, brow=.9 if a else .1, by=14 if a else 0, mouth='yawn' if b else 'yawn1' if a else ('open' if talk('carol', t) > .35 else 'smile'), nod=-.16 if b else 0, tilt=0); mic(T(.12, 1.27, .28)); return shot((0, 1.62, lerp(2.2, 1.55, ease(ramp(y, .2, .7)))), (0, 1.40, -.1), 35, t, FRONT, hh=.2)
def s_oh(t, u, d):
    """She goes down like a board. The microphone stays a moment longer."""
    street(); sleepers(t); k = ramp(u, L['oh'].t1 - (t - u) - .08, L['oh'].t1 - (t - u) + .22); M = T(0, 0, -.1) @ RX(-1.45 * k * k); H_ = carol(t, M, eye=.5 if k < .2 else 0, brow=.8, mouth='open' if talk('oh', t) > .3 else 'flat'); my = lerp(1.27, .10, ramp(u, d - .30, d - .08) ** 2); mic(T(.12, my, .30)); return shot((0, 1.62, 2.2), (0, lerp(1.40, 1.20, k), -.1), 36, t, FRONT, .02 * (k > .95 and u < L['oh'].t1 - (t - u) + .4), hh=.2)
def s_lost(t, u, d): rays('1F3A7A', '3F6FD0', t); q = .015 * math.sin(t * 60); chuck(t, T(0, 0, -.25), mouth='yell' if talk('lost', t) > .3 else 'open', eye=1.28, brow=1.0, by=12, hands=((.25, 1.52 + q, .12), (-.25, 1.52 - q, .12))); return shot((0, 1.62, punch(u, 1.8, 1.2)), (0, 1.40, -.25), 34, t, RAY, .016, hh=0)
def board(k):
    def d(c):
        c.set_source_rgb(*rgb('2F6A50')); c.paint(); c.set_line_width(12); c.set_source_rgb(1, 1, 1)
        for i, y in enumerate((130, 330)):
            if i == 0: c.save(); c.translate(150, y); c.scale(90, 52); c.arc(0, 0, 1, 0, 7); c.restore(); c.stroke(); c.arc(150, y, 26, 0, 7); c.fill()
            else: c.arc(150, y, 62, math.pi * .75, math.pi * 2.4); c.stroke(); c.arc(150, y + 6, 26, math.pi, math.pi * 2.3); c.stroke()
            ctext(c, '= YAWN', 440, y + 34, 100, GOLD if k == i else WHITE); c.set_source_rgb(1, 1, 1)
    return d
def lab(k): room(rgb('BFD8E6'), rgb('8A93A8'), -1.8); put('soft', T(0, 2.10, -1.70) @ S(1.62, 1.10, .06), WOOD); K.pic(('brd', k), board(k), T(0, 2.10, -1.665) @ S(1.50, .98, 1), 700, 457)
def prof(t, M=None, **k): H_ = person(M if M is not None else T(.22, 0, -.55), t, **{**PROF, **k}); specs(H_); return H_
def s_prof(t, u, d): b = 1 if t > w('prof', 'hear') - .15 else 0; lab(b); prof(t, mouth='open' if talk('prof', t) > .4 else 'flat', eye=1.0, brow=-.2, hands=((.30, .95, .25), (-.40, 1.66 - .16 * b, -.10)), yaw=-.1); put('cyl', along((-.18, 1.66 - .16 * b, -.62), (-.40, 2.22 - .45 * b, -1.45), .014), WOOD); return shot((0, 1.78, 2.35 - .10 * u), (0, 1.62, -.8), 36, t, DAYLAB, hh=.2)
DAYLAB = dict(NEWS, sunc=(.50, .48, .42))
def s_think(t, u, d):
    """He thinks about it."""
    lab(2); y = t - L['prof'].t1; a, b = y > .28, y > .50; q = .01 * math.sin(t * 50) * (0 < y < .3); prof(t, T(q, 0, -.55), eye=.1 if a else lerp(1.0, 1.28, ramp(y, -.4, .1)), brow=.9, by=14 if a else 4, mouth='yawn' if b else 'yawn1' if a else 'open' if talk('prof', t) > .4 else 'wobble' if y > 0 else 'flat', nod=-.14 if b else 0, hands=((.13, 1.24, .30), (-.30, .8, .06))); return shot((0, 1.62, lerp(1.6, 1.05, ease(u / d))), (0, 1.42, -.55), 35, t, DAYLAB, hh=.05)
def s_damn(t, u, d): lab(2); k = ramp(u, .45, .72) ** 2; H_ = prof(t, T(0, -.0, -.75), lean=1.15 * k, eye=.4 if k < .5 else 0, brow=.8, mouth='open' if talk('damn', t) > .3 else 'flat', hands=((.40, 1.02, .5), (-.40, 1.02, .5)), nod=.3 * k); put('soft', T(0, .50, .12) @ S(2.2, 1.0, .75), rgb('F4F6FA')); [(put('cone', T(x, 1.12, .15) @ S(.10, .24, .10), rgb(c), .3), put('cyl', T(x, 1.26, .15) @ S(.035, .12, .035), rgb('DFF4FF'))) for x, c in ((-.62, '7FE0BE'), (.60, 'FF8AC8'))]; k > .95 and zz(.32, 1.45, .1, u); return shot((0, 1.75, 2.5), (0, 1.25, -.5), 36, t, DAYLAB, .02 * (.70 < u < .85), hh=.1)
def s_cows(t, u, d): lawn(); [tree(T(x, 0, z), 1.0, kind=i % 2) for i, (x, z) in enumerate(((-3.4, -7), (3.8, -8)))]; cloud(-4, 9, -34); fence(-6, 6, -4.2); [cow(T(x, .62 * k * .75, z) @ RY(r) @ RZ(1.45 * k), t, eye=1.0 if k < .1 else 0, mouth=.8 if k < .3 else 0) for x, z, r, a in ((.35, -.9, .5, .10), (1.05, -2.3, -.5, .24), (-.05, -3.4, .3, .36)) for k in [ramp(u, a, a + .22) ** 2]]; return shot((0, 1.9, 5.0), (0, .55, -1.4), 38, t, FRONT, .02 * (.3 < u < .6), hh=.3)
def s_bridge(t, u, d):
    """A drawbridge yawns."""
    put('box', T(0, -.6, 0) @ S(80, .1, 80), rgb('3F8AC8')); cloud(-5, 10, -34); cloud(5, 13, -38, 1.2); k = ease(ramp(u, .02, .45)); a = 1.0 * k
    for s in (1, -1):
        put('soft', T(s * 1.75, 1.2, -2.2) @ S(.95, 3.8, 1.3), rgb('B8705A')); put('roof', T(s * 1.75, 3.1, -2.2) @ S(1.2, .7, 1.5), rgb('7A3A4A')); L_ = T(s * 1.3, .8, -2.2) @ RZ(-s * a); put('soft', L_ @ T(-s * .62, 0, 0) @ S(1.3, .16, 1.2), rgb('6A7080')); [put('box', L_ @ T(-s * (.2 + .32 * i), .16, .60) @ S(.05, .24, .04), WHITE) for i in range(4)]; thingface(T(s * 1.62, 2.0, -1.53), lerp(.7, 0, k), 'yawn' if k > .5 else 'yawn1', 'B8705A', '5A2A2A', .72, .85, lift=8, tilt=.8)
    put('soft', T(-2.9, .0, -2.2) @ S(1.6, 1.7, 1.3), rgb('8A93A8')); put('soft', T(2.9, .0, -2.2) @ S(1.6, 1.7, 1.3), rgb('8A93A8')); return shot((0, 1.6, 7.6), (0, 1.0, -2.0), 37, t, FRONT, hh=.4)
def s_volc(t, u, d):
    """It opens its mouth. It yawns. It goes out."""
    lawn(rgb('6BA84F')); [tree(T(x, 0, z), .7, kind=1) for x, z in ((-2.6, .2), (2.6, .0), (-2.1, 1.0), (2.2, 1.0))]; e = L['cows'].t1 - (t - u); k = u - e; y = -.05 < k < .55; out_ = k > .60; q = .02 * math.sin(t * 50) * (k < 0)
    volcano(T(q, 0, -2.6), t, eye=1.2 if k < -.05 else .1 if y else 0, mouth='yawn1' if -.05 < k < .10 else 'yawn' if y else 'grit' if k < 0 else 'smile', hot=1 if k < .1 else 1 - ramp(k, .1, .6), cap=False); out_ and (nightcap(T(0, 2.76, -2.6) @ S(2.4 * back(ramp(k, .60, .78)))), zz(.9, 2.3, -1.0, k)); return shot((0, 1.9, 8.0 - .6 * ease(u / d)), (0, 1.05, -2.6), 36, t, FRONT, .03 if k < 0 else 0, hh=.3)
def s_good(t, u, d): studio_(); chuck(t, eye=.85, brow=.5, mouth='open' if talk('good', t) > .4 else 'smile', nod=.10 * max(0, math.sin(u * 9)), hands=((.30, 1.0, .40), (-.12, 1.12, .40))); desk(); return shot((0, 1.70, 2.0), (0, 1.52, -.5), 34, t, NEWS, hh=.1)
def s_not(t, u, d): studio_(); q = .02 * math.sin(t * 55); chuck(t, T(0, .30, -.42), mouth='yell' if talk('not', t) > .35 else 'grit', eye=1.2, brow=-1.0, hands=((.42, 1.35 + .20 * abs(math.sin(t * 11)), .30), (-.30, 1.0, .40)), yaw=q); desk(); return shot((0, 1.80, punch(u, 2.4, 1.9)), (0, 1.66, -.5), 34, t, NEWS, .012, hh=.1)
def s_fight(t, u, d):
    """No music, no word: one face against one yawn."""
    studio_(); ph = [(0, 'flat', 1.0, 0, 0), (.22, 'wobble', 1.1, .5, 4), (.45, 'yawn1', .4, .9, 10), (.66, 'grit', 1.25, -.8, 0), (.92, 'yawn1', .3, 1.0, 14), (1.12, 'grit', 1.28, -1.0, 0), (1.32, 'wobble', 1.2, .6, 6), (1.50, 'flat', .9, 0, 0)]; m, e, b, by = [p for p in ph if p[0] <= u][-1][1:]; h = 'yawn' in m or .66 < u < 1.4; q = .012 * math.sin(t * 60) if u < 1.45 else 0
    chuck(1.0, T(q, .18, -.42), eye=e, brow=b, by=by, mouth=m, sweat=u > .4, breath=False, hands=((.24, 1.30 if h else 1.0, .28), (-.24, 1.30 if h else 1.0, .28)) if h else ((.30, 1.0, .40), (-.30, 1.0, .40))); return cam((0, 1.72, 1.35 - .30 * ease(u / d)), (0, 1.60, -.4), 35, t, NEWS, hh=.02)
def s_you(t, u, d):
    """He looks at you."""
    studio_(); k = t > w('you', 'aren') - .10; chuck(1.0, T(0, .18, -.42), lean=.10, eye=.62, brow=-.4, mouth='open' if talk('you', t) > .35 else ('smile' if u > d - .5 else 'flat'), breath=False, tilt=.10 * k, hands=((.30, 1.0, .40), (-.14, 1.12, .52))); return cam((0, 1.68, lerp(1.35, .72, ease(u / (d * .7)))), (0, 1.56, -.35), 35, t, dict(NEWS, ambs=(.50, .50, .58)), hh=.02)
def s_son(t, u, d):
    """And there it is."""
    studio_(); y = L['son'].t0 - (t - u); f = L['son'].t1 - (t - u); a, b = u > .12, .30 < u < y - .06; k = ramp(u, f, f + .24) ** 2; chuck(t, T(0, .18, -.46), eye=lerp(1.28, .1, ramp(u, .05, .2)) if u < y - .06 else .35 if k < .5 else 0, brow=1.0, by=14 if b else 4, mouth='yawn' if b else 'yawn1' if a and u < y else 'open' if talk('son', t) > .3 else 'flat', nod=-.16 if b else .35 * k, lean=1.05 * k, hands=((.42, 1.10, .5), (-.42, 1.10, .5)) if k > 0 else ((.30, 1.0, .40), (-.30, 1.0, .40))); desk(); k > .95 and zz(.34, 1.45, .2, u); return shot((0, 1.72, 2.1), (0, lerp(1.56, 1.36, k), -.5), 35, t, NEWS, .03 * (f + .22 < u < f + .4), hh=.1)
def s_earth(t, u, d):
    """The whole planet."""
    b = .03 * math.sin(t * 3.2); stars(90, z=-30, y=(-8, 16), x=(-10, 10), s=.07); globe(T(0, 1.5, 0) @ RZ(.10 * math.sin(t * 1.2)) @ S(1 + b), t, 0, 'open' if math.sin(t * 3.2) > 0 else 'flat'); zz(.70, 2.1, .7, u); zz(1.0, 2.5, .3, u + .2); return shot((0, 1.6, 7.2 - .5 * ease(u / d)), (0, 1.62, 0), 34, t, dict(DARK, low=rgb('141B48'), high=rgb('070A22'), sun=(.6, .6, .8), sunc=(.75, .70, .60), ambs=(.40, .42, .60), ambg=(.24, .24, .40), fogd=0), hh=.3)
def s_awake(t, u, d):
    """Three in the morning, same bus. One of them is not asleep."""
    businside(t, True); riders(t, 'sleep'); q = L['sleep'].t0 - (t - u); seat(you, 0, 1.0, eye=1.15, brow=.2 if u < q else -.3, mouth='open' if talk('sleep', t) > .35 else 'flat', look_=(clamp(math.sin(u * 3.2) * 1.4, -1, 1) if u < q else 0, 0), breath=False); return shot((0, 1.50, 2.7 - .55 * ease(u / d)), (0, 1.32, -.7), 37, t, BUSN, hh=.1)
def s_again(t, u, d):
    """At last. And the first picture again."""
    businside(t, u < .45); riders(t, 'sleep' if u < .45 else 'shock'); k = u > .20; b = u > .40; k3 = ramp(u, .4, d); gyawn(t, b, eye=.1 if k else .6, by=16 if b else 8, mouth='yawn' if b else 'yawn1' if k else 'open', nod=-.16 if b else -.06, hands=((lerp(.17, .46, ramp(u, .1, .5)), lerp(.74, 1.5, ramp(u, .1, .5)), .2), (-lerp(.17, .46, ramp(u, .1, .5)), lerp(.74, 1.5, ramp(u, .1, .5)), .2)), yaw=.03 * math.sin(t * 40) * b); b and sucked(t); return shot((0, 1.50, 2.15 + .40 * ease(k3)), (0, 1.32, -.6), 37, t, BUSN if u < .45 else BUSL, .010 * b, hh=.1)
WIDE.update(s_open=1.0, s_wave=1.25, s_awake=1.15, s_again=1.0, s_bridge=1.75)
o = lambda k: L[k].t0 - .04
SHOTS_ = [(0, s_open), (o('bus') - .10, s_anch), (w('bus', 'on') - .10, s_wave), (w('bus', 'now') - .06, s_busout), (L['bus'].t1 + .08, s_busyawn), (o('live'), s_live), (o('carol'), s_carol), (o('oh'), s_oh), (o('lost'), s_lost), (o('prof'), s_prof), (w('prof', 'if', 2) - .06, s_think), (o('damn'), s_damn), (o('cows'), s_cows), (w('cows', 'the', 1) - .05, s_bridge), (w('cows', 'the', 2) - .05, s_volc), (o('good'), s_good), (o('not'), s_not), (L['not'].t1 + .10, s_fight), (o('you'), s_you), (L['you'].t1 + .60, s_son), (L['son'].t1 + .58, s_earth), (o('sleep') - .45, s_awake), (L['sleep'].t1 + .42, s_again)]
TICK = dict(s_open=lambda t: 'DO NOT LOOK', s_anch=lambda t: 'GREG: YAWNED', s_wave=lambda t: 'OH NO', s_busout=lambda t: 'BUS 5: ASLEEP', s_busyawn=lambda t: 'THE BUS TOO', s_live=lambda t: 'CAROL: AWAKE', s_carol=lambda t: 'CAROL: FINE' if t < L['carol'].t1 + .45 else 'CAROL: NOT FINE', s_oh=lambda t: 'CAROL: DOWN' if t > L['oh'].t1 + .15 else 'CAROL: NOT FINE', s_lost=lambda t: 'CAROL: DOWN', s_prof=lambda t: 'YAWN EXPERT', s_think=lambda t: 'YAWN EXPERT' if t < L['prof'].t1 + .4 else 'WAS AN EXPERT', s_damn=lambda t: 'EXPERT: DOWN', s_cows=lambda t: 'COWS: DOWN', s_bridge=lambda t: 'BRIDGE: UP', s_volc=lambda t: 'VOLCANO: BAD' if t < L['cows'].t1 + .60 else 'VOLCANO: GOOD', s_good=lambda t: 'VOLCANO: GOOD', s_not=lambda t: 'DO NOT YAWN', s_fight=lambda t: 'DO NOT YAWN', s_you=lambda t: 'YOU: YAWNING', s_son=lambda t: 'CHUCK: STRONG' if t < L['you'].t1 + .85 else 'CHUCK: DOWN', s_earth=lambda t: 'EVERYBODY: DOWN')
def clock(f):
    def g(t, u, d): TN[0] = t; a = f(t, u, d); return bar(a, TICK[f.__name__](t), t) if f.__name__ in TICK else a
    g.__name__ = f.__name__; return g
play([(a, clock(f)) for a, f in SHOTS_], TOTAL)
if __name__ == '__main__': main('gg13')
