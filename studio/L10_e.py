"""Long 10, part 5: February 33. One lantern, one question in the sky, and whoever answers it is not in."""
from L10_d import *
NOHUD = {'x_card', 'x_taught', 'x_1952', 'x_boy', 'x_us', 'x_yes', 'x_corner'}
MOONL = 'CFE0FF'
T_OUT1, T_OUT2 = Z('n5f', 21) + .14, Z('j8', 3) + .52      # Jim's lantern goes out, and then his
T_MOON = T_OUT2 + .42                        # and there is still a light
T_LAND = T_SHUT + 1.05                       # the page is down
def bump(t, a, d): return math.sin(math.pi * clamp((t - a) / d)) if a < t < a + d else 0.0
def group(c, a, f):
    """f(c) at strength a."""
    if a < .01: return
    c.push_group(); f(c); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(clamp(a))
def farsky(c, t, w, n=99, x=960, y=200, size=120, a=1.0, **k): return pencilsky10(c, None, n, t, x, y, size, 1.0, False, a, rows=w[2], **k)
def moonl10(c, x, y, r, a=1.0): glow(c, x, y, r * 8, rgb('8FA8E8'), .34 * a); glow(c, x, y, r * 3.6, rgb(MOONL), .50 * a)      # the light of his own head
def lan10(c, who, x, y, s, t, h=(.19, .14), face=1, lit=1.0, ls=.16, **k):
    """Somebody with a lantern. h: where the hand is, from the shoulder, in body heights, to the front."""
    X = x + h[0] * face * s; (backglow10(c, X, y - s * (.56 - h[1]) + s * .09, s * ls, t, lit) if lit > .05 else None); r = p10(c, who, x, y, s, t, facing=face, hands=((-.15 * face, .19), (h[0] * face, h[1])), **k); p = (r['sh'][0] + h[0] * face * s, r['sh'][1] + h[1] * s); lanternhand10(c, p, s * ls, t, lit); return r
def pff10(c, x, y, s, u):
    """What is left when a lantern goes out."""
    if 0 < u < 1: [(oval(c, x + s * (.18 * math.sin(u * 5 + i * 2)), y - s * (.3 + 1.5 * u + .28 * i), s * (.12 + .26 * u), s * (.10 + .20 * u)), fillc(c, (.80, .82, .92), .62 * (1 - u))) for i in range(4)]
def himback10(c, x, y, r, t, tilt=0.0, moon=1.0):
    """He from behind, his head is the light."""
    (moonl10(c, x, y, r, moon) if moon > .02 else None); Y = y + 1.42 * r; sv(c, f'M{x - r * 1.3} {Y + 900} C{x - r * 1.3} {Y} {x - r * .8} {Y - r * .45} {x} {Y - r * .45} C{x + r * .8} {Y - r * .45} {x + r * 1.3} {Y} {x + r * 1.3} {Y + 900} Z'); fs(c, '2BB5A8', r * .11); rr(c, x - r * .74, Y - r * .1, r * 1.48, 900, r * .28); fs(c, 'FFC23D', r * .095); rr(c, x - r * .50, Y + r * .62, r * 1.0, r * .9, r * .14); fs(c, 'E0A52E', r * .075); head(c, x, y, r, face=False, tilt=tilt)
def x_card(c, t, u, d):
    def bg(c):
        dark10(c, t, a=.7); farsky(c, t, WRITE1, x=1330, y=190, size=104); glow(c, 900, 700, 460, rgb('FFD98A'), .30); train10(c, 760, 780, .62, t, 0, beam=0, lit=lambda i, j: .6 if i == 4 else 0, frost=.5)
        with light_('lamp10', .95): jimstand10(c, t, 1010, 806, 230, look=(.3, -1.0), mood='soft'); himlan10(c, 880, 806, 215, t, look=(.3, -1.0), mood='calm')
    def pv(c): dark10(c, t, a=.7); hole10(c, 1500, 260, 74, t, torn=0); train10(c, 900, 780, .62, t, 0, beam=0, lit=.2)
    boxcard10(c, t, u, 33, bg, prev=pv, white=True)
def x_shout(c, t, u, d):
    """Two people shout at a pencil."""
    q = (A('n5a', 4) - .05, A('n5a', 7) - .02); tk = max(bump(t, q[0], .42), bump(t, q[1], .52)); dark10(c, t, 960, 460, 1.0, '2A2F5C'); tap = max(0, math.sin((u - .2) * 7.5)) * 16
    with Look(c, 960, 540, eas(u, d, 1.0, 1.05)):
        pencil10(c, 1010 + 4 * math.sin(t * 31), 350 - tap, 1500, .55 + .02 * math.sin(t * 2.1));
        for i, a in enumerate(q):
            v = ramp(t, a, a + 1.0)
            if 0 < v < 1: group(c, 1 - ramp(v, .55, 1), lambda c: text(c, 'HEY!', 700 + 150 * i + 60 * v, 560 - 210 * out_cubic(v), 56 * out_back(min(1, v * 6)) + .1, PAPER, stroke=7))
        with light_('lamp10', .97):
            glow(c, 960, 900, 700, SUN, .22); b10(c, 'jim', 1330, 720, 150, t, hands=((-.95, .62), (.95, .62)) if tk > .02 or u < .3 else ((-1.0, 3.2), (1.0, 3.2)), bends=(-1, 1) if tk > .02 or u < .3 else (1, -1), mood='calm', talk=tk, look=(-.4, -.9), tilt=-.12); bust(c, 560, 730, 150, t, hands=((-.95, .62), (.95, .62)) if tk > .02 or u < .3 else ((-1.0, 3.2), (1.0, 3.2)), bends=(-1, 1) if tk > .02 or u < .3 else (1, -1), mood='calm', talk=tk, look=(.5, -1.0), tilt=.12)
def x_light(c, t, u, d):
    """But there is a light."""
    q, g = A('n5a', 12) - .10, A('n5a', 14) - .05; k = ease(ramp(t, q - .45, q)); dark10(c, t, 960, 480, 1.0, '3A3050'); hx, hy = lerp(1.0, 1.75, k), lerp(3.2, .20, k)
    with light_('lamp10', .97), Look(c, 960, 540, eas(u, d, 1.0, 1.07)):
        X, Y = 600 + hx * 185, 520 + hy * 185; backglow10(c, X, Y + 100, 150 * max(.4, k), t); b10(c, 'jim', 600, 520, 185, t, hands=((-1.0, 3.2), (hx, hy)), bends=(1, 1), mood='calm' if t < g else 'happy', look=(.8, .1) if t < g else (.3, -1.0), blink=bl(t)); lanternhand10(c, (X, Y + 20), 160, t)
        bust(c, 1430, 560, 170, t, hands=((-1.0, 3.2), (1.0, 3.2)), mood='shock' if q < t < g else 'calm' if t < q else 'smug', look=(-.9, 0) if t < g else (-.2, -1.0), blink=bl(t, 1))
SGN = (A('n5a', 22) - .10, A('n5a', 27) - .12)
def sgn10(t):
    """How the two brothers swing their lanterns: (across, up)."""
    a, b = SGN; w = math.sin(2 * math.pi * (t - a) / 1.02) * ease(ramp(t, a, a + .25)) * (1 - ease(ramp(t, b - .2, b))) if t < b else 0; v = math.sin(2 * math.pi * (t - b) / 1.10) * ease(ramp(t, b, b + .2)) if t > b else 0; return w, v
