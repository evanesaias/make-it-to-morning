"""Long 4, first part: the opening, night one (the list) and night two (the can opener)."""
from L4_base import *

# ---------------- who stands where ----------------
def people100():
    """All hundred, always in the same order: the Millers, the bowling team, the twins, Mrs. Pike, Gary, the band, and 67 more."""
    return [FAM[k] for k in ('dad', 'mom', 'ben', 'lily', 'tim', 'bowl0', 'bowl1', 'bowl2', 'bowl3', 'bowl4', 'twin1', 'twin2', 'pike', 'gary')] + BAND + [townie(i) for i in range(67)]
ALL = people100()
def horde(seed=4, n=100, x0=-420, x1=2700, gap=(770, 1200), rows=((40, 250), (96, 285), (160, 320), (236, 360))):
    """Places all around his house, with the way to the window left free. (number, x, y, size), far ones first."""
    R = random.Random(seed); out = []; per = [int(n * q) for q in (.22, .26, .26)]; per.append(n - sum(per)); i = 0
    for (dy, s), m in zip(rows, per):
        g0, g1 = gap if dy < 200 else (gap[0] + 60, gap[1] - 60); free = g1 - g0; w = (x1 - x0 - free) / m
        for j in range(m): x = x0 + (j + .5) * w + R.uniform(-.25, .25) * w; x = x + free if x > g0 else x; out.append((i, x, YG + dy + R.uniform(-10, 10), s * R.uniform(.96, 1.04))); i += 1
    ids = list(range(100)); R.shuffle(ids); return sorted([(ids[k], x, y, s) for k, x, y, s in out], key=lambda q: q[2])
HORDE = horde()
def crowd4(c, t, P=HORDE, target=1000, z=1.0, reach=.35, sway=True, **k):
    for i, x, y, s in P: d = 1 if x < target else -1; zed(c, x, y, s, ALL[i], t + i, z, look=(d * 1.0, -.2), arms='reach' if (i * 7 % 10) / 10 < reach else 'hang', face=d, seed=i, **k)

# ---------------- opening ----------------
def hethere(c, t, look=(-1.0, .1)):
    """Gary, behind the hedge, from the very first picture on. Nobody mentions him before night two, and what he is waiting for comes out at the very end, so whoever goes back finds him in every wide shot."""
    zed(c, 1610, YG + 46, 372, FAM['gary'], t, 1, look=look, seed=2, hands=((-.13, .20), (.13, .20)))
def peek(t, mood='scared', look=(0, .2), k=1.0):
    """For hishouse(him=...): his face in the window, one unit is the height of the window."""
    def f(c): head(c, 0, .16, .30, mood=mood, look=look, halo=False, lw=.036); [(c.new_path(), c.arc(q * .42, .44, .085, 0, 2 * math.pi), fill_stroke(c, EMBER, .030)) for q in (-1, 1)]
    return f
def s_hundred(c, t, u, d):
    """The first picture is the cover: his face in the window, very small house, very many neighbours. The camera backs off until all hundred are in it."""
    k = ease((u - .15) / 2.3); z = lerp(1.95, .64, k); x = lerp(968, 1100, k); y = lerp(690, 590, k)
    yard(c, t, 'one', x, y, z, lit=1, him=peek(t, look=(.8 * math.sin(u * 1.6), .1)), garyin=lambda c: hethere(c, t), front=lambda c: crowd4(c, t, [q for q in HORDE if abs(q[1] - x) < 1100 / z + 120 and q[0] != 13]), fog=.5, fogc='B8A8E0', leaves=8); vignette(c, .5)
def mitts(c, P, r=120, col=EMBER):
    """His hands at the edge of a paper: [(x, y, side)], side -1 comes from the left."""
    for x, y, k in P: line(c, [(x + k * r * 3.2, y + r * 2.2), (x, y)], r * .98, INK); line(c, [(x + k * r * 3.2, y + r * 2.2), (x, y)], r * .70, TEAL); c.save(); c.translate(x, y); c.rotate(k * .6); rr(c, -r * .42, r * .20, r * .84, r * .30, r * .1); fill_stroke(c, PAPER, r * .09); c.restore(); c.new_path(); c.arc(x, y, r * .46, 0, 2 * math.pi); fill_stroke(c, col, r * .10); c.new_path(); c.arc(x - k * r * .42, y - r * .10, r * .20, 0, 2 * math.pi); fill_stroke(c, col, r * .10)
def room4(c, t, tod='one', shapes=True, x=960, warm_=.8):
    """Behind close pictures: his living room by the light of a lamp, with the window and what stands outside."""
    grad(c, 0, 0, 0, H, ((0, '4A3560'), (1, '2A2048'))); c.paint(); [(c.rectangle(i * 160, 0, 80, H), fillc(c, (1, 1, 1), .025)) for i in range(12)]
    wx, wy, ww, wh = x - 560, 110, 1120, 520; c.rectangle(wx, wy, ww, wh); grad(c, 0, wy, 0, wy + wh, ((0, OC[tod]['sky'][1]), (1, OC[tod]['sky'][3]))); c.fill(); c.save(); c.rectangle(wx, wy, ww, wh); c.clip()
    if shapes:
        with light_(tod, .10, .0): [zed(c, wx + 90 + i * 190, wy + wh + 190 + 30 * (i % 2), 560, ALL[(3, 20, 45, 7, 61, 50)[i]], t + i, 1, seed=i, arms='hang') for i in range(6)]
    c.restore(); c.rectangle(wx, wy, ww, wh); c.set_source_rgb(*INK); c.set_line_width(34); c.stroke_preserve(); c.set_source_rgb(*rgb('B8A8C8')); c.set_line_width(17); c.stroke(); line(c, [(x, wy), (x, wy + wh)], 17, INK); line(c, [(x, wy), (x, wy + wh)], 8, rgb('B8A8C8')); [(c.new_path(), c.move_to(x + k * 640, 40), c.line_to(x + k * 400, 40), c.curve_to(x + k * 420, 300, x + k * 520, 500, x + k * 540, 760), c.line_to(x + k * 640, 760), c.close_path(), fill_stroke(c, rgb('2A8A80'), 13)) for k in (-1, 1)]
    glow(c, x, 900, 1000, rgb('FFB85A'), .34 * warm_)
def s_rules0(c, t, u, d):
    room4(c, t); k = out_back(u / .35, 1.3); y = lerp(1300, 610, k); rules4(c, 960, y - 128 + 6 * math.sin(t * 2), 650, -.02 + .01 * math.sin(t * 1.7), 0); mitts(c, [(640, y + 60, -1), (1282, y + 80, 1)]); vignette(c, .45)
def monitor4(c, x, y, w, screen):
    """An older computer screen. screen(c): 1000 x 620."""
    h = w * .64; [None]; rr(c, x - w * .16, y + h * .52, w * .32, h * .22, 8); fill_stroke(c, rgb('8A90A8'), 12); rr(c, x - w * .30, y + h * .70, w * .60, h * .09, 12); fill_stroke(c, rgb('A8AEC4'), 12); rr(c, x - w * .55, y - h * .57, w * 1.10, h * 1.16, 26); fill_stroke(c, rgb('C8CCDC'), 14); c.save(); c.translate(x - w / 2, y - h / 2 + h * .01); c.scale(w / 1000, w / 1000); rr(c, 0, 0, 1000, 620, 10); c.save(); c.clip(); screen(c); c.restore(); rr(c, 0, 0, 1000, 620, 10); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke(); c.restore()
def s_crash(c, t, u, d):
    """What the CDC wrote down about that day: from under 80 readers an hour to more than 30,000. "Blog servers crash." """
    t1 = A('h2', 6) - (t - u); t2 = A('h2', 13) - (t - u); q = clamp((u - t1) / max(.1, t2 - t1)); n = int(80 * (30000 / 80) ** ease(q)) if u > t1 else 80; dead = u > t2 + .10; sh = 7 * math.sin(u * 60) * (q ** 3) * (not dead)
    c.set_source_rgb(*rgb('E8D2A8')); c.paint(); [(c.rectangle(i * 160, 0, 80, H), fillc(c, (1, 1, 1), .25)) for i in range(12)]; c.rectangle(0, 850, W, 300); fill_stroke(c, rgb('A8704A'), 12)
    def screen(c):
        c.rectangle(0, 0, 1000, 620)
        if dead: fillc(c, '1E2F8A'); text(c, ':(', 130, 250, 190, PAPER, align='l'); text(c, 'SERVER CRASHED', 130, 400, 88, PAPER, align='l'); text(c, 'too many people like zombies', 134, 476, 42, rgb('B8C4FF'), align='l'); return
        fillc(c, 'FFFDF6'); c.rectangle(0, 0, 1000, 120); fillc(c, '1E5AA8'); text(c, 'CDC', 40, 86, 80, PAPER, align='l'); text(c, 'MAY 2011', 960, 80, 46, rgb('CFE0FF'), align='r'); text(c, 'ZOMBIE APOCALYPSE', 500, 226, 88, INK); text(c, 'How to get ready', 500, 290, 48, rgb('5A6A8A')); rr(c, 120, 340, 760, 210, 20); fillc(c, 'FFE9A8'); text(c, 'READERS PER HOUR', 500, 398, 44, rgb('7A5A2A')); text(c, f'{n:,}', 500, 520, 128, rgb('C93A46') if n > 9000 else INK)
    with Cam(c, 1 + .05 * u / d + .03 * q, 960, 520): monitor4(c, 960 + sh, 480, 1080, screen)
    if dead: v = u - t2 - .1; [puff(c, 700 + 130 * i + 40 * math.sin(i * 3), 170 - 130 * ((v * .8 + i * .23) % 1), 40 + 50 * ((v * .8 + i * .23) % 1), rgb('5A5A6A'), .5 * (1 - ((v * .8 + i * .23) % 1))) for i in range(5)]
    fact_tag(c, t, S0('h2') + .5, S1('h2') + .4, 'CDC, 2011', y=880); vignette(c, .3)
def s_every(c, t, u, d):
    """He does what the paper says. Every single line of it."""
    room4(c, t, shapes=False); y = 880; c.rectangle(-50, y - 10, W + 100, 300); fill_stroke(c, rgb('8A5A4A'), 14)
    for i, f in enumerate((lambda x: jug4(c, x, y, 330), lambda x: [can4(c, x - 75 + 150 * j, y, 150) for j in (0, 1)] + [can4(c, x, y - 142, 150)], lambda x: radio4(c, x, y, 270, t), lambda x: soap4(c, x, y, 210, t))):
        a = .10 + i * .34; k = pop(u, a, .2, 2)
        if k > .02: x = (230, 520, 1420, 1730)[i]; c.save(); c.translate(x, y); c.scale(k, k); c.translate(-x, -y); f(x); c.restore(); tick(c, x + 80, y - 390, 110, pop(u, a + .16, .2, 2))
    bust(c, 970, 470, 190, t, hands=((-1.0, 1.9), (1.0, 1.9)), mood='smug', look=(.2, 0)); vignette(c, .4)
def biteburst(c, x, y, r, s, k, col='E8354A'):
    if k <= .02: return
    P = [(x + math.cos(a) * r * (1 if i % 2 else .68) * k * 1.25, y + math.sin(a) * r * (1 if i % 2 else .68) * k * .82) for i, a in enumerate([j * math.pi / 11 + .1 for j in range(22)])]; poly(c, P); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb(col), 16); text(c, s, x, y + r * .20 * k, r * .52 * k, PAPER, stroke=10 * k)
