"""Episode 22: not the door. The basement smells like rotten eggs, so he does everything right: no light, no phone, no looking for the leak, out, and away. It is freezing, but he finds a little hill that is nice and warm and has a seat on it. The gas company sends Pam. All night long the stove is fine, the furnace is fine, and the hill is bigger.
At sunrise there is no gas. There is an egg. One egg. "Was it open when you left?" He thinks of the front door. "Not the door."
It is in the picture from the start: something big and round in the dark corner of the basement, with a crack that runs further round in every shot; the lid is up when he tiptoes away; something follows him down the street under the snow, with the lid on; and he sits on that lid all night."""
import sys
from assets_egg import *
from assets_cave import soundword

PLAN = [('hook', .10, .26), ('call', .05, .20), ('gas', .05, .16), ('spark', .05, .26), ('title', .05, .42), ('go', .05, .12), ('far', .05, .22), ('hill', .05, .46), ('pam', .05, .26), ('hours', .05, .50), ('sun', .05, .55), ('p1', .05, .20), ('n1', .05, .24), ('p2', .05, .34), ('n2', .05, .26), ('p3', .05, .95), ('p4', .05, .20), ('n3', .05, .36), ('end', .05, 3.60)]
L, TOTAL = timeline('ep22', PLAN); SAY['pam'] = rgb('FFB25A')
CH = caption_chunks(L)
hook, call, gas, spark, title, go, far, hill, pam, hours, sun, p1, n1, p2, n2, p3, p4, n3, end = [L[k] for k, _, _ in PLAN]
for ch in CH:
    if ch['key'] == 'hook' and ch['t0'] > hook.at(6) - .10: ch['col'] = EMBER
CH = [ch for ch in CH if ch['key'] != 'title']
M0, M1 = 1428, 1901      # 11:48 PM; 7:41 AM, sunrise in Topeka, Kansas, on Jan 3
h1, h2, h3 = hours.at(0), hours.at(5), hours.at(10)
CLOCK = clock([(0, 1428), (title.t1, 1429), (go.t0, 1429), (go.t1, 1430), (far.t0, 1433), (far.t1, 1435), (hill.t1, 1441), (pam.t0, 1458), (pam.t1, 1466), (h1 - .06, 1498), (h1 + .10, 1500), (h2 - .30, 1503), (h2 + .06, 1560), (h3 - .30, 1563), (h3 + .06, 1620), (hours.t1, 1623), (sun.t0 - .06, 1899), (sun.t0 + .10, 1901), (TOTAL, 1908)])
RIM, SEAT, WAKE = end.t1 + .10, end.t1 + 1.02, end.t1 + 1.86      # the open egg, the lid he sits on, and what opens its eyes
def sm(t, sp, ph=0.0): return math.sin(t * sp + ph)
def on(l, i): return l.at(i) - START[_now[0]]
_now = ['']
def cocoa(c, x, y, s, t, steam=1.0): rrect_(c, x - s * .36, y - s * .5, s * .72, s, s * .12, rgb('F2578A'), s * .12); c.new_path(); c.arc(x + s * .42, y, s * .24, -1.4, 1.4); c.set_source_rgb(*INK); c.set_line_width(s * .13); c.stroke(); (soft(c, x + 6 * sm(t, 2), y - s * 1.0, s * .30, s * .55, (1, 1, 1), .5 * steam) if steam else None)

# ---------------- in the dark ----------------
def s_switch(c, t, u, d):
    """Eggs?"""
    k = ease(ramp(u, .15, d - .2)); hx, hy = lerp(1.72, 2.02, k), lerp(.42, -.45, k)
    with Cam(c, lerp(1.0, 1.10, ease(u / d)), 560, 860): darkroom22(c, t, .46, dict(crack=.12)); haze22(c, t + 3, .30, 420, 1300); stink22(c, 610, 1010, 230, t, .95, 2); switchplate22(c, 800, 740, 232, .92); bust(c, 300, 890, 172, t, hands=((.10, .72), (hx, hy)), bends=(1, -1), mood='scared', look=(1.0, -.25), halo=False, tilt=-.04); stink22(c, 100, 760, 190, t, .8, 5, 2)
    vignette(c, .44)
def s_dont(c, t, u, d):
    """That close."""
    a = on(hook, 7); k = out_cubic(clamp(u / max(.1, a))); j = 5 * sm(t, 41) * (u > a)
    with Cam(c, lerp(1.0, 1.14, ease(u / d)), 640, 760): c.set_source_rgb(*rgb('333A74')); c.paint(); _brick_(c); haze22(c, t, .22, 400, 1300, 5, 6); switchplate22(c, 650, 740, 640, .97); sleeve(c, (-260, 1420), (lerp(150, 432, k) + j, lerp(1130, 906, k) + j * .6), 250, 1, mt(TEAL, .85), mt(EMBER, .92))
    vignette(c, .46)
def _brick_(c): R = random.Random(12); [(rr(c, -60 + 236 * i - (118 if j % 2 else 0) + 8, 40 + 108 * j, 220, 92, 12), fillc(c, '414985', .55 if R.random() < .5 else .28)) for j in range(18) for i in range(6)]
def s_time(c, t, u, d):
    """One house, one light switch."""
    z = lerp(.60, .66, ease(u / d))
    with Cam(c, z, 540, 960, (540 - 720) * z, (960 - 1085) * z): cut22(c, t, .52, egg=dict(lit=.10, edge=.55, crack=.2), him=lambda c: hero(c, 262, 1500, 330, mood='scared', look=(-.6, 0), hands=((-.13, -.02), (.10, .05)), facing=-1)); switchplate22(c, 170, 1330, 74, .9); stink22(c, 640, 1200, 150, t, .8, 1, 3); snow(c, t, .25, .7, .75, (0, 1))
    vignette(c, .42)
def s_foot(c, t, u, d):
    """All the way down there."""
    a = on(call, 9); k = ease(ramp(u, a - .10, a + .55))
    with Cam(c, lerp(1.0, 1.16, ease(u / d)), 540, 960): stairsdown22(c, t, .84 * k, lambda c: (switchplate22(c, 676, 880, 66, .8), hero(c, 520, 1070, 268, mood='shock', look=(0, -1), hands=((-.13, .17), (.36, -.12)), blink=1 if .30 < u - a < .40 else 0)))
    vignette(c, .40)
