"""Episode 31. Every hair on the dog stands up, and there is no wind. They run, they sit in the car, and the rule is thirty minutes after the last thunder. The clock starts again, and again, and again. In the morning somebody calls, and it is the dog's name. Facts: facts_ep31.md
python3 ep31.py sheet 0.. | at out.jpg 1.2 3 | render out.mp4 a b | shots"""
import sys
import rig as _rig
from assets_ridge import *
from assets_moose import from_behind
from assets_tide import him29, walk29, boot29, print29

_cap, CAPUP = _rig.cap, [0.0, 0.0]
def _cap31(c, r, lw, face=True, col=EMBER):
    """His cap. CAPUP: how high it floats, and how it tilts. Under it is one single hair, and that one stands up too."""
    k = CAPUP[0]; c.save()
    if k > .02: line(c, [(0, -r * .96), (r * .02, -r * (1.0 + k * .5)), (-r * .01, -r * (.62 + k))], r * .055, INK); c.translate(0, -r * k); c.rotate(CAPUP[1])
    _cap(c, r, lw, face, col); c.restore()
_rig.cap = _cap31

PLAN = [('hook', .10, .15), ('run', .05, .55), ('sat', .95, .35), ('title', .10, .35), ('who', .05, .15), ('no', .05, .18), ('car', .05, .30), ('t1', .75, 0), ('s1', .85, .25), ('t2', .80, 0), ('s2', .80, 1.30), ('light', .10, .25), ('want', .05, 0), ('s3', .95, .45), ('calm', .15, .55), ('open', .10, .35), ('call', .20, .25), ('name', .40, .30), ('walt', .15, .25), ('you', .10, .40), ('end', .15, 1.2)]
L, TOTAL = timeline('ep31', PLAN); TOTAL = round(TOTAL * 30) / 30; CH = caption_chunks(L); hook, run, sat, title, who, no, car, t1, s1, t2, s2, light, want, s3, calm, open_, call, name, walt, you, end = [L[k] for k, _, _ in PLAN]
SAY['call'] = SAY['walt'] = rgb('FFD9A0'); SAY['soft'] = SUN; CH = [ch for ch in CH if ch['key'] not in ('title', 'call')]
def cut_(key, at): ch = [q for q in CH if q['key'] == key][-1]; ch['t1'] = min(ch['t1'], at)
T0 = car.at(9) + .45; B1, B2, B3 = t1.t1 + .06, t2.t1 + .05, want.t1 + .06; RUM = s3.t1 + .44      # the thunder that starts the clock, the three that start it again, and the very last one, far away
[cut_(k, a) for k, a in (('run', run.t1 + .19), ('t1', B1), ('t2', B2), ('want', B3), ('s2', s2.t1 + .10), ('name', name.t1 + .10), ('sat', title.t0 - .08), ('who', no.t0 - .05), ('open', call.t0 - .04))]
M0, M1 = 1202, 1821      # 8:02 PM, 6:21 AM: August 10 in the San Juan Mountains
CLOCK = clock([(0, 1202), (run.t0, 1202.4), (run.t1, 1203), (title.t1, 1204), (who.t1, 1209), (no.t1, 1215), (car.t0, 1218), (car.at(5), 1219.5), (T0, 1221), (car.t1 + .25, 1221.15), (t1.t0, 1232), (B1, 1232.02), (s1.t1 + .05, 1232.1), (t2.t0, 1251), (B2, 1251.02), (s2.t1, 1251.1), (s2.t1 + .03, 1262), (light.t0 - .08, 1560), (light.t1, 1562), (want.t0 - .07, 1562.2), (want.t0 - .06, 1590), (want.at(8), 1591), (B3, 1591.02), (s3.t1 + .30, 1591.5), (RUM, 1790), (calm.at(5), 1800), (calm.at(5) + .45, 1800.1), (calm.at(6), 1810), (calm.at(6) + .40, 1810.1), (calm.at(7), 1820), (open_.t0, 1821), (call.t0, 1822), (name.t1, 1822.5), (walt.t0, 1824), (walt.t1, 1827), (you.t1, 1830), (end.t0, 1832), (TOTAL, 1838)])
LTS = [(T0, 1221), (B1, 1232), (B2, 1251), (s2.t1 + 1.1, 1546), (want.t0 - .065, 1565), (B3, 1591), (RUM, 1790)]
def left(t):
    """Seconds that are left on his phone: thirty minutes after the last thunder, by the same clock that runs at the top."""
    q = [m for a, m in LTS if a <= t + 1e-6]; return clamp(1800 - (CLOCK(t) - (q[-1] if q else CLOCK(t))) * 60, 0, 1800)
_now = ['']
def on(l, i): return l.at(i) - START[_now[0]]
def here(x): return x - START[_now[0]]
def lm(t, a, b, k=1.0): return k * math.exp(-(t - a) * b) if t > a else 0
def fly(t, seed, c, n=5, col='FF9A5C'): pass

# ---------------- him and the dog on the rock ----------------
def sit31(c, x, y, s, t=0, lift=0.0, tilt_=0.0, up=0.0, lit=1.0, **k):
    """He sits on the rock in the old boots. lift: his cap floats; up: the ends of the ribbon stand."""
    r = s * .27
    if up > .02: upribbon31(c, x + r * 1.02, y - s * .34, s * .56 * up, t, r * .20, lit); upribbon31(c, x + r * 1.34, y - s * .30, s * .44 * up, t + 1, r * .20, lit)
    CAPUP[:] = [lift, tilt_]; q = sit(c, x, y, s, t, **k); CAPUP[:] = [0, 0]; o = mt('C88462', lit)
    for j in (-1, 1): X, Y = x + j * s * .27, y - s * .02; rr(c, X - s * .095, Y - s * .05, s * .19, s * .10, s * .04); fill_stroke(c, o, r * .092); line(c, [(X - s * .03, Y - s * .032), (X + s * .03, Y - s * .02)], s * .014, RIB if j > 0 else SUN); (line(c, [(X, Y - s * .03), (X + s * .008 * math.sin(t * 40), Y - s * (.03 + .10 * up))], s * .016, RIB) if j > 0 and up > .1 else None)
    return q
def run31(c, x, y, s, ph, t, **k):
    """He runs, in the old boots."""
    k.setdefault('lean', .24); return him29(c, x, y - .05 * s * abs(math.sin(ph)), s, t, 'old', feet=walk29(ph, .19, .12), hands=((-.10 - .13 * math.sin(ph), .10), (.12 + .13 * math.sin(ph), .08)), fr=(-.5 * max(0, -math.sin(ph)), -.5 * max(0, math.sin(ph))), **k)
def s_hair(c, t, u, d):
    """The first picture: a dog like a hedgehog, and he looks at it."""
    k = out_back(ramp(u, .08, .30), 2.6); puff = lerp(.12, 1, k); z = lerp(1.50, 1.40, ease(u / d)) + lm(u, .10, 8, .09)
    with Cam(c, z, 400, 900, dx=34):
        putsky31(c, 'dusk', 1100, dx=-6 * u); summit31(c, t); dogsit31(c, 400, 1242, 600, t, puff, mood='shock' if u > .10 else 'calm', look=(.5 * math.sin(max(0, u - .5) * 3.2), -.7), ears=.75 * k); sit31(c, 742, 1246, 400, t, lift=.10 * k, up=.6 * k, mood='scared' if u > .34 else 'calm', look=(-1, -.55), tilt=-.06 * k)
        [spark31(c, 400 + x, 1242 + y, 46, t, i, clamp((u - .5) * 3) * (.4 + .6 * (int(t * 9 + i) % 3 == 0))) for i, (x, y) in enumerate(((-150, -640), (146, -630), (-238, -470), (236, -420)))]
    vignette(c, .34)
def s_nowind(c, t, u, d):
    """The flag hangs straight down, and his cap goes up."""
    k = out_back(ramp(u, .16, .46), 2.0)
    with Cam(c, lerp(1.06, 1.14, ease(u / d)), 640, 900):
        putsky31(c, 'dusk', 1100, dx=-14); summit31(c, t); dogsit31(c, 330, 1242, 520, t, 1, mood='calm', look=(1, .1), ears=.7); sit31(c, 690, 1246, 440, t, lift=.86 * k, tilt_=.05 * math.sin(t * 9) * k, up=k, mood='calm', look=(1, -.5), tilt=.05)
    vignette(c, .34)
def small31(c, x, y, k, t, puff=1.0, lift=.8, look=0):
    """The two from behind, small. Their lower half is hidden by what is drawn after them."""
    fur31(c, x - 78 * k, y + 78 * k, 62 * k, 88 * k, 24, puff, 7, mt(G1, .8), INK, t, 6 * k); fur31(c, x - 78 * k, y - 32 * k, 43 * k, 40 * k, 20, puff, 4, mt(G1, .8), INK, t, 6 * k); [(path(c, ('M', x - 78 * k + j * 40 * k, y - 52 * k), ('L', x - 78 * k + j * 46 * k, y - 100 * k), ('L', x - 78 * k + j * 14 * k, y - 70 * k), 'Z'), fill_stroke(c, mt(EAR, .8), 6 * k)) for j in (-1, 1)]
    upribbon31(c, x + 70 * k, y + 60 * k, 120 * k, t, 9 * k); CAPUP[:] = [lift, .05 * math.sin(t * 9)]; from_behind(c, x + 60 * k, y, 40 * k, t, lit=.9); CAPUP[:] = [0, 0]
