"""Episode 32. A true story: a mountain falls into Tracy Arm, Alaska, the water runs up 1,578 feet, and 34 miles away three kayakers sleep in a tent that stands in the woods and not on the beach. We know it nine hours before he does. Everything that is not there yet, or was never there, is a dashed line: the wave in the first picture, the light and the root at the end. Facts: facts_ep32.md
python3 ep32.py sheet 0.. | at out.jpg 1.2 3 | big out.jpg 1.2 | render out.mp4 a b | shots"""
import sys
from assets_fjord import *
from assets_ice import splash
from assets_tide import boot29, foot29, him29, walk29
from assets_tent import bagman30, mug30, torso30, lamp30
from assets_poles import stamp26, folk26, face26
from follow import night_tag, follow_button

NIGHT = 32
PLAN = [('hook', .10, .12), ('true', .05, .22), ('title', .10, .35), ('spot', .05, 1.30), ('root', .05, .35), ('light', .10, .50), ('sun', .15, .80), ('fall', .10, 1.70), ('miles', .05, .50), ('roar', .10, .25), ('water', .15, .60), ('made', .10, .50), ('stay', .05, .18), ('radio', .05, .25), ('end', .58, .32), ('love', .10, 1.10)]
L, TOTAL = timeline('ep32', PLAN); TOTAL = round(TOTAL * 30) / 30; CH = caption_chunks(L); hook, true, title, spot, root, light, sun, fall, miles, roar, water, made, stay, radio, end, love = [L[k] for k, _, _ in PLAN]
SAY['soft'] = SUN; CH = [ch for ch in CH if ch['key'] != 'title']; CH = recut(CH, {'made': {11: 12}})
def cut_(key, at): ch = [q for q in CH if q['key'] == key][-1]; ch['t1'] = min(ch['t1'], at)
[cut_(k, a) for k, a in (('true', title.t0 - .10), ('spot', spot.t1 + .14), ('fall', fall.t1 + .05), ('light', light.t1 + .25), ('hook', true.t0 - .06))]
M0, M1 = 1226, 1746      # 8:26 PM, nine hours before; 5:06 AM: Harbor Island on August 9 and 10, 2025
CLOCK = clock([(0, 1226), (hook.t1, 1228), (true.t1, 1231), (title.t1, 1236), (spot.t0 - .07, 1240), (spot.t1, 1250), (root.t0, 1252), (root.t1, 1256), (light.t0 - .10, 1257), (light.t0 - .08, 1440), (light.t1, 1444), (light.t1 + .30, 1445), (sun.t0 - .11, 1450), (sun.t0 - .10, 1746), (sun.t1 + .2, 1746.6), (fall.t0 - .11, 1747), (fall.t0 - .10, 1766), (miles.t0 - .06, 1766.4), (miles.t1 + .40, 1784.6), (roar.t0 - .10, 1785), (water.t1, 1787), (made.t1, 1789), (stay.t0 - .08, 1790), (stay.t0 - .06, 1800), (stay.t1, 1812), (radio.t0, 1826), (radio.at(13), 1846), (radio.at(13) + .02, 1910), (end.t0 - .56, 1916), (end.t0 - .54, 2066), (TOTAL, 2075)])
START = {}; _now = ['']
def on(l, i): return l.at(i) - START[_now[0]]
def here(x): return x - START[_now[0]]
def lm(t, a, b, k=1.0): return k * math.exp(-(t - a) * b) if t > a else 0
def quake(u, a=9, f=61): return a * math.sin(u * f), a * .7 * math.sin(u * f * .83 + 1)
EARLY = [False]      # the sun has not come up yet: his face is a moon
FR1, FR2 = 27, 21     # his two friends (face26 seeds)

# ---------------- small helpers of this night ----------------
def letter32(c, ch, x, y, r, col, k=1.0):
    if k > .03: c.save(); c.translate(x, y); c.scale(k, k); c.new_path(); c.arc(0, 0, r, 0, 7); fill_stroke(c, col, r * .17); text(c, ch, 0, r * .42, r * 1.24, PAPER); c.restore()
TS = [(-.56, .0), (-.50, -.10), (-.44, -.28), (-.30, -.42), (-.12, -.49), (.06, -.50), (.20, -.46), (.32, -.36), (.42, -.24), (.47, -.10), (.50, .0)]
def tentghost(c, x, y, s, t, a=1.0, fill=.16, drop=0.0, col=PAPER): c.save(); c.translate(x, y); c.rotate(drop * .25); ghost32(c, [(p[0] * s, p[1] * s * (1 - .5 * drop)) for p in TS], t, 8, col, a * (1 - drop), (22, 15), fill, True, 50); [ghost32(c, [(q * s, 0), ((q + .02) * s, -.24 * s), ((q - .02) * s, -h * s)], t, 5, col, .7 * a * (1 - drop), (14, 11)) for q, h in ((-.26, .44), (.14, .48))]; c.restore()
def count32(c, u, d, x=540, y=560):
    if u < 0 or u >= d: return
    v = u / d; n = max(1, 3 - int(v * 3)); fr = (v * 3) % 1
    with Cam(c, 1 + .18 * (1 - ease(fr * 2.5)), x, y): c.new_path(); c.arc(x, y, 84, 0, 7); fill_stroke(c, INK, 6, PAPER); c.set_line_width(15); c.set_source_rgb(*SUN); c.new_path(); c.arc(x, y, 70, -math.pi / 2, -math.pi / 2 + 2 * math.pi * max(.001, 1 - v)); c.stroke(); text(c, str(n), x, y + 34, 98, PAPER)
def onroot(c, t, P, mood='cross', blink=0.0, look=(0, 0), talk=0.0, wrig=0.0, up=1.0, y=1120, hx=214):
    """Him in his bag, across the root."""
    r = 112; w = wrig * 8 * math.sin(t * 13); X = [(x + w, floor32(x, y, up) - 106 + wrig * 5 * math.sin(t * 13 + x * .01)) for x in range(306, 1130, 48)]; rr(c, 60, y - 60, 250, 74, 34); fill_stroke(c, mt('F4EFE6', P['lit']), 12, mink(P['lit'])); lying32(c, X, t, r, BAG32[0], P['lit']); c.save(); c.translate(hx + w, y - 112 + 4 * math.sin(t * 2.2)); c.rotate(-1.33 + wrig * .06 * math.sin(t * 13)); head(c, 0, 0, r, mood=mood, halo=False, blink=blink, look=look, talk=talk); c.restore(); return X
def friends(c, t, y, s, P, kind='stand', mood='worry', x=(0, 0), **k):
    [folk26(c, x[i], y[i], s * (1.0, 1.06)[i], (FR1, FR2)[i], shirt=('E8674F', '5DAF7A')[i], lit=P['lit'], mood=mood, **k) for i in (0, 1)]
def bagheap(c, x, y, w, h, col, lit): c.save(); path(c, ('M', x - w, y + h), ('C', x - w, y - h * .6, x - w * .5, y - h, x, y - h), ('C', x + w * .5, y - h, x + w, y - h * .6, x + w, y + h), 'Z'); fill_stroke(c, mt(col, lit), 15, mink(lit)); [line(c, [(x - w * .7 + w * .47 * i, y - h * (.5 + .4 * math.sin((i + .5) * .8))), (x - w * .78 + w * .52 * i, y + h)], 8, mix(mt(col, lit), INK, .32), .8) for i in range(4)]; c.restore()
def cam(c, z, x, y, dx=0, dy=0, rot=0): return Cam(c, z, x, y, dx, dy, rot)

