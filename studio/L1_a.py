"""Long 1, first part: the opening and nights one and two."""
from L1_base import *

# ---------------- opening ----------------
def snowwall(c, t, u):
    """The front door open on a wall of snow that still shows the shape of the door."""
    c.rectangle(140, 260, 262, 540); fillc(c, 'DCE6FA'); grad(c, 140, 0, 402, 0, ((0, '9FB4E4', .9), (.25, 'E6EEFD', .3), (1, 'FFFFFF', .1))); c.rectangle(140, 260, 262, 540); c.fill()
    for i in range(1, 4): line(c, [(140 + 262 * i / 4, 266), (140 + 262 * i / 4, 794)], 7, rgb('A9BCE8'), .9)
    rr(c, 215, 320, 110, 110, 12); c.set_source_rgb(*rgb('B4C5EC')); c.fill_preserve(); c.set_source_rgb(*rgb('93A9DC')); c.set_line_width(8); c.stroke(); c.arc(366, 546, 17, 0, 2 * math.pi); fillc(c, '93A9DC'); [(rr(c, 136, 260 + 540 * q - 13, 110, 26, 9), fillc(c, 'B4C5EC')) for q in (.18, .80)]
    c.rectangle(140, 260, 262, 540); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke()
def lump(c, x, y, r, rot=0.0):
    pts = [(x + math.cos(a + rot) * r * q, y + math.sin(a + rot) * r * q * .82) for a, q in ((0, 1.1), (.9, .85), (1.7, 1.1), (2.7, .9), (3.5, 1.12), (4.4, .86), (5.4, 1.0))]; c.new_path(); c.move_to((pts[-1][0] + pts[0][0]) / 2, (pts[-1][1] + pts[0][1]) / 2)
    for (ax, ay), (bx, by) in zip(pts, pts[1:] + pts[:1]): c.curve_to(ax, ay, ax, ay, (ax + bx) / 2, (ay + by) / 2)
    c.close_path(); fill_stroke(c, rgb('F4F8FF'), 5, rgb('8FA3D8'))
def s_open(c, t, u, d):
    k = out_back((u - .34) / .26, 1.1) if u > .34 else 0; hit = u - .42; sh = 9 * max(0, 1 - abs(hit) * 4) if hit > 0 else 0
    with Look(c, 560, 562, 1.74 + .07 * ease(u / d) + (.05 * (1 - out_cubic(hit / .4)) if hit > 0 else 0), dx=sh * noise(t * 9), dy=sh * noise(t * 8, 2)):
        def act(c):
            if k > 0:
                snowwall(c, t, u); w = 262 * (1 - .84 * min(1, k)); poly(c, [(140, 260), (140 + w, 260 - 26 * min(1, k)), (140 + w, 800 + 34 * min(1, k)), (140, 800)]); fill_stroke(c, rgb('B5573C'), 12)
                for i in range(1, 4): line(c, [(140 + w * i / 4, 262), (140 + w * i / 4, 806)], 5, rgb('6B2E22'))
                R = random.Random(3)
                for i in range(13):   # a few lumps fall in
                    v = clamp((u - .5 - i * .035) / .5); x0 = 170 + R.uniform(0, 210); q = R.uniform(9, 26); yy = lerp(300 + R.uniform(0, 240), 828 + R.uniform(-6, 26), v * v); (lump(c, x0 + 40 * v * R.uniform(-1, 1.6), yy, q, i + v * 4)) if v > 0 else None
            he(c, 640 + 26 * ease((u - .42) / .25), 940, 600, True, hands=((.16, .06), (lerp(.34, .10, clamp(k)), lerp(.10, -.12, clamp(k)))) , lean=lerp(.10, -.16, clamp(k)), mood='shock' if k > .3 else 'calm', look=(.9, .1), feet=((-.10, 0), (.12, 0)))
        room(c, t, 'storm', 1, .8, 0, True, True, actors=act)
    vignette(c, .42)
def s_gate(c, t, u, d, tod='storm', plate='7 NIGHTS'):
    dn = clamp((u + .1) / .42) ** 2; hit = u - .32; sh = 12 * max(0, 1 - hit * 3.5) if hit > 0 else 0
    with Look(c, CX, 540, 1.10 + .05 * u / d, dx=sh * noise(t * 10), dy=sh * noise(t * 9, 1)): blit(c, peaks(tod), -190, -80); [snow_pine(c, x, y, s, TOP[tod], i) for i, (x, y, s) in enumerate(((180, 800, 430), (1760, 820, 500), (1560, 740, 300)))]; gate(c, 420, 880, 1040, t, dn, plate); flakes(c, t, 1.2, 1.4)
    vignette(c, .5)
def slots(c, t, u, d, tb, tm, count=False):
    """Seven nights, four bundles: the sum, as a picture."""
    blit(c, once(('slotwall',), W, H, lambda q: (logwall(q, W, -80, 800, 88, seed=9), planks(q, W, 800, H, seed=4)))); night(c, .62, [(CX, 500, 1150, .9, .8)])
    for i in range(7):
        x = CX + (i - 3) * 236; moon_icon(c, x, 262, 34, now=True, t=t + i)
        k = out_back((t - tb(i)) / .28, 1.7) if t > tb(i) else 0
        rr(c, x - 98, 398, 196, 306, 28); c.set_source_rgba(1, 1, 1, .07); c.fill_preserve(); c.set_source_rgba(1, 1, 1, .30); c.set_line_width(6); c.set_dash([16, 13]); c.stroke(); c.set_dash([])
        if i < 4 and k > 0:
            with Cam(c, max(.02, k), x, 600): bundle(c, x, 640 - 30 * (1 - min(1, k)), 182)
        if i >= 4 and t > tm: q = out_back((t - tm - (i - 4) * .09) / .25, 2); (c.rectangle(0, 0, 0, 0), cross_(c, x, 552, 44, q)) if t > tm + (i - 4) * .09 else None
def s_four(c, t, u, d):
    with Look(c, CX, 540, 1.03 + .03 * u / d): slots(c, t, u, d, lambda i: A('hook1', 11) - .12 + i * .13, A('hook1', 13) + .02)
    vignette(c, .5)
def s_bookpull(c, t, u, d):
    k = ease(ramp(u, .55, 1.5)); z = lerp(2.5, 2.9, ease(u / d))
    with Look(c, lerp(1890, 1975, ease(u / 1.2)), 395, z):
        room(c, t, 'storm', 0, .75, 0, True, True, bk=False, front=None, dark=.42)
        glow(c, 1982, 372, 170, SUN, .55 * ease(u / .8)); book(c, 1982, 372 + 10 * k, 108 * (1 + .30 * k), -.06 * math.sin(u * 7) * (1 - k) + .05 * k)
    vignette(c, .55)
def scribbles(c, n, seed=0, y0=150, rows=5, col=PENCIL):
    """Lines of handwriting too quick to read."""
    R = random.Random(seed * 7 + n)
    for j in range(rows):
        x = 60; y = y0 + j * 78
        while x < 640 - (j == rows - 1) * 250:
            w = R.uniform(50, 130); c.new_path(); c.move_to(x, y); m = int(w / 15)
            for i in range(m): c.curve_to(x + (i + .3) * 15, y - R.uniform(16, 40), x + (i + .7) * 15, y + R.uniform(4, 14), x + (i + 1) * 15, y - R.uniform(-4, 6))
            c.set_source_rgb(*col); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); x += w + 26
def nightpage(n, seed=1, rows=5):
    def f(c): text(c, f'NIGHT {n}', 60, 82, 62, PENCIL, font='Patrick Hand', align='l', bold=True); scribbles(c, n, seed, 180, rows)
    return f
