"""Episode 42. A swarm of bees comes around the corner, and he is about to jump into the lake with a duck around him. Do not jump in the water: they wait until you come up for air. He runs to his car, and one window never closes all the way. But nobody chases him: they are moving, and they look for a place that is dark, with one small door. A scout who has found one dances it, and a circle means that it is close. In the night somebody with a light hums to them and ties a ribbon to the window, right at the gap. At sunrise they vote. He found shelter, and so did they. The last picture is the first one: ten thousand bees come around the corner, this time in a car.
For people who watch twice: in the title a scout already looks at his car. The duck he leaves behind has a new owner at the end. The hollow tree says FULL when the queen leaves it, and it is the other place in the vote. The ribbon does not keep anybody out, it is a bow on a new home.
python3 ep42.py sheet 0.. | at out.jpg 1.2 3 | big out.jpg 1.2 | render out.mp4 a b | shots | words"""
import sys
from assets_bees import *
from assets_white import panel41
from follow import night_tag, follow_button

NIGHT = 42
PLAN = [('hook', .10, .25), ('why', .10, .60), ('title', .25, .35), ('run', .12, .16), ('gap', .10, .50), ('land', .12, .45), ('move', .14, .35), ('want', .12, .30), ('dance', .12, .40), ('circ', .12, .60), ('light', .30, 1.65), ('tie', .10, .55), ('vote', .20, .45), ('end1', .15, .60), ('end2', .20, 1.85)]
L, TOTAL = timeline('ep42', PLAN); TOTAL = round(TOTAL * 30) / 30; SAY['soft'] = SAY['narrator']; CH = caption_chunks(L); CH = [ch for ch in CH if ch['key'] != 'title']
hook, why, title, run, gap, land, move, want, dance, circ, light, tie, vote, end1, end2 = [L[k] for k, _, _ in PLAN]
M0, M1 = 1111, 1792      # 6:31 PM, 5:52 AM: the middle of May
CLOCK = clock([(0, 1111), (hook.t1, 1112), (why.t1 + .3, 1113), (title.t1, 1113), (run.t0, 1114), (run.t1, 1115), (land.t0, 1116), (land.t1, 1119), (move.t0, 1124), (move.at(11) - .06, 1131), (move.t1, 1146), (want.t0, 1150), (want.t1, 1164), (dance.t0, 1171), (dance.t1, 1180), (circ.t0 - .101, 1181), (circ.t0 - .10, 1201), (circ.t1 + .5, 1213), (light.t0 - .251, 1214), (light.t0 - .25, 1620), (light.t1 + 1.5, 1623), (tie.t1 + .4, 1625), (vote.t0 - .151, 1626), (vote.t0 - .15, 1792), (vote.t1, 1798), (end1.t1, 1805), (end2.t0 - .151, 1806), (end2.t0 - .15, 1872), (end2.t1, 1888), (TOTAL, 1890)])
HUMT = (0, .26, 1.0)      # when his three notes start; the bees give them back at the same distances
START = {}; _now = ['']
def on(l, i): return l.at(i) - START[_now[0]]
def here(x): return x - START[_now[0]]
def cam(c, z, x, y, dx=0, dy=0, rot=0): return Cam(c, z, x, y, dx, dy, rot)
def blink_(u, *ts): return 1.0 if any(a < u < a + .11 for a in ts) else 0.0
def H_(t, **k): return lambda c, x, y, r: bust(c, x, y, r, t, **k)
def buzzline42(c, t, x0, x1, y, n=9, seed=2, sp=3000, a=.8, col=(1, 1, 1)):
    R = random.Random(seed); [line(c, [(X, Y), (X + l, Y)], 8, col, a) for X, Y, l in [((R.uniform(0, 1700) - t * sp * R.uniform(.7, 1)) % 1700 - 320, R.uniform(x0, x1), R.uniform(120, 300)) for _ in range(n)]]
# ---------------- around the corner ----------------
def swarm_(c, t, g, x1=400, y1=500, rx=270, ry=130, n=1, s=24, big=True):
    """Out from behind the rock and over him. g: how far they have come."""
    Q = np.concatenate([stream42(430, [(860, 740), (760, 690), (640, 600), (520, 540), (x1, y1)], t, 4, .5, 60, 170, g), cloud42(int(620 * clamp(g * 1.2)) + 1, x1 + (1 - g) * 330, y1 + (1 - g) * 130, rx * (.35 + .65 * g), ry * (.4 + .6 * g), t, 3, 1.6)]); bees42(c, Q[Q[:, 0] < 1180], s, t, 2)
def s_corner(c, t, u, d):
    """He has a duck around him and no idea."""
    g = lerp(.52, 1.0, ease(u / d))
    with cam(c, lerp(1.02, 1.10, ease(u / d)), 420, 900):
        corner42(c, t); swarm_(c, t, g); [bee42(c, x + (1 - g) * 420, y + (1 - g) * 150, s, t, -1, 'stern', seed=x) for x, y, s in ((640, 520, 120), (720, 660, 96), (470, 640, 84))]; w = math.sin(t * 9) * .02; swimmer42(c, 330, 1256, 610, t, hands=((-.20, .02 + w), (.20, .02 - w)), mood='happy', look=(-.6, 0))
def s_behind(c, t, u, d):
    """Then he has one."""
    k = ease(u / d); q = .28
    with cam(c, lerp(1.36, 1.52, k), 380, 830, dx=60, dy=60 + shake(u, q, 8, 9, 50)):
        corner42(c, t); swarm_(c, t, 1.0, lerp(420, 330, k), lerp(520, 545, k), 330, 175); swimmer42(c, 330, 1256, 610, t, hands=((-.20, .02), (.20, .02)) if u < q else ((-.25, -.06 + .02 * math.sin(t * 40)), (.25, -.06 - .02 * math.sin(t * 40))), mood='calm' if u < q else 'scared', look=(.8, -.8) if u > .10 else (0, 0)); [bee42(c, x, y, s, t, -1, 'stern', (0, .6), seed=x) for x, y, s in ((560, 600, 150), (640, 760, 110), (150, 560, 116))]
