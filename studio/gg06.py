"""GG06, "The Password": the bank asks, he types, somebody reads along. python3 gg06.py sheet | shot out.jpg s_weak .1,.5 | names"""
import gg_base as GB
from gg_folk import *
from gg_base import *
PLAN = [('weak', .10, .48), ('cap', .05, .25), ('feel', .06, .22), ('fine', .05, 1.05), ('honey', .10, .55), ('boat', .05, .45), ('holy', .38, .40), ('strong', .05, .35), ('quest', .08, .22), ('easy', .05, .22), ('wrong', .10, .75), ('rem', .05, .28), ('quiet', .05, .62), ('corr', .05, .60), ('turn', .10, .40), ('phone', .06, .55), ('end', .08, 1.25)]
L, TOTAL = timeline('gg06', PLAN, 0); TOTAL = round(TOTAL * 30) / 30; weak, cap, feel, fine, honey, boat, holy, strong, quest, easy, wrong, rem, quiet, corr, turn, phone, end = [L[k] for k, _, _ in PLAN]
CH += caption_chunks(L); join_caption(CH, 'honey', 2, start=0); HOT |= {'CAPITAL,', 'NUMBER.', 'FEELING.', 'BOAT,', 'BOAT.', '2009.', 'DIANE,', 'DIANE', 'CAT.', 'BEHIND', 'BISCUIT.', 'G*DDAMN', 'DOG.', 'QUIETLY.', 'F*CKING', 'PHONE.', 'KNOCK', 'KEVIN.', 'WET.'}
TN = [0.0]
class Voice(dict):
    """The bank's words are light blue, whatever they are."""
    def get(s, w, d=None): return rgb('8FE3FF') if any(o.who == 'bank' and o.t0 - .04 <= TN[0] <= o.t1 + .5 and w in [x[0].upper() for x in o.words] for o in L.values()) else d
GB.COL = Voice()
WIDE.update(s_dogrun=1.24, s_wet=1.12, s_boat=1.12, s_mad=1.12, s_over=1.10)
KIT = dict(sun=(.35, .75, .80), sunc=(.40, .36, .32), ambs=(.56, .52, .56), ambg=(.40, .35, .36), low=rgb('2B3C78'), high=rgb('0D1438'), fogd=0, lampp=(0, 2.1, .9), lampc=(.46, .36, .20), lampr=4.5); SCR = dict(KIT, sunc=(.22, .22, .26), ambs=(.44, .44, .54), ambg=(.32, .32, .40), lampc=(.20, .17, .12)); NIGHT = dict(sun=(-.35, .55, .85), sunc=(.50, .52, .66), ambs=(.38, .42, .62), ambg=(.26, .26, .42), low=rgb('2F3F80'), high=rgb('0B1032'), fogd=0)
LAKE = dict(sun=(.40, .72, .85)); FLASH = dict(KIT, sunc=(.55, .48, .38), ambs=(.66, .62, .60), low=rgb('CDEBFA'), high=rgb('4AA8EE'))
BUD = rgb('E9C46A')
def kitchen(day=False):
    """What one sees behind him."""
    room(rgb('F0C27A'), rgb('A8683F'), -2.2); put('soft', T(0, .44, -1.86) @ S(6, .88, .62), rgb('4F8F86')); put('soft', T(0, .90, -1.84) @ S(6.1, .06, .68), rgb('F4E9D6')); [(put('soft', T(-2.25 + .75 * i, .45, -1.54) @ S(.64, .70, .03), rgb('5FA399')), put('ball', T(-2.02 + .75 * i, .60, -1.51) @ S(.022), GOLD)) for i in range(7)]
    put('box', T(-.62, 1.86, -2.13) @ S(.94, .94, .06), WHITE); put('box', T(-.62, 1.86, -2.09) @ S(.82, .82, .04), rgb('8FD0F0') if day else rgb('1C2A66'), .7); put('ball2', T(-.44, 2.04, -2.08) @ S(.10, .10, .02), rgb('FFF6D0'), 1.0) if not day else None; [put('box', T(-.62, 1.86, -2.06) @ S(*s), WHITE) for s in ((.04, .84, .03), (.84, .04, .03))]
    put('soft', T(.72, 2.14, -1.98) @ S(.95, .62, .34), rgb('4F8F86')); [put('soft', T(.72 + s * .235, 2.14, -1.80) @ S(.43, .54, .03), rgb('5FA399')) for s in (1, -1)]
