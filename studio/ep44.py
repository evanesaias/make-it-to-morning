"""Episode 44. A true story. One plastic handle breaks, and he falls off his fishing boat at half past three in the morning, forty miles from land. The boat goes on by itself. Everybody says: kick off your boots. His are holding him up, so he puts one under each arm and gives himself one job: live till morning. Sunrise comes, and nobody even knows that he is gone. The handle that threw him in tells his friend where to look. His own boat goes past him, and all he can think of is the burgers. At three in the afternoon a helicopter that is almost out of gas sees two boots that wave. "We've been looking for you for nine hours." "I've been looking for you for twelve."
For people who watch twice: the tag at the top right says what is true, and turns round three times. The note on the bunk says WAKE ME AT 11:30 (that is true: he let his friend sleep). One of the two red laces has come undone in the water, and after the one with the light has been there both are tied. The boat is called BACK SOON. In the picture with the many spots of light he really is there, always in the same place. Size ten is on the soles.
python3 ep44.py sheet 0.. | at out.jpg 1.2 3 | big out.jpg 1.2 | render out.mp4 a b | shots | words"""
import sys
from assets_over import *
from assets_space import say38
from assets_roof import himback43
from assets_sink import stands37, lamp37, barefeet37
from assets_ash import darkarm39, armup39
from follow import night_tag, follow_button

NIGHT = 44
PLAN = [('hook', .10, .22), ('boat', .12, .35), ('title', .20, .32), ('kick', .14, .40), ('air', .12, .40), ('job', .14, .40), ('shark', .16, .45), ('light', .14, .50), ('sun', .18, .45), ('wake', .16, .35), ('area', .14, .95), ('burg', .10, .45), ('heli', .14, .40), ('swim', .30, .30), ('end', .16, 1.65)]
L, TOTAL = timeline('ep44', PLAN); TOTAL = round(TOTAL * 30) / 30; SAY['soft'] = SAY['narrator']; SAY['swimmer'] = rgb('FF9A5C'); CH = caption_chunks(L); CH = recut([ch for ch in CH if ch['key'] != 'title'], {'wake': {12: 13}})
hook, boat, title, kick, air, job, shark, light, sun, wake, area, burg, heli, swim, end = [L[k] for k, _, _ in PLAN]
M0, M1 = 210, 330      # 3:30 AM, 5:30 AM: the end of July
CLOCK = clock([(0, 210), (hook.t1, 211), (boat.t1, 213), (title.t1, 215), (kick.t1, 219), (air.t0, 222), (air.t1, 227), (job.t0, 232), (job.at(10) - .101, 240), (job.at(10) - .10, 246), (shark.t0, 251), (shark.t1, 257), (light.t0 - .101, 262), (light.t0 - .10, 281), (light.at(15), 288), (sun.t0 - .13, 309), (sun.t0 - .12, 330), (sun.at(6), 331), (wake.t0 - .101, 334), (wake.t0 - .10, 365), (wake.at(13), 380), (area.t0 - .101, 384), (area.t0 - .10, 545), (area.t1, 560), (burg.t0 - .081, 566), (burg.t0 - .08, 760), (burg.t1, 768), (heli.t0 - .121, 771), (heli.t0 - .12, 900), (heli.t1, 903), (swim.t0 - .141, 904), (swim.t0 - .14, 926), (end.t0, 928), (end.at(9), 930), (TOTAL, 931)])
YEL, RED = 'FFE9A6', 'E8375A'
TAGS = [(0, 'TRUE STORY', YEL), (light.t0 - .14, 'NOT THIS PART', RED), (sun.t0 - .16, 'TRUE AGAIN', YEL), (burg.at(15) - .06, 'ALSO TRUE', YEL), (heli.t0 - .16, 'TRUE STORY', YEL), (TOTAL - .46, 'NOT THIS PART', RED)]
START = {}; _now = ['']
def on(l, i): return l.at(i) - START[_now[0]]
def here(x): return x - START[_now[0]]
def cam(c, z, x, y, dx=0, dy=0, rot=0): return Cam(c, z, x, y, dx, dy, rot)
def say_(l, t): return next((.35 + .65 * abs(math.sin((t - w[1]) * 15 + .5)) for w in l.words if w[1] - .02 < t < w[2] + .02), 0.0)
def hours(t): return max(0.0, (CLOCK(t) - 210) / 60)
def lines_(c, x, y, u, r0=90, r1=190, n=10, w=12, col=SUN_L, a0=0.0, a1=6.283): [line(c, [(x + math.cos(a) * (r0 + 60 * ease(u / .16)), y + math.sin(a) * (r0 + 60 * ease(u / .16))), (x + math.cos(a) * (r1 + 90 * ease(u / .16)), y + math.sin(a) * (r1 + 90 * ease(u / .16)))], w, col, 1 - ramp(u, .16, .36)) for a in [a0 + (a1 - a0) * i / n for i in range(n)]] if 0 < u < .36 else None
MOONP = (800, 500)
def nightsea(c, t, at=None, hz=740, px=800, moon_=MOONP, tod='night', amp=1.0, dx=0.0): sky44(c, t, tod, hz, moon_); S = Sea44(t, tod, hz, px=px, amp=amp, dx=dx); S.draw(c, at(S) if at else None); return S
def daysea(c, t, at=None, hz=740, tod='day', amp=1.0, sun=None, px=None): sky44(c, t, tod, hz, None, sun); S = Sea44(t, tod, hz, px=px, amp=amp); S.draw(c, at(S) if at else None); return S
def buoy44(c, x, y, s, t, lit=1.0, flag=True, face=1):
    """What a lobster line hangs on: a stick with a flag and an orange ball."""
    b = .07 * math.sin(t * 1.9 + x); c.save(); c.translate(x, y); c.rotate(b)
    if flag: line(c, [(0, s * .5), (0, -s * 2.3)], s * .15, INK); line(c, [(0, s * .5), (0, -s * 2.3)], s * .06, mt('F2F5FF', lit)); w = s * .10 * math.sin(t * 7); path(c, ('M', 0, -s * 2.3), ('C', face * s * .4, -s * 2.4 + w, face * s * .7, -s * 2.0 - w, face * s * 1.15, -s * 2.05), ('L', face * s * 1.10, -s * 1.45), ('C', face * s * .7, -s * 1.42 - w, face * s * .4, -s * 1.8 + w, 0, -s * 1.65), 'Z'); fs44(c, mt('2C3154', lit), s * .07)
    c.new_path(); c.arc(0, 0, s * .56, 0, 7); fs44(c, mt('FF7A2E', lit), s * .10); oval(c, -s * .18, -s * .24, s * .16, s * .10, -.5); fillc(c, (1, 1, 1), .5); rr(c, -s * .12, -s * .72, s * .24, s * .24, s * .05); fs44(c, mt('2C3154', lit), s * .06); c.restore()
# ---------------- the handle ----------------
SN = .16      # when it breaks
def s_snap(c, t, u, d):
    """One plastic handle. He goes back three steps, and there are only two."""
    q = u - SN; sky44(c, t, 'night', 760, (180, 560), None, 58); S = Sea44(t, 'night', 760, px=180); S.draw(c); roll = .014 * math.sin(t * 1.6)
    with cam(c, lerp(1.06, 1.22, ease(u / d)), 430, 940, dx=lerp(0, 40, ease(u / d)), dy=shake(u, SN, 16, 10, 55), rot=roll):
        deck44(c, t, broke=1 if q > 0 else 0, stub=math.sin(q * 60) * math.exp(-q * 5) if q > 0 else 0)
        if q < 0: k = ease(u / SN); r = hero(c, 452 - 6 * k, 1150, 420, lean=-.46 - .05 * k, pack=False, feet=((-.02, 0), (.17, 0)), hands=((.325, .20), (.33, .25)), mood='cross')
        else:
            f = ramp(q, 1.26, 1.72); st = ramp(q, 0, .36); X = lerp(446, 326, out_cubic(st)); w = q * 21
            if f <= 0:
                a = -.34 - .16 * math.sin(q * 5.2 + .5); p = st * 9; fe = ((-.02 - .10 * math.sin(p) * (1 - st), -.05 * abs(math.sin(p)) * (1 - st)), (.10 + .10 * math.sin(p) * (1 - st) + .10 * max(0, math.sin(q * 5)) * (st > .9), -.05 * abs(math.cos(p)) * (1 - st) - .09 * max(0, math.sin(q * 5)) * (st > .9)))
                h = ((.24 * math.cos(w) - .02, .24 * math.sin(w) + .02), (.24 * math.cos(w + 2.6) + .02, .24 * math.sin(w + 2.6) + .02)); r = hero(c, X, 1150, 420, lean=a, pack=False, feet=fe, hands=h, mood='shock', look=(1, .4) if q < .8 else (-.6, 1)); sh = r['shoulder']; grip44(c, sh[0] + h[1][0] * 420, sh[1] + h[1][1] * 420, 70, w)
            else:
                g = f * f; c.save(); c.translate(lerp(300, 120, f), lerp(1000, 1560, g)); c.rotate(-1.0 * f - .5); hero(c, 0, 200, 420, pack=False, feet=((-.16, -.02), (.2, -.10)), hands=((-.24, -.16), (.25, -.12)), mood='shock', look=(1, -.6)); c.restore(); grip44(c, lerp(420, 380, f), lerp(860, 560, f), 70, w)
        soundword(c, 'SNAP!', 560, 660, 150, PAPER, q, .75, -20, -30, -.10); lines_(c, 580, 1070, q, 60, 130, 9)
    for k in (7, 8): S.row(c, k)