def s_dont(c, t, u, d):
    """On his toes."""
    q = on(hook, 9) - .02; k = out_back(ramp(u, q, q + .22), 1.8); lean = -.32 - .05 * math.sin(t * 16); a = math.sin(t * 22) * .05; toe = .05
    with cam(c, lerp(1.04, 1.10, ease(u / d)), 430, 940, dy=shake(u, q + .06, 9, 9, 50)):
        corner42(c, t); swarm_(c, t, 1.0, 620, 560, 300, 210); [bee42(c, x, y, s, t, -1, 'stern', seed=x) for x, y, s in ((560, 640, 140), (720, 800, 110), (790, 560, 120))]; swimmer42(c, 262, 1250, 560, t, face=-1, lean=lean, feet=((-.06, -toe), (.06, -toe)), hands=((-.26, -.10 + a), (.24, -.12 - a)), mood='shock', look=(-.5, .9)); nodive42(c, 760, 1010, 168, k, t)
def s_wait(c, t, u, d):
    """They have all night."""
    q = on(why, 8)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 560, 860):
        under42(c, t); P, w, h = waiter42(t, 706, 797, 470); bees42(c, P, 17, t, 7, .30); watch42(c, w[0], w[1], 25, t); [oval(c, h[0] + m * 24 - 16, h[1] + 4, 13, 17) or fillc(c, PAPER) or c.new_path() for m in (-1, 1)]; [oval(c, h[0] + m * 24 - 22, h[1] + 6, 6, 9) or fillc(c, INK) for m in (-1, 1)]
        ring42(c, 250, 806 + 5 * math.sin(t * 2.4), 300, t); diver42(c, 390, 1120 + 8 * math.sin(t * 3), 150, t, 'scared' if u < q + .1 else 'woozy'); bubbles(c, 430, 1030, t, 7, -1, 200, 40, 15)
        [soundword(c, 'TICK' if i % 2 == 0 else 'TOCK', w[0] - 120, w[1] - 70, 46, SUN, u - .35 - .55 * i, .55, -30, -40) for i in range(5)]
def s_title(c, t, u, d):
    """He runs, they turn after him."""
    v = u / d; x = lerp(190, 900, v)
    with cam(c, 1.0, 540, 960):
        corner42(c, t); Q = np.concatenate([stream42(420, [(x - 560, 800), (x - 420, 1060), (x - 240, 1080), (x - 120, 1130)], t, 4, .8, 150, 60), cloud42(420, x - 330, 1040, 190, 110, t, 3, 2)]); runner42(c, x, 1252, 330, t * 19, t, hooded=False); bees42(c, Q, 21, t, 2)
    wash(c, (.02, .03, .10), .18); title_words(c, u, 720)
# ---------------- he runs ----------------
def s_run(c, t, u, d):
    """As fast as one can with a duck."""
    with cam(c, 1.0, 540, 900):
        lot42(c, t, car=False, dx=lerp(180, -160, u / d)); buzzline42(c, t, 520, 1080, 0); x = lerp(560, 640, u / d); Q = np.concatenate([stream42(520, [(-260, 760), (60, 820), (250, 900), (x - 200, 960)], t, 4, 1.2, 330, 70), cloud42(420, 80, 830, 270, 210, t, 3, 2)]); runner42(c, x, 1216, 620, t * 19, t, hooded=False); bees42(c, Q, 25, t, 2); [bee42(c, xx, y, s, t, 1, 'stern', seed=y) for xx, y, s in ((250, 760, 150), (120, 980, 120))]
def s_jacket(c, t, u, d):
    """What the bees want is his face."""
    with cam(c, lerp(1.20, 1.28, u / d), 600, 860):
        lot42(c, t, car=False, dx=lerp(60, -200, u / d)); buzzline42(c, t + 3, 480, 1060, 0, 9, 5); Q = np.concatenate([stream42(520, [(-200, 720), (80, 760), (250, 820), (400, 860)], t, 4, 1.2, 330, 90), cloud42(380, 120, 800, 260, 210, t, 3, 2)]); runner42(c, 640, 1216, 640, t * 19, t); bees42(c, Q, 26, t, 2); [bee42(c, xx, y, s, t, 1, 'stern', seed=y) for xx, y, s in ((300, 700, 130), (230, 940, 110))]
def s_swat(c, t, u, d):
    """It only makes them angrier."""
    q = on(run, 8) - .10; a = -.75 + 1.1 * abs(math.sin(u * 7.5)) if u < q else .10
    with cam(c, lerp(1.0, 1.05, u / d), 540, 900, dy=shake(u, q, 9, 9, 50)):
        lot42(c, t, car=False, dx=-60); bees42(c, cloud42(300, 700, 560, 330, 190, t, 8, 2), 25, t, 2); arm3(c, (-160, 1660), (180, 1290), (430, 1030), 190); swatter42(c, 440, 1010, 420, a + .25); [bee42(c, x, y, s, t, -1, 'stern', (-.4, .5), seed=x) for x, y, s in ((760, 640, 230), (900, 860, 170))]
    cross_(c, 560, 800, 190, u - q)
def door42(c, k, him=True, t=0.0):
    """The front door of his car. k: 1 is wide open."""
    D = [(.375, -.145), (.375, -.345), (.388, -.482), (.505, -.482), (.650, -.345), (.668, -.145)]; hx = .665; tr = lambda p: (CX42 - CS42 / 2 + CS42 * (hx + (p[0] - hx) * lerp(1, .42, k)), CY42 + CS42 * (p[1] + (hx - p[0]) * .16 * k))
    if k < .02: return
    poly(c, [(CX42 - CS42 / 2 + CS42 * x, CY42 + CS42 * y) for x, y in D]); fill_stroke(c, rgb('241F3A'), 12)
    if him: c.save(); poly(c, [(CX42 - CS42 / 2 + CS42 * x, CY42 + CS42 * y) for x, y in D]); c.clip(); head(c, 500, 850, 70, mood='scared', look=(-1, 0), halo=False); c.restore()
    poly(c, [tr(p) for p in D]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, CARY if False else rgb(CARY), 13); W_ = [(.398, -.352), (.398, -.465), (.497, -.465), (.622, -.352)]; poly(c, [tr(p) for p in W_]); fill_stroke(c, rgb('8FC4D8'), 10)
