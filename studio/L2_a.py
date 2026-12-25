"""Long 2, first part: the opening and night one."""
from L2_base import *

# ---------------- opening ----------------
def fivetowers(c, t, tod='blue', here=(1, 2, 3, 4, 5), fl=None, z=.80, cx=1200, cy=675, on=None, rot=0, **k):
    """All five in one picture: four on the horizon, yours in front. on: {n: 0..1} how bright the windows are."""
    with Look(c, cx, cy, z, rot):
        valley(c, t, tod, here=[n for n in here if n != 3], fl=fl, **k); summit(c, 1200, 1268, 330, tod, 5, False, 300); tower(c, 1200, 1274, 560, t, tod, lit=(on or {}).get(3, 1.0 if 3 in here else 0), fl=fl(3) if fl else 0)
def s_five(c, t, u, d):
    T_ = [A('h1', 0) - .10 + i * .185 for i in range(5)]; pop = lambda n: clamp((t - T_[n - 1]) / .10) * (1 if t < T_[n - 1] + .30 else math.exp(-(t - T_[n - 1] - .30) / .35))
    here = [n for n in range(1, 6) if t > T_[n - 1]]
    with Look(c, CX, 540, 1.0): fivetowers(c, t, 'blue', here, pop, lerp(.92, .80, ease(u / d)), 1200, lerp(720, 675, ease(u / d)), {3: ease((t - T_[2]) / .12)})
    vignette(c, .42)
def shade(c, x, y, s, k, t=0.0):
    """A dark figure behind a lit window: head, shoulders, and something in the hand."""
    c.save(); c.translate(x, y + s * .012); q = s * .0235; rr(c, -q * 1.75, q * .95, q * 3.5, q * 5, q * 1.3); fillc(c, INK); c.arc(0, -q * .35, q, 0, 2 * math.pi); fillc(c, INK); a = .15 * math.sin(t * 2 + k)
    if k == 1: line(c, [(q * 1.5, q * 1.9), (q * 2.3, q * .2)], q * .55, INK); line(c, [(q * 2.3, q * .9), (q * 2.3, -q * 1.9)], q * .28, INK)
    if k == 2: line(c, [(-q * 1.4, q * 2), (-q * 1.6, q * .3 + a * q), (-q * .7, q * .05 + a * q)], q * .55, INK)
    if k == 4: line(c, [(q * 1.4, q * 1.9), (q * 2.2, q * .4), (q * (1.7 + 2 * a), -q * 1.3)], q * .55, INK)
    c.restore()
def s_people(c, t, u, d):
    """Five narrow pictures, one lonely window in each."""
    w = W / 5
    for i, n in enumerate((1, 2, 3, 4, 5)):
        k = out_cubic((u - i * .10) / .28); x0 = i * w; c.save(); c.rectangle(x0, 0, w + 1, H); c.clip(); c.set_source_rgb(*rgb('0A0F2C')); c.paint(); c.translate(0, (1 - k) * (H if i % 2 else -H))
        vgrad(c, [(0, '081033'), (1, mix(rgb('2C55A4'), TC[n], .25))]); stars(c, W, 800, 260, 20 + n); xx = x0 + w / 2; s = 1130 + 40 * ease(u / d); summit(c, xx, 1190, 210, 'blue', n, False); tower(c, xx, 1196, s, t, 'blue', lit=1, stairs=False, rod=False, who=(lambda c, x, y, s_, n=n: shade(c, x + 7 * math.sin(t * .9 + n * 2), y, s_, n, t)) if n != 3 else (lambda c, x, y, s_: head(c, x, y + .008 * s_, s_ * .042, look=(math.sin(t * 1.2), 0), halo=False)))
        c.arc(xx, 214, 56, 0, 2 * math.pi); fill_stroke(c, TC[n], 13); text(c, str(n), xx, 240, 76, INK); c.restore(); (line(c, [(x0, 0), (x0, H)], 12, INK) if i else None)
    vignette(c, .35)
def s_nineblink(c, t, u, d):
    v = flash(3, t, 'h'); outlook(c, t, v, mood='happy' if v < .5 else 'calm', look=(.5, .1), z=1.17 + .05 * u / d, cx=930, cy=545, room=.5, hand=v)
    k = out_back((t - A('h1', 12) + .1) / .25, 1.5)
    if t > A('h1', 12) - .1: c.save(); c.translate(1530, 210); c.scale(max(.02, k), max(.02, k)); rr(c, -190, -66, 380, 132, 66); c.set_source_rgba(*INK, .86); c.fill(); text(c, '9:00', -34, 34, 100, PAPER); text(c, 'PM', 126, 32, 46, SUN); c.restore()
    vignette(c, .35)