def s_flips(c, t, u, d):
    v = u / d * 3.6; i = min(3, int(v)); fr = clamp((v - i) * 1.5) if i < 3 else 0
    spread(c, t, nightpage(i + 1, 1), nightpage(i + 2, 2, 4), z=1.0 + .05 * u / d, light=.8, flip=fr if fr < 1 else None); vignette(c, .5)
def page5(c, show=99, col=None):
    scrawl(c, "DON'T", 60, 268, 205, seed=3, show=99 if show > 0 else 0); scrawl(c, 'WALK', 84, 508, 215, seed=5, show=99 if show > 1 else 0); scrawl(c, 'OUT', 160, 748, 225, seed=9, show=99 if show > 2 else 0)
def s_words(c, t, u, d):
    tw_ = A('hook2', 22) - .05; k = ease(ramp(t, tw_ - .25, tw_ + .5)); z = lerp(1.0, 1.75, k); cx = lerp(CX, CX - 660, k); cy = lerp(520, 500, k)
    spread(c, t, nightpage(4, 1), lambda c: (text(c, 'NIGHT 5', 60, 82, 62, PENCIL, font='Patrick Hand', align='l', bold=True) if k < .5 else None, page5(c) if k > .97 else None), cx, cy, z, -.02, hands=False, light=1 - .8 * k)
    # the firelight never shows a whole word
    v = clamp((t - tw_ - .1) / 2.5) * 3; q = int(min(2.999, v)); K_ = ((1010, 130), (600, 440), (1210, 600), (740, 700)); e = ease(v - q); hx, hy = lerp(K_[q][0], K_[q + 1][0], e) + 14 * math.sin(t * 5), lerp(K_[q][1], K_[q + 1][1], e) + 10 * math.sin(t * 6.3); a = .55 + .45 * ease(ramp(t, tw_ - .6, tw_ + .05))
    night(c, a if t > tw_ - .6 else .50 * ease(u / .4), [(lerp(1350, hx, k), lerp(480, hy, k), lerp(620, 178, k), .55)], (.03, .02, .07)); vignette(c, .6)
def s_title(c, t, u, d):
    with Look(c, CX, 540, 1.16 - .10 * ease(u / d)):
        ext(c, t, 'storm', .34, .5, 1, 0, 960, 1010, 520, trees=(0, 1, 2, 3), amt=1); flakes(c, t, 1.0)
    wash(c, (.03, .04, .14), .30 * ease(u / .4)); out = ease(ramp(u, d - .38, d - .02)); g = cairo.LinearGradient(0, 330, 0, 500); tt = L['title'].t0 - .06
    for q, col in ((0, 'FFE79A'), (.45, 'FFC23D'), (1, 'FF6438')): g.add_color_stop_rgb(q, *rgb(col))
    k = out_back((t - tt) / .26, 1.6) if t > tt else 0
    if k > 0:
        with Cam(c, max(.02, k) * (1 - .25 * out), CX, 330 - 120 * out, rot=-.02 * (1 - ease((t - tt) / .3))): text(c, 'CAN YOU MAKE IT TO', CX, 262, 116, PAPER, stroke=17, track=2); text(c, 'MORNING?', CX, 470, 232, source=g, stroke=25, track=3)
    ts = A('title', 6) - .04
    if t > ts:
        sh = (t - ts) / .13; k = 1 - out; wx = W - 44 - (7 * 50 + 34) / 2; rr(c, lerp(wx - 192, CX - 470, k), lerp(34, 590, k), lerp(384, 940, k), lerp(68, 132, k), 60); c.set_source_rgba(*INK, .72 * ease((t - ts) / .2)); c.fill(); X_ = lambda i: lerp(wx, CX, k) + (i - 3) * lerp(50, 124, k); r_ = lerp(15.5, 38, k)
        for i in range(7):
            if sh > i: moon_icon(c, X_(i), lerp(68, 656, k), r_ * min(1.25, max(.05, out_back((sh - i) / 1.6, 2.4))), future=k < .12, t=t + i)
    vignette(c, .45)

# ---------------- chapter cards ----------------
CARDS = {1: dict(tod='dusk', depth=.05, roof=.12, lit=1, smk=.9), 2: dict(tod='storm', depth=.24, roof=.34, lit=1, smk=1), 3: dict(tod='deep', depth=.44, roof=.60, lit=0, fire=.85, smk=1), 4: dict(tod='grey', depth=.60, roof=1.0, lit=0, fire=.3, smk=.8, ice=1),
         5: dict(tod='deep', depth=.74, roof=.2, lit=0, fire=0, smk=0, slab=1), 6: dict(tod='clear', depth=.76, roof=.2, lit=0, fire=0, smk=0, slab=1, ice=1), 7: dict(tod='clear', depth=.76, roof=.2, lit=0, fire=.45, smk=.6, slab=1, ice=1)}
SNOWF = {1: .5, 2: 1.0, 3: 1.15, 4: .9, 5: 1.1, 6: 0, 7: 0}
def card(n):
    def f(c, t, u, d):
        K = dict(CARDS[n]); amt = SNOWF[n]
        if n == 2:
            a, b = A('n2a', 4) - .06, A('n2a', 6); K['lit'] = 1 if t < a else ((1 if int((t - a) * 17) % 3 else .15) if t < b else 0); K['fire'] = .8 if t >= b else 0; K['smk'] = 1
        with Look(c, CX, 540, 1.0 + .05 * u / max(d, 2.5), dy=0): ext(c, t, x=1330, y=905, s=860, trees=(0, 1, 3, 4), **K); moon(c, 1010, 170, 40) if n in (6, 7) else None; flakes(c, t, amt)
        grad(c, 0, 0, 1150, 0, ((0, (.03, .04, .14), .72), (1, (.03, .04, .14), 0))); c.paint(); big_night(c, u, n, 520, 560)
        left = max(0, 5 - n); sub = {4: 'FOUR BUNDLES', 3: 'THREE BUNDLES', 2: 'TWO BUNDLES', 1: 'LAST BUNDLE', 0: 'NO WOOD LEFT'}[left]
        for i in range(4): k = out_back((u - .35 - i * .07) / .22, 1.8); (log_icon(c, 520 + (i - 1.5) * 108, 768, 92 * min(1.15, k), 1 if i < left else 0) if u > .35 + i * .07 else None)
        q = ease((u - .6) / .25); (c.push_group(), text(c, sub, 520, 872, 50, SUN if left else EMBER, stroke=9, track=2), c.pop_group_to_source(), c.paint_with_alpha(q)) if u > .6 else None
        vignette(c, .42); fade_in(c, u, .22)
    f.__name__ = f'card{n}'; return f

# ---------------- night one ----------------
def s_drive(c, t, u, d):
    x = u * 620; blit(c, peaks('dusk'), -100 - x * .10, -80)
    P = TOP['dusk']; [snow_pine(c, (i * 330 - x * .55) % 2300 - 180, 730, 250 + 60 * (i % 3), P, i) for i in range(7)]
    c.rectangle(0, 790, W, H); grad(c, 0, 790, 0, H, ((0, 'E9C4D6'), (1, '8D6BA8'))); c.fill(); c.rectangle(0, 806, W, 96); fillc(c, '6B5590'); line(c, [(0, 806), (W, 806)], 6, INK, .5)
    [line(c, [((i * 260 - x * 2.2) % 2340 - 210, 854), ((i * 260 - x * 2.2) % 2340 - 60, 854)], 8, SUN_L, .7) for i in range(9)]
    car(c, 800 + 60 * u / d, 878 + 3 * math.sin(t * 17), 640, lights=1, cabin=.35, cover=.25, t=t, driver=dict(mood='happy', look=(.6, 0)), shade=.05, antenna=False)
    for i in range(5): xx = (i * 640 - x * 3.1) % 3200 - 400; snow_pine(c, xx, 1150, 620, P, 30 + i)
    flakes(c, t, .45, 2.2); vignette(c, .4)