def s_car(c, t, u, d):
    """Slam."""
    q = .30; k = 1 - ease(ramp(u, .08, q)); sh = max(0, 1 - (u - q) * 5) if u > q else 0
    with cam(c, lerp(1.06, 1.10, u / d), 560, 900, dy=shake(u, q, 14, 9, 50)):
        lot42(c, t, him=dict(mood='scared', look=(-1, 0)), shake_=sh); door42(c, k); g = ramp(u, 0, .5); Q = np.concatenate([stream42(430, [(-260, 560), (0, 640), (200, 760), (lerp(260, 400, g), 830)], t, 4, 1.2, 330, 120), cloud42(420, lerp(0, 160, g), 700, 260, 200, t, 3, 2)]); bees42(c, Q, 24, t, 2); [bee42(c, x + 60 * g, y, s, t, 1, 'stern', seed=y) for x, y, s in ((230, 640, 130), (150, 860, 110))]
        ring42(c, 850, 1200, 190, t); soundword(c, 'SLAM!', 700, 560, 130, EMBER, u - q, .9, 0, -30, -.08)
def pane_(c, x, y, w, h, up, t, stop=False):
    """One window of four: the glass goes up."""
    c.save(); c.translate(x, y); c.rectangle(0, 0, w, h); lgrad(c, 0, 0, 0, h, ((0, 'BFE3E0'), (1, 'FFE2A0'))); c.fill(); firs42(c, -20, w + 60, h + 16, h * .62, P42('gold')['near'], int(x) % 9 + 2, 70); e = lerp(h, 26 if not stop else 66, up); c.rectangle(0, e, w, h); c.set_source_rgba(.78, .92, 1, .55); c.fill(); poly(c, [(w * .3, e), (w * .44, e), (w * .2, h), (w * .06, h)]); fillc(c, (1, 1, 1), .35); line(c, [(0, e), (w, e)], 15, rgb('4E6A92')); line(c, [(0, e), (w, e)], 6, (.92, .99, 1)); c.rectangle(0, 0, w, 24); fillc(c, CARY); line(c, [(0, 24), (w, 24)], 10, INK); c.restore()
def s_up(c, t, u, d):
    """Three of them."""
    c.set_source_rgb(*rgb('2A2550')); c.paint(); [line(c, [(x, -50), (x - 900, 1970)], 60, rgb('332D60')) for x in range(-100, 2200, 190)]
    for i, (x, y) in enumerate(((92, 398), (560, 398), (92, 820), (560, 820))):
        a = .02 + .075 * i; up = ease(ramp(u, a + .06, a + .06 + (.26 if i < 3 else .42))); panel41(c, x, y, 428, 380, lambda c, x=x, y=y, up=up, i=i: pane_(c, x, y, 428, 380, up, t, i == 3), '', (-.008, .006, .006, -.008)[i], .8 + .2 * ramp(u, 0, .1)); (tick_(c, x + 360, y + 320, 44, u - a - .34) if i < 3 else None)
def s_gap(c, t, u, d):
    """An inch."""
    e = u - .10; k = .90 + .10 * ease(ramp(u, 0, .22)); j = .010 * math.sin(t * 30) * (1 - ramp(u, .5, .9)); p = ramp(u, on(gap, 3) + .1, on(gap, 3) + .55); q = on(gap, 4)
    with cam(c, lerp(1.0, 1.10, ease(u / d)), 560, 620):
        def mitts(c):
            for x in (270, 830): h = 760 + 26 * math.sin(t * 15) * (1 - ramp(u, .9, 1.3)) + 190 * ease(ramp(u, 1.5, 1.8)); line(c, [(x + (60 if x > 500 else -60), 2100), (x, h + 130)], 150, INK); line(c, [(x + (60 if x > 500 else -60), 2100), (x, h + 130)], 104, TEAL); rr(c, x - 84, h + 66, 168, 74, 30); fill_stroke(c, PAPER, 15); oval(c, x, h, 104, 112); fill_stroke(c, EMBER, 19); line(c, [(x - (90 if x > 500 else -90), h + 24), (x - (104 if x > 500 else -104), h - 8)], 46, EMBER) if False else None
        scenery42(c, 'gold', 60, -120); Q = cloud42(130, 540, 380 + 700 * 0, 700, 60, t, 9, 1.5); eg = lerp(1250, 610, k + j)
        if p > .01: face42(c, 540, lerp(eg + 210, eg - 30, ease(p)), 118, t, 'calm', (.25 * math.sin(u * 3.2), .7), ant=.55)
        edge = gapglass_(c, k + j, mitts, p)
def gapglass_(c, up, him=None, p=0.0, tod='gold', lit=1.0, L_=1.0):
    ink = mink(lit); edge = lerp(1250, 610, up); path(c, ('M', -300, edge), ('L', 1400, edge - 26), ('L', 1400, 2300), ('L', -300, 2300), 'Z'); c.set_source_rgba(*mix((.80, .93, 1), (.2, .3, .5), 1 - lit), .40); c.fill(); line(c, [(-300, edge), (1400, edge - 26)], 26, mix(ink, rgb('5E7FA6'), .55 * lit)); line(c, [(-300, edge - 3), (1400, edge - 29)], 12, mt((.90, .98, 1), lit), .95); [(poly(c, [(x, edge), (x + 110, edge), (x - 420, 2200), (x - 530, 2200)]), fillc(c, (1, 1, 1), .13 * lit)) for x in (380, 620, 1120)]
    if p > .5: [(oval(c, x, edge - 6, 30, 20), fillc(c, ink)) for x in (400, 680)]
    path(c, ('M', -300, -300), ('L', 1400, -300), ('L', 1400, 474), ('C', 900, 498, 200, 510, -300, 520), 'Z'); fill_stroke(c, mt(CARY, lit), 20, ink); line(c, [(-300, 548), (1400, 502)], 30, ink); line(c, [(-300, 470), (1400, 426)], 9, mt(mix(rgb(CARY), (1, 1, 1), .5), lit), .6); (him(c) if him else None); return edge
# ---------------- all ten thousand ----------------
def s_land(c, t, u, d):
    """A car made of bees."""
    A = cloud42(1500, 420, 520, 560, 260, t, 3, 1.6); B = coat42(); k = here(land.at(4)); P = morph42(A, B, u, -.25, k + .25, 5, .55, 70); n = int(1500 * clamp(.45 + u * 1.2))
    with cam(c, lerp(1.10, 1.0, ease(u / d)), 540, 900): lot42(c, t, him=dict(mood='shock', look=(-.3, -.9))); bees42(c, P[:n], 27, t, 5, lerp(1, .15, ramp(u, k - .3, k + .2)), 1, 1, u > k)