def s_fourback(c, t, u, d):
    with vlook(c, 1200, 640, .84 + .03 * u / d): valley(c, t, 'blue', fl=lambda n: flash(n, t, 'h'))
    vignette(c, .42)
def drop(n): return None
def s_three(c, t, u, d):
    f = max(0, math.sin(t * 40)) * (1 if .5 < u < .62 else 0)
    with Look(c, 1200, 640, .86 + .04 * u / d): valley(c, t, 'after', here=(1, 2, 4, 5) if u < .55 else (2, 4, 5), fl=lambda n: (0 if n == 1 else clamp((u - .25 - .16 * (2, 4, 5).index(n)) / .05) * (.5 + .5 * math.sin(t * 16 + n))) , fire=0)
    wash(c, (.8, .9, 1), .35 * f); vignette(c, .48)
def s_two(c, t, u, d):
    with Look(c, 1230, 640, .92 + .04 * u / d): valley(c, t, 'red3', here=(4, 5), fl=lambda n: 0 if n < 4 else .5 + .5 * math.sin(t * 16 + n), fire=.45)
    vignette(c, .5)
def s_onelight(c, t, u, d):
    with Look(c, 1280, 640, .98 + .05 * u / d): valley(c, t, 'red4', here=(5,), fl=lambda n: 0 if n < 5 else .6 + .4 * math.sin(t * 18), fire=.8, sea=700)
    vignette(c, .5)
def s_wont(c, t, u, d):
    v = flash(5, t, 'h'); outlook(c, t, 0, mood='scared' if u > .9 else 'calm', look=(.75, -.05), tod='red4', room=.06, z=1.55 + .22 * ease(u / d), cx=720, cy=500, lampon=False, dim_=.58, ref=(TC[5], v), spark=.35 + 1.0 * v if u > .9 else None, hx=700, hy=520, r=230)
    glow(c, 1880, 420, 700, TC[5], .42 * v); vignette(c, .5)
def s_title(c, t, u, d):
    """The camera tilts up from the valley; the five numbers land on their towers."""
    k0 = ease(ramp(u, 0, .9)); cy = lerp(675, 352, k0); z = .80; sky0 = rgb(VT['blue']['sky'][0]); c.set_source_rgb(*sky0); c.paint()
    with Look(c, 1200, cy, z):
        c.save(); c.translate(0, -470); stars(c, VW, 520, 230, 31, 1); c.restore(); valley(c, t, 'blue', steady=.9); g = cairo.LinearGradient(0, 0, 0, 90); g.add_color_stop_rgba(0, *sky0, 1); g.add_color_stop_rgba(1, *sky0, 0); c.set_source(g); c.rectangle(0, 0, VW, 90); c.fill(); summit(c, 1200, 1268, 330, 'blue', 5, False, 300); tower(c, 1200, 1274, 560, t, 'blue', lit=1)
    out = ease(ramp(u, d - .35, d - .02)); g = cairo.LinearGradient(0, 300, 0, 470); tt = L['title'].t0 - .06; S = lambda x, y: ((x - 1200) * z + 960, (y - cy) * z + 540)
    for q, col in ((0, 'FFE79A'), (.45, 'FFC23D'), (1, 'FF6438')): g.add_color_stop_rgb(q, *rgb(col))
    k = out_back((t - tt) / .26, 1.6) if t > tt else 0
    if k > 0:
        with Cam(c, max(.02, k) * (1 - .25 * out), CX, 290 - 120 * out, rot=-.02 * (1 - ease((t - tt) / .3))): text(c, 'CAN YOU MAKE IT TO', CX, 206, 112, PAPER, stroke=17, track=2); text(c, 'MORNING?', CX, 408, 226, source=g, stroke=25, track=3)
    ts = A('title', 6) - .06; spots = {n: S(*lampspot(n)) for n in PK}; spots[3] = S(1200, 1274 - 560 * .80)
    for i, n in enumerate((1, 2, 3, 4, 5)):
        q = out_back((t - ts - i * .10) / .22, 2.4) * (1 - out) if t > ts + i * .10 else 0
        if q > .02: x, y = spots[n]; glow(c, x, y, 170 * q, TC[n], .7); c.arc(x, y, 56 * q, 0, 2 * math.pi); fill_stroke(c, TC[n], 13); text(c, str(n), x, y + 27 * q, 78 * q, INK)
    vignette(c, .45)

