"""Long 10, part 6: nobody else is on February 33. Four long ones. And then it is the first of March, twelve past six, and why the ticket was four dollars."""
from L10_e import *
from follow import subscribe_card
NOHUD = {'y_half', 'y_faint', 'y_count', 'm_pic', 'm_sub', 'm_ticket', 'm_s', 'm_gus', 'm_early', 'm_good', 'm_four', 'm_next', 'm_last', 'm_board'}
SILVER = 'E6EEFF'
# ---------------- alone ----------------
def blast(t, i): return (t - WHIS[i]) / WLEN
def bars10(c, x, y, t, k=1.0):
    """Four long ones: the empty places that Jim has been keeping, and now they fill."""
    for i in range(4):
        v = blast(t, i); on = 0 < v < 1; X = x + 200 * (i - 1.5); s = k * (1 + .10 * math.sin(math.pi * clamp(v)) * on)
        if s < .03: continue
        with At(c, X, y, s):
            if on: glow(c, 0, 0, 190, SUN, .55)
            rr(c, -84, -26, 168, 52, 26); c.set_source_rgba(1, 1, 1, .14); c.fill_preserve(); c.set_source_rgb(*SUN); c.set_line_width(9); (c.set_dash([20, 14]) if v < 1 else None); c.stroke(); c.set_dash([])
            if v > 0: c.save(); rr(c, -84, -26, 168, 52, 26); c.clip(); c.rectangle(-84, -30, 168 * clamp(v), 60); fillc(c, SUN); c.restore()
def rings10(c, x, y, t, a=1.0, sp=620, n=6, w=13):
    """What a whistle does to a night where nothing else is."""
    for i in range(4):
        v = t - WHIS[i]
        if not 0 < v < WLEN + 2.4: continue
        for j in range(n):
            if .20 * j > WLEN: continue
            r = (v - .20 * j) * sp + 30
            if r < 40: continue
            c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(*rgb('FFE3A0'), a * .55 * clamp(1 - r / 1700)); c.set_line_width(w * (1 + r / 1400)); c.stroke()
def alone10(c, t, x, s, him, hole=1.0, edge=None, extra=(), tod='cold10'):
    """He, his own light, rails, and nothing."""
    def th(c): moonl10(c, x, 868 - .75 * s, s * .185); him(c)
    voidset10(c, t, th, [(x, 868 - .5 * s, 1.7 * s * hole, .95, .95), (x, 868 - .55 * s, .78 * s, .6, .96)] + list(extra), edge, .955, tod=tod); screen(c, x, 868 - .6 * s, 1.5 * s, MOONL, .16)
def sit10(c, x, y, s, t, **k): return hero(c, x, y - .02 * s, s, crouch=1.05, feet=((.15, .02), (.23, .02)), hands=((-.04, .20), (.13, .13)), halo=True, **k)
def y_quiet(c, t, u, d):
    """It is very quiet."""
    k = ease(clamp(u / (d - .4))); z = math.exp(lerp(math.log(2.1), math.log(.58), k)); a, b = A('n6a', 2), A('n6a', 6); L_ = (-1.0, 0) if a < t < a + .9 else (1.0, 0) if a + 1.1 < t < a + 2.0 else (.1, .3)
    with Look(c, 960, lerp(720, 610, k), z): alone10(c, t, 960, 330, lambda c: sit10(c, 960, 838, 330, t, mood='calm' if t < b else 'sad', look=L_, blink=bl(t, .6)), extra=[(960, 860, 900 * k + 10, .95, .30)])
def y_next(c, t, u, d):
    """The rails, all the way to where they stop."""
    E = 6200; k = ease(clamp((u - .10) / 1.35)); cx = lerp(1000, E - 330, k)
    def th(c): moonl10(c, 900, 868 - .75 * 330, 330 * .185); sit10(c, 900, 838, 330, t, mood='calm', look=(1.0, 0))
    v = 4 * k * (1 - k)
    with Look(c, cx, 590, 1.05): voidset10(c, t, th, [(900, 700, 560, .95, .95), (cx + 100, 800, 760, .95, .50 + .42 * k)], E, .955, tod='cold10')
    if v > .1: [line(c, [(R_.uniform(-200, W), y), (R_.uniform(200, W + 300), y)], 5, rgb('8A92C4'), .22 * v) for R_ in [random.Random(int(t * 30))] for y in [R_.uniform(500, 1000) for _ in range(9)]]
    if k > .9:
        for i in range(6): w = (u * .5 + i * .37) % 1.0; (c.save(), c.translate(960 + 420 + 24 * i, 850 + 560 * w), c.rotate(u * 2 + i), c.rectangle(-9, -7, 18, 14), fillc(c, 'E9DFC9', .6 * (1 - w)), c.restore())
def y_half(c, t, u, d):
    """The other half of the rule."""
    q = A('n6b', 11) - .1; g = A('n6b', 19) - .1; k = out_back(clamp(u / .4), 1.0); dark10(c, t, 1300, 500, 1.0, '2A3468')
    with Look(c, 960, 540, eas(u, d, 1.0, 1.05)):
        with light_('cold10', 1.0): rulebook10(c, lerp(-700, 700, k), 450, .86, 1, 0, 0, ease(ramp(t, q, q + .3)))
        moonl10(c, 1590, 560, 150); bust(c, 1590, 560, 150, t, hands=((-1.0, 3.2), (1.0, 3.2)), mood='calm' if t < g + 1.1 else 'sad', look=(-1.0, -.1) if t < g + 1.1 else (.3, -1.0), blink=bl(t, 1.4)); screen(c, 1590, 560, 640, MOONL, .16)
def y_1952(c, t, u, d):
    """One tries not to think about it."""
    q = A('n6c', 4) - .15; b = S1('n6c') - .12; k = popt(t, q, .3) * (1 - ramp(t, b, b + .12)); sh = math.sin((t - b) * 26) * math.exp(-max(0, t - b) / .30) * (t > b); dark10(c, t, 700, 500, 1.0, '2A3468')
    with Look(c, 960, 540, eas(u, d, 1.0, 1.05)):
        moonl10(c, 640, 560, 180); bust(c, 640 + 40 * sh, 560, 180, t, hands=((-1.0, 3.2), (1.0, 3.2)), mood='calm' if t < q else 'sad', look=(-.8, .4) if t < q else (.9, -.6) if t < b else (0, 0), blink=1.0 if t > b - .05 else bl(t, .2)); screen(c, 640, 560, 680, MOONL, .14)
        if k > .02:
            for x, y, r in ((905, 420, 20), (985, 365, 32)): disc(c, x, y, r * k); fill_stroke(c, PAPER, 9)
            with At(c, 1390, 330, k):
                P = [(330 * math.cos(a) * (1 + .05 * math.sin(7 * a)), 225 * math.sin(a) * (1 + .05 * math.sin(7 * a))) for a in [i * math.pi / 30 for i in range(60)]]; poly(c, P); c.set_source_rgb(*rgb('0A0C1E')); c.fill_preserve(); c.set_source_rgb(*PAPER); c.set_line_width(13); c.stroke(); c.save(); poly(c, P); c.clip(); glow(c, 0, 60, 260, SUN, .45); line(c, [(-400, 132), (400, 132)], 6, rgb('8A92C4'), .7)
                with light_('lamp10', .95): r = p10(c, 'jim', 0, 136, 210, t, hands=((-.15, .19), (.19, .12)), mood='sad', look=(.8, 0)); lanternhand10(c, (r['sh'][0] + .19 * 210, r['sh'][1] + .12 * 210), 34, t)
                c.restore(); y = 1952 + int(max(0, t - A('n6c', 5) - .1) * 62); text(c, str(min(2027, y)), 0, -92, 84, SUN if y < 2027 else rgb('FF8A7A'))
        if 0 < t - b < .35: [line(c, [(1390 + 200 * math.cos(a), 330 + 150 * math.sin(a)), (1390 + (260 + 500 * (t - b)) * math.cos(a), 330 + (200 + 380 * (t - b)) * math.sin(a))], 10, PAPER, 1 - (t - b) / .35) for a in [i * math.pi / 6 for i in range(12)]]
