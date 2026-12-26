"""Long 4, second part: night three (the slowest chase in the world) and night four (refrigerators, and a drum in the grass)."""
from L4_a import *

# ---------------- night three ----------------
def shuffle(t, v=3.4): return t * v
def s_lib3(c, t, u, d):
    T1 = A('n3a', 6) - (t - u); lawn4(c, t, 'three', 720, mo=(1560, 200, 90, 1.0), leaves=8)
    with Look(c, 960, 590, 1.0 + .05 * u / d, box=(-100, -40, 2020, 1180)):
        with light_('three'):
            b = library4(c, 1240, 900, 900); zed(c, 1240, b + 66, 320, FAM['dad'], t, 1, look=(.6 * math.sin(t * .7), .1)); him4(c, 420, 930, 430, t, 1, hands=((-.12, .16), (.20, .04)), mood='smug', look=(1, -.1), crouch=.25); hedge4(c, 200, 640, 960, 170, 0, t, 8)
    tag3(c, 'MR. MILLER', 1240, 330 + 150, 66, pop(u, T1, .22, 2), PAPER, 'C93A46', -.03) if False else tag3(c, 'MR. MILLER', 1560, 560, 66, pop(u, T1, .22, 2), PAPER, 'C93A46', .04); vignette(c, .48)
def bread(c, x, y, w, h, rot=0.0): c.save(); c.translate(x, y); c.rotate(rot); rr(c, -w / 2, -h / 2, w, h, h * .45); fill_stroke(c, rgb('E8B060'), 13); rr(c, -w / 2 + 16, -h * .30, w - 32, h * .52, h * .22); fillc(c, 'FFE9C0'); c.restore()
def s_ab(c, t, u, d):
    """How to move a zombie. The answer looks tasty."""
    o = lambda i: A('n3a', i) - (t - u); T3 = o(24); c.set_source_rgb(*rgb('20443A')); c.paint(); R = random.Random(2); [soft(c, R.uniform(0, W), R.uniform(0, H), 300, 60, (1, 1, 1), .05, R.uniform(-.5, .5)) for _ in range(12)]; c.rectangle(20, 20, W - 40, H - 40); c.set_source_rgb(*rgb('9A6A44')); c.set_line_width(52); c.stroke_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    ka, kb = pop(u, o(19) - .05, .22, 2), pop(u, o(22) - .05, .22, 2); chalk = rgb('F4F8EE'); s = 'HOW TO MOVE A ZOMBIE'; c.select_font_face('Schoolbell'); c.set_font_size(104); w_ = c.text_extents(s)[4]; text(c, s[:int(len(s) * clamp((u - .15) / 1.1))], 960 - w_ / 2, 176, 104, chalk, font='Schoolbell', align='l')
    if ka > .02: text(c, 'A', 330, 330, 150 * ka, chalk)
    if kb > .02: text(c, 'B', 1590, 330, 150 * kb, chalk)
    k = ease((u - o(22)) / .5)
    if k > .02: c.set_dash([30, 24]); line(c, [(530, 560), (lerp(530, 1360, k), 560)], 14, chalk); c.set_dash([])
    if k > .95: poly(c, [(1360, 520), (1430, 560), (1360, 600)]); fillc(c, chalk)
    with light_('dayz'): zed(c, 330, 870, 460, FAM['dad'], t, 1, arms='reach', look=(1, 0)) if ka > .1 else None; (c.save(), c.translate(1590, 850), c.scale(kb, kb), mbox4(c, 0, 0, 380, 'MILLER', 'C93A46', 1), c.restore()) if kb > .1 else None
    q = pop(u, T3 - .05, .3, 1.7)
    if q > .02: c.save(); c.translate(945, 610); c.scale(q, q); glow(c, 0, 0, 420, rgb('FFE08A'), .55); bread(c, 0, 210, 470, 100, .02); [oval(c, -190 + i * 76, 150 + 10 * math.sin(i * 2), 52, 24) or fill_stroke(c, rgb('7AC04A'), 9) for i in range(6)]; hero(c, 0, 190, 400, hands=((-.17, .12), (.17, .12)), mood='shock', look=(-1, 0)); rr(c, -215, 40, 430, 36, 12); fill_stroke(c, rgb('F6C445'), 10); bread(c, 0, -205, 450, 110, -.06 + .03 * math.sin(t * 4)); c.restore()
    vignette(c, .35)
def s_go(c, t, u, d):
    """Nineteen feet: the head turns. And go: he is gone. Not so fast: he comes back."""
    o = lambda i: A('n3b', i) - (t - u); T1, T2, T3 = o(0) + .35, o(3) - .05, o(4) - .12; k = ease((u - T1) / .2); run = clamp((u - T2) / .38); back = ease((u - T3) / .55); hx = 1010 + 60 * (1 - ease(u / .4)) if u < T2 else lerp(1010 + 1500 * run ** 1.5, 1230, back) if u > T3 else 1010 + 1500 * run ** 1.5; ph = (u - T2) * 40 if T2 < u < T2 + .5 else ((u - T3) * 10 if T3 < u < T3 + .55 else None)
    fe = None if ph is None else ((.13 * math.cos(ph), -.06 * max(0, math.sin(ph))), (-.13 * math.cos(ph), -.06 * max(0, -math.sin(ph))))
    lawn4(c, t, 'three', 720, mo=(1560, 200, 90, 1.0), leaves=8, trees=((-40, 700, 0, 3),))
    with light_('three'):
        b = library4(c, 380, 900, 820); zed(c, 520, 895, 400, FAM['dad'], t, 1, look=(lerp(-.3, 1.05, k), .0), arms='reach' if k > .5 else 'hang', walk=shuffle(u) if u > T2 else None)
        if hx < 2100: him4(c, hx, 905, 390, t, 1 if T2 < u < T3 else -1, feet=fe, hands=((-.16, .10), (.16, .10)), mood='calm' if u < T1 else ('scared' if u < T3 else 'smug'), look=(-1, 0) if not T2 < u < T3 else (1, 0), lean=.25 * run * (1 - back))
        if T2 < u < T2 + .9: [puff(c, 1060 + 90 * i + 60 * (u - T2), 880 - 40 * (u - T2) * i, 26 + 60 * (u - T2), Q('CFC8B8'), .7 * (1 - (u - T2) / .9)) for i in range(5)]
    tag3(c, '19 FEET', 800, 300, 96, pop(u, T1 - .3, .2, 2) * (1 - ease((u - T2) / .15)), PAPER, 'E8354A'); tag3(c, 'TOO FAST', 1230, 330, 84, pop(u, T3 + .1, .2, 2), INK, PAPER, .04); vignette(c, .45)
def chase(c, t, cx, z=1.0, y=620, dad=0, him=300, tod='three', extra=None, him_=None, dadkw=None, mo=(1540, 190, 84, 1.0), leaves=10):
    """Mr. Miller and what he is after. cx: camera, dad and him: where they walk, counted from the camera."""
    def fr(c):
        zed(c, cx + dad, YG + 128, 420, FAM['dad'], t, 1, arms='reach', **({'walk': shuffle(t), 'look': (1, .1)} | (dadkw or {})))
        (him_ or (lambda c, x: him4(c, x, YG + 134, 390, t, -1, feet=stepfeet(shuffle(t) * 1.0, -1), hands=((-.16, .10), (.18, .10)), mood='smug', look=(-1, 0))))(c, cx + him)
        if extra: extra(c)
    street4(c, t, tod, cx, z, y, mo=mo, front=fr, leaves=leaves, fog=.25, fogc='A8C0F0', solar=2)
def stepfeet(ph, face=1, st=.11): return ((st * math.cos(ph) * face, -.05 * max(0, math.sin(ph))), (-st * math.cos(ph) * face, -.05 * max(0, -math.sin(ph))))
def s_chase(c, t, u, d):
    T1 = A('n3c', 2) - (t - u); chase(c, t, 1500 + 42 * u, 1.15, 660, -330, 330, extra=lambda c: snail4(c, 1240 + 190 * u, YG + 196, 120, t))
    with Cam(c, max(.02, pop(u, T1 - .05, .25, 1.7)), 960, 250, rot=-.02): text(c, 'SLOWEST CHASE', 960, 230, 118, PAPER, stroke=18); text(c, 'IN THE WORLD', 960, 330, 78, SUN, stroke=14)
    vignette(c, .45)
