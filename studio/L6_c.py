"""Long 6, part c: he is the light. Near enough, far enough, four o'clock, half a song, and the morning after."""
import sys
from L6_base import *
from L6_a import *
from L6_b import *

# ---------------- on the right side of the picture: the ribbon that is left, and what he has to look after ----------------
RIBK = [(S0('w1') - .3, 500), (S1('w1'), 474), (S1('w2'), 430), (S0('w4'), 420), (A('w4', 18), 372), (A('w4', 25), 318), (A('w4', 37), 262), (S1('w4'), 204), (S0('w5'), 196), (A('w5', 6), 60), (T_TWANG, 0)]
def ribleft(t):
    if t <= RIBK[0][0]: return RIBK[0][1]
    for (a, x), (b, y) in zip(RIBK, RIBK[1:]):
        if t < b: return lerp(x, y, (t - a) / (b - a))
    return 0
def rgauge6(c, t):
    v = ribleft(t); x1 = W - 44; w = 300; rr(c, x1 - w, 34, w, 68, 34); c.set_source_rgba(*INK, .82); c.fill(); [(oval(c, x1 - w + 46 + d_, 68, 8, 23), fillc(c, 'E9C79A')) for d_ in (-14, 14)]; h = lerp(3, 17, v / 500); c.rectangle(x1 - w + 32, 68 - h, 28, 2 * h); fillc(c, 'F0283C'); k = t > T_TWANG and int(t * 5) % 2 == 0; text(c, f'{int(v)}', x1 - 116, 83, 42, rgb('FF6A5A') if k else PAPER, align='r'); text(c, 'YARDS', x1 - 26, 82, 28, SUN, align='r')
CARE = {'s_onestep', 's_dooropens', 's_goback', 's_headdown', 's_turnon', 's_headup', 's_watch', 's_engine', 's_digs', 's_ribbon3', 's_freeze', 's_key', 's_engineon', 's_smokestops', 's_buried', 's_nothing', 's_edge', 's_prints2', 's_walkice', 's_dig2', 's_notwake', 's_hand', 's_wakes2'}
def awake6(t): return not (T_DOWN + .1 < t < T_UP or A('y3', 30) < t < T_THUMP + .1)
def incar_ok(t): return not (T_OPEN < t < T_SHUT + .1)
def pipe_ok(t): return not (A('z2', 1) < t < T_FREE)
def chip6(c, x1, y, words, ok, t, bump=0.0):
    w = tw(words, 34) + 118; col = '39C46D' if ok else 'F0384A'; c.save(); c.translate(x1 - w / 2, y); q = 1 + .10 * bump + (0 if ok else .025 * math.sin(t * 9)); c.scale(q, q); rr(c, -w / 2, -32, w, 64, 32); c.set_source_rgba(*(INK if ok else mix(INK, rgb('F0384A'), .35)), .86); c.fill(); c.new_path(); c.arc(-w / 2 + 34, 0, 21, 0, 7); fillc(c, col); X = -w / 2 + 34
    (line(c, [(X - 9, 1), (X - 2, 9), (X + 11, -8)], 6, PAPER) if ok else [line(c, [(X - 8, -8 * k), (X + 8, 8 * k)], 6, PAPER) for k in (-1, 1)]); text(c, words, 30, 12, 34, PAPER); c.restore()
def righthud(c, t, nm):
    if nm in ('s_tensteps', 's_boots2', 's_dontknow', 's_when', 's_mud', 's_guy', 's_remember', 's_pair', 's_sitdown', 's_walkby', 's_phone6', 's_bridge6', 's_truck6', 's_bed6', 's_piece', 's_tight'): rgauge6(c, t)
    if nm in CARE:
        b = lambda *q: max([math.exp(-(t - a) * 5) if t > a else 0 for a in q]); x1 = W - 44; chip6(c, x1, 68, 'IN THE CAR', incar_ok(t), t, b(T_OPEN, T_SHUT + .1)); chip6(c, x1, 142, 'AWAKE', awake6(t), t, b(T_DOWN + .1, T_UP, T_THUMP + .1))
        if t > S0('z2') - .1: chip6(c, x1, 216, 'TAILPIPE', pipe_ok(t), t, b(A('z2', 1), T_FREE))

# ---------------- helpers ----------------
def hudclock(t):
    """The clock in his car always says what the clock in the corner says."""
    m = sys.modules.get('L6'); m = m if hasattr(m, 'minute') else sys.modules['__main__']; return fmt(m.minute(t))[0]
def field6(c, t, tod='year6', hz=430, storm=0.0, seed=4, **k):
    lake6(c, t, tod, hz=hz, cover=1.0, seed=seed, **k)
def driverhead6(c, x, y, s, t, dy=0.0, dx=0.0, r=37, **face):
    """His head in the side window, free to move. In the units of the car, seen through the glass."""
    k = s / 1000; c.save(); c.translate(x - s / 2, y); c.scale(k, k); c.new_path(); c.move_to(380, -322); [c.line_to(*p) for p in ((380, -434), (516, -436), (566, -424), (632, -322))]; c.close_path(); c.clip(); head(c, 492 + dx, -352 + dy, r, lw=6.5, halo=False, **face); c.restore()
def winat(x, y, s): return x - s / 2 + .492 * s, y - .372 * s
def coatfar(c, x, y, s, t, lan=1, **k): return keep6(c, x, y, s, t, k.pop('facing', 1), bare=k.pop('bare', True), lan=lan, **k)
def ribtaut(c, x, y, t, w=10, x0=-60, y0=None, slack=0.0): ribline6(c, [(lerp(x0, x, i / 24), lerp(y0 if y0 is not None else y + 14, y, i / 24) + slack * math.sin(math.pi * i / 24) + 3 * math.sin(i + t * 9)) for i in range(25)], w)
def snowhat6(c, x, y, r, k):
    """What a whole night leaves on a cap and two shoulders."""
    if k > .02: heap6(c, x - r * .78 * k, x + r * .62 * k, y - r * .98, r * .55 * k, 3, None, r * .09); [heap6(c, x + j * r * 1.02 - r * .42 * k, x + j * r * 1.02 + r * .42 * k, y + r * 1.42, r * .26 * k, 5 + j, None, r * .08) for j in (-1, 1)]

# ---------------- as far as he goes ----------------
def s_solift(c, t, u, d):
    """The end of the ribbon. He takes the lantern from the beak and lifts it."""
    k = ease((t - T_LIFT + .15) / .40); take = t > T_LIFT - .75
    with Look(c, cam(u, d, 960, 900), 540, cam(u, d, 1.0, 1.08)):
        field6(c, t)
        with light_('year6', lerp(.80, .92, k)):
            ribtaut(c, 720, 742, t); swan6(c, 1330, 930, 600, 7, t, None, .6, lan=None if take else .05 * math.sin(t * 3), hook=True, facing=1); h = lerp(.22, .30, k), lerp(.06, -.33, k); keep6(c, 780, 930, 540, t, 1, hands=((-.17, .17), h) if take else ((-.17, .17), lerp2((.20, .16), (.34, -.06), ease((t - T_LIFT + 1.3) / .5))), lan=1 if take else None, mood='calm', look=(.6, -.3), bare=True)
        bliz6(c, t, 1.0, 1.0, .10); glow(c, 870, 330, 1100 * math.exp(-max(0, t - T_LIFT - .2) * 3), SUN_L, .5 * math.exp(-max(0, t - T_LIFT - .2) * 3)) if t > T_LIFT + .2 else None
    vignette(c, .42)
def lerp2(a, b, k): return lerp(a[0], b[0], k), lerp(a[1], b[1], k)
def s_looksup(c, t, u, d):
    """Over there, very small: somebody."""
    x, y, s = 980, 780, 430; wx, wy = winat(x, y, s); k = ease(ramp(u, .15, 1.75)); up = ease((t - T_LOOK) / .20)
    with Look(c, lerp(960, wx, k), lerp(540, wy, k), lerp(1.0, 5.2, k ** 1.3)):
        field6(c, t); glow(c, 960, 600, 700, SUN, .10)
        with light_('year6'): road6(c, x, y, s, t, 'year6', bury=.3, cover=.9); driverhead6(c, x, y, s, t, lerp(12, -6, up), 0, 40, mood='scared' if up > .4 else 'sad', look=(lerp(-.2, .9, up), lerp(1.2, -.4, up)), spark=.9 * up, tilt=.16 * (1 - up))
    bliz6(c, t, .9, 1.0, .06); vignette(c, .5)
def s_you(c, t, u, d):
    """The same picture as a year ago, seen from here."""
    c.set_source_rgb(*rgb('120F36')); c.paint(); z = 1.0 + .10 * ease(u / d)
    with Look(c, 960 + 4 * noise(t * 5), 500 + 3 * noise(t * 4, 1), z): glow(c, 900, 420, 900, SUN, .28); bust(c, 960, 520, 285, t, shiver=.4, mood='scared', look=(.8, -.3), spark=1.0 + .15 * noise(t * 2), hands=((-3, 6), (3, 6)), front=(False, False))
    vignette(c, .72)
def s_ofyou(c, t, u, d):
    """Two of the same face, and one of them has the light."""
    k = ease((t - A('x2', 10) + .05) / .3)
    c.save(); c.rectangle(0, 0, 948, H); c.clip(); c.set_source_rgb(*rgb('120F36')); c.paint(); glow(c, 700, 420, 700, SUN, .26); bust(c, 474, 470, 200, t, shiver=.5, mood='scared', look=(1.0, -.2), spark=1.0, hands=((-3, 6), (3, 6)), front=(False, False)); frost6(c, -40, -60, 1010, 1200, .34, 6); c.restore()
    c.save(); c.rectangle(972, 0, 948, H); c.clip(); field6(c, t, hz=380); bliz6(c, t, .9, 1.0, .10); glow(c, 1260, 700, 800, SUN, .40)
    with light_('year6', .94): kbust6(c, 1446, 470, 200, t, hands=((-1.42, 1.35), (1.05, 3.3)), bends=(-1, -1), mood='scared' if k < .5 else 'sad', look=(-1.0, -.1 + .3 * k), spark=1 if k < .5 else None); lantern6(c, 1446 - 1.42 * 200, 470 + 1.42 * 200, 210, 1, t, .05 * math.sin(t * 3)); c.new_path(); c.arc(1446 - 1.42 * 200, 470 + 1.40 * 200, 52, 0, 7); fill_stroke(c, Q(EMBER), 17, inkk())
    c.restore(); c.rectangle(945, 0, 30, H); fillc(c, INK); c.rectangle(954, 0, 12, H); fillc(c, PAPER); vignette(c, .45)
def farcar(c, t, x=1500, y=610, s=360, door=0.0, h=0.0, driver=None, **k):
    with light_('year6'): road6(c, x, y, s, t, 'year6', hazard=h, bury=k.pop('bury', .3), cover=k.pop('cover', .9), driver=driver, door=door, **k)
def s_onestep(c, t, u, d):
    """One step too many."""
    k = ease((t - T_STEP) / .45); x = lerp(560, 640, k)
    with Look(c, cam(u, d, 960, 990), 550, cam(u, d, 1.0, 1.05)):
        field6(c, t); farcar(c, t, driver=dict(mood='scared', look=(-.9, .1))); soft(c, 1060, 860, 560, 110, rgb('1C2C66'), .50)
        with light_('year6', .90): ribtaut(c, x - 40, 742 , t, slack=-6 * k); keep6(c, x, 930, 540, t, 1, feet=((-.09 - .05 * k, 0), (.09 + .10 * k, -.05 * math.sin(math.pi * k))), hands=((-.24 - .04 * math.sin(t * 7), -.10), (.17, .10)) if t < T_STEP else ((-.20, .02), (.24, .06)), lan=1, mood='calm' if t < T_STEP else 'happy', look=(.8, -.1), bare=True, lean=.08 * k)
        bliz6(c, t, .9, 1.0, .10)
    vignette(c, .42)
def himout6(c, x, y, s, t, k):
    """He leans out of the open door. In the units of the car."""
    if k <= .02: return
    z = s / 1000; ink = inkk(); c.save(); c.translate(x - s / 2, y); c.scale(z, z); hx, hy = lerp(520, 705, k), lerp(-352, -398, k); line(c, [(560, -180), (hx - 20, hy + 96)], 118, ink); line(c, [(560, -180), (hx - 20, hy + 96)], 88, Q(TEAL)); line(c, [(hx - 20, hy + 90), (hx + 70, hy + 150)], 46, ink); line(c, [(hx - 20, hy + 90), (hx + 70, hy + 150)], 28, Q(TEAL)); c.new_path(); c.arc(hx + 76, hy + 152, 22, 0, 7); fill_stroke(c, Q(EMBER), 10, ink); line(c, [(610, -190), (655, -20)], 52, ink); line(c, [(610, -190), (655, -20)], 30, Q('3A3F70')); rr(c, 628, -44, 74, 48, 16); fill_stroke(c, Q(EMBER), 10, ink); head(c, hx, hy, 62, mood='scared', look=(.9, 0), halo=False); c.restore()
def s_dooropens(c, t, u, d):
    """The door."""
    k = dooropen(t)
    with Look(c, cam(u, d, 960, 1010), 540, cam(u, d, 1.0, 1.10)):
        field6(c, t); glow(c, 1060, 640, 560 * k, SUN, .4 * k)
        with light_('year6'): road6(c, 880, 900, 1160, t, 'year6', bury=.25, cover=.9, driver=dict(mood='scared', look=(.8, 0)) if k < .3 else None, door=k); himout6(c, 880, 900, 1160, t, ease((k - .3) / .6))
        bliz6(c, t, 1.0, 1.0, .10)
    vignette(c, .45)
BETW = lambda x: 46 + 120 * (1 - ease((x - 300) / 300)) + 90 * ease((x - 1300) / 220)
def s_between(c, t, u, d):
    """What lies between the two of them."""
    q = pop(t, A('x4', 14) - .08, .3); k = dooropen(t)
    with Look(c, cam(u, d, 960, 960), 560, cam(u, d, 1.0, 1.05)):
        def on(c):
            with light_('year6', .90): road_end6(c, t, 'year6', 560); road6(c, 1700, 420, 470, t, 'year6', bury=.1, cover=.9, door=k); himout6(c, 1700, 420, 470, t, 1.0); coatfar(c, 250, 560, 370, t, mood='scared', look=(.8, .1), hands=((-.15, .19), (.19, .02)))
            for i in range(7): a_ = pop(t, A('x4', 4) + .06 * i, .2); (c.save(), c.translate(1470 - 150 * i, 500 + 10 * (i % 2)), c.scale(a_, a_), oval(c, 0, 0, 24, 11), fillc(c, SUN, .85), c.restore()) if a_ > .02 else None
        cut6(c, t, 'year6', 560, BETW, on=on, creek=1.0, hz=300, light=.9); inches6(c, 860, 560, 606, '2 INCHES', q, rgb('FF6A5A'))
    vignette(c, .35)