def x_taught(c, t, u, d):
    """The winter before: side to side, up and down."""
    def pos(q, k=1.0): w, v = sgn10(q); return (.23 + .15 * w * k, .04 - .05 * w * w - .21 * v * k)
    def th(c):
        depot10(c, 180, 838, 1.25, 1050); [bare10(c, 1720, 860, 330, 5, '3A2E52')]; lamp10(c, 1560, 900, 400, t)
        for who, x, s, f, dl, k, ls in (('kidgus', 760, 330, 1, .10, 1.15, .20), ('jim', 1230, 500, -1, 0, 1.0, .15)):
            for i in range(7, 0, -1): h = pos(t - dl - .035 * i, k); w, v = sgn10(t - dl - .035 * i); (glow(c, x + h[0] * f * s, 925 - s * (.56 - h[1]) + s * .13, s * .16, SUN, .34 * (1 - i / 8)) if abs(w) + abs(v) > .02 else None)
            lan10(c, who, x, 925, s, t, pos(t - dl, k), f, ls=ls, mood='happy' if who == 'jim' else 'laugh' if t > SGN[1] + .3 else 'calm', look=(.9, -.3) if who == 'kidgus' else (-.9, .3), blink=bl(t, x * .01))
    with Look(c, 960, eas(u, d, 560, 590), eas(u, d, 1.06, 1.14), box=(-700, -20, 2700, 1130)): dusk52(c, t, th)
    a, b = SGN; k1 = popt(t, A('n5a', 26) - .08, .2) * (1 - ramp(t, b - .15, b)); k2 = popt(t, A('n5a', 31) - .08, .2)
    label10(c, 'NO', 1000, 240, 130, k1, PAPER, 'E8354A'); label10(c, 'YES', 1000, 240, 130, k2, INK, '7CE08A')
def x_head(c, t, u, d):
    """It is like his head."""
    a, b = A('n5a', 32) - .02, A('n5a', 35) - .02; w = math.sin(2 * math.pi * (t - a) / .42) * (a < t < b); v = max(0, math.sin(2 * math.pi * (t - b) / .80)) * (t > b); dark10(c, t, 960, 480, 1.0, '3A3050')
    with light_('lamp10', .97), Look(c, 960, 540, 1.0 + .04 * u / d):
        [(lambda q: group(c, .10, lambda c: (disc(c, 960 + 74 * math.sin(2 * math.pi * (t - q - a) / .42) * (a < t - q < b), 500 + 66 * max(0, math.sin(2 * math.pi * (t - q - b) / .80)) * (t - q > b), 236), fillc(c, MOONL))))(.05 * i) for i in (3, 2, 1)]; bust(c, 960 + 60 * w, 500 + 58 * v, 225, t, hands=((-1.0, 3.2), (1.0, 3.2)), mood='calm', look=(1.1 * w, .8 * v), blink=0)
def uph(t):
    """Jim's lantern: 0 at rest, 1 above his head, down to -.35."""
    u, d = ease(ramp(t, T_UP, T_UP + .34)), ease(ramp(t, T_DOWN, T_DOWN + .42)); return u * (1 - d) - .35 * d * (1 - ease(ramp(t, T_DOWN + 1.0, T_DOWN + 1.6)))
def x_up(c, t, u, d):
    """Up. And down."""
    k = uph(t); dark10(c, t, 960, 420, 1.0, '1E2750'); h = (lerp(-.20, -.265, max(0, k)), .12 - .36 * k); g = ease(ramp(t, A('n5b', 2) - .1, A('n5b', 5)))
    def th(c):
        himlan10(c, 760, 868, 360, t, look=(.6, -.9), mood='calm', blink=bl(t, 1));
        for i in range(8, 0, -1): q = uph(t - .035 * i); (glow(c, 1130 + lerp(-.20, -.265, max(0, q)) * 430, 868 - 430 * (.56 - .12 + .36 * q) + 50, 74, SUN, .5 * (1 - i / 9)) if abs(q - k) > .03 else None)
        jimstand10(c, t, 1130, 868 - 14 * max(0, k), 430, hand=h, mood='grim' if t < T_DOWN else 'soft', look=(-.1, -1.1), feet=((-.07, .03 * max(0, k)), (.07, .03 * max(0, k))), blink=bl(t) * (k < .1))
    with Look(c, 960, eas(u, d, 560, 540), eas(u, d, 1.05, 1.0)):
        farsky(c, t, WRITE1, x=960, y=190, size=132); under10(c, t, th, holes=[(780, 720, 420, .8, .95), (1080, 720, 520, .8, .98)], trainx=470)
        tip = (1376 + 5 * math.sin(t * 31), 318 + 4 * math.sin(t * 37)); pencil10(c, tip[0] + 60, tip[1] - 14, 900, .52 + .012 * math.sin(t * 29))
def x_wait(c, t, u, d):
    """The pencil does not move."""
    k = ease(u / d); sh = lerp(1.0, 2.6, k); dark10(c, t, 960, 480, 1.0, '2A2F5C')
    with Look(c, lerp(880, 940, k), 540, lerp(1.0, 1.10, k)): pencilsky10(c, 'YOU?', 99, t, 700, 640, 430, 1.35, False, seed=8); pencil10(c, 1330 + 6 * sh * math.sin(t * 31), 520 + 5 * sh * math.sin(t * 37) + 50 * k, 1300, .60 + .02 * math.sin(t * 27) * sh)
def x_rain(c, t, u, d):
    """It rains."""
    k = clamp((t - T_DROP + .55) / (T_SPLASH - T_DROP + .55)); dark10(c, t, 960, 420, 1.0, '1E2750'); farsky(c, t, WRITE1, x=960, y=170, size=120, a=.75)
    with Look(c, 960, 540, eas(u, d, 1.0, 1.05)):
        with light_('lamp10', .97):
            glow(c, 960, 960, 760, SUN, .22); up = ease(ramp(u, .25, .7)); b10(c, 'jim', 1420, 700, 150, t, hands=((-1.0, 3.2), (1.0, 3.2)), mood='calm' if k < .55 else 'wide', look=(-.5, -1.1), tilt=-.10); bust(c, 520, 710, 150, t, hands=((-1.0, 3.2), (lerp(1.0, 2.0, up), lerp(3.2, .95, up))), bends=(1, 1), mood='calm' if k < .55 else 'shock', look=(.6, -1.1) if k < .1 or k > .3 else (.9, .8), tilt=.10)
        if k > 0: s = lerp(9, 135, k ** 2.2); y = lerp(-40, 640, k ** 1.6); glow(c, 960, y, s * 2.2, rgb('9FD0FF'), .35); drop10(c, 960, y, s)
def x_drop(c, t, u, d):
    """One drop."""
    v = t - T_SPLASH; sh = 9 * math.exp(-max(0, v) / .14)
    def th(c):
        r = himlan10(c, 610, 868, 400, t, mood='shock' if v < .55 else 'sad', look=(.9, .4) if v < .8 else (.5, -1.0), blink=1.0 if v < .22 else bl(t, 2));
        jimstand10(c, t, 1320, 868, 440, mood='wet' if v > .3 else 'shock', look=(-.9, .4) if v < .8 else (-.4, -1.1), blink=1.0 if v < .22 else 0)
    with Look(c, 960 + sh * noise(t * 7), eas(u, d, 640, 662) + sh, eas(u, d, 1.12, 1.18), box=(-300, 0, 2300, 1180)):
        voidset10(c, t, th, [(610, 700, 460, .75, .97), (1320, 700, 480, .75, .97), (960, 860, 620, .9, .95)], None, .93, glows=[(960, 840, 560, .30)]);
        if v > -.02:
            wet10(c, 960, 902, 270, max(.001, v), t); glow(c, 960, 860, 520 * out_cubic(min(1, v / .7)), rgb('FFE0A0'), .30)
            for i in range(14): x = (480 + 24 * (i % 7) * 1.4 if i < 7 else 1190 + 24 * (i % 7) * 1.5); q = (v * 1.25 + i * .31) % 1.0; (drop10(c, x, 560 + 330 * q * q + (i % 3) * 30, 9, (1 - ramp(q, .8, 1)) * (1 - ramp(v, 1.3, 2.2))) if v > .08 else None)
