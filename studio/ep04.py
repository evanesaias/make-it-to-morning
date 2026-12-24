"""Episode 4, the Christmas special: something lands on the roof at 3 AM. Do not look up the chimney."""
import sys
from assets_home import *
from assets_home import _room

PLAN = [('hook', 0, .14), ('wake', .05, .12), ('title', .08, .36), ('gift', .06, .10), ('alarm', .05, .22), ('q1', .06, 1.45), ('a1', 0, .24), ('out', .05, .30), ('cold', .14, .10), ('wait', .10, .26), ('capt', .22, .26), ('didnt', .10, .52),
        ('boot', .14, .50), ('since', .12, .16), ('three', .06, .62), ('turn', .08, .34), ('end', .06, 1.25)]
L, TOTAL = timeline('ep04', PLAN)
CH = caption_chunks(L)
hook, wake, title, gift_, alarm, q1, a1, out, cold, wait, capt, didnt, boot, since, three, turn, end = [L[k] for k, _, _ in PLAN]
for ch in CH:
    if ch['key'] == 'hook' and ch['t0'] > hook.at(10) - .10 or ch['key'] == 'wait' and ch['words'][0][0] == "DON'T.": ch['col'] = EMBER
M0, M1 = 180, 444     # 3:00 AM to sunrise at 7:24
minute = clock([(0, 180), (title.t0, 181), (q1.t0, 182), (out.t0, 184), (cold.t0 - .30, 187), (cold.t0 - .02, 200), (wait.at(12), 203), (wait.at(14), 211), (capt.t0, 214), (boot.t0 - .34, 216), (boot.t0 + .04, 444), (since.t0 - .30, 446), (since.t0 + .16, 0), (three.t0 - .12, 0), (three.t0 + .20, 180), (turn.t0 - .34, 180), (turn.t0, 447), (TOTAL, 448)])

# ---------------- the room, seen through a moving camera ----------------
PLAID = rgb('E8414F')
class View:
    """with View(c, wx, wy, z): the point wx, wy of the long wall sits at sx, sy on screen."""
    def __init__(s, c, wx, wy, z=1.0, sx=CX, sy=860, rot=0.0): s.c, s.a = c, (wx, wy, z, sx, sy, rot)
    def __enter__(s): c = s.c; wx, wy, z, sx, sy, rot = s.a; c.save(); c.translate(sx, sy); c.rotate(rot); c.scale(z, z); c.translate(-wx, -wy); return c
    def __exit__(s, *a): s.c.restore()
def blanket(c, x, y, s, t=0):
    """Red plaid blanket thrown over the seat. x,y: top middle."""
    def path(): c.new_path(); c.move_to(x - 150 * s, y); c.curve_to(x - 60 * s, y - 26 * s, x + 60 * s, y - 22 * s, x + 150 * s, y + 4 * s); c.line_to(x + 172 * s, y + 250 * s); c.curve_to(x + 120 * s, y + 284 * s, x + 60 * s, y + 240 * s, x, y + 272 * s); c.curve_to(x - 60 * s, y + 296 * s, x - 120 * s, y + 246 * s, x - 176 * s, y + 262 * s); c.close_path()
    path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, PLAID, 14 * s); c.save(); path(); c.clip()
    for i in range(-3, 4): line(c, [(x + i * 50 * s, y - 40 * s), (x + i * 58 * s, y + 320 * s)], 17 * s, PAPER, .42)
    for i in range(7): line(c, [(x - 200 * s, y + (i * 48 - 8) * s), (x + 200 * s, y + (i * 48 + 4) * s)], 17 * s, rgb('7E1E30'), .42)
    c.restore(); path(); c.set_source_rgb(*INK); c.set_line_width(14 * s); c.stroke()
def tag_on(c, x, y, s, t=0): tag(c, x, y, s, .12 + .05 * math.sin(t * 2.4))
def present(c, x, y, s, t, on, wob=0.0, tag_=True):
    """The present that beeps: white paper, red ribbon, a red light inside. x: middle, y: floor."""
    if on > .02: glow(c, x, y - s * .5, s * 1.7, rgb('FF3B3B'), .75 * on)
    gift(c, x - s / 2, y - s, s, mix(rgb('F6EFFF'), rgb('FF9A8A'), .55 * on), RED_, 1.0, wob)
    if on > .02: c.save(); rr(c, x - s * .5, y - s * .78, s, s * .78, s * .05); c.clip(); glow(c, x + s * .23, y - s * .36, s * .46, rgb('FF3B3B'), .95 * on); glow(c, x + s * .23, y - s * .36, s * .15, (1, .9, .8), on); c.restore()
    if tag_: tag_on(c, x - s * .26, y - s * .62, s * .42, t)