def s_tie(c, t, u, d):
    def hm(c, x): him4(c, x, YG + 134, 390, t, -1, crouch=1.0, lean=-.35, hands=((-.10 + .02 * math.sin(u * 14), .30), (.0 - .02 * math.sin(u * 14), .30)), feet=((-.12, 0), (.10, 0)), mood='calm', look=(-.6, 1))
    chase(c, t, 2500 + 30 * u, 1.4, 700, -330 + 30 * u, 250 - 30 * u, him_=hm); vignette(c, .45)
def s_soup3(c, t, u, d):
    b = (u * 2.2) % 1; sp = math.sin(b * math.pi)
    def hm(c, x): bench4(c, x + 20, YG + 134, 250); r = him4(c, x, YG + 88, 390, t, -1, crouch=.5, feet=((-.16, .10), (.02, .10)), hands=((-.10, .10), (-.17, .06 - .14 * sp)), mood='happy', blink=1); sh = r['shoulder']; can4(c, sh[0] - 40, sh[1] + 72, 70, open_=1)
    chase(c, t, 3150 + 30 * u, 1.4, 700, -300 + 34 * u, 240 - 30 * u, him_=hm); vignette(c, .45)
def s_slip(c, t, u, d):
    """The slipper stays behind. He runs round, picks it up, and it flies."""
    o = lambda i: A('n3c', i) - (t - u); T1, T2 = o(24) - .1, o(29) - .05; cx = 3900 + 30 * u; sx = 3760; fl = clamp((u - T2) / .6)
    def hm(c, x):
        if u < T1: him4(c, x, YG + 134, 390, t, -1, feet=stepfeet(shuffle(t), -1), mood='shock', look=(-1, .6))
        else: k = ease((u - T1) / .45); ph = (u - T1) * 24; xx = lerp(cx + 330, sx - 60, k); him4(c, xx, YG + 176, 400, t, -1 if k < 1 else 1, feet=stepfeet(ph, -1) if k < 1 else None, hands=((-.16, .10), (.20, .05 if u < T2 else -.12)), mood='calm', look=(1 if k >= 1 else -1, 0))
    def ex(c):
        if u < T1 + .45: slipper4(c, sx, YG + 128, 74, 0, '8A5A3C')
        elif fl < 1: slipper4(c, lerp(sx + 20, cx + 20, fl), lerp(YG + 10, YG - 330, fl) - 260 * math.sin(math.pi * fl) + 200 * fl, 74, fl * 9, '8A5A3C')
    chase(c, t, cx, 1.35, 690, 20, 330, him_=hm, extra=ex, dadkw=dict(look=(1, .1), front=(lambda c: (c.save(), c.translate(0, -.36), slipper4(c, .02, 0, .16, .3, '8A5A3C'), c.restore())) if fl >= 1 else None)); vignette(c, .45)
def s_six(c, t, u, d):
    k = ease((u - .1) / (d - .4)); h = lerp(1290, 1530, k); map4(c, t, x=790, y=560, z=1.36, labels=0, chase=k, only=(('LIBRARY', 1010, 330), ('MAILBOX', 440, 760))); big_time4(c, *fmt(h), 1530, 300, 1); tag3(c, '6 BLOCKS', 1530, 460, 70, pop(u, .15, .2, 2)); tag3(c, '4 HOURS', 1530, 580, 70, pop(u, A('n3d', 5) - (t - u), .2, 2), PAPER, 'E8354A'); vignette(c, .3)
def s_backw(c, t, u, d):
    """Two fingers at his own eyes, then at him."""
    o = lambda i: A('n3d', i) - (t - u); g = ease((u - o(17)) / .25); p = ease((u - o(20)) / .25); tx = 5210 - 0 * u
    def hm(c, x): him4(c, x, YG + 134, 430, t, -1, feet=stepfeet(shuffle(t) * 1.1, -1), hands=((lerp(-.16, lerp(-.10, -.30, p), g), lerp(.10, lerp(-.20, -.10, p), g)), (.18, .10)), mood='smug', look=(-1, 0))
    chase(c, t, 4620 + 40 * u, 1.35, 690, -400, 190, him_=hm, extra=lambda c: trike4(c, 5260, YG + 140, 190)); vignette(c, .45)
def s_trike(c, t, u, d):
    """The tricycle has been there all along."""
    T1 = T_TRIKE - (t - u); v = u - T1; cx = 5200
    def hm(c, x):
        if v < 0: him4(c, lerp(4900, 5095, u / T1), YG + 134, 430, t, -1, feet=stepfeet(shuffle(t) * 1.2, -1), hands=((-.16, .10), (.18, .10)), mood='smug', look=(-1, 0))
        else: a = min(1, v / .34); c.save(); c.translate(5120 + 190 * a, YG + 120 - 150 * math.sin(math.pi * a)); c.rotate(1.45 * ease(a)); him4(c, 0, 0, 430, t, -1, feet=((-.16, -.10), (.14, -.04)), hands=((-.26, -.06), (.26, -.04)), mood='shock', look=(-1, 0)); c.restore()
    sh = 22 * math.exp(-max(0, v - .3) * 8) * math.sin(u * 70) * (v > .3)
    with Cam(c, 1, 960, 540, dx=sh, dy=sh * .6): chase(c, t, cx, 1.55, 730, -560, 0, him_=hm, extra=lambda c: trike4(c, 5190 + (30 * min(1, v / .3) if v > 0 else 0), YG + 150, 200, .10 * math.sin(min(1, max(0, v) / .3) * math.pi)))
    biteburst(c, 1190, 330, 220, 'CRASH', pop(v, .28, .16, 2.2) * (1 - ease((v - 1.2) / .15)), 'F2A83C') if v > .28 else None; vignette(c, .5)
def s_ten(c, t, u, d):
    """From the ground: he gets taller and taller, and the moon is behind his head."""
    o = lambda i: A('n3e', i) - (t - u); T2 = o(2) - .1; k = lerp(ease(u / 1.0) * .5, 1, ease((u - T2) / .6)); back4(c, t, 'three', 980, 300, (), (960, 330, 250, 1.0)); s = lerp(820, 1700, k); y = lerp(1130, 1560, k)
    with light_('three', .60): c.rectangle(-10, 975, W + 20, 300); fillc(c, Q('4E8A48')); [tree4(c, x, 1120, 900, LEAF[i], 5 + i, t) for i, x in enumerate((90, 1840))]; zed(c, 960 + 14 * math.sin(t * 2.4), y, s, FAM['dad'], t, 1, arms='hang', hands=((-.20, .02), (.20, .02)), look=(0, 1.0), walk=None, lean=.03 * math.sin(t * 2.4))
    c.save(); c.translate(0, H); [(line(c, [(960 + q * 620 + 60 * q, 60), (960 + q * 430, -150 + 10 * math.sin(t * 9 + q))], 190, INK), line(c, [(960 + q * 620 + 60 * q, 60), (960 + q * 430, -150 + 10 * math.sin(t * 9 + q))], 152, rgb('3A3F70')), c.new_path(), rr(c, 960 + q * 430 - 90, -260, 180, 170, 70), fill_stroke(c, EMBER, 20)) for q in (-1, 1)]; c.restore(); tag3(c, '10 FEET' if u < T2 else '5 FEET', 330, 240, 100, pop(u, .05, .2, 2) if u < T2 else pop(u, T2, .2, 2), PAPER, 'E8354A'); vignette(c, .55)
def s_bends(c, t, u, d):
    """Face to face."""
    k = ease(u / .9); back4(c, t, 'three', 1080, 300, (), (1500, 200, 110, 1.0))
    with light_('three', .74): r = lerp(210, 430, k); y = lerp(150, 470, k); line(c, [(960, y - r * 2.6), (960, y - r * .3)], r * 1.9, inkk()); line(c, [(960, y - r * 2.6), (960, y - r * .3)], r * 1.7, Q('C93A46')); head4(c, 960 + 6 * math.sin(t * 3), y, r, FAM['dad'], 1, look=(0, .8), tilt=.05 * math.sin(t * 1.4), t=t, seed=0)
    vignette(c, .6)
