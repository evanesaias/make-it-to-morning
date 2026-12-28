"""Episode 39. It snows in July, but that is volcanic ash: rock and glass, from ninety miles away. He does what the radio says (windows shut, a wet towel under the door, everybody stays inside) and watches it settle on the car, the mailbox, the flamingo, and on something next to the flamingo that is not there. Two shoulders, ten feet up, then a head. It has been standing on his lawn for years, on the two spots where nothing ever grows. Somebody with a light ties a ribbon around its wrist. In the morning the rain washes the ash off, and the lawn is empty, like it always was. Everybody stays inside, the radio said. It heard that, too. Facts: facts_ep39.md
For people who watch twice: in the first picture a bird sits in the air above the lawn, on nothing, and there are two bare spots under it.
python3 ep39.py sheet 0.. | at out.jpg 1.2 3 | big out.jpg 1.2 | render out.mp4 a b | shots"""
import sys
from assets_ash import *
from assets_tide import print29
from follow import night_tag, follow_button

NIGHT = 39
PLAN = [('hook', .10, .25), ('why', .10, .36), ('title', .32, .42), ('radio', .12, .36), ('land', .10, .42), ('gap', .20, .55), ('grow', .12, .60), ('know', .14, .60), ('spots', .16, .70), ('light', .15, .55), ('sun', .20, .60), ('gone', .14, .70), ('end', .16, 1.80)]
L, TOTAL = timeline('ep39', PLAN); TOTAL = round(TOTAL * 30) / 30; SAY['soft'] = SAY['narrator']; CH = [ch for ch in caption_chunks(L) if ch['key'] != 'title']
hook, why, title, radio, land, gap, grow, know, spots, light, sun, gone, end = [L[k] for k, _, _ in PLAN]
M0, M1 = 1241, 1755      # 8:41 PM, 5:15 AM
CLOCK = clock([(0, 1241), (hook.t1, 1242), (why.t0, 1243), (why.t1, 1246.9), (radio.t0 - .1001, 1248), (radio.t0 - .10, 1255), (radio.t1, 1257.9), (land.t0 - .1001, 1258), (land.t0 - .10, 1325), (land.at(8) - .1, 1326), (land.t1 + .2, 1410), (gap.t0 - .1201, 1411), (gap.t0 - .12, 1432), (gap.t1, 1432.9), (grow.t0 - .1001, 1433), (grow.t0 - .10, 1475), (grow.at(5) - .12, 1476), (grow.at(5) - .11, 1504), (grow.t1, 1504.9), (know.t0 - .1001, 1505), (know.t0 - .10, 1531), (know.t1, 1535), (light.t0 - .1001, 1536), (light.t0 - .10, 1580), (light.t1, 1583), (sun.t0 - .1001, 1584), (sun.t0 - .10, 1755), (sun.t1, 1768), (gone.t0 - .1001, 1769), (gone.t0 - .10, 1812), (gone.t1, 1813), (end.t0, 1816), (TOTAL, 1819)])
START = {}; _now = ['']
def on(l, i): return l.at(i) - START[_now[0]]
def lm(t, a, b, k=1.0): return k * math.exp(-(t - a) * b) if t > a else 0
def cam(c, z, x, y, dx=0, dy=0, rot=0): return Cam(c, z, x, y, dx, dy, rot)
def blink_(u, *ts): return 1.0 if any(a < u < a + .11 for a in ts) else 0.0
B = BIG39; BS = 800; DU, AS, LA, RA, DA = [TOD39[k] for k in ('dusk', 'ash', 'late', 'rain', 'day')]
def ontop(c, t, lit, asleep=True, ash=1.0, P=LA, s=74):
    """The bird that has been sitting there all the time."""
    x, y = B[0] + 4, B[1] - BS * 1.045; bird28(c, x, y, s, t, lit, 1, blink=1.0 if asleep else 0.0); cap39(c, [(x - 34, y - 26), (x - 18, y - 44), (x - 2, y - 56), (x + 12, y - 55), (x + 24, y - 44)], 20, ash, P, 3) if ash > .05 else None

# ---------------- July ----------------
def s_snow(c, t, u, d):
    """The first picture. Look at the bird."""
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 470, 900):
        def him(c_): r = hero(c_, 650, 1086, 350, mood='happy' if u < 1.0 else 'calm', look=(-.3, -1), pack=False, hands=((-.17, .15), (.23, -.10)), blink=blink_(u, .8)); pop39(c_, r['shoulder'][0] + 350 * .23, r['shoulder'][1] - 350 * .10 - 46, 96, .12)
        yard39(c, t, 'dusk', 0.0, .75, him=him, door=1.0)
    vignette(c, .26, (.12, .06, .2))