XB, SB = TREE_X - 300, 270       # where the present stands
def lights(c, t, x0, x1, y=300, on=1.0, sway=0.0):
    a = int(x0 // 520); b = int(x1 // 520) + 1
    for i in range(a, b): bulbs(c, [(p, q + sway * math.sin((p - i * 520) / 520 * math.pi) * 40) for p, q in swag(i * 520, (i + 1) * 520, y, 1, 58)], t, 13, on, i * 3)
def room(c, t, x0, x1, tree=1.0, ember=1.0, jolt=0.0, on=0.0, sofa=True, eaten=True, strings=True, box_=True, lit=1.0, strlit=1.0):
    """The living room between x0 and x1 (world). jolt: how hard the house is shaking."""
    blit(c, room_wall()); w = lambda i: jolt * .12 * math.sin(t * 31 + i * 1.9)
    if x0 < DOOR_X + 300: wreath(c, DOOR_X, FY - 560, 110, t)
    if x0 < TABLE_X + 300 and x1 > TABLE_X - 300: cookies(c, TABLE_X, FY - 292, 1.0, eaten, 1 if eaten else 3, .12 if eaten else 1.0)
    if sofa and x1 > SOFA_X - 460 and x0 < SOFA_X + 460: blanket(c, SOFA_X + 185, FY - 330, 1.06)
    if x1 > FIRE_X - 480 and x0 < FIRE_X + 480:
        embers(c, FIRE_X, FY - 6, t, ember)
        for i, (dx, col, f) in enumerate(((-400, RED_, 1), (-288, rgb('2F8F63'), 1), (288, rgb('3F62D8'), -1), (400, RED_, -1))): stocking(c, FIRE_X + dx, 742, 210, col, .02 * math.sin(t * 1.6 + i) + w(i), f)
        wreath(c, FIRE_X, 520, 120, t)
    if x1 > TREE_X - 460:
        xtree(c, TREE_X + 16 * w(3), FY + 60, 1000, tree, t); gift(c, TREE_X + 175, FY - 70, 230, rgb('4D7BE0'), PAPER, 1, w(5) * .3); gift(c, TREE_X - 70, FY - 10, 200, rgb('39A96B'), SUN, 1, w(6) * .3)
        if box_: present(c, XB, FY + 130, SB, t, on, .05 * on * math.sin(t * 60))
    if strings: lights(c, t, x0, x1, 300, strlit, jolt * math.sin(t * 24))
def dim(c, a=.34): wash(c, (.02, .03, .13), a)
def dust(c, x, y, k, n=22, seed=3, spread=300, col=(.93, .90, .96), fall=520):
    """Dust shaken loose. k: seconds since the hit."""
    if k <= 0 or k > 2.2: return
    R = random.Random(seed); c.push_group()
    for _ in range(n): dx = R.uniform(-1, 1); v = R.uniform(.5, 1.2); yy = y + fall * v * k * (.35 + .5 * k); puff(c, x + dx * spread + 20 * math.sin(k * 5 + dx * 9), yy, R.uniform(7, 24) * (1 + k), col, 1)
    g = c.pop_group(); c.set_source(g); c.paint_with_alpha(.62 * max(0, 1 - k / 1.7))
def rattle(t, t0, f=26, d=5.0): return math.exp(-(t - t0) * d) * math.cos((t - t0) * f) if t >= t0 else 0.0

# ---------------- shots: f(c, t, u, d) ----------------
T1, T2 = .30, hook.at(6) + .02
def burst(c, x, y, k, n=34, seed=5, s=1.0):
    """Snow thrown off the roof."""
    if k <= 0 or k > 1.6: return
    R = random.Random(seed)
    c.push_group()
    for _ in range(n): a = R.uniform(-2.95, -.20); v = R.uniform(260, 760) * s; puff(c, x + math.cos(a) * v * k, y + math.sin(a) * v * k * .8 + 620 * k * k, R.uniform(9, 40) * s * (1 - k * .4), (.95, .97, 1), 1)
    g = c.pop_group(); c.set_source(g); c.paint_with_alpha(.95 * max(0, 1 - k / 1.5))
def outside(c, t, squash=0.0, win=1.0, door=0.0, hx=CX, hy=1190, hs=900, man=True, tod='night', hat=None):
    blit(c, yard(tod), -110, 0); moon(c, 188, 430, 62) if tod == 'night' else None; house(c, hx, hy, hs, t, 1.0, win, squash, door=door, hat=hat)
    if man: snowman(c, 150, 1345, 340, t, 1)
    [candycane(c, hx + k * 118, hy + 150, 125, -k) for k in (-1, 1)]
def s_roof(c, t, u, d):
    """Quiet street, one house. Then the roof takes a hit."""
    r = rattle(t, T1); hit = max(0, t - T1)
    with Cam(c, 1.0 + .09 * ease(u / d), 640, 900, 16 * r * math.sin(t * 60), 22 * r):
        outside(c, t, r, hx=570, hy=1215, hs=820)
        if u < T1 + .05: v = u / T1; c.save(); c.translate(lerp(-300, 760, v), lerp(260, 420, v)); c.rotate(.12); c.scale(1, .34); glow(c, 0, 0, 430, (.01, .01, .05), .95); c.restore()     # a shadow slides over the house
        burst(c, 600, 500, hit * 1.05); burst(c, 790, 660, hit * .9 - .04, 18, 9, .8)
        [line(c, [(570 + math.cos(a) * 230, 500 + math.sin(a) * 120), (570 + math.cos(a) * (230 + 130 * out_cubic(hit * 4)), 500 + math.sin(a) * (120 + 100 * out_cubic(hit * 4)))], 16, PAPER, max(0, 1 - hit * 2.4)) for a in (-2.8, -2.3, -1.75, -1.2)] if hit > 0 else None
    snow(c, t, .30, .8, .9, (0, 1)); vignette(c, .45)
def ceiling(c, t, jolt, k):
    """Wooden ceiling seen from below; k: seconds since something landed on it."""
    c.rectangle(-80, -80, W + 160, 500); fillc(c, '5E3548')
    for i in range(-3, 9): line(c, [(CX + (i - 2.5) * 330, -90), (CX + (i - 2.5) * 205, 420)], 13, INK, .55)
    if k > 0: q = out_cubic(k * 3); [(c.save(), c.translate(640, 330), c.scale(1, .36), c.arc(0, 0, 90 + (150 + 130 * i) * q, 0, 2 * math.pi), c.set_source_rgba(1, .93, .80, max(0, .8 - k * 1.6 - .15 * i)), c.set_line_width(15), c.restore(), c.stroke()) for i in range(3)]
    for i, w in ((0, 60), (1, 34)): line(c, [(-90, 412), (W + 90, 412)], w, (INK, rgb('9C5A48'))[i])
def s_ceiling(c, t, u, d):
    r = rattle(t, T2, 30, 4.2); k = t - T2; j = max(0, 1 - k / .9) if k > 0 else 0
    with Cam(c, 1.03 + .05 * u / d, CX, 900, 14 * r * math.sin(t * 55), 26 * r):
        with View(c, FIRE_X - 560, 860, 1.0): room(c, t, FIRE_X - 1150, FIRE_X + 50, jolt=j, strings=False, sofa=False)
        dim(c, .30); glow(c, 1010, 1080, 620, EMBER, .30); ceiling(c, t, j, k); bulbs(c, swag(-40, W + 40, 446 + 26 * r, 3, 46 + 40 * r), t, 15, .25 if 0 < k < .10 or .18 < k < .24 else 1.0, 2)
        bust(c, 420, 1010, 205, t, shiver=.5 * (k > 0), mood='shock' if k > -.02 else 'calm', look=(.55, -1.4), tilt=-.10 if k > 0 else 0, hands=((-1.0, 3.2), (1.0, 3.2)), halo=True); dust(c, 640, 430, k, 30); dust(c, 300, 430, k - .06, 14, 8, 200)
    vignette(c, .5)
def hearth_open(c, t, z, wy, sy, k=0, soot=0.0, look_up=False):
    with View(c, FIRE_X, wy, z, CX, sy): room(c, t, FIRE_X - 560, FIRE_X + 560, tree=0, jolt=k, box_=t < gift_.at(8))
def s_chimney(c, t, u, d):
    """The black hole above the embers. Soot trickles out of it."""
    k = ease(u / d)
    hearth_open(c, t, 1.05 + .34 * k, 905, 800, .12); dim(c, .20)
    z = 1.05 + .34 * k; y0 = 800 + (775 - 905) * z; g = cairo.LinearGradient(0, y0, 0, y0 + 230 * z); g.add_color_stop_rgba(0, 0, 0, .02, .95); g.add_color_stop_rgba(1, 0, 0, .02, 0); c.save(); c.rectangle(CX - 225 * z, y0 - 20, 450 * z, 300 * z); c.clip(); c.set_source(g); c.paint(); c.restore()
    R = random.Random(6)
    for i in range(34): sp = R.uniform(.5, 1.1); v = (t * sp + R.random()) % 1; x = CX + R.uniform(-170, 170) * z * (.8 + .3 * v); c.arc(x, y0 + 330 * z * v * v + 20, R.uniform(3, 9) * z, 0, 2 * math.pi); fillc(c, '0B0914', .9 * (1 - v ** 3))
    q = ease(ramp(u, .10, 1.0)); c.save(); c.translate(CX - 40, lerp(2150, 1790, q)); c.rotate(-.16 * q); head(c, 0, 0, 250, face=False, halo=False); c.restore()
    vignette(c, .72)
def z_z(c, x, y, t, s=1.0):
    for i in range(3): v = (t * .5 + i / 3) % 1; text(c, 'Z', x + 60 * v * s + 14 * math.sin(v * 7), y - 190 * v * s, (44 + 54 * v) * s, PAPER, stroke=8 * s) if v < .94 else None
def sleeper(c, x, y, r, floor):
    """Him on the couch, blanket up to the chin and hanging to the floor."""
    c.save(); c.rectangle(x - r * 4, y - r * 4, r * 8, floor - 120 - y + r * 4); c.clip(); bust(c, x, y, r, 0, mood='tired', blink=1, tilt=.20, look=(0, .4), hands=((-.5, 3.0), (.5, 3.0)), halo=True); c.restore()
    def path(): c.new_path(); c.move_to(x - r * 1.45, y + r * 1.95); c.curve_to(x - r * 1.2, y + r * 1.35, x - r * .5, y + r * 1.42, x - r * .1, y + r * 1.55); c.curve_to(x + r * .3, y + r * 1.40, x + r * 1.1, y + r * 1.36, x + r * 1.45, y + r * 1.95); c.curve_to(x + r * 1.62, y + r * 2.5, x + r * 1.55, floor - 90, x + r * 1.72, floor - 14); c.curve_to(x + r * 1.0, floor + 14, x + r * .5, floor - 30, x, floor - 4); c.curve_to(x - r * .6, floor + 16, x - r * 1.1, floor - 28, x - r * 1.80, floor - 6); c.curve_to(x - r * 1.58, floor - 90, x - r * 1.62, y + r * 2.5, x - r * 1.45, y + r * 1.95); c.close_path()
    path(); fillc(c, PLAID); c.save(); path(); c.clip()
    for i in range(-4, 5): line(c, [(x + i * r * .42, y + r), (x + i * r * .47, floor + 40)], r * .14, PAPER, .42)
    for i in range(9): line(c, [(x - r * 2, y + r * (1.62 + i * .42)), (x + r * 2, y + r * (1.68 + i * .42))], r * .14, rgb('7E1E30'), .42)
    line(c, [(x - r * 1.5, floor - 118), (x + r * 1.5, floor - 118)], 10, INK, .25); c.restore(); path(); c.set_source_rgb(*INK); c.set_line_width(r * .115); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
def s_asleep(c, t, u, d):
    """Asleep on the couch by the embers. The gas is already on the floor."""
    with View(c, FIRE_X - 610 + 60 * u / d, 900, 1.10 + .05 * u / d, CX, 860):
        room(c, t, FIRE_X - 1160, FIRE_X + 20, sofa=False); sleeper(c, SOFA_X + 165, FY - 500 + 5 * math.sin(t * 2), 142, FY + 20); box(c, SOFA_X + 320, FY - 300, 120, 270, 56, rgb('4E6FB4'), 16)
    dim(c, .24); glow(c, 900, 1130, 560, EMBER, .32); gas(c, t * 1.4, .55, box_=(300, 1130, W + 200, 1330), n=9, curl=True, scale=.8); z_z(c, 640, 560, t); vignette(c, .5)
def s_pound(c, t, u, d):
    """His head pounds."""
    p = max(0, math.sin(t * 9.4)) ** 3
    with Cam(c, 1.0 + .06 * u / d + .025 * p, CX, 880):
        with View(c, FIRE_X - 200, 880, 1.25): room(c, t, FIRE_X - 700, FIRE_X + 300)
        dim(c, .42); glow(c, CX, 860, 760, rgb('FF6A5A'), .16 + .20 * p)
        for i in range(3): v = (t * 1.5 + i / 3) % 1; c.arc(CX - 30, 900, 330 + 330 * v, 0, 2 * math.pi); c.set_source_rgba(1, .45, .36, .55 * (1 - v)); c.set_line_width(20 * (1 - v) + 3); c.stroke()
        bust(c, CX - 30, 920, 300, t, mood='woozy', look=(.2, .2), tilt=.06 * math.sin(t * 3), hands=((-1.06, .02), (1.06, -.02)), bends=(-1, 1), halo=False)
    gas(c, t * 1.4, .35, box_=(0, 1150, W, 1500), n=8, curl=False); vignette(c, .55)
def s_beep(c, t, u, d):
    """Under the tree, one present has a red light in it."""
    k = ease(u / d); on = beep4(t, t0=wake.at(10))
    with View(c, lerp(TREE_X - 70, XB + 40, k), lerp(900, FY - 10, k), lerp(.98, 1.42, k), CX, lerp(860, 900, k)):
        room(c, t, TREE_X - 620, TREE_X + 520, on=on); beeps(c, XB, FY - 10, 150, t, on, span=1.0)
    dim(c, .08); vignette(c, .55)

def globe(c, x, y, r, t, k=1.0):
    """Snow globe with the house and him in it."""
    c.new_path(); c.move_to(x - r * .74, y + r * .78); c.line_to(x + r * .74, y + r * .78); c.line_to(x + r * .92, y + r * 1.24); c.line_to(x - r * .92, y + r * 1.24); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('9C2F40'), 18); rr(c, x - r * .98, y + r * 1.18, r * 1.96, r * .20, r * .08); fill_stroke(c, SUN, 15)
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgb(*rgb('1C2766')); c.fill(); c.save(); c.arc(x, y, r, 0, 2 * math.pi); c.clip(); vgrad(c, [(0, '101545'), (1, '5468C8')], y - r, y + r); glow(c, x, y + r * .2, r * 1.1, SUN, .28); oval(c, x, y + r * .98, r * 1.25, r * .52); fillc(c, 'DCE5FF'); house(c, x - r * .20, y + r * .56, r * 1.16, t, 1.0, 1.0); hero(c, x + r * .62, y + r * .66, r * .52, mood='scared', look=(-.8, -.6), hands=((-.16, .02), (.16, .02)))
    R = random.Random(8)
    for i in range(80): a = R.uniform(0, 6.28); q = r * math.sqrt(R.random()); w = t * R.uniform(.8, 1.8); c.arc(x + q * math.cos(a + w), y + (q * math.sin(a + w * .7) + r * .3 * math.sin(w)), R.uniform(3, 8), 0, 2 * math.pi); fillc(c, (1, 1, 1), .9)
    c.restore(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(20); c.stroke(); c.new_path(); c.arc(x, y, r * .84, math.pi * 1.08, math.pi * 1.42); c.set_source_rgba(1, 1, 1, .65); c.set_line_width(22); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
def s_title(c, t, u, d):
    vgrad(c, [(0, '1B0E33'), (.5, '4A1B46'), (1, '8C2A44')]); glow(c, CX, 1340, 800, SUN, .30); snow(c, t, .15, .7, .8, (0, 1)); y = 700; q = .5 + .5 * math.sin(t * 9)
    k = out_back(u / .30, 1.5)
    with Cam(c, max(.02, k), CX, 1360, rot=.05 * math.sin(t * 5) * (1 - ease(u / d))): globe(c, CX, 1330, 270, t * 1.8)
    with Cam(c, .93, CX, y): title_words(c, u, y)
    bulbs(c, [(60, 330), (W - 60, 330), (W - 40, 350), (W - 40, 920), (W - 60, 940), (60, 940), (40, 920), (40, 350), (60, 330)], t, 17, 1.0, 0, True, 4.5); vignette(c, .42)

def mitt(c, x, y, s, rot=0.0, flip=1):
    """One mitten and sleeve reaching in, hand at x,y, arm trailing down."""
    c.save(); c.translate(x, y); c.scale(flip, 1); c.rotate(rot); c.scale(s, s); rr(c, -130, 180, 260, 1300, 60); fill_stroke(c, TEAL, 22); rr(c, -110, 118, 220, 92, 40); fill_stroke(c, PAPER, 20); c.save(); c.scale(.82, 1); c.arc(0, 0, 150, 0, 2 * math.pi); c.restore(); fill_stroke(c, EMBER, 22); c.save(); c.translate(-108, -30); c.rotate(-.55); rr(c, -42, -92, 84, 150, 42); c.restore(); fill_stroke(c, EMBER, 20); c.restore()
def wrap_bg(c, t, on):
    """The present so close that it fills the picture."""
    c.set_source_rgb(*mix(rgb('EFE6FA'), rgb('FF9C8E'), .50 * on)); c.paint()
    for i in range(7):
        for j in range(10): x, y = 40 + i * 176 + (j % 2) * 88, 40 + j * 205; [line(c, [(x - 28 * math.cos(q), y - 28 * math.sin(q)), (x + 28 * math.cos(q), y + 28 * math.sin(q))], 8, rgb('C9BCE6'), .75) for q in (0, 1.047, 2.094)]
    c.rectangle(705, -20, 190, H + 40); fill_stroke(c, RED_, 20); c.rectangle(-20, 1430, W + 40, 190); fill_stroke(c, RED_, 20)
    if on > .02: glow(c, 330, 1000, 900, rgb('FF3B3B'), .50 * on)
def s_tag(c, t, u, d):
    on = beep4(t, t0=wake.at(10)); k = out_back(u / .30, 1.3)
    with Cam(c, 1.02 + .05 * u / d, CX, 860):
        wrap_bg(c, t, on); q = ease(ramp(t, gift_.at(5) - .10, gift_.at(7))); c.save(); c.translate(30, 34); c.push_group(); tag(c, 500, 330, 700, .03 * math.sin(t * 3) - .04, 1.0, None, None, False); g = c.pop_group(); c.set_source_rgba(.1, .03, .15, .35); c.mask(g); c.restore()
        def front(c, s, w, h):
            text(c, 'TO:', -w * .34, h * .42, s * .13, rgb('8A5A36'), 'Patrick Hand', align='l'); line(c, [(-w * .08, h * .425), (w * .34, h * .425)], s * .014, rgb('8A5A36')); text(c, 'FROM:', -w * .34, h * .66, s * .13, rgb('8A5A36'), 'Patrick Hand', align='l'); line(c, [(w * .08, h * .665), (w * .34, h * .665)], s * .014, rgb('8A5A36'))
            if q > 0: [text(c, '?', x, y, s * .17 * max(.05, out_back((t - gift_.at(5) - .10 * i) / .22, 2)), EMBER, stroke=s * .018) for i, (x, y) in enumerate(((w * .14, h * .41), (w * .22, h * .655))) if t > gift_.at(5) + .10 * i]
        tag(c, 500, 330 - 40 * (1 - k), 700, .03 * math.sin(t * 3) - .04, 1.0, front); mitt(c, 700, 1240 + 500 * (1 - k), .82, -.30)
    vignette(c, .45)
def shards(c, x, y, k, n=26, seed=4, v0=900, s0=95):
    R = random.Random(seed); cols = ((rgb('F6EFFF'), rgb('C9BCE6')), (RED_, PAPER), (rgb('F6EFFF'), RED_))
    for i in range(n): a = R.uniform(0, 6.28); v = R.uniform(.35, 1.2) * v0; f = cols[i % 3]; shard(c, x + math.cos(a) * (120 + v * out_cubic(k * .9)), y + math.sin(a) * (120 + v * out_cubic(k * .9)) + 520 * k * k, s0 * R.uniform(.5, 1.25), a + k * R.uniform(-7, 7), f[0], f[1], i)
def s_rip(c, t, u, d):
    k = u / d; e = ease(k * 1.15)
    with Cam(c, 1.0 + .10 * k, CX, 850, 8 * noise(t * 9), 8 * noise(t * 8, 2)):
        with View(c, TREE_X - 100, 900, 1.2): room(c, t, TREE_X - 560, TREE_X + 480, box_=False)
        dim(c, .40); glow(c, CX, 850, 980, rgb('FF4A3E'), .85); co_alarm(c, CX, 850, lerp(180, 270, e), t, 1.0, .10 * noise(t * 6))
        for sd in (-1, 1):     # the paper splits and is dragged apart
            c.save(); c.translate(sd * 520 * e, 60 * e); c.rotate(sd * .30 * e); R = random.Random(3); P = [(CX, 440)] + [(CX + (46 if i % 2 else -40) * R.uniform(.6, 1.2), 440 + i * 82) for i in range(1, 11)] + [(CX, 1290), (CX + sd * 420, 1290), (CX + sd * 420, 440)]; poly(c, P); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('F6EFFF'), 18); c.save(); poly(c, P); c.clip(); c.rectangle(CX + sd * 210 - 50, 400, 100, 940); fillc(c, RED_); [[line(c, [(CX + sd * (90 + 110 * i) - 18, 540 + 160 * j), (CX + sd * (90 + 110 * i) + 18, 540 + 160 * j)], 7, rgb('C9BCE6')) for i in range(4)] for j in range(5)]; c.restore(); c.restore(); mitt(c, CX + sd * (300 + 520 * e), 980 + 60 * e, .74, sd * -.45, sd * -1)
        shards(c, CX, 850, k * .6, 18)
    wash(c, (1, .95, .9), .55 * (1 - u / .12)) if u < .12 else None; vignette(c, .45)