def desk(): table(T(0, 0, .52) @ S(1.15, 1, 1.0)); mug(T(.44, .835, .60) @ S(1.2)); put('soft', T(-.45, .79, .55) @ S(.22, .02, .30), WHITE)
def sit(t, ty=0.0, M=T(0, 0, -.16), **k):
    """At the table, facing us. ty: how hard he types."""
    a, b = [max(0, math.sin(t * 23 + p)) * .05 * ty for p in (0, 2.4)]; k = {**dict(hands=((.12, .84 + a, .46), (-.12, .84 + b, .46))), **k}; return you(M, t, hip=.60, feet=((.12, 0, .40), (-.12, 0, .40)), lean=k.pop('lean', .06), **k)
def lid(): laptop(T(0, .778, .66) @ RY(math.pi) @ S(.80))
def diane(M, t, **k): cat(M @ S(1.25), t, **k)
def bankpage(mood, talk, text, sub, bar, col):
    def d(c):
        c.set_source_rgb(*rgb('EAF3FF')); c.paint(); c.set_source_rgb(*BANKB); c.rectangle(0, 0, 1000, 92); c.fill(); ctext(c, 'YOUR BANK', 500, 70, 64, WHITE); safeface(c, 500, 352 if sub else 380, 1.55 if sub else 1.72, mood, talk)
        ctext(c, sub, 500, 676, 84, col if col in (RD, GR) else INK) if sub else None; c.set_source_rgb(1, 1, 1); c.rectangle(50, 704, 900, 134); c.fill_preserve(); c.set_source_rgb(*(col or INK)); c.set_line_width(12); c.stroke()
        c.select_font_face(FONT); z = min(100, 1700 / max(1, len(text))) if '\u2022' not in text else 96; ctext(c, text, 500, 771 + z * .36, z, INK) if text else None
        c.set_source_rgb(*rgb('C3D0E2')); c.rectangle(50, 862, 900, 40); c.fill(); c.set_source_rgb(*(col or INK)); c.rectangle(50, 862, 900 * bar, 40); c.fill()
    return d
RD, GR, YL = rgb('E23B3B'), rgb('2FA65A'), rgb('F0A020')
def talkn(o, t): return 0 if not (o.t0 <= t <= o.t1 - .06) or not any(a <= t <= b for _, a, b in o.words) else 1 + int(math.sin(t * 31) > 0)
def back_room(fridge=True): room(rgb('7FA7A0'), rgb('A8683F'), -2.4); fridge and put('soft', T(1.0, .95, -2.0) @ S(.9, 1.9, .6), rgb('E9EDF2')); fridge and put('box', T(.70, 1.2, -1.68) @ S(.04, .5, .04), METAL); frame_('scr', lambda c: (c.set_source_rgb(*rgb('BFE0F2')), c.paint(), c.set_source_rgb(*rgb('F28A2E')), c.arc(256, 230, 90, 0, 7), c.fill()), -.55, 1.75, -2.32, .6, .5)
def screen(t, u, d, o, mood, text, sub, bar, col, zoom=0.0, hands=0.0, shake=0.0, finger=None):
    """His own view: the laptop fills the picture, his hands on the keys."""
    back_room(); put('soft', T(0, .74, .2) @ S(3.2, .07, 1.7), WOOD); k = talkn(o, t) if o else 0; M = T(shake * math.sin(t * 60), .778 + abs(shake * math.sin(t * 47)), -.10); laptop(M, ('bank', mood, k, text, sub, round(bar, 2), col), bankpage(mood, k, text, sub, bar, col), h=.589)
    if hands or finger is not None:
        for s, p in ((1, 0), (-1, 2.4)):
            y = .85 + .05 * hands * max(0, math.sin(t * 23 + p)); q = (s * .15 + .03 * math.sin(t * 9 + p) * hands, y, .30)
            if finger is not None: q = (.22 * s, .86, .42) if s < 0 else (lerp(.16, .06, finger), lerp(.92, .85, finger), .22)
            put('ball2', T(*q) @ S(.062, .045, .066), SKIN); [put('soft', T(q[0] - .036 + .024 * i, q[1] - .01, q[2] - .068) @ S(.021, .026, .070), SKIN) for i in range(4)] if finger is None or s < 0 else put('soft', T(q[0], q[1] - .012, q[2] - .080) @ S(.026, .028, .10), SKIN); put('cyl', along((q[0] + s * .02, q[1], q[2] + .05), (q[0] + s * .42, .80, .80), .058), ROBE)
    return cam((0, 1.36, 1.72 - zoom), (0, .985, -.08), 34, t, SCR, hh=.12)