def hose4(c, x, y, s): [oval(c, x, y - i * s * .10, s * .5, s * .15) or (c.set_source_rgb(*inkk()), c.set_line_width(s * .15), c.stroke_preserve(), c.set_source_rgb(*Q('4EA84A')), c.set_line_width(s * .085), c.stroke()) for i in range(3)]; P = bez([(x + s * .48, y - s * .02), ((x + s * .9, y + s * .10), (x + s * 1.1, y - s * .20), (x + s * 1.5, y - s * .02))]); line(c, P, s * .15, inkk()); line(c, P, s * .085, Q('4EA84A')); line(c, [(x + s * 1.46, y - s * .03), (x + s * 1.64, y - s * .03)], s * .15, Q('F6C445'))
def s_over(c, t, u, d):
    """One foot, and then the other. He does not even look down."""
    o = lambda i: A('n3e', i) - (t - u); k = clamp((u - .25) / 2.3); x = lerp(700, 1240, k); ph = k * 2; f1 = clamp(ph) ; f2 = clamp(ph - .9); fe = ((lerp(-.10, .16, ease(f2)), -.30 * math.sin(math.pi * f2)), (lerp(-.02, .22, ease(f1)), -.30 * math.sin(math.pi * f1)))
    def fr(c):
        c.save(); c.translate(960, YG + 150); c.rotate(-math.pi / 2); him4(c, 0, 150, 400, t, 1, hands=((-.17, .12), (.17, .12)), mood='shock', look=(lerp(-1, 1, k), -.6)); c.restore(); zed(c, x, YG + 118, 520, FAM['dad'], t, 1, feet=fe, arms='reach', look=(1, 0), lean=.04); hose4(c, 1330, YG + 168, 120)
    street4(c, t, 'three', 1010, 1.25, 735, mo=(1500, 180, 84, 1), front=fr, leaves=8, fog=.25, fogc='A8C0F0'); tag3(c, 'YOU', 500, 610, 60, pop(u, o(14) - .05, .2, 2), INK, PAPER, -.05); tag3(c, 'GARDEN HOSE', 1500, 610, 60, pop(u, o(17) - .1, .2, 2), INK, PAPER, .04); vignette(c, .45)
def s_mbx(c, t, u, d):
    """Behind him: the mailbox, and four heads that turn."""
    k = ease((u - .5) / .45); z = lerp(1.30, 1.75, ease(u / d)); yard(c, t, 'three', lerp(820, 740, ease(u / d)), 690, z, lit=1, eaten=.45, garyin=lambda c: hethere(c, t), mid=lambda c: [zed(c, x, y, s, FAM[n], t, 1, look=(lerp(-.6, 1.05, clamp(k * 1.4 - i * .12)), 0), seed=i) for i, (n, x, y, s) in enumerate(MILL4)], fog=.3, fogc='A8C0F0', leaves=8, mo=(1500, 180, 80, 1.0)); glow(c, 860, 620, 620, rgb('FFE6A8'), .22 * k); vignette(c, .5)
def bighand(c, x, y, s, rot, col, slv, up=1, plaid=True):
    """A forearm and a hand, close. rot 0: it comes from below."""
    c.save(); c.translate(x, y); c.rotate(rot); line(c, [(0, s * .62), (0, s * 3.4)], s * 1.02, inkk()); line(c, [(0, s * .62), (0, s * 3.4)], s * .84, Q(slv))
    if plaid: c.save(); c.rectangle(-s * .42, s * .62, s * .84, s * 3); c.clip(); [(c.rectangle(-s * .5, s * (.7 + i * .34), s, s * .11), fillc(c, mix(Q(slv), inkk(), .42), .7), c.rectangle(-s * .5, s * (.86 + i * .34), s, s * .035), fillc(c, Q('F4C45A'))) for i in range(9)]; [(c.rectangle(q * s - s * .05, s * .6, s * .10, s * 3), fillc(c, mix(Q(slv), inkk(), .42), .7)) for q in (-.24, .10)]; c.restore()
    rr(c, -s * .54, s * .50, s * 1.08, s * .28, s * .1); fill_stroke(c, Q('F4EFE6'), s * .09, inkk()); [(line(c, [(q * s, 0), (q * s * 1.25, -s * .44)], s * .30, inkk())) for q in (-.33, -.11, .11, .33)]; c.new_path(); c.arc(0, s * .10, s * .46, 0, 2 * math.pi); fill_stroke(c, col, s * .10, inkk()); [(line(c, [(q * s, 0), (q * s * 1.25, -s * .44)], s * .17, col)) for q in (-.33, -.11, .11, .33)]; line(c, [(-s * .34, s * .12), (-s * .66, -s * .10)], s * .30, inkk()); line(c, [(-s * .34, s * .12), (-s * .66, -s * .10)], s * .17, col); c.restore()
def s_handh(c, t, u, d):
    """A small hand goes up. For a moment nothing happens. Then a very big one comes down."""
    v = t - T_HAND; k = ease(v / .55); up = ease(u / .9); back4(c, t, 'three', 1000, 300, (), (420, 230, 120, 1.0)); glow(c, 960, 560, 900, rgb('FFE6A8'), .10 + .42 * ease((v - .4) / .5))
    with light_('three', .84): col = Q(skinof(FAM['dad'], 1)); bighand(c, lerp(1500, 1040, k), lerp(-560, 505, k), 210, math.pi + .25 * (1 - k) - .18, col, 'C93A46'); bighand(c, 930, lerp(1300, 700, up), 120, .10, col, 'C93A46')
    if v > .45: q = ease((v - .45) / .35); [line(c, [(985 + math.cos(a) * 270, 580 + math.sin(a) * 240), (985 + math.cos(a) * (270 + 80 * q), 580 + math.sin(a) * (240 + 80 * q))], 13, rgb('FFE6A8'), 1 - ease((v - .8) / .5)) for a in [i * math.pi / 6 + .2 for i in range(12)]]
    vignette(c, .5)
MILL5 = [('tim', 445, YG + 104, 350), ('dad', 335, YG + 100, 350), ('mom', 560, YG + 100, 350), ('lily', 690, YG + 100, 350), ('ben', 810, YG + 100, 350)]
def millrow(c, t, x=560, y=YG + 100, s=350, order=('mom', 'ben', 'dad', 'tim', 'lily'), gap=(0, 128, 262, 388, 498), **k): return chain4(c, [(n, x + g, y, s) for n, g in zip(order, gap)], t, k.pop('z', 1), **k)
def s_quiet(c, t, u, d):
    yard(c, t, 'three', lerp(790, 820, ease(u / d)), 700, lerp(1.75, 1.6, ease(u / d)), lit=1, him=peek(t, 'calm', (-1, .3)) if False else None, front=lambda c: millrow(c, t, 560, YG + 118, 350, mood='sleep', look=(0, .4)), fog=.35, fogc='A8C0F0', leaves=8, wind=.4, mo=(1500, 180, 80, 1.0)); glow(c, 960, 600, 700, rgb('FFE6A8'), .24); vignette(c, .48)
def s_hard(c, t, u, d):
    """Mr. Miller would like to. He has no hand free."""
    b = .5 + .5 * math.sin(u * 5.5)
    def fr(c):
        millrow(c, t, 520, YG + 104, 350, mood=[None, None, None, None, None], look=[(1, .2), (1, .2), (1, .2), (1, .3), (1, .2)]); him4(c, 1200, YG + 134, 340, t, -1, hands=((-.15, .16), (.13, .17)), mood='smug', look=(-1, 0))
    yard(c, t, 'three', 850, 700, 1.7, lit=1, front=fr, fog=.3, fogc='A8C0F0', leaves=6, mo=(1500, 180, 80, 1.0)); tag3(c, 'SNAP', 1090, 420, 60, pop(u, .5, .16, 2) * (1 if (u * 1.2) % 1 < .5 else 0), INK, PAPER, -.05) if False else None; vignette(c, .45)