def s_fall(c, t, u, d):
    """And there she goes."""
    q = .06; e = ease(ramp(u, .46, .74)); m = math.exp(-max(0, u - .46) * 3)
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 540, 960, dy=shake(u, q, 22, 7, 40)):
        nightsea(c, t, lambda S: {1: [lambda: stern44(c, 620, S.y(2, 620), lerp(440, 370, u / d), t, roll=.03 * math.sin(t * 1.7))], 2: [lambda: wake44(c, 620, S.y(2, 620) + 14, 460, 1110, 90, 260, t)],
            3: [lambda: him44(c, 430, S.y(4, 430) + lerp(260, 0, e) - 34 * m * e, 150, t, 0, 1.02, mood='shock', look=(.3, -.2), hands=((-1.9, .2), (1.9, .1))) if u > .44 else None, lambda: splash44(c, 430, 1160, u - q, 1.25)], 4: [lambda: rings44(c, 430, 1200, 190, t, 'CFE0FF', .6) if u > .4 else None]}, hz=640, moon_=(200, 470), px=200)
        soundword(c, 'SPLASH', 400, 760, 128, rgb('DDE9FF'), u - q, .75, -10, -50, -.06)
def s_map(c, t, u, d):
    """Forty of them."""
    with cam(c, lerp(1.10, 1.0, ease(u / d)), 540, 900): map44(c, t, ease(ramp(u, .05, .75)), u / d)
# ---------------- she is not stopping ----------------
def s_leave(c, t, u, d):
    """He waves at a boat with nobody awake on it."""
    w = math.sin(t * 13); v = u / d
    nightsea(c, t, lambda S: {1: [lambda: stern44(c, 640, S.y(2, 640) + 6, lerp(400, 225, ease(v)), t, roll=.03 * math.sin(t * 1.7))], 2: [lambda: wake44(c, 640, S.y(2, 640) + 20, 420, 1200, 60, 300, t)], 4: [lambda: himback43(c, 330, S.y(5, 330) - 268, 142, t, .05 * w, False), lambda: armup39(c, (452, S.y(5, 330) - 20), (590, S.y(5, 330) - 150), (584 + 46 * w, S.y(5, 330) - 360), 84)]}, hz=640, moon_=(200, 480), px=200)
def s_auto(c, t, u, d):
    """The wheel knows the way."""
    with cam(c, lerp(1.0, 1.08, ease(u / d)), 560, 900, rot=.012 * math.sin(t * 1.6)): helm44(c, t, .03 * math.sin(t * 1.6))
def s_sleep(c, t, u, d):
    """He was going to wake his friend at half past eleven, and then he let him sleep."""
    with cam(c, lerp(1.02, 1.08, ease(u / d)), 440, 1000, rot=.012 * math.sin(t * 1.6)): bunk44(c, t); [soundword(c, 'z', 330 + 30 * i, 940 - 20 * i, 86, PAPER, (u * 1.1 + i * .45) % 1.35, 1.3, 44, -70) for i in range(3)]
def s_vest(c, t, u, d):
    """It is dry, warm and well rested."""
    q = on(boat, 16); bg = lambda: (c.rectangle(-300, -300, W + 600, H + 700), lgrad(c, 0, 0, 1080, 0, ((0, 'E8DCC4'), (1, 'C6B498'))), c.fill(), [line(c, [(-300, 110 + 128 * i), (W + 300, 110 + 128 * i)], 7, INK, .16) for i in range(16)])
    with cam(c, lerp(1.0, 1.10, ease(u / d)), 640, 820):
        bg(); glow(c, 640, 300, 900, rgb('FFF3C9'), .7); c.rectangle(-300, 300, 520, 1100); c.save(); c.clip(); sky44(c, t, 'night', 760, (60, 560), None, 44); S = Sea44(t, 'night', 760, px=60); S.draw(c, {2: [lambda: (glow(c, 60, S.y(3, 60) - 24, 60, rgb('BFD0FF'), .8), him44(c, 60, S.y(3, 60), 26, t, 0, hands=((-1.7, -1.2 + .5 * math.sin(t * 13)), (1.7, -1.2 - .5 * math.sin(t * 13)))))]}); c.restore(); c.rectangle(-300, 300, 520, 1100); c.set_source_rgb(*INK); c.set_line_width(18); c.stroke()
        rr(c, 560, 448, 170, 54, 14); fs44(c, 'A87C58', 10); line(c, [(645, 500), (645, 545), (665, 556)], 20, INK); line(c, [(645, 500), (645, 545), (665, 556)], 9, rgb('D9A441')); vest44(c, 650, 545, 560, t, 1, ramp(u, q + .1, q + .3)); k = out_back(ramp(u, .22, .44), 1.7)
        if k > .02: c.save(); c.translate(905, 720); c.rotate(.10); c.scale(k, k); rr(c, -130, -56, 260, 112, 14); fs44(c, 'FFE169', 10); text(c, 'NEVER', 0, -8, 50, INK); text(c, 'USED', 0, 40, 50, INK); c.restore()
def s_title(c, t, u, d):
    """Two moons."""
    with cam(c, lerp(1.0, 1.05, u / d), 540, 1000): nightsea(c, t, lambda S: {2: [lambda: him44(c, 790, S.y(3, 790), 76, t, 0, 1.05, look=(-.4, -.5))]}, hz=1010, moon_=(790, 925), px=790)
    wash(c, (.02, .03, .10), .14); title_words(c, u, 670)
# ---------------- what everybody says ----------------
def gull44(c, x, y, r, t, talk=0.0):
    c.save(); c.translate(x, y); c.rotate(.05 * math.sin(t * 8)); c.scale(r, r); path(c, ('M', -.85, 2.2), ('C', -.95, .9, -.9, .4, -.72, .0), ('C', -.8, -1.05, .8, -1.05, .72, .0), ('C', .9, .4, .95, .9, .85, 2.2), 'Z'); fs44(c, 'FFFFFF', .10); [(oval(c, m * .32, -.18, .13, .15), fillc(c, INK), line(c, [(m * .10, -.42), (m * .52, -.55)], .10, INK)) for m in (-1, 1)]; o = .30 * talk; poly(c, [(-.24, .10 - o * .3), (.24, .10 - o * .3), (0, .55 + o)]); fs44(c, 'FFB02E', .09); (poly(c, [(-.12, .20), (.12, .20), (0, .42 + o * .8)]), fillc(c, '8A2A30')) if talk > .2 else None; c.restore()
def cod44(c, x, y, r, t, talk=0.0):
    c.save(); c.translate(x, y); c.rotate(.06 * math.sin(t * 7 + 1)); c.scale(r, r); path(c, ('M', -.7, 2.0), ('C', -.98, .8, -.9, -.8, 0, -1.0), ('C', .9, -.8, .98, .8, .7, 2.0), 'Z'); fs44(c, '58B0A4', .10); [(c.new_path(), c.arc(m * .44, -.34, .27, 0, 7), fs44(c, 'FFFFFF', .07), c.new_path(), c.arc(m * .40, -.30, .12, 0, 7), fillc(c, INK)) for m in (-1, 1)]; oval(c, 0, .34, .34, .12 + .16 * talk); fs44(c, '8A2A30', .09); [path(c, ('M', m * .78, .6), ('C', m * 1.2, .5, m * 1.4, .9, m * 1.3, 1.3), ('C', m * 1.1, 1.2, m * .9, 1.2, m * .80, 1.2), 'Z') or fs44(c, '3E8E88', .08) for m in (-1, 1)]; c.restore()