def s_dangerous(c, t, u, d):
    """And he looks at what he has in his hand."""
    k = ease((t - A('x4', 25)) / .3); sw = .06 * math.sin(t * 2.7)
    with Look(c, cam(u, d, 960, 900), 540, cam(u, d, 1.0, 1.14)):
        field6(c, t, hz=360)
        with light_('year6', .96): X, Y, r = 1180, 440, 190; kbust6(c, X, Y, r, t, hands=((-2.35, .30), (1.05, 3.3)), bends=(-1, -1), mood='calm' if k < .5 else 'sad', look=(-1.0, .5), spark=None); lantern6(c, X - 2.35 * r, Y + .33 * r, 380, 1, t, sw); c.new_path(); c.arc(X - 2.35 * r, Y + .33 * r, 56, 0, 7); fill_stroke(c, Q(EMBER), 18, inkk())
        bliz6(c, t, .8, 1.0, .06)
    vignette(c, .5)
def s_goback(c, t, u, d):
    k = ease((t - T_BACK - .1) / .5); x = lerp(640, 520, k); kd = dooropen(t)
    with Look(c, 960, 550, cam(u, d, 1.04, 1.0)):
        field6(c, t); farcar(c, t, 1480, 640, 480, door=kd, driver=dict(mood='scared', look=(-.9, .1)) if kd < .4 else None); (himout6(c, 1480, 640, 480, t, ease((kd - .3) / .6)) if kd > .35 else None); soft(c, 1060, 880, 560, 110, rgb('1C2C66'), .50)
        with light_('year6', .90): ribtaut(c, x - 40, 742, t, slack=22 * k); keep6(c, x, 930, 540, t, 1, feet=TIw(t * 8) if k < 1 else None, hands=((-.16, .18), (.18, .08)), lan=1, mood='scared', look=(.8, -.1), bare=True, lean=-.10 * (1 - abs(2 * k - 1)))
        bliz6(c, t, .9, 1.0, .10)
    vignette(c, .42)
def s_fine(c, t, u, d):
    """Fine."""
    on = lampon(t); X, Y, r = 1060, 450, 200
    with Look(c, 960, 540, cam(u, d, 1.0, 1.06)):
        field6(c, t, 'year6' if on > .5 else 'mid6', hz=360)
        with light_('year6', lerp(.60, .96, on)): kbust6(c, X, Y, r, t, hands=((-1.75, 1.10), (1.05, 3.3)), bends=(-1, -1), mood='smug' if on > .5 else 'calm', look=(-.9, .5) if on > .5 else (.8, 0)); lx, ly = X - 1.75 * r, Y + 1.13 * r; lantern6(c, lx, ly, 300, on, t, .03 * math.sin(t * 3)); c.new_path(); c.arc(lx, ly, 54, 0, 7); fill_stroke(c, Q(EMBER), 18, inkk())
        bliz6(c, t, .8, 1.0, .06)
    c.set_source_rgba(.01, .01, .05, .34 * (1 - on)); c.paint(); vignette(c, .5)
def windowshot(c, t, u, d, tod, dy, dark=0.0, light=0.0, z=(3.4, 3.9), smoke=0.0, fr=0.0, **face):
    x, y, s = 980, 780, 620; wx, wy = winat(x, y, s)
    with Look(c, wx + 30, wy + 20, cam(u, d, *z)):
        field6(c, t, tod); 
        with light_(tod, .60 + .30 * light): road6(c, x, y, s, t, tod, bury=.3, cover=.9, shade=.14 + .14 * dark); driverhead6(c, x, y, s, t, dy, 0, 42, **face)
        if light > .02: glow(c, wx + 160, wy - 30, 260, SUN, .34 * light)
        if fr > .01: k = s / 1000; c.save(); c.translate(x - s / 2, y); c.scale(k, k); c.new_path(); c.move_to(380, -322); [c.line_to(*p) for p in ((380, -434), (516, -436), (566, -424), (632, -322))]; c.close_path(); c.clip(); c.set_source_rgba(.88, .94, 1, .85 * fr); c.paint(); c.restore()
    if dark > .01: c.set_source_rgba(.01, .01, .05, dark); c.paint()
def s_headdown(c, t, u, d):
    """Without the light he stays. And he goes to sleep."""
    k = ease((t - T_DOWN) / .9); nod = .25 * abs(math.sin((t - S0('x5')) * 1.6)) * (t < T_DOWN); windowshot(c, t, u, d, 'mid6', lerp(-2, 52, k) + 10 * nod, .26, 0, mood='tired' if t < T_DOWN else 'woozy', blink=1 if k > .15 or nod > .22 else 0, look=(.2, .6), tilt=.30 * k); bliz6(c, t, .9, 1.0, .05); vignette(c, .6)
def s_sleepy(c, t, u, d):
    """The warning sign is a yawn."""
    a = A('x6', 12); k = ease((t - a) / 1.0); q = pop(t, A('x6', 16) - .05, .3); bl = 1 if (t > a + .5 and (t * .55) % 1 > .35) or (t * .8) % 1 > .86 else 0
    with Look(c, 960, 540, cam(u, d, 1.0, 1.10)): incar6(c, t, 'mid6', lerp(.45, .62, u / d), None, lambda c: bust(c, 960, 520 + 16 * k, 150, t, mood='tired' if t < a else 'woozy', look=(0, .3 + .5 * k), tilt=.16 * k * math.sin(t * 1.3), blink=bl, shiver=.5 * (1 - k), hands=((-.5, 2.2), (.5, 2.2))), sn=.9, clock_=hudclock(t), dark=.14)
    if q > .02: c.save(); c.translate(1330, 330); c.scale(q, q); c.rotate(.05 * math.sin(t * 8)); poly(c, [(0, -130), (138, 100), (-138, 100)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, SUN, 26); rr(c, -15, -56, 30, 90, 14); fillc(c, INK); c.new_path(); c.arc(0, 66, 18, 0, 7); fillc(c, INK); c.restore()
    vignette(c, .5)
def s_turnon(c, t, u, d):
    on = lampon(t); X, Y, r = 1060, 450, 200
    with Look(c, 960, 540, cam(u, d, 1.02, 1.08)):
        field6(c, t, 'mid6' if on < .5 else 'year6', hz=360)
        with light_('year6', lerp(.60, .96, on)): kbust6(c, X, Y, r, t, hands=((-1.75, 1.10), (1.05, 3.3)), bends=(-1, -1), mood='scared' if on < .5 else 'calm', look=(.9, 0)); lx, ly = X - 1.75 * r, Y + 1.13 * r; lantern6(c, lx, ly, 300, on, t, .03 * math.sin(t * 3)); c.new_path(); c.arc(lx, ly, 54, 0, 7); fill_stroke(c, Q(EMBER), 18, inkk())
        bliz6(c, t, .8, 1.0, .06); (glow(c, lx, ly + 180, 1500 * math.exp(-(t - T_ON) * 5), SUN_L, .7 * math.exp(-(t - T_ON) * 5)) if t > T_ON else None)
    c.set_source_rgba(.01, .01, .05, .34 * (1 - on)); c.paint(); vignette(c, .5)
def s_headup(c, t, u, d):
    k = out_back(clamp((t - T_UP) / .28), 1.8) if t > T_UP else 0; windowshot(c, t, u, d, 'year6', lerp(46, -4, k), 0, 1, (3.6, 3.9), mood='scared' if k > .4 else 'woozy', blink=0 if k > .3 else 1, look=(.9, -.2), spark=.9 * (k > .4), tilt=.26 * (1 - k)); bliz6(c, t, .9, 1.0, .05); vignette(c, .55)
def cartop6(c, x, y, s, rot=0.0, who=True, t=0.0):
    ink = inkk(); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lw = .022; rr(c, -.50, -.24, 1.0, .48, .11); fill_stroke(c, Q(TEAL), lw, ink); rr(c, -.36, -.20, .60, .40, .09); fill_stroke(c, mix(rgb('1B2154'), Q(TEAL), .1), lw, ink); rr(c, -.30, -.17, .40, .34, .07); fill_stroke(c, Q('F6F9FF'), lw, ink); [(rr(c, .44, j * .16 - .035, .07, .07, .02), fill_stroke(c, Q('FFF3B8'), lw * .7, ink)) for j in (-1, 1)]; c.restore()
def s_core(c, t, u, d):
    """Near enough, and far enough: the whole thing from above."""
    a, b = A('x7', 5) - .1, A('x7', 11) - .1; e = ease(u / .8); near = clamp((u - .55) / .5) * (1 - clamp((u - 1.15) / .4)); farr = clamp((u - 1.6) / .4) * (1 - clamp((u - 2.2) / .4)); cx, cy = 1300, 520; R1, R2 = 300, 860; x = cx - lerp(lerp(590, 230, ease(near)), 1010, ease(farr)); ph = .02 * math.sin(t * 2)
    with Look(c, cam(u, d, 930, 960), 540, cam(u, d, 1.02, 1.0)):
        top6(c, t, 'year6', 1.0, 0, 0, 5); 
        with light_('year6', .92):
            for r, col, on in ((R2, rgb('FFC23D'), pop(t, a)), (R1, rgb('FF5A4A'), pop(t, b))):
                c.new_path(); c.set_dash([44, 30], t * 20); c.arc(cx, cy, r * (.96 + .04 * min(1, max(e, on))), 0, 7); c.set_source_rgba(*col, .95 if on > .05 else .45); c.set_line_width(13 if on > .05 else 8); c.stroke(); c.set_dash([])
            c.save(); c.new_path(); c.arc(cx, cy, R2, 0, 7); c.new_sub_path(); c.arc(cx, cy, R1, 0, 7); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.set_source_rgba(*SUN, .16 + .06 * math.sin(t * 4)); c.fill(); c.restore(); cartop6(c, cx, cy, 330, math.pi * .02)
        glow(c, x, cy + 20, 420, SUN, .75); glow(c, x, cy + 20, 150, SUN_L, .9); (glow(c, x, cy + 20, 500, rgb('FF3A2A'), .5 * near) if near > .02 else None); himtopcoat(c, x, cy + 20, 118, 0, t)
        for k_, X_, w, col in ((near, cx, 'HE COMES OUT', rgb('FF5A4A')), (farr, cx, 'HE FALLS ASLEEP', rgb('BFD0FF'))):
            if k_ > .02: c.save(); c.translate(X_, cy + 235); c.scale(k_, k_); text(c, w, 0, 0, 74, col, stroke=15); c.restore()
        for q, X, Y, w, ic in ((pop(t, A('x7', 10) - .25), 620, 176, 'AWAKE', 'eye'), (pop(t, A('x7', 17) - .15), 1300, 176, 'IN THE CAR', 'car')):
            if q > .02: c.save(); c.translate(X, Y); c.scale(q, q); wd = tw(w, 64) + 150; rr(c, -wd / 2, -58, wd, 116, 58); fill_stroke(c, rgb('1F8A50'), 11, INK); line(c, [(-wd / 2 + 40, 2), (-wd / 2 + 58, 22), (-wd / 2 + 92, -20)], 15, PAPER); text(c, w, 44, 23, 64, PAPER); c.restore()
    vignette(c, .35)
def himtopcoat(c, x, y, s, rot, t):
    ink = inkk(); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); oval(c, 0, 0, .34, .56); fill_stroke(c, Q(COAT), .06, ink); [(line(c, [(0, k * .44), (.40, k * .30)], .24, ink), line(c, [(0, k * .44), (.40, k * .30)], .14, Q(COAT))) for k in (-1, 1)]; c.new_path(); c.arc(.05, 0, .33, 0, 7); fill_stroke(c, Q('FF6438'), .06, ink); c.new_path(); c.move_to(.22, -.24); c.curve_to(.54, -.24, .64, -.10, .64, 0); c.curve_to(.64, .10, .54, .24, .22, .24); c.curve_to(.30, .10, .30, -.10, .22, -.24); c.close_path(); fill_stroke(c, mix(Q('FF6438'), ink, .16), .05, ink); c.new_path(); c.arc(.56, .28, .15, 0, 7); fill_stroke(c, rgb('FFE9A0'), .06, ink); c.restore()

# ---------------- all night ----------------
def s_watch(c, t, u, d):
    """Snow falls on him. He does not move."""
    k = u / d
    with Look(c, 960, 550, cam(u, d, 1.0, 1.08)):
        field6(c, t, 'mid6', hz=430); farcar(c, t, 1290, 600, 320, driver=dict(mood='calm', look=(-.8, 0)))
        with light_('mid6', .92): swan6(c, 250, 940, 460, 7, t, None, .6 + .4 * k, hook=True, bury=.5 * k, facing=-1); ribtaut(c, 700, 846, t, y0=900); kaway6(c, 800, 1010, 600, 0, t, True, lan=1, look=.03 * math.sin(t * .8)); heap6(c, 800 - 74 * k, 800 + 74 * k, 1010 - 600 * .925, 44 * k, 3, None, 9); heap6(c, 640, 960, 1012, 70 * k, 6)
        bliz6(c, t, .9, 1.0, .10)
    vignette(c, .45)
def pie6(c, x, y, r, v, words, col=SUN, k=1.0):
    """Minutes on a round clock. v: 0..60."""
    if k <= .02: return
    c.save(); c.translate(x, y); c.scale(k, k); c.new_path(); c.arc(0, 0, r, 0, 7); fill_stroke(c, PAPER, r * .12, INK); c.new_path(); c.move_to(0, 0); c.arc(0, 0, r * .84, -math.pi / 2, -math.pi / 2 + 2 * math.pi * v / 60); c.close_path(); fillc(c, col); [line(c, [(math.cos(a) * r * .72, math.sin(a) * r * .72), (math.cos(a) * r * .86, math.sin(a) * r * .86)], r * .05, INK) for a in [math.pi * i / 6 for i in range(12)]]; a = -math.pi / 2 + 2 * math.pi * v / 60; line(c, [(0, 0), (math.cos(a) * r * .74, math.sin(a) * r * .74)], r * .09, INK); text(c, words, 0, r * 1.52, r * .46, PAPER, stroke=r * .10); c.restore()
