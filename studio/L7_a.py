"""Long 7, shots of the opening and of night one."""
from L7_base import *

# ---------------- the opening: one picture, and the lighthouse is somewhere else in it every night ----------------
def three_(c, t, u, tod, lx, look, mood, amp=.9, face=1, ls=210, bx=1360, foam=0.0, clouds=(), light_on=1.0, sharp=.2, bird=True, z=1.0, him_=None, f=None):
    """Boat, buoy, lighthouse: the boat and the buoy never leave their places."""
    hz = 610
    with Cam(c, z, 960, 620):
        sky7(c, tod, hz, t, clouds); w = Sea7(tod, hz, amp, sharp, foam=foam)
        if lx is not None:
            an = beam(t, 6.0); X, Y = lx, hz + 6
            with light_(tod): light7(c, X, Y, ls, t, light_on * (.72 + .28 * max(0, math.sin(an))), house=True)
            beam7(c, *lamp_of(X, Y, ls), an, 2000, .12, .50 * light_on)
        def rop(c, w): a = bp7(700, w.at(5, 700, t) + 4, 800, w.tilt(5, 700, t) * .55, 1, *CLEAT_B); b = (bx - 128, w.at(5, bx, t) - 88); tie(c, a, b, 46, 11)
        w.draw(c, t, [boat_on(5, 700, 800, t, him=him_ or dict(x=-.17, s=.37, mood=mood, look=look, blink=bl(t)), dy=-36), buoy_on(5, bx, 640, t, f, bird=on_top(t, mood='calm') if bird else None, dy=-30), (5, rop)])
    redlight(c, bx, 180, fl(t) if f is None else f, 1300)
def s_open(c, t, u, d): three_(c, t, u, 'one', 1010, (1, -.1), 'happy' if u > 1.6 else 'calm', z=lin(u, d, 1.0, 1.07), ls=150)
def s_else(c, t, u, d):
    sky7(c, 'two', 600, t); Sea7('two', 600, .9, .2).draw(c, t); v = clamp((u - .25) / (d - .5)); k = math.sin(2 * math.pi * v * 1.25 - .6)
    with light_('two'): bustv(c, 960, 430, 235, t, mood='scared' if u > 1.2 else 'calm', look=(k, -.1), blink=0); rail7(c, t, 900)
    gx = 960 + 900 * k; c.save(); c.set_operator(cairo.OPERATOR_SCREEN); glow(c, gx, 380, 760, rgb('FFF0C0'), .42); c.restore(); redlight(c, 1900, 300, fl(t), 1500, .06)
def lab_(c, s, u): label7(c, s, 960, 96, 58, pop(u, .02, .2), PAPER)
def s_one(c, t, u, d): three_(c, t, u, 'one', 1740, (1, -.1), 'calm', ls=250); lab_(c, 'NIGHT 1', u)
def s_two(c, t, u, d): three_(c, t, u, 'two', 1078, (.2, -.1), 'calm' if u < .5 else 'shock', ls=250, clouds=((420, 210, 520, 60, 3, 5),)); lab_(c, 'NIGHT 2', u)
def s_three(c, t, u, d): three_(c, t, u, 'three', 180, (-1, -.1), 'scared', 1.6, ls=290, sharp=.55, foam=.4, clouds=((900, 180, 620, 70, 3, 9), (1600, 300, 460, 60, 4, 8))); lab_(c, 'NIGHT 3', u)
def s_four(c, t, u, d):
    three_(c, t, u, 'storm', None, (math.sin(u * 5), -.1), 'shock', 2.4, sharp=.85, foam=.5, clouds=((700, 160, 900, 90, 3, 26), (1500, 280, 700, 80, 4, 22)), bird=False); rainy(c, t, .35, n=90); lab_(c, 'NIGHT 4', u)
def s_title(c, t, u, d):
    z = lin(u, d, 1.12, 1.0)
    with Cam(c, z): seatop7(c, t, 'one', 1.0, drift=(6, 3)); w_ = .16 * math.sin(t * .8)
    with light_('one'):
        x, y = 1010 + 16 * math.sin(t * .7), 760; bx, by = 1290, 700; rope(c, sagline((x + 70, y - 34), (bx - 40, by + 8), 20), 7, 'F2C27A'); top7(c, x, y, 190 * z, 1.18 + w_ * .3, t); buoytop7(c, bx, by, 78 * z, fl(t))
    redlight(c, 1290, 700, fl(t), 1100, .03); k = out_back(u / .26, 1.5); g = cairo.LinearGradient(0, 250, 0, 470); [g.add_color_stop_rgb(q, *rgb(col)) for q, col in ((0, 'FFE79A'), (.45, 'FFC23D'), (1, 'FF6438'))]
    with Cam(c, max(.02, k), 960, 330, rot=-.02 * (1 - ease(u / .3))): text(c, 'CAN YOU MAKE IT TO', 960, 250, 118, PAPER, stroke=17, track=2); text(c, 'MORNING?', 960, 455, 220, source=g, stroke=24, track=2)

# ---------------- the numbers: a compass that still shows where the lighthouse was last seen ----------------
def card_(c, t, u, d, n, tod, brg=None, lost=0.0, amp=1.0, foam=0.0, sharp=.2):
    sky7(c, tod, 700, t); Sea7(tod, 700, amp, sharp, foam=foam).draw(c, t); wash(c, rgb(OC[tod]['tint']), .30); k = out_back(u / .30, 1.3); sw = .22 * math.exp(-u * 2.2) * math.sin(u * 9)
    with Cam(c, max(.02, k) * .92, 960, 480, dy=-10):
        compass7(c, 960, 530, 330, brg or 0, t, sw, lost=0.0 if brg is not None else .985, needle=0, far=.93)
        g = cairo.LinearGradient(0, 380, 0, 660); [g.add_color_stop_rgb(q, *rgb(col)) for q, col in ((0, 'FFE79A'), (.45, 'FFC23D'), (1, 'FF6438'))]; text(c, 'NIGHT', 960, 440, 104, PAPER, stroke=17, track=5); text(c, str(n), 960, 690, 290, source=g, stroke=26)
def card1(c, t, u, d):
    card_(c, t, u, d, 1, 'dock')
def card2(c, t, u, d): card_(c, t, u, d, 2, 'grey', 0)
def card3(c, t, u, d): card_(c, t, u, d, 3, 'three', 270, amp=1.5, sharp=.5, foam=.3)
def card4(c, t, u, d): card_(c, t, u, d, 4, 'storm', 180, amp=2.8, sharp=.9, foam=.4); rainy(c, t, .3, n=80); redlight(c, 1800, 200, fl(t), 2200, .2)
def card5(c, t, u, d): card_(c, t, u, d, 5, 'five', 228, amp=.8, sharp=.1)