def s_every(c, t, u, d):
    """Everybody."""
    c.rectangle(0, 0, W, H); lgrad(c, 0, 0, 0, H, ((0, '1B6F80'), (1, '123A5C'))); c.fill(); rays(c, 540, 1000, t, .16, 16, (.7, 1, 1)); T = lambda i: .5 + .5 * math.sin(t * 17 + i * 1.7); hop = lambda i: -16 * abs(math.sin(t * 8.5 + i))
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 1000):
        for i, (x, y, r, k, sh, col) in enumerate(((165, 860, 88, 25, '4A7FB8', '3A3F70'), (900, 840, 88, 34, '8E5AA8', '6A3F80'), (540, 800, 96, 6, '3F9A6A', '2E7A52'))): yy = y + hop(i); bibs44(c, x, yy, r, col, sh); face26(c, x, yy, r, k, mood='cross' if i != 2 else 'calm', talk=T(i))
        gull44(c, 330, 1035 + hop(3), 118, t, T(3)); cod44(c, 760, 1040 + hop(4), 122, t, T(4)); [(c.rectangle(-300, y, W + 600, 104), fs44(c, '8A6A50', 11), line(c, [(-300, y + 24), (W + 300, y + 24)], 6, rgb('B38A66'), .8)) for y in range(1216, 2000, 116)]; k = out_back(ramp(u, .40, .60), 1.7); say38(c, 540, 560, ('KICK OFF', 'YOUR BOOTS!'), k, 88, (-30, 150))
def weight44(c, x, y, s): poly(c, [(x - s * .42, y), (x + s * .42, y), (x + s * .62, y + s * .95), (x - s * .62, y + s * .95)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fs44(c, '3C4468', s * .09); c.new_path(); c.arc(x, y - s * .10, s * .20, math.pi, 0); c.set_source_rgb(*INK); c.set_line_width(s * .15); c.stroke(); text(c, '1 TON', x, y + s * .66, s * .36, PAPER)
def s_drag(c, t, u, d):
    """What they think happens."""
    q = on(kick, 10) + .22; v = ease(u / d); Y = 640 + 90 * v
    with cam(c, lerp(1.0, 1.05, v), 540, 900):
        def him(w):
            legs44(c, 540, Y + 206, 88, t * 1.4, socks=False); c.save(); c.rectangle(-300, -300, W + 600, Y + 250 + 300); c.clip(); bust(c, 540, Y, 112, t, pack=False, halo=False, mood='shock', look=(0, -1), hands=((-1.0, -1.7 + .12 * math.sin(t * 15)), (1.0, -1.7 - .12 * math.sin(t * 15))), bends=(1, -1)); c.restore()
            for m in (-1, 1): line(c, [(540 + m * 52, Y + 300), (540 + m * 128, Y + 330)], 40, INK); line(c, [(540 + m * 52, Y + 300), (540 + m * 128, Y + 330)], 22, rgb('3A3F70')); weight44(c, 540 + m * 150, Y + 332, 136)
        split44(c, t, 440, at=him, moon_=(840, 380), hz=400)
        [bubble_(c, 540 + 60 * math.sin(i * 2.1 + t), 560 + 90 * v - ((t * 260 + i * 83) % 200), 12 + 4 * (i % 4)) for i in range(5)]
    cross_(c, 540, 830, 190, u - q)
def s_toes(c, t, u, d):
    """Pop. Pop."""
    q1, q2 = on(kick, 14) - .10, on(kick, 16) - .10; P_ = [out_back(ramp(u, q, q + .20), 2.2) for q in (q1, q2)]
    def near(S):
        for i, (x, m) in enumerate(((262, -1), (818, 1))): (sole44(c, x + 4 * math.sin(t * 3 + i), S.y(4, x) - 178 * P_[i] + 190, 262, .12 * m + .03 * math.sin(t * 4 + i)) if P_[i] > .02 else None)
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 960):
        nightsea(c, t, lambda S: {2: [lambda: him44(c, 540, S.y(3, 540) - 6, 122, t, 0, .95 + .35 * (P_[0] + P_[1]) / 2, 'shock' if u > q1 else 'scared', (-.9, .7) if q1 < u < q2 else (.9, .7) if u > q2 else (0, .8))], 3: [lambda: near(S)], 4: [lambda: [rings44(c, x, S.y(4, x) + 34, 190, t, 'CFE0FF', .6) if P_[i] > .5 else None for i, x in enumerate((262, 818))]]}, hz=640, moon_=(860, 470))
    [soundword(c, 'POP', x, 720, 124, SUN_L, u - q, .6, 0, -50, r) for q, x, r in ((q1, 230, -.12), (q2, 850, .12))]; [splash44(c, x, 1200, u - q, .55, seed=5 + i, n=10, dur=.6) for i, (q, x) in enumerate(((q1, 262), (q2, 818)))]
# ---------------- a trick with air ----------------
def s_turn(c, t, u, d):
    """The water goes out, and the air goes in."""
    q = on(air, 4) - .04; r = lerp(.55, math.pi, out_back(ramp(u, q, q + .34), 1.2)); bx, by = 782, lerp(700, 560, ease(ramp(u, q, q + .3)))
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 560, 860):
        def him(w):
            legs44(c, 400, w(400) + 270, 140, t); c.save(); c.rectangle(-300, -300, W + 600, w(400) + 330 + 300); c.clip(); bust(c, 400, w(400) - 200, 145, t, pack=False, halo=False, mood='calm', look=(.9, -.3), hands=((-1.7, 2.6), None), bends=(-1, 1)); c.restore(); path(c, ('M', 400 - 174, w(400) + 322), ('C', 280, w(400) + 372, 520, w(400) + 372, 574, w(400) + 322)); c.set_source_rgb(*INK); c.set_line_width(16); c.stroke()
            k = ramp(u, q + .06, q + .30) * (1 - ramp(u, q + .86, q + 1.15)); x0, y0 = bx - 18, by + 300
            if k > .02: [line(c, [(x0 + 26 * (i - 2) + 8 * math.sin(t * 11 + i), y0 - 20), (x0 + 32 * (i - 2) + 8 * math.sin(t * 11 + i + 1), min(w(700) + 12, y0 + 330 * k))], 24, rgb('BBD8FF'), .95) for i in range(5)]
            hq = (bx + 206 * (-.34 * math.cos(r) + .36 * math.sin(r)), by + 206 * (-.34 * math.sin(r) - .36 * math.cos(r))); rb44(c, bx, by, 206, r, 1, 1, 0, t); arm3(c, (520, w(400) + 40), (lerp(660, 700, ease(ramp(u, q, q + .3))), w(400) - 10), hq, 138)
        split44(c, t, 880, at=him, moon_=(200, 480))
def s_trap(c, t, u, d):
    """Glug, says the boot, and then it stops."""
    k = ease(ramp(u, 0, .34)); y = lerp(420, 690, k); A = clamp(lerp(1.36, 1.02, ramp(u, .1, .5)), .2, 1.36); q = .30
    with cam(c, lerp(1.0, 1.05, u / d), 540, 900):
        split44(c, t, 600, at=lambda w: (rb44(c, 560, y, 520, math.pi, 1, 1, 0, t, A), [sleeve(c, (560 + m * 640, y + 210), (560 + m * 250, y + 330), 150, 1 if m < 0 else -1) for m in (-1, 1)]), moon_=(880, 420), hz=560)
        z = out_back(ramp(u, q, q + .18), 1.8); (text(c, 'AIR', 0, 0, 1) if False else None)
        if z > .02: c.save(); c.translate(515, y + 185); c.scale(z, z); text(c, 'AIR', 0, 34, 120, rgb('1B5FB0'), stroke=0); c.restore()
        [line(c, [(X, y + 520), (X, y + 420), ], 18, SUN_L, .95) or poly(c, [(X - 34, y + 430), (X + 34, y + 430), (X, y + 372)]) or fillc(c, SUN_L, .9) for X in (250, 860)] if u > .45 else None