def s_tracks(c, t, u, d):
    fill = ease(ramp(t, A('n1a', 13), A('n1a', 19) + .15)); dn = clamp((t - A('n1a', 9) - .05) / .38) ** 2; hit = t - A('n1a', 9) - .43; sh = 10 * max(0, 1 - hit * 3) if hit > 0 else 0
    with Look(c, CX, 560, 1.06 + .05 * u / d, dx=sh * noise(t * 10), dy=sh * noise(t * 9, 1)):
        blit(c, peaks('dusk'), -190, -80); [snow_pine(c, x, y, s, TOP['dusk'], i) for i, (x, y, s) in enumerate(((180, 800, 430), (1760, 820, 500), (1600, 740, 300), (330, 730, 260)))]
        for sg in (-1, 1):   # two tyre tracks coming towards us
            poly(c, [(960 + sg * 46, 742), (960 + sg * 66, 742), (960 + sg * 470, 1180), (960 + sg * 330, 1180)]); fillc(c, '7D6AA6', .85 * (1 - fill))
            for i in range(16): v = (i / 16) ** 1.7; yy = lerp(748, 1170, v); xx = 960 + sg * lerp(56, 400, v); line(c, [(xx - 10 - 54 * v, yy), (xx + 10 + 54 * v, yy + 4)], 2 + 9 * v, rgb('5C4A88'), .7 * (1 - fill))
        gate(c, 440, 872, 1000, t, dn); flakes(c, t, .6 + .6 * fill, 1.2)
    vignette(c, .45)
def s_nobars(c, t, u, d):
    c.set_source_rgb(*rgb('1A1746')); c.paint(); glow(c, CX, 480, 1100, rgb('7EA8FF'), .42); si = A('n1b', 5) - .05; hop = ease(ramp(t, si, si + .25))
    def scr(c):
        text(c, '4:40', -196, -452, 46, INK)
        for i in range(4): rr(c, 118 + i * 30, -462 - i * 11, 20, 14 + i * 11, 5); fillc(c, 'C9CEE4')
        cross_(c, 172, -470, 26, out_back((t - A('n1b', 3)) / .2, 2)) if t > A('n1b', 3) else None
        if hop < 1: c.push_group(); text(c, 'NO', 0, -120, 150, rgb('F0283C')); text(c, 'SERVICE', 0, 30, 118, rgb('F0283C')); c.pop_group_to_source(); c.paint_with_alpha(1 - hop)
        if hop > 0:
            c.push_group(); rr(c, -250, -380, 500, 96, 30); fillc(c, 'E4E9FF'); text(c, 'MY SISTER', 0, -314, 58, INK); rr(c, -236, -230, 472, 330, 44); fillc(c, TEAL)
            [text(c, s, 0, -152 + i * 66, 54, PAPER) for i, s in enumerate(('Going up to', 'the cabin!', 'Back Sunday.', ))]; text(c, 'YESTERDAY   SENT', 0, 60, 33, rgb('CFF3EA'))
            q = out_back((t - si - .5) / .25, 2); (tick_(c, 196, 122, 44, q)) if t > si + .5 else None; c.pop_group_to_source(); c.paint_with_alpha(hop)
    phone(c, CX, 520 + 10 * math.sin(t * 2.2), .80 * punch(u, .08), -.05 + .012 * noise(t * 2), scr)
    for s, x in ((-1, 660), (1, 1262)): c.save(); c.translate(x, 850); c.scale(.8, .8); c.rotate(s * .25); c.save(); c.scale(.8, 1); c.arc(0, 0, 150, 0, 2 * math.pi); c.restore(); fill_stroke(c, EMBER, 22); rr(c, -110, 120, 220, 90, 40); fill_stroke(c, PAPER, 20); rr(c, -130, 180, 260, 700, 60); fill_stroke(c, TEAL, 22); c.restore()
    vignette(c, .45)
def s_radio(c, t, u, d):
    k = A('n1b', 19) - .05; c.set_source_rgb(*rgb('2A1B3E')); c.paint(); glow(c, 760, 560, 1200, SUN, .32)
    with Cam(c, 1.0 + .06 * u / d, CX, 540):
        rr(c, -60, 830, 2100, 400, 20); fill_stroke(c, rgb('8D5A42'), 18); line(c, [(0, 866), (W, 866)], 8, rgb('C08A5E'), .7); radio(c, 720, 836, 880, 1, t)
        if t > k - .2:
            q = out_back((t - k + .2) / .25, 1.6)
            with Cam(c, max(.02, q), 1400, 420): bubble(c, 1450, 400, 560, 330, (-330, 70)); text(c, '7', 1450, 462, 240, EMBER) if t > k else None; text(c, 'NIGHTS', 1450, 536, 74, INK) if t > A('n1b', 20) - .05 else None
    vignette(c, .5)
def s_warm(c, t, u, d):
    """The stove catches, he warms his hands, then he sees the wood by the door: one move along the room."""
    f = ease(ramp(u, .15, .8)); p = ease(ramp(t, A('n1b', 26) - .1, A('n1b', 29) + .2)); z = ease(ramp(t, A('n1b', 29), S1('n1b') + .3)); tb = A('n1b', 34); hx = lerp(1160, 800, p)
    with Look(c, lerp(lerp(1330, 560, p), 510, z), lerp(620, 655, max(p * .3, z)), lerp(1.35, 1.95, max(p * .25, z))):
        room(c, t, 'storm', .9, f, 4, actors=lambda c: he(c, hx, lerp(930, 960, p), lerp(480, 520, p), hands=((.20, .06 + .01 * math.sin(t * 5)), (.27, .08 + .01 * math.sin(t * 5 + 1))), crouch=.45, lean=.10, mood='happy', look=(.8, .2)) if p < .02 else he(c, hx, lerp(930, 960, p), lerp(480, 520, p), True, mood='calm', look=(.9, .5), hands=((-.10, .20), (.13, -.02 if p > .9 else .16)), lean=.05, feet=walk(t, .12, .05, 9) if p < .98 else None))
        [spark4(c, x, y, 34 * abs(math.sin((t - tb) * 4 + i)), .95) for i, (x, y) in enumerate(((452, 622), (668, 640), (560, 598), (640, 760)))] if t > tb else None
    vignette(c, .42)
def s_math(c, t, u, d):
    pts = [A('n1c', 6) + .02, A('n1c', 7) - .02, A('n1c', 8) - .05, A('n1c', 9) - .08]; t2 = A('n1c', 9) + .55
    def tb(i): return S0('n1c') - 2
    with Look(c, CX, 540, 1.0 + .03 * u / d):
        slots(c, t, u, d, tb, t2)
        for i in range(4):
            if t > pts[i]: q = out_back((t - pts[i]) / .22, 2.2); x = CX + (i - 3) * 236; c.arc(x + 70, 420, 40 * min(1.2, q), 0, 2 * math.pi); fill_stroke(c, SUN, 9); text(c, str(i + 1), x + 70, 440, 54 * min(1.2, q), INK)
        i = sum(t > p for p in pts) - 1
        if t < t2:     # the counting mitten
            x = CX + (max(i, 0) - 3) * 236; a = pts[max(i, 0)]; x0 = CX + (max(i - 1, 0) - 3) * 236; xx = lerp(x0, x, ease((t - a + .12) / .2)); yy = 770 - 34 * math.exp(-((t - a) * 9) ** 2); c.save(); c.translate(xx, yy); rr(c, -52, 60, 104, 560, 40); fill_stroke(c, TEAL, 18); rr(c, -66, 46, 132, 60, 26); fill_stroke(c, PAPER, 16); c.arc(0, 0, 66, 0, 2 * math.pi); fill_stroke(c, EMBER, 17); rr(c, -21, -104, 42, 100, 21); fill_stroke(c, EMBER, 15); c.restore()
        if t > t2: stamp(c, '3 SHORT', CX + 2 * 236, 800, 108, t - t2 - .15, EMBER, -.05)
    vignette(c, .5)
