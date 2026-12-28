"""Long 8, shots of June and July: a holiday in the middle of the night, a dance at two ends of the world, a bed that is pushed to the heater, and then a radio that says nothing."""
from L8_b import *

def hat8(c, x, y, r, k=1.0, rot=.18, col='FF6F96', dots='FFC83A'):
    """A paper hat on top of his cap."""
    with At(c, x + r * .05, y - r * 1.28, r * k, rot): sv(c, 'M-.40 .10 L0 -.95 L.40 .10 C.2 .20 -.2 .20 -.40 .10 Z'); fs(c, col, .10); [(disc(c, dx, dy, .07), fl8(c, dots)) for dx, dy in ((-.12, -.12), (.12, -.30), (.0, -.58), (.2, .02))]; disc(c, 0, -.98, .13); fs(c, dots, .08)
def card3(c, t, u, d): card8(c, t, u, d, lambda c: plain8(c, 'night8', 640, t, turn=turn8(t)), 'frost', 'JUNE')
def c_worst(c, t, u, d):
    fl = at_(t, A('n3a', 3) + .05, .7)
    with Look(c, 1330, 440, 1.62): himroom(c, t, 1, .48, out=False, showbed=False, mic=False, cal=None, wallextra=lambda c: (cal8(c, 1530, 360, 190, 'JUN', None, 10), cal8(c, 1530, 360, 190, 'MAY', None, 31, flip=fl) if fl < .99 else None)); 
    X, Y, r = 560, 500, 180; sh = 3 * math.sin(t * 50); sv(c, f'M{X - 330} {H + 20} C{X - 350} {Y + 250} {X - 260} {Y + 150} {X - 150} {Y + 120} L{X + 150} {Y + 120} C{X + 260} {Y + 150} {X + 350} {Y + 250} {X + 330} {H + 20} Z'); fill_stroke(c, rgb('2F6FD0'), 18); [(rr(c, X - 270 + 150 * i, Y + 300 + 120 * (i % 2), 74, 74, 12), fillc(c, 'FFF1DC', .9)) for i in range(4)]
    rr(c, X - 116, Y + 150, 232, 74, 34); fill_stroke(c, mix(TEAL, INK, .22), 18); head(c, X + sh, Y, r, mood='tired' if t < A('n3a', 5) else 'cold', look=(.3, .1), talk=.8 * abs(math.sin(t * 13)) if t > A('n3a', 6) else 0, blink=bl(t)); mic8(c, X + 190, Y + 200, 120, .3, (1100, 1000), 1); disc(c, X + 178, Y + 236, 44); fill_stroke(c, EMBER, 16)
def c_wow(c, t, u, d):
    with Look(c, 1040, 470, 1.55): juneroom(c, t, out=False, showbed=False, mic=False, clock_=420, cal=('JUN', None, 10))
    X, Y, r = 800, 450, 185; one = t < A('j8', 2) - .15; jbust8(c, X, Y, r, t, hands=((-1.25, 2.9), (1.25, 2.9)), bends=(1, -1), mood='shock' if one else 'flat', talk=talk('j8', t), look=(0, 0) if one else (.6, 0), tilt=0 if one else .08, blink=bl(t, 2))
def c_hundred(c, t, u, d):
    """Outside a hundred below, in the freezer zero."""
    f = lerp(-40, -100, ease((t - S0('n3b')) / 1.1)); plain8(c, 'night8', 640, t, turn=turn8(t))
    with light_('night8', .72): [flag8(c, 120 + 150 * i, 760 + 14 * i, 110 + 12 * i, t, .9, seed=i) for i in range(5)]; thermo8(c, 480, 768, 570, f, t)
    k = at_(t, A('n3b', 5) - .15, .35)
    if k > .01:
        c.save(); x0 = lerp(W + 200, 1000, k); poly(c, [(x0, -20), (W + 40, -20), (W + 40, H + 20), (x0 - 130, H + 20)]); c.clip()
        with Look(c, 1330, 560, 1.75): himroom(c, t, 1, .34, out=False, showbed=False, mic=False)
        with light_('day8'): thermo8(c, 1560, 640, 430, 0, t)
        c.restore(); line(c, [(x0, -20), (x0 - 130, H + 20)], 16, INK)
def c_infreezer(c, t, u, d):
    warm = t > A('n3b', 16) - .1
    def inn(c): hero(c, 0, -44, 380, pack=False, mood='cold' if not warm else 'happy', look=(0, .2), hands=((-.13, .12), (.13, .12)), feet=((-.05, 0), (.05, 0))); hx, hy = 0, -44 - 380 * .56 + 380 * .15; dinner8(c, 0, hy + 8, 116); [ln(c, [(-58, hy + 22), (58, hy + 26)], 15, 'E23B3B'), ln(c, [(30, hy + 24), (40, hy + 58)], 14, 'E23B3B')]
    with Look(c, 1480, 600, lin(u, d, 1.70, 1.80)): himroom(c, t, 1, .40, him=(FREEZE8, 560), showbed=False, mic=False, freezer=1.0, infreezer=inn, cal=None, clock_=600); label8(c, '0°F', FREEZE8 + 230, 520, 54, popk(u - .3), rgb('8FD0FF')); [puff(c, FREEZE8 - 120 + 60 * i, 690 - 60 * ((u * .5 + i * .3) % 1), 26, rgb('E9F6FF'), .5 * (1 - (u * .5 + i * .3) % 1)) for i in range(5)]
def c_dress(c, t, u, d):
    """One thing after the other, until nothing sticks out."""
    K = (S0('n3c') + .9, S0('n3c') + 1.6, S0('n3c') + 2.3, A('n3c', 13) - .05); i = sum(t >= q for q in K); q = t - ([0] + list(K))[i] if i else 9; z = 1 + .05 * math.exp(-q * 9)
    with Look(c, 1960, 520, 1.55): himroom(c, t, 1, .40, showbed=False, mic=False)
    with Cam(c, z, 860, 560):
        X, Y, r = 860, 440, 185
        if i == 0: bust(c, X, Y, r, t, hands=((-1.1, 3.1), (1.1, 3.1)), pack=False, mood='calm', look=(.4, 0))
        elif i == 1: bust(c, X, Y, r, t, hands=((-1.3, 2.9), (1.3, 2.9)), pack=False, mood='calm', look=(.2, .2)); [(rr(c, X - r * 1.3, Y + r * (1.5 + .5 * j), r * 2.6, r * .24, 10), fillc(c, rgb(('FFC83A', 'E8506A', '6FC48A', '4F8FE0')[j % 4]))) for j in range(6)]; rr(c, X - r * .8, Y + r * .85, r * 1.6, r * .62, r * .25); fill_stroke(c, rgb('E8506A'), 18)
        elif i == 2: rbust8(c, X, Y, r, t, hands=((-1.6, 2.9), (1.6, 2.9)), hood=0, mood='calm', look=(.2, 0))
        else: rbust8(c, X, Y, r, t, hands=((-1.9, 2.5), (1.9, 2.5)), hood=1, muff=1 if i > 3 else 0, mood='calm' if i == 3 else 'tired', look=(0, 0), blink=bl(t))
def c_skin(c, t, u, d):
    """Five minutes."""
    a = A('n3c', 20) - .1; plain8(c, 'night8', 700, t, turn=turn8(t)); k = pop(t, a, .25)
    with light_('night8', .86): rbust8(c, 640, 480, 195, t, hands=((-1.4, 3.0), (1.55, 1.05)), bends=(1, 1), muff=0, frost=.8, mood='cold', look=(1, -.1), shiver=.5)
    X, Y = 640 + 1.55 * 195, 480 + 1.05 * 195
    disc(c, 1380, 440, 270 * max(.02, k)); fill_stroke(c, PAPER, 20); v = clamp((t - a) / 1.3) 
    if k > .5: c.new_path(); c.move_to(1380, 440); c.arc(1380, 440, 236, -math.pi / 2, -math.pi / 2 + 2 * math.pi * v); c.close_path(); fillc(c, '8FD0FF'); [line(c, [(1380 + 236 * math.sin(i * math.pi / 6), 440 - 236 * math.cos(i * math.pi / 6)), (1380 + 206 * math.sin(i * math.pi / 6), 440 - 206 * math.cos(i * math.pi / 6))], 9, INK) for i in range(12)]; rr(c, 1352, 130, 56, 44, 10); fill_stroke(c, EMBER, 12); text(c, '5 MIN', 1380, 476, 104 * min(1, k), INK, stroke=0)