def s_arm(c, t, u, d):
    """One under this arm."""
    q = on(air, 14) - .10; k = out_back(ramp(u, q, q + .24), 1.8)
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 540, 880):
        split44(c, t, 800, at=lambda w: body44(c, 540, w(540) + 6, 150, t, 1 if u > q else 0, (1, 0), None, lerp(.95, 1.45, k), 'scared' if u < q else 'calm', (.6, .3), hands=None if u > q else ((-2.0, 2.2), (2.0, 1.4))), moon_=(880, 470)); (rb44(c, lerp(980, 795, ease(u / q)), lerp(560, 640, ease(u / q)), 201, math.pi, 1, -1, 0, t) if u < q else None)
    soundword(c, 'POP', 860, 640, 100, SUN_L, u - q, .6, 20, -40, .1)
def s_two(c, t, u, d):
    """And one under that one. It is almost comfortable."""
    q = on(air, 19) - .08; k = out_back(ramp(u, q, q + .24), 1.8); m = 'scared' if u < q else 'smug'
    with cam(c, lerp(1.0, 1.10, ease(u / d)), 540, 900):
        nightsea(c, t, lambda S: {3: [lambda: him44(c, 540, S.y(4, 540) + 30, 170, t, 2 if u > q else 1, lerp(1.42, 1.95, k), m, (-.7, .2) if u < q else (0, 0), hands=((-2.1, -.1), None) if u < q else None, tie=(1, 0)), lambda: rb44(c, lerp(120, 252, ease(u / q)), lerp(720, 830, ease(u / q)), 228, math.pi - .1, 1, 1, 1, t) if u < q else None], 4: [lambda: rings44(c, 540, S.y(4, 540) + 60, 330, t, 'CFE0FF', .55)]}, moon_=(860, 470))
    soundword(c, 'POP', 230, 700, 110, SUN_L, u - q, .6, -20, -40, -.1); lines_(c, 540, 840, u - q, 330, 420, 14)
# ---------------- one job ----------------
def s_job(c, t, u, d):
    """A list with one thing on it."""
    k = out_back(ramp(u, on(job, 4) - .06, on(job, 4) + .16), 1.7)
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 900): nightsea(c, t, lambda S: {4: [lambda: him44(c, 540, S.y(5, 540) - 6, 150, t, 2, None, 'calm', (0, -.9), tie=(1, 0))]}, hz=880, moon_=None, px=540); job44(c, 540, 612, k, 0, t)
def s_live(c, t, u, d):
    """All those stars, one after the other."""
    v = u / d; c.rectangle(0, 0, W, H); lgrad(c, 0, 0, 0, 1300, ((0, '050922'), (.6, '16245E'), (1, '3A4E9A'))); c.fill()
    with cam(c, lerp(1.0, 1.06, ease(v)), 540, 900):
        R = random.Random(4); c.save(); c.rectangle(-200, -200, W + 400, 1130); c.clip()
        for i in range(120): r = 40 + 1250 * R.random() ** .8; a0 = R.uniform(0, 6.283); L_ = .06 + .5 * ease(v); c.new_path(); c.arc(360, 560, r, a0, a0 + L_); c.set_source_rgba(1, 1, 1, R.uniform(.25, .9)); c.set_line_width(R.uniform(2, 4.6)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        c.restore(); S = Sea44(t, 'night', 900, px=640); moon(c, lerp(760, 900, v), lerp(560, 760, v), 58); S.draw(c, {2: [lambda: him44(c, 480, S.y(3, 480), 66, t, 2, None, 'cold', (.6, -.2), tie=(1, 0), shiver=1, blue=.3)]})
def s_said(c, t, u, d):
    """Word for word."""
    nightsea(c, t, hz=820, moon_=None, px=None); wash(c, (.02, .03, .10), .45); glow(c, 540, 780, 760, rgb('FFF0C8'), .35); quote44(c, 540, 790, out_back(ramp(u, .02, .24), 1.5) * lerp(1, 1.07, u / d), t)
# ---------------- visitors ----------------
def s_fins(c, t, u, d):
    """He is not alone any more."""
    with cam(c, lerp(1.05, 1.12, ease(u / d)), 540, 960):
        nightsea(c, t, lambda S: {2: [lambda: fin44(c, lerp(980, 700, u / d), S.y(3, 860) + 6, 74, -1)], 4: [lambda: him44(c, 540, S.y(5, 540), 145, t, 2, None, 'shock', (-.9 if u > d * .5 else .9, .2), tie=(1, 0))], 5: [lambda: fin44(c, lerp(60, 360, u / d), S.y(6, 200) + 10, 140, 1)]}, hz=700, moon_=(860, 470))
SHW = 690
def sharkhim(c, w, t, mood, look): body44(c, 540, w(540) + 6, 92, t * .25, 2, (1, 0), None, 1.92, mood, look, legs=False); legs44(c, 540, w(540) + 172, 104, t * .22, .95)
def s_sharks(c, t, u, d):
    """They come to look at his socks."""
    q = on(shark, 4) - .1; k = ease(ramp(u, 0, .55)); m = lambda f: 1 if u > q + f else 0
    with cam(c, lerp(1.0, 1.09, ease(u / d)), 540, 960):
        split44(c, t, SHW, at=lambda w: (sharkhim(c, w, t, 'shock', (0, 1)), shark44(c, lerp(-420, 150, k), 1030 + 8 * math.sin(t * 2), 640, t, 1, (1, .1), .4 + .8 * m(.3), 1 if u > q + .22 and u < q + .30 else 0, -.04), shark44(c, lerp(1500, 938, k), 1130 + 8 * math.sin(t * 2 + 1), 600, t + .7, -1, (1, -.35), .3 - 1.0 * m(.5), 0, -.04)), moon_=(850, 480), hz=640)
def s_shleave(c, t, u, d):
    """No, thank you."""
    q = .34; k = ramp(u, q + .1, d); g = k * k
    with cam(c, lerp(1.09, 1.02, ease(u / d)), 540, 960):
        split44(c, t, SHW, at=lambda w: (sharkhim(c, w, t, 'shock' if u < .8 else 'calm', (0, 1)), shark44(c, lerp(150, -520, g), 1030 + 60 * g, 640, t * (1 + k), 1 if u < q + .16 else -1, (1, 0) if u < q else (1, .1), -.6, 0, 0, mouth=-1), shark44(c, lerp(938, 1620, g), 1130 + 50 * g, 600, t * (1 + k), -1 if u < q + .10 else 1, (1, 0), -.6, 1 if u < .12 else 0, 0, mouth=-1)), moon_=(850, 480), hz=640)
    soundword(c, 'MEH', 540, 1130, 100, PAPER, u - .14, .8, 0, -40)
# ---------------- the one with the light ----------------
def walker(c, S, k, x, s, t, u, sp=1.0, face=-1):
    y = S.y(k, x); glow(c, x, y + 10, s * .9, SUN_L, .45); [ring41(c, x - face * 34 * i * sp, S.y(k, x - face * 34 * i * sp) + 8, ((u + i * .27) % .8), s * .22) for i in range(3)]; return carrier(c, x, y + 6, s, t, sp, face)
def s_walks(c, t, u, d):
    """As if it were a street."""
    v = u / d; z = 1 if u > .6 else 0
    with cam(c, lerp(1.0, 1.08, ease(v)), 600, 900):
        nightsea(c, t, lambda S: {2: [lambda: walker(c, S, 3, lerp(1010, 640, v), 330, t, u)], 4: [lambda: him44(c, 330, S.y(5, 330), 128, t, 2, None, 'tired' if u < .5 else 'calm', (.5, .3), tie=(1, 0), blink=1 if u > .5 else 0, tilt=.14)]}, hz=700, moon_=None, tod='late', px=None)
def foot44(c, x, y, s, rot=0.0, a=1.0):
    """A bare foot of the one with the light from the side, heel left, dark with a bright edge."""
    Q = (('M', -.30, -1.7), ('L', -.27, -.42), ('C', -.40, -.20, -.40, .02, -.18, .04), ('L', .72, .04), ('C', .92, .02, .90, -.14, .74, -.18), ('C', .44, -.22, .22, -.34, .16, -.52), ('L', .12, -1.7)); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); path(c, *Q, 'Z'); fillc(c, (.03, .04, .10), a); path(c, *Q); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(*rgb('FFF3C9'), .9 * a); c.set_line_width(.045); c.stroke(); [(c.new_path(), c.arc(.80 - .075 * i, -.02 - .012 * i, .062 - .006 * i, 0, 7), fillc(c, (.03, .04, .10), a), c.new_path(), c.arc(.80 - .075 * i, -.02 - .012 * i, .062 - .006 * i, 0, 7), c.set_source_rgba(*rgb('FFF3C9'), .8 * a), c.set_line_width(.022), c.stroke()) for i in range(4)]; c.restore()