def s_out(c, t, u, d):
    """The door has understood it at once."""
    q = on(hook, 7) - .04; k = 1 - ease(ramp(u, q - .16, q)); sh = lm(u, q, 9, 15) * math.sin(u * 80); X, Y = 651, 714
    with cam(c, lerp(2.05, 2.25, ease(u / d)), 640, 860, -90 + sh, 40 + sh * .5):
        yard39(c, t, 'dusk', .1, .9, door=max(0, k), indoor=(lambda c_: hero(c_, 0, 4, 270, mood='shock', look=(-.2, -1), pack=False, hands=((-.17, .12), (.17, .12)))) if k > .02 else None, bird=False)
        if k <= .02: c.save(); c.rectangle(X - 30, Y - 33, 60, 66); c.clip(); c.rectangle(X - 30, Y - 33, 60, 66); fillc(c, 'E9B264'); head(c, X, Y + 16, 25, mood='scared', look=(-.3, -.8), lw=4, blink=blink_(u, q + .35)); c.restore(); c.rectangle(X - 30, Y - 33, 60, 66); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        v = clamp((u - q + .10) / .28); pop39(c, lerp(600, 566, v), lerp(870, 1002, v * v), 62, lerp(.3, 1.45, v), ash=0) if u > q - .12 else None
    vignette(c, .30, (.12, .06, .2))
def s_flake(c, t, u, d):
    """It does not melt."""
    k = ease(ramp(u, .0, .34)); q = on(why, 2)
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 880): c.save(); c.translate(-900, -900); c.scale(2.2, 2.2); yard39(c, t, 'dusk', .1, 0, bird=False, door=0); c.restore(); wash(c, (.16, .10, .28), .55); mitt39(c, 470, 960, 400, 0, t); y = lerp(330, 886, k); poly(c, [(478 + 74 * math.cos(i * 1.05 + .3 + u) * (1.15 if i % 2 else .8), y + 56 * math.sin(i * 1.05 + .3 + u) * (1.15 if i % 2 else .8)) for i in range(6)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, ASH_L, 13); ashfall39(c, t, .8, DU)
    kk = out_back(ramp(u, .16, .36), 1.6); (c.save(), c.translate(800, 560), c.scale(max(.02, kk), max(.02, kk)), snowicon39(c, 0, 0, 120, t), c.restore()) if kk > .02 else None; cross_(c, 800, 560, 120, u - q - .05); vignette(c, .30, (.12, .06, .2))
def snowicon39(c, x, y, r, t):
    for w_, col in ((r * .30, INK), (r * .15, PAPER)):
        for i in range(6): a = i * math.pi / 3 + .2 * math.sin(t); ex, ey = x + r * math.cos(a), y + r * math.sin(a); line(c, [(x, y), (ex, ey)], w_, col); [line(c, [(x + r * .62 * math.cos(a), y + r * .62 * math.sin(a)), (x + r * .62 * math.cos(a) + r * .34 * math.cos(a + m * .8), y + r * .62 * math.sin(a) + r * .34 * math.sin(a + m * .8))], w_, col) for m in (-1, 1)]
def s_shards(c, t, u, d):
    """From nearby."""
    q0, q1, q2 = on(why, 4), on(why, 6), on(why, 9); k = out_back(ramp(u, .02, .30), 1.3); x = lerp(980, 540, ease(ramp(u, 0, .34)))
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 540, 820):
        c.save(); c.translate(-900, -900); c.scale(2.2, 2.2); yard39(c, t, 'dusk', .1, 0, bird=False, door=0); c.restore(); wash(c, (.16, .10, .28), .55); mitt39(c, 470, 1120, 400, 0, t); lens39(c, x, 790, 340, t, k); ashfall39(c, t, .7, DU, (0, 1))
    pill(c, 'ROCK', 250, 470, 74, out_back(ramp(u, q0 - .06, q0 + .14), 1.7), INK, rgb('D8D4DC')); pill(c, 'GLASS', 800, 470, 74, out_back(ramp(u, q1 - .06, q1 + .14), 1.7), INK, rgb('A9F0DC')); vignette(c, .28, (.12, .06, .2))
def s_volcano(c, t, u, d):
    """It has come a long way."""
    q = on(why, 14); k = ease(ramp(u, .0, on(why, 16) + .1))
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 860): volcano39(c, t, .12 + .88 * k, ramp(u, q - .25, q + .35))
    kk = out_back(ramp(u, q - .04, q + .18), 1.7); (c.save(), c.translate(590, 1130), c.scale(max(.02, kk), max(.02, kk)), text(c, '90 MILES', 0, 30, 104, SUN, stroke=15), c.restore()) if kk > .02 else None; vignette(c, .30)