def s_bitten(c, t, u, d):
    """Black. A crunch. Then his face, and something green that comes up over it."""
    T1 = A('h3', 11) - (t - u); v = u - T1; c.set_source_rgb(.03, .03, .09); c.paint()
    if v < 0: glow(c, 960, 480, 620, rgb('3A4A8A'), .5); bust(c, 960, 430, 220, t, hands=((-1.2, 2.6), (1.0, 1.35)), mood='calm', look=(.6, .4)); wash(c, (.02, .02, .08), .35); return
    zombify(ease((v - .30) / .9) * .85); glow(c, 960, 520, 900, rgb('5FA84A'), .55 * ease(v / .3)); z = 1 + .10 * math.exp(-v * 7); 
    with Cam(c, z, 960, 520): bust(c, 960, 430, 220, t, hands=((-1.2, 2.6), (1.05, 1.15)), shiver=1.0 * math.exp(-v * 3), mood='shock', look=(.7, .6)); hx, hy = 960 + 231, 430 + 253; [(c.new_path(), c.arc(hx - 34 + 17 * i, hy - 34 + 5 * abs(i - 2), 7, 0, 2 * math.pi), fillc(c, INK)) for i in range(5)]
    biteburst(c, 1420, 300, 250, 'CRUNCH', pop(v, 0, .16, 2.4) * (1 - ease((v - .75) / .2))); zombify(0); vignette(c, .5, (.02, .08, .03))
def titlewords4(c, t, y=300, z=1.0):
    tt = L['title'].t0 - .06; k = pop(t, tt, .26)
    if k <= 0: return
    g = cairo.LinearGradient(0, y + 10, 0, y + 175)
    for q, col in ((0, 'FFE79A'), (.45, 'FFC23D'), (1, 'FF6438')): g.add_color_stop_rgb(q, *rgb(col))
    with Cam(c, max(.02, k) * z, CX, y, rot=-.02 * (1 - ease((t - tt) / .3))): text(c, 'CAN YOU MAKE IT TO', CX, y - 84, 112, PAPER, stroke=17, track=2); text(c, 'MORNING?', CX, y + 118, 226, source=g, stroke=25, track=3)
def s_title(c, t, u, d):
    """The words over the town. Behind him the dark is full of eyes, and one half of him has begun to change."""
    ta = A('title', 6) - .06; v = t - ta; c.set_source_rgb(.04, .04, .12); c.paint(); back4(c, t, 'one', 760, 200, (), None, None, .6); R = random.Random(8); c.rectangle(0, 690, W, 500); fillc(c, '0C0A24')
    for i in range(70):
        x, y = R.uniform(20, W - 20), R.uniform(600, 960); b = math.sin(t * R.uniform(.7, 1.3) + i * 2.4) > .94; s = R.uniform(9, 17) * (y / 800); on = ease((u - R.uniform(.1, 1.3)) / .2)
        if abs(x - 960) < 330 and y < 1000: continue
        if on > .02 and not b: [(oval(c, x + q * s * 1.5, y, s, s * .62 * on), fillc(c, 'D8F0B0', .85), c.new_path(), c.arc(x + q * s * 1.5, y + s * .1, s * .24, 0, 2 * math.pi), fillc(c, INK)) for q in (-1, 1)]
    hz = ease(v / .5); r = 215; hx, hy = 960, 760
    def him(): bust(c, hx, hy, r, t, hands=((-1.2, 2.9), (1.2, 2.9)), mood='calm' if v < 0 else 'scared', look=(.1, -.5))
    him()
    if v > 0:
        c.save(); c.rectangle(hx, hy - r * 2.2, r * 3 * hz, r * 6); c.clip(); zombify(1); bust(c, hx, hy, r, t, hands=((-1.2, 2.9), (1.2, 2.9)), mood='tired', look=(.1, -.2)); zombify(0); c.restore(); q = clamp(1 - v / .8); line(c, [(hx, hy - r * 1.6), (hx, H)], 10, rgb('B8F08A'), .75 * q)
    grad(c, 0, 0, 0, 600, ((0, (.03, .03, .14), .72), (1, (.03, .03, .14), 0))); c.paint(); titlewords4(c, t, 262, .94); k = pop(t, ta, .22, 2.0)
    if k > .02:
        with Cam(c, k, 960, 500, rot=-.04): text(c, 'AS A HUMAN?', 960, 500, 128, rgb('B8F08A'), stroke=20, track=2)
    fade_out(c, u, d, .28); vignette(c, .45)

# ---------------- night one: the list ----------------
def cardshot(n):
    def f(c, t, u, d): k = ease(u / max(.1, d)); x, y, _ = SPOT[n]; fridgewall(c, t, x + 10 * k, y + 30, 1.0 + .05 * k, shown=range(1, n + 1), k={n: out_back((u - .06) / .28, 1.5)}); vignette(c, .28, (.2, .1, .05)); fade_in(c, u, .18, (1, .98, .92))
    f.__name__ = f'card{n}'; return f
def sign4(c, x, y, w, num, t=0.0, flip=0.0):
    """The sign at the end of town."""
    ink = inkk(); [(line(c, [(x + k * w * .34, y), (x + k * w * .34, y - w * .30)], 34, ink), line(c, [(x + k * w * .34, y), (x + k * w * .34, y - w * .30)], 19, Q('8A6A4A'))) for k in (-1, 1)]; rr(c, x - w / 2, y - w * .78, w, w * .52, 26); fill_stroke(c, Q('2F8A4C'), 15, ink); rr(c, x - w / 2 + 16, y - w * .78 + 16, w - 32, w * .52 - 32, 16); c.set_source_rgb(*Q('FFF6E9')); c.set_line_width(7); c.stroke(); text(c, 'WELCOME TO', x - w * .07, y - w * .665, w * .062, Q('FFF6E9'), track=3); text(c, 'LOWER PICKLE', x - w * .07, y - w * .54, w * .108, Q('FFE79A')); pickle4(c, x + w * .405, y - w * .585, w * .082, .35, hat=True)
    text(c, 'POPULATION', x - w * .40, y - w * .385, w * .070, Q('FFF6E9'), align='l'); rr(c, x + w * .10, y - w * .465, w * .26, w * .115, 8); fill_stroke(c, Q('FFF6E9'), 8, ink); s = 1 - .7 * flip
    with Cam(c, 1, x + w * .23, y - w * .407): c.translate(0, (y - w * .407) * (1 - s)); c.scale(1, s); text(c, str(num), x + w * .23, y - w * .374, w * .100, Q('C93A46'))
def roadside(c, t, tod, sun=(1500, 300, 70), dx=0.0):
    back4(c, t, tod, 700, dx, [(200, 250, 520, 60, 3, 6), (1200, 180, 460, 52, 5, 5)], None, sun)
    with light_(tod): c.save(); blit(c, once(('lawn4', tod, 700), W + 200, H + 100, lambda c: lawnstill(c, tod, 700)), -100, 0); c.restore(); c.rectangle(-10, 850, W + 20, 260); fillc(c, Q('5A5C78')); line(c, [(-10, 850), (W + 10, 850)], 10, inkk()); [(rr(c, (i * 260 - dx) % 2340 - 210, 950, 130, 14, 6), fillc(c, Q('E8D9A8'), .8)) for i in range(9)]
def s_sneeze(c, t, u, d):
    T1 = A('n1a', 8) - (t - u) + .05; v = u - T1; roadside(c, t, 'dayz')
    with light_('dayz'):
        sign4(c, 620, 830, 860, 240); p = townie(12); lean = -.16 * ease(u / T1) if v < 0 else .34 * math.exp(-v * 3); zed(c, 1420, 880, 470, p, t, 0, lean=lean, hands=((-.10, -.06), (.10, -.06)) if v < .5 else None, mood='shock' if v < 0 and u > T1 - .5 else ('sleep' if v < .4 else 'sad'), look=(-.6, 0))
        if 0 < v < .8: R = random.Random(2); [(c.new_path(), c.arc(1330 - (60 + R.uniform(80, 420)) * out_cubic(v / .5), 510 + R.uniform(-90, 110) * out_cubic(v / .5) + 120 * v * v, R.uniform(4, 11), 0, 2 * math.pi), fillc(c, 'BFE6A0', .9 * (1 - v / .8))) for _ in range(34)]
    k = pop(v, 0, .18, 2.2) * (1 - ease((v - .9) / .15)); biteburst(c, 1130, 330, 215, 'ACHOO!', k, '4E9A5A') if k > .02 else None; vignette(c, .28)
CARS4 = (('van', '3E6FB4'), ('sedan', 'E8B03C'), ('pickup', 'C93A46'), ('hatch', '5FA08A'), ('suv', '7A5A9A'), ('sedan', 'E8E4EC'), ('van', 'D9774A'), ('hatch', '46526E'))
def s_leave(c, t, u, d):
    """Everybody who can. The number on the sign goes from 240 to 101."""
    from assets_poles import side26
    q = clamp((u - .15) / (d - .75)); n = int(lerp(240, 101, q)) if q < 1 else 101; fl = abs(math.sin(u * 22)) * (0 < q < 1); roadside(c, t, 'dusk4', (300, 610, 80))
    with light_('dusk4'):
        sign4(c, 960, 830, 860, n, t, fl)
        for i, (kd, col) in enumerate(CARS4):
            x = -400 + (u * 2100 - i * 520); hop = 5 * abs(math.sin(u * 14 + i))
            if -500 < x < 2500: side26(c, x, 985 - hop, 560, kd, col, .92, inside=.6); [(rr(c, x - 120 + j * 84, 985 - hop - (245 if kd == 'sedan' else 275) + (20 if kd == 'hatch' else 0) - 52, 78, 58, 8), fill_stroke(c, Q(('C98A5A', '5DAF7A', 'E86A9A')[(i + j) % 3]), 7, inkk())) for j in range(1 + i % 3)] if kd != 'pickup' else None
    vignette(c, .3)
def phones4(c, r):
    """Headphones on his cap: call after him4/hero with its result."""
    x, y = r['head']; q = r['r']; c.new_path(); c.arc(x, y - q * .1, q * 1.22, math.pi * 1.04, math.pi * 1.96); c.set_source_rgb(*INK); c.set_line_width(q * .30); c.stroke_preserve(); c.set_source_rgb(*rgb('7A5AE0')); c.set_line_width(q * .15); c.stroke(); [(rr(c, x + k * q * 1.10 - q * .20, y - q * .22, q * .40, q * .62, q * .16), fill_stroke(c, rgb('7A5AE0'), q * .11)) for k in (-1, 1)]