def s_shelf(c, t, u, d):
    k = ease(ramp(u, .8, 1.5))
    with Look(c, 1910, 420, 1.75 + .12 * u / d):
        room(c, t, 'storm', 1, .7, 4, bk=False, actors=lambda c: None); bx, by = 1982 - 60 * k, 372 + 30 * k
        if u > .35: q = ease(ramp(u, .35, .75)); hx = lerp(1700, bx - 66, q); line(c, [(1560, 900), (hx - 60, by + 160), (hx, by + 20)], 84, INK); line(c, [(1560, 900), (hx - 60, by + 160), (hx, by + 20)], 60, TEAL); c.arc(hx, by + 14, 34, 0, 2 * math.pi)
        book(c, bx, by, 108 + 40 * k, .10 * k); (c.arc(lerp(1700, bx - 66, ease(ramp(u, .35, .75))) + 22, by + 26, 34, 0, 2 * math.pi), fill_stroke(c, EMBER, 11)) if u > .35 else None
    vignette(c, .42)
def pg_hearts(c):
    [heart_(c, x, y, s, rgb(col), r) for x, y, s, col, r in ((150, 170, 190, 'F2B8C6', -.2), (420, 130, 130, 'F47A8E', .25), (570, 300, 170, 'F2B8C6', .1), (300, 380, 220, 'E8354A', -.05), (110, 560, 120, 'F47A8E', .3))]; note(c, 'J + M 4ever', 330, 600, 70, -.08); note(c, 'cutest cabin!!', 200, 735, 64, .04)
def pg_fish(c):
    fish_(c, 340, 230, 430, rgb('BFE1FA'), -.06); note(c, 'caught THIS', 200, 420, 66, -.03); fish_(c, 360, 560, 230, rgb('FFD9A0'), .08); note(c, 'ok it was this', 180, 700, 62, .03); note(c, '- Bob', 470, 790, 70, -.06)
def s_hearts(c, t, u, d): spread(c, t, pg_hearts, pg_fish, z=.98 + .06 * u / d, rot=-.025); vignette(c, .45)
def dd_bundles(c):
    """R's little sum: seven moons, four bundles."""
    for i in range(7):
        x, y = 90 + i * 92, 210; c.new_path(); c.arc(x, y, 32, .6, 2 * math.pi - .4); c.set_source_rgb(*PENCIL); c.set_line_width(6); c.stroke()
        if i < 4: [(c.arc(x + dx, 360 + dy, 20, 0, 2 * math.pi), c.set_source_rgb(*PENCIL), c.set_line_width(5), c.stroke()) for dx, dy in ((-19, 12), (19, 12), (0, -20))]; line(c, [(x, 255), (x, 312)], 5, PENCIL)
        else: note(c, '?', x - 16, 388, 92, .1)
    note(c, '7 - 4 = uh oh', 130, 580, 92, -.05)
def s_page1(c, t, u, d):
    o = L['r1']; f = clamp((u - .15) / .55); z2 = ease(ramp(t, S0('n1e') - .15, S0('n1e') + .9)); z = lerp(1.02, 1.55, z2)
    def right(c):
        tip = written(c, o, t, 60, 165, 78, 620, 1.22, breaks=(2, 4, 8, 13)); done = t > S1('r1') + .15
        if t > S1('r1') + .1: k = clamp((t - S1('r1') - .1) / .3); c.save(); c.rectangle(400, 700, 260 * k, 200); c.clip(); scr = scrawl(c, '- R.', 430, 800, 120, seed=2, wild=.35); c.restore()
        if t > A('n1e', 5) - .06: q = ease((t - A('n1e', 5) + .06) / .35); c.save(); c.translate(545, 762); c.scale(1.25, 1); c.new_path(); c.arc(0, 0, 92, -2, -2 + 6.6 * q); c.restore(); c.set_source_rgb(*rgb('E8354A')); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        if tip and not done: pencil(c, tip[0] + 4, tip[1] + 4, .75, -.95)
    spread(c, t, (pg_fish if f < .5 else dd_bundles), (right if f > .5 else None), lerp(CX, CX - 470, z2), lerp(520, 300, z2), z, -.02, flip=f if 0 < f < 1 else None, hands=z2 < .3); vignette(c, .5)
def s_q1(c, t, u, d):
    te = S0('a1'); vgrad(c, [(0, '141A4C'), (1, '2A2350')]); snow(c, t, .4, .6, .35, (0,), 1.1)
    def pan(warm, doors):
        def f(c, t): c.save(); blit(c, peaks('storm'), -1150, -700); cutaway(c, 0, 222, 640, t, warm, .42, .9, doors=doors, who=lambda c: hero(c, -62, -6, 236, mood='cold' if not doors else 'happy', pack=False, look=(.5, .2)))
        def g(c, t): c.save(); f(c, t); c.restore(); c.restore(); snow(c, t, .4, .6, .6, (0, 1), .8) if 0 else None
        return g
    if t < A('q1', 3) - .1:
        with Look(c, CX, 540, 1.02 + .06 * u): blit(c, peaks('storm'), -190, -80); cutaway(c, CX, 900, 940, t, (.35, .35, .35, .35), .42, .9, who=lambda c: hero(c, -62, -6, 236, mood='calm', pack=False, look=(.4 * math.sin(t * 3), 0))); flakes(c, t, .8)
    else: duel(c, t, A('q1', 3) - .1, A('q1', 8) - .1, S1('q1') + .05, te, 1, (pan((.42, .40, .40, .40), 0), pan((1, .05, .05, .08), 1)), ('THE WHOLE CABIN', 'JUST ONE ROOM'))
    vignette(c, .4)
def s_door2(c, t, u, d):
    """The door shuts, and the camera drops to the crack under it."""
    k = ease(ramp(u, .1, .55)); dn = ease(ramp(t, A('a1', 5) + .15, A('a1', 7) + .1)); tk = ease(ramp(t, A('a1', 6) + .1, A('a1', 10) + .1))
    with Look(c, lerp(2210, 2290, dn), lerp(560, 735, dn), lerp(1.42, 2.25, dn)):
        def act(c):
            c.rectangle(2190, 280, 230, 520); fillc(c, '16173C'); x0 = 2190; w = 230 * lerp(.25, 1, k); poly(c, [(2420, 280), (2420 - w, 280 - 22 * (1 - k)), (2420 - w, 800 + 30 * (1 - k)), (2420, 800)]); fill_stroke(c, rgb('8E6A9E'), 12); [line(c, [(2420 - w * i / 3, 282), (2420 - w * i / 3, 806)], 6, rgb('4E3560')) for i in (1, 2)]
            c.arc(2420 - w * .14, 546, 15, 0, 2 * math.pi); fill_stroke(c, rgb('F0C05A'), 8); he(c, lerp(2010, 2110, k) - 260 * dn, 950, 540, hands=((.22, .06), (.27, .10)), lean=.22, mood='smug', look=(.9, 0), feet=walk(t, .10))
        room(c, t, 'storm', 1, .9, 4, actors=act)
        if tk > 0: towel_(c, t, tk)
    vignette(c, .42)