def folks10(c, t, L_, y=1010):
    """People of the train on the platform: (who, x, height, facing, options)."""
    for who, x, s, f, k in L_: hop = 10 * abs(math.sin(t * 5 + x)) * k.get('hop', 0); p10(c, who, x, k.get('y', y) - hop, s, t, facing=f, hands=k.get('hands'), mood=k.get('mood', 'happy'), look=k.get('look', (0, 0)), blink=bl(t, x * .013), lean=k.get('lean', 0), pencil=0) if who == 'wren' else p10(c, who, x, k.get('y', y) - hop, s, t, facing=f, hands=k.get('hands'), mood=k.get('mood', 'happy'), look=k.get('look', (0, 0)), blink=bl(t, x * .013), lean=k.get('lean', 0), pillow=0)
def morning10(c, t, month='FEBRUARY', nose=1330, light=None, ts=.80, people=(), tablelamp=0.0, extra=None, cars=('coach', 'diner', 'sleep'), page=True):
    """The station of MORNING, with the big page at the end of the platform."""
    sunrise10(c, t, 1240, 600, 130); hills10(c, 'dawn10', 640, 46, 5, 'B9C07A'); hills10(c, 'dawn10', 720, 34, 9, '9AB06E'); c.rectangle(-900, 740, 4200, 700); fl8(c, '9AB06E'); depot10(c, 1130, 800, .92); bakery10(c, 1590, 800, .92, t); track10(c, 838, t, 0, 'A88A6E', 'C9CDE0', -900, 3300, ballast='C9B79E'); train10(c, nose, 838, ts, t, 0, beam=0, cars=cars); c.rectangle(-900, 878, 4200, 500); fl8(c, 'D9C6A8'); line(c, [(-900, 878), (3300, 878)], 9, inkk()); [line(c, [(x, 882), (x - 70, 1200)], 4, inkk(), .20) for x in range(-800, 3300, 190)]
    if page: (bigpage10(c, t, 70, 150, 760, light=light, xs=28, hand=HANDNUM, extra=extra) if month == 'FEBRUARY' else bigpage10(c, t, 70, 150, 760, month='MARCH', first=1, n=31, xs=0, extra=extra))
    folks10(c, t, people)
def y_faint(c, t, u, d):
    """In the sun nobody sees a light as small as that."""
    k = ease(clamp((u - .15) / 1.3)); bx, by = box10(33, 1, 760)
    with light_('dawn10', 1.0), Look(c, lerp(900, 70 + bx - 40, k), lerp(560, 150 + by - 10, k), lerp(1.02, 3.0, k), box=(0, 0, W, 1110)):
        def ex(c, q): p = .5 + .5 * math.sin(t * 9); glow(c, bx - .05 * q, by + .10 * q, q * .24, rgb('C8D6FF'), .35 + .45 * p); disc(c, bx - .05 * q, by + .10 * q, q * .040); fillc(c, (1, 1, 1), 1); disc(c, bx - .05 * q, by + .10 * q, q * .040); c.set_source_rgba(*rgb('8A9AE0'), .75); c.set_line_width(2.4); c.stroke()
        morning10(c, t, extra=ex, people=(('jim', 1090, 460, 1, dict(mood='happy', look=(.8, 0))), ('gus', 1240, 430, -1, dict(mood='happy', look=(-.8, 0))), ('cond', 1520, 450, -1, dict(hop=.6)), ('dad', 1700, 440, -1, dict(mood='calm'))))
def y_w1(c, t, u, d):
    """The first one."""
    q = WHIS[0]; v = clamp((t - q) / .18); up = ease(v); dark10(c, t, 960, 480, 1.0, '2A3468'); rings10(c, 1900, 420, t, .9)
    with Look(c, 960, 540, eas(u, d, 1.06, 1.16)): moonl10(c, 960, 610, 205); bust(c, 960, 610 + 40 * (1 - up), 205, t, hands=((-1.0, 3.2), (1.0, 3.2)), mood='sad' if t < q else 'shock', look=(-.2, 1.0) if t < q else (1.0, -.4), blink=1.0 if t < q - .02 else 0, spark=1.0 if t > q else None, tilt=-.10 * (1 - up))
    screen(c, 1800, 420, 900, 'FFD890', .28 * v); bars10(c, 960, 172, t, popt(t, q, .25))
def y_w2(c, t, u, d):
    """He stands up. Two, and three."""
    s = 380; q = ease(ramp(u, .15, .75))
    def him(c): (sit10(c, 860, 838, s, t, mood='shock', look=(1.0, -.2)) if q < .5 else hero(c, 860, 868 - 26 * math.sin(math.pi * clamp((q - .5) * 2)), s, hands=((-.15, .19), (.15, .19)) if t < WHIS[2] else ((-.15, .19), (.24, -.10)), mood='shock' if t < WHIS[2] + .3 else 'happy', look=(1.0, -.3), halo=True, blink=0))
    with Look(c, 960, 590, eas(u, d, 1.0, 1.12), box=(-300, 0, 2300, 1130)):
        alone10(c, t, 860, s, him, extra=[(1900, 700, 1100, .95, .55)]); rings10(c, 2050, 560, t, 1.0, 700)
        for i in range(26):
            x = 40 + 77 * i; h = 34 * max(0, math.sin(t * 21 + i * 1.9)) * max([math.sin(math.pi * clamp(blast(t, j))) for j in range(4)]); (rr(c, x, 862 - h, 12, 8, 3), fillc(c, 'E9DFC9', .75)) if h > 2 else None
    screen(c, 1920, 560, 1000, 'FFD890', .22); bars10(c, 960, 172, t)
def y_w3(c, t, u, d):
    """Four."""
    q = WHIS[3]; b = q + WLEN; dark10(c, t, 960, 480, 1.0, '2A3468'); rings10(c, 1900, 420, t, .9)
    with Look(c, 960, 540, eas(u, d, 1.06, 1.18)): moonl10(c, 960, 600, 205); bust(c, 960, 600 - 14 * abs(math.sin((t - b) * 9)) * (t > b), 205, t, hands=((-1.0, 3.2), (1.0, 3.2)), mood='calm' if t < b - .5 else 'happy' if t < b + .02 else 'laugh', talk=.8 * (t > b), look=(1.0, -.4), blink=0)
    screen(c, 1800, 420, 900, 'FFD890', .28); bars10(c, 960, 172, t, 1 + .10 * bump(t, b, .4))
def y_run(c, t, u, d):
    """Four long ones. He can come in now."""
    s = 470; ph = t * 15; x = 800 + 5200 / 9 * u; cx = x + lerp(130, -40, ease(u / d))
    def him(c): hero(c, x, 868 - 22 * abs(math.sin(ph)), s, feet=((.20 * math.cos(ph), -.10 * max(0, math.sin(ph))), (-.20 * math.cos(ph), -.10 * max(0, -math.sin(ph)))), hands=((-.18 * math.cos(ph), .08), (.18 * math.cos(ph), .08)), lean=.22, facing=1, mood='laugh', talk=.7, look=(1.0, -.2), halo=True)
    with Look(c, cx, 590, 1.10): alone10(c, t, x, s, him, extra=[(x + 900, 700, 900, .95, .5)])
    R = random.Random(int(t * 24)); [line(c, [(x0, y), (x0 + R.uniform(160, 420), y)], 6, rgb(MOONL), .30) for _ in range(8) for x0, y in [(R.uniform(-100, W), R.uniform(300, 820))]]; screen(c, W, 620, 900, 'FFD890', .26 + .1 * u / d); bars10(c, 960, 172, t, 1 - ramp(t, A('n6d', 3) - .2, A('n6d', 3) + .1))