def typed(full, k): return full[:int(clamp(k) * len(full) + .001)]
# ---------- shots ----------
def s_weak(t, u, d): return screen(t, u, d, weak, 'smile', 'password', '', .10, RD, zoom=.10 * u, hands=.0)
def s_offended(t, u, d): kitchen(); desk(); diane(T(.56, .93, -1.80), t, eye=.6, yaw=-.1); sit(t, 1.0 if u > .35 else 0, mouth='flat', brow=-.3, eye=.9, look_=(0, .35), nod=.10); lid(); return cam((.02, 1.60, 3.15 - .2 * u), (.04, 1.13, 0), 34, t, KIT, hh=.4)
def s_cap(t, u, d): s = 'Password' if t < cap.at(6) else 'Password7'; return screen(t, u, d, None, 'smile', s, '', .16 if s[-1] == 'd' else .22, RD, hands=1.0)
def s_feel(t, u, d): return screen(t, u, d, feel, 'strict' if t < feel.at(2) - .1 else 'smile', 'Password7', 'ADD A FEELING' if t > feel.at(2) - .05 else 'STILL WEAK', .22, RD, zoom=.08 * u)
def s_fine(t, u, d): kitchen(); desk(); diane(T(.52, .93, -1.80), t, eye=.6, yaw=-.15); sit(t, 0, hands=((.16, .84, .46), (-.16, .84, .46)), mouth='flat', brow=.1, eye=.55 if u < .5 else .9, look_=(0, .3) if u < .5 else (.7, -.6), nod=.06); lid(); return cam((0, 1.58, 2.75 - .15 * u), (.0, 1.16, 0), 34, t, KIT, hh=.3)
def s_lonely(t, u, d): k = ramp(u, .10, d - .55); s = 'Password7' + typed('lonely', k); return screen(t, u, d, None, 'smile' if k < 1 else 'pity', s, '', .22 + .08 * k, RD, hands=.6 if k < 1 else 0, zoom=.10 * ramp(u, d - .5, d))
def s_honey(t, u, d): return screen(t, u, d, honey, 'pity', 'Password7lonely', '', .30, YL, zoom=.14 + .30 * ease(u / d))
def s_secret(t, u, d):
    """He looks left, he looks right. He does not look behind him."""
    kitchen(); desk(); diane(T(.30, .93, -1.62), t, eye=.75, yaw=-.1); a = u / d; l = -1 if a < .36 else 1 if a < .74 else 0; sit(t, 0, mouth='flat', brow=.4, eye=1.05, look_=(l * .9, .1), yaw=l * .42, lean=.10); lid(); return cam((-.02, 1.60, 3.05 - .1 * u), (.02, 1.15, 0), 34, t, KIT, hh=.3)