def s_above(c, t, u, d):
    """What hangs over them, with a light inside."""
    g = [math.exp(-((u - q) * 7) ** 2) for q in (.42, 1.04, 1.52, 1.86)]
    with Cam(c, lerp(1.34, 1.16, ease(u / d)), 540, 640):
        putsky31(c, 'dusk', 1230)
        for i, (x, y) in enumerate(((330, 420), (800, 560), (470, 640), (640, 440))): soft(c, x, y, 520, 250, (.86, .86, 1), .80 * g[i]); soft(c, x, y, 230, 110, (1, 1, .96), .75 * g[i])
    small31(c, 536, 1098, 1.62, t); P = TOD31['dusk']; poly(c, [(-60, 1530), (90, 1400), (230, 1284), (330, 1226), (760, 1222), (880, 1300), (1010, 1410), (1140, 1540), (1140, H + 20), (-60, H + 20)]); lgrad(c, 0, 1220, 0, 1700, ((0, P['rock'][1]), (1, '1A1732'))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke()
    b = clamp(sum(g)); wash(c, (.8, .84, 1), .08 * b); vignette(c, .40)
def s_here(c, t, u, d):
    """Right here."""
    q = d * .52; a = ease(ramp(u, q, q + .10)); lk = lambda s: (s * a, lerp(-1, .05, a))
    with Cam(c, lerp(1.0, 1.07, ease(u / d)), 540, 880, dx=3 * math.sin(t * 61)):
        putsky31(c, 'dusk', 1300, glow_=.35 * math.exp(-u * 5)); fur31(c, 300, 1290, 330, 330, 30, 1, 7, rgb(G1), INK, t, 16); collar31(c, 300, 1030, 260, 200, t); doghead31(c, 316, 800, 214, t, 1, look=lk(1), ears=.85, mood='shock'); CAPUP[:] = [.84, .05 * math.sin(t * 11)]; upribbon31(c, 1010, 1190, 420, t, 34); bust(c, 790, 930, 178, t, halo=False, mood='shock', look=lk(-1), hands=((-.98, 1.02), (.98, 1.02)), bends=(-1, 1)); CAPUP[:] = [0, 0]
        [spark31(c, x, y, 74, t, i, .5 + .5 * (int(t * 11 + i) % 2)) for i, (x, y) in enumerate(((186, 560), (452, 556), (790, 545), (1012, 770)))]
    vignette(c, .36)
def s_off(c, t, u, d):
    """Off the ridge, both at once."""
    P = TOD31['dusk']
    with Cam(c, 1.0, 540, 900):
        putsky31(c, 'dusk', 1100, dx=-14, glow_=.25 * math.exp(-((u - .8) * 5) ** 2)); summit31(c, t); q = .20; f = max(0, u - q)
        if u < q: dogsit31(c, 330, 1242 + 14 * ease(u / q), 520, t, 1, mood='shock', look=(1, 0), ears=.6); sit31(c, 690, 1246, 440, t, lift=.8, up=1, mood='shock', look=(-1, 0))
        else:
            b = f; X2 = 690 + b * 1500; Y2 = 1246 - 190 * math.sin(clamp(b / .40) * math.pi) + max(0, X2 - 880) * .30; a = max(0, f - .13) * 1500; X = 330 + a; Y = 1242 - 230 * math.sin(clamp((f - .13) / .46) * math.pi) + max(0, X - 900) * .30
            if f < .13: dogsit31(c, 330, 1242 + 16, 520, t, 1, mood='shock', look=(1, 0), ears=.6)
            elif X < 1500: dogrun31(c, X, Y, 470, t * 21, t, .8, eye='O', stretch=1.3)
            if X2 < 1500: run31(c, X2, Y2, 560, t * 19, t, mood='shock', look=(1, 0))
            [line(c, [(X - 330 - 80 * i, Y - 160 - 60 * i), (X - 470 - 100 * i, Y - 160 - 60 * i)], 9, (1, 1, 1), .5 * clamp(1 - f * 1.4)) for i in range(3) if f > .16]
        g = clamp((u - .6) / .6); [spark31(c, 300 + 90 * i, 1236, 40 + 60 * g, t, i, g * (int(t * 13 + i) % 2)) for i in range(6)]; glow(c, 540, 1210, 380, rgb('8FB8FF'), .45 * g)
    vignette(c, .34)
# ---------------- the strike ----------------
BM = bolt31(690, -60, 548, 1236, 11, 6, .15)
def boom31(c, u, x=540, y=640, size=236, w='BOOM!', rot=-.05): soundword(c, w, x, y, size, PAPER, u, .95, 0, -26, rot, .16, 1, .012)
def s_strike(c, t, u, d):
    f = flash31(u, 0); w = clamp(1 - u / .5)
    with Cam(c, 1.10 + lm(u, 0, 5, .10), 540, 1000, dx=shake(u, 0, 34, 5, 52), dy=shake(u, .01, 26, 5, 44)):
        putsky31(c, 'dusk', 1100, 'night', .35, -14, f * .8, (690, 300)); summit31(c, t, burnt=1 if u > .04 else 0); (poly(c, [(548 + (330 if i % 2 else 235) * math.cos(a), 1262 + (34 if i % 2 else 20) * math.sin(a)) for i, a in enumerate([math.pi * j / 13 for j in range(26)])]), fillc(c, '15131F', .92)) if u > .04 else None; glow(c, 548, 1230, 620, rgb('FFB45C'), .85 * math.exp(-u * 2.6)); drawbolt31(c, BM, 34 * (1 if u < .16 else .5), 1.0 if u < .16 else clamp(1 - (u - .16) / .30)); R = random.Random(5)
        for i in range(20): an = -math.pi * R.uniform(.12, .88); v = R.uniform(700, 1500); x, y = 548 + math.cos(an) * v * u, 1226 + math.sin(an) * v * u + 1500 * u * u; k = R.uniform(10, 26); (poly(c, [(x - k, y), (x, y - k), (x + k, y + k * .2), (x, y + k)]), fill_stroke(c, mt('6A5E78', .9), 6))
        for i in range(9): v = clamp((u - .12 - .03 * i) / 1.2); (puff(c, 548 + (i - 4) * 46 + 60 * v * math.sin(i), 1200 - 420 * v * R.uniform(.5, 1), 40 + 90 * v, (.36, .33, .46), .50 * (1 - v))) if v > 0 else None
        glow(c, 948, 910, 60, rgb('FF9A3C'), .8); path(c, ('M', 930, 926), ('C', 922, 880, 952, 870, 946, 826), ('C', 976, 858, 980, 900, 962, 926), 'Z'); fillc(c, 'FFB03C')
    boom31(c, u - .03); wash(c, (.90, .92, 1), .55 * f * (u < .2)); vignette(c, .36)
def s_sat(c, t, u, d):
    """The rock where they sat. Two places are clean."""
    P = TOD31['dusk']; z = lerp(1.04, 1.16, ease(u / d))
    with Cam(c, z, 540, 850):
        c.rectangle(-300, -300, W + 600, H + 600); lgrad(c, 0, 0, 0, H, ((0, '3A3048'), (.5, '4E4656'), (1, '2A2744'))); c.fill(); R = random.Random(3)
        for i in range(60): x, y = R.uniform(-60, W + 60), R.uniform(180, H); k = 26; line(c, [(x - k * .3, y - k), (x, y), (x + k * .3, y - k * .9)], 6, rgb('8A7A5E'), .45)
        S_ = [(-40, 760), (90, 560), (330, 470), (700, 460), (960, 550), (1110, 760), (1060, 1010), (880, 1180), (520, 1230), (170, 1170), (0, 990)]; poly(c, [(x, y + 60) for x, y in S_]); fillc(c, '2F2A4A'); poly(c, S_); c.set_line_join(cairo.LINE_JOIN_ROUND); lgrad(c, 0, 460, 0, 1230, ((0, 'A89AB0'), (1, '7E7090'))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(16); c.stroke()
        c.save(); poly(c, S_); c.clip(); glow(c, 540, 850, 700, rgb('FF8A3C'), .55 * math.exp(-u * 1.5)); Q = []
        for i in range(52): an = 2 * math.pi * i / 52; q = (R.uniform(400, 560) if i % 2 else R.uniform(300, 350)); Q.append((540 + q * math.cos(an), 850 + q * .60 * math.sin(an)))
        poly(c, Q); fillc(c, '15131F', .55); poly(c, [(540 + (x - 540) * .82, 850 + (y - 850) * .82) for x, y in Q]); fillc(c, '15131F')
        for i in range(26): an = R.uniform(0, 6.28); q = R.uniform(300, 480); x, y = 540 + q * math.cos(an), 850 + q * .6 * math.sin(an); c.new_path(); c.arc(x, y, R.uniform(3, 8), 0, 7); fillc(c, 'FF7A2E', clamp(1.2 - u * .6) * (.5 + .5 * math.sin(t * 9 + i)))
        cl = rgb('B9ABC0'); x, y = 350, 846      # the dog: a round bottom, a tail, two paws
        oval(c, x, y - 14, 118, 92); fillc(c, cl); c.new_path(); c.move_to(x - 84, y - 60); c.curve_to(x - 190, y - 110, x - 214, y + 10, x - 150, y + 26); c.set_source_rgb(*cl); c.set_line_width(38); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); [(oval(c, x + k * 42, y + 118, 30, 24), fillc(c, cl)) for k in (-1, 1)]
        x, y = 722, 850; [(oval(c, x + k * 54, y - 20, 62, 72), fillc(c, cl)) for k in (-1, 1)]; [(rr(c, x + k * 74 - 36, y + 84, 72, 50, 20), fillc(c, cl)) for k in (-1, 1)]      # and he: two cheeks, two boots
        c.restore()
        for i in range(6): v = (t * .34 + i / 6) % 1; X = 250 + 118 * i; c.new_path(); c.move_to(X, 800 - 480 * v); c.curve_to(X + 50 * math.sin(t * 2 + i), 740 - 480 * v, X - 50, 690 - 480 * v, X + 20 * math.sin(i), 620 - 480 * v); c.set_source_rgba(.80, .78, .90, .50 * math.sin(math.pi * v)); c.set_line_width(26); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    vignette(c, .42)
# ---------------- down the hill ----------------
def down31(c, t, k=.4, xd=640, xh=330, sd=390, sh=470, v=950, x0=0.0, rain=.6, dog=True, look=(1, 0), mood='scared', props=None, tufts=1):
    """Both run down the hill in the rain. k: how dark it is already."""
    P = pal31('dusk', 'night', k); putsky31(c, 'dusk', 1000, 'night', k, -(t * 14) % 60); range31(c, 1010, 120, 8, mix(col_(P['far'][1]), col_(P['far'][2]), .5), dx=-(t * 26) % 300 - 150); hill31(c, t, P, v, x0=x0)
    if props: props(c, P)
    if dog: dogrun31(c, xd, onhill(xd) + 6, sd, t * 17, t, .25 * (1 - k), P['lit'], eye='O')
    run31(c, xh, onhill(xh) + 6, sh, t * 14, t, mood=mood, look=look, lit=P['lit']); (rain31(c, t, rain, 150, 5, .34) if rain > .02 else None)
def s_title(c, t, u, d):
    f = flash31(u, .62)
    with Cam(c, lerp(1.0, 1.06, u / d), 540, 1000, dy=210): down31(c, t, .35, rain=.35, sh=430); (drawbolt31(c, bolt31(880, -30, 960, 760, 21), 13, clamp(1 - (u - .62) / .28)) if u > .62 else None)
    wash(c, (.85, .88, 1), .16 * f); wash(c, (.03, .03, .14), .26); (title_words(c, u - .04, 640) if u > .04 else None); vignette(c, .42)
def s_dog(c, t, u, d):
    """He isn't even your dog."""
    q = on(who, 3) - .04; lk = (1, -.1) if u < q else (0, 0)
    with Cam(c, lerp(1.26, 1.32, ease(u / d)), 500, 1010, dy=-40): down31(c, t, .45, xd=690, xh=330, sh=500, mood='calm' if u > q else 'scared', look=lk)
    vignette(c, .36)
def s_alone(c, t, u, d):
    """How it began: somebody sat up there already."""
    c.set_source_rgb(*rgb('1A1838')); c.paint(); z = lerp(1.0, 1.05, ease(u / d)); k = out_back(ramp(u, 0, .16), 1.3)
    with Cam(c, z * lerp(.9, 1, k), 540, 780, rot=-.022):
        rr(c, 82, 342, 916, 900, 34); fillc(c, (0, 0, .05), .4); rr(c, 70, 322, 940, 900, 34); fillc(c, PAPER); c.save(); rr(c, 102, 354, 876, 836, 18); c.clip()
        with Cam(c, .86, 540, 1236, dy=-150):
            putsky31(c, 'dusk', 1100); wash(c, (1, .80, .45), .20); summit31(c, t); x, y, s = 400, 1240, 420; r = s * .215
            fur31(c, x, y - s * .25, s * .28, s * .27, 24, 0, 7, rgb(G1), INK, t, r * .105); a = .30 * math.sin(t * 3); c.save(); c.translate(x + s * .20, y - s * .08); c.rotate(.3 + a); fur31(c, s * .15, 0, s * .17, s * .07, 13, 0, 11, rgb(G3), INK, t, r * .105); c.restore(); dogback31(c, x, y - s * .70, r, t, 1, .14 * ease(ramp(u, .62, .85)), .8)
            h = ease(ramp(u, .22, .55)); c.save(); c.rectangle(-300, -300, 2000, 300 + 1392); c.clip(); bust(c, 860, lerp(1640, 1236, h), 92, t, halo=False, look=(-1, -.2), hands=((-1.1, 1.9), (1.5, lerp(1.8, -.6, h) + .25 * math.sin(t * 15) * h)), bends=(1, 1)); c.restore()
            P = TOD31['dusk']; rock31(c, [(640, 1420), (690, 1352), (820, 1334), (960, 1340), (1060, 1390), (1100, 1520), (640, 1520)], P, 11, 9)
        c.restore(); vg = 0
    vignette(c, .30)
def s_tag(c, t, u, d):
    """No name. Just a little bolt."""
    q1, q2, q3 = on(who, 11) - .05, on(who, 14) + .20, on(who, 18); bob = 12 * math.sin(t * 17); a = .10 * math.sin(t * 9); k = ramp(u, q1, q1 + .22); k2 = ramp(u, q2, q2 + .22); fx = math.cos(math.pi * ease(k)) * math.cos(math.pi * ease(k2)); g = clamp(1 - abs(u - q3 - .08) / .22)
    with Cam(c, lerp(1.0, 1.08, ease(u / d)), 540, 860, dy=bob):
        c.rectangle(-300, -300, W + 600, H + 600); fillc(c, mt(G3, .76)); [fur31(c, 540 + (i % 2 - .5) * 90, 1560 - 250 * i, 900, 420, 46, .12, 20 + i, mt((G2, 'A4AEC9', G1, G1)[min(3, i)], .78), mink(.7), t, 10) for i in range(4)][:0]
        fur31(c, 540, 1500, 860, 700, 60, .10, 21, mt(G1, .78), mink(.7), t, 14); fur31(c, 540, 1320, 520, 620, 44, .10, 22, mt(G2, .82), mink(.7), t, 13); fur31(c, 540, 250, 620, 270, 40, .10, 23, mt(G1, .78), mink(.7), t, 14); rrect_(c, -80, 498, 1240, 104, 40, mt('B4632E', .85), 17, mink(.7)); [(c.new_path(), c.arc(x, 550, 13, 0, 7), fill_stroke(c, mt('E8D2AE', .9), 6, mink(.7))) for x in (110, 260, 820, 970)]
        c.save(); c.translate(540, 596); c.rotate(a); c.new_path(); c.arc(0, 34, 40, 0, 7); c.set_source_rgb(*INK); c.set_line_width(34); c.stroke(); c.new_path(); c.arc(0, 34, 40, 0, 7); c.set_source_rgb(*rgb('C9D2E8')); c.set_line_width(16); c.stroke(); c.save(); c.translate(0, 300); c.scale(fx if abs(fx) > .06 else .06, 1); glow(c, 0, 0, 420, SUN, .35); bolt_(c, 0, 0, 390, SUN, INK, 0, .085); bolt_(c, -4, -2, 250, 'FFD978' if fx > 0 else 'E2A52C', mix(SUN, INK, .35), 0, .04)
        if fx < 0: [line(c, [(-40 + 22 * i, -70 + 30 * i), (10 + 22 * i, -90 + 30 * i)], 6, INK, .28) for i in range(4)]
        c.restore()
        if g > .02: [line(c, [(120 + 26 * g * math.cos(b), 190 + 26 * g * math.sin(b)), (120 + 92 * g * math.cos(b), 190 + 92 * g * math.sin(b))], 13 * g + 2, (1, 1, 1), g) for b in (0, 1.57, 3.14, 4.71)]
        c.restore(); sleeve(c, (1240, 1330), (724 + 60 * a, 1010 + 6 * math.sin(t * 5)), 250, 1)
    rain31(c, t, .45, 60, 8); vignette(c, .40)
def stamp31(c, x, y, s, u):
    """A red cross that lands on it."""
    if u > 0: k = lerp(2.0, 1.0, out_cubic(u / .12)); cross_(c, x, y, s * k, 1.0, clamp(u / .06)) if u < .12 else cross_(c, x, y, s * (1 + lm(u, .12, 14, .08)), 1.0)
def s_tree(c, t, u, d):
    q = on(no, 3) + .06; x = 900 - 260 * u
    with Cam(c, lerp(1.0, 1.04, u / d), 540, 900, dx=shake(u, q, 12, 9)):
        down31(c, t, .60, xd=330, xh=90, sd=300, sh=370, v=500, rain=.7, props=lambda c, P: lonetree31(c, x, onhill(x) + 14, 900, P['lit'], t, 1.4)); stamp31(c, x, 800, 150, u - q)
    vignette(c, .36)
def s_rocks(c, t, u, d):
    q = on(no, 7) + .06; x = 760 - 240 * u
    with Cam(c, lerp(1.0, 1.04, u / d), 540, 900, dx=shake(u, q, 12, 9)):
        down31(c, t, .72, xd=300, xh=70, sd=300, sh=370, v=500, rain=.75, x0=600, props=lambda c, P: overhang31(c, x, onhill(x) + 60, 560, P)); stamp31(c, x + 150, 940, 150, u - q)
    vignette(c, .36)
def s_noplace(c, t, u, d):
    """The whole hill, the storm on it, and at the bottom something yellow."""
    P = TOD31['night']; k = u / d; ev = [(.16, 250, 640, 31), (.62, 640, 760, 35), (1.10, 160, 560, 38), (1.36, 420, 690, 33)]; F = max([flash31(u, a) for a, *_ in ev]); ink = mink(.6)
    with Cam(c, lerp(1.0, 1.10, ease(k)), 760, 1100):
        putsky31(c, 'night', 900, glow_=.28 * F, spot_=(500, 300)); G = lambda x: 560 + .64 * x + 34 * math.sin(x * .011); poly(c, [(x, G(x)) for x in range(-300, W + 301, 30)] + [(W + 300, H + 300), (-300, H + 300)]); lgrad(c, 0, 500, 0, 1500, ((0, mix(rgb('34456A'), (.7, .76, 1), .35 * F)), (1, '0E142C'))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(12); c.stroke(); R = random.Random(12)
        for i in range(60): x = R.uniform(-60, W + 60); y = G(x) + R.uniform(30, 700); q = R.uniform(10, 20); line(c, [(x - q * .3, y - q), (x, y), (x + q * .3, y - q * .9)], 4, rgb('4E6A7E'), .6)
        lonetree31(c, 250, G(250) + 8, 230, .62, t, 1.5); overhang31(c, 520, G(520) + 40, 120, P); cx, cy = 900, G(900) + 26; glow(c, cx, cy - 40, 260, rgb('FFCF7A'), .50); side26(c, cx, cy, 230, 'hatch', YC, .85, inside=1.0)
        a = lerp(330, 700, k); dogrun31(c, a + 64, G(a + 64) + 4, 96, t * 21, t, 0, .75, eye='O'); run31(c, a, G(a) + 4, 126, t * 18, t, mood='scared', lit=.75)
        for a, x, y, sd in ev: v = u - a; (drawbolt31(c, bolt31(x + 90, -60, x, G(x) + 4, sd), 11, 1 if v < .10 else clamp(1 - (v - .10) / .26)), glow(c, x, G(x), 130, rgb('BFD0FF'), .8 * math.exp(-v * 7))) if 0 <= v < .4 else None
    rain31(c, t, .6, 140, 4, .34); vignette(c, .38)
# ---------------- the car ----------------
def carside31(c, x, y, s, t, hatch=0.0, lit=.8, who=None, inside=.6):
    """The yellow car from the side with its back door. hatch: 1 it is up."""
    ink = mink(lit); X = lambda u: x - s / 2 + u * s; Y = lambda v: y + v * s; side26(c, x, y, s, 'hatch', YC, lit, inside=inside, who=who, t=t)
    if hatch > .03: poly(c, [(X(.035), Y(-.15)), (X(.045), Y(-.36)), (X(.115), Y(-.465)), (X(.20), Y(-.485)), (X(.20), Y(-.15))]); fill_stroke(c, mt('2B2646', lit), s * .012, ink)
    if hatch < .03: return
    c.save(); c.translate(X(.205), Y(-.500)); c.rotate(hatch * 1.95); c.scale(s, s); path(c, ('M', .010, -.022), ('L', -.075, -.012), ('C', -.115, .0, -.135, .030, -.150, .075), ('L', -.190, .235), ('L', -.140, .250), ('L', -.098, .095), ('C', -.088, .060, -.070, .040, -.050, .038), ('L', .010, .030), 'Z'); fill_stroke(c, mt(YC, lit), .013, ink); path(c, ('M', -.070, .012), ('C', -.100, .018, -.112, .045, -.122, .080), ('L', -.142, .158), ('L', -.126, .163), ('L', -.104, .085), ('C', -.094, .052, -.084, .040, -.064, .036), 'Z'); fillc(c, mt('9CC8E8', lit)); c.restore()
def s_car(c, t, u, d):
    """A car is: the back door is up, both fly in, and it shuts."""
    q = on(car, 1) - .02; P = TOD31['night']; f1, f2 = ramp(u, .04, .34), ramp(u, .22, .54); sh_ = ease(ramp(u, .52, .66)); z = lerp(1.0, 1.06, ease(u / d))
    with Cam(c, z, 560, 1000, dy=lm(u, .66, 12, 10) * math.sin(u * 60)):
        putsky31(c, 'night', 960, glow_=.30 * flash31(u, .0)); range31(c, 990, 170, 21, col_(P['far'][1])); c.rectangle(-300, 1080, W + 600, H); lgrad(c, 0, 1080, 0, 1600, ((0, '3A5468'), (.3, P['grass'][1]), (1, P['grass'][2]))); c.fill(); R = random.Random(6)
        for i in range(50): x, y = R.uniform(-60, W + 60), 1110 + 640 * R.random() ** 1.4; k = 16 + (y - 1110) * .05; line(c, [(x - k * .3, y - k), (x, y), (x + k * .3, y - k * .9)], 5, rgb('4E6A7E'), .7)
        glow(c, 600, 1000, 620, rgb('FFCF7A'), .30); carside31(c, 600, 1210, 900, t, 1 - sh_, .86, inside=.95, who=lambda c, i, b: (doghead31(c, (b[0] + b[2]) / 2, b[3] - .035, .058, t, ears=.6, mood='happy', tongue=1) if i == 0 else bust(c, (b[0] + b[2]) / 2 - .02, b[3] - .055, .062, t, halo=False, mood='happy', look=(-.5, 0))) if u > .60 else None)
        for f, g in ((f1, 0), (f2, 1)):
            if 0 < f < 1:      # in through the back: everything left of the car, and what one sees through the open door
                A = lambda u: 600 - 450 + u * 900; B = lambda v: 1210 + v * 900; x = lerp(-260, 262 if not g else 150, f); y = lerp(1216, 1150, f) - 230 * math.sin(clamp(f) * math.pi); c.save(); poly(c, [(-400, -200), (A(.10), -200), (A(.115), B(-.465)), (A(.20), B(-.485)), (A(.20), B(-.15)), (A(.035), B(-.15)), (A(.035), 2400), (-400, 2400)]); c.clip(); c.translate(x, y); c.rotate(lerp(-.34, .30, f)); c.scale(lerp(1, .82, f), lerp(1, .82, f)); (dogrun31(c, 0, 0, 400, 1.2, t, 0, .9, eye='O', stretch=1.4) if not g else him29(c, 0, 0, 470, t, 'old', feet=((-.26, .02), (-.18, -.05)), hands=((.20, .02), (.24, .06)), lean=1.05, mood='scared', look=(1, 0))); c.restore()
        (tick_(c, 838, 560, 150 * out_back(ramp(u, .62, .78), 2), 1.0)) if u > .62 else None
    rain31(c, t, .6, 130, 4); vignette(c, .36)
def s_window(c, t, u, d):
    """Windows up. He takes his nose in just in time."""
    q = on(car, 3); k = ease(ramp(u, q - .05, q + .62)); top = lerp(1090, 392, k); back = ease(ramp(u, q + .16, q + .40)); L_ = .84
    with Cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 820):
        c.set_source_rgb(*mt(YC, L_)); c.paint(); lgrad(c, 0, 0, 0, H, ((0, 'FFFFFF', .16), (.3, 'FFFFFF', 0), (1, '3A2A10', .35))); c.paint(); W_ = lambda: rr(c, 92, 376, 896, 740, 96); W_(); fillc(c, '1E1B3C'); c.save(); W_(); c.clip(); rrect_(c, 610, 560, 380, 640, 90, mt('544C80', L_), 16); him_ = dict(halo=False, mood='calm', look=(-.9, .1)); bust(c, 742, 800, 150, t, hands=((-.9, 2.2), None), **him_)
        x = lerp(300, 372, back); y = lerp(820, 838, back); fur31(c, x, y + 420, 250, 300, 28, 0, 7, mt(G1, .9), INK, t, 17); collar31(c, x, y + 206, 230, 180, t, .95); doghead31(c, x, y, 178, t, 0, look=(lerp(-.6, .8, back), lerp(-.2, .3, back)), ears=lerp(.2, .7, back), mood='happy' if back < .5 else 'calm', tongue=1 - back, tilt=lerp(-.12, .05, back))
        c.rectangle(0, top, W, H); fillc(c, 'BFE0FF', .24); poly(c, [(330, 1200), (470, 1200), (760, top), (620, top)]); fillc(c, (1, 1, 1), .14 * k); line(c, [(60, top), (1020, top)], 14, rgb('E8F6FF'), .9)
        R = random.Random(9); [(oval(c, X, Y, w, w * 1.5), c.set_source_rgba(.92, .97, 1, .65), c.fill()) for X, Y, w in [(R.uniform(110, 970), 392 + (R.uniform(0, 700) + t * R.uniform(20, 200)) % 700, R.uniform(4, 10)) for _ in range(40)] if Y > top + 8]
        fg = back * k; oval(c, 336, 900, 90 * fg + .1, 60 * fg + .1); fillc(c, (1, 1, 1), .30 * fg); c.restore(); W_(); c.set_source_rgb(*INK); c.set_line_width(26); c.stroke(); rr(c, 74, 358, 932, 776, 108); c.set_source_rgb(*mix(col_(YC), INK, .25)); c.set_line_width(10); c.stroke(); rrect_(c, 760, 1176, 170, 46, 20, mt('D9A520', L_), 13)
    rain31(c, t, .5, 90, 6); vignette(c, .34)
def hero31(c, x, y, r, t, **k): k.setdefault('halo', False); bust(c, x, y, r, t, **k)
def s_rule(c, t, u, d):
    """One rule. And the last thunder that they hear starts the clock."""
    q = here(T0); f = flash31(u, q); v = u - q; j = lm(u, q, 6, 1.0) if v > 0 else 0; one = ease(ramp(u, on(car, 8) - .12, on(car, 8) + .06)) * (1 - ease(ramp(u, q, q + .12)))
    with Cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 860, dx=10 * j * math.sin(u * 60)):
        cab31(c, t, lambda c, x, y, r: hero31(c, x, y - 40 * j, r, t, mood='shock' if 0 < v < .55 else 'calm', look=(-.9, .1) if v < 0 else (-.9, .9) if v > .5 else (0, -1), hands=((-1.52, lerp(3.2, .62, one)), (1.0, 3.2)) if one > .02 else None, bends=(-1, -1)), lambda c, x, y, s: dogsit31(c, x, y - 50 * j, s, t, .8 * j, mood='shock' if 0 < v < .55 else 'calm', look=(.9, 0) if v < 0 else (1, .9) if v > .5 else (0, -1), ears=lerp(.25, .8, clamp(j * 2)), tilt=.12 * one), .70, .8 * f, timer=1800 if v > .46 else None)
        if one > .5: text(c, '1', 562, 860, 150 * one, SUN, stroke=20)
        if v > .46: p = out_back(ramp(v, .46, .64), 2); [line(c, [(540 + 170 * math.cos(a), 1092 + 100 * math.sin(a)), (540 + (190 + 60 * p) * math.cos(a), 1092 + (116 + 44 * p) * math.sin(a))], 10, SUN, clamp(1.6 - (v - .46) * 3)) for a in [math.pi * i / 6 for i in range(12)]]
    if v > .1: boom31(c, v - .10, 540, 470, 150, 'BOOM')
    vignette(c, .36)