FLX = [180 + 330 * i for i in range(9)]
def walk8(c, x, y, s, ph, t, **k): red8(c, x, y, s, feet=((.17 * math.cos(ph), -.05 * max(0, math.sin(ph))), (-.17 * math.cos(ph), -.05 * max(0, -math.sin(ph)))), lean=.10, **k)
def c_flags(c, t, u, d):
    w = lerp(260, 1500, clamp(u / (d - 1.5))); cx = lerp(300, 900, ease(u / (d - 1.2))); go = u < d - 1.5; plain8(c, 'night8', 640, t, dx=-cx * .25, turn=turn8(t), aur=.55)
    c.save(); c.translate(-cx + 300, 0)
    with light_('night8', .66):
        hut_out(c, 90, 800, 420, 'him', t, win=1, face=-1); [flag8(c, FLX[i] + 260, 850, 230, t, .8, seed=i) for i in range(6)]; thermo8(c, 1760, 806, 390, -98, t)
        with light_('night8', .84): (walk8(c, w, 930, 360, t * 9, t, lan=1, hands=((-.20, .18), (.27, .06)), muff=1, frost=.5, mood='calm', look=(1, 0)) if go else red8(c, w, 930, 360, lan=None, hands=((.12, .10), (.24, .02 + .015 * math.sin(t * 20))), muff=1, frost=.6, mood='calm', look=(1, .3)))
    screen(c, w + 100, 860, 420, 'FFB45A', .30); k = popk(u - (d - 1.35), .25)
    if k > .02:
        with At(c, w - 60, 470, k, -.05): rr(c, -190, -150, 380, 250, 14); fill_stroke(c, PAPER, 12); [line(c, [(-150, -88 + 58 * i), (150, -88 + 58 * i)], 4, rgb('B9C6E0')) for i in range(3)]; [text(c, 'COLD', 0, -98 + 58 * i, 54, rgb('2F4A9A'), font='Patrick Hand', bold=True) for i in range(4)]
    c.restore()
def c_middle(c, t, u, d):
    sky8(c, 'night8', 380, t, turn=turn8(t)); q = path8([(S0('n3d') - .2, 81), (S0('n3d') + .9, 91.5), (S0('n3d') + 60, 91.5)])(t); px, py = under8(c, t, q, names=0, y=380, h=470, w=1240)
    with light_('night8', .8): hut_out(c, 960, 386, 250, 'him', t, win=1); hero(c, 1150, 382, 150, mood='calm', look=(-.2, .9), pack=False)
    k = pop(t, A('n3d', 1) - .1); label8(c, 'JUNE 21', px, py - 118, 66, k, SUN); k2 = pop(t, A('n3d', 6) - .05)
    if k2 > .02: [line(c, [(px + s * 78, py), (px + s * lerp(80, 560, ease((t - A('n3d', 6)) / .7)), py)], 6, (1, 1, 1), .6) for s in (-1, 1)]; label8(c, 'HALFWAY', px, py - 214 + 0, 0.1, 0)
def c_noon(c, t, u, d):
    space8(c, t, turn8(t)); sun8(c, 360, 190, 120); globe8(c, 1000, 470, 270, t, spin=70, sun=math.pi, lat=.46, huts=1.45, lit=(1, 0)); k = pop(t, A('n3d', 17) - .05); label8(c, 'NOON', 1330, 130, 78, k, SUN); label8(c, 'MIDNIGHT', 1390, 800, 64, pop(t, S0('n3d') + 4.4), rgb('B9C6F2'))
def table8(c, x, y, w=330, cloth='E23B3B', things=None):
    ink = inkk(); [(rr(c, x + s * w * .40 - 9, y - 130, 18, 130, 5), fs(c, 'B0774F', 8)) for s in (-1, 1)]; sv(c, f'M{x - w / 2} {y - 160} L{x + w / 2} {y - 160} L{x + w / 2 + 6} {y - 84} L{x + w * .30} {y - 100} L{x + w * .12} {y - 78} L{x - w * .1} {y - 100} L{x - w * .32} {y - 80} L{x - w / 2 - 6} {y - 90} Z'); fs(c, cloth, 10); things(c) if things else None
def confetti8(c, x, y, u, r=430, n=60, seed=2, up=1):
    if not 0 < u < 2.4: return
    R = random.Random(seed)
    for i in range(n):
        a = R.uniform(-math.pi, 0); q = r * R.uniform(.35, 1.1); v = min(1, u / .5); px = x + q * math.cos(a) * out_cubic(v) + 18 * math.sin(t_ := u * 5 + i); py = y + q * math.sin(a) * out_cubic(v) * .9 + 170 * max(0, u - .3) ** 1.6; c.save(); c.translate(px, py); c.rotate(u * R.uniform(-6, 6) + i); c.scale(1, abs(math.cos(u * 7 + i)) + .1); c.rectangle(-8, -5, 16, 10); fillc(c, ('FF6F96', 'FFC83A', '5CCBDD', '6FC48A', 'FFFFFF')[i % 5], clamp((2.4 - u) * 2)); c.restore()
def c_dinner(c, t, u, d):
    a = S0('j9'); hp = pop(t, a - .1, .25); cf = t - a
    def top(c):
        himroom(c, t, 0, .56, him=HB(1200), mic=False, bed=BEDL, clock_=0, fd=.3, vol=.8, holes=[hole(1300, 740, 420, .8)], front=lambda c: (hero(c, 1200, FL8 + 8, HS, pack=False, mood='calm' if cf < 0 else 'laugh', look=(0, .3), hands=((-.17, .06), (.17, .06)) if cf < 0 else ((-.24, -.24), (.24, -.24))), hat8(c, 1200, FL8 + 8 - HS * .745, HS * .185, hp) if hp > .02 else None, table8(c, 1200, FL8 + 20, 360, '2F6FD0', lambda c: (dinner8(c, 1160, FL8 - 158, 120), glow(c, 1320, FL8 - 190, 220, rgb('FFC25A'), .6), lantern(c, 1320, FL8 - 186, 86, 1))), confetti8(c, 1200, 560, cf)))
    def bot(c):
        juneroom(c, t, mic=False, clock_=720, front=lambda c: (june8(c, 1200, FL8 + 8, HS, t, mood='calm' if cf < 0 else 'laugh', look=(0, .3), talk=talk('j9', t), hat=hp * .9, hands=((-.17, .06), (.17, .06)) if cf < 0 else ((-.24, -.24), (.24, -.24))), table8(c, 1200, FL8 + 20, 360, 'FFFFFF', lambda c: (oval(c, 1170, FL8 - 146, 62, 13), fs(c, 'FFF6E4', 7), sv(c, f'M1126 {FL8 - 152} L1214 {FL8 - 152} L1170 {FL8 - 208} Z'), fs(c, 'F2D9A0', 8), ln(c, [(1140, FL8 - 170), (1200, FL8 - 170)], 9, '6FC48A'), rr(c, 1290, FL8 - 214, 40, 56, 7), fs(c, 'FF9A3E', 7))), confetti8(c, 1200, 560, cf, seed=5)))
    twin8(c, t, top, bot, .62, band=30)