def y_waited(c, t, u, d):
    """Seventy-five years with a hand at his ear."""
    a, b = A('n6e', 1), A('n6e', 3) + .25; n = int(lerp(1952, 2027, ramp(t, a, b))); k = ease(u / d); dark10(c, t, 960, 560, .8, '20284E')
    with Look(c, 960, lerp(560, 590, k), lerp(1.0, 1.16, k), box=(-300, -100, 2300, 1150)):
        def th(c): X = 960; backglow10(c, X + .15 * 400, 838 - 40, 60, t); r = p10(c, 'jim', X, 848, 420, t, crouch=1.05, feet=((.15, .02), (.23, .02)), hands=((-.04, .20), (.205, -.175)), mood='calm' if t < b else 'soft', look=(.6, -.8), blink=bl(t, .3)); lanternhand10(c, (X + 210, 770), 66, t)
        voidset10(c, t, th, [(1010, 700, 760, .95, .95), (980, 660, 330, .6, .96)], None, .94, glows=[(1130, 800, 420, .20)])
    text(c, str(n), 960, 250, 190, SUN if n < 2027 else PAPER, stroke=20)
def cabin10(c, t):
    """The engine's cab from the inside, in the sun."""
    c.rectangle(-900, -600, 3900, 2600); fl8(c, 'B8344A'); c.rectangle(-900, 700, 3900, 900); fl8(c, '7A2A40'); line(c, [(-900, 700), (2900, 700)], 12, inkk()); c.rectangle(-900, 664, 3900, 30); fl8(c, GOLDL); [(disc(c, x, 60, 9), fl8(c, '7A2A40')) for x in range(-60, 2000, 130)]
    for x, w in ((180, 620), (1160, 640)):
        rr(c, x, 130, w, 430, 44); c.set_source_rgb(1, 1, 1); c.save(); c.clip(); sunrise10(c, t, x + w * .55, 420, 90); hills10(c, 'dawn10', 480, 26, 4, 'B9C07A'); c.restore(); rr(c, x, 130, w, 430, 44); c.set_source_rgb(*inkk()); c.set_line_width(18); c.stroke(); rr(c, x + 12, 142, w - 24, 406, 36); c.set_source_rgb(*Q('D9A441')); c.set_line_width(8); c.stroke()
    [(disc(c, x, 800, 54), fs(c, 'FFF6E0', 11), line(c, [(x, 800), (x + 36 * math.sin(a + .1 * math.sin(t * 7)), 800 - 36 * math.cos(a + .1 * math.sin(t * 7)))], 8, rgb('E8503A'))) for x, a in ((250, .8), (400, -.6), (1560, .3), (1710, 1.2))]
def y_cord(c, t, u, d):
    """He is the one who pulls the cord."""
    q = A('n6e', 11) - .1; pull = ease(ramp(u, .0, .30)) - .5 * ease(ramp(t, S1('n6e') + .05, S1('n6e') + .45)); sw = .07 * math.sin(t * 5.2) * pull; y0 = -60; hx, hy = 960 + 300 * sw, lerp(300, 392, pull)
    with light_('dawn10', 1.0), Look(c, 960, 560, eas(u, d, 1.0, 1.08), box=(-200, -100, 2200, 1200)):
        cabin10(c, t); s = 700; foot = hy + s * (.21 + .56) + 8; r = p10(c, 'jim', 860 + 420 * sw, foot, s, t, feet=((-.10 - sw, -.03 * pull), (.09 - sw * 1.4, -.08 * pull)), hands=((.155, -.215), (.225, -.205)), lean=sw * 1.4, mood='laugh', talk=.8 + .2 * math.sin(t * 17), look=(.6, -.9), blink=0); X, Y = r['sh'][0] + .19 * s, r['sh'][1] - .235 * s
        line(c, [(1000, y0), (X, Y)], 20, inkk()); line(c, [(1000, y0), (X, Y)], 10, Q('F2E6C8')); rr(c, X - 70, Y - 16, 140, 34, 15); fs(c, 'A8744C', 11); [(disc(c, X + k * 34, Y + 3, 26), fs(c, SKJ10, 10)) for k in (-1, 1)]
        [(oval(c, 1100 + 60 * i + 60 * math.sin(i + t), -20 - 20 * math.sin(i * 2 + t * 2), 90, 60), fillc(c, (1, 1, 1), .35)) for i in range(-4, 7)]
def openland10(c, t, faces=True, ask=False):
    """What stands where the corner of the sky was."""
    march10(c, t, lambda c: train10(c, 1420, 838, 1.0, t, 0, beam=0, cars=('coach', 'diner')), dx=-190, bakery=False)
def y_sky(c, t, u, d):
    """A corner of the sky goes up."""
    k = ease(clamp((t - T_LIFT + .15) / 1.15)); p1 = (lerp(W, 520, k), lerp(H, -190, k)); s = 420
    def fr(c): alone10(c, t, 330, s, lambda c: hero(c, 330, 868, s, mood='shock' if k > .05 else 'happy', look=(1.0, -.1), halo=True, hands=((-.15, .19), (.20, .02)) if k > .3 else ((-.15, .19), (.15, .19)), facing=1), extra=[(1700, 860, 1900 * k + 10, .9, .97 * k)]); (screen(c, W, 900, 1700 * k, 'FFD27A', .62 * k) if k > .02 else None)
    def bk(c):
        with light_('dawn10', 1.0): march10(c, t, lambda c: train10(c, 1560, 838, .9, t, 0, beam=0, cars=('coach', 'diner')), dx=-330, bakery=False); v = out_back(clamp((k - .55) / .4), 1.2); b10(c, 'gus', 1700, lerp(1500, 530, v), 130, t, hands=((-1.4, .8), (1.0, 3.2)), bends=(-1, -1), mood='wet', look=(-1.0, .1), tilt=-.10); b10(c, 'jim', 1420, lerp(1600, 540, v), 122, t, hands=((-1.35, -.9), (1.0, 3.2)), bends=(-1, -1), mood='laugh', talk=.6, look=(-1.0, .1), tilt=-.08); b10(c, 'wren', 1555, lerp(1700, 800, v), 108, t, hands=((-1.3, -.7), (1.3, -.6)), bends=(-1, 1), mood='laugh', talk=.8, look=(-1.0, 0), pencil=0)
    peel10(c, fr, bk, (W, H), p1, paper='FFF0D0') if k > .003 else fr(c)
def cap10(c, x, y, r):
    """A small orange cap."""
    sv(c, f'M{x - r} {y} C{x - r} {y - r * 1.25} {x + r} {y - r * 1.25} {x + r} {y} Z'); fill_stroke(c, EMBER, r * .16); sv(c, f'M{x + r * .1} {y - r * .06} C{x + r * .8} {y - r * .34} {x + r * 1.8} {y - r * .20} {x + r * 1.75} {y + r * .06} C{x + r * 1.2} {y + r * .16} {x + r * .6} {y + r * .14} {x + r * .1} {y - r * .06} Z'); fill_stroke(c, mix(EMBER, INK, .10), r * .14)