def plume6(c, x, y, s, t, k=1.0):
    for i in range(12):
        v = (t * .55 + i / 12) % 1; a = k * .55 * (1 - v) * min(1, v * 6)
        if a > .01: puff(c, x - s * 1.5 * v + 12 * math.sin(i * 2.1 + t), y - s * .55 * v * v - s * .1 * v, s * (.06 + .24 * v), (.90, .93, .98), a)
def s_engine(c, t, u, d):
    """Ten minutes, every hour."""
    j = 2.0 * math.sin(t * 61)
    with Look(c, 960, 540, cam(u, d, 1.0, 1.04)):
        field6(c, t, 'mid6'); plume6(c, 420, 780, 330, t)
        with light_('mid6'): road6(c, 960, 880 + j, 1080, t, 'mid6', bury=.2, cover=.9, driver=dict(mood='happy', look=(.2, 0)), lights=.0)
        bliz6(c, t, .9, 1.0, .10); pie6(c, 1500, 330, 118, 10 * ease((t - A('y1', 16)) / .7), '10 MIN', rgb('39C46D'), pop(t, A('y1', 16) - .15))
    vignette(c, .42)
def teal_hands(t, k, y0=760, col=TEAL, fur=PAPER):
    def f(c):
        for j in (-1, 1): ph = t * 7 + (0 if j < 0 else math.pi); hx, hy = 780 + j * 150 + 40 * math.sin(ph) * j, y0 + 60 - 70 * max(0, math.sin(ph)); a = (780 + j * 620, H + 180); line(c, [a, (hx, hy)], 150, inkk()); line(c, [a, (hx, hy)], 108, Q(col)); d_ = math.atan2(hy - a[1], hx - a[0]); c.save(); c.translate(hx, hy); c.rotate(d_); rr(c, -74, -66, 46, 132, 18); fill_stroke(c, Q(fur), 17, inkk()); c.new_path(); c.arc(8, 0, 62, 0, 7); fill_stroke(c, Q(EMBER), 18, inkk()); c.restore(); R = random.Random(int(t * 14) + j); [puff(c, hx + R.uniform(-130, 130), hy - R.uniform(20, 210), R.uniform(8, 26), Q('FFFFFF'), .9) for _ in range(5) if math.sin(ph) > 0]
    return f
def s_digs(c, t, u, d):
    """First the pipe. Always."""
    k = ease(u / (d * .7)); pipe6(c, t, lerp(.75, .10, k), 0, 'mid6', 0, k, .8, front=teal_hands(t, k), red=.2); vignette(c, .45)
def s_proud(c, t, u, d):
    with Look(c, 960, 520, cam(u, d, 1.0, 1.08)):
        field6(c, t, 'mid6', hz=360)
        with light_('mid6', .98): X, Y, r = 1000, 480, 190; kbust6(c, X, Y, r, t, hands=((-1.60, 1.75), (1.05, 3.3)), bends=(-1, -1), mood='happy', look=(.6, 0), tilt=-.04); snowhat6(c, X, Y, r, 1.0); lantern6(c, X - 1.60 * r, Y + 1.78 * r, 230, 1, t, .04 * math.sin(t * 2.4)); c.new_path(); c.arc(X - 1.60 * r, Y + 1.76 * r, 50, 0, 7); fill_stroke(c, Q(EMBER), 17, inkk())
        bliz6(c, t, .8, 1.0, .06)
    vignette(c, .45)
def clearball6(c, x, y, r, t, fig, tod='four6', k=1.0):
    """The other way round: a round piece of a clear night, in the middle of the storm."""
    c.save(); c.new_path(); c.arc(x, y, r * k, 0, 7); c.clip(); c.translate(x, y); c.scale(r / 540, r / 540); c.translate(-960, -540); lake6(c, t, tod, hz=440, seed=3, trees=1.0); shore6(c, tod, 800, 30, 2); fig(c); c.restore()
    R = random.Random(9); c.new_path(); c.arc(x, y, r * k, 0, 7); c.set_source_rgba(.86, .92, 1, .35); c.set_line_width(r * .05); c.stroke()
    for i in range(34): a = R.uniform(0, 6.3) + t * R.uniform(.5, 1.1); q = r * k * R.uniform(.98, 1.10); L_ = R.uniform(.10, .5); [line(c, [(x + math.cos(a + L_ * v) * q, y + math.sin(a + L_ * v) * q), (x + math.cos(a + L_ * (v + .15)) * q, y + math.sin(a + L_ * (v + .15)) * q)], r * .014 * math.sin(math.pi * (v + .1)), (1, 1, 1), .55) for v in (0, .15, .3, .45, .6, .75)]
def tinybeach(t, wave=0.0, turn=0.0, bino=1.0, s=330, x=1010, **f):
    def fig(c):
        with light_('four6', .86):
            stand6(c, 1330, 930, 560, t, None, lamp=.5, lan=1); chair6(c, 640, 930, 340)
            q = math.cos(math.pi * turn); c.save(); c.translate(x, 0); c.scale(max(.12, abs(q)), 1); c.translate(-x, 0)
            if q >= 0: TI.him29(c, x, 985, s, t, 'old', facing=-1, lit=.92, mood='calm', look=(.5, 0), hands=((.12, -.11), (.16, -.10)) if bino > .5 else ((-.14, .19), (lerp(.15, .20, wave), lerp(.19, -.34 + .03 * math.sin(t * 10), wave))), **f); (c.save(), c.translate(x - s * .15, 985 - s * .66), binoc6(c, 0, 0, s * .22), c.restore()) if bino > .5 else None
            else: back6(c, x, 985, s, t)
            c.restore()
    return fig
def s_tinyguy(c, t, u, d):
    """Through the storm: a clear night, a beach, and somebody very small."""
    k = out_cubic(u / .5)
    with Look(c, cam(u, d, 960, 1060), 540, cam(u, d, 1.0, 1.18)):
        field6(c, t, 'year6', hz=430, px=700); bliz6(c, t, 1.0, 1.0, .20); clearball6(c, 1220, 480, 330, t, tinybeach(t), k=max(.05, k))
        with light_('year6', .92): bback6(c, 470, 620, 128, t, coat=True); lantern6(c, 690, 900, 170, 1, t, .04 * math.sin(t * 3))
        bliz6(c, t, .5, 1.0, 0, layers=(0,))
    vignette(c, .42)
def s_abouttowave(c, t, u, d):
    """He waves. And over there it takes a moment."""
    w = between(t, T_WAVE2, 9e9, .2); w2 = between(t, T_WAVE2 + .62, 9e9, .2)
    with Look(c, 960, 540, cam(u, d, 1.0, 1.04)):
        field6(c, t, 'year6', hz=430, px=700); bliz6(c, t, 1.0, 1.0, .20); clearball6(c, 1270, 470, 430, t, tinybeach(t, w2, 0, 0 if t > T_WAVE2 + .5 else 1, 400, 900))
        with light_('year6', .92): bback6(c, 450, 640, 134, t, up=(0, w), wag=math.sin((t - T_WAVE2) * 9.5) * w, coat=True); lantern6(c, 230, 860, 170, 1, t, .04 * math.sin(t * 3))
        bliz6(c, t, .5, 1.0, 0, layers=(0,))
    vignette(c, .42)
def s_pointlan(c, t, u, d):
    """He points at the lantern on its hook. The small one looks everywhere else."""
    a = T_PT2; k = ease((t - a) / .25); tr = ease((t - a - .75) / .5) * (1 - ease((t - A('y2', 21) - .2) / .5)); q = pop(t, A('y2', 23) - .05) * (1 - ease((t - A('y2', 25) + .1) / .2))
    with Look(c, cam(u, d, 960, 1000), 540, cam(u, d, 1.04, 1.12)):
        field6(c, t, 'year6', hz=430, px=700); bliz6(c, t, 1.0, 1.0, .20); clearball6(c, 1270, 470, 430, t, tinybeach(t, 0, tr, 0, 400, 900)); 
        if q > .02: c.save(); c.translate(1235, 235); c.scale(q, q); text(c, '?', 0, 0, 130, SUN, stroke=20); c.restore()
        with light_('year6', .92):
            X, Y, r = 450, 640, 134; ink = inkk(); h = (lerp(X + 180, X + 330, k), lerp(Y + 420, Y + 110, k)); a_ = (X + r * .9, Y + r * 1.8); e = joint(*a_, *h, r * 1.35, r * 1.3, -1); line(c, [a_, e, h], r * .66, ink); line(c, [a_, e, h], r * .45, Q(COAT)); d_ = math.atan2(h[1] - e[1], h[0] - e[0]); c.save(); c.translate(*h); c.rotate(d_); rr(c, -r * .36, -r * .33, r * .24, r * .66, r * .09); fill_stroke(c, Q(FURC), r * .09, ink); line(c, [(r * .2, -r * .05), (r * .62, -r * .05)], r * .28, ink); line(c, [(r * .2, -r * .05), (r * .62, -r * .05)], r * .15, Q(EMBER)); c.new_path(); c.arc(r * .10, 0, r * .30, 0, 7); fill_stroke(c, Q(EMBER), r * .10, ink); c.restore(); bback6(c, X, Y, r, t, coat=True); lantern6(c, 230, 860, 170, 1, t, .04 * math.sin(t * 3))
        bliz6(c, t, .5, 1.0, 0, layers=(0,))
    vignette(c, .42)
def s_ribbon3(c, t, u, d):
    """Three o'clock: the other one ties the ribbon on, as he did."""
    k = clamp((t - A('y3', 5) + .1) / .5)
    with Look(c, cam(u, d, 960, 920), 540, cam(u, d, 1.0, 1.06)):
        field6(c, t, 'three6'); 
        with light_('three6'): road6(c, 1080, 900, 1000, t, 'three6', bury=.3, cover=1.0, ribbon=330 * ease(k) if k > .02 else None); youngwalk6(c, 660, 905, 470, t, 0, boots='new', mood='cold', look=(.6, -.6), hands=((.18, -.40 + .02 * math.sin(t * 11)), (.22, -.36 + .02 * math.cos(t * 11))))
        bliz6(c, t, 1.0, 1.0, .10)
    vignette(c, .42)
def s_next(c, t, u, d):
    with Look(c, 960, 520, cam(u, d, 1.04, 1.12)):
        field6(c, t, 'three6', hz=360)
        with light_('three6', .98): X, Y, r = 960, 490, 200; kbust6(c, X, Y, r, t, hands=((-1.60, 1.75), (1.05, 3.3)), bends=(-1, -1), mood='sad', look=(.8, .1)); snowhat6(c, X, Y, r, .8); lantern6(c, X - 1.60 * r, Y + 1.78 * r, 230, 1, t, .04 * math.sin(t * 2.4)); c.new_path(); c.arc(X - 1.60 * r, Y + 1.76 * r, 52, 0, 7); fill_stroke(c, Q(EMBER), 17, inkk())
        bliz6(c, t, .8, 1.0, .06)
    vignette(c, .5)
def sl_ribbon(c): c.rectangle(-700, -400, 1400, 800); fillc(c, '35509A'); c.rectangle(-700, 60, 1400, 400); fillc(c, 'A4B8EA'); car(c, 40, 220, 760, lights=0, cover=.8, bury=.25, ribbon=300, shade=.05); text(c, '3 AM', 430, -170, 110, SUN)
def sl_splat(c): c.rectangle(-700, -400, 1400, 800); fillc(c, '2E3478'); rr(c, -430, -230, 860, 470, 80); fillc(c, '6E93C8'); splat6(c, 60, -10, 130); text(c, '4 AM', 430, -190, 110, SUN)
def sl_out(c): c.rectangle(-700, -400, 1400, 800); fillc(c, '0B0C22'); bust(c, -20, 60, 170, 0, mood='woozy', blink=1, tilt=.35, look=(0, .8), halo=False); [text(c, 'Z', 230 + 70 * i, -90 - 70 * i, 70 + 20 * i, rgb('8E97C4')) for i in range(3)]; text(c, '3:40', -430, -190, 100, rgb('8E97C4'))
def s_slides2(c, t, u, d):
    """One slide too many: he clicks it away."""
    a = A('y3', 26) - .05; e = a + .95; i = 0 if t < a else 1 if t < e else 2; b = min(abs(t - a), abs(t - e)); on = clamp(b / .07); showroom6(c, t); screen6(c, t, (sl_ribbon, sl_out, sl_splat)[i], 960, 400, 1240, 660, max(.25, on))
    with light_('four6', .86): p = .04 * math.sin(t * 5); line(c, [(1640, 700), (1420, 560 + 200 * p)], 16, inkk()); line(c, [(1640, 700), (1420, 560 + 200 * p)], 7, Q('C99A6A'))
    bust(c, 1740, 590, 104, t, hands=((-1.0, 1.15), (1.0, 3.3)), mood='smug' if i == 0 else 'shock' if i == 1 else 'happy', look=(-.8, -.2) if i < 2 else (0, 0), blink=0)
    import assets_ridge as RG, assets_bin as BI
    with light_('mid6', .55): RG.dogback31(c, 330, 960, 128, t, .55, .25 * ease((t - a) / .3) * (1 - ease((t - e - .5) / .4))); BI.crowhead27(c, 1460, 985, 92, t, talk=talk('y3', t) * .8 if t < a else 0, lit=.62, face=-1, tilt=-.3 * ease((t - a) / .3))
    vignette(c, .4)
def sleeper(t, y=545, tilt=.34, br=1.0): return lambda c: bust(c, 960 + 10, y + 7 * math.sin(t * 1.7) * br, 148, t, mood='woozy', blink=1, tilt=tilt, look=(.3, .9), hands=((-.7, 2.5), (.6, 2.5)))
def s_asleep(c, t, u, d):
    """He fell asleep."""
    with Look(c, 960, 530, cam(u, d, 1.06, 1.18)): incar6(c, t, 'three6', .62, (690, 300, .7), sleeper(t), sn=.7, clock_=hudclock(t), dark=.24)
    [text(c, 'Z', 1190 + 62 * i + 10 * math.sin(t * 2 + i), 330 - 74 * i - 14 * math.sin(t * 1.4 + i), 60 + 18 * i, rgb('BFD0FF')) for i in range(3) if u > .25 + .3 * i]; vignette(c, .62)