# ---------------- night one ----------------
def runner7(c, x, y, s, t, coat='8A5AA8', cash=True, **k):
    """Somebody who has just sold a boat."""
    p = t * 13; hip = (x, y - s * .42); sh = (x - s * .04, y - s * .72); F = [(x + s * .26 * math.cos(p + q), y - s * .16 * max(0, math.sin(p + q))) for q in (0, math.pi)]
    for f in F: kn = joint(*hip, *f, s * .23, s * .23, 1); line(c, [hip, kn, f], s * .12, INK); line(c, [hip, kn, f], s * .07, rgb('3A4468'))
    line(c, [hip, sh], s * .24, INK); line(c, [hip, sh], s * .17, rgb(coat)); h = (x - s * .30, y - s * .92 + s * .04 * math.sin(p * 2)); line(c, [sh, h], s * .11, INK); line(c, [sh, h], s * .065, rgb(coat))
    if cash: [(c.save(), c.translate(h[0] - s * .04, h[1] - s * .05), c.rotate(-.5 + .3 * j), rr(c, -s * .02, -s * .20, s * .12, s * .20, 2), fill_stroke(c, rgb('6FC48A'), s * .02), c.restore()) for j in range(3)]
    folk(c, sh[0] - s * .02, sh[1] - s * .20, s * .17, mood='happy', look=(-1, 0), hair='5A3A2E', style='short', tache='curl')
def s_buy(c, t, u, d):
    x0 = lin(u, d, 0, -40)
    with Cam(c, 1.0, 960, 540, dx=x0):
        sky7(c, 'dock', 640, t, ((1500, 180, 560, 66, 3, 4),)); sun3(c, 1690, 560, 70)
        with light_('dock'): harbor7(c, -330, 690, .95, t, .25, boats=0, office=True); w = Sea7('dock', 690, .55, .2); w.draw(c, t, [boat_on(3, 1290, 860, t, him=dict(x=-.20, s=.38, mood='happy', hands=((-.20, -.10 + .03 * math.sin(t * 9)), (.20, -.10 + .03 * math.sin(t * 9 + 2)))), wear=1.0)])
        with light_('dock'): runner7(c, 760 - 330 * u, 640, 150, t)
    k = pop(u, .15, .25)
    if k > .02:
        c.save(); c.translate(1470, 640); c.rotate(.10 + .06 * math.sin(t * 3)); c.scale(k, k); rr(c, -150, -56, 300, 112, 16); fill_stroke(c, PAPER, 10); text(c, 'FOR SALE', 0, -4, 50, RED); text(c, '$900', -62, 42, 40, INK); line(c, [(-112, 28), (-12, 28)], 7, RED); text(c, '$90', 72, 44, 46, INK); c.restore()
def s_name(c, t, u, d):
    """She tries to leave while he is still saying her name."""
    pull = ease((u - .9) / 1.3) * (1 - ease((u - d + 1.0) / .7)); sky7(c, 'dock', 420, t, ((420, 160, 600, 66, 5, 4),)); w = Sea7('dock', 430, .7, .2); X = 1080 + 210 * pull
    def fn(c, w):
        with light_('dock'): y = w.at(4, 960, t); stay7(c, X, y + 170, 1750, t, w.tilt(4, 960, t) * .4, wear=1.0, traps=True, name='STAY PUT')
    w.draw(c, t, [(4, fn)])
    with light_('dock'):
        a = bp7(X, w.at(4, 960, t) + 170, 1750, 0, 1, *CLEAT_A); lean = -.38 * pull; hx, hy = 226 + 20 * math.sin(t * 30) * .1 * pull, 940; tie(c, (a[0] + 6, a[1]), (hx + 96, hy - 236), 60 * (1 - pull) + 6, 13); c.rectangle(-20, 936, 430, 200); fsq(c, '8A6A52', 11); [c.rectangle(q, 936, 7, 200) or fillc(c, INK, .4) for q in range(40, 400, 90)]; herov(c, hx, hy, 400, hands=((.24, .03), (.26, .06)), lean=lean, feet=((-.02, 0), (.16, 0)), mood='cross' if pull > .3 else 'smug', look=(1, 0))
def harborview(c, t, tod='dock', lamps=0.0):
    """What one sees out of Pearl's window: the water, the quay, boats, far out the lighthouse."""
    sky7(c, tod, 430, t); w = Sea7(tod, 430, .5, .2, bottom=760)
    with light_(tod): light7(c, 860, 436, 96, t, lamps)
    if lamps > .3: beam7(c, *lamp_of(860, 436, 96), beam(t, 1), 900, .10, .45)
    def bs(c, w):
        for i, (x, s_) in enumerate(((250, 250), (560, 230), (1010, 240))):
            with light_(tod): fish7(c, x, w.at(2 + i % 2, x, t) + 8, s_, t, i * 3 + 1, face=1 if i % 2 else -1, who=False, lamps=0, smoke_=0, win=0, name=False)
    w.draw(c, t, [(3, bs)])
def s_tell(c, t, u, d):
    def act(c):
        herov_ = dict(mood='happy' if u < 2.2 else 'calm', look=(1, 0)); bust(c, 660, 560, 128, t, hands=((-1.1, 3.0), (2.0 + .2 * math.sin(t * 5), .7)), **herov_, pack=False) if False else bustv(c, 640, 590, 128, t, hands=((-1.0, 3.0), (2.0, .6 + .12 * math.sin(t * 5))), **herov_)
        pearl7(c, 1420, 520, 138, t, mood='stern', look=(-1, .1), blink=bl(t, 1))
    def brd(c): c.save(); c.translate(1905, 300); c.scale(.62, .62); board7(c, 0, 0, 1.0, t, 'in'); c.restore()
    with Cam(c, lin(u, d, 1.0, 1.05), 960, 560): office7(c, t, lambda c: harborview(c, t), 1040, 540, 1.0, board=brd, actors=act)
    k1, k2 = pop(t, A('n1b', 8) - .05), pop(t, A('n1b', 11) + .1)      # where, when
    if k1 > .02: label7(c, 'WHERE: THE SOUTH SIDE', 520, 214, 44, k1, INK, PAPER)
    if k2 > .02: label7(c, 'BACK: BY TEN', 420, 300, 44, k2, INK, PAPER)