def broom4(c, x, y, s, rot=0.0): c.save(); c.translate(x, y); c.rotate(rot); line(c, [(0, 0), (0, -s)], s * .075, INK); line(c, [(0, 0), (0, -s)], s * .038, rgb('D9A05A')); poly(c, [(-s * .05, 0), (s * .05, 0), (s * .15, s * .30), (-s * .15, s * .30)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('F2C24A'), s * .03); [line(c, [(q * s, s * .10), (q * s * 1.5, s * .28)], s * .012, INK, .6) for q in (-.05, 0, .05)]; c.restore()
def s_phones(c, t, u, d):
    """Behind him, through the window: the neighbours run, and then they walk back, differently."""
    b = u * 2 * math.pi * 1.9; sw = math.sin(b)
    def out(c):
        fromhouse4(c, t, 'dusk4', 960, 1.0, 860, mo=None, sun=(300, 600, 80), leaves=4, solar=0, boxes=((760, None, '2BB5A8'),), folk=lambda c: [zed(c, 1960 - (u - .1 - i * .22) * 1500, NEAR + 24, 520, ALL[(40, 52)[i]], t, 0, walk=u * 22 + i, face=-1, mood='shock') for i in range(2) if u > .1 + i * .22] + [zed(c, 330 + (u - .55 - i * .28) * 420, NEAR + 24, 520, ALL[(41, 53, 60)[i]], t, 1, walk=u * 7 + i, arms='reach') for i in range(3) if u > .55 + i * .28])
    def him(c): r = him4(c, 1010 + 26 * sw, 1010 - 14 * abs(math.cos(b)), 560, t, 1, hands=((-.24, .05 + .03 * sw), (.16, .10)), feet=((-.10, 0), (.10 + .04 * sw, -.05 * max(0, sw))), lean=.10 * sw, mood='happy', tilt=.12 * sw); broom4(c, 1010 + 26 * sw + 130, 930, 330, .15 + .12 * sw); phones4(c, r)
    with light_('dayz', .98): kitchen4(c, t, 'his', 900, 540, 1.08, outside=out, actors=him)
    [text(c, '♪' if False else 'la', 1330 + 70 * i + 20 * math.sin(t * 3 + i), 420 - 90 * i - 30 * u, 70 + 10 * i, rgb(('FFC23D', 'F07AA8', '7AC4E8')[i]), stroke=10) for i in range(3) if u > .15 * i]; vignette(c, .28)
def s_onehundred(c, t, u, d):
    """He opens the door to shake out the broom."""
    T1 = A('n1b', 5) - (t - u); o = ease(u / .28); P = [q for q in horde(9, 60, -300, 2560, (1120, 1500), ((44, 262), (100, 300), (170, 340), (246, 380)))]; k = ease((u - T1 + .1) / .6)
    def fr(c):
        with_ = him4(c, 1236, YG + 24, 250, t, 1, mood='happy' if u < T1 else 'shock', look=(.2, .1) if u < T1 else (math.sin(u * 9), .1), hands=((-.16, .16), (.20, -.02)), pack=False, ribbon=0); [zed(c, x, y, s, ALL[i], t + i, 1, look=((1 if x < 1236 else -1), -.1), face=1 if x < 1236 else -1, seed=i, walk=t * 3.4 + i, arms='reach' if i % 2 else 'hang') for i, x, y, s in P]
    yard(c, t, 'dusk4', lerp(1210, 1120, k), lerp(690, 600, k), lerp(1.9, .82, k), lit=.9, door=o, front=fr, mo=None, sun=(420, 640, 80), leaves=8); vignette(c, .35)
def snail4(c, x, y, s, t=0.0, smug=1.0):
    ink = inkk(); c.new_path(); c.move_to(x - s * .7, y); c.curve_to(x - s * .4, y - s * .16, x + s * .3, y - s * .14, x + s * .52, y - s * .22); c.curve_to(x + s * .56, y - s * .52, x + s * .92, y - s * .52, x + s * .92, y - s * .24); c.curve_to(x + s * .92, y, x + s * .5, y, x + s * .3, y); c.close_path(); fill_stroke(c, Q('E8C88A'), s * .045, ink); c.new_path(); c.arc(x - s * .10, y - s * .42, s * .40, 0, 2 * math.pi); fill_stroke(c, Q('C9663E'), s * .05, ink); P = [(x - s * .10 + math.cos(a) * s * .33 * (1 - a / 14), y - s * .42 + math.sin(a) * s * .33 * (1 - a / 14)) for a in [i * .3 for i in range(42)]]; line(c, P, s * .05, ink, .75)
    for q in (.66, .84): line(c, [(x + s * q, y - s * .44), (x + s * (q + .05), y - s * .74)], s * .05, ink); c.new_path(); c.arc(x + s * (q + .05), y - s * .78, s * .075, 0, 2 * math.pi); fill_stroke(c, Q('FFFFFF', 1), s * .035, ink); c.new_path(); c.arc(x + s * (q + .075), y - s * .775, s * .028, 0, 2 * math.pi); fillc(c, ink)
    c.new_path(); c.arc(x + s * .80, y - s * .22, s * .10, math.pi * .1, math.pi * .7); c.set_source_rgb(*ink); c.set_line_width(s * .035); c.stroke()
def s_slow(c, t, u, d):
    """A snail overtakes."""
    cx = 1500 + 40 * u
    def fr(c): zed(c, 1500 + 46 * u, YG + 128, 470, ALL[44], t, 1, walk=u * 3.6, arms='reach', look=(1, .5 * ease((u - .8) / .5))); snail4(c, 1230 + 270 * u, YG + 196, 130, t)
    street4(c, t, 'dayz', cx + 100, 1.35, 690, mo=None, sun=(300, 200, 60), front=fr, leaves=8, solar=0); k = pop(u, A('n1b', 12) - (t - u) - .05, .22, 2); tag3(c, 'SLOW', 1500, 260, 130, k, INK, '9BE8A0', .06); vignette(c, .28)
def s_dontstop(c, t, u, d):
    """There is a sign in his way. It has been in his way since two o'clock, and it says what he does not do."""
    i = min(3, int(u / d * 4)); tod = ('dayz', 'late4', 'dusk4', 'one')[i]
    def fr(c): zed(c, 1100, YG + 122, 470, ALL[44], t, 1, walk=u * 9, arms='reach', look=(1, 0), lean=.10); stopsign(c, 1262, YG + 128, 520, .03 * math.sin(u * 9)); leafpile(c, 1130, YG + 150, 120 + 70 * i, 3) if i else None
    street4(c, t, tod, 1080, 1.3, 680, mo=(1540, 190, 74, .8) if i == 3 else None, sun=((500, 160, 60), (380, 380, 70), (300, 560, 80), None)[i], front=fr, leaves=6, solar=0, clouds=()); hm = (('2:00', 'PM'), ('4:00', 'PM'), ('6:00', 'PM'), ('8:00', 'PM'))[i]; v = (u / d * 4) % 1; big_time4(c, *hm, 1480, 250, 1 + .12 * (1 - ease(v * 4))); vignette(c, .3)
def stopsign(c, x, y, h, rot=0.0):
    ink = inkk(); c.save(); c.translate(x, y); c.rotate(rot); line(c, [(0, 0), (0, -h * .8)], h * .055, ink); line(c, [(0, 0), (0, -h * .8)], h * .028, Q('B8C0D8')); r = h * .20; P = lambda q: [(math.cos(math.pi / 8 + i * math.pi / 4) * r * q, -h * .84 + math.sin(math.pi / 8 + i * math.pi / 4) * r * q) for i in range(8)]; poly(c, P(1.0)); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, Q('E23A3A'), h * .026, ink); poly(c, P(.86)); c.set_source_rgb(*Q('FFF6E9')); c.set_line_width(h * .014); c.stroke(); text(c, 'STOP', 0, -h * .84 + r * .23, r * .66, Q('FFF6E9')); c.restore()
def big_time4(c, hm, ap, x, y, z=1.0):
    if z < .02: return
    w1, w2 = tw(hm, 110), tw(ap, 46); w = w1 + 14 + w2; c.save(); c.translate(x, y); c.scale(z, z); rr(c, -w / 2 - 44, -74, w + 88, 148, 74); c.set_source_rgba(*INK, .88); c.fill(); text(c, hm, -w / 2, 39, 110, PAPER, align='l'); text(c, ap, -w / 2 + w1 + 14, 37, 46, SUN, align='l'); c.restore()
def s_onebite(c, t, u, d):
    """How it goes: a bite in the evening, a night, and then the sun."""
    p = townie(23); T1, T2 = A('n1c', 5) - (t - u), A('n1c', 13) - (t - u); k = ease((u - T1 + .2) / max(.2, T2 - T1 + .1)); grad(c, 0, 0, W, 0, ((0, 'F2A07A'), (.18, '6A4A94'), (.5, '1A1E58'), (.82, '6A4A94'), (1, 'FFC98A'))); c.paint(); R = random.Random(6); [(c.new_path(), c.arc(R.uniform(420, 1500), R.uniform(40, 620), R.uniform(1.5, 3.5), 0, 2 * math.pi), fillc(c, (1, 1, 1), .7)) for _ in range(60)]; c.rectangle(0, 830, W, 300); fill_stroke(c, rgb('2F5A3C'), 12)
    P = lambda v: (lerp(300, 1620, v), 700 - 430 * math.sin(math.pi * v)); [(c.new_path(), c.arc(*P(i / 40), 6, 0, 2 * math.pi), fillc(c, PAPER, .55)) for i in range(41)]; m = P(k); moon3(c, m[0], m[1], 74, 1.0) if k < .93 else None; sun3(c, 1620, 700, 60 + 50 * ease((k - .85) / .15), a=ease((k - .85) / .15)) if k > .85 else None; zz = ease((k - .90) / .10)
    with light_('dayz'): S = 620; zed(c, 960, 1240, S, p, t, zz, mood='sad' if zz < .5 else None, look=(.3, -.5), hands=((-.15, .27), (.13, .08)), leaf=False) if False else zed(c, 960, 1240, S, p, t, zz, mood='sad' if zz < .5 else None, look=(.3, -.3), hands=((-.15, .27), (.17, .10)))
    hx, hy = 960 + .17 * S * p.h, 1240 - .70 * S * p.h + .10 * S * p.h; b = pop(u, A('n1c', 2) - (t - u), .2, 2.2); [(c.new_path(), c.arc(hx - 18 + 9 * i, hy - 6 + 3 * abs(i - 2), 4.5, 0, 2 * math.pi), fillc(c, 'C93A46')) for i in range(5)] if b > .1 else None; tag3(c, '1 BITE', 1350, 830, 74, b * (1 - ease((u - T1) / .2)), PAPER, 'E8354A', .05); tag3(c, 'SUNRISE', 1620, 560, 66, pop(u, T2 - .05, .2, 2)); vignette(c, .3)