def s_dark(c, t, u, d):
    """It gets dark in there."""
    k = ramp(u, -.1, d * .62)
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 560, 860): inside42(c, t, 'gold', him=H_(t, hands=((-.62, 1.52), (.62, 1.52)), mood='scared', look=(.9 * math.sin(u * 4.4), -.5)), cover=max(.03, k), dome=0)
def s_nobody(c, t, u, d):
    """Hello."""
    k = ramp(u, 0, .34); P, h = suitman42(t, 700, 1204, 700, 1500); A = coat42() + np.array([-330, 0]); Q = morph42(A, P, u, -.3, .36, 5, .4, 60)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 600, 860): lot42(c, t, him=dict(mood='shock', look=(1, 0)), dx=-150, cardx=-330); bees42(c, Q, 19, t, 5, .30); [oval(c, h[0] + m * 26 - 18, h[1] + 6, 14, 18) or fillc(c, PAPER) for m in (-1, 1)] if k >= 1 else None; [oval(c, h[0] + m * 26 - 25, h[1] + 8, 6.5, 9.5) or fillc(c, INK) for m in (-1, 1)] if k >= 1 else None
def s_movers(c, t, u, d):
    """With everything."""
    v = u * 150
    with cam(c, 1.0, 540, 900):
        lot42(c, t, car=False, dx=lerp(-30, 60, u / d)); bees42(c, cloud42(170, 640, 470, 620, 130, t, 6, .8), 22, t, 3)
        [mover42(c, x - v, y, s, t, -1, h, w, i, 'hard' if i == 5 else None) for i, (x, y, s, h, w) in enumerate(((330, 560, 300, 'rug', ''), (880, 500, 290, 'box', 'WAX'), (640, 820, 280, 'lamp', ''), (1090, 860, 290, 'box', 'KIDS'), (300, 930, 260, 'plant', '')))]
def s_queen(c, t, u, d):
    """The old home is full, so the old queen goes and takes half of them along."""
    q = on(move, 8) - .04; k = ease(ramp(u, q - .9, q + .55)); g = clamp(ramp(u, .15, 1.1)); x, y = lerp(390, 700, k), lerp(800, 640, k)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 900):
        lot42(c, t, car=False, dx=40); bigtree42(c, 300, 1216, 860, t, 1, 7, 'FULL'); hx, hy = 300, 1216 - .44 * 860; Q = stream42(620, [(hx, hy), (hx + 160, hy - 60), (hx + 420, hy - 120), (1000, 560), (1250, 480)], t, 4, .35, 40, 260, g); bees42(c, Q, 23, t, 2); bee42(c, x, y + 60, 330, t, 1, 'calm', (.4, 0), 'crown', 'case', queen=True)
    if u > q: (lambda k: (c.save(), c.translate(790, 1010), c.scale(k, k), pill(c, '1/2', 0, 0, 90, 1, INK, SUN), c.restore()))(max(.03, out_back(min(1, (u - q) / .2), 1.8)))
def s_homeless(c, t, u, d):
    """On his mirror, with their suitcases."""
    P = P42('dusk'); L_ = .92
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 560, 820):
        scenery42(c, 'dusk', 0, 0); path(c, ('M', -300, 1010), ('C', 100, 960, 300, 930, 470, 930), ('L', 640, 2300), ('L', -300, 2300), 'Z'); fill_stroke(c, mt(CARY, .82), 18); path(c, ('M', -300, -300), ('L', 250, -300), ('L', 450, 900), ('L', 380, 940), ('L', 60, 420), ('L', -300, 400), 'Z'); fill_stroke(c, mt(CARY, .74), 18)
        line(c, [(420, 900), (560, 800)], 64, INK); line(c, [(420, 900), (560, 800)], 38, mt(CARY, .8)); rr(c, 520, 610, 380, 240, 80); fill_stroke(c, mt(CARY, .88), 18); rr(c, 550, 640, 320, 180, 54); fill_stroke(c, mt('9FB4DC', .9), 11)
        def cl(c): path(c, ('M', 560, 830), ('C', 500, 960, 600, 1180, 712, 1236), ('C', 820, 1180, 930, 960, 870, 830), 'Z'); c.fill()
        Q = mask42('cluster', cl, 330, 5); Q = Q + np.stack([14 * np.sin(t * 1.4) * (Q[:, 1] - 830) / 400, 0 * Q[:, 1]], 1); bees42(c, Q, 40, t, 5, .10, L_, 1, True); [bee42(c, x, y, s, t, f, 'sad', (0, .4), None, h, w, L_, fly=False, seed=x) for x, y, s, f, h, w in ((640, 560, 190, 1, 'case', ''), (880, 560, 170, -1, 'box', 'WAX'))]; bee42(c, 720, 1000, 230, t, 1, 'sad', (.2, .4), 'crown', lit=L_, queen=True, fly=False)
    vignette(c, .22)
# ---------------- the scouts ----------------
def s_scouts(c, t, u, d):
    """Yes, ma'am."""
    q = on(want, 4); v = ease(ramp(u, q + .10, q + .60)); sal = u < q + .05
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 860):
        P = P42('dusk'); lot42(c, t, 'dusk'); bees42(c, coat42(), 27, t, 5, .12, .92, 1, True); [bee42(c, x + dx * v, y - dy * v, 290, t, f, 'stern' if sal else 'happy', (0, 0), 'hard', 'clip', lit=.98, tilt=-.10 * v, seed=i * 2) for i, (x, y, dx, dy, f) in enumerate(((250, 560, -520, 260, -1), (560, 470, 60, 620, 1), (850, 580, 560, 240, 1)))]
def s_boot(c, t, u, d):
    """Dark, yes."""
    q = on(want, 9); k = out_back(ramp(u, q - .20, q + .04), 1.5); no = math.sin(max(0, u - q - .05) * 21) * .5 * (u > q + .05)
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 900):
        lot42(c, t, 'dusk', car=False, dx=90); oldboot42(c, 480, 1216, 560, .9); face42(c, 424, lerp(800, 598, k), 108, t, 'stern' if u > q else 'calm', (no, 0), .98, 'hard') if k > .02 else None; c.save(); c.rectangle(250, 700, 330, 170); c.clip(); oldboot42(c, 480, 1216, 560, .9); c.restore(); stink42(c, 700, 860, 300, t, .8 * ramp(u, .1, .4))