def x_in(c, t, u, d):
    """And then he writes."""
    q = WRITE2[0]; n = written(t, WRITE2); dark10(c, t, 960, 420, 1.0, '1E2750'); old = 1 - ease(ramp(u, .05, .6))
    with Look(c, 960, 540, eas(u, d, 1.03, 1.0)):
        if old > .02: farsky(c, t, WRITE1, x=960, y=230, size=132, a=.55 * old)
        tip = bigsky10(c, t, n, WRITE2[2], pencil=False, y=255, size=160)
        under10(c, t, lambda c: (jimstand10(c, t, 1130, 868, 215, look=(-.1, -1.1), mood='wet'), himlan10(c, 950, 868, 200, t, look=(.2, -1.1), mood='calm')), holes=[(1050, 800, 440, .95, .97), (360, 760, 420, .95, .7)])
        if t < q: tip = (LX - 560 + 26 * math.sin(t * 3), 140 - 460 * (1 - ease(ramp(t, q - .5, q))))
        elif n >= 15: v = ramp(t, q + WRITE2[1] + .10, q + WRITE2[1] + .5); tip = (LX + 210 + 90 * v, 440 - 40 * v)
        if q <= t and n < 15 and tip: crumbs10(c, t, tip[0], tip[1])
        pencil10(c, tip[0] + 5 * math.sin(t * 31), tip[1] + 4 * math.sin(t * 37), 1080, .52 + .012 * math.sin(t * 29))
# ---------------- 1952, on the other side ----------------
def wall52(c): c.rectangle(-900, -900, 4200, 3600); fl8(c, 'C9A97E'); [line(c, [(x, -900), (x, 780)], 5, Q('AE8E66'), .6) for x in range(-900, 3300, 150)]; c.rectangle(-900, 780, 4200, 900); fl8(c, '8A5E40'); line(c, [(-900, 780), (3300, 780)], 12, inkk()); line(c, [(-900, 812), (3300, 812)], 6, inkk(), .5)
def mar52(c, x, y, w, t, extra=None): page10(c, x, y, w, t, 'MARCH', '1952', first=6, n=31, rows=6, extra=extra)
def hook10(c, x, y, name, t, lit=True, k=0.0):
    """A hook for a lantern, with a name under it."""
    rr(c, x - 92, y - 60, 184, 330, 14); fs(c, 'A8744C', 10); line(c, [(x, y - 26), (x, y + 6)], 16, inkk()); c.new_path(); c.arc(x + 12, y + 6, 13, 0, math.pi); c.set_source_rgb(*inkk()); c.set_line_width(12); c.stroke(); rr(c, x - 74, y + 196, 148, 56, 8); fs(c, 'FFF6E9', 8); text(c, name, x, y + 240, 44, Q('3A3558'))
    if lit: lantern(c, x + 8, y + 104, 96, .12)
    elif k > .02: c.save(); c.translate(x + 8, y + 104); c.scale(k, k); rr(c, -44, -54, 88, 112, 20); c.set_source_rgb(*rgb('FFE08A')); c.set_line_width(8); c.set_dash([18, 13]); c.stroke(); c.set_dash([]); c.restore()
def x_1952(c, t, u, d):
    """Nobody asked. One lantern is missing."""
    q, g = A('n5d', 2) - .05, A('n5d', 4) + .12; fx, fy, w = 190, 170, 800; h = pageh10(w); k = clamp((t - g - .28) / .62); cx = lerp(960, 1130, ease(ramp(t, q - .2, q + .7))) - 170 * ease(ramp(t, g - .35, g + .05))
    f = lambda c: (wall52(c), feb52(c, fx, fy, w, t))
    def mar(c): wall52(c); mar52(c, fx, fy, w, t)
    with light_('car10', .92), Look(c, cx, 540, 1.10, box=(0, 0, 2100, 1100)):
        if k <= 0: f(c)
        else: e = ease(k); peel10(c, f, mar, (fx + w, fy + h), (lerp(fx + w, fx - w * 1.5, e), lerp(fy + h, fy - h * .8, e)), page=((-900, fy - 500), (fx + w, fy - 500), (fx + w, fy + h), (-900, fy + h)))
        [hook10(c, 1230 + 230 * i, 330, nm, t, nm != 'JIM', popt(t, q, .3) * (.86 + .14 * math.sin(t * 6))) for i, nm in enumerate(('ED', 'JIM', 'ROY'))]; clockface10(c, 1460, 150, 72, 3)
        if t > g - .30:
            a = ease(ramp(t, g - .30, g)); e = ease(k) if k > 0 else 0; hx, hy = lerp(1500, fx + w - 20, a), lerp(1250, fy + h - 20, a); hx, hy = lerp(hx, fx - 700, e), lerp(hy, 60, e); P = [(hx, hy), (hx + 300, hy + 420), (hx + 520, hy + 1100)]; line(c, P, 112, inkk()); line(c, P, 82, Q('4A4458')); rr(c, hx - 8, hy + 8, 80, 60, 14) if False else None; disc(c, hx, hy, 46); fs(c, SKJ10, 13)
def paperlight(c, x, y, r, t, sw=0.0, a=1.0): X = x + r * .5 * sw; glow(c, X, y - r * .16 * sw * sw, r * 2.0, rgb('FFD27A'), .80 * a); glow(c, X, y - r * .16 * sw * sw, r * .85, rgb('FFF3CF'), .95 * a)
def x_boy(c, t, u, d):
    """He was standing right there."""
    k = ease(u / d); fx, fy, w = 120, 70, 980; q = A('n5d', 13)
    with light_('car10', .84), Look(c, lerp(900, 985, k), lerp(520, 545, k), lerp(1.0, 1.10, k), box=(0, 0, 2000, 1200)):
        wall52(c); mar52(c, fx, fy, w, t); bx, by = box10(29, 5, w); paperlight(c, fx + bx, fy + by, 74, t, math.sin(t * 3.4), ease(ramp(t, S0('n5d') + 4.3, q + .5)))
        x, y, r = 1420, 470, 165; glow(c, x, 760, 460, SUN, .42 * flick(t)); b10(c, 'kidgus', x, y, r, t, hands=((-.52, 2.24), (.52, 2.24)), bends=(1, -1), mood='calm' if t < q else 'worry' if t < A('n5d', 19) else 'sad', look=(.1, .6) if t < q - .1 else (-1.0, .35) if t < A('n5d', 18) else (0, .9), blink=bl(t)); roll10(c, x, y + 2.28 * r, 200, t, candle=1, steam=.0)
def gusland(c, t, opening=None):
    """Behind the page: the end of the platform, late at night."""
    c.rectangle(-900, -500, 4200, 2600); fl8(c, '27305E'); c.save(); vgrad(c, tuple(zip((0, .4, .75, 1), OC['dep10']['sky'])), 0, 760); c.restore(); stars10(c, .8); hills10(c, 'dep10', 720, 40, 5, '2B3566'); depot10(c, 1420, 878, 1.05, 330, lit=1.0); c.rectangle(-60, 878, 2100, 400); fl8(c, 'A8A0BE'); line(c, [(-60, 878), (2100, 878)], 9, inkk()); [line(c, [(x, 882), (x - 60, 1100)], 4, inkk(), .25) for x in range(60, 2200, 190)]
HANDNUM = {29: 1, 30: 1, 31: 1, 32: 1, 33: 1}
def gusnight10(c, t, light=(0, .10), gx=1085, hand=(930, 781), pencil=True, mood='worry', look=(-1.0, .3), blink=0.0, a=1.0, second=None, page=True, face=None):
    """Gus by the big page, with one hand on the corner."""
    def ex(c, q):
        if second: bx, by = box10(33, 1, 860); glow(c, bx + second[0] * q, by + second[1] * q, q * .3, rgb(MOONL), .9); disc(c, bx + second[0] * q, by + second[1] * q, q * .035); fillc(c, (1, 1, 1))
    if page: bigpage10(c, t, 70, 150, 860, light=(light[0], light[1], 33, a), dark=.34, xs=28, hand=HANDNUM, extra=ex)
    vigil10(c, 1290, 1012, 1.0, t, lamp=1.0); s = 560; sy = 1012 - .56 * s; r = p10(c, 'gus', gx, 1012, s, t, facing=-1, hands=((.17, -.02) if pencil else (.15, .19), ((hand[0] - gx) / s, (hand[1] - sy) / s)), mood=mood, look=look, blink=blink, **(face or {})); (pencil10(c, r['sh'][0] + .17 * s + 8, r['sh'][1] - .02 * s + 26, 150, .5 + .02 * math.sin(t * 27)) if pencil else None); return r