def s_hand(c, t, u, d):
    """One more millimetre."""
    j = 4 * sm(t, 37); z = lerp(1.0, 1.10, ease(u / d))
    with Cam(c, z, 540, 800, rot=-.05): c.set_source_rgb(*rgb('2E356E')); c.paint(); _brick_(c); switchplate22(c, 560, 780, 900, .95, on=.10); sleeve(c, (1330, 1560), (706 + j, 1010 + j), 330, -1, mt(TEAL, .85), mt(EMBER, .92)); q = (u * .9) % 1; drop22(c, 770, 850 + 190 * q, 22, 1 - q * .6)
    vignette(c, .50)
def drop22(c, x, y, r, a=1.0): c.new_path(); c.move_to(x, y - r * 1.6); c.curve_to(x + r * .9, y - r * .2, x + r, y + r * .9, x, y + r * .9); c.curve_to(x - r, y + r * .9, x - r * .9, y - r * .2, x, y - r * 1.6); c.close_path(); c.set_source_rgba(*rgb('9FE4FF'), a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(r * .32); c.stroke()
def s_leak(c, t, u, d):
    """The smell has a question."""
    k = ramp(u, .02, .55)
    with Cam(c, 1.0 + .06 * ease(u / d), 540, 860): darkroom22(c, t, .46, dict(crack=.35)); haze22(c, t + 5, .30, 400, 1300, 8); bust(c, 420, 1010, 178, t, hands=((-1.0, 3.2), (.12, .72)), mood='scared', look=(.4, -.9), halo=False)
    Q = [(560, 560), (560, 470), (640, 420), (730, 440), (770, 520), (740, 600), (670, 650), (650, 720), (650, 770)]; S = smooth22(Q); n = max(2, int(len(S) * k)); w = 12 * sm(t, 6)
    for lw_, col, a in ((62, INK, .9), (36, rgb('AEE04D'), 1)): line(c, [(x + w * math.sin(y / 60 + t * 5) * .5, y) for x, y in S[:n]], lw_, col, a)
    if k > .95: c.new_path(); c.arc(652, 850, 27, 0, 2 * math.pi); fill_stroke(c, rgb('AEE04D'), 13)
    vignette(c, .44)
def smooth22(P, n=9):
    O = []
    for i in range(len(P) - 1):
        a, b, c_, d_ = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        for j in range(n): q = j / n; O.append(tuple(.5 * (2 * b[m] + (c_[m] - a[m]) * q + (2 * a[m] - 5 * b[m] + 4 * c_[m] - d_[m]) * q * q + (3 * b[m] - a[m] - 3 * c_[m] + d_[m]) * q ** 3) for m in (0, 1)))
    return O + [P[-1]]
def lab22(c, t): c.set_source_rgb(*rgb('4A62B8')); c.paint(); [(rr(c, -40 + 190 * i - (95 if j % 2 else 0), 60 + 150 * j, 176, 136, 14), fillc(c, '5670C6', .55)) for j in range(14) for i in range(8)]
def pipeset(c, t, green, squeeze, mood, look, puffs=0.0, hand=False):
    """World 0..2160 wide: the bottle at 600, his face at the end of the pipe, 1660."""
    lab22(c, t); c.save(); c.translate(1080, 0); lab22(c, t); c.restore(); pipe22(c, t, 900, 140, green, -80, 1420, 560 if green else None); perfume22(c, 640, 738, 300, squeeze)
    if puffs > .02: [soft(c, 520 - 30 * i * 0 + 14 * sm(t, 20, i), 640 + 60 + 40 * i * puffs, 46 + 26 * i, 40 + 20 * i, STINK22, .8 * puffs) for i in range(4)]
    if hand: sleeve(c, (1190, 560), (640 + 300 * .52 + 40, 738 - 300 * 1.20 + 8), 170, -1, rgb('35508E'), rgb('E9E2D4'))
    bust(c, 1700, 930, 190, t, hands=((-1.0, 3.2), (1.0, 3.2)) if mood != 'woozy' else ((-.10, .74), (1.0, 3.2)), mood=mood, look=look, halo=False)
    for i in range(5):
        yy = 838 + 30 * i; g = green > 1500; c.new_path(); [c.line_to(x, yy + 10 * math.sin(x / 40 - t * 9 + i)) for x in range(1424, 1424 + int(90 + 10 * (i % 3)), 8)]; c.set_source_rgba(*(STINK22 if g else (.86, .93, 1)), .9 if g else .55); c.set_line_width(12 if g else 8); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
def s_clear(c, t, u, d):
    """Nothing."""
    a = on(gas, 8); k = out_back(ramp(u, a - .05, a + .20), 1.6)
    with Cam(c, 1.0, 540, 960, -1160 + 60 * (1 - out_cubic(u / d))): pipeset(c, t, 0, 0, 'calm' if u < a + .3 else 'happy', (-.9, .1))
    if k > .03: pill(c, 'NO SMELL', 700, 600, 84, k)
    vignette(c, .30)
def s_bottle(c, t, u, d):
    """One little pump."""
    a = on(gas, 16) - .05; q = clamp(1 - abs(u - a) / .16)
    with Cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 800, -120): pipeset(c, t, 560 + 1500 * max(0, u - a) if u > a else 0, q, 'calm', (0, 0), clamp(1 - (u - a) / .45) if u > a else 0, True)
    vignette(c, .30)
def s_notice(c, t, u, d):
    """Oh, he notices."""
    g = lerp(1050, 1700, clamp(u / .28)); w = u > .30
    with Cam(c, 1.0 + (.05 * math.exp(-(u - .3) * 6) if w else 0), 540, 860, -1160, 4 * sm(t, 50) * (w and u < .6)): pipeset(c, t, g, 0, 'woozy' if w else 'happy', (-.5, 0))
    if w: soundword(c, 'BLEH', 770, 610, 170, rgb('C8F06A'), u - .30, 1.2, 0, -20, -.08, .15); wash(c, STINK22, .10)
    vignette(c, .32)