def s_list(c, t, u, d):
    """The paper on the left, and what it asks for lands on the table, one thing after the other."""
    o = lambda i: A('n1d', i) - (t - u); T_ = (o(6), o(14), o(16), o(18), o(25)); items = (lambda: jug4(c, 900, 850, 420), lambda: lamp4(c, 1130, 770, 210, .25, .8), lambda: radio4(c, 1400, 850, 300, t), lambda: whistle4(c, 1660, 760, 150, -.2), lambda: soap4(c, 1660, 960, 220, t))
    with light_('dayz', .98):
        counter4(c, t, 'his', y=760); q = sum(u >= a for a in T_); fr = 0 if not q else (q - 1) + ease((u - T_[q - 1]) / .3); rules4(c, 360, 480 + 8 * math.sin(t * 1.3), 560, -.05, (0, 1, 2.4, 3, 4, 5)[q] if q < 1 else lerp((0, 1, 2.5, 3, 4, 5)[q - 1], (0, 1, 2.5, 3, 4, 5)[q], ease((u - T_[q - 1]) / .3)))
        for i, f in enumerate(items):
            k = pop(u, T_[i] - .04, .22, 1.8)
            if k > .02: x, y = ((900, 850), (1130, 770), (1400, 850), (1660, 790), (1660, 960))[i]; c.save(); c.translate(x, y); c.scale(k, k); c.translate(-x, -y); f(); c.restore()
    k = pop(u, o(7), .22, 1.8); tag3(c, '1 GALLON', 1420, 210, 86, k * (u < o(13)), INK, '9BD8F8', .03); tag3(c, 'PER PERSON, PER DAY', 1420, 350, 62, pop(u, o(9), .22) * (u < o(13)), INK, PAPER, -.02); tag3(c, 'TO CALL FOR HELP', 1420, 300, 70, pop(u, o(19), .22) * (u < o(23)), INK, PAPER, -.02); fact_tag(c, t, A('n1d', 7), A('n1d', 13), 'CDC', y=898); fact_tag(c, t, A('n1d', 18), A('n1d', 23), 'READY.GOV', y=898); vignette(c, .28)
def s_weapons(c, t, u, d):
    """He turns it over. He turns it back."""
    T1 = A('n1d', 35) - (t - u) - .05; f = (u * 1.05) % 2; w = math.cos(math.pi * clamp(u * 1.3 - .3)) if u < 1.1 else math.cos(math.pi * (1 + clamp(u * 1.3 - 1.6))); room4(c, t, shapes=False); bust(c, 700, 430, 205, t, hands=((-.55, 2.35), (1.05, 2.35)), mood='calm' if u < 1 else ('cross' if u < T1 else 'tired'), look=(.35, .9 if u < T1 else .1), tilt=.05 * math.sin(u * 2))
    c.save(); c.translate(760, 960); c.scale(max(.05, abs(w)), 1); c.translate(-760, -960); (rules4(c, 760, 950, 470, .0, 5) if w > 0 else (rr(c, 525, 645, 470, 611, 10), fill_stroke(c, rgb('FFFBEF'), 11), text(c, '?', 760, 960, 260, rgb('C8C0D8')))); c.restore(); [(c.new_path(), c.arc(x, 960, 54, 0, 2 * math.pi), fill_stroke(c, EMBER, 12)) for x in (760 - 235 * max(.3, abs(w)) - 10, 760 + 235 * max(.3, abs(w)) + 10)]
    k = pop(u, T1, .3, 2.0)
    if k > .02:
        glow(c, 1420, 560, 420, rgb('FFE08A'), .8 * k); [line(c, [(1420 + math.cos(a) * 270 * k, 560 + math.sin(a) * 270 * k), (1420 + math.cos(a) * 340 * k, 560 + math.sin(a) * 340 * k)], 14, rgb('FFE08A')) for a in [i * math.pi / 6 + .1 * math.sin(t) for i in range(12)]]; c.save(); c.translate(1420, 640); c.scale(k, k); c.translate(-1420, -640)
        with light_('dayz'): towel4(c, 1420, 660, 420)
        c.restore(); tag3(c, 'TOWEL', 1420, 810, 90, k)
    vignette(c, .4)
def s_cans(c, t, u, d):
    """Thirty cans, in a pyramid, and one proud man."""
    T1 = A('n1e', 8) - (t - u); n = int(30 * clamp((u - T1 + .1) / .9))
    with light_('dayz', .98):
        counter4(c, t, 'his', y=860); i = 0
        for row, m in enumerate((8, 7, 6, 5, 4)):
            for j in range(m):
                if i < n: can4(c, 1230 + (j - (m - 1) / 2) * 136, 900 - row * 158, 158, rot=.0); i += 1
        him4(c, 420, 1200, 760, t, 1, hands=((-.13, .17), (.13, .17)), mood='smug' if u > T1 else 'calm', look=(.8, 0))
    k = pop(u, T1 + .95, .22, 2); tag3(c, '30', 1800, 230, 150, k, EMBER, PAPER, .06); fact_tag(c, t, S0('n1e') + .3, A('n1e', 8) + .3, 'READY.GOV'); vignette(c, .28)
def s_electric(c, t, u, d):
    """He holds it up like a trophy. Then every light in town goes out."""
    v = t - T_BLACKOUT; on = 1 - ease(v / .10); fl = 1 if v < 0 else (0 if v > .22 else float(int(v * 40) % 2)); room4(c, t, shapes=False, warm_=on); y = 880; c.rectangle(-50, y - 10, W + 100, 300); fill_stroke(c, rgb('8A5A4A'), 14); bust(c, 640, 420, 200, t, hands=((-1.0, 2.0), (2.05, .75)), mood='happy' if v < 0 else 'shock', look=(.8, .1))
    with light_('dayz'):
        c.save(); c.translate(0, -150 + 4 * math.sin(t * 3)); ecan4(c, 1130, 690, 330, fl, t * (v < 0)); c.restore()
    if v < 0: [line(c, [(1130 + math.cos(a) * 270, 380 + math.sin(a) * 250), (1130 + math.cos(a) * 340, 380 + math.sin(a) * 320)], 14, rgb('FFE08A')) for a in [i * math.pi / 6 + .2 * t for i in range(12)]]
    else:
        wash(c, (.015, .02, .07), .93 * (1 - fl * .8)); b = int((v - .5) * 1.6) % 3 == 1 and (v * 1.6) % 1 < .16
        if fl < .5 and not b: [(oval(c, 640 + k * 74 + 14, 435, 44, 52), fillc(c, 'FFFFFF'), c.new_path(), c.arc(640 + k * 74 + 14 + 14 * math.sin(max(0, v - .5) * 1.8), 440, 17, 0, 2 * math.pi), fillc(c, INK)) for k in (-1, 1)]
    vignette(c, .4)
def s_dinner(c, t, u, d):
    room4(c, t, warm_=.7); c.rectangle(-50, 800, W + 100, 400); fill_stroke(c, rgb('7A4E42'), 14); bust(c, 960, 430, 190, t, hands=((-1.25, 1.75), (1.25, 1.75)), mood='sad', look=(0, .9)); [line(c, [(960 + k * 238, 800), (960 + k * 238, 560)], 26, INK) for k in (-1, 1)]; [line(c, [(722 + q, 590), (722 + q, 510)], 20, INK) for q in (-26, 0, 26)]; line(c, [(696, 590), (748, 590)], 24, INK); [line(c, [(722 + q, 588), (722 + q, 512)], 8, rgb('D8DDEE')) for q in (-26, 0, 26)]; line(c, [(698, 590), (746, 590)], 10, rgb('D8DDEE')); poly(c, [(1184, 600), (1184, 470), (1226, 500), (1218, 600)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('D8DDEE'), 9); [line(c, [(960 + k * 238, 800), (960 + k * 238, 600)], 11, rgb('D8DDEE')) for k in (-1, 1)]; oval(c, 960, 880, 300, 52); fill_stroke(c, PAPER, 12); rr(c, 898, 690, 124, 190, 14); c.set_source_rgba(.75, .92, 1, .55); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke(); c.rectangle(906, 740 + 3 * math.sin(t * 3), 108, 132); fillc(c, '5CB8E8', .8); lantern(c, 1500, 800, 200, 1); glow(c, 1500, 780, 420, rgb('FFC96A'), .45); vignette(c, .45)
def ring20(c, x, y, r, v, n, col='2BB5A8'):
    """A clock for a number of seconds: v 0..1 is gone."""
    c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); fill_stroke(c, PAPER, 14); c.new_path(); c.arc(x, y, r * .80, -math.pi / 2, -math.pi / 2 + 2 * math.pi * clamp(v)); c.set_source_rgb(*rgb(col)); c.set_line_width(r * .22); c.stroke(); text(c, str(n), x, y + r * .26, r * .74, INK)
def handswash(c, t, x, y, s, foam=1.0):
    """Two mittens under a tap."""
    w = 26 * math.sin(t * 9); [(line(c, [(x + k * s * 2.6, y + s * 1.7), (x + k * s * .62 + k * w * .6, y + w * .5 * k)], s * 1.02, INK), line(c, [(x + k * s * 2.6, y + s * 1.7), (x + k * s * .62 + k * w * .6, y + w * .5 * k)], s * .74, TEAL)) for k in (-1, 1)]; [(c.new_path(), c.arc(x + k * s * .42 + k * w * .6, y + w * .5 * k, s * .54, 0, 2 * math.pi), fill_stroke(c, EMBER, s * .10)) for k in (-1, 1)]; R = random.Random(3); [(c.new_path(), c.arc(x + R.gauss(0, s * .62) + 6 * math.sin(t * 5 + i), y - s * .10 + R.gauss(0, s * .34) + 5 * math.sin(t * 6 + i * 2), s * R.uniform(.09, .24), 0, 2 * math.pi), c.set_source_rgba(1, 1, 1, .92), c.fill_preserve(), c.set_source_rgb(*mix(INK, PAPER, .35)), c.set_line_width(5), c.stroke()) for i in range(int(26 * foam))]
def s_wash(c, t, u, d):
    c.set_source_rgb(*rgb('BFD8E0')); c.paint(); [(c.rectangle(i * 150 + 75 * (j % 2), j * 110, 144, 104), fillc(c, 'D4E8EC' if (i + j) % 3 else 'C8E0E6')) for i in range(-1, 14) for j in range(6)]; c.rectangle(-10, 640, W + 20, 460); fill_stroke(c, rgb('8FA0BC'), 14); oval(c, 960, 900, 720, 240); fill_stroke(c, rgb('6E80A0'), 12); line(c, [(960, 60), (960, 330)], 120, INK); line(c, [(960, 60), (960, 330)], 90, rgb('D8DDEE')); c.rectangle(930, 330, 60, 380); fillc(c, 'A8DCF4', .85); [line(c, [(940 + 18 * i, 340 + (t * 900 + i * 90) % 330), (940 + 18 * i, 380 + (t * 900 + i * 90) % 330)], 6, (1, 1, 1), .8) for i in range(3)]; handswash(c, t, 960, 700, 170); ring20(c, 1560, 260, 150, u / 5.2, 20); tag3(c, 'SECONDS', 1560, 452, 52, 1); wash(c, (.06, .05, .2), .16); fact_tag(c, t, S0('n1f') + 1.7, S1('n1f') + 1.5, 'CDC', y=898); vignette(c, .35)
def hnote(c, x, y, s, col, a=1.0, two=False):
    """A note in the air."""
    if a <= .01: return
    c.push_group(); (line(c, [(x + s * .26, y), (x + s * .26, y - s * 1.1), (x + s * .70, y - s * .86)], s * .24, INK)); c.new_path(); c.save(); c.translate(x, y); c.rotate(-.35); c.scale(1.25, .9); c.arc(0, 0, s * .32, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*INK); c.set_line_width(s * .20); c.stroke_preserve(); c.fill(); line(c, [(x + s * .26, y), (x + s * .26, y - s * 1.1), (x + s * .70, y - s * .86)], s * .11, rgb(col)); c.new_path(); c.save(); c.translate(x, y); c.rotate(-.35); c.scale(1.25, .9); c.arc(0, 0, s * .32, 0, 2 * math.pi); c.restore(); fillc(c, col); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
