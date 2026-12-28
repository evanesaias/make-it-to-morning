"""Episode 38. A TRUE story: on July 16, 2013, an astronaut's helmet filled with water in the middle of a spacewalk. In space water has no down, so it climbs: ears, eyes, nose. He is sent back alone, the sun sets at 1:09 PM station time (a night up there lasts about half an hour), he sees nothing, nobody hears him, and he follows the little pull of his safety line home. 1.5 liters. Since then NASA's spacesuits have a snorkel. The film says itself that one thing is made up, and that it is not the snorkel: it is the light with the red ribbon at the hatch. Facts: facts_ep38.md
python3 ep38.py sheet 0.. | at out.jpg 1.2 3 | big out.jpg 1.2 | render out.mp4 a b | shots"""
import sys
from assets_space import *
from assets_tide import print29
from follow import night_tag, follow_button

NIGHT = 38
PLAN = [('hook', .10, .22), ('true', .10, .30), ('tell', .10, .30), ('back', .10, .32), ('night', .14, .30), ('title', .32, .42), ('climb', .12, .36), ('deaf', .12, .36), ('valve', .15, .42), ('line', .10, .36), ('light', .15, .42), ('wait', .15, .50), ('off', .15, .50), ('sun', .22, .62), ('snork', .10, .42), ('end', .10, 1.65)]
L, TOTAL = timeline('ep38', PLAN); TOTAL = round(TOTAL * 30) / 30; CH = [ch for ch in caption_chunks(L) if ch['key'] != 'title']
hook, true, tell, back, night, title, climb, deaf, valve, line_, light, wait, off, sun, snork, end = [L[k] for k, _, _ in PLAN]
M0, M1 = 789, 823      # 1:09 PM to 1:43 PM, station time
CLOCK = clock([(0, 761), (true.t0, 761.2), (true.t1, 763), (tell.t0 - .1001, 763.2), (tell.t0 - .10, 766), (tell.at(3), 766.9), (tell.at(3) + .01, 771), (tell.at(8) - .08, 771.9), (tell.at(8) - .07, 777), (back.t0 - .11, 777.5), (back.t0 - .10, 785), (back.t1, 786.9), (night.t0 - .1001, 787), (night.t0 - .10, 789), (night.t1 + .2, 789.9), (climb.t0 - .11, 790), (climb.t1, 791.9), (deaf.t0, 792), (deaf.t1, 793.9), (valve.t0, 794), (valve.t1, 795.9), (line_.t0, 796), (line_.t1, 798.9), (light.t0, 799), (light.t1, 801.9), (wait.t0 - .1001, 802), (wait.t0 - .10, 806), (wait.at(7) - .1, 811), (wait.t1 + .3, 815.5), (off.t0 - .1001, 816), (off.t0 - .10, 818), (off.t1 + .4, 819.9), (sun.t0 - .1001, 820), (sun.t0 - .10, 822.2), (sun.at(2), 823), (TOTAL, 824)])
START = {}; _now = ['']
def on(l, i): return l.at(i) - START[_now[0]]
def lm(t, a, b, k=1.0): return k * math.exp(-(t - a) * b) if t > a else 0
def cam(c, z, x, y, dx=0, dy=0, rot=0): return Cam(c, z, x, y, dx, dy, rot)
def blink_(u, *ts): return 1.0 if any(a < u < a + .11 for a in ts) else 0.0
def sway(t, a=1.0): return a * math.sin(t * 1.3), a * .8 * math.sin(t * .9 + 1), a * .0010 * math.sin(t * 1.1 + 2)      # nothing up there ever stands still

# ---------------- it is wet back there ----------------
def s_hook(c, t, u, d):
    """The first picture: a fishbowl, and he is in it."""
    k = lerp(.92, 1.12, ease(u / d)); sx, sy, sr = sway(t, 9)
    with cam(c, lerp(1.0, 1.08, ease(u / d)), 540, 800, sx, sy, sr + .02 * lm(u, 0, 3) * math.sin(u * 26)):
        stars38(c); limb38(c, t, 1130, 'day'); suit38(c, 530, 790, 186, t, 'day', w=k, slosh=.55 * lm(u, 0, 1.6), mood='shock' if u < 1.0 else 'scared', look=(-.9, -.8) if u < .75 else (.9, -.8), blink=blink_(u, .72))
    vignette(c, .36)
def s_space(c, t, u, d):
    """And here."""
    k = out_cubic(u / (d * .62)); s = 980 * (6.2 ** (1 - k)); r = -.12 + .02 * u; sx, sy, sr = sway(t, 5); X, Y = -.262, -.055      # where he works
    stars38(c, 0, -30 * k); limb38(c, t, lerp(1500, 1150, k), 'day'); co, si = math.cos(r), math.sin(r); L_ = s / 1.09; tx, ty = lerp(540, 540, k), lerp(820, 810, k); x0, y0 = tx - L_ * (X * co - Y * si) * (1 - k), ty - L_ * (X * si + Y * co) * (1 - k)
    at = iss38(c, x0 + sx, y0 + sy, s, 'day', r); p = at(X, Y); astro38(c, *p, max(46, s * .052), t, .5, 'day', w=1.1, mood='shock')
    q = ease(ramp(u, d * .55, d * .8)); (c.new_path(), c.arc(*p, 58, 0, 7), c.set_source_rgba(*SUN, q), c.set_line_width(9), c.stroke()) if q > 0 else None; pill(c, 'YOU', p[0] + 6, p[1] - 110, 56, out_back(ramp(u, d * .55, d * .75), 1.7), INK, SUN); vignette(c, .34)
def s_true(c, t, u, d):
    """It says so in the log."""
    q = on(true, 3); hit = u - q - .16; sh = lm(hit, 0, 9, 16) * math.sin(u * 70) if hit > 0 else 0
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 820, sh, sh * .6): stars38(c, 0, 20 * u); limb38(c, t, 1240, 'day'); iss38(c, 840, 520, 560, 'day', .5 + .02 * t, .55); log38(c, 540 + 8 * math.sin(t), 830, 356, -.06 + .02 * math.sin(t * 1.4), t, hit); wrench38(c, 900, 1130, 110, .8 + .5 * u, 'day')
    vignette(c, .34)