def s_spark(c, t, u, d):
    """Cute. Until it isn't."""
    a, b = on(spark, 3) - .04, on(spark, 7) - .02; k = out_back(ramp(u, a, a + .18), 2.2); boom = ramp(u, b, b + .14)
    c.set_source_rgb(*rgb('171B44')); c.paint(); haze22(c, t, .55, 420, 1300, 4, 10)
    with Cam(c, lerp(1.0, 1.10, ease(u / d)), 540, 780):
        for s_ in (-1, 1): y = 780 + s_ * lerp(330, 150, ease(ramp(u, 0, a))); path(c, ('M', 400, y + s_ * 560), ('L', 400, y + s_ * 110), ('C', 400, y + s_ * 20, 680, y + s_ * 20, 680, y + s_ * 110), ('L', 680, y + s_ * 560), 'Z'); lgrad(c, 400, 0, 680, 0, ((0, 'F2A66A', 1), (.4, 'FFD0A0', 1), (1, 'B8683A', 1))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(16); c.stroke()
        if k > .03:
            s_ = 120 * k * (1 + .06 * sm(t, 23)); bolt22(c, 540, 780, s_, 1, .12 * sm(t, 9)); c.new_path(); c.arc(540, 780, s_ * .46, 0, 2 * math.pi); fill_stroke(c, rgb('EAF8FF'), s_ * .07)
            for q in (-1, 1): oval(c, 540 + q * s_ * .17, 772, s_ * .055, s_ * .085); fillc(c, INK)
            c.new_path(); c.arc(540, 790, s_ * .16, math.pi * .15, math.pi * .85); c.set_source_rgb(*INK); c.set_line_width(s_ * .06); c.stroke()
    if boom > .01:
        r = 2350 * out_cubic(boom); glow(c, 540, 780, r * 1.2, rgb('FFB02E'), 1)
        for k_, col in ((1, 'FF6438'), (.70, 'FFC23D'), (.40, 'FFF6D8')): poly(c, [(540 + math.cos(i * math.pi / 14) * r * k_ * (.62 if i % 2 else .46), 780 + math.sin(i * math.pi / 14) * r * k_ * (.62 if i % 2 else .46)) for i in range(28)]); fill_stroke(c, rgb(col), 14)
        soundword(c, 'BOOM', 540, 780, 260, PAPER, u - b, 1.2, 0, 0, -.06, .10)
    vignette(c, .34 * (1 - boom))
def s_three(c, t, u, d):
    """No. No. And no."""
    A = [on(spark, 9) - .10, on(spark, 11) - .10, on(spark, 12) - .06]; c.set_source_rgb(*rgb('1C2150')); c.paint()
    for i, (a, col, fn) in enumerate(zip(A, ('4B62B8', 'B4537E', '4E9C94'), (lambda c, x, y: switchplate22(c, x, y, 232, 1.0), lambda c, x, y: handset22(c, x, y, 240, -.10), lambda c, x, y: doorbell22(c, x, y, 232)))):
        if u < a: continue
        y = 444 + 284 * i; x = lerp((-1, 1)[i % 2] * 1200, 0, out_cubic((u - a) / .16)); hit = u - a - .16; c.save(); c.translate(x, 0); c.rectangle(-60, y - 136, W + 120, 272); fillc(c, col); c.save(); c.rectangle(-60, y - 136, W + 120, 272); c.clip(); [line(c, [(k * 130 - 100, y - 150), (k * 130 + 60, y + 150)], 40, (1, 1, 1), .06) for k in range(10)]; fn(c, 330, y); bolt22(c, 520, y - 40, 62 * out_back(clamp(hit / .12), 2) if hit > 0 else 0, 1, .2 * sm(t, 17, i)); c.restore(); line(c, [(-60, y - 136), (W + 60, y - 136)], 14, INK); line(c, [(-60, y + 136), (W + 60, y + 136)], 14, INK); cross_(c, 790, y, 92, hit - .04); c.restore()
    vignette(c, .26)
def s_title(c, t, u, d):
    """There is a way out, and it is up."""
    with Cam(c, lerp(1.0, 1.10, ease(u / d)), 540, 760): stairsup22(c, t, .9); haze22(c, t, .20, 500, 1400, 6, 6)
    wash(c, (.02, .02, .10), .30); title_words(c, u, 780); vignette(c, .46)

# ---------------- up, past the stove, and out ----------------
WAY = [(0.0, 330, 1438), (1.0, 806, 888)]      # the stairs in the cut-open house
def tip22(c, x, y, ph, mood='scared', look=(0, 0), s=300, hands=None): st = math.sin(ph); hero(c, x, y - 7 * abs(math.cos(ph)), s, feet=((-.10 * st, -.05 * max(0, math.cos(ph))), (.10 * st, -.05 * max(0, -math.cos(ph)))), hands=hands or ((-.24, -.18), (.24, -.18)), mood=mood, look=look, facing=1, lean=.10)
def s_up(c, t, u, d):
    """Hands where everybody can see them. In the corner, something lifts its lid."""
    k = clamp(u / d); x, y = lerp(372, 700, k), lerp(1400, 1010, k); lf = ease(ramp(u, d * .42, d * .80)); z = 1.12
    with Cam(c, z, 540, 960, (540 - lerp(650, 760, k)) * z, (960 - lerp(1270, 1160, k)) * z): cut22(c, t, .50, egg=dict(lit=.12, edge=.60, crack=1, lid=(-.01, -.035 * lf - .004, -.13 * lf)), him=lambda c: tip22(c, x, y, u * 13, look=(.3, -.5))); haze22(c, t, .12, 1000, 1500, 6, 5)
    vignette(c, .42)
def s_kitchen(c, t, u, d):
    """He brought the magnifying glass. No."""
    a = on(go, 7); th = ramp(u, a + .02, a + .50); x = lerp(800, 1130, clamp(u / d)); z = 1.22
    def lens(c, X, Y, r, rot): c.save(); c.translate(X, Y); c.rotate(rot); line(c, [(0, r), (0, r * 2.5)], r * .42, INK); line(c, [(0, r), (0, r * 2.5)], r * .20, rgb('C08A5E')); c.new_path(); c.arc(0, 0, r, 0, 2 * math.pi); c.set_source_rgba(.75, .92, 1, .45); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(r * .42); c.stroke_preserve(); c.set_source_rgb(*SUN); c.set_line_width(r * .18); c.stroke(); c.restore()
    with Cam(c, z, 540, 960, (540 - lerp(900, 1040, clamp(u / d))) * z, (960 - 850) * z): cut22(c, t, .56, egg=dict(lit=.12, edge=.5, crack=1, lid=(-.01, -.05, -.20)), him=lambda c: (tip22(c, x, 884, u * 13, 'calm' if th <= 0 else 'smug', (.8, 0), 300, ((-.13, .10), (.22, -.10)) if th <= 0 else ((-.22, -.14), (.20, .10))), lens(c, x + 66, 700, 24, .3) if th <= 0 else lens(c, x + 40 - 330 * th, 690 - 330 * th * (1 - th) * 2.4 + 60 * th, 24, -9 * th) if th < 1 else None))
    vignette(c, .40)
def s_out(c, t, u, d):
    """Out."""
    k = out_back(clamp(u / .16), 1.8); j = shake(u, .10, 16, 9, 60); q = out_cubic(ramp(u, .06, d)); s_ = lerp(330, 760, q); x, y = lerp(540, 470, q), lerp(1010, 1330, q); ph = u * 24
    with Cam(c, 1.0, 540, 900, 0, j): c.set_source_rgb(*rgb('231C58')); c.paint(); bstreet22(c, 'night', 0, -500); lgrad(c, 0, 1100, 0, 1500, ((0, 'B9BEF4', 1), (1, '6F75C4', 1))); c.rectangle(-60, 1160, W + 120, 1000); c.fill(); home22(c, 540, 1190, 960, t, .72, 'night', min(1.08, k), stink=1.0); snow(c, t, .4, .8, .8, (0, 1)); hero(c, x, y, s_, feet=((-.20 * math.sin(ph), -.10 * max(0, math.cos(ph))), (.20 * math.sin(ph), -.10 * max(0, -math.cos(ph)))), hands=((-.30, -.22 + .05 * sm(t, 30)), (.30, -.22 - .05 * sm(t, 30))), mood='shock', look=(0, .3), lean=.06); [puff(c, x + (i - 3.5) * 40 * q * 2, y - 12 - 30 * abs(sm(u, 9, i)), 34 * (1 - .4 * q), (.95, .96, 1), .8) for i in range(8)]
    vignette(c, .34)
def mpath(v): return 540 + 235 * v ** 1.35 + 16 * v * math.sin(v * 17), 762 + 448 * v ** 1.75, 15 + 215 * v ** 1.75
def s_far(c, t, u, d):
    """Far enough. Something else thinks so too."""
    v = ease(clamp(u / (d - .05))) * .98; P = [mpath(v * i / 30) for i in range(31)]; tk = talk_amt(far, t)
    with Cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 960): bstreet22(c, 'night'); c.rectangle(524, 727, 32, 38); fillc(c, '120F26'); stink22(c, 540, 730, 60, t, .9, 1, 2); x, y, s_ = mpath(v); mole22(c, x, y, s_, t, .78, trail=P); snow(c, t, .3, .8, .85, (0, 1))
    bust(c, 268, 930, 158, t, hands=((-1.0, 3.2), (1.02, .30)), bends=(1, -1), mood='scared', look=(-.5, .1), talk=.8 * abs(sm(t, 12)) * (u > .2), halo=False, pack=True); c.save(); c.translate(268 + 1.00 * 158, 930 + .18 * 158); c.rotate(.12); rrect_(c, -22, -66, 44, 128, 14, rgb('2B2F5C'), 9); c.restore(); snow(c, t, .3, .8, .9, (2,)); a = on(far, 4) - .05; [pill(c, q, 640 + 116 * i, 420, 92, out_back(ramp(u, a + .13 * i, a + .13 * i + .14), 1.7), INK, SUN_L) for i, q in enumerate('911')]; vignette(c, .36)