def record8(c, x, y, s, t, arm=0.0, spin=1.0):
    """June's record player."""
    with At(c, x, y, s):
        rr(c, -.62, -.30, 1.24, .60, .06); fs(c, 'FF6F96', .024); rr(c, -.57, -.26, 1.14, .52, .04); fs(c, 'FFF6E4', .016); c.save(); c.scale(1, .52); c.translate(-.12, 0); disc(c, 0, 0, .43); fs(c, '1C2036', .022); [(disc(c, 0, 0, q), c.set_source_rgba(1, 1, 1, .16), c.set_line_width(.008), c.stroke()) for q in (.37, .32, .27, .22)]; c.rotate(t * 3.5 * spin); disc(c, 0, 0, .15); fs(c, 'FFC83A', .014); ln(c, [(-.09, 0), (.09, 0)], .02, 'E23B3B'); disc(c, 0, 0, .02); fl8(c, INK); c.new_path(); c.arc(0, 0, .30, .2, .7); c.set_source_rgba(1, 1, 1, .5); c.set_line_width(.03); c.stroke(); c.restore()
        a = lerp(-.05, .42, arm); px, py = .46, -.17; qx, qy = px - .34 * math.sin(a + .25), py + .36 * math.cos(a + .25) * .8; ln(c, [(px, py), (qx, qy)], .050, inkk(), 1, 1); ln(c, [(px, py), (qx, qy)], .024, 'C9D3EC'); disc(c, px, py, .055); fs(c, '8C94B4', .018); rr(c, qx - .05, qy - .03, .10, .07, .02); fs(c, '3C4468', .014)
def note8(c, x, y, s, a=1.0, rot=0.0, two=False, col=PAPER):
    c.push_group()
    with At(c, x, y, s, rot): oval(c, 0, 0, .20, .15, -.4); fill_stroke(c, col, .08); line(c, [(.17, -.04), (.17, -.70)], .10, col); line(c, [(.17, -.70), (.42, -.52)] if not two else [(.17, -.70), (.66, -.78)], .12, col); (oval(c, .49, -.08, .20, .15, -.4), fill_stroke(c, col, .08), line(c, [(.66, -.12), (.66, -.78)], .10, col)) if two else None
    g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
def c_song(c, t, u, d):
    dn = at_(t, T_DANCE - .45, .4); X, Y, r = 520, 420, 178
    with Look(c, 1040, 470, 1.55): juneroom(c, t, out=False, showbed=False, mic=False, cal=('JUN', None, 20), clock_=722)
    on = t > T_DANCE; jbust8(c, X, Y, r, t, hands=((-1.1, 3.0), (lerp(3.2, 2.9, dn), lerp(1.4, 1.75, dn))) if not on else ((-.3, 2.6), (2.4, 1.0 + .06 * math.sin(t * 4))), bends=(1, 1), mood='calm' if not on else 'happy', look=(1, .5), hat=.9, tilt=.05 * math.sin(t * 3.6) if on else 0); c.rectangle(-20, 860, W + 40, 300); fill_stroke(c, rgb('E9A978'), 14); record8(c, 1200, 770, 560, t, dn, 1 if on else .3); mic8(c, X + 2.4 * r, Y + 1.0 * r - 50, 120, .5, (1500, 1000), 1) if on else None
    if on: [note8(c, 1150 + 90 * i + 40 * math.sin(t * 3 + i), 560 - 300 * v, 90, 1 - v, .2 * math.sin(t * 4 + i), i % 2 == 0, SUN if i % 2 else PAPER) for i in range(4) for v in (((t - T_DANCE) * .7 + i * .25) % 1,) if t - T_DANCE > i * .25]
def bar8(t): return (t - (T_DANCE if t < CS[4] else T_DANCE2)) / (3 * BEAT8)
def waltz(t, side=1, pull=0.0):
    """Feet, hands, lean and bounce of one waltz step. One bar to the left, one to the right."""
    b = bar8(t); i = math.floor(b); f = b - i; dr = 1 if i % 2 else -1; beat = f * 3; st = ease(clamp(beat)); cl = ease(clamp(beat - 1)); up = math.sin(math.pi * clamp((beat - .9) / 2.0)); x = dr * (st * .5 + cl * .5 - .5)       # where the body is, -.5 .. .5
    f1 = dr * (st - cl) * .17; feet = ((-.08 + (f1 if dr < 0 else -f1 * 0), -.035 * math.sin(math.pi * clamp(beat)) * (dr < 0) - .03 * math.sin(math.pi * clamp(beat - 1)) * (dr > 0)), (.08 + (f1 if dr > 0 else 0), -.035 * math.sin(math.pi * clamp(beat)) * (dr > 0) - .03 * math.sin(math.pi * clamp(beat - 1)) * (dr < 0)))
    return dict(x=x, up=up, lean=.10 * dr * math.sin(math.pi * f), feet=feet, hands=((-.27, -.04 + .03 * math.sin(b * 2 * math.pi)), (.16, .06)) if side > 0 else ((-.16, .06), (.27, -.04 + .03 * math.sin(b * 2 * math.pi))))
def dancers(c, t, who, x0, y, s=HS, amp=120, **k):
    w = waltz(t, 1 if who == 'him' else -1); x = x0 + amp * w['x'] * (1 if who == 'him' else -1); q = dict(feet=w['feet'] if who == 'him' else tuple((-fx, fy) for fx, fy in w['feet'][::-1]), hands=w['hands'], lean=w['lean'] * (1 if who == 'him' else -1), look=(0, -.1)); q.update(k); (hero if who == 'him' else june8)(c, x, y - 16 * w['up'], s, **q, **({'pack': False} if who == 'him' else {})); return x
def c_dance1(c, t, u, d):
    """The same steps, feet to feet."""
    def top(c):
        w = waltz(t); x = 1200 + 190 * w['x']; himroom(c, t, 0, .60, him=HB(x), mic=False, bed=BEDL, clock_=20, ball=1.0, fd=clamp((x - 840) / 700, -1, 1) * .5, vol=.8, talk=.6, holes=[(LAMP8[0], LAMP8[1] + 60, 520, .9, .7)], front=lambda c: (dancers(c, t, 'him', 1200, FL8 + 10, amp=190, mood='happy'), hat8(c, x + HS * w['lean'] * .30, FL8 + 10 - 16 * w['up'] - HS * .745, HS * .185)))
    def bot(c): juneroom(c, t, mic=False, clock_=740, front=lambda c: dancers(c, t, 'june', 1200, FL8 + 10, amp=190, mood='happy', hat=.9))
    twin8(c, t, top, bot, .5 * lin(u, d, 1.0, 1.10), band=30)
    for i in range(7): v = (t * .22 + i / 7) % 1; note8(c, 300 + 1330 * ((i * .37) % 1) + 30 * math.sin(t * 2 + i), 470 - 380 * v if i % 2 else 610 + 380 * v, 60, .9 * math.sin(math.pi * v), .3 * math.sin(t * 2 + i), i % 3 == 0, SUN if i % 2 else rgb('E8506A'))
def shoe8(c, x, y, s, rot=0.0, who='him', facing=1):
    with At(c, x, y, s, rot, facing):
        if who == 'him': rr(c, -.13, -3.4, .26, 3.05, .05); fillc(c, INK); rr(c, -.42, -.42, .92, .42, .18); fs(c, EMBER, .075); rr(c, -.42, -.10, .92, .11, .04); fs(c, mix(EMBER, INK, .3), .05)
        else: rr(c, -.20, -3.4, .30, 2.9, .05); fs(c, DENIM, .06); jboot8(c, 0, 0, 1.0)
