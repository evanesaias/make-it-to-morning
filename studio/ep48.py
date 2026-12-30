"""Episode 48. "There's a bat in your bedroom. Do not let it out." He was asleep, so he does not know what has happened, and a bite can be so tiny that one never knows. That is the real rule: the bat has to be tested, and one can't test a bat that's gone. So gloves, a box, cardboard, tape, and then more tape, from the inside. At 3 AM he falls asleep and dreams of the same peach as before, and somebody with a light takes the box out of his hands and gives him a real one. In the morning the lady from the health department looks into the box: "This bat didn't bite you. Something bit the bat." That first peach was a lot fuzzier.
For people who watch twice: its right ear has the bite from the first picture on. It is not at the window to get in or out, it is as far away from him as it can get. It begs him to open, it shakes its head, it watches him from the fan, its box moves away whenever his stomach growls, and the title asks the bat. In the dream the peach has two leaves that stand up like ears, and he bites the right one. The one with the light has a peach, too, and his bite has the same three teeth. Two peaches hang at the window until 3 AM, and none after.
python3 ep48.py sheet 0.. | at out.jpg 1.2 3 | big out.jpg 1.2 | render out.mp4 a b | shots | words"""
import sys
from assets_bat import *
from follow import night_tag, follow_button

NIGHT = 48
PLAN = [('hook', .10, .24), ('dream', .14, .26), ('bite', .12, .28), ('title', .18, .36), ('check', .14, .34), ('box', .14, .24), ('tape', .12, .85), ('call', .14, .75), ('again', .16, 1.62), ('light', .20, .62), ('how', .14, 1.30), ('seven', .22, .42), ('lady', .16, 1.55), ('end', .20, 1.95)]
L, TOTAL = timeline('ep48', PLAN); TOTAL = round(TOTAL * 30) / 30; CH = caption_chunks(L); CUTS = {'check': {14: 16, 21: 22}, 'tape': {8: 9}, 'call': {4: 2, 13: 14}, 'light': {3: 4, 6: 7, 14: 15}}; CH = [ch for ch in recut(CH, CUTS) if ch['key'] != 'title']
hook, dream, bite, title, check, box, tape, call, again, light, how, seven, lady, end = [L[k] for k, _, _ in PLAN]
SAY['soft'] = SAY['narrator']; SAY['county'] = rgb('FFB4D2'); we = lambda l, i: l.words[i][2]
M0, M1 = 1478, 1860      # 12:38 AM to 7:00 AM: Georgia in August
CLOCK = clock([(0, 1478), (bite.t0, 1479), (check.t0, 1481), (check.t1, 1484), (box.t0, 1485), (box.t1, 1501), (tape.t0, 1502), (tape.t1, 1505), (call.t0, 1507), (call.at(5), 1509), (call.at(10) - .121, 1511), (call.at(10) - .12, 1566), (call.t1 + .6, 1574), (again.t0 - .15, 1575), (again.t0 + .22, 1620), (light.t0, 1621), (light.t1, 1624), (how.t1 + 1.2, 1626), (seven.t0 - .171, 1627), (seven.t0 - .17, 1859), (seven.t1, 1861), (lady.t1 + 1.3, 1863), (end.at(5) - .121, 1864), (end.at(5) - .12, 1477), (TOTAL - .901, 1477.9), (TOTAL - .90, 1478), (TOTAL, 1478)])
START = {}; _now = ['']
def on(l, i): return l.at(i) - START[_now[0]]
def off(l, i): return l.words[i][2] - START[_now[0]]
def blinks(u, *ts, d=.11): return 1.0 if any(q < u < q + d for q in ts) else 0.0
def hit(u, a, k=14, f=46): return math.exp(-(u - a) * k) * math.cos((u - a) * f) if u >= a else 0.0
def clockword(t): m = int(CLOCK(t)); h = (m // 60) % 12 or 12; return f'{h}:{m % 60:02d}'
WAKE = lambda c, x, y, k: None
# ---------------- there is a bat ----------------
def pinned(c, t, u, z0, z1, d, k=1.0):
    """The first picture, and the last one."""
    with view(c, lerp(z0, z1, ease(u / max(.01, d))), 540, 770, 540, 800):
        win48(c, t, 'night', sway=.3); soft(c, 556, 830, 470, 330, (.03, .05, .18), .45); bat48(c, 540, 800 + 4 * math.sin(t * 9), 158, t, 1, 'spread', (.42 + .03 * math.sin(t * 17), .42 + .03 * math.sin(t * 17 + 1)), look=(0, 0), wide=lerp(.55, 1, ramp(u, .12, .3)) * k, mouth='wob', brow=-.9, shiver=1, ear=.05 * math.sin(t * 31))
def s_bat48(c, t, u, d):
    """It is as far away from him as it can get."""
    pinned(c, t, u, 1.16, 1.40, d)
def s_latch48(c, t, u, d):
    """Please."""
    q = on(hook, 7); k = ease(ramp(u, .02, .30)) - ease(ramp(u, q + .30, q + .62)); ask = u < q + .10
    with view(c, lerp(1.42, 1.50, ease(u / d)), 610, 760, 540, 780):
        win48(c, t, 'night', on=None); bat48(c, 742, 936, 122, t, .98, 'arms', elbows=(-1, -1), hands=((-.09, .62), (.09, .62)) if ask else ((-.70, .92), (.70, .92)), look=(-1, -1) if ask else (-1, -.2), wide=.45 if ask else .8, brow=-1, mouth='smile' if ask else 'sad', blink=blinks(u, .22), shiver=0 if ask else .5)
        hx, hy = lerp(300, 508, k), lerp(1180, 716, k); arm3(c, (250, 1500), (270, 1180 if k < .3 else 1010), (hx, hy), 128); cross_(c, 560, 676, 92, u - q)
def s_asleep48(c, t, u, d):
    """Two minutes ago."""
    with view(c, lerp(1.24, 1.32, ease(u / d)), 540, 930, 540, 860):
        bed48(c, t, 'night', dict(mood='happy', look=(0, .2), talk=.30 + .30 * math.sin(t * 3.2), tilt=.10), None, '12:36'); [text(c, 'Z', 700 + 44 * i + 20 * math.sin(t * 2 + i), 830 - 74 * i - 26 * ((t * .8 + i * .3) % 1), 58 + 16 * i, PAPER, stroke=9) for i in range(3)]
BITE1 = dream.at(8) + .30
def s_peach48(c, t, u, d):
    """His favorite dream."""
    q = BITE1 - START['s_peach48']; k = ease(ramp(u, .30, q - .10)) - .85 * ease(ramp(u, q + .12, q + .40)); o = ease(ramp(u, .34, q - .12)) * (u < q); done = u >= q
    with view(c, lerp(1.0, 1.06, ease(u / d)), 540, 860, 540, 860 + 10 * hit(u, q)): dream48(c, t, k, o, int(done), t if done else 0, .6 + .4 * math.sin(u * 14) if u < .30 else 0, 'happy')
def s_him48(c, t, u, d):
    """Something is on his lip."""
    lit = u > .20
    with view(c, lerp(1.46, 1.56, ease(u / d)), 540, 930, 540, 830):
        bed48(c, t, 'lamp' if lit else 'night', dict(mood='tired' if u < .5 else 'calm', look=(0, .3) if u < .45 else (-.8, -.5) if u < 1.0 else (.8, -.5), blink=blinks(u, .24), hands=((.62, .96), None) if .42 < u < 1.05 else (None, None)), None, clockword(t), lamp=1.0 if lit else 0)
        x, y = 540, 930; [line(c, [(x + a, y + 74), (x + a + b, y + 92), (x + a + b * 2.2, y + 97)], 5.5, rgb('6A3A24')) for a, b in ((10, 9), (-4, -6))] if u < .95 else None
def s_itsees48(c, t, u, d):
    """It knows."""
    with view(c, lerp(1.70, 1.84, ease(u / d)), 640, 262, 540, 800):
        win48(c, t, 'lamp'); bat48(c, 640, 206, 118, t, 1, 'fold', look=(-1, .7), lid=lerp(.12, .46, ease(ramp(u, .15, .5))), brow=lerp(-.4, 1, ease(ramp(u, .15, .5))), mouth='flat', blink=blinks(u, .10))
def s_tiny48(c, t, u, d):
    """Two of them. Smaller than rice."""
    q = ease(ramp(u, .10, .42)); w = .5 + .5 * math.sin(t * 2)
    with view(c, lerp(1.0, 1.06, ease(u / d)), 540, 860, 540, 850):
        win48(c, t, 'lamp'); X, Y = 500, 840; bat48(c, X, Y, 262, t, 1, 'fold', look=(.5, 1), wide=.25, brow=-.6, mouth='teeth', blink=blinks(u, .9)); LX, LY = lerp(1060, X + 10, q), lerp(1500, Y + 128, q)
        def big(g):
            g.set_source_rgb(*rgb('E8B882')); g.paint(); path(g, ('M', LX - 210, LY - 62), ('C', LX - 90, LY - 30, LX + 90, LY - 30, LX + 210, LY - 62), ('C', LX + 180, LY + 150, LX - 180, LY + 150, LX - 210, LY - 62), 'Z'); fs48(g, '6A2434', 13); [(poly(g, [(LX + k * 74 - 17, LY - 42), (LX + k * 74 + 17, LY - 42), (LX + k * 74, LY + 6)]), fs48(g, 'FFFFFF', 7)) for k in (-1, 1)]; oval(g, LX, LY + 100, 90, 40); fillc(g, 'F08A94')
        lens48(c, LX, LY, 172, big, .72); arm3(c, (LX + 560, LY + 760), (LX + 420, LY + 480), (LX + 278, LY + 246), 170)
def s_never48(c, t, u, d):
    """Not that he could see anything."""
    x, y = 540, 800; q = lerp(-1, 1, ease(ramp(u, .15, d - .15))); win48(c, t, 'lamp')
    bust(c, x, y, 215, t, hands=(None, None), pack=False, halo=False, mood='calm', look=(q * .9, .3), blink=0); LX, LY = x + 120 * q, y + 60 + 26 * math.cos(q * 2)
    def big(g): g.set_source_rgb(*MOON); g.paint(); [(g.new_path(), g.arc(LX + a - 140 * q, LY + b, r, 0, 7), fs48(g, CRATER, 9, MOON_S)) for a, b, r in ((-150, 80, 46), (150, -110, 60), (170, 110, 34))]; oval(g, LX - 60 * q, LY - 4, 74, 96); fs48(g, (1, 1, 1), 15); g.new_path(); g.arc(LX - 60 * q + 16 * math.sin(t * 5), LY + 4, 34, 0, 7); fillc(g, INK); g.new_path(); g.arc(LX - 60 * q + 26, LY - 12, 11, 0, 7); fillc(g, (1, 1, 1)); g.new_path(); g.arc(LX - 60 * q, LY - 26, 118, 3.7, 5.7); st48(g, INK, 13)
    lens48(c, LX, LY, 165, big, .72); arm3(c, (LX + 420, LY + 900), (LX + 430, LY + 560), (LX + 268, LY + 236), 165)
def s_title48(c, t, u, d):
    """The question is for the bat."""
    q = on(title, 5)
    with view(c, lerp(1.0, 1.08, ease(u / d)), 540, 700, 540, 700):
        wall48(c, 'lamp'); soft(c, 540, 700, 620, 620, rgb('FFE0A0'), .35); bat48(c, 540, 772, 372, t, 1, 'fold', look=(0, 0), wide=lerp(.5, 1, ramp(u, q - .05, q + .10)), brow=-.9, mouth='wob', blink=blinks(u, .42), sweat=1, shiver=.6)
    c.rectangle(0, 0, W, H); lgrad(c, 0, 760, 0, 1340, ((0, '1A0E2A', 0), (.35, '1A0E2A', .66), (1, '1A0E2A', .84))); c.fill(); title_words(c, u - .06, 1100)
# ---------------- it has to be tested ----------------
def s_look48(c, t, u, d):
    """Everywhere."""
    i = 0 if u < d * .36 else 1 if u < d * .68 else 2; v = [0, d * .36, d * .68][i]; p = out_back(ramp(u, v, v + .14), 1.6)
    with view(c, lerp(1.10, 1.16, ease(u / d)), 520, 1070, 540, 800):
        win48(c, t, 'lamp'); bat48(c, 742, 936, 108, t, 1, 'fold', look=(-1, -.1), lid=.2, brow=.4, mouth='flat', blink=blinks(u, .5))
        if i == 0: hero(c, 360, 1412, 600, pack=False, hands=((-.22, .10), (.05, .09)), lean=.05, mood='calm', look=(.5, 1)); lens48(c, 402, 1058, 50, lambda g: (g.set_source_rgb(*TEAL), g.paint()))
        elif i == 1: hero(c, 360, 1412, 600, pack=False, feet=((-.02, 0), (.20, -.30)), hands=((-.14, -.02), (.17, .05)), lean=-.14, mood='scared', look=(.8, 1)); lens48(c, 474, 1190, 50, lambda g: (g.set_source_rgb(*EMBER), g.paint()))
        else: hero(c, 360, 1412, 600, pack=False, hands=((-.20, -.12), (.18, .16)), lean=0, mood='calm', look=(-1, -.4), tilt=-.35); lens48(c, 240, 1050, 50, lambda g: (g.set_source_rgb(*MOON), g.paint()))
def s_nothing48(c, t, u, d):
    """No idea. It has no idea either."""
    k = out_back(ramp(u, .02, .22), 1.8)
    with view(c, lerp(1.22, 1.28, ease(u / d)), 540, 1080, 540, 830):
        win48(c, t, 'lamp'); bat48(c, 742, 934, 116, t, 1, 'arms', hands=((-1.25, lerp(.6, .05, k)), (1.25, lerp(.6, .05, k))), look=(0, 0), brow=-.7, mouth='flat', elbows=(-1, -1)); hero(c, 370, 1412, 600, pack=False, hands=((lerp(-.12, -.27, k), lerp(.18, .0, k)), (lerp(.12, .27, k), lerp(.18, .0, k))), mood='calm', look=(.1, .1), blink=blinks(u, .4))
def s_didnt48(c, t, u, d):
    """No no no no no."""
    q = on(check, 8); no = math.sin((u - q) * 26) * (u > q)
    with view(c, lerp(1.42, 1.56, ease(u / d)), 640, 880, 540, 800):
        win48(c, t, 'lamp'); bust(c, 452, 846, 142, t, hands=(None, (1.02, 1.30)) if u > .3 else (None, None), pack=False, halo=False, mood='smug' if u < .6 else 'cross', look=(1, .25), tilt=.06); bat48(c, 772, 930, 122, t, 1, 'fold', look=(-.9 if u < q else .9 * no, -.1), wide=.75, brow=-1, mouth='o' if u > q else 'wob', tilt=.10 * no, sweat=1)
def s_mug48(c, t, u, d):
    """Front. Side. Its side does not look any different."""
    a, b = .22, on(check, 15) + .10; side = u > b; f = max(math.exp(-(u - a) * 9) if u > a else 0, math.exp(-(u - b) * 9) if u > b else 0); mug48(c, t, u, side, min(1, f))
def s_gone48(c, t, u, d):
    """Almost."""
    q = on(check, 25) + .02; v = ramp(u, 0, q); op = 1.0 if u < q - .10 else 1 - ramp(u, q - .10, q); y0 = lerp(1240, 900, ease(v)); x0 = lerp(130, 560, ease(v)); sl = max(0, u - q - .28)
    with view(c, lerp(1.22, 1.30, ease(u / d)), 540, 830, 540, 800 + 12 * hit(u, q)):
        if u < q: win48(c, t, 'lamp', open_=op, sway=1); bat48(c, x0, y0, lerp(150, 118, v), t, 1, 'spread', (.5 + .65 * math.sin(t * 27),) * 2, look=(1, -.6), wide=.5, mouth='smile', brow=-.6)
        else: win48(c, t, 'lamp', on=lambda g: None); bat48(c, 560, 880 + 120 * sl, 124, t, 1, 'spread', (.42, .42), look=(0, -1), blink=1 if u < q + .3 else 0, wide=.6, mouth='sad', brow=-1, feet=True)
        k = ease(ramp(u, .1, .4)); hy = lerp(1050 - 280 * op, 1050 - 280 * op, 1); arm3(c, (330, 1700), (300, 1300), (lerp(300, 420, k), 1006 - 280 * op), 128)
# ---------------- how to catch it ----------------
def s_wait48(c, t, u, d):
    """Round and round."""
    q = on(box, 5) + .06; a = t * 5.2; dn = u > q; X, Y, z = 540 + 350 * math.cos(a), 600 + 70 * math.sin(a), .85 + .22 * math.sin(a)
    with view(c, lerp(1.06, 1.12, ease(u / d)), 540, 800, 540, 790):
        look = (clamp((X - 540) / 300, -1, 1), -.8) if not dn else (.85, -.8)
        def fly(g, z_): bat48(g, X, Y, 92 * z, t, 1, 'spread', (.4 + .7 * math.sin(t * 30),) * 2, look=(0, .8), wide=.4, mouth='o', brow=-.6) if not dn and (math.sin(a) > 0) == z_ else None
        bed48(c, t, 'lamp', dict(mood='tired', look=look, hands=((-.62, .92), (.62, .92)), blink=blinks(u, .7)), t * 1.3, clockword(t), front=lambda g: fly(g, True)); fly(c, False) if not dn else None
        if dn: k = u - q; bat48(c, 850, 566 + 10 * hit(u, q, 10, 30), 92, t, 1, 'fold', look=(-.8, .8), wide=.5, mouth='flat', brow=-.6)
def s_glove48(c, t, u, d):
    """Thick ones."""
    k = out_back(ramp(u, .0, .24), 1.5); w = .5 + .5 * math.sin(u * 13); win48(c, t, 'lamp'); soft(c, 540, 860, 700, 700, rgb('FFE0A0'), .35); [glove48(c, (540 + m * 330, 2050), (540 + m * 330, lerp(1900, 1320, k)), (540 + m * 215, lerp(1700, 890, k)), 235, -m, 1, w if m > 0 else 1 - w) for m in (-1, 1)]
def s_over48(c, t, u, d):
    """From in front, and not too fast."""
    q = d * .52; k = ramp(u, 0, q) ** 2; z = lerp(2.7, 1.0, k)
    with view(c, 1.0, 540, 800, 540, 800 + 16 * hit(u, q)):
        wall48(c, 'lamp'); bat48(c, 540, 800, 118, t, 1, 'fold', look=(0, 0), wide=lerp(.3, 1, k), mouth='o', brow=-1, shiver=1) if u < q else None
        if u < q: c.push_group(); flat48(c, 540 + 60 * (1 - k), 800 + 420 * (1 - k), 420 * z, 0); c.pop_group_to_source(); c.paint_with_alpha(lerp(.35, 1, k ** 2))
        else: flat48(c, 540, 800, 420, 0, 1, u - q)
        [glove48(c, (540 + m * 620, 1900), (540 + m * 520, 1330), (540 + m * 262 * lerp(1.7, 1, k) + 40 * (1 - k), 900 + 380 * (1 - k)), 165, -m, 1, .25) for m in (-1, 1)]
def s_under48(c, t, u, d):
    """Between the box and the wall."""
    k = ease(ramp(u, .10, d - .10))
    with view(c, lerp(1.04, 1.10, ease(u / d)), 540, 800, 540, 800): wall48(c, 'lamp'); flat48(c, 480, 800, 420, k); glove48(c, (60, 1900), (120, 1320), (250, 920), 165, 1, 1, .25); x = 480 + 420 * (1.70 - 2.32 * k) + 420 * 1.2; glove48(c, (x + 380, 1800), (x + 300, 1240), (max(760, x), 850), 165, -1, 1, .4)
def thebox(c, t, x=540, y=1160, s=420, **k): box48(c, x, y, s, t, k.pop('lit', 1.0), k.pop('eyes', None), **k)
def s_tape48(c, t, u, d):
    """One, two, three."""
    T_ = (.10, .52, .94); n = sum(u > a for a in T_); i = max(0, n - 1); w = u - T_[i] if n else 0; X, Y = 540, 1170; done = u > on(tape, 4) + .30
    with view(c, lerp(1.0, 1.05, ease(u / d)), 540, 900, 540, 880 + 6 * hit(u, T_[i], 12, 40) * (n > 0)):
        win48(c, t, 'lamp'); bust(c, 540, 640, 150, t, hands=(None, None), pack=False, halo=False, mood='smug' if done else 'calm', look=(0, .9), blink=blinks(u, .75)); table48(c); thebox(c, t, X, Y, 430, eyes=True, look=(0, -1), tapes=n)
        a, h = 150, 640; pat = 16 * abs(math.sin((u - on(tape, 4)) * 11)) if done else 0
        if done: arm3(c, (640, 830), (800, 860), (640, 838 - pat), 140)
        else: P_ = [((300, 810), (760, 806)), ((458, 790), (440, 930)), ((640, 790), (656, 930))][i]; v = ease(ramp(w, 0, .30)); hx, hy = lerp(P_[0][0], P_[1][0], v), lerp(P_[0][1], P_[1][1], v); arm3(c, (640, 830), (900, 960), (hx + 60, hy + 26), 140); roll48(c, hx + 26, hy, 44)
        arm3(c, (430, 830), (250, 930), (338, 1010), 140)
def s_more48(c, t, u, d):
    """That was not him."""
    q = on(tape, 9) - .02; r = [q, q + .62]; v = max([math.exp(-(u - a) * 5) if u > a else 0 for a in r]); j = 5 * v * math.sin(t * 70)
    with view(c, lerp(1.26, 1.40, ease(u / d)), 540, 900, 540, 830):
        win48(c, t, 'lamp'); bust(c, 330, 800, 162, t, hands=(None, None), pack=False, halo=False, mood='calm' if u < q else 'shock', look=(1, .5) if u < q else (0, 0), tilt=.34, blink=blinks(u, .3)); table48(c); thebox(c, t, 640 + j, 1170, 430, eyes=True, blink=1, tapes=3)
        [soundword(c, 'RRRIP', 690 - 50 * i, 712 - 30 * i, 104, SUN_L, u - a, .62, 20, -70, -.10 + .18 * i) for i, a in enumerate(r)]
def s_inside48(c, t, u, d):
    """It has found the last roll."""
    k = lerp(.42, 1.0, ramp(u, .0, .95)); w = ease(ramp(u, 1.12, 1.30)); see = u > d - .75
    with view(c, lerp(1.0, 1.08, ease(u / d)), 540, 860, 540, 860):
        inbox48(c, t, k, (u * 1.05) % 1 if u < 1.12 else 0, look=(0, -.9) if u < 1.12 else (.9, -1) if see else (0, .1), wide=.7 if not see else 1, mood='flat' if u < 1.12 else 'o', wipe=w if not see else 0.0001 + w)
        if see: q = out_back(ramp(u, d - .75, d - .60), 1.5); hx = 270 + 180 * 2; c.new_path(); c.arc(hx, 610, 32 + 26 * q, 0, 7); c.save(); fs48(c, MOON, 10); c.new_path(); c.arc(hx, 610, 52, 0, 7); c.clip(); oval(c, hx, 612, 36 * q, 44 * q); fs48(c, (1, 1, 1), 8); c.new_path(); c.arc(hx - 6, 622, 17 * q + .1, 0, 7); fillc(c, INK); c.restore()
# ---------------- waiting ----------------
def s_call48(c, t, u, d):
    """Hello. Yes. In a box."""
    with view(c, lerp(1.10, 1.16, ease(u / d)), 540, 850, 540, 830):
        win48(c, t, 'lamp'); bust(c, 380, 750, 156, t, hands=(None, None), pack=False, halo=False, mood='calm', look=(.8, .5), talk=.5 + .5 * math.sin(u * 21), tilt=.05, blink=blinks(u, .9)); handset48(c, 532, 776, 126, .24); arm3(c, (510, 960), (690, 1060), (552, 836), 140); table48(c); thebox(c, t, 750, 1170, 360, eyes=True, look=(-1, -.8), tapes=3)
def s_note48(c, t, u, d):
    """Six hours."""
    q = out_back(ramp(u, .04, .20), 1.7)
    with view(c, lerp(1.0, 1.06, ease(u / d)), 540, 860, 540, 850):
        wall48(c, 'lamp'); soft(c, 200, 600, 800, 800, rgb('FFE0A0'), .5); table48(c, 1130); radio48(c, 330, 1134, 470, clockword(t)); thebox(c, t, 800, 1140, 400, eyes=True, look=(-1, .6), tapes=3, label=False)
        c.save(); c.translate(806, 1050); c.rotate(-.06); c.scale(max(.02, q), max(.02, q)); rr(c, -120, -84, 240, 160, 6); fs48(c, 'FFE66A', 9); text(c, 'BAT', 0, -16, 62, INK); text(c, 'PICKUP 7:00', 0, 48, 37, rgb('C8443E')); c.restore()
SCOOT = [call.t1 - .42, call.t1 + .10, call.t1 + .42]
def scoot(t): return sum((70, 80, 90)[i] * out_cubic((t - a) / .16) for i, a in enumerate(SCOOT) if t > a), max([math.sin(math.pi * clamp((t - a) / .16)) for a in SCOOT])
def floorset(c, t, u, d, z0, z1, x=540, y=1240, sx=540, sy=1130):
    return view(c, lerp(z0, z1, ease(u / d)), x, y, sx, sy)
def s_sit48(c, t, u, d):
    """The two of them."""
    p = 10 * abs(math.sin(ramp(u, 1.0, 1.45) * math.pi * 2)); X, J = scoot(t)
    with floorset(c, t, u, d, 1.16, 1.22, 540, 1500):
        win48(c, t, 'lamp'); oval(c, 500, 1520, 430, 60); fs48(c, 'E88A6A', 12); oval(c, 500, 1520, 370, 46); st48(c, 'F6D06A', 8); sit(c, 350, 1530, 420, t, hug=1.0, mood='calm', look=(.7 if u > .8 else 0, .1), blink=blinks(u, .6, 1.9)); box48(c, 700, 1530, 250, t, 1, True, (-1, -.7), .8, 0, 3); arm3(c, (440, 1330), (560, 1330), (640, 1326 - p), 92) if .75 < u < 1.7 else None
def s_hungry48(c, t, u, d):
    """That was his stomach."""
    X, J = scoot(t); q = START['s_hungry48']; gr = [a - .16 - q for a in SCOOT[:2]]; v = max([math.exp(-(u - a) * 4) if u > a else 0 for a in gr])
    with floorset(c, t, u, d, 1.22, 1.16, 540, 1500):
        win48(c, t, 'lamp'); oval(c, 500, 1520, 430, 60); fs48(c, 'E88A6A', 12); oval(c, 500, 1520, 370, 46); st48(c, 'F6D06A', 8); sit(c, 350 + 3 * v * math.sin(t * 50), 1530, 420, t, hug=.2, mood='calm' if t < SCOOT[1] + .1 else 'tired', look=(0, .9) if t < SCOOT[0] + .18 else (.9, .2), blink=blinks(u, d - .4)); box48(c, 700 + X, 1530 - 26 * J, 250, t, 1, True, (-1, -.6), 1, 0, 3, rot=.05 * J)
        [soundword(c, 'GRRRL', 352, 1492 - 20 * i, 82, SUN, u - a, .62, 30, -30, -.10 + .2 * i) for i, a in enumerate(gr)]
def s_fall48(c, t, u, d):
    """Just for a second."""
    k = ease(ramp(u, .35, d - .30)); dark = u > .50
    with view(c, lerp(1.5, 1.62, ease(u / d)), 400, 1330, 540, 850):
        win48(c, t, 'three' if dark else 'lamp'); sit(c, 350, 1530 + 16 * k, 420, t, hug=.6, mood='tired' if u < d - .40 else 'happy', look=(0, .6), blink=1 if u > d - .52 else blinks(u, .2), tilt=.16 * k); box48(c, 940, 1530, 250, t, .8 if dark else 1, True, (-1, -.5), .7, 0, 3)
        (text(c, 'Z', 510, 1130 - 30 * ramp(u, d - .4, d), 84, PAPER, stroke=11) if u > d - .4 else None)
def s_again48(c, t, u, d):
    """There it is."""
    k = ease(ramp(u, .45, d - .20)); o = ease(ramp(u, .55, d - .12))
    with view(c, lerp(1.0, 1.10, ease(u / d)), 620, 760, 580, 790): dream48(c, t, k, o, 0, 0, .6 + .4 * math.sin(u * 14) if u < .50 else 0, 'happy')
def s_real48(c, t, u, d):
    """Oh no."""
    with view(c, lerp(1.06, 1.20, ease(u / d)), 540, 860, 540, 850): win48(c, t, 'three'); hold48(c, 540, 700, 190, t, lerp(.72, 1, ramp(u, .0, d)), look=(.9 * math.sin(u * 9) if u > .55 else 0, -1), lift=.10 * ramp(u, .3, d), blink=blinks(u, .40))
# ---------------- somebody with a light ----------------
def s_feet48(c, t, u, d):
    """Barefoot."""
    k = ease(ramp(u, .0, .55)); x = lerp(980, 620, k)
    with view(c, lerp(1.0, 1.05, ease(u / d)), 540, 900, 540, 900):
        c.save(); c.translate(0, -470); win48(c, t, 'three', peaches=0); c.restore(); c.rectangle(-10, 0, 1100, 1930); lgrad(c, 0, 300, 0, 1500, ((0, 'FFC86A', .0), (1, 'FFC86A', .10 + .10 * k))); c.fill(); soft(c, x + 60, 1190, 640, 210, SUN_L, .55); oval(c, 236, 1204, 190, 24); fillc(c, (0, 0, .05), .3)
        [(rr(c, 236 + m * 86 - 62, 1120, 124, 84, 38), fs48(c, mt(EMBER, .74), 14), rr(c, 236 + m * 74 - 50, -80, 100, 1220, 30), fs48(c, mt('3A3F70', .74), 14)) for m in (-1, 1)]; barefeet48(c, x, 1190, 88, t, u * 8 * (u < .55)); lamp46(c, x + 280, 940, 230, t)
def s_takes48(c, t, u, d):
    """Very carefully."""
    a = ease(ramp(u, .0, .34)); g_ = ease(ramp(u, on(light, 6) - .06, d - .16)); bx, by = lerp(362, 742, g_), lerp(1150, 1096, g_) - 70 * math.sin(math.pi * g_); far = 520 * (1 - a)
    with view(c, lerp(1.0, 1.06, ease(u / d)), 560, 850, 540, 840):
        win48(c, t, 'three', peaches=0); soft(c, 880, 700, 640, 640, SUN, .22); hold48(c, 362, 680, 180, t, 1, box=False, mit=False, lit=.86); coat48(c, 958, -150, 600, t); lamp46(c, 930, 640, 220, t); armdark48(c, [(1230, 260), (1130, 420), (946, 432)], 70, -1)
        armdark48(c, [(1240, 980), (1130, 1330), (bx + 30 + far, by + 24)], 80, 1, -.25); thebox(c, t, bx, by, 366, eyes=True, look=(.9, -.6), wide=lerp(1, .35, g_), lit=.95, tapes=3)
        [arm3(c, (362 + k * 166, 995), (362 + k * 280, 1175), (362 + k * lerp(192, 200, g_), 1046 + 14 * g_), 166, mt(TEAL, .86), mt(EMBER, .94)) for k in (-1, 1)]; X, Y = bx + 192 + far, by - 120
        armdark48(c, [(1250, 760), (1130, 1000), (X + 40, Y)], 78, 1, 0, 'arm'); armdark48(c, [(1130, 1000), (X + 20, Y)], 70, -1)
BITE3 = light.at(18) + .16
def s_gives48(c, t, u, d):
    """There you go."""
    q = BITE3 - START['s_gives48']; k = ease(ramp(u, .02, q - .24)); done = u >= q; x, y = lerp(1220, 524, k), lerp(1190, 846, k); back = ease(ramp(u, q + .14, q + .55)); L_ = .90
    with view(c, lerp(1.08, 1.20, ease(u / d)), 490, 800, 540, 810 + 8 * hit(u, q)):
        win48(c, t, 'three', peaches=0); soft(c, 940, 860, 700, 700, SUN, .30); hold48(c, 400, 690, 190, t, 0 if done else lerp(.8, 1, k), box=False, chew=t if done else 0, lit=L_, mit=False); arm3(c, (225, 1022), (150, 1200), (250, 1180), 172, mt(TEAL, L_), mt(EMBER, .95))
        if not done: arm3(c, (575, 1022), (720, 1200), (600, 1170), 172, mt(TEAL, L_), mt(EMBER, .95)); handpeach48(c, x, y, 104, 1, 0, .98)
        else: peach48(c, 556, 872, 104, .98, 0, 1, 1, 0, -.9); arm3(c, (575, 1022), (724, 1168), (588, 972), 172, mt(TEAL, L_), mt(EMBER, .95)); armdark48(c, [(1320, 1560), (1100, 1330), (lerp(690, 1180, back), lerp(1010, 1240, back))], 80, 1)
CHOMPS = [how.t1 + .22, how.t1 + .74]
def s_how48(c, t, u, d):
    """They both do it at the same moment."""
    n = sum(t > a for a in CHOMPS); v = max([math.sin(math.pi * clamp((t - a + .10) / .26)) for a in CHOMPS])
    with view(c, lerp(1.02, 1.10, ease(u / d)), 566, 860, 540, 830): win48(c, t, 'three', peaches=0); backs48(c, t, 1, 1, v)
# ---------------- morning ----------------
def s_dawn48(c, t, u, d):
    """Two peaches. One bite each."""
    with view(c, lerp(1.34, 1.44, ease(u / d)), 560, 860, 540, 800):
        win48(c, t, 'morn', peaches=0, beam=1); box48(c, 380, 1060, 230, t, 1, True, (.9, -.3), .5, 0, 3, 1.0); peach48(c, 590, 990, 62, 1, 0, 1, 1); peach48(c, 740, 990, 62, 1, 0, 1, 1)
SHIRT = 'F4EFE6'
def morning48(c, t, lad, him, bt=None, lid=1.0, bow_=0.0, tapes=0, hold=True, grip=True, hx=896):
    """The table in the morning: she on the left, the box, he on the right with what is left of his peach."""
    win48(c, t, 'morn', peaches=0, beam=1); ms48(c, 196, 742, 146, t, hands=None, **lad); bust(c, hx, 786, 136, t, hands=(None, None), pack=False, halo=False, **him); table48(c); box48(c, 546, 1166, 336, t, 1, lid=lid, part='back')
    bt = dict(bt or {}); flaps = bt.pop('flaps', True); (bat48(c, bt.pop('x', 546), bt.pop('y', 806), 108, t, 1, feet=False, **bt) if bt else None)
    box48(c, 546, 1166, 336, t, 1, None if lid > .05 else True, (0, -1), .6, 0, tapes, bow_, lid=lid, part='front', flaps=flaps)
    if hold: peach48(c, hx - 64, 1024, 74, 1, 0, 1, 1); arm3(c, (hx + 108, 1010), (hx + 154, 1150), (hx - 28, 1086), 126)
    if grip: glove48(c, (60, 1000), (150, 1176), (352, 1010), 96, 1, 1, .2, True, SHIRT)
def s_open48(c, t, u, d):
    """There is a lot of tape."""
    q = on(seven, 5) + .10; k = out_back(ramp(u, q, q + .26), 1.4); T_ = (q - .62, q - .34, q - .06); n = sum(u < a for a in T_)
    with view(c, lerp(1.0, 1.08, ease(u / d)), 540, 880, 540, 840):
        morning48(c, t, dict(look=(.9, .9), brow=.2, mouth='hm'), dict(mood='happy' if u < q else 'calm', look=(-.8, .4), blink=blinks(u, .5)), dict(wings='fold', look=(-1, -.6), wide=.6, mouth='flat', brow=-.6, y=lerp(1010, 806, k)) if k > .02 else None, lid=min(1, k), tapes=n)
        [tape48(c, (560 + 120 * v + 30 * i, 880 - 330 * math.sin(math.pi * min(1, v)) + 300 * v * v), (690 + 120 * v + 30 * i, 830 - 330 * math.sin(math.pi * min(1, v)) + 380 * v * v), 38) for i, a in enumerate(T_) for v in [(u - a) / .55] if 0 < v < 1.25]
def s_you48(c, t, u, d):
    """Her verdict."""
    say_ = talk_amt(lady, t); q = on(lady, 4)
    with view(c, lerp(1.30, 1.38, ease(u / d)), 410, 810, 540, 800):
        morning48(c, t, dict(look=(1, .4) if u < q - .2 else (1, 0), brow=.5, talk=say_, blink=blinks(u, .8)), dict(mood='calm', look=(-.8, .2)), dict(wings='fold', look=(-1, -.3) if u < q else (1, 0), lid=.25, wide=.1, mouth='flat', brow=.6, blink=blinks(u, .4)))
def s_point48(c, t, u, d):
    """That one."""
    k = out_back(ramp(u, .10, .28), 1.5); stab = 10 * max(math.exp(-(u - a) * 9) * math.sin((u - a) * 26) if u > a else 0 for a in (.28, .52)); back = u > .92
    with view(c, lerp(1.46, 1.56, ease(u / d)), 716, 800, 540, 800):
        morning48(c, t, dict(look=(1, .1), brow=-.4, mouth='o'), dict(mood='calm', look=(-1, .1) if u < .56 else (0, 0) if u < .92 else (1, -.1), tilt=0 if not back else .16, blink=blinks(u, .66)), dict(flaps=False, x=526, y=788, wings='arms', point=True, hands=((-.70, .86), (lerp(.6, 1.86, k) + stab / 108, lerp(.7, -.02, k))), look=(1, -.1) if u > .12 else (0, 0), brow=1.1, wide=.1, mouth='o', elbows=(-1, -1)), grip=False, hx=944)
def s_some48(c, t, u, d):
    """The ear."""
    k = ease(ramp(u, .0, d)); x, y, s = 430, 960, 300
    with view(c, lerp(1.0, 1.16, k), 600, 700, 560, 740):
        win48(c, t, 'morn', peaches=0, beam=1); wash(c, (1, .93, .86), .30); bat48(c, x, y, s, t, 1, 'fold', look=(1, -.7), lid=.28, brow=.8, mouth='flat', blink=blinks(u, .5)); X, Y, R_, a = earbite48(x, y, s); glove48(c, (1180, 1500), (1090, 890), (X + 196, Y + 66), 120, -1, 1, .3, True, SHIRT); q = on(lady, 6); (teeth48(c, X, Y, R_, a, ease(ramp(u, q, q + .15)), 11), None) if u > q else None
def s_match48(c, t, u, d):
    """The same three teeth, and the last one is a little smaller."""
    x, y, s = 330, 1000, 262; px, py, ps = 806, 940, 178; k = ease(ramp(u, .22, .62)); win48(c, t, 'morn', peaches=0, beam=1); wash(c, (1, .93, .86), .30); bat48(c, x, y, s, t, 1, 'fold', look=(1, -.5) if u > .5 else (1, .1), lid=.28, brow=.9, mouth='flat'); glove48(c, (1060, 1800), (1020, 1340), (840, 1110), 140, -1, 1, .3, True, SHIRT); peach48(c, px, py, ps, 1, 0, 1, 1, 0, -.16)
    A, B = peachbite48(px, py, ps, -.16), earbite48(x, y, s); P_ = [lerp(a, b, k) for a, b in zip(A, B)]; teeth48(c, *A, 1, 10); teeth48(c, P_[0], P_[1] - 130 * math.sin(math.pi * k), P_[2], P_[3], 1, 10); q = u - .64; (tick_(c, 560, 560, 74, q) if q > 0 else None)
def s_think48(c, t, u, d):
    """Hm."""
    q = d * .55; SUNNY[0] = 1
    with view(c, lerp(1.0, 1.10, ease(u / d)), 540, 800, 540, 800):
        win48(c, t, 'morn', peaches=0, beam=1); x, y, r = 540, 760, 232; c.push_group(); bust(c, x, y, r, t, hands=(None, None), pack=False, halo=False, mood='calm', look=(0, .1) if u < q else (.95, -.5), blink=blinks(u, .3)); c.pop_group_to_source(); c.paint()
        if u < q: maw48(c, x, y, r, 0, 0, 1, 'calm', (0, .1), chew=t)
        line(c, [(x + 34, y + 122), (x + 54, y + 150), (x + 86, y + 154)], 9, rgb('6A3A24')); peach48(c, 806, 1090, 104, 1, 0, 1, 1); arm3(c, (740, 1180), (960, 1330), (838, 1180), 200)
def s_first48(c, t, u, d):
    """That one."""
    with view(c, lerp(1.06, 1.12, ease(u / d)), 620, 760, 580, 790): dream48(c, 3.0, 1, 1, 0, 0, 0, 'happy')
CH3 = end.t1 + .30
def s_truth48(c, t, u, d):
    """Oh."""
    q = CH3 - START['s_truth48']; done = u >= q
    with view(c, lerp(1.12, 1.20, ease(u / d)), 620, 760, 580, 790 + 9 * hit(u, q)): truth48(c, t, 1 if not done else 1 - .5 * ease(ramp(u, q, q + .2)), 0 if done else 1, int(done), t if done else 0, 1); (soundword(c, 'EEK!', 330, 610, 120, SUN_L, u - q, .8, -30, -60, -.14) if done else None)
def s_loop48(c, t, u, d): pinned(c, u, u, 1.16, 1.16, d)

SHOTS = [(0, s_bat48), (hook.at(6) - .10, s_latch48), (dream.t0 - .12, s_asleep48), (dream.at(3) - .10, s_peach48), (dream.at(9) - .10, s_him48), (dream.at(13) - .06, s_itsees48),
         (bite.t0 - .12, s_tiny48), (bite.at(7) - .10, s_never48), (title.t0 - .20, s_title48),
         (check.t0 - .12, s_look48), (check.at(3) - .10, s_nothing48), (check.at(4) - .10, s_didnt48), (check.at(11) - .10, s_mug48), (check.at(18) - .10, s_gone48),
         (box.t0 - .12, s_wait48), (box.at(6) - .10, s_glove48), (box.at(8) - .10, s_over48), (box.at(12) - .10, s_under48),
         (tape.t0 - .12, s_tape48), (tape.at(5) - .10, s_more48), (tape.at(11) - .16, s_inside48),
         (call.t0 - .12, s_call48), (call.at(5) - .10, s_note48), (call.at(10) - .10, s_sit48), (call.at(18) - .14, s_hungry48),
         (again.t0 - .14, s_fall48), (again.at(5) - .10, s_again48), (again.t1 + .24, s_real48),
         (light.t0 - .10, s_feet48), (light.at(4) - .10, s_takes48), (light.at(11) - .10, s_gives48), (how.t0 - .12, s_how48),
         (seven.t0 - .16, s_dawn48), (seven.at(2) - .10, s_open48), (lady.t0 - .14, s_you48), (lady.words[4][2] + .06, s_point48), (lady.at(5) - .12, s_some48), (lady.t1 + .28, s_match48),
         (end.t0 - .16, s_think48), (end.at(5) - .12, s_first48), (end.at(9) - .04, s_truth48), (TOTAL - .90, s_loop48)]
START.update({f.__name__: a for a, f in SHOTS}); STARTS = [a for a, _ in SHOTS] + [TOTAL]; [ch.__setitem__('t1', q) for ch in CH for q in STARTS if ch['words'][-1][2] - .02 < q < ch['t1']]
NOCLOCK = {'s_title48', 's_mug48', 's_peach48', 's_again48', 's_first48', 's_match48'}; MORN = seven.t0 - .17
def draw(c, t):
    c.set_source_rgb(*rgb('1A1430')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; nm = f.__name__; _now[0] = nm; u = t - STARTS[i]; SUNNY[0] = 1.0 if MORN < t < end.at(5) - .13 else 0.0
    c.save(); f(c, t, u, STARTS[i + 1] - STARTS[i]); c.restore(); SUNNY[0] = 0.0
    if nm not in NOCLOCK: night_clock(c, CLOCK(t), M0, M1, pulse=.5 + .5 * math.sin(t * 5) if nm == 's_dawn48' else 0)
    night_tag(c, NIGHT); draw_caption(c, CH, t, CAP_Y); follow_button(c, t - TOTAL + .95, y=1296) if t > TOTAL - .95 else None
if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2)); m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet': P_ = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P_ * 10:P_ * 10 + 10], f'out/ep48_s{P_}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'words': [print(k, [(i, w[0]) for i, w in enumerate(L[k].words)]) for k, _, _ in PLAN]; [print(round(ch['t0'], 2), ch['key'], [w[0] for w in ch['words']]) for ch in CH]
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