def y_count(c, t, u, d):
    """Wren counted."""
    a, b = A('n6f', 10) - .25, A('n6f', 11) + .55; g = A('n6f', 15) - .1; n = int(29 * ramp(t, a, b)); vgrad(c, ((0, '8AA8E8'), (.6, 'F7C8A0'), (1, 'FFE3B0')))
    with light_('dawn10', 1.0), Look(c, 960, 540, eas(u, d, 1.0, 1.04)):
        q0, r0 = divmod(max(0, n - 1), 10); px, py = 640 + 122 * r0, 330 + 180 * q0; done = t > b; tip = (px + 26, py + 34) if not done else (640 + 122 * 9 + 20, 330 + 360 + 60); b10(c, 'wren', 300, 520, 165, t, hands=((-1.0, 3.2), (1.35, 1.5)), bends=(1, 1), mood='calm' if t < g else 'wide', look=(1.0, -.2 + .3 * q0), blink=bl(t, 1), pencil=0); pencil10(c, 300 + 1.35 * 165 + 60, 520 + 1.5 * 165 - 60, 230, -2.6)
        for i in range(30):
            r, q = divmod(i, 10); x, y = 640 + 122 * q, 330 + 180 * r; on = i < n; bulb10(c, x, y, 124 * (1 + .22 * (on and max(0, 1 - (n - 1 - i) / 2) * (not done))), 1.0 if on else 0.0, t)
        if t > g: k = popt(t, g, .25); x, y = 640 + 122 * 9, 330 + 360; cap10(c, x - 4, y - 48, 40 * k); c.save(); c.translate(x, y - 14); c.scale(k, k); c.new_path(); c.arc(0, 0, 98, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*rgb('E8354A')); c.set_line_width(12); c.stroke()
        label10(c, f'{n} OF 30' if t < g else '1 MISSING', 1190, 160, 76, 1 + .12 * bump(t, g, .3), SUN if t < g else PAPER, INK if t < g else 'E8354A')
def edge10(c, x, t, k=1.0):
    """The night to the left of x: the page from its side, with its thin white edge."""
    c.save(); c.rectangle(-900, -300, x + 900, 1800); c.clip(); c.rectangle(-900, -300, x + 900, 1800); fillc(c, '070A1C'); g = cairo.LinearGradient(x - 500, 0, x, 0); g.add_color_stop_rgba(0, 1, .82, .48, 0); g.add_color_stop_rgba(1, 1, .82, .48, .34 * k); c.set_source(g); c.paint(); c.rectangle(-900, 878, x + 900, 500); fillc(c, '2A2838'); line(c, [(-900, 878), (x, 878)], 9, INK); c.restore(); sv(c, f'M{x - 14} -300 C{x + 26} 200 {x - 30} 600 {x - 4} 1400 L{x + 18} 1400 C{x - 8} 600 {x + 48} 200 {x + 8} -300 Z'); fill_stroke(c, rgb('FFFAF0'), 7)
def y_ask(c, t, u, d):
    """Is everybody in?"""
    with light_('dawn10', 1.0), Look(c, eas(u, d, 960, 990), 540, eas(u, d, 1.0, 1.06), box=(0, 0, W, 1100)):
        openland10(c, t); b10(c, 'wren', 1660, 640, 104, t, mood='wide', look=(-1.0, 0), pencil=0, hands=((-1.0, 3.2), (1.0, 3.2)), blink=bl(t, 1)); b10(c, 'cond', 1480, 470, 112, t, mood='calm', look=(-1.0, .1), hands=((-1.0, 3.2), (1.0, 3.2)), blink=bl(t, 2)); b10(c, 'jim', 860, 450, 116, t, mood='calm', look=(-.9, .1), hands=((-1.0, 3.2), (1.0, 3.2)), blink=bl(t, .3)); b10(c, 'gus', 1160, 480, 190, t, hands=((-1.0, 3.2), (1.0, 3.2)), mood='calm' if t < S1('g2') else 'worry', talk=talk('g2', t), look=(-1.0, .1), blink=bl(t, 1.8))
    edge10(c, 660, t); himback10(c, 420, 640, 165, t, tilt=.03 * math.sin(t * 2)); screen(c, 700, 500, 620, 'FFD890', .24)
def y_nod(c, t, u, d):
    """And now, it is true."""
    k = ease(ramp(u, .0, .62)); n = nod10(t, NOD2, .95); X = lerp(980, -160, k); g = ease(ramp(t, T_GOLD, T_GOLD + .7)); h = t > T_GOLD + .55
    with light_('dawn10', 1.0), Look(c, 960, 540, eas(u, d, 1.0, 1.10), box=(-100, -100, 2020, 1180)):
        openland10(c, t); j = 24 * abs(math.sin(t * 8)) * h; b10(c, 'jim', 340, 520 - j, 118, t, hands=((-1.3, -.7), (1.3, -.7)) if h else ((-1.0, 3.2), (1.0, 3.2)), bends=(-1, 1) if h else (1, -1), mood='laugh' if h else 'soft', talk=.6, look=(.9, 0)); b10(c, 'wren', 1620, 600 - 24 * abs(math.sin(t * 8 + 1)) * h, 108, t, hands=((-1.3, -.7), (1.3, -.7)) if h else ((-1.0, 3.2), (1.0, 3.2)), bends=(-1, 1) if h else (1, -1), mood='laugh' if h else 'wide', look=(-.9, 0), pencil=0)
        if X > -140: edge10(c, X, t)
        if g > .02: glow(c, 960, 490, 620, SUN, .55 * g)
        bust(c, 960, 490 + 88 * n, 225, t, hands=((-1.0, 3.2), (1.0, 3.2)), mood='calm' if t < NOD2[0] + .9 else 'happy', look=(.3, -.2 + .8 * n), blink=1.0 if n > .5 else 0)
# ---------------- the first of March ----------------
def m_clock(c, t, u, d):
    """Twelve past six."""
    k = ease(clamp(u / d))
    with light_('dawn10', 1.0), Look(c, lerp(1180, 960, k), lerp(540, 530, k), lerp(1.18, 1.0, k), box=(0, -40, W, 1110)):
        morning10(c, t, 'MARCH', extra=lambda c, q: (lambda b: (c.new_path(), c.arc(b[0], b[1], q * .36, 0, 2 * math.pi), c.set_source_rgb(*rgb('E8354A')), c.set_line_width(q * .05), c.stroke()))(box10(1, 1, 760)), people=(('dad', 1700, 440, -1, dict(mood='sleep', hands=((-.02, .10), (.04, .10)))), ('cond', 1500, 450, -1, dict(hands=((.14, .19), (-.24, -.10)))), ('jim', 960, 460, 1, dict(hop=1, mood='laugh')), ('gus', 1110, 425, -1, dict(look=(-.8, -.2))))); hero(c, 1310, 1010, 430, mood='happy', hands=((-.15, .19), (.23, -.10)), halo=False); p10(c, 'wren', 820, 1010 - 60 * abs(math.sin(t * 6)), 310, t, hands=((-.20, -.18), (.20, -.18)), mood='laugh', pencil=0)
FL = 'ABCDEFGHIJKLMNOPRSTUVWXYZ0123456789'
def flap10(c, x, y, s, word, t, t0, n=None, col=SUN, per=.05):
    """Letters on small black flaps that turn until they are right. t0: when the first one stops."""
    n = n or len(word); word = word.ljust(n)
    for i, ch in enumerate(word):
        X = x + i * s * .78; done = t > t0 + per * i; g = ch if done else FL[(int(t * 22) * 7 + i * 11) % len(FL)]; rr(c, X, y, s * .72, s * 1.08, s * .10); fillc(c, '191C33'); rr(c, X, y, s * .72, s * 1.08, s * .10); c.set_source_rgb(*rgb('05060F')); c.set_line_width(5); c.stroke(); (text(c, g, X + s * .36, y + s * .86, s * .86, col if done else mix(col, rgb('191C33'), .35)) if g != ' ' else None); line(c, [(X + 3, y + s * .54), (X + s * .72 - 3, y + s * .54)], 4, rgb('05060F'))