def peek31(c, t, dog=dict(), him=dict(), yd=1090, yh=1080, xd=120, xh=966, rot=0):
    """Two faces that look in from the sides, lit by the clock."""
    f = dict(t=t, look=(1, -.6), ears=.5, mood='calm', lit=.92, tilt=.10); f.update(dog); fur31(c, xd - 40, yd + 290, 220, 240, 26, 0, 7, mt(G1, .8), INK, t, 14); doghead31(c, xd, yd, 158, f.pop('t'), 0, **f); g = dict(look=(-1, -.5), mood='calm', tilt=-.08); g.update(him); bust(c, xh, yh, 138, t, halo=False, hands=(None, None), **g)
def dark31(c, t, glow_=1.0, col=None, rain=1.0):
    """The dark car round the clock."""
    c.set_source_rgb(*rgb('141634')); c.paint(); lgrad(c, 0, 0, 0, H, ((0, '0C1028'), (.55, '20265A'), (1, '12142E'))); c.paint(); glow(c, 540, 700, 860, col or rgb('FF9A3C'), .30 * glow_); R = random.Random(4)
    for i in range(int(46 * rain)): x = R.uniform(0, W); y = (R.uniform(0, H) + t * R.uniform(30, 260)) % H; oval(c, x, y, R.uniform(4, 9), R.uniform(8, 18)); fillc(c, (.75, .85, 1), .16)