def s_work(c, t, u, d):
    """Bolts."""
    sx, sy, sr = sway(t, 8); a = .55 * math.sin(u * 5.2)
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 860, sx, sy, sr):
        stars38(c); limb38(c, t, 900, 'day'); bx, by = 372, 1040; hull38(c, t, 'day', 1080, 150); cable38(c, [(700 + 38 * math.sin(i * .45 + t * 2.2), 800 + 17 * i) for i in range(17)], 'day', 9); line(c, [(bx, by), (bx, 1084)], 60, INK); line(c, [(bx, by), (bx, 1084)], 36, rgb('9DA9CC'))
        sw = .10 * math.sin(u * 5.2); f = astro38(c, 660, 770, 640, t, -.22 + .25 * sw, 'day', w=.55, mood='calm', look=(-.8, .7), hands=((-.31, .16 + .10 * sw), (-.24, .19 + .10 * sw)), feet=((.05, .40), (.22, .36)), facing=1, blink=blink_(u, .9)); p = f(-.31, .16 + .10 * sw); dx_, dy_ = p[0] - bx, p[1] - by; wrench38(c, bx, by, math.hypot(dx_, dy_) / .86, math.atan2(-dx_, dy_), 'day'); poly(c, [(bx + 25 * math.cos(q), by + 25 * math.sin(q)) for q in [i * math.pi / 3 + sw * 2 for i in range(6)]]); fill_stroke(c, rgb('F5F7FD'), 9); c.new_path(); c.arc(*p, 30, 0, 7); fill_stroke(c, EMBER, 13)
    vignette(c, .34)
def s_wet(c, t, u, d):
    """Where nobody can reach."""
    q = on(true, 18); k = lerp(.05, .62, ease(ramp(u, .0, q))) + .38 * out_back(ramp(u, q - .04, q + .2), 1.6); sx, sy, sr = sway(t, 7)
    with cam(c, lerp(1.02, 1.12, ease(u / d)), 540, 880, sx, sy, sr): stars38(c); limb38(c, t, 1130, 'day'); nape38(c, 540, 770, 182, t, 'day', k, shiver=float(u > q), look=.05 * math.sin(t * 2))
    vignette(c, .36)
# ---------------- say it, and say it again ----------------
def radio38(c, x, y, u, col='8DFCEB', n=3, r0=60, dr=66, a0=-.9, a1=.0):
    for i in range(n): v = clamp((u - .10 * i) / .14); (c.new_path(), c.arc(x, y, r0 + dr * i, a0, a1), c.set_source_rgba(*rgb(col), v), c.set_line_width(16), c.set_line_cap(cairo.LINE_CAP_ROUND), c.stroke()) if v > .02 else None
def tells(c, t, u, d, w, word, sz, mood, z0=1.0):
    sx, sy, sr = sway(t, 7)
    with cam(c, lerp(z0, z0 + .05, ease(u / d)), 540, 860, sx, sy, sr):
        stars38(c, 40); limb38(c, t, 1180, 'day', 640); suit38(c, 440, 900, 150, t, 'day', w=w, mood=mood, look=(.7, -.5), talk=.9 * abs(math.sin(u * 15)) if u < .62 else 0, hands=((-2.42, .05 + .10 * math.sin(u * 16)), None) if sz > 100 else None, bends=(1, -1)); say38(c, 720 if sz < 100 else 700, 505, word, out_back(ramp(u, .04, .22), 1.7), sz, (-70, 170))
    vignette(c, .34)
def s_tell(c, t, u, d): tells(c, t, u, d, 1.0, ['WATER?'], 92, 'calm')
def s_drink(c, t, u, d):
    """A good guess."""
    q = on(tell, 7); k = out_back(ramp(u, .10, .32), 1.6)
    def scr(c_): rays(c_, 0, 0, t, .05, 12, (1, 1, 1), 700); pouch38(c_, -40, 20, 190 * max(.02, k), .08 + .05 * math.sin(t * 5)); (text(c_, '?', 250, 80, 250, SUN, stroke=18) if u > .24 else None)
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 760): control38(c, t, scr); say38(c, 356, 985, ['YOUR DRINK?'], out_back(ramp(u, q - .12, q + .06), 1.7), 66, (-60, 92))
    vignette(c, .34)
def s_again(c, t, u, d): tells(c, t, u, d, 1.35, ['WATER!'], 124, 'cross', 1.05)
HOME38, FAR38 = (330, 1046), (930, 806)
def s_ways(c, t, u, d):
    """Two ways home."""
    q = on(back, 4); z = lerp(1.55, 1.0, ease(ramp(u, q - .22, q + .16))); k1 = ease(ramp(u, .12, .85)); k2 = ease(ramp(u, q + .16, on(back, 10) + .30))
    with cam(c, z, 470, 990, 70 * (z - 1) / .55, -90 * (z - 1) / .55):
        grid38(c, t); at = iss38(c, 540, 840, 1010, 'day'); A = way38(c, [(700, 1010), (560, 1036), HOME38], k1, EMBER, t, 17); B = way38(c, [FAR38, (930, 560), (560, 520), (240, 560), (150, 760), (190, 960), HOME38], k2, rgb('3FA9F5'), t, 17); c.new_path(); c.arc(*HOME38, 34, 0, 7); fill_stroke(c, SUN, 10); text(c, 'HATCH', HOME38[0], HOME38[1] + 116, 46, SUN, stroke=9); face38(c, *(A if k1 > .02 else (700, 1010)), 40, t, mood='scared', look=(-1, 0)); face38(c, *(B if k2 > .02 else FAR38), 40, t, pal=1)
    pill(c, 'COME INSIDE', 540, 470, 74, out_back(ramp(u, .02, .2), 1.6) * (1 - ramp(u, q - .2, q - .05)), INK, SAY['dispatcher']); pill(c, 'THE LONG WAY', 540, 470, 66, out_back(ramp(u, on(back, 10) - .1, on(back, 10) + .12), 1.6), INK, rgb('8CCBFF')); vignette(c, .28)