def x_yes(c, t, u, d):
    """He is not going to turn this one."""
    with light_('dep10', .96), Look(c, eas(u, d, 960, 900), eas(u, d, 560, 620), eas(u, d, 1.04, 1.26), box=(0, 0, W, 1110)): gusland(c, t); gusnight10(c, t, hand=(930 + 2.5 * math.sin(t * 27), 775 + 2 * math.sin(t * 33)), mood='worry' if t < A('n5d', 31) else 'sad', blink=bl(t, 1))
    screen(c, 1240, 700, 700, 'FFD890', .16)
# ---------------- one little light ----------------
def outpage10(c, t, day, cx, cy, w, dark=.62, lights=()):
    """The page from the outside, so near that the box of `day` fills the picture; its middle is at (cx, cy). lights: (dx, dy, size, colour, strength) in boxes."""
    q = w / 7; bx, by = box10(day, 1, w); X, Y = cx - bx, cy - by; c.rectangle(0, 0, W, H); fillc(c, PN('D9C3A0', dark)); page10(c, X, Y, w, t, xs=28, dark=dark, hand=HANDNUM, shadow=False, hole=False)
    for dx, dy, s, col, a in lights: x, y = cx + dx * q, cy + dy * q; glow(c, x, y, s * q * 9, rgb(col), .50 * a); glow(c, x, y, s * q * 3.2, rgb(col), .85 * a); disc(c, x, y, s * q * .62); fillc(c, (1, 1, .95), a)
def x_little(c, t, u, d):
    """The whole train, and then where it is."""
    k = ease(clamp(u / (d - .7))) ; z = math.exp(lerp(math.log(5.0), math.log(.50), k)); a = ease(ramp(z, 1.7, .95)) if False else ease(clamp((1.55 - z) / .75))
    def inside(c):
        c.set_source_rgb(*rgb('04050E')); c.paint(); glow(c, 960, 520, 1150, rgb('1B2350'), .62)
        with Look(c, lerp(960, 960, k), lerp(588, 540, k), z):
            glow(c, 930, 590, 170, rgb('FFD98A'), .42); line(c, [(520, 612), (1440, 612)], 1.4, rgb('6A7096'), .7); train10(c, 1080, 611, .20, t, 0, beam=.4, lit=lambda i, j: .9 if i == 4 else .15, cars=('sleep', 'diner', 'coach'), frost=.4)
            with light_('lamp10', .95): p10(c, 'jim', 1108, 616, 68, t, facing=-1, hands=((.15, .19), (-.19, .12)), mood='calm'); hero(c, 1136, 616, 64, facing=-1, mood='calm')
            glow(c, 1096, 594, 60, SUN, .75); [(glow(c, x, 596, 26, SUN, .9), disc(c, x, 595, 2.6), fillc(c, SUN_L)) for x in (1095, 1150)]
            [(line(c, [(960 + sx * 760, 160), (960 + sx * 760, 1060)], 7, rgb('8A92C4'), .5)) for sx in (-1, 1)]; [line(c, [(-600, y), (2520, y)], 7, rgb('8A92C4'), .5) for y in (160, 1060)]
    if a < 1: inside(c)
    if a > 0: q = 1520 * z; group(c, a, lambda c: outpage10(c, t, 33, lerp(960, 960, k), 540 + (610 - 540) * z * .5, q * 7, .62, [(.02, .02, .040 / max(.32, z) * .55, 'FFD98A', 1)]))
MSTEP = (A('n5e', 11), A('n5e', 22) - .15, A('n5e', 27) + .1, A('n5e', 30))
def x_mile(c, t, u, d):
    """Next to the train nobody can see it. A mile back, where it is dark, everybody can."""
    a, b, e, g = MSTEP; k = ease(ramp(t, b, e + .35)); wv = math.sin(2 * math.pi * (t - a) / 1.05); X = lerp(.25, -.36, k); up = .055 * wv; tx = .30
    cx = 960; outpage10(c, t, 33, cx, 520, 8400, .66, [(tx, .10, .042, 'FFD98A', 1), (X, .10 - up, lerp(.012, .017, k), MOONL, lerp(.55, 1, k))]); q = 1200
    if t < b + .1: kk = popt(t, A('n5e', 15) - .1) * (1 - ramp(t, b - .15, b + .05)); label10(c, '?', cx + .25 * q, 520 - .16 * q, 110, kk, SUN)
    if k > .03: y = 520 + .235 * q; x0, x1 = cx + X * q, cx + (tx - .03) * q; line(c, [(x0, y), (x1, y)], 9, PAPER, .9); [line(c, [(x, y - 20), (x, y + 20)], 9, PAPER, .9) for x in (x0, x1)]; label10(c, '1 MILE', (x0 + x1) / 2, y, 58, popt(t, A('n5e', 26) - .1), SUN)
    if t > g - .1: kk = popt(t, g - .1); text(c, 'YES', cx + (X - .165) * q, 520 + .13 * q, 92 * kk, rgb('BFF5C8'), stroke=11)
def outline10(c, x, y, s, t, a=1.0):
    """Whoever it is going to be: a dashed line with a lantern."""
    c.save(); c.set_line_width(s * .020); c.set_dash([s * .050, s * .034], t * 14); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*rgb(MOONL), a); disc(c, x, y - s * .80, s * .175); c.stroke(); sv(c, f'M{x - s * .10} {y - s * .60} C{x - s * .16} {y - s * .45} {x - s * .14} {y - s * .30} {x - s * .12} {y - s * .02} L{x + s * .12} {y - s * .02} C{x + s * .14} {y - s * .30} {x + s * .16} {y - s * .45} {x + s * .10} {y - s * .60} Z'); c.stroke(); line_ = [(x + s * .13, y - s * .48), (x + s * .24, y - s * .34)]; c.move_to(*line_[0]); c.line_to(*line_[1]); c.stroke(); c.set_dash([]); c.restore(); text(c, '?', x, y - s * .73, s * .20, rgb(MOONL))
def x_isnt(c, t, u, d):
    """Everybody is in, but for one."""
    q = A('n5e', 31) - .1; b = A('n5e', 36) - .05; k = ease(ramp(t, q + .1, q + 1.0))
    faces = {i: (lambda who: lambda c, x, y, s: h10[who](c, x, y + s * .10, s * .40, 'calm', (.8, 0), t=t))(w) for i, w in enumerate(('dad', 'wren', 'cond', 'wren', 'man', 'cond', 'dad'))} if False else None
    def th(c): car10(c, 'coach', -760, 838, 1.75, t, lit=1.0, open_=1.0); glow(c, -760 + 816 * 1.75, 660, 420, rgb('FFE0A0'), .5); outline10(c, 1420, 872, 400, t, k * (.75 + .25 * math.sin(t * 5))); lanternhand10(c, (1420 + .24 * 400, 872 - .34 * 400), 64, t, k)
    with Look(c, eas(u, d, 940, 1010), 580, eas(u, d, 1.02, 1.10), box=(-300, 0, 2400, 1130)): voidset10(c, t, th, [(420, 620, 950, .95, .95), (1500, 740, 420 * k + 10, .95, .9 * k)], None, .93, glows=[(520, 640, 520, .22)])
    label10(c, 'IN', 520, 250, 84, popt(t, q), INK, '7CE08A'); label10(c, 'NOT IN', 1430, 250, 84, popt(t, b), PAPER, 'E8354A')