def s_thirty(c, t, u, d):
    """Thirty minutes, from the last thunder on."""
    k = out_back(ramp(u, 0, .22), 1.5); s = 1800 - max(0, u - .20)
    dark31(c, t, 1 + .3 * lm(u, 0, 6)); peek31(c, t)
    with Cam(c, lerp(.7, 1, k) * lerp(1, 1.04, u / d), 540, 700): dial31(c, t, s, R_=322)
    vignette(c, .36)
def s_nineteen(c, t, u, d):
    """Eleven quiet minutes. They begin to hope."""
    q = here(t1.t0); s = left(t); h = ease(ramp(u, q + .2, q + .7)); sway = .06 * math.sin(t * 5.2) * h
    with Cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 900):
        cab31(c, t, lambda c, x, y, r: hero31(c, x, y, r, t, mood='happy' if h > .5 else 'calm', look=(-.9, .9), tilt=sway), lambda c, x, y, sz: dogsit31(c, x, y, sz, t, 0, mood='happy' if h > .5 else 'calm', look=(1, .9), ears=lerp(.2, .8, h), tongue=h, tilt=-sway, wag=h), .70, timer=s, rain=lerp(.8, .35, u / d), glow_=.7)
    vignette(c, .36)
CARXY = (330, 1236, 236)
def field31(c, t, P, y=1100, col=None):
    """The meadow at the foot of the mountain."""
    c.rectangle(-300, y, W + 600, H); lgrad(c, 0, y, 0, y + 620, ((0, P['grass'][0]), (.35, P['grass'][1]), (1, P['grass'][2]))); c.fill(); line(c, [(-300, y), (W + 300, y)], 8, mink(P['lit']), .6); R = random.Random(6)
    for i in range(70): x, yy = R.uniform(-200, W + 200), y + 26 + 700 * R.random() ** 1.4; k = 12 + (yy - y) * .05; line(c, [(x - k * .3, yy - k), (x, yy), (x + k * .3, yy - k * .9)], 4 + (yy - y) * .004, mix(col_(P['grass'][0]), (1, 1, 1), .10), .7)
def s_boom1(c, t, u, d, w='BOOM!', seed=41, to=(470, -588)):
    """From outside: the storm is right above the mountain, and there is a small yellow car."""
    f = flash31(u, 0); P = TOD31['night']; x, y, s = CARXY
    with Cam(c, 1.06 + lm(u, 0, 5, .06), 540, 900, dx=shake(u, 0, 20, 6, 50), dy=shake(u, .02, 14, 6, 44)):
        putsky31(c, 'night', 1060, glow_=.75 * f, spot_=(560, 330)); mount31(c, t, P, 1090, flash=f); field31(c, t, P); drawbolt31(c, bolt31(to[0] + 160, -60, to[0] + 60, 1090 + to[1], seed), 24, 1 if u < .16 else clamp(1 - (u - .16) / .30)); glow(c, x, y - 60, 280, rgb('FFCF7A'), .45); side26(c, x, y, s * 1.35, 'hatch', YC, .80, inside=1.0)
    rain31(c, t, .55, 120, 4); boom31(c, u - .05, 560, 690, 230, w); wash(c, (.88, .90, 1), .40 * f * (u < .18)); vignette(c, .36)
def s_back1(c, t, u, d):
    """Start again."""
    q = here(s1.t0); k = ease(ramp(u, q, q + .34)); s = lerp(1138, 1800, k) if u < q + .36 else 1800 - max(0, u - q - .5); e = ease(ramp(u, q + .30, q + .62))
    dark31(c, t); peek31(c, t, dog=dict(ears=lerp(.75, 0, e), mood='shock' if e < .5 else 'sad', look=(1, -.5)), him=dict(mood='shock' if e < .5 else 'tired'), yd=1090 + 26 * e, yh=1080 + 26 * e)
    with Cam(c, 1 + .04 * math.sin(math.pi * k), 540, 700): dial31(c, t, s, R_=322, shake_=math.sin(math.pi * k))
    if 0 < k < 1: c.save(); c.translate(540, 700); c.rotate(-k * 7); [(c.new_path(), c.arc(0, 0, 430, a, a + .5), c.set_source_rgba(1, .9, .6, .7), c.set_line_width(16), c.set_line_cap(cairo.LINE_CAP_ROUND), c.stroke()) for a in (0, 2.1, 4.2)]; c.restore()
    vignette(c, .36)