# ---------------- a night of half an hour ----------------
def s_sunset(c, t, u, d):
    """He turns on his head, and at that moment the sun goes."""
    k = ease(ramp(u, .5, d - .1)); q = ease(ramp(u, .1, d * .9)); sx, sy, sr = sway(t, 7)
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 860, sx, sy, sr):
        stars38(c, 0, 0, .10 * q); limb38(c, t, 760, 'set', 540, sun=-.10, up=False) if k < .02 else (limb38(c, t, 760, 'night'), c.push_group(), limb38(c, t, 760, 'set', 540, sun=-.10), (lambda g: (c.set_source(g), c.paint_with_alpha(1 - k)))(c.pop_group())); hull38(c, t, 'set', 1130); c.push_group(); hull38(c, t, 'night', 1130); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(k)
        astro38(c, 590, 820, 600, t, math.pi * q * .98, 'set' if k < .5 else 'night', w=lerp(1.4, 1.7, k), mood='scared', look=(-.6, .5), hands=((-.25, -.06), (.27, .06)), lamps=k)
    wash(c, (.01, .02, .10), .22 * k); vignette(c, .40)
def s_half(c, t, u, d):
    """Sixteen of them a day."""
    q = on(night, 10); a = lerp(-2.35, .50, ease(u / d)); X, Y, R = 540, 800, 250; O = 372
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 860):
        stars38(c, 0, 0, -.05 * u); c.new_path(); c.arc(X, Y, O, 0, 7); c.set_source_rgba(1, 1, 1, .28); c.set_line_width(7); c.set_dash([3, 22]); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.set_dash([]); globe38(c, t, X, Y, R, .12); g0, g1 = -math.pi / 2 + .32, lerp(-math.pi / 2 + .32, math.pi / 2 - .06, ease(ramp(u, .15, q + .3))); (c.new_path(), c.arc(X, Y, O, g0, g1), c.set_source_rgb(*INK), c.set_line_width(40), c.stroke_preserve(), c.set_source_rgb(*rgb('7C8BFF')), c.set_line_width(24), c.stroke())
        iss38(c, X + O * math.cos(a), Y + O * math.sin(a), 230, 'day' if a < -1.25 else 'night', a + math.pi / 2); [((c.save(), c.translate(X + (O + 62) * math.cos(b), Y + (O + 62) * math.sin(b)), sun_(c, 0, 0, 20, t, .9), c.restore())) for b in (-math.pi / 2 + .20 - .10, math.pi / 2 + .06)]
    k = out_back(ramp(u, q - .06, q + .18), 1.8); (c.save(), c.translate(662, Y - 6), c.scale(max(.02, k), max(.02, k)), text(c, '30', 0, 24, 172, SUN, stroke=20), text(c, 'MIN', 0, 112, 92, PAPER, stroke=15), c.restore()) if k > .02 else None; vignette(c, .32)
def s_title(c, t, u, d):
    """Somewhere up there."""
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 540, 1080): stars38(c, 0, 10 * u); limb38(c, t, 1210, 'night', speed=.03); iss38(c, 560, 1070, 560, 'night', -.16); glow(c, 470, 1096, 60, SUN, .9)
    kd = ease(ramp(u, .02, .20)); c.rectangle(0, 0, W, 1000); lgrad(c, 0, 0, 0, 1000, ((0, (.02, .02, .12), .60 * kd), (.7, (.02, .02, .12), .38 * kd), (1, (.02, .02, .12), 0))); c.fill(); (title_words(c, u - .10, 680) if u > .10 else None); vignette(c, .36)
# ---------------- there is no down ----------------
def s_earth(c, t, u, d):
    """A fish knows where the bottom is."""
    k = ease(ramp(u, .02, on(climb, 4) + .06)); sl = 60 * math.sin(t * 2.1)
    def inside(c_): [blob38(c_, 540 + dx + 10 * math.sin(u * 9 + dx), lerp(420, 980, clamp((u * 1.9 - p))), 17, t, i, a=clamp((1 - (u * 1.9 - p)) * 5)) for i, (dx, p) in enumerate(((-250, .10), (236, .30), (-190, .62), (262, .75), (-262, .95), (205, 1.15))) if 0 < u * 1.9 - p < 1]
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 820): meadow38(c, t); suit38(c, 540, 800, 186, t, 'day', floor=lerp(.15, 1, k), mood='happy' if u > .5 else 'calm', look=(0, .6), inside=inside, over=lambda c_: fish38(c_, 545 + 2.2 * sl, 1040 - 10 * math.sin(t * 3), 52, t, 1 if math.cos(t * 2.1) > 0 else -1) if k > .5 else None)
    pill(c, 'EARTH', 850, 340, 60, out_back(ramp(u, .02, .20), 1.6), INK, rgb('9BE58A')); vignette(c, .22)
def s_nodown(c, t, u, d):
    """The arrow has no idea."""
    q = on(climb, 9); a = 1.57 + 26 * out_cubic(u / (d + .5)); sx, sy, sr = sway(t, 9)
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 540, 820, sx, sy, sr * 14):
        stars38(c, 0, 0, .10 * u); limb38(c, t, 1330, 'night'); [sign38(c, 330, 620, 170, a - .24 * i, al=(1, .28, .12)[i]) for i in (2, 1, 0)]; f = astro38(c, 690, 900, 560, t, .35 + .5 * u, 'night', w=0, mood='calm' if u < q else 'shock', look=(-.9, -.6), lamps=.8, hands=((-.27, .05), (.28, -.04))); bx, by = 330 + 30 * math.sin(u * 2), 1010 - 90 * u; blob38(c, bx, by, 118, t, 3, wob=.09); fish38(c, bx - 4, by + 4, 58, t, 1, 'shock', .9 * u - 2.6)
    vignette(c, .36)