def c_dance2(c, t, u, d):
    """You lead. She thinks she's leading."""
    a = A('n3f', 2); wr = (t - a) if t > a else 0; tug = .5 * math.sin(math.pi * clamp(wr / 1.3)); w = waltz(t); x = 960 + 330 * w['x']; xj = 960 + 330 * w['x'] + 260 * tug; xh = x + 190 * math.sin(math.pi * clamp((wr - .55) / 1.3)) * (wr > .55)
    c.rectangle(0, 0, W, 540); g = cairo.LinearGradient(0, 0, 0, 540); [g.add_color_stop_rgb(p, *rgb(q)) for p, q in ((0, '3A2748'), (1, '5A3866'))]; c.set_source(g); c.fill(); dots8(c, t, .9, 0, -40, W, 560); c.rectangle(0, 430, W, 110); fillc(c, '8A5636'); [line(c, [(q, 430), (q + (q - 960) * .12, 540)], 6, rgb('6E4128')) for q in range(-60, W + 100, 170)]
    c.rectangle(0, 540, W, 540); g = cairo.LinearGradient(0, 540, 0, H); [g.add_color_stop_rgb(p, *rgb(q)) for p, q in ((0, 'FFE7A6'), (1, 'FFF6D6'))]; c.set_source(g); c.fill(); c.rectangle(0, 540, W, 110); fillc(c, 'E8B98A'); [line(c, [(q, 650), (q - (q - 960) * .12, 540)], 6, rgb('C98F5C')) for q in range(-60, W + 100, 170)]
    band = 34; c.rectangle(0, 540 - band / 2, W, band); g = cairo.LinearGradient(0, 540 - band / 2, 0, 540 + band / 2); [g.add_color_stop_rgb(p, *rgb(q)) for p, q in ((0, '8FC4F0'), (.18, '3C5A9A'), (.36, '3A2A5E'), (.5, 'FF8A3C'), (.64, '3A2A5E'), (.82, '2A86B0'), (1, 'A6E0EE'))]; c.set_source(g); c.fill(); [line(c, [(0, 540 + s * band / 2), (W, 540 + s * band / 2)], 8, INK) for s in (-1, 1)]
    F = w['feet']
    for i, (fx, fy) in enumerate(F): X = xh + (fx * 1.6) * 760; shoe8(c, X, 520 + fy * 1500 - 26 * w['up'] * .6, 250, -.10 * w['up'], 'him')
    for i, (fx, fy) in enumerate(F):
        X = xj + (fx * 1.6) * 760; c.save(); c.translate(X, 560); c.rotate(math.pi); shoe8(c, 0, fy * 1500 - 26 * w['up'] * .6, 250, -.10 * w['up'], 'june', -1); c.restore()
    k = clamp(wr / .25) * clamp((2.4 - wr) / .3); label8(c, 'THIS WAY!', 1540, 860, 60, popk(wr - .15) * (1 if wr < 2.2 else 0), PAPER, PINK_D, rot=.05) if wr > 0 else None
def c_dance3(c, t, u, d):
    space8(c, t, turn8(t) * 3); z = lin(u, d, 1.16, .92); ro = .10 * math.sin(t * 1.8)
    def ex(c):
        for ang, who in ((0, 'june'), (math.pi, 'him')): c.save(); c.rotate(ang); c.scale(1 / 900, 1 / 900); w = waltz(t); dancers(c, t, who, 250, -878, 250, amp=70, mood='happy'); c.restore()
    globe8(c, 960, 480, 270 * z, t, spin=70 + t * 26, sun=math.pi, lat=.46, rot=ro, huts=1.35, lit=(1, 0), extra=ex)
    for i in range(10): v = (t * .25 + i / 10) % 1; a = i * 2.4; note8(c, 960 + (330 + 330 * v) * math.cos(a + t * .2), 480 + (250 + 230 * v) * math.sin(a + t * .2), 64, math.sin(math.pi * v), .3 * math.sin(t * 2 + i), i % 3 == 0, SUN if i % 2 else PAPER)
def c_ice(c, t, u, d):
    fr = lerp(.25, .95, ease(u / d)); sh = 2.5 * math.sin(t * 52)
    with Look(c, 520, 530, lin(u, d, 1.62, 1.72)): himroom(c, t, 0, .66, frost=fr, radio_on=1, clock_=60, holes=[hole(330, 620, 340, .58), hole(WINX, WINY, 300, .4)], vol=.85, fd=-.8, sleeper=lambda c: hlie8(c, sh * .3, 0, 56, t, up=.05, mood='cold', look=(.3, -.7)))
    breath(c, 610, 660, 70, t, 1.7, .6); label8(c, '-104°F', 1500, 250, 88, pop(t, S0('n3g') + .5), rgb('8FD0FF'))
def pushing(c, t, x, going):
    """Him behind the bed (left of it), pushing it to the right."""
    ph = t * 9; feet = ((-.14 + .10 * math.cos(ph), -.04 * max(0, math.sin(ph))), (.02 - .10 * math.cos(ph), -.04 * max(0, -math.sin(ph)))) if going else ((-.12, 0), (.06, 0)); return hero(c, x - 330, FL8 + 14, HS * .96, pack=False, lean=.42 if going else .12, feet=feet, hands=((.24, .10), (.25, .13)), mood='cross' if going else 'happy', look=(.6, .2) if going else (.2, -.4), blink=0)
def c_bed(c, t, u, d):
    """One picture, no cut: the bed goes to the heater, the flower looks after him, and her voice gets smaller."""
    x = bedx8(t); go = BED0 < t < BED1; done = t > BED1 + .25; tk = talk('j10', t); v = vol8(t); hx = x - 330 + 60
    with Look(c, lin(u, d, 1130, 1190), 486, lin(u, d, 1.0, 1.07)): himroom(c, t, 1, .50, him=(hx, 590) if not done else (x - 150, 720), frost=.95, talk=tk * v, clock_=70, bed=x, roll=(x - BEDL) / 18, front=(lambda c: pushing(c, t, x, go)) if not done else None, sleeper=(lambda c: hlie8(c, 0, 0, 56, t, up=.10, mood='happy', look=(-.6, -.2))) if done else None)
    if tk * v > .03: waves8(c, lerp(1010, 980, u / d), 590, t, tk * v, r=100 * (.4 + .6 * v))
def c_knock(c, t, u, d):
    """Good night. Nobody answers."""
    uh = knocku(t, 'him'); h = knockhand(t, 'him')
    with Look(c, 1500, 640, lin(u, d, 1.62, 1.68)):
        himroom(c, t, 0, .66, holes=[hole(1310, 760, 360, .62)], mic=False, clock_=75, sleeper=lambda c: hlie8(c, 0, 0, 56, t, up=.12, mood='calm', look=(-.8, .9), tilt=-.12)); X = bedx8(t) - 262; line(c, [(X + 30, 780), (X - 26, 850), (X - 22, 918 - 40 * h)], 50, INK); line(c, [(X + 30, 780), (X - 26, 850), (X - 22, 918 - 40 * h)], 32, TEAL); disc(c, X - 22, 922 - 40 * h, 30); fill_stroke(c, EMBER, 11); knock8(c, X - 40, 926, 80, uh)
def c_seven(c, t, u, d):
    s = t - A('n3h', 9); w = t > A('n3h', 12)
    with Look(c, 1180, 520, lin(u, d, 1.22, 1.30)): himroom(c, t, 1, .44, him=(1310, 700), clock_=420, mic=False, sleeper=lambda c: hlie8(c, 0, 0, 56, t, up=.72, mood='happy' if not w else 'calm' if t < S1('n3h') + .6 else 'sad', look=(-1, -.1), blink=bl(t)))

# ---------------- June's gone ----------------
def card4(c, t, u, d): card8(c, t, u, d, lambda c: (plain8(c, 'night8', 640, t, turn=turn8(t)), snow(c, t, 1.6, .7, .8, (0, 1), .9)), 'snow', 'STILL JUNE')
def d_gone(c, t, u, d):
    with Look(c, 1210, 560, lin(u, d, 1.95, 1.85)): himroom(c, t, 1, .52, out=False, clock_=430, mic=False, cal=None, sleeper=lambda c: hlie8(c, 0, 0, 56, t, up=.74, mood='sad', look=(-1, -.1), blink=bl(t)))