def s_types(t, u, d): kitchen(); desk(); diane(T(.33, .93, -1.62), t, eye=.75, nod=.1); sit(t, 1.6, mouth='grit', brow=.4, eye=1.0, look_=(.4 * math.sin(t * 9), .5), nod=.14, sweat=True, lean=.14); lid(); return cam((0, 1.52, 2.55 - .15 * u), (0, 1.13, 0), 34, t, KIT, hh=.7)
def lake():
    put('box', T(0, -.06, -20) @ S(90, .1, 60), rgb('3F9FD8')); r = np.random.default_rng(5); [put('soft', T(x, .0, z) @ S(.5, .02, .05), rgb('A9E0F6'), .3) for x, z in zip(r.uniform(-5, 5, 34), r.uniform(-14, 1.6, 34))]; [put('cone', T(x, 1.4, -30) @ S(1.4, 4.2 + (i % 3), 1.4), mix(rgb('2F8A4F'), WHITE, .06 * (i % 3))) for i, x in enumerate(np.arange(-14, 15, 1.9))]; [put('box', T(-.62, .24, 2.2 - .30 * i) @ S(.92, .07, .27), WOOD) for i in range(12)]; [put('cyl', T(x, .1, z) @ S(.06, .8, .06), WOOD_D) for x in (-1.0, -.24) for z in (1.6, .1, -1.1)]; cloud(-5, 12, -34, 1.1); cloud(6, 15, -38, 1.3)
def s_boat(t, u, d):
    """What he did: the plug is in his hand."""
    lake(); k = u / d; dy = .04 - .85 * k ** 1.25; rl = .06 + .62 * k; B_ = T(.62, dy, -2.3) @ RZ(rl) @ S(.80); rowboat(B_); kevin(B_ @ T(-.10, .06, 0) @ RZ(-rl) @ S(1.1), t, wet=0, hands=((.42, 1.42 + .10 * math.sin(t * 15), .1), (-.42, 1.42 - .10 * math.sin(t * 15), .1)), mouth='yell', brow=.7, eye=1.15)
    [put('ball', T(.60 + .6 * math.sin(i * 2.3), .05 + .10 * ((t * 2 + i * .37) % 1), -1.8 + .2 * math.cos(i)) @ S(.05), rgb('DFF6FF'), .5) for i in range(9)]; h = (-.02, 1.12, .34); H_ = you(T(-.52, .28, -.0) @ RY(.12) @ S(.95), t, hands=((.30, .78, .06), h), mouth='wobble', brow=.9, by=6, eye=1.1, look_=(.15, .1)); p = at(T(-.52, .28, 0) @ RY(.12) @ S(.95), (h[0], h[1] + .12, h[2] + .02)); put('cyl20', T(*p) @ S(.055, .15, .055), rgb('D9A466')); ring(T(p[0], p[1] + .11, p[2]), .045, .016, METAL, 8); return cam((-.04, 1.75, 4.1 - .15 * u), (-.02, .92, -.5), 36, t, LAKE, hh=.5)
SECRET = 'IpulledtheplugonKevinsboat'
def s_enter(t, u, d): return screen(t, u, d, None, 'smile' if t < holy.t0 - .34 else 'shock', '•' * 16, '', .30 + .1 * ramp(u, 0, .3), YL, zoom=.10 * ease(u / d))
def s_holy(t, u, d): return screen(t, u, d, holy, 'shock', '•' * 16, '', .5 + .1 * u, YL, zoom=.22 + .26 * ease(u / .5))
def s_strong(t, u, d): return screen(t, u, d, strong, 'shock' if t < strong.t0 + .2 else 'smile', '•' * 16, 'STRONG', ease(ramp(u, .0, .35)), GR, zoom=.05)
def s_quest(t, u, d): return screen(t, u, d, quest, 'strict' if t < quest.at(2) else 'smile', '', 'FAVORITE PET?' if t > quest.at(4) else 'SECURITY QUESTION', 1.0, BANKB, zoom=.08 * u)
def s_easy(t, u, d): kitchen(); desk(); diane(T(.36, .93, -1.50), t, eye=.7, nod=.05); sit(t, 0, hands=((.34, 1.02, -.10), (-.34, 1.02, -.10)) if 0 else ((.26, .80, .30), (-.26, .80, .30)), mouth='smile', brow=-.1, by=8, eye=.75, look_=(0, .2), lean=-.06, tilt=.08); lid(); return cam((.02, 1.60, 3.0 - .1 * u), (.04, 1.16, 0), 34, t, KIT, hh=.3)
def s_diane(t, u, d):
    kitchen(); M = T(0, .93, -1.45); put('soft', T(0, .915, -1.45) @ S(.75, .03, .5), rgb('C9506A')); diane(M, t, eye=.62, yaw=.0, nod=.02); put('soft', T(.30, 1.02, -1.22) @ S(.30, .16, .20), rgb('E0563F')); K.pic('dbowl', lambda c: ctext(c, 'DIANE', 256, 116, 118, WHITE), T(.30, 1.02, -1.118) @ S(.28, .14, 1), 512, 150); return cam((.05, 1.45, .62 - .15 * u), (.06, 1.16, -1.45), 34, t, KIT, hh=.25)