def s_alarm(c, t, u, d):
    on = beep4(t, .82, .14, .62, alarm.t0)
    with Cam(c, punch(u, .10) + .06 * u / d, CX, 800, 5 * on * noise(t * 30)):
        with View(c, TREE_X - 60, 900, 1.2): room(c, t, TREE_X - 520, TREE_X + 520, box_=False)
        dim(c, .46); wash(c, (.9, .10, .12), .20 * on); shards(c, CX, 860, .35 + u * .55, 18, 9, 900, 80); co_alarm(c, CX, 800, 330, t, max(.25, on), .03 * math.sin(t * 4)); beeps(c, CX, 800, 330, t, on, n=2, span=.95)
        for sd in (-1, 1): mitt(c, CX + sd * 330, 1090, .80, sd * -.42, sd * -1)
    vignette(c, .5)
def s_own(c, t, u, d):
    """You don't own one."""
    on = beep4(t, .82, .14, .62, alarm.t0)
    with Cam(c, punch(u, .05), CX, 900):
        with View(c, TREE_X - 180, 880, 1.15): room(c, t, TREE_X - 680, TREE_X + 420, box_=False)
        dim(c, .36); wash(c, (.9, .10, .12), .10 * on); bust(c, CX - 60, 860, 235, t, mood='shock', look=(.5, 1.1), hands=((-1.0, 3.2), (1.42, .98)), bends=(1, 1), tilt=-.05); co_alarm(c, 838, 1050, 158, t, max(.2, on), .12); q = out_back((t - alarm.at(7)) / .25, 2)
        for i, (x, y, z) in enumerate(((210, 640, 210), (880, 560, 170))): text(c, '?', x, y + 10 * math.sin(t * 6 + i), z * max(.03, out_back((t - alarm.at(6) - .12 * i) / .22, 2)), SUN, stroke=18) if t > alarm.at(6) + .12 * i else None
    vignette(c, .5)

def ic_look(c, x, y, s):
    """Looking up a chimney."""
    c.save(); c.rectangle(x - 200, y - 172, 400, 318); c.clip(); bricks(c, x - 100, y - 190, 200, 340, 34, BRICK, BRICK_D); c.rectangle(x - 100, y - 190, 200, 340); c.set_source_rgb(*INK); c.set_line_width(13); c.stroke(); rr(c, x - 58, y - 190, 116, 210, 6); fill_stroke(c, rgb('0B0914'), 11); head(c, x, y + 62, 62, mood='shock', look=(0, -1.8), sun=0, halo=False); c.restore()
def ic_batt(c, x, y, s):
    c.save(); c.translate(x, y - 6)
    for i, (dx, r) in enumerate(((-60, -.35), (50, .30))):
        c.save(); c.translate(dx, 24 - 12 * i); c.rotate(r); rr(c, -36, -78, 72, 156, 14); fill_stroke(c, rgb('2B2F5C'), 12); c.rectangle(-30, -72, 60, 52); fillc(c, SUN); rr(c, -16, -98, 32, 24, 6); fill_stroke(c, rgb('C9D0EE'), 9); text(c, '+', 0, -26, 56, INK); c.restore()
    c.restore()
def ic_out(c, x, y, s=1.0):
    """An open door and him running through it."""
    c.save(); c.translate(x, y); c.scale(s, s); box(c, -96, -150, 170, 262, 8, CREAM, 13); c.rectangle(-76, -130, 130, 242); fillc(c, '1C2766'); [(c.arc(-60 + (i * 47) % 110, -118 + (i * 61) % 180, 5, 0, 2 * math.pi), fillc(c, (1, 1, 1))) for i in range(9)]; hero(c, 18, 116, 232, feet=((.15, -.02), (-.16, -.05)), hands=((.19, .02), (-.18, .06)), lean=.20, mood='scared', sun=0, look=(.8, 0)); [line(c, [(-176, -30 + i * 44), (-120 + 14 * (i % 2), -30 + i * 44)], 13, INK) for i in range(3)]; c.restore()
T0 = q1.t0 + .10; CARDS = ((('LOOK UP', 'THE CHIMNEY'), ic_look), (('PULL THE', 'BATTERIES'), ic_batt))
def card_bg(c, t):
    on = beep4(t, .82, .14, .62, alarm.t0); hearth_open(c, t, 1.10, 900, 860); dim(c, .30); wash(c, (.9, .08, .12), .20 * on)