def hb31(t, **k): return lambda c, x, y, r, l: (CAPUP.__setitem__(0, 0), from_behind(c, x, y + k.get('dy', 0), r, t, lit=max(l, .62), tilt=k.get('tilt', 0)))
def db31(t, **k): return lambda c, x, y, r, l: dogback31(c, x, y + k.get('dy', 0), r, t, max(l, .62), k.get('tilt', 0), k.get('ears', .4))
def s_eleven(c, t, u, d):
    """Again. From where they sit: the rain gets less, the mountain is quiet."""
    k = u / d
    with Cam(c, lerp(1.0, 1.05, ease(k)), 540, 800): out31(c, t, light=0, rain=lerp(.8, .3, k), him=hb31(t, tilt=.05 * math.sin(t * 5)), dog=db31(t, tilt=-.05 * math.sin(t * 5), ears=lerp(.2, .8, k)), timer=left(t))
    vignette(c, .36)
def s_boom2(c, t, u, d):
    """And again, right in front of them."""
    f = flash31(u, 0); j = lm(u, .02, 7, 1)
    with Cam(c, 1.05 + lm(u, 0, 6, .05), 540, 800, dx=shake(u, 0, 18, 6, 50)):
        out31(c, t, light=0, rain=.8, flash=.8 * f, him=hb31(t, dy=-54 * j), dog=db31(t, dy=-60 * j, ears=1), timer=left(B2 - .02))
        c.save(); poly(c, [(150, 44), (930, 44), (1076, 1160), (4, 1160)]); c.clip(); drawbolt31(c, bolt31(360, -20, 520, 420, 52), 22, 1 if u < .16 else clamp(1 - (u - .16) / .28)); c.restore()
    boom31(c, u - .05, 540, 700, 200, 'BOOM!', .05); wash(c, (.88, .90, 1), .34 * f * (u < .18)); vignette(c, .36)
def s_back2(c, t, u, d):
    """Both look at us and say nothing."""
    q = here(s2.t0); s = 1139 - 480 if u < q else lerp(659, 1800, ease(ramp(u, q, q + .20)))
    with Cam(c, lerp(1.10, 1.22, ease(u / d)), 540, 850): cab31(c, t, lambda c, x, y, r: hero31(c, x, y, r, t, mood='tired', look=(0, 0), blink=1 if q + .42 < u < q + .54 else 0), lambda c, x, y, sz: dogsit31(c, x, y, sz, t, 0, mood='flat', look=(0, 0), ears=.05, blink=1 if q + .52 < u < q + .64 else 0), .70, timer=s, rain=.8, glow_=.7)
    vignette(c, .36)
AG = [(.02, 1280, 740, '9:20 PM'), (.44, 1373, 305, '10:53 PM'), (.86, 1476, 122, '12:36 AM')]
def s_again(c, t, u, d):
    """And again, and again, and again: three more hours in one second. NOCLOCK: every strip has its own time."""
    c.set_source_rgb(*rgb('0B0E2A')); c.paint()
    for i, (a, m, s, lab) in enumerate(AG):
        k = out_cubic(ramp(u, a - .02, a + .09)); v = u - a - .19; f = math.exp(-max(0, v) * 9) if v > 0 else 0; y0 = 118 + i * 472; sg = (-1, 1)[i % 2]
        if k <= .01: continue
        c.save(); c.translate(sg * (1 - k) * 1200, 0); rr(c, 30, y0, 1020, 446, 40); c.save(); c.clip(); lgrad(c, 0, y0, 0, y0 + 446, ((0, mix(rgb('10163A'), (.72, .78, 1), .45 * f)), (1, mix(rgb('232A5C'), (.8, .85, 1), .35 * f)))); c.paint(); rain31(c, t + i, .5, 70, i + 3)
        if v > 0: drawbolt31(c, bolt31(520 + 60 * i, y0 - 20, 560 - 70 * i, y0 + 200, 61 + i), 10, clamp(1 - v / .30))
        c.rectangle(0, y0 + 356, W, 200); fillc(c, '1C1F48'); yy = y0 + 262
        if i == 0: fur31(c, 210, yy + 250, 170, 170, 24, 0, 7, rgb(G1), INK, t, 11); doghead31(c, 220, yy, 126, t, .5 * f, mood='shock' if v > 0 else 'happy', look=(1, .4), ears=.7); bust(c, 860, yy + 6, 116, t, halo=False, hands=(None, None), mood='shock' if v > 0 else 'happy', look=(-1, .4))
        elif i == 1: bust(c, 846, yy + 4, 116, t, halo=False, hands=(None, None), mood='cross' if v > 0 else 'tired', look=(-1, .3), tilt=.25); fur31(c, 250, yy + 260, 170, 170, 24, 0, 7, rgb(G1), INK, t, 11); doghead31(c, 236, yy + 18, 126, t, 0, mood='flat', look=(1, .2), ears=0, tilt=-.35)
        else: fur31(c, 566, yy + 270, 175, 180, 24, 0, 7, rgb(G1), INK, t, 11); doghead31(c, 590, yy + 36, 126, t, 0, mood='sad' if v > 0 else 'sleepy', look=(0, .6), ears=0, tilt=.16); bust(c, 806, yy + 22, 116, t, halo=False, hands=(None, None), mood='woozy', look=(0, .8), tilt=-.34)
        x = 540 if i < 2 else 234; phone31(c, x, y0 + 262, 300, s if v < .06 else lerp(s, 1800, ease(ramp(v, .06, .16))), f); text(c, lab, x, y0 + 134, 66, PAPER, stroke=10); c.restore(); rr(c, 30, y0, 1020, 446, 40); c.set_source_rgb(*mix(rgb('FFF6E9'), rgb('9AA6E0'), .35)); c.set_line_width(12); c.stroke(); c.restore()
# ---------------- two in the morning ----------------
def s_2am(c, t, u, d):
    """He sleeps. The dog does not."""
    lk = -1; b = 1 if (1.5 < u < 1.6) else 0; sn = .5 + .5 * math.sin(t * 2.4)
    with Cam(c, lerp(1.12, 1.24, ease(u / d)), 420, 860, dx=60):
        cab31(c, t, lambda c, x, y, r: hero31(c, x + 16, y + 40, r, t, mood='calm', blink=1, talk=.22 + .25 * sn, tilt=.34), lambda c, x, y, sz: dogsit31(c, x, y, sz, t, 0, mood='calm', look=(lk, -.35), ears=.95, tilt=-.10, blink=b), .62, timer=left(t), rain=.25, glow_=.8)
        for i in range(3): v = (t * .45 + i / 3) % 1; (text(c, 'Z', 610 + 50 * v + 20 * math.sin(v * 6), 770 - 260 * v, 40 + 60 * v, rgb('CFD8FF'), stroke=8) if v > .08 else None)
    vignette(c, .42)
def s_light(c, t, u, d):
    """A light on the mountain. It does not move."""
    q = on(light, 7); k = ease(ramp(u, .15, d)); up = ease(ramp(u, on(light, 10), on(light, 10) + .35))
    with Cam(c, lerp(1.0, 1.42, k), 850, 760, dx=-150 * k, dy=60 * k): out31(c, t, light=ease(ramp(u, q - .34, q + .10)), rain=.12, lit=.66, him=hb31(t, dy=lerp(190, 0, up), tilt=.10 * up), dog=db31(t, tilt=.13, ears=1), timer=None)
    vignette(c, .44)
def inner31(c, t, x0, y0, x1, y1, side, lit=.70):
    """A piece of the door from inside: glass with rain, and the handle."""
    q = lambda v: mt(v, lit); lgrad(c, 0, y0, 0, y1, ((0, '101638'), (1, '2A356E'))); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill(); rain31(c, t, .35, 70, side + 5); R = random.Random(side + 8); [(oval(c, R.uniform(x0, x1), y0 + (R.uniform(0, 300) + t * R.uniform(10, 90)) % 300, R.uniform(5, 11), R.uniform(8, 18)), c.set_source_rgba(.85, .92, 1, .5), c.fill()) for _ in range(26)]
    yy = y0 + (y1 - y0) * .54; c.rectangle(x0 - 20, yy, x1 - x0 + 40, y1 - yy + 40); fill_stroke(c, q('4A4470'), 16, mink(lit)); rr(c, x0 - 20, yy - 24, x1 - x0 + 40, 46, 20); fill_stroke(c, q('5E5790'), 14, mink(lit)); return yy
def s_go(c, t, u, d):
    """His paw on the door, and a hand on the other one."""
    q = on(want, 4) - .10; k = out_cubic(ramp(u, .02, .20)); k2 = out_cubic(ramp(u, q, q + .18)); c.set_source_rgb(*rgb('0B0E2A')); c.paint()
    with Cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 820):
        A = [(-60, -60), (1140, -60), (1140, 742), (-60, 852)]; c.save(); poly(c, A); c.clip(); yy = inner31(c, t, -60, 0, 1140, 1010, 0); a = lerp(700, 0, k); ink = mink(.8); fur31(c, 210 - a * .6, 900, 220, 220, 26, 0, 7, mt(G1, .82), ink, t, 15); doghead31(c, 262 - a * .6, 560, 176, t, 0, look=(1, .1), ears=.95, mood='calm', lit=.86); X, Y = 760 - a, yy - 12 + 5 * math.sin(t * 6); line(c, [(300 - a, 1000), (560 - a, 690), (X - 30, Y - 14)], 136, ink); line(c, [(300 - a, 1000), (560 - a, 690), (X - 30, Y - 14)], 102, mt(G1, .86)); oval(c, X, Y - 6, 104, 74); fill_stroke(c, mt(MZ, .86), 16, ink); [line(c, [(X + 38 * j + 10, Y - 6), (X + 43 * j + 12, Y + 54)], 10, ink) for j in (-1, 0, 1)]; [(oval(c, X + 43 * j - 14, Y + 68, 10, 8), fillc(c, ink)) for j in (-1, 0, 1, 2)]; c.restore()
        # the other door is there from the beginning, with nobody at it
        B_ = [(-60, 876), (1140, 766), (1140, H + 60), (-60, H + 60)]; c.save(); poly(c, B_); c.clip(); yy = inner31(c, t, -60, 720, 1140, 1420, 1); c.rectangle(-60, 1400, 1200, 700); fillc(c, mt('4A4470', .70)); hx, hy = 350, yy + 104; pr = ease(ramp(u, q + .25, q + .55)); rrect_(c, hx - 230, hy - 68, 400, 136, 58, mt('2B2F5C', .8), 15, mink(.8)); rrect_(c, hx - 206, hy - 28 + 10 * pr, 330, 58, 27, mt('7C76B8', .86), 13, mink(.8))      # plastic: hands off the metal in a storm
        (bust(c, 856 + 520 * (1 - k2), 1000, 146, t, halo=False, hands=((lerp(-2.4, -3.1, pr), lerp(1.2, 1.46, pr)), None), mood='calm', look=(-1, .5)) if k2 > .01 else None); c.restore(); line(c, [(-60, 864), (1140, 754)], 40, INK); line(c, [(-60, 864), (1140, 754)], 18, PAPER)
    vignette(c, .34)