# ---------------- nine hours before ----------------
GW = (84, 1192, 910, 840)
def s_future(c, t, u, d):
    """The first picture: a very large wave that is not there yet, behind a very small tent."""
    q1, q2 = on(hook, 4) - .05, on(hook, 6) - .05; k = 1 - .16 * ease(ramp(u, q1 - .1, q1 + .25)) + .16 * out_back(ramp(u, q2, q2 + .5), 1.8); f = ramp(u, q1, q2 + .15)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 1100):
        P = fjord32(c, t, tod='eve'); x, y, w, h = GW; h *= k; Q = curl32(x, y, w, h); ghost32(c, Q, t, 15, fill=.15); [ghost32(c, q, t, 8, a=.60) for q in inner32(w, h, x, y)]
        if u > q1 - .05: c.save(); c.translate(-230 * f * f, 470 * f * f); c.translate(960, 330); c.rotate(-.5 * f * f); c.translate(-960, -330); ghost32(c, SLAB, t, 9, SUN, 1 - ramp(f, .8, 1), (20, 14), .14, True); c.restore()
        isle32(c, 540, 1206, 640, P, t, 1.0); ya = ease(ramp(u, .3, .8)) * (1 - ease(ramp(u, 2.2, 2.7))); him29(c, 402, 1196, 124, t, 'old', hands=((-.15 - .06 * ya, .19 - .52 * ya), (.15 + .06 * ya, .19 - .56 * ya)), mood='tired', talk=.9 * ya, facing=1, lit=P['lit'])
    vignette(c, .34)
def s_empire(c, t, u, d):
    """The line that the water will reach, and the tallest thing he can think of."""
    q = on(hook, 15) - .10; k = ease(ramp(u, .10, q - .02)); kt = out_back(ramp(u, q, q + .34), 1.3); v = 1578 * k; pu = 1 + .10 * lm(u, q + .55, 9)
    with cam(c, lerp(1.10, 1.16, ease(u / d)), 470, 800):
        P = fjord32(c, t, tod='eve'); h = max(8, 585 * k); Q = curl32(-150, 1004, 800, h); ghost32(c, Q, t, 13, fill=.12); ([ghost32(c, z, t, 7, a=.55) for z in inner32(800, h, -150, 1004)] if k > .3 else None); (tower32(c, 800, 1004, 525, t, 1, SUN, True, max(.02, kt)) if u > q else None); (text(c, '1,454 FT', 800, 1066, 46, SUN, stroke=9) if kt > .8 else None)
    feet32(c, v, 330, 700, 150 * pu, PAPER if k < 1 else SUN); vignette(c, .36)
def inside_front(c, t, P, lit_, him, sweep=None):
    """The three of them from the front."""
    wall32(c, t, P, 1180, lit_, (772, 560), sweep); c.rectangle(-300, 1180, W + 600, H); fillc(c, mix(mt('5A3A48', P['lit']), INK, .5)); L2 = clamp(P['lit'] * (.45 + .6 * lit_)); him(L2)
    for x, sd, sg, col in ((150, FR1, 1, 1), (936, FR2, -1, 2)): bagheap(c, x - sg * 20, 1330, 262, 190, BAG32[col], L2); rr(c, x - 130, 1150, 260, 70, 32); fill_stroke(c, mt('F4EFE6', L2), 12, mink(L2)); snorer32(c, x, 1112, 84, t, sd, L2, sg, sd)
def s_bed(c, t, u, d):
    """Good night. Click."""
    q = on(hook, 22) + .22; lit_ = 1.0 if u < q else 0.0; P = TOD32['eve'] if lit_ else TOD32['night']; a = ease(ramp(u, q - .42, q - .02))
    with cam(c, lerp(1.04, 1.10, ease(u / d)), 540, 860):
        inside_front(c, t, P, lit_, lambda L2: bagman30(c, 500, 880, 150, t, hands=((-.80, 1.95), (lerp(.80, 1.62, a), lerp(1.95, -.62, a))), bends=(1, 1), k=L2, mood='happy' if u > .2 else 'tired', look=(0, -.6 * a))); lamp30(c, 772, 600 + 10 * lm(u, q, 9) * math.sin(u * 30), 130, t, lit_, 700)
    vignette(c, .34)
def s_true(c, t, u, d):
    """Where it was, and when."""
    q1, q2 = on(true, 3) - .04, on(true, 6) - .02; k = out_back(ramp(u, 0, .2), 1.2)
    with cam(c, lerp(1.0, 1.05, ease(u / d)) * lerp(.96, 1, k), 540, 860): chart32(c, t, cross=ramp(u, .02, .24), pin=ramp(u, .55, .8), dash=ramp(u, .2, .75), date=1.0 if u > q2 else 0.0); stamp26(c, 286, 846, u - q1 - .02, .58)
    vignette(c, .20, (.20, .12, .04))
def stones32(c, u, T_, n=5, seed=3, P=None):
    """A few pebbles that come off the wall."""
    R = random.Random(seed)
    for i in range(n):
        v = u - T_ - .07 * i
        if v < 0: continue
        x0, y0 = 850 + R.uniform(-40, 60), 520 + R.uniform(-30, 30); x, y = x0 - 130 * v, y0 + 60 * v + 900 * v * v; r = R.uniform(8, 17)
        if y < 912: oval(c, x, y, r, r * .8, v * 6); fill_stroke(c, mt('8A90A8', (P or TOD32['eve'])['lit']), 5)
        else: w = v - (math.sqrt(60 * 60 + 4 * 900 * (912 - y0)) - 60) / 1800; X = x0 - 130 * (v - w); ((c.save(), c.translate(X, 916), c.scale(1, .3), c.new_path(), c.arc(0, 0, 14 + 90 * w, 0, 7), c.restore(), c.set_source_rgba(1, 1, 1, .8 * (1 - w / .8)), c.set_line_width(6), c.stroke()), [(c.new_path(), c.arc(X + 60 * j * w, 912 - 130 * w + 300 * w * w - 6 * abs(j), 6, 0, 7), fillc(c, (1, 1, 1), .9 * (1 - w / .8))) for j in (-1, 0, 1)]) if w < .8 else None
def s_nobody(c, t, u, d):
    """The only one who could have seen it."""
    q = .42; lk = 0 if u < 1.0 else ease(ramp(u, 1.0, 1.16)) * (1 - ease(ramp(u, 1.70, 1.86)))
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 470, 1080): P = fjord32(c, t, tod='eve'); stones32(c, u, q, P=P); b = floe32(c, 440, 1130, 640, P, t); seal32(c, 440, 1114 + b, 560, t, lk, P['lit'], lk, 1 if 1.9 < u < 2.02 or .1 < u < .2 else 0)
    vignette(c, .34)
def s_title(c, t, u, d):
    k = 1.0 if u < .34 else 0.0
    with cam(c, lerp(1.0, 1.05, u / d), 540, 1100): P = fjord32(c, t, tod='eve', tod2='night', k=.85 if k else 1.0); x, y, w, h = GW; ghost32(c, curl32(x, y, w, h * .96), t, 10, a=.34, fill=.05); isle32(c, 540, 1206, 640, P, t, k)
    rain32(c, t, .8); wash(c, (.02, .03, .12), .30); (title_words(c, u - .04, 670) if u > .04 else None); vignette(c, .42)
# ---------------- where is the tent? ----------------
A_, B_ = (346, 1160), (896, 862)
def s_twotents(c, t, u, d):
    q = on(spot, 3) - .05; k1, k2 = out_back(ramp(u, q, q + .24), 1.8), out_back(ramp(u, q + .14, q + .38), 1.8)
    with cam(c, lerp(1.0, 1.04, ease(u / d)), 600, 1000):
        camp32(c, t, tod='eve', tod2='night', k=.25, tent=0); [(tentghost(c, x, y, 280 * k, t), text(c, '?', x, y - 190 * k, 120 * k, SUN, stroke=15 * k)) for (x, y), k in ((A_, k1), (B_, k2)) if k > .03]
    vignette(c, .34)