def s_pearl(c, t, u, d):
    def brd(c): c.save(); c.translate(1905, 300); c.scale(.62, .62); board7(c, 0, 0, 1.0, t, 'in'); c.restore()
    office7(c, t, lambda c: harborview(c, t), 1430, 520, lin(u, d, 1.65, 1.75), board=brd, actors=lambda c: pearl7(c, 1420, 520, 138, t, mood='stern', look=(-.1, .1), blink=1.0 if .5 < u < .62 else 0)); label7(c, 'HARBOR MASTER', 400, 640, 62, pop(u, .15), INK, SUN)
def hand7(c, x, y, s, flip=False):
    """Pearl's hand from below, holding something up."""
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s); line(c, [(.10, .5), (.55, 2.6)], .62, INK); line(c, [(.10, .5), (.55, 2.6)], .46, rgb('2F4A86')); line(c, [(-.08, .56), (.30, .46)], .16, INK); oval(c, 0, .12, .36, .40); fill_stroke(c, rgb('D99C78'), .10); [line(c, [(q, .02), (q - .02, -.30)], .21, INK) for q in (-.20, .02, .22)]; [line(c, [(q, .02), (q - .02, -.29)], .115, rgb('D99C78')) for q in (-.20, .02, .22)]; c.restore()
def s_board(c, t, u, d):
    c.set_source_rgb(*rgb('7FA8A2')); c.paint(); [line(c, [(q, 0), (q, H)], 5, rgb('6A938E')) for q in range(30, W, 104)]; m0 = A('n1b', 27) - .05; mv = ramp(t, m0, m0 + .8); z = lin(u, d, 1.20, 1.28)
    with Cam(c, z, 960, 440): board7(c, 960, 440, 1.0, t, 'in', mv, swing=.18 * math.sin((t - m0 - .8) * 9) * math.exp(-max(0, t - m0 - .8) * 2) if t > m0 + .8 else .03 * math.sin(t * 2), hand=lambda c, x, y: hand7(c, x + 6, y + 118, 74) if m0 - .35 < t < m0 + 1.1 else None)
def coughs(t): return max(math.exp(-((t - q) / .16) ** 2) for q in COUGH)
COUGH = [Z('n1c', 5) + .10, Z('n1c', 5) + .36, A('n1c', 7) + .10, A('n1c', 7) + .32, A('n1c', 7) + .55]      # the engine: pictures and sound read the same list
T_DIES = Z('n1c', 7) + .30
def s_out(c, t, u, d):
    k = coughs(t); sky7(c, 'one', 600, t); w = Sea7('one', 600, .8, .15); beam7(c, 1700, 560, beam(t), 1500, .09, .4)
    with light_('one'): light7(c, 1700, 606, 74, t, 1, house=False)
    x = 760 + 34 * u; w.draw(c, t, [boat_on(5, x, 760, t, him=dict(x=-.24, s=.37, mood='happy' if k < .3 and u < 1.6 else 'shock', look=(-1, .1) if u < 1.6 else (1, .2), hands=((-.24, -.02), (-.18, .04))), rod=True, win=.7, smoke_=.9, mast=1.0, wake=.5, dy=-16 * k)]); y = w.at(5, x, t)
    for i, q in enumerate(COUGH[:2]):
        v = t - q
        if 0 < v < 1.4: puff(c, x - 10 - 90 * v, y - 460 - 170 * v, 34 + 60 * v, rgb('5A6080'), .85 * (1 - v / 1.4))
def s_engine(c, t, u, d):
    c.set_source_rgb(*rgb('2A1E2C')); c.paint(); [line(c, [(q, 0), (q + 16, H)], 8, rgb('3C2A36')) for q in range(0, W + 40, 128)]; c.rectangle(0, 840, W, 300); fill_stroke(c, rgb('4A3440'), 12); on = 1 - ease((t - T_DIES + .5) / .5); glow(c, 960, 420, 900, rgb('FFC46A'), .30); engine7(c, 960, 600, 560, t, max(coughs(t), .12 * on), on, .9 * on, needle=.78 * on); v = t - T_DIES
    if v > 0: puff(c, 1290, 120 - 120 * v, 44 + 80 * v, rgb('9AA0B8'), .8 * max(0, 1 - v / .9))
def s_quiet(c, t, u, d):
    sky7(c, 'one', 560, t); w = Sea7('one', 560, .55, .1); X = 960
    with light_('one'): light7(c, 1640, 566, 62, t, 1, house=False)
    beam7(c, *lamp_of(1640, 566, 62), beam(t), 1300, .09, .36); w.draw(c, t, [boat_on(4, X, 430, t, him=dict(x=-.17, s=.37, mood='shock' if u < 1.2 else 'sad', look=(0, .1), blink=1.0 if 1.0 < u < 1.15 else 0), rod=False, win=.35 * (.6 + .4 * noise(t * 3)) if u < 1.0 else .3)])
def s_jacket(c, t, u, d):
    sky7(c, 'one', 600, t); Sea7('one', 600, .8, .15).draw(c, t); a = A('n1d', 1) + .25; v = ease((t - a + .35) / .3); k = shake(t, a, 10, 9, 40)
    with light_('one'):
        if v < .99: bust(c, 960, 430 + k, 190, t, hands=((-1.5, 2.0 - .9 * v), (1.5, 2.0 - .9 * v)), pack=False, mood='calm', look=(0, .5)); 
        if v > .02:
            c.save(); c.rectangle(0, 0, W, lerp(430, H + 20, v)); c.clip(); bustv(c, 960, 430 + k, 190, t, hands=((-.42, 2.45), (.42, 2.45)), mood='smug' if t > a + .3 else 'calm', look=(0, .3)); c.restore()
        rail7(c, t, 890)
    if t > a: [line(c, [(960 + math.cos(q) * 90, 905 - 0 + math.sin(q) * 60 - 60), (960 + math.cos(q) * 130, 905 + math.sin(q) * 90 - 60)], 9, SUN, max(0, 1 - (t - a) / .3)) for q in [math.pi * (1.1 + .16 * j) for j in range(6)]]