def s_ran(c, t, u, d):
    """What went wrong on Monday, drawn on the map."""
    o = lambda i: A('n3h', i) - (t - u); k1, k2 = ease((u - o(11)) / .8), ease((u - o(17)) / .6); W5 = [(520, 640), (520, 700), (1090, 700), (1090, 455), (1010, 455), (1010, 400)]; W6 = [(520, 660), (400, 700)]
    def ex(c):
        dotted(c, W5, 14, '2F6BD8', k1) if k1 > 0 else None; dotted(c, W6, 14, 'E8354A', k2) if k2 > 0 else None; p = along4(W5, k1); q = along4(W6, k2)
        with light_('dayz'): head4(c, p[0], p[1] - 40, 40, FAM['dad'], 0, seed=0, hair_leaf=False, look=(.8, 0)); [head4(c, q[0] - 60 + 34 * i, q[1] - 34 + 12 * (i % 2), 30, FAM[n], 0, seed=i, hair_leaf=False, look=(-.8, 0)) for i, n in enumerate(('mom', 'ben', 'lily', 'tim'))]
    map4(c, t, x=780, y=570, z=1.42, labels=0, extra=ex, only=None); tag3(c, '2', 1420, 170, 110, pop(u, o(15), .2, 2), PAPER, '2F6BD8'); tag3(c, '1', 330, 800, 110, pop(u, o(21), .2, 2), PAPER, 'E8354A'); tag3(c, 'GOOD PLAN', 960, 130, 80, pop(u, .15, .2, 2) * (1 - ease((u - o(11)) / .2)), INK, '9BE8A0'); vignette(c, .3)
def along4(P, k):
    L_ = [math.dist(a, b) for a, b in zip(P, P[1:])]; s = clamp(k) * sum(L_)
    for (a, b), l in zip(zip(P, P[1:]), L_):
        if s <= l: v = s / l; return lerp(a[0], b[0], v), lerp(a[1], b[1], v)
        s -= l
    return P[-1]
def s_prac(c, t, u, d):
    T1 = A('n3h', 28) - (t - u); c.set_source_rgb(*rgb('F7E2B0')); c.paint(); wash(c, (.05, .10, .28), .40); glow(c, 960, 500, 1000, rgb('FFF2C8'), .7); sheet4(c, 960, 720, 900, 'millers', -.02, 0); stamp(c, 'PRACTICE', 960, 560, 250, u - T1 + .04, rgb('E8354A'), -.12, PAPER); fact_tag(c, t, S0('n3h') + 6.6, S1('n3h') + .3, 'RED CROSS, READY.GOV', y=898); vignette(c, .35)
def s_five3(c, t, u, d):
    """Five who hold hands. And behind them the rest of the town."""
    P = [q for q in horde(21, 40, 900, 2700, (940, 1020), ((44, 262), (100, 300), (170, 340), (246, 380)))]; k = ease(u / d)
    yard(c, t, 'three', lerp(900, 1240, k), 600, lerp(1.2, .95, k), lit=1, eaten=.45, garyin=lambda c: hethere(c, t), front=lambda c: ([zed(c, x, y, s, ALL[i], t + i, 1, look=(-.6, 0), seed=i) for i, x, y, s in P], millrow(c, t, 260, YG + 120, 340, mood='sleep'), him4(c, 900, YG + 150, 330, t, 1, mood='calm', look=(1, 0))), fog=.35, fogc='A8C0F0', leaves=8, mo=(1500, 180, 80, 1.0)); tag3(c, '95 TO GO', 1330, 260, 100, pop(u, A('n3i', 3) - (t - u) - .05, .22, 2), INK, PAPER, .03); vignette(c, .45)
def s_homew(c, t, u, d):
    """The classroom wall: all of them made one."""
    c.set_source_rgb(*rgb('CFE0D0')); c.paint(); rr(c, 120, 60, 1680, 250, 12); fill_stroke(c, rgb('20443A'), 30, rgb('9A6A44')); text(c, 'HOMEWORK: MAKE A PLAN', 960, 218, 104, rgb('F4F8EE'), font='Schoolbell'); K = ('bowl', 'pike', 'millers', 'twins', 'gary', 'him', 'millers', 'bowl', 'twins')
    for i in range(6): x = 210 + i * 300; q = pop(u, .15 + i * .10, .22, 1.8); line(c, [(-50, 390), (W + 50, 390)], 9, INK) if i == 0 else None; sheet4(c, x, 640 + 12 * math.sin(t * 2 + i), 250, (('bowl', 'pike', 'millers', 'twins', 'bowl', 'pike')[i]), .04 * math.sin(t * 1.6 + i), None, q); (rr(c, x - 14, 440 + 12 * math.sin(t * 2 + i), 28, 62, 6), fill_stroke(c, rgb('E8B060'), 7)) if q > .5 else None
    vignette(c, .32)
def s_every3(c, t, u, d):
    """Behind every front door something glows."""
    cx = 1700 + 160 * u
    def fr(c):
        for i in range(-1, 8):
            x = i * LOTW + 290; k = pop(u, .15 + .16 * abs(x - 1100) / LOTW, .3, 1.6)
            if k > .02: yy = YG - 520 + 8 * math.sin(t * 2 + i); glow(c, x, yy, 300 * k, rgb('FFE6A8'), .55); line(c, [(x, yy + 130 * k), (x, YG - 330)], 9, rgb('FFE6A8'), .8); sheet4(c, x, yy, 230, ('bowl', 'pike', 'millers', 'twins')[i % 4], .05 * math.sin(i), i % 4, k)
    with_ = street4(c, t, 'three', cx, .82, 470, mo=(1500, 180, 80, 1.0), front=fr, leaves=8, fog=.3, fogc='A8C0F0'); vignette(c, .5); fade_out(c, u, d, .3)

# ---------------- night four ----------------
def s_read(c, t, u, d):
    k = ease(u / d); T1 = A('n4a', 8) - (t - u)
    def out(c): fromhouse4(c, t, 'four', 3300, 1.0, 860, leaves=4)
    with light_('four', .95): kitchen4(c, t, 'bowl', lerp(1240, 1330, k), 560, 1.25, sheet='bowl', tod='four', outside=out, dark=.55, holes=[(1560, 620, 620, .4)], actors=lambda c: (him4(c, 1290, 1030, 600, t, 1, hands=((-.02, .12), (.13, .02)), mood='calm', look=(1, -.1)), lamp4(c, 1290 + 80, 830, 120, 1.2, 1)))
    vignette(c, .5)
def side_sheet(c, u, who, x=330, y=560, w=520, rot=-.04, T0=.0): k = out_back((u - T0) / .3, 1.3); sheet4(c, lerp(-500, x, k), y, w, who, rot, 0) if u > T0 else None
def s_bowl(c, t, u, d):
    """Three and two are five."""
    o = lambda i: A('n4b', i) - (t - u); T1, T2 = o(7), o(10) + .25; k = ease((u - T1) / 1.1); lawn4(c, t, 'four', 700, mo=(1700, 170, 60, .6), leaves=8, px=100 * u)
    with light_('four'):
        flagpole4(c, 1010, 890, 720, t, .4); L_ = [('bowl0', 780), ('bowl2', 925), ('bowl3', 1070)]; R_ = [('bowl1', lerp(2050, 1215, k)), ('bowl4', lerp(2230, 1360, k))]
        if k < .98: [zed(c, x, 905, 420, FAM[n], t, 1, look=(1, 0), seed=i) for i, (n, x) in enumerate(L_)]; [zed(c, x, 905, 420, FAM[n], t, 1, look=(-1, 0), arms='reach', face=-1, walk=t * 6, seed=i) for i, (n, x) in enumerate(R_)]
        else: chain4(c, [(n, x, 905, 420) for n, x in L_ + R_], t, 1, mood='sleep', look=(0, .3))
        if k < 1: him4(c, lerp(1820, 1560, ease((u - T1) / 1.1)), 915, 340, t, -1, feet=stepfeet(t * 6, -1), mood='smug', look=(1, 0))
        else: him4(c, 1640, 915, 340, t, -1, mood='happy', look=(-1, 0))
    side_sheet(c, u, 'bowl', 330, 560, 500, -.05, .05); biteburst(c, 1070, 300, 200, 'STRIKE', pop(u, max(T1 + 1.1, T2), .18, 2), 'F2A83C'); haze4(c, t, 800, 150, 'F0B8C8', .3); vignette(c, .45)