def s_climb(c, t, u, d):
    """Ears, eyes, nose."""
    q0, q1, q2 = on(climb, 16), on(climb, 19), on(climb, 22); w = .30 + .55 * ease(ramp(u, .0, .6)) + .22 * out_back(ramp(u, q0 - .30, q0 + .08), 1.3) + 1.0 * out_back(ramp(u, q1 - .24, q1 + .10), 1.3) + .93 * out_back(ramp(u, q2 - .16, q2 + .12), 1.2); sx, sy, sr = sway(t, 7); md = 'scared' if u < q1 - .1 else 'shock' if u < q2 + .16 else 'scared'
    with cam(c, lerp(1.02, 1.20, ease(u / d)), 545, 800, sx, sy, sr): stars38(c); limb38(c, t, 1180, 'night'); suit38(c, 530, 800, 206, t, 'night', w=w, mood=md, look=(-1, -.1) if u < q0 else (.9, -.1) if u < q1 - .1 else (0, .9) if u > q2 - .15 else (0, 0), lamps=.55, slosh=.25 * (lm(u, q0, 4) + lm(u, q1, 4) + lm(u, q2, 4)))
    vignette(c, .40)
# ---------------- cannot, cannot, cannot ----------------
def s_wipe(c, t, u, d):
    """There is a window in front of his face."""
    H_ = (.18, on(deaf, 2) + .20, 1.02); hit = max((lm(u, a, 13) for a in H_), default=0); near = max(math.exp(-((u - a) / .085) ** 2) for a in H_); sx, sy, sr = sway(t, 6); j = 9 * hit * math.sin(u * 80)
    with cam(c, 1.10, 540, 800, sx + j, sy, sr): stars38(c); limb38(c, t, 1180, 'night'); suit38(c, 540, 800, 190, t, 'night', w=2.95, slosh=.5 * hit, mood='scared', look=(0, 0), lamps=.55, hands=((lerp(-2.0, -.62, near), lerp(1.05, .30, near)), (lerp(2.05, .74, near), lerp(1.05, .34, near))), bends=(1, -1), al=(1.32, 1.32))
    for i, a in enumerate(H_): soundword(c, 'TOK', (300, 800, 330)[i], (560, 520, 520)[i], 92, SUN, u - a, .55, dx=(-50, 60, -60)[i], dy=-40, rot=(-.2, .16, -.12)[i])
    vignette(c, .40)
def hatchscene(c, t, u, wave=1.0, him=True, warm=1.0, bowa=1.0):
    """The way in, and who stands there."""
    stars38(c, 0, 0, .3); limb38(c, t, 420, 'night', 760, up=True); hull38(c, t, 'night', 850, -120, rails=False); rail38(c, 560, 856, 250, 'night'); rail38(c, 900, 856, 250, 'night'); hatch38(c, 330, 1062, 186, t, 'night', 1.0, warm)
    if him: w_ = math.sin(t * 6.2) * wave; x, y = 640, 850; glow(c, x, y + 4, 230, SUN, .20); carrier(c, x, y, 392, t, 0, -1, reach=(x - 118 + 26 * w_, y - 372 + 14 * abs(w_))); c.new_path(); c.move_to(x + 16, y - 150); c.curve_to(x + 180, y - 40, x + 300, y - 240 + 20 * math.sin(t * 1.6), x + 520, y - 210); c.set_source_rgb(*RIB); c.set_line_width(8); c.stroke(); bow(c, 690, 816, 104 * bowa, t, .5, .95)
def s_blind(c, t, u, d):
    """What is left of the world."""
    with cam(c, lerp(1.06, 1.14, ease(u / d)), 540, 900, 14 * math.sin(t * 2.6), 12 * math.sin(t * 1.9)): blurred38(c, lambda q: (stars38(q), limb38(q, t, 640, 'night', 300), hull38(q, t, 'night', 1000), astro38(q, 760, 760, 1, t, 0, 'night') if False else None, glow(q, 300, 900, 300, rgb('FFF6D0'), .8)), 6, 7)
    R = random.Random(4); [bubble_(c, W * R.random(), (R.random() * H - t * 90 * R.uniform(.6, 1.4)) % H, R.uniform(8, 26), .7) for _ in range(12)]; c.rectangle(0, 0, W, H); lgrad(c, 0, 0, 0, H, ((0, WATER_D, .30), (1, WATER, .16))); c.fill(); c.new_path(); c.arc(540, 950, 1010, 0, 7); c.set_source_rgba(.03, .04, .14, .92); c.set_line_width(420); c.stroke(); vignette(c, .40)
def s_deaf(c, t, u, d):
    """BLUB."""
    sx, sy, sr = sway(t, 8)
    with cam(c, lerp(1.10, 1.0, ease(u / d)), 540, 860, sx, sy, sr): stars38(c, 0, 30, -.1); limb38(c, t, 1420, 'night'); f = astro38(c, 520, 960, 330, t, math.pi + .25 * math.sin(t * .8), 'night', w=3, mood='scared', talk=.9 * abs(math.sin(u * 13)), lamps=1, hands=((-.27, -.12), (.27, -.10))); [blob38(c, 640 + 40 * i + 14 * math.sin(t * 3 + i), 960 - 74 * i, 12 + 5 * i, t, i) for i in range(3)]
    k = out_back(ramp(u, .22, .44), 1.6); (c.save(), c.translate(770, 640), c.scale(max(.02, k), max(.02, k)), blob38(c, 0, 0, 196, t, 8, wob=.05), text(c, 'BLUB', 0, 8, 112, PAPER, stroke=15), text(c, 'BLUB?', 10, 92, 74, PAPER, stroke=12), c.restore()) if k > .02 else None; cross_(c, 296, 700, 66, u - on(deaf, 9) - .02); radio38(c, 250, 790, 9, '5A6798', 3, 40, 42, -1.3, -.25); vignette(c, .42)