# ---------------- the hill ----------------
def s_cold(c, t, u, d):
    """Behind you."""
    a = d * .52; k = out_cubic(clamp(u / a)); x, y, s_ = lerp(690, 800, k), lerp(1130, 1196, k), lerp(210, 300, k); sh = shake(u, a, 9, 9, 50)
    with Cam(c, 1.04, 540, 960, 0, sh): bstreet22(c, 'night', -20, 10); mole22(c, x, y + 8 * math.exp(-(u - a) * 7) * (u > a), s_, t if u < a else 0, .80, trail=[mpath(q) for q in (.7, .8, .9)] + [(x, y, s_)]); steam22(c, x, y - 40, 60, t, .5 * (u > a)); snow(c, t, .35, .8, .9, (0, 1))
    bust(c, 330, 930, 176, t, hands=((-.35, 2.15), (.50, 2.10)), mood='cold', look=(-.4, .2), shiver=1.0, blue=.7, halo=False); breath(c, 360, 1010, 120, t, 1.1, .6); snow(c, t, .35, .8, .9, (2,)); vignette(c, .38)
def s_hill(c, t, u, d):
    """Has that always been here?"""
    a = .16; k = out_back(clamp((u - a) / .30), 1.5); th = clamp(k)
    with Cam(c, lerp(1.0, 1.08, ease(u / d)), 620, 1050):
        bstreet22(c, 'night', -20, 0)
        if u < a: mole22(c, 690, 1210, 330, 0, .8)
        else: hill22(c, 690, 1236, 330 + 130 * k, 190 + 80 * k, t, .84, snowy=1.2 - .6 * th, steam=.9 * ramp(u, .5, .9), cap=214, hint=.34, ground='9FA4E2'); [puff(c, 690 + math.cos(-math.pi * (i + .5) / 11) * 300 * out_cubic((u - a) / .5), 1190 + math.sin(-math.pi * (i + .5) / 11) * 230 * out_cubic((u - a) / .5) + 260 * (u - a) ** 2, 34 * (1 - (u - a) / .7), (.96, .97, 1), .9) for i in range(11) if u - a < .7]
        hero(c, 270, 1262, 470, mood='shock' if u < .75 else 'calm', look=(1.0, .5), hands=((-.14, .18), (.16, .10) if u > .75 else (.20, -.02)), facing=1); snow(c, t, .3, .8, .85, (0, 1))
    vignette(c, .36)