def s_behind(t, u, d): kitchen(); desk(); put('soft', T(.34, .60, -.62) @ S(.46, .05, .40), WOOD); diane(T(.34, .82, -.62), t, eye=.8, yaw=-.05, nod=.04); sit(t, .7, mouth='smile', brow=-.1, by=4, eye=.9, look_=(0, .5), nod=.10); lid(); return cam((.06, 1.55, 2.85 - .15 * u), (.08, 1.14, 0), 34, t, KIT, hh=.3)
def s_wrong(t, u, d): return screen(t, u, d, wrong, 'strict', 'Diane', 'INCORRECT' if t > wrong.at(2) - .04 else '', 1.0, RD, zoom=.12 * ease(u / .4), shake=.006 * math.exp(-max(0, t - wrong.at(2)) * 5) if t > wrong.at(2) else 0)
def s_catbeat(t, u, d): kitchen(); k = ease(ramp(u, .12, .30)); diane(T(0, .82, -.62), 1.0, eye=lerp(.95, .38, k), nod=.02); return cam((0, 1.40, .98 - .15 * u), (0, 1.32, -.62), 34, t, KIT, hh=.1)
def s_rem(t, u, d): kitchen(); desk(); diane(T(.34, .82, -.62), t, eye=.40, nod=.05); k = ramp(t, rem.at(2) - .05, rem.at(2) + .08); sit(t, 0, mouth='flat' if k < .5 else 'open', brow=.9 * k, by=8 * k, eye=1.0 + .18 * k, look_=(0, .3 - .3 * k), lean=.06 - .10 * k); lid(); return cam((.04, 1.50, 2.55 - .30 * ease(k)), (.06, 1.18, 0), 34, t, KIT, hh=.2)
def s_mad(t, u, d):
    """Last spring: she looks at him and pushes the mug off the counter."""
    kitchen(True); k = ramp(u, .30, .62); f = ramp(u, .62, .98); y = .985 - .95 * f * f; put('soft', T(.18, .0, -.0) @ S(.01), WOOD); diane(T(.10, .93, -1.50), 1.0, eye=.55, yaw=.0, paw=.45); mug(T(-.15 - .06 * k + .02 * f, y, -1.42 + .34 * k + .20 * f) @ RX(2.4 * f) @ S(1.7)); you(T(-.66, 0, -.80) @ RY(.55), t, hands=((.27, 1.58, .06), (-.27, 1.58, .06)), mouth='yell' if u > .34 else 'flat', brow=-.7, eye=1.1, look_=(.7, 0), yaw=.2); [put('soft', T(-.02 + .15 * i, .03 + .02 * (i % 2), -1.0 + .12 * (i % 3)) @ RZ(i) @ S(.09, .06, .05), WHITE) for i in range(-3, 4)]; return cam((-.10, 1.55, 2.35), (-.14, 1.02, -1.0), 36, t, FLASH, hh=.4)