def s_beach(c, t, u, d):
    """Way A: soft and flat, right next to the boats."""
    q = on(spot, 13) - .04; k = out_back(ramp(u, .06, .28), 1.8); f = ramp(u, q, q + .3)
    with cam(c, lerp(1.86, 1.98, ease(u / d)), 330, 1130, dx=190, dy=-190):
        camp32(c, t, tod='eve', tod2='night', k=.25, tent=0); P = pal32('eve', 'night', .25); (tent32(c, A_[0] - 6, A_[1], 292, P, t, .5, a=1) if k > .1 else None)
        [line(c, [(A_[0] - 150 + 74 * i, A_[1] - 170 - 30 * math.sin(math.pi * clamp(f * 1.4 - .1 * i)) + 0), (A_[0] - 146 + 74 * i, A_[1] - 172 - 30 * math.sin(math.pi * clamp(f * 1.4 - .1 * i)))], 1, PAPER, 0) for i in range(4)]
    letter32(c, 'A', 226, 560, 92, EMBER, k); vignette(c, .34)
def s_roots(c, t, u, d):
    """Way B: up in the woods, on the roots."""
    q = on(spot, 21) - .04; k = out_back(ramp(u, .06, .28), 1.8); jig = 6 * math.sin(max(0, u - q) * 30) * math.exp(-max(0, u - q) * 4)
    with cam(c, lerp(1.62, 1.74, ease(u / d)), 860, 880, dx=-300, dy=40):
        P = pal32('eve', 'night', .25); camp32(c, t, tod='eve', tod2='night', k=.25, tent=0); (tent32(c, B_[0], B_[1] - 2 - abs(jig), 292, P, t, .5) if k > .1 else None)
        for i, (x, w) in enumerate(((786, 46), (894, 52), (1004, 46))): g = out_back(ramp(u, q + .06 * i, q + .20 + .06 * i), 2.4); (path(c, ('M', x - w, gy32(x) + 34), ('C', x - w * .8, gy32(x) - 34 * g, x + w * .8, gy32(x) - 34 * g, x + w, gy32(x) + 34)), c.set_line_cap(cairo.LINE_CAP_ROUND), c.set_source_rgb(*mink(P['lit'])), c.set_line_width(30), c.stroke_preserve(), c.set_source_rgb(*mt('B07C5C', P['lit'])), c.set_line_width(17), c.stroke()) if g > .05 else None
    letter32(c, 'B', 226, 560, 92, TEAL, k); vignette(c, .34)
def s_timer(c, t, u, d):
    with cam(c, lerp(1.0, 1.03, u / d), 600, 1000):
        camp32(c, t, tod='eve', tod2='night', k=.3, tent=0); [(tentghost(c, x, y, 280, t), letter32(c, ch, x - 4, y - 74, 58, col)) for (x, y), ch, col in ((A_, 'A', EMBER), (B_, 'B', TEAL))]
    count32(c, u, d - .02); vignette(c, .34)
def s_woods(c, t, u, d):
    k = out_back(ramp(u, .03, .25), 2.0)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 700, 960):
        camp32(c, t, tod='eve', tod2='night', k=.4, tent=max(.03, k), glow_=.9); tentghost(c, *A_, 280, t, 1, .10, ease(ramp(u, .05, .5))); cross_(c, A_[0], A_[1] - 80, 74, u - .10); letter32(c, 'B', B_[0] - 4, B_[1] - 214, 58, TEAL, k)
    vignette(c, .34)
def s_rootback(c, t, u, d):
    """The root. It comes up in the middle of his back."""
    q = on(root, 8) - .05; w = clamp(1 - abs(u - .9) / .5) + (ramp(u, q, q + .1) * .7); P = pal32('eve', 'night', .45); a = ease(ramp(u, q + .1, q + .25))
    with cam(c, lerp(1.0, 1.09, ease(u / d)), 520, 1000):
        wall32(c, t, P, 1120, .55, (250, 470)); lamp30(c, 250, 560, 104, t, .9, 700); rootcut32(c, t, P, 1); onroot(c, t, P, 'cross' if u > .5 else 'tired', wrig=w * .8, look=(-.3, .5))
        if u > q: hit = [lm(u, z, 16) for z in (q + .16, q + .42, q + .68)]; h = max(hit); X, Y = 432, 1076 + 24 * h; sleeve(c, (352, 978), (X, Y), 96, -1)
    vignette(c, .36)
# ---------------- the light ----------------
def s_comes(c, t, u, d):
    """Midnight. It comes along the beach."""
    x = lerp(70, 420, u / d); y = gy32(x) + 2
    def him(c, P): carrier(c, x, y, 205, t, 1.0, 1); [glow(c, x + 60 * j, y + 26, 90, SUN, .16) for j in (-1, 0, 1)]
    with cam(c, lerp(1.06, 1.16, ease(u / d)), 430, 1080, dx=40, dy=-20): camp32(c, t, tod='night', spot_=him)
    vignette(c, .40)
TIP = (518, 838)
def s_ties(c, t, u, d):
    """The nearest he has been: right under the tent."""
    q = on(light, 12) - .02; r = ease(ramp(u, .05, .30)) * (1 - ease(ramp(u, q + .30, q + .55))); k = out_back(ramp(u, q, q + .22), 2)
    def him(c, P):
        carrier(c, 452, gy32(452) + 4, 288, t, 0, -1, reach=(lerp(500, TIP[0] - 4, r), lerp(985, TIP[1] + 8, r)))
        if k > .03: glow(c, *TIP, 90, RIB, .5 * lm(u, q, 3)); bow(c, TIP[0], TIP[1], 60 * k, t, .5, 1.0)
    with cam(c, lerp(1.70, 1.84, ease(u / d)), 640, 940, dx=-20, dy=-20): camp32(c, t, tod='night', spot_=him)
    vignette(c, .40)
def s_inside(c, t, u, d):
    """The same moment from the inside. He sleeps."""
    v = u / d; q = on(light, 17) - .02; x = lerp(620, 520, ease(ramp(u, 0, q))) - 1500 * ease(ramp(u, q, d + .5)); k = 1 - .5 * ramp(u, q + .2, d); P = TOD32['night']
    with cam(c, lerp(1.06, 1.0, ease(v)), 540, 980): wall32(c, t, P, 1120, 0, sweep=(x, 660, k), shadow=k); rootcut32(c, t, P, 1); onroot(c, t, P, 'calm', 1.0, talk=.35 + .3 * math.sin(t * 2.6)); zz32(c, 300, 900, t, 1.1, 1)
    vignette(c, .40)
# ---------------- he has made it ----------------
def s_sunrise(c, t, u, d):
    """The sun comes up behind the rain, and the clock is at its end."""
    EARLY[0] = False; k = ease(ramp(u, .1, 1.0)); q = on(sun, 2)
    with cam(c, lerp(1.06, 1.0, ease(u / d)), 540, 1000):
        P = pal32('night', 'grey', k); putsky32(c, 'night', HZ32, 'grey', k); fjord32(c, t, P, 'night', 'grey', k); 
        c.save(); c.rectangle(-300, -300, W + 600, 1200); c.clip(); rays(c, 560, 700 - 60 * k, t, .13 * k, 16); soft(c, 560, 700, 520, 330, rgb('FFE6A8'), .75 * k); c.restore()
        [line(c, [(560 - w, 912 + 34 * i), (560 + w, 912 + 34 * i)], 11, rgb('FFF0C4'), .60 * k * (.6 + .4 * math.sin(t * 2 + i))) for i, w in enumerate((60, 86, 70, 104, 80, 120, 90))]
        isle32(c, 540, 1206, 640, P, t, 0)
        for i in range(6): v = ramp(u, .4, 2.6); x, y = 180 + 60 * i + 420 * v, 640 - 26 * (i % 3) - 90 * v; f = 13 * math.sin(t * 9 + i); line(c, [(x - 24, y - f), (x, y), (x + 24, y - f)], 7, INK, .75 * k)
    zz32(c, 560, 980, t, .8, 1); rain32(c, t, .35 * (1 - .5 * k)); vignette(c, .26)