def d_wait(c, t, u, d):
    w = t > A('n4b', 6) - .3; lean = at_(t, A('n4b', 6) - .4, .5)
    with Look(c, 1080, 520, 1.9): himroom(c, t, 1, .50, out=False, showbed=False, mic=False, clock_=441, cal=None)
    X, Y, r = lerp(1560, 1500, lean), lerp(480, 560, lean), 180; bust(c, X, Y, r, t, hands=((-.62, 1.35) if not w else (-1.3, 1.9), (1.1, 3.1)), bends=(1, -1), pack=False, mood='calm' if t < A('n4b', 5) else 'sad' if not w else 'shock', look=(-1, 0), tilt=-.30 * lean, talk=.8 * abs(math.sin(t * 13)) if t < Z('n4b', 3) else 0, blink=bl(t, 1.1)); mic8(c, X - .62 * r, Y + 1.35 * r - 46, 120, -.2, (980, 960), 1) if not w else None
def plug8(c, x, y, s, rot=0.0, cord=None):
    if cord: P = sagline((x - s * .5 * math.cos(rot), y - s * .5 * math.sin(rot)), cord, 40, 24); line(c, P, s * .20, INK); line(c, P, s * .09, rgb('5B6688'))
    with At(c, x, y, s, rot): rr(c, -.42, -.24, .60, .48, .10); fs(c, '5B6688', .07); [(rr(c, .16, k * .13 - .035, .24, .07, .02), fs(c, 'E9EEF8', .045)) for k in (-1, 1)]
def tick8(c, x, y, s, k=1.0, ok=True):
    if k < .02: return
    with At(c, x, y, s * k): disc(c, 0, 0, 1); fill_stroke(c, rgb('39C46D' if ok else 'E23B3B'), .16); line(c, [(-.42, .05), (-.10, .38), (.48, -.34)], .26, PAPER) if ok else (line(c, [(-.36, -.36), (.36, .36)], .26, PAPER), line(c, [(.36, -.36), (-.36, .36)], .26, PAPER))
def d_check(c, t, u, d):
    with Look(c, 1080, 520, 1.6): himroom(c, t, 1, .50, out=False, showbed=False, mic=False, clock_=455, radio_on=1)
    X, Y, r = 480, 480, 172; two = t > A('n4c', 4) - .1; bust(c, X, Y, r, t, hands=((-1.1, 3.1), (2.1, 2.0 + .06 * math.sin(t * 16))), bends=(1, 1), pack=False, mood='cross' if not two else 'calm', look=(1, .4), blink=bl(t)); px, py = X + 2.35 * r, Y + 1.85 * r
    if not two: plug8(c, px + 70, py - 10, 230, .1 * math.sin(t * 8), (1500, 1100)); tick8(c, px + 200, py - 170, 58, pop(t, A('n4c', 3) + .15))
    else:
        with At(c, px + 80, py - 20, 1, .1 * math.sin(t * 7)): rr(c, -130, -44, 260, 88, 20); fs(c, 'DCEBFA', 13); [(rr(c, k * 118 - 34, -56, 68, 112, 14), fs(c, 'C9A24A', 13)) for k in (-1, 1)]; curve(c, 'M-84 0 C-50 -26 -30 26 0 0 C30 -26 50 26 84 0', 9, '5A4A3A')
        tick8(c, px + 230, py - 180, 58, pop(t, A('n4c', 6) + .15))
def d_mast(c, t, u, d):
    """What is left: the antenna. And that is outside."""
    v = at_(t, A('n4c', 15) - .2, 1.3)
    with Look(c, lerp(560, 505, v), lerp(480, 470, v), lerp(1.7, 2.5, v)): himroom(c, t, 1, .52, out=False, showbed=False, view=lambda c: hview(c, t, 'night8', snowing=.85, lamp=1, k=.36, y0=560), frost=.35, clock_=460, mid=lambda c: hero(c, 690, FL8 + 8, HS, pack=False, facing=-1, mood='sad', look=(-1, -.4), hands=((-.17, .17), (.17, .17))))
def d_storm(c, t, u, d):
    o = at_(t, A('n4d', 1) - .1, .22) * (1 - at_(t, S0('n4d') + 1.85, .22)); x = 1770 - 90 * o; sh = shake(t, S0('n4d') + 2.0, 10, 9, 40)
    with Look(c, 1720 + sh, 540, 1.42):
        himroom(c, t, 1, .46, him=HB(x), door=o, dfrost=1, showbed=False, mic=False, lampsw=.35 * o * math.sin(t * 9), clock_=470, dout=lambda c: (c.set_source_rgb(*rgb('A9B9D0')), c.paint()), front=lambda c: hero(c, x, FL8 + 10, HS, pack=False, facing=1, lean=-.35 * o, mood='shock' if o > .3 else 'calm', look=(1, 0), hands=((.24, .02), (.26, .06)) if o < .5 else ((-.10, -.22), (.12, -.24)), feet=((-.12, 0), (.14, 0))))
    if o > .05: c.save(); gust8(c, t, .95 * o, 30); snow(c, t, 3.0, .5, .9 * o, (0, 1, 2), 1.0); c.restore(); white8(c, .20 * o)
def d_rule(c, t, u, d):
    """How far one can see."""
    c.set_source_rgb(*rgb('9AADC8')); c.paint(); plain8(c, 'white8', 640, t); k = pop(t, A('n4d', 9) - .1); st = t > A('n4d', 12) - .08
    with light_('white8', .74): [flag8(c, 1040 - 190 * i, 800 - 12 * i, 230 - 16 * i, t, 1.0, a=max(0, 1 - i * .27), seed=i) for i in range(5)]; hut_out(c, 1480, 800, 520, 'him', t, win=1, snow_=1, smoke_=0)
    snow(c, t, 3.2, .5, 1, (0, 1, 2), 1.0); gust8(c, t, .8, 24); white8(c, .16)
    if k > .02: line(c, [(560, 848), (lerp(560, 1240, min(1, k)), 848)], 10, INK); [line(c, [(q, 828), (q, 868)], 10, INK) for q in (560, lerp(560, 1240, min(1, k)))]; label8(c, '100 FEET', 900, 480, 84, k * (0 if st else 1), PAPER)
    ks = t - A('n4d', 12) + .08
    if ks > 0:
        from longform import stamp
        with Cam(c, 1, 720, 470): rr(c, 330, 330, 780, 260, 36) if ks > .05 else None; (fill_stroke(c, rgb('E23B3B'), 18), rr(c, 354, 354, 732, 212, 24), c.set_source_rgb(*PAPER), c.set_line_width(8), c.stroke()) if ks > .05 else None; text(c, 'STAY IN', 720, 512, 150 * (1 + .5 * (1 - out_cubic(ks / .16))), PAPER) if ks > .05 else None
def d_nine(c, t, u, d):
    n = int(clamp((t - A('n4d', 23)) / (S1('n4d') + .25 - A('n4d', 23))) * 9 + .001); fl = .9 + .1 * math.sin(t * 31)
    with Look(c, 1780, 560, 1.5):
        himroom(c, t, fl, .52, him=(1660, 640), showbed=False, mic=False, dfrost=1, clock_=(t * 1500) % 720, cal=None, wallextra=lambda c: tally8(c, n, 1330, 330, 10, 46, 'FFF1DC'), front=lambda c: red8(c, 1660, FL8 + 10, HS * .94, crouch=.9, feet=((.10, 0), (.20, 0)), hands=((.06, .22), (.18, .22)), lan=1, facing=1, mood='sad' if n < 9 else 'calm', look=(1, -.1), blink=bl(t))) 
    snow(c, t, 2.0, .5, .0, (0,))