def s_hum(c, t, u, d):
    """He hums the first line. Somebody outside hums the second."""
    v1 = t - H0; v2 = t - H1; now1 = any(a <= t < a + q for a, q, _ in HUM1); z = 1.12 + .05 * u / d; hd = (1000, 660); k2 = ease((v2 + .15) / 1.3)
    out = lambda c: fromhouse4(c, t, 'one', 960, 1.0, 860, boxes=mbox2(), folk=lambda c: standing(c, t, near4four(), look=(.3, .1), talk=.5 if v2 > 0 and t < H1 + 2.8 else 0), leaves=3, solar=0)
    def him(c): him4(c, 960, 1030, 560, t, -1, hands=((-.16, .02 + .012 * math.sin(t * 16)), (-.06, .04 - .012 * math.sin(t * 16))), mood='calm' if v2 < .30 else 'shock', look=(-.5, .3) if v2 < .30 else (-1, -.5), talk=.0, tilt=.05 * math.sin(t * 4) * (v2 < 0), blink=1 if now1 and v1 > 0 else 0)
    with light_('one', .92): kitchen4(c, t, 'his', lerp(830, 690, k2), lerp(540, 430, k2), z + .56 * k2, outside=out, actors=him, dark=.42, holes=[(960, 640, 760, .5)])
    for i, (a, q, m) in enumerate(HUM1): e = t - a; hnote(c, 1080 + i * 46 + 70 * e, 470 - (m - 67) * 16 - 120 * e, 62, 'FFC23D', clamp(e / .08) * (1 - ease((e - 1.0) / .7))) if e > 0 else None
    for i, (a, q, m) in enumerate(HUM2): e = t - a; hnote(c, 560 + i * 26 + 60 * e, 330 - (m - 67) * 12 + 60 * e, 58, '9CC48A', clamp(e / .10) * (1 - ease((e - 1.2) / .8))) if e > 0 else None
    fact_tag(c, t, S0('n1f'), S1('n1f') + .3, 'CDC', y=898); vignette(c, .42)
def s_second(c, t, u, d):
    """Very slowly he turns his eyes to the window."""
    room4(c, t); k = ease(u / 1.4); wash(c, (.02, .02, .1), .30)
    with Cam(c, 1.0 + .10 * u / d, 960, 560): bust(c, 960, 520, 250, t, hands=((-1.1, 2.6), (1.1, 2.6)), mood='scared', look=(lerp(.0, -1.1, k), -.3), shiver=.25)
    vignette(c, .6)
def standing(c, t, P, z=1.0, **k): [zed(c, x, y, s, FAM[n] if isinstance(n, str) else n, t, z, seed=i, **k) for i, (n, x, y, s) in enumerate(P)]
def curtains(c, t, k=1.0):
    """He looks out between them."""
    for q in (-1, 1): x = 960 + q * lerp(80, 830, k); c.new_path(); c.move_to(x, -20); [c.curve_to(x + q * 30 * math.sin(j), j * 220 + 60, x - q * 30 * math.sin(j + 1), j * 220 + 150, x + q * (14 * math.sin(t + j)), j * 220 + 220) for j in range(5)]; c.line_to(960 + q * 1100, 1120); c.line_to(960 + q * 1100, -20); c.close_path(); fill_stroke(c, rgb('1F6E68'), 16); [line(c, [(x + q * w, -10), (x + q * (w + 18), 1100)], 9, INK, .35) for w in (70, 160, 260, 380)]
MILL4 = [('mom', 470, YG + 100, 340), ('ben', 660, YG + 96, 340), ('lily', 846, YG + 100, 340), ('tim', 950, YG + 104, 340)]
def mbox2(cx=960): return ((cx - 235, None, '2BB5A8'), (cx + 204, 'MILLER', 'C93A46'))      # seen from inside it is the other way round: his own on the left, theirs on the right
def near4four(cx=960): return [('mom', cx - 112, NEAR + 18, 520), ('ben', cx + 78, NEAR + 10, 520), ('lily', cx + 322, NEAR + 14, 520), ('tim', cx + 430, NEAR + 22, 520)]      # the four of them around it, faces to the house; the bar of a window fits between two of them
def s_look(c, t, u, d):
    """Out of his window: the other side of the street. They walk, and then nobody does."""
    T1 = A('n1h', 6) - (t - u); still = ease((u - T1 + .5) / .5); R = random.Random(8); P = [(33 + i, x, y, s, q) for i, (x, y, s, q) in enumerate([(-120 + 176 * j + R.uniform(-34, 34), YG + 176 + R.uniform(0, 16), 372, 0) for j in range(13)] + [(-40 + 208 * j + R.uniform(-40, 40), YG + 296 + R.uniform(0, 22), 414, 0) for j in range(10)] + [(x, YG + 416, 452, 1) for x in (610, 1500, 1690)])]
    road = lambda c, q0: [zed(c, x + 90 * (1 - still) * math.sin(i), y, s, ALL[i], t if still < 1 else t * .4, 1, look=(math.sin(i * 1.7) * .9, 0), seed=i, walk=(t * 4 + i) if still < .98 else None) for i, x, y, s, q in P if q == q0]
    fromhouse4(c, t, 'one', 960, .95, 850, road=road, boxes=mbox2(), folk=lambda c: standing(c, t * .5, near4four(), look=(.1, .1)), gary=0.0, fog=.45, fogc='B8A8E0', leaves=6); wash(c, (.03, .03, .12), .12); curtains(c, t, out_back(u / .5, 1.1)); [(c.new_path(), c.arc(960 + q * 880, 620, 74, 0, 2 * math.pi), fill_stroke(c, EMBER, 15)) for q in (-1, 1)]; vignette(c, .5)
def s_flag3(c, t, u, d):
    lawn4(c, t, 'one', 700, mo=(1480, 200, 80, .8))
    with Look(c, 960, 560, 1.0 + .05 * u / d):
        with light_('one'): flagpole4(c, 960, 880, 780, t, .25); standing(c, t, [('bowl0', 640, 900, 450), ('bowl2', 1210, 900, 450), ('bowl3', 1440, 915, 450)], look=(0, 0))
    haze4(c, t, 800, 170, 'B8A8E0', .5); vignette(c, .5)
def s_pond2(c, t, u, d):
    lawn4(c, t, 'one', 680, mo=(420, 190, 80, .8), trees=((-60, 700, 1, 3), (1990, 760, 0, 4)))
    with light_('one'): pond4(c, t, 'one', 740, 120, 1240, 180); standing(c, t, [('bowl1', 1430, 905, 460), ('bowl4', 1690, 915, 460)], look=(-.6, .3))
    haze4(c, t, 780, 170, 'B8A8E0', .5); vignette(c, .5)
def s_lib1(c, t, u, d):
    lawn4(c, t, 'one', 720, mo=(1600, 180, 70, .8))
    with Look(c, 960, 600 - 30 * u / d, 1.0 + .08 * u / d, box=(-100, 0, 2020, 1180)):
        with light_('one'): b = library4(c, 960, 900, 980); zed(c, 960, b + 70, 330, FAM['dad'], t, 1, look=(-.9, .2))
    haze4(c, t, 800, 150, 'B8A8E0', .4); vignette(c, .55)
def s_mail4(c, t, u, d):
    """Four of them, right in front. They seem to look at his window."""
    k = ease(u / d); yard(c, t, 'one', lerp(820, 730, k), lerp(640, 690, k), lerp(1.15, 1.62, k), lit=1, him=peek(t, look=(-.9, .2)), mid=lambda c: standing(c, t, MILL4, look=(.75, -.15)), fog=.5, fogc='B8A8E0', leaves=5); vignette(c, .5)
def slownotes(t, t0=None):
    """The march, three times too slow: every note that is heard is seen. [(when, how long, midi)]"""
    return [(t0 + b * SLOW, q * SLOW, m) for b, q, m in MARCH]
T_SONG1 = A('n1i', 3) - .2 if len(L) else 0
def s_song(c, t, u, d):
    """The whole town asleep on its feet, and something comes over the roofs."""
    k = ease(u / d); yard(c, t * .6, 'one', lerp(1000, 1120, k), lerp(560, 470, k), lerp(.80, .66, k), lit=1, him=peek(t, 'calm', (.8, -.9)), garyin=lambda c: hethere(c, t), mid=lambda c: standing(c, t, MILL4, look=(-.5, 0)), front=lambda c: [zed(c, x, y, s, ALL[i], t * .5, 1, look=(.3 * math.sin(i), 0), seed=i) for i, x, y, s in HORDE if i > 60 and (x < 380 or x > 1420)], fog=.7, fogc='B8A8E0', leaves=5, wind=.4)
    for i, (a, q, m) in enumerate(slownotes(t, T_SONG1)[1:]):
        e = t - a
        if 0 < e < 7: hnote(c, 1780 - 90 * e - 40 * (i % 3), 250 + (70 - m) * 14 + 40 * math.sin(e * .7 + i) + 18 * e, 92, ('C9B0F0', '9CC48A')[i % 2], .9 * ease(e / .5) * (1 - ease((e - 5) / 2)))
    vignette(c, .5); fade_out(c, u, d, .35)

# ---------------- night two: the can opener ----------------
def table4(c, t, y=800, warm_=.75): room4(c, t, 'twoz', warm_=warm_); c.rectangle(-50, y, W + 100, 500); fill_stroke(c, rgb('7A4E42'), 14)
def s_spoon(c, t, u, d):
    h = abs(math.sin(u * 9)); table4(c, t); bust(c, 700, 380, 190, t, hands=((-1.2, 2.3), (1.55, 1.55 + .45 * h)), mood='cross', look=(.8, .8)); can4(c, 1080, 880, 300, dent=.15); c.save(); c.translate(1000, 380 + 385 * 1 - 385 + 295 + 85 * h); c.rotate(.9); line(c, [(0, 60), (0, -90)], 34, INK); line(c, [(0, 60), (0, -90)], 16, rgb('D8DDEE')); c.save(); c.translate(24, -140); c.rotate(.9); oval(c, 0, 0, 38, 56); fill_stroke(c, rgb('D8DDEE'), 13); c.restore(); c.restore(); tag3(c, 'SPOON', 1500, 380, 90, pop(u, .5, .2, 2), INK, PAPER, .05); vignette(c, .4)
def s_shoe(c, t, u, d):
    h = abs(math.sin(u * 8)); table4(c, t); bust(c, 700, 380, 190, t, hands=((-1.2, 2.3), (1.3, .1 + 1.2 * h)), mood='cross', look=(.8, .6)); can4(c, 1080, 880, 300, dent=.5); c.save(); c.translate(960, 440 + 230 * h); c.rotate(-.5 + .7 * h); rr(c, -30, -46, 210, 84, 40); fill_stroke(c, EMBER, 13); rr(c, -34, 22, 220, 28, 10); fill_stroke(c, PAPER, 11); c.restore(); tag3(c, 'SHOE', 1500, 380, 90, pop(u, .15, .2, 2), INK, PAPER, -.05); vignette(c, .4)