def s_four(c, t, u, d):
    """Four minutes. Both of them stop breathing."""
    s = left(t); k = ease(u / d); dark31(c, t, .8, tcol(s), .5); peek31(c, t, dog=dict(ears=1, look=(1, -.6)), him=dict(look=(-1, -.6)), xd=150 + 30 * k, xh=936 - 30 * k)
    with Cam(c, lerp(1.0, 1.08, k) + .012 * math.sin(t * 13), 540, 700): dial31(c, t, s, R_=322)
    vignette(c, .40)
def seat31(t):
    """Who sits in the truck: a man with a wide hat, and beside him somebody with a lamp. One sees it for a moment."""
    def g(c, i, b):
        x, y, w = (b[0] + b[2]) / 2, b[3], b[2] - b[0]; q = (.05, .05, .14)
        if i == 0 and w > .05:
            xx = b[0] + w * .30; oval(c, xx, y - .05, .036, .042); fillc(c, q); oval(c, xx, y - .085, .066, .013); fillc(c, q); rr(c, xx - .028, y - .12, .056, .04, .015); fillc(c, q); xx = b[0] + w * .74; oval(c, xx, y - .056, .032, .040); fillc(c, q); glow(c, xx + .03, y - .03, .10, SUN_L, .9)
    return g
def s_flash3(c, t, u, d):
    """The flash shows for a moment what the light stands in."""
    f = flash31(u, 0); j = lm(u, .02, 7, 1); sh_ = clamp(1 - max(0, u - .10) / .30)
    with Cam(c, 1.60 + lm(u, 0, 6, .05), 860, 740, dx=-210 + shake(u, 0, 16, 6, 50), dy=60):
        out31(c, t, light=1, truck=0, rain=.7, flash=.75 * f, him=hb31(t, dy=-50 * j), dog=db31(t, dy=-50 * j, ears=1), timer=None, lit=.66)
        if sh_ > .02: c.push_group(); side26(c, TRK[0] - 6, 1010 + TRK[1] + 18, 206, 'pickup', '3E8F9E', lit=.9, inside=1.0, who=seat31(t), t=t); c.pop_group_to_source(); c.paint_with_alpha(sh_); far_light(c, TRK[0] + 14, 1010 + TRK[1] - 48, .50, t, 1)
    boom31(c, u - .06, 400, 560, 180, 'BOOM!'); wash(c, (.88, .90, 1), .30 * f * (u < .18)); vignette(c, .40)
def s_back3(c, t, u, d):
    """Start again. Nobody opens a door. The dog puts his head on his shoulder."""
    q = here(s3.t0); s = lerp(237, 1800, ease(ramp(u, q, q + .30))); k = ease(ramp(u, q + .42, q + .92))
    with Cam(c, lerp(1.06, 1.20, ease(u / d)), 620, 880): cab31(c, t, lambda c, x, y, r: hero31(c, x + 10 * k, y, r, t, mood='sad' if u < q + .5 else 'calm', look=(-1, .55), tilt=-.10 * k), lambda c, x, y, sz: dogsit31(c, x + 232 * k, y + 22 * k, sz, t, 0, mood='sad' if k < .9 else 'sleepy', look=(.6, .6 - .4 * k), ears=.05, tilt=.42 * k), .68, timer=s, rain=.7, glow_=.7)
    vignette(c, .38)
# ---------------- before dawn ----------------
def s_calm(c, t, u, d):
    """The storm goes away. Stars, a small car, and the light that is still there."""
    q = on(calm, 4); k = ease(ramp(u, .0, q + .1)); P = pal31('night', 'late', k); x, y, s = CARXY
    with Cam(c, lerp(1.12, 1.0, ease(u / d)), 540, 900):
        putsky31(c, 'night', 1060, 'late', k, -260 * k * (1 - k) * 0, .0); mount31(c, t, P, 1090, light=1.0); field31(c, t, P); glow(c, x, y - 60, 250, rgb('FFCF7A'), .30); side26(c, x, y, s * 1.35, 'hatch', YC, lerp(.66, .84, k), inside=.75); rain31(c, t, .55 * (1 - k), 120, 4)
        R = random.Random(2)
        for i in range(12): X, Y = R.uniform(480, 1060), R.uniform(1180, 1420); a = .5 + .5 * math.sin(t * 2 + i); (glow(c, X, Y, 26, rgb('E9F7A0'), .8 * k * a), c.new_path(), c.arc(X, Y, 5, 0, 7), fillc(c, 'FBFFD0', k * a))
    vignette(c, .34)
def dawnbg31(c, t, k):
    """The windshield from inside while it gets light."""
    A, B = TOD31['late'], TOD31['dawn']; putsky31(c, 'late', 1300, 'dawn', k); glow(c, 300, 1150, 900, rgb('FFC27A'), .55 * k); R = random.Random(4)
    for i in range(40): x, y = R.uniform(0, W), R.uniform(300, 1300); r = R.uniform(5, 12); oval(c, x, y + 2 * math.sin(t + i), r, r * 1.3); c.set_source_rgba(1, 1, 1, .30 + .30 * k * (.5 + .5 * math.sin(t * 3 + i))); c.fill()
def s_count(c, t, u, d):
    """Twenty. Ten. Zero."""
    s = left(t); z = on(calm, 7); k = ease(ramp(u, 0, z)); v = u - z; SUNNY[0] = .45 * k; dawnbg31(c, t, k); h = clamp(1 - s / 1100)
    peek31(c, t, dog=dict(ears=lerp(.4, 1, h), mood='happy' if v > .06 else 'calm', look=(1, -.6), tongue=1 if v > .06 else 0, lit=.96), him=dict(mood='happy' if v > .06 else 'calm', look=(-1, -.6)), yd=1090 - 24 * h, yh=1080 - 24 * h, xd=130, xh=956)
    with Cam(c, 1 + lm(u, z, 7, .13), 540, 700): dial31(c, t, s, R_=322)
    if v > 0: [line(c, [(540 + (420 + 260 * out_cubic(v / .5)) * math.cos(a), 700 + (420 + 260 * out_cubic(v / .5)) * math.sin(a)), (540 + (470 + 300 * out_cubic(v / .5)) * math.cos(a), 700 + (470 + 300 * out_cubic(v / .5)) * math.sin(a))], 14, SUN_L, clamp(1 - v / .5)) for a in [math.pi * i / 9 for i in range(18)]]
    vignette(c, .26)
def s_door(c, t, u, d):
    """The door opens, and there is a meadow."""
    q = on(open_, 1); k = ease(ramp(u, q, q + .62)); SUNNY[0] = .45 + .55 * k; e = lerp(20, 760, k); ink = mink(.55)
    c.save(); meadow31(c, t, 860, road=1.0, truck=0, sun=(210, 0)); c.restore(); wash(c, (1, .98, .88), .55 * k * (1 - ease(ramp(u, q + .35, q + .95))))
    c.set_source_rgb(*rgb('1C1D42')); x0, x1 = 540 - e * .72, 540 + e * .72; poly(c, [(-40, -40), (x0 + 30, -40), (x0 + 30, 250), (x0, 420), (x0, 1230), (x0 + 60, 1330), (x0 + 60, H + 40), (-40, H + 40)]); fill_stroke(c, rgb('2A2B5A'), 18, ink); poly(c, [(W + 40, -40), (x1 - 30, -40), (x1 - 30, 250), (x1, 420), (x1, 1230), (x1 - 60, 1330), (x1 - 60, H + 40), (W + 40, H + 40)]); fill_stroke(c, rgb('3A3B70'), 18, ink)
    yt = lerp(900, 0, k); (c.rectangle(-40, -40, W + 80, 40 + yt * .0), c.new_path())
    dogback31(c, 330 - 60 * k, 1050, 138, t, lerp(.62, .92, k), .06 * math.sin(t * 9) * k, lerp(.5, 1, k)); CAPUP[:] = [0, 0]; from_behind(c, 760 + 40 * k, 1010, 140, t, lit=lerp(.62, .95, k))
    vignette(c, .30)
def s_more(c, t, u, d):
    """One boot and one paw, just above the grass. And they stop there."""
    SUNNY[0] = 1; q1, q2 = on(open_, 5), on(open_, 7); dn = ease(ramp(u, .0, q1 + .22)); fr = u > q1 + .22; tr = 3 * math.sin(t * 44) * (1 if u > q2 + .2 else 0); z = lerp(1.0, 1.10, ease(u / d)); P = TOD31['dawn']
    with Cam(c, z, 540, 1040):
        putsky31(c, 'dawn', 900); glow(c, 900, 700, 700, SUN_L, .5); range31(c, 900, 150, 15, col_(P['far'][0])); range31(c, 930, 110, 18, col_(P['far'][1])); c.rectangle(-300, 940, W + 600, H); lgrad(c, 0, 940, 0, 1700, ((0, P['grass'][0]), (.35, P['grass'][1]), (1, P['grass'][2]))); c.fill(); R = random.Random(5)
        for i in range(60): x, y = R.uniform(-60, W + 60), R.uniform(980, 1300); k = 26 + (y - 980) * .12; sw = 4 * math.sin(t * 2 + i); line(c, [(x - k * .3 + sw, y - k), (x, y), (x + k * .3 + sw, y - k * .9)], 6, mix(rgb('E8F08A'), rgb('8CB25A'), R.random()), .85)
        path(c, ('M', -200, 300), ('L', 1300, 300), ('L', 1300, 640), ('C', 900, 690, 300, 690, -200, 640), 'Z'); fill_stroke(c, rgb(YC), 20); rrect_(c, -200, 596, 1500, 62, 24, rgb('2B2F5C'), 16); c.rectangle(-300, -300, W + 600, 620); fillc(c, '1E1B3C'); line(c, [(-200, 322), (1300, 322)], 18, INK)
        y1 = lerp(620, 1042, dn) + tr; y2 = lerp(600, 1060, ease(ramp(u, .10, q1 + .30))) - tr
        line(c, [(760, 200), (752, 620), (748, y1 - 190)], 176, INK); line(c, [(760, 200), (752, 620), (748, y1 - 190)], 138, rgb('3A3F70')); boot29(c, 742, y1, 300, 1.0, 1.0, 1, -.10 * (1 - dn) + .002 * tr, 'ribbon', 0, t)
        fur31(c, 326, (180 + y2 - 60) / 2, 84, (y2 - 60 - 180) / 2 + 10, 34, .02, 7, rgb(G1), INK, t, 16, 0, .10); [line(c, [(300 + 22 * i, y2 - 520 + 120 * i), (316 + 20 * i, y2 - 462 + 120 * i)], 11, rgb(G3)) for i in range(3)]; oval(c, 336, y2 - 30, 100, 66); fill_stroke(c, rgb(MZ), 16); [line(c, [(336 + 36 * j + 6, y2 - 34), (336 + 40 * j + 8, y2 + 24)], 10, INK) for j in (-1, 0, 1)]
        for i in range(34): x = -40 + i * 36; h = R.uniform(120, 210); sw = 8 * math.sin(t * 2 + i); line(c, [(x, 1420), (x + 10 + sw * .5, 1420 - h * .6), (x + 24 * math.sin(i) + sw, 1420 - h - 60)], 15, mix(rgb('B8D060'), rgb('6A9A52'), R.random()))
        for i, (x, y, col) in enumerate(((110, 1170, 'FFF6E9'), (560, 1150, 'F2578A'), (985, 1160, '9A78E0'), (440, 1210, 'FFC23D'))): sw = 6 * math.sin(t * 2 + i); line(c, [(x, y + 150), (x + sw, y)], 11, rgb('4E8458')); [(c.new_path(), c.arc(x + sw + 26 * math.cos(b), y + 26 * math.sin(b), 20, 0, 7), fill_stroke(c, rgb(col), 6)) for b in (0, 1.26, 2.51, 3.77, 5.03)]; c.new_path(); c.arc(x + sw, y, 15, 0, 7); fill_stroke(c, SUN if col != 'FFC23D' else rgb('B4632E'), 6)
    vignette(c, .28)