# ---------------- the valve ----------------
def s_valve(c, t, u, d):
    """By his left ear."""
    q = on(valve, 2); k = ease(ramp(u, .1, .9)); sx, sy, sr = sway(t, 6); hx = lerp(3.1, 2.60, ease(ramp(u, q + .10, d - .25)))
    with cam(c, lerp(1.04, 1.22, k), 700, 830, sx - 30 * k, sy, sr): stars38(c); limb38(c, t, 1240, 'night'); suit38(c, 420, 830, 186, t, 'night', w=2.95, mood='scared', look=(1, .1), lamps=.5, valve=.55 + .45 * math.sin(t * 7), hands=(None, (hx, .62)), bends=(1, 1))
    vignette(c, .40)
def s_leak(c, t, u, d):
    """First the one, then the other."""
    q0, q1 = on(valve, 10), on(valve, 12); go = u - .10; ar = u - q1 + .04; sx, sy, sr = sway(t, 5); w = lerp(2.95, 1.2, ease(ramp(u, .25, q1 + .2))); vx, vy = 316 + 166 * 2.12, 850 + 166 * .26
    with cam(c, lerp(1.08, 1.02, ease(u / d)), 560, 830, sx + 5 * math.sin(u * 60) * (go > 0) * (u < d - .3), sy, sr):
        stars38(c); limb38(c, t, 1240, 'night'); R = random.Random(9)
        if go > 0:
            for i in range(26):
                v = (go * 1.5 - i * .055) % 1.15 if go * 1.5 > i * .055 else 0
                if 0 < v < 1 and u < q1 + .55: a = R.uniform(-.32, .30); blob38(c, vx + 30 + 470 * v * math.cos(a), vy + 470 * v * math.sin(a), 8 + 22 * v * R.uniform(.5, 1), t, i, a=1 - v * .6)
        if ar > 0: [((lambda v, y_: (c.push_group(), text(c, ch, 0, 0, 1) if False else text(c, ch, vx + 80 + 225 * out_cubic(v / 1.35), y_, 74 + 58 * v, PAPER, stroke=13), (lambda g: (c.set_source(g), c.paint_with_alpha(clamp((1.35 - v) * 3))))(c.pop_group())))(ar * 1.25 - .13 * i, vy + 70 - 120 * (i - 1))) for i, ch in enumerate('RIA') if 0 < ar * 1.25 - .13 * i < 1.35]
        suit38(c, 316, 850, 166, t, 'night', w=w, slosh=.3, mood='shock' if ar < 0 else 'scared', look=(1, 0), lamps=.5, valve=1)
    cross_(c, vx + 6, vy, 96, u - q1 - .42); vignette(c, .40)
# ---------------- three pounds ----------------
def s_reel(c, t, u, d):
    """It has only one idea."""
    q0, q1 = on(line_, 4), on(line_, 6); a = 9 * ease(ramp(u, q0 - .05, d + .5)); sx, sy, sr = sway(t, 5); j = 4 * math.sin(u * 44) * ramp(u, q0, q0 + .1)
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 440, 860, sx, sy, sr): stars38(c); limb38(c, t, 560, 'night', 700, up=True); hull38(c, t, 'night', 1040); reel38(c, 340, 862, 172, t, a, 'night', to=(1240, 690 + j)); [line(c, [(620 + 120 * i - 60 * ((t * 1.6) % 1), 724 - 27 * i), (590 + 120 * i - 60 * ((t * 1.6) % 1), 731 - 27 * i)], 10, SUN, .9 * ramp(u, q0, q0 + .1)) for i in range(4)]
    vignette(c, .42)
def s_dog(c, t, u, d):
    """The Little Dog is up there, look for it in winter."""
    q0, q1, q2 = on(line_, 8), on(line_, 9), on(line_, 13); tug = lm(u, q0, 5) + .5 * lm(u, q0 + .42, 6) + .6 * lm(u, q2, 6); k = ramp(u, .04, .55); x = lerp(790, 720, ease(u / d)) - 26 * tug; sx, sy, sr = sway(t, 5)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 860, sx, sy, sr):
        stars38(c, 0, -20); limb38(c, t, 1400, 'night'); n = stardog38(c, t, lerp(330, 300, u / d), 900, 210, k, 1.0); f = astro38(c, x, 850, 470, t, -.30 + .10 * tug, 'night', w=3, mood='calm', blink=1, lamps=.9, hands=((-.27, .10), (.24, .14)), feet=((.08, .40), (.22, .34))); p = f(-.09, .10); cable38(c, [n, (lerp(n[0], p[0], .5), lerp(n[1], p[1], .5) + 26 * (1 - min(1, tug * 1.6)) * math.sin(t * 5)), p], 'night', 9)
    kk = out_back(ramp(u, q1 - .05, q1 + .16), 1.7); (c.save(), c.translate(300, 590), c.scale(max(.02, kk), max(.02, kk)), text(c, '3 LB', 0, 44, 128, SUN, stroke=17), c.restore()) if kk > .02 else None; kl = out_back(ramp(u, q2 - .08, q2 + .12), 1.7); (sign38(c, 262, 1128, 128 * max(.02, kl), math.pi, 'LEFT') if kl > .02 else None); vignette(c, .40)
def s_follow(c, t, u, d):
    """Hand over hand, with his eyes shut."""
    ph = u * 5.4; dx = 150 * u; sx, sy, sr = sway(t, 5); st = math.sin(ph)
    with cam(c, lerp(1.04, 1.10, ease(u / d)), 540, 900, sx, sy, sr):
        stars38(c, dx * .3); limb38(c, t, 470, 'night', 540, up=True); hull38(c, t, 'night', 1040, dx - 200); cable38(c, [(-60, 962), (300, 950), (640, 830)], 'night', 9); soft(c, 420, 1040, 300, 120, rgb('FFF6D0'), .42); astro38(c, 640, 780, 560, t, -1.02, 'night', w=3, mood='calm', blink=1, lamps=1, hands=((lerp(-.12, -.30, .5 + .5 * st), .02 + .04 * st), (lerp(-.30, -.12, .5 + .5 * st), .12)), feet=((-.04, .42), (.16, .40)))
    wash(c, (.01, .02, .10), .14); vignette(c, .48)