def s_twin(c, t, u, d):
    """One on top, one at the bottom. It only takes a little push."""
    o = lambda i: A('n4b', i) - (t - u); T1 = o(21) - .05; k = clamp((u - T1) / .55); lawn4(c, t, 'four', 700, mo=(300, 180, 70, .7), leaves=8, trees=((1960, 760, 2, 4),))
    with light_('four'):
        p = slide4(c, 560, 905, 660, k ** 1.6); z1 = 330 * 1.25; end = k >= 1; zed(c, 1500, 905, z1, FAM['twin2'], t, 1, look=(-1, -.3) if not end else (0, .2), mood='sleep' if u > T1 + .8 else None, hands=((-.26, .10), (.15, .20)) if end else None)
        zed(c, p[0] if not end else 1388, p[1] + 26 if not end else 905, z1, FAM['twin1'], t, 1, look=(1, .3), tilt=.25 * math.sin(k * math.pi), feet=((.10, -.06), (.16, -.02)) if 0 < k < 1 else None, hands=((-.2, -.1), (.2, -.1)) if 0 < k < 1 else (((-.15, .20), (.26, .10)) if end else None), mood='shock' if 0 < k < 1 else ('sleep' if u > T1 + .8 else None))
        him4(c, 350, 912, 360, t, 1, hands=((-.14, .16), (.18, .0 if u > T1 - .3 else .12)), mood='smug', look=(.8, -.6)); broom4(c, 350 + 70, 700, 300, .75 + (-.16 * math.sin(clamp((u - T1 + .25) / .3) * math.pi)) + math.pi) if u > T1 - .6 else None
    haze4(c, t, 800, 150, 'F0B8C8', .3); vignette(c, .45)
def pikesit(c, t, x, y, s, cat=False, **k):
    """Mrs. Pike on her bench."""
    bench4(c, x + 70, y, 520); r = zed(c, x, y - 60, s, FAM['pike'], t, k.pop('z', 1), feet=((-.06, .06), (.08, .06)), hands=((-.10, .20), (.13, .18)) if cat else ((-.13, .26), (.13, .26)), **k); (cat4(c, x + 150, y - 128, 150, t, (-.6, .2), purr=1.0) if cat else None); return r
def s_pike(c, t, u, d):
    T1 = A('n4c', 7) - (t - u); lawn4(c, t, 'four', 700, mo=(1500, 180, 74, .7), leaves=9, trees=((1960, 760, 2, 4),))
    with light_('four'): pikesit(c, t, 1150, 905, 480, look=(1.0, .2))
    side_sheet(c, u, 'pike', 420, 540, 560, -.04, T1 - .5); haze4(c, t, 800, 150, 'F0B8C8', .3); vignette(c, .48)
def s_walter(c, t, u, d):
    """He is heavy, and he is not amused. She closes her eyes."""
    T1 = Z('n4c', 11) + .28 - (t - u); lawn4(c, t, 'four', 700, mo=(1500, 180, 74, .7), leaves=9, trees=((1960, 760, 2, 4),)); k = ease((u - T1 + .4) / .4)
    with Look(c, 1080, 620, 1.35, box=(-100, -40, 2020, 1180)):
        with light_('four'):
            on = u > T1; pikesit(c, t, 980, 905, 480, on, mood='sleep' if u > T1 + .35 else None, look=(.9, .3)); him4(c, 1420, 915, 380, t, -1, hands=((-.22, .02), (-.20, .08)) if not on else None, mood='calm' if not on else 'happy', look=(-1, 0)); (cat4(c, lerp(1360, 1130, k), 905 - lerp(170, 128, k) - 60 * math.sin(k * math.pi), 150, t, (0, 0)) if not on else None)
            if on: [heart_(c, 1130 + 40 * math.sin(i * 2 + t), 700 - 120 * ((u * .5 + i * .5) % 1), 44, Q('F07AA8', .95), .2 * math.sin(t * 3 + i)) for i in range(2)]
    tag3(c, 'WALTER', 1160, 300, 90, pop(u, A('n4c', 12) - (t - u) - .05, .2, 2), INK, PAPER, -.04); haze4(c, t, 800, 150, 'F0B8C8', .3); vignette(c, .48)
def s_skip(c, t, u, d):
    """Past number nine. He waves at the hedge."""
    o = lambda i: A('n4d', i) - (t - u); k = ease((u - o(4) + .6) / 1.5); x = lerp(2170, 1700, k); hx = lerp(2320, 1900, ease(u / 2.6)); wv = u > o(9) - .2
    yard(c, t, 'four', x, lerp(600, 640, k), lerp(1.15, 1.6, k), lit=0, eaten=.62, garyin=lambda c: garyhedge(c, t, 1600, 380, look=(1 if wv else -.4, .1), eaten=.62), front=lambda c: him4(c, hx, YG + 140, 340, t, -1, feet=stepfeet(t * 8, -1) if u < 2.6 else None, hands=((-.18, -.12 + .05 * math.sin(t * 9)), (.13, .17)) if wv else None, mood='happy' if wv else 'calm', look=(-1, 0)), fog=.3, fogc='F0B8C8', leaves=9, mo=(1500, 180, 74, .7)); vignette(c, .45)
def s_carrot4(c, t, u, d):
    k = ease((u - .25) / .5); T1 = .95; b = u > T1; back4(c, t, 'four', 900, 1300, (), (1560, 200, 80, .7))
    with light_('four', .86):
        c.rectangle(-10, 890, W + 20, 300); fillc(c, Q('5E9A48'))
        tree4(c, 1500, 1050, 1000, 'F2A83C', 5, t); r = zed(c, 1180, 1330, 1250, FAM['gary'], t, 1, look=(-1, .5) if not b else (-.4, .2), chew=1 if b else 0, talk=.8 if .6 < u < T1 else 0, hands=((-.16, .20), (.16, .20))); x, y = lerp(200, 700, k) - 60 * ease((u - 1.3) / .5), lerp(900, 600, k)
        line(c, [(x - 620, y + 360), (x - 40, y + 30)], 128, INK); line(c, [(x - 620, y + 360), (x - 40, y + 30)], 92, TEAL); carrot4(c, x + 120, y - 20, 210, 1.35, 0); c.new_path(); c.arc(x, y + 10, 78, 0, 2 * math.pi); fill_stroke(c, EMBER, 16)
    hedge = light_('four'); hedge.__enter__(); hedge4(c, 760, 2100, 1130, 200, .30, t, 5); hedge.__exit__(); tag3(c, 'EVERY NIGHT', 480, 260, 70, pop(u, A('n4d', 18) - (t - u) - .05, .2, 2), INK, PAPER, -.04); vignette(c, .48)
def s_couch(c, t, u, d):
    """His own. One place, one name."""
    o = lambda i: A('n4e', i) - (t - u); k = ease((u - o(6) + .45) / .5); k2 = ease((u - o(9) + .3) / .5)
    if k < .5:
        with light_('one', .95): kitchen4(c, t, 'his', lerp(1300, 1560, k * 2), 590, lerp(1.3, 1.8, k * 2), sheet='him', tod='four', dark=.45, holes=[(1560, 620, 640, .45)], actors=lambda c: him4(c, 1250, 1030, 580, t, 1, mood='calm', look=(1, 0)))
    else:
        c.set_source_rgb(*rgb('F2F0E8')); c.paint(); wash(c, (.10, .05, .22), .34); glow(c, 960, 500, 1000, rgb('FFE6A8'), .5)
        with Look(c, 960, lerp(500, 900, k2), 1.0): sheet4(c, 960, 760, 1180, 'him', .01, 2)
    vignette(c, .4)
def s_eighty(c, t, u, d):
    n, _ = together(t); map4(c, t, x=760, y=540, z=1.18, labels=0, dots=n / 80); wash(c, (.10, .03, .25), .22); q = pop(u, A('n4f', 3) - (t - u), .22, 2); tag3(c, '80', 1560, 480, 190, q, INK, '9BE8A0', .04); vignette(c, .35)
def s_twentym(c, t, u, d):
    room4(c, t, 'four', shapes=False); bust(c, 760, 420, 200, t, hands=((-1.1, 2.4), (1.2, 1.5)), mood='sad', look=(.8, .4), tilt=.05); q = pop(u, .15, .25, 1.6); c.save(); c.translate(1390, 520); c.scale(q, q); c.rotate(.04); rr(c, -270, -330, 540, 660, 16); fill_stroke(c, rgb('FFFBEF'), 14); [(c.new_path(), c.arc(-220 + i * 63, -330, 13, 0, 2 * math.pi), fill_stroke(c, rgb('D8DDEE'), 7)) for i in range(8)]; text(c, 'STILL MISSING', 0, -210, 62, INK, font='Patrick Hand'); text(c, '20', 0, 50, 260, rgb('E8354A')); [text(c, '?', -170 + 113 * i, 230, 110, rgb('B8B0C8')) for i in range(4)]; c.restore(); vignette(c, .42)
