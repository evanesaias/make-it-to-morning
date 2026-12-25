"""Episode 20: the leash. A leash hangs out of an alligator's mouth, and he is sure that there is a dog on the other end. He stays all night, fifteen feet away, and at 2 AM he pulls. It pulls back.
At sunrise the pet walks out of the bushes (a pig, called Kevin), and the last inch of the leash turns out to be the clip: the end that goes on the pet. So the end inside is the one that somebody holds.
It is in the picture from the first second: the clip lies in the grass, and next to the water there is one flip-flop. Two tugs for "is he a good boy" was the truth. Kevin is hidden in seven shots of the night.
The leash is the clock of this story: he plants a flag wherever its end was."""
import sys
from assets_gator import *
from assets_kayak import think
from assets_cave import soundword
from assets_moose import from_behind

PLAN = [('hook', .06, .24), ('call', .05, .20), ('why', .05, .26), ('title', .05, .40), ('phone', .05, .28), ('dist', .05, .34), ('zig', .05, .30), ('less', .05, .46), ('tug', .05, .40), ('talk', .05, .26), ('good', .05, .50), ('sun', .05, .36), ('clip', .05, .40), ('end', .05, 1.30), ('kev', .05, .98)]
L, TOTAL = timeline('ep20', PLAN); SAY['owner'] = rgb('FF9AD5')
CH = caption_chunks(L)
hook, call, why, title, phone_, dist, zig, less, tug, talk, good, sun, clip, end, kev = [L[k] for k, _, _ in PLAN]
for ch in CH:
    if ch['key'] == 'dist' and ch['words'][-1][0].startswith('HISSES'): ch['t1'] = dist.words[9][2] + .06      # make room for the real one
    if ch['key'] == 'hook' and ch['t0'] > hook.at(9) - .10: ch['col'] = EMBER
CH = [ch for ch in CH if ch['key'] != 'title']
join_caption(CH, 'tug', 2, start=1)
CH[-1]['t1'] = TOTAL
HISS = dist.words[9][2] + .02
SLURP = less.words[6][2] + .06
PULL = tug.at(15) + .10
YANK = tug.words[15][2] + .47
TUG1, TUG2 = good.words[4][2] + .16, good.words[4][2] + .60
DARK = end.t1 + .16                       # two eyes open
M0, M1 = 1300, 1868      # 9:40 PM; 7:08 AM, sunrise in Fort Lauderdale, Florida, on Jan 2
CLOCK = clock([(0, 1300), (call.t1, 1301), (why.t0, 1303), (title.t1, 1309), (phone_.t0, 1312), (dist.t0, 1330), (zig.t1, 1352), (less.t0 - .05, 1430), (less.t0 + .3, 1440), (less.t1, 1446), (tug.t0 - .05, 1500), (tug.t0 + .3, 1560), (talk.t0, 1564), (talk.t1, 1580), (good.t1, 1660), (sun.t0 - .06, 1700), (sun.t0 + .24, 1868), (TOTAL, 1874)])
def sm(t, sp, ph=0.0): return math.sin(t * sp + ph)
def hop(u, h=60, sp=9.0): return h * abs(math.sin(u * sp))
def hang(p, L_, sw=0.0, ground=None, way=-1, up=26):
    """The points of the leash from the lip p: it hangs down and, if there is enough of it, lies on the ground towards `way`."""
    if ground is None or p[1] + L_ < ground: return [(p[0], p[1] - up), (p[0] + sw * .4, p[1] + L_ * .35), (p[0] + sw * .8, p[1] + L_ * .7), (p[0] + sw * 1.4, p[1] + L_)]
    r = L_ - (ground - p[1]); P = [(p[0], p[1] - up), (p[0] + sw * .5, lerp(p[1], ground, .45)), (p[0] + sw * .4 + way * 8, ground - 44), (p[0] + way * 50, ground - 6)]
    if r > 60: P += [(p[0] + way * lerp(50, r, .5), ground + 12), (p[0] + way * r, ground - 2)]
    return P
def lsh(L_, w=34, sw=0.0, ground=None, way=-1, clip=True, lit=1.0, cs=None, gleam=0.0):
    """A leash for the heads in assets_gator: leash=lsh(...)."""
    def f(c, p):
        P = hang(p, L_, sw, ground, way); strap20(c, P, w, lit)
        if clip: Q = smooth20(P); a = math.atan2(Q[-1][1] - Q[-3][1], Q[-1][0] - Q[-3][0]); clip20(c, *P[-1], cs or w * 2.6, a - math.pi / 2, lit, gleam)
    return f
def xray20(c, x, y, r, fn, t=0.0, col='7FE8FF', k=1.0):
    """What he thinks is in there: a round window with a dashed edge. fn(c) draws around 0, 0."""
    if k < .03: return
    with Cam(c, k, x, y):
        c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); fillc(c, mix(rgb('16224E'), rgb(col), .10), .94); c.save(); c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.clip(); c.translate(x, y); fn(c); c.restore(); c.save(); c.set_dash([r * .16, r * .10], t * 30); c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgb(*rgb(col)); c.set_line_width(r * .05); c.stroke(); c.restore()