def m_board(c, t, u, d):
    a = A('m1', 12) - .30
    with light_('dawn10', 1.0), Look(c, 960, 540, eas(u, d, 1.0, 1.06)):
        wall52(c); [line(c, [(x, 0), (x, 170)], 18, inkk()) for x in (420, 1500)]; rr(c, 200, 150, 1520, 700, 34); fs(c, '3A3F6A', 16); rr(c, 236, 186, 1448, 628, 20); fillc(c, '0E1126')
        text(c, 'NIGHT TRAIN 29', 960, 292, 84, PAPER); flap10(c, 300, 340, 118, 'DUE', t, 0); flap10(c, 830, 340, 118, 'FEB 29', t, 0); flap10(c, 300, 500, 118, 'IN', t, 0, 3); flap10(c, 830, 500, 118, 'MAR 1', t, S0('m1') + 1.6, 6); flap10(c, 460, 660, 140, 'ON TIME', t, a, None, rgb('7CE08A'))
    if t > a + .42: glow(c, 960, 740, 700 * popt(t, a + .42, .3), rgb('7CE08A'), .22)
def m_dad(c, t, u, d):
    """Are we there yet?"""
    q = S1('d1') + .06; w = ease(ramp(u, .0, .35))
    with light_('dawn10', 1.0), Look(c, 960, 560, eas(u, d, 1.0, 1.06), box=(0, 0, W, 1130)):
        lounge10(c, t, viewland10('dep10', 0, t, 'gold'), 1.0, 4, x0=-320); lf = t > q; j = lambda i: 16 * abs(math.sin(t * 9 + i)) * lf
        b10(c, 'jim', 360, 560 - j(1), 140, t, mood='laugh' if lf else 'happy', talk=.5 * lf, look=(.9, .1)); b10(c, 'cond', 1600, 520 - j(2), 140, t, mood='laugh' if lf else 'calm', look=(-.9, .1), talk=.5 * lf); bust(c, 1290, 620 - j(3), 128, t, mood='laugh' if lf else 'happy', talk=.5 * lf, look=(-.9, 0)); b10(c, 'dad', 900, 520, 178, t, mood='sleep' if u < .12 else 'calm', tilt=.16 * (1 - w), talk=talk('d1', t), look=(.3 * math.sin(u * 2.2), 0), blink=1.0 if u < .22 else bl(t, .4), pillow=0); b10(c, 'wren', 620, 690 - j(4), 112, t, mood='laugh' if lf else 'happy', look=(.9, -.4), pencil=0)
    screen(c, 960, 240, 1000, 'FFE08A', .22)