T_SPL = A('n1d', 4) + .95
def s_anchor(c, t, u, d):
    sky7(c, 'one', 560, t); w = Sea7('one', 560, .7, .15); v = t - T_SPL + .7; X, Sz = 700, 900
    def an(c, w):
        if 0 < v < .7: q = v / .7; x, y = lerp(X + 430, X + 700, q), 470 - 300 * math.sin(math.pi * q * .82) + 380 * q * q; rope(c, sagline((X + 440, 560), (x, y), 60), 11, 'F2C27A'); anchor7(c, x, y, 120, .6 - 1.4 * q)
        elif v >= .7: rope(c, sagline((X + 440, w.at(5, 700, t) - 250), (X + 700, w.at(5, X + 700, t) + 6), 26 * math.exp(-(v - .7) * 3)), 11, 'F2C27A')
        elif v <= 0: anchor7(c, X + 452, 440 + 6 * math.sin(t * 5), 120, .4)
    h_ = ((.20, -.16), (.26, -.10)) if v < .1 else ((.24, .08), (.26, .14))
    w.draw(c, t, [boat_on(5, X, Sz, t, win=.25, who=lambda c: None), (4, lambda c, w: (light_('one').__enter__(), herov(c, X + 378, w.at(5, X, t) - 250, 320, hands=h_, lean=.16 if v > 0 else -.12, mood='calm', look=(1, .3)), AMB.__setitem__(slice(None), [1.0, rgb('4A2A5E'), .16]))), (5, an)])
    if v > .7: splash(c, X + 700, w.at(5, X + 700, t) + 8, v - .7, 1.5)
ROPE0, ROPE1 = A('n1d', 10), Z('n1d', 22) + .05
def feet(t): return 150 * clamp((t - ROPE0) / (ROPE1 - ROPE0)) ** .9
def s_rope(c, t, u, d):
    f = feet(t); left = 1 - f / 150; c.set_source_rgb(*rgb('A9713F')); c.paint(); [line(c, [(0, q), (W, q + 6)], 6, rgb('8A5830')) for q in range(60, H, 150)]; c.rectangle(0, 0, W, 170); fill_stroke(c, CREAM, 14); c.rectangle(0, -10, W, 60); fillc(c, RED); n = max(0, math.ceil(left * 9)); jx = 8 * math.sin(t * 47) * (f < 149)
    for j in range(n): c.new_path(); c.save(); c.translate(640 + jx * .4, 760 - 36 * j); c.scale(1, .36); c.arc(0, 0, 250 - 8 * j, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*INK); c.set_line_width(52); c.stroke_preserve(); c.set_source_rgb(*rgb('F2C27A')); c.set_line_width(32); c.stroke()
    top = (640 + 220 * math.cos(t * 16), 760 - 36 * max(0, n - 1) + 78 * math.sin(t * 16)) if n else (1180, 420 + 0 * u); rr(c, 1120, 92, 170, 60, 20); fill_stroke(c, rgb('8D99BE'), 12); rope(c, sagline(top, (1205, 116), 40 if n else 0), 28, 'F2C27A'); rope(c, [(1205, 116), (1235, -40)], 28, 'F2C27A')
    if not n: k = shake(t, ROPE1, 14, 6, 60); c.arc(1205 + k, 128, 46, 0, 2 * math.pi); fill_stroke(c, rgb('F2C27A'), 13); [line(c, [(1175 + 20 * j + k, 98), (1168 + 26 * j + k, 160)], 7, rgb('A8773E')) for j in range(4)]
    label7(c, f'{int(round(f / 5)) * 5} FEET', 1400, 620, 110, 1 + .08 * shake(t, ROPE1, 1, 6, 30), SUN if f < 149 else rgb('FF8A7A'))
def s_deep(c, t, u, d):
    dy = 2100 * ease((u - .15) / 1.5); under7(c, t, 'night', 300, .7, 60, dy, h=3000); P = surf7(c, t, 300 - dy, 'one', hz=290) if dy < 330 else None
    if P: line(c, P, 8, rgb('B8E4F0'), .8); c.save(); c.translate(0, -dy); light_('one').__enter__(); stay7(c, 960, 316, 620, t, .02 * math.sin(t)); AMB[:] = [1.0, rgb('4A2A5E'), .16]; c.restore()
    sw = 26 * math.sin(t * 1.1); x = 1262; y = 2570 - dy; rope(c, [(x, 100 - dy), (x + sw * .3, 1300 - dy), (x + sw, y)], 11, 'F2C27A'); anchor7(c, x + sw, y, 170, -.05 * math.sin(t * 1.1)); [(line(c, [(x - 70, 300 + 450 * j - dy), (x - 28, 300 + 450 * j - dy)], 6, PAPER, .8), text(c, f'{30 * j}', x - 100, 316 + 450 * j - dy, 46, PAPER, align='r')) for j in range(1, 6) if -60 < 300 + 450 * j - dy < H + 60]
    k = pop(t, A('n1d', 23) + .1)
    if k > .02: label7(c, '150 FEET', 620, 460, 92, k, SUN); q = pop(t, A('n1d', 27)); text(c, '?', 960 + sw * .4 + 300, 900, 200 * max(.01, q), PAPER, stroke=20) if q > .02 else None
def drift_(c, t, u, rx=360, red=1.0, z=1.0, him_=None, by=5, bx=1080, bs=430):
    with Cam(c, z, 960, 600):
        sky7(c, 'one', 590, t); w = Sea7('one', 590, .8, .15)
        with light_('one'): light7(c, 1730, 596, 84, t, 1, house=False)
        beam7(c, *lamp_of(1730, 596, 84), beam(t), 1500, .09, .42)
        if red > .01: v = fl(t) * red; glow(c, rx, 586, 210, RIB, .9 * v); glow(c, rx, 586, 40, rgb('FFC8BC'), v); c.arc(rx, 586, 6, 0, 2 * math.pi); fillc(c, 'FF9A90', v)
        w.draw(c, t, [boat_on(by, bx, bs, t, him=him_ or dict(x=-.17, s=.37, mood='sad', look=(1, 0), blink=bl(t)))]); shine7(c, w, rx, t, mix(RIB, (1, .6, .55), .4), .8 * fl(t) * red, .12, 14, 6, y1=860)
def s_drift(c, t, u, d): drift_(c, t, u, red=0, bx=1030 - 9 * u)
def s_red(c, t, u, d):
    sky7(c, 'one', 520, t); w = Sea7('one', 520, .8, .15); rx = 1180; v = fl(t) * (t > 59); glow(c, rx, 512, 340, RIB, .9 * v); glow(c, rx, 512, 70, rgb('FFC8BC'), v); c.arc(rx, 512, 9, 0, 2 * math.pi); fillc(c, 'FFB0A6', v); w.draw(c, t); shine7(c, w, rx, t, mix(RIB, (1, .6, .55), .4), .85 * v, .16, 20, 6, y1=900)
    with light_('one'): backv(c, 700, 560, 175, t, tilt=.05 * ease((t - A('n1e', 17)) / .3)); rail7(c, t, 930)