def s_526(c, t, u, d):
    """The same place, the same seal, twenty minutes later. Everybody sleeps."""
    with cam(c, lerp(1.08, 1.12, ease(u / d)), 470, 1080):
        P = fjord32(c, t, tod='grey', hide=True); slab32(c, P, 0); R = random.Random(5); k = ramp(u, .35, d)
        [line(c, Q[:max(2, int(len(Q) * clamp(k * 1.6)))], 7, INK) for Q in ([(984, 190), (960, 250), (990, 330), (950, 400), (975, 470)], [(838, 390), (890, 420), (930, 470), (1000, 480), (1060, 430)])] if k > 0 else None
        [puff(c, 860 + 40 * i, 480 - 26 * i - 40 * k, 20 + 46 * k, col_('D8CCD0'), .55 * k * (1 - .3 * k)) for i in range(5)]; stones32(c, u, .30, 6, 9, P); b = floe32(c, 440, 1130, 640, P, t); seal32(c, 440, 1114 + b, 560, t, 0, P['lit'], 0, 1); zz32(c, 230, 860, t, .9, 1, .3)
    rain32(c, t, .5); vignette(c, .30)
def s_falls(c, t, u, d):
    """The mountain falls."""
    q = on(fall, 2) - .04; HITS = here(fall.t1) + .03; k = ramp(u, q, HITS + .20); dx, dy = quake(u, 14 * ramp(u, q, q + .2))
    with cam(c, lerp(1.10, 1.02, ease(u / d)), 640, 900, dx=dx, dy=dy):
        P = fjord32(c, t, tod='grey', hide=True); R = random.Random(8)
        for i in range(22): v = clamp((u - q - .02 * i) / 1.1); (puff(c, 900 + R.uniform(-120, 150) - 200 * v, 480 + R.uniform(-160, 60) + 420 * v, 50 + 130 * v, mix(col_('D8CCD0'), col_(P['rock'][0]), R.random() * .6), .72 * (1 - v) ** .6 * min(1, v * 9))) if v > 0 else None
        slab32(c, P, k)
        for i in range(16): v = u - q - .03 * i; x, y = 880 + R.uniform(-90, 160) - 190 * v, 420 + R.uniform(-140, 90) + 240 * v + 760 * v * v; s = R.uniform(16, 46); (poly(c, [(x - s, y), (x - s * .2, y - s * .8), (x + s, y - s * .2), (x + s * .4, y + s * .7)]), fill_stroke(c, mix(col_(P['rock'][0]), col_(P['rock'][1]), R.random()), 7, mink(P['lit']))) if v > 0 and y < 950 else None
        sea32(c, t, P); (burst32(c, 740, 940, u - HITS, 1.0, P) if u > HITS else None); b = floe32(c, 350, 1140, 520, P, t); seal32(c, 350, 1126 + b, 450, t, 1 if u > q else 0, P['lit'], 1 if u > q else 0, 0 if u > q - .1 else 1)
    rain32(c, t, .4); vignette(c, .32)
def burst32(c, x, y, u, s, P):
    """Spray where the mountain goes in."""
    R = random.Random(12); ink = mink(P['lit']); Q = []
    for i in range(44): v = u * R.uniform(.75, 1.15); a = R.uniform(-1, 1); X = x + a * (90 + 420 * v) * s; Y = y - max(0, (1180 * v - 1050 * v * v)) * (1 - .55 * abs(a)) * R.uniform(.35, 1) * s; Q.append((X, Y, R.uniform(26, 74) * s * (.6 + .5 * min(1, v * 2))))
    for e, col in ((9, ink), (0, (1, 1, 1))): [(c.new_path(), c.arc(X, Y, r + e, 0, 7), fillc(c, mix(col, col_(P['sea'][0]), .0 if e else .10 * (i % 3)))) for i, (X, Y, r) in enumerate(Q) if Y < y + 30]
def s_runup(c, t, u, d):
    """And the wave from the first picture is there."""
    k = clamp(out_cubic(u / 1.12)); dx, dy = quake(u, 16 * math.exp(-u * 1.3)); pu = 1 + .14 * lm(u, 1.10, 8)
    with cam(c, lerp(1.10, 1.14, ease(u / d)), 470, 800, dx=dx, dy=dy):
        P = fjord32(c, t, tod='grey', hide=True); burst32(c, 800, 960, u + .30, 1.0, P); runup32(c, t, k, P); tower32(c, 800, 1004, 525, t, .95); ghost32(c, [(-200, 421), (1300, 421)], t, 8, SUN, .9 * ramp(u, .9, 1.1), (30, 22))
        for i in range(5): v = clamp(u / 1.3 - .06 * i); (c.new_path(), c.save(), c.translate(760, 980), c.scale(1, .22), c.arc(0, 0, 1500 * v, 0, 7), c.restore(), c.set_source_rgba(1, 1, 1, .6 * (1 - v)), c.set_line_width(16), c.stroke()) if v > 0 else None
    wash(c, (1, 1, 1), .5 * math.exp(-u * 9)); feet32(c, 1578 * k, 330, 700, 150 * pu, PAPER if k < .995 else SUN); vignette(c, .32)
# ---------------- thirty-four miles ----------------
def s_chart(c, t, u, d):
    k = ramp(u, .0, d + 1.0); q = on(miles, 3)
    with cam(c, lerp(1.08, 1.16, ease(u / d)), 560, 860): chart32(c, t, wave=.02 + .90 * k, words=False)
    feet32(c, lerp(34, 34 * (1 - .92 * k / 1.0), 1), 560, 470, 128, EMBER, unit='MILES'); vignette(c, .24, (.20, .12, .04))
def block32(c, x, y, h, t, a=1.0):
    ghost32(c, [(x - h * .22, y), (x - h * .22, y - h), (x + h * .22, y - h), (x + h * .22, y)], t, 9, SUN, a, (22, 15), .12, True, 40); [(rr(c, x - h * .165 + h * .11 * i, y - h * (.955 - .097 * j), h * .065, h * .050, 4), c.set_source_rgba(*SUN, .55 * a), c.fill()) for i in range(4) for j in range(9) if not (j == 8 and i in (1, 2))]
def house32(c, x, y, h, t, a=1.0):
    ghost32(c, [(x - h * .42, y), (x - h * .42, y - h * .64), (x - h * .52, y - h * .62), (x, y - h), (x + h * .52, y - h * .62), (x + h * .42, y - h * .64), (x + h * .42, y)], t, 9, SUN, a, (22, 15), .12, True, 40); [(rr(c, x + h * u, y - h * v, h * .15, h * .15, 6), c.set_source_rgba(*SUN, .55 * a), c.fill()) for u, v in ((-.28, .58), (.13, .58), (.13, .27))]; ghost32(c, [(x - h * .28, y), (x - h * .28, y - h * .27), (x - h * .10, y - h * .27), (x - h * .10, y)], t, 7, SUN, a, (16, 11))