def s_water(c, t, u, d):
    """Every step makes a ring of light, and nothing else."""
    v = u / d; hz = 700; y0 = 1130; T_ = 1.05
    with cam(c, lerp(1.0, 1.06, v), 540, 960):
        sky44(c, t, 'late', hz); S = Sea44(t, 'late', hz, amp=.55); [S.row(c, k) for k in range(0, 4)]; X0 = lerp(700, 420, v); glow(c, X0 + 20, 430, 900, SUN, .45); glow(c, X0 + 20, 330, 560, SUN_L, .55); G = rgb('FFF3C9'); dk = (.03, .04, .10)
        X_ = list(range(-300, 1420, 30)); yw = lambda x: y0 - 34 + 9 * math.sin(x * .007 + t * 1.3) + 4 * math.sin(x * .017 - t * 1.9); poly(c, [(x, yw(x)) for x in X_] + [(1420, 2100), (-300, 2100)]); lgrad(c, 0, y0 - 40, 0, y0 + 420, ((0, mix(rgb('505A9E'), SUN_L, .16)), (1, rgb('131D4C')))); c.fill(); line(c, [(x, yw(x)) for x in X_], 7, mix(rgb('B0B8EA'), SUN_L, .5), .9); glow(c, X0, y0 + 20, 620, SUN_L, .45)
        for i in (0, 1):      # two feet, one after the other: on the water for half of the time, in the air for the other half
            ph = (u / T_ + i * .5) % 1; on_ = ph < .5; a = ph / .5 if on_ else (ph - .5) / .5; x = X0 + (lerp(-125, 125, a) if on_ else lerp(125, -125, ease(a))); li = 0 if on_ else math.sin(math.pi * a); hx, hy = X0 + (14 if i else -14), 560; f = (x, y0 - 120 * li); kn = (x * .45 + hx * .55 - 62 * li - 16, 830 - 26 * li)
            for w_, col in ((86, G), (68, dk)): line(c, [(hx, hy), kn, (f[0] + 26, f[1] - 96)], w_, col)
            c.save(); c.translate(*f); c.rotate(.30 * li); c.scale(-1, 1); Q = (('M', -.44, -1.0), ('C', -.46, -.60, -.56, -.36, -.50, -.10), ('C', -.46, .02, -.20, .02, -.05, -.05), ('C', .15, -.10, .30, .0, .55, .02), ('C', .86, .06, 1.02, -.06, .92, -.20), ('C', .80, -.34, .30, -.44, .10, -.72), ('L', .06, -1.0)); c.scale(118, 118); path(c, *Q); fillc(c, dk); path(c, *Q); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*G); c.set_line_width(.080); c.stroke(); [line(c, [(.80 - .13 * j, -.16 - .03 * j), (.84 - .13 * j, -.02 - .01 * j)], .040, G, .9) for j in range(1, 4)]; c.restore()
            u0 = u - ((u / T_ + i * .5) % 1) * T_      # the moment it touched the water
            for back in (0, 1): w0 = u - (u0 - back * T_); x0 = lerp(700, 420, clamp((u0 - back * T_) / d)) - 125 + 0; [ring41(c, x0 + 20, y0 + 12, w0 - .12 * j, 210, (1, .95, .8), 1.0) for j in (0, 1)] if 0 <= w0 < 1.1 else None
        B = 14 * math.sin(t * 5.6); path(c, ('M', X0 - 230, -300), ('L', X0 - 275 + B, 640), ('C', X0 - 100, 672, X0 + 100, 672, X0 + 275 - B * .4, 640), ('L', X0 + 220, -300), 'Z'); c.set_source_rgb(*dk); c.fill_preserve(); c.set_source_rgba(*G, .9); c.set_line_width(12); c.stroke(); [S.row(c, k) for k in range(6, 9)]
def s_lace(c, t, u, d):
    """He knows how this one goes."""
    q = on(light, 12) - .04; tied = u > q + .50; w = math.sin(t * 9) * (0 if tied else 1); o = ease(ramp(u, q + .56, q + .82)); i_ = ease(min(1, u / .3)); lx, ly = 800, 948
    with cam(c, lerp(1.0, 1.12, ease(u / d)), 700, 900):
        nightsea(c, t, lambda S: {3: [lambda: glow(c, 990, 520, 1100, SUN, .42), lambda: him44(c, 330, 1180, 190, t, 0, 1.92, 'calm', (0, 0), hands=((-2.0, 2.2), None), blink=1, tilt=.16, halo=False), lambda: rb44(c, 770, 715, 380, math.pi - .06, 1, -1, 1 if tied else 0, t), lambda: arm3(c, (490, 1130), (640, 1230), (690, 1120), 176)]}, hz=620, moon_=None, tod='late', px=None, amp=.7)
        glow(c, 1120, 420, 520, SUN_L, .8); glow(c, 1120, 420, 230, (1, .98, .88), .95); darkarm39(c, (1330, 560), (1180, 800), (lerp(1000, lx + 74, i_) + 14 * w + 110 * o, ly - 50 - 10 * abs(w) - 50 * o), 1, 66); darkarm39(c, (1330, 1060), (1120, 1180), (lerp(980, lx + 10, i_) - 14 * w + 160 * o, ly + 66 + 10 * abs(w) + 90 * o), -1, 66); lines_(c, lx - 30, ly, u - q - .50, 90, 140, 9)
def s_before(c, t, u, d):
    """And off he goes, to where it is already getting light."""
    v = u / d; k = ease(v); x = lerp(560, 640, k)
    with cam(c, lerp(1.0, 1.05, v), 540, 900):
        sky44(c, t, 'late', 740); glow(c, 640, 770, 900 * (.4 + .6 * k), rgb('FF9A70'), .15 + .45 * k); S = Sea44(t, 'late', 740, px=640, pa=.3 + .7 * k); s = lerp(260, 70, k); row = 1 if v > .45 else 2
        S.draw(c, {row - 1: [lambda: walker(c, S, row, x, s, t, u, 1.0, 1)], 4: [lambda: him44(c, 360, S.y(5, 360), 150, t, 2, None, 'calm', (0, 0), tie=(1, 1), blink=1, tilt=.12, halo=False)]}); L_ = (x, S.y(row, x) - s * .93); glow(c, *L_, 300 * k, SUN_L, .5 * k)
# ---------------- morning ----------------
def s_sun(c, t, u, d):
    """He made it."""
    v = ease(u / d); SUNNY[0] = ease(ramp(u, .05, .45)); y = lerp(730, 560, out_cubic(ramp(u, 0, 1.4))); hop = 26 * abs(math.sin(t * 6)) * ramp(u, .7, .9)
    with cam(c, lerp(1.0, 1.08, v), 540, 900):
        sky44(c, t, 'dawn', 740, None, (640, y, 92)); rays(c, 640, y, t, .22, 16); S = Sea44(t, 'dawn', 740, px=640); w = math.sin(t * 12); S.draw(c, {4: [lambda: him44(c, 400, S.y(5, 400) - hop, 165, t, 2, None, 'calm' if u < .5 else 'laugh', (.8, -.2) if u < .5 else (0, 0), tie=(1, 1), talk=.7)], 5: [lambda: rings44(c, 400, S.y(5, 400) + 40, 280, t, 'FFF0C8', .6)]})