def towel_(c, t, k):
    if 1:
        c.save(); c.rectangle(2100, 600, 90 + 300 * k, 400); c.clip(); x, y, w = 2190, 800, 230; c.new_path(); c.move_to(x - 40, y + 14); c.curve_to(x - 46, y - 40, x + 30, y - 46, x + w * .3, y - 34); c.curve_to(x + w * .5, y - 54, x + w * .7, y - 30, x + w + 20, y - 40); c.curve_to(x + w + 56, y - 34, x + w + 50, y + 12, x + w + 30, y + 14); c.close_path(); fill_stroke(c, rgb('F2B8C6'), 11); lines(c, [[(x + w * q, y - 30), (x + w * q + 14, y + 6)] for q in (.12, .34, .56, .78, .95)], 9, rgb('E8354A'), .9); c.restore()
        hx = 2190 - 10 + 240 * k; [line(c, [(hx - 130 + dx, 1010), (hx + dx, 800 + dy)], 62, INK) or line(c, [(hx - 130 + dx, 1010), (hx + dx, 800 + dy)], 44, TEAL) or c.arc(hx + dx + 4, 786 + dy + 5 * math.sin(t * 24 + dx), 30, 0, 2 * math.pi) or fill_stroke(c, EMBER, 9) for dx, dy in ((-46, 6), (14, 0))]
        if k < .97: [line(c, [(2160 + i * 60 - 40 * ((t * 1.6 + i * .3) % 1), 838 + 9 * i % 20), (2200 + i * 60 - 40 * ((t * 1.6 + i * .3) % 1), 838 + 9 * i % 20)], 6, (.8, .9, 1), .7 * (1 - k)) for i in range(4)]
def s_blanket(c, t, u, d):
    k = out_back((u - .55) / .4, 1.2) if u > .55 else 0
    with Look(c, 960, 520, 1.5 + .05 * u / d):
        def act(c):
            if k > 0:
                c.save(); c.rectangle(700, 200, 600, 60 + 420 * k); c.clip(); y1 = 230 + 404 * min(1.08, k); c.new_path(); c.move_to(768, 230); c.line_to(1158, 230); c.line_to(1162, y1); c.curve_to(1080, y1 - 16, 1020, y1 + 12, 960, y1); c.curve_to(900, y1 - 12, 840, y1 + 12, 762, y1); c.close_path(); fill_stroke(c, rgb('3E5FB8'), 13); [line(c, [(772, yy), (1156, yy)], 15, (SUN, EMBER, PAPER, SUN, EMBER)[i], .95) for i, yy in enumerate(300 + j * 76 for j in range(5)) if yy < y1 - 14]; c.restore()
            chair(c, 700, 930, 300); he(c, 706, 780, 500, hands=((.16, -.16), (.30, -.12 + .05 * math.sin(t * 8))), mood='smug', look=(.8, -.4))
        room(c, t, 'storm', 1, .9, 4, tbl=False, actors=act)
    vignette(c, .42)
def s_fight(c, t, u, d):
    k = A('n1f', 7) - .05; push = ease(ramp(t, k, k + .5)); c.set_source_rgb(*rgb('241A44')); c.paint(); blit(c, once(('slotwall',), W, H, lambda q: None)); night(c, .45); glow(c, CX, 560, 900, rgb('FF8A3A'), .55 + .25 * push)
    for sg in (-1, 1):     # the cold grows in from both sides, and gets pushed back
        for q, a, col in ((0, .55, '3E6BC9'), (90, .60, '7FB2F0'), (200, .75, 'D9F0FF')):
            R = random.Random(7 + q); ex = lerp(430, 900, push) + q; c.new_path(); c.move_to(CX + sg * 1200, -40)
            for i in range(15): y = -30 + i * 80; w = R.uniform(30, 150) * (1 - .5 * push) + 14 * math.sin(t * 2.4 + i + q); c.line_to(CX + sg * (ex + 60), y); c.line_to(CX + sg * (ex - w), y + 40)
            c.line_to(CX + sg * 1200, 1160); c.close_path(); fillc(c, col, a)
    stove_body(c, CX, 960, 520, .75 + .35 * push, t); b = t * 13
    for sg in (-1, 1):
        e = (260 + 120 * push * max(0, math.sin(b + (0 if sg > 0 else math.pi)))) * sg; x0, y0 = CX + sg * 262, 640; n = 9; pts = [(lerp(x0, CX + sg * 60 + e, i / n), 640 + (18 if i % 2 else -18)) for i in range(n + 1)]; line(c, pts, 20, INK); line(c, pts, 9, rgb('C9D0EE')); gx = CX + sg * 60 + e + sg * 52; c.save(); c.translate(gx, 636); c.scale(sg, 1); rr(c, -62, -50, 40, 100, 14); fill_stroke(c, PAPER, 12); oval(c, 22, -4, 74, 64); fill_stroke(c, EMBER, 14); oval(c, -4, 34, 34, 24, -.4); fill_stroke(c, EMBER_D, 11); c.restore()
    vignette(c, .5)
def s_feed(c, t, u, d):
    k = ease(ramp(u, .5, 1.0)); th = 1.1
    with Look(c, 1330, 640, 1.42 + .05 * u / d):
        def act(c):
            p = sit(c, 1130, 965, 350, t, mood='tired', look=(.9, -.1), hug=.4)
            if u < th + .3: v = clamp((u - .55) / .5); x, y = lerp(1230, 1420, v), lerp(850, 706, v) - 90 * math.sin(math.pi * v); c.save(); c.translate(x, y); c.rotate(v * 5); rr(c, -42, -16, 84, 32, 14); fill_stroke(c, rgb('C98A4B'), 9); c.restore()
        room(c, t, 'storm', 1, .55 + .5 * ease(ramp(u, th, th + .5)), 3, True, True, sdoor=1 if u < th + .5 else 0, dark=.50, actors=act)
        [spark4(c, 1440 + 60 * math.cos(i * 1.3), 650 - 130 * clamp((u - th) * 1.4) * (1 + .2 * (i % 3)), 13, max(0, 1 - (u - th) * 1.5)) for i in range(7)] if u > th else None
    vignette(c, .48)
def zzz(c, x, y, t, s=1.0):
    for i in range(3): v = (t * .45 + i / 3) % 1; text(c, 'Z', x + 60 * v * s + 12 * math.sin(t * 2 + i), y - 170 * v * s, (34 + 46 * v) * s, PAPER, stroke=7 * s) if .04 < v < .94 else None
def s_sleep(c, t, u, d):
    with Look(c, 1330, 640, 1.42):
        def act(c):
            c.save(); c.translate(1160, 930); rr(c, -200, -58, 420, 82, 40); fill_stroke(c, rgb('3E5FB8'), 12); [line(c, [(-130 + i * 86, -52), (-130 + i * 86, 18)], 13, (SUN, EMBER, PAPER, SUN)[i]) for i in range(4)]; head(c, -214, -52, 74, blink=1, mood='calm', tilt=-1.25, halo=False); c.restore()
        room(c, t, 'grey', 0, .12, 3, False, True, dark=.10, actors=act); zzz(c, 960, 800, t, .9)
    vignette(c, .35)
def s_routine(c, t, u, d):
    """Night turns to day in the same picture: he feeds the fire, then he sleeps."""
    sw = A('n1g', 8) - .06; k = ease((t - sw + .16) / .32) if t > sw - .16 else 0
    if k < 1: s_feed(c, t, u, d)
    if k > 0: c.push_group(); s_sleep(c, t, max(0, t - sw), 1.5); c.pop_group_to_source(); c.paint_with_alpha(k)
def s_cozy(c, t, u, d):
    with Look(c, 1290, 600, lerp(1.28, 1.10, ease(u / d)), box=ROOM_BOX):
        def act(c): p = sit(c, 1150, 965, 350, t, mood='happy', cross=True, look=(.6, 0)); cup(c, 1262, 906, 78, 0, 0, 'E8354A', 1, t)
        room(c, t, 'storm', 1, 1, 3, True, True, dark=.44, actors=act)
    vignette(c, .48); wash(c, (1, .86, .60), .34 * ease(ramp(u, d - .8, d)))