def s_kind(c, t, u, d):
    table4(c, t); bust(c, 700, 380, 190, t, hands=((-1.2, 2.3), (1.55, 1.95 + .06 * math.sin(u * 6))), mood='happy', look=(.8, .6), tilt=.12); can4(c, 1080, 880, 300, dent=.7); k = pop(u, .1, .25, 2); [heart_(c, 1230 + 60 * i, 560 - 130 * ((u * .5 + i * .33) % 1) - 60 * i, 70 * k, rgb('F07AA8'), .2 * math.sin(t * 3 + i)) for i in range(3)]; c.save(); c.translate(1080, 610); c.scale(k, k); [(c.new_path(), c.arc(math.cos(a) * 24, math.sin(a) * 24, 20, 0, 2 * math.pi), fill_stroke(c, rgb('F07AA8'), 7)) for a in [i * 2 * math.pi / 5 for i in range(5)]]; c.new_path(); c.arc(0, 0, 14, 0, 2 * math.pi); fill_stroke(c, SUN, 6); c.restore(); tag3(c, 'KINDNESS', 1500, 380, 82, pop(u, .15, .2, 2), INK, PAPER, .04); vignette(c, .4)
def s_next(c, t, u, d):
    k = ease(u / d); T1 = A('n2b', 7) - (t - u); yard(c, t, 'twoz', lerp(980, 420, k), 560, 1.05, lit=1, him=peek(t, 'calm', (-1, .1)), garyin=lambda c: (c.save(), c.rectangle(1400, 0, 440, YG - 60), c.clip(), zed(c, 1650, YG + 196, 400, FAM['gary'], t, 1, look=(-1, 0), seed=2), c.restore()), mid=lambda c: standing(c, t, MILL4, look=(-.4, 0)), fog=.4, fogc='A8D8C0', leaves=6, mo=(1500, 180, 70, .7)); q = pop(u, T1, .3, 1.6)
    if q > .02: cloudbubble(c, 1330, 280, 520, 330, (980, 620), q); (c.save(), c.translate(1330, 270), c.scale(q, q), hcan4(c, 0, -26, 190, .35, t, 1), c.restore()) if q > .1 else None
    vignette(c, .4)
def s_samespot(c, t, u, d):
    """All of them as dots: they wander, it gets dark, and every dot goes home to its place."""
    T1 = A('n2b', 13) - (t - u); T2 = A('n2b', 18) - (t - u); k = ease((u - T2 + .15) / 1.15); dk = ease((u - T1) / .8); R = random.Random(11); hub = [(480, 640), (1180, 500), (330, 345), (1010, 372), (760, 268), (560, 300), (830, 452), (650, 650)] + [(R.uniform(230, 1230), R.choice((590, 780, 860, 520, 420))) for _ in range(14)]
    def ex(c):
        for i in range(100):
            a, b = R.uniform(200, 1230), R.uniform(220, 880); a += 90 * math.sin(u * .9 + i); b += 70 * math.cos(u * .8 + i * 1.3); hx, hy = hub[6] if i < 19 else hub[(i * 5) % 22]; q = clamp(k * 1.4 - (i % 7) * .06); x, y = lerp(a, hx + 26 * math.cos(i * 2.4) * (1 + (i % 3) * .5), ease(q)), lerp(b, hy + 26 * math.sin(i * 2.4) * (1 + (i % 3) * .5), ease(q)); c.new_path(); c.arc(x, y, 12, 0, 2 * math.pi); fill_stroke(c, rgb('9CC48A'), 6)
    map4(c, t, x=lerp(860, 740, k), y=540, z=1.12 + .06 * k, labels=0, extra=ex); wash(c, (.05, .05, .25), .52 * dk); c.save(); c.translate(1730, 200); sun3(c, 0, 0 + 260 * dk, 60, a=1 - dk) if dk < .98 else None; moon3(c, 0, 260 * (1 - dk), 60, .8, halo=.3 * dk) if dk > .3 else None; c.restore(); vignette(c, .35)
def s_know(c, t, u, d):
    """He has made himself a hat."""
    street4(c, t, 'twoz', 1500, 1.25, 660, fog=.5, fogc='A8D8C0', leaves=6, solar=1, front=lambda c: None); wash(c, (.02, .08, .10), .15); y = 560 + 60 * (1 - out_back(u / .35, 1.4)); bust(c, 960, y, 220, t, hands=((-1.1, 2.7), (1.15, .75)), mood='smug', look=(.9 * math.sin(u * 2.4), 0)); [line(c, [(960 + q * 130, y - 215 + abs(q) * 20), (960 + q * 210, y - 420 + 60 * abs(q))], 20, INK) for q in (-1, -.35, .4, 1)]
    with light_('twoz', .95): [leaf4(c, 960 + q * 200 + 40 * math.sin(i * 2.1), y - 400 + 60 * abs(q) + 46 * (i % 3), 58, i * 1.3 + .1 * math.sin(t * 2 + i), LEAF[i % 5]) for q in (-1, -.35, .4, 1) for i in range(4)]; hx, hy = 960 + 253, y + 165; lamp4(c, hx, hy - 30, 190, .15, 1); c.new_path(); c.arc(hx, hy, 62, 0, 2 * math.pi); fill_stroke(c, EMBER, 14)
    vignette(c, .5)
def s_twenty(c, t, u, d):
    """Twenty feet, fine. Nineteen feet, not fine. He goes back."""
    a, b = T_19; on = a <= t < b; k = ease((t - a) / .14) * (1 - ease((t - b) / .25)); lookx = lerp(-.5, 1.05, k); foot = -.10 * ease((t - a + .18) / .2) * (1 - ease((t - b + .10) / .2))
    def fr(c):
        chainy = [zed(c, x, YG + 98, 400, FAM[n], t, 1, look=(lookx, 0), seed=i, tilt=.12 * k, arms='hang' if k < .5 else 'reach') for i, (n, x) in enumerate((('mom', 1120), ('ben', 1310), ('lily', 1470), ('tim', 1590)))]
        gx = 2110; line(c, [(1640, YG + 168), (2210, YG + 168)], 26, inkk()); line(c, [(1640, YG + 168), (2210, YG + 168)], 16, Q('F6D65A', .95)); [line(c, [(1660 + i * 28, YG + 160), (1660 + i * 28, YG + (170 if i % 5 else 176))], 4, inkk()) for i in range(20)]; line(c, [(2100, YG + 100), (2100, YG + 200)], 12, rgb('E8354A' if k > .5 else '39C46D'))
        him4(c, 2190, YG + 150, 390, t, -1, feet=((-.08 + foot * 2.0, foot * .25), (.08, 0)), hands=((-.16, .10), (.18, .12)), lean=.12 * k, mood='calm' if k < .5 else 'shock', look=(-1, 0))
    street4(c, t, 'twoz', 1650, 1.12, 700, fog=.5, fogc='A8D8C0', leaves=5, front=fr, solar=2); T2 = A('n2c', 3); i = 0 if t < T2 - .1 else 1; tag3(c, '20 FEET' if t < T2 - .1 or t > b + .1 else '19 FEET', 960, 250, 130, pop(t, S0('n2c') if t < T2 - .1 else (T2 - .1 if t < b + .1 else b + .1), .2, 2), PAPER if i and t < b + .1 else INK, 'E8354A' if i and t < b + .1 else '9BE8A0'); vignette(c, .45)
def s_chew(c, t, u, d):
    T1 = A('n2d', 5) - (t - u); sh = 1.0 if u > T1 - .35 else .15 * (int(u * 3) % 2); k = ease(u / d)
    yard(c, t, 'twoz', lerp(1480, 1560, k), lerp(640, 700, k), lerp(1.3, 1.75, k), lit=0, eaten=.12, shake_=sh, fog=.4, fogc='A8D8C0', leaves=5, front=lambda c: him4(c, lerp(1280, 1330, k), YG + 104, 320, t, 1, hands=((-.12, .18), (.22, .02)), mood='scared', look=(1, 0), walk=None) if False else him4(c, lerp(1270, 1330, k), YG + 104, 320, t, 1, hands=((-.12, .18), (.22, .02)), mood='scared', look=(1, 0)))
    night(c, .42, [(lerp(1150, 1080, k), 520, 380, .4)], (.0, .05, .06)); [text(c, 'CRUNCH', 1040 + 210 * i, 330 - 70 * i, 74 + 16 * i, rgb('B8F08A'), stroke=12) for i in range(3) if u > T1 + .02 + i * .30]; vignette(c, .55)
def garyhedge(c, t, x=1625, s=430, chew=1.0, look=(-.5, .1), eaten=.25, **k): return zed(c, x, YG + 44, s, FAM['gary'], t, k.pop('z', 1), chew=chew, look=look, hands=k.pop('hands', ((-.13, .10), (.12, .06))), **k)
def s_gary(c, t, u, d):
    k = ease(u / .4); T1 = A('n2d', 7) - (t - u); q = pop(u, T1, .25, 2)
    yard(c, t, 'twoz', 1610, 590, 1.75, lit=0, eaten=.26, garyin=lambda c: garyhedge(c, t, look=(-.8 if u < 1.3 else .1, .1)), fog=.25, fogc='A8D8C0', leaves=4, mo=None); night(c, .40, [(960, 420, 720 * k + 60, .4)], (.0, .05, .06)); R = random.Random(int(t * 5)); [leaf4(c, 960 + R.uniform(-120, 90), 470 + R.uniform(0, 160), 16, R.uniform(0, 6), '4E9A5A') for _ in range(4)]; tag3(c, 'GARY', 1390, 300, 100, q, INK, 'B8F08A', .05); vignette(c, .5)
KINDS8 = ('PATHOGEN', 'RADIATION', 'EVIL MAGIC', 'SPACE', 'WEAPON', 'SYMBIONT', 'VEGETARIAN', 'CHICKEN')
def kindpic(c, i, x, y, s, t):
    """Eight small zombies."""
    if i == 7: c.new_path(); c.arc(x, y, s * .34, 0, 2 * math.pi); fill_stroke(c, rgb('CFE0B0'), 8); poly(c, [(x + s * .28, y - s * .08), (x + s * .52, y + s * .02), (x + s * .28, y + s * .10)]); fill_stroke(c, rgb('F2A83C'), 7); [(c.new_path(), c.arc(x - s * .06 + q * s * .12, y - s * .36, s * .09, 0, 2 * math.pi), fill_stroke(c, rgb('E8354A'), 6)) for q in range(3)]; c.new_path(); c.arc(x + s * .10, y - s * .08, s * .09, 0, 2 * math.pi); fill_stroke(c, (1, 1, 1), 5); c.new_path(); c.arc(x + s * .12, y - s * .06, s * .03, 0, 2 * math.pi); fillc(c, INK); return
    p = (townie(5), townie(9), townie(31), townie(14), townie(27), townie(40), FAM['gary'])[i]
    with light_('dayz'): head4(c, x, y + s * .04, s * .33, p, 1, seed=i, hair_leaf=False, t=t, chew=1.0 if i == 6 else 0)
    if i == 0: [(c.new_path(), c.arc(x + a * s, y + b * s, s * .035, 0, 2 * math.pi), fillc(c, 'E86A9A')) for a, b in ((-.2, .18), (.22, .12), (.02, -.12))]
    if i == 1: glow(c, x, y, s * .8, rgb('B8FF5A'), .7)
    if i == 2: poly(c, [(x - s * .36, y - s * .24), (x + s * .36, y - s * .24), (x + s * .08, y - s * .74)]); fill_stroke(c, rgb('5A3A8A'), 8); star_(c, x + s * .02, y - s * .42, s * .08)
    if i == 3: c.new_path(); c.arc(x, y, s * .44, 0, 2 * math.pi); c.set_source_rgba(.7, .9, 1, .30); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    if i == 4: rr(c, x - s * .30, y - s * .46, s * .60, s * .20, 8); fill_stroke(c, rgb('6A7A4A'), 7)
    if i == 5: [line(c, bez([(x + q * s * .1, y - s * .28), ((x + q * s * .16, y - s * .5), (x + q * s * .30, y - s * .4), (x + q * s * .26, y - s * .62))]), 11, rgb('9A6FC0')) for q in (-1, 0, 1)]
    if i == 6: leaf4(c, x + s * .02, y + s * .30, s * .14, .4, '4E9A5A')