def s_shrink(c, t, u, d):
    """The wave stays as big in the picture, the things beside it grow: so it gets smaller."""
    q1, q2 = on(miles, 11) - .06, on(miles, 13) - .06; HP = 640; v = lerp(1578, 160, ease(ramp(u, 0, q1 - .1))) if u < q1 else lerp(160, 100, out_cubic((u - q1) / .15)) if u < q2 else lerp(60, 20, out_cubic((u - q2) / .18)); P = pal32('grey', None, 0)
    with cam(c, 1.0, 540, 900, dx=3 * math.sin(u * 50), dy=2 * math.sin(u * 43)):
        putsky32(c, 'grey', 900); R = random.Random(3); Q = [(-300, 910)]; [Q.append((x, 900 - (120 if j % 2 else 30) * R.uniform(.5, 1.1))) for j, x in enumerate(range(-300 - int(u * 260) % 200, W + 500, 100))]; poly(c, Q + [(W + 500, 910)]); fillc(c, P['far']); sea32(c, t, P, 900)
        if u < q1 + .05: k = ramp(u, .0, q1); z = 1 + 1.6 * k ** 2; tower32(c, 860 + 420 * k * k, 1180, HP * .92 * z, t, 1 - ramp(u, q1 - .2, q1))
        if q1 <= u < q2 + .05: k = out_back(ramp(u, q1, q1 + .24), 1.4); z = 1 + 1.0 * ramp(u, q1 + .72, q2) ** 2; block32(c, 850 + 320 * ramp(u, q1 + .72, q2) ** 2, 1180, max(4, HP * k * z), t, 1 - ramp(u, q2 - .15, q2))
        if u >= q2: k = out_back(ramp(u, q2, q2 + .24), 1.4); house32(c, 800, 1180, max(4, HP * k), t); (tent32(c, 984, 1184, 178, P, t, 0), zz32(c, 960, 1100, t, .6)) if u > q2 + .3 else None
        bigwave32(c, -250, 1204, 860, HP / .97, P, t); [line(c, [(x, 1200 + 5 * math.sin(x * .03 + t * 9)), (x + 60, 1200 + 5 * math.sin((x + 60) * .03 + t * 9))], 12, (1, 1, 1), .8) for x in range(-60, W + 60, 90)]
    sz = 142 * (1 + .12 * (lm(u, q1, 8) + lm(u, q2, 8))); feet32(c, v, 430, 480, sz, SUN if u > q1 else PAPER); vignette(c, .30)
# ---------------- a train ----------------
def s_wakes(c, t, u, d):
    """5:45. He opens one eye."""
    P = TOD32['grey']; k = ease(ramp(u, .1, .8)); dx, dy = quake(u, 5 * k)
    with cam(c, lerp(1.10, 1.20, ease(u / d)), 380, 960, dx=dx + 60, dy=dy): wall32(c, t, P, 1120, 0); rootcut32(c, t, P, 1); onroot(c, t, P, 'scared' if u > .30 else 'calm', 0 if u > .30 else 1.0, look=(.2, -.9), wrig=.25 * k)
    for i, ch in enumerate('RRROOOAAARR'): x = -60 + 116 * i; s = 88 + 46 * math.sin(math.pi * i / 10) * k; v = clamp(u * 3.4 - i * .16); (text(c, ch, x + 6 * math.sin(t * 61 + i), 600 - 30 * math.sin(i * .6) + 8 * math.sin(t * 53 + i * 2), s * (.7 + .3 * v), PAPER, stroke=15) if v > 0 else None)
    vignette(c, .32)
def s_train(c, t, u, d):
    """What it sounds like."""
    P = TOD32['grey']; k = u / d; x = lerp(-120, 640, ease(k)); dx, dy = quake(u, 6)
    with cam(c, lerp(1.02, 1.08, k), 540, 1000, dx=dx, dy=dy):
        fjord32(c, t, tod='grey', hide=True); [line(c, [(X, 1186 + 7 * math.sin(X * .05 + t * 12)), (X + 40, 1186 + 7 * math.sin((X + 40) * .05 + t * 12))], 26, (1, 1, 1), .95) for X in range(-160, int(x) + 330, 40)]; R = random.Random(4)
        for i in range(70): X = R.uniform(-200, x + 330); r = R.uniform(14, 54) * (.6 + .4 * (X + 200) / (x + 530)); c.new_path(); c.arc(X + 8 * math.sin(t * 12 + i), 1180 - r * .4 - 24 * abs(math.sin(t * 7 + i)), r, 0, 7); c.set_source_rgba(1, 1, 1, .92); c.fill()
        train32(c, x, 1150, 640, t)
    vignette(c, .30)
def s_goup(c, t, u, d):
    """Out of the tent, and up."""
    P = TOD32['grey']; k = u / d; ph = t * 15
    def run(c, P):
        for i, x0 in enumerate((1010, 900, 780)):
            x = x0 + 330 * k; y = gy32(x) + 4; f = walk29(ph + i * 1.3, .15, .10); h = ((-.12 - .10 * math.sin(ph + i), .06), (.16, -.12 - .06 * math.sin(ph + i))); (him29(c, x, y, 210, t, 'bare', feet=f, hands=h, lean=.30, mood='scared', look=(1, -.5), lit=P['lit']) if i == 2 else folk26(c, x, y, 222, (FR1, FR2)[i], feet=f, hands=h, lean=.30, shirt=('E8674F', '5DAF7A')[i], lit=P['lit'], mood='shock', look=(1, 0)))
    with cam(c, lerp(1.18, 1.24, ease(k)), 960, 900, dx=-400, dy=40):
        camp32(c, t, tod='grey', level=1150, rough=.5, run=.5, boats=1, ribbon=1, open_=1, spot_=run)
        for i in range(3): v = (t * 1.8 + i / 3) % 1; X, Y = 1010 + 150 * v, 620 - 150 * v; ghost32(c, [(X - 46, Y + 6), (X, Y - 40), (X + 46, Y + 6)], 0, 15, SUN, math.sin(math.pi * v), (999, 1))
    vignette(c, .30)
# ---------------- the water ----------------
def shore32(y): return next((x for x in range(-300, 1700, 10) if gy32(x) < y), 0)
def logs32(c, t, u, P, y):
    """Three logs that the water carries as far as it goes."""
    e = shore32(y) - 120
    for i in range(3): x = min(e - 60 * i, -160 - 330 * i + 760 * u); drift32(c, x, y + 14 + 11 * math.sin(t * 5 + i * 2), 200, i, .20 * math.sin(t * 3 + i), P['lit'])
def boatsaway(c, t, u, P, y):
    for j, (x, dy, s, ro) in enumerate(((300, 10, 250, .35), (400, -10, 250, -.5), (505, -30, 250, .8))): v = max(0, u - .10 * j); X = x + 60 * math.sin(v * 2.2 + j) - 90 * v * (1 if j == 1 else .4); Y = min(gy32(x) - 4 + dy, y - 6 + 12 * math.sin(t * 5 + j * 2)); kayak32(c, X, Y, s, KC[j], ro * math.sin(v * 3.3 + j) * min(1, v * 2), P['lit'])
def onlookers(c, t, P, x=(1085, 1170, 1010), s=200):
    y = [gy32(q) + 4 for q in x]; sh = .012 * math.sin(t * 31)
    folk26(c, x[1], y[1], s * 1.05, FR2, shirt='5DAF7A', lit=P['lit'], mood='shock', look=(-1, .4), facing=-1, hands=((-.14, .02), (.12, .05 + sh))); folk26(c, x[0], y[0], s, FR1, shirt='E8674F', lit=P['lit'], mood='shock', look=(-1, .4), facing=-1, hands=((-.10, -.02 + sh), (.14, .0))); him29(c, x[2], y[2], s * .96, t, 'bare', facing=-1, hands=((-.12, .02 + sh), (.12, .02)), mood='shock', look=(-1, .5), lit=P['lit'])
def s_gone(c, t, u, d):
    """First the beach, then the boats."""
    k = ease(u / d); y = lerp(1160, 1046, k); dx, dy = quake(u, 4)
    with cam(c, lerp(1.22, 1.14, k), 420, 1080, dx=30 + dx, dy=-30 + dy): camp32(c, t, tod='grey', level=y, rough=.85, run=1, boats=0, ribbon=1, open_=1, spot_=lambda c, P: boatsaway(c, t, u, P, y), front=lambda c, P: logs32(c, t, u, P, y))
    vignette(c, .30)