def s_title(c, t, u, d):
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 540, 1100): out39(c, t, 'ash', .2, -160, 1.0, flam=True)
    kd = ease(ramp(u, .02, .20)); c.rectangle(0, 0, W, 1050); lgrad(c, 0, 0, 0, 1050, ((0, (.03, .03, .08), .62 * kd), (.72, (.03, .03, .08), .50 * kd), (1, (.03, .03, .08), 0))); c.fill(); (title_words(c, u - .10, 650) if u > .10 else None); vignette(c, .36)
# ---------------- what the radio says ----------------
def s_radio(c, t, u, d):
    """It says it out of the open window, too."""
    q = on(radio, 4); k = ease(ramp(u, q - .20, q + .06)); j = lm(u, q + .06, 10, 9) * math.sin(u * 75)
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 820, 0, j):
        def hand(c_):
            a = ease(ramp(u, q - .72, q - .30))
            if a > .01: hy = lerp(1900, 1420, a); y = lerp(420, 1020, k); [sleeve(c_, (540 + m * 190, hy + 230), (540 + m * 236, lerp(hy + 60, y - 6, ease(ramp(u, q - .56, q - .24)))), 140, m) for m in (-1, 1)]; backof39(c_, 540, hy, 150, t, .95)
        sill39(c, t, 'dusk', .1, k, front=lambda c_: (radio39(c_, 560, 1052, 300, t), hand(c_)))
    vignette(c, .28, (.14, .08, .12))
def s_towel(c, t, u, d):
    """Nothing comes in there."""
    q = on(radio, 7); k = ease(ramp(u, .05, q + .10)); sx = lerp(-520, 0, k)
    with cam(c, lerp(1.10, 1.16, ease(u / d)), 500, 900, 0, -40):
        def him(c_): hx = 540 + sx - 235; hero(c_, hx - 118, 1196, 470, mood='calm', look=(1, .8), feet=((-.20, 0), (.04, 0)), crouch=.95, lean=.62, hands=((.23, .27), (.27, .24)), pack=False)
        room39(c, t, .12, 0, 1.0, sx, him=him); [(oval(c, lerp(400, 680, R_), 1150 - 60 * abs(math.sin(t * 2 + R_ * 9)), 5, 5), fillc(c, ASH_L, .5 * (1 - k))) for R_ in (0, .3, .6, .9)]
    vignette(c, .40)
def s_row(c, t, u, d):
    """Everybody."""
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 540, 1040): row39(c, t, dict(AS, lit=.62), u); ashfall39(c, t, 1.0, AS)
    vignette(c, .36)
# ---------------- it comes down on everything ----------------
def s_watch(c, t, u, d):
    """He has a good seat."""
    lk = (.7 * math.sin(u * 2.1), -.5 + 1.3 * ((u * .55) % 1))
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 830): pane39(c, t, AS, lambda c_: (bust(c_, 540, 830, 176, t, hands=(None, (.62, 1.62)), mood='calm', look=lk, pack=False, blink=blink_(u, 1.2)), mug39(c_, 650, 1070, 128, t)), .55, 1.0)
    vignette(c, .36)
def s_pan(c, t, u, d):
    """The car, the mailbox, the flamingo."""
    a, b = on(land, 11), on(land, 13); px = lerp(-1330, -1300, u / d); px = lerp(px, -560, ease(ramp(u, a - .34, a + .02))); px = lerp(px, 40, ease(ramp(u, b - .34, b + .02))); px += 40 * u; z = 1.14
    with cam(c, z, 540, 1000, 0, -30): out39(c, t, 'ash', .5, px, 1.0, spots=1)
    vignette(c, .34)
def s_gap(c, t, u, d):
    """Next to the flamingo."""
    q = on(gap, 5); k = lerp(.0, .19, ease(ramp(u, q - .30, d - .2))); px = lerp(140, 470, ease(ramp(u, .1, q - .2))); z = lerp(1.04, 1.42, ease(ramp(u, q - .25, d)))
    with cam(c, z, 540, 640, 0, 40 * (z - 1)): out39(c, t, 'ash', .6, px, 1.0, big=lambda c_: big39(c_, *B, BS, t, AS, k))
    vignette(c, .36)
def s_isnt(c, t, u, d):
    """He puts the cup down."""
    q = on(gap, 11); w = u > q + .10
    with cam(c, lerp(1.02, 1.14, ease(u / d)), 540, 800):
        pane39(c, t, AS, lambda c_: (bust(c_, 540, 830, 176, t, hands=(None, (.62, 1.62)), mood='calm' if not w else 'shock', look=(.1, -1.0), pack=False, blink=blink_(u, .30)), mug39(c_, 650, 1070, 128, t)), .62, 1.0); c.save(); c.rectangle(80, 390, 920, 830); c.clip(); c.translate(540, 1180); c.scale(1.06, 1.06); big39(c, 0, 0, 760, t, AS, .20, a=.34); c.restore()
    vignette(c, .36)