def s_nobody(c, t, u, d):
    """That is how big it is."""
    SUNNY[0] = 1.0; k = ease(ramp(u, 0, d * .92)); z = math.exp(lerp(math.log(3.6), math.log(.30), k)); q = ((0, 'E8906E'), (.5, 'A8689A'), (1, '3C4A94')); c.rectangle(0, 0, W, H); lgrad(c, 0, 0, W, H, q); c.fill()
    R = random.Random(9)
    for L__, n, s in ((1, 160, 1.0), (4, 150, 4.0)):
        if .2 < z * s < 6:
            a = ramp(z * s, .2, .5) * (1 - ramp(z * s, 4.0, 6.0))
            for i in range(n): x, y, w = R.uniform(-1, 1) * 560 * 2.6 * s, R.uniform(-1, 1) * 960 * 2.0 * s, R.uniform(40, 120) * s; X, Y = 540 + x * z, 960 + y * z; (line(c, [(X + w * z * j / 5, Y + 7 * s * z * math.sin(j * 1.1 + t * 1.5 + i) - 5 * s * z * j) for j in range(6)], max(1.5, 5 * s * z), rgb('FFD9A8'), .40 * a) if -100 < X < 1200 and -100 < Y < 2000 else None)
    soft(c, 540 + 150 * z, 960 + 60 * z, 190 * z, 60 * z, (.1, .06, .2), .35, .35); top44(c, 540, 960, 120 * z, t, True, 0, 1.0, .2, 1.0, clamp(z)); g = ((u * 260) - 160, 1260 - 170 * u); (c.save(), c.translate(g[0] + 160, g[1] - 160), c.rotate(-.5), path(c, ('M', -52, -12 * math.sin(t * 6)), ('C', -30, -26, -12, -14, 0, 0), ('C', 12, -14, 30, -26, 52, -12 * math.sin(t * 6)), ('C', 30, -8, 14, 4, 0, 16), ('C', -14, 4, -30, -8, -52, -12 * math.sin(t * 6)), 'Z'), fs44(c, 'FFFFFF', 6), c.restore()) if k > .6 else None
def s_wakes(c, t, u, d):
    """The note, the clock, the bed."""
    a = on(wake, 4); look = (0, 0) if u < a else (.9, .1) if u < a + .42 else (.2, -1)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 440, 940, rot=.010 * math.sin(t * 1.6)): bunk44(c, t, 0 if u < a - .05 else 1, 'day', '6:05', look, out_back(ramp(u, a - .05, a + .16), 1.8)); (soundword(c, '!', 330, 800, 150, SUN_L, u - a - .5, 1.2, 0, -10))
def s_handle(c, t, u, d):
    """One look at it is enough."""
    q = on(wake, 10) - .05; k = ease(ramp(u, .05, .45))
    with cam(c, lerp(1.0, 1.16, ease(u / d)), 470, 960):
        c.rectangle(-300, -300, W + 600, H + 700); lgrad(c, 0, 0, 0, 1100, ((0, '58AAEC'), (1, 'DDF4FB'))); c.fill(); S = Sea44(t, 'day', 700, amp=.7); S.draw(c, hi=4); c.rectangle(-300, 1180, W + 600, 900); fs44(c, 'C9A67E', 12); [line(c, [(-300 + 190 * i, 1186), (-420 + 230 * i, 1900)], 6, INK, .35) for i in range(9)]
        c.save(); c.rectangle(-300, -300, W + 600, 1400); c.clip(); bibs44(c, 660, 596, 116, 'FFC83A', 'C7413B'); c.restore(); face26(c, 660, 590, 122, FR44, mood='shock' if u > q else 'calm', look=(-.9, .9)); cooler44(c, 660, 1190, 620, 344, t, 0, stub=math.sin(t * 20) * math.exp(-max(0, u - q) * 4) if u > q else 0); hx, hy = lerp(120, 244, k), lerp(1130, 972, k); hand44(c, hx - 60, hy + 40, 170, 1.15, lit=1)
        lines_(c, 270, 960, u - q, 60, 120, 9)
def s_look(c, t, u, d):
    """Straight on, six and a half knots. So half past three is here."""
    q = on(wake, 15) - .05
    with cam(c, lerp(1.0, 1.16, ease(u / d)), 560, 940): chart44(c, t, ease(ramp(u, 0, .55)), ease(ramp(u, q, q + .40)), 0, (716 + 330 * (1 - ease(ramp(u, .3, .65))), 1212 + 420 * (1 - ease(ramp(u, .3, .65))), -.50))
# ---------------- one head ----------------
def s_area(c, t, u, d):
    """As big as the smallest state."""
    with cam(c, lerp(1.0, 1.05, u / d), 540, 900):
        topsea44(c, t); k = ease(ramp(u, .15, .55)); [line(c, [(110, 470 + 86 * i), (970, 470 + 86 * i)], 5, (1, 1, 1), .30 * k) for i in range(9)]; [line(c, [(110 + 143 * i, 470), (110 + 143 * i, 1158)], 5, (1, 1, 1), .30 * k) for i in range(7)]; rhode44(c, 540, 815, 700, k)
        for i, (r_, sp, kind) in enumerate(((0, .9, 'b'), (2, -.7, 'b'), (4, 1.0, 'p'), (6, -.9, 'b'), (7, .8, 'b'))):
            x = 110 + ((u * sp * 330 + 260 * i) % 860); y = 513 + 86 * r_; f = 1 if sp > 0 else -1
            if kind == 'b': [line(c, [(x - f * (24 + 15 * j), y - 5 - 5 * j), (x - f * (34 + 15 * j), y - 8 - 6 * j)], 4, (1, 1, 1), .8) or line(c, [(x - f * (24 + 15 * j), y + 5 + 5 * j), (x - f * (34 + 15 * j), y + 8 + 6 * j)], 4, (1, 1, 1), .8) for j in range(3)]; path(c, ('M', x - f * 26, y - 11), ('L', x + f * 8, y - 11), ('C', x + f * 22, y - 9, x + f * 30, y - 3, x + f * 34, y), ('C', x + f * 30, y + 3, x + f * 22, y + 9, x + f * 8, y + 11), ('L', x - f * 26, y + 11), 'Z'); fs44(c, 'F4F1EA', 5); rr(c, x - 9, y - 7, 18, 14, 3); fs44(c, 'FF7A2E', 4)
            else: c.save(); c.translate(x, y); c.scale(f, 1); line(c, [(-44, 0), (40, 0)], 24, INK); line(c, [(-44, 0), (40, 0)], 12, rgb('FF7A2E')); line(c, [(6, -46), (6, 46)], 20, INK); line(c, [(6, -46), (6, 46)], 9, PAPER); line(c, [(-40, -18), (-40, 18)], 14, INK); c.restore()
    pill(c, 'THE SIZE OF RHODE ISLAND', 540, 1190, 48, out_back(ramp(u, on(area, 1), on(area, 1) + .22), 1.6), INK, SUN_L)
DECOY44 = ((214, 640), (884, 1560), (350, 1120), (610, 520), (930, 720))
def finder(c, t, wave=0.0):
    SUNNY[0] = 1.0; find44(c, t, wave); [(rings44(c, x, y, 40, t + i, 'FFFFFF', .4, 2), c.new_path(), c.arc(x, y, 17, 0, 7), fs44(c, 'FF7A2E', 5), c.new_path(), c.arc(x, y - 2, 6, 0, 7), fs44(c, 'F2F5FF', 3)) for i, (x, y) in enumerate(DECOY44)]
def s_head(c, t, u, d):
    """He is in this picture."""
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 540, 960): finder(c, t)
    pill(c, 'CAN YOU SEE HIM?', 540, 470, 60, out_back(ramp(u, .42, .64), 1.6), INK, SUN_L)
def watcher44(c, x, y, s, seed, look=1, t=0.0):
    """Somebody on deck with binoculars, looking the wrong way."""
    folk26(c, x, y, s, seed, shirt='C7413B' if seed == FR44 else '3E7A8E', pants='FFC83A', facing=look, hands=((.17 * look, -.10), (.20 * look, -.08)), look=(look, 0)); hx, hy = x + look * s * .085, y - s * .855; [(rr(c, hx + look * s * .02 * i - s * .012, hy - s * .035 + s * .035 * i, s * .085, s * .040, s * .012), fs44(c, '2C3154', s * .014)) for i in (0, 1)]
def s_pass(c, t, u, d):
    """BACK SOON. Three people on board, and all of them look over there."""
    SUNNY[0] = 1.0; v = u / d; x = lerp(330, 640, v); w = math.sin(t * 12)
    def ppl(q): q.scale(1 / 800, 1 / 800); [watcher44(q, X, -.085 * 800, 150, s, 1, t) for X, s in ((-330, MATE44), (-150, FR44), (190, 34))]
    with cam(c, lerp(1.0, 1.05, v), 540, 860):
        daysea(c, t, lambda S: {1: [lambda: side44(c, x, S.y(2, x) + 6, 800, t, roll=.02 * math.sin(t * 1.6), crew=ppl)], 2: [lambda: wake44(c, x - 360, S.y(2, x) + 16, -260, S.y(2, x) + 60, 14, 60, t, .9, 24)], 4: [lambda: himback43(c, 330, S.y(5, 330) - 236, 124, t, .06 * w, False), lambda: [rb44(c, 330 + m * (236 + 24 * w), S.y(5, 330) - 250 - 34 * w * m, 170, m * (.35 + .25 * w), 1, m, 1, t) for m in (-1, 1)], lambda: [armup39(c, (330 + m * 112, S.y(5, 330) + 10), (330 + m * 236, S.y(5, 330) - 90), (330 + m * (224 + 24 * w), S.y(5, 330) - 304 - 34 * w * m), 74) for m in (-1, 1)]]}, hz=560)