def s_warm(c, t, u, d):
    """Two warm holes. They breathe. How nice."""
    b = .5 + .5 * sm22(t, 2 * math.pi / 2.6, -1.2)
    with Cam(c, lerp(1.0, 1.07, ease(u / d)), 540, 900): bstreet22(c, 'night', 0, -260); hill22(c, 540, 1352, 1900, 1230, t, .90, snowy=.5, steam=0, cap=0, hint=.44, ground='8E94D8'); [steam22(c, 540 + k * 152, 1352 - 1230 * .225, 330, t, 1.0, k, 7, way=k * .10) for k in (-1, 1)]
    for k in (-1, 1): x = 540 + k * (292 + 8 * sm(t, 7, k)); sleeve(c, (540 + k * 640, 1640), (x - k * 30, 1010 + 10 * sm(t, 5, k)), 270, k, mt(TEAL, .9), mt(EMBER, .95))
    vignette(c, .36)
def s_seat(c, t, u, d):
    """Made for him."""
    a = .30; fall = ease(clamp(u / a)); sq = .16 * math.exp(-(u - a) * 5.5) * math.cos((u - a) * 21) if u > a else 0; w, h = 520 * (1 + sq * .5), 312 * (1 - sq)
    def him(c, x, y): sit(c, x, lerp(y - 260, y + 10, fall), 330, t, cross=True, mood='happy' if u > a else 'calm', look=(0, .4))
    with Cam(c, lerp(1.0, 1.06, ease(u / d)), 560, 1000): bstreet22(c, 'night'); hill22(c, 560, 1262, w, h, t, .86, snowy=.5, steam=1.0, cap=236, him=him, hint=.34, ground='9A9FDF'); snow(c, t, .3, .8, .85, (0, 1)); [soft(c, 560 + k * 60, 1190 - 60 * (u - a), 60, 46, (1, 1, 1), .8 * (1 - clamp((u - a) / .5))) for k in (-1, 1) if u > a]
    vignette(c, .36)

# ---------------- Pam ----------------
def onhill(t, mood='calm', look=(0, 0), s=250, **f): return lambda c, x, y: sit(c, x, y + 8, s, t, cross=True, mood=mood, look=look, **f)
def s_van(c, t, u, d):
    """Nothing has ever surprised her."""
    a = on(pam, 3); vx = lerp(1700, 800, out_cubic(clamp(u / .7))); k = out_back(ramp(u, a - .12, a + .22), 1.25)
    with Cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 960): bstreet22(c, 'night'); van22(c, vx, 1190, 660, t, .84, 1.0, face=-1); snow(c, t, .3, .8, .85, (0, 1))
    if k > .02: pam22(c, 370, lerp(2200, 806, k), 184, t, hands=((-1.05, 3.4), (1.05, 3.4)), lit=.97, look=(.2, .1), blink=1 if .30 < u - a - .3 < .42 else 0)
    vignette(c, .34)
def s_machine(c, t, u, d):
    """Sniff. Sniff sniff."""
    a = on(pam, 10); y = lerp(1130, 700, ease(clamp(u / a))) if u < a else 700; phew = u > a + .18
    with Cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 960):
        bstreet22(c, 'night', 60, 0); hill22(c, 800, 1330, 760, 400, t, .84, snowy=.3, steam=.6, cap=300, hint=.30, ground='9298DC'); sit(c, 800, 846, 440, t, cross=True, mood='calm' if u < a else 'sad', look=(-.9, .4) if not phew else (.9, .9))
        pam22(c, 200, 850, 150, t, hands=((-1.05, 3.4), (1.30, 2.0)), bends=(1, -1), lit=.97, look=(.9, .2)); sniffer22(c, 430, 1140, 240, t, ((640 + 14 * sm(t, 15) - 430) / 240, (y - 1140) / 240), 'sniff' if not phew else '', 'phew' if phew else None, 1.0, 1.0); snow(c, t, .3, .8, .85, (0, 1))
    if phew: stink22(c, 930, 760, 130, t, .8, 3, 2)
    vignette(c, .34)
def tape22(c, x0, y0, x1, y1, s, lab='DO NOT ENTER'):
    a = math.atan2(y1 - y0, x1 - x0); L_ = math.hypot(x1 - x0, y1 - y0); c.save(); c.translate(x0, y0); c.rotate(a); c.rectangle(0, -s / 2, L_, s); fill_stroke(c, rgb('FFD24A'), s * .11); c.rectangle(0, -s / 2, L_, s); c.clip(); w = tw(lab + '   ', s * .62); [text(c, lab, w * i + 20, s * .22, s * .62, INK, align='l') for i in range(int(L_ / w) + 2)]; c.restore()
def s_nobody(c, t, u, d):
    """Nobody means nobody."""
    k = out_back(clamp(u / .22), 1.6)
    with Cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 860): bstreet22(c, 'night', 0, -520); lgrad(c, 0, 1000, 0, 1500, ((0, 'B4B9F0', 1), (1, '6A70C0', 1))); c.rectangle(-80, 1080, W + 160, 1000); c.fill(); home22(c, 540, 1110, 820, t, .66, 'night', .9, stink=.8); tape22(c, -60, 830, W + 60, 700, 74); tape22(c, -60, 900, W + 60, 1000, 74); snow(c, t, .3, .8, .8, (0, 1))
    hy = lerp(3.0, 1.15, k); pam22(c, 540, 960, 176, t, hands=((-1.05, 3.4), None), lit=.97, brow=-.3); a = (540 + .95 * 176, 960 + 1.9 * 176); hx, hy = 540 + 1.75 * 176, 960 + hy * 176; arm3(c, a, (hx + 40, a[1] + 10), (hx, hy + 90), 176, rgb('35508E'), rgb('E9E2D4')); palm22(c, hx, hy, 118)
    vignette(c, .32)
def palm22(c, x, y, r):
    """A glove that says stop."""
    q = rgb('E9E2D4'); [(rr(c, x + (i - 1.5) * r * .46 - r * .20, y - r * (1.42 + (.14 if i in (1, 2) else 0)), r * .40, r * 1.2, r * .20), fill_stroke(c, q, r * .12)) for i in range(4)]; c.save(); c.translate(x - r * .80, y - r * .02); c.rotate(-.75); rr(c, -r * .20, -r * .80, r * .42, r * 1.0, r * .20); fill_stroke(c, q, r * .12); c.restore(); rr(c, x - r * .90, y - r * .62, r * 1.80, r * 1.45, r * .46); fill_stroke(c, q, r * .12); rr(c, x - r * .78, y - r * .52, r * 1.56, r * .6, r * .3); fillc(c, q); [line(c, [(x + (i - 1) * r * .46, y - r * .60), (x + (i - 1) * r * .46, y - r * .40)], r * .08, INK, .7) for i in range(3)]