# ---------------- chapter cards: the number is made of what the night is made of ----------------
def cardbase(c, t, u, tod, x=1360, sea=None, s=720, **k):
    with Look(c, CX, 560, 1.0 + .03 * u): yourtower(c, t, tod, x, 1000, s, w=430, bg=lambda: (blit(c, valley_base(tod), -120, -90), smokesea(c, t, sea, tod in ('smoke',), 1, hot=((200, 1.2), (560, 1.0)), x1=2300)) if sea else blit(c, valley_base(tod), -120, -90), **k)
    grad(c, 0, 0, 1250, 0, ((0, (.03, .04, .14), .62), (1, (.03, .04, .14), 0))); c.paint()
def nightword(c, u, y=258, col=PAPER): k = out_back(u / .25, 1.5); (text(c, 'NIGHT', 520, y, 132 * max(.02, k), col, stroke=18, track=8))
def digit(n, x=520, y=330, s=330): return [[(x - s * .5 + a * s, y + b * s) for a, b in p] for p in numeral(n)]
def card1(c, t, u, d):
    cardbase(c, t, u, 'dusk'); nightword(c, u); R = random.Random(4); pts = digit(1)[0]; P = [along(pts, i / 6) for i in range(7)]; P[2:3] = [pts[1]]
    for i in range(46): x, y = 520 + R.uniform(-330, 330), 580 + R.uniform(-330, 330); c.arc(x, y, R.uniform(1.4, 3.2), 0, 2 * math.pi); fillc(c, (1, 1, 1), .5 * ease(u / .5))
    for i, (p, q) in enumerate(zip(P, P[1:])): v = ease((u - .25 - i * .10) / .16); (line(c, [p, (lerp(p[0], q[0], v), lerp(p[1], q[1], v))], 17, rgb('FFD98A'), .95) if v > 0 else None)
    for i, p in enumerate(P):
        k = out_back((u - .20 - i * .10) / .2, 2.4) if u > .20 + i * .10 else 0
        if k > .02: glow(c, *p, 90 * k, SUN, .9); r = 40 * k * (1 + .14 * math.sin(t * 6 + i)); c.new_path(); [c.line_to(p[0] + math.sin(j * math.pi / 4) * (r if j % 2 == 0 else r * .34), p[1] - math.cos(j * math.pi / 4) * (r if j % 2 == 0 else r * .34)) for j in range(8)]; c.close_path(); fillc(c, 'FFFDF0')
    vignette(c, .4); fade_in(c, u, .25)

# ---------------- night one ----------------
def noteboard(c, x, y, w):
    c.save(); c.translate(x, y); c.rotate(-.03); rr(c, -w / 2, -w * .36, w, w * .72, 14); c.set_source_rgba(0, 0, 0, .3); c.save(); c.translate(8, 12); c.fill(); c.restore(); rr(c, -w / 2, -w * .36, w, w * .72, 14); fill_stroke(c, PAPER, w * .026); text(c, 'GONE FISHING', 0, -w * .15, w * .135, EMBER); text(c, 'BACK IN', 0, w * .005, w * .10, INK); text(c, '5 NIGHTS', 0, w * .18, w * .185, INK); fish_(c, w * .32, w * .29, w * .16, rgb('8FC4E8'), -.2); c.arc(0, -w * .31, w * .022, 0, 2 * math.pi); fill_stroke(c, EMBER, w * .012); c.restore()
def s_fillin(c, t, u, d):
    k = ease(ramp(u, 1.9, 3.3)); w = rgb(woodset('dusk')[0])
    with Look(c, lerp(1010, 960, k), lerp(830, 484, k), lerp(2.05, 1.0, k)):
        yourtower(c, t, 'dusk', 960, 960, 800, w=560); outhouse(c, 1440, 1010, 130, 'dusk'); c.rectangle(1078, 640, 0, 0); noteboard(c, 1092, 770, 170); he(c, 800, 968, 250, hands=((-.15, .19), (.16, .10 if u < 1.9 else .19)), mood='calm', look=(.9, -.4) if u < 1.8 else (.3, -1.0), tilt=0 if u < 1.9 else -.16)
    vignette(c, .4)