def s_shoulders(c, t, u, d):
    """Somebody measures it."""
    q = on(grow, 2); k = lerp(.20, .43, ease(ramp(u, 0, d * .8))); a = ease(ramp(u, q - .16, q + .28))
    with cam(c, lerp(1.06, 1.10, ease(u / d)), 540, 800, 0, 20):
        out39(c, t, 'ash', .8, 470, 1.0, big=lambda c_: big39(c_, *B, BS, t, AS, k, .10, head_=0.0))
        if a > .02: x = 178; y0, y1 = B[1] + 8, lerp(B[1] + 8, B[1] - BS * .985, a); line(c, [(x, y0), (x, y1)], 20, INK); line(c, [(x, y0), (x, y1)], 9, SUN); [line(c, [(x - 20, y), (x + 20, y)], 9, SUN) for y in (y0, y1)]; [line(c, [(x - 10, lerp(y0, y1, i / 10)), (x + 10, lerp(y0, y1, i / 10))], 6, SUN) for i in range(1, 10)]
    kk = out_back(ramp(u, q + .02, q + .24), 1.7); (c.save(), c.translate(296, 470), c.scale(max(.02, kk), max(.02, kk)), text(c, '10 FT', 0, 32, 104, SUN, stroke=15), c.restore()) if kk > .02 else None; vignette(c, .36)
def s_head(c, t, u, d):
    """With a bird on it."""
    q = on(grow, 7); k = ease(ramp(u, .0, q + .12)); z = lerp(1.20, 1.42, ease(u / d))
    with cam(c, z, 540, 560, 0, 170): out39(c, t, 'late', .9, 470, 1.0, big=lambda c_: (big39(c_, *B, BS, t, LA, .46 + .16 * k, .10 + .40 * k, head_=1.05 * k), ontop(c_, t, .62)))
    vignette(c, .38)
# ---------------- it does not know ----------------
def big_(c, t, P=LA, k=1.0, dust=.85, **q): return big39(c, *B, BS, t, P, k, dust, **q)
def s_stand(c, t, u, d):
    """Over his shoulder."""
    q = on(know, 5); tl = .16 * ease(ramp(u, q - .05, q + .3))
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 860):
        out39(c, t, 'late', 1.0, 470, 1.0, big=lambda c_: (big_(c_, t, tilt=tl, blink=blink_(u, q + .55)), ontop(c_, t, .6))); wash(c, (.02, .02, .06), .10)
        for w_, col in ((70, mink(.4)), (40, mt('FFF6E9', .30))): c.rectangle(-10, 330, W + 20, 1700); c.set_source_rgb(*col); c.set_line_width(w_); c.stroke()
        backof39(c, 540, 1300, 150, t, .55, .0)
    vignette(c, .46)
def s_face(c, t, u, d):
    """Right at the glass."""
    k = ease(ramp(u, .0, .34)); f = max(0, math.sin(max(0, u - .30) * 3.6)); s_ = lerp(560, 800, k)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 820):
        out39(c, t, 'late', 1.0, 470, .9, spots=1); face39(c, t, 540, lerp(700, 800, k), s_, LA, 1.0, blink_(u, .52), .35 * math.sin(u * 2.2), f); R = random.Random(2); [line(c, [(x, y), (x + 60, y + 90)], 5, (1, 1, 1), .10) for x, y in [(R.uniform(60, 900), R.uniform(380, 1100)) for _ in range(5)]]
        for w_, col in ((80, mink(.4)), (48, mt('FFF6E9', .34))): c.rectangle(-6, 330, W + 12, 1700); c.set_source_rgb(*col); c.set_line_width(w_); c.stroke()
    vignette(c, .40)
def s_paper(c, t, u, d):
    """Act normal."""
    q = on(know, 14); lk = (.95 * (1 if u % 1.1 > .32 else -1), -.35) if u > .25 else (0, .8); w = .012 * math.sin(t * 40) * ramp(u, q - .1, q + .2)
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 860):
        c.rectangle(-100, -100, W + 200, H + 200); fillc(c, '8A5A46'); [line(c, [(x, -50), (x, H + 50)], 7, INK, .16) for x in range(20, W, 96)]; c.save(); c.rectangle(110, 390, 860, 700); c.clip(); c.translate(-215, -70); out39(c, t, 'late', 1.0, 470 - 215 + 215, 1.0, flam=False, spots=0, big=None); c.restore(); c.save(); c.rectangle(110, 390, 860, 700); c.clip(); big39(c, 760, 1960, 1560, t, LA, 1.0, 1.0, tilt=-.20 + .05 * math.sin(u * 2.4), blink=blink_(u, .9), lean=.02); ashfall39(c, t, .9, LA, (1, 2)); c.restore()
        for w_, col in ((62, INK), (36, rgb('E9DCC8'))): c.rectangle(110, 390, 860, 700); c.set_source_rgb(*col); c.set_line_width(w_); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
        rr(c, 70, 700, 700, 1500, 150); fill_stroke(c, rgb('C2483E'), 16); rr(c, -20, 1010, 170, 1200, 80); fill_stroke(c, rgb('A83A34'), 16); rr(c, 690, 1010, 170, 1200, 80); fill_stroke(c, rgb('A83A34'), 16); bust(c, 420, 760, 118, t, hands=(None, None), mood='smug' if u > .25 else 'calm', look=lk, pack=False, blink=blink_(u, .62)); news39(c, 420, 1100, 342, t, w); [(oval(c, x, 1130, 44, 38), fill_stroke(c, EMBER, 13)) for x in (76, 764)]
        [note39(c, 566 + 46 * i, 620 - 60 * i - 26 * ((t * .8 + i * .4) % 1), 34) for i in range(2)] if u > .5 else None
    vignette(c, .30, (.1, .05, .05))