def oktag(c, lab, x, y, u, a):
    k = out_back(ramp(u, a - .05, a + .18), 1.6)
    if k > .03: pill(c, lab, x, y, 84, k); tick_(c, x + (tw(lab, 84) + 92) / 2 + 4, y - 44, 46, u - a - .14)
def s_one(c, t, u, d):
    """One pot, no leak."""
    a = on(hours, 4)
    def inside(c):
        [rrect_(c, 200 + 170 * i, 470, 120, 96, 14, rgb(q), 10, INK) for i, q in enumerate(('E5484F', '6FA9CC', '6FB79C'))]; line(c, [(150, 572), (700, 572)], 18, INK); rrect_(c, 560, 930, 420, 420, 18, rgb('F7F2E8'), 14, INK); [(c.new_path(), c.arc(620 + 78 * i, 990, 22, 0, 2 * math.pi), fill_stroke(c, rgb('E5484F'), 10)) for i in range(4)]; rrect_(c, 640, 820, 200, 110, 18, rgb('5A7FC4'), 13, INK); line(c, [(840, 850), (900, 840)], 26, INK); line(c, [(840, 850), (900, 840)], 10, rgb('3E5C9C'))
        pam22(c, 380, 850, 150, t, hands=((-1.05, 3.4), (1.55, 1.55)), look=(.8, .4), blink=1 if .5 < u < .6 else 0); sniffer22(c, 540, 1130, 170, t, ((690 - 540) / 170, (790 - 1130) / 170), '0', 'ok' if u > a - .1 else None, 1 if u < a else 0)
    with Cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 800): window22(c, t, inside)
    snow(c, t, .3, .8, .9, (0, 1, 2)); oktag(c, 'STOVE', 470, 1250 - 860, u, a); vignette(c, .30)
def s_two(c, t, u, d):
    """She leans on something. It is dark down there."""
    a = on(hours, 9); c.set_source_rgb(0, 0, 0)
    with Cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 860):
        darkroom22(c, t, .44, dict(lit=.17, edge=.5, crack=1, lid='off', rim=0), boxes=False); furnace22(c, 190, 1330, 700, .62, t, .8); poly(c, [(560, 720), (-60, 760), (-60, 1420), (420, 1420)]); lgrad(c, 560, 0, -60, 0, ((0, 'FFF3B8', .42), (1, 'FFF3B8', .08))); c.fill(); pam22(c, 590, 900, 146, t, hands=((-1.45, 2.0), (1.55, .95)), bends=(1, -1), lit=.80, lamp=1.0, look=(-1.0, .3)); sniffer22(c, 372, 1180, 160, t, ((250 - 372) / 160, (960 - 1180) / 160), '0', 'ok' if u > a - .1 else None, 1 if u < a else 0, .9)
    oktag(c, 'FURNACE', 470, 392, u, a); vignette(c, .46)
def s_grow(c, t, u, d):
    """Hm."""
    a = on(hours, 14); k = ease(clamp(u / (d - .25))); w, h = lerp(600, 960, k), lerp(330, 640, k); lk = (.9, .2) if u > a else (0, .9 if u > .5 else 0)
    def him(c, x, y): sit(c, x, y + 8, 250, t, cross=True, mood='calm' if u < a - .1 else 'shock', look=lk, blink=1 if .4 < u < .5 else 0); cocoa(c, x - 96, y - 92, 44, t)
    with Cam(c, 1.0, 540, 960): bstreet22(c, 'late'); lamp22(c, 930, 1330, 960, .95, .62); hill22(c, 500, 1300, w, h, t, .78, snowy=.35, steam=1.0, cap=236, him=him, hint=.38, ground='757BC8'); soft(c, 900, 420, 520, 420, rgb('FFC46A'), .16); snow(c, t, .2, .6, .7, (0, 1))
    vignette(c, .40)

# ---------------- 7:41 AM ----------------
def s_sunup(c, t, u, d):
    """Over the roofs."""
    roofs22(c, t, ease(clamp(u / d)), 40 * ease(u / d)); vignette(c, .16)
def s_first(c, t, u, d):
    """Down there it is still night."""
    k = ease(ramp(u, .10, .62)); SUNNY[0] = k
    def him(c, x, y): sit(c, x, y + 10, 420, t, cross=True, mood='happy' if u > .4 else 'calm', look=(-.9, -.1)); cocoa(c, x + 156, y - 150, 70, t)
    with Cam(c, lerp(1.0, 1.07, ease(u / d)), 540, 800): roofs22(c, t, 1.0, 60); hill22(c, 560, 1900, 1240, 900, t, .95, snowy=.2, steam=0, cap=330, him=him, hint=.2, ground=None, sunline=.10 + .30 * k)
    vignette(c, .16)
def s_high(c, t, u, d):
    """Pretty high up."""
    k = ease(ramp(u, 0, d)); SUNNY[0] = 1.0
    with Cam(c, lerp(1.12, .98, k), 540, 900): bstreet22(c, 'dawn', 0, 60); van22(c, 190, 1262, 250, t, .95, .7); hill22(c, 540, 1392, 980, 770, t, .97, snowy=.22, steam=1.0, cap=170, him=onhill(t, 'happy', (0, .6), 176), hint=.40, ground='EFCFDD', sunline=.24); [bird22(c, 130 + 60 * i + 90 * u, 500 + 34 * (i % 2) - 20 * u, 26, t + i) for i in range(3)]
    vignette(c, .14)