def cloud44(c, x, y, w, h, tail=None, k=1.0):
    """A thought."""
    P_ = [(-.42, -.10, .30), (-.24, -.34, .30), (.06, -.42, .32), (.34, -.28, .30), (.46, .02, .28), (.30, .30, .30), (.0, .40, .30), (-.30, .28, .30)]
    for e, col in ((13, INK), (0, PAPER)): [(c.new_path(), oval(c, x + a * w, y + b * h, (r * w * .62 + e) * k, (r * h * .62 + e) * k), fillc(c, col)) for a, b, r in P_]; oval(c, x, y, (w * .44 + e) * k, (h * .42 + e) * k); fillc(c, col); [(oval(c, a, b, (r + e * .8) * k, (r * .8 + e * .8) * k), fillc(c, col)) for a, b, r in (tail or ())]
def s_think(c, t, u, d):
    """One would think of many things."""
    SUNNY[0] = 1.0; k = out_back(ramp(u, .30, .55), 1.4)
    with cam(c, lerp(1.0, 1.08, ease(u / d)), 540, 960):
        daysea(c, t, lambda S: {4: [lambda: [buoy44(c, 540 + m * 420, S.y(5, 540 + m * 420) - 20, 70, t, 1, m > 0) for m in (-1, 1)], lambda: him44(c, 540, S.y(5, 540), 150, t, 2, None, 'calm' if u < .5 else 'happy', (.4, -1), tie=(1, 1))]}, hz=840)
        if k > .02: cloud44(c, 600, 600, 640, 330, ((520, 800, 26), (500, 850, 16)), k); (text(c, '. . .', 600, 620, 110 * k, INK) if u < 9 else None)
def s_burger(c, t, u, d):
    """The cooler that threw him in. There is something in it."""
    q = on(burg, 15) - .06; k = out_back(ramp(u, q, q + .24), 1.6); o = ease(ramp(u, q - .16, q + .10)); c.rectangle(0, 0, W, H); lgrad(c, 0, 0, 0, H, ((0, 'FFE9A6'), (1, 'FFB45A'))); c.fill(); rays(c, 540, 920, t, .55, 18, (1, 1, .9))
    with cam(c, lerp(1.0, 1.10, ease(u / d)), 540, 940):
        glow(c, 540, 860, 620, (1, 1, .92), .9)
        for i, (x, y, s) in enumerate(((330, 800, 190), (750, 800, 190), (540, 720, 270))): b = out_back(ramp(u, q + .05 * i, q + .26 + .05 * i), 1.7); (burger44(c, x, lerp(1050, y - 14 * math.sin(t * 3 + i), b), s, t, b) if b > .02 else None)
        c.save(); c.rectangle(-300, 905, W + 600, 900); c.clip(); cooler44(c, 540, 1215, 560, 320, t, 0, open_=.01, lid='F4F7FF'); c.restore(); c.save(); c.translate(262, 905); c.rotate(-.04 - 2.05 * o); rr(c, -10, -66, 590, 66, 20); fs44(c, 'F4F7FF', 17); c.restore(); rr(c, 252, 890, 576, 34, 12); fs44(c, 'F4F7FF', 14)
# ---------------- three in the afternoon ----------------
def s_heli(c, t, u, d):
    """The last round for today."""
    SUNNY[0] = 1.0; v = u / d
    with cam(c, lerp(1.0, 1.06, ease(v)), 540, 900): daysea(c, t, hz=1000); heli44(c, lerp(500, 640, ease(v)), 760 + 12 * math.sin(t * 2.2), 780, t, 1, .07 + .02 * math.sin(t * 1.5), door=lambda q: (q.save(), q.scale(1 / 780, 1 / 780), face26(q, 8, -26, 38, 24, hat=lambda c_, x, y, r, lit=1.0: None, look=(-.4, .9)), q.restore()))
def s_fuel(c, t, u, d):
    """E is not for enough."""
    q = on(heli, 6) - .05; c.rectangle(0, 0, W, H); lgrad(c, 0, 0, 0, H, ((0, '454C74'), (1, '1E2242'))); c.fill(); [(c.new_path(), c.arc(x, y, r, 0, 7), fs44(c, '10142E', 12), line(c, [(x, y), (x + r * .7 * math.cos(a + .1 * math.sin(t * 2)), y + r * .7 * math.sin(a + .1 * math.sin(t * 2)))], 9, PAPER)) for x, y, r, a in ((120, 560, 130, -2), (960, 540, 130, -1), (100, 1060, 120, .5), (985, 1080, 120, 2.4))]
    with cam(c, lerp(1.0, 1.10, ease(u / d)), 540, 830, dx=2 * math.sin(t * 70)): fuel44(c, 540, 830, 330, .10 - .03 * u / d + .006 * math.sin(t * 22), t); on_ = int(t * 5) % 2; (glow(c, 540, 1118, 150, rgb('FF4A3C'), .8) if on_ else None); rr(c, 440, 1082, 200, 72, 14); fs44(c, 'FF5A4A' if on_ else '6A2A34', 9); text(c, 'LOW', 540, 1138, 56, PAPER)
def s_spot(c, t, u, d):
    """Somebody looks once more."""
    SUNNY[0] = 1.0; w = ramp(u, on(heli, 9), on(heli, 9) + .3); z = lerp(1.0, 1.9, ease(ramp(u, on(heli, 9), d)))
    with view(c, z, lerp(540, HIM44[0], ease((z - 1) / .9)), lerp(960, HIM44[1], ease((z - 1) / .9)), 540, 960 - 60 * (z - 1)): finder(c, t, w)
    c.save(); c.rectangle(-10, -10, W + 20, H + 20); rr(c, 40, 376, 1000, 1700, 60); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); fillc(c, 'E8662A'); c.restore(); rr(c, 40, 376, 1000, 1700, 60); c.set_source_rgb(*INK); c.set_line_width(18); c.stroke()
    x = 230 + 4 * math.sin(t * 60); y = 1640; path(c, ('M', x - 330, 2100), ('C', x - 320, 1880, x - 160, 1800, x, 1790), ('C', x + 160, 1800, x + 320, 1880, x + 330, 2100), 'Z'); fs44(c, 'FF7A2E', 14); c.new_path(); c.arc(x, y, 158, 0, 7); fs44(c, 'F4F7FF', 15); line(c, [(x, y - 150), (x, y + 60)], 26, rgb('FF7A2E')); [(c.new_path(), c.arc(x + m * 150, y + 30, 46, 0, 7), fs44(c, '2C3154', 12)) for m in (-1, 1)]; rr(c, x - 110, y + 100, 220, 60, 26); fs44(c, '2C3154', 12)
def s_boots(c, t, u, d):
    """Two boots and a head."""
    SUNNY[0] = 1.0; w = math.sin(t * 13); hop = 22 * abs(math.sin(t * 6.5))
    with cam(c, lerp(1.0, 1.10, ease(u / d)), 540, 900):
        daysea(c, t, lambda S: {3: [lambda: [buoy44(c, 540 + m * 330, S.y(4, 540 + m * 330) - 26, 84, t, 1, m > 0) for m in (-1, 1)]], 4: [lambda: [rings44(c, 540, S.y(4, 540) + 10, 420, t * 2.2 + i * .1, 'FFFFFF', .5, 4) for i in (0,)], lambda: him44(c, 540, S.y(5, 540) - hop - 30, 158, t, 0, 1.86, 'laugh', (0, -.6), hands=((-1.62, -.62 + .30 * w), (1.62, -.62 - .30 * w)), talk=.8), lambda: [rb44(c, 540 + m * 262, S.y(5, 540) - hop - 30 - 158 * 2.42 - m * 48 * w - 10, 232, m * (.30 + .22 * w), 1, m, 1, t) for m in (-1, 1)]], 5: [lambda: rings44(c, 540, S.y(5, 540) + 40, 300, t, 'FFFFFF', .6)]}, hz=640)
        [line(c, [(540 + 760 * math.cos(a), 300 + 60 * math.sin(a)), (540 + 760 * math.cos(a + .6), 300 + 60 * math.sin(a + .6))], 10, (1, 1, 1), .30) for a in [t * 9 + i * 1.57 for i in range(4)]]