def s_radio5(c, t, u, d):
    with Cam(c, 1.18 + .04 * u, 1070, 600): s_radio4(c, t, u + 9, d, tag=False)
def s_fieldn(c, t, u, d):
    """There it lies, empty, on the other side of the river. The place where it will happen, and the outline of what will come down."""
    k = ease(u / max(.1, d - .3)); field4(c, t, 'four', lerp(1.0, 1.10, k), 960, 580, mo=(330, 170, 74, .7), score=('0', '0'), leaves=8); glow(c, 960, 860, 700, rgb('FFE6A8'), .16 + .10 * k); y = lerp(-60, 720, ease(u / max(.1, d - .5)))
    c.push_group(); heli4(c, 960, y, 420, t); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(.42); c.set_dash([26, 20]); oval(c, 960, 905, 420, 74); c.set_source_rgba(*rgb('FFE79A'), .9); c.set_line_width(10); c.stroke(); c.set_dash([]); tag3(c, 'FOOTBALL FIELD', 960, 160, 84, pop(u, A('r1', 11) - (t - u), .2, 2), INK, '9BE8A0', -.02); vignette(c, .45)
def s_radio4(c, t, u, d, tag=True):
    """The radio wakes up."""
    tk = talk_amt(L['r1'], t); T1 = A('r1', 11) - (t - u)
    with light_('four', .80): counter4(c, t, 'his', y=790); radio4(c, 700, 830, 620, t, 1 if u > .15 else 0, .9)
    [(c.new_path(), c.arc(540, 640, 170 + 260 * ((u * 1.1 + i / 3) % 1), 0, 2 * math.pi), c.set_source_rgba(*rgb('9FF0D8'), .55 * tk * (1 - ((u * 1.1 + i / 3) % 1))), c.set_line_width(9), c.stroke()) for i in range(3)]; bust(c, 1530, 470, 185, t, hands=((-1.0, 2.7), (1.1, 2.7)), mood='shock' if u < 2.0 else 'calm', look=(-1, .4)); glow(c, 700, 600, 700, rgb('9FF0D8'), .18)
    with light_('dayz'): pass
    if tag: tag3(c, 'SUNDAY, SUNRISE', 1420, 190, 66, pop(u, A('r1', 6) - (t - u), .2, 2), INK, 'FFE79A', .02)
    vignette(c, .42)
def s_pat(c, t, u, d):
    """The word stays in the room. Then he looks out, and there they are."""
    T1 = A('n4g', 1) - (t - u) - .15
    if u < T1: room4(c, t, 'four', shapes=False); bust(c, 960, 640, 210, t, hands=((-1.1, 2.7), (1.1, 2.7)), mood='calm', look=(0, -.7)); k = pop(u, .02, .3, 1.4); (text(c, 'PATIENTS', 960, 300, 190 * k, rgb('9BE8A0'), stroke=24, track=5) if k > .02 else None); vignette(c, .45); return
    v = u - T1; k = ease(v / (d - T1)); fromhouse4(c, t, 'four', lerp(1000, 1020, k), lerp(1.0, 1.20, k), lerp(870, 965, k), boxes=mbox2(980), road=lambda c, q: chain4(c, [(ALL[i], x, YG + 134, 336) for i, x in ((34, 1215), (45, 1345), (58, 1465))], t, mood='sleep', look=(0, .3)) if q == 0 else None, folk=lambda c: millrow(c, t, 640, NEAR + 26, 540, gap=(0, 196, 402, 596, 766), mood='sleep', look=(0, .3)), fog=.4, fogc='F0B8C8', leaves=9, wind=.5, mo=(1500, 180, 74, .7)); curtains(c, t, 1.0); glow(c, 960, 640, 560, rgb('FFE6A8'), .16); vignette(c, .5)
def s_field4(c, t, u, d):
    T1 = A('n4h', 11) - (t - u); k = ease(u / 1.6); map4(c, t, x=lerp(700, 1330, k), y=lerp(560, 430, k), z=lerp(1.25, 1.35, k), labels=1, only=(('PARK', 830, 536), ('FOOTBALL FIELD', 1665, 456)), k1=0); [ring_(c, 0, 0, 0, PAPER) for _ in ()]; q = pop(u, T1 - .05, .22, 2); tag3(c, '2 MILES', 960, 250, 120, q, PAPER, 'E8354A', -.03); wash(c, (.10, .03, .25), .12); vignette(c, .32)