def note39(c, x, y, s): oval(c, x, y, s * .36, s * .27, -.4); fill_stroke(c, PAPER, s * .16); line(c, [(x + s * .32, y - s * .05), (x + s * .32, y - s * 1.2), (x + s * .72, y - s * .95)], s * .26, INK); line(c, [(x + s * .32, y - s * .05), (x + s * .32, y - s * 1.2), (x + s * .72, y - s * .95)], s * .11, PAPER)
# ---------------- three summers ----------------
def dayyard(c, t, front, z=1.0): yard39(c, t, 'day', 0, 0, bird=True, front=front, door=0)
def s_seed(c, t, u, d):
    """He has tried everything."""
    q = [on(spots, 2) - .05, on(spots, 6), on(spots, 8)]; i = sum(u > a for a in q); sw = math.sin(u * 9)
    with cam(c, lerp(1.58, 1.68, ease(u / d)), 410, 1130, 20, -190):
        def fr(c_):
            hx = 668; hero(c_, hx, 1230, 330, facing=-1, mood='calm' if i < 3 else 'sad', look=(-1, .7), crouch=.72, lean=-.34, feet=((-.06, 0), (.16, 0)), hands=((-.30 - .03 * sw, .20), (.10, .22)), pack=False, blink=blink_(u, 1.6)); rr(c_, hx + 24, 1144, 86, 106, 12); fill_stroke(c_, rgb('F4EEDF'), 8); text(c_, 'GRASS', hx + 67, 1186, 25, rgb('2F8F4E')); text(c_, 'SEED', hx + 67, 1216, 28, rgb('2F8F4E'))
            for j in range(9): v = (t * 1.5 + j * .11) % 1; (oval(c_, hx - 108 - 190 * v + 12 * math.sin(j * 3), 1160 + 58 * v * v, 5, 3.6), fillc(c_, 'E9CF7A'))
        dayyard(c, t, fr)
    if i: k = out_back(ramp(u, q[i - 1], q[i - 1] + .16), 1.8); pill(c, f'YEAR {i}', 770, 470, 84, k, INK, SUN)
    vignette(c, .20, (.1, .2, .1))
def s_toes(c, t, u, d):
    """Oh."""
    q = on(spots, 15); w = 2 * ease(ramp(u, .20, q + .02)); wig = max(0, u - q - .02)
    with cam(c, lerp(1.0, 1.10, ease(u / d)), 500, 1000):
        c.save(); c.translate(430 - 2.4 * 410, 1064 - 2.4 * 1206); c.scale(2.4, 2.4); yard39(c, t, 'day', 0, 0, bird=False, door=0); c.restore(); toes39(c, 430, 1118, 296, w, wig, t); p = can39(c, 860, 500, 190, -.50 + .03 * math.sin(t * 5)); stream39(c, *p, lerp(230, 640, .5 - .5 * math.cos(min(3.14, u * 2.6))), 960, t, ramp(u, 0, .12), 80); sleeve(c, (1290, 800), (1000, 450), 150, 1)
    vignette(c, .20, (.1, .2, .1))
# ---------------- twenty past two ----------------
def s_walks(c, t, u, d):
    """He does not slow down."""
    a = ramp(u, 0, d); x = lerp(1690, 1400, a)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 900, 0, 20):
        def ft(c_): glow(c_, x, 1010, 460, SUN, .20); [print29(c_, X, 1196 + (10 if i % 2 else -4), 42, -1.57, 1 if i % 2 else -1, dict(dark='1E1C26'), .95) for i, X in enumerate(np.arange(1760, x + 20, -46))]; carrier(c_, x, 1196, 400, t, 1, -1)
        out39(c, t, 'late', 1.0, 540, 1.0, big=lambda c_: (big_(c_, t, tilt=.12 * a), ontop(c_, t, .6)), front=ft)
    vignette(c, .40)