def s_count(c, t, u, d):
    """Red falls on his face, he counts, and there it is again."""
    v = fl(t); sky7(c, 'one', 600, t); Sea7('one', 600, .8, .15).draw(c, t)
    with light_('one'): bustv(c, 620, 430, 205, t, mood='calm' if t < 64 else 'shock', look=(1, -.1)); rail7(c, t, 900)
    for i, k in enumerate(('c1', 'c2', 'c3', 'c4')): num_pop(c, i + 1, 1130 + 170 * i, 430, 230, t - S0(k) + .03, PAPER, 64.0 - S0(k) + .2)
    redlight(c, 1500, 380, v, 1700, .12)
def s_buoy(c, t, u, d):
    """From the drum up to the bird."""
    k = ease((u - .5) / (d - .9)); zz = 1.0; cy = lerp(1320, 190, k); sky7(c, 'one', 560, t, dy=int(-cy * .10 + 120)); c.save(); c.translate(0, 560 - cy); w = Sea7('one', 1500, .8, .15, bottom=2500)
    c.rectangle(-10, 0, W + 20, 1510) if False else None
    c.restore(); c.save(); c.translate(0, 1180 - cy); wv = Sea7('one', 320, .9, .2, bottom=1000); wv.draw(c, t, upto=3); light_('one').__enter__(); y = 470 + 10 * math.sin(t * 1.3); buoy7(c, 960, y, 1500, t, .035 * math.sin(t * .9), fl(t), bird=on_top(t, .40, look=0 if u < 2.6 else 1, mood='calm')); AMB[:] = [1.0, rgb('4A2A5E'), .16]; wv.draw(c, t, start=3); c.restore(); redlight(c, 960, 1180 - cy - 820, fl(t), 1300, .06)
def s_bird(c, t, u, d):
    sky7(c, 'one', 900, t); tap = max(0, math.sin(t * 9)) * (u > .9)
    with light_('one', .82):
        c.save(); c.translate(1010, 1440); c.scale(1.0, 1.0); buoy7(c, 0, 0, 1180, t, 0, fl(t)); c.restore(); y = 1440 - 1180 * .935; corm7(c, 1010, y + 4, 330, t) if False else None
        c.save(); c.translate(960, 330); c.restore(); corm7(c, 1010, 338 + 0 * tap, 0.1, t) if False else None
    c.set_source_rgba(0, 0, 0, 0)
    sky7(c, 'one', 900, t)
    with light_('one', .85):
        rr(c, 560, 838, 820, 90, 26); fsq(c, '2C3454', 16); rr(c, 640, 908, 660, 500, 60); fill_stroke(c, mix(Q('9A2230'), rgb('FFD8CC'), fl(t)), 18, inkk()); corm7(c, 950, 852 - 5 * tap, 800, t, mood='rent', look=1, blink=1.0 if 1.5 < u < 1.68 else 0, tilt=.02 * math.sin(t * .8)); head(c, 250, 905 + 8 * math.sin(t), 170, mood='sad' if u > 1.0 else 'calm', look=(1, -1), halo=False)
    redlight(c, 960, 1100, fl(t), 1300, .06)
def s_law(c, t, u, d):
    sky7(c, 'one', 640, t); Sea7('one', 640, .8, .15).draw(c, t); k = pop(u, .05, .3, 1.3)
    with light_('one', .9):
        bustv(c, 560, 470, 170, t, hands=((-1.0, 3.0), (1.2, 2.4)), mood='calm' if t < A('n1g', 9) else 'smug', look=(1, 0) if t < A('n1g', 9) else (.9, .5), blink=bl(t)); rope(c, [(560 + 1.2 * 170, 470 + 2.4 * 170), (560 + 1.6 * 170, 900), (560 + 1.3 * 170, 1100)], 20, 'F2C27A'); rail7(c, t, 900, coil=False)
    with Cam(c, max(.02, k), 1330, 470): lawsign7(c, 1330, 470, 640, .03 * math.sin(t * 1.4))
    redlight(c, 1900, 120, fl(t), 1500, .06)
BLUE7 = rgb('1F4E86')
def blueprint(c, t):
    c.set_source_rgb(*BLUE7); c.paint(); [line(c, [(q, 0), (q, H)], 2, (1, 1, 1), .10) for q in range(0, W, 80)]; [line(c, [(0, q), (W, q)], 2, (1, 1, 1), .10) for q in range(20, H, 80)]
def chalk(c, P, w=7, a=.95, col=(1, 1, 1), t=0.0, j=1.3, seed=0): line(c, _jit(P, j, seed + int(t * 6) % 3), w, col, a)
def _jit(P, a, s): R = random.Random(s * 7 + len(P)); return [(x + R.uniform(-a, a), y + R.uniform(-a, a)) for x, y in P]
def idea7(c, t, u, go=1.0):
    """What he thinks is under a buoy, in chalk. It is only what everybody believes."""
    blueprint(c, t); y0 = 330; chalk(c, [(x, y0 + 14 * math.sin(x / 70 + t * 1.5)) for x in range(-10, W + 20, 18)], 8, t=t); chalk(c, [(x, 880 + 10 * math.sin(x / 90)) for x in range(-10, W + 20, 24)], 8, t=t, seed=3); [chalk(c, [(x, 890), (x - 34, 930)], 5, .6, t=t, seed=x) for x in range(30, W + 60, 90)]
    c.save(); c.translate(960, y0 + 8); s = 300; I = lambda P, w=8: chalk(c, [(x * s, y * s) for x, y in P], w, t=t, seed=len(P)); I([(-.24, -.14), (.24, -.14), (.23, .12), (-.23, .12), (-.24, -.14)]); I([(-.19, -.15), (-.07, -.74)]); I([(.19, -.15), (.07, -.74)]); I([(-.15, -.61), (.15, -.61), (.15, -.34), (-.15, -.34), (-.15, -.61)]); I([(-.11, -.76), (.11, -.76)]); I([(-.05, -.78), (-.05, -.92), (.05, -.92), (.05, -.78)]); text(c, '6', 0, -.40 * s, .23 * s, PAPER); c.restore()
    for i in range(10): yy = y0 + 58 + i * 43; c.save(); c.translate(960 + 5 * math.sin(i * .8 + t), yy); c.scale(1, 1.45) if i % 2 == 0 else c.scale(.45, 1.2); c.arc(0, 0, 15, 0, 2 * math.pi); c.restore(); c.set_source_rgba(1, 1, 1, .95); c.set_line_width(7); c.stroke()
    chalk(c, [(860, 778), (1060, 778), (1090, 880), (830, 880), (860, 778)], 9, t=t); text(c, 'BLOCK', 960, 850, 50, PAPER)
    for i, (y, v, kind) in enumerate(((430, 210, 0), (560, 260, 1), (660, 180, 2), (740, 240, 3), (300, 170, 4))):
        x = (260 + i * 430 + v * u * go * 1.6) % (W + 500) - 250; c.save(); c.translate(x, y + 12 * math.sin(t * 1.6 + i)); c.scale(1, 1)
        if kind in (0, 3): chalk(c, [(-60, 0), (-20, -30), (40, -22), (66, 0), (40, 22), (-20, 30), (-60, 0), (-96, -28), (-96, 28), (-60, 0)], 7, t=t, seed=i); c.arc(38, -6, 5, 0, 2 * math.pi); fillc(c, (1, 1, 1))
        elif kind == 1: chalk(c, [(-80, 20), (-60, -20), (0, -44), (60, -20), (80, 20), (-80, 20)], 7, t=t, seed=i); chalk(c, [(80, 10), (118, -8), (124, 16), (88, 22)], 7, t=t, seed=i + 1); [chalk(c, [(q, 22), (q - 14 + 8 * math.sin(t * 7 + q), 50)], 7, t=t, seed=i + 2) for q in (-50, 40)]; rr(c, -26, -78, 46, 34, 6); c.set_source_rgb(1, 1, 1); c.set_line_width(6); c.stroke()      # a turtle with a suitcase
        elif kind == 2: c.new_path(); c.arc(0, 0, 44, math.pi, 2 * math.pi); c.close_path(); c.set_source_rgb(1, 1, 1); c.set_line_width(7); c.stroke(); [chalk(c, [(q, 6), (q + 10 * math.sin(t * 4 + q), 40), (q - 8 * math.sin(t * 4 + q), 76)], 6, t=t, seed=i + q) for q in (-30, -10, 12, 32)]
        else: chalk(c, [(-50, 0), (40, 0), (44, 34), (-44, 34), (-50, 0)], 7, t=t, seed=i); chalk(c, [(-10, 0), (-10, -40), (30, -6)], 6, t=t, seed=i)
        c.restore()