def x_job(c, t, u, d):
    k = ease(ramp(u, .75, 1.15)); dark10(c, t, 960, 480, 1.0, '3A3050')
    with light_('lamp10', .97), Look(c, 960, 540, eas(u, d, 1.0, 1.06)): X, Y = 960 - 1.55 * 210, 480 + .75 * 210; backglow10(c, X, Y + 90, 150, t); b10(c, 'jim', 960, 480, 210, t, hands=((-1.55, .75), (lerp(1.0, 1.02, k), lerp(3.2, -.46, k))), bends=(-1, 1), mood='calm', talk=talk('j7', t), look=(-.2, 0), blink=bl(t, 1.2)); lanternhand10(c, (X, Y + 20), 150, t)
def x_rule(c, t, u, d):
    """Side to side."""
    a, b = S0('n5f') + .05, A('n5f', 8); e = ease(ramp(t, a, a + .15)) * (1 - ease(ramp(t, b, b + .3))); w = math.sin(2 * math.pi * (t - a) / .62) * e; dark10(c, t, 960, 480, 1.0, '3A3050')
    with light_('lamp10', .97), Look(c, 960, 540, eas(u, d, 1.0, 1.06)): bust(c, 600 + 44 * w, 480, 195, t, hands=((-1.0, 3.2), (1.0, 3.2)), mood='calm', look=(.8 + .9 * w, 0), tilt=.03 * w, blink=0); b10(c, 'jim', 1380, 480, 185, t, hands=((-1.0, 3.2), (1.0, 3.2)), mood='calm' if t < a + .7 else 'worry', look=(-.9, 0), blink=bl(t, .4)); glow(c, 960, 980, 620, SUN, .24)
def rulebook10(c, x, y, s, k1=0.0, k2=0.0, h1=0.0, h2=0.0):
    """His pocket rule book. h1, h2: the first and the second half light up; k1, k2: a mark behind them."""
    with At(c, x, y, s, -.03):
        rr(c, -700, -400, 1400, 800, 26); fs(c, '7A3A4E', 14); [(rr(c, a, -376, 672, 752, 10), fs(c, 'FFF6E0', 10)) for a in (-684, 12)]; text(c, 'BOOK', -348, -150, 110, Q('B8344A')); text(c, 'OF RULES', -348, -44, 84, Q('B8344A')); line(c, [(-560, 0), (-136, 0)], 6, Q('B8344A')); text(c, '1950', -348, 90, 76, Q('3A3558')); lantern(c, -348, 230, 110, .8)
        if h1 > .01: rr(c, 34, -222, 628, 214, 16); fillc(c, SUN, .6 * h1)
        if h2 > .01: rr(c, 34, 92, 628, 214, 16); fillc(c, SUN, .6 * h2)
        text(c, 'STAY THERE, UNTIL', 348, -286, 60, Q('8A6A5A')); [text(c, q, 56, yy, 70, Q('3A3558'), align='l') for q, yy in (('YOU STOPPED THE', -138), ('NEXT TRAIN', -46), ('SOMEBODY', 176), ('CALLS YOU BACK', 268))]; text(c, 'OR', 348, 62, 64, Q('B8344A'))
        for k, yy in ((k1, -60), (k2, 254)):
            if k > .02: P = [(520, yy - 26), (556, yy + 14), (640, yy - 92)]; line(c, partial10(P, min(1, k)), 24, rgb('3FA65A'))
def x_us(c, t, u, d):
    q = A('n5f', 13) - .1; k = out_back(clamp(u / .4), 1.0)
    with light_('lamp10', .99): dark10(c, t, 960, 480, 1.0, '4A3A50'); rulebook10(c, 960, lerp(1500, 455, k), eas(u, d, .98, 1.05), ramp(t, A('n5f', 16) + .35, A('n5f', 16) + .65), 0, ease(ramp(t, q, q + .3)), 0)
def x_done(c, t, u, d):
    """You are done."""
    a, b = A('n5f', 17), A('n5f', 20); o = T_OUT1; L1 = 1 - ramp(t, o - .10, o); dark10(c, t, 960, 480, 1.0, '3A3050');
    with Look(c, 960, 540, eas(u, d, 1.0, 1.08)):
        with light_('lamp10', .80): group(c, .55, lambda c: car10(c, 'coach', -560, 940, 2.1, t, lit=1.0))
        with light_('lamp10', lerp(.84, .97, L1)):
            X, Y = 960 + 1.70 * 205, 470 + .95 * 205; (backglow10(c, X, Y + 90, 150, t, L1) if L1 > .02 else None); b10(c, 'jim', 960, 470, 205, t, hands=((-1.0, 3.2), (1.70, .95)), bends=(1, 1), mood='calm' if t < a + .3 else 'wet', look=(-.9, 0) if t < a + .9 else (-.3, .1) if t < o else (1.0, .7), blink=bl(t, .9) if t < o else 0); lanternhand10(c, (X, Y + 20), 150, t, L1); pff10(c, X, Y + 40, 130, (t - o) / .9)
def eyes10(c, x, y, r, look=(0, 0), blink=0.0):
    for s in (-1, 1): X = x + s * r * .36; (line(c, [(X - r * .16, y), (X + r * .16, y)], r * .08, (1, 1, 1)) if blink > .5 else (oval(c, X, y, r * .20, r * .25), fillc(c, (1, 1, 1)), oval(c, X + look[0] * r * .09, y + look[1] * r * .10, r * .085, r * .105), fillc(c, INK)))
def x_got(c, t, u, d):
    """You got a light?"""
    a, b, m, e = S1('j8') + .02, T_OUT2, T_MOON, S0('j9'); up = ease(ramp(t, a, a + .26)); L2_ = 1 - ramp(t, b - .08, b); k = ease(ramp(t, m, m + .40)); hx, hy = lerp(1.05, 1.62, up), lerp(2.2, .45, up); HX_, HY_ = 610, 490; X, Y = HX_ + hx * 180, HY_ + hy * 180
    with Look(c, 960, 540, eas(u, d, 1.0, 1.07)):
        if t < b:
            dark10(c, t, 760, 480, 1.0, '3A3050')
            with light_('lamp10', .96): backglow10(c, X, Y + 80, 140, t, L2_); q = 1370 - 1.45 * 180; b10(c, 'jim', 1370, 480, 180, t, hands=((-1.45, .9), (1.0, 3.2)), bends=(-1, -1), mood='calm', talk=talk('j8', t), look=(1.0, .4) if False else (-.9, 0) if t > S0('j8') - .02 else (-.7, .9), blink=bl(t, .6)); lanternhand10(c, (q, 480 + .9 * 180 + 18), 130, t, 0); bust(c, HX_, HY_, 180, t, hands=((-1.0, 3.2), (hx, hy)), bends=(1, 1), mood='calm' if up < .5 else 'smug', look=(.9, 0), blink=0); lanternhand10(c, (X, Y + 18), 140, t, L2_)
        else:
            c.set_source_rgb(*rgb('02030A')); c.paint(); v = t - b
            if k < 1: eyes10(c, HX_, 500, 180, (.8, .5) if v < .22 else (0, 0), 1.0 if .24 < v < .32 else 0); eyes10(c, 1370, 490, 180, (-.8, 0), 1.0 if .10 < v < .18 else 0)
            if k > 0:
                def lit(c):
                    dark10(c, t, 700, 480, 1.0, '2A3468'); moonl10(c, HX_, HY_, 180, 1.0)
                    with light_('cold10', .99): b10(c, 'jim', 1370, 480, 180, t, hands=((-1.45, .9), (1.0, 3.2)), bends=(-1, -1), mood='wide' if t < e - .10 else 'happy', talk=talk('j9', t), look=(-.9, -.1), blink=0); lanternhand10(c, (1370 - 1.45 * 180, 480 + .9 * 180 + 18), 130, t, 0)
                    head_look = (.2, .9) if t < e - .25 else (.9, 0); bust(c, HX_, HY_, 180, t, hands=((-1.0, 3.2), (1.62, .45)), bends=(1, 1), mood='calm' if t < e - .25 else 'smug', look=(.9, .4) if t < m + .35 else (0, -1.0) if t < e - .10 else (.9, 0), blink=0); lanternhand10(c, (HX_ + 1.62 * 180, HY_ + .45 * 180 + 18), 140, t, 0); screen(c, HX_, HY_, 620, MOONL, .20)
                group(c, k, lit)
            (pff10(c, X, Y + 40, 120, v / 1.0) if k > .2 else None)