# ---------------- four o'clock ----------------
def s_freeze(c, t, u, d):
    """The flowers of ice close over the light."""
    k = ease(ramp(t, S0('z1') - .1, A('z1', 8) + .3))
    with Look(c, cam(u, d, 900, 820), cam(u, d, 480, 420), cam(u, d, 1.10, 1.35)): incar6(c, t, 'three6', lerp(.45, 1.0, k), (690, 300, 1.0 - .95 * k), sleeper(t), sn=.7 * (1 - .8 * k), clock_=hudclock(t), dark=.18)
    vignette(c, .58)
def s_key(c, t, u, d):
    """Four o'clock: his hand knows the way to the key. The rest of him does not wake up."""
    k = ease((t - T_ENG + .75) / .5) * (1 - ease((t - T_ENG - .25) / .4)); on = t > T_ENG; j = 2.4 * math.sin(t * 61) * on; half = T_ENG - .55 < t < T_ENG + .2
    with Look(c, cam(u, d, 980, 1040), 540 + j, cam(u, d, 1.04, 1.12)): incar6(c, t, 'three6', 1.0, None, lambda c: bust(c, 970, 543 - 8 * k, 148, t, mood='woozy', blink=0 if half else 1, tilt=lerp(.34, .12, k), look=(.8, .8), hands=((-.7, 2.5), (lerp(.6, 3.6, k), lerp(2.5, 2.05, k)))), sn=.1, clock_=hudclock(t), dark=.18)
    vignette(c, .55)
def s_engineon(c, t, u, d):
    """Ten. Twenty. Thirty. Nobody turns it off."""
    j = 2.2 * math.sin(t * 61) * (t > T_ENG); T3 = (A('z1', 17) - .05, A('z1', 19) - .05, A('z1', 20) - .05); n = sum(1 for a in T3 if t > a); v = sum(10 * ease((t - a) / .35) for a in T3); col = (rgb('39C46D'), rgb('39C46D'), SUN, rgb('F0384A'))[n]
    with Look(c, 960 + (0 if n < 3 else 5 * noise(t * 9)), 540, cam(u, d, 1.0, 1.08)):
        field6(c, t, 'three6'); plume6(c, 420, 780, 330, t, clamp((t - T_ENG) / .5))
        with light_('three6'): road6(c, 960, 880 + j, 1080, t, 'three6', ribbon=330, bury=.42, cover=1.0); driverhead6(c, 960, 880 + j, 1080, t, 34, 0, 40, mood='woozy', blink=1, tilt=.3); x, y = 960 - 540, 880
        k = .85 * 1.0; c.save(); c.translate(420, 880 + j); c.scale(1.08, 1.08); [(c.new_path(), c.move_to(*P_[0]), [c.line_to(*p) for p in P_[1:]], c.close_path(), fillc(c, (.86, .93, 1), .72)) for P_ in (((138, -322), (166, -424), (350, -434), (350, -322)), ((380, -322), (380, -434), (516, -436), (566, -424), (632, -322)))]; c.restore()
        bliz6(c, t, 1.0, 1.0, .10); kk = pop(t, T3[0] - .1); b_ = max([math.exp(-(t - a) * 6) if t > a else 0 for a in T3]); pie6(c, 1520, 340, 128, v, f'{max(10, 10 * n)} MIN', col, kk * (1 + .12 * b_))
    vignette(c, .45)
def s_smokestops(c, t, u, d):
    """The smoke stops. The car still shakes."""
    j = 3.0 * math.sin(t * 61)
    with Look(c, cam(u, d, 700, 640), cam(u, d, 640, 690), cam(u, d, 1.25, 1.55)):
        field6(c, t, 'three6'); plume6(c, 420, 780, 330, t, 1 - ease((t - T_STOP + .25) / .6))
        with light_('three6'): road6(c, 960, 880 + j, 1080, t, 'three6', ribbon=330, bury=.55, cover=1.0)
        if t > A('z1', 26): [line(c, [(330 - 26 * i, 640 + 60 * q - 30 * i), (318 - 26 * i, 680 + 60 * q - 30 * i)], 9, PAPER, .8 * (.5 + .5 * math.sin(t * 30))) for i in range(2) for q in range(3)]
        bliz6(c, t, 1.0, 1.0, .10)
    vignette(c, .5)
def s_buried(c, t, u, d):
    k = ease(ramp(t, S0('z2') - .1, A('z2', 4))); pipe6(c, t, lerp(.35, 1.0, k), .5 * (1 - ease((t - S0('z2')) / .5)), 'three6', 1.0, 0, 1.0); gust6(c, t, .7, 5, 10); vignette(c, .5)
def s_co(c, t, u, d):
    """Here it is, drawn. In real life one sees nothing."""
    a = A('z2', 9) - .1; vis = 1 - .94 * ease((t - A('z2', 11)) / .5); R = random.Random(4)
    def over(c):
        for i in range(9): v = clamp((t - S0('z2') - 2.2 - .16 * i) / 1.3); x = lerp(120 + 80 * (i % 3), R.uniform(380, 1560), ease(v)); y = lerp(1000, R.uniform(180, 760), ease(v)) + 14 * math.sin(t * 1.6 + i); (co6(c, x, y, 56 + 10 * (i % 3), .92 * vis * clamp(v * 3)) if v > 0 else None)
    with Look(c, 960, 540, cam(u, d, 1.0, 1.06)): incar6(c, t, 'three6', 1.0, None, sleeper(t, br=.6), sn=.1, clock_=hudclock(t), dark=.16, over=over)
    q = pop(t, A('z2', 16) - .1); (c.set_source_rgba(.62, .05, .12, .10 + .08 * math.sin(t * 6)), c.paint()) if t > a else None; vignette(c, .55)
def s_goes(c, t, u, d):
    """Somebody has to go over there. He looks left. He looks right."""
    q = ramp(t, S0('z2') + 6.7, S1('z2') + .2); lk = math.sin(q * 2 * math.pi)
    with Look(c, 960, 520, cam(u, d, 1.0, 1.10)):
        field6(c, t, 'three6', hz=360)
        with light_('three6', .98): X, Y, r = 960, 490, 196; kbust6(c, X, Y, r, t, hands=((-1.60, 1.75), (1.05, 3.3)), bends=(-1, -1), mood='scared', look=(lk * 1.2, 0), tilt=.05 * lk); snowhat6(c, X, Y, r, .8); lantern6(c, X - 1.60 * r, Y + 1.78 * r, 230, 1, t, .04 * math.sin(t * 2.4)); c.new_path(); c.arc(X - 1.60 * r, Y + 1.76 * r, 52, 0, 7); fill_stroke(c, Q(EMBER), 17, inkk())
        bliz6(c, t, .9, 1.0, .08)
    vignette(c, .5)
def s_dontwait(c, t, u, d):
    """He is already on his way."""
    k = ease((u - .25) / 1.2); x = lerp(760, 1090, k); ph = t * 9
    with Look(c, lerp(900, 1000, k), 550, cam(u, d, 1.04, 1.0)):
        field6(c, t, 'three6'); farcar(c, t, 1640, 600, 300, ribbon=330)
        with light_('three6', .92): swan6(c, 420, 940, 560, 7, t, None, 1.0, hook=True, bury=.5, facing=1); ribtaut(c, x - 40, 748, t, slack=20); keep6(c, x, 940, 540, t, 1, feet=TIw(ph) if 0 < k < 1 else None, hands=((-.18, .16), (.18, .06)), lan=1, mood='cross' if u > .3 else 'scared', look=(.8, 0), lean=.16, bare=True)
        bliz6(c, t, 1.0, 1.0, .10)
    vignette(c, .45)
def s_leaves(c, t, u, d):
    """The hook on the beak is there for that."""
    a = A('z4', 3) + .1; k = ease((t - a) / .4); hung = t > a + .42; gone = ease((t - a - .9) / .5)
    with Look(c, cam(u, d, 960, 990), 540, cam(u, d, 1.0, 1.06)):
        field6(c, t, 'three6', hz=560, px=300)
        with light_('three6', .94):
            swan6(c, 520, 1560, 1500, 7, t, None, .9, lan=.05 * math.sin(t * 2.6) if hung else None, hook=True, look=.8, blink=1 if a + 1.0 < t < a + 1.13 else 0); lx, ly = 520 + 1500 * .570, 1560 - 1500 * .770
            hx, hy = lerp(1720, lx, k) + 460 * gone, lerp(760, ly, k) + 120 * gone; (lantern6(c, hx, hy, 1500 * .135, 1, t, .05 * math.sin(t * 5)) if not hung else None); c.save(); c.translate(hx, hy - 6); line(c, [(620, 260), (40, 16)], 150, inkk()); line(c, [(620, 260), (40, 16)], 108, Q(COAT)); c.save(); c.rotate(.40); rr(c, 40, -62, 44, 124, 18); fill_stroke(c, Q(FURC), 16, inkk()); c.restore(); c.new_path(); c.arc(0, 0, 60, 0, 7); fill_stroke(c, Q(EMBER), 18, inkk()); c.restore()
        bliz6(c, t, .8, 1.0, .06)
    vignette(c, .48)
def s_letgo(c, t, u, d):
    """The end of the ribbon."""
    a = A('z4', 14) - .02; k = ease((t - a) / .20); q = t - a
    with Look(c, 960, 540, cam(u, d, 1.0, 1.08)):
        field6(c, t, 'three6', hz=300, px=500)
        with light_('three6', .92):
            hx, hy = 1080, 560; P0 = [(lerp(-80, hx - 10, i / 24), lerp(620, hy, i / 24) + 5 * math.sin(i + t * 9)) for i in range(25)]
            if q <= 0: ribline6(c, P0, 40, t); line(c, [(hx + 10, hy + 20), (hx + 60, hy + 130), (hx + 40, hy + 210)], 58, inkk()); line(c, [(hx + 10, hy + 20), (hx + 60, hy + 130), (hx + 40, hy + 210)], 36, Q('F0283C', .8))
            else: ribline6(c, [(p[0] - 2300 * q - 300 * q * q, p[1] - 330 * q * (i / 24) + 60 * math.sin(i * .7 - t * 16) * (i / 24)) for i, p in enumerate(P0)], 40, t)
            line(c, [(1980, 900), (hx + 60, hy + 16)], 190, inkk()); line(c, [(1980, 900), (hx + 60, hy + 16)], 140, Q(COAT)); c.save(); c.translate(hx + 50, hy + 10); c.rotate(.36); rr(c, 20, -82, 56, 164, 22); fill_stroke(c, Q(FURC), 18, inkk()); c.restore()
            c.new_path(); c.arc(hx, hy, 84, 0, 7); fill_stroke(c, Q(EMBER), 22, inkk()); op = k
            for i in range(3): an = lerp(2.4 + .25 * i, 2.55 + .42 * i, op); L_ = lerp(44, 118, op); x2, y2 = hx + math.cos(an) * L_, hy + math.sin(an) * L_ - 26; line(c, [(hx - 20, hy - 10 + 10 * i), (x2, y2)], 64, inkk()); line(c, [(hx - 20, hy - 10 + 10 * i), (x2, y2)], 36, Q(EMBER))
        bliz6(c, t, .9, 1.0, .06)
    vignette(c, .48)
def s_nothing(c, t, u, d):
    """No boat, no boots."""
    x = lerp(860, 1130, u / d); ph = t * 7
    with Look(c, cam(u, d, 960, 1000), 550, cam(u, d, 1.0, 1.05)):
        field6(c, t, 'three6'); farcar(c, t, 1640, 600, 300, ribbon=330)
        with light_('three6', .90): swan6(c, 420, 940, 560, 7, t, None, 1.0, hook=True, bury=.5, lan=.05 * math.sin(t * 2.6)); trail6(c, [(660, 946), (x - 40, 946)], 20, 60, 60, 1, tod='three6', y0=900, y1=1000); keep6(c, x, 940, 500, t, 1, feet=TIw(ph), hands=((-.24, .02), (.26, .02)), mood='scared', look=(.8, .4), bare=True)
        bliz6(c, t, 1.0, 1.0, .10)
    vignette(c, .45)
def icecut6(c, t, y=600, thin=78, tod='three6', on=None, dark=1.0):
    """The ice from the side, so near that one sees how thin it is, and the water that runs under it."""
    field6(c, t, tod, hz=250); P = OC[tod]; grad(c, 0, y, 0, H, ((0, '1C5A84'), (.4, '0E3560'), (1, '051430'))); c.rectangle(-320, y, W + 640, H); c.fill(); R = random.Random(6)
    for i in range(26): v = (t * .55 * R.uniform(.7, 1.3) + R.random()) % 1; x = lerp(W + 200, -300, v); yy = y + 120 + 330 * R.random() + 30 * math.sin(v * 5 + i); L_ = R.uniform(110, 260); line(c, [(x, yy), (x - L_ * .5, yy + 9 * math.sin(i + t * 3)), (x - L_, yy + 4)], 8, (.80, .97, 1), .45 * math.sin(math.pi * v))
    top = [(x, y + 2 * math.sin(x * .02)) for x in range(-320, W + 341, 20)]; bot = [(x, y + thin + 6 * math.sin(x * .017 + 1) + 4 * math.sin(x * .05)) for x in range(-320, W + 341, 20)]; poly(c, top + bot[::-1]); g = cairo.LinearGradient(0, y, 0, y + thin); g.add_color_stop_rgb(0, *rgb('CFEAF8')); g.add_color_stop_rgb(1, *rgb('5C9AC0')); c.set_source(g); c.fill(); [line(c, [(x, y + R.uniform(8, thin * .7)), (x + R.uniform(30, 80), y + R.uniform(8, thin * .7))], 5, (1, 1, 1), .4) for x in [R.uniform(0, W) for _ in range(16)]]; line(c, top, 13, INK); line(c, bot, 10, INK, .85)
    if on: on(c)
def shin6(c, a, b, w):
    """A leg from the hem down: rolled-up trousers, and then only skin."""
    ink = inkk(); sk = mix((.05, .06, .2), mix(MOON, GOLD, SUNNY[0]), AMB[0] * .35 + .65); m = lerp2(a, b, .56); line(c, [a, b], w * .82, ink); line(c, [a, b], w * .54, sk); line(c, [a, m], w * 1.04, ink); line(c, [a, m], w * .72, Q('3A3F70')); line(c, [lerp2(a, b, .52), m], w * 1.14, ink); line(c, [lerp2(a, b, .53), m], w * .80, mix(Q('3A3F70'), (1, 1, 1), .18))