def s_chained(c, t, u, d): idea7(c, t, u)
def s_never(c, t, u, d):
    idea7(c, t, u + 6.1, 1.0); wash(c, (.05, .10, .25), .25); stamp7(c, 'NEVER MOVES', 1090, 420, 160, t - A('n1g', 32) - .0, RED, -.08)
    with light_('one', 1.0): k = ease((t - A('n1g', 33)) / .4); bustv(c, 330, lerp(1300, 700, k), 170, t, hands=((-1.0, 3.0), (1.3, .6)), mood='smug', look=(1, -.6)) if k > .02 else None
def s_tie(c, t, u, d):
    """His mittens put a rope around the leg of the buoy."""
    sky7(c, 'one', 620, t); Sea7('one', 620, .8, .15).draw(c, t); k = clamp(u / (d - .5))
    with light_('one', .85):
        buoy7(c, 1130, 1560, 1900, t, .01 * math.sin(t), fl(t)); x, y = 912, 806; P = [(x + 70 * math.cos(q) * .9, y + 22 * math.sin(q) + 26 * j) for j in range(3) for q in [math.pi * z / 8 for z in range(17)]]; n = max(2, int(len(P) * k)); rope(c, [(-40, 900), (420, 880), (x - 60, y + 40)], 26, 'F2C27A'); rope(c, P[:n], 24, 'F2C27A')
        h = P[n - 1]; sleeve(c, (420, 1180), (h[0] - 20, h[1] + 40), 130, 1); sleeve(c, (1010, 1240), (x + 110, y + 70), 130, -1)
    redlight(c, 1130, -80, fl(t), 1700, .10)
def seabuoy(c, t, tod='one', hz=430, bx=1010, s=560, tilt=0.0, bird=True, amp=.6, f=None):
    """What one sees out of the windows of the wheelhouse: the buoy, close."""
    sky7(c, tod, hz, t); w = Sea7(tod, hz, amp, .2, bottom=720); w.draw(c, t, [buoy_on(4, bx, s, t, f, bird=on_top(t) if bird else None, lean=tilt)])
def what7(c, i, k, x, y):
    """The three things one says on the radio."""
    if k < .02: return
    c.save(); c.translate(x, y); c.scale(k, k); rr(c, -165, -135, 330, 270, 30); fill_stroke(c, PAPER, 12)
    if i == 0: c.save(); c.translate(-6, 22); stay7(c, 0, 20, 220, 0, name=None, traps=False, ring=False); c.restore(); text(c, 'WHO', 0, 112, 58, INK)
    elif i == 1: c.save(); c.translate(-10, -26); engine7(c, 0, 0, 128, 0, 0, 0, needle=0); c.restore(); [line(c, [(-84, -100 if q > 0 else 40), (84, 40 if q > 0 else -100)], w, col) for w, col in ((36, INK), (20, EMBER)) for q in (1, -1)]; text(c, 'WHAT', 0, 112, 58, INK)
    else: pin7(c, 0, 26, 88, 1); text(c, 'WHERE', 0, 112, 58, INK)
    c.restore()
def s_radio(c, t, u, d):
    act = lambda c: bustv(c, 1180, 520, 130, t, hands=((-1.35, .95), (1.0, 3.0)), bends=(1, -1), mood='calm', look=(-.5, -.1), talk=.5 + .5 * math.sin(t * 11) if u > 1.2 else 0, blink=bl(t))
    wheelroom7(c, t, lambda c: seabuoy(c, t), 'one', lerp(960, 900, ease(u / d)), 520, 1.10, actors=lambda c: (act(c), mic3(c, 1180 - 1.35 * 130, 520 + .95 * 130 - 20, 110, -.2)), mic=False, dark=.22, fl=fl(t) * .5, wheel=False)
    for i, wd in enumerate((15, 19, 23)): what7(c, i, pop(t, A('n1h', wd) - .15), 420 + 380 * i - 40, 250)
def s_easy(c, t, u, d):
    z = lerp(1.25, 2.1, ease((t - A('n1h', 28)) / 1.6))
    wheelroom7(c, t, lambda c: seabuoy(c, t), 'one', lerp(1050, 985, ease(u / 2)), lerp(470, 370, ease(u / 2)), z, actors=lambda c: bustv(c, 1230, 560, 130, t, hands=((-1.5, -.55 if u > .5 else 1.4), (1.0, 3.0)), mood='happy' if u > .5 else 'calm', look=(-1, -.4)), dark=.18, fl=fl(t) * .5, wheel=False)