def s_biscuit(t, u, d): yard(); k = back(ramp(u, 0, .16)); dog(T(-.02, -.3 * (1 - k), 0) @ S(1.7), t, yaw=.12 * math.sin(t * 5), tilt=.18 * math.sin(t * 7), mouth=.7, tongue=True, eye=1.1, up=.4); return cam((0, 1.35, 2.7 - .25 * u), (0, .82, 0), 34, t, FRONT, hh=.5)
def slipper(M): put('soft', M @ S(.13, .04, .29), SLIDE); put('soft', M @ T(0, .05, .03) @ S(.14, .07, .11), SLIDE)
def s_dogrun(t, u, d):
    """With one of his slides. He hops after it on the other foot."""
    yard(); x = lerp(-.52, -.12, u / d); M = T(x, .06 * abs(math.sin(t * 11)), .55) @ RY(1.15) @ S(1.35); dog(M, t, walk=t * 16, eye=1.0, mouth=.4, yaw=.25); slipper(M @ T(0, .60, .62) @ RY(math.pi / 2)); you(T(lerp(-.80, -.52, u / d), .10 * abs(math.sin(t * 8)), -.75) @ RY(.75), t, hands=((.30, 1.22, .42), (-.34, 1.18, .30)), feet=((.11, .0, -.05), (-.11, .30, .10)), mouth='yell', brow=-.6, eye=1.05, look_=(.3, .4)); return cam((0, 1.45, 3.7), (.0, .80, 0), 34, t, FRONT, hh=.7)
def s_quiet(t, u, d): kitchen(); desk(); diane(T(.33, .82, -.52), t, eye=.7, nod=.10); a = .5 + .5 * math.sin(t * 5); sit(t, 0, hands=((.10, .84 + .05 * a, .46), (-.24, .82, .42)), mouth='wobble', brow=.8, by=4, eye=1.05, look_=(0, .5), nod=.12, sweat=True, lean=.16); lid(); return cam((.06, 1.48, 2.45 - .1 * u), (.07, 1.16, 0), 34, t, KIT, hh=.2)
def s_finger(t, u, d): k = ramp(u, .05, d - .2); n = int(k * 7.99); return screen(t, u, d, None, 'smile', 'Biscuit'[:n], '', 1.0, BANKB, finger=.5 + .5 * math.sin(k * 7.99 * 2 * math.pi - 1.5), zoom=.05 * u)
def s_corr(t, u, d):
    a = screen(t, u, d, corr, 'joy', 'BISCUIT!', 'CORRECT', 1.0, GR, zoom=.06 + .16 * back(ramp(u, 0, .2)), shake=.010 * (1 if t < corr.t1 else .3)); return a
def s_confetti(t, u, d):
    kitchen(); desk(); r = np.random.default_rng(5); diane(T(.33, .82, -.52), 1.0, eye=.22, nod=.08); sit(t, 0, hands=((.12, .95, .50), (-.12, .95, .50)), mouth='grit', brow=1.0, by=8, eye=1.2, look_=(0, 0), lean=.04); lid(); return cam((.05, 1.50, 2.6), (.07, 1.16, 0), 34, t, KIT, hh=.3)
def s_noturn(t, u, d):
    """He freezes. Only the eyes go sideways, and she comes up behind his shoulder."""
    kitchen(); k = ease(ramp(u, .25, 1.0)); diane(T(.27, lerp(.78, .96, k), -.44), 1.0, eye=.5, nod=.05, yaw=-.12); sit(1.0, 0, mouth='grit', brow=1.0, by=8, eye=1.1, look_=(.95 * ease(ramp(u, .45, .60)), 0), sweat=True, hands=((.12, .84, .46), (-.12, .84, .46))); return cam((.08, 1.42, 2.05 - .25 * ease(u / d)), (.10, 1.26, -.1), 34, t, KIT, hh=.12)
def s_over(t, u, d):
    """From behind her: everything on the screen can be read from here."""
    back_room(False); put('soft', T(0, .74, .0) @ S(2.4, .07, .9), WOOD); laptop(T(-.02, .778, -.22) @ S(1.12), ('bank', 'over'), bankpage('smile', 0, 'Biscuit', 'FAVORITE PET', 1.0, GR), h=.589); you(T(-.52, 0, .72) @ RY(math.pi - .1), 1.0, hip=.60, feet=((.12, 0, .40), (-.12, 0, .40)), hands=((.12, .84, .46), (-.12, .84, .46)), lean=.05); diane(T(.44, .66, 1.35) @ RY(math.pi + .15), t, pearls=True); put('soft', T(.44, .62, 1.35) @ S(.46, .06, .42), WOOD); return cam((.06, 1.62, 4.05 - .35 * ease(u / d)), (0, 1.08, 0), 34, t, KIT, hh=.2)