def s_with1(c, t, u, d):
    """A sum that does not look good."""
    o = lambda i: A('n4h', i) - (t - u); c.set_source_rgb(*rgb('20443A')); c.paint(); c.rectangle(20, 20, W - 40, H - 40); c.set_source_rgb(*rgb('9A6A44')); c.set_line_width(52); c.stroke_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); chalk = rgb('F4F8EE'); T2 = o(20) - .05
    with light_('dayz'): head4(c, 420, 320, 105, FAM['dad'], 1, t=t); q = pop(u, T2, .25, 1.8); [head4(c, 260 + (i % 5) * 84 + 30 * (i // 5 % 2), 640 + (i // 5) * 78, 46, ALL[i * 3 + 2], 1, seed=i, t=t) for i in range(15) if u > T2 + i * .03]
    text(c, '=', 700, 360, 150, chalk); text(c, '4 HOURS', 1230, 372, 160, SUN) if u > o(18) - .1 else None; text(c, '=', 760, 770, 150, chalk) if u > T2 else None; text(c, '? ? ?', 1230, 790, 210, rgb('FF8A7A')) if u > T2 + .35 else None; vignette(c, .35)
def arrow4(c, x, y, w, s, sub, h=250, post=420):
    ink = inkk(); [(line(c, [(x + q * w * .30, y + h * .5), (x + q * w * .30, y + post)], 40, ink), line(c, [(x + q * w * .30, y + h * .5), (x + q * w * .30, y + post)], 22, Q('8A6A4A'))) for q in (-1, 1)]; poly(c, [(x - w * .5, y - h * .5), (x + w * .38, y - h * .5), (x + w * .56, y), (x + w * .38, y + h * .5), (x - w * .5, y + h * .5)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, Q('FFE79A'), 15, ink); text(c, s, x - w * .03, y - 4, h * .38, INK); text(c, sub, x - w * .03, y + h * .34, h * .26, Q('C93A46'))
def s_signs(c, t, u, d):
    """The way to the doctor is well signposted."""
    lawn4(c, t, 'four', 700, mo=(320, 180, 74, .7), leaves=8, trees=((-40, 760, 1, 4),))
    with light_('four'): arrow4(c, 900, 330, 900, 'THIS WAY', 'TO THE DOCTOR', post=560); [zed(c, 1300 - i * 380 - 150 * u, 920 + 14 * (i % 2), 440, ALL[(35, 41, 58, 49)[i]], t, 1, look=(-1, 0), face=-1, arms='reach' if i % 2 else 'hang', walk=t * 4 + i, seed=i) for i in range(4)]
    haze4(c, t, 800, 150, 'F0B8C8', .3); vignette(c, .45)
def s_orders(c, t, u, d):
    lawn4(c, t, 'four', 700, mo=(320, 180, 74, .7), leaves=8, trees=((1960, 760, 2, 4),)); q = .5 + .5 * math.sin(u * 22)
    with light_('four'):
        [zed(c, 1040 + i * 190, 890 + 18 * (i % 2), 450, ALL[(36, 47, 52, 60, 63)[i]], t, 1, look=(-.9, 0), seed=i, blink=1 if (u * 1.3 + i * .31) % 1 < .08 else 0) for i in range(5)]; him4(c, 420, 905, 470, t, 1, hands=((.12, -.16), (.20, -.14)), mood='cross', look=(1, 0), lean=.08); c.save(); c.translate(420 + 118, 905 - 470 * .74); c.rotate(-.05); poly(c, [(-20, -26), (120, -84), (120, 84), (-20, 26)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, Q('FFF6E9'), 13, inkk()); rr(c, -52, -30, 40, 60, 10); fill_stroke(c, Q('E8354A'), 11, inkk()); c.restore()
    [(c.new_path(), c.arc(560, 560, 150 + 90 * i + 40 * q, -.45, .45), c.set_source_rgba(1, 1, 1, .7 - .2 * i), c.set_line_width(12), c.stroke()) for i in range(3)]; haze4(c, t, 800, 150, 'F0B8C8', .3); vignette(c, .45)
def s_humm(c, t, u, d):
    """He remembers the kitchen. His mouth opens by itself."""
    T1 = A('n4i', 13) - (t - u); room4(c, t, 'four', shapes=False); k = ease((u - .2) / .4); bust(c, 700, 480, 230, t, hands=((-1.1, 2.6), (1.1, 2.6)), mood='calm' if u < T1 else 'shock', look=(.7, -.7), spark=ease((u - T1) / .2) if u > T1 else None)
    if k > .02:
        cloudbubble(c, 1420, 400, 760, 520, (880, 560), k); c.save(); c.translate(1420, 400); c.scale(.30 * k, .30 * k); c.rectangle(-820, -600, 1640, 1200); c.save(); c.clip(); c.translate(-960, -540)
        with light_('one', .92): kitchen4(c, t, 'his', 760, 380, 1.5, outside=lambda c: fromhouse4(c, t, 'one', 960, 1.0, 860, boxes=mbox2(), folk=lambda c: standing(c, t, near4four(), look=(.3, .1)), leaves=0, solar=0))
        c.restore(); c.rectangle(-820, -600, 1640, 1200); c.set_source_rgb(*INK); c.set_line_width(40); c.stroke(); c.restore()
    [hnote(c, 1180 + 130 * i + 20 * math.sin(t * 2 + i), 760 - 90 * ((u * .7 + i * .3) % 1) - 40 * (i % 2), 70, ('FFC23D', '9CC48A')[i % 2], .95 * (u > .6)) for i in range(5)]; vignette(c, .45)
def s_foll(c, t, u, d):
    """Along the pond, into the park. The notes come from the right."""
    x = 260 + 210 * u; lawn4(c, t, 'four', 690, mo=(1450, 180, 80, .7), leaves=9, px=260 * u, trees=((1500 - 200 * u, 700, 0, 3), (-500 - 200 * u + 900, 640, 2, 6)))
    with light_('four'): c.save(); c.translate(-190 * u, 0); pond4(c, t, 'four', 720, 420, 1420, 130); c.restore(); him4(c, x, 915, 430, t, 1, feet=stepfeet(t * 8), hands=((-.14, .16), (.17, .02)), mood='calm', look=(1, -.3)); lamp4(c, x + 92, 740, 130, 1.3, 1)
    glow(c, 1920, 620, 700, rgb('FFD27A'), .25 + .2 * u / d); [hnote(c, 1980 - 260 * ((u * .42 + i * .25) % 1.25), 400 + 60 * math.sin(i * 2 + u) - 70 * i % 200, 92, ('C9B0F0', '9CC48A', 'FFC23D')[i % 3], .9) for i in range(5)]; haze4(c, t, 790, 170, 'F0B8C8', .5); vignette(c, .5)
BPOS = [(-.40, 0, 0), (-.30, 1, 4), (-.20, 0, 1), (-.10, 1, 3), (0, 0, 18), (.10, 1, 14), (.20, 0, 2), (.30, 1, 6), (.40, 0, 9), (-.35, 1, 5), (-.25, 0, 10), (-.15, 1, 7), (-.05, 0, 8), (.05, 1, 17), (.15, 0, 11), (.25, 1, 12), (.35, 0, 13), (-.43, 1, 16), (.43, 1, 15)]
def slowu(t, i): return .5 + .5 * math.sin(t * 2 * math.pi / (SLOW * 4) + i * 1.3)
def bandstand(c, t, x=960, y=930, w=1280, s=310, z=1.0, u_=slowu, look=(0, 0), mood=None, n=19, tk=1.0, him=None):
    """The whole band in its pavilion. Nobody hurries."""
    fl = stand4(c, x, y, w, t, front=False); P = sorted(BPOS[:n], key=lambda q: -q[1])
    for a, row, i in P: musician(c, x + a * w, fl + (2 if row else 22), s * (.94 if row else 1.0), i, t * tk, u_(t, i), z, look=look if not callable(look) else look(i), mood=mood)
    stand4(c, x, y, w, t, back=False); return fl
def s_band(c, t, u, d):
    """There they are."""
    k = ease(u / 2.2); T1 = A('n4j', 19) - (t - u); lawn4(c, t, 'four', 740, mo=(1690, 150, 60, .7), leaves=10, trees=((40, 820, 0, 3), (1900, 860, 2, 4)))
    with Look(c, 960, lerp(700, 600, k), lerp(1.5, 1.0, k), box=(-100, -160, 2020, 1180)):
        with light_('four', .86): bandstand(c, t, 960, 925, 1240, 300)
    glow(c, 960, 640, 1000, rgb('FFD27A'), .20); haze4(c, t, 860, 130, 'F0B8C8', .35); q = pop(u, T1 - .05, .25, 1.7); (text(c, 'THE MARCHING PICKLES', 960, 178, 104 * q, rgb('FFE79A'), stroke=18, track=2) if q > .02 else None); vignette(c, .45)
def s_mid4(c, t, u, d):
    """Close: a slide that takes four seconds to come out, a triangle, a very long note."""
    T1 = A('n4j', 31) - (t - u); i = 0 if u < T1 - .1 else 1; lawn4(c, t, 'four', 900, mo=(300, 160, 70, .7), leaves=6, trees=()); glow(c, 960, 200, 900, rgb('FFD27A'), .28)
    with light_('four', .9):
        if i == 0: musician(c, 700, 1240, 1080, 3, t, clamp(u / 2.2), 1, look=(1, .1)); musician(c, 1560, 1300, 1050, 0, t, .5, 1, face=-1, look=(-.6, 0))
        else: v = u - T1; musician(c, 560, 1240, 1050, 7, t, .5 + .5 * math.cos(v * 1.6), 1, look=(.2, 0)); musician(c, 1300, 1230, 1050, 17, t, 1 if v < .8 else 0, 1, look=(1, .1))
    [hnote(c, 960 + 200 * math.sin(k * 2) + 60 * u, 300 - 40 * k + 30 * math.sin(t + k), 90, ('C9B0F0', '9CC48A')[k % 2], .7) for k in range(3)]; vignette(c, .5)
def grasspatch(c, t, tod='four'): c.set_source_rgb(0, 0, 0); c.paint(); light = light_(tod, .84); light.__enter__(); grad(c, 0, 0, 0, H, ((0, Q('6AA84E')), (1, Q('4A8A40')))); c.paint(); R = random.Random(6); [line(c, [(x, y), (x + R.uniform(-16, 16), y - R.uniform(30, 70))], 7, mix(Q('3F7A3C'), Q('CFE08A'), R.random() * .5), .8) for x, y in ((R.uniform(0, W), R.uniform(20, H + 40)) for _ in range(170))]; [leaf4(c, R.uniform(0, W), R.uniform(0, H), R.uniform(24, 52), R.uniform(0, 6), R.choice(LEAF), .13) for _ in range(22)]; light.__exit__()
def s_drumg(c, t, u, d):
    k = ease(u / d); grasspatch(c, t)
    with Look(c, 960, 540, 1.0 + .10 * k):
        with light_('four', .92): shadow4(c, 990, 800, 420, .5); drum4(c, 960, 500, 330, 0, -.12); mallet4(c, 1500, 640, 420, .9); [leaf4(c, x, y, 40, a, col, .13) for x, y, a, col in ((760, 330, .4, 'E8632E'), (690, 650, 2.0, 'F6C445'), (1240, 380, 3.3, 'C9403A'))]
    glow(c, 960, 480, 900, rgb('FFE6A8'), .18); vignette(c, .55)
def s_notime(c, t, u, d):
    """The place in the front row where nobody stands."""
    lawn4(c, t, 'four', 740, mo=(1690, 150, 60, .7), leaves=8, trees=((40, 820, 0, 3), (1900, 860, 2, 4)))
    with Look(c, 960, 640, 1.18 + .05 * u / d, box=(-100, -160, 2020, 1180)):
        with light_('four', .86): bandstand(c, t, 960, 925, 1240, 300); him4(c, 960, 1010, 330, t, 1, mood='calm', look=(-.8, -.4), hands=((-.14, .16), (.14, .16))) if False else None
    tag3(c, 'NO DRUMMER', 960, 190, 86, pop(u, .3, .2, 2), PAPER, 'E8354A', -.03); haze4(c, t, 860, 130, 'F0B8C8', .3); vignette(c, .48)
def s_sum(c, t, u, d):
    o = lambda i: A('n4l', i) - (t - u); lawn4(c, t, 'four', 740, mo=(1690, 150, 60, .7), leaves=6, trees=((1900, 860, 2, 4),)); wash(c, (.08, .03, .18), .25); bust(c, 640, 480, 210, t, hands=((-1.1, 2.5), (1.35, 1.6)), mood='calm' if u < o(3) else 'sad', look=(.9, .3), tilt=.06 * ease((u - o(10)) / .4)); c.save(); c.translate(1330, 520); c.rotate(.04); rr(c, -330, -340, 660, 680, 16); fill_stroke(c, rgb('FFFBEF'), 14); [(c.new_path(), c.arc(-270 + i * 77, -340, 14, 0, 2 * math.pi), fill_stroke(c, rgb('D8DDEE'), 7)) for i in range(8)]
    for i, (s, col, T_) in enumerate((('80', INK, 0), ('+ 19', INK, o(1)), ('99', rgb('1F8A52'), o(2) + .35))):
        q = pop(u, T_, .2, 1.8)
        if q > .02: text(c, s, 90, -170 + i * 150, 150 * q, col, align='c')
    if u > o(2) + .3: line(c, [(-200, 6), (250, 6)], 12, INK)
    q = pop(u, o(3), .25, 1.8); (text(c, '1 ALONE', 0, 270, 120 * q, rgb('E8354A')) if q > .02 else None); c.restore(); vignette(c, .45)
def shockring(c, x, y, v, n=3, col=PAPER, r=1500): [(c.new_path(), c.arc(x, y, 60 + r * out_cubic(clamp((v - i * .10) / .9)), 0, 2 * math.pi), c.set_source_rgba(*col, .75 * (1 - clamp((v - i * .10) / .9))), c.set_line_width(26 * (1 - clamp((v - i * .10) / .9)) + 4), c.stroke()) for i in range(n) if v > i * .10]
def s_stick(c, t, u, d):
    """His hand, the stick, and once, as hard as he can."""
    v = t - T_BOOM; k = ease((v + .55) / .35); hit = ease((v + .09) / .09) if v < 0 else 1; lawn4(c, t, 'four', 820, mo=(1690, 150, 60, .7), leaves=6, trees=((40, 820, 0, 3), (1900, 860, 2, 4))); sh = 26 * math.exp(-max(0, v) * 6) * math.sin(u * 80) * (v > 0); b = max(0, 1 - v / .4) if v > 0 else 0
    with Cam(c, 1.0 + .06 * b, 960, 540, dx=sh, dy=sh * .7):
        with light_('four', .92): drum4(c, 1180, 640, 330, b, 0)
        rot = lerp(lerp(-.2, -1.25, k), .62, hit) if v < 0 else .62 - .5 * ease(v / .3); hx, hy = lerp(lerp(700, 560, k), 800, hit) if v < 0 else 800 - 60 * ease(v / .3), lerp(lerp(820, 470, k), 690, hit) if v < 0 else 690 - 40 * ease(v / .3); bust(c, 430, 380, 200, t, hands=((-1.1, 2.7), None), mood='cross' if v < 0 else 'shock', look=(1, .4)); a = (430 + 160, 380 + 350); e = joint(*a, hx, hy, 230, 230, -1); line(c, [a, e, (hx, hy)], 122, INK); line(c, [a, e, (hx, hy)], 82, TEAL); mallet4(c, hx, hy, 400, rot + .9); c.new_path(); c.arc(hx, hy, 58, 0, 2 * math.pi); fill_stroke(c, EMBER, 14)
    if v > 0:
        wash(c, (1, .97, .85), .55 * max(0, 1 - v / .14)); shockring(c, 1180, 640, v); q = pop(v, 0, .14, 2.6)
        if v < 1.5: text(c, 'BOOM', 1180, 330, 270 * q * (1 - .0 * v), rgb('FFE79A'), stroke=34, track=6)
    vignette(c, .45)
def s_heads(c, t, u, d):
    """The whole town turns round, one after the other."""
    n = 6; k = min(n - 1, int(u / d * n)); v = u - k * d / n; q = ease((v - .02) / .16); lk = (lerp(.2, 1.1, q), 0)
    if k == 0: yard(c, t, 'four', 780, 690, 1.9, lit=0, front=lambda c: millrow(c, t, 540, YG + 118, 350, look=lk), leaves=4, mo=None)
    elif k == 1:
        lawn4(c, t, 'four', 700, mo=None, leaves=4)
        with light_('four'): chain4(c, [(n_, 420 + i * 270, 1060, 720) for i, n_ in enumerate(('bowl0', 'bowl2', 'bowl3', 'bowl1', 'bowl4'))], t, 1, look=lk)
    elif k == 2:
        lawn4(c, t, 'four', 700, mo=None, leaves=4)
        with light_('four'): chain4(c, [('twin1', 780, 1060, 1000), ('twin2', 1140, 1060, 1000)], t, 1, look=lk)
    elif k == 3:
        lawn4(c, t, 'four', 700, mo=None, leaves=4)
        with Look(c, 1080, 640, 1.8, box=(-100, -40, 2020, 1180)):
            with light_('four'): pikesit(c, t, 1000, 905, 480, False, look=lk); cat4(c, 1150, 777, 150, t, (lerp(-.5, 1.4, q), 0))
    elif k == 4: yard(c, t, 'four', 1625, 580, 2.6, lit=0, eaten=.62, garyin=lambda c: garyhedge(c, t, look=lk, eaten=.62, chew=0 if q > .3 else 1), leaves=4, mo=None)
    else:
        lawn4(c, t, 'four', 740, mo=None, leaves=4)
        with Look(c, 960, 700, 1.5, box=(-100, -160, 2020, 1180)):
            with light_('four', .9): bandstand(c, t, 960, 925, 1240, 300, look=lk, u_=lambda t, i: .5)
    vignette(c, .5); fade_out(c, u, d, .22) if k == n - 1 else None

SHOTS_B = [(CS[3], cardshot(3)), (o_('n3a', 2), s_lib3), (o_('n3a', 9), s_ab), (S0('n3b') - .15, s_go), (S0('n3c') - .10, s_chase), (o_('n3c', 10), s_tie), (o_('n3c', 16), s_soup3), (o_('n3c', 20), s_slip), (S0('n3d') - .10, s_six), (o_('n3d', 7), s_backw), (o_('n3d', 22, .12), s_trike), (S0('n3e') - .12, s_ten), (o_('n3e', 4, .15), s_bends), (o_('n3e', 7, .15), s_over), (S0('n3f') - .12, s_mbx), (S0('n3g') - .15, s_handh), (o_('n3g', 7, .10), s_quiet), (o_('n3g', 17, .10), s_hard), (S0('n3h') - .10, s_ran), (o_('n3h', 23), s_prac), (S0('n3i') - .12, s_five3), (o_('n3i', 6, .12), s_homew), (o_('n3i', 16, .10), s_every3),
    (CS[4], cardshot(4)), (o_('n4a', 2), s_read), (S0('n4b') - .10, s_bowl), (o_('n4b', 11), s_twin), (S0('n4c') - .10, s_pike), (o_('n4c', 10, .10), s_walter), (S0('n4d') - .10, s_skip), (o_('n4d', 13), s_carrot4), (S0('n4e') - .10, s_couch), (S0('n4f') - .12, s_eighty), (o_('n4f', 10, .10), s_twentym), (S0('r1') - .22, s_radio4), (o_('r1', 9, .12), s_fieldn), (o_('r1', 15, .12), s_radio5), (S0('n4g') - .12, s_pat), (S0('n4h') - .10, s_field4), (o_('n4h', 13, .10), s_with1), (S0('n4i') - .10, s_signs), (o_('n4i', 4), s_orders), (o_('n4i', 8, .12), s_humm), (S0('n4j') - .10, s_foll), (o_('n4j', 12, .15), s_band), (o_('n4j', 22), s_mid4), (S0('n4k') - .10, s_drumg), (o_('n4k', 8, .10), s_notime), (S0('n4l') - .10, s_sum), (S0('n4m') - .12, s_stick), (S0('n4n') - .10, s_heads)]