def s_trees(c, t, u, d):
    """Up between the roots."""
    k = ease(u / d); y = lerp(1046, 898, k); dx, dy = quake(u, 4)
    with cam(c, lerp(1.24, 1.34, k), 760, 930, dx=-130 + dx, dy=20 + dy): camp32(c, t, tod='grey', level=y, rough=.75, run=1, boats=0, ribbon=1, open_=1, spot_=lambda c, P: onlookers(c, t, P), front=lambda c, P: logs32(c, t, u, P, y) or kayak32(c, 420 + 60 * math.sin(u * 3), y + 4 + 14 * math.sin(t * 4), 240, KC[2], .5 * math.sin(u * 4), P['lit']))
    vignette(c, .30)
def s_stops(c, t, u, d):
    """It comes to the ribbon, and there it stays."""
    q = on(water, 17) - .06; k = ramp(u, 0, q); y = lerp(898, STOP, out_cubic(k)) + (3.0 * math.sin((u - q) * 6) * math.exp(-(u - q) * 2.4) if u > q else 0); r = .55 * (1 - ease(k)) + .06
    with cam(c, lerp(1.62, 1.80, ease(u / d)), 660, 880, dx=-60, dy=40): camp32(c, t * (1 if u < q else 1), tod='grey', level=y, rough=r, run=.5 * (1 - k), boats=0, ribbon=1, open_=1, wind=.12, rain=.3 * (1 - k))
    vignette(c, .32)
def doorstep(c, t, P, gap=1.0, water_=1.0, tide=0.0, boots=True, weed=1.0, star=False):
    """Very close: the last of the water, seaweed, his boots, the door of the tent."""
    ink = mink(P['lit']); G = lambda x: 1101 - (.16 if x > 420 else .34) * (x - 420) + 7 * math.sin(x * .021) - 7 * math.sin(420 * .021); putsky32(c, 'grey' if P is TOD32['grey'] else 'clear', 820); grove32(c, -200, W + 200, 1010, 520, 880, P, 9, 9, .35); c.rectangle(-300, 940, W + 600, 400); lgrad(c, 0, 900, 0, 1200, ((0, mix(col_(P['tree'][1]), col_(P['near']), .3)), (1, P['tree'][1]))); c.fill()
    C = mt(CT, P['lit']); path(c, ('M', 700, G(700) + 6), ('C', 760, 960, 900, 560, 1240, 380), ('L', 1400, 300), ('L', 1400, 1300), ('L', 700, 1300), 'Z'); lgrad(c, 700, 0, 1240, 0, ((0, C), (1, mix(C, INK, .25)))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(20); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); path(c, ('M', 726, G(726)), ('C', 790, 940, 900, 640, 1130, 480), ('C', 960, 720, 900, 900, 890, G(890)), 'Z'); fill_stroke(c, mix(rgb('2A2348'), INK, .3), 13, ink); c.save(); c.set_dash([16, 12]); line(c, [(1118, 500), (980, 720), (912, 880), (896, G(896) - 10)], 8, PAPER, .8); c.set_dash([]); c.restore(); line(c, [(716, G(716) - 8), (560, G(560) + 4)], 7, mt(PAPER, P['lit'])); 
    X = [x for x in range(-300, W + 320, 20)]; poly(c, [(x, G(x)) for x in X] + [(W + 300, H + 60), (-300, H + 60)]); lgrad(c, 0, 1040, 0, 1700, ((0, P['soil'][0]), (1, P['soil'][1]))); c.fill(); line(c, [(x, G(x) + 6) for x in X], 32, mix(col_(P['tree'][0]), rgb('8CB25A'), .35)); line(c, [(x, G(x) - 8) for x in X], 10, ink); [line(c, [(x, G(x) - 4), (x + 8 * math.sin(t * 2 + x), G(x) - 24 - 14 * math.sin(x))], 7, col_(P['tree'][0])) for x in range(-40, W + 40, 37)]
    if boots: boot29(c, 620, G(620) + 4, 168, P['lit'], 1.0, -1, .02, 'ribbon', 1, t); boot29(c, 716, G(716) + 6, 168, P['lit'], 1.0, -1, -.03, 'yellow', 1, t)
    xe = 420 - tide
    if water_ > .01:
        T_ = [(x, G(xe) + 6 * math.sin(x * .02 + t * 2.4) * min(1, (xe - x) / 120)) for x in range(-300, int(xe) + 1, 20)]; poly(c, T_ + [(x, G(x) + 4) for x in range(int(xe), -301, -20)]); 
        lgrad(c, 0, G(xe), 0, G(-60), ((0, mix(col_(P['sea'][0]), col_(P['sea'][1]), .5), .96), (1, P['sea'][2], .97))); c.fill(); line(c, T_, 15, (1, 1, 1), .95); [(c.new_path(), c.arc(xe - 26 * i, G(xe) - 2 + 4 * math.sin(i), 9 + 5 * math.sin(i * 2 + t), 0, 7), c.set_source_rgba(1, 1, 1, .95), c.fill()) for i in range(7)]
    if weed > .01: weed32(c, 436, G(436) - 2, 110 * weed, t, P['lit'], 3)
    if star: c.save(); c.translate(330, G(330) - 16); poly(c, [((44 if i % 2 == 0 else 20) * math.sin(i * math.pi / 5), -(44 if i % 2 == 0 else 20) * math.cos(i * math.pi / 5)) for i in range(10)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('FF8A5C'), 9); c.restore()
    return G
def s_inches(c, t, u, d):
    P = TOD32['grey']
    with cam(c, lerp(1.0, 1.10, ease(u / d)), 560, 1040): G = doorstep(c, t, P, tide=-16 * math.exp(-u * 3)); inches32(c, 452, 560, 890, out_back(ramp(u, .10, .34), 1.6))
    vignette(c, .30)
# ---------------- what is true ----------------
def dashy(t): return lambda P_, w: None
def s_madelight(c, t, u, d):
    """The light becomes a dashed line, like everything that was never there."""
    q = on(made, 1) - .02; k = ease(ramp(u, q, q + .30)); P = TOD32['night']
    def him(c, P):
        X, Y, S = 452, gy32(452) + 4, 288
        if k < 1: carrier(c, X, Y, S, t, 0, -1, a=1 - k)
        if k > 0: carrier(c, X, Y, S, t, 0, -1, a=.16 * k, chalk=lambda Q, w: ghost32(c, Q, t, 5, PAPER, k, (14, 10), 0, False, 30)); hx, hy = X - S * .18, Y - S * .94; ghost32(c, [(hx + 30 * math.cos(i * math.pi / 9), hy + 30 * math.sin(i * math.pi / 9)) for i in range(19)], t, 6, SUN, k, (14, 10), .15, True, 30)
        bow(c, *TIP, 60, t, .5, 1.0)
    with cam(c, 1.80, 560, 950, dx=-10, dy=-130): camp32(c, t, tod='night', spot_=him)
    notreal32(c, 730, 560, 82, u - q - .16); vignette(c, .38)
def s_maderoot(c, t, u, d):
    q = on(made, 7) - .08; P = TOD32['grey']
    with cam(c, lerp(1.10, 1.14, ease(u / d)), 540, 1080):
        wall32(c, t, P, 1120, 0); up = 1.0; c.rectangle(-300, 1120, W + 600, H); lgrad(c, 0, 1120, 0, 1740, ((0, P['soil'][0]), (1, P['soil'][1]))); c.fill()
        if u < q: rootcut32(c, t, P, 1)
        Q = rootline32(1120, 1); (ghost32(c, [(x, y - 36) for x, y in Q] + [(x, y + 36) for x, y in reversed(Q)], t, 9, PAPER, 1, (22, 15), .08, True, 40) if u >= q else None)
        X = onroot(c, t, P, 'shock' if u > q else 'calm', 0, look=(.4, 1))
    notreal32(c, 690, 640, 82, u - q - .04, rot=.06); vignette(c, .32)
def s_where(c, t, u, d):
    """The ribbon is a dashed line now. The water is not."""
    k = ease(u / d)
    def rib(c, P): x, y = TIP[0] + 4, TIP[1] + 6; ghost32(c, [(x, y), (x - 32, y - 24), (x - 36, y + 6), (x, y), (x + 32, y - 24), (x + 36, y + 6), (x, y)], t, 5, RIB, 1, (11, 8), 0, False, 20); [ghost32(c, [(x, y), (x + j * 10, y + 30), (x + j * 16, y + 56)], t, 5, RIB, 1, (11, 8), 0, False, 20) for j in (-1, 1)]
    with cam(c, lerp(1.72, 1.98, k), 620, 872, dx=0, dy=60):
        camp32(c, t, tod='grey', level=STOP, rough=.05, boats=0, ribbon=0, open_=1, rain=0, front=rib); T_ = [(x, STOP + 5 * (.6 * math.sin(x * .021 - t * 2) + .4 * math.sin(x * .047 + t * 3.1))) for x in range(0, 735, 14)]; g = ramp(u, .5, 1.1); line(c, T_, 7, SUN_L, .9 * g)
    vignette(c, .34)
def s_stay(c, t, u, d):
    """Three on a branch."""
    P = TOD32['grey']; 
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 900):
        putsky32(c, 'grey', 1000); grove32(c, -260, W + 260, 1500, 700, 1200, P, 21, 11, .55); c.rectangle(-300, 1080, W + 600, 400); fillc(c, mix(col_(P['tree'][1]), col_(P['mid']), .55)); flood = [(x, 1330 + 14 * math.sin(x * .013 + t * 2)) for x in range(-300, W + 320, 20)]; poly(c, flood + [(W + 300, H + 60), (-300, H + 60)]); lgrad(c, 0, 1300, 0, H, ((0, P['sea'][1]), (1, P['sea'][3]))); c.fill(); line(c, flood, 14, (1, 1, 1), .8); drift32(c, 240 + 90 * math.sin(t), 1360, 300, 1, .1 * math.sin(t * 2), P['lit'])
        ink = mink(P['lit']); poly(c, [(438, -100), (642, -100), (676, H), (400, H)]); fill_stroke(c, mt('7A564A', P['lit']), 20, ink); [line(c, [(470 + 46 * (i % 4), 380 + 130 * i), (482 + 44 * (i % 4), 440 + 130 * i)], 9, ink, .4) for i in range(8)]; by = 1030
        sway = 6 * math.sin(t * 1.5); c.save(); c.translate(0, sway); c.save(); c.rectangle(-300, -300, W + 600, 300 + by + 6); c.clip()
        for x, sd, col, lk in ((206, FR1, 'E8674F', 1), (880, FR2, '5DAF7A', -1)): b = 4 * math.sin(t * 2 + sd); torso30(c, x, 800 + b, 98, col, P['lit']); face26(c, x, 800 + b, 98, sd, lit=P['lit'], mood='worry', look=(lk * .3, .9))
        b = 5 * math.sin(t * 2.4); bust(c, 540, 690 + b, 122, t, halo=False, mood='scared', look=(-.3, 1), hands=(None, None)); c.restore()
        for w_, col in ((92, ink), (64, mt('8A6452', P['lit']))): line(c, [(-60, by + 40), (300, by + 14), (540, by + 24), (800, by + 14), (1150, by + 34)], w_, col)
        for x, q_ in ((206, '3A4468'), (540, '3A3F70'), (880, '3A4468')):
            for j in (-1, 1): sw = 9 * math.sin(t * 2.2 + x + j); line(c, [(x + j * 40, by + 14), (x + j * 48 + sw, by + 150)], 62, ink); line(c, [(x + j * 40, by + 14), (x + j * 48 + sw, by + 150)], 40, mt(q_, P['lit'])); (foot29(c, x + j * 48 + sw, by + 170, 44, 0, P['lit'], j, True) if x == 540 else (oval(c, x + j * 48 + sw, by + 172, 36, 30), fill_stroke(c, mt('2A2F42', P['lit']), 10, ink)))
        [sleeve(c, (540 + j * 100, 890 + b), (540 + j * 132, by - 6), 104, j) for j in (-1, 1)]; [(oval(c, x + j * 104, by - 2, 24, 22), fill_stroke(c, mt(sk, P['lit']), 9, ink)) for x, sk in ((206, 'E3AE86'), (880, '8A5638')) for j in (-1, 1)]; c.restore()
    rain32(c, t, .3); vignette(c, .32)