# ---------------- his name ----------------
def truck31(c, x, y, s, t=0.0, facing=1, ribbon=True, who=None):
    """The old truck, with a red ribbon on its mirror."""
    c.save(); c.translate(x, y); c.scale(facing, 1); side26(c, 0, 0, s, 'pickup', '3E8F9E', lit=1.0, inside=.12, who=who, t=t); mx, my = s * .215, -s * .335; line(c, [(mx - s * .03, my + s * .035), (mx + s * .012, my + s * .005)], s * .022, INK); rrect_(c, mx - s * .002, my - s * .045, s * .040, s * .066, s * .012, rgb('C9D2E8'), s * .012); c.restore()
    if ribbon: bow(c, x + facing * (mx + s * .012), y + my + s * .036, s * .095, t, .5)
def s_call(c, t, u, d):
    """Far away on the road: a truck, an old man, and what he shouts."""
    SUNNY[0] = 1; q = here(call.t0); k = ease(u / d); v = u - q; w = .5 + .5 * math.sin(t * 9)
    with Cam(c, lerp(1.0, 1.14, k), 640, 980):
        meadow31(c, t, 860, road=1.0, truck=0, sun=(190, 0)); poly(c, [(470, 950), (760, 930), (1500, 1190), (1500, 1380), (1000, 1200)]); fillc(c, 'E8D2AE', .9); truck31(c, 868, 1100, 470, t, -1); waltfar31(c, 552, 1128, 300, t, hands=((-.05, -.17 if v > -.1 else .1), (.15, -.17 if v > -.1 else .1)), facing=-1)
        if v > 0: [(c.new_path(), c.arc(530, 872, 70 + 300 * p, math.pi * .82, math.pi * 1.24), c.set_source_rgba(1, 1, 1, .8 * (1 - p)), c.set_line_width(13), c.set_line_cap(cairo.LINE_CAP_ROUND), c.stroke()) for p in [v * 1.5 - i * .24 for i in range(3)] if 0 < p < 1]
    if v > 0:
        g = out_back(ramp(v, 0, .20), 1.9); c.save(); c.translate(540, 1346); c.rotate(-.035); c.scale(g, g); text(c, 'THUNDER!', 0, 56, 196, SUN, stroke=30); c.restore()
    vignette(c, .24)
def s_name(c, t, u, d):
    """Up go the ears. He looks at the dog, the dog looks at nothing else."""
    SUNNY[0] = 1; q = here(name.t0); k = out_back(ramp(u, .02, .18), 2.4); h = u > q + .28; go = ramp(u, d - .24, d); y = 800 - 60 * k - 1500 * go ** 2
    with Cam(c, lerp(1.0, 1.06, ease(u / d)), 460, 860):
        meadow31(c, t, 940, truck=0, road=0, sun=(880, -60)); hero31(c, 836, 960, 150, t, mood='shock' if u < q + .30 else 'happy', look=(-1, -.3), hands=(None, None)); x = 360 - 380 * go ** 2
        fur31(c, x, y + 520, 330, 380, 30, .10, 7, rgb(G1), INK, t, 18); fur31(c, x, y + 390, 210, 230, 20, .10, 9, rgb(G2), INK, t, 14); collar31(c, x, y + 250, 290, 218, t, 1, .2 * math.sin(t * 13)); doghead31(c, x, y, 218, t, .16 * (1 - ramp(u, .3, .8)), look=(-.8, -.3), ears=1.05 * k, mood='happy' if h else 'shock', tongue=1 if h else 0, tilt=.10 * math.sin(t * 11) * (1 if h else 0))
        [line(c, [(x + 330 * math.cos(a), y - 60 + 330 * math.sin(a)), (x + (380 + 40 * k) * math.cos(a), y - 60 + (380 + 40 * k) * math.sin(a))], 14, SUN_L, clamp(1.4 - u * 2.4)) for a in (-2.5, -2.05, -1.57, -1.09, -.64)]
    vignette(c, .26)
def s_reunion(c, t, u, d):
    """As fast as a dog can."""
    SUNNY[0] = 1; q = d * .52; f = clamp(u / q); v = u - q; P = TOD31['dawn']
    with Cam(c, lerp(1.0, 1.06, ease(u / d)), 640, 1000, dx=shake(u, q + .03, 12, 7)):
        meadow31(c, t, 860, truck=0, road=1, sun=(200, 0)); truck31(c, 930, 1080, 420, t, -1); h = lm(u, q, 3, 1) if v > 0 else 0; X, Y = 700 + 40 * min(1, max(0, v) * 4), 1012 + 24 * min(1, max(0, v) * 4)
        if v < 0:
            walt31(c, X, Y, 104, t, look=(-1, .2), hands=((-1.9, .7), (1.7, .4)), bends=(-1, 1), talk=.5); x = lerp(-300, 440, f); y = 1290 - (190 * math.sin(clamp((f - .5) / .5) * math.pi * .5) if f > .5 else 0); dogrun31(c, x, y, 430, t * 24, t, 0, 1, ears=.2, stretch=1.35)
            [line(c, [(x - 260 - 70 * i, y - 150 - 50 * i), (x - 400 - 90 * i, y - 150 - 50 * i)], 9, (1, 1, 1), .6) for i in range(3)]; [(puff(c, x - 180 - 60 * i, y - 10, 22 + 12 * i, (.95, .92, .80), .5 - .12 * i)) for i in range(3)]
        else:
            tl = .10 * math.sin(t * 15); walt31(c, X, Y, 104, t, look=(-.6, -.2), happy=1, blink=1, tilt=.16 + tl * .4, hands=None); fur31(c, X - 150, Y + 220, 150, 210, 26, .06, 7, rgb(G1), INK, t, 11); collar31(c, X - 130, Y + 66, 130, 104, t); doghead31(c, X - 128, Y - 24, 104, t, 0, look=(1, -.2), ears=.35, mood='happy', tongue=1, tilt=.22 + tl)
            for k_, p in ((-1, (X - 230, Y + 250)), (1, (X + 20, Y + 280))): sleeve(c, (X + k_ * 100, Y + 180), p, 104, -k_, rgb('C8463E'), rgb('F0B994'))
            for i in range(10): a = math.pi * (1.05 + .09 * i); r_ = 200 + 420 * v; x, y = X - 60 + r_ * math.cos(a), Y + 60 + r_ * math.sin(a) + 420 * v * v; [(c.new_path(), c.arc(x + 11 * math.cos(b), y + 11 * math.sin(b), 9, 0, 7), fillc(c, ('FFF6E9', 'F2578A', 'FFC23D')[i % 3])) for b in (0, 1.26, 2.51, 3.77, 5.03)]
    vignette(c, .26)
def talk31(l, t): return .35 + .65 * abs(math.sin(t * 13 + .6 * math.sin(t * 5))) if any(a - .02 < t < b for _, a, b in l.words) else 0
def s_walt(c, t, u, d):
    """Walt, and what he has to tell. On the mirror of his truck there is a red ribbon."""
    SUNNY[0] = 1; q = on(walt, 6)
    with Cam(c, lerp(1.0, 1.07, ease(u / d)), 560, 900):
        meadow31(c, t, 860, truck=0, road=0, sun=(120, -40)); truck31(c, 850, 1230, 1150, t, -1); x, y, r = 330, 830, 142
        walt31(c, x, y, r, t, look=(.9, .05) if not q < u < q + .55 else (1, -.5), talk=talk31(walt, t), blink=1 if .62 < u < .72 else 0, tilt=.03 * math.sin(t * 5), hands=((1.1, 3.0), None), bends=(-1, 1)); lk = .07 * math.sin(t * 16); xx, yy = x + 236, y + 246; fur31(c, xx + 10, yy + 300, 190, 240, 26, 0, 7, rgb(G1), INK, t, 14); collar31(c, xx, yy + 136, 170, 134, t); doghead31(c, xx, yy, 134, t, 0, look=(-.9, -.7), ears=.25, mood='happy', tongue=1, tilt=-.16 + lk)
    vignette(c, .26)
def s_said(c, t, u, d):
    """The other door of the truck. A ribbon, and somebody without boots has walked away."""
    SUNNY[0] = 1; q = on(walt, 14) - .10; k = ease(ramp(u, .30, q + .30))
    with Cam(c, lerp(1.24, 1.20, k), 540, 880, dx=lerp(150, 10, k), dy=lerp(120, -300, k)):
        c.rectangle(-300, -300, W + 600, 2600); lgrad(c, 0, 1130, 0, 1900, ((0, 'E3CBA4'), (1, 'B98F74'))); c.fill(); c.rectangle(-300, -400, W + 600, 1200); fillc(c, 'BFD8F4'); R = random.Random(4)
        for i in range(70): x, y = R.uniform(-100, W + 100), R.uniform(1200, 1800); oval(c, x, y, R.uniform(5, 14), R.uniform(4, 9)); fillc(c, 'A07A66', .5)
        c.rectangle(-300, 610, W + 600, 480); fillc(c, '3E8F9E'); c.rectangle(-300, 960, W + 600, 130); fillc(c, '2F6F80'); line(c, [(-300, 1090), (W + 300, 1090)], 26, INK); path(c, ('M', 40, 610), ('C', 80, 420, 150, 300, 300, 250), ('L', 900, 250), ('L', 900, 610), 'Z'); fill_stroke(c, rgb('3E8F9E'), 20); poly(c, [(130, 600), (196, 420), (320, 306), (846, 306), (846, 600)]); fill_stroke(c, rgb('24324F'), 16); poly(c, [(430, 306), (520, 306), (330, 600), (240, 600)]); fillc(c, (1, 1, 1), .16)
        rrect_(c, 560, 420, 210, 190, 40, rgb('6A5A78'), 14); line(c, [(-300, 610), (W + 300, 610)], 20, INK); line(c, [(150, 620), (170, 1080)], 11, INK); line(c, [(880, 620), (880, 1080)], 11, INK); rrect_(c, 740, 690, 100, 30, 14, rgb('C9D2E8'), 11); line(c, [(120, 600), (60, 560)], 34, INK); rrect_(c, -70, 430, 150, 190, 40, rgb('C9D2E8'), 17); rrect_(c, -44, 456, 98, 138, 26, rgb('9CC8E8'), 9); bow(c, 92, 604, 250, t, .5)
        for i in range(7): sd = (-1, 1)[i % 2]; x = 470 + 74 * i + 30 * sd; y = 1215 + 50 * i - 22 * sd; print29(c, x, y, 104 + 7 * i, 2.15, sd, dict(dark='6A4A44'), .95 * ease(ramp(u, .30 + .06 * i, .50 + .06 * i)) if False else .95)
    vignette(c, .28)