def s_door(c, t, u, d):
    """And one small door."""
    q = on(want, 13); k = ramp(u, q - .34, q + .1); ok = u > q + .30
    with cam(c, lerp(1.0, 1.08, ease(u / d)), 540, 820):
        lot42(c, t, 'dusk', car=False, dx=-60); bigtree42(c, 480, 1290, 1180, t, .86); hx, hy = 480, 1290 - .44 * 1180; bee42(c, 330, hy - 40, 250, t, 1, 'happy' if ok else 'calm', (.6, .4), 'hard', None, lit=.98, arms=((.40, .10), (.42, .22))); x0, x1 = hx - 118, lerp(hx - 118, hx + 118, k); rr(c, x0, hy + 30, max(8, x1 - x0), 46, 8); fill_stroke(c, SUN, 9); [line(c, [(x0 + 14 + 19 * i, hy + 34), (x0 + 14 + 19 * i, hy + (58 if i % 2 else 50))], 5, INK) for i in range(int(max(0, x1 - x0 - 16) / 19))]
        bee42(c, 860, 620, 230, t, -1, 'happy' if ok else 'calm', (-.4, .3), 'hard', 'clip', lit=.98, seed=4)
    tick_(c, 690, 560, 74, u - q - .30)
# ---------------- the dance ----------------
def dancer_(c, t, fn, u, s=190, hat='hard', lit=1.0): x, y, h, w = fn(u); top42(c, x, y, s, h, w, t, lit, 1, hat)
DU = 1.32      # rounds a second: her wiggle and her way back
def s_dance(c, t, u, d):
    """Straight on with a wiggle, back around, and again."""
    fn = lambda v: eight42(v, 540, 810, ANG42, 330, 150); v = u * DU / 1.32 * 1.05 + .02
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 540, 820): glass42(c, t, 'dusk', mid=lambda c, k: trail42(c, fn, v, 1.0) if k == 0 else dancer_(c, t, fn, v))
def s_angle(c, t, u, d):
    """Up is the sun."""
    fn = lambda v: eight42(v, 470 + math.sin(ANG42) * 180, 1040 - math.cos(ANG42) * 180, ANG42, 360, 120); k = ramp(u, .0, on(dance, 12) + .15)
    with cam(c, lerp(1.07, 1.10, ease(u / d)), 540, 820): glass42(c, t, 'dusk', dark=.22, mid=lambda c, j: angle42(c, 470, 1050, k, t=t, up=470, L_=450) if j == 0 else (suntop42(c, 470, 530, t, out_back(ramp(u, .05, .3), 1.6)), dancer_(c, t, fn, u * 1.05, 170)))
def s_far(c, t, u, d):
    """And so far."""
    n = .55 * ease(ramp(u, .1, on(dance, 17) + .15))
    with cam(c, lerp(1.02, 1.0, ease(u / d)), 560, 860): map42(c, t, 'dusk', n)
def s_tree(c, t, u, d):
    """There."""
    n = .55 + .45 * ease(ramp(u, .05, on(dance, 22) + .05)); z = ease(u / d)
    with cam(c, lerp(1.30, 1.42, z), 650, 800, dx=-40, dy=30): map42(c, t, 'dusk', n)
def s_circle(c, t, u, d):
    """And this one?"""
    fn = lambda v: round42(v, 540, 810, 104); v = u * 1.25
    with cam(c, lerp(1.0, 1.10, ease(u / d)), 540, 810): glass42(c, t, 'dusk', 'night', .45, dark=.10, mid=lambda c, k: trail42(c, fn, v, .96, 34) if k == 0 else dancer_(c, t, fn, v, 180))
def s_close(c, t, u, d):
    """Not far away at all."""
    k = out_back(ramp(u, .10, .42), 1.4)
    with cam(c, lerp(1.0, 1.75, ease(ramp(u, on(circ, 10), d + .3))), MCAR[0], MCAR[1] - 60, dx=80, dy=-130): map42(c, t, 'dusk', 0, max(.02, k), False)
def s_really(c, t, u, d):
    """He is measured."""
    q = on(circ, 13); r = 205; x, y = 540, 900; k = ramp(u, .05, q)
    with cam(c, lerp(1.0, 1.08, ease(u / d)), 540, 860):
        inside42(c, t, 'dusk', 'night', .5, cover=1.0, him=H_(t, hands=((-1.0, 3.0), (1.0, 3.0)), mood='shock', look=(-.1, .3) if u < q else (0, .8)), hx=x, hy=y, hr=r, front=lambda c: None)
        Y = y + r * .30; rr(c, x - r * 1.04, Y, max(6, 2.08 * r * k), 48, 8); fill_stroke(c, SUN, 9); [line(c, [(x - r * .98 + 19 * i, Y + 2), (x - r * .98 + 19 * i, Y + 2 + (26 if i % 2 else 16))], 5, INK) for i in range(int(max(0, 2.08 * r * k - 16) / 19))]; bee42(c, x - r * 1.40, Y - 20, 230, t, 1, 'calm', (.8, .2), 'hard', arms=((.40, .06), (.42, .16)), lit=.95); bee42(c, x + r * 1.42, y - r * .62, 220, t, -1, 'happy' if u > q else 'calm', (-.6, .5), 'hard', 'clip', lit=.95, seed=3)
# ---------------- 3 AM ----------------
def zz42(c, x, y, s, t, seed=0): [text(c, 'z', x + 26 * i + 10 * math.sin(t * 2 + i), y - 44 * i - 30 * ((t * .5 + seed) % 1), s * (1 + .3 * i), (.8, .88, 1), stroke=6) for i in range(3)]
def s_late(c, t, u, d):
    """Everybody sleeps. Almost."""
    v = ramp(u, 0, d); x = lerp(-70, 150, v)
    with cam(c, lerp(1.06, 1.0, ease(u / d)), 540, 900):
        lot42(c, t, 'night'); glow(c, x + 60, 860, 760, SUN, .42); lit = .60; bees42(c, coat42(), 27, t * .25, 5, .08, lit, 1, True); g = ramp(u, .2, d); c.save(); c.set_operator(cairo.OPERATOR_ADD); glow(c, 150, 960, 520, rgb('C07A20'), .42 * g); c.restore(); carrier(c, x, 1204, 470, t, walk=1.0, face=1); zz42(c, 560, 660, 46, t); zz42(c, 800, 830, 38, t, .5)
    vignette(c, .30)
def lampx_(u, d): return lerp(110, 960, ease(ramp(u, -.25, d)))
def s_glow(c, t, u, d):
    """Around the car."""
    x = lampx_(u, d)
    with cam(c, lerp(1.0, 1.03, ease(u / d)), 560, 860): inside42(c, t, 'night', him=H_(t, hands=((-.5, 1.62), (.5, 1.62)), mood='scared', look=(clamp((x - 560) / 260, -1, 1), -.4)), cover=1.0, lamp=(x, 700, 1.0), still=.7)