def s_upto(c, t, u, d):
    """Right up to it."""
    q = on(light, 9); x = lerp(1400, 1352, ease(ramp(u, 0, q - .1))); st = u < q - .1; up = ease(ramp(u, q - .1, d))
    with cam(c, lerp(1.12, 1.18, ease(u / d)), 640, 900, 10, 44):
        def ft(c_): glow(c_, x - 30, 860, 640, SUN, .30); [print29(c_, X, 1206 + (10 if i % 2 else -4), 42, -1.57, 1 if i % 2 else -1, dict(dark='1E1C26'), .95) for i, X in enumerate(np.arange(1720, x + 20, -46))]; carrier(c_, x, 1206, 440, t, 1 if st else 0, -1, lift=1.0, reach=None if st else (x - 40, lerp(1080, 1050, up)))
        out39(c, t, 'late', 1.0, 540, 1.0, big=lambda c_: (big_(c_, t, tilt=.22 * ease(ramp(u, 0, q))), ontop(c_, t, .7, asleep=u < q)), front=ft)
    vignette(c, .40)
def s_ties(c, t, u, d):
    """It holds still for it."""
    q = on(light, 12); k = ramp(u, .10, q + .28); sx = 5 * math.sin(t * 2.1); c.save(); c.translate(W, 0); c.scale(-1, 1)
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 640, 830, sx, 0):
        c.rectangle(-200, -200, W + 400, H + 400); lgrad(c, 0, 0, 0, H, ((0, '1A1820'), (.6, '33302F'), (1, '4A443C'))); c.fill(); glow(c, 190, 560, 980, SUN, .52); glow(c, 150, 500, 360, SUN_L, .9); oval(c, 150, 500, 92, 92); fillc(c, 'FFF9E0'); x, y = wrist39(c, t, k, LA); j0, j1 = 24 * math.sin(u * 9), 20 * math.sin(u * 9 + 1)
        darkarm39(c, (240, 1700), (600, 1420), (x + 112 - j1, y + 120), 96, (-52, 2), -62); darkarm39(c, (-60, 1360), (300, 1240), (x - 104 + j0, y + 112), 96, (4, 56), -62); ashfall39(c, t, 1.0, LA)
    c.restore(); vignette(c, .40)
def s_leaves(c, t, u, d):
    """And looks at it."""
    a = ramp(u, 0, d); x = lerp(1440, 1690, a); ar = ease(ramp(u, .0, .5))
    with cam(c, lerp(1.04, 1.10, ease(u / d)), 560, 860, 0, 30):
        def bg(c_): f, h = big_(c_, t, tilt=.16 * ar, arm=max(.03, ar), blink=blink_(u, .62)); p = f(*h); ontop(c_, t, .6, asleep=False); air39(c_, p[0] + 4, p[1] + 26, 78, t, .1, .4, .95, ring=True)
        out39(c, t, 'late', 1.0, 540, 1.0, big=bg, front=lambda c_: (glow(c_, x, 990, 340, SUN, .18), carrier(c_, x, 1186, 380, t, 1, 1)))
    vignette(c, .40)
# ---------------- it rains ----------------
def bighand(k=1.0): return B[0] + BS * .352 * k, B[1] - BS * .150
def s_rain(c, t, u, d):
    """The first drops leave dark lines."""
    q = on(sun, 6); A = lerp(1.0, .55, ease(ramp(u, q - .3, d))); a = lerp(1, .75, ease(ramp(u, q, d)))
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 860):
        def bg(c_): big39(c_, *B, BS, t, RA, 1.0, .75 * a, a=a); ontop(c_, t, 1.0, asleep=False, ash=A, P=RA); air39(c_, *bighand(), 78, t, 0, .6)
        out39(c, t, 'rain', A, 470, .25 * (1 - ramp(u, 0, 1.0)), big=bg, rain=ramp(u, on(sun, 3) - .55, on(sun, 3)))
    glow(c, 540, 520, 900, SUN_L, .22); vignette(c, .24, (.1, .1, .2))
def s_wash(c, t, u, d):
    """One after the other."""
    q = on(sun, 11) - .08; one = u < q; v = u / q if one else (u - q) / (d - q); A = lerp(.7, 0, ease(ramp(v, .05, .75))); px, X = (-1335, 535) if one else (-540, 540)
    with cam(c, lerp(1.12, 1.18, ease(v)), 540, 1000, 0, -30): out39(c, t, 'rain', round(A * 10) / 10, px, 0, rain=1.0); R = random.Random(5); [line(c, [(x, y), (x, y + 60)], 9, ashc(RA, .3), .8 * (1 - v)) for x, y in [(R.uniform(260, 820), 900 + 300 * ((R.random() + t * 1.4) % 1)) for _ in range(12)]]
    vignette(c, .22, (.1, .1, .2))