def s_bigger(c, t, u, d):
    """One has been. The next one is still a dashed line."""
    q = on(stay, 5) - .06; k = out_back(ramp(u, q, q + .4), 1.5); P = TOD32['grey']
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 1000):
        fjord32(c, t, tod='grey', hide=True); (ghost32(c, curl32(300, 1150, 720, 700 * k), t, 13, SUN, 1, fill=.12), [ghost32(c, z, t, 7, SUN, .55) for z in inner32(720, 700 * k, 300, 1150)]) if k > .05 else None; bigwave32(c, 10, 1190, 330, 270, P, t, 10); [line(c, [(x, 1194 + 5 * math.sin(x * .04 + t * 6)), (x + 50, 1194 + 5 * math.sin((x + 50) * .04 + t * 6))], 10, (1, 1, 1), .7) for x in range(-60, W + 60, 80)]
        letter32(c, '1', 188, 830, 56, TEAL, 1); letter32(c, '2', 620, 392 + 60, 62, EMBER, k)
    vignette(c, .32)
# ---------------- what is left ----------------
def s_intree(c, t, u, d):
    """One a quarter mile out, one on the rocks, and one up here."""
    q = on(radio, 8) - .05; P = pal32('grey', 'clear', .55); k = out_back(ramp(u, q, q + .3), 2); ink = mink(P['lit'])
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 560, 900):
        putsky32(c, 'grey', 900, 'clear', .55); R = random.Random(8); Q = [(-300, 960)]; [Q.append((x, 930 - (150 if j % 2 else 40) * R.uniform(.5, 1.1))) for j, x in enumerate(range(-300, W + 400, 130))]; poly(c, Q + [(W + 400, 960)]); fillc(c, P['far']); sea32(c, t, P, 930); whirl32(c, 156, 1040, 92, t, P); kayak32(c, 156 + 34 * math.cos(t * 3), 1036 + 12 * math.sin(t * 3), 120, KC[0], .5 * math.sin(t * 3), P['lit'])
        poly(c, [(-300, 1240), (-60, 1170), (60, 1130), (210, 1126), (300, 1180), (360, 1260), (360, 1500), (-300, 1500)]); fill_stroke(c, col_(P['rock'][1]), 12, ink); kayak32(c, 128, 1122, 230, KC[1], -.12, P['lit'])
        poly(c, [(120, 1400), (300, 1236), (420, 1212), (800, 1196), (1300, 1200), (1300, H + 60), (-200, H + 60), (-200, 1500)]); lgrad(c, 0, 1230, 0, 1700, ((0, P['tree'][0]), (1, P['tree'][1]))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(13); c.stroke()
        spruce32(c, 770, 1226, 980, P, 7, 13, 0, .5 * math.sin(t * .9), .30); br = branch32(c, 770, 850, 330, P, t, .02, 12); branch32(c, 770, 872, 290, P, t, .03, 12, 1); sw = .05 * math.sin(t * 2.3); kayak32(c, 700, 822, 560, KC[2], .10 + sw * .4, P['lit']); [line(c, [(x, 780), (x + 20, 850)], 15, col_(P['tree'][0])) for x in (520, 610, 850)]
        x0, y0 = 548, 800; a = .30 * math.sin(t * 3.1) * (.4 + .6 * k); x1, y1 = x0 + 190 * math.sin(a), y0 + 190 * math.cos(a); line(c, [(x0, y0), (x1, y1 - 60)], 8, ink); radio32(c, x1, y1 + 10, 132 * (1 + .12 * lm(u, q, 7)), -a, t, P['lit'], 1.0 if u > q else 0.0)
        him29(c, 372, 1222, 330, t, 'old', hands=((-.19, .10), (.17, -.20 - .03 * math.sin(t * 9))), mood='happy' if u > q else 'calm', look=(.9, -1), lit=P['lit'])
    vignette(c, .28)
def s_yacht(c, t, u, d):
    """Showers, blankets, and somebody asks how you like your eggs."""
    P = TOD32['clear']; k = ease(ramp(u, 0, .5))
    def deck(c):
        c.rectangle(-.6, -.6, .4, .475); c.clip()
        for i, (x, sd) in enumerate(((-.460, FR1), (-.345, FR2))): face26(c, x, -.205, .030, sd, lit=1, mood='happy'); path(c, ('M', x - .045, -.125), ('C', x - .050, -.180, x - .030, -.185, x, -.185), ('C', x + .030, -.185, x + .050, -.180, x + .045, -.125), 'Z'); fill_stroke(c, rgb(('F2B63C', '9A6FC0')[i]), .009)
        c.save(); c.translate(-.402, -.240); c.scale(.0011, .0011); bust(c, 0, 0, 31, t, halo=False, pack=False, mood='happy', hands=((-1.0, 1.6), (1.35, -.55 + .3 * math.sin(t * 12))), bends=(1, 1)); c.restore()
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 460, 980):
        fjord32(c, t, tod='clear', scar=1); yacht32(c, lerp(660, 590, k), 1150, 1000, t, 1, lambda c: (c.save(), deck(c), c.restore())); [line(c, [(90 + 170 * i + 20 * math.sin(t + i), 1192 + 12 * (i % 2)), (190 + 170 * i + 20 * math.sin(t + i), 1192 + 12 * (i % 2))], 9, (1, 1, 1), .8) for i in range(6)]
        for j in range(3): v = (t * .5 + j / 3) % 1; puff(c, 175 + 30 * j, 800 - 90 * v, 12 + 18 * v, (1, 1, 1), .5 * (1 - v))
    vignette(c, .22)