def s_you(c, t, u, d):
    """You never told anybody. The mountain is empty."""
    SUNNY[0] = 1; q = on(you, 3); lk = ease(ramp(u, q - .30, q + .05))
    with Cam(c, lerp(1.02, 1.12, ease(u / d)), 420, 860):
        meadow31(c, t, 900, truck=0, road=1.0, sun=(120, 40)); hero31(c, 380, 900, 176, t, mood='calm', look=(lerp(-.9, 1, lk), lerp(.1, -.75, lk)), blink=1 if q - .22 < u < q - .12 else 0, tilt=.05 * lk, hands=(None, None))
    vignette(c, .28)
def thermos31(c, x, y, s, rot=0.0, pour=0.0, ty=0.0):
    """A steel bottle with a red cup. pour: how far the coffee runs down, to ty."""
    c.save(); c.translate(x, y); c.rotate(rot); rrect_(c, -s * .17, -s * .5, s * .34, s, s * .09, rgb('8FA0B8'), s * .05); rrect_(c, -s * .17, -s * .02, s * .34, s * .18, s * .02, rgb('3E8F9E'), s * .04); rrect_(c, -s * .10, -s * .66, s * .20, s * .18, s * .04, rgb('C9D2E8'), s * .045); rr(c, -s * .11, -s * .40, s * .05, s * .32, s * .02); fillc(c, (1, 1, 1), .5); c.restore(); mx, my = x + s * .62 * math.sin(rot), y - s * .62 * math.cos(rot)
    if pour > .02: line(c, [(mx, my), (mx - s * .02, lerp(my, ty, pour))], s * .10, INK); line(c, [(mx, my), (mx - s * .02, lerp(my, ty, pour))], s * .055, rgb('7A4A2E'))
def s_set(c, t, u, d):
    """He sets the clock again, between three cups."""
    SUNNY[0] = 1; q1, q2 = on(end, 0) + .06, on(end, 5); s = lerp(0, 1800, ease(ramp(u, q1, q1 + .42))) if u < q2 + .3 else 1800 - (u - q2 - .3)
    with Cam(c, lerp(1.0, 1.08, ease(u / d)), 540, 900):
        meadow31(c, t, 640, truck=0, road=1, sun=(180, 60)); c.rectangle(-300, 1000, W + 600, 1400); lgrad(c, 0, 1000, 0, 1500, ((0, '5E5790'), (1, '3A3458'))); c.fill(); line(c, [(-300, 1000), (W + 300, 1000)], 18, INK); [line(c, [(x, 1010), (x * 1.5 - 270, 1500)], 7, INK, .25) for x in range(-200, 1300, 110)]; rrect_(c, -300, 1420, W + 600, 90, 30, rgb('5A6080'), 18)
        fur31(c, 540, 1010, 270, 200, 28, 0, 7, rgb(G1), INK, t, 15) if False else None; doghead31(c, 540, 700, 150, t, 0, look=(0, 1.1), ears=.55, mood='calm', tilt=.05 * math.sin(t * 3)); fur31(c, 540, 960, 180, 120, 24, 0, 9, rgb(G2), INK, t, 13); collar31(c, 540, 846, 176, 150, t)
        c.rectangle(-300, 1004, W + 600, 60); fillc(c, '5E5790'); line(c, [(-300, 1000), (W + 300, 1000)], 16, INK); phone31(c, 540, 1100, 470, s); mug30(c, 176, 1090, 150, t, 1, 'E4574B'); mug30(c, 916, 1096, 150, t + .4, 1, '4FA6E8'); mug30(c, 330, 1000, 0.1, t, 1) if False else None
        p = ramp(u, q1 - .16, q1 + .02) * (1 - ramp(u, q1 + .60, q1 + .85)); (sleeve(c, (1260, 1500), (lerp(1200, 716, p), lerp(1400, 1150, p)), 170, 1) if p > .02 else None)
    vignette(c, .28)
def waltback31(c, x, y, r, t=0.0, hand=None):
    """Walt from behind: checks, braces that cross, and the hat."""
    torso30(c, x, y, r, 'C8463E'); c.save(); path(c, ('M', x - r * 1.30, y + r * 9), ('C', x - r * 1.34, y + r * 1.9, x - r * 1.10, y + r * 1.12, x, y + r * .98), ('C', x + r * 1.10, y + r * 1.12, x + r * 1.34, y + r * 1.9, x + r * 1.30, y + r * 9), 'Z'); c.clip(); [line(c, [(x - r * 1.4, y + r * (1.6 + .62 * i)), (x + r * 1.4, y + r * (1.6 + .62 * i))], r * .11, INK, .28) for i in range(12)]; [line(c, [(x + r * (-1.05 + .52 * i), y + r), (x + r * (-1.05 + .52 * i), y + r * 9)], r * .11, INK, .28) for i in range(5)]; [line(c, [(x + k * r * .62, y + r * 1.1), (x - k * r * .30, y + r * 5)], r * .20, rgb('5A6488')) for k in (-1, 1)]; c.restore()
    if hand: sleeve(c, (x + r * .98, y + r * 1.85), hand, r, -1, rgb('C8463E'), rgb('F0B994'))
    c.save(); c.translate(x, y); [(c.new_path(), c.arc(k * r * .99, r * .08, r * .20, 0, 7), fill_stroke(c, rgb('E9A884'), r * .10)) for k in (-1, 1)]; c.new_path(); c.arc(0, 0, r, 0, 7); fill_stroke(c, rgb('E9A884'), r * .115); path(c, ('M', -r * .92, -r * .30), ('C', -r * 1.0, r * .5, -r * .5, r * .82, 0, r * .80), ('C', r * .5, r * .82, r * 1.0, r * .5, r * .92, -r * .30), 'Z'); fill_stroke(c, rgb('F4F1EA'), r * .09); path(c, ('M', -r * .84, -r * .52), ('C', -r * .92, -r * 1.36, -r * .52, -r * 1.62, 0, -r * 1.44), ('C', r * .52, -r * 1.62, r * .92, -r * 1.36, r * .84, -r * .52), 'Z'); fill_stroke(c, rgb('E2C07A'), r * .115); line(c, [(-r * .82, -r * .70), (r * .82, -r * .70)], r * .20, rgb('8A5A3C')); path(c, ('M', -r * 1.72, -r * .46), ('C', -r * 1.0, -r * .70, r * 1.0, -r * .70, r * 1.72, -r * .46), ('C', r * 1.1, -r * .16, -r * 1.1, -r * .16, -r * 1.72, -r * .46), 'Z'); fill_stroke(c, rgb('EACB88'), r * .115); c.restore()
def s_last(c, t, u, d):
    """The same mountain they looked at all night. Three backs, two cups, one tail."""
    SUNNY[0] = 1; k = ease(u / d); hz = 900
    with Cam(c, lerp(1.0, 1.05, k), 540, 860):
        meadow31(c, t, hz, truck=0, road=1.0, sun=(210, 0), flowers=1)
        dogback31(c, 540, 846, 118, t, 1, .06 * math.sin(t * 1.7), .75); w = math.sin(t * 13); c.save(); c.translate(540, 1300); c.rotate(.42 * w); fur31(c, 0, -120, 44, 132, 20, 0, 11, rgb(G3), INK, t, 13); c.restore(); CAPUP[:] = [0, 0]; h = (.5 + .5 * math.sin(t * 1.3 + 1)); mug30(c, 74, 1000 - 70 * h, 80, t, 1, 'E4574B'); from_behind(c, 236, 850, 122, t, hands=((-1.02, 1.42 - .55 * h), None), bends=(1, 1)); mug30(c, 1000, 1000 - 20, 80, t + .5, 1, '4FA6E8'); waltback31(c, 842, 850, 116, t, hand=(976, 1010)); bow(c, 236 + 70, 850 + 180, 76, t, .4)
        ink = mink(.7); F_ = [(-300, -300), (W + 300, -300), (W + 300, H + 300), (-300, H + 300)]; c.new_path(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.move_to(*F_[0]); [c.line_to(*p) for p in F_[1:]]; c.close_path(); c.new_sub_path(); path_ = [(24, 1290), (24, 420), (110, 300), (970, 300), (1056, 420), (1056, 1290)]; c.move_to(*path_[0]); [c.line_to(*p) for p in path_[1:]]; c.close_path(); c.set_source_rgb(*rgb('232450')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(20); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); c.set_fill_rule(cairo.FILL_RULE_WINDING); rrect_(c, -100, 1290, 1280, 60, 24, rgb('3A3B70'), 16)
    vignette(c, .24)
SHOTS = [(0, s_hair), (hook.at(8) - .06, s_nowind), (run.t0 - .05, s_above), (run.at(7) - .05, s_here), (run.at(9) - .04, s_off), (run.t1 + .20, s_strike), (sat.t0 - .10, s_sat), (title.t0 - .08, s_title), (who.t0 - .06, s_dog), (who.at(5) - .05, s_alone), (who.at(10) - .05, s_tag), (no.t0 - .05, s_tree), (no.at(4) - .05, s_rocks), (no.at(8) - .06, s_noplace), (car.t0 - .06, s_car), (car.at(3) - .05, s_window), (car.at(5) - .05, s_rule), (car.at(14) - .04, s_thirty), (car.t1 + .20, s_nineteen), (B1, s_boom1), (s1.t0 - .08, s_back1), (s1.t1 + .10, s_eleven), (B2, s_boom2), (s2.t0 - .08, s_back2), (s2.t1 + .04, s_again), (light.t0 - .08, s_2am), (light.at(5) - .06, s_light), (want.t0 - .06, s_go), (want.at(8) - .05, s_four), (B3, s_flash3), (s3.t0 - .08, s_back3), (s3.t1 + .36, s_calm), (calm.at(5) - .30, s_count), (calm.t1 + .30, s_door), (open_.at(4) - .06, s_more), (call.t0 - .04, s_call), (name.t0 - .10, s_name), (name.t1 + .12, s_reunion), (walt.at(4) - .05, s_walt), (walt.at(10) - .08, s_said), (you.t0 - .08, s_you), (end.t0 - .10, s_set), (end.at(9) - .06, s_last)]
START = {f.__name__: a for a, f in SHOTS}; STARTS = [a for a, _ in SHOTS] + [TOTAL]
NOCLOCK = {'s_title', 's_alone', 's_again'}; DAY = {'s_call', 's_name', 's_reunion', 's_walt', 's_said', 's_you', 's_set', 's_last'}
def draw(c, t):
    c.set_source_rgb(*rgb('0B0E2A')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; nm = f.__name__; _now[0] = nm; SUNNY[0] = 0.0; CAPUP[:] = [0, 0]
    c.save(); f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i]); c.restore(); SUNNY[0] = 0.0; CAPUP[:] = [0, 0]
    if nm not in NOCLOCK: night_clock(c, CLOCK(t), M0, M1, pulse=.5 + .5 * math.sin(t * 5) if nm in DAY else 0)
    draw_caption(c, CH, t, CAP_Y)
if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2)); m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet': P_ = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P_ * 10:P_ * 10 + 10], f'out/ep31_s{P_}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'words': [print(k, [(i, w[0]) for i, w in enumerate(L[k].words)]) for k, _, _ in PLAN]
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