def legs_big(c, x, y, s, t, toes=0.0, step=0.0, tod='three6'):
    """Two bare feet and the hem of the coat, very near."""
    ink = inkk()
    for j, dx in ((0, -.34), (1, .30)):
        lift = step if j else 0; fx, fy = x + dx * s + lift * s * .5, y - 46 - lift * s * .5; shin6(c, (x + dx * s * .7, y - s * 2.3), (fx - 4, fy - 10), s * .42); bfoot6(c, fx, fy + s * .05, s * .36, -.10 * lift)
    c.new_path(); c.move_to(x - s * .95, y - s * 1.55); c.line_to(x - s * .70, y - s * 3.4); c.line_to(x + s * .70, y - s * 3.4); c.line_to(x + s * .95, y - s * 1.55); c.curve_to(x + s * .4, y - s * 1.42, x - s * .4, y - s * 1.42, x - s * .95, y - s * 1.55); c.close_path(); fill_stroke(c, Q(COAT), s * .10, ink)
def s_edge(c, t, u, d):
    """Where the snow ends."""
    q = pop(t, A('z4', 22) - .08, .3)
    with Look(c, cam(u, d, 900, 1000), 560, cam(u, d, 1.0, 1.07)):
        def on(c):
            with light_('three6', .92): heap6(c, -80, 700, 604, 70, 6); legs_big(c, 470, 600, 210, t); inches6(c, 1010, 602, 680, '2 INCHES', q, rgb('FF6A5A')) if q > .02 else None
        icecut6(c, t, 600, 78, on=on); bliz6(c, t, .8, 1.0, .06, layers=(0, 1))
    vignette(c, .45)
PATHZ = [(960, 1010), (930, 860), (985, 730), (960, 640), (1000, 570), (1040, 520)]
def s_prints2(c, t, u, d):
    """He has seen them before: every place where the ice held."""
    a = A('z5', 3) - .1; k = clamp((t - a) / 2.0)
    with Look(c, cam(u, d, 960, 975), cam(u, d, 550, 530), cam(u, d, 1.0, 1.10)):
        lake6(c, t, 'three6', hz=420, cover=.18, seed=9); glow(c, 960, 700, 700, rgb('CFE4FF'), .18 * k); trail6(c, PATHZ, 60, 26, 150, .02 + .98 * k, tod='three6', y0=500, y1=1010, glow_=lambda v: .55 + .45 * math.sin(t * 5 - v * 9), a=1, gold=1.0); farcar(c, t, 1075, 505, 250, ribbon=330)
        with light_('three6', .84): kaway6(c, 640, 1100, 560, 0, t, True, up=(0, 0), look=.06)
        bliz6(c, t, .8, 1.0, .08)
    vignette(c, .48)
def s_walkice(c, t, u, d):
    """One foot, and then the other."""
    n = max(0, sum(1 for a in STEPSZ if t >= a) - 1); a0 = STEPSZ[min(n, 7)]; v = clamp((t - a0) / .52); x = 330 + 250 * n + 250 * ease(clamp((v - .35) / .6)) * (n < 7)
    with Look(c, lerp(760, 1150, u / d), 560, 1.05):
        def on(c):
            with light_('three6', .92):
                for i in range(9): X = 330 + 250 * i; g_ = 1.0 if i <= n + 1 else .55; glow(c, X, 604, 150, SUN, .55 * g_); oval(c, X, 604, 84, 11); fillc(c, SUN_L, .9 * g_)
                for ca, ck in CRACKS:
                    if t > ca: i = [j for j, q in enumerate(STEPSZ) if q <= ca][-1]; cracks6(c, 330 + 250 * i, 640, 300 * ck, clamp((t - ca) / .25), i + 3, 7, .22, 7)
                bx = x + 60; ink = inkk(); lift = math.sin(math.pi * clamp((v - .35) / .6)) * (n < 7)
                for X, L_ in ((330 + 250 * n, 0), (330 + 250 * n + 250 * ease(clamp((v - .35) / .6)) * (n < 7) if v > .35 else 330 + 250 * max(0, n - 1) + 250 * clamp(v / .35) * (n > 0), lift)): shin6(c, (bx, 600 - 420), (X - 4, 600 - 60 - 70 * L_), 84); bfoot6(c, X, 572 - 70 * L_, 70, -.25 * L_)
                c.new_path(); c.move_to(bx - 200, 270); c.line_to(bx - 150, -100); c.line_to(bx + 150, -100); c.line_to(bx + 200, 270); c.curve_to(bx + 80, 300, bx - 80, 300, bx - 200, 270); c.close_path(); fill_stroke(c, Q(COAT), 20, ink)
        icecut6(c, t, 600, 78, on=on); bliz6(c, t, .6, 1.0, .05, layers=(0, 1))
    vignette(c, .5)
def s_under(c, t, u, d):
    """From down there: two warm feet on a thin ceiling."""
    ST = [(520, 330, .5), (820, 420, .3), (1080, 330, .4), (1400, 430, .2)]; steps = []
    for i, (x, y, r_) in enumerate(ST): a = STEPSZ[4 + i]; k = ease((t - a) / .10) * (1 - ease((t - a - .95) / .25)); steps.append((x, y, r_ + math.pi / 2, 1 if i % 2 else -1, k))
    cr = [(ST[i - 4][0], ST[i - 4][1], ck * clamp((t - ca) / .3), i) for ca, ck in CRACKS for i in [[j for j, q in enumerate(STEPSZ) if q <= ca][-1]] if i >= 4]; gx = lerp(560, 1420, ramp(t, STEPSZ[4], STEPSZ[7] + .3))
    with Look(c, 960, 540, cam(u, d, 1.0, 1.06)): underice6(c, t, steps, (gx, 330), cr, (1320, 800)); note_(c, 0, 0, 1, '') if False else None
    vignette(c, .5)
def s_dig2(c, t, u, d):
    """With both hands."""
    k = ease(ramp(t, T_DIG, T_FREE)); pipe6(c, t, lerp(1.0, .10, k), 1.4 * smoke6(t) if t >= T_FREE else 0, 'three6', 1.0, k, .9, front=teal_hands(t, k, lerp(700, 800, k), COAT, FURC) if t < T_FREE + .25 else None)
    if T_FREE < t < T_FREE + 1.0: v = t - T_FREE; [puff(c, 812 - 420 * v * (.4 + .6 * abs(math.sin(i * 1.3))), 832 - 260 * v * math.sin(i * .8 + .4), 60 + 190 * v, (.92, .94, .98), .55 * (1 - v)) for i in range(9)]
    vignette(c, .48)
def inwindow(t, asleep=True, look=(0, 0), mood='calm', talk_=0.0, dy=0.0, tilt=0.0, blink=0):
    """The one at the window, in the units of the door."""
    def f(c): c.save(); c.translate(.52, -1.17 + dy); c.scale(.001, .001); bust(c, 0, 0, 170, t, mood='woozy' if asleep else mood, blink=1 if asleep else blink, tilt=.30 if asleep else tilt, look=(.3, .9) if asleep else look, talk=talk_, halo=False, hands=((-1.6, 1.25), (1.6, 1.25)) if not asleep else None); c.restore()
    return f
def dooroutside(c, t, open_, fr, who, below=None, x=420, y=1090, s=880, z=1.0, zx=960, zy=540, storm=.8, lit=0.0, tod='three6'):
    with Look(c, zx, zy, z):
        field6(c, t, tod, hz=300)
        with light_(tod, .90): splitdoor6(c, x, y, s, t, tod, who, below, open_, fr, 1.0, lit)
        bliz6(c, t, storm, 1.0, .07)
def s_notwake(c, t, u, d): dooroutside(c, t, 0, .62, inwindow(t), y=1500, z=cam(u, d, 1.0, 1.10), zy=cam(u, d, 540, 480), zx=cam(u, d, 960, 930)); vignette(c, .5)
def mitt6(c, x, y, r, a=(0, 0), col=COAT):
    """A hand in a red mitten with a sleeve that comes from a."""
    line(c, [a, (x, y)], r * 2.4, inkk()); line(c, [a, (x, y)], r * 1.72, Q(col)); d_ = math.atan2(y - a[1], x - a[0]); c.save(); c.translate(x, y); c.rotate(d_); rr(c, -r * 1.30, -r * 1.05, r * .74, r * 2.1, r * .28); fill_stroke(c, Q(FURC), r * .28, inkk()); c.new_path(); c.arc(0, 0, r, 0, 7); fill_stroke(c, Q(EMBER), r * .30, inkk()); c.new_path(); c.arc(-r * .25, -r * .78, r * .40, 0, 7); fill_stroke(c, Q(EMBER), r * .26, inkk()); c.restore()
def s_hand(c, t, u, d):
    """Up goes the hand. And there it stays."""
    a = A('z7', 7) - .15; stop = A('z7', 14) - .02; k = ease((t - a) / .7); sh = .5 * math.sin(t * 8) * (t < stop); hx, hy = lerp(1500, 1180, k), lerp(1240, 430, k) - (18 * max(0, math.sin((t - a - .7) * 6)) if a + .7 < t < stop else 0)
    with Look(c, 950, 480, cam(u, d, 1.06, 1.14)):
        field6(c, t, 'three6', hz=300)
        with light_('three6', .90): splitdoor6(c, 420, 1500, 880, t, 'three6', inwindow(t), None, 0, .55, 1.0); mitt6(c, hx, hy, 66, (hx + 420, hy + 620))
        bliz6(c, t, .8, 1.0, .07)
    vignette(c, .5)
def s_remsnow(c, t, u, d):
    """No face. He would know it."""
    k = ease((t - A('z7', 24) + .1) / .3); sn = ease((t - A('z7', 29)) / .3)
    with Look(c, 960, 520, cam(u, d, 1.0, 1.12)):
        field6(c, t, 'three6', hz=360)
        with light_('three6', .96):
            X, Y, r = 960, 480, 200; kbust6(c, X, Y, r, t, hands=((-1.05, 3.3), (lerp(1.95, 1.30, sn), lerp(.45, 2.5, sn))), bends=(1, 1 if sn < .6 else -1), mood='sad' if k < .5 else 'calm' if sn < .5 else 'happy', look=(lerp(.9, .5, sn), lerp(-.1, 1.5, sn)), blink=1 if A('z7', 22) < t < A('z7', 22) + .13 else 0); snowhat6(c, X, Y, r, .6)
        bliz6(c, t, .9, 1.0, .08)
    vignette(c, .5)
def s_ball(c, t, u, d):
    """Snow."""
    k = ease(u / .7)
    with Look(c, 960, 540, cam(u, d, 1.0, 1.06)):
        field6(c, t, 'three6', hz=260)
        with light_('three6', .95):
            r = lerp(60, 150, k); w = .22 * math.sin(t * 13); 
            for j in (-1, 1): mitt6(c, 960 + j * (r + 40), 600 + j * 26 * w, 92, (960 + j * 900, 1240))
            c.new_path(); [c.line_to(960 + math.cos(a) * r * (1 + .05 * math.sin(a * 5 + 2)), 590 + math.sin(a) * r * (1 + .05 * math.cos(a * 4))) for a in [2 * math.pi * i / 40 for i in range(40)]]; c.close_path(); fill_stroke(c, Q('FBFDFF'), 18, inkk()); soft(c, 960 + r * .2, 590 + r * .35, r * .6, r * .4, rgb('A9BCE8'), .6)
        R = random.Random(int(t * 12)); [puff(c, 960 + R.uniform(-220, 220), 590 + R.uniform(-160, 200), R.uniform(6, 16), (1, 1, 1), .9) for _ in range(9)]; bliz6(c, t, .8, 1.0, .06)
    vignette(c, .45)
def s_throw(c, t, u, d):
    """And off it goes."""
    a = T_THROW; k = clamp((t - a) / (T_THUMP - a)); w = ease((t - a + .30) / .25) * (1 - ease((t - a) / .12))
    with Look(c, 960, 540, 1.0):
        field6(c, t, 'three6')
        with light_('three6', .90): road6(c, 1230, 890, 960, t, 'three6', ribbon=330, bury=.4, cover=1.0); driverhead6(c, 1230, 890, 960, t, 30, 0, 40, mood='woozy', blink=1, tilt=.3); keep6(c, 330, 950, 480, t, 1, hands=((-.18, .16), (lerp(lerp(.16, -.16, w), .32, ease((t - a) / .10) if t > a else 0), lerp(lerp(.16, -.34, w), -.10, ease((t - a) / .10) if t > a else 0))), mood='cross' if t < a else 'scared', look=(.8, 0), lean=-.18 * w + .22 * ease((t - a) / .15), bare=True)
        if t > a: x, y = lerp(450, 1200, k), lerp(610, 545, k) - 120 * math.sin(math.pi * k); [puff(c, x - 26 * i, y + 4 * i, 20 - 4 * i, (1, 1, 1), .8 - .2 * i) for i in range(4)]
        bliz6(c, t, .9, 1.0, .08)
    vignette(c, .45)
def s_splat2(c, t, u, d):
    """The same picture as in the story. Now we know who."""
    k = t - T_THUMP; hit = clamp(k / .05); sh = 16 * math.exp(-max(0, k) * 7) * (k > 0)
    with Look(c, 960 + sh * noise(t * 11), 540 + sh * noise(t * 9, 1), cam(u, d, 1.02, 1.08)):
        fr = .97 if k < 0 else lerp(.97, .42, ease(k / .22)); incar6(c, t, 'three6', fr, (690, 300, .8 if k > .08 else .05), sleeper(t) if k < 0 else (lambda c: bust(c, 960, 520, 150, t, mood='shock' if k < .7 else 'calm', look=(.9, -.3), tilt=-.06, hands=((-1.1, 2.6), (1.1, 2.6)))), splat=hit, drip=clamp(k / 2.2), sn=.8, clock_=hudclock(t), dark=.10)
    if 0 < k < .5: stamp(c, 'THUMP!', 1420, 250, 130, k, PAPER, -.10)
    vignette(c, .5)