# ---------------- somebody ----------------
def s_glow(c, t, u, d):
    """Through water."""
    q = on(light, 4); k = ease(ramp(u, q - .1, d)); z = lerp(1.25, 1.42, ease(u / d))
    with cam(c, z, 560, 880, 12 * math.sin(t * 2.3), 10 * math.sin(t * 1.7)): blurred38(c, lambda q_: hatchscene(q_, t, u, .6, True, ease(ramp(u, .0, .4)), 1.6), 6, lerp(9.5, 5.2, k))
    R = random.Random(14); [bubble_(c, W * R.random(), (R.random() * H - t * 90 * R.uniform(.6, 1.4)) % H, R.uniform(8, 24), .6) for _ in range(9)]; c.rectangle(0, 0, W, H); lgrad(c, 0, 0, 0, H, ((0, WATER_D, .24), (1, WATER, .12))); c.fill(); c.new_path(); c.arc(540, 950, 1010, 0, 7); c.set_source_rgba(.03, .04, .14, .92); c.set_line_width(420); c.stroke(); vignette(c, .34)
def s_waves(c, t, u, d):
    """This way, please."""
    x = lerp(1010, 890, ease(u / d)); sx, sy, sr = sway(t, 5)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 460, 900, sx, sy, sr): hatchscene(c, t, u); cable38(c, [(440, 1010), (640, 1024), (x - 40, 968)], 'night', 8); astro38(c, x, 968, 420, t, -.62, 'night', w=3, mood='calm', blink=1, lamps=.9, hands=((-.28, .04), (-.24, .14)), feet=((-.02, .42), (.17, .40)), facing=1)
    vignette(c, .42)
def s_five(c, t, u, d):
    """He is over there. So who is over here?"""
    q = on(light, 15); r = -.10; sx, sy, sr = sway(t, 4); k = out_back(ramp(u, q - .06, q + .16), 1.7)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 840, sx, sy, sr):
        stars38(c, 0, 0, .06); limb38(c, t, 1240, 'night'); at = iss38(c, 540, 800, 1010, 'night', r); h = at(-.128, .205); glow(c, *h, 150, SUN, .95); oval(c, *h, 11, 11); fillc(c, 'FFF6D8'); p = at(.47 - .02 * u, -.045); astro38(c, p[0], p[1] - 18, 104, t, .2, 'night', ribbon=False, pal=lambda c_, x, y, r_: partner38(c_, x, y, r_), stripe=rgb('3E63C8'), glove=rgb('5C86E8'), pack=rgb('F5F7FD'), lamps=1); W_ = [at(.45, -.05), at(.20, -.05), at(-.02, -.045), at(-.10, .06), at(-.128, .16)]; S = [p for a, b in zip(W_, W_[1:]) for p in [(lerp(a[0], b[0], i / 6), lerp(a[1], b[1], i / 6)) for i in range(6)]]; [(oval(c, x, y, 7, 7), fillc(c, PAPER, .9)) for i, (x, y) in enumerate(S) if i < len(S) * ease(ramp(u, .1, q + .1)) and i > 1]
    (c.save(), c.translate(800, 560), c.scale(max(.02, k), max(.02, k)), text(c, '5 MIN', 0, 40, 116, rgb('8CCBFF'), stroke=16), c.restore()) if k > .02 else None; e = ease(ramp(u, q + .45, q + .75)); (c.new_path(), c.arc(*h, 70, 0, 7), c.set_source_rgba(*SUN, e), c.set_line_width(9), c.stroke(), text(c, '?', h[0], h[1] - 92, 110 * max(.02, e), SUN, stroke=14)) if e > .02 else None; vignette(c, .36)
# ---------------- inside ----------------
def s_lock(c, t, u, d):
    """Two of them, and no air yet."""
    q = on(wait, 2); k = ease(ramp(u, on(wait, 4), d)) * .42 + .03; sx, sy, sr = sway(t, 6); j = 10 * lm(u, q + .16, 9) * math.sin(u * 70)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 860, sx + j, sy, sr): lock38(c, t, k); suit38(c, 852 + 60 * (1 - ease(ramp(u, 0, .4))), 860, 122, t, 'day', pal=lambda c_, x, y, r_: partner38(c_, x, y, r_, 'calm', (-1, .1), blink_(u, 1.3)), ribbon=False, stripe=rgb('3E63C8'), pack=False, badge='1'); suit38(c, 344, 880, 126, t, 'day', w=3, mood='calm', blink=1)
    gauge38(c, 540, 470, k, t); wash(c, (.02, .04, .16), .30 * (1 - ramp(u, .1, .7))); vignette(c, .34)
def s_squeeze(c, t, u, d):
    """You there?"""
    q0, q1 = on(wait, 9), on(wait, 12); sq = math.exp(-((u - q0 - .22) / .13) ** 2) + math.exp(-((u - q0 - .52) / .13) ** 2); ok = ramp(u, q1 - .16, q1 + .06); sx, sy, sr = sway(t, 6); lf = ease(ramp(u, q1 - .34, q1 - .14))
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 540, 860, sx, sy + 6 * sq, sr):
        lock38(c, t, .7)
        if ok <= 0: hand38(c, 500, 940, 260 * (1 - .05 * sq), 'grip', .10); hand38(c, 610 + 380 * lf, 800 - 60 * lf + 14 * sq, 262 * (1 + .02 * sq), 'grip', 2.45, rgb('5C86E8'), flip=-1, cuff=rgb('3E63C8')); [line(c, [(500 + 236 * math.cos(a), 880 + 236 * math.sin(a)), (500 + 300 * math.cos(a), 880 + 300 * math.sin(a))], 14, SUN, clamp(sq * 1.4)) for a in (-2.7, -2.3, 2.7, 2.35)]
        else: hand38(c, 520, 900, 300, 'ok', .02, k=out_back(ok, 1.5)); rays(c, 520, 800, t, .05 * ok, 14, (1, 1, 1), 1200)
    gauge38(c, 540, 470, lerp(.45, .92, u / d), t); (pill(c, 'OK', 800, 700, 120, out_back(ramp(u, q1, q1 + .2), 1.8), INK, rgb('8DFCEB')) if u > q1 else None); vignette(c, .30)