def winheads(t, L_, look=(-.8, 0)): return {i: (lambda who, md: lambda c, x, y, s: h10[who](c, x, y - s * .28 + 0 * t, s * .40, mood=md, look=look, blink=bl(t, i), t=t))(who, md) for i, (who, md) in L_.items()}
def x_walk(c, t, u, d):
    """So he walks."""
    v = ease(clamp(u / .5)); x = 1330 - 330 * max(0, u - .25); cx = lerp(1210, x + 210, ease(ramp(u, .3, 1.8))); p = t * 9.2; z = lerp(1.16, 1.0, ease(u / d))
    def th(c): train10(c, 6560, 838, 1.02, t, 0, lit=lambda i, j: 1.0 if i in (0, 1) else .3, beam=0, who={'obs': winheads(t, {1: ('jim', 'wet'), 2: ('cond', 'calm'), 3: ('wren', 'worry')})}); moonl10(c, x, 868 - .75 * 380, 380 * .185); hero(c, x, 868, 380, feet=((-.13 * math.cos(p), -.05 * max(0, math.sin(p))), (.13 * math.cos(p), -.05 * max(0, -math.sin(p)))), hands=((.13 * math.cos(p) * .8, .17), (-.13 * math.cos(p) * .8, .17)), facing=-1, mood='calm', look=(-.9, .1), halo=True, blink=bl(t, 1.7), lean=-.04)
    with Look(c, cx, 590, z, box=(-1400, 0, 2600, 1140)): voidset10(c, t, th, [(x, 640, 470, .95, .90), (1850, 660, 760, .8, .96)], None, .94, tod='cold10', glows=[(1800, 660, 640, .20)]); screen(c, x, 640, 420, MOONL, .16)
def tail10(c, x, y, s, t, a=1.0):
    """The end of the train, very far away."""
    glow(c, x, y - s * .4, s * 3.2, rgb('FFD98A'), .55 * a); rr(c, x - s * .5, y - s, s, s * .92, s * .28); fillc(c, 'B8344A', a); rr(c, x - s * .34, y - s * .80, s * .68, s * .36, s * .10); fillc(c, 'FFE9A8', a); [(glow(c, x + k * s * .38, y - s * .24, s * .34, rgb('FF4A4A'), .9 * a), disc(c, x + k * s * .38, y - s * .24, s * .07), fillc(c, 'FF8A7A', a)) for k in (-1, 1)]
def x_turn(c, t, u, d):
    """He turns around, and it is still up there."""
    q = A('n5g', 14) - .02; k = clamp((t - q) / .42); sx = math.cos(math.pi * k); a = ease(ramp(t, q + .15, q + .8)); z = eas(u, d, 1.0, 1.05)
    with Look(c, 960, 540, z):
        cabrails10(c, t, 0, 560, cx=1090, far=6.2, bright=.42); c.save(); c.translate(0, 0); glow(c, 1000, 380, 1100, rgb('1B2350'), .62); c.restore(); tail10(c, 1090, 586, 40, t); group(c, a, lambda c: pencilsky10(c, None, 99, t, 1090, 250, 158, 1.0, False, 1.0, rows=WRITE2[2], a_=1) if False else farsky(c, t, WRITE2, x=1090, y=250, size=150))
        x, y, r = 470, 610, 165; c.save(); c.translate(x, 0); c.scale(max(.03, abs(sx)), 1); c.translate(-x, 0)
        if sx > 0: moonl10(c, x, y, r); (lambda: None)();
        if sx > 0:
            with light_('cold10', .97): bust(c, x, y + 8 * abs(math.sin(u * 8)) * (k <= 0), r, t, hands=((-1.0, 3.2), (1.0, 3.2)), mood='calm', look=(-.4, .5) if k <= 0 else (.9, 0), blink=bl(t, .5))
        else: himback10(c, x, y, r, t, tilt=.05 * ease(ramp(t, q + .5, q + 1.2)))
        c.restore(); screen(c, x, y, 520, MOONL, .14)
def x_true(c, t, u, d):
    """The biggest lie he ever told with his head."""
    n = nod10(t); q = A('n5h', 2); dark10(c, t, 960, 480 + 60 * n, 1.0, '2A3468'); cl = ramp(t, NODS[0] - .15, NODS[0] + .15) * (1 - ramp(t, NODS[0] + .70, NODS[0] + .95))
    with Look(c, 960, 540, eas(u, d, 1.0, 1.10)):
        farsky(c, t, WRITE2, x=960, y=70, size=120, a=.0 if True else 1); moonl10(c, 960, 490 + 92 * n, 235, 1.0); bust(c, 960, 490 + 92 * n, 235, t, hands=((-1.0, 3.2), (1.0, 3.2)), mood='calm' if t < q + .6 else 'sad', look=(.5, -1.0) if t < q - .1 else (-.7, .4) if t < q + 1.1 else (.4, -.9), blink=1.0 if cl > .5 else bl(t, 2.2) if t < q else 0, tilt=0)
def x_nodfar(c, t, u, d):
    """On the other side: the one little light goes down, and up."""
    n = nod10(t); m = NODS[1] + .55
    with light_('dep10', .97), Look(c, 960, 540, eas(u, d, 1.0, 1.04)):
        gusland(c, t); w = 3000; q = w / 7; bx, by = box10(33, 1, w); cx, cy = 560, 470; page10(c, cx - bx, cy - by, w, t, xs=28, dark=.40, hand=HANDNUM, shadow=True, hole=False)
        for dx, dy, s, col in ((.27, .16, 26, 'FFD98A'), (-.22, .02 + .17 * n, 17, MOONL)): X, Y = cx + dx * q, cy + dy * q; glow(c, X, Y, s * 7, rgb(col), .6); glow(c, X, Y, s * 2.8, rgb(col), .9); disc(c, X, Y, s * .55); fillc(c, (1, 1, 1))
        glow(c, 1500, 760, 620, rgb('FFD890'), .22); b10(c, 'gus', 1440, 470, 200, t, hands=((-1.0, 3.2), (1.0, 3.2)), mood='worry' if t < m else 'wet', look=(-1.0, .25 + .4 * n), blink=0)
def x_corner(c, t, u, d):
    """By the corner."""
    a = T_TURN - .55; k = ease(ramp(t, T_TURN - .02, S1('n5i') + .35)); P0 = (930, 781); P1 = (lerp(930, 800, k), lerp(781, 610, k)); hd = P1 if k > .003 else (lerp(1010, 930, ease(ramp(t, a, a + .4))), lerp(860, 781, ease(ramp(t, a, a + .4))))
    def fr(c): gusland(c, t); bigpage10(c, t, 70, 150, 860, light=(.12, .10, 33, 1), dark=.34, xs=28, hand=HANDNUM, extra=lambda c, q: (lambda b: (glow(c, b[0] - .30 * q, b[1] + .10 * q, q * .30, rgb(MOONL), .9), disc(c, b[0] - .30 * q, b[1] + .10 * q, q * .035), fillc(c, (1, 1, 1))))(box10(33, 1, 860)))
    def bk(c): gusland(c, t); bigpage10(c, t, 70, 150, 860, dark=.34, xs=28); rr(c, 70, 150, 860, 631, 6); c.set_source_rgb(*rgb('05060F')); c.fill(); glow(c, 860, 700, 420, rgb('FFE9A8'), .95); poly(c, [(700, 640), (1900, 900), (1900, 1300), (700, 760)]); fillc(c, 'FFE9A8', .30 * k)
    with light_('dep10', .97), Look(c, lerp(900, 960, ease(u / d)), eas(u, d, 600, 620), eas(u, d, 1.12, 1.34), box=(0, 0, W, 1110)):
        (peel10(c, fr, bk, P0, P1, page=((70, 150), (930, 150), (930, 781), (70, 781)), lines=False) if k > .003 else fr(c)) if k <= .003 else (bk(c), c.save(), c.rectangle(0, 0, W, 150), c.rectangle(0, 0, 70, H), c.clip(), fr(c), c.restore(), peel10(c, fr, lambda c: None, P0, P1, page=((40, 60), (930, 60), (930, 781), (40, 781)), lines=False)); gusnight10(c, t, hand=(hd[0] + 2 * math.sin(t * 27), hd[1] + 2 * math.sin(t * 33)), pencil=False, mood='grim' if t < T_TURN + .5 else 'wet', look=(-1.0, .3), page=False, gx=1085)
    screen(c, 1240, 700, 700, 'FFD890', .14)