def s_howhard(c, t, u, d):
    k = out_back((u - .15) / .3, 1.3); hx, hy = 470, 640
    vgrad(c, [(0, '3A2F74'), (1, 'E27A84')]); [line(c, [(0, 130 + i * 150), (W, 130 + i * 150)], 6, INK, .10) for i in range(7)]
    bust(c, hx, hy, 165, t, mood='smug', look=(.7, -.5), halo=False)
    cloudbubble(c, 1250, 500, 1120, 760, (690, 580), k, 14)
    if u > .3:
        q = ease((u - .3) / .3); c.push_group(); c.save(); c.translate(1250, 500); c.scale(.94, .94); rr(c, -330, -250, 420, 330, 10); fill_stroke(c, rgb('5E3A38'), 13); rr(c, -306, -226, 372, 282, 4); c.save(); c.clip(); blit(c, valley_base('noon'), -950, -640); c.restore()
        x, y = 30, 280     # the chair, him in it, a drink
        line(c, [(-190, 270), (-150, 90)], 24, INK); line(c, [(-190, 270), (-150, 90)], 12, rgb('C98B58')); line(c, [(150, 270), (110, 120)], 24, INK); line(c, [(150, 270), (110, 120)], 12, rgb('C98B58')); poly(c, [(-250, -70), (-180, -90), (-110, 120), (190, 110), (190, 160), (-150, 176)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('2BB5A8'), 13)
        line(c, [(-90, 90), (60, 60), (210, 170)], 62, INK); line(c, [(-90, 90), (60, 60), (210, 170)], 40, rgb('3A3F70')); rr(c, 188, 140, 70, 46, 20); fill_stroke(c, EMBER, 11); line(c, [(-140, -20), (-90, 90)], 104, INK); line(c, [(-140, -20), (-90, 90)], 80, TEAL); head(c, -160, -126, 92, mood='happy', halo=False, tilt=-.14)
        for sx in (-1, 1): rr(c, -160 + sx * 34 - 32 + 8, -138, 64, 40, 16); fillc(c, INK)
        line(c, [(-160 - 6, -122), (-160 + 22, -122)], 9, INK); line(c, [(-110, 20), (-20, 70), (70, 10)], 40, INK); line(c, [(-110, 20), (-20, 70), (70, 10)], 24, TEAL); poly(c, [(50, -66), (112, -66), (102, 24), (60, 24)]); fill_stroke(c, rgb('FFD85A'), 9); line(c, [(80, -50), (106, -104)], 8, EMBER); c.arc(108, -66, 20, 0, 2 * math.pi); fill_stroke(c, rgb('B8E05A'), 7); c.restore(); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(q)
    vignette(c, .3)
def counter(c, n, k=1.0, x=1560, y=300, lab='STEPS'):
    with Cam(c, k, x, y): rr(c, x - 220, y - 128, 440, 256, 60); fill_stroke(c, INK, 10, PAPER); text(c, str(n), x, y + 46, 170, SUN); text(c, lab, x, y + 104, 46, PAPER, track=6)
def s_climb(c, t, u, d):
    v = ease(ramp(u, -.4, d - .55)) ; v = clamp(.02 + .97 * v); n = int(round(111 * ramp(u, .1, d - .55))); pf = t * 11; tired = u > d * .55
    climb(c, t, v, 'dusk', who=lambda c, x, y, sg: hero(c, x, y, 330, facing=sg, feet=((-.09 * math.cos(pf), -.05 * max(0, math.sin(pf))), (.09 * math.cos(pf), -.05 * max(0, -math.sin(pf)))), hands=((-.14, .14), (.20, .06)), lean=.16 * sg * (1.3 if tired else .7), mood='tired' if tired else 'calm', look=(.5, -.5)), lead=-30)
    counter(c, n, 1 + (.10 * max(0, 1 - (u - d + .55) / .25) if u > d - .55 else .02 * math.sin(t * 30))); vignette(c, .4)
def s_room(c, t, u, d):
    x = lerp(980, 1960, ease(u / d)); incab(c, t, x, 540, 1.06, 'dusk', lan=1, warm_=.45, actors=lambda c: he(c, 1330, 965, 470, mood='happy', look=(.6, -.5), hands=((-.17, .18), (.17, .18)))); vignette(c, .36)
def s_nocurt(c, t, u, d):
    s = math.sin(u * 5.2); incab(c, t, 1560, 470, 1.55, 'dusk', lan=1, warm_=.45, tbl=False, mirror=False, actors=lambda c: bust(c, 1560, 600, 118, t, mood='calm' if u < .9 else 'shock', look=(1.2 * s, -.2), tilt=.05 * s, halo=False))
    for i, (w, x, a) in enumerate((('CURTAINS', 520, A('n1b', 20)), ('BATHROOM', 1400, A('n1b', 22)))):
        if t > a - .12:
            k = out_back((t - a + .12) / .22, 1.8)
            with Cam(c, max(.02, k), x, 250, rot=(-.05, .04)[i]): w_ = tw(w, 84) + 90; rr(c, x - w_ / 2, 180, w_, 128, 40); fill_stroke(c, PAPER, 12); text(c, w, x, 272, 84, INK); line(c, [(x - w_ / 2 - 14, 274), (x + w_ / 2 + 14, 214)], 22, INK); line(c, [(x - w_ / 2 - 14, 274), (x + w_ / 2 + 14, 214)], 11, EMBER)
    vignette(c, .36)
def s_down(c, t, u, d):
    with Look(c, CX, 540, 1.02 + .10 * ease(u / d)): lookdown(c, t, u, 'dusk', label=clamp((t - A('n1b', 24) + .1) / .5))
    vignette(c, .45)
def s_sense(c, t, u, d):
    k = ease(ramp(t, A('n1c', 10) - .5, A('n1c', 10) + .35)); a = .35 + 2.4 * ease(ramp(t, A('n1c', 10), A('n1c', 16) + .4))
    incab(c, t, lerp(1120, 1500, k), lerp(560, 660, k), lerp(2.3, 1.95, k), 'dusk', lan=1, warm_=.4, ang=a, actors=lambda c: he(c, lerp(880, 1235, k), 1010, 520, mood='happy', look=(.8, .3), hands=((-.16, .16), (.26, .02))))
    for i, (a0, x, y) in enumerate(((A('n1c', 9) - .02, 1500, 300), (A('n1c', 12) + .05, 1500, 260))):
        e = A('n1c', 10) - .3 if i == 0 else 1e9
        if a0 < t < e: c.save(); c.translate(x, y); q = 56 * out_back((t - a0) / .22, 2.2); c.arc(0, 0, max(1, q), 0, 2 * math.pi); fill_stroke(c, rgb('39C46D'), 11); line(c, [(-q * .46, q * .02), (-q * .12, q * .36), (q * .48, -q * .36)], q * .27, PAPER); c.restore()
    vignette(c, .36)
def s_mirror1(c, t, u, d):
    """He looks at us through the hole in the mirror."""
    vgrad(c, [(0, '5E3A5C'), (1, '8A4E56')]); glow(c, 960, 300, 900, SUN, .35); k = ease(ramp(t, A('n1c', 24) - .1, A('n1c', 27) + .1))
    def ins(c): c.save(); c.scale(.20, .20); hero_k = 1; head(c, 40, 30, 150, mood='calm', look=(-.4, 0), halo=False); c.restore()
    bust(c, 960, 430, 210, t, hands=(None, None), mood='calm' if k < .8 else 'smug', look=(0, .1), halo=False, blink=1 if .95 < u < 1.06 else 0)
    y = lerp(860, 452, k); handmirror(c, 960, y, lerp(300, 430, k), .04 * math.sin(t * 2), shine=.0)
    if k > .7: q = ease((k - .7) / .3); c.arc(960, y, 23, 0, 2 * math.pi); fillc(c, 'E4E9FF', q); c.arc(960 + 5 * math.sin(t * 3), y, 13, 0, 2 * math.pi); fillc(c, INK, q); c.arc(960, y, 23, 0, 2 * math.pi); c.set_source_rgba(*INK, q); c.set_line_width(9); c.stroke()
    for sg in (-1, 1): c.save(); c.translate(960 + sg * lerp(165, 236, k), y + 60); c.rotate(-sg * .3); rr(c, -52, -60, 104, 120, 46); fill_stroke(c, EMBER, 18); rr(c, -60, 50, 120, 54, 22); fill_stroke(c, PAPER, 15); rr(c, -52, 94, 104, 700, 40); fill_stroke(c, TEAL, 18); c.restore()
    vignette(c, .4)
def s_stool1(c, t, u, d):
    incab(c, t, 1240, 812, 2.65 + .25 * ease(u / d), 'dusk', lan=1, warm_=.35, tbl=False, actors=lambda c: glow(c, 1240, 865, 150, rgb('7FD8D0'), .5 * (.6 + .4 * math.sin(t * 5))))
    k = out_back((t - A('n1c', 33) + .05) / .25, 1.8) if t > A('n1c', 33) - .05 else 0
    if k > 0: c.save(); c.translate(1500, 330); c.scale(k, k); c.rotate(.10 + .06 * math.sin(t * 5)); text(c, '?', 0, 90, 330, SUN, stroke=34); c.restore()
    vignette(c, .42)
def s_poster1(c, t, u, d):
    a3 = A('n1d', 11) - .25; k = ease((t - a3) / .5); z = 1 + .04 * u / d; tk = (clamp((t - A('n1d', 5)) / .25), clamp((t - A('n1d', 8)) / .25))
    with Look(c, 960, 540, z):
        c.set_source_rgb(*rgb('8A5A4A')); c.paint(); [(c.rectangle(-40 + i * 190, -40, 190, 1200), fillc(c, ('8A5A4A', '7B4D40', '835345')[i % 3]), line(c, [(-40 + i * 190, -40), (-40 + i * 190, 1200)], 9, INK, .5)) for i in range(12)]; glow(c, 1100, 120, 1100, SUN, .30)
        poster(c, 960, 500, 590, 0 if t < A('n1d', 10) - .06 else 1, tk); c.arc(960, 590, 18, 0, 2 * math.pi) if 0 else None
        if t > a3: yy = lerp(-900, 520, out_back(k, 1.1)); raincoat(c, 975, yy, 760, t, 1 + 5 * max(0, 1 - (t - a3 - .3) / 1.2)); c.arc(975, 535, 17, 0, 2 * math.pi); fill_stroke(c, rgb('9AA6CF'), 9)
        x = lerp(1950, 1640, ease(u / .5)); bust(c, x, 640, 165, t, hands=((-1.0, 3.2) if t < a3 else (-1.6, 2.2), (1.0, 3.2)), mood='calm' if t < a3 + .6 else 'smug', look=(-.8, -.2), halo=False)
    vignette(c, .38)
def s_ways(c, t, u, d):
    k1 = ease(ramp(t, A('n1e', 5) - .05, A('n1e', 6) + .55)); k2 = ease(ramp(t, A('n1e', 8) - .05, A('n1e', 16) + .1)); z = lerp(1.32, 1.06, ease(ramp(t, S0('n1e'), A('n1e', 9))))
    c.set_source_rgb(*rgb('5B3836')); c.paint(); glow(c, 960, 300, 1200, SUN, .28)
    with Look(c, lerp(840, 900, ease(u / d)), lerp(760, 540, ease(ramp(u, 0, 2.5))), z): c.save(); c.translate(0, 20); mapsheet(c, t, (1, 1), k1, k2); c.restore()
    q1, q2 = (t - A('n1e', 6) + .05) / .25, (t - A('n1e', 10) + .05) / .25
    if q1 > 0: c.save(); c.translate(330, 640); k = out_back(q1, 1.7); c.scale(k, k); c.rotate(-.04); rr(c, -170, -50, 340, 100, 36); fill_stroke(c, rgb('D9372C'), 10); text(c, 'THE TRAIL', 0, 22, 62, PAPER); c.restore()
    if q2 > 0: c.save(); c.translate(1420, 760); k = out_back(q2, 1.7); c.scale(k, k); c.rotate(.03); rr(c, -200, -50, 400, 100, 36); fill_stroke(c, rgb('2F6FD0'), 10); text(c, 'THE OLD WAY', 0, 22, 62, PAPER); c.restore()
    if t > A('n1e', 19) - .06: stamp(c, '2 WAYS OUT', 960, 190, 130, t - A('n1e', 19) + .06, SUN, -.03)
    fact_tag(c, t, A('n1e', 17), S1('n1e') + .5, 'U.S. FIRE ADMINISTRATION'); vignette(c, .42)
def s_rule(c, t, u, d):
    k = ease(ramp(t, A('n1f', 4), A('n1f', 8) + .1)); x = lerp(2520, 2572, k); y = lerp(560, 190, k); z = lerp(1.25, 2.9, k)
    incab(c, t, x, y, z, 'dusk', lan=1, warm_=.35, bedon=True, actors=lambda c: he(c, 2330, 975, 540, mood='calm', look=(.7, -.9), tilt=-.12))
    if t > A('n1f', 8): p = ramp(t, A('n1f', 8), S1('n1f')); gx = lerp(300, 1650, (p * 2) % 1 if p < .999 else 1); gy = 330 if p < .47 else 480; glow(c, gx, 540 + (gy - 405) * .9, 330, rgb('FFF3C4'), .32)
    vignette(c, .42)
def s_letters(c, t, u, d):
    vgrad(c, [(0, '141A4C'), (1, '2A3478')]); stars(c, W, 700, 120, 3, .6); p = t > A('n1g', 5) - .15; q = out_back((t - A('n1g', 5) + .15) / .3, 1.6) if p else 0
    c.save(); c.translate(1330, 500); c.rotate(.04); rr(c, -430, -300, 860, 600, 30); fill_stroke(c, PAPER, 15); text(c, 'LIGHT CODE', 0, -190, 92, INK); line(c, [(-370, -160), (370, -160)], 8, INK, .5)
    for i, (ch, a) in enumerate((('O', 0), ('K', 1))): kk = out_back((u - .35 - i * .25) / .25, 1.6); text(c, ch, -270, 10 + i * 190, 190 * max(.02, kk), EMBER, stroke=14) if u > .35 + i * .25 else None
    for i in range(2): [(rr(c, -110 + j * 130, -66 + i * 190, 104, 40, 20), fillc(c, INK, .14)) for j in range(3)]
    c.restore(); bust(c, 470, 470, 200, t, hands=((-1.2, 3.0), (1.9 + .15 * q, 1.35 - .3 * q) if p else (1.2, 3.0)), mood='smug' if p else 'calm', look=(.7, 0) if not p else (0, .1), halo=False); vignette(c, .4)
def s_ok(c, t, u, d):
    """Three long ones. Long, short, long. The viewer learns it here, so it is big and slow."""
    vgrad(c, [(0, '0B1240'), (1, '1E2C6C')]); stars(c, W, 900, 150, 3, .5); on = 0; col = TC[3]
    W_ = {'O': [(A('n1g', i) - .03, .27) for i in (9, 10, 11)], 'K': [(A('n1g', 13) - .03, .27), (A('n1g', 14) - .03, .10), (A('n1g', 15) - .03, .30)]}
    for r, (ch, y, a) in enumerate((('O', 330, A('n1g', 8)), ('K', 640, A('n1g', 12)))):
        k = out_back((t - a + .06) / .22, 1.8) if t > a - .06 else 0
        if k > 0: text(c, ch, 470, y + 88, 290 * k, PAPER, stroke=26)
        x = 720
        for j, (t0, w) in enumerate(W_[ch]):
            n = 3 if CODE[ch][j] == '-' else 1; ww = n * 86; rr(c, x, y - 43, ww, 86, 43); c.set_source_rgba(1, 1, 1, .10); c.fill()
            if t > t0: v = clamp((t - t0) / w); live = t < t0 + w + .05; on = max(on, float(live)); (glow(c, x + ww / 2, y, 330, col, .6) if live else None); rr(c, x, y - 43, max(86, ww * v), 86, 43); fill_stroke(c, mix(col, (1, 1, 1), .5 if live else 0), 13)
            x += ww + 60
    if t > A('n1g', 16) - .08: q = (t - A('n1g', 16) + .08) / .25; k = out_back(q, 2); wash(c, (.03, .04, .14), .45 * ease(q)); text(c, 'OK', CX, 660, 460 * k, SUN, stroke=44)
    wash(c, col, .10 * on); vignette(c, .42)
def s_nine1(c, t, u, d):
    with Look(c, 960, lerp(560, 400, ease(u / d)), 1.05 + .5 * ease(u / d)): yourtower(c, t, 'blue', 960, 975, 800, lit=.8, who=lambda c, x, y, s: head(c, x + s * .02, y + .006 * s, s * .040, look=(.3, 0), halo=False))
    vignette(c, .42)
def s_send1(c, t, u, d):
    b = sig('n1', 3); v = flash(3, t, 'n1'); outlook(c, t, v, mood='calm', look=(.3, .2), room=.42, z=1.0 + .05 * u / d, hand=v); glyphs(c, t, b, 960, 905, 38, lab=True); vignette(c, .35)
def s_dark1(c, t, u, d):
    with Look(c, 1200, 610, .90 + .05 * u / d): valley(c, t, 'blue', here=(1, 2, 4, 5), fl=lambda n: flash(n, t, 'n1'), steady=.35)
    vignette(c, .5)
def who_(n, at, tod='blue'):
    """One of the four, and the person you make up for him."""
    def f(c, t, u, d):
        b = sig('n1', n); v = flash(n, t, 'n1'); k = out_back((t - at()) / .32, 1.3) if t > at() else 0
        otherpeak(c, t, n, tod, v, 1.0, 610, 880, 700, 1.0 + .03 * u / d)
        if k > 0: cloudbubble(c, 1380, 380, 760, 640, (930, 420), k, 13); c.save(); c.new_path(); c.save(); c.translate(1380, 380); c.scale(330 * k, 262 * k); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.clip(); (person_(c, n, False, 1380 + (-30 if n == 1 else 0), 350 + (46 if n == 4 else 0), (118 if n == 4 else 135 if n != 5 else 112), t, look=(-.4, .1)) if k > .5 else None); (rr(c, 1380 - 330, 60, 0, 0, 0) if 0 else None); c.restore()
        if n == 5 and k > .5: c.save(); c.translate(1720, 330); c.rotate(.02); c.restore()
        glyphs(c, t, b, 1330, 800, 33, lab=True); vignette(c, .36)
    f.__name__ = f's_who{n}'; return f
def s_faces(c, t, u, d):
    fl = lambda n: 0
    incab(c, t, 2420, 420, 1.45 + .05 * u / d, 'blue', dark=.60, holes=((2572, 500, 420, .9, .35),), view=dict(here=(1, 2, 4, 5), steady=1.0), actors=lambda c: hero(c, 2370, 985, 560, face=False, hands=((-.15, .19), (.17, .10)))); q = ease((t - A('n1n', 5) + .1) / .3)
    for i, n in enumerate((1, 2, 4, 5)):
        k = out_back((t - A('n1n', 0) - .12 - i * .10) / .24, 1.7) if t > A('n1n', 0) + .12 + i * .10 else 0
        if k > .02: x, y = 330 + i * 235, 250; c.arc(x, y, 88 * k, 0, 2 * math.pi); fill_stroke(c, mix(TC[n], (1, 1, 1), .25), 13); text(c, '?', x, y + 48, 140 * k, INK)
    vignette(c, .42)
def s_sleep(c, t, u, d):
    out = lambda n: 1 - ease((t - A('n1n', 13) - .10 - {1: 0, 2: .28, 4: .56, 5: .84, 3: 1.12}[n]) / .5)
    here = (1, 2, 4, 5)
    with vlook(c, 1200, 675 - 40 * ease(u / d), .806 + .035 * u / d):
        blit(c, valley_base('blue')); [minitower(c, x, y + 3, TH[n], mix(rgb(VT['blue']['pn']), INK, .5), .75 * out(n)) for n, (x, y) in PK.items()]
        for n in here: x, y = lampspot(n); k = out_back((t - A('n1n', 12) + .10 - .05 * n) / .3) if t > A('n1n', 12) - .10 + .05 * n else 0; lampglow(c, x, y, n, .75 * clamp(k) * out(n), 1.0, steady=out(n))
        summit(c, 1200, 1268, 330, 'blue', 5, False, 300); tower(c, 1200, 1274, 560, t, 'blue', lit=out(3))
    vignette(c, .45); fade_out(c, u, d, .35)
B1 = lambda n: sig('n1', n)['t0']
SHOTS_A = [(0, s_five), (A('h1', 3) - .10, s_people), (A('h1', 10) - .10, s_nineblink), (A('h1', 18) - .02, s_fourback), (S0('h2') - .06, s_three), (A('h2', 6) - .10, s_two), (A('h2', 8) - .06, s_onelight), (A('h2', 10) - .10, s_wont), (S0('title') - .20, s_title),
           (CS[1], card1), (A('n1a', 2) - .10, s_fillin), (A('n1a', 16) - .22, s_howhard), (S0('n1b') - .10, s_climb), (A('n1b', 9) - .12, s_room), (A('n1b', 19) - .08, s_nocurt), (A('n1b', 23) - .15, s_down),
           (S0('n1c') - .15, s_sense), (A('n1c', 17) - .12, s_mirror1), (A('n1c', 30) - .12, s_stool1), (S0('n1d') - .15, s_poster1), (S0('n1e') - .30, s_ways), (S0('n1f') - .15, s_rule), (S0('n1g') - .15, s_letters), (A('n1g', 8) - .15, s_ok), (S0('n1h') - .18, s_nine1),
           (B1(3) - .06, s_send1), (S0('n1i') - .22, s_dark1), (B1(1) - .10, who_(1, lambda: A('n1j', 5) - .12)), (S0('n1k') - .15, who_(2, lambda: A('n1k', 7) - .12)), (S0('n1l') - .12, who_(4, lambda: A('n1l', 9) - .12)), (S0('n1m') - .12, who_(5, lambda: A('n1m', 10) - .12)), (S0('n1n') - .15, s_faces), (A('n1n', 10) - .12, s_sleep)]