OFFI = (Who(2, 'bun', '1E1A24', top='6A7A4A', pants='4E5A3A', hat='garrison', h=.95, c2='C8B88A', shoe='boot', sc='2A2F42', leaf=False), Who(0, 'short', '8A5A3A', top='6A7A4A', pants='4E5A3A', hat='garrison', h=1.08, glasses=True, c2='C8B88A', shoe='boot', sc='2A2F42', leaf=False), Who(3, 'short', '1E1A24', top='6A7A4A', pants='4E5A3A', hat='garrison', h=1.0, c2='C8B88A', shoe='boot', sc='2A2F42', leaf=False))
def papermask(c):
    """A zombie face, cut out of green paper, on a rubber band. In body units."""
    ink = inkk(); c.save(); c.translate(0, -.150); [line(c, [(q * .10, -.01), (q * .145, -.02)], .012, ink) for q in (-1, 1)]; rr(c, -.118, -.085, .236, .205, .05); fill_stroke(c, Q('9CC48A'), .016, ink); [(oval(c, q * .052, -.012, .038, .040), fill_stroke(c, Q('FFFFFF'), .010, ink), c.new_path(), c.arc(q * .052 + .006, .004, .013, 0, 2 * math.pi), fillc(c, ink), line(c, [(q * .052 - .036, -.034), (q * .052 + .036, -.030)], .014, ink)) for q in (-1, 1)]; line(c, [(-.06, .072), (-.03, .058), (0, .074), (.03, .058), (.06, .074)], .014, ink); c.restore()