# ---------------- the page goes up ----------------
def march10(c, t, train=None, dx=0.0, front=True, gold=1.0, platform=True, bakery=True):
    """The other side: the first of March. The rail lies at y 838."""
    sunrise10(c, t, 1240, 620, 150, gold); hills10(c, 'dawn10', 640, 46, 5, 'B9C07A'); hills10(c, 'dawn10', 720, 34, 9, '9AB06E'); c.rectangle(-900, 740, 4200, 700); fl8(c, '9AB06E'); depot10(c, 1330 - dx, 800, 1.0); (bakery10(c, 1800 - dx, 800, .95, t) if bakery else None); track10(c, 838, t, 0, 'A88A6E', 'C9CDE0', -900, 3300, ballast='C9B79E'); (train(c) if train else None)
    if platform: c.rectangle(-900, 878, 4200, 500); fl8(c, 'D9C6A8'); line(c, [(-900, 878), (3300, 878)], 9, inkk()); [line(c, [(x, 882), (x - 70, 1200)], 4, inkk(), .20) for x in range(-800, 3300, 190)]
def voidfront(c, t, nose=NOSE, v=0.0, s=1.62, gold=0.0, lit=1.0):
    def th(c): train10(c, nose, 838, s, t, v, beam=.35, lit=lit, cars=('coach', 'bag'))
    voidset10(c, t, th, [(nose - 330, 560, 1000, .95, .92), (1700, 860, 1900 * gold + 10, .85, .98 * gold)], None, .93); (screen(c, 1920, 980, 1900 * gold, 'FFD27A', .80 * gold) if gold > .02 else None)
def x_gold(c, t, u, d):
    """The corner of everything."""
    k = ease(u / d); p1 = (lerp(1880, 1290, k), lerp(1050, 560, k))
    with light_('dawn10'): peel10(c, lambda c: voidfront(c, t, gold=.35 + .65 * k), lambda c: march10(c, t, None), (W, H), p1, paper='FFF0D0')
    screen(c, 1920, 1080, 1100, 'FFE08A', .30 * k)
def x_moving(c, t, u, d):
    """Folks. We are moving."""
    m = A('c3', 3) - .15; sw = 8 * math.sin(t * 5.2) * ease(ramp(t, m, m + .3)); jolt = 22 * math.exp(-max(0, t - m) / .18) * (t > m)
    with light_('dawn10', .98), Look(c, 960 + sw * .4, 575 + .6 * abs(sw) + jolt * .4, eas(u, d, 1.04, 1.10), box=(-200, 0, 2240, 1200)):
        lounge10(c, t, viewland10('dep10', 0, t, 'gold'), 1.0, 4, x0=-320); [blankhead10(c, x + sw * f, y - (26 * abs(math.sin(t * 9 + i)) if t > m else 0), 96, i, t) for i, (x, y, f) in enumerate(((160, 650, .5), (1760, 650, .5), (400, 620, .7), (1540, 620, .7)))]
        b10(c, 'dad', 330, 760, 104, t, tilt=.20 + .02 * sw, talk=.4, pillow=0, hands=((-1.0, 3.2), (1.0, 3.2))) if False else None
        b10(c, 'wren', 640 + sw, 600 - (22 * abs(math.sin(t * 9)) if t > m else 0), 118, t, hands=((-1.3, -.9), (1.3, -.9)) if t > m else ((-1.0, 3.2), (1.0, 3.2)), bends=(-1, 1) if t > m else (1, -1), mood='laugh' if t > m else 'wide', look=(.6, 0), pencil=0); b10(c, 'jim', 1290 + sw, 560, 130, t, hands=((-1.0, 3.2), (1.0, 3.2)), mood='wide' if t < m else 'wet', look=(.9, -.2), blink=0); b10(c, 'cond', 960 + sw * 1.2, 470, 140, t, hands=((-1.0, 3.2), (1.0, 3.2)), mood='calm' if t < m else 'happy', talk=talk('c3', t), look=(0, 0), blink=bl(t))
    screen(c, 960, 300, 1100, 'FFE08A', .25)
T_PAGE = S1('c3') + .82
def x_page(c, t, u, d):
    """The night is a sheet of paper, and the train drives off its edge."""
    k = ease(clamp(u / (d - .15))); p1 = (lerp(1290, -2500, k), lerp(560, -1250, k)); nx = lerp(760, 2150, clamp(u / d) ** 1.35); v = 7
    tr = lambda c: train10(c, nx, 838, 1.30, t, v, beam=.3, lit=1.0, cars=('coach', 'diner', 'sleep'))
    def fr(c): voidset10(c, t, tr, [(nx - 700, 560, 1300, .95, .92), (1500, 900, 1500, .95, .95)], None, .93); screen(c, 1920, 1080, 1500, 'FFD27A', .60)
    with light_('dawn10'): peel10(c, fr, lambda c: march10(c, t, tr), (W, H), p1, paper='FFF0D0')
def gap10(c, t, k, x=1400, y=640, s=1.0, train=1.0, who=False):
    """From far away: a corner of the night is up, and behind it is a platform."""
    if k < .01: return
    w, h = 560 * s, 420 * s; P = [(x + w * .5, y + h * .5), (x + w * .5, y + h * .5 - h * k), (x + w * .5 - w * k * 1.02, y + h * .5)]
    glow(c, x + w * .30, y + h * .3, 900 * k, rgb('FFD27A'), .62); poly(c, [(x + w * .5 - w * k, y + h * .5), (x + w * .5, y + h * .5), (x + w * .1, y + h * .5 + 330), (x - w * 2.0 * k, y + h * .5 + 330)]); fillc(c, 'FFD98A', .22 * k)
    c.save(); poly(c, P); c.clip()
    with light_('dawn10'), At(c, x + w * .16, y + h * .28, .40 * s): c.translate(-1250, -838); march10(c, t, lambda c: train10(c, 1090 * train + 100, 838, .8, t, 0, beam=0, cars=('coach', 'diner'))); (p10(c, 'gus', 1240, 1000, 330, t, facing=-1, mood='calm', hands=((.15, .19), (-.16, .05))) if who else None)
    c.restore(); a, b = P[1], P[2]; m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); n = (-(b[1] - a[1]), b[0] - a[0]); L_ = math.hypot(*n) + .01; n = (n[0] / L_, n[1] / L_); n = n if n[0] < 0 else (-n[0], -n[1]); q = 200 * s * k; tip = (m[0] + n[0] * q * 1.1, m[1] + n[1] * q * 1.1)
    sv(c, f'M{a[0]} {a[1]} C{a[0] - 30 * s} {a[1] + 10 * s} {tip[0] + 40 * s} {tip[1] - 60 * s} {tip[0]} {tip[1]} C{tip[0] + 60 * s} {tip[1] + 30 * s} {b[0] - 10 * s} {b[1] - 30 * s} {b[0]} {b[1]} Z'); g = cairo.LinearGradient(m[0], m[1], tip[0], tip[1]); g.add_color_stop_rgb(0, *rgb('B98A5A')); g.add_color_stop_rgb(.35, *rgb('FFF6DC')); g.add_color_stop_rgb(1, *rgb('D9C6A0')); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7 * s); c.stroke()