# the way to the mast: flags every 420, he reaches one at every "flag"
FT = [A('n4e', 6), A('n4e', 8), A('n4e', 10)]
WALK1 = path8([(S0('n4e') - .2, 60), (S0('n4e') + 1.1, 200), (FT[0] + .1, 560), (FT[0] + .35, 575), (FT[1] + .1, 980), (FT[1] + .35, 995), (FT[2] + .1, 1400), (FT[2] + .8, 1450)])
def d_flag(c, t, u, d):
    x = WALK1(t); x2 = WALK1(t - .05); sp = (x - x2) / .05; cx = path8([(S0('n4e') - .2, 700), (FT[2] + .8, 1080)])(t); plain8(c, 'aur8', 640, t, dx=-(cx - 700) * .2, turn=turn8(t), aur=.8); c.save(); c.translate(960 - cx, 0)
    with light_('aur8', .66):
        hut_out(c, 40, 800, 430, 'him', t, win=1, face=-1); mast8(c, 2120, 720, 520, t, .5 + .5 * math.sin(t * 3))
        for i in range(4): fx = 620 + 420 * i; hit = t > (FT + [1e9])[i] if i < 3 else False; flag8(c, fx, 856, 250, t, .35, seed=i); glow(c, fx, 700, 130, rgb('FFC25A'), .5 * math.exp(-max(0, t - FT[i]) * 3)) if i < 3 and t > FT[i] else None
        with light_('aur8', .86): walk8(c, x, 936, 370, x * .034, t, hands=((-.18, .16), (.27, .04)), muff=1, frost=.4, mood='calm', look=(1, 0))
    bx, by = x + 370 * .27, 936 - 370 * .54 + 370 * .04; c.save(); c.set_operator(cairo.OPERATOR_SCREEN); poly(c, [(bx + 10, by - 6), (bx + 620, by - 80), (bx + 620, by + 190)]); g = cairo.LinearGradient(bx, 0, bx + 620, 0); g.add_color_stop_rgba(0, 1, .97, .80, .62); g.add_color_stop_rgba(1, 1, .97, .80, 0); c.set_source(g); c.fill(); c.restore(); rr(c, bx - 26, by - 14, 52, 26, 9); fill_stroke(c, rgb('3C4468'), 8); c.restore()
def d_torch(c, t, u, d):
    """The cold kills the flashlight first."""
    dead = A('n4e', 15) + .15; on = 0.0 if t > dead else (1.0 if t < A('n4e', 13) - .1 else .35 + .65 * (math.sin(t * 37) > .1)); L_ = at_(t, A('n4e', 22) - .15, .35); plain8(c, 'aur8', 700, t, turn=turn8(t), aur=.6)
    with light_('aur8', lerp(.58, .92, L_)): X, Y, r = 700, 450, 190; hx, hy = (1.75, 1.35) if t < A('n4e', 17) else (1.6, 1.5); flag8(c, 1560, 980, 560, t, .4); 
    if L_ > .01: glow(c, X + 1.6 * r + 90, Y + 1.5 * r, 900, rgb('FFB45A'), .55 * L_)
    with light_('aur8', lerp(.60, .95, L_)): rbust8(c, X, Y, r, t, hands=((-1.4, 3.0), (hx, hy + (.05 * math.sin(t * 40) if dead < t < A('n4e', 17) else 0))), bends=(1, 1), muff=0, frost=.7, mood='calm' if t < A('n4e', 13) else 'shock' if t < A('n4e', 17) else 'calm', look=(1, .2)); X2, Y2 = X + hx * r + 60, Y + hy * r - 20
    if L_ < .5:
        if on > .02: c.save(); c.set_operator(cairo.OPERATOR_SCREEN); poly(c, [(X2 + 130, Y2 - 30), (W + 60, Y2 - 330), (W + 60, Y2 + 330)]); c.set_source_rgba(1, .97, .8, .50 * on); c.fill(); c.restore()
        with At(c, X2, Y2, 1): rr(c, -40, -40, 150, 80, 22); fs(c, '4F8FE0', 13); sv(c, 'M104 -40 L156 -62 L156 62 L104 40 Z'); fs(c, 'C9D3EC', 13); oval(c, 156, 0, 16, 58); fs(c, mix(rgb('3C4468'), rgb('FFF6D0'), on), 9, 1); [(sv(c, f'M{-20 + 34 * i} 40 L{0 + 34 * i} 40 L{-10 + 34 * i} {66 + 14 * (i % 2)} Z'), fl8(c, 'E9F6FF')) for i in range(4)]
    else: lantern(c, X2 + 6, Y2 + 86, 230, 1)
CLX = path8([(S0('n4f') - .2, .30), (A('n4f', 2) + .3, .62), (S1('n4f') + 1, .66)])
def d_climb(c, t, u, d):
    """Every wire."""
    k = clamp((t - A('n4f', 3)) / (Z('n4f', 6) - A('n4f', 3))); plain8(c, 'aur8', 1500, t, turn=turn8(t), aur=.9); X = 960; up = clamp((t - S0('n4f')) / 1.2); yo = lerp(260, 0, ease(up)); ph = t * 8 * (up < 1)
    with light_('aur8', .80):
        c.save(); c.translate(0, yo); mast8(c, X, 2240, 2130, t, .5 + .5 * math.sin(t * 3)); c.restore(); Y = 860; hb = lerp(-300, 320, k) if k > 0 else -60
        with light_('aur8', .92): lan_ = (X - 210, 700); line(c, [(X - 30, 560), lan_], 7, INK); glow(c, *lan_, 520, rgb('FFB45A'), .55); lantern(c, lan_[0], lan_[1] + 34, 130, 1); red8(c, X + 6, Y + 40 * math.sin(ph) * .2, 560, feet=((-.06, -.02 - .05 * math.sin(ph)), (.07, -.06 + .05 * math.sin(ph))), hands=((-.10, -.06 - .04 * math.sin(ph)), ((X + hb - X) / 560 * .55 if k > 0 else .10, -.30 if k > 0 else -.12 + .04 * math.sin(ph))), mood='calm' if t < A('n4f', 7) - .1 else 'sad', look=(clamp(hb / 300, -1, 1) if k < 1 else 0, -1 if k < 1 else .1), frost=.6)
    if 0 < k < 1: star8(c, X + hb * .55 + 40, Y - 560 * .54 - 180, 30 + 8 * math.sin(t * 20))
    tick8(c, 1420, 300, 86, pop(t, A('n4f', 9) - .05))
def d_her(c, t, u, d):
    """So it's her."""
    with Cam(c, lin(u, d, 1.12, 1.0), 960, 560):
        plain8(c, 'aur8', 820, t, turn=turn8(t) * 1.5, aur=1.0)
        with light_('aur8', .62):
            hut_out(c, 380, 880, 190, 'him', t, win=1, face=1); [flag8(c, 560 + 130 * i, 884 - 4 * i, 74 - 5 * i, t, .3, seed=i) for i in range(5)]
            mast8(c, 1290, 880, 560, t, .5 + .5 * math.sin(t * 2.4)); 
        with light_('aur8', .84): red8(c, 1290, 450, 110, feet=((-.06, 0), (.06, -.03)), hands=((-.10, .0), (.20, .10)), lan=1, mood='sad', look=(1, 0))