def heart20(c, x, y, s, a=1.0, col='FF5FA2'): path(c, ('M', x, y + s * .8), ('C', x - s * 1.5, y - s * .2, x - s * .8, y - s * 1.1, x, y - s * .35), ('C', x + s * .8, y - s * 1.1, x + s * 1.5, y - s * .2, x, y + s * .8), 'Z'); c.set_source_rgba(*rgb(col), a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(s * .2); c.stroke()
def dust20(c, x, y, u, s=1.0, n=8, col='BFD8C8', way=0): [puff(c, x + (i - n / 2 + .5) * 34 * s * out_cubic(u / .5) + way * 120 * out_cubic(u / .5) * (i / n), y - 26 * (i % 3) * out_cubic(u / .4), (12 + 34 * clamp(u / .5)) * s, rgb(col), .55 * (1 - clamp(u / .6))) for i in range(n)] if 0 < u < .6 else None

# ---------------- 9:40 PM ----------------
def s_mouth(c, t, u, d):
    """Everything at once: the mouth, the leash, him. And the clip, down in the grass."""
    j = 34 * math.exp(-u * 6) * math.cos(u * 24); sw = 16 * sm(t, 3.1)
    with Cam(c, 1.02 + .05 * ease(u / d), 430, 860):
        bg20(c, 'night', t, dy=-130); bust(c, 216, 556 - j, 176, t, hands=(None, None), mood='shock', look=(.55, 1.05), tilt=.07)
        def lead(c, p): strap20(c, [(p[0], p[1] - 40), (p[0] + sw, p[1] + 130), (p[0] - 30 + sw * .6, p[1] + 290), (p[0] - 170, p[1] + 420), (p[0] - 262, p[1] + 520), (p[0] - 200, p[1] + 610), (p[0] - 20, p[1] + 628)], 42, .95); clip20(c, p[0] - 20, p[1] + 628, 108, -1.62, .95, .55 * max(0, sm(t, 2.6, -1.1)))
        soft(c, 330, 1462, 330, 40, (0, 0, .04), .35); ghead20(c, 858, 806, 332, t, look=(-1, -.10), lid=.36 + .06 * sm(t, 2), lit=.95, tilt=.012 * sm(t, 1.9), leash=lead)
    vignette(c, .40)
def s_nopull(c, t, u, d):
    """His hand has its own ideas."""
    a = hook.at(9) - START['s_nopull']; k = ease(ramp(u, 0, a + .16)) - .55 * ease(ramp(u, a + .45, d)); see = ease(ramp(u, a - .12, a + .06)); hx, hy = lerp(-60, 206, k), lerp(1330, 1010, k) + 8 * sm(t, 40) * (u > a + .1)
    with Cam(c, 1.0 + .08 * ease(u / d), 420, 760, 0, shake(u, a + .02, 12, 8, 50)):
        bg20(c, 'night', t, dx=-60, dy=0); ghead20(c, 968, 690, 420, t, look=(lerp(-.2, -1.15, see), lerp(-.1, .75, see)), lid=lerp(.52, .20, see), slit=lerp(.42, .06, see), lit=.95, leash=lsh(1500, 56, 18 * sm(t, 3.1), clip=False, lit=.95)); sleeve(c, (-190, 1500), (hx, hy), 200, 1)
    vignette(c, .48)
def s_canal(c, t, u, d):
    """Where we are, and how much of it there is. One flip-flop, and somebody in the bush."""
    X = lerp(-20, 400, ease(ramp(u, .55, d)))
    with Cam(c, 1.02, 540, 1000):
        c.translate(-X, 0); c.set_source_surface(canal20('night', 3000), -210, -190); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint(); bush20(c, 330, 994, 205, t, .80, 2, eyes=1.0, blink=1 if (u * 1.1) % 1 > .90 else 0, look=(.6, .3)); gator20(c, 800, 1150, 1060, t, .92, -1, 1.9, look=(-.8 + 1.4 * ease(ramp(u, 1.0, 1.4)), 0), lid=.45, leash=lsh(330, 22, 5 * sm(t, 3), 1168, clip=True, lit=.92)); hero(c, 112, 1236, 400, mood='shock', look=(1.1, .35), hands=((-.16, .06), (.15, .04)), lean=-.12 - .03 * sm(t, 3)); flop20(c, 700, 1206, 108, .22, .95)
    vignette(c, .40)
def s_sure(c, t, u, d):
    """Who else would be on a leash."""
    k = out_back(ramp(u, .10, .42), 1.5); w = ramp(t, call.at(14) - .1, call.at(15)); z = 1 + .06 * math.sin(w * math.pi)
    with Cam(c, 1.0 + .05 * ease(u / d), 540, 800):
        bg20(c, 'night', t, dx=-330); ghead20(c, 1180, 1090, 262, t, look=(-1, -.8), lid=.40, lit=.92, leash=lsh(420, 32, 9 * sm(t, 3), 1240, clip=False, lit=.92)); bust(c, 270, 960, 172, t, hands=((-1.0, 3.2), (.30, 1.18)), bends=(1, 1), mood='sad', look=(.9, -.9), tilt=-.05)
        def dream(): strap20(c, [(690, 654), (600, 694), (548, 738), (520, 790)], 17); pup20(c, 700, 716, 300, t); [heart20(c, 530 + 330 * i, 520 + 14 * sm(t, 3, i), 22) for i in (0, 1)]
        think(c, 690, 566, 330 * z, 212 * z, (372, 772), k); c.save(); c.translate(372, 772); c.scale(max(.02, k), max(.02, k)); c.translate(-372, -772); (dream() if k > .1 else None); c.restore()
    vignette(c, .38)

# ---------------- open, dusk to dawn ----------------
def s_open(c, t, u, d):
    """Business hours."""
    on1 = 0 if t < why.at(2) - .05 else (1 if t > why.at(2) + .16 or int(t * 26) % 2 else .2); on2 = 0 if t < why.at(7) - .06 else (1 if t > why.at(7) + .14 or int(t * 28) % 2 else .2); k = ease(ramp(u, .2, d * .7))
    with Cam(c, 1.0 + .06 * ease(u / d), 540, 760):
        bg20(c, 'dusk', t, 'night', k, dy=70); neonsign20(c, 540, 536, on1, on2, t, 450); [soft(c, 540 + d_, 1010, 200, 22, rgb(q), .30 * o) for d_, q, o in ((-120, 'FF4FA0', on1), (150, '4AF0E8', on2))]
        for i, (x, y, s, w) in enumerate(((820, 1068, 50, 1), (214, 1046, 44, 2), (560, 1110, 62, 4), (930, 1176, 72, 5), (300, 1172, 80, 7), (650, 1206, 92, 9))): q = t - why.at(w) + .08; geyes20(c, x, y, s, t + i, 1 if 1.3 < (q + i * .3) % 1.9 < 1.4 else 0, 1.0, -.6, out_back(q / .22, 1.6) if q > 0 else 0)
    vignette(c, .38)
def s_menu(c, t, u, d):
    """Number four."""
    q = [out_back(ramp(t, why.at(w) - .10 + a, why.at(w) + .10 + a), 1.8) for w, a in ((10, 0), (11, .04), (12, .10), (14, 0))]; m = ease(ramp(t, why.at(14) + .10, why.at(15) + .06)); lk = ease(ramp(t, why.at(16), why.at(17))); sl = ramp(t, why.at(17), why.at(17) + .3)
    with Cam(c, 1.0 + .05 * ease(u / d), 540, 760):
        bg20(c, 'night', t, dy=60); gface20(c, 540, 548 + 10 * sm(t, 2), 250, t, look=(0, lerp(1.0, -.15, lk)), lid=lerp(.50, .16, lk), slit=lerp(.2, .6, lk), lit=.95, neck=True); menu20(c, 540, 918, 622, t, m, .95, q); claws20(c, 224, 880, 112, 1, .95); claws20(c, 856, 880, 112, -1, .95)
    vignette(c, .36)
def s_title(c, t, u, d):
    with Cam(c, 1.10 - .06 * ease(u / d), 540, 1000): bg20(c, 'night', t, dy=-10); wash(c, (.03, .02, .12), .30); geyes20(c, 560, 1148, 210, t, 1 if .82 < u < .92 else 0, 1, -.5 + ease(u / d)); strap20(c, [(560, 1136), (552, 1176), (520, 1214), (430, 1240), (330, 1236)], 26, .9); [soft(c, 420, 1250, 220, 16, rgb('FF6FB0'), .2)]
    title_words(c, u, 660); vignette(c, .50)

# ---------------- the hotline ----------------
def s_call(c, t, u, d):
    """The number is real. So is the pig behind the sign."""
    q = t - phone_.at(5); z = 1 + .05 * math.sin(math.pi * ramp(q, 0, .4)); tk = .8 * abs(sm(t, 14)) if u > .5 and t < phone_.at(5) else 0
    with Cam(c, 1.0 + .05 * ease(u / d), 560, 800):
        bg20(c, 'night', t, dx=-120); bush20(c, 930, 1180, 250, t, .82, 7, eyes=1.0, look=(-.6, -.3), blink=1 if 1.9 < u < 2.0 else 0)
        with Cam(c, z, 690, 560): sign20(c, 690, 560, 660, .97, .015)
        bust(c, 236, 905, 172, t, hands=((-1.0, 3.2), (1.02, .55)), bends=(1, 1), mood='scared' if q < 0 else 'happy', look=(.9, -.7), talk=tk); c.save(); c.translate(236 + 1.06 * 172, 905 + .22 * 172); c.rotate(.12); rrect_(c, -27, -76, 54, 152, 14, rgb('2B2F5C'), 10); c.restore(); c.new_path(); c.arc(236 + 1.12 * 172, 905 + .50 * 172, 42, 0, 2 * math.pi); fill_stroke(c, EMBER, 13)
    vignette(c, .36)
def s_eta(c, t, u, d):
    """Like the cable guy."""
    k = out_back(ramp(t, phone_.at(11), phone_.at(11) + .18), 1.6); x = lerp(-150, 60, ease(ramp(u, .1, d)))
    def scr(c):
        c.rectangle(-276, -526, 552, 1052); lgrad(c, 0, -526, 0, 526, ((0, 'E8F2FF', 1), (1, 'BFD6F2', 1))); c.fill(); c.rectangle(-276, -526, 552, 150); fillc(c, '3BA078'); text(c, 'GATOR HOTLINE', 0, -430, 62, PAPER); text(c, 'YOUR TRAPPER', 0, -290, 58, INK); text(c, 'IS ON THE WAY', 0, -226, 58, INK); line(c, [(-220, 60), (220, 60)], 26, INK); line(c, [(-220, 60), (220, 60)], 14, rgb('FFFFFF')); line(c, [(-220, 60), (x - 20, 60)], 14, rgb('3BA078'))
        b = 4 * abs(sm(t, 16)); c.save(); c.translate(x, 34 - b); [(c.new_path(), c.arc(w, 6 + b, 27, 0, 2 * math.pi), fill_stroke(c, rgb('2A2C52'), 9), c.new_path(), c.arc(w, 6 + b, 9, 0, 2 * math.pi), fillc(c, 'C9D0EE')) for w in (-62, 62)]; path(c, ('M', -112, -10), ('L', -112, -62), ('L', 4, -62), ('L', 20, -118), ('L', 84, -118), ('L', 108, -62), ('L', 118, -56), ('L', 118, -10), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('FF8A3D'), 11); poly(c, [(28, -64), (38, -104), (76, -104), (94, -64)]); fill_stroke(c, rgb('BFE6FF'), 8); rrect_(c, -106, -132, 98, 72, 8, rgb('DCE3F7'), 9); [line(c, [(-88 + 21 * i, -126), (-88 + 21 * i, -66)], 7, INK) for i in range(4)]; c.restore()
        if k > .03:
            with Cam(c, k, 0, 280): rrect_(c, -238, 160, 476, 250, 40, rgb('FFFFFF'), 12); text(c, 'ARRIVES BETWEEN', 0, 228, 46, rgb('5A628E')); text(c, '8 AM - 5 PM', 0, 340, 82, rgb('D8353B'))
    with Cam(c, 1.0 + .05 * ease(u / d), 540, 780): bg20(c, 'night', t, dx=-60); wash(c, (.03, .02, .10), .35); phone(c, 540, 790, .92, -.03 + .01 * sm(t, 2), scr); [(c.save(), c.translate(x_, 1210), c.rotate(-s_ * .2), rrect_(c, -62, -60, 124, 150, 58, EMBER, 20), rrect_(c, -84, 80, 168, 70, 34, PAPER, 18), rrect_(c, -92, 140, 184, 700, 50, TEAL, 20), c.restore()) for s_, x_ in ((-1, 246), (1, 834))]
    vignette(c, .36)
def s_stay(c, t, u, d):
    """He has his jacket on. He has gone four steps. Then he thinks of what is in there."""
    k = ease(ramp(t, phone_.at(18) - .1, phone_.at(18) + .22)); q = out_back(ramp(t, phone_.at(20) - .06, phone_.at(20) + .22), 1.5); wk = (1 - k) * u * 13
    def belly(c): xray20(c, 0, 0, .118, lambda c: (c.scale(1, 1), pup20(c, 0, .098, .180, t, 1.0)), t * .02, k=q)
    with Cam(c, 1.0 + .10 * ease(u / d), 520, 960):
        bg20(c, 'night', t, dx=-300); gator20(c, 560, 1168, 1180, t, .92, -1, 1.9, look=(-.4, 0), lid=.5, inside=belly, leash=lsh(300, 25, 7 * sm(t, 3) + 10 * sm(t, 21) * (q > .5), 1186, clip=False, lit=.92)); hero(c, 878, 1262, 430, mood='calm' if k < .5 else 'sad', look=(lerp(1, -1.2, k), lerp(0, -.1, k)), facing=1 if k < .5 else -1, feet=((-.08 - .12 * math.sin(wk), -.05 * max(0, math.cos(wk))), (.08 + .12 * math.sin(wk), -.05 * max(0, -math.cos(wk)))), hands=((-.15, .17), (.15, .17)))
    vignette(c, .38)

# ---------------- fifteen feet ----------------
def s_fifteen(c, t, u, d):
    """From nose to chair."""
    k = ease(ramp(t, dist.at(3) - .04, dist.at(4) + .10)); th = t - dist.at(5) - .02; x = lerp(470, 158, k); b = 26 * abs(math.sin(k * 9)) * (k < 1)
    with Cam(c, 1.0 + .04 * ease(u / d), 460, 960, 0, shake(t, dist.at(5) + .02, 12, 8, 50)):
        bg20(c, 'night', t, dx=-160); bush20(c, 466, 1002, 190, t, .78, 11, eyes=1.0, look=(-.8, .4), flowers=False); gator20(c, 930, 1160, 800, t, .92, -1, 1.4, look=(-1, 0), lid=.46, leash=lsh(230, 21, 6 * sm(t, 3), 1168, clip=False, lit=.92)); tape20(c, 566, 322, 1216, k, .95); inchair20(c, x, 1216 - b, 390, t, .95, mood='calm' if th < 0 else 'smug', look=(1.1, .1)); dust20(c, x, 1206, th, .9)
    vignette(c, .38)
def s_hiss(c, t, u, d):
    """That is a no."""
    q = t - HISS; m = out_back(q / .16, 1.3) if q > 0 else -.0; m = m * (1 - .15 * ramp(q, .45, .62)); wig = 9 * sm(t, 60) * (q > 0)
    with Cam(c, 1.0 + .10 * ease(max(0, q) / .5), 540, 760, wig * .6, wig):
        bg20(c, 'night', t, dx=-240); gface20(c, 540, 660 - 40 * clamp(m), 318, t, look=(0, .1), lid=lerp(.45, .02, clamp(m)), slit=lerp(.36, .04, clamp(m)), mouth=max(0, m), lit=.96, tongue=1, leash=(lambda c, p: strap20(c, [(540, 760 + 40 * m), (556, 960), (540, 1130), (520, 1300), (500, 1500)], 36, .95)) if m > .1 else lsh(900, 36, 6 * sm(t, 3), clip=False, lit=.95))
        if q > 0: [line(c, [(540 + math.cos(a_) * 430, 900 + math.sin(a_) * 480), (540 + math.cos(a_) * (520 + 90 * clamp(q / .3)), 900 + math.sin(a_) * (570 + 110 * clamp(q / .3)))], 13, PAPER, .8 * (1 - clamp(q / .5))) for a_ in [i * .5236 + .2 for i in range(12)]]; soundword(c, 'HISSSSS', 540, 1240, 170, rgb('C8FF7A'), q, .9, 0, -20, -.05, .3)
    vignette(c, .42)
def s_scoot(c, t, u, d):
    """Too close was the other thing."""
    k = out_cubic(clamp((u - .05) / .55)); x = lerp(470, 150, k)
    with Cam(c, 1.0 + .05 * ease(u / d), 460, 960):
        bg20(c, 'night', t, dx=-160); gator20(c, 960, 1160, 800, t, .92, -1, 1.4, look=(-1, 0), lid=.30, mouth=.5 * (1 - ramp(u, .1, .5)), leash=lsh(230, 21, 6 * sm(t, 3), 1168, clip=False, lit=.92)); [line(c, [(x + 170 + 60 * i, 1216 - 390 * (.2 + .22 * i)), (x + 330 + 90 * i, 1216 - 390 * (.2 + .22 * i))], 12, PAPER, .75 * (1 - clamp(u / .6))) for i in range(4)]; tape20(c, 596, x + 168, 1216, 1.0, .95, 'MORE'); inchair20(c, x, 1216 - 20 * abs(math.sin(k * 14)), 390, t, .95, mood='shock', look=(1, 0), hands=((-1.25, 2.1), (1.25, 2.1))); dust20(c, x + 80, 1210, u - .04, 1.3, 9, way=1)
    vignette(c, .38)

# ---------------- do not zigzag ----------------
def topbg20(c, t, y0=0.0):
    c.set_source_rgb(*rgb('17505A')); c.paint(); R = random.Random(5); c.rectangle(-200, -200, 330, 2400); lgrad(c, -200, 0, 130, 0, ((0, '0E2A54', 1), (1, '1C5078', 1))); c.fill(); line(c, [(134, -200), (134, 2200)], 12, rgb('3F9A8E')); c.rectangle(300, -200, 520, 2400); fillc(c, '7C7CBE'); [line(c, [(300, y), (820, y)], 7, rgb('5A5CA0')) for y in [((i * 260 + y0) % 2600) - 300 for i in range(10)]]; [line(c, [(x, -200), (x, 2200)], 9, rgb('9A9AD6')) for x in (300, 820)]
    for i in range(60): x = R.uniform(150, 1100); y = (R.uniform(0, 2400) + y0) % 2400 - 200; (line(c, [(x - 9, y - 16), (x, y), (x + 8, y - 18)], 5, rgb('3F9A8E'), .8) if not 280 < x < 840 else None)
def zz(v): return 560 + 190 * (2 * abs(2 * ((v * 2.4 + .25) % 1) - 1) - 1), lerp(1180, 520, v)
def s_zig(c, t, u, d):
    """Left, right, lunch."""
    k = clamp(u / (zig.at(7) - START['s_zig'])) ; my = t - zig.at(9)
    with Cam(c, 1.0 + .05 * ease(u / d), 560, 860, 0, shake(t, zig.at(9), 12, 8, 50)):
        topbg20(c, t, u * 240); P = [zz(k * i / 60) for i in range(61)]; c.save(); c.set_dash([2, 34]); line(c, P, 17, rgb('FFE08A')); c.restore(); x, y = zz(k); x2, _ = zz(min(1, k + .02)); gy = y + lerp(620, 318, k); gtop20(c, lerp(560, x, .25 * k), gy, 560, .05 * sm(t, 6), t * 1.4, .95); himtop20(c, x, y, 150, .7 * (1 if x2 > x else -1), t, 1.0)
        cross_(c, 560, 800, 190, my)
        if my > 0: a = out_back(ramp(my, 0, .16), 1.8); c.save(); c.translate(560, 486); c.rotate(-.06); c.scale(max(.02, a), max(.02, a)); rrect_(c, -190, -78, 380, 156, 26, PAPER, 15); text(c, 'MYTH', 0, 46, 128, rgb('D8353B')); c.restore()
    vignette(c, .40)
def s_straight(c, t, u, d):
    """It gives up first."""
    k = ease(ramp(u, 0, .75)); hy = lerp(860, 372, clamp(u / .62) ** 1.2); gy = lerp(1420, 1060, out_cubic(clamp(u / .5))); done = u > .46
    with Cam(c, 1.0 + .05 * ease(u / d), 560, 860):
        topbg20(c, t, u * 300 * (1 - .8 * ramp(u, .4, .7))); y1 = lerp(1100, 330, k); line(c, [(560, 1100), (560, y1 + 60)], 74, INK); poly(c, [(560, y1 - 60), (560 - 118, y1 + 96), (560 + 118, y1 + 96)]); fill_stroke(c, SUN, 22); line(c, [(560, 1100), (560, y1 + 66)], 46, SUN); himtop20(c, 560, hy, 168, 0, t, 1.0, 1.3); [line(c, [(560 + dx, hy + 130), (560 + dx, hy + 250)], 11, PAPER, .8) for dx in (-62, 0, 62)]; gtop20(c, 560, gy, 560, 0, t * (.3 if done else 1.4), .95, .4 if done else 1)
        if done: [puff(c, 560 + 60 * math.sin(i * 2 + t), gy - 330 - 70 * v, 16 + 24 * v, (.9, .95, 1), .6 * (1 - v)) for i in range(4) for v in [(t * 1.3 + i / 4) % 1]]; tick_(c, 850, 700, 88, u - .55)
    vignette(c, .40)

# ---------------- there is less of it ----------------
FL20 = ((26, '9:40'), (188, '10:30'), (374, '12:00'))
def s_short(c, t, u, d):
    """He has marked where it was."""
    a = less.at(5) - START['s_short']; k = ease(ramp(u, a - .1, a + .45)); f3 = out_back(ramp(u, a + .42, a + .60), 1.9); r = lerp(420, 270, k)
    with Cam(c, 1.0 + .06 * ease(u / d), 420, 960):
        bg20(c, 'night', t, 'late', .5, dx=-60); bush20(c, 190, 1006, 210, t, .74, 3, eyes=1.0, blink=1 if .7 < u < .82 else 0, look=(1, .3)); ghead20(c, 1010, 900, 306, t, look=(-.9, .6), lid=.56, lit=.90, leash=lsh(r + 220, 34, 6 * sm(t, 3) + 5 * sm(t, 34) * (0 < k < 1), 1190, clip=True, lit=.90, cs=74, gleam=.5 * max(0, sm(t, 4)))); [flag20(c, x, 1204 + 5 * i, 146, w, t, .95, k=1 if i < 2 else f3, ph=i) for i, (x, w) in enumerate(FL20)]
    vignette(c, .42)
def s_slurp(c, t, u, d):
    """Mind the sauce."""
    q = t - SLURP; k = ease(ramp(q, .02, .40)); sp = t - less.at(7) + .04; b = out_back(ramp(sp, 0, .20), 1.7); wig = 34 * math.sin(t * 46) * (0 < q < .46)
    with Cam(c, 1.0 + .05 * ease(u / d), 540, 780, 0, 5 * sm(t, 50) * (0 < q < .46)):
        bg20(c, 'late', t, dx=-260); wash(c, (.2, .02, .10), .10 * b); L_ = lerp(470, 250, k); P = lambda p: [(p[0], p[1] - 30), (p[0] + wig, p[1] + L_ * .3), (p[0] - wig * .8, p[1] + L_ * .65), (p[0] + wig * 1.3, p[1] + L_)]
        def lead(c, p):
            if b > .03: c.save(); c.translate(p[0], p[1] + 150); c.scale(b, b); [(c.save(), path(c, ('M', -300, -40), ('L', 300, -40), ('L', 250, 250), ('L', 0, 370), ('L', -250, 250), 'Z'), c.set_line_join(cairo.LINE_JOIN_ROUND), fill_stroke(c, PAPER, 22), path(c, ('M', -290, -30), ('L', 290, -30), ('L', 243, 244), ('L', 0, 356), ('L', -243, 244), 'Z'), c.clip(), [(c.rectangle(-320 + 80 * i, -60 + 80 * j, 80, 80), fillc(c, 'E8475F', .5 if (i + j) % 2 else 0), ) for i in range(8) for j in range(6)], [c.rectangle(0, 0, 0, 0)], c.restore())]; c.restore()
            strap20(c, P(p), 40, .95); clip20(c, p[0] + wig * 1.3, p[1] + L_, 92, -wig * .004, .95) if b < .03 else None
        gface20(c, 540, 640, 322, t, look=(0, .7), lid=.44 if k <= 0 or k >= 1 else .9, blink=1 if 0 < k < 1 else 0, lit=.95, puff_=1.0 * (0 < k < 1), leash=lead)
        if b > .03: [candle20(c, 540 + s_ * 430, 1130, 230 * b, t + s_) for s_ in (-1, 1)]
        if 0 < q: soundword(c, 'SLURP!', 800, 1010, 132, rgb('FF8FA3'), q, .75, 0, -20, .10, .25)
    vignette(c, .40)
def candle20(c, x, y, s, t):
    glow(c, x, y - s * 1.05, s * 1.3, rgb('FFB45A'), .5); rrect_(c, x - s * .13, y - s * .80, s * .26, s * .80, s * .05, PAPER, s * .055); path(c, ('M', x, y - s * 1.24 - 5 * sm(t, 19)), ('C', x + s * .16, y - s * 1.02, x + s * .10, y - s * .86, x, y - s * .85), ('C', x - s * .10, y - s * .86, x - s * .16, y - s * 1.02, x, y - s * 1.24 - 5 * sm(t, 19)), 'Z'); fill_stroke(c, rgb('FFC23D'), s * .05); rrect_(c, x - s * .26, y - s * .08, s * .52, s * .13, s * .05, rgb('C98A3C'), s * .05)

# ---------------- 2 AM ----------------
def s_tempt(c, t, u, d):
    """The rod is not even his."""
    k = ease(ramp(u, .55, 1.05)); lk = -1 if u < .42 else (.2 if u < .7 else 1.0)
    with Cam(c, 1.0 + .06 * ease(u / d), 480, 900):
        bg20(c, 'late', t, dx=-160); bush20(c, 84, 1030, 230, t, .72, 5, eyes=1.0, look=(1, .1)); x, hy, r = 400, 1210 - .98 * 600, .235 * 600; inchair20(c, 400, 1210, 600, t, .92, mood='smug', look=(lk, -.1 if u < .7 else .25), hands=((-1.35, 2.1), (lerp(1.35, 1.95, k), lerp(2.1, 1.55, k))), blink=1 if .30 < u < .38 else 0); tx, ty = rod20(c, x + 1.98 * r - 10, hy + 1.60 * r, 640, lerp(.35, -.95, k), 0, .95, .5 * (u > .9), t, 1); stake20(c, 860, 1240, 330, 0, .95)
    vignette(c, .44)
def s_flip(c, t, u, d):
    """Problem solved."""
    a = tug.at(8) - START['s_flip']; k = ease(ramp(u, a, a + .34)); h = ease(ramp(u, a - .42, a - .06)) * (1 - ease(ramp(u, a + .42, a + .72))); hx, hy = lerp(-60, 452, h), lerp(1500, 700, h)
    with Cam(c, 1.0 + .06 * ease(u / d), 600, 760):
        bg20(c, 'late', t, dx=-240, dy=40); stake20(c, 620, 1420, 720, k, .97, ('DO NOT', 'PULL IT')); sleeve(c, (-160, 1600), (hx + 60 * math.sin(k * math.pi), hy), 185, 1, mt(TEAL, .95), mt(EMBER, .95))
        if k > .9: [star20(c, 620 + math.cos(a_) * 430, 630 + math.sin(a_) * 330, 26 * (1 - clamp((u - a - .34) / .5))) for a_ in (.5, 2.3, 3.9, 5.6)]
    vignette(c, .44)
def star20(c, x, y, r):
    if r > 1: [(c.save(), c.translate(x, y), c.rotate(a), poly(c, [(0, -r * .2), (r, 0), (0, r * .2)]), fillc(c, (1, 1, .85)), c.restore()) for a in (0, 1.571, 3.142, 4.712)]
def scene20(c, t, tod='late', bend=0.0, lift=0.0, x=186, y=1212, s=430, mood='smug', look=(1.1, .1), bell=0.0, dx=-160, jerk=0.0, lid=.62, L_=250, hands=None, ang=-.80, gx=1128, lit=.92, fly=0.0, eyes=(-.9, .2), blink=0.0, **k):
    """Both of them from the side, with the rod and the line between them."""
    bg20(c, tod, t, dx=dx); bush20(c, 560, 996, 180, t, .72, 7, eyes=1.0, look=(.4, .3) if bend < .3 else (0, 0), blink=0); r = .235 * s; hy = y - .98 * s; hxy = (x + 1.75 * r + jerk, hy + 1.70 * r - fly * .4); store = {}
    def lead(c, p): P = hang(p, L_, 6 * sm(t, 3) - 30 * lift, 1190 if lift < .2 else None); P[-1] = (P[-1][0] - 60 * lift, P[-1][1] - 120 * lift); strap20(c, P, 30, lit); store['e'] = P[-1]
    ghead20(c, gx, 918, 236, t, look=eyes, lid=lid, lit=lit, leash=lead, blink=blink); tip = rod20(c, hxy[0], hxy[1], 560, ang, bend, lit, bell, t, 1); e = store['e']; m = ((tip[0] + e[0]) / 2, (tip[1] + e[1]) / 2 + 60 * (1 - max(lift, bend))); line(c, smooth20([tip, m, e]), 6, (.94, .97, 1), .9); inchair20(c, x + jerk * .5, y - fly, s, t, lit, mood=mood, look=look, hands=hands or ((1.35, 2.0), (1.85 + jerk / r, 1.62)), bends=(-1, -1), **k)
def s_tiny(c, t, u, d):
    """Tink."""
    q = ease(ramp(t, PULL, PULL + .16)); 
    with Cam(c, 1.0 + .06 * ease(u / d), 560, 900): scene20(c, t, bend=.16 * q, lift=.34 * q, bell=.8 * (0 < t - PULL < .35), mood='smug', look=(1.1, .1))
    vignette(c, .44)
def s_yank(c, t, u, d):
    """Silence. And then not."""
    q = t - YANK; k = 0 if q < 0 else out_cubic(q / .14); st = 1 if q > 0 else 0; sh = shake(t, YANK, 34, 5, 52); z = lerp(1.06, 1.16, ease(clamp(u / .47))) if q < 0 else lerp(1.12, 1.0, out_cubic(q / .2)); tr = 10 * sm(t, 58) * st
    with Cam(c, z, 300 if q < 0 else 560, 760 if q < 0 else 900, sh, tr * .5):
        scene20(c, t, bend=lerp(.10, 1.0, k) + .06 * sm(t, 50) * st, lift=lerp(.22, 1.0, k), bell=1.0 * st, mood='calm' if q < 0 else 'shock', look=(1.1, .2) if q < 0 else (1.2, -.2), jerk=150 * k + tr, fly=46 * k * (1 - .4 * ramp(q, .2, .6)), lid=lerp(.62, .10, k), ang=lerp(-.80, -.50, k), eyes=(-.9, .2) if q < 0 else (-1, .1), hands=None)
        if q > 0: [line(c, [(560 + math.cos(a) * 330, 860 + math.sin(a) * 420), (560 + math.cos(a) * (440 + 160 * clamp(q / .2)), 860 + math.sin(a) * (540 + 180 * clamp(q / .2)))], 14, PAPER, .9 * (1 - clamp(q / .34))) for a in [i * .5236 for i in range(12)]]; soundword(c, 'ZZZZZT!', 420, 470, 140, SUN_L, q, .95, 60, -10, -.08, .25); dust20(c, 330, 1206, q, 1.4, 10, way=1)
    vignette(c, .44)

# ---------------- one for yes, two for no ----------------
def s_alive(c, t, u, d):
    """He is so happy."""
    j = hop(u, 90, 7.5)
    with Cam(c, 1.0 + .05 * ease(u / d), 540, 860):
        bg20(c, 'late', t, dx=-60); gfront20(c, 770, 1200, 218, t, look=(.2, .8), lid=.20, lit=.92, brow=1.0, leash=lsh(120, 30, 14 * sm(t, 17), clip=False, lit=.92)); bust(c, 300, 760 - j, 176, t, hands=((-1.75, -.35 + .2 * sm(t, 15)), (1.75, -.35 + .2 * sm(t, 15, 1))), bends=(-1, 1), mood='laugh', talk=.8, look=(.6, 0)); [heart20(c, 180 + 150 * i, 420 - 60 * ((u * .9 + i * .3) % 1), 24 + 6 * (i % 2), 1 - ((u * .9 + i * .3) % 1)) for i in range(4)]
    vignette(c, .40)
def s_name(c, t, u, d):
    """The dog has a name now. The dog also has a portrait."""
    k = out_back(ramp(u, 0, .22), 1.4); n = t - talk.at(8)
    with Cam(c, 1.0 + .08 * ease(u / d), 540, 780): bg20(c, 'late', t, dx=-200); wash(c, (.02, .02, .08), .25); drawing20(c, 540, lerp(1500, 740, k), 700, -.05 + .015 * sm(t, 4), t); [(c.save(), c.translate(x_, lerp(1900, 1060, k)), c.rotate(-s_ * .25), rrect_(c, -58, -70, 116, 160, 56, EMBER, 19), rrect_(c, -80, 80, 160, 66, 32, PAPER, 17), rrect_(c, -88, 136, 176, 800, 50, TEAL, 19), c.restore()) for s_, x_ in ((-1, 226), (1, 854))]
    vignette(c, .40)
def s_cup(c, t, u, d):
    """Hello? Hello?"""
    b = (u * 2.3) % 1
    with Cam(c, 1.0 + .06 * ease(u / d), 540, 860):
        bg20(c, 'late', t, dx=-120); bush20(c, 640, 1000, 190, t, .72, 3, eyes=1.0, look=(-.8, -.1), blink=1 if .5 < u < .6 else 0); store = {}
        def lead(c, p): strap20(c, [(p[0], p[1] - 26), (p[0] - 26, p[1] + 60), (p[0] - 90, p[1] + 96)], 28, .92); store['e'] = (p[0] - 90, p[1] + 96)
        ghead20(c, 1140, 960, 250, t, look=(-.3, -1.0), lid=.60, lit=.92, leash=lead); e = store['e']; cx, cy = 470, 850; line(c, [(cx, cy), e], 7, (.95, .98, 1), .95); r = 168; bust(c, 236, 800, r, t, hands=((-1.0, 3.2), (1.12, .52)), bends=(1, 1), mood='happy', talk=.9 * abs(sm(t, 15)), look=(1, .1)); cup20(c, cx, cy, 128, .06); c.new_path(); c.arc(cx - 66, cy + 66, 42, 0, 2 * math.pi); fill_stroke(c, EMBER, 13)
        [text(c, 'BLAH', 400 + 215 * i + 24 * b, 520 - 52 * i - 30 * b + 70 * (i % 2), 92 - 6 * i, PAPER, stroke=12) if u * 5.5 > i else None for i in range(3)]
    vignette(c, .40)
def s_code(c, t, u, d):
    """A language."""
    a, b = t - talk.at(13), t - talk.at(16); r1 = 0 < a < .34; r2 = (0 < b < .22) or (.30 < b < .54); sw = .55 * math.sin(t * 44) * (r1 or r2)
    with Cam(c, 1.0 + .04 * ease(u / d), 540, 780):
        bg20(c, 'late', t, dx=-300, dy=-120); wash(c, (.02, .02, .10), .30); line(c, smooth20([(-60, 560), (300, 430), (700, 360), (1140, 372)]), 44, INK); line(c, smooth20([(-60, 560), (300, 430), (700, 360), (1140, 372)]), 27, PAPER); [line(c, [(x, y - 17), (x, y + 17)], 22, rgb('E8475F')) for x, y in ((300, 430), (820, 354))]; bell20(c, 560, 390, 300, sw)
        if r1 or r2: [line(c, [(560 + k * 230, 520 + 50 * j), (560 + k * 300, 500 + 66 * j)], 16, SUN_L) for k in (-1, 1) for j in range(3)]
        for i, (x, on, n, w, col) in enumerate(((300, a, 1, 'YES', '39C46D'), (780, b, 2, 'NO', 'E8475F'))):
            k = out_back(ramp(on, -.10, .12), 1.8)
            if k > .03:
                with Cam(c, k, x, 1010): rrect_(c, x - 205, 830, 410, 330, 44, PAPER, 17); [bell20(c, x + (j - (n - 1) / 2) * 118, 850, 104, 0) for j in range(n)]; text(c, w, x, 1122, 132, rgb(col))
    vignette(c, .42)
def s_good(c, t, u, d):
    """The most important question."""
    a, b = t - TUG1, t - TUG2; r = (0 < a < .24) or (0 < b < .24); md = 'sad' if a < 0 else 'laugh' if b < 0 else 'shock'; md = 'calm' if t < good.at(3) else md
    with Cam(c, 1.0 + .07 * ease(u / d), 540, 800, 0, 9 * math.sin(t * 60) * r):
        bg20(c, 'late', t, dx=-180); wash(c, (.02, .02, .10), .18); P = smooth20([(-60, 540), (260, 404), (640, 340), (1140, 352 + 70 * r)]); line(c, P, 34, INK); line(c, P, 20, PAPER); bell20(c, 800, 356, 170, .6 * math.sin(t * 46) * r)
        y = 850 - (26 * math.sin(min(math.pi, a * 12)) if 0 < a < .27 else 0); bust(c, 430, y, 205, t, hands=((-.42, 1.30), (.42, 1.30)), bends=(1, -1), mood=md if md != 'laugh' else 'laugh', talk=.7 if md == 'laugh' else 0, look=(.95, -1.0) if b < 0 else (.4, 0), spark=1.2 if md == 'sad' else None)
        for i, q in enumerate((a, b)):
            k = out_back(ramp(q, 0, .16), 2.0)
            if k > .03: text_pop(c, str(i + 1), 846 + 116 * i, 650, 190, k, rgb('8DF59A') if i == 0 else rgb('FF5A6A'))
    vignette(c, .42)
def text_pop(c, s, x, y, size, k, col): c.save(); c.translate(x, y); c.scale(k, k); c.rotate(-.05); text(c, s, 0, size * .34, size, col, stroke=size * .11); c.restore()
def s_two(c, t, u, d):
    """Oh."""
    with Cam(c, 1.06 + .08 * ease(u / d), 540, 800): bg20(c, 'late', t, dx=-240); bust(c, 540, 800, 250, t, hands=((-1.0, 3.2), (.62, .62)), bends=(1, 1), mood='sad', look=(.15, .3), tilt=.05); [oval(c, 540 + k * 118, 900 + 60 * ((u * 1.2) % 1), 15, 21) or fill_stroke(c, rgb('9FE4FF'), 6) for k in (-1,)]
    vignette(c, .46)
def s_hard(c, t, u, d):
    """Look who else has heard that."""
    a = good.at(8) - START['s_hard']; lk = ease(ramp(u, a - .05, a + .16)); pat = .10 * abs(sm(t, 8))
    with Cam(c, 1.0 + .07 * ease(u / d), 560, 900): bg20(c, 'late', t, dx=-60); gfront20(c, 752, 1196, 232, t, look=(lerp(-.9, 0, lk), lerp(0, .05, lk)), lid=lerp(.40, .58, lk), lit=.93, leash=lsh(108, 32, 5 * sm(t, 3), clip=False, lit=.93)); bust(c, 262, 806, 168, t, hands=((-.42, 2.0), (.30, 1.95 + pat)), bends=(1, -1), mood='sad', look=(.8, .4), blink=1 if u > a + .3 else 0, tilt=.06)
    vignette(c, .42)

# ---------------- 7:08 AM ----------------
FLD = ((392, '10'), (478, '12'), (564, '2'), (640, '4'), (716, '6'))
def s_sunup(c, t, u, d):
    """Nobody has moved. There is not much left of it."""
    aw = u > 1.15; k = ease(ramp(u, 0, d))
    with Cam(c, 1.08 - .06 * k, 540, 900):
        bg20(c, 'dawn', t, dx=-230); glow(c, 740, 520, 460, rgb('FFE9A8'), .30 + .25 * k); ghead20(c, 1136, 950, 250, t, look=(-1, 0), lid=.7, blink=1, lit=1.0, leash=lsh(60, 30, 4 * sm(t, 3), clip=False)); [flag20(c, x, 1202 + 5 * (i % 2), 104, w, t, 1.0, ph=i) for i, (x, w) in enumerate(FLD)]; inchair20(c, 180, 1214, 440, t, 1.0, mood='tired' if not aw else 'calm', blink=0 if aw else 1, tilt=.22 * (1 - ramp(u, 1.1, 1.25)), look=(.9, -.3), hands=((-1.2, 2.3), (1.2, 2.3)))
        if not aw: [text(c, 'z', 300 + 44 * j, 700 - 60 * j - 10 * sm(t, 2, j), 74 + 16 * j, PAPER, stroke=10) for j in range(3) if (u * 4) % 4 > j]
    vignette(c, .24)
def s_bush(c, t, u, d):
    """There he is."""
    q = t - sun.at(11) + .04; ru = 1.0 if q < 0 else max(0, 1 - q * 3); k = out_back(ramp(q, 0, .24), 1.2); x = lerp(820, 664, k); y = 1196 - 170 * math.sin(math.pi * clamp(q / .24)) * (q > 0)
    with Cam(c, 1.0 + .07 * ease(u / d), 560, 900, 0, shake(t, sun.at(11) + .2, 10, 9, 50)):
        bg20(c, 'dawn', t, dx=-420)
        if q > 0 and k < .5: kevinwalk20(c, x, y, 430, t * 12, t, -1, name=' ')
        bush20(c, 850, 1204, 540, t, 1.0, 2, ru, eyes=1.0 if q < 0 else 0)
        if q > 0 and k >= .5: kevinwalk20(c, x, y, 430, t * 12 if q < .6 else 0, t, -1, name=' ', look=(-.9, .1), ears=.4 + .4 * abs(sm(t, 9)))
        if q > 0: [(c.save(), c.translate(640 + math.cos(a) * 420 * out_cubic(q / .6), 960 + math.sin(a) * 330 * out_cubic(q / .6) + 260 * q * q), c.rotate(a + q * 6), oval(c, 0, 0, 34, 18), fill_stroke(c, rgb(('4DB884', '6FCF8E', 'FF5FA2')[i % 3]), 7), c.restore()) for i, a in enumerate([.5 * i + .2 for i in range(12)]) if q < .8]
        head_top = 1290 - 90 * ease(ramp(q, 0, .12)); from_behind(c, 168, head_top - 180, 130, t, 'him', 1.0, tilt=-.05, hands=((-1.6, -.9 + .15 * sm(t, 16)), (1.6, -.9 + .15 * sm(t, 16, 1))) if q > 0 else None)
    vignette(c, .22)
def s_fine(c, t, u, d):
    """He is also not a dog."""
    pg = t - sun.at(17) + .03; th = out_back(ramp(t, sun.at(15) - .10, sun.at(15) + .10), 1.6) * (pg < 0); m = 1.0 * (0 < pg < .32)
    with Cam(c, 1.0 + .08 * ease(u / d), 560, 900, 0, 6 * sm(t, 50) * (0 < pg < .25)):
        bg20(c, 'dawn', t, dx=-300); kevinsit20(c, 640, 1216, 640, t, 1.0, ' ', mouth=m, look=(-.6, -.1) if pg < 0 else (0, 0), ears=.25 + .5 * (0 < pg < .4), tilt=.05 * sm(t, 3), sw=.08 * sm(t, 5)); bust(c, 178, 846, 160, t, mood='happy' if pg < 0 else 'shock', look=(1, .1), hands=((-1.0, 3.2), (1.5, 1.5)), bends=(1, 1)); [heart20(c, 420 + 130 * i, 470 - 70 * ((u * .8 + i * .37) % 1), 26, 1 - ((u * .8 + i * .37) % 1)) for i in range(3)] if t < sun.at(14) else None
        if th > .03: think(c, 330, 470, 205, 142, (210, 650), th); c.save(); c.translate(210, 650); c.scale(th, th); c.translate(-210, -650); pup20(c, 330, 562, 190, t); c.restore()
        if 0 < pg < .5: [line(c, [(330 + math.cos(a) * 90, 460 + math.sin(a) * 80), (330 + math.cos(a) * (130 + 160 * pg), 460 + math.sin(a) * (120 + 140 * pg))], 14, PAPER, 1 - pg * 2) for a in [i * .628 for i in range(10)]]; soundword(c, 'OINK', 640, 470, 170, rgb('FF7A9A'), pg, .8, 0, -20, .06, .25)
    vignette(c, .22)
def s_tag(c, t, u, d):
    """It says so. And above it there is an empty ring."""
    k = out_back(ramp(t, sun.at(22) - .12, sun.at(22) + .10), 1.7); s = 620
    with Cam(c, 1.0 + .10 * ease(u / d), 540, 760):
        c.set_source_rgb(*rgb(PIGC)); c.paint(); soft(c, 300, 300, 700, 420, (1, 1, 1), .35); path(c, ('M', -40, 330), ('C', 200, 520, 880, 520, 1120, 330)); c.set_source_rgba(*rgb(PIGD), .8); c.set_line_width(26); c.stroke(); [line(c, [(x, y), (x + 14, y + 36)], 7, rgb(PIGD), .55) for x, y in ((120, 200), (300, 120), (820, 180), (960, 90), (560, 200), (90, 1500), (980, 1560), (860, 1700), (240, 1750))]; collar20(c, 540, 560, 1300, s, 1.0, None); c.save(); c.translate(540, 560 + s * .36); c.rotate(.05 * sm(t, 5)); rrect_(c, -s * .50, s * .02, s, s * .50, s * .13, rgb('FFD24A'), s * .055); (text(c, 'KEVIN', -s * .02, s * .375, s * .30 * max(.05, k), INK) if k > .05 else None); [(c.new_path(), c.arc(x, s * .10, 13, 0, 2 * math.pi), fillc(c, INK, .5)) for x in (-s * .42, s * .42)]; c.restore(); sleeve(c, (1300, 1740), (868, 1100), 200, -1)
    vignette(c, .24)

# ---------------- the end that goes on Kevin ----------------
def s_again(c, t, u, d):
    """Still smiling. Then the eyes go."""
    a = clip.at(2) - START['s_again']; k = ease(ramp(u, a, a + .25))
    with Cam(c, 1.0 + .16 * ease(u / d), 440, 820): bg20(c, 'dawn', t, dx=-300); kevinhead20(c, 748, 938, 204, t, look=(lerp(-.6, 1.0, k), .1), ears=.2, tilt=.10); collar20(c, 742, 1160, 300, 130, 1.0, None, ring=False); bust(c, 330, 800, 196, t, mood='happy' if k < .4 else 'calm', look=(lerp(.2, 1.3, k), lerp(0, .15, k)), hands=((-1.0, 3.2), (1.35, 1.72)), bends=(1, 1), tilt=.08)
    vignette(c, .26)
def s_inch(c, t, u, d):
    """That is not what he thought it was."""
    q = clip.at(13) - .05; g = math.sin(math.pi * ramp(t, q - .02, q + .55)) if t > q else 0; z = lerp(1.0, 1.28, ease(ramp(t, clip.at(10), q + .1)))
    with Cam(c, z, 410, 930): bg20(c, 'dawn', t, dx=-60, dy=-40); ghead20(c, 1060, 690, 440, t, look=(-.9, .9), lid=.44, lit=1.0, leash=lsh(92, 60, 5 * sm(t, 3), clip=True, cs=205, gleam=.9 * g))
    if t < q - .05: k = out_back(ramp(t, clip.at(9) - .10, clip.at(9) + .10), 1.7); (pill20(c, '1 INCH', 790, 1130, k) if k > .03 else None)
    vignette(c, .30)
def pill20(c, s, x, y, k, size=88): w = tw(s, size) + 70; c.save(); c.translate(x, y); c.scale(k, k); rrect_(c, -w / 2, -62, w, 124, 34, PAPER, 14); text(c, s, 0, 32, size, INK); c.restore()
PAN0, PAN1 = 'at(15)', 1.05
def s_ends(c, t, u, d):
    """One leash, two ends: a slow look along it, from the pet to the hand."""
    k0 = out_back(ramp(t, clip.at(15) - .05, clip.at(15) + .18), 1.6); go = ease(ramp(t, end.t0 - .02, end.at(5) + .30)); X = lerp(0, 1510, go); dk = ease(ramp(t, end.at(3), end.at(5) + .3))
    c.save(); c.translate(-X, 0)
    with Cam(c, 1.0, 540, 900):
        c.set_source_surface(canal20('dawn', 3000), 0, -190); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint()
        gx = 1760; gator20(c, gx, 1210, 1500, t, 1.0, -1, 2.2, look=(-1, .5), lid=.30, brow=.6); lip = (gx - 405 - 1.44 * 147, 1210 - 177 + .24 * 147); kx, ky = 430, 1210; ring = (kx, ky - 660 * .66 + .29 * 660 * 1.05 + .17 * 660 * .30); B = (gx + 75, 1210 - .185 * 1500)
        kevinsit20(c, kx, ky, 660, t, 1.0, look=(.9, .1), ears=.3)
        if k0 > .03:
            L1 = [(ring[0] + 24, ring[1] + 74), (ring[0] + 190, ring[1] + 170), (lip[0] - 260, lip[1] + 120), (lip[0], lip[1] - 6)]; n = smooth20(L1, 14); m = max(2, int(len(n) * clamp(ramp(t, clip.at(15), clip.at(19) + .1)))); c.push_group(); strap20(c, n[:m], 34, 1, soft_=False); clip20(c, ring[0] + 24, ring[1] + 74, 96, math.pi * .86, 1.0, .5 * (1 - ramp(t, clip.at(15), clip.at(15) + .5))); c.pop_group_to_source(); c.paint_with_alpha(min(1, k0))
        # through the head and down
        r = 262
        if dk > .02: xray20(c, B[0], B[1], r, lambda c: belly20(c, r, t, 0), t, k=dk); Q = smooth20([(lip[0], lip[1] - 6), (lip[0] + 210, lip[1] - 10), (lip[0] + 430, lip[1] - 60), (B[0] - r - 60, B[1] - 20), (B[0] - r + 14, B[1])], 10); c.save(); c.set_dash([30, 22], -t * 60); line(c, Q, 14, rgb('7FE8FF'), dk); c.restore()
        if k0 > .5 and go < .2: soft(c, ring[0], ring[1] + 40, 150, 150, (1, 1, .8), .25 * (1 - go * 5))
    c.restore(); vignette(c, .28)
def belly20(c, r, t, eyes=0.0, blink=0.0, look=(0, 0), wide=1.0):
    """The end with the handle. Drawn around 0, 0."""
    soft(c, 0, r * .2, r * 1.1, r * .9, (.01, .01, .06), .8); strap20(c, [(-r * 1.1, 0), (-r * .75, r * .06), (-r * .42, r * .12)], r * .13, .9); handle20(c, -r * .40, r * .13, r * .50, -1.45, .95); fist20(c, r * .10, r * .23, r * .27, .62, .06)
    if eyes > .02:
        for k in (-1, 1): oval(c, r * .42 + k * r * .17, -r * .30, r * .115 * wide, r * .15 * (1 - blink) * eyes + 1); fillc(c, (1, 1, 1)); (oval(c, r * .42 + k * r * .17 + look[0] * r * .045, -r * .30 + look[1] * r * .05, r * .048, r * .062 * min(1, eyes)), fillc(c, INK)) if blink < .5 and eyes > .4 else None
def s_dark(c, t, u, d):
    """Somebody is awake in there."""
    e = ease(ramp(u, .10, .24)); bl = 1 if .56 < u < .66 or .78 < u < .86 else 0; r = 520
    with Cam(c, 1.0 + .06 * ease(u / d), 540, 860): c.set_source_rgb(*rgb('0C1434')); c.paint(); soft(c, 540, 860, 760, 760, rgb('1C3A6A'), .7); c.save(); c.translate(500, 850); belly20(c, r, t, e, bl, (-.9 if u < .56 else .9, 0)); c.restore()
    vignette(c, .60)
def s_kevin(c, t, u, d):
    """That came from inside."""
    q = t - kev.t0 - .06; k = ease(ramp(q, 0, .12)); w = math.exp(-max(0, q) * 4) * math.sin(q * 34) if q > 0 else 0; gx = 796; sd = ease(ramp(q, .62, .78)); bx, by = gx + 46, 1006
    with Cam(c, 1.0 + .06 * ease(u / d), 620, 1000):
        bg20(c, 'dawn', t, dx=-200); gator20(c, gx, 1166, 860, t, 1.0, -1, 2.3 + .10 * w, look=(lerp(-1, lerp(.9, -1.1, sd), k), lerp(0, lerp(.9, -.3, sd), k)), lid=lerp(.45, .08, k), slit=lerp(.3, .1, k), leash=lsh(26, 21, 0, clip=True, cs=52)); kevinsit20(c, 282, 1252, 290, t, 1.0, look=(lerp(-.4, 1.1, k), -.5 * k), ears=lerp(.1, 1.2, out_back(ramp(q, 0, .16), 2.4)), ring=True); hero(c, 100, 1240, 430, mood='calm' if k < .4 else 'shock', look=(lerp(.4, 1.2, k), -.1), hands=((-.15, .19), (.15, .19)))
        if q > 0: [(c.new_path(), c.arc(bx, by, 120 + 60 * i + 120 * ((q * 1.3) % 1), a - .5, a + .5), c.set_source_rgba(*rgb('FF9AD5'), .75 * (1 - (q * 1.3) % 1)), c.set_line_width(9), c.stroke()) for i in range(2) for a in (-2.4, -.7)]; z = out_back(ramp(q, 0, .16), 1.8); (text_pop(c, 'KEVIN?', bx, by - 10, 104, max(.05, z), SAY['owner']) if z > .05 else None)
    vignette(c, .28)

SHOTS = [(0, s_mouth), (hook.at(9) - .30, s_nopull), (call.t0 - .06, s_canal), (call.at(7) - .06, s_sure), (why.t0 - .06, s_open), (why.at(10) - .06, s_menu), (title.t0 - .06, s_title),
         (phone_.t0 - .06, s_call), (phone_.at(9) - .06, s_eta), (phone_.at(16) - .08, s_stay), (dist.t0 - .06, s_fifteen), (dist.at(6) - .06, s_hiss), (dist.at(10) - .05, s_scoot), (zig.t0 - .06, s_zig), (zig.at(10) - .08, s_straight),
         (less.t0 - .06, s_short), (SLURP - .16, s_slurp), (tug.t0 - .06, s_tempt), (tug.at(5) - .06, s_flip), (tug.at(13) - .08, s_tiny), (tug.words[15][2] + .02, s_yank),
         (talk.t0 - .06, s_alive), (talk.at(4) - .04, s_name), (talk.at(9) - .04, s_cup), (talk.at(12) - .06, s_code), (good.t0 - .06, s_good), (good.at(5) - .06, s_two), (good.at(6) - .06, s_hard),
         (sun.t0 - .06, s_sunup), (sun.at(5) - .06, s_bush), (sun.at(12) - .06, s_fine), (sun.at(18) - .06, s_tag), (clip.t0 - .06, s_again), (clip.at(7) - .06, s_inch), (clip.at(14) - .08, s_ends), (DARK - .02, s_dark), (kev.t0 - .22, s_kevin)]
START = {f.__name__: a for a, f in SHOTS}
STARTS = [a for a, _ in SHOTS] + [TOTAL]
DAY = {'s_sunup', 's_bush', 's_fine', 's_tag', 's_again', 's_inch', 's_ends', 's_dark', 's_kevin'}

def draw(c, t):
    c.set_source_rgb(*rgb('0B0E2A')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; nm = f.__name__; SUNNY[0] = 1.0 if nm in DAY else 0.0
    c.save(); f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i]); c.restore()
    if nm != 's_title': night_clock(c, CLOCK(t), M0, M1, pulse=.5 + .5 * math.sin(t * 5) if nm in DAY else 0)
    draw_caption(c, CH, t, CAP_Y, hide=('kev',))

if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2))
    m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet':
        P = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P * 10:P * 10 + 10], f'out/ep20_s{P}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