def s_swim(c, t, u, d):
    """Nine hours, and then he is polite about it."""
    SUNNY[0] = 1.0; k = out_back(ramp(u, .02, .30), 1.5)
    with cam(c, lerp(1.0, 1.08, ease(u / d)), 460, 900):
        S = daysea(c, t, lambda S: {4: [lambda: rings44(c, 540, S.y(5, 540) - 60, 700, t * 2.4, 'FFFFFF', .55, 5), lambda: him44(c, 790, S.y(5, 790) - 40, 116, t, 2, None, 'calm', (-1, 0), tie=(1, 1)), lambda: swimmer44(c, 290, S.y(5, 290) + 300 - 560 * k, 142, t, say_(swim, t), (1, .1), tilt=.05 * math.sin(t * 9) * (say_(swim, t) > 0))]}, hz=580)
        splash44(c, 300, 1210, u, .8, 'FFFFFF', 7, 14, .7); [line(c, [(560 + 640 * math.cos(a), 500 + 90 * math.sin(a)), (560 + 640 * math.cos(a + .5), 500 + 90 * math.sin(a + .5))], 8, (1, 1, 1), .35) for a in [t * 9 + i * 1.57 for i in range(4)]]
def s_twelve(c, t, u, d):
    """He has counted."""
    SUNNY[0] = 1.0; q = on(end, 3); s = t > end.at(3) - .04
    with cam(c, lerp(1.0, 1.16, ease(u / d)), 540, 880): daysea(c, t, lambda S: {4: [lambda: swimmer44(c, 1010, S.y(5, 1010) - 230, 120, t, 0, (-1, .1)), lambda: him44(c, 480, S.y(5, 480) - 10, 190, t, 2, None, 'calm' if t < end.t1 - .1 else 'smug', (.7, 0), tie=(1, 1), talk=say_(end, t) if s else 0, blink=blinks_(u, (.35,)))]}, hz=600)
def blinks_(u, T): return 1.0 if any(0 <= u - q < .10 for q in T) else 0.0
def s_cabin(c, t, u, d):
    """Everybody gets a seat. Then he holds on to something."""
    SUNNY[0] = 1.0; q = d - .40; sh = 2.2 * math.sin(t * 74)
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 540, 900, dy=sh):
        c.rectangle(-300, -300, W + 600, H + 700); lgrad(c, 0, 0, 0, 1700, ((0, '707AA0'), (1, '3A4166'))); c.fill(); rr(c, 90, 560, 380, 420, 50); c.save(); c.clip(); sky44(c, t, 'day', 760); S = Sea44(t, 'day', 760, amp=.4, sp=2.2); S.draw(c, hi=4); c.restore(); rr(c, 90, 560, 380, 420, 50); c.set_source_rgb(*INK); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgb(*rgb('F4F7FF')); c.set_line_width(10); c.stroke(); [line(c, [(x, -300), (x, 1800)], 9, INK, .25) for x in (20, 520, 1060)]
        rr(c, -60, 1090, 1200, 260, 40); fs44(c, 'E8662A', 13); line(c, [(530, 1100), (530, 1340)], 9, INK, .5)
        rb44(c, 190, 1120, 235, 0, 1, 1, 1, t); rb44(c, 385, 1124, 235, 0, 1, 1, 1, t + 1); c.rectangle(60, 985, 470, 44); fs44(c, '2C3154', 9); rr(c, 262, 968, 92, 78, 12); fs44(c, 'C8D2E8', 9)
        crk = u > q; hx, hy = 962, 668 + (5 if crk else 0); line(c, [(850, 566), (1080, 566)], 34, INK); line(c, [(850, 566), (1080, 566)], 18, rgb('C8D2E8')); line(c, [(905, 580), (905, 660), (1020, 660), (1020, 580)], 40, INK); line(c, [(905, 580), (905, 660), (1020, 660), (1020, 580)], 22, rgb('F4F7FF')); (line(c, [(888, 612), (904, 622), (898, 634), (922, 642)], 8, INK) if crk else None)
        bust(c, 740, 860, 150, t, pack=False, mood='happy' if u < .55 else 'smug' if not crk else 'shock', look=(-.6, 0) if not crk else (1, -1), hands=(None, ((hx - 740) / 150, (hy - 860) / 150)), bends=(-1, -1)); path(c, ('M', 500, 2100), ('C', 510, 1300, 590, 1040, 690, 1050), ('C', 740, 1120, 760, 1120, 800, 1050), ('C', 850, 1050, 880, 1090, 890, 1160), ('L', 1010, 2100), ('L', 500, 2100), 'Z'); fs44(c, '9AA6C8', 14); [line(c, [(566 - 8 * i, 1250 + 90 * i), (916 + 14 * i, 1250 + 90 * i)], 8, rgb('7C88B0')) for i in range(7)]
        soundword(c, 'crk', 772, 590, 80, SUN_L, u - q, .9, -14, -8, -.1)
SHOTS = [(0, s_snap), (hook.at(5) - .10, s_fall), (hook.at(11) - .10, s_map), (boat.t0 - .10, s_leave), (boat.at(5) - .08, s_auto), (boat.at(8) - .08, s_sleep), (boat.at(11) - .10, s_vest), (title.t0 - .20, s_title),
         (kick.t0 - .10, s_every), (kick.at(6) - .08, s_drag), (kick.at(11) - .10, s_toes), (air.t0 - .10, s_turn), (air.at(6) - .08, s_trap), (air.at(10) - .06, s_arm), (air.at(15) - .06, s_two),
         (job.t0 - .10, s_job), (job.at(6) - .08, s_live), (job.at(10) - .10, s_said), (shark.t0 - .10, s_fins), (shark.at(2) - .08, s_sharks), (shark.at(7) - .10, s_shleave),
         (light.t0 - .10, s_walks), (light.at(6) - .10, s_water), (light.at(9) - .08, s_lace), (light.at(15) - .06, s_before), (sun.t0 - .12, s_sun), (sun.at(6) - .10, s_nobody),
         (wake.t0 - .10, s_wakes), (wake.at(6) - .10, s_handle), (wake.at(13) - .08, s_look), (area.t0 - .10, s_area), (area.at(6) - .08, s_head), (burg.t0 - .08, s_pass), (burg.at(7) - .08, s_think), (burg.at(13) - .06, s_burger),
         (heli.t0 - .12, s_heli), (heli.at(3) - .08, s_fuel), (heli.at(7) - .10, s_spot), (heli.at(12) - .10, s_boots), (swim.t0 - .14, s_swim), (end.t0 - .10, s_twelve), (end.t1 - .02, s_cabin)]
START.update({f.__name__: a for a, f in SHOTS}); STARTS = [a for a, _ in SHOTS] + [TOTAL]; [ch.__setitem__('t1', q) for ch in CH for q in STARTS if ch['words'][-1][2] - .02 < q < ch['t1']]
NOCLOCK = {'s_title', 's_said'}; DAY0 = sun.at(6) - .10
def draw(c, t):
    c.set_source_rgb(*rgb('0E1A4C')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; nm = f.__name__; _now[0] = nm; u = t - STARTS[i]; SUNNY[0] = 0.0
    c.save(); f(c, t, u, STARTS[i + 1] - STARTS[i]); c.restore(); SUNNY[0] = 0.0
    if nm not in NOCLOCK:
        if t < DAY0: night_clock(c, CLOCK(t), M0, M1, pulse=.5 + .5 * math.sin(t * 5) if nm == 's_sun' else 0)
        else: hm, ap = fmt(CLOCK(t)); hours44(c, hm, ap, hours(t) + (.0 if t < end.at(9) else 1), pop=math.exp(-max(0, t - end.at(9)) * 4) if t > end.at(9) else 0)
    night_tag(c, NIGHT); tag44(c, t, TAGS); draw_caption(c, CH, t, CAP_Y); (follow_button(c, t - TOTAL + 1.0) if t > TOTAL - 1.0 else None)
if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2)); m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet': P_ = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P_ * 10:P_ * 10 + 10], f'out/ep44_s{P_}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'words': [print(k, [(i, w[0]) for i, w in enumerate(L[k].words)]) for k, _, _ in PLAN]
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