def s_ships(c, t, u, d):
    """10:26 AM. Six thousand people on one ship, and everybody is having breakfast."""
    x = lerp(980, 700, u / d)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 1000):
        fjord32(c, t, tod='clear', scar=1); liner32(c, 250 - 60 * u, 962, 420, t, 1, .4, flip=-1); [line(c, [(x - 640 + 160 * i, 1172 + 8 * (i % 2)), (x - 540 + 160 * i, 1172 + 8 * (i % 2))], 10, (1, 1, 1), .85) for i in range(9)]; liner32(c, x, 1150, 1180, t, 1, .4, flip=-1)
        for i in range(4): v = (t * .6 + i / 4) % 1; puff(c, x + 60 + 60 * v, 700 - 120 * v, 22 + 40 * v, (.92, .94, .98), .6 * (1 - v))
    vignette(c, .22)
def s_byinches(c, t, u, d):
    P = TOD32['clear']
    with cam(c, lerp(1.10, 1.02, ease(u / d)), 560, 1040): G = doorstep(c, t, P, water_=0, star=True); inches32(c, 452, 560, 890, out_back(ramp(u, on(end, 12) - .10, on(end, 12) + .14), 1.6))
    vignette(c, .22)
def s_love(c, t, u, d):
    """The root and he."""
    P = TOD32['clear']; k = ease(ramp(u, .10, .45)); q = on(love, 3); sq = .03 * math.sin(max(0, u - .4) * 7) * math.exp(-max(0, u - .4))
    with cam(c, lerp(1.05, 1.16, ease(u / d)), 560, 980):
        wall32(c, t, P, 1120, .5, (300, 420)); hx, hy = 556, lerp(830, 900, k); bust(c, hx, hy, 128, t, hands=(None, None), halo=False, mood='happy', tilt=.20 * k + sq, pack=False); rootcut32(c, t, P, 1)
        [sleeve(c, (hx + s * 172, 1096), (hx + s * lerp(120, -34, k), lerp(1120, (1036, 1070)[s > 0], k)), 96, -s) for s in (-1, 1)]
        for i in range(5): v = clamp((u - q - .16 * i) / 1.3); (heart32(c, 556 + (-150, 150, -60, 90, 10)[i] * (1 + .4 * v), 760 - 330 * v - 20 * i, (52, 60, 46, 42, 70)[i] * out_back(min(1, v * 6), 2), .2 * math.sin(v * 7 + i), 1 - ramp(v, .75, 1)) if 0 < v < 1 else None)
    vignette(c, .24)

SHOTS = [(0, s_future), (hook.at(9) - .08, s_empire), (hook.at(18) - .06, s_bed), (true.t0 - .05, s_true), (true.at(7) - .06, s_nobody), (title.t0 - .08, s_title), (spot.t0 - .06, s_twotents), (spot.at(8) - .05, s_beach), (spot.at(16) - .05, s_roots), (spot.t1 + .08, s_timer), (root.t0 - .06, s_woods), (root.at(2) - .06, s_rootback), (light.t0 - .08, s_comes), (light.at(7) - .06, s_ties), (light.at(13) - .06, s_inside), (sun.t0 - .10, s_sunrise), (fall.t0 - .10, s_526), (fall.at(1) - .05, s_falls), (fall.t1 + .30, s_runup), (miles.t0 - .05, s_chart), (miles.at(5) - .06, s_shrink), (roar.t0 - .10, s_wakes), (roar.at(1) - .05, s_train), (roar.at(8) - .06, s_goup), (water.t0 - .06, s_gone), (water.at(8) - .06, s_trees), (water.at(15) - .10, s_stops), (water.at(18) - .08, s_inches), (made.t0 - .08, s_madelight), (made.at(5) - .05, s_maderoot), (made.at(8) - .06, s_where), (stay.t0 - .06, s_stay), (stay.at(4) - .05, s_bigger), (radio.t0 - .05, s_intree), (radio.at(13) - .06, s_yacht), (end.t0 - .54, s_ships), (end.at(8) - .05, s_byinches), (love.t0 - .12, s_love)]
START.update({f.__name__: a for a, f in SHOTS}); STARTS = [a for a, _ in SHOTS] + [TOTAL]
NOCLOCK = {'s_title'}; NIGHTFACE = {'s_future', 's_empire', 's_bed', 's_true', 's_nobody', 's_title', 's_twotents', 's_beach', 's_roots', 's_timer', 's_woods', 's_rootback', 's_comes', 's_ties', 's_inside', 's_madelight'}; HIT = {'s_falls': lambda: fall.at(2), 's_runup': lambda: fall.t1 + .06}
def draw(c, t):
    c.set_source_rgb(*rgb('0B0E2A')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; nm = f.__name__; _now[0] = nm; SUNNY[0] = 0.0 if nm in NIGHTFACE else 1.0
    c.save(); f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i]); c.restore(); SUNNY[0] = 0.0
    if nm not in NOCLOCK: dx, dy = quake(t, 9 * math.exp(-(t - fall.at(2)) * .9)) if fall.at(2) < t < miles.t0 - .06 else (0, 0); c.save(); c.translate(dx, dy); night_clock(c, CLOCK(t), M0, M1, pulse=.5 + .5 * math.sin(t * 5) if nm == 's_sunrise' else 0); c.restore()
    night_tag(c, NIGHT); draw_caption(c, CH, t, CAP_Y); (follow_button(c, t - TOTAL + 1.0) if t > TOTAL - 1.0 else None)
if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2)); m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet': P_ = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P_ * 10:P_ * 10 + 10], f'out/ep32_s{P_}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'words': [print(k, [(i, w[0]) for i, w in enumerate(L[k].words)]) for k, _, _ in PLAN]
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