def s_wakes2(c, t, u, d):
    """The key. The window."""
    key = t > T_KEYOFF; g = ease((t - T_WIN) / .9); sh = 0 if key else 2.4 * math.sin(t * 61); r_ = ease((t - T_KEYOFF + .5) / .4) * (1 - ease((t - T_KEYOFF - .35) / .4)); w_ = ease((t - T_WIN + .3) / .4)
    with Look(c, cam(u, d, 960, 990), 540 + sh, cam(u, d, 1.0, 1.05)):
        incar6(c, t, 'three6', .40 * (1 - .5 * g), (690, 300, .9), lambda c: bust(c, 960, 520, 150, t, mood='shock' if t < T_KEYOFF - .4 else 'calm', look=(lerp(0, .9, r_) - .7 * w_, .4 * r_), hands=((-1.1, 2.6), (lerp(1.1, 3.6, r_), lerp(2.6, 2.05, r_)))), splat=1, drip=1, gap=330 * g, sn=.8, clock_=hudclock(t))
        if g > .05: R = random.Random(3); [puff(c, 700 + 560 * ((t * .7 + R.random()) % 1) , 180 + 420 * ((t * .8 * R.uniform(.6, 1.2) + R.random()) % 1), R.uniform(4, 11), (1, 1, 1), .8 * g) for _ in range(26)]
    vignette(c, .48)