def toy4(c, x, y, s, i, t, rot=0.0): c.save(); c.translate(x, y); c.rotate(rot); oval(c, 0, 0, s * .30, s * .09); fill_stroke(c, Q('4E6A4A'), 7, inkk()); zed(c, 0, 0, s, ALL[(3, 22, 41, 57, 66, 78, 90)[i % 7]], 0, 1, arms='reach', face=1 if i % 2 else -1, seed=i); c.restore()
def s_officers(c, t, u, d):
    """Young officers in training. One of them has to be the zombie."""
    o = lambda i: A('n2e', i) - (t - u); T3 = o(9); c.set_source_rgb(*rgb('56664E')); c.paint(); [(c.rectangle(i * 240, 0, 120, 700), fillc(c, '5E7056', .7)) for i in range(8)]; c.rectangle(0, 640, W, 460); fillc(c, '3E4A3A'); line(c, [(0, 640), (W, 640)], 10, INK)
    with Look(c, 960, 540, 1.0 + .05 * ease(u / d)):
        rr(c, 470, 24, 980, 306, 12); fill_stroke(c, rgb('FFFBEF'), 14); text(c, 'ZOMBIE PLAN', 960, 146, 112, INK); text(c, 'U.S. MILITARY, 2011', 960, 204, 44, rgb('5A6A8A')); stamp(c, 'FOR PRACTICE', 960, 292, 78, u - T3, rgb('E8354A'), -.03, PAPER)
        with light_('dayz', .97):
            push = ease((u - .5) / 1.5); wob_ = .05 * math.sin(u * 5.2); zx = 1540 - 130 * ease(u / d) + 12 * math.sin(u * 5.2); S = 660
            zed(c, 960, 1090, S, OFFI[1], t, 0, look=(-.4 if u < T3 else .8, .7 if u < T3 else .1), hands=((-.13, .13), (.10, .12)), mood=None if u < T3 else 'smile', blink=1 if 1.6 < u < 1.72 else 0)
            zed(c, zx, 1090, S, OFFI[2], t, 0, lean=wob_, arms='reach', face=-1, front=papermask, walk=u * 5.2); zed(c, 400, 1090, S, OFFI[0], t, 0, look=(1, .9), hands=((-.10, .16), (.26, .15 + .02 * math.sin(u * 3))))
            poly(c, [(90, 706), (1830, 706), (2080, 1130), (-160, 1130)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, Q('8A6A4A'), 15, inkk()); poly(c, [(330, 734), (1590, 734), (1760, 1060), (160, 1060)]); fill_stroke(c, Q('F2E4C2'), 9, inkk()); line(c, [(290, 850), (1650, 830)], 22, Q('D8C49A')); line(c, [(960, 736), (930, 1058)], 22, Q('D8C49A')); line(c, bez([(1300, 736), ((1240, 840), (1420, 930), (1360, 1058))]), 34, Q('7AC4E8'))
            for i, (x, y) in enumerate(((1040, 800), (1500, 812), (1190, 868), (1590, 906), (1090, 902))): toy4(c, x, y, 160, i, t)
            x = lerp(610, 850, push); fall = ease((u - 2.1) / .18); toy4(c, x, 872, 180, 5, t, 1.45 * fall); hx, hy = 400 + .26 * S * .95, 1090 - .70 * S * .95 + .15 * S * .95; line(c, [(hx, hy), (x - 60, 860)], 20, inkk()); line(c, [(hx, hy), (x - 60, 860)], 9, Q('D9A05A')); line(c, [(x - 62, 828), (x - 58, 886)], 24, inkk()); line(c, [(x - 62, 828), (x - 58, 886)], 11, Q('D9A05A')); c.new_path(); c.arc(hx, hy, 29, 0, 2 * math.pi); fill_stroke(c, Q('B97C56'), 10, inkk())
    fact_tag(c, t, S0('n2e') + .5, A('n2e', 12) - .2, 'U.S. STRATEGIC COMMAND, 2011', y=898); vignette(c, .42)
def s_pentagon(c, t, u, d):
    """A real plan, written to practise planning: eight kinds of zombies."""
    o = lambda i: A('n2e', i) - (t - u); T1, T2, T3 = o(12), o(20), o(26); c.set_source_rgb(*rgb('3A4636')); c.paint(); [(line(c, [(0, i * 90 + 20), (W, i * 90)], 3, rgb('2E382A'), .8)) for i in range(13)]; k = out_back(u / .3, 1.2)
    with Look(c, 960, lerp(1000, 540, k) if u < .3 else 540, 1.0 + .03 * u / d):
        rr(c, 150, 60, 1620, 900, 20); fill_stroke(c, rgb('D9B878'), 15); rr(c, 200, 20, 460, 80, 14); fill_stroke(c, rgb('D9B878'), 13); rr(c, 200, 130, 1520, 790, 10); fill_stroke(c, rgb('FFFBEF'), 10); text(c, 'ZOMBIE PLAN', 250, 236, 92, INK, align='l'); text(c, 'U.S. MILITARY, 2011', 250, 292, 44, rgb('5A6A8A'), align='l'); stamp(c, 'FOR PRACTICE', 1390, 215, 74, u - o(9), rgb('E8354A'), .06, PAPER)
        for i in range(8):
            q = pop(u, T1 + .20 + i * .10, .22, 1.8); x, y = 385 + (i % 4) * 382, 470 + (i // 4) * 275; hi = i == 6 and u > T2; dimm = u > T2 + .2 and i != 6
            if q > .02: c.save(); c.translate(x, y); c.scale(q * (1 + .10 * hi * ease((u - T2) / .3)), q * (1 + .10 * hi * ease((u - T2) / .3))); rr(c, -170, -130, 340, 250, 18); fill_stroke(c, rgb('B8F0A0') if hi else rgb('EDE6D2'), 9); kindpic(c, i, 0, -20, 190, t); text(c, KINDS8[i], 0, 104, 42 if len(KINDS8[i]) < 10 else 38, INK); (rr(c, -170, -130, 340, 250, 18), fillc(c, 'FFFBEF', .62)) if dimm else None; c.restore()
    q = pop(u, o(34) - .05, .22, 2)
    if q > .02: tag3(c, 'BRAINS', 1190, 330, 80, q, INK, PAPER, -.04); w = ease((u - o(34) - .3) / .2); line(c, [(1040, 345), (1040 + 300 * w, 318)], 16, rgb('E8354A')) if w > .02 else None
    vignette(c, .35)
def s_grains(c, t, u, d):
    T1 = S0('z1') - (t - u); q = pop(u, T1, .3, 1.6); tk = .5 + .5 * math.sin(u * 9) if 0 < u - T1 < 1.2 else 0; yard(c, t, 'twoz', 1625, 560, 2.9, lit=0, eaten=.34, garyin=lambda c: zed(c, 1625, YG + 44, 430, FAM['gary'], t, 1, look=(0, .1), talk=tk, chew=0 if u < T1 + 1.2 else 1, hands=((-.16, .12), (.16, .12)), tilt=.06 * math.sin(u * 2)), fog=.2, leaves=3, mo=None); wash(c, (.0, .06, .08), .18)
    if q > .02:
        with Cam(c, q, 1510, 300, rot=.04 + .02 * math.sin(u * 12)): text(c, 'GRAAAINS', 1510, 330, 132, rgb('B8F08A'), stroke=20, track=3)
    vignette(c, .5)
def s_drawer(c, t, u, d):
    """The drawer opens, and there is light."""
    T1 = A('n2f', 8) - (t - u) - .30; o = ease((u - T1) / .45); c.set_source_rgb(*rgb('1A2240')); c.paint()
    with light_('twoz', .8): counter4(c, t, 'miller', y=250)
    rr(c, 330, 470 + 60 * o, 1260, 420, 16); fill_stroke(c, rgb('0E1226'), 15); c.save(); rr(c, 338, 478 + 60 * o, 1244, 404, 14); c.clip(); c.rectangle(330, 470, 1260, 480); fillc(c, 'C8A878'); [line(c, [(330 + i * 252, 470), (330 + i * 252, 960)], 14, INK) for i in (1, 2, 3, 4)]; [(line(c, [(420 + i * 60, 600), (420 + i * 60, 820)], 24, INK), line(c, [(420 + i * 60, 600), (420 + i * 60, 820)], 10, rgb('D8DDEE'))) for i in range(3)]; [(line(c, [(1270 + i * 56, 600), (1270 + i * 56, 820)], 24, INK), line(c, [(1270 + i * 56, 600), (1270 + i * 56, 820)], 10, rgb('E8B070'))) for i in range(5)]; c.restore()
    if o > .05: glow(c, 960, 640, 800 * o, rgb('FFE08A'), .85 * o); [poly_ray(c, 960, 660, a + .10 * t, 1000 * o, .07) for a in [i * math.pi / 7 for i in range(14)]]
    q = out_back((u - T1 - .10) / .5, 1.3); hcan4(c, 960, lerp(760, 560, clamp(q)), 235 * clamp(q, .02, 1.2), .12 + .06 * math.sin(t * 1.5), t * .8, 1) if u > T1 + .1 else wash(c, (.02, .03, .10), .55); rr(c, 330, 850 + 60 * o, 1260, 170, 16); fill_stroke(c, rgb('F4F1E8'), 15); c.new_path(); c.arc(960, 935 + 60 * o, 26, 0, 2 * math.pi); fill_stroke(c, rgb('F6C445'), 10); vignette(c, .45)
def poly_ray(c, x, y, a, r, w): c.new_path(); c.move_to(x, y); c.line_to(x + math.cos(a - w) * r, y + math.sin(a - w) * r); c.line_to(x + math.cos(a + w) * r, y + math.sin(a + w) * r); c.close_path(); g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, 1, .92, .6, .40); g.add_color_stop_rgba(1, 1, .92, .6, 0); c.set_source(g); c.fill()
def s_eat3(c, t, u, d):
    """Standing up. In the dark. The best meal of his life."""
    n = min(3, 1 + int(u / d * 3)); b = (u * 2.2) % 1; sp = math.sin(b * math.pi)
    def him(c): r = him4(c, 1020, 1030, 640, t, 1, hands=((.10, .10), (.16, .06 - .15 * sp)), mood='happy', tilt=.04 * math.sin(t * 5), blink=1); sh = r['shoulder']; can4(c, sh[0] + 66, sh[1] + 118, 110, open_=1); hx, hy = sh[0] + .16 * 640, sh[1] + (.06 - .15 * sp) * 640; line(c, [(hx, hy), (hx - 46, hy - 50)], 14, INK); line(c, [(hx, hy), (hx - 46, hy - 50)], 6, rgb('D8DDEE')); c.new_path(); c.arc(hx, hy, 26, 0, 2 * math.pi); fill_stroke(c, EMBER, 11)
    with light_('twoz', .9): kitchen4(c, t, 'miller', 960, 540, 1.18, tod='twoz', actors=lambda c: ([can4(c, 1180 + 92 * i, 560, 104, open_=1, rot=.0) for i in range(n - 1)], him(c)), dark=.62, holes=[(1040, 640, 560, .5)])
    vignette(c, .5)
def s_fridge2(c, t, u, d):
    T1 = A('n2g', 8) - (t - u); k = ease((u - .15) / .9); z = lerp(1.1, 1.75, ease((u - T1 + .3) / 1.6)); x = lerp(1100, 1620, k); hx = lerp(700, FX, k)
    with light_('twoz', .95): kitchen4(c, t, 'miller', x, lerp(540, 600, k), z, sheet='millers', tod='twoz', dark=.80, holes=[(hx, lerp(720, 610, k), 330, .3)])
    vignette(c, .5)
def s_plan2(c, t, u, d):
    """The plan itself, close enough to touch."""
    o = lambda i: A('n2g', i) - (t - u); k = ease((u - o(25) + .3) / .6); c.set_source_rgb(*rgb('F7E2B0')); c.paint(); wash(c, (.05, .10, .18), .45); glow(c, 960, 500, 1000, rgb('FFF2C8'), .75)
    with Look(c, 960, lerp(560, 760, k), 1.0): sheet4(c, 960, 860, 1240, 'millers', -.01, 0); [(rr(c, 384, y, 1150, 340, 40), c.set_source_rgba(*rgb('FFC23D'), a), c.set_line_width(18), c.stroke()) for y, a in ((330, ease((u - o(22)) / .2) * (1 - k)), (700, ease((u - o(32)) / .2)))]
    vignette(c, .35)
def s_two(c, t, u, d):
    """The rule, from above: one place right outside, and one outside the neighborhood."""
    o = lambda i: A('n2h', i) - (t - u); k1, k2 = pop(u, o(10) - .05, .3, 1.5), pop(u, o(15) - .05, .3, 1.5)
    def ex(c):
        for (x, y), k, r, col in (((490, 640), k1, 92, 'E8354A'), ((1010, 330), k2, 130, '2F6BD8')):
            if k > .02: c.new_path(); c.arc(x, y, r * k * (1 + .03 * math.sin(t * 4)), 0, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgb(*rgb(col)); c.set_line_width(14); c.stroke()
        if k2 > .5: c.set_dash([24, 18]); c.new_path(); c.arc(560, 720, 330, 0, 2 * math.pi); c.set_source_rgba(*INK, .55); c.set_line_width(9); c.stroke(); c.set_dash([])
    map4(c, t, x=lerp(560, 740, ease((u - o(14)) / .7)), y=lerp(620, 500, ease((u - o(14)) / .7)), z=lerp(1.75, 1.38, ease((u - o(14)) / .7)), labels=0, extra=ex); tag3(c, '1  RIGHT OUTSIDE', 1290, 250, 80, k1 * (1 if u < o(14) + .1 else 0), PAPER, 'E8354A'); tag3(c, '2  FARTHER AWAY', 1330, 800, 80, k2, PAPER, '2F6BD8'); fact_tag(c, t, S0('n2h') + .3, S1('n2h') + .2, 'CDC, 2011', y=898); vignette(c, .28)
def s_names(c, t, u, d):
    c.set_source_rgb(*rgb('F7E2B0')); c.paint(); wash(c, (.05, .10, .18), .45); glow(c, 960, 500, 1000, rgb('FFF2C8'), .75); n = int(clamp((u - .1) / .9) * 5)
    with Look(c, 960 + 20 * u, 540, 1.0): sheet4(c, 960, -40, 1700, 'millers', 0, None)
    [ring_(c, 960 - 850 + 1.7 * (150 + i * 178), 560, 150, rgb('FFC23D')) for i in range(n)]; vignette(c, .35)
def ring_(c, x, y, r, col): oval(c, x, y, r * .82, r * 1.75); c.set_source_rgba(*col, .9); c.set_line_width(12); c.stroke()
def s_window2(c, t, u, d):
    """Out of the Millers' own kitchen window: four of them. The same red pajamas as on the photograph next to it."""
    o = lambda i: A('n2i', i) - (t - u); k = ease((u - o(12) + .5) / 1.3); q = pop(u, o(17), .25, 1.8)
    out = lambda c: fromhouse4(c, t, 'twoz', 1650, 1.0, 860, boxes=mbox2(1650), folk=lambda c: standing(c, t, near4four(1650), look=(-.3, .1)), fog=.3, fogc='A8D8C0', leaves=3)
    with light_('twoz', .92): kitchen4(c, t, 'miller', lerp(900, 740, k), lerp(540, 330, k), lerp(1.15, 2.5, k), outside=out, tod='twoz', dark=.35 * (1 - k))
    if q > .02:
        c.save(); c.translate(1592, 408); c.scale(q, q); c.rotate(.05); rr(c, -250, -230, 500, 470, 14); fill_stroke(c, PAPER, 14); c.rectangle(-222, -200, 444, 340); fill_stroke(c, rgb('8FC4E8'), 9); c.save(); c.rectangle(-222, -200, 444, 340); c.clip()
        with light_('dayz'): [zed(c, -165 + i * 82, 190, 330, FAM[n], t, 0, mood='happy', seed=i) for i, n in enumerate(('dad', 'mom', 'ben', 'lily', 'tim'))]
        c.restore(); text(c, 'THE MILLERS', 0, 212, 54, INK, font='Patrick Hand'); c.restore()
    vignette(c, .45)
def s_five2(c, t, u, d):
    lawn4(c, t, 'twoz', 720, mo=(1560, 200, 90, .8), leaves=6)
    with Look(c, 960, 600, 1.0 + .35 * ease(u / d), box=(-100, -40, 2020, 1180)):
        with light_('twoz'): b = library4(c, 960, 900, 980); zed(c, 960, b + 70, 330, FAM['dad'], t, 1, look=(-1.0, .1))
    haze4(c, t, 800, 160, 'A8D8C0', .45); vignette(c, .55)
def s_waiting(c, t, u, d):
    """The four look one way. He looks the other way. Between them lies half a town."""
    T1 = A('n2j', 5) - (t - u); k = ease((u - T1 + .1) / .9)
    if u < T1 - .12: yard(c, t, 'twoz', 700, 690, 1.95 + .06 * u, lit=.0, mid=lambda c: standing(c, t, MILL4, look=(1.1, 0)), fog=.4, fogc='A8D8C0', leaves=4); vignette(c, .55); return
    c.save(); c.rectangle(0, 0, 955, H); c.clip(); c.save(); c.translate(-480, 0); yard(c, t, 'twoz', 700, 690, 1.45, lit=0, mid=lambda c: standing(c, t, MILL4, look=(1.1, 0)), fog=.4, fogc='A8D8C0', leaves=4); c.restore(); c.restore(); c.save(); c.rectangle(965, 0, 955, H); c.clip(); c.save(); c.translate(lerp(900, 480, k), 0); lawn4(c, t, 'twoz', 720, mo=(1300, 180, 80, .8), leaves=4, trees=())
    with Look(c, 960, 640, 1.55, box=(-100, -40, 2020, 1180)):
        with light_('twoz'): b = library4(c, 960, 900, 980); zed(c, 960, b + 70, 330, FAM['dad'], t, 1, look=(-1.1, .1))
    haze4(c, t, 800, 160, 'A8D8C0', .45); c.restore(); c.restore(); c.rectangle(952, 0, 16, H); fillc(c, INK); vignette(c, .55); fade_out(c, u, d, .4)

o_ = lambda k, i, d=.06: A(k, i) - d
SHOTS_A = [(0.0, s_hundred), (o_('h1', 8), s_rules0), (S0('h2') - .06, s_crash), (S0('h3') - .06, s_every), (o_('h3', 5), s_bitten), (S0('title') - .25, s_title),
    (CS[1], cardshot(1)), (o_('n1a', 2), s_sneeze), (o_('n1a', 9), s_leave), (o_('n1a', 17), s_phones), (S0('n1b') - .08, s_onehundred), (o_('n1b', 8), s_slow), (o_('n1b', 13), s_dontstop), (S0('n1c') - .08, s_onebite), (S0('n1d') - .10, s_list), (o_('n1d', 28), s_weapons), (S0('n1e') - .08, s_cans), (o_('n1e', 14, .10), s_electric), (S0('n1f') - .10, s_dinner), (o_('n1f', 7), s_wash), (o_('n1f', 15), s_hum), (S0('n1g') - .08, s_second), (S0('n1h') - .10, s_look), (o_('n1h', 16, .12), s_flag3), (o_('n1h', 20), s_pond2), (o_('n1h', 24), s_lib1), (o_('n1h', 31), s_mail4), (S0('n1i') - .12, s_song),
    (CS[2], cardshot(2)), (o_('n2a', 2), s_spoon), (o_('n2a', 11, .10), s_shoe), (o_('n2a', 14, .10), s_kind), (S0('n2b') - .10, s_next), (o_('n2b', 9), s_samespot), (o_('n2b', 25), s_know), (S0('n2c') - .15, s_twenty), (S0('n2d') - .10, s_chew), (o_('n2d', 6, .12), s_gary), (S0('n2e') - .10, s_officers), (o_('n2e', 12, .12), s_pentagon), (S0('z1') - .16, s_grains), (S0('n2f') - .10, s_drawer), (o_('n2f', 10, .10), s_eat3), (S0('n2g') - .10, s_fridge2), (o_('n2g', 15, .10), s_plan2), (S0('n2h') - .10, s_two), (S0('n2i') - .10, s_names), (o_('n2i', 6, .10), s_window2), (o_('n2i', 19, .12), s_five2), (S0('n2j') - .12, s_waiting)]