def bird22(c, x, y, s, t): f = .5 * math.sin(t * 13); c.new_path(); c.move_to(x - s, y - s * (.3 + f)); c.curve_to(x - s * .5, y - s * .6 * (1 + f), x - s * .2, y - s * .1, x, y); c.curve_to(x + s * .2, y - s * .1, x + s * .5, y - s * .6 * (1 + f), x + s, y - s * (.3 + f)); c.set_source_rgb(*INK); c.set_line_width(s * .22); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
def s_nogas(c, t, u, d):
    """From up here she is very small."""
    SUNNY[0] = 1.0; w = .10 * abs(sm(t, 11))
    def tiny(c): soft(c, 552, 676, 60, 16, (.1, .1, .3), .4); pamsmall22(c, 540, 670, 150, t, hands=((-.24, -.20 - w), (.24, -.20 - w)), lit=.95, talk=talk_amt(p1, t), look=(0, -.6)); van22(c, 740, 560, 210, t, .95, .8)
    with Cam(c, lerp(1.10, 1.0, ease(u / d)), 540, 800): fromabove22(c, t, tiny); [boot22(c, 540 + k * 118, 1064 + 16 * sm(t, 4, k), 150, k) for k in (-1, 1)]; shellcap22(c, 540, 1560, 760, 1.0)
    k = out_back(clamp(u / .2), 1.5); bubble18_(c, 540, 412, 520, 128, (540, 520), k, 'NO GAS!'); vignette(c, .20)
def bubble18_(c, x, y, w, h, tail, k, s):
    if k > .03:
        with Cam(c, k, *tail): poly(c, [(x - 34, y + h * .4), tail, (x + 34, y + h * .4)]); fill_stroke(c, PAPER, 13); rr(c, x - w / 2, y - h / 2, w, h, h * .42); fill_stroke(c, PAPER, 13); poly(c, [(x - 26, y + h * .38), (x, tail[1] - 34), (x + 26, y + h * .38)]); fillc(c, PAPER); text(c, s, x, y + 32, 92, INK)
def boot22(c, x, y, s, k): line(c, [(x - k * 30, y + 260), (x, y)], s * .62, INK); line(c, [(x - k * 30, y + 260), (x, y)], s * .42, rgb('3A3F70')); c.save(); c.translate(x, y - 10); c.rotate(-k * .12); rr(c, -s * .34, -s * .78, s * .68, s * .95, s * .30); fill_stroke(c, EMBER, s * .10); rr(c, -s * .24, -s * .66, s * .48, s * .50, s * .2); fillc(c, mix(EMBER, (1, 1, 1), .25), .7); c.restore()
def skyset(c, t, dy=0): roofs22(c, t, 1.0, 240 + dy)
def s_then(c, t, u, d):
    """Good question."""
    SUNNY[0] = 1.0
    with Cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 860): skyset(c, t); hill22(c, 540, 2300, 1900, 1120, t, 1.0, snowy=.2, steam=0, cap=0, hint=0, ground=None, sunline=.5); bust(c, 540, 850, 190, t, hands=((-1.0, 3.2), (.62, .92)), mood='calm', look=(.1, 1.1), talk=0, halo=False, tilt=.06)
    vignette(c, .16)
def pamset(c, t, u, d, z0=1.0, z1=1.05, x=520, y=880, r=200, fuzz=True, **f):
    with Cam(c, lerp(z0, z1, ease(u / d)), 540, 860):
        bstreet22(c, 'dawn', 120, 0)
        if fuzz: hill22(c, 1010, 1330, 1500, 1330, t, .84, snowy=.12, steam=0, cap=0, hint=.0, ground='E6C6DA')
        van22(c, 60, 1150, 420, t, .95, .6) if not fuzz else None; pam22(c, x, y, r, t, lit=1.0, **f)
    vignette(c, .18)
def s_anegg(c, t, u, d): pamset(c, t, u, d, talk=talk_amt(p2, t), look=(0, -.8), blink=1 if .92 < u < 1.02 else 0, hands=((-1.05, 3.4), (1.05, 3.4)))
def s_oneegg(c, t, u, d):
    """About this big?"""
    SUNNY[0] = 1.0; k = out_back(clamp(u / .18), 1.7)
    with Cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 860): skyset(c, t); hill22(c, 540, 2300, 1900, 1120, t, 1.0, snowy=.2, steam=0, cap=0, hint=0, ground=None, sunline=.5); bust(c, 540, 830, 184, t, hands=((-.62, 1.72), (.62, 1.72)), bends=(1, -1), mood='calm', look=(0, .9), halo=False); egg22(c, 540, 1206, 108 * k, 0, 1.0, shadow=False) if k > .05 else None
    vignette(c, .16)
def s_big(c, t, u, d):
    """About this big."""
    k = out_cubic(clamp(u / .5))
    with Cam(c, lerp(1.45, 1.0, k) * (1 + .03 * ease(u / d)), 420, 1130): cellar22(c, t); egg22(c, 860, 1300, 2060, t, 1.0, crack=0, lid='off', rim=0.0); pamsmall22(c, 196, 1300, 400, t, hands=((-.17, .20), (.30, -.10)), lit=1.0, look=(.9, -.5)); rrect_(c, 296, 1022, 60, 60, 12, rgb('FFD24A'), 9); line(c, [(350, 1050), (900, 1010)], 20, INK); line(c, [(350, 1050), (900, 1010)], 10, rgb('FFD24A'))
    vignette(c, .34)
def cellar22(c, t, lit=.92):
    """The same basement with the light on. It is allowed now."""
    darkroom22(c, t, lit, None, False); wash(c, rgb('FFC46A'), .16); line(c, [(250, 270), (250, 420)], 9, INK); glow(c, 250, 452, 620, rgb('FFE7A8'), .85); c.new_path(); c.arc(250, 452, 34, 0, 2 * math.pi); fill_stroke(c, SUN_L, 10); boxes22(c, 790, 1420, 250, lit)
def s_left(c, t, u, d): pamset(c, t, u, d, 1.12, 1.24, talk=talk_amt(p4, t), look=(0, -.8), lids=.42, brow=.4)
def s_running(c, t, u, d):
    """Wide open, all night."""
    a = on(n3, 4); k = u > a - .05; op = 1.0 + .06 * sm(t, 3)
    with Cam(c, lerp(1.0, 1.08, ease(u / d)), 540, 900): bstreet22(c, 'dawn', 0, -500); lgrad(c, 0, 1100, 0, 1700, ((0, 'FFF4EC', 1), (1, 'D9BEDC', 1))); c.rectangle(-60, 1120, W + 120, 1000); c.fill(); home22(c, 540, 1160, 980, t, .97, 'dawn', op, sill=0); path(c, ('M', 300, 1196), ('C', 350, 1130, 420, 1108, 470, 1084), ('C', 510, 1040, 580, 1034, 622, 1072), ('C', 680, 1104, 740, 1128, 790, 1196), 'Z'); fill_stroke(c, rgb('FFFFFF'), 13); [(oval(c, 480 + 100 * (i % 2) - 12 * i, 1236 + 66 * i, 30 + 7 * i, 15 + 4 * i, .15), fillc(c, 'B79CCB', .75)) for i in range(5)]
    vignette(c, .16)