def s_shoulders2(c, t, u, d):
    """What stays."""
    q = on(sun, 14); a = 1 - ease(ramp(u, q - .12, q + .52)); 
    with cam(c, lerp(1.10, 1.16, ease(u / d)), 560, 800, 0, 20):
        def bg(c_):
            (big39(c_, *B, BS, t, RA, 1.0, .55 * a, a=a) if a > .02 else None); R = random.Random(6); [line(c_, [(B[0] + x, y), (B[0] + x, y + 50)], 9, ashc(RA, .5), .9 * a) for x, y in [(R.uniform(-290, 290), B[1] - 560 + 560 * ((R.random() + t * 1.3) % 1)) for _ in range(20)]]; ontop(c_, t, 1.0, asleep=False, ash=0, P=RA); air39(c_, *bighand(), 86, t, .05 * math.sin(t * 3), .7)
        out39(c, t, 'rain', .1, 470, 0, big=bg, rain=lerp(1, .5, u / d))
    glow(c, 540, 520, 900, SUN_L, .22); vignette(c, .22, (.1, .1, .2))
# ---------------- like it always was ----------------
def bigx(u): return YARD39[0], 0.0
def s_empty(c, t, u, d):
    """Count what hangs in the air."""
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 470, 900): yard39(c, t, 'day', 0, 0, front=lambda c_: air39(c_, YARD39[0] + 282, YARD39[1] - 124, 96, t, .06 * math.sin(t * 2.4), .5), glow_=0, inwin=lambda c_: head(c_, 40, 40, 62, mood='happy', sun=1.0, halo=False))
    vignette(c, .20, (.1, .2, .1))
def s_always(c, t, u, d):
    """Two of them go to the door."""
    a = ease(ramp(u, .05, d)); st = u * 7.4; bob = abs(math.sin(st)) * 16; bx = lerp(YARD39[0], 520, a); by = lerp(YARD39[1], 1090, a); s_ = lerp(1.0, .88, a)
    with cam(c, lerp(1.06, 1.12, ease(u / d)), 540, 880, 0, 46):
        def fr(c_):
            for i in range(5):
                v = i / 5
                if v < a + .05: X, Y = lerp(YARD39[0], 520, v) + (-54 if i % 2 else 54), lerp(YARD39[1], 1090, v); c_.save(); c_.translate(X, Y); c_.scale(72, 22); path(c_, ('M', -.5, -.7), ('C', -.9, -.3, -.8, .5, -.5, .7), ('L', .5, .8), ('C', .9, .4, .8, -.5, .4, -.8), 'Z'); fillc(c_, '2E7A44', .55); [(oval(c_, -.58 + .29 * j, 1.0 + .12 * math.sin(j), .17, .24), fillc(c_, '2E7A44', .55)) for j in range(5)]; c_.restore()
            air39(c_, bx + 270 * s_ + 26 * math.sin(st), by - 130 * s_ - bob * .5, 96 * s_, t, .16 * math.sin(st), .8)
        yard39(c, t, 'day', 0, 0, birdat=(bx + 6, by - 800 * s_ - bob), front=fr, glow_=0, inwin=lambda c_: head(c_, -60, 40, 62, mood='happy', look=(-1, 0), sun=1.0, halo=False))
    vignette(c, .20, (.1, .2, .1))
def s_door(c, t, u, d):
    """It has manners. It puts the towel back."""
    q0, q1 = on(end, 2), on(end, 4); op = ease(ramp(u, .0, .36)) * (1 - ease(ramp(u, q1 - .55, q1 - .22))); inn = ease(ramp(u, .30, .95)); back = ease(ramp(u, q1 - .05, d - .25)); tx = 250 * ease(ramp(u, .0, .34)) * (1 - back); j = lm(u, q1 - .22, 10, 7) * math.sin(u * 80); st = u * 8
    if back < .02: hx, hy = lerp(420, 700, inn), lerp(900, 980, inn) - 14 * abs(math.sin(st)) * (inn < .98)
    else: hx, hy = 540 + tx + 150, lerp(980, 1120, min(1, back * 5) * (1 - ease(ramp(back, .8, 1)) * .6))
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 900, j, j * .4): room39(c, t, .85, op, 1.0, tx, 0, .30 + .70 * inn, hand=lambda c_: air39(c_, hx, hy, 118, t, .10 * math.sin(st), .7) if u > .22 else None)
    vignette(c, .26, (.14, .08, .1))