SHOTS_1 = [(0, s_open), (A('hook1', 3) - .06, s_gate), (A('hook1', 9) - .08, s_four), (S0('hook2') - .05, s_bookpull), (A('hook2', 9) - .05, s_flips), (A('hook2', 17) - .06, s_words), (S0('title') - .34, s_title),
           (CS[1], card(1)), (A('n1a', 2) - .05, s_drive), (A('n1a', 7) - .06, s_tracks), (S0('n1b') - .05, s_nobars), (A('n1b', 15) - .06, s_radio), (A('n1b', 21) - .05, s_warm), (S0('n1c') - .06, s_math),
           (S0('n1d') - .06, s_shelf), (A('n1d', 7) - .05, s_hearts), (A('n1d', 14) - .10, s_page1), (S0('q1') - .06, s_q1), (A('a1', 2) - .05, s_door2), (A('a1', 11) - .05, s_blanket), (S0('n1f') - .06, s_fight),
           (S0('n1g') - .06, s_routine), (A('n1g', 12) - .06, s_cozy)]

# ---------------- night two ----------------
def lantern_holes(x, y, r=430): return [(x, y, r, .85), (x, y, r * .5, .8, .6)]
def s_fridge(c, t, u, d):
    q = A('n2a', 10); hum = 1 - ease(ramp(t, q - .1, q + .25)); wob = .012 * math.sin(t * 46) * hum
    with Look(c, 750, 560, 1.32 + .05 * u / d, box=KITCHEN_BOX):
        kitchen(c, t, 0, 0, wob, 'storm', actors=lambda c: (he(c, 830, 960, 560, True, hands=((-.10, .16), (.20, .02)), mood='scared', look=(.9, .1)), lantern(c, 830 - .20 * 560, 960 - 560 * .56 + 90, 100)), dark=.66, torch=lantern_holes(720, 740, 620))
        glow(c, 718, 745, 330, SUN, .42 * flick(t))
        for i in range(3): v = (t * 1.2 + i / 3) % 1; (c.new_path(), c.arc(270, 520, 40 + 130 * v, math.pi * .82, math.pi * 1.18), c.set_source_rgba(1, 1, 1, .6 * (1 - v) * hum), c.set_line_width(8), c.stroke(), c.new_path(), c.arc(570, 520, 40 + 130 * v, -math.pi * .18, math.pi * .18), c.stroke())
    vignette(c, .5)