def s_outside(c, t, u, d):
    """The first thing he looks for."""
    with Look(c, 960, 540, cam(u, d, 1.0, 1.18)):
        field6(c, t, 'three6', hz=430, px=300); glow(c, 960, 560, 700, SUN, .22)
        with light_('three6', .84): swan6(c, 900, 640, 210, 7, t, None, 1.0, hook=True, lan=.05 * math.sin(t * 2.6), bury=.4); trail6(c, [(1010, 652), (1130, 760), (1180, 900), (1160, 1100)], 40, 24, 100, 1, tod='three6', y0=640, y1=1060, a=.35)
        far_light(c, 1022, 480, 1.5, t); bliz6(c, t, .8, 1.0, .08)
    c.save(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.rectangle(-20, -20, W + 40, H + 40); rr(c, 110, 60, 1700, 1140, 120); fillc(c, '1B1845'); c.restore(); rr(c, 110, 60, 1700, 1140, 120); c.set_source_rgb(*INK); c.set_line_width(34); c.stroke(); vignette(c, .4)
def below6(t, mood='calm', look=(0, -1.2), sing=0.0, mouth=True):
    """He sits in the snow right under the window, his back against the door. In the units of the door."""
    def f(c):
        c.save(); c.translate(.52, -.40); c.scale(.001, .001); ink = inkk(); r = 118
        for j in (-1, 1): line(c, [(j * 80, 320), (j * 190, 250), (j * 240, 440)], 100, ink); line(c, [(j * 80, 320), (j * 190, 250), (j * 240, 440)], 66, Q('3A3F70')); bfoot6(c, j * 250, 446, 62, 0, j)
        kbust6(c, 0, 0, r, t, hands=((-.62, 1.10) if mouth else (-1.35, 2.35), (1.35, 2.35)), bends=(1, -1), mood=mood, look=look, talk=.30 * sing); c.restore()
    return f
def s_lookdown(c, t, u, d):
    """Right underneath."""
    k = ease(u / 1.0); dooroutside(c, t, 1.0, .2, inwindow(t, False, (-.9, -.1)), below6(t, 'scared', (0, -1.4)), x=560, y=1062, s=620, z=1.55, zy=lerp(330, 740, k), zx=890, storm=.7, lit=.3); vignette(c, .5)
HXY = {0: (1050, 330), 1: (1030, 760)}
def s_hum1(c, t, u, d):
    """Half a song, over his head."""
    s0 = hums(t, 0); dooroutside(c, t, 1.0, .2, inwindow(t, False, (-.9, -.2), 'calm', .45 * s0, tilt=.05 * math.sin(t * 2.6)), below6(t, 'calm', (.1, -1.3), 0, t < H1 + 1.2), x=560, y=1062, s=620, z=cam(u, d, 1.0, 1.06), zy=540, zx=960, storm=.6, lit=.35); humnotes(c, t, HUM, HXY, 58, 0, 190); vignette(c, .48)
def s_half(c, t, u, d):
    """He knows how it goes on."""
    k = ease((t - A('z10', 17)) / .3)
    with Look(c, 960, 510, cam(u, d, 1.0, 1.10)):
        with light_('three6', .92): c.set_source_rgb(*Q(TEAL)); c.paint(); c.rectangle(-60, -60, W + 120, 200); fillc(c, mix(Q(TEAL), (1, 1, 1), .12)); line(c, [(-60, 150), (W + 60, 150)], 16, inkk()); line(c, [(330, -60), (330, 1200)], 12, inkk()); line(c, [(1640, -60), (1640, 1200)], 12, inkk()); kbust6(c, 960, 480, 205, t, hands=((-1.35, 3.0), (1.35, 3.0)), mood='calm' if k < .5 else 'happy', look=(.1, -1.3))
        bliz6(c, t, .6, 1.0, .05)
    vignette(c, .5)
def s_duet(c, t, u, d):
    """The other half has been missing for a year."""
    s0, s1 = hums(t, 0), hums(t, 1); dooroutside(c, t, 1.0, .2, inwindow(t, False, (-.9, -.2), 'happy' if t > H3 else 'calm', .45 * s0, tilt=.05 * math.sin(t * 2.6)), below6(t, 'happy' if t > H3 - .3 else 'calm', (.1, -.9), s1, False), x=560, y=1062, s=620, z=cam(u, d, 1.12, 1.04), zy=cam(u, d, 570, 545), zx=940, storm=.5, lit=.4); humnotes(c, t, HUM, HXY, 58, None, 190); glow(c, 1000, 700, 700, SUN, .16 * clamp(u / 2)); vignette(c, .45)
def s_duet2(c, t, u, d):
    """And far away, on another night, somebody hears it."""
    k = ease(ramp(u, .6, d - .6))
    with Look(c, cam(u, d, 1000, 930), 540, cam(u, d, 1.12, 1.0)):
        field6(c, t, 'three6', hz=430); clearball6(c, 330, 330, 190 * out_cubic(clamp((u - .5) / .8)) + 1, t, tinybeach(t, 0, 0, 0, 380, 960), 'moon6') if u > .5 else None
        with light_('three6', .88): swan6(c, 700, 700, 230, 7, t, None, 1.0, hook=True, lan=.05 * math.sin(t * 2.6), bury=.4); road6(c, 1420, 880, 800, t, 'three6', ribbon=330, bury=.4, cover=1.0); driverhead6(c, 1420, 880, 800, t, 0, 0, 44, mood='happy', look=(-.9, 0)); keep6(c, 1500, 905, 300, t, -1, crouch=1.0, hands=((.10, .24), (.16, .26)), feet=((-.16, 0), (.26, 0)), mood='happy', look=(.6, -.6), bare=True)
        glow(c, 806, 520, 520, SUN, .30); humnotes(c, t, HUM, {0: (1390, 560), 1: (1500, 640)}, 44, None, 300); bliz6(c, t, .55, .9, .05)
    fade_out(c, u, d, .5); vignette(c, .42)

# ---------------- the morning of last year ----------------
def s_backsteps(c, t, u, d):
    """Heel first."""
    x = lerp(1180, 820, u / d); ph = -t * 5.2
    with Look(c, cam(u, d, 1000, 930), 560, cam(u, d, 1.04, 1.0)):
        field6(c, t, 'three6', hz=400); farcar(c, t, 1600, 610, 340, ribbon=330)
        with light_('three6', .92): trail6(c, [(300, 952), (1560, 952)], 40, 84, 84, 1, tod='three6', y0=900, y1=1000, glow_=lambda v: .30); keep6(c, x, 945, 520, t, 1, feet=TIw(ph, .12, .06), hands=((-.22, -.02), (.24, .02)), mood='scared', look=(-.9, .9), lean=-.10, bare=True); q = pop(t, A('m1', 7) - .1)
        if q > .02: c.save(); c.translate(900, 330); c.scale(q, q); [line(c, P_, w, col) for w, col in ((56, INK), (30, SUN)) for P_ in ([(200, 0), (-200, 0)], [(-110, -80), (-206, 0), (-110, 80)])]; c.restore()
        bliz6(c, t, .5, .9, .06)
    vignette(c, .42)
def s_bestice(c, t, u, d):
    """Exactly in the old ones."""
    top6(c, t, 'three6', .30, 60 + 40 * u, 80, 7); n = t * 1.9; P5 = [(200 + 330 * i, 640 - 150 * (i % 2)) for i in range(6)]
    for i, (x, y) in enumerate(P5): bprint6(c, x, y, 250, math.pi / 2, 1 if i % 2 else -1, 1, 'mid6')
    f0 = 4 - (n - S0('m1') * 1.9 - 4) * 1.0
    for j in (0, 1):
        q = 5 - ((t - (A('m1', 8) - .06)) * 1.3 + j) ; i = int(math.floor(q)); f = q - i; i = max(0, min(5, i)); a, b = P5[min(5, i + 1)] if i < 5 else P5[5], P5[i]
    k = (t - (A('m1', 8) - .06)) / .72; s_ = int(k); e = ease(clamp((k - s_) / .7)); i0 = 5 - s_
    with light_('three6', .95):
        for ii, (src, dst) in enumerate(((i0, i0 - 2), (i0 - 1, i0 - 1))):
            if 0 <= src <= 5: (x0, y0) = P5[src]; (x1, y1) = P5[max(0, dst)] if dst >= 0 else (x0 - 660, y0); x, y = lerp(x0, x1, e), lerp(y0, y1, e); z = 1 + .16 * math.sin(math.pi * e) * (src != dst); soft(c, x + 16 * z, y + 20 * z, 150, 90, (.02, .03, .12), .4); footop6(c, x, y, 250 * z, math.pi / 2, 1 if src % 2 else -1)
    bliz6(c, t, .4, .9, .04, layers=(0, 1)); vignette(c, .42)
def footop6(c, x, y, s, rot, side):
    """His bare foot from straight above."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * side, s); ink = inkk(); q = Q(MOON); c.new_path(); c.move_to(-.04, .50); c.curve_to(-.21, .50, -.21, .24, -.14, .06); c.curve_to(-.10, -.06, -.23, -.14, -.21, -.27); c.curve_to(-.18, -.43, .17, -.43, .21, -.24); c.curve_to(.24, -.06, .11, .02, .14, .22); c.curve_to(.16, .42, .09, .50, -.04, .50); c.close_path(); fill_stroke(c, q, .05, ink); [(c.new_path(), c.arc(a_, b_, r_, 0, 7), fill_stroke(c, q, .035, ink)) for a_, b_, r_ in ((-.165, -.500, .082), (-.035, -.548, .062), (.067, -.528, .056), (.152, -.480, .050), (.218, -.405, .044))]; oval(c, 0, .40, .20, .24); fill_stroke(c, Q('3A3F70'), .05, ink); c.restore()
def s_neverfound(c, t, u, d):
    """That is why all the arrows point one way."""
    with Look(c, 960, 540, cam(u, d, 1.08, 1.0)):
        top6(c, t, 'light6', .60, 300, 180, 3); trail6(c, [(-80, 600), (500, 570), (1100, 560), (2050, 520)], 40, 130, 130, 1, tod='light6', persp=False, gap=.30); x = lerp(1240, 760, u / d)
        with light_('light6'): himtopcoat(c, x, 566, 190, -.03, t)
        for i in range(4): q = pop(t, S0('m1') + 6.2 + i * .10, .2); X = x + 230 + 170 * i; (c.save(), c.translate(X, 330), c.scale(q, q), [line(c, P_, w_, cc) for w_, cc in ((40, INK), (20, SUN)) for P_ in ([(-56, 0), (56, 0)], [(20, -40), (60, 0), (20, 40)])], c.restore()) if q > .02 else None
        q = pop(t, S0('m1') + 6.2); (c.save(), c.translate(x - 260, 760), c.scale(q, q), [line(c, P_, w_, cc) for w_, cc in ((46, INK), (24, rgb('FF6438'))) for P_ in ([(100, 0), (-100, 0)], [(-40, -52), (-104, 0), (-40, 52)])], c.restore()) if q > .02 else None
    vignette(c, .35)
def s_plow2(c, t, u, d):
    """7:41, seen from the lake."""
    k = out_cubic(u / 1.5)
    with Look(c, cam(u, d, 960, 1000), 540, cam(u, d, 1.0, 1.06)):
        field6(c, t, 'dawn6', hz=430, sun=(760, 392, 64))
        with light_('dawn6'): road6(c, 830, 830, 820, t, 'dawn6', ribbon=360, bury=.6, cover=1.0); plow_front(c, lerp(1720, 1500, k), lerp(720, 850, k), lerp(330, 560, k), t, 1.0)
        bliz6(c, t, .25, .6)
    vignette(c, .3)
def s_gotout(c, t, u, d):
    """He made it."""
    k = ease((u - .5) / .6)
    with Look(c, 960, 520, cam(u, d, 1.0, 1.05)):
        field6(c, t, 'light6', hz=430, sun=(520, 300, 60)); 
        with light_('light6'): road6(c, 1400, 880, 900, t, 'light6', ribbon=330, bury=.55, cover=1.0)
        bust(c, 640, 470, 170, t, hands=((lerp(-1.1, -1.75, k), lerp(2.6, -.9, k)), (lerp(1.1, 1.75, k), lerp(2.6, -.9, k))), bends=(-1, 1), mood='happy', look=(0, -.4)); rays_(c, 640, 470, t, .10 * k)
    vignette(c, .25)
def rays_(c, x, y, t, a): [(c.save(), c.translate(x, y), c.rotate(i * math.pi / 8 + t * .08), poly(c, [(0, 0), (1700, -120), (1700, 120)]), fillc(c, SUN_L, a), c.restore()) for i in range(0, 16, 2)] if a > .01 else None
def s_points2(c, t, u, d):
    """And then he points, right at him."""
    k = ease((t - A('m2', 20) + .1) / .22)
    with Look(c, cam(u, d, 960, 1030), 540, cam(u, d, 1.0, 1.12)):
        field6(c, t, 'light6', hz=420, px=500)
        with light_('light6'):
            plow_front(c, 1640, 620, 260, t, .3); road6(c, 1140, 640, 420, t, 'light6', ribbon=160, bury=.4, cover=1.0); driver6(c, 1500, 660, 240, t, look=(-.6, 0)); TI.him29(c, 1390, 665, 230, t, 'new', facing=-1, mood='calm', look=(.6, 0), hands=((-.14, .19), (lerp(.15, .30, k), lerp(.19, -.03, k)))); lantern6(c, 760, 806, 170, 1, t, .03 * math.sin(t * 2)); bback6(c, 520, 610, 140, t, coat=True, tilt=.03)
    vignette(c, .32)
def s_drvlooks(c, t, u, d):
    """At him. At him."""
    k1, k2 = ease((t - A('m3', 4)) / .22), ease((t - A('m3', 8)) / .22); bl = 1 if A('m3', 11) + .15 < t < A('m3', 11) + .27 else 0; lx = lerp(lerp(.3, -1.3, k1), 1.3, k2)
    with Look(c, 960, 500, cam(u, d, 1.0, 1.10)):
        field6(c, t, 'light6', hz=420)
        with light_('light6'): dbust6(c, 960, 470, 235, t, mood='calm' if t < A('m3', 11) else 'shock', look=(lx, .05), blink=bl, tilt=.03 * lx)
    vignette(c, .35)
def s_same(c, t, u, d):
    """Same hat."""
    a = A('m3', 12) - .05; q = pop(t, a); q2 = pop(t, A('m3', 13) - .02)
    c.save(); c.rectangle(0, 0, 948, H); c.clip(); field6(c, t, 'light6', hz=420, px=500)
    with light_('light6', 1.0): kbust6(c, 474, 520, 190, t, hands=((-1.6, 1.8), (1.05, 3.3)), bends=(-1, -1), mood='calm', look=(.4, 0)); lantern6(c, 474 - 1.6 * 190, 520 + 1.83 * 190, 200, 1, t)
    c.restore(); c.save(); c.rectangle(972, 0, 948, H); c.clip(); field6(c, t, 'light6', hz=420); bust(c, 1446, 520, 190, t, hands=((-1.05, 3.2), (1.05, 3.2)), mood='calm', look=(-.4, 0)); c.restore(); c.rectangle(945, 0, 30, H); fillc(c, INK); c.rectangle(954, 0, 12, H); fillc(c, PAPER)
    for X, k in ((474, q), (1446, q2)):
        if k > .02: c.save(); c.translate(X, 400); c.scale(k, k); c.new_path(); c.save(); c.scale(1.35, 1); c.arc(0, 0, 178, 0, 7); c.restore(); c.set_dash([34, 24]); c.set_source_rgb(*rgb('E8354A')); c.set_line_width(13); c.stroke(); c.set_dash([]); c.restore()
    vignette(c, .3)
def s_quiet2(c, t, u, d):
    k = ease(u / d)
    with Look(c, 960, 520, cam(u, d, 1.0, 1.08)):
        field6(c, t, 'light6', hz=420)
        with light_('light6'): dbust6(c, 960, 470, 235, t, mood='grim', look=(lerp(.9, 0, k), .15), blink=1 if .9 < u < 1.02 else 0)
        wash(c, (.10, .14, .36), .34 * k)
    vignette(c, .35 + .2 * k)
def s_nobody2(c, t, u, d):
    """The same two sentences. This time one sees who he says them to."""
    k = ease((t - A('d4', 1)) / .5)
    with Look(c, 960, 520, cam(u, d, 1.03, 1.12)):
        field6(c, t, 'light6', hz=420)
        with light_('light6'): dbust6(c, 960, 470, 250, t, mood='grim' if t < S1('d4') else 'smile', look=(lerp(0, -1.1, k), .1), talk=talk('d4', t) * .8)
        wash(c, (.10, .14, .36), .34 * (1 - .5 * k))
    vignette(c, .55)
def s_off(c, t, u, d):
    """It is morning. Nobody needs a light."""
    on = lampon(t); k = ease((t - T_BLOW + .55) / .4); X, Y, r = 1090, 460, 190
    with Look(c, 960, 530, cam(u, d, 1.0, 1.06)):
        field6(c, t, 'light6', hz=400, px=600); 
        with light_('light6'): swan6(c, 330, 900, 520, 7, t, None, .9, hook=True, bury=.4, look=.6, facing=-1); kbust6(c, X, Y, r, t, hands=((-1.55, lerp(2.0, 1.05, k)), (1.05, 3.3)), bends=(-1, -1), mood='calm' if t < T_BLOW + .3 else 'happy', look=(-.8, .4 if t < T_BLOW + .3 else 0), talk=.25 * (T_BLOW - .25 < t < T_BLOW + .12)); lx, ly = X - 1.55 * r, Y + lerp(2.03, 1.08, k) * r; lantern6(c, lx, ly, 250, on, t, .03 * math.sin(t * 3)); c.new_path(); c.arc(lx, ly, 50, 0, 7); fill_stroke(c, Q(EMBER), 17, inkk())
        if t > T_BLOW: v = clamp((t - T_BLOW) / 1.4); [puff(c, lx + 12 * math.sin(i + 3 * v), ly + 60 - 230 * v * (.4 + .2 * i), 12 + 26 * v, (.6, .64, .74), .5 * (1 - v)) for i in range(4)]
        bliz6(c, t, .15, .5, 0, layers=(0,))
    vignette(c, .28)
def s_sub(c, t, u, d):
    """Until next Sunday."""
    k = ease((t - A('m4', 13)) / .3)
    with Look(c, cam(u, d, 960, 990), 540, cam(u, d, 1.0, 1.05)):
        field6(c, t, 'light6', hz=420, px=600)
        with light_('light6'): swan6(c, 1220, 900, 820, 7, t, lambda c: (c.save(), c.translate(-.04, -.62), c.scale(.001, .001), kbust6(c, 0, 0, 120, t, hands=((-1.35, 2.2), (lerp(1.25, 1.45, k), lerp(2.2, -.55 + .10 * math.sin(t * 10) * k, k))), bends=(1, -1), mood='happy' if u > .2 else 'calm', look=(0, 0)), c.restore()), .9, hook=True, bury=.35, blink=1 if (t * .6) % 1 > .93 else 0)
    vignette(c, .28)
def summer6(c, t, k):
    """The same lake when it is warm: green hills, blue water. k: how far the year has come."""
    lake6(c, t, 'home6', hz=420, seed=4, cover=0.0); [(c.new_path(), c.move_to(-320, 436), [c.line_to(x, 436 - h_ * (.55 + .30 * math.sin(x * .0042 + q) + .15 * math.sin(x * .011 + 2 * q))) for x in range(-320, W + 340, 20)], c.line_to(W + 340, 436), c.close_path(), fillc(c, col)) for h_, q, col in ((130, 1.0, '7FC08A'), (76, 2.6, '4E9E68'))]; [flat_pine(c, x, 440, 40 + 22 * abs(math.sin(i * 1.7)), rgb('2E7A56'), i) for i, x in enumerate(range(-300, W + 320, 44))]; c.rectangle(-300, 436, W + 600, H); grad(c, 0, 436, 0, H, ((0, '9ADCE8'), (.3, '46B2D2'), (1, '1E7FA8'))); c.fill(); [line(c, [(x, y), (x + 90, y)], 6, (1, 1, 1), .5) for i in range(26) for x, y in [((i * 211 + 30 * math.sin(t * 2 + i)) % 2100 - 60, 470 + 22 * i)]]
def s_leaveswan(c, t, u, d):
    """Winter goes, the ice goes, and somebody finds a swan."""
    k = ease(ramp(t, A('m5', 4), A('m5', 9) + .1)); x = lerp(1130, 1240, k); y = 850 + 10 * math.sin(t * 2.2) * k
    with Look(c, 960, 540, cam(u, d, 1.0, 1.04)):
        field6(c, t, 'light6', hz=420, px=600)
        if k > .01: c.push_group(); summer6(c, t, k); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(k)
        with light_('light6'):
            swan6(c, x, y, 620, 7, t, None, .9 * (1 - k), hook=True, bury=.4 * (1 - k), tilt=.03 * math.sin(t * 2.2) * k, blink=1 if (t * .6) % 1 > .93 else 0)
            if k < .98: a = 1 - k; X = lerp(620, 420, u / d); c.push_group(); trail6(c, [(X + 40, 930), (900, 930)], 30, 60, 60, 1, tod='light6', y0=900, y1=1000); keep6(c, X, 930, 420, t, -1, feet=TIw(t * 6), hands=((-.15, .19), (.16, .12)), lan=0, glow_=0, mood='calm', look=(.4, 0), bare=True); ribtaut(c, X - 60, 790, t, x0=-60, y0=830, slack=10); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
            if k > .5: oval(c, x, y + 18, 330, 26); fillc(c, rgb('BFE8F4'), .55 * k)
    vignette(c, .25)
def s_swan7(c, t, u, d):
    """A number seven, with a hook."""
    q = pop(t, A('m5', 13) - .1)
    with Look(c, 960, 560, cam(u, d, 1.0, 1.10)):
        lake6(c, t, 'eve6', hz=360, seed=3, px=600); shore6(c, 'eve6', 740, 40, 2)
        with light_('eve6'): [swan6(c, 210 + 560 * i, 930, 620, n, t, None, .8, bury=.25) for i, n in enumerate((6, 7))]; swan6(c, 1370, 930, 620, 7, t, None, .8, bury=.25, hook=True, look=1.2, blink=1 if u > .9 and u < 1.03 else 0)
        for X, Y, r in ((1515, 838, 74), (1716, 446, 56)): (c.save(), c.translate(X, Y), c.scale(q, q), c.new_path(), c.arc(0, 0, r, 0, 7), c.set_source_rgb(*SUN), c.set_line_width(15), c.stroke(), c.restore()) if q > .02 else None
    vignette(c, .3)
def s_home(c, t, u, d):
    """The ribbon goes out of last year and into this morning."""
    x = lerp(700, 1140, u / d); bx = 830
    with Look(c, cam(u, d, 940, 1000), 540, cam(u, d, 1.02, 1.0)):
        lake6(c, t, 'home6', hz=420, seed=3, sun=(1560, 220, 60)); c.save(); c.new_path(); c.arc(bx - 900, 420, 1000, 0, 7); c.clip(); field6(c, t, 'light6', hz=420, px=300); bliz6(c, t, .7, .9, .10); c.restore(); R = random.Random(3)
        for i in range(30): a = -.75 + 1.5 * R.random() + .05 * math.sin(t * 3 + i); q = 1000 * R.uniform(.99, 1.03); L_ = R.uniform(.02, .09); line(c, [(bx - 900 + math.cos(a + L_ * v) * q, 420 + math.sin(a + L_ * v) * q) for v in (0, .5, 1)], R.uniform(3, 9), (1, 1, 1), .7)
        with light_('home6'): oval(c, 1780, 1010, 620, 130); fillc(c, Q('F6FAFF')); oval(c, 1780, 1000, 600, 118); fillc(c, Q('FFFFFF')); stand6(c, 1700, 930, 420, t, None, lan=0, tie=1); P_ = [(lerp(-60, 1448, i / 40), lerp(890, 862, i / 40) + 8 * math.sin(i * .6 + t * 2)) for i in range(41)]; ribline6(c, P_, 10, t); keep6(c, x, 930, 500, t, 1, feet=TIw(t * 6.4), hands=((.10, .20), (.24, .18)), lan=None, mood='calm' if x < bx else 'happy', look=(.6, 0), bare=True)
    vignette(c, .25)
def s_knowswhen(c, t, u, d):
    """The post, and the bow."""
    with Look(c, cam(u, d, 960, 900), cam(u, d, 540, 560), cam(u, d, 1.0, 1.14)):
        lake6(c, t, 'home6', hz=430, seed=3, sun=(420, 230, 60)); shore6(c, 'home6', 830, 30, 3)
        with light_('home6'):
            line(c, [(700, 1200), (700, 90)], 96, inkk()); line(c, [(700, 1200), (700, 90)], 62, Q('C99A6A')); line(c, [(700, 128), (520, 128), (520, 176)], 34, inkk()); heap6(c, 630, 770, 90, 50, 25, None, 10); ribline6(c, [(lerp(2000, 720, i / 30), lerp(700, 640, i / 30) + 26 * math.sin(math.pi * i / 30) + 4 * math.sin(i + t * 4)) for i in range(31)], 34, t); line(c, [(652, 636), (748, 636)], 64, inkk()); line(c, [(652, 636), (748, 636)], 40, Q('F0283C', .9)); bow(c, 700, 636, 300, t, .5, 1.0); k = ease((t - A('m5', 25)) / .5); kbust6(c, 1330, 460, 170, t, hands=((-1.5, 1.35), (1.05, 3.2)), bends=(-1, -1), mood='happy', look=(-.8, .3)); lantern6(c, lerp(900, 520, k), lerp(520, 172, k), 250, 0, t, .05 * math.sin(t * 2.2)) if t > A('m5', 23) else None
    vignette(c, .28)

# ---------------- this morning ----------------
def bootbox6(c, x, y, s, open_=0.0, t=0.0):
    """A box that has been in a truck for a year."""
    ink = inkk(); c.save(); c.translate(x, y); c.scale(s, s); 
    if open_ > .02: k = out_back(clamp(open_), 1.4); [(c.save(), c.translate(j * .22, -.10 - .27 * k), c.scale(.001, .001), boot29(c, 0, 0, 400, 1.0, 0.0, 1, 0, 'yellow', 0, t), c.restore()) for j in (-1, 1)]
    rr(c, -.50, -.34, 1.0, .40, .03); fill_stroke(c, Q('C98E5E'), .028, ink); text(c, 'SIZE 10', 0, -.085, .15, Q(PAPER)); [line(c, [(-.42, .02 - .01 * i), (.42, .02 - .01 * i)], .004, ink, .3) for i in range(0)]
    if open_ <= .02: rr(c, -.54, -.45, 1.08, .15, .03); fill_stroke(c, Q('A9743F'), .028, ink); bow(c, 0, 0, .001, t) if False else None
    c.restore()
def s_plowthere(c, t, u, d):
    """The plow is already there."""
    b = pop(t, A('e1', 8) - .15)
    with Look(c, cam(u, d, 960, 1000), 540, cam(u, d, 1.0, 1.10)):
        lake6(c, t, 'home6', hz=420, seed=3, sun=(300, 210, 56)); shore6(c, 'home6', 810, 30, 3)
        with light_('home6'):
            plow_front(c, 1560, 830, 620, t, .4); stand6(c, 330, 880, 640, t, None, lan=1, lanlit=0, tie=1); hand_ = ((-.229, .285), (.229, .285)) if b > .02 else None; driver6(c, 1130, 960, 560, t, hands=hand_, look=(-.7, 0), mood='calm'); (c.save(), c.translate(1130, 800), c.scale(b, b), bootbox6(c, 0, 0, 250), c.restore(), [(c.new_path(), c.arc(1130 + j * 128, 762, 24, 0, 7), fill_stroke(c, Q('7A5646'), 11, inkk())) for j in (-1, 1)]) if b > .02 else None; keep6(c, 760, 965, 480, t, 1, bare=True, mood='calm' if t < A('e1', 8) else 'shock', look=(.8, 0))
    vignette(c, .25)
def s_boots10(c, t, u, d):
    """The same orange. This time new."""
    o = clamp((t - S0('d5') + .10) / .5)
    with Look(c, 960, 540, cam(u, d, 1.0, 1.08)):
        lake6(c, t, 'home6', hz=330, seed=3, sun=(300, 180, 56)); shore6(c, 'home6', 620, 20, 3)
        with light_('home6'):
            bootbox6(c, 1120, 860, 660, o, t); [(c.new_path(), c.arc(1120 + j * 350, 800, 58, 0, 7), fill_stroke(c, Q('7A5646'), 20, inkk())) for j in (-1, 1)]; wig = .25 * math.sin(t * 6) * (t > A('d5', 2)); s = 190; X = 330
            for j, dx in ((0, -.42), (1, .42)): fx, fy = X + dx * s, 900; shin6(c, (X + dx * s * .8, 420), (fx - 4, fy - 40), s * .42); bfoot6(c, fx, fy - 27, s * .36, 0, 1, wig)
            c.new_path(); c.move_to(X - 190, 560); c.line_to(X - 150, 100); c.line_to(X + 150, 100); c.line_to(X + 190, 560); c.curve_to(X + 80, 590, X - 80, 590, X - 190, 560); c.close_path(); fill_stroke(c, Q(COAT), 20, inkk())
    vignette(c, .28)
def twomorning(c, t, u, d, me, him, z=(1.0, 1.05), x1=480, x2=1420):
    with Look(c, 960, 520, cam(u, d, *z)):
        lake6(c, t, 'home6', hz=420, seed=3, sun=(960, 230, 54)); shore6(c, 'home6', 880, 20, 3)
        with light_('home6'): kbust6(c, x1, 450, 160, t, **me); dbust6(c, x2, 420, 172, t, **him)
    vignette(c, .25)
def s_dontsay(c, t, u, d): k = ease((t - A('e2', 6)) / .25); twomorning(c, t, u, d, dict(mood='shock' if k < .5 else 'calm', look=(.8, 0), hands=((-1.05, 3.2), (1.05, 3.2))), dict(mood='calm' if k < .5 else 'smile', look=(-.8, 0), hands=None))
def s_forty(c, t, u, d):
    with Look(c, 960, 500, cam(u, d, 1.0, 1.10)):
        lake6(c, t, 'home6', hz=420, seed=3); k = ease(u / d)
        with light_('home6'): dbust6(c, 960, 460, 225, t, mood='calm', look=(lerp(-.5, .8, k), lerp(0, -.35, k)), talk=talk('d6', t) * .85)
        wash(c, rgb('141E1A'), .28 * k)
    vignette(c, .35 + .15 * u / d)
def oldtruck6(c, x, y, s, t, who=None, lights=0.0, bury=.3):
    """A plow truck from forty years ago, from the side, facing right. x, y: the ground under its middle; s: its length."""
    ink = inkk(); k = s / 1000; c.save(); c.translate(x - s / 2, y); c.scale(k, k); lw = 15; R_ = Q('B8483A'); D_ = mix(R_, ink, .3)
    for wx in (230, 760): c.new_path(); c.arc(wx, -92, 112, 0, 7); fillc(c, ink)
    c.new_path(); c.move_to(20, -120); c.line_to(20, -300); c.line_to(420, -300); c.line_to(420, -120); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, D_, lw, ink); [line(c, [(20, -300 + 60 * i), (420, -300 + 60 * i)], 7, ink, .6) for i in range(1, 3)]
    c.new_path(); c.move_to(420, -120); c.line_to(420, -500); c.curve_to(425, -560, 470, -585, 520, -585); c.line_to(620, -585); c.curve_to(680, -585, 700, -540, 712, -480); c.line_to(728, -400); c.curve_to(850, -396, 930, -380, 956, -330); c.curve_to(980, -280, 980, -200, 972, -120); c.close_path(); fill_stroke(c, R_, lw, ink)
    P_ = [(464, -380), (464, -486), (490, -536), (612, -536), (650, -490), (672, -380)]; poly(c, P_); fill_stroke(c, rgb('1B2138'), lw * .9, ink)
    if who: c.save(); poly(c, P_); c.clip(); who(c); c.restore(); poly(c, P_); c.set_source_rgb(*ink); c.set_line_width(lw * .9); c.stroke()
    c.new_path(); c.arc(230, -130, 150, math.pi, 2 * math.pi); c.close_path(); fill_stroke(c, D_, lw, ink); c.new_path(); c.arc(760, -130, 160, math.pi, 2 * math.pi); c.close_path(); fill_stroke(c, R_, lw, ink)
    for wx in (230, 760): c.new_path(); c.arc(wx, -88, 88, 0, 7); fill_stroke(c, Q('2A2C42'), 13, ink); c.new_path(); c.arc(wx, -88, 38, 0, 7); fill_stroke(c, Q('C9D0DE'), 10, ink)
    c.new_path(); c.arc(948, -290, 34, 0, 7); fill_stroke(c, mix(Q('C9D0DE'), rgb('FFF3B8'), lights), 11, ink); line(c, [(700, -300), (700, -140)], 8, ink); rr(c, 610, -330, 60, 16, 7); fillc(c, ink); text(c, 'COUNTY', 560, -200, 66, Q(PAPER)); [heap6(c, a, b, yy, h_, 40 + i, None, 11) for i, (a, b, yy, h_) in enumerate(((440, 690, -582, 60), (40, 410, -300, 70), (735, 960, -396, 46)))]
    c.new_path(); c.move_to(960, -60); c.line_to(1040, -250); c.line_to(1066, -240); c.line_to(1090, -20); c.line_to(960, -20); c.close_path(); fill_stroke(c, Q('E8B83A'), lw, ink); heap6(c, -120, 1180, 20, 230 * bury, 47); c.restore()
def youngat(t, wave=0.0, look=(.9, -.1), mood='shock', talk_=0.0):
    def f(c):
        c.save(); c.translate(524, -440); c.scale(.80, .80); dhead6(c, 0, 0, 62, mood=mood, look=look, young=1.0, talk=talk_); ink = inkk()
        if wave > .02: h = (118 + 14 * math.sin(t * 9) * wave, lerp(120, -46, wave)); line(c, [(112, 130), h], 58, ink); line(c, [(112, 130), h], 38, Q('8E4A3C')); c.new_path(); c.arc(h[0], h[1], 33, 0, 7); fill_stroke(c, Q('B07A5E'), 10, ink); c.new_path(); c.arc(h[0] - 26, h[1] + 8, 13, 0, 7); fill_stroke(c, Q('B07A5E'), 8, ink)
        c.restore()
    return f
def grain6(c, t, a=.10):
    R = random.Random(int(t * 12)); [line(c, [(x, 0), (x + R.uniform(-4, 4), H)], 2, (1, 1, 1), a) for x in [R.uniform(0, W) for _ in range(3)]]; [puff(c, R.uniform(0, W), R.uniform(0, H), R.uniform(2, 5), (0, 0, 0), a * 2) for _ in range(10)]
def s_memory(c, t, u, d):
    """A winter with other cars in it, and the same light."""
    q = pop(t, A('d6', 13) - .1, .4)
    with Look(c, cam(u, d, 960, 1010), 540, cam(u, d, 1.0, 1.06)):
        lake6(c, t, 'old6', hz=430, cover=1.0, seed=4); far_light(c, 1500, 446, 1.3 * q, t) if q > .02 else None
        with light_('old6', .90): oldtruck6(c, 720, 900, 1080, t, youngat(t, 0, (.9, -.2), 'shock' if q > .1 else 'grim'))
        bliz6(c, t, 1.0, 1.0, .12, 'BFC4B4')
    grain6(c, t); vignette(c, .55)
def s_thank(c, t, u, d):
    with Look(c, 960, 500, cam(u, d, 1.06, 1.14)):
        lake6(c, t, 'home6', hz=420, seed=3)
        with light_('home6'): dbust6(c, 960, 460, 225, t, mood='calm', look=(lerp(0, -.4, u / d), .1), talk=talk('d6', t) * .85, blink=1 if A('d6', 23) + .3 < t < A('d6', 23) + .42 else 0)
    vignette(c, .35)
def s_notyou(c, t, u, d): twomorning(c, t, u, d, dict(mood='calm', look=(.8, 0), talk=.0, hands=((-1.9, 1.7), (1.9, 1.7)) if t > A('e3', 3) - .1 else ((-1.05, 3.2), (1.05, 3.2)), bends=(-1, 1) if t > A('e3', 3) - .1 else (1, -1)), dict(mood='calm', look=(-.8, 0)), (1.05, 1.10))
def s_notyet(c, t, u, d):
    """Two words."""
    k = ease((t - S1('d7')) / .3)
    with Look(c, 960, 500, cam(u, d, 1.0, 1.10)):
        lake6(c, t, 'home6', hz=420, seed=3, sun=(420, 230, 54))
        with light_('home6'): dbust6(c, 960, 460, 250, t, mood='smile' if k > .3 else 'calm', look=(-.3, .05), talk=talk('d7', t) * .85)
    vignette(c, .35)
def s_1987(c, t, u, d):
    """Forty years ago. The light waves first."""
    w1 = between(t, T87, TOTAL + 9, .35); w2 = between(t, T87B, TOTAL + 9, .30); z = lerp(1.0, 1.10, ease(u / d))
    with Look(c, lerp(900, 990, ease(u / d)), 540, z):
        lake6(c, t, 'old6', hz=430, cover=1.0, seed=4); X, Y = 1590, 600; glow(c, X, Y - 120, 460, SUN, .30); kfar6(c, X, Y, 210, t, **wavefar(w1, math.sin((t - T87) * 7) * w1)); bliz6(c, t, .5, 1.0, .06, 'BFC4B4', layers=(1, 2))
        with light_('old6', .92): oldtruck6(c, 560, 960, 1420, t, youngat(t, w2, (.9, -.2), 'shock' if t < T87B + .2 else 'smile'))
        bliz6(c, t, .8, 1.0, .06, 'BFC4B4', layers=(0, 1))
    grain6(c, t); vignette(c, .55); fade_in(c, u, .5, (.02, .03, .03)); fade_out(c, u, d, .9, (.02, .02, .05))

SHOTS_C = [(S0('x1') - .10, s_solift), (A('x1', 13) - .06, s_looksup), (S0('x2') - .10, s_you), (A('x2', 5) - .06, s_ofyou), (S0('x3') - .10, s_onestep), (A('x3', 12) - .06, s_dooropens), (S0('x4') - .10, s_between), (A('x4', 18) - .06, s_dangerous), (S0('x5') - .10, s_goback), (A('x5', 7) - .06, s_fine), (A('x5', 13) - .06, s_headdown), (S0('x6') - .10, s_sleepy), (A('x6', 18) - .06, s_turnon), (A('x6', 23) - .06, s_headup), (S0('x7') - .12, s_core),
           (S0('y1') - .10, s_watch), (A('y1', 13) - .06, s_engine), (A('y1', 21) - .06, s_digs), (A('y1', 29) - .06, s_proud), (S0('y2') - .10, s_tinyguy), (A('y2', 9) - .06, s_abouttowave), (A('y2', 16) - .06, s_pointlan), (S0('y3') - .10, s_ribbon3), (A('y3', 9) - .06, s_next), (A('y3', 15) - .06, s_slides2), (A('y3', 29) - .06, s_asleep),
           (S0('z1') - .10, s_freeze), (A('z1', 11) - .06, s_key), (T_ENG + .42, s_engineon), (A('z1', 21) - .06, s_smokestops), (S0('z2') - .10, s_buried), (A('z2', 6) - .06, s_co), (A('z2', 18) - .06, s_goes), (S0('z3') - .10, s_dontwait), (S0('z4') - .10, s_leaves), (A('z4', 12) - .06, s_letgo), (A('z4', 18) - .06, s_nothing), (A('z4', 22) - .06, s_edge), (S0('z5') - .10, s_prints2), (S1('z5') + .12, s_walkice), (STEPSZ[4] - .06, s_under), (S0('z6') - .14, s_dig2), (S0('z7') - .10, s_notwake), (A('z7', 5) - .06, s_hand), (A('z7', 15) - .06, s_remsnow), (S1('z7') - .30, s_ball), (T_THROW - .34, s_throw), (T_THUMP - .04, s_splat2), (S0('z9') - .10, s_wakes2), (A('z9', 13) - .06, s_outside), (A('z9', 29) - .08, s_lookdown), (S0('z10') - .10, s_hum1), (A('z10', 12) - .06, s_half), (S1('z10') + .10, s_duet), (H3 - .10, s_duet2),
           (S0('m1') - .12, s_backsteps), (A('m1', 8) - .06, s_bestice), (A('m1', 20) - .06, s_neverfound), (S0('m2') - .10, s_plow2), (A('m2', 8) - .06, s_gotout), (A('m2', 17) - .06, s_points2), (S0('m3') - .10, s_drvlooks), (A('m3', 12) - .08, s_same), (A('m3', 14) - .06, s_quiet2), (S0('d4') - .08, s_nobody2), (S0('m4') - .10, s_off), (A('m4', 13) - .12, s_sub), (S0('m5') - .10, s_leaveswan), (A('m5', 10) - .06, s_swan7), (A('m5', 14) - .06, s_home), (A('m5', 20) - .06, s_knowswhen),
           (S0('e1') - .10, s_plowthere), (S0('d5') - .10, s_boots10), (S0('e2') - .10, s_dontsay), (S0('d6') - .10, s_forty), (A('d6', 9) - .06, s_memory), (A('d6', 17) - .06, s_thank), (S0('e3') - .10, s_notyou), (S0('d7') - .10, s_notyet), (CS87, s_1987)]