def s_behind(c, t, u, d):
    """Good morning."""
    q = on(end, 7); e = u - (d - 1.0); SUNNY[0] = 1.0; dn = ease(ramp(u, q + .10, q + .62)); up = ease(ramp(e, .16, .56)); tap = math.exp(-((e - .62) / .07) ** 2)
    rx, ry = lerp(900, 748, dn), lerp(430, 930, dn); rx, ry = lerp(rx, 800, up), lerp(ry, 505, up) - 26 * tap; a = ramp(u, q - .34, q - .02); lk = (-.4, -.2) if u < q + .45 else (.95, .15) if e < .2 else (.7, -.9)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 860):
        k = .55; c.rectangle(-200, -200, W + 400, H + 400); lgrad(c, 0, 0, 0, H, ((0, '4A3A5E'), (.6, '7A5464'), (1, '5A3E4E'))); c.fill(); [(oval(c, x + (42 if j % 2 else 0), y, 9, 9), fillc(c, 'FFF6E9', .10)) for j, y in enumerate(range(80, 1500, 74)) for x in range(-20, W + 60, 84)]; rr(c, 90, 470, 300, 640, 6); fill_stroke(c, rgb('3A6A66'), 12); rr(c, 160, 540, 160, 170, 6); fill_stroke(c, rgb('CFEFFF'), 9); oval(c, 356, 810, 16, 16); fill_stroke(c, SUN, 7); radio39(c, 930, 1150, 190, t, .9, .5); c.rectangle(820, 1150, 400, 60); fill_stroke(c, rgb('8A5A46'), 11)
        glow(c, 540, 900, 900, SUN_L, .28); bust(c, 520, 850, 178, t, hands=((-.55, 1.72), None), mood='happy' if u < q + .30 else 'calm' if u < q + .52 else 'shock' if e < .1 else 'scared', look=lk, pack=False, blink=blink_(u, q + .30)); mug39(c, 432, 1120, 132, t); sleeve(c, (520 + 146, 850 + 311), (520 + 170, 850 + 311 + 380), 178, -1)
        if dn > .7 and up < .5: [(oval(c, 646 + 32 * i, 1118 + 9 * abs(i - 1.5) + 7 * i, 15, 44, .20 * (i - 1.5) - .10), c.set_source_rgba(*mix(TEAL, INK, .35), .8 * ramp(dn, .7, 1)), c.set_line_width(7), c.stroke_preserve(), fillc(c, ashc(RA, .7), .85 * ramp(dn, .7, 1))) for i in range(4)]
        air39(c, rx, ry, 128, t, .10 * math.sin(t * 3), .6) if a > .02 else None
    vignette(c, .34, (.12, .06, .12)); SUNNY[0] = 0.0

SHOTS = [(0, s_snow), (hook.at(4) - .08, s_out), (why.t0 - .10, s_flake), (why.at(3) - .10, s_shards), (why.at(10) - .10, s_volcano), (title.t0 - .32, s_title), (radio.t0 - .10, s_radio), (radio.at(5) - .06, s_towel), (radio.at(11) - .08, s_row), (land.t0 - .10, s_watch), (land.at(8) - .10, s_pan), (gap.t0 - .12, s_gap), (gap.at(8) - .12, s_isnt), (grow.t0 - .10, s_shoulders), (grow.at(5) - .11, s_head), (know.t0 - .10, s_stand), (know.at(8) - .12, s_face), (know.at(12) - .12, s_paper), (spots.t0 - .14, s_seed), (spots.at(11) - .14, s_toes), (light.t0 - .10, s_walks), (light.at(4) - .06, s_upto), (light.at(10) - .08, s_ties), (light.at(16) - .06, s_leaves), (sun.t0 - .10, s_rain), (sun.at(9) - .12, s_wash), (sun.at(13) - .14, s_shoulders2), (gone.t0 - .12, s_empty), (gone.at(6) - .14, s_always), (end.t0 - .14, s_door), (end.at(6) - .14, s_behind)]
START.update({f.__name__: a for a, f in SHOTS}); STARTS = [a for a, _ in SHOTS] + [TOTAL]; [ch.__setitem__('t1', q) for ch in CH for q in STARTS if ch['words'][-1][2] - .02 < q < ch['t1']]
NOCLOCK = {'s_title', 's_seed', 's_toes'}
def draw(c, t):
    c.set_source_rgb(*rgb('16151F')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; nm = f.__name__; _now[0] = nm; u = t - STARTS[i]; SUNNY[0] = 0.0
    c.save(); f(c, t, u, STARTS[i + 1] - STARTS[i]); c.restore(); SUNNY[0] = 0.0
    if nm not in NOCLOCK: night_clock(c, CLOCK(t), M0, M1, pulse=.5 + .5 * math.sin(t * 5) if nm == 's_rain' else 0)
    night_tag(c, NIGHT); draw_caption(c, CH, t, CAP_Y); (follow_button(c, t - TOTAL + 1.0) if t > TOTAL - 1.0 else None)
if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2)); m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet': P_ = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P_ * 10:P_ * 10 + 10], f'out/ep39_s{P_}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'words': [print(k, [(i, w[0]) for i, w in enumerate(L[k].words)]) for k, _, _ in PLAN]
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