def catface(t, u, d, z, e): kitchen(); diane(T(0, .82, -.52), 1.0, eye=e, nod=.0); return cam((0, 1.38, z - .10 * u), (0, 1.33, -.52), 34, t, KIT, hh=.08)
def s_sawfeel(t, u, d): return catface(t, u, d, .85, .55)
def s_sawboat(t, u, d): return catface(t, u, d, .42, lerp(.62, .30, ease(ramp(u, .15, .5))))
def s_phone(t, u, d):
    kitchen(); k = back(ramp(u, .0, .28)); M = T(.06, .93, -1.45); diane(M, t, eye=.5, yaw=.15, paw=.95); put('soft', T(-.42, 1.00, -1.42) @ S(.30, .12, .24), RED); put('cyl20', T(-.42, 1.065, -1.36) @ S(.075, .02, .075), WHITE); h = at(M @ S(1.25), (-.145, .46, .10)); handset(T(h[0], lerp(1.1, h[1], k), h[2] + .02) @ RY(1.2) @ RZ(.18) @ S(1.35)); P = [(-.30, 1.02, -1.36), (-.27, .97, -1.22), (-.19, 1.10, -1.20), (h[0], h[1] - .15, h[2])]; [put('cyl', along(a, b, .010), INK) for a, b in zip(P, P[1:])]; sit(1.0, 0, M=T(-.02, -.60, 0) @ S(.01)) if 0 else None; return cam((-.06, 1.50, .80 - .15 * u), (-.08, 1.20, -1.45), 34, t, KIT, hh=.2)
def hall(): room(rgb('D9826A'), rgb('A8683F'), -1.4); put('soft', T(0, .012, .2) @ S(1.3, .02, 1.0), rgb('4F8F86'))
def doorway(open_=0.0, sh=0.0):
    [put('soft', T(s * .60, 1.12, -1.32) @ S(.14, 2.26, .16), WHITE) for s in (1, -1)]; put('soft', T(0, 2.30, -1.32) @ S(1.36, .16, .16), WHITE)
    if open_ > 0: put('box', T(0, 1.11, -1.335) @ S(1.06, 2.22, .02), rgb('131A44'), .9)
    D_ = T(-.53, 0, -1.30) @ RY(-1.75 * open_) @ T(.53 + sh, 1.11, 0); put('soft', D_ @ S(1.06, 2.20, .07), rgb('3F6FD8')); [put('soft', D_ @ T(x, y, .035) @ S(.36, .74, .03), mix(rgb('3F6FD8'), WHITE, .12)) for x in (-.24, .24) for y in (-.52, .46)]; put('ball', D_ @ T(.42, -.06, .07) @ S(.05), GOLD)
def s_clock(t, u, d): hall(); C_ = T(0, 1.62, -1.30); put('cyl20', C_ @ RX(math.pi / 2) @ S(.40, .10, .40), INK); k = ease(ramp(u, .05, .75)); put('cyl20', C_ @ T(0, 0, .03) @ RX(math.pi / 2) @ S(.36, .10, .36), WHITE); [put('box', C_ @ RZ(-i * math.pi / 6) @ T(0, .30, .085) @ S(.02, .06, .01), INK) for i in range(12)]; put('soft', C_ @ RZ(-5.0) @ T(0, .09, .09) @ S(.035, .20, .02), INK); put('soft', C_ @ RZ(-(.3 + .945 * k)) @ T(0, .14, .10) @ S(.025, .30, .02), RED); return cam((0, 1.55, 1.35), (0, 1.40, -1.3), 34, t, KIT, hh=.2)
def s_knock(t, u, d): hall(); w = u - (end.at(6) - end.t0 + .02); j = sum(.018 * math.exp(-max(0, w - q) * 26) for q in (0, .20, .40) if w >= q); doorway(0, j); you(T(-.30, 0, -.15) @ RY(math.pi - .55), t, hands=((.16, 1.0, .24), (-.16, 1.0, .24)), mouth='wobble', brow=1.0, eye=1.15, yaw=.95, look_=(-.4, 0)); return cam((.04, 1.60, 3.4 - .2 * u), (.02, 1.08, -.8), 34, t, KIT, hh=.3)
def s_kevin(t, u, d): hall(); k = out(ramp(u, .0, .24)); doorway(.05 + .95 * k); put('cyl20', T(0, .015, -.92) @ S(.46, .012, .24), rgb('7FD0F2'), .2); kevin(T(0, .0, lerp(-1.95, -1.02, ease(ramp(u, .12, .34)))), 1.0, mouth='flat', brow=-.4, eye=.8, hands=((.30, .74, .06), (-.30, .74, .06))); drips(T(0, .1, -.85), t, .30, 1.3, 14) if u > .3 else None; return cam((0, 1.52, 2.75 - .15 * u), (0, 1.06, -1.0), 34, t, KIT, hh=.3)
def s_stare(t, u, d):
    """Seventeen years of lake."""
    hall(); doorway(1); kevin(T(0, 0, -1.02), 1.0, mouth='flat', brow=-.5, eye=.62, nod=.04); drips(T(0, .9, -.80), t, .24, .85, 9, 5); return cam((0, 1.50, 1.05 - .12 * u), (0, 1.33, -1.0), 34, t, KIT, hh=.12)