LY42, LX42 = 770, 950
def s_hums(c, t, u, d):
    """On the glass. The bees make room."""
    k = ease(ramp(u, .02, .42)); N = [here(light.words[8][2]) + .08 + q for q in HUMT]
    with cam(c, lerp(1.10, 1.22, ease(u / d)), 760, 800, dx=-70, dy=20):
        inside42(c, t, 'night', him=H_(t, hands=((-.5, 1.62), (.5, 1.62)), mood='calm', look=(1, -.35), blink=blink_(u, 1.2), spark=None), hx=500, cover=1.0, lamp=(LX42, 690, 1.0), part=(LX42, LY42, 128 * k), hand=k, still=.6)
        for i, q in enumerate(N): v = u - q; (note42(c, 800 - 60 * v - 40 * i, 640 - 130 * v + 30 * i, 120, i, False, SUN_L, t, clamp(1.5 - v * .9) * ramp(v, 0, .08), .1 * math.sin(v * 5)) if v > 0 else None)
def pulse42(u, N): return max([math.exp(-((u - q) / .16) ** 2) if u >= q else math.exp(-((u - q) / .05) ** 2) for q in N] + [0])
def s_back(c, t, u, d):
    """All of them."""
    N = [on(light, 12) + .22, on(light, 13) + .10]; p = pulse42(u, N)
    with cam(c, lerp(1.0, 1.04, ease(u / d)), 560, 860): inside42(c, t, 'night', him=H_(t, hands=((-.5, 1.62), (.5, 1.62)), mood='happy' if u > .9 else 'calm', look=(.4, -.6)), cover=1.0, lamp=(LX42, 700, .9), part=(LX42, LY42, 128), hand=1.0, hum=p)
def s_song(c, t, u, d):
    """The whole car."""
    N = [here(light.t1) + .06 + q for q in HUMT]; p = pulse42(u, N); lit = .74
    with cam(c, lerp(1.04, 1.0, ease(u / d)), 540, 880):
        lot42(c, t, 'night'); glow(c, 640, 900, 900, SUN, .40); B = coat42(); cx, cy = 540, 960; bees42(c, (B - np.array([cx, cy])) * (1 + .035 * p) + np.array([cx, cy]), 27 * (1 + .14 * p), t, 5, .10 + .12 * p, lit, 1, True); c.save(); c.set_operator(cairo.OPERATOR_ADD); glow(c, 560, 900, 700, rgb('B87A24'), .34 + .18 * p); c.restore(); carrier(c, 905, 1206, 470, t, walk=0, face=-1, reach=(790, 900))
        for i, q in enumerate(N):
            v = u - q
            if 0 < v < 1.1: [(oval(c, 540, 900, 300 + 620 * w, 210 + 430 * w), c.set_source_rgba(*SUN_L, .8 * (1 - w)), c.set_line_width(12 * (1 - w) + 2), c.stroke()) for w in (v / 1.1,)]
            if v > 0: [note42(c, x + 40 * math.sin(v * 4 + j), 640 - 230 * v - 60 * (j % 2), 104, i + j, True, SUN_L, t, clamp(1.6 - v) * ramp(v, 0, .08)) for j, x in enumerate((210 + 60 * i, 470 + 40 * i, 760 - 30 * i))]
    vignette(c, .26)
def s_tie(c, t, u, d):
    """Around the edge of the glass."""
    q = on(tie, 4) + .10; b = out_back(ramp(u, q, q + .30), 1.6); k = ramp(u, .05, q); w = math.sin(t * 12) * (1 - ramp(u, q + .1, q + .35)); off = ease(ramp(u, q + .42, q + .85)); X, Y = 540, 566
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 640):
        scenery42(c, 'night', 60, -120); lamp37(c, 800, 250, .95, t, 60); H1, H2 = (lerp(X - 82 + 12 * w, 260, off), lerp(Y + 58 - 10 * w, 1000, off)), (lerp(X + 82 - 12 * w, 820, off), lerp(Y + 58 + 10 * w, 1000, off)); darkarm39(c, (150, 1240), (290, 900), H1, 1, 62); darkarm39(c, (930, 1240), (790, 900), H2, -1, 62); Q = mask42('nightglass', lambda c: (c.rectangle(-40, 690, 1160, 1300), c.fill()), 260, 7); gapglass_(c, 1.0, None, 0, 'night', .62)
        bees42(c, Q[np.hypot((Q[:, 0] - 540) / 1.25, Q[:, 1] - 660) > 200], 62, t * .4, 5, .10, .80, 1, True, .45); (bow(c, X, Y + 32, 230 * max(.04, b), t, .4) if u > q - .02 else [line(c, [(H1[0], H1[1]), (X, Y + 40 - 20 * k), (H2[0], H2[1])], wd, v) for wd, v in ((34, INK), (21, RIB))]); glow(c, 640, 420, 700, SUN, .20)
    vignette(c, .22)
def s_gap2(c, t, u, d):
    """Somebody looks at it from the other side."""
    q = on(tie, 11); p = ease(ramp(u, q - .30, q + .05)); wk = 1.0 if q + .45 < u < q + .62 else 0
    with cam(c, lerp(1.30, 1.46, ease(u / d)), 540, 600, dy=170):
        scenery42(c, 'night', 60, -120); glow(c, 900, 300, 900, SUN, .5 * (1 - .6 * u / d)); face42(c, 742, lerp(760, 574, p), 92, t, 'calm', (lerp(-.9, .1, ramp(u, q + .25, q + .40)), .2), .95, blink=wk, ant=.45) if p > .01 else None; gapglass_(c, 1.0, None, 0, 'night', .60); Q = mask42('nightglass', lambda c: (c.rectangle(-40, 690, 1160, 1300), c.fill()), 260, 7); bees42(c, Q[np.hypot(Q[:, 0] - 540, Q[:, 1] - 640) > 170], 62, t * .4, 5, .10, .74, 1, True, .5); bow(c, 540, 598, 230, t, .4)
    vignette(c, .24)