def pearlnight(c, t, u, tk, mood='stern', look=(-.2, .1), x=1010, z=1.45, arms=((-1.35, .85), None), storm=0.0, map_=None, cx=None, tilt=0.0, blink=0.0, point=None):
    """Pearl at her radio at night."""
    act = lambda c: (pearl7(c, x, 500, 138, t, mood=mood, look=look, talk=tk, arms=arms, blink=blink, tilt=tilt, point=point), mic3(c, x + arms[0][0] * 138, 500 + arms[0][1] * 138 - 22, 100, .1) if arms and arms[0] else None)
    office7(c, t, lambda c: harborview(c, t, 'harbor', 1.0), cx or x + 60, 520, z, night_=.30, lamp_=1.0, actors=act, talk=tk, storm=storm, map_=map_)
def s_p1(c, t, u, d): pearlnight(c, t, u, talk('d1', t), look=(-.2, .1) if u < .9 else (.9, -.3), z=lin(u, d, 1.45, 1.52))
def s_look(c, t, u, d):
    x, y, z = lerp(1250, 1160, ease(u / 1.6)), lerp(640, 560, ease(u / 1.6)), lerp(1.15, 2.0, ease(u / 1.8))
    def over(c): k = ease((u - .5) / .8); q = (lerp(1700, MOL[0] + 120, k), lerp(1100, MOL[1] + 10, k) + 6 * math.sin(t * 3)); line(c, [(q[0] + 60, q[1] + 52), (q[0] + 420, q[1] + 520)], 104, INK); line(c, [(q[0] + 60, q[1] + 52), (q[0] + 420, q[1] + 520)], 74, TEAL); c.save(); c.translate(*q); c.rotate(-.85); rr(c, -18, -30, 150, 74, 36); fill_stroke(c, EMBER, 12); rr(c, 60, -42, 76, 98, 34); fill_stroke(c, EMBER, 12); c.restore()
    chart7(c, t, x, y, z, over=over); wash(c, (.10, .06, .16), .10)
def s_teeth(c, t, u, d):
    """Six rocks under the water, and what they do to boats."""
    a = A('n1i', 23); v = t - a; bite = 46 * math.exp(-((v - .12) / .16) ** 2); top = 400; under7(c, t, 'ledge', top, .6); P = surf7(c, t, top, 'one', hz=top - 8, amp=9)
    with light_('one', .85):
        x = -200 + 1180 * clamp((u + .2) / (a - (t - u) + .12)) if v < .12 else 980; by = top + 14 + 8 * math.sin(t * 2)
        for j, (tx, tw_, h) in enumerate(TEETH): tooth7(c, tx, 1010 - bite * (1 if j in (2, 3) else .2), tw_, h * 1.24, kelp=.6, t=t, seed=j)
        q = max(0, v - .12)
        for k in ((-1, 1) if q > 0 else (0,)):
            c.save()
            if k: c.new_path(); cut_ = [(980, -400), (1010, 330), (960, 380), (1012, 430), (980, 800)]; c.translate(k * 150 * min(1.2, q), 150 * q * q + 12); c.translate(980, top); c.rotate(k * .55 * min(1.4, q)); c.translate(-980, -top); c.move_to(980 + k * 900, -400); [c.line_to(*p) for p in cut_]; c.line_to(980 + k * 900, 800); c.close_path(); c.clip()
            fish7(c, x, by, 470, t, 7, lamps=0, who=False, smoke_=0 if k else 1, name=False, win=0); c.restore()
        if q > 0: [(c.arc(980 + 240 * math.cos(i * 2.4) * min(1, q * 2) , top + 40 + 150 * math.sin(i * 1.7) * min(1, q * 2) - 60 * q, 9 + 6 * (i % 3), 0, 2 * math.pi), fillc(c, 'E8FBFF', max(0, .9 - q * .5))) for i in range(18)]
    line(c, P, 9, rgb('B8E4F0'), .9)
    if v > .02: text(c, 'CRUNCH', 980, 250 - 30 * min(1, v), 170 * max(.02, out_back((v - .06) / .2, 2)), PAPER, stroke=22) if v > .08 else None
def s_p2(c, t, u, d):
    def m(c):
        c.save(); rr(c, 1330, 110, 720, 460, 10); fill_stroke(c, rgb('8A5230'), 14); rr(c, 1348, 128, 684, 424, 4); c.clip(); c.translate(1348, 128); c.scale(.238, .262); c.set_source_surface(once('chart7', CW + 120, CHH + 120, lambda c: (c.set_source_rgb(*rgb('5A3A2A')), c.paint(), c.translate(60, 60), chart_base(c)), False), -60, -60); c.paint(); pin7(c, *FISHP, 250, 1, '2F8F6B'); pin7(c, *MOL, 250, pop(t, S0('d2') - .1), 'E8354A'); c.restore()
    pearlnight(c, t, u, talk('d2', t), 'stern', (1, -.3), x=1120, z=1.30, cx=1420, map_=m)
def s_still6(c, t, u, d):
    v = t - A('n1j', 6) + .1
    if v < 0: wheelroom7(c, t, lambda c: seabuoy(c, t), 'one', 1090, 450, 1.45, actors=lambda c: bustv(c, 1230, 560, 130, t, mood='calm', look=(-1, -.4), tilt=-.08), dark=.2, fl=fl(t) * .5, wheel=False)
    else:
        sky7(c, 'one', 900, t); 
        with light_('one', .9): buoy7(c, 960, 1610, 2300, t, .01 * math.sin(t * 1.2), fl(t))
        with light_('one', .95): corm7(c, 1560, 1100, 560, t, face=-1, mood='rent', look=1)
        redlight(c, 960, -300, fl(t), 1700, .10)
def s_p3(c, t, u, d): pearlnight(c, t, u, talk('d3', t), 'stern', (-.6, -.2) if u > 1.0 else (-.1, .1), x=1010, z=lin(u, d, 1.32, 1.42), storm=.0)
def s_p3b(c, t, u, d): k = t > A('d3', 20); pearlnight(c, t, u, talk('d3', t), 'stern', (0, 0), x=1010, z=1.7, arms=((-1.35, .85), (1.62, .62 + .06 * math.sin(t * 9)) if k else None), point=(.10, -.62) if k else None)
def s_thatsname(c, t, u, d):
    act = lambda c: (bustv(c, 1180, 520, 130, t, hands=((-1.35, .95), (1.0, 3.0)), mood='happy' if u > .9 else 'calm', look=(-.3, 0), talk=.5 + .5 * math.sin(t * 11) if u < 2 else 0), mic3(c, 1180 - 1.35 * 130, 520 + .95 * 130 - 20, 110, -.2)); on = 1.0 if u < d - .5 else (1 if math.sin(t * 40) > 0 else 0)
    wheelroom7(c, t, lambda c: seabuoy(c, t), 'one', 930, 500, 1.22, actors=act, mic=False, dark=.22, fl=fl(t) * .5, wheel=False, radio_on=on, talk=0)