def s_choice(c, t, u, d):
    """Both answers are wrong tonight."""
    card_bg(c, t); choice(c, t - T0, max(.2, q1.at(6) - T0 - .10), a1.t0 - T0, 2, CARDS, timer=(q1.t1 + .02 - T0, a1.t0 - T0)); k = t - a1.t0
    if k > .10:
        q = out_back((k - .10) / .26, 2)
        with Cam(c, max(.02, q), CX, 1200, rot=-.05): text(c, 'NEITHER', CX, 1190, 170, EMBER, stroke=24)
def hide_neither(t): return a1.t0 - .05 < t < a1.at(1) - .08

def nose_eye(c, x, y, s, kind, k):
    """Round badge: a nose or an eye with a red bar through it."""
    if k <= 0: return
    with Cam(c, max(.02, out_back(k / .26, 2)), x, y):
        c.arc(x, y, s, 0, 2 * math.pi); fill_stroke(c, PAPER, s * .13)
        if kind == 'nose':
            c.new_path(); c.move_to(x - s * .13, y - s * .66); c.curve_to(x - s * .16, y - s * .2, x - s * .52, y + s * .02, x - s * .50, y + s * .26); c.curve_to(x - s * .48, y + s * .50, x - s * .20, y + s * .50, x - s * .12, y + s * .40); c.curve_to(x - s * .04, y + s * .54, x + s * .04, y + s * .54, x + s * .12, y + s * .40); c.curve_to(x + s * .20, y + s * .50, x + s * .48, y + s * .50, x + s * .50, y + s * .26); c.curve_to(x + s * .52, y + s * .02, x + s * .16, y - s * .2, x + s * .13, y - s * .66)
            c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*rgb('F7C7A8')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(s * .11); c.stroke(); [(oval(c, x + q * s, y + s * .27, s * .10, s * .07), fillc(c, INK)) for q in (-.27, .27)]
        else: c.new_path(); c.move_to(x - s * .62, y); c.curve_to(x - s * .3, y - s * .5, x + s * .3, y - s * .5, x + s * .62, y); c.curve_to(x + s * .3, y + s * .5, x - s * .3, y + s * .5, x - s * .62, y); c.close_path(); fill_stroke(c, (1, 1, 1), s * .11); c.arc(x, y, s * .21, 0, 2 * math.pi); fillc(c, INK)
        for w, col in ((.26, INK), (.14, rgb('F0283C'))): line(c, [(x - s * .68, y + s * .68), (x + s * .68, y - s * .68)], s * w, col)
def s_gas(c, t, u, d):
    """The gas rolls out of the fireplace and round him."""
    k = ease(u / d)
    with View(c, FIRE_X - 60 + 40 * k, 890, 1.08 + .06 * k, CX, 850):
        room(c, t, FIRE_X - 640, FIRE_X + 560, box_=False); sticker(c, (FIRE_X - 560, 560, FIRE_X + 120, 1420), lambda c: hero(c, FIRE_X - 150, FY + 190, 520, mood='calm' if u < .5 else 'woozy', look=(-.9 if (t * 1.3) % 2 < 1 else .9, 0), hands=((-.17, .16), (.17, .14))), w=5, a=.55)
    dim(c, .30); gas(c, t * 1.5, 1.25, box_=(-60, 800, W + 60, 1290), n=22, scale=1.0); gas(c, t * 1.2 + 9, .8, box_=(-60, 560, W + 60, 900), n=9, seed=9, scale=.8)
    nose_eye(c, 262, 540, 142, 'nose', t - a1.at(4) + .05); nose_eye(c, 818, 540, 142, 'eye', t - a1.at(6) + .05); q = ease(u / .3); rr(c, CX - 330, 1488, 660, 78, 39); c.set_source_rgba(*INK, .78 * q); c.fill(); text(c, "GREEN HERE SO YOU CAN SEE IT", CX, 1541, 42, mix(GAS, (1, 1, 1), .35)) if q > .5 else None; vignette(c, .5)
def s_ko(c, t, u, d):
    """The lights go out."""
    k = ease(ramp(t, a1.at(11), a1.at(14) + .10)); sh = 1 - k
    with Cam(c, 1.02 + .08 * u / d, CX, 900, 10 * math.sin(t * 3), 0, .03 * math.sin(t * 2.6)):
        with View(c, FIRE_X + 420, 880, 1.2): room(c, t, FIRE_X - 60, FIRE_X + 940, box_=False)
        dim(c, .40); bust(c, CX, 900 + 40 * k, 290, t, mood='woozy', blink=1 if k > .75 else 0, tilt=.34 * k + .05 * math.sin(t * 4), look=(0, .3), hands=((-1.0, 3.4), (1.0, 3.4)))
        for i in range(5): a = t * 3.2 + i * 1.257; x, y = CX + 60 * k + 330 * math.cos(a), 640 + 60 * k + 74 * math.sin(a); c.save(); c.translate(x, y); c.rotate(a); c.new_path(); [c.line_to(math.cos(j * math.pi / 5) * (34 if j % 2 == 0 else 15), math.sin(j * math.pi / 5) * (34 if j % 2 == 0 else 15)) for j in range(10)]; c.close_path(); fill_stroke(c, SUN, 8); c.restore()
    gas(c, t * 1.5, 1.2, box_=(-60, 900, W + 60, 1500), n=16); q = ease(ramp(t, a1.at(13) - .05, a1.at(14) + .34)) * .92
    for s_ in (0, 1): c.new_path(); y = lerp(-520, 830, q) if s_ == 0 else lerp(H + 520, 960, q); m = 260 * (1 - q); c.move_to(-20, -20 if s_ == 0 else H + 20); c.line_to(W + 20, -20 if s_ == 0 else H + 20); c.line_to(W + 20, y - (m if s_ else -m)); c.curve_to(W * .7, y + (m if s_ == 0 else -m) * .2, W * .3, y + (m if s_ == 0 else -m) * .2, -20, y - (m if s_ else -m)); c.close_path(); fillc(c, '05040F')
def s_getout(c, t, u, d):
    """The answer nobody was offered."""
    card_bg(c, t); wash(c, (.03, .03, .10), .5)
    for i, x in ((0, 190), (1, 890)):
        with Cam(c, .62, x, 690, rot=(-.20, .20)[i]): choice_card(c, x, 690, CARDS[i], (EMBER, TEAL)[i], 'AB'[i])
    k = t - a1.at(18) + .10
    if k > 0:
        q = out_back(k / .34, 1.5); y = lerp(-500, 800, q)
        with Cam(c, 1.16 + .03 * math.sin(t * 7), CX, y):
            choice_card(c, CX, y, (('GET OUT', 'NOW'), lambda c, x, y, s: ic_out(c, x + 10, y + 16, .92)), rgb('39C46D'), 'C', False); k2 = out_back((t - a1.at(22)) / .24, 2.4)
            if t > a1.at(22):
                with Cam(c, max(.02, k2), CX + 176, y - 236): c.arc(CX + 176, y - 236, 74, 0, 2 * math.pi); fill_stroke(c, rgb('39C46D'), 14); line(c, [(CX + 141, y - 234), (CX + 167, y - 206), (CX + 213, y - 264)], 22, PAPER)
    vignette(c, .4)
def choice_card(c, x, y, card, col, name, no=True):
    """One big answer card, standing by itself."""
    rr(c, x - 207, y - 263, 414, 550, 46); c.set_source_rgba(0, 0, 0, .35); c.fill(); rr(c, x - 207, y - 275, 414, 550, 46); fill_stroke(c, PAPER, 14); c.save(); rr(c, x - 200, y - 268, 400, 536, 40); c.clip(); c.rectangle(x - 210, y - 280, 420, 322); c.set_source_rgb(*mix(col, PAPER, .72)); c.fill(); c.restore(); card[1](c, x, y - 108, 1.0)
    lab = card[0]; sz = 58 if max(tw(q, 58) for q in lab) < 372 else 50; [text(c, q, x, y + 128 + (j - (len(lab) - 1) / 2) * (sz * 1.08), sz, INK) for j, q in enumerate(lab)]; c.arc(x - 172, y - 244, 56, 0, 2 * math.pi); fill_stroke(c, col, 13); text(c, name, x - 172, y - 219, 70, PAPER)
    if no: rr(c, x - 207, y - 275, 414, 550, 46); c.set_source_rgba(.10, .10, .22, .62); c.fill(); [line(c, [(x - 92, y - 108 - 92 * s), (x + 92, y - 108 + 92 * s)], w, cc) for w, cc in ((58, INK), (34, EMBER)) for s in (1, -1)]

def cross(c, x, y, s, k):
    if k <= 0: return
    q = max(.02, out_back(k / .2, 2)); [line(c, [(x - s * q, y - s * q * m), (x + s * q, y + s * q * m)], w * s, col) for w, col in ((.62, INK), (.36, rgb('F0283C'))) for m in (1, -1)]
def s_run(c, t, u, d):
    """Past the presents, past the cookies, to the door. (Look at the plate.)"""
    e = u / d; x = lerp(TREE_X - 120, TABLE_X + 190, ease(ramp(u, .44, out.at(5) - out.t0 - .04))) - 130 * ease(ramp(u, out.at(5) - out.t0 - .1, d)); p = t * 16
    with View(c, x, 900, 1.12, CX, 870):
        room(c, t, x - 540, x + 540, box_=False); cross(c, TREE_X - 0, FY + 60, 90, t - out.at(2) + .02); cross(c, TREE_X + 290, FY + 40, 80, t - out.at(2) - .08); cross(c, TABLE_X - 30, FY - 350, 100, t - out.at(5) + .02)
        def fig(c): c.translate(x + 30, 0); c.scale(-1, 1); hero(c, 0, FY + 250, 560, feet=((.18 * math.cos(p), -.10 * max(0, math.sin(p)) - .01), (-.18 * math.cos(p), -.10 * max(0, -math.sin(p)) - .01)), hands=((.17 * math.cos(p + 1), .04), (-.17 * math.cos(p + 1), .05)), lean=.24, mood='scared', look=(.8, 0))
        c.save(); sticker(c, (x - 330, 500, x + 330, 1520), fig, w=5, a=.6); c.restore()
        for i in range(6): v = (t * 2.4 + i / 6) % 1; puff(c, x + 120 + 220 * v, FY + 240 - 50 * v, 12 + 34 * v, (.86, .84, .92), .40 * (1 - v))
        for i in range(5): yy = 640 + i * 130; line(c, [(x + 330 + 50 * (i % 3), yy), (x + 560 + 40 * (i % 2), yy)], 11, PAPER, .35)
    dim(c, .18); gas(c, t * 1.5, .7, box_=(CX - 100, 700, W + 260, 1330), n=10); vignette(c, .45)