# ---------------- the vote ----------------
def s_sunrise(c, t, u, d):
    """Good morning."""
    k = ease(ramp(u, -.2, d * .8)); q = on(vote, 1)
    with cam(c, lerp(1.06, 1.0, ease(u / d)), 540, 820):
        glass42(c, t, 'night', 'dawn', k, sway=.4 + .6 * k, mid=lambda c, j: (rays(c, 930, 740, t, .16 * k), None) if j == 0 else (lambda b: (c.save(), c.translate(540, 830), c.scale(b, b), rr(c, -190, -120, 380, 300, 26), fill_stroke(c, PAPER, 15), rr(c, -214, -160, 428, 74, 20), fill_stroke(c, EMBER, 14), rr(c, -90, -134, 180, 20, 10), fillc(c, INK), text(c, 'VOTE', 0, 90, 128, INK), c.restore()) if b > .02 else None)(out_back(ramp(u, q, q + .24), 1.7)))
def spots42(n, seed=4):
    R = random.Random(seed); out = [(540, 810, 104, 0.0, 180)]
    k = 0
    while len(out) < n and k < 6000:
        k += 1; x, y = R.uniform(190, 890), R.uniform(490, 1130); r = R.uniform(46, 62)
        if all(math.hypot(x - a, y - b) > r + q * .80 + 34 for a, b, q, _, _ in out): out.append((x, y, r, R.random(), 92))
    return out
SP42 = spots42(26)
def circles_(c, t, u, n, z0, z1, d, crowd):
    def mid(c, k):
        for x, y, r, ph, s in SP42[:n]:
            fn = lambda v: round42(v, x, y, r); v = t * 1.15 + ph
            if k == 0: trail42(c, fn, v, .94, 26, r=8 if s > 100 else 5.5)
            else: dancer_(c, t, fn, v, s, 'hard' if s > 100 else None)
    with cam(c, lerp(z0, z1, ease(u / d)), 540, 810): glass42(c, t, 'dawn', mid=mid, crowd=crowd)
def s_c1(c, t, u, d): circles_(c, t, u, 1, 1.30, 1.34, d, 1.0)
def s_c2(c, t, u, d): circles_(c, t, u, 8, 1.14, 1.18, d, .8)
def s_c3(c, t, u, d): circles_(c, t, u, 26, 1.0, 1.05, d, .55)
def s_found(c, t, u, d):
    """He made it to morning."""
    SUNNY[0] = ease(ramp(u, 0, .5)); q = on(end1, 2)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 560, 860): inside42(c, t, 'dawn', him=H_(t, hands=((-1.45, -.10), (1.45, -.10)) if u > q - .1 else ((-1.0, 2.6), (1.0, 2.6)), bends=(-1, 1) if u > q - .1 else (1, -1), mood='happy'), cover=.92, bow_=1.0)
    SUNNY[0] = 0
def s_so(c, t, u, d):
    """Through the small door."""
    q = on(end1, 3) - .10; B = coat42(); n = len(B); R = rnd42(n, 5)['u']; dist = np.hypot(B[:, 0] - GAPX - 30, B[:, 1] - GAPY); o = q + (dist / dist.max()) * .62 + .16 * R[:, 0]; k = np.clip((u - o) / .30, 0, 1); k = k * k; G = np.array([GAPX + 34, GAPY + 26]); P = B + (G - B) * k[:, None] + np.stack([30 * np.sin(k * 9 + R[:, 1] * 6) * k * (1 - k) * 4, 20 * np.cos(k * 8 + R[:, 2] * 6) * k * (1 - k) * 4], 1); left = k < 1; full = 1 - left.mean()
    SUNNY[0] = 1
    with cam(c, lerp(1.0, 1.10, ease(u / d)), 560, 860):
        lot42(c, t, 'dawn', him=dict(mood='happy' if u < q else 'shock', look=(0, -.8))); W_ = [(.10, -.34), (.17, -.47), (.36, -.47), (.36, -.34)]; W2 = [(.385, -.34), (.385, -.47), (.50, -.47), (.635, -.34)]
        if full > .1:
            for key, Wn, m in (('wa', W_, 60), ('wb', W2, 60)): Wn = [(CX42 - CS42 / 2 + CS42 * x, CY42 + CS42 * y) for x, y in Wn]; bees42(c, mask42(key, lambda c: (poly(c, Wn), c.fill()), m, 3)[:int(m * full * (.95 if key == 'wa' else .55))], 27, t, 5, .2, .95, 1, True)
        bees42(c, P[left], 27 - 9 * k[left].mean() if left.any() else 27, t, 5, .12, 1, 1, True); bow(c, GAPX + 34, GAPY + 26, 62, t, 1.2)
    SUNNY[0] = 0
def s_bright(c, t, u, d):
    """Everybody has a belt on."""
    SUNNY[0] = 1; q = on(end2, 3); B = beard42(560, 880, 172, 260); rd = 5 * math.sin(t * 21)
    def fr(c): bees42(c, B, 30, t, 5, .10, 1, 1, True); bees42(c, mask42('capbees', lambda c: (path(c, ('M', 420, 800), ('C', 430, 640, 690, 640, 700, 790), ('C', 640, 770, 500, 770, 420, 800), 'Z'), c.fill()), 34, 6), 32, t, 6, .1, 1, 1, True); [bee42(c, x, y, s, t, f, m, (0, 0), h, fly=fl, seed=x) for x, y, s, f, m, h, fl in ((872, 640, 150, -1, 'happy', None, True), (330, 560, 130, 1, 'happy', None, True))]
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 880, dy=rd * .5):
        inside42(c, t, 'dawn', him=H_(t, hands=((-.70, 3.62), (.72, 3.62)), mood='happy' if u > .5 else 'calm', look=(-.7, 0) if u < .5 else (0, 0)), seat2=lambda c: queenseat42(c, 212, 890, 200, t, .95), front=fr, bow_=1.0); bees42(c, mask42('backseat', lambda c: (c.rectangle(310, 700, 420, 110), c.fill()), 1, 6), 1, t) if False else None
    SUNNY[0] = 0
def someback42(c, hw, top, belt):
    """Through the back window: his cap, a crown, and everybody else."""
    c.new_path(); c.arc(.30, -.84, .26, 0, 7); fillc(c, GOLD); path(c, ('M', .02, -.92), ('C', .02, -1.34, .58, -1.34, .58, -.92), 'Z'); fillc(c, EMBER); c.new_path(); c.arc(-.34, -.86, .20, 0, 7); fillc(c, HON_L); poly(c, [(-.50, -1.0), (-.52, -1.20), (-.42, -1.10), (-.34, -1.26), (-.26, -1.10), (-.16, -1.20), (-.18, -1.0)]); fillc(c, 'FFF0B0')