def d_wind(c, t, u, d):
    """The next flag's gone. And the one behind you's gone."""
    w = ease((t - A('n4h', 3)) / 1.6); g1 = 1 - at_(t, A('n4h', 9) - .35, .7); g2 = 1 - at_(t, A('n4h', 15) - .6, .7); x = 960; go = t < A('n4h', 9); plain8(c, 'aur8', 640, t, dx=60 * u if go else 60 * 2.8, turn=turn8(t), aur=.7 * (1 - w)); wash(c, rgb('8094B4'), .72 * w); sc = 100 * min(u, 2.6)
    with light_('aur8', lerp(.70, .78, w)):
        hut_out(c, 60 + sc, 800, 300, 'him', t, win=1, face=1, smoke_=0) if w < .5 else None
        flag8(c, 300 + sc, 850, 250, t, .4 + .6 * w, a=g1, seed=1); flag8(c, 1590 + sc, 870, 260, t, .4 + .6 * w, a=g2, seed=2)
        with light_('aur8', .88): (walk8 if go and u < 2.6 else red8)(c, x, 940, 390, *((t * 9, t) if go and u < 2.6 else ()), facing=-1, hands=((.20, .16), (-.27, .06)), lan=1, frost=.7, mood='calm' if t < A('n4h', 3) else 'shock', look=(-1, 0) if t < A('n4h', 12) else (1, 0), **({'lean': -.10} if False else {}))
    if w > .02: snow(c, t, 3.4 * w, .5, w, (0, 1, 2), 1.0); gust8(c, t, .9 * w, 30); white8(c, .18 * w)
def whiteout(c, t, k=1.0): c.set_source_rgb(*rgb('93A6C3')); c.paint(); glow(c, 960, 500, 1300, rgb('B6C6DC'), .7)
def d_hold(c, t, u, d):
    h = at_(t, A('n4i', 17) - .15, .30); whiteout(c, t); x = lerp(900, 850, h); go = t < A('n4i', 7) - .05
    with light_('white8', .84):
        flag8(c, 1010, 960, 560, t, 1.0, lean=.05 * math.sin(t * 6)); hx = ((.05, .02), (.26, .06)) if h < .5 else ((.24, -.10), (.27, .04)); red8(c, x, 962, 500, feet=((-.12, 0), (.10, 0)) if h > .5 else ((-.09, 0), (.09, 0)), hands=hx, lean=.16 * h + .02 * math.sin(t * 5), frost=1, mood='shock' if go else 'cold', look=(math.sin(u * 3.4), 0) if h < .5 else (.4, 0))
    snow(c, t, 3.4, .5, 1, (0, 1, 2), 1.0); gust8(c, t, .9, 34); white8(c, .10); label8(c, 'STOP', 1480, 330, 110, pop(t, A('n4i', 8) - .06) * (1 if t < A('n4i', 16) else 0), PAPER, rgb('E23B3B'))
def d_grip(c, t, u, d):
    """Two mittens on a stick."""
    whiteout(c, t); k = [at_(t, A('n4i', 17) + .32 * i, .20) for i in (0, 1)]; sh = 5 * math.sin(t * 31); fl = flick(t)
    with light_('white8', .90):
        flag8(c, 960 + sh, 1700, 1560, t, 1.0, lean=.03 * math.sin(t * 6)); glow(c, 1290, 640, 520, rgb('FFB45A'), .55 * fl); curve(c, f'M{975 + sh} 560 C1040 520 1180 520 1290 560', 16, 'E23B3B'); lantern(c, 1290 + sh, 760, 230, 1)
        for i, (yy, th) in enumerate(((700, 1), (470, -1))):
            x0 = lerp(420, 930, k[i]) + sh
            with At(c, x0, yy, 150, .05 * (1 if i else -1)): rr(c, -9, -.52, 8.6, 1.04, .3); fs(c, RED8, .10); rr(c, -.62, -.60, .34, 1.20, .14); fs(c, FURC, .085); rr(c, -.36, -.50, 1.10, 1.0, .42); fs(c, '27356F', .10); oval(c, .10, -.52 * th, .30, .17, .2 * th); fs(c, '27356F', .085)
    snow(c, t, 3.4, .5, .9, (0, 1, 2), 1.0); gust8(c, t, .8, 26); white8(c, .06)
def d_tell(c, t, u, d, close=0):
    """He tells the flag a story."""
    whiteout(c, t); z = lin(u, d, 1.0, 1.07); st = t > A('n4j', 28) - .1; tl = .8 * abs(math.sin(t * 12)) if S0('n4j') + 1.4 < t < A('n4j', 25) else 0
    with Cam(c, z * (1.14 if close else 1), 900, 480):
        with light_('white8', .88): flag8(c, 1150, 1240, 1050, t, .9 if not st else .75, lean=.03 * math.sin(t * 5)); rbust8(c, 720, 520, 205, t, hands=((-.6, 3.2), (2.15, 1.7)), bends=(1, 1), frost=1, shiver=.6, mood='shock' if A('n4j', 9) < t < A('n4j', 15) else 'cold' if not st else 'smug', look=(1, -.3), talk=tl, blink=bl(t, .6))
    snow(c, t, 3.2, .5, .9, (0, 1), 1.0); gust8(c, t, .7, 22); white8(c, .06)
def d_lost(c, t, u, d):
    """A small red dot in a lot of white, telling."""
    whiteout(c, t)
    with Cam(c, lin(u, d, 1.12, .96), 960, 560):
        with light_('white8', .74): flag8(c, 1012, 690, 210, t, 1.0, lean=.05 * math.sin(t * 6)); w = .5 + .5 * math.sin(t * 6); red8(c, 950, 692, 190, feet=((-.10, 0), (.10, 0)), hands=((-.24, lerp(-.02, -.20, w)), (.27, .04)), lan=None, frost=1, mood='shock', look=(1, 0)); glow(c, 1000, 640, 150, rgb('FFB45A'), .5)
    snow(c, t, 3.4, .5, 1, (0, 1, 2), 1.0); gust8(c, t, .95, 40); white8(c, .16)
def d_stop(c, t, u, d): d_tell(c, t, u, d, 1)
def d_room(c, t, u, d):
    """And nobody is in."""
    v = vol8(t); tk = talk('j11', t); z = path8([(S1('n4j') + .9, 1.05), (S0('j11') + 1.6, 1.12), (S0('j11') + 4.8, 1.75)])(t); q = clamp((z - 1.05) / .7)
    with Look(c, lerp(1100, 1010, q), lerp(484, 500, q), z): himroom(c, t, 1, .46, frost=.4, view=lambda c: hview(c, t, 'white8', snowing=.8), talk=tk * v, mic=True, clock_=(t * 12) % 720, cal=('JUL', None, 0))
    if tk * v > .05: waves8(c, 960 + (RADX + 130 - lerp(1100, 1010, q)) * z, 540 + (560 - lerp(484, 500, q)) * z, t, tk * v, r=120 * z * .7)
def d_knob(c, t, u, d):
    tk = talk('j11', t); sh = 3 * math.sin(t * 70) * tk
    with Look(c, KNOB8[0] + 40 + sh * .4, KNOB8[1] - 20, lin(u, d, 3.6, 4.0)): himroom(c, t, 1, .34, out=False, showbed=False, talk=tk, mic=False)
def poster8(c, x, y, s, rot, word='VOLUME!'):
    with At(c, x, y, s, rot): rr(c, -.5, -.62, 1.0, 1.24, .02); fs(c, 'FFFBF0', .022); disc(c, 0, -.12, .27); fs(c, 'FF9A5E', .03); ln(c, [(0, -.12), (.15, -.27)], .05, INK); c.new_path(); c.arc(0, -.12, .38, -.4, 1.1); c.set_line_width(.035); c.set_source_rgb(*rgb('E23B3B')); c.stroke(); poly(c, [(.42, -.36), (.28, -.28), (.42, -.18)]); fillc(c, 'E23B3B'); text(c, word, 0, .48, .20, rgb('E23B3B'), font='Patrick Hand', bold=True)