def porch(c, t, open_=0.0, inside=None, warm=1.0, ribbon=0.0, lightson=1.0):
    """The front door from outside, close. inside(c): what shows through the open door (clipped)."""
    c.set_source_rgb(*mix(rgb('8E3242'), rgb('141A46'), .34)); c.paint(); [line(c, [(-20, 60 + i * 96), (W + 20, 60 + i * 96)], 9, INK, .34) for i in range(16)]
    x0, y0, w, h = 250, 440, 580, 900; box(c, x0 - 62, y0 - 62, w + 124, h + 90, 12, mix(CREAM, rgb('141A46'), .20), 20)
    if open_ > .03:
        c.save(); c.rectangle(x0, y0, w, h); c.clip(); c.set_source_rgb(*rgb('FFD98C')); c.paint(); inside(c) if inside else None; c.restore(); c.rectangle(x0, y0, w, h); c.set_source_rgb(*INK); c.set_line_width(18); c.stroke()
        q = open_; poly(c, [(x0, y0), (x0 - 210 * q, y0 - 46 * q), (x0 - 210 * q, y0 + h + 60 * q), (x0, y0 + h)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mix(rgb('2F7F68'), rgb('141A46'), .25), 18); wreath_side = x0 - 105 * q; c.save(); c.translate(wreath_side, y0 + 330); c.scale(.42, 1); wreath(c, 0, 0, 130, t); c.restore()
        glow(c, x0 + w / 2, y0 + h * .55, 820, SUN, .34 * warm)
    else:
        c.rectangle(x0, y0, w, h); fill_stroke(c, mix(rgb('2F7F68'), rgb('141A46'), .12), 18); [box(c, x0 + 60 + a * 250, y0 + 560, 210, 260, 12, mix(rgb('2F7F68'), INK, .24), 11) for a in (0, 1)]; c.arc(x0 + w - 62, y0 + 500, 28, 0, 2 * math.pi); fill_stroke(c, SUN, 11)
        if ribbon < .02: wreath(c, x0 + w / 2, y0 + 270, 170, t)
        else:
            e = out_cubic(ribbon); c.rectangle(x0 + w / 2 - 50, y0, 100, h * e); fill_stroke(c, RED_, 15); ww = (w + 124) * e; c.rectangle(x0 + w / 2 - ww / 2, y0 + 250, ww, 100); fill_stroke(c, RED_, 15); bow_(c, x0 + w / 2, y0 + 300, 215 * out_back(ribbon / .9, 1.6)) if ribbon > .4 else None
    bulbs(c, [(x0 - 80, y0 + h - 60), (x0 - 80, y0 - 78), (x0 + w + 80, y0 - 78), (x0 + w + 80, y0 + h - 60)], t, 17, lightson)
    c.rectangle(-20, y0 + h + 28, W + 40, H); g = cairo.LinearGradient(0, y0 + h, 0, H); g.add_color_stop_rgb(0, *rgb('DCE6FF')); g.add_color_stop_rgb(1, *rgb('7F93DC')); c.set_source(g); c.fill(); line(c, [(-20, y0 + h + 30), (W + 20, y0 + h + 30)], 16, INK)
    box(c, x0 - 40, y0 + h + 60, w + 80, 96, 22, rgb('8A5A46'), 15); text(c, 'MERRY', x0 + w / 2, y0 + h + 132, 74, CREAM, track=8)
def s_burst(c, t, u, d):
    """The door bangs open and he is out."""
    q = out_back(u / .16, 1.3); k = ease(u / d)
    with Cam(c, 1.06 + .05 * k, CX, 950, 6 * noise(t * 14) * (1 - k)):
        def ins(c): gas(c, t * 1.4, 1.0, box_=(250, 440, 830, 900), n=9, curl=False)
        porch(c, t, min(1, q), ins); z = lerp(.55, 1.16, k); y = lerp(1300, 1500, k); p = t * 17
        sticker(c, (100, 380, 980, 1640), lambda c: hero(c, CX, y, 620 * z, feet=((-.13, -.03 - .07 * max(0, math.sin(p))), (.13, -.03 - .07 * max(0, -math.sin(p)))), hands=((-.24, -.02), (.24, -.04)), mood='shock', look=(0, 0)), w=6, a=.7)
        [puff(c, CX + (i - 4) * 70, y + 6 - 60 * math.sin(k * 3) * (i % 2), 26 + 46 * k, (.96, .98, 1), .75 * (1 - k)) for i in range(9)]
    snow(c, t, .5, .9, .9, (0, 1)); vignette(c, .45)
def s_911(c, t, u, d):
    n = sum(t > out.at(10) + .27 * i - .03 for i in range(3)); c.save(); outside(c, t, door=1.0, hx=700, hy=1080, hs=760, man=False); c.restore(); wash(c, (.02, .03, .14), .38); snow(c, t, .35, .8, .9, (0, 1))
    def screen(c):
        c.set_source_rgb(*rgb('F3F5FF')); c.paint(); text(c, '911'[:n], 0, -250, 210, INK) if n else None; line(c, [(-190, -200), (190, -200)], 6, rgb('9AA2C8'))
        for i, ch in enumerate('123456789'): x, y = -165 + 165 * (i % 3), -80 + 150 * (i // 3); hit = ch in '91' and n and '911'[n - 1] == ch and (t - out.at(10) - .27 * (n - 1)) < .16; c.arc(x, y, 62, 0, 2 * math.pi); fillc(c, SUN if hit else 'DCE0F5'); text(c, ch, x, y + 26, 72, INK)
        c.arc(0, 400, 72, 0, 2 * math.pi); fillc(c, '39C46D'); q = 1 if n < 3 else 1 + .10 * math.sin(t * 20); c.save(); c.translate(0, 400); c.rotate(-.8 if n < 3 else -.8 + .2 * math.sin(t * 40)); rr(c, -42 * q, -16, 84 * q, 30, 14); fillc(c, PAPER); [(rr(c, k * 34 - 14, -12, 28, 40, 9), fillc(c, PAPER)) for k in (-1, 1)]; c.restore()
    phone(c, CX, 800 + 300 * (1 - out_cubic(u / .22)), .93 * punch(u, .08), .04 + .010 * noise(t * 3), screen); two_hands(c, 1330 + 300 * (1 - out_cubic(u / .22))); vignette(c, .45)

def s_freeze(c, t, u, d):
    """Twenty minutes in the snow, with a snowman."""
    with Cam(c, 1.05 + .05 * u / d, CX, 1000):
        outside(c, t, door=.0, hx=620, hy=1040, hs=800, man=False); glow(c, 380, 1300, 420, rgb('A9C4FF'), .22); snowman(c, 760, 1520, 640, t, -1); x = 330 + 5 * math.sin(t * 57)
        sticker(c, (60, 760, 620, 1600), lambda c: hero(c, x, 1520, 580, mood='cold', look=(.9 if u > 1.1 else -.2, 0), hands=((-.02, .13), (.04, .15)), crouch=.10), w=5, a=.55); breath(c, 380, 1130, 90, t, 1.0, .8)
    snow(c, t, .8, 1.0, 1.0, (0, 1, 2)); q = clamp(1 - u / .4); vignette(c, .45)
def s_better(c, t, u, d):
    """Out here his head is clear."""
    k = ease(u / .7)
    with Cam(c, punch(u, .04) + .04 * u / d, CX, 880):
        blit(c, yard(), -110, -60); house(c, 860, 1010, 620, t, 1.0, 1.0); wash(c, (.02, .04, .16), .20); glow(c, CX, 860, 760, rgb('BFE4FF'), .45 * k)
        for i in range(6): v = (t * .7 + i / 6) % 1; y = 640 + i * 90; c.new_path(); c.move_to(lerp(-260, 1100, v), y); c.curve_to(lerp(-260, 1100, v) + 90, y - 50, lerp(-260, 1100, v) + 170, y + 40, lerp(-260, 1100, v) + 260, y - 10); c.set_source_rgba(.88, .96, 1, .75 * math.sin(math.pi * v)); c.set_line_width(15); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        bust(c, CX - 10, 920, 290, t, shiver=.35, mood='happy' if u > .25 else 'calm', hands=((-1.0, 3.4), (1.0, 3.4)), tilt=-.04, halo=True); breath(c, CX + 60, 1050, 120, t, 1.1, .7)
    snow(c, t, .8, 1.0, .9, (0, 1)); vignette(c, .4)
def s_blanket(c, t, u, d):
    """The blanket, glowing like a prize. The green is still in there."""
    k = ease(u / d)
    def ins(c):
        with View(c, SOFA_X + 60, 960, lerp(.64, .74, k), CX, 985): room(c, t, SOFA_X - 500, SOFA_X + 620, sofa=False); c.save(); [(c.save(), c.translate(SOFA_X + 185, FY - 210), c.rotate(i * math.pi / 8 + t * .25), poly(c, [(0, 0), (900, -80), (900, 80)]), fillc(c, SUN_L, .10), c.restore()) for i in range(16)]; c.restore(); glow(c, SOFA_X + 185, FY - 210, 430, SUN_L, .75); blanket(c, SOFA_X + 185, FY - 350 + 6 * math.sin(t * 4), 1.12)
        gas(c, t * 1.4, .75, box_=(220, 1000, 860, 1290), n=8, scale=.7); gas(c, t * 1.1 + 5, .55, box_=(220, 440, 860, 640), n=6, scale=.7, curl=False)
    with Cam(c, lerp(1.02, 1.34, k), CX, 920): porch(c, t, 1.0, ins); hd = lerp(1870, 1800, ease(u / .5))
    head(c, 330, hd - 60, 210, face=False, halo=False, tilt=.05); snow(c, t, .6, .9, .7, (0, 1)); vignette(c, .5)
def s_dont(c, t, u, d):
    """One foot over the sill."""
    fr = u > .30; k = .30 if fr else u
    with Cam(c, 1.0 + .08 * out_cubic(u / .2), CX, 1080, 9 * rattle(t, wait.t0 + .10, 40, 7)):
        c.set_source_rgb(*rgb('FFD98C')); c.paint(); g = cairo.LinearGradient(0, 0, W, 0); g.add_color_stop_rgb(0, *rgb('6A7FD0')); g.add_color_stop_rgb(.48, *rgb('B9CBFF')); g.add_color_stop_rgb(.52, *rgb('E8A860')); g.add_color_stop_rgb(1, *rgb('B65A4C')); c.set_source(g); c.rectangle(-60, -60, W + 120, 1300); c.fill()
        gas(c, t * 1.6, 1.2, box_=(620, 640, W + 200, 1220), n=12); c.rectangle(520, -60, 66, 1300); fill_stroke(c, CREAM, 18); bulbs(c, [(500, -40), (500, 1150)], t, 17); c.rectangle(-60, 1180, 640, 800); fill_stroke(c, rgb('DCE6FF'), 16); c.rectangle(520, 1180, 760, 800); fill_stroke(c, rgb('8A4A4C'), 16); box(c, 480, 1140, 200, 62, 14, rgb('C9A79A'), 16)
        big_leg(c, 180, 1180, 1.0, 0.0, True); big_leg(c, 470 + 150 * ease(k / .30), 1070 - 40 * math.sin(k * 8), 1.0, .22, False)
        if u > .08: q = out_back((u - .08) / .18, 2); [line(c, [(700 - 210 * q, 860 - 210 * q * s), (700 + 210 * q, 860 + 210 * q * s)], w, col) for w, col in ((120, INK), (76, rgb('F0283C'))) for s in (1, -1)]
    wash(c, (1, .2, .2), .35 * (1 - u / .16)) if u < .16 else None; vignette(c, .45)
def big_leg(c, x, y, s, rot, back):
    col = mix(EMBER, INK, .28) if back else EMBER; c.save(); c.translate(x, y); c.rotate(-rot); c.scale(s, s); line(c, [(0, -120), (-130, -1500)], 168, INK); line(c, [(0, -120), (-130, -1500)], 124, mix(rgb('3A3F70'), INK, .3 if back else 0)); c.new_path(); c.move_to(-86, -190); c.line_to(84, -190); c.curve_to(90, -110, 150, -104, 214, -84); c.curve_to(262, -66, 262, -10, 240, 0); c.line_to(-92, 0); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, col, 22); rr(c, -98, -34, 352, 36, 12); fill_stroke(c, mix(col, INK, .45), 14); rr(c, -96, -218, 192, 52, 24); fill_stroke(c, PAPER, 18); [line(c, [(20 + i * 34, -150 + i * 22), (70 + i * 34, -166 + i * 22)], 12, PAPER) for i in range(3)]; c.restore()
def s_inout(c, t, u, d):
    """The same house cut in two: bad air in there, clean air out here."""
    k = ease(u / .4); X = 520
    with Cam(c, 1.0 + .04 * u / d, CX, 900):
        c.set_source_rgb(*rgb('070A26')); c.paint(); blit(c, yard(), -110, 60); wash(c, (.6, .8, 1), .10)
        for i in range(7): v = (t * .5 + i / 7) % 1; y = 560 + i * 92; xx = lerp(X + 60, W + 200, v); c.new_path(); c.move_to(xx, y); c.curve_to(xx + 80, y - 46, xx + 150, y + 36, xx + 230, y - 8); c.set_source_rgba(.88, .96, 1, .75 * math.sin(math.pi * v)); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        c.save(); c.rectangle(-60, 380, X + 60, 860); c.clip()
        with View(c, TREE_X - 120, 900, .88, 220, 890): room(c, t, TREE_X - 560, TREE_X + 320, box_=False)
        dim(c, .10); gas(c, t * 1.5, 1.5, box_=(-80, 460, X, 1200), n=22, scale=.9); c.restore()
        c.rectangle(X - 34, 340, 68, 910); fill_stroke(c, CREAM, 18); poly(c, [(-80, 330), (X + 90, 330), (X + 90, 392), (-80, 392)]); fill_stroke(c, rgb('9C5A48'), 18); c.new_path(); c.move_to(-80, 326); c.line_to(X + 110, 326); c.curve_to(X + 130, 270, X + 60, 250, X, 262); c.curve_to(X - 200, 236, X - 380, 262, -80, 246); c.close_path(); fill_stroke(c, rgb('EEF2FF'), 15); bulbs(c, swag(-60, X + 90, 410, 3, 26), t, 13)
        sticker(c, (X + 40, 700, W + 60, 1330), lambda c: hero(c, 830, 1262, 470, mood='happy' if u > .5 else 'calm', look=(-.6, 0), hands=((-.19, .10), (.19, .12))), w=5, a=.6)
        for i, (x, col, lab, kk) in enumerate(((250, rgb('F0283C'), 'IN', t - wait.t0 - .82), (830, rgb('39C46D'), 'OUT', t - wait.at(6) + .06))):
            if kk > 0:
                with Cam(c, max(.02, out_back(kk / .26, 2)), x, 610, rot=(-.06, .05)[i]): rr(c, x - 130, 545, 260, 128, 40); fill_stroke(c, col, 15); text(c, lab, x, 646, 100, PAPER)
    snow(c, t, .4, .8, .5, (0,)); vignette(c, .4)
def s_nobody(c, t, u, d):
    """The front door, wrapped up like a present that nobody may open yet."""
    k = t - wait.at(9)
    with Cam(c, punch(u, .04) + .05 * u / d, CX, 900):
        porch(c, t, 0.0, ribbon=clamp((u + .02) / .42)); q = out_back(k / .24, 1.8)
        if k > 0: tag(c, 706, 800, 380 * max(.05, q), -.16 + .04 * math.sin(t * 5), 1.0, lambda c, s, w, h: [text(c, a, 0, h * (.50 + .22 * i), s * .20, rgb('C22B3C')) for i, a in enumerate(('NOT', 'YET'))])
    snow(c, t, .5, .9, .8, (0, 1)); vignette(c, .45)
def s_engine(c, t, u, d):
    """The fire engine, with a wreath on."""
    k = out_cubic(u / d * 1.1); z = lerp(.34, .96, k); b = math.sin(t * 15) > 0
    with Cam(c, 1.0, CX, 900, 5 * noise(t * 16) * k, 6 * noise(t * 15, 2) * k):
        c.set_source_rgb(*rgb('070A26')); c.paint(); blit(c, yard(), -110, 60); [house(c, x, 1190, s_, t + i, 1.0, .8, dark=.42, tree=False) for i, (x, s_) in enumerate(((70, 380), (1020, 420)))]; wash(c, rgb('FF3B3B') if b else rgb('4D7BFF'), .10 + .06 * k); engine_front(c, CX, lerp(1230, 1310, k), 900 * z, t, .75)
        for i in range(16): sd = 1 if i % 2 else -1; v = (t * 1.9 + i / 16) % 1; puff(c, CX + sd * (430 * z + 330 * v), 1300 - 180 * v * (1 - v) * 4 * .5, (26 + 60 * v) * z, (.96, .98, 1), .7 * (1 - v))
    snow(c, t, .5, 1.0, .9, (0, 1)); vignette(c, .45)

def crew_bg(c, t):
    blit(c, yard(), -110, 0); house(c, 240, 1080, 640, t, 1.0, 1.0); c.save(); engine_front(c, 960, 1180, 520, t, .30); c.restore(); wash(c, (.02, .03, .14), .32); b = math.sin(t * 15) > 0; glow(c, 960, 640, 620, rgb('FF3B3B') if b else rgb('FFE9D0'), .28)
def hold(c, x, y, r, t, z=1.0):
    """Her arm, with the alarm in the glove."""
    a, e, h = (x + r * 1.06, y + r * 1.95), (x + r * 1.72 * z, y + r * 3.1), (x + r * 1.44 * z, y + r * (1.34 + .02 * math.sin(t * 3))); arm3(c, a, e, h, r, COAT, rgb('C98A3C')); co_alarm(c, h[0], h[1] - r * .62, r * .60, t, .10, .10); c.save(); c.translate(h[0], h[1] - r * .02); c.arc(r * .10, 0, r * .17, 0, 2 * math.pi); fill_stroke(c, rgb('C98A3C'), r * .09); c.restore()
def s_capt(c, t, u, d):
    with Cam(c, 1.0 + .05 * u / d, CX, 880):
        crew_bg(c, t); captain(c, CX - 40, 830, 225, t, talk_amt(capt, t), 1 if .9 < u < 1.0 else 0, (.1, 0), 'calm'); hold(c, CX - 40, 830, 225, t)
    snow(c, t, .4, .8, .9, (0, 1)); vignette(c, .45)
def s_where(c, t, u, d):
    with Cam(c, punch(u, .05) + .06 * u / d, CX, 800):
        crew_bg(c, t); captain(c, CX - 70, 830, 300, t, talk_amt(capt, t), 0, (.1, .1), 'ask', tilt=.05); hold(c, CX - 70, 830, 300, t, .84)
    snow(c, t, .4, .8, .9, (0, 1)); vignette(c, .5)
def s_didnt(c, t, u, d):
    """He has no idea."""
    k = ease(u / d); bl = 1 if .62 < u < .72 else 0
    with Cam(c, 1.0 + .16 * k, CX, 880):
        blit(c, yard(), -110, -60); house(c, 860, 1010, 620, t, 1.0, 1.0); wash(c, (.02, .03, .14), .40); bust(c, CX, 910, 320, t, shiver=.12, mood='shock' if u > .20 else 'calm', blink=bl, look=(0, 0), hands=((-1.0, 3.4), (1.0, 3.4)), halo=True)
    snow(c, t, .10, .35, .9, (0, 1)); vignette(c, .55)

def rays(c, x, y, t, a, n=16, col=SUN_L, r1=1900):
    for i in range(n): q = i * 2 * math.pi / n + t * .05; poly(c, [(x, y), (x + r1 * math.cos(q), y + r1 * math.sin(q)), (x + r1 * math.cos(q + .17), y + r1 * math.sin(q + .17))]); fillc(c, col, a)
def s_rise(c, t, u, d):
    k = out_cubic(u / d * 1.1); sy = lerp(1130, 760, k); q = ease((u + .1) / .5)
    with Cam(c, 1.0 + .06 * k, CX, 950):
        blit(c, yard('dawn'), -110, 0); c.save(); c.rectangle(-60, -60, W + 120, 1170); c.clip(); glow(c, 800, sy, 900, SUN, .85 * k); rays(c, 800, sy, t, .13 * k); c.arc(800, sy, 120, 0, 2 * math.pi); fillc(c, 'FFF3CC', q); c.restore(); blit(c, dawn_front(), -110, 0); house(c, 430, 1230, 800, t, 1.0, .25, dark=.06); snowman(c, 960, 1330, 330, t, -1); crew(c, 400, 1720, 330, facing=1, look=(.4, -.8)); hero(c, 610, 1730, 330, mood='tired', look=(.2, -.8))
    vignette(c, .28)
def dawn_front():
    if 'df' in _room: return _room['df']
    s, c = surface(1300, H, True); g = cairo.LinearGradient(0, 1090, 0, H); g.add_color_stop_rgb(0, *rgb('FFE3D2')); g.add_color_stop_rgb(1, *rgb('C79ACB')); c.move_to(-10, H + 10); [c.line_to(x, 1112 + 10 * math.sin(x / 150)) for x in range(-10, 1331, 20)]; c.line_to(1320, H + 10); c.close_path(); c.set_source(g); c.fill(); [pine(c, 20 + i * 130, 1130, 210 + 60 * (i % 3), mix(rgb('7A4C94'), rgb('FF9660'), .25), i) for i in range(11)]; _room['df'] = s; return s

def roof_scene(c, t, sky=True):
    """On the roof at sunrise: snow slope, chimney."""
    if sky: vgrad(c, [(0, '4A3A8E'), (.34, 'C8568C'), (.62, 'FF9A62'), (1, 'FFE0A0')], 0, 1300); glow(c, 230, 760, 900, SUN_L, .75); rays(c, 230, 760, t, .12); c.arc(230, 760, 112, 0, 2 * math.pi); fillc(c, 'FFF3CC')
    c.new_path(); c.move_to(-60, 1330); c.curve_to(300, 1190, 760, 1130, W + 80, 1120); c.line_to(W + 80, H + 60); c.line_to(-60, H + 60); c.close_path(); g = cairo.LinearGradient(0, 1130, 0, H); g.add_color_stop_rgb(0, *rgb('FFF3EC')); g.add_color_stop_rgb(1, *rgb('C6A4DA')); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(18); c.stroke()
def stack(c, x, y, s, squeeze=0.0):
    """Top of the chimney. x,y: where it leaves the roof; s: scale."""
    c.save(); c.translate(x, y); c.scale(s * (1 + .10 * squeeze), s * (1 - .08 * squeeze)); bricks(c, -150, -470, 300, 640, 58, BRICK, BRICK_D, 5); c.rectangle(-150, -470, 300, 640); c.set_source_rgb(*INK); c.set_line_width(18); c.stroke(); box(c, -186, -532, 372, 84, 14, rgb('D9B8A8'), 18); c.restore()
def drift(c, x, y, w):
    c.new_path(); c.move_to(x - w, y + 70); c.curve_to(x - w * .7, y - 26, x - w * .4, y - 40, x, y - 22); c.curve_to(x + w * .4, y - 46, x + w * .8, y - 34, x + w, y + 40); c.line_to(x + w, y + 260); c.line_to(x - w, y + 260); c.close_path(); c.save(); c.clip_preserve(); g = cairo.LinearGradient(0, y - 40, 0, y + 260); g.add_color_stop_rgb(0, *rgb('FFF6F0')); g.add_color_stop_rgb(.6, *rgb('F2D9E4')); g.add_color_stop_rgba(1, *rgb('F2D9E4'), 0); c.set_source(g); c.paint(); c.restore(); c.new_path(); c.move_to(x - w * .74, y - 10); c.curve_to(x - w * .5, y - 40, x - w * .3, y - 34, x, y - 22); c.curve_to(x + w * .4, y - 46, x + w * .6, y - 40, x + w * .74, y - 22); c.set_source_rgb(*INK); c.set_line_width(15); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
POP = boot.at(14) - .26
def soot(c, x, y, k, fly):
    """Black cloud out of the chimney, one flat cartoon shape that thins out."""
    e = out_cubic(k * 1.6); B = [(x + math.cos(a) * (120 + 210 * e), y + math.sin(a) * (90 + 170 * e), 74 + 60 * e + 22 * math.sin(i * 2.3)) for i, a in enumerate([j * .57 for j in range(11)])] + [(x, y, 150 + 130 * e)]; c.push_group(); [puff(c, *b[:2], b[2] + 11, INK, 1) for b in B]; [puff(c, *b, rgb('3A3348'), 1) for b in B]; [puff(c, b[0] - 16, b[1] - 20, b[2] * .55, rgb('524A64'), 1) for b in B[:-1]]; g = c.pop_group(); c.set_source(g); c.paint_with_alpha(max(0, 1 - fly) ** .7 * .95)
def s_pull(c, t, u, d):
    """Tug of war with a chimney."""
    k = t - POP; w = max(0, math.sin((t - boot.at(6)) * 7.5)) if t > boot.at(6) and k < 0 else 0; fly = clamp(k / .9) if k > 0 else 0; ln = -.38 - .20 * w if k < 0 else -.38 - 1.0 * ease(fly * 1.8)
    with Cam(c, 1.0 + .10 * ease(u / d) + .05 * (k > 0) * math.exp(-max(0, k) * 5), 600, 950, 12 * rattle(t, POP, 45, 6), 14 * rattle(t, POP, 38, 6)):
        roof_scene(c, t); bulbs(c, [(-60, 1392), (300, 1254), (760, 1192), (W + 80, 1182)], t, 16, .7)
        top = (760, 1140 - 532 * .92)
        if k < 0:       # the cuff shows, stretched by the rope
            up = 40 + 46 * w; c.save(); c.rectangle(400, 0, 700, top[1] + 6); c.clip(); oval(c, top[0], top[1] + 6, 118, up); fill_stroke(c, rgb('E6E2EC'), 16); [(oval(c, top[0] + dx, top[1] - dy, 13, 9), fillc(c, rgb('5A5264'), .6)) for dx, dy in ((-50, 12), (20, 24), (60, 8))]; c.restore()
        stack(c, 760, 1140, .92, w * .5 if k < 0 else 0); drift(c, 760, 1200, 250); hx = 330 - 26 * w - 40 * fly
        C = crew(c, hx, 1262 + 20 * fly, 430, feet=((-.02, 0), (.24, -.03)) if k < 0 else ((.10, -.10 * fly), (.28, -.16 * fly)), hands=((.22, .08), (.29, .12)) if k < 0 else ((.10, -.10), (.22, -.14)), lean=ln, facing=1, look=(.6, -.2), mood='strain' if k < 0 else 'calm', label=''); h = (C['shoulder'][0] + .29 * 430, C['shoulder'][1] + .12 * 430)
        if k < 0: line(c, [(h[0] - 60, h[1] + 14), h, (top[0] - 60, top[1] - 8)], 20, INK); line(c, [(h[0] - 60, h[1] + 14), h, (top[0] - 60, top[1] - 8)], 9, rgb('E8C98A'))
        else:
            bx, by = lerp(760, 610, fly), top[1] - 760 * fly + 420 * fly * fly - 40; soot(c, 760, top[1] - 60, k, fly); big_boot(c, bx - 60, by + 120, 330, 5.4 * fly); [line(c, [(760 + math.cos(a) * 210, top[1] - 80 + math.sin(a) * 170), (760 + math.cos(a) * 330, top[1] - 80 + math.sin(a) * 270)], 17, PAPER, max(0, 1 - k * 2.6)) for a in (-2.6, -2.05, -1.57, -1.05, -.5)]
        [puff(c, 640 + 34 * i, 1150 - 30 * w * (i % 3), 20, (1, .97, .95), .5 * w) for i in range(8)]
    vignette(c, .28)
def s_boot(c, t, u, d):
    """As tall as he is."""
    land_ = u - .10; q = out_back(land_ / .28, 1.4); r = rattle(t, STARTS[SHOT_I['s_boot']] + .30, 34, 7)
    with Cam(c, 1.02 + .05 * u / d, CX, 1000, 0, 12 * r):
        blit(c, yard('dawn'), -110, 0); glow(c, CX, 860, 900, SUN_L, .55); rays(c, CX, 860, t, .15); blit(c, dawn_front(), -110, 60); house(c, 170, 1170, 520, t, 1.0, .2, dark=.08); bulbs(c, swag(-20, W + 20, 330, 3, 50), t, 15, .9)
        c.save(); c.translate(610, 1412); c.scale(1, .16); glow(c, 0, 0, 380, (.25, .10, .25), .6); c.restore(); big_boot(c, 560, lerp(200, 1420, min(1.0, q)), 720, .03 * r); hero(c, 250, 1420, 620, mood='shock', look=(.9, -.2), hands=((-.16, .18), (.20, .02))); puffs(c, 620, 1420, u - .30)
    vignette(c, .28)
def puffs(c, x, y, k): [puff(c, x + (i - 5) * 92 * (1 + k), y - 34 * math.sin(i) - 40 * k, 40 + 70 * k, (1, .97, .96), .8 * (1 - k / .7)) for i in range(11)] if 0 < k < .7 else None

def s_wedged(c, t, u, d):
    """Midnight, with the wall taken off: the boot jams the chimney and the gas has nowhere to go."""
    f = ease(ramp(u, .02, .34)); r = rattle(t, STARTS[SHOT_I['s_wedged']] + .34, 34, 6); g_ = ramp(u, .45, 1.8); X, HW = 690, 92
    with Cam(c, 1.02 + .05 * u / d, CX, 900, 7 * r, 8 * r):
        c.set_source_rgb(*rgb('070A26')); c.paint(); blit(c, yard(), -110, 170); moon(c, 170, 420, 54); c.save(); c.translate(0, 40)
        c.new_path(); c.move_to(90, 1250); c.line_to(90, 770); c.line_to(490, 520); c.line_to(990, 830); c.line_to(990, 1250); c.close_path(); fill_stroke(c, mix(WALL_, INK, .10), 26); c.save(); c.rectangle(104, 700, 872, 536); c.clip(); [c.rectangle(i, 700, 30, 540) or fillc(c, (1, 1, 1), .03) for i in range(100, 990, 60)]; c.restore()
        c.rectangle(104, 1190, 872, 60); fillc(c, '7A4650'); line(c, [(104, 1190), (976, 1190)], 11, INK)
        # chimney: two brick walls with a black shaft between them
        c.rectangle(X - HW, 430, 2 * HW, 620); fillc(c, '0B0914')
        for sd in (-1, 1): bricks(c, X + (HW if sd > 0 else -HW - 60), 430, 60, 790, 40, BRICK, BRICK_D, 4 + sd); c.rectangle(X + (HW if sd > 0 else -HW - 60), 430, 60, 790); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke()
        c.new_path(); c.move_to(X - HW, 1190); c.line_to(X - HW, 1040); c.line_to(X + HW, 1040); c.line_to(X + HW, 1190); c.close_path(); fillc(c, '1A0C18'); embers(c, X, 1182, t, 1.0, .40)
        for sd in (-1, 1): line(c, [((90 - 40) if sd < 0 else 990 + 40, 800 if sd < 0 else 860), (490, 505)], 62, INK); line(c, [((90 - 40) if sd < 0 else 990 + 40, 800 if sd < 0 else 860), (490, 505)], 36, rgb('EEF2FF'))
        c.rectangle(X - HW, 440, 2 * HW, 330); fillc(c, '0B0914'); [(bricks(c, X + (HW if sd > 0 else -HW - 60), 430, 60, 330, 40, BRICK, BRICK_D, 4 + sd), c.rectangle(X + (HW if sd > 0 else -HW - 60), 430, 60, 330), c.set_source_rgb(*INK), c.set_line_width(12), c.stroke()) for sd in (-1, 1)]; box(c, X - HW - 82, 400, 92, 44, 8, rgb('C9A79A'), 12); box(c, X + HW - 10, 400, 92, 44, 8, rgb('C9A79A'), 12)
        c.save(); c.rectangle(X - HW, 0, 2 * HW, 1040); c.clip(); big_boot(c, X - 42, lerp(260, 690, f), 212, .02, .3); c.restore()
        [glow(c, X + 40 * math.sin(i * 2.4 + t * 2), 1080 - 330 * ((t * .7 + i / 7) % 1), 110, GAS, .75 * g_) for i in range(7)] if g_ > 0 else None
        blanket_man(c, 330, 1190, t); xtree(c, 896, 1200, 300, 1.0, t); gas(c, t * 1.6, 1.5 * g_, box_=(120, 1000, 940, 1190), n=16, scale=.62); bulbs(c, swag(110, X - 136, 800, 3, 26), t, 9); c.restore()
        if u > .36:
            q = out_back((u - .36) / .24, 2); [line(c, [(X + sd * 190 + math.cos(a) * 0, 640), (X + sd * (190 + 70 * q), 640 + 34 * b)], 14, SUN, max(0, 1 - (u - .36) * 1.6)) for sd in (-1, 1) for b in (-1, 0, 1) for a in (0,)]
    snow(c, t, .25, .7, .8, (0, 1)); vignette(c, .5)
def blanket_man(c, x, y, t):
    """Small couch with him asleep on it."""
    col = rgb('4E6FB4'); box(c, x - 190, y - 190, 380, 150, 40, rgb('3C5796'), 11); head(c, x + 10, y - 176, 58, mood='tired', blink=1, tilt=.22, halo=True); box(c, x - 176, y - 104, 352, 72, 20, col, 10); blanket(c, x + 6, y - 126, .52); box(c, x - 214, y - 134, 58, 120, 26, col, 11); box(c, x + 156, y - 134, 58, 120, 26, col, 11); z_z(c, x + 60, y - 250, t, .55)
def s_tracks(c, t, u, d):
    """Three o'clock again, close to the roof this time: two long grooves press themselves into the snow."""
    T = three.at(2) + .04; k = max(0, t - T); r = rattle(t, T, 30, 5); q = out_cubic(k / .20); hoof = clamp((k - .02) / .5)
    with Cam(c, 1.02 + .07 * u / d, CX, 860, 12 * r * math.sin(t * 50), 18 * r):
        vgrad(c, [(0, '070A26'), (.6, '1D2A6E'), (1, '3B4AA2')], 0, 900); [(c.arc((i * 197) % 1080, 120 + (i * 89) % 420, 2 + i % 3, 0, 2 * math.pi), fillc(c, (1, 1, 1), .7)) for i in range(40)]; moon(c, 850, 440, 70)
        P = [(-60, 1500), (330, 640), (1000, 640), (1240, 1500)]; poly(c, [(-200, 1640), (300, 620), (960, 620), (1330, 1640)]); g = cairo.LinearGradient(0, 620, 0, 1640); g.add_color_stop_rgb(0, *rgb('F4F7FF')); g.add_color_stop_rgb(1, *rgb('9FB2EE')); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(20); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
        stack(c, 800, 720, .62); bulbs(c, [(-190, 1660), (1330, 1660)], t, 20)
        if k > 0:
            for x0, x1 in ((330, 130), (560, 545)): a, b = (lerp(x0 + 60, x1, .06), 660), (lerp(x0 + 60, x1, .06 + .90 * q), 660 + 610 * q); line(c, [a, b], 44, rgb('8296DC')); line(c, [(a[0] + 7, a[1]), (b[0] + 9, b[1])], 20, rgb('5C70C0'))
            for i in range(8):
                v = i / 8
                if hoof > v:
                    for sd in (0, 1): x = lerp(420, 300, v) + sd * lerp(56, 92, v); y = lerp(700, 1240, v) + 16 * sd; s_ = lerp(13, 27, v); [(oval(c, x + m * s_ * .62, y, s_ * .50, s_ * .80, m * .25), fillc(c, rgb('5C70C0'))) for m in (-1, 1)]
        burst(c, 430, 900, k * 1.0, 30, 6, .9)
    snow(c, t, .25, .7, .9, (0, 1)); vignette(c, .45)

def gold_bg(c, t):
    vgrad(c, [(0, 'B8518E'), (.45, 'FF9A62'), (1, 'FFE0A0')]); glow(c, CX, 860, 1000, SUN_L, .8); rays(c, CX, 860, t, .18); c.save(); c.translate(0, 0); house(c, 850, 1230, 640, t, 1.0, .3, dark=.05); c.restore(); snowman(c, 160, 1290, 330, t, 1); wash(c, (1, .75, .55), .20)
def s_turn(c, t, u, d):
    """The other side of the tag."""
    a, b = turn.at(1) - .04, turn.at(4) + .16; f = 1 - 2 * ease(ramp(t, a, b)); k = ease(ramp(t, end.t0 - .1, TOTAL)); lines = (('Sorry', end.at(0)), ('about the', end.at(1)), ('chimney!', end.at(3)))
    with Cam(c, 1.0 + .13 * k, CX, 880):
        gold_bg(c, t); sw = .03 * math.sin(t * 2.6) - .03
        def front(c, s, w, h): text(c, 'TO:', -w * .34, h * .42, s * .13, rgb('8A5A36'), 'Patrick Hand', align='l'); line(c, [(-w * .08, h * .425), (w * .34, h * .425)], s * .014, rgb('8A5A36')); text(c, 'FROM:', -w * .34, h * .66, s * .13, rgb('8A5A36'), 'Patrick Hand', align='l'); line(c, [(w * .08, h * .665), (w * .34, h * .665)], s * .014, rgb('8A5A36'))
        def back(c, s, w, h):
            for i, (q, t0) in enumerate(lines):
                v = clamp((t - t0 + .04) / (.30 if i != 1 else .36))
                if v > 0: yy = h * (.40 + .180 * i); ww = 1.1 * w; c.save(); c.rectangle(-ww / 2, yy - s * .19, ww * v, s * .26); c.clip(); text(c, q, 0, yy, s * .142, rgb('2A1E3C'), 'Patrick Hand', bold=True); c.restore()
            [(oval(c, w * .27 + dx * s, h * .87 + dy * s, r_ * s, r_ * s * 1.2, .3), fillc(c, rgb('3A3444'), a_)) for dx, dy, r_, a_ in ((0, 0, .055, .55), (-.055, -.05, .022, .5))]
        c.save(); c.translate(24, 30); c.push_group(); tag(c, CX, 330, 840, sw, f, None, None, False); g = c.pop_group(); c.set_source_rgba(.25, .06, .15, .30); c.mask(g); c.restore(); tag(c, CX, 330, 840, sw, f, front, back); mitt(c, 830, 1400, .80, -.34); mitt(c, 250, 1430, .80, -.34, -1)
    vignette(c, .28)
    if t > TOTAL - .07: c.set_source_rgb(.02, .02, .08); c.paint()

SHOTS = [(0, s_roof), (hook.at(4) - .06, s_ceiling), (hook.at(10) - .06, s_chimney), (wake.t0 - .06, s_asleep), (wake.at(6) - .06, s_pound), (wake.at(10) - .06, s_beep), (title.t0 - .06, s_title), (gift_.t0 - .06, s_tag), (gift_.at(8) - .04, s_rip), (alarm.t0 - .05, s_alarm), (alarm.at(5) - .06, s_own), (q1.t0 - .06, s_choice), (a1.at(1) - .06, s_gas),
         (a1.at(8) - .04, s_ko), (a1.at(15) - .05, s_getout), (out.t0 - .06, s_run), (out.at(6) - .06, s_burst), (out.at(8) - .06, s_911), (cold.t0 - .10, s_freeze), (cold.at(3) - .06, s_better), (cold.at(7) - .06, s_blanket), (wait.t0 - .08, s_dont), (wait.at(1) - .06, s_inout), (wait.at(8) - .06, s_nobody), (wait.at(12) - .06, s_engine),
         (capt.t0 - .08, s_capt), (capt.at(8) - .08, s_where), (didnt.t0 - .08, s_didnt), (boot.t0 - .06, s_rise), (boot.at(2) - .06, s_pull), (boot.at(14) + .30, s_boot), (since.t0 - .12, s_wedged), (three.t0 - .08, s_tracks), (turn.t0 - .16, s_turn)]
STARTS = [a for a, _ in SHOTS] + [TOTAL]; SHOT_I = {f.__name__: i for i, (_, f) in enumerate(SHOTS)}

def draw(c, t):
    c.set_source_rgb(*rgb('070A26')); c.paint(); SUNNY[0] = ease(ramp(t, boot.t0 + .3, boot.t0 + 1.4)) if not since.t0 - .12 <= t < turn.t0 - .16 else 0.0      # gold at sunrise, not in the look back
    i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i])
    if f is not s_title and t < TOTAL - .07: night_clock(c, minute(t), M0, M1, 1.0, math.exp(-((t - boot.t0 - .2) * 2.2) ** 2) * 1.4 + math.exp(-((t - three.t0 - .2) * 3) ** 2))
    if t < TOTAL - .07: draw_caption(c, CH, t, hide=('title', 'end') + (('a1',) if hide_neither(t) else ()))
    if boot.t0 - .06 <= t < boot.t0 + .10: wash(c, (1, .97, .86), .70 * (1 - (t - boot.t0 + .06) / .16))
    if since.t0 - .30 <= t < since.t0 + .10 or three.t0 - .10 <= t < three.t0 + .08: R = random.Random(int(t * 30)); [(c.rectangle(0, R.uniform(0, H), W, R.uniform(4, 26)), fillc(c, (1, 1, 1), R.uniform(.05, .22))) for _ in range(9)]

if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2))
    m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet':
        P = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P * 10:P * 10 + 10], f'out/_s{P}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