def m_pic(c, t, u, d):
    """1712. He looks happy."""
    q = A('m2', 9) - .2; k = ease(ramp(t, q - .1, q + .9)); T0 = 4.2
    def sc(c):
        sverige10(c, T0, 60); swedes(c, T0, ((6, 420, 1010, 430), (3, 690, 1010, 430), (4, 860, 1010, 460), (1, 1390, 1010, 420), (0, 1590, 1010, 450)), 'happy', freeze=True, dance=.5)
        with light_('blue'): r = p10(c, 'man', 1130, 1010, 500, T0, hands=((-.20, .16), (.24, -.16)), feet=((-.12, 0), (.10, -.06)), mood='laugh', look=(0, 0)); hx, hy = r['sh'][0] - .20 * 500, r['sh'][1] + .16 * 500; rr(c, hx - 62, hy, 124, 92, 10); fs(c, '8A5A3C', 9); rr(c, hx - 24, hy - 18, 48, 20, 7); c.set_source_rgb(*inkk()); c.set_line_width(8); c.stroke()
    with Look(c, lerp(960, 1120, k), lerp(676, 700, k), lerp(.665, 1.75, k)):
        eng(c, sc)
        with light_('dawn10', 1.0):
            c.save(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.rectangle(-1200, -900, 4400, 3000); c.rectangle(0, 0, W, H); c.clip(); c.set_fill_rule(cairo.FILL_RULE_WINDING); c.rectangle(-1200, -900, 4400, 3000); fl8(c, 'C9A97E'); [line(c, [(x, -900), (x, 2100)], 5, Q('AE8E66'), .6) for x in range(-1200, 3300, 150)]; c.restore(); [(rr(c, -q_, -q_, W + 2 * q_, H + 2 * q_, 10), c.set_source_rgb(*col), c.set_line_width(w), c.stroke()) for q_, col, w in ((34, inkk(), 86), (34, Q('B98A3E'), 60), (18, Q('F2C96A'), 12))]; rr(c, 680, H + 66, 560, 104, 10); fs(c, 'E9C46A', 10); text(c, 'SWEDEN, 1712', 960, H + 141, 68, Q('5A3A1E'))
    screen(c, 200, 100, 900, 'FFE08A', .18)
def bitten(c, x, y, s, t, i=0): roll10(c, x, y, s, t, candle=0, steam=.8)
def m_roll(c, t, u, d):
    """They are worth the trip."""
    with light_('dawn10', 1.0), Look(c, 960, 560, eas(u, d, 1.05, 1.0), box=(-60, 0, 1980, 1130)):
        sunrise10(c, t, 960, 470, 150); hills10(c, 'dawn10', 640, 40, 5, 'B9C07A'); bakery10(c, 70, 800, 1.35, t); depot10(c, 1500, 800, 1.15); c.rectangle(-60, 760, 2100, 500); fl8(c, 'D9C6A8'); ch = lambda i: .35 + .35 * math.sin(t * 9 + i * 2)
        for i, (who, x, y, r, k) in enumerate((('dad', 250, 560, 116, dict(mood='happy')), ('cond', 1690, 540, 118, dict(mood='happy')), ('wren', 560, 610, 104, dict(mood='laugh', pencil=0)), ('jim', 1390, 520, 122, dict(mood='laugh')), ('gus', 1100, 540, 122, dict(mood='happy')))): b10(c, who, x, y, r, t, hands=((-.60, 1.75), (.60, 1.75)), bends=(1, -1), talk=ch(i) if i in (0, 1, 4) else .5, look=(.4 if x < 900 else -.4, .2), **({**k, 'pillow': 0} if who == 'dad' else k)); roll10(c, x, y + 1.80 * r, 150, t)
        bust(c, 810, 520, 132, t, hands=((-1.25, 1.35), (1.25, 1.35)), bends=(1, -1), mood='happy', look=(0, .3), talk=.4 * abs(math.sin(t * 8))); roll10(c, 810, 520 + 2.05 * 132, 330, t); cloth(c, 868, -60, 2000)
def m_sub(c, t, u, d):
    """Every Sunday. And some empty boxes."""
    w = 1130; x, y = 740, 60; a = A('m3', 12) - .1; b = A('m3', 17) - .1
    with light_('dawn10', 1.0):
        wall52(c)
        with Look(c, eas(u, d, 990, 960), 540, eas(u, d, 1.03, 1.0)):
            def ex(c, q):
                for i, day in enumerate((7, 14, 21, 28)): bx, by = box10(day, 1, w); k = popt(t, a + .12 * i, .22); (roll10(c, bx + q * .10, by + q * .30, q * .62 * k, t, steam=0) if k > .03 else None)
                for i in range(3): bx, by = box10(32 + i, 1, w); k = popt(t, b + .12 * i, .22); (c.save(), c.translate(bx, by), c.scale(k, k), rr(c, -q * .40, -q * .32, q * .80, q * .64, q * .08), c.set_source_rgb(*rgb('E8354A')), c.set_line_width(q * .045), c.set_dash([q * .10, q * .07]), c.stroke(), c.set_dash([]), text(c, '?', 0, q * .16, q * .46, rgb('E8354A')), c.restore()) if k > .03 else None
            page10(c, x, y, w, t, 'MARCH', '2027', first=1, n=31, extra=ex); line(c, [(x + w / 2, y - 40), (x + w / 2, y + 14)], 22, inkk())
            up = t > b; bust(c, 350, 420, 165, t, hands=((-1.0, 3.2), (1.75, .75)) if up else ((-1.0, 3.2), (1.0, 3.2)), bends=(1, 1) if up else (1, -1), mood='happy' if not up else 'smug', look=(1.0, .2) if t < A('m3', 19) - .2 else (0, 0), blink=bl(t, .7))
def m_ticket(c, t, u, d):
    """The ticket, again."""
    q = A('m4', 8) - .1; k = ease(ramp(t, q - .1, q + .8)); hx, hy = 420, 500
    with light_('dawn10', 1.0):
        sunrise10(c, t, 500, 640, 140); hills10(c, 'dawn10', 720, 40, 5, '9AB06E'); c.rectangle(-60, 800, W + 120, 400); fl8(c, 'D9C6A8')
        with Look(c, lerp(960, 1240, k), 540, lerp(1.0, 1.26, k), box=(0, 0, W, 1100)): bust(c, hx, hy, 180, t, hands=((-1.0, 3.2), (1.55, 1.55)), bends=(1, 1), mood='calm' if t < q + .6 else 'shock' if t > q + 1.1 else 'calm', look=(1.0, .2), blink=bl(t, 1.1)); ticket10(c, 1240, 500, 1120, .03 + .01 * math.sin(t * 1.7), sig=0); disc(c, hx + 1.55 * 180, hy + 1.55 * 180, 46); fill_stroke(c, EMBER, 15)
def ring10(c, x, y, rx, ry, k, col='E8354A', w=14):
    """Somebody draws a ring around it."""
    if k < .02: return
    P = [(x + rx * (1 + .03 * math.sin(a * 2)) * math.cos(a), y + ry * (1 + .03 * math.cos(a * 3)) * math.sin(a)) for a in [-2.2 + i * 6.7 / 50 for i in range(51)]]; line(c, partial10(P, min(1, k)), w, rgb(col))
def m_s(c, t, u, d):
    """And there is the S."""
    a, b = A('m4', 14) - .10, A('m4', 17) - .10; c.rectangle(0, 0, W, 540); fillc(c, '0B0F2A'); glow(c, 960, 270, 900, rgb('2A3468'), .7); c.rectangle(0, 540, W, 560); fillc(c, 'FFF3D2'); z = eas(u, d, 1.0, 1.05)
    with Look(c, 960, 540, z): gustext10(c, 'IS', 960, 420, 330, rgb('C6CCEC'), 'c', 7, 1.0, t=t, w=.062); gustext10(c, 'LEAVES', 960, 826, 250, rgb('3A3F6A'), 'c', 5, .75, t=0, w=.056); line(c, [(-60, 540), (W + 60, 540)], 14, INK); ring10(c, 1302, 738, 100, 132, ramp(t, a, a + .40)); ring10(c, 1050, 292, 112, 172, ramp(t, b, b + .40))
def minical10(c, x, y, s, year, done):
    rr(c, x, y, s, s * 1.12, s * .07); fs(c, 'FBF3E2', s * .05); rr(c, x, y, s, s * .34, s * .07); fs(c, 'E8503A', s * .05); text(c, str(year), x + s / 2, y + s * .26, s * .27, Q('FFF6E9')); [line(c, [(x + s * .14, y + s * (.52 + .18 * i)), (x + s * .86, y + s * (.52 + .18 * i))], s * .035, Q('C9BBA6')) for i in range(3)]
    if done > .02: line(c, partial10([(x + s * .20, y + s * .70), (x + s * .42, y + s * .94), (x + s * .88, y + s * .42)], done), s * .13, rgb('3FA65A'))
def m_gus(c, t, u, d):
    """Sixty years, and not one mistake."""
    a, q = A('m5', 6) - .1, A('m5', 9) - .15
    with light_('car10', 1.0), Look(c, 960, 540, eas(u, d, 1.0, 1.05)):
        wall52(c)
        for i in range(60): r, k = divmod(i, 15); minical10(c, 72 + 121 * k, 128 + 136 * r, 100, 1967 + i, ramp(t, q + .030 * i, q + .030 * i + .15)) if u > .010 * i else None
        glow(c, 960, 620, 420, rgb('3A2E22'), .35); n = max(0, math.sin((t - q) * 7)) * (q < t < q + 1.6); b10(c, 'gus', 960, 520 + 14 * n, 178, t, hands=((-1.0, 3.2), (1.42, .95)), bends=(1, 1), mood='calm' if t < q else 'smug', look=(-.3 + .6 * math.sin(u * 1.4), -.3), blink=bl(t, .5)); pencil10(c, 960 + 1.42 * 178 + 70, 520 + 14 * n + .95 * 178 - 96, 250, -2.55); disc(c, 960 + 1.42 * 178, 520 + 14 * n + .95 * 178, 48); fs(c, SKG, 18); label10(c, '60 YEARS', 420, 800, 84, popt(t, a), SUN, rot=-.03)
def strip10(c, x0, y, L_, t, w=178, h=168):
    """Days in a row. L_: (number, kind); kind: 'd' a day, 'g' the gold one, 'e' an empty box, 'm' a day in March."""
    for i, (n, kind) in enumerate(L_):
        x = x0 + (w + 9) * i; rr(c, x, y, w, h, 14)
        if kind == 'e': c.set_source_rgba(1, 1, 1, .06); c.fill_preserve(); c.set_source_rgb(*rgb('8A92C4')); c.set_line_width(7); c.set_dash([18, 14]); c.stroke(); c.set_dash([])
        else: fs(c, {'d': 'FBF3E2', 'g': 'FFC23D', 'm': 'FBF3E2'}[kind], 9)
        if kind == 'm': c.save(); rr(c, x + 4, y + 4, w - 8, h - 8, 11); c.clip(); c.rectangle(x, y, w, 44); fl8(c, 'E8503A'); c.restore(); text(c, 'MARCH', x + w / 2, y + 36, 32, Q('FFF6E9')); text(c, str(n), x + 22, y + 108, 58, Q(PNUM), align='l')
        elif kind != 'e': text(c, str(n), x + 22, y + 70, 62, Q(PNUM) if kind == 'd' else Q('B8344A'), align='l')
def m_early(c, t, u, d):
    """A train that is right on time gets to a day that is there. One that is a year early does not."""
    a, b = A('m5', 22) - .1, A('m5', 27) - .15; e = A('m5', 32) - .1; vgrad(c, ((0, '141A48'), (1, '3A3472'))); stars10(c, .5); x0 = 330; P = 187; k = ease(ramp(t, b, b + 1.45))
    with light_('dep10', 1.0), Look(c, 960, 540, eas(u, d, 1.0, 1.03)):
        for y, lab, L_, stop in ((170, '2028', ((27, 'd'), (28, 'd'), (29, 'g'), (1, 'm'), (2, 'm'), (3, 'm'), (4, 'm'), (5, 'm')), 2), (560, '2027', ((27, 'd'), (28, 'd'), (29, 'e'), (30, 'e'), (31, 'e'), (32, 'e'), (33, 'e'), (1, 'm')), 4)):
            label10(c, lab, 176, y + 92, 84, 1.0, PAPER if lab == '2028' else SUN); strip10(c, x0, y, L_, t); c.save(); c.rectangle(x0 - 6, y - 80, P * 8, 400); c.clip(); nx = lerp(x0 + P * 1 - 30, x0 + P * stop + (140 if stop == 2 else 96), k); line(c, [(x0, y + 150), (x0 + P * 8 - 9, y + 150)], 5, inkk()); train10(c, nx, y + 150, .145, t, 5 * (0 < k < 1), beam=.5, cars=('diner', 'coach')); c.restore()
        X, Y = x0 + P * 4 + 140, 560 + 118; pl = popt(t, a, .3); sw = math.sin(t * 3.7); (glow(c, X + 14 * sw, Y - 4 * abs(sw), 90, SUN, .8), disc(c, X + 14 * sw, Y - 4 * abs(sw), 10 * min(1.1, pl)), fillc(c, SUN_L)) if pl > .02 else None; ring10(c, X - 45, 560 + 84, 128, 116, ramp(t, a, a + .45) if t < b + 1.0 else 1 - ramp(t, b + 1.0, b + 1.3), 'FFC23D', 11)
        label10(c, '1 YEAR EARLY', 1070, 806, 72, popt(t, e), SUN)
def polaroid10(c, x, y, s, rot, draw, cap_=(0, 0, 0)):
    with At(c, x, y, s, rot): rr(c, -.5, -.5, 1, 1.12, .02); fs(c, 'FFFAF0', .035); c.save(); c.rectangle(-.42, -.42, .84, .76); c.clip(); draw(c); c.restore(); (cap10(c, *cap_) if cap_[2] else None); disc(c, 0, -.47, .045); fs(c, 'E8354A', .02)
def m_good(c, t, u, d):
    """Somebody who is good at nights."""
    q = A('m5', 37) - .15
    def sea(c): c.rectangle(-.5, -.5, 1, 1); fillc(c, '1E3A78'); [line(c, [(-.5 + .05 * i, y + .035 * math.sin(i * 1.1 + y * 9)) for i in range(21)], .035, rgb('7FB8E8')) for y in (.05, .18, .31)]
    def mount(c): c.rectangle(-.5, -.5, 1, 1); fillc(c, '2A2F68'); poly(c, [(-.45, .4), (-.05, -.25), (.20, .10), (.32, -.02), (.5, .4)]); fillc(c, 'E8ECFF')
    def camp(c): c.rectangle(-.5, -.5, 1, 1); fillc(c, '1B2A3A'); poly(c, [(-.30, .30), (0, -.16), (.30, .30)]); fillc(c, 'F2B63C'); poly(c, [(-.08, .30), (0, .02), (.08, .30)]); fillc(c, '6A4A20')
    def ice(c): c.rectangle(-.5, -.5, 1, 1); fillc(c, '16264E'); c.new_path(); c.arc(0, .30, .30, math.pi, 2 * math.pi); fillc(c, 'DCEBFF'); c.new_path(); c.arc(0, .30, .11, math.pi, 2 * math.pi); fillc(c, 'FFC860')
    with light_('car10', 1.0), Look(c, 960, 520, eas(u, d, 1.0, 1.08)):
        c.rectangle(-60, -60, W + 120, H + 160); fl8(c, 'A8744C'); rr(c, 40, 30, W - 80, 1000, 20); fl8(c, 'D9B98A'); R = random.Random(6); [(disc(c, R.uniform(60, 1860), R.uniform(50, 1000), R.uniform(2, 5)), fl8(c, 'B99664', .8)) for _ in range(160)]
        for x, y, s, r, f, cp in ((290, 250, 330, -.09, sea, (.05, .02, .11)), (300, 690, 330, .07, mount, (-.05, -.22, .08)), (1640, 250, 330, .08, camp, (.0, -.10, .10)), (1630, 690, 330, -.06, ice, (.14, .02, .09))): polaroid10(c, x, y, s, r, f, cp)
        with At(c, 960, 470, 1, -.02):
            rr(c, -330, -400, 660, 800, 8); fs(c, 'EFE6CC', 13); text(c, 'THE MORNING STAR', 0, -326, 54, Q('3A3558')); line(c, [(-300, -300), (300, -300)], 6, inkk()); text(c, 'HE MADE IT', 0, -218, 92, Q('3A3558')); text(c, 'AGAIN', 0, -128, 92, Q('B8344A')); rr(c, -220, -96, 440, 390, 6); c.save(); c.clip(); c.rectangle(-300, -200, 700, 700); fillc(c, '2A3468'); bust(c, 0, 110, 118, t, mood='smug', look=(0, 0), sun=0, blink=0); c.restore(); rr(c, -220, -96, 440, 390, 6); c.set_source_rgb(*inkk()); c.set_line_width(9); c.stroke(); [line(c, [(-300, 330 + 26 * i), (300 - 60 * i, 330 + 26 * i)], 9, Q('B9AE92')) for i in range(2)]; disc(c, 0, -384, 17); fs(c, 'E8354A', 7)
        ring10(c, 965, 555, 262, 236, ramp(t, q, q + .55), 'E8354A', 15); v = ramp(t, q, q + .55); a = -2.2 + 6.7 * v; px, py = 965 + 262 * math.cos(a), 555 + 236 * math.sin(a); w = ramp(t, q + .55, q + .95); (pencil10(c, px + 700 * w, py + 500 * w, 640, 2.35) if t > q - .05 else pencil10(c, px + 700 * (q - t), py + 500 * (q - t), 640, 2.35))
def m_four(c, t, u, d):
    """Four hundred. No. Four."""
    q = A('m5', 45) - .22; k = ramp(t, q, q + .42)
    with light_('car10', 1.0):
        c.rectangle(0, 0, W, H); fl8(c, '8A5A42'); [line(c, [(0, 150 * i), (W, 150 * i + 30)], 6, inkk(), .25) for i in range(8)]; glow(c, 960, 480, 900, rgb('FFE0A0'), .35); z = eas(u, d, 1.0, 1.08)
        with Look(c, 1130, 420, z):
            ticket10(c, 960, 560, 1560, -.03, small=False); 
            with At(c, 960, 560, 1.56, -.03):
                c.rectangle(110, -270, 350, 90); fl8(c, 'E8503A'); text(c, '$4', 230, -196, 96, Q('FFD98A'), align='l'); w = tw('$4', 96); text(c, '00', 230 + w + 4, -196, 96, mix(Q('FFD98A'), Q('E8503A'), .35 * k), align='l'); x0, x1 = 226 + w, 236 + w + tw('00', 96); P = [(x0 - 6, -212), (x1 + 8, -258), (x0, -240), (x1 + 6, -228), (x0 + 8, -196), (x1 + 2, -204)]; (line(c, partial10(P, k), 10, Q('3A3F6A')) if k > .02 else None); tip = partial10(P, max(.001, k))[-1]; v = ramp(t, q + .5, q + .9); pencil10(c, tip[0] + 300 * v + 60 * (1 - ramp(t, q - .4, q)), tip[1] - 260 * v - 60 * (1 - ramp(t, q - .4, q)), 520, .5 + .02 * math.sin(t * 27))
NODG, NODH = [A('m6', 8) + .12], [A('m6', 8) + 1.0]
def m_you(c, t, u, d):
    """He was counting on you."""
    a = A('m6', 4) - .1; pt = ease(ramp(t, A('m6', 7) - .15, A('m6', 7) + .15)) * (1 - ease(ramp(t, NODG[0] + .1, NODG[0] + .5))); n, m = nod10(t, NODG, .80), nod10(t, NODH, .85); k = ease(ramp(t, a, a + 1.0))
    with light_('dawn10', 1.0), Look(c, lerp(960, 985, k), lerp(540, 520, k), lerp(1.0, 1.12, k), box=(0, 0, W, 1110)):
        morning10(c, t, page=False, nose=640, people=(('cond', 830, 400, 1, dict(y=960)), ('dad', 960, 390, -1, dict(y=960, mood='calm')))); p10(c, 'wren', 700, 965 - 26 * abs(math.sin(t * 5)), 270, t, mood='laugh', hands=((-.2, -.15), (.2, -.15)), pencil=0)
        b10(c, 'jim', 1700, 560, 128, t, hands=((-.60, 1.75), (.60, 1.75)), bends=(1, -1), mood='happy', talk=.3 + .3 * math.sin(t * 9), look=(-.8, .2)); roll10(c, 1700, 560 + 1.80 * 128, 160, t)
        b10(c, 'gus', 1300, 470 + 60 * n, 182, t, hands=((lerp(-1.0, -1.95, pt), lerp(3.2, 1.05, pt)), (1.0, 3.2)), bends=(1, -1) if pt < .3 else (-1, -1), mood='calm' if t < a else 'soft', look=(-1.0, .1 + .7 * n), blink=1.0 if n > .5 else bl(t, .9)); bust(c, 500, 480 + 60 * m, 190, t, hands=((-1.0, 3.2), (1.0, 3.2)), mood='calm' if t < A('m6', 8) else 'happy', look=(1.0, .1 + .7 * m), blink=bl(t, 1.6))
# ---------------- at home ----------------
def kitchen10(c, t):
    """Anybody's kitchen, at night."""
    c.rectangle(-900, -600, 3900, 2600); fl8(c, '8FA6D8'); [line(c, [(x, -600), (x, 760)], 5, Q('7E95C8'), .6) for x in range(-900, 3000, 170)]; rr(c, 90, 90, 470, 470, 18); fs(c, 'F4EAD4', 16); c.rectangle(124, 124, 402, 402); c.set_source_rgb(*rgb('0A1038')); c.fill(); R = random.Random(4); [(disc(c, R.uniform(134, 516), R.uniform(134, 420), R.choice((2, 3))), fillc(c, (1, 1, 1), .8)) for _ in range(26)]; disc(c, 430, 230, 46); fillc(c, 'FFF3C9'); line(c, [(325, 124), (325, 526)], 14, Q('F4EAD4')); line(c, [(124, 330), (526, 330)], 14, Q('F4EAD4')); c.rectangle(-900, 760, 3900, 60); fs(c, 'E9DFC9', 13); c.rectangle(-900, 820, 3900, 900); fl8(c, '5A74B0'); [(rr(c, x, 850, 330, 420, 16), fs(c, '6A86C4', 11)) for x in (-60, 300, 660, 1020, 1380, 1740)]; rr(c, 200, 640, 120, 120, 14); fs(c, 'E8503A', 11); line(c, [(320, 680), (352, 690), (320, 730)], 13, inkk()); rr(c, 400, 690, 190, 70, 20); fs(c, 'B9B8D4', 11)
def pageturn10(c, t, x, y, w, k, dark, light=0.0, sw=(0, 0), mitt=True, gone=0.0):
    """FEBRUARY on a wall, and a mitten at its corner. k: how far the corner is up (0..1)."""
    h = pageh10(w); P0 = (x + w, y + h); q = w / 7; P1 = (P0[0] - q * 1.25 * k, P0[1] - q * 1.05 * k)
    def fr(c):
        kitchen10(c, t); page10(c, x, y, w, t, 'FEBRUARY', '2027', first=1, n=28, xs=28, dark=dark); bx, by = box10(31, 1, w); X, Y = x + bx + sw[0] * q, y + by + .06 * q + sw[1] * q
        if light > .02: glow(c, X, Y, q * .95, rgb('FFD27A'), .62 * light); glow(c, X, Y, q * .32, rgb('FFE9A8'), .95 * light); disc(c, X, Y, q * .040); fillc(c, (1, 1, .92), light)
    def bk(c): kitchen10(c, t); page10(c, x, y, w, t, 'MARCH', '2027', first=1, n=31, dark=dark)
    if k > .004: bk(c); c.save(); c.rectangle(-900, -600, 3900, y + 600); c.rectangle(-900, -600, x + 900, 2600); c.clip(); fr(c); c.restore(); peel10(c, fr, lambda c: None, P0, P1, page=((x - 30, y - 200), (x + w, y - 200), (x + w, y + h), (x - 30, y + h)), lines=False)
    else: fr(c)
    line(c, [(x + w / 2, y - 60), (x + w / 2, y + .18 * q)], q * .10, inkk()) if False else None
    if mitt and gone < 1: mx, my = P1[0] + 20 + 900 * gone, P1[1] + 26 + 760 * gone; mitt10(c, mx + q * .12, my + q * .10, q * .62, -.62)
def m_next(c, t, u, d):
    """The next time you turn the page."""
    a, b = A('m7', 4) - .25, A('m7', 5) - .1; g = 1 - ease(ramp(t, a - .35, b)); k = .26 * ease(ramp(t, b, b + .7)); z = ease(ramp(t, A('m7', 8) - .2, S1('m7')))
    with light_('two', .92), Look(c, eas(u, d, 940, 1060), eas(u, d, 540, 560), eas(u, d, 1.0, 1.22), box=(0, 0, 2100, 1200)): pageturn10(c, t, 760, 70, 960, k + .02 * math.sin(t * 3) * (k > .2), .16, gone=g)
    glow(c, 1240, 460, 900, rgb('FFE0A0'), .10); vignette(c, .35)
def m_last(c, t, u, d):
    """And if there is a light in one of them."""
    on = ease(ramp(t, A('m7', 17) - .15, A('m7', 18) + .25)); st = A('m7', 23); dn = ease(ramp(t, st + .9, st + 2.0)); up = A('m7', 26) + 1.55; w1 = 1 - ease(ramp(t, up - .25, up)); w2 = ease(ramp(t, up, up + .2)); ph = t - A('m7', 17); sw = (.15 * math.sin(2 * math.pi * ph / 1.30) * w1, -.03 * abs(math.sin(2 * math.pi * ph / 1.30)) * w1 - .13 * math.sin(2 * math.pi * (t - up) / 1.10) * w2)
    k = (.30 + .05 * ease(ramp(t, S0('m7') + 5.0, st - .1)) + .008 * math.sin(t * 9)) * (1 - dn); g = ease(ramp(t, st + 2.0, st + 2.7)); q = 1960 / 7; z = eas(u, d, 1.0, 1.14)
    with light_('two', .90), Look(c, lerp(960, 985, ease(u / d)), lerp(560, 530, ease(u / d)), z): pageturn10(c, t, 20, 560 - (1.02 + 4.5 * .8) * q, 1960, max(0, k), .34, light=on, sw=sw, gone=g)
    vignette(c, .42); fade_out(c, u, d, .35)
SHOTS_F = [(S0('n6a') - .42, y_quiet), (S0('n6b') - .14, y_next), (A('n6b', 8) - .14, y_half), (S0('n6c') - .14, y_1952), (S1('n6c') + .16, y_faint), (WHIS[0] - .10, y_w1), (WHIS[1] - .10, y_w2), (WHIS[3] - .10, y_w3), (S0('n6d') - .14, y_run), (S0('n6e') - .14, y_waited), (A('n6e', 8) - .14, y_cord), (S0('n6f') - .14, y_sky), (A('n6f', 9) - .14, y_count), (S0('g2') - .14, y_ask), (S0('n6g') - .14, y_nod), (S0('m1') - .30, m_clock), (A('m1', 9) - .14, m_board), (S0('d1') - .14, m_dad), (S0('m2') - .14, m_pic), (S0('m3') - .14, m_roll), (A('m3', 8) - .14, m_sub), (S0('m4') - .14, m_ticket), (A('m4', 12) - .14, m_s), (S0('m5') - .14, m_gus), (A('m5', 15) - .14, m_early), (A('m5', 35) - .14, m_good), (A('m5', 41) - .14, m_four), (S0('m6') - .14, m_you), (S0('m7') - .16, m_next), (A('m7', 14) - .14, m_last)]