def s_wet(t, u, d):
    hall(); doorway(1); put('cyl20', T(0, .015, -.85) @ S(.62 + .04 * u, .012, .36), rgb('7FD0F2'), .2); kevin(T(0, 0, -1.02), 1.0, mouth='flat', brow=-.5, eye=.75, look_=(-.7, .1), yaw=-.15, hands=((.30, .74, .06), (-.30, .74, .06))); drips(T(0, .1, -.85), t, .30, 1.3, 14)
    k = ease(ramp(t, end.t1 + .02, end.t1 + .35)); you(T(-.44, 0, -.10) @ RY(math.pi - .30), 1.0, hands=((.16, .95, .24), (-.16, .95, .24)), mouth='wobble', brow=1.0, by=8, eye=1.15, yaw=1.25 * k + .2, look_=(0, 0)); diane(T(.40, 0, -.30) @ RY(.0 - .35), t, eye=.45, shades=True); return cam((0, 1.50, 3.35 - .1 * u), (0, .98, -.7), 34, t, KIT, hh=.2)
SHOTS_ = [(0, s_weak), (weak.t1 + .03, s_offended), (cap.at(4) - .10, s_cap), (feel.t0 - .06, s_feel), (fine.t0 - .05, s_fine), (fine.at(5) - .05, s_lonely), (honey.t0 - .08, s_honey), (honey.at(2) - .06, s_secret), (boat.t0 - .05, s_types), (boat.at(9) - .10, s_boat), (boat.t1 + .10, s_enter), (holy.t0 - .05, s_holy), (strong.t0 - .06, s_strong), (quest.t0 - .06, s_quest), (easy.t0 - .05, s_easy), (easy.at(5) - .06, s_diane), (easy.at(9) - .05, s_behind), (wrong.t0 - .08, s_wrong), (wrong.t1 + .12, s_catbeat), (rem.t0 - .05, s_rem), (rem.at(9) - .08, s_mad), (rem.at(15) - .05, s_biscuit), (rem.at(17) - .05, s_dogrun), (quiet.t0 - .05, s_quiet), (quiet.at(5) - .08, s_finger), (corr.t0 - .06, s_corr), (corr.t1 + .10, s_confetti), (turn.t0 - .08, s_noturn), (turn.at(4) - .08, s_over), (turn.at(12) - .06, s_sawfeel), (turn.at(16) - .05, s_sawboat), (phone.t0 - .05, s_phone), (end.t0 - .06, s_clock), (end.at(3) - .06, s_knock), (end.at(9) - .10, s_kevin), (end.words[10][2] + .10, s_stare), (end.at(11) - .06, s_wet)]
def clock(f):
    def g(t, u, d): TN[0] = t; return f(t, u, d)
    g.__name__ = f.__name__; return g
play([(a, clock(f)) for a, f in SHOTS_], TOTAL)
if __name__ == '__main__': main('gg06')