def s_lane(c, t, u, d):
    """Two or more."""
    def own(c, x, y, m):
        x += 5 * math.sin(t * 9); m *= 1.12; bees42(c, stream42(150, [(x + m * .5, y - m * 1.2), (x + m * .9, y - m * 1.7), (x + m * .2, y - m * 2.0), (x - m * .8, y - m * 1.5), (x - m * 1.5, y - m * .4), (x - m * 1.2, y + m * 1.6)], t, 4, .45, 50, 170), 24, t, 2); back26(c, x, y, m, 'hatch', CARY, .99, brake=.10, who=someback42)
        P = mask42('carback', lambda c: (c.save(), c.translate(540, 1200), rr(c, -150, -290, 300, 260, 40), c.fill(), c.restore()), 34, 4); bees42(c, (P - np.array([540, 1200])) * (m / 190) + np.array([x, y]), 26, t, 5, .1, 1, 1, True); rr(c, x - m * .25, y - m * .665, m * .50, m * .215, 6); fill_stroke(c, PAPER, 5); text(c, 'BZZZ', x, y - m * .50, m * .17, INK)
    k = ease(u / d)
    with cam(c, lerp(1.0, 1.05, k), 420, 900): lane42(c, t, 'dawn', 15.0, own, 1.0, k)
def s_corner2(c, t, u, d):
    """Somebody else has the duck now."""
    v = ease(ramp(u, -.05, d + .25)); x, y, m = lerp(772, 916, v), lerp(876, 1086, v), lerp(62, 150, v)
    def who(c, hw, top, belt): c.new_path(); c.arc(.30, -.92, .25, 0, 7); fillc(c, GOLD); path(c, ('M', .03, -.98), ('C', .03, -1.40, .57, -1.40, .57, -.98), 'Z'); fillc(c, EMBER); [(c.new_path(), c.arc(.30 + m_ * .09, -.92, .035, 0, 7), fillc(c, INK)) for m_ in (-1, 1)]; c.new_path(); c.arc(-.34, -.92, .19, 0, 7); fillc(c, HON_L); [(c.new_path(), c.arc(-.34 + m_ * .07, -.93, .030, 0, 7), fillc(c, INK)) for m_ in (-1, 1)]
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 480, 920):
        corner42(c, t, 'dawn'); bees42(c, stream42(170, [(x, y - m * 1.4), (x - m * .2, y - m * 2.3), (x - m * 1.3, y - m * 2.5), (x - m * 2.2, y - m * 3.3)], t, 4, .6, 40, 150), 21, t, 2); back26(c, x, y, m, 'hatch', CARY, .99, brake=.35, front=True, who=who); P = mask42('carback', lambda c: (c.save(), c.translate(540, 1200), rr(c, -150, -290, 300, 260, 40), c.fill(), c.restore()), 34, 4); bees42(c, (P - np.array([540, 1200])) * (m / 190) + np.array([x, y]), 14 + m * .07, t, 5, .1, 1, 1, True)
        rockfront42(c, 'dawn') if v < .45 else None
        swimmer42(c, 330, 1256, 610, t, fn=lambda c, x, y, s: folk26(c, x, y, s, seed=23, hands=((-.17, .06), (.17, .06)), mood='calm', look=(1, -.2) if u > .62 else (-.5, 0), shirt='F4EFE6', pants='E8674F'))

SHOTS = [(0, s_corner), (hook.at(3) - .06, s_behind), (hook.at(8) - .08, s_dont), (why.t0 - .10, s_wait), (title.t0 - .22, s_title), (run.t0 - .10, s_run), (run.at(3) - .06, s_jacket), (run.at(7) - .08, s_swat), (run.at(9) - .10, s_car), (run.at(12) - .08, s_up), (gap.t0 - .08, s_gap),
         (land.t0 - .10, s_land), (land.at(6) - .10, s_dark), (move.t0 - .12, s_nobody), (move.at(4) - .08, s_movers), (move.at(6) - .10, s_queen), (move.at(11) - .06, s_homeless), (want.t0 - .10, s_scouts), (want.at(5) - .08, s_boot), (want.at(11) - .06, s_door),
         (dance.t0 - .10, s_dance), (dance.at(8) - .10, s_angle), (dance.at(13) - .10, s_far), (dance.at(18) - .10, s_tree), (circ.t0 - .10, s_circle), (circ.at(7) - .08, s_close), (circ.at(12) - .10, s_really),
         (light.t0 - .25, s_late), (light.at(5) - .06, s_glow), (light.at(8) - .12, s_hums), (light.at(9) - .10, s_back), (light.at(13) + .10, s_song), (tie.t0 - .08, s_tie), (tie.at(8) - .10, s_gap2), (vote.t0 - .15, s_sunrise), (vote.at(4) - .08, s_c1), (vote.at(5) - .08, s_c2), (vote.at(6) - .08, s_c3),
         (end1.t0 - .12, s_found), (end1.at(3) - .26, s_so), (end2.t0 - .15, s_bright), (end2.at(4) - .10, s_lane), (end2.t1 + .32, s_corner2)]
START.update({f.__name__: a for a, f in SHOTS}); STARTS = [a for a, _ in SHOTS] + [TOTAL]; [ch.__setitem__('t1', q) for ch in CH for q in STARTS if ch['words'][-1][2] - .02 < q < ch['t1']]
NOCLOCK = {'s_title'}
def draw(c, t):
    c.set_source_rgb(*rgb('BFE3E0')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; nm = f.__name__; _now[0] = nm; u = t - STARTS[i]; SUNNY[0] = 0.0
    c.save(); f(c, t, u, STARTS[i + 1] - STARTS[i]); c.restore(); SUNNY[0] = 0.0
    if nm not in NOCLOCK: night_clock(c, CLOCK(t), M0, M1, pulse=.5 + .5 * math.sin(t * 5) if nm == 's_found' else 0)
    night_tag(c, NIGHT); draw_caption(c, CH, t, CAP_Y); (follow_button(c, t - TOTAL + 1.0) if t > TOTAL - 1.0 else None)
if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2)); m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet': P_ = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P_ * 10:P_ * 10 + 10], f'out/ep42_s{P_}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'words': [print(k, [(i, w[0]) for i, w in enumerate(L[k].words)]) for k, _, _ in PLAN]
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