def s_dead(c, t, u, d):
    on = 1.0 if u < .12 else (.5 + .5 * math.sin(t * 44) if u < .5 else 0); wheelroom7(c, t, lambda c: seabuoy(c, t, bx=1500), 'one', 420, 520, lin(u, d, 2.2, 2.35), radio_on=max(0, on), dark=.30 + .2 * (u > .5), fl=fl(t) * .5, wheel=False, lamp_=1.0)
def s_fine(c, t, u, d):
    x, y, z = lerp(1130, 1140, u / d), 520, lin(u, d, 1.0, 1.12)
    def over(c): k = pop(u, .35, .28); pin7(c, MOL[0], MOL[1] + 6, 110, k, word='YOU ARE HERE', size=.72)
    chart7(c, t, x, y, z, over=over); wash(c, (.10, .06, .16), .08)
def bed7(c, t, u, tod, lx, mood='happy', look=(1, 0), z=1.0, blink=0.0, bx=300, bird=None, f=None, boat_x=760, hz=566, cx=960, cy=580, ls=230, snore=0.0, amp=.7):
    """He sits on deck in a blanket with a mug, the lighthouse where lx is."""
    with Cam(c, z, cx, cy):
        sky7(c, tod, hz, t); w = Sea7(tod, hz, amp, .15); an = beam(t, 2)
        if lx is not None:
            with light_(tod): light7(c, lx, hz + 6, ls, t, .75 + .25 * max(0, math.sin(an)))
            beam7(c, *lamp_of(lx, hz + 6, ls), an, 1900, .12, .48)
        def who(c):
            c.save(); c.translate(-.20, -.10); c.scale(.0026, .0026); quilt7(c, t, mood, look, blink); c.restore()
        def rop(c, w): a = bp7(boat_x, w.at(5, boat_x, t) + 45, 900, w.tilt(5, boat_x, t) * .5, 1, *CLEAT_A); tie(c, (bx + 118, w.at(5, bx, t) - 50), a, 26, 11)
        w.draw(c, t, [buoy_on(5, bx, 560, t, f, bird=bird), boat_on(5, boat_x, 900, t, who=who, win=.4, sink=.05), (5, rop)])
    if snore > 0: [text(c, 'Z', 560 + 40 * i + 30 * v + 14 * math.sin(v * 6), 380 - 150 * v - 30 * i, 40 + 34 * v, PAPER, stroke=6) for i in range(2) for v in (((t * .45 + i * .5) % 1),) if v < .92]
def quilt7(c, t, mood, look, blink=0.0, mug=True):
    """Him in a blanket with a mug, 140 units high, feet at 0."""
    c.new_path(); c.move_to(-58, 0); c.curve_to(-66, -50, -44, -84, 0, -86); c.curve_to(44, -84, 66, -50, 58, 0); c.close_path(); fsq(c, '4F8FD0', 5); [line(c, [(q, -70 + abs(q) * .5), (q * 1.15, 0)], 4, Q('FFC93A')) for q in (-34, 0, 34)]; head(c, 0, -112, 40, mood=mood, look=look, halo=False, blink=blink)
    if mug: rr(c, 20, -62, 24, 24, 4); fsq(c, 'E8743C', 4); [puff(c, 32 + 5 * math.sin(t * 2 + i), -68 - 26 * v, 3 + 5 * v, (1, 1, 1), .5 * (1 - v)) for i in range(3) for v in (((t * .5 + i / 3) % 1),)]
def s_night(c, t, u, d): bed7(c, t, u, 'one', 1660, 'happy' if u > 1.2 else 'calm', (1, 0), lin(u, d, 1.0, 1.05), bird=on_top(t, mood='calm'))
def s_north(c, t, u, d):
    c.set_source_rgb(*rgb('8E6238')); c.paint(); [line(c, [(0, q), (W, q + 5)], 7, rgb('74502C')) for q in range(50, H, 140)]; glow(c, 1500, 200, 900, SUN, .35); k = lin(u, d, 1.0, 1.05)
    with Cam(c, k, 960, 480): compass7(c, 960, 520, 325, 0, t, .16 * math.exp(-u * 1.8) * math.sin(u * 8), far=.93)
    redlight(c, 300, 0, fl(t), 1500, .06)
def s_safe(c, t, u, d): bed7(c, t, u, 'one', 1660, 'happy', (0, .2), lerp(1.9, 1.0, ease(u / d)), 1.0, bird=on_top(t, mood='happy', blink=1), cx=560, cy=640, snore=1 if u > .8 else 0)

a_ = lambda k, i, d=.10: A(k, i) - d
SHOTS_A = [(0.0, s_open), (a_('h1', 13), s_else), (S0('h2') - .22, s_one), (S0('h3') - .24, s_two), (S0('h4') - .24, s_three), (S0('h5') - .24, s_four), (S0('title') - .30, s_title),
           (CS[1], card1), (a_('n1a', 2), s_buy), (a_('n1a', 9), s_name), (S0('n1b') - .12, s_tell), (a_('n1b', 16), s_pearl), (a_('n1b', 19), s_board), (S0('n1c') - .15, s_out), (a_('n1c', 6), s_engine), (a_('n1c', 8, .02), s_quiet),
           (S0('n1d') - .12, s_jacket), (a_('n1d', 3), s_anchor), (a_('n1d', 10), s_rope), (a_('n1d', 23, .30), s_deep), (S0('n1e') - .9, s_drift), (a_('n1e', 13), s_red), (S0('c1') - .12, s_count), (S0('n1f') - .15, s_buoy), (a_('n1f', 16), s_bird), (S0('n1g') - .12, s_law), (a_('n1g', 13), s_chained), (a_('n1g', 29), s_never),
           (S0('n1h') - .48, s_tie), (a_('n1h', 5), s_radio), (a_('n1h', 24), s_easy), (S0('d1') - .12, s_p1), (S0('n1i') - .12, s_look), (a_('n1i', 9), s_teeth), (S0('d2') - .12, s_p2), (S0('n1j') - .12, s_still6), (S0('d3') - .12, s_p3), (a_('d3', 14), s_p3b), (S0('n1k') - .12, s_thatsname), (a_('n1k', 9), s_dead), (a_('n1k', 14), s_fine), (S0('n1l') - .15, s_night), (a_('n1l', 14), s_north), (a_('n1l', 18), s_safe)]