def d_june(c, t, u, d):
    tk = talk('j11', t); sad = t > A('j11', 27) - .1; X, Y, r = 900, 440, 190
    with Look(c, 1000, 450, 1.45): juneroom(c, t, showbed=False, mic=False, clock_=-1, cal=None, view=lambda c: jview(c, t, bear='sit', boot=True), wallextra=lambda c: [poster8(c, *q) for q in ((742, 262, 200, -.08), (1180, 262, 200, .05), (1452, 330, 210, -.05), (1690, 420, 200, .08))])
    jbust8(c, X, Y, r, t, hands=((-1.2, 3.0), (.80, 1.5)), bends=(1, 1), mood='cross' if t < A('j11', 21) else 'calm' if not sad else 'sad', talk=tk, look=(.5, .3) if not sad else (.2, .8), blink=bl(t, .3)); mic8(c, X + .80 * r, Y + 1.5 * r - 52, 124, .25, (1300, 1000), 1)
def flowerwin(c, t, d=0.0, a=1.0):
    """The flower in the window, from outside."""
    c.set_source_rgb(*rgb('FFD27A')); c.paint(); fhead8(c, 0, -.15, .62, d, t)
    with light_('night8', .15): pass
def d_light(c, t, u, d):
    k = at_(t, A('n4k', 9) - .2, .9); whiteout(c, t); hx, hy = 1430, 400; glow(c, hx, hy, 620, rgb('FFC04A'), .85 * k); disc(c, hx, hy, 118 * max(.02, k)); c.set_source_rgba(1, .86, .48, .95 * k); c.fill()
    with light_('white8', .86): flag8(c, 470, 980, 620, t, .9, lean=.04 * math.sin(t * 6)); red8(c, 330, 975, 520, hands=((.24, -.08), (.27, .06)), feet=((-.12, 0), (.10, 0)), lean=.14, frost=1, mood='cold' if t < A('n4k', 6) else 'shock', look=(1, .5) if t < A('n4k', 6) else (1, -.7), tilt=-.12 * at_(t, A('n4k', 6), .3))
    snow(c, t, 2.8, .5, .95, (0, 1, 2), 1.0); gust8(c, t, .7, 24); white8(c, .06)
def d_window(c, t, u, d):
    """Somebody is looking out for him."""
    cl = 1 - .45 * ease(u / d); whiteout(c, t); n = at_(t, A('n4k', 18) - .1, 1.2); z = lerp(1.0, 1.9, n); x = lerp(500, 760, clamp(u / d))
    with Cam(c, z, 1130, 470):
        with light_('white8', .80):
            hut_out(c, 1330, 860, 800, 'him', t, win=1, snow_=1, smoke_=0, inwin=lambda c: (c.set_source_rgb(*rgb('FFD27A')), c.paint(), c.save(), c.translate(.05, .15), fhead8(c, 0, -.1, .66, -.25, t), c.restore(), rr(c, -.03, .5, .10, 1, .02), fillc(c, '5FA84A'))); glow(c, 1158, 424, 520, rgb('FFC04A'), .5)
            if n < .6: walk8(c, x, 960, 430, t * 6, t, hands=((-.18, .16), (.27, .02)), lan=1, frost=1, mood='happy', look=(1, -.6))
    snow(c, t, 2.6, .5, .85 * cl, (0, 1, 2), 1.0); gust8(c, t, .55 * cl, 20)
def d_in(c, t, u, d):
    """He comes in, the flower turns to him, and she is gone in the middle of a word."""
    o = at_(t, S0('j12') + .15, .25) * (1 - at_(t, S0('j12') + 1.5, .35)); x = path8([(S0('j12') + .2, 2080), (S0('j12') + 1.2, 1960), (S1('j12') - .2, 1640), (S1('j12') + 3, 1620)])(t); tk = talk('j12', t); v = vol8(t); wk = S0('j12') + .3 < t < S1('j12') - .1
    with Look(c, 1230, 440, 1.06): himroom(c, t, 1, .50, him=HB(x), door=o, dfrost=1, talk=tk * v, mic=False, frost=.4, view=lambda c: hview(c, t, 'white8', snowing=.8), dout=lambda c: (c.set_source_rgb(*rgb('A9B9D0')), c.paint()), clock_=300, cal=('JUL', None, 1), lampsw=.2 * o * math.sin(t * 8), front=lambda c: (red8(c, x, FL8 + 10, HS, facing=-1, feet=((.15 * math.cos(t * 9), -.04 * max(0, math.sin(t * 9))), (-.15 * math.cos(t * 9), -.04 * max(0, -math.sin(t * 9)))) if wk else ((-.09, 0), (.09, 0)), hands=((.20, .18), (-.22, .12)), lan=0, frost=1, mood='cold', look=(-.2, .2)) if t > S0('j12') + .25 else None))
    if tk * v > .05: waves8(c, 1000, 600, t, tk * v, r=110)
    if o > .05: snow(c, t, 2.4, .5, .8 * o, (0, 1), 1.0); gust8(c, t, .6 * o, 18)
def d_nothing(c, t, u, d):
    w = at_(t, A('n4l', 3) - .2, .4); n = at_(t, S1('n4l') - .5, 1.6)
    with Look(c, lerp(1500, 1300, w) - 50 * n, 560, lerp(1.62, 1.42, w) + .10 * n): himroom(c, t, 1, .52, him=(1640, 640), frost=.4, mic=False, clock_=330, cal=None, front=lambda c: sit(c, 1650, FL8 + 20, 330, t, hug=1.0, mood='cold' if w < .5 else 'sad', look=(.6, .3) if w < .5 else (-1, -.2), blink=bl(t)))
SHOTS_C = [(CS[3], card3), (S0('n3a') - .05, c_worst), (S0('j8') - .15, c_wow), (S0('n3b') - .15, c_hundred), (A('n3b', 9) - .12, c_infreezer), (S0('n3c') - .15, c_dress), (A('n3c', 16) - .10, c_skin), (A('n3c', 23) - .12, c_flags), (S0('n3d') - .15, c_middle), (A('n3d', 13) - .12, c_noon), (A('n3d', 22) - .12, c_dinner), (S0('n3e') - .15, c_song), (T_DANCE + 2 * BEAT8 * 1.0, c_dance1), (T_DANCE + 9 * BEAT8 + .02, c_dance2), (T_DANCE + 18 * BEAT8 + .02, c_dance3), (S0('n3g') - .15, c_ice), (A('n3g', 10) - .12, c_bed), (S0('n3h') - .15, c_knock), (A('n3h', 5) - .15, c_seven), (CS[4], card4), (S0('n4a') - .10, d_gone), (S0('n4b') - .12, d_wait), (S0('n4c') - .12, d_check), (A('n4c', 8) - .12, d_mast), (S0('n4d') - .12, d_storm), (A('n4d', 5) - .12, d_rule), (A('n4d', 22) - .12, d_nine), (S0('n4e') - .12, d_flag), (A('n4e', 11) - .12, d_torch), (S0('n4f') - .12, d_climb), (S0('n4g') - .15, d_her), (S0('n4h') - .15, d_wind), (S0('n4i') - .12, d_hold), (A('n4i', 16) - .10, d_grip), (S0('n4j') - .12, d_tell), (A('n4j', 13) - .10, d_lost), (A('n4j', 23) - .12, d_stop), (S1('n4j') + .30, d_room), (A('j11', 10) - .10, d_knob), (A('j11', 20) - .20, d_june), (S0('n4k') - .15, d_light), (A('n4k', 13) - .12, d_window), (S0('j12') - .12, d_in), (S0('n4l') - .15, d_nothing)]
NOHUD = {'c_middle', 'c_noon', 'c_dance2', 'c_dance3', 'c_dinner', 'c_dance1', 'd_knob'}
FACTS = [(A('n3c', 16) + .3, A('n3c', 22) + .5, 'National Weather Service'), (A('n3c', 24), S1('n3c') + .2, 'British Antarctic Survey'), (A('n4d', 6), A('n4d', 21) + .5, 'U.S. Antarctic Program'), (A('n4e', 12), A('n4e', 16) + .6, 'U.S. Forest Service'), (A('n4i', 1), A('n4i', 15) + .4, 'U.S. Antarctic Program')]