def s_off(c, t, u, d):
    """Air."""
    q = on(off, 4); k = out_cubic(ramp(u, q - .30, q + .25)); sx, sy, sr = sway(t, 7); hy = 850; r = 170; R = random.Random(12)
    with cam(c, lerp(1.04, 1.0, ease(u / d)), 540, 860, sx, sy, sr):
        cabin38(c, t, .0); [face26(c, x, y, 92, sd, mood='happy' if u > q else 'calm', look=lk) if a == 0 else (c.save(), c.translate(x, y), c.rotate(a), face26(c, 0, 0, 92, sd, mood='happy' if u > q else 'calm', look=lk), c.restore()) for x, y, sd, a, lk in ((160, 560, 3, 2.6, (.4, -.6)), (930, 640, 8, -2.4, (-.4, -.6)), (905, 1130, 4, -.25, (-1, -.2)))]
        if k < .02: suit38(c, 540, hy, r, t, 'day', w=2.6, mood='calm', blink=1, pack=False)
        else:
            suit38(c, 540, hy, r, t, 'day', helmet=False, pack=False, mood='shock' if u < q + .30 else 'happy', look=(0, -.4), tilt=.05 * math.sin(u * 20) * lm(u, q, 3)); drops38(c, 540, hy, r, t); y = lerp(hy, 470, k); c.save(); c.translate(548, y - .16 * r); c.rotate(.20 * k); c.new_path(); c.arc(0, 0, 2.02 * r, 0, 7); c.new_sub_path(); c.arc_negative(0, 0, HEL * r, 7, 0); c.set_source_rgb(*rgb('F5F7FD')); c.fill(); c.new_path(); c.arc(0, 0, HEL * r, 0, 7); c.set_source_rgba(.45, .72, 1, .20); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(r * .115); c.stroke(); c.new_path(); c.arc(0, 0, 2.02 * r, 0, 7); c.stroke(); c.restore()
            for i in range(17): a = R.uniform(-3.3, .2); v = R.uniform(.5, 1.25) * k; blob38(c, 540 + 560 * v * math.cos(a) + 12 * math.sin(t * 2 + i), hy - 120 + 470 * v * math.sin(a) + 40 * v, R.uniform(14, 62) * min(1, k * 3), t, i)
    vignette(c, .22)
def drops38(c, x, y, r, t):
    """Wet, in every direction."""
    [blob38(c, x + r * 1.02 * math.cos(a), y + r * 1.02 * math.sin(a), r * s_, t, i) for i, (a, s_) in enumerate(((-.35, .10), (.15, .13), (.62, .09), (2.5, .12), (2.95, .10), (3.5, .08), (1.9, .07)))]