def x_see(c, t, u, d):
    """All the way from back here."""
    k = lerp(.80, 1.0, ease(u / d)); c.set_source_rgb(*rgb('04050E')); c.paint(); glow(c, 760, 480, 1150, rgb('1B2350'), .62)
    with Look(c, 960, 540, eas(u, d, 1.0, 1.05)):
        c.rectangle(-60, 850, W + 120, 400); g = cairo.LinearGradient(300, 0, 1700, 0); g.add_color_stop_rgb(0, *rgb('1A1D38')); g.add_color_stop_rgb(1, *rgb('6A5A56')); c.set_source(g); c.fill(); line(c, [(-60, 850), (W + 60, 850)], 8, INK); track10(c, 846, t, 0, '4A4058', '8A8AA8', -60, 1980); gap10(c, t, k, 1480, 640, 1.0, train=ease(ramp(u, 0, d)) * .6 + .5); himback10(c, 470, 610, 150, t, tilt=.05); screen(c, 470, 610, 420, MOONL, .12)
def x_man(c, t, u, d):
    """A platform, an old man, and a cinnamon roll."""
    q = A('n5j', 18) - .25; k = ease(ramp(t, q, q + 1.0)); nx = lerp(900, 1240, out_cubic(clamp(u / 1.7)))
    with light_('dawn10'), Look(c, lerp(1100, 1258, k), lerp(600, 742, k), lerp(1.12, 2.05, k), box=(0, 0, W, 1160)):
        march10(c, t, lambda c: train10(c, nx, 838, .80, t, 6 * (1 - clamp(u / 1.7)), beam=0, cars=('coach', 'diner', 'sleep')), dx=-40); s = 520; r = p10(c, 'gus', 1250, 1010, s, t, facing=-1, hands=((.07, .165), (-.07, .165)), mood='worry' if t < q else 'soft', look=(-1.0, -.1) if t < q + .7 else (-.2, .8), blink=bl(t, .8)); roll10(c, 1250, r['sh'][1] + .180 * s, 104, t, candle=1, steam=0, ice=.8)
def x_late(c, t, u, d):
    """You are late. You got big."""
    q = S1('g1') + .30; k = ease(ramp(t, q, q + .55)); tj = S0('j10')
    with light_('dawn10', .98), Look(c, lerp(1290, 700, k), lerp(540, 520, k), 1.14, box=(0, 0, W, 1100)):
        march10(c, t, None, bakery=False, platform=False); X = -760; car10(c, 'coach', X, 1010, 2.6, t, lit=1.0, open_=1.0); c.rectangle(-60, 1000, W + 120, 200); fl8(c, 'D9C6A8') if False else None
        b10(c, 'jim', 640, 440, 172, t, hands=((-1.0, 3.2), (1.0, 3.2)), mood='wet' if t < tj - .1 else 'happy' if t > S1('j10') + .1 else 'wet', talk=talk('j10', t), look=(.9, .1), blink=bl(t, .3)); x, y, rr_ = 1330, 520, 172; b10(c, 'gus', x, y, rr_, t, hands=((-.48, 2.10), (.48, 2.10)), bends=(1, -1), mood='wet', talk=talk('g1', t), look=(-.9, -.35), blink=bl(t, 1.1)); roll10(c, x, y + 2.14 * rr_, 186, t, candle=1, steam=0, ice=.8)
def x_hug(c, t, u, d):
    k = out_cubic(clamp(u / .45)); sq = 1 + .03 * math.sin(min(1, u / .6) * math.pi); sway = .02 * math.sin(u * 3)
    with light_('dawn10'), Look(c, 960, eas(u, d, 610, 590), eas(u, d, 1.12, 1.24), box=(0, 0, W, 1100)):
        march10(c, t, lambda c: train10(c, 2100, 838, 1.25, t, 0, beam=0, cars=('coach', 'diner')), bakery=False); vigil10(c, 1340, 1012, 1.0, t, lamp=0, roll=1.0, pot=1)
        r1 = p10(c, 'jim', lerp(760, 905, k), 1012, 620 * sq, t, facing=1, hands=((.22, .10), (.02, .19)), lean=.10 * k + sway, mood='happy', look=(.5, .2), tilt=.10 * k); r2 = p10(c, 'gus', lerp(1190, 1050, k), 1012, 560 * sq, t, facing=-1, hands=((-.24, -.02), (-.20, .10)), lean=-.12 * k + sway, mood='happy' if k < .8 else 'wet' if False else 'happy', look=(-.4, .2), tilt=-.12 * k)
        if k > .7: a = (r1['sh'][0] + 6, r1['sh'][1] + 40); h = (r2['sh'][0] + 34, r2['sh'][1] + 84); line(c, [a, (a[0] + 60, a[1] + 60), h], 54, inkk()); line(c, [a, (a[0] + 60, a[1] + 60), h], 31, Q('3A4668')); disc(c, *h, 23); fs(c, SKJ10, 11)
    screen(c, 960, 500, 900, 'FFE08A', .18)
def x_down(c, t, u, d):
    """And then, the page comes down."""
    k = 1 - ramp(t, T_SHUT, T_LAND) ** 1.7; g = clamp(k); sh = 10 * math.exp(-max(0, t - T_LAND) / .15) * (t > T_LAND); c.set_source_rgb(*rgb('04050E')); c.paint(); glow(c, 760, 480, 1150, rgb('1B2350'), .62)
    with Look(c, 960, 540 + sh * noise(t * 9), eas(u, d, 1.05, 1.0)):
        c.rectangle(-60, 850, W + 120, 400); gr = cairo.LinearGradient(300, 0, 1700, 0); gr.add_color_stop_rgb(0, *rgb('1A1D38')); gr.add_color_stop_rgb(1, *mix(rgb('0C0E22'), rgb('6A5A56'), g)); c.set_source(gr); c.fill(); line(c, [(-60, 850), (W + 60, 850)], 8, INK); track10(c, 846, t, 0, '4A4058', '8A8AA8', -60, 1980); gap10(c, t, g, 1480, 640, 1.0, train=1.1);
        if t > T_LAND: [line(c, [(1500 - 700 * v - 80 * i, 850), (1420 - 700 * v - 80 * i, 846)], 6, rgb('8A92C4'), .5 * (1 - v)) for v in [clamp((t - T_LAND) / .8)] for i in range(4) if v < 1]
        if g < 1: night(c, .55 * (1 - g), [(470, 640, 640, .95, 1)], (.012, .016, .045))
        himback10(c, 470, 610, 150, t, tilt=.05 * g); screen(c, 470, 610, 420, MOONL, .12)
FACTS = [(A('n5e', 25), A('n5e', 30) + .2, 'Railroad operating rules')]
SHOTS_E = [(CS[5], x_card), (A('n5a', 2) - .12, x_shout), (A('n5a', 8) - .14, x_light), (A('n5a', 18) - .14, x_taught), (A('n5a', 32) - .12, x_head), (S0('n5b') - .14, x_up), (379.78, x_wait), (A('n5b', 9) - .10, x_rain), (T_SPLASH - .03, x_drop), (S0('n5c') - .14, x_in), (S0('n5d') - .14, x_1952), (A('n5d', 9) - .14, x_boy), (A('n5d', 23) - .14, x_yes), (S0('n5e') - .14, x_little), (A('n5e', 11) - .14, x_mile), (A('n5e', 31) - .14, x_isnt), (S0('j7') - .12, x_job), (S0('n5f') - .14, x_rule), (A('n5f', 9) - .14, x_us), (A('n5f', 17) - .12, x_done), (S0('j8') - .10, x_got), (S0('n5g') - .14, x_walk), (A('n5g', 11) - .14, x_turn), (S0('n5h') - .14, x_true), (NODS[1] - .06, x_nodfar), (S0('n5i') - .14, x_corner), (S1('n5i') + .14, x_gold), (S0('c3') - .14, x_moving), (T_PAGE, x_page), (S0('n5j') - .14, x_see), (A('n5j', 11) - .14, x_man), (S0('g1') - .12, x_late), (S1('j10') + .30, x_hug), (S0('n5k') - .14, x_down)]