def s_notdoor(c, t, u, d): pamset(c, t, u, d, 1.30, 1.42, talk=talk_amt(end, t), look=(.5 * sm(u, 7), -.5), lids=.36, brow=.7, tilt=.05 * sm(u, 7))
def s_rim(c, t, u, d):
    """Oh."""
    k = out_cubic(clamp(u / .55))
    with Cam(c, lerp(1.0, 1.10, ease(u / d)), 540, 760, 0, lerp(-330, 0, k)): cellar22(c, t); egg22(c, 540, 2260, 2050, t, 1.0, lid='off', rim=1.0, light_in=.35)
    vignette(c, .36)
def s_match(c, t, u, d):
    """The same teeth, all the way round."""
    SUNNY[0] = 1.0; k = ease(ramp(u, .10, .50))
    with Cam(c, lerp(1.0, 1.10, ease(u / d)), 540, lerp(1120, 900, k)): skyset(c, t); hill22(c, 540, 2080, 1900, 880, t, 1.0, snowy=.0, steam=0, cap=0, hint=0, ground=None, sunline=.5); shellcap22(c, 540, 1218, 760, 1.0); sit(c, 540, 942, 470, t, cross=True, mood='calm' if u < .42 else 'shock', look=(0, 1.2) if u < .60 else (0, .2))
    vignette(c, .20)
def s_eyes(c, t, u, d):
    """Good morning."""
    SUNNY[0] = 1.0; e1, e2 = out_cubic(ramp(u, .30, .52)), out_cubic(ramp(u, .38, .60)); e = (e1 + e2) / 2; up = ease(ramp(u, .95, 1.25)); rise = ease(ramp(u, 1.0, d + .3)); w, h = 1000, 770 + 70 * rise; fall = ramp(u, .22, .9); sh = shake(u, .28, 8, 6, 44)
    with Cam(c, lerp(1.0, 1.07, ease(u / d)), 540, 960, 0, sh):
        bstreet22(c, 'dawn', 0, 60); hill22(c, 540, 1392, w, h, t, 1.0, eye=e, look=(0, lerp(.15, -1.0, up)), snowy=.30 * (1 - fall), steam=1.0 * (1 - .6 * e), cap=190, him=lambda c, x, y: sit(c, x, y + 8 + (-26 * math.sin(math.pi * clamp((u - .3) / .3)) if u > .3 else 0), 190, t, cross=u < .3, hug=0, mood='shock', look=(0, .9)), hint=.5, ground='EFCFDD', sunline=lerp(.24, .62, ease(ramp(u, 0, .5))), face=ease(ramp(u, .40, .70)), smile=ease(ramp(u, 1.05, 1.35)))
        for i in range(12): q = (u - .24 - .02 * i) / .7; (puff(c, 540 + (i - 5.5) * 84, 900 + 520 * q * q + 40 * (i % 3), 26 - 8 * q, (1, 1, 1), .9 * (1 - q)) if 0 < q < 1 else None)
        pamsmall22(c, 150, 1410, 250, t, hands=((-.10, .04), (.13, .05)), lit=1.0, look=(.3, .8)); rrect_(c, 140, 1269, 62, 50, 6, PAPER, 8)
    vignette(c, .16)

SHOTS = [(0, s_switch), (hook.at(6) - .08, s_dont), (call.t0 - .06, s_time), (call.at(2) - .06, s_foot), (call.at(12) - .06, s_hand), (gas.t0 - .06, s_leak), (gas.at(6) - .06, s_clear), (gas.at(13) - .06, s_bottle), (gas.at(18) - .10, s_notice), (spark.t0 - .06, s_spark), (spark.at(8) - .08, s_three), (title.t0 - .06, s_title),
         (go.t0 - .06, s_up), (go.at(5) - .06, s_kitchen), (go.at(11) - .06, s_out), (far.t0 - .06, s_far), (hill.t0 - .06, s_cold), (hill.at(4) - .06, s_hill), (hill.at(10) - .06, s_warm), (hill.at(15) - .10, s_seat),
         (pam.t0 - .06, s_van), (pam.at(5) - .06, s_machine), (pam.at(15) - .06, s_nobody), (h1 - .08, s_one), (h2 - .12, s_two), (h3 - .12, s_grow),
         (sun.t0 - .06, s_sunup), (sun.at(5) - .06, s_first), (sun.at(11) - .12, s_high), (p1.t0 - .08, s_nogas), (n1.t0 - .06, s_then), (p2.t0 - .08, s_anegg), (n2.t0 - .06, s_oneegg), (p3.t0 - .08, s_big), (p4.t0 - .08, s_left), (n3.t0 - .06, s_running), (end.t0 - .08, s_notdoor), (RIM, s_rim), (SEAT, s_match), (WAKE, s_eyes)]
START = {f.__name__: a for a, f in SHOTS}
STARTS = [a for a, _ in SHOTS] + [TOTAL]
DAY = {'s_sunup', 's_first', 's_high', 's_nogas', 's_then', 's_anegg', 's_oneegg', 's_big', 's_left', 's_running', 's_notdoor', 's_rim', 's_match', 's_eyes'}

def draw(c, t):
    c.set_source_rgb(*rgb('0B0E2A')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; nm = f.__name__; _now[0] = nm; SUNNY[0] = 0.0
    c.save(); f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i]); c.restore(); SUNNY[0] = 0.0
    if nm != 's_title': night_clock(c, CLOCK(t), M0, M1, pulse=.5 + .5 * math.sin(t * 5) if nm in DAY else 0)
    draw_caption(c, CH, t, CAP_Y)

if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2))
    m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet':
        P = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P * 10:P * 10 + 10], f'out/ep22_s{P}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