def s_cups(c, t, u, d):
    """Counted."""
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 820):
        c.rectangle(-200, -200, W + 400, H + 400); lgrad(c, 0, 0, 0, H, ((0, '2A4C9E'), (.5, '4C78CC'), (1, '24438E'))); c.fill(); rays(c, 540, 830, t, .07, 14, (1, 1, 1), 1500); [cup38(c, 226 + 314 * (i % 3), 660 + 340 * (i // 3) + 10 * math.sin(t * 1.8 + i), 128, i + 1, out_back(ramp(u, .04 + .125 * i, .20 + .125 * i), 1.7), t) for i in range(6)]
    vignette(c, .24)
def s_morning(c, t, u, d):
    """Five minutes later."""
    k = ease(ramp(u, on(sun, 2) - .1, on(sun, 3) + .5)); SUNNY[0] = k; sx, sy, sr = sway(t, 5)
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 540, 860, sx, sy, sr):
        c.rectangle(-200, -200, W + 400, H + 400); lgrad(c, 0, 0, 0, H, ((0, mix(rgb('3A4680'), rgb('F2C6A0'), k)), (1, mix(rgb('232C62'), rgb('B884A8'), k)))); c.fill(); [rr(c, x, y, 150, 210, 24) or fill_stroke(c, mix(rgb('55629E'), rgb('FFE6C8'), k), 10) for x, y in ((-40, 420), (970, 460), (-60, 1080), (990, 1100))]; port38(c, t, k, 'dawn', 540, 800, 380, .0, 930); suit38(c, 540, 960, 150, t, 'dawn', helmet=False, pack=False, mood='calm' if k < .35 else 'happy', look=(0, -.5)); towel38(c, 540, 960, 150); drops38(c, 540, 960, 150, t); rays(c, 540, 860, t, .06 * k, 14, SUN_L, 1700)
    vignette(c, .22, (.3, .12, .2)); SUNNY[0] = 0.0
# ---------------- since that day ----------------
def s_snork(c, t, u, d):
    """Twenty inches of tube."""
    q = on(snork, 5); k = ease(ramp(u, q - .30, q + .35)); r = 172; SUNNY[0] = 1.0
    with cam(c, lerp(1.0, 1.08, ease(u / d)), 540, 900):
        grid38(c, t); suit38(c, 480, 800, r, t, 'day', w=1.05, mood='calm' if k < .9 else 'happy', look=(.3, .8), snork=k, pack=True, badge='39'); x0, y0 = 480 + .56 * r, 800 + 1.92 * r; n = ease(ramp(k, .72, 1)); [line(c, [(x0 - 2, y0 + 26 * i), (x0 - 6, y0 + 26 * i + 12)], 34, rgb('3FA9F5'), .85) for i in range(int(12 * n))]
        for i in range(3): v = (t * .8 + i / 3) % 1; (oval(c, x0 - 4 + 12 * math.sin(v * 9), y0 + 310 - 300 * v, 10, 10), fillc(c, (1, 1, 1), .8 * n * (1 - v)))
        kq = out_back(ramp(u, q - .02, q + .20), 1.7); pill(c, 'SNORKEL', 842, 1130, 62, kq, INK, SUN); (line(c, [(720, 1100), (590, 1012)], 9, SUN) if kq > .6 else None)
    vignette(c, .26); SUNNY[0] = 0.0
def s_made(c, t, u, d):
    """Nobody has walked here. Not barefoot."""
    q = on(end, 7); sx, sy, sr = sway(t, 5); hit = u - q + .02; F = [(600, 1150, 124), (752, 1096, 108), (850, 1000, 92), (956, 962, 78), (1018, 888, 64), (1086, 858, 54)]
    with cam(c, lerp(1.0, 1.08, ease(u / d)), 620, 960, sx, sy, sr):
        stars38(c); limb38(c, t, 560, 'dawn', 700, sun=-.16); hull38(c, t, 'dawn', 820, -260, rails=False); rail38(c, 470, 826, 260, 'dawn'); rail38(c, 860, 826, 260, 'dawn'); hatch38(c, 300, 1060, 190, t, 'dawn', 0.0, .0)
        for i, (x, y, z) in enumerate(F): print29(c, x + 5, y + 5, z, .95, 1 if i % 2 else -1, dict(dark='FFFFFF'), 1.6); print29(c, x, y, z, .95, 1 if i % 2 else -1, dict(dark='1E8FE0'), 1.8)
        bow(c, 560, 786, 128, t, .5, 1.0); a = .12 * math.sin(t * 2.4); c.save(); c.translate(566, 800); c.rotate(-.5 + a); k = out_back(ramp(u, q - .1, q + .12), 1.6); c.scale(max(.02, k), max(.02, k)); line(c, [(0, 0), (0, 70)], 6, INK); rr(c, -150, 66, 300, 104, 20); fill_stroke(c, EMBER, 11); text(c, 'MADE UP', 0, 140, 66, PAPER); c.restore()
    vignette(c, .28)
def s_end(c, t, u, d):
    """The snorkel is real. And there is a drop."""
    q = on(end, 12); e = u - (d - 1.0); sx, sy, sr = sway(t, 9); SUNNY[0] = 1.0; dp = ease(ramp(u, d - 1.15, d - .35)); lk = (0, .2) if dp < .05 else (lerp(-.9, -.35, dp), -.55)
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 540, 800, sx, sy, sr):
        stars38(c); limb38(c, t, 1130, 'day'); suit38(c, 530, 790, 186, t, 'day', w=0, snork=1, mood='happy' if dp < .05 else 'calm', look=lk, hands=((-2.42, .30 + .12 * math.sin(u * 9) * (dp < .05)), None), badge='39'); (blob38(c, lerp(250, 380, dp), lerp(560, 640, dp) + 8 * math.sin(t * 4), 25 * ramp(dp, 0, .15), t, 3) if dp > 0 else None)
    k = u - q - .04; (((rr(c, 640, 1060, 330, 150, 22), fill_stroke(c, PAPER, 10), stamp26(c, 805, 1135, k, .66, 'REAL')) if k > -.1 else None)); vignette(c, .34); SUNNY[0] = 0.0

SHOTS = [(0, s_hook), (hook.at(5) - .06, s_space), (true.t0 - .10, s_true), (true.at(5) - .08, s_work), (true.at(11) - .06, s_wet), (tell.t0 - .10, s_tell), (tell.at(3) - .06, s_drink), (tell.at(8) - .08, s_again), (back.t0 - .10, s_ways), (night.t0 - .10, s_sunset), (night.at(5) - .10, s_half), (title.t0 - .32, s_title), (climb.t0 - .10, s_earth), (climb.at(5) - .16, s_nodown), (climb.at(11) - .10, s_climb), (deaf.t0 - .10, s_wipe), (deaf.at(5) - .06, s_blind), (deaf.at(8) - .10, s_deaf), (valve.t0 - .12, s_valve), (valve.at(7) - .12, s_leak), (line_.t0 - .10, s_reel), (line_.at(7) - .14, s_dog), (line_.at(14) - .06, s_follow), (light.t0 - .12, s_glow), (light.at(6) - .07, s_waves), (light.at(10) - .14, s_five), (wait.t0 - .12, s_lock), (wait.at(7) - .10, s_squeeze), (off.t0 - .12, s_off), (off.at(5) - .08, s_cups), (sun.t0 - .16, s_morning), (snork.t0 - .10, s_snork), (end.t0 - .10, s_made), (end.at(9) - .14, s_end)]
START.update({f.__name__: a for a, f in SHOTS}); STARTS = [a for a, _ in SHOTS] + [TOTAL]; [ch.__setitem__('t1', q) for ch in CH for q in STARTS if ch['words'][-1][2] - .02 < q < ch['t1']]
NOCLOCK = {'s_title', 's_snork', 's_made', 's_end'}
def draw(c, t):
    c.set_source_rgb(*rgb('0B0E2A')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; nm = f.__name__; _now[0] = nm; u = t - STARTS[i]; SUNNY[0] = 0.0
    c.save(); f(c, t, u, STARTS[i + 1] - STARTS[i]); c.restore(); SUNNY[0] = 0.0
    if nm not in NOCLOCK: night_clock(c, CLOCK(t), M0, M1, pulse=.5 + .5 * math.sin(t * 5) if nm == 's_morning' else 0)
    if nm == 's_sunset': text(c, 'SPACE STATION TIME', 992, 326, 40, SUN, align='r', stroke=7)
    night_tag(c, NIGHT); draw_caption(c, CH, t, CAP_Y); (follow_button(c, t - TOTAL + 1.0) if t > TOTAL - 1.0 else None)
if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2)); m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet': P_ = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P_ * 10:P_ * 10 + 10], f'out/ep38_s{P_}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'words': [print(k, [(i, w[0]) for i, w in enumerate(L[k].words)]) for k, _, _ in PLAN]
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