def food(c, kind, x, y, s):
    c.save(); c.translate(x, y); c.scale(s / 100, s / 100)
    if kind == 'milk': rr(c, -34, -110, 68, 110, 8); fill_stroke(c, PAPER, 9); poly(c, [(-34, -108), (34, -108), (22, -140), (-22, -140)]); fill_stroke(c, PAPER, 9); c.rectangle(-30, -66, 60, 34); fillc(c, '4C8BE8'); text(c, 'MILK', 0, -40, 25, PAPER)
    elif kind == 'eggs': rr(c, -86, -34, 172, 34, 8); fill_stroke(c, rgb('B9A6C9'), 9); [(oval(c, -60 + i * 40, -40, 17, 22), fill_stroke(c, PAPER, 7)) for i in range(4)]; rr(c, -86, -28, 172, 28, 8); fill_stroke(c, rgb('CDBBDD'), 9)
    elif kind == 'cheese': poly(c, [(-60, 0), (60, 0), (60, -50), (-60, -14)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, SUN, 9); [(oval(c, a, b, 9, 7), fillc(c, 'E09A1E')) for a, b in ((20, -18), (42, -34), (-14, -10))]
    elif kind == 'jam': rr(c, -30, -72, 60, 72, 12); fill_stroke(c, rgb('C2284B'), 9); rr(c, -34, -88, 68, 22, 6); fill_stroke(c, SUN, 8); rr(c, -22, -50, 44, 28, 4); fillc(c, PAPER)
    elif kind == 'saus': [sausage_link(c, -54 + i * 54, -14 - 12 * (i % 2), 62, .3 * (-1) ** i, 7) for i in range(3)]
    elif kind == 'apple': c.arc(0, -30, 30, 0, 2 * math.pi); fill_stroke(c, rgb('E8354A'), 9); line(c, [(0, -58), (8, -76)], 8, INK)
    c.restore()
def s_full(c, t, u, d):
    """From inside the fridge, looking out at him."""
    c.set_source_rgb(*rgb('141033')); c.paint(); glow(c, CX, 420, 700, SUN, .42 * flick(t))
    with Cam(c, 1.02 + .05 * u / d, CX, 540):
        bust(c, CX, 470, 175, t, hands=((-1.9, 1.3), (1.9, 1.3)), mood='happy', look=(.7 * math.sin(t * 2.6), .5), bends=(1, -1)); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.rectangle(-60, -60, W + 120, H + 120); rr(c, 430, -20, 1060, 1200, 70); fillc(c, 'BFE3DA'); c.set_fill_rule(cairo.FILL_RULE_WINDING); rr(c, 430, -20, 1060, 1200, 70); c.set_source_rgb(*INK); c.set_line_width(18); c.stroke()
        for yy in (330, 640, 900): rr(c, 300, yy, 1320, 30, 10); fill_stroke(c, rgb('E9FBF6'), 12); 
        for k, x, y, s in (('milk', 560, 330, 130), ('jam', 1380, 330, 120), ('cheese', 700, 330, 110), ('eggs', 1230, 330, 120), ('saus', 640, 640, 150), ('apple', 1400, 640, 130), ('milk', 1290, 640, 120), ('saus', 1330, 900, 160), ('eggs', 620, 900, 140), ('jam', 820, 900, 120), ('cheese', 1120, 900, 130)): food(c, k, x, y, s)
    vignette(c, .5)
def p_snowfood(c, t):
    blit(c, peaks('storm'), -1150, -800); P = TOP['storm']; [snow_pine(c, x, -40, s, P, i) for i, (x, s) in enumerate(((-330, 260), (300, 320), (180, 200)))]; c.new_path(); c.move_to(-420, 40); c.curve_to(-200, -20, 100, 30, 420, -10); c.line_to(420, 320); c.line_to(-420, 320); c.close_path(); grad(c, 0, -20, 0, 300, ((0, 'E6EDFF'), (1, '9FB2E2'))); c.fill()
    [food(c, k, x, y, s) for k, x, y, s in (('milk', -230, 120, 130), ('eggs', -60, 160, 120), ('saus', 130, 130, 160), ('jam', 270, 170, 110), ('cheese', -140, 215, 120))]; flakes(c, t, .5) if 0 else snow(c, t, .5, .6, .7, (0, 1), .7)
def p_shut(c, t):
    logwall(c, 900, -300, 180, 80); c.rectangle(-420, -300, 840, 480); 
    c.save(); c.translate(-450, 0); logwall(c, 900, -300, 180, 80, seed=6); planks(c, 900, 180, 320); c.restore(); fridge(c, 0, 236, 480, 0, 0, t); c.save(); c.translate(0, -8); c.rotate(-.04); rr(c, -64, -34, 128, 104, 18); fill_stroke(c, SUN, 12); c.new_path(); c.arc(0, -36, 38, math.pi, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(30); c.stroke(); c.new_path(); c.arc(0, -36, 38, math.pi, 2 * math.pi); c.set_source_rgb(*rgb('C9D0EE')); c.set_line_width(12); c.stroke(); c.arc(0, 10, 13, 0, 2 * math.pi); fillc(c, INK); rr(c, -6, 12, 12, 32, 4); fillc(c, INK); c.restore()
def s_q2(c, t, u, d):
    te = S0('a2') if t > S0('a2') - .3 else 1e9; tm = S1('q2') + .05
    vgrad(c, [(0, '141A4C'), (1, '2A2350')]); snow(c, t, .4, .6, .35, (0,), 1.1); duel(c, t, A('q2', 4) - .1 if te > 1e8 else -1, A('q2', 11) - .1 if te > 1e8 else -1, tm if te > 1e8 else 1e9, te if te < 1e8 else tm + 2.0, 1 if te < 1e8 else 1, (p_snowfood, p_shut), ('OUT IN THE SNOW', 'KEEP IT SHUT')); vignette(c, .4)
def s_opinion(c, t, u, d):
    k = clamp(u / .22); hit = u - .22; sh = 14 * max(0, 1 - hit * 4) if hit > 0 else 0
    with Look(c, CX, 540, 1.04 + .03 * u / d, dx=sh * noise(t * 11), dy=sh * noise(t * 10, 2)):
        c.set_source_rgb(*rgb('2A1B3E')); c.paint(); glow(c, 1500, 300, 1300, rgb('FF9A4A'), .5 * flick(t)); rr(c, -80, 620, 2100, 600, 20); fill_stroke(c, rgb('4C8BE8'), 18); line(c, [(-60, 668), (2000, 668)], 9, rgb('8DB8F5'), .8)
        for i in range(12): x = 40 + i * 170; [(oval(c, x + 26 * math.cos(a), 790 + 18 * math.sin(a), 17, 12), fillc(c, SUN_L)) for a in (0, 1.6, 3.1, 4.7)]; c.arc(x, 790, 11, 0, 2 * math.pi); fillc(c, EMBER)
        if hit > 0: [puff(c, 960 + sg * (240 + 330 * out_cubic(hit / .6) * (.6 + .1 * i)), 650 - 20 * i - 60 * hit, 34 + 50 * hit + 6 * i, (.85, .85, .95), .55 * max(0, 1 - hit * 1.6)) for sg in (-1, 1) for i in range(4)]
        c.save(); c.translate(960, lerp(-420, 440, k * k)); c.scale(1.36, 1.36); book(c, 0, 0, 330, -.10); c.restore()
    vignette(c, .5)
def dd_freezer(c):
    c.set_source_rgb(*PENCIL); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND); c.new_path(); c.move_to(70, 430); c.curve_to(150, 330, 230, 400, 330, 360); c.curve_to(430, 320, 540, 380, 650, 410); c.stroke(); food(c, 'milk', 190, 380, 120); food(c, 'saus', 350, 372, 150); food(c, 'eggs', 540, 384, 100); note(c, 'free freezer!!!', 130, 560, 88, -.05); note(c, '-> genius', 330, 700, 88, .04); [heart_(c, 110, 190, 1, INK)] if 0 else None
    for i in range(12): x, y = 80 + (i * 173) % 580, 90 + (i * 71) % 190; [line(c, [(x - 15 * math.cos(a), y - 15 * math.sin(a)), (x + 15 * math.cos(a), y + 15 * math.sin(a))], 4, rgb('8FA3D8')) for a in (0, 1.05, 2.1)]
def s_page2(c, t, u, d):
    o = L['r2a']; f = clamp(u / .42)
    spread(c, t, (dd_bundles if f < .5 else dd_freezer), (lambda c: written(c, o, t, 60, 190, 88, 610, 1.30, breaks=(2, 6, 10, 12))) if f > .5 else None, flip=f if f < 1 else None, z=1.0 + .05 * u / d); vignette(c, .5)
def pg_two(c): written(c, L['r2a'], 0, 60, 190, 88, 610, 1.30, breaks=(2, 6, 10, 12), done=True)
def dd_plate(c):
    oval(c, 350, 330, 250, 96); fill_stroke(c, PAPER, 7, PENCIL); oval(c, 350, 322, 170, 58); c.set_source_rgb(*PENCIL); c.set_line_width(5); c.stroke(); note(c, '(empty)', 262, 346, 66, 0)
    for i in range(6): x, y, r = 90 + i * 105, 620 + 34 * (i % 2), .5; c.save(); c.translate(x, y); c.rotate(r); oval(c, 0, 8, 17, 14); fillc(c, PENCIL); [(oval(c, a, b, 7, 9), fillc(c, PENCIL)) for a, b in ((-17, -10), (-6, -18), (7, -18), (18, -9))]; c.restore()
    note(c, 'who??', 250, 540, 84, -.05)
def s_turn(c, t, u, d):
    f = ease(ramp(u, .25, .95)); spread(c, t, dd_freezer if f < .5 else dd_plate, pg_two if f < .5 else None, flip=f if 0 < f < 1 else None, z=1.05 + .03 * u / d); vignette(c, .5)
def s_sausage(c, t, u, d):
    with Look(c, CX, 540, 1.0): spread(c, t, dd_plate, lambda c: written(c, L['r2b'], t, 70, 330, 118, 610, 1.30, breaks=(1, 3)), z=1.08 + .05 * ease(u / d)); vignette(c, .5)
def s_hours(c, t, u, d):
    c.set_source_rgb(*rgb('1C2458')); c.paint(); glow(c, 640, 520, 1000, rgb('8FD6C4'), .30); f = ease(ramp(t, A('a2', 12) - .15, A('a2', 12) + .25))
    with Cam(c, 1.0 + .03 * u / d, CX, 540):
        fridge(c, 560, 930, 800, 0, 0, t, .012 * math.sin(u * 26) * max(0, 1 - u * 4)); y0, y1 = (392, 912) if f < .5 else (138, 372); a = abs(f - .5) * 2; rr(c, 344, y0, 432, y1 - y0, 60); c.set_source_rgba(*SUN, .95 * a); c.set_line_width(16); c.set_dash([34, 22], -t * 60); c.stroke(); c.set_dash([])
        for t0, x, y, big, small, tot, col in ((A('a2', 10) - .1, 1200, 640, '4 HOURS', 'fridge, door closed', 4, SUN), (A('a2', 16) - .1, 1200, 290, '2 DAYS', 'freezer, full', 8, rgb('9CD2FF'))):
            if t < t0: continue
            k = out_back((t - t0) / .28, 1.7); u2 = t - t0
            with Cam(c, max(.02, k), x + 160, y): rr(c, x - 230, y - 132, 800, 264, 60); fill_stroke(c, PAPER, 14); c.arc(x - 100, y, 92, 0, 2 * math.pi); fill_stroke(c, (1, 1, 1), 12); c.new_path(); c.move_to(x - 100, y); c.arc(x - 100, y, 80, -math.pi / 2, -math.pi / 2 + 2 * math.pi * min(1, u2 / 1.1) * .999); c.close_path(); fillc(c, col); a = 2 * math.pi * min(1, u2 / 1.1); line(c, [(x - 100, y), (x - 100 + 66 * math.sin(a), y - 66 * math.cos(a))], 13, INK); c.arc(x - 100, y, 10, 0, 2 * math.pi); fillc(c, INK); text(c, big, x + 262, y + 14, 118, INK); text(c, small, x + 262, y + 82, 50, rgb('6A72A8'))
    fact_tag(c, t, A('a2', 5), S1('n2d'), 'USDA'); vignette(c, .42)
def s_thaw(c, t, u, d):
    tf = A('a2', 24) - .1; m = ease(ramp(t, A('a2', 19), A('a2', 23) + .2)); g = ease(ramp(t, tf + .55, tf + 1.0))
    with Look(c, CX, 560, 1.06 + .04 * u / d):
        blit(c, peaks('sun'), -190, -80); P = TOP['sun']; [snow_pine(c, x, y, s, P, i) for i, (x, y, s) in enumerate(((200, 790, 430), (1740, 800, 480), (1560, 730, 280)))]; glow(c, 1450, 190, 520, SUN_L, .9); c.arc(1450, 190, 80, 0, 2 * math.pi); fillc(c, 'FFF6D0')
        for i in range(5): a = 2.0 + i * .16; line(c, [(1450 + math.cos(a) * 130, 190 + math.sin(a) * 130), (1450 + math.cos(a) * (130 + 420 * m), 190 + math.sin(a) * (130 + 420 * m))], 26, SUN_L, .22 * m)
        c.new_path(); c.move_to(-60, 830); c.curve_to(500, 760, 1300, 800, 2000, 770); c.line_to(2000, 1200); c.line_to(-60, 1200); c.close_path(); grad(c, 0, 770, 0, 1100, ((0, 'FFFFFF'), (1, 'BBD3F2'))); c.fill()
        oval(c, 930, 905, 330 * m, 46 * m); fillc(c, '7FC4F0', .8); food(c, 'milk', 700, 880, 170); food(c, 'eggs', 880, 920, 150)
        if g < 1:
            for i in range(3): sausage_link(c, 1060 + i * 88 + 0 * g, 880 - 14 * (i % 2), 104, .3 * (-1) ** i, 9)
            [(oval(c, 1050 + i * 70, 930 + 40 * ((t * 1.1 + i * .3) % 1), 7, 10), fillc(c, '58B4FF', m * (1 - (t * 1.1 + i * .3) % 1))) for i in range(4)]
        if t > tf: k = out_back((t - tf) / .4, 1.3); fox(c, lerp(2150, 1440, clamp(k)), 960, 400, t, face=-1, look=(1, .4), sausage=3 * (g > .5), smug=g)
    fact_tag(c, t, A('a2', 5), S1('n2d'), 'USDA'); vignette(c, .3)
def pan_(c, x, y, s, n, t):
    """Frying pan from above with n sausages."""
    c.save(); c.translate(x, y); c.scale(s, s); rr(c, 300, -34, 470, 68, 30); fill_stroke(c, rgb('2B2E52'), 16); c.arc(0, 0, 330, 0, 2 * math.pi); fill_stroke(c, rgb('3A3F62'), 20); c.arc(0, 0, 276, 0, 2 * math.pi); fill_stroke(c, rgb('23264A'), 10)
    P_ = ((-150, -130, .3), (0, -165, -.2), (150, -120, .5), (-190, -20, -.4), (-60, -50, .2), (70, -40, -.3), (190, 10, .2), (-140, 95, .5), (0, 70, .1), (130, 120, -.4), (-20, 180, .2))
    for i, (px, py, r) in enumerate(P_):
        if i < n: sausage_link(c, px + 2.5 * math.sin(t * 31 + i), py + 2 * math.sin(t * 27 + i * 2), 138, r, 11, 0, .75)
    R = random.Random(int(t * 14)); [(c.arc(R.uniform(-240, 240), R.uniform(-230, 230), R.uniform(3, 8), 0, 2 * math.pi), fillc(c, SUN_L, .9)) for _ in range(14)]; c.restore()
def s_pan(c, t, u, d):
    c.set_source_rgb(*rgb('2B2E52')); c.paint(); glow(c, 860, 520, 900, EMBER, .5 * flick(t)); k = clamp((t - A('n2d', 6) + .1) / .5); n = 11 if t < A('n2d', 6) else 11
    with Cam(c, punch(u) * (1.0 + .05 * u / d), 860, 540, rot=.012 * math.sin(t * 8)): pan_(c, 820, 520, 1.16, n, t); [smoke(c, 700 + i * 160, 300, 90, t + i * .4, .35, .2, (.95, .92, .9), 6) for i in range(2)]
    if t > A('n2d', 3) - .05: stamp(c, '4 HOURS', 1530, 330, 120, t - A('n2d', 3), SUN, -.05)
    if t > A('n2d', 6) - .05: stamp(c, '11 SAUSAGES', 1500, 640, 104, t - A('n2d', 6), PAPER, .04)
    vignette(c, .45)
def s_belly(c, t, u, d):
    k = u / d; e = int(clamp(k * 1.7) * 11)
    with Look(c, 1330, 650, 1.55 + .05 * k):
        def act(c):
            b = 1 + .05 * math.sin(t * 2.4); c.save(); c.translate(1150, 960); full = clamp(k * 1.7)
            sit(c, 0, 0, 360, t, mood='happy' if full < 1 else 'woozy', cross=True, look=(.2, .5), talk=(.5 + .5 * math.sin(t * 16)) * (full < 1)); oval(c, 0, -92, 66 * (1 + .62 * full) * b, 54 * (1 + .34 * full) * b); fill_stroke(c, TEAL, 10); line(c, [(0, -120), (0, -92 + 46 * (1 + .3 * full))], 6, INK, .6); head(c, 0, -360 + 97.2 * 1.34, 97.2, mood='happy' if full < 1 else 'woozy', look=(.2, .5), halo=False, talk=(.5 + .5 * math.sin(t * 16)) * (full < 1)); c.restore()
            oval(c, 1330, 940, 92, 22); fill_stroke(c, PAPER, 8); [sausage_link(c, 1290 + (i % 4) * 27, 928 - 15 * (i // 4), 46, .2 * (-1) ** i, 5, 0, .7) for i in range(11 - e)]
        room(c, t, 'storm', 0, 1, 3, True, True, dark=.44, actors=act)
    if e < 11 or 1: stamp(c, f'{11 - e}', 1500, 300, 190, 1, SUN if e < 11 else EMBER, .04)
    vignette(c, .48)
def s_foxwin(c, t, u, d):
    """The kitchen window from inside, the fox outside."""
    look_ = (.9 * math.sin(t * .9), .3); br = max(0, math.sin(t * 1.7)); k = ease(ramp(u, .1, .7))
    with Look(c, 1285, 290, 2.55 + .10 * ease(u / d)):
        blit(c, peaks('storm'), -190, -300); c.save(); c.rectangle(1130, 130, 310, 270); c.clip(); snow(c, t, .5, .6, .9, (0, 1), .6); fox(c, 1268, 505 + 60 * (1 - k), 390, t, look=look_, ears=1.0, dim=.10, tail=0, sad=1); oval(c, 1294, 338, 40 * br, 22 * br); fillc(c, (.92, .96, 1), .55 * br)
        c.restore(); blit(c, once(('kitchen', 0), W, H, lambda q: kitchen_base(q, False))); night(c, .40, [(1285, 270, 300, .7, .8)])
        for sg in (-1, 1): line(c, [(1285 + sg * 58, 392), (1285 + sg * 60, 404)], 26, INK); line(c, [(1285 + sg * 58, 392), (1285 + sg * 60, 404)], 15, mix(FOX_D, INK, .5))
        frost_corner(c, 1130, 130, 310, 270)
    vignette(c, .5); wash(c, (1, .86, .60), .30 * ease(ramp(u, d - .6, d)))
def frost_corner(c, x, y, w, h, a=.75, seed=4):
    R = random.Random(seed); c.save(); c.rectangle(x, y, w, h); c.clip()
    for cx, cy, sx, sy in ((x, y + h, 1, -1), (x + w, y + h, -1, -1), (x, y, 1, 1), (x + w, y, -1, 1)):
        g = cairo.RadialGradient(cx, cy, 0, cx, cy, h * .46); g.add_color_stop_rgba(0, .92, .97, 1, a); g.add_color_stop_rgba(1, .85, .94, 1, 0); c.set_source(g); c.paint()
        for _ in range(6): an = R.uniform(.1, 1.45); q = R.uniform(.18, .40) * h; line(c, [(cx, cy), (cx + sx * math.cos(an) * q, cy + sy * math.sin(an) * q)], 2.4, (1, 1, 1), a)
    c.restore()
SHOTS_1 += [(CS[2], card(2)), (A('n2a', 7) - .06, s_fridge), (S0('q2') - .06, s_full), (A('q2', 4) - .10, s_q2), (S0('n2b') - .20, s_opinion), (S0('r2a') - .42, s_page2), (S0('n2c') - .06, s_turn), (S0('r2b') - .12, s_sausage), (S0('a2') - .05, s_q2), (A('a2', 3) - .05, s_hours), (A('a2', 18) - .05, s_thaw),
            (S0('n2d') - .06, s_pan), (A('n2d', 8) - .05, s_belly), (S0('n2e') - .30, s_foxwin)]
